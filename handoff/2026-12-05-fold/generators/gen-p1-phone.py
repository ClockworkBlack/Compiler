import json, re, sys
sys.path.insert(0, "/home/user/Compiler/kit")
from pathlib import Path
OUT = "/tmp/claude-0/s/413540291416/scratchpad/fold/decisions/p1-phone.jsonl"
D, L, C, O, HELD, HOLD, EDITS = [], [], [], [], [], [], []

LOGS = "research/12-fold7-heat-fix/logs"
A = f"[run A log]({LOGS}/2026-12-04-013335-fold7-oot-run-a.log)"
E = f"[run E log]({LOGS}/2026-12-04-030731-fold7-oot-run-e-cooler.log)"
W = f"[warm-up log]({LOGS}/2026-12-03-204735-fold7-oot-title-warmup.log)"
L1 = f"[the 1 Dec log]({LOGS}/2026-12-01-233021-fold7-oot-banana-f7.log)"
TS = f"[2026-12-03-thermalservice.txt]({LOGS}/2026-12-03-thermalservice.txt)"
MEM = f"[2026-12-03-meminfo.txt]({LOGS}/2026-12-03-meminfo.txt)"
NA = f"[run A's notes]({LOGS}/2026-12-04-run-a-notes.md)"
NE = f"[run E's notes]({LOGS}/2026-12-04-run-e-notes.md)"
INB = "chain-inbox/2026-12-04-fold7-runs"
T = f"[timeline.tsv]({INB}/timeline.tsv)"
R = f"[readings.tsv]({INB}/readings.tsv)"
CH = f"[charging-events.tsv]({INB}/charging-events.tsv)"
H2 = "[README.md](research/12-fold7-heat-fix/README.md)"
RUNA = "run A (4 Dec 2026: Ocarina on Banana Native F7 build 4, system driver, the bare Fold 7 open and unplugged)"
RUNE = "run E (4 Dec 2026: as run A, with the Black Shark Magnetic Cooler 6 Pro)"

def dp(fact, label, source): return {"kind": "D", "cells": {"fact": fact, "label": label, "source": source}}
def fold(lst, sid, link, kind, cells, checked, marks=None):
    d = {"staged": sid, "action": "fold", "link": link, "kind": kind, "cells": cells, "checked": checked}
    if marks: d["marks"] = marks
    lst.append(d)
def foldp(lst, sid, link, parts, checked, marks=None):
    d = {"staged": sid, "action": "fold", "link": link, "parts": parts, "checked": checked}
    if marks: d["marks"] = marks
    lst.append(d)
def held(sid, same, checked): HELD.append({"staged": sid, "action": "held", "same_as": same, "checked": checked})
def hold(sid, reason): HOLD.append({"staged": sid, "action": "hold", "reason": reason})
def edit(cid, col, old, new, why): EDITS.append({"edit": cid, "column": col, "old": old, "new": new, "why": why})
def mk(i, how, note): return {"id": i, "how": how, "note": note}
LBL = "the label is [F7]: the file is the owner's Fold 7's own (judge 'cannot tell' on the label answered)"

# ================= DATA =================
# --- link 5: the heat table and platform
foldp(D, "RD1", 5, [
  dp("The Fold 7's own skin thresholds (`dumpsys thermalservice`, 3 Dec 2026, `mHotThrottlingThresholds`): 38.0, 40.0, 42.0, 45.0, 47.0, 60.0 and 90.0 °C, so light 40 °C, moderate 42, severe 45, critical 47, emergency 60 and shutdown 90; the dumps after runs A and E (4 Dec) hold the same table",
     "[F7]", f"{TS} lines 33–35; the same in both later dumps"),
  dp("The Fold 7's headroom thresholds (`dumpsys thermalservice`, 3 Dec 2026): NaN, 0.8333333, 0.9, 1.0, 1.0666667, 1.5 and 2.5, which is headroom = (skin − 15) / 30 against its skin thresholds: light 0.83, moderate 0.90, severe 1.00, critical 1.07",
     "[F7]", f"{TS} lines 33–35")],
  f"repo: {LOGS}/2026-12-03-thermalservice.txt lines 33 and 35, and the same lines 33 and 35 in 2026-12-04-0214-thermalservice-after-run-a.txt and 2026-12-04-0342-thermalservice-after-run-e.txt, read again 5 Dec; (skin − 15)/30 reproduces every headroom value. Judge: one_fact fail answered by the split; faithful fail (rounding) answered by folding the dump's own digits; chain fail answered by the marks (D5.38 is older); {LBL}",
  marks=[mk("D5.38", "partly replaced", "the light, moderate and critical lines are read now: 40, 42 and 47 °C"),
         mk("D5.14", "partly replaced", "this phone's own table is the S25 Ultra's"),
         mk("O9.1", "answered", "light 40, moderate 42, critical 47 °C (headroom 0.83, 0.90, 1.07), as O9.1 expected; the rested values move to RO3")])
fold(D, "RD2", 5, "D", {"fact": "The Fold 7's battery sensor (BAT) has only two hot thresholds (`dumpsys thermalservice`, 3 Dec 2026): emergency 55 °C and shutdown 85 °C; its lower steps are unset (NaN)", "label": "[F7]", "source": f"{TS} line 32"},
  f"repo: {LOGS}/2026-12-03-thermalservice.txt line 32 ('mName=BAT, mHotThrottlingThresholds=[NaN, NaN, NaN, NaN, NaN, 55.0, 85.0]'), the same in both 4 Dec dumps; {LBL}")
fold(D, "RD3", 5, "D", {"fact": "The Fold 7's skin sensor kept thermal status 1 while cooling: about 20:45 on 3 Dec 2026, after the title-screen warm-up, it read 38.7 °C now (39.8 °C cached) with `mStatus=1`; rising, status 1 came at 40 °C (headroom 0.84; run A log line 2745)", "label": "[F7]", "source": f"{TS} lines 18, 27; {A} line 2745"},
  f"repo: {LOGS}/2026-12-03-thermalservice.txt lines 18 and 27 (the HAL's current and cached blocks: 38.7 now, 39.8 cached, status 1), run A log line 2745 (thermal 1, headroom 0.84, the first status-1 line). The staged source also cited run E line 10665, which reads status 2 at 0.91 (run E went from status 0 at 0.77, line 10647, straight to 2): left out. Judge 'cannot tell' on now/cached answered from the dump's two blocks; {LBL}")
# --- link 10: doctor and memory
foldp(D, "RD4", 10, [
  dp("`f7 doctor` on the Fold 7, 3 Dec 2026 20:45, over adb: the GPU's `gpuclk` is refused (Permission denied), while `max_pwrlevel` and `thermal_pwrlevel` read, both 0", "[F7]", "owner's doctor bundle `20261203-204501-doctor` (raw files 0002, 0003, 0015, 0018, 0014; not stored here)"),
  dp("`f7 doctor` on the Fold 7, 3 Dec 2026: kernel `6.6.57-android15-8-…-4k`, page size 4,096 bytes", "[F7]", "owner's doctor bundle `20261203-204501-doctor` (raw files 0002, 0003, 0015, 0018, 0014; not stored here)"),
  dp("`f7 doctor` on the Fold 7, 3 Dec 2026: Android lists GameNative's game modes as `standard, custom`", "[F7]", "owner's doctor bundle `20261203-204501-doctor` (raw files 0002, 0003, 0015, 0018, 0014; not stored here)"),
  dp("`f7 doctor` on the Fold 7, 3 Dec 2026: Samsung's `libperfsdk.performance.samsung.so` is present on the phone", "[F7]", "owner's doctor bundle `20261203-204501-doctor` (raw files 0002, 0003, 0015, 0018, 0014; not stored here)")],
  "report only: the doctor bundle is not in the repository (the staged source says so); it agrees with kit/f7kit/heat.py lines 15-18 and 50 and bench.py, which since 4 Dec read thermal_pwrlevel and max_pwrlevel over adb on this phone, and with report 13's expected kernel (O9.11's 'we expect'). Judge one_fact fail answered by the split in four; label: the owner's own phone",
  marks=[mk("C11.5", "refined", "the shell reads thermal_pwrlevel and max_pwrlevel; only gpuclk is refused"),
         mk("D11.12", "refined", "both levels read 0 on 3 Dec"),
         mk("O11.2", "refined", "both caps' levels read; gpuclk refused; whether the level follows the cap is RO9"),
         mk("O9.11", "refined", "the doctor of 3 Dec read the GPU levels here and the kernel and page size (the next line)")])
foldp(D, "RD5", 10, [
  dp("`/proc/meminfo` on the Fold 7, 3 Dec 2026: MemTotal 15,465,172 kB, MemAvailable 9,021,800 kB", "[F7]", f"{MEM}"),
  dp("`/proc/meminfo` on the Fold 7, 3 Dec 2026: SwapTotal 20,971,516 kB and SwapFree 16,640,764 kB, so 4.1 GiB of swap in use; the file also holds a `zram0` line of 1,408,068 kB", "[F7]", f"{MEM}")],
  f"repo: {LOGS}/2026-12-03-meminfo.txt (MemTotal, MemAvailable, SwapTotal, SwapFree; line 53 'zram0: 1408068 kB'); 4,330,752 kB in use = 4.13 GiB. The staged '/proc/swaps: Permission denied' is not in the file (the judge's faithful 'cannot tell'): left out. Split in two (judge one_fact fail)")
foldp(D, "RD41", 10, [
  dp("On the night of 3–4 Dec 2026 the Fold 7's Wireless debugging switched itself off several times (the owner's account)", "[F7]", "owner's terminal (chat)"),
  dp("When `adb pair` plus `adb connect` lists the Fold 7 twice, the kit refuses to pick one ('devices connected: pick one with --serial')", "[F7]; [doc] (the kit's code)", "owner's terminal (chat); `kit/f7kit/adb.py`")],
  "report only for the first part (the owner's account in chat, not stored); the refusal read in kit/f7kit/adb.py line 93. Split in two (judge one_fact fail); label of the first: the owner's own phone")
# --- link 7
foldp(D, "RD6", 7, [
  dp("On the Fold 7 (4 Dec 2026) adb cannot read `/sys/class/power_supply/battery/current_now` (Permission denied)", "[F7]", "owner's terminal (chat, 4 Dec 02:4x)"),
  dp("On the Fold 7 (4 Dec 2026) `dumpsys battery` over adb prints `current now` (4,032,812 µA while charging, at about 02:42) and per event `current_avg`, voltage and temperature", "[F7]", f"owner's terminal (chat, 4 Dec 02:4x); {CH}")],
  f"repo: {INB}/charging-events.tsv (the 02:41:58 row's note: dumpsys 'current now' 4032812 uA; current_avg, voltage_mv and battery_c per event); the Permission denied: report only (the owner's terminal, not stored). Split in two (judge one_fact fail)",
  marks=[mk("D7.37", "refined", "over adb the sysfs file is refused, and dumpsys battery prints the current")])
# --- link 5: memory, clocks
fold(D, "RD7", 5, "D", {"fact": "On the Fold 7, 4,706 MiB was in compressed swap at the heat check at 01:28 on 4 Dec 2026, minutes after a fresh restart (before run A); zram is RAM and starts empty at boot, so the swap had refilled", "label": "[F7]; [inferred] (refilled)", "source": f"{R}, RR3; {NA}"},
  f"repo: {INB}/readings.tsv row RR3 ('4706 MiB still in swap after the restart', the owner's terminal) and run A's notes, Set-up (corrected 5 Dec to 'refilled'). Judge chain fail answered: C5.12's 'it empties the swap' is the older line, edited here")
foldp(D, "RD8", 5, [
  dp("At Ocarina's title screen on the Fold 7 (3 Dec 2026, Banana Native F7 build 4; 84 five-second lines, all at thermal status 0) the CPU caps rose as headroom fell: 2,400 / 2,438 MHz at 0.77–0.80; 2,745 / 2,649–3,072 at 0.76–0.78; 3,072 / 3,513–3,840 at 0.74–0.76; the top clocks 3,532 / 4,473 at 0.71–0.74", "[F7]", f"{W} overlay lines 244, 845; {T} (warmup-3dec rows)"),
  dp("Over all 500 status-0 five-second lines of the Fold 7's Ocarina logs of 3–4 Dec 2026 (the warm-up, runs A and E) the CPU-cap steps overlap: the top pair 3,532 / 4,473 MHz on 234 lines (headroom 0.55–0.77), a lower pair on 32 lines under 0.73, and 2,227 / 2,246 (29 lines) and 1,996 / 1,958 (25 lines) only in run E's minutes in Link's house, at 0.73–0.80", "[F7]", f"{T} (every status-0 row)")],
  f"repo: {INB}/timeline.tsv recomputed 5 Dec (234 top-pair lines at 0.55–0.77; 1,996 / 1,958 on 25 lines, all run E, 03:11–03:15, 0.73–0.80); the warm-up rows give the staircase. Split in two. Judge faithful 'cannot tell' answered by the full table, not the excerpt")
