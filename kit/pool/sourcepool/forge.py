"""OpenCrawl adapters for code forges: GitHub, Forgejo (and Gitea) and GitLab.

Each tracked repository is one OpenCrawl source with `channel: api` and `endpoint: <forge>:<owner/name>`; the
source's `pool` dict (built by collect.py) says what to read. Every request goes through OpenCrawl's Fetcher, so the
network guard, per-host spacing, back-off, the block list, the run's time budget and conditional requests (ETag /
Last-Modified: an unchanged GitHub answer costs no rate limit) all apply.

What one source yields (OpenCrawl Records; `meta.record_id` keeps them apart):
  repo      the repository itself: moved, archived, gone, default branch, last push
  release   newest releases (name, date, pre-release, asset names and sizes, the start of the notes)
  tag       newest tags, for projects that ship tags instead of releases
  pull      merged pull/merge requests lately, and every tracked one (state: open, closed, merged)
  issue     issues updated lately, and every tracked one
  commit    commits on the watched branch lately
  file      for each code file the research quotes from a branch: the latest commit that touched it

Nothing is downloaded but metadata: no release assets, no source archives.
"""
from __future__ import annotations

import datetime as dt
import html
import json
import os
import re
import threading
import time
from urllib.parse import quote

from opencrawl.adapters import register
from opencrawl.store import Record

RESERVE = 25                      # GitHub requests kept back for other tools sharing the token
_gh_lock = threading.Lock()
_gh_wait_until = 0.0              # epoch seconds: GitHub said the rate limit is spent until then


class RateLimited(RuntimeError):
    """The forge's API rate limit is spent; the source is retried on a later run."""


def _now() -> dt.datetime:
    return dt.datetime.now(dt.timezone.utc)


def iso(v) -> str | None:
    """ISO 8601 (UTC, seconds) from an API date string; None when missing or unreadable."""
    if not v:
        return None
    try:
        d = dt.datetime.fromisoformat(str(v).replace("Z", "+00:00"))
    except ValueError:
        return None
    if d.tzinfo is None:
        d = d.replace(tzinfo=dt.timezone.utc)
    return d.astimezone(dt.timezone.utc).replace(microsecond=0).isoformat()


_COMMENT = re.compile(r"<!--.{0,4000}?-->", re.S)
_IMAGE = re.compile(r"!\[[^\]]{0,300}\]\([^)]{0,600}\)")
_SPACES = re.compile(r"[ \t]+")
_BLANKS = re.compile(r"\n{3,}")
_LINK = re.compile(r"\[([^\]\n]{0,300})\]\([^)\s]{0,600}(?:\s+\"[^\"\n]{0,200}\")?\)")
_HTML_TAG = re.compile(r"</?[A-Za-z][^>\n]{0,300}>")
_HEADING = re.compile(r"(?m)^[ \t]{0,3}#{1,6}[ \t]+")
_QUOTE = re.compile(r"(?m)^[ \t]{0,3}>[ \t]?")
_LIST = re.compile(r"(?m)^[ \t]{0,6}(?:[-*+]|\d{1,3}[.)])[ \t]+")
_STRONG = re.compile(r"\*\*|__|`+")
_EM = re.compile(r"(?<![\w*])\*(?=\S)([^*\n]{1,300}?)(?<=\S)\*(?![\w*])")


def flatten_md(s: str) -> str:
    """Markdown and HTML as plain text: a link's words without its address, no heading, emphasis or quote marks,
    list items marked with a middle dot (they end up on one line), entities such as &nbsp; decoded. The excerpt
    then reads as a sentence on the phone."""
    s = _LINK.sub(r"\1", s)
    s = _HTML_TAG.sub(" ", s)
    s = _HEADING.sub("", s)
    s = _QUOTE.sub("", s)
    s = _LIST.sub("· ", s)
    s = _EM.sub(r"\1", _STRONG.sub("", s))
    return html.unescape(s).replace("\xa0", " ")


def excerpt(text: str | None, limit: int) -> str:
    """The start of a release note or issue: HTML comments and images dropped, spaces collapsed, cut at a word."""
    s = (text or "")[:20000].replace("\r\n", "\n")
    s = flatten_md(_IMAGE.sub("", _COMMENT.sub("", s)))
    s = _BLANKS.sub("\n\n", _SPACES.sub(" ", s)).strip().removeprefix("· ")
    if len(s) <= limit:
        return s
    cut = s[:limit].rsplit(" ", 1)[0].rstrip(",.;:")
    return cut + " …"


