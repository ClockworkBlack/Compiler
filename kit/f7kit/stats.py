"""Frame-time statistics, pass/fail rules and A/B decisions.

floor_test is the per-minute late-frame test of research/fps/07-proving-a-30-fps-floor.md (section 1):
strict, practical, fail or void. The older verdict below is kept for comparison; it is too loose to prove a floor.

Rules come from the research: pass = median fps at the target, 1% low at least half the median,
no crash and no low-memory or phantom-process kill (report 03, section 4.2); thermal fail = GPU
clock at minute 20 below half of minute 1; A/B winner = median beats the other by more than both
5% and the inter-run IQR (report 03, B3).
"""

from __future__ import annotations

import math
import statistics
from typing import Dict, List, Optional, Sequence, Tuple

FAIL_KINDS = ("crash", "kill", "anr", "device_lost")
GAP_MS = 1000.0  # longer intervals are pauses, loads or freezes: counted, kept out of the frame statistics; the floor test fails a run on any after minute 1


def percentile(values: Sequence[float], p: float) -> Optional[float]:
    if not values:
        return None
    s = sorted(values)
    k = (len(s) - 1) * p / 100.0
    lo, hi = math.floor(k), math.ceil(k)
    return s[int(k)] if lo == hi else s[lo] + (s[hi] - s[lo]) * (k - lo)


def _r(x: Optional[float], n: int = 2) -> Optional[float]:
    return None if x is None else round(x, n)


def frame_stats(intervals_ms: Sequence[float], target_fps: Optional[float] = None, refresh_hz: float = 120.0) -> Dict:
    gaps = [x for x in intervals_ms if x > GAP_MS]
    iv = [x for x in intervals_ms if 0 < x <= GAP_MS]
    out: Dict = {"frames": len(iv), "gaps_over_1s": len(gaps)}
    if not iv:
        return out
    total_s = sum(iv) / 1000.0
    med = statistics.median(iv)
    p99, p999 = percentile(iv, 99), percentile(iv, 99.9)
    out.update(
        seconds=_r(total_s, 1),
        avg_fps=_r(len(iv) / total_s if total_s else None, 1),
        median_fps=_r(1000.0 / med, 1),
        low1_fps=_r(1000.0 / p99, 1) if p99 else None,
        low01_fps=_r(1000.0 / p999, 1) if p999 else None,
        frametime_p50_ms=_r(med),
        frametime_p95_ms=_r(percentile(iv, 95)),
        frametime_p99_ms=_r(p99),
        frametime_max_ms=_r(max(iv)),
        frametime_stdev_ms=_r(statistics.pstdev(iv)),
    )
    expected = 1000.0 / target_fps if target_fps else med
    out["stutters"] = sum(1 for x in iv if x > 2 * expected)
    out["stutters_per_min"] = _r(out["stutters"] / (total_s / 60.0), 2) if total_s else None
    if target_fps:
        tol = 500.0 / refresh_hz  # half a refresh period
        out["on_pace_pct"] = _r(100.0 * sum(1 for x in iv if abs(x - expected) <= tol) / len(iv), 1)
    return out


