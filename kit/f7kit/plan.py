"""The fold-in plan: for each link of the chain, what waits for it in chain-inbox/, the room its pages have left,
and the chain lines the staged evidence contests. Read-only over the chain; `chain plan --write` writes
chain-inbox/PLAN.md, which the Chain prep workflow refreshes after every staging run.

    python3 kit/f7.py chain plan            # every link
    python3 kit/f7.py chain plan 5          # one link, with its staged lines
    python3 kit/f7.py chain plan --write    # chain-inbox/PLAN.md

Nothing here changes the chain: the plan says where each staged line would go and what it would move, so a
folding session (or the owner) can decide in order. The estimate of bytes a line takes in a link is its staged text
plus a row's fixed cells (about 120 bytes); a page that would overflow gets a continuation page (chain.next_page_name).
"""
from __future__ import annotations

import math
import re
from collections import Counter, defaultdict
from pathlib import Path
from typing import Dict, List

from . import prep
from .chain import LINK_BUDGET, Chain, id_key, next_page_name
from .manifest import ManifestError

ROW_OVERHEAD = 120          # bytes a staged line takes in a link beside its own text (ID, label, source, pipes)
NEAR = 0.05                 # a page with less than this share of its budget free is "full"
PLAN_NAME = "PLAN.md"

# A staged line's "Belongs to" cell says in words what it does to each chain line it names. These words mean the
# chain line would change (or must be compared and kept); "adds to", "refines", "confirms" and the like do not.
_TOKEN = re.compile(r"(?P<id>\b[DLCSBOM]\d+\.\d+\b)|(?P<word>[A-Za-z]+)|(?P<stop>;)")
_CONTESTS = re.compile(r"^(contradict\w*|correct\w*|replac\w*|overturn\w*|overrul\w*|supersed\w*|answer\w*|updat\w*|"
                       r"against)$", re.I)
_ADDS = re.compile(r"^(adds?|refin\w*|confirm\w*|agree\w*|support\w*|with|beside|held|match\w*|context|strengthen\w*|"
                   r"explain\w*|qualif\w*|extend\w*|fits|holds|back\w*|restat\w*|narrow\w*|widen\w*|dates|bears|"
                   r"already|compare|as|for|behind|mechanism|reason|method|basis|figure\w*|relevant|candidate|step|"
                   r"keeps?|same|like|see|under|from|per|by|also)$", re.I)
_TWIN = re.compile(r"staged again as ([A-Z]{1,3}[DLCO]\d+)")
_STAGED = re.compile(r"\b([A-Z]{1,3}[DLCO])(\d+)(?:\s*[–-]\s*(?:\1)?(\d+))?\b")


def named_staged(cell: str) -> List[str]:
    """The staged IDs a cell names, a range written out: "HD10–HD13, RL9" names five lines."""
    out: List[str] = []
    for m in _STAGED.finditer(cell):
        first, last = int(m.group(2)), int(m.group(3) or m.group(2))
        for n in range(first, last + 1) if 0 <= last - first <= 60 else (first,):
            if f"{m.group(1)}{n}" not in out:
                out.append(f"{m.group(1)}{n}")
    return out


def inherit_links(lines: List[Dict]) -> List[str]:
    """A staged logic or conclusion line that names no link takes the link most of the staged lines it follows
    from belong to (its From cell; the first-named line wins a tie). The chain puts a logic line where its data is.
    Changes the lines in place and returns the IDs it gave a link."""
    by_id = {l["id"]: l for l in reversed(lines)}
    given: List[str] = []
    for _ in range(4):                       # a conclusion follows a logic line that follows data
        moved = False
        for l in lines:
            if l["links"] or l["kind"] not in ("L", "C"):
                continue
            votes: Counter = Counter()
            order: List[int] = []
            for i in named_staged(l["from"]):
                for n in (by_id[i]["links"] if i in by_id else []):
                    votes[n] += 1
                    if n not in order:
                        order.append(n)
            if votes:
                best = max(votes.values())
                l["links"] = [next(n for n in order if votes[n] == best)]
                given.append(l["id"])
                moved = True
        if not moved:
            break
    return given