TAG_PAGE_SIZE = 100          # GitHub's and GitLab's largest page
FORGEJO_PAGE_SIZE = 50       # Forgejo's default largest page
TAG_PAGES = 10               # at most this many pages of tags per run (Wine has about 800 tags)
_NUMRUN = re.compile(r"\d+(?:\.\d+)*")
_PRE = re.compile(r"(?i)(rc|alpha|beta|pre|preview|dev|test|nightly)")


def _vkey(s: str) -> list:
    return [(0, int(x), "") if x.isdigit() else (1, 0, x) for x in re.split(r"(\d+)", s or "") if x]


def tag_shape(tag: str) -> tuple:
    """What a project's tag names look like: the text before the version and how many numbers the version has.
    wine-11.23 is ('wine-', 2); wine-20050930 is ('wine-', 1), an old scheme of the same project."""
    m = _NUMRUN.search(tag or "")
    return ((tag or "").lower(), 0) if not m else (tag[:m.start()].lower(), m.group().count(".") + 1)


def tag_order(tag: str) -> tuple:
    """Sort key, newest version last: 2612 > 2609b > 2609, wine-11.0 > wine-11.0-rc1, v0.3.55-preview > v0.3.54."""
    m = _NUMRUN.search(tag or "")
    if not m:
        return ((), 0, _vkey(tag))
    rest = tag[m.end():]
    return (tuple(int(x) for x in m.group().split(".")), 0 if _PRE.search(rest) else 1, _vkey(rest))


def state_of(j: dict) -> str:
    pr = j.get("pull_request") if isinstance(j.get("pull_request"), dict) else {}
    if j.get("merged_at") or j.get("merged") is True or pr.get("merged_at") or pr.get("merged") is True \
            or j.get("state") == "merged":
        return "merged"
    return "open" if j.get("state") in ("open", "opened") else "closed"


def labels_of(j: dict) -> list[str]:
    out = []
    for lab in j.get("labels") or []:
        name = lab.get("name") if isinstance(lab, dict) else lab
        if name:
            out.append(str(name)[:60])
    return sorted(out)[:12]


