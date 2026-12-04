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
from collections import Counter, defaultdict
from pathlib import Path
from typing import Dict, List

from . import prep
from .chain import LINK_BUDGET, Chain, id_key, next_page_name

ROW_OVERHEAD = 120          # bytes a staged line takes in a link beside its own text (ID, label, source, pipes)
NEAR = 0.05                 # a page with less than this share of its budget free is "full"
PLAN_NAME = "PLAN.md"


def plan(root: Path, chain: Chain) -> Dict:
    audit = prep.audit(root, chain)
    staged = [l for l in audit["staged"] if l["kind"] != "ref"]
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
    contested = []
    for i, ids in sorted(touches.items(), key=lambda kv: (-len(kv[1]), id_key(kv[0]))):
        r = chain.rows.get(i)
        contested.append({"id": i, "state": r.state if r else "missing", "text": r.text[:160] if r else "",
                          "staged": sorted(set(ids)), "count": len(set(ids))})
    return {"room": room, "links": links, "no_link": [l["id"] for l in by_link.get(0, [])],
            "contested": contested, "staged": len(staged), "folders": dict(Counter(l["folder"] for l in staged)),
            "fails": sum(1 for l in staged if not l["ok"])}


def render_plan(p: Dict, chain: Chain, only: int = 0) -> str:
    out = ["# The fold-in plan", "",
           "Written by `python3 kit/f7.py chain plan --write`; do not edit by hand. Nothing here is in the chain: "
           "it says, per link, what waits in `chain-inbox/`, the room the link's pages have left, and the chain "
           "lines the staged evidence touches. Fold in by the protocol in [README.md](README.md).", "",
           f"**{p['staged']:,} staged lines** wait, {p['fails']} of them failing the audit; "
           f"{len(p['no_link'])} name no link. The phone's own runs (`2026-12-04-fold7-runs`, "
           f"`2026-12-04-gemini-research*`'s [F7] lines) go first: the phone's logs win.", ""]
    out += ["## Room on each page", "", "| Page | Bytes | Budget | Free | |", "|---|---|---|---|---|"]
    for r in p["room"]:
        flag = "**full**" if r["free"] < NEAR * r["budget"] else ""
        out.append(f"| `{r['file']}` | {r['bytes']:,} | {r['budget']:,} | {r['free']:,} | {flag} |")
    out += ["", "A full page continues on the next numbered page (`05-heat.2.md`), which `python3 kit/f7.py chain "
            "page N --write` opens: see the spine's \"Growing The Chain\". A first page's `## Pages` table is "
            "not counted. The spine and `research/STATE.md` have budgets too (`f7 chain check`).", ""]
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
    top = [c for c in p["contested"] if c["count"] >= 2][:40]
    out += ["## Chain lines the staged evidence touches most", "",
            "A line named by several staged lines is where the chain most likely moves. Compare each before "
            "folding in; the newest evidence wins and the phone's own logs win over everything.", "",
            "| Chain line | State | Staged lines | Says |", "|---|---|---|---|"]
    for c in top:
        ids = ", ".join(c["staged"][:6]) + (f" … ({c['count']})" if c["count"] > 6 else "")
        out.append(f"| {c['id']} | {c['state']} | {ids} | {c['text'].replace('|', '/')} |")
    if only:
        l = next(x for x in p["links"] if x["link"] == only)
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