fold(D, "RD9", 5, "D", {"fact": "The Fold 7's GPU cap at thermal status 0, over the 500 status-0 five-second lines of its Ocarina logs of 3–4 Dec 2026: 1,200 MHz on 355 (headroom 0.55–0.80; 314 of the 322 lines at 0.75 and under); 1,050–1,100 on 19 (0.71–0.78); 832–967 MHz on 126, at 0.76–0.80, every line of run E from 03:14:34 to 03:24:59 (Link's house): 900 on 93, 967 on 21, 832 on 12 (at 0.77–0.79)", "label": "[F7]", "source": f"{T} (every status-0 row; run-e rows 03:12–03:25)"},
  f"repo: {INB}/timeline.tsv recomputed 5 Dec: 355 / 19 / 126 lines, 900 x93, 967 x21, 832 x12 at 0.77-0.79, 03:14:34-03:24:59. Judge faithful fail (832 outside 900-967) answered: the corrected staged text includes 832")
fold(D, "RD10", 5, "D", {"fact": "With Banana Native F7 build 4's GPU clock floor at 0 (`KGSL 0 % (0)`), Ocarina's title screen ran the Fold 7's GPU at its lowest step, 160 of 1,200 MHz, on 245 of the 250 such five-second lines of 3–4 Dec 2026 (the warm-up, runs A and E)", "label": "[F7]", "source": f"{T} (all three runs' title rows); owner's screen, 01:42"},
  f"repo: {INB}/timeline.tsv: floor 'KGSL 0 % (0)' rows with gpu_mhz_now 160: warm-up 82 of 84, run A 124 of 126, run E 39 of 40")
fold(D, "RD12", 5, "D", {"fact": "On a wall charger (4 Dec 2026, 02:42–02:43) the Fold 7's battery took 3.9–4.0 A (`current_avg`) at 4.17–4.20 V, about 16.5 W, at 33.6–34.1 °C, with `hvc` true (a high-voltage charger)", "label": "[F7]", "source": f"{CH}, rows 02:42–02:43"},
  f"repo: {INB}/charging-events.tsv rows 02:42:29-02:43:40 (3,928,437-4,002,812 uA, 4,172-4,196 mV, 33.6-34.1 C; hvc true at 02:39:28). Corrected: the staged 33.1 °C is the 02:41:48 row, outside the window. Judge faithful fail answered: 'the owner's wall charger' became 'a wall charger'; one_fact: one charging state")
fold(D, "RD13", 5, "D", {"fact": "Between 02:41:00 and 02:41:38 on 4 Dec 2026 the Fold 7's charger connection dropped and came back 8 times (status 2/3, ac true/false)", "label": "[F7]", "source": f"{CH}"},
  f"repo: {INB}/charging-events.tsv, the 02:41:00 row's note")
foldp(D, "RD14", 5, [
  dp("Unplugged at 02:43:47 on 4 Dec 2026, screen off and open on a stand, the Fold 7's battery cooled from 34.1 to 25.2 °C by 02:57:21 (room 20.6 °C)", "[F7]", f"{CH}"),
  dp("At rest after unplugging (4 Dec 2026, 02:44–02:57, screen off) the Fold 7 drew 63–117 mA (`current_avg`) at 3.9–4.0 V, about 0.3 W (0.46 W in the first reading)", "[F7]", f"{CH}")],
  f"repo: {INB}/charging-events.tsv rows 02:43:47-02:57:21. Corrected: the staged 63-90 mA leaves out the 02:44:18 row's 116,563 uA. Split in two (judge one_fact fail)")
fold(D, "RD15", 5, "D", {"fact": "At 03:01 on 4 Dec 2026, about 17 minutes after it was unplugged (02:43:47), screen off: the Fold 7 read thermal status 0, skin 29.1 °C, headroom 0.47, battery 26.1 °C (room 20.6 °C)", "label": "[F7]", "source": f"{R}, RR6"},
  f"repo: {INB}/readings.tsv row RR6 (from the owner's terminal; the kit log not stored) and charging-events.tsv (unplugged 02:43:47). Corrected: the staged '15 min' is the owner's round figure; the rows give about 17")
fold(D, "RD16", 5, "D", {"fact": "At 21:18 on 3 Dec 2026, on a wall charger with the screen off and not restarted, the Fold 7 read skin 34.3 °C, headroom 0.64, battery 31.7 °C (room 21.1 °C)", "label": "[F7]", "source": f"{R}, RR2"},
  f"repo: {INB}/readings.tsv row RR2 (the owner's terminal). One reading at one moment (judge one_fact fail answered)")
fold(D, "RD17", 5, "D", {"fact": "On the Fold 7 a heat check that passed with the game closed did not hold at Ocarina's title screen: on 4 Dec 2026 headroom 0.69 at 01:28 rose to 0.76–0.80 when the game started (01:33), then 0.71–0.74, and first read 0.70 at 01:41, about 8 minutes in (run A's five-second lines; 0.72–0.74 was the overlay's 10 s forecast)", "label": "[F7]", "source": f"{R}, RR3; {NA} 1:35–1:42; {T} (run-a rows 01:34–01:43)"},
  f"repo: {INB}/timeline.tsv run-a rows 01:33:43 (0.78), 01:33:48 (0.80), 01:35-01:39 (0.71-0.74), 01:41:18 (0.70 first); readings.tsv RR3 (0.69 at 01:28)")
# --- run A
foldp(D, "RD18", 5, [
  dp("Run A (4 Dec 2026) on the Fold 7: Ocarina on Banana Native F7 build 4 with the system driver and the 1 December settings (Draw distance Auto, Keep cave walls on, cap 30 then 20); the phone open on a stand, case off, unplugged; room 20.6 °C at its end", "[F7]", f"{NA}"),
  dp("Run A (4 Dec 2026) started at headroom 0.70 at 01:43:23 at Ocarina's title screen, after the Fold 7 was charged to 57 %, unplugged and restarted", "[F7]", f"{T}; {NA}")],
  f"repo: run A's notes (Set-up: charged to 57 %, unplugged, restarted; 20.6 C room) and {INB}/timeline.tsv row 01:43:23 (status 0, 0.70). The judge's 'cannot tell' on 01:43:23 answered at the table. HAD9 (charged to 57 %) is held as this line")
fold(D, "RD19", 5, "D", {"fact": f"In {RUNA} the save loaded at 01:44:13 from headroom 0.71: thermal status 1 came 10 s later (headroom 0.84), status 2 at +35 s (0.92) and status 3 at +2 min 55 s (1.00)", "label": "[F7]", "source": f"{T} (run-a rows 01:44:13–01:47:08)"},
  f"repo: {INB}/timeline.tsv run-a rows 01:44:13 (0, 0.71), 01:44:23 (1, 0.84), 01:44:48 (2, 0.92), 01:47:08 (3, 1.00); run A log lines 2608-2905; {LBL}",
  marks=[mk("O9.2", "answered", "run A ran on 4 Dec from headroom 0.70 after a restart, with Draw distance Auto, not the 08:05 settings")])
foldp(D, "RD20", 5, [
  dp(f"In {RUNA} thermal status 3 held from 01:47 to the end of the log at 02:14, at headroom 0.94–1.03 (331 five-second lines)", "[F7]", f"{T}"),
  dp("In run A's status-3 stretch (4 Dec 2026, 01:47–02:14, bare Fold 7, 331 lines) the GPU cap ran 525–1,100 MHz, 607–734 on 287 lines; the CPU caps 960–2,918 MHz (policy 0) and 1,017–3,283 MHz (policy 6), most often 1,996 / 1,958 (175 lines) and 1,785 / 1,689 (106 lines)", "[F7]", f"{T}")],
  f"repo: {INB}/timeline.tsv recomputed 5 Dec. Judge faithful fail (1,100 over 1,050) answered: the corrected text reads 525-1,100. Split in two (judge one_fact fail); {LBL}")
foldp(D, "RD21", 5, [
  dp(f"In {RUNA}, Link's house at the 30 cap, about 1,055 draws, at thermal status 3 (126 five-second lines): 21.9 fps median, GPU busy 36.0 ms a frame at a GPU cap of mostly 607–660 MHz (107 lines; 660 on 65)", "[F7]", f"{T} (run-a rows with 1,000–1,100 draws; medians)"),
  dp("In run A's Link's house (4 Dec 2026, bare Fold 7, status 3, 126 lines, medians) the host's frame, the replay thread's recording, took 45.5 ms: 33.0 of its own CPU, 11.3 waiting for the encoder thread, 2.1 for the GPU; the encoder thread ran 22.1 ms on a core, 13.9 of it in 576 pass calls (begin, end and clear; about 286 render passes)", "[F7]", f"{T} (run-a rows with 1,000–1,100 draws; medians)")],
  f"repo: {INB}/timeline.tsv recomputed 5 Dec (126 lines; 21.9 fps; GPU 36.0; recording 45.5; replay CPU 33.0; drain 11.25; slot 2.1; encoder 22.1; passes 13.9 ms over 576). Split in two (judge one_fact fail); {LBL}")
foldp(D, "RD22", 5, [
  dp(f"In {RUNA}, Link's porch facing the village at the 20 cap, about 3,250 draws, at thermal status 3 (191 five-second lines): 12.2 fps median, GPU busy 76.0 ms a frame at a GPU cap of 660–734 MHz (172 lines; 734 on 95)", "[F7]", f"{T} (run-a rows with 3,200–3,400 draws; medians)"),
  dp("In run A's porch view (4 Dec 2026, bare Fold 7, status 3, 191 lines, medians) the replay's recording took 82.1 ms: 40.8 of its own CPU, 39.2 waiting for the encoder, 1.5 for the GPU; the encoder thread ran 58.1 ms on a core, 31.8 of it in 1,869 pass calls (about 933 render passes)", "[F7]", f"{T} (run-a rows with 3,200–3,400 draws; medians)")],
  f"repo: {INB}/timeline.tsv recomputed 5 Dec (191 lines; 12.2 fps; GPU 76.0 over all caps, 734 on 95; recording 82.1; replay CPU 40.8; drain 39.2; encoder 58.1; 31.8 ms over 1,869). Judge faithful fail (76.0 at 660) answered: 76.0 is the median over all caps of the window, as the text says, not at one clock. Split in two")
fold(D, "RD23", 5, "D", {"fact": "Banana Native F7 build 4's GPU clock floor, which follows the frame, read `KGSL 100 % (0)` on every Fold 7 five-second line in play on 4 Dec 2026 (366 in run A, 359 in run E: 100 draws or more) and `KGSL 0 % (0)` at the title screen", "label": "[F7]", "source": f"{T} (floor column)"},
  f"repo: {INB}/timeline.tsv floor column: every play row (draws >= 100) 'KGSL 100 % (0)', run A 366, run E 359; the title rows 'KGSL 0 % (0)'. One fact, the floor's two states (judge one_fact)")
foldp(D, "RD24", 5, [
  dp("In run A (4 Dec 2026) the Fold 7's MemAvailable fell to 1,090 MiB (run A log line 2827)", "[F7]", f"{A} `[mem]` lines (`f7 heat log`)"),
  dp("In run A (4 Dec 2026) up to 5,190 MiB of the game's own memory was in compressed swap; the Fold 7's swap in use read 3,610 MiB at the first memory line and 6,878 at the last, 8,876 at its peak (line 2827)", "[F7]", f"{A} `[mem] rss` lines (`f7 heat log`)")],
  f"repo: run A log, 42 '[mem] rss' lines: 'in swap' max 5190; 'swap in use' first 3610 (line 412), last 6878 (line 17355), max 8876 and MemAvailable min 1090 (line 2827). Added the peak the staged line left out. Split in two")
