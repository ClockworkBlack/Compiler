"""Reads a Banana Native (nxnative) runner log, the file from the game's Share log, and judges the
session's heat: was the phone cool at the start, in how many five-second windows its clocks were cut,
whether it was warming, and which of the runner's own settings were adding heat.

The verdict is about heat only, and heat is read from the thermal status and the headroom. The clock caps
are reported beside the game's load but not counted as heat when the log has a thermal status: Samsung's
limiter caps the app by its load as well as by heat (run E, 4 Dec 2026). Only a log with no thermal status
is judged by its caps.
  HOT      the session measured a hot phone, so its numbers do not show what the game can do
  WARM     the phone was partly throttled or was warming, or the runner added heat of its own (the GPU clock
           held at its top in every scene, long compiles beside the game, short memory): read the numbers with care
  COOL     nothing in the log shows throttling
  NO-DATA  the log has no thermal reading
A frame rate below its pass mark is reported as [SLOW]. It never changes the heat verdict.

The lines it reads are written by the runner itself:
  [nxlaunch] [overlay] throttle red: thermal status 4, headroom 1.16, CPU caps (MHz) 960/3532 1017/4473
  [dm] [vk] pace up to frame 140 (5.0 s): interval 2 100 %; 27.7 fps; GPU busy p50/p90 0.4/0.5 ms, ...;
      window 30 fps, panel 120.63 Hz; thermal 4, headroom 1.13; CPU MHz 960/960 1017/1017; GPU MHz 160/160
In the overlay line a CPU pair is cap/top clock; in a pace line a CPU or GPU pair is clock now/cap.
The runner prints 0 for a cap it cannot read, -1 for a thermal status it cannot read and nan for a
headroom the phone does not give. None of the three is taken as a reading.
"""

from __future__ import annotations

import re
from collections import Counter
from typing import Dict, List, Optional

from .thermal import DEGREES_BETWEEN_ZERO_AND_ONE, status_name

# Start rules. Headroom 1.0 is Android's SEVERE skin threshold and one unit is 30 degrees, so 0.70 is
# 9 degrees under it. The runner's own overlay turns yellow at 0.85 and red at 1.0.
START_OK_STATUS = 0          # thermal status "none"
START_OK_HEADROOM = 0.70
# The mark a test session starts from (chain C5.29, 5 Dec 2026): runs A and A2 passed the 0.70 mark (a skin of 35-36 C)
# and still reached moderate within a minute of the save load and severe about 3 and 5 minutes after it; 0.55 is about
# 31.5 C. `heat check` and `heat wait` use it by default, and `heat log` advises it (since 8 Dec 2026); a runner log is
# still judged warm only past START_OK_HEADROOM (one of the four marks chain C5.27 weighs).
START_TEST_HEADROOM = 0.55
START_HOT_STATUS = 2         # "moderate": the runner's overlay is red from here
START_HOT_HEADROOM = 0.85
START_OK_BATTERY_C = 35.0    # the battery at the start (heat check's rule; the overlay's battery field from F7 build 3)
SEVERE_STATUS = 3            # "severe": one window at this status or worse makes the session hot
HEADROOM_SEVERE = 1.0        # where severe throttling starts
HEADROOM_PASS = 0.90         # about where the moderate step begins on a Galaxy S25 Ultra's thresholds
CAP_FREE = 0.85              # a cluster capped below 85 % of its top clock is throttled (overlay: yellow)
CAP_HARD = 0.65              # below 65 %: heavily throttled (overlay: red)
# The Adreno 830's clock steps in Samsung's kernel source for this chip. The Fold 7's log of the morning of
# 1 Dec 2026 read 1200 MHz as play began, so 1200 is this phone's top step.
GPU_STEPS_MHZ = {"Adreno (TM) 830": (160, 222, 342, 389, 443, 525, 607, 660, 734, 832, 900, 967, 1050, 1100, 1200)}
GPU_TOP_MHZ = {"Adreno (TM) 830": 1200}
# Phones whose GPU step table the kit knows, by ro.product.model prefix. Every cap the Fold 7 has logged is a step
# of the table above (chain L11.26) [inferred]. Another phone with this chip can have another table (a Galaxy S25
# Edge reported a 461 MHz step at thermal_pwrlevel 11 [report]), so there a KGSL level stays a level, not MHz.
GPU_BY_MODEL = (("SM-F966", "Adreno (TM) 830"),)


def gpu_steps_for_model(model: Optional[str]):
    """The GPU's clock steps (MHz, low to high) for a phone the kit knows by its model, else None."""
    for prefix, gpu in GPU_BY_MODEL:
        if model and model.startswith(prefix):
            return GPU_STEPS_MHZ[gpu]
    return None


def gpu_level_mhz(level: Optional[int], steps) -> Optional[int]:
    """The clock of a KGSL power level (thermal_pwrlevel, max_pwrlevel). KGSL counts its levels from the top clock
    down: level 0 is the highest step, the last the lowest."""
    if level is None or not steps or not 0 <= level < len(steps):
        return None
    return sorted(steps, reverse=True)[level]


# Kinds of scene by draws a frame, as the first Fold 7 session was read: under 100 is a menu or a movie,
# under 2,000 a light scene (target 30 fps), 2,000 or more an open scene (target 20 fps). Corrected 5 Dec 2026
# (chain-inbox/2026-12-04-fold7-runs/open.md, RO7): the split was 1,000, but Link's house draws about 1,025-1,055
# a frame and the porch facing the village about 3,100-3,250; the six stored logs have almost nothing from
# 1,500 to 2,000.
MENU_DRAWS, HEAVY_DRAWS = 100, 2000
# The kit once took 1,996 / 1,958 MHz as Samsung's fixed CPU ceiling for the app, so that a pair at or above it
# was not heat and one below it was. Run E (4 Dec 2026) rejects that: in Link's house, at thermal status 0, the
# caps moved every 5 s between 1,996 / 1,958 and 2,745 / 2,649 MHz and the GPU cap fell to 832 MHz; on the
# porch, at status 2, the caps sat at the top clocks (3,532 / 4,473 and 1,200) under a heavier load. The caps
# follow the app's load as well as heat (the grading of 4 Dec, 03, P1; mechanism open), so they are reported,
# not judged, wherever the log has a thermal status.
CAPS_NOT_HEAT = ("Reported, not judged: Samsung caps the app by its load as well as by heat (run E, 4 Dec 2026), "
                 "so heat is read from the thermal status and the headroom.")
TARGET_LIGHT_FPS, TARGET_HEAVY_FPS = 30.0, 20.0
# Pass marks: a kind of scene misses when its median frame rate is below the mark of its target. A window's
# target is the lower of its kind's target and the frame rate cap in its pace line.
PASS_FPS = {30: 29.0, 20: 19.5}
PASS_SHARE = 0.97            # any other target: 97 % of it
MIN_CLASS_WINDOWS = 3        # fewer windows of one kind are too few to judge
RATE_RECENT_S = 600          # the headroom's rate and forecast are fitted on the last ten minutes of a longer log
MEM_LOW_MIB = 2048           # MemAvailable below this: memory was short
OWN_SWAP_HIGH_MIB = 1024     # this much of the game's own memory in compressed swap: memory was short
COMPILE_WARN_S = 30          # logged compile time from which the compiles count as heat
PREWARM_CPU_SHARE = 20       # per cent of the app's CPU time in the compile thread from which they count as heat
SLOW_COMPILE_LOG_LIMIT = 200  # the runner logs only the first 200 slow graphics and 200 slow compute pipelines of a run
BATTERY_STALE_S = 10        # a battery reading older than this on a pace line is not used (patch 0016 marks it "N s old")
HEAT_RISE = 0.02             # a headroom rise this large across a GPU cap cut counts as heat (it is printed to 0.01)
LOW_BATTERY_PCT = 15         # at or below this level a cut may be the battery's own limit [inferred]
RATE_MIN_S = 120             # a headroom rate is fitted only over this many seconds of windows or more
RATE_MIN_CHANGE = 0.03       # and only when the headroom moved this far (it is printed to 0.01)
RATE_FLAT = 0.005            # a minute: a slower change is not called warming or cooling
FORECAST_MIN_S = 300         # a fit this long may warn that 1.0 is near
FORECAST_WARN_MIN = 30       # when it gets there in under this many minutes
FOLD7_SCREENS = {"1080x2520": "cover screen (folded)", "2520x1080": "cover screen (folded)",
                 "1968x2184": "main screen (unfolded)", "2184x1968": "main screen (unfolded)"}

