"""The chain judge, offline: a fake model stands in for the service (schema, retry, timeout, budget, resume, gate)."""
import json
import re
import os
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from f7kit import judge  # noqa: E402
from f7kit.chain import Chain  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
CHAIN = Chain()

STAGED = """# A test slice

| ID | Data | Label | Source | Belongs to |
|---|---|---|---|---|
| ZD1 | The source says 42 frames a second on a test rig | [other] | [notes.md](notes.md), "Speed" | link 7 |
| ZD2 | A second line, 7 MB on the same rig | [other] | [notes.md](notes.md), "Speed" | link 7 |
| ZD3 | A third line with no stored source | [lead] | owner's chat | link 7 |
"""
NOTES = "# Notes\n\n## Speed\n\nThe test rig ran 42 frames a second and used 7 MB.\n"


def answer_all(verdict):
    def answer(items):
        return {"items": [{"id": it["id"], **{v: {"v": verdict, "r": "test"} for v in judge.VERDICTS}}
                          for it in items]}
    return answer


def expected_answers(golden, wrong=()):
    """Answer every golden item as expected, except the (id, verdict) pairs in `wrong`."""
    exp = {g.id: g.expected for g in golden}

    def answer(items):
        out = []
        for it in items:
            row = {"id": it["id"]}
            for v in judge.VERDICTS:
                want = exp.get(it["id"], {}).get(v, judge.UNSURE)
                if (it["id"], v) in wrong:
                    want = judge.FAIL if want != judge.FAIL else judge.PASS
                row[v] = {"v": want, "r": "test"}
            out.append(row)
        return {"items": out}
    return answer


class Sandbox(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp(prefix="judge-test-"))
        (self.tmp / "kit/judge/golden").mkdir(parents=True)
        shutil.copy(ROOT / judge.GOLDEN, self.tmp / judge.GOLDEN)
        shutil.copy(ROOT / judge.CONFIG, self.tmp / judge.CONFIG)
        slice_dir = self.tmp / "chain-inbox/2026-12-04-queue-test-link7"
        slice_dir.mkdir(parents=True)
        (slice_dir / "README.md").write_text(STAGED, encoding="utf-8")
        (slice_dir / "notes.md").write_text(NOTES, encoding="utf-8")
        self.golden = judge.load_golden(self.tmp)

    def tearDown(self):
        shutil.rmtree(self.tmp, ignore_errors=True)

    def run_judge(self, backend, budget=None, mode="run"):
        return judge.run(self.tmp, backend, "fake", "r1" if not hasattr(self, "n") else f"r{self.n}",
                         budget or judge.Budget(), mode=mode, chain=CHAIN, sleep=lambda s: None)


class ReplyTest(unittest.TestCase):
    def test_a_good_reply_passes_the_schema(self):
        obj = {"items": [{"id": "A", **{v: {"v": "pass", "r": "ok"} for v in judge.VERDICTS}}]}
        self.assertEqual(judge.check_reply(obj, ["A"])["A"]["label"], ("pass", "ok"))

    def test_json_inside_a_code_fence_is_read(self):
        text = "Here:\n```json\n{\"items\": []}\n```"
        self.assertEqual(judge.extract_json(text), {"items": []})

    def test_bad_replies_are_errors(self):
        with self.assertRaises(judge.ReplyError) as e:
            judge.extract_json("no json here")
        self.assertEqual(e.exception.kind, "bad json")
        bad = {"items": [{"id": "A", "label": {"v": "maybe", "r": ""}}]}
        with self.assertRaises(judge.ReplyError) as e:
            judge.check_reply(bad, ["A"])
        self.assertEqual(e.exception.kind, "schema")
        with self.assertRaises(judge.ReplyError):
            judge.check_reply({"items": []}, ["A"])          # an asked item is missing

    def test_cannot_tell_is_accepted_in_any_spelling(self):
        obj = {"items": [{"id": "A", **{v: {"v": "Cannot_Tell", "r": "x"} for v in judge.VERDICTS}}]}
        self.assertEqual(judge.check_reply(obj, ["A"])["A"]["chain"][0], judge.UNSURE)

    def test_the_schema_file_matches_the_code(self):
        on_disk = json.loads((ROOT / "kit/judge/schemas/reply.schema.json").read_text(encoding="utf-8"))
        self.assertEqual(on_disk, judge.SCHEMA)

    def test_nothing_private_is_logged(self):
        text = judge.scrub("token ghs_abcdefghijklmnopqrstuvwxyz0123 at /home/runner/work/x.txt by a@b.com")
        self.assertNotIn("ghs_", text)
        self.assertNotIn("/home/", text)
        self.assertNotIn("a@b.com", text)

    def test_facts_that_look_private_are_kept(self):
        """A HIDL name, a driver string and the phone's /data/local/tmp are facts the stager stages and the judge reads
        in its sources: scrub must not turn them into [address] or [path]."""
        for fact in ("vendor.samsung.hardware.thermal@1.0-service", "android.hardware.thermal@2.0::IThermal",
                     "driver V@0800.72, then V@0800.39", "adb push f7probe /data/local/tmp/f7probe",
                     "the runner's own /tmp/f7-logs/run.log", "docs.example.com/nav/home/x.html"):
            self.assertEqual(judge.scrub(fact), fact)
        self.assertEqual(judge.scrub("read /tmp/claude-x/s/notes.txt"), "read [path]/notes.txt")

    def test_the_cli_event_stream_is_parsed(self):
        events = [
            {"type": "assistant.message", "data": {"content": "{\"items\": []}"}},
            {"type": "assistant.usage", "data": {"model": "m1", "inputTokens": 100, "outputTokens": 20,
                                                 "cacheReadTokens": 50, "duration": 900}},
            {"type": "session.usage_checkpoint", "data": {"totalNanoAiu": 2_500_000_000}},
        ]
        r = judge.parse_events("\n".join(json.dumps(e) for e in events))
        self.assertEqual((r.text, r.model, r.input_tokens, r.output_tokens, r.credits, r.latency_ms),
                         ("{\"items\": []}", "m1", 100, 20, 2.5, 900))
        err = judge.parse_events(json.dumps({"type": "session.error", "data": {
            "errorType": "rate_limit", "message": "slow down, retry after 12 seconds", "statusCode": 429}}))
        self.assertEqual((err.ok, err.error, err.retry_after), (False, "rate limit", 12.0))
        self.assertEqual(judge.parse_events("plain words").text, "plain words")


