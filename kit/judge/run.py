"""The chain judge and stager, from the command line (the Chain judge workflow runs this).

    python3 kit/judge/run.py run      [--budget-minutes 25 --budget-calls 60 --budget-tokens 1500000 --budget-credits 40]
    python3 kit/judge/run.py golden   # the gate only
    python3 kit/judge/run.py measure  # the golden set under every variant in kit/judge/config.json
    python3 kit/judge/run.py stage    # the stager: the next queue slice, staged, then graded (see kit/f7kit/stager.py)
    python3 kit/judge/run.py report   # REPORT.md again from the logs
    python3 kit/judge/run.py claim --claim 3   # reserve the next 3 slices for Claude sessions (no service)
    python3 kit/judge/run.py lines    # chain-inbox/judge/lines/: every staged line as JSON (no service)
    python3 kit/judge/run.py find WORDS   # search those lines
    python3 kit/judge/run.py leftout  # chain-inbox/judge/log/left-out/: what the stager left out (no service)
    python3 kit/judge/run.py validate # every judge file against its schema in kit/judge/schemas/
    python3 kit/judge/run.py holds --env-file "$GITHUB_ENV"   # the held jobs, from the open usage-alert issues
    python3 kit/judge/run.py alert    # a GitHub issue for every job set aside over its projection (the workflow)
    python3 kit/judge/run.py status --steps tests=success,judge=failure   # the workflow's steps, into the log

The model: --model, else the repository variable JUDGE_MODEL (the workflow passes it), else "auto". The second
reading: JUDGE_SECOND_MODEL, else second_model in kit/judge/config.json, else the first model. Reasoning effort:
--effort, else JUDGE_EFFORT, else the service's default. Variant: --variant, else JUDGE_VARIANT, else the config's.
The workflow's dispatch inputs (model, second_model, effort, variant) set these for one run.
--fake answers every item with its expected verdicts (golden) or "cannot tell": a dry run with no service.
--budget-credits is what the whole workflow run may spend: a mode other than stage gets it less what the other modes
of the same --run-id have spent (chain-inbox/judge/runs.json; the stager's record is saved before the judge starts).
Every AI job has a usage projection (kit/f7kit/observe.py); the status page is chain-inbox/judge/log/STATUS.md.
Exit code: 0 done (or stopped cleanly on its budget, or skipped as held), 1 the gate failed, 2 a usage error,
3 a job went over its projection and was set aside (alert: an overrun in this run).
"""
from __future__ import annotations

import argparse
import json
import os
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "kit"))

from f7kit import judge  # noqa: E402


