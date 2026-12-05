"""Usage projections, overruns, holds, GitHub alerts and the log folder (kit/f7kit/observe.py), offline."""
import contextlib
import importlib.util
import io
import json
import os
import re
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from f7kit import judge, observe, schemas  # noqa: E402
from test_judge import CHAIN, ROOT, Sandbox, expected_answers  # noqa: E402

SECOND = """# A second test slice

| ID | Data | Label | Source | Belongs to |
|---|---|---|---|---|
| YD1 | The test rig used 7 MB | [other] | [notes.md](notes.md), "Speed" | link 8 |
| YD2 | The test rig ran 42 frames a second | [other] | [notes.md](notes.md), "Speed" | link 8 |
"""


def run_module():
    spec = importlib.util.spec_from_file_location("judge_run", ROOT / "kit/judge/run.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


class Priced(judge.FakeBackend):
    """A fake service that bills credits: cost(prompt) per request."""

    def __init__(self, answer, cost):
        super().__init__(answer=answer)
        self.cost = cost

    def call(self, prompt, timeout):
        r = super().call(prompt, timeout)
        r.credits = self.cost(prompt)
        return r


def calls_rec(n, chars, credits, kind="golden", items=5, reply=3000, status="ok"):
    return {"run": "r", "call": n, "at": "2026-12-05T06:00:00Z", "kind": kind, "items": ["x"] * items,
            "status": status, "prompt_chars": chars, "reply_chars": reply, "est_tokens": (chars + reply) // 4,
            "credits": credits}


class PriceTest(unittest.TestCase):
    def test_the_price_is_fitted_on_the_logged_requests(self):
        usage = observe.usage_config(None)
        calls = [calls_rec(i, c, 0.1 + 1e-5 * c) for i, c in enumerate([5000, 10000, 15000, 20000, 30000, 40000,
                                                                        12000, 8000, 25000], 1)]
        p = observe.fit_price(calls, usage)
        self.assertAlmostEqual(p.per_call, 0.1, places=6)
        self.assertAlmostEqual(p.per_char, 1e-5, places=9)
        self.assertIn("fitted on the last 9", p.basis)
        self.assertAlmostEqual(p.reply["judge"], 3000 / 5)            # learned from the requests' replies
        # too few requests: the default price; one size only: the mean price a character
        self.assertIn("default", observe.fit_price(calls[:5], usage).basis)
        same = [calls_rec(i, 10000, 0.2) for i in range(10)]
        p = observe.fit_price(same, usage)
        self.assertEqual(p.per_call, 0.0)
        self.assertAlmostEqual(p.per_char * 10000, 0.2)

    def test_the_fit_matches_the_jobs_of_4_december(self):
        """On the real log: every job of 4 Dec within 20 % of its priced plan, so 30 % flags none of them."""
        runs = {"47413713465", "47415754415", "47417539045", "47419007044", "47420291326", "47424175852"}
        calls = [c for c in observe.read_jsonl(ROOT / observe.CALLS) if c.get("run") in runs]
        if len(calls) < 200:
            self.skipTest("the repository's call log lacks the runs of 4 Dec")
        price = observe.fit_price(calls, observe.usage_config(None))
        jobs = {}
        for c in calls:
            key = (c["run"], c["kind"].replace(" (second opinion)", ""), c.get("variant"))
            jobs.setdefault(key, []).append(c)
        for key, cs in jobs.items():
            ratio = sum(c["credits"] for c in cs) / sum(price.of(c["prompt_chars"]) for c in cs)
            self.assertLess(ratio, 1.2, key)

    def test_no_job_of_4_december_trips_the_price_check(self):
        """From its fifth request on, a job stops when its credits a request reach rate_limit times their price. The
        worst normal job of 4 Dec, one staged folder, ran at 1.37 times after five requests and ended at 0.99: a limit
        of 1 + margin (1.3) would have stopped it; the limit leaves 30 % above it."""
        runs = {"47413713465", "47415754415", "47417539045", "47419007044", "47420291326", "47424175852"}
        calls = [c for c in observe.read_jsonl(ROOT / observe.CALLS) if c.get("run") in runs]
        if len(calls) < 200:
            self.skipTest("the repository's call log lacks the runs of 4 Dec")
        usage = observe.usage_config(None)
        price = observe.fit_price(calls, usage)
        jobs = {}
        for c in calls:          # as the jobs run now: one golden job a variant, one staged job a folder
            folder = re.match(r"[A-Z]+", c["items"][0]).group(0) if c["kind"] == "staged" else ""
            key = (c["run"], c["kind"].replace(" (second opinion)", ""), c.get("variant"), folder)
            jobs.setdefault(key, []).append(c)
        worst = 0.0
        for cs in jobs.values():
            credits = priced = 0.0
            for n, c in enumerate(cs, 1):
                credits += c["credits"]
                priced += price.of(c["prompt_chars"])
                if n >= usage["rate_after"]:
                    worst = max(worst, credits / priced)
        self.assertGreater(worst, 1 + usage["margin"])
        self.assertLess(worst * (1 + usage["margin"]), usage["rate_limit"])

    def test_a_projection_is_the_priced_plan_with_retries_and_the_margin(self):
        usage = observe.usage_config(None)
        price = observe.Price(0.1, 1e-5, "test", {"judge": 700})
        p = observe.project([(10000, 5)] * 10, price, usage, "judge")
        self.assertEqual((p.calls, p.planned), (12, 10))              # 10 planned, 2 for retries (at least 2)
        self.assertAlmostEqual(p.credits, round(12 * 0.2 * 1.3, 4))
        self.assertEqual(p.tokens, int(12 * (10000 + 5 * 700) / 4 * 1.3))
        p = observe.project([(10000, 5)] * 40, price, usage, "judge")
        self.assertEqual(p.calls, 44)                                 # 10 % for retries
        self.assertEqual(observe.project([], price, usage, "judge").calls, 0)

    def test_the_plan_is_every_request_grade_final_makes(self):
        items = [judge.Item(id=f"X{n}", data=f"line {n} " * n, label="[doc]", source_text="s" * (50 * n),
                            candidates=[]) for n in range(1, 24)]
        fb = judge.FakeBackend(answer=lambda its: {"items": [{"id": i["id"], **{v: {"v": "pass", "r": "ok"}
                                                                                for v in judge.VERDICTS}}
                                                             for i in its]})
        tmp = Path(tempfile.mkdtemp(prefix="observe-test-"))
        try:
            judge.grade_final(items, fb, judge.Log(tmp, "r", "fake"), judge.Budget(), judge.Settings(batch=5),
                              "staged")
        finally:
            shutil.rmtree(tmp, ignore_errors=True)
        # every item passed, so every one had a second reading: the plan is exact, request by request
        self.assertEqual(judge.planned_calls(items, 5), [(len(p), p.count('"id":"X')) for p in fb.prompts])


class MeterTest(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp(prefix="observe-test-"))

    def tearDown(self):
        shutil.rmtree(self.tmp, ignore_errors=True)

    def meter(self, env=None, run="r1"):
        return observe.Meter(self.tmp, run, "run", observe.usage_config(None), env or {})

    def test_a_price_jump_trips_at_the_fifth_request(self):
        m = self.meter()
        proj = observe.Projection(calls=100, credits=100.0, tokens=10 ** 9)
        # 1.5 times the price is the spread of normal jobs (4 Dec: up to 1.37): it never stops a job by itself
        m.start("staged:y", "grading y", proj, 100, "lines")
        priced = m.price.of(10000)
        for n in range(1, 11):
            m.charge(calls_rec(n, 10000, priced * 1.5))
            m.check()
        m.finish("ok")
        # 2.5 times the price (another price or model): stopped at the fifth request
        m.start("staged:x", "grading x", proj, 100, "lines")
        for n in range(11, 15):
            m.charge(calls_rec(n, 10000, priced * 2.5))
            m.check()                                              # four requests: not judged on its rate yet
        m.charge(calls_rec(15, 10000, priced * 2.5))
        with self.assertRaises(observe.Overrun) as cm:
            m.check()
        self.assertEqual(cm.exception.over, ["credits a request"])
        self.assertEqual(m.status["jobs"]["staged:x"]["state"], "set aside")
        self.assertIn("staged:x", m.holds)
        alert = m.holds["staged:x"]["alert"]
        self.assertEqual(alert["projected"]["rate_limit"], 2.0)
        self.assertIn("2.50 times their price", m.holds["staged:x"]["why"])
        self.assertIn("(2 times the price,", "\n".join(observe.usage_table(alert, 0.3)))

    def test_one_costly_request_is_a_warning_not_a_stop(self):
        m = self.meter()
        m.start("staged:x", "grading x", observe.Projection(calls=100, credits=100.0, tokens=10 ** 9), 9, "lines")
        priced = m.price.of(10000)
        m.charge(calls_rec(1, 10000, priced * 4))
        for n in range(2, 7):
            m.charge(calls_rec(n, 10000, priced * 0.5))
            m.check()
        self.assertEqual(m.job.costly, 1)
        m.finish("ok")
        self.assertIn("warning: request 1 cost 4.0 times its price", m.log.path.read_text(encoding="utf-8"))

    def test_requests_and_tokens_over_projection_stop_a_job(self):
        m = self.meter()
        m.start("slice:a", "staging a", observe.Projection(calls=2, credits=50.0, tokens=10 ** 9), 6, "sections")
        for n in (1, 2):
            m.charge(calls_rec(n, 1000, 0.0, kind="stager slice"))
            m.check()
        m.charge(calls_rec(3, 1000, 0.0, kind="stager slice"))
        with self.assertRaises(observe.Overrun) as cm:
            m.check()
        self.assertEqual(cm.exception.over, ["requests"])
        m.start("slice:b", "staging b", observe.Projection(calls=9, credits=50.0, tokens=500), 6, "sections")
        m.charge(calls_rec(4, 4000, 0.0, kind="stager slice"))
        with self.assertRaises(observe.Overrun) as cm:
            m.check()
        self.assertEqual(cm.exception.over, ["estimated tokens"])
        # two overruns in one run: the run's next AI job does not start
        with self.assertRaises(observe.Stop):
            m.start("slice:c", "staging c", observe.Projection(calls=9, credits=50.0, tokens=10 ** 6), 6, "sections")
        self.assertEqual(m.status["jobs"]["slice:c"]["state"], "skipped")

    def test_holds_come_from_the_issues_and_end_when_an_issue_closes(self):
        m = self.meter()
        m.start("slice:a", "staging a", observe.Projection(calls=1, credits=1.0, tokens=10 ** 6), 3, "sections")
        m.charge(calls_rec(1, 1000, 5.0, kind="stager slice"))
        with self.assertRaises(observe.Overrun):
            m.check()
        m.close()
        # no issue filed yet: held whatever the issues say
        m = self.meter({"JUDGE_HOLDS": ""}, "r2")
        with self.assertRaises(observe.Held):
            m.start("slice:a", "staging a", observe.Projection(1, 1.0, 1), 3, "sections")
        m.holds["slice:a"]["issue"] = 12                         # filed at the end of that run
        m.close()
        m = self.meter({"JUDGE_HOLDS": "slice:a=12"}, "r3")      # the issue is open: still held
        self.assertIn("slice:a", m.holds)
        m.close()
        m = self.meter({"JUDGE_HOLDS": ""}, "r4")                # the owner closed it: released
        self.assertNotIn("slice:a", m.holds)
        m.start("slice:a", "staging a", observe.Projection(1, 1.0, 10 ** 6), 3, "sections")
        events = [a["event"] for a in observe.read_jsonl(self.tmp / observe.ALERTS)]
        self.assertEqual(events, ["overrun", "released"])
        # an open issue this log does not know is a hold too; JUDGE_RELEASE releases any by hand
        m = self.meter({"JUDGE_HOLDS": "golden:b5=3"}, "r5")
        self.assertEqual(m.holds["golden:b5"]["issue"], 3)
        m.close()
        m = self.meter({"JUDGE_RELEASE": "all"}, "r6")
        self.assertEqual(m.holds, {})


class ModelPriceTest(unittest.TestCase):
    """A trial on a pinned model (or a second reading on another) is priced by its own model, never by the service's
    own choice, and a model with no billed history is re-fitted from its first requests, so its price alone raises
    no alert."""

    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp(prefix="observe-test-"))
        self.usage = observe.usage_config(None)
        hist = [dict(calls_rec(i, c, 0.1 + 1e-5 * c), requested_model="auto")
                for i, c in enumerate([5000, 10000, 15000, 20000, 30000, 40000, 12000, 8000, 25000], 1)]
        (self.tmp / observe.CALLS).parent.mkdir(parents=True, exist_ok=True)
        (self.tmp / observe.CALLS).write_text("".join(json.dumps(c) + "\n" for c in hist), encoding="utf-8")
        self.hist = hist

    def tearDown(self):
        shutil.rmtree(self.tmp, ignore_errors=True)

    def test_a_new_model_starts_at_the_services_price_and_is_marked_for_a_refit(self):
        auto = observe.fit_price(self.hist, self.usage)
        new = observe.fit_price(self.hist, self.usage, "m-x")
        self.assertTrue(new.calibrate)
        self.assertFalse(auto.calibrate)
        self.assertAlmostEqual(new.of(10000), auto.of(10000))
        self.assertIn("no billed requests yet with the model m-x", new.basis)
        # eight billed requests of its own: fitted on them alone
        own = [dict(calls_rec(20 + i, c, 3 * (0.1 + 1e-5 * c)), requested_model="m-x")
               for i, c in enumerate([5000, 10000, 15000, 20000, 30000, 40000, 12000, 8000])]
        fitted = observe.fit_price(self.hist + own, self.usage, "m-x")
        self.assertFalse(fitted.calibrate)
        self.assertAlmostEqual(fitted.of(10000), 3 * auto.of(10000), places=6)
        # older records name no model: they are the service's choice
        self.assertTrue(observe.same_model({}, "auto"))
        self.assertFalse(observe.same_model({}, "m-x"))

    def test_a_pinned_model_three_times_dearer_is_refitted_not_stopped(self):
        m = observe.Meter(self.tmp, "r1", "golden", self.usage, {}, "m-x")
        base = m.price.of(10000)
        planned = round(20 * base * 1.3, 4)
        m.start("golden:b15", "golden b15", observe.Projection(calls=40, credits=planned, tokens=10 ** 9), 20, "items")
        for n in range(1, 21):
            m.charge(dict(calls_rec(n, 10000, 3 * base), requested_model="m-x"))
            m.check()                                   # no Overrun: neither the rate nor the credits
        self.assertFalse(m.price.calibrate)
        self.assertAlmostEqual(m.price.of(10000), 3 * base, places=6)
        self.assertAlmostEqual(m.job.projection.credits, 3 * planned, places=4)
        self.assertEqual(m.job.over(), [])
        log = m.log.path.read_text(encoding="utf-8")
        self.assertIn("price of the model m-x set from its first 5 requests: 3.00 times", log)
        m.finish("ok")

    def test_a_new_model_over_the_limit_is_not_refitted_and_is_set_aside(self):
        m = observe.Meter(self.tmp, "r1", "golden", self.usage, {}, "m-z")
        base = m.price.of(10000)
        planned = round(40 * base * 1.3, 4)                # room for the credits: only the rate can stop it
        m.start("golden:b15", "golden b15", observe.Projection(calls=40, credits=planned, tokens=10 ** 9), 20, "items")
        stopped = None
        for n in range(1, 21):
            m.charge(dict(calls_rec(n, 10000, 6 * base), requested_model="m-z"))
            try:
                m.check()
            except observe.Overrun:
                stopped = n
                break
        self.assertEqual(stopped, self.usage["rate_after"])     # at the refit, six times is over the limit of four
        self.assertAlmostEqual(m.prices["m-z"].of(10000), base, places=6)
        log = m.log.path.read_text(encoding="utf-8")
        self.assertIn("price of the model m-z not re-fitted: its first 5 requests cost 6.00 times", log)

    def test_a_second_reading_on_another_model_is_priced_by_that_model(self):
        m = observe.Meter(self.tmp, "r1", "golden", self.usage, {}, "auto")
        base = m.price.of(10000)
        proj = observe.Projection(calls=40, credits=round(20 * 2 * base * 1.3, 4), tokens=10 ** 9)
        m.start("golden:b15", "golden b15", proj, 20, "items")
        for n in range(1, 11):                          # the first readings, on the run's model
            m.charge(dict(calls_rec(n, 10000, base), requested_model="auto"))
            m.check()
        for n in range(11, 21):                         # the second readings, on a model four times dearer
            m.charge(dict(calls_rec(n, 10000, 4 * base), requested_model="m-y"))
            m.check()
        self.assertAlmostEqual(m.price_for("m-y").of(10000), 4 * base, places=6)
        self.assertAlmostEqual(m.price.of(10000), base, places=6)        # the run's own model keeps its price
        self.assertAlmostEqual(m.job.priced, m.job.credits, places=6)
        self.assertEqual(m.job.over(), [])
        m.finish("ok")
        # the same second model costing four times its re-fitted price is a price jump: stopped
        m.start("golden:b5", "golden b5", observe.Projection(calls=40, credits=1000 * base, tokens=10 ** 9), 20,
                "items")
        for n in range(21, 25):
            m.charge(dict(calls_rec(n, 10000, 16 * base), requested_model="m-y"))
            m.check()
        m.charge(dict(calls_rec(25, 10000, 16 * base), requested_model="m-y"))
        with self.assertRaises(observe.Overrun) as cm:
            m.check()
        self.assertEqual(cm.exception.over, ["credits a request"])


