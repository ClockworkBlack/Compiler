"""The judge: a language model grades the lines staged in chain-inbox/, after it has passed a golden set.

    python3 kit/judge/run.py run            # the golden set first (the gate), then the staged lines, within budget
    python3 kit/judge/run.py golden         # the golden set only: scores, no verdicts on staged lines
    python3 kit/judge/run.py measure        # the golden set once per variant (kit/judge/config.json), to compare cost
    python3 kit/judge/run.py report         # write REPORT.md again from the logs

Four verdicts per staged data line, each "pass", "fail" or "cannot tell" with one sentence of reason: the label
fits where the figure came from; the line holds one fact; it says what its cited source section says; it agrees with
the chain lines about the same thing. The judge never edits a line.

The model is reached through a backend. On GitHub's runners that is Copilot CLI with the workflow's own token
(GitHub Models, the service the task first named, was retired on 30 July 2026). Tests use FakeBackend. Every call,
verdict, error and run is logged in chain-inbox/judge/ (see LOGS); nothing private is written: no prompt text in
full, no paths outside the repository, no token.

Limits on the service, as GitHub documents them (read 4 Dec 2026): usage is billed in AI credits to the repository
owner's Copilot plan when the workflow uses its own token on a personal repository; Copilot Free allows only
automatic model selection and a small monthly allowance; the CLI exposes no rate-limit headers, only errors (an
error type of "rate_limit" or "quota", an HTTP status) and a per-call quota snapshot. So a run is sized by its own
budget (Budget: minutes, calls, tokens, credits), backs off on a rate-limit error, and stops cleanly on a quota
error; what it finished is saved after every call and the next run resumes from the logs.
"""
from __future__ import annotations

import hashlib
import json
import os
import re
import shutil
import subprocess
import tempfile
import time
from dataclasses import dataclass, field
from pathlib import Path
from typing import Callable, Dict, Iterable, List, Optional, Tuple

from . import linechecks, observe
from .chain import CITATION, FILE_LINK, LABELS, Chain, section_lines, split_cells
from .chainindex import headings, posix
from .observe import Held, Overrun, Stop  # noqa: F401  (Stop is judge.Stop to the stager)
from .prep import PRIVATE, defining_rows

VERDICTS = ("label", "one_fact", "faithful", "chain")
PASS, FAIL, UNSURE = "pass", "fail", "cannot tell"
ANSWERS = (PASS, FAIL, UNSURE)
PROMPT_VERSION = "j8"          # j1: one fact too strict; j2: label assumed the Fold 7; j3: stale "untested" lines passed;
                               # j4: the source cell given; j5: named devices count with their chip, an excerpt without
                               # the figure cannot show its origin, and the chain question first asks "the same thing?";
                               # j6 (5 Dec): [F7] fits another person's Fold 7 when the line says whose (the chain's rule,
                               # kept by the owner), and a bare table of device figures is not [doc] (golden U17);
                               # j7 (5 Dec): three device labels that never overlap, the owner's rule: [F7] the owner's
                               # phone only, [F7-other] another person's Fold 7 saying whose, [8E] not a Fold 7; before its first run, from the
                               # j6 run's misses (5 Dec): a bare hardware table is cannot tell, never fail, even as
                               # [doc]; [doc] fits whatever an excerpt reads in a named document; each item alone; the
                               # chain question takes the device from the line's words, then its label, and passes a
                               # line no candidate gives the quantity of; j8 (5 Dec), from the j7 run's false passes
                               # (U44, U45 in training): the report holding the excerpt is not documentation, so its
                               # own table is not [doc]; and "the phone", its stored logs, f7 doctor and the project's
                               # probes are the owner's Fold 7 (B17, B70 in training read them as unknown)
DEFAULT_MODEL = "auto"           # no model forced: the service picks (the only choice on Copilot Free)
GATE = 0.90                      # agreement needed on the test split, per verdict
PROCEDURE = "p2"            # p1: one answer; p2: two answers for a pass, then the script checks (4 Dec)
PASS_PRECISION = 0.95       # of the final passes on the test split, the share that are right (per question)
CANNOT_TELL_FLOOR = 0.20    # the owner's floor: the golden set's share of items whose right answer is "cannot tell"
EXCERPT_CHARS = 3500             # the most source text sent for one line
CANDIDATE_CHARS = 420            # the most text of one candidate chain line
MAX_CANDIDATES = 8
REASON_CHARS = 300

JUDGE_DIR = "chain-inbox/judge"
GOLDEN = "kit/judge/golden/golden.json"
CONFIG = "kit/judge/config.json"
LOGS = {"decisions": "decisions.jsonl", "calls": "calls.jsonl", "errors": "errors.jsonl", "runs": "runs.json",
        "latest": "latest.json", "report": "REPORT.md"}

# ── the prompt ──────────────────────────────────────────────────────────────

RULES = """You grade staged research lines against their source. Do not use any tool and do not open any file: \
everything you need is in this message. Reply with one JSON object and nothing else.

For every item give four verdicts, each "pass", "fail" or "cannot tell", with one short sentence of reason \
(under 30 words). Judge each verdict on its own: a cannot tell in one says nothing about the others. Judge each \
item on its own: use only that item's line, excerpt and candidates, never another item's.

Each item gives the line, its label, "source" (where the line says it came from: the file and section it was \
read from) and "source_excerpt" (the text read there).

label - does the line's label fit where its figure came from? Three labels name a device and never overlap. [F7] \
measured or read on the owner's Galaxy Z Fold 7 and on nothing else: its own logs, readings, probes and runs. \
[F7-other] measured or read on another person's Galaxy Z Fold 7: a reviewer's unit, another owner's, a named model \
such as an SM-F966U or SM-F966B, a property dump, a database or benchmark entry, crowd telemetry; the line or its \
label must say whose (naming the record counts). [8E] another device with the Fold 7's chip, the Snapdragon 8 Elite \
(Adreno 830 GPU), that is not a Fold 7, such as a Galaxy S25, an AYN Odin 3 or a POCO F7 Ultra. [other] different \
hardware, the newer 8 Elite Gen 5 (Adreno 840) included; [doc] source code or documentation; [vendor] a maker's \
claim; [report] someone else's report or test; [inferred] worked out, not measured; [lead] an unchecked lead; "-" a \
line that records missing data. A named device counts with its known chip. A line with several labels: each must \
fit the part it names. In this project "the phone", "this phone", "the phone's own" and "the owner's phone" mean \
the owner's Fold 7, and so do its stored logs (any file under research/12-fold7-heat-fix/logs/), `f7 doctor` and \
the project's own probes and runs: a figure the excerpt or the source cell ties to any of these is [F7], and so is a \
figure read from a log file or record the source names as the owner's Fold 7's. pass: the excerpt ties the figure to \
the label's origin. fail: the excerpt ties the figure to another origin: [F7] on another person's Fold 7's figure \
(even when the line says whose: that is [F7-other]), [F7-other] on the owner's phone's figure, [8E] on a Fold 7's \
figure, [F7] or [F7-other] on another device's figure; also fail: [F7-other] when neither the line nor its label \
says whose. cannot tell: the excerpt gives the figure but not what decides the label (whose device, or whether it \
was read, measured or worked out); never assume the owner's phone for such a figure. A table, list or figure in a \
report says nothing by itself about where it came from: for a figure about hardware or a device (a clock, \
bandwidth, power, temperature, frame rate, timing, capacity, a version a device runs) the excerpt must name the \
device it ran on or the document it was read in, or show the working; when it names none of these, the label \
verdict is cannot tell, never pass and never fail, whatever the label: a hardware figure can come from a document \
(a kernel source, a datasheet), so even [doc] is unshown there, not wrong. The report or note the excerpt comes \
from (the source cell) is only where the line was read, never the origin of its figure: its own tables, lists, plans \
and findings are not documentation. [doc] fits a figure the excerpt says was read in some code or document (a quote \
from it, a release page, a game note, a kernel source, a datasheet, a file of a project's code), and a claim about \
what code or a document itself says or does (a project's code, commits, settings, release notes, calendar, licence) \
shows its origin by its subject. Also cannot \
tell when the excerpt does not hold the line's figure or finding at all, even if the line names a device or source.
one_fact - from the line alone. pass: the line makes one claim: one quantity, finding or state, together with the \
device, conditions, date, source and the figures that belong to that claim (a range, a pair measured together, a \
before and after, a comparison). fail: two or more claims that could each stand as a line of their own (different \
quantities or findings joined together), or a figure without its unit. Never "cannot tell".
faithful - does the line say what the source excerpt says? fail: a figure, unit, device, date, condition or reason \
differs from the excerpt. Leaving out detail is not a fail, and a missing unit is judged under one_fact. cannot \
tell: the excerpt does not hold the figure (silent, cut off, or it only links elsewhere). Silence is never a fail.
chain - compare with the candidate chain lines (the project's current, checked record). The line's device is the \
one its words name; where they name no unit ("a Fold 7"), its label names it: a bare [F7] the owner's phone, \
[F7-other] the unit the line or label names (none named: no particular unit). First decide, for each candidate, \
whether it is about the same thing as the line: the same quantity or state, of the same device, driver, game, \
version and setting, under the same conditions. Only a candidate about the same thing can make a fail. fail: a \
candidate about the same thing says otherwise: \
another figure, or another state (measured against untested, known against unknown, read against unread, published \
against not found, moved or merged). A line with no date of its own states the present, so a candidate that records \
a later state of the same thing makes it fail. A line that says something is untested, unchecked, unknown, unread, \
not found, open, could not be confirmed, the only case, or known only by inference or elimination fails when a \
candidate records it as tested, read, known, found or settled, or gives a second case. A fail stands even when \
another candidate agrees with part of the line. pass: no candidate says otherwise, and either a candidate about the \
same thing agrees (repeating a chain line is a pass) or no candidate gives the line's quantity or state at all, for \
any device: a line the chain does not cover yet passes, even when its candidates share its topic, device, driver \
or source. cannot tell: only when no candidate is about the same thing but at least one gives the same quantity for \
another device (another unit of the same model included), driver, game, version or setting, or a measurement of a \
changing quantity taken at another time or under other conditions: agreement there neither confirms the line nor \
contradicts it.

Reply as: {"items":[{"id":"<id>","label":{"v":"pass","r":"<reason>"},"one_fact":{"v":"...","r":"..."},\
"faithful":{"v":"...","r":"..."},"chain":{"v":"...","r":"..."}}]} with one entry per item, in any order.

Items:
"""

