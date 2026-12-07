# research/adreno-830, link 11: the power note's governor, throttling and observability findings, and the horizon note's last sections

> A frozen copy of the rows below, taken on 6 Dec 2026 so that folds running at the same time do not move them. The slice's meta block and notes are in `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link11-02.md`.

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| UFD7 | Same source, `adreno_gen8_gmu.c` lines 928–940 and 2721: with battery current limiting on (the A830 entry has `ADRENO_BCL` and `.bcl_data = 1`), the GPU's microcontroller is set to throttle the GPU in three steps, 25 %, 58 % and 75 %; the current levels that trigger each step are not in this source. | [doc] | src | [adreno-830/notes/performance-power-observability](../../../../../research/adreno-830/notes/performance-power-observability.md), "DCVS and the power machinery that sets the clock", under Cited Findings | link 11; adds to D11.49 (three battery current-limit levels also point at the GPU's cooling device): a second throttle path that `max_gpuclk` does not show [inferred] |
| UFD15 | Search snippets (no page opened) say Snapdragon Profiler offers "over 150 different hardware performance counters in 22 categories" and CPU real-time metrics "only for rooted devices"; its current version and whether it works without root on this phone are unknown. | [lead] | report | [adreno-830/notes/performance-power-observability](../../../../../research/adreno-830/notes/performance-power-observability.md), "Reading the GPU without root over adb", under Gaps | link 10; adds to D10.34 (its power profiling needs root); needs Qualcomm's own documentation |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|
| UFL2 | Qualcomm extractions for A8xx came about every two to three weeks (891.11 on 23 Oct as the horizon note dates it, 891.14 on 6 Nov, 891.17 on 24 Nov: 14 and 18 days apart), so another before the new year is likely, still a community package; it changes nothing for run A, which stays on the system driver. | D12.47, L3.22 | link 12 (D12.47) |
