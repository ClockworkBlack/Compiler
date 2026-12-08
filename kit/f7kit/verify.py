"""Checks of the knowledge base against its evidence, not against the reports that restate it.

    python3 kit/f7.py chain verify            # every check that needs no network
    python3 kit/f7.py chain verify --refs     # and the build refs on GitHub (git ls-remote and fetch)

The audit of 3 Dec 2026 compared each chain line with the report or log it cites: text against text. These checks
read the evidence itself and recompute what a line says: the phone's stored logs and thermal dumps through the kit's
own parser, the DirectX 12 probe's result file, the kit's code (run on made-up inputs where a line says what the code
does), the patch folders and the build refs. Each check names the lines it guards: chain IDs, staged inbox IDs while they wait (RD43,
and the STATE.md paragraphs that restate them.

A failure means the evidence no longer says what the guarded lines say. Either a line is stale (fix it, STATE.md and
research/STALE-FIXED.md in one commit) or the evidence changed on purpose (a kit fix, a new patch: change the claim
here in the same commit). A check is skipped only when it needs the network and has none, or the platform cannot run
it. Standard library only; the logs are parsed by f7kit.heatlog.
"""
from __future__ import annotations

import os
import re
import statistics
import subprocess
import sys
import time
import unittest
from dataclasses import dataclass
from pathlib import Path
from typing import Callable, Dict, List, Optional, Sequence, Tuple

from . import heatlog, log as kitlog, stats

REPO = Path(__file__).resolve().parents[2]
LOGS = "research/12-fold7-heat-fix/logs"
RUN_A = f"{LOGS}/2026-12-04-013335-fold7-oot-run-a.log"
RUN_E = f"{LOGS}/2026-12-04-030731-fold7-oot-run-e-cooler.log"
LOG_1DEC = f"{LOGS}/2026-12-01-233021-fold7-oot-banana-f7.log"
WARMUP = f"{LOGS}/2026-12-03-204735-fold7-oot-title-warmup.log"
DUMPS = (f"{LOGS}/2026-12-03-thermalservice.txt", f"{LOGS}/2026-12-04-0214-thermalservice-after-run-a.txt",
         f"{LOGS}/2026-12-04-0342-thermalservice-after-run-e.txt")
PROBE = "kit/wine/results/2026-12-02-d3d12-probe-1.txt"
BATTERY_WH = 17.1          # 4,400 mAh at 3.88 V, Samsung's rating for the Fold 7


@dataclass
class Check:
    id: str
    guards: Tuple[str, ...]     # lines the evidence must keep true: chain IDs, staged IDs, STATE.md paragraphs
    claim: str                  # what the evidence says, in plain words
    evidence: str               # what is read
    kind: str                   # log, probe, code, files, count, ref
    run: Callable[["Ctx"], Tuple[bool, str]]
    network: bool = False
    against: Tuple[str, ...] = ()   # lines the evidence contradicts while the check passes: wrong as written now


class Skip(Exception):
    """The check cannot run here (no network, or the platform cannot do it)."""


class Ctx:
    """What the checks read, each file once."""

    def __init__(self, root: Path = REPO):
        self.root = root
        self._logs: Dict[str, Dict] = {}

    def text(self, rel: str) -> str:
        return (self.root / rel).read_text(encoding="utf-8", errors="replace")

    def state(self) -> str:
        """research/STATE.md and its topic pages (research/STATE.*.md), as one text: a paragraph may sit in either."""
        pages = sorted((self.root / "research").glob("STATE.*.md"))
        return "\n".join(self.text(str(p.relative_to(self.root))) for p in [self.root / "research" / "STATE.md"] + pages)

    def log(self, rel: str) -> Dict:
        if rel not in self._logs:
            self._logs[rel] = heatlog.parse(self.text(rel))
        return self._logs[rel]


CHECKS: List[Check] = []


def check(id: str, guards: Sequence[str], claim: str, evidence: str, kind: str, network: bool = False,
          against: Sequence[str] = ()):
    def wrap(fn: Callable[[Ctx], Tuple[bool, str]]):
        CHECKS.append(Check(id, tuple(guards), claim, evidence, kind, fn, network, tuple(against)))
        return fn
    return wrap


# ── helpers ─────────────────────────────────────────────────────────────────

def _option_default(parser, command: str, dest: str):
    """The default of one option of one `f7` command, as its argument parser gives it."""
    import argparse
    sub = next(a for a in parser._actions if isinstance(a, argparse._SubParsersAction))
    return sub.choices[command].get_default(dest)


def _median(values) -> Optional[float]:
    v = [x for x in values if x is not None]
    return statistics.median(v) if v else None


def _by_status(pace: List[Dict], status: int, cap: Optional[float] = None) -> Dict[str, Optional[float]]:
    """Medians of the pace lines at one thermal status, and at one frame cap when given (a cap changes the load)."""
    rows = [r for r in pace if r.get("thermal") == status and (cap is None or r.get("cap_fps") == cap)]
    return {"n": len(rows),
            "headroom": _median(r.get("headroom") for r in rows),
            "gpu_cap": _median((r.get("gpu_mhz") or [None, None])[1] for r in rows),
            "cpu0_cap": _median(r["cpu_mhz"][0][1] if r.get("cpu_mhz") else None for r in rows),
            "cpu6_cap": _median(r["cpu_mhz"][1][1] if r.get("cpu_mhz") else None for r in rows),
            "fps": _median(r.get("fps") for r in rows),
            "cap_fps": _median(r.get("cap_fps") for r in rows)}


def _compare(got: Dict, want: Dict, tol: float = 0.0) -> List[str]:
    bad = []
    for k, w in want.items():
        g = got.get(k)
        if g is None or abs(float(g) - float(w)) > tol + 1e-9:
            bad.append(f"{k} {g} (the line says {w})")
    return bad


def _at_s(pace: List[Dict], line: int) -> float:
    """When a log line was written: the time of the pace line before it (pace lines come every 5 s)."""
    before = [r["at_s"] for r in pace if r["line"] <= line]
    return before[-1] if before else 0.0


_TEMP = re.compile(r"Temperature\{mValue=([\d.]+), mType=\d+, mName=(\w+), mStatus=(\d+)\}")


def _dump(text: str) -> Dict:
    """A `dumpsys thermalservice` file: status, cached and current temperatures, the skin's thresholds."""
    status = re.search(r"^Thermal Status: (\d+)", text, re.M)
    cached = text.split("Cached temperatures:", 1)[-1].split("HAL Ready", 1)[0]
    now = text.split("Current temperatures from HAL:", 1)[-1].split("Current cooling devices", 1)[0]
    skin = re.search(r"mName=SKIN, mHotThrottlingThresholds=\[([^\]]*)\]", text)
    head = re.search(r"Temperature headroom thresholds:\s*\[([^\]]*)\]", text)
    return {"status": int(status.group(1)) if status else None,
            "cached": {n: float(v) for v, n, _ in _TEMP.findall(cached)},
            "now": {n: float(v) for v, n, _ in _TEMP.findall(now)},
            "skin_thresholds": [x.strip() for x in skin.group(1).split(",")] if skin else [],
            "headroom_thresholds": [x.strip() for x in head.group(1).split(",")] if head else []}


