# The exam of 8 December, part 1: the graders' fixes for android, architecture, dolphin, dx12, dxvk and engineering

> **Slice:** `exam-part1` · **Prefix:** `EX` · **Sections:** 28 · **Prepared:** 8 Dec 2026, from the third sitting's grades (`handoff/2026-12-06-merge/step8/exam/grades-<discipline>.json`, each grade's fixes) · **Checked at the source:** 0 of 0 data lines (as staged: 7 of 8) (marked `src` or `repo`)

The third sitting's graders wrote 28 fixes in these six disciplines; 26 are staged here and 2 left out, as the chain already holds them. The weightiest new facts: DXVK 2.4.1, GameNative's default, prints no 'Budget:' line, so the first info log from the phone must be read for the memory budget in its 'Device features:' block (EXD3, read in DXVK's own source at the tag); Dolphin's colour work-around feeds the zero through the konst table at runtime (EXD1, read in Dolphin's source); and four kit facts for the next bench commit: V13 and V30 move with it (EXD4), only one floor-test pin moves when a stub minute is dropped, not two as D20.72 says (EXD5), and the kit writes local clock times and keeps runner-log details that no redactor touches (EXD6, EXD7, EXD8).

Each fix was read at the source it names. Most are logic: a line that exists but was not found, tied to the question it answers, or a change to a standing line's text (an append, a replaced clause, a mark); those sit in the Logic table with EXL IDs, changes to the open items O12.1 and O19.2 among them, so the Open items table is empty. Five fixes are staged with a correction (EXL7, EXL8, EXL13, EXL14, EXL16; and EXD4's wording); each correction is said in its row and under "Corrections found". Dolphin's pull request page and GitHub's API were refused from this session, so EXD2 is checked only in the repository's verification note (`report`); the two upstream sources that were reachable (Dolphin's DriverDetails.h at 2609b, DXVK at v2.4.1 and v2.7) were read on 8 Dec.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| android Q1 (8 Dec), fix 1 | [12-fold7-heat-fix/01](../../research/12-fold7-heat-fix/01-log-analysis.md), section 5 ('The CPU caps are a second limit'); the run A and run E logs of 4 Dec, the pace lines with 2,500 or more draws, as D5.181 counts them | EXL1 | D5.36, D5.181, L11.28, L5.25 |
| android Q1 (8 Dec), fix 2 | [12-fold7-heat-fix/05](../../research/12-fold7-heat-fix/05-samsung-settings.md), section 4; [12-fold7-heat-fix/08](../../research/12-fold7-heat-fix/08-proof-plan.md), section 4 (run H); chain O9.8 | EXL2 | O9.8, L5.19, D5.37, C10.9 |
| android Q2 (8 Dec), fix 1 | [adreno-830](../../research/adreno-830/README.md), section 7 (the firmware-to-driver table) | EXL3 | D11.14, L18.31, L10.4 |
| android Q2 (8 Dec), fix 2 | [13-wine-proton/02](../../research/13-wine-proton/02-open-questions-answered.md), section 3; [firmware 02](../../research/13-fold7-firmware-and-android/02-android-architecture.md), section 2.2 | EXL4 | D10.9, L13.12, L13.53 |
| android Q5 (8 Dec, fresh set), fix 1 | [fps/notes/gtav-translation-stack](../../research/fps/notes/gtav-translation-stack.md), "Claims" (translation-stack-15); the run A and run E logs of 4 Dec; `banana/withdrawn/0005-...patch` lines 166-167 | EXL5 | D5.181, D18.76, D18.77, L5.36, D5.74, D13.264, O20.25 |
| android Q5 (8 Dec, fresh set), fix 2 | [chain/18, page 2](../../chain/18-banana-native.2.md), "Data" (D18.67 and D18.77); the run E log of 4 Dec, lines 171, 172, 178, 363, 429 and 10579 | EXL6 | D18.67, D18.77 |
| architecture Q1 (8 Dec), fix 1 | [12-fold7-heat-fix/01](../../research/12-fold7-heat-fix/01-log-analysis.md), section 6; `kit/manifests/oot-switch2.json`, results, the 2 Dec entry | EXL7 | D5.11, D5.41, L10.32, L10.34 |
| architecture Q2 (8 Dec), fix 1 | [report 11](../../research/11-claude-fact-check-of-gemini-f7rk-unified.md), section 3 (row D10a) and section 5 ('Process model'); [fps/02](../../research/fps/02-fold-7-heat-power-and-samsung-limits.md), section 4 ('The Samsung Performance SDK'); [kit/gamenative](../../kit/gamenative/README.md), "Before installing" | EXL8 | D4.11, D4.21, B4.1, B4.9, B4.12, D17.45, L17.10, D17.99 |
| architecture Q3 (8 Dec), fix 1 | [gamenative/01](../../research/gamenative/01-builds-and-versions.md), section 2; [kit/gamenative](../../kit/gamenative/README.md), "Build"; `.github/workflows/gamenative-f7.yml`, 'Build the modern release APK' (line 118) | EXL9 | L16.13, L16.10, D16.8, D16.40, D8.37 |
| architecture Q5 (8 Dec, fresh set), fix 1 | [audit 04 of 4 Dec](../../audit/2026-12-04-grading/04-apps-emulators.md), section 5 (Errors, item 2); `.github/workflows/banana-native-f7.yml`, the three-library comparison (lines 132-137) | EXL10 | D18.82, D18.379, C18.6 |
| dolphin Q1 (8 Dec), fix 1 | [emulator check](../../research/adreno-830/notes/verification/emulator-ecosystem.verify.md), "Verdicts" (row emu-eco-02) | EXD1 | D19.2, D19.137 |
| dolphin Q1 (8 Dec), fix 2 | [emulator check](../../research/adreno-830/notes/verification/emulator-ecosystem.verify.md), "Verdicts" (row emu-eco-03) | EXD2, EXL11 | D19.110, S19.4 |
| dolphin Q3 (8 Dec), fix 1 | [report 03](../../research/03-running-recompiled-ports-and-open-questions.md), "B6. NFL Street Reborn 3.0 and its Dolphin fork"; [adreno-830](../../research/adreno-830/README.md), section 4.4 ('Reborn itself'); `kit/manifests/nfl-street-reborn.json`, rank 5 (Moonlight) | EXL12 | D1.5, D19.27, L1.18, D19.41, O19.4, C19.5 |
| dolphin Q3 (8 Dec), fix 2 | [adreno-830](../../research/adreno-830/README.md), section 4.4 ('A pending change'); [pool/projects/dolphin](../../research/pool/projects/dolphin.md), "Pull requests and issues the research follows" | EXL13 | L19.19, L19.61, C19.3, O19.2 |
| dolphin Q4 (8 Dec), fix 1 | [report 02](../../research/02-cutting-edge-fixes-build-vs-use-roadmap.md), section 5.4 | nothing new: L1.14 holds it in the same words ('running Reborn's Windows launcher in GameNative would put Dolphin's JIT under a second JIT (02 section 5.4)') and C1.3 rests on it; the asked append to L19.17 would make L19.17 cite L1.14, which rests on L19.17 | L1.14, C1.3, L19.17 |
| dx12 Q3 (8 Dec), fix 1 | [adreno-830](../../research/adreno-830/README.md), section 2 (line 107) and section 9 (test 8); [ENHANCED.md](../../kit/wine/ENHANCED.md), "Step 2: run the probe" (item 5) | EXL14 | O12.1, D15.17, D12.22, S15.5, D15.49 |
| dx12 Q4 (8 Dec), fix 1 | [the activation report](../../kit/gamenative/upstream-report-gta5-activation.md), "Issue B" (line 103); [gap-gtav-enhanced](../../research/fps/notes/gap-gtav-enhanced.md), "Summary" (point 4); [ENHANCED.md](../../kit/wine/ENHANCED.md), "Device result" ('Not tested by the probe') | EXL15 | C15.7, L15.10, L15.19, D8.48, C8.4, L8.5, D15.55, D15.28 |
| dx12 Q4 (8 Dec), fix 2 | [DXVK 20](../../research/upstream-dxvk/20-dxvk-on-the-fold-7.md), section 8 (via D14.17's Source cell) | EXL16 | L15.11, D14.17, D14.54 |
| dx12 Q5 (8 Dec, fresh set), fix 1 | [ENHANCED.md](../../kit/wine/ENHANCED.md), "Step 2: run the probe" (the 'Tile mapping: FAILS' row) and "Device result"; `kit/wine/tools/d3d12probe/f7d3d12probe.c`, the summary (lines 1612-1617); a search of research/, kit/ and chain/ for Enhanced's own tile use, which found none | EXL17 | D15.49, D15.50, D15.52 |
| dxvk Q3 (8 Dec), fix 1 | [DXVK 20](../../research/upstream-dxvk/20-dxvk-on-the-fold-7.md), section 9; DXVK at tag v2.4.1 (`dxvk_extensions.h`, `dxvk_extensions.cpp`, `dxvk_adapter.cpp`) and v2.7 (`dxvk_device_info.cpp`) | EXD3 | D14.100, D14.32, D14.338 |
| engineering Q1 (8 Dec, fresh set), fix 1 | [fps/07](../../research/fps/07-proving-a-30-fps-floor.md), section 3; `kit/f7kit/stats.py` floor_test; `kit/f7kit/bench.py` `_frames_loop` (line 337) and `Bench.run` (line 528) | EXL18 | D7.43, D20.70, D20.78, B20.2 |
| engineering Q1 (8 Dec, fresh set), fix 2 | [fps/07](../../research/fps/07-proving-a-30-fps-floor.md), section 5; `kit/f7kit/cli.py` `_cool_down` (lines 330-348) and the --cool-to arguments (lines 1196, 1209, 1232); `kit/f7kit/heat.py` `wait` (line 431) | EXL19 | D7.52, D5.192 |
| engineering Q1 (8 Dec, fresh set), fix 3 | [fps/07](../../research/fps/07-proving-a-30-fps-floor.md), section 3; `kit/f7kit/verify.py` V12, V13, V30; `kit/tests/test_verify.py` line 29; `research/STATE.fixes.md` line 24 | EXD4 | D7.43 |
| engineering Q1 (8 Dec, fresh set), fix 4 | [fps/07](../../research/fps/07-proving-a-30-fps-floor.md), section 1; `kit/f7kit/verify.py` V11 (lines 419-448), run through `stats.floor_test`; `kit/tests/test_floor.py` lines 10-34 | EXD5 | D20.72 |
| engineering Q1 (8 Dec, fresh set), fix 5 | [fps/07](../../research/fps/07-proving-a-30-fps-floor.md), section 2; chain D20.74; `kit/f7kit/bench.py` layer scoring (line 122) | nothing new: D20.74 holds both halves (FrameTimeline cannot measure the game's SurfaceView, so the 4 Dec grading's proposal falls; `--timestats` only as a cross-check) | D20.74 |
| engineering Q2 (8 Dec, fresh set), fix 1 | [audit 05 of 4 Dec](../../audit/2026-12-04-grading/05-engineering.md), section 4; `kit/f7kit/log.py` lines 64 and 103; `kit/f7kit/cli.py` line 656; `kit/f7kit/bench.py` lines 402 and 469 | EXD6 | D7.44, B10.11 |
| engineering Q2 (8 Dec, fresh set), fix 2 | [audit 05 of 4 Dec](../../audit/2026-12-04-grading/05-engineering.md), section 4; `kit/f7kit/log.py` lines 225-255; the run E log of 4 Dec, lines 1-3 | EXD7 | D10.115, B10.11 |
| engineering Q2 (8 Dec, fresh set), fix 3 | [audit 05 of 4 Dec](../../audit/2026-12-04-grading/05-engineering.md), section 4; `kit/tests/test_tools.py` lines 99-121; chain D10.116 (its Was text) | EXD8 | D10.116, D10.132 |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|

## Open items

None: the two fixes to open items (O12.1, O19.2) change standing lines' text and sit in the Logic table (EXL13, EXL14).

## Corrections found

- [DXVK 20](../../research/upstream-dxvk/20-dxvk-on-the-fold-7.md), section 9, says the device block's 'Enabled extensions:' shows whether `VK_EXT_memory_budget` was enabled. In DXVK 2.4.1 the list is headed 'Enabled device extensions:', the extension is passive and never in it (`dxvk_extensions.cpp` line 68), and 2.4.1 has no 'Memory:' block (EXD3); D14.100 already says so for the pin.
- The graders' fixes, as corrected here: architecture Q1 fix 1 carried a local clock time and "a cold or emptied cache" for 1 Dec, when part of the list was cached (EXL7); architecture Q2 fix 1 cited a heading kit/gamenative/README.md does not have (EXL8); dolphin Q3 fix 2 named a field open items do not have (EXL13); dx12 Q3 fix 1 wrote V38's expectation "as V30" with 'Tile mapping works', which no run has shown (EXL14); dx12 Q4 fix 2 gave only the 4 % beside D14.54's larger whole-benchmark loss (EXL16); engineering fix 3's "the commit that persists the overruns" fails V13 only once `f7 report` reads them (EXD4).
- Left out: dolphin Q4 fix 1 (L1.14 holds it word for word, and the asked append would make L19.17 cite a line that rests on it) and engineering Q1 fix 5 (D20.74 holds both halves).
