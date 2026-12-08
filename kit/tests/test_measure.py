import csv
import json
import os
import tempfile
import unittest

from helpers import FIXTURES

from f7kit import bench, ladder, stats, thermal


class StatsTest(unittest.TestCase):
    def test_steady_30(self):
        f = stats.frame_stats([1000 / 30] * 900, target_fps=30)
        self.assertEqual(f["median_fps"], 30.0)
        self.assertEqual(f["on_pace_pct"], 100.0)
        self.assertEqual(f["stutters"], 0)

    def test_stutters_and_gaps(self):
        iv = [25.0] * 1000 + [80.0] * 5 + [2500.0]
        f = stats.frame_stats(iv, target_fps=40)
        self.assertEqual(f["stutters"], 5)
        self.assertEqual(f["gaps_over_1s"], 1)
        self.assertLess(f["low01_fps"], f["median_fps"])

    def test_per_minute_and_sustained(self):
        times, ivs, t = [], [], 0.0
        for minute in range(10):
            ms = 25.0 if minute < 5 else 33.3
            for _ in range(int(60000 / ms)):
                t += ms / 1000
                times.append(t)
                ivs.append(ms)
        mins = stats.per_minute(times, ivs)
        self.assertGreaterEqual(len(mins), 10)
        self.assertAlmostEqual(stats.sustained_ratio(mins), 30.0 / 40.0, delta=0.02)

    def test_compare_rule(self):
        def run(m):
            return {"frames": {"median_fps": m}}
        win = stats.compare([run(30), run(30.5), run(29.8)], [run(36), run(35.5), run(36.2)])
        self.assertEqual(win["decision"], "B wins")
        tie = stats.compare([run(30), run(31), run(29)], [run(30.5), run(31), run(29.5)])
        self.assertTrue(tie["decision"].startswith("no clear difference"))

    def test_verdict(self):
        sm = {"frames": {"frames": 100, "median_fps": 30, "low1_fps": 12}, "events": {"kill": 1}, "thermal": {}}
        v = stats.verdict(sm, 30)
        self.assertFalse(v["pass"])
        self.assertTrue(any("kill" in r for r in v["reasons"]))


class ThermalTest(unittest.TestCase):
    def test_parse_fixture(self):
        with open(os.path.join(FIXTURES, "thermalservice.txt"), encoding="utf-8") as fh:
            th = thermal.parse_thermalservice(fh.read())
        self.assertEqual(th["status"], 1)
        self.assertEqual(th["skin_max"], 39.6)
        self.assertEqual(th["gpu_max"], 58.0)
        self.assertEqual(thermal.skin_severe_threshold(th), 43.0)
        self.assertAlmostEqual(thermal.approx_headroom(39.6, 43.0), (39.6 - 13.0) / 30.0, places=4)
        self.assertEqual(thermal.approx_headroom(10.0, 43.0), 0.0)

    def test_battery_and_power(self):
        b = thermal.parse_battery("Current Battery Service state:\n  AC powered: false\n  USB powered: true\n"
                                  "  status: 2\n  level: 81\n  voltage: 4212\n  temperature: 345\n")
        self.assertEqual((b["temp_c"], b["level"], b["charging"], b["usb_powered"]), (34.5, 81, True, True))
        self.assertEqual(thermal.power_watts(-1500000, 4200000), 6.3)  # microamps, microvolts
        self.assertEqual(thermal.power_watts(-1500, 4200000), 6.3)  # milliamps (some Samsung kernels)


SF_LATENCY = """8333333
0\t0\t0
1000000000\t1000100000\t1000050000
1033333333\t1033433333\t1033383333
1066666666\t9223372036854775807\t1066700000
1066666666\t1066766666\t1066716666
"""
SF_LIST = """Display 4619827259835644672 (HWC display 0): 1 layers
SurfaceView[app.gamenative/app.gamenative.MainActivity]#4513
SurfaceView[app.gamenative/app.gamenative.MainActivity](BLAST)#4514
Background for SurfaceView[app.gamenative/app.gamenative.MainActivity]#4515
app.gamenative/app.gamenative.MainActivity#4510
StatusBar#120
"""


