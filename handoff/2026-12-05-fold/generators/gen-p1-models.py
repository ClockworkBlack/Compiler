#!/usr/bin/env python3
"""Writes decisions/p1-models.jsonl (the folding agent's decisions for list p1-models)."""
import json
from pathlib import Path

OUT = Path("/tmp/claude-0/s/413540291416/scratchpad/fold/decisions/p1-models.jsonl")

W = "[windows.tsv](windows.tsv)"
ELOG = "[run E log](../../research/12-fold7-heat-fix/logs/2026-12-04-030731-fold7-oot-run-e-cooler.log)"
ALOG = "[run A log](../../research/12-fold7-heat-fix/logs/2026-12-04-013335-fold7-oot-run-a.log)"
VA = "[village_analysis.py](village_analysis.py)"
R14 = "[report 14 (expert)](../../research/14-expert-measurement-gaps/README.md)"
RUNS = "Ocarina of Time on Banana Native F7 build 4 (`3924821`), Qualcomm's driver, runs A (bare phone) and E (the cooler) of 4 Dec"
KCHK = ("repo: re-ran extract.py, frame_model.py, thermal_model.py and score.py in a scratch copy on 5 Dec; "
        "windows.tsv, frame-model.json, frame-validation.tsv, frame-forecast.tsv, thermal-model.json, "
        "thermal-validation.tsv, time-to-status.tsv and scores.tsv came out byte-identical")
XCHK = "repo: re-ran derive.py in a scratch copy on 5 Dec; derived.tsv came out byte-identical"
SCHK = "repo: re-ran village_analysis.py on the three stored logs on 5 Dec; tables 1-9 print these figures"

dec = []


def fold(sid, link, kind, cells, checked, marks=None):
    d = {"staged": sid, "action": "fold", "link": link, "kind": kind, "cells": cells, "checked": checked}
    if marks:
        d["marks"] = marks
    dec.append(d)


def held(sid, same, checked):
    dec.append({"staged": sid, "action": "held", "same_as": same, "checked": checked})


def hold(sid, reason):
    dec.append({"staged": sid, "action": "hold", "reason": reason})


def D(fact, label, source):
    return {"fact": fact, "label": label, "source": source}


def L(frm, therefore):
    return {"from": frm, "therefore": therefore}


def C(frm, conclusion, status):
    return {"from": frm, "conclusion": conclusion, "status": status}


def O(missing, how, needs, expect, decides):
    return {"the missing data": missing, "how to get it": how, "needs": needs, "we expect": expect,
            "it decides": decides}


# ---------------------------------------------------------------- data: the frame model (K), link 20
fold("KD1", 20, "D", D(
    f"{RUNS}: the frame period (1000 / fps) equals the replay thread's recording time a frame: median difference "
    "0.15 ms, mean absolute difference 0.35 ms (0.8 %) over 716 play windows (five-second pace lines with the GPU "
    "clock floor at 100 %, 300 draws or more and thread times)", "[F7]",
    f"{W}, columns `fps` and `rec_ms`; [frame-validation.tsv](frame-validation.tsv), row \"identity: period = recording\"; checked at the source, read 5 Dec"),
    KCHK + "; the same identity holds in all seven groups of the sonnet pass (village_analysis.py table 1, SD1)")
fold("KD2", 20, "D", D(
    f"{RUNS}: the replay thread's recording time a frame is its time on a core plus its wait for the encoder thread "
    "to drain plus its wait for the GPU: the three sum to within 0.68 ms (1.2 %, mean absolute) of the recording over "
    "the 716 play windows", "[F7]",
    f"{W}, columns `replay_core_ms`, `rec_enc_drain_ms`, `rec_wait_slot_ms`; [frame-validation.tsv](frame-validation.tsv), row \"identity: recording = …\"; {ELOG} line 14550 shows one such line; checked at the source, read 5 Dec"),
    KCHK + "; run E log line 14550 read: recording 82.4 ms, encoder drain 39.0, replay thread on a core 43.8")
fold("KD3", 20, "D", D(
    f"{RUNS}: the cooled porch view with the cooler seated (run E from 1,640 s, 74 windows, GPU 1,200 MHz, CPU caps "
    "3,532 / 4,473 MHz), medians a frame: period 84.0 ms; replay thread on a core 43.0 ms; encoder thread on a core "
    "61.1 ms, of which 19.7 ms ran while the replay thread still recorded and 41.3 ms after it (the drain); wait for "
    "the GPU 0.1 ms; GPU busy 48.6 ms; 3,084 draws", "[F7]",
    "[frame-model.json](frame-model.json), `scene_medians.E_porch_seated`; checked at the source, read 5 Dec"),
    KCHK + "; scene_medians.E_porch_seated read; run E log line 14550 (encoder 58.9 ms on a core) is one such window")
fold("KD4", 20, "D", D(
    f"{RUNS}: the bare porch view at thermal status 3 (run A, 180 windows, GPU 734 MHz, CPU caps 1,996 / 1,958 MHz), "
    "medians a frame: period 82.0 ms; replay thread on a core 40.8 ms; encoder thread on a core 58.1 ms (19.2 ms of "
    "it overlapping the recording, drain 39.2 ms); wait for the GPU 1.5 ms; GPU busy 76.2 ms; 3,241 draws. In these "
    "windows the CPU chain (replay + encoder − overlap) has a median of 79.5 ms and GPU busy plus 3.7 ms one of "
    "79.9 ms, the GPU side the larger in 60 %: the view was held by both", "[F7]",
    "[frame-model.json](frame-model.json), `scene_medians.A_porch`; checked at the source, read 5 Dec"),
    KCHK + "; the co-limit figures are the staged Belongs-to cell's (the 5 Dec audit), folded into the fact")
fold("KD5", 20, "D", D(
    f"{RUNS}: Link's house, medians a frame. Cooled (run E, 162 windows, GPU 900 MHz, cap of cpu0–5 2,400 MHz): "
    "period 34.7 ms, replay thread 26.1, encoder 17.8, drain 8.0, GPU busy 27.0. Bare at status 3 (run A, 126 "
    "windows, GPU 660 MHz, caps 1,996 / 1,958): period 45.7 ms, replay 33.1, encoder 22.1, drain 11.2, wait for the "
    "GPU 2.1, GPU busy 36.0", "[F7]",
    "[frame-model.json](frame-model.json), `scene_medians.E_house` and `A_house`; checked at the source, read 5 Dec"),
    KCHK)
fold("KD6", 20, "D", D(
    f"{RUNS}: the replay thread waited 5 ms a frame or more for the GPU in 40 play windows, all in run A, at GPU "
    "clocks of 525–832 MHz; its median wait by clock was 3.7 ms at 607 MHz (44 windows), 1.9 at 660 (143), 1.7 at "
    "734 (100) and 0.1–0.6 from 832 MHz up. In run E it was 0.1 ms at the porch", "[F7]",
    f"{W}, column `rec_wait_slot_ms`; checked at the source, read 5 Dec"), KCHK)
fold("KD7", 20, "D", D(
    f"{RUNS}: the cooled house in run E (950–1,100 draws, cap 30), medians by the cap of cpu0–5: at 1,996 MHz (24 "
    "windows) replay thread 32.4 ms, encoder 20.2 ms, 24.6 fps; at 2,227 (29) 29.5, 19.1, 26.8 fps; at 2,400 (48) "
    "26.5, 17.9, 28.8 fps; at 2,745 (61) 24.0, 16.5, 30.0 fps", "[F7]",
    f"{W}, run-e rows with 950–1,100 draws and cap 30, grouped by `cpu0_mhz_cap`; checked at the source, read 5 Dec"),
    KCHK + "; regrouped windows.tsv myself: the same four rows")
fold("KD8", 20, "D", D(
    f"{RUNS}: the bare porch in run A (3,200–3,400 draws, cap 20), medians by the cap of cpu6–7: at 1,689 MHz (52 "
    "windows) replay thread 44.2 ms, encoder 64.0 ms, period 87.0 ms; at 1,958 (110) 39.6, 57.4, 80.6; at 2,246 (13) "
    "41.9, 53.8, 78.1; at 2,649 (2) 31.2, 47.4, 69.7", "[F7]",
    f"{W}, run-a rows with 3,200–3,400 draws and cap 20, grouped by `cpu6_mhz_cap`; checked at the source, read 5 Dec"),
    KCHK + "; regrouped windows.tsv myself: the same rows (39.5 / 57.5 at 1,958 by my rounding)")
fold("KD11", 20, "D", D(
    f"{RUNS}: the encoder thread's 61.1 ms a frame at the cooled porch (run E, seated), by call: pass calls 33.2 ms "
    "(1,822 a frame; 909 render passes), part submits 15.3 ms (46), push descriptors 5.2 ms, draws 2.9 ms; it waited "
    "0.2 ms for a core and was switched out 9 times blocked and 5 times preempted a frame. In the cooled house: pass "
    "calls 10.8 ms (565), part submits 0.0", "[F7]",
    f"{W}, columns `enc_*`; {ELOG} line 14550 is one such line; checked at the source, read 5 Dec"),
    KCHK + "; run E log line 14550 read: passes 32.11 ms (1,819), part submits 17.70 (46), push descriptors 5.18, draws 2.74, 9 blocked / 5 preempted")
fold("KD12", 20, "D", D(
    f"{RUNS}: the seated porch windows held 57–72 frames each (11.3–14.3 fps), not a fixed number. Of the frames the "
    "log times singly (its `[longframe]` lines, only frames the runner calls long), 28 % of 53 at the cooled porch "
    "and 19 % of 31 at the bare porch lay within 2.0 ms of a whole number of 60 Hz refreshes, where chance gives 24 %",
    "[F7]",
    f"{W}, column `frames`; {ELOG} and {ALOG}, `[longframe]` lines of 1,650–2,020 s and 1,600–2,440 s (only frames the runner calls long are listed); checked at the source, read 5 Dec"),
    KCHK + "; counted the [longframe] lines myself: 15 of 53 (run E) and 6 of 31 (run A) within 2.0 ms of a multiple of 1000/60 ms")

