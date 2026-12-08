# Report 14: the measurement gaps at expert depth (error bars, the CPU side of the heat budget, measuring on the phone)

Written 4–5 December 2026 by a research agent from a brief built on this repository; the agent could not open the repository itself and worked from the brief's summaries of the 3–4 Dec runs. It follows [Report 13](../13-measurement-gaps/README.md) and answers the three gaps the [3 Dec audit](../../audit/2026-12-03/README.md) named.

**Read first:** the staged lines in [chain-inbox/2026-12-05-expert-measurement-gaps](../../chain-inbox/2026-12-05-expert-measurement-gaps/README.md) (a full copy, every line kept and with where each was folded on the line of work merged on 8 Dec, in [staged-2026-12-05](staged-2026-12-05/README.md)). They were checked against the phone's logs and windows, and they overrule this report where they differ:

- α is 0.86 (95 % 0.83–0.98) from the windows, not 0.91 (0.77–1.05) as below;
- the encoder did **not** speed up with more CPU clock (58 ms in run A, 61 ms in run E), so the prediction of 45.8 ms at the top cap and the "raise its clock" fix below are not supported;
- RD8's 3,840 MHz is real: the phone logs it, and the CQ8725S table cited below lacks this Galaxy part's top prime steps;
- the cooler's house gain is 7.0 fps, 95 % 5.3–8.1;
- the per-core watts and the prime core's 2.3× energy cost do not stand: the SM8750 patch's values equal the SM8650's Cortex-X4 and A720 entries and are unexplained, and the forum points give no clock or phone (staged XL17, XD31);
- "power rails only on Pixels" was not found in Perfetto's docs (they say the hardware is not on most production phones; Android Studio says ODPM is Pixel 6 and later), and Wattson choosing its model from `ro.soc.model` and the Linux Plumbers 2026 talk could not be found: both are dropped (staged XD22, XD23);
- every outside source was read again on 5 Dec; the staged data lines quote what each says.

The report's own staged tables were rewritten there and are not repeated here.

---

## Bottom line (as the report gave it; see the corrections above)