def _git(root: Path, *args: str, timeout: int = 60) -> str:
    try:
        out = subprocess.run(["git", *args], cwd=root, capture_output=True, text=True, timeout=timeout)
    except (OSError, subprocess.TimeoutExpired) as e:
        raise Skip(f"git {args[0]}: {e}")
    if out.returncode != 0:
        raise Skip(f"git {args[0]} failed: {out.stderr.strip()[:200]}")
    return out.stdout


def _ref_commit(ctx: Ctx, ref: str) -> str:
    """The commit a build ref of origin points at, fetched if it is not here (no ref is written); "" if none."""
    sha = _git(ctx.root, "ls-remote", "origin", ref).split()
    if not sha:
        return ""
    if subprocess.run(["git", "cat-file", "-e", sha[0]], cwd=ctx.root, capture_output=True).returncode != 0:
        _git(ctx.root, "fetch", "--quiet", "--no-tags", "--no-write-fetch-head", "--depth=1", "origin", sha[0],
             timeout=300)
    return sha[0]


def _ref_tree(ctx: Ctx, ref: str) -> List[str]:
    """The file names on a build ref of origin: ls-remote, fetch that commit (no ref is written), ls-tree."""
    sha = _ref_commit(ctx, ref)
    return _git(ctx.root, "ls-tree", "-r", "--name-only", sha).split("\n") if sha else []


# ── the phone's own logs ─────────────────────────────────────────────────────

@check("V1", ["D5.105", "D5.106", "L5.37"],
       "Run E by thermal status (medians of the five-second lines): status 2, headroom 0.89, GPU cap 1,200 MHz, CPU "
       "caps 3,532 / 4,473 MHz, 11.9 fps at a 20 cap; status 0 at the 30 cap (208 lines), headroom 0.77, GPU cap "
       "900-967 (median 933.5), CPU caps 2,400 / 2,438, 29.25 fps; status 0 at the 20 cap (80 lines), headroom 0.70, "
       "every cap at its top (1,200; 3,532 / 4,473), 12.0 fps. Run A at status 3: headroom 0.98, CPU caps 1,996 / "
       "1,958; GPU cap 660 and 21.8 fps at the 30 cap, 734 and 12.2 fps at the 20 cap",
       f"{RUN_E}, {RUN_A}: every pace line, through f7kit.heatlog", "log",
       against=["C5.13", "L7.22"])
def _v1(ctx: Ctx):
    e, a = ctx.log(RUN_E)["pace"], ctx.log(RUN_A)["pace"]
    bad = _compare(_by_status(e, 2), {"headroom": 0.89, "gpu_cap": 1200, "cpu0_cap": 3532, "cpu6_cap": 4473,
                                      "fps": 11.9, "cap_fps": 20})
    bad += _compare(_by_status(e, 0, 30), {"n": 208, "headroom": 0.77, "gpu_cap": 933.5, "cpu0_cap": 2400,
                                           "cpu6_cap": 2438})
    bad += _compare(_by_status(e, 0, 30), {"fps": 29.25}, tol=0.05)
    bad += _compare(_by_status(e, 0, 20), {"n": 80, "headroom": 0.70, "gpu_cap": 1200, "cpu0_cap": 3532,
                                           "cpu6_cap": 4473, "fps": 12.0})
    for cap, gpu, fps in ((30, 660, 21.8), (20, 734, 12.2)):
        bad += _compare(_by_status(a, 3, cap), {"headroom": 0.98, "gpu_cap": gpu, "cpu0_cap": 1996, "cpu6_cap": 1958,
                                                "fps": fps})
    return not bad, "; ".join(bad) or "medians as stated"


@check("V2", ["D11.60", "L11.29", "D5.94", "D5.95", "D5.96", "L11.27", "grading of 4 Dec: README item 1"],
       "Run E, the village view, with every clock cap at its top (GPU 1,200, CPU 3,532 / 4,473 MHz) at thermal "
       "status 1 (headroom 0.78): replay recording 88.8 ms a frame (its CPU 43.4 ms), GPU busy p50 48.5 ms, 11.2 fps, "
       "3,086 draws; and the view held 11.9 fps at status 0, 1 and 2 alike, about 84 ms of recording against 48.6 ms "
       "of GPU (medians of its 188 five-second lines over 3,000 draws): the recording, not the GPU or heat, sets the "
       "frame",
       f"{RUN_E}: the pace line at log line 12958, and every pace line over 3,000 draws", "log",
       against=["C11.6", "L11.3"])
def _v2(ctx: Ctx):
    pace = ctx.log(RUN_E)["pace"]
    rows = [r for r in pace if r["line"] == 12958]
    if not rows:
        return False, "no pace line at log line 12958"
    r = rows[0]
    got = {"thermal": r["thermal"], "headroom": r["headroom"], "fps": r["fps"], "gpu_p50": r["gpu_busy_p50_ms"],
           "recording": r["recording_ms"], "recording_cpu": r["recording_cpu_ms"], "draws": r["draws"],
           "gpu_cap": (r["gpu_mhz"] or [None, None])[1], "cpu0_cap": r["cpu_mhz"][0][1], "cpu6_cap": r["cpu_mhz"][1][1]}
    bad = _compare(got, {"thermal": 1, "headroom": 0.78, "fps": 11.2, "gpu_p50": 48.5, "recording": 88.8,
                         "recording_cpu": 43.4, "draws": 3086, "gpu_cap": 1200, "cpu0_cap": 3532, "cpu6_cap": 4473})
    dense = [x for x in pace if (x.get("draws") or 0) >= 3000]
    by = {st: _median(x.get("fps") for x in dense if x["thermal"] == st) for st in (0, 1, 2)}
    bad += [f"status {st}: {v} fps (the line says 11.9)" for st, v in by.items() if v != 11.9]
    rec, gpu = _median(x.get("recording_ms") for x in dense), _median(x.get("gpu_busy_p50_ms") for x in dense)
    bad += _compare({"lines": len(dense), "recording": rec, "gpu": gpu}, {"lines": 188, "recording": 84, "gpu": 48.6},
                    tol=0.5)
    return not bad, "; ".join(bad) or (f"as stated: line 12958 at status 1; {len(dense)} dense lines, 11.9 fps at "
                                       f"status 0, 1 and 2, recording {rec} ms against {gpu} ms of GPU")


