"""Watching what the AI jobs spend, and the log folder chain-inbox/judge/log/.

Every AI job gets a projection before it starts: its planned requests, each priced from the size of its prompt at
the rate the last requests cost (a fixed part a request plus a part a prompt character, fitted on calls.jsonl),
plus requests for retries, plus a margin (kit/judge/config.json, "usage"). After every request the job's use is
checked against that projection: AI credits, requests and estimated tokens, and, from the fifth request on, the
credits a request against the price: twice the price stops the job (a change of price or model shows within five
requests, long before the job's total; normal jobs ran up to 1.37 times it on 4 Dec). A job that goes over any of
them is stopped at once and set aside:

- an alert is written: log/alerts.jsonl, and a review file in log/alerts/ with every request the job made;
- the job is held: every later run skips it until the owner releases it;
- the workflow opens a GitHub issue for it (label usage-alert, assigned to the owner) and marks the run failed, so
  GitHub itself tells the owner; closing the issue releases the job (or the workflow's release input, by hand);
- every other job of the run keeps going: the stager moves on to its next slice, the judge to its next folder;
  only after max_overruns_per_run overruns in one workflow run do its remaining AI jobs stop.

The jobs, by key: golden:VARIANT (the golden set graded under a variant), staged:FOLDER (the staged lines of one
chain-inbox folder), stager-gate (the stager's ten golden sections), slice:NAME (one queue slice staged). Tokens
are estimated as a quarter of the characters sent and received, as the service reports none; the service's own
instructions, which it does not show, are in the fixed part of the price, not in the tokens.

The log folder: STATUS.md (the result first, then each job's state, progress, use against its projection and
errors), status.json (the same as data), alerts.jsonl, alerts/ (one review file an alert) and runs/ (every event of
each workflow run, in order: holds, projections, every request's cost, errors, alerts, summaries, the workflow's
steps). Nothing private goes in: no prompt text, no token, no path outside the repository.
"""
from __future__ import annotations

import json
import math
import os
import re
import time
import urllib.error
import urllib.request
from dataclasses import dataclass, field
from pathlib import Path
from typing import Callable, Dict, List, Optional, Tuple

LOG_DIR = "chain-inbox/judge/log"
STATUS_JSON = f"{LOG_DIR}/status.json"
STATUS_MD = f"{LOG_DIR}/STATUS.md"
ALERTS = f"{LOG_DIR}/alerts.jsonl"
REVIEWS = f"{LOG_DIR}/alerts"
RUNS = f"{LOG_DIR}/runs"
CALLS = "chain-inbox/judge/calls.jsonl"
ERRORS = "chain-inbox/judge/errors.jsonl"
STAGER_STATE = "chain-inbox/judge/stager.json"
KEEP_RUN_FILES = 60          # runs/ keeps the newest 60 (about 15 days); older ones stay in git and the artifacts
KEEP_REVIEWS = 100
KEEP_RUN_RECORDS = 30
LABEL = "usage-alert"
MARKER = re.compile(r"<!-- usage-alert job=(\S+) -->")

DEFAULTS: Dict = {
    "margin": 0.30,                 # a job may use its priced plan plus this share before it is stopped
    "retry_share": 0.10,            # requests allowed for retries: this share of the planned ones ...
    "min_retries": 2,               # ... and at least this many
    "max_overruns_per_run": 2,      # after this many overruns in one workflow run, its remaining AI jobs stop
    "history_calls": 300,           # the price is fitted on the last this-many requests
    "price": {"per_call": 0.107, "per_char": 6.76e-06},   # credits, while the history is short (fitted 4 Dec 2026)
    "reply_chars_per_item": {"judge": 700, "stager": 900},
    "costly_call": 3.0,             # a request that costs this many times its price is logged as a warning
    "rate_after": 5,                # from this many requests on, the job's credits a request are checked too ...
    "rate_limit": 2.0,              # ... and stop it at this many times their price (a change of price or model;
                                    # normal jobs ran to 1.37 times it on 4 Dec 2026, so 1 + margin would stop them)
    "new_model_limit": 4.0,         # a model with no billed history is re-fitted from its first rate_after requests
                                    # up to this many times the price it was projected at; dearer, the price stays and
                                    # the rate check sets the job aside (the owner decides on a dearer model)
}

PROCESS = {"run": "The judge", "golden": "The judge (golden set only)", "measure": "The judge (measure: every variant)",
           "stage": "The stager"}
STEP_WORDS = {"tests": "the judge's offline tests", "holds": "reading the held jobs (open usage-alert issues)",
              "stage": "the stager", "judge": "the judge", "audit": "the audit and the chain index",
              "alerts": "the usage alerts (GitHub issues)", "validate": "the schema check", "commit": "the commit"}
ERROR_WORDS = {"timeout": "the service gave no answer in time", "rate limit": "the service asked us to slow down",
               "quota": "the AI credit allowance ran out", "schema": "the answer did not have the expected shape",
               "bad json": "the answer was not JSON", "empty": "the answer was empty",
               "cli": "the Copilot command failed", "http": "the service returned an HTTP error",
               "overrun": "the job went over its projection"}


def now() -> str:
    return time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())


def usage_config(cfg: Optional[Dict]) -> Dict:
    """The "usage" block of kit/judge/config.json over DEFAULTS."""
    out = json.loads(json.dumps(DEFAULTS))
    for k, v in ((cfg or {}).get("usage") or {}).items():
        if isinstance(v, dict) and isinstance(out.get(k), dict):
            out[k].update(v)
        elif k in out:
            out[k] = v
    return out


def read_jsonl(path: Path) -> List[Dict]:
    if not path.is_file():
        return []
    out = []
    for line in path.read_text(encoding="utf-8").splitlines():
        try:
            out.append(json.loads(line))
        except ValueError:
            continue
    return out


def append_jsonl(path: Path, record: Dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "a", encoding="utf-8") as fh:
        fh.write(json.dumps(record, ensure_ascii=False) + "\n")


def family(kind: str) -> str:
    return "stager" if kind.startswith("stager") else "judge"


def num(x: float, places: int = 2) -> str:
    return f"{x:,.{places}f}"


def safe(text: str) -> str:
    return re.sub(r"[^\w.-]+", "-", text).strip("-")[:90] or "x"


# ── the price and the projection ────────────────────────────────────────────

@dataclass
class Price:
    per_call: float
    per_char: float
    basis: str
    reply: Dict[str, float] = field(default_factory=dict)
    calibrate: bool = False       # a pinned model with no billed history: re-fit from the first job's requests
    model: str = ""

    def of(self, chars: float) -> float:
        return self.per_call + self.per_char * chars


def same_model(c: Dict, model: str) -> bool:
    """Was this logged request made with the model a run asks for? Older records name none: the service's choice."""
    asked = c.get("requested_model") or "auto"
    return asked == (model or "auto")