fold(D, "RD25", 5, "D", {"fact": "At the end of run A (02:14, 4 Dec 2026, `dumpsys thermalservice`) the Fold 7 read thermal status 3; skin 42.0 °C now (45.0 cached), chip (AP) 43.0 now (50.3 cached), battery 36.4 now (32.7 cached)", "label": "[F7]", "source": f"{R}, RR4; [the dump]({LOGS}/2026-12-04-0214-thermalservice-after-run-a.txt)"},
  f"repo: {LOGS}/2026-12-04-0214-thermalservice-after-run-a.txt (current and cached HAL blocks) and readings.tsv RR4. One dump at one moment (judge one_fact)")
fold(D, "RD26", 5, "D", {"fact": "After run A (4 Dec 2026, 02:15–02:18), the Fold 7 open, screen off and unplugged: the skin fell from 42.0 to 36.0 °C (headroom 0.90 to 0.70) and the battery from 36.4 to 33.1 °C; `f7 heat wait` said READY after 3.0 minutes", "label": "[F7]", "source": f"{R}, RR5"},
  f"repo: {INB}/readings.tsv row RR5 (the readings every 30 s: 42.0/40.2/39.9/38.3/37.4/36.7/36.0; READY after 3.03 min)",
  marks=[mk("D5.34", "partly replaced", "the skin's excess over the room fell 28 % in 3.0 minutes, where the open model gives 40 %; the battery and the full rest are still unmeasured (RO3)")])
fold(D, "RD27", 5, "D", {"fact": "In run A (4 Dec 2026, 1:57) the owner felt the Fold 7's back near the bottom of the camera 'noticeably warm'", "label": "[F7]", "source": f"{NA}"},
  "repo: run A's notes, Times (1:57)")
# --- run E
fold(D, "RD28", 5, "D", {"fact": "Run E (4 Dec 2026): the Black Shark Magnetic Cooler 6 Pro on its own magnetic sheet on the Fold 7's camera-side back, powered by its own 40 W charger, in Intelligent mode with its lights off, attached after the start check passed; the phone unplugged, open, on a stand", "label": "[F7]", "source": f"{NE}"},
  "repo: run E's notes, Set-up. Corrected: the staged 'BR62' and 'the cooler's manual' are left out (no stored record holds them; the manual is RD40, held)")
fold(D, "RD29", 5, "D", {"fact": "Run E (4 Dec 2026) began at headroom 0.60 on the overlay's first line (03:07, battery 27 °C, 51 %), about 24 minutes after the Fold 7 came off a charge from 28 to 50 % at 02:43:47", "label": "[F7]", "source": f"{E} line 244 (overlay); {NE}; {CH}"},
  f"repo: run E log line 244 ('thermal status 0, headroom 0.60 ... battery 27 C, 51 %'), the first five-second line 03:07:39 (0.62); run E's notes (charged 28 % to 50 %); charging-events.tsv (unplugged 02:43:47). Judge faithful fail answered: the staged 'about 20 min' is about 24 by the rows")
foldp(D, "RD30", 5, [
  dp("In run E (4 Dec 2026) the cooler slid on its sheet and was re-seated at 3:14, 3:15, 3:21 (once moved for a clearer air path), 3:24–3:25 and 3:30", "[F7]", f"{NE}"),
  dp("In run E (4 Dec 2026) the apartment's AC ran about 3:29–3:34 and blew toward the Fold 7", "[F7]", f"{NE}")],
  "repo: run E's notes, Set-up and Times. Split in two (judge one_fact fail); the 'moved for a clearer air path' added from the notes (judge faithful fail)")
foldp(D, "RD31", 5, [
  dp(f"In {RUNE}, Link's house at the 30 cap, about 1,025 draws, 03:11:29–03:24:54 (162 five-second lines): thermal status 0 throughout, headroom 0.73–0.80; GPU cap 1,050–1,200 MHz to 03:14:29, then 832–967 (900 on 92 lines, 832 on 12); CPU caps 2.0–2.7 GHz (policy 0)", "[F7]", f"{T} (run-e rows 03:11–03:24 at cap 30)"),
  dp("In run E's Link's house (4 Dec 2026, Fold 7 with the cooler, status 0, 162 lines) Ocarina ran 28.8 fps median, 29.7 from 03:16 (107 lines; recording start to GPU end 46.0–54.2 ms)", "[F7]", f"{T} (run-e rows 03:11–03:24 at cap 30)"),
  dp("In run E's Link's house (4 Dec 2026, status 0, medians, then the range) GPU busy 27.0 ms a frame (21–29); the replay's recording 34.6 ms (31–46): its own CPU 26.1 (23–37), waiting for the encoder 8.0, for the GPU 0.6; the encoder thread 17.8 ms on a core (16–22), 10.8 of it in about 565 pass calls (281 render passes)", "[F7]", f"{T} (run-e rows 03:11–03:24 at cap 30)")],
  f"repo: {INB}/timeline.tsv recomputed 5 Dec (162 lines; 28.8 fps; 107 lines from 03:16 at 29.7 with span 46.0-54.2). Judge faithful fail (832 cap, CPU over 33 ms) answered: the corrected text has 832 and the ranges. Split in three; {LBL}")
foldp(D, "RD32", 5, [
  dp("In run E (4 Dec 2026, the Fold 7 with the cooler), Link's porch facing the village at the 20 cap, about 3,090 draws: thermal status 2 from 03:25 to 03:33 (89 lines in two stretches, headroom 0.83–0.94, with 20 s of status 1 at 03:29:41–56), status 1 at 03:33–03:34, then status 0 from 03:34:33 to 03:41:01 (78 lines, headroom 0.68–0.74)", "[F7]", f"{T} (run-e rows 03:25–03:41)"),
  dp("In run E's last porch stretch at status 0 (4 Dec 2026, 03:34:33–03:41:01, 78 lines) the caps were at their top: GPU 1,200 MHz on 76 lines, CPU 3,532 / 4,473 on 64 (the prime cores ran 1,017 MHz on 43; the windows at 03:36:33–38 read 1,050–1,100 MHz and 2,918 / 3,283); Ocarina ran 11.95 fps median (11.3–14.7)", "[F7]", f"{T} (run-e rows 03:34–03:41)"),
  dp("In run E's status-0 porch stretch (4 Dec 2026, 78 lines, medians) GPU busy was 48.6 ms a frame; the replay's recording 83.7 ms: its own CPU 42.9, waiting for the encoder 41.3, for the GPU 0.1; the encoder thread 61.1 ms on a core, 33.2 of it in about 1,820 pass calls (909 render passes); recording start to GPU end 94.0 ms", "[F7]", f"{T} (run-e rows 03:34–03:41)")],
  f"repo: {INB}/timeline.tsv recomputed 5 Dec (89 status-2 lines at 0.83-0.94; the 78-line stretch: 1,200 on 76, top pair on 64, 11.95 fps, GPU 48.6, recording 83.7, replay CPU 42.9, drain 41.25, encoder 61.05, passes 33.16 ms over 1,821.5, span 93.95). Split in three (judge one_fact fail); {LBL}")
fold(D, "RD33", 5, "D", {"fact": "In run E (4 Dec 2026) the Fold 7's battery under the cooler read 21 °C on the overlay at 3:12, 19 at 3:19, 24 at 3:29 (the cooler had slid) and 17 at 3:30; the overlay's log lines in play read 15–24 °C (15 from 03:34); room 20.6 °C", "label": "[F7]", "source": f"{NE}; {E} overlay lines"},
  "repo: run E's notes (Times) and the run E log's overlay lines ('battery N C, M %'). Judge faithful 'cannot tell' (18-20) answered: the corrected text reads 15-24 from the log")
foldp(D, "RD34", 5, [
  dp("At the end of run E (03:42, 4 Dec 2026, `dumpsys thermalservice`, the cooler just removed) the Fold 7 read thermal status 0, skin 31.7 °C, chip (AP) 29.8 °C, and its two battery sensors 16.1 °C (BAT) and 25.6 °C (SUBBAT)", "[F7]", f"{R}, RR7; [the dump]({LOGS}/2026-12-04-0342-thermalservice-after-run-e.txt)"),
  dp("At 3:42 on 4 Dec 2026, when the cooler came off after run E (Intelligent mode, room 20.6 °C), the Fold 7's glass under it was dry", "[F7]", f"{NE}")],
  f"repo: {LOGS}/2026-12-04-0342-thermalservice-after-run-e.txt (current block; its cached block is stale, readings.tsv RR7's note) and run E's notes (3:42 cooler off, the glass dry). The staged 'battery cell under the cooler' is written as the sensor names, BAT and SUBBAT, as the dump gives them. Judge: the glass is the notes' 3:42 (one_fact and faithful fails answered by the split)")
fold(D, "RD35", 5, "D", {"fact": "At 03:43 on 4 Dec 2026, right after run E with the cooler, `f7 heat wait` said READY at once: skin 29.9 °C, headroom 0.50, battery 21.1 °C", "label": "[F7]", "source": f"{R}, RR8"},
  f"repo: {INB}/readings.tsv row RR8")
foldp(D, "RD37", 5, [
  dp("In run E (4 Dec 2026) the Fold 7's MemAvailable fell to 922 MiB at its lowest (run E log line 1244; 1,289 MiB at the lowest of the `[mem]` lines)", "[F7]", f"{E} line 1244; `[mem] rss` lines"),
  dp("In run E (4 Dec 2026) up to 5,167 MiB of the game's own memory was in compressed swap; the Fold 7's swap in use read 2,898 MiB at the first memory line and 8,829 at the last, 8,995 at its peak", "[F7]", f"{E} `[mem] rss` lines")],
  "repo: run E log: MemAvailable min 922 (line 1244); 34 '[mem] rss' lines: 'in swap' max 5167, 'swap in use' first 2898 (line 407), last 8829 (line 14454), max 8995 (line 9946). The staged floor clause is RD23's (both runs). Split in two")
foldp(D, "RD38", 5, [
  dp("The Fold 7's Ocarina session of 2 Dec 2026 16:24 (Banana Native F7 build 4) started at thermal status 2, headroom 0.89, battery 35 °C; build 4's warm-start notice showed, and the game was started 8 s later", "[F7]", f"[the 2 Dec 16:24 log]({LOGS}/2026-12-02-162444-fold7-oot-hot-start-closed-for-memory.log) line 47 and its digest"),
  dp("Android closed the Fold 7's Ocarina session of 2 Dec 2026 16:24 in the background for memory after about 85 s", "[F7]", f"[the 2 Dec 16:24 log]({LOGS}/2026-12-02-162444-fold7-oot-hot-start-closed-for-memory.log) and its digest")],
  "repo: the 2 Dec 16:24 log line 47 and its digest, read again 5 Dec. Split in two (judge one_fact fail; 'cannot tell' answered at the log)")
# --- run-grading data on link 5
foldp(D, "GRD5", 5, [
  dp(f"In {RUNE}, medians of the five-second lines by thermal status and frame cap: status 2 on the porch (20 cap, 89 lines) headroom 0.89, GPU cap 1,200 MHz, CPU caps 3,532 / 4,473, 11.9 fps; status 0 in Link's house in play (30 cap, 167 lines) headroom 0.77, GPU cap 900 MHz (900 on 92, 1,200 on 25, 967 on 21), CPU caps 2,400 / 2,438, 28.8 fps; status 0 on the porch (20 cap, 80 lines) headroom 0.70, every cap at its top, 12.0 fps", "[F7]", f"[timeline.tsv]({INB}/timeline.tsv)"),
  dp(f"In {RUNA} at thermal status 3, medians: headroom 0.98, CPU caps 1,996 / 1,958 MHz; in Link's house (30 cap, 151 lines) GPU cap 660 MHz and 21.8 fps, on the porch (20 cap, 180 lines) 734 MHz and 12.2 fps", "[F7]", f"[timeline.tsv]({INB}/timeline.tsv)")],
  f"repo: {INB}/timeline.tsv grouped by run, status and cap, recomputed 5 Dec. Corrected: the staged status-0, 30-cap group (208 lines, GPU cap 900-967, 29.3 fps) includes 41 title-screen lines; in play it is 167 lines, GPU cap median 900, 28.8 fps. Split by run")
