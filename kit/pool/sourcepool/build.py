"""Build the pool's state from OpenCrawl's database, and find what changed since the committed state.

Change detection compares with research/pool/data/*.json as committed, not with the work database, so a lost work
folder (a fresh runner, an expired cache) never announces old news again and never hides a change: a source read
for the first time is a baseline, and only what differs from the committed state becomes an event.
"""
from __future__ import annotations

import datetime as dt
import difflib
import json
import re
from pathlib import Path

from .forge import tag_order
from .paths import Paths
from .registry import Project, Registry
from .textmatch import haystack

DATA_FILES = ("projects", "pages", "vendor", "news", "links", "events", "state", "archive")
MAX_LIST = 30
DIFF_LINES = 8


# ---------------------------------------------------------------------------------------------- small helpers
def utcnow() -> dt.datetime:
    return dt.datetime.now(dt.timezone.utc).replace(microsecond=0)


def day(stamp) -> str | None:
    """YYYY-MM-DD from an ISO stamp, or None."""
    s = str(stamp or "")[:10]
    return s if re.match(r"^\d{4}-\d{2}-\d{2}$", s) else None


def load_data(paths: Paths) -> dict[str, dict]:
    out = {}
    for name in DATA_FILES:
        p = paths.data / f"{name}.json"
        try:
            out[name] = json.loads(p.read_text(encoding="utf-8")) if p.exists() else {}
        except ValueError:
            out[name] = {}
    return out


def dump(obj) -> str:
    return json.dumps(obj, indent=1, sort_keys=True, ensure_ascii=False) + "\n"


def rules_for(reg: Registry, kind: str, project: str, *texts) -> list:
    hay = haystack(*texts)
    if not hay:
        return []
    return [r for r in reg.rules if r.applies(kind, project) and r.words.match(hay)]


def why_of(rules) -> str:
    return " ".join(f"Rule {r.id}: {r.why}" for r in rules)


def nice(d) -> str:
    """'3 Dec 2026' from an ISO date or stamp ('no date' when there is none)."""
    d = day(d)
    if not d:
        return "no date"
    t = dt.date.fromisoformat(d)
    return f"{t.day} {t.strftime('%b')} {t.year}"


def diff_lines(old: str, new: str) -> tuple[list[str], list[str]]:
    """(added, removed) lines between two readings of a page."""
    a, b = old.splitlines()[:4000], new.splitlines()[:4000]
    added, removed = [], []
    for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        if tag in ("replace", "delete"):
            removed += a[i1:i2]
        if tag in ("replace", "insert"):
            added += b[j1:j2]
    return added, removed


def cut(text: str, n: int) -> str:
    text = " ".join((text or "").split())
    return text if len(text) <= n else text[:n].rsplit(" ", 1)[0] + " …"


_MD = re.compile(r"([\\`*_\[\]<>|])")
_URL = re.compile(r"^https?://[^\s<>\"'`]{3,2000}$")


def q(text, n: int = 200) -> str:
    """Text from a source, shortened and made safe to put in a Markdown line (no stray emphasis, links or tags)."""
    return _MD.sub(r"\\\1", cut(str(text or ""), n))


def u(url) -> str:
    """A web address from a source, or "" when it is not a plain http(s) address."""
    url = str(url or "")
    return url if _URL.match(url) else ""


def version_key(tag: str):
    return [(0, int(x), "") if x.isdigit() else (1, 0, x) for x in re.split(r"(\d+)", tag or "") if x]


class Events:
    """What the pool noticed, newest first. Each event has an id so nothing is announced twice."""

    def __init__(self, existing: list[dict], today: str):
        self.old = [e for e in existing if isinstance(e, dict) and e.get("id")]
        self.ids = {e["id"] for e in self.old}
        self.today = today
        self.new: list[dict] = []

    def add(self, eid: str, section: str, title: str, detail: list[str] | None = None, why: str = ""):
        if eid in self.ids:
            return
        e = {"id": eid, "date": self.today, "section": section, "title": title}
        if detail:
            e["detail"] = detail[:2 * DIFF_LINES + 2]
        if why:
            e["why"] = why
        self.ids.add(eid)
        self.new.append(e)

    def all(self) -> list[dict]:
        return self.new + self.old


# ---------------------------------------------------------------------------------------------- the store
def open_store(paths: Paths):
    db = paths.work / "data" / "crawl.db"
    if not db.exists():
        return None
    from opencrawl.store import Store
    return Store(db)


