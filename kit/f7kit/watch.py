"""Release watcher: finds new releases of tracked projects and triages them for the phone.

It reads release metadata only (tag, date, asset names and sizes) from the GitHub and Forgejo
APIs, guesses each asset's platform from its name, and runs the day-one ladder (routes.py) on
the result. Nothing is downloaded. After you download an asset yourself, 'f7 classify' and
'f7 plan --path' check it by its headers.
"""

from __future__ import annotations

import datetime as _dt
import json
import os
import urllib.error
import urllib.request
from typing import Dict, List, Optional

from . import classify, log, routes
from .manifest import KIT_DIR

PROJECTS_FILE = os.path.join(KIT_DIR, "watch", "projects.json")
UA = "fold7-runtime-kit-watch (+https://github.com/ClockworkBlack/Compiler)"


def load_projects(path: str = PROJECTS_FILE) -> List[Dict]:
    with open(path, encoding="utf-8") as fh:
        data = json.load(fh)
    return data["projects"]


def _get_json(url: str, token: Optional[str] = None, timeout: float = 25.0):
    headers = {"User-Agent": UA, "Accept": "application/json"}
    if token and "api.github.com" in url:
        headers["Authorization"] = f"Bearer {token}"
        headers["Accept"] = "application/vnd.github+json"
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.loads(resp.read().decode("utf-8")), dict(resp.headers)


def release_url(project: Dict, limit: int = 10) -> str:
    host = project.get("host", "github")
    if host == "github":
        return f"https://api.github.com/repos/{project['repo']}/releases?per_page={limit}"
    if host == "forgejo":
        return f"https://{project['server']}/api/v1/repos/{project['repo']}/releases?limit={limit}"
    raise ValueError(f"unknown host {host}")


def normalise(raw: List[Dict]) -> List[Dict]:
    out = []
    for r in raw or []:
        if r.get("draft"):
            continue
        out.append({
            "tag": r.get("tag_name"),
            "name": r.get("name") or r.get("tag_name"),
            "published": r.get("published_at") or r.get("created_at"),
            "url": r.get("html_url") or r.get("url"),
            "prerelease": bool(r.get("prerelease")),
            "assets": [{"name": a.get("name"), "size": a.get("size"), "url": a.get("browser_download_url")}
                       for a in r.get("assets", [])],
        })
    return out


def fetch(project: Dict, token: Optional[str] = None, limit: int = 10) -> Dict:
    s = log.get()
    url = release_url(project, limit)
    with s.action("watch.fetch", project=project["id"], url=url) as res:
        try:
            data, headers = _get_json(url, token)
            res.update(count=len(data), rate_remaining=headers.get("X-RateLimit-Remaining"))
            return {"releases": normalise(data)}
        except urllib.error.HTTPError as e:
            res.update(status="error", http=e.code)
            body = e.read().decode("utf-8", "replace")[:500] if hasattr(e, "read") else ""
            s.raw(f"watch-{project['id']}-http{e.code}", body)
            hint = " (rate limit: set GITHUB_TOKEN)" if e.code in (403, 429) else ""
            return {"releases": [], "error": f"HTTP {e.code}{hint}"}
        except (urllib.error.URLError, TimeoutError, OSError, ValueError) as e:
            res.update(status="error", error=str(e))
            return {"releases": [], "error": str(e)}


def _parse_time(s: Optional[str]) -> Optional[_dt.datetime]:
    if not s:
        return None
    try:
        return _dt.datetime.fromisoformat(s.replace("Z", "+00:00"))
    except ValueError:
        return None


