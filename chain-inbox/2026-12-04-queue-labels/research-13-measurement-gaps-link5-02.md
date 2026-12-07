# research/13-measurement-gaps, link 5: the fact-checks of the error-bars and CPU-heat notes, and the GPU-clock trace recipe

> **Slice:** `research-13-measurement-gaps-link5-02` · **Prefix:** `JA` · **Sections:** 12 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 1 of 2 data lines (as staged: 14 of 28) (marked `src` or `repo`)

Read again in the stored 1 Dec 2026 log, the eleven heavy windows sort by camera view, not by the clock label: the four with 2,409–2,455 draws read 209–221 ms and the seven with 2,667–3,134 draws read 256–346 ms, the phone was unfolded after the eighth, and the CPU caps moved between 1,152 and 1,996 MHz across them (JAD2, JAD3); with the clock spread they put the throttled scene's GPU work at 33–77 million cycles a frame, against the chain's 46 million (D5.21). The kit's floor and A/B statistics are stricter or looser than they read: a 30-minute strict test fails runs whose late frames come in bursts almost always, and `compare()` names false winners on `low1_fps` under a cap (JAD21, JAD24). Most of the error-bar and CPU-heat facts were already staged (XG, XH, XJ, GM, GD lines); new here are Perfetto's own documentation for the long trace and its GPU poll (read at google/perfetto main), the Linux binding that makes `capacity-dmips-mhz` a Dhrystone figure, the Android 16 kernel and power-profile names, and Android's guarantee that a real-time headroom under 1.0 never comes with status 3. Outside studies (the prime core's SPEC lead, the DVFS model, the Java comparisons) could not be opened from here and stay `report`.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| Contradictions with the earlier reports | [research/13-measurement-gaps/notes/gap-error-bars](../../research/13-measurement-gaps/notes/gap-error-bars.md), "Contradictions with the earlier reports" | JAD1, JAD4, JAD5; nothing new for points 1, 3, 4, 6–10 (staged as XGD1, XGD2, XGD8, XGD9, XGD10, XGD6, XGD7, XGD5, XGD4) | D5.5, D5.21, D5.7, D5.34, D5.18, L7.2, D7.15, L7.19 |
| Dead ends | [research/13-measurement-gaps/notes/gap-error-bars](../../research/13-measurement-gaps/notes/gap-error-bars.md), "Dead ends" | JAO1, JAO4; nothing new otherwise: a list of pages that could not be opened | — |
| Open questions | [research/13-measurement-gaps/notes/gap-error-bars](../../research/13-measurement-gaps/notes/gap-error-bars.md), "Open questions" | JAO1, JAO2, JAO3, JAO4, JAO5; question 1 is staged as XGO3, question 6 is O9.1, question 8 is D5.52's calibration reading | O9.1, D5.52 |
| A. The 30-minute low-overhead trace (GPU clock, CPU clock, thermal, battery) | [research/13-measurement-gaps/notes/gap-gpu-clock-readers](../../research/13-measurement-gaps/notes/gap-gpu-clock-readers.md), "A. The 30-minute low-overhead trace (GPU clock, CPU clock, thermal, battery)" | JAD6, JAD7, JAD8; the push, stdin and background commands are staged as UGD17 and HD49 | D10.32, B10.4, O11.3 |
| E. Overhead and heat of tracing | [research/13-measurement-gaps/notes/gap-gpu-clock-readers](../../research/13-measurement-gaps/notes/gap-gpu-clock-readers.md), "E. Overhead and heat of tracing" | JAD9, JAL5 | — |
| 1. Verdicts | [research/13-measurement-gaps/notes/verification/gap-cpu-heat-budget.verify](../../research/13-measurement-gaps/notes/verification/gap-cpu-heat-budget.verify.md), section 1 | JAD10, JAD11, JAD12, JAD13, JAD14; the tuner's table is staged as TBD17 and XGD12, single-core watts as XGD14, the rail split as XGD15, the frame threads as XGD16 and GMD12, the shell's reads as GMD3 and XGD17 | D5.36, D5.31, D10.28 |
| 2. Statements as the final report should carry them | [research/13-measurement-gaps/notes/verification/gap-cpu-heat-budget.verify](../../research/13-measurement-gaps/notes/verification/gap-cpu-heat-budget.verify.md), section 2 | JAD10, JAD11, JAD13, JAL4; the rest restates section 1 (TBD17, XGD12–XGD17, GMD3, GMD7) | D5.36 |
| 3. New findings | [research/13-measurement-gaps/notes/verification/gap-cpu-heat-budget.verify](../../research/13-measurement-gaps/notes/verification/gap-cpu-heat-budget.verify.md), section 3 | JAD12, JAD15, JAD16, JAD17, JAD18, JAD19, JAO7; nothing new for 1 (command syntax), 5 (XGD17), 7 (`DM_VK_AFF_ALL` is run K of D5.31), 8 (the DOOM 2016 result is staged as YBD6) | D5.31, D10.18 |
| 4. Pages to keep out of the report, and leads not opened | [research/13-measurement-gaps/notes/verification/gap-cpu-heat-budget.verify](../../research/13-measurement-gaps/notes/verification/gap-cpu-heat-budget.verify.md), section 4 | JAO6; nothing new otherwise: the 5.2 SPEC figure for the performance core is the lead XHD3 | — |
| 1. Verdicts | [research/13-measurement-gaps/notes/verification/gap-error-bars.verify](../../research/13-measurement-gaps/notes/verification/gap-error-bars.verify.md), section 1 | JAD2, JAD3, JAD20, JAD22, JAD23, JAL1; the headroom scale and its sampling are staged as XGD10, GD3 and GD6 | D5.5, D5.18, D7.14 |
| 2. Statements as the final report should carry them | [research/13-measurement-gaps/notes/verification/gap-error-bars.verify](../../research/13-measurement-gaps/notes/verification/gap-error-bars.verify.md), section 2 | JAD2, JAD20, JAD22, JAD23, JAD24; the rest restates section 1 (XGD1, XGD2, XGD4–XGD6, XGD10) | D5.5 |
| 3. New findings | [research/13-measurement-gaps/notes/verification/gap-error-bars.verify](../../research/13-measurement-gaps/notes/verification/gap-error-bars.verify.md), section 3 | JAD3, JAD4, JAD21, JAD24, JAD25, JAD26, JAD27, JAD28, JAL1, JAL2, JAL3; nothing new for 7 (supports XGD4), 8 (GD3), 12 (XGD8), 13 (GD66) | D5.6, L7.2, D5.7 |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| JAD7 | Perfetto's `linux.sys_stats` source (google/perfetto main, read 5 Dec): `gpufreq_period_ms` (over 10 ms) reads, for an Adreno GPU, exactly `/sys/class/kgsl/kgsl-3d0/devfreq/cur_freq` and logs it in MHz; `devfreq_period_ms` walks `/sys/class/devfreq/`. Whether `traced_probes` may read those vendor-labelled files on a Samsung user build is unread (the note expects not, from Qualcomm's reference policy). | [doc] | src | [research/13-measurement-gaps/notes/gap-gpu-clock-readers](../../research/13-measurement-gaps/notes/gap-gpu-clock-readers.md), "A. The 30-minute low-overhead trace (GPU clock, CPU clock, thermal, battery)" | link 11; a second GPU-clock route beside D10.32's event; O11.3 |
| JAD27 | The GPU study behind the note's claim that GPU time need not follow the core clock (arXiv 1701.05308 v2, 2018) ran a desktop NVIDIA GTX 980 (Maxwell), 12 CUDA SDK 6.5 kernels, core and memory clocks each 400–1,000 MHz in 100 MHz steps (49 pairs); core clock barely moved three kernels' times and strongly moved three others. | [other] | report | [research/13-measurement-gaps/notes/verification/gap-error-bars.verify](../../research/13-measurement-gaps/notes/verification/gap-error-bars.verify.md), section 3 | link 11; the mechanism only, not its size on an Adreno 830; beside L11.3 |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|
| JAO1 | How Ocarina's GPU frame time scales with the Adreno 830's clock and bus steps (no study of Adreno frame time against clock was found) | One cool-start Banana Native F7 session that passes through two or three GPU caps in one scene, read from its pace lines | The phone, cool | Whether the 1/clock projection (XGD2, JAL1) holds, and its error's sign (JAD26) |
| JAO2 | How strongly late frames follow each other: the run length of late frames and the autocorrelation at 1 s and 10 s, in GameNative and in Banana Native | Frame intervals from one long `f7 bench` run per app; count runs of consecutive late frames | The phone, adb | The real width of every per-minute late share and how strict the strict test is (JAD21) |
| JAO3 | The session-to-session scatter of a late share from identical cool starts | Five sessions of one unchanged set-up, each from a cool start | The phone, several days | Whether any A/B under one cap step can be claimed (JAL6, JAD23) |
| JAO4 | Whether the Fold 7 exposes `current_avg`, the gauge's update period and the standard deviation of `current_now` at 1 s in a capped game (the gauge part is unknown) | `adb shell ls /sys/class/power_supply/battery/`; `f7 bench --sample-s 1` for 5 minutes | The phone, adb | Whether 1-second watt samples carry more than 5-second ones |
| JAO5 | Whether `cmd power set-fixed-performance-mode-enabled true` does anything on One UI 8 | Run it, read the CPU caps and GPU clock with a game in front, then set it back to false | The phone, adb | Whether A/B arms can run at fixed clocks (not for floor verdicts) |
| JAO6 | A per-core power curve for the 8 Elite's performance core near 2 GHz from a named device | Read Geekerwan's power-against-score chart for the performance core at the score it reaches near 2 GHz | A person watching the video | Replaces the tuner table's 0.45 W (XGD12) |
| JAO7 | Time at each CPU clock per cluster during a session | `adb shell 'for p in /sys/devices/system/cpu/cpufreq/policy*; do echo "$p"; cat $p/stats/time_in_state; done'` before and after a session | The phone, adb | Whether the 2 GHz ceiling held through play (C5.13) |