# ---------------------------------------------------------------- data: clusters (K), link 10
fold("KD9", 10, "D", D(
    f"{RUNS}, which CPU cluster was busy, from the one clock sample each five-second line carries: at the bare porch "
    "(run A, 180 windows) cpu6–7 stood at their cap in 100 % and cpu0–5 at 1,200 MHz or less in 83 %; at the cooled "
    "porch, seated (run E, 74 windows), cpu6–7 stood at 1,100 MHz or less in 57 % and at their cap in 4 %; in the "
    "cooled house (162 windows) cpu6–7 were at 1,100 MHz or less in 85 % while cpu0–5 stood at their cap in 98 %",
    "[F7]",
    f"[frame-model.json](frame-model.json), `cluster_use`; {W}, `cpu0_mhz_now`, `cpu6_mhz_now`; checked at the source, read 5 Dec"),
    KCHK + "; cluster_use read; the sonnet pass's medians agree (village_analysis.py table 4: run A porch cpu0-5 1,152 of 1,996, cpu6-7 1,958 of 1,958; run E porch 2,745 of 3,532 and 1,017 of 4,473)")
fold("KD10", 10, "D", D(
    f"{RUNS}: at the cooled porch, seated (run E from 1,640 s, over 2,500 draws, 74 windows), cpu0–5 ran under their "
    "cap in 99 % of windows: median 2,745 MHz (exactly 2,745 in 54 %, quartiles 2,227–2,745) under a cap of 3,532 "
    "MHz in 92 %", "[F7]",
    f"{W}, run-e rows from 1,640 s with over 2,500 draws; checked at the source, read 5 Dec"),
    KCHK + "; run E log lines 13759 and 13788 read 'CPU MHz 2745/3532 1017/4473'")

# ---------------------------------------------------------------- data: heat (K), link 5
fold("KD13", 5, "D", D(
    f"{RUNS}: run A, counted from the end of the last quiet window before the save loaded (634 s, headroom 0.70): "
    "headroom 0.77 at 10 s, 0.84 and status 1 at 15 s, 0.92 and status 2 at 40 s, 1.00 at 176 s. These are the same "
    "events counted from the save's load 5 s later", "[F7]",
    f"{W}, run-a rows 634–814 s; checked at the source, read 5 Dec"),
    KCHK + "; read the run-a rows 628-819 s myself: 0.70 at 633.3 s, 0.77 at 643.7, 0.84 (status 1) at 648.7, 0.92 (status 2) at 673.8, 1.00 at 808.9")
fold("KD14", 5, "D", D(
    f"{RUNS}: in run E's 107 play windows at headroom 0.82–0.94 the GPU cap was 1,200 MHz in 82 % and the cap of "
    "cpu0–5 3,532 MHz in 74 %; in run A's 12 windows in that band, 17 % and 8 %. In run E's 155 windows at "
    "0.75–0.80 the GPU cap was 1,200 MHz in 12 % (median 900) and the CPU cap 3,532 in 1 % (median 2,400)", "[F7]",
    f"{W}, `headroom`, `gpu_mhz_cap`, `cpu0_mhz_cap`; checked at the source, read 5 Dec"),
    KCHK + "; recounted from windows.tsv myself: 107 windows 0.82/0.74, 12 windows 0.17/0.08, 155 windows 0.12/0.01, medians 900 and 2,400")
fold("KD15", 5, "D", D(
    f"{RUNS}: with the cooler on, as run E's view went from house to porch (960 to 2,939 draws, cap 30 to 20), "
    "headroom stepped from 0.77 to 0.91 in one five-second window (1,053 to 1,058 s, status 0 to 2), and later from "
    "0.81 to 0.70 in 15 s (1,611 to 1,627 s, about 3,080 draws, as the air conditioning went off by the owner's "
    "notes); the porch read a median of 0.89 before 1,640 s and 0.70 after, at the same load. The owner's notes put "
    "a re-seating of the cooler at the first step", "[F7]",
    f"{W}, run-e rows 1,038–1,098 s and 1,586–1,657 s; [run E's notes](../../research/12-fold7-heat-fix/logs/2026-12-04-run-e-notes.md); checked at the source, read 5 Dec"),
    KCHK + "; run E's notes read (re-seated 3:14-3:30, AC about 3:29-3:34)")
fold("KD16", 5, "D", D(
    f"{RUNS}: run A, two pauses in play: with the load gone (about 200 draws) headroom fell from 0.96 to 0.90 in 15 s "
    "(728 to 743 s) and was back at 0.95 within 10 s of play resuming; later from 0.99 to 0.96 in 10 s (818 to 828 s)",
    "[F7]", f"{W}, run-a rows 723–768 s and 808–848 s; checked at the source, read 5 Dec"), KCHK)
fold("KD17", 5, "D", D(
    f"{RUNS}: run E, the save's load with the cooler on: headroom 0.55 before, 0.68 at 10 s, 0.71 at 15 s, 0.73 at "
    "25 s, 0.74 at 45 s", "[F7]", f"{W}, run-e rows 203–258 s; checked at the source, read 5 Dec"), KCHK)
fold("KD18", 5, "D", D(
    "The bare Fold 7 at Ocarina's title screen (Banana Native F7 build 4, GPU at 160 MHz, 30 fps): in run A (4 Dec) "
    "headroom fell from 0.78 to 0.71 in about 120 s and read 0.69–0.71 in minutes 8 to 10; in the 3 Dec warm-up it "
    "fell from 0.78 to 0.71 in 410 s; both were still falling. Run E's bare title screen, started from rest (0.47 "
    "screen off), read 0.61–0.65 before the cooler went on", "[F7]",
    f"{W}, run-a rows 8–620 s and warmup rows; checked at the source, read 5 Dec"), KCHK)

# ---------------------------------------------------------------- data: the expert pass (X)
fold("XD1", 11, "D", D(
    f"{RUNS}: run A's porch (cap 20, bare, status 3): GPU busy median 76.0 ms over 191 five-second windows, 95 % "
    "interval 74.8–81.5 ms (stationary bootstrap)", "[F7]",
    "[timeline](../2026-12-04-fold7-runs/timeline.tsv), run A rows with 3,200–3,400 draws; [derived.tsv](derived.tsv); checked at the source, read 5 Dec"),
    XCHK)
fold("XD2", 11, "D", D(
    f"{RUNS}: run E's porch at status 0 (the cooler, every cap at its top): GPU busy median 48.6 ms over 72 windows, "
    "95 % interval 48.5–48.6 ms", "[F7]",
    "[timeline](../2026-12-04-fold7-runs/timeline.tsv), run E rows 03:35–03:41 with over 2,500 draws; [derived.tsv](derived.tsv); checked at the source, read 5 Dec"),
    XCHK)
fold("XD3", 11, "D", D(
    f"{RUNS}: the GPU clock read at each window's end at run A's porch had a median of 734 MHz and an interquartile "
    "range of 660–734 MHz; at run E's porch it was 1,200 MHz throughout", "[F7]",
    "[timeline](../2026-12-04-fold7-runs/timeline.tsv), `gpu_mhz_now`; checked at the source, read 5 Dec"),
    "repo: timeline.tsv, run A rows with 3,200-3,400 draws: quartiles of gpu_mhz_now 660, 734, 734 (191 rows), recomputed 5 Dec")
fold("XD4", 20, "D", D(
    f"{RUNS}: the porch read 12.2 fps in run A (95 % 11.8–12.4) and 11.9 fps in run E at status 0 (11.8–12.0), "
    "though its GPU busy time fell 36 % (76.0 to 48.6 ms)", "[F7]",
    "[derived.tsv](derived.tsv), rows A_porch and E_porch_s0; checked at the source, read 5 Dec"), XCHK)
fold("XD5", 20, "D", D(
    f"{RUNS}: Link's house read 21.9 fps in run A (95 % 21.6–22.2, 127 windows) and 28.9 fps in run E (27.2–29.9, "
    "155 windows), stationary bootstrap", "[F7]",
    "[derived.tsv](derived.tsv), rows A_house and E_house; checked at the source, read 5 Dec"), XCHK)
fold("XD6", 20, "D", D(
    f"{RUNS}: two of run E's porch pace lines at status 0 (log lines 13759 and 13788) read \"interval 3 100 %\" "
    "with \"window 20 fps, panel 60.00 Hz\" (60.02 on the second) while the same lines read 11.6 and 12.1 fps: the "
    "interval field gives the hold the game asked for, not the period it reached", "[F7] (the lines); [inferred] (the reading)",
    f"{ELOG}, lines 13759 and 13788; checked at the source, read 5 Dec"),
    "repo: run E log lines 13759 and 13788 read on 5 Dec ('interval 3 100 %; 11.6 fps ... window 20 fps, panel 60.00 Hz' and '12.1 fps ... panel 60.02 Hz'); the fps of the same lines added from them")
fold("XD7", 18, "D", D(
    "The panel rate printed on Banana Native F7 build 4's pace lines changed within one session in Ocarina's runs of "
    "4 Dec: run E (the cooler) 30.00–30.01 Hz on 194 lines, 60.00–60.02 Hz on 182 and 120.00–120.06 Hz on 24; run A "
    "(bare) 30.00–30.01 Hz on 225, 60.00–60.03 Hz on 176 and 120.01–120.06 Hz on 91", "[F7]",
    f"{ELOG} and {ALOG}, counts of \"panel N Hz\"; checked at the source, read 5 Dec"),
    "repo: counted 'panel N Hz' on the pace lines of both logs on 5 Dec. Corrected from the staged text, which gave run E no 120 Hz lines (it has 24) and run A only its 120.03-120.04 Hz lines (70 of 91), leaving out its 30 and 60 Hz counts",
    marks=[{"id": "D18.27", "how": "refined", "note": "the panel rate also moved within each Ocarina run of 4 Dec, between 30, 60 and 120 Hz"}])
fold("XD12", 20, "D", D(
    f"{RUNS}: the five-second windows are strongly autocorrelated: lag-1 autocorrelation of GPU busy time 0.82–0.95 "
    "in four of five scenes (run A's house and porch, run E's house and its porch at status 2) and 0.55 in run E's "
    "porch at status 0; automatic block lengths of 2.6–18.4 windows", "[F7]",
    "[derived.tsv](derived.tsv), columns `acf_lag1` and `block_len`; checked at the source, read 5 Dec"),
    XCHK + ". Corrected from the staged '0.84-0.95': derived.tsv gives gpu_ms_p50 lag-1 values 0.93, 0.84, 0.95 and 0.82 (E_porch_s2), 0.55 (E_porch_s0)")
