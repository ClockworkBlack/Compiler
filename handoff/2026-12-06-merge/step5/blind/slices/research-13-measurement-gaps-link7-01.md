# research/13-measurement-gaps, link 7: worked watt estimates for Ocarina and GTA V, and the GPU-clock levers

> A frozen copy of the rows below, taken on 6 Dec 2026 so that folds running at the same time do not move them. The slice's meta block and notes are in `chain-inbox/2026-12-04-queue-labels/research-13-measurement-gaps-link7-01.md`.

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|
| JEO1 | Whether Samsung holds GameNative's CPU near 2 GHz as it appears to hold Banana Native's (only Banana Native's caps were ever read). We expect the same clamp [inferred, no basis beyond Banana Native]. | `adb shell 'cat /sys/devices/system/cpu/cpufreq/policy*/scaling_max_freq'` with GTA V in front, as staged XGO1 does for Banana Native | phone, adb, a running GameNative game | Which of JED4 and JED5 applies to GTA V |
