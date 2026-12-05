"""Every staged line as data: chain-inbox/judge/lines/<folder>.json and an index, for people and agents to search.

A staged line lives in a Markdown table in chain-inbox/<folder>/*.md. An agent that wants it today must find the
file, parse the table and look up the judge's logs. These files hold the same line once, with what is known about
it: where it is, what it says, its figures and units, its source, the script checks and the judge's final verdicts
(with the two answers and how they were combined). They are written by the judge's run (kit/judge/run.py), never by
hand, and checked against kit/judge/schemas/lines.schema.json.

    python3 kit/judge/run.py lines           # write them again from the staged files and the judge's logs
    python3 kit/judge/run.py find WORDS      # search them: every line with all the words, with its status
"""
from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path
from typing import Dict, List, Optional

from . import judge, linechecks
from .chainindex import posix

OUT = "chain-inbox/judge/lines"
SCHEMA = "kit/judge/schemas/lines.schema.json"
INDEX_SCHEMA = "kit/judge/schemas/lines-index.schema.json"
VERSION = 1


def figures_with_units(text: str) -> List[Dict[str, str]]:
    out = []
    for f in dict.fromkeys(linechecks.figures(text)):
        units = [u for u in linechecks.units_after(text, f) if u]
        out.append({"value": f, "unit": units[0] if units else ""})
    return out


def source_parts(cell: str) -> Dict[str, Optional[str]]:
    """The file, heading and line numbers a Source cell names (what a reader opens)."""
    link = re.search(r"\]\(([^)]+)\)", cell or "")
    file = link.group(1) if link else None
    if not file:
        tick = re.search(r"`([^`]+\.(?:md|log|txt|json|tsv|kt|py|c|h|cpp))`", cell or "")
        file = tick.group(1) if tick else None
    heading = re.search(r"\"([^\"]+)\"|“([^”]+)”", cell or "")
    lines = re.search(r"\blines? ([\d–,\- ]+\d)", cell or "")
    return {"file": file, "heading": (heading.group(1) or heading.group(2)) if heading else None,
            "lines": lines.group(1).strip() if lines else None}


def status_of(verdicts: Dict[str, Dict], procedure: Optional[str] = None) -> str:
    """A line's status: passed (on all four, by the current procedure: two readings and the script checks),
    passed once (by the earlier one-reading procedure; it is graded again), has a fail, needs a person (a 'cannot
    tell'), or not graded."""
    if not verdicts or len(verdicts) < len(judge.VERDICTS):
        return "not graded"
    answers = [verdicts[v]["v"] for v in judge.VERDICTS]
    if judge.FAIL in answers:
        return "has a fail"
    if judge.UNSURE in answers:
        return "needs a person"
    return "passed" if procedure == judge.PROCEDURE else "passed once"


def collect(root: Path, latest: Optional[Dict[str, Dict]] = None) -> Dict[str, List[Dict]]:
    """{folder: [line records]} for every staged data line in chain-inbox/."""
    from .chain import Chain  # noqa: F401  (kept light: no chain lookups here)
    from .prep import defining_rows       # not a row that only names a line defined elsewhere
    latest = latest if latest is not None else _latest(root)
    out: Dict[str, List[Dict]] = {}
    for path in judge.staged_files(root):
        rel = posix(path.relative_to(root))
        folder = path.relative_to(root / "chain-inbox").parts[0]
        for n, row in defining_rows(path):
            sid = row.get("id", "")
            if not judge.STAGED_ID.match(sid):
                continue
            data = row.get("data", "") or row.get("fact", "")
            label = row.get("label", "")
            graded = latest.get(sid, {})
            verdicts = {v: graded["verdicts"][v] for v in judge.VERDICTS if v in graded.get("verdicts", {})}
            rec = {
                "id": sid, "folder": folder, "file": rel, "row": n,
                "data": data, "label": label or "-",
                "figures": figures_with_units(data),
                "source": {"cell": row.get("source", ""), **source_parts(row.get("source", ""))},
                "belongs": row.get("belongs to", ""), "checked": row.get("checked", ""),
                "digest": hashlib.sha1(json.dumps([data, label, row.get("source", "")],
                                                  ensure_ascii=False).encode("utf-8")).hexdigest()[:12],
                "status": status_of(verdicts, graded.get("procedure", "p1") if graded else None),
                "judged": {"run": graded.get("run"), "at": graded.get("at"),
                           "prompt_version": graded.get("prompt_version"), "procedure": graded.get("procedure"),
                           "checks_version": graded.get("checks_version"), "model": graded.get("model"),
                           "second_model": graded.get("second_model"), "verdicts": verdicts} if graded else None,
            }
            out.setdefault(folder, []).append(rec)
    return out


def _latest(root: Path) -> Dict[str, Dict]:
    p = root / judge.JUDGE_DIR / judge.LOGS["latest"]
    return json.loads(p.read_text(encoding="utf-8")).get("lines", {}) if p.is_file() else {}


def write(root: Path, latest: Optional[Dict[str, Dict]] = None) -> Dict:
    """Write one file per folder and index.json; remove files of folders that are gone. Returns the index."""
    by_folder = collect(root, latest)
    d = root / OUT
    d.mkdir(parents=True, exist_ok=True)
    keep = set()
    index = {"version": VERSION, "written_by": "kit/f7kit/staged_lines.py", "schema": INDEX_SCHEMA,
             "line_schema": SCHEMA, "folders": []}
    for folder, recs in sorted(by_folder.items()):
        name = f"{folder}.json"
        keep.add(name)
        doc = {"version": VERSION, "written_by": "kit/f7kit/staged_lines.py", "schema": SCHEMA,
               "folder": folder, "lines": recs}
        (d / name).write_text(json.dumps(doc, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
        counts: Dict[str, int] = {}
        for r in recs:
            counts[r["status"]] = counts.get(r["status"], 0) + 1
        index["folders"].append({"folder": folder, "file": f"{OUT}/{name}", "lines": len(recs),
                                 "status": dict(sorted(counts.items()))})
    for old in d.glob("*.json"):
        if old.name != "index.json" and old.name not in keep:
            old.unlink()
    (d / "index.json").write_text(json.dumps(index, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    from . import rejected
    rejected.write(root, by_folder)     # the lines that did not pass, for review: chain-inbox/rejected-data/
    return index


def find(root: Path, words: List[str]) -> List[Dict]:
    """Every staged line (from the written files) whose text, label, source or ID holds all the words."""
    d = root / OUT
    want = [w.lower() for w in words]
    hits = []
    for p in sorted(d.glob("*.json")):
        if p.name == "index.json":
            continue
        for r in json.loads(p.read_text(encoding="utf-8"))["lines"]:
            blob = " ".join([r["id"], r["data"], r["label"], r["source"]["cell"], r["belongs"]]).lower()
            if all(w in blob for w in want):
                hits.append(r)
    return hits