VARIANT = judge.config(ROOT)["variant"]     # the run mode grades the golden set under the config's variant


class JudgeUsageTest(Sandbox):
    def setUp(self):
        super().setUp()
        d = self.tmp / "chain-inbox/2026-12-05-queue-test-link8"
        d.mkdir(parents=True)
        (d / "README.md").write_text(SECOND, encoding="utf-8")
        (d / "notes.md").write_text((self.tmp / "chain-inbox/2026-12-04-queue-test-link7/notes.md")
                                    .read_text(encoding="utf-8"), encoding="utf-8")
        shutil.copytree(ROOT / schemas.SCHEMAS, self.tmp / schemas.SCHEMAS)

    def judge(self, cost, run="r1", env=None, mode="run"):
        fb = Priced(expected_answers(self.golden), cost)
        return judge.run(self.tmp, fb, "fake", run, judge.Budget(), mode=mode, chain=CHAIN,
                         sleep=lambda s: None, env=env or {})

    def test_a_folder_over_its_projection_is_set_aside_and_the_next_is_graded(self):
        rec = self.judge(lambda p: 5.0 if '"id":"ZD' in p else 0.01)
        self.assertTrue(rec["gate"])
        self.assertEqual(rec["set_aside"], ["staged:2026-12-04-queue-test-link7"])
        self.assertEqual(rec["staged"]["folders"]["2026-12-05-queue-test-link8"]["state"], "done")
        self.assertEqual(rec["staged"]["graded"], 2)                 # YD1, YD2; ZD stopped at its first request
        self.assertEqual(run_module().exit_code(rec, rec["gate"]), 3)
        status = observe.read_status(self.tmp)
        hold = status["holds"]["staged:2026-12-04-queue-test-link7"]
        self.assertEqual(hold["issue"], 0)
        self.assertTrue((self.tmp / hold["review"]).is_file())
        review = (self.tmp / hold["review"]).read_text(encoding="utf-8")
        self.assertIn("| AI credits |", review)
        self.assertIn("Every request of the job", review)
        page = (self.tmp / observe.STATUS_MD).read_text(encoding="utf-8")
        self.assertIn("went over its projection and was set aside: grading the staged lines of "
                      "2026-12-04-queue-test-link7", page)
        self.assertIn("## Held jobs", page)
        errors = judge.Log(self.tmp, "x", "fake").read("errors")
        self.assertEqual(errors[-1]["kind"], "overrun")
        # every file of the log folder passes its schema
        self.assertEqual({f: p for f, p in schemas.validate_all(self.tmp).items() if p}, {})
        self.assertIn("chain-inbox/judge/log/status.json", schemas.validate_all(self.tmp))
        self.assertIn("chain-inbox/judge/log/alerts.jsonl", schemas.validate_all(self.tmp))
        # the next run skips the held folder and grades nothing else twice
        rec = self.judge(lambda p: 0.01, run="r2")
        self.assertEqual(rec["held"], ["staged:2026-12-04-queue-test-link7"])
        self.assertEqual(rec["staged"]["graded"], 0)
        self.assertEqual(run_module().exit_code(rec, rec["gate"]), 0)
        # released by hand: graded
        rec = self.judge(lambda p: 0.01, run="r3", env={"JUDGE_RELEASE": "staged:2026-12-04-queue-test-link7"})
        self.assertEqual(rec["staged"]["graded"], 3)

    def test_the_second_model_comes_from_the_run_settings(self):
        rec = self.judge(lambda p: 0.01, env={"JUDGE_SECOND_MODEL": "m-y"}, mode="golden")
        self.assertEqual((rec["second_model"], rec["effort"]), ("m-y", "the service's default"))
        rec = self.judge(lambda p: 0.01, run="r2", mode="golden")
        self.assertEqual(rec["second_model"], judge.config(self.tmp).get("second_model") or "the same as the first")

    def test_every_event_is_in_the_runs_file(self):
        self.judge(lambda p: 5.0 if '"id":"ZD' in p else 0.01)
        observe.record_steps(self.tmp, "r1", {"tests": "success", "judge": "success", "alerts": "failure"}, {})
        text = next((self.tmp / observe.RUNS).glob("*-runr1.md")).read_text(encoding="utf-8")
        for words in ("held jobs", "price of a request", f"**the golden set under variant {VARIANT}** (golden:{VARIANT}) started",
                      "projected", "request 1 (golden", "**ALERT** grading the staged lines of "
                      "2026-12-04-queue-test-link7", "the next jobs go on", "The judge: summary",
                      "### The workflow's steps", "the usage alerts (GitHub issues): failure"):
            self.assertIn(words, text)
        status = observe.read_status(self.tmp)
        self.assertEqual(status["steps"]["r1"]["alerts"], "failure")
        self.assertIn("A workflow step failed: the usage alerts", status["result"])

    def test_a_golden_overrun_stops_staged_grading_only(self):
        rec = self.judge(lambda p: 5.0)
        self.assertEqual(rec["set_aside"], [f"golden:{VARIANT}"])
        self.assertFalse(rec["gate"])
        self.assertIn("went over its projection", rec["stopped"])
        self.assertEqual(rec["staged"], {})
        self.assertEqual(run_module().exit_code(rec, rec["gate"]), 3)
        self.assertTrue((self.tmp / "chain-inbox/judge/REPORT.md").is_file())     # the report still written

    def test_measure_moves_on_to_the_next_variant(self):
        rec = self.judge(lambda p: 5.0 if p[len(judge.RULES):].count('"id":') <= 5 else 0.01, mode="measure")
        self.assertEqual(rec["set_aside"], ["golden:b5"])
        self.assertEqual(list(rec["golden"]), ["b15"])

    def test_two_overruns_stop_the_runs_other_ai_jobs(self):
        d = self.tmp / "chain-inbox/2026-12-06-queue-test-link9"
        shutil.copytree(self.tmp / "chain-inbox/2026-12-05-queue-test-link8", d)
        (d / "README.md").write_text(SECOND.replace("YD", "XD"), encoding="utf-8")
        rec = self.judge(lambda p: 5.0 if '"id":"ZD' in p or '"id":"YD' in p else 0.01)
        self.assertEqual(len(rec["set_aside"]), 2)
        self.assertIn("2 jobs went over their projections", rec["stopped"])
        status = observe.read_status(self.tmp)
        self.assertEqual(status["jobs"]["staged:2026-12-06-queue-test-link9"]["state"], "skipped")

    def test_both_parts_of_a_workflow_run_keep_their_records(self):
        log = judge.Log(self.tmp, "s1", "fake")
        log.append("calls", {"run": "s1", "call": 7, "at": judge.now(), "kind": "stager slice", "status": "ok",
                             "items": []})
        log.save_run({"run": "s1", "at": judge.now(), "mode": "stage", "prompt_version": "s2"})
        self.judge(lambda p: 0.01, run="s1")
        runs = [(r["run"], r["mode"]) for r in log.runs()]
        self.assertEqual(runs, [("s1", "stage"), ("s1", "run")])
        numbers = [c["call"] for c in log.read("calls") if c["run"] == "s1"]
        self.assertEqual(numbers, list(range(7, 7 + len(numbers))))      # one numbering a run


