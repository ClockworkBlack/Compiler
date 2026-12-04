"""Every URL the research cites, found by reading the repository's own files, and what kind of source each one is.

This is how the pool covers *all* our sources without a hand-kept list: a repository cited anywhere becomes a
project to watch, a cited pull request or issue becomes an item whose state is followed, a code file quoted from a
branch is re-checked for changes, and every other page is checked for whether it still opens.

Classes
  item      a pull request, merge request or issue on a code forge: its state is followed through the forge's API
  file      a code file on a branch (a moving target): its latest commit is followed through the API
  fixed     content pinned to a commit, tag or archived copy: it cannot change, so it is listed, not re-read
  repo      any other page of a forge repository (home, release list, wiki): covered by watching the repository
  download  a release asset or other file to download: never fetched (no binaries, no game material)
  api       an API address cited as evidence: not re-read
  page      everything else: checked monthly for whether it still opens (links.py)
"""
from __future__ import annotations

import os
import re
from collections import defaultdict
from dataclasses import dataclass, field
from pathlib import Path
from urllib.parse import unquote, urlsplit

# Only research text is read: notes, reports, manifests, tables. Code, patches, logs and the pool itself are not.
SCAN_SUFFIXES = {".md", ".json", ".yaml", ".yml", ".tsv", ".env", ".txt", ".csv"}
SKIP_DIRS = {".git", ".github", "node_modules", "__pycache__", ".work", "f7-logs", "nfl-dolphin"}
SKIP_PATHS = ("research/pool/", "kit/pool/")
MAX_FILE_BYTES = 4_000_000

URL_RX = re.compile(r"https?://[^\s<>()\[\]{}\"'`|\\^]{3,2000}")
TRAIL = ".,;:!?*_~'\""
SELF_REPOS = {"clockworkblack/compiler"}
SKIP_HOSTS = {"localhost", "127.0.0.1", "example.com", "example.org", "www.example.com"}

FORGEJO_HOSTS = {"git.eden-emu.dev", "git.magicbean.dev", "codeberg.org"}
GITLAB_HOSTS = {"gitlab.freedesktop.org", "gitlab.winehq.org", "gitlab.com"}
DOWNLOAD_EXT = re.compile(r"\.(apk|aab|zip|7z|rar|tar|gz|tgz|xz|zst|bz2|exe|msi|dmg|iso|img|bin|wcp|tzst|deb|rpm|"
                          r"nsp|xci|nro|z64|n64|v64|rvz|wbfs|gcm|ciso|obb)$", re.I)
SHA = re.compile(r"^[0-9a-f]{7,40}$")
BRANCHES = {"master", "main", "android", "develop", "dev", "devel", "trunk", "next", "nightly", "staging", "release",
            "stable", "beta", "canary", "testing"}
TAGLIKE = re.compile(r"^(v?\d|.*\d+\.\d+|.*_r\d+$|.*-\d{8}$)")


@dataclass
class Cited:
    url: str
    files: list[str] = field(default_factory=list)
    cls: str = "page"
    host: str = ""
    forge: str | None = None     # github | forgejo | gitlab
    server: str | None = None    # the forge's host (github.com for GitHub)
    repo: str | None = None      # owner/name (GitLab: group/.../project)
    item: tuple[str, int] | None = None   # ("pull" | "issue", number); GitLab merge requests are "pull"
    ref: str | None = None
    path: str | None = None

    @property
    def repo_key(self) -> str | None:
        return f"{self.server}/{self.repo}".lower() if self.repo else None


def ref_kind(ref: str) -> str:
    """sha | tag | branch. Names that are neither a commit nor version-like count as branches (moving targets)."""
    if SHA.match(ref):
        return "sha"
    if ref in BRANCHES or ref.startswith(("lineage-", "refs/heads/")) or re.match(r"^android\d+-release$", ref):
        return "branch"
    if TAGLIKE.match(ref):
        return "tag"
    return "branch"


def _clean(url: str) -> str:
    url = url.rstrip(TRAIL)
    while url.endswith(")") and url.count("(") < url.count(")"):
        url = url[:-1].rstrip(TRAIL)
    return url


def classify(url: str) -> Cited:
    c = Cited(url)
    parts = urlsplit(url)
    host = (parts.hostname or "").lower()
    c.host = host
    segs = [unquote(s) for s in parts.path.split("/") if s]
    if host == "web.archive.org" or (host == "archive.org" and segs[:1] == ["details"]):
        c.cls = "fixed"
        return c
    if host.startswith("api.") or "/api/v" in parts.path or segs[:1] == ["api"]:
        c.cls = "api"
        return c
    if DOWNLOAD_EXT.search(parts.path) or "/releases/download/" in parts.path or "/-/package_files/" in parts.path:
        c.cls = "download"
        return c

    if host == "raw.githubusercontent.com" and len(segs) >= 4:
        owner, repo = segs[0], segs[1]
        rest = segs[2:]
        if rest[:2] == ["refs", "heads"] and len(rest) >= 4:
            ref, path = rest[2], "/".join(rest[3:])
        elif rest[:2] == ["refs", "tags"] and len(rest) >= 4:
            ref, path = rest[2], "/".join(rest[3:])
            return _set(c, "github", "github.com", owner, repo, "fixed", ref=ref, path=path)
        else:
            ref, path = rest[0], "/".join(rest[1:])
        return _file(c, "github", "github.com", owner, repo, ref, path)

    if host == "github.com" and len(segs) >= 2:
        owner, repo = segs[0], re.sub(r"\.git$", "", segs[1])
        rest = segs[2:]
        if owner.lower() in ("orgs", "users", "settings", "marketplace", "topics", "search", "apps", "sponsors"):
            c.cls = "page"
            return c
        return _forge_rest(c, "github", "github.com", owner, repo, rest)

    if host in FORGEJO_HOSTS and len(segs) >= 2 and segs[0] not in ("user", "explore", "api"):
        owner, repo = segs[0], re.sub(r"\.git$", "", segs[1])
        return _forge_rest(c, "forgejo", host, owner, repo, segs[2:])

    if host in GITLAB_HOSTS and len(segs) >= 2:
        if "-" in segs:
            i = segs.index("-")
            project, rest = segs[:i], segs[i + 1:]
        else:
            project, rest = segs[:2], segs[2:]
        if len(project) < 2:
            c.cls = "page"
            return c
        owner, repo = "/".join(project[:-1]), project[-1]
        return _forge_rest(c, "gitlab", host, owner, repo, rest)

    c.cls = "page"
    return c