class Api:
    """URLs and response shapes for one forge."""

    def __init__(self, forge: str, base: str, repo: str):
        self.forge, self.base, self.repo = forge, base.rstrip("/"), repo
        self.pid = quote(repo, safe="")   # GitLab's project id

    # ------------------------------------------------------------------ endpoints
    def repo_url(self):
        return f"{self.base}/projects/{self.pid}" if self.forge == "gitlab" else f"{self.base}/repos/{self.repo}"

    def releases(self, n):
        if self.forge == "gitlab":
            return f"{self.repo_url()}/releases", {"per_page": n}
        return f"{self.repo_url()}/releases", ({"per_page": n} if self.forge == "github" else {"limit": n})

    def tags(self, page: int = 1):
        """One page of tags (TAG_PAGE_SIZE). Forges sort tags by name, not by age, so the pool reads every page."""
        if self.forge == "gitlab":
            return f"{self.repo_url()}/repository/tags", {"per_page": TAG_PAGE_SIZE, "page": page}
        if self.forge == "github":
            return f"{self.repo_url()}/tags", {"per_page": TAG_PAGE_SIZE, "page": page}
        return f"{self.repo_url()}/tags", {"limit": FORGEJO_PAGE_SIZE, "page": page}

    def merged(self, since: str):
        if self.forge == "gitlab":
            return f"{self.repo_url()}/merge_requests", {"state": "merged", "order_by": "updated_at", "sort": "desc",
                                                         "updated_after": since, "per_page": 100}
        if self.forge == "github":
            return f"{self.repo_url()}/pulls", {"state": "closed", "sort": "updated", "direction": "desc", "per_page": 50}
        return f"{self.repo_url()}/pulls", {"state": "closed", "sort": "recentupdate", "limit": 50}

    def updated(self, since: str):
        if self.forge == "gitlab":
            return f"{self.repo_url()}/issues", {"updated_after": since, "order_by": "updated_at", "sort": "desc",
                                                 "per_page": 100}
        if self.forge == "github":
            return f"{self.repo_url()}/issues", {"state": "all", "sort": "updated", "direction": "desc", "since": since,
                                                 "per_page": 100}
        return f"{self.repo_url()}/issues", {"state": "all", "since": since, "limit": 50}

    def item(self, kind: str, n: int):
        if self.forge == "gitlab":
            return f"{self.repo_url()}/{'merge_requests' if kind == 'pull' else 'issues'}/{n}", None
        return f"{self.repo_url()}/issues/{n}", None

    def commits(self, ref: str, since: str | None = None, path: str | None = None, n: int = 30):
        if self.forge == "gitlab":
            p = {"per_page": n}
            if ref:
                p["ref_name"] = ref
            if since:
                p["since"] = since
            if path:
                p["path"] = path
            return f"{self.repo_url()}/repository/commits", p
        if self.forge == "github":
            p = {"per_page": n}
            if ref:
                p["sha"] = ref
            if since:
                p["since"] = since
            if path:
                p["path"] = path
            return f"{self.repo_url()}/commits", p
        p = {"limit": n, "stat": "false", "verification": "false", "files": "false"}
        if ref:
            p["sha"] = ref
        if path:
            p["path"] = path
        return f"{self.repo_url()}/commits", p

    def commit(self, sha: str):
        if self.forge == "gitlab":
            return f"{self.repo_url()}/repository/commits/{sha}", None
        if self.forge == "github":
            return f"{self.repo_url()}/commits/{sha}", None
        return f"{self.repo_url()}/git/commits/{sha}", {"stat": "false", "verification": "false", "files": "false"}

    # ------------------------------------------------------------------ shapes
    def norm_repo(self, j: dict) -> dict:
        if self.forge == "gitlab":
            return {"full_name": j.get("path_with_namespace") or self.repo, "archived": bool(j.get("archived")),
                    "default_branch": j.get("default_branch") or "", "pushed_at": iso(j.get("last_activity_at")),
                    "description": (j.get("description") or "")[:300], "url": j.get("web_url") or ""}
        return {"full_name": j.get("full_name") or self.repo, "archived": bool(j.get("archived")),
                "default_branch": j.get("default_branch") or "",
                "pushed_at": iso(j.get("pushed_at") or j.get("updated_at")),
                "description": (j.get("description") or "")[:300], "url": j.get("html_url") or ""}

    def norm_release(self, j: dict, limit: int) -> dict | None:
        if j.get("draft"):
            return None
        if self.forge == "gitlab":
            links = (j.get("assets") or {}).get("links") or []
            return {"tag": j.get("tag_name") or "", "name": j.get("name") or j.get("tag_name") or "",
                    "published": iso(j.get("released_at") or j.get("created_at")),
                    "prerelease": bool(j.get("upcoming_release")),
                    "url": ((j.get("_links") or {}).get("self")) or "",
                    "body": excerpt(j.get("description"), limit),
                    "assets": [[a.get("name") or "", None] for a in links][:30]}
        return {"tag": j.get("tag_name") or "", "name": j.get("name") or j.get("tag_name") or "",
                "published": iso(j.get("published_at") or j.get("created_at")),
                "prerelease": bool(j.get("prerelease")), "url": j.get("html_url") or "",
                "body": excerpt(j.get("body"), limit),
                "assets": [[a.get("name") or "", a.get("size")] for a in j.get("assets") or []][:30]}

    def norm_tag(self, j: dict) -> dict:
        c = j.get("commit") or {}
        return {"tag": j.get("name") or "", "sha": (c.get("sha") or c.get("id") or "")[:40],
                "date": iso(c.get("created") or c.get("created_at") or c.get("committed_date"))}

    def norm_item(self, j: dict, limit: int) -> dict:
        if self.forge == "gitlab":
            kind = "pull" if "merge_status" in j or "source_branch" in j else "issue"
            number, url, body = j.get("iid"), j.get("web_url"), j.get("description")
        else:
            kind = "pull" if j.get("pull_request") is not None or "merged_at" in j or "head" in j else "issue"
            number, url, body = j.get("number"), j.get("html_url"), j.get("body")
        pr = j.get("pull_request") if isinstance(j.get("pull_request"), dict) else {}
        return {"kind": kind, "number": int(number or 0), "title": (j.get("title") or "")[:300],
                "state": state_of(j), "created": iso(j.get("created_at")), "updated": iso(j.get("updated_at")),
                "closed": iso(j.get("closed_at")), "merged": iso(j.get("merged_at") or pr.get("merged_at")),
                "labels": labels_of(j), "draft": bool(j.get("draft") or j.get("work_in_progress")),
                "url": url or "", "body": excerpt(body, limit)}

    def norm_commit(self, j: dict) -> dict:
        if self.forge == "gitlab":
            return {"sha": (j.get("id") or "")[:40], "title": (j.get("title") or "")[:200],
                    "date": iso(j.get("committed_date") or j.get("created_at")), "url": j.get("web_url") or ""}
        c = j.get("commit") or {}
        msg = c.get("message") or j.get("message") or ""
        who = c.get("committer") or c.get("author") or j.get("committer") or {}
        return {"sha": (j.get("sha") or "")[:40], "title": msg.strip().split("\n", 1)[0][:200],
                "date": iso(who.get("date") or j.get("created")), "url": j.get("html_url") or ""}


