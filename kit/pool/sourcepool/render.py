"""Write what the pool knows into research/pool/: the digest, a page per project, pages, news, vendor channels,
links, the history, and the machine-readable data/*.json.

Every generated file depends only on what the sources say, never on the time of the run, so a run that finds
nothing new leaves the folder unchanged (except data/state.json, the run log).
"""
from __future__ import annotations

import datetime as dt
import re
from urllib.parse import urlsplit
from pathlib import Path

from . import build
from .build import Events, nice, q, u
from .forge import web_item
from .paths import Paths
from .registry import Registry

SECTIONS = (
    ("look", "Needs a look"),
    ("release", "New releases and tags"),
    ("merged", "Merged lately"),
    ("file", "Quoted code that changed"),
    ("page", "Pages that changed"),
    ("vendor", "Vendor channels"),
    ("issue", "Issues and pull requests that match our questions"),
    ("commit", "Commits that match our words"),
    ("news", "News"),
    ("links", "Broken links"),
)
TIER_WORDS = {"a": "daily", "b": "weekly", "c": "monthly"}
FORGE_NAMES = {"github": "GitHub", "forgejo": "Forgejo", "gitlab": "GitLab"}
GENERATED = "<!-- Written by kit/pool (python -m sourcepool). Edits here are overwritten; change research/pool/registry/ instead. -->"
LABELS_LINE = ("Labels: **[doc]** a project's own release, merge, tag or file · **[vendor]** a company's own channel · "
               "**[report]** an issue, an unmerged pull request or a user page, not checked · **[lead]** press, "
               "not opened.")


def long_day(d: str) -> str:
    t = dt.date.fromisoformat(d)
    return f"{t.day} {t.strftime('%B')} {t.year}"


def link(text: str, url: str | None) -> str:
    url = u(url)
    return f"[{text}]({url})" if url else text


def write(path: Path, text: str) -> bool:
    if path.exists() and path.read_text(encoding="utf-8") == text:
        return False
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    return True


def event_lines(e: dict) -> list[str]:
    out = [f"- {e['title']}"]
    for d in e.get("detail") or []:
        out.append(f"  - {d}")
    if e.get("why"):
        out.append(f"  - *Why it matters:* {e['why']}")
    return out


def events_md(events: list[dict], heading: str = "##") -> list[str]:
    """Events grouped by day (newest first), then by section."""
    out: list[str] = []
    days = sorted({e["date"] for e in events}, reverse=True)
    for d in days:
        out += ["", f"{heading} {long_day(d)}"]
        todays = [e for e in events if e["date"] == d]
        for key, title in SECTIONS:
            sec = [e for e in todays if e["section"] == key]
            if not sec:
                continue
            out += ["", f"{heading}# {title}", ""]
            for e in sec:
                out += event_lines(e)
    return out


# ---------------------------------------------------------------------------------------------- the digest
def by_hand_what(projects: int, pages: int) -> str:
    """'1 project and 3 pages', '2 projects', '1 page'."""
    bits = [f"{n} {word}{'s' if n != 1 else ''}" for n, word in ((projects, "project"), (pages, "page")) if n]
    return " and ".join(bits)


