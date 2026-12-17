"""Every five-second window of the stored Banana Native logs, with the frame's cost split, as one table.

    python3 chain-inbox/2026-12-05-predictive-models/extract.py        (from the repository root)

Reads research/12-fold7-heat-fix/logs/*.log and writes windows.tsv beside this file: one row a "pace" line,
joined with the "pace cost" line of the same frame number (the thread times of the 1 Dec log sit on the next
line and are left empty). No AI, no network; the same input always gives the same file.

Time is `t_s`, seconds since the log's first frame (the kit's own clock, f7kit.heatlog). No wall-clock time
is written. Columns are described in README.md, "windows.tsv".
"""
from __future__ import annotations

import csv
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "kit"))
from f7kit import heatlog  # noqa: E402

LOGS = os.path.join(ROOT, "research", "12-fold7-heat-fix", "logs")
RUNS = [  # run, file, cooler on the phone
    ("d1-2330", "2026-12-01-233021-fold7-oot-banana-f7.log", 0),
    ("d2-1624", "2026-12-02-162444-fold7-oot-hot-start-closed-for-memory.log", 0),
    ("warmup", "2026-12-03-204735-fold7-oot-title-warmup.log", 0),
    ("run-a", "2026-12-04-013335-fold7-oot-run-a.log", 0),
    ("run-e", "2026-12-04-030731-fold7-oot-run-e-cooler.log", 1),
]
N = r"(-?\d+(?:\.\d+)?)"
COST = {  # column: pattern on the "pace cost" line
    "rec_draws_ms": r"= draws " + N,
    "rec_texprep_ms": r"texture prepare " + N,
    "rec_substart_ms": r"submission start " + N,
    "rec_wait_slot_ms": r"command buffer slot's GPU work " + N,
    "rec_commit_ms": r"\+ commit " + N,
    "rec_enc_drain_ms": r"encoder drain " + N,
    "rec_other_ms": r"other records " + N,
    "submits": r"all queue submits " + N,
    "replay_core_ms": r"replay thread on a core " + N,
    "replay_runq_ms": r"replay thread on a core [\d.]+ ms, waited for a core " + N,
    "enc_core_ms": r"encoder on a core " + N,
    "enc_runq_ms": r"encoder on a core [\d.]+ ms, waited for a core " + N,
    "enc_blocked": r"encoder on a core [^;]*?(\d+) blocked",
    "enc_preempted": r"encoder on a core [^;]*?(\d+) preempted",
    "enc_push_ms": r"push descriptors " + N,
    "enc_draws_ms": r"encoder calls ms \(count\):.*? draws " + N,
    "enc_passes_ms": r"passes " + N,
    "enc_passes_n": r"passes [\d.]+ \((\d+)\)",
    "enc_queries_n": r"queries [\d.]+ \((\d+)\)",
    "enc_partsubmit_ms": r"part submits " + N,
    "enc_partsubmit_n": r"part submits [\d.]+ \((\d+)\)",
    "drawpath_us": r"draw path " + N,
}
PACE_EXTRA = {
    "interval": r"interval (\d+) ",
    "interval_pct": r"interval \d+ (\d+) %",
    "adpf_ms": r"ADPF present period against " + N,
}
COLS = (["run", "cooler", "log_line", "t_s", "window_s", "frame", "frames", "thermal", "headroom", "fps", "cap_fps",
         "interval", "interval_pct", "panel_hz", "adpf_ms", "draws", "gpu_ms_p50", "gpu_ms_p90", "span_ms_p50",
         "span_ms_p90", "rec_ms", "rec_cpu_ms", "gpu_mhz_now", "gpu_mhz_cap", "cpu0_mhz_now", "cpu0_mhz_cap",
         "cpu6_mhz_now", "cpu6_mhz_cap", "floor_pct"] + list(COST))


def find(pat, s):
    m = re.search(pat, s)
    return m.group(1) if m else ""


def main():
    rows = []
    for run, fn, cooler in RUNS:
        text = open(os.path.join(LOGS, fn), encoding="utf-8", errors="replace").read()
        lines = text.splitlines()
        cost = {}
        for ln in lines:
            if "[vk] pace cost up to frame" in ln:
                cost[int(find(r"pace cost up to frame (\d+)", ln))] = ln
        prev_frame = None
        for r in heatlog.parse(text)["pace"]:
            ln = lines[r["line"] - 1]
            g = r["gpu_mhz"] or ["", ""]
            c = r["cpu_mhz"] + [["", ""], ["", ""]]
            row = {
                "run": run, "cooler": cooler, "log_line": r["line"], "t_s": r["at_s"], "window_s": r["window_s"],
                "frame": r["frame"], "frames": "" if prev_frame is None else r["frame"] - prev_frame,
                "thermal": r["thermal"], "headroom": r["headroom"], "fps": r["fps"], "cap_fps": r["cap_fps"],
                "panel_hz": r["panel_hz"], "draws": r["draws"], "gpu_ms_p50": r["gpu_busy_p50_ms"],
                "gpu_ms_p90": r["gpu_busy_p90_ms"], "span_ms_p50": r["span_p50_ms"], "span_ms_p90": r["span_p90_ms"],
                "rec_ms": r["recording_ms"], "rec_cpu_ms": r["recording_cpu_ms"],
                "gpu_mhz_now": g[0], "gpu_mhz_cap": g[1] or "", "cpu0_mhz_now": c[0][0], "cpu0_mhz_cap": c[0][1],
                "cpu6_mhz_now": c[1][0], "cpu6_mhz_cap": c[1][1],
                "floor_pct": find(r"KGSL (\d+) %", r["floor"]),
            }
            prev_frame = r["frame"]
            for k, pat in PACE_EXTRA.items():
                row[k] = find(pat, ln)
            cl = cost.get(r["frame"], "")
            for k, pat in COST.items():
                row[k] = find(pat, cl)
            rows.append(row)
    with open(os.path.join(HERE, "windows.tsv"), "w", newline="") as fh:
        w = csv.writer(fh, delimiter="\t", lineterminator="\n")
        w.writerow(COLS)
        for row in rows:
            w.writerow(["" if row.get(k) is None else row.get(k, "") for k in COLS])
    print("wrote windows.tsv:", len(rows), "windows")


if __name__ == "__main__":
    main()
