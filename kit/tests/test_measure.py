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
        win = stats.compare([run(30), run(30.5), run(29.8), run(30.1)], [run(36), run(35.5), run(36.2), run(36)])
        self.assertEqual(win["decision"], "B wins")
        # three runs per arm name no winner (report 13, finding 6)
        three = stats.compare([run(30), run(30.5), run(29.8)], [run(36), run(35.5), run(36.2)])
        self.assertTrue(three["decision"].startswith("B ahead, no winner"))
        # lower is better for late frames and spread (FPS 07, gap 7): B's fewer late frames win
        late = lambda p: {"floor": {"late_pct": p}, "frames": {}}
        self.assertEqual(stats.compare([late(12), late(11), late(13), late(12)], [late(2), late(1.5), late(2.5), late(2)],
                                       "late_pct")["decision"], "B wins")
        spread = lambda v: {"frames": {"frametime_stdev_ms": v}}
        self.assertEqual(stats.compare([spread(9), spread(10), spread(11), spread(10)],
                                       [spread(3), spread(3.5), spread(2.5), spread(3)], "frametime_stdev_ms")["decision"],
                         "B wins")
        # under a cap the 1% low is not judged
        capped = lambda v: {"run": {"target_fps": 30}, "frames": {"low1_fps": v}}
        self.assertTrue(stats.compare([capped(20)] * 4, [capped(30)] * 4, "low1_fps")["decision"].startswith("not judged"))
        self.assertNotIn("low1_fps", stats.repeatability([capped(20), capped(30)])["metrics"])
        tie = stats.compare([run(30), run(31), run(29)], [run(30.5), run(31), run(29.5)])
        self.assertTrue(tie["decision"].startswith("no clear difference"))

    def test_wilson_and_late_events(self):
        # report 13, finding 5
        lo, hi = stats.wilson(6, 1000)
        self.assertTrue(lo < 0.6 < hi)
        self.assertAlmostEqual(hi, 1.30, delta=0.05)
        self.assertEqual(stats.wilson(0, 0), (None, None))
        self.assertEqual(stats.late_events([33, 50, 50, 50, 33, 33, 50, 33], 37.5), 2)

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
        # 5 Dec 2026 on F966U1UES5AYJ3: gpuclk refused, clock_mhz read
        smp = bench.parse_sample(text.replace("@@GPU\n900000000\n45 %\n",
                                              "@@GPU\n/system/bin/sh: cat: /sys/class/kgsl/kgsl-3d0/gpuclk: "
                                              "Permission denied\n45 %\n@@GPUMHZ\n222\n"), 43.0, 10321)
        self.assertEqual((smp["gpu_mhz"], smp["gpu_busy_pct"]), (222, 45))
        self.assertEqual(smp["battery_c"], 36.0)
        # skin 39.6 C against its own SEVERE threshold of 43 C: (39.6 - 13) / 30
        self.assertAlmostEqual(smp["headroom_approx"], 0.887, places=3)
        self.assertFalse(smp["external_power"])
        # a USB cable with the battery full (status 5): not charging, but external power (FPS 07, section 3, gap 4)
        cabled = text.replace("  status: 3\n", "  USB powered: true\n  status: 5\n")
        smp = bench.parse_sample(cabled, 43.0, 10321)
        self.assertEqual((smp["charging"], smp["external_power"]), (False, True))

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
            # a cable went in: its watts are the battery's net current, left out of the average (FPS 07, gap 5)
            fh.write(json.dumps({"t": 10, "skin_c": 36.0, "power_w": 0.5, "external_power": True}) + "\n")
        with open(os.path.join(d, "events.jsonl"), "w") as fh:
            fh.write(json.dumps({"t": 30, "kind": "fps_cap", "relevant": True, "line": "x"}) + "\n")
        sm = bench.summarise_dir(d)
        self.assertTrue(sm["verdict"]["pass"], sm["verdict"])
        self.assertEqual(sm["frames"]["median_fps"], 30.0)
        self.assertEqual((sm["thermal"]["power_w_avg"], sm["thermal"]["power_samples_skipped"]), (6.0, 1))
        self.assertIn("the phone was on external power during the run", sm["floor"]["reasons"])
        self.assertTrue(os.path.isfile(os.path.join(d, "summary.md")))
        # a run that started warm (f7 ab or f7 repeat with --start-check void), and the screen context
        with open(os.path.join(d, "run.json"), "w") as fh:
            json.dump({"label": "t", "package": "app.gamenative", "target_fps": 30, "refresh_hz": 120, "minutes": 2,
                       "start_context": {"screen_brightness": 128, "adaptive_brightness": False, "siop_level": 0},
                       "start_check": {"thermal_status": 2, "headroom": 0.91},
                       "start_void": "Thermal status 2 (moderate): wait for 0 (none)."}, fh)
        sm = bench.summarise_dir(d)
        self.assertEqual(sm["floor"]["result"], "void")
        self.assertIn("the run started warm (the start check failed: Thermal status 2 (moderate): wait for 0 (none).)",
                      sm["floor"]["reasons"])
        with open(os.path.join(d, "summary.md"), encoding="utf-8") as fh:
            md = fh.read()
        self.assertIn("start brightness 128 (adaptive off), sys.siop.level 0; end not read", md)
        self.assertIn("- Start check: thermal status 2, headroom 0.91", md)
        self.assertIn("**This run started warm and does not count:**", md)

    def test_screen_and_siop_context(self):
        c = bench.parse_context("brightness 128\nbrightness_mode 1\nsiop 2\n")
        self.assertEqual(c, {"screen_brightness": 128, "adaptive_brightness": True, "siop_level": 2})
        c = bench.parse_context("brightness Exception\nbrightness_mode 0\nsiop \n")
        self.assertEqual(c, {"screen_brightness": None, "adaptive_brightness": False, "siop_level": None})
        self.assertEqual(bench._context_text(None), "not read")
        self.assertEqual(bench._context_text({"screen_brightness": 128, "adaptive_brightness": True, "siop_level": 2}),
                         "brightness 128 (adaptive on), sys.siop.level 2")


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


