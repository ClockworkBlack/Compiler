"""Rebuild timeline.tsv from the stored Banana Native logs (one row a five-second pace line).

    python3 research/12-fold7-heat-fix/runs-2026-12-04/make_timeline.py

Columns: run, log_line, clock (local time, rebuilt from the log's start time plus the pace windows, not logged: it runs a few
seconds early against the log's own frame times, so a quoted second can be one window off), thermal,
headroom, fps, draws, then the frame's cost a frame (p50 where named, else the window's mean):

  gpu_ms_p50      GPU busy
  span_ms_p50     recording start to GPU end
  recording_ms    the replay thread's recording, start to end: the host's frame. It is replay_cpu_ms of work
                  plus waits, mainly drain_ms (for the encoder) and slot_wait_ms (for the GPU)
  replay_cpu_ms   the replay thread's own CPU time in the recording ("its CPU"). Called host_cpu_ms before
                  4 Dec 2026, which it is not: the encoder thread's time is not in it
  drain_ms        the replay's wait for the encoder thread to drain ("encoder drain")
  slot_wait_ms    the replay's wait for a command buffer slot's GPU work
  encoder_cpu_ms  the encoder thread's time on a core (schedstat), beside the replay thread's
  passes_ms       the encoder's time in render pass calls; passes: their count

and gpu_mhz_now, gpu_mhz_cap, cpu0_cap_mhz, cpu6_cap_mhz, floor, cap_fps. The cost columns from drain_ms on come
from the "pace cost" line after each pace line; a log's first one has no thread times, so those cells are empty.
"""
import csv, datetime, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "kit"))
from f7kit import heatlog  # noqa: E402

LOGS = os.path.join(ROOT, "research", "12-fold7-heat-fix", "logs")
RUNS = [  # run name, log file, the log's start time (from its file name on the phone)
    ("warmup-3dec", "2026-12-03-204735-fold7-oot-title-warmup.log", "2026-12-03 20:47:35"),
    ("run-a", "2026-12-04-013335-fold7-oot-run-a.log", "2026-12-04 01:33:35"),
    ("run-e", "2026-12-04-030731-fold7-oot-run-e-cooler.log", "2026-12-04 03:07:31"),
]
COLUMNS = ["run", "log_line", "clock", "thermal", "headroom", "fps", "draws",
           "gpu_ms_p50", "span_ms_p50", "recording_ms", "replay_cpu_ms", "drain_ms", "slot_wait_ms",
           "encoder_cpu_ms", "passes_ms", "passes",
           "gpu_mhz_now", "gpu_mhz_cap", "cpu0_cap_mhz", "cpu6_cap_mhz", "floor", "cap_fps"]

with open(os.path.join(HERE, "timeline.tsv"), "w", newline="") as fh:
    w = csv.writer(fh, delimiter="\t")
    w.writerow(COLUMNS)
    for name, fn, start in RUNS:
        t0 = datetime.datetime.strptime(start, "%Y-%m-%d %H:%M:%S")
        p = heatlog.parse(open(os.path.join(LOGS, fn), encoding="utf-8", errors="replace").read())
        for r in p["pace"]:
            g = r["gpu_mhz"] or [None, None]
            caps = [c[1] for c in r["cpu_mhz"]] + [None, None]
            w.writerow([name, r["line"], (t0 + datetime.timedelta(seconds=r["at_s"])).strftime("%Y-%m-%d %H:%M:%S"),
                        r["thermal"], r["headroom"], r["fps"], r["draws"],
                        r["gpu_busy_p50_ms"], r["span_p50_ms"], r["recording_ms"], r["recording_cpu_ms"],
                        r["drain_ms"], r["slot_wait_ms"], r["encoder_core_ms"], r["passes_ms"], r["passes"],
                        g[0], g[1], caps[0], caps[1], r["floor"], r["cap_fps"]])
print("wrote", os.path.join(HERE, "timeline.tsv"))