class AlertTest(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp(prefix="observe-test-"))
        m = observe.Meter(self.tmp, "41", "stage", observe.usage_config(None), {})
        m.start("slice:2026-12-05-queue-x-link3", "staging slice 2026-12-05-queue-x-link3",
                observe.Projection(calls=9, credits=1.0, tokens=10 ** 6), 20, "sections")
        m.charge(calls_rec(1, 9000, 1.5, kind="stager slice"))
        with self.assertRaises(observe.Overrun):
            m.check()
        m.close()

    def tearDown(self):
        shutil.rmtree(self.tmp, ignore_errors=True)

    def fake_github(self, assign_ok=False, existing=None):
        sent = []

        def http(method, path, body=None):
            sent.append((method, path, body))
            if path.endswith("/labels"):
                return 422, {"message": "already_exists"}
            if method == "GET":
                return 200, existing or []
            if path.endswith("/comments"):
                return 201, {"id": 5}
            if body and body.get("assignees") and not assign_ok:
                return 422, {"message": "Validation Failed"}
            return 201, {"number": 12}
        return http, sent

    def test_an_issue_is_opened_and_its_number_kept(self):
        env = {"GITHUB_TOKEN": "ghs_" + "x" * 30, "GITHUB_REPOSITORY": "owner/repo", "GITHUB_REPOSITORY_OWNER":
               "owner", "GITHUB_SERVER_URL": "https://github.com", "BRANCH": "main"}
        http, sent = self.fake_github()
        out = observe.file_alerts(self.tmp, "41", http, env)
        self.assertEqual(out["filed"], [("slice:2026-12-05-queue-x-link3", 12)])
        posts = [b for m, p, b in sent if p == "/repos/{repo}/issues"]
        self.assertEqual(len(posts), 2)                          # with the owner assigned, then without
        self.assertEqual(posts[0]["assignees"], ["owner"])
        body = posts[1]["body"]
        self.assertTrue(body.startswith("<!-- usage-alert job=slice:2026-12-05-queue-x-link3 -->"))
        self.assertIn("Close this issue after review to release the job", body)
        self.assertIn("https://github.com/owner/repo/actions/runs/41", body)
        self.assertEqual(posts[1]["labels"], [observe.LABEL])
        status = observe.read_status(self.tmp)
        self.assertEqual(status["holds"]["slice:2026-12-05-queue-x-link3"]["issue"], 12)
        notes = observe.annotations(out, status)
        self.assertTrue(notes[0].startswith("::error title=Usage over projection::staging slice"))
        self.assertIn("Issue #12", notes[0])
        # nothing written holds the token
        for p in self.tmp.rglob("*"):
            if p.is_file():
                self.assertNotIn("ghs_", p.read_text(encoding="utf-8"), p)
        # a second filing finds nothing new; the open issue is read back as a hold
        self.assertEqual(observe.file_alerts(self.tmp, "42", http, env)["filed"], [])
        http, _ = self.fake_github(existing=[{"number": 12, "body": body}, {"number": 3, "pull_request": {}}])
        self.assertEqual(observe.open_alerts(http), {"slice:2026-12-05-queue-x-link3": 12})

    def test_without_a_token_the_hold_stays_and_says_why(self):
        out = observe.file_alerts(self.tmp, "41", None, {})
        self.assertEqual(out["failed"], ["slice:2026-12-05-queue-x-link3"])
        h = observe.read_status(self.tmp)["holds"]["slice:2026-12-05-queue-x-link3"]
        self.assertEqual(h["issue_error"], "no GitHub token in this run")
        self.assertEqual([a["event"] for a in observe.read_jsonl(self.tmp / observe.ALERTS)][-1], "not filed")
        status = observe.read_status(self.tmp)
        notes = observe.annotations(out, status)
        warn = [n for n in notes if n.startswith("::warning title=Usage alert not filed::")]
        self.assertEqual(len(warn), 1)
        self.assertIn("release it with the workflow's release input (slice:2026-12-05-queue-x-link3)", warn[0])
        self.assertIn("No issue could be opened", notes[0])
        self.assertIn("no GitHub issue could be opened: after review, release it with the workflow's release input",
                      status["result"])
        self.assertEqual(observe.over_words(["credits"]), "credits")
        self.assertEqual(observe.over_words(["credits", "requests", "estimated tokens"]),
                         "credits, requests and estimated tokens")
        # the alert command fails the step: exit 3, an overrun in this run
        mod = run_module()
        mod.ROOT = self.tmp
        # outside a checkout of the repository no client is made, whatever token the environment holds
        self.assertIsNone(mod.github_client({"GITHUB_TOKEN": "ghs_" + "x" * 30, "GITHUB_REPOSITORY": "o/r"}))
        with contextlib.redirect_stdout(io.StringIO()) as printed:
            self.assertEqual(mod.main(["alert", "--run-id", "41", "--summary", str(self.tmp / "summary.md")]), 3)
            self.assertEqual(mod.main(["alert", "--run-id", "43"]), 0)   # a later run without an overrun
        self.assertIn("::error title=Usage over projection::", printed.getvalue())
        self.assertIn("### Usage alerts", (self.tmp / "summary.md").read_text(encoding="utf-8"))