def digest_md(reg: Registry, events: list[dict], state: dict, projects: dict, has_history: bool) -> str:
    from .collect import link_sources

    n_links = sum(len(s["pool"]["urls"]) for s in link_sources(reg)) if reg.settings.get("link_check", True) else 0
    read = [p for p in reg.projects if not p.refused]
    tiers = {t: sum(1 for p in read if p.tier == t) for t in "abc"}
    by_hand = len(reg.projects) - len(read)
    last = max((e["date"] for e in events), default=None)
    lines = [
        "# Source pool: what changed", "", GENERATED, "",
        "Newest first. The pool reads every source the research relies on and lists what changed, so it is here "
        "when you next open the repository. It never edits STATE.md or a report: check a change, then update them "
        "(and bump `known` in [registry/projects.yaml](registry/projects.yaml) when a report takes in a new release).",
        "", LABELS_LINE, "",
        f"**Last change found:** {nice(last) if last else 'none yet'}. **What is read:** {len(read)} projects "
        f"({tiers['a']} daily, {tiers['b']} weekly, {tiers['c']} monthly), {len(reg.pages)} pages, "
        f"{len(reg.feeds)} news feeds, {len(reg.firmware)} firmware listing, {len(reg.steam)} Steam news, and "
        f"{n_links} other cited pages once a month" +
        (f"; {by_hand_what(by_hand, len(reg.by_hand))} on sites that refuse automated reading "
         f"{'are' if by_hand + len(reg.by_hand) != 1 else 'is'} listed to check by hand"
         if by_hand or reg.by_hand else "") +
        ". Folders: [projects/](projects/README.md) · "
        "[pages/](pages/README.md) · [news/](news/README.md) · [vendor/](vendor/README.md) · "
        "[links/](links/README.md) · [archive/](archive/README.md)" + (" · [history/](history/)" if has_history else "") +
        " · [data/](data/).",
    ]
    failing = [f for f in state.get("failing") or [] if not f["id"].startswith("links:")]
    if failing:
        lines += ["", "## Sources that could not be read", ""]
        for f in failing:
            since = f"; last read {nice(f['last_ok'])}" if f.get("last_ok") else "; never read yet"
            lines.append(f"- {source_name(reg, f['id'], projects)}: {f['reason']}{since}")
    if events:
        lines += events_md(events)
    elif not state.get("last_run"):
        lines += ["", "**Not started yet.** The pool has not read its sources: the daily run starts once the "
                  "repository variable `POOL_ENABLED` is `true` (how: [README.md](README.md)). Until then the project "
                  "pages list what each will follow, and [links/](links/README.md) already shows citations of "
                  "look-alike copies and old addresses."]
    else:
        lines += ["", "Nothing has changed since the pool started. The first run is a baseline: from then on, every "
                  "release, merge, state change, page change and news item shows here."]
    return "\n".join(lines) + "\n"


def source_name(reg: Registry, sid: str, projects: dict) -> str:
    kind, _, rest = sid.partition(":")
    if kind == "p":
        p = reg.project(rest)
        return f"**{p.name}** ({p.host}/{p.repo})" if p else rest
    if kind == "page":
        pg = next((x for x in reg.pages if x.id == rest), None)
        return f"page **{rest}** ({pg.url})" if pg else rest
    if kind == "feed":
        f = next((x for x in reg.feeds if x.id == rest), None)
        return f"news feed **{f.site if f else rest}**"
    if kind == "fw":
        return f"Samsung's firmware listing ({rest})"
    if kind == "steam":
        s = next((x for x in reg.steam if x.id == rest), None)
        return f"Steam news for **{s.name if s else rest}**"
    return sid


# ---------------------------------------------------------------------------------------------- projects
def origin_words(p) -> str:
    if p.origin == "registry":
        return "in the registry"
    if p.origin == "kit":
        return "in kit/watch/projects.json"
    return f"the research cites it {p.cited_urls} time{'s' if p.cited_urls != 1 else ''}"


def item_sort(key: str):
    m = re.match(r"^([#!])(\d+)$", key or "")
    return (m.group(1), int(m.group(2))) if m else ("~", 0)