def by_source(store) -> dict[str, list[dict]]:
    out: dict[str, list[dict]] = {}
    if store is None:
        return out
    for rec in store.iter_query("1"):
        out.setdefault(rec["source_id"], []).append(rec)
    return out


# ---------------------------------------------------------------------------------------------- projects
def item_state_date(m: dict) -> str | None:
    return day(m.get("merged") or m.get("closed") or m.get("updated"))


def build_project(reg: Registry, p: Project, recs: list[dict], prev: dict | None, ev: Events, now: dt.datetime) -> dict:
    keep = reg.settings.get("keep") or {}
    window = (now - dt.timedelta(days=float(keep.get("recent_days", 30)))).isoformat()
    limit = int((reg.settings.get("limits") or {}).get("releases", 10))
    base = {"name": p.name, "url": p.web_url, "forge": p.forge, "tier": p.tier, "origin": p.origin,
            "label": p.label}
    if not recs:
        return {**(prev or {}), **base, "read": bool((prev or {}).get("read"))}
    kinds: dict[str, list[dict]] = {}
    for r in recs:
        kinds.setdefault(r["kind"], []).append(r)

    repo_rec = next((r for r in kinds.get("repo", []) if r["meta"].get("record_id") == "repo"), None)
    rm = repo_rec["meta"] if repo_rec else {}
    repo = {"status": rm.get("status", "ok"), "moved_to": rm.get("moved_to"), "archived": bool(rm.get("archived")),
            "default_branch": rm.get("default_branch"), "pushed": day(repo_rec["published"]) if repo_rec else None,
            "http": rm.get("http")}
    repo = {k: v for k, v in repo.items() if v not in (None, False, "")}

    releases = []
    for r in sorted(kinds.get("release", []), key=lambda r: (r["published"] or "", version_key(r["meta"].get("tag"))),
                    reverse=True)[:limit]:
        m = r["meta"]
        releases.append({k: v for k, v in {
            "tag": m.get("tag"), "name": r["title"], "date": day(r["published"]), "prerelease": m.get("prerelease"),
            "url": r["url"], "notes": cut(r["text"], 300), "files": len(m.get("assets") or [])}.items()
            if v not in (None, "", 0)})
    tags = []
    for r in sorted(kinds.get("tag", []), key=lambda r: tag_order(r["meta"].get("tag") or ""), reverse=True)[:limit]:
        tags.append({k: v for k, v in {"tag": r["meta"].get("tag"), "date": day(r["published"]), "url": r["url"]}.items()
                     if v})

    items, merged, matches = {}, [], []
    for r in kinds.get("pull", []) + kinds.get("issue", []):
        m = r["meta"]
        key = m.get("record_id") or ""
        entry = {"kind": r["kind"], "title": cut(r["title"], 200), "state": m.get("state"),
                 "date": item_state_date(m), "url": r["url"]}
        if m.get("tracked"):
            items[key] = {**entry, "cited_in": m.get("cited_in") or []}
            continue
        if m.get("state") == "merged":
            if (m.get("merged") or "") < window:
                continue
            hits = rules_for(reg, "pull", p.id, r["title"], r["text"])
            words = p.kw.match(haystack(r["title"], r["text"]))
            # every merge of a daily project; for the others only merges that match our words (Mesa merges hundreds
            # a week, nearly all for other GPUs)
            if p.tier == "a" or hits or words:
                merged.append({k: v for k, v in {
                    "key": key, "title": entry["title"], "date": day(m.get("merged")), "url": r["url"],
                    "why": [h.id for h in hits] + [f'"{w}"' for w in words]}.items() if v})
            continue
        if (m.get("updated") or "") < window:
            continue
        hits = rules_for(reg, r["kind"], p.id, r["title"], r["text"])
        words = p.kw.match(haystack(r["title"], r["text"]))
        if hits or words:
            matches.append({**entry, "key": key, "why": [h.id for h in hits] + [f'"{w}"' for w in words]})
    merged.sort(key=lambda x: (x["date"] or "", x["key"]), reverse=True)
    matches.sort(key=lambda x: (x["date"] or "", x["key"]), reverse=True)

    commits = [r for r in kinds.get("commit", []) if (r["published"] or "") >= window]
    commit_matches = []
    for r in sorted(commits, key=lambda r: r["published"] or "", reverse=True):
        hits = rules_for(reg, "commit", p.id, r["title"])
        words = p.kw.match(haystack(r["title"]))
        if hits or words:
            commit_matches.append({"sha": r["meta"].get("sha"), "title": cut(r["title"], 200),
                                   "date": day(r["published"]), "url": r["url"],
                                   "why": [h.id for h in hits] + [f'"{w}"' for w in words]})

    files = {}
    for r in kinds.get("file", []):
        m = r["meta"]
        files[f"{m.get('ref')}:{m.get('path')}"] = {k: v for k, v in {
            "ref": m.get("ref"), "path": m.get("path"), "commit": m.get("commit"), "date": day(r["published"]),
            "title": cut(m.get("commit_title") or "", 160), "url": r["url"], "status": m.get("status", "ok"),
            "cited_in": m.get("cited_in") or []}.items() if v not in (None, "")}

    entry = {**base, "read": True, "repo": repo, "releases": releases, "tags": tags,
             "items": dict(sorted(items.items())), "merged": merged[:MAX_LIST], "matches": matches[:MAX_LIST],
             "commits": {"count": len(commits), "matches": commit_matches[:MAX_LIST]} if commits else {},
             "files": dict(sorted(files.items())), "problems": (rm.get("problems") or [])[:10]}
    project_events(reg, p, entry, prev, ev, recs)
    return entry


