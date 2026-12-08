"""The stager: the judge's second role. Each run takes the next slice of the chain queue, has the model write staged
lines for the sections, and puts them in chain-inbox/YYYY-MM-DD-queue-FOLDER-linkN/README.md; the judge grades them
in the same workflow run.

    python3 kit/judge/run.py stage           # the stager's gate, then one slice (--slices N for more)

Order (the owner's choice, 4 Dec): the sections marked ready first, the phone's own runs among them first, then
the folders with the most ready sections; the sections that need a label after all ready ones. Inside a folder, the
link most of its waiting sections belong to, at most SLICE sections.

Pace: how many slices a run stages ramps with the judge's record (slices_for_run): RAMP_START while no slice is
judged, doubling after each run whose slices all passed, halving after a failed one, never above RAMP_MAX. Each
run is held to its budget (minutes, calls, credits) and stops cleanly, so the judge can grade every line it staged
in the same run.

Claude sessions can take slices too: claim() reserves the next slice for a session and writes its folder with the
section list; the session fills the table by hand (chain-inbox/README.md is its brief) and never edits this file.
review_slices() picks the lines up on the next run (status "staged by a Claude session"), so the judge grades them
like the stager's own; a claim with no lines after CLAIM_DAYS days is released. A slice is one
folder and one link. The stager passes its own gate first: on the 10 sections of kit/judge/golden/stager.json, whose
right lines are known, its lines must match on label and figure (STAGER_GATE of the expected lines). A slice the
judge fails (more than FAIL_SHARE of its graded lines have a fail) is kept, marked failed, and staged once more the
next day; a second fail leaves it for the owner. State: chain-inbox/judge/stager.json.

Usage (kit/f7kit/observe.py): the gate and every slice are jobs with a projection. A slice that goes over its
projection keeps the lines it already wrote, is set aside with its other sections reserved, and the stager moves on
to the next slice; once the owner closes its usage alert, it is the first slice of the next run, from where it
stopped, with its line IDs kept.
"""
from __future__ import annotations

import json
import re
import time
from pathlib import Path
from typing import Dict, List, Optional, Tuple

from . import judge, leftout, observe
from .chain import LABELS, Chain
from .chainindex import NEEDS_LABEL, READY, Index, folders, posix

SLICE = 20                 # sections a slice
PER_CALL = 3               # sections a request
STAGER_GATE = 0.80         # share of the golden sections' expected lines the stager must find (label and figure)
FAIL_SHARE = 0.20          # a slice fails when more of its graded lines than this have a fail
FIRST = ("research/12-fold7-heat-fix",)     # the phone's own runs
RAMP_START = 2             # slices a run while no slice has been judged
RAMP_MAX = 12              # slices a run at most (240 sections)
RUNS_A_DAY = 4             # the workflow's schedule: every six hours
CLAIM_DAYS = 3             # a Claude session's claim lapses after this many days with no lines
STATE = "chain-inbox/judge/stager.json"
GOLDEN = "kit/judge/golden/stager.json"
PROMPT_VERSION = "s4"          # s1 (4 Dec): 36 % of the first slice's lines were lists, failed "one fact";
                               # s3 (5 Dec): [F7] the owner's phone only, [F7-other] another person's Fold 7;
                               # s4 (5 Dec): each section also lists what it left out and why (kit/f7kit/leftout.py)

RULES = """You prepare research notes for a project's chain of evidence about running games on the owner's Galaxy \
Z Fold 7 phone. Do not use any tool and do not open any file: everything you need is in this message. Reply with \
one JSON object and nothing else.

For each section below, write staged data lines for the facts it holds that the "known" lines do not already hold:
- one fact a line, with its figure and unit, in plain words, at most 40 words; name the device when the figure is \
not from the owner's phone; no local clock times, no personal details, no file paths outside the repository;
- one fact means one claim that a reader checks once: never a list ("A, B and C are required", "the folder holds \
X, Y and Z"), never two findings joined by "and", ";" or a comma. A list in the section is either one line per item \
that matters for running games on the phone, or left out. A range, a before and after, or a comparison of two \
figures measured together is one fact;
- one label each: [F7] measured on the owner's Fold 7 (its own logs or readings) and nothing else; [F7-other] \
another person's Fold 7 (a reviewer's, another owner's, a property dump, a database entry, telemetry), the line \
saying whose; [8E] another Snapdragon 8 Elite device, not a Fold 7; [other] other hardware; [doc] source code or documentation; [vendor] a maker's claim; [report] someone \
else's report or test; [inferred] worked out, not measured; [lead] unchecked; "-" for a line that records missing \
data (start it with "- ");
- leave out plans, advice, instructions and opinions; a section may give no line;
- "checked": "quoted from the source" only when the section quotes the log or source line itself, else "read in \
the report only";
- in "left_out", list every fact, figure or claim of the section you did not stage, at most 25 words each, with \
"why": "plan or advice", "opinion", "already known (ID)" naming the known line, "not about running games on the \
phone", "list item not needed", "personal detail" (then do not repeat the detail), "no source given", or "other: " \
and a few words. Leave it empty only when the section holds nothing you did not stage.

Reply as: {"sections":[{"ref":"S1","lines":[{"data":"...","label":"[F7]","checked":"read in the report only"}],\
"left_out":[{"fact":"...","why":"already known (D5.3)"}]}]} with one entry per section.

Sections:
"""


