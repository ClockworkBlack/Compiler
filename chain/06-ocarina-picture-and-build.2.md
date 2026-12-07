# Link 6, page 2: Ocarina's picture, and the F7 build of Banana Native, continued

Page 2 of [link 6](06-ocarina-picture-and-build.md), whose first page holds the question, what the link rests on and the earlier lines. Lines here continue link 6's numbering (`python3 kit/f7.py chain next 6` gives the next free IDs) and are never moved to another page.

## Data

| ID | Fact | Label | Source |
|---|---|---|---|
| D6.45 | Owner's Fold 7, Ocarina on Banana Native F7 build 4, second session of 2 Dec 2026: 197 `took … ms (prewarm)` lines (logging limit 200), all graphics-pipeline cache misses, 52–1,538 ms each, median 126 ms, 35.5 s in all, over half the prewarm list's 65.3 s; thermal status 2 throughout, CPU caps 960 / 1,017 to 2,400 / 2,438 MHz | [F7] | [research/12-fold7-heat-fix/03-runner-cool-profile](../research/12-fold7-heat-fix/03-runner-cool-profile.md), section 5; [2 Dec log](../research/12-fold7-heat-fix/logs/2026-12-02-162444-fold7-oot-hot-start-closed-for-memory.log), line 1249 |
| D6.46 | Owner's Fold 7, 1 Dec 2026 log (Banana Native test build `775548b`, Keep cave walls on), ten heavy five-second windows (lines 1342–1591; status 4, GPU 160–222 MHz, CPU caps 1,363 / 1,401 to 1,996 / 1,958 MHz, 2,409–3,134 draws): encoder thread on a core 48.2–74.7 ms a frame, over 50 in nine; replay thread 43.0–72.2 ms. Refines D6.33: the per-call cost measured in all ten heavy windows of 1 Dec. Refines D18.103: all ten heavy windows, three of them at lower caps. | [F7] | [research/12-fold7-heat-fix/evidence/L4-where-the-runner-uses-the-cpu-and-the-cool-profile](../research/12-fold7-heat-fix/evidence/L4-where-the-runner-uses-the-cpu-and-the-cool-profile.md), "Found by the re-check"; [1 Dec log](../research/12-fold7-heat-fix/logs/2026-12-01-233021-fold7-oot-banana-f7.log), lines 1342–1591 |
| D6.47 | In the same ten heavy windows of the owner's 1 Dec 2026 log, the encoder's `passes` group took 28.41–41.33 ms a frame, 55.1–61.9 % of the encoder's time on a core: 1,370–1,819 calls a frame at 20.2–26.5 µs a call (median 22.2) | [F7] | [research/12-fold7-heat-fix/evidence/L4-where-the-runner-uses-the-cpu-and-the-cool-profile](../research/12-fold7-heat-fix/evidence/L4-where-the-runner-uses-the-cpu-and-the-cool-profile.md), "Found by the re-check"; [1 Dec log](../research/12-fold7-heat-fix/logs/2026-12-01-233021-fold7-oot-banana-f7.log), lines 1342–1591 |
| D6.48 | Owner's Fold 7, 1 Dec 2026 log (test build `775548b`): its one `replay up to frame` line over the heavy scene, line 1419, averages 1,211 draws and 333 render passes a frame over frames 1,501–1,800, which start in menus and save load (43 draws to frame 1,613); heavy windows begin near frame 1,700 (2,751 draws at 1,702). Log ends at frame 1,910 | [F7] | [research/12-fold7-heat-fix/evidence/L4-where-the-runner-uses-the-cpu-and-the-cool-profile](../research/12-fold7-heat-fix/evidence/L4-where-the-runner-uses-the-cpu-and-the-cool-profile.md), "Found by the re-check"; [1 Dec log](../research/12-fold7-heat-fix/logs/2026-12-01-233021-fold7-oot-banana-f7.log), lines 1419, 1590 |
| D6.49 | Run E on the owner's phone (4 Dec 2026, cooler, thermal status 0, Keep cave walls on: `DM_VK_OQ_SPLIT_PASS=1` on log line 18, at the default split spacing, which the log does not print), village view, log lines 12994–14549: the 15 `replay up to frame` lines read 907–912 render passes a frame (median 909) at 3,076–3,091 draws. Refines D11.62: the split's range and the render passes over the whole stretch. | [F7] | [research/12-fold7-heat-fix/evidence/L4-where-the-runner-uses-the-cpu-and-the-cool-profile](../research/12-fold7-heat-fix/evidence/L4-where-the-runner-uses-the-cpu-and-the-cool-profile.md), "Found by the re-check"; the run E log, lines 12994–14549 |
| D6.50 | In the same stretch of run E (owner's phone, 4 Dec 2026, village view, log lines 12994–14549) the 76 `occlusion flips` lines say Keep cave walls' occlusion split closed 781.5–798.8 render passes a frame (median 790.45). | [F7] | [research/12-fold7-heat-fix/evidence/L4-where-the-runner-uses-the-cpu-and-the-cool-profile](../research/12-fold7-heat-fix/evidence/L4-where-the-runner-uses-the-cpu-and-the-cool-profile.md), "Found by the re-check"; the run E log, lines 12994–14549 |
| D6.51 | In run E's village stretch (owner's phone, 4 Dec 2026, log lines 12994–14549) the pace-cost "passes" count, 1,814–1,832 calls a frame, is twice the render passes a frame (2 × 909 = 1,818): two render-pass calls a pass. | [inferred] | [research/12-fold7-heat-fix/evidence/L4-where-the-runner-uses-the-cpu-and-the-cool-profile](../research/12-fold7-heat-fix/evidence/L4-where-the-runner-uses-the-cpu-and-the-cool-profile.md), "Found by the re-check"; the run E log, lines 12994–14549 |
| D6.52 | Every stored Ocarina log of the owner's phone (Banana Native F7, driver `0x80320027`; 1, 2 and 3 Dec 2026, runs A and E of 4 Dec and run A2 of 5 Dec) prints `[auto] DM_VK_PUSH_AFTER_SET=1 because driver_id=8` and `draw path: push descriptors yes (32)`: every session ran with PR #661's workaround on, on a driver with the 32 push descriptors behind #661's pattern. Refines D6.16: every stored session, not only the 23:30 one, had the workaround on. | [F7] | [objects/01](../research/objects/01-symptoms-causes-fixes.md), section 3.1; the stored logs' lines 160 and 164 (162 and 166 on 2 Dec) |
| D6.53 | Texture pool reads work on the owner's phone's driver `0x80320027` (Banana Native F7, Ocarina): the stored 1 Dec 2026 log's `texture pool reads:` line has 1 readback and 0 IDs (line 965); the 2 Dec log has 302 readbacks and 2,221 IDs (28 images, 78.9 MiB), then 602 and 3,879 (29 images, 80.6 MiB), 4 images evicted and read again (lines 1153, 1222). | [F7] | [objects/01](../research/objects/01-symptoms-causes-fixes.md), section 4.1; the stored logs' `texture pool reads:` lines |
| D6.54 | On the owner's phone (Banana Native F7, Ocarina, driver `0x80320027`) the last `texture pool reads:` line of run A (4 Dec 2026) reads 51,902 readbacks and 444,401 IDs (107 images, 153.6 MiB), of run E 62,102 and 438,870 (38 images, 98.6 MiB), none evicted and read again; run A2 (5 Dec) 38,401 and 318,600 (29 images, 83.7 MiB), 3 evicted and read again. | [F7] | [objects/01](../research/objects/01-symptoms-causes-fixes.md), section 4.1; the stored logs' `texture pool reads:` lines (run A 17311, run E 14557, run A2 9987) |
| D6.55 | None of the six stored Ocarina logs of the owner's phone (Banana Native F7: 1, 2 and 3 Dec 2026, runs A and E of 4 Dec, run A2 of 5 Dec) has issue #267's line `has no view of shape 0x9` (a 3D texture read as a 2D array); no stored record says any of these sessions reached Castle Town. Refines D6.16: rank 4's log line is absent from every stored session. | [F7] | [objects/02](../research/objects/02-gold-flash.md), section 4.4 |
| D6.56 | Banana Native's flush-to-zero compile fix (since v0.2.6) is active on the owner's phone: every stored Ocarina log of the F7 build (1 Dec 2026 to run A2 of 5 Dec, six logs; run A of 4 Dec at line 237) has one line `vk-replay: started with the game's FPCR 0x1000000, the host's (0) set`. | [F7] | [objects/02](../research/objects/02-gold-flash.md), section 4.5 |
| D6.57 | Banana Native PR #660 (merged 30 Nov 2026, after v0.3.54) makes depth, opaque, discarding, multi-target, small-target and memory-writing draws wait up to 200 ms for their pipeline: on an AYN Odin 3 the draws skipped per fresh-cache run fell from 6,109–22,634 to 1,655–3,531; blended full-size draws (particles, decals, overlays) are still skipped until built. On v0.3.50 such a start showed a white veil over the whole scene for 20–30 s, which v0.3.51's kept-texture rule (#466) removed. Refines D6.22: the skipped-draw counts with and without the waits. | [8E] (AYN Odin 3) | [objects/01](../research/objects/01-symptoms-causes-fixes.md), section 2.2 |
| D6.58 | Ocarina's compute pipelines took 1–4.5 s each to compile on Qualcomm drivers (Banana Native's notes). Banana Native PR #697 (merged 30 Nov 2026) builds graphics pipelines first: on an AYN Odin 3 (Adreno 830) with the system driver and a fresh cache, 4 against 4 runs, the worst frame after a scene opens fell from a median 21.7 s to 4.5 s (without PR #660's waits). Refines D6.22: the gain without the waits, 21.7 to 4.5 s. | [8E] (AYN Odin 3) | [objects/01](../research/objects/01-symptoms-causes-fixes.md), section 2.3 |
| D6.59 | Banana Native v0.3.13 (12 Nov 2026) fixed see-through objects and black-line flicker: before it, both draws of the same mesh command list took the depth pass's output, so Qualcomm's driver refused the colour pipeline (`-13`) and objects turned see-through, while Turnip drew garbage. A Turnip player on an Adreno 740 confirmed the flicker gone (#180); no player has confirmed the Qualcomm see-through case | [doc]; [other] (Adreno 740) for the confirmation | [objects/01](../research/objects/01-symptoms-causes-fixes.md), section 6 |

## Logic

| ID | From | Therefore |
|---|---|---|

## Conclusions

| ID | From | Conclusion | Status |
|---|---|---|---|
| C6.7 | L6.14, L7.36 | Keep Automatic settings off; judge Ocarina by the late-frame floor, not report 12's pass test | **Partly replaced by C7.8, D5.193, D5.195: report 12's cap rows became notes on 5 Dec, and its test is kept beside the late-frame test; keeping Automatic settings off stands.** Was: "holds (5 Dec)" |

## Settings: what can be changed without building anything

| ID | Setting | Where | Effect | State | From |
|---|---|---|---|---|---|

## Builds: what could be made, and what would prove it

| ID | Build | Rests on | Proof | Status |
|---|---|---|---|---|

## Where the detail is

| ID | Topic | Read | What is there |
|---|---|---|---|
