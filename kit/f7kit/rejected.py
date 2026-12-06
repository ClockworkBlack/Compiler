"""Staged lines that did not pass, kept for a person to review: chain-inbox/rejected-data/.

A staged line that the judge failed, or could not settle, or that the inbox audit found a problem in, is easy to
lose: the judge's verdicts sit in long logs, and a line deleted from the inbox leaves no trace. This folder holds
every such line with its text, label, source and the reasons it did not pass, so a person can decide whether the
line is wrong (fix it and it is graded again) or the judge is (add the case to the golden set and fix the rule).

    chain-inbox/rejected-data/README.md     what the folder is and how to work it
    chain-inbox/rejected-data/failed.md     lines with at least one fail, or an audit problem
    chain-inbox/rejected-data/unsure.md     lines with a "cannot tell" and no fail: they need a person
    chain-inbox/rejected-data/lines.json    the same as data, and the memory of lines that left the inbox

It is written with chain-inbox/judge/lines/ (kit/f7kit/staged_lines.py), after every judge run and by
`python3 kit/judge/run.py lines`, never by hand, except to delete an entry of lines.json once it is dealt with.
A line that passes later drops out. A line that leaves the inbox without a pass stays, marked with the date it went.
"""
from __future__ import annotations

import datetime as _dt
import json
from pathlib import Path
from typing import Dict, List, Optional

from . import judge

OUT = "chain-inbox/rejected-data"
NAME = "rejected-data"
SCHEMA = "kit/judge/schemas/rejected.schema.json"
VERSION = 1

QUESTIONS = {"label": "label", "one_fact": "one fact", "faithful": "faithful to its source",
             "chain": "agrees with the chain"}
FAILED, UNSURE = "failed", "unsure"


def _today() -> str:
    return _dt.datetime.now(_dt.timezone.utc).strftime("%Y-%m-%d")


def _audit(root: Path) -> Dict[str, List[str]]:
    p = root / "chain-inbox" / "audit.json"
    if not p.is_file():
        return {}
    try:
        rows = json.loads(p.read_text(encoding="utf-8")).get("staged", [])
    except (ValueError, AttributeError):
        return {}
    return {r["id"]: list(r.get("problems") or []) for r in rows if r.get("id") and not r.get("ok", True)}


def _entry(rec: Dict, problems: List[str], today: str) -> Optional[Dict]:
    judged = rec.get("judged") or {}
    verdicts = judged.get("verdicts") or {}
    answers = [{"question": q, "verdict": verdicts[q]["v"], "reason": verdicts[q].get("r", "")}
               for q in judge.VERDICTS if q in verdicts and verdicts[q]["v"] != judge.PASS]
    has_fail = any(a["verdict"] == judge.FAIL for a in answers)
    if not answers and not problems:
        return None
    if problems or has_fail:
        kind = FAILED
    elif rec["status"] == "needs a person":
        kind = UNSURE
    else:
        return None
    answers.sort(key=lambda a: (a["verdict"] != judge.FAIL, judge.VERDICTS.index(a["question"])))
    return {"id": rec["id"], "kind": kind, "folder": rec["folder"], "where": f"{rec['file']}:{rec['row']}",
            "data": rec["data"], "label": rec["label"], "source": rec["source"]["cell"], "digest": rec["digest"],
            "status": rec["status"], "audit": problems, "answers": answers,
            "judged": {k: judged.get(k) or "" for k in ("run", "at", "model", "prompt_version", "procedure")},
            "first_seen": today, "gone_since": ""}


def build(root: Path, by_folder: Dict[str, List[Dict]], old: Optional[List[Dict]] = None,
          today: Optional[str] = None) -> List[Dict]:
    """The entries now: every staged line that did not pass, plus earlier entries whose line left the inbox."""
    today = today or _today()
    problems = _audit(root)
    staged_ids = {r["id"] for recs in by_folder.values() for r in recs}
    before = {e["id"]: e for e in (old or [])}
    out: List[Dict] = []
    for folder in sorted(by_folder):
        for rec in by_folder[folder]:
            e = _entry(rec, problems.get(rec["id"], []), today)
            if e is None:
                continue
            if rec["id"] in before:
                e["first_seen"] = before[rec["id"]].get("first_seen") or today
            out.append(e)
    for e in old or []:                 # its line left the inbox without a pass: keep it, say when it went
        if e["id"] not in staged_ids:
            out.append({**e, "gone_since": e.get("gone_since") or today})
    return out