fold("XD16", 10, "D", D(
    "Aaron Kling's SM8750 CPU OPP patch (5 Jun 2026), built from a CQ8725S device's cpufreq tables, lists 16 steps "
    "for cpu0–5 (384 to 3,532.8 MHz, including 1,996.8, 2,227.2, 2,400, 2,745.6 and 3,072) and 14 for cpu6–7 "
    "(1,017.6 to 4,089.6 MHz, including 3,801.6), with no 3,840, 4,281.6 or 4,473.6", "[doc] (a patch for another SM8750 device)",
    "https://ratatoskr.run/b4-sent/2026/06/17096217 (5 Jun 2026); checked at the source, read 5 Dec; " + R14 + ", B2"),
    "report only: report 14 (expert), B2, which gives the same steps; the patch page could not be fetched here (no network)")
fold("XD17", 10, "D", D(
    "Ankit Sharma's unmerged patch \"arm64: dts: qcom: sm8750: Add capacity and DPC properties\" (26 Dec 2025) gives "
    "cpu0–5 capacity-dmips-mhz 1,792 and dynamic-power-coefficient 238, cpu6–7 1,894 and 588; reviewers asked "
    "whether SCMI cpufreq already supplies the energy model and how the values were obtained, and no answer is shown",
    "[doc] (an unmerged patch)",
    "https://patchew.org/linux/20251226123258.1444419-1-ankit.sharma%40oss.qualcomm.com (26 Dec 2025); checked at the source (patchew mirror; lkml.org refused the fetch), read 5 Dec; " + R14 + ", B1"),
    "report only: report 14 (expert), B1 (no network here)")
fold("XD18", 10, "D", D(
    "A forum post (12 Nov 2024), citing Geekerwan, lists SPECint-against-watts points for the Dimensity 9400's X925 "
    "and the Snapdragon 8 Elite's Oryon L cores together (8.7+ at 7.5+ W, 8.5 at 6 W, 8 at 4 W, 6 at 2 W) and "
    "\"Phoenix M maxes at 5.22 at 2.5 W\"; it names no clock or test phone and does not say which chip each point is",
    "[lead]",
    "https://realworldtech.com/forum/?curpostid=221177&threadid=221177 (12 Nov 2024); checked at the source, read 5 Dec; " + R14 + ", B1"),
    "report only: report 14 (expert), B1")
fold("XD19", 10, "D", D(
    "Mainline Linux's schedutil governor (kernel 6.6 documentation) computes f_des := min(f_max, 1.25 u × f_max): it "
    "asks for 1.25 times the utilisation times the top clock. Whether Samsung's Fold 7 kernel uses schedutil or "
    "Qualcomm's WALT is unread", "[doc]",
    "https://www.kernel.org/doc/html/v6.6/scheduler/schedutil.html (kernel 6.6); checked at the source, read 5 Dec; " + R14 + ", B2"),
    "report only: report 14 (expert), B2 (it adds that Qualcomm phone kernels use WALT, a lead; that is why the last sentence says unread)")
fold("XD20", 10, "D", D(
    "Android's SystemHealthManager.getCpuHeadroom and getGpuHeadroom were added in API level 36 (Android 16, this "
    "phone's) and return an estimate of spare CPU or GPU capacity from 0 to 100 (0: no more resources can be "
    "granted), or NaN; the CPU call has a minimum polling interval (getCpuHeadroomMinIntervalMillis). Untried on "
    "the Fold 7", "[doc]",
    "https://developer.android.com/reference/android/os/health/SystemHealthManager (current); checked at the source, read 5 Dec; " + R14 + ", B2"),
    "report only: report 14 (expert), B2")
fold("XD21", 20, "D", D(
    "Perfetto's newest release as read on 5 Dec 2026 is v59.1, dated 2026-10-23; v59.0 (2026-10-22) was never "
    "released, because of a build failure", "[doc]",
    "https://github.com/google/perfetto/blob/main/CHANGELOG ; checked at the source, read 5 Dec; " + R14 + ", C1"),
    "report only: report 14 (expert), C1 (v59.1 of 23 Oct 2026); no Perfetto clone or pool entry here")
fold("XD22", 20, "D", D(
    "Perfetto's power-rail data source (ODPM) \"requires the dedicated hardware on the device\", which \"is not yet "
    "available on most production phones\"; Android Studio's Power Profiler says ODPM is only on Pixel 6 and later "
    "Pixels. Whether the Fold 7 has any rail is unread", "[doc]",
    "https://perfetto.dev/docs/data-sources/battery-counters (no date shown); https://developer.android.com/studio/profile/power-profiler (current); checked at the source, read 5 Dec; " + R14 + ", C1"),
    "report only: report 14 (expert), C1")
fold("XD23", 20, "D", D(
    "The AOSP Wattson page (last updated 2026-12-02) lists Qualcomm SM8750 with \"Samsung S25\" as its example device; "
    "its how-to page gives minimum builds only for Pixels and says other supported devices have none for CPU "
    "estimation; neither page says how the SoC is detected. Untried on the Fold 7", "[doc]",
    "https://source.android.com/docs/core/power/wattson/wattson and https://source.android.com/docs/core/power/wattson/how-to-wattson (both last updated 2026-12-02); checked at the source, read 5 Dec; " + R14 + ", C1"),
    "report only: report 14 (expert), C1")
fold("XD24", 20, "D", D(
    "Perfetto's trace proto (since v41; v40 and a 2021 copy said the reverse) says a negative `current_ua` is "
    "current drained from the battery and a positive one current from a charger; Perfetto's battery page shows "
    "negative `batt.current_ua` in its example and positive current when charging on USB, and a 2026 guide agrees. "
    "Which sign Samsung's `current_now` uses on the Fold 7 is unread", "[doc]",
    "google/perfetto main and v41.0, protos/perfetto/trace/power/battery_counters.proto lines 28–29 (v40.0 and 55fac0c2 of 2021 the reverse; read 5 Dec) ; https://perfetto.dev/docs/data-sources/battery-counters ; https://androidperformance.com/en/2026/05/04/Android-Perfetto-16-GPU-Power-Counters/ (4 May 2026); checked at the source, read 5 Dec; " + R14 + ", C1"),
    "report only: report 14 (expert), C1 (corrected there on 5 Dec); no Perfetto clone here")
fold("XD27", 5, "D", D(
    "Tech Advisor's Galaxy Z Fold 7 review unit (Luke Baker, 25 Jul 2025) scored 52 % stability in 3DMark's Wild "
    "Life Extreme stress test, and as low as 22 % \"when the ambient temperatures were higher\": the same unit",
    "[F7-other] (Tech Advisor's review unit)",
    "https://www.techadvisor.com/article/2840708/samsung-galaxy-z-fold-7-review.html (25 Jul 2025); checked at the source, read 5 Dec; " + R14 + ", A6"),
    "report only: report 14 (expert), A6. Label corrected from the staged [8E]: a reviewer's Fold 7 is [F7-other] (CLAUDE.md). D5.8 already holds the 22 % run; this adds that it was the 52 % unit",
    marks=[{"id": "D5.8", "how": "refined", "note": "the 22 % run was Tech Advisor's unit, which kept 52 % in cooler air"}])
fold("XD29", 20, "D", D(
    "Two Google Nexus 6P units held at 26 °C (±0.5 °C) differed by 10 % in performance and 12 % in energy (\"Quantifying "
    "Process Variations and Its Impacts on Smartphones\", ISPASS 2019 by its file name; five models tested)",
    "[other] (Nexus 6P)",
    "https://bpb-us-e1.wpmucdn.com/sites.tufts.edu/dist/7/3034/files/2019/12/ispass19-processvariations.pdf (ISPASS 2019 by its file name; the paper states no venue); checked at the source, read 5 Dec; " + R14 + ", A1 and A6"),
    "report only: report 14 (expert), A1 (its device-transfer row: up to 10 % in performance, 12 % in energy) and A6")
fold("XD31", 10, "D", D(
    "The SM8750 values of XD17, 1,894 / 588 and 1,792 / 238, are the SM8650's (Cortex-X4 and A720 cores) in its "
    "device tree; in 2026 Neil Armstrong's patches raised the SM8650's capacity-dmips-mhz to 3,591 and 2,909 after new "
    "benchmarks, keeping the coefficients", "[doc] (read in search excerpts of the patches)",
    "https://lkml.iu.edu/2601.3/05454.html (28 Jan 2026), https://lkml.iu.edu/2604.2/06081.html (v2), https://lkml.rescloud.iu.edu/hypermail/linux/kernel/2606.1/15370.html (v3); checked at the source (search excerpts of the patches), read 5 Dec; " + R14 + ", B1"),
    "report only: report 14 (expert), B1 ('Withdrawn on checking (5 Dec)'); the staging session read search excerpts only, so the label says so")

# ---------------------------------------------------------------- data: the sonnet pass (S)
fold("SD3", 20, "D", D(
    "GPU cycles a frame (GPU busy × GPU clock) grow with the draw count in Ocarina's three stored logs of 3–4 Dec "
    "(the title warm-up and runs A and E, Banana Native F7 build 4), pooled: a median of 1,025 draws cost 24.2 M "
    "cycles (304 windows), 1,462 draws 36.0 M (12), 2,404 draws 47.2 M (13), 3,207 draws 58.1 M (381). A straight line "
    "through the first and last bins, 8.3 M + 15.5 k cycles a draw, sits 5 M under the second bin and 1.6 M under the "
    "third", "[F7]", f"{VA} table 2"), SCHK)