SCHEMA = {   # the reply's shape, as JSON Schema (kit/judge/schemas/reply.schema.json is this, written out)
    "type": "object", "required": ["items"], "additionalProperties": True,
    "properties": {"items": {"type": "array", "items": {
        "type": "object", "required": ["id", *VERDICTS],
        "properties": {"id": {"type": "string"}, **{v: {
            "type": "object", "required": ["v", "r"],
            "properties": {"v": {"enum": list(ANSWERS)}, "r": {"type": "string", "maxLength": REASON_CHARS}}}
            for v in VERDICTS}}}}}}


@dataclass
class Item:
    """One line to grade, with what the judge is given about it."""
    id: str
    data: str
    label: str
    source_text: str
    candidates: List[Dict[str, str]]
    where: str = ""
    source_how: str = ""
    belongs: str = ""
    source_cell: str = ""                                     # the line's own Source cell
    expected: Dict[str, str] = field(default_factory=dict)   # golden items only
    split: str = ""
    kind: str = ""
    fault: str = ""                                           # golden items: the question an item is built to test

    @property
    def digest(self) -> str:
        """Changes when the line, its source excerpt or its candidates change: the line is graded again."""
        blob = json.dumps([self.data, self.label, self.source_cell, self.source_text, self.candidates],
                          ensure_ascii=False)
        return hashlib.sha1(blob.encode("utf-8")).hexdigest()[:12]

    def payload(self) -> Dict:
        return {"id": self.id, "line": self.data, "label": self.label or "-",
                "source": self.source_cell or "-",
                "source_excerpt": self.source_text or "(no source text was available)",
                "candidates": [f"{c['id']} {c['text']}" for c in self.candidates] or ["(none found)"]}


def build_prompt(items: List[Item]) -> str:
    return RULES + json.dumps([i.payload() for i in items], ensure_ascii=False, separators=(",", ":"))


# ── checking a reply ────────────────────────────────────────────────────────

class ReplyError(ValueError):
    def __init__(self, kind: str, message: str):
        super().__init__(message)
        self.kind = kind          # "bad json" or "schema"


def extract_json(text: str) -> Dict:
    """The reply's JSON object: the whole text, else the text inside a code fence, else the outermost braces."""
    text = (text or "").strip()
    tries = [text]
    fence = re.search(r"```(?:json)?\s*(\{.*\})\s*```", text, re.S)
    if fence:
        tries.append(fence.group(1))
    if "{" in text and "}" in text:
        tries.append(text[text.index("{"):text.rindex("}") + 1])
    for t in tries:
        try:
            obj = json.loads(t)
        except ValueError:
            continue
        if isinstance(obj, dict):
            return obj
    raise ReplyError("bad json", "the reply holds no JSON object")


def check_reply(obj: Dict, ids: Iterable[str]) -> Dict[str, Dict[str, Tuple[str, str]]]:
    """{item id: {verdict: (answer, reason)}} for every asked item the reply answers in full; raises ReplyError
    when the reply's shape is wrong or an asked item is missing."""
    want = list(ids)
    items = obj.get("items")
    if not isinstance(items, list):
        raise ReplyError("schema", "no 'items' list")
    out: Dict[str, Dict[str, Tuple[str, str]]] = {}
    for it in items:
        if not isinstance(it, dict) or not isinstance(it.get("id"), str):
            raise ReplyError("schema", "an item without an id")
        if it["id"] not in want:
            continue                                   # an item nobody asked about is ignored
        got = {}
        for v in VERDICTS:
            cell = it.get(v)
            if not isinstance(cell, dict):
                raise ReplyError("schema", f"{it['id']}: no {v}")
            ans = str(cell.get("v", "")).strip().lower().replace("_", " ")
            if ans not in ANSWERS:
                raise ReplyError("schema", f"{it['id']}: {v} is {cell.get('v')!r}")
            reason = cell.get("r", "")
            if not isinstance(reason, str):
                raise ReplyError("schema", f"{it['id']}: {v} has no reason")
            got[v] = (ans, scrub(reason)[:REASON_CHARS])
        out[it["id"]] = got
    missing = [i for i in want if i not in out]
    if missing:
        raise ReplyError("schema", "no answer for " + ", ".join(missing))
    return out


# ── privacy ─────────────────────────────────────────────────────────────────

_SECRET = re.compile(r"\b(gh[pousr]_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}|Bearer\s+\S+)")
# As prep.PRIVATE has it: a path starts after a space, a quote or a bracket (so /data/local/tmp/f7probe and a web
# address's /home/ stay), and of /tmp only a session's /tmp/claude scratch path is private (a program's /tmp file is
# a fact)
_PATH = re.compile(r"(?<![\w./-])(/home/[^\s'\"]+|/root/[^\s'\"]+|/tmp/claude[^\s'\"]*|/Users/[^\s'\"]+|"
                   r"[A-Z]:\\\\[^\s'\"]+)")
# not a HIDL name (thermal@2.0::IThermal) or a driver string (V@0800.72): the domain ends in letters
_MAIL = PRIVATE["e-mail address"]


def scrub(text: str) -> str:
    """Take tokens, home and session scratch paths and e-mail addresses out of text before it is logged; a fact
    that only looks like one (a HIDL name, a driver string, /data/local/tmp) stays."""
    text = _SECRET.sub("[token]", str(text))
    text = _PATH.sub(lambda m: "[path]/" + m.group(1).rstrip("/").rsplit("/", 1)[-1], text)
    return _MAIL.sub("[address]", text)


# ── the backends ────────────────────────────────────────────────────────────

@dataclass
class Reply:
    text: str = ""
    ok: bool = True
    error: str = ""               # timeout, rate limit, quota, http, cli, empty
    message: str = ""
    status: Optional[int] = None
    model: str = ""
    input_tokens: int = 0
    output_tokens: int = 0
    cache_read_tokens: int = 0
    credits: float = 0.0          # AI credits as the service reports them (nano-AIU / 1e9)
    latency_ms: int = 0
    retry_after: Optional[float] = None
    quota: Dict = field(default_factory=dict)
    profile: str = ""
    shape: Dict = field(default_factory=dict)   # the event stream's types and field names, never its values


def _keys(obj, depth: int = 0):
    """The field names of a nested object (for the call log: what the CLI reports, with no values)."""
    if not isinstance(obj, dict) or depth > 3:
        return type(obj).__name__
    return {k: _keys(v, depth + 1) for k, v in list(obj.items())[:20]}


def _token_fields(obj, out: Optional[Dict[str, int]] = None) -> Dict[str, int]:
    """Sum the token counts anywhere in a nested object: keys like inputTokens, prompt_tokens, outputTokens,
    completionTokens, cacheReadTokens."""
    out = out if out is not None else {}
    if isinstance(obj, dict):
        for k, v in obj.items():
            low = k.lower().replace("_", "")
            if isinstance(v, (int, float)) and "token" in low:
                kind = ("cache" if "cache" in low else "input" if ("input" in low or "prompt" in low)
                        else "output" if ("output" in low or "completion" in low) else "")
                if kind and not ("cache" in low and "write" in low):
                    out[kind] = out.get(kind, 0) + int(v)
            else:
                _token_fields(v, out)
    elif isinstance(obj, list):
        for v in obj:
            _token_fields(v, out)
    return out


# The service's answer to a model name it does not offer (Copilot CLI 1.0.121, 5 Dec 2026: "Execution failed: Model
# "gpt-6-luna" is not available."; the names in its usage records are not all names it takes)
MODEL_GONE = re.compile(r'Model "([^"]+)" is not available')


class FakeBackend:
    """For the tests: answers from a function of the prompt's items, or from a list of canned replies."""

    def __init__(self, answer: Optional[Callable[[List[Dict]], object]] = None, replies: Optional[List] = None,
                 model: str = "fake", tokens_per_char: float = 0.25):
        self.answer, self.replies, self.model, self.tpc = answer, list(replies or []), model, tokens_per_char
        self.prompts: List[str] = []

    def call(self, prompt: str, timeout: float) -> Reply:
        self.prompts.append(prompt)
        if self.replies:
            r = self.replies.pop(0)
            if isinstance(r, Reply):
                return r
            text = r if isinstance(r, str) else json.dumps(r)
        else:
            items = json.loads(prompt[len(RULES):])
            text = json.dumps(self.answer(items))
        return Reply(text=text, model=self.model, input_tokens=int(len(prompt) * self.tpc),
                     output_tokens=int(len(text) * self.tpc), latency_ms=5, credits=0.0)


class CopilotCLI:
    """Copilot CLI in programmatic mode (`copilot -p PROMPT`), its JSON event stream parsed for the answer, the
    tokens, the model and the credits. It runs in an empty folder, so no repository instructions are loaded and no
    file can be read. The first profile that the installed CLI accepts is kept for the run."""

    PROFILES = (
        ("json", ["--output-format", "json", "--no-ask-user", "--no-auto-update"]),
        ("plain", ["-s", "--no-ask-user"]),
        ("bare", ["-s"]),
    )

    def __init__(self, model: str = DEFAULT_MODEL, exe: str = "copilot", effort: str = ""):
        self.model, self.exe = model, exe
        self.effort = effort              # --reasoning-effort (none to max); empty: the service's default
        self.effort_dropped = ""          # why the CLI's own refusal took it off, if it did
        self.profile_index = 0
        self.workdir = tempfile.mkdtemp(prefix="judge-")

    @property
    def requested_model(self) -> str:
        """The model this backend asks for (a second reading's can differ from the run's): its calls are priced
        by it."""
        return self.model or "auto"

    def _args(self, prompt: str) -> List[str]:
        name, extra = self.PROFILES[self.profile_index]
        args = [self.exe, "-p", prompt, *extra]
        if self.model and self.model != "auto":
            args += ["--model", self.model]
        if self.effort:
            args += ["--reasoning-effort", self.effort]
        return args

    def call(self, prompt: str, timeout: float) -> Reply:
        env = dict(os.environ, COPILOT_AUTO_UPDATE="false", NO_COLOR="1")
        while True:
            start = time.monotonic()
            try:
                proc = subprocess.run(self._args(prompt), cwd=self.workdir, env=env, capture_output=True,
                                      text=True, timeout=timeout)
            except subprocess.TimeoutExpired:
                return Reply(ok=False, error="timeout", message=f"no reply in {timeout:.0f} s",
                             latency_ms=int(timeout * 1000), profile=self.PROFILES[self.profile_index][0])
            except FileNotFoundError:
                return Reply(ok=False, error="cli", message="the copilot command is not installed")
            took = int((time.monotonic() - start) * 1000)
            err = proc.stderr or ""
            if proc.returncode != 0 and self.effort and re.search(r"reasoning.effort", err, re.I):
                self.effort_dropped = scrub(err.strip().splitlines()[-1])[:200] if err.strip() else "refused"
                self.effort = ""                # this CLI or model does not take it: run on the service's default
                continue
            if proc.returncode != 0 and re.search(r"unknown (option|argument)|unrecognized|invalid option", err, re.I) \
                    and self.profile_index + 1 < len(self.PROFILES):
                self.profile_index += 1                 # this CLI does not take a flag: try the next profile
                continue
            reply = parse_events(proc.stdout, self.PROFILES[self.profile_index][0] == "json")
            reply.latency_ms = reply.latency_ms or took
            reply.profile = self.PROFILES[self.profile_index][0]
            if proc.returncode != 0 and reply.ok:
                reply.ok, reply.error = False, reply.error or ("empty" if not reply.text.strip() else "cli")
                reply.message = reply.message or scrub(err.strip().splitlines()[-1] if err.strip() else
                                                       f"exit code {proc.returncode}")[:300]
            if reply.ok and not reply.text.strip():
                reply.ok, reply.error, reply.message = False, "empty", "an empty reply"
            return reply


