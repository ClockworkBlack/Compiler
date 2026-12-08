"""Turn the registry into OpenCrawl sources and run the ones that are due.

One OpenCrawl source per thing to read, each pinned to one of this package's adapters (channel `api`):

  p:<project>     forge.py   a code repository: releases, merges, issues, commits, tracked items, quoted files
  page:<id>       web.py     a watched page from pages.yaml
  feed:<id>       web.py     a news feed from feeds.yaml (matching items only)
  fw:<id>         vendor.py  Samsung's firmware listing for a model
  steam:<id>      vendor.py  Steam's news for a game
  links:<host>    web.py     every other page the research cites on that site: does it still open
  wayback:<id>    wayback.py what the Internet Archive's Wayback Machine holds of a watched page

OpenCrawl decides what is due from each source's tier (settings.yaml cadence_days), runs due sources concurrently
inside the time budget and records progress in the work folder, so a run that runs out of time resumes next time.
"""
from __future__ import annotations

import datetime as dt
import time
from collections import defaultdict
from pathlib import Path

from opencrawl import channels, config as oc_config
from opencrawl.scheduler import Progress, due, run_sources

from . import forge, vendor, wayback, web
from .forge import item_key
from .paths import Paths
from .registry import Project, Registry

# The adapters the sources below are pinned to; importing their modules registered them with OpenCrawl.
ADAPTERS = (forge.GITHUB, forge.FORGEJO, forge.GITLAB, web.PAGEWATCH, web.NEWSFEED, web.LINKS, vendor.FIRMWARE,
            vendor.STEAMNEWS, wayback.WAYBACK_ADAPTER)

# What is read for each tier (a project's `tags: true` adds tags).
COLLECT = {
    "a": {"releases": True, "tags_if_no_releases": True, "pulls": True, "issues": True, "commits": True},
    "b": {"releases": True, "tags_if_no_releases": True, "pulls": True, "issues": True, "commits": False},
    "c": {"releases": True, "tags_if_no_releases": True, "pulls": False, "issues": False, "commits": False},
}
# OpenCrawl's cadence is a little shorter than the tier's, so a daily run never misses a day by a few minutes.
SLACK_DAYS = 0.25
MAX_BYTES = 8_000_000       # nothing the pool reads is bigger; a cited page that is still opens (web.LinkCheck)
PRUNE_DAYS = 75             # untracked issues, pull requests and commits not seen for this long leave the database


def api_base(reg: Registry, p: Project) -> str:
    over = reg.settings.get("api_overrides") or {}
    if p.forge == "github":
        return str(over.get("github") or "https://api.github.com").rstrip("/")
    if over.get(p.server):
        return str(over[p.server]).rstrip("/")
    return f"https://{p.server}/api/{'v4' if p.forge == 'gitlab' else 'v1'}"


def tracked_items(p: Project) -> list[list]:
    """[kind, number, [files citing it]] for every pull request and issue the research cites or `track` names."""
    out: dict[str, list] = {}
    for (kind, n), files in sorted(p.cited_items.items()):
        key = item_key(p.forge, kind, n)
        if key in out:
            out[key][2] = sorted(set(out[key][2]) | set(files))
        else:
            out[key] = [kind, int(n), sorted(files)]
    for kind, n in sorted(p.track, key=lambda t: (t[1], t[0] or "")):
        kind = kind or ("pull" if p.forge == "gitlab" else "issue")
        out.setdefault(item_key(p.forge, kind, n), [kind, int(n), []])
    return list(out.values())


def project_source(reg: Registry, p: Project) -> dict:
    s = reg.settings
    collect = dict(COLLECT[p.tier])
    if p.tags:
        collect["tags"] = True
    return {
        "id": f"p:{p.id}", "url": p.web_url, "tier": p.tier, "channel": "api", "endpoint": f"{p.forge}:{p.id}",
        "pool": {
            "forge": p.forge, "api": api_base(reg, p), "repo": p.repo, "branch": p.branch, "label": p.label,
            "collect": collect, "items": tracked_items(p),
            "files": [[ref, path, files] for (ref, path), files in sorted(p.cited_files.items())],
            "limits": dict(s.get("limits") or {}), "recent_days": float((s.get("keep") or {}).get("recent_days", 30)),
            "file_days": float((s.get("recheck_days") or {}).get("files", 3)) * (1 if p.tier == "a" else 2),
            "tag_dates": p.tier in ("a", "b"),
            "known_tag": str(p.known.get("release") or ""),     # tags shaped like it are the project's releases
        },
    }


def link_sources(reg: Registry) -> list[dict]:
    """One source per site for the cited pages that nothing else watches."""
    watched = {pg.url.rstrip("/") for pg in reg.pages + reg.by_hand} | {f.url.rstrip("/") for f in reg.feeds}
    by_host: dict[str, list[str]] = defaultdict(list)
    for url, c in reg.cited.items():
        if c.cls == "page" and c.host and url.rstrip("/") not in watched and not reg.refused(c.host):
            by_host[c.host].append(url)
    per_run = int((reg.settings.get("limits") or {}).get("links_per_host", 120))
    recheck = float((reg.settings.get("recheck_days") or {}).get("links", 25))
    return [{"id": f"links:{host}", "url": f"https://{host}/", "tier": "c", "channel": "api",
             "endpoint": f"links:{host}", "pool": {"host": host, "urls": sorted(urls), "per_run": per_run,
                                                   "recheck_days": recheck}}
            for host, urls in sorted(by_host.items())]


