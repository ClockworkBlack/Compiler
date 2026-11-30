"""Frame-time statistics, pass/fail rules and A/B decisions.

Rules come from the research: pass = median fps at the target, 1% low at least half the median,
no crash and no low-memory or phantom-process kill (report 03, section 4.2); thermal fail = GPU
clock at minute 20 below half of minute 1; A/B winner = median beats the other by more than both
5% and the inter-run IQR (report 03, B3).
"""

from __future__ import annotations

import math
import statistics
from typing import Dict, List, Optional, Sequence

FAIL_KINDS = ("crash", "kill", "anr", "device_lost")
GAP_MS = 1000.0  # longer intervals are pauses or loads: counted, kept out of the frame statistics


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


def repeatability(runs: List[Dict], tolerance_pct: float = 5.0, metrics: Sequence[str] = REPEAT_METRICS) -> Dict:
    """Checks that runs of one unchanged setup agree: report 11's acceptance test for the harness itself.

    For each metric the spread is (max - min) / median of the per-run values, in percent. The setup passes
    when every metric's spread is within the tolerance. Until it passes, A/B differences smaller than the
    spread cannot be told apart from noise.
    """
    out: Dict = {"tolerance_pct": tolerance_pct, "runs": len(runs), "metrics": {}}
    ok = True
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


def compare(a_runs: List[Dict], b_runs: List[Dict], metric: str = "median_fps") -> Dict:
    """Compares two arms by their per-run values (each run's summary 'frames' block)."""
    av = [r["frames"][metric] for r in a_runs if r.get("frames", {}).get(metric) is not None]
    bv = [r["frames"][metric] for r in b_runs if r.get("frames", {}).get(metric) is not None]
    if not av or not bv:
        return {"decision": "not enough runs with frames", "a": av, "b": bv}
    am, bm = statistics.median(av), statistics.median(bv)

    def iqr(v: List[float]) -> float:
        return (percentile(v, 75) or 0) - (percentile(v, 25) or 0)

    spread = max(iqr(av), iqr(bv))
    diff = bm - am
    pct = 100.0 * diff / am if am else 0.0
    if abs(pct) > 5 and abs(diff) > spread:
        decision = "B wins" if diff > 0 else "A wins"
    else:
        decision = "no clear difference (within 5% or within run-to-run spread)"
    if len(av) < 3 or len(bv) < 3:
        decision += "; fewer than 3 runs per arm, treat as a hint"
    return {"metric": metric, "a_median": _r(am, 2), "b_median": _r(bm, 2), "diff": _r(diff, 2), "diff_pct": _r(pct, 1),
            "iqr": _r(spread, 2), "a_runs": av, "b_runs": bv, "decision": decision}