foldp(D, "GRD6", 5, [
  dp(f"In {RUNA} the overlay's battery level (whole percents, so a drop of d points is d−1 to d+1) read 51 % last at minute 0.7 of the log and 48 % first at 10.6 (title screen, status 0), and 45 % first at 14.0, in play (status 2 from 11.2, status 3 from 13.6 to the log's end at 41.2); the log has no later reading, and run E's notes give 28 % as the level before the charge that followed run A", "[F7]", f"[run A and run E logs]({LOGS}/); [run E's notes]({LOGS}/2026-12-04-run-e-notes.md) (the 28 %)"),
  dp(f"In {RUNE} the overlay's battery level fell from 50 % (from minute 2.4 of the log) to 28 % at minute 29.0, its 30 readings falling 0.83 points a minute", "[F7]", f"[run A and run E logs]({LOGS}/)")],
  "repo: the overlay lines of both logs timed by the five-second line before each (chain verify V3 recomputes them: pass); run E's notes, Set-up ('Charged 28 % to 50 %'). Corrected: the staged 'the owner read 28 % as the charge after the run began' misreads the notes; 28 % is the level before the charge that followed run A. Split by run")
fold(D, "GRD12", 5, "D", {"fact": "x", "label": "[F7]", "source": "x"}, "placeholder")
D.pop()  # GRD12 is held as RD25 below
foldp(D, "HAD5", 5, [dp("At the start of the Fold 7's 1 Dec 2026 23:30 Ocarina session (Banana Native F7) MemAvailable was 4,502 MiB", "[F7]", f"{L1} line 368")],
  "repo: the 1 Dec 23:30 log line 368, read 5 Dec. Judge 'cannot tell' answered: D5.11's 4,374 MiB is a later line of the same session (when the warm-up began)")
fold(D, "HAD6", 5, "D", {"fact": "About 131 s into the Fold 7's 1 Dec 2026 23:30 Ocarina session, just after the phone was unfolded, 4,421 MiB of the game's own memory was in compressed swap and 1,145 MiB resident", "label": "[F7]", "source": f"{L1} line 1487"},
  "repo: the 1 Dec 23:30 log line 1487 ('rss: total 1145 MiB (pss 1075, in swap 4421)'); about 131 s is D5.11's time for the same line; the unfold is line 1476-1478, just before")
fold(D, "HAD12", 5, "D", {"fact": "The Fold 7's 1 Dec 2026 23:30 Ocarina log holds no temperature in degrees, battery level, charging state, case, room temperature or power in watts, and its screen brightness field reads -1.00 (no value)", "label": "[F7]", "source": "[01-log-analysis.md](research/12-fold7-heat-fix/01-log-analysis.md), section 9"},
  "repo: the 1 Dec 23:30 log searched 5 Dec: no such line; its 'brightness -1.00' lines added. The staged '—' label is a missing-data mark the tool does not take: the absence is a fact about the owner's own log, [F7]. One fact (what the log lacks)")
fold(D, "SAD2", 5, "D", {"fact": "Scaled by clock to 1,200 MHz, the 11 heavy five-second windows of the Fold 7's 1 Dec 2026 23:30 Ocarina session give 28–64 ms of GPU a frame (16–36 fps), 38–47 ms if the clock reading lags one window: about 20 fps on a cool phone is a lead, not a result", "label": "[inferred] (from the 1 Dec log's pace lines)", "source": f"{H2}, \"2. What happened on 1 December\""},
  "report: README section 2, and recomputed from the 1 Dec log's pace lines on 5 Dec (28.0-64.1 ms). The judge's label fail answered: the line is labelled [inferred]",
  marks=[mk("L5.2", "partly replaced", "the 11 heavy windows scale to 28–64 ms a frame, not 38–41: about 20 fps cool is a lead")])
fold(D, "SAD4", 5, "D", {"fact": "In reviews of the Galaxy Z Fold 7 the hottest outside spot was only 40 to 43.5 °C (Notebookcheck 42.5 °C, Android Headlines 110.1 °F, SlashGear under 104 °F) while benchmark speed halved: Samsung throttles long before the phone feels hot", "label": "[F7-other] (reviewers' Fold 7s: Notebookcheck, Android Headlines, SlashGear)", "source": f"{H2}, \"6. What not to do\""},
  "report: README section 6 and its evidence W1-5 (research/12-fold7-heat-fix/evidence/W1-the-fold-7-as-hardware.md), which names the three reviews. Relabelled [F7-other], saying whose (the staged [report]; judge label 'cannot tell' answered)")
fold(D, "SAD5", 5, "D", {"fact": "An open Galaxy Z Fold 8 read about 36 °C outside (96 °F) while its stress-test score halved (51.4 % stability)", "label": "[other] (Galaxy Z Fold 8, a reviewer's)", "source": f"{H2}, \"6. What not to do\""},
  "report: README section 6 and its evidence W10 (Tom's Guide: 96 °F outside, 51.4 % stability)")
fold(D, "CPD1", 5, "D", {"fact": "`f7 heat check`, as the kit's code reads from 5 Dec 2026: a pass needs a whole reading with thermal status 0, headroom 0.70 or less, the battery at 35 °C or less, every readable CPU cluster at 85 % of its top clock or more and the GPU cap at its top step, read with the game closed; no CPU pair is excused (the 1,996 / 1,958 MHz 'ceiling for the app' is gone), and a capped cluster says 'If the game is open, close it'. `f7 heat log` judges heat by the thermal status and the headroom only: the CPU caps (against 85 % of the overlay's top clocks) and the GPU cap (against 85 % of its top) are notes, with how the capped windows split between light and open scenes; a log with no thermal status is still judged by its caps", "label": "[doc] (the kit's code)", "source": "[heat.py](kit/f7kit/heat.py), `judge`; [heatlog.py](kit/f7kit/heatlog.py), `CAPS_NOT_HEAT`, `_cpu_limits`, `_by_load` and `analyze`; `chain verify` V10"},
  "repo: kit/f7kit/heat.py judge (no pair excused; 'If the game is open, close it') and heatlog.py CAPS_NOT_HEAT, read 5 Dec; chain verify V10 passes",
  marks=[mk("D5.43", "partly replaced", "the CPU clause: no 1,996 / 1,958 pair is excused, and the check is read with the game closed")])
fold(D, "BWD3", 5, "D", {"fact": "`f7 heat log` (`heatlog.cap_causes`, 5 Dec 2026) sorts each fall of the GPU cap between two lines with fresh battery readings: heat (headroom up 0.02 or more, or the status up), current (headroom flat or falling, current magnitude above the session's 75th percentile or the battery at 15 % or less), both, charger (status or plug changed) or unclear; it guesses `current_now`'s unit by size, 20,000 and over µA, as `thermal.power_watts()` does", "label": "[doc]", "source": "`kit/f7kit/heatlog.py`; `kit/tests/test_battery_cap_log.py`"},
  "repo: kit/f7kit/heatlog.py cap_causes and kit/tests/test_battery_cap_log.py, read 5 Dec")

# --- link 7
fold(D, "GRD8", 7, "D", {"fact": "`stats.compare` decides 'B wins' whenever B's median is higher, for every metric, and `f7 compare` passes it `frametime_stdev_ms`, where lower is better", "label": "[doc]", "source": "[kit/f7kit/stats.py](kit/f7kit/stats.py)"},
  "repo: kit/f7kit/stats.py compare (line 292: 'B wins' if diff > 0) and cli.py cmd_compare (line 311: the metrics include frametime_stdev_ms), read 5 Dec")
fold(D, "GRD9", 7, "D", {"fact": "`f7 report` recomputes `summary.json` through `summarise_dir` without the capture's overrun count, which reaches the floor verdict only at capture (`bench.py`, `extra={\"overruns\": …}`), so a verdict voided by overruns is recomputed as if no frames were lost", "label": "[doc]", "source": "[kit/f7kit/bench.py](kit/f7kit/bench.py)"},
  "repo: kit/f7kit/cli.py cmd_report (summarise_dir(args.run_dir), no extra) and bench.py lines 462, 522-575 (overruns only from extra), read 5 Dec")
fold(D, "GRD10", 7, "D", {"fact": "The kit writes each log record's time with the local UTC offset (`log.py`, `_now()`: `datetime.now().astimezone().isoformat()`), and the bundle's redaction leaves it", "label": "[doc]", "source": "[kit/f7kit/log.py](kit/f7kit/log.py)"},
  "repo: kit/f7kit/log.py line 43-44, read 5 Dec; the redaction: as the grading read it (report only)")
# --- link 8
fold(D, "GRD11", 8, "D", {"fact": "F7 Wine patch 0006's own commit message still says services 'ran under FEX's defaults' (lines 7–9); `expert/fex/09` said so too, tagged [F7], until commit 312ec05 (4 Dec 2026) corrected its lines 189, 196 and 429", "label": "[doc]", "source": "[expert/fex/09-wine-arm64ec-and-wow64.md](expert/fex/09-wine-arm64ec-and-wow64.md)"},
  "repo: kit/wine/patches/0006 lines 7-9 ('services ran under FEX's defaults'), git log 312ec05 (4 Dec, 'Expert notes: fix commit dates and claims...'), read 5 Dec")
# --- link 11
fold(D, "GRD4", 11, "D", {"fact": f"In {RUNE}, the village view from Link's porch at thermal status 1 (headroom 0.78) with every cap at its top (CPU 3,532 / 4,473, GPU 1,200 MHz): the replay's recording took 88.8 ms a frame (its own CPU 43.4 ms), GPU busy 48.5 ms (p50), 11.2 fps, 3,086 draws. 11.2 fps is 89 ms a frame: the recording's time, not the GPU's, sets the frame", "label": "[F7]", "source": f"{E}, lines 12958–12966"},
  "repo: run E log lines 12958-12959 (thermal 1, headroom 0.78; CPU MHz 3532/3532 4473/4473; GPU MHz 1200/1200; 11.2 fps; GPU busy p50 48.5; recording 88.8 (its CPU 43.4); 3086 draws), read 5 Dec")
fold(D, "HAD11", 11, "D", {"fact": "Scaled by clock to 1,200 MHz, run A's GPU time a frame (4 Dec 2026, the bare Fold 7 at status 3) gives about 46 ms on the porch (76.0 ms × 734 / 1,200) and about 20 ms in Link's house (36.0 × 660 / 1,200); each is a median over GPU caps of 607–900 MHz scaled by one cap", "label": "[inferred]", "source": f"{NA}, \"Read from the log\""},
  "report: run A's notes, 'Read from the log'; the arithmetic holds (46.5, 19.8). Added that the 76.0 and 36.0 ms are medians over several caps (timeline.tsv; RL5 gives the per-clock figures)")
# --- link 13
foldp(D, "GRD3", 13, [
  dp("Wine's Developer FAQ and clean-room guidelines took a note on LLM-written code on 14 April 2026 (wiki commit 245e599): 'Can I contribute code generated by a Large Language Model (LLM) tool? No. The copyright and licensing status of LLM-generated code is not well-defined'", "[doc]", "[Wine's Developer FAQ](https://gitlab.winehq.org/wine/wine/-/wikis/Developer-FAQ) (wiki commit 245e599, 14 Apr 2026)"),
  dp("Wine merge requests with LLM-written code were closed from May to July 2026: !10985 and !11256 by their own authors, !11051 by another account; !11256's description names Claude", "[doc]", "merge requests !10985, !11051 and !11256; [audit/2026-12-04-grading/02-windows-layer.md](audit/2026-12-04-grading/02-windows-layer.md) (error E1.1)"),
  dp("F7 Wine patch 0001 (kernelbase: a lowercase drive letter in `QueryFullProcessImageNameW`) was written by an AI session: its `From:` line is Claude", "[doc]", "[kit/wine/patches/0001](kit/wine/patches/0001-kernelbase-Accept-a-lowercase-drive-letter-in-QueryF.patch)")],
  "src: the Wine wiki clone, commit 245e599 (14 Apr 2026, Alexandre Julliard, 'Add notes about LLM-generated code', Developer-FAQ.md line 54, the quoted answer); the three merge requests through GitLab's API on 5 Dec (state, closed_by, description); their discussions need a sign-in and were not read. Corrected: the staged '!11051 and !11256 by the maintainers' is contradicted by the API: !11256 was closed by its own author, !11051 by another account (its role not read). Patch 0001's From line read in the repository. Split in three",
  marks=[mk("L13.10", "withdrawn", "Wine refuses LLM-written code, and 0001 was written by an AI session, so it cannot go as it is"),
         mk("C8.2", "partly replaced", "0001 fixes a real bug but cannot go upstream as written: Wine refuses LLM-written code"),
         mk("C13.3", "partly replaced", "the send step: Wine refuses LLM-written code; the plain bug report (B13.6) stands")])
