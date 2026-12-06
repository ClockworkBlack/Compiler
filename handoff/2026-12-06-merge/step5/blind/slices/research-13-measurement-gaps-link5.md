# research/13-measurement-gaps, link 5: error bars on the heat numbers and the CPU's share of the heat

> A frozen copy of the rows below, taken on 6 Dec 2026 so that folds running at the same time do not move them. The slice's meta block and notes are in `chain-inbox/2026-12-04-queue/research-13-measurement-gaps-link5.md`.

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|
| XGO1 | Whether Samsung holds Banana Native's CPU near 2.0 GHz on a cool phone | `adb shell 'cat /sys/devices/system/cpu/cpufreq/policy*/scaling_max_freq; dumpsys thermalservice \| grep -m 1 "Thermal Status"'` idle, then 30 s after the game is in front; 1996800 and 1958400 at status 0 confirm the ceiling | The phone, cool | XGL2: whether the CPU or the GPU limits Ocarina outdoors |