def _label(state: str) -> str:
    return "[doc]" if state == "merged" else "[report]"


def project_events(reg: Registry, p: Project, new: dict, prev: dict | None, ev: Events, recs: list[dict]):
    first = not (prev or {}).get("read")
    prev = prev or {}
    name = p.name
    why_p = p.why or p.kit_note
    text_of = {(r["kind"], r["meta"].get("record_id")): r["text"] for r in recs}

    # ---- the repository itself
    repo, prepo = new["repo"], prev.get("repo") or {}
    if repo.get("status") == "moved" and repo.get("moved_to") != prepo.get("moved_to"):
        ev.add(f"moved:{p.id}:{repo.get('moved_to')}", "look",
               f"**{name}** has moved: {p.web_url} now answers as **{q(repo.get('moved_to'), 120)}**. Update the registry "
               f"and the citations [doc]")
    if repo.get("status") == "gone" and prepo.get("status") != "gone":
        ev.add(f"gone:{p.id}:{ev.today}", "look",
               f"**{name}** is gone: {p.web_url} answers HTTP {repo.get('http', 404)}. The research cites it "
               f"{p.cited_urls} times [doc]")
    if repo.get("archived") and not prepo.get("archived"):
        ev.add(f"archived:{p.id}", "look", f"**{name}** was archived (read-only): no more releases or fixes will "
                                          f"come from it. {p.web_url} [doc]")

    # ---- releases and tags
    known, known_date = p.known.get("release"), p.known.get("date")
    rels = new["releases"]
    newer = []
    if known:
        if known_date:
            newer = [r for r in rels if r.get("tag") != known and (r.get("date") or "") > known_date]
        else:
            idx = next((i for i, r in enumerate(rels) if r.get("tag") == known), None)
            newer = rels[:idx] if idx else []
    newer_tags = {r.get("tag") for r in newer}
    known_note = f"newer than the research knows ({q(known, 60)}{', ' + nice(known_date) if known_date else ''})"
    if first:
        if newer:
            listed = ", ".join(f"{q(r.get('tag'), 60)} ({nice(r.get('date'))})" for r in newer[:5])
            ev.add(f"newer:{p.id}:{newer[0].get('tag')}", "look",
                   f"**{name}** has {len(newer)} release{'s' if len(newer) > 1 else ''} {known_note}: {listed} "
                   f"[doc] {u(newer[0].get('url'))}", why=why_p)
    else:
        seen = {r.get("tag") for r in prev.get("releases") or []} | {t.get("tag") for t in prev.get("tags") or []}
        for r in reversed(rels):
            if r.get("tag") in seen:
                continue
            notes = text_of.get(("release", f"release:{r.get('tag')}"), "")
            hits = rules_for(reg, "release", p.id, r.get("name"), r.get("tag"), notes)
            curated = p.origin in ("registry", "kit")
            extra = f" · {known_note}" if r.get("tag") in newer_tags else ""
            pre = " (pre-release)" if r.get("prerelease") else ""
            ev.add(f"release:{p.id}:{r.get('tag')}", "look" if (curated or hits or extra) else "release",
                   f"**{name}** released **{q(r.get('tag'), 60)}**{pre}" + (f" “{q(r.get('name'), 80)}”"
                                                                     if r.get("name") not in (None, r.get("tag")) else "")
                   + f" ({nice(r.get('date'))}){extra} [doc] {u(r.get('url'))}",
                   why=" ".join(x for x in (why_p if curated else "", why_of(hits)) if x))
        if not rels:
            for t in reversed(new["tags"]):
                if t.get("tag") in seen:
                    continue
                ev.add(f"tag:{p.id}:{t.get('tag')}", "look" if p.origin in ("registry", "kit") else "release",
                       f"**{name}** tagged **{q(t.get('tag'), 60)}** ({nice(t.get('date'))}) [doc] {u(t.get('url'))}",
                       why=why_p if p.origin in ("registry", "kit") else "")

    # ---- pull requests and issues the research follows
    pitems = prev.get("items") or {}
    for key, it in new["items"].items():
        old = pitems.get(key)
        cites = ", ".join(it.get("cited_in") or []) or "the registry's track list"
        if first or old is None:
            if it.get("state") == "gone":
                ev.add(f"item:{p.id}:{key}:gone", "look",
                       f"**{name}** {key}, cited in {cites}, is gone (HTTP 404) [report] {u(it.get('url'))}")
            continue
        if it.get("state") != old.get("state"):
            body = text_of.get((it["kind"], key), "")
            hits = rules_for(reg, it["kind"], p.id, it.get("title"), body)
            ev.add(f"item:{p.id}:{key}:{it.get('state')}:{it.get('date')}", "look",
                   f"**{name}** {key} “{q(it.get('title'), 100)}”: {old.get('state')} → **{it.get('state')}**"
                   f" ({nice(it.get('date'))}) {_label(it.get('state'))}. Cited in {cites}. {u(it.get('url'))}",
                   why=why_of(hits))

    if first:
        return
    # ---- merged lately, matching issues and commits
    seen = {m.get("key") for m in prev.get("merged") or []}
    for m in reversed(new["merged"]):
        if m["key"] in seen:
            continue
        body = text_of.get(("pull", m["key"]), "")
        hits = rules_for(reg, "pull", p.id, m.get("title"), body)
        found = ", ".join(m.get("why") or [])
        ev.add(f"merged:{p.id}:{m['key']}", "look" if hits else "merged",
               f"**{name}** merged {m['key']} “{q(m.get('title'), 120)}” ({nice(m.get('date'))}) [doc]"
               + (f" · matches {found}" if found else "") + f" {u(m.get('url'))}", why=why_of(hits))
    seen = {m.get("key") for m in prev.get("matches") or []}
    for m in reversed(new["matches"]):
        if m["key"] in seen:
            continue
        ev.add(f"match:{p.id}:{m['key']}", "issue",
               f"**{name}** {m['key']} “{q(m.get('title'), 120)}” ({m.get('state')}, {nice(m.get('date'))}) [report] · "
               f"matches {', '.join(m.get('why') or [])} {u(m.get('url'))}")
    seen = {c.get("sha") for c in (prev.get("commits") or {}).get("matches") or []}
    for c in reversed((new.get("commits") or {}).get("matches") or []):
        if c.get("sha") in seen:
            continue
        ev.add(f"commit:{p.id}:{c.get('sha')}", "commit",
               f"**{name}** commit {q(c.get('sha'), 12)} “{q(c.get('title'), 120)}” ({nice(c.get('date'))}) [doc] · matches "
               f"{', '.join(c.get('why') or [])} {u(c.get('url'))}")

    # ---- code files the research quotes
    pfiles = prev.get("files") or {}
    for key, f in new["files"].items():
        old = pfiles.get(key)
        if old is None:
            continue
        quoted = ", ".join(f.get("cited_in") or [])
        if f.get("status") == "gone" and old.get("status") != "gone":
            ev.add(f"file:{p.id}:{key}:gone", "file",
                   f"**{name}** `{f.get('path')}` is no longer on {f.get('ref')} [doc]. Quoted in {quoted}")
        elif f.get("commit") and old.get("commit") and f["commit"] != old["commit"]:
            ev.add(f"file:{p.id}:{key}:{f['commit']}", "file",
                   f"**{name}** `{f.get('path')}` ({f.get('ref')}) changed: “{q(f.get('title'), 100)}” "
                   f"({nice(f.get('date'))}) [doc]. Quoted in {quoted}. {u(f.get('url'))}")