_ANSWERED = re.compile(r"^(?:'s)?\W{0,3}(?:is |was |now )?(?:partly |part )?answered", re.I)


def contested_ids(belongs_to: str) -> List[str]:
    """The chain lines a "Belongs to" cell says its staged line contradicts, corrects, replaces, updates or answers.
    The word before an ID counts until a word of the other kind or a semicolon: "contradicts C5.13 and L5.26;
    refines L5.25" contests the first two. "O9.2 is answered" counts as well."""
    out: List[str] = []
    state = ""
    for m in _TOKEN.finditer(belongs_to):
        if m.group("stop"):
            state = ""
        elif m.group("word"):
            word = m.group("word")
            state = "contests" if _CONTESTS.match(word) else "adds" if _ADDS.match(word) else state
        elif (state == "contests" or _ANSWERED.match(belongs_to[m.end():])) and m.group("id") not in out:
            out.append(m.group("id"))
    return out


_SLICE_LINK = re.compile(r"-link(\d+)(?:-\d+)?\.md$")


def place_open_items(lines: List[Dict], root: Path, valid) -> List[str]:
    """A staged open item that names no link is counted under the link most of the staged lines its row names
    belong to (the first-named line wins a tie), or else under the link its slice was cut for (the `-linkN` of
    the slice file's name). Changes the lines in place and returns the IDs it gave a link."""
    by_id = {l["id"]: l for l in reversed(lines)}
    files: Dict[str, List[str]] = {}
    given: List[str] = []
    for l in lines:
        if l["links"] or l["kind"] != "O":
            continue
        name, _, n = l.get("where", "").rpartition(":")
        if name not in files:
            try:
                files[name] = (root / name).read_text(encoding="utf-8").split("\n")
            except OSError:
                files[name] = []
        row = files[name][int(n) - 1] if n.isdigit() and 0 < int(n) <= len(files[name]) else ""
        votes: Counter = Counter()
        order: List[int] = []
        for i in named_staged(row):
            for k in (by_id[i]["links"] if i in by_id and i != l["id"] else []):
                votes[k] += 1
                if k not in order:
                    order.append(k)
        m = _SLICE_LINK.search(name)
        if votes:
            best = max(votes.values())
            l["links"] = [next(k for k in order if votes[k] == best)]
        elif m and int(m.group(1)) in valid:
            l["links"] = [int(m.group(1))]
        if l["links"]:
            given.append(l["id"])
    return given