# --- link 15
fold(D, "GRD7", 15, "D", {"fact": "The DirectX 12 probe of 2 Dec 2026 created a reserved buffer and a reserved texture (`CreateReservedResource`) and never called `UpdateTileMappings`, `CopyTileMappings` or `GetResourceTiling`", "label": "[doc]", "source": "[kit/wine/tools/d3d12probe/f7d3d12probe.c](kit/wine/tools/d3d12probe/f7d3d12probe.c)"},
  "repo: git show f5319b4^:kit/wine/tools/d3d12probe/f7d3d12probe.c lines 598-618 (CreateReservedResource), and no call of the three in the file at f5319b4^, read 5 Dec")
fold(D, "TD1", 15, "D", {"fact": "From 5 Dec 2026 the DirectX 12 probe's tile test, on a device made as the container configures it, maps one 64 KB tile of a reserved buffer and one of a reserved RGBA8 texture to a 64 KB heap each (`CreateHeap`, `UpdateTileMappings`), leaves the tile beside each unmapped, copies a known pattern over both, reads both back and checks that the mapped tile holds the pattern and the unmapped one reads zeros (tier 2's rule); then maps the buffer's second tile to the first one's page and checks it reads the same data (aliasing). Every GPU wait gives up after 5 s. Its summary prints 'Tile mapping: works', 'FAILS at' a step, or 'FAILS' with the wrong reads; 'aliasing FAILS' is a note; `kit/wine/ENHANCED.md` step 2 makes 'Tile mapping: works' the tiled must line. No run is recorded", "label": "[doc] (the kit's code)", "source": "[f7d3d12probe.c](kit/wine/tools/d3d12probe/f7d3d12probe.c), `tile_test` and the summary; [ENHANCED.md](kit/wine/ENHANCED.md), step 2; `chain verify` V15"},
  "repo: f7d3d12probe.c tile_test (line 948), CreateHeap (989-991), UpdateTileMappings (1023), the 5000 ms waits (799, 820, 921), the summary (1612-1617); ENHANCED.md step 2 and line 52, read 5 Dec; commit f5319b4",
  marks=[mk("C15.5", "refined", "the tiled must line is now 'Tile mapping: works'"),
         mk("O12.1", "refined", "the tiled must line is now the tile test's 'Tile mapping: works'")])
fold(D, "BWD1", 15, "D", {"fact": "The DirectX 12 probe's version 2 (5 Dec 2026) runs `WaveActiveSum`, `WavePrefixSum`, `WaveActiveBallot` (four words, lanes 0–127) and `WaveReadLaneAt` with the whole wave and in a branch two lanes in three take; 64 groups of 256 threads, three dispatches an arm, 49,152 thread records; arms: shader model 6.0 with no wave size (the driver's choice), `WaveSize(64)` and `WaveSize(128)` on 6.6. Every value is recomputed on the CPU; waves not packed as lanes 0..n-1 are counted apart", "label": "[doc]", "source": "[The probe's README](kit/wine/tools/d3d12probe/README.md), \"The wave check\"; `wavecheck.hlsl`, `f7d3d12probe.c`"},
  "repo: kit/wine/tools/d3d12probe/README.md 'The wave check', wavecheck.hlsl and f7d3d12probe.c, read 5 Dec (64 x 256 x 3 = 49,152)")
# --- link 16: none (GRD1 held)
# --- link 18
foldp(D, "RD11", 18, [
  dp("Banana Native F7 build 4's pipeline warm-up finished on the Fold 7: `prewarm: 3286 of 3476 pipeline keys in 4.7 s` at the title screen on 3 Dec 2026 (warm-up log line 501), and in 3.5 s at run A's start on 4 Dec (run A log line 460)", "[F7]", f"{W} line 501; {A} line 460"),
  dp("No `took … ms (prewarm)` slow-compile line appears in the Fold 7's Ocarina warm-up log of 3 Dec 2026 or in runs A and E of 4 Dec", "[F7]", f"{W}; {A}; {E}")],
  "repo: warm-up log line 501 and run A log line 460 (both '3286 of 3476 pipeline keys', 4.7 s and 3.5 s); a search of W, A and E for '(prewarm)' slow lines: none, 5 Dec. Split in two (judge one_fact fail); the judge's 'cannot tell' on absence answered by the search",
  marks=[mk("D18.32", "partly replaced", "the warm-up finished on 3 Dec (4.7 s) and in run A (3.5 s)")])
foldp(D, "RD42", 18, [
  dp("In Banana Native (the v0.3.54 source; the F7 build is built on it) a game page's Share log sends only that game's newest log (`home_this_game_s_newest_log`)", "[doc]; [F7] (seen on the owner's phone)", "owner's terminal (chat, 4 Dec); Banana Native v0.3.54, `MainActivity`"),
  dp("On the Fold 7 Banana Native F7's older logs can be listed and copied over adb from `/sdcard/Android/data/dev.nxnative.android.f7/files/logs/` (`adb shell ls`, `adb pull`)", "[F7]", "owner's terminal (chat, 4 Dec); Banana Native v0.3.54, `LogProvider`")],
  "src: Banana Native v0.3.54 (git.eden-emu.dev, tag v0.3.54): LogProvider reads <external files>/logs; MainActivity's Share log is 'home_this_game_s_newest_log'; the owner's adb listing: report only (chat). Split in two (judge one_fact fail)")
fold(D, "HAD1", 18, "D", {"fact": "At the start of the Fold 7's 1 Dec 2026 23:30 Ocarina session Banana Native read a pipeline cache of 66,505,497 bytes (66.5 MB) whose stamp listed 2,106 shaders", "label": "[F7]", "source": f"{L1} line 361"},
  "repo: the 1 Dec 23:30 log line 361, read 5 Dec")
fold(D, "HAD2", 18, "D", {"fact": "By frame 300 of the Fold 7's 1 Dec 2026 23:30 Ocarina session Banana Native had made 1,670 pipelines (1,271 graphics and 399 compute) in 3,571 ms of creation time", "label": "[F7]", "source": f"{L1} line 581"},
  f"repo: the 1 Dec 23:30 log line 581, read 5 Dec; {LBL}")
fold(D, "HAD3", 18, "D", {"fact": "About 18.5 s into the Fold 7's 1 Dec 2026 23:30 Ocarina session the game's movie was decoded by the phone's hardware AV1 decoder, `c2.qti.av1.decoder`, at 1920x1080", "label": "[F7]", "source": f"{L1} line 529"},
  "repo: the 1 Dec 23:30 log line 529 ('[movie] AV1: c2.qti.av1.decoder (hardware) decoding 1920x1080'), after frame 192 at 18.50 s. Judge faithful fail answered: 'opening movie' became 'the game's movie, about 18.5 s in'")
fold(D, "HAD4", 18, "D", {"fact": "In the Fold 7's 1 Dec 2026 23:30 Ocarina session the phone's gyroscope fed the game 233 samples a second (longest gap 4.3 ms)", "label": "[F7]", "source": f"{L1} line 439"},
  "repo: the 1 Dec 23:30 log line 439")
fold(D, "HAD7", 18, "D", {"fact": "After a surface rotation change in the Fold 7's 1 Dec 2026 23:30 Ocarina session (the phone unfolded) the game's swapchain was 2184x1968, the inner screen, at 120.05 Hz", "label": "[F7]", "source": f"{L1} line 1478"},
  "repo: the 1 Dec 23:30 log lines 1476-1478 ('surface rotation 0x1 -> 0x4: new swapchain'; 'swapchain 2184x1968 ... refresh 120.05 Hz'). Judge 'cannot tell' on the unfold answered: 2184x1968 is the inner screen's size; D5.7 records the unfolding")
fold(D, "HAD10", 18, "D", {"fact": "In run A (4 Dec 2026) the Fold 7's taskbar came up briefly over Ocarina once, about 23 minutes after the start", "label": "[F7]", "source": f"{NA}, \"Times (local)\""},
  "report only: run A's notes (the owner's note)")
fold(D, "BWD2", 18, "D", {"fact": "Banana Native F7 patch 0016 (5 Dec 2026; always on, logging only) ends every five-second pace line with `battery N % <status>, <plug>, current_now <raw>, <mV> mV, <°C> C`, read from the launcher every 2 s while the game is on screen, overlay or not; `(N s old)` when stale", "label": "[doc]", "source": "`banana/patches/0016-…`; [banana/README.md](banana/README.md), the 0016 row"},
  "repo: banana/patches/0016-Banana-Native-F7-the-battery-on-the-five-second-pace.patch and banana/README.md's 0016 row, read 5 Dec")
fold(D, "GRD2", 18, "D", {"fact": "Neither `refs/builds/banana-f7` nor `refs/builds/gamenative-f7` holds a COPYING, NOTICE or source file: only the APKs (or their parts), SHA256SUMS and build notes", "label": "[doc]", "source": "[.github/workflows/banana-native-f7.yml](.github/workflows/banana-native-f7.yml) (the hand-over step)"},
  "repo: git ls-tree of both refs fetched read-only on 5 Dec: banana-f7 (5 Dec 15:46) SHA256SUMS, apk-compare.txt, the APK, build-info.txt, pack-fit; gamenative-f7 (3 Dec) two APK parts and SHA256SUMS; no COPYING, NOTICE or source")

# ================= LOGIC =================
fold(L, "RL1", 5, "L", {"from": "RD1, RD3, RD8, RD9, GRD5", "therefore": "Samsung's clock cuts on the Fold 7 begin inside thermal status 0: the CPU caps step down from headroom 0.73 to 0.78 and the GPU cap falls to 832–967 MHz by 0.80 in Link's house, but on run E's porch they stayed at the top at 0.83–0.94 (GPU 1,200 on 73 of 89 lines, the top CPU pair on 59): the scene's load moves them too"},
  "follows from RD8, RD9 and GRD5 (timeline.tsv, recomputed); as corrected 5 Dec")
fold(L, "RL3", 5, "L", {"from": "RD19, RD26, RD17, RD35", "therefore": "The Fold 7's skin value follows the chip's load within seconds: +0.13 headroom (about 4 °C) 10 s after Ocarina's save loaded in run A, and 42 to 36 °C within 3 minutes of stopping. A start at 0.70 buys 10–35 s under this game's load (status 1 at +10 s, 2 at +35 s), and a fast READY after stopping does not mean the whole body is cool (RD17)"},
  "follows from RD19 (0.71 to 0.84 in 10 s) and RD26 (42 to 36 in 3 min)")
fold(L, "RL4", 5, "L", {"from": "RD21, RD31, RD30, RD29", "therefore": "In Link's house at a 30 cap the cooler turned status 3 and 22 fps (run A, bare) into status 0 and 29–30 fps (run E). That part of run E came before the AC minutes; but its start was cooler (0.60 against 0.70) and its mount slid three times, so the gain is not the cooler's alone"},
  "follows from RD21 and RD31; the confounds from RD29 and RD30 (the mount slid at 3:14, 3:15, 3:21, inside the house minutes)")
fold(L, "RL6", 5, "L", {"from": "RD12, RD14, RD15, RD16", "therefore": "A wall charger at about 16.5 W warmed the Fold 7's battery only to 33.6–34.1 °C, and about 13 minutes unplugged with the screen off brought it within 5 °C of the room (25.2 against 20.6 °C). About 17 minutes after unplugging the phone read headroom 0.47 (skin 29.1 °C), about 7 °C below the 0.70 start mark (36 °C)"},
  "follows from RD12, RD14, RD15 (figures as corrected in those lines: 33.6-34.1 °C, about 17 min)")
fold(L, "RL7", 5, "L", {"from": "RD7, RD24, RD37, RD5", "therefore": "Memory runs short in both play runs on the Fold 7: about 5 GiB of the game goes to compressed swap and MemAvailable falls to 0.9–1.1 GiB; 4.7 GiB was in swap minutes after a restart. Compressing memory is CPU work beside the game [inferred]"},
  "follows from RD24 and RD37; the staged '3 Dec warm-up's low was 2,671 MiB' is left out (not checked)")
fold(L, "RL8", 5, "L", {"from": "RD23, RD10, RD31", "therefore": "Build 4's GPU clock floor, which follows the frame, sits at 100 % in every play window, because the span it judges (recording start to GPU end, 46–54 ms in the cooled house) includes the CPU's recording; only at the title screen does it drop to 0"},
  "follows from RD23 and RD31 (span 46.0-54.2 ms)")