@check("V3", ["D5.107", "D5.108", "L5.36", "grading of 4 Dec: README items 3 and 4; file 03, H1"],
       "Battery on the overlay, in whole percents (a drop of d points is d-1 to d+1), on the rated 17.1 Wh, by "
       "minutes of the log. Run A: 51 % last read at 0.7 and 48 % first read at 10.6, the title screen (status 0, "
       "under 100 draws), about 2.1-4.1 W; 45 % first read at 14.0, then status 3 to the end at 41.2 (status 2 from "
       "11.2, 3 from 13.6), and the owner read 28 % as the charge began: about 6.0-6.8 W in play, less the unlogged "
       "drain before the charge, so about 5.5-7 W. Run E: 50 % from 2.4 to 28 % at 29.0, about 8.1-8.9 W, its "
       "readings falling 0.83 points a minute (8.5 W)",
       f"{RUN_A}, {RUN_E}: the overlay lines, timed by the pace line before each; run E's notes (the 28 %)", "log",
       against=["D5.9"])
def _v3(ctx: Ctx):
    def levels(rel: str) -> Tuple[Dict, List[Tuple[float, int]]]:
        p = ctx.log(rel)
        return p, [(_at_s(p["pace"], o["line"]) / 60, o["battery_level"]) for o in p["overlay"]
                   if o.get("battery_level") is not None]

    def watts(points: int, minutes: float) -> Tuple[float, float]:
        return tuple(BATTERY_WH * d / 100 / (minutes / 60) for d in (points - 1, points + 1))

    pa, a = levels(RUN_A)
    pe, e = levels(RUN_E)
    when = lambda lv, level, f: f(t for t, x in lv if x == level)          # noqa: E731
    got = {"A 51 % last": when(a, 51, max), "A 48 % first": when(a, 48, min), "A 45 % first": when(a, 45, min),
           "A end": pa["pace"][-1]["at_s"] / 60,
           "A status 2 from": min(r["at_s"] for r in pa["pace"] if r["thermal"] == 2) / 60,
           "A status 3 from": min(r["at_s"] for r in pa["pace"] if r["thermal"] == 3) / 60,
           "E 50 % first": when(e, 50, min), "E 28 % first": when(e, 28, min)}
    bad = _compare(got, {"A 51 % last": 0.7, "A 48 % first": 10.6, "A 45 % first": 14.0, "A end": 41.2,
                         "A status 2 from": 11.2, "A status 3 from": 13.6, "E 50 % first": 2.4,
                         "E 28 % first": 29.0}, tol=0.05)
    title = [r for r in pa["pace"] if got["A 51 % last"] * 60 <= r["at_s"] <= got["A 48 % first"] * 60]
    if {r["thermal"] for r in title} != {0} or (_median(r.get("draws") for r in title) or 0) >= 100:
        bad.append("run A's minutes 0.7 to 10.6 are not all title screen at status 0")
    if {r["thermal"] for r in pa["pace"] if r["at_s"] >= got["A 45 % first"] * 60} != {3}:
        bad.append("run A after 14.0 minutes is not all at status 3")
    if "Charged 28 % to 50 %" not in ctx.text(f"{LOGS}/2026-12-04-run-e-notes.md"):
        bad.append("run E's notes no longer give 28 % before the charge")
    n = len(e)
    mx, my = sum(t for t, _ in e) / n, sum(x for _, x in e) / n
    slope = sum((t - mx) * (x - my) for t, x in e) / sum((t - mx) ** 2 for t, _ in e)
    w = {"A title": watts(3, got["A 48 % first"] - got["A 51 % last"]),
         "A play": watts(17, got["A end"] - got["A 45 % first"]),
         "E": watts(22, got["E 28 % first"] - got["E 50 % first"])}
    want = {"A title": (2.1, 4.1), "A play": (6.0, 6.8), "E": (8.1, 8.9)}
    for k, (lo, hi) in want.items():
        if abs(w[k][0] - lo) > 0.06 or abs(w[k][1] - hi) > 0.06:
            bad.append(f"{k}: {w[k][0]:.2f} to {w[k][1]:.2f} W (the line says {lo} to {hi})")
    if round(-slope, 2) != 0.83:
        bad.append(f"run E falls {-slope:.2f} points a minute (the line says 0.83)")
    return not bad, "; ".join(bad) or ("; ".join(f"{k} {lo:.1f}-{hi:.1f} W" for k, (lo, hi) in w.items())
                                       + f"; run E {-slope:.2f} points a minute, {-slope * BATTERY_WH * 0.6:.1f} W")


@check("V4", ["D5.84", "L5.38"],
       "The thermal dump after run A: status 3; the skin sensor reads 42.0 °C now against the chip's (AP) 43.0, "
       "cached 45.0 against 50.3: SKIN follows the chip, it is no surface sensor",
       DUMPS[1], "log")
def _v4(ctx: Ctx):
    d = _dump(ctx.text(DUMPS[1]))
    got = {"status": d["status"], "skin_now": d["now"].get("SKIN"), "ap_now": d["now"].get("AP"),
           "skin_cached": d["cached"].get("SKIN"), "ap_cached": d["cached"].get("AP")}
    bad = _compare(got, {"status": 3, "skin_now": 42.0, "ap_now": 43.0, "skin_cached": 45.0, "ap_cached": 50.3})
    return not bad, "; ".join(bad) or "as stated"


@check("V5", ["L5.6", "L5.9", "C5.3", "D5.18", "STATE: The phone (SEVERE 45.0 °C; read on 3 Dec: the heat table)"],
       "This phone's skin sensor thresholds: light 40.0, moderate 42.0, severe 45.0, critical 47.0 °C; as headroom, "
       "light 0.83, moderate 0.90, severe 1.0. So SEVERE is 45.0 °C as the doctor read, the light and moderate "
       "lines sit where L5.6 placed them from the Galaxy S25 Ultra's table, and the table is read: D5.38's 'still "
       "unread' and O9.1's thresholds are answered (its rested values are not)",
       ", ".join(DUMPS), "log",
       against=["D5.38", "O9.1"])
def _v5(ctx: Ctx):
    bad = []
    for rel in DUMPS:
        d = _dump(ctx.text(rel))
        if d["skin_thresholds"][1:5] != ["40.0", "42.0", "45.0", "47.0"]:
            bad.append(f"{Path(rel).name}: SKIN thresholds {d['skin_thresholds']}")
        if [round(float(x), 2) for x in d["headroom_thresholds"][1:4]] != [0.83, 0.9, 1.0]:
            bad.append(f"{Path(rel).name}: headroom thresholds {d['headroom_thresholds']}")
    return not bad, "; ".join(bad) or "the same table in all three dumps"


@check("V6", ["D5.16", "D5.3", "STATE: The phone (CPU cap 1,996 / 1,958)"],
       "In the 1 Dec 23:30 session, at thermal status 4, the GPU cap was 160 or 222 MHz (the two lowest steps), and "
       "the CPU cap pair 1,996 / 1,958 MHz appeared",
       f"{LOG_1DEC}: every pace line at status 4", "log")