def parse_events(stdout: str, json_mode: bool = True) -> Reply:
    """Copilot CLI's JSON event stream (one event a line) as a Reply; plain text when no event parses."""
    r = Reply()
    events = []
    for line in (stdout or "").splitlines():
        line = line.strip()
        if not line.startswith("{"):
            continue
        try:
            ev = json.loads(line)
        except ValueError:
            continue
        if isinstance(ev, dict) and isinstance(ev.get("type"), str):
            events.append(ev)
    if not json_mode or not events:
        r.text = (stdout or "").strip()
        return r
    texts, nano, duration = [], 0, 0
    call_in = call_out = call_cache = 0
    end_tokens: Dict[str, int] = {}
    usage_seen = any(ev["type"] == "assistant.usage" for ev in events)
    r.shape = {"events": sorted({ev["type"] for ev in events})}
    for ev in events:
        kind, data = ev["type"], ev.get("data") or {}
        if kind == "assistant.message" and isinstance(data.get("content"), str) and data["content"].strip():
            texts.append(data["content"])
        elif kind == "assistant.usage":
            r.model = data.get("model") or r.model
            r.input_tokens += int(data.get("inputTokens") or 0)
            r.output_tokens += int(data.get("outputTokens") or 0)
            r.cache_read_tokens += int(data.get("cacheReadTokens") or 0)
            duration += int(data.get("duration") or 0)
            snaps = data.get("quotaSnapshots") or {}
            if isinstance(snaps, dict):
                r.quota = {k: {f: v for f, v in s.items() if isinstance(v, (int, float, bool)) or f.lower().endswith("date")}
                           for k, s in snaps.items() if isinstance(s, dict)}
        elif kind == "session.usage_checkpoint":
            nano = max(nano, int(data.get("totalNanoAiu") or 0))
            r.shape.setdefault(kind, _keys(data))
        elif kind in ("model.call_finished", "model.call_final_result", "result"):
            # where this CLI version puts its token counts (assistant.usage and session.shutdown are not emitted)
            r.shape.setdefault(kind, _keys(data))
            found = _token_fields(data)
            if kind == "model.call_finished" and not usage_seen:
                call_in += found.get("input", 0)
                call_out += found.get("output", 0)
                call_cache += found.get("cache", 0)
            elif kind != "model.call_finished":
                end_tokens = end_tokens or found
            m = data.get("model") if isinstance(data, dict) else None
            if isinstance(m, str) and m and m != "auto":
                r.model = m                  # the model that answered (model.call_final_result)
        elif kind in ("session.model_change", "session.auto_mode_resolved"):
            r.shape.setdefault(kind, _keys(data))
            for f in ("chosenModel", "newModel", "model"):
                v = data.get(f)
                if isinstance(v, str) and v and (v != "auto" or not r.model):
                    if not (r.model and r.model != "auto" and kind == "session.model_change"):
                        r.model = v
                    break
        elif kind == "session.shutdown":
            metrics = data.get("modelMetrics") or {}
            if isinstance(metrics, dict) and metrics and not r.model:
                r.model = next(iter(metrics))
            if not r.input_tokens and isinstance(metrics, dict):
                found = _token_fields(metrics)
                r.input_tokens = found.get("input", 0)
                r.output_tokens = found.get("output", 0)
                r.cache_read_tokens = r.cache_read_tokens or found.get("cache", 0)
            r.shape["shutdown"] = _keys(data)
            if data.get("shutdownType") == "error" and not r.error:
                r.ok, r.error, r.message = False, "cli", scrub(str(data.get("errorReason", "")))[:300]
        elif kind == "session.error":
            et = str(data.get("errorType", "")).lower()
            r.ok, r.status = False, data.get("statusCode")
            r.error = ("rate limit" if "rate" in et or r.status == 429 else "quota" if "quota" in et or r.status == 402
                       else "http" if r.status else et or "cli")
            r.message = scrub(str(data.get("message", "")))[:300]
            m = re.search(r"(?:retry|try again)[^0-9]{0,20}(\d+)\s*(s|sec|second|m|min|minute)", r.message, re.I)
            if m:
                r.retry_after = float(m.group(1)) * (60 if m.group(2).lower().startswith("m") else 1)
    if not r.input_tokens and not r.output_tokens:
        r.input_tokens = call_in or end_tokens.get("input", 0)
        r.output_tokens = call_out or end_tokens.get("output", 0)
        r.cache_read_tokens = r.cache_read_tokens or call_cache or end_tokens.get("cache", 0)
    r.text = texts[-1] if texts else ""
    r.credits = nano / 1e9
    r.latency_ms = duration
    return r


# ── budget ──────────────────────────────────────────────────────────────────

@dataclass
class Budget:
    minutes: float = 25.0
    calls: int = 400
    tokens: int = 1_500_000
    credits: float = 40.0
    started: float = field(default_factory=time.monotonic)
    used_calls: int = 0
    used_tokens: int = 0                 # as the service reports them (Copilot CLI reports none)
    used_credits: float = 0.0
    est_tokens: int = 0                  # reported, else a quarter of the characters sent and received
    meter: Optional["observe.Meter"] = None   # the running job's projection, checked after every request

    def spend(self, reply: Reply, prompt_chars: int = 0) -> int:
        """Count one request; returns its tokens (reported, else estimated)."""
        self.used_calls += 1
        reported = reply.input_tokens + reply.output_tokens
        self.used_tokens += reported
        est = reported or (prompt_chars + len(reply.text or "")) // 4
        self.est_tokens += est
        self.used_credits += reply.credits
        return est

    def job(self) -> str:
        return self.meter.job.key if self.meter is not None and self.meter.job is not None else ""

    def charged(self, rec: Dict) -> None:
        """After a request is logged: count it against its job, and stop the job (Overrun) if it went over its
        projection."""
        if self.meter is not None:
            self.meter.charge(rec)
            self.meter.check()

    def left(self, clock: Callable[[], float] = time.monotonic) -> str:
        """'' while there is budget, else what ran out."""
        if self.used_calls >= self.calls:
            return "calls"
        if max(self.used_tokens, self.est_tokens) >= self.tokens:
            return "tokens"
        if self.used_credits >= self.credits:
            return "credits"
        if (clock() - self.started) / 60 >= self.minutes:
            return "minutes"
        return ""

    def as_dict(self) -> Dict:
        return {"minutes": self.minutes, "calls": self.calls, "tokens": self.tokens, "credits": self.credits,
                "used_minutes": round((time.monotonic() - self.started) / 60, 2), "used_calls": self.used_calls,
                "used_tokens": self.used_tokens, "est_tokens": self.est_tokens,
                "used_credits": round(self.used_credits, 4)}


# ── the log ─────────────────────────────────────────────────────────────────

class Log:
    def __init__(self, root: Path, run_id: str, model: str, prompt_version: str = PROMPT_VERSION):
        self.dir = root / JUDGE_DIR
        self.dir.mkdir(parents=True, exist_ok=True)
        self.run_id, self.model, self.prompt_version = run_id, model, prompt_version
        # the stager and the judge share a run id: number the requests on from the run's last one
        self.n_calls = max((c.get("call") or 0 for c in self.read("calls") if c.get("run") == run_id), default=0)

    def append(self, name: str, record: Dict) -> None:
        with open(self.dir / LOGS[name], "a", encoding="utf-8") as fh:
            fh.write(json.dumps(record, ensure_ascii=False, sort_keys=False) + "\n")

    def read(self, name: str) -> List[Dict]:
        path = self.dir / LOGS[name]
        if not path.is_file():
            return []
        out = []
        for line in path.read_text(encoding="utf-8").splitlines():
            try:
                out.append(json.loads(line))
            except ValueError:
                continue
        return out

    def runs(self) -> List[Dict]:
        path = self.dir / LOGS["runs"]
        return json.loads(path.read_text(encoding="utf-8"))["runs"] if path.is_file() else []

    def save_run(self, record: Dict) -> None:
        """One record per run and mode: the stager's and the judge's records of one workflow run both stay."""
        runs = [r for r in self.runs() if (r.get("run"), r.get("mode")) != (record["run"], record.get("mode"))]
        runs.append(record)
        (self.dir / LOGS["runs"]).write_text(json.dumps({"runs": runs}, indent=1, ensure_ascii=False) + "\n",
                                             encoding="utf-8")


def spent_in_run(root: Path, run_id: str, mode: str) -> float:
    """The credits the other modes of this workflow run have spent, from runs.json: the stager saves its record
    (mode "stage") before the judge starts, so the judge may spend only what the run has left."""
    path = root / JUDGE_DIR / LOGS["runs"]
    runs = json.loads(path.read_text(encoding="utf-8"))["runs"] if path.is_file() else []
    return sum(float((r.get("budget") or {}).get("used_credits") or 0) for r in runs
               if r.get("run") == run_id and r.get("mode") != mode)


def now() -> str:
    return time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())


# ── grading ─────────────────────────────────────────────────────────────────

@dataclass
class Settings:
    batch: int = 5
    timeout: float = 180.0
    backoff: Tuple[float, ...] = (30.0, 90.0)
    variant: str = "b5"
    sleep: Callable[[float], None] = time.sleep