# ── sections ────────────────────────────────────────────────────────────────

def section_text(root: Path, file: str, line: int) -> str:
    rows = (root / file).read_text(encoding="utf-8").splitlines()
    start = max(0, line - 1)
    head = rows[start] if start < len(rows) else ""
    level = len(head) - len(head.lstrip("#")) or 6
    end = next((k for k in range(start + 1, len(rows)) if rows[k].startswith("#")
                and len(rows[k]) - len(rows[k].lstrip("#")) <= level), len(rows))
    return "\n".join(rows[start:end]).strip()


def key_of(file: str, heading: str) -> str:
    return f"{file}#{heading}"


def staged_known(root: Path) -> List[Tuple[str, str]]:
    """(ID, data) of every staged data line in the inbox: the stager must not stage them again."""
    return [(i.id, i.data) for i in judge.staged_items_bare(root)]


def known_lines(chain: Chain, staged: List[Tuple[str, str]], text: str) -> List[str]:
    out = [f"{c['id']} {c['text']}" for c in judge.find_candidates(chain, text, "")][:6]
    want = set(judge.figures(text)) - {"1", "2", "3", "4", "5", "0"}
    hits = sorted(((len(want & set(judge.figures(d))), i, d) for i, d in staged), reverse=True)
    out += [f"{i} {d[:300]}" for n, i, d in hits[:4] if n >= 2]
    return out


# ── the model's lines ───────────────────────────────────────────────────────

def check_lines(obj: Dict, refs: List[str], left: Optional[Dict[str, Optional[List[Dict]]]] = None,
                cut: Optional[Dict[str, List[str]]] = None) -> Dict[str, List[Dict]]:
    """{ref: [line]}; `left` gets each section's left-out facts (None: not reported), `cut` the lines cut to 400
    characters, as written before the cut."""
    secs = obj.get("sections")
    if not isinstance(secs, list):
        raise judge.ReplyError("schema", "no 'sections' list")
    out: Dict[str, List[Dict]] = {}
    for s in secs:
        if not isinstance(s, dict) or s.get("ref") not in refs:
            continue
        lines = []
        if left is not None:
            left[s["ref"]] = leftout.parse(s)
        if cut is not None:
            cut[s["ref"]] = []
        for l in s.get("lines") or []:
            if not isinstance(l, dict) or not isinstance(l.get("data"), str) or not l["data"].strip():
                raise judge.ReplyError("schema", f"{s['ref']}: a line without data")
            label = str(l.get("label", "")).strip()
            if label in ("-", "–", "—", ""):
                label = "—"
            elif label not in LABELS:
                raise judge.ReplyError("schema", f"{s['ref']}: label {label!r}")
            data = judge.scrub(l["data"].strip().replace("|", "/"))
            if len(data) > 400 and cut is not None:
                cut[s["ref"]].append(data)
            data = data[:400]
            if label == "—" and not data.startswith("—"):
                data = "— " + data.lstrip("-– ")
            checked = str(l.get("checked", "read in the report only"))
            checked = "quoted from the source" if checked.startswith("quoted") else "read in the report only"
            lines.append({"data": data, "label": label, "checked": checked})
        out[s["ref"]] = lines
    missing = [r for r in refs if r not in out]
    if missing:
        raise judge.ReplyError("schema", "no answer for " + ", ".join(missing))
    return out


def section_prompt(batch: List[Dict]) -> str:
    payload = [{"ref": s["ref"], "file": s["file"], "heading": s["heading"], "text": s["text"][:judge.EXCERPT_CHARS],
                "known": s["known"]} for s in batch]
    return RULES + json.dumps(payload, ensure_ascii=False, separators=(",", ":"))


def planned_sections(sections: List[Dict]) -> List[Tuple[int, int]]:
    """(prompt characters, sections) of each request write_lines makes for these sections (retries aside)."""
    return [(len(section_prompt(sections[k:k + PER_CALL])), len(sections[k:k + PER_CALL]))
            for k in range(0, len(sections), PER_CALL)]