class CeilingTest(unittest.TestCase):
    def test_caps_are_read_and_the_first_drop_is_timed(self):
        # FPS 07, section 3, gaps 3 and 6: each cluster's and the GPU's cap against its top clock
        text = ("@@CEIL\n/sys/devices/system/cpu/cpufreq/policy0 1996800 3532800\n"
                "/sys/devices/system/cpu/cpufreq/policy6 4473600 4473600\n"
                "gpu 1200 1200 1100 1050 967 900 832 734 660 607 525 443 389 342 222 160 \n@@PS\n")
        smp = bench.parse_sample(text, 45.0, None)
        self.assertEqual(smp["caps_mhz"], {"policy0": [1996, 3532], "policy6": [4473, 4473], "gpu": [1200, 1200]})
        self.assertIsNone(smp["siop_level"])
        mem = text.replace("@@PS", "@@MEM\nMemAvailable:    8192000 kB\nSwapTotal:       8388604 kB\nSwapFree:        4194302 kB\n@@PS")
        smem = bench.parse_sample(mem, 45.0, None)
        self.assertEqual((smem["mem_available_mib"], smem["swap_used_mib"]), (8000, 4096))
        # sysfs current refused over adb on the Fold 7 (RD6): the watts come from dumpsys battery
        refused_pw = text.replace("@@CEIL", "@@BATTERY\n  voltage: 4000\n  current now: -1500000\n"
                                            "@@POWER\n/sys/class/power_supply/battery/current_now: Permission denied\n@@CEIL")
        self.assertEqual(bench.parse_sample(refused_pw, 45.0, None)["power_w"], 6.0)
        self.assertEqual(bench.parse_sample(text.replace("@@PS", "@@SIOP\n2\n@@PS"), 45.0, None)["siop_level"], 2)
        self.assertEqual([n for n, _ in bench.CLAMP_SNAPSHOTS], ["perfservice-60s", "power-60s", "performance-hint-60s"])
        refused = text.replace("gpu 1200 1200", "gpu /system/bin/sh: Permission denied")
        self.assertNotIn("gpu", bench.parse_sample(refused, 45.0, None)["caps_mhz"])
        top = {"policy0": [3532, 3532], "gpu": [1200, 1200]}
        cut = {"policy0": [3532, 3532], "gpu": [734, 1200]}
        samples = [{"t": t, "caps_mhz": top if t < 300 else cut} for t in range(0, 1300, 5)]
        c = bench.ceilings(samples)
        self.assertEqual(c["first_ceiling_drop_s"], 300)
        self.assertEqual(c["ceiling_pct_at_min"]["2"], {"gpu": 100, "policy0": 100})
        self.assertEqual(c["ceiling_pct_at_min"]["20"]["gpu"], 61)
        self.assertNotIn("30", c["ceiling_pct_at_min"])
        self.assertEqual(bench.ceilings([{"t": 5}]), {})
        st = [{"t": 0, "thermal_status": 0}, {"t": 5, "thermal_status": 0}, {"t": 170, "thermal_status": 2},
              {"t": 175}, {"t": 180, "thermal_status": 3}, {"t": 185, "thermal_status": 2}]
        self.assertEqual(bench.status_changes(st), [[0, 0], [170, 2], [180, 3], [185, 2]])

    def test_timestats_are_read_as_a_second_source(self):
        # FPS 07, section 2 and section 3, gap 8; the layout of AOSP's TimeStatsHelper dump
        text = ("SurfaceFlinger TimeStats:\ntotalFrames = 9999\n"
                "layerName = com.android.systemui/StatusBar#0\npackageName = com.android.systemui\ntotalFrames = 50\n"
                "averageFPS = 1.000\npresentToPresent histogram is as below:\n16ms=50 \n"
                "layerName = SurfaceView[dev.nxnative.android.f7/.Game](BLAST)#123\npackageName = dev.nxnative.android.f7\n"
                "totalFrames = 1000\ndroppedFrames = 0\naverageFPS = 29.800\n"
                "presentToPresent histogram is as below:\n32ms=10 33ms=950 36ms=20 38ms=15 50ms=5 \n"
                "acquireToPresent histogram is as below:\n10ms=1000 \n")
        lays = bench.parse_timestats(text)
        self.assertEqual(len(lays), 2)
        t = bench.timestats_summary(text, "dev.nxnative.android.f7", None)
        self.assertEqual((t["total_frames"], t["average_fps"], t["presents"], t["over_38ms_pct"]), (1000, 29.8, 1000, 2.0))
        self.assertEqual(bench.timestats_summary(text, "app.gamenative", None), {})

    def test_a_failed_run_is_classified(self):
        # FPS 07, section 7
        mins = [{"minute": m, "late_pct": 0.5 if m < 5 else 8.0} for m in range(2, 22)]
        fail = {"result": "fail", "minutes": mins}
        hot = [{"t": 0, "thermal_status": 3}]
        self.assertEqual([c["cause"] for c in bench.classify(fail, {}, {}, hot)], ["hot start"])
        warm = [{"t": 0, "thermal_status": 0}, {"t": 600, "thermal_status": 2}]
        causes = bench.classify(fail, {"thermal_status_max": 2, "first_ceiling_drop_s": 30}, {"kill": 1}, warm)
        self.assertEqual([c["cause"] for c in causes], ["policy clamp", "heat", "memory"])
        low = bench.classify(fail, {"mem_available_min_mib": 995}, {}, [{"t": 0, "thermal_status": 0}])
        self.assertEqual([c["cause"] for c in low], ["memory"])
        self.assertIn("995 MiB", low[0]["why"])
        self.assertEqual(bench.classify({"result": "practical", "minutes": mins}, {}, {}, hot), [])
        voided = {"result": "void", "judged_result": "fail", "minutes": mins}
        self.assertEqual([c["cause"] for c in bench.classify(voided, {}, {}, hot)], ["hot start"])