def grade(items: List[Item], backend, log: Log, budget: Budget, s: Settings, kind: str,
          on_done: Optional[Callable[[Item, Dict[str, Tuple[str, str]], Dict], None]] = None) -> Dict[str, Dict]:
    """Grade items in batches. Returns {item id: {verdict: (answer, reason)}}; an item that gets no valid answer
    after one retry, or whose call timed out, is "cannot tell" on all four, with the error as the reason. Raises
    Stop when the budget or the quota runs out (what is done is already logged)."""
    results: Dict[str, Dict] = {}
    for start in range(0, len(items), s.batch):
        batch = items[start:start + s.batch]
        out, meta = call_batch(batch, backend, log, budget, s, kind)
        for it in batch:
            got = out.get(it.id)
            if got is None:
                why = meta.get("error") or "no valid answer"
                got = {v: (UNSURE, f"not graded: {why}") for v in VERDICTS}
            results[it.id] = got
            if on_done:
                on_done(it, got, meta)
    return results


def grade_final(items: List[Item], backend, log: Log, budget: Budget, s: Settings, kind: str,
                on_done: Optional[Callable[[Item, Dict[str, Tuple[str, str]], Dict], None]] = None,
                second=None) -> Dict[str, Dict]:
    """The final verdicts: each item graded once; every item with a pass graded a second time (by `second`, a
    pinned model if the config names one, in reverse order); then the script checks (linechecks.py). A pass needs
    two passes and no script doubt. Works in chunks, so a budget stop loses at most one chunk."""
    second = second or backend
    results: Dict[str, Dict] = {}
    step = max(1, s.batch) * 4
    for start in range(0, len(items), step):
        part = items[start:start + step]
        meta1: Dict[str, Dict] = {}
        meta2: Dict[str, Dict] = {}
        first = grade(part, backend, log, budget, s, kind, on_done=lambda it, got, m: meta1.__setitem__(it.id, m))
        need = [it for it in part if any(first[it.id][v][0] == PASS for v in VERDICTS)]
        sec = grade(list(reversed(need)), second, log, budget, s, kind + " (second opinion)",
                    on_done=lambda it, got, m: meta2.__setitem__(it.id, m)) if need else {}
        for it in part:
            checks = linechecks.check(it.data, it.label, it.source_text, it.candidates)
            final, detail = {}, {}
            for v in VERDICTS:
                a, r, how = linechecks.combine(first[it.id][v], sec.get(it.id, {}).get(v), checks[v])
                final[v] = (a, r)
                detail[v] = {"first": first[it.id][v][0], "second": sec.get(it.id, {}).get(v, (None,))[0],
                             "script": checks[v][0], "script_reason": checks[v][1], "how": how}
            results[it.id] = final
            if on_done:
                m1, m2 = meta1.get(it.id, {}), meta2.get(it.id, {})
                on_done(it, final, {"model": m1.get("model") or m2.get("model"),
                                    "second_model": m2.get("model", ""),
                                    "error": m1.get("error") or m2.get("error") or "",
                                    "tokens_in": m1.get("tokens_in", 0) + m2.get("tokens_in", 0),
                                    "tokens_out": m1.get("tokens_out", 0) + m2.get("tokens_out", 0),
                                    "latency_ms": (m1.get("latency_ms") or 0) + (m2.get("latency_ms") or 0),
                                    "detail": detail})
        if budget.meter is not None:
            budget.meter.advance(len(part))
    return results


def planned_calls(items: List[Item], batch: int) -> List[Tuple[int, int]]:
    """(prompt characters, items) of every request grade_final may make for these items, in its order: each chunk
    graded once, then once more in reverse (the upper bound: every item with a pass gets a second reading, and
    nearly every item has one)."""
    out: List[Tuple[int, int]] = []
    b = max(1, batch)
    for start in range(0, len(items), b * 4):
        part = items[start:start + b * 4]
        for order in (part, list(reversed(part))):
            for k in range(0, len(order), b):
                chunk = order[k:k + b]
                out.append((len(build_prompt(chunk)), len(chunk)))
    return out


def call_batch(batch: List[Item], backend, log: Log, budget: Budget, s: Settings, kind: str) -> Tuple[Dict, Dict]:
    """One request (and its one retry on a bad or incomplete reply; back-off on a rate limit)."""
    ids = [i.id for i in batch]
    prompt = build_prompt(batch)
    sha = hashlib.sha1(prompt.encode("utf-8")).hexdigest()[:12]
    answers: Dict[str, Dict] = {}
    meta: Dict = {"error": "", "tokens_in": 0, "tokens_out": 0, "latency_ms": 0, "model": "", "credits": 0.0,
                  "calls": 0}
    retries, waits = 0, 0
    want = list(ids)
    while True:
        why = budget.left()
        if why:
            raise Stop(f"budget: {why}")
        reply = backend.call(prompt, s.timeout)
        est = budget.spend(reply, len(prompt))
        log.n_calls += 1
        meta["calls"] += 1
        meta["tokens_in"] += reply.input_tokens
        meta["tokens_out"] += reply.output_tokens
        meta["latency_ms"] += reply.latency_ms
        meta["credits"] += reply.credits
        meta["model"] = reply.model or meta["model"]
        status, problem = "ok", ""
        if not reply.ok:
            status, problem = reply.error or "error", reply.message
        else:
            try:
                got = check_reply(extract_json(reply.text), want)
                answers.update(got)
            except ReplyError as e:
                status, problem = e.kind, str(e)
                # keep whatever items the reply did answer in full
                try:
                    obj = extract_json(reply.text)
                    for it in obj.get("items", []) if isinstance(obj.get("items"), list) else []:
                        try:
                            answers.update(check_reply({"items": [it]}, [it.get("id")]))
                        except (ReplyError, AttributeError):
                            pass
                except ReplyError:
                    pass
        rec = {"run": log.run_id, "call": log.n_calls, "at": now(), "kind": kind, "job": budget.job(),
               "prompt_version": log.prompt_version, "variant": s.variant, "prompt_sha1": sha,
               "prompt_chars": len(prompt), "reply_chars": len(reply.text or ""), "items": ids, "status": status,
               "retry": retries, "model": reply.model or "",
               "requested_model": getattr(backend, "requested_model", "") or log.model,
               "input_tokens": reply.input_tokens, "output_tokens": reply.output_tokens, "est_tokens": est,
               "cache_read_tokens": reply.cache_read_tokens, "credits": round(reply.credits, 5),
               "latency_ms": reply.latency_ms, "profile": reply.profile,
               "stream": reply.shape if log.n_calls == 1 else None,
               "rate_limit": {"retry_after": reply.retry_after, "quota": reply.quota} if
               (reply.retry_after or reply.quota) else None}
        log.append("calls", rec)
        budget.charged(rec)          # the job's projection: an Overrun here stops the job at once
        if status == "ok":
            return answers, meta
        if status in ("rate limit",) and waits < len(s.backoff):
            wait = reply.retry_after or s.backoff[waits]
            log.append("errors", {"run": log.run_id, "at": now(), "kind": status, "call": log.n_calls,
                                  "items": ids, "message": problem, "done": f"waited {wait:.0f} s, then retried"})
            waits += 1
            s.sleep(wait)
            continue
        if status in ("rate limit", "quota"):
            log.append("errors", {"run": log.run_id, "at": now(), "kind": status, "call": log.n_calls,
                                  "items": ids, "message": problem, "done": "stopped the run; the next run resumes"})
            raise Stop(status)
        gone = MODEL_GONE.search(problem or "")
        if gone:                     # every request would fail the same way: stop at the first
            log.append("errors", {"run": log.run_id, "at": now(), "kind": "model", "call": log.n_calls,
                                  "items": ids, "message": problem,
                                  "done": "stopped the run: the service does not offer this model by that name"})
            raise Stop(f"the model {gone.group(1)} is not available")
        if status == "timeout":
            log.append("errors", {"run": log.run_id, "at": now(), "kind": "timeout", "call": log.n_calls,
                                  "items": ids, "message": problem,
                                  "done": "the batch's lines are 'cannot tell' and are graded again next run"})
            meta["error"] = "timeout"
            return answers, meta
        want = [i for i in ids if i not in answers]
        if retries >= 1 or not want:
            log.append("errors", {"run": log.run_id, "at": now(), "kind": status, "call": log.n_calls,
                                  "items": want, "message": problem,
                                  "done": "after one retry: 'cannot tell', graded again next run"})
            meta["error"] = status
            return answers, meta
        log.append("errors", {"run": log.run_id, "at": now(), "kind": status, "call": log.n_calls, "items": want,
                              "message": problem, "done": "retried once"})
        retries += 1
        prompt = build_prompt([i for i in batch if i.id in want])


# ── the golden set and the gate ─────────────────────────────────────────────

def load_golden(root: Path) -> List[Item]:
    g = json.loads((root / GOLDEN).read_text(encoding="utf-8"))
    out = []
    for it in g["items"]:
        out.append(Item(id=it["id"], data=it["line"]["data"], label=it["line"]["label"],
                        source_text=it["source"]["text"], candidates=it["candidates"],
                        where=it["source"]["file"], source_how=it["source"]["excerpt"],
                        belongs=it["line"].get("belongs", ""), source_cell=it["line"].get("source", ""),
                        expected={v: it["expected"][v]["verdict"] for v in VERDICTS},
                        split=it["split"], kind=it["kind"], fault=it.get("fault") or ""))
    return out


def score(golden: List[Item], results: Dict[str, Dict]) -> Dict:
    """Agreement per split and verdict; a 'cannot tell' where pass or fail is right is a miss, and so is the
    reverse. 'cannot_tell' is the agreement on the items whose right answer is 'cannot tell'."""
    out: Dict = {}
    for split in ("test", "train", "all"):
        chosen = [g for g in golden if split == "all" or g.split == split]
        per = {}
        for v in VERDICTS:
            hits = [results.get(g.id, {}).get(v, (None,))[0] == g.expected[v] for g in chosen]
            unsure = [results.get(g.id, {}).get(v, (None,))[0] == UNSURE for g in chosen if g.expected[v] == UNSURE]
            passes = [g for g in chosen if results.get(g.id, {}).get(v, (None,))[0] == PASS]
            false_pass = [g.id for g in passes if g.expected[v] != PASS]
            per[v] = {"agree": round(sum(hits) / len(hits), 4) if hits else None, "n": len(hits),
                      "cannot_tell_agree": round(sum(unsure) / len(unsure), 4) if unsure else None,
                      "cannot_tell_n": len(unsure),
                      "pass_precision": round(1 - len(false_pass) / len(passes), 4) if passes else None,
                      "passes": len(passes), "false_passes": false_pass}
        out[split] = per
    # the gate: agreement and, for what reaches the owner as "pass", precision
    out["gate"] = all((out["test"][v]["agree"] or 0) >= GATE and
                      (out["test"][v]["pass_precision"] is None or out["test"][v]["pass_precision"] >= PASS_PRECISION)
                      for v in VERDICTS)
    out["misses"] = [{"id": g.id, "split": g.split, "verdict": v, "expected": g.expected[v],
                      "got": results.get(g.id, {}).get(v, (None, ""))[0],
                      "reason": results.get(g.id, {}).get(v, (None, ""))[1]}
                     for g in golden for v in VERDICTS
                     if results.get(g.id, {}).get(v, (None,))[0] != g.expected[v]]
    return out