def write_lines(sections: List[Dict], backend, log: judge.Log, budget: judge.Budget, timeout: float,
                kind: str, out: Optional[Dict[str, List[Dict]]] = None, where: str = "") -> Dict[str, List[Dict]]:
    """{section ref: [line]} for the sections; a batch that fails twice gives its sections no lines (recorded).
    `out`, when given, fills as the answers come, so a stop keeps every line already paid for. Every answer, and
    every failed one, goes to chain-inbox/judge/log/left-out/ with what the stager left out (`where`: the slice)."""
    out = {} if out is None else out
    for start in range(0, len(sections), PER_CALL):
        batch = sections[start:start + PER_CALL]
        refs = [s["ref"] for s in batch]
        prompt = section_prompt(batch)
        for attempt in (0, 1):
            if budget.left():
                raise judge.Stop(f"budget: {budget.left()}")
            reply = backend.call(prompt, timeout)
            est = budget.spend(reply, len(prompt))
            log.n_calls += 1
            status, problem = "ok", ""
            got: Dict[str, List[Dict]] = {}
            left: Dict[str, Optional[List[Dict]]] = {}
            cut: Dict[str, List[str]] = {}
            if not reply.ok:
                status, problem = reply.error, reply.message
            else:
                try:
                    got = check_lines(judge.extract_json(reply.text), refs, left, cut)
                except judge.ReplyError as e:
                    status, problem = e.kind, str(e)
            for sec in batch:
                if status == "ok":
                    rec_l = leftout.answered(log, kind, where, sec, len(got.get(sec["ref"], [])),
                                             left.get(sec["ref"]), cut.get(sec["ref"], []), log.n_calls, reply.model)
                else:
                    rec_l = leftout.no_answer(log, kind, where, sec, log.n_calls, reply.model,
                                              f"{status}: {problem}" + (" (retried)" if attempt else ""),
                                              reply.text or "")
                leftout.record(log.dir.parent.parent, rec_l)
            rec = {"run": log.run_id, "call": log.n_calls, "at": judge.now(), "kind": kind, "job": budget.job(),
                   "prompt_version": PROMPT_VERSION, "prompt_chars": len(prompt),
                   "reply_chars": len(reply.text or ""), "items": refs, "status": status, "retry": attempt,
                   "model": reply.model, "requested_model": log.model, "input_tokens": reply.input_tokens,
                   "output_tokens": reply.output_tokens, "est_tokens": est,
                   "cache_read_tokens": reply.cache_read_tokens, "credits": round(reply.credits, 5),
                   "latency_ms": reply.latency_ms, "profile": reply.profile}
            log.append("calls", rec)
            out.update(got)
            budget.charged(rec)          # an Overrun here keeps this batch's lines (already in `out`)
            if status == "ok":
                break
            if status in ("rate limit", "quota"):
                log.append("errors", {"run": log.run_id, "at": judge.now(), "kind": status, "items": refs,
                                      "message": problem, "done": "stopped the stager; the next run resumes"})
                raise judge.Stop(status)
            log.append("errors", {"run": log.run_id, "at": judge.now(), "kind": status, "items": refs,
                                  "message": problem, "done": "retried once" if attempt == 0 else
                                  "after one retry: the sections get no lines this run"})
            if status == "timeout":
                break
        if budget.meter is not None:
            budget.meter.advance(len(batch))
    return out


# ── the stager's gate ───────────────────────────────────────────────────────

def norm_fig(f: str) -> str:
    return f.replace(",", "").replace(" ", "").rstrip(".")


def gate_score(golden: List[Dict], got: Dict[str, List[Dict]]) -> Dict:
    """Share of expected lines found: a produced line of the same section with the same label that holds every
    expected figure (and every expected word)."""
    found, total, misses = 0, 0, []
    for g in golden:
        lines = got.get(g["ref"], [])
        for exp in g["expected"]:
            total += 1
            hit = False
            for l in lines:
                figs = {norm_fig(f) for f in judge.figures(l["data"])}
                if l["label"] != exp["label"]:
                    continue
                if all(norm_fig(f) in figs for f in exp.get("figures", [])) and \
                        all(w.lower() in l["data"].lower() for w in exp.get("words", [])):
                    hit = True
                    break
            found += hit
            if not hit:
                misses.append({"ref": g["ref"], "expected": exp, "got": [f"{l['label']} {l['data'][:120]}"
                                                                          for l in lines][:4]})
    share = found / total if total else 0.0
    return {"found": found, "expected": total, "share": round(share, 3), "gate": share >= STAGER_GATE,
            "misses": misses}


def gate_sections(root: Path, chain: Chain) -> Tuple[List[Dict], List[Dict]]:
    """The stager's golden sections (with their expected lines) and the sections as the model is given them."""
    golden = json.loads((root / GOLDEN).read_text(encoding="utf-8"))["sections"]
    sections = []
    for g in golden:
        rows = (root / g["file"]).read_text(encoding="utf-8").splitlines()
        line = next((n for n, l in enumerate(rows, 1) if l.startswith("#") and g["heading"] in l), g["line"])
        text = section_text(root, g["file"], line)
        # only the chain's lines, less those made from this section: the staged inbox holds the answers
        known = [k for k in known_lines(chain, [], text) if k.split(" ", 1)[0] not in g.get("hide", [])]
        sections.append({"ref": g["ref"], "file": g["file"], "heading": g["heading"], "text": text, "known": known})
    return golden, sections


