"""Runs the whole bench loop for a few seconds against a simulated phone."""

import argparse
import contextlib
import csv
import io
import json
import os
import tempfile
import time
import unittest

from helpers import FIXTURES

from f7kit import bench, cli, log

LIST = "SurfaceView[app.gamenative/app.gamenative.MainActivity](BLAST)#4514\nStatusBar#120\n"


class FakePhone:
    def __init__(self, fps=30.0):
        self.t0 = time.monotonic()
        self.fps = fps
        self.serial = "R5CXSIM00001"
        with open(os.path.join(FIXTURES, "thermalservice.txt"), encoding="utf-8") as fh:
            self.thermal = fh.read()

    def ensure_device(self):
        return self.serial

    def _latency(self):
        now = time.monotonic() - self.t0
        n = int(now * self.fps)
        frames = [int(1e9 + i * 1e9 / self.fps) for i in range(max(0, n - 127), n + 1)]
        return "8333333\n" + "".join(f"{f - 50000}\t{f}\t{f - 20000}\n" for f in frames)

    def shell(self, cmd, timeout=None, check=False, label="adb.shell"):
        if "--list" in cmd:
            return LIST
        if "--latency" in cmd:
            return self._latency()
        if cmd.startswith("echo @@THERMAL"):
            return ("@@THERMAL\n" + self.thermal + "@@BATTERY\n  level: 70\n  temperature: 360\n"
                    "@@CPU\n/sys/devices/system/cpu/cpufreq/policy0 3532800\n@@GPU\n900000000\n40 %\n"
                    "@@POWER\n-1500000\n4000000\n@@PS\n  PID   UID NAME\n 4242 10321 app.gamenative\n")
        if "thermalservice" in cmd:
            return self.thermal
        if "dumpsys package" in cmd:
            return "    userId=10321\n    versionName=1.4.1\n"
        return ""

    def popen(self, args):
        class P:
            def __init__(self):
                self.stdout = io.StringIO(
                    "11-30 15:00:01.000  4242  4300 E AndroidRuntime: FATAL EXCEPTION: main (app.gamenative)\n"
                    "11-30 15:00:02.000  4242  4301 I PowerTuner: cap:ladder user=30 refresh=120Hz rungs=[30,24,20]\n")

            def poll(self):
                return 0

            def terminate(self):
                pass
        return P()


class Fold7Phone(FakePhone):
    """As the Fold 7 answered on 2 and 3 Dec 2026: adb may not read gpuclk, but it reads thermal_pwrlevel and
    max_pwrlevel. The heat cap level here rises from 0 to 6 (734 MHz) after the first two samples."""

    def __init__(self, fps=30.0):
        super().__init__(fps)
        self.samples = 0

    def shell(self, cmd, timeout=None, check=False, label="adb.shell"):
        if cmd.startswith("getprop"):
            return "[ro.product.model]: [SM-F966U1]\n[ro.soc.model]: [SM8750]\n"
        if cmd.startswith("echo @@THERMAL"):
            self.samples += 1
            denied = "/system/bin/sh: cat: /sys/class/kgsl/kgsl-3d0/{}: Permission denied\n"
            return ("@@THERMAL\n" + self.thermal + "@@BATTERY\n  level: 70\n  temperature: 360\n"
                    "@@CPU\n/sys/devices/system/cpu/cpufreq/policy0 3532800\n"
                    "@@GPU\n" + denied.format("gpuclk") + denied.format("gpu_busy_percentage")
                    + f"@@GPULEVEL\n{0 if self.samples <= 2 else 6}\n0\n"
                    "@@POWER\n-1500000\n4000000\n@@PS\n  PID   UID NAME\n 4242 10321 app.gamenative\n")
        return super().shell(cmd, timeout, check, label)


class ScriptedPhone(FakePhone):
    """A phone on a virtual clock: each frame poll (`sf.latency`) moves it on by `step(poll)` seconds, drawing 30 fps
    through that span when `draws(poll)`; the layer keeps its last 127 presents, as SurfaceFlinger does. Probes
    (`sf.probe`) read the history without moving the clock. After `stop_after` polls it stops the bench."""

    def __init__(self, draws, step=lambda poll: 1.0, stop_after=None):
        super().__init__()
        self.draws, self.step, self.stop_after = draws, step, stop_after
        self.polls, self.vt, self.next_frame, self.drawn = 0, 0.0, 0, []
        self.bench = None

    def _history(self):
        return "8333333\n" + "".join(f"{f - 50000}\t{f}\t{f - 20000}\n" for f in self.drawn[-127:])

    def shell(self, cmd, timeout=None, check=False, label="adb.shell"):
        if "--latency" in cmd and label == "sf.latency":
            self.polls += 1
            end = self.vt + self.step(self.polls)
            if self.draws(self.polls):          # frame k at k / 30 s, counted in whole frames
                self.next_frame = max(self.next_frame, round(self.vt * 30))
                while self.next_frame < round(end * 30):
                    self.drawn.append(int(1e9 + self.next_frame * 1e9 / 30))
                    self.next_frame += 1
            self.vt = end
            if self.stop_after and self.polls >= self.stop_after and self.bench is not None:
                self.bench.stop.set()
            return self._history()
        if "--latency" in cmd:
            return self._history()
        return super().shell(cmd, timeout, check, label)