def plan(root: Path, chain: Chain) -> Dict:
    audit = prep.audit(root, chain)
    every = [dict(l) for l in audit["staged"] if l["kind"] != "ref"]
    known = {l["id"] for l in every}
    # a claim the checkers rejected (an X line) stays in the inbox so nobody stages it again: it does not wait
    rejected = [l["id"] for l in every if l["kind"] == "X"]
    # a fact staged under two IDs waits once: the line that says "staged again as X" stands back for X
    twins = [l["id"] for l in every if any(x in known for x in _TWIN.findall(l["belongs_to"]))]
    inherited = inherit_links(every)         # before the twins stand back: a logic line may follow from one
    placed = place_open_items(every, root, set(chain.links))
    staged = [l for l in every if l["id"] not in twins and l["kind"] != "X"]
    room = chain.room()
    by_link: Dict[int, List[Dict]] = defaultdict(list)
    for l in staged:
        for n in l["links"] or [0]:
            by_link[n].append(l)
    touches: Dict[str, List[str]] = defaultdict(list)
    for l in staged:
        for i in l["touches"]:
            touches[i].append(l["id"])
    links = []
    for n in sorted(chain.links):
        pages = [r for r in room if r["link"] == n]
        free = sum(r["free"] for r in pages)
        waiting = by_link.get(n, [])
        kinds = Counter(l["kind"] for l in waiting)
        folders = Counter(l["folder"] for l in waiting)
        est = sum(len(l["text"].encode("utf-8")) + ROW_OVERHEAD for l in waiting)
        over = max(0, est - max(0, pages[-1]["free"] if pages else 0))
        contested = sorted({i for l in waiting for i in l["touches"] if i.startswith(("D", "L", "C", "S", "B", "O")) and
                            int(i[1:].split(".")[0]) == n}, key=id_key)
        links.append({"link": n, "title": chain.links[n].title, "pages": pages, "free": free,
                      "full": bool(pages) and pages[-1]["free"] < NEAR * pages[-1]["budget"],
                      "next_page": next_page_name(pages[-1]["file"]) if pages else "",
                      "waiting": len(waiting), "kinds": dict(kinds), "folders": dict(folders),
                      "estimated_bytes": est, "pages_needed": math.ceil(over / LINK_BUDGET) if over else 0,
                      "contested": contested, "lines": [l["id"] for l in waiting]})
    said: Dict[str, List[str]] = defaultdict(list)
    for l in staged:
        for i in contested_ids(l["belongs_to"]):
            if i in chain.rows:
                said[i].append(l["id"])
    moves = [{"id": i, "state": chain.rows[i].state, "text": chain.rows[i].text[:160], "staged": sorted(set(ids))}
             for i, ids in sorted(said.items(), key=lambda kv: id_key(kv[0]))]
    contested = []
    for i, ids in sorted(touches.items(), key=lambda kv: (-len(kv[1]), id_key(kv[0]))):
        r = chain.rows.get(i)
        contested.append({"id": i, "state": r.state if r else "missing", "text": r.text[:160] if r else "",
                          "staged": sorted(set(ids)), "count": len(set(ids))})
    return {"room": room, "outside_room": chain.outside_room(), "links": links, "no_link": [l["id"] for l in by_link.get(0, [])],
            "contested": contested, "moves": moves, "staged": len(staged), "twins": twins, "placed": placed,
            "rejected": rejected, "inherited": inherited,
            "folders": dict(Counter(l["folder"] for l in staged)),
            "fails": sum(1 for l in staged if not l["ok"])}


