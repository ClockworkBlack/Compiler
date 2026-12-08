"""Repeatability rule, samples.csv export, ADPF dump parsing and an end-to-end 'f7 repeat' on a simulated phone."""

import contextlib
import csv
import io
import json
import os
import tempfile
import unittest
from unittest import mock

from helpers import FIXTURES  # noqa: F401  (puts the kit on sys.path)

from f7kit import bench, cli, doctor, log, stats
from test_bench_run import FakePhone


def run_summary(median, low1, events=None):
    return {"frames": {"median_fps": median, "low1_fps": low1}, "events": events or {}}


class RepeatabilityRuleTest(unittest.TestCase):
    def test_close_runs_pass(self):
        r = stats.repeatability([run_summary(30.0, 26.0), run_summary(29.4, 25.2)])
        self.assertTrue(r["pass"])
        self.assertEqual(r["metrics"]["median_fps"]["spread_pct"], 2.0)
        self.assertIn("repeatable", r["decision"])

    def test_wide_spread_fails(self):
        r = stats.repeatability([run_summary(30.0, 26.0), run_summary(27.0, 25.8)])
        self.assertFalse(r["pass"])
        self.assertFalse(r["metrics"]["median_fps"]["pass"])
        self.assertTrue(r["metrics"]["low1_fps"]["pass"])
        self.assertIn("not repeatable", r["decision"])

    def test_crash_fails_even_when_numbers_agree(self):
        r = stats.repeatability([run_summary(30.0, 26.0), run_summary(30.0, 26.0, {"crash": 1})])
        self.assertFalse(r["pass"])
        self.assertEqual(r["runs_with_crash_or_kill"], 1)

    def test_one_run_is_not_enough(self):
        r = stats.repeatability([run_summary(30.0, 26.0)])
        self.assertFalse(r["pass"])
        self.assertEqual(r["decision"], "needs at least 2 runs")

    def test_custom_tolerance(self):
        runs = [run_summary(30.0, 26.0), run_summary(28.0, 25.0)]
        self.assertFalse(stats.repeatability(runs, 5.0)["pass"])
        self.assertTrue(stats.repeatability(runs, 8.0)["pass"])


class SamplesCsvTest(unittest.TestCase):
    def test_flattens_cpu_policies(self):
        path = os.path.join(tempfile.mkdtemp(), "samples.csv")
        bench.write_samples_csv([
            {"t": 0.0, "skin_c": 38.1, "gpu_mhz": 900, "cpu_mhz": {"policy0": 3532, "policy6": 4473}},
            {"t": 5.0, "skin_c": 38.6, "gpu_mhz": None, "cpu_mhz": {"policy0": 3000}},
        ], path)
        with open(path, encoding="utf-8") as fh:
            rows = list(csv.DictReader(fh))
        self.assertEqual(len(rows), 2)
        self.assertEqual(rows[0]["cpu_policy6_mhz"], "4473")
        self.assertEqual(rows[1]["cpu_policy6_mhz"], "")
        self.assertEqual(rows[1]["gpu_mhz"], "")
        self.assertEqual(rows[0]["skin_c"], "38.1")


class PerformanceHintTest(unittest.TestCase):
    def test_sessions(self):
        text = ("HintSessionPreferredRate: 16666666\nHAL Support: true\nActive Sessions:\n  Uid 10321:\n"
                "    Tgid 4242:\n      Session:\n        SessionPID: 4242\n        SessionUID: 10321\n"
                "        SessionTIDs: [4242, 4300]\n")
        r = doctor.parse_performance_hint(text)
        self.assertTrue(r["hal_support"])
        self.assertEqual(r["preferred_rate_ns"], 16666666)
        self.assertEqual(r["sessions"], 1)
        self.assertEqual(r["uids"], [10321])

    def test_unsupported_and_unknown(self):
        self.assertFalse(doctor.parse_performance_hint("HAL Support: false\nActive Sessions:\n")["hal_support"])
        r = doctor.parse_performance_hint("Can't find service: performance_hint")
        self.assertIsNone(r["hal_support"])
        self.assertIsNone(r["sessions"])


