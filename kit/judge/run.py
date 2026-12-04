"""The chain judge and stager, from the command line (the Chain judge workflow runs this).

    python3 kit/judge/run.py run      [--budget-minutes 25 --budget-calls 60 --budget-tokens 1500000 --budget-credits 40]
    python3 kit/judge/run.py golden   # the gate only
    python3 kit/judge/run.py measure  # the golden set under every variant in kit/judge/config.json
    python3 kit/judge/run.py stage    # the stager: the next queue slice, staged, then graded (see kit/f7kit/stager.py)
    python3 kit/judge/run.py report   # REPORT.md again from the logs
    python3 kit/judge/run.py claim --claim 3   # reserve the next 3 slices for Claude sessions (no service)
    python3 kit/judge/run.py lines    # chain-inbox/judge/lines/: every staged line as JSON (no service)
    python3 kit/judge/run.py find WORDS   # search those lines
    python3 kit/judge/run.py validate # every judge file against its schema in kit/judge/schemas/

The model: --model, else the repository variable JUDGE_MODEL (the workflow passes it), else "auto".
--fake answers every item with its expected verdicts (golden) or "cannot tell": a dry run with no service.
Exit code: 0 done (or stopped cleanly on its budget), 1 the gate failed, 2 a usage error.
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
                                     "validate"))
    ap.add_argument("words", nargs="*", help="find: the words a staged line must hold")
    ap.add_argument("--model", default=os.environ.get("JUDGE_MODEL") or judge.DEFAULT_MODEL)
    ap.add_argument("--variant", default=None)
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
    args = ap.parse_args(argv)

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
              f"{sum(f['lines'] for f in idx['folders'])} lines")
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
        return 1 if bad else 0
    if args.mode == "report":
        judge.write_report(ROOT, judge.Log(ROOT, args.run_id, args.model))
        return 0
    backend = fake_backend(ROOT) if args.fake else judge.CopilotCLI(model=args.model)
    budget = judge.Budget(minutes=args.budget_minutes, calls=args.budget_calls, tokens=args.budget_tokens,
                          credits=args.budget_credits)
    if args.mode == "stage":
        from f7kit import stager
        record = stager.run(ROOT, backend, args.model, args.run_id, budget, slices=args.slices, timeout=args.timeout)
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
    print(json.dumps({k: record.get(k) for k in ("gate", "stopped", "budget", "models")}, indent=1))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