# ---------------------------------------------------------------------------------------------- fetching
class Ctx:
    """One crawl of one repository: the fetcher, auth, the rate limit, and problems met along the way."""

    def __init__(self, fetcher, src: dict, cfg: dict, frontier):
        self.fetcher, self.src, self.cfg, self.frontier = fetcher, src, cfg, frontier
        self.forge = cfg["forge"]
        self.api = Api(self.forge, cfg["api"], cfg["repo"])
        self.problems: list[str] = []
        self.headers = {"Accept": "application/json"}
        if self.forge == "github":
            self.headers = {"Accept": "application/vnd.github+json", "X-GitHub-Api-Version": "2022-11-28"}
            token = os.environ.get(cfg.get("token_env") or "GITHUB_TOKEN") or ""
            if token and cfg["api"].startswith("https://api.github.com"):
                self.headers["Authorization"] = f"Bearer {token}"

    def get(self, url: str, params: dict | None = None):
        """(status, json or None). Raises RateLimited when the forge's API budget is spent."""
        global _gh_wait_until
        if self.forge == "github":
            with _gh_lock:
                if time.time() < _gh_wait_until:
                    raise RateLimited("GitHub's API rate limit is spent until "
                                      + time.strftime("%H:%M UTC", time.gmtime(_gh_wait_until)))
        r = self.fetcher.get(url, params=params, headers=self.headers)
        if self.forge == "github" and not r.not_modified:
            remaining, reset = r.headers.get("x-ratelimit-remaining"), r.headers.get("x-ratelimit-reset")
            limited = r.status in (403, 429) and b"rate limit" in r.content[:2000].lower()
            if limited or (remaining is not None and str(remaining).isdigit() and int(remaining) < RESERVE):
                until = float(reset) if reset and str(reset).isdigit() else time.time() + 3600
                with _gh_lock:
                    _gh_wait_until = max(_gh_wait_until, until)
                if limited:
                    raise RateLimited("GitHub's API rate limit is spent (set GITHUB_TOKEN for 5,000 requests an hour)")
        if r.status != 200:
            return r.status, None
        try:
            return 200, r.json()
        except ValueError:
            self.problems.append(f"not JSON: {url}")
            return r.status, None

    def checked(self, url: str, status: int):
        if self.frontier is not None:
            self.frontier.mark_url(url, status, self.src["id"])

    def last_checked(self, url: str) -> float | None:
        """Days since this API address was last read (None: never)."""
        if self.frontier is None:
            return None
        seen = self.frontier.url_seen(url)
        if not seen or not seen.get("fetched_at"):
            return None
        age = _now() - dt.datetime.fromisoformat(seen["fetched_at"])
        return age.total_seconds() / 86400


def item_key(forge: str, kind: str, number: int) -> str:
    """How the pool names a pull request or issue. GitLab numbers merge requests (!) and issues (#) apart; GitHub
    and Forgejo share one sequence, so the number alone names either."""
    if forge == "gitlab":
        return f"{'!' if kind == 'pull' else '#'}{int(number)}"
    return f"#{int(number)}"


