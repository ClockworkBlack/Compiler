"""Preparing pending research for the chain, with no AI: staging the source pool and auditing the inbox.

    python3 kit/f7.py chain prep            # stage the pool's events in chain-inbox/pool/, then write the audit
    python3 kit/f7.py chain audit           # the audit only; exit 1 when a staged line fails a check

The pool's own data stays in research/pool/ (written by kit/pool). `prep` turns each event into a staged data
line in chain-inbox/pool/, in the inbox's form, with stable IDs (PD + a number kept in pool.json). The audit
checks every staged line in chain-inbox/ before anything is folded in, and writes chain-inbox/AUDIT.md and
audit.json, with the checks of `chain verify` that need no network (kit/f7kit/verify.py): each staged line a check
reads is marked with what the evidence says of it (it holds, or it is wrong as written). Neither touches chain/,
research/STATE.md or a report.
"""
from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Dict, List, Optional

from .chain import LABELS, Chain, split_cells
from .chainindex import READY, NEEDS_LABEL, NOTHING, Index, folders, likely_links, posix

INBOX = "chain-inbox"
POOL_STAGE = "chain-inbox/pool"
STAGED_ID = re.compile(r"^[A-Z]{1,3}[A-Z]\d+$")           # RD1, MD13, PD4: never the chain's D5.3 form
CHAIN_ID = re.compile(r"\b[DLCSBOM]\d{1,2}\.\d{1,3}\b")
LINK_NAMED = re.compile(r"\blink (\d{1,2})\b")
MD_LINK = re.compile(r"\]\(([^)#\s]+)(?:#[^)]*)?\)")
# Personal details the repository must never hold (CLAUDE.md): a check, not proof they are absent.
PRIVATE = {
    # a named zone, a signed GMT or UTC hour, or an ISO offset after a clock time with seconds (not +00:00, UTC)
    "time zone": re.compile(r"\b(EST|EDT|CST|CDT|MST|MDT|PST|PDT|GMT[+-]\d|UTC ?[+-] ?\d{1,2}(:\d\d)?)\b|offset -?\d{4,5} ?s"
                            r"|(?<!\d)\d\d:\d\d:\d\d(\.\d+)?[+-](?!00:00)\d\d:\d\d\b"),
    "local clock time": re.compile(r"\b\d{1,2} (Dec|Nov|Jan)\w* \d{1,2}:\d[\dx]\b|\(chat, [^)]*\d:\d"),
    # a domain ending in letters, so a driver string such as V@0800.72 is not one
    "e-mail address": re.compile(r"[\w.+-]+@[\w-]+\.[A-Za-z][\w.]*"),
    "home or temp path": re.compile(r"(/home/\w|/root/|/tmp/|/storage/emulated/\d/(?!Download/F7))"),
    # a Samsung serial is upper case (R5CX...), so code words such as runCatching or refreshRate are not one
    "device serial": re.compile(r"\b(R[0-9A-Z]{10}|(?i:serialno)[=:]\s*\w+)\b"),
}


# ── the pool ────────────────────────────────────────────────────────────────

POOL_LABEL = re.compile(r"\[(doc|vendor|report|lead)\]")
URL = re.compile(r"https?://[^\s)>\]]+")


