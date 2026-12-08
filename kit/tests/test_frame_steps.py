"""FPS 07, section 3, gap 7: `f7 ab` and `f7 compare` give each run's frame step-downs and the minutes to its first,
from the game's own log in the run folder, and say "no app log" where there is none, never 0."""

import contextlib
import io
import json
import os
import tempfile
import unittest
from unittest import mock

from helpers import FIXTURES  # noqa: F401  (puts the kit on sys.path)

from f7kit import bench, cli, log

# A Banana Native log: the game's clock comes from the [longframe] lines, and of three hold changes one followed a
# change of the frame rate cap and one lowered the hold, so the game stepped down by itself twice, first at 7.5 min
APP_LOG = "\n".join([
    "[nxlaunch] device Adreno (TM) 830; driver system",
    "[longframe] frame 100 (60.0 s) whole frame 70.0 ms",
    "[nvn] frame step: hold 1 → 2 vsyncs at present 300 (the cap changed; 60 to 30)",
    "[longframe] frame 9000 (450.0 s) whole frame 90.0 ms",
    "[nvn] frame step: hold 2 → 3 vsyncs at present 13000 (three late frames in a row)",
    "[nvn] frame step: hold 3 → 2 vsyncs at present 14000 (the cost fits again)",
    "[longframe] frame 20000 (900.0 s) whole frame 95.0 ms",
    "[nvn] frame step: hold 2 → 3 vsyncs at present 26000 (three late frames in a row)",
]) + "\n"


def run_folder(app_log=None, name="Share-log.txt", extra=None):
    d = tempfile.mkdtemp()
    for fname, text in (extra or {}).items():
        with open(os.path.join(d, fname), "w", encoding="utf-8") as fh:
            fh.write(text)
    if app_log is not None:
        with open(os.path.join(d, name), "w", encoding="utf-8") as fh:
            fh.write(app_log)
    return d


class FrameStepsTest(unittest.TestCase):
    def test_counts_the_games_own_step_downs_and_the_first(self):
        fs = bench.frame_steps(run_folder(APP_LOG))
        self.assertEqual(fs, {"app_log": "Share-log.txt", "steps": 2, "first_step_min": 7.5})
        self.assertEqual(bench.format_frame_steps(fs), "2, the first at 7.5 min")

    def test_no_app_log_is_not_zero(self):
        # the kit's own files and a logcat with no runner line are not the app's log
        # (summary.md holds runner lines, as a report quoting a log might: still the kit's own file)
        d = run_folder(extra={"summary.json": "{}", "frames.csv": "t_s,interval_ms\n", "logcat.txt": "boot\n",
                              "summary.md": APP_LOG, "run.json": APP_LOG})
        fs = bench.frame_steps(d)
        self.assertIsNone(fs["steps"])
        self.assertEqual(bench.format_frame_steps(fs), "no app log")
        self.assertEqual(bench.format_frame_steps(None), "no app log")

    def test_a_log_with_no_step_down_is_zero(self):
        fs = bench.frame_steps(run_folder("[nxlaunch] device x\n[nvn] frame step: hold 1 → 2 vsyncs at present 5 "
                                          "(the cap changed; 60 to 30)\n"))
        self.assertEqual((fs["steps"], fs["first_step_min"]), (0, None))
        self.assertEqual(bench.format_frame_steps(fs), "0")

    def test_a_step_before_any_clock_has_no_minutes(self):
        fs = bench.frame_steps(run_folder("[dm] start\n[nvn] frame step: hold 2 → 3 vsyncs at present 9 (late)\n"))
        self.assertEqual((fs["steps"], fs["first_step_min"]), (1, None))
        self.assertEqual(bench.format_frame_steps(fs), "1, the first at ? min")

    def test_a_utf16_share_log_is_read(self):
        d = tempfile.mkdtemp()
        with open(os.path.join(d, "log.txt"), "wb") as fh:
            fh.write(APP_LOG.encode("utf-16"))
        self.assertEqual(bench.frame_steps(d)["steps"], 2)

    def test_the_app_log_wins_over_logcat(self):
        # "z-share.txt" sorts after "logcat.txt" by name, so only the logcat-last rule puts it first
        d = run_folder(APP_LOG, name="z-share.txt", extra={"logcat.txt": "[nxlaunch] device x\n"})
        self.assertEqual(bench.frame_steps(d)["app_log"], "z-share.txt")


