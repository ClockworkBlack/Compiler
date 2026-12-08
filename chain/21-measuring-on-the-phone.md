# Link 21: measuring on the phone: error bars, power and traces

**Question.** How far can the phone's numbers be trusted, what does a difference between two runs need before it counts, and what can be measured on this phone without root: the GPU clock, CPU watts, battery power, the threads behind a frame?

**Rests on:** [link 20](20-cool-start-runs.md) (the runs these methods were first applied to), link 7 (the floor test and the A/B: D7.14, D7.15, D7.36, D7.37), link 5 (the heat budget, D5.8) and link 11 (C11.5, the GPU clock). **Leads to:** [link 9](09-next-data.md) and the kit's open item 5 in STATE.md; every A/B in links 5, 7, 12, 14 and 20 takes its sample size from here.

**Read in full:** [report 14](../research/14-expert-measurement-gaps/README.md) (expert depth, 4–5 Dec; where the lines here differ from it, the lines win: they were read again at each outside source on 5 Dec, and the report worked from summaries) and [report 13](../research/13-measurement-gaps/README.md) (measurement gaps, 3 Dec), with its [MERGE.md](../research/13-measurement-gaps/MERGE.md).

Folded in on 8 December 2026 from the staged lines of 4–5 December. Every outside line (D21.4–D21.3) was read again at its own source on 5 Dec; where a source said less than report 14, the line says only what the source says. The report 13 lines (D21.18–D21.20) were checked at report 13 on 8 Dec.

## Data

### The windows and the statistics

