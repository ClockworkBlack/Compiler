# research/fps, link 18: Banana Native's settings, memory on 12 and 16 GB, pacing and driver claims

> **Slice:** `research-fps-link18` · **Prefix:** `YF` · **Sections:** 10 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 0 of 3 data lines (as staged: 4 of 22)

> **Folded into the chain on 6 Dec 2026:** YFD1 is chain D3.28, YFD2 D6.42, YFD3 D18.124; YFD4 is held by D6.33 (an estimate there: FPS 01's [F7] label overstates it) and D6.1; YFD5's rule is held by D6.22 and its reason is D6.43; YFD6 is D18.125, YFD7 D27.6, YFD8 D18.126, YFD9 D5.248, YFD10 D18.127; YFD11 was stale (the kit's `bench` samples MemAvailable and saves `exit-info` since 5 Dec) and is folded corrected as D7.75; YFD12 is D27.11, YFD13 D8.61, YFD14 D7.76, YFD15 D18.128, YFD16 D5.249, YFD17 D18.129, YFD18 D3.29, YFD19 D18.130; YFD20 is D18.131 (its reason is held by D3.7); YFD21 is D11.96 (D18.17 puts the test on an Adreno 840, not [8E]); YFD22 is D12.346; YFL1 is folded corrected as L7.43, YFL2 as L18.30; YFO1 is held by O18.4 (with O10.22), YFO2 by O9.40. Sections 2.1 and 3.3 staged nothing new and are cited from M27.1. Of the corrections below, prior-ocarina-106 is already marked corrected in the ledger.

Link 18 already holds the build, Recommended, the cap and frame step, Keep cave walls and the warm-up; these sections add the numbers under the distance settings, the F7 build's memory rules for compiles (patch 0003, read in the patch), how to tell lmkd, Android 17's limiter and the map limit apart after an exit, the project's pacing measurements, and why the driver gate exists. Most consequential: the kit cannot yet say why a session ended (no `exit-info`, no MemAvailable sampling in `bench`), and the prior-Ocarina ledger still marks "the phone is on Android 17 / One UI 9" as current.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| 2.1 Build | [fps/01](../../research/fps/01-action-plan.md), section 2.1 | nothing new: the build's contents, the install path and the key change are held | D18.3, D18.44, D6.4, D7.11, C18.5 |
| 2.2 Settings | [fps/01](../../research/fps/01-action-plan.md), section 2.2 | YFD1, YFD2, YFD3, YFD4 | D18.12, D7.33, D3.14, D6.5, D6.9, D7.3, D18.23, S18.9, D5.28, D5.11, D18.44 |
| 3.3 Other thin Samsung phones in Kokiri Forest (DroidPlay Core unless noted) | [fps/03](../../research/fps/03-ocarina-of-time-in-banana-native.md), section 3.3 | nothing new: the S25 Edge, S25 and Fold 8 rows are held or staged | D7.4, D3.19, D5.33, YED6 (staged) |
| 3. Ocarina on 12 GB and on 16 GB | [fps/06](../../research/fps/06-memory-and-platform-stability.md), section 3 | YFD5, YFD6, YFD7, YFD8, YFD9 (sections 3.2 and 3.4 are staged as YED7, YED8 and YAD3–YAD8) | D10.15, D5.11, D5.12, D7.11, D7.23, D18.4, XZD27 (staged) |
| 3.5 What to watch | [fps/06](../../research/fps/06-memory-and-platform-stability.md), section 3.5 | YFD10, YFD11, YFD12, YFL1, YFO1 | D7.23, L7.8, O18.4, YAD4, YAD7 (staged) |
| 12 GB model | [fps/06](../../research/fps/06-memory-and-platform-stability.md), "12 GB model" | YFD13 | D7.11, YED7, YED8, XZD16, XZD18 (staged) |
| 16 GB model (the owner's phone) | [fps/06](../../research/fps/06-memory-and-platform-stability.md), "16 GB model (the owner's phone)" | YFL2 | D10.14, D10.15, D18.44, D1.10 |
| Banana Native (Ocarina) | [fps/notes/cross-pacing-measurement](../../research/fps/notes/cross-pacing-measurement.md), "Banana Native (Ocarina)" | YFD14, YFD15, YFD16, YFD17, YFD18 | D7.33, D7.34, D18.23, D3.14, YAD18 (staged) |
| Open questions | [fps/notes/ocarina-banana-state](../../research/fps/notes/ocarina-banana-state.md), "Open questions" | YFD19, YFO2 | D3.23, D18.26, D5.19, O9.1, O9.2, D18.3 |
| 9. Drivers and mesh shaders | [fps/notes/prior-ocarina](../../research/fps/notes/prior-ocarina.md), section 9 | YFD20, YFD21, YFD22 | D3.7, D3.9, D3.4, D3.21, L3.25, D11.13, D12.26, D18.13, B4.13 |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| YFD4 | With Keep cave walls on, the owner's phone spent 36–42 ms of encoder CPU a frame in dense frames, and fences still flashed. | [F7] | report | [fps/01](../../research/fps/01-action-plan.md), section 2.2 | link 6; a CPU cost beside D6.5's GPU cost; input to the flicker A/B (O9.3) |
| YFD7 | PR #700's Odin 2 runs (Turnip, 27 Nov 2026): MemAvailable 0.7–1.0 GiB at the Lon Lon Ranch arrival in the killed runs, 595 and 851 MiB lowest in the two passing ones; median fps after the first minute 20.7–26.0 killed, 21.8–23.6 passing; total PSS peak 7.8–8.2 GB in both. Qualcomm's system driver was "not checked"; the fix "removes the arrival spike, not the baseline". | [other] (AYN Odin 2) | report | [fps/06](../../research/fps/06-memory-and-platform-stability.md), section 3.1 | link 18; refines D7.11 |
| YFD12 | On the owner's phone the game's memory in swap grew by 3.2 GiB across one minute that included about 7 s in the background (the log cannot say how much the switch caused). | [F7] | report | [fps/06](../../research/fps/06-memory-and-platform-stability.md), section 3.5 | link 18; with D7.23's background kill: stay in the game |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|
| YFO1 | Why each Banana Native session on the phone ended | `adb shell dumpsys activity exit-info dev.nxnative.android.f7` right after the exit (run A and every later run) | Chromebook, wireless adb | lmkd against the map limit against a user stop (O18.4) |
| YFO2 | What Draw distance 150 and 80 give in fps on an Adreno 830 (only draw counts and Adreno 840 times exist) | Run A's settings, then the same route at Medium and Short, one per cool start, `f7 bench` | Cool starts, build 4 | Whether C6.2's frame-rate profile buys 30 outdoors here |

## Corrections found

- `research/fps/notes/prior-ocarina.md`, section 9, row prior-ocarina-106 ("the phone is on Android 17 / One UI 9 (F966U1UEUCCZIH, then F966U1UESECZK2)") is still marked "current"; the phone runs One UI 8.0 on Android 16 (D10.1).
- `banana/patches/0003-Banana-Native-F7-compile-less-at-once-when-the-phone.patch` says "lmkd closed the game" for the earlier F7-build session's save load (1 Dec), while chain D5.12 and D18.44 record a close by Android with no crash line and memory as the inferred cause; the patch's message is the stronger claim (no `exit-info` was read).
