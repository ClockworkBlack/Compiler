# research/13-measurement-gaps, link 5: error bars on the heat numbers and the CPU's share of the heat

> **Slice:** `research-13-measurement-gaps-link5` · **Prefix:** `XG` · **Sections:** 5 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 1 of 2 data lines (as staged: 3 of 17)

> **Folded into the chain on 6 Dec 2026:** XGD1 is chain D5.225; XGD2 is D5.226; XGD3 is not folded: the kit it describes changed on 5 Dec (D7.54); XGD4 is D7.65; XGD5 and XGD7 are D20.80; XGD6 is D7.66; XGD8 is D5.227; XGD9 is D5.228; XGD10 is D5.229; XGD11 is D20.62, L20.28; XGD12 is D5.230; XGD13 is D10.104; XGD14 is D5.231; XGD15 is D5.232; XGD16 is D18.103 (verified: seven samples; the claims ledger now says seven too; three of the seven windows had CPU caps 1,785 / 1,689, not 1,996 / 1,958); XGD17 is D10.141. XGL1 is L5.54, D5.112, L11.34; XGL2 is L5.74; XGL3 is L7.41; XGL4 is L5.75. XGO1 is answered by D5.199 and D5.223 (M24.3); XGO2 is O10.21; XGO3 is O18.12. The section "Levers" is cited from M24.3.

The fourth 1 Dec log's eleven heavy windows contradict D5.5: the windows marked 160 MHz read 210–305 ms (D5.5 has 285–305) and those marked 222 MHz 209–346 ms (D5.5 has 209–211), so the "about 20 fps at full clock" projection is only bounded at 28–64 ms and 30 fps is not excluded. The same log puts the runner's two frame threads at 43.0–48.1 and 48.2–62.9 ms of core time a frame with the CPU capped near 2 GHz, a CPU limit of about 16–21 fps in that scene whatever the GPU does. The rest is statistics for the kit's verdicts (three runs per arm cannot reach p < 0.05; `compare()` names false winners 7–21 % of the time) and per-core watt estimates that rest on one unlabelled table.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| 2. Error bars: what to change in how numbers are stated | [research/13-measurement-gaps/README](../../research/13-measurement-gaps/README.md), section 2 | XGD1, XGD2, XGD7, XGD8, XGD9, XGD10, XGD11 | D5.5, D5.9, D5.18, D7.15 |
| 3. The CPU side of the heat budget | [research/13-measurement-gaps/README](../../research/13-measurement-gaps/README.md), section 3 | XGD12, XGD16, XGD17 | D5.31, D10.28, D10.51, D5.37 |
| Error bars on derived numbers | [research/13-measurement-gaps/claims-ledger](../../research/13-measurement-gaps/claims-ledger.md), "Error bars on derived numbers" | XGD1, XGD3, XGD4, XGD5, XGD6, XGD10 | D5.18, D7.14, D7.15 |
| The CPU side of the heat budget | [research/13-measurement-gaps/claims-ledger](../../research/13-measurement-gaps/claims-ledger.md), "The CPU side of the heat budget" | XGD12, XGD13, XGD14, XGD15, XGD16, XGD17 | D15.2, D10.51 |
| Levers | [research/13-measurement-gaps/notes/gap-error-bars](../../research/13-measurement-gaps/notes/gap-error-bars.md), "Levers" | XGD3, XGD4, XGD8, XGO3 | D5.37 (fixed performance mode), O9.1 |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| XGD3 | The kit (`kit/f7kit/stats.py`, read 4 Dec): `compare()` calls "A wins" or "B wins" when the medians differ by more than 5 % and by more than the larger interquartile range, and adds "fewer than 3 runs per arm, treat as a hint" under 3 runs; `REPEAT_METRICS = ("median_fps", "low1_fps")`; `FLOOR_MIN_MINUTES = 20`; no Wilson interval or late-event count exists in `floor_test()`. | [doc] | repo | [research/13-measurement-gaps/notes/gap-error-bars](../../research/13-measurement-gaps/notes/gap-error-bars.md), "Levers" | link 7; beside D7.14; STATE open item 5 |
| XGD7 | Two passing runs of two bound the share of failing sessions only below 78 % (95 %). | [inferred] | report | [research/13-measurement-gaps/README](../../research/13-measurement-gaps/README.md), section 2 | link 7; FPS 07 section 5's "two passing runs" is not a verdict |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|
| XGO1 | Whether Samsung holds Banana Native's CPU near 2.0 GHz on a cool phone | `adb shell 'cat /sys/devices/system/cpu/cpufreq/policy*/scaling_max_freq; dumpsys thermalservice \| grep -m 1 "Thermal Status"'` idle, then 30 s after the game is in front; 1996800 and 1958400 at status 0 confirm the ceiling | The phone, cool | XGL2: whether the CPU or the GPU limits Ocarina outdoors |

## Corrections found

- `research/13-measurement-gaps/claims-ledger.md`, "The CPU side of the heat budget", `cpu-heat-24`: says the frame-thread times come from "six samples" in log lines 1402–1591. The log has seven such samples in those lines (1402, 1445, 1465, 1519, 1547, 1575, 1591); the range 43.0–48.1 and 48.2–62.9 ms stands. Staged as XGD16.
