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
from .chainindex import STATUSES, Index, folders, likely_links, posix

INBOX = "chain-inbox"
JUDGE = "judge"                    # chain-inbox/judge/: the judge's logs and report (kit/f7kit/judge.py)
POOL_STAGE = "chain-inbox/pool"
STAGED_ID = re.compile(r"^[A-Z]{1,3}[A-Z]\d+$")           # RD1, MD13, PD4: never the chain's D5.3 form
CHAIN_ID = re.compile(r"\b[DLCSBOM]\d{1,2}\.\d{1,3}\b")
LINK_NAMED = re.compile(r"\blink (\d{1,2})\b")
MD_LINK = re.compile(r"\]\(([^)#\s]+)(?:#[^)]*)?\)")
# Personal details the repository must never hold (CLAUDE.md): a check, not proof they are absent.
PRIVATE = {
    # a clock time with its zone, or an offset; a bare "PST" can be a parameter name (Samsung's SSRM "PST … (W:15)")
    # ... or a zone by its tz database name (America/Chicago), which is not the region pair "Asia/Pacific"
    "time zone": re.compile(r"\b\d{1,2}(:\d\d)? ?([ap]\.?m\.? ?)?(EST|EDT|CST|CDT|MST|MDT|PST|PDT)\b|"
                            r"\b(GMT[+-]\d|UTC ?[+-] ?\d{1,2}(:\d\d)?)\b|offset -?\d{4,5} ?s|"
                            r"\b(America|Europe|Asia|Australia|Pacific|Africa|Atlantic|Indian)/"
                            r"(?!(?:Pacific|Europe|Africa|America|Asia)\b)[A-Z][A-Za-z_]+\b"
                            # an ISO offset after a clock time with seconds (not +00:00, UTC), not a range of two
                            # such times ("02:39:28-02:43:47")
                            r"|(?<!\d)\d\d:\d\d:\d\d(\.\d+)?[+-](?!00:00)\d\d:\d\d\b(?!:\d)"),
    "local clock time": re.compile(r"\b\d{1,2} (Dec|Nov|Jan)\w* \d{1,2}:\d[\dx]\b|\(chat, [^)]*\d:\d"),
    # not a HIDL interface name such as vendor.samsung.hardware.thermal@1.0 or health@2.1-service, nor a
    # driver string such as V@0800.72: the domain ends in letters
    "e-mail address": re.compile(r"[\w.+-]+@(?!\d+\.\d)[\w-]+\.[A-Za-z][\w.]*"),
    # a session's scratch path or a home directory; /data/local/tmp and a program's own /tmp file are facts
    # (a path starts after a space, a quote or a bracket: docs.example.com/nav/home/x.html is a web address)
    "home or temp path": re.compile(r"(?<![\w./-])(/home/\w|/root/|/tmp/claude|"
                                    r"/storage/emulated/\d/(?!Download/F7))"),
    # a Samsung serial: R + 10 capitals and digits, at least two digits (not a word such as Reproducible)
    "device serial": re.compile(r"\bR(?=[A-Z0-9]*\d[A-Z0-9]*\d)[A-Z0-9]{10}\b|\bserialno[=:]\s*\w+"),
}


# Whole files of the inbox are scanned too, not only their staged rows: a verification note or a script beside
# a slice is as public as the slice. The files this module writes quote staged rows, which are checked as rows.
SCANNED_TYPES = (".md", ".tsv", ".csv", ".txt", ".sh", ".py", ".json", ".jsonl")
NOT_SCANNED = ("AUDIT.md", "audit.json")


def scan_files(root: Path) -> List[Dict]:
    """Every line of an inbox file that holds a possible personal detail: {where, what, text}. A local clock
    time alone is allowed (as in a staged row), so it is not looked for here."""
    found = []
    for path in sorted((root / INBOX).rglob("*"), key=lambda p: p.parts):
        if not path.is_file() or path.suffix not in SCANNED_TYPES or path.name in NOT_SCANNED:
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except (UnicodeDecodeError, OSError):
            continue
        rel = posix(path.relative_to(root))
        for n, line in enumerate(text.splitlines(), 1):
            for name, pattern in PRIVATE.items():
                m = pattern.search(line) if name != "local clock time" else None
                if m:
                    found.append({"where": f"{rel}:{n}", "what": f"possible {name}",
                                  "text": line[max(0, m.start() - 40):m.end() + 40].strip()})
    return found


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