# ── the staged lines ────────────────────────────────────────────────────────

STAGED_ID = re.compile(r"^[A-Z]{1,3}D\d+$")       # staged data lines only: RD1, MD13, PD4
SKIP_FILES = ("CHAIN-INDEX.md", "AUDIT.md")
STOP = set("""about above after again against also among another around because been before being below between
both cannot could does doing down during each from further have having here into itself just more most must never
only other ours over same should since some such than that their them then there these they this those through
under until very were what when where which while will with within would your the and for are but not with was""".split())


def figures(text: str) -> List[str]:
    return re.findall(r"\d[\d,.]*\d|\d", text)


def keywords(text: str) -> List[str]:
    words = re.findall(r"[A-Za-z][A-Za-z0-9_.+-]{3,}", text)
    return [w.lower().strip(".") for w in words if w.lower() not in STOP]


def best_section(lines: List[str], text: str) -> Tuple[List[str], str]:
    """The section of a file whose words and figures overlap the line most: for a source cell that names a file
    but no section."""
    heads = headings(lines)
    if not heads:
        return lines, "the whole file"
    want_f, want_w = set(figures(text)), set(keywords(text))
    best, best_score = None, -1
    for k, (n, level, title) in enumerate(heads):
        end = next((m for m, l2, _ in heads[k + 1:] if l2 <= level), len(lines))
        body = "\n".join(lines[n:end])
        sc = 3 * len(want_f & set(figures(body))) + len(want_w & set(keywords(body)))
        if sc > best_score:
            best, best_score = (n, end, title), sc
    n, end, title = best
    return lines[n:end], f"the section that best matches the line: \"{title}\""


def window(text: str, line: str, limit: int = EXCERPT_CHARS) -> Tuple[str, bool]:
    """At most `limit` characters of a section, around the lines that hold the staged line's figures."""
    if len(text) <= limit:
        return text, False
    rows = text.splitlines()
    want = set(figures(line)) | set(keywords(line))
    scores = [len(want & (set(figures(r)) | set(keywords(r)))) for r in rows]
    centre = max(range(len(rows)), key=lambda k: scores[k]) if rows else 0
    out, a, b = [rows[0]] if rows else [], centre, centre
    size = len(out[0]) if out else 0
    while (a > 1 or b < len(rows) - 1) and size < limit:
        if b < len(rows) - 1:
            b += 1
            size += len(rows[b]) + 1
        if a > 1 and size < limit:
            a -= 1
            size += len(rows[a]) + 1
    body = rows[max(a, 1):b + 1]
    cut = "\n".join(out + (["[...]"] if a > 1 else []) + body + (["[...]"] if b < len(rows) - 1 else []))
    return cut[:limit], True


def best_lines(rows: List[str], line: str, extra: List[str], limit: int) -> str:
    """For a log or a table: its first line, then the lines that share most with the staged line, in file order,
    each with its line number."""
    want = set(figures(line)) | set(keywords(line))
    scores = []
    for k, r in enumerate(rows):
        toks = set(figures(r)) | set(keywords(r))
        sc = len(want & toks) + sum(3 for e in extra if e and e in r)
        scores.append((sc, k))
    keep = sorted(k for sc, k in sorted(scores, key=lambda x: -x[0])[:30] if sc > 0)
    out, size = [f"1: {rows[0]}"] if rows else [], 0
    for k in keep:
        if k == 0:
            continue
        s = f"{k + 1}: {rows[k]}"
        if size + len(s) > limit:
            break
        out.append(s)
        size += len(s) + 1
    return "\n".join(out)


LINE_REF = re.compile(r"\blines? (\d[\d, –-]*\d|\d)")
SHORT_KEY = re.compile(r"\*\*([A-Za-z][\w /]{0,12}?)\*\* = (?:`([^`]+)`|\[[^\]]*\]\(([^)]+)\))")
_KEYS: Dict[Path, Dict[str, str]] = {}


def short_names(path: Path) -> Dict[str, str]:
    """A staged file's key of short source names ("**A** = `research/.../run-a.log`"), as {name: path}; a path
    that starts with "…/" is in the folder of the key's first full path."""
    if path not in _KEYS:
        found: Dict[str, str] = {}
        base = ""
        for name, tick, link in SHORT_KEY.findall(path.read_text(encoding="utf-8")):
            target = tick or link
            if target.startswith("…/") and base:
                target = base + target[1:]
            elif "/" in target:
                base = target.rsplit("/", 1)[0]
            for n in name.split("/"):
                found[n.strip()] = target
        _KEYS[path] = found
    return _KEYS[path]


def locate(root: Path, staged_file: Path, target: str) -> Optional[Path]:
    """A file a source cell names: beside the staged file, from the root, or (when unique) anywhere in the
    repository's research, kit and chain-inbox folders with that ending."""
    target = target.split("#")[0].strip()
    if not target or "://" in target:
        return None
    for base in (staged_file.parent, root):
        p = (base / target).resolve()
        if p.is_file():
            return p
    tail = target.replace("…", "*").lstrip("./")
    hits = []
    for top in ("research", "kit", "chain-inbox", "expert"):
        hits += [p for p in (root / top).rglob("*") if p.is_file() and posix(p).endswith(tail)] if "*" not in tail \
            else list((root / top).rglob(tail))
    return hits[0].resolve() if len(hits) == 1 else None


def line_numbers(spec: str) -> List[int]:
    out: List[int] = []
    for part in re.split(r",\s*", spec):
        m = re.match(r"(\d+)\s*[–-]\s*(\d+)", part)
        if m:
            a, b = int(m.group(1)), int(m.group(2))
            out += list(range(a, min(b, a + 40) + 1))
        elif part.strip().isdigit():
            out.append(int(part))
    return out


def excerpt_of(root: Path, path: Path, part: str, number: str, heading: str, line: str, limit: int) -> Tuple[str, str]:
    rel = posix(path.relative_to(root.resolve()))
    rows = path.read_text(encoding="utf-8", errors="replace").splitlines()
    refs = []
    for spec in LINE_REF.findall(part):
        refs += line_numbers(spec)
    if refs:
        keep = sorted({k for n in refs for k in range(n - 2, n + 3) if 1 <= k <= len(rows)})
        text = "\n".join(f"{k}: {rows[k - 1]}" for k in keep)
        return text[:limit], f"{rel}, lines {', '.join(str(n) for n in refs[:8])} (with two lines either side)"
    if path.suffix == ".md":
        quoted = re.search(r"[\"“]([^\"”]{3,80})[\"”]", part)
        heading = heading or (quoted.group(1) if quoted else "")
        number = number or (re.search(r"(?:section|§)\s*([0-9][0-9.]*)", part) or [None, ""])[1]
        body = section_lines(path, number, heading) if (number or heading) else []
        how = f"{rel}, section {number}" if number else (f"{rel}, \"{heading}\"" if heading else "")
        if not body:
            body, how = best_section(rows, line)
            how = f"{rel}, {how}"
        text, cut = window("\n".join(body).strip(), line, limit)
        return text, how + ("; cut to the lines around the figure" if cut else "")
    extra = re.findall(r"\b[A-Z]{1,3}\d+\b|\d\d:\d\d(?::\d\d)?", part)
    return best_lines(rows, line, extra, limit), f"{rel}: the lines that share most with the line"


GH_URL = re.compile(r"https://github\.com/([\w.-]+)/([\w.-]+)(?:/(releases/tag|pull|commit|issues)/([^\s)#?]+))?/?")
_FETCHED: Dict[str, Tuple[str, str]] = {}


def fetch_outside(url: str, timeout: float = 20.0) -> Tuple[str, str]:
    """(text, how) for an outside address, read on the runner when JUDGE_FETCH=1: GitHub's API for a repository,
    release, pull request or commit (with its date), else the page as plain text. ('', why) when it cannot be read."""
    if url in _FETCHED:
        return _FETCHED[url]
    import urllib.error
    import urllib.request
    m = GH_URL.match(url)
    headers = {"User-Agent": "chain-judge", "Accept": "application/vnd.github+json"}
    token = os.environ.get("GITHUB_TOKEN")
    if m and token:
        headers["Authorization"] = f"Bearer {token}"
    if m:
        owner, repo, kind, ref = m.groups()
        api = f"https://api.github.com/repos/{owner}/{repo}"
        api += {"releases/tag": f"/releases/tags/{ref}", "pull": f"/pulls/{ref}", "commit": f"/commits/{ref}",
                "issues": f"/issues/{ref}"}.get(kind or "", "")
    else:
        api = url
    try:
        with urllib.request.urlopen(urllib.request.Request(api, headers=headers), timeout=timeout) as resp:
            body = resp.read(400_000).decode("utf-8", errors="replace")
    except urllib.error.HTTPError as e:
        out = (f"{api} answered HTTP {e.code}", f"read at the source on {now()[:10]}: HTTP {e.code}")
        _FETCHED[url] = out
        return out
    except (urllib.error.URLError, OSError, ValueError) as e:
        out = ("", f"the address could not be read ({type(e).__name__})")
        _FETCHED[url] = out
        return out
    if m:
        try:
            d = json.loads(body)
        except ValueError:
            d = {}
        keep = ("full_name", "html_url", "archived", "disabled", "pushed_at", "updated_at", "default_branch",
                "tag_name", "name", "published_at", "prerelease", "draft", "title", "state", "merged_at",
                "closed_at", "created_at")
        facts = {k: d.get(k) for k in keep if k in d}
        if "commit" in d and isinstance(d["commit"], dict):
            facts["commit_date"] = (d["commit"].get("committer") or {}).get("date")
            facts["message"] = (d["commit"].get("message") or "")[:600]
        if d.get("body"):
            facts["body"] = d["body"][:1500]
        text = json.dumps(facts, ensure_ascii=False)
    else:
        text = re.sub(r"(?s)<(script|style).*?</\1>", " ", body)
        text = re.sub(r"<[^>]+>", " ", text)
        text = re.sub(r"\s+", " ", text).strip()[:EXCERPT_CHARS]
    out = (scrub(text), f"read at the source on {now()[:10]} ({'GitHub API' if m else 'the page'})")
    _FETCHED[url] = out
    return out