def build_projects(reg, recs_by_source, prev_all: dict, ev: Events, now) -> dict:
    out = {}
    for p in reg.projects:
        out[p.id] = build_project(reg, p, recs_by_source.get(f"p:{p.id}", []), prev_all.get(p.id), ev, now)
    return out


# ---------------------------------------------------------------------------------------------- watched pages
VERSION_NAME = re.compile(r"^\d{4}-\d{2}-\d{2}\.txt$")
WAYBACK_NAME = re.compile(r"^wayback-\d{4}-\d{2}-\d{2}\.txt$")


def page_dir(paths: Paths, pid: str) -> Path:
    return paths.archive / "pages" / pid


def versions(paths: Paths, pid: str, wayback: bool = False) -> list[Path]:
    """The committed copies of a page's text, oldest first: the pool's own readings (YYYY-MM-DD.txt, one per day
    the text changed) or the Wayback Machine's (wayback-YYYY-MM-DD.txt)."""
    d = page_dir(paths, pid)
    rx = WAYBACK_NAME if wayback else VERSION_NAME
    return sorted(p for p in d.glob("*.txt") if rx.match(p.name)) if d.is_dir() else []


def _keep_newest(files: list[Path], keep: int) -> None:
    for old in files[: max(0, len(files) - max(1, keep))]:
        old.unlink()


