#!/usr/bin/env python3
"""Check the expert knowledge base against the pinned upstream source trees.

For every Markdown file given, the checker verifies that:

  1. a path written in a `code span` exists in the project's pinned tree;
  2. a code-like identifier in a `code span` occurs somewhere in that tree;
  3. a commit hash in a `code span` exists in the project's local git history;
  4. a fenced block marked `src=<path>` is a verbatim excerpt of that file;
  5. a relative link to another knowledge-base file resolves (file and heading).

It cannot tell whether a sentence is true. It only proves that the names a
sentence leans on are real at the pin, which is where invented detail shows up
first.

Usage (run from the repository root; -I keeps Python from loading code out of
the source trees):

  python3 -I expert/tools/check_anchors.py expert/mesa/05-turnip-architecture.md
  python3 -I expert/tools/check_anchors.py --all
  EXPERT_SRC=/path/to/sources python3 -I expert/tools/check_anchors.py --all

The sources are the trees that tools/fetch_sources.sh clones (see pins.json).
Exit status is 1 when any ERROR is reported.

Silencing a name that is right but cannot be found (a name generated at build
time, a new name a recipe proposes, a name from another project):

  <!-- anchors-ignore: NAME_ONE NameTwo some/path.c | why these are fine -->
"""

import argparse
import fnmatch
import json
import os
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent  # the expert/ folder
PINS = json.loads((ROOT / "pins.json").read_text(encoding="utf-8"))["projects"]

IDENT = re.compile(rb"[A-Za-z_][A-Za-z0-9_]{3,}")
TOKEN = re.compile(r"[A-Za-z_][A-Za-z0-9_]*")
CODE_SPAN = re.compile(r"(?<!`)`([^`\n]+)`(?!`)")
FENCE = re.compile(r"^\s*(```+|~~~+)\s*(.*)$")
LINK = re.compile(r"(?<!\!)\[[^\]\n]*\]\(([^)\s]+)\)")
IGNORE = re.compile(r"<!--\s*anchors-ignore:\s*(.*?)-->", re.S)
HEADING = re.compile(r"^(#{1,6})\s+(.*?)\s*#*\s*$")
PATH_CHARS = re.compile(r"^[A-Za-z0-9_.+\-/*{},\[\]?]+$")
SOURCE_EXT = (
    "c cc cpp cxx h hh hpp hxx inc inl def py rs kt kts java S s asm json xml in txt toml conf "
    "build md rst glsl comp vert frag geom tesc tese hlsl cmake gradle ini sh yml yaml mm m "
    "pl lua csv options cfg ld map spv spvasm nir mako c.in h.in py.in ui qrc ts"
).split()
BASENAME = re.compile(r"^[A-Za-z0-9_.+\-]+\.(" + "|".join(re.escape(e) for e in SOURCE_EXT) + r")$")
GENERATED_PREFIXES = ("fex_", "a2xx_", "a3xx_", "a4xx_", "a5xx_", "a6xx_", "a7xx_", "a8xx_", "reg_")
MAX_INDEX_FILE = 16 * 1024 * 1024


def local_path_exists(p):
    """A path in this repository: relative to its root or to the expert/ folder."""
    p = p.strip("/")
    if any(c in p for c in "*?["):
        return any(True for _ in ROOT.parent.glob(p)) or any(True for _ in ROOT.glob(p))
    return (ROOT.parent / p).exists() or (ROOT / p).exists()


def local_basename_exists(name):
    return any(True for _ in ROOT.rglob(name))


def local_identifiers():
    found = set()
    for f in list((ROOT / "tools").glob("*")) + [ROOT / "pins.json"]:
        try:
            found.update(t.decode("latin-1") for t in IDENT.findall(f.read_bytes()))
        except OSError:
            pass
    return found


LOCAL_IDENTS = None


def run(cmd, cwd):
    return subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, check=False)