def _v6(ctx: Ctx):
    rows = [r for r in ctx.log(LOG_1DEC)["pace"] if r.get("thermal") == 4]
    gpu = {(r.get("gpu_mhz") or [None, None])[1] for r in rows}
    cpu = {tuple(c[1] for c in r["cpu_mhz"]) for r in rows if r.get("cpu_mhz")}
    bad = []
    if not rows:
        bad.append("no pace line at status 4")
    if not gpu <= {160, 222}:
        bad.append(f"GPU caps at status 4: {sorted(x for x in gpu if x)}")
    if (1996, 1958) not in cpu:
        bad.append("no 1,996 / 1,958 pair at status 4")
    return not bad, "; ".join(bad) or f"{len(rows)} lines at status 4; GPU caps {sorted(gpu)}"


@check("V7", ["D18.44", "C6.6", "STATE: Ocarina (its row: the warm-up's end line)"],
       "The warm-up's end line reads 'prewarm: N of M pipeline keys in X s', and N can stay below M: 3,286 of 3,476 "
       "in 4.7 s on 3 Dec",
       f"{WARMUP}: the prewarm end line", "log")
def _v7(ctx: Ctx):
    m = re.search(r"prewarm: (\d+) of (\d+) pipeline keys in ([\d.]+) s", ctx.text(WARMUP))
    if not m:
        return False, "no prewarm end line"
    n, total, secs = int(m.group(1)), int(m.group(2)), float(m.group(3))
    ok = (n, total, secs) == (3286, 3476, 4.7) and n < total
    return ok, f"prewarm: {n} of {total} in {secs} s"


# ── the DirectX 12 probe ─────────────────────────────────────────────────────

@check("V8", ["D8.27", "D14.15", "C15.1", "STATE: GTA V Enhanced (its row: 12_0, shader model 6.6)", "STATE: DXVK on this phone"],
       "The probe of 2 Dec: with GameNative's feature-level and shader-model settings removed, highest feature level "
       "12_0 and shader model 6.6 (6.0 with them); a tiled buffer and a tiled texture created; 180 frames in 3.0 s; "
       "ray tracing tier 0, mesh shaders tier 0, no rasterizer-ordered views; Adreno 830, vendor 0x5143, 11,327 MB of "
       "video and shared memory, a 4,805 MB budget; TU_DEBUG=noconform,nolrz the only mark of a driver",
       PROBE, "probe")
def _v8(ctx: Ctx):
    t = ctx.text(PROBE)
    removed = t.split("with VKD3D_FEATURE_LEVEL and VKD3D_SHADER_MODEL removed", 1)
    want = {
        "uncapped 12_0, SM 6.6": len(removed) == 2 and "highest feature level: 12_0; shader model 6.6" in removed[1],
        "as configured SM 6.0": "highest feature level: 12_0; shader model 6.0" in removed[0],
        "tiled buffer and texture": len(removed) == 2 and "tiled (reserved) buffer: ok; tiled texture: ok" in removed[1],
        "180 frames in 3.00 s": "180 frames presented in 3.00 s" in t,
        "no ray tracing or mesh shaders": "ray tracing tier 0.0, mesh shader tier 0" in t,
        "no ROVs": "rasterizer-ordered views no" in t,
        "adapter": "Adreno (TM) 830 (), vendor 0x5143" in t and "video memory 11327 MB, shared 11327 MB" in t,
        "budget": "local memory budget 4805 MB" in t,
        "driver mark": "TU_DEBUG=noconform,nolrz" in t and not re.search(r"(?i)turnip|v30", t),
    }
    bad = [k for k, ok in want.items() if not ok]
    return not bad, ("not in the file: " + ", ".join(bad)) if bad else "as stated"


# ── the kit's code ───────────────────────────────────────────────────────────

@check("V10", ["L5.9", "S18.12", "D5.115", "D5.192", "C5.14", "C5.29",
                "STATE: Open items (1: start at 0.55; battery 35 °C)"],
       "The start check (`f7 heat check`, `heat wait`): ready only at thermal status 0, headroom at or under "
       "`--headroom`, 0.55 by default since the merge of 6 Dec (`heat.judge()` called without a mark keeps 0.70), "
       "the mark `f7 heat log` advises since 8 Dec (it still judges a log's start warm only past 0.70), the "
       "battery at 35 °C or less, the GPU cap at its top, 1,200 MHz on the Adreno 830 (where adb gives no max_gpuclk, "
       "thermal_pwrlevel at 0, the top level), and every CPU cluster at 85 % of its top clock or more; no pair is "
       "excused, 1,996 / 1,958 MHz included (it is no fixed ceiling: run E, 4 Dec); a GPU cap adb cannot read at all "
       "is noted, not judged",
       "kit/f7kit/heat.py judge, run on made-up readings at the heat arguments' --headroom default and at judge's "
       "own; heatlog's GPU_TOP_MHZ; heatlog analyze and format_report on made-up warm and hot starts", "code",
       against=("C5.7", "D5.43"))