def project_md(reg: Registry, p, e: dict) -> str:
    when = "not read (its site refuses automated reading)" if p.refused else f"checked {TIER_WORDS[p.tier]}"
    lines = [f"# {p.name}", "", GENERATED, "",
             f"[{p.label}] {FORGE_NAMES[p.forge]} · {p.web_url} · {when} · followed because {origin_words(p)}"]
    if p.why:
        lines += ["", f"**Why it matters:** {p.why}"]
    if p.kit_note and p.kit_note != p.why:
        lines += ["", f"**On a new release (kit/watch):** {p.kit_note}"]
    if p.learned:
        lines += ["", "**What the research learned:**"] + [f"- {x}" for x in p.learned]
    if p.mirror_of:
        lines += ["", f"**Official mirror of:** https://{p.mirror_of} (its home, where merge requests and issues "
                      "live; citations there count for this project)"]
    if p.moved_from:
        lines += ["", "**Same project, old address (cite the new one):** " + " · ".join(p.moved_from)]
    if p.not_:
        lines += ["", "**Not this project (look-alike copies):** " + " · ".join(p.not_)]
    repo = e.get("repo") or {}
    if repo.get("status") == "moved":
        lines += ["", f"**Moved:** the forge now answers as **{q(repo.get('moved_to'), 120)}**. Update the registry "
                      "entry and the citations."]
    elif repo.get("status") == "gone":
        lines += ["", f"**Gone:** the repository answers HTTP {repo.get('http', 404)}."]
    if repo.get("archived"):
        lines += ["", "**Archived:** read-only; nothing new will come from it."]
    if p.refused:
        lines += ["", f"**Not read: its site refuses automated reading.** {q(p.refused, 300)} Check it by hand: "
                      f"{p.web_url}" + (f" (releases: {p.web_url}/-/tags)" if p.forge == "gitlab" else "")]
        items = sorted({(k or ("pull" if p.forge == "gitlab" else "issue"), n) for (k, n) in p.cited_items} |
                       {(k or ("pull" if p.forge == "gitlab" else "issue"), n) for (k, n) in p.track},
                       key=lambda kn: (kn[1], kn[0]))
        if items:
            lines += ["", "**Pull requests and issues the research follows, to check by hand:**"] + [
                f"- {'!' if p.forge == 'gitlab' and k == 'pull' else '#'}{n}: {web_item(p.forge, p.web_url, k, n)}"
                for k, n in items]
        if p.cited_files:
            lines += ["", "**Code the research quotes from it:** " +
                      ", ".join(f"`{path}` on {q(ref, 40)}" for ref, path in sorted(p.cited_files))]
        return "\n".join(lines) + "\n"
    if not e.get("read"):
        lines += ["", "Not read yet: it is read on the next run that has time for it."]
        followed = sorted({f"{'!' if p.forge == 'gitlab' and k == 'pull' else '#'}{n}" for (k, n) in p.cited_items} |
                          {f"{'!' if p.forge == 'gitlab' and (k or 'pull') == 'pull' else '#'}{n}" for (k, n) in p.track},
                          key=item_sort)
        if followed:
            lines += ["", "**Pull requests and issues it will follow:** " + ", ".join(followed)]
        if p.cited_files:
            lines += ["", "**Code the research quotes from it:** " +
                      ", ".join(f"`{path}` on {q(ref, 40)}" for ref, path in sorted(p.cited_files))]
        return "\n".join(lines) + "\n"
    known = p.known.get("release")
    rels = e.get("releases") or []
    if known:
        newer = [r for r in rels if p.known.get("date") and (r.get("date") or "") > p.known["date"]]
        lines += ["", f"**The research is built on:** {q(known, 60)}" +
                  (f" ({nice(p.known.get('date'))})" if p.known.get("date") else "") +
                  (". **Newer:** " + ", ".join(f"{q(r.get('tag'), 60)} ({nice(r.get('date'))})" for r in newer)
                   if newer else ". Nothing newer has been released.")]
    if rels:
        lines += ["", "## Releases", ""]
        for r in rels:
            name = f" “{q(r.get('name'), 80)}”" if r.get("name") and r.get("name") != r.get("tag") else ""
            extra = " · pre-release" if r.get("prerelease") else ""
            files = f" · {r['files']} file{'s' if r['files'] != 1 else ''}" if r.get("files") else ""
            lines.append(f"- {link('**' + q(r.get('tag'), 60) + '**', r.get('url'))}{name} · {nice(r.get('date'))}"
                         f"{extra}{files}")
            if r.get("notes"):
                lines.append(f"  - {q(r['notes'], 300)}")
    elif e.get("tags"):
        lines += ["", "## Tags (newest first)", ""]
        for t in e["tags"]:
            when = f" · {nice(t.get('date'))}" if t.get("date") else ""     # only the newest few are dated
            lines.append(f"- {link(q(t.get('tag'), 60), t.get('url'))}{when}")
    items = e.get("items") or {}
    if items:
        lines += ["", "## Pull requests and issues the research follows", ""]
        for key in sorted(items, key=item_sort):
            it = items[key]
            kind = "pull request" if it.get("kind") == "pull" else "issue"
            cites = ", ".join(it.get("cited_in") or []) or "the registry's track list"
            if it.get("state") == "gone":
                lines.append(f"- {key} {kind}: **gone** (the forge answers 404) · cited in {cites}")
                continue
            lines.append(f"- {link(key, it.get('url'))} {kind}: **{it.get('state')}** {nice(it.get('date'))} · "
                         f"“{q(it.get('title'), 140)}” · cited in {cites}")
    if e.get("merged"):
        days = int((reg.settings.get("keep") or {}).get("recent_days", 30))
        lines += ["", f"## Merged in the last {days} days" + ("" if p.tier == "a" else " that match our words"), ""]
        for m in e["merged"]:
            why = f" · matches {', '.join(m['why'])}" if m.get("why") else ""
            lines.append(f"- {link(m['key'], m.get('url'))} “{q(m.get('title'), 140)}” · {nice(m.get('date'))}{why}")
    if e.get("matches"):
        lines += ["", "## Issues and pull requests that match our questions", "",
                  "Reports, not facts: what users or developers say, unchecked.", ""]
        for m in e["matches"]:
            lines.append(f"- {link(m['key'], m.get('url'))} “{q(m.get('title'), 140)}” · {m.get('state')} "
                         f"{nice(m.get('date'))} · matches {', '.join(m.get('why') or [])}")
    commits = e.get("commits") or {}
    if commits.get("matches"):
        lines += ["", f"## Commits that match our words ({commits.get('count', 0)} commits in the window)", ""]
        for c in commits["matches"]:
            lines.append(f"- {link(q(c.get('sha'), 12), c.get('url'))} “{q(c.get('title'), 140)}” · "
                         f"{nice(c.get('date'))} · matches {', '.join(c.get('why') or [])}")
    files = e.get("files") or {}
    if files:
        lines += ["", "## Code the research quotes", "", "The latest commit that touched each file on its branch.", ""]
        for key in sorted(files):
            f = files[key]
            where = f"`{f.get('path')}` on {q(f.get('ref'), 40)}"
            if f.get("status") == "gone":
                lines.append(f"- {where}: **no longer there** · quoted in {', '.join(f.get('cited_in') or [])}")
            else:
                lines.append(f"- {link(where, f.get('url'))}: {nice(f.get('date'))} “{q(f.get('title'), 100)}” · "
                             f"quoted in {', '.join(f.get('cited_in') or [])}")
    if e.get("problems"):
        lines += ["", "## Problems reading it", ""] + [f"- {q(x, 200)}" for x in e["problems"]]
    return "\n".join(lines) + "\n"


