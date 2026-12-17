"""Recompute every number staged in this folder from the stored Banana Native logs.

    python3 -I chain-inbox/2026-12-04-sonnet-max-research-village-encoder/village_analysis.py

Reads the three logs of 3-4 December (warm-up, run A, run E) through kit/f7kit/heatlog.py plus the "pace cost"
lines, and prints six tables. A "window" is one five-second pace line. The house is the windows with 900-1,199 draws,
the village the windows with 2,900-3,599 draws. Nothing is written; nothing is fitted but one straight line.
"""
import bisect, collections, os, re, statistics as st, sys

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "kit"))
from f7kit import heatlog  # noqa: E402

LOGS = os.path.join(ROOT, "research", "12-fold7-heat-fix", "logs")
RUNS = {"warmup": "2026-12-03-204735-fold7-oot-title-warmup.log",
        "run-a": "2026-12-04-013335-fold7-oot-run-a.log",
        "run-e": "2026-12-04-030731-fold7-oot-run-e-cooler.log"}
COST = re.compile(r"pace cost up to frame (\d+).*?recording ([\d.]+) ms = draws ([\d.]+) \+ texture prepare ([\d.]+) "
                  r"\+ submission start ([\d.]+) .*?\+ commit ([\d.]+) \(encoder drain ([\d.]+).*?\+ other records ([\d.]+)"
                  r".*?replay thread on a core ([\d.]+) ms.*?encoder on a core ([\d.]+) ms.*?passes ([\d.]+) \((\d+)\)")
MEM = re.compile(r"\[mem\] rss: total (\d+) MiB \(pss \d+, in swap (\d+)\)")
SCENES = {"house": (900, 1200), "village": (2900, 3600)}


def med(v):
    return st.median(v) if v else float("nan")


def corr(x, y):
    mx, my = st.mean(x), st.mean(y)
    sx = sum((a - mx) ** 2 for a in x) ** .5
    sy = sum((b - my) ** 2 for b in y) ** .5
    return sum((a - mx) * (b - my) for a, b in zip(x, y)) / (sx * sy) if sx and sy else float("nan")


data = {}
for run, fn in RUNS.items():
    text = open(os.path.join(LOGS, fn), encoding="utf-8", errors="replace").read()
    p = heatlog.parse(text)
    cost = {}
    mem = []
    for n, line in enumerate(text.splitlines(), 1):
        m = COST.search(line)
        if m:
            cost[int(m.group(1))] = [float(g) for g in m.groups()[1:]]
        m = MEM.search(line)
        if m:
            mem.append((n, int(m.group(1)), int(m.group(2))))
    data[run] = (p, cost, mem)


def windows(run, scene):
    lo, hi = SCENES[scene]
    return [x for x in data[run][0]["pace"] if x["draws"] and lo <= x["draws"] < hi and x["fps"] and x["recording_ms"]
            and x["recording_cpu_ms"] and x["gpu_busy_p50_ms"] and x["gpu_mhz"]]


print("TABLE 1  frame period against the replay thread's wall time a frame (ms; medians of windows)")
for run in ("run-a", "run-e"):
    for scene in SCENES:
        by = collections.defaultdict(list)
        for x in windows(run, scene):
            by[x["thermal"]].append(x)
        for t, v in sorted(by.items()):
            if len(v) >= 8:
                print(f"  {run} {scene:7s} status {t} n={len(v):3d}  period {med([1000/x['fps'] for x in v]):5.1f}"
                      f"  recording {med([x['recording_ms'] for x in v]):5.1f}"
                      f"  (own CPU {med([x['recording_cpu_ms'] for x in v]):4.1f}, waiting {med([x['recording_ms']-x['recording_cpu_ms'] for x in v]):4.1f})"
                      f"  GPU busy {med([x['gpu_busy_p50_ms'] for x in v]):5.1f}  GPU MHz {med([x['gpu_mhz'][1] for x in v]):.0f}")

print("\nTABLE 2  GPU busy time x GPU clock (million cycles a frame), the GPU clock floor reading 100 % in all of them")
for run in ("run-a", "run-e"):
    for scene in SCENES:
        by = collections.defaultdict(list)
        for x in windows(run, scene):
            by[x["thermal"]].append(x)
        for t, v in sorted(by.items()):
            if len(v) >= 8:
                mc = [x["gpu_busy_p50_ms"] * x["gpu_mhz"][1] / 1000 for x in v]
                same = sum(1 for x in v if x["gpu_mhz"][0] == x["gpu_mhz"][1])
                print(f"  {run} {scene:7s} status {t} n={len(v):3d}  {med(mc):5.1f} M  (windows {min(mc):.1f}-{max(mc):.1f}; clock now = cap in {same} of {len(v)})")
allw = [x for r in RUNS for x in data[r][0]["pace"] if x["draws"] and x["gpu_busy_p50_ms"] and x["gpu_mhz"] and x["fps"]]
print("  pooled by draws a frame (all three logs):")
pts = []
for lo, hi in ((900, 1200), (1200, 2000), (2000, 2900), (2900, 3600)):
    s = [x for x in allw if lo <= x["draws"] < hi]
    if len(s) >= 6:
        d, m = med([x["draws"] for x in s]), med([x["gpu_busy_p50_ms"] * x["gpu_mhz"][1] / 1000 for x in s])
        pts.append((d, m))
        print(f"    {lo}-{hi}: n={len(s):3d}  median draws {d:.0f}  {m:5.1f} M cycles")