def _v10(ctx: Ctx):
    import inspect
    from . import cli, heat
    mark = _option_default(cli.build_parser(), "heat", "headroom")
    own = inspect.signature(heat.judge).parameters["headroom_ok"].default
    top = heatlog.GPU_TOP_MHZ.get("Adreno (TM) 830")
    cpu = lambda a, b: [{"policy": "policy0", "cap_mhz": a, "top_mhz": 3532},      # noqa: E731
                        {"policy": "policy6", "cap_mhz": b, "top_mhz": 4473}]
    # no max_gpuclk: the heat cap's level from thermal_pwrlevel, as heat.read gives it (0 is the top clock)
    level = lambda n: {"gpu_cap_mhz": None, "gpu_heat_level": n,                     # noqa: E731
                       "gpu_heat_cap_mhz": heatlog.gpu_level_mhz(n, heatlog.GPU_STEPS_MHZ["Adreno (TM) 830"])}
    base = {"thermal_status": 0, "headroom": mark, "headroom_from": "Android", "battery_c": 35.0,
            "cpu_caps": cpu(3532, 4473), "gpu_cap_mhz": top, "gpu_top_mhz": top}
    cases = {"at every mark": ({}, True), f"headroom {mark + 0.01:.2f}": ({"headroom": round(mark + 0.01, 2)}, False),
             "battery 35.1 °C": ({"battery_c": 35.1}, False), "thermal status 1": ({"thermal_status": 1}, False),
             "GPU cap 1,100": ({"gpu_cap_mhz": 1100}, False),
             "thermal_pwrlevel 0": (level(0), True), "thermal_pwrlevel 3 (967 MHz)": (level(3), False),
             "no GPU cap readable": ({"gpu_cap_mhz": None}, True),
             "CPU caps 1,996 / 1,958": ({"cpu_caps": cpu(1996, 1958)}, False),
             "CPU caps at 85 %": ({"cpu_caps": cpu(3003, 3803)}, True),
             "CPU caps 3,000 / 4,473": ({"cpu_caps": cpu(3000, 4473)}, False)}
    bad = [] if top == 1200 else [f"GPU_TOP_MHZ gives {top} for the Adreno 830 (the line says 1200)"]
    if mark != 0.55:
        bad.append(f"heat check's --headroom defaults to {mark} (the line says 0.55)")
    if own != 0.70:
        bad.append(f"heat.judge() alone defaults to {own} (the line says 0.70)")
    for name, (change, want) in cases.items():
        got = heat.judge(dict(base, **change), mark)["ready"]
        if got != want:
            bad.append(f"{name}: {'ready' if got else 'not ready'} (the line says {'ready' if want else 'not ready'})")
    for h, want in ((0.70, True), (0.71, False)):
        if heat.judge(dict(base, headroom=h))["ready"] != want:
            bad.append(f"judge() alone at headroom {h}: not as stated")
    # heat log: the advice after a warm and a hot start names heat check's mark; a start at 0.70 is still cool by it
    line = "[nxlaunch] [overlay] throttle green: thermal status {}, headroom {}, CPU caps (MHz) 3532/3532 4473/4473\n"
    logs = {"warm start (0.75)": ("0", "0.75", "warm"), "warm start at status 1 (0.75)": ("1", "0.75", "warm"),
            "hot start (0.92)": ("2", "0.92", "hot"), "start at 0.70": ("0", "0.70", "cool")}
    for name, (st, h, verdict) in logs.items():
        rep = heatlog.analyze(heatlog.parse(line.format(st, h)))
        text = heatlog.format_report(rep)
        if rep["verdict"] != verdict:
            bad.append(f"heat log, {name}: {rep['verdict']} (the line says {verdict})")
        if verdict != "cool" and (f"{mark:.2f} or less" not in text or "0.70 or less" in text):
            bad.append(f"heat log, {name}: its advice does not name {mark:.2f}")
    return not bad, "; ".join(bad) or (f"--headroom {mark}, judge() alone {own}, heat log advises {mark:.2f}; "
                                       f"{len(cases) + 2 + len(logs)} readings judged as stated")


@check("V11", ["C7.6", "L7.11", "D7.14", "L7.19", "STATE: Decisions (an interval over 1 s fails a floor verdict)", "STATE: Open items (5: a verdict needs 21 minutes, the default)"],
       "The floor verdict: an interval over 1 s after minute 1 fails the run (a freeze), one in minute 1 does not; "
       "minute 1 is not judged and a verdict needs 20 judged minutes, so 21 minutes of play, which `f7 bench`, "
       "`repeat` and `ab` measure by default since the merge of 6 Dec (`--minutes`; it was 10, which is void)",
       "kit/f7kit/stats.py floor_test, run on made-up frame times; the --minutes defaults of bench, repeat and ab "
       "(cli.build_parser)", "code")
def _v11(ctx: Ctx):
    def run(minutes: float, freeze_at_s: Optional[float] = None) -> Dict:
        times, ivs, t, frozen = [], [], 0.0, freeze_at_s is None
        while True:                     # every frame inside the run's minutes, as a capture of that length has them
            step = 1 / 30
            if not frozen and t >= freeze_at_s:
                step, frozen = 1.2, True
            if t + step >= minutes * 60:
                break
            t += step
            times.append(t)
            ivs.append(step * 1000)
        return stats.floor_test(times, ivs, 30.0)
    from . import cli
    parser = cli.build_parser()
    defaults = {cmd: _option_default(parser, cmd, "minutes") for cmd in ("bench", "repeat", "ab")}
    got = {"freeze in minute 2": run(22, 90)["result"], "freeze in minute 1": run(22, 30)["result"],
           "21 minutes": run(21)["result"], "20 minutes": run(20)["result"],
           "the default": run(float(defaults["bench"]))["result"] if defaults["bench"] else "no --minutes default found"}
    want = {"freeze in minute 2": "fail", "freeze in minute 1": "strict", "21 minutes": "strict",
            "20 minutes": "void", "the default": "strict"}
    bad = [f"{k}: {got[k]} (the line says {v})" for k, v in want.items() if got[k] != v]
    bad += [f"{cmd} --minutes defaults to {v} (the line says 21)" for cmd, v in defaults.items() if v != 21]
    return not bad, "; ".join(bad) or ", ".join(f"{k} {v}" for k, v in got.items())


@check("V12", ["D7.50", "L20.41", "L7.41", "STATE: Decisions (`f7 ab` runs four an arm by default)"],
       "stats.compare counts lower as better for frame-time spread, so the arm with half the spread is the one ahead; "
       "with fewer than 4 runs in an arm it names no winner, with 4 it does; `f7 ab` runs 4 an arm by default "
       "(D7.42's bug, fixed in the kit merged on 6 Dec), since 8 Dec in the order A B B A B A A B unless --shuffle",
       "kit/f7kit/stats.py compare, run on made-up runs (each run's summary 'frames' block); the ab arguments' "
       "--runs default (cli.build_parser); cli.ab_order at that default, and shuffled with 20 seeds", "code", against=("D7.42",))
def _v12(ctx: Ctx):
    from . import cli
    runs = lambda vals: [{"frames": {"frametime_stdev_ms": v}} for v in vals]   # noqa: E731
    three = stats.compare(runs((2.0, 2.1, 1.9)), runs((4.0, 4.1, 3.9)), metric="frametime_stdev_ms")["decision"]
    four = stats.compare(runs((2.0, 2.1, 1.9, 2.0)), runs((4.0, 4.1, 3.9, 4.0)), metric="frametime_stdev_ms")["decision"]
    ab_runs = _option_default(cli.build_parser(), "ab", "runs")
    order = "".join(cli.ab_order(ab_runs)).upper()
    import random
    shuffled = {"".join(cli.ab_order(ab_runs, shuffle=True, rng=random.Random(seed))).upper() for seed in range(20)}
    same_runs = all(sorted(o) == sorted(order) for o in shuffled)
    ok = (three.startswith("A ahead, no winner") and four.startswith("A wins") and ab_runs == 4
          and order == "ABBABAAB" and same_runs and len(shuffled) > 1)
    return ok, (f"B's spread twice A's: three runs an arm '{three}'; four '{four}'; ab --runs defaults to {ab_runs}, "
                f"in the order {order}; --shuffle gave {len(shuffled)} orders of the same runs in 20 seeds")


@check("V13", ["B20.2", "D7.43", "D20.78"],
       "f7 report re-judges a run folder with the overruns its capture counted (overruns.jsonl, one line an "
       "overrun with its time; an older folder's summary.json count), so a 22-minute folder with 3 overruns stays "
       "VOID and a clean one STRICT (D7.43's bug, fixed in the kit on 8 Dec 2026)",
       "kit/f7kit/cli.py cmd_report and kit/f7kit/bench.py summarise_dir, run on made-up run folders", "code",
       )
