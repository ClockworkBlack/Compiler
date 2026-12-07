"""Runs the whole bench loop for a few seconds against a simulated phone."""

import io
import json
import os
import tempfile
import time
import unittest

from helpers import FIXTURES

from f7kit import bench, log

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