class TrialSettingsTest(unittest.TestCase):
    """The settings a trial can change without code: the model, the second reading's model, the reasoning effort."""

    def fake_cli(self, takes_effort: bool) -> str:
        d = Path(tempfile.mkdtemp(prefix="judge-cli-"))
        self.addCleanup(shutil.rmtree, d, True)
        exe = d / "copilot"
        exe.write_text("#!/usr/bin/env python3\nimport json, sys\n"
                       f"if '--reasoning-effort' in sys.argv and not {takes_effort}:\n"
                       "    sys.stderr.write(\"error: unknown option '--reasoning-effort'\\n\"); sys.exit(1)\n"
                       "print(json.dumps({'type': 'assistant.message', 'data': {'content': json.dumps(sys.argv[3:])}}))\n",
                       encoding="utf-8")
        exe.chmod(0o755)
        return str(exe)

    def test_the_effort_is_passed_and_dropped_when_refused(self):
        cli = judge.CopilotCLI(model="m-x", exe=self.fake_cli(True), effort="high")
        args = json.loads(cli.call("p", 30).text)
        self.assertEqual(args[args.index("--model") + 1], "m-x")
        self.assertEqual(args[args.index("--reasoning-effort") + 1], "high")
        self.assertEqual(cli.requested_model, "m-x")
        cli = judge.CopilotCLI(model="auto", exe=self.fake_cli(False), effort="high")
        reply = cli.call("p", 30)
        self.assertTrue(reply.ok)
        args = json.loads(reply.text)
        self.assertNotIn("--reasoning-effort", args)
        self.assertNotIn("--model", args)                # auto: the service picks
        self.assertEqual((cli.effort, cli.profile_index), ("", 0))  # the effort went, not the JSON profile
        self.assertIn("reasoning-effort", cli.effort_dropped)

    def test_the_gate_key_follows_the_second_model_and_the_effort(self):
        cfg = judge.config(ROOT)
        base = judge.gate_key(ROOT, cfg, "b15", "auto")
        self.assertEqual(base, judge.gate_key(ROOT, cfg, "b15", "auto", cfg.get("second_model", ""), ""))
        self.assertNotEqual(base, judge.gate_key(ROOT, cfg, "b15", "auto", "m-y"))
        self.assertNotEqual(base, judge.gate_key(ROOT, cfg, "b15", "auto", None, "high"))
        self.assertNotEqual(base, judge.gate_key(ROOT, cfg, "b15", "m-x"))


class GoldenTest(unittest.TestCase):
    def test_the_golden_set_has_its_shape(self):
        golden = judge.load_golden(ROOT)
        self.assertGreaterEqual(len(golden), 120)          # the owner's floor, 4 Dec
        self.assertEqual(len(golden), 170)                  # 143 on 4 Dec; 27 added 5 Dec (U17, the Fold 7 labels)
        test = [g for g in golden if g.split == "test"]
        self.assertEqual(sorted(g.kind for g in test).count("good"), 24)
        self.assertEqual(sorted(g.kind for g in test).count("bad"), 36)
        self.assertEqual(sorted(g.kind for g in test).count("cannot_tell"), 32)
        # enough test items for the gate: each question has at least 13 items whose right answer is not "pass"
        for v in judge.VERDICTS:
            self.assertGreaterEqual(sum(1 for g in test if g.expected[v] != judge.PASS), 7 if v == "one_fact" else 9, v)
        unsure = [g for g in golden if any(v == judge.UNSURE for v in g.expected.values())]
        # three label faults also teach the chain question: their words name no unit, so their wrong label names it,
        # and the chain's line is another unit of the same model (cannot tell); no other bad item has a cannot tell
        mixed = {"B62", "B64", "B69"}
        self.assertEqual(sorted(g.id for g in unsure if g.kind != "cannot_tell"), sorted(mixed))
        for g in golden:
            if g.id in mixed:
                self.assertEqual((g.kind, g.fault, g.expected["label"], g.expected["chain"]),
                                 ("bad", "label", judge.FAIL, judge.UNSURE), g.id)
        self.assertTrue(all(g.expected["one_fact"] != judge.UNSURE for g in golden))
        for g in golden:
            self.assertTrue(g.source_text.strip(), g.id)
            for c in g.candidates:
                self.assertIn(c["id"], CHAIN.rows, g.id)

    def test_at_least_one_item_in_five_teaches_cannot_tell(self):
        # the owner's floor (4 Dec): at least 20 % of the set, and of each split, has "cannot tell" as its right
        # answer on one question; the set holds 30 %
        golden = judge.load_golden(ROOT)
        for split in ("train", "test", None):
            some = [g for g in golden if split is None or g.split == split]
            share = sum(1 for g in some if g.kind == "cannot_tell") / len(some)
            self.assertGreaterEqual(share, judge.CANNOT_TELL_FLOOR, split)
        self.assertGreaterEqual(sum(1 for g in golden if g.kind == "cannot_tell") / len(golden), 0.30)
        for g in golden:                                    # each one on its own question, the others answerable
            if g.kind == "cannot_tell":
                self.assertEqual(g.expected[g.fault], judge.UNSURE, g.id)
        counts = {v: sum(1 for g in golden if g.kind == "cannot_tell" and g.fault == v) for v in judge.VERDICTS}
        self.assertEqual(counts, {"label": 20, "one_fact": 0, "faithful": 17, "chain": 14})

    def test_scores_count_cannot_tell_both_ways(self):
        golden = judge.load_golden(ROOT)
        perfect = {g.id: {v: (g.expected[v], "") for v in judge.VERDICTS} for g in golden}
        self.assertTrue(judge.score(golden, perfect)["gate"])
        guessing = {g.id: {v: (judge.PASS if g.expected[v] == judge.UNSURE else g.expected[v], "")
                           for v in judge.VERDICTS} for g in golden}
        sc = judge.score(golden, guessing)
        self.assertLess(sc["all"]["faithful"]["agree"], 1.0)
        self.assertEqual(sc["all"]["faithful"]["cannot_tell_agree"], 0.0)
        hedging = {g.id: {v: (judge.UNSURE, "") for v in judge.VERDICTS} for g in golden}
        self.assertFalse(judge.score(golden, hedging)["gate"])