fold(L, "RL9", 5, "L", {"from": "RD33, RD34, RD28", "therefore": "The cooler in Intelligent mode chilled the Fold 7's battery under it to 15–19 °C, up to about 5.5 °C below the room (20.6 °C), with no water on the glass. A colder mode or a humid room moves that toward the dew point [inferred]"},
  "follows from RD33 and RD34 (15 °C against 20.6)")
fold(L, "GRL2", 5, "L", {"from": "GRD6, D5.9, D5.10", "therefore": "From the overlay's whole percents on the Fold 7's rated 17.1 Wh: run A's title screen drew about 2–4 W (D5.10 estimates 1.6–2.1 W for menus); run A's play, at status 3 from minute 13.6 (headroom 0.98 or more on 93 % of its status-3 lines, up to 1.03), about 5.5–7 W, from 45 % to 28 % over about 27 minutes; run E with the cooler about 8.5 W (8.1–8.9). Held at status 3, the bare open phone shed about as much as it drew, about 6 W at a skin near 45 °C, not D5.9's 3.5 W, and neither run came near the proof plan's 2.5 and 3.5 W targets in play [inferred from GRD6; the gauge's own error and the real capacity add perhaps ±10 %]"},
  "follows from GRD6: 17 points ±2 of 17.1 Wh over 27.2 min = 5.7-7.1 W; 22 points over 26.6 min = 8.5 W; title 3 ±1 points over 9.9 min = 2.1-4.1 W. Softened: the staged 'cannot be met by any setting that renders the game' is more than two runs show",
  marks=[mk("D5.9", "partly replaced", "the bare open phone held at status 3 shed about 6 W"),
         mk("D5.10", "partly replaced", "run A's title screen drew about 2–4 W, its play 5.5–7 W"),
         mk("D5.52", "partly replaced", "neither run came near the 2.5 and 3.5 W targets in play"),
         mk("L5.4", "partly replaced", "measured: about 6 W shed at status 3, about 6 W drawn in play")])
fold(L, "GRL3", 5, "L", {"from": "GRD5, GRD4, C5.13 (replaced)", "therefore": "The Fold 7's clock caps for Banana Native follow the app's load against its frame target as well as heat: in run E, at status 2 and missing its 20 target on the porch, every cap was at its top, and at status 0 too while it missed it; at status 0 in Link's house, near its 30 target, the caps were lower (GPU 900, CPU 2,400 / 2,438 MHz); in run A at status 3 they were low (1,996 / 1,958). A governor fed by the app's performance hints (the pace line reports an ADPF present period) fits; a skin-step table or a fixed policy does not [inferred; mechanism open]"},
  "follows from GRD5 and GRD4; the ADPF line read in run E log line 12958; replaces C5.13's 'policy' (CPC1 carries the mark)",
  marks=[mk("L5.20", "partly replaced", "the 1,996 / 1,958 pair is no ceiling for the app: the caps follow its load as well as heat"),
         mk("L7.22", "partly replaced", "the status-0 ceiling is not a fixed policy: the caps rose to the top when the app missed its target")])
fold(L, "GRL6", 5, "L", {"from": "RD25, D5.18, RD19", "therefore": "The Fold 7's SKIN value tracks the chip within seconds (42.0 °C against the chip's 43.0 at the end of run A; +4 °C in the 10 s after a save loaded), so it is an estimate from internal sensors, not the surface: headroom at the start measures recent load more than heat stored in the body; the battery rule partly makes up for it [inferred]"},
  "follows from RD25 (the after-run-A dump; GRD12 held as it) and RD19")
fold(L, "BWL2", 5, "L", {"from": "D11.10, D11.49, L5.26, BWD2, BWD3", "therefore": "The pace line's GPU cap shows every limit at once (D11.10). With the battery beside it, a cut can be read against the current as well as the heat: cuts that come with a high current and a still headroom point at the battery current limits that the S25 trees tie to the GPU's cooling device (D11.49); cuts that come with a rising headroom fit L5.26's heat-manager reading. The current rises with the clock, so only what changes across each cut is read, not a correlation over the session"},
  "follows from BWD2 and BWD3 with D11.10 and D11.49; staged text as is")
fold(L, "RL5", 11, "L", {"from": "RD22, RD32, GRD4", "therefore": "The village view on the Fold 7 is limited by work, not heat: in run E at status 0 with every cap at its top it still ran 12 fps, an 84 ms frame. The GPU was busy 48.6 ms of it; the host's frame, the replay thread's recording, took 84 ms: 43 ms of its own CPU work and 41 ms waiting for the encoder thread, which ran 61 ms a frame on a core of its own. So the host, not the GPU, set the frame (RL11). Run A's GPU time on the porch fell less than its clock rose: 81.4 ms at 660 MHz, 75.2 at 734, 64.5 at 900 (medians at each clock); scaled by the clock alone to 1,200 MHz those give 44.8–48.3 ms against the cool run's 48.6, so the clock explains most of the GPU's time a frame, not all: its cycles a frame (time × clock) rose from about 54 million at 660 MHz to 58 million at 900 and 1,200"},
  "recomputed from timeline.tsv on 5 Dec (run A porch per clock: 660 x77 81.4, 734 x95 75.2, 900 x6 64.45; run E 48.6 at 1,200). Rewritten without the staged link to another staged folder's line",
  marks=[mk("L11.3", "partly replaced", "measured on the cool porch: 48.6 ms at 1,200 MHz, over the 38–45 forecast, and the host, not the GPU, set the frame at 12 fps")])
fold(L, "RL11", 11, "L", {"from": "RD21, RD22, RD31, RD32, RD20", "therefore": "On the porch the host sets the frame, hot or cool: the replay's recording was 82 ms at status 3 with CPU caps mostly at 1.7–2.0 GHz (161 of 191 lines) and 84 ms at status 0 with every cap at the top, about the frame each time (12.2 and 11.95 fps), so higher CPU caps did not shorten it; the GPU's 48.6 ms at 1,200 MHz alone would allow about 20 fps [inferred]. Half the recording is a wait for the encoder (39–41 ms), whose thread runs 58–61 ms a frame, more than half of it in pass calls (1,822–1,869 a frame; 909–933 render passes). In Link's house the split is smaller (a wait of 8–11 ms, an encoder of 17–22 ms), and on a cool phone the recording (35 ms) and the GPU (27 ms) are close. Taking the wait off the replay's path ([the build-3 study](banana/research/2026-12-02-build3/README.md), section 20) would leave the encoder's 61 ms as the porch's limit, about 16 fps [inferred]"},
  "follows from RD20-RD22, RD31, RD32 (timeline.tsv: 161 of 191 porch lines at 1,785-1,996 MHz policy 0); the build-3 study's section 20 read. Left out the staged 'log condition is met by run A' clause (not checked against the study)",
  marks=[mk("L5.25", "partly replaced", "on the porch at status 0 with the CPU caps at the top the host's frame was 84 ms, 12 fps, not the Odin 3's 20–24")])
fold(L, "GRL4", 11, "L", {"from": "GRD4, D6.33", "therefore": "In dense views on the Fold 7 the frame is set by CPU-side recording in Qualcomm's driver (about 1,800 render-pass begins and ends a frame), not by GPU time or heat: fewer passes is the lever, and Keep cave walls' occlusion split makes most of them. Shorter draw distance helps only as far as it removes passes [inferred]"},
  "follows from GRD4 and D6.33 (its 75-90 % fewer passes with Keep cave walls off); staged text as is")
fold(L, "GRL5", 15, "L", {"from": "GRD7, C15.1", "therefore": "The 2 Dec probe shows that Turnip accepts reserved resources, not that tiles bind or that unmapped tiles read zero"},
  "follows from GRD7",
  marks=[mk("C15.1", "partly replaced", "'tiled resources' means reserved resources created; no tile was mapped"),
         mk("L14.18", "partly replaced", "Turnip's tiled resources were created, not shown to work")])
fold(L, "BWL1", 15, "L", {"from": "D15.16, D15.17, S15.5, BWD1", "therefore": "The question of 128-wide waves moves ahead of Enhanced's first start: the driver probes already planned (V30, V30 with the switch, System) now say whether wave results are right on each. A fail on V30 that is gone with the switch and on System makes S15.5 a must for Enhanced; a pass shows only that these four operations are right, not every shader a game has, so O12.3 stays"},
  "follows from BWD1 with D15.16, D15.17 and S15.5; staged text as is")
fold(L, "GRL1", 16, "L", {"from": "D16.38", "therefore": "A session that signs the APK now on the hand-over ref (`refs/builds/gamenative-f7`, GameNative-F7-c0115b2) for route B gets no patch 0005, the one route B needs: rebuild with all six patches (0001–0006) before signing"},
  "follows from D16.38 (GRD1 is held as it); kit/gamenative/patches holds 0001-0006")
fold(L, "RL10", 18, "L", {"from": "RD11", "therefore": "The warm-up is done on this install: its compiles were not a heat source in runs A and E"},
  "follows from RD11")

# ================= CONCLUSIONS =================
fold(C, "CPC1", 5, "C", {"from": "CPD1, GRD5, GRL3, C5.7, RD1", "conclusion": "The start check, before every session: thermal 0, headroom 0.70 or less and the battery at 35 °C or less, and, with the game closed, every CPU cluster at 85 % of its top clock or more and the GPU cap at its top. With the game open no CPU pair and no GPU cap says heat or no heat: in run E the caps sat low in Link's house at status 0 and at their top on the porch at status 2", "status": "Holds for the code; the 0.70 and 35 °C marks still wait on rested values (RO3), and what drives the caps is open (GRO1)"},
  "follows from CPD1 (the kit's code) and GRD5; status re-pointed from O9.1 (answered here by RD1) to RO3, and from 'the grading's P1a or P1b' to GRO1",
  marks=[mk("C5.13", "replaced", "the caps follow the app's load as well as heat (GRL3): no fixed 2.0 GHz ceiling at status 0"),
         mk("C5.7", "partly replaced", "no CPU first number is a test with the game open; the CPU and GPU caps are checked with the game closed")])
fold(C, "RC1", 5, "C", {"from": "RL3, RL6, RD17, CPC1", "conclusion": "Keep CPC1's start check as 'cool enough'. For a paired comparison start both arms from the same state, read at the title screen after it settles, not at idle", "status": "Holds"},
  "follows from RL3 and RD17; restated on CPC1's check rather than its own copy of the marks")
fold(C, "RC2", 5, "C", {"from": "RL4, RL9", "conclusion": "Use the cooler for play, in Intelligent mode, on a firmer mount: in run E it held Link's house at 29–30 fps at status 0 from a cool start, with no water on the glass", "status": "Holds for one run, confounded by a cooler start and a slipping mount; the clean repeat is open (RO2)"},
  "follows from RL4 and RL9")
fold(C, "RC3", 5, "C", {"from": "RL5, RL11, GRL4", "conclusion": "The village view at Draw distance Auto cannot hold 20 fps on build 4 however cool the phone is. The next lever is less work a frame on the host: fewer render passes (Keep cave walls off first, as its occlusion split makes most of them; then Draw distance) and the encoder wait (the build-3 study's section 20); then the GPU's (shadows). Not more cooling", "status": "Holds for build 4 on the system driver, from one spot in two runs (A hot, E cool); the cuts are untested (RO1)"},
  "follows from RL5, RL11 and GRL4 (Keep cave walls added, as the grading asks)",
  marks=[mk("C5.4", "partly replaced", "30 in light rooms held only with the cooler; 20 outdoors fails at Draw distance Auto however cool"),
         mk("C11.6", "partly replaced", "dense views ran 12 fps at 1,200 MHz, set by the host, not 20")])
fold(C, "RC5", 5, "C", {"from": "RL7", "conclusion": "What memory pressure costs on this phone, in heat or in stalls, is unmeasured: note MemAvailable and swap at the start of every run, and test RAM Plus off (RO6)", "status": "Open (RO6)"},
  "follows from RL7; reworded from 'treat memory as a possible heat source', which the runs do not show")

