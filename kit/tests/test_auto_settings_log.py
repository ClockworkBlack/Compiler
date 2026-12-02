"""The heat tool notes Banana Native F7's automatic settings (patch 0015) in a shared log."""
import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from f7kit import heatlog  # noqa: E402

PACE = ("[dm] [vk] pace up to frame 140 (5.0 s): interval 2 100 %; 29.9 fps; GPU busy p50/p90 20.4/25.5 ms, recording "
        "start to GPU end p50/p90 4.4/10.5 ms; replay recording 2.4 ms a frame (its CPU 1.3), 2600 draws; GPU clock floor "
        "KGSL 100 % (0); ADPF present period against 33.3 ms; window 30 fps, panel 120.63 Hz; thermal 0, headroom 0.50; "
        "CPU MHz 1996/1996 1958/1958; GPU MHz 900/1200")


def notes(lines):
    rep = heatlog.analyze(heatlog.parse("\n".join(lines + [""])))
    return [t for k, t in rep["findings"] if "Automatic settings" in t]


class AutoSettingsLogTest(unittest.TestCase):
    def test_off_says_nothing(self):
        self.assertEqual(notes([PACE]), [])

    def test_on_and_changes_are_counted(self):
        n = notes(["[dm] [vk] automatic settings: on (DM_VK_ADAPT=1): ...", PACE,
                   "[dm] [vk] automatic settings: an open area (2600 draws a frame): frame step held at 20 fps; Draw distance 150",
                   "[dm] [vk] automatic settings: calm for 30 s: frame step as the frame rate cap; Draw distance Auto"])
        self.assertEqual(len(n), 1)
        self.assertIn("2 times", n[0])
        self.assertIn("run A", n[0])

    def test_on_without_changes(self):
        n = notes(["[dm] [vk] automatic settings: on (DM_VK_ADAPT=1): ...", PACE])
        self.assertIn("changed nothing", n[0])

    def test_pace_lines_still_read(self):
        rep = heatlog.analyze(heatlog.parse("\n".join(["[dm] [vk] automatic settings: on (DM_VK_ADAPT=1): ...", PACE, ""])))
        self.assertEqual(rep["windows"], 1)


if __name__ == "__main__":
    unittest.main()
