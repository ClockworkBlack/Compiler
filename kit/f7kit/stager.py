"""The stager: the judge's second role. Each run takes the next slice of the chain queue, has the model write staged
lines for the sections, and puts them in chain-inbox/YYYY-MM-DD-queue-FOLDER-linkN/README.md; the judge grades them
in the same workflow run.

    python3 kit/judge/run.py stage           # the stager's gate, then one slice (--slices N for more)

Order: the phone's own runs first (research/12-fold7-heat-fix), then the folders with the most sections that need a
label; inside a folder, the link most of its waiting sections belong to, at most SLICE sections. A slice is one
folder and one link. The stager passes its own gate first: on the 10 sections of kit/judge/golden/stager.json, whose
right lines are known, its lines must match on label and figure (STAGER_GATE of the expected lines). A slice the
judge fails (more than FAIL_SHARE of its graded lines have a fail) is kept, marked failed, and staged once more the
next day; a second fail leaves it for the owner. State: chain-inbox/judge/stager.json.
"""
from __future__ import annotations

import json
import re
import time
from pathlib import Path
from typing import Dict, List, Optional, Tuple

from . import judge
from .chain import LABELS, Chain
from .chainindex import NEEDS_LABEL, READY, Index, folders, posix

SLICE = 20                 # sections a slice
PER_CALL = 3               # sections a request
STAGER_GATE = 0.80         # share of the golden sections' expected lines the stager must find (label and figure)
FAIL_SHARE = 0.20          # a slice fails when more of its graded lines than this have a fail
FIRST = ("research/12-fold7-heat-fix",)     # the phone's own runs
STATE = "chain-inbox/judge/stager.json"
GOLDEN = "kit/judge/golden/stager.json"
PROMPT_VERSION = "s1"