fold("SD8", 5, "D", D(
    f"{RUNS}: windows over 900 draws, binned by skin headroom: within each bin of 85 or more windows the CPU cap pair "
    "took 8 to 12 values spanning 11–14 rows of Samsung's limiter table. Run E at 0.60–0.76 (99 windows, status 0): "
    "3,532 / 4,473 MHz in 64, nine pairs; GPU cap 1,200 in 91. Run E at 0.76–0.85 (174, status 0–2, 145 of them the "
    "house): 2,400 / 2,438 in 49, 2,745 / 2,649 in 42, 3,532 / 4,473 in 27, eight pairs; GPU 900 in 93, 1,200 in 37. "
    "Run E at 0.85–0.95 (85, status 1–2, 83 the porch): 3,532 / 4,473 in 52, twelve pairs; GPU 1,200 in 66. Run A at "
    "0.95 and over (341, status 2–3): 1,996 / 1,958 in 178, 1,785 / 1,689 in 107, eleven pairs; GPU 660 in 143. Scene "
    "and time are mixed with headroom", "[F7]", f"{VA} tables 5 and 9"),
    SCHK + "; the rows each bin spans counted from table 8's row numbers (rows 1-12, 1-12, 1-14, 7-17). Shortened from the staged line: the 8-window run A bin and the per-scene medians are left out")
fold("SD9", 10, "D", D(
    f"{RUNS}: the replay thread's wait for the encoder does not follow the game's memory in swap. In both porch window "
    "sets the game kept about 5 GiB in swap and under 1.3 GiB resident (swap 4,888–5,184 MiB in run A, 5,052–5,167 in "
    "run E) and waited 42.0 and 40.9 ms; the house waited 12.4 ms in run A (swap 3,365–5,190 MiB) and 8.3 ms in run E "
    "(swap 21–5,167 MiB). Within one scene the correlation of the wait with swap is r = +0.36 (house, run A), −0.27 "
    "(house, run E), −0.02 and +0.01 (porch)", "[F7]",
    f"{VA} table 6, `[mem] rss` lines of the two logs"),
    SCHK + ". Corrected from the staged '3.4-5.2 GiB in swap' for the house, which holds for run A only; run E's house swap ranged 21-5,167 MiB (table 6)")
fold("SD10", 10, "D", D(
    "Every CPU cap pair in Ocarina's three logs of 3–4 Dec on the Fold 7 is a row of Samsung's Galaxy S25+ limiter "
    "table (D10.51): 17 distinct pairs in 976 windows, from 3,532 / 4,473 down to 960 / 1,017 MHz (performance / "
    "prime), none off the table. They are the table's top 17 rows, every one seen, and run A alone shows all 17; the "
    "bottom six (prime 1,017.6 with performance 748.8) never appear. Ten are new beside D10.51's seven, among them "
    "3,532 / 4,281, 3,321 / 4,089, 3,072 / 3,840 and 2,745 / 2,649 (performance above prime). The top row is both "
    "clusters' highest clock, so a window there cannot be told from a released limit (-1)",
    "[F7] (the pairs); [doc] (Galaxy S25+ kernel source, for the table)",
    f"{VA} table 8; `pa2q_kor_singlex_w00_r10.dts` lines 756–763 in the GitHub mirror android_kernel_samsung_sm8750_pa2q (`limit,max_table`, 23 rows), read 4 Dec 2026"),
    SCHK + "; counted the pairs per log myself from the pace lines: run A has all 17, run E 13, the warm-up 10; the table rows are the script's copy of D10.51's table (no kernel clone here)",
    marks=[{"id": "D10.51", "how": "refined", "note": "17 pairs by 4 Dec, the table's top 17 rows, none off it"},
           {"id": "D5.49", "how": "refined", "note": "17 pairs by 4 Dec, all rows"}])

# ---------------------------------------------------------------- logic: the frame model, link 20
fold("KL1", 20, "L", L("KD1, KD2, KD3, KD4",
    "The frame is not the slowest of three stages. The replay thread records, then waits for the encoder to drain, "
    "so their times add, less the part the encoder does while the replay thread still records: period = max(1000 / "
    "cap, R + E − V, G + c_g), with R the replay thread on a core, E the encoder on a core, V their overlap, G GPU "
    "busy and c_g = 3.7 ms (95 % 0.8–5.0). From the measured stage times this form misses the period by 2.0 % (mean "
    "absolute, 716 windows of runs A and E; in sample, as V and c_g are fitted on them); max(R, E, G) misses by 14.3 % "
    "and is 23 ms short at the cooled porch (16 fps where 12 was measured); R + E + G is 98 % over [inferred]"),
    KCHK + "; frame-validation.tsv rows 'form: ...' read (2.0 %, 14.3 %, 98.4 %; E_porch_seated median error -22.82 ms)")
fold("KL2", 20, "L", L("KD3, KD4, KD5",
    "The GPU term of the frame model: G = (7.96 + 0.01306 D) × (1200 / f)^α ms, with D draws a frame and f the GPU "
    "clock in MHz, α = 0.83 (95 % 0.79–0.87) and 13.1 µs a draw (13.0–15.0), fitted on the 716 play windows of runs A "
    "and E (4 Dec). Out of sample: fitted on run A alone (α 0.87) it gives run E's GPU time within 2.6 %; fitted on "
    "run E alone (α 1.00, its clock moved little) it gives run A's within 12.4 %; on the 1–2 Dec hot starts at "
    "160–443 MHz (older builds) it fails (99 %). So α is 0.8–1.0, and the fit holds from 525 to 1,200 MHz only "
    "[inferred]"),
    KCHK + "; frame-model.json parameters (alpha 0.83, 0.7898-0.87; g1 0.01306, 0.013-0.015) and the three 'GPU time, out of sample' rows read")
fold("KL3", 20, "L", L("KD3, KD5, KD6, KD7, KD8",
    "The CPU chain of the frame model. Cool regime (run E: cooler on, threads on cpu0–5): R = (14.4 + 0.00923 D) "
    "x^−0.95, E = (−5.3 + 0.02145 D) x^−0.60, V = (3.0 + 0.00541 D) x^−1.05, with x = min(cap of cpu0–5, 2,745) / "
    "2,745; at x = 1 the chain is 6.0 + 0.0253 D ms (per draw 0.0244–0.0258): 84.0 ms at the porch's 3,084 draws, "
    "31.9 ms at the house's 1,022. Throttled regime (run A: bare, threads on cpu6–7): R = (26.8 + 0.00412 D) x^−0.65, "
    "E = (3.1 + 0.01682 D) x^−0.70, V = (6.1 + 0.00391 D) x^−0.70, x = cap of cpu6–7 / 1,958. The GPU holds the "
    "frame only when G + c_g passes the chain: below about 650 MHz at the porch and 860 MHz in the house for the cool "
    "chain; run A's chain meets G + c_g at about 740 MHz at the porch and 610 MHz in the house, which is why run A's "
    "porch, at 734 MHz, was held by both [inferred]"),
    KCHK + "; frame-model.json parameters cool_* and throttled_*, derived.cool_chain_ms_per_draw read")
fold("KL4", 20, "L", L("KL1, KL2, KL3",
    "What the frame model predicts. End to end, from draws, clocks and the cap alone, it gives the period within 5.2 % "
    "in sample and within 11.2 % on the walks between the two fitted views (57 windows left out of the fit; 13.6 % on "
    "the 23 with 1,150–2,900 draws). A forecast for a view never fitted carries about 17 % (the RMS error on those "
    "23 transition windows, mostly run A's), so about ±28 % at 90 % if the error is normal. Cool regime, every cap at "
    "its top, threads on cpu0–5: 20 fps needs 1,740 draws or fewer (1,718–1,773 from the fit alone; about "
    "1,450–2,050 with the 17 %), 44 % under the porch's 3,084; 30 fps needs 1,081 or fewer (1,051–1,117). The GPU "
    "alone would allow 2,934 and 1,658 [inferred]"),
    KCHK + "; frame-model.json derived (draws_for_20fps_cpu_chain 1740, 1718-1773; relative_error_new_view 0.1705) and the end-to-end validation rows read. Forecast grid: frame-forecast.tsv")
fold("KL5", 20, "L", L("KL3, KD11",
    "Cost a draw at the cooled porch's speed (run E, 4 Dec): encoder 21.5 µs (20.8–21.8), replay thread 9.2 µs "
    "(8.7–9.6), of which at least 5.4 µs overlap; GPU 13.1 µs at 1,200 MHz. The encoder's time is render passes first "
    "(33 of 61 ms for 1,822 pass calls), so passes a frame, not draws alone, may be the better count: the two fitted "
    "views cannot tell them apart [inferred]"), KCHK)
fold("KL6", 20, "L", L("KD7, KD8, KD9, KD10",
    "Why more CPU clock seemed not to help. Compared across runs A and E, the encoder took 58 ms bare and 61 ms cooled "
    "a frame at the porch. Inside each run it does follow its cluster's clock, with an exponent of 0.5–0.7 (KD7, KD8; "
    "time confounds it: in KD7's windows the cap and time correlate at 0.75). The runs differ in where the threads "
    "ran: bare and hot, on cpu6–7 at their cap near 1,958 MHz; cooled, on cpu0–5 at about 2,745 MHz, a step the "
    "governor chose under a 3,532 cap, with cpu6–7 mostly idle. A cpu0–5 core at 2,745 MHz did this work about as "
    "fast as a cpu6–7 core at 1,958, so the cooled run used neither the prime cores nor the top step of the cores it "
    "was on [inferred: one clock sample a window, no scheduler trace]"),
    KCHK + "; exponents recomputed from KD7 (ln(20.2/16.5)/ln(2745/1996) = 0.63) and KD8 (0.61)")
fold("KL7", 20, "L", L("KL3, KL6",
    "What a faster CPU chain would give, extrapolated: at the cooled porch with cpu0–5 at their 3,532 MHz cap the cool "
    "fit gives a chain of 70.9 ms (14.1 fps), a step of 1.29 beyond the fitted clocks; with the threads on cpu6–7 at "
    "4,473 MHz the throttled fit gives 43.8 ms (bootstrap 38.8–61.9; 20 fps not assured), 1.7 times beyond its "
    "fitted clocks (1,401–2,649 MHz, where it gives 62.3 ms against 69.7 measured in two windows). Leads to test, "
    "not forecasts [inferred]"), KCHK)
