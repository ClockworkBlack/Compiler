"""Python twin of GameNative's adaptive FPS cap as patched by kit/gamenative (patch 0001).

It mirrors AdaptiveFpsCap.kt line for line, so tests can check both agree, and so a bench
trace can be replayed to see where the cap would have stepped. The replay is open-loop: under a
lower cap the frame rate is taken as min(recorded fps, cap), and headroom comes from the skin
temperature, not the platform's 10 s forecast. Treat it as a guide for tuning thresholds.
"""

from __future__ import annotations

import csv
import json
import math
import os
from dataclasses import dataclass, replace
from typing import Dict, List, Optional, Tuple

TRIGGER_REASON = "fps:deficit"
RECOVERY_PROBE_REASON = "recovery:probe"
RECOVERY_COMMIT_REASON = "recovery:commit"
RECOVERY_REDOWN_REASON = "recovery:redown"
THERMAL_REASON = "thermal:headroom"

CYCLES_BEFORE_STEP = 30
HEADROOM_CYCLES_BEFORE_PROBE = 60
PROBE_WATCH_CYCLES = 15
PROBE_GRACE_CYCLES = 3
HEADROOM_FPS_MARGIN = 1.0
DEFICIT_FPS_MARGIN = 3.0
THERMAL_STEP_HEADROOM = 0.80
THERMAL_PROBE_BLOCK_HEADROOM = 0.75
THERMAL_CYCLES_BEFORE_STEP = 20
THERMAL_BACKOFF_CYCLES = 300
THERMAL_DWELL_CYCLES = 120
MIN_CAP_FPS = 20
BACKOFF_CYCLES = [300, 600, 1200]

ACTION_DOWN, ACTION_UP, ACTION_PROBE, ACTION_REDOWN = "cap:down", "cap:up", "cap:probe", "cap:redown"


def _java_round(x: float) -> int:
    return int(math.floor(x + 0.5))


