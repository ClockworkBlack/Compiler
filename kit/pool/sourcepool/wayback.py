"""OpenCrawl adapter for the Internet Archive's Wayback Machine: what it holds of each watched page.

  wayback:<page id>   the newest captures of the page (time, content digest, size) and its oldest one, from the
                      Wayback CDX server, plus the text of the newest capture, read as the page itself was

Why: the pool shows what changed on a page by comparing two readings. When the earlier text is missing (the first
reading after the pool's work folder was lost, before the committed history in research/pool/archive/ existed),
the newest capture before the change stands in for it, labelled as the Wayback Machine's copy. The capture list
also lets the tracker say whether the Wayback Machine holds the page's latest version.

Only pages in pages.yaml `pages` are looked up: never `by_hand` pages or refused sites, since reading a site's
pages through an archive would get around that site's refusal. The CDX server is a documented API (settings.yaml
`api_endpoints`); a capture's text is read through OpenCrawl like any page, so robots.txt, spacing and the block
list apply, and a refusal leaves the capture unread rather than failing the source.
"""
from __future__ import annotations

from urllib.parse import urlsplit

from opencrawl.adapters import register
from opencrawl.fetch import Blocked, Disallowed, OutOfTime, TooLarge
from opencrawl.store import Record

from .web import bot_check, page_text, text_hash

WAYBACK = "https://web.archive.org"
TS_DIGITS = 14


def _ts(v) -> str:
    """A 14-digit Wayback timestamp (YYYYMMDDhhmmss), or "" when the value is not one."""
    s = str(v or "")
    return s if len(s) == TS_DIGITS and s.isdigit() else ""


def parse_cdx(rows) -> list[dict]:
    """The CDX server's JSON answer (a header row, then one row per capture) as [{ts, digest, length}], in the
    order given. Rows that are not well formed are skipped."""
    if not isinstance(rows, list) or not rows or not isinstance(rows[0], list):
        return []
    head = [str(h) for h in rows[0]]
    out = []
    for row in rows[1:]:
        if not isinstance(row, list) or len(row) != len(head):
            continue
        r = dict(zip(head, row))
        ts = _ts(r.get("timestamp"))
        if not ts:
            continue
        length = str(r.get("length") or "")
        out.append({"ts": ts, "digest": str(r.get("digest") or "")[:64],
                    "length": int(length) if length.isdigit() else None})
    return out


def ts_day(ts: str) -> str:
    """'20261203154501' -> '2026-12-03'."""
    return f"{ts[:4]}-{ts[4:6]}-{ts[6:8]}" if _ts(ts) else ""


class Wayback:
    NAME = "wayback"

    def detect(self, src, home_html, hints):
        return None

    def probe(self, fetcher, src, client):
        return 1

    def shard_key(self, src):
        return urlsplit(src.get("pool", {}).get("base") or WAYBACK).hostname

    def crawl(self, fetcher, src, client, since, modified_since, ctx, limits):
        cfg = src["pool"]
        base = (cfg.get("base") or WAYBACK).rstrip("/")
        page = cfg["page_url"]
        n = max(1, min(50, int(cfg.get("captures", 10))))
        cdx = f"{base}/cdx/search/cdx"
        common = {"url": page, "output": "json", "fl": "timestamp,digest,length", "filter": "statuscode:200"}
        r = fetcher.get(cdx, params={**common, "collapse": "digest", "limit": f"-{n}"}, use_cache=False)
        if bot_check(r):
            raise Blocked(urlsplit(cdx).hostname or "", bot_check(r))
        if r.status != 200:
            raise RuntimeError(f"the Wayback CDX server answered HTTP {r.status}")
        try:
            recent = parse_cdx(r.json() if r.content.strip() else [])
        except ValueError:
            raise RuntimeError("the Wayback CDX server sent something other than JSON") from None
        recent.sort(key=lambda c: c["ts"], reverse=True)
        meta = {"record_id": "wayback", "label": cfg.get("label", "doc"), "page_url": page,
                "captures": recent[:n], "status": "ok" if recent else "none"}
        title, text = "", ""
        if recent:
            first = fetcher.get(cdx, params={**common, "limit": "1"}, use_cache=False)
            if first.status == 200:
                try:
                    oldest = parse_cdx(first.json() if first.content.strip() else [])
                except ValueError:
                    oldest = []
                if oldest:
                    meta["first"] = oldest[0]["ts"]
            newest = recent[0]["ts"]
            meta["text_ts"] = newest
            try:
                cap = fetcher.get(f"{base}/web/{newest}id_/{page}")
            except Disallowed:
                meta["text_status"] = "robots"
            except Blocked:
                meta["text_status"] = "blocked"
            except TooLarge:
                meta["text_status"] = "too large"
            except OutOfTime:
                raise
            else:
                if bot_check(cap):
                    meta["text_status"] = "blocked"
                elif cap.status != 200:
                    meta["text_status"] = f"HTTP {cap.status}"
                else:
                    title, text = page_text(cap)
                    meta["text_status"] = "ok" if text else "empty"
                    if text:
                        meta["hash"] = text_hash(text)
                        meta["chars"] = len(text)
        yield Record(src["id"], "wayback", page, title=title, text=text, channel="api", evidence="reported",
                     meta=meta)


WAYBACK_ADAPTER = register(Wayback())