def projects_index_md(reg: Registry, projects: dict) -> str:
    lines = ["# Projects the research follows", "", GENERATED, "",
             "One page per project: its releases, the pull requests and issues the research cites, and the code it "
             "quotes. Daily and weekly projects are in [../registry/projects.yaml](../registry/projects.yaml) or "
             "kit/watch; monthly ones are every other repository the research cites."]
    for tier, title in (("a", "Checked daily"), ("b", "Checked weekly"), ("c", "Checked monthly (cited)"),
                        ("refused", "Check by hand (the site refuses automated reading)")):
        ps = sorted((p for p in reg.projects if (p.tier == tier and not p.refused) or (tier == "refused" and p.refused)),
                    key=lambda p: p.name.lower())
        if not ps:
            continue
        lines += ["", f"## {title}", ""]
        for p in ps:
            e = projects.get(p.id) or {}
            bits = []
            rel = (e.get("releases") or [None])[0] or (e.get("tags") or [None])[0]
            if rel:
                bits.append(f"newest {q(rel.get('tag'), 40)} ({nice(rel.get('date'))})")
            items = e.get("items") or {}
            if items:
                open_n = sum(1 for i in items.values() if i.get("state") == "open")
                bits.append(f"{len(items)} followed ({open_n} open)")
            repo = e.get("repo") or {}
            if repo.get("status") in ("moved", "gone"):
                bits.append(f"**{repo['status']}**")
            if repo.get("archived"):
                bits.append("archived")
            if p.refused:
                bits.append(q(p.refused, 160))
            elif not e.get("read"):
                bits.append("not read yet")
            lines.append(f"- [{p.name}]({p.id}.md) · {p.host}/{p.repo}" + (" · " + " · ".join(bits) if bits else ""))
    return "\n".join(lines) + "\n"


