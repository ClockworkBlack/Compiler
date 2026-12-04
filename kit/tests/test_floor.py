"""The late-frame floor test (f7kit.stats.floor_test; research/fps/07-proving-a-30-fps-floor.md, section 1)."""
import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from f7kit import stats  # noqa: E402


def run(minutes, late_every=0, late_ms=50.0, spike_every=0, spike_ms=120.0, on_ms=33.333):
    """A capped 30 fps run: every late_every-th frame takes late_ms, every spike_every-th spike_ms."""
    times, ivs, t, i = [], [], 0.0, 0
    while t < minutes * 60:
        i += 1
        x = on_ms
        if late_every and i % late_every == 0:
            x = late_ms
        if spike_every and i % spike_every == 0:
            x = spike_ms
        t += x / 1000.0
        times.append(t)
        ivs.append(x)
    return times, ivs


class FloorTest(unittest.TestCase):
    def test_late_line_is_37_5_ms_at_30_on_120_hz(self):
        self.assertAlmostEqual(stats.late_line_ms(30, 120), 37.5, places=2)

    def test_steady_30_is_strict(self):
        r = stats.floor_test(*run(31), 30)
        self.assertEqual(r["result"], "strict", r["reasons"])
        self.assertEqual(r["late_pct"], 0)
        self.assertEqual(r["judged_minutes"], 31)

    def test_two_percent_late_is_practical(self):
        r = stats.floor_test(*run(31, late_every=50), 30)
        self.assertEqual(r["result"], "practical", r["reasons"])
        self.assertAlmostEqual(r["late_pct"], 2.0, delta=0.1)

    def test_the_old_verdicts_trap_fails(self):
        # report 07, section 3, row 1: 49% of frames at 50 ms still has a median of 30 fps
        r = stats.floor_test(*run(31, late_every=2), 30)
        self.assertEqual(r["result"], "fail")
        self.assertTrue(any("late frames overall" in x for x in r["reasons"]))

    def test_too_short_is_void(self):
        r = stats.floor_test(*run(10), 30)
        self.assertEqual(r["result"], "void")
        self.assertTrue(any("judged minutes" in x for x in r["reasons"]))

    def test_overruns_and_charging_void(self):
        t, i = run(25)
        self.assertEqual(stats.floor_test(t, i, 30, overruns=2)["result"], "void")
        self.assertEqual(stats.floor_test(t, i, 30, charging=True)["result"], "void")

    def test_no_target_is_void(self):
        self.assertEqual(stats.floor_test(*run(25), None)["result"], "void")

    def test_first_minute_left_out(self):
        t, i = run(25)
        # a slow first minute, and a 3 s stall in it, do not count
        for k in range(len(t)):
            if t[k] < 60:
                i[k] = 50.0
        i[100] = 3000.0
        self.assertLess(t[100], 60)
        r = stats.floor_test(t, i, 30)
        self.assertEqual(r["result"], "strict", r["reasons"])
        self.assertEqual(r["gaps_over_1s"], 0)
        self.assertIsNone(r["longest_gap_ms"])
        self.assertFalse(any("over 1 s" in x for x in r["reasons"]))

    def test_a_freeze_after_the_first_minute_fails(self):
        t, i = run(25)
        k = len(i) // 2
        i[k] = 3000.0
        minute = int(t[k] // 60) + 1
        r = stats.floor_test(t, i, 30)
        # every frame but one is on time, and the freeze alone fails the floor: strict and practical both need none
        self.assertEqual(r["result"], "fail", r["reasons"])
        self.assertEqual(r["gaps_over_1s"], 1)
        self.assertEqual(r["longest_gap_ms"], 3000.0)
        self.assertEqual(r["late_pct"], 0)
        self.assertTrue(r["reasons"][0].startswith(
            f"1 interval over 1 s after the first minute (longest 3.0 s, in minute {minute}): a freeze fails the floor"),
            r["reasons"])
        self.assertIn("a load or a pause looks the same", r["reasons"][0])

    def test_several_freezes_name_the_longest(self):
        t, i = run(25)
        i[len(i) // 4] = 1500.0
        i[len(i) // 2] = 4000.0
        r = stats.floor_test(t, i, 30)
        self.assertEqual(r["result"], "fail")
        self.assertEqual(r["gaps_over_1s"], 2)
        self.assertEqual(r["longest_gap_ms"], 4000.0)
        self.assertTrue(r["reasons"][0].startswith("2 intervals over 1 s after the first minute (longest 4.0 s, in minute "))

    def test_exactly_one_second_is_a_late_frame_not_a_freeze(self):
        t, i = run(25)
        i[len(i) // 2] = 1000.0
        r = stats.floor_test(t, i, 30)
        self.assertEqual(r["gaps_over_1s"], 0)
        self.assertEqual(r["result"], "practical", r["reasons"])
        self.assertTrue(any("over 100 ms" in x for x in r["reasons"]))

    def test_a_freeze_does_not_hide_behind_other_failures(self):
        t, i = run(31, late_every=2)
        i[len(i) // 2] = 2000.0
        r = stats.floor_test(t, i, 30)
        self.assertEqual(r["result"], "fail")
        self.assertTrue(r["reasons"][0].startswith("1 interval over 1 s"))
        self.assertTrue(any("late frames overall" in x for x in r["reasons"]))

    def test_a_freeze_in_a_void_run_stays_void_and_is_named(self):
        t, i = run(10)
        i[len(i) // 2] = 2500.0
        r = stats.floor_test(t, i, 30)
        self.assertEqual(r["result"], "void")
        self.assertTrue(any("judged minutes" in x for x in r["reasons"]))
        self.assertTrue(any("1 interval over 1 s" in x for x in r["reasons"]), r["reasons"])
        t, i = run(25)
        i[len(i) // 2] = 2500.0
        r = stats.floor_test(t, i, 30, charging=True)
        self.assertEqual(r["result"], "void")
        self.assertTrue(any("1 interval over 1 s" in x for x in r["reasons"]), r["reasons"])

    def test_only_a_freeze_after_the_first_minute_is_still_named(self):
        # one interval after minute 1 and nothing else to judge: void for want of frames, with the freeze named
        r = stats.floor_test([30.0, 75.0], [33.0, 2000.0], 30)
        self.assertEqual(r["result"], "void")
        self.assertIn("no frames after the first minute", r["reasons"])
        self.assertTrue(any("1 interval over 1 s" in x for x in r["reasons"]), r["reasons"])

    def test_a_long_frame_breaks_strict_only(self):
        r = stats.floor_test(*run(25, spike_every=5000), 30)
        self.assertEqual(r["result"], "practical", r["reasons"])
        self.assertTrue(any("over 100 ms" in x for x in r["reasons"]))

    def test_a_bad_minute_fails_practical(self):
        t, i = run(25)
        for k in range(len(t)):
            if 600 <= t[k] < 660 and k % 5 == 0:
                i[k] = 50.0  # 20% late in minute 11
        r = stats.floor_test(t, i, 30)
        self.assertEqual(r["result"], "fail")
        self.assertGreater(r["worst_minute_late_pct"], 10)


if __name__ == "__main__":
    unittest.main()