def _md_entry(e: Dict) -> List[str]:
    out = [f"### {e['id']}" + (f" (left the inbox {e['gone_since']})" if e["gone_since"] else ""), "",
           f"> {e['data']}", "",
           f"- Label: {e['label']}",
           f"- Source: {e['source'] or '(none)'}",
           f"- Staged at: `{e['where']}`"]
    for p in e["audit"]:
        out.append(f"- **Audit: {p}.**")
    for a in e["answers"]:
        q = QUESTIONS.get(a["question"], a["question"])
        out.append(f"- **{q}: {a['verdict']}.** {a['reason']}".rstrip())
    j = e["judged"]
    if j.get("run"):
        out.append(f"- Judged in run {j['run']} on {j['at'][:10]}, model {j['model'] or 'unknown'}, "
                   f"prompt {j['prompt_version'] or 'unknown'}")
    out.append(f"- First listed here: {e['first_seen']}")
    out.append("")
    return out


def _page(title: str, intro: str, entries: List[Dict]) -> str:
    lines = [f"# {title}", "", "Written by `kit/f7kit/rejected.py` after every judge run: do not edit by hand. "
             "How to work it: [README.md](README.md).", "", intro, ""]
    if not entries:
        lines += ["Nothing here now.", ""]
    by_folder: Dict[str, List[Dict]] = {}
    for e in entries:
        by_folder.setdefault("left the inbox" if e["gone_since"] else e["folder"], []).append(e)
    for folder in sorted(by_folder, key=lambda f: (f == "left the inbox", f)):
        group = by_folder[folder]
        lines += [f"## {folder} ({len(group)})", ""]
        for e in group:
            lines += _md_entry(e)
    return "\n".join(lines).rstrip() + "\n"


README = """# Rejected data: staged lines that did not pass

Every staged line in `chain-inbox/` that did not pass is collected here for a second look, so a good fact is not
lost to a wrong verdict and a wrong verdict shows us what to fix. Written by `kit/f7kit/rejected.py` after every
judge run (and by `python3 kit/judge/run.py lines`); do not edit the pages by hand.

**Now:** {failed} lines failed, {unsure} need a person, {gone} left the inbox without a pass.

- [failed.md](failed.md): at least one of the judge's four questions failed, or the inbox audit found a problem.
- [unsure.md](unsure.md): the judge could not tell on at least one question and failed none.
- [lines.json](lines.json): the same as data, one entry per line.

## How to review a line

Each entry gives the line, its label and source, where it is staged, and each question that did not pass with
the judge's reason. Open the source and decide which is wrong:

1. **The line is wrong** (wrong figure, wrong label, two facts in one, says what the source does not): fix it in
   its staged file. The next judge run grades it again; once it passes it drops out of here.
2. **The judge is wrong** (the source does say it): note the line ID and the reason, and add the case to the
   golden set (`kit/judge/golden/build_golden.py`) with the right answer, so the rule is fixed and tested. Leave
   the line as it is; it is folded in by hand after a person checks it at the source.
3. **The fact is not needed:** delete it from its staged file. It stays here under "left the inbox" with the date,
   so nothing goes missing unseen; delete its entry from `lines.json` once you have decided.

A "cannot tell" is not a fail: most often the excerpt the judge was given does not show the label's origin. Read
the source before deciding.

## What is not here yet

- Facts the stager left out of a section, each with its reason (from its prompt s4 on):
  [judge/log/left-out/](../judge/log/left-out/README.md).
- Lines the judge has not graded yet (no answer, or the run stopped first): `chain-inbox/judge/REPORT.md`.
"""


def write(root: Path, by_folder: Dict[str, List[Dict]], today: Optional[str] = None) -> List[Dict]:
    d = root / OUT
    d.mkdir(parents=True, exist_ok=True)
    ledger = d / "lines.json"
    old = json.loads(ledger.read_text(encoding="utf-8")).get("lines", []) if ledger.is_file() else []
    entries = build(root, by_folder, old, today)
    failed = [e for e in entries if e["kind"] == FAILED and not e["gone_since"]]
    unsure = [e for e in entries if e["kind"] == UNSURE and not e["gone_since"]]
    gone = [e for e in entries if e["gone_since"]]
    ledger.write_text(json.dumps({"version": VERSION, "written_by": "kit/f7kit/rejected.py", "schema": SCHEMA,
                                  "lines": entries}, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    (d / "failed.md").write_text(_page(
        "Failed staged lines",
        "Lines with at least one fail from the judge, or a problem from the inbox audit, and lines that left the "
        "inbox without a pass.", failed + [e for e in gone if e["kind"] == FAILED]), encoding="utf-8")
    (d / "unsure.md").write_text(_page(
        "Staged lines that need a person",
        "Lines on which the judge could not tell on at least one question and failed none.",
        unsure + [e for e in gone if e["kind"] == UNSURE]), encoding="utf-8")
    (d / "README.md").write_text(README.format(failed=len(failed), unsure=len(unsure), gone=len(gone)),
                                 encoding="utf-8")
    return entries