# ---------------------------------------------------------------------------------------------- pages, news, vendor
def pages_md(reg: Registry, pages: dict) -> str:
    lines = ["# Watched pages", "", GENERATED, "",
             "Pages the research relies on, read on their tier's schedule. A change lists the added and removed lines "
             "in the digest. Edit the list in [../registry/pages.yaml](../registry/pages.yaml).", "", LABELS_LINE]
    for pg in reg.pages:
        e = pages.get(pg.id) or {}
        if not e.get("read"):
            status = "not read yet"
        elif e.get("status") == "ok":
            status = "opens" + (f", last change {nice(e['changed'])}" if e.get("changed") else ", no change seen")
        else:
            status = {"gone": f"**does not open** (HTTP {e.get('http')})", "error": f"error (HTTP {e.get('http')})",
                      "empty": "opens, but shows no text to the crawler (built by script)",
                      "too large": "too large to read"}.get(e.get("status"), e.get("status") or "?")
        title = f" “{q(e['title'], 100)}”" if e.get("title") else ""
        lines += ["", f"- **{pg.id}**{title} [{pg.label}] · checked {TIER_WORDS[pg.tier]} · {status}"]
        if pg.about:
            lines.append(f"  - {pg.about}")
        if pg.why:
            lines.append(f"  - *Why:* {pg.why}")
        lines.append(f"  - {pg.url}")
    if reg.by_hand:
        lines += ["", "## Check by hand", "",
                  "The research relies on these too, but their sites ask crawlers not to read them (robots.txt) or "
                  "refuse them, so the pool never does. Open them now and then (registry/pages.yaml `by_hand`)."]
        for pg in reg.by_hand:
            lines += ["", f"- **{pg.id}** [{pg.label}] · {pg.about or pg.url}"]
            if pg.why:
                lines.append(f"  - *Why:* {pg.why}")
            lines.append(f"  - {pg.url}")
    return "\n".join(lines) + "\n"


def archive_md(reg: Registry, archive: dict, pages: dict) -> str:
    """archive/README.md: the tracker of what the pool and the Wayback Machine hold of each watched page."""
    rows = (archive or {}).get("pages") or {}
    lines = ["# Page archive and tracker", "", GENERATED, "",
             "Every watched page's text, kept so a change can always be shown line by line: the pool's own "
             "readings in `pages/<id>/YYYY-MM-DD.txt` (one per day the text changed, the newest "
             f"{int((reg.settings.get('keep') or {}).get('page_versions', 30))} kept; older ones stay in git "
             "history) and the Internet Archive's Wayback Machine's newest copy in `pages/<id>/wayback-YYYY-MM-DD.txt`. "
             "When the earlier text is missing, a change is compared with the newest version here, else with the "
             "Wayback Machine's copy, and the digest says which.", "",
             "The Wayback Machine is asked weekly what it holds of each page (its CDX server): how many recent "
             "captures with different content, the newest and the oldest. It is never asked about pages on sites "
             "that refuse automated reading (`by_hand`, `refused_hosts`): reading them through an archive would get "
             "around the refusal. When each source was last read is in [../data/state.json](../data/state.json) "
             "(`page:<id>`, `wayback:<id>`).", "",
             "A copy here is what the page said, not a measurement: it keeps the page's own label.", "",
             "| Page | Label | Pool's versions | Last change | Wayback captures | Newest capture | Oldest capture | "
             "Wayback copy | Copy matches pool's latest |",
             "|---|---|---|---|---|---|---|---|---|"]
    for pg in reg.pages:
        e = rows.get(pg.id) or {}
        wb = e.get("wayback") or {}
        n = e.get("versions", 0)
        ours = f"{n} ({nice(e['first_version'])} to {nice(e['last_version'])})" if n > 1 else \
               (f"1 ({nice(e['first_version'])})" if n == 1 else "none yet")
        status = wb.get("status")
        caps = "not asked yet" if not status else ("none" if status == "none" else str(wb.get("captures", 0)))
        copy = {None: "–", "ok": f"kept ({nice(wb.get('copy_of'))})", "robots": "refused (robots.txt)",
                "blocked": "refused (bot check)", "empty": "no text", "too large": "too large"}.get(
                    wb.get("copy"), str(wb.get("copy")))
        match = {True: "yes", False: "no"}.get(wb.get("matches_latest"), "–")
        lines.append(f"| [{pg.id}]({pg.url}) | [{pg.label}] | {ours} | "
                     f"{nice(e['last_change']) if e.get('last_change') else '–'} | {caps} | "
                     f"{nice(wb['newest']) if wb.get('newest') else '–'} | "
                     f"{nice(wb['oldest']) if wb.get('oldest') else '–'} | {copy} | {match} |")
    if reg.by_hand:
        lines += ["", "Not tracked (their sites ask crawlers not to read them): " +
                  ", ".join(f"[{pg.id}]({pg.url})" for pg in reg.by_hand) + "."]
    return "\n".join(lines) + "\n"


