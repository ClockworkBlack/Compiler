"""Reads a Banana Native (nxnative) runner log, the file from the game's Share log, and judges the
session's heat: was the phone cool at the start, how far its clocks were capped, whether it was
warming or cooling, and which of the runner's own settings were adding heat.

The lines it reads are written by the runner itself:
  [nxlaunch] [overlay] throttle red: thermal status 4, headroom 1.16, CPU caps (MHz) 960/3532 1017/4473
  [dm] [vk] pace up to frame 140 (5.0 s): ...; 27.7 fps; GPU busy p50/p90 0.4/0.5 ms, ...; thermal 4,
      headroom 1.13; CPU MHz 960/960 1017/1017; GPU MHz 160/160
In the overlay line a CPU pair is cap/top clock; in a pace line a CPU or GPU pair is clock now/cap.
"""

from __future__ import annotations

import re
from typing import Dict, List, Optional

from .thermal import DEGREES_BETWEEN_ZERO_AND_ONE, status_name

# Start rules. Headroom 1.0 is Android's SEVERE skin threshold and one unit is 30 degrees, so 0.70 is
# 9 degrees under it. The runner's own overlay turns yellow at 0.85 and red at 1.0.
START_OK_STATUS = 0          # thermal status "none"
START_OK_HEADROOM = 0.70
START_HOT_STATUS = 2         # "moderate": the runner's overlay is red from here
START_HOT_HEADROOM = 0.85
CAP_FREE = 0.85              # a cluster capped below 85 % of its top clock is throttled (overlay: yellow)
CAP_HARD = 0.65              # below 65 %: heavily throttled (overlay: red)
# The Adreno 830's clock steps in Samsung's kernel source for this chip. The Fold 7's log of the morning of
# 1 Dec 2026 read 1200 MHz as play began, so 1200 is this phone's top step.
GPU_STEPS_MHZ = {"Adreno (TM) 830": (160, 222, 342, 389, 443, 525, 607, 660, 734, 832, 900, 967, 1050, 1100, 1200)}
GPU_TOP_MHZ = {"Adreno (TM) 830": 1200}
# Kinds of scene by draws a frame, as the first Fold 7 session was read: under 100 is a menu or a movie,
# under 1,000 a light scene (target 30 fps), 1,000 or more an open scene (target 20 fps).
MENU_DRAWS, HEAVY_DRAWS = 100, 1000
# The CPU ceiling Samsung keeps on this runner while it is in front, even on a cool phone: the same pair was
# logged at thermal status 0 on a Galaxy S25 and an S25+ (same chip) and is the highest pair in the Fold 7's log.
SAMSUNG_APP_CEILING_MHZ = (1996, 1958)
TARGET_LIGHT_FPS, TARGET_HEAVY_FPS = 30.0, 20.0
FOLD7_SCREENS = {"1080x2520": "cover screen (folded)", "2520x1080": "cover screen (folded)",
                 "1968x2184": "main screen (unfolded)", "2184x1968": "main screen (unfolded)"}

_PACE = re.compile(r"\[vk\] pace up to frame (\d+) \(([\d.]+) s\):(.*)")
_OVERLAY = re.compile(r"\[overlay\] throttle (\w+): thermal status (-?\d+), headroom (-?[\d.]+|nan|NaN)"
                      r"(?:, CPU caps \(MHz\) ([\d/ ]+))?")
_LONGFRAME = re.compile(r"\[longframe\] frame (\d+) \(([\d.]+) s\) whole frame ([\d.]+) ms")
_PIPE = re.compile(r"\[vk\] (graphics|compute|mesh) pipeline \(.*?\) took (\d+) ms \(([\w ]+)\) \(pipeline cache (hit|miss)")
_NUM = r"(-?[\d.]+|nan|NaN)"


def _f(s: Optional[str]) -> Optional[float]:
    if s is None:
        return None
    try:
        v = float(s)
    except ValueError:
        return None
    return None if v != v else v