def sources(reg: Registry) -> list[dict]:
    over = reg.settings.get("api_overrides") or {}
    out = [project_source(reg, p) for p in reg.projects if not p.refused]
    for pg in reg.pages:
        out.append({"id": f"page:{pg.id}", "url": pg.url, "tier": pg.tier, "channel": "api",
                    "endpoint": f"pagewatch:{pg.id}", "pool": {"label": pg.label}})
    groups = {name: {"words": [w.shown for w in ws.words], "with": [w.shown for w in ws.with_]}
              for name, ws in reg.news_keywords.items()}
    for f in reg.feeds:
        out.append({"id": f"feed:{f.id}", "url": f.url, "tier": f.tier, "channel": "api",
                    "endpoint": f"newsfeed:{f.id}",
                    "pool": {"label": f.label, "site": f.site or f.id, "groups": groups, "keywords": f.keywords,
                             "exclude": f.exclude, "all": f.all}})
    fota = str(over.get("fota") or vendor.FOTA).rstrip("/")
    for fw in reg.firmware:
        out.append({"id": f"fw:{fw.id}", "url": f"{fota}/{fw.regions[0]}/{fw.model}/version.xml", "tier": fw.tier,
                    "channel": "api", "endpoint": f"fota:{fw.id}",
                    "pool": {"base": fota, "model": fw.model, "regions": fw.regions}})
    steam = str(over.get("steam") or vendor.STEAM).rstrip("/")
    for st in reg.steam:
        out.append({"id": f"steam:{st.id}", "url": f"https://store.steampowered.com/news/app/{st.appid}",
                    "tier": st.tier, "channel": "api", "endpoint": f"steamnews:{st.id}",
                    "pool": {"base": steam, "appid": st.appid, "name": st.name}})
    out += wayback_sources(reg)
    if reg.settings.get("link_check", True):
        out += link_sources(reg)
    return out


def wayback_sources(reg: Registry) -> list[dict]:
    """One source per watched page (never a by_hand page: see wayback.py)."""
    wb = reg.settings.get("wayback") or {}
    if not wb.get("enabled", True):
        return []
    base = str((reg.settings.get("api_overrides") or {}).get("wayback") or wayback.WAYBACK).rstrip("/")
    return [{"id": f"wayback:{pg.id}", "url": f"{base}/cdx/search/cdx", "tier": str(wb.get("tier", "b")),
             "channel": "api", "endpoint": f"wayback:{pg.id}",
             "pool": {"base": base, "page_url": pg.url, "label": pg.label, "captures": int(wb.get("captures", 10))}}
            for pg in reg.pages if not reg.refused(pg.url)]


def opencrawl_config(reg: Registry, paths: Paths) -> dict:
    s = reg.settings
    work = paths.work
    return {
        "root": work, "state_dir": work / "state", "data_dir": work / "data",
        "http": {"user_agent": s["user_agent"], "min_interval_seconds": float(s.get("min_interval_seconds", 3)),
                 "timeout_seconds": 30, "max_bytes": MAX_BYTES, "max_response_seconds": 120, "max_redirects": 5,
                 "blocked_ttl_days": 7, "host_intervals": dict(s.get("host_intervals") or {}),
                 "api_endpoints": list(s.get("api_endpoints") or []),
                 "allow_private_networks": bool(s.get("allow_private_networks", False)), "block_metadata": True,
                 "allow_hosts": []},
        "schedule": {"timezone": "UTC", "api_anytime": True, "windows": []},
        "frontier": {"document_ttl_days": 3650, "page_revisit_days": 7},
        "limits": {"since": "2020-01-01", "max_pages": 1},
        "crawl": {"tag_kinds": []},
    }


def cadence(reg: Registry) -> dict:
    days = reg.settings.get("cadence_days") or {}
    return {t: max(0.02, float(days.get(t, d)) - SLACK_DAYS) for t, d in (("a", 1), ("b", 7), ("c", 30))}


def prune(store, days: int = PRUNE_DAYS) -> int:
    cutoff = (dt.datetime.now(dt.timezone.utc) - dt.timedelta(days=days)).replace(microsecond=0).isoformat()
    return store.delete_where("source_id LIKE 'p:%' AND kind IN ('issue','pull','commit') AND changed_at < ? "
                              "AND meta NOT LIKE '%\"tracked\": true%'", (cutoff,))


def chosen(sid: str, only: list[str]) -> bool:
    """Whether `only` names this source: by id (p:gamenative), by name (gamenative), or by kind (page:*)."""
    kind, _, name = sid.partition(":")
    return any(w == sid or w == name or w == f"{kind}:*" for w in only)


def run(paths: Paths, reg: Registry, minutes: float = 25, workers: int = 6, only: list[str] | None = None,
        force: bool = False, log=print) -> dict:
    """Run the due sources (all of `only`, or every source with `force`). Returns {source id: outcome}."""
    cfg = opencrawl_config(reg, paths)
    for d in (cfg["state_dir"], cfg["data_dir"]):
        Path(d).mkdir(parents=True, exist_ok=True)
    srcs = sources(reg)
    if only:
        srcs = [s for s in srcs if chosen(s["id"], only)]
    progress = Progress(Path(cfg["state_dir"]) / "progress.json")
    todo = srcs if (force or only) else due(srcs, progress, cadence(reg))
    log(f"{len(todo)} of {len(srcs)} sources are due")
    if not todo:
        return {}
    store = oc_config.make_store(cfg)
    fetcher = oc_config.make_fetcher(cfg)
    cache = channels.ChannelCache(Path(cfg["state_dir"]) / "channels.json")
    deadline = time.monotonic() + minutes * 60
    try:
        summary = run_sources(cfg, todo, fetcher, store, cache, progress, deadline, force=True, workers=workers,
                              log=log)
        gone = prune(store)
        if gone:
            log(f"pruned {gone} old untracked issues, pull requests and commits")
    finally:
        store.close()
    return summary
