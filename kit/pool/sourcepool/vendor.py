"""OpenCrawl adapters for vendor channels: Samsung's firmware server and Steam's news for a game.

  fota:<id>        the newest firmware Samsung's update server lists for a model and region (vendor.yaml)
  steamnews:<id>   the newest news items Steam lists for a game: the publisher's own announcements are [vendor],
                   items Steam copies from press feeds are [lead]

Both are public machine-readable addresses that firmware tools and Steam clients read. Nothing is downloaded but
the small listing itself: no firmware, no game files.
"""
from __future__ import annotations

import datetime as dt
import re
from urllib.parse import urlsplit

from lxml import etree
from opencrawl.adapters import register
from opencrawl.store import Record

from .forge import excerpt
from .web import plain

FOTA = "https://fota-cloud-dn.ospserver.net/firmware"
STEAM = "https://api.steampowered.com"
BUILD = re.compile(r"^[A-Z0-9]{6,20}(/[A-Z0-9]{0,20}){1,4}$")
_PARSER = etree.XMLParser(resolve_entities=False, no_network=True, huge_tree=False, load_dtd=False, recover=False)


class _Pinned:
    NAME = ""

    def detect(self, src, home_html, hints):
        return None

    def probe(self, fetcher, src, client):
        return 1

    def shard_key(self, src):
        return urlsplit(src.get("pool", {}).get("base", "")).hostname


def parse_version_xml(content: bytes) -> dict | None:
    """{'latest': 'PDA/CSC/MODEM/...', 'android': '16', 'older': [...]} from a version.xml, or None."""
    if b"<!DOCTYPE" in content[:1000].upper() or b"<!ENTITY" in content.upper():
        return None
    try:
        root = etree.fromstring(content, parser=_PARSER)
    except etree.XMLSyntaxError:
        return None
    latest = root.find(".//version/latest")
    if latest is None or not (latest.text or "").strip():
        return None
    text = latest.text.strip()
    if not BUILD.match(text):
        return None
    older = [v.text.strip() for v in root.findall(".//version/upgrade/value") if v.text and BUILD.match(v.text.strip())]
    return {"latest": text, "android": (latest.get("o") or "").strip()[:4], "older": older[:40]}


class Firmware(_Pinned):
    NAME = "fota"

    def crawl(self, fetcher, src, client, since, modified_since, ctx, limits):
        cfg = src["pool"]
        base = cfg.get("base") or FOTA
        answered = 0
        problems = []
        for region in cfg["regions"]:
            url = f"{base}/{region}/{cfg['model']}/version.xml"
            r = fetcher.get(url)
            info = parse_version_xml(r.content) if r.status == 200 else None
            if not info:
                problems.append(f"{region}: HTTP {r.status}" if r.status != 200 else f"{region}: no firmware listed")
                continue
            answered += 1
            yield Record(src["id"], "firmware", url, title=f"{cfg['model']} {region}: {info['latest']}",
                         channel="api", evidence="primary",
                         meta={"record_id": region, "label": "vendor", "model": cfg["model"], "region": region,
                               "latest": info["latest"], "android": info["android"], "older": info["older"]})
        if not answered:
            raise RuntimeError("no region answered: " + "; ".join(problems))


class SteamNews(_Pinned):
    NAME = "steamnews"

    def crawl(self, fetcher, src, client, since, modified_since, ctx, limits):
        cfg = src["pool"]
        base = cfg.get("base") or STEAM
        r = fetcher.get(f"{base}/ISteamNews/GetNewsForApp/v2/",
                        params={"appid": int(cfg["appid"]), "count": 15, "maxlength": 800, "format": "json"})
        if r.status != 200:
            raise RuntimeError(f"Steam answered HTTP {r.status}")
        items = ((r.json() or {}).get("appnews") or {}).get("newsitems") or []
        for it in items:
            gid, url = str(it.get("gid") or ""), str(it.get("url") or "").strip().replace(" ", "%20")
            if not gid or not url.startswith("https://"):
                continue
            own = it.get("feedname") == "steam_community_announcements" or it.get("feed_type") == 1
            when = it.get("date")
            published = dt.datetime.fromtimestamp(int(when), dt.timezone.utc).isoformat() if when else None
            yield Record(src["id"], "steam", url, title=plain(it.get("title"))[:300],
                         text=excerpt(plain(it.get("contents")), 500), published=published, channel="api",
                         evidence="primary" if own else "lead",
                         meta={"record_id": gid, "label": "vendor" if own else "lead", "appid": int(cfg["appid"]),
                               "feed": str(it.get("feedlabel") or "")[:80]})


FIRMWARE = register(Firmware())
STEAMNEWS = register(SteamNews())