def news_month_md(month: str, items: list[dict]) -> str:
    t = dt.date.fromisoformat(month + "-01")
    lines = [f"# News, {t.strftime('%B')} {t.year}", "", GENERATED, "",
             "Items from the feeds in [../registry/feeds.yaml](../registry/feeds.yaml) that match its keywords, newest "
             "first. A press item is a [lead]: the pool read the feed, not the article. Open it and check it before "
             "citing anything from it."]
    for d in sorted({i.get("date") or "" for i in items}, reverse=True):
        lines += ["", f"## {long_day(d) if d else 'No date'}", ""]
        for i in (x for x in items if (x.get("date") or "") == d):
            tags = ", ".join(i.get("groups") or []) or "its own blog"
            rules = f" · **rules: {', '.join(i['rules'])}**" if i.get("rules") else ""
            lines.append(f"- {link(q(i.get('title'), 160), i.get('url'))} · {q(i.get('site'), 40)} "
                         f"[{i.get('label')}] · {tags}{rules}")
    return "\n".join(lines) + "\n"


def news_index_md(months: list[str]) -> str:
    lines = ["# News", "", GENERATED, "", "One file a month, newest first. Older months stay as they were written.", ""]
    if months:
        lines += [f"- [{dt.date.fromisoformat(m + '-01').strftime('%B %Y')}]({m}.md)" for m in months]
    else:
        lines.append("No news yet.")
    return "\n".join(lines) + "\n"


def vendor_md(reg: Registry, vendor: dict) -> dict[str, str]:
    fw_lines = ["# Firmware Samsung lists for the phone", "", GENERATED, "",
                "[vendor] Samsung's update server, read daily: the newest firmware it offers for each model and region. "
                "The phone itself runs Android 16 (SDK 36) by its own logs; One UI 9 / Android 17 exists for the model "
                "and is not installed (STATE). Compare with Settings › About phone › Software information."]
    for fw in reg.firmware:
        e = (vendor.get("firmware") or {}).get(fw.id) or {}
        fw_lines += ["", f"## {fw.model}", ""]
        if fw.why:
            fw_lines += [f"*Why it matters:* {fw.why}", ""]
        regions = e.get("regions") or {}
        if not regions:
            fw_lines.append("Not read yet.")
        for region, r in sorted(regions.items()):
            fw_lines.append(f"- {region}: **{q(r.get('latest'), 80)}** · Android {q(r.get('android'), 4) or '?'} · "
                            f"listed since {nice(r.get('since'))}")
        hist = e.get("history") or []
        if len(hist) > len(regions):
            fw_lines += ["", "Earlier readings:", ""] + [
                f"- {nice(h.get('date'))} {h.get('region')}: {q(h.get('latest'), 80)} (Android {q(h.get('android'), 4)})"
                for h in hist[len(regions):]]
    st_lines = ["# Steam news for the games", "", GENERATED, "",
                "What Steam lists for each game: the publisher's own announcements are [vendor]; items Steam copies "
                "from press sites are [lead]. Newest first."]
    for st in reg.steam:
        e = (vendor.get("steam") or {}).get(st.id) or {}
        st_lines += ["", f"## {st.name} (Steam app {st.appid})", ""]
        if st.why:
            st_lines += [f"*Why it matters:* {st.why}", ""]
        if not e.get("items"):
            st_lines.append("Nothing read yet.")
        for i in e.get("items") or []:
            st_lines.append(f"- {nice(i.get('date'))} [{i.get('label')}] {link(q(i.get('title'), 160), i.get('url'))}"
                            f" · {q(i.get('feed'), 40)}")
            if i.get("notes"):
                st_lines.append(f"  - {q(i['notes'], 300)}")
    index = ["# Vendor channels", "", GENERATED, "",
             "- [firmware.md](firmware.md): the firmware Samsung's server lists for the phone's model",
             "- [steam.md](steam.md): Steam news for GTA V Legacy and Enhanced"]
    return {"README.md": "\n".join(index) + "\n", "firmware.md": "\n".join(fw_lines) + "\n",
            "steam.md": "\n".join(st_lines) + "\n"}


