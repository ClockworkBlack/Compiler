"""GameNative's run file: what the game's menu › Export last run metrics writes, read and judged like a session log.

GameNative keeps one JSON file a run in the container (`.gamenative/runs/<time>.json`, the newest 30) and the menu
item copies the newest one out as `<game>_last_run.json`, with `recorded_at_ms` and a `device` block added. The field
names below were read in GameNative's `SessionReport.kt` on master (8 Dec 2026; research/gamenative/06 and 08, step
2). No exported file from the owner's phone has been read yet, and the installed 1.4.1 may write fewer fields, so the
reader is tolerant: every field is optional, unknown fields are ignored, a field may sit one level down (for example
inside `device`), and a CSV export (one header row and one data row, or two columns of name and value) is read too,
with `fps_by_5min` as a JSON list or numbers separated by `;`, `|` or spaces.

Fields it uses:
  thermal_transitions   [{"t": seconds from the start, "status": Android's thermal status}], the first at t 0
  time_to_throttle_s    seconds to the first status 2 (moderate) or worse; thermal_peak, the worst status
  thermal_status, thermal_headroom   at the exit
  battery_temp_start_c, battery_temp_c   the battery at the start and at the exit
  charging_start, charging   plugged in (any source) at the start and at the exit
  battery_start_pct, battery_end_pct
  display_refresh_hz    the panel's rate at the exit; fps_cap_configured, the FPS limiter (0 = off)
  fps_by_5min           the mean of once-a-second readings in each five minutes
  frame_p50_ms, frame_p99_ms, frame_p99_clamped, total_frames, main_window_class, exit_reason, recorded_at_ms
  build_fingerprint     personal: take it out before the file goes anywhere public

What it cannot give: a floor verdict. The file holds no frame-by-frame times, and the launcher, menus and loading
screens count with play (research/fps/07, section 2). `f7 bench` gives the verdict; this file gives the start state,
the charger, the panel rate and the shape of the session without adb.
"""

from __future__ import annotations

import csv
import io
import json
import re
import time
from typing import Dict, List, Optional

from .heatlog import START_OK_BATTERY_C, START_HOT_STATUS, SEVERE_STATUS, pass_mark
from .thermal import status_name

KNOWN = ("thermal_transitions", "time_to_throttle_s", "thermal_peak", "thermal_status", "thermal_headroom",
         "battery_temp_start_c", "battery_temp_c", "charging_start", "charging", "battery_start_pct", "battery_end_pct",
         "display_refresh_hz", "fps_cap_configured", "fps_by_5min", "frame_p50_ms", "frame_p99_ms",
         "frame_p99_clamped", "total_frames", "main_window_class", "exit_reason", "recorded_at_ms",
         "build_fingerprint", "avg_fps")
PERSONAL = ("build_fingerprint",)


class RunFileError(ValueError):
    pass


def _value(text: str):
    """A CSV cell as JSON when it is JSON (a list, a number, true), else as text."""
    t = (text or "").strip()
    if not t:
        return None
    try:
        return json.loads(t)
    except ValueError:
        return t


def parse(text: str) -> Dict:
    """The run file's fields, flat: JSON first, then CSV. Raises RunFileError when neither holds a known field."""
    text = text.lstrip("﻿")
    run: Optional[Dict] = None
    try:
        obj = json.loads(text)
        if isinstance(obj, dict):
            run = obj
    except ValueError:
        rows = list(csv.reader(io.StringIO(text)))
        rows = [r for r in rows if any(c.strip() for c in r)]
        if rows and len(rows[0]) == 2 and all(len(r) == 2 for r in rows) and not any(
                rows[0][1].strip() == k for k in KNOWN):
            run = {r[0].strip(): _value(r[1]) for r in rows}          # name, value
        elif len(rows) >= 2:
            run = {k.strip(): _value(v) for k, v in zip(rows[0], rows[1])}
    if not run:
        raise RunFileError("not a GameNative run file: neither a JSON object nor a CSV table")
    flat = dict(run)
    for k, v in run.items():                      # one level down (the export's device block, or a wrapper)
        if isinstance(v, dict):
            for kk, vv in v.items():
                flat.setdefault(kk, vv)
    if not any(k in flat for k in KNOWN):
        raise RunFileError("no GameNative run fields in it (thermal_transitions, fps_by_5min, display_refresh_hz ...): "
                           "use the file from the game's menu › Export last run metrics")
    return flat


def _num(v) -> Optional[float]:
    if isinstance(v, bool):
        return None
    if isinstance(v, (int, float)):
        return float(v)
    if isinstance(v, str) and re.fullmatch(r"-?\d+(?:\.\d+)?", v.strip()):
        return float(v)
    return None


