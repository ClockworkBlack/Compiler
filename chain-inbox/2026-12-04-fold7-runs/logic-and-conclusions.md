# Logic, conclusions and what they change in the chain

Staged for the chain (see [README.md](README.md)). The data IDs are in [data.md](data.md). Chain IDs (C5.13, O9.1 and so on) are the lines of `chain/` on branch `ccr-6bbf6e39-nm2dsy` as read on 3–4 December.

## Logic

| ID | From | Logic |
|---|---|---|

## Conclusions

| ID | From | Conclusion | Status |
|---|---|---|---|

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
