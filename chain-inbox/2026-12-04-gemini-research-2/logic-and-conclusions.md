# Logic, conclusions and what they change

Staged for the chain (see [README.md](README.md)). Data IDs (HD) are in [data.md](data.md). RD, RL, RC and RO are the staged run data in [../2026-12-04-fold7-runs/](../2026-12-04-fold7-runs/README.md); GD, GL, GC, GO and GX are the first Gemini round in [../2026-12-04-gemini-research/](../2026-12-04-gemini-research/README.md). Chain IDs (O9.1, C5.13 and so on) are the lines of `chain/` on the chain's branch, as the runs folder names them.

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|
| HL1 | The cooler already sat over the chip in run E, and the chip cooled (AP 43.0 → 29.8 °C). Yet SKIN stayed 1.9 °C above AP and above every sensor Android shows. So SKIN is not driven by AP alone: it holds memory (a filter or a hold) or uses inputs on the other side of the phone (the cover-screen half or the front), which the cooler does not reach. A weak path from the chip to the frame (an air gap, no vapor chamber) fits a cooler that chills the back without moving SKIN much | HD10–HD13 | S5.1, RL9, GD10, GD85 |
| HL2 | Samsung's status trips at 40, 42 and 45 °C and clears about one threshold lower (about 42, 40, 38). So status says "hot" for several minutes after the skin is already cooler. Gates and verdicts must use headroom (the 0 s value) and the caps, never status | HD19–HD23 | O9.1, RC1, RC4, GD9 |
| HL3 | The skin's cool-down inside the logged wait is one slow decay, and the battery is slower still (τ about 12–13 min). Any fast drop lies in the seconds right after the stop, which no log has caught yet. A poll that starts before the stop is needed to see it | HD15, HD16 | RL3, RD26, GO7 |
| HL4 | Gemini's two-timescale model fits about three numbers with five free parameters, starts from a cached 45 °C and a 29 °C rest that run A did not have, misfits the real cool-down by up to 2.5 °C, and has the cooler on the wrong half. It explains nothing our data do not already show; drop it | HD12, HD14, HD15; rejected HX2–HX4 | RL3 |
| HL5 | The SIOP decryption is fully specified (cipher, key, IV, padding check). Its one open step is where the encrypted policy sits on this phone. Three read-only steps settle that: the policy name from `floating_feature.xml`, the SDHMS APK pulled and listed, and a listing of `/system/etc` and `/vendor/etc`. If the file is found and decrypts, it replaces guessing about Samsung's SKIN inputs and limit tables | HD24–HD28 | GO5 |
| HL6 | Metrics by scene: in the house (held at its 30 cap) fps is censored, so use GPU ms, GPU cycles a frame, host CPU ms, and the share of 5 s windows under 29.5 fps. On the porch (11–12 fps, never at the cap) fps is a valid primary next to GPU ms, cycles and host CPU ms. Headroom, status and caps are secondary. GPU cycles a frame are the best readout of a code change, because they barely move with the clock the cooler changes | HD43–HD47 | C5.4, GO14, GL16 |
| HL7 | Analyse each scene in its own fixed window counted from the save load, not a fixed "minutes 10–30": the scene change sits inside that window and its timing alone moves the mean as much as the effects being sought | HD45 | RO2, GO14 |
| HL8 | The sample-size arithmetic is sound, but every schedule rests on σ and ρ we have never measured. The first four paired nights give the first real σ_D. For the cooler (about 30 %, RD21 against RD31), 4 nights suffice unless σ_D tops about 14 %; for code changes of 5–10 %, plan 6–8. Decide the analysis before the data (paired, with order as a term); do not switch to unpaired after seeing r_AB | HD37–HD42 | GO14, GC7, GD113–GD115 |
| HL9 | A fair start is read at the home screen before the game opens (the title screen adds 0.03–0.05 headroom), against fixed limits, with the start values recorded as covariates. Charging must end at least 60 min before run 1, because the battery cools slowly. After a cooler run, wait until BAT is within 2 °C of SUBBAT, because AB/BA order cannot cancel that arm-specific carry-over | HD16, HD42, HD48; RD17, RD34 | RC1, GO14 |
| HL10 | A 20 s Perfetto trace of power/gpu_frequency started from adb is allowed by Android 16 on a retail build, and the same-chip Samsung driver emits it (in kHz). It may still be empty: the phone may not declare GPU profiling, Samsung's policy may relabel the event, and firmware cuts may not show. Read `graphics.gpu.profiler.support` first and the trace's `failed_ftrace_events` before trusting an empty track | HD49–HD53 | GO4, GD58 |
| HL11 | Samsung demonstrably removes access AOSP grants, so AOSP alone cannot say what the shell may read. The loaded SELinux policy is readable by the shell; pulling it once turns every "may be denied" into an offline lookup | HD55, HD58, HD59 | GO1, GO4, GO9 |
| HL12 | For power: `dumpsys batterystats --usage` (not `--model`), `dumpsys powerstats` for rails, `dumpsys gpu --gpuwork` for per-app GPU time. The IPowerStats HAL dump may be refused | HD53, HD63–HD65 | GO2, GO16 |
| HL13 | ntsync is out for this phone on its 6.6 kernel, and also on 6.12: it needs a 6.14 or later kernel | HD74 | Report 12 |
| HL14 | Whether One UI treats the runner as a game can be read two ways without root: `cmd game list-modes dev.nxnative.android.f7` (only if the manifest declares `appCategory="game"`), and the SGM lines in a streamed logcat | HD72, HD73 | RD4, GO1 |

## Conclusions

| ID | Conclusion | From | Status |
|---|---|---|---|
| HC1 | Gemini's top recommendation, "move the cooler from the battery to the chip", is void: it was already over the chip. The cooler test that is still open is three arms from the same start: no cooler, cooler on the camera (chip) half, cooler on the cover-screen half. Log the current HAL block every 2 s and stream logcat for `SIOP::` lines | HL1 | Proposed (HO3) |
| HC2 | Before the next play night, run the corrected sitting script once on a cool phone. Order: SELinux policy pull, `graphics.gpu.profiler.support`, the SIOP steps, then the rest. It reads only, apart from the Perfetto trace, which it pulls and deletes | HL5, HL10, HL11 | Proposed (HO1) |
| HC3 | Judge "cool enough" and every result by headroom (0 s) and the caps, never by status: status clears about one threshold late | HL2 | Holds |
| HC4 | Use the corrected paired-night protocol ([open.md](open.md), HO5) for the cooler A/B and later code changes; do not use Gemini's one-page protocol, its minutes 10–30 window or its table schedules as numbers for this phone | HL6–HL9 | Proposed |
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