class BenchParseTest(unittest.TestCase):
    def test_latency(self):
        period, ts = bench.parse_latency(SF_LATENCY)
        self.assertEqual(period, 8333333)
        self.assertEqual(ts, [1000100000, 1033433333, 1066766666])

    def test_pick_layer(self):
        c = bench.pick_layer(SF_LIST, "app.gamenative")
        self.assertEqual(c[0], "SurfaceView[app.gamenative/app.gamenative.MainActivity](BLAST)#4514")
        self.assertNotIn("Background for SurfaceView[app.gamenative/app.gamenative.MainActivity]#4515", c)

    def test_parse_sample(self):
        with open(os.path.join(FIXTURES, "thermalservice.txt"), encoding="utf-8") as fh:
            therm = fh.read()
        text = ("@@THERMAL\n" + therm + "@@BATTERY\n  level: 70\n  temperature: 360\n  status: 3\n"
                "@@CPU\n/sys/devices/system/cpu/cpufreq/policy0 3532800\n/sys/devices/system/cpu/cpufreq/policy6 4473600\n"
                "@@GPU\n900000000\n45 %\n@@POWER\n-1800000\n4100000\n"
                "@@PS\n  PID   UID NAME\n 4242 10321 app.gamenative\n 5000 10321 GTA5.exe\n 6000 10100 other\n")
        smp = bench.parse_sample(text, 43.0, 10321)
        self.assertEqual(smp["cpu_mhz"], {"policy0": 3532, "policy6": 4473})
        self.assertEqual((smp["gpu_mhz"], smp["gpu_busy_pct"]), (900, 45))
        self.assertEqual(smp["_pids"], [4242, 5000])
        self.assertAlmostEqual(smp["power_w"], 7.38, places=2)
        self.assertEqual(smp["battery_c"], 36.0)
        # skin 39.6 C against its own SEVERE threshold of 43 C: (39.6 - 13) / 30
        self.assertAlmostEqual(smp["headroom_approx"], 0.887, places=3)

    def test_caps_gpu_level_and_watts_from_dumpsys_battery(self):
        # The Fold 7 (4 Dec 2026): gpuclk and the battery's current_now refused to adb; scaling_max_freq,
        # thermal_pwrlevel and dumpsys battery's "current now" (microamps) readable.
        with open(os.path.join(FIXTURES, "thermalservice.txt"), encoding="utf-8") as fh:
            therm = fh.read()
        denied = "cat: /sys/class/power_supply/battery/current_now: Permission denied\n"
        text = ("@@THERMAL\n" + therm + "@@BATTERY\n  AC powered: false\n  USB powered: false\n  status: 3\n"
                "  level: 51\n  voltage: 3900\n  temperature: 270\n  current now: -1200000\n"
                "@@CPU\n/sys/devices/system/cpu/cpufreq/policy0 1996800 1996800\n"
                "/sys/devices/system/cpu/cpufreq/policy6 1958400 cat: scaling_max_freq: Permission denied\n"
                "@@GPU\ncat: /sys/class/kgsl/kgsl-3d0/gpuclk: Permission denied\n"
                "cat: /sys/class/kgsl/kgsl-3d0/gpu_busy_percentage: Permission denied\n"
                "@@GPULEVEL\n3\n@@POWER\n" + denied + denied.replace("current_now", "voltage_now") + "@@PS\n")
        smp = bench.parse_sample(text, 43.0, None)
        self.assertEqual(smp["cpu_mhz"], {"policy0": 1996, "policy6": 1958})
        self.assertEqual(smp["cpu_cap_mhz"], {"policy0": 1996})               # policy6's cap was not readable
        self.assertEqual((smp["gpu_mhz"], smp["gpu_thermal_level"]), (None, 3))
        self.assertTrue(smp["_gpu_readable"])
        self.assertAlmostEqual(smp["power_w"], 1.2 * 3.9, places=3)
        self.assertEqual((smp["power_from"], smp["plugged"]), ("dumpsys battery", False))
        self.assertIn("scaling_max_freq", bench.SAMPLE_SCRIPT)
        self.assertIn("thermal_pwrlevel", bench.SAMPLE_SCRIPT)
        self.assertEqual(thermal.parse_battery("  current now: 4032812\n")["current_now"], 4032812)

    def test_screen_and_siop_context(self):
        c = bench.parse_context("brightness 128\nbrightness_mode 1\nsiop 2\n")
        self.assertEqual(c, {"screen_brightness": 128, "adaptive_brightness": True, "siop_level": 2})
        c = bench.parse_context("brightness Exception\nbrightness_mode 0\nsiop \n")
        self.assertEqual(c, {"screen_brightness": None, "adaptive_brightness": False, "siop_level": None})
        self.assertEqual(bench._context_text(None), "not read")
        self.assertEqual(bench._context_text({"screen_brightness": 128, "adaptive_brightness": True, "siop_level": 2}),
                         "brightness 128 (adaptive on), sys.siop.level 2")

    def test_sample_headroom_is_per_skin_sensor(self):
        # Two skin sensors, each with its own SEVERE threshold: 31.2 C against 45 (0.54) and 36.5 C against 60
        # (0.22). Android takes the largest per-sensor result; the hottest sensor against the lowest threshold
        # would read 0.72.
        row = "\tTemperature{{mValue={v}, mType=3, mName={n}, mStatus=0}}\n"
        thr = ("\tTemperatureThreshold{{mType=3, mName={n}, mHotThrottlingThresholds=[NaN, {a}, {b}, {c}, 70.0, 75.0, 80.0], "
               "mColdThrottlingThresholds=[NaN, NaN, NaN, NaN, NaN, NaN, NaN]}}\n")
        therm = ("Thermal Status: 0\nCurrent temperatures from HAL:\n"
                 + row.format(v=31.2, n="skin") + row.format(v=36.5, n="skin-back")
                 + "Temperature static thresholds from HAL:\n"
                 + thr.format(n="skin", a=40.0, b=42.0, c=45.0) + thr.format(n="skin-back", a=50.0, b=55.0, c=60.0))
        smp = bench.parse_sample("@@THERMAL\n" + therm + "@@BATTERY\n  level: 70\n  temperature: 300\n", None, None)
        self.assertAlmostEqual(smp["headroom_approx"], 0.54, places=2)
        self.assertEqual(smp["skin_c"], 36.5)

    def test_summarise_dir(self):
        d = tempfile.mkdtemp()
        with open(os.path.join(d, "run.json"), "w") as fh:
            json.dump({"label": "t", "package": "app.gamenative", "target_fps": 30, "refresh_hz": 120, "minutes": 2}, fh)
        with open(os.path.join(d, "frames.csv"), "w", newline="") as fh:
            w = csv.writer(fh)
            w.writerow(["present_ns", "interval_ms", "t_s"])
            t = 0.0
            for i in range(3600):
                t += 1 / 30
                w.writerow([int(t * 1e9), f"{1000 / 30:.3f}", f"{t:.3f}"])
        with open(os.path.join(d, "samples.jsonl"), "w") as fh:
            fh.write(json.dumps({"t": 5, "skin_c": 36.0, "headroom_approx": 0.7, "gpu_mhz": 900, "power_w": 6.0}) + "\n")
        with open(os.path.join(d, "events.jsonl"), "w") as fh:
            fh.write(json.dumps({"t": 30, "kind": "fps_cap", "relevant": True, "line": "x"}) + "\n")
        sm = bench.summarise_dir(d)
        self.assertTrue(sm["verdict"]["pass"], sm["verdict"])
        self.assertEqual(sm["frames"]["median_fps"], 30.0)
        self.assertTrue(os.path.isfile(os.path.join(d, "summary.md")))
        # watts only from unplugged samples; the lowest CPU caps and the worst GPU thermal level
        with open(os.path.join(d, "samples.jsonl"), "w") as fh:
            for smp in ({"t": 5, "power_w": 6.0, "plugged": False, "cpu_cap_mhz": {"policy0": 3532, "policy6": 4473},
                         "gpu_thermal_level": 0, "power_from": "dumpsys battery"},
                        {"t": 10, "power_w": 4.0, "plugged": True, "charging": True,
                         "cpu_cap_mhz": {"policy0": 1996, "policy6": 1958}, "gpu_thermal_level": 3}):
                fh.write(json.dumps(smp) + "\n")
        with open(os.path.join(d, "run.json"), "w") as fh:
            json.dump({"label": "t", "package": "app.gamenative", "target_fps": 30, "refresh_hz": 120, "minutes": 2,
                       "start_context": {"screen_brightness": 128, "adaptive_brightness": False, "siop_level": 0},
                       "start_void": "Thermal status 2 (moderate): wait for 0 (none)."}, fh)
        sm = bench.summarise_dir(d)
        th = sm["thermal"]
        self.assertEqual((th["power_w_avg"], th["power_w_samples_left_out"], th["power_from"]), (6.0, 1, "dumpsys battery"))
        self.assertEqual(th["cpu_cap_mhz_lowest"], {"policy0": 1996, "policy6": 1958})
        self.assertEqual(th["gpu_thermal_level_max"], 3)
        self.assertEqual(sm["floor"]["result"], "void")
        with open(os.path.join(d, "summary.md"), encoding="utf-8") as fh:
            md = fh.read()
        self.assertIn("start brightness 128 (adaptive off), sys.siop.level 0; end not read", md)
        self.assertIn("**This run started warm and does not count:**", md)
        with open(os.path.join(d, "samples.csv"), encoding="utf-8") as fh:
            head = fh.readline()
        self.assertIn("cpu_policy6_cap_mhz", head)
        self.assertIn("gpu_thermal_level", head)