def render_plan(p: Dict, chain: Chain, only: int = 0) -> str:
    out = ["# The fold-in plan", "",
           "Written by `python3 kit/f7.py chain plan --write`; do not edit by hand. Nothing here is in the chain: "
           "it says, per link, what waits in `chain-inbox/`, the room the link's pages have left, and the chain "
           "lines the staged evidence touches. Fold in by the protocol in [README.md](README.md).", "",
           f"**{p['staged']:,} staged lines** wait, {p['fails']} of them failing the audit; "
           f"{len(p['no_link'])} name no link. Not counted here: {len(p['twins'])} that are a second staging of a "
           f"fact (their Belongs to cell says \"staged again as\") and {len(p['rejected'])} claims the checkers "
           f"rejected (X lines: kept so the same claim is not staged again, never folded in). "
           f"{len(p['inherited'])} logic and conclusion lines that name no link are counted under the link most of "
           f"the staged lines they follow from belong to, and {len(p['placed'])} open items that name none under "
           f"the link of the staged lines they name, or else of the slice they stand in. The phone's own runs (`2026-12-04-fold7-runs`, "
           f"`2026-12-04-gemini-research*`'s [F7] lines) go first: the phone's logs win.", ""]
    out += ["## Room on each page", "", "| Page | Bytes | Budget | Free | |", "|---|---|---|---|---|"]
    for r in p["room"]:
        flag = "**full**" if r["free"] < NEAR * r["budget"] else ""
        out.append(f"| `{r['file']}` | {r['bytes']:,} | {r['budget']:,} | {r['free']:,} | {flag} |")
    for r in p.get("outside_room", []):
        flag = "**full**" if r["free"] < NEAR * r["budget"] else ""
        out.append(f"| `{r['file']}` | {r['bytes']:,} | {r['budget']:,} | {r['free']:,} | {flag} |")
    out += ["", "A full page continues on the next numbered page (`05-heat.2.md`), which `python3 kit/f7.py chain "
            "page N --write` opens: see the spine's \"Growing The Chain\". A first page's `## Pages` table is "
            "not counted. The spine's budget grows with the links (6 KB plus 432 bytes a link; a row may take 640). "
            "`research/STATE.md` (loaded into every session, 32 KB) keeps a summary of each of its topic pages "
            "(`research/STATE.<topic>.md`, 56 KB each), where the detail goes; a full topic page splits into a new "
            "topic (`f7 chain check`).", ""]
    out += ["## What waits for each link", "",
            "| Link | Waiting | Data · logic · open | From | Room left | Pages to add | Own lines contested |",
            "|---|---|---|---|---|---|---|"]
    for l in p["links"]:
        k = l["kinds"]
        kinds = f"{k.get('D', 0)} · {k.get('L', 0)} · {k.get('O', 0)}"
        frm = ", ".join(f"{f} ({n})" for f, n in sorted(l["folders"].items(), key=lambda kv: -kv[1])[:3])
        room = f"{l['free']:,} B" + (" (full)" if l["full"] else "")
        cont = ", ".join(l["contested"][:8]) + (" …" if len(l["contested"]) > 8 else "")
        out.append(f"| {l['link']} | {l['waiting']} | {kinds} | {frm or '-'} | {room} | "
                   f"{l['pages_needed'] or '-'} | {cont or '-'} |")
    out += ["", "*Waiting* counts a line once per link it names, so a line bound for two links counts twice. "
            "*Pages to add*: continuation pages the waiting lines would need at about "
            f"{ROW_OVERHEAD} bytes a row beside the text.", ""]
    out += ["## Chain lines a staged line says it contradicts, corrects, updates or answers", "",
            f"{len(p['moves'])} chain lines, in link order. These are where the chain moves or must be defended: "
            "compare each with the staged lines before folding in; the newest evidence wins and the phone's own "
            "logs win over everything (a staged line can be the older one, and says so). Read from the words of "
            "each staged line's Belongs to cell, so a contradiction worded another way is not here: "
            "[2026-12-04-queue/README.md](2026-12-04-queue/README.md), \"What changes\", lists those found by "
            "reading.", "",
            "| Chain line | State | Staged lines | Says |", "|---|---|---|---|"]
    for c in p["moves"]:
        out.append(f"| {c['id']} | {c['state']} | {', '.join(c['staged'])} | {c['text'].replace('|', '/')} |")
    out.append("")
    top = [c for c in p["contested"] if c["count"] >= 2][:40]
    out += ["## Chain lines the staged evidence touches most", "",
            "A line named by several staged lines is where the chain most likely moves. Compare each before "
            "folding in; the newest evidence wins and the phone's own logs win over everything.", "",
            "| Chain line | State | Staged lines | Says |", "|---|---|---|---|"]
    for c in top:
        ids = ", ".join(c["staged"][:6]) + (f" … ({c['count']})" if c["count"] > 6 else "")
        out.append(f"| {c['id']} | {c['state']} | {ids} | {c['text'].replace('|', '/')} |")
    if only:
        l = next((x for x in p["links"] if x["link"] == only), None)
        if l is None:                 # the CLI prints it as an error and exits 2, as for chain link
            raise ManifestError(f"no link {only} (chain list shows them)")
        out += ["", f"## Link {only}: the staged lines", "", ", ".join(l["lines"]) or "none"]
    out.append("")
    return "\n".join(out)


def write_plan(root: Path, chain: Chain) -> str:
    text = render_plan(plan(root, chain), chain)
    path = root / prep.INBOX / PLAN_NAME
    old = path.read_text(encoding="utf-8") if path.is_file() else None
    if old != text:
        path.write_text(text, encoding="utf-8", newline="\n")
    return f"{prep.INBOX}/{PLAN_NAME}"