def fake_backend(root: Path) -> judge.FakeBackend:
    """A dry run: golden items get their expected verdicts, other lines 'cannot tell'; the stager's golden sections
    get their expected lines, other sections one [lead] line."""
    from f7kit import stager
    golden = {g.id: g.expected for g in judge.load_golden(root)}
    sg = {s["ref"]: s for s in json.loads((root / stager.GOLDEN).read_text(encoding="utf-8"))["sections"]}
    fb = judge.FakeBackend(model="dry-run")

    def call(prompt, timeout):
        if prompt.startswith(stager.RULES):
            secs = json.loads(prompt[len(stager.RULES):])
            out = []
            for s in secs:
                exp = sg.get(s["ref"], {}).get("expected") if s["heading"] == sg.get(s["ref"], {}).get("heading") \
                    else None
                lines = [{"data": " ".join(["dry run"] + e["figures"] + e["words"]), "label": e["label"]}
                         for e in exp] if exp else [{"data": "dry run: " + s["heading"][:60], "label": "[lead]"}]
                out.append({"ref": s["ref"], "lines": lines})
            text = json.dumps({"sections": out})
        else:
            items = json.loads(prompt[len(judge.RULES):])
            text = json.dumps({"items": [{"id": it["id"], **{v: {"v": golden.get(it["id"], {}).get(
                v, judge.UNSURE), "r": "dry run"} for v in judge.VERDICTS}} for it in items]})
        return judge.Reply(text=text, model="dry-run", input_tokens=len(prompt) // 4, output_tokens=len(text) // 4)
    fb.call = call
    return fb


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("mode", choices=("run", "golden", "measure", "stage", "report", "claim", "lines", "find",
                                     "leftout", "validate", "holds", "alert", "status"))
    ap.add_argument("words", nargs="*", help="find: the words a staged line must hold")
    ap.add_argument("--model", default=os.environ.get("JUDGE_MODEL") or judge.DEFAULT_MODEL)
    ap.add_argument("--variant", default=os.environ.get("JUDGE_VARIANT") or None)
    ap.add_argument("--effort", default=os.environ.get("JUDGE_EFFORT", ""),
                    choices=("", "none", "minimal", "low", "medium", "high", "xhigh", "max"),
                    help="the model's reasoning effort (Copilot CLI --reasoning-effort); empty: the service's default")
    ap.add_argument("--run-id", default=os.environ.get("GITHUB_RUN_ID") or time.strftime("local-%Y%m%dT%H%M%SZ",
                                                                                         time.gmtime()))
    ap.add_argument("--budget-minutes", type=float, default=25.0)
    ap.add_argument("--budget-calls", type=int, default=400)
    ap.add_argument("--budget-tokens", type=int, default=1_500_000)
    ap.add_argument("--budget-credits", type=float, default=40.0)
    ap.add_argument("--timeout", type=float, default=180.0, help="seconds a call may take")
    ap.add_argument("--fake", action="store_true", help="a dry run: no service is called")
    ap.add_argument("--summary", default=os.environ.get("GITHUB_STEP_SUMMARY"), help="append the summary here")
    ap.add_argument("--slices", type=int, default=0,
                    help="stage: how many queue slices this run (0: the ramp, kit/f7kit/stager.py slices_for_run)")
    ap.add_argument("--claim", type=int, default=0, metavar="N",
                    help="claim: reserve the next N slices for Claude sessions and print them (no service is called)")
    ap.add_argument("--env-file", default=None, help="holds: append JUDGE_HOLDS=... to this file ($GITHUB_ENV)")
    ap.add_argument("--steps", default="", help="status: the workflow's step outcomes, name=outcome,...")
    args = ap.parse_args(argv)
    from f7kit import observe

    if args.mode == "holds":
        http = github_client(dict(os.environ))
        got = observe.open_alerts(http) if http else None
        if got is None:
            print("The open usage-alert issues could not be read: the holds in chain-inbox/judge/log/status.json "
                  "stand.")
            return 0
        line = ",".join(f"{k}={n}" for k, n in sorted(got.items()))
        print(f"Held jobs (open usage-alert issues): {line or 'none'}")
        if args.env_file:
            with open(args.env_file, "a", encoding="utf-8") as fh:
                fh.write(f"JUDGE_HOLDS={line}\n")
        return 0
    if args.mode == "alert":
        env = dict(os.environ)
        result = observe.file_alerts(ROOT, args.run_id, github_client(env), env)
        status = observe.read_status(ROOT)
        notes = observe.annotations(result, status)
        for n in notes:
            print(n)
        text = ("### Usage alerts\n\n" + ("\n".join(f"- **{a['title']}** went over its projection "
                                                    f"on {observe.over_words(a['over'])}; set aside"
                                                    + (f", issue #{status['holds'].get(a['job'], {}).get('issue')}"
                                                       if status['holds'].get(a['job'], {}).get('issue') else "")
                                                    for a in result["overruns"]) or "- none in this run") +
                f"\n- held jobs: {len(status['holds'])}; the status page: chain-inbox/judge/log/STATUS.md\n")
        print(text)
        if args.summary:
            with open(args.summary, "a", encoding="utf-8") as fh:
                fh.write(text + "\n")
        return 3 if result["overruns"] else 0
    if args.mode == "status":
        steps = dict(part.split("=", 1) for part in args.steps.split(",") if "=" in part)
        st = observe.record_steps(ROOT, args.run_id, steps)
        print(st["result"])
        return 0

    if args.mode == "claim":
        from f7kit import stager
        got = stager.claim(ROOT, count=max(1, args.claim))
        for g in got:
            print(f"{g['slice']} (prefix {g['prefix']}, {len(g['sections'])} sections): chain-inbox/{g['slice']}/README.md")
        print(json.dumps(got, indent=1, ensure_ascii=False) if os.environ.get("CLAIM_JSON") else "")
        return 0
    if args.mode == "lines":
        from f7kit import staged_lines
        idx = staged_lines.write(ROOT)
        print(f"wrote {staged_lines.OUT}/: {len(idx['folders'])} folders, "
              f"{sum(f['lines'] for f in idx['folders'])} lines; the ones that did not pass in chain-inbox/rejected-data/")
        return 0
    if args.mode == "leftout":
        from f7kit import leftout
        t = leftout.write(ROOT)
        print(f"wrote {leftout.DIR}/: {t['sections']} sections, {t['left']} facts left out, "
              f"{t['silent']} not reported, {t['failed']} with no valid answer")
        return 0
    if args.mode == "find":
        from f7kit import staged_lines
        hits = staged_lines.find(ROOT, args.words)
        for h in hits:
            print(f"{h['id']:7} {h['status']:15} {h['label']:10} {h['data'][:110]}  ({h['file']}:{h['row']})")
        print(f"{len(hits)} lines")
        return 0
    if args.mode == "validate":
        from f7kit import schemas
        res = schemas.validate_all(ROOT)
        bad = {f: p for f, p in res.items() if p}
        for f, p in res.items():
            print(f"{'ok  ' if not p else 'FAIL'} {f}" + (f": {len(p)} problems" if p else ""))
            for x in p[:10]:
                print("     " + x)
        if os.environ.get("GITHUB_ACTIONS") == "true":       # the workflow's run: into the run's log too
            observe.RunLog(ROOT, args.run_id).block(
                "The schema check", f"{len(res) - len(bad)} files pass their schemas, {len(bad)} do not"
                + "".join(f"\n- {f}: " + "; ".join(p[:3]) for f, p in bad.items())
                + ("\n\nNothing is committed while a file fails." if bad else ""))
        return 1 if bad else 0
    if args.mode == "report":
        judge.write_report(ROOT, judge.Log(ROOT, args.run_id, args.model))
        return 0
    variants = judge.config(ROOT)["variants"]
    if args.variant and args.variant not in variants:
        print(f"no variant {args.variant!r}: the config has {', '.join(variants)}", file=sys.stderr)
        return 2
    backend = fake_backend(ROOT) if args.fake else judge.CopilotCLI(model=args.model, effort=args.effort)
    credits = args.budget_credits
    if args.mode != "stage":      # one workflow run spends at most --budget-credits: what the stager spent comes off
        credits = max(0.0, credits - judge.spent_in_run(ROOT, args.run_id, args.mode))
    budget = judge.Budget(minutes=args.budget_minutes, calls=args.budget_calls, tokens=args.budget_tokens,
                          credits=credits)
    if args.mode == "stage":
        from f7kit import stager
        record = stager.run(ROOT, backend, args.model, args.run_id, budget, slices=args.slices, timeout=args.timeout)
        record["mode"] = "stage"
        text = stager.step_summary(record)
        ok = record.get("gate", False)
    else:
        record = judge.run(ROOT, backend, args.model, args.run_id, budget, mode=args.mode, variant=args.variant)
        text = judge.step_summary(record)
        ok = record.get("gate", False)
    print(text)
    if args.summary:
        with open(args.summary, "a", encoding="utf-8") as fh:
            fh.write(text + "\n")
    print(json.dumps({k: record.get(k) for k in ("gate", "stopped", "budget", "models", "set_aside", "held")},
                     indent=1))
    return exit_code(record, ok)


def github_client(env: dict):
    """The REST client with the workflow's token, only in a checkout of the repository (it has .git): a test's
    scratch copy never reads or opens an issue, whatever token its environment holds."""
    from f7kit import observe
    if not (ROOT / ".git").exists():
        return None
    return observe.github(env)


def exit_code(record: dict, ok: bool) -> int:
    """3 when a job went over its projection (it is set aside; the workflow's alert step raises it); 1 when the gate
    was graded and failed; 0 otherwise, a run whose gate job is held included (the owner's alert is open)."""
    if record.get("set_aside"):
        return 3
    if ok:
        return 0
    graded = record.get("golden") if record.get("mode") != "stage" else record.get("stager_gate")
    return 1 if graded else 0


if __name__ == "__main__":
    sys.exit(main())