class RunTest(Sandbox):
    def test_the_gate_passes_and_the_staged_lines_are_graded(self):
        rec = self.run_judge(judge.FakeBackend(answer=expected_answers(self.golden)))
        self.assertTrue(rec["gate"])
        self.assertEqual(rec["staged"]["graded"], 3)
        latest = json.loads((self.tmp / "chain-inbox/judge/latest.json").read_text(encoding="utf-8"))["lines"]
        self.assertEqual(sorted(latest), ["ZD1", "ZD2", "ZD3"])
        report = (self.tmp / "chain-inbox/judge/REPORT.md").read_text(encoding="utf-8")
        self.assertIn("the gate **passed**", report)

    def test_a_failed_gate_writes_no_verdicts(self):
        test_ids = [g.id for g in self.golden if g.split == "test"]
        miss = len(test_ids) // 10 + 1                           # one miss past what 90 % allows (92 items: 10)
        self.assertLess((len(test_ids) - miss) / len(test_ids), judge.GATE)
        wrong = {(i, "label") for i in test_ids[:miss]}
        rec = self.run_judge(judge.FakeBackend(answer=expected_answers(self.golden, wrong)))
        self.assertFalse(rec["gate"])
        self.assertIn("gate failed", rec["stopped"])
        decisions = judge.Log(self.tmp, "x", "fake").read("decisions")
        self.assertFalse([d for d in decisions if d["kind"] == "staged"])
        self.assertTrue([d for d in decisions if d["kind"] == "golden"])   # the misses are logged
        runs = json.loads((self.tmp / "chain-inbox/judge/runs.json").read_text(encoding="utf-8"))["runs"]
        self.assertEqual(len(runs), 1)

    def test_a_model_the_service_does_not_offer_stops_the_run_at_once(self):
        gone = judge.Reply(ok=False, error="cli", message='Execution failed: Model "gpt-6-luna" is not available.')
        fb = judge.FakeBackend(replies=[gone] * 50)
        rec = self.run_judge(fb)
        self.assertEqual(len(fb.prompts), 1)
        self.assertIn("the model gpt-6-luna is not available", rec["stopped"])
        self.assertFalse(rec["gate"])

    def test_a_bad_reply_is_retried_once_then_cannot_tell(self):
        items = [judge.Item(id="X1", data="d", label="[doc]", source_text="s", candidates=[])]
        log = judge.Log(self.tmp, "r", "fake")
        good = {"items": [{"id": "X1", **{v: {"v": "pass", "r": "ok"} for v in judge.VERDICTS}}]}
        fb = judge.FakeBackend(replies=["not json", good])
        res = judge.grade(items, fb, log, judge.Budget(), judge.Settings(batch=1), "staged")
        self.assertEqual(res["X1"]["label"][0], "pass")
        self.assertEqual(len(fb.prompts), 2)
        fb = judge.FakeBackend(replies=["not json", "still not json"])
        res = judge.grade(items, fb, log, judge.Budget(), judge.Settings(batch=1), "staged")
        self.assertEqual(res["X1"]["faithful"][0], judge.UNSURE)
        errors = log.read("errors")
        self.assertEqual([e["done"].split(";")[0] for e in errors][-2:],
                         ["retried once", "after one retry: 'cannot tell', graded again next run"])

    def test_a_partial_reply_retries_only_the_missing_items(self):
        items = [judge.Item(id=f"X{n}", data="d", label="[doc]", source_text="s", candidates=[]) for n in (1, 2)]
        one = lambda i: {"id": i, **{v: {"v": "fail", "r": "no"} for v in judge.VERDICTS}}
        fb = judge.FakeBackend(replies=[{"items": [one("X1")]}, {"items": [one("X2")]}])
        res = judge.grade(items, fb, judge.Log(self.tmp, "r", "fake"), judge.Budget(),
                          judge.Settings(batch=2), "staged")
        self.assertEqual(res["X2"]["chain"][0], "fail")
        self.assertNotIn('"id":"X1"', fb.prompts[1])

    def test_a_timeout_is_cannot_tell_and_graded_again_next_run(self):
        timeout = judge.Reply(ok=False, error="timeout", message="no reply in 1 s")
        seq = []

        def backend_call(prompt, t):
            seq.append(prompt)
            if "ZD1" in prompt and len([p for p in seq if "ZD1" in p]) == 1:
                return timeout
            return judge.FakeBackend(answer=expected_answers(self.golden)).call(prompt, t)
        fb = judge.FakeBackend()
        fb.call = backend_call
        self.n = 1
        rec = self.run_judge(fb)
        latest = json.loads((self.tmp / "chain-inbox/judge/latest.json").read_text(encoding="utf-8"))["lines"]
        self.assertTrue(latest["ZD1"]["error"])
        self.assertEqual(latest["ZD1"]["verdicts"]["label"]["v"], judge.UNSURE)
        self.n = 2
        rec = self.run_judge(fb)
        self.assertEqual(rec["staged"]["todo_at_start"], 3)       # the timed-out batch is due again
        latest = json.loads((self.tmp / "chain-inbox/judge/latest.json").read_text(encoding="utf-8"))["lines"]
        self.assertFalse(latest["ZD1"]["error"])

    def test_resume_skips_lines_already_graded(self):
        fb = judge.FakeBackend(answer=expected_answers(self.golden))
        self.n = 1
        self.run_judge(fb)
        self.n = 2
        rec = self.run_judge(fb)
        self.assertEqual(rec["staged"]["todo_at_start"], 0)
        p = self.tmp / "chain-inbox/2026-12-04-queue-test-link7/README.md"
        p.write_text(p.read_text(encoding="utf-8").replace("42 frames", "43 frames"), encoding="utf-8")
        self.n = 3
        rec = self.run_judge(fb)
        self.assertEqual(rec["staged"]["todo_at_start"], 1)       # only the changed line

    def test_a_row_that_only_names_a_staged_line_is_not_graded(self):
        """A "Line | Change | From" table names ZD1 but defines nothing: it is not a second ZD1 with no data, graded
        again on every run (chain-inbox/pool/DATES.md and three READMEs had 26 such rows on 5 Dec 2026)."""
        from f7kit import staged_lines
        notes = self.tmp / "chain-inbox/2026-12-04-zz-notes"
        notes.mkdir(parents=True)
        (notes / "README.md").write_text(
            "# Notes\n\n| Line | Change | From |\n|---|---|---|\n| ZD1 | read again | x |\n", encoding="utf-8")
        for items in (judge.staged_items_bare(self.tmp), judge.staged_items(self.tmp, CHAIN)):
            self.assertEqual([i.id for i in items], ["ZD1", "ZD2", "ZD3"])
            self.assertTrue(all(i.data for i in items))
        recs = [r for v in staged_lines.collect(self.tmp).values() for r in v]
        self.assertEqual([(r["id"], r["file"]) for r in recs if r["id"] == "ZD1"],
                         [("ZD1", "chain-inbox/2026-12-04-queue-test-link7/README.md")])
        fb = judge.FakeBackend(answer=expected_answers(self.golden))
        self.n = 1
        self.run_judge(fb)
        self.n = 2
        rec = self.run_judge(fb)
        self.assertEqual((rec["staged"]["todo_at_start"], rec["staged"]["graded"]), (0, 0))
        latest = json.loads((self.tmp / "chain-inbox/judge/latest.json").read_text(encoding="utf-8"))["lines"]
        self.assertTrue(latest["ZD1"]["where"].startswith("chain-inbox/2026-12-04-queue-test-link7/README.md:"))

    def test_one_workflow_run_spends_its_credits_once(self):
        """The stager and the judge of one workflow run share its credits: the judge gets what the stager left."""
        runs = [{"run": "r1", "mode": "stage", "budget": {"used_credits": 3.5}},
                {"run": "r1", "mode": "run", "budget": {"used_credits": 9.0}},
                {"run": "r2", "mode": "stage", "budget": {"used_credits": 7.25}},
                {"run": "r2", "mode": "run", "budget": {}}]
        self.assertEqual(judge.spent_in_run(self.tmp, "r1", "run"), 0.0)          # no runs.json yet
        (self.tmp / judge.JUDGE_DIR).mkdir(parents=True)
        (self.tmp / judge.JUDGE_DIR / judge.LOGS["runs"]).write_text(json.dumps({"runs": runs}), encoding="utf-8")
        self.assertEqual(judge.spent_in_run(self.tmp, "r1", "run"), 3.5)
        self.assertEqual(judge.spent_in_run(self.tmp, "r1", "stage"), 9.0)
        self.assertEqual(judge.spent_in_run(self.tmp, "r2", "run"), 7.25)
        self.assertEqual(judge.spent_in_run(self.tmp, "r2", "stage"), 0.0)
        self.assertEqual(judge.spent_in_run(self.tmp, "r3", "run"), 0.0)
        # kit/judge/run.py builds the judge's budget from it: 5 credits for run r4, of which its stager spent 3.5
        import contextlib
        import importlib.util
        import io
        from f7kit import stager
        runs.append({"run": "r4", "mode": "stage", "budget": {"used_credits": 3.5}})
        (self.tmp / judge.JUDGE_DIR / judge.LOGS["runs"]).write_text(json.dumps({"runs": runs}), encoding="utf-8")
        shutil.copy(ROOT / stager.GOLDEN, self.tmp / stager.GOLDEN)
        spec = importlib.util.spec_from_file_location("judge_run", ROOT / "kit/judge/run.py")
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        mod.ROOT = self.tmp
        with contextlib.redirect_stdout(io.StringIO()):
            mod.main(["golden", "--fake", "--run-id", "r4", "--budget-credits", "5", "--summary", ""])
        saved = json.loads((self.tmp / judge.JUDGE_DIR / judge.LOGS["runs"]).read_text(encoding="utf-8"))["runs"]
        self.assertEqual([r["budget"]["credits"] for r in saved if (r["run"], r["mode"]) == ("r4", "golden")], [1.5])

    def test_the_budget_stops_the_run_cleanly(self):
        fb = judge.FakeBackend(answer=expected_answers(self.golden))
        rec = self.run_judge(fb, budget=judge.Budget(calls=3))
        self.assertEqual(rec["stopped"], "budget: calls")
        self.assertEqual(len(fb.prompts), 3)
        self.assertTrue((self.tmp / "chain-inbox/judge/runs.json").is_file())

    def test_a_rate_limit_backs_off_then_a_quota_stops(self):
        items = [judge.Item(id="X1", data="d", label="[doc]", source_text="s", candidates=[])]
        good = {"items": [{"id": "X1", **{v: {"v": "pass", "r": "ok"} for v in judge.VERDICTS}}]}
        waits = []
        limited = judge.Reply(ok=False, error="rate limit", message="429", retry_after=7)
        fb = judge.FakeBackend(replies=[limited, good])
        s = judge.Settings(batch=1, sleep=waits.append)
        res = judge.grade(items, fb, judge.Log(self.tmp, "r", "fake"), judge.Budget(), s, "staged")
        self.assertEqual((waits, res["X1"]["label"][0]), ([7], "pass"))
        fb = judge.FakeBackend(replies=[judge.Reply(ok=False, error="quota", message="402")])
        with self.assertRaises(judge.Stop):
            judge.grade(items, fb, judge.Log(self.tmp, "r", "fake"), judge.Budget(), s, "staged")

    def test_measure_grades_every_variant(self):
        fb = judge.FakeBackend(answer=expected_answers(self.golden))
        rec = self.run_judge(fb, mode="measure")
        self.assertEqual(sorted(rec["golden"]), ["b15", "b5"])
        self.assertLess(rec["golden"]["b15"]["used"]["calls"], rec["golden"]["b5"]["used"]["calls"])
        self.assertIn("Variants measured", (self.tmp / "chain-inbox/judge/REPORT.md").read_text(encoding="utf-8"))

    def test_sources_are_cut_to_the_cited_section(self):
        items = judge.staged_items(self.tmp, CHAIN)
        by_id = {i.id: i for i in items}
        self.assertIn("42 frames", by_id["ZD1"].source_text)
        self.assertEqual(by_id["ZD3"].source_text, "")
        self.assertIn("not stored", by_id["ZD3"].source_how)