def save_version(paths: Paths, pid: str, day: str, text: str, keep: int) -> bool:
    """Commit today's text of a page as its newest version, unless the newest version already holds it."""
    have = versions(paths, pid)
    if have and have[-1].read_text(encoding="utf-8", errors="replace") == text:
        return False
    d = page_dir(paths, pid)
    d.mkdir(parents=True, exist_ok=True)
    (d / f"{day}.txt").write_text(text, encoding="utf-8")
    _keep_newest(versions(paths, pid), keep)
    return True


def build_pages(reg, recs_by_source, prev_all: dict, ev: Events, paths: Paths) -> dict:
    """The watched pages. Each change is compared with the text it replaced, taken from (in order) the work
    folder's snapshot, the newest committed version in archive/pages/<id>/, or the Wayback Machine's newest
    capture (labelled as such). Every new text is committed there as a version, so the comparison survives a lost
    work folder."""
    from .web import text_hash
    from .wayback import ts_day

    out = {}
    paths.snapshots.mkdir(parents=True, exist_ok=True)
    keep = int((reg.settings.get("keep") or {}).get("page_versions", 30))
    for pg in reg.pages:
        prev = prev_all.get(pg.id) or {}
        rec = next(iter(recs_by_source.get(f"page:{pg.id}", [])), None)
        base = {"url": pg.url, "label": pg.label, "tier": pg.tier, "about": pg.about}
        if rec is None:
            out[pg.id] = {**prev, **base, "read": bool(prev.get("read"))}
            continue
        m = rec["meta"]
        entry = {**base, "read": True, "title": rec["title"] or prev.get("title", ""), "status": m.get("status"),
                 "http": m.get("http"), "final_url": m.get("final_url"), "chars": m.get("chars"),
                 "hash": prev.get("hash"), "changed": prev.get("changed")}
        snap = paths.snapshots / f"{pg.id}.txt"
        label = f"[{pg.label}]"
        if m.get("status") == "ok":
            entry["hash"] = m.get("hash")
            if prev.get("read") and prev.get("hash") and prev["hash"] != m.get("hash"):
                entry["changed"] = ev.today
                earlier, against = None, ""
                if snap.exists():
                    earlier = snap.read_text(encoding="utf-8", errors="replace")
                else:
                    ours = versions(paths, pg.id)
                    if ours:
                        earlier = ours[-1].read_text(encoding="utf-8", errors="replace")
                        if text_hash(earlier) != prev["hash"]:
                            against = f"the pool's copy of {nice(ours[-1].stem)}"
                    else:
                        wb = next(iter(recs_by_source.get(f"wayback:{pg.id}", [])), None)
                        wm = (wb or {}).get("meta") or {}
                        if wb and wm.get("text_status") == "ok" and wb.get("text") and wm.get("hash") != m.get("hash"):
                            earlier = wb["text"]
                            against = f"the Wayback Machine's copy of {nice(ts_day(wm.get('text_ts', '')))}"
                detail, hits = [], []
                if earlier is not None:
                    added, removed = diff_lines(earlier, rec["text"])
                    detail = [f"added: {q(x, 200)}" for x in added[:DIFF_LINES]] + \
                             [f"removed: {q(x, 200)}" for x in removed[:DIFF_LINES]]
                    more = len(added) + len(removed) - len(detail)
                    if more > 0:
                        detail.append(f"… and {more} more lines")
                    hits = rules_for(reg, "page", "", "\n".join(added + removed))
                    summary = f"{len(added)} lines added, {len(removed)} removed" + \
                              (f", against {against}" if against else "")
                else:
                    summary = "the earlier text was not kept, so no line comparison"
                ev.add(f"page:{pg.id}:{m.get('hash')}", "look" if hits else "page",
                       f"**{q(entry['title'] or pg.id, 120)}** changed ({summary}) {label} {pg.url}", detail=detail,
                       why=" ".join(x for x in (why_of(hits), pg.why if hits else "") if x))
            snap.write_text(rec["text"] or "", encoding="utf-8")
            if rec["text"]:
                save_version(paths, pg.id, entry["changed"] or ev.today, rec["text"], keep)
        elif m.get("status") == "gone" and prev.get("read") and prev.get("status") != "gone":
            ev.add(f"pagegone:{pg.id}:{ev.today}", "page",
                   f"**{q(entry['title'] or pg.id, 120)}** no longer opens (HTTP {m.get('http')}) {label} {pg.url}",
                   why=pg.why)
        out[pg.id] = {k: v for k, v in entry.items() if v not in (None, "")}
    return out