def _pairs(s: Optional[str]) -> List[List[int]]:
    return [[int(a), int(b)] for a, b in re.findall(r"(\d+)/(\d+)", s or "")]


def _find(pattern: str, text: str, group: int = 1) -> Optional[str]:
    m = re.search(pattern, text)
    return m.group(group) if m else None


def parse(text: str) -> Dict:
    """Everything the heat verdict needs from one log."""
    out: Dict = {"pace": [], "overlay": [], "pipelines": [], "facts": {}, "lines": 0}
    facts = out["facts"]
    clock = None                     # seconds since start, from the newest [longframe] line
    for n, line in enumerate(text.splitlines(), 1):
        out["lines"] = n
        m = _LONGFRAME.search(line)
        if m:
            clock = float(m.group(2))
            facts.setdefault("first_frame_s", clock)
            facts["last_frame_s"] = clock
            continue
        m = _PACE.search(line)
        if m:
            rest = m.group(3)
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
                "panel_hz": _f(_find(r"panel " + _NUM + r" Hz", rest)),
                "thermal": int(_find(r"thermal (-?\d+)", rest) or -1),
                "headroom": _f(_find(r"headroom " + _NUM, rest)),
                "cpu_mhz": _pairs(_find(r"CPU MHz ([\d/ ]+)", rest)),      # [now, cap] per cluster
                "gpu_mhz": (_pairs(_find(r"GPU MHz ([\d/]+)", rest)) or [None])[0],  # [now, cap]
            }
            out["pace"].append(row)
            continue
        m = _OVERLAY.search(line)
        if m:
            out["overlay"].append({"line": n, "colour": m.group(1), "thermal": int(m.group(2)),
                                   "headroom": _f(m.group(3)), "cpu_caps": _pairs(m.group(4))})  # [cap, top]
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


def _slope_per_min(rows: List[Dict]) -> Optional[float]:
    """Headroom change a minute, least squares over the pace lines' own windows."""
    pts, t = [], 0.0
    for r in rows:
        t += r["window_s"]
        if r["headroom"] is not None:
            pts.append((t / 60.0, r["headroom"]))
    if len(pts) < 3:
        return None
    mx = sum(p[0] for p in pts) / len(pts)
    my = sum(p[1] for p in pts) / len(pts)
    den = sum((p[0] - mx) ** 2 for p in pts)
    return None if den == 0 else sum((p[0] - mx) * (p[1] - my) for p in pts) / den