def fit_price(calls: List[Dict], usage: Dict, model: str = "") -> Price:
    """credits = a + b x prompt characters, fitted by least squares on the last history_calls billed requests made
    with the run's model; the mean price a character when a fit makes no sense; while fewer than 8 are logged, the
    price of the service's own choice (or the default), re-fitted from the first job's first requests (calibrate)."""
    model = model or "auto"
    mine = [c for c in calls if same_model(c, model)]
    billed = [c for c in mine if c.get("prompt_chars") and (c.get("credits") or 0) > 0]
    if model != "auto" and len(billed) < 8:
        base = fit_price(calls, usage, "auto")
        return Price(base.per_call, base.per_char,
                     f"no billed requests yet with the model {model}: {base.basis}, then re-fitted from the first "
                     f"{int(usage['rate_after'])} requests of its first job", base.reply, calibrate=True, model=model)
    recent = mine[-int(usage["history_calls"]):]
    reply = {k: float(v) for k, v in usage["reply_chars_per_item"].items()}
    for fam in reply:
        per = [c["reply_chars"] / max(1, len(c.get("items") or [])) for c in recent
               if c.get("reply_chars") and family(c.get("kind", "")) == fam]
        if len(per) >= 8:
            reply[fam] = sum(per) / len(per)
    rows = [(float(c["prompt_chars"]), float(c["credits"])) for c in recent
            if c.get("prompt_chars") and (c.get("credits") or 0) > 0]
    if len(rows) >= 8:
        n = len(rows)
        mx, my = sum(x for x, _ in rows) / n, sum(y for _, y in rows) / n
        sxx = sum((x - mx) ** 2 for x, _ in rows)
        xs = [x for x, _ in rows]
        if sxx > 0 and max(xs) >= 1.2 * min(xs):
            b = sum((x - mx) * (y - my) for x, y in rows) / sxx
            a = my - b * mx
            if a >= 0 and b > 0:
                return Price(a, b, f"fitted on the last {n} billed requests", reply)
        b = sum(y for _, y in rows) / sum(xs)
        return Price(0.0, b, f"the mean price a character of the last {n} billed requests", reply)
    d = usage["price"]
    return Price(float(d["per_call"]), float(d["per_char"]),
                 "the default price in kit/judge/config.json (fewer than 8 billed requests logged)", reply)


@dataclass
class Projection:
    calls: int
    credits: float
    tokens: int
    planned: int = 0
    basis: str = ""

    def as_dict(self) -> Dict:
        return {"calls": self.calls, "credits": round(self.credits, 4), "tokens": self.tokens}


def project(plan: List[Tuple[int, int]], price: Price, usage: Dict, fam: str) -> Projection:
    """The projection of a job from its plan: (prompt characters, items) of each request it may make."""
    n = len(plan)
    if not n:
        return Projection(0, 0.0, 0, 0, "nothing planned")
    extra = max(int(usage["min_retries"]), math.ceil(float(usage["retry_share"]) * n))
    mean_chars = sum(c for c, _ in plan) / n
    mean_items = sum(i for _, i in plan) / n
    m = 1 + float(usage["margin"])
    rpi = price.reply.get(fam, 800.0)
    credits = (sum(price.of(c) for c, _ in plan) + extra * price.of(mean_chars)) * m
    chars = sum(c + i * rpi for c, i in plan) + extra * (mean_chars + mean_items * rpi)
    basis = (f"{n} planned requests priced at {price.per_call:.3f} credits a request plus "
             f"{1000 * price.per_char:.4f} a thousand prompt characters ({price.basis}); {extra} more requests for "
             f"retries; then {round(100 * (m - 1))} % more. Tokens: a quarter of the characters sent and expected "
             f"back ({round(rpi)} a {'section' if fam == 'stager' else 'line'}), plus the same margin")
    return Projection(n + extra, round(credits, 4), int(chars / 4 * m), n, basis)


# ── jobs ────────────────────────────────────────────────────────────────────

class Stop(Exception):
    """The run stops cleanly: its budget spent, the service's quota reached, or too many jobs over projection."""


def over_words(over: List[str]) -> str:
    """["credits", "requests", "estimated tokens"] -> "credits, requests and estimated tokens"."""
    over = list(over)
    return ", ".join(over[:-1]) + " and " + over[-1] if len(over) > 1 else (over[0] if over else "nothing")


class Overrun(Stop):
    """A job went over its projection. It is stopped at once and set aside; the alert and the hold are already
    written. Caught where jobs are run, so the next job goes on."""

    def __init__(self, job: "Job", over: List[str], alert: Dict):
        super().__init__(f"{job.title} went over its projection on {over_words(over)}")
        self.job, self.over, self.alert = job, over, alert


class Held(Exception):
    """A job waiting for the owner's review after an overrun: skipped, and every other job runs."""

    def __init__(self, key: str, hold: Dict):
        super().__init__(f"{key} is held: {hold.get('why', '')}")
        self.key, self.hold = key, hold


@dataclass
class Job:
    key: str
    title: str
    projection: Projection
    run: str = ""
    mode: str = ""
    unit: str = ""
    total: int = 0
    done: int = 0
    calls: int = 0
    credits: float = 0.0
    priced: float = 0.0           # what its requests so far were expected to cost
    tokens: int = 0
    errors: int = 0
    costly: int = 0
    rate: float = 2.0             # the most credits a request may cost, as a multiple of its price
    rate_after: int = 5
    state: str = "running"
    note: str = ""
    started: str = ""
    ended: str = ""
    requests: List[Dict] = field(default_factory=list)
    priced_by: Dict[str, float] = field(default_factory=dict)    # priced, a model at a time (re-fits rescale it)

    def over(self) -> List[str]:
        p, out = self.projection, []
        if self.credits > p.credits + 1e-9:
            out.append("credits")
        if self.calls > p.calls:
            out.append("requests")
        if self.tokens > p.tokens:
            out.append("estimated tokens")
        if self.calls >= self.rate_after and self.priced and self.credits > self.priced * self.rate + 1e-9:
            out.append("credits a request")
        return out

    def used(self) -> Dict:
        return {"calls": self.calls, "credits": round(self.credits, 4), "tokens": self.tokens,
                "priced": round(self.priced, 4)}

    def progress(self) -> Dict:
        return {"done": self.done, "total": self.total, "unit": self.unit}

    def as_dict(self) -> Dict:
        return {"title": self.title, "state": self.state, "run": self.run, "mode": self.mode,
                "started": self.started, "ended": self.ended, "progress": self.progress(),
                "projected": self.projection.as_dict(), "used": self.used(), "errors": self.errors,
                "costly_requests": self.costly, "note": self.note, "basis": self.projection.basis}


