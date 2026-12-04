"""Rebuild timeline.tsv from the stored Banana Native logs (one row a five-second pace line).

    python3 chain-inbox/2026-12-04-fold7-runs/make_timeline.py

Columns: run, log_line, clock (local time, from the log's start time plus the pace windows), thermal,
headroom, fps, draws, gpu_ms_p50, replay_cpu_ms (the replay thread's own CPU time a frame, the pace line's
"its CPU"; until 4 Dec 2026 this column was called host_cpu_ms, which it is not: the encoder thread works
beside it), gpu_mhz_now, gpu_mhz_cap, cpu0_cap_mhz, cpu6_cap_mhz, floor, cap_fps, then from the same frame:
recording_ms (the replay's wall time a frame, which sets the frame when the game runs under its cap),
span_p50_ms (recording start to GPU end), encoder_drain_ms (the commit's wait for the encoder thread),
encoder_cpu_ms (the encoder thread's CPU time a frame), passes_ms and pass_calls (its render-pass calls).
The last four come from the "pace cost up to frame N" line with the pace line's frame number; empty where the
log has none.
"""
import csv, datetime, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "kit"))
from f7kit import heatlog  # noqa: E402

LOGS = os.path.join(ROOT, "research", "12-fold7-heat-fix", "logs")
RUNS = [  # run name, log file, the log's start time (from its file name on the phone)
    ("warmup-3dec", "2026-12-03-204735-fold7-oot-title-warmup.log", "2026-12-03 20:47:35"),
    ("run-a", "2026-12-04-013335-fold7-oot-run-a.log", "2026-12-04 01:33:35"),
    ("run-e", "2026-12-04-030731-fold7-oot-run-e-cooler.log", "2026-12-04 03:07:31"),
]

# "pace cost up to frame N, a frame: ... commit X (encoder drain Y, ...) ...; encoder on a core Z ms ... passes P (C)"
COST = re.compile(r"pace cost up to frame (\d+), a frame:.*?\(encoder drain ([\d.]+).*?encoder on a core ([\d.]+) ms"
                  r".*?passes ([\d.]+) \((\d+)\)")

with open(os.path.join(HERE, "timeline.tsv"), "w", newline="") as fh:
    w = csv.writer(fh, delimiter="\t")
    w.writerow(["run", "log_line", "clock", "thermal", "headroom", "fps", "draws", "gpu_ms_p50", "replay_cpu_ms",
                "gpu_mhz_now", "gpu_mhz_cap", "cpu0_cap_mhz", "cpu6_cap_mhz", "floor", "cap_fps",
                "recording_ms", "span_p50_ms", "encoder_drain_ms", "encoder_cpu_ms", "passes_ms", "pass_calls"])
    for name, fn, start in RUNS:
        t0 = datetime.datetime.strptime(start, "%Y-%m-%d %H:%M:%S")
        text = open(os.path.join(LOGS, fn), encoding="utf-8", errors="replace").read()
        p = heatlog.parse(text)
        cost = {}
        for ln in text.splitlines():
            m = COST.search(ln)
            if m:
                cost[int(m.group(1))] = [float(m.group(2)), float(m.group(3)), float(m.group(4)), int(m.group(5))]
        for r in p["pace"]:
            g = r["gpu_mhz"] or [None, None]
            caps = [c[1] for c in r["cpu_mhz"]] + [None, None]
            w.writerow([name, r["line"], (t0 + datetime.timedelta(seconds=r["at_s"])).strftime("%Y-%m-%d %H:%M:%S"),
                        r["thermal"], r["headroom"], r["fps"], r["draws"], r["gpu_busy_p50_ms"], r["recording_cpu_ms"],
                        g[0], g[1], caps[0], caps[1], r["floor"], r["cap_fps"],
                        r["recording_ms"], r["span_p50_ms"]] + cost.get(r["frame"], [None] * 4))
print("wrote", os.path.join(HERE, "timeline.tsv"))