def web_item(forge: str, web: str, kind: str, number: int) -> str:
    if forge == "gitlab":
        return f"{web}/-/{'merge_requests' if kind == 'pull' else 'issues'}/{number}"
    if forge == "forgejo":
        return f"{web}/{'pulls' if kind == 'pull' else 'issues'}/{number}"
    return f"{web}/{'pull' if kind == 'pull' else 'issues'}/{number}"


def web_file(forge: str, web: str, ref: str, path: str) -> str:
    if forge == "gitlab":
        return f"{web}/-/blob/{ref}/{path}"
    if forge == "forgejo":
        return f"{web}/src/branch/{ref}/{path}"
    return f"{web}/blob/{ref}/{path}"


def web_tag(forge: str, web: str, tag: str) -> str:
    if forge == "gitlab":
        return f"{web}/-/tags/{tag}"
    if forge == "forgejo":
        return f"{web}/src/tag/{tag}"
    return f"{web}/releases/tag/{tag}"


def _rec(sid: str, kind: str, url: str, rid: str, label: str, title: str = "", text: str = "",
         published: str | None = None, **meta) -> Record:
    meta = {k: v for k, v in meta.items() if v not in (None, "", [], {})}
    meta["record_id"] = rid
    meta["label"] = label
    return Record(sid, kind, url, title=title, text=text, published=published, channel="api", meta=meta,
                  evidence="primary" if label in ("doc", "vendor") else "reported")


def _item_record(sid: str, forge: str, it: dict, files: list[str] | None = None, tracked: bool = False) -> Record:
    label = "doc" if it["state"] == "merged" else "report"
    return _rec(sid, it["kind"], it["url"], item_key(forge, it["kind"], it["number"]), label, title=it["title"],
                text=it["body"], published=it["created"], number=it["number"], state=it["state"],
                updated=it["updated"], closed=it["closed"], merged=it["merged"], labels=it["labels"],
                draft=it["draft"] or None, cited_in=files or None, tracked=tracked or None)


def _previous_items(frontier, sid: str) -> dict:
    """{item key: state} of the pull requests and issues this source already holds."""
    if frontier is None:
        return {}
    out = {}
    try:
        rows = frontier.raw("source_id=? AND kind IN ('pull','issue')", (sid,), cols="meta")
    except Exception:  # noqa: BLE001 — a store without these rows is fine
        return {}
    for row in rows:
        try:
            m = json.loads(row["meta"] or "{}")
        except ValueError:
            continue
        if m.get("record_id"):
            out[m["record_id"]] = m.get("state")
    return out