def analyze(parsed: Dict) -> Dict:
    pace, overlay, facts = parsed["pace"], parsed["overlay"], parsed["facts"]
    rep: Dict = {"facts": facts, "findings": [], "verdict": "no-data", "windows": len(pace)}
    readings = [r for r in pace if r["thermal"] >= 0]
    first = overlay[0] if overlay else None
    start_status = first["thermal"] if first else (readings[0]["thermal"] if readings else None)
    start_headroom = first["headroom"] if first else (readings[0]["headroom"] if readings else None)
    rep["start"] = {"thermal": start_status, "thermal_name": status_name(start_status), "headroom": start_headroom,
                    "cpu_caps": first["cpu_caps"] if first else [], "line": first["line"] if first else
                    (readings[0]["line"] if readings else None)}
    if start_status is None:
        rep["findings"].append(("note", "The log has no thermal reading (no overlay throttle line and no pace line): "
                                        "turn the overlay on and keep DM_VK_PACE_LOG at its default."))
        return rep

    add = rep["findings"].append
    hot_start = start_status >= START_HOT_STATUS or (start_headroom or 0) >= START_HOT_HEADROOM
    warm_start = not hot_start and (start_status > START_OK_STATUS or (start_headroom or 0) > START_OK_HEADROOM)
    if hot_start:
        over = ""
        if start_headroom is not None and start_headroom > 1.0:
            over = (f" Headroom {start_headroom:.2f} is about {(start_headroom - 1.0) * DEGREES_BETWEEN_ZERO_AND_ONE:.0f} "
                    "degrees past the skin temperature where severe throttling begins.")
        add(("fail", f"The phone was already hot when the game started: thermal status {start_status} "
                     f"({status_name(start_status)}), headroom {start_headroom}.{over} Nothing measured in this session "
                     "says what the game can do on a cool phone."))
    elif warm_start:
        add(("warn", f"The phone was warm at the start: thermal status {start_status} ({status_name(start_status)}), "
                     f"headroom {start_headroom}. Start below {START_OK_HEADROOM:.2f} for a fair run."))
    else:
        add(("ok", f"Cool start: thermal status {start_status}, headroom {start_headroom}."))

    if readings:
        worst = max(r["thermal"] for r in readings)
        hot = [r for r in readings if r["thermal"] >= START_HOT_STATUS]
        rep["thermal_max"] = worst
        rep["throttled_share"] = round(len(hot) / len(readings), 3)
        heads = [r["headroom"] for r in readings if r["headroom"] is not None]
        if heads:
            rep["headroom"] = {"first": heads[0], "last": heads[-1], "max": max(heads), "min": min(heads)}
        if hot:
            add(("fail" if len(hot) > len(readings) / 2 else "warn",
                 f"Thermal status {START_HOT_STATUS} or worse in {len(hot)} of {len(readings)} five-second windows "
                 f"(worst: {worst}, {status_name(worst)})."))
        slope = _slope_per_min(readings)
        if slope is not None:
            rep["headroom_per_min"] = round(slope, 4)
            deg = slope * DEGREES_BETWEEN_ZERO_AND_ONE
            if slope <= -0.005:
                add(("note", f"Headroom fell by {-slope:.3f} a minute (about {-deg:.1f} degrees a minute): the phone was "
                             "cooling while the game ran, so the heat came from before this session, not from it."))
            elif slope >= 0.005:
                last = heads[-1] if heads else None
                to_one = (1.0 - last) / slope if last is not None and last < 1.0 else 0.0
                rep["minutes_to_severe"] = round(to_one, 1)
                text = (f"Headroom rose by {slope:.3f} a minute (about {deg:.1f} degrees a minute) to {last}: the session "
                        "itself was warming the phone.")
                if last is not None and (last >= START_HOT_HEADROOM or to_one < 30):
                    add(("warn", text + f" At that rate it reaches 1.0, where severe throttling starts, in about "
                                        f"{to_one:.0f} minute{'' if round(to_one) == 1 else 's'} (a straight-line guess; "
                                        "warming usually slows)."))
                else:
                    add(("note", text + " At that rate it stays under 1.0 for half an hour or more."))

    caps = []                                   # (cap, top) per cluster from the overlay line
    if first and first["cpu_caps"]:
        caps = [(c, t) for c, t in first["cpu_caps"] if t]
        low = [f"{c} of {t} MHz ({100 * c // t} %)" for c, t in caps if c / t < CAP_FREE]
        at_ceiling = len(caps) == len(SAMSUNG_APP_CEILING_MHZ) and all(
            c >= m for (c, _), m in zip(caps, SAMSUNG_APP_CEILING_MHZ))
        if low and not (hot_start or warm_start) and at_ceiling:
            add(("note", "CPU clocks capped at the start with no heat reading: " + ", ".join(low) + ". Samsung keeps "
                         "about this ceiling on the runner even on a cool phone (the same pair was logged at thermal "
                         "status 0 on two Galaxy S25 models), and the overlay's dot turns red from it. It is not heat; "
                         "a lower pair would be."))
        elif low:
            add(("fail" if any(c / t < CAP_HARD for c, t in caps) else "warn",
                 "CPU clocks capped at the start: " + ", ".join(low) + "."))
    cpu_caps = [min(p[1] for p in r["cpu_mhz"]) for r in pace if r["cpu_mhz"]]
    if cpu_caps:
        rep["cpu_cap_mhz"] = {"min": min(cpu_caps), "max": max(cpu_caps)}
    gpu = [r["gpu_mhz"] for r in pace if r["gpu_mhz"]]
    if gpu:
        gcap = [g[1] for g in gpu]
        rep["gpu_cap_mhz"] = {"min": min(gcap), "max": max(gcap)}
        top = GPU_TOP_MHZ.get(facts.get("gpu", ""))
        if top and max(gcap) < CAP_HARD * top:
            add(("fail", f"GPU clock capped at {min(gcap)} to {max(gcap)} MHz for the whole session; this GPU reaches "
                         f"{top} MHz on a cool phone. GPU times in this log are about {top // max(gcap)} to "
                         f"{top // min(gcap)} times what a cool phone would need."))

    def _median(vals):
        vals = sorted(vals)
        return None if not vals else vals[len(vals) // 2] if len(vals) % 2 else (vals[len(vals) // 2 - 1] + vals[len(vals) // 2]) / 2

    timed = [r for r in pace if r["fps"] is not None]
    menus = [r["fps"] for r in timed if r["draws"] < MENU_DRAWS]
    light = [r["fps"] for r in timed if MENU_DRAWS <= r["draws"] < HEAVY_DRAWS]
    heavy = [r["fps"] for r in timed if r["draws"] >= HEAVY_DRAWS]
    rep["fps"] = {"menu_median": _median(menus), "menu_windows": len(menus),
                  "light_median": _median(light), "light_windows": len(light),
                  "heavy_median": _median(heavy), "heavy_windows": len(heavy)}
    by_status: Dict[int, List[float]] = {}
    for r in timed:
        if r["draws"] >= MENU_DRAWS and r["thermal"] >= 0:
            by_status.setdefault(r["thermal"], []).append(r["fps"])
    rep["fps_by_status"] = {st: {"median": _median(v), "windows": len(v)} for st, v in sorted(by_status.items())}
    for name, vals, target in ((f"open scenes ({HEAVY_DRAWS} draws a frame or more)", heavy, TARGET_HEAVY_FPS),
                               (f"light scenes ({MENU_DRAWS} to {HEAVY_DRAWS - 1} draws a frame)", light, TARGET_LIGHT_FPS)):
        med = _median(vals)
        if med is not None and len(vals) >= 3 and med < 0.97 * target:
            add(("warn" if hot_start else "fail",
                 f"Frame rate in {name}: median {med:.1f} fps over {len(vals)} windows, target {target:g}."
                 + (" The phone was hot, so this is the throttled rate, not the game's." if hot_start else "")))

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
    if pipes or facts.get("pipelines_made"):
        ms = sorted(p["ms"] for p in pipes)
        total = sum(ms) / 1000.0
        rep["compiles"] = {"logged": len(pipes), "made": facts.get("pipelines_made"), "logged_s": round(total, 1),
                           "misses": sum(1 for p in pipes if p["cache"] == "miss"),
                           "threads": facts.get("prewarm_threads"), "longest_ms": ms[-1] if ms else None}
        if total >= 30 or (facts.get("pipelines_made") or 0) >= 500:
            once = facts.get("compiles_at_once")
            add(("warn", f"Background pipeline compiles ran beside the game: {facts.get('pipelines_made', '?')} pipelines "
                         f"made, {len(pipes)} slow ones logged for {total:.0f} s of compile time"
                         + (f", {once} at a time" if once else "")
                         + ". That is CPU heat on top of the game; it shrinks once the driver's cache is full, so let "
                           "the first run finish compiling at the title screen, on a cool phone, and cool down again "
                           "before playing."))
    if facts.get("own_swap_max_mib", 0) >= 1024 or facts.get("mem_available_min_mib", 10 ** 9) < 2048:
        grew = ""
        if "swap_first_mib" in facts:
            grew = (f" The phone's compressed swap went from {facts['swap_first_mib']} to {facts['swap_last_mib']} MiB "
                    f"(of {facts['swap_size_mib']}) during the session.")
        add(("warn", f"Memory was short: MemAvailable fell to {facts.get('mem_available_min_mib', '?')} MiB and "
                     f"{facts.get('own_swap_max_mib', 0)} MiB of the game's own memory went to compressed swap.{grew} "
                     "Compressing memory is CPU work too: restart the phone or close other apps before a session."))
    if facts.get("cpu_s") and facts.get("busiest"):
        name, secs = facts["busiest"][0]
        share = 100 * float(secs) / facts["cpu_s"]
        rep["cpu"] = {"total_s": facts["cpu_s"], "at_s": facts.get("cpu_at_s"), "busiest": facts["busiest"]}
        if name.startswith("vk-prewarm") and share >= 20:
            add(("note", f"When the app first left the foreground it had used {facts['cpu_s']:.0f} s of CPU time, "
                         f"{float(secs):.0f} s of it ({share:.0f} %) in the background compile thread ('{name}'): "
                         "the largest single user of the CPU, ahead of the game's own threads."))

    kinds = [k for k, _ in rep["findings"]]
    rep["verdict"] = "hot" if "fail" in kinds else "warm" if "warn" in kinds else "cool"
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
                    f"{r['draws']} | {r['thermal']} | {_fmt(r['headroom'], 2)} | {caps} | "
                    f"{(str(g[0]) + ' / ' + str(g[1])) if g else '-'} | {_fmt(r['panel_hz'], 0)} |")
    return head + "\n".join(rows) + "\n"