RULES = """You prepare research notes for a project's chain of evidence about running games on the owner's Galaxy \
Z Fold 7 phone. Do not use any tool and do not open any file: everything you need is in this message. Reply with \
one JSON object and nothing else.

For each section below, write staged data lines for the facts it holds that the "known" lines do not already hold:
- one fact a line, with its figure and unit, in plain words, at most 40 words; name the device when the figure is \
not from the owner's phone; no local clock times, no personal details, no file paths outside the repository;
- one label each: [F7] measured on the owner's Fold 7 (its own logs or readings); [8E] another Snapdragon 8 Elite \
device; [other] other hardware; [doc] source code or documentation; [vendor] a maker's claim; [report] someone \
else's report or test; [inferred] worked out, not measured; [lead] unchecked; "-" for a line that records missing \
data (start it with "- ");
- leave out plans, advice, instructions and opinions; a section may give no line;
- "checked": "quoted from the source" only when the section quotes the log or source line itself, else "read in \
the report only".

Reply as: {"sections":[{"ref":"S1","lines":[{"data":"...","label":"[F7]","checked":"read in the report only"}]}]} \
with one entry per section.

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

def check_lines(obj: Dict, refs: List[str]) -> Dict[str, List[Dict]]:
    secs = obj.get("sections")
    if not isinstance(secs, list):
        raise judge.ReplyError("schema", "no 'sections' list")
    out: Dict[str, List[Dict]] = {}
    for s in secs:
        if not isinstance(s, dict) or s.get("ref") not in refs:
            continue
        lines = []
        for l in s.get("lines") or []:
            if not isinstance(l, dict) or not isinstance(l.get("data"), str) or not l["data"].strip():
                raise judge.ReplyError("schema", f"{s['ref']}: a line without data")
            label = str(l.get("label", "")).strip()
            if label in ("-", "–", "—", ""):
                label = "—"
            elif label not in LABELS:
                raise judge.ReplyError("schema", f"{s['ref']}: label {label!r}")
            data = judge.scrub(l["data"].strip().replace("|", "/"))[:400]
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


def write_lines(sections: List[Dict], backend, log: judge.Log, budget: judge.Budget, timeout: float,
                kind: str) -> Dict[str, List[Dict]]:
    """{section ref: [line]} for the sections; a batch that fails twice gives its sections no lines (recorded)."""
    out: Dict[str, List[Dict]] = {}
    for start in range(0, len(sections), PER_CALL):
        batch = sections[start:start + PER_CALL]
        refs = [s["ref"] for s in batch]
        payload = [{"ref": s["ref"], "file": s["file"], "heading": s["heading"], "text": s["text"][:judge.EXCERPT_CHARS],
                    "known": s["known"]} for s in batch]
        prompt = RULES + json.dumps(payload, ensure_ascii=False, separators=(",", ":"))
        for attempt in (0, 1):
            if budget.left():
                raise judge.Stop(f"budget: {budget.left()}")
            reply = backend.call(prompt, timeout)
            budget.spend(reply)
            log.n_calls += 1
            status, problem = "ok", ""
            if not reply.ok:
                status, problem = reply.error, reply.message
            else:
                try:
                    out.update(check_lines(judge.extract_json(reply.text), refs))
                except judge.ReplyError as e:
                    status, problem = e.kind, str(e)
            log.append("calls", {"run": log.run_id, "call": log.n_calls, "at": judge.now(), "kind": kind,
                                 "prompt_version": PROMPT_VERSION, "prompt_chars": len(prompt), "items": refs,
                                 "status": status, "retry": attempt, "model": reply.model,
                                 "requested_model": log.model, "input_tokens": reply.input_tokens,
                                 "output_tokens": reply.output_tokens, "cache_read_tokens": reply.cache_read_tokens,
                                 "credits": round(reply.credits, 5), "latency_ms": reply.latency_ms,
                                 "profile": reply.profile})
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


def run_gate(root: Path, chain: Chain, backend, log, budget, timeout) -> Dict:
    golden = json.loads((root / GOLDEN).read_text(encoding="utf-8"))["sections"]
    sections = []
    for g in golden:
        rows = (root / g["file"]).read_text(encoding="utf-8").splitlines()
        line = next((n for n, l in enumerate(rows, 1) if l.startswith("#") and g["heading"] in l), g["line"])
        text = section_text(root, g["file"], line)
        # only the chain's lines, less those made from this section: the staged inbox holds the answers
        known = [k for k in known_lines(chain, [], text) if k.split(" ", 1)[0] not in g.get("hide", [])]
        sections.append({"ref": g["ref"], "file": g["file"], "heading": g["heading"], "text": text, "known": known})
    got = write_lines(sections, backend, log, budget, timeout, "stager golden")
    return gate_score(golden, got)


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
    """{folder: [queue entries not staged yet]}, needs-a-label first then ready, for every folder."""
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
            out[rel] = sorted(q, key=lambda e: (e["status"] != NEEDS_LABEL, e["file"], e["line"]))
    return out


def next_slice(root: Path, chain: Chain, state: Dict) -> Optional[Tuple[str, int, List[Dict]]]:
    left = backlog(root, chain, state)
    if not left:
        return None
    order = sorted(left, key=lambda f: (f not in FIRST, -sum(1 for e in left[f] if e["status"] == NEEDS_LABEL),
                                        -len(left[f]), f))
    folder = order[0]
    entries = left[folder]
    counts: Dict[int, int] = {}
    for e in entries:
        for n in e["links"][:1] or [0]:
            counts[n] = counts.get(n, 0) + 1
    link = sorted(counts, key=lambda n: (-counts[n], n))[0]
    chosen = [e for e in entries if (e["links"][:1] or [0])[0] == link][:SLICE]
    return folder, link, chosen


def new_prefix(root: Path, state: Dict) -> str:
    used = set(state.get("prefixes", []))
    for i in judge.staged_items_bare(root):
        used.add(re.sub(r"[A-Z]\d+$", "", i.id))
    for a in "STUVWXYZ":
        for b in "ABCDEFGHJKLMNPQRSTUVWXYZ":
            if a + b not in used:
                return a + b
    raise RuntimeError("no free prefix")


def render_slice(folder: str, link: int, date: str, prefix: str, sections: List[Dict], lines: Dict[str, List[Dict]],
                 model: str, status: str = "") -> str:
    depth = "../../"
    out = [f"# Queue slice: {folder}, link {link}", "",
           f"Staged by the stager (`kit/f7kit/stager.py`, prompt {PROMPT_VERSION}) on {date}: {len(sections)} "
           f"sections of the queue, read by a language model, one staged line a fact. **Every line is unchecked** "
           f"until the judge has graded it ([AUDIT.md](../AUDIT.md), [judge/REPORT.md](../judge/REPORT.md)) and the "
           f"owner has read it at its source. Nothing here is in the chain or `research/STATE.md`.", ""]
    if status:
        out += [f"**Status: {status}**", ""]
    out += ["## Data", "", "| ID | Data | Label | Source | Belongs to | Checked |", "|---|---|---|---|---|---|"]
    n = 0
    per_section: Dict[str, List[str]] = {}
    for s in sections:
        ids = []
        for l in lines.get(s["ref"], []):
            n += 1
            sid = f"{prefix}D{n}"
            ids.append(sid)
            heading = s["heading"].replace('"', "'")
            src = f"[{Path(s['file']).name}]({depth}{s['file']}), \"{heading}\""
            out.append(f"| {sid} | {l['data']} | {l['label']} | {src} | link {link} | {l['checked']} |")
        per_section[s["ref"]] = ids
    out += ["", "## The sections of this slice", "", "| Section | Lines staged |", "|---|---|"]
    for s in sections:
        ids = per_section.get(s["ref"])
        what = ", ".join(ids) if ids else ("nothing new (the model found no fact the known lines lack)"
                                           if s["ref"] in lines else "not staged: no valid answer this run")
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
    for name, sl in state["slices"].items():
        if sl.get("status") not in ("staged", "staged again"):
            continue
        ids = sl.get("ids", [])
        graded = [latest[i] for i in ids if i in latest and not latest[i].get("error")]
        if not ids or len(graded) < len(ids):
            continue
        failed = sum(1 for g in graded if any(v["v"] == judge.FAIL for v in g["verdicts"].values()))
        share = failed / len(graded)
        sl["judged"] = {"lines": len(graded), "with_a_fail": failed}
        if share > FAIL_SHARE:
            if sl.get("attempts", 1) >= 2:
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


def stage_one(root: Path, chain: Chain, backend, log, budget, timeout, state: Dict, today: str,
              again: Optional[str] = None) -> Optional[Dict]:
    if again:
        sl = state["slices"][again]
        folder, link, prefix = sl["folder"], sl["link"], sl["prefix"]
        ix = Index(chain)
        ix.root = root
        entries = [e for f, deep in folders(root) if posix(f.relative_to(root)) == folder for e in ix.queue(f, deep)
                   if key_of(e["file"], e["section"]) in sl["sections"]]
        name = again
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
    lines = write_lines(sections, backend, log, budget, timeout, "stager slice")
    attempts = state["slices"].get(name, {}).get("attempts", 0) + 1
    status = "" if attempts == 1 else f"staged again on {today} after the judge failed it; a second fail leaves it " \
                                      f"for the owner"
    text = render_slice(folder, link, today, prefix, sections, lines, log.model, status)
    out_dir = root / "chain-inbox" / name
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "README.md").write_text(text, encoding="utf-8")
    ids = re.findall(rf"^\| ({prefix}D\d+) \|", text, re.M)
    answered = [s for s in sections if s["ref"] in lines]
    for s in answered:
        state["sections_done"][s["key"]] = name
    state["prefixes"] = sorted(set(state.get("prefixes", [])) | {prefix})
    state["slices"][name] = {"folder": folder, "link": link, "prefix": prefix, "date": today,
                             "sections": [s["key"] for s in sections], "answered": len(answered), "ids": ids,
                             "status": "staged" if attempts == 1 else "staged again", "attempts": attempts,
                             "prompt_version": PROMPT_VERSION}
    return {"slice": name, "sections": len(sections), "answered": len(answered), "lines": len(ids)}


def run(root: Path, backend, model: str, run_id: str, budget: judge.Budget, slices: int = 1, timeout: float = 180.0,
        chain: Optional[Chain] = None) -> Dict:
    chain = chain or Chain()
    root = root.resolve()
    log = judge.Log(root, run_id, model, PROMPT_VERSION)
    today = time.strftime("%Y-%m-%d", time.gmtime())
    state = load_state(root)
    record: Dict = {"run": run_id, "at": judge.now(), "mode": "stage", "requested_model": model,
                    "prompt_version": PROMPT_VERSION, "slices": [], "stopped": ""}
    try:
        g = run_gate(root, chain, backend, log, budget, timeout)
        record["stager_gate"] = g
        record["gate"] = g["gate"]
        if g["gate"]:
            again = review_slices(root, state, today)
            for k in range(slices):
                done = stage_one(root, chain, backend, log, budget, timeout, state, today, again if k == 0 else None)
                if not done:
                    break
                record["slices"].append(done)
        else:
            record["stopped"] = "the stager's gate failed: nothing staged"
    except judge.Stop as e:
        record["stopped"] = str(e)
        record.setdefault("gate", False)
    record["budget"] = budget.as_dict()
    left = backlog(root, chain, state)
    n_left = sum(len(v) for v in left.values())
    per_day = SLICE * max(1, slices)
    days = -(-n_left // per_day) if n_left else 0
    state["last_run"] = {k: record.get(k) for k in ("run", "at", "gate", "slices", "stopped")}
    state["last_run"]["gate_share"] = record.get("stager_gate", {}).get("share")
    state["summary"] = (f"Last stager run {record['at'][:10]}: its gate "
                        f"{'passed' if record.get('gate') else 'failed'} "
                        f"({pct(record.get('stager_gate', {}).get('share'))} of the golden sections' lines found, "
                        f"{pct(STAGER_GATE)} needed); slices staged: "
                        f"{', '.join(s['slice'] + ' (' + str(s['lines']) + ' lines)' for s in record['slices']) or 'none'}"
                        f"{'; stopped: ' + record['stopped'] if record['stopped'] else ''}. "
                        f"Backlog: {n_left} sections still to stage (needs a label and ready, in research/, expert/ "
                        f"and kit/); at {per_day} sections a day that is about {days} days. Slices so far: "
                        f"{len(state['slices'])}, of which " +
                        ", ".join(f"{sum(1 for s in state['slices'].values() if s['status'] == st)} {st}"
                                  for st in sorted({s['status'] for s in state['slices'].values()})) + ".")
    save_state(root, state)
    record["backlog"] = {"sections": n_left, "per_day": per_day, "days": days}
    log.save_run(record)
    judge.write_report(root, log)
    return record


def pct(x) -> str:
    return "-" if x is None else f"{100 * x:.0f} %"


def step_summary(record: Dict) -> str:
    g = record.get("stager_gate", {})
    lines = [f"### Stager: gate {'passed' if record.get('gate') else 'failed'} "
             f"({g.get('found', 0)} of {g.get('expected', 0)} expected lines found)", ""]
    for s in record.get("slices", []):
        lines.append(f"- {s['slice']}: {s['lines']} lines from {s['answered']} of {s['sections']} sections")
    if record.get("stopped"):
        lines.append(f"- stopped: {record['stopped']}")
    b = record.get("backlog", {})
    lines.append(f"- backlog: {b.get('sections')} sections, about {b.get('days')} days at {b.get('per_day')} a day")
    return "\n".join(lines) + "\n"
