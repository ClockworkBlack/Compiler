"""The heat tools: the runner-log reader (heatlog) and the phone start check (heat). No phone needed.

Every log here is synthetic: the fixtures and the lines built below copy the runner's line formats, not a
real session."""

import io
import json
import os
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout

from helpers import FIXTURES, FakeAdb

from f7kit import cli, heat, heatlog, thermal
from f7kit.adb import AdbError


def _log(name):
    with open(os.path.join(FIXTURES, name), encoding="utf-8") as fh:
        return fh.read()


# ── a synthetic runner log, line by line ─────────────────────────────────────

HEAD = ("[nxlaunch] build Banana Native test · HEAD@0000000 · signer 0000000000000000\n"
        "[nxlaunch] env DM_FPS_LIMIT=30\n"
        "[nxlaunch] [readiness] 0400486024DEC000: WARN; Adreno (TM) 830, Vulkan 1.3.284; driver Qualcomm, driver ID 8\n"
        "[nxlaunch] device samsung SM-F966U1, Android 16 (SDK 36), arm64-v8a; game /sdcard/game.nup; pack /sdcard/pack\n"
        "[nxlaunch] [nxlaunch] settings: Resolution performance (yours), Frame rate cap 30 (yours)\n")
FLOOR_OFF = ("[dm] [vk] GPU clock floor through KGSL: the queue's kernel context 31 (1 descriptor on /dev/kgsl-3d0; "
             "host DCVS: highest clock only, so off unless Keep GPU clock up (DM_VK_ADPF_SPAN_ANY) or DM_VK_GPU_FLOOR "
             "is set), DM_VK_GPU_FLOOR (DM_VK_GPU_FLOOR_KGSL)\n"
             "[dm] [vk] swapchain 1968x2184, 4 images, format 37, FIFO, transform 0x2 (surface 0x2: pre-rotated), "
             "refresh 120.00 Hz, display timing\n"
             "[dm] [vk] GPU clock floor (KGSL): 0 % (default governor): 0\n")
FIRST_FRAME = "[dm] [longframe] frame 1 (9.00 s) whole frame 300.0 ms, submit+present 0.0 ms, GPU 0.3 ms (busy; span 0.3 ms)\n"
CEILING = "1996/1996 1958/1958"          # caps logged at thermal status 0 (2 Dec 2026), as a pace line prints them
FULL = "3532/3532 4473/4473"             # no cap at all


def overlay(colour="red", status=0, headroom="0.60", caps=" 1996/3532 1958/4473"):
    return f"[nxlaunch] [overlay] throttle {colour}: thermal status {status}, headroom {headroom}, CPU caps (MHz){caps}\n"


def pace(frame, fps=30.0, draws=600, thermal=0, headroom="0.60", cpu=CEILING, gpu="660/1200", cap=30, seconds=5.0,
         window=None):
    """One pace line. 'cap' is the frame rate cap: it sets the present interval and, unless 'window' says
    otherwise, the "window N fps" field."""
    return (f"[dm] [vk] pace up to frame {frame} ({seconds:.1f} s): interval {round(60 / cap)} 100 %; {fps:.1f} fps; "
            f"GPU busy p50/p90 14.0/16.8 ms, recording start to GPU end p50/p90 16.0/20.8 ms; replay recording 9.0 ms "
            f"a frame (its CPU 5.4), {draws} draws; GPU clock floor KGSL 0 % (0); ADPF present period against 33.3 ms; "
            f"window {cap if window is None else window} fps, panel 30.17 Hz; thermal {thermal}, headroom {headroom}; "
            f"CPU MHz {cpu}; GPU MHz {gpu}\n")


def steady(n, first=0, **kw):
    return "".join(pace(150 * (first + i + 1), **kw) for i in range(n))


def runner(body, start=None):
    """A whole log: the launch lines, the overlay's start line (pass "" for none), then the pace lines."""
    return HEAD + (overlay() if start is None else start) + FLOOR_OFF + FIRST_FRAME + body


def judge(text):
    rep = heatlog.analyze(heatlog.parse(text))
    return rep, heatlog.format_report(rep)


def kinds(rep, needle):
    """The kinds of the findings whose text holds 'needle'."""
    return [k for k, t in rep["findings"] if needle in t]


THERMAL = """IsStatusOverride: {override}
Thermal Status: {status}
Current temperatures from HAL:
\tTemperature{{mValue={battery}, mType=2, mName=battery, mStatus=0}}
\tTemperature{{mValue={skin}, mType=3, mName=skin, mStatus=0}}
{more_temps}Temperature static thresholds from HAL:
\tTemperatureThreshold{{mType=3, mName=skin, mHotThrottlingThresholds=[{skin_thresholds}], mColdThrottlingThresholds=[NaN, NaN, NaN, NaN, NaN, NaN, NaN]}}
{more_thresholds}"""


def phone(status=0, skin=30.0, battery=29.0, level=70, charge_status=3, ac="false", usb="false", wireless="false",
          caps=((3532800, 3532800), (4473600, 4473600)), gpu=(160000000, 1200000000), gpu_steps="",
          headroom="cmd: Can't find service: thermalservice", mem_kb=9000000, swap_total_kb=20971520,
          swap_free_kb=20000000, override="false", skin_thresholds="NaN, 39.0, 41.0, 43.0, 45.0, 47.0, 55.0",
          more_temps="", more_thresholds="", battery_section=True, gpu_levels=None, model=None):
    cpu = "".join(f"/sys/devices/system/cpu/cpufreq/policy{i * 6} {cap} {top}\n" for i, (cap, top) in enumerate(caps))
    bat = (f"  AC powered: {ac}\n  USB powered: {usb}\n  Wireless powered: {wireless}\n"
           f"  status: {charge_status}\n  level: {level}\n  temperature: {int(battery * 10)}\n") if battery_section else ""
    return ("@@THERMAL\n" + THERMAL.format(status=status, skin=skin, battery=battery, override=override,
                                           skin_thresholds=skin_thresholds, more_temps=more_temps,
                                           more_thresholds=more_thresholds)
            + f"@@HEADROOM\n{headroom}\n"
            + "@@BATTERY\n" + bat
            + "@@CPU\n" + cpu
            + "@@GPU\n" + "".join(f"{x}\n" for x in gpu)
            + f"@@GPUSTEPS\n{gpu_steps}\n"
            + ("" if gpu_levels is None else "@@GPULEVEL\n" + "".join(f"{x}\n" for x in gpu_levels))
            + ("" if model is None else f"@@MODEL\n{model}\n")
            + f"@@MEM\nMemAvailable:   {mem_kb} kB\nSwapTotal:      {swap_total_kb} kB\nSwapFree:       {swap_free_kb} kB\n"
            + "@@END\n")


SECOND_SKIN = "\tTemperature{mValue=36.5, mType=3, mName=back, mStatus=0}\n"
SECOND_SKIN_THRESHOLD = ("\tTemperatureThreshold{mType=3, mName=back, mHotThrottlingThresholds=[NaN, NaN, NaN, 60.0, NaN, "
                         "NaN, NaN], mColdThrottlingThresholds=[NaN, NaN, NaN, NaN, NaN, NaN, NaN]}\n")


class Polls(FakeAdb):
    """Answers each poll with the next output; the last one repeats."""

    def __init__(self, outs):
        super().__init__([])
        self.outs = outs

    def shell(self, cmd, timeout=None, check=False, label="adb.shell"):
        self.calls.append(cmd)
        return self.outs[min(len(self.calls) - 1, len(self.outs) - 1)]


def wait(outs, max_min=10.0):
    adb, slept, now = Polls(outs), [], [0.0]

    def sleep(sec):
        slept.append(sec)
        now[0] += sec

    return heat.wait(adb, max_min=max_min, every_s=30, sleep=sleep, clock=lambda: now[0]), adb, slept


# The pace cost line that follows a pace line: the village view of run E, 4 Dec 2026, status 0 (log line 13111)
COST = ("[dm] [vk] pace cost up to frame {frame}, a frame: recording 84.1 ms = draws 15.5 + texture prepare 0.7 + submission "
        "start 10.6 (waiting for a command buffer slot's GPU work 0.1, segment joins 0.1 (queue idle 0.0), the rest 10.4) + "
        "commit 43.1 (encoder drain 41.1, uploads 0.1, queue submit 0.2) + other records 14.2; all queue submits 14.0 a "
        "frame: their lock 0.0 ms, the driver 0.5 ms; the lock held by the present 0.4 ms (its submit 0.1, vkQueuePresentKHR "
        "0.3) and the GPU clock floor 0.0; replay thread on a core 43.5 ms, waited for a core 0.2 ms, 8 blocked / 2 "
        "preempted switches; encoder on a core 61.1 ms, waited for a core 0.2 ms, 8 blocked / 6 preempted switches; "
        "encoder calls ms (count): push descriptors 5.12 (3024), draws 2.89 (3077), pipelines 0.04 (772), passes 34.09 "
        "(1827), barriers 0.16 (1241), part submits 14.06 (46); draw path 5.03 us a draw\n")
# A log's first cost line has no thread times yet
COST_FIRST = ("[dm] [vk] pace cost up to frame {frame}, a frame: recording 0.7 ms = draws 0.0 + texture prepare 0.9 + "
              "submission start 0.3 (waiting for a command buffer slot's GPU work 0.0, segment joins 0.0 (queue idle 0.0), "
              "the rest 0.3) + commit 0.5 (encoder drain 0.3, uploads 0.0, queue submit 0.1) + other records -1.0; replay "
              "thread from the next line; encoder from the next line; encoder calls ms (count): passes 0.09 (3)\n")