def stage_pool(root: Path, chain: Chain) -> List[str]:
    """Write chain-inbox/pool/ from research/pool/data/events.json. Returns the files written."""
    events = json.loads((root / "research/pool/data/events.json").read_text(encoding="utf-8"))["events"]
    folder = root / POOL_STAGE
    folder.mkdir(parents=True, exist_ok=True)
    ids_file = folder / "pool.json"
    known: Dict[str, Dict] = {}
    if ids_file.is_file():
        known = {e["event"]: e for e in json.loads(ids_file.read_text(encoding="utf-8"))["lines"]}
    cited = "\n".join(p.read_text(encoding="utf-8", errors="replace")
                      for p in (root / "chain").glob("*.md"))
    next_n = max([int(e["id"][2:]) for e in known.values()] + [0]) + 1
    lines = []
    for ev in sorted(events, key=lambda e: (e["date"], e["id"])):
        old = known.get(ev["id"])
        if old:
            n_id = old["id"]
        else:
            n_id, next_n = f"PD{next_n}", next_n + 1
        text = re.sub(r"\*\*", "", ev["title"]).strip()
        label = POOL_LABEL.search(text)
        urls = URL.findall(text)
        in_chain = [u for u in urls if u.rstrip(".") in cited]
        lines.append({"id": n_id, "event": ev["id"], "date": ev["date"], "section": ev.get("section", ""),
                      "data": POOL_LABEL.sub("", text).strip(), "label": f"[{label.group(1)}]" if label else "",
                      "urls": urls, "links": likely_links("research/pool", "", "", text),
                      "chain_cites_url": bool(in_chain)})
    ids_file.write_text(json.dumps({"written_by": "python3 kit/f7.py chain prep", "lines": lines},
                                   indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    out = ["# The source pool's findings, staged for the chain", "",
           "Written by `python3 kit/f7.py chain prep` from `research/pool/data/events.json`; do not edit by hand. "
           "The pool's own pages stay in [research/pool/](../../research/pool/DIGEST.md). Nothing here is in the chain "
           "or STATE.md. IDs are kept in `pool.json` and never reused. \"Chain cites it\" says whether a chain link "
           "already names the address; a staged line still needs reading at its source before it is folded in.", "",
           "| ID | Data | Label | Source | Belongs to | Chain cites it |", "|---|---|---|---|---|---|"]
    for l in lines:
        src = "; ".join(l["urls"][:2]) or "research/pool/DIGEST.md"
        belongs = ", ".join(f"link {n}" for n in l["links"]) or "-"
        cell = l["data"].replace("|", "/")
        out.append(f"| {l['id']} | {cell} ({l['date']}) | {l['label'] or '-'} | {src} | {belongs} | "
                   f"{'yes' if l['chain_cites_url'] else 'no'} |")
    (folder / "README.md").write_text("\n".join(out) + "\n", encoding="utf-8")
    return [posix(ids_file.relative_to(root)), posix((folder / "README.md").relative_to(root))]


# ── the audit ───────────────────────────────────────────────────────────────

def staged_rows(path: Path):
    """(line number, {column: cell}) for every table row whose first cell is a staged ID."""
    header: Optional[List[str]] = None
    for n, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if not line.startswith("|"):
            header = None
            continue
        cells = split_cells(line)
        if header is None:
            header = [c.lower() for c in cells]
            continue
        if cells and set("".join(cells)) <= set("-: "):
            continue
        if cells and STAGED_ID.match(cells[0]):
            yield n, dict(zip(header, cells))


def audit(root: Path, chain: Chain, checks: bool = False) -> Dict:
    """Every staged line's form; with checks, also the evidence checks of `chain verify` (no network)."""
    seen: Dict[str, str] = {}
    lines = []
    for path in sorted((root / INBOX).rglob("*.md"), key=lambda p: p.parts):
        if path.name in ("CHAIN-INDEX.md", "AUDIT.md") or path == root / INBOX / "README.md":
            continue
        rel = posix(path.relative_to(root))
        for n, row in staged_rows(path):
            sid = row.get("id", "")
            where = f"{rel}:{n}"
            problems, notes = [], []
            if sid in seen:
                problems.append(f"ID also at {seen[sid]}")
            seen.setdefault(sid, where)
            whole = " | ".join(row.values())
            kind = re.sub(r"\d+$", "", sid)[-1]
            if kind == "D":
                lab = row.get("label", "") or whole
                if not any(l in lab for l in LABELS) and lab.strip() not in ("-", "–", "—"):
                    problems.append("no label")
                src = row.get("source", "")
                if not src.strip() or src.strip() == "-":
                    notes.append("no source cell")
            for target in MD_LINK.findall(whole):
                if target.startswith("http"):
                    continue
                if not (path.parent / target).resolve().exists():
                    problems.append(f"link does not open: {target}")
            for name, pattern in PRIVATE.items():
                if pattern.search(whole):
                    # a local clock time is allowed alone; beside a public CI time it narrows the time zone
                    (notes if name == "local clock time" else problems).append(f"possible {name}")
            named = sorted(set(CHAIN_ID.findall(whole)))
            gone = [i for i in named if i not in chain.rows]
            if gone:
                problems.append("names chain lines that do not exist: " + ", ".join(gone))
            moved = [i for i in named if i in chain.rows and not chain.rows[i].stands]
            if moved:
                notes.append("names lines that no longer stand: " + ", ".join(moved))
            belongs = row.get("belongs to", "")
            if kind == "D" and "pool" not in rel and not LINK_NAMED.search(belongs + " " + whole):
                notes.append("no link named")
            if named and kind == "D":
                notes.append("touches " + ", ".join(named) + ": compare before folding in")
            lines.append({"id": sid, "where": where, "ok": not problems, "problems": problems, "notes": notes})
    ix = Index(chain)
    queue = {}
    for folder, deep in folders(root):
        q = ix.queue(folder, deep)
        queue[posix(folder.relative_to(root))] = {k: sum(1 for x in q if x["status"] == k)
                                                  for k in (READY, NEEDS_LABEL, NOTHING)}
    result: Dict = {"staged": lines, "queue": queue}
    if checks and (root / "kit" / "f7kit" / "verify.py").is_file():      # the repository's own evidence
        from . import verify
        found = verify.run(root)
        read: Dict[str, List[Dict]] = {}
        for r in found:
            for sid, says in [(g, "holds") for g in r["guards"]] + [(a, "wrong") for a in r["against"]]:
                if STAGED_ID.match(sid):
                    # a failing check proves nothing either way about the lines it reads
                    read.setdefault(sid, []).append({"check": r["id"], "status": r["status"],
                                                     "says": says if r["status"] == "pass" else "unproven"})
        for line in lines:
            if line["id"] in read:
                line["checks"] = read[line["id"]]
        result["checks"] = found
    return result


def render_audit(result: Dict) -> str:
    staged = result["staged"]
    bad = [l for l in staged if not l["ok"]]
    touch = [l for l in staged if any(n.startswith("touches") for n in l["notes"])]
    clock = [l for l in staged if "possible local clock time" in l["notes"]]
    out = ["# Audit of the pending research", "",
           "Written by `python3 kit/f7.py chain prep` (or `chain audit`); do not edit by hand. It runs with no AI: "
           "fixed checks on every staged line in `chain-inbox/` before any is folded into `chain/`. A line that "
           "passes is well formed, not proven true: folding in still means reading it at its source.", "",
           f"- Staged lines: {len(staged)}; pass: {len(staged) - len(bad)}; fail: {len(bad)}.",
           f"- Lines that touch an existing chain line (compare them first): {len(touch)}.",
           "- Checks: a unique ID in the inbox's form; a label on every data line; every relative link opens; "
           "every chain ID named exists; no time zone, local clock time, e-mail address, home path or serial.", ""]
    if bad:
        out += ["## Fails", "", "| ID | Where | Problems |", "|---|---|---|"]
        out += [f"| {l['id']} | `{l['where']}` | {'; '.join(l['problems']).replace('|', '/')} |" for l in bad]
        out.append("")
    if touch:
        out += ["## Touches the chain", "", "| ID | Where | Notes |", "|---|---|---|"]
        out += [f"| {l['id']} | `{l['where']}` | {'; '.join(l['notes']).replace('|', '/')} |" for l in touch]
        out.append("")
    if result.get("checks"):
        from .verify import render_markdown
        by = {k: [l["id"] for l in staged if any(c["says"] == k for c in l.get("checks", []))]
              for k in ("holds", "wrong", "unproven")}
        out.append(render_markdown(result["checks"]).rstrip("\n"))
        out += ["", "Staged lines, by what the evidence says of them:",
                f"- wrong as written (fold in the correction, not the line): {', '.join(by['wrong']) or 'none'};",
                f"- held: {', '.join(by['holds']) or 'none'};",
                f"- unproven while their check fails or cannot run: {', '.join(by['unproven']) or 'none'}.", ""]
    if clock:
        out += ["## Local clock times (allowed alone; never beside a public CI time)", "",
                ", ".join(f"{l['id']} (`{l['where']}`)" for l in clock), ""]
    out += ["## The queue (sections no chain line cites yet)", "", "| Folder | Ready | Needs a label | Nothing |",
            "|---|---|---|---|"]
    q = result["queue"]
    out += [f"| {k} | {v[READY]} | {v[NEEDS_LABEL]} | {v[NOTHING]} |" for k, v in q.items()]
    out.append(f"| all | {sum(v[READY] for v in q.values())} | {sum(v[NEEDS_LABEL] for v in q.values())} | "
               f"{sum(v[NOTHING] for v in q.values())} |")
    return "\n".join(out) + "\n"


def write_audit(root: Path, chain: Chain) -> Dict:
    result = audit(root, chain, checks=True)
    (root / INBOX / "AUDIT.md").write_text(render_audit(result), encoding="utf-8")
    (root / INBOX / "audit.json").write_text(json.dumps(result, indent=1, ensure_ascii=False) + "\n",
                                             encoding="utf-8")
    return result