fold("KL8", 20, "L", L("KD1, KD12",
    "Ocarina's frame rates on this phone are not shown to sit on whole refreshes: windows hold 57–72 frames, the period "
    "follows the recording time to 0.35 ms, and the singly timed long frames lie no nearer to refresh multiples than "
    "chance. \"12 fps = 5 refreshes at 60 Hz\" fits the median of one view; it is not a rule. The long-frame lines are a "
    "chosen subset, so settling it needs each frame's present time [inferred]"),
    KCHK + ". It overrules the staged XL4 (held back), from the same logs")
fold("SL3", 20, "L", L("KD3, KD11, D6.33",
    "A forecast for the flicker A/B (O9.3) at the village spot: if Keep cave walls off cuts the encoder's pass calls "
    "75–90 % (D6.33's estimate), about 25–30 ms of run E's 61 ms of encoder time goes, the replay thread's wait for "
    "the drain shrinks by the same, and the recording falls from 83.7 to 58.8–53.8 ms: 17.0–18.6 fps, not 20. The GPU "
    "(48.6 ms) and the replay thread's own 43 ms stay below that, so they would be the next limits [inferred: "
    "arithmetic, assuming nothing else changes]"),
    SCHK + " ('PREDICTION' block: 58.8 and 53.8 ms, 17.0 and 18.6 fps). Under KL1's form (R + E − V) the same cut gives the same period; From re-grounded on KD3 and KD11, which hold SD4's figures")

# ---------------------------------------------------------------- logic: error bars and design (X), link 20
fold("XL10", 20, "L", L("XD12",
    "The lag-1 autocorrelation of GPU time in the five-second windows, 0.82–0.95, means 107–191 windows carry the "
    "information of about 4–17 independent ones (n(1−ρ)/(1+ρ)). Any interval that treats the windows as independent "
    "is about three to six times too narrow: use a block bootstrap, as derive.py does [inferred]"),
    XCHK + ". Recomputed with the corrected XD12: 127 x 0.07/1.93 = 4.6 to 191 x 0.16/1.84 = 16.6 effective windows; widening sqrt(n/n_eff) 3.2-6.2. Corrected from the staged '0.84-0.95', '127-191' and 'three to five times'")
fold("XL11", 20, "L", L("D7.14, D7.15",
    "Late frames come in runs, so the minute, not the frame, is the unit: at 0.5 % late over 21 minutes at 30 fps "
    "(37,800 frames) the 95 % interval is about 0.43–0.57 % if frames are independent and 0.34–0.66 % if late frames "
    "come 5 at a time. One run cannot place a result on either side of a 0.5 % threshold [inferred]"),
    "arithmetic checked: binomial 95 % half-width 1.96 x sqrt(0.005 x 0.995 / 37,800) = 0.071 points; with clusters of 5, n = 7,560 and 0.159 points. From named as the floor test's lines it applies to (staged: 'arithmetic')")
fold("XL12", 20, "L", L("XD29",
    "At an assumed session-to-session spread of 1.5 fps (unmeasured here; a paired difference's spread 2.12), the "
    "normal approximation (80 % power, two-sided 0.05) needs about 9 pairs to find a 2 fps change and about 4 for a "
    "3 fps change; but an exact paired sign-flip test cannot go below p = 2/2ⁿ (0.125 at 4 pairs, 0.031 at 6), and 4 "
    "against 4 unpaired not below 0.029. So Report 13's \"four per arm or six pairs\" is a minimum, not a sufficient "
    "size [inferred: arithmetic]"),
    "arithmetic checked: ((1.96 + 0.84) x 2.12 / 2)^2 = 8.8, / 3: 3.9; 2/2^4, 2/2^6, 2/C(8,4) = 0.029; report 14 (expert), A5 gives the same. From names XD29 (units differ) as the one measured spread source; the staged From was 'arithmetic'")
fold("XL13", 20, "L", L("XL12",
    "An A/B meant to show no difference (such as the GPU clock floor's, run B) needs an equivalence test with its "
    "margin set first; at ±1.5 fps and the spread of XL12, about 17 pairs. With fewer, report \"inconclusive\", not "
    "\"no effect\" [inferred]"),
    "report 14 (expert), A5 ('TOST with a margin set first; ±1.5 fps needs about 17 pairs'); the staged text named RO4, written here as run B so the line does not wait on that staged item")
fold("XL14", 20, "L", L("XD5, KD15",
    "The cooler's house gain between runs A and E is 7.0 fps (95 % 5.3–8.1, stationary bootstrap of both runs). It is a "
    "difference between two sessions, not yet the cooler's effect: one session each, a cooler start (headroom 0.60 "
    "against 0.70), the air conditioning and the slipping cooler [inferred]"),
    XCHK + " (house_E_minus_A fps_gain 7.00, 5.30-8.10). The staged From named RD30 for the confounds; KD15 holds them here")
fold("XL15", 20, "L", L("XD27, XD29, D5.8",
    "One Fold 7 review unit's stress result moved from 52 % to 22 % in warmer air, and units of one model differ by up "
    "to 10 % in performance: a comparison without logged room temperature, or across phones, cannot be read [inferred]"),
    "follows from XD27 and XD29 as folded; D5.8 holds the other review runs")
fold("XL18", 20, "L", L("D5.53, D7.14",
    "Bypass charging (Pause USB PD charging when gaming) removes the battery's charge heat but keeps the conversion "
    "losses, and the floor test voids a sample whose battery reads \"charging\", which the paused phone keeps saying: "
    "a bypass run is a separate arm, never pooled with unplugged runs [inferred]"),
    "follows from D5.53 (the conditions, and the phone keeps saying 'charging') and D7.14 (a charging sample voids); report 14 (expert), C2 says the same. The staged From was XD25, held as D5.53")

# ---------------------------------------------------------------- logic: the GPU against the clock, link 11
fold("XL3", 11, "L", L("XD1, XD2, XD3, D11.6",
    "At α = 1, run A's porch GPU time scaled to 1,200 MHz from its windows' clock (the harmonic mean of the window "
    "clocks) predicts 45.1 ms (95 % 44.3–48.0); run E measured 48.6, just outside. So GPU time follows the clock, but "
    "more slowly than 1/f. The GPU step also moves the memory (DDR) vote, so the exponent mixes core and memory "
    "clock [inferred]"),
    XCHK + " (porch_E_pred_1_over_f 45.07, 44.32-48.00). The staged clause on RL5's wording is left out: RL5 was already reworded on 5 Dec")
fold("SL2", 11, "L", L("HD47, SD3, KL1",
    "Since GPU cycles a frame change only 4–8 % across the steps, the fps the GPU alone allows at a step is the step "
    "over the cycles measured at it: Link's house 28 / 37 / 47 fps at 660 / 900 / 1,200 MHz (23.7, 24.3, 25.3 M "
    "cycles); the porch 12 at 660 MHz (run A, 3,238 draws), 19.1 at 1,100 and 20.6 at 1,200 (run E, 3,083 draws). 30 "
    "in the house needs about 720 MHz; 20 at the porch the top step; 30 at the porch about 1,750 MHz, beyond the top. "
    "Against L11.3: its scaled dense figure (38–45 ms) falls 3.6 ms (8 %) short of the 48.6 ms measured at 1,200 MHz, "
    "as clock-only scaling leaves out the rise in cycles; its \"only 20 in dense ones\" holds as the GPU's own limit, "
    "but the frame ran 12 fps, set by the CPU side [inferred]"),
    SCHK + " (table 2's GPU-only ceilings; table 7's cycles at each step); 1200/58.3 = 20.6, 1100/57.5 = 19.1, 24.0 x 30 = 720, 58.3 x 30 = 1,749. From re-grounded: SD2 is held as HD47 (p1-gemini2), SL1 as KL3; KL1 sets the frame")

# ---------------------------------------------------------------- logic: platform, link 10
fold("XL16", 10, "L", L("SD10, XD16",
    "The Fold 7's prime-cluster caps 3,840, 4,281 and 4,473 MHz are not in the CQ8725S table, which stops at 4,089.6: "
    "the Galaxy part has top steps of its own, and a table from another SM8750 device cannot list this phone's top "
    "rows [inferred]"), "follows from SD10 (the logged pairs) and XD16 (the other device's table). The staged From named XD15, held as SD10")
fold("SL6", 10, "L", L("SD9",
    "Memory in swap is not what makes the porch wait for the encoder: the house waited a fifth as long with about as "
    "much swap, and within a scene the wait does not follow it. Swap stays a possible extra cost (CPU time for "
    "compression), not the cause here [inferred]"), "follows from SD9 as corrected")

# ---------------------------------------------------------------- logic: heat, link 5
fold("SL5", 5, "L", L("SD8, SD10, KD14",
    "A heat step keyed on skin headroom (GameNative patch 0001 at 0.80, Banana Native F7's Automatic settings at 0.85) "
    "steers by a number that does not fix the clocks: at the same headroom the house and the porch got different caps "
    "(run E at 0.85–0.95, the porch: GPU 1,200 MHz in 66 of 85 windows; at 0.75–0.80, mostly the house: 900), and "
    "within each large bin the CPU pair spans 11–14 table rows. Run E's cooler sat over the chip, so chip "
    "temperature, the scene's load or the time since the start could each explain it; the logs cannot tell them "
    "apart [inferred]"),
    SCHK + "; the two thresholds are STATE.md's open item 1. Rewritten without the staged RL1 quotation, which RL1's own 5 Dec correction changed")
fold("KL12", 5, "L", L("KD13, KD16, KD17, L5.22",
    "The first 15 seconds of play add 0.13 of headroom (about 4 °C) on the bare phone and 0.13–0.16 with the cooler "
    "on, and a pause gives back 0.06 in 15 s. A part this fast is the sensor near the chip, not the body. A start at "
    "0.70 is therefore at status 1 (0.83) within 15 s: the 0.70 start mark is the line, not a margin under it "
    "[inferred]"),
    "follows from KD13, KD16, KD17; L5.22 gives 0.70 as about 36 °C",
    marks=[{"id": "L5.9", "how": "refined", "note": "on this phone play adds 0.13 of headroom within 15 s, so a 0.70 start is at status 1 within 15 s"}])