class PrecisionTest(Sandbox):
    """The precision layer of 4 Dec: script checks, the second opinion on a pass, pass precision in the gate,
    the same-day gate, the lines files and the schemas."""

    def test_the_script_never_doubts_a_right_golden_answer(self):
        from f7kit import linechecks
        for g in self.golden:
            got = linechecks.check(g.data, g.label, g.source_text, g.candidates)
            for v, (effect, why) in got.items():
                if effect == "fail":
                    self.assertEqual(g.expected[v], judge.FAIL, (g.id, v, why))
                if effect == "veto":
                    self.assertNotEqual(g.expected[v], judge.PASS, (g.id, v, why))

    def test_the_script_catches_a_dropped_unit_and_a_changed_figure(self):
        from f7kit import linechecks
        src = "The scene took 19.2 ms on Turnip against 2.1 ms on Qualcomm's driver."
        c = linechecks.check("The scene took 19.2 on Turnip against 2.1 on Qualcomm's driver", "[8E]", src, [])
        self.assertEqual(c["one_fact"][0], "fail")
        c = linechecks.check("The scene took 19.7 ms on Turnip", "[8E]", src, [])
        self.assertEqual(c["faithful"][0], "veto")
        c = linechecks.check("The scene took 19.2 ms on Turnip against 2.1 ms on Qualcomm's driver", "[8E]", src, [])
        self.assertEqual({e for e, _ in c.values()}, {""})

    def test_the_three_device_labels_never_overlap(self):
        # The owner's rule of 5 Dec: [F7] the owner's phone only; [F7-other] another person's Fold 7, saying whose;
        # [8E] another 8 Elite device, not a Fold 7. The script doubts a pass that crosses them.
        from f7kit import linechecks
        table = ("All from a reviewer.\n\n| Test | Fold 7 **[F7-other, review unit]** |\n|---|---|\n"
                 "| Wild Life Unlimited | 26,398 |\n| Stress-test stability, Wild Life | 51.5 % |")
        line = "A reviewer's Fold 7 kept 51.5 % of its best loop in Wild Life"
        self.assertEqual(linechecks.check(line, "[F7-other] (a review unit)", table, [])["label"][0], "")
        # [F7] on another Fold 7's figure: doubted, named or not
        self.assertEqual(linechecks.check(line.replace("A reviewer's", "A"), "[F7]", table, [])["label"][0], "veto")
        self.assertEqual(linechecks.check(line, "[F7] (a review unit, not this phone)", table, [])["label"][0], "veto")
        # [8E] on another Fold 7's figure: doubted
        self.assertEqual(linechecks.check(line, "[8E]", table, [])["label"][0], "veto")
        # an older source label that names the unit counts as another Fold 7's too
        old = table.replace("[F7-other, review unit]", "[F7, review unit]")
        self.assertEqual(linechecks.check(line, "[F7]", old, [])["label"][0], "veto")
        self.assertEqual(linechecks.check(line, "[F7-other] (a review unit)", old, [])["label"][0], "")
        # [F7-other] that does not say whose: doubted
        self.assertEqual(linechecks.check("A Fold 7 kept 51.5 % of its best loop in Wild Life", "[F7-other]", table,
                                          [])["label"][0], "veto")
        # [F7-other] on the owner's own figure: doubted; [F7] on it is not
        own = ("The owner's phone, its own log of 1 Dec **[F7]**:\n\n| Reading | Value |\n|---|---|\n"
               "| skin SEVERE threshold (the owner's phone, f7 doctor) | 45.0 °C |")
        self.assertEqual(linechecks.check("The skin sensor's SEVERE threshold is 45.0 °C", "[F7]", own, [])["label"][0],
                         "")
        self.assertEqual(linechecks.check("Another owner's Fold 7 has its skin SEVERE threshold at 45.0 °C",
                                          "[F7-other] (another owner's)", own, [])["label"][0], "veto")
        # a source that labels another Fold 7 [report] doubts [F7] on it
        row = "| 4 KB pages | an SM-F966B reports 6.6.98 [report: another Fold 7 model, GitHub issue] |"
        self.assertEqual(linechecks.check("An SM-F966B reports kernel 6.6.98 with 4 KB pages",
                                          "[F7] (an SM-F966B, not this phone)", row, [])["label"][0], "veto")
        self.assertEqual(linechecks.check("The phone reports 4 KB pages", "[F7]", row, [])["label"][0], "veto")
        # a line with no figures finds its row by shared words
        rows = ("| Date | Device | Build | What broke |\n|---|---|---|---|\n"
                "| 7 Oct 2026 | an unnamed phone **[report]** | .64.7 | a framebuffer crash |\n"
                "| 4 Nov 2026 | another Galaxy Z Fold 7 **[F7-other, another unit]** | .64.8 | a WebGPU compute shader "
                "gave all-zero results |")
        line = "On a Galaxy Z Fold 7, build .64.8 gave all-zero results from a WebGPU compute shader (4 Nov 2026)"
        self.assertEqual(linechecks.check(line, "[F7]", rows, [])["label"][0], "veto")
        named = line.replace("On a", "On another owner's")
        self.assertEqual(linechecks.check(named, "[F7] (another owner's Fold 7)", rows, [])["label"][0], "veto")
        self.assertEqual(linechecks.check(named, "[F7-other] (another owner's Fold 7)", rows, [])["label"][0], "")
        # the owner's own figure beside another unit's is never doubted, and a split label is not doubted
        mixed = "The owner's compiler is .30 **[F7]**; .56 is from a developer's Fold 7 **[F7-other, another unit]**."
        self.assertEqual(linechecks.check("The phone's shader compiler is E031.47.18.30 (build 30)", "[F7]", mixed,
                                          [])["label"][0], "")
        self.assertEqual(linechecks.check("Compilers: .30 on this phone, .56 on a developer's Fold 7",
                                          "[F7] (this phone); [F7-other] (a developer's)", mixed, [])["label"][0], "")

    def test_the_judge_prompt_states_the_label_rules(self):
        rules = judge.RULES
        self.assertIn("Three labels name a device and never overlap", rules)
        self.assertIn("[F7] measured or read on the owner's Galaxy Z Fold 7 and on nothing else", rules)
        self.assertIn("[F7-other] measured or read on another person's Galaxy Z Fold 7", rules)
        self.assertIn("the line or its label must say whose", rules)
        self.assertIn("that is not a Fold 7", rules)
        self.assertIn("(even when the line says whose: that is [F7-other])", rules)
        self.assertIn("says nothing by itself about where it came from", rules)
        self.assertIn("never pass and never fail, whatever the label", rules)
        self.assertIn("its own tables, lists, plans and findings are not documentation", rules)
        self.assertIn("research/12-fold7-heat-fix/logs/", rules)
        self.assertIn("a line the chain does not cover yet passes", rules)
        self.assertIn("never another item's", rules)
        self.assertEqual(judge.PROMPT_VERSION, "j8")

    def test_doc_on_a_bare_hardware_table_is_doubted(self):
        from f7kit import linechecks
        table = ("| GPU step | DDR request | About |\n|---|---|---|\n| 734 MHz | 3,187 | 51 GB/s |\n"
                 "| 607–660 MHz | 2,092 | 34 GB/s |")
        line = "At GPU steps of 607–660 MHz the memory bus gives about 34 GB/s"
        self.assertEqual(linechecks.check(line, "[doc]", table, [])["label"][0], "veto")
        # the same rows, read from a named document or code, are left to the judge
        for named in ("Read from the kernel's devicetree:\n" + table, table + "\n| from `a8xx.dtsi` | | |",
                      "Samsung's specification page:\n" + table):
            self.assertEqual(linechecks.check(line, "[doc]", named, [])["label"][0], "", named[:30])
        # prose, another label, or a figure with no hardware unit: not this check's case
        self.assertEqual(linechecks.check(line, "[doc]", "At 607–660 MHz the bus gives about 34 GB/s.", [])["label"][0],
                         "")
        self.assertEqual(linechecks.check(line, "[inferred]", table, [])["label"][0], "")
        self.assertEqual(linechecks.check("Mesa 26.1.0 has 39 names", "[doc]", "| Mesa | 26.1.0 | 39 |", [])["label"][0],
                         "")

    def test_combine(self):
        from f7kit.linechecks import combine
        P, F, U = judge.PASS, judge.FAIL, judge.UNSURE
        self.assertEqual(combine((P, "a"), (P, "b"), ("", ""))[0], P)
        self.assertEqual(combine((P, "a"), (F, "b"), ("", ""))[0], U)          # a split is for a person
        self.assertEqual(combine((P, "a"), None, ("", ""))[0], U)
        self.assertEqual(combine((P, "a"), (P, "b"), ("veto", "x"))[0], U)    # the script doubts it
        self.assertEqual(combine((P, "a"), (P, "b"), ("fail", "x"))[0], F)    # the script is sure
        self.assertEqual(combine((F, "a"), None, ("", ""))[0], F)
        self.assertEqual(combine((U, "a"), None, ("veto", "x"))[0], U)

    def test_a_pass_needs_a_second_pass(self):
        seen = {}

        def answer(items):
            out = []
            for it in items:
                seen[it["id"]] = seen.get(it["id"], 0) + 1
                v = judge.PASS if seen[it["id"]] == 1 else judge.FAIL     # the second reading disagrees
                out.append({"id": it["id"], **{q: {"v": v, "r": "t"} for q in judge.VERDICTS}})
            return {"items": out}
        items = [g for g in self.golden if g.split == "test"][:4]
        res = judge.grade_final(items, judge.FakeBackend(answer=answer), judge.Log(self.tmp, "r", "fake"),
                                judge.Budget(), judge.Settings(batch=5), "golden")
        for it in items:
            for q in judge.VERDICTS:
                self.assertEqual(res[it.id][q][0], judge.UNSURE, (it.id, q))
        self.assertTrue(all(n == 2 for n in seen.values()))

    def test_false_passes_fail_the_gate(self):
        # four stale lines of the test split passed on chain: agreement 79 of 83 (95 %), but 4 wrong passes
        stale = [g.id for g in self.golden if g.split == "test" and g.expected["chain"] == judge.FAIL][:4]
        res = {g.id: {v: (g.expected[v], "") for v in judge.VERDICTS} for g in self.golden}
        for i in stale:
            res[i]["chain"] = (judge.PASS, "")
        sc = judge.score(self.golden, res)
        self.assertGreaterEqual(sc["test"]["chain"]["agree"], judge.GATE)
        self.assertLess(sc["test"]["chain"]["pass_precision"], judge.PASS_PRECISION)
        self.assertEqual(sorted(sc["test"]["chain"]["false_passes"]), sorted(stale))
        self.assertFalse(sc["gate"])

    def test_the_gate_is_graded_once_a_day(self):
        fb = judge.FakeBackend(answer=expected_answers(self.golden))
        first = self.run_judge(fb)
        self.assertTrue(first["gate"])
        calls = len(judge.Log(self.tmp, "x", "fake").read("calls"))
        self.n = 2
        second = self.run_judge(fb)
        self.assertTrue(second["gate"])
        self.assertEqual(second["golden"][judge.config(ROOT)["variant"]]["reused_from"], "r1")
        golden_calls = [c for c in judge.Log(self.tmp, "x", "fake").read("calls")[calls:]
                        if c["kind"].startswith("golden")]
        self.assertEqual(golden_calls, [])

    def test_the_lines_files_and_every_file_pass_their_schemas(self):
        from f7kit import schemas, staged_lines
        self.run_judge(judge.FakeBackend(answer=expected_answers(self.golden)))
        shutil.copytree(ROOT / schemas.SCHEMAS, self.tmp / schemas.SCHEMAS)
        lines = json.loads((self.tmp / staged_lines.OUT / "2026-12-04-queue-test-link7.json").read_text(encoding="utf-8"))
        self.assertEqual([r["id"] for r in lines["lines"]], ["ZD1", "ZD2", "ZD3"])
        self.assertEqual(lines["lines"][0]["figures"][0]["value"], "42")
        self.assertIn(lines["lines"][0]["status"], ("passed", "needs a person", "has a fail"))
        self.assertEqual([h["id"] for h in staged_lines.find(self.tmp, ["7", "rig"])], ["ZD1", "ZD2"])
        problems = schemas.validate_all(self.tmp)
        self.assertIn("chain-inbox/judge/lines/index.json", problems)
        self.assertEqual({f: p for f, p in problems.items() if p}, {})
        # a broken file is caught
        bad = self.tmp / staged_lines.OUT / "2026-12-04-queue-test-link7.json"
        doc = json.loads(bad.read_text(encoding="utf-8"))
        doc["lines"][0]["status"] = "fine"
        del doc["lines"][1]["digest"]
        bad.write_text(json.dumps(doc), encoding="utf-8")
        problems = schemas.validate_all(self.tmp)["chain-inbox/judge/lines/2026-12-04-queue-test-link7.json"]
        self.assertTrue(any("status" in p for p in problems) and any("digest" in p for p in problems), problems)