def _bool(v) -> Optional[bool]:
    if isinstance(v, bool):
        return v
    if isinstance(v, str) and v.strip().lower() in ("true", "false", "1", "0"):
        return v.strip().lower() in ("true", "1")
    if isinstance(v, (int, float)):
        return bool(v)
    return None


def _list(v) -> List[float]:
    if isinstance(v, list):
        return [x for x in (_num(i) for i in v) if x is not None]
    if isinstance(v, str):
        return [float(x) for x in re.findall(r"-?\d+(?:\.\d+)?", v)]
    return []


def _transitions(v) -> List[Dict]:
    out = []
    if isinstance(v, str):
        try:
            v = json.loads(v)
        except ValueError:
            return []
    for item in v if isinstance(v, list) else []:
        if isinstance(item, dict):
            t, st = _num(item.get("t")), _num(item.get("status"))
        elif isinstance(item, (list, tuple)) and len(item) == 2:
            t, st = _num(item[0]), _num(item[1])
        else:
            continue
        if t is not None and st is not None:
            out.append({"t": t, "status": int(st)})
    return out


def _clock(s: float) -> str:
    return f"{s:.0f} s" if s < 120 else f"{s / 60:.1f} min"


def analyze(run: Dict, target: Optional[float] = None) -> Dict:
    """Findings, most of them about the start, and a heat verdict as `heat log` gives one: HOT, WARM, COOL, NO-DATA."""
    rep: Dict = {"findings": [], "verdict": "no-data", "fields": sorted(k for k in KNOWN if k in run)}
    add = rep["findings"].append
    trans = _transitions(run.get("thermal_transitions"))
    start_status = trans[0]["status"] if trans and trans[0]["t"] <= 5 else None
    bat0 = _num(run.get("battery_temp_start_c"))
    plugged0 = _bool(run.get("charging_start"))
    rep["start"] = {"thermal": start_status, "battery_c": bat0, "plugged": plugged0}
    read_start = start_status is not None or bat0 is not None
    # the start
    if start_status is None:
        add(("note", "The file has no thermal status at the start (no thermal_transitions entry at 0 s), so whether "
                     "the run began cool cannot be told from it."))
    elif start_status >= START_HOT_STATUS:
        add(("fail", f"The run began hot: thermal status {start_status} ({status_name(start_status)}). Nothing in it "
                     "says what the game does on a cool phone."))
    elif start_status > 0:
        add(("warn", f"The run began warm: thermal status {start_status} ({status_name(start_status)}). Start at 0 "
                     "after `f7 heat check` says READY."))
    else:
        add(("ok", "Thermal status 0 (none) at the start."))
    if bat0 is not None:
        if bat0 > START_OK_BATTERY_C:
            add(("warn", f"The battery was {bat0:g} C at the start: a warm start (the start check asks "
                         f"{START_OK_BATTERY_C:g} C or less)."))
        else:
            add(("ok", f"Battery {bat0:g} C at the start."))
    if plugged0:
        add(("warn", "The phone was plugged in at the start (charging_start): a charger or a USB cable heats the half "
                     "that holds the chip. Play unplugged, or say in the notes that charging was paused."))
    elif _bool(run.get("charging")):
        add(("warn", "The phone was plugged in at the end of the run (charging)."))
    # during the run
    peak = _num(run.get("thermal_peak"))
    if peak is None and trans:
        peak = max(x["status"] for x in trans)
    ttt = _num(run.get("time_to_throttle_s"))
    if ttt is None and trans:
        first = next((x for x in trans if x["status"] >= START_HOT_STATUS), None)
        ttt = first["t"] if first else None
    if peak is not None:
        rep["thermal_peak"] = int(peak)
        steps = ", ".join(f"{x['status']} at {_clock(x['t'])}" for x in trans[1:7])
        if peak >= SEVERE_STATUS:
            add(("fail", f"Thermal status reached {int(peak)} ({status_name(int(peak))})"
                         + (f", status 2 first at {_clock(ttt)}" if ttt is not None else "")
                         + (f" (changes: {steps})" if steps else "") + ": the phone was throttled."))
        elif peak >= START_HOT_STATUS:
            add(("warn", f"Thermal status reached {int(peak)} ({status_name(int(peak))})"
                         + (f" after {_clock(ttt)}" if ttt is not None else "")
                         + (f" (changes: {steps})" if steps else "") + ": the phone was throttled for part of the run."))
        else:
            add(("ok", f"Thermal status stayed under {START_HOT_STATUS} (worst: {int(peak)}, {status_name(int(peak))})."))
    head = _num(run.get("thermal_headroom"))
    if head is not None:
        add(("note", f"Headroom {head:.2f} at the exit (1.0 is where severe throttling starts)."))
    bat1 = _num(run.get("battery_temp_c"))
    if bat1 is not None:
        add(("note", f"Battery {bat1:g} C at the exit" + (f" ({bat1 - bat0:+g} C over the run)." if bat0 is not None else ".")))
    # the panel and the cap
    hz = _num(run.get("display_refresh_hz"))
    cap = _num(run.get("fps_cap_configured"))
    goal = target or (cap if cap else None)
    if hz:
        text = f"The panel ran at {hz:g} Hz with GameNative in front (read at the exit)"
        if goal and round(hz) % round(goal):
            add(("warn", text + f": a cap of {goal:g} does not divide it, so frames cannot be paced evenly."))
        else:
            add(("note", text + "."))
    if cap is not None:
        add(("note", "FPS limiter: " + (f"{cap:g}." if cap else "off.")))
    # the frame rate in five-minute blocks
    fps = _list(run.get("fps_by_5min"))
    rep["fps_by_5min"] = fps
    if fps:
        shown = ", ".join(f"{x:g}" for x in fps)
        if goal:
            mark = pass_mark(goal)
            low = [i + 1 for i, x in enumerate(fps) if x < mark]
            if low:
                add(("slow", f"Frame rate by five minutes: {shown} fps; block{'s' if len(low) > 1 else ''} "
                             f"{', '.join(map(str, low))} under the pass mark of {mark:g} at a target of {goal:g}. The "
                             "first block holds the launcher, menus and loading too."))
            else:
                add(("ok", f"Frame rate by five minutes: {shown} fps, every block at or over {mark:g} (target {goal:g})."))
        else:
            add(("note", f"Frame rate by five minutes: {shown} fps (no target: pass --target, or set the FPS limiter)."))
    p50, p99 = _num(run.get("frame_p50_ms")), _num(run.get("frame_p99_ms"))
    if p99 is not None:
        add(("note", f"Frame times: median {p50:g} ms, 99th percentile {p99:g} ms" if p50 is not None
                     else f"Frame times: 99th percentile {p99:g} ms")
            if not _bool(run.get("frame_p99_clamped")) else
            ("note", f"Frame times: the 99th percentile reads {p99:g} ms, the top of GameNative's histogram, so the real "
                     "figure is higher"))
    add(("note", "No floor verdict from this file: it has no frame-by-frame times, and menus and loading count with "
                 "play. For a verdict run f7 bench --target 30 for 21 minutes or more."))
    if any(k in run and run.get(k) for k in PERSONAL):
        add(("note", "The file holds build_fingerprint, the phone's firmware fingerprint: take it out before the file "
                     "goes into the repository or anywhere public."))
    found = [k for k, _ in rep["findings"]]
    if not read_start and peak is None:
        rep["verdict"] = "no-data"
    else:
        rep["verdict"] = "hot" if "fail" in found else "warm" if "warn" in found else "cool"
    rep["facts"] = {k: run.get(k) for k in ("exit_reason", "main_window_class", "total_frames", "recorded_at_ms",
                                            "battery_start_pct", "battery_end_pct") if run.get(k) is not None}
    return rep


def format_report(rep: Dict, name: str = "") -> str:
    out = [f"GameNative run{' ' + name if name else ''}: heat verdict {rep['verdict'].upper()}"]
    f = rep.get("facts", {})
    if f.get("recorded_at_ms"):
        try:
            out.append("  Recorded: " + time.strftime("%Y-%m-%d %H:%M UTC", time.gmtime(float(f["recorded_at_ms"]) / 1000)))
        except (TypeError, ValueError, OverflowError):
            pass
    for key, label in (("main_window_class", "Main window"), ("exit_reason", "Ended"), ("total_frames", "Frames")):
        if f.get(key) is not None:
            out.append(f"  {label}: {f[key]}")
    if f.get("battery_start_pct") is not None and f.get("battery_end_pct") is not None:
        out.append(f"  Battery: {f['battery_start_pct']} % to {f['battery_end_pct']} %")
    out.append("")
    mark = {"fail": "[HOT]  ", "warn": "[WARN] ", "slow": "[SLOW] ", "ok": "[OK]   ", "note": "[NOTE] "}
    out += [mark[k] + t for k, t in rep["findings"]]
    return "\n".join(out) + "\n"