class RunnerLogTest(unittest.TestCase):
    def test_pace_cost_is_read_into_its_window(self):
        # the host's frame is the replay's recording: its own CPU plus its waits (encoder drain, GPU slot), and the
        # encoder thread runs beside it; "host CPU" alone (its CPU) left out 41 ms of wait and the encoder's 61 ms
        body = (pace(150) + COST_FIRST.format(frame=150) + pace(300) + COST.format(frame=300)
                + pace(450) + COST.format(frame=449))                       # a cost line for another frame: ignored
        p = heatlog.parse(runner(body))
        first, second, third = p["pace"]
        self.assertEqual((first["drain_ms"], first["slot_wait_ms"], first["passes_ms"], first["passes"]), (0.3, 0.0, 0.09, 3))
        self.assertEqual((first["replay_core_ms"], first["encoder_core_ms"]), (None, None))
        self.assertEqual((second["recording_ms"], second["recording_cpu_ms"]), (9.0, 5.4))     # from the pace line
        self.assertEqual((second["drain_ms"], second["slot_wait_ms"], second["replay_core_ms"], second["encoder_core_ms"],
                          second["passes_ms"], second["passes"]), (41.1, 0.1, 43.5, 61.1, 34.09, 1827))
        self.assertEqual((third["drain_ms"], third["encoder_core_ms"], third["passes"]), (None, None, None))
        # a cost line cut off at the end of the log is not read (it may hold half a number)
        p = heatlog.parse(runner(pace(150) + COST.format(frame=150).rstrip("\n")[:-500]))
        self.assertEqual(p["pace"][0]["drain_ms"], None)
        self.assertTrue(p["facts"].get("cut_line"))

    def test_hot_session_is_read(self):
        p = heatlog.parse(_log("runner-hot.log"))
        self.assertEqual(len(p["pace"]), 28)
        first = p["pace"][0]
        self.assertEqual((first["frame"], first["thermal"], first["headroom"]), (140, 4, 1.13))
        self.assertEqual(first["cpu_mhz"], [[960, 960], [1017, 1017]])      # clock now, cap
        self.assertEqual(first["gpu_mhz"], [160, 160])
        self.assertEqual(first["floor"], "KGSL 100 % (0)")
        self.assertEqual(first["cap_fps"], 30)
        self.assertAlmostEqual(first["at_s"], 15.0)                         # first frame at 10 s + a 5 s window
        self.assertEqual(p["overlay"][0]["cpu_caps"], [[960, 3532], [1017, 4473]])   # cap, top clock
        f = p["facts"]
        self.assertTrue(f["floor_host_dcvs"])
        self.assertFalse(f["floor_default_off"])
        self.assertEqual((f["prewarm_threads"], f["pipelines_made"]), (4, 1674))
        self.assertEqual((f["swap_first_mib"], f["swap_last_mib"], f["own_swap_max_mib"]), (625, 8443, 4421))
        self.assertEqual(f["swapchains"], ["1080x2520", "1968x2184"])
        self.assertEqual(f["ended"], "stopped by the user")
        self.assertNotIn("/sdcard", str(f.get("env")))

    def test_hot_session_verdict(self):
        rep, text = judge(_log("runner-hot.log"))
        self.assertEqual(rep["verdict"], "hot")
        self.assertEqual((rep["start"]["thermal"], rep["start"]["headroom"], rep["start"]["from"]), (4, 1.16, "overlay"))
        self.assertEqual(rep["throttled_share"], 1.0)
        self.assertLess(rep["headroom_per_min"], 0)
        self.assertEqual(rep["gpu_cap_mhz"], {"min": 160, "max": 222})
        self.assertEqual((rep["fps"]["menu_windows"], rep["fps"]["light_windows"], rep["fps"]["heavy_windows"]), (3, 0, 25))
        self.assertEqual(rep["fps"]["heavy_median"], 4.0)
        self.assertEqual(rep["fps_by_status"], {4: {"median": 4.0, "windows": 25}})
        for needle in ("already hot when the game started", "headroom 1.16",
                       "CPU clocks capped at the start: 960 of 3532 MHz (27 %), 1017 of 4473 MHz (23 %)",
                       "Thermal status 2 or worse in 28 of 28 windows, 3 or worse in 28 (worst: 4, critical); first at 15 s",
                       "CPU clocks capped below 85 % of their top clocks in 28 of 28 windows: lowest pair 960 / 1017 MHz",
                       "GPU clock capped below 1020 MHz (85 % of 1200 MHz, this GPU's top clock) in 28 of 28 windows: 160 to 222 MHz",
                       "about 5.4 to 7.5 times a cool phone's (a straight scaling that may overstate it)",
                       "by a straight-line fit) and the phone was still at status 4 at the end: the session did not warm the "
                       "phone, and playing on did not bring it out of throttling",
                       "[SLOW] Frame rate in open scenes (2000 draws a frame or more): median 4.0 fps over 25 windows, "
                       "below the pass mark of 19.5 fps (target 20 fps; the cap was 30 fps). The phone was throttled",
                       "Frame rate: below its pass mark (see [SLOW]; not counted as heat)",
                       "DM_VK_GPU_FLOOR=0", "5 slow compiles logged for 35.3 s", "1674 pipelines made on all paths",
                       "compressed swap", "short under 2048", "cover screen (folded)", "main screen (unfolded)",
                       "open scenes 4.0 fps", "Next: let the phone cool"):
            self.assertIn(needle, text)
        for gone in ("cooling while the game ran", "Background pipeline compiles", "slow ones logged", "None"):
            self.assertNotIn(gone, text)
        # one finding for the start: its CPU caps are in the hot-start text, not in a line of their own
        self.assertEqual(kinds(rep, "capped at the start"), ["fail"])

    def test_cool_session_verdict(self):
        # Thermal status 0 throughout, headroom near 0.60, the CPU capped at 1996 / 1958 MHz, the GPU free to reach
        # 1200 MHz, 30 fps in light scenes and 20 fps at a 20 cap in open ones.
        p = heatlog.parse(_log("runner-cool.log"))
        rep = heatlog.analyze(p)
        text = heatlog.format_report(rep, "runner-cool.log")
        self.assertEqual(rep["verdict"], "cool")
        self.assertEqual((rep["start"]["thermal"], rep["start"]["headroom"]), (0, 0.6))
        self.assertEqual(rep["thermal_max"], 0)
        self.assertEqual((rep["fps"]["light_median"], rep["fps"]["light_target"], rep["fps"]["light_pass_mark"]), (30.0, 30, 29.0))
        self.assertEqual((rep["fps"]["heavy_median"], rep["fps"]["heavy_target"], rep["fps"]["heavy_pass_mark"],
                          rep["fps"]["heavy_cap"]), (20.0, 20, 19.5, 20))
        self.assertFalse(rep["fps"]["slow"])
        self.assertNotIn("headroom_per_min", rep)                           # it moved by 0.02: no rate to report
        self.assertTrue(p["facts"]["floor_default_off"])
        self.assertEqual({k for k, _ in rep["findings"]}, {"ok", "note"})
        self.assertIn("Heat verdict for runner-cool.log: COOL", text)
        self.assertIn("Cool start: thermal status 0, headroom 0.60.", text)
        # the caps are reported beside the load, not judged: the thermal status and headroom judge heat
        self.assertEqual(kinds(rep, "CPU clocks capped below 85 % of their top clocks in 36 of 36 windows"), ["note"])
        self.assertIn("By load: light scenes 16 of 16, open scenes 16 of 16.", text)
        self.assertIn("Reported, not judged: Samsung caps the app by its load as well as by heat", text)
        self.assertIn("GPU clock cap stayed at 1020 MHz (85 % of 1200 MHz) or more in all 36 windows", text)
        for gone in ("[SLOW]", "[WARN]", "[HOT]", "Next: let the phone cool", "DM_VK_GPU_FLOOR=0"):
            self.assertNotIn(gone, text)

    def test_frame_step_holds_are_counted_and_a_raise_of_its_own_is_flagged(self):
        # FPS 07, section 3, gap 9 (chain D7.35): the runner's `frame step: hold` lines
        cool = _log("runner-cool-samsung-ceiling.log")
        by_cap = "[dm] [nvn] frame step: hold 2 → 3 vsyncs at present 400 (the cap changed; cost 5.73 vsyncs, GPU 3.99)\n"
        rep, _ = judge(cool + by_cap)
        self.assertEqual(kinds(rep, "none raised it by itself"), ["note"])
        own = "[dm] [nvn] frame step: hold 2 → 3 vsyncs at present 900 (late frames; cost 2.00 vsyncs, GPU 1.00)\n"
        rep, _ = judge(cool + by_cap + own)
        self.assertEqual(kinds(rep, "1 raised the hold by itself"), ["note"])
        self.assertEqual(rep["verdict"], "cool")             # pacing, not heat

    def test_caps_at_the_start_are_reported_not_judged(self):
        # Thermal status 0 with the CPU capped at 1996 / 1958 MHz: once taken as Samsung's fixed ceiling for the app
        # (not heat), and a lower pair as heat. Run E (4 Dec 2026) showed the caps follow the load as well as heat,
        # so with a thermal status any pair at the start is a note, and the status and headroom judge the start.
        cool = _log("runner-cool-samsung-ceiling.log")
        rep, text = judge(cool)
        self.assertEqual(rep["verdict"], "cool")
        self.assertEqual(kinds(rep, "CPU clocks capped at the start: 1996 of 3532 MHz"), ["note"])
        self.assertNotIn("ceiling", text)
        self.assertIn("too short to tell whether the phone was warming", text)   # 60 s of pace lines
        for caps in (" 1785/3532 1689/4473", " 960/3532 1017/4473"):            # lower pairs: not heat either
            rep, text = judge(runner(steady(24), overlay(caps=caps)))
            self.assertEqual(kinds(rep, "CPU clocks capped at the start"), ["note"])
            self.assertEqual(rep["verdict"], "cool")
        # A warm start: the warm-start warning, and the caps a note. WARM, not HOT.
        rep, text = judge(runner(steady(24, headroom="0.75"), overlay(headroom="0.75")))
        self.assertEqual(rep["verdict"], "warm")
        self.assertEqual(kinds(rep, "The phone was warm at the start: thermal status 0 (none), headroom 0.75"), ["warn"])
        self.assertEqual(kinds(rep, "CPU clocks capped at the start"), ["note"])
        # A hot start: the hot-start finding is enough, and it carries the caps.
        rep, text = judge(cool.replace("thermal status 0, headroom 0.62", "thermal status 2, headroom 0.92"))
        self.assertEqual(rep["verdict"], "hot")
        self.assertEqual(kinds(rep, "1996 of 3532 MHz"), ["fail"])
        # any other number of clusters: reported the same way
        rep, _ = judge(runner(steady(24, cpu="2400/2400 2400/2400 2400/2400"), overlay(caps=" 2400/3000 2400/3000 2400/3000")))
        self.assertEqual(kinds(rep, "CPU clocks capped at the start: 2400 of 3000 MHz (80 %)"), ["note"])
        self.assertEqual(kinds(rep, "capped below 85 % of their top clocks in 24 of 24 windows"), ["note"])
        # nothing capped: no line about the start's caps at all
        rep, _ = judge(runner(steady(24, cpu=FULL), overlay("green", caps=" 3532/3532 4473/4473")))
        self.assertEqual(kinds(rep, "at the start:"), [])

    def test_caps_are_split_by_load(self):
        # As in run E (4 Dec 2026): caps low in a light scene at thermal status 0, at their top in an open one at
        # status 2. The note says where the capped windows were; the verdict comes from the status alone.
        light = steady(12, cpu="1996/1996 1958/1958", gpu="660/832")
        open_ = steady(12, 12, draws=3080, thermal=2, headroom="0.89", cpu=FULL, gpu="1200/1200", cap=20, fps=12.0)
        rep, text = judge(runner(light + open_))
        self.assertIn("By load: light scenes 12 of 12, open scenes 0 of 12.", text)
        self.assertEqual(kinds(rep, "GPU clock capped below 1020 MHz"), ["note"])
        self.assertEqual(kinds(rep, "Thermal status 2 or worse in 12 of 24 windows"), ["warn"])
        self.assertEqual(rep["verdict"], "warm")

    def test_cut_later_is_reported(self):
        # A cool start, then status 1 with the GPU capped at 832 MHz in 10 of 36 windows: once WARM by the caps;
        # now the caps are a note, and the rising headroom says the session warmed the phone.
        rep, text = judge(_log("runner-cut-later.log"))
        self.assertEqual(rep["verdict"], "cool")
        self.assertEqual(kinds(rep, "Cool start"), ["ok"])
        self.assertEqual(kinds(rep, "GPU clock capped below 1020 MHz (85 % of 1200 MHz, this GPU's top clock) in 10 of 36 windows: 832 MHz"), ["note"])
        self.assertNotIn("By clock alone", text)                             # 832 MHz is not under 65 % of 1200
        self.assertEqual(kinds(rep, "Headroom rose by"), ["note"])            # 3 minutes: too short for a forecast
        self.assertIn("the session itself was warming the phone", text)
        self.assertIn("too short to say when it would reach 1.0", text)
        self.assertNotIn("Next: let the phone cool", text)

    def test_cut_in_most_windows_is_reported_not_hot(self):
        # A cool start at thermal status 0, then status 1 with both clocks cut in most windows: once HOT by the caps;
        # status 1 all through is not heat, and the caps are reported with the load they came with.
        rep, text = judge(_log("runner-cut-most.log"))
        self.assertEqual(rep["verdict"], "cool")
        self.assertEqual(rep["thermal_max"], 1)
        self.assertEqual(kinds(rep, "Cool start"), ["ok"])
        self.assertEqual(kinds(rep, "CPU clocks capped below 85 % of their top clocks in 36 of 36 windows"), ["note"])
        self.assertEqual(kinds(rep, "GPU clock capped below 1020 MHz (85 % of 1200 MHz, this GPU's top clock) in 30 of 36 windows: 525 MHz"), ["note"])
        self.assertIn("about 2.3 times a cool phone's", text)                 # 1200 / 525, one figure
        self.assertIn("By load: light scenes 30 of 36.", text)

    def test_cool_but_slow_is_cool(self):
        # Nothing throttled, 16 fps in open scenes: a frame-rate miss, not heat. Exit code 0.
        rep, text = judge(_log("runner-cool-slow.log"))
        self.assertEqual(rep["verdict"], "cool")
        self.assertEqual(kinds(rep, "Frame rate in open scenes"), ["slow"])
        self.assertIn("[SLOW] Frame rate in open scenes (2000 draws a frame or more): median 16.0 fps over 24 windows, "
                      "below the pass mark of 19.5 fps (target 20 fps; the cap was 30 fps). The phone was not throttled "
                      "in this log, so this is what the scene costs, not heat.", text)
        self.assertEqual(text.splitlines()[1], "  Frame rate: below its pass mark (see [SLOW]; not counted as heat)")
        self.assertNotIn("Next: let the phone cool", text)

    def test_pass_marks(self):
        self.assertEqual((heatlog.pass_mark(30), heatlog.pass_mark(20.0), heatlog.pass_mark(40)), (29.0, 19.5, 38.8))
        for fps, draws, slow in ((29.0, 600, False), (28.9, 600, True), (19.5, 2400, False), (19.4, 2400, True)):
            rep, text = judge(runner(steady(24, fps=fps, draws=draws)))
            self.assertEqual(rep["fps"]["slow"], slow, (fps, draws))
            self.assertEqual(rep["verdict"], "cool")
            self.assertEqual("[SLOW]" in text, slow)
        rep, text = judge(runner(steady(2, fps=10.0, draws=2400) + steady(22, 2, draws=40)))
        self.assertFalse(rep["fps"]["slow"])                                 # 2 windows of a kind are too few to judge

    def test_the_cap_lowers_the_target(self):
        # A 20 cap in a scene of 900 draws: 20 fps is the target met, not a miss of 30.
        rep, text = judge(runner(steady(24, fps=20.0, draws=900, cap=20)))
        self.assertEqual((rep["verdict"], rep["fps"]["slow"]), ("cool", False))
        self.assertEqual((rep["fps"]["light_target"], rep["fps"]["light_pass_mark"], rep["fps"]["light_cap"]), (20, 19.5, 20))
        # the same frame rate under a 30 cap misses
        rep, text = judge(runner(steady(24, fps=20.0, draws=900)))
        self.assertIn("median 20.0 fps over 24 windows, below the pass mark of 29 fps (target 30 fps; the cap was 30 fps)", text)
        # "window 0 fps": the runner did not know the cap, so it is read from the present interval (60 / 3)
        row = heatlog.parse(runner(pace(150, cap=20, window=0)))["pace"][0]
        self.assertEqual((row["window_fps"], row["cap_fps"]), (0.0, 20.0))
        # a cap of 15: no named pass mark, so 97 % of it, to one decimal
        rep, text = judge(runner(steady(24, fps=14.0, draws=2400, cap=15)))
        self.assertIn("below the pass mark of 14.5 fps (target 15 fps; the cap was 15 fps)", text)

    def test_thermal_status_in_the_windows(self):
        some = steady(19) + steady(5, 19, thermal=2)
        rep, text = judge(runner(some))
        self.assertEqual(kinds(rep, "Thermal status 2 or worse in 5 of 24 windows (worst: 2, moderate); first at 109 s (line 30)"), ["warn"])
        self.assertEqual(rep["verdict"], "warm")
        rep, _ = judge(runner(steady(11) + steady(13, 11, thermal=2)))        # more than half
        self.assertEqual(kinds(rep, "Thermal status 2 or worse in 13 of 24 windows"), ["fail"])
        rep, text = judge(runner(steady(23) + steady(1, 23, thermal=3)))      # one window at severe is enough
        self.assertEqual(kinds(rep, "Thermal status 2 or worse in 1 of 24 windows, 3 or worse in 1 (worst: 3, severe)"), ["fail"])
        self.assertEqual(rep["verdict"], "hot")
        # a slow scene in a log that was throttled in part is not called the scene's cost
        rep, text = judge(runner(steady(19, fps=15.0, draws=2400) + steady(5, 19, fps=15.0, draws=2400, thermal=2)))
        self.assertIn("throttled in part of this log", text)
        self.assertEqual(rep["verdict"], "warm")

    def test_headroom_level(self):
        rep, text = judge(runner(steady(20, thermal=1, headroom="0.98") + steady(4, 20, thermal=1, headroom="1.02"),
                                 overlay(headroom="0.66")))
        self.assertEqual(kinds(rep, "Headroom reached 1.02: 1.0 is where severe throttling starts. At or above it in "
                                    "4 of 24 windows; first at 114 s"), ["warn"])
        rep, text = judge(runner(steady(24, thermal=1, headroom="0.91"), overlay(headroom="0.66")))
        self.assertEqual(kinds(rep, "Headroom was 0.91 at the end: about 0.90 is where the moderate step"), ["warn"])
        self.assertIn("Galaxy S25 Ultra", text)
        rep, text = judge(runner(steady(24, thermal=1, headroom="0.89"), overlay(headroom="0.66")))
        self.assertEqual((kinds(rep, "Headroom was"), rep["verdict"]), ([], "cool"))

    def test_rate_needs_a_long_enough_log(self):
        # One step of 0.01 in 15 seconds is not a warming rate.
        rep, text = judge(runner(steady(2, headroom="0.52") + steady(1, 2, headroom="0.53"), overlay(headroom="0.52")))
        self.assertEqual(rep["verdict"], "cool")
        self.assertNotIn("headroom_per_min", rep)
        self.assertEqual(kinds(rep, "The log is too short to tell whether the phone was warming: 15 s"), ["note"])
        # Two minutes with a change of 0.02: long enough, but too small a change to call a rate.
        rep, text = judge(runner(steady(12, headroom="0.52") + steady(12, 12, headroom="0.54"), overlay(headroom="0.52")))
        self.assertNotIn("headroom_per_min", rep)
        self.assertNotIn("too short", text)
        # Two minutes rising from 0.52 to 0.64: a rate, but a note while the headroom is under 0.85.
        rising = "".join(pace(150 * (i + 1), headroom=f"{0.52 + 0.005 * i:.2f}") for i in range(24))
        rep, text = judge(runner(rising, overlay(headroom="0.52")))
        self.assertAlmostEqual(rep["headroom_per_min"], 0.06, delta=0.005)
        self.assertEqual((kinds(rep, "Headroom rose by"), rep["verdict"]), (["note"], "cool"))
        # The same rate ending at 0.87 is a warning, with the straight-line guess.
        high = "".join(pace(150 * (i + 1), thermal=1, headroom=f"{0.64 + 0.01 * i:.2f}") for i in range(24))
        rep, text = judge(runner(high, overlay(headroom="0.64")))
        self.assertEqual(rep["headroom"]["last"], 0.87)
        self.assertEqual(kinds(rep, "Headroom rose by"), ["warn"])
        self.assertAlmostEqual(rep["minutes_to_severe"], (1.0 - 0.87) / rep["headroom_per_min"], delta=0.06)
        self.assertIn("a straight-line guess", text)
        # Six minutes that reach 1.0 in under half an hour: a warning although the headroom is still low.
        long = "".join(pace(150 * (i + 1), headroom=f"{0.50 + 0.003 * i:.2f}") for i in range(72))
        rep, text = judge(runner(long, overlay(headroom="0.50")))
        self.assertEqual(kinds(rep, "Headroom rose by"), ["warn"])
        # Falling after a start that was not hot: the session did not warm the phone, and no more is said.
        falling = "".join(pace(150 * (i + 1), headroom=f"{0.64 - 0.005 * i:.2f}") for i in range(24))
        rep, text = judge(runner(falling, overlay(headroom="0.64")))
        self.assertEqual(kinds(rep, "the session did not warm the phone."), ["note"])
        self.assertNotIn("throttling", text)

    def test_a_cap_of_zero_is_not_a_reading(self):
        # "GPU MHz 160/0": the runner could not read the cap. The clock is kept, the cap is not judged.
        p = heatlog.parse(runner(steady(24, gpu="160/0")))
        self.assertEqual(p["pace"][0]["gpu_mhz"], [160, None])
        rep = heatlog.analyze(p)
        self.assertEqual(rep["verdict"], "cool")
        self.assertNotIn("gpu_cap_mhz", rep)
        self.assertEqual(kinds(rep, "The GPU clock cap was not readable"), ["note"])
        self.assertIn("| 160 / - |", heatlog.format_table(p))
        # the overlay prints 0 for a cap it cannot read, and a pace line does the same for a CPU cap
        p = heatlog.parse(runner(steady(24, cpu="1800/0 1958/1958"), overlay("green", caps=" 0/3532 0/4473")))
        self.assertEqual(p["overlay"][0]["cpu_caps"], [])
        self.assertEqual(p["pace"][0]["cpu_mhz"], [[1958, 1958]])
        rep = heatlog.analyze(p)
        self.assertEqual(rep["verdict"], "cool")
        self.assertEqual(kinds(rep, "CPU clocks"), [])

    def test_a_late_overlay_line_is_not_the_start(self):
        # The overlay's throttle item switched on in mid-session: 12 cool windows, then its first line.
        body = (steady(12) + overlay("red", 3, "1.02", " 960/3532 1017/4473")
                + steady(4, 12, thermal=3, headroom="1.02", cpu="960/960 1017/1017", gpu="389/389"))
        rep, text = judge(runner(body, start=""))
        self.assertEqual((rep["start"]["thermal"], rep["start"]["headroom"], rep["start"]["from"]), (0, 0.6, "pace"))
        self.assertEqual(kinds(rep, "Cool start"), ["ok"])
        self.assertEqual(kinds(rep, "changed colour after the start: red at line 22 (thermal status 3, headroom 1.02)"), ["note"])
        self.assertNotIn("already hot", text)
        self.assertEqual(rep["verdict"], "hot")                              # by the four severe windows, not by the start
        # an overlay line with no status (-1) is not a start either
        rep, _ = judge(runner(steady(24), overlay("unknown", -1, "NaN", " unreadable")))
        self.assertEqual((rep["start"]["thermal"], rep["start"]["from"], rep["verdict"]), (0, "pace", "cool"))

    def test_a_cut_off_last_line_is_ignored(self):
        whole = runner(steady(12))
        for cut_after in ("headroom 0.", "headroom 0.6", "CPU MHz 1996/19", "GPU MHz 660/12", "pace up to frame 18"):
            text = whole[:whole.rindex(cut_after) + len(cut_after)]
            p = heatlog.parse(text)
            self.assertEqual((len(p["pace"]), p["facts"]["cut_line"]), (11, p["lines"]), cut_after)
            rep = heatlog.analyze(p)
            self.assertEqual((rep["headroom"]["min"], rep["headroom"]["max"]), (0.6, 0.6))
            self.assertEqual(rep["cpu_cap_mhz"], {"min": 1958, "max": 1958})
            self.assertEqual(rep["gpu_cap_mhz"], {"min": 1200, "max": 1200})
            self.assertEqual(kinds(rep, "has no line end, so it may be cut off"), ["note"])
        self.assertEqual(len(heatlog.parse(whole)["pace"]), 12)
        self.assertEqual(len(heatlog.parse(whole.replace("\n", "\r\n"))["pace"]), 12)
        # a headroom that is not digits, a point and two digits is no reading
        self.assertIsNone(heatlog.parse(runner(pace(150, headroom="0.")))["pace"][0]["headroom"])

    def test_missing_readings_are_not_cool(self):
        # Thermal status -1 and headroom nan are the runner's "not available": no reading, so NO-DATA.
        no_reading = steady(12, thermal=-1, headroom="nan")
        for text in (runner(no_reading, overlay("unknown", -1, "NaN", " unreadable")), runner(no_reading, start="")):
            rep, out = judge(text)
            self.assertEqual(rep["verdict"], "no-data")
            self.assertIn("no thermal reading", out)
            self.assertNotIn("Cool start", out)
        # A status without a headroom is judged on the status alone, and never printed as None.
        rep, out = judge(runner(steady(12, headroom="nan"), overlay("green", 0, "NaN")))
        self.assertEqual(rep["verdict"], "cool")
        self.assertIn("Start: thermal status 0 (none), headroom not reported", out)
        self.assertIn("Cool start by thermal status (0); no headroom on this phone.", out)
        self.assertNotIn("None", out)
        rep, out = judge(runner(steady(12, thermal=3, headroom="-nan"), overlay("red", 3, "NaN")))
        self.assertEqual(rep["verdict"], "hot")
        self.assertIn("thermal status 3 (severe), headroom not reported", out)
        self.assertNotIn("None", out)

    def test_compile_warning_needs_measured_time(self):
        # 1,674 pipelines made, none of them slow: cache hits, not compiles. No warning.
        made = ("[dm] [vk] pipeline cache: 66666793 bytes written to /sdcard/temp/vk_pipelines-fp0.bin (1674 pipelines "
                "made this run), prewarm list 0 keys, 395 ms (on the saver thread)\n")
        rep, text = judge(runner(made + steady(24)))
        self.assertEqual((rep["verdict"], rep["compiles"]["made"], rep["compiles"]["logged"]), ("cool", 1674, 0))
        self.assertNotIn("compiles", text)
        took = ("[dm] [vk] graphics pipeline (vertex 0000000000000001 fragment 0000000000000002) took {} ms (prewarm) "
                "(pipeline cache miss; vertex 1 ms (cached), fragment 40 ms)\n")
        rep, text = judge(runner(made + took.format(29000) + steady(24)))      # 29 s: under the 30 s mark
        self.assertEqual(rep["verdict"], "cool")
        rep, text = judge(runner(made + took.format(15000) * 2 + steady(24)))
        self.assertEqual(rep["verdict"], "warm")
        self.assertIn("Pipeline compiles ran beside the game: 2 slow compiles logged for 30.0 s (2 prewarm); 1674 "
                      "pipelines made on all paths, most of them from the cache.", text)
        self.assertNotIn("so this is a minimum", text)
        # every form the runner writes: made while drawing, in the background, a compute pipeline named by its key;
        # the "long compile" summary of the same work is not counted
        forms = ("[dm] [vk] graphics pipeline (vertex 0000000000000001 fragment 0000000000000002) took 11000 ms "
                 "(pipeline cache miss; vertex 1 ms, fragment 76 ms)\n"
                 "[dm] [vk] graphics pipeline (vertex 0000000000000003 fragment 0000000000000004) took 12000 ms in the "
                 "background (asynchronous) (pipeline cache miss; vertex 0 ms (cached), fragment 40 ms)\n"
                 "[dm] [vk] compute pipeline 5a8de6310109ef24 took 9000 ms (prewarm)\n"
                 "[dm] [vk] compute pipeline f8965bffbdf51d78 took 1000 ms in the background (asynchronous)\n"
                 "[dm] [vk] long compile: compute pipeline of shader 5a8de6310109ef24 took 9.0 s: remembered (/sdcard/x)\n")
        rep, text = judge(runner(forms + steady(24)))
        self.assertEqual((rep["compiles"]["logged"], rep["compiles"]["logged_s"], rep["compiles"]["misses"]), (4, 33.0, 2))
        self.assertEqual(rep["compiles"]["by"], {"while drawing": 1, "asynchronous": 2, "prewarm": 1})
        self.assertEqual(rep["verdict"], "warm")
        self.assertIn("4 slow compiles logged for 33.0 s (2 asynchronous, 1 while drawing, 1 prewarm)", text)
        rep, text = judge(runner(made + took.format(200) * 200 + steady(24)))  # the runner's logging limit
        self.assertIn("200 slow compiles logged for 40.0 s (200 prewarm); the runner logs only the first 200 slow graphics "
                      "and 200 slow compute pipelines, so this is a minimum", text)
        self.assertNotIn("most of them from the cache", text)                 # unknown once the limit is reached
        # no logged compile, but the compile thread was the busiest by the first pause
        busy = ("[dm] [lifecycle] background: threads' CPU since the process started 100.00 s (143 threads); busiest: "
                "'vk-prewarm' 25.00 s, 'vk-replay' 13.16 s\n")
        rep, text = judge(runner(steady(24) + busy))
        self.assertEqual(rep["verdict"], "warm")
        self.assertIn("25 s of it (25 %) in the compile thread ('vk-prewarm')", text)

    def test_prewarm_end_line(self):
        """The warm-up's end line (v0.3.54 vka_pso.c) is read on its own and leaves the start line's counts alone."""
        start = ("[dm] [vk] prewarm: 3469 pipeline keys of earlier runs made ahead on 4 background threads "
                 "(DM_VK_PREWARM=0 off)\n")
        dropped = ("[dm] [vk] prewarm: record of vertex 0000000000000001 and pixel 0000000000000002 dropped: the mesh "
                   "shader's vertex shader does not write the pixel shader's inputs (a record of an older host)\n")
        end = ("[dm] [vk] prewarm: 3466 of 3469 pipeline keys in 412.5 s on 4 threads: 1930 made, 1530 already there, "
               "6 dropped (shaders no longer in the library, another device's keys); the frame path waited 120 ms for "
               "them; threads waited 3.2 s for memory (DM_VK_PREWARM_MEM_MB), 0.0 s for a long compile "
               "(DM_VK_PREWARM_HEAVY_MS); 3 left out (a compile that did not finish before)\n")
        rep, text = judge(runner(start + dropped + steady(12) + end + steady(12)))
        f = rep["facts"]
        self.assertEqual((f["prewarm_keys"], f["prewarm_threads"]), (3469, 4))   # not reset by the later lines
        self.assertEqual(rep["prewarm"], {"line": f["prewarm_end"]["line"], "done": 3466, "of": 3469, "s": 412.5,
                                          "threads": 4, "made": 1930, "had": 1530, "dropped": 6, "left_out": 3})
        self.assertIn("The warm-up finished (line ", text)
        self.assertIn("3466 of 3469 pipeline keys in 412 s on 4 threads, 1930 made, 1530 already there, 6 dropped, "
                      "3 left out", text)
        rep, text = judge(runner(start + dropped + steady(24)))                  # shared before it finished
        self.assertEqual(rep["facts"]["prewarm_threads"], 4)
        self.assertNotIn("prewarm", rep)
        self.assertIn("The warm-up did not finish in this log: it began with 3469 pipeline keys on 4 threads", text)
        off = "[dm] [vk] prewarm: off (DM_VK_PREWARM=0): 3469 keys not made ahead\n"
        rep, text = judge(runner(off + steady(24)))
        self.assertEqual(rep["facts"]["prewarm_off"], {"why": "DM_VK_PREWARM=0", "keys": 3469})
        self.assertIn("The warm-up was off (DM_VK_PREWARM=0): 3469 pipeline keys were not made ahead", text)

    def test_memory_marks(self):
        mem = "[dm] [mem] rss: total 5000 MiB (pss 4800, in swap {}); MemAvailable {} of 15103 MiB, swap in use 700 of 20480 MiB\n"
        self.assertEqual((heatlog.MEM_LOW_MIB, heatlog.OWN_SWAP_HIGH_MIB), (2048, 1024))
        for swap, free, verdict in ((200, 2048, "cool"), (200, 2047, "warm"), (1023, 4000, "cool"), (1024, 4000, "warm")):
            self.assertEqual(judge(runner(mem.format(swap, free) + steady(24)))[0]["verdict"], verdict, (swap, free))

    def test_gpu_top_when_the_gpu_is_not_known(self):
        # No table for this GPU: the highest cap seen in the log is taken as its top clock.
        log = runner(steady(20, gpu="500/900") + steady(4, 20, gpu="300/450")).replace("Adreno (TM) 830", "Mali-G715")
        rep, text = judge(log)
        self.assertEqual(kinds(rep, "GPU clock capped below 765 MHz (85 % of 900 MHz, the highest cap in this log) in 4 of 24 windows: 450 MHz"), ["note"])
        self.assertEqual(kinds(rep, "GPU clock cap stayed"), [])
        # a single figure when both ends of the scaling are equal, one decimal from true division
        rep, text = judge(runner(steady(24, thermal=1, gpu="443/443")))
        self.assertIn("about 2.7 times a cool phone's", text)

    def test_no_thermal_lines(self):
        rep = heatlog.analyze(heatlog.parse("[dm] something else\n[nxlaunch] device samsung SM-F966U1, Android 16\n"))
        self.assertEqual(rep["verdict"], "no-data")
        self.assertIn("no thermal reading", rep["findings"][0][1])
        self.assertIn("turn the overlay on", rep["findings"][0][1])
        # the overlay's start line and no pace line: the start is judged, and the report says nothing else was
        rep, text = judge(runner(""))
        self.assertEqual(rep["verdict"], "cool")
        self.assertEqual(kinds(rep, "judged at the start only"), ["note"])

    def test_table_has_a_row_per_pace_line(self):
        table = heatlog.format_table(heatlog.parse(_log("runner-hot.log")))
        self.assertEqual(len(table.strip().splitlines()), 2 + 28)
        self.assertIn("| 160 / 160 |", table)

    def test_cli_exit_codes(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = os.path.join(tmp, "heat.txt")

            def run(*names, extra=()):
                buf = io.StringIO()
                with redirect_stdout(buf):
                    rc = cli.main(["--log-dir", tmp, "heat", "log"] + [os.path.join(FIXTURES, n) for n in names] + list(extra))
                return rc, buf.getvalue()

            hot, text = run("runner-hot.log", extra=["--table", "--out", out])
            self.assertEqual(hot, cli.EXIT_FAIL)
            self.assertIn("Heat verdict for runner-hot.log: HOT", text)
            with open(out, encoding="utf-8") as fh:
                self.assertIn("| Line | Frame |", fh.read())
            self.assertEqual(run("runner-cool.log")[0], cli.EXIT_OK)
            self.assertEqual(run("runner-cut-later.log")[0], cli.EXIT_OK)            # WARM
            self.assertEqual(run("runner-cool-slow.log")[0], cli.EXIT_OK)            # slow is not hot
            self.assertEqual(run("runner-cut-most.log")[0], cli.EXIT_OK)             # caps alone are not heat
            self.assertEqual(run("runner-cool.log", "runner-hot.log")[0], cli.EXIT_FAIL)   # the worst of several
            rc, text = run("runner-cool-slow.log", extra=["--json"])
            self.assertEqual(rc, cli.EXIT_OK)
            self.assertIn('"slow"', text)
            # FPS 07 gap 9: a bench run of the same session gives the floor half beside the heat verdict
            bdir = os.path.join(tmp, "bench-run")
            os.makedirs(bdir)
            with open(os.path.join(bdir, "summary.json"), "w", encoding="utf-8") as fh:
                json.dump({"floor": {"result": "fail", "late_line_ms": 37.5, "reasons": ["a minute had 8% late frames"],
                                     "minutes": [{"minute": 2, "late_pct": 0.5}, {"minute": 3, "late_pct": 8.0}]},
                           "causes": [{"cause": "heat", "why": "thermal status rose to 3"}]}, fh)
            rc, text = run("runner-cool.log", extra=["--bench", bdir])
            self.assertEqual(rc, cli.EXIT_OK)
            self.assertIn("Floor, from the bench run bench-run: FAIL (late = over 37.5 ms).", text)
            self.assertIn("m2 0.5%, m3 8%", text)
            self.assertIn("likely cause: heat", text)

    def test_cli_invalid_input(self):
        with tempfile.TemporaryDirectory() as tmp:
            other = os.path.join(tmp, "notes.txt")
            with open(other, "w", encoding="utf-8") as fh:
                fh.write("thermal status 0, headroom 0.50\nnot a runner log\n")
            wide = os.path.join(tmp, "wide.log")
            with open(wide, "w", encoding="utf-16") as fh:                           # a log saved in another encoding
                fh.write(runner(steady(12)))
            empty = os.path.join(tmp, "empty.log")
            open(empty, "w").close()
            for path, needle in ((tmp, "cannot be read as a log"), (os.path.join(tmp, "missing.log"), "cannot be read as a log"),
                                 (other, "does not look like a Banana Native log"),
                                 (empty, "does not look like a Banana Native log")):
                buf, err = io.StringIO(), io.StringIO()
                with redirect_stdout(buf), redirect_stderr(err):
                    rc = cli.main(["--log-dir", os.path.join(tmp, "logs"), "heat", "log", path])
                self.assertEqual(rc, cli.EXIT_USAGE, path)
                self.assertIn(needle, buf.getvalue() + err.getvalue(), path)
                self.assertNotIn("unexpected error", buf.getvalue() + err.getvalue())
            # a log saved as UTF-16 is decoded by its byte-order mark and read like any other
            buf, err = io.StringIO(), io.StringIO()
            with redirect_stdout(buf), redirect_stderr(err):
                rc = cli.main(["--log-dir", os.path.join(tmp, "logs"), "heat", "log", wide])
            self.assertEqual(rc, cli.EXIT_OK)
            self.assertIn("Heat verdict for wide.log: COOL", buf.getvalue())
            # a bad path next to a good log: the good log's report is still printed, then the error
            buf, err = io.StringIO(), io.StringIO()
            with redirect_stdout(buf), redirect_stderr(err):
                rc = cli.main(["--log-dir", os.path.join(tmp, "logs"), "heat", "log", wide, other])
            self.assertEqual(rc, cli.EXIT_USAGE)
            self.assertIn("Heat verdict for wide.log", buf.getvalue())
            self.assertIn("does not look like a Banana Native log", buf.getvalue() + err.getvalue())


class PhoneCheckTest(unittest.TestCase):
    def test_cool_phone_is_ready(self):
        r = heat.parse(phone())
        v = heat.judge(r)
        self.assertEqual((r["thermal_status"], r["skin_c"], r["battery_c"]), (0, 30.0, 29.0))
        self.assertAlmostEqual(r["headroom"], (30.0 - 13.0) / 30.0)          # severe 43 C, 30 degrees a unit
        self.assertEqual((r["gpu_mhz"], r["gpu_cap_mhz"], r["gpu_top_mhz"]), (160, 1200, 1200))   # a rested Fold 7
        self.assertEqual(r["power"], "battery")
        self.assertEqual(r["swap_used_mib"], 949)                               # 20480 - 19531 MiB
        self.assertTrue(v["ready"])
        text = heat.render(r, v)
        self.assertIn("READY", text)
        self.assertIn("GPU clock cap 1200 MHz", text)

    def test_gpu_falls_back_to_clock_mhz_when_gpuclk_is_refused(self):
        # 5 Dec 2026 on F966U1UES5AYJ3: gpuclk refused, clock_mhz and max_clock_mhz read
        denied = ("/system/bin/sh: cat: /sys/class/kgsl/kgsl-3d0/gpuclk: Permission denied",
                  "/system/bin/sh: cat: /sys/class/kgsl/kgsl-3d0/max_gpuclk: Permission denied")
        text = phone(gpu=denied).replace("@@MEM\n", "@@GPUMHZ\nclock_mhz 222\nmax_clock_mhz 1200\n@@MEM\n")
        r = heat.parse(text)
        self.assertEqual((r["gpu_mhz"], r["gpu_cap_mhz"], r["gpu_top_mhz"]), (222, 1200, 1200))
        self.assertIn("GPU clock cap 1200 MHz", heat.render(r, heat.judge(r)))
        r = heat.parse(phone(gpu=denied))
        self.assertIsNone(r["gpu_cap_mhz"])
        # the GPU's heat level (RO7), from its own section: with no cap file readable, 0 passes and 2 waits; where
        # max_clock_mhz reads, that cap is judged instead, as max_gpuclk's is (test_a_cap_that_is_readable_still_wins)
        self.assertIsNone(heat.parse(text)["gpu_heat_level"])
        hot = heat.parse(phone(gpu=denied, gpu_levels=("2", "0")))
        self.assertEqual(hot["gpu_heat_level"], 2)
        self.assertIn("The GPU's heat cap is at level 2", heat.render(hot, heat.judge(hot)))
        cool = heat.parse(phone(gpu=denied, gpu_levels=("0", "0")))
        self.assertNotIn("heat cap is at level", heat.render(cool, heat.judge(cool)))
        both = heat.parse(phone(gpu=denied, gpu_levels=("2", "0")).replace(
            "@@MEM\n", "@@GPUMHZ\nclock_mhz 222\nmax_clock_mhz 1200\n@@MEM\n"))
        self.assertEqual((both["gpu_cap_mhz"], both["gpu_heat_level"]), (1200, 2))
        self.assertIn("GPU clock cap 1200 MHz, the top clock.", heat.judge(both)["ok"])

    def test_gpu_stats_and_a_runs_time_per_step(self):
        # the Fold 7's own read of 5 Dec 2026 (logs/2026-12-05-1458-kgsl-reads.txt)
        table = "1200 1100 1050 967 900 832 734 660 607 525 443 389 342 222 160 "
        before = ("612887039 108408981 117731614 217018415 586099017 406113564 1096375483 1068074078 242359371 "
                  "142696836 1997800957 233205692 110718936 580675219 4265082332 ")
        text = phone().replace("@@MEM\n", f"@@GPUSTATS\n{table}\n{before}\n33600\n@@MEM\n")
        g = heat.parse(text)["gpu_stats"]
        self.assertEqual(g["steps_mhz"][0], 1200)
        self.assertEqual(len(g["time_per_step"]), 15)
        self.assertEqual(g["gpu_temp_c"], 33.6)
        after = dict(g, time_per_step=[t + (60_000_000 if mhz == 443 else 0) for mhz, t in
                                       zip(g["steps_mhz"], g["time_per_step"])])
        self.assertEqual(heat.step_shares(g, after)[443], 100.0)
        self.assertIsNone(heat.step_shares(after, g))          # counters went back: a restart between the reads
        refused = "/system/bin/sh: cat: /sys/class/kgsl/kgsl-3d0/gpu_clock_stats: Permission denied"
        self.assertEqual(heat.gpu_stats(refused), {})

    def test_the_previous_check_in_the_session_logs_gives_a_runs_time_per_step(self):
        import json, os, tempfile
        root = tempfile.mkdtemp()
        steps = [1200, 1100, 160]
        def session(name, recs):
            os.makedirs(os.path.join(root, name))
            with open(os.path.join(root, name, "actions.jsonl"), "w") as fh:
                for r in recs:
                    fh.write(json.dumps(r) + "\n")
        session("20261205-140000-heat-a", [{"t": "14:00", "type": "heat.check",
                "reading": {"gpu_stats": {"steps_mhz": steps, "time_per_step": [10, 10, 10]}}}])
        session("20261205-143000-bench-b", [{"t": "14:30", "type": "bench.progress"}])
        session("20261205-150000-heat-c", [{"t": "15:00", "type": "heat.check", "reading": {"gpu_stats": {}}}])
        prev = heat.previous_gpu_stats(root, os.path.join(root, "20261205-150000-heat-c"))
        self.assertEqual(prev["t"], "14:00")       # the newest earlier check with counters, the running one skipped
        shares = heat.step_shares(prev["gpu_stats"], {"steps_mhz": steps, "time_per_step": [40, 10, 70]})
        self.assertEqual(shares, {1200: 33.3, 1100: 0.0, 160: 66.7})
        line = heat.render_shares(shares, prev["t"])
        self.assertIn("1200 MHz 33.3 %, 160 MHz 66.7 %", line)
        self.assertNotIn("1100", line)
        self.assertIsNone(heat.previous_gpu_stats(os.path.join(root, "missing")))

    def test_gpu_cap_below_the_top_waits_at_the_start(self):
        # the start asks for the full top clock, as 02-start-cool-checklist.md says (a session's log counts only a
        # cap under 85 % as a cut)
        r = heat.parse(phone(gpu=(160000000, 1100000000)))
        self.assertEqual((r["gpu_cap_mhz"], r["gpu_top_mhz"]), (1100, 1200))
        v = heat.judge(r)
        self.assertFalse(v["ready"])
        self.assertIn("The GPU clock is capped at 1100 of 1200 MHz: wait for 1200.", v["wait"])
        self.assertTrue(v["clocks_only"])
        self.assertIn("GPU clock cap 1200 MHz, the top clock.", heat.judge(heat.parse(phone()))["ok"])
        # a cap that is not one of the known steps, with no kernel list: noted, not judged
        v = heat.judge(heat.parse(phone(gpu=(160000000, 1019000000))))
        self.assertTrue(any("not judged" in n for n in v["note"]))

    def test_hot_phone_waits(self):
        r = heat.parse(phone(status=4, skin=47.8, battery=41.5, caps=((960000, 3532800), (1017600, 4473600)),
                             gpu=(160000000, 160000000)))
        v = heat.judge(r)
        self.assertFalse(v["ready"])
        self.assertFalse(v["cool"])
        joined = " ".join(v["wait"])
        for needle in ("Thermal status 4 (critical)", "headroom about 1.16 (estimated from the skin sensor",
                       "Battery 41.5 C", "policy0 960 of 3532 MHz",
                       "GPU clock is capped at 160 of 1200 MHz"):          # 160 is a step of the Fold 7's GPU
            self.assertIn(needle, joined)
        self.assertIn("NOT YET: the phone is still warm.", heat.render(r, v))

    def test_gpu_cap_alone_makes_it_wait(self):
        steps = "1200000000 1100000000 1050000000 967000000 900000000 832000000 734000000 660000000 607000000 525000000"
        r = heat.parse(phone(gpu=(525000000, 525000000), gpu_steps=steps))
        self.assertEqual(r["gpu_top_mhz"], 1200)                             # the kernel's own list wins
        v = heat.judge(r)
        self.assertFalse(v["cool"])
        self.assertIn("525 of 1200 MHz", " ".join(v["wait"]))
        self.assertIn("NOT YET: clocks are capped.", heat.render(r, v))      # nothing else reads warm

    def test_no_cpu_pair_passes_as_a_ceiling(self):
        # 1996 / 1958 MHz once passed here as Samsung's fixed ceiling for a running game. It is not fixed (run E,
        # 4 Dec 2026): with the game closed any cap under 85 % of a cluster's top is a reason to wait.
        for caps in (((1996800, 3532800), (1958400, 4473600)), ((1785600, 3532800), (1689600, 4473600))):
            r = heat.parse(phone(caps=caps))
            v = heat.judge(r)
            self.assertFalse(v["ready"])
            self.assertTrue(v["clocks_only"])
            self.assertIn(f"policy0 {caps[0][0] // 1000} of 3532 MHz", " ".join(v["wait"]))
            self.assertIn("If the game is open, close it", " ".join(v["wait"]))
            text = heat.render(r, v)
            self.assertIn("NOT YET: clocks are capped.", text)
            self.assertNotIn("still warm", text)
            self.assertNotIn("ceiling", text)
        # the same pair with a thermal status above 0 is a reason to wait, and the header says warm
        v = heat.judge(heat.parse(phone(status=1, caps=((1996800, 3532800), (1958400, 4473600)))))
        self.assertIn("policy0 1996 of 3532 MHz", " ".join(v["wait"]))
        self.assertFalse(v["clocks_only"])
        self.assertIn("still warm", heat.render({}, v))

    def test_android_headroom_is_preferred(self):
        r = heat.parse(phone(skin=30.0, headroom="Headroom in 10 seconds: 0.91"))
        self.assertEqual((r["headroom"], r["headroom_from"]), (0.91, "Android's forecast"))
        self.assertFalse(heat.judge(r)["cool"])
        self.assertIn("headroom 0.91 from Android's forecast", " ".join(heat.judge(r)["wait"]))
        self.assertTrue(heat.judge(r, headroom_ok=0.95)["cool"])             # the limit is an option
        # a very small value is printed with an exponent
        self.assertAlmostEqual(heat.parse(phone(headroom="Headroom in 10 seconds: 9.5E-4"))["headroom"], 0.00095)

    def test_fallback_headroom_is_per_skin_sensor(self):
        # Two skin sensors: 31.2 C against its own severe 45 C, and 36.5 C against its own severe 60 C.
        # Each against its own threshold gives 0.54 and 0.22; the hottest against the lowest would give 0.72.
        two = dict(skin=31.2, skin_thresholds="NaN, 40.0, 42.0, 45.0, 47.0, NaN, NaN", more_temps=SECOND_SKIN,
                   more_thresholds=SECOND_SKIN_THRESHOLD)
        r = heat.parse(phone(**two))
        self.assertAlmostEqual(r["headroom"], (31.2 - 15.0) / 30.0)
        self.assertEqual((r["headroom_from"], r["skin_sensor"], r["skin_c"], r["skin_severe_c"]),
                         ("estimated from the skin sensor", "skin", 31.2, 45.0))
        v = heat.judge(r)
        self.assertTrue(v["ready"])
        self.assertIn("Skin 31.2 C, headroom about 0.54 (estimated from the skin sensor 'skin'; Android's own figure was not "
                      "readable).", v["ok"])
        # a sensor without a usable threshold is skipped
        r = heat.parse(phone(**dict(two, skin_thresholds="NaN, NaN, NaN, NaN, NaN, NaN, NaN")))
        self.assertAlmostEqual(r["headroom"], (36.5 - 30.0) / 30.0)
        self.assertEqual(r["skin_sensor"], "back")
        # no threshold at all: no headroom, and READY rests on the other two rules
        r = heat.parse(phone(skin_thresholds="NaN, NaN, NaN, NaN, NaN, NaN, NaN"))
        self.assertEqual((r["headroom"], r["headroom_from"], r["skin_c"]), (None, None, 30.0))
        v = heat.judge(r)
        self.assertTrue(v["ready"])
        self.assertTrue(any("rests on two of the three rules" in n for n in v["note"]))
        self.assertEqual(thermal.skin_headroom({"temps": [], "thresholds": {}}), None)

    def test_status_override_is_a_fix(self):
        r = heat.parse(phone(override="true"))
        self.assertTrue(r["status_override"])
        v = heat.judge(r)
        self.assertFalse(v["ready"])
        self.assertFalse(v["cool"])                                          # the status is not the phone's
        self.assertTrue(any(f.startswith("The thermal status is overridden (cmd thermalservice override-status): it reads 0 "
                                         "because a tester set it") for f in v["fix"]))
        self.assertNotIn("Thermal status 0 (none).", v["ok"])                 # the tester's number is not an OK
        self.assertTrue(heat.render(r, v).startswith("NOT JUDGED: the thermal status is overridden"))
        v3 = heat.judge(heat.parse(phone(status=3, override="true")))       # no WAIT and no cooling advice either
        self.assertEqual(v3["wait"], [])
        self.assertNotIn("Cool it with the game closed", heat.render(heat.parse(phone(status=3, override="true")), v3))
        self.assertFalse(heat.parse(phone())["status_override"])
        # heat wait does not wait on a status that cooling cannot change
        res, adb, _ = wait([phone(status=3, override="true")])
        self.assertEqual((res["timed_out"], res["verdict"]["cool"], len(adb.calls)), (False, False, 1))

    def test_gpu_heat_level_stands_in_for_a_refused_clock(self):
        # the Fold 7 (2 and 3 Dec 2026): adb may not read gpuclk or max_gpuclk, but reads thermal_pwrlevel and
        # max_pwrlevel; level 0 is the top clock, and the Fold 7's table names each level's clock
        denied = "/system/bin/sh: cat: /sys/class/kgsl/kgsl-3d0/{}: Permission denied"
        refused = (denied.format("gpuclk"), denied.format("max_gpuclk"))
        r = heat.parse(phone(gpu=refused, gpu_levels=("0", "0"), model="SM-F966U1"))
        self.assertEqual((r["gpu_cap_mhz"], r["gpu_top_mhz"], r["gpu_heat_level"], r["gpu_heat_cap_mhz"],
                          r["gpu_user_level"]), (None, 1200, 0, 1200, 0))
        v = heat.judge(r)
        self.assertTrue(v["ready"])
        self.assertIn("GPU heat cap at level 0, the top clock (1200 MHz) (thermal_pwrlevel).", v["ok"])
        self.assertIn("not yet seen on this phone", " ".join(v["note"]))
        # a cap below the top waits, as max_gpuclk's would
        v = heat.judge(heat.parse(phone(gpu=refused, gpu_levels=("8", "0"), model="SM-F966U1")))
        self.assertEqual((v["cool"], v["clocks_only"]), (False, True))
        self.assertIn("The GPU's heat cap is at level 8 (607 MHz) (thermal_pwrlevel; 0 is the top clock): wait for 0.",
                      v["wait"])
        # a phone whose table the kit does not know: the level alone
        v = heat.judge(heat.parse(phone(gpu=refused, gpu_levels=("3", "0"), model="SM-S937U")))
        self.assertIn("The GPU's heat cap is at level 3 (thermal_pwrlevel; 0 is the top clock): wait for 0.", v["wait"])
        # a user cap is noted, never waited on: cooling does not lift it
        v = heat.judge(heat.parse(phone(gpu=refused, gpu_levels=("0", "5"), model="SM-F966U1")))
        self.assertTrue(v["ready"])
        self.assertIn("A user cap holds the GPU at level 5 (832 MHz) (max_pwrlevel)", " ".join(v["note"]))
        # neither level readable: as before
        r = heat.parse(phone(gpu=refused, gpu_levels=(denied.format("thermal_pwrlevel"), denied.format("max_pwrlevel")),
                             model="SM-F966U1"))
        self.assertEqual((r["gpu_heat_level"], r["gpu_user_level"]), (None, None))
        self.assertIn("The GPU clock cap is not readable over adb on this firmware; the runner's own pace line shows it.",
                      heat.judge(r)["note"])
        # max_gpuclk, where adb reads it, is still the cap that is judged
        v = heat.judge(heat.parse(phone(gpu_levels=("0", "0"), model="SM-F966U1")))
        self.assertIn("GPU clock cap 1200 MHz, the top clock.", v["ok"])
        # heat wait's cooling curve carries the level
        res, _, _ = wait([phone(status=1, skin=38.0, battery=36.0, gpu=refused, gpu_levels=("6", "0"), model="SM-F966U1"),
                          phone(gpu=refused, gpu_levels=("0", "0"), model="SM-F966U1")])
        self.assertEqual([p["gpu_heat_level"] for p in res["curve"]], [6, 0])

    def test_sysfs_values_by_file(self):
        # values come in the order of the cat commands; a refused file is named in its error line
        text = "/system/bin/sh: cat: /sys/class/kgsl/kgsl-3d0/gpuclk: Permission denied\n0\n3\n"
        self.assertEqual(thermal.parse_sysfs_values(text, ("gpuclk", "max_pwrlevel", "thermal_pwrlevel")),
                         {"gpuclk": None, "max_pwrlevel": 0, "thermal_pwrlevel": 3})
        text = "cat: /sys/class/kgsl/kgsl-3d0/thermal_pwrlevel: No such file or directory\n2\n"
        self.assertEqual(thermal.parse_sysfs_values(text, ("thermal_pwrlevel", "max_pwrlevel")),
                         {"thermal_pwrlevel": None, "max_pwrlevel": 2})
        # a line that is neither a number nor names a file is the next file's value, unreadable
        self.assertEqual(thermal.parse_sysfs_values("N/A\n4\n", ("thermal_pwrlevel", "max_pwrlevel")),
                         {"thermal_pwrlevel": None, "max_pwrlevel": 4})
        self.assertEqual(thermal.parse_sysfs_values("", ("thermal_pwrlevel",)), {"thermal_pwrlevel": None})
        # KGSL counts levels from the top clock down
        steps = heatlog.gpu_steps_for_model("SM-F966U1")
        self.assertEqual([heatlog.gpu_level_mhz(n, steps) for n in (0, 6, 8, 14, 15)], [1200, 734, 607, 160, None])
        self.assertIsNone(heatlog.gpu_steps_for_model("SM-S937U"))

    def test_a_charging_usb_cable_is_a_fix(self):
        # audit of 3 Dec 2026, fix queue item 6: a USB cable that charges is a FIX, like a wall charger
        r = heat.parse(phone(charge_status=2, usb="true"))                   # adb over USB, charging
        v = heat.judge(r)
        self.assertTrue(v["cool"])
        self.assertFalse(v["ready"])
        self.assertTrue(v["power_fix"])
        self.assertTrue(any(f.startswith("A USB cable is charging the phone") and "wireless debugging" in f
                            for f in v["fix"]))
        self.assertIn("COOL, but fix this first", heat.render(r, v))
        full = heat.judge(heat.parse(phone(charge_status=5, usb="true")))
        self.assertTrue(any("tops the full battery up" in f for f in full["fix"]))
        # a cable in that does not charge (a weak port, or a charge limit): a note
        for held in (3, 4):
            v = heat.judge(heat.parse(phone(charge_status=held, usb="true")))
            self.assertTrue(v["ready"], held)
            self.assertFalse(v["power_fix"])
            self.assertIn("not charging the phone", " ".join(v["note"]))
        self.assertFalse(heat.judge(heat.parse(phone()))["power_fix"])

    def test_screen_and_siop_are_recorded_not_judged(self):
        extra = "@@SCREEN\nbrightness 128\nmode 1\n@@SIOP\nsiop 2\n@@END\n"
        r = heat.parse(phone().replace("@@END\n", extra))
        self.assertEqual((r["screen_brightness"], r["adaptive_brightness"], r["siop_level"]), (128, True, "2"))
        v = heat.judge(r)
        self.assertTrue(v["ready"])
        self.assertTrue(any(n.startswith("Screen brightness 128 (of 255), Adaptive brightness on") for n in v["note"]))
        self.assertTrue(any(n.startswith("Samsung's heat manager level (sys.siop.level): 2.") for n in v["note"]))
        r = heat.parse(phone().replace("@@END\n", "@@SCREEN\nbrightness Exception\nmode 0\n@@SIOP\nsiop \n@@END\n"))
        self.assertEqual((r["screen_brightness"], r["adaptive_brightness"], r["siop_level"]), (None, False, None))
        self.assertIn("@@SCREEN", heat.CHECK_SCRIPT)
        self.assertIn("sys.siop.level", heat.CHECK_SCRIPT)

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
        # a restart left 4,706 MiB in swap on 4 Dec 2026: the swap line must not send the owner to restart
        swap = next(x for x in v["fix"] if "compressed swap" in x)
        self.assertIn("A restart does not keep it down", swap)
        self.assertIn("Close the other apps (Recents › Close all)", swap)
        self.assertNotIn("Restart the phone", swap)
        self.assertFalse(heat.judge(heat.parse(phone(wireless="true", charge_status=2)))["ready"])

    def test_an_empty_reading_is_not_cool(self):
        # adb dropped out: the shell command printed nothing.
        for text in ("", "@@THERMAL\n@@HEADROOM\n@@BATTERY\n@@CPU\n@@GPU\n@@GPUSTEPS\n@@MEM\n@@END\n"):
            r = heat.parse(text)
            v = heat.judge(r)
            self.assertEqual((v["cool"], v["ready"], v["read"]), (False, False, False))
            out = heat.render(r, v)
            self.assertIn("NOT READ: fix this first", out)
            self.assertNotIn("COOL", out)
        # the thermal status alone is not enough: one of headroom or battery temperature is needed with it
        r = heat.parse(phone(skin_thresholds="NaN, NaN, NaN, NaN, NaN, NaN, NaN", battery_section=False)
                       .replace("\tTemperature{mValue=29.0, mType=2, mName=battery, mStatus=0}\n", ""))
        self.assertEqual((r["thermal_status"], r["headroom"], r["battery_c"]), (0, None, None))
        self.assertFalse(heat.judge(r)["cool"])
        # a CPU cap the phone would not show (0) is not a cap
        r = heat.parse(phone(caps=((0, 3532800), (4473600, 4473600))))
        self.assertEqual([c["policy"] for c in r["cpu_caps"] if c["cap_mhz"]], ["policy6"])
        v = heat.judge(r)
        self.assertTrue(v["ready"])
        self.assertIn("policy0: its clock cap or top clock was not readable over adb, so it is not judged.", v["note"])

    def test_wait_polls_until_cool(self):
        res, adb, slept = wait([phone(status=3, skin=44.0, battery=39.0), phone(status=1, skin=38.0, battery=36.0), phone()])
        self.assertFalse(res["timed_out"])
        self.assertEqual(len(adb.calls), 3)
        self.assertEqual(slept, [30, 30])
        self.assertEqual(res["minutes"], 1.0)                                # the cooling curve, one point a poll
        self.assertEqual([p["status"] for p in res["curve"]], [3, 1, 0])

    def test_wait_keeps_polling_after_an_unreadable_reading(self):
        hot = phone(status=3, skin=44.0, battery=39.0)
        res, adb, _ = wait([hot, "", hot, "", "", phone()])                 # never three empty readings in a row
        self.assertEqual((res["timed_out"], res["verdict"]["cool"], len(adb.calls)), (False, True, 6))
        self.assertEqual([p["status"] for p in res["curve"]], [3, None, 3, None, None, 0])
        res, adb, _ = wait([hot, "", hot], max_min=2)                        # one dropped poll does not end the wait
        self.assertTrue(res["timed_out"])
        self.assertFalse(res["verdict"]["cool"])
        self.assertGreater(len(adb.calls), 3)

    def test_wait_stops_after_three_unreadable_readings(self):
        with self.assertRaises(AdbError) as caught:
            wait([phone(status=3, skin=44.0, battery=39.0), ""])
        self.assertIn("no thermal reading 3 times in a row", str(caught.exception))

    def test_wait_gives_up(self):
        adb, now = FakeAdb([("@@THERMAL", phone(status=2, skin=41.5, battery=38.0))]), [0.0]

        def sleep(sec):
            now[0] += sec

        res = heat.wait(adb, max_min=1, every_s=30, sleep=sleep, clock=lambda: now[0])
        self.assertTrue(res["timed_out"])
        self.assertFalse(res["verdict"]["cool"])



# ── the review of 2 December 2026: cases the first rework missed ─────────────

FOLLOWS = ("[dm] [vk] GPU clock floor through KGSL: the queue's kernel context 31 (1 descriptor on /dev/kgsl-3d0; host DCVS: "
           "highest clock only; the floor follows the frame (DM_VK_GPU_FLOOR_AUTO=1 by default, fixed with Keep GPU clock "
           "up)), DM_VK_GPU_FLOOR (DM_VK_GPU_FLOOR_KGSL)\n")
FIXED = FOLLOWS.replace("the floor follows the frame (DM_VK_GPU_FLOOR_AUTO=1 by default, fixed with Keep GPU clock up)",
                        "the floor does not follow the frame (Keep GPU clock up, or DM_VK_GPU_FLOOR_AUTO set)")
OLD = FOLLOWS.replace("; the floor follows the frame (DM_VK_GPU_FLOOR_AUTO=1 by default, fixed with Keep GPU clock up)", "")


def floor_log(device_line, floors):
    """A log whose pace lines carry the given GPU clock floors, one a window."""
    body = "".join(pace(150 * (i + 1)).replace("GPU clock floor KGSL 0 % (0)", f"GPU clock floor {f}")
                   for i, f in enumerate(floors))
    return HEAD + overlay() + device_line + FIRST_FRAME + body


class ReviewFixesTest(unittest.TestCase):
    def test_build3_floor_that_follows_the_frame_points_to_build5_when_it_pins(self):
        # 4 Dec 2026: patch 0005's floor sat at 100 % in every play window, so it is a note, not an ok
        rep, text = judge(floor_log(FOLLOWS, ["KGSL 0 % (0)"] * 12 + ["KGSL 100 % (0)"] * 12))
        self.assertEqual(rep["verdict"], "cool")
        self.assertEqual(kinds(rep, "followed the frame"), ["note"])
        self.assertIn("12 windows at 0 % (the driver's governor), 12 at 100 %", text)
        self.assertIn("#683", text)
        self.assertIn("F7 build 5 replaces it with upstream PR #710", text)
        self.assertNotIn("DM_VK_GPU_FLOOR=0", text)
        rep, text = judge(floor_log(FOLLOWS, ["KGSL 0 % (0)"] * 24))
        self.assertEqual(kinds(rep, "followed the frame"), ["ok"])
        self.assertIn("none at 100 %", text)

    def test_pr710_floor_off_by_default_and_on_with_keep_gpu_clock_up(self):
        on = FLOOR_OFF.replace("host DCVS: highest clock only, so off unless Keep GPU clock up (DM_VK_ADPF_SPAN_ANY) or "
                               "DM_VK_GPU_FLOOR is set)", "host DCVS: highest clock only; on with Keep GPU clock up)")
        self.assertIn("on with Keep GPU clock up)", on)
        rep, text = judge(floor_log(on.split("[dm] [vk] swapchain")[0], ["KGSL 100 % (0)"] * 24))
        self.assertEqual(kinds(rep, "Keep GPU clock up is on, so the GPU stays"), ["note"])
        self.assertNotIn("Use an F7 build", text)
        rep, text = judge(floor_log(FLOOR_OFF.split("[dm] [vk] swapchain")[0], ["KGSL 0 % (0)"] * 24))
        self.assertNotIn("highest clock the system allows", text)

    def test_build3_floor_held_fixed_says_how_to_free_it(self):
        rep, text = judge(floor_log(FIXED, ["KGSL 100 % (0)"] * 24))
        self.assertEqual(kinds(rep, "Keep GPU clock up is on or a DM_VK_GPU_FLOOR_AUTO line is set"), ["warn"])
        self.assertIn("in every scene", text)
        self.assertNotIn("DM_VK_GPU_FLOOR=0", text)

    def test_old_floor_advice_names_build5_and_counts_windows(self):
        rep, text = judge(floor_log(OLD, ["KGSL 100 % (0)"] * 24))
        self.assertIn("in every scene", text)
        # build 5 is specified, not built (5 Dec 2026): the advice names what to look for, not a build to install
        self.assertIn("Use an F7 build that carries upstream PR #710", text)
        self.assertIn("build 5, once built: read refs/builds/banana-f7's build-info.txt", text)
        self.assertIn("DM_VK_GPU_FLOOR=0", text)
        self.assertNotIn("build 5 or later", text)
        rep, text = judge(floor_log(OLD, ["KGSL 100 % (0)"] * 20 + ["KGSL 0 % (0)"] * 4))
        self.assertIn("in 20 of 24 windows (GPU clock floor", text)
        self.assertNotIn("every scene", text)

    def test_cut_clocks_with_no_thermal_status_are_judged(self):
        rep, text = judge(runner(steady(24, thermal=-1, headroom="nan", cpu="960/960 1017/1017", gpu="160/160"), start=""))
        self.assertEqual(rep["verdict"], "hot")
        # no status: the caps are the only sign; the CPU's need the overlay's top clocks, which this log lacks
        self.assertEqual(kinds(rep, "CPU clocks capped below"), [])
        self.assertEqual(kinds(rep, "The CPU caps were not judged"), ["note"])
        self.assertEqual(kinds(rep, "GPU clock capped below"), ["fail"])
        self.assertIn("The thermal status cannot be judged", text)
        rep, _ = judge(runner(steady(24, thermal=-1, headroom="nan"), start=""))       # nothing cut: no verdict
        self.assertEqual(rep["verdict"], "no-data")

    def test_a_status_on_the_overlay_line_alone_still_keeps_the_caps_out_of_the_verdict(self):
        # pace lines that print thermal -1 under an overlay line with a status: the log has a thermal status, so its
        # caps (Samsung's load caps of run E) are reported, not judged, and the cool start stands
        start = overlay("none", 0, "0.60", " 3532/3532 4473/4473")
        body = steady(40, thermal=-1, headroom="nan", cpu=CEILING, gpu="832/832")
        rep, text = judge(runner(body, start=start))
        self.assertEqual(rep["verdict"], "cool")
        self.assertEqual(kinds(rep, "CPU clocks capped below 85 % of their top clocks"), ["note"])
        self.assertEqual(kinds(rep, "GPU clock capped below 1020 MHz"), ["note"])
        self.assertIn(heatlog.CAPS_NOT_HEAT, text)
        # an overlay line that could not read the status either: no status anywhere, so the caps are judged
        rep, text = judge(runner(body, start=overlay("unknown", -1, "NaN", " unreadable")))
        self.assertEqual(kinds(rep, "GPU clock capped below 1020 MHz"), ["fail"])
        self.assertEqual(rep["verdict"], "hot")

    def test_mem_available_on_the_background_compiles_line_is_read(self):
        compiles = ("[dm] [vk] background pipeline compiles: 1 at once (was 4): MemAvailable 922 MiB, memory maps "
                    "29815 of 65530\n")
        rep, text = judge(runner(compiles + steady(24)))
        self.assertEqual(rep["facts"]["compiles_at_once"], 1)
        self.assertEqual((rep["facts"]["mem_available_first_mib"], rep["facts"]["mem_available_min_mib"]), (922, 922))
        self.assertIn("MemAvailable fell to 922 MiB", text)
        self.assertEqual(rep["verdict"], "warm")

    def test_same_colour_overlay_lines_are_no_change(self):
        build3 = overlay().rstrip("\n") + "; battery 34 C, 70 %, on battery\n"
        rep, text = judge(runner(steady(12) + build3 + build3.replace("34 C", "36 C") + steady(12, 12), start=build3))
        self.assertEqual(kinds(rep, "changed colour"), [])
        rep, text = judge(runner(steady(12) + overlay("yellow", 1, "0.86") + steady(12, 12)))
        self.assertEqual(kinds(rep, "changed colour after the start: yellow at line"), ["note"])

    def test_a_readable_overlay_line_after_an_unreadable_one_is_the_start(self):
        start = overlay("unknown", -1, "NaN", " unreadable") + overlay("red", 2, "0.90")
        rep, text = judge(runner(steady(24), start=start))
        self.assertEqual((rep["start"]["thermal"], rep["start"]["from"]), (2, "overlay"))
        self.assertEqual(rep["verdict"], "hot")
        self.assertEqual(kinds(rep, "changed colour"), [])

    def test_cpu_caps_are_held_against_each_clusters_top_clock(self):
        low = overlay(caps=" 1800/1800 1900/1900")
        rep, text = judge(runner(steady(24, cpu="1800/1800 1900/1900"), start=low))
        self.assertEqual(rep["verdict"], "cool")
        self.assertEqual(kinds(rep, "CPU clocks capped"), [])
        rep, _ = judge(runner(steady(24, cpu="1400/1400 1500/1500"), start=low))      # under 85 % of their tops
        self.assertEqual(kinds(rep, "CPU clocks capped below 85 % of their top clocks"), ["note"])
        rep, _ = judge(runner(steady(24, thermal=-1, headroom="nan", cpu="1400/1400 1500/1500"), start=""))
        self.assertEqual(kinds(rep, "CPU clocks capped below 85 % of their top clocks"), [])   # no tops to hold them to

    def test_a_headroom_that_levelled_off_is_not_forecast(self):
        rise = "".join(pace(150 * (i + 1), headroom=f"{min(0.50 + 0.0025 * i, 0.80):.2f}") for i in range(120))
        flat = steady(120, 120, headroom="0.80")
        rep, text = judge(runner(rise + flat, overlay(headroom="0.50")))
        self.assertEqual(rep["verdict"], "cool")
        self.assertNotIn("reaches 1.0", text)
        self.assertEqual(kinds(rep, "held level over the last 10 minutes"), ["note"])

    def test_one_gpu_rule_with_heat_check(self):
        rep, text = judge(runner(steady(24, gpu="660/1100")))
        self.assertEqual(rep["verdict"], "cool")                                   # 1100 is 92 % of 1200
        self.assertIn("GPU clock cap stayed at 1020 MHz (85 % of 1200 MHz) or more", text)
        rep, text = judge(runner(steady(24, gpu="660/967")))
        self.assertEqual(kinds(rep, "GPU clock capped below 1020 MHz"), ["note"])
        self.assertEqual(rep["verdict"], "cool")
        rep, text = judge(runner(steady(24, thermal=-1, headroom="nan", gpu="660/967"), start=""))
        self.assertEqual(kinds(rep, "GPU clock capped below 1020 MHz"), ["fail"])

    def test_build3_battery_field_counts_at_the_start(self):
        warm = overlay().rstrip("\n") + "; battery 38 C, 81 %, on battery\n"
        rep, text = judge(runner(steady(24), start=warm))
        self.assertEqual((rep["start"]["battery_c"], rep["start"]["charging"]), (38.0, False))
        self.assertEqual(kinds(rep, "The phone was warm at the start"), ["warn"])
        self.assertIn("with the battery at 35 C or less", text)
        plugged = overlay().rstrip("\n") + "; battery 33 C, 81 %, charging or plugged in\n"
        rep, text = judge(runner(steady(24), start=plugged))
        self.assertEqual(kinds(rep, "charging or plugged in at the start"), ["warn"])
        unread = overlay().rstrip("\n") + "; battery ?, 81 %, on battery\n"
        rep, _ = judge(runner(steady(24), start=unread))
        self.assertEqual((rep["start"]["battery_c"], rep["verdict"]), (None, "cool"))

    def test_each_frame_cap_is_judged_on_its_own(self):
        # light scenes at 24 fps under a 30 cap, then at 20 under a 20 cap: the 30-cap half misses
        body = steady(12, fps=24.0, cap=30) + steady(12, 12, fps=20.0, cap=20)
        rep, text = judge(runner(body))
        self.assertIn("Frame rate in light scenes (100 to 1999 draws a frame) at a target of 30 fps: median 24.0 fps over "
                      "12 windows, below the pass mark of 29 fps (target 30 fps; the cap was 30 fps)", text)
        self.assertNotIn("at a target of 20 fps", text)

    def test_one_window_is_singular(self):
        rep, text = judge(runner(steady(1)))
        self.assertIn("over 1 window", text)
        self.assertNotIn("1 windows", text)

    def test_malformed_numbers_do_not_crash(self):
        bad = pace(150).replace("(5.0 s)", "(5.0.1 s)") + pace(300, fps=30.0).replace("30.0 fps", "3.0.0 fps")
        rep, text = judge(runner(bad + steady(4, 2)))
        self.assertEqual(rep["verdict"], "cool")
        self.assertNotIn("nan", text.replace("Banana", ""))

    def test_the_log_limit_is_per_kind_of_pipeline(self):
        g = ("[dm] [vk] graphics pipeline (vertex 0000000000000001 fragment 0000000000000002) took 300 ms "
             "(pipeline cache miss; vertex 1 ms, fragment 76 ms)\n")
        c = "[dm] [vk] compute pipeline 5a8de6310109ef24 took 300 ms (prewarm)\n"
        rep, text = judge(runner(g * 150 + c * 60 + steady(24)))       # 210 lines, neither kind at its 200
        self.assertEqual(rep["compiles"]["logged"], 210)
        self.assertNotIn("so this is a minimum", text)
        rep, text = judge(runner(g * 200 + c * 58 + steady(24)))       # as the 22:23 log: 200 graphics, 58 compute
        self.assertEqual(rep["compiles"]["logged"], 258)
        self.assertIn("so this is a minimum", text)

    def test_two_launches_and_a_torn_gpu_cap(self):
        log = runner(steady(12) + HEAD + pace(1950, gpu="832/12") + steady(11, 13))
        rep, text = judge(log)
        self.assertEqual(kinds(rep, "This log holds 2 launches"), ["note"])
        self.assertEqual(kinds(rep, "not one of this GPU's clock steps (as 832/12"), ["note"])
        self.assertEqual(rep["gpu_cap_mhz"], {"min": 1200, "max": 1200})



class Flaky(Polls):
    """Like Polls, but the poll numbers in 'fail_at' raise as a timed-out adb call does."""

    def __init__(self, outs, fail_at):
        super().__init__(outs)
        self.fail_at = set(fail_at)

    def shell(self, cmd, timeout=None, check=False, label="adb.shell"):
        out = super().shell(cmd, timeout, check, label)
        if len(self.calls) in self.fail_at:
            raise AdbError("adb shell timed out after 40 s")
        return out


class PhoneReviewFixesTest(unittest.TestCase):
    def test_a_cut_off_reading_is_not_ready(self):
        cut = phone(caps=((1785600, 3532800), (1689600, 4473600)), mem_kb=3000000, ac="true", charge_status=2).split("@@CPU")[0]
        r = heat.parse(cut)
        self.assertFalse(r["complete"])
        v = heat.judge(r)
        self.assertFalse(v["ready"])
        self.assertFalse(v["read"])
        self.assertTrue(any("cut off before its end" in f for f in v["fix"]))
        self.assertTrue(heat.render(r, v).startswith("NOT READ: fix this first:"))
        self.assertTrue(any("charging from a wall charger" in f for f in v["fix"]))    # the last section is kept

    def test_caps_with_no_status_read_as_not_read(self):
        r = heat.parse(phone(caps=((1996800, 3532800), (1958400, 4473600))).replace("Thermal Status: 0\n", ""))
        v = heat.judge(r)
        text = heat.render(r, v)
        self.assertTrue(text.startswith("NOT READ: fix this first:"))
        self.assertNotIn("Nothing else reads warm", text)

    def test_each_cluster_is_held_to_its_own_top_clock(self):
        r = heat.parse(phone(caps=((0, 3532800), (1958400, 4473600))))   # only the prime cluster's cap is readable
        v = heat.judge(r)
        self.assertFalse(v["ready"])
        self.assertIn("policy6 1958 of 4473 MHz", " ".join(v["wait"]))
        self.assertTrue(any("policy0: its clock cap or top clock was not readable" in n for n in v["note"]))
        v = heat.judge(heat.parse(phone(caps=((0, 0), (0, 0)))))
        self.assertIn("No CPU cluster's clock cap was readable over adb, so the CPU is not judged.", v["note"])

    def test_charger_states(self):
        full = heat.judge(heat.parse(phone(ac="true", charge_status=5)))
        self.assertFalse(full["ready"])
        self.assertTrue(any("battery full" in f for f in full["fix"]))
        unknown = heat.judge(heat.parse(phone(ac="true", charge_status=1)))
        self.assertTrue(any("charging state is not known" in f for f in unknown["fix"]))
        held = heat.judge(heat.parse(phone(ac="true", charge_status=4)))
        self.assertTrue(held["ready"])
        self.assertTrue(any("not charging" in n for n in held["note"]))
        none = heat.judge(heat.parse(phone(battery_section=False)))
        self.assertIn("The charger state was not read (no battery section in the reading).", none["note"])

    def test_one_adb_timeout_does_not_end_the_wait(self):
        adb = Flaky([phone(status=2), phone()], fail_at=[1])
        now = [0.0]

        def sleep(sec):
            now[0] += sec

        res = heat.wait(adb, max_min=10, every_s=30, sleep=sleep, clock=lambda: now[0])
        self.assertTrue(res["verdict"]["cool"])
        self.assertEqual(len(adb.calls), 2)

    def test_heat_wait_json_is_json_only(self):
        import json
        from unittest import mock
        real_wait, now = heat.wait, [0.0]

        def fast_wait(adb, max_min, **kw):            # a fake clock: no real 30 s sleep between the two polls
            def sleep(sec):
                now[0] += sec
            return real_wait(adb, max_min, sleep=sleep, clock=lambda: now[0], **kw)

        with tempfile.TemporaryDirectory() as tmp, mock.patch.object(cli, "_adb", lambda args: Polls([phone(status=2), phone(skin=28.0)])), \
                mock.patch.object(heat, "wait", fast_wait):
            buf, err = io.StringIO(), io.StringIO()
            with redirect_stdout(buf), redirect_stderr(err):
                rc = cli.main(["--log-dir", os.path.join(tmp, "logs"), "heat", "wait", "--json", "--max-min", "5"])
            self.assertEqual(rc, cli.EXIT_OK)
            self.assertTrue(json.loads(buf.getvalue())["verdict"]["ready"])
            self.assertIn("cooling:", err.getvalue())

    def test_an_empty_reading_exits_as_a_device_problem(self):
        from unittest import mock
        with tempfile.TemporaryDirectory() as tmp, mock.patch.object(cli, "_adb", lambda args: Polls([""])):
            buf, err = io.StringIO(), io.StringIO()
            with redirect_stdout(buf), redirect_stderr(err):
                rc = cli.main(["--log-dir", os.path.join(tmp, "logs"), "heat", "check"])
            self.assertEqual(rc, cli.EXIT_DEVICE)
            self.assertIn("No reading came back from the phone", buf.getvalue())
            self.assertNotIn("firmware", buf.getvalue())

    def test_a_second_heat_check_prints_the_runs_time_per_step(self):
        from unittest import mock
        def with_stats(counts):
            return phone().replace("@@MEM\n", "@@GPUSTATS\n1200 734 160\n" + " ".join(map(str, counts)) + "\n33600\n@@MEM\n")
        with tempfile.TemporaryDirectory() as tmp:
            logs = os.path.join(tmp, "logs")
            outs = []
            for counts in ([100, 100, 100], [100, 700, 400]):
                with mock.patch.object(cli, "_adb", lambda args, c=counts: Polls([with_stats(c)])):
                    buf, err = io.StringIO(), io.StringIO()
                    with redirect_stdout(buf), redirect_stderr(err):
                        cli.main(["--log-dir", logs, "heat", "check"])
                    outs.append(buf.getvalue())
            self.assertNotIn("GPU busy time per step", outs[0])          # no earlier check to compare with
            self.assertIn("734 MHz 66.7 %, 160 MHz 33.3 %", outs[1])

    def test_heat_check_starts_test_sessions_at_0_55_by_default(self):
        # chain C5.29: runs A and A2 passed 0.70 and reached severe about 3 and 5 minutes after the save load
        from unittest import mock
        with tempfile.TemporaryDirectory() as tmp:
            outs = []
            for argv in (["heat", "check"], ["heat", "check", "--headroom", "0.70"]):
                with mock.patch.object(cli, "_adb", lambda args: Polls([phone()])):     # headroom about 0.57
                    buf, err = io.StringIO(), io.StringIO()
                    with redirect_stdout(buf), redirect_stderr(err):
                        rc = cli.main(["--log-dir", os.path.join(tmp, "logs")] + argv)
                    outs.append((rc, buf.getvalue()))
            self.assertEqual(outs[0][0], cli.EXIT_FAIL)
            self.assertIn("NOT YET", outs[0][1])
            self.assertEqual(outs[1][0], cli.EXIT_OK)

    def test_headroom_is_judged_as_printed(self):
        # 34.1 C against a SEVERE threshold of 43 C: 0.703, printed and judged as 0.70
        r = heat.parse(phone(skin=34.1))
        v = heat.judge(r)
        self.assertEqual(round(r["headroom"], 2), 0.70)
        self.assertTrue(v["ready"])


# ── 4 December 2026: the GPU's heat level over adb, and swap after a restart ─────────

DENIED = ("cat: /sys/class/kgsl/kgsl-3d0/gpuclk: Permission denied",
          "cat: /sys/class/kgsl/kgsl-3d0/max_gpuclk: Permission denied")


class GpuLevelAndSwapTest(unittest.TestCase):
    # The build-5 branch's cases (4 Dec 2026), merged on 5 Dec onto the kit's one reader of the two files
    # (thermal.parse_sysfs_values, which f7 doctor uses too). No model is given, so a level stays a level.
    def test_heat_level_is_judged_when_the_clock_is_not_readable(self):
        r = heat.parse(phone(gpu=DENIED, gpu_levels=("0", "0")))
        self.assertEqual((r["gpu_cap_mhz"], r["gpu_heat_level"], r["gpu_user_level"]), (None, 0, 0))
        v = heat.judge(r)
        self.assertTrue(v["ready"])
        self.assertTrue(any("GPU heat cap at level 0" in x for x in v["ok"]))
        r = heat.parse(phone(gpu=DENIED, gpu_levels=("4", "0")))
        v = heat.judge(r)
        self.assertFalse(v["ready"])
        self.assertTrue(v["clocks_only"])
        self.assertTrue(any("heat cap is at level 4" in x for x in v["wait"]))

    def test_user_cap_is_noted_and_an_unreadable_level_changes_nothing(self):
        v = heat.judge(heat.parse(phone(gpu=DENIED, gpu_levels=("0", "2"))))
        self.assertTrue(any("user cap holds the GPU at level 2" in x for x in v["note"]))
        r = heat.parse(phone(gpu=DENIED,
                             gpu_levels=("cat: /sys/class/kgsl/kgsl-3d0/thermal_pwrlevel: Permission denied",)))
        self.assertIsNone(r["gpu_heat_level"])
        self.assertTrue(any("not readable over adb" in x for x in heat.judge(r)["note"]))

    def test_a_cap_that_is_readable_still_wins(self):
        r = heat.parse(phone(gpu=(160000000, 1200000000), gpu_levels=("3", "0")))
        v = heat.judge(r)
        self.assertTrue(v["ready"])
        self.assertFalse(any("heat cap is at level" in x for x in v["wait"]))

    def test_swap_after_a_restart_sends_the_owner_to_close_apps(self):
        total = 20971520
        closed = heat.judge(heat.parse(phone(swap_free_kb=total - 3610 * 1024)))   # 4 Dec, the other apps closed
        self.assertFalse(any("compressed swap" in x for x in closed["fix"]))
        busy = heat.judge(heat.parse(phone(swap_free_kb=total - 4706 * 1024)))     # 4 Dec, right after a restart
        msg = [x for x in busy["fix"] if "compressed swap" in x]
        self.assertEqual(len(msg), 1)
        self.assertIn("A restart does not keep it down", msg[0])
        self.assertIn("Close the other apps", msg[0])


# ── 8 December 2026: one start mark in heat log's advice (chain D5.192, C5.29) ─────────

class HeatLogAdviceTest(unittest.TestCase):
    """`heat log` advised a start at headroom 0.70 while `heat check` wants 0.55 (chain D5.192, C5.29): its advice now
    comes from the constant heat check uses, heatlog.START_TEST_HEADROOM. The mark it judges a log's start warm by,
    START_OK_HEADROOM (0.70), is one of the four marks C5.27 weighs, and is left as it was."""

    def test_warm_start_advises_the_test_mark(self):
        rep, text = judge(runner(steady(24, headroom="0.75"), overlay(headroom="0.75")))
        self.assertEqual(rep["verdict"], "warm")
        self.assertIn("Start at headroom 0.55 or less for a fair run.", text)
        self.assertNotIn("0.70 or less", text)
        # the warm status line names thermal status 0 and the same mark
        rep, text = judge(runner(steady(24, thermal=1, headroom="0.75"), overlay(status=1, headroom="0.75")))
        self.assertIn("Start at thermal status 0 and headroom 0.55 or less", text)
        self.assertNotIn("0.70 or less", text)

    def test_hot_start_next_step_advises_the_test_mark(self):
        rep, text = judge(runner(steady(24, thermal=2, headroom="0.92"), overlay(status=2, headroom="0.92")))
        self.assertEqual(rep["verdict"], "hot")
        self.assertIn("a headroom of 0.55 or less", text)
        self.assertNotIn("0.70 or less", text)

    def test_advice_follows_heat_checks_constant(self):
        # one mark: change heat check's constant and heat log's advice moves with it
        from unittest import mock
        self.assertEqual(cli.build_parser().parse_args(["heat", "check"]).headroom, heatlog.START_TEST_HEADROOM)
        with mock.patch.object(heatlog, "START_TEST_HEADROOM", 0.5):
            _, warm = judge(runner(steady(24, headroom="0.75"), overlay(headroom="0.75")))
            _, hot = judge(runner(steady(24, thermal=2, headroom="0.92"), overlay(status=2, headroom="0.92")))
        self.assertIn("Start at headroom 0.50 or less", warm)
        self.assertIn("a headroom of 0.50 or less", hot)

    def test_the_warm_mark_is_unchanged(self):
        # 0.60 and 0.70 are still a cool start by the log (C5.27's decision, not this change); 0.71 is warm
        for h, verdict in (("0.60", "cool"), ("0.70", "cool"), ("0.71", "warm")):
            rep, _ = judge(runner(steady(24, headroom=h), overlay(headroom=h)))
            self.assertEqual(rep["verdict"], verdict, h)
        self.assertEqual(heatlog.START_OK_HEADROOM, 0.70)


if __name__ == "__main__":
    unittest.main()