FIRMNESS = ("[lead]", "[inferred]", "[report]", "[vendor]", "[other]", "[8E]", "[F7-other]", "[doc]", "[F7]")


def weakest(labels: List[str]) -> str:
    """The label a line as a whole can claim: the least firm of those on it."""
    return min(labels, key=lambda l: FIRMNESS.index(l) if l in FIRMNESS else 0)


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
        if cells and STAGED_ID.match(cells[0].split(",")[0].strip()):
            row = dict(zip(header, cells))
            row["id"] = cells[0]
            # a table whose first column is not "ID" names lines defined elsewhere (a "Line | Change | From" table)
            row["defines"] = header[0] == "id"
            yield n, row


def defining_rows(path: Path):
    """staged_rows without the rows that only name a line defined elsewhere: the staged lines themselves."""
    return ((n, row) for n, row in staged_rows(path) if row["defines"])


def audit(root: Path, chain: Chain, checks: bool = False) -> Dict:
    """Every staged line's form; with checks, also the evidence checks of `chain verify` (no network)."""
    seen: Dict[str, str] = {}
    lines = []
    references = []            # rows of a "Line | Change | From" table: they name staged lines, they define none
    for path in sorted((root / INBOX).rglob("*.md"), key=lambda p: p.parts):
        if path.name in ("CHAIN-INDEX.md", "AUDIT.md") or path == root / INBOX / "README.md" \
                or path.relative_to(root / INBOX).parts[0] in (JUDGE, "rejected-data"):
            continue
        rel = posix(path.relative_to(root))
        folder = rel.split("/")[1] if rel.count("/") > 1 else ""
        for n, row in staged_rows(path):
            sid = row.get("id", "")
            where = f"{rel}:{n}"
            problems, notes = [], []
            whole = " | ".join(v for k, v in row.items() if k != "defines")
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
            if not row.get("defines", True):
                ids = [x.strip() for x in re.split(r"[,;]", sid) if STAGED_ID.match(x.strip())]
                references.append({"names": ids, "where": where, "problems": problems, "notes": notes})
                continue
            if sid in seen:
                problems.append(f"ID also at {seen[sid]}")
            seen.setdefault(sid, where)
            kind = re.sub(r"\d+$", "", sid)[-1]
            labels = []
            if kind == "D":
                lab = row.get("label", "") or whole
                labels = [l for l in LABELS if l in lab]
                if not labels and lab.strip() not in ("-", "–", "—"):
                    problems.append("no label")
                src = row.get("source", "")
                if not src.strip() or src.strip() == "-":
                    notes.append("no source cell")
            belongs = row.get("belongs to", "")
            # the links a line names, or those of the chain lines it touches ("D5.3" belongs to link 5)
            links = sorted({int(x) for x in re.findall(r"\blinks? (\d{1,2})\b", belongs + " " + whole)
                            if 1 <= int(x) <= 99} | {int(i[1:].split(".")[0]) for i in named})
            if kind == "D" and "pool" not in rel and not LINK_NAMED.search(belongs + " " + whole):
                notes.append("no link named")
            if named and kind == "D":
                notes.append("touches " + ", ".join(named) + ": compare before folding in")
            text_col = next((k for k in ("data", "what follows", "the missing data", "conclusion", "finding", "claim",
                                         "fact", "line") if k in row and k != "id"), None)
            lines.append({"id": sid, "kind": kind, "folder": folder, "where": where, "ok": not problems,
                          "problems": problems, "notes": notes, "text": row.get(text_col, "") if text_col else "",
                          "labels": labels, "label": weakest(labels) if labels else "", "source": row.get("source", ""),
                          "belongs_to": belongs, "links": links, "touches": named,
                          "from": row.get("from", row.get("needs", ""))})
    # a reference must name lines that are defined somewhere in the inbox
    from .fold import folded_map     # fold reads this module: import it only when it is needed
    folded = folded_map(root)
    for ref in references:
        missing = [i for i in ref["names"] if i not in seen and i not in folded]
        if missing:
            ref["problems"].append("names staged lines that are not defined: " + ", ".join(missing))
        lines.append({"id": ", ".join(ref["names"]), "kind": "ref", "folder": ref["where"].split("/")[1],
                      "where": ref["where"], "ok": not ref["problems"], "problems": ref["problems"],
                      "notes": ref["notes"] + ["a reference to lines defined elsewhere, not a definition"],
                      "text": "", "labels": [], "label": "", "source": "", "belongs_to": "", "links": [],
                      "touches": [], "from": ""})
    ix = Index(chain)
    queue = {}
    for folder, deep in folders(root):
        q = ix.queue(folder, deep)
        queue[posix(folder.relative_to(root))] = {k: sum(1 for x in q if x["status"] == k) for k in STATUSES}
    judged = {}
    latest = root / INBOX / JUDGE / "latest.json"
    if latest.is_file():
        try:
            judged = json.loads(latest.read_text(encoding="utf-8")).get("lines", {})
        except ValueError:
            judged = {}
    for l in lines:
        j = judged.get(l["id"])
        if j and j.get("where", "").split(":")[0] == l["where"].split(":")[0]:
            l["judge"] = {v: x["v"] for v, x in j.get("verdicts", {}).items()}
            l["judge_reasons"] = {v: x["r"] for v, x in j.get("verdicts", {}).items() if x["v"] != "pass"}
            l["judge_run"] = j.get("run", "")
    result: Dict = {"staged": lines, "queue": queue, "files": scan_files(root)}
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
           "every chain ID named exists; no time zone, local clock time, e-mail address, home path or serial.",
           f"- Whole files of the inbox (notes, tables, scripts beside the slices), scanned for the same personal "
           f"details: {len(result.get('files', []))} line(s) to fix.", ""]
    if result.get("files"):
        out += ["## Personal details outside the staged rows", "", "| Where | What | Text |", "|---|---|---|"]
        out += [f"| `{f['where']}` | {f['what']} | {f['text'].replace('|', '/')} |" for f in result["files"]]
        out.append("")
    if bad:
        out += ["## Fails", "", "| ID | Where | Problems |", "|---|---|---|"]
        out += [f"| {l['id']} | `{l['where']}` | {'; '.join(l['problems']).replace('|', '/')} |" for l in bad]
        out.append("")
    if touch:
        out += ["## Touches the chain", "", "| ID | Where | Notes |", "|---|---|---|"]
        out += [f"| {l['id']} | `{l['where']}` | {'; '.join(l['notes']).replace('|', '/')} |" for l in touch]
        out.append("")
    judged = [l for l in staged if l.get("judge")]
    if judged:
        flagged = [l for l in judged if any(v != "pass" for v in l["judge"].values())]
        out += ["## The judge's verdicts (AI, beside the checks above)", "",
                f"A language model graded {len(judged)} staged data lines on four questions (label, one fact, "
                f"faithful to its source, against the chain), in runs where it first passed its golden set "
                f"([judge/REPORT.md](judge/REPORT.md)). {len(judged) - len(flagged)} pass on all four; the "
                f"{len(flagged)} below have a fail or a 'cannot tell'. A verdict is advice for the owner's reading, "
                f"not a check that blocks.", "",
                "| ID | Where | Label | One fact | Faithful | Chain | Why (fails first) |",
                "|---|---|---|---|---|---|---|"]
        for l in sorted(flagged, key=lambda l: (not any(v == "fail" for v in l["judge"].values()), l["where"])):
            j = l["judge"]
            why = "; ".join(f"{k.replace('_', ' ')}: {r}" for k, r in sorted(
                l.get("judge_reasons", {}).items(), key=lambda kv: j.get(kv[0]) != "fail"))
            out.append(f"| {l['id']} | `{l['where']}` | " + " | ".join(j.get(v, "-") for v in
                                                                         ("label", "one_fact", "faithful", "chain"))
                       + f" | {why.replace('|', '/')[:400]} |")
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
    # the columns in chainindex's order of statuses: ready, needs a label, staged (cited by a staged line), nothing
    out += ["## The queue (sections no chain line cites yet)", "",
            "| Folder | Ready | Needs a label | Staged | Nothing |", "|---|---|---|---|---|"]
    q = result["queue"]
    out += [f"| {k} | " + " | ".join(str(v[s]) for s in STATUSES) + " |" for k, v in q.items()]
    out.append("| all | " + " | ".join(str(sum(v[s] for v in q.values())) for s in STATUSES) + " |")
    return "\n".join(out) + "\n"


def write_audit(root: Path, chain: Chain) -> Dict:
    result = audit(root, chain, checks=True)
    (root / INBOX / "AUDIT.md").write_text(render_audit(result), encoding="utf-8")
    (root / INBOX / "audit.json").write_text(json.dumps(result, indent=1, ensure_ascii=False) + "\n",
                                             encoding="utf-8")
    return result