def _v13(ctx: Ctx):
    import argparse
    import contextlib
    import io
    import json
    import tempfile
    from . import cli

    def folder(base: str, overruns: Optional[int], old_count: Optional[int]) -> str:
        path = os.path.join(base, f"run-{overruns}-{old_count}")
        os.makedirs(path)
        with open(os.path.join(path, "run.json"), "w", encoding="utf-8") as fh:
            json.dump({"target_fps": 30, "refresh_hz": 120.0}, fh)
        with open(os.path.join(path, "frames.csv"), "w", encoding="utf-8") as fh:
            fh.write("present_ns,interval_ms,t_s\n")
            fh.writelines(f"{k},33.333,{k / 30:.3f}\n" for k in range(1, 22 * 60 * 30))
        if overruns is not None:
            with open(os.path.join(path, "overruns.jsonl"), "w", encoding="utf-8") as fh:
                fh.writelines(json.dumps({"t": 100.0 + k}) + "\n" for k in range(overruns))
        if old_count is not None:
            with open(os.path.join(path, "summary.json"), "w", encoding="utf-8") as fh:
                json.dump({"overruns": old_count}, fh)
        return path

    got = {}
    with tempfile.TemporaryDirectory(prefix="f7-v13-") as base:
        for name, (n, old) in {"3 overruns": (3, None), "none": (0, None), "an older folder's 2": (None, 2)}.items():
            path = folder(base, n, old)
            with contextlib.redirect_stdout(io.StringIO()):
                cli.cmd_report(argparse.Namespace(run_dir=path))
            with open(os.path.join(path, "summary.json"), encoding="utf-8") as fh:
                sm = json.load(fh)
            got[name] = (sm.get("overruns"), sm["floor"]["result"])
    want = {"3 overruns": (3, "void"), "none": (0, "strict"), "an older folder's 2": (2, "void")}
    bad = [f"{k}: {got[k]} (the claim says {v})" for k, v in want.items() if got[k] != v]
    return not bad, "; ".join(bad) or ", ".join(f"{k}: {v[0]} kept, {v[1]}" for k, v in got.items())


@check("V14", ["D7.44"],
       "The kit writes each log record's time with the local UTC offset (log.py _now)",
       "kit/f7kit/log.py _now, run in a made-up zone 14 hours ahead of UTC", "code")
def _v14(ctx: Ctx):
    if not hasattr(time, "tzset"):
        raise Skip("the platform cannot change the time zone of a running process")
    old = os.environ.get("TZ")
    try:
        os.environ["TZ"] = "Etc/GMT-14"          # POSIX sign: 14 hours ahead; no one's zone here
        time.tzset()
        stamp = kitlog._now()
    finally:
        if old is None:
            os.environ.pop("TZ", None)
        else:
            os.environ["TZ"] = old
        time.tzset()
    return stamp.endswith("+14:00"), f"_now() wrote the offset {stamp[-6:]} in a zone 14 hours ahead"


@check("V15", ["D15.49", "L15.23", "O12.1", "D15.50", "STATE: GTA V Enhanced (its row: tiled resources created, no tile mapped)"],
       "The DirectX 12 probe's run of 2 Dec created a reserved buffer and a reserved texture and mapped no tile: its "
       "output has no tile test, so 'tiled texture: ok' meant created. From 5 Dec the probe maps a tile of each "
       "(UpdateTileMappings), writes and reads it back, reads an unmapped tile beside it, and prints a 'Tile "
       "mapping' line in its summary; no run of it is recorded yet",
       "kit/wine/results/2026-12-02-d3d12-probe-1.txt; kit/wine/tools/d3d12probe/f7d3d12probe.c", "probe",
       against=["C15.1", "L14.18"])
def _v15(ctx: Ctx):
    result = ctx.text(PROBE)
    src = ctx.text("kit/wine/tools/d3d12probe/f7d3d12probe.c")
    bad = []
    if "Tile test" in result or "Tile mapping" in result:
        bad.append("the 2 Dec result has a tile test")
    if "tiled texture: ok" not in result:
        bad.append("the 2 Dec result lacks 'tiled texture: ok'")
    # UpdateTileMappings is ID3D12CommandQueue method 8, called through map_tiles
    maps = len(re.findall(r"\bmap_tiles\(\s*queue", src))
    if maps < 3 or not re.search(r"METHOD\(\s*queue,\s*8,", src):
        bad.append(f"the probe maps tiles {maps} times through UpdateTileMappings (method 8)")
    if '"Tile mapping: works' not in src or "is_zero( words + TILE_BYTES / 4" not in src:
        bad.append("no 'Tile mapping' summary line or no unmapped-tile read")
    runs = sorted(p.name for p in (ctx.root / "kit/wine/results").glob("*probe*.txt")
                  if "Tile mapping" in p.read_text(encoding="utf-8", errors="replace"))
    if runs:
        bad.append(f"a run with a tile test is recorded ({', '.join(runs)}): read it and update the lines")
    return not bad, "; ".join(bad) or f"2 Dec run: no tile test; the probe maps tiles {maps} times and reads an unmapped one"


@check("V16", ["C5.3", "D16.32", "STATE: GameNative F7 patches (0001's heat step at 0.80, 13 Kotlin tests)"],
       "GameNative F7 patch 0001 steps the frame cap down at a thermal headroom of 0.80 and adds 13 Kotlin tests",
       "kit/gamenative/patches/0001-*.patch", "code")
def _v16(ctx: Ctx):
    path = sorted((ctx.root / "kit/gamenative/patches").glob("0001-*.patch"))
    t = path[0].read_text(encoding="utf-8") if path else ""
    step = re.search(r"const val THERMAL_STEP_HEADROOM = ([\d.]+)f", t)
    tests = len(re.findall(r"^\+\s*@Test\b", t, re.M))
    ok = bool(step) and step.group(1) == "0.80" and tests == 13
    return ok, f"THERMAL_STEP_HEADROOM {step.group(1) if step else 'missing'}; {tests} tests"


@check("V17", ["C6.4", "L5.11", "D6.23", "STATE: Banana Native F7 build 4 (0.85; Automatic settings off by default)"],
       "Banana Native F7: the warm-start notice (patch 0014) and Automatic settings (patch 0015) treat a headroom of "
       "0.85 as warm, and Automatic settings is off by default",
       "banana/patches/0014-*.patch, banana/patches/0015-*.patch", "code")