class SchemaTest(unittest.TestCase):
    def test_the_repository_files_pass_their_schemas(self):
        from f7kit import schemas
        problems = {f: p for f, p in schemas.validate_all(ROOT).items() if p}
        self.assertEqual(problems, {})

    def test_the_reply_schema_on_disk_is_the_one_in_code(self):
        on_disk = json.loads((ROOT / "kit/judge/schemas/reply.schema.json").read_text(encoding="utf-8"))
        self.assertEqual(on_disk, json.loads(json.dumps(judge.SCHEMA)))

    def test_every_schema_is_a_schema_and_agrees_with_jsonschema(self):
        from f7kit import schemas
        try:
            import jsonschema
        except ImportError:
            self.skipTest("jsonschema is not installed (the built-in checker still ran above)")
        for name, schema_name in schemas.FILES.items():
            schema = schemas.load(ROOT, schema_name)
            jsonschema.Draft202012Validator.check_schema(schema)
            for path in sorted(ROOT.glob(name)):
                if path.suffix == ".json" and path.is_file():
                    data = json.loads(path.read_text(encoding="utf-8"))
                    errors = list(jsonschema.Draft202012Validator(schema).iter_errors(data))
                    self.assertEqual([e.message for e in errors][:3], [], path)


_SAVED: dict = {}


