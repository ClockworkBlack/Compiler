# Notes for p1-phone (the Fold 7 runs of 3–4 Dec, the grading's facts, the heat-fix queue, kit caps, probe tiles, wave and battery tests)

Decisions: `/tmp/claude-0/s/413540291416/scratchpad/fold/decisions/p1-phone.jsonl` (made by `/tmp/claude-0/s/413540291416/scratchpad/fold/gen-p1-phone.py`).
Dry run: 103 folded in (125 chain lines with parts), 10 already in the chain, 3 held back, 43 edits, 0 problems.

**`--write` fails as things stand** (the dry run does not run the outside-page check): `README.md` lines 378 and 381 name C5.13, which this run replaces (by CPC1). Add "replaced" on both lines (for example "chain C5.13 (replaced), L5.26" and "C5.13 (replaced)") before `--write`. In a scratch copy with that one change, the write went through, `chain check` said "The chain holds" and `chain verify` showed 20 pass, 0 fail and 3 skipped.

Chain IDs below are the ones my dry run assigned in a scratch copy. They shift if another decision file folds into the same link first, so map them through `FOLDED.tsv` after the write.

Staged → chain (in the scratch copy):
- RD1 → D5.56, D5.57; RD2 → D5.58; RD3 → D5.59; RD7 → D5.60; RD8 → D5.61, D5.62; RD9 → D5.63; RD10 → D5.64
- RD12 → D5.65; RD13 → D5.66; RD14 → D5.67, D5.68; RD15 → D5.69; RD16 → D5.70; RD17 → D5.71
- RD18 → D5.72, D5.73; RD19 → D5.74; RD20 → D5.75, D5.76; RD21 → D5.77, D5.78; RD22 → D5.79, D5.80
- RD23 → D5.81; RD24 → D5.82, D5.83; RD25 → D5.84; RD26 → D5.85; RD27 → D5.86; RD28 → D5.87; RD29 → D5.88
- RD30 → D5.89, D5.90; RD31 → D5.91–D5.93; RD32 → D5.94–D5.96; RD33 → D5.97; RD34 → D5.98, D5.99; RD35 → D5.100
- RD37 → D5.101, D5.102; RD38 → D5.103, D5.104
- GRD5 → D5.105, D5.106; GRD6 → D5.107, D5.108
- HAD5 → D5.109; HAD6 → D5.110; HAD12 → D5.111
- SAD2 → D5.112; SAD4 → D5.113; SAD5 → D5.114
- CPD1 → D5.115; BWD3 → D5.116
- RD4 → D10.57–D10.60; RD5 → D10.61, D10.62; RD41 → D10.63, D10.64
- RD6 → D7.40, D7.41; GRD8 → D7.42; GRD9 → D7.43; GRD10 → D7.44
- GRD11 → D8.49
- GRD4 → D11.53; HAD11 → D11.54
- GRD3 → D13.256–D13.258
- GRD7 → D15.49; TD1 → D15.50; BWD1 → D15.51
- RD11 → D18.51, D18.52; RD42 → D18.53, D18.54; HAD1 → D18.55; HAD2 → D18.56; HAD3 → D18.57; HAD4 → D18.58; HAD7 → D18.59; HAD10 → D18.60; BWD2 → D18.61; GRD2 → D18.62
- RL1 → L5.29; RL3 → L5.30; RL4 → L5.31; RL6 → L5.32; RL7 → L5.33; RL8 → L5.34; RL9 → L5.35
- GRL2 → L5.36; GRL3 → L5.37; GRL6 → L5.38; BWL2 → L5.39
- RL5 → L11.27; RL11 → L11.28; GRL4 → L11.29
- GRL5 → L15.20; BWL1 → L15.21; GRL1 → L16.22; RL10 → L18.19
- CPC1 → C5.14; RC1 → C5.15; RC2 → C5.16; RC3 → C5.17; RC5 → C5.18
- RO1 → O9.13; RO2 → O9.14; RO3 → O9.15; RO4 → O9.16; RO5 → O9.17; RO6 → O9.18; RO7 → O9.19; RO8 → O9.20
- GRO1 → O9.21; GRO2 → O9.22; RO9 → O11.14; BWO2 → O11.15; BWO1 → O15.5

## 1. What STATE.md and STATE.open-items.md should now say

Line by line. The chain lines behind each are given in brackets; IDs are from the scratch copy.