def usage_table(alert: Dict, margin: float) -> List[str]:
    """What went over, as a table: projected against used when stopped."""
    p, u = alert["projected"], alert["used"]
    rows = ["| | Projected | Used when stopped |", "|---|---|---|",
            f"| AI credits | {num(p['credits'])} | {num(u['credits'])} |",
            f"| Requests | {p['calls']} | {u['calls']} |",
            f"| Tokens (estimated) | {p['tokens']:,} | {u['tokens']:,} |"]
    if u.get("calls") and u.get("priced"):
        limit = p.get("rate_limit") or 1 + margin
        rows.append(f"| Credits a request | at most {u['priced'] / u['calls'] * limit:.3f} ({limit:g} times the "
                    f"price, {u['priced'] / u['calls']:.3f}) | {u['credits'] / u['calls']:.3f} |")
    return rows


def usage_line(used: Dict, projected: Dict) -> str:
    share = f" ({round(100 * used['credits'] / projected['credits'])} %)" if projected.get("credits") else ""
    return (f"{num(used['credits'])} of {num(projected['credits'])} credits{share}, {used['calls']} of "
            f"{projected['calls']} requests, about {used['tokens']:,} of {projected['tokens']:,} tokens")


# ── the run's event log (runs/DATE-runID.md) ─────────────────────────────────

class RunLog:
    """Every event of one workflow run, appended as it happens; the stager and the judge write to the same file."""

    def __init__(self, root: Path, run_id: str, env: Optional[Dict[str, str]] = None):
        env = os.environ if env is None else env
        d = Path(root) / RUNS
        d.mkdir(parents=True, exist_ok=True)
        tail = f"-run{safe(run_id)}.md"
        have = sorted(p for p in d.glob(f"*{tail}"))
        self.path = have[0] if have else d / f"{now()[:10]}{tail}"
        if not self.path.is_file():
            link = run_link(env, run_id)
            self.path.write_text(
                f"# Run {run_id} of the Chain judge workflow, {now()[:10]}\n\n"
                f"Every observability event of this run, in order, times in UTC: the held jobs, each job's "
                f"projection, every request's cost against it, errors, alerts, each part's summary and the "
                f"workflow's steps. Written as it happens by `kit/judge/run.py`; the status page is "
                f"[../STATUS.md](../STATUS.md)." + (f" [The run on GitHub]({link})." if link else "") + "\n",
                encoding="utf-8")
            prune(d, KEEP_RUN_FILES)

    def _write(self, text: str) -> None:
        with open(self.path, "a", encoding="utf-8") as fh:
            fh.write(text)

    def section(self, title: str) -> None:
        self._write(f"\n## {title}, from {now()[11:19]}\n\n")

    def event(self, text: str) -> None:
        self._write(f"- {now()[11:19]} {text}\n")

    def block(self, title: str, text: str) -> None:
        self._write(f"\n### {title}\n\n{text.rstrip()}\n\n")


def prune(d: Path, keep: int) -> None:
    files = sorted(p for p in d.glob("*.md"))
    for p in files[:-keep] if len(files) > keep else []:
        p.unlink()


def run_link(env: Dict[str, str], run_id: str) -> str:
    server, repo = env.get("GITHUB_SERVER_URL", ""), env.get("GITHUB_REPOSITORY", "")
    return f"{server}/{repo}/actions/runs/{run_id}" if server and repo and run_id.isdigit() else ""


# ── status.json ─────────────────────────────────────────────────────────────

def read_status(root: Path) -> Dict:
    p = Path(root) / STATUS_JSON
    if p.is_file():
        try:
            st = json.loads(p.read_text(encoding="utf-8"))
            for k, v in (("jobs", {}), ("holds", {}), ("released", []), ("runs", []), ("steps", {})):
                st.setdefault(k, v)
            return st
        except ValueError:
            pass
    return {"written_by": "kit/judge/run.py", "at": "", "run": "", "result": "", "jobs": {}, "holds": {},
            "released": [], "runs": [], "steps": {}, "today": {}}


def parse_holds(text: Optional[str]) -> Optional[Dict[str, int]]:
    """JUDGE_HOLDS, "key=issue,key=issue" from the open usage-alert issues; None when it is not set."""
    if text is None:
        return None
    out: Dict[str, int] = {}
    for part in text.split(","):
        key, _, number = part.strip().partition("=")
        if key.strip():
            out[key.strip()] = int(number) if number.strip().isdigit() else 0
    return out