# ---------------------------------------------------------------------------------------------- links
def links_md(reg: Registry, links: dict, projects: dict) -> str:
    from .collect import link_sources

    data = links.get("links") or {}
    cited_pages = [url for s in link_sources(reg) for url in s["pool"]["urls"]]
    refused = sorted({c.host for c in reg.cited.values() if c.cls == "page" and c.host and reg.refused(c.host)})
    n_refused = sum(1 for c in reg.cited.values() if c.cls == "page" and c.host and reg.refused(c.host))
    checked = [url for url in cited_pages if url in data]
    by = {}
    for url in checked:
        by.setdefault(data[url].get("status"), []).append(url)
    lines = ["# Cited links", "", GENERATED, "",
             f"The research cites {len(reg.cited)} web addresses. Code-forge pages, pull requests, issues and quoted "
             f"files are followed through the projects, and watched pages through pages/; the other "
             f"{len(cited_pages)} pages are opened once a month to see whether they still work "
             f"({len(checked)} checked so far). Downloads, archived copies and addresses pinned to a commit are "
             f"never re-read." + (f" {n_refused} cited page{'s' if n_refused != 1 else ''} on "
                                  f"{', '.join(refused)} {'are' if n_refused != 1 else 'is'} never checked: "
                                  f"{'those sites refuse' if len(refused) != 1 else 'the site refuses'} automated "
                                  f"reading (registry/settings.yaml `refused_hosts`)." if n_refused else "")]

    def section(title: str, urls: list[str], note: str = "", extra=None):
        nonlocal lines
        if not urls:
            return
        lines += ["", f"## {title} ({len(urls)})", ""] + ([note, ""] if note else [])
        for url in sorted(urls):
            c = reg.cited.get(url)
            files = ", ".join((c.files if c else [])[:4])
            more = extra(url) if extra else ""
            lines.append(f"- {u(url) or q(url, 200)}{more} · cited in {files}")

    section("No longer open", by.get("gone", []), "These answer 404 or 410. Find the page's new address, or an "
            "archived copy (web.archive.org), and fix the citation.")
    section("Moved", by.get("moved", []), "These open, but at another address. Cite the new one.",
            lambda url: f" → {u(data[url].get('final_url')) or '?'}")
    section("Refused or blocked", by.get("refused", []) + by.get("blocked", []),
            "These sites refuse automated checks; the page may well still work in a browser.")
    section("Not checked: robots.txt asks crawlers not to", by.get("robots", []))
    section("Errors", by.get("error", []), "The server did not answer properly this time; checked again next month.")

    look = reg.look_alikes
    copies = [url for url, c in reg.cited.items() if c.repo_key and c.repo_key in look]
    section("Cites a copy, not the project", copies,
            "These point at a look-alike copy of a project (projects.yaml `not`). Fine where the text warns about "
            "the copy; anywhere else, cite the real project.",
            lambda url: f" (not {reg.project(look[reg.cited[url].repo_key]).name})")
    old = reg.old_addresses
    olds = [url for url, c in reg.cited.items() if c.repo_key and c.repo_key in old]
    section("Old addresses", olds, "These use a project's old address (projects.yaml `moved_from`); it redirects "
            "for now. Reports 01–11 keep their text as written; use the new address in new work.",
            lambda url: f" (now {u(new_address(url, reg.cited[url].repo_key, reg.project(old[reg.cited[url].repo_key]).web_url))})")
    gone_files = []
    for p in reg.projects:
        for f in ((projects.get(p.id) or {}).get("files") or {}).values():
            if f.get("status") == "gone":
                gone_files.append(f"- {p.name}: `{f.get('path')}` on {q(f.get('ref'), 40)} · quoted in "
                                  f"{', '.join(f.get('cited_in') or [])}")
    if gone_files:
        lines += ["", f"## Quoted code no longer on its branch ({len(gone_files)})", "",
                  "The file was moved, renamed or deleted since the research quoted it.", ""] + gone_files
    ok = len(by.get("ok", []))
    lines += ["", f"{ok} checked pages open normally."]
    return "\n".join(lines) + "\n"


def new_address(url: str, old_key: str, new_web: str) -> str:
    """The same page at a project's new address: the old host/owner/repo swapped for the new one, the rest kept."""
    parts = urlsplit(url)
    segs = [s for s in parts.path.split("/") if s]
    key = old_key.lower().split("/")
    if parts.netloc.lower() != key[0] or [s.lower() for s in segs[:len(key) - 1]] != key[1:]:
        return new_web
    rest = "/".join(segs[len(key) - 1:])
    return new_web.rstrip("/") + ("/" + rest if rest else "") + (("?" + parts.query) if parts.query else "")


