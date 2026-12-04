"""Reads a Banana Native (nxnative) runner log, the file from the game's Share log, and judges the
session's heat: was the phone cool at the start, in how many five-second windows its clocks were cut,
whether it was warming, and which of the runner's own settings were adding heat.

The verdict is about heat only:
  HOT      the session measured a hot phone, so its numbers do not show what the game can do
  WARM     the phone was partly throttled or was warming: read the numbers with care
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
START_HOT_STATUS = 2         # "moderate": the runner's overlay is red from here
START_HOT_HEADROOM = 0.85
SEVERE_STATUS = 3            # "severe": one window at this status or worse makes the session hot
HEADROOM_SEVERE = 1.0        # where severe throttling starts
HEADROOM_PASS = 0.90         # about where the moderate step begins on a Galaxy S25 Ultra's thresholds
CAP_FREE = 0.85              # a cluster capped below 85 % of its top clock is throttled (overlay: yellow)
CAP_HARD = 0.65              # below 65 %: heavily throttled (overlay: red)
# The Adreno 830's clock steps in Samsung's kernel source for this chip. The Fold 7's log of the morning of
# 1 Dec 2026 read 1200 MHz as play began, so 1200 is this phone's top step.
GPU_STEPS_MHZ = {"Adreno (TM) 830": (160, 222, 342, 389, 443, 525, 607, 660, 734, 832, 900, 967, 1050, 1100, 1200)}
GPU_TOP_MHZ = {"Adreno (TM) 830": 1200}
# Kinds of scene by draws a frame, as the first Fold 7 session was read: under 100 is a menu or a movie,
# under 1,000 a light scene (target 30 fps), 1,000 or more an open scene (target 20 fps).
MENU_DRAWS, HEAVY_DRAWS = 100, 1000
# The CPU pair Samsung holds on this runner while the skin is warm, even at thermal status 0: logged at headroom
# about 0.80 on a Galaxy S25+ (same chip) and on the Fold 7 (2 Dec). It is not a fixed ceiling: on 3 Dec the
# Fold 7's caps rose to its top clocks (3532 / 4473) at headroom 0.75 and under. Below this pair is heat.
SAMSUNG_APP_CEILING_MHZ = (1996, 1958)
TARGET_LIGHT_FPS, TARGET_HEAVY_FPS = 30.0, 20.0
# Pass marks: a kind of scene misses when its median frame rate is below the mark of its target. A window's
# target is the lower of its kind's target and the frame rate cap in its pace line.
PASS_FPS = {30: 29.0, 20: 19.5}
PASS_SHARE = 0.97            # any other target: 97 % of it
MIN_CLASS_WINDOWS = 3        # fewer windows of one kind are too few to judge
MEM_LOW_MIB = 2048           # MemAvailable below this: memory was short
OWN_SWAP_HIGH_MIB = 1024     # this much of the game's own memory in compressed swap: memory was short
COMPILE_WARN_S = 30          # logged compile time from which the compiles count as heat
PREWARM_CPU_SHARE = 20       # per cent of the app's CPU time in the compile thread from which they count as heat
SLOW_COMPILE_LOG_LIMIT = 200  # the runner logs only the first 200 slow compiles of a run
RATE_MIN_S = 120             # a headroom rate is fitted only over this many seconds of windows or more
RATE_MIN_CHANGE = 0.03       # and only when the headroom moved this far (it is printed to 0.01)
RATE_FLAT = 0.005            # a minute: a slower change is not called warming or cooling
FORECAST_MIN_S = 300         # a fit this long may warn that 1.0 is near
FORECAST_WARN_MIN = 30       # when it gets there in under this many minutes
FOLD7_SCREENS = {"1080x2520": "cover screen (folded)", "2520x1080": "cover screen (folded)",
                 "1968x2184": "main screen (unfolded)", "2184x1968": "main screen (unfolded)"}

_PACE_MARK = "[vk] pace up to frame"
_OVERLAY_MARK = "[overlay] throttle"
_PACE = re.compile(r"\[vk\] pace up to frame (\d+) \(([\d.]+) s\):(.*)")
# The runner prints the headroom with two decimals (%.2f), or nan.
_HEADROOM = r"(-?\d+\.\d\d(?!\d)|-?nan|NaN)"
_OVERLAY = re.compile(r"\[overlay\] throttle (\w+): thermal status (-?\d+), headroom " + _HEADROOM
                      + r"(?:, CPU caps \(MHz\) ([\d/ ]+))?")
_LONGFRAME = re.compile(r"\[longframe\] frame (\d+) \(([\d.]+) s\) whole frame ([\d.]+) ms")
_PIPE = re.compile(r"\[vk\] (graphics|compute|mesh) pipeline \(.*?\) took (\d+) ms \(([\w ]+)\) \(pipeline cache (hit|miss)")
_NUM = r"(-?[\d.]+|nan|NaN)"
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


def pass_mark(target: float) -> float:
    """The frame rate a kind of scene must reach to pass at this target."""
    return PASS_FPS.get(target, round(PASS_SHARE * target, 1))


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
        if cut and n == len(lines) and (_PACE_MARK in line or _OVERLAY_MARK in line):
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
            }
            out["pace"].append(row)
            continue
        m = _OVERLAY.search(line)
        if m:
            out["overlay"].append({"line": n, "colour": m.group(1), "thermal": int(m.group(2)),
                                   "headroom": _f(m.group(3)),
                                   # [cap, top]; a 0 on either side was not readable
                                   "cpu_caps": [p for p in _pairs(m.group(4)) if p[0] > 0 and p[1] > 0]})
            continue
        m = _PIPE.search(line)
        if m:
            out["pipelines"].append({"line": n, "kind": m.group(1), "ms": int(m.group(2)), "by": m.group(3).strip(),
                                     "cache": m.group(4), "at_s": clock})
            continue
        if "[nxlaunch] device " in line:
            facts["device"] = line.split("[nxlaunch] device ", 1)[1].split(";")[0].strip()
        elif "[nxlaunch] build " in line and "build" not in facts:
            facts["build"] = line.split("[nxlaunch] build ", 1)[1].strip()
        elif "[readiness]" in line:
            g = _find(r"(Adreno \(TM\) \d+|Mali-[\w-]+|Xclipse \d+)", line)
            if g:
                facts["gpu"] = g
        elif "GPU clock floor through KGSL: the queue's kernel context" in line:
            facts["floor_kgsl"] = True
            facts["floor_host_dcvs"] = "host DCVS" in line
            facts["floor_default_off"] = "so off unless" in line
        elif "GPU clock floor (VK_QCOM_queue_perf_hint):" in line:
            facts["queue_hint"] = "available" in line
        elif re.search(r"GPU clock floor(?: \(KGSL\))?: \d+ %", line) and "floor_first" not in facts:
            facts["floor_first"] = line.split("[vk] ", 1)[-1].strip()
        elif "[vk] prewarm:" in line:
            facts["prewarm_keys"] = int(_find(r"prewarm: (\d+) pipeline keys", line) or 0)
            facts["prewarm_threads"] = int(_find(r"on (\d+) background threads", line) or 0)
        elif "background pipeline compiles:" in line:
            n_once = _find(r"background pipeline compiles: (\d+) at once", line)
            if n_once:
                facts["compiles_at_once"] = int(n_once)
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
            v = _find(r"MemAvailable (\d+)(?: of \d+)? MiB", line)
            if v:
                facts.setdefault("mem_available_first_mib", int(v))
                facts["mem_available_min_mib"] = min(facts.get("mem_available_min_mib", 10 ** 9), int(v))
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
        row["at_s"] = round(t, 1)
    if out["pace"]:
        facts["length_s"] = out["pace"][-1]["at_s"]
    return out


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


def _of(cut: int, judged: int) -> str:
    return f"{cut} of {judged} window{'' if judged == 1 else 's'}"


def _all(judged: int) -> str:
    return "the one window" if judged == 1 else f"all {judged} windows"


def analyze(parsed: Dict) -> Dict:
    pace, overlay, facts = parsed["pace"], parsed["overlay"], parsed["facts"]
    rep: Dict = {"facts": facts, "findings": [], "verdict": "no-data", "windows": len(pace)}
    add = rep["findings"].append
    if facts.get("cut_line"):
        add(("note", f"The log ends in the middle of line {facts['cut_line']}: that line was not read."))

    # The start: the first overlay line when it comes before play, else the first pace line with a reading.
    readings = [r for r in pace if r["thermal"] >= 0]
    first_pace_line = pace[0]["line"] if pace else None
    first = overlay[0] if overlay else None
    if first and (first["thermal"] < 0 or (first_pace_line is not None and first["line"] > first_pace_line)):
        first = None
    if first is None and not readings:        # no pace line has a reading: any overlay line that has one
        first = next((o for o in overlay if o["thermal"] >= 0), None)
    src = first or (readings[0] if readings else None)
    start_status = src["thermal"] if src else None
    start_headroom = src["headroom"] if src else None
    rep["start"] = {"thermal": start_status, "thermal_name": status_name(start_status), "headroom": start_headroom,
                    "cpu_caps": first["cpu_caps"] if first else [], "line": src["line"] if src else None,
                    "from": "overlay" if first else ("pace" if src else None)}
    if src is None:
        if pace or overlay:
            add(("note", "The phone gave the runner no thermal reading: every line reads thermal status -1 "
                         "(not available). Heat cannot be judged from this log."))
        else:
            add(("note", "The log has no thermal reading (no overlay throttle line and no pace line): "
                         "turn the overlay on and keep DM_VK_PACE_LOG at its default."))
        return rep

    hot_start = start_status >= START_HOT_STATUS or (start_headroom is not None and start_headroom >= START_HOT_HEADROOM)
    warm_start = not hot_start and (start_status > START_OK_STATUS
                                    or (start_headroom is not None and start_headroom > START_OK_HEADROOM))
    throttled = hot_start         # the phone was throttled for the session, or for most of it
    partly = False                # throttled in some windows, or its clocks were cut at the start
    reading = f"thermal status {start_status} ({status_name(start_status)}), {_head(start_headroom)}"

    # The overlay's CPU caps at the start. Two clusters: Samsung's ceiling for the app is not heat.
    caps = [(c, t) for c, t in (first["cpu_caps"] if first else [])]
    below_top = [f"{c} of {t} MHz ({100 * c // t} %)" for c, t in caps if c / t < CAP_FREE]
    ceiling = f"{SAMSUNG_APP_CEILING_MHZ[0]} / {SAMSUNG_APP_CEILING_MHZ[1]} MHz"
    two = len(caps) == len(SAMSUNG_APP_CEILING_MHZ)
    at_ceiling = two and all(c >= m for (c, _), m in zip(caps, SAMSUNG_APP_CEILING_MHZ))
    if hot_start:
        text = (f"The phone was already hot {'when the game started' if first else 'at the first pace line'}: "
                f"{reading}.")
        if start_headroom is not None and start_headroom > HEADROOM_SEVERE:
            text += (f" Headroom {start_headroom:.2f} is about "
                     f"{(start_headroom - HEADROOM_SEVERE) * DEGREES_BETWEEN_ZERO_AND_ONE:.0f} "
                     "degrees past the skin temperature where severe throttling begins.")
        if below_top and at_ceiling:
            text += (" The CPU caps at the start, " + ", ".join(below_top) + f", are Samsung's ceiling for the app "
                     f"({ceiling}), not a further cut.")
        elif below_top:
            text += " CPU clocks capped at the start: " + ", ".join(below_top) + "."
        add(("fail", text + " Nothing measured in this session says what the game can do on a cool phone."))
    elif warm_start:
        aim = (f"Start at headroom {START_OK_HEADROOM:.2f} or less" if start_status <= START_OK_STATUS
               else f"Start at thermal status {START_OK_STATUS} and headroom {START_OK_HEADROOM:.2f} or less")
        add(("warn", f"The phone was warm at the start: {reading}. {aim} for a fair run."))
    elif start_headroom is None:
        add(("ok", f"Cool start by thermal status ({start_status}); no headroom on this phone."))
    else:
        add(("ok", f"Cool start: thermal status {start_status}, headroom {start_headroom:.2f}."))
    if not hot_start and below_top:
        if at_ceiling and any(c > 1.05 * m for (c, _), m in zip(caps, SAMSUNG_APP_CEILING_MHZ)):
            add(("note", "CPU clocks capped at the start: " + ", ".join(below_top) + f". That is above the {ceiling} "
                         "pair Samsung holds when the skin is warm, so it is a light cut, not counted as heat. On "
                         "the Fold 7 the caps rose to the top clocks once the headroom fell to about 0.75 "
                         "(3 Dec 2026)."))
        elif at_ceiling:
            add(("note", "CPU clocks capped at the start: " + ", ".join(below_top) + ". Samsung holds about this "
                         f"pair ({ceiling}) on the runner while the skin is warm, even at thermal status 0 (headroom "
                         "about 0.80 on a Galaxy S25+ and on this Fold 7), and the overlay's dot turns red from it. "
                         "It is not heat; a lower pair would be. A cooler phone gets higher caps."))
        elif two:
            hard = any(c < CAP_HARD * m for (c, _), m in zip(caps, SAMSUNG_APP_CEILING_MHZ))
            partly = True
            add(("fail" if hard else "warn",
                 "CPU clocks cut at the start: " + ", ".join(below_top) + f". That is below Samsung's ceiling for "
                 f"the app ({ceiling}), so it is heat."))
        else:
            partly = True
            add(("fail" if any(c / t < CAP_HARD for c, t in caps) else "warn",
                 "CPU clocks capped at the start: " + ", ".join(below_top) + "."))
    later = [o for o in overlay if o is not first]
    if later:
        shown = ", ".join(f"{o['colour']} at line {o['line']} (thermal status {o['thermal']}, {_head(o['headroom'])})"
                          for o in later[:4])
        add(("note", f"The overlay's throttle dot changed colour after the start: {shown}"
                     + (f", and {len(later) - 4} more" if len(later) > 4 else "") + "."))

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

        # CPU caps. Two clusters are held against Samsung's ceiling, any other number against 85 % of the
        # overlay's top clocks when the log has them.
        tops = [t for _, t in caps]
        judged, cut, by_ceiling = [], [], True
        for r in readings:
            now_caps = [p[1] for p in r["cpu_mhz"]]
            if len(now_caps) == len(SAMSUNG_APP_CEILING_MHZ):
                limits = list(SAMSUNG_APP_CEILING_MHZ)
            elif now_caps and len(now_caps) == len(tops):
                limits, by_ceiling = [CAP_FREE * t for t in tops], False
            else:
                continue
            judged.append(r)
            if any(c < m for c, m in zip(now_caps, limits)):
                cut.append((min(c / m for c, m in zip(now_caps, limits)), r))
        if cut:
            kind = _share_kind(len(cut), len(judged))
            throttled = throttled or kind == "fail"
            partly = True
            lowest = min(cut, key=lambda x: x[0])[1]
            limit = (f"Samsung's ceiling for the app ({ceiling})"
                     if len(lowest["cpu_mhz"]) == len(SAMSUNG_APP_CEILING_MHZ)
                     else f"{100 * CAP_FREE:.0f} % of their top clocks")
            add((kind, f"CPU clocks cut below {limit} in {_of(len(cut), len(judged))}: lowest pair "
                       + " / ".join(str(p[1]) for p in lowest["cpu_mhz"]) + f" MHz; first at {_when(cut[0][1])}."))
        elif judged:
            limit = (f"at or above Samsung's ceiling for the app ({ceiling})" if by_ceiling
                     else f"at {100 * CAP_FREE:.0f} % of their top clocks or more")
            add(("ok", f"CPU caps stayed {limit} in {_all(len(judged))}."))

        # GPU cap: the second number of "GPU MHz".
        gpu_rows = [r for r in readings if r["gpu_mhz"] and r["gpu_mhz"][1]]
        if gpu_rows:
            known = GPU_TOP_MHZ.get(facts.get("gpu", ""))
            top = known or max(r["gpu_mhz"][1] for r in gpu_rows)
            cut_rows = [r for r in gpu_rows if r["gpu_mhz"][1] < top]
            if cut_rows:
                kind = _share_kind(len(cut_rows), len(gpu_rows))
                throttled = throttled or kind == "fail"
                partly = True
                cut_caps = [r["gpu_mhz"][1] for r in cut_rows]
                span = f"{min(cut_caps)} MHz" if min(cut_caps) == max(cut_caps) else f"{min(cut_caps)} to {max(cut_caps)} MHz"
                text = (f"GPU clock capped below {top} MHz, "
                        + ("this GPU's top clock" if known else "the highest cap in this log")
                        + f", in {_of(len(cut_rows), len(gpu_rows))}: {span}; first at {_when(cut_rows[0])}.")
                hard = [c for c in cut_caps if c < CAP_HARD * top]
                if 2 * len(hard) > len(gpu_rows):
                    lo, hi = f"{top / max(hard):.1f}", f"{top / min(hard):.1f}"
                    text += (f" By clock alone, GPU times here are about {lo if lo == hi else lo + ' to ' + hi} times "
                             "a cool phone's (a straight scaling that may overstate it).")
                add((kind, text))
            elif known:
                add(("ok", f"GPU clock cap stayed at {top} MHz or more in {_all(len(gpu_rows))}."))
        elif any(r["gpu_mhz"] for r in readings):
            add(("note", "The GPU clock cap was not readable on this phone (the pace lines print 0 for it), so it "
                         "is not judged."))

        # Headroom: its level, then its rate when the log is long enough to show one.
        with_head = [r for r in readings if r["headroom"] is not None]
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
            slope = _slope_per_min(with_head) if span_s >= RATE_MIN_S and max(heads) - min(heads) >= RATE_MIN_CHANGE else None
            if span_s < RATE_MIN_S:
                add(("note", f"The log is too short to tell whether the phone was warming: {span_s:.0f} s of windows "
                             f"with a headroom, and a rate needs {RATE_MIN_S} s."))
            elif slope is not None:
                rep["headroom_per_min"] = round(slope, 4)
                deg = slope * DEGREES_BETWEEN_ZERO_AND_ONE
                last, end_status = heads[-1], readings[-1]["thermal"]
                if slope <= -RATE_FLAT and hot_start and end_status > START_OK_STATUS:
                    add(("note", f"Headroom fell by {-slope:.3f} a minute over the session (about {-deg:.1f} degrees a "
                                 f"minute by a straight-line fit) and the phone was still at status {end_status} at the "
                                 "end: the session did not add heat, and playing on did not bring the phone out of "
                                 "throttling."))
                elif slope <= -RATE_FLAT:
                    add(("note", f"Headroom fell by {-slope:.3f} a minute: the session did not warm the phone."))
                elif slope >= RATE_FLAT:
                    text = (f"Headroom rose by {slope:.3f} a minute (about {deg:.1f} degrees a minute by a straight-line "
                            f"fit) to {last:.2f}: the session itself was warming the phone.")
                    to_one = (HEADROOM_SEVERE - last) / slope if last < HEADROOM_SEVERE else 0.0
                    rep["minutes_to_severe"] = round(to_one, 1)
                    soon = span_s >= FORECAST_MIN_S and to_one < FORECAST_WARN_MIN
                    guess = (f" At that rate it reaches {HEADROOM_SEVERE:.1f}, where severe throttling starts, in about "
                             f"{to_one:.0f} minute{'' if round(to_one) == 1 else 's'} (a straight-line guess; warming "
                             "usually slows).")
                    if last >= HEADROOM_SEVERE:
                        add(("warn", text + f" It is already at {HEADROOM_SEVERE:.1f} or more."))
                    elif last >= START_HOT_HEADROOM or soon:
                        add(("warn", text + guess))
                    elif span_s < FORECAST_MIN_S:
                        add(("note", text + f" The fit covers {span_s / 60:.1f} minutes, too short to say when it "
                                            f"would reach {HEADROOM_SEVERE:.1f}."))
                    else:
                        add(("note", text + f" At that rate it stays under {HEADROOM_SEVERE:.1f} for half an hour or more."))
    else:
        add(("note", "No pace line has a thermal reading, so only the start was judged. Keep DM_VK_PACE_LOG at its "
                     "default for a verdict on the whole session."))

    cpu_caps = [min(p[1] for p in r["cpu_mhz"]) for r in pace if r["cpu_mhz"]]
    if cpu_caps:
        rep["cpu_cap_mhz"] = {"min": min(cpu_caps), "max": max(cpu_caps)}
    gcap = [r["gpu_mhz"][1] for r in pace if r["gpu_mhz"] and r["gpu_mhz"][1]]
    if gcap:
        rep["gpu_cap_mhz"] = {"min": min(gcap), "max": max(gcap)}

    # Frame rate by kind of scene. A miss is [SLOW]: it is reported and never sets the heat verdict.
    throttled = throttled or any(k == "fail" for k, _ in rep["findings"])
    timed = [r for r in pace if r["fps"] is not None]
    kinds = (("menu", [r for r in timed if r["draws"] < MENU_DRAWS], None, ""),
             ("light", [r for r in timed if MENU_DRAWS <= r["draws"] < HEAVY_DRAWS], TARGET_LIGHT_FPS,
              f"light scenes ({MENU_DRAWS} to {HEAVY_DRAWS - 1} draws a frame)"),
             ("heavy", [r for r in timed if r["draws"] >= HEAVY_DRAWS], TARGET_HEAVY_FPS,
              f"open scenes ({HEAVY_DRAWS} draws a frame or more)"))
    rep["fps"] = {}
    slow = []
    for key, rows, class_target, name in kinds:
        med = _median([r["fps"] for r in rows])
        rep["fps"][key + "_median"], rep["fps"][key + "_windows"] = med, len(rows)
        if class_target is None or not rows:
            continue
        # the target most windows had; with a tie, the lower one
        targets = Counter(min(class_target, r["cap_fps"]) if r["cap_fps"] else class_target for r in rows)
        target = sorted(targets.items(), key=lambda kv: (-kv[1], kv[0]))[0][0]
        cap = Counter(r["cap_fps"] for r in rows).most_common(1)[0][0]
        mark = pass_mark(target)
        rep["fps"][key + "_target"], rep["fps"][key + "_pass_mark"], rep["fps"][key + "_cap"] = target, mark, cap
        if len(rows) >= MIN_CLASS_WINDOWS and med < mark:
            why = ("The phone was throttled, so this is the throttled rate, not the game's." if throttled
                   else "The phone was throttled in part of this log (see the lines above), so some of this may be heat."
                   if partly else "The phone was not throttled in this log, so this is what the scene costs, not heat.")
            slow.append(("slow", f"Frame rate in {name}: median {med:.1f} fps over {len(rows)} windows, below the pass "
                                 f"mark of {mark:g} fps (target {target:g} fps; "
                                 + (f"the cap was {cap:g} fps" if cap else "no cap in the log") + f"). {why}"))
    rep["fps"]["slow"] = bool(slow)
    for item in slow[::-1]:                    # open scenes first
        add(item)
    by_status: Dict[int, List[float]] = {}
    for r in timed:
        if r["draws"] >= MENU_DRAWS and r["thermal"] >= 0:
            by_status.setdefault(r["thermal"], []).append(r["fps"])
    rep["fps_by_status"] = {st: {"median": _median(v), "windows": len(v)} for st, v in sorted(by_status.items())}

    # The runner's own heat makers: the GPU clock floor, compiles beside the game, short memory.
    floors = {r["floor"] for r in pace if r["floor"]}
    pinned = any(re.match(r"(KGSL|queue hint) 100 % \(0\)", f) for f in floors)
    if pinned and facts.get("floor_host_dcvs") and not facts.get("floor_default_off"):
        add(("warn", "The runner held the GPU at the highest clock the system allows in every scene (GPU clock floor "
                     "KGSL 100 %, host DCVS: highest clock only). That is the default up to Banana Native v0.3.54 and "
                     "adds heat at the same frame rate. Add the line DM_VK_GPU_FLOOR=0 to the game's Extra environment "
                     "(or use a build with upstream's later default) and check the pace line reads 'KGSL 0 %' or 'off'."))
    elif pinned:
        add(("note", "GPU clock floor at 100 %: the GPU does not clock down in light scenes. Leave Keep GPU clock up "
                     "off unless the game sticks at a low frame rate after a menu."))

    pipes = parsed["pipelines"]
    made = facts.get("pipelines_made")
    ms = sorted(p["ms"] for p in pipes)
    total_s = sum(ms) / 1000.0
    if pipes or made:
        rep["compiles"] = {"logged": len(pipes), "made": made, "logged_s": round(total_s, 1),
                           "misses": sum(1 for p in pipes if p["cache"] == "miss"),
                           "threads": facts.get("prewarm_threads"), "longest_ms": ms[-1] if ms else None}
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
        once = facts.get("compiles_at_once")
        parts = []
        if pipes:
            parts.append(f"{len(pipes)} slow compiles logged for {total_s:.1f} s"
                         + (f", {once} at a time" if once else "")
                         + (f" (the runner logs only the first {SLOW_COMPILE_LOG_LIMIT} slow ones, so this is a minimum)"
                            if len(pipes) >= SLOW_COMPILE_LOG_LIMIT else ""))
        if made:
            parts.append(f"{made} pipelines made on all paths"
                         + (", most of them from the cache" if made > 2 * len(pipes) else ""))
        if prewarm:
            parts.append(prewarm)
        add(("warn", "Pipeline compiles ran beside the game: " + "; ".join(parts) + ". That is CPU heat on top of the "
                     "game; it shrinks once the driver's cache is full, so let the first run finish compiling at the "
                     "title screen, on a cool phone, and cool down again before playing."))
    if (facts.get("own_swap_max_mib", 0) >= OWN_SWAP_HIGH_MIB
            or facts.get("mem_available_min_mib", 10 ** 9) < MEM_LOW_MIB):
        grew = ""
        if "swap_first_mib" in facts:
            grew = (f" The phone's compressed swap went from {facts['swap_first_mib']} to {facts['swap_last_mib']} MiB "
                    f"(of {facts['swap_size_mib']}) during the session.")
        add(("warn", f"Memory was short: MemAvailable fell to {facts.get('mem_available_min_mib', '?')} MiB (short "
                     f"under {MEM_LOW_MIB}) and {facts.get('own_swap_max_mib', 0)} MiB of the game's own memory went to "
                     f"compressed swap (high from {OWN_SWAP_HIGH_MIB}).{grew} Compressing memory is CPU work too: "
                     "restart the phone or close other apps before a session."))

    found = [k for k, _ in rep["findings"]]
    rep["verdict"] = "hot" if "fail" in found else "warm" if "warn" in found else "cool"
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
        out.append(f"  Headroom: {h['first']:.2f} first, {h['last']:.2f} last, {h['min']:.2f} to {h['max']:.2f} over "
                   f"{h['windows']} windows"
                   + (f", {rep['headroom_per_min']:+.3f} a minute" if "headroom_per_min" in rep else ""))
    if rep.get("cpu_cap_mhz"):
        out.append(f"  Lowest CPU cluster cap: {rep['cpu_cap_mhz']['min']} to {rep['cpu_cap_mhz']['max']} MHz")
    if rep.get("gpu_cap_mhz"):
        out.append(f"  GPU cap: {rep['gpu_cap_mhz']['min']} to {rep['gpu_cap_mhz']['max']} MHz")
    fps = rep.get("fps") or {}
    parts = [f"{label} {fps[key + '_median']:.1f} fps ({fps[key + '_windows']} window{'' if fps[key + '_windows'] == 1 else 's'})"
             for key, label in (("menu", "menus and movies"), ("light", "light scenes"), ("heavy", "open scenes"))
             if fps.get(key + "_windows")]
    if parts:
        out.append("  Median frame rate: " + ", ".join(parts))
    if len(rep.get("fps_by_status") or {}) > 1:
        out.append("  In 3D by thermal status: " + ", ".join(
            f"status {st} {v['median']:.1f} fps ({v['windows']} window{'' if v['windows'] == 1 else 's'})"
            for st, v in rep["fps_by_status"].items()))
    if f.get("ended"):
        out.append(f"  End: {f['ended']}")
    out.append("")
    mark = {"fail": "[HOT]  ", "warn": "[WARN] ", "slow": "[SLOW] ", "ok": "[OK]   ", "note": "[NOTE] "}
    for kind, text in rep["findings"]:
        out.append(mark[kind] + text)
    if rep["verdict"] == "hot":
        out.append("")
        out.append("Next: let the phone cool with the game closed (screen off, unfolded, out of its case, not charging). "
                   "Start again only when the five-second line reads thermal 0 and a headroom of "
                   f"{START_OK_HEADROOM:.2f} or less: research/12-fold7-heat-fix/02-start-cool-checklist.md.")
    return "\n".join(out) + "\n"