class CaptureLoopTest(unittest.TestCase):
    """B20.2's scripted SurfaceFlinger: the capture loop's idle and overrun branches (chain D20.71, D7.43)."""

    def setUp(self):
        self.s = log.Session("bench-test", root=tempfile.mkdtemp(), quiet=True)

    def tearDown(self):
        self.s.close("ok", 0)

    def test_a_pause_adds_no_frame_twice(self):
        # 3 s drawn, a 25-poll pause, 4 s drawn: 210 frames, so 209 intervals (the 4 Dec grading's case, D20.71)
        phone = ScriptedPhone(draws=lambda p: p <= 3 or p >= 29, stop_after=32)
        b = bench.Bench(phone, "app.gamenative", self.s.path("bench", "pause"), minutes=1, target_fps=30,
                        poll_s=0.0, logcat=False)
        b.layer = b.find_layer()
        phone.bench = b
        out = io.StringIO()
        b._frames_loop(csv.writer(out))
        self.assertEqual(len(phone.drawn), 210)
        self.assertEqual(len(b.frames), 209)
        present = [t for t, _ in b.frames]
        self.assertEqual(present, sorted(set(present)))           # no frame twice, and time never runs backwards
        self.assertEqual(sum(1 for _, iv in b.frames if iv > 1000), 1)   # the pause itself is one long interval
        self.assertEqual(b.overruns, 0)

    def test_report_keeps_the_captures_overruns(self):
        # poll 3 moves the clock 6 s on: 180 new frames, past the layer's 127-frame history, so one overrun
        phone = ScriptedPhone(draws=lambda p: True, step=lambda p: 6.0 if p == 3 else 0.5)
        out_dir = self.s.path("bench", "overrun")
        b = bench.Bench(phone, "app.gamenative", out_dir, minutes=0.03, label="overrun", target_fps=30,
                        sample_s=0.5, progress_s=10.0, poll_s=0.05, logcat=False)
        sm = b.run()
        self.assertGreaterEqual(sm["overruns"], 1)
        with open(os.path.join(out_dir, "overruns.jsonl"), encoding="utf-8") as fh:
            kept = [json.loads(ln) for ln in fh if ln.strip()]
        self.assertEqual(len(kept), sm["overruns"])
        self.assertTrue(all("t" in k and k["t_s"] is not None for k in kept))
        with contextlib.redirect_stdout(io.StringIO()) as md:
            cli.cmd_report(argparse.Namespace(run_dir=out_dir))
        with open(os.path.join(out_dir, "summary.json"), encoding="utf-8") as fh:
            again = json.load(fh)
        self.assertEqual(again["overruns"], sm["overruns"])     # was 0: report read no overruns (the verdict: ReportTest)
        self.assertIn("Frame window overruns", md.getvalue())


