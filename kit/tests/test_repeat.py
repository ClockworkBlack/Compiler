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
                           "--target", "30", "--yes", "--strict"])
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


if __name__ == "__main__":
    unittest.main()