# ---------------------------------------------------------------------------------------------- the archive tracker
def build_archive(reg, recs_by_source, prev: dict, pages: dict, paths: Paths) -> dict:
    """The tracker: for every watched page, what the pool itself has kept (versions in archive/pages/<id>/) and what
    the Wayback Machine holds (its newest captures, its oldest, whether its newest copy matches the pool's latest
    text). Also commits the Wayback Machine's newest copy beside the pool's own versions. No read times: those
    change every run and live in data/state.json, so a quiet run changes nothing here."""
    from .wayback import ts_day

    wb_set = reg.settings.get("wayback") or {}
    keep_copies = int(wb_set.get("keep_copies", 3))
    prev_pages = (prev or {}).get("pages") or {}
    out = {}
    for pg in reg.pages:
        old = prev_pages.get(pg.id) or {}
        ours = versions(paths, pg.id)
        entry = {"url": pg.url, "label": pg.label, "versions": len(ours),
                 "first_version": ours[0].stem if ours else None, "last_version": ours[-1].stem if ours else None,
                 "last_change": (pages.get(pg.id) or {}).get("changed")}
        rec = next(iter(recs_by_source.get(f"wayback:{pg.id}", [])), None)
        if rec is None:
            wb = dict(old.get("wayback") or {})
        else:
            m = rec["meta"]
            caps = m.get("captures") or []
            wb = {"status": m.get("status"), "captures": len(caps),
                  "newest": ts_day(caps[0]["ts"]) if caps else None,
                  "oldest": ts_day(m.get("first", "")) or None,
                  "copy": m.get("text_status"), "copy_of": ts_day(m.get("text_ts", "")) or None,
                  "copy_hash": m.get("hash")}
            if m.get("text_status") == "ok" and rec.get("text") and wb["copy_of"]:
                d = page_dir(paths, pg.id)
                f = d / f"wayback-{wb['copy_of']}.txt"
                if not f.exists():
                    d.mkdir(parents=True, exist_ok=True)
                    f.write_text(rec["text"], encoding="utf-8")
                    _keep_newest(versions(paths, pg.id, wayback=True), keep_copies)
        page_hash = (pages.get(pg.id) or {}).get("hash")
        if wb.get("copy_hash") and page_hash:
            wb["matches_latest"] = wb["copy_hash"] == page_hash
        entry["wayback"] = {k: v for k, v in wb.items() if v not in (None, "")}
        entry["wayback_copies"] = [p.stem.removeprefix("wayback-") for p in versions(paths, pg.id, wayback=True)]
        out[pg.id] = {k: v for k, v in entry.items() if v not in (None, "", [])}
    return {"pages": out}


