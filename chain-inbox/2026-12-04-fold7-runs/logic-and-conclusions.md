# Logic, conclusions and what they change in the chain

Staged for the chain (see [README.md](README.md)). The data IDs are in [data.md](data.md). Chain IDs (C5.13, O9.1 and so on) are the lines of `chain/` on branch `ccr-6bbf6e39-nm2dsy` as read on 3–4 December.

## Logic

| ID | From | Logic |
|---|---|---|
| RL1 | RD1, RD3, RD8, RD9 | Samsung's clock cuts begin at about 38 °C skin (headroom 0.77), inside thermal status 0: the CPU caps step down from 0.73 to 0.78 and the GPU cap falls to 900–967 MHz by 0.80. Thermal status lags the cuts; it says less about the clocks than headroom does |
| RL2 | RL1, RD8, RD15 | The 1,996 / 1,958 MHz pair seen at status 0 is the step of a warm skin (headroom about 0.80), not a fixed ceiling for the app: below 0.73 the same app got 3,532 / 4,473 |
| RL3 | RD19, RD26, RD17, RD35 | The skin value follows the chip's load within seconds: +0.13 headroom (about 4 °C) 10 s after the save loaded, and 45 to 36 °C within 3 min of stopping. A start at 0.70 buys about a minute under this game's load, and a fast READY after stopping does not mean the whole body is cool (RD17) |
| RL4 | RD21, RD31, RD30 | In Link's house at a 30 cap the cooler turned status 3 and 22 fps into status 0 and 29–30 fps. That part of run E came before the AC minutes; its start was cooler (0.60 against 0.70) |
| RL5 | RD22, RD32 | The village view is limited by work, not heat: at status 0 with every clock at its top it still ran 12 fps, with 48.5 ms of GPU and about 43 ms of host CPU a frame. Run A's 76 ms at 734 MHz scales to 46.5 ms at 1,200; the cool measurement read 48.5, 4 % more, with about 160 fewer draws: the scaling by clock holds to within a few per cent, short of the full step, as the cycles a frame rise 4–8 % with the clock ([SD2](../2026-12-04-sonnet-max-research-village-encoder/README.md)). (Corrected 4 Dec from "which the cool measurement confirms: the scaling by clock holds") |
| RL6 | RD12, RD14, RD15, RD16 | The owner's charger warms the battery only to 33–34 °C at 16 W, and 15 min unplugged brings it within 5 °C of the room. Truly rested, the phone sits near headroom 0.47 (29 °C skin), about 7 °C below the 0.70 start mark |
| RL7 | RD7, RD24, RD37, RD5 | Memory runs short in every session: about 5 GiB of the game goes to compressed swap and MemAvailable falls to 1.1–1.3 GiB; a restart does not empty the swap (4.7 GiB stayed). Compressing memory is CPU work beside the game |
| RL8 | RD23, RD37, RD10 | The floor that follows the frame (build 4) sits at 100 % in every play window, because these frames always miss their slot; only at the title screen does it drop to 0 |
| RL9 | RD33, RD34, RD28 | The cooler in Intelligent mode chilled the battery cell under it to 16–19 °C, 1–5 °C below the room, with no water on the glass at 20.6 °C. A colder mode or a humid room moves that toward the dew point |
| RL10 | RD11 | The warm-up is done on this install: compiles were not a heat source in runs A and E |

## Conclusions

| ID | From | Conclusion | Status |
|---|---|---|---|
| RC1 | RL3, RL6, RD17 | Keep the start check (thermal 0, headroom 0.70 or less, GPU cap 1,200, battery 35 °C or less) as "cool enough". For a paired comparison start both arms from the same state, read at the title screen after it settles | Holds |
| RC2 | RL4, RL9 | Use the cooler for play, in Intelligent mode, on a firmer mount: it held light 3D rooms at 30 fps from a cool start | Holds for one run; the clean repeat (AC off, firm mount, same start) is open (RO2) |
| RC3 | RL5 | The village view at Draw distance Auto cannot hold 20 fps on this phone however cool it is. The next lever is less work a frame (Draw distance, shadows), not more cooling | Holds |
| RC4 | RL2, RL1 | Read the start check's CPU rule as "a first number of 3.5 on the overlay means a rested skin; 2.0 means a warm one", and gate on headroom, not the CPU pair | Proposed |
| RC5 | RL7 | Treat memory as a standing heat source: note MemAvailable and swap at the start of every run, and test RAM Plus off (RO6) | Proposed |

## What this changes in the chain (for the session that merges it)

| Chain line | Change | From |
|---|---|---|
| O9.1 | **Answered**: light 40, moderate 42, severe 45, critical 47 °C (headroom 0.83, 0.90, 1.0, 1.07), exactly as predicted; Samsung's sensor status 1 from about 38 °C | RD1, RD3 |
| D5.38 | Add the full table beside the severe line | RD1 |
| C5.13 | **Reword**: "policy, not heat" is wrong; the 2.0 GHz pair is the warm-skin step (headroom about 0.80); a rested phone gets the top clocks | RL2 |
| C5.12 | **Correct** "restart the phone (it empties the swap)": it did not (4.7 GiB stayed) | RD7 |
| C5.8 | **Answered**: a warm-up has finished (4.7 s, then 3.5 s) | RD11 |
| O9.2 (run A) | **Done** from a 0.70 start (not a rested one): status 2 at 35 s, status 3 at 3 min, held 27 min; house 22 fps, village 12 fps | RD18–RD26 |
| O9.8 (run E) | **First run**: house 29–30 fps at status 0; village 12 fps at status 0 with top clocks; confounded by the AC and the slipping mount | RD28–RD37 |
| O9.5 | Partly answered: the floor that follows the frame sits at 100 % in play; its cost is still unmeasured (run B) | RL8 |
| L11.3 | **Close, not confirmed** (corrected 4 Dec): dense views 38–45 ms predicted, 48.6 ms measured at 1,200 MHz (8 % over); GPU time follows the clock to within 4–8 %; the GPU alone allows 20.6 fps there, but the frame ran 12, set by the host. Detail: [the sonnet folder](../2026-12-04-sonnet-max-research-village-encoder/README.md), "Compared with the chain" | RL5, SD2, SL1, SL2 |
| C5.4 | Refine: 30 in light 3D rooms holds with the cooler; 20 outdoors fails at Draw distance Auto whatever the cooling | RL4, RL5 |
| S5.1 | Correct the cooler's mode names (Overclocking default, Intelligent, Silent, Custom), its magnetic plate, the slipping mount, and the battery chilled to 16 °C | RD40, RD30, RD33 |
| C11.5 | Correct: the GPU's thermal level (`thermal_pwrlevel`) is readable over adb; only the clock (`gpuclk`) is not | RD4 |
| O9.11 | Partly answered: kernel 6.6.57-android15-8, 4 KB pages, zram about 20 GiB, GameNative listed with game modes | RD4, RD5 |