class RepeatCommandTest(unittest.TestCase):
    def test_two_steady_runs_pass(self):
        root = tempfile.mkdtemp()
        out = io.StringIO()
        with mock.patch.object(cli, "_adb", lambda args: FakePhone(fps=30.0)), \
                mock.patch.object(bench.Bench, "_logcat_loop", lambda self: None), \
                contextlib.redirect_stdout(out):
            rc = cli.main(["--log-dir", root, "-q", "repeat", "--package", "app.gamenative", "--runs", "2",
                           "--minutes", "0.04", "--sample-s", "0.5", "--progress-s", "5", "--cool-to", "0",
                           "--start-check", "off", "--target", "30", "--yes", "--strict"])
        log.Session.current = None
        self.assertEqual(rc, cli.EXIT_OK, out.getvalue())
        self.assertIn("PASS", out.getvalue())
        found = []
        for dirpath, _, files in os.walk(root):
            if "repeat-summary.json" in files:
                found.append(os.path.join(dirpath, "repeat-summary.json"))
            if "samples.csv" in files:
                found.append(os.path.join(dirpath, "samples.csv"))
        summaries = [p for p in found if p.endswith(".json")]
        self.assertEqual(len(summaries), 1)
        self.assertEqual(len([p for p in found if p.endswith(".csv")]), 2)
        with open(summaries[0], encoding="utf-8") as fh:
            r = json.load(fh)
        self.assertTrue(r["pass"])
        self.assertEqual(r["runs"], 2)

    def test_needs_a_target(self):
        root = tempfile.mkdtemp()
        with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
            rc = cli.main(["--log-dir", root, "-q", "repeat", "--runs", "2", "--yes"])
        log.Session.current = None
        self.assertEqual(rc, cli.EXIT_USAGE)


class AbOrderTest(unittest.TestCase):
    """`f7 ab` ran its arms A B A B unless --shuffle; the standing decision is A B B A or a random order (chain L7.41,
    L20.41, D7.50). The default is now A B B A, continued as the Thue-Morse sequence (A B B A B A A B for four an arm),
    so a steady drift in the phone (heat, battery, swap) falls on both arms alike."""

    def test_default_order_is_abba(self):
        self.assertEqual("".join(cli.ab_order(1)), "ab")
        self.assertEqual("".join(cli.ab_order(2)), "abba")
        self.assertEqual("".join(cli.ab_order(3)), "abbaba")
        self.assertEqual("".join(cli.ab_order(4)), "abbabaab")
        self.assertEqual("".join(cli.ab_order(stats.MIN_RUNS_FOR_WINNER)), "abbabaab")
        for n in range(1, 13):
            order = cli.ab_order(n)
            self.assertEqual((order.count("a"), order.count("b")), (n, n), n)
            # every pair of runs holds one of each arm
            self.assertTrue(all({order[k], order[k + 1]} == {"a", "b"} for k in range(0, 2 * n, 2)), n)
        # in blocks of four, each arm's mean position is the same: a linear drift cancels
        for n in (2, 4, 6, 8):
            order = cli.ab_order(n)
            pos = {arm: sum(i for i, k in enumerate(order) if k == arm) for arm in "ab"}
            self.assertEqual(pos["a"], pos["b"], n)

    def test_shuffle_is_a_random_order_of_the_same_runs(self):
        import random
        seen = set()
        for seed in range(20):
            order = cli.ab_order(4, shuffle=True, rng=random.Random(seed))
            self.assertEqual(sorted(order), ["a"] * 4 + ["b"] * 4)
            seen.add("".join(order))
        self.assertGreater(len(seen), 1)

    def test_ab_runs_the_default_order(self):
        # the command itself, with the phone and the bench stubbed: the arms run in the order A B B A B A A B
        ran = []
        m = {"id": "demo", "ab_tests": [{"id": "t", "question": "q?", "a": {"label": "one"}, "b": {"label": "two"}}]}

        class Phone:
            def ensure_device(self):
                pass

        def bench_stub(args, adb, label, out_dir, m_, path, arm_label):
            ran.append("a" if arm_label == "one" else "b")
            return {"frames": {"median_fps": 30.0}, "verdict": {"pass": True}, "floor": {"result": "void"}}

        root = tempfile.mkdtemp()
        out = io.StringIO()
        with mock.patch.object(cli, "_target", lambda ref, rank=None: (m, {})), \
                mock.patch.object(cli, "_adb", lambda args: Phone()), \
                mock.patch.object(cli, "_bench_from_args", bench_stub), \
                contextlib.redirect_stdout(out), contextlib.redirect_stderr(io.StringIO()):
            rc = cli.main(["--log-dir", root, "-q", "ab", "demo", "t", "--cool-to", "0", "--start-check", "off", "--no-launch",
                           "--settle-s", "0.01", "--yes"])
        log.Session.current = None
        self.assertEqual(rc, cli.EXIT_OK, out.getvalue())
        self.assertEqual("".join(ran), "abbabaab")

    def test_help_names_the_order(self):
        import argparse
        sub = next(a for a in cli.build_parser()._actions if isinstance(a, argparse._SubParsersAction))
        ab = sub.choices["ab"]
        shuffle = next(a for a in ab._actions if a.dest == "shuffle")
        self.assertIn("A B B A", shuffle.help)
        self.assertIn("A B B A", ab.description or ab.format_help())


class CheckedPhone(FakePhone):
    """A simulated phone that also answers heat check's reading (the start check of f7 ab and f7 repeat)."""

    def __init__(self, reading, fps=30.0):
        super().__init__(fps=fps)
        self.reading = reading
        self.checks = 0

    def shell(self, cmd, timeout=None, check=False, label="adb.shell"):
        if "@@HEADROOM" in cmd:                       # heat check's script; the bench's samples have no such section
            self.checks += 1
            return self.reading
        return super().shell(cmd, timeout, check, label)