class LadderTest(unittest.TestCase):
    """Same cases as kit/gamenative's AdaptiveFpsCapLadderTest.kt, so the twins stay in step."""

    def run_cap(self, cap, cycles, headroom):
        out = []
        for _ in range(cycles):
            ch = cap.on_cycle(float(cap.effective_cap), thermal_headroom=headroom)
            if ch:
                cap.commit(ch)
                out.append(ch)
        return out

    def capped(self, user, hz=120):
        c = ladder.AdaptiveFpsCap()
        c.observe_cap(user, hz)
        return c

    def test_ladders(self):
        self.assertEqual(ladder.ladder_for(60), [60, 45, 30])
        self.assertEqual(ladder.ladder_for(40), [40, 30, 20])
        self.assertEqual(ladder.ladder_for(60, 120), [60, 40, 30, 24, 20])
        self.assertEqual(ladder.ladder_for(120, 120), [120, 60, 40, 30, 24, 20])
        self.assertEqual(ladder.ladder_for(45, 120), [45, 40, 30, 24, 20])
        self.assertEqual(ladder.ladder_for(90, 90), [90, 45, 30])
        self.assertEqual(ladder.ladder_for(144, 144), [144, 72, 48, 36, 24])
        self.assertEqual(ladder.ladder_for(15, 120), [])

    def test_thermal_rules(self):
        c = self.capped(40)
        ch = self.run_cap(c, ladder.THERMAL_CYCLES_BEFORE_STEP, 0.9)
        self.assertEqual([(x.from_fps, x.to_fps, x.reason) for x in ch], [(40, 30, ladder.THERMAL_REASON)])
        self.assertEqual(self.run_cap(c, ladder.THERMAL_BACKOFF_CYCLES + 200, 0.77), [])
        c2 = self.capped(60)
        self.assertEqual([x.to_fps for x in self.run_cap(c2, ladder.THERMAL_CYCLES_BEFORE_STEP, 0.95)], [40])
        self.assertEqual(self.run_cap(c2, ladder.THERMAL_DWELL_CYCLES - 1, 0.95), [])
        self.assertEqual([x.to_fps for x in self.run_cap(c2, 1, 0.95)], [30])

    def test_cool_probe(self):
        c = self.capped(40)
        self.run_cap(c, ladder.THERMAL_CYCLES_BEFORE_STEP, 0.9)
        probes = self.run_cap(c, ladder.THERMAL_BACKOFF_CYCLES + ladder.HEADROOM_CYCLES_BEFORE_PROBE, 0.5)
        self.assertTrue(any(p.action == ladder.ACTION_PROBE and p.to_fps == 40 for p in probes))

    def test_deficit_step(self):
        c = self.capped(40)
        out = []
        for _ in range(ladder.CYCLES_BEFORE_STEP):
            ch = c.on_cycle(30.0)
            if ch:
                c.commit(ch)
                out.append(ch)
        self.assertEqual([(x.to_fps, x.reason) for x in out], [(30, ladder.TRIGGER_REASON)])

    def test_replay(self):
        trace = [(40.0, 0.9)] * 60 + [(40.0, 0.5)] * 30
        r = ladder.replay(trace, 40, 120)
        self.assertEqual(r["changes"][0]["to"], 30)


