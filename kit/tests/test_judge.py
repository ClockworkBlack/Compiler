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
        on_disk = json.loads((ROOT / "kit/judge/reply.schema.json").read_text(encoding="utf-8"))
        self.assertEqual(on_disk, judge.SCHEMA)

    def test_nothing_private_is_logged(self):
        text = judge.scrub("token ghs_abcdefghijklmnopqrstuvwxyz0123 at /home/runner/work/x.txt by a@b.com")
        self.assertNotIn("ghs_", text)
        self.assertNotIn("/home/", text)
        self.assertNotIn("a@b.com", text)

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


class GoldenTest(unittest.TestCase):
    def test_the_golden_set_has_its_shape(self):
        golden = judge.load_golden(ROOT)
        self.assertEqual(len(golden), 75)
        test = [g for g in golden if g.split == "test"]
        self.assertEqual(sorted(g.kind for g in test).count("good"), 5)
        self.assertEqual(sorted(g.kind for g in test).count("bad"), 7)
        self.assertEqual(sorted(g.kind for g in test).count("cannot_tell"), 3)
        unsure = [g for g in golden if any(v == judge.UNSURE for v in g.expected.values())]
        self.assertGreaterEqual(len(unsure), 15)           # one item in five teaches "cannot tell"
        self.assertTrue(all(g.expected["one_fact"] != judge.UNSURE for g in golden))
        for g in golden:
            self.assertTrue(g.source_text.strip(), g.id)
            for c in g.candidates:
                self.assertIn(c["id"], CHAIN.rows, g.id)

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
        latest = json.loads((self.tmp / "chain-inbox/judge/latest.json").read_text())["lines"]
        self.assertEqual(sorted(latest), ["ZD1", "ZD2", "ZD3"])
        report = (self.tmp / "chain-inbox/judge/REPORT.md").read_text()
        self.assertIn("the gate **passed**", report)

    def test_a_failed_gate_writes_no_verdicts(self):
        test_ids = [g.id for g in self.golden if g.split == "test"]
        wrong = {(i, "label") for i in test_ids[:2]}            # 13 of 15: under 90 %
        rec = self.run_judge(judge.FakeBackend(answer=expected_answers(self.golden, wrong)))
        self.assertFalse(rec["gate"])
        self.assertIn("gate failed", rec["stopped"])
        decisions = judge.Log(self.tmp, "x", "fake").read("decisions")
        self.assertFalse([d for d in decisions if d["kind"] == "staged"])
        self.assertTrue([d for d in decisions if d["kind"] == "golden"])   # the misses are logged
        runs = json.loads((self.tmp / "chain-inbox/judge/runs.json").read_text())["runs"]
        self.assertEqual(len(runs), 1)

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
        latest = json.loads((self.tmp / "chain-inbox/judge/latest.json").read_text())["lines"]
        self.assertTrue(latest["ZD1"]["error"])
        self.assertEqual(latest["ZD1"]["verdicts"]["label"]["v"], judge.UNSURE)
        self.n = 2
        rec = self.run_judge(fb)
        self.assertEqual(rec["staged"]["todo_at_start"], 3)       # the timed-out batch is due again
        latest = json.loads((self.tmp / "chain-inbox/judge/latest.json").read_text())["lines"]
        self.assertFalse(latest["ZD1"]["error"])

    def test_resume_skips_lines_already_graded(self):
        fb = judge.FakeBackend(answer=expected_answers(self.golden))
        self.n = 1
        self.run_judge(fb)
        self.n = 2
        rec = self.run_judge(fb)
        self.assertEqual(rec["staged"]["todo_at_start"], 0)
        p = self.tmp / "chain-inbox/2026-12-04-queue-test-link7/README.md"
        p.write_text(p.read_text().replace("42 frames", "43 frames"))
        self.n = 3
        rec = self.run_judge(fb)
        self.assertEqual(rec["staged"]["todo_at_start"], 1)       # only the changed line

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
        self.assertIn("Variants measured", (self.tmp / "chain-inbox/judge/REPORT.md").read_text())

    def test_sources_are_cut_to_the_cited_section(self):
        items = judge.staged_items(self.tmp, CHAIN)
        by_id = {i.id: i for i in items}
        self.assertIn("42 frames", by_id["ZD1"].source_text)
        self.assertEqual(by_id["ZD3"].source_text, "")
        self.assertIn("not stored", by_id["ZD3"].source_how)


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
        sg = {s["ref"]: s for s in json.loads((ROOT / self.stager.GOLDEN).read_text())["sections"]}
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
                out.append({"ref": s["ref"], "lines": lines})
            return judge.Reply(text=json.dumps({"sections": out}), model="fake", input_tokens=10, output_tokens=5)
        fb = judge.FakeBackend()
        fb.call = call
        return fb

    def test_the_reply_check(self):
        ok = {"sections": [{"ref": "S1", "lines": [{"data": "x 3 MB", "label": "-"}]}]}
        got = self.stager.check_lines(ok, ["S1"])
        self.assertEqual(got["S1"][0]["label"], "—")
        self.assertTrue(got["S1"][0]["data"].startswith("— "))
        with self.assertRaises(judge.ReplyError):
            self.stager.check_lines({"sections": [{"ref": "S1", "lines": [{"data": "x", "label": "[F8]"}]}]}, ["S1"])
        with self.assertRaises(judge.ReplyError):
            self.stager.check_lines({"sections": []}, ["S1"])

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
        text = (self.tmp / "chain-inbox" / name / "README.md").read_text()
        self.assertIn("| SAD1 |", text)
        # ready sections come first (the owner's order, 4 Dec); test_ready_sections_come_first checks the order
        self.assertRegex(text, r"^# Queue slice: research/[^,]+, link \d+")
        for target in re.findall(r"\]\((\.\./\.\./[^)]+)\)", text):
            self.assertTrue((self.tmp / "chain-inbox" / name / target).resolve().is_file(), target)
        # the judge finds a fail on every line: the slice fails, and the next day's run stages it again
        latest = {"lines": {i: {"run": "j", "digest": "x", "prompt_version": "j1", "error": False, "where": "",
                                "verdicts": {v: {"v": "fail", "r": "no"} for v in judge.VERDICTS}}
                            for i in re.findall(r"\| (SAD\d+) \|", text)}}
        (self.tmp / "chain-inbox/judge/latest.json").write_text(json.dumps(latest))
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
        text = readme.read_text()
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
        text = readme.read_text()
        text = re.sub(r"\*\*Claimed for a Claude session.*?\n\n", "", text, flags=re.S)
        text = text.replace("|---|---|---|---|---|---|\n", "|---|---|---|---|---|---|\n"
                            f"| {prefix}D1 | A fact | [F7] | [x](../../x.md) | link 5 | read in the report only |\n", 1)
        readme.write_text(text)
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