def _set(c: Cited, forge, server, owner, repo, cls, item=None, ref=None, path=None) -> Cited:
    c.forge, c.server, c.repo, c.cls, c.item, c.ref, c.path = forge, server, f"{owner}/{repo}", cls, item, ref, path
    if (c.repo or "").lower() in SELF_REPOS:
        c.cls = "self"
    return c


def _file(c, forge, server, owner, repo, ref, path) -> Cited:
    if not path:
        return _set(c, forge, server, owner, repo, "repo")
    return _set(c, forge, server, owner, repo, "fixed" if ref_kind(ref) in ("sha", "tag") else "file", ref=ref, path=path)


def _forge_rest(c: Cited, forge: str, server: str, owner: str, repo: str, rest: list[str]) -> Cited:
    if not rest:
        return _set(c, forge, server, owner, repo, "repo")
    head = rest[0]
    num = rest[1] if len(rest) > 1 and rest[1].isdigit() else None
    if head in ("pull", "pulls", "merge_requests") and num:
        return _set(c, forge, server, owner, repo, "item", item=("pull", int(num)))
    if head == "issues" and num:
        return _set(c, forge, server, owner, repo, "item", item=("issue", int(num)))
    if head in ("commit", "commits") and len(rest) > 1 and SHA.match(rest[1]):
        return _set(c, forge, server, owner, repo, "fixed", ref=rest[1])
    if head in ("compare", "tags") or (head == "releases" and len(rest) > 2 and rest[1] == "tag"):
        return _set(c, forge, server, owner, repo, "fixed")
    if forge == "forgejo" and head in ("src", "raw") and len(rest) >= 4 and rest[1] in ("branch", "commit", "tag"):
        ref, path = rest[2], "/".join(rest[3:])
        if rest[1] != "branch":
            return _set(c, forge, server, owner, repo, "fixed", ref=ref, path=path)
        return _file(c, forge, server, owner, repo, ref, path)
    if head in ("blob", "raw") and len(rest) >= 3:
        return _file(c, forge, server, owner, repo, rest[1], "/".join(rest[2:]))
    return _set(c, forge, server, owner, repo, "repo")


def iter_files(repo: Path):
    for dirpath, dirnames, filenames in os.walk(repo):
        dirnames[:] = sorted(d for d in dirnames if d not in SKIP_DIRS)
        rel_dir = os.path.relpath(dirpath, repo).replace(os.sep, "/")
        rel_dir = "" if rel_dir == "." else rel_dir + "/"
        if rel_dir.startswith(SKIP_PATHS):
            continue
        for name in sorted(filenames):
            if Path(name).suffix.lower() not in SCAN_SUFFIXES:
                continue
            rel = rel_dir + name
            if rel.startswith(SKIP_PATHS):
                continue
            yield rel, Path(dirpath) / name


def harvest(repo: Path) -> dict[str, Cited]:
    """{url: Cited} for every external URL in the repository's research files, in a stable order."""
    found: dict[str, Cited] = {}
    for rel, path in iter_files(repo):
        try:
            if path.stat().st_size > MAX_FILE_BYTES:
                continue
            text = path.read_text(encoding="utf-8", errors="replace")
        except OSError:
            continue
        for m in URL_RX.finditer(text):
            url = _clean(m.group(0))
            host = (urlsplit(url).hostname or "").lower()
            if not host or host in SKIP_HOSTS or "." not in host:
                continue
            c = found.get(url)
            if c is None:
                c = classify(url)
                if c.cls == "self":
                    continue
                found[url] = c
            if rel not in c.files:
                c.files.append(rel)
    return dict(sorted(found.items()))


def by_repo(cited: dict[str, Cited]) -> dict[str, list[Cited]]:
    out: dict[str, list[Cited]] = defaultdict(list)
    for c in cited.values():
        if c.repo_key and c.cls != "self":
            out[c.repo_key].append(c)
    return dict(out)


def summary(cited: dict[str, Cited]) -> dict:
    counts: dict[str, int] = defaultdict(int)
    for c in cited.values():
        counts[c.cls] += 1
    return {"urls": len(cited), "by_class": dict(sorted(counts.items())),
            "hosts": len({c.host for c in cited.values()}), "repositories": len(by_repo(cited))}