class Tree:
    """One pinned source tree: its paths, its identifiers and its history."""

    def __init__(self, name, path):
        self.name = name
        self.path = path
        self.files = set()
        self.dirs = set()
        self.basenames = set()
        self.idents = set()
        self._lower = None
        self._lines = {}
        self.head = ""

    def load(self, index_dir, rebuild=False):
        self.head = run(["git", "rev-parse", "HEAD"], self.path).stdout.strip()
        if not self.head:
            raise SystemExit(f"{self.path} is not a git checkout: run expert/tools/fetch_sources.sh")
        listing = run(["git", "ls-files", "--recurse-submodules"], self.path).stdout.splitlines()
        for f in listing:
            self.files.add(f)
            self.basenames.add(f.rsplit("/", 1)[-1])
            parts = f.split("/")[:-1]
            for i in range(1, len(parts) + 1):
                self.dirs.add("/".join(parts[:i]))
        cache = index_dir / f"{self.name}-{self.head[:16]}.idents"
        if cache.exists() and not rebuild:
            self.idents = set(cache.read_text(encoding="latin-1").split("\n"))
            return
        sys.stderr.write(f"indexing {self.name} ({len(listing)} files) ...\n")
        found = set()
        for f in listing:
            p = self.path / f
            try:
                if not p.is_file() or p.stat().st_size > MAX_INDEX_FILE:
                    continue
                data = p.read_bytes()
            except OSError:
                continue
            if b"\0" in data[:4096]:
                continue
            found.update(IDENT.findall(data))
        self.idents = {t.decode("latin-1") for t in found}
        index_dir.mkdir(parents=True, exist_ok=True)
        cache.write_text("\n".join(sorted(self.idents)), encoding="latin-1")

    @property
    def lower(self):
        if self._lower is None:
            self._lower = {t.lower() for t in self.idents}
        return self._lower

    def has_path(self, p):
        p = p.strip("/")
        if any(c in p for c in "*?["):
            return any(fnmatch.fnmatchcase(f, p) for f in self.files) or any(
                fnmatch.fnmatchcase(d, p) for d in self.dirs
            )
        return p in self.files or p in self.dirs

    def norm_lines(self, p):
        if p not in self._lines:
            try:
                text = (self.path / p).read_text(encoding="utf-8", errors="replace")
            except OSError:
                text = ""
            self._lines[p] = {" ".join(l.split()) for l in text.splitlines()}
        return self._lines[p]

    def has_commits(self, hashes):
        """Return the subset of hashes that name a commit in the local history."""
        if not hashes:
            return set()
        feed = "".join(f"{h}^{{commit}}\n" for h in hashes)
        out = subprocess.run(
            ["git", "cat-file", "--batch-check"], cwd=self.path, input=feed, capture_output=True, text=True
        ).stdout.splitlines()
        ok = set()
        for h, line in zip(hashes, out):
            if line.endswith(" missing") or "ambiguous" in line:
                continue
            if " commit" in line:
                ok.add(h)
        return ok


def expand_braces(p):
    m = re.search(r"\{([^{}]*)\}", p)
    if not m:
        return [p]
    out = []
    for alt in m.group(1).split(","):
        out.extend(expand_braces(p[: m.start()] + alt + p[m.end():]))
    return out


def looks_like_path(s):
    if "://" in s or s[0] in "/~-$" or s.startswith(("./", "../")) or "/" not in s or not PATH_CHARS.match(s):
        return False
    last = s.rstrip("/").rsplit("/", 1)[-1]
    has_ext = re.search(r"\.[A-Za-z0-9_]{1,8}$", last) is not None
    return has_ext or s.endswith("/") or s.count("/") >= 2


def is_commit(s):
    return (
        8 <= len(s) <= 40
        and re.fullmatch(r"[0-9a-f]+", s) is not None
        and re.search(r"[0-9]", s) is not None
        and re.search(r"[a-f]", s) is not None
    )


def code_like(tok):
    core = tok.strip("_")
    if len(core) < 4:
        return False
    if "_" in core:
        return True
    if re.search(r"[a-z][A-Z]", core):
        return True
    return core.isupper() and len(core) >= 6


def slugify(heading):
    h = re.sub(r"<[^>]+>", "", heading)
    h = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", h)
    h = h.replace("`", "").replace("*", "")
    h = h.strip().lower()
    h = re.sub(r"[^\w\- ]", "", h, flags=re.UNICODE)
    return h.replace(" ", "-")


_slug_cache = {}