def resolve_source(root: Path, staged_file: Path, cell: str, line: str, previous: str = "") -> Tuple[str, str, str]:
    """(excerpt, how it was chosen, the files as the repository names them) for a staged line's Source cell. A cell
    may name several sources, separated by semicolons; each gets its share of the excerpt."""
    keys = short_names(staged_file)
    found: List[Tuple[Path, str, str, str]] = []          # (file, the cell's part, section number, heading)
    for part in [p.strip() for p in cell.split(";") if p.strip()]:
        paths: List[Tuple[Optional[Path], str, str]] = []
        for target, number, heading in CITATION.findall(part):
            paths.append((locate(root, staged_file, target), number, heading))
        for target in FILE_LINK.findall(part):
            if not any(p and p == locate(root, staged_file, target) for p, _, _ in paths):
                anchor = re.search(re.escape(target) + r"#([^)\s]+)", part)
                paths.append((locate(root, staged_file, target), "",
                              anchor.group(1).replace("-", " ") if anchor else ""))
        for target in re.findall(r"`([^`\s]+\.(?:md|txt|log|tsv|json))`", part):
            paths.append((locate(root, staged_file, target), "", ""))
        if not paths and part.lower().startswith("same file") and previous:
            paths.append((Path(previous), "", ""))
        if not paths:
            m = re.match(r"(notes [A-Z]|[A-Z])\b", part)
            if m and m.group(1) in keys:
                paths.append((locate(root, staged_file, keys[m.group(1)]), "", ""))
            elif m and m.group(1).startswith("notes "):
                letter = m.group(1)[-1]
                base = keys.get(letter, "")
                if base:
                    stem = base.rsplit("/", 1)[0]
                    hit = sorted((root / stem).glob(f"*run-{letter.lower()}-notes.md")) if (root / stem).is_dir() else []
                    if len(hit) == 1:
                        paths.append((hit[0].resolve(), "", ""))
        for p, number, heading in paths:
            if p and p.is_file() and root.resolve() in p.parents:
                found.append((p, part, number, heading))
    if not found:
        urls = re.findall(r"https?://[^\s)>\]|;,]+", cell)
        if urls and os.environ.get("JUDGE_FETCH") == "1":
            text, how = fetch_outside(urls[0].rstrip("."))
            return text, how, urls[0]
        if urls:
            return "", "an outside address: not opened by the judge", ""
        return "", "no file in the repository named, or the source is not stored (" + cell[:80] + ")", ""
    share = EXCERPT_CHARS // len(found[:3])
    texts, hows = [], []
    for p, part, number, heading in found[:3]:
        text, how = excerpt_of(root, p, part, number, heading, line, share)
        texts.append(f"[{posix(p.relative_to(root.resolve()))}]\n{text}" if len(found) > 1 else text)
        hows.append(how)
    if "branch" in cell:
        hows.append("the cell names another branch: the file was read as on this one")
    return "\n\n".join(texts), "; ".join(hows), ", ".join(posix(p.relative_to(root.resolve())) for p, *_ in found[:3])


_IDF: Dict[int, Tuple[Dict[str, float], Dict[str, set]]] = {}


def _tokens(text: str) -> set:
    return {f for f in figures(text) if len(f) > 1 or False} | set(keywords(text))


def find_candidates(chain: Chain, text: str, belongs: str) -> List[Dict[str, str]]:
    """The chain lines a staged line most likely touches: those it names, then the data, logic and conclusion
    lines that share its rarest figures and words (weighted by how few lines hold them), at most MAX_CANDIDATES."""
    import math
    key = id(chain)
    if key not in _IDF:
        toks = {r.id: _tokens(r.text) for r in chain.rows.values() if r.kind in "DLC"}
        df: Dict[str, int] = {}
        for s in toks.values():
            for w in s:
                df[w] = df.get(w, 0) + 1
        n = max(1, len(toks))
        _IDF[key] = ({w: math.log(n / c) for w, c in df.items()}, toks)
    idf, toks = _IDF[key]
    named = [i for i in re.findall(r"\b[DLCSBOM]\d{1,2}\.\d{1,3}\b", belongs + " " + text) if i in chain.rows]
    want = _tokens(text)
    scored = []
    for rid, s in toks.items():
        if rid in named:
            continue
        shared = want & s
        sc = sum(idf.get(w, 0) for w in shared if idf.get(w, 0) > 2.0)   # a word in more than 1 line in 7 counts 0
        if sc >= 9:
            scored.append((sc, rid))
    order = list(dict.fromkeys(named)) + [i for _, i in sorted(scored, key=lambda x: -x[0])]
    out = []
    for i in order[:MAX_CANDIDATES]:
        r = chain.rows[i]
        state = "" if r.stands else " (no longer stands)"
        out.append({"id": i, "text": f"{r.label} {r.text}{state}".strip()[:CANDIDATE_CHARS]})
    return out


def staged_files(root: Path) -> List[Path]:
    inbox = root / "chain-inbox"
    files = [p for p in inbox.rglob("*.md") if p.name not in SKIP_FILES and p != inbox / "README.md"
             and not {"judge", "rejected-data"} & set(p.relative_to(inbox).parts)]

    def rank(p: Path) -> Tuple:
        name = p.relative_to(inbox).parts[0]
        return (0 if "fold7-runs" in name else 3 if name == "pool" else 1 if "-queue-" in name else 2,
                p.relative_to(inbox).parts)
    return sorted(files, key=rank)


def staged_items_bare(root: Path) -> List[Item]:
    """The staged data lines with only their ID, text and place (no source or candidates looked up)."""
    out = []
    for path in staged_files(root):
        for n, row in defining_rows(path):
            if STAGED_ID.match(row.get("id", "")):
                out.append(Item(id=row["id"], data=row.get("data", "") or row.get("fact", ""),
                                label=row.get("label", ""), source_text="", candidates=[],
                                where=f"{posix(path.relative_to(root))}:{n}"))
    return out


def staged_items(root: Path, chain: Chain) -> List[Item]:
    """Every staged data line in chain-inbox/, in the order the judge works: the phone's runs first, then the queue
    slices, then the rest, the pool last. A row that only names a line defined elsewhere is not one."""
    out = []
    for path in staged_files(root):
        previous = ""
        for n, row in defining_rows(path):
            sid = row.get("id", "")
            if not STAGED_ID.match(sid):
                continue
            data = row.get("data", "") or row.get("fact", "")
            label = row.get("label", "")
            text, how, rel = resolve_source(root, path, row.get("source", ""), data, previous)
            if rel and "://" not in rel:
                previous = str((root / rel.split(", ")[0]).resolve())
            out.append(Item(id=sid, data=data, label=label, source_text=text, source_how=how,
                            candidates=find_candidates(chain, data, row.get("belongs to", "")),
                            where=f"{posix(path.relative_to(root))}:{n}", belongs=row.get("belongs to", ""),
                            source_cell=row.get("source", "")))
    return out


# ── a run ───────────────────────────────────────────────────────────────────

def config(root: Path) -> Dict:
    path = root / CONFIG
    base = {"variant": "b5", "variants": {"b5": {"batch": 5}, "b15": {"batch": 15}}}
    if path.is_file():
        base.update(json.loads(path.read_text(encoding="utf-8")))
    return base


def done_lines(log: Log) -> Dict[str, Dict]:
    """The last good grading of each staged line: {id: record}. A grading with an error does not count, and one
    made on a different digest or prompt version is out of date."""
    last: Dict[str, Dict] = {}
    for d in log.read("decisions"):
        if d.get("kind") != "staged":
            continue
        last.setdefault(d["id"], {})
        rec = last[d["id"]]
        if rec.get("run") != d["run"]:
            rec.clear()
            rec.update({"run": d["run"], "digest": d["digest"], "prompt_version": d["prompt_version"],
                        "procedure": d.get("procedure", "p1"), "checks_version": d.get("checks_version", ""),
                        "model": d.get("model", ""), "second_model": d.get("second_model", ""),
                        "at": d.get("at", ""), "where": d.get("where", ""), "verdicts": {}, "error": False})
        rec["verdicts"][d["verdict_of"]] = {k: x for k, x in (("v", d["verdict"]), ("r", d["reason"]),
                                                              ("first", d.get("first")), ("second", d.get("second")),
                                                              ("script", d.get("script")), ("how", d.get("how")))
                                            if x is not None}
        rec["error"] = rec["error"] or bool(d.get("error"))
    return last


def gate_key(root: Path, cfg: Dict, variant: str, model: str, second: Optional[str] = None, effort: str = "") -> str:
    """What a gate result depends on: the prompt, the checks, the golden set, the variant, the models and the
    reasoning effort."""
    golden = (root / GOLDEN).read_bytes() if (root / GOLDEN).is_file() else b""
    parts = [PROMPT_VERSION, linechecks.CHECKS_VERSION, hashlib.sha1(golden).hexdigest(), variant,
             cfg["variants"].get(variant), model, cfg.get("second_model", "") if second is None else second]
    blob = json.dumps(parts + [effort] if effort else parts)
    return hashlib.sha1(blob.encode("utf-8")).hexdigest()[:12]


def same_day_gate(log: "Log", key: str) -> Optional[Dict]:
    """A run of today whose gate passed with the same key: its golden scores are reused (four runs a day would
    otherwise pay for the same gate four times). Measure and golden runs always grade afresh."""
    today = now()[:10]
    for r in reversed(log.runs()):
        if r.get("at", "")[:10] == today and r.get("gate") and r.get("gate_key") == key and r.get("golden") \
                and not any(g.get("reused_from") for g in r["golden"].values()):
            return r
    return None