def triage(project: Dict, rel: Dict) -> Dict:
    guesses = [classify.classify_name(a["name"]) for a in rel["assets"]]
    for g, a in zip(guesses, rel["assets"]):
        g["size"] = a.get("size")
    role = project.get("role", "port")
    entry = {"project": project["id"], "repo": project["repo"], "role": role, "family": project.get("family"),
             "tag": rel["tag"], "name": rel["name"], "published": rel["published"], "url": rel["url"],
             "prerelease": rel["prerelease"], "assets": guesses}
    if role in ("backend", "driver", "runner", "tool"):
        entry["action"] = project.get("on_release") or "back-end update: re-run the bench for the games that use it"
        if role == "runner":
            entry["paths"] = routes.select(guesses, family=project.get("family"), has_source=True)
    else:
        entry["paths"] = routes.select(guesses, family=project.get("family"), has_source=project.get("source", True))
        if project.get("android_port_repo"):
            entry["paths"] = routes.add_android_port(entry["paths"], project["android_port_repo"])
        best = next((p for p in entry["paths"] if p["status"] == "ready"), None)
        entry["action"] = (f"day one: {best['title']} (template {best['template']})" if best
                           else "no ready path yet: see the paths list")
    return entry


def run(projects: List[Dict], since_hours: float = 48.0, state_path: Optional[str] = None,
        token: Optional[str] = None, include_prereleases: bool = True) -> Dict:
    s = log.get()
    state = {"seen": {}}
    if state_path and os.path.isfile(state_path):
        with open(state_path, encoding="utf-8") as fh:
            state = json.load(fh)
    cutoff = _dt.datetime.now(_dt.timezone.utc) - _dt.timedelta(hours=since_hours)
    report = {"checked": _dt.datetime.now(_dt.timezone.utc).isoformat(timespec="seconds"), "since_hours": since_hours,
              "new": [], "errors": [], "projects": len(projects)}
    for p in projects:
        got = fetch(p, token)
        if got.get("error"):
            report["errors"].append({"project": p["id"], "error": got["error"]})
            s.warn(f"{p['id']}: {got['error']}")
            continue
        seen = set(state["seen"].get(p["id"], []))
        has_history = bool(state_path) and p["id"] in state["seen"]
        for rel in got["releases"]:
            if rel["tag"] in seen:
                continue
            when = _parse_time(rel["published"])
            # Without history for this project only releases inside the window count as new;
            # with history, any tag not seen before is new (it may have been published late).
            if not has_history and (when is None or when < cutoff):
                continue
            if rel["prerelease"] and not include_prereleases:
                continue
            report["new"].append(triage(p, rel))
        state["seen"][p["id"]] = sorted(seen | {r["tag"] for r in got["releases"] if r.get("tag")})[-50:]
    if state_path:
        os.makedirs(os.path.dirname(os.path.abspath(state_path)), exist_ok=True)
        with open(state_path, "w", encoding="utf-8") as fh:
            json.dump(state, fh, indent=2)
    s.record("watch.result", new=len(report["new"]), errors=len(report["errors"]))
    return report


def render_md(rep: Dict) -> str:
    lines = [f"# Release watch, {rep['checked']}", "",
             f"{len(rep['new'])} new release(s) across {rep['projects']} tracked projects "
             f"(window {rep['since_hours']:g} h)." + (f" {len(rep['errors'])} project(s) could not be read." if rep["errors"] else ""),
             ""]
    for e in rep["new"]:
        lines.append(f"## {e['project']} {e['tag']}" + (" (pre-release)" if e["prerelease"] else ""))
        lines.append(f"{e['published']} | [{e['repo']}]({e['url']}) | role: {e['role']}" +
                     (f" | family: {e['family']}" if e.get("family") else ""))
        lines.append("")
        lines.append(f"**Next:** {e['action']}")
        if e.get("paths"):
            lines.append("")
            lines.append("| Rank | Path | Status | Assets | Notes |")
            lines.append("|---|---|---|---|---|")
            for p in e["paths"]:
                lines.append(f"| {p['rank']} | {p['title']} | {p['status']} | {', '.join(p['assets']) or '-'} | "
                             f"{'; '.join(p['notes']) or '-'} |")
        if e["assets"]:
            lines.append("")
            lines.append("Assets (guessed from names): " + ", ".join(
                f"{a['name']} [{a.get('os') or '?'}/{a.get('arch') or '?'}]" for a in e["assets"]))
        lines.append("")
    if rep["errors"]:
        lines.append("## Not read")
        lines += [f"- {x['project']}: {x['error']}" for x in rep["errors"]]
    return "\n".join(lines) + "\n"