_PACE_MARK = "[vk] pace up to frame"
_PACE_COST_MARK = "[vk] pace cost up to frame"
_OVERLAY_MARK = "[overlay] throttle"
_PACE = re.compile(r"\[vk\] pace up to frame (\d+) \((\d+(?:\.\d+)?) s\):(.*)")
# The line after each pace line, for the same frame: where the replay thread's recording time went, and each
# thread's time on a core (from /proc schedstat). "recording 84.1 ms = draws 15.5 + ... + submission start 10.6
# (waiting for a command buffer slot's GPU work 0.1, ...) + commit 43.1 (encoder drain 41.1, ...) + ...;
# replay thread on a core 43.5 ms, ...; encoder on a core 61.1 ms, ...; encoder calls ms (count): ...,
# passes 34.09 (1827), ...". A log's first one reads "replay thread from the next line; encoder from the next line".
_PACE_COST = re.compile(r"\[vk\] pace cost up to frame (\d+), a frame: (.*)")
# The runner prints the headroom with two decimals (%.2f), or nan.
_HEADROOM = r"(-?\d+\.\d\d(?!\d)|-?nan|NaN)"
# From F7 build 3 the line ends "; battery 38 C, 81 %, on battery" ("?" for a temperature not read)
_OVERLAY = re.compile(r"\[overlay\] throttle (\w+): thermal status (-?\d+), headroom " + _HEADROOM
                      + r"(?:, CPU caps \(MHz\) ([\d/ ]+))?"
                      + r"(?:; battery (?:(-?\d+) C|\?), (-?\d+) %, (charging or plugged in|on battery))?")
# Banana Native F7 patch 0016: the pace line ends "; battery 78 % discharging, unplugged, current_now -523000, 3870 mV,
# 31.4 C", with " (12 s old)" when the launcher's reading is stale; current_now is raw (sign and unit unverified, chain D7.37)
_BATTERY = re.compile(r"; battery (-?\d+) % ([a-z ]+?|status -?\d+), (unplugged|AC|USB|wireless|dock|plugged -?\d+), "
                      r"current_now (-?\d+|unknown), (-?\d+|unknown) mV, (-?\d+(?:\.\d+)?|unknown) C(?: \((\d+) s old\))?")
_LONGFRAME = re.compile(r"\[longframe\] frame (\d+) \((\d+(?:\.\d+)?) s\) whole frame (\d+(?:\.\d+)?) ms")
# Every slow-compile form: "took N ms (prewarm) (pipeline cache miss", "took N ms (pipeline cache miss" (made while
# drawing), "took N ms in the background (asynchronous) ...", "compute pipeline <key> took N ms (prewarm)". The
# "long compile: ... took 1.2 s" lines are a summary of the same work and are not counted.
_HOLD = re.compile(r"frame step: hold (\d+) → (\d+) vsyncs at present \d+(?: \(([^)]*)\))?")
_PIPE = re.compile(r"\[vk\] (graphics|compute|mesh) pipeline (?:\(.*?\)|[0-9a-f]+) took (\d+) ms( in the background)?"
                   r"(?: \((?!pipeline cache)([\w ]+)\))?(?: \(pipeline cache (hit|miss))?")
# The prewarm's end line, after "[vk] prewarm:": "N of M pipeline keys in X s on T threads: A made, B already there,
# C dropped (...); ...; K left out (...)". N omits the K keys left out, so a finished warm-up can end below M.
_PREWARM_END = re.compile(r"(\d+) of (\d+) pipeline keys in (\d+(?:\.\d+)?) s on (\d+) threads: (\d+) made, "
                          r"(\d+) already there, (\d+) dropped")
_NUM =r"(-?\d+(?:\.\d+)?|nan|NaN)"
_PAIR = re.compile(r"(?<![\d/])(\d+)/(\d+)(?![\d/])")      # a whole "a/b" pair, not a piece of one


def _f(s: Optional[str]) -> Optional[float]:
    if s is None:
        return None
    try:
        v = float(s)
    except ValueError:
        return None
    return None if v != v else v


def _pairs(s: Optional[str]) -> List[List[int]]:
    return [[int(a), int(b)] for a, b in _PAIR.findall(s or "")]


def _find(pattern: str, text: str, group: int = 1) -> Optional[str]:
    m = re.search(pattern, text)
    return m.group(group) if m else None


def _cap_fps(rest: str) -> Optional[float]:
    """The frame rate cap of one window: "window N fps" when the runner knew it, else 60 divided by the
    present interval most frames had (the interval counts 60 Hz refreshes), else unknown."""
    window = _f(_find(r"window (\d+) fps", rest))
    if window:
        return window
    shares = re.findall(r"(\d+) (\d+) %", _find(r"interval ([^;]*);", rest) or "")
    if shares:
        interval = int(max(shares, key=lambda x: int(x[1]))[0])
        if interval > 0:
            return round(60.0 / interval, 1)
    return None


def _battery(rest: str) -> Optional[Dict]:
    m = _BATTERY.search(rest)
    if not m:
        return None
    num = lambda v: None if v == "unknown" else int(v)
    return {"level": int(m.group(1)), "status": m.group(2), "plugged": m.group(3), "current_now": num(m.group(4)),
            "voltage_mv": num(m.group(5)), "temp_c": None if m.group(6) == "unknown" else float(m.group(6)),
            "age_s": int(m.group(7)) if m.group(7) else 0}