class Meter:
    """The AI jobs of one process (the stager's, or the judge's) in one workflow run: holds, projections, the check
    after every request, overruns, and the log folder."""

    def __init__(self, root: Path, run_id: str, mode: str, usage: Optional[Dict] = None,
                 env: Optional[Dict[str, str]] = None, model: str = ""):
        self.root = Path(root)
        self.run_id, self.mode = run_id, mode
        self.usage = usage or usage_config(None)
        self.env = os.environ if env is None else env
        self.status = read_status(self.root)
        self.model = model or "auto"
        self.history = read_jsonl(self.root / CALLS)
        self.prices: Dict[str, Price] = {self.model: fit_price(self.history, self.usage, self.model)}
        self.seen: Dict[str, List[float]] = {}        # a model's requests in this run: [count, credits, priced]
        self.log = RunLog(self.root, run_id, self.env)
        self.jobs: List[Job] = []
        self.job: Optional[Job] = None
        self.alerts: List[Dict] = []
        self.held_skipped: List[str] = []
        self.overruns = sum(1 for a in read_jsonl(self.root / ALERTS)
                            if a.get("run") == run_id and a.get("event") == "overrun")
        self.log.section(f"{PROCESS.get(mode, mode)} ({mode})")
        for key, j in self.status["jobs"].items():
            if j.get("state") == "running" and j.get("run") != run_id:
                j["state"], j["note"] = "did not finish", "its process ended before the job did (see that run's log)"
        self._load_holds()
        self.log.event(f"price of a request: {self.price.per_call:.3f} credits plus {1000 * self.price.per_char:.4f} "
                       f"a thousand prompt characters ({self.price.basis})")
        self.save()

    @property
    def price(self) -> Price:
        """The price of the run's own model (the first reading's)."""
        return self.prices[self.model]

    def price_for(self, model: Optional[str]) -> Price:
        """The price of a request made with this model (a second reading can use another)."""
        model = model or self.model
        if model not in self.prices:
            self.prices[model] = fit_price(self.history, self.usage, model)
            self.log.event(f"price of a request with the model {model}: {self.prices[model].per_call:.3f} credits "
                           f"plus {1000 * self.prices[model].per_char:.4f} a thousand prompt characters "
                           f"({self.prices[model].basis})")
        return self.prices[model]

    # holds ---------------------------------------------------------------------------------------------------
    def _load_holds(self) -> None:
        holds = self.status["holds"]
        issues = parse_holds(self.env.get("JUDGE_HOLDS"))
        release = {k.strip() for k in (self.env.get("JUDGE_RELEASE") or "").split(",") if k.strip()}
        for key, h in list(holds.items()):
            if "all" in release or key in release:
                how = "released by hand (the workflow's release input)"
            elif issues is not None and h.get("issue") and key not in issues:
                how = f"its issue #{h['issue']} was closed"
            else:
                continue
            del holds[key]
            rec = {"event": "released", "run": self.run_id, "at": now(), "job": key, "title": h.get("title", key),
                   "how": how}
            append_jsonl(self.root / ALERTS, rec)
            self.status["released"] = (self.status["released"] + [rec])[-20:]
            self.log.event(f"released: {h.get('title', key)} ({key}), {how}; it runs again from this run")
        for key, n in (issues or {}).items():
            if key not in holds:
                holds[key] = {"since": "", "run": "", "title": key, "issue": n,
                              "why": "an open usage-alert issue names it (no record of it in this log)"}
            elif n and not holds[key].get("issue"):
                holds[key]["issue"] = n
        src = "from the open usage-alert issues" if issues is not None else "from status.json; the issues were not read"
        self.log.event(f"held jobs ({src}): " + (", ".join(f"{h.get('title', k)} ({k}"
                                                               + (f", issue #{h['issue']}" if h.get("issue") else "")
                                                               + ")" for k, h in holds.items()) or "none"))

    @property
    def holds(self) -> Dict[str, Dict]:
        return self.status["holds"]

    # jobs ----------------------------------------------------------------------------------------------------
    def project(self, plan: List[Tuple[int, int]], fam: str) -> Projection:
        return project(plan, self.price, self.usage, fam)

    def start(self, key: str, title: str, projection: Projection, total: int = 0, unit: str = "") -> Job:
        """Start a job; raises Held when the owner has not released it, Stop after too many overruns."""
        limit = int(self.usage["max_overruns_per_run"])
        if self.overruns >= limit:
            self.skip(key, title, f"not started: {self.overruns} jobs went over their projections in this run, "
                                  f"so its remaining AI jobs wait for the owner")
            raise Stop(f"{self.overruns} jobs went over their projections in this run: every other AI job of the "
                       f"run stopped")
        self.require(key, title)
        self.finish_open("stopped", "a new job started before it finished")
        job = Job(key=key, title=title, projection=projection, run=self.run_id, mode=self.mode, unit=unit,
                  total=total, started=now(), rate=float(self.usage["rate_limit"]),
                  rate_after=int(self.usage["rate_after"]))
        self.job = job
        self.jobs.append(job)
        self.status["jobs"][key] = job.as_dict()
        self.log.event(f"**{title}** ({key}) started: {total} {unit}; projected {projection.calls} requests, "
                       f"{num(projection.credits)} credits, about {projection.tokens:,} tokens ({projection.basis})")
        self.save(md=False)
        return job

    def require(self, key: str, title: str) -> None:
        """Raise Held, the job skipped and logged, while the owner has not released it."""
        if key in self.holds:
            h = self.holds[key]
            self.held_skipped.append(key)
            self.skip(key, title, "held: waiting for the owner's review" + (f" (issue #{h['issue']})"
                                                                            if h.get("issue") else ""), "held")
            raise Held(key, h)

    def skip(self, key: str, title: str, why: str, state: str = "skipped") -> None:
        prev = self.status["jobs"].get(key, {})
        self.status["jobs"][key] = dict(prev, title=title, state=state, run=self.run_id, mode=self.mode,
                                        ended=now(), note=why)
        self.log.event(f"{title} ({key}) {state}: {why}")

    def charge(self, rec: Dict) -> None:
        """A request was made and logged (its calls.jsonl record): count it against the running job."""
        j = self.job
        if j is None:
            return
        credits = float(rec.get("credits") or 0)
        tokens = int(rec.get("est_tokens") or 0)
        j.calls += 1
        j.credits += credits
        j.tokens += tokens
        j.errors += rec.get("status") != "ok"
        model = rec.get("requested_model") or self.model
        price = self.price_for(model)
        priced = price.of(rec.get("prompt_chars") or 0)
        j.priced += priced
        j.priced_by[model] = j.priced_by.get(model, 0.0) + priced
        seen = self.seen.setdefault(model, [0, 0.0, 0.0])
        seen[0] += 1
        seen[1] += credits
        seen[2] += priced
        j.requests.append({"call": rec.get("call"), "at": rec.get("at", "")[11:19], "kind": rec.get("kind", ""),
                           "items": len(rec.get("items") or []), "status": rec.get("status", ""),
                           "retry": rec.get("retry", 0), "prompt_chars": rec.get("prompt_chars", 0),
                           "reply_chars": rec.get("reply_chars", 0), "tokens": tokens, "credits": credits,
                           "priced": round(priced, 4)})
        self.log.event(f"request {rec.get('call')} ({rec.get('kind')}, {len(rec.get('items') or [])} items"
                       f"{', retry' if rec.get('retry') else ''}): {rec.get('status')}, {credits:.3f} credits "
                       f"(priced {priced:.3f}), {rec.get('prompt_chars', 0):,} characters sent, "
                       f"{rec.get('reply_chars', 0):,} back, about {tokens:,} tokens; {j.key}: "
                       f"{usage_line(j.used(), j.projection.as_dict())}")
        if price.calibrate and seen[0] == j.rate_after and seen[2] > 0 and seen[1] > 0:
            self._calibrate(j, model)
        if priced and credits > float(self.usage["costly_call"]) * priced:
            j.costly += 1
            self.log.event(f"warning: request {rec.get('call')} cost {credits / priced:.1f} times its price "
                           f"({credits:.3f} against {priced:.3f} credits)")

    def _calibrate(self, j: Job, model: str) -> None:
        """A model with no billed history: its first requests in the run set its price. The job's projection was
        priced at the old prices: it follows by the change in the price of the requests the job has made so far."""
        n, credits, priced = self.seen[model]
        r = credits / priced
        p = self.prices[model]
        limit = float(self.usage.get("new_model_limit", DEFAULTS["new_model_limit"]))
        if r > limit:
            self.prices[model] = Price(p.per_call, p.per_char, f"{p.basis}; kept: its first {int(n)} requests cost "
                                       f"{r:.2f} times it, over new_model_limit {limit:g}", p.reply,
                                       calibrate=False, model=model)
            self.log.event(f"price of the model {model} not re-fitted: its first {int(n)} requests cost {r:.2f} times "
                           f"the price it was projected at, over new_model_limit {limit:g}; {j.key} is checked at "
                           f"the projected price")
            return
        self.prices[model] = Price(p.per_call * r, p.per_char * r,
                                   f"re-fitted from its first {int(n)} requests: {r:.2f} times the service's own "
                                   f"choice", p.reply, calibrate=False, model=model)
        self.seen[model] = [n, credits, priced * r]
        before = j.priced
        mine = j.priced_by.get(model, 0.0)
        j.priced_by[model] = mine * r
        j.priced = before + mine * (r - 1)
        old = j.projection.credits
        if before > 0:
            j.projection.credits = old * j.priced / before
        j.projection.basis = f"{j.projection.basis}; the model {model} {self.prices[model].basis}"
        self.log.event(f"price of the model {model} set from its first {int(n)} requests: {r:.2f} times the price "
                       f"it was projected at; {j.key}'s projection is now {num(j.projection.credits)} credits "
                       f"(was {num(old)})")

    def check(self) -> None:
        """After every logged request: raise Overrun when the running job is over its projection."""
        j = self.job
        if j is None or j.state != "running":
            return
        over = j.over()
        if over:
            self._overrun(j, over)

    def advance(self, n: int) -> None:
        if self.job:
            self.job.done += n

    def finish(self, note: str = "", state: str = "done") -> None:
        j = self.job
        if j is None:
            return
        j.state, j.note, j.ended = state, note, now()
        self.status["jobs"][j.key] = j.as_dict()
        self.log.event(f"{j.title} ({j.key}) {state}: {j.done} of {j.total} {j.unit}; "
                       f"{usage_line(j.used(), j.projection.as_dict())}" + (f"; {note}" if note else ""))
        self.job = None
        self.save(md=False)

    def finish_open(self, state: str, why: str) -> None:
        if self.job is not None:
            self.finish(why, state)

    def _overrun(self, j: Job, over: List[str]) -> None:
        j.state, j.ended = "set aside", now()
        self.overruns += 1
        review = f"{REVIEWS}/{now()[:10]}-run{safe(self.run_id)}-{safe(j.key)}.md"
        what = "; ".join(f"{w}: {self._pair(j, w)}" for w in over)
        j.note = f"over its projection ({what}); set aside, held until the owner releases it"
        alert = {"event": "overrun", "run": self.run_id, "at": j.ended, "mode": self.mode, "job": j.key,
                 "title": j.title, "over": over, "projected": {**j.projection.as_dict(), "rate_limit": j.rate},
                 "used": j.used(),
                 "progress": j.progress(), "basis": j.projection.basis,
                 "calls": [j.requests[0]["call"], j.requests[-1]["call"]] if j.requests else [],
                 "review": review,
                 "done": "stopped at once and set aside; the run's other jobs kept going; held until the owner "
                         "closes its GitHub issue"}
        append_jsonl(self.root / ALERTS, alert)
        append_jsonl(self.root / ERRORS, {"run": self.run_id, "at": j.ended, "kind": "overrun", "job": j.key,
                                          "message": f"{j.title}: {what}", "done": alert["done"]})
        self.holds[j.key] = {"since": j.ended, "run": self.run_id, "title": j.title, "issue": 0,
                             "why": f"over its projection: {what}", "review": review, "alert": alert}
        self.status["jobs"][j.key] = j.as_dict()
        self._write_review(j, alert)
        self.alerts.append(alert)
        self.log.event(f"**ALERT** {j.title} ({j.key}) went over its projection: {what}. Stopped at once and set "
                       f"aside; review file [{Path(review).name}](../alerts/{Path(review).name}); "
                       f"the next jobs go on" + (" (this is the run's last allowed overrun: its remaining AI jobs "
                                                 "stop)" if self.overruns >= int(self.usage["max_overruns_per_run"])
                                                 else ""))
        self.job = None
        self.save()
        raise Overrun(j, over, alert)

    @staticmethod
    def _pair(j: Job, what: str) -> str:
        p = j.projection
        if what == "credits":
            return f"{num(j.credits)} used, {num(p.credits)} projected"
        if what == "requests":
            return f"{j.calls} used, {p.calls} projected"
        if what == "credits a request":
            return (f"{j.credits / j.calls:.3f} on average over {j.calls} requests, {j.credits / j.priced:.2f} "
                    f"times their price of {j.priced / j.calls:.3f}; the limit is {j.rate:g} times")
        return f"about {j.tokens:,} used, {p.tokens:,} projected"

    def _write_review(self, j: Job, alert: Dict) -> None:
        path = self.root / alert["review"]
        path.parent.mkdir(parents=True, exist_ok=True)
        rows = ["| Call | Time | Kind | Items | Status | Retry | Characters sent | Back | Tokens (est.) | Credits | "
                "Priced at |", "|---|---|---|---|---|---|---|---|---|---|---|"]
        for r in j.requests:
            rows.append(f"| {r['call']} | {r['at']} | {r['kind']} | {r['items']} | {r['status']} | {r['retry']} | "
                        f"{r['prompt_chars']:,} | {r['reply_chars']:,} | {r['tokens']:,} | {r['credits']:.4f} | "
                        f"{r['priced']:.4f} |")
        errs = [e for e in read_jsonl(self.root / ERRORS) if e.get("run") == self.run_id
                and (not alert["calls"] or alert["calls"][0] <= (e.get("call") or 0) <= alert["calls"][-1])]
        text = [f"# Usage alert: {j.title} went over its projection", "",
                f"Run {self.run_id} ({PROCESS.get(self.mode, self.mode).lower()}), {alert['at'][:16].replace('T', ' ')}"
                f" UTC. **The job was stopped at once and set aside; every other job of the run kept going.** It is "
                f"held until the owner closes its GitHub issue (label `{LABEL}`), or releases it by hand with the "
                f"workflow's *release* input. Job key: `{j.key}`.", "",
                "## What went over", ""] + usage_table(alert, j.rate - 1) + ["",
                f"Over: {', '.join(alert['over'])}. Progress when stopped: {j.done} of {j.total} {j.unit}.", "",
                f"How the projection was made: {j.projection.basis}.", "",
                "## Every request of the job", "",
                "*Priced at* is what the projection expected that request to cost. A price change shows as credits "
                "well above it on every row; longer answers as many more characters back; trouble with the "
                "service as retries and statuses other than ok.", ""] + rows + [""]
        if errs:
            text += ["## Errors during the job", "", "| Kind | Call | What happened | What was done |",
                     "|---|---|---|---|"]
            text += [f"| {e.get('kind')} | {e.get('call', '')} | {str(e.get('message', '')).replace('|', '/')[:200]} "
                     f"| {e.get('done', '')} |" for e in errs]
            text.append("")
        text += ["## What to do", "",
                 "1. Read the rows above (and the run's file in `../runs/`) for the cause.",
                 "2. Fix what caused it, or raise the margin in `kit/judge/config.json` (`usage`), if the "
                 "projection was too tight.",
                 "3. Close the GitHub issue. The next run picks the job up again (a set-aside slice is staged "
                 "first, from where it stopped).", ""]
        path.write_text("\n".join(text), encoding="utf-8")
        prune(path.parent, KEEP_REVIEWS)

    # the end of the process ----------------------------------------------------------------------------------
    def close(self, stopped: str = "", summary: str = "") -> None:
        if self.job is not None:
            self.finish(f"stopped: {stopped or 'the process ended'}; the rest is done next run", "stopped")
        if summary:
            self.log.block(f"{PROCESS.get(self.mode, self.mode)}: summary", summary)
        runs = [r for r in self.status["runs"] if r.get("run") != self.run_id]
        mine = next((r for r in self.status["runs"] if r.get("run") == self.run_id), None) or {
            "run": self.run_id, "at": now(), "parts": {}}
        mine.setdefault("parts", {})[self.mode] = {
            "credits": round(sum(j.credits for j in self.jobs), 4), "calls": sum(j.calls for j in self.jobs),
            "jobs": len(self.jobs), "set_aside": [a["job"] for a in self.alerts], "held": self.held_skipped,
            "stopped": stopped}
        self.status["runs"] = (runs + [mine])[-KEEP_RUN_RECORDS:]
        self.save()

    def save(self, md: bool = True) -> None:
        save_status(self.root, self.status, self.run_id, md=md)


