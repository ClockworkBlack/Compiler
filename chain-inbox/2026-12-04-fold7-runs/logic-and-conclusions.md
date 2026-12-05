# Logic, conclusions and what they change in the chain

Staged for the chain (see [README.md](README.md)). The data IDs are in [data.md](data.md). Chain IDs (C5.13, O9.1 and so on) are the lines of `chain/` on branch `ccr-6bbf6e39-nm2dsy` as read on 3–4 December.

## Logic

| ID | From | Logic |
|---|---|---|
| RL1 | RD1, RD3, RD8, RD9 | Samsung's clock cuts begin inside thermal status 0: the CPU caps step down from 0.73 to 0.78 and the GPU cap falls to 832–967 MHz by 0.80 in the house, but stayed at the top at 0.83–0.94 on run E's porch (GPU 1,200 on 73 of 89 lines, the top CPU pair on 59): the scene's load moves them too *(corrected 5 Dec: this began "at about 38 °C skin (headroom 0.77)", read 900–967 and called headroom a better guide than the status)* |
| RL2 | RL1, RD8, RD15 | The 1,996 / 1,958 MHz pair seen at status 0 came only in run E's house (0.73–0.80; at status 2–3 in run A), and is not a fixed ceiling for the app: below 0.73 the same app got 3,532 / 4,473 |
| RL3 | RD19, RD26, RD17, RD35 | The skin value follows the chip's load within seconds: +0.13 headroom (about 4 °C) 10 s after the save loaded, and 42 to 36 °C within 3 min of stopping. A start at 0.70 buys 10–35 s under this game's load (status 1 at +10 s, 2 at +35 s), and a fast READY after stopping does not mean the whole body is cool (RD17) |
| RL4 | RD21, RD31, RD30 | In Link's house at a 30 cap the cooler turned status 3 and 22 fps into status 0 and 29–30 fps. That part of run E came before the AC minutes; its start was cooler (0.60 against 0.70) |
| RL5 | RD22, RD32 | The village view is limited by work, not heat: at status 0 with every cap at its top it still ran 12 fps, an 84 ms frame. The GPU was busy 48.6 ms of it. The host's frame, the replay thread's recording, took 84 ms: 43 ms of its own CPU work and 41 ms waiting for the encoder thread, which ran 61 ms a frame on a core of its own. So the host, not the GPU, set the frame (RL11). *Reworded 4 Dec:* this line read "about 43 ms of host CPU", which is the replay thread's CPU alone and leaves out both the wait and the encoder. Run A's GPU time on the porch fell less than its clock rose: 81.4 ms at 660 MHz, 75.2 at 734, 64.5 at 900 (medians at each clock); scaled by the clock alone to 1,200 MHz those give 44.8–48.3 ms, and the cool run read 48.6, so the GPU clock explains most of the GPU's time a frame, not all of it: the cycles a frame rise 4–8 % from the lowest GPU step to the highest within one run and scene ([SD2](../2026-12-04-sonnet-max-research-village-encoder/README.md)). *Refined 5 Dec:* this said run A's "76 ms at 734 MHz scales to 46.5 ms", which "the cool measurement (48.5) confirms"; 76 ms is the median over caps of 607–900 MHz |
| RL6 | RD12, RD14, RD15, RD16 | The owner's charger warms the battery only to 33–34 °C at 16 W, and 15 min unplugged brings it within 5 °C of the room. After about 17 min at rest it read headroom 0.47 (29 °C skin), about 7 °C below the 0.70 start mark |
| RL7 | RD7, RD24, RD37, RD5 | Memory runs short in both play runs: about 5 GiB of the game goes to compressed swap and MemAvailable falls to 0.9–1.1 GiB; 4.7 GiB was in swap minutes after a restart (the 3 Dec warm-up's low was 2,671 MiB). Compressing memory is CPU work beside the game |
| RL8 | RD23, RD37, RD10 | The floor that follows the frame (build 4) sits at 100 % in every play window, because the span it judges (46–54 ms in the cooled house, recording start to GPU end) includes the CPU's recording; only at the title screen does it drop to 0 |
| RL9 | RD33, RD34, RD28 | The cooler in Intelligent mode chilled the battery cell under it to 15–19 °C, up to about 5.5 °C below the room, with no water on the glass at 20.6 °C. A colder mode or a humid room moves that toward the dew point |
| RL10 | RD11 | The warm-up is done on this install: compiles were not a heat source in runs A and E |
| RL11 | RD21, RD22, RD31, RD32, RD20 | On the porch the host sets the frame, hot or cool: the replay's recording was 82 ms at status 3 with CPU caps mostly at 1.7–2.0 GHz (161 of 191 lines) and 84 ms at status 0 with every cap at the top, about the frame each time (12.2 and 11.95 fps), so higher CPU caps did not shorten it; the GPU's 48.5 ms at 1,200 MHz alone would allow about 20 fps [inferred]. Half the recording is a wait for the encoder (39–41 ms), whose thread runs 58–61 ms a frame, more than half of it in pass calls (1,822–1,869 a frame; 909–933 render passes). In Link's house the split is smaller (a wait of 8–11 ms, an encoder of 17–22 ms), and on a cool phone the recording (34 ms) and the GPU (27 ms) are close. Taking the wait off the replay's path (the build-3 study's item 20, `banana/research/2026-12-02-build3/README.md`) would leave the encoder's 61 ms as the porch's limit, about 16 fps [inferred]. That item's log condition, an encoder drain of 10 ms or more where the recording exceeds GPU busy at status 2–3, is met by run A (porch and house); its other condition, the Keep cave walls decision, is not |

## Conclusions

| ID | From | Conclusion | Status |
|---|---|---|---|
| RC1 | RL3, RL6, RD17 | Keep the start check (thermal 0, headroom 0.70 or less, GPU cap 1,200, battery 35 °C or less) as "cool enough". For a paired comparison start both arms from the same state, read at the title screen after it settles | Holds |
| RC2 | RL4, RL9 | Use the cooler for play, in Intelligent mode, on a firmer mount: it held light 3D rooms at 30 fps from a cool start | Holds for one run; the clean repeat (AC off, firm mount, same start) is open (RO2) |
| RC3 | RL5, RL11 | The village view at Draw distance Auto cannot hold 20 fps on this build however cool the phone is. The next lever is less work a frame, on the host first: fewer draws and render passes (Draw distance) and the encoder wait (the build-3 study's item 20); then the GPU's (shadows). Not more cooling | Holds |
| RC4 | RL2, RL1 | Gate the start check on headroom, not the CPU pair: a first number of 3.5 on the overlay also showed at status 2 (E line 11738) *(corrected 5 Dec: this read 3.5 as a rested skin and 2.0 as a warm one)* | Proposed |
| RC5 | RL7 | Treat memory as a possible heat source (unmeasured): note MemAvailable and swap at the start of every run, and test RAM Plus off (RO6) | Proposed |

## What this changes in the chain (for the session that merges it)

| Chain line | Change | From |
|---|---|---|
| O9.1 | **Answered**: light 40, moderate 42, severe 45, critical 47 °C (headroom 0.83, 0.90, 1.0, 1.07), exactly as predicted; status 1 from 40 °C rising, held to about 38 °C cooling | RD1, RD3 |
| D5.38 | Add the full table beside the severe line | RD1 |
| C5.13 | **Reword**: "policy, not heat" is wrong; the caps follow the scene's load as well as the skin (the 2.0 GHz pair at status 0 only in run E's house); a rested phone gets the top caps | RL2 |
| C5.12 | **Correct** "restart the phone (it empties the swap)": it did not (4.7 GiB stayed) | RD7 |
| S10.8 | **Correct** its effect "Empties swap before the start": a restart left 4,706 MiB (RD7); closing the other apps and about five minutes brought it to 3,610 MiB at run A's first memory line (the notes' 1:33, the log's line 412). Read L7.8 and C10.5 again, which also lean on a restart before a session. `heat check`'s swap line was reworded on 4 Dec to match (no longer "Restart the phone") | RD7, RD24 |
| C5.8 | **Answered**: a warm-up has finished (4.7 s, then 3.5 s) | RD11 |
| O9.2 (run A) | **Done** from a 0.70 start (not a rested one): status 2 at 35 s, status 3 at 3 min, held 27 min; house 22 fps, village 12 fps | RD18–RD26 |
| O9.8 (run E) | **First run**: house 29–30 fps at status 0; village 12 fps at status 0 with top caps; confounded by the AC and the slipping mount | RD28–RD37 |
| O9.5 | Partly answered: the floor that follows the frame sits at 100 % in play; its cost is still unmeasured (run B) | RL8 |
| L11.3 | **Close, not confirmed** (corrected 4 Dec): dense views 38–45 ms predicted, 48.6 ms measured at 1,200 MHz (8 % over); GPU time follows the clock to within 4–8 %; the GPU alone allows 20.6 fps there, but the frame ran 12, set by the host. Detail: [the sonnet folder](../2026-12-04-sonnet-max-research-village-encoder/README.md), "Compared with the chain" | RL5, SD2, SL1, SL2 |
| L5.25 | **Read again**: on the porch at status 0, with the CPU caps at 3,532 / 4,473 MHz, the host's frame was 84 ms (12 fps), not the 20–24 fps of the Odin 3 note; the CPU side of a dense view gives about 12 here, not 20 | RL11 |
| C5.4 | Refine: 30 in light 3D rooms holds with the cooler; 20 outdoors fails at Draw distance Auto whatever the cooling | RL4, RL5 |
| S5.1 | Correct the cooler's mode names (Overclocking default, Intelligent, Silent, Custom), its magnetic plate, the slipping mount, and the battery chilled to 16 °C | RD40, RD30, RD33 |
| C11.5 | Correct: the GPU's thermal level (`thermal_pwrlevel`) is readable over adb; only the clock (`gpuclk`) is not | RD4 |
| B11.1 | **Built in part** (4 Dec): `heat check`, `heat wait` and `bench` read `thermal_pwrlevel` and `max_pwrlevel` each reading, named in MHz from the Fold 7's step table; `f7 doctor` keeps both answers. Still an idea: busy once a second, `gpu_clock_stats`, `thermal_time`, `ifpc_count`. Its open check is RO9 | RD4, RO9 |
| O11.2 | Partly answered: `max_pwrlevel` and `thermal_pwrlevel` are readable, `gpuclk` is not. No stored record says whether `max_gpuclk` is: `heat check` shows it (a "GPU clock cap" line if it is, the `thermal_pwrlevel` lines if not); add RO9 | RD4 |
| O9.11 | Partly answered: kernel 6.6.57-android15-8, 4 KB pages, zram about 20 GiB, GameNative listed with game modes | RD4, RD5 |