fold("KL13", 5, "L", L("KD18",
    "The title screen warms a rested phone: bare, with Ocarina at its title screen, headroom fell to 0.69–0.71 in a "
    "20.6 °C room and was still falling (run E's, started from rest, read 0.61–0.65), while screen off the phone rests "
    "near 0.47. So waiting at the title screen cannot give RO2's \"title-screen headroom about 0.50 after it settles\": "
    "a start below about 0.69 means loading the save soon after the launch [inferred]"),
    "follows from KD18; the rested 0.47 is run E's 03:01 reading (run E notes). The staged text cited RD15 for it; the figure is kept without the ID")
fold("KL14", 5, "L", L("KD14, KD15",
    "Under the cooler, headroom is not the phone's heat: in run E it stepped by 0.11–0.14 within 5–15 s, once at a "
    "change of view and a re-seating, once as the air conditioning went off; and at 0.85–0.94 (status 1–2) the clocks "
    "stood at their top, in a view the bare phone reached only at 0.97–1.00, while the cooled house had them cut at "
    "0.75–0.80. The clock cuts do not follow skin headroom alone. With the cooler on, read the clocks and the battery "
    "temperature; status and headroom mislead [inferred]"), "follows from KD14, KD15")

# ---------------------------------------------------------------- logic: the thermal model and the record, link 20
fold("KL9", 20, "L", L("KD13, KD16, KD18",
    "The thermal model: headroom = b + a fast part + a slow part, each following a power proxy u (GPU busy share and "
    "thread time, scaled by clock^γ), not watts. Fitted on the bare, open phone (the 3 Dec title warm-up, run A and "
    "the cool-down after it) for γ = 1, 2 and 3: base b 0.69–0.71 with the game in front, fast part 10–15 s, slow part "
    "190–265 s (γ 2 and 3; γ 1 ends on its bounds), error 0.023–0.027 of headroom (0.7–0.8 °C, root mean square). It "
    "reproduces the held level at run A's throttled load (0.96–0.99 against 0.98) and the cool-down (0.66–0.72 "
    "against 0.70 after 180 s) [inferred]"),
    KCHK + "; thermal-model.json ensemble (b 0.689/0.692/0.710, tf 60 (bound)/15.2/10.4 s, ts 2,435 (bound)/193/265 s, rmse 0.0231/0.0248/0.0269) and thermal-validation.tsv's in-sample rows read",
    marks=[{"id": "D5.34", "how": "refined", "note": "for the open, bare phone a fit to run A's heating and cool-down gives a slow part of 190–265 s, of skin headroom, not the whole body"}])
fold("KL10", 20, "L", L("KL9",
    "The thermal model's skill: as a forecast of when status 2 arrives it is late even in sample, 50–56 s where run A "
    "measured 40 s, and 29–33 s for status 1 against 15. With run A's first 190 s of play left out of the fit it is 15 "
    "to 41 times late. It under-reads the cooled run's first 15 s (0.05–0.11 against 0.13) and fails on the 2 Dec hot "
    "start (−0.04 to +0.06 against +0.08 in 67 s). So it describes, and it forecasts only when tied to the one "
    "measured heating: time-to-status.tsv multiplies each member's time by run A's measured time over that member's "
    "time for run A's start [inferred]"),
    KCHK + "; thermal-validation.tsv rows read (closed loop 56/50/51 s to status 2, 33/29/31 to status 1; out of sample 590/620/1,637 s; run E rise 0.054/0.092/0.105; 2 Dec +0.063/-0.036/-0.036)")
fold("KL11", 20, "L", L("KL10, KD13",
    "The thermal model's forecast, tied to run A, of when status 2 arrives: bare phone, Ocarina at Draw distance Auto, "
    "room 20–21 °C, open on a stand; Link's house at a 30 cap, by headroom at the last quiet window before the save "
    "loads: from 0.70 about 46 s (29–76); 0.65 about 74 s (55–121); 0.60 about 116 s (86–157); 0.55 about 155 s "
    "(114–412); 0.50 about 202 s (137–825). The porch at a 20 cap is about 20 % sooner. Ranges are the least and most "
    "of three members over three start shifts, with no stated coverage, behind one measured case. Status 3 is not "
    "forecast: the phone holds headroom at 0.98–1.00 there, inside the fit's error. It sizes RO2's and O9.2's runs "
    "[inferred]"),
    KCHK + "; time-to-status.tsv rows 0.50-0.70 'house' read (s_to_status2, s2_lo, s2_hi)")
fold("KL15", 20, "L", L("KL1, KL9",
    "The record of predictions, scored (predictions.tsv, scored by score.py into scores.tsv, 5 Dec): 52 predictions. "
    "Link 9's 12 desk reads: 4 held, 2 partly, 3 failed, 3 undecided. 14 chain predictions that met the phone on 3–4 "
    "Dec: 7 held, 2 partly, 5 failed; 4 of 7 numeric ranges held the measurement. 11 checks of the frame and thermal "
    "models against data they were not fitted on, two of them on the very windows they are judged on: 1 held, 4 "
    "partly, 6 failed. 15 forecasts registered on 5 Dec, open. Corrected by the 5 Dec audit before scoring: one "
    "hindcast written with its outcome, one condition that never occurred (open), one desk read held, three rescored "
    "inside their conditions [inferred]"),
    KCHK + "; scores.tsv read: desk 12 (4/2/3/3), phone 14 (7/2/5, numeric 4 of 7), hindcast 11 (1/4/6), forecast 15 open. From names the two models whose checks it scores; the staged From was the two files")
fold("KL16", 20, "L", L("KL15, KL1, KL3",
    "The misses lean one way: the phone's facts were predicted well (heat table, kernel, zram, the GPU clock floor, "
    "GameNative as a game: 8 of 8 held or partly), but every miss on frame time was optimistic (the CPU caps at a cool "
    "start missed the other way): the dense view's GPU time (48.6 ms against 38–45), outdoor fps at a 20 cap (17.8 in "
    "run E's first porch minute against 19.5) and the cooler holding 20 outdoors. All rested on one belief, that the "
    "dense view is bound by the GPU and by heat; the CPU chain was not in the model [inferred]"),
    KCHK + "; predictions.tsv rows KP13-KP26 read (statuses and observed values)")

# ---------------------------------------------------------------- conclusions
fold("KC1", 20, "C", C("KL1, KL2, KL3, KL4",
    "Ocarina's frame period on this phone (Banana Native F7 build 4) = max(1000 / cap, R + E − V, G + 3.7 ms), with "
    "G = (7.96 + 0.01306 D)(1200 / f)^0.83 and, cool and at full clocks, R + E − V = 6.0 + 0.0253 D. It gives a new "
    "view's period to about 17 % (23 transition windows)",
    "Holds for one game, two views and their walks, 950–3,400 draws, 525–1,200 MHz, the threads where Android put "
    "them; run C tests it (KO3)"), KCHK)
fold("KC2", 20, "C", C("KL4, KL5",
    "20 fps outdoors needs about 1,740 draws a frame or fewer (about 1,450–2,050), or a faster CPU chain: with cpu6–7 "
    "at their cap, run E's first porch minute ran 55–67 ms a frame at 3,080 draws. Above about 650 MHz the GPU is not "
    "what holds the porch",
    "Open: run C (KO3) tests it"), KCHK,
    marks=[{"id": "C7.1", "how": "refined", "note": "outdoors at Draw distance Auto the CPU chain, not heat, holds the porch near 12 fps; 20 needs about 1,740 draws or fewer"}])
fold("KC3", 20, "C", C("KL6, KL7",
    "The CPU chain does speed up with its cluster's clock (exponents 0.6–0.95). The cooled run left clock unused: the "
    "governor ran cpu0–5 at 2,745 of 3,532 MHz and the prime cores were mostly idle. Where the threads run is a second "
    "lever beside less work, and Banana Native's Use fast cores and live `DM_VK_AFF_*` switches move them without a "
    "build",
    "Open: KO1 and KO2 test it (one clock sample a window, no scheduler trace)"),
    KCHK + "; Use fast cores (GameSettings.java, MainActivity.java) and DM_VK_AFF_REPLAY / DM_VK_AFF_ALL (vka_worker.c) read in the banana clone at tag v0.3.54")
fold("KC4", 20, "C", C("KL9, KL10, KL11",
    "The thermal model describes the bare phone to 0.7–0.8 °C and forecasts the time to status 2 only when tied to run "
    "A. From any start of 0.50 or more at Draw distance Auto, the bare phone is at status 2 within about 1 to 3.5 "
    "minutes of play (ranges up to 14 minutes from 0.50)",
    "Open: one heating run; KO5 gives the second and third"), KCHK)
fold("KC7", 20, "C", C("KL15, KL16",
    "Keep the record of predictions as a table with a range and a level, or a probability, on every forecast, written "
    "before the run and never edited after; score it with score.py. Give every speed forecast its CPU-chain term",
    "Holds"), KCHK)
fold("KC8", 20, "C", C("KL8",
    "Report a frame's period and its parts (recording, encoder, GPU); do not read a frame rate as a count of refreshes "
    "without each frame's present time",
    "Open: KO8"), "follows from KL8; the staged 'Narrows XC3' is left out, as XC3 is held as this line")
fold("XC1", 11, "C", C("XL3, KL2",
    "GPU time on this phone's Adreno 830 follows the GPU clock with an exponent of about 0.83–0.86, not exactly 1/f "
    "(Ocarina's porch and house, 525–1,200 MHz)",
    "Holds for runs A and E; XO8 separates the core clock from the memory vote"),
    "follows from XL3 and KL2; the staged From was XL1, XL2, XL3 (XL1 and XL2 are held as KL2)",
    marks=[{"id": "L11.3", "how": "refined", "note": "checked on 4 Dec: the dense view took 48.6 ms at 1,200 MHz, 8 % over 38–45; GPU time follows the clock as about its 0.83 power"}])
fold("XC4", 20, "C", C("HD48",
    "Battery percent gives a whole-run figure only (about 8 W for run E); a watt figure for a scene needs the charge "
    "counter, or current × voltage, at 1 s",
    "Holds"),
    "re-grounded on HD48 (p1-gemini2: run E about 8 W from its percent); the staged interval 6.8-9.5 W rested on XL9's 4 % steps, which are gaps between sparse overlay readings (see XD13's hold), so it is left out")