def heading_slugs(md_path):
    if md_path not in _slug_cache:
        slugs, seen, in_fence = set(), {}, False
        try:
            lines = md_path.read_text(encoding="utf-8").splitlines()
        except OSError:
            lines = []
        for line in lines:
            if FENCE.match(line):
                in_fence = not in_fence
                continue
            if in_fence:
                continue
            for m in re.finditer(r'<a\s+(?:name|id)="([^"]+)"', line):
                slugs.add(m.group(1))
            m = HEADING.match(line)
            if m:
                s = slugify(m.group(2))
                n = seen.get(s, 0)
                seen[s] = n + 1
                slugs.add(s if n == 0 else f"{s}-{n}")
        _slug_cache[md_path] = slugs
    return _slug_cache[md_path]


def projects_for(md_path):
    try:
        rel = md_path.resolve().relative_to(ROOT)
    except ValueError:
        return list(PINS)
    first = rel.parts[0] if len(rel.parts) > 1 else ""
    return [first] if first in PINS else list(PINS)


def check_file(md_path, trees, all_trees):
    text = md_path.read_text(encoding="utf-8")
    ignore = set()
    for m in IGNORE.finditer(text):
        ignore.update(m.group(1).split("|")[0].split())
    errors, notes, stats = [], [], {"paths": 0, "identifiers": 0, "commits": 0, "excerpts": 0, "links": 0}
    commits = {}
    lines = text.splitlines()
    in_fence, fence_src, fence_start, fence_body = False, None, 0, []

    def find_path(p):
        return any(t.has_path(q) for t in trees for q in expand_braces(p))

    for no, line in enumerate(lines, 1):
        fm = FENCE.match(line)
        if fm:
            if not in_fence:
                in_fence, fence_start, fence_body = True, no, []
                sm = re.search(r"src=(\S+)", fm.group(2))
                fence_src = sm.group(1) if sm else None
            else:
                in_fence = False
                if fence_src:
                    pool = trees
                    if ":" in fence_src and fence_src.split(":", 1)[0] in PINS:
                        want, fence_src = fence_src.split(":", 1)
                        pool = [t for t in all_trees if t.name == want]
                    owners = [t for t in pool if fence_src in t.files]
                    if not owners:
                        errors.append((fence_start, f"excerpt source not in tree: {fence_src}"))
                    else:
                        best = None
                        for owner in owners:
                            have = owner.norm_lines(fence_src)
                            bad = []
                            for off, raw in enumerate(fence_body, 1):
                                n = " ".join(raw.split())
                                if not n or n in ("...", "\u2026") or re.fullmatch(r"(//|#|/\*)\s*(\.\.\.|\u2026).*", n):
                                    continue
                                if n not in have:
                                    bad.append((fence_start + off, raw.strip()))
                            if best is None or len(bad) < len(best):
                                best = bad
                        if best:
                            for ln, raw in best[:5]:
                                errors.append((ln, f"line is not in {fence_src}: {raw[:90]}"))
                            if len(best) > 5:
                                errors.append((fence_start, f"... and {len(best) - 5} more lines not in {fence_src}"))
                        else:
                            stats["excerpts"] += 1
            continue
        if in_fence:
            fence_body.append(line)
            continue

        for m in LINK.finditer(CODE_SPAN.sub("", line)):
            target = m.group(1)
            if re.match(r"[a-z][a-z0-9+.\-]*:", target):
                continue
            path_part, _, frag = target.partition("#")
            dest = md_path if not path_part else (md_path.parent / path_part)
            if not dest.exists():
                errors.append((no, f"link target does not exist: {target}"))
                continue
            if frag and dest.is_file() and dest.suffix == ".md" and frag not in heading_slugs(dest.resolve()):
                errors.append((no, f"link heading not found: {target}"))
                continue
            stats["links"] += 1

        for m in CODE_SPAN.finditer(line):
            span = m.group(1).strip()
            if not span or span in ignore:
                continue
            if is_commit(span):
                commits.setdefault(span, no)
                continue
            if re.fullmatch(r"[^\s:]+\.[A-Za-z0-9_]{1,8}:\d+(-\d+)?", span):
                errors.append((no, f"line numbers rot, cite a symbol instead: `{span}`"))
                continue
            if looks_like_path(span):
                if find_path(span) or local_path_exists(span):
                    stats["paths"] += 1
                else:
                    errors.append((no, f"path not in tree: `{span}`"))
                continue
            if BASENAME.match(span):
                if any(span in t.basenames for t in trees) or local_basename_exists(span):
                    stats["paths"] += 1
                else:
                    errors.append((no, f"no file with this name in tree: `{span}`"))
                continue
            for tok in TOKEN.findall(span):
                if tok in ignore or not code_like(tok):
                    continue
                if any(tok in t.idents for t in trees) or tok in LOCAL_IDENTS:
                    stats["identifiers"] += 1
                    continue
                low = tok.lower()
                cands = [low] + [low[len(p):] for p in GENERATED_PREFIXES if low.startswith(p)]
                if any(c in t.lower for t in trees for c in cands if len(c) >= 4):
                    notes.append((no, f"found only case-insensitively or behind a generated prefix: `{tok}`"))
                    stats["identifiers"] += 1
                    continue
                other = [t.name for t in all_trees if t not in trees and tok in t.idents]
                if other:
                    notes.append((no, f"not in this project's tree, found in {'/'.join(other)}: `{tok}`"))
                    stats["identifiers"] += 1
                    continue
                errors.append((no, f"identifier not in tree: `{tok}`"))

    if in_fence:
        errors.append((fence_start, "code fence is never closed"))
    if commits:
        left = set(commits)
        for t in trees:
            left -= t.has_commits(sorted(left))
        stats["commits"] = len(commits) - len(left)
        for h in sorted(left, key=lambda h: commits[h]):
            errors.append((commits[h], f"commit not in local history: `{h}`"))
    head = "\n".join(lines[:12])
    pm = re.search(r"\*\*Pin:\*\*\s*`([0-9a-f]{7,40})`", head)
    if pm and len(trees) == 1:
        want = PINS[trees[0].name]["commit"]
        if not want.startswith(pm.group(1)) and not pm.group(1).startswith(want[:12]):
            notes.append((1, f"file was last read at `{pm.group(1)}`; pins.json is at `{want[:12]}`: names are checked at the new pin, statements were not re-read"))
    if len(lines) > 700:
        notes.append((len(lines), f"file is {len(lines)} lines; keep files under about 600 so two or three fit in one read"))
    return errors, notes, stats


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("files", nargs="*", help="Markdown files to check")
    ap.add_argument("--all", action="store_true", help="check every .md under expert/")
    ap.add_argument("--src", default=os.environ.get("EXPERT_SRC", str(Path.home() / ".cache" / "expert-src")),
                    help="folder holding the cloned trees (default: $EXPERT_SRC or ~/.cache/expert-src)")
    ap.add_argument("--rebuild-index", action="store_true", help="rebuild the identifier index")
    ap.add_argument("--notes", action="store_true", help="also print notes (soft matches)")
    args = ap.parse_args()

    files = [Path(f) for f in args.files]
    if args.all:
        files = sorted(p for p in ROOT.rglob("*.md"))
    if not files:
        ap.error("give Markdown files or --all")

    src = Path(args.src)
    trees = {}
    for name, pin in PINS.items():
        d = src / pin["dir"]
        if not d.is_dir():
            raise SystemExit(f"missing source tree {d}: run expert/tools/fetch_sources.sh {src}")
        t = Tree(name, d)
        t.load(src / ".expert-index", args.rebuild_index)
        if not t.head.startswith(pin["commit"][:12]):
            sys.stderr.write(f"warning: {name} is at {t.head[:12]}, pins.json says {pin['commit'][:12]}\n")
        trees[name] = t

    global LOCAL_IDENTS
    LOCAL_IDENTS = local_identifiers()
    failed = 0
    for f in files:
        wanted = [trees[p] for p in projects_for(f)]
        errors, notes, stats = check_file(f, wanted, list(trees.values()))
        try:
            shown = f.resolve().relative_to(ROOT.parent)
        except ValueError:
            shown = f
        summary = ", ".join(f"{v} {k}" for k, v in stats.items())
        print(f"{shown}: {summary} ok; {len(errors)} errors, {len(notes)} notes")
        for no, msg in sorted(errors):
            print(f"  ERROR line {no}: {msg}")
        if args.notes:
            for no, msg in sorted(notes):
                print(f"  note  line {no}: {msg}")
        failed += bool(errors)
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