# ================= OPEN ITEMS =================
fold(O, "RO1", 9, "O", {"the missing data": "Run C: the village view with less work a frame",
  "how to get it": f"Porch facing the village, cap 20, the cooler in Intelligent mode on a firm mount, AC off. Arm 1, in the in-game panel: Draw distance Short, Fog at the cut Light, Shadow range Medium; Extra environment `DM_VK_GPU_FLOOR=0`. Arm 2, at the same spot: Keep cave walls off. 20 minutes each; read fps, draws, GPU ms and the host's cost (the replay's recording, its encoder drain, the encoder thread's time on a core: the columns of [make_timeline.py]({INB}/make_timeline.py)) from the pace and pace cost lines. Then one step shorter if 20 is not held",
  "needs": "phone, cooler, cool start",
  "we expect": "Arm 1: GPU 48.6 ms falls to about 25–30 ms [inferred: Draw distance 100 cut GPU time 41 % in Hyrule Field on an Adreno 840 phone, other hardware]. The host decides 20 fps: the replay's recording (84 ms) and the encoder thread (61 ms) must each fall under 50 ms; on a straight line through the cool house and porch rows that needs about 1,700 draws or fewer, some 45 % fewer than now, and a 30–40 % cut gives about 16–19 fps however far the GPU falls [inferred: two views, a straight line]. Arm 2: about 18–20 fps, from the encoder's pass calls (D6.33: 75–90 % fewer passes) [inferred]",
  "it decides": "RC3, GRL4: whether outdoor 20 fps is reachable at all, with which cut, and whether Keep cave walls off is the lever"},
  "staged RO1 plus the arm with Keep cave walls off and its forecast (the grading of 4 Dec, file 01, item 3: 'about 18-20 fps'); the Adreno 840 figure labelled as other hardware")
fold(O, "RO2", 9, "O", {"the missing data": "A clean cooler A/B",
  "how to get it": "Run A again and run E again, the same night, each from the same rested start (title-screen headroom about 0.50 after it settles), AC off, the cooler firmly mounted, house 12 min then porch 15 min",
  "needs": "phone, cooler, two cool starts",
  "we expect": "House: bare reaches status 2 to 3 within minutes, cooled holds 30 at status 0; the porch about 12 fps in both arms (RL11). The difference in the house is the cooler alone [inferred from RL4]",
  "it decides": "RC2 without the AC and mount confounds"},
  "staged RO2; the porch's 12 fps in both arms added from RL11",
  marks=[mk("O9.8", "refined", "run E was its first cooler run, confounded; RO2 is the clean A/B")])
fold(O, "RO3", 9, "O", {"the missing data": "The Fold 7's fully rested values",
  "how to get it": "The overnight loop (heat check, `dumpsys thermalservice`, `dumpsys battery` every 15 min), screen off, unplugged, defaults left on; read again in the morning",
  "needs": "Chromebook, adb, a night",
  "we expect": "Skin 27–29 °C, headroom 0.40–0.47, battery within 2–4 °C of the room [inferred: RD15 after about 17 minutes]",
  "it decides": "CPC1, RC1: whether 0.70 and 35 °C are the right start marks, or a lower 'rested' mark is needed for paired runs"},
  "staged RO3; It decides names CPC1 and RC1 (the start check)")
fold(O, "RO4", 9, "O", {"the missing data": "What the GPU clock floor costs on build 4 (run B)",
  "how to get it": "Link's house, cap 30, cooler on, `DM_VK_GPU_FLOOR=0` (the floor to the governor) against no line, 10 minutes each, same start",
  "needs": "phone, cooler",
  "we expect": "Same fps; a lower first `GPU MHz` number and a gentler headroom slope with 0 [inferred: upstream issue #683, 832 against 342–443 MHz at the same 30.1 fps on a REDMAGIC Astra, Turnip Gen8 V39, Xenoblade Chronicles X, [8E]]",
  "it decides": "C5.2, RL8: whether `DM_VK_GPU_FLOOR=0` joins the cool profile"},
  "staged RO4; the missing data names RD23",
  marks=[mk("O9.5", "refined", "the floor that follows the frame sits at 100 % in play (RD23), so run B compares no floor (DM_VK_GPU_FLOOR=0) with it")])
fold(O, "RO5", 9, "O", {"the missing data": "Charging while playing (run G)",
  "how to get it": "Link's house with the cooler, three arms: unplugged; plugged with Battery protection 80 % holding (battery above 80 %); plugged and charging. `dumpsys battery` every 5 min",
  "needs": "phone, charger, cooler",
  "we expect": "Charging adds heat in the half that holds the chip [inferred]; at 80 % holding, little",
  "it decides": "C5.1: whether playing plugged in is ever acceptable"},
  "staged RO5; It decides names C5.1 (measure unplugged)")
fold(O, "RO6", 9, "O", {"the missing data": "What memory pressure costs on the Fold 7",
  "how to get it": "Note MemAvailable and swap at each start. Then one A/B: RAM Plus at its default against off (Settings › Device care › Memory › RAM Plus, restart), Link's house, same start",
  "needs": "phone",
  "we expect": "Less swap traffic and slightly less CPU time on the replay and encoder threads (the timeline's replay_cpu_ms and encoder_cpu_ms) with RAM Plus off, or memory kills [inferred: Android notes that less swap brings kills sooner]; the replay thread's wait should not change [inferred]",
  "it decides": "RC5, C10.5"},
  "staged RO6 without its pointer to a line of another staged folder")
fold(O, "RO7", 9, "O", {"the missing data": "Two kit fixes found in the 4 Dec runs, still open: `heat log` counts Link's house (about 1,025 draws) as an open scene against 20 fps, and `bench` reads watts from `current_now`, which adb cannot read on this phone (RD6)",
  "how to get it": "A session with the repository: in `heatlog.py` set the open-scene mark above Link's house (HEAVY_DRAWS is 1,000); in `bench.py` read the current from `dumpsys battery` (`current now`)",
  "needs": "a session with the repository",
  "we expect": "The house windows of runs A and E then count as light scenes, and `bench` reports watts on this phone; no other verdict of runs A and E changes [inferred]",
  "it decides": "C7.6, D5.52: trust in the kit's verdicts and its watts"},
  "repo: kit/f7kit/heatlog.py HEAVY_DRAWS = 1000 and bench.py still reading sysfs current_now, 5 Dec; the done parts of the staged item (pwrlevel reads, the swap line, the pace cost line, the floor line) are in the kit and left out")
fold(O, "RO8", 9, "O", {"the missing data": "Humidity, and the cooler's coldest safe mode",
  "how to get it": "A thermometer-hygrometer logging during runs; a dry run of each mode on a plate, off the phone",
  "needs": "a hygrometer",
  "we expect": "Intelligent stays dry below about 60 % humidity at 21 °C [inferred: RL9]",
  "it decides": "S5.1, RL9: the cooler's mode advice"},
  "staged RO8")
fold(O, "GRO1", 9, "O", {"the missing data": "Who moves the Fold 7's clock caps for Banana Native (heat, the app's performance hints, or both), and where the encoder thread runs",
  "how to get it": "One Perfetto trace during Ocarina play: `power/cpu_frequency_limits`, `power/cpu_frequency`, `sched/sched_switch`, `power/gpu_frequency`; and `dumpsys performance_hint` during play",
  "needs": "phone, adb",
  "we expect": "The caps move with the app's reported work as well as with heat, not with skin steps alone [inferred from GRD5, GRL3]; no basis yet for where the encoder thread runs",
  "it decides": "CPC1, GRL3: what drives the caps, and the start check's CPU rule"},
  "staged GRO1; its expectation moved from How to get it into We expect")
fold(O, "GRO2", 9, "O", {"the missing data": "The energy of the 3–4 Dec runs at finer grain",
  "how to get it": "`adb shell dumpsys batterystats --history`, before its buffer rolls over; from then on, the charge counter polled every 30 s",
  "needs": "phone, adb",
  "we expect": "If the buffer still reaches 4 Dec: about 6 W in run A's play and about 8.5 W in run E, as GRL2 estimates from the whole percents [inferred]; if it has rolled over, only later runs can be measured",
  "it decides": "GRL2, D5.9, D5.10: a measured figure for the phone's draw"},
  "staged GRO2 with a We expect written for it")
fold(O, "RO9", 11, "O", {"the missing data": "Does `thermal_pwrlevel` rise as the GPU cap falls on this phone?",
  "how to get it": "During or right after a warm Banana Native session (status 2 or more), unplugged, over wireless debugging: `python3 kit/f7.py heat check`, and in the game's log (Share log) the five-second line of the same minute; or `f7 bench` beside the game, whose samples carry the level. Compare the level with the line's second `GPU MHz` number",
  "needs": "phone, adb, a warm session",
  "we expect": "The level of that number in the 15-step table: 1,200 MHz 0, 1,050 2, 967 3, 900 4, 734 6, 660 7, 607 8, 160 14 [doc: in Samsung's Galaxy S25+ source `thermal_pwrlevel` prints the level of the stricter heat cap, the one `max_gpuclk` prints as a clock (D11.10); [8E] [report]: a Galaxy S25 Edge read `thermal_pwrlevel` 11 with `max_clock_mhz` 461 (report 12, W8-2)]. So far it has read 0 once (RD4), two minutes before windows that show the cap at 1,200: it fits, but tests nothing",
  "it decides": "B11.1, C11.5: whether `heat check`'s GPU rule and `bench`'s GPU level columns can be trusted on this phone, and with them a GPU heat signal for GameNative and Dolphin; if the level stays 0 under a cut cap, `heat check` must stop calling 0 the top clock"},
  "staged RO9; It decides names B11.1 and C11.5")
fold(O, "BWO2", 11, "O", {"the missing data": "Whether the GPU cap's cuts on this phone follow the heat or the battery current",
  "how to get it": "One logged, cool, unplugged session on the first F7 build with patch 0016, then `f7 heat log`",
  "needs": "the build from the workflow; a cool start (run A can be it: 0016 changes no rendering)",
  "we expect": "Mostly heat-like cuts, as the CPU caps follow the temperature (L5.26) [inferred]; current-like cuts, if any, at load spikes on a low or cold battery",
  "it decides": "L5.26 for the GPU, D11.49's relevance on the Fold 7"},
  "staged BWO2 as is")
fold(O, "BWO1", 15, "O", {"the missing data": "Whether wave operations are right on V30 at its own wave width, at 64 and at 128, and on System",
  "how to get it": "The probe (version 2, the workflow's artifact) in the driver runs of `kit/wine/ENHANCED.md` step 2, item 5: V30, V30 with `FD_DEV_FEATURES=supports_double_threadsize=0`, System; read the Wave check lines",
  "needs": "the phone; heat does not void it",
  "we expect": "V30's own width unknown (it offers lanes 64–128); at 128, at least the branch cases may fail, as Banners' failing tests on an AYANEO Pocket FIT Elite [8E] were subgroup and reconvergence tests [inferred, low confidence: the four operations here are simpler than conformance tests]; right at 64 and on System",
  "it decides": "S15.5 (keep the switch for Enhanced or not), BWL1"},
  "staged BWO1; the device of Banners' tests named (D15.17)")

# ================= HELD =================
held("RD36", "GRD6", "the same drain of run E: GRD6 gives it from the overlay's timed readings (50 % to 28 % at minute 29.0); RD36's 24 % at 03:41 is the last overlay reading after play, and its '27 % in 34 min' mixes the title minutes in")
held("RL2", "GRL3", "the same reading of the 1,996 / 1,958 pair (no fixed ceiling for the app); GRL3 says it with the load")
held("RC4", "CPC1", "the same rule (judge the start by headroom with the game closed, not by the CPU pair); CPC1 is the kit's as of 5 Dec")
held("GRD1", "D16.38", "D16.38 already says c0115b2 (no 0005) took the place of 51f07a6 on refs/builds/gamenative-f7 on 3 Dec; ls-tree of the ref (5 Dec) agrees")
held("GRO3", "O12.1", "O12.1's probe runs now include the tile test (TD1, which refines O12.1): its 'Tile mapping' line on each driver answers GRO3; the build half is TD1")
held("HAD8", "D5.4", "D5.4 holds the 23:30 menus at 27.7–30.2 fps at status 4; their GPU time is D5.21's 'under 1.3 million cycles'")
held("HAD9", "RD18", "RD18's second part holds it (charged to 57 %, unplugged and restarted)")
held("SAD1", "D5.5", "D5.5 holds 285–305 ms of GPU busy at 160 MHz with the frame time matching")
held("SAD3", "D5.34", "D5.34 says the cool-down was unmeasured; RD26 now partly replaces it, so SAD3's fact is the chain's older one")
held("GRD12", "RD25", "the same dump after run A (skin 42.0 now against AP 43.0, cached 45.0 against 50.3, status 3); GRL6 rests on RD25")
held("RL2_", "x", "x"); HELD.pop()