fold("XC5", 20, "C", C("XL10, XL11, XL12, XL13",
    "Every interval on the phone's five-second windows uses a block bootstrap, and a late-frame share minute clusters; "
    "sample sizes come from a measured spread, with 6 pairs the least that can show anything",
    "Holds"), "follows from XL10-XL13")
fold("XC6", 20, "C", C("XL14, XL15",
    "The cooler's 7 fps house gain is real between runs A and E, but not yet the cooler's effect",
    "Open: HO5 measures it run to run with a known spread"),
    "follows from XL14, XL15; the staged status named XO7, held as HO5 (p1-gemini2)")
fold("SC3", 5, "C", C("SL5",
    "Do not read the clock caps at a given headroom as one rule for the whole game: they differ by scene, so gating a "
    "heat step on headroom alone is a guess until what moves the caps is read",
    "Holds for runs A and E; KO7 reads what moves the caps"),
    "follows from SL5; rewritten without the staged RL1 and SO3 (SO3 is held as KO7)")
fold("KC5", 5, "C", C("KL12, KL13",
    "The first 15 s of play cost about 0.13 of headroom whatever the cooling, and the bare title screen fell to "
    "0.69–0.71 (0.61–0.65 from rest). On the bare phone a start under 0.70 comes from loading the save soon after the "
    "launch, not from waiting at the title screen",
    "Open: the title level is not settled (KO6)"), "follows from KL12, KL13")
fold("KC6", 5, "C", C("KL14",
    "With the cooler on, judge a run by its clocks and the battery temperature, not by headroom or thermal status",
    "Open: one cooled run, confounded by view, air conditioning and re-seating; KO7"), "follows from KL14")

# ---------------------------------------------------------------- open items
fold("KO1", 20, "O", O(
    "Which cores Ocarina's replay and encoder threads run on at the cooled porch, at what clock, and whether running, "
    "runnable or blocked (on I/O or page faults)",
    "A Perfetto trace in a run-E repeat at the porch: sched_switch, sched_waking, power/cpu_frequency, cpu_idle, "
    "linux.sys_stats vmstat at 1 s (the config in report 14 (expert), C1), read by thread name (`vk-enc`, "
    "`vk-replay`); also read the arrival at the porch (t 1,053–1,114 s in run E), when cpu6–7 ran at their cap. "
    "Without Perfetto: each thread's `/proc/<pid>/task/<tid>/stat` (field 39, the last CPU) and both clusters' "
    "`time_in_state` every 5 s over wireless adb (a desk reading; untested on the Fold 7)",
    "adb, the on-phone `perfetto` command, the cooler, 30 min",
    "Both threads mostly on cpu0–5 at 2.4–2.8 GHz with cpu6–7 idle in over half the samples (probability 0.70, KP50), "
    "because the one clock sample a window already reads so (KD9, KD10) [inferred]",
    "KC3, KL6: whether the cooled run left clock unused"),
    "repo: report 14 (expert), C1 (the trace config) read; the /proc route is the sonnet pass's SO2 (held as this line); predictions.tsv KP50 read")
fold("KO2", 20, "O", O(
    "Ocarina's CPU chain at the porch at a higher clock",
    "`DM_VK_AFF_REPLAY=192` or `DM_VK_AFF_ALL=192` set live, or the game's Use fast cores (Banana Native v0.3.54 has "
    "both, so no build); or the app's hint session with the threads' real work time (XO3, a build); then the cooled "
    "porch again",
    "adb, the cooler",
    "On cpu0–5 at 3,532 MHz a chain of about 71 ms (14 fps); on cpu6–7 at 4,473 MHz about 39–62 ms (16–20 fps at a "
    "20 cap), both extrapolated beyond the fitted clocks (KL7) [inferred]; and more heat, unmeasured",
    "KC3: whether clock or placement can reach 20 fps without cutting draws"),
    "repo: banana clone at tag v0.3.54: vka_worker.c lines 58-68 (DM_VK_AFF_REPLAY, DM_VK_AFF_ALL, 192 = cpus 6-7) and the Use fast cores toggles")
fold("KO3", 20, "O", O(
    "Run C (RO1) read against the frame model: draws, period, GPU, encoder and replay times at one or two shorter "
    "draw distances",
    "RO1's run; then `python3 chain-inbox/2026-12-05-predictive-models/extract.py` with the new log added to its list, "
    "and the model's row for the measured draws in frame-forecast.tsv",
    "phone, cooler, cool start",
    "Period 6.0 + 0.0253 D ms within ±28 % (KP39); 20 fps holds at 1,500 draws or fewer (probability 0.83, KP40) and "
    "fails at 2,000 or more (0.72, KP41); GPU 7.96 + 0.01306 D ms within ±12 % (KP42); the encoder falls 21.5 µs for "
    "each draw removed (17–26, KP43) [inferred: KL2–KL5]",
    "KC1, KC2, and whether draws or render passes drive the encoder (KL5)"),
    "repo: predictions.tsv KP39-KP43 read")
fold("KO4", 20, "O", O(
    "Watts in play, measured, with their sign",
    "Android's battery counters (charge, current, voltage) at 1 s in KO1's Perfetto trace, beside the pace lines",
    "adb",
    "About 7–9.5 W over all of a run like run E [inferred: run E's battery percent]",
    "Turns the thermal model's power proxy (KL9) into watts, so it can carry over to GTA V and Dolphin, and replaces "
    "run E's figure from battery percent"),
    "the staged KO4 and XO5 (held as this line) asked the same; We expect re-worded without XL9, which is held")
fold("KO5", 20, "O", O(
    "Two more heating runs of Ocarina on the bare phone, from other starts",
    "RO2's bare arm twice: load the save within a minute of the launch from a rested phone (headroom about 0.50–0.60 "
    "at the last quiet window), and once from about 0.60–0.65",
    "phone, two cool starts",
    "Status 2 after about 116 s from 0.60 (86–157, KP46) and about 202 s from 0.50 (137–825, KP47); from 0.70, 46 s "
    "(29–76, KP45); the first 15 s add 0.10–0.18 (KP49) [inferred: KL11, KL12]",
    "KC4: whether the thermal model forecasts at all without run A's anchor"), "repo: predictions.tsv KP45-KP49 read")
fold("KO8", 20, "O", O(
    "Each Ocarina frame's present time on the phone",
    "`adb shell dumpsys SurfaceFlinger --latency` on the game's layer for a minute at the porch, or per-frame present "
    "times logged by the F7 build",
    "adb or a build change",
    "Periods spread between 4 and 6 refreshes, not all at 5 (KD12) [inferred]",
    "KC8: whether frame rates sit on whole refreshes"),
    "the staged It decides named XL4, which is held; KL8 carries the question")
fold("KO9", 20, "O", O(
    "The frame and thermal models in the kit",
    "`f7 heat log`: print the frame model's period for each window's draws and clocks beside the measured one, and "
    "flag a view more than 28 % off; a `--forecast DRAWS` line",
    "a session with the repository",
    "—: a change to the kit, not a measurement",
    "Whether a run's verdict can say \"as the model expects\" (KC1)"), "kit work; nothing to check at a source")
fold("KO6", 9, "O", O(
    "The bare Fold 7's settled headroom at Ocarina's title screen",
    "Ten minutes at the title screen from a rested phone, unplugged, open, the room's temperature noted; `f7 heat log` "
    "of the session",
    "phone",
    "0.66–0.73 (forecast KP48 in the models' predictions.tsv), because two title screens read 0.69–0.71 (KD18); run E's bare title screen read 0.61–0.65 from "
    "rest, so it may settle high [inferred]",
    "KC5, RO2's start state, the start check's 0.70 (C5.7)"), "repo: predictions.tsv KP48 read. Placed in link 9, as link 5 keeps its open items there")
fold("KO7", 9, "O", O(
    "What Samsung's clock cuts follow when the cooler is on",
    "`adb shell dumpsys thermalservice` every 30 s through a cooled run, every sensor kept (or once a second beside the "
    "pace lines, a house stand then a porch stand at the same skin headroom); set the caps of the pace lines beside "
    "each sensor",
    "adb, cooler",
    "The caps step with a sensor other than the skin value, one the cooler chills, or with the scene's load; no basis "
    "for which [inferred]",
    "KC6, SC3, and the start check under a cooler"),
    "merges the sonnet pass's SO3 (held as this line), whose expectation (chip temperature or the scene's load) is folded into We expect. Placed in link 9, as link 5 keeps its open items there")
fold("SO1", 20, "O", O(
    "Ocarina's village frame rate, and the `pace cost` line's `passes` item, with Keep cave walls off",
    "The flicker A/B (O9.3) at the village spot from a cool start; read `f7 heat log` and the `pace cost` lines, not "
    "the overlay alone",
    "phone, a cool start",
    "17.0–18.6 fps, `passes` falling 75–90 % from about 33 ms, the GPU still about 48 ms (SL3). At 15 fps or less the "
    "pass calls are not the encoder's real limit; at 20 fps or more the change also cut GPU or other host work "
    "[inferred]",
    "SL3, KL5: whether pass calls drive the encoder"), "follows from SL3; It decides re-grounded (SC1 is held as GRL4)")
fold("XO3", 18, "O", O(
    "Which threads Banana Native puts in its ADPF hint session (its pace lines print \"ADPF present period against "
    "50.0 ms\")",
    "Log the thread IDs at the session's creation in the F7 build",
    "an F7 build change",
    "The encoder thread is not in it [inferred: no basis given beyond the encoder's clock, KD10]",
    "Whether Android's power HAL can raise the encoder's cluster at all (KO2)"),
    "repo: run E log line 13759 reads 'ADPF present period against 50.0 ms'; report 14 (expert), B2: which threads the hint session holds is unknown")