# ---------------------------------------------------------------------------------------------- vendor channels
def build_vendor(reg, recs_by_source, prev_all: dict, ev: Events) -> dict:
    out = {"firmware": {}, "steam": {}}
    for fw in reg.firmware:
        prev = (prev_all.get("firmware") or {}).get(fw.id) or {}
        recs = recs_by_source.get(f"fw:{fw.id}", [])
        entry = {"model": fw.model, "regions": dict(prev.get("regions") or {}), "history": list(prev.get("history") or [])}
        for r in sorted(recs, key=lambda r: r["meta"].get("region", "")):
            m = r["meta"]
            region = m.get("region")
            old = entry["regions"].get(region) or {}
            if old.get("latest") == m.get("latest"):
                continue
            entry["regions"][region] = {"latest": m.get("latest"), "android": m.get("android"), "since": ev.today}
            entry["history"].insert(0, {"date": ev.today, "region": region, "latest": m.get("latest"),
                                        "android": m.get("android")})
            what = f"{fw.model} ({region}): **{q(m.get('latest'), 80)}**, Android {q(m.get('android'), 4) or '?'}"
            if old:
                hits = rules_for(reg, "firmware", "", f"{fw.model} Android {m.get('android')}", m.get("latest"))
                ev.add(f"fw:{fw.id}:{region}:{m.get('latest')}", "look",
                       f"Samsung lists new firmware for {what} (was {q(old.get('latest'), 80)}, Android "
                       f"{old.get('android') or '?'}) [vendor]", why=" ".join(x for x in (fw.why, why_of(hits)) if x))
            else:
                ev.add(f"fw:{fw.id}:{region}:{m.get('latest')}", "vendor",
                       f"First reading: Samsung lists {what} [vendor]. Compare with the phone's own build "
                       f"(Settings › About phone › Software information)", why=fw.why)
        entry["history"] = entry["history"][:50]
        out["firmware"][fw.id] = entry
    for st in reg.steam:
        prev = (prev_all.get("steam") or {}).get(st.id) or {}
        recs = recs_by_source.get(f"steam:{st.id}", [])
        items = {i["gid"]: i for i in prev.get("items") or []}
        first = not prev.get("read")
        for r in recs:
            m = r["meta"]
            gid = m.get("record_id")
            if gid in items:
                continue
            items[gid] = {"gid": gid, "title": cut(r["title"], 200), "date": day(r["published"]), "url": r["url"],
                          "label": m.get("label"), "feed": m.get("feed"), "notes": cut(r["text"], 300)}
            # Steam lists press columns and weekly GTA Online events too: only an item a rule picks up (an
            # update, the launcher, activation, Enhanced) reaches the digest; vendor/steam.md lists them all
            hits = [] if first else rules_for(reg, "steam", "", r["title"], r["text"])
            if hits:
                lab = f"[{m.get('label')}]"
                ev.add(f"steam:{st.id}:{gid}", "look",
                       f"**{st.name}** on Steam: “{q(r['title'], 120)}” ({nice(r['published'])}, "
                       f"{q(m.get('feed') or 'news', 60)}) {lab} {u(r['url'])}", why=why_of(hits))
        ordered = sorted(items.values(), key=lambda i: (i.get("date") or "", i["gid"]), reverse=True)[:20]
        out["steam"][st.id] = {"appid": st.appid, "name": st.name, "read": bool(recs) or prev.get("read", False),
                               "items": ordered}
    return out


# ---------------------------------------------------------------------------------------------- news
def build_news(reg, recs_by_source, prev: dict, ev: Events, now: dt.datetime) -> dict:
    months = int((reg.settings.get("keep") or {}).get("news_months", 6))
    oldest = (now.replace(day=1) - dt.timedelta(days=31 * (months - 1))).strftime("%Y-%m")
    items = {k: v for k, v in (prev.get("items") or {}).items() if (v.get("date") or "")[:7] >= oldest}
    feeds_seen = set(prev.get("feeds_seen") or [])
    for f in reg.feeds:
        sid = f"feed:{f.id}"
        recs = recs_by_source.get(sid, [])
        first = f.id not in feeds_seen
        for r in recs:
            m = r["meta"]
            key = f"{f.id}|{m.get('record_id')}"
            if key in items:
                continue
            date = day(r["published"]) or day(r["first_seen"])
            if (date or "")[:7] < oldest:
                continue
            hits = rules_for(reg, "news", "", r["title"], r["text"])
            items[key] = {"feed": f.id, "site": f.site or f.id, "title": cut(r["title"], 200), "url": r["url"],
                          "date": date, "label": m.get("label", f.label), "groups": m.get("groups") or [],
                          "rules": [h.id for h in hits]}
            if not first:
                ev.add(f"news:{key}", "look" if hits else "news",
                       f"{q(f.site or f.id, 60)}: “{q(r['title'], 140)}” ({nice(date)}) [{m.get('label', f.label)}] · "
                       f"{', '.join(m.get('groups') or []) or 'its own blog'} {u(r['url'])}", why=why_of(hits))
        if recs:
            feeds_seen.add(f.id)
    ordered = dict(sorted(items.items(), key=lambda kv: (kv[1].get("date") or "", kv[0]), reverse=True))
    return {"feeds_seen": sorted(feeds_seen), "items": ordered}