def ladder_for(user_cap: int, refresh_hz: int = 0) -> List[int]:
    if user_cap < MIN_CAP_FPS:
        return []
    if refresh_hz <= 0:
        rungs = [user_cap, _java_round(user_cap * 3 / 4), _java_round(user_cap / 2)]
        out: List[int] = []
        for r in rungs:
            if r not in out:
                out.append(r)
        return [r for r in out if r >= MIN_CAP_FPS]
    divisors = [refresh_hz // n for n in range(1, refresh_hz // MIN_CAP_FPS + 1) if refresh_hz % n == 0]
    divisors = [d for d in divisors if MIN_CAP_FPS <= d < user_cap]
    out = [user_cap]
    for d in divisors:
        if d not in out:
            out.append(d)
    return out


@dataclass(frozen=True)
class Change:
    from_fps: int
    to_fps: int
    rung_index: int
    action: str
    reason: str
    trigger_cycles: int
    requires_apply: bool = True
    open_all_clocks: bool = False


class AdaptiveFpsCap:
    def __init__(self):
        self.ladder: List[int] = []
        self.last_applied = None
        self.headroom_cycles = 0
        self.thermal_cycles = 0
        self.thermal_dwell = 0
        self.ladder_refresh = 0
        self.probe_watch = 0
        self.probe_failures = 0
        self.user_cap = 0
        self.rung = 0
        self.trigger_cycles = 0
        self.backoff = 0
        self.ladder_builds = 0

    @property
    def effective_cap(self) -> int:
        return self.ladder[self.rung] if 0 <= self.rung < len(self.ladder) else self.user_cap

    def observe_cap(self, cap: int, refresh_hz: int = 0) -> None:
        if cap == self.last_applied:
            if refresh_hz > 0 and refresh_hz != self.ladder_refresh and self.rung == 0:
                self.ladder_refresh = refresh_hz
                self.ladder = ladder_for(self.user_cap, refresh_hz)
                self.ladder_builds += 1
            return
        self.last_applied = cap
        self.user_cap = cap
        self.ladder_refresh = refresh_hz
        self.ladder = ladder_for(cap, refresh_hz)
        self.ladder_builds += 1
        self.rung = 0
        self.trigger_cycles = 0
        self.thermal_cycles = 0
        self.thermal_dwell = 0
        self.headroom_cycles = self.probe_watch = self.probe_failures = self.backoff = 0

    def on_cycle(self, fps: float, clocks_open: bool = True, clock_headroom: bool = True,
                 thermal_headroom: Optional[float] = None) -> Optional[Change]:
        if len(self.ladder) < 2:
            self.trigger_cycles = self.headroom_cycles = self.thermal_cycles = 0
            return None
        if self.backoff > 0:
            self.backoff -= 1
        if self.thermal_dwell > 0:
            self.thermal_dwell -= 1
        hot = thermal_headroom is not None and math.isfinite(thermal_headroom) and thermal_headroom >= THERMAL_STEP_HEADROOM
        self.thermal_cycles = self.thermal_cycles + 1 if hot else 0
        if self.thermal_cycles >= THERMAL_CYCLES_BEFORE_STEP and self.thermal_dwell == 0:
            cycles = self.thermal_cycles
            self.thermal_cycles = 0
            ch = self._change_to(self.rung + 1, THERMAL_REASON, cycles)
            if ch:
                return ch
        below = fps < self.effective_cap - DEFICIT_FPS_MARGIN
        if self.probe_watch > 0:
            return self._watch_probe(below)
        if below and clocks_open:
            self.headroom_cycles = 0
            self.trigger_cycles += 1
            if self.trigger_cycles < CYCLES_BEFORE_STEP:
                return None
            cycles = self.trigger_cycles
            self.trigger_cycles = 0
            return self._change_to(self.rung + 1, TRIGGER_REASON, cycles)
        self.trigger_cycles = 0
        return self._recovery_probe(fps, clock_headroom, thermal_headroom)

    def commit(self, ch: Change) -> None:
        self.rung = ch.rung_index
        self.last_applied = ch.to_fps
        self.trigger_cycles = 0
        self.headroom_cycles = 0
        if ch.reason == THERMAL_REASON:
            self.thermal_cycles = 0
            self.thermal_dwell = THERMAL_DWELL_CYCLES
            self.probe_watch = 0
            self.backoff = max(self.backoff, THERMAL_BACKOFF_CYCLES)
        elif ch.action == ACTION_PROBE:
            self.probe_watch = PROBE_WATCH_CYCLES
        elif ch.action == ACTION_REDOWN:
            self.probe_watch = 0
            self.probe_failures += 1
            self.backoff = BACKOFF_CYCLES[min(max(self.probe_failures - 1, 0), len(BACKOFF_CYCLES) - 1)]
        elif ch.reason == RECOVERY_COMMIT_REASON:
            self.probe_watch = self.probe_failures = self.backoff = 0
        elif ch.action == ACTION_DOWN and ch.reason == TRIGGER_REASON:
            self.probe_failures = self.backoff = 0

    def _watch_probe(self, below: bool) -> Optional[Change]:
        watch_cycle = PROBE_WATCH_CYCLES - self.probe_watch + 1
        if below and watch_cycle > PROBE_GRACE_CYCLES:
            self.trigger_cycles = 0
            ch = self._change_to(self.rung + 1, RECOVERY_REDOWN_REASON, watch_cycle)
            return replace(ch, action=ACTION_REDOWN) if ch else None
        self.probe_watch -= 1
        if self.probe_watch > 0:
            return None
        return Change(self.effective_cap, self.effective_cap, self.rung, ACTION_UP, RECOVERY_COMMIT_REASON,
                      PROBE_WATCH_CYCLES, requires_apply=False)

    def _recovery_probe(self, fps: float, clock_headroom: bool, thermal_headroom: Optional[float]) -> Optional[Change]:
        if self.rung <= 0 or not self._has_headroom(fps, clock_headroom, thermal_headroom):
            self.headroom_cycles = 0
            return None
        self.headroom_cycles += 1
        if self.backoff > 0 or self.headroom_cycles < HEADROOM_CYCLES_BEFORE_PROBE:
            return None
        cycles = self.headroom_cycles
        self.headroom_cycles = 0
        ch = self._change_to(self.rung - 1, RECOVERY_PROBE_REASON, cycles)
        return replace(ch, action=ACTION_PROBE, open_all_clocks=True) if ch else None

    def _has_headroom(self, fps: float, clock_headroom: bool, thermal_headroom: Optional[float]) -> bool:
        if fps < self.effective_cap - HEADROOM_FPS_MARGIN:
            return False
        if thermal_headroom is not None and math.isfinite(thermal_headroom) and thermal_headroom >= THERMAL_PROBE_BLOCK_HEADROOM:
            return False
        return clock_headroom

    def _change_to(self, idx: int, reason: str, cycles: int) -> Optional[Change]:
        if not (0 <= idx < len(self.ladder)):
            return None
        frm, to = self.effective_cap, self.ladder[idx]
        if to == frm:
            return None
        return Change(frm, to, idx, ACTION_UP if to > frm else ACTION_DOWN, reason, cycles)


# ── replay a bench run ───────────────────────────────────────────────────────

def trace_from_run(run_dir: str) -> List[Tuple[float, Optional[float]]]:
    """Per-second (fps, approximate headroom) from a bench folder."""
    counts: Dict[int, int] = {}
    with open(os.path.join(run_dir, "frames.csv"), encoding="utf-8") as fh:
        for row in csv.DictReader(fh):
            if float(row["interval_ms"]) <= 1000:
                counts[int(float(row["t_s"]))] = counts.get(int(float(row["t_s"])), 0) + 1
    head: List[Tuple[float, Optional[float]]] = []
    p = os.path.join(run_dir, "samples.jsonl")
    if os.path.isfile(p):
        with open(p, encoding="utf-8") as fh:
            for ln in fh:
                try:
                    smp = json.loads(ln)
                except ValueError:
                    continue
                head.append((smp.get("t", 0.0), smp.get("headroom_approx")))
    out, hi, cur = [], 0, None
    for sec in range(max(counts) + 1 if counts else 0):
        while hi < len(head) and head[hi][0] <= sec:
            cur = head[hi][1]
            hi += 1
        out.append((float(counts.get(sec, 0)), cur))
    return out


def replay(trace: List[Tuple[float, Optional[float]]], user_cap: int, refresh_hz: int = 120) -> Dict:
    cap = AdaptiveFpsCap()
    cap.observe_cap(user_cap, refresh_hz)
    changes, timeline = [], []
    for sec, (fps, head) in enumerate(trace):
        sim_fps = min(fps, cap.effective_cap)
        ch = cap.on_cycle(sim_fps, thermal_headroom=head)
        if ch:
            cap.commit(ch)
            changes.append({"t": sec, "from": ch.from_fps, "to": ch.to_fps, "action": ch.action, "reason": ch.reason,
                            "headroom": head, "fps": fps})
        timeline.append(cap.effective_cap)
    seconds_at = {}
    for c in timeline:
        seconds_at[c] = seconds_at.get(c, 0) + 1
    return {"ladder": ladder_for(user_cap, refresh_hz), "changes": changes, "seconds_at_cap": seconds_at,
            "final_cap": cap.effective_cap}