1. **The porch is bound by the encoder, not the GPU [F7].** In run E, cooled at status 0 with top clocks, the encoder spends 58.9 ms on a core per frame and the recording thread 43.8 ms. The 20 cap allows 50 ms, and the GPU needs 48.6 ms. The frame rate stays at 12 fps.
2. **Fps is rounded to whole refreshes and hides change [F7 + inferred].** Both porch runs read about 12 fps, which is 60/5: five 16.7 ms refreshes, or 83.3 ms, although GPU time fell 36 %. The panel also moved between 30, 60 and 120 Hz within runs. Report frame-time parts first and fps second.
3. **α = 0.91, 95 % about 0.77–1.05 [inferred]** (superseded: 0.86, 0.83–0.98). RL5's "confirmation" is too strong.
4. **The house cooler gain is 7.0 fps within the runs [inferred]**, a difference between two sessions, not yet the cooler's measured effect (one session per arm; RD30's confounds).
5. **The scheduler, not the cap, set the encoder's clock [F7 + doc].** A utilisation-driven governor (mainline schedutil asks for 1.25 × utilisation × the top clock) settles where the thread looks about 80 % busy; with frames stretched to 83 ms a 58.9 ms thread looks about 71 % busy.
6. **Host CPU time did not follow the caps at the porch [F7 + inferred]:** 40.8 → 42.9 ms while the caps rose about 1.8×. The kit records caps; it needs actual clocks and per-thread time on core.
7. **Keep the encoder on the performance cores, but clock them up [inferred from lead data]** (not supported by the windows: see above).
8. **Samsung's limiter rows are the chip's own frequency steps [doc + F7]** on the performance cluster; the CQ8725S table has 3,801.6 MHz where the phone logs 3,840 (resolved: the Galaxy part's top prime steps differ).
9. **Battery percent is not an energy meter [F7 + inferred]:** run E's 51 → 24 % in 34 min gives 8.2 W, 95 % about 6.8–9.5 W. Run A's watts cannot be worked out.
10. **Late-frame verdicts need the minute as the unit [inferred]:** at 0.5 % late over 21 min at 30 fps, the interval widens from about 0.43–0.57 % to 0.34–0.66 % if late frames come 5 at a time.
11. **Report 13's "four per arm or six pairs" is the floor, not enough [inferred]:** a sign-flip test on 4 pairs can never reach p < 0.05 (smallest p 0.125); 6 pairs (0.031) or 4 vs 4 (0.029) is the least. A 2 fps effect needs about 9 pairs at a session spread of 1.5 fps [lead assumption].
12. **The draw-distance cut (RO1) helps only if the encoder also speeds up [inferred].** A two-point fit gives about 7 ms + 0.0135 ms a draw at 1,200 MHz.
13. **Perfetto can record most of what the kit lacks [doc]:** per-thread on-core time and placement, actual CPU and GPU clocks, temperature zones, vmstat and meminfo, battery current, voltage and charge. Power rails are filled in only on Pixels.
14. **Bypass charging is a separate arm, not a fix for "measure unplugged" [vendor].**

## A. Error bars on derived numbers

### A1. Framework
- **The GUM suite [doc]:** JCGM 100:2008 and JCGM 101:2008 (Monte Carlo, to be re-published as GUM-7) remain current; JCGM GUM-6:2020 (measurement models) and GUM-1:2023 are published. The BIPM's publications page lists JCGM 100:2008/Amd.1:2026 ("Nonlinearity in measurement models", doi 10.59161/PPDI3267) and JCGM GUM-5:2026 (examples, doi 10.59161/YNLY8209).
- α = ln(T₁/T₂)/ln(f₂/f₁) is a ratio of logarithms with an uncertain denominator, the non-linear case the amendment covers: use Monte Carlo (JCGM 101) or a bootstrap when a relative uncertainty passes about 10 %.

| Derived number | Model | Propagation |
|---|---|---|
| Ratio R = A/B | ln R = ln A − ln B | u(ln R)² = u(A)²/A² + u(B)²/B² − 2·cov; Fieller or Monte Carlo when B's relative uncertainty passes about 10 % |
| Exponent α | ratio of logs | Delta method: u(α)² = [u_r(T₁)² + u_r(T₂)²]/L² + α²·[u_r(f₁)² + u_r(f₂)²]/L², L = ln(f₂/f₁); clock uncertainty Type B, rectangular over the clock's spread |
| Watts from battery % | P = ΔSOC·E_pack/Δt | Relative uncertainties in quadrature; ΔSOC rectangular with half-width the observed step; E_pack Type B |
| Clock-scaled time | T₂ = T₁·(f₁/f₂)^α | u_r(T₂)² = u_r(T₁)² + [ln(f₁/f₂)]²·u(α)² |
| Break-even fps (L7.2) | fps = 1/max(stage times), rounded to refreshes | Monte Carlo on stage times, then round; report the probability of each refresh count |
| Figure from another device | x_F7 = x_other·k | Add a device-transfer term; the one controlled same-model study found up to 10 % in performance, 12 % in energy (ISPASS 2019) |

### A2. Autocorrelated windows
The method to use (now in [derive.py](../../chain-inbox/2026-12-05-expert-measurement-gaps/derive.py)): a stationary bootstrap (Politis–Romano) with the block length of Politis–White (2004) as corrected by Patton–Politis–White (2009), 10,000 resamples, percentile interval on the median; cross-check with a Newey–West standard error on the mean of log GPU time. The report's own table used σ ≈ IQR/1.349 and an assumed ρ = 0.9; its figures are superseded by [derived.tsv](../../chain-inbox/2026-12-05-expert-measurement-gaps/derived.tsv).

### A3. Quantised metrics
| Metric | Quantum | Rule |
|---|---|---|
| Fps under refresh pacing | 1/(k·refresh period) | Histogram over k per panel rate; never average fps across panel changes; log the panel rate every window |
| Headroom | 0.01, about 0.3 °C (RD1) | Rectangular, u = 0.0029, about 0.09 °C |
| Battery % | 1 % nominal, 4 % steps seen | Rectangular, half-width the observed step |
| GPU clock | 15 steps | Time in each step; harmonic mean for α |
| CPU limiter rows | frequency steps (D10.51) | Report the step; 1,996.8 is exact |

### A4. GPU DVFS models
A 2025 paper on GPU latency under DVFS (arXiv 2502.06295) fits t = a·f^(−b) + c with fitted b of 0.669–1.614 on NVIDIA Jetson boards running DNN inference [other]: use it for the model's form only. On Adreno the GPU step also sets the DDR vote (547 MHz at the bottom two steps, 4,761 MHz from 1,050 MHz up), so a measured α mixes core and memory scaling; an α a little under 1 is what a mostly shader-bound frame with a modest memory-bound share predicts. The unrooted test: two GPU steps from 1,050 MHz up, where the DDR vote is the same.

### A5. Small-n designs
- Exact-test floors: paired sign-flip p ≥ 2/2ⁿ (0.125 at 4 pairs, 0.0625 at 5, 0.031 at 6); 4 vs 4 unpaired p ≥ 0.029; 3 vs 3 p ≥ 0.10.
- Minimum detectable effect at an assumed session σ of 1.5 fps (σ_d 2.12): n = ((1.96 + 0.84)·σ_d/δ)², 9 pairs for 2 fps, 4 for 3 fps. Measure σ in the first ABBA block.
- Equivalence (RO4): TOST with a margin set first; ±1.5 fps needs about 17 pairs.
- Late frames: minutes as clusters, a beta-binomial model or a design effect 1 + (m−1)·ICC, Jeffreys interval on the effective counts.
- Design: ABBA blocks, a cool start by headroom at or under 0.70 at the title screen (rested about 0.47, RD15), order by coin, room temperature logged; stop early only by a rule set in advance.

### A6. How others report sustained performance
- HotHardware's Fold 7 review unit kept 45.4 % over 20 loops of Wild Life (unlimited) (Myriam Joire; the page shows no date); Tech Advisor's (Luke Baker, 25 Jul 2025) kept 52 % in Wild Life Extreme and as low as 22 % in warmer air [8E, Fold 7 review units].
- A 2026 sustained-load study (arXiv 2603.23640) tested one unit per platform; same-model spread is rarely measured, and ISPASS 2019 remains the controlled reference.

## B. The CPU side of the heat budget

### B1. Per-core power
- No measured watts against frequency for Oryon v2 at 1.0–4.47 GHz could be verified. Geekerwan's curves (SPEC against power) are reachable only through one forum post [lead], which lists 8.7+ at 7.5+ W for the Dimensity 9400's X925 and the 8 Elite's Oryon L together, and "Phoenix M maxes at 5.22 at 2.5 W", with no clock and no test phone (checked 5 Dec).
- The LKML patch "arm64: dts: qcom: sm8750: Add capacity and DPC properties" (Ankit Sharma, 26 Dec 2025) gives prime cores capacity-dmips-mhz 1,894 and dynamic-power-coefficient 588, performance cores 1,792 and 238 [lead]; reviewers asked how the values were obtained and whether SCMI cpufreq already supplies the energy model.
- Energy per unit of work at equal voltage, prime against performance: (588/238)/(1,894/1,792) = 2.34× [inferred]. **Withdrawn on checking (5 Dec):** the same four values are the SM8650's Cortex-X4 and A720 entries, so the ratio says nothing about Oryon.
- This replaces Report 13's per-core watts, which rested on one unlabelled tuner table, with bounds.

### B2. Who sets the clocks
- Aaron Kling's SM8750 OPP patch (5 Jun 2026), from a CQ8725S device's cpufreq tables, lists cpu0–5 from 384 to 3,532.8 MHz in 16 steps (including 1,996.8, 2,227.2, 2,400, 2,745.6, 3,072) and cpu6–7 from 1,017.6 to 4,089.6 MHz [doc]. The phone's prime cluster at 1,017 MHz is at its lowest step.
- Utilisation-driven governors settle into a low clock with refresh-rounded pacing (schedutil's 1.25 margin) [doc + inferred]. Qualcomm phone kernels use WALT [lead]; either way demand is busy time.
- The app reports "ADPF present period against 50.0 ms" [F7]; which threads its hint session holds is unknown. Android 16 adds SystemHealthManager.getCpuHeadroom and getGpuHeadroom (API 36), estimates of spare compute.
- The report then proposed adding the encoder to the hint session and expected the performance cluster to rise to 3,072 MHz or more, with the encoder at about 45.8 ms at the 3,532.8 MHz cap, or 25.8–34.2 ms on a prime core at about 2.3× the energy per unit of work (that energy ratio is withdrawn: see the corrections at the top). **The windows do not support a clock-bound encoder** (see the corrections at the top).

### B3. Host CPU time
`replay_cpu_ms` (named `host_cpu_ms` before 4 Dec) is the recording thread's CPU time, not the encoder's. It rose 5 % at the porch when caps rose. Candidates: spin-waits counted as CPU time, page faults and zram decompression (about 5 GiB of the game in zram, swap at 8.8 GiB; RL7), memory-latency-bound work, migration between cores. Perfetto's thread states (Running, R+, D) and vmstat pswpin/pswpout per window separate them.

### B4. CPU share of the heat
No honest watt split exists: the Fold 7 has no per-rail data and the per-core curves are leads. The whole phone drew about 8 W (6.8–9.5) by the battery estimate. A 2025 study (Ariadne, a Google phone [other]) found zram raised energy by 12.2 % under light and 19.5 % under heavy load: a size to test for, not a figure for this phone. Samsung's limiter lowers CPU and GPU caps from the same headroom index (RD8), so CPU watts saved buy GPU clock on a bare phone.

### B5. Other games
No 2025–2026 measurement of Dolphin's JitArm64 thread or FEX's GTA V main thread on Oryon at Samsung's steps was found; the same trace answers it.

## C. Measuring on the phone

### C1. Perfetto, December 2026
- Newest release v59.1 (23 Oct 2026); main moved TraceBufferV2 to the default on 3 Dec 2026.
- Without root [doc; untested on the Fold 7]: sched_switch and sched_waking; power/cpu_frequency, cpu_idle, gpu_frequency; thermal_temperature and cdev_update; vmstat and meminfo; android.power battery counters from the Health HAL (charge µAh, capacity %, current, voltage); android.surfaceflinger.frametimeline.
- Current sign: Perfetto's proto (since v41; a 2021 copy said the reverse), its battery page and a 2026 guide agree that negative `current_ua` is drain and positive is charging (corrected 5 Dec 2026). Which sign Samsung's `current_now` uses is still to settle, by plugging and unplugging in a trace.
- Power rails: Perfetto's docs say ODPM needs dedicated hardware "not yet available on most production phones"; Android Studio's Power Profiler says ODPM is only on Pixel 6 and later (checked 5 Dec; the report's "only populated on Pixels" quote was not found).
- Wattson models CPU power from cpufreq, cpuidle and scheduler events. The AOSP Wattson page (last updated 2 Dec 2026) lists SM8750 with the Samsung S25 as example; neither it nor the how-to page says how the SoC is detected. (The report's `ro.soc.model` and Linux Plumbers 2026 talk could not be found on 5 Dec and are dropped.) Whether it covers the Fold 7's top prime steps is untested.

Trace config for a 30-minute run (untested on the Fold 7):

```
buffers { size_kb: 262144 fill_policy: RING_BUFFER }
write_into_file: true
file_write_period_ms: 5000
duration_ms: 1860000
data_sources { config { name: "linux.ftrace" ftrace_config {
  ftrace_events: "sched/sched_switch" ftrace_events: "sched/sched_waking"
  ftrace_events: "power/cpu_frequency" ftrace_events: "power/cpu_idle"
  ftrace_events: "power/gpu_frequency" ftrace_events: "power/suspend_resume"
  ftrace_events: "thermal/thermal_temperature" ftrace_events: "thermal/cdev_update" } } }
data_sources { config { name: "linux.sys_stats" sys_stats_config {
  meminfo_period_ms: 1000 vmstat_period_ms: 1000 cpufreq_period_ms: 1000 } } }
data_sources { config { name: "linux.process_stats" process_stats_config { scan_all_processes_on_start: true } } }
data_sources { config { name: "android.power" android_power_config {
  battery_poll_ms: 1000 battery_counters: BATTERY_COUNTER_CHARGE
  battery_counters: BATTERY_COUNTER_CAPACITY_PERCENT battery_counters: BATTERY_COUNTER_CURRENT
  battery_counters: BATTERY_COUNTER_VOLTAGE } } }
data_sources { config { name: "android.surfaceflinger.frametimeline" } }
```

The cost of tracing in heat is unmeasured: run it as its own arm (same run with and without tracing, compared on the headroom curve).

SQL (untested on the Fold 7; trace_processor v59):

```
-- on-core ms per thread per 5 s window (slices crossing a window edge are not split)
SELECT t.name, CAST(s.ts/5e9 AS INT) AS win, s.cpu, SUM(s.dur)/1e6 AS on_cpu_ms
FROM sched s JOIN thread t USING(utid)
WHERE t.name GLOB '*ncod*' OR t.name GLOB '*eplay*'
GROUP BY t.name, win, s.cpu;
-- actual CPU clock per core
SELECT c.ts, t.cpu, c.value AS khz FROM counter c
JOIN cpu_counter_track t ON c.track_id = t.id WHERE t.name = 'cpufreq';
-- battery power
INCLUDE PERFETTO MODULE android.battery;
SELECT ts, current_avg_ua, capacity_percent, power_mw FROM android_battery_charge;
```

### C2. Direct power without root
Samsung's "Pause USB PD charging when gaming" needs "A PD charger (25W or higher, must support PPS function)" and a battery at 20 % or more [vendor]; press guides add Fast charging on. It works only for apps Game Booster treats as games (Banana Native declares the game category). A logging USB-C meter between charger and phone then reads the whole phone's input, conversion losses included. It is a separate arm and is never pooled with unplugged floor-test samples (D7.14). `dumpsys battery` current_now (RD6) needs its averaging and sign calibrated against such a meter.

### C3. Temperature truth
With headroom = (skin − 15)/30, +0.13 in 10 s is +3.9 °C, so the sensor sits near the chip. Cooling from 45 to 36 °C in 3 min gives a slow time constant of 196–301 s if the end temperature is 30–25 °C, which is why room temperature must be logged. Fit a two-node (die, skin) model to RD19, RD26 and RL3 by nonlinear least squares with a bootstrap over runs. Check skin with thermocouple tape on the glass and hinge; an IR thermometer only on matte tape of known emissivity. Log humidity: the cooler chilled a cell to 16 °C, and condensation forms below the dew point.

### C4. Frame timing
The app's pace lines already give per-thread on-core time, waits and the panel rate. FrameTimeline adds the compositor's present times, Perfetto adds clocks and placement. Have the app log CLOCK_BOOTTIME once a window to join them to within 1 ms.

### C5. Protocol for the next runs
- Cool start: headroom at or under 0.70 at the title screen, logged.
- ABBA order by coin, at least 21 minutes an arm (D7.14), room temperature and humidity every minute.
- Mount the cooler in a marked position and photograph it.
- Start Perfetto on the phone writing to a file, so a dropped wireless adb loses nothing (RD41).
- New fields for the kit: actual and capped CPU and GPU clocks; per-thread on-core time for the encoder, recording and replay threads; panel Hz each window; battery charge counter, current and voltage at 1 s and each cell's temperature; MemAvailable, swap, pswpin, pswpout; room temperature.

## Caveats (the report's own)
- It could not open the repository; every [F7] figure came from the brief (now checked in the staged folder).
- Per-core watts and DPC values are leads: second-hand chart readings and a patch read in snippets.
- Whether Wattson covers the Fold 7's top steps is untested.
- No Android 17 source and no Samsung fuel-gauge documentation were opened; the dual-cell gauge is uncharacterised.
- Older sources still in use and why: the GUM suite (still the standard), Politis–White and Patton–Politis–White (still the standard automatic block length), ISPASS 2019 (the only controlled same-model study found), Geekerwan forum readings of Oct–Nov 2024 (the only Oryon v2 per-core points found).

## Sources (as the report listed them)

- Perfetto CHANGELOG, https://github.com/google/perfetto/blob/main/CHANGELOG (v59.1 of 23 Oct 2026; read 4 Dec 2026)
- Aaron Kling, SM8750 CPU OPP patch, https://ratatoskr.run/b4-sent/2026/06/17096217 (5 Jun 2026; read again 5 Dec 2026)
- Androidperformance, Perfetto GPU and power counters, https://androidperformance.com/en/2026/05/04/Android-Perfetto-16-GPU-Power-Counters/ (4 May 2026)
- arXiv 2603.23640, sustained-load study (2026)
- PUMA, IEEE, https://ieeexplore.ieee.org/document/11664069 (2026)
- BIPM, JCGM publications and "News from JCGM, December 2025", https://www.bipm.org/documents/20126/58020018/News-from-JCGM-December-2025.pdf
- Ankit Sharma, SM8750 capacity and DPC patch, https://lkml.org/lkml/2025/12/26/230 (26 Dec 2025; read on 5 Dec through patchew, as lkml.org refused)
- Neil Armstrong, SM8650 capacity-dmips-mhz patches, https://lkml.iu.edu/2601.3/05454.html (28 Jan 2026) and v2, v3
- HotHardware, Galaxy Z Fold 7 review, https://hothardware.com/reviews/samsung-galaxy-z-fold7-review?page=2 (no date shown)
- Tech Advisor, Galaxy Z Fold 7 review, https://www.techadvisor.com/article/2840708/samsung-galaxy-z-fold-7-review.html (25 Jul 2025)
- Samsung support, Pause USB PD charging when gaming, https://www.samsung.com/sg/support/apps-services/pause-usb-pd-power-delivery-charging-when-gaming-feature-on-your-galaxy-device/ (current)
- Android Studio Power Profiler, https://developer.android.com/studio/profile/power-profiler (current)
- Ariadne (zram), https://arxiv.org/pdf/2502.12826 (Feb 2025)
- DVFS-aware DNN inference on GPUs, arXiv 2502.06295 (2025)
- TechPP, Samsung bypass charging, https://techpp.com/2025/01/07/how-to-use-samsung-bypass-charging-feature/ (7 Jan 2025)
- RealWorldTech forum, Geekerwan readings, https://realworldtech.com/forum/?curpostid=221177&threadid=221177 (12 Nov 2024)
- AOSP Wattson, https://source.android.com/docs/core/power/wattson/wattson (current)
- Android SystemHealthManager reference, https://developer.android.com/reference/android/os/health/SystemHealthManager (current)
- Perfetto docs: stdlib, frametimeline, battery counters, cpu-freq, trace config, https://perfetto.dev/docs/ (current)
- Perfetto trace proto, google/perfetto main, `protos/perfetto/trace/power/battery_counters.proto`, lines 28–29 (the 2021 copy, https://android.googlesource.com/platform/external/perfetto/+/55fac0c2d4020a4dbef64c90617ddac1d4e8e23d/protos/perfetto/trace/perfetto_trace.proto, gives the reverse sign)
- Qualcomm scheduler docs, https://docs.qualcomm.com/doc/80-70022-3/topic/scheduler.html
- Linux 6.6 schedutil, https://www.kernel.org/doc/html/v6.6/scheduler/schedutil.html
- ISPASS 2019 process variation study, https://bpb-us-e1.wpmucdn.com/sites.tufts.edu/dist/7/3034/files/2019/12/ispass19-processvariations.pdf