def run(root: Path, backend, model: str, run_id: str, budget: Budget, mode: str = "run",
        variant: Optional[str] = None, chain: Optional[Chain] = None, sleep=time.sleep,
        env: Optional[Dict[str, str]] = None) -> Dict:
    """mode: run (gate, then staged lines), golden (gate only) or measure (the golden set under every variant).
    Every AI job has a projection (observe.py); one that goes over it is set aside and the next job goes on.
    Returns the run's record (also saved in runs.json)."""
    chain = chain or Chain()
    cfg = config(root)
    log = Log(root, run_id, model)
    meter = observe.Meter(root, run_id, mode, observe.usage_config(cfg), env, model)
    budget.meter = meter
    environ = os.environ if env is None else env
    # per run (the workflow's inputs, else repository variables), else kit/judge/config.json
    second_model = environ.get("JUDGE_SECOND_MODEL") or cfg.get("second_model", "")
    effort = getattr(backend, "effort", "") or ""
    record: Dict = {"run": run_id, "at": now(), "mode": mode, "requested_model": model, "models": [],
                    "prompt_version": PROMPT_VERSION, "golden": {}, "staged": {}, "stopped": "",
                    "held": [], "set_aside": []}
    variants = list(cfg["variants"]) if mode == "measure" else [variant or cfg["variant"]]
    golden = load_golden(root)
    second = backend
    if second_model and isinstance(backend, CopilotCLI):
        second = CopilotCLI(model=second_model, effort=effort)  # the second opinion on a pinned model
    record["second_model"] = second_model or "the same as the first"
    record["effort"] = effort or "the service's default"
    record["checks_version"] = linechecks.CHECKS_VERSION
    gate_ok = False
    try:
        for name in variants:
            s = Settings(batch=int(cfg["variants"][name]["batch"]), variant=name, sleep=sleep)
            key = gate_key(root, cfg, name, model, second_model, effort)
            reuse = same_day_gate(log, key) if mode == "run" else None
            if reuse:
                record["golden"][name] = dict(reuse["golden"][name], reused_from=reuse["run"])
                record["gate_key"] = key
                continue
            record["gate_key"] = key
            job = f"golden:{name}"
            try:
                meter.start(job, f"the golden set under variant {name}",
                            meter.project(planned_calls(golden, s.batch), "judge"), len(golden), "golden items")
            except Held:
                record["held"].append(job)
                continue
            before = (budget.used_calls, budget.used_tokens, budget.used_credits, time.monotonic())
            calls_before = log.n_calls
            try:
                res = grade_final(golden, backend, log, budget, s, "golden",
                                  on_done=lambda it, got, meta: _log_golden(log, it, got, meta), second=second)
            except Overrun:
                record["set_aside"].append(job)
                continue
            sc = score(golden, res)
            used = {"calls": budget.used_calls - before[0], "tokens": budget.used_tokens - before[1],
                    "credits": round(budget.used_credits - before[2], 4),
                    "minutes": round((time.monotonic() - before[3]) / 60, 2)}
            # Copilot CLI (Dec 2026) reports credits but no token counts: then "-", and credits are the measure
            used["tokens_per_line"] = round(used["tokens"] / len(golden), 1) if used["tokens"] else "-"
            used["tokens_per_verdict"] = round(used["tokens"] / (4 * len(golden)), 1) if used["tokens"] else "-"
            used["credits_per_line"] = round(used["credits"] / len(golden), 4)
            used["retries"] = sum(1 for c in log.read("calls")[calls_before:] if c.get("run") == run_id
                                  and c.get("retry"))
            record["golden"][name] = {"batch": s.batch, "scores": {k: sc[k] for k in ("test", "train", "all")},
                                      "gate": sc["gate"], "misses": sc["misses"], "used": used}
            meter.finish(f"the gate {'passed' if sc['gate'] else 'failed'}")
        chosen = record["golden"].get(variant or cfg["variant"]) or next(iter(record["golden"].values()), None)
        gate_ok = bool(chosen and chosen["gate"])
        record["gate"] = gate_ok
        if chosen is None:
            why = ("its job went over its projection and was set aside" if record["set_aside"] else
                   "its job is held until the owner closes its usage alert")
            record["stopped"] = f"no golden scores this run: {why}; no verdicts on staged lines"
        elif mode == "run" and gate_ok:
            record["staged"] = judge_staged(root, chain, backend, log, budget,
                                            Settings(batch=chosen["batch"], variant=variant or cfg["variant"],
                                                     sleep=sleep), second=second)
            record["held"] += record["staged"].get("held", [])
            record["set_aside"] += record["staged"].get("set_aside", [])
            record["stopped"] = record["staged"].get("stopped", "")
        elif mode == "run":
            record["stopped"] = "the gate failed: no verdicts on staged lines"
    except Stop as e:
        record["stopped"] = str(e)
        record.setdefault("gate", gate_ok)
    record["budget"] = budget.as_dict()
    dropped = [b.effort_dropped for b in (backend, second) if getattr(b, "effort_dropped", "")]
    if dropped:          # the CLI or a model refused the effort: this run ran on the service's default
        record["effort"] = f"{effort}, dropped: {dropped[0]}"
    record["models"] = sorted({c.get("model") for c in log.read("calls") if c.get("run") == run_id
                               and c.get("model")})
    log.save_run(record)
    latest = write_latest(root, log, chain)
    from . import staged_lines
    staged_lines.write(root, latest)
    write_report(root, log)
    meter.close(record["stopped"], step_summary(record))
    return record


def _log_golden(log: Log, it: Item, got: Dict, meta: Dict) -> None:
    """Golden gradings are logged only where they miss (the scores are in runs.json); every one of them goes to the
    run's artifact through calls.jsonl's item list and the step summary."""
    for v in VERDICTS:
        if got[v][0] != it.expected[v]:
            log.append("decisions", {"run": log.run_id, "at": now(), "kind": "golden", "id": it.id,
                                     "split": it.split, "verdict_of": v, "verdict": got[v][0],
                                     "expected": it.expected[v], "reason": got[v][1], "model": meta.get("model"),
                                     "how": meta.get("detail", {}).get(v, {}).get("how"),
                                     "first": meta.get("detail", {}).get(v, {}).get("first"),
                                     "second": meta.get("detail", {}).get(v, {}).get("second"),
                                     "prompt_version": log.prompt_version, "error": meta.get("error", "")})


def inbox_folder(where: str) -> str:
    """The chain-inbox folder of a staged line's place ("chain-inbox/FOLDER/README.md:12" gives FOLDER)."""
    parts = where.split(":")[0].split("/")
    return parts[1] if len(parts) > 2 else parts[-1]


def judge_staged(root: Path, chain: Chain, backend, log: Log, budget: Budget, s: Settings, second=None) -> Dict:
    """Grade every staged line not graded yet, one job per chain-inbox folder: a folder that goes over its projection
    is set aside and the next folder goes on; a held folder is skipped."""
    items = staged_items(root, chain)
    done = done_lines(log)
    todo = [i for i in items if not (i.id in done and done[i.id]["digest"] == i.digest
                                     and done[i.id]["prompt_version"] == PROMPT_VERSION
                                     and done[i.id].get("procedure") == PROCEDURE and not done[i.id]["error"])]
    stats = {"lines": len(items), "todo_at_start": len(todo), "graded": 0, "errors": 0, "held": [],
             "set_aside": [], "folders": {}}
    groups: Dict[str, List[Item]] = {}
    for it in todo:
        groups.setdefault(inbox_folder(it.where), []).append(it)

    def on_done(it: Item, got: Dict, meta: Dict) -> None:
        n = max(1, len(got))
        share_in = meta["tokens_in"] / max(1, s.batch) / n
        share_out = meta["tokens_out"] / max(1, s.batch) / n
        for v in VERDICTS:
            d = meta.get("detail", {}).get(v, {})
            log.append("decisions", {"run": log.run_id, "at": now(), "kind": "staged", "id": it.id,
                                     "where": it.where, "digest": it.digest, "verdict_of": v,
                                     "verdict": got[v][0], "reason": got[v][1], "model": meta.get("model"),
                                     "second_model": meta.get("second_model", ""),
                                     "first": d.get("first"), "second": d.get("second"), "script": d.get("script"),
                                     "how": d.get("how"), "checks_version": linechecks.CHECKS_VERSION,
                                     "procedure": PROCEDURE,
                                     "prompt_version": log.prompt_version, "variant": s.variant,
                                     "tokens_in": round(share_in), "tokens_out": round(share_out),
                                     "latency_ms": meta.get("latency_ms"), "source": it.source_how,
                                     "error": meta.get("error", "")})
        stats["graded"] += 1
        stats["errors"] += bool(meta.get("error"))
        f = stats["folders"].setdefault(inbox_folder(it.where), {"todo": 0, "graded": 0, "state": ""})
        f["graded"] += 1
    meter = budget.meter
    try:
        for folder, part in groups.items():
            key = f"staged:{folder}"
            stats["folders"].setdefault(folder, {"todo": 0, "graded": 0, "state": ""})["todo"] = len(part)
            if meter is not None:
                try:
                    meter.start(key, f"grading the staged lines of {folder}",
                                meter.project(planned_calls(part, s.batch), "judge"), len(part), "lines")
                except Held:
                    stats["held"].append(key)
                    stats["folders"][folder]["state"] = "held"
                    continue
            try:
                grade_final(part, backend, log, budget, s, "staged", on_done=on_done, second=second)
            except Overrun:
                stats["set_aside"].append(key)
                stats["folders"][folder]["state"] = "set aside"
                continue
            stats["folders"][folder]["state"] = "done"
            if meter is not None:
                meter.finish(f"{stats['folders'][folder]['graded']} lines graded")
    except Stop as e:                    # the run's budget, the quota, or too many overruns: what is done is kept
        stats["stopped"] = str(e)
    finally:
        stats["left"] = len(todo) - stats["graded"] + stats["errors"]
    return stats