class CompareStepsTest(unittest.TestCase):
    def test_compare_prints_each_arms_steps(self):
        a1, a2 = run_folder(APP_LOG), run_folder()
        b1 = run_folder("[nxlaunch] device x\n")
        for d in (a1, a2, b1):
            with open(os.path.join(d, "summary.json"), "w", encoding="utf-8") as fh:
                json.dump({"frames": {"median_fps": 30.0}, "floor": {"late_pct": 1.0}}, fh)
        out = io.StringIO()
        root = tempfile.mkdtemp()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(io.StringIO()):
            rc = cli.main(["--log-dir", root, "-q", "compare", "--a", a1, a2, "--b", b1])
        log.Session.current = None
        self.assertEqual(rc, cli.EXIT_OK, out.getvalue())
        self.assertIn("- Frame step-downs, A: run 1: 2, the first at 7.5 min; run 2: no app log", out.getvalue())
        self.assertIn("- Frame step-downs, B: run 1: 0", out.getvalue())


class AbStepsTest(unittest.TestCase):
    def test_ab_summary_gives_each_arms_steps(self):
        m = {"id": "demo", "ab_tests": [{"id": "t", "question": "q?", "a": {"label": "one"}, "b": {"label": "two"}}]}

        class Phone:
            def ensure_device(self):
                pass

        def bench_stub(args, adb, label, out_dir, m_, path, arm_label):
            os.makedirs(out_dir, exist_ok=True)
            if arm_label == "two":      # only arm B's runs have the game's log in their folders
                with open(os.path.join(out_dir, "Share-log.txt"), "w", encoding="utf-8") as fh:
                    fh.write(APP_LOG)
            return {"frames": {"median_fps": 30.0}, "verdict": {"pass": True}, "floor": {"result": "void"}}

        root = tempfile.mkdtemp()
        out = io.StringIO()
        with mock.patch.object(cli, "_target", lambda ref, rank=None: (m, {})), \
                mock.patch.object(cli, "_adb", lambda args: Phone()), \
                mock.patch.object(cli, "_bench_from_args", bench_stub), \
                contextlib.redirect_stdout(out), contextlib.redirect_stderr(io.StringIO()):
            rc = cli.main(["--log-dir", root, "-q", "ab", "demo", "t", "--runs", "2", "--cool-to", "0", "--start-check", "off",
                           "--no-launch", "--settle-s", "0.01", "--yes"])
        log.Session.current = None
        self.assertEqual(rc, cli.EXIT_OK, out.getvalue())
        text = out.getvalue()
        # the runs keep their numbers in the whole order, A B B A
        self.assertIn("- Frame step-downs, A: run 1: no app log; run 4: no app log", text)
        self.assertIn("- Frame step-downs, B: run 2: 2, the first at 7.5 min; run 3: 2, the first at 7.5 min", text)
        self.assertIn("copy each run's Share log", text)
        with open(os.path.join(root, os.listdir(root)[0], "ab", "t", "ab-summary.json"), encoding="utf-8") as fh:
            saved = json.load(fh)["frame_steps"]
        self.assertEqual([fs["steps"] for fs in saved["b"]], [2, 2])
        self.assertIsNone(saved["a"][0]["steps"])


class ReportStepsTest(unittest.TestCase):
    def test_summary_md_names_the_steps(self):
        sm = {"run": {}, "frames": {}, "thermal": {}, "verdict": {"pass": False, "reasons": []},
              "frame_steps": {"app_log": None, "steps": None, "first_step_min": None}}
        self.assertIn("Frame step-downs the game took by itself: no app log", bench.render_md(sm))


if __name__ == "__main__":
    unittest.main()
