# Logic, conclusions and what they change

Staged for the chain (see [README.md](README.md)). Data IDs (HD) are in [data.md](data.md). RD, RL, RC and RO are the staged run data in [../2026-12-04-fold7-runs/](../2026-12-04-fold7-runs/README.md); GD, GL, GC, GO and GX are the first Gemini round in [../2026-12-04-gemini-research/](../2026-12-04-gemini-research/README.md). Chain IDs (O9.1, C5.13 and so on) are the lines of `chain/` on the chain's branch, as the runs folder names them.

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|

## Conclusions

| ID | Conclusion | From | Status |
|---|---|---|---|
| HC5 | Do not adopt Gemini's skin model; the measured cool-down and the run E reading are the model for now | HL3, HL4 | Holds |

## What this changes

### Chain lines

| Chain line | Change | From |
|---|---|---|
| O9.1 | **Add**: status trips at 40, 42, 45 °C and clears about one threshold lower (MODERATE at about 40 °C, measured twice; SEVERE still set at 42.0; LIGHT between 38.4 and 37.2); the 38 °C slot is LIGHT's clear point, not a trip | HD21, HD22 |
| C5.4 | **Refine**: fps is censored only in the house (held at 30); the porch never reaches its 20 cap, so fps is valid there | HD44, HL6 |
| C5.13 | **Refine** (on top of the earlier rounds): caps below the top pair appear from headroom 0.64; most at 0.74–0.80; at status 1 in run E they returned to the top | HD17 |
| C11.5 | **Add**: `max_clock_mhz` and `/sys/kernel/gpu/gpu_max_clock` give the GPU cap in MHz including Samsung's own cap; `max_gpuclk` is in Hz; `gpuclk` is denied by a vendor label, not by file mode | HD54, HD55 |
| S5.1 | **Correct**: the cooler sat over the chip half (BAT is that half's cell); the chip cooled, SKIN did not follow. Add the teardown's air gap and missing vapor chamber | HD10–HD13, HL1 |
| O9.11 | **Add**: `dumpsys activity cao` exists on Android 16; `/proc/vmstat` gives swap I/O; zram0 sysfs is closed to the shell by AOSP | HD56, HD60, HD70 |

### Staged run data (../2026-12-04-fold7-runs)

| Line | Change | From |
|---|---|---|
| RD3 | **Answered**: the 38.7 °C status 1 was a hold after a trip at 40 °C | HD21–HD23 |
| RD19 | **Add**: the save-load rise started from about 36 °C; the CPU caps fell from the load on, the GPU cap fifteen seconds in | HD14 |
| RD28, RD34, RL9 | **Add**: the camera-side back is the chip half; BAT is that half's cell, SUBBAT the far one | HD10, HD11 |
| RL3, RD26 | **Refine**: the logged cool-down is one slow decay (τ about 4–9 min depending on the floor); the battery's τ is about 12–13 min | HD15, HD16 |
| RL5, RC3 | **Confirm**: GPU ms is GPU work, not the VSync wait | HD43 |
| RO2 | **Replace** the plan with HO5 (per-scene windows, fixed route timing, home-screen gate, charge ending ≥ 60 min before) | HL6–HL9 |
| RO7 | **Add**: none of the kit's parsers needs the `--model` flag; the kit's thermal parser already reads the current HAL block | HD63, HD69 |

### The first Gemini round (../2026-12-04-gemini-research)

| Line | Change | From |
|---|---|---|
| GD9, GO7 | **Partly answered**: MODERATE clears at about 40 °C (twice); SEVERE and LIGHT still to time | HD22 |
| GD16, GD27, verify-T1 N6 | **Wording**: pa2q is the Galaxy S25+, not the S25 Ultra | HD30 |
| GD17, GO10 | **Add** the A25 5G line (third phone with SKIN = max(SKINF, SKINB)); capture by text, not tag or level; SIOP values are processed | HD2–HD5 |
| GD20, GO5 | **Add** the full cipher details and the missing piece (file location) | HD24–HD28 |
| GD58, GO4 | **Upgrade** to [doc]: CDD 16 [7.1.4.6/H-1-4], conditional on `graphics.gpu.profiler.support`; add `dumpsys gpu --gpuwork` and the `failed_ftrace_events` check | HD52, HD53, HD50 |
| GO1 | **Add**: `dumpsys batterystats --usage`, not `--model`; performance_hint shows targets only | HD63, HD66 |
| GO14 | **Refine** with HO5 | HL6–HL9 |
| GX64 | **Narrow**: the developer-driver key alone cannot swap the driver | HD67 |
