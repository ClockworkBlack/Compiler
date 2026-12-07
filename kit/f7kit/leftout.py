"""What the stager chose not to stage: chain-inbox/judge/log/left-out/.

The stager reads a report section and writes staged lines for the facts in it that matter. Everything else it
leaves out: plans and advice, facts the chain already holds, list items, personal details. Since prompt s4 it says
what it left out and why, section by section, and this module keeps that in the open for research and review:

    left-out.jsonl    one record per section per answer (append-only): the slice, the section, how many lines were
                      staged, every fact left out with the stager's reason, lines the script cut, and for a section
                      that got no valid answer the problem and the reply (with personal details taken out)
    README.md         what the folder is, how to review it, and the totals by reason
    <slice>.md        each slice's sections, latest answer first: what was staged and what was left out
    stager-gate.md    the same for the stager's golden sections (its gate), to see what it drops there

Written by the stager (kit/f7kit/stager.py) on every run and by `python3 kit/judge/run.py leftout`; never by
hand. Nothing here is staged or graded: a fact worth keeping is staged by hand, in the inbox's form.
"""
from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Dict, List, Optional

from . import judge

DIR = "chain-inbox/judge/log/left-out"
FILE = "left-out.jsonl"
SCHEMA = "kit/judge/schemas/left-out.schema.json"
GATE = "stager-gate"
REASONS = ("plan or advice", "opinion", "already known", "not about running games on the phone", "list item not needed",
           "personal detail", "no source given", "other")
FACT_CHARS = 300
REPLY_CHARS = 4000


def reason_of(why: str) -> str:
    """The reason's kind: the first of REASONS the stager's words start with, else "other"."""
    w = (why or "").strip().lower()
    return next((r for r in REASONS if w.startswith(r)), "other")


def parse(section: Dict) -> Optional[List[Dict]]:
    """The section's left-out facts as [{"fact", "why"}], or None when the reply did not report them."""
    raw = section.get("left_out")
    if not isinstance(raw, list):
        return None
    out = []
    for x in raw:
        if isinstance(x, str):
            x = {"fact": x, "why": ""}
        if not isinstance(x, dict) or not str(x.get("fact", "")).strip():
            continue
        out.append({"fact": judge.scrub(str(x["fact"]).strip())[:FACT_CHARS],
                    "why": judge.scrub(str(x.get("why", "")).strip())[:200]})
    return out


def record(root: Path, rec: Dict) -> None:
    d = root / DIR
    d.mkdir(parents=True, exist_ok=True)
    with open(d / FILE, "a", encoding="utf-8") as fh:
        fh.write(json.dumps(rec, ensure_ascii=False) + "\n")


def answered(log, kind: str, where: str, section: Dict, staged: int, left: Optional[List[Dict]],
             cut: List[str], call: int, model: str) -> Dict:
    return {"run": log.run_id, "at": judge.now(), "call": call, "kind": kind, "where": where or "",
            "ref": section["ref"], "file": section["file"], "heading": section["heading"],
            "key": section.get("key") or f"{section['file']}#{section['heading']}", "status": "answered",
            "model": model or "", "prompt_version": log.prompt_version, "staged": staged,
            "reported": left is not None, "left_out": left or [], "cut": cut, "problem": "", "reply": ""}


def no_answer(log, kind: str, where: str, section: Dict, call: int, model: str, problem: str, reply: str) -> Dict:
    rec = answered(log, kind, where, section, 0, None, [], call, model)
    rec.update(status="no valid answer", problem=judge.scrub(problem)[:500],
               reply=judge.scrub(reply or "")[:REPLY_CHARS])
    return rec


def read(root: Path) -> List[Dict]:
    p = root / DIR / FILE
    if not p.is_file():
        return []
    out = []
    for line in p.read_text(encoding="utf-8").splitlines():
        try:
            out.append(json.loads(line))
        except ValueError:
            continue
    return out


def _latest(recs: List[Dict]) -> Dict[str, Dict[str, Dict]]:
    """{where: {section key: its latest record}}: a later answer replaces an earlier one, a later no-answer does not."""
    out: Dict[str, Dict[str, Dict]] = {}
    for r in recs:
        cur = out.setdefault(r["where"] or "unnamed", {}).get(r["key"])
        if cur is None or r["status"] == "answered" or cur["status"] != "answered":
            out[r["where"] or "unnamed"][r["key"]] = r
    return out


def _safe(name: str) -> str:
    return re.sub(r"[^A-Za-z0-9._-]+", "-", name).strip("-") or "unnamed"