# ---------------------------------------------------------------------------------------------- cited pages
def build_links(reg, recs_by_source, prev: dict, ev: Events) -> dict:
    old = prev.get("links") or {}
    out = {}
    for sid, recs in recs_by_source.items():
        if not sid.startswith("links:"):
            continue
        for r in recs:
            url = r["meta"].get("record_id") or r["url"]
            c = reg.cited.get(url)
            if c is None:
                continue            # no longer cited
            m = r["meta"]
            before = old.get(url) or {}
            status = m.get("status")
            entry = {"status": status, "http": m.get("http"), "final_url": m.get("final_url"),
                     "since": before.get("since") if before.get("status") == status else ev.today}
            if status == "gone" and before.get("status") in ("ok", "moved"):
                ev.add(f"link:{url}:gone:{ev.today}", "links",
                       f"A cited page no longer opens (HTTP {m.get('http')}): {u(url)} · cited in {', '.join(c.files[:4])}")
            out[url] = {k: v for k, v in entry.items() if v not in (None, "")}
    for url, entry in old.items():           # pages not checked this time keep their last result
        if url not in out and url in reg.cited:
            out[url] = entry
    return {"links": dict(sorted(out.items()))}


# ---------------------------------------------------------------------------------------------- run status
REASONS = (
    (re.compile(r"^blocked", re.I), "the site blocks automated reading"),
    (re.compile(r"robots\.txt", re.I), "robots.txt asks crawlers not to read it"),
    (re.compile(r"RateLimited|rate limit", re.I), "API rate limit (tried again later)"),
    (re.compile(r"HTTP 404|HTTP 410", re.I), "not found (HTTP 404)"),
    (re.compile(r"HTTP 40[13]", re.I), "refused (HTTP 401/403)"),
    (re.compile(r"HTTP 5\d\d|Timeout|ConnectionError", re.I), "the server did not answer properly"),
)


def reason(status: str) -> str:
    for rx, text in REASONS:
        if rx.search(status or ""):
            return text
    m = re.search(r"\b([A-Z][A-Za-z]+Error)\b", status or "")
    return f"error ({m.group(1)})" if m else "error"


def build_state(reg, source_ids: list[dict], progress: dict, now: dt.datetime) -> dict:
    cad = reg.settings.get("cadence_days") or {}
    sources, failing = {}, []
    last_run = None
    for s in source_ids:
        p = progress.get(s["id"]) or {}
        status = str(p.get("status") or "not read yet")
        last_ok = p.get("last_ok")
        if p.get("last_run") and (last_run is None or p["last_run"] > last_run):
            last_run = p["last_run"]
        ok = status.startswith(("ok", "partial", "skipped", "waiting", "running", "not read"))
        sources[s["id"]] = {k: v for k, v in {"status": "ok" if status == "ok" else (status if ok else reason(status)),
                                              "last_ok": last_ok}.items() if v}
        if ok or s["id"].startswith("links:"):
            continue
        days = float(cad.get(s.get("tier", "b"), 7))
        stale = not last_ok or (now - dt.datetime.fromisoformat(last_ok)).total_seconds() > 2 * days * 86400
        if stale:
            failing.append({"id": s["id"], "url": s.get("url"), "reason": reason(status), "last_ok": day(last_ok)})
    return {"last_run": last_run, "sources": sources, "failing": failing}


def load_progress(paths: Paths) -> dict:
    p = paths.work / "state" / "progress.json"
    try:
        return json.loads(p.read_text()) if p.exists() else {}
    except ValueError:
        return {}


def write_json(path: Path, obj) -> bool:
    text = dump(obj)
    if path.exists() and path.read_text(encoding="utf-8") == text:
        return False
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    return True