def _v17(ctx: Ctx):
    p = ctx.root / "banana/patches"
    t14 = "".join(x.read_text(encoding="utf-8") for x in p.glob("0014-*.patch"))
    t15 = "".join(x.read_text(encoding="utf-8") for x in p.glob("0015-*.patch"))
    got = {"0014 HEADROOM_WARM 0.85": "HEADROOM_WARM = 0.85f" in t14,
           "0015 VKAD_WARM_HEADROOM 0.85": "#define VKAD_WARM_HEADROOM 0.85f" in t15,
           "0015 off by default": "default 0 = off" in t15}
    bad = [k for k, ok in got.items() if not ok]
    return not bad, ("not found: " + ", ".join(bad)) if bad else "as stated"


# ── the patch folders ────────────────────────────────────────────────────────

def _numbers(folder: Path) -> List[int]:
    return sorted(int(f.name[:4]) for f in folder.glob("[0-9][0-9][0-9][0-9]-*.patch"))


@check("V20", ["STATE: GameNative F7 patches (the range)"],
       "STATE.md names the GameNative F7 patches in kit/gamenative/patches/ by their range",
       "kit/gamenative/patches/ against the range STATE.md gives", "files")
def _v20(ctx: Ctx):
    have = _numbers(ctx.root / "kit/gamenative/patches")
    m = re.search(r"\*\*GameNative F7 patches\*\* \(`kit/gamenative/patches/`, 0001–(\d{4})", ctx.state())
    if not m:
        return False, "STATE.md no longer gives the range in its usual words; update this check with it"
    said = list(range(1, int(m.group(1)) + 1))
    return have == said, f"the folder holds {have[0]:04d}–{have[-1]:04d}; STATE.md says 0001–{m.group(1)}"


@check("V21", ["D13.7", "STATE: F7 Wine (12 patches)"],
       "F7 Wine carries 12 patches, 0001–0012",
       "kit/wine/patches/", "files")
def _v21(ctx: Ctx):
    have = _numbers(ctx.root / "kit/wine/patches")
    return have == list(range(1, 13)), f"{len(have)} patches, {have[0]:04d}–{have[-1]:04d}"


@check("V22", ["C6.1", "C6.4", "STATE: Banana Native F7 build 3 (0001–0014; build 4 adds 0015)",
               "STATE: Banana Native F7 build 4 (its build 5: 0005 withdrawn, PR #710 picked)"],
       "Banana Native F7 build 3 carried patches 0001–0014 and build 4 added 0015, Automatic settings; build 5 "
       "withdrew 0005 (kept in banana/withdrawn/) and picks upstream PR #710; 0016 (5 Dec) puts the battery on the "
       "pace line",
       "banana/patches/, banana/withdrawn/ and banana/picks.tsv", "files")
def _v22(ctx: Ctx):
    folder = ctx.root / "banana/patches"
    have = _numbers(folder)
    last = sorted(folder.glob("0015-*.patch"))
    battery = sorted(folder.glob("0016-*.patch"))
    withdrawn = _numbers(ctx.root / "banana/withdrawn")
    pr710 = re.search(r"^024b2509d82e4341df886b0f02c477ebdc5e12e2\t.*\trefs/pull/710/head\b",
                      ctx.text("banana/picks.tsv"), re.M)
    ok = (have == [n for n in range(1, 17) if n != 5] and withdrawn == [5] and bool(last)
          and "automatic-settings" in last[0].name and bool(battery) and "battery" in battery[0].name and bool(pr710))
    return ok, (f"{len(have)} patches in banana/patches/ ({', '.join(f'{n:04d}' for n in have)}); withdrawn: "
                f"{', '.join(f'{n:04d}' for n in withdrawn) or 'none'}; PR #710 in picks.tsv: {'yes' if pr710 else 'no'}")


# ── counts ───────────────────────────────────────────────────────────────────

@check("V30", ["STATE: Kit (the number of tests)"],
       "STATE.md gives the number of the kit's tests, and how many check the chain (test_chain, test_search, "
       "test_verify)",
       "kit/tests/ as unittest discovers it", "count")
def _v30(ctx: Ctx):
    m = re.search(r"\*\*Kit\*\* \(`kit/`\): (\d+) tests pass \((\d+) check the chain", ctx.state())
    if not m:
        return False, "STATE.md no longer gives the count in its usual words; update this check with it"
    tests_dir = str(ctx.root / "kit/tests")
    sys.path.insert(0, str(ctx.root / "kit"))
    loader = unittest.TestLoader()
    total = loader.discover(tests_dir, top_level_dir=tests_dir).countTestCases()
    chain_tests = sum(loader.loadTestsFromName(n).countTestCases() for n in ("test_chain", "test_search",
                                                                              "test_verify"))
    ok = (total, chain_tests) == (int(m.group(1)), int(m.group(2)))
    return ok, (f"{total} tests, {chain_tests} in test_chain, test_search and test_verify; STATE.md says "
                f"{m.group(1)} and {m.group(2)}")


# ── the build refs (network) ─────────────────────────────────────────────────

@check("V40", ["D16.38", "L16.22", "D16.54", "STATE: GameNative F7 patches (the hand-over ref)"],
       "refs/builds/gamenative-f7 holds GameNative-F7-c0115b2 (patches 0001–0004 and 0006, not 0005), not 51f07a6",
       "git ls-remote and ls-tree of origin's refs/builds/gamenative-f7", "ref", network=True)
def _v40(ctx: Ctx):
    names = _ref_tree(ctx, "refs/builds/gamenative-f7")
    c0115 = any("GameNative-F7-c0115b2" in n for n in names)
    old = any("51f07a6" in n for n in names)
    return c0115 and not old, f"{len(names)} files; c0115b2 {'there' if c0115 else 'missing'}"


@check("V41", ["D18.63", "C18.6", "STATE: Licence of the Banana Native F7 builds"],
       "Neither build ref holds a licence, notice or source file beside its APKs",
       "git ls-tree of origin's refs/builds/banana-f7 and refs/builds/gamenative-f7", "ref", network=True)
def _v41(ctx: Ctx):
    found = []
    for ref in ("refs/builds/banana-f7", "refs/builds/gamenative-f7"):
        for n in _ref_tree(ctx, ref):
            if re.search(r"(?i)(copying|licen[cs]e|notice|source|\.tar|\.tgz|\.zip$)", n):
                found.append(f"{ref}: {n}")
    return not found, "; ".join(found) or "none, on either ref"


@check("V42", ["STATE: Banana Native F7 build 4 (the hand-over ref holds build 5 plus patch 0016)"],
       "refs/builds/banana-f7 holds build 5's tree plus patch 0016: rebuilt on 7 Dec as 16d7c53 from a push that "
       "touched banana/, it picks upstream PR #710's clock floor (024b2509), applies 0015 (Automatic settings) and 0016 "
       "(the battery on the pace line) and not patch 0005 (the GPU clock floor that follows the frame, withdrawn); "
       "before it, 6be19c7 (5 Dec) held build 4 plus patch 0016 (chain D6.39, D6.110)",
       "git ls-remote of origin's refs/builds/banana-f7; that commit's message and build-info.txt; banana/patches, "
       "banana/withdrawn and banana/picks.tsv", "ref", network=True)
