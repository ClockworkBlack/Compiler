"""The heat tools: the runner-log reader (heatlog) and the phone start check (heat). No phone needed."""

import io
import os
import tempfile
import unittest
from contextlib import redirect_stdout

from helpers import FIXTURES, FakeAdb

from f7kit import cli, heat, heatlog


def _log(name):
    with open(os.path.join(FIXTURES, name), encoding="utf-8") as fh:
        return fh.read()


THERMAL = """IsStatusOverride: false
Thermal Status: {status}
Current temperatures from HAL:
\tTemperature{{mValue={battery}, mType=2, mName=battery, mStatus=0}}
\tTemperature{{mValue={skin}, mType=3, mName=skin, mStatus=0}}
Temperature static thresholds from HAL:
\tTemperatureThreshold{{mType=3, mName=skin, mHotThrottlingThresholds=[NaN, 39.0, 41.0, 43.0, 45.0, 47.0, 55.0], mColdThrottlingThresholds=[NaN, NaN, NaN, NaN, NaN, NaN, NaN]}}
"""


def phone(status=0, skin=30.0, battery=29.0, level=70, charge_status=3, ac="false", usb="false", wireless="false",
          caps=((3532800, 3532800), (4473600, 4473600)), gpu=(160000000, 1100000000), gpu_steps="",
          headroom="cmd: Can't find service: thermalservice", mem_kb=9000000, swap_total_kb=20971520,
          swap_free_kb=20000000):
    cpu = "".join(f"/sys/devices/system/cpu/cpufreq/policy{i * 6} {cap} {top}\n" for i, (cap, top) in enumerate(caps))
    return ("@@THERMAL\n" + THERMAL.format(status=status, skin=skin, battery=battery)
            + f"@@HEADROOM\n{headroom}\n"
            + f"@@BATTERY\n  AC powered: {ac}\n  USB powered: {usb}\n  Wireless powered: {wireless}\n"
              f"  status: {charge_status}\n  level: {level}\n  temperature: {int(battery * 10)}\n"
            + "@@CPU\n" + cpu
            + "@@GPU\n" + "".join(f"{x}\n" for x in gpu)
            + f"@@GPUSTEPS\n{gpu_steps}\n"
            + f"@@MEM\nMemAvailable:   {mem_kb} kB\nSwapTotal:      {swap_total_kb} kB\nSwapFree:       {swap_free_kb} kB\n"
            + "@@END\n")