def write_latest(root: Path, log: Log, chain: Optional[Chain] = None) -> Dict:
    """latest.json: each staged line's last grading, which chain-inbox/AUDIT.md shows beside the script checks."""
    done = done_lines(log)
    (log.dir / LOGS["latest"]).write_text(json.dumps({"written_by": "kit/judge/run.py", "lines": done},
                                                     indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    return done


# ── the owner's page ────────────────────────────────────────────────────────

def pct(x) -> str:
    return "-" if x is None else f"{100 * x:.0f} %"


def write_report(root: Path, log: Log) -> str:
    runs = [r for r in log.runs() if r.get("mode") != "stage"]
    latest = done_lines(log)
    out = ["# The judge: what it found", "",
           "Written by `kit/judge/run.py` (the Chain judge workflow); do not edit by hand. A language model grades "
           "each staged data line in `chain-inbox/` on four questions: is the **label** right for where the figure "
           "came from, is it **one fact**, is it **faithful** to its source section, and does it agree with the "
           "**chain**. Each answer is pass, fail or cannot tell. **A pass is final only when it holds three times:** "
           "the model passes the line, a second reading (`second_model` in `kit/judge/config.json`, else the same "
           "service) passes it again, and the script checks (`kit/f7kit/linechecks.py`: figures in the source, "
           "units kept, stale wording) find nothing; otherwise it becomes 'cannot tell', for a person. Verdicts "
           "count only in a run where the golden set's test split scored 90 % or more on every question and at "
           "least 95 % of its final passes were right. It never edits a line; folding in stays the owner's step. "
           "Every staged line, with its verdicts, is also in `chain-inbox/judge/lines/` as JSON.", ""]
    if not runs:
        out += ["No run yet.", ""]
    else:
        r = runs[-1]
        g = next(iter(r["golden"].values()), {}) if r.get("golden") else {}
        test = g.get("scores", {}).get("test", {})
        verdict = "passed" if r.get("gate") else "failed"
        out += ["## Result first", "",
                f"- **Last run {r['at'][:10]}** ({r['mode']}): the gate **{verdict}**. Test split, agreement: " +
                ", ".join(f"{v.replace('_', ' ')} {pct(test.get(v, {}).get('agree'))}" for v in VERDICTS) +
                ". Passes that were right: " +
                ", ".join(f"{v.replace('_', ' ')} {pct(test.get(v, {}).get('pass_precision'))}"
                          f" ({len(test.get(v, {}).get('false_passes', []))} wrong)" for v in VERDICTS) + "." +
                (f" Golden scores reused from run {g['reused_from']} (same prompt, checks and golden set, today)."
                 if g.get("reused_from") else ""),
                ]
        st = r.get("staged") or {}
        if st:
            out.append(f"- Graded {st.get('graded', 0)} staged lines this run; {st.get('left', 0)} wait for the "
                       f"next run" + (f" (stopped: {r['stopped']})" if r.get("stopped") else "") + ".")
        elif r.get("stopped"):
            out.append(f"- Stopped: {r['stopped']}.")
        fails = {i: d for i, d in latest.items() if any(x["v"] == FAIL for x in d["verdicts"].values())}
        unsure = {i: d for i, d in latest.items() if i not in fails and any(x["v"] == UNSURE
                                                                             for x in d["verdicts"].values())}
        clean = len(latest) - len(fails) - len(unsure)
        out.append(f"- Of {len(latest)} staged lines graded so far: {clean} pass on all four, {len(fails)} have a "
                   f"fail, {len(unsure)} have a 'cannot tell' and no fail.")
        b = r.get("budget", {})
        out.append(f"- Cost of the run: {b.get('used_calls', 0)} calls, {b.get('used_credits', 0)} AI credits as the "
                   f"service reported them, about {b.get('est_tokens', 0):,} tokens (estimated from the characters; "
                   f"the service reports none); model{'s' if len(r.get('models', [])) != 1 else ''} used: "
                   f"{', '.join(r.get('models') or ['-'])}.")
        if r.get("set_aside") or r.get("held"):
            out.append(f"- Over its projection and set aside: {', '.join(r.get('set_aside') or ['none'])}; held "
                       f"from earlier alerts: {', '.join(r.get('held') or ['none'])}.")
        out.append("- Every job's projection, use, progress and errors: [log/STATUS.md](log/STATUS.md).")
        out.append("")
        if fails:
            out += ["## Lines with a fail (fix or mark each before folding in)", "",
                    "| ID | Where | Verdict | Reason |", "|---|---|---|---|"]
            for i, d in sorted(fails.items()):
                for v, x in d["verdicts"].items():
                    if x["v"] == FAIL:
                        out.append(f"| {i} | `{d['where']}` | {v.replace('_', ' ')} | {x['r'].replace('|', '/')} |")
            out.append("")
        try:
            gold = load_golden(root)
            n_test = f"{sum(1 for g in gold if g.split == 'test')} of the golden set's {len(gold)} items now"
        except (OSError, ValueError, KeyError):
            n_test = "the golden set's test split"
        out += ["## The golden set, run by run", "",
                f"Agreement with the expected answers. *Test* is the items the prompt was never tuned on ({n_test}; "
                "15 before the set grew on 4 Dec); the gate needs 90 % on each question there, and 95 % of the final "
                "passes right. "
                "*Passes right* is that share on the test split. *Cannot tell* is the agreement on the items whose "
                "right answer is 'cannot tell'.", "",
                "| Run | Variant | Gate | Test: label · one fact · faithful · chain | Passes right (test) | Train "
                "(same) | Cannot tell (all items) | Credits a line | Calls | Credits |",
                "|---|---|---|---|---|---|---|---|---|---|"]
        for r in runs[-12:]:
            for name, g in r.get("golden", {}).items():
                if g.get("reused_from"):
                    continue
                sc = g["scores"]
                row = lambda sp: " · ".join(pct(sc[sp][v]["agree"]) for v in VERDICTS)
                prec = " · ".join(pct(sc["test"][v].get("pass_precision")) for v in VERDICTS)
                unsure_all = [sc["all"][v]["cannot_tell_agree"] for v in VERDICTS
                              if sc["all"][v]["cannot_tell_agree"] is not None]
                out.append(f"| {r['at'][:16].replace('T', ' ')} | {name} (batch {g['batch']}) | "
                           f"{'pass' if g['gate'] else 'fail'} | {row('test')} | {prec} | {row('train')} | "
                           f"{' · '.join(pct(x) for x in unsure_all)} | "
                           f"{g['used'].get('credits_per_line', '-')} | "
                           f"{g['used']['calls']} | {g['used']['credits']} |")
        out.append("")
        last_g = runs[-1].get("golden", {})
        if len(last_g) > 1:
            out += ["## Variants measured", "", "| Variant | Gate | Tokens a line | Tokens a verdict | Calls | "
                    "Retries | Minutes | Credits |", "|---|---|---|---|---|---|---|---|"]
            for name, g in last_g.items():
                u = g["used"]
                out.append(f"| {name} (batch {g['batch']}) | {'pass' if g['gate'] else 'fail'} | "
                           f"{u['tokens_per_line']} | {u['tokens_per_verdict']} | {u['calls']} | {u['retries']} | "
                           f"{u['minutes']} | {u['credits']} |")
            out.append("")
        misses = next(iter(runs[-1].get("golden", {}).values()), {}).get("misses", [])
        if misses:
            out += ["## Golden items the last run missed", "", "*Got* is the final verdict; a pass the second reading "
                    "or the script doubted shows as 'cannot tell'.", "",
                    "| Item | Split | Question | Expected | Got | Its reason |", "|---|---|---|---|---|---|"]
            out += [f"| {m['id']} | {m['split']} | {m['verdict'].replace('_', ' ')} | {m['expected']} | "
                    f"{m['got']} | {str(m['reason']).replace('|', '/')[:160]} |" for m in misses[:40]]
            out.append("")
    out += ["## The files", "",
            "- `log/`: the AI jobs' status page (`STATUS.md`: the result first, each job's progress and use against "
            "its projection, errors), `status.json`, the usage alerts (`alerts.jsonl`, `alerts/`) and every event "
            "of each run (`runs/`); [log/README.md](log/README.md) explains them.",
            "- `decisions.jsonl`: one record per verdict on a staged line (and per golden miss): the line, the "
            "verdict, its reason, the model, the prompt version, the tokens, the run.",
            "- `calls.jsonl`: every request: the prompt version and a hash of the prompt (not its text), the items, "
            "status, retry, tokens, latency, credits and the quota the service reported.",
            "- `errors.jsonl`: every failure (timeout, rate limit, quota, bad JSON, schema, HTTP) and what was done.",
            "- `runs.json`: per run, the golden scores per question and split, the budget used and the model.",
            "- `latest.json`: each staged line's last grading; `chain-inbox/AUDIT.md` shows it beside the script "
            "checks.",
            "- `lines/`: every staged line as JSON, one file per folder plus `index.json` (status, figures and "
            "units, source, both answers and the script checks); `python3 kit/judge/run.py find WORDS` searches it.",
            "- Every file is checked against its schema in `kit/judge/schemas/` (`python3 kit/judge/run.py validate`).",
            ""]
    stager = log.dir / "stager.json"
    if stager.is_file():
        st = json.loads(stager.read_text(encoding="utf-8"))
        out += ["## The stager (Part 2)", "", st.get("summary", ""), ""]
    text = "\n".join(out) + "\n"
    (log.dir / LOGS["report"]).write_text(text, encoding="utf-8")
    return text


def step_summary(record: Dict) -> str:
    lines = [f"### Chain judge: gate {'passed' if record.get('gate') else 'failed'}", ""]
    for name, g in record.get("golden", {}).items():
        sc = g["scores"]
        lines.append(f"- {name} (batch {g['batch']}): test " +
                     ", ".join(f"{v} {pct(sc['test'][v]['agree'])}" for v in VERDICTS) +
                     f"; train " + ", ".join(f"{v} {pct(sc['train'][v]['agree'])}" for v in VERDICTS) +
                     f"; passes right (test) " + ", ".join(f"{v} {pct(sc['test'][v].get('pass_precision'))}"
                                                           for v in VERDICTS) +
                     f"; {g['used'].get('credits_per_line', '-')} credits a line, {g['used']['calls']} calls" +
                     (f" (reused from run {g['reused_from']})" if g.get("reused_from") else ""))
    st = record.get("staged") or {}
    if st:
        lines.append(f"- staged lines graded: {st.get('graded', 0)} of {st.get('todo_at_start', 0)} due; "
                     f"{st.get('left', 0)} left")
    if record.get("stopped"):
        lines.append(f"- stopped: {record['stopped']}")
    for k in record.get("set_aside", []):
        lines.append(f"- **over its projection, set aside:** {k} (a GitHub issue is opened at the end of the run)")
    for k in record.get("held", []):
        lines.append(f"- held, skipped: {k} (close its usage-alert issue to release it)")
    b = record.get("budget", {})
    lines.append(f"- budget used: {b.get('used_calls')} calls, {b.get('used_tokens')} tokens reported "
                 f"(about {b.get('est_tokens', 0)} estimated), {b.get('used_credits')} credits, "
                 f"{b.get('used_minutes')} min; models: {', '.join(record.get('models') or ['-'])}")
    lines.append("- each job's projection and use: chain-inbox/judge/log/STATUS.md")
    return "\n".join(lines) + "\n"