# ---------------------------------------------------------------------------------------------- history
def history_append(paths: Paths, old_events: list[dict]) -> list[Path]:
    """Events older than the digest keeps, appended to history/<year>-<month>.md (oldest day first)."""
    written = []
    months = sorted({e["date"][:7] for e in old_events})
    for m in months:
        path = paths.pool / "history" / f"{m}.md"
        evs = [e for e in old_events if e["date"][:7] == m]
        if path.exists():
            text = path.read_text(encoding="utf-8").rstrip("\n")
        else:
            t = dt.date.fromisoformat(m + "-01")
            text = (f"# What changed in {t.strftime('%B')} {t.year}\n\n{GENERATED}\n\nDays that left the digest "
                    f"(DIGEST.md keeps the last weeks), oldest first.")
        for d in sorted({e["date"] for e in evs}):
            if f"\n## {long_day(d)}\n" in text + "\n":
                continue
            body = events_md([e for e in evs if e["date"] == d])
            text += "\n" + "\n".join(body)
        write(path, text + "\n")
        written.append(path)
    return written


# ---------------------------------------------------------------------------------------------- everything
def render(paths: Paths, reg: Registry, now: dt.datetime | None = None, log=print) -> dict:
    from .collect import sources

    now = now or build.utcnow()
    today = now.date().isoformat()
    prev = build.load_data(paths)
    store = build.open_store(paths)
    try:
        recs = build.by_source(store)
    finally:
        if store is not None:
            store.close()
    ev = Events((prev["events"] or {}).get("events") or [], today)
    projects = build.build_projects(reg, recs, (prev["projects"] or {}).get("projects") or {}, ev, now)
    pages = build.build_pages(reg, recs, (prev["pages"] or {}).get("pages") or {}, ev, paths)
    archive = build.build_archive(reg, recs, prev["archive"] or {}, pages, paths)
    vendor = build.build_vendor(reg, recs, prev["vendor"] or {}, ev)
    news = build.build_news(reg, recs, prev["news"] or {}, ev, now)
    links = build.build_links(reg, recs, prev["links"] or {}, ev)
    state = build.build_state(reg, sources(reg), build.load_progress(paths), now)

    keep_days = int((reg.settings.get("keep") or {}).get("digest_days", 45))
    cutoff = (now - dt.timedelta(days=keep_days)).date().isoformat()
    events = ev.all()
    current = [e for e in events if e["date"] >= cutoff]
    aged = [e for e in events if e["date"] < cutoff]
    changed: list[str] = []

    def put(rel: str, text: str):
        if write(paths.pool / rel, text):
            changed.append(rel)

    for path in history_append(paths, aged):
        changed.append(str(path.relative_to(paths.pool)))
    data = paths.data
    for name, obj in (("projects", {"projects": projects}), ("pages", {"pages": pages}), ("vendor", vendor),
                      ("news", news), ("links", links), ("archive", archive), ("events", {"events": current})):
        if build.write_json(data / f"{name}.json", obj):
            changed.append(f"data/{name}.json")
    build.write_json(data / "state.json", {"rendered": now.isoformat(), **state})

    put("DIGEST.md", digest_md(reg, current, state, projects, (paths.pool / "history").is_dir()))
    wanted = {f"{p.id}.md" for p in reg.projects} | {"README.md"}
    for p in reg.projects:
        put(f"projects/{p.id}.md", project_md(reg, p, projects.get(p.id) or {}))
    put("projects/README.md", projects_index_md(reg, projects))
    for old in (paths.pool / "projects").glob("*.md"):
        if old.name not in wanted and GENERATED in old.read_text(encoding="utf-8"):
            old.unlink()
            changed.append(f"projects/{old.name} (removed)")
    put("pages/README.md", pages_md(reg, pages))
    put("archive/README.md", archive_md(reg, archive, pages))
    by_month: dict[str, list[dict]] = {}
    for item in (news.get("items") or {}).values():
        if item.get("date"):
            by_month.setdefault(item["date"][:7], []).append(item)
    for m, items in by_month.items():
        put(f"news/{m}.md", news_month_md(m, items))
    months = sorted({p.stem for p in (paths.pool / "news").glob("20*.md")} | set(by_month), reverse=True)
    put("news/README.md", news_index_md(months))
    for name, text in vendor_md(reg, vendor).items():
        put(f"vendor/{name}", text)
    put("links/README.md", links_md(reg, links, projects))
    log(f"{len(ev.new)} new events; {len(changed)} files changed")
    return {"events": ev.new, "changed": changed}