def _quantile(vals: List[float], q: float) -> float:
    """The nearest-rank quantile (q between 0 and 1) of a non-empty list."""
    v = sorted(vals)
    return v[min(len(v) - 1, max(0, int(-(-q * len(v) // 1)) - 1))]


def cap_causes(pace: List[Dict]) -> Optional[Dict]:
    """Each fall of the GPU cap between two pace lines that both carry the battery (patch 0016), sorted by what moved
    with it. The current rises with the clock, so the two are never read as a correlation over the session; each cut
    is judged by what changed across it:

    - heat: the headroom rose by HEAT_RISE or more, or the thermal status rose;
    - current: the headroom held or fell, with the battery current (its magnitude, so sign and unit do not matter)
      above the session's 75th percentile, or the battery at LOW_BATTERY_PCT or less;
    - both: heat and such a current or a low battery at once;
    - charger: the battery's status or plug changed across the cut (charging heats the battery and can change limits);
    - unclear: none of these.
    """
    rows = [r for r in pace if r["battery"] and r["battery"]["age_s"] <= BATTERY_STALE_S
            and r["gpu_mhz"] and r["gpu_mhz"][1]]
    if len(rows) < 2:
        return None
    mags = [abs(r["battery"]["current_now"]) for r in rows if r["battery"]["current_now"] is not None]
    q75 = _quantile(mags, 0.75) if len(mags) >= 4 else None
    drops, rises = [], 0
    for prev, cur in zip(rows, rows[1:]):
        if cur["gpu_mhz"][1] > prev["gpu_mhz"][1]:
            rises += 1
        if cur["gpu_mhz"][1] >= prev["gpu_mhz"][1]:
            continue
        pb, cb = prev["battery"], cur["battery"]
        dh = (cur["headroom"] - prev["headroom"]) if cur["headroom"] is not None and prev["headroom"] is not None else None
        status_up = prev["thermal"] >= 0 and cur["thermal"] > prev["thermal"]
        amps = [abs(b["current_now"]) for b in (pb, cb) if b["current_now"] is not None]
        high = q75 is not None and bool(amps) and max(amps) > q75
        low = cb["level"] <= LOW_BATTERY_PCT
        heat = status_up or (dh is not None and dh >= HEAT_RISE)
        if (pb["status"], pb["plugged"]) != (cb["status"], cb["plugged"]):
            kind = "charger"
        elif heat and (high or low):
            kind = "both"
        elif heat:
            kind = "heat"
        elif (high or low) and (dh is None or dh < HEAT_RISE):
            kind = "current"
        else:
            kind = "unclear"
        drops.append({"line": cur["line"], "at_s": cur["at_s"], "from_mhz": prev["gpu_mhz"][1], "to_mhz": cur["gpu_mhz"][1],
                      "kind": kind, "headroom_change": None if dh is None else round(dh, 2), "status_rose": status_up,
                      "current_now": cb["current_now"], "level": cb["level"]})
    med = _median([float(m) for m in mags]) if mags else None
    neg = sum(1 for r in rows if (r["battery"]["current_now"] or 0) < 0)
    return {"rows": len(rows), "drops": drops, "rises": rises, "current_q75": q75, "current_median_abs": med,
            "negative_share": round(neg / len(rows), 2),
            # a phone at play draws about 0.3 to 3 A: hundreds of thousands are microamperes, hundreds to thousands
            # milliamperes [inferred]; the unit is not checked on the Fold 7 (chain D7.37)
            "unit_guess": None if not med else "µA" if med >= 20000 else "mA" if med >= 20 else None,
            "levels": [rows[0]["battery"]["level"], rows[-1]["battery"]["level"]],
            "chargers": sorted({f"{r['battery']['status']}, {r['battery']['plugged']}" for r in rows})}


def pass_mark(target: float) -> float:
    """The frame rate a kind of scene must reach to pass at this target."""
    return PASS_FPS.get(target, round(PASS_SHARE * target, 1))


def decode(raw: bytes) -> str:
    """A log's text: UTF-8, or UTF-16/32 by its byte-order mark (some editors and share targets save so)."""
    enc = next((e for bom, e in ((b"\xff\xfe\x00\x00", "utf-32"), (b"\x00\x00\xfe\xff", "utf-32"),
                                  (b"\xff\xfe", "utf-16"), (b"\xfe\xff", "utf-16")) if raw.startswith(bom)), "utf-8")
    return raw.decode(enc, errors="replace")


def own_steps(holds: List[Dict]) -> List[Dict]:
    """The frame step's step-downs the game took by itself: a `frame step: hold A → B` line that raised the hold
    (B > A: fewer frames a second) for any reason but a change of the frame rate cap. A floor verdict counts such a
    step as a failed minute (FPS 07, section 3, gaps 7 and 9)."""
    return [h for h in holds if h["to"] > h["from"] and not h["why"].startswith("the cap changed")]


def parse(text: str) -> Dict:
    """Everything the heat verdict needs from one log."""
    out: Dict = {"pace": [], "overlay": [], "pipelines": [], "facts": {}, "lines": 0, "runner_log": False}
    facts = out["facts"]
    clock = None                     # seconds since start, from the newest [longframe] line
    lines = text.splitlines()
    # A log cut off inside its last line: that line has no newline after it and may hold half a number.
    cut = bool(text) and not text.endswith(("\n", "\r"))
    for n, line in enumerate(lines, 1):
        out["lines"] = n
        if "[nxlaunch]" in line or "[dm]" in line:
            out["runner_log"] = True
        # (a line cut in its last number looks whole, "GPU MHz 660/12" for 660/1200, so no such line is read)
        if cut and n == len(lines) and (_PACE_MARK in line or _PACE_COST_MARK in line or _OVERLAY_MARK in line):
            facts["cut_line"] = n
            continue
        m = _LONGFRAME.search(line)
        if m:
            clock = float(m.group(2))
            facts.setdefault("first_frame_s", clock)
            facts["last_frame_s"] = clock
            continue
        m = _PACE.search(line)
        if m:
            rest = m.group(3)
            gpu = re.search(r"GPU MHz (\d+)/(\d+)(?![\d/])", rest)
            row = {
                "line": n, "frame": int(m.group(1)), "window_s": float(m.group(2)), "at_s": clock,
                "fps": _f(_find(r";\s*" + _NUM + r" fps", rest)),
                "gpu_busy_p50_ms": _f(_find(r"GPU busy p50/p90 " + _NUM, rest)),
                "gpu_busy_p90_ms": _f(_find(r"GPU busy p50/p90 [^/]+/" + _NUM, rest)),
                "span_p50_ms": _f(_find(r"recording start to GPU end p50/p90 " + _NUM, rest)),
                "span_p90_ms": _f(_find(r"recording start to GPU end p50/p90 [^/]+/" + _NUM, rest)),
                "recording_ms": _f(_find(r"replay recording " + _NUM + r" ms", rest)),
                "recording_cpu_ms": _f(_find(r"\(its CPU " + _NUM + r"\)", rest)),
                "draws": int(_find(r"(\d+) draws", rest) or 0),
                "floor": (_find(r"GPU clock floor ([^;]*)", rest) or "").strip(),
                "window_fps": _f(_find(r"window " + _NUM + r" fps", rest)),
                "cap_fps": _cap_fps(rest),
                "panel_hz": _f(_find(r"panel " + _NUM + r" Hz", rest)),
                "thermal": int(_find(r"thermal (-?\d+)", rest) or -1),          # below 0: no reading
                "headroom": _f(_find(r"headroom " + _HEADROOM, rest)),          # None: no reading
                # [now, cap] per cluster; a cap of 0 was not readable, so that pair is dropped
                "cpu_mhz": [p for p in _pairs(_find(r"CPU MHz ([\d/ ]+)", rest)) if p[1] > 0],
                # [now, cap]; the cap is None when the runner printed 0 for it
                "gpu_mhz": [int(gpu.group(1)), int(gpu.group(2)) or None] if gpu else None,
                # From the pace cost line that follows (None where the log has none). The replay's recording
                # (recording_ms) is the host's frame: its own work (recording_cpu_ms) plus its waits, of which
                # drain_ms is the wait for the encoder thread and slot_wait_ms the wait for the GPU. The encoder
                # runs on its own thread: encoder_core_ms, of which passes_ms went to pass calls (begin, end and
                # clear: vka_enc.c groups them). passes counts those calls, about two a render pass: not render passes.
                "slot_wait_ms": None, "drain_ms": None, "replay_core_ms": None, "encoder_core_ms": None,
                "passes_ms": None, "passes": None,
                "battery": _battery(rest),                                       # None: no battery field (before patch 0016)
            }
            out["pace"].append(row)
            continue
        m = _PACE_COST.search(line)
        if m:
            row = out["pace"][-1] if out["pace"] else None
            if row is not None and row["frame"] == int(m.group(1)):     # the cost of that same pace window
                rest = m.group(2)
                passes = re.search(r"\bpasses " + _NUM + r" \((\d+)\)", rest)
                row.update({
                    "slot_wait_ms": _f(_find(r"waiting for a command buffer slot's GPU work " + _NUM, rest)),
                    "drain_ms": _f(_find(r"encoder drain " + _NUM, rest)),
                    "replay_core_ms": _f(_find(r"replay thread on a core " + _NUM + r" ms", rest)),
                    "encoder_core_ms": _f(_find(r"encoder on a core " + _NUM + r" ms", rest)),
                    "passes_ms": _f(passes.group(1)) if passes else None,
                    "passes": int(passes.group(2)) if passes else None,
                })
            continue
        m = _OVERLAY.search(line)
        if m:
            out["overlay"].append({"line": n, "colour": m.group(1), "thermal": int(m.group(2)),
                                   "headroom": _f(m.group(3)),
                                   # [cap, top]; a 0 on either side was not readable
                                   "cpu_caps": [p for p in _pairs(m.group(4)) if p[0] > 0 and p[1] > 0],
                                   # the battery field (F7 build 3 and later): None where the line has none
                                   "battery_c": _f(m.group(5)), "battery_level": int(m.group(6)) if m.group(6) else None,
                                   "charging": (m.group(7) == "charging or plugged in") if m.group(7) else None})
            continue
        m = _PIPE.search(line)
        if m:
            by = (m.group(4) or "").strip() or ("asynchronous" if m.group(3) else "while drawing")
            out["pipelines"].append({"line": n, "kind": m.group(1), "ms": int(m.group(2)), "by": by,
                                     "cache": m.group(5), "at_s": clock})
            continue
        m = _HOLD.search(line)
        if m:   # [nvn] frame step: hold 2 → 3 vsyncs at present N (the cap changed; …): the frames each image is held
            a_, b_, why = int(m.group(1)), int(m.group(2)), (m.group(3) or "").split(";")[0].strip()
            out.setdefault("holds", []).append({"line": n, "from": a_, "to": b_, "why": why, "at_s": clock})
            continue
        if "[vk] automatic settings: " in line:   # Banana Native F7 build 4 (patch 0015): Settings › Display › Automatic settings
            rest = line.split("[vk] automatic settings: ", 1)[1]
            if rest.startswith("on ("):
                facts["auto_on"] = True
            elif not rest.startswith("off ("):
                facts["auto_changes"] = facts.get("auto_changes", 0) + 1
                facts.setdefault("auto_first_at_s", clock)
            continue
        if "[nxlaunch] device " in line:
            facts["launches"] = facts.get("launches", 0) + 1
            facts.setdefault("device", line.split("[nxlaunch] device ", 1)[1].split(";")[0].strip())
        elif "[nxlaunch] build " in line and "build" not in facts:
            facts["build"] = line.split("[nxlaunch] build ", 1)[1].strip()
        elif "[readiness]" in line:
            g = _find(r"(Adreno \(TM\) \d+|Mali-[\w-]+|Xclipse \d+)", line)
            if g:
                facts["gpu"] = g
        elif "GPU clock floor through KGSL: the queue's kernel context" in line:
            facts["floor_kgsl"] = True
            facts["floor_host_dcvs"] = "host DCVS" in line
            facts["floor_default_off"] = "so off unless" in line                    # upstream PR #710, F7 build 5 and later
            facts["floor_keep_gpu_up"] = "on with Keep GPU clock up" in line        # the same, with Keep GPU clock up on
            facts["floor_follows"] = "the floor follows the frame" in line          # F7 build 3 and later, by default
            facts["floor_not_following"] = "the floor does not follow the frame" in line   # build 3, set to fixed
        elif "GPU clock floor (VK_QCOM_queue_perf_hint):" in line:
            facts["queue_hint"] = "available" in line
        elif re.search(r"GPU clock floor(?: \(KGSL\))?: \d+ %", line) and "floor_first" not in facts:
            facts["floor_first"] = line.split("[vk] ", 1)[-1].strip()
        elif "[vk] prewarm:" in line:
            # v0.3.54 vka_pso.c writes four kinds: the start line, the end line when the last thread finishes, an
            # "off" line, and "record of ... dropped" lines; only the start line sets the keys and the threads
            rest = line.split("[vk] prewarm:", 1)[1].strip()
            m = _PREWARM_END.match(rest)
            if m:
                facts["prewarm_end"] = {"line": n, "done": int(m.group(1)), "of": int(m.group(2)),
                                        "s": float(m.group(3)), "threads": int(m.group(4)), "made": int(m.group(5)),
                                        "had": int(m.group(6)), "dropped": int(m.group(7)),
                                        "left_out": int(_find(r"; (\d+) left out", rest) or 0)}
            elif re.match(r"\d+ pipeline keys of earlier runs", rest):
                facts["prewarm_keys"] = int(_find(r"^(\d+) pipeline keys", rest) or 0)
                facts["prewarm_threads"] = int(_find(r"on (\d+) background threads", rest) or 0)
            elif rest.startswith("off ("):
                facts["prewarm_off"] = {"why": _find(r"^off \((.*)\): \d+ keys not made ahead", rest) or "",
                                        "keys": int(_find(r"(\d+) keys not made ahead", rest) or 0)}
        elif "background pipeline compiles:" in line:
            n_once = _find(r"background pipeline compiles: (\d+) at once", line)
            if n_once:
                facts.setdefault("compiles_at_once_first", int(n_once))
                facts["compiles_at_once"] = int(n_once)
                facts["compiles_at_once_max"] = max(facts.get("compiles_at_once_max", 0), int(n_once))
            _mem_available(line, facts)          # "... (was 4): MemAvailable 922 MiB, memory maps ..."
        elif "pipelines made this run" in line:
            facts["pipelines_made"] = max(facts.get("pipelines_made", 0), int(_find(r"\((\d+) pipelines made this run\)", line) or 0))
        elif "[vk] swapchain " in line:
            size = _find(r"swapchain (\d+x\d+)", line)
            sizes = facts.setdefault("swapchains", [])
            if size and (not sizes or sizes[-1] != size):
                sizes.append(size)
        elif "[lifecycle] background: threads' CPU since the process started" in line:
            facts["cpu_s"] = _f(_find(r"since the process started ([\d.]+) s", line))
            facts["cpu_at_s"] = clock
            facts["busiest"] = re.findall(r"'([^']+)' ([\d.]+) s", line)[:6]
        elif "[nxlaunch] [nxlaunch] settings:" in line:
            facts["settings"] = line.split("settings:", 1)[1].strip()
        elif "[nxlaunch] env DM_" in line:
            k, _, v = line.split("[nxlaunch] env ", 1)[1].partition("=")
            if "/" not in v:                     # switches only: path values name folders on the phone
                facts.setdefault("env", {})[k.strip()] = v.strip()
        elif "MemAvailable" in line or "[mem] rss:" in line:
            _mem_available(line, facts)
            v = _find(r"rss: total \d+ MiB \(pss \d+, in swap (\d+)\)", line)
            if v:
                facts["own_swap_max_mib"] = max(facts.get("own_swap_max_mib", 0), int(v))
            m = re.search(r"swap in use (\d+) of (\d+) MiB", line)
            if m:
                facts.setdefault("swap_first_mib", int(m.group(1)))
                facts["swap_last_mib"] = int(m.group(1))
                facts["swap_size_mib"] = int(m.group(2))
        elif "stopped by the user" in line:
            facts["ended"] = "stopped by the user"
        elif "CRASH sig=" in line or "GPU hang" in line:
            facts["ended"] = line.strip()[:160]
    t = facts.get("first_frame_s") or 0.0     # a pace window ends 'window_s' after the one before it
    for row in out["pace"]:
        t += row["window_s"]
        row["at_s"] = round(t, 2)
    if out["pace"]:
        facts["length_s"] = out["pace"][-1]["at_s"]
    return out


def _mem_available(line: str, facts: Dict) -> None:
    """MemAvailable, where a line gives it: the [mem] lines and the background compiles line."""
    v = _find(r"MemAvailable (\d+)(?: of \d+)? MiB", line)
    if v:
        facts.setdefault("mem_available_first_mib", int(v))
        facts["mem_available_min_mib"] = min(facts.get("mem_available_min_mib", 10 ** 9), int(v))


def _median(vals: List[float]) -> Optional[float]:
    vals = sorted(vals)
    if not vals:
        return None
    mid = len(vals) // 2
    return vals[mid] if len(vals) % 2 else (vals[mid - 1] + vals[mid]) / 2


def _slope_per_min(rows: List[Dict]) -> Optional[float]:
    """Headroom change a minute, least squares over the windows that have a headroom."""
    pts = [(r["at_s"] / 60.0, r["headroom"]) for r in rows if r["headroom"] is not None]
    if len(pts) < 3:
        return None
    mx = sum(p[0] for p in pts) / len(pts)
    my = sum(p[1] for p in pts) / len(pts)
    den = sum((p[0] - mx) ** 2 for p in pts)
    return None if den == 0 else sum((p[0] - mx) * (p[1] - my) for p in pts) / den


def _head(h: Optional[float]) -> str:
    return "headroom not reported" if h is None else f"headroom {h:.2f}"


def _when(r: Dict) -> str:
    return f"{r['at_s']:.0f} s (line {r['line']})"


def _share_kind(cut: int, judged: int) -> str:
    """Up to half of the windows: a warning. More than half: the session was hot."""
    return "fail" if 2 * cut > judged else "warn"


def _by_load(rows: List[Dict], cut: List[Dict]) -> str:
    """How the capped windows split between light scenes and open ones: a cap that follows the load sits in the open
    ones."""
    ids = {id(r) for r in cut}
    parts = []
    for name, keep in (("light scenes", lambda r: MENU_DRAWS <= r["draws"] < HEAVY_DRAWS),
                       ("open scenes", lambda r: r["draws"] >= HEAVY_DRAWS)):
        rs = [r for r in rows if keep(r)]
        if rs:
            parts.append(f"{name} {sum(id(r) in ids for r in rs)} of {len(rs)}")
    return f" By load: {', '.join(parts)}." if parts else ""


def _of(cut: int, judged: int) -> str:
    return f"{cut} of {judged} window{'' if judged == 1 else 's'}"


def _all(judged: int) -> str:
    return "the one window" if judged == 1 else f"all {judged} windows"


def _windows(n: int) -> str:
    return f"{n} window{'' if n == 1 else 's'}"


def _span(lo, hi, unit: str = "MHz") -> str:
    return f"{lo} {unit}" if lo == hi else f"{lo} to {hi} {unit}"


def _pct(c: float, t: float) -> int:
    return int(round(100 * c / t))


def _cpu_limits(n: int, tops: List[int]) -> Optional[List[float]]:
    """The cap below which each of n clusters counts as cut: 85 % of the overlay's top clocks. None when there is
    nothing to hold them against."""
    if n and len(tops) == n:
        return [CAP_FREE * t for t in tops]
    return None


def analyze(parsed: Dict) -> Dict:
    pace, overlay, facts = parsed["pace"], parsed["overlay"], parsed["facts"]
    rep: Dict = {"facts": facts, "findings": [], "verdict": "no-data", "windows": len(pace)}
    add = rep["findings"].append
    if facts.get("cut_line"):
        add(("note", f"The log's last line (line {facts['cut_line']}) has no line end, so it may be cut off in the middle: "
                     "it was not read."))
    if facts.get("launches", 0) > 1:
        add(("note", f"This log holds {facts['launches']} launches of the game. They are read as one session: for a "
                     "verdict on each, share the log after each start."))

    holds = parsed.get("holds", [])
    if holds:
        by_cap = [h for h in holds if h["why"].startswith("the cap changed")]
        own_raise = own_steps(holds)
        text = (f"The frame step changed its hold {len(holds)} time{'s' if len(holds) != 1 else ''} "
                f"({len(by_cap)} with a change of the frame rate cap)")
        if own_raise:
            h = own_raise[0]
            # a note, not a warning: the heat verdict stays about heat
            add(("note", text + f"; {len(own_raise)} raised the hold by itself, the first at line {h['line']} "
                         f"({h['from']} → {h['to']} vsyncs a frame: {h['why'] or 'no reason given'}). The game stepped "
                         "down from its cap: a floor verdict counts that as a failed minute (FPS 07, section 3, gap 9)."))
        else:
            add(("note", text + ": none raised it by itself."))

    if facts.get("auto_on") or facts.get("auto_changes"):
        n = facts.get("auto_changes", 0)
        add(("note", "Automatic settings were on (Settings › Display › Automatic settings): "
                     + (f"the game changed its frame step or draw distance {n} time{'s' if n != 1 else ''} by itself "
                        "(the `[vk] automatic settings:` lines say when and why). " if n else "they changed nothing. ")
                     + "That is fine for play. For report 12's run A, the flicker A/B and a floor test, turn it off so the "
                       "settings stay as set."))

    # The start: the first overlay line with a reading that comes before play, else the first pace line with one.
    readings = [r for r in pace if r["thermal"] >= 0]
    # the log has a thermal status (on a pace line or on the overlay line), so the caps are reported, not judged
    has_status = bool(readings) or any(o["thermal"] >= 0 for o in overlay)
    first_pace_line = pace[0]["line"] if pace else None
    first = next((o for o in overlay if o["thermal"] >= 0 and (first_pace_line is None or o["line"] < first_pace_line)),
                 None)
    if first is None and not readings:        # no pace line has a reading: any overlay line that has one
        first = next((o for o in overlay if o["thermal"] >= 0), None)
    src = first or (readings[0] if readings else None)
    start_status = src["thermal"] if src else None
    start_headroom = src["headroom"] if src else None
    bat_c = first.get("battery_c") if first else None
    charging = first.get("charging") if first else None
    rep["start"] = {"thermal": start_status, "thermal_name": status_name(start_status), "headroom": start_headroom,
                    "battery_c": bat_c, "charging": charging,
                    "cpu_caps": first["cpu_caps"] if first else [], "line": src["line"] if src else None,
                    "from": "overlay" if first else ("pace" if src else None)}
    hot_start = warm_start = False
    caps = [(c, t) for c, t in (first["cpu_caps"] if first else [])]
    partly = False                # throttled in some windows, or its clocks were cut at the start
    if src is None:
        if pace or overlay:
            add(("note", "The phone gave the runner no thermal reading: every line reads thermal status -1 "
                         "(not available). The thermal status cannot be judged; the clock caps are judged below."))
        else:
            add(("note", "The log has no thermal reading (no overlay throttle line and no pace line): "
                         "turn the overlay on and keep DM_VK_PACE_LOG at its default."))
    else:
        hot_start = start_status >= START_HOT_STATUS or (start_headroom is not None and start_headroom >= START_HOT_HEADROOM)
        warm_battery = bat_c is not None and bat_c > START_OK_BATTERY_C
        warm_start = not hot_start and (start_status > START_OK_STATUS or warm_battery
                                        or (start_headroom is not None and start_headroom > START_OK_HEADROOM))
        reading = (f"thermal status {start_status} ({status_name(start_status)}), {_head(start_headroom)}"
                   + (f", battery {bat_c:.0f} C" if bat_c is not None else ""))
        # The overlay's CPU caps at the start: reported, not judged (CAPS_NOT_HEAT).
        below_top = [f"{c} of {t} MHz ({_pct(c, t)} %)" for c, t in caps if c / t < CAP_FREE]
        if hot_start:
            text = (f"The phone was already hot {'when the game started' if first else 'at the first pace line'}: "
                    f"{reading}.")
            if start_headroom is not None and start_headroom > HEADROOM_SEVERE:
                deg = round((start_headroom - HEADROOM_SEVERE) * DEGREES_BETWEEN_ZERO_AND_ONE)
                text += (f" Headroom {start_headroom:.2f} is about {deg} degree{'' if deg == 1 else 's'} past the skin "
                         "temperature where severe throttling begins.")
            if below_top:
                text += " CPU clocks capped at the start: " + ", ".join(below_top) + "."
            add(("fail", text + " Nothing measured in this session says what the game can do on a cool phone."))
        elif warm_start:
            # judged warm past START_OK_HEADROOM, but advised to start at heat check's mark (one mark: chain C5.29)
            aim = (f"Start at headroom {START_TEST_HEADROOM:.2f} or less" if start_status <= START_OK_STATUS
                   else f"Start at thermal status {START_OK_STATUS} and headroom {START_TEST_HEADROOM:.2f} or less")
            if warm_battery:
                aim += f", with the battery at {START_OK_BATTERY_C:g} C or less"
            add(("warn", f"The phone was warm at the start: {reading}. {aim} for a fair run."))
        elif start_headroom is None:
            add(("ok", f"Cool start by thermal status ({start_status}); no headroom on this phone."))
        else:
            add(("ok", f"Cool start: thermal status {start_status}, headroom {start_headroom:.2f}"
                       + (f", battery {bat_c:.0f} C" if bat_c is not None else "") + "."))
        if charging:
            add(("warn", "The phone was charging or plugged in at the start (the overlay's battery field). Charging heats "
                         "the half that holds the chip: play unplugged, or with charging paused (Game Booster's Pause USB "
                         "PD charging), and say which in the notes."))
        if not hot_start and below_top:
            add(("note", "CPU clocks capped at the start: " + ", ".join(below_top) + ". The overlay's dot turns red "
                         "from caps like these. " + CAPS_NOT_HEAT))
    # The overlay's dot after the start: only real changes of colour (build 3 also writes a line at each 2 C of
    # battery, in the same colour)
    start_line = src["line"] if src else 0
    prev = next((o["colour"] for o in reversed(overlay) if o["line"] <= start_line), None)
    changes = []
    for o in overlay:
        if o["line"] <= start_line:
            continue
        if prev is None or o["colour"] != prev:     # (no overlay line at the start: its first line is a change)
            changes.append(o)
        prev = o["colour"]
    if changes:
        shown = ", ".join(f"{o['colour']} at line {o['line']} (thermal status {o['thermal']}, {_head(o['headroom'])})"
                          for o in changes[:4])
        add(("note", f"The overlay's throttle dot changed colour after the start: {shown}"
                     + (f", and {len(changes) - 4} more" if len(changes) > 4 else "") + "."))

    throttled = hot_start         # the phone was throttled for the session, or for most of it
    # Every pace line that has a thermal status.
    status_failed = False
    if readings:
        total = len(readings)
        worst = max(r["thermal"] for r in readings)
        hot = [r for r in readings if r["thermal"] >= START_HOT_STATUS]
        severe = [r for r in readings if r["thermal"] >= SEVERE_STATUS]
        rep["thermal_max"] = worst
        rep["throttled_share"] = round(len(hot) / total, 3)
        if hot:
            status_failed = bool(severe) or 2 * len(hot) > total
            throttled = throttled or status_failed
            partly = True
            add(("fail" if status_failed else "warn",
                 f"Thermal status {START_HOT_STATUS} or worse in {_of(len(hot), total)}"
                 + (f", {SEVERE_STATUS} or worse in {len(severe)}" if severe else "")
                 + f" (worst: {worst}, {status_name(worst)}); first at {_when(hot[0])}."))
        else:
            add(("ok", f"Thermal status stayed under {START_HOT_STATUS} in {_all(total)} "
                       f"(worst: {worst}, {status_name(worst)})."))
    elif src is not None:
        add(("note", "No pace line has a thermal reading, so the thermal status was judged at the start only. Keep "
                     "DM_VK_PACE_LOG at its default for a verdict on the whole session."))

    # CPU caps on every pace line, with or without a thermal status.
    tops = [t for _, t in caps]
    judged, cut, unjudged = [], [], 0
    for r in pace:
        now_caps = [p[1] for p in r["cpu_mhz"]]
        if not now_caps:
            continue
        limits = _cpu_limits(len(now_caps), tops)
        if limits is None:
            unjudged += 1
            continue
        judged.append(r)
        if any(c < m for c, m in zip(now_caps, limits)):
            cut.append((min(c / m for c, m in zip(now_caps, limits)), r))
    limit_text = f"{100 * CAP_FREE:.0f} % of their top clocks"
    if cut:
        lowest = min(cut, key=lambda x: x[0])[1]
        word = "pair" if len(lowest["cpu_mhz"]) == 2 else "caps"
        text = (f"CPU clocks capped below {limit_text} in {_of(len(cut), len(judged))}: lowest {word} "
                + " / ".join(str(p[1]) for p in lowest["cpu_mhz"]) + f" MHz; first at {_when(cut[0][1])}."
                + _by_load(judged, [r for _, r in cut]))
        if has_status:
            add(("note", text + " " + CAPS_NOT_HEAT))
        else:                         # no thermal status anywhere: the caps are the only sign of heat
            kind = _share_kind(len(cut), len(judged))
            throttled = throttled or kind == "fail"
            partly = True
            add((kind, text))
    elif judged:
        add(("ok", f"CPU caps stayed at {limit_text} or more in {_all(len(judged))}."))
    if unjudged and not judged:
        add(("note", "The CPU caps were not judged: the pace lines show a number of clusters the overlay gave no top "
                     "clocks for."))
    elif pace and not any(r["cpu_mhz"] for r in pace):
        add(("note", "The CPU caps were not readable on this phone (the pace lines print 0 for them), so they are not "
                     "judged."))

    # GPU cap: the second number of "GPU MHz", on every pace line. One rule with heat check's: a cap under 85 % of
    # the top clock is a cut.
    gpu_all = [r for r in pace if r["gpu_mhz"] and r["gpu_mhz"][1]]
    steps = GPU_STEPS_MHZ.get(facts.get("gpu", ""))
    torn = [r for r in gpu_all if steps and r["gpu_mhz"][1] not in steps]
    gpu_rows = [r for r in gpu_all if not (steps and r["gpu_mhz"][1] not in steps)]
    if gpu_rows:
        known = GPU_TOP_MHZ.get(facts.get("gpu", ""))
        top = known or max(r["gpu_mhz"][1] for r in gpu_rows)
        limit = CAP_FREE * top
        cut_rows = [r for r in gpu_rows if r["gpu_mhz"][1] < limit]
        if cut_rows:
            cut_caps = [r["gpu_mhz"][1] for r in cut_rows]
            text = (f"GPU clock capped below {limit:.0f} MHz ({100 * CAP_FREE:.0f} % of {top} MHz, "
                    + ("this GPU's top clock" if known else "the highest cap in this log")
                    + f") in {_of(len(cut_rows), len(gpu_rows))}: {_span(min(cut_caps), max(cut_caps))}; "
                    f"first at {_when(cut_rows[0])}.")
            hard = [c for c in cut_caps if c < CAP_HARD * top]
            if 2 * len(hard) > len(gpu_rows):
                lo, hi = f"{top / max(hard):.1f}", f"{top / min(hard):.1f}"
                text += (f" By clock alone, GPU times here are about {lo if lo == hi else lo + ' to ' + hi} times "
                         "a cool phone's (a straight scaling that may overstate it).")
            text += _by_load(gpu_rows, cut_rows)
            if has_status:
                add(("note", text + " " + CAPS_NOT_HEAT))
            else:                     # no thermal status anywhere: the caps are the only sign of heat
                kind = _share_kind(len(cut_rows), len(gpu_rows))
                throttled = throttled or kind == "fail"
                partly = True
                add((kind, text))
        elif known:
            add(("ok", f"GPU clock cap stayed at {limit:.0f} MHz ({100 * CAP_FREE:.0f} % of {top} MHz) or more in "
                       f"{_all(len(gpu_rows))}."))
    elif any(r["gpu_mhz"] for r in pace) and not torn:
        add(("note", "The GPU clock cap was not readable on this phone (the pace lines print 0 for it), so it "
                     "is not judged."))
    if torn:
        add(("note", f"{len(torn)} pace line{'' if len(torn) == 1 else 's'} gave a GPU cap that is not one of this GPU's "
                     f"clock steps (as {torn[0]['gpu_mhz'][0]}/{torn[0]['gpu_mhz'][1]}, a line written over by another): "
                     "left out."))

    # Headroom: its level, then its rate when the log is long enough to show one (the last ten minutes of a
    # longer log, so a phone that has levelled off is not forecast from its first minutes).
    with_head = [r for r in pace if r["headroom"] is not None]
    heads = [r["headroom"] for r in with_head]
    if heads:
        rep["headroom"] = {"first": heads[0], "last": heads[-1], "max": max(heads), "min": min(heads),
                           "windows": len(heads)}
        over = [r for r in with_head if r["headroom"] >= HEADROOM_SEVERE]
        if over and not status_failed:
            partly = True
            add(("warn", f"Headroom reached {max(heads):.2f}: {HEADROOM_SEVERE:.1f} is where severe throttling "
                         f"starts. At or above it in {_of(len(over), len(heads))}; first at {_when(over[0])}."))
        elif not over and heads[-1] >= HEADROOM_PASS:
            add(("warn", f"Headroom was {heads[-1]:.2f} at the end: about {HEADROOM_PASS:.2f} is where the moderate "
                         f"step of throttling begins on a Galaxy S25 Ultra's thresholds, and {HEADROOM_SEVERE:.1f} is "
                         "where severe throttling starts."))
        # the time the windows with a headroom cover, the first one's own length included
        span_s = with_head[-1]["at_s"] - with_head[0]["at_s"] + with_head[0]["window_s"]
        fit = ([r for r in with_head if r["at_s"] > with_head[-1]["at_s"] - RATE_RECENT_S]
               if span_s > RATE_RECENT_S else with_head)
        fit_s = fit[-1]["at_s"] - fit[0]["at_s"] + fit[0]["window_s"]
        fit_heads = [r["headroom"] for r in fit]
        over_what = "over the session" if fit is with_head else f"over the last {fit_s / 60:.0f} minutes"
        slope = (_slope_per_min(fit) if fit_s >= RATE_MIN_S and max(fit_heads) - min(fit_heads) >= RATE_MIN_CHANGE
                 else None)
        if span_s < RATE_MIN_S:
            add(("note", f"The log is too short to tell whether the phone was warming: {span_s:.0f} s of windows "
                         f"with a headroom, and a rate needs {RATE_MIN_S} s."))
        elif slope is None and fit is not with_head and max(heads) - min(heads) >= RATE_MIN_CHANGE:
            add(("note", f"Headroom moved between {min(heads):.2f} and {max(heads):.2f} earlier and held level "
                         f"{over_what} (within {RATE_MIN_CHANGE:.2f}): the phone was not warming at the end."))
        elif slope is not None:
            rep["headroom_per_min"] = round(slope, 4)
            deg = slope * DEGREES_BETWEEN_ZERO_AND_ONE
            last = heads[-1]
            end_status = readings[-1]["thermal"] if readings else None
            if slope <= -RATE_FLAT and hot_start and end_status is not None and end_status > START_OK_STATUS:
                add(("note", f"Headroom fell by {-slope:.3f} a minute {over_what} (about {-deg:.1f} degrees a minute "
                             f"by a straight-line fit) and the phone was still at status {end_status} at the end: the "
                             "session did not warm the phone, and playing on did not bring it out of throttling."))
            elif slope <= -RATE_FLAT:
                add(("note", f"Headroom fell by {-slope:.3f} a minute {over_what}: the session did not warm the phone."))
            elif slope >= RATE_FLAT:
                text = (f"Headroom rose by {slope:.3f} a minute {over_what} (about {deg:.1f} degrees a minute by a "
                        f"straight-line fit) to {last:.2f}: the session itself was warming the phone.")
                to_one = (HEADROOM_SEVERE - last) / slope if last < HEADROOM_SEVERE else 0.0
                rep["minutes_to_severe"] = round(to_one, 1)
                soon = fit_s >= FORECAST_MIN_S and to_one < FORECAST_WARN_MIN
                when = ("within a minute" if to_one < 1 else
                        f"in about {to_one:.0f} minute{'' if round(to_one) == 1 else 's'}")
                guess = (f" At that rate it reaches {HEADROOM_SEVERE:.1f}, where severe throttling starts, {when} "
                         "(a straight-line guess; warming usually slows).")
                if last >= HEADROOM_SEVERE:
                    add(("warn", text + f" It is already at {HEADROOM_SEVERE:.1f} or more."))
                elif last >= START_HOT_HEADROOM or soon:
                    add(("warn", text + guess))
                elif fit_s < FORECAST_MIN_S:
                    add(("note", text + f" The fit covers {fit_s / 60:.1f} minutes, too short to say when it "
                                        f"would reach {HEADROOM_SEVERE:.1f}."))
                else:
                    add(("note", text + f" At that rate it stays under {HEADROOM_SEVERE:.1f} for half an hour or more."))

    cpu_caps = [min(p[1] for p in r["cpu_mhz"]) for r in pace if r["cpu_mhz"]]
    if cpu_caps:
        rep["cpu_cap_mhz"] = {"min": min(cpu_caps), "max": max(cpu_caps)}
    gcap = [r["gpu_mhz"][1] for r in gpu_rows]
    if gcap:
        rep["gpu_cap_mhz"] = {"min": min(gcap), "max": max(gcap)}

    # Frame rate by kind of scene, judged for each target the windows had (a cap change splits them). A miss is
    # [SLOW]: it is reported and never sets the heat verdict.
    throttled = throttled or any(k == "fail" for k, _ in rep["findings"])
    timed = [r for r in pace if r["fps"] is not None]
    kinds = (("menu", [r for r in timed if r["draws"] < MENU_DRAWS], None, ""),
             ("light", [r for r in timed if MENU_DRAWS <= r["draws"] < HEAVY_DRAWS], TARGET_LIGHT_FPS,
              f"light scenes ({MENU_DRAWS} to {HEAVY_DRAWS - 1} draws a frame)"),
             ("heavy", [r for r in timed if r["draws"] >= HEAVY_DRAWS], TARGET_HEAVY_FPS,
              f"open scenes ({HEAVY_DRAWS} draws a frame or more)"))
    rep["fps"] = {}
    slow = []
    why = ("The phone was throttled, so this is the throttled rate, not the game's." if throttled
           else "The phone was throttled in part of this log (see the lines above), so some of this may be heat."
           if partly else "The phone was not throttled in this log, so this is what the scene costs, not heat.")
    for key, rows, class_target, name in kinds:
        med = _median([r["fps"] for r in rows])
        rep["fps"][key + "_median"], rep["fps"][key + "_windows"] = med, len(rows)
        if class_target is None or not rows:
            continue
        groups: Dict[float, List[Dict]] = {}
        for r in rows:
            groups.setdefault(min(class_target, r["cap_fps"]) if r["cap_fps"] else class_target, []).append(r)
        # the target most windows had (with a tie, the lower one), for the summary
        target = sorted(((t, len(g)) for t, g in groups.items()), key=lambda kv: (-kv[1], kv[0]))[0][0]
        cap = Counter(r["cap_fps"] for r in groups[target]).most_common(1)[0][0]
        rep["fps"][key + "_target"], rep["fps"][key + "_pass_mark"], rep["fps"][key + "_cap"] = target, pass_mark(target), cap
        for t, g in sorted(groups.items()):
            gm, mark = _median([r["fps"] for r in g]), pass_mark(t)
            if len(g) >= MIN_CLASS_WINDOWS and gm < mark:
                gcap_fps = Counter(r["cap_fps"] for r in g).most_common(1)[0][0]
                at = f" at a target of {t:g} fps" if len(groups) > 1 else ""
                slow.append(("slow", f"Frame rate in {name}{at}: median {gm:.1f} fps over {_windows(len(g))}, below the "
                                     f"pass mark of {mark:g} fps (target {t:g} fps; "
                                     + (f"the cap was {gcap_fps:g} fps" if gcap_fps else "no cap in the log")
                                     + f"). {why}"))
    rep["fps"]["slow"] = bool(slow)
    for item in slow[::-1]:                    # open scenes first
        add(item)
    by_status: Dict[int, List[float]] = {}
    by_kind: Dict[str, Dict[int, List[float]]] = {"light": {}, "heavy": {}}
    for r in timed:
        if r["draws"] >= MENU_DRAWS and r["thermal"] >= 0:
            by_status.setdefault(r["thermal"], []).append(r["fps"])
            by_kind["heavy" if r["draws"] >= HEAVY_DRAWS else "light"].setdefault(r["thermal"], []).append(r["fps"])
    rep["fps_by_status"] = {st: {"median": _median(v), "windows": len(v)} for st, v in sorted(by_status.items())}
    rep["fps_by_status_kind"] = {k: {st: {"median": _median(v), "windows": len(v)} for st, v in sorted(d.items())}
                                 for k, d in by_kind.items()}

    # The runner's own heat makers: the GPU clock floor, compiles beside the game, short memory.
    floor_rows = [r for r in pace if r["floor"]]
    pinned_rows = [r for r in floor_rows if re.match(r"(KGSL|queue hint) 100 % \(0\)", r["floor"])]
    zero_rows = [r for r in floor_rows if re.match(r"(KGSL|queue hint) 0 % \(0\)", r["floor"])]
    where = "every scene" if pinned_rows and len(pinned_rows) == len(floor_rows) else _of(len(pinned_rows), len(floor_rows))
    if facts.get("floor_follows") and pinned_rows:
        add(("note", "The GPU clock floor followed the frame (Banana Native F7 builds 3 and 4, patch 0005): "
                     f"{_windows(len(zero_rows))} at 0 % (the driver's governor), {len(pinned_rows)} at 100 %. In play it "
                     "sits at 100 %, the highest clock the system allows, because the span it judges includes the CPU's "
                     "recording (upstream issue #683; every play window of the 3-4 Dec runs). F7 build 5 replaces it "
                     "with upstream PR #710: the floor off by default, Keep GPU clock up turns it on."))
    elif facts.get("floor_follows"):
        add(("ok", "The GPU clock floor followed the frame (Banana Native F7 builds 3 and 4): "
                   f"{_windows(len(zero_rows))} at 0 % (the driver's governor), none at 100 %."))
    elif pinned_rows and facts.get("floor_keep_gpu_up"):
        add(("note", f"GPU clock floor at 100 % in {where}: Keep GPU clock up is on, so the GPU stays at the highest "
                     "clock the system allows, light scenes included (heat). Turn it off (Game settings) unless the game "
                     "sticks at a low frame rate after a menu."))
    elif pinned_rows and facts.get("floor_not_following"):
        add(("warn", f"The runner held the GPU at the highest clock the system allows in {where} (GPU clock floor "
                     "KGSL 100 %): this build's floor would follow the frame, but Keep GPU clock up is on or a "
                     "DM_VK_GPU_FLOOR_AUTO line is set. Turn Keep GPU clock up off (Game settings) or remove the "
                     "line, unless the game sticks at a low frame rate after a menu."))
    elif pinned_rows and facts.get("floor_host_dcvs") and not facts.get("floor_default_off"):
        add(("warn", f"The runner held the GPU at the highest clock the system allows in {where} (GPU clock floor "
                     "KGSL 100 %, host DCVS: highest clock only). That is the default in official releases before PR #710 (30 Nov 2026) and in "
                     "F7 builds before build 3, and it adds heat in light scenes at the same frame rate. Use an F7 "
                     "build that carries upstream PR #710, which turns the floor off by default on this kernel "
                     "(build 5, once built: read refs/builds/banana-f7's build-info.txt); on the official app, add the "
                     "line DM_VK_GPU_FLOOR=0 to the game's Extra environment and check the pace line reads 'KGSL 0 %'."))
    elif pinned_rows:
        add(("note", "GPU clock floor at 100 %: the GPU does not clock down in light scenes. Leave Keep GPU clock up "
                     "off unless the game sticks at a low frame rate after a menu."))

    pipes = parsed["pipelines"]
    made = facts.get("pipelines_made")
    ms = sorted(p["ms"] for p in pipes)
    total_s = sum(ms) / 1000.0
    # (vka_pso.c keeps one count for graphics pipelines and one for compute ones)
    capped = (sum(1 for p in pipes if p["kind"] != "compute") >= SLOW_COMPILE_LOG_LIMIT
              or sum(1 for p in pipes if p["kind"] == "compute") >= SLOW_COMPILE_LOG_LIMIT)
    if pipes or made:
        rep["compiles"] = {"logged": len(pipes), "made": made, "logged_s": round(total_s, 1),
                           "misses": sum(1 for p in pipes if p["cache"] == "miss"),
                           "by": dict(Counter(p["by"] for p in pipes)),
                           "threads": facts.get("prewarm_threads"), "longest_ms": ms[-1] if ms else None}
    end, off = facts.get("prewarm_end"), facts.get("prewarm_off")
    if end:
        rep["prewarm"] = end
        add(("note", f"The warm-up finished (line {end['line']}): {end['done']} of {end['of']} pipeline keys in "
                     f"{end['s']:.0f} s on {end['threads']} threads, {end['made']} made, {end['had']} already there, "
                     f"{end['dropped']} dropped, {end['left_out']} left out. Before run A, stop the game here and let "
                     "the phone cool (chain C5.12)."))
    elif facts.get("prewarm_keys"):
        add(("note", f"The warm-up did not finish in this log: it began with {facts['prewarm_keys']} pipeline keys on "
                     f"{facts.get('prewarm_threads', 0)} threads, and its end line ('prewarm: N of M pipeline keys "
                     "in ...') never came. Before run A it must finish at the title screen (chain C5.12)."))
    elif off and off["keys"]:
        add(("note", f"The warm-up was off ({off['why']}): {off['keys']} pipeline keys were not made ahead, so this "
                     "run cannot finish it (chain O18.2)."))
    prewarm = None                              # the compile thread, when it was the busiest at the first pause
    if facts.get("cpu_s") and facts.get("busiest"):
        name, secs = facts["busiest"][0]
        share = 100 * float(secs) / facts["cpu_s"]
        rep["cpu"] = {"total_s": facts["cpu_s"], "at_s": facts.get("cpu_at_s"), "busiest": facts["busiest"]}
        if name.startswith("vk-prewarm") and share >= PREWARM_CPU_SHARE:
            prewarm = (f"when the app first left the foreground it had used {facts['cpu_s']:.0f} s of CPU time, "
                       f"{float(secs):.0f} s of it ({share:.0f} %) in the compile thread ('{name}'), the largest "
                       "single user of the CPU")
    if total_s >= COMPILE_WARN_S or prewarm:
        first_n, last_n, max_n = (facts.get("compiles_at_once_first"), facts.get("compiles_at_once"),
                                  facts.get("compiles_at_once_max"))
        once = ""
        if last_n:
            once = (f", {last_n} at a time" if first_n == last_n == max_n
                    else f", up to {max_n} at a time and {last_n} at the end")
        parts = []
        if pipes:
            by = Counter(p["by"] for p in pipes)
            how = ", ".join(f"{n} {k}" for k, n in by.most_common())
            parts.append(f"{len(pipes)} slow compiles logged for {total_s:.1f} s ({how}){once}"
                         + (f"; the runner logs only the first {SLOW_COMPILE_LOG_LIMIT} slow graphics and "
                            f"{SLOW_COMPILE_LOG_LIMIT} slow compute pipelines, so this is a minimum" if capped else ""))
        if made:
            parts.append(f"{made} pipelines made on all paths"
                         + (", most of them from the cache" if made > 2 * len(pipes) and not capped else ""))
        if prewarm:
            parts.append(prewarm)
        add(("warn", "Pipeline compiles ran beside the game: " + "; ".join(parts) + ". That is CPU heat on top of the "
                     "game; it shrinks once the driver's cache is full, so let the first run finish compiling at the "
                     "title screen, on a cool phone, and cool down again before playing."))
    mem_min = facts.get("mem_available_min_mib")
    own = facts.get("own_swap_max_mib", 0)
    short = mem_min is not None and mem_min < MEM_LOW_MIB
    high = own >= OWN_SWAP_HIGH_MIB
    if short or high:
        parts = []
        if short:
            parts.append(f"MemAvailable fell to {mem_min} MiB (short under {MEM_LOW_MIB})")
        if own:
            parts.append(f"{own} MiB of the game's own memory went to compressed swap"
                         + (f" (high from {OWN_SWAP_HIGH_MIB})" if high else ""))
        grew = ""
        if "swap_first_mib" in facts:
            grew = (f" The phone's compressed swap stayed at {facts['swap_first_mib']} MiB"
                    if facts["swap_first_mib"] == facts["swap_last_mib"]
                    else f" The phone's compressed swap went from {facts['swap_first_mib']} to {facts['swap_last_mib']} MiB")
            grew += f" (of {facts['swap_size_mib']}) during the session."
        lead = "Memory was short" if short else "Much of the game's memory was in compressed swap"
        add(("warn", f"{lead}: " + " and ".join(parts) + f".{grew} Compressing memory is CPU work too: restart the "
                     "phone or close other apps before a session."))

    causes = cap_causes(pace)
    if causes:
        rep["cap_causes"] = causes
        n = Counter(d["kind"] for d in causes["drops"])
        unit = (f"; current_now median {causes['current_median_abs']:.0f} (magnitude), negative in "
                f"{100 * causes['negative_share']:.0f} % of lines"
                + (f", most likely {causes['unit_guess']} [inferred]" if causes["unit_guess"] else "")
                if causes["current_median_abs"] is not None else "; no current_now on this phone")
        if causes["drops"]:
            parts = [f"{n[k]} {label}" for k, label in (("heat", "with the heat (headroom or status rose)"),
                     ("current", "with the current (headroom flat or falling, current above the session's 75th percentile or a low battery)"),
                     ("both", "with both"), ("charger", "at a charger change"), ("unclear", "unclear")) if n[k]]
            add(("note", f"GPU cap against the battery (patch 0016, {_windows(causes['rows'])}): "
                         f"{len(causes['drops'])} cut{'' if len(causes['drops']) == 1 else 's'}: " + "; ".join(parts)
                         + f". First at line {causes['drops'][0]['line']}"
                         + (f" ({causes['drops'][0]['at_s']:.0f} s)" if causes['drops'][0]['at_s'] is not None else "")
                         + f"{unit}."))
        else:
            add(("note", f"GPU cap against the battery (patch 0016, {_windows(causes['rows'])}): the cap never fell "
                         f"while the battery was logged{unit}."))

    found = [k for k, _ in rep["findings"]]
    if src is None and "fail" not in found and "warn" not in found:
        rep["verdict"] = "no-data"
    else:
        rep["verdict"] = "hot" if "fail" in found else "warm" if "warn" in found else "cool"
    rep["start"]["hot"] = hot_start
    return rep


def _fmt(v, nd: int = 1) -> str:
    return "-" if v is None else (f"{v:.{nd}f}" if isinstance(v, float) else str(v))


def format_table(parsed: Dict) -> str:
    """The pace lines as a Markdown table, one row a window."""
    head = ("| Line | Frame | At (s) | fps | GPU busy p50 / p90 (ms) | Recording (ms) | Draws | Thermal | Headroom "
            "| CPU cap (MHz) | GPU now / cap (MHz) | Panel (Hz) |\n|---|---|---|---|---|---|---|---|---|---|---|---|\n")
    rows = []
    for r in parsed["pace"]:
        caps = " / ".join(str(p[1]) for p in r["cpu_mhz"]) or "-"
        g = r["gpu_mhz"]
        rows.append(f"| {r['line']} | {r['frame']} | {_fmt(r['at_s'], 0)} | {_fmt(r['fps'])} | "
                    f"{_fmt(r['gpu_busy_p50_ms'])} / {_fmt(r['gpu_busy_p90_ms'])} | {_fmt(r['recording_ms'])} | "
                    f"{r['draws']} | {r['thermal'] if r['thermal'] >= 0 else '-'} | {_fmt(r['headroom'], 2)} | {caps} | "
                    f"{(str(g[0]) + ' / ' + _fmt(g[1])) if g else '-'} | {_fmt(r['panel_hz'], 0)} |")
    return head + "\n".join(rows) + "\n"


def format_report(rep: Dict, name: str = "") -> str:
    f = rep["facts"]
    out = [f"Heat verdict{' for ' + name if name else ''}: {rep['verdict'].upper()}"]
    if any(kind == "slow" for kind, _ in rep["findings"]):
        out.append("  Frame rate: below its pass mark (see [SLOW]; not counted as heat)")
    for key, label in (("device", "Phone"), ("gpu", "GPU"), ("build", "Build")):
        if f.get(key):
            out.append(f"  {label}: {f[key]}")
    if f.get("swapchains"):
        fold7 = "SM-F966" in f.get("device", "")
        out.append("  Picture: " + ", then ".join(
            s + (f" ({FOLD7_SCREENS[s]})" if fold7 and s in FOLD7_SCREENS else "") for s in f["swapchains"]))
    if f.get("length_s"):
        out.append(f"  Length: {f['length_s']:.0f} s from the app's start to the last pace line")
    st = rep.get("start") or {}
    if st.get("thermal") is not None:
        where = "the overlay's line" if st.get("from") == "overlay" else "the first pace line with a reading"
        out.append(f"  Start: thermal status {st['thermal']} ({st['thermal_name']}), {_head(st['headroom'])} "
                   f"(line {st['line']}, {where})")
    if rep.get("headroom"):
        h = rep["headroom"]
        rng = f"{h['min']:.2f}" if f"{h['min']:.2f}" == f"{h['max']:.2f}" else f"{h['min']:.2f} to {h['max']:.2f}"
        out.append(f"  Headroom: {h['first']:.2f} first, {h['last']:.2f} last, {rng} over {_windows(h['windows'])}"
                   + (f", {rep['headroom_per_min']:+.3f} a minute" if "headroom_per_min" in rep else ""))
    if rep.get("cpu_cap_mhz"):
        out.append(f"  Lowest CPU cluster cap: {_span(rep['cpu_cap_mhz']['min'], rep['cpu_cap_mhz']['max'])}")
    if rep.get("gpu_cap_mhz"):
        out.append(f"  GPU cap: {_span(rep['gpu_cap_mhz']['min'], rep['gpu_cap_mhz']['max'])}")
    if rep.get("cap_causes"):
        c = rep["cap_causes"]
        out.append(f"  Battery: {c['levels'][0]} % to {c['levels'][1]} %; " + "; ".join(c["chargers"]))
    fps = rep.get("fps") or {}
    parts = [f"{label} {fps[key + '_median']:.1f} fps ({fps[key + '_windows']} window{'' if fps[key + '_windows'] == 1 else 's'})"
             for key, label in (("menu", "menus and movies"), ("light", "light scenes"), ("heavy", "open scenes"))
             if fps.get(key + "_windows")]
    if parts:
        out.append("  Median frame rate: " + ", ".join(parts))
    for key, label in (("light", "Light scenes"), ("heavy", "Open scenes")):
        by = (rep.get("fps_by_status_kind") or {}).get(key) or {}
        if len(by) > 1:
            out.append(f"  {label} by thermal status: " + ", ".join(
                f"status {st} {v['median']:.1f} fps ({_windows(v['windows'])})" for st, v in by.items()))
    if f.get("ended"):
        out.append(f"  End: {f['ended']}")
    elif rep.get("windows"):
        out.append("  End: no stop line (the log was shared while the game ran, or Android closed the app, or it crashed)")
    out.append("")
    mark = {"fail": "[HOT]  ", "warn": "[WARN] ", "slow": "[SLOW] ", "ok": "[OK]   ", "note": "[NOTE] "}
    for kind, text in rep["findings"]:
        out.append(mark[kind] + text)
    if rep["verdict"] == "hot" and (rep.get("start") or {}).get("hot", True):
        out.append("")
        out.append("Next: let the phone cool with the game closed (screen off, unfolded, out of its case, not charging). "
                   "Start again only when the five-second line reads thermal 0 and a headroom of "
                   f"{START_TEST_HEADROOM:.2f} or less: research/12-fold7-heat-fix/02-start-cool-checklist.md.")
    elif rep["verdict"] == "hot":
        out.append("")
        out.append("Next: the phone heated up during this session. Lighten the work (a 20 fps cap outdoors, Draw distance "
                   "Medium: research/12-fold7-heat-fix/03-runner-cool-profile.md) or add air (a fan or a clip-on cooler: "
                   "06-cooling-and-charging.md), start cool again, and compare.")
    return "\n".join(out) + "\n"


def format_floor(summary: dict, where: str) -> str:
    """FPS 07, section 3, gap 9: the floor half of a run beside the heat half. The runner's log cannot give late
    frames (its pace lines count the host's hold: chain D7.34), so they come from an 'f7 bench' run of the same
    session: its verdict and each judged minute's late share."""
    fl = summary.get("floor") or {}
    head = f"Floor, from the bench run {where}: {str(fl.get('result', 'void')).upper()}"
    if fl.get("late_line_ms"):
        head += f" (late = over {fl['late_line_ms']} ms)"
    lines = [head + "."]
    if fl.get("reasons"):
        lines.append("  " + "; ".join(fl["reasons"]))
    mins = fl.get("minutes") or []
    if mins:
        lines.append("  late frames per minute: " + ", ".join(f"m{m['minute']} {m['late_pct']:g}%" for m in mins))
    for c in summary.get("causes") or []:
        lines.append(f"  likely cause: {c['cause']} ({c['why']})")
    return "\n".join(lines) + "\n"