def per_minute(times_s: Sequence[float], intervals_ms: Sequence[float]) -> List[Dict]:
    """Splits frames by minute of the run (times_s = seconds from the start, one per interval)."""
    buckets: Dict[int, List[float]] = {}
    for t, x in zip(times_s, intervals_ms):
        if 0 < x <= GAP_MS:
            buckets.setdefault(int(t // 60), []).append(x)
    out = []
    for m in sorted(buckets):
        iv = buckets[m]
        p99 = percentile(iv, 99)
        out.append({"minute": m + 1, "frames": len(iv), "median_fps": _r(1000.0 / statistics.median(iv), 1),
                    "low1_fps": _r(1000.0 / p99, 1) if p99 else None})
    return out


FLOOR_MIN_MINUTES = 20  # a floor verdict needs this much play (report 07, section 5: 30 for a verdict, 20 at the least)


def late_line_ms(target_fps: float, refresh_hz: float = 120.0) -> float:
    """A frame is late past one frame at the target plus half a refresh: 37.5 ms at 30 fps on 120 Hz (report 07, section 1)."""
    return 1000.0 / target_fps + 500.0 / refresh_hz


def wilson(k: int, n: int, z: float = 1.96) -> Tuple[Optional[float], Optional[float]]:
    """The Wilson score interval of a share k / n, in per cent (95 % by default)."""
    if n <= 0:
        return None, None
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return _r(100.0 * max(0.0, c - h), 2), _r(100.0 * min(1.0, c + h), 2)


def late_events(intervals_ms: Sequence[float], line_ms: float) -> int:
    """Runs of late frames: one step-up of about 30 late frames in a row is one event, not 30 (report 13)."""
    n, prev = 0, False
    for x in intervals_ms:
        late = x > line_ms
        if late and not prev:
            n += 1
        prev = late
    return n


def floor_test(times_s: Sequence[float], intervals_ms: Sequence[float], target_fps: Optional[float],
               refresh_hz: float = 120.0, overruns: int = 0, charging: bool = False,
               min_minutes: int = FLOOR_MIN_MINUTES, warm_start: Optional[str] = None) -> Dict:
    """The late-frame test of research/fps/07-proving-a-30-fps-floor.md, section 1, over minutes 2 to the end.

    strict ("locked"): at most 1% late in every minute, P99.9 at most 50 ms, no frame over 100 ms, the median within
    0.5 ms of the target's frame time in every minute, the on-pace share of the last five minutes within 1 point of
    minutes 2-6 (runs of 30 minutes or more).
    practical ("holds"): at most 5% late overall and 10% in any minute, P99 at most 50 ms, at most 2 frames over
    66.7 ms a minute on average, a median of at least target - 1 fps in every minute, at most 10% of play time in
    late frames, and no interval over 1 s (GAP_MS) after the first minute.
    An interval over 1 s in minutes 2 on is a freeze and fails the floor, strict and practical alike (the owner's call
    of 4 Dec 2026; report 07 had set such gaps aside as loads and pauses). The frame data cannot tell a load or a pause
    from a freeze, so a route that loads in the judged minutes fails too.
    void: no target, under min_minutes of judged play, frames lost between polls, external power during the run, or a
    start that failed the start check (warm_start holds why: f7 ab and f7 repeat with --start-check void).
    A last minute that ends more than 1 s short of its end (the capture's last seconds) is not judged: `stub_minute`
    names it, with its frames and seconds (since 8 Dec 2026; it counted as a judged minute before, D20.72).
    Step-down events are not in the frame data: read them from the app's log (Banana Native's `frame step:` lines).
    """
    out: Dict = {"result": "void", "reasons": [], "minutes": []}
    if not target_fps:
        out["reasons"].append("no target frame rate: pass --target 30")
        return out
    line = late_line_ms(target_fps, refresh_hz)
    on_ms, tol = 1000.0 / target_fps, 500.0 / refresh_hz
    out["late_line_ms"] = round(line, 1)
    buckets: Dict[int, List[float]] = {}
    last_t: Dict[int, float] = {}           # each minute's last frame time
    gap_list: List[Tuple[int, float]] = []  # (minute, interval in ms) of each interval over GAP_MS after the first minute
    for t, x in zip(times_s, intervals_ms):
        if t < 60:
            continue  # the first minute is left out
        if x > GAP_MS:
            gap_list.append((int(t // 60) + 1, x))
            continue
        if x > 0:
            buckets.setdefault(int(t // 60), []).append(x)
            last_t[int(t // 60)] = max(t, last_t.get(int(t // 60), t))
    # A last minute that ends more than GAP_MS before its end is a stub (a capture's last few seconds), not a judged
    # minute: its few frames could swing a minute's late share, and it would count as a whole judged minute (D20.72,
    # D20.97). Its frames are left out like minute 1's. A whole last minute ends within GAP_MS of its end, or a gap
    # over 1 s, which fails the floor anyway, would follow it.
    # The capture's end is its last frame, a gap's frame included: a freeze that ends the run covers its minute and
    # fails the floor, and must not turn that minute into a stub (a whole minute dropped, the run VOID, not FAIL).
    t_end = max(times_s) if len(times_s) else 0.0
    if buckets:
        m_last = max(buckets)
        if t_end < (m_last + 1) * 60 - GAP_MS / 1000.0:
            stub = buckets.pop(m_last)
            out["stub_minute"] = {"minute": m_last + 1, "frames": len(stub),
                                  "seconds": _r(t_end - m_last * 60, 1)}
    gaps = len(gap_list)
    out["gaps_over_1s"] = gaps
    out["longest_gap_ms"] = _r(max(x for _, x in gap_list), 1) if gap_list else None
    iv = [x for m in sorted(buckets) for x in buckets[m]]
    for m in sorted(buckets):
        b = buckets[m]
        late = sum(1 for x in b if x > line)
        out["minutes"].append({"minute": m + 1, "frames": len(b), "late_pct": _r(100.0 * late / len(b), 1),
                               "median_ms": _r(statistics.median(b)), "over_66_7": sum(1 for x in b if x > 66.7),
                               "on_pace_pct": _r(100.0 * sum(1 for x in b if abs(x - on_ms) <= tol) / len(b), 1)})
    judged_min = len(buckets)
    out["judged_minutes"] = judged_min
    freeze = None
    if gap_list:
        # a freeze fails the floor (the owner's call, 4 Dec 2026); a load or a pause looks the same in the frame data
        worst = max(gap_list, key=lambda g: g[1])
        freeze = (f"{gaps} interval{'s' if gaps != 1 else ''} over 1 s after the first minute (longest "
                  f"{worst[1] / 1000:.1f} s, in minute {worst[0]}): a freeze fails the floor, and a load or a "
                  "pause looks the same in the frame data, so keep both out of minutes 2 on")
    if not iv:
        out["reasons"].append("no whole minute of frames after the first minute" if "stub_minute" in out
                              else "no frames after the first minute")
        if warm_start:
            out["reasons"].append(f"the run started warm (the start check failed: {warm_start})")
        if freeze:
            out["reasons"].append(freeze)
        return out
    late_all = sum(1 for x in iv if x > line)
    out["late_pct"] = _r(100.0 * late_all / len(iv), 2)
    # report 13 (research/13-measurement-gaps, finding 5): the late share's 95 % interval, and late events beside
    # late frames, since a single step-up can fail a strict minute on its own
    out["late_pct_95"] = list(wilson(late_all, len(iv)))
    out["late_events"] = late_events(iv, line)
    for m in sorted(buckets):
        mm = next(x for x in out["minutes"] if x["minute"] == m + 1)
        mm["late_events"] = late_events(buckets[m], line)
    out["worst_minute_late_pct"] = max(m["late_pct"] for m in out["minutes"])
    out["p99_ms"], out["p999_ms"] = _r(percentile(iv, 99)), _r(percentile(iv, 99.9))
    out["max_ms"] = _r(max(iv))
    out["over_66_7_per_min"] = _r(sum(m["over_66_7"] for m in out["minutes"]) / judged_min, 2)
    out["late_time_pct"] = _r(100.0 * sum(x for x in iv if x > line) / sum(iv), 1)
    void = []
    if judged_min < min_minutes:
        void.append(f"only {judged_min} judged minutes (minutes 2 on); a verdict needs {min_minutes}")
    if overruns:
        void.append(f"{overruns} frame window overrun(s): frames were lost between polls")
    if warm_start:
        void.append(f"the run started warm (the start check failed: {warm_start})")
    if charging:
        void.append("the phone was on external power during the run")
    strict_fail, prac_fail = [], ([freeze] if freeze else [])
    if any(m["late_pct"] > 1 for m in out["minutes"]):
        strict_fail.append(f"a minute had {out['worst_minute_late_pct']}% late frames (strict: 1%)")
    if out["p999_ms"] > 50:
        strict_fail.append(f"P99.9 {out['p999_ms']} ms (strict: 50)")
    if out["max_ms"] > 100:
        strict_fail.append(f"a {out['max_ms']} ms frame (strict: none over 100 ms)")
    if any(abs(m["median_ms"] - on_ms) > 0.5 for m in out["minutes"]):
        strict_fail.append(f"a minute's median was off {on_ms:.1f} ms by more than 0.5")
    ms = out["minutes"]
    if judged_min >= 29:
        first = [m["on_pace_pct"] for m in ms[:5]]
        last = [m["on_pace_pct"] for m in ms[-5:]]
        drop = statistics.mean(first) - statistics.mean(last)
        out["on_pace_drop_points"] = _r(drop, 1)
        if drop > 1:
            strict_fail.append(f"on-pace share fell {out['on_pace_drop_points']} points from the first to the last five minutes (strict: 1)")
    if out["late_pct"] > 5:
        prac_fail.append(f"{out['late_pct']}% late frames overall (practical: 5%)")
    if out["worst_minute_late_pct"] > 10:
        prac_fail.append(f"a minute had {out['worst_minute_late_pct']}% late frames (practical: 10%)")
    if out["p99_ms"] > 50:
        prac_fail.append(f"P99 {out['p99_ms']} ms (practical: 50)")
    if out["over_66_7_per_min"] > 2:
        prac_fail.append(f"{out['over_66_7_per_min']} frames over 66.7 ms a minute (practical: 2)")
    slow = [m["minute"] for m in ms if 1000.0 / m["median_ms"] < target_fps - 1]
    if slow:
        prac_fail.append(f"median under {target_fps - 1:g} fps in minute(s) {', '.join(map(str, slow[:6]))}")
    if out["late_time_pct"] > 10:
        prac_fail.append(f"{out['late_time_pct']}% of play time in late frames (practical: 10%)")
    if void:
        out["result"], out["reasons"] = "void", void + (prac_fail or strict_fail)
    elif prac_fail:
        out["result"], out["reasons"] = "fail", prac_fail
    elif strict_fail:
        out["result"], out["reasons"] = "practical", ["holds 30 but not locked: " + "; ".join(strict_fail)]
    else:
        out["result"], out["reasons"] = "strict", [f"locked: at most 1% late frames (over {line:.1f} ms) in every minute"]
    out["reasons"].append("check the app's log for frame step-down events (not in the frame data)")
    return out


def sustained_ratio(minutes: List[Dict]) -> Optional[float]:
    """Median fps of the last fifth of the run over the first fifth (1.0 = no drop)."""
    if len(minutes) < 3:
        return None
    n = max(1, len(minutes) // 5)
    first = statistics.median(m["median_fps"] for m in minutes[:n])
    last = statistics.median(m["median_fps"] for m in minutes[-n:])
    return _r(last / first, 3) if first else None


def verdict(summary: Dict, target_fps: Optional[float]) -> Dict:
    f = summary.get("frames", {})
    reasons, ok = [], True
    if not f.get("frames"):
        return {"pass": False, "reasons": ["no frames captured: check the layer name and that the game was on screen"]}
    if target_fps and (f.get("median_fps") or 0) < target_fps - 1:
        ok = False
        reasons.append(f"median {f.get('median_fps')} fps is below the {target_fps:g} fps target")
    if f.get("low1_fps") and f.get("median_fps") and f["low1_fps"] < 0.5 * f["median_fps"]:
        ok = False
        reasons.append(f"1% low {f['low1_fps']} fps is under half the median")
    ev = summary.get("events", {})
    for kind in FAIL_KINDS:
        if ev.get(kind):
            ok = False
            reasons.append(f"{ev[kind]} {kind} event(s) in the log")
    thermal = summary.get("thermal", {})
    if thermal.get("gpu_fail"):
        reasons.append("thermal fail: GPU clock at minute 20 under half of minute 1")
    if ok:
        reasons.append("median at target, 1% low above half the median, no crash or kill seen")
    return {"pass": ok, "reasons": reasons}


REPEAT_METRICS = ("median_fps", "low1_fps")
MIN_RUNS_FOR_WINNER = 4   # three per arm cannot get below p = 0.10; four can (0.029): report 13, finding 6
CAPPED_SKIP = {"low1_fps"}   # under a cap the 1 % low can read only 30, 24 or 20 (report 13, finding 6)


def _capped(runs: List[Dict]) -> bool:
    return any((r.get("run") or {}).get("target_fps") for r in runs)


def repeatability(runs: List[Dict], tolerance_pct: float = 5.0, metrics: Sequence[str] = REPEAT_METRICS) -> Dict:
    """Checks that runs of one unchanged setup agree: report 11's acceptance test for the harness itself.

    For each metric the spread is (max - min) / median of the per-run values, in percent. The setup passes
    when every metric's spread is within the tolerance. Until it passes, A/B differences smaller than the
    spread cannot be told apart from noise.
    """
    out: Dict = {"tolerance_pct": tolerance_pct, "runs": len(runs), "metrics": {}}
    ok = True
    if _capped(runs):
        metrics = [m for m in metrics if m not in CAPPED_SKIP]
        out["skipped"] = sorted(CAPPED_SKIP)
    for metric in metrics:
        vals = [r["frames"][metric] for r in runs if r.get("frames", {}).get(metric) is not None]
        if len(vals) < 2:
            out["metrics"][metric] = {"values": vals, "spread_pct": None, "pass": False}
            ok = False
            continue
        med = statistics.median(vals)
        spread = 100.0 * (max(vals) - min(vals)) / med if med else float("inf")
        passed = spread <= tolerance_pct
        ok = ok and passed
        out["metrics"][metric] = {"values": vals, "median": _r(med, 2), "spread_pct": _r(spread, 1), "pass": passed}
    crashed = sum(1 for r in runs if any(r.get("events", {}).get(k) for k in FAIL_KINDS))
    out["runs_with_crash_or_kill"] = crashed
    if crashed:
        ok = False
    out["pass"] = ok
    if len(runs) < 2:
        out["decision"] = "needs at least 2 runs"
    elif ok:
        out["decision"] = (f"repeatable: runs agree within {tolerance_pct:g}%, so A/B differences above "
                           f"{tolerance_pct:g}% on this scene can be trusted")
    else:
        worst = max((m["spread_pct"] or 0 for m in out["metrics"].values()), default=0)
        out["decision"] = (f"not repeatable yet (spread {worst:g}%"
                           + (f", {crashed} run(s) crashed or were killed" if crashed else "")
                           + "): fix the scene, start temperature or connection before trusting A/B results")
    return out


# What an A/B is judged on, the floor's late-frame share first: under a cap both arms' medians read the cap
# (FPS 07, section 3, gap 7). late_pct comes from each run's floor block, the rest from its frames block.
AB_METRICS = ("late_pct", "median_fps", "low1_fps", "frametime_stdev_ms", "on_pace_pct")
LOWER_IS_BETTER = {"late_pct", "frametime_stdev_ms"}


def _run_value(r: Dict, metric: str):
    block = r.get("floor") if metric == "late_pct" else r.get("frames")
    return (block or {}).get(metric)


def compare(a_runs: List[Dict], b_runs: List[Dict], metric: str = "median_fps") -> Dict:
    """Compares two arms by their per-run values. Higher wins, except for LOWER_IS_BETTER metrics."""
    if metric in CAPPED_SKIP and _capped(list(a_runs) + list(b_runs)):
        return {"metric": metric, "decision": "not judged under a cap (the 1% low reads only 30, 24 or 20)"}
    av = [_run_value(r, metric) for r in a_runs if _run_value(r, metric) is not None]
    bv = [_run_value(r, metric) for r in b_runs if _run_value(r, metric) is not None]
    if not av or not bv:
        return {"decision": "not enough runs with frames", "a": av, "b": bv}
    am, bm = statistics.median(av), statistics.median(bv)

    def iqr(v: List[float]) -> float:
        return (percentile(v, 75) or 0) - (percentile(v, 25) or 0)

    spread = max(iqr(av), iqr(bv))
    diff = bm - am
    pct = 100.0 * diff / am if am else 0.0
    if abs(pct) > 5 and abs(diff) > spread:
        ahead = "B" if (diff > 0) != (metric in LOWER_IS_BETTER) else "A"
        if min(len(av), len(bv)) >= MIN_RUNS_FOR_WINNER:
            decision = f"{ahead} wins"
        else:
            decision = (f"{ahead} ahead, no winner: fewer than {MIN_RUNS_FOR_WINNER} runs per arm "
                        "(three cannot get below p = 0.10)")
    else:
        decision = "no clear difference (within 5% or within run-to-run spread)"
    return {"metric": metric, "a_median": _r(am, 2), "b_median": _r(bm, 2), "diff": _r(diff, 2), "diff_pct": _r(pct, 1),
            "iqr": _r(spread, 2), "a_runs": av, "b_runs": bv, "decision": decision}