# ================= HOLDS =================
hold("RD39", "unverifiable and out of scope: the owner's dumpsys package output for the cooler's companion app is not stored, and the app is not needed to run the cooler or the games")
hold("RD40", "unverifiable: the cooler's printed manual is known only from the owner's photos, which are not stored; S5.1's edit uses run E's notes instead (mode, charger, sheet)")
hold("RD43", "a missing-data line ('—' label) the tool does not take; its gaps are carried by RO3 (rested values), RO8 (humidity) and GRO2 (watts)")

# ================= EDITS =================
edit("L5.27", "from", "D5.51, D5.8, D5.9, D5.10, C5.13", "D5.51, D5.8, D5.9, D5.10, C5.13 (replaced), RL4, RL11", "C5.13 is replaced by CPC1; the cooler's measured effect is RL4 and RL11")
edit("L5.27", "therefore", "and none is known to lift the status-0 CPU ceiling (C5.13): at best it holds a 20 cap outdoors for longer (run E)", "and in run E it held Link's house at 29–30 fps at status 0 (RL4) but left the village view at 12 fps, which the host's work sets (RL11)", "run E measured the cooler; the status-0 ceiling is gone (C5.13 replaced)")
edit("C13.3", "from", "L13.10", "L13.10 (withdrawn)", "L13.10 is withdrawn by GRD3")
edit("B13.5", "rests on", "L13.10", "L13.10 (withdrawn), GRD3", "L13.10 is withdrawn by GRD3")
edit("B13.5", "status", "specified: the owner's call (O9.7); during the freeze from 4 Dec 2026 (D13.46), or after 12.0, about mid-January 2027", "rejected: Wine's Developer FAQ refuses LLM-written code (since 14 Apr 2026) and 0001 was written by an AI session (GRD3); B13.6, the plain bug report, stands. Reopen if the owner writes the fix or the rule changes", "GRD3")
edit("O9.7", "the missing data", "send patch 0001 to Wine (B13.5)", "file the plain bug report for patch 0001's bug (B13.6; B13.5 rejected, GRD3)", "B13.5 is rejected (GRD3)")
edit("O9.7", "how to get it", "Patch 0001 as C13.3: in Wine 12.0's code freeze (from Friday 4 Dec) with a description naming error 433 in Rockstar's launcher, or after 12.0 (about mid-January) (D13.46, D13.48)", "Patch 0001 cannot go to Wine as written (GRD3); the bug report as B13.6", "GRD3")
edit("C5.3", "status", "Provisional until O9.1.", "Holds: 0.80 is under the phone's own light line (40 °C, 0.83; RD1).", "O9.1 is answered by RD1")
edit("C5.3", "status", " The light and moderate lines are unread; the 2 Dec doctor's raw folder may already hold them (D10.11).", "", "RD1 read them")
edit("C5.7", "status", "0.70 and 35 °C still wait on the light and moderate lines and rested values (O9.1)", "the lines are read (RD1); 0.70 and 35 °C still wait on rested values (RO3)", "O9.1 is answered by RD1; the rested values are RO3")
edit("C5.6", "status", "Open: no run yet (O9.2).", "Open: run A ran on 4 Dec (RD19), and run E, with the cooler, before B and C (RO4, RO1).", "O9.2 is answered by RD19")
edit("C5.8", "status", "no log shows a finished warm-up yet. On 2 Dec", "the warm-up finished on 3 Dec and in run A, with no slow compile in runs A and E (RD11). On 2 Dec", "RD11")
edit("C5.9", "status", "no cool-start log yet (O9.2)", "runs A and E (4 Dec) are its cool-start logs: the floor sat at 100 % in play (RD23)", "O9.2 is answered by RD19; RD23")
edit("C5.10", "status", "Holds; the cool-down time is unmeasured (run J; O9.8)", "Holds; after run A the skin passed the check in 3.0 min (RD26), after run E at once (RD35); the full rest is RO3", "RD26, RD35")
edit("C5.12", "conclusion", "restart the phone (it empties the swap)", "restart the phone (the swap refills within minutes: RD7)", "RD7: 4,706 MiB in swap minutes after a restart")
edit("C5.12", "status", "Holds, from one warm start (2 Dec); no logged start has passed the whole check yet, and no log shows a finished warm-up (O9.2)", "Holds; run A followed it (RD18, RD11), and showed that a check at idle does not hold at the title screen (RD17)", "O9.2 is answered by RD19; RD11, RD17")
edit("C10.5", "status", "Provisional: no logged session began right after a restart,", "Provisional: run A began minutes after a restart with 4,706 MiB already in swap (RD7),", "RD7")
edit("S10.8", "effect", "Empties swap before the start (8,036 MiB in use at the 2 Dec start; the start check refuses over 4,000 MiB)", "Swap refills within minutes: 4,706 MiB at a check minutes after a restart on 4 Dec (RD7), 8,036 MiB at the 2 Dec start; the start check refuses over 4,000 MiB", "RD7")
edit("S10.8", "state", "untested: no logged session began right after a restart", "untested: run A began after one, with 4,706 MiB in swap (RD7); no A/B", "RD7")
edit("L5.22", "from", "D5.38, D5.40, D5.42, D5.14, D5.18", "D5.38, D5.40, D5.42, D5.14, D5.18, RD1", "RD1 is the phone's own table")
edit("L5.22", "therefore", "The light and moderate lines are still unread", "This phone's light and moderate lines, read on 3 Dec, are the S25 Ultra's (RD1)", "RD1")
edit("L5.9", "from", "D5.14, D5.18, D5.22", "D5.14, D5.18, D5.22, RD1", "RD1")
edit("L5.9", "therefore", "Both the scale and the table are borrowed, so the marks hold only until this phone's own thresholds and rested values are read", "This phone's own table, read on 3 Dec, is the same (RD1); its rested values are unread (RO3)", "RD1")
edit("L5.6", "from", "D5.14, D5.18, D5.3", "D5.14, D5.18, D5.3, RD1", "RD1")
edit("L5.6", "therefore", "On the S25 Ultra's table Samsung's", "On this phone's own table, the S25 Ultra's (RD1), Samsung's", "RD1")
edit("L5.6", "therefore", "Step at 0.80 until this phone's thresholds are read", "Step at 0.80", "RD1 read them")
edit("C18.6", "status", "Open: not built (B18.1); STATE item 11", "Open: not built (B18.1), while the public refs already carry F7 APKs with no source or notices (GRD2); STATE item 11", "GRD2")
edit("B11.1", "status", "idea: waits on O11.2, since f7 doctor found the GPU clock unreadable", "built in part (4 Dec): heat check, heat wait and bench read thermal_pwrlevel and max_pwrlevel (RD4); busy each second, gpu_clock_stats, thermal_time and ifpc_count are still an idea; whether the level follows the cap is RO9", "kit/f7kit/heat.py and bench.py read both levels since 4 Dec")
edit("S5.1", "where", "On its own ring plate on the bare back glass over the chip, case off; powered from its own 40 W or larger wall charger (not included); low mode first, then automatic or medium, never max in a humid room (condensation), never to pre-chill the phone", "On its own magnetic sheet on the camera-side back, case off; powered from its own 40 W charger; Intelligent mode, lights off (RD28); a colder mode only after RO8 (condensation); never to pre-chill the phone", "run E's set-up (RD28); the mode names from its notes")
edit("S5.1", "effect", "nothing is measured on a Fold 7, and clean gains elsewhere", "on this phone it turned status 3 and 22 fps into status 0 and 29–30 fps in Link's house (RL4), and clean gains elsewhere", "RL4")
edit("S5.1", "state", "untested: no logged session has used it; proof-plan run E, after run A (O9.8)", "in use: run E (4 Dec, RD31), its mount slid (RD30); the clean A/B is RO2", "RD31, RD30, RO2")
edit("S5.1", "from", "L5.4, L5.16, D5.31, D5.51, L5.27", "L5.4, L5.16, D5.31, D5.51, L5.27, RL4, RL9", "RL4, RL9")
edit("S18.16", "where", "the cooler's own ring plate on the bare back glass over the chip; powered from its own 40 W or larger wall charger; low mode first", "its own magnetic sheet on the camera-side back; its own 40 W charger; Intelligent mode (RD28)", "RD28")
edit("S18.16", "effect", "unmeasured on this phone (S5.1)", "measured once (S5.1, RL4)", "RL4")
edit("S18.16", "state", "untested: run E, after run A (O9.8)", "in use: run E (4 Dec, RD31)", "RD31")
edit("L5.17", "from", "D5.32, D5.34, D5.22, D5.43", "D5.32, D5.34, D5.22, D5.43, RD26, RL3", "RD26")
edit("L5.17", "therefore", "how fast it cools is unmeasured", "after run A its skin fell from 42 to 36 °C in 3 minutes, open, while the body cools more slowly (RD26, RL3)", "RD26")
edit("S18.12", "state", "untested: no warm-up has finished, and the 2 Dec log read HOT", "in use: the warm-up finished on 3 Dec and in run A (RD11)", "RD11")
edit("C7.1", "status", "A standing decision; unproven on the phone (O9.2).", "A standing decision. On 4 Dec 30 held in Link's house only with the cooler (RD31; bare, 21.9 fps at status 3: RD21), and the village view ran about 12 fps at the 20 cap hot or cool (RD22, RD32), so 20 before open areas fails at Draw distance Auto (RC3).", "O9.2 is answered by RD19; the runs' results")
edit("C7.1", "status", " The one status-0 start so far (2 Dec, warm, on the cable) scales by GPU clock to about 30 in light views and 20 in dense ones [inferred] (L11.3), as this expects, but it is not a measurement.", "", "measured now (RD31, RD32)")
edit("C6.4", "status", "Run A (O9.2) is still its first real test.", "Runs A and E (4 Dec, RD19, RD31) ran it from cool starts, with nothing on the picture; the flicker A/B (O9.3) is its first test of the picture.", "O9.2 is answered by RD19")
edit("C6.4", "status", "the phone's own light and moderate lines (O9.1) decide which is right", "the phone's own lines (RD1: light 0.83, moderate 0.90) put 0.80 under the light line and 0.85 above it", "O9.1 is answered by RD1")
edit("C10.10", "status", "Open: O10.1, O9.1", "Open: O10.1 (O9.1's thresholds answered: RD1)", "O9.1 is answered by RD1")

TEXTCOL = {"D": "fact", "L": "therefore", "C": "conclusion", "O": "the missing data"}
for d in D + L + C + O:
    if d.get("marks"):
        part = (d.get("parts") or [d])[0]
        col = TEXTCOL[part["kind"]]
        if not part["cells"][col].rstrip().endswith("."):
            part["cells"][col] = part["cells"][col].rstrip() + "."
# ================= checks and output =================
from f7kit.chain import Chain
ch = Chain(Path("/home/user/Compiler/chain"), root=Path("/home/user/Compiler"))
cells = {}
for e in EDITS:
    key = (e["edit"], e["column"])
    cur = cells.get(key, ch.rows[e["edit"]].cells.get(e["column"]))
    if cur is None:
        print("NO CELL", key); continue
    n = cur.count(e["old"])
    if n != 1: print("EDIT COUNT", key, n, e["old"][:60])
    cells[key] = cur.replace(e["old"], e["new"], 1)
ids = [d["staged"] for d in D + L + C + O + HELD + HOLD]
allowed = set(ids)
STAGED_REF = re.compile(r"\b[A-Z]{1,3}[DLCOSB]\d+\b")
for d in D + L + C + O:
    for part in (d.get("parts") or [{"cells": d.get("cells", {})}]):
        for k, v in part["cells"].items():
            for m in STAGED_REF.findall(v):
                if m not in allowed: print("REF", d["staged"], k, m)
for e in EDITS:
    for m in STAGED_REF.findall(e["new"]):
        if m not in allowed: print("REF in edit", e["edit"], m)
want = [l.split("\t")[0] for l in open("/tmp/claude-0/s/413540291416/scratchpad/fold/lists/p1-phone.tsv") if l.strip()]
print("missing:", sorted(set(want) - set(ids)), "extra:", sorted(set(ids) - set(want)))
import collections
print("dups:", [k for k, v in collections.Counter(ids).items() if v > 1])
with open(OUT, "w") as f:
    for d in D + L + C + O + HELD + HOLD + EDITS:
        f.write(json.dumps(d, ensure_ascii=False) + "\n")
print(len(D), len(L), len(C), len(O), len(HELD), len(HOLD), len(EDITS))