## Corrections found

- `research/13-measurement-gaps/notes/gap-error-bars.md`, table A rows 1 and 3 and claim 26: 346.3 × 222 / 1,200 is 64.07 ms (64.1, not 64.0), table A row 3's top clock is 1,538 MHz, not 1,536, and the dense view's full-clock range is 34–64 ms, not 38–64, if those windows may have run at 160 MHz (the fact-check's own figures; recomputed).
- `research/13-measurement-gaps/notes/gap-error-bars.md`, "Contradictions with the earlier reports", point 4: report 12's "borderline to 1.6 times over" is right for its own column, which is headed against 3.5 W (3.6 / 3.5 = 1.03, 5.6 / 3.5 = 1.60); the 0.9–1.9 applies to the 3–4 W range. XGD9 (staged) stands.
- `research/13-measurement-gaps/notes/gap-error-bars.md`, "Contradictions with the earlier reports", point 7: the note would replace FPS 02's "58 to 66 fps" with 47–64; the fact-check keeps 58–66 as the cautious target (JAL2).
- `research/13-measurement-gaps/notes/verification/gap-cpu-heat-budget.verify.md`, cpu-heat-24, and `claims-ledger.md`: "six samples" of the frame threads; the log holds seven in lines 1402–1591 (already recorded under XGD16).
