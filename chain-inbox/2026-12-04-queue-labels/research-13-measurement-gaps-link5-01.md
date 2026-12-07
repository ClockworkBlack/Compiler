# research/13-measurement-gaps, link 5: the notes behind report 13 on CPU heat and error bars

> **Slice:** `research-13-measurement-gaps-link5-01` · **Prefix:** `KZ` · **Sections:** 13 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 1 of 2 data lines (as staged: 22 of 62) (marked `src` or `repo`)

The two researcher notes behind report 13 add little the earlier slice (XG, XH, XJ lines) did not hold at summary level, but their claim tables hold many checkable details: Qualcomm's reference device tree for the SM8750 puts the CPU's own trips at 95 to 115 °C, far above the skin's 45 °C, and its cluster power-down needs about 9 ms idle, which Banana Native's 200 to 500 Hz tickers never give; Android 16 lets the adb shell read the cpufreq tree (re-read in the policy source); and under a 30 cap the kit's 1% low can only read 30, 24 or 20, so `compare()` on it names false winners in 5 to 50 % of trials. The hot 1 Dec log bounds the heavy scene's GPU work at 33 to 77 million cycles a frame, not one figure. Twenty-two lines were re-read at their origin (the tuner's file, the LineageOS device tree and policy, AOSP's android16-release mirror, the kernel binding, the stored log, the kit's code); the rest rest on the notes and their verification files, as most pages they cite cannot be opened from here. Already held or staged: per-core watts, the device-tree coefficients, the frame-thread times, the A/B statistics and the battery-gauge watts (XGD1 to XGD17), the ADPF feature line (TAD26), the headroom-callback step (GD3) and Geekerwan's multi-core watts (GD71).

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| Read with the fact-check | [research/13-measurement-gaps/notes/README](../../research/13-measurement-gaps/notes/README.md), "Read with the fact-check" | KZD1, KZD2; the prime core's speed per clock is staged as XHD3, the CPU limit of about 16–21 fps as XGD16, the F7 build's SDK 35 as TED16, the Perfetto track name as XJD8 | D5.6 |
| Summary | [research/13-measurement-gaps/notes/gap-cpu-heat-budget](../../research/13-measurement-gaps/notes/gap-cpu-heat-budget.md), "Summary" | KZD3, KZD28, KZD29, KZD31; per-core watts staged as XGD12, XGD13, XGD14; the rail split as XGD15; the frame threads as XGD16; the adb reads as XGD17 | D5.36, D5.42 |
| Claims | [research/13-measurement-gaps/notes/gap-cpu-heat-budget](../../research/13-measurement-gaps/notes/gap-cpu-heat-budget.md), "Claims" | KZD4, KZD5, KZD6, KZD8, KZD9, KZD10, KZD11, KZD12, KZD13, KZD14, KZD15, KZD16, KZD18, KZD20, KZD21, KZD22, KZD23, KZD24, KZD25, KZD26, KZD27, KZD28, KZD29, KZD30, KZD31, KZD32; Geekerwan's multi-core watts staged as GD71; the headroom queries as TMD2; the ADPF line as TAD26; DOOM 2016 on the prime cores as YBD6; the sleep throttle as YBD8 | D5.11 (compile thread), D5.36 (Odin 3 at 1,996 MHz), D7.5 (Thor profile), D1.9 (TSO 52.5 against 57.1), D13.57 (FEX's 10x), D7.7 (ntsync) |
| Verbatim quotes | [research/13-measurement-gaps/notes/gap-cpu-heat-budget](../../research/13-measurement-gaps/notes/gap-cpu-heat-budget.md), "Verbatim quotes" | KZD33; the other quotes back KZD4, KZD6, KZD13, KZD15, KZD17 and XGD12 to XGD17 | — |
| B. Device-tree model against the tuner's table (inferred) | [research/13-measurement-gaps/notes/gap-cpu-heat-budget](../../research/13-measurement-gaps/notes/gap-cpu-heat-budget.md), "B. Device-tree model against the tuner's table (inferred)" | KZD7 | — |
| C. What an unrooted adb shell can read (Android 16 source; all untested on the Fold 7 unless marked) | [research/13-measurement-gaps/notes/gap-cpu-heat-budget](../../research/13-measurement-gaps/notes/gap-cpu-heat-budget.md), "C. What an unrooted adb shell can read (Android 16 source; all untested on the Fold 7 unless marked)" | KZD17, KZD19, KZL4; the rest of its rows as KZD16, KZD18, KZD20, KZD23, KZD24 and XGD17 | D10.28, D5.42 |
| Readings to take once, on a cool phone | [research/13-measurement-gaps/notes/gap-cpu-heat-budget](../../research/13-measurement-gaps/notes/gap-cpu-heat-budget.md), "Readings to take once, on a cool phone" | KZO1, KZO2; readings 2 and 7 are XGO1 and XGO2 | D10.18 (the expected maximum clocks), O7.1, O9.1 |
| Contradictions with the earlier reports | [research/13-measurement-gaps/notes/gap-cpu-heat-budget](../../research/13-measurement-gaps/notes/gap-cpu-heat-budget.md), "Contradictions with the earlier reports" | KZD34, KZD35, KZD36; items 1 and 2 are XGL2, item 3 is XGL4 | D5.36, D5.31 |
| Open questions | [research/13-measurement-gaps/notes/gap-cpu-heat-budget](../../research/13-measurement-gaps/notes/gap-cpu-heat-budget.md), "Open questions" | KZO3, KZO4; questions 1 and 6 are XGO1 and XGO2 | O7.1 |
| Summary | [research/13-measurement-gaps/notes/gap-error-bars](../../research/13-measurement-gaps/notes/gap-error-bars.md), "Summary" | KZD51, KZD52; its other points are staged as XGD1 to XGD11 | D5.5, D5.9, D5.18, D7.15 |
| Claims | [research/13-measurement-gaps/notes/gap-error-bars](../../research/13-measurement-gaps/notes/gap-error-bars.md), "Claims" | KZD37, KZD38, KZD39, KZD40, KZD41, KZD42, KZD43, KZD44, KZD45, KZD46, KZD47, KZD48, KZD49, KZD50, KZD51, KZD52, KZD53, KZD54, KZD55, KZD56, KZD57, KZD58, KZD59, KZD60; claims 12, 13, 19, 25, 26, 39, 40, 45, 46, 48, 51, 53 and 54 are XGD1 to XGD11; the Kalibera and Jones effect interval is GD111 | D5.7, D5.21, D7.14, D7.37 |
| Verbatim quotes | [research/13-measurement-gaps/notes/gap-error-bars](../../research/13-measurement-gaps/notes/gap-error-bars.md), "Verbatim quotes" | nothing new: every quote backs a claim staged as KZD37, KZD39, KZD40, KZD44, KZD45, KZD46, KZD55, KZD56, KZD57 or XGD1 to XGD11 | — |
| A. The repository's derived numbers, with an honest interval (inferred) | [research/13-measurement-gaps/notes/gap-error-bars](../../research/13-measurement-gaps/notes/gap-error-bars.md), "A. The repository's derived numbers, with an honest interval (inferred)" | KZD61, KZD62; rows 1, 4, 6, 11 and 16 are XGD1 to XGD9; row 2 is KZD47; rows 9 and 10 are KZD60 and KZD59; row 14 is KZD42; row 7 is KYD1 | D5.3 (row 13), D5.21 |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| KZD31 | What the kit reads from the CPU (read 4 Dec 2026): `f7 bench` samples only `scaling_cur_freq` per policy (`kit/f7kit/bench.py`, `SAMPLE_SCRIPT`); `f7 doctor` reads `related_cpus`, `cpuinfo_max_freq`, each CPU's `cpu_capacity` and `dumpsys performance_hint` (`kit/f7kit/doctor.py` lines 41–42, 53). Neither reads `scaling_max_freq`, `time_in_state` or per-thread CPU time, so neither can tell a ceiling from an idle governor. | [doc] | repo | [research/13-measurement-gaps/notes/gap-cpu-heat-budget](../../research/13-measurement-gaps/notes/gap-cpu-heat-budget.md), "Claims" | link 7; adds to STATE open item 5 and O7.1; re-read in the kit's code |
| KZD54 | In Banana Native one step-up costs at least about 30 frames at 50 ms (about 1.7 % of a minute), so a minute holds about 60 independent chances of lateness, not 1,800; with late frames in runs of 5, a true late share of 0.4 % fails 83 % of 30-minute runs under the strict rule (verification note's calculation). | [inferred] | report | [research/13-measurement-gaps/notes/gap-error-bars](../../research/13-measurement-gaps/notes/gap-error-bars.md), "Claims" | link 7; makes XGD6 stricter still; D7.15 |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|
| KZL2 | Under a cap, `f7 repeat` and `f7 compare` on the 1 % low judge a three-valued number, so repeats and A/Bs must be judged on late-frame counts per minute (D7.14), and at least five cool sessions per arm are the least that give a usable spread. | KZD51, KZD52, KZD55, D7.30, L7.28 | link 7 |

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|

## Corrections found

- `gap-cpu-heat-budget.md`, claim cpu-heat-35: lists the GPU sensors as `gpuss-0` to `gpuss-4`; the reference thermal tree (`sun-thermal.dtsi`, lineage-22.2, lines 1424–1690) defines `gpuss-0` to `gpuss-7`. Staged as KZD12.
- `gap-cpu-heat-budget.md`, claim cpu-heat-07 and Summary item 3: "nearly five times on a prime core at 4.1 GHz" compares the prime core at 4.09 GHz (1.10 nJ a cycle) with a performance core at 2.0 GHz (0.225); against the prime core's own 1.96 GHz (0.43) it is 2.6 times. Staged as KZD5.
- `gap-error-bars.md`, claim error-bars-28: "about 15 to 23 frames" a heavy window; the log's frame counter gives 15 to 24 (lines 1297–1590; the verification file agrees). Staged as KZD48.
- `gap-error-bars.md`, claim error-bars-26 and table A row 3: 346.3 × 222 / 1200 is 64.07 ms (64.1, not 64.0) and the 20 fps clock is 1,538 MHz, not 1,536 (as the verification file says). Staged as KZD61.
- `gap-cpu-heat-budget.md`, claim cpu-heat-57: cites `kit/f7kit/bench.py` lines 52–56; the CPU read is now in `SAMPLE_SCRIPT` at lines 55–60 (same content). Staged as KZD31.
