"""OpenCrawl adapters for the open web: watched pages, news feeds, and the check that cited pages still open.

  pagewatch:<id>   one page from pages.yaml: its main text, so the report can show which lines changed
  newsfeed:<id>    one RSS or Atom feed from feeds.yaml: only items that match the keywords are kept
  links:<host>     every page the research cites on one site: does it still open, or did it move

All requests go through OpenCrawl's Fetcher: robots.txt, the network guard, per-host spacing, back-off, the block
list and the run's time budget apply. A feed is read, not the articles it points to.
"""
from __future__ import annotations

import datetime as dt
import email.utils
import hashlib
import re
from urllib.parse import urlsplit

from opencrawl import extract
from opencrawl.adapters import register
from opencrawl.fetch import Blocked, Disallowed, OutOfTime, TooLarge
from opencrawl.feeds import parse_feed
from opencrawl.store import Record

from .forge import excerpt, iso
from .textmatch import WordSet, haystack, phrases

MAX_PAGE_CHARS = 200_000
_LINK = re.compile(r"\[([^\]]{0,500})\]\([^)]{0,2000}\)")
_MARKS = re.compile(r"[*`]+")
_TAGS = re.compile(r"<[^>]{0,2000}>")


def _days_since(stamp: str | None) -> float | None:
    if not stamp:
        return None
    try:
        t = dt.datetime.fromisoformat(stamp)
    except ValueError:
        return None
    if t.tzinfo is None:
        t = t.replace(tzinfo=dt.timezone.utc)
    return (dt.datetime.now(dt.timezone.utc) - t).total_seconds() / 86400


def page_text(r) -> tuple[str, str]:
    """(title, text) of a fetched page: the main content as plain lines, so two readings can be compared."""
    ctype = r.content_type
    head = r.content[:2000].lower()
    if "html" in ctype or (not ctype and (b"<html" in head or b"<!doctype html" in head)):
        title, md = extract.html_to_markdown(r.text, r.url)
        text = _MARKS.sub("", _LINK.sub(r"\1", md))
    elif ctype.startswith("text/") or "json" in ctype or "xml" in ctype:
        title, text = "", r.text
    else:
        return "", ""
    lines = [" ".join(line.split()) for line in text.splitlines()]
    text = "\n".join(line for line in lines if line)
    return " ".join((title or "").split())[:300], text[:MAX_PAGE_CHARS]