def run_gate(root: Path, chain: Chain, backend, log, budget, timeout) -> Dict:
    """The stager's gate, as a job with its projection (Held and Overrun go to the caller)."""
    golden, sections = gate_sections(root, chain)
    meter = budget.meter
    if meter is not None:
        meter.start("stager-gate", "the stager's gate", meter.project(planned_sections(sections), "stager"),
                    len(sections), "sections")
    res = gate_score(golden, write_lines(sections, backend, log, budget, timeout, "stager golden",
                                         where=leftout.GATE))
    if meter is not None:
        meter.finish(f"{res['found']} of {res['expected']} expected lines found: the gate "
                     f"{'passed' if res['gate'] else 'failed'}")
    return res


# ── slices ──────────────────────────────────────────────────────────────────

def load_state(root: Path) -> Dict:
    p = root / STATE
    if p.is_file():
        return json.loads(p.read_text(encoding="utf-8"))
    return {"sections_done": {}, "slices": {}, "prefixes": []}


def save_state(root: Path, state: Dict) -> None:
    p = root / STATE
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(state, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")


def backlog(root: Path, chain: Chain, state: Dict) -> Dict[str, List[Dict]]:
    """{folder: [queue entries not staged or claimed yet]}, ready first then needs a label, for every folder."""
    ix = Index(chain)
    ix.root = root                      # the chain's citations stay; the folders are this root's
    out: Dict[str, List[Dict]] = {}
    for folder, deep in folders(root):
        rel = posix(folder.relative_to(root))
        if rel.startswith("chain-inbox"):
            continue
        q = [e for e in ix.queue(folder, deep) if e["status"] in (NEEDS_LABEL, READY)
             and key_of(e["file"], e["section"]) not in state["sections_done"]]
        if q:
            out[rel] = sorted(q, key=lambda e: (e["status"] != READY, e["file"], e["line"]))
    return out


def next_slice(root: Path, chain: Chain, state: Dict, left: Optional[Dict[str, List[Dict]]] = None
               ) -> Optional[Tuple[str, int, List[Dict]]]:
    """The next slice: ready sections before those that need a label; the phone's runs first, then the folder with
    the most waiting sections of that status; inside it, the link most of them belong to."""
    left = backlog(root, chain, state) if left is None else left
    if not left:
        return None
    status = READY if any(e["status"] == READY for v in left.values() for e in v) else NEEDS_LABEL
    pick = {f: [e for e in v if e["status"] == status] for f, v in left.items()}
    pick = {f: v for f, v in pick.items() if v}
    folder = sorted(pick, key=lambda f: (f not in FIRST, -len(pick[f]), f))[0]
    entries = pick[folder]
    counts: Dict[int, int] = {}
    for e in entries:
        for n in e["links"][:1] or [0]:
            counts[n] = counts.get(n, 0) + 1
    link = sorted(counts, key=lambda n: (-counts[n], n))[0]
    chosen = [e for e in entries if (e["links"][:1] or [0])[0] == link][:SLICE]
    return folder, link, chosen


def slices_for_run(state: Dict, cap: int = RAMP_MAX) -> int:
    """How many slices this run stages: RAMP_START until a slice is judged; then double the last run's number if
    every slice judged since passed, halve it if one failed; between 1 and cap."""
    last = state.get("pace")
    if not last:
        return max(1, min(cap, RAMP_START))
    n = last.get("slices", RAMP_START)
    judged = [s for s in state["slices"].values() if s.get("judged") and s.get("judged_on", "") >= last.get("at", "")]
    if not judged:
        return max(1, min(cap, n))
    if any(s["status"].startswith("failed") for s in judged):
        return max(1, min(cap, n // 2))
    return max(1, min(cap, n * 2))


def new_prefix(root: Path, state: Dict) -> str:
    """The first prefix no staged line uses, of any kind: a slice with only logic or open-item lines (YSO1-YSO4) holds
    its prefix too."""
    from .prep import STAGED_ID, defining_rows
    used = set(state.get("prefixes", []))
    for path in judge.staged_files(root):
        for _, row in defining_rows(path):
            if STAGED_ID.match(row["id"]):
                used.add(re.sub(r"[A-Z]\d+$", "", row["id"]))
    for a in "STUVWXYZ":
        for b in "ABCDEFGHJKLMNPQRSTUVWXYZ":
            if a + b not in used:
                return a + b
    raise RuntimeError("no free prefix")


def render_slice(folder: str, link: int, date: str, prefix: str, sections: List[Dict], lines: Dict[str, List[Dict]],
                 model: str, status: str = "", pending: str = "not staged: no valid answer this run") -> str:
    """The slice's README. A line that has an "id" keeps it (a resumed slice); the others are numbered on from the
    highest, in section order, and get their "id" set here."""
    depth = "../../"
    out = [f"# Queue slice: {folder}, link {link}", "",
           f"Staged by the stager (`kit/f7kit/stager.py`, prompt {PROMPT_VERSION}) on {date}: {len(sections)} "
           f"sections of the queue, read by a language model, one staged line a fact. **Every line is unchecked** "
           f"until the judge has graded it ([AUDIT.md](../AUDIT.md), [judge/REPORT.md](../judge/REPORT.md)) and the "
           f"owner has read it at its source. Nothing here is in the chain or `research/STATE.md`.", ""]
    if status:
        out += [f"**Status: {status}**", ""]
    out += ["## Data", "", "| ID | Data | Label | Source | Belongs to | Checked |", "|---|---|---|---|---|---|"]
    n = max((int(m.group(1)) for ls in lines.values() for l in ls
             for m in [re.match(rf"{re.escape(prefix)}D(\d+)$", l.get("id") or "")] if m), default=0)
    per_section: Dict[str, List[str]] = {}
    for s in sections:
        ids = []
        for l in lines.get(s["ref"], []):
            if not l.get("id"):
                n += 1
                l["id"] = f"{prefix}D{n}"
            sid = l["id"]
            ids.append(sid)
            heading = s["heading"].replace('"', "'")
            src = f"[{Path(s['file']).name}]({depth}{s['file']}), \"{heading}\""
            out.append(f"| {sid} | {l['data']} | {l['label']} | {src} | link {link} | {l['checked']} |")
        per_section[s["ref"]] = ids
    out += ["", "## The sections of this slice", "", "| Section | Lines staged |", "|---|---|"]
    for s in sections:
        ids = per_section.get(s["ref"])
        what = ", ".join(ids) if ids else ("nothing new (the model found no fact the known lines lack)"
                                           if s["ref"] in lines else pending)
        out.append(f"| {s['file']}, {s['heading'].replace('|', '/')} | {what} |")
    return "\n".join(out) + "\n"


def slice_name(date: str, folder: str, link: int) -> str:
    return f"{date}-queue-{folder.split('/')[-1]}-link{link}"


def judge_verdicts(root: Path) -> Dict[str, Dict]:
    p = root / judge.JUDGE_DIR / judge.LOGS["latest"]
    return json.loads(p.read_text(encoding="utf-8")).get("lines", {}) if p.is_file() else {}


def review_slices(root: Path, state: Dict, today: str) -> Optional[str]:
    """Mark staged slices passed or failed from the judge's verdicts; return a failed slice to stage again today."""
    latest = judge_verdicts(root)
    again = None
    pick_up_claims(root, state, today)
    for name, sl in state["slices"].items():
        if sl.get("status") not in ("staged", "staged again", "staged by a Claude session"):
            continue
        ids = sl.get("ids", [])
        graded = [latest[i] for i in ids if i in latest and not latest[i].get("error")]
        if not ids or len(graded) < len(ids):
            continue
        failed = sum(1 for g in graded if any(v["v"] == judge.FAIL for v in g["verdicts"].values()))
        share = failed / len(graded)
        sl["judged"] = {"lines": len(graded), "with_a_fail": failed}
        sl["judged_on"] = today
        if share > FAIL_SHARE:
            if sl.get("by") == "claude":
                sl["status"] = "failed: back to its Claude session or the owner"
            elif sl.get("attempts", 1) >= 2:
                sl["status"] = "failed twice: left for the owner"
            else:
                sl["status"] = "failed"
                sl["failed_on"] = today
        else:
            sl["status"] = "passed the judge"
    for name, sl in state["slices"].items():
        if sl.get("status") == "failed" and sl.get("failed_on", today) < today and not again:
            again = name                         # staged once more, the day after it failed
    return again


# ── slices for Claude sessions ──────────────────────────────────────────────

CLAIM_NOTE = """**Claimed for a Claude session on {date}; lines not written yet.** The session reads every section below at
its source and fills the Data table, one line a fact the chain and the staged lines lack, with the IDs {prefix}D1,
{prefix}D2 and so on, in the form of [chain-inbox/README.md](../README.md) (the brief for preparing agents). It edits
only this folder: never chain/, research/STATE.md, a report, or chain-inbox/judge/. When the table is filled, delete this
paragraph; the next judge run grades the lines. A claim with no lines lapses after {days} days."""


def claim(root: Path, chain: Optional[Chain] = None, count: int = 1, today: Optional[str] = None) -> List[Dict]:
    """Reserve the next `count` slices for Claude sessions: each gets its folder, a README with the section list and
    an ID prefix. Returns [{slice, folder, link, prefix, sections}]."""
    chain = chain or Chain()
    root = root.resolve()
    today = today or time.strftime("%Y-%m-%d", time.gmtime())
    state = load_state(root)
    out = []
    for _ in range(count):
        nxt = next_slice(root, chain, state)
        if not nxt:
            break
        folder, link, entries = nxt
        prefix = new_prefix(root, state)
        name, k = slice_name(today, folder, link), 2
        while (root / "chain-inbox" / name).exists() or name in state["slices"]:
            name, k = f"{slice_name(today, folder, link)}-{k}", k + 1
        sections = [{"ref": f"S{i}", "file": e["file"], "heading": e["section"], "line": e["line"],
                     "key": key_of(e["file"], e["section"])} for i, e in enumerate(entries, 1)]
        text = render_slice(folder, link, today, prefix, sections, {}, "", "")
        text = text.replace(text.split("\n\n")[1], f"Claimed for a Claude session on {today}: {len(sections)} sections "
                            f"of the queue (status ready or needs a label). Nothing here is in the chain or "
                            f"`research/STATE.md`; folding in is the owner's step.")
        text = text.replace("## Data", CLAIM_NOTE.format(date=today, prefix=prefix, days=CLAIM_DAYS) + "\n\n## Data")
        text = text.replace("not staged: no valid answer this run", "to read")
        d = root / "chain-inbox" / name
        d.mkdir(parents=True, exist_ok=True)
        (d / "README.md").write_text(text, encoding="utf-8")
        for s in sections:
            state["sections_done"][s["key"]] = name
        state["prefixes"] = sorted(set(state.get("prefixes", [])) | {prefix})
        state["slices"][name] = {"folder": folder, "link": link, "prefix": prefix, "date": today, "by": "claude",
                                 "sections": [s["key"] for s in sections], "ids": [],
                                 "status": "claimed by a Claude session", "attempts": 1}
        out.append({"slice": name, "folder": folder, "link": link, "prefix": prefix,
                    "sections": [(s["file"], s["line"], s["heading"]) for s in sections]})
    save_state(root, state)
    return out


def pick_up_claims(root: Path, state: Dict, today: str) -> None:
    """A claimed slice whose README now holds lines becomes 'staged by a Claude session'; one with none after
    CLAIM_DAYS days is released (its sections go back to the queue)."""
    from datetime import date
    for name, sl in list(state["slices"].items()):
        if sl.get("status") != "claimed by a Claude session":
            continue
        p = root / "chain-inbox" / name / "README.md"
        text = p.read_text(encoding="utf-8") if p.is_file() else ""
        ids = re.findall(rf"^\| ({re.escape(sl['prefix'])}D\d+) \|", text, re.M)
        if ids and "**Claimed for a Claude session" not in text:
            sl["ids"], sl["status"], sl["staged_on"] = ids, "staged by a Claude session", today
        elif (date.fromisoformat(today) - date.fromisoformat(sl["date"])).days >= CLAIM_DAYS and not ids:
            sl["status"] = "claim lapsed"
            for k in sl["sections"]:
                if state["sections_done"].get(k) == name:
                    del state["sections_done"][k]


def slice_lines(root: Path, name: str, sl: Dict, sections: List[Dict]) -> Dict[str, List[Dict]]:
    """The lines a set-aside slice already holds, {section ref: [line with its "id"]}, for the sections it answered
    (an answered section with no new fact has an empty list). Lines the owner has since removed stay removed."""
    from .prep import staged_rows
    p = root / "chain-inbox" / name / "README.md"
    rows = {r["id"]: r for _, r in staged_rows(p)} if p.is_file() else {}
    done = set(sl.get("answered_keys", []))
    out: Dict[str, List[Dict]] = {}
    for s in sections:
        if s["key"] in done:
            out[s["ref"]] = [{"id": i, "data": rows[i].get("data", ""), "label": rows[i].get("label", ""),
                              "checked": rows[i].get("checked", "read in the report only")}
                             for i in sl.get("section_ids", {}).get(s["key"], []) if i in rows]
    return out


def stage_one(root: Path, chain: Chain, backend, log, budget, timeout, state: Dict, today: str,
              again: Optional[str] = None, resume: Optional[str] = None) -> Optional[Dict]:
    """Stage one slice: a new one, a failed one again (`again`), or a set-aside one from where it stopped
    (`resume`). Raises observe.Held for a held slice; on a stop (an overrun or the run's budget) the lines already
    written are kept, the README and the state are written, then the stop is raised with `.slice` set."""
    meter = budget.meter
    if again or resume:
        name = again or resume
        sl = state["slices"][name]
        folder, link, prefix = sl["folder"], sl["link"], sl["prefix"]
        if meter is not None:
            meter.require(f"slice:{name}", f"staging slice {name}")
        ix = Index(chain)
        ix.root = root
        order = {k: n for n, k in enumerate(sl["sections"])}
        entries = sorted((e for f, deep in folders(root) if posix(f.relative_to(root)) == folder
                          for e in ix.queue(f, deep) if key_of(e["file"], e["section"]) in order),
                         key=lambda e: order[key_of(e["file"], e["section"])])
    else:
        nxt = next_slice(root, chain, state)
        if not nxt:
            return None
        folder, link, entries = nxt
        prefix = new_prefix(root, state)
        name = slice_name(today, folder, link)
        k = 2
        while (root / "chain-inbox" / name).exists():
            name, k = f"{slice_name(today, folder, link)}-{k}", k + 1
    staged = staged_known(root)
    sections = []
    for k, e in enumerate(entries, 1):
        text = section_text(root, e["file"], e["line"])
        sections.append({"ref": f"S{k}", "file": e["file"], "heading": e["section"], "text": text,
                         "known": known_lines(chain, staged, text), "key": key_of(e["file"], e["section"])})
    lines: Dict[str, List[Dict]] = slice_lines(root, name, state["slices"][name], sections) if resume else {}
    todo = [s for s in sections if s["ref"] not in lines]
    if meter is not None:
        meter.start(f"slice:{name}", f"staging slice {name}", meter.project(planned_sections(todo), "stager"),
                    len(todo), "sections")
    stop: Optional[Exception] = None
    try:
        write_lines(todo, backend, log, budget, timeout, "stager slice", out=lines, where=name)
    except judge.Stop as e:              # this slice over its projection, or the run's budget or quota
        stop = e
    aside = isinstance(stop, observe.Overrun)
    prev = state["slices"].get(name, {})
    attempts = prev.get("attempts", 0) + (0 if resume else 1)
    answered = [s for s in sections if s["ref"] in lines]
    if aside:
        status = (f"set aside on {today}: this slice went over its usage projection after {len(answered)} of "
                  f"{len(sections)} sections. The lines below are kept; the other sections wait for the owner's "
                  f"review of its usage alert, then the next run stages them first")
        pending = "waits: set aside over its usage projection"
    elif stop is not None:
        status = f"partly staged on {today}: the run stopped ({stop}); the other sections went back to the queue"
        pending = "not staged: the run stopped first; back in the queue"
    else:
        status = ("" if attempts == 1 else f"staged again on {today} after the judge failed it; a second fail leaves "
                                           f"it for the owner")
        if resume:
            status = (f"resumed on {today}, after its usage alert was released" +
                      (f"; {status[0].lower()}{status[1:]}" if status else ""))
        pending = "not staged: no valid answer this run"
    text = render_slice(folder, link, prev.get("date", today) if resume else today, prefix, sections, lines,
                        log.model, status, pending)
    out_dir = root / "chain-inbox" / name
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "README.md").write_text(text, encoding="utf-8")
    ids = re.findall(rf"^\| ({prefix}D\d+) \|", text, re.M)
    for s in sections:
        if s["ref"] in lines or aside:           # a set-aside slice keeps its other sections reserved
            state["sections_done"][s["key"]] = name
        elif state["sections_done"].get(s["key"]) == name:
            del state["sections_done"][s["key"]]  # back in the queue
    state["prefixes"] = sorted(set(state.get("prefixes", [])) | {prefix})
    state["slices"][name] = {"folder": folder, "link": link, "prefix": prefix,
                             "date": prev.get("date", today) if resume else today,
                             "sections": [s["key"] for s in sections], "answered": len(answered),
                             "answered_keys": [s["key"] for s in answered],
                             "section_ids": {s["key"]: [l["id"] for l in lines.get(s["ref"], [])] for s in answered},
                             "ids": ids, "attempts": attempts, "prompt_version": PROMPT_VERSION,
                             "status": "set aside: over its usage projection" if aside else
                             "staged" if attempts == 1 else "staged again"}
    if aside:
        state["slices"][name]["set_aside"] = {"on": today, "run": log.run_id}
    if resume:
        state["slices"][name]["resumed_on"] = today
    info = {"slice": name, "sections": len(sections), "answered": len(answered), "lines": len(ids)}
    if stop is not None:
        info["stopped"] = "set aside: over its usage projection" if aside else str(stop)
        stop.slice = info                # type: ignore[attr-defined]
        raise stop
    if meter is not None:
        meter.finish(f"{len(ids)} lines from {len(answered)} of {len(sections)} sections")
    return info


def run(root: Path, backend, model: str, run_id: str, budget: judge.Budget, slices: int = 0, timeout: float = 180.0,
        chain: Optional[Chain] = None, env: Optional[Dict[str, str]] = None) -> Dict:
    """slices: how many this run; 0 means the ramp (slices_for_run). Set-aside slices whose alert the owner has
    released come first, then a failed slice again, then new ones; a slice that goes over its projection is set
    aside and the next one goes on."""
    chain = chain or Chain()
    root = root.resolve()
    log = judge.Log(root, run_id, model, PROMPT_VERSION)
    meter = observe.Meter(root, run_id, "stage", observe.usage_config(judge.config(root)), env, model)
    budget.meter = meter
    today = time.strftime("%Y-%m-%d", time.gmtime())
    state = load_state(root)
    record: Dict = {"run": run_id, "at": judge.now(), "mode": "stage", "requested_model": model,
                    "prompt_version": PROMPT_VERSION, "slices": [], "stopped": "", "held": [], "set_aside": []}
    try:
        try:
            g: Optional[Dict] = run_gate(root, chain, backend, log, budget, timeout)
        except observe.Held:
            g = None
            record["held"].append("stager-gate")
            record["stopped"] = "the stager's gate is held until the owner closes its usage alert: nothing staged"
        except observe.Overrun:
            g = None
            record["set_aside"].append("stager-gate")
            record["stopped"] = "the stager's gate went over its usage projection and was set aside: nothing staged"
        record["gate"] = bool(g and g["gate"])
        if g is not None:
            record["stager_gate"] = g
        if g is not None and g["gate"]:
            again = review_slices(root, state, today)
            slices = slices or slices_for_run(state)
            record["planned_slices"] = slices
            state["pace"] = {"at": today, "slices": slices}
            queue = [("resume", n) for n, sl in state["slices"].items()
                     if str(sl.get("status", "")).startswith("set aside")] + ([("again", again)] if again else [])
            staged = 0
            while staged < slices:
                how, name = queue.pop(0) if queue else ("new", None)
                try:
                    done = stage_one(root, chain, backend, log, budget, timeout, state, today,
                                     again=name if how == "again" else None, resume=name if how == "resume" else None)
                except observe.Held as h:
                    record["held"].append(h.key)
                    continue
                except observe.Overrun as o:
                    record["set_aside"].append(o.job.key)
                    record["slices"].append(getattr(o, "slice", {"slice": o.job.key, "sections": 0, "answered": 0,
                                                                 "lines": 0}))
                    staged += 1
                    continue
                if not done:
                    break
                record["slices"].append(done)
                staged += 1
        elif g is not None:
            record["stopped"] = "the stager's gate failed: nothing staged"
    except judge.Stop as e:
        record["stopped"] = str(e)
        if getattr(e, "slice", None):
            record["slices"].append(e.slice)       # type: ignore[attr-defined]
        record.setdefault("gate", False)
    record["budget"] = budget.as_dict()
    left = backlog(root, chain, state)
    n_left = sum(len(v) for v in left.values())
    per_day = SLICE * max(1, record.get("planned_slices") or slices or RAMP_START) * RUNS_A_DAY
    days = -(-n_left // per_day) if n_left else 0
    state["last_run"] = {k: record.get(k) for k in ("run", "at", "gate", "slices", "stopped")}
    state["last_run"]["gate_share"] = record.get("stager_gate", {}).get("share")
    state["summary"] = (f"Last stager run {record['at'][:10]}: its gate "
                        f"{'passed' if record.get('gate') else 'failed'} "
                        f"({pct(record.get('stager_gate', {}).get('share'))} of the golden sections' lines found, "
                        f"{pct(STAGER_GATE)} needed); slices staged: "
                        f"{', '.join(s['slice'] + ' (' + str(s['lines']) + ' lines)' for s in record['slices']) or 'none'}"
                        f"{'; stopped: ' + record['stopped'] if record['stopped'] else ''}. "
                        f"Backlog: {n_left} sections still to stage ({sum(1 for v in left.values() for e in v if e['status'] == READY)} "
                        f"ready, the rest need a label; in research/, expert/ and kit/); at this run's pace, "
                        f"{per_day} sections a day, that is about {days} days. Slices so far: "
                        f"{len(state['slices'])}, of which " +
                        ", ".join(f"{sum(1 for s in state['slices'].values() if s['status'] == st)} {st}"
                                  for st in sorted({s['status'] for s in state['slices'].values()})) + ".")
    save_state(root, state)
    record["backlog"] = {"sections": n_left, "per_day": per_day, "days": days}
    log.save_run(record)
    leftout.write(root)
    judge.write_report(root, log)
    meter.close(record["stopped"], step_summary(record))
    return record


def pct(x) -> str:
    return "-" if x is None else f"{100 * x:.0f} %"


def step_summary(record: Dict) -> str:
    g = record.get("stager_gate", {})
    lines = [f"### Stager: gate {'passed' if record.get('gate') else 'failed'} "
             f"({g.get('found', 0)} of {g.get('expected', 0)} expected lines found)", ""]
    for s in record.get("slices", []):
        lines.append(f"- {s['slice']}: {s['lines']} lines from {s['answered']} of {s['sections']} sections" +
                     (f" ({s['stopped']})" if s.get("stopped") else ""))
    if record.get("stopped"):
        lines.append(f"- stopped: {record['stopped']}")
    for k in record.get("set_aside", []):
        lines.append(f"- **over its projection, set aside:** {k} (a GitHub issue is opened at the end of the run)")
    for k in record.get("held", []):
        lines.append(f"- held, skipped: {k} (close its usage-alert issue to release it)")
    b = record.get("backlog", {})
    lines.append(f"- backlog: {b.get('sections')} sections, about {b.get('days')} days at {b.get('per_day')} a day")
    u = record.get("budget", {})
    lines.append(f"- budget used: {u.get('used_calls')} calls, {u.get('used_credits')} credits, about "
                 f"{u.get('est_tokens', 0)} tokens (estimated), {u.get('used_minutes')} min")
    lines.append("- each job's projection and use: chain-inbox/judge/log/STATUS.md")
    return "\n".join(lines) + "\n"