class BenchDefaultsTest(unittest.TestCase):
    def test_the_floor_comes_from_the_manifest_or_floor(self):
        from f7kit import cli
        self.assertEqual(cli.manifest_floor({"targets": {"sustained_fps": 30}}), 30.0)
        self.assertIsNone(cli.manifest_floor({"targets": {"light_scenes_fps": 30, "outdoor_fps": 20}}))
        self.assertIsNone(cli.manifest_floor(None))
        self.assertEqual(cli.build_parser().parse_args(["bench", "--package", "x", "--floor", "20"]).floor, 20.0)

    def test_a_30_cap_run_at_50_ms_is_late_for_30_but_not_for_a_20_floor(self):
        def run(floor, start_status=None):
            d = tempfile.mkdtemp()
            meta = {"label": "t", "package": "p", "target_fps": 30, "refresh_hz": 120, "minutes": 22}
            if floor:
                meta["floor_fps"] = floor
            with open(os.path.join(d, "run.json"), "w") as fh:
                json.dump(meta, fh)
            with open(os.path.join(d, "frames.csv"), "w", newline="") as fh:
                w = csv.writer(fh)
                w.writerow(["present_ns", "interval_ms", "t_s"])
                t = 0.0
                while t < 22 * 60:
                    t += 0.05
                    w.writerow([int(t * 1e9), "50.000", f"{t:.3f}"])
            for name in ("samples.jsonl", "events.jsonl"):
                open(os.path.join(d, name), "w").close()
            if start_status is not None:
                with open(os.path.join(d, "samples.jsonl"), "w") as fh:
                    fh.write(json.dumps({"t": 0, "thermal_status": start_status}) + "\n")
            return d, bench.summarise_dir(d)
        self.assertEqual(run(None)[1]["floor"]["result"], "fail")
        d, sm = run(20)
        self.assertIn(sm["floor"]["result"], ("strict", "practical"))
        with open(os.path.join(d, "summary.md"), encoding="utf-8") as fh:
            self.assertIn("floor judged at 20 fps", fh.read())
        # a start at thermal status 2 or more voids the run (STATE.md, "Decisions already made"; FPS 07 gap 4)
        _, hot = run(20, start_status=2)
        self.assertEqual((hot["floor"]["result"], hot["floor"]["judged_result"]), ("void", hot["floor"]["judged_result"]))
        self.assertIn("thermal status 2", hot["floor"]["reasons"][-1])
        self.assertEqual(run(20, start_status=1)[1]["floor"]["result"], sm["floor"]["result"])

    def test_bench_measures_long_enough_for_a_floor_verdict_by_default(self):
        # minute 1 is not judged and a verdict needs FLOOR_MIN_MINUTES judged minutes (chain D7.14, L7.19)
        from f7kit import cli, stats
        args = cli.build_parser().parse_args(["bench", "--package", "app.gamenative"])
        self.assertEqual(args.minutes, stats.FLOOR_MIN_MINUTES + 1)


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