| ID | Fact | Label | Source |
|---|---|---|---|
| D21.1 | The five-second windows of the runs of 3–4 Dec are strongly autocorrelated: lag-1 autocorrelation of GPU time 0.84–0.95 in four of five scenes (0.55 in run E's porch at status 0); the automatic block lengths are 2.6–18.4 windows | [F7] | [derived.tsv](../research/14-expert-measurement-gaps/derived.tsv), columns `acf_lag1` and `block_len` |
| D21.2 | Two Nexus 6P units held at 26 °C (±0.5 °C) differed by 10 % in performance and 12 % in energy ("Quantifying Process Variations and Its Impacts on Smartphones"; five models tested, the Google Pixel among them) | [other] (Nexus 6P) | [the paper](https://bpb-us-e1.wpmucdn.com/sites.tufts.edu/dist/7/3034/files/2019/12/ispass19-processvariations.pdf) (ISPASS 2019 by its file name; the paper names no venue) |
| D21.3 | The BIPM lists JCGM 100:2008/Amd.1:2026 ("Nonlinearity in measurement models", doi 10.59161/PPDI3267) and JCGM GUM-5:2026 ("Part 5: Examples", doi 10.59161/YNLY8209) | [doc] | [JCGM publications](https://www.bipm.org/en/committees/jc/jcgm/publications) |

### The CPU side: tables, energy models and the governor

| ID | Fact | Label | Source |
|---|---|---|---|
| D21.4 | Aaron Kling's SM8750 CPU OPP patch (5 Jun 2026), built from a CQ8725S device's cpufreq tables, lists 16 steps for cpu0–5 (384 to 3,532.8 MHz, including 1,996.8, 2,227.2, 2,400, 2,745.6 and 3,072) and 14 for cpu6–7 (1,017.6 to 4,089.6 MHz, including 3,801.6), with no 3,840, 4,281.6 or 4,473.6 | [doc] (a CQ8725S device) | [the patch](https://ratatoskr.run/b4-sent/2026/06/17096217) |
| D21.5 | Ankit Sharma's unmerged patch "arm64: dts: qcom: sm8750: Add capacity and DPC properties" (26 Dec 2025) gives cpu0–5 capacity-dmips-mhz 1,792 and dynamic-power-coefficient 238, cpu6–7 1,894 and 588; Konrad Dybcio asked whether SCMI cpufreq already supplies the energy model, Krzysztof Kozlowski asked how the values were obtained, and no answer is shown | [doc] | [the patch on patchew](https://patchew.org/linux/20251226123258.1444419-1-ankit.sharma%40oss.qualcomm.com) |
| D21.6 | The same pairs, 1,894 / 588 and 1,792 / 238, are the SM8650's (Cortex-X4 and A720 cores) in its device tree; in 2026 Neil Armstrong's patches raised the SM8650's capacity-dmips-mhz to 3,591 and 2,909 after new benchmarks, keeping the coefficients | [doc] | [v1](https://lkml.iu.edu/2601.3/05454.html) (28 Jan 2026), [v2](https://lkml.iu.edu/2604.2/06081.html), [v3](https://lkml.rescloud.iu.edu/hypermail/linux/kernel/2606.1/15370.html), from search excerpts of the patches |
| D21.7 | A forum post (12 Nov 2024) lists SPECint-against-watts points for the Dimensity 9400's X925 and the Snapdragon 8 Elite's Oryon L cores together (8.7+ at 7.5+ W, 8.5 at 6 W, 8 at 4 W, 6 at 2 W), citing Geekerwan; it names no clock and no test phone, and does not say which chip each point is | [lead] | [Real World Tech forum](https://realworldtech.com/forum/?curpostid=221177&threadid=221177) |
| D21.8 | Mainline schedutil computes "f_des := min( f_max, 1.25 u * f_max )" | [doc] | [schedutil, kernel 6.6](https://www.kernel.org/doc/html/v6.6/scheduler/schedutil.html) |
| D21.9 | Android's `SystemHealthManager.getCpuHeadroom` and `getGpuHeadroom`, added in API level 36, return an estimate of available CPU or GPU capacity from 0 to 100 (0: no more resources can be granted), or NaN; the CPU call has a minimum polling interval, `getCpuHeadroomMinIntervalMillis` | [doc] | [SystemHealthManager](https://developer.android.com/reference/android/os/health/SystemHealthManager) |

### Power and traces

| ID | Fact | Label | Source |
|---|---|---|---|
| D21.10 | Perfetto's newest release is v59.1, dated 2026-10-23; v59.0 (2026-10-22) was never released because of a build failure | [doc] | [Perfetto's CHANGELOG](https://github.com/google/perfetto/blob/main/CHANGELOG) |
| D21.11 | Perfetto's ODPM power-rail data source "requires the dedicated hardware on the device", which "is not yet available on most production phones"; Android Studio's Power Profiler says ODPM is only on Pixel 6 and later Pixels | [doc] | [Perfetto, battery counters](https://perfetto.dev/docs/data-sources/battery-counters); [Power Profiler](https://developer.android.com/studio/profile/power-profiler) |
| D21.12 | The AOSP Wattson page (last updated 2026-12-02) lists Qualcomm SM8750 with "Samsung S25" as its example device; its how-to page gives minimum builds only for Pixels and says other supported devices have none for CPU estimation; neither page says how the SoC is detected | [doc] | [Wattson](https://source.android.com/docs/core/power/wattson/wattson); [how to use Wattson](https://source.android.com/docs/core/power/wattson/how-to-wattson) |
| D21.13 | Perfetto's trace proto says positive `current_ua` is "current drained from the battery" and negative is current from a charger; Perfetto's own battery page shows negative `batt.current_ua` in its example and positive when charging on USB, and a 2026 guide says negative usually means discharge | [doc] | [the proto](https://android.googlesource.com/platform/external/perfetto/+/55fac0c2d4020a4dbef64c90617ddac1d4e8e23d/protos/perfetto/trace/perfetto_trace.proto); [battery counters](https://perfetto.dev/docs/data-sources/battery-counters); [the guide](https://androidperformance.com/en/2026/05/04/Android-Perfetto-16-GPU-Power-Counters/) (4 May 2026) |
| D21.14 | Samsung's "Pause USB PD charging when gaming" works only with a PD charger of 25 W or more with PPS connected, a game running and the battery at 20 % or more | [vendor] | [Samsung support](https://www.samsung.com/sg/support/apps-services/pause-usb-pd-power-delivery-charging-when-gaming-feature-on-your-galaxy-device/) |

### Other phones' stress runs and memory energy

| ID | Fact | Label | Source |
|---|---|---|---|
| D21.15 | Two of D5.8's reviews, re-read with their dates: HotHardware's Fold 7 unit "dropped to 45.4% of its initial score after 20 iterations in 3DMark's Wild Life unlimited stress test" (Myriam Joire; no date shown); Tech Advisor's scored 52 % stability in Wild Life Extreme, as low as 22 % "when the ambient temperatures were higher" (Luke Baker, 25 Jul 2025) | [8E] (reviewers' Galaxy Z Fold 7 units) | [HotHardware](https://hothardware.com/reviews/samsung-galaxy-z-fold7-review?page=2); [Tech Advisor](https://www.techadvisor.com/article/2840708/samsung-galaxy-z-fold-7-review.html) |
| D21.16 | — No per-core watt figure for the Snapdragon 8 Elite's Oryon cores was found that names its clock and its phone | — | — |
| D21.17 | On a Google Pixel 7, zram raised energy by 12.2 % under light and 19.5 % under heavy workloads against DRAM (60 s, power rails, five runs; Ariadne, section 2.3 and table 2) | [other] (Pixel 7) | [Ariadne](https://arxiv.org/pdf/2502.12826) (18 Feb 2025) |

### Report 13 (measurement gaps, 3 Dec)

| ID | Fact | Label | Source |
|---|---|---|---|
| D21.18 | Report 13: the kit's line "this firmware does not let adb read the GPU clock" came from a test fixture, not from the phone; whether adb may read the clock or its cap had never been tested; Perfetto's `power/gpu_frequency` is very probably readable and `dumpsys batterystats --measured-energy` is a command to try, both untested | [doc] | [report 13](../research/13-measurement-gaps/README.md), "1. Bottom line" and "4. Reading the GPU clock" |
| D21.19 | Report 13: report 12's "about 20 fps at full clock" is a lead, not a result: the outer bound is 28–64 ms of GPU at 1,200 MHz (16–36 fps), 38–47 ms if the log's clock label lags a window; "20 is the likelier answer, and 30 is not excluded". It lists 13 edits it did not apply: 12 to reports 12, FPS 02 and FPS 07, one to the kit's README and `bench.py` | [inferred] (report 13's reading of the 1 Dec log) | [report 13](../research/13-measurement-gaps/README.md), "1. Bottom line"; [MERGE.md](../research/13-measurement-gaps/MERGE.md), "3. Not applied: edits to the older reports" |
| D21.20 | Report 13 asks the kit for a Wilson interval and a late-event count in `floor_test()`, no `low1_fps` in `compare()` or `repeatability()` under a cap, and no "wins" below four runs per arm | [doc] | [report 13](../research/13-measurement-gaps/README.md), "2. Error bars: what to change in how numbers are stated" |

## Logic

| ID | From | Therefore |
|---|---|---|
| L21.1 | D21.1 | At lag-1 autocorrelation 0.84–0.95, 127–191 windows carry the information of about 4–17 independent ones (n(1−ρ)/(1+ρ)). An interval that treats the windows as independent is about three to five times too narrow; use the block bootstrap of derive.py [inferred] |
| L21.2 | D7.14, D7.15 | Late frames come in runs, so the minute, not the frame, is the unit: at 0.5 % late over 21 minutes at 30 fps (37,800 frames), the 95 % interval is about 0.43–0.57 % if frames are independent and 0.34–0.66 % if late frames come five at a time. One run cannot place a result on either side of a 0.5 % threshold [inferred] |
| L21.3 | D21.20, D7.36 | An exact sign-flip test on n pairs cannot go below p = 2/2ⁿ: 0.125 at 4 pairs, 0.031 at 6; 4 against 4 unpaired cannot go below 0.029. So report 13's "four per arm or six pairs" is a minimum, not a sufficient size: at a session-to-session spread of 1.5 fps (assumed, unmeasured), finding a 2 fps change needs about 9 pairs and a 3 fps change about 4 [inferred] |
| L21.4 | L21.3 | "No difference" needs an equivalence test with its margin set first: at ±1.5 fps and the spread above, about 17 pairs. With fewer, report "inconclusive", not "no effect" [inferred] |
| L21.5 | D21.15, D21.2, D5.8 | One Fold 7 review unit's stress result moved from 52 % to 22 % in warmer air, and units of one model differ by up to 10 %: a comparison without logged room temperature, or across phones, cannot be read [inferred] |
| L21.6 | D21.5, D21.6, D21.7, D21.16 | No per-core watt figure for the Oryon cores survives checking. The patch's ratio, (588 / 238) / (1,894 / 1,792) = 2.34× the energy per unit of work on a prime core, rests on values identical to the SM8650's Cortex-X4 and A720 entries, unexplained and unmerged, so it says nothing about Oryon; the forum points name no clock or phone and mix two chips. Report 13's per-core watts and report 14's 2.3× stay unproven: only a measurement on this phone can give them (O21.3) [inferred] |
| L21.7 | D21.14, D7.14 | Bypass charging removes the battery's charge heat but keeps the conversion losses, and the floor test voids a charging sample: a bypass run is a separate arm, never pooled with unplugged runs [inferred] |
| L21.8 | D21.18, D20.4, D11.12 | Report 13's "never tested" is now answered for the clock: `gpuclk` was refused on 2 Dec (D11.12) and again on 3 Dec (D20.4), while the GPU's thermal level, `thermal_pwrlevel`, is readable. Perfetto's GPU frequency and the measured energy remain untried |
| L21.9 | D21.19, D20.34, L20.5 | Report 12's "about 20 fps at full clock" is answered for the dense view: at 1,200 MHz the porch took 48.6 ms of GPU (just above report 13's 38–47 ms bracket, inside its 28–64 ms bound) and ran 11.9 fps, held also by the encoder (L20.8) |
| L21.10 | D20.37, D20.38, L20.7 | Because frames land on whole refreshes and the panel changed rate inside a run, fps averaged over a run hides changes: the parts of the frame time, and the share of frames at each refresh count, say more [inferred] |
| L21.11 | D20.6, D21.13, D7.37 | adb's `dumpsys battery` gives current and voltage where the sysfs file is refused, but which sign means a drain differs between Perfetto's proto and its own page: the sign must be read on this phone once, plugged and unplugged, before any watt figure counts (D7.37) [inferred] |

## Conclusions

| ID | From | Conclusion | Status |
|---|---|---|---|
| C21.1 | L21.10, L20.7 | Report frame-time parts (GPU, encoder, recording thread) and the share of frames at each refresh count first; fps alone hides changes | Holds |
| C21.2 | L20.17, L21.11 | Battery percent gives about 8 W (6.8–9.5) at best; measure power with the charge counter or current × voltage at 1 s, after the sign is read on this phone | Holds |
| C21.3 | L21.1, L21.2, L21.3, L21.4 | Every interval uses a block bootstrap or minute clusters; sample sizes come from a measured spread (O21.6), and 6 pairs are the least that can show anything | Holds |
| C21.4 | L21.6 | No per-core watt figure for this phone's CPU stands; the CPU side of the heat budget waits on a measurement (Wattson, O21.3) | Holds |
| C21.5 | L21.5 | Log the room temperature with every run, and compare runs on this phone only | Holds |

## Open items: the data still missing

| ID | The missing data | How to get it | Needs | We expect | It decides |
|---|---|---|---|---|---|
| O21.1 | Where the encoder's 60 ms a frame goes: running, runnable, or blocked on I/O and page faults; on which cores, at what real clock | A Perfetto trace in a run E repeat at the porch (sched_switch, sched_waking, power/cpu_frequency, cpu_idle, linux.sys_stats vmstat at 1 s; the config is in [report 14](../research/14-expert-measurement-gaps/README.md), section C1) | adb, the phone's own `perfetto` command, 30 minutes | Mostly running on performance cores at 2.4–2.8 GHz, with page-fault and zram time visible, as more clock did not shorten it (L20.9) and about 5 GiB of the game sits in zram (L20.13) [inferred] | C20.3: whether to cut encoder work, memory pressure or neither |
| O21.2 | Which threads the app puts in its ADPF hint session | Log the thread IDs at session creation in the F7 build | an F7 build change | The encoder is not in it [inferred] | L20.9, C20.3: whether the power HAL can raise the encoder's cluster at all |
| O21.3 | Whether Wattson gives CPU watts per thread on this phone | Record O21.1's trace with Wattson's minimum events (power/cpu_frequency, power/cpu_idle, power/suspend_resume, sched), open it in Perfetto UI v59 and look for Wattson's estimate tracks | adb | Estimates appear, as SM8750 is listed with the Samsung S25 (D21.12), but the Galaxy part's steps above 4,089.6 MHz (L20.18) may be outside its model [inferred] | C21.4: a CPU line in the heat budget (link 5) |
| O21.4 | Battery energy from the coulomb counter | android.power battery counters (charge, current, voltage) at 1 s in O21.1's trace | adb | 7–9 W at the porch, inside L20.17's 6.8–9.5 [inferred] | Replaces the percent-based watts (L20.17) |
| O21.5 | Whole-phone input power and the sign of `current_now` | Pause USB PD charging on, a PD/PPS charger of 25 W or more, a logging USB-C meter; a separate arm (L21.7) | charger, meter | Within 20 % of O21.4, plus the conversion loss [inferred] | Calibrates O21.4 and D7.37 |
| O21.6 | The session-to-session spread of house fps | Three ABBA blocks, cooler against bare, order by coin, room temperature and humidity logged each minute | six cool sessions | A spread of about 1–2 fps [inferred] | The sample size of every A/B in link 20 (L21.3) |
| O21.7 | The skin sensor checked from outside | Thermocouple tape on the back glass and the hinge beside the headroom readings | thermocouples, a logger | Within ±2 °C of the skin from headroom ((skin − 15) / 30, which fits D20.1's thresholds) [inferred] | L20.1, C20.4: how far headroom can stand in for temperature |
| O21.8 | Dolphin's and FEX's main thread: clock and on-core time at Samsung's steps | O21.1's trace in Dolphin and in GameNative | adb, a running game | One thread near 100 % busy on a performance core, so its clock follows the cap [inferred] | The CPU budget of link 19 (L19.9, C19.6) |
| O21.9 | Report 13's five-minute probe and three CPU readings, and Perfetto's GPU frequency | [report 13](../research/13-measurement-gaps/README.md), sections 3 and 4 | phone, adb | `power/gpu_frequency` present, `--measured-energy` empty [inferred: D21.18 and D21.11] | L21.8, C11.5 |

## Where the detail is

| ID | Topic | Read | What is there |
|---|---|---|---|
| M21.1 | The expert pass | [report 14](../research/14-expert-measurement-gaps/README.md) | Error bars (A), the CPU side of the heat budget (B), measuring on the phone (C), with Perfetto configs; its α, encoder and watt figures are overruled by links 20 and 21 |
| M21.2 | The intervals' code | [derive.py](../research/14-expert-measurement-gaps/derive.py) | Stationary bootstrap, automatic block length, fixed seed; `python3 research/14-expert-measurement-gaps/derive.py` rewrites derived.tsv byte for byte |
| M21.3 | Report 13 | [report 13](../research/13-measurement-gaps/README.md) and [MERGE.md](../research/13-measurement-gaps/MERGE.md) | The 3 Dec measurement gaps; MERGE.md lists the edits to older reports it did not apply |
| M21.4 | The source pool | [the pool's README](../research/pool/README.md), "Turn it on (once)" | `kit/pool` reads every cited project, pull request, page and feed on a schedule and commits what changed; its daily run is off until the repository variable `POOL_ENABLED` is `true`, and GitHub runs scheduled workflows only from the default branch |
| M21.5 | The expert notes | [expert/](../expert/README.md) | Mesa (Turnip), FEX, DXVK and Dolphin, read in each project's code of 2–3 Dec, with each project's rules for AI help ([00-ai-rules.md](../expert/00-ai-rules.md)) |