def format_report(rep: Dict, name: str = "") -> str:
    f = rep["facts"]
    out = [f"Heat verdict{' for ' + name if name else ''}: {rep['verdict'].upper()}"]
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
        out.append(f"  Start: thermal status {st['thermal']} ({st['thermal_name']}), headroom {st['headroom']} (line {st['line']})")
    if rep.get("headroom"):
        h = rep["headroom"]
        out.append(f"  Headroom: {h['first']} first, {h['last']} last, {h['min']} to {h['max']} over {rep['windows']} windows"
                   + (f", {rep['headroom_per_min']:+.3f} a minute" if "headroom_per_min" in rep else ""))
    if rep.get("cpu_cap_mhz"):
        out.append(f"  Lowest CPU cluster cap: {rep['cpu_cap_mhz']['min']} to {rep['cpu_cap_mhz']['max']} MHz")
    if rep.get("gpu_cap_mhz"):
        out.append(f"  GPU cap: {rep['gpu_cap_mhz']['min']} to {rep['gpu_cap_mhz']['max']} MHz")
    fps = rep.get("fps") or {}
    parts = [f"{label} {fps[key + '_median']:.1f} fps ({fps[key + '_windows']} windows)"
             for key, label in (("menu", "menus and movies"), ("light", "light scenes"), ("heavy", "open scenes"))
             if fps.get(key + "_windows")]
    if parts:
        out.append("  Median frame rate: " + ", ".join(parts))
    if len(rep.get("fps_by_status") or {}) > 1:
        out.append("  In 3D by thermal status: " + ", ".join(
            f"status {st} {v['median']:.1f} fps ({v['windows']} windows)" for st, v in rep["fps_by_status"].items()))
    if f.get("ended"):
        out.append(f"  End: {f['ended']}")
    out.append("")
    mark = {"fail": "[HOT]  ", "warn": "[WARN] ", "ok": "[OK]   ", "note": "[NOTE] "}
    for kind, text in rep["findings"]:
        out.append(mark[kind] + text)
    if rep["verdict"] == "hot":
        out.append("")
        out.append("Next: let the phone cool before the next run (screen off, out of its case, not charging), then check "
                   "the first overlay line reads thermal status 0. See research/12-fold7-heat-fix/README.md.")
    return "\n".join(out) + "\n"