fold("XO4", 20, "O", O(
    "Whether Wattson gives CPU watts per thread on this phone",
    "Record KO1's trace with Wattson's minimum events (power/cpu_frequency, power/cpu_idle, power/suspend_resume, "
    "sched), open it in Perfetto UI v59 and look for Wattson's estimate tracks; how Perfetto picks the SoC is not "
    "documented",
    "adb",
    "Estimates appear, as SM8750 is listed with the Samsung S25 (XD23), but the Galaxy part's steps above 4,089.6 MHz "
    "(XL16) may be outside its model [inferred]",
    "A CPU line in the heat budget (link 5)"), "report 14 (expert), C1 read")
fold("XO6", 20, "O", O(
    "The whole phone's input power, and the sign of Samsung's `current_now`",
    "Pause USB PD charging when gaming on, a PD/PPS charger of 25 W or more, a logging USB-C meter; a separate arm "
    "(XL18); plug and unplug inside a trace to read the sign",
    "charger, meter",
    "Within 20 % of KO4's battery figure, plus the conversion loss [inferred]",
    "Calibrates KO4 and D7.37"), "report 14 (expert), C1 and C2 read; the staged We expect named XO5, held as KO4")
fold("XO8", 11, "O", O(
    "GPU time at two GPU clocks with the same memory (DDR) vote",
    "Two GPU steps from 1,050 MHz up (1,050 and 1,200 MHz, both 4,761 MHz DDR: D11.6), same spot",
    "a way to hold the GPU step (the app's clock floor)",
    "An exponent nearer 1 than the 0.83–0.86 of XC1, because the memory clock no longer moves with it [inferred]",
    "How much of the exponent is memory-bound (XC1)"), "D11.6 read (1,050-1,200 MHz: 4,761 MHz fixed); report 14 (expert), A4")
fold("XO9", 20, "O", O(
    "The skin sensor checked from outside",
    "Thermocouple tape on the back glass and on the hinge beside the headroom readings",
    "thermocouples, a logger",
    "Within ±2 °C of the skin from headroom (skin = 15 + 30 × headroom, L5.22) [inferred]",
    "How far headroom can stand in for a temperature"),
    "report 14 (expert), C3 read; the staged cell cited RD1 for the scale, L5.22 holds it in the chain")
fold("XO10", 20, "O", O(
    "Dolphin's and FEX's main thread on this phone: clock and time on a core at Samsung's steps",
    "KO1's trace in Dolphin and in GameNative",
    "adb, a running game",
    "One thread near 100 % busy on a performance core, so its clock follows the cap [inferred]",
    "The CPU budget of link 19 (L19.9, C19.6)"), "report 14 (expert), B5 read")

# ---------------------------------------------------------------- held: the same fact
held("SD1", "KD1", "the same identity: period = the replay thread's recording; KD1 over 716 windows, SD1 in seven groups (village_analysis.py table 1, re-run)")
held("SD2", "HD47", "the same fact as p1-gemini2's HD47 (GPU cycles a frame change 4-8 % across the steps, runs A and E); village_analysis.py tables 2 and 7 re-run and agree")
held("SD4", "KD3", "run E's porch stage times (recording 83.7, replay 43.0, encoder 61.0, passes 33.2 ms) are KD3's and KD11's, over status 0-2 instead of the seated stretch; table 3 re-run")
held("SD5", "KD4", "run A's porch stage times (recording 82.0, replay 40.9, encoder 58.1, GPU 76.0) are KD4's; table 3 re-run")
held("SD6", "KD4", "the run A against run E comparison of KD3, KD4 and KD5's figures; tables 1 and 3 re-run")
held("SD7", "KD9", "the CPU clocks sampled at each window's end, as medians; KD9 gives the same as shares; table 4 re-run")
held("SL1", "KL3", "KL3 holds it: the cool chain sets run E's porch, and run A's chain meets G + c_g near 740 MHz, the two limits meeting")
held("SC1", "GRL4", "the same conclusion as GRL4 (p1-phone): the porch's lever is the pass work Keep cave walls' split makes, then draws, not cooling")
held("SC2", "HL6", "the same recommendation as p1-gemini2's HL6: quote GPU cycles a frame beside fps, as they move least with the clock")
held("SO2", "KO1", "the same missing data (which core and clock the encoder runs on); its /proc and time_in_state route is written into KO1's How")
held("SO3", "KO7", "the same missing data (what moves the caps at a given headroom); merged into KO7")
held("SO4", "KL15", "the scorecard it asks for is KL15's record of predictions")
held("XD8", "KD3", "run E log line 14550 (read again: encoder 58.9, replay 43.8, recording 82.4, commit 40.8, drain 39.0 ms) is one window of KD3's medians")
held("XD9", "KD4", "the porch encoder medians 61.0 (run E) and 58.1 ms (run A) are KD3's and KD4's")
held("XD10", "KD10", "cpu0-5 at 2,745 of 3,532 MHz with cpu6-7 at 1,017 at run E's porch is KD10's fact")
held("XD11", "KD4", "the replay thread's CPU time at the porch, 40.8 (run A) and 42.9 ms (run E), is KD4's and KD3's replay time")
held("XD14", "GRD6", "the same fact as GRD6 (p1-phone): run A's last overlay battery reading is 45 % in play, none later; the staged consequence 'no watts' is contested by GRL2 with the owner's 28 % note")
held("XD15", "SD10", "the prime caps 3,840, 4,281 and 4,473 MHz are pairs of SD10's 17 (3,072 / 3,840, 3,532 / 4,281, 3,532 / 4,473)")
held("XD25", "D5.53", "D5.53 holds the same conditions (PPS charger of 25 W or more, battery at 20 % or more, a game)")
held("XD26", "D5.8", "D5.8's lowest loop, 45.4 %, is HotHardware's review unit")
held("XD28", "D10.56", "D10.56 holds the Pixel 7 zram energy cost (12-20 %), from the same study (W11-6)")
held("XL1", "KL2", "the same exponent from the same runs; KL2's fit over 716 windows (0.83, 0.79-0.87) lies inside XL1's 0.83-0.98 and refines it")
held("XL2", "KL2", "the house's exponent (0.81, 0.72-1.06) from the same runs; KL2 fits both views at once")
held("XL9", "HD48", "the same estimate as p1-gemini2's HD48 (run E about 8 W from 27 % in 34 min on 17.1 Wh)")
held("XC3", "KC8", "KC8 keeps 'report the frame-time parts' and drops the refresh-count rule KL8 contradicts")
held("XO1", "KO1", "the same trace and missing data; KO1's How carries XO1's config and run states")
held("XO2", "KO3", "encoder time against draws at a fixed clock is KO3's reading of run C")
held("XO5", "KO4", "battery energy from the charge counter at 1 s is KO4")
held("XO7", "HO5", "the same missing data as p1-gemini2's HO5: the cooler A/B run to run with a measured session spread, in ABBA order")

# ---------------------------------------------------------------- hold
hold("XD13", "Misread at its source: the '4 % steps' (50 to 46, 43 to 39) are gaps between sparse overlay readings, not the gauge's resolution. In the run E log the 50 % reading at line 1602 is followed by 46 % at line 5322 and 43 % at 8167 by 39 % at 9891, minutes apart with no reading between (timed by the pace lines: 50 % last near minute 4, 46 % at 7.5; 43 % at 12.0, 39 % at 15.8); GRD6 times the 30 readings at 0.83 points a minute")
hold("XD6x", "placeholder")
hold("XD30", "Out of scope as a chain fact: a list of BIPM/JCGM publications; no staged or chain line reasons from it, and the method it bears on (bootstrap intervals for non-linear derived numbers) is carried by XL10 and XC5")
hold("XL4", "Contradicted at its source data by KL8 and KD12 (newer, same logs): the porch windows hold 57-72 frames and long frames lie no nearer to refresh multiples than chance, so '12 fps = 5 refreshes' is not a rule; its surviving advice is KC8")
hold("XL5", "Overruled by KL1, KL3 and KD4 (newer, same logs): the frame is replay plus the encoder's drain, not the slowest stage, and run A's porch was held by the CPU chain and the GPU together, not GPU-bound")
hold("XL6", "Overruled by KL6 (newer, same logs): inside each run the encoder follows its cluster's clock (exponent 0.5-0.7); across runs the threads ran on different clusters, so 'more clock did not shorten it' is a cross-run artefact")
hold("XL7", "Overruled by KL6 as a cross-run reading (the threads moved clusters between runs A and E); C5.13's caps are handled by the p1-phone lines (GRL3, RL2)")
hold("XL8", "Superseded by KL2 and KL4 (fitted on 716 windows, with the CPU chain): the two-point fit's 7.5 + 0.0133 ms a draw and RO1's '1,300-1,700 draws for 25-30 ms of GPU' are replaced by 7.96 + 0.01306 and 1,740 draws for 20 fps on the CPU chain")
hold("XL17", "Contested, for the session: it says the DPC values 1,894/588 and 1,792/238 are 'unexplained and unmerged' and so say nothing about Oryon, but p1-gemini2's GMD7 reads the same values in Qualcomm's own SM8750 device tree (sun.dtsi, LineageOS's copy). Its main point (no per-core watt figure for Oryon survives) still stands, and GMD7 says the coefficients are ratios, not watts; the data XD17, XD18, XD31 are folded beside GMD7 in link 10")
hold("XC2", "Rests on XL5, XL6 and XL7, all overruled by KL1, KL3 and KL6; KC2 and KC3 replace it")
hold("SL4", "Overruled by KL6 (newer, same logs): the porch's encoder does follow its cluster's clock inside each run; the cross-run 'ceilings left it unchanged' reflects the threads moving from cpu6-7 to cpu0-5")
hold("SC4", "Rests on SL4, overruled by KL6; its advice to read the thread's own clock first is KO1")

dec = [d for d in dec if d.get("staged") != "XD6x"]

order = {"D": 0, "L": 1, "C": 2, "O": 3}
folds = [d for d in dec if d["action"] == "fold"]
folds.sort(key=lambda d: order[d["kind"]])
rest = [d for d in dec if d["action"] != "fold"]
edits = []
with OUT.open("w") as fh:
    for d in folds + rest + edits:
        fh.write(json.dumps(d, ensure_ascii=False) + "\n")
print(len(folds), "folds,", sum(1 for d in rest if d["action"] == "held"), "held,",
      sum(1 for d in rest if d["action"] == "hold"), "hold")