def text_hash(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8", "replace")).hexdigest()[:16]


def bot_check(r) -> str:
    """Why this answer is a bot check and not the page ("" when it is not). OpenCrawl 1.0 and 1.1 recognise
    challenges sent as 401, 403, 429 or 503; AWS WAF sends its challenge as HTTP 202 and its CAPTCHA as 405
    (NFL Street Reborn's site, 3 Dec 2026). A web page is never sent as 202."""
    headers = {str(k).lower(): v for k, v in (getattr(r, "headers", None) or {}).items()}
    waf = headers.get("x-amzn-waf-action") or ""
    if r.status == 202 or (r.status == 405 and (waf or b"awswaf" in (r.content or b"")[:6000])):
        return f"HTTP {r.status} bot check" + (f" (AWS WAF {waf})" if waf else "")
    return ""


def leave_alone(fetcher, url: str, reason: str, source_id: str) -> None:
    """What OpenCrawl does with a challenge it recognises: the site goes on its block list (left alone for
    blocked_ttl_days), and the source stops as blocked."""
    blocklist = getattr(fetcher, "blocklist", None)
    if blocklist is not None:
        blocklist.add(url, reason, source_id)
    raise Blocked(urlsplit(url).hostname or "", reason)


class _Pinned:
    """Sources are pinned by collect.py (channel and endpoint), so nothing is detected or probed."""
    NAME = ""

    def detect(self, src, home_html, hints):
        return None

    def probe(self, fetcher, src, client):
        return 1

    def shard_key(self, src):
        return urlsplit(src.get("url", "")).hostname


# ---------------------------------------------------------------------------------------------- watched pages
class PageWatch(_Pinned):
    NAME = "pagewatch"

    def crawl(self, fetcher, src, client, since, modified_since, ctx, limits):
        cfg = src.get("pool", {})
        url = src["url"]
        meta = {"record_id": "page", "label": cfg.get("label", "doc")}
        try:
            r = fetcher.get(url)
        except TooLarge:
            yield Record(src["id"], "page", url, channel="api", meta={**meta, "status": "too large"}, evidence="reported")
            return
        reason = bot_check(r)
        if reason:
            leave_alone(fetcher, url, reason, src["id"])
        if r.status != 200:
            yield Record(src["id"], "page", url, channel="api", evidence="reported",
                         meta={**meta, "status": "gone" if r.status in (404, 410) else "error", "http": r.status})
            return
        title, text = page_text(r)
        status = "ok" if text else "empty"
        final = r.url if r.url.rstrip("/") != url.rstrip("/") else None
        yield Record(src["id"], "page", url, title=title, text=text, channel="api",
                     evidence="primary" if cfg.get("label") in ("doc", "vendor") else "reported",
                     meta={**meta, "status": status, "http": 200, "final_url": final, "hash": text_hash(text),
                           "chars": len(text)})


# ---------------------------------------------------------------------------------------------- news feeds
def feed_date(v: str | None) -> str | None:
    if not v:
        return None
    try:
        d = email.utils.parsedate_to_datetime(v)
        if d.tzinfo is None:
            d = d.replace(tzinfo=dt.timezone.utc)
        return d.astimezone(dt.timezone.utc).replace(microsecond=0).isoformat()
    except (TypeError, ValueError, IndexError):
        return iso(v)


def plain(html_or_text: str) -> str:
    s = _TAGS.sub(" ", (html_or_text or "")[:20000])
    for a, b in (("&amp;", "&"), ("&lt;", "<"), ("&gt;", ">"), ("&quot;", '"'), ("&#39;", "'"), ("&#8217;", "'"),
                 ("&#8216;", "'"), ("&#8220;", '"'), ("&#8221;", '"'), ("&nbsp;", " "), ("&#8211;", "-"),
                 ("&#8230;", "...")):
        s = s.replace(a, b)
    return " ".join(s.split())


class NewsFeed(_Pinned):
    NAME = "newsfeed"

    def crawl(self, fetcher, src, client, since, modified_since, ctx, limits):
        cfg = src.get("pool", {})
        r = fetcher.get(src["url"])
        reason = bot_check(r)
        if reason:
            leave_alone(fetcher, src["url"], reason, src["id"])
        if r.status != 200:
            raise RuntimeError(f"the feed answered HTTP {r.status}")
        try:
            items = parse_feed(r.content)
        except Exception as exc:  # noqa: BLE001 — a broken feed is that source's error, not the run's
            raise RuntimeError(f"the feed could not be read: {type(exc).__name__}") from None
        if not items:
            # a feed always lists its latest posts; none means the site sent something else (a challenge page, an error)
            raise RuntimeError("the feed lists no items: the site may have sent a page instead of the feed")
        groups = {name: WordSet.of(spec) for name, spec in (cfg.get("groups") or {}).items()}
        own = WordSet.of(cfg.get("keywords") or [])
        skip = phrases(cfg.get("exclude") or [])
        take_all = bool(cfg.get("all"))
        label = cfg.get("label", "lead")
        for it in items[:300]:
            title = plain(it.get("title"))[:300]
            summary = plain(it.get("summary"))
            link = (it.get("link") or "").strip()
            if not title or not link.startswith(("https://", "http://")):
                continue
            hay = haystack(title, summary[:1500])
            if any(p.found_in(hay) for p in skip):
                continue
            matched: dict[str, list[str]] = {}
            for name, ws in groups.items():
                hits = ws.match(hay)
                if hits:
                    matched[name] = hits
            hits = own.match(hay)
            if hits:
                matched["this feed"] = hits
            if not matched and not take_all:
                continue
            words = sorted({w for ws in matched.values() for w in ws}, key=str.lower)
            yield Record(src["id"], "news", link, title=title, text=excerpt(summary, 400),
                         published=feed_date(it.get("published")), channel="feed",
                         evidence="primary" if label in ("doc", "vendor") else "lead",
                         meta={"record_id": (it.get("id") or link)[:500], "label": label, "site": cfg.get("site", ""),
                               "groups": sorted(matched), "words": words})


# ---------------------------------------------------------------------------------------------- cited pages
def same_place(a: str, b: str) -> bool:
    """True when a redirect only tidied the address (scheme, www., a trailing slash, letter case)."""
    pa, pb = urlsplit(a), urlsplit(b)
    ha = (pa.hostname or "").removeprefix("www.")
    hb = (pb.hostname or "").removeprefix("www.")
    return ha == hb and pa.path.rstrip("/").lower() == pb.path.rstrip("/").lower() and pa.query == pb.query


class LinkCheck(_Pinned):
    """Each run checks the cited pages of one site that were not checked in the last `recheck_days`, oldest first,
    up to `per_run`. One record per page: whether it opens, moved, is gone, or the site refuses automated checks."""
    NAME = "links"

    def shard_key(self, src):
        return src.get("pool", {}).get("host")

    def crawl(self, fetcher, src, client, since, modified_since, ctx, limits):
        cfg = src.get("pool", {})
        frontier = getattr(ctx, "frontier", None)
        recheck = float(cfg.get("recheck_days", 25))
        queue = []
        for url in cfg.get("urls", []):
            seen = frontier.url_seen("link-check " + url) if frontier is not None else None
            age = _days_since(seen.get("fetched_at")) if seen else None
            if age is not None and age < recheck:
                continue
            queue.append((-(age if age is not None else 1e9), url))
        queue.sort()
        for _, url in queue[: int(cfg.get("per_run", 120))]:
            meta = {"record_id": url}
            try:
                r = fetcher.get(url, use_cache=False)
            except Disallowed:
                meta["status"] = "robots"          # the site asks crawlers not to read this address
            except TooLarge:
                meta["status"] = "ok"              # it opens; it is just bigger than a check reads
            except Blocked:
                meta["status"] = "blocked"         # the site refuses automated checks (bot protection)
                yield Record(src["id"], "link", url, channel="api", meta=meta, evidence="reported")
                break                              # the rest of this site waits for the block to expire
            except OutOfTime:
                raise
            except Exception as exc:  # noqa: BLE001 — one unreachable page must not stop the others
                meta.update(status="error", error=type(exc).__name__)
            else:
                meta["http"] = r.status
                reason = bot_check(r)
                if reason:
                    blocklist = getattr(fetcher, "blocklist", None)
                    if blocklist is not None:
                        blocklist.add(url, reason, src["id"])
                    meta["status"] = "blocked"
                    yield Record(src["id"], "link", url, channel="api", meta=meta, evidence="reported")
                    break                          # as for the challenges OpenCrawl recognises itself
                if r.status == 200:
                    meta["status"] = "ok" if same_place(url, r.url) else "moved"
                    if meta["status"] == "moved":
                        meta["final_url"] = r.url
                elif r.status in (404, 410):
                    meta["status"] = "gone"
                elif r.status in (401, 403, 429):
                    meta["status"] = "refused"
                else:
                    meta["status"] = "error"
            if frontier is not None:
                frontier.mark_url("link-check " + url, int(meta.get("http") or 0), src["id"])
            yield Record(src["id"], "link", url, channel="api", meta=meta, evidence="reported")


PAGEWATCH = register(PageWatch())
NEWSFEED = register(NewsFeed())
LINKS = register(LinkCheck())