def write_folder(path, minutes=22, overruns=None, old_summary_overruns=None):
    """A run folder as a capture leaves it: run.json, frames.csv of a clean 30 fps run, no samples."""
    os.makedirs(path, exist_ok=True)
    with open(os.path.join(path, "run.json"), "w", encoding="utf-8") as fh:
        json.dump({"label": "x", "package": "app.gamenative", "target_fps": 30, "refresh_hz": 120.0}, fh)
    with open(os.path.join(path, "frames.csv"), "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["present_ns", "interval_ms", "t_s"])
        t = 0.0
        while t + 1 / 30 < minutes * 60:
            t += 1 / 30
            w.writerow([int(t * 1e9), "33.333", f"{t:.3f}"])
    if overruns is not None:
        with open(os.path.join(path, "overruns.jsonl"), "w", encoding="utf-8") as fh:
            fh.writelines(json.dumps({"t": 100.0 + k, "frames_in_window": 127}) + "\n" for k in range(overruns))
    if old_summary_overruns is not None:
        with open(os.path.join(path, "summary.json"), "w", encoding="utf-8") as fh:
            json.dump({"overruns": old_summary_overruns}, fh)


class ReportTest(unittest.TestCase):
    """`f7 report` re-judges a folder with the overruns its capture counted (chain D7.43; B20.2's '3-overrun
    folder VOID under f7 report')."""

    def report(self, path):
        with contextlib.redirect_stdout(io.StringIO()):
            cli.cmd_report(argparse.Namespace(run_dir=path))
        with open(os.path.join(path, "summary.json"), encoding="utf-8") as fh:
            return json.load(fh)

    def test_a_3_overrun_folder_stays_void(self):
        d = os.path.join(tempfile.mkdtemp(), "run")
        write_folder(d, overruns=3)
        self.assertEqual(bench.summarise_dir(d, extra={"overruns": 3})["floor"]["result"], "void")   # at capture
        sm = self.report(d)
        self.assertEqual((sm["overruns"], sm["floor"]["result"]), (3, "void"))
        self.assertIn("3 frame window overrun(s): frames were lost between polls", sm["floor"]["reasons"])

    def test_a_clean_folder_stays_strict(self):
        d = os.path.join(tempfile.mkdtemp(), "run")
        write_folder(d, overruns=0)
        sm = self.report(d)
        self.assertEqual((sm["overruns"], sm["floor"]["result"]), (0, "strict"))

    def test_an_older_folder_keeps_its_summarys_count(self):
        # captured before overruns.jsonl existed: only summary.json holds the count
        d = os.path.join(tempfile.mkdtemp(), "run")
        write_folder(d, old_summary_overruns=2)
        sm = self.report(d)
        self.assertEqual((sm["overruns"], sm["floor"]["result"]), (2, "void"))
        self.assertEqual(self.report(d)["overruns"], 2)            # and again: the rewritten summary keeps it


class BenchRunTest(unittest.TestCase):
    def test_gpu_heat_cap_level_is_logged_where_the_clock_is_not(self):
        root = tempfile.mkdtemp()
        s = log.Session("bench-test", root=root, quiet=True)
        out = s.path("bench", "fold7")
        b = bench.Bench(Fold7Phone(), "app.gamenative", out, minutes=0.06, label="fold7", target_fps=30,
                        sample_s=0.5, progress_s=1.0, poll_s=0.25, logcat=False)
        sm = b.run()
        s.close("ok", 0)
        with open(os.path.join(out, "samples.jsonl"), encoding="utf-8") as fh:
            samples = [json.loads(ln) for ln in fh if ln.strip()]
        self.assertGreaterEqual(len(samples), 3)
        first, last = samples[0], samples[-1]
        self.assertEqual((first["gpu_mhz"], first["gpu_heat_level"], first["gpu_heat_cap_mhz"], first["gpu_user_level"]),
                         (None, 0, 1200, 0))
        self.assertEqual((last["gpu_heat_level"], last["gpu_heat_cap_mhz"]), (6, 734))
        th = sm["thermal"]
        self.assertEqual((th["gpu_heat_level_max"], th["gpu_heat_level_first_min"], th["gpu_heat_cap_mhz_min"]), (6, 6, 734))
        self.assertGreater(th["gpu_heat_capped_pct"], 0)
        with open(os.path.join(out, "samples.csv"), encoding="utf-8") as fh:
            self.assertIn("gpu_heat_level,gpu_heat_cap_mhz,gpu_user_level", fh.readline())
        with open(os.path.join(s.dir, "actions.jsonl"), encoding="utf-8") as fh:
            self.assertIn("the GPU's heat cap level (thermal_pwrlevel) is logged instead", fh.read())


    def test_short_run(self):
        root = tempfile.mkdtemp()
        s = log.Session("bench-test", root=root, quiet=True)
        out = s.path("bench", "sim")
        b = bench.Bench(FakePhone(), "app.gamenative", out, minutes=0.06, label="sim", target_fps=30,
                        sample_s=0.5, progress_s=1.0, poll_s=0.25)
        sm = b.run()
        s.close("ok", 0)
        self.assertGreater(sm["frames"]["frames"], 60)
        self.assertAlmostEqual(sm["frames"]["median_fps"], 30.0, delta=0.5)
        self.assertEqual(sm["events"].get("crash"), 1)  # the FATAL EXCEPTION line names the package
        self.assertFalse(sm["verdict"]["pass"])  # a crash fails the run
        for f in ("frames.csv", "samples.jsonl", "events.jsonl", "logcat.txt", "summary.json", "summary.md", "run.json"):
            self.assertTrue(os.path.isfile(os.path.join(out, f)), f)
        with open(os.path.join(out, "samples.jsonl"), encoding="utf-8") as fh:
            first = json.loads(fh.readline())
        self.assertEqual(first["skin_c"], 39.6)
        self.assertIsNotNone(first["headroom_approx"])
        with open(os.path.join(s.dir, "actions.jsonl"), encoding="utf-8") as fh:
            actions = fh.read()
        self.assertIn("bench.layer", actions)
        self.assertIn("bench.progress", actions)


if __name__ == "__main__":
    unittest.main()