- **Header, "Last updated".** The 3–4 Dec runs, the grading's facts and the 5 Dec kit, probe and battery lines are now in the chain (link 5 page 2, and links 7–18). Drop "not yet in this page or the chain" for them.
- **The phone, "Read on 3 Dec, staged".** Now read and in the chain:
  - The heat table: light 40, moderate 42, severe 45, critical 47 °C, emergency 60 and shutdown 90 °C; headroom 0.83, 0.90, 1.00 and 1.07; headroom = (skin − 15) / 30 [D5.56, D5.57]. The battery sensor's only hot lines are 55 and 85 °C [D5.58].
  - While cooling, status 1 held down to 38.7 °C; rising, status 1 came at 40 °C, headroom 0.84 [D5.59].
  - The kernel: 6.6.57-android15-8, 4 KB pages [D10.58]. "From the firmware, not yet read on this phone … (the kernel was, 3 Dec: inbox RD4)" becomes D10.58.
- **The phone, the gpuclk sentence.** gpuclk is refused, but `thermal_pwrlevel` and `max_pwrlevel` read over adb (both 0 on 3 Dec) [D10.57; C11.5 refined]. The kit reads both since 4 Dec [B11.1 built in part]. Whether the level follows the cap is O11.14.
- **The phone, the CPU caps sentence.** Replace the inbox IDs with the chain's [D5.105, D5.106, L5.37, D5.115, C5.14]. "C5.13 (replaced by C5.14)": the caps follow the app's load as well as heat, with no fixed 2.0 GHz ceiling. What drives them is O9.21.
- **The phone, "Not read yet: whether RAM Plus is compressed RAM or storage".** `/proc/meminfo` on 3 Dec showed 20,971,516 kB of swap, 4.1 GiB in use, and a zram0 line of 1,408,068 kB [D10.61, D10.62]. `/proc/swaps` is still unread: the staged "Permission denied" is not in the stored file, so it is not folded.
- **The cooler (first bullet).** "run E (4 Dec) used it (inbox RD28)" becomes [D5.87]: magnetic sheet on the camera-side back, its own 40 W charger, Intelligent mode. S5.1 is now "in use".
- **The Ocarina row.**
  - Where it stands:
    - Run A was bare and started at 0.70 after a restart [D5.72–D5.74]. Status 2 came at +35 s and status 3 at +2:55, held for 27 minutes [D5.75].
    - In Link's house it ran 21.9 fps [D5.77]; on the village porch 12.2 fps [D5.79].
    - Run E had the cooler. Link's house held 29–30 fps at status 0 from 03:16 [D5.91–D5.93; L5.31]. The village view ran about 12 fps at status 0 with every cap at its top [D5.95, D5.96, D11.53]: the host (recording and the encoder), not heat or the GPU, sets that frame [L11.27, L11.28; C5.17].
  - Next step: run C [O9.13], now with a Keep cave walls off arm (about 18–20 fps expected), and the clean cooler A/B [O9.14].
  - "Before each: restart …" stays, but a restart does not keep swap down: 4,706 MiB was back minutes after one [D5.60; C5.12 edited]. Read the start check at the title screen after it settles, not at idle [D5.71, C5.15].
- **The Enhanced row.** "tiled resources created (no tile mapped: inbox GRD7)" becomes [D15.49, L15.20; C15.1 partly replaced]. The probe now maps tiles, and "Tile mapping: works" is the tiled must line [D15.50; C15.5, O12.1 refined]. The wave check of probe version 2 is D15.51, and its open item is O15.5.
- **Fixes, F7 Wine.**
  - Patch 0001 cannot go to Wine as written: Wine has refused LLM-written code since 14 Apr 2026, and 0001's author is Claude [D13.256–D13.258; L13.10 withdrawn; B13.5 rejected]. B13.6, the plain bug report, stands. This matches open item 4's wording.
  - 0006's commit message still says "ran under FEX's defaults" [D8.49].