class RunnerLogTest(unittest.TestCase):
    def test_hot_session_is_read(self):
        p = heatlog.parse(_log("runner-hot.log"))
        self.assertEqual(len(p["pace"]), 6)
        first = p["pace"][0]
        self.assertEqual((first["frame"], first["thermal"], first["headroom"]), (140, 4, 1.13))
        self.assertEqual(first["cpu_mhz"], [[960, 960], [1017, 1017]])      # clock now, cap
        self.assertEqual(first["gpu_mhz"], [160, 160])
        self.assertEqual(first["floor"], "KGSL 100 % (0)")
        self.assertAlmostEqual(first["at_s"], 15.0)                         # first frame at 10 s + a 5 s window
        self.assertEqual(p["overlay"][0]["cpu_caps"], [[960, 3532], [1017, 4473]])   # cap, top clock
        f = p["facts"]
        self.assertTrue(f["floor_host_dcvs"])
        self.assertFalse(f["floor_default_off"])
        self.assertEqual((f["prewarm_threads"], f["pipelines_made"]), (4, 1674))
        self.assertEqual((f["swap_first_mib"], f["swap_last_mib"], f["own_swap_max_mib"]), (625, 8443, 4421))
        self.assertEqual(f["swapchains"], ["1080x2520", "1968x2184"])
        self.assertEqual(f["ended"], "stopped by the user")

    def test_hot_session_verdict(self):
        rep = heatlog.analyze(heatlog.parse(_log("runner-hot.log")))
        self.assertEqual(rep["verdict"], "hot")
        self.assertEqual((rep["start"]["thermal"], rep["start"]["headroom"]), (4, 1.16))
        self.assertEqual(rep["throttled_share"], 1.0)
        self.assertLess(rep["headroom_per_min"], 0)                         # it was cooling while it ran
        self.assertEqual(rep["gpu_cap_mhz"], {"min": 160, "max": 222})
        self.assertEqual((rep["fps"]["menu_windows"], rep["fps"]["light_windows"], rep["fps"]["heavy_windows"]), (3, 0, 3))
        self.assertEqual(rep["fps"]["heavy_median"], 4.0)
        self.assertEqual(rep["fps_by_status"], {4: {"median": 4.0, "windows": 3}})
        text = heatlog.format_report(rep, "x.log")
        for needle in ("already hot when the game started", "cooling while the game ran", "960 of 3532 MHz",
                       "DM_VK_GPU_FLOOR=0", "Background pipeline compiles", "compressed swap",
                       "cover screen (folded)", "main screen (unfolded)", "open scenes 4.0 fps",
                       "median 4.0 fps over 3 windows, target 20", "reaches 1200 MHz"):
            self.assertIn(needle, text)
        self.assertNotIn("/sdcard", str(heatlog.parse(_log("runner-hot.log"))["facts"].get("env")))

    def test_cool_session_verdict(self):
        p = heatlog.parse(_log("runner-cool.log"))
        rep = heatlog.analyze(p)
        self.assertEqual(rep["start"]["thermal"], 0)
        self.assertNotEqual(rep["verdict"], "hot")
        self.assertGreater(rep["headroom_per_min"], 0)
        self.assertAlmostEqual(rep["minutes_to_severe"], (1.0 - 0.74) / rep["headroom_per_min"], delta=0.06)
        self.assertEqual(rep["verdict"], "warm")                            # warming fast: 1.0 in about a minute
        self.assertTrue(p["facts"]["floor_default_off"])
        text = heatlog.format_report(rep)
        self.assertIn("Cool start", text)
        self.assertNotIn("DM_VK_GPU_FLOOR=0", text)                         # the floor is already off in this build

    def test_samsung_app_ceiling_is_not_heat(self):
        # Thermal status 0 with the CPU held at 1996 / 1958 MHz: Samsung's ceiling for the app, not a hot phone,
        # although the runner's own dot is red from it.
        rep = heatlog.analyze(heatlog.parse(_log("runner-cool-samsung-ceiling.log")))
        self.assertNotEqual(rep["verdict"], "hot")
        notes = [t for k, t in rep["findings"] if k == "note"]
        self.assertTrue(any("It is not heat" in t for t in notes))
        self.assertFalse(any(k == "fail" for k, _ in rep["findings"]))
        # the same caps on a phone that reads warm are still reported as a problem
        warm = _log("runner-cool-samsung-ceiling.log").replace("thermal status 0, headroom 0.62", "thermal status 2, headroom 0.92")
        self.assertTrue(any(k == "fail" and "CPU clocks capped" in t for k, t in heatlog.analyze(heatlog.parse(warm))["findings"]))

    def test_no_thermal_lines(self):
        rep = heatlog.analyze(heatlog.parse("[dm] something else\n[nxlaunch] device samsung SM-F966U1, Android 16\n"))
        self.assertEqual(rep["verdict"], "no-data")
        self.assertIn("no thermal reading", rep["findings"][0][1])

    def test_table_has_a_row_per_pace_line(self):
        table = heatlog.format_table(heatlog.parse(_log("runner-hot.log")))
        self.assertEqual(len(table.strip().splitlines()), 2 + 6)
        self.assertIn("| 160 / 160 |", table)

    def test_cli_exit_codes(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = os.path.join(tmp, "heat.txt")
            buf = io.StringIO()
            with redirect_stdout(buf):
                hot = cli.main(["--log-dir", tmp, "heat", "log", os.path.join(FIXTURES, "runner-hot.log"),
                                "--table", "--out", out])
                cool = cli.main(["--log-dir", tmp, "heat", "log", os.path.join(FIXTURES, "runner-cool.log")])
            self.assertEqual(hot, cli.EXIT_FAIL)
            self.assertEqual(cool, cli.EXIT_OK)
            self.assertIn("Heat verdict for runner-hot.log: HOT", buf.getvalue())
            with open(out, encoding="utf-8") as fh:
                self.assertIn("| Line | Frame |", fh.read())


class PhoneCheckTest(unittest.TestCase):
    def test_cool_phone_is_ready(self):
        r = heat.parse(phone())
        v = heat.judge(r)
        self.assertEqual((r["thermal_status"], r["skin_c"], r["battery_c"]), (0, 30.0, 29.0))
        self.assertAlmostEqual(r["headroom"], (30.0 - 13.0) / 30.0)          # severe 43 C, 30 degrees a unit
        self.assertEqual((r["gpu_mhz"], r["gpu_cap_mhz"], r["gpu_top_mhz"]), (160, 1100, 1200))   # 1100 of 1200: no cap
        self.assertEqual(r["power"], "battery")
        self.assertEqual(r["swap_used_mib"], 949)                               # 20480 - 19531 MiB
        self.assertTrue(v["ready"])
        self.assertIn("READY", heat.render(r, v))

    def test_hot_phone_waits(self):
        r = heat.parse(phone(status=4, skin=47.8, battery=41.5, caps=((960000, 3532800), (1017600, 4473600)),
                             gpu=(160000000, 160000000)))
        v = heat.judge(r)
        self.assertFalse(v["ready"])
        self.assertFalse(v["cool"])
        joined = " ".join(v["wait"])
        for needle in ("Thermal status 4 (critical)", "headroom 1.16", "Battery 41.5 C", "policy0 960 of 3532 MHz",
                       "GPU clock is capped at 160 of 1200 MHz"):          # 160 is a step of the Fold 7's GPU
            self.assertIn(needle, joined)
        self.assertIn("NOT YET", heat.render(r, v))

    def test_gpu_cap_alone_makes_it_wait(self):
        steps = "1200000000 1100000000 1050000000 967000000 900000000 832000000 734000000 660000000 607000000 525000000"
        r = heat.parse(phone(gpu=(525000000, 525000000), gpu_steps=steps))
        self.assertEqual(r["gpu_top_mhz"], 1200)                             # the kernel's own list wins
        v = heat.judge(r)
        self.assertFalse(v["cool"])
        self.assertIn("525 of 1200 MHz", " ".join(v["wait"]))

    def test_android_headroom_is_preferred(self):
        r = heat.parse(phone(skin=30.0, headroom="Headroom in 10 seconds: 0.91"))
        self.assertEqual((r["headroom"], r["headroom_from"]), (0.91, "Android's forecast"))
        self.assertFalse(heat.judge(r)["cool"])
        self.assertTrue(heat.judge(r, headroom_ok=0.95)["cool"])             # the limit is an option

    def test_usb_cable_is_a_note_not_a_blocker(self):
        r = heat.parse(phone(charge_status=2, usb="true"))                   # adb over USB always charges a little
        v = heat.judge(r)
        self.assertTrue(v["ready"])
        self.assertIn("USB port", " ".join(v["note"]))

    def test_charge_limit_holding_is_a_note(self):
        v = heat.judge(heat.parse(phone(charge_status=4, ac="true")))        # plugged in, not charging
        self.assertTrue(v["ready"])
        self.assertIn("not charging", " ".join(v["note"]))

    def test_cool_but_charging_and_short_of_memory(self):
        r = heat.parse(phone(charge_status=2, ac="true", mem_kb=4400000, swap_free_kb=14000000))
        v = heat.judge(r)
        self.assertTrue(v["cool"])
        self.assertFalse(v["ready"])
        self.assertEqual(len(v["fix"]), 3)                                   # charging, memory, swap
        self.assertIn("COOL, but fix this first", heat.render(r, v))
        self.assertFalse(heat.judge(heat.parse(phone(wireless="true", charge_status=2)))["ready"])

    def test_wait_polls_until_cool(self):
        outs = [phone(status=3, skin=44.0, battery=39.0), phone(status=1, skin=38.0, battery=36.0), phone()]

        class Cooling(FakeAdb):
            def shell(self, cmd, timeout=None, check=False, label="adb.shell"):
                self.calls.append(cmd)
                return outs[min(len(self.calls) - 1, len(outs) - 1)]

        adb, slept, now = Cooling([]), [], [0.0]

        def sleep(sec):
            slept.append(sec)
            now[0] += sec

        res = heat.wait(adb, max_min=10, every_s=30, sleep=sleep, clock=lambda: now[0])
        self.assertFalse(res["timed_out"])
        self.assertEqual(len(adb.calls), 3)
        self.assertEqual(slept, [30, 30])
        self.assertEqual(res["minutes"], 1.0)                                # the cooling curve, one point a poll
        self.assertEqual([p["status"] for p in res["curve"]], [3, 1, 0])

    def test_wait_gives_up(self):
        adb, now = FakeAdb([("@@THERMAL", phone(status=2, skin=41.5, battery=38.0))]), [0.0]

        def sleep(sec):
            now[0] += sec

        res = heat.wait(adb, max_min=1, every_s=30, sleep=sleep, clock=lambda: now[0])
        self.assertTrue(res["timed_out"])
        self.assertFalse(res["verdict"]["cool"])


if __name__ == "__main__":
    unittest.main()