def _page(where: str, recs: List[Dict]) -> str:
    n_left = sum(len(r["left_out"]) for r in recs)
    title = "The stager's gate (golden sections)" if where == GATE else f"Slice {where}"
    out = [f"# Left out: {title}", "",
           "Written by `kit/f7kit/leftout.py` from `left-out.jsonl`; do not edit. How to review: [README.md](README.md).",
           "", f"{len(recs)} sections, {sum(r['staged'] for r in recs)} lines staged, {n_left} facts left out.", ""]
    for r in sorted(recs, key=lambda r: (int(r["ref"][1:]) if r["ref"][1:].isdigit() else 0, r["key"])):
        out += [f"## {r['ref']}: {r['heading']}", "",
                f"`{r['file']}` · run {r['run']} on {r['at'][:10]} · model {r['model'] or 'unknown'} · "
                f"prompt {r['prompt_version']}", ""]
        if r["status"] != "answered":
            out += [f"**No valid answer:** {r['problem']}", ""]
            if r["reply"]:
                out += ["The reply, as received:", "", "```", r["reply"].replace("```", "'''"), "```", ""]
            continue
        out.append(f"- Staged: {r['staged']} lines")
        if not r["reported"]:
            out.append("- **Left out: not reported** (the reply had no `left_out` list; an older prompt, or the model "
                       "skipped it)")
        elif not r["left_out"]:
            out.append("- Left out: nothing, says the stager")
        for x in r["left_out"]:
            out.append(f"- Left out: {x['fact']} — *{x['why'] or 'no reason given'}*")
        for c in r["cut"]:
            out.append(f"- Cut by the script to 400 characters: {c}")
        out.append("")
    return "\n".join(out).rstrip() + "\n"


README = """# Left out by the stager

What the stager read in each report section and chose **not** to stage, with its reason, kept for research and
review. Written by `kit/f7kit/leftout.py` on every stager run; do not edit by hand. The record is
[left-out.jsonl](left-out.jsonl), one line per section per answer, never rewritten; the pages show each section's
latest answer.

**Now:** {sections} sections answered in {pages} slices, {staged} lines staged, {left} facts left out, {silent}
sections that did not report what they left out, {failed} sections with no valid answer.

## By reason

{reasons}

## Pages

{pages_list}

## How to review

- **A fact that should have been staged** (a measurement, a figure about the phone or a game, a setting): stage it
  by hand in the slice's folder, in the inbox's form (`chain-inbox/README.md`), and the judge grades it. If the
  stager keeps dropping that kind of fact, the stager's rules need a fix: note the slice, section and reason.
- **"already known (ID)":** open the chain line named and check it really holds the same figure and unit.
- **"not reported":** the answer came from a prompt before s4, or the model skipped the list; the section may need
  staging again.
- **No valid answer:** the reply is kept as received; the section went back to the queue.

Staged lines that the judge failed or could not settle are in [chain-inbox/rejected-data/](../../../rejected-data/README.md).
"""


def write(root: Path) -> Dict:
    """Write README.md and one page per slice from left-out.jsonl; returns the totals."""
    d = root / DIR
    d.mkdir(parents=True, exist_ok=True)
    latest = _latest(read(root))
    keep = {"README.md"}
    links = []
    totals = {"sections": 0, "staged": 0, "left": 0, "silent": 0, "failed": 0}
    reasons: Dict[str, int] = {}
    for where in sorted(latest, key=lambda w: (w != GATE, w)):
        recs = list(latest[where].values())
        name = _safe(where) + ".md"
        keep.add(name)
        (d / name).write_text(_page(where, recs), encoding="utf-8")
        n_left = sum(len(r["left_out"]) for r in recs)
        links.append(f"- [{where}]({name}): {len(recs)} sections, {n_left} facts left out")
        for r in recs:
            if r["status"] != "answered":
                totals["failed"] += 1
                continue
            totals["sections"] += 1
            totals["staged"] += r["staged"]
            totals["left"] += len(r["left_out"])
            totals["silent"] += not r["reported"]
            for x in r["left_out"]:
                k = reason_of(x["why"])
                reasons[k] = reasons.get(k, 0) + 1
    for old in d.glob("*.md"):
        if old.name not in keep:
            old.unlink()
    reason_lines = "\n".join(f"- {k}: {reasons[k]}" for k in REASONS if k in reasons) or "- none yet"
    (d / "README.md").write_text(README.format(pages=len(latest), reasons=reason_lines,
                                               pages_list="\n".join(links) or "- none yet", **totals),
                                 encoding="utf-8")
    totals["reasons"] = reasons
    return totals