(d1, m1), (d2, m2) = pts[0], pts[-1]
slope = (m2 - m1) / (d2 - d1)
print(f"  straight line through the first and last bin: {m1 - slope * d1:.1f} M + {slope * 1000:.1f} k cycles a draw")
for lo, hi, mc in ((0, 0, 0),):
    pass
print("  GPU-only fps ceiling = clock / cycles:")
for scene, m in (("house", pts[0][1]), ("village", pts[-1][1])):
    print("    " + scene + ": " + ", ".join(f"{mhz} MHz -> {mhz / m:.0f} fps" for mhz in (660, 900, 1200)) +
          f"; clock for 30 fps {30 * m:.0f} MHz, for 20 fps {20 * m:.0f} MHz")

print("\nTABLE 3  where a frame's recording time goes (pace cost lines joined to pace lines by frame; ms)")
for run in ("run-a", "run-e"):
    for scene in SCENES:
        rows = [data[run][1][x["frame"]] for x in windows(run, scene) if x["frame"] in data[run][1]]
        if len(rows) >= 8:
            c = lambda i: med([r[i] for r in rows])
            print(f"  {run} {scene:7s} n={len(rows):3d}  recording {c(0):5.1f} = draws {c(1):4.1f} + texture {c(2):3.1f} + submission start {c(3):4.1f}"
                  f" + commit {c(4):4.1f} (encoder drain {c(5):4.1f}) + other {c(6):4.1f}"
                  f" | replay on core {c(7):4.1f} | encoder on core {c(8):4.1f} | passes {c(9):4.1f} ms, {c(10):.0f} calls, {1000*c(9)/c(10):.1f} us each")

print("\nTABLE 4  the CPU clocks the log sampled at the end of each window, against the ceiling (MHz)")
for run in ("run-a", "run-e"):
    for scene in SCENES:
        s = [x for x in windows(run, scene) if x["cpu_mhz"] and len(x["cpu_mhz"]) >= 2]
        if len(s) >= 8:
            m = lambda i, j: med([x["cpu_mhz"][i][j] for x in s])
            print(f"  {run} {scene:7s} n={len(s):3d}  cpu0-5 now {m(0,0):.0f} of {m(0,1):.0f}   cpu6-7 now {m(1,0):.0f} of {m(1,1):.0f}")

print("\nTABLE 5  GPU and CPU ceilings against skin headroom (windows with more than 900 draws)")
for run in ("run-a", "run-e"):
    for lo, hi in ((0.60, 0.76), (0.76, 0.85), (0.85, 0.95), (0.95, 1.05)):
        s = [x for x in data[run][0]["pace"] if x["draws"] and x["draws"] > 900 and x["headroom"] is not None and lo <= x["headroom"] < hi
             and x["gpu_mhz"] and x["cpu_mhz"] and len(x["cpu_mhz"]) >= 2]
        if len(s) >= 4:
            g = [x["gpu_mhz"][1] for x in s]
            print(f"  {run} headroom {lo:.2f}-{hi:.2f} n={len(s):3d} status {sorted(set(x['thermal'] for x in s))}  GPU cap {med(g):.0f} ({min(g):.0f}-{max(g):.0f})"
                  f"  CPU ceilings {med([x['cpu_mhz'][0][1] for x in s]):.0f} / {med([x['cpu_mhz'][1][1] for x in s]):.0f}")
print("  same run E, status 0, headroom 0.76-0.79 (scene against ceiling):")
for scene in SCENES:
    s = [x for x in windows("run-e", scene) if x["thermal"] == 0 and 0.76 <= x["headroom"] <= 0.79 and x["cpu_mhz"] and len(x["cpu_mhz"]) >= 2]
    if s:
        print(f"    {scene:7s} n={len(s):3d}  GPU cap {med([x['gpu_mhz'][1] for x in s]):.0f}  CPU ceilings {med([x['cpu_mhz'][0][1] for x in s]):.0f} / {med([x['cpu_mhz'][1][1] for x in s]):.0f}")
    else:
        print(f"    {scene:7s} no window")

print("\nTABLE 6  does the replay thread's waiting follow the game's swap? (Pearson r within one scene, windows after a memory line)")
for run in ("run-a", "run-e"):
    mem = data[run][2]
    lines = [m[0] for m in mem]
    for scene in SCENES:
        pairs = []
        for x in windows(run, scene):
            k = bisect.bisect_right(lines, x["line"]) - 1
            if k >= 0:
                pairs.append((x["recording_ms"] - x["recording_cpu_ms"], mem[k][2], mem[k][1]))
        if len(pairs) >= 8:
            print(f"  {run} {scene:7s} n={len(pairs):3d}  waiting {med([p[0] for p in pairs]):4.1f} ms  swap {min(p[1] for p in pairs)}-{max(p[1] for p in pairs)} MiB"
                  f"  game rss {min(p[2] for p in pairs)}-{max(p[2] for p in pairs)} MiB  r(wait, swap) = {corr([p[0] for p in pairs], [p[1] for p in pairs]):+.2f}")

print("\nPREDICTION  Keep cave walls off (chain D6.33: 75-90 % fewer passes), run E's village")
rows = [data["run-e"][1][x["frame"]] for x in windows("run-e", "village") if x["frame"] in data["run-e"][1]]
rec, passes = med([r[0] for r in rows]), med([r[9] for r in rows])
for cut in (0.75, 0.90):
    t = rec - cut * passes
    print(f"  {int(cut*100)} % fewer: recording {rec:.1f} -> {t:.1f} ms = {1000/t:.1f} fps (GPU busy would stay {med([x['gpu_busy_p50_ms'] for x in windows('run-e','village')]):.1f} ms)")
