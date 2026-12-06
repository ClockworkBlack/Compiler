"""The heat tool reads Banana Native F7's battery field (patch 0016) and sorts each GPU cap cut by what moved with it."""
import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from f7kit import heatlog  # noqa: E402


def pace(frame, thermal, headroom, cap, battery=None):
    line = (f"[dm] [vk] pace up to frame {frame} (5.0 s): interval 2 100 %; 29.9 fps; GPU busy p50/p90 20.4/25.5 ms, "
            "recording start to GPU end p50/p90 4.4/10.5 ms; replay recording 2.4 ms a frame (its CPU 1.3), 2600 draws; "
            "GPU clock floor KGSL 100 % (0); ADPF present period against 33.3 ms; window 30 fps, panel 120.63 Hz; "
            f"thermal {thermal}, headroom {headroom:.2f}; CPU MHz 1996/1996 1958/1958; GPU MHz {cap}/{cap}")
    return line + (f"; {battery}" if battery else "")


def bat(level=78, status="discharging", plugged="unplugged", now=-900000, old=""):
    return f"battery {level} % {status}, {plugged}, current_now {now}, 3870 mV, 31.4 C{old}"


def report(lines):
    return heatlog.analyze(heatlog.parse("\n".join(lines + [""])))


class BatteryFieldTest(unittest.TestCase):
    def test_parsed(self):
        b = heatlog.parse(pace(10, 0, 0.5, 1200, bat()) + "\n")["pace"][0]["battery"]
        self.assertEqual(b, {"level": 78, "status": "discharging", "plugged": "unplugged", "current_now": -900000,
                             "voltage_mv": 3870, "temp_c": 31.4, "age_s": 0})

    def test_unknowns_and_age(self):
        line = pace(10, 0, 0.5, 1200, "battery 100 % not charging, USB, current_now unknown, unknown mV, unknown C (12 s old)")
        b = heatlog.parse(line + "\n")["pace"][0]
        self.assertEqual(b["battery"]["current_now"], None)
        self.assertEqual(b["battery"]["status"], "not charging")
        self.assertEqual(b["battery"]["age_s"], 12)
        self.assertEqual(b["gpu_mhz"], [1200, 1200])   # the GPU pair is still read with a field after it

    def test_old_logs_have_none(self):
        rep = report([pace(10, 0, 0.5, 1200), pace(20, 0, 0.5, 900)])
        self.assertIsNone(heatlog.parse(pace(10, 0, 0.5, 1200) + "\n")["pace"][0]["battery"])
        self.assertNotIn("cap_causes", rep)
        self.assertFalse(any("patch 0016" in t for _, t in rep["findings"]))


class CapCausesTest(unittest.TestCase):
    def causes(self, rows):
        return heatlog.cap_causes(heatlog.parse("\n".join(rows) + "\n")["pace"])

    def test_heat(self):
        c = self.causes([pace(1, 0, 0.60, 1200, bat(now=-900000)), pace(2, 0, 0.66, 1100, bat(now=-900000)),
                         pace(3, 0, 0.66, 1100, bat(now=-1800000)), pace(4, 0, 0.66, 1100, bat(now=-800000))])
        self.assertEqual([d["kind"] for d in c["drops"]], ["heat"])

    def test_current(self):
        # the headroom holds while the current is the session's highest: a current-like cut
        c = self.causes([pace(1, 0, 0.60, 1200, bat(now=-900000)), pace(2, 0, 0.60, 1200, bat(now=-800000)),
                         pace(3, 0, 0.60, 1100, bat(now=-2600000)), pace(4, 0, 0.59, 1100, bat(now=-700000))])
        self.assertEqual([d["kind"] for d in c["drops"]], ["current"])
        self.assertEqual(c["unit_guess"], "µA")

    def test_both_charger_unclear(self):
        c = self.causes([pace(1, 0, 0.60, 1200, bat(now=-900000)), pace(2, 1, 0.70, 1100, bat(now=-2600000)),
                         pace(3, 1, 0.70, 1000, bat(now=-900000, status="charging", plugged="USB")),
                         pace(4, 1, 0.70, 1000, bat(now=-800000, status="charging", plugged="USB")),
                         pace(5, 1, 0.70, 900, bat(now=-850000, status="charging", plugged="USB"))])
        self.assertEqual([d["kind"] for d in c["drops"]], ["both", "charger", "unclear"])

    def test_low_battery_counts_as_current(self):
        c = self.causes([pace(1, 0, 0.60, 1200, bat(level=16, now=-900)), pace(2, 0, 0.60, 1100, bat(level=14, now=-900))])
        self.assertEqual([d["kind"] for d in c["drops"]], ["current"])
        self.assertIsNone(c["current_q75"])   # too few readings for a quarter
        self.assertEqual(c["unit_guess"], "mA")

    def test_stale_reading_left_out(self):
        c = self.causes([pace(1, 0, 0.60, 1200, bat()), pace(2, 0, 0.60, 900, bat(old=" (30 s old)")),
                         pace(3, 0, 0.60, 900, bat())])
        self.assertEqual(c["rows"], 2)
        self.assertEqual(c["drops"][0]["from_mhz"], 1200)

    def test_report_line_and_note(self):
        rep = report([pace(1, 0, 0.60, 1200, bat(now=-900000)), pace(2, 0, 0.66, 1100, bat(now=-900000)),
                      pace(3, 0, 0.66, 1100, bat(now=-1800000)), pace(4, 0, 0.66, 1100, bat(level=77, now=-800000))])
        notes = [t for k, t in rep["findings"] if "patch 0016" in t]
        self.assertEqual(len(notes), 1)
        self.assertIn("1 cut: 1 with the heat", notes[0])
        self.assertIn("most likely µA [inferred]", notes[0])
        self.assertIn("Battery: 78 % to 77 %; discharging, unplugged", heatlog.format_report(rep))

    def test_no_cut(self):
        rep = report([pace(1, 0, 0.6, 1200, bat()), pace(2, 0, 0.6, 1200, bat())])
        self.assertTrue(any("never fell" in t for _, t in rep["findings"]))


if __name__ == "__main__":
    unittest.main()