- **Fixes, GameNative F7.** "Do not sign refs/builds/gamenative-f7 for route B" [L16.22]; the ref holds c0115b2, without 0005 [D16.38].
- **Fixes, Banana Native F7.** The public refs already carry F7 APKs with no COPYING, NOTICE or source [D18.62; C18.6's status edited]. That makes item 11 a present duty.
- **Fixes, Kit.** Three new kit facts:
  - `f7 compare` reads a higher frame-time stdev as a win [D7.42].
  - `f7 report` drops the overrun count [D7.43].
  - The kit's log times carry the local UTC offset [D7.44], a privacy point for bundles.
  - `heat check` and `heat log` as of 5 Dec are D5.115. `heat log`'s cap causes are D5.116.
  - Patch 0016 puts the battery on the pace line [D18.61].
- **Decisions, Ocarina targets ("Honest targets").**
  - 30 in light scenes: held only with the cooler, in one confounded run [D5.91–D5.93, C5.16].
  - 20 outdoors: fails at Draw distance Auto however cool [C5.17; C5.4 and C11.6 partly replaced; C7.1's status edited]. The next lever is less host work a frame, not cooling.
  - Also: the phone sheds about 6 W at status 3, not 3.5 W [L5.36; D5.9 and D5.10 partly replaced].
- **Decisions, "Start cool".** It stands. The start check is now C5.14 (CPC1): CPU and GPU caps only with the game closed. The 0.70 and 35 °C marks wait on rested values [O9.15].

STATE.open-items.md:

- **Item 1** (read the phone once, cool):
  - The thresholds are read [D5.56, D5.57; O9.1 answered].
  - The marks are judged against them: 0.80 sits under the light line (0.83) and 0.85 above it [C5.3, C6.4 edited].
  - Left:
    - rested values [O9.15];
    - report 13's adb session [O9.11, refined: the kernel is read];
    - a Vulkan capability report;
    - `/proc/swaps`.
- **Item 2** (Ocarina):
  - Run A is done [D5.74; O9.2 answered], and run E was the first cooler run [D5.87–D5.102; O9.8 refined].
  - Next:
    - run C with two arms [O9.13];
    - the clean cooler A/B [O9.14];
    - run B, the floor [O9.16, refining O9.5: the floor sits at 100 % in play, D5.81];
    - then the flicker A/B (O9.3).
- **Item 8** (unmeasured):
  - Cool-down is measured once: the skin passed in 3.0 minutes after run A [D5.85; D5.34 partly replaced], and at once after run E [D5.100].
  - The GPU work a frame outdoors on a cool phone is measured: 48.6 ms at 1,200 MHz [D5.96; L11.3 partly replaced].
  - Still open:
    - folded against open, a fan, the game category;
    - the clean cooler A/B [O9.14];
    - rested values [O9.15];
    - humidity [O9.20];
    - who moves the caps [O9.21];
    - charging while playing [O9.17];
    - what memory costs [O9.18, C5.18];
    - finer energy [O9.22];
    - current-against-heat GPU cuts [O11.15].
- **Item 5** (kit floor test): add the two kit bugs [D7.42, D7.43] and the open kit fixes [O9.19: the house counted as an open scene; `bench`'s watts from a sysfs file adb cannot read, D7.40].
- **Item 13 / Enhanced:** the probe's tile test [D15.50] and wave check [D15.51, L15.21, O15.5].

## 2. Chain lines marked or edited, and why

Marks (written by the tool):

| Line | Mark | Why |
|---|---|---|
| O9.1 | answered (RD1) | The phone's own table was read on 3 Dec, as predicted; the rested values move to RO3 |
| O9.2 | answered (RD19) | Run A ran on 4 Dec from 0.70 after a restart. It used Draw distance Auto, not the 08:05 settings: the note says so |
| C5.13 | replaced (CPC1) | "Policy, not heat; a cool start buys GPU, not CPU clock" is wrong. At status 0 the CPU caps reached the top (title screen, run E's porch) and sat low in the house; they follow the app's load as well as heat (GRL3) |
| L13.10 | withdrawn (GRD3) | Wine refuses LLM-written code, and 0001 was written by Claude |
| D5.38 | partly replaced (RD1) | The light, moderate and critical lines are read |
| D5.14 | partly replaced (RD1) | Already partly replaced by D5.38; this phone's table is the S25 Ultra's |
| D5.34 | partly replaced (RD26) | Cool-down measured once (skin) |
| D18.32 | partly replaced (RD11) | The warm-up finished |
| L11.3 | partly replaced (RL5) | 48.6 ms at 1,200 MHz, over the 38–45 forecast; the host sets the frame |
| L5.25 | partly replaced (RL11) | 84 ms recording at top caps: 12 fps, not the Odin 3's 20–24 |
| C5.4 | partly replaced (RC3) | Light 30 held only with the cooler; 20 outdoors fails at Draw distance Auto |
| C11.6 | partly replaced (RC3) | Dense views ran 12, not 20 |
| C5.7 | partly replaced (CPC1) | No CPU first number with the game open |
| D5.43 | partly replaced (CPD1) | The kit's CPU clause changed on 5 Dec |
| L5.20, L7.22 | partly replaced (GRL3) | The 1,996 / 1,958 pair is no ceiling for the app |
| D5.9, D5.10, D5.52, L5.4 | partly replaced (GRL2) | About 6 W shed at status 3; play draws 5.5–8.9 W |
| L5.2 | partly replaced (SAD2) | The 11 heavy windows scale to 28–64 ms, not 38–41 |
| C15.1, L14.18 | partly replaced (GRL5) | Reserved resources created, no tile mapped |
| C8.2, C13.3 | partly replaced (GRD3) | 0001 cannot go upstream as written |
| C11.5, D11.12, O11.2, O9.11 | refined (RD4) | The levels read, gpuclk refused, the kernel read |
| D7.37 | refined (RD6) | The sysfs current is refused; `dumpsys battery` prints it |
| C15.5, O12.1 | refined (TD1) | The tiled must line is now "Tile mapping: works" |
| O9.5 | refined (RO4) | The floor sits at 100 % in play, so run B is no floor against it |
| O9.8 | refined (RO2) | Run E was its first, confounded cooler run |

`chain verify`'s "wrong as written" list was C11.6, C15.1, C5.13, C5.7, D5.38, D5.43, D5.9, L11.3, L14.18, L7.22 and O9.1. Every one of them is marked by this run.

Edits (43), each with a "why" in the file:

- **Re-grounded on replaced or withdrawn lines:**
  - L5.27: from "C5.13 (replaced), RL4, RL11"; its "status-0 CPU ceiling" clause is replaced by run E's result.
  - C13.3 and B13.5: "L13.10 (withdrawn)".
- **B13.5 → "rejected".** Wine's FAQ; 0001 was AI-written; B13.6 stands. O9.7's text was changed to match: the plain bug report, with B13.5 rejected.
- **Statuses moved by the runs:**
  - C5.3: Holds; 0.80 is under the light line.
  - C5.6: run A ran, run E out of order.
  - C5.7: rested values, RO3.
  - C5.8: the warm-up finished.
  - C5.9: runs A and E are its cool-start logs.
  - C5.10: cool-down read once.
  - C5.12: conclusion "the swap refills within minutes" and status.
  - C7.1: the 4 Dec results replace the 2 Dec scaling.
  - C6.4: run A and E; RD1's lines put 0.80 under and 0.85 over the light line.
  - C10.5, C10.10, S10.8 (effect and state).
- **Re-grounded on RD1:** L5.6, L5.9, L5.22 (from and therefore).
- **C18.6's status:** the refs already carry APKs without source (GRD2).
- **B11.1 → "built in part"** (the kit reads both levels).
- **S5.1:** where (magnetic sheet, Intelligent mode, no colder mode before RO8), effect (RL4), state ("in use": run E) and from.
- **S18.16:** the same.
- **L5.17:** cool-down read.
- **S18.12:** "in use": the warm-up finished.

## 3. Holds and held

Holds (3):
- **RD39:** the owner's `dumpsys package` output for the cooler's companion app is not stored, and the app is out of scope (not needed to run the cooler or the games).
- **RD40:** the cooler's printed manual is known only from the owner's photos, which are not stored; S5.1's edit uses run E's notes instead.
- **RD43:** a missing-data line (the "—" label) the tool does not take; its gaps are carried by RO3, RO8 and GRO2.

Held (10):

| Staged | Held as | Why |
|---|---|---|
| RD36 | GRD6 | Run E's drain, timed; RD36's 24 % at 03:41 is after play |
| RL2 | GRL3 | No fixed CPU ceiling |
| RC4 | CPC1 | Start check without the CPU pair |
| GRD1 | D16.38 | It already says c0115b2 took the ref |
| GRO3 | O12.1 | Its tile line answers it, now TD1 refines it |
| HAD8 | D5.4 | |
| HAD9 | RD18 | Charged to 57 % |
| SAD1 | D5.5 | |
| SAD3 | D5.34 | The old "unmeasured" |
| GRD12 | RD25 | The same dump; GRL6 rests on RD25 |

## 4. Wrong at a source, contradictory, and what the session must do

Corrections folded (the source's version, said in `checked`):

- **RD3:** it cited run E line 10665 for status 1 at 0.84, but that line is status 2 at 0.91 (run E went from 0 to 2). Cited run A line 2745 only.
- **RD5:** "/proc/swaps: Permission denied" is not in `2026-12-03-meminfo.txt`; dropped.
- **RD12:** the battery read 33.6–34.1 °C in the 02:42–02:43 rows, not 33.1–34.1 (33.1 is 02:41:48).
- **RD14:** the rest draw was 63–117 mA, not 63–90 (02:44:18: 116,563 µA).
- **RD15:** about 17 minutes after unplugging, not 15.
- **RD24 and RD37:** the swap figures are the first and last memory lines. The peaks (8,876 and 8,995 MiB) are added.
- **RD28:** "BR62" and "the cooler's manual" are not in any stored record; dropped.
- **RD29:** about 24 minutes after unplugging, not 20.
- **GRD3:** "!11051 and !11256 by the maintainers" is contradicted by GitLab's API: !11256 was closed by its own author, and !11051 by another account (its role is unread). The merge requests' discussions need a sign-in and were not read.
- **GRD5:** the status-0, 30-cap group of 208 lines includes 41 title-screen lines. In play it is 167 lines, GPU cap median 900, 28.8 fps (not 900–967 and 29.3).
- **GRD6:** "the owner read 28 % as the charge after the run began" misreads run E's notes. 28 % is the level before the charge that followed run A ("Charged 28 % to 50 %").
- **GRL2:** softened. "Cannot be met by any setting that renders the game" became "neither run came near the 2.5 and 3.5 W targets in play".
- **RL5:** rewritten without its link to another staged folder's SD2. **RO6** likewise loses its pointer to SD9.
- **RL11:** the clause "that item's log condition is met by run A" is left out (not checked against the study).
- **SAD4:** relabelled from [report] to [F7-other], naming the reviewers (evidence W1-5).
- **HAD12:** relabelled [F7]. The log has "brightness -1.00" lines, so the screen brightness field is present but empty.
- **RO1** gains the Keep cave walls off arm with its 18–20 fps forecast (the grading, file 01, item 3), and names the Adreno 840 figure as other hardware. **RO7** keeps only the two open kit fixes.

Contradictions and duplicates in the staged files:

- data.md gives QAD35 as the twin of both RD36 and RD37, and QAD39 as the twin of both RD41 and RD42.
- O9.5 plans run B as `DM_VK_GPU_FLOOR_AUTO=0` (the fixed floor) against no line. RO4 is `DM_VK_GPU_FLOOR=0` (floor to the governor) against no line. These are different A/Bs: RO4 refines O9.5 rather than replacing it.

The session must:

1. **Before `--write`:** fix README.md 378 and 381 (C5.13 → "C5.13 (replaced)").
2. **QAD twins** in `chain-inbox/2026-12-04-queue/chain-inbox-2026-12-04-fold7-runs-link5.md`:
   - QAD1–QAD34 and QAD36: hold each as `same_as` its RD line. The pairs: QADn = RDn up to 26; QAD27–QAD34 = RD28–RD35; QAD36 = RD38.
   - QAD35: `same_as` GRD6.
   - QAD37 and QAD38: hold, as RD39 and RD40 are.
   - QAD39: `same_as` RD41 (and RD42).
3. **Move the tables:** `timeline.tsv`, `readings.tsv`, `charging-events.tsv` and `make_timeline.py` are linked from about 45 new rows (Source cells and O9.13). Move them beside the logs, as the folder's README asks, and rewrite those links. `chain check` will name each broken one.
4. **Tests that will fail after the write** (seen in the scratch copy; each needs the staged ID mapped to its chain ID):
   - test_verify ("V1 names GRD5"; `kit/f7kit/verify.py` guards GRD1, GRL1, GRD2, MD3 and others);
   - test_search (it expects RL9 to be staged);
   - the recall benchmark (R7 names O9.1, now answered: use D5.56);
   - plus `chain index --write`, `chain inbox --write` and `chain plan --write`.
5. **STALE-FIXED.md:** add rows for the overturned lines: C5.13 replaced, L13.10 withdrawn, B13.5 rejected, the S10.8 and C5.12 restart claim, O9.1 and O9.2 answered. Add a corrections-log row in README.md if the session counts C5.13 or L13.10 as an overturned report.
6. **Decide:** B13.5 is marked "rejected" because Wine refuses LLM-written code and 0001's author is Claude. Whether the owner writes a fix of their own is the owner's call; the status says what would reopen it.