class StagerUsageTest(Sandbox):
    """A slice over its projection keeps its lines, the stager moves on, and the slice resumes first once released."""

    def setUp(self):
        super().setUp()
        from f7kit import stager
        self.stager = stager
        shutil.copy(ROOT / stager.GOLDEN, self.tmp / stager.GOLDEN)
        for g in json.loads((ROOT / stager.GOLDEN).read_text(encoding="utf-8"))["sections"]:
            (self.tmp / g["file"]).parent.mkdir(parents=True, exist_ok=True)
            shutil.copy(ROOT / g["file"], self.tmp / g["file"])
        for name, n in (("aaa-test", 7), ("bbb-test", 2)):
            d = self.tmp / "research" / name
            d.mkdir(parents=True)
            d.joinpath("notes.md").write_text("# Notes\n\n" + "".join(
                f"## Reading {k}\n\nThe phone read {40 + k}.5 °C on its skin sensor after {10 + k} minutes, and "
                f"the GPU cap was {700 + k} MHz at {18 + k} fps. Thermal status 2 came after {k + 4} minutes, and "
                f"the battery stayed at {30 + k} °C over the whole run on the bench.\n\n" for k in range(1, n + 1)),
                encoding="utf-8")
        # only the two test folders are left in the queue
        state = stager.load_state(self.tmp)
        for folder, entries in stager.backlog(self.tmp, CHAIN, state).items():
            if not folder.endswith("-test"):
                for e in entries:
                    state["sections_done"][stager.key_of(e["file"], e["section"])] = "elsewhere"
        stager.save_state(self.tmp, state)

    def backend(self, expensive_from=0):
        sg = {s["ref"]: s for s in json.loads((ROOT / self.stager.GOLDEN).read_text(encoding="utf-8"))["sections"]}
        rules, seen = self.stager.RULES, []

        def call(prompt, timeout):
            secs = json.loads(prompt[len(rules):])
            out = []
            for s in secs:
                g = sg.get(s["ref"]) if sg.get(s["ref"], {}).get("heading") == s["heading"] else None
                lines = ([{"data": " ".join(["x"] + e["figures"] + e["words"]), "label": e["label"]}
                          for e in g["expected"]] if g else
                         [{"data": f"The skin sensor read a figure in {s['heading']}", "label": "[F7]"}])
                out.append({"ref": s["ref"], "lines": lines})
            if "aaa-test" in prompt:
                seen.append(prompt)
            credits = 9.0 if expensive_from and len(seen) >= expensive_from and "aaa-test" in prompt else 0.01
            return judge.Reply(text=json.dumps({"sections": out}), model="fake", credits=credits)
        fb = judge.FakeBackend()
        fb.call = call
        return fb

    def test_a_slice_over_its_projection_is_set_aside_then_resumed_first(self):
        rec = self.stager.run(self.tmp, self.backend(expensive_from=2), "fake", "s1", judge.Budget(), slices=2,
                              chain=CHAIN, env={})
        self.assertTrue(rec["gate"])
        names = [s["slice"] for s in rec["slices"]]
        self.assertEqual(len(names), 2)
        aside = next(n for n in names if "aaa-test" in n)
        self.assertEqual(rec["set_aside"], [f"slice:{aside}"])
        self.assertTrue(any("bbb-test" in n for n in names))         # the stager went on to the next slice
        state = self.stager.load_state(self.tmp)
        sl = state["slices"][aside]
        self.assertEqual(sl["status"], "set aside: over its usage projection")
        self.assertEqual(len(sl["answered_keys"]), 6)                # two requests of three sections came back
        self.assertTrue(all(state["sections_done"][k] == aside for k in sl["sections"]))   # the 7th reserved
        text = (self.tmp / "chain-inbox" / aside / "README.md").read_text(encoding="utf-8")
        self.assertIn("**Status: set aside on", text)
        self.assertIn("waits: set aside over its usage projection", text)
        before = dict(re.findall(r"^\| (SAD\d+) \| ([^|]+) \|", text, re.M))
        self.assertEqual(len(before), 6)
        # held: the next run skips it
        rec = self.stager.run(self.tmp, self.backend(), "fake", "s2", judge.Budget(), slices=1, chain=CHAIN, env={})
        self.assertIn(f"slice:{aside}", rec["held"])
        # released: the first slice of the run, from where it stopped, its line IDs kept
        rec = self.stager.run(self.tmp, self.backend(), "fake", "s3", judge.Budget(), slices=1, chain=CHAIN,
                              env={"JUDGE_RELEASE": "all"})
        self.assertEqual(rec["slices"][0]["slice"], aside)
        text = (self.tmp / "chain-inbox" / aside / "README.md").read_text(encoding="utf-8")
        after = dict(re.findall(r"^\| (SAD\d+) \| ([^|]+) \|", text, re.M))
        self.assertEqual({k: after[k] for k in before}, before)
        self.assertEqual(sorted(set(after) - set(before)), ["SAD7"])
        self.assertIn("resumed on", text)
        sl = self.stager.load_state(self.tmp)["slices"][aside]
        self.assertEqual((sl["status"], sl["answered"]), ("staged", 7))


class GoldenFloorTest(unittest.TestCase):
    def test_validate_catches_a_golden_set_under_the_floor(self):
        tmp = Path(tempfile.mkdtemp(prefix="observe-test-"))
        try:
            (tmp / "kit/judge/golden").mkdir(parents=True)
            g = json.loads((ROOT / judge.GOLDEN).read_text(encoding="utf-8"))
            self.assertEqual(schemas.golden_rules(ROOT), [])
            train = [it for it in g["items"] if it["split"] == "train"]
            ct = [it for it in train if it["kind"] == "cannot_tell"]
            for it in ct:                                    # just under the floor, however large the split
                if len([x for x in train if x["kind"] == "cannot_tell"]) / len(train) < judge.CANNOT_TELL_FLOOR:
                    break
                it["kind"] = "bad"
            (tmp / judge.GOLDEN).write_text(json.dumps(g), encoding="utf-8")
            problems = schemas.golden_rules(tmp)
            self.assertTrue(any("train set's items teach 'cannot tell', under the floor of 20 %" in p
                                for p in problems), problems)
        finally:
            shutil.rmtree(tmp, ignore_errors=True)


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