def _repeat(phone, *extra):
    root, out = tempfile.mkdtemp(), io.StringIO()
    with mock.patch.object(cli, "_adb", lambda args: phone), \
            mock.patch.object(bench.Bench, "_logcat_loop", lambda self: None), \
            contextlib.redirect_stdout(out), contextlib.redirect_stderr(io.StringIO()):
        rc = cli.main(["--log-dir", root, "-q", "repeat", "--package", "app.gamenative", "--runs", "2",
                       "--minutes", "0.04", "--sample-s", "0.5", "--progress-s", "5", "--cool-max-min", "0",
                       "--cool-to", "0", "--target", "30", "--yes"] + list(extra))
    log.Session.current = None
    runs = []
    for dirpath, _, files in os.walk(root):
        if "run.json" in files:
            with open(os.path.join(dirpath, "run.json"), encoding="utf-8") as fh:
                run = json.load(fh)
            with open(os.path.join(dirpath, "summary.json"), encoding="utf-8") as fh:
                runs.append((run, json.load(fh)))
    return rc, out.getvalue(), runs


class StartCheckTest(unittest.TestCase):
    """Fix queue item 14 (audit of 3 Dec 2026): a run is never started warm without saying so."""

    def test_a_warm_phone_stops_the_series(self):
        from test_heat import phone
        p = CheckedPhone(phone(status=2, skin=41.5, battery=38.0))
        rc, out, runs = _repeat(p)
        self.assertEqual(rc, cli.EXIT_FAIL)
        self.assertEqual(runs, [])                                   # nothing was measured
        self.assertIn("**Stopped:** Run 1 was not started: the start check failed", out)
        self.assertIn("Thermal status 2 (moderate)", out)

    def test_void_runs_go_ahead_and_do_not_count(self):
        from test_heat import phone
        p = CheckedPhone(phone(status=2, skin=41.5, battery=38.0))
        rc, out, runs = _repeat(p, "--start-check", "void")
        self.assertEqual(len(runs), 2)
        self.assertIn("Left out, started warm (VOID): run 1:", out)
        self.assertIn("0 counted runs", out)
        for run, summary in runs:
            self.assertIn("Thermal status 2", run["start_void"])
            self.assertEqual(run["start_check"]["thermal_status"], 2)
            self.assertEqual(summary["floor"]["result"], "void")
            self.assertTrue(any(r.startswith("the run started warm (the start check failed:")
                                for r in summary["floor"]["reasons"]))

    def test_a_charging_cable_is_refused_and_a_cool_phone_runs(self):
        from test_heat import phone
        rc, out, runs = _repeat(CheckedPhone(phone(charge_status=2, usb="true")))
        self.assertEqual((rc, runs), (cli.EXIT_FAIL, []))
        self.assertIn("A USB cable is charging the phone", out)
        p = CheckedPhone(phone(skin=28.0))                           # headroom about 0.50: under the 0.55 mark
        rc, out, runs = _repeat(p)
        self.assertEqual(rc, cli.EXIT_OK, out)
        self.assertEqual((p.checks, len(runs)), (2, 2))              # one check before each run
        self.assertTrue(all(run["start_check"]["thermal_status"] == 0 and not run["start_void"] for run, _ in runs))
        self.assertIn("2 counted runs", out)

    def test_ab_refuses_a_warm_start(self):
        from test_heat import phone
        m = {"id": "demo", "ab_tests": [{"id": "t", "question": "q?", "a": {"label": "one"}, "b": {"label": "two"}}]}
        root, out = tempfile.mkdtemp(), io.StringIO()
        with mock.patch.object(cli, "_target", lambda ref, rank=None: (m, {})), \
                mock.patch.object(cli, "_adb", lambda args: CheckedPhone(phone(status=1, skin=40.0, battery=36.0))), \
                contextlib.redirect_stdout(out), contextlib.redirect_stderr(io.StringIO()):
            rc = cli.main(["--log-dir", root, "-q", "ab", "demo", "t", "--runs", "1", "--no-launch", "--yes",
                           "--cool-to", "0", "--cool-max-min", "0"])
        log.Session.current = None
        self.assertEqual(rc, cli.EXIT_FAIL)
        self.assertIn("**Stopped:** Run 1 (arm A) was not started", out.getvalue())
        self.assertIn("Counted runs: A 0, B 0.", out.getvalue())

    def test_the_start_check_is_on_by_default(self):
        for cmd in (["repeat", "--package", "x"], ["ab", "demo", "t"]):
            args = cli.build_parser().parse_args(cmd)
            self.assertEqual(args.start_check, "stop", cmd)


if __name__ == "__main__":
    unittest.main()