def save_status(root: Path, status: Dict, run_id: str = "", md: bool = True) -> None:
    root = Path(root)
    status["at"] = now()
    if run_id:
        status["run"] = run_id
    # keep the jobs of the last 8 runs and every held one
    recent = [r.get("run") for r in status.get("runs", [])][-8:] + [run_id]
    status["jobs"] = {k: j for k, j in status["jobs"].items() if j.get("run") in recent or k in status["holds"]}
    today = now()[:10]
    calls = [c for c in read_jsonl(root / CALLS) if str(c.get("at", "")).startswith(today)]
    status["today"] = {"date": today, "calls": len(calls),
                       "credits": round(sum(float(c.get("credits") or 0) for c in calls), 4)}
    status["result"] = headline(status)
    p = root / STATUS_JSON
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(status, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    if md:
        (root / STATUS_MD).write_text(status_page(root, status), encoding="utf-8")


# ── the owner's status page ─────────────────────────────────────────────────

def last_run(status: Dict) -> Dict:
    return status["runs"][-1] if status.get("runs") else {}


def headline(status: Dict) -> str:
    r = last_run(status)
    if not r:
        return "No AI job has run yet."
    aside = [k for part in r.get("parts", {}).values() for k in part.get("set_aside", [])]
    stopped = [p["stopped"] for p in r.get("parts", {}).values() if p.get("stopped")]
    failed = [STEP_WORDS.get(k, k) for k, v in status.get("steps", {}).get(r["run"], {}).items() if v == "failure"]
    if aside:
        names = ", ".join(status["jobs"].get(k, {}).get("title", k) for k in aside)
        many = len(aside) > 1
        them = "them" if many else "it"
        holds = [status["holds"][k] for k in aside if k in status.get("holds", {})]
        filed = [h for h in holds if h.get("issue")]
        unfiled = [h for h in holds if h.get("issue_error") and not h.get("issue")]
        if unfiled and not filed:
            how = f"no GitHub issue could be opened: after review, release {them} with the workflow's release input."
        elif unfiled:
            how = ("after review, close the GitHub issues that were opened, and release the others with the "
                   "workflow's release input.")
        elif holds and len(filed) == len(holds):
            how = f"close {'their GitHub issues' if many else 'its GitHub issue'} after review to release {them}."
        elif not holds:
            how = f"{them} {'were' if many else 'was'} released since."
        else:
            how = (f"the step Usage alerts opens a GitHub issue for {'each' if many else 'it'}; close it after review "
                   f"to release {them}.")
        out = (f"In run {r['run']}, {len(aside)} job{'s' if many else ''} went over {'their' if many else 'its'} "
               f"projection and {'were' if many else 'was'} set aside: {names}. Every other job kept going; " + how)
    elif not r.get("parts"):
        out = f"No AI job ran in run {r['run']}." + (f" {len(status['holds'])} held job"
                                                    f"{'s wait' if len(status['holds']) > 1 else ' waits'} for the "
                                                    f"owner's review." if status.get("holds") else "")
    elif status.get("holds"):
        out = (f"Nothing went over its projection in run {r['run']}. {len(status['holds'])} job"
               f"{'s wait' if len(status['holds']) > 1 else ' waits'} for the owner's review (held).")
    else:
        out = f"Every AI job of run {r['run']} stayed within its projection."
    if stopped:
        out += " Stopped early: " + "; ".join(stopped) + "."
    if failed:
        out += " A workflow step failed: " + ", ".join(failed) + "."
    return out


def status_page(root: Path, status: Dict) -> str:
    r = last_run(status)
    out = ["# The AI jobs: status, progress and errors", "",
           "Written by `kit/judge/run.py` after every part of every run of the Chain judge workflow; do not edit by "
           "hand. Every AI job gets a projection before it starts (its planned requests, priced from what the last "
           "requests cost, plus 30 %); a job that goes over it is stopped at once, set aside and held, GitHub opens "
           "an issue for it (label `usage-alert`) and the run shows as failed. Every other job keeps going. "
           "[README.md](README.md) explains each file.", "",
           "## Result first", "", f"**{status.get('result') or headline(status)}**", ""]
    if r:
        parts = r.get("parts", {})
        credits = sum(p.get("credits", 0) for p in parts.values())
        calls = sum(p.get("calls", 0) for p in parts.values())
        log = sorted((Path(root) / RUNS).glob(f"*-run{safe(r['run'])}.md"))
        out.append(f"- Last run: {r['run']}, {r.get('at', '')[:16].replace('T', ' ')} UTC "
                   f"({', '.join(parts) or 'no AI part'}): {num(credits)} credits in {calls} requests. "
                   + (f"Its every event: [runs/{log[0].name}](runs/{log[0].name})." if log else ""))
    t = status.get("today") or {}
    if t:
        out.append(f"- Today ({t.get('date')}, UTC): {num(t.get('credits', 0))} credits in {t.get('calls', 0)} "
                   f"requests, every run so far.")
    out.append(f"- Held jobs: {len(status.get('holds', {}))}" + (" (below)." if status.get("holds") else "."))
    errs = [e for e in read_jsonl(Path(root) / ERRORS) if r and e.get("run") == r.get("run")]
    out.append(f"- Errors in the last run: {len(errs)}" + (" (below)." if errs else "."))
    st = Path(root) / STAGER_STATE
    if st.is_file():
        try:
            summary = json.loads(st.read_text(encoding="utf-8")).get("summary", "")
            if summary:
                out.append(f"- The stager: {summary}")
        except ValueError:
            pass
    out.append("")
    if status.get("holds"):
        out += ["## Held jobs (waiting for the owner)", "",
                "Each was stopped over its projection. Read its review file, then close its GitHub issue to release "
                "it; the next run picks it up again. Without issues, release it with the workflow's *release* input "
                "(its key, or `all`).", "",
                "| Job | Since | Why | Issue | Review |", "|---|---|---|---|---|"]
        for k, h in status["holds"].items():
            rv = h.get("review", "")
            issue = (f"#{h['issue']}" if h.get("issue") else
                     f"not filed ({h['issue_error']}): release it with the workflow's release input"
                     if h.get("issue_error") else "opened by the step Usage alerts at the end of the run")
            out.append(f"| {h.get('title', k)} (`{k}`) | {h.get('since', '')[:16].replace('T', ' ')} | "
                       f"{h.get('why', '').replace('|', '/')} | {issue} | "
                       + (f"[{Path(rv).name}](alerts/{Path(rv).name})" if rv else "-") + " |")
        out.append("")
    out += ["## Jobs", "",
            "Progress, then use against the projection: AI credits, requests and estimated tokens (the service "
            "reports no tokens: a quarter of the characters sent and received).", "",
            "| Job | State | Run | Progress | Credits used / projected | Requests | Tokens (est.) | Errors | Note |",
            "|---|---|---|---|---|---|---|---|---|"]
    order = {"running": 0, "set aside": 1, "stopped": 2, "did not finish": 3, "held": 4, "skipped": 5, "done": 6}
    jobs = sorted(status.get("jobs", {}).items(), key=lambda kv: (kv[1].get("run", "") != (r or {}).get("run"),
                                                                    order.get(kv[1].get("state"), 9), kv[0]))
    for k, j in jobs:
        u, p, g = j.get("used") or {}, j.get("projected") or {}, j.get("progress") or {}
        cr = f"{num(u.get('credits', 0))} / {num(p.get('credits', 0))}" if p else "-"
        out.append(f"| {j.get('title', k)} (`{k}`) | {j.get('state', '')} | {j.get('run', '')} | "
                   + (f"{g.get('done', 0)} of {g.get('total', 0)} {g.get('unit', '')}" if g.get("total") else "-")
                   + f" | {cr} | " + (f"{u.get('calls', 0)} / {p.get('calls', 0)}" if p else "-") + " | "
                   + (f"{u.get('tokens', 0):,} / {p.get('tokens', 0):,}" if p else "-")
                   + f" | {j.get('errors', 0) if p else '-'} | {str(j.get('note', '')).replace('|', '/')} |")
    out.append("")
    steps = status.get("steps", {}).get((r or {}).get("run", ""), {})
    if steps:
        out += ["## The workflow's steps in the last run", "", "| Step | Outcome |", "|---|---|"]
        out += [f"| {STEP_WORDS.get(k, k)} | {v} |" for k, v in steps.items()]
        out.append("")
    if errs:
        out += ["## Errors in the last run, in plain words", "", "| When | What happened | What was done |",
                "|---|---|---|"]
        for e in errs[-15:]:
            what = ERROR_WORDS.get(e.get("kind", ""), e.get("kind", ""))
            msg = str(e.get("message", "")).replace("|", "/")[:160]
            out.append(f"| {str(e.get('at', ''))[11:16]} | {what}" + (f": {msg}" if msg else "") +
                       f" | {e.get('done', '')} |")
        out.append("")
    if status.get("released"):
        out += ["## Released lately", "", "| When | Job | How |", "|---|---|---|"]
        out += [f"| {x.get('at', '')[:16].replace('T', ' ')} | {x.get('title', x.get('job'))} | {x.get('how')} |"
                for x in status["released"][-8:]]
        out.append("")
    out += ["## Runs", "", "| Run | When (UTC) | Parts | Credits | Requests | Set aside | Held, skipped |",
            "|---|---|---|---|---|---|---|"]
    for x in reversed(status.get("runs", [])[-12:]):
        parts = x.get("parts", {})
        out.append(f"| {x['run']} | {x.get('at', '')[:16].replace('T', ' ')} | {', '.join(parts)} | "
                   f"{num(sum(p.get('credits', 0) for p in parts.values()))} | "
                   f"{sum(p.get('calls', 0) for p in parts.values())} | "
                   f"{', '.join(k for p in parts.values() for k in p.get('set_aside', [])) or '-'} | "
                   f"{', '.join(k for p in parts.values() for k in p.get('held', [])) or '-'} |")
    out += ["", "## Where everything is", "",
            "- `runs/`: one file a workflow run, every event in order (the newest 60 are kept).",
            "- `alerts.jsonl`: every overrun, filed issue, failure to file and release; `alerts/`: one review file "
            "an overrun, with every request the job made.",
            "- `status.json`: this page as data.",
            "- One level up: `REPORT.md` (the judge's findings), `calls.jsonl` (every request), `errors.jsonl` "
            "(every error), `decisions.jsonl`, `runs.json`, `stager.json`.", ""]
    return "\n".join(out)


def record_steps(root: Path, run_id: str, steps: Dict[str, str], env: Optional[Dict[str, str]] = None) -> Dict:
    """The workflow's step outcomes of this run, into status.json, STATUS.md and the run's file."""
    status = read_status(root)
    status["steps"] = {k: v for k, v in list(status.get("steps", {}).items())[-7:]}
    status["steps"][run_id] = steps
    if not any(r.get("run") == run_id for r in status["runs"]):
        status["runs"] = (status["runs"] + [{"run": run_id, "at": now(), "parts": {}}])[-KEEP_RUN_RECORDS:]
    log = RunLog(root, run_id, env)
    log.block("The workflow's steps", "\n".join(f"- {STEP_WORDS.get(k, k)}: {v}" for k, v in steps.items()))
    save_status(root, status, run_id)
    return status


# ── GitHub: the alerts as issues ─────────────────────────────────────────────

Http = Callable[[str, str, Optional[Dict]], Tuple[int, object]]


def github(env: Dict[str, str]) -> Optional[Http]:
    """A small client for the REST API with the workflow's own token; None where there is none."""
    token = env.get("GITHUB_TOKEN") or env.get("GH_TOKEN")
    repo = env.get("GITHUB_REPOSITORY")
    api = env.get("GITHUB_API_URL") or "https://api.github.com"
    if not token or not repo:
        return None

    def http(method: str, path: str, body: Optional[Dict] = None) -> Tuple[int, object]:
        req = urllib.request.Request(api + path.replace("{repo}", repo), method=method,
                                     data=json.dumps(body).encode("utf-8") if body is not None else None,
                                     headers={"Authorization": f"Bearer {token}",
                                              "Accept": "application/vnd.github+json",
                                              "X-GitHub-Api-Version": "2022-11-28", "User-Agent": "chain-judge"})
        try:
            with urllib.request.urlopen(req, timeout=30) as resp:
                raw = resp.read()
                return resp.status, json.loads(raw) if raw else None
        except urllib.error.HTTPError as e:
            try:
                return e.code, json.loads(e.read() or b"null")
            except ValueError:
                return e.code, None
        except (urllib.error.URLError, OSError, ValueError) as e:
            return 0, {"message": str(e)[:200]}
    return http


def open_alerts(http: Http) -> Optional[Dict[str, int]]:
    """{job key: issue number} of the open usage-alert issues; None when they cannot be read."""
    out: Dict[str, int] = {}
    for page in range(1, 11):
        code, data = http("GET", f"/repos/{{repo}}/issues?labels={LABEL}&state=open&per_page=100&page={page}", None)
        if code != 200 or not isinstance(data, list):
            return None
        for it in data:
            if isinstance(it, dict) and not it.get("pull_request"):
                m = MARKER.search(it.get("body") or "")
                if m:
                    out.setdefault(m.group(1), int(it.get("number") or 0))
        if len(data) < 100:
            break
    return out


def issue_body(alert: Dict, status: Dict, env: Dict[str, str], margin: float = DEFAULTS["margin"]) -> str:
    server, repo, branch = env.get("GITHUB_SERVER_URL", ""), env.get("GITHUB_REPOSITORY", ""), env.get("BRANCH", "")
    link = run_link(env, alert["run"])
    review = (f"{server}/{repo}/blob/{branch}/{alert['review']}" if server and repo and branch else "")
    others = [f"{j.get('title', k)}: {j.get('state')}" for k, j in status.get("jobs", {}).items()
              if j.get("run") == alert["run"] and k != alert["job"]]
    g = alert.get("progress") or {}
    return "\n".join([
        f"<!-- usage-alert job={alert['job']} -->",
        
        f"**{alert['title']}** went over its projection in run {alert['run']} and was stopped at once and set aside. "
        f"Every other job of the run kept going.", ""] + usage_table(alert, margin) + ["",
        f"- Over: {', '.join(alert['over'])}. Progress when stopped: {g.get('done', 0)} of {g.get('total', 0)} "
        f"{g.get('unit', '')}.",
        f"- When: {alert['at'][:16].replace('T', ' ')} UTC" + (f", [the run]({link})" if link else "") +
        (f" on branch `{branch}`" if branch else "") + ".",
        "- The review file, with every request of the job: " +
        (f"[{alert['review']}]({review})" if review else f"`{alert['review']}`") +
        f" (also in the run's artifact `chain-judge-{alert['run']}`).",
        f"- The run's other jobs: {'; '.join(others) if others else 'none after it'}.",
        f"- How the projection was made: {alert.get('basis') or 'not recorded'}.", "",
        f"**Close this issue after review to release the job**; the next run picks it up again (a set-aside slice "
        f"is staged first, from where it stopped). Until then every run skips it. Job key: `{alert['job']}`.", "",
        "Written by the Chain judge workflow (`kit/f7kit/observe.py`)."])


def file_alerts(root: Path, run_id: str, http: Optional[Http], env: Dict[str, str]) -> Dict:
    """Open a GitHub issue for every hold that has none yet (or comment on its open issue); record the number.
    Returns {"filed": [...], "failed": [...], "overruns": [alerts of this run]}."""
    root = Path(root)
    status = read_status(root)
    log = RunLog(root, run_id, env)
    log.section("Usage alerts (GitHub issues)")
    pending = {k: h for k, h in status["holds"].items() if not h.get("issue") and h.get("alert")}
    out: Dict = {"filed": [], "failed": [], "overruns": [a for a in read_jsonl(root / ALERTS)
                                                         if a.get("run") == run_id and a.get("event") == "overrun"]}
    if not pending:
        log.event("no new alert to file" + (f"; {len(status['holds'])} held job(s) already have an issue"
                                            if status["holds"] else ""))
    elif http is None:
        for k, h in pending.items():
            h["issue_error"] = "no GitHub token in this run"
            out["failed"].append(k)
            append_jsonl(root / ALERTS, {"event": "not filed", "run": run_id, "at": now(), "job": k,
                                         "title": h.get("title", k), "error": h["issue_error"]})
            log.event(f"not filed: {h.get('title', k)} ({k}): no GitHub token; it stays held")
    else:
        code, _ = http("POST", "/repos/{repo}/labels", {"name": LABEL, "color": "d93f0b",
                                                       "description": "An AI job of the Chain judge went over its "
                                                                      "projection: set aside until this is closed"})
        log.event(f"label {LABEL}: " + ("created" if code == 201 else "already there" if code == 422
                                        else f"HTTP {code}"))
        existing = open_alerts(http) or {}
        owner = env.get("GITHUB_REPOSITORY_OWNER", "")
        for key, h in pending.items():
            alert = h["alert"]
            body = issue_body(alert, status, env)
            if existing.get(key):
                code, data = http("POST", f"/repos/{{repo}}/issues/{existing[key]}/comments",
                                  {"body": "It happened again.\n\n" + body})
                number = existing[key] if code == 201 else 0
                how = "comment on its open issue"
            else:
                payload = {"title": f"Usage alert: {alert['title']} went over its projection", "body": body,
                           "labels": [LABEL]}
                if owner:
                    payload["assignees"] = [owner]
                code, data = http("POST", "/repos/{repo}/issues", payload)
                if code in (403, 422) and owner:          # the owner cannot be assigned here: open it without
                    code, data = http("POST", "/repos/{repo}/issues",
                                      {k: v for k, v in payload.items() if k != "assignees"})
                number = int(data.get("number") or 0) if code == 201 and isinstance(data, dict) else 0
                how = "new issue"
            if number:
                h["issue"] = number
                h.pop("issue_error", None)
                out["filed"].append((key, number))
                append_jsonl(root / ALERTS, {"event": "filed", "run": run_id, "at": now(), "job": key,
                                             "title": h.get("title", key), "issue": number, "how": how})
                log.event(f"filed: {h.get('title', key)} ({key}) as issue #{number} ({how})")
            else:
                msg = (data or {}).get("message", "") if isinstance(data, dict) else ""
                h["issue_error"] = f"HTTP {code}" + (f": {msg}"[:160] if msg else "")
                out["failed"].append(key)
                append_jsonl(root / ALERTS, {"event": "not filed", "run": run_id, "at": now(), "job": key,
                                             "title": h.get("title", key), "error": h["issue_error"]})
                log.event(f"not filed: {h.get('title', key)} ({key}): {h['issue_error']}; it stays held")
    save_status(root, status, run_id)
    return out


def annotations(result: Dict, status: Dict) -> List[str]:
    """GitHub's workflow commands: an error annotation for every overrun of this run, a warning per unfiled hold."""
    out = []
    for a in result["overruns"]:
        h = status["holds"].get(a["job"], {})
        used, proj = a["used"], a["projected"]
        out.append(f"::error title=Usage over projection::{a['title']} went over its projection on "
                   f"{over_words(a['over'])}: it used {num(used['credits'])} of {num(proj['credits'])} credits, "
                   f"{used['calls']} of {proj['calls']} requests and about {used['tokens']:,} of {proj['tokens']:,} "
                   f"tokens. Stopped and set aside. "
                   + (f"Issue #{h['issue']}: close it after review to release the job." if h.get("issue") else
                      "No issue could be opened (see the warning): after review, release it with the workflow's "
                      "release input."))
    for k in result["failed"]:
        h = status["holds"].get(k, {})
        out.append(f"::warning title=Usage alert not filed::{h.get('title', k)}: no issue was opened "
                   f"({h.get('issue_error', 'no reason given')}). It stays held: after review, release it with the "
                   f"workflow's release input ({k}).")
    return out