def setUpModule():
    # the workflow's held jobs and releases must not reach the tests' own sandboxes, and no test may reach GitHub:
    # on 4 Dec a test that ran with the workflow's token opened a real usage-alert issue (#2)
    for k in ("JUDGE_HOLDS", "JUDGE_RELEASE", "GITHUB_TOKEN", "GH_TOKEN"):
        if k in os.environ:
            _SAVED[k] = os.environ.pop(k)


def tearDownModule():
    os.environ.update(_SAVED)
    _SAVED.clear()


if __name__ == "__main__":
    unittest.main()


class StagerTest(Sandbox):
    """The stager, offline: its reply check, its gate, a slice written and judged, a failed slice staged again."""

    def setUp(self):
        super().setUp()
        from f7kit import stager
        self.stager = stager
        shutil.copy(ROOT / stager.GOLDEN, self.tmp / stager.GOLDEN)
        for g in json.loads((ROOT / stager.GOLDEN).read_text(encoding="utf-8"))["sections"]:
            (self.tmp / g["file"]).parent.mkdir(parents=True, exist_ok=True)
            shutil.copy(ROOT / g["file"], self.tmp / g["file"])
        # a small research folder for the queue
        folder = self.tmp / "research/test-folder"
        folder.mkdir(parents=True)
        (folder / "01-notes.md").write_text(
            "# Notes\n\n## A reading on the phone\n\nThe phone read 41.5 °C on its skin sensor after 12 minutes of "
            "play, and 0.93 headroom; the GPU cap was 734 MHz and the frame rate 18 fps in the open field. "
            "Thermal status 2 came after 9 minutes.\n\n## Another reading\n\nA second run held 1,050 MHz for "
            "20 minutes at 23 fps with the cooler on, and the battery stayed at 31 °C over the whole run.\n",
            encoding="utf-8")

    def answer(self, expected_ok=True):
        sg = {s["ref"]: s for s in json.loads((ROOT / self.stager.GOLDEN).read_text(encoding="utf-8"))["sections"]}
        rules = self.stager.RULES

        def call(prompt, timeout):
            secs = json.loads(prompt[len(rules):])
            out = []
            for s in secs:
                g = sg.get(s["ref"]) if sg.get(s["ref"], {}).get("heading") == s["heading"] else None
                if g:
                    lines = [{"data": " ".join(["x"] + e["figures"] + e["words"]),
                              "label": e["label"] if expected_ok else "[lead]"} for e in g["expected"]]
                else:
                    lines = [{"data": f"A figure of 41.5 °C from {s['heading']}", "label": "[F7]"}]
                out.append({"ref": s["ref"], "lines": lines,
                            "left_out": [{"fact": "Thermal status 2 came after 9 minutes", "why": "already known (D5.2)"}]})
            return judge.Reply(text=json.dumps({"sections": out}), model="fake", input_tokens=10, output_tokens=5)
        fb = judge.FakeBackend()
        fb.call = call
        return fb

    def test_a_prefix_held_only_by_logic_or_open_items_is_not_handed_out(self):
        """A hand-made slice with no data lines (as research-objects-link6.md, YSO1-YSO4) still holds its prefix."""
        self.assertEqual(self.stager.new_prefix(self.tmp, {"prefixes": []}), "SA")
        d = self.tmp / "chain-inbox/2026-12-04-queue"
        d.mkdir(parents=True)
        (d / "objects-link6.md").write_text("# Open items\n\n| ID | The missing data | Needs |\n|---|---|---|\n"
                                            "| SAO1 | A reading of the objects | a run |\n", encoding="utf-8")
        self.assertEqual(self.stager.new_prefix(self.tmp, {"prefixes": []}), "SB")
        self.assertEqual(self.stager.new_prefix(self.tmp, {"prefixes": ["SB"]}), "SC")

    def test_the_reply_check(self):
        ok = {"sections": [{"ref": "S1", "lines": [{"data": "x 3 MB", "label": "-"}]}]}
        got = self.stager.check_lines(ok, ["S1"])
        self.assertEqual(got["S1"][0]["label"], "—")
        self.assertTrue(got["S1"][0]["data"].startswith("— "))
        with self.assertRaises(judge.ReplyError):
            self.stager.check_lines({"sections": [{"ref": "S1", "lines": [{"data": "x", "label": "[F8]"}]}]}, ["S1"])
        with self.assertRaises(judge.ReplyError):
            self.stager.check_lines({"sections": []}, ["S1"])

    def test_what_the_stager_left_out_is_logged_and_shown(self):
        from f7kit import leftout, schemas
        rec = self.stager.run(self.tmp, self.answer(), "fake", "s1", judge.Budget(), slices=1, chain=CHAIN)
        name = rec["slices"][0]["slice"]
        recs = leftout.read(self.tmp)
        self.assertEqual({r["where"] for r in recs}, {leftout.GATE, name})
        self.assertTrue(all(r["reported"] and r["left_out"][0]["why"] == "already known (D5.2)" for r in recs))
        d = self.tmp / leftout.DIR
        page = (d / f"{name}.md").read_text(encoding="utf-8")
        self.assertIn("Left out: Thermal status 2 came after 9 minutes", page)
        readme = (d / "README.md").read_text(encoding="utf-8")
        self.assertIn("- already known: ", readme)
        self.assertTrue((d / "stager-gate.md").is_file())
        shutil.copytree(ROOT / schemas.SCHEMAS, self.tmp / schemas.SCHEMAS, dirs_exist_ok=True)
        self.assertEqual(schemas.validate_all(self.tmp).get("chain-inbox/judge/log/left-out/left-out.jsonl"), [])

    def test_a_reply_without_a_left_out_list_or_with_a_bad_one_is_kept_in_the_open(self):
        from f7kit import leftout
        left, cut = {}, {}
        long = "a 41.5 °C reading " * 30
        got = self.stager.check_lines({"sections": [{"ref": "S1", "lines": [{"data": long, "label": "[F7]"}]},
                                                    {"ref": "S2", "lines": [], "left_out": ["a plan", {"x": 1}]}]},
                                      ["S1", "S2"], left, cut)
        self.assertEqual(len(got["S1"][0]["data"]), 400)
        self.assertEqual(cut["S1"], [long.strip()])
        self.assertIsNone(left["S1"])                                     # not reported
        self.assertEqual(left["S2"], [{"fact": "a plan", "why": ""}])     # a malformed entry dropped
        self.assertEqual(leftout.reason_of("Already known (D5.3)"), "already known")
        self.assertEqual(leftout.reason_of("because"), "other")
        # a reply that fails the check is kept as received, and a later answer replaces it on the page
        sec = {"ref": "S1", "file": "research/x.md", "heading": "H", "key": "research/x.md#H"}
        log = judge.Log(self.tmp, "r", "fake", self.stager.PROMPT_VERSION)
        leftout.record(self.tmp, leftout.no_answer(log, "stager slice", "sl", sec, 1, "m", "schema: bad", "{oops"))
        page = (self.tmp / leftout.DIR / "sl.md")
        leftout.write(self.tmp)
        self.assertIn("{oops", page.read_text(encoding="utf-8"))
        leftout.record(self.tmp, leftout.answered(log, "stager slice", "sl", sec, 1, [], [], 2, "m"))
        leftout.write(self.tmp)
        self.assertNotIn("{oops", page.read_text(encoding="utf-8"))
        self.assertIn("Left out: nothing, says the stager", page.read_text(encoding="utf-8"))

    def test_the_gate_matches_label_and_figure(self):
        golden = [{"ref": "G1", "expected": [{"label": "[F7]", "figures": ["4421"], "words": []},
                                            {"label": "[8E]", "figures": ["52.3"], "words": []}]}]
        got = {"G1": [{"data": "4,421 MiB in swap", "label": "[F7]"}, {"data": "52.3 % kept", "label": "[F7]"}]}
        sc = self.stager.gate_score(golden, got)
        self.assertEqual((sc["found"], sc["expected"], sc["gate"]), (1, 2, False))

    def test_a_slice_is_staged_then_reviewed(self):
        rec = self.stager.run(self.tmp, self.answer(), "fake", "s1", judge.Budget(), slices=1, chain=CHAIN)
        self.assertTrue(rec["gate"])
        self.assertEqual(len(rec["slices"]), 1)
        name = rec["slices"][0]["slice"]
        text = (self.tmp / "chain-inbox" / name / "README.md").read_text(encoding="utf-8")
        self.assertIn("| SAD1 |", text)
        # ready sections come first (the owner's order, 4 Dec); test_ready_sections_come_first checks the order
        self.assertRegex(text, r"^# Queue slice: research/[^,]+, link \d+")
        for target in re.findall(r"\]\((\.\./\.\./[^)]+)\)", text):
            self.assertTrue((self.tmp / "chain-inbox" / name / target).resolve().is_file(), target)
        # the judge finds a fail on every line: the slice fails, and the next day's run stages it again
        latest = {"lines": {i: {"run": "j", "digest": "x", "prompt_version": "j1", "error": False, "where": "",
                                "verdicts": {v: {"v": "fail", "r": "no"} for v in judge.VERDICTS}}
                            for i in re.findall(r"\| (SAD\d+) \|", text)}}
        (self.tmp / "chain-inbox/judge/latest.json").write_text(json.dumps(latest), encoding="utf-8")
        state = self.stager.load_state(self.tmp)
        again = self.stager.review_slices(self.tmp, state, "2026-12-05")
        self.assertEqual(state["slices"][name]["status"], "failed")
        self.assertIsNone(again)                     # not the same day it failed
        again = self.stager.review_slices(self.tmp, state, "2026-12-06")
        self.assertEqual(again, name)

    def test_ready_sections_come_first(self):
        state = self.stager.load_state(self.tmp)
        left = self.stager.backlog(self.tmp, CHAIN, state)
        folder, link, chosen = self.stager.next_slice(self.tmp, CHAIN, state, left)
        has_ready = any(e["status"] == self.stager.READY for v in left.values() for e in v)
        self.assertTrue(all(e["status"] == (self.stager.READY if has_ready else self.stager.NEEDS_LABEL)
                            for e in chosen))
        self.assertLessEqual(len(chosen), self.stager.SLICE)

    def test_the_pace_ramps_with_the_judge(self):
        st = {"slices": {}, "pace": {"at": "2026-12-05", "slices": 2}}
        self.assertEqual(self.stager.slices_for_run(st), 2)           # nothing judged yet: hold
        st["slices"]["a"] = {"status": "passed the judge", "judged": {"lines": 9}, "judged_on": "2026-12-05"}
        self.assertEqual(self.stager.slices_for_run(st), 4)           # all passed: double
        st["pace"]["slices"] = 8
        self.assertEqual(self.stager.slices_for_run(st), self.stager.RAMP_MAX)
        st["slices"]["b"] = {"status": "failed", "judged": {"lines": 9}, "judged_on": "2026-12-05"}
        self.assertEqual(self.stager.slices_for_run(st), 4)           # one failed: halve

    def test_a_claude_session_claims_a_slice(self):
        got = self.stager.claim(self.tmp, CHAIN, count=1, today="2026-12-05")
        self.assertEqual(len(got), 1)
        name, prefix = got[0]["slice"], got[0]["prefix"]
        readme = self.tmp / "chain-inbox" / name / "README.md"
        text = readme.read_text(encoding="utf-8")
        self.assertIn("**Claimed for a Claude session", text)
        state = self.stager.load_state(self.tmp)
        self.assertEqual(state["slices"][name]["status"], "claimed by a Claude session")
        # the stager does not take the claimed sections
        left = self.stager.backlog(self.tmp, CHAIN, state)
        claimed = set(state["slices"][name]["sections"])
        self.assertFalse(claimed & {self.stager.key_of(e["file"], e["section"]) for v in left.values() for e in v})
        # still empty after the claim's days: released
        self.stager.pick_up_claims(self.tmp, state, "2026-12-08")
        self.assertEqual(state["slices"][name]["status"], "claim lapsed")
        # a filled claim is picked up for the judge
        got = self.stager.claim(self.tmp, CHAIN, count=1, today="2026-12-08")
        name, prefix = got[0]["slice"], got[0]["prefix"]
        readme = self.tmp / "chain-inbox" / name / "README.md"
        text = readme.read_text(encoding="utf-8")
        text = re.sub(r"\*\*Claimed for a Claude session.*?\n\n", "", text, flags=re.S)
        text = text.replace("|---|---|---|---|---|---|\n", "|---|---|---|---|---|---|\n"
                            f"| {prefix}D1 | A fact | [F7] | [x](../../x.md) | link 5 | read in the report only |\n", 1)
        readme.write_text(text, encoding="utf-8")
        state = self.stager.load_state(self.tmp)
        self.stager.pick_up_claims(self.tmp, state, "2026-12-09")
        self.assertEqual(state["slices"][name]["status"], "staged by a Claude session")
        self.assertEqual(state["slices"][name]["ids"], [f"{prefix}D1"])

    def test_a_failed_gate_stages_nothing(self):
        rec = self.stager.run(self.tmp, self.answer(expected_ok=False), "fake", "s2", judge.Budget(), chain=CHAIN)
        self.assertFalse(rec["gate"])
        self.assertEqual(rec["slices"], [])
        self.assertFalse([p for p in (self.tmp / "chain-inbox").iterdir() if p.name.endswith("link0")
                          or "-queue-test-folder" in p.name])