if __name__ == "__main__":
    unittest.main()


class NewSurfaceFlingerTest(unittest.TestCase):
    def test_requested_layer_state_and_exit_events(self):
        listing = ("RequestedLayerState{775499e app.gamenative/app.gamenative.MainActivityAliasDefault#21393 parentId=21384}\n"
                   "RequestedLayerState{13ff28a SurfaceView[app.gamenative/app.gamenative.MainActivityAliasDefault]@0(BLAST)#21928 parentId=21927}\n")
        self.assertEqual(bench.pick_layer(listing, "app.gamenative")[0],
                         "SurfaceView[app.gamenative/app.gamenative.MainActivityAliasDefault]@0(BLAST)#21928")
        line = "I ActivityManager: Process PhantomProcessRecord {a6356de 28453:27052:Z:\\gn-activate.exe/u0a612} died"
        kinds = [k for k, rx in bench.HIGHLIGHTS if rx.search(line)]
        self.assertEqual(kinds[0], "exit")
        killed = "I ActivityManager: Killing PhantomProcessRecord {1 2:3:wine/u0a612}: Trimming phantom processes"
        self.assertEqual([k for k, rx in bench.HIGHLIGHTS if rx.search(killed)][0], "kill")


class FlipCounterTest(unittest.TestCase):
    def test_parse_flips(self):
        self.assertEqual(bench.parse_flips("Result: Parcel(00000000 0001a2b3   '........')"), 0x1a2b3)
        self.assertIsNone(bench.parse_flips("Result: Parcel(fffffffe '....')"))
        self.assertIsNone(bench.parse_flips("service: not found"))