def crawl_repo(fetcher, src, client, since, modified_since, ctx, limits):
    cfg = src["pool"]
    sid = src["id"]
    frontier = getattr(ctx, "frontier", None)
    c = Ctx(fetcher, src, cfg, frontier)
    api = c.api
    lim = cfg.get("limits", {})
    excerpt_chars = int(lim.get("excerpt_chars", 600))
    collect = cfg.get("collect", {})
    recent_days = float(cfg.get("recent_days", 30))
    window = iso(modified_since) if modified_since else None
    floor = (_now() - dt.timedelta(days=recent_days)).replace(microsecond=0).isoformat()
    if window:   # an hour of overlap so nothing falls between two runs
        window = (dt.datetime.fromisoformat(window) - dt.timedelta(hours=1)).isoformat()
        window = max(window, floor)
    else:
        window = floor

    # ---- the repository
    st, j = c.get(api.repo_url())
    repo_meta = {"status": "ok"}
    if st in (404, 410):
        yield _rec(sid, "repo", src["url"], "repo", cfg.get("label", "doc"), title=cfg["repo"], status="gone",
                   http=st)
        return
    if st != 200 or not isinstance(j, dict):
        raise RuntimeError(f"the repository answered HTTP {st}")
    info = api.norm_repo(j)
    if info["full_name"].lower() != cfg["repo"].lower():
        repo_meta.update(status="moved", moved_to=info["full_name"])
        api = c.api = Api(c.forge, cfg["api"], info["full_name"])
    if info["archived"]:
        repo_meta["archived"] = True
    default_branch = info["default_branch"]
    branch = cfg.get("branch") or default_branch

    # ---- releases (and tags)
    n = int(lim.get("releases", 10))
    have_releases = False
    if collect.get("releases", True):
        url, params = api.releases(n)
        st, rows = c.get(url, params)
        if st == 200 and isinstance(rows, list):
            for row in rows:
                rel = api.norm_release(row, excerpt_chars)
                if not rel or not rel["tag"]:
                    continue
                have_releases = True
                yield _rec(sid, "release", rel["url"] or f"{src['url']}/releases", f"release:{rel['tag']}", "doc",
                           title=rel["name"], text=rel["body"], published=rel["published"], tag=rel["tag"],
                           prerelease=rel["prerelease"] or None, assets=rel["assets"])
        elif st not in (404,):
            c.problems.append(f"releases: HTTP {st}")
    if collect.get("tags") or (collect.get("tags_if_no_releases", True) and not have_releases):
        rows, st = [], 0
        for page in range(1, TAG_PAGES + 1):
            url, params = api.tags(page)
            st, got = c.get(url, params)
            if st != 200 or not isinstance(got, list):
                break
            rows += got
            if len(got) < (FORGEJO_PAGE_SIZE if c.forge == "forgejo" else TAG_PAGE_SIZE):
                break
        if rows:
            st = 200
            shape = tag_shape(str(cfg.get("known_tag") or "")) if cfg.get("known_tag") else None
            every = [t for t in (api.norm_tag(row) for row in rows) if t["tag"]]
            found = [t for t in every if shape is None or tag_shape(t["tag"]) == shape] or every
            found.sort(key=lambda t: tag_order(t["tag"]), reverse=True)
            for i, t in enumerate(found[:n]):
                if not t["date"] and t["sha"] and i < 3 and cfg.get("tag_dates", True):
                    curl, cparams = api.commit(t["sha"])
                    cst, cj = c.get(curl, cparams)
                    if cst == 200 and isinstance(cj, dict):
                        t["date"] = api.norm_commit(cj).get("date") or iso(cj.get("created"))
                yield _rec(sid, "tag", web_tag(c.forge, src["url"], t["tag"]), f"tag:{t['tag']}", "doc", title=t["tag"],
                           published=t["date"], tag=t["tag"], sha=t["sha"][:12])
        elif st not in (200, 404):
            c.problems.append(f"tags: HTTP {st}")

    tracked = {item_key(c.forge, k, int(num)): (k, int(num), files) for k, num, files in cfg.get("items", [])}
    emitted: set[str] = set()

    def note(it: dict) -> Record:
        """The record for an item met in a list; a tracked one counts as checked for this run."""
        key = item_key(c.forge, it["kind"], it["number"])
        emitted.add(key)
        if key in tracked:
            kind, num, _ = tracked[key]
            c.checked(api.item(kind, num)[0], 200)
        return _item_record(sid, c.forge, it, tracked.get(key, (None, None, None))[2], key in tracked)

    # ---- merged pull / merge requests lately
    if collect.get("pulls"):
        url, params = api.merged(window)
        st, rows = c.get(url, params)
        if st == 200 and isinstance(rows, list):
            for row in rows:
                it = api.norm_item(row, excerpt_chars)
                it["kind"] = "pull"
                if (it["updated"] or "") < window:
                    break
                if it["state"] != "merged":
                    continue
                yield note(it)
        else:
            c.problems.append(f"merged pull requests: HTTP {st}")

    # ---- issues (and pull requests) updated lately
    if collect.get("issues"):
        url, params = api.updated(window)
        pages = 0
        while url and pages < 3:
            st, rows = c.get(url, params)
            pages += 1
            if st != 200 or not isinstance(rows, list):
                c.problems.append(f"updated issues: HTTP {st}")
                break
            for row in rows:
                it = api.norm_item(row, excerpt_chars)
                if item_key(c.forge, it["kind"], it["number"]) in emitted:
                    continue
                yield note(it)
            if len(rows) < int(params.get("per_page") or params.get("limit") or 50):
                break
            params = dict(params, page=pages + 1)

    # ---- tracked items: the ones the research cites and the registry's `track`
    prev = _previous_items(frontier, sid)
    todo = []
    for key, (kind, num, files) in tracked.items():
        if key in emitted:
            continue
        url, params = api.item(kind, num)
        age = c.last_checked(url)
        state = prev.get(key)
        # open items every run; closed or merged ones (they can be reopened) once a week; never-read ones first
        due_days = 0 if state in (None, "open") else 7
        if age is not None and age < due_days:
            continue
        todo.append((age if age is not None else 1e9, kind, num, files, url, params))
    todo.sort(key=lambda t: -t[0])
    for _, kind, num, files, url, params in todo[: int(lim.get("tracked_per_run", 150))]:
        st, j = c.get(url, params)
        c.checked(url, st)
        if st == 200 and isinstance(j, dict):
            it = api.norm_item(j, excerpt_chars)
            if c.forge == "gitlab":
                it["kind"] = kind
            it["number"] = num
            yield _item_record(sid, c.forge, it, files, True)
        elif st in (404, 410):
            yield _rec(sid, kind, web_item(c.forge, src["url"], kind, num), item_key(c.forge, kind, num), "report",
                       title=item_key(c.forge, kind, num), number=num, state="gone", http=st, cited_in=files,
                       tracked=True)
        else:
            c.problems.append(f"#{num}: HTTP {st}")

    # ---- commits on the watched branch lately
    if collect.get("commits") and branch:
        url, params = api.commits(branch, since=window if c.forge != "forgejo" else None, n=30)
        st, rows = c.get(url, params)
        if st == 200 and isinstance(rows, list):
            for row in rows:
                cm = api.norm_commit(row)
                if not cm["sha"] or (cm["date"] or "") < window:
                    continue
                yield _rec(sid, "commit", cm["url"] or f"{src['url']}/commit/{cm['sha']}", f"commit:{cm['sha']}",
                           "doc", title=cm["title"], published=cm["date"], sha=cm["sha"][:12], branch=branch)
        else:
            c.problems.append(f"commits on {branch}: HTTP {st}")

    # ---- code files the research quotes from a branch: the latest commit that touched each
    files = cfg.get("files", [])
    if files:
        file_days = float(cfg.get("file_days", 3))
        queue = []
        for ref, path, cited_in in files:
            url, params = api.commits(ref, path=path, n=1)
            key_url = f"{url}?ref={quote(ref)}&path={quote(path)}"
            age = c.last_checked(key_url)
            if age is not None and age < file_days:
                continue
            queue.append((age if age is not None else 1e9, ref, path, cited_in, url, params, key_url))
        queue.sort(key=lambda t: -t[0])
        for _, ref, path, cited_in, url, params, key_url in queue[: int(lim.get("files_per_run", 60))]:
            st, rows = c.get(url, params)
            c.checked(key_url, st)
            web = web_file(c.forge, src["url"], ref, path)
            if st == 200 and isinstance(rows, list) and rows:
                cm = api.norm_commit(rows[0])
                yield _rec(sid, "file", web, f"file:{ref}:{path}", "doc", title=path, published=cm["date"], path=path,
                           ref=ref, commit=cm["sha"][:12], commit_title=cm["title"], commit_url=cm["url"],
                           cited_in=cited_in)
            elif st in (404, 422) or (st == 200 and not rows):
                yield _rec(sid, "file", web, f"file:{ref}:{path}", "doc", title=path, path=path, ref=ref, status="gone",
                           cited_in=cited_in)
            else:
                c.problems.append(f"{path}: HTTP {st}")

    yield _rec(sid, "repo", info["url"] or src["url"], "repo", cfg.get("label", "doc"), title=info["full_name"],
               text=info["description"], published=info["pushed_at"], default_branch=default_branch,
               problems=c.problems[:20] or None, **repo_meta)


class ForgeAdapter:
    """An OpenCrawl adapter (see opencrawl/adapters/__init__.py) for one kind of forge."""

    def __init__(self, name: str):
        self.NAME = name

    def detect(self, src, home_html, hints):
        return None          # sources are pinned by collect.py; nothing is detected by probing

    def probe(self, fetcher, src, client):
        return 1

    def crawl(self, fetcher, src, client, since, modified_since, ctx, limits):
        yield from crawl_repo(fetcher, src, client, since, modified_since, ctx, limits)

    def shard_key(self, src):
        from urllib.parse import urlsplit
        return urlsplit(src.get("pool", {}).get("api", "")).hostname


GITHUB = register(ForgeAdapter("github"))
FORGEJO = register(ForgeAdapter("forgejo"))
GITLAB = register(ForgeAdapter("gitlab"))