def _v42(ctx: Ctx):
    sha = _ref_commit(ctx, "refs/builds/banana-f7")
    if not sha:
        return False, "refs/builds/banana-f7 is not on origin"
    subject = _git(ctx.root, "log", "-1", "--format=%s", sha).strip()
    info = _git(ctx.root, "show", f"{sha}:build-info.txt")
    pick = "pick 024b2509" in info
    floor_patch = "GPU clock floor follows the frame" in info
    auto = "automatic settings" in info.lower()
    battery = "battery on the five-second pace line" in info
    foreign = _unheld_build_steps(ctx.root, info)
    return (pick and not floor_patch and auto and battery and not foreign,
            f"{sha[:7]}, '{subject[:70]}'; PR #710's pick {'there' if pick else 'missing'}; patch 0005 "
            f"{'applied' if floor_patch else 'not applied'}; patch 0015 {'applied' if auto else 'not applied'}; "
            f"patch 0016 {'applied' if battery else 'not applied'}; "
            + (f"built with steps this tree does not hold: {'; '.join(foreign)}" if foreign
               else "every step is a patch or pick this tree holds"))


def _unheld_build_steps(root: Path, info: str) -> List[str]:
    """The `applied:` steps of a Banana build-info.txt this tree does not hold: a pick whose commit is not in
    banana/picks.tsv, or a patch whose subject no file in banana/patches or banana/withdrawn carries. A ref built
    from a session branch's new patch shows up here until that branch is merged."""
    from email import message_from_bytes, policy
    subjects = set()
    for folder in ("banana/patches", "banana/withdrawn"):
        for f in sorted((root / folder).glob("*.patch")):
            head = f.read_bytes().split(b"\n\n", 1)[0].split(b"\n", 1)[1]
            subj = str(message_from_bytes(head, policy=policy.default).get("Subject", ""))
            subjects.add(re.sub(r"^\[PATCH[^\]]*\]\s*", "", " ".join(subj.split())))
    picks_file = root / "banana" / "picks.tsv"
    picks = picks_file.read_text(encoding="utf-8") if picks_file.exists() else ""
    unheld = []
    for m in re.finditer(r"^applied: [0-9a-f]+ (.+)$", info, re.M):
        step = m.group(1).strip()
        pm = re.match(r"pick ([0-9a-f]{7,})\b", step)
        if pm:
            if not re.search(rf"^{pm.group(1)}", picks, re.M):
                unheld.append(step[:60])
        elif " ".join(step.split()) not in subjects:
            unheld.append(step[:60])
    return unheld


# ── running them ─────────────────────────────────────────────────────────────

def _standing(root: Path) -> Optional[set]:
    """The chain's standing line IDs, or None when the chain cannot be read: a contradicted line that a fold
    has already marked (replaced, partly replaced, answered, withdrawn) carries its correction: only a live
    line (unmarked, or only refined) is still wrong as written."""
    try:
        from . import chain as chainmod
        ch = chainmod.Chain(root / "chain", root=root)
        return {i for i, r in ch.rows.items() if r.state == "live"} or None
    except Exception:
        return None


def run(root: Path = REPO, network: bool = False, only: Optional[Sequence[str]] = None) -> List[Dict]:
    ctx = Ctx(root)
    standing = _standing(root)
    out = []
    for c in CHECKS:
        if only and c.id not in only:
            continue
        if c.network and not network:
            status, detail = "skip", "needs the network (--refs)"
        else:
            try:
                ok, detail = c.run(ctx)
                status = "pass" if ok else "fail"
            except Skip as e:
                status, detail = "skip", str(e)
            except Exception as e:                      # a broken check fails loudly, never silently
                status, detail = "fail", f"the check itself broke: {type(e).__name__}: {e}"
        out.append({"id": c.id, "status": status, "kind": c.kind, "guards": list(c.guards),
                    "against": [a for a in c.against if standing is None or a in standing],
                    "marked": [a for a in c.against if standing is not None and a not in standing], "claim": c.claim, "evidence": c.evidence, "detail": detail})
    return out


def render(results: List[Dict]) -> str:
    out = []
    for r in results:
        out.append(f"{r['id']:4} {r['status'].upper():4} [{r['kind']}] guards {', '.join(r['guards'])}")
        if r["against"]:
            out.append(f"     contradicts {', '.join(r['against'])}"
                       + ("" if r["status"] == "pass" else " (not shown while the check fails)"))
        if r.get("marked"):
            out.append(f"     contradicted and already marked in the chain: {', '.join(r['marked'])}")
        out.append(f"     {r['detail']}")
        if r["status"] == "fail":
            out.append(f"     The line says: {r['claim']}")
            out.append(f"     Read: {r['evidence']}")
    counts = {s: sum(1 for r in results if r["status"] == s) for s in ("pass", "fail", "skip")}
    out.append("")
    out.append(f"{len(results)} checks against the evidence: {counts['pass']} pass, {counts['fail']} fail, "
               f"{counts['skip']} skipped.")
    if counts["fail"]:
        out.append("A failure: fix the stale line (and STATE.md, research/STALE-FIXED.md), or, when the evidence "
                   "changed on purpose, the claim in kit/f7kit/verify.py, in the same commit.")
    wrong = sorted({a for r in results if r["status"] == "pass" for a in r["against"]})
    if wrong:
        out.append("Wrong as written, by the evidence (fix or fold in their corrections): " + "; ".join(wrong) + ".")
    return "\n".join(out)


def render_markdown(results: List[Dict]) -> str:
    """The section for chain-inbox/AUDIT.md."""
    counts = {s: sum(1 for r in results if r["status"] == s) for s in ("pass", "fail", "skip")}
    out = ["## Checks against the evidence (`chain verify`)", "",
           "Each check reads the evidence itself (the phone's stored logs and dumps, the probe's result, the kit's "
           "code, the patch folders) and recomputes what the lines it guards say. "
           f"{len(results)} checks: {counts['pass']} pass, {counts['fail']} fail, {counts['skip']} skipped "
           "(the build refs need `chain verify --refs`).", "",
           "Guards: the lines the evidence must keep true. Contradicts: the lines it shows wrong as written, "
           "while the check passes; those a fold has already marked (replaced, partly replaced, answered, "
           "withdrawn) are named apart.", "",
           "| Check | Result | Guards | Contradicts | What it found |", "|---|---|---|---|---|"]
    for r in results:
        out.append(f"| {r['id']} | {r['status']} | {', '.join(r['guards'])} | {(', '.join(r['against']) or '-') + (f" (marked in the chain: {', '.join(r['marked'])})" if r.get('marked') else '')} | "
                   f"{r['detail'].replace('|', '/')} |")
    return "\n".join(out) + "\n"
