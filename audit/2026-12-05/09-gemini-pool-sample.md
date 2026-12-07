# 09: Gemini-research and pool staged lines, seeded sample of 54 (GD 24, HD 15, GMD 3, XD 6, PD 6)

*The reviewer's report of 5 December 2026, as written, kept as the evidence behind the fixes. Only its scratch paths were shortened. This session read each finding again at its source before changing anything; the [README](README.md) says what changed and which findings were not taken up, and why.*
Reviewed 5 Dec 2026. Sources read: the phone's logs in `research/12-fold7-heat-fix/logs/` (1 Dec 23:30 log lines 1395–1600; run A and run E logs; the three thermalservice dumps; `2026-12-03-meminfo.txt`; run A and E notes); `chain-inbox/2026-12-04-fold7-runs/` (`timeline.tsv`, `readings.tsv`, `data.md`); `chain-inbox/2026-12-05-expert-measurement-gaps/derive.py` (rerun on a copy) and `derived.tsv`; `research/pool/data/*.json`, `research/pool/registry/projects.yaml`, DIGEST.md; `kit/f7kit/heat.py`, `doctor.py` (and `git show ce7128f:`); chain lines via `f7 chain show`. AOSP through raw.githubusercontent.com `aosp-mirror/platform_frameworks_base` android16-release (ThermalManagerService, BatteryStatsService, ZramWriteback, ActivityManagerService; md5 of TMS re-checked today). Own clones (scratch, not kept): `GoRhanHee/android_kernel_samsung_sm8750_pa2q` (blob-less, 72b1dfeb), `LineageOS/android_system_sepolicy` lineage-23.0 (b0769f3), `google/perfetto` (f9dfad9, plus 55fac0c, v40.0, v41.0), gists jjaychen1e, MrJanuzi, faizauthar12, `PeterKnecht93/SamsungSIOPCrypt`, `clangsdorff/patches_oneui9_a16port`, `BuSung-dev/Root-My-Galaxy-Payloads`, `aosp-mirror/kernel_common` heads (android16-6.12, android15-6.6). Raw files: torvalds/linux v6.10/v6.13/v6.14 `drivers/misc/{Kconfig,ntsync.c}`, v6.6 `schedutil.rst` and `zram.rst`, mainline `sm8750.dtsi`; LineageOS `sun.dtsi`, `android_hardware_qcom_thermal`, `android_hardware_google_pixel` thermal helper, `android_system_extras` simpleperf docs and `environment.cpp`; KHwang9883/MobileModels; mayusi/Calibrate-SoC README; samsung-gts9u `modules.load`. Shared clones: gamenative, proton-wine, fex, banana (v0.3.54). developer.android.com (AGI pages, BatteryManager). WebFetch: Root-My-Galaxy-Payloads #470, firerpa/lamda #31, jitsi-meet #14700. WebSearch snippets (weak) for GameBench, SamMobile/Galaxy Store, phonerepairguru/gizmochina, iFixit coverage, patchew/lkml, Samsung support pages, KIT DAC 2016. Refused by the proxy (not retried): web.archive.org, lkml.iu.edu, patchew.org, quality.gamebench.net, samsung.com, bandicootlab.com, news sites, arxiv.org.

## Counts
| Verdict | Data lines |
|---|---|
| primary-ok | 32 |
| repo-ok | 9 |
| drift | 9 |
| wrong | 2 |
| stale | 1 |
| unverifiable | 1 |

### Share per folder (seeded sample; exact Clopper–Pearson 95 % intervals)
| Folder | Lines | Sampled | Wrong or stale | Share | With drift | Share |
|---|---|---|---|---|---|---|
| `2026-12-04-gemini-research` (GD) | 116 | 24 | 0 | 0 % (0–14 %) | 2 | 8 % (1–27 %) |
| `2026-12-04-gemini-research-2` (HD) | 74 | 15 | 2 | 13 % (2–40 %) | 6 | 40 % (16–68 %) |
| `2026-12-04-gemini-measurement-gaps` (GMD) | 14 | 3 | 0 | 0 % (0–71 %) | 1 | 33 % (1–91 %) |
| `2026-12-05-expert-measurement-gaps` (XD) | 31 | 6 | 1 | 17 % (0–64 %) | 1 | 17 % (0–64 %) |
| `pool` (PD) | 30 | 6 | 0 | 0 % (0–46 %) | 2 | 33 % (4–78 %) |
| All five | 265 | 54 | 3 | 6 % (1–15 %), about 15 lines (3–40) | 12 | 22 % (12–36 %), about 59 lines (32–95) |

### Kinds that fail most
1. Present-tense claims resting on a dated snapshot: XD24 (a 2021 Perfetto commit), HD74 (a GitHub mirror last committed Nov 2025); outside the sample, PD28 (FEX-2612 was tagged hours after the pool ran).
2. Summaries of our own logs that round counts and timing: GMD12 (six samples at one cap pair; the log has seven at two), HD14 (when the caps fell), GD85 ("every clock at its top" for six minutes).
3. Details added beyond the source: HD68's "(default 10)", HD3's model name read from a model number, GD62's "many phones".
4. Generated framing in the pool: "newer than the research knows" comes from a registry `known` field that lags the chain (PD29, PD30; also PD28).
5. Labels from before the 5 Dec [F7-other] rule (GD13, HD34).

## Every data line
| ID | Verdict | Checked at | Note |
|---|---|---|---|
| GMD1 | primary-ok | perfetto f9dfad9 `src/trace_processor/perfetto_sql/stdlib/prelude/after_eof/views.sql` 19–29; `stdlib/android/gpu/frequency.sql` 20, 46 | `counter` view: id, ts, track_id, value, arg_set_id, no dur; `android_gpu_frequency` built from `gpufreq` tracks, columns as stated. |
| GMD7 | primary-ok | LineageOS `sun.dtsi` lines 27–28, 65–66, 159–160, 178–179 | 1792/238 (cpu0–5), 1894/588 (cpu6–7); 588/238 = 2.47; label names Qualcomm's tree. |
| GMD12 | drift | 1 Dec log lines 1401–1591 | Seven samples, not six; three at caps 1,785/1,689 (1402, 1547, 1591); the 48.1 maximum is line 1402's. F3. |
| HD3 | wrong | MobileModels `samsung_global_en.md`:268, :330; gist jjaychen1e `logs.log`:756; jitsi-meet #14700; lamda #31 | SM-S9010 is the Galaxy S22 (China), not the S23; the SIOP values (411/397/411, 224/215/224, LRP 152) match. F5. |
| HD74 | drift | linux v6.10/v6.13/v6.14 Kconfig and ntsync.c; aosp-mirror kernel_common heads 105b574, e148935 | Facts hold at the mirror's head, committed 19 Nov 2025; "still carries" is a year-old reading. Fold 7 conclusion stands. F10. |
| HD51 | primary-ok | pa2q kgsl_trace.h 26–30; kgsl_pwrctrl.c 268, 2410, 2501, 2511; kgsl_device.h 1139–1151; kgsl.c 1076; adreno-gpulist.h 2921–2930 | kHz (`gpu_freq/1000`), 0 at power-off, gpu_work_period, gpu_mem_total only with CONFIG_TRACE_GPU_MEM, gen8_0_0 GMU thermal flag. |
| HD57 | drift | run A log line 106; `2026-12-03-meminfo.txt`; RD5; STATE.md:20; doctor.py at ce7128f | errno 13 and the /proc/swaps denial hold; "max_map_count from the shell untested" conflicts with STATE.md:20 and the doctor's read. F9. |
| HD24 | primary-ok | clone of SamsungSIOPCrypt: README, `siopcrypt` 7–22, 55, 58, LICENSE, `git log` | MIT; 70610af 12 Jan 2026; four commits; a74f4ca 3 Oct 2026; quote exact. "No issues" not checked. |
| HD14 | drift | `timeline.tsv` run-a log lines 2462–2804 (01:44:08–01:44:33) | 0.71 → 0.84 in 10 s holds; CPU caps fell from the load's first window (2,400/2,438 at +5 s), GPU cap at +15 s. F2. |
| HD68 | wrong | TMS.java android16-release 101, 754–770, 866, 1030–1053, 1075–1077, 2207–2208 | N is required (`getNextArgRequired`); no default. Range, output text and the shell/root gate hold. F6. |
| HD10 | repo-ok | run E notes; verify-V1 quotes (news sites refused) | "camera-side back" in the notes; the teardown layout only through the repo's quotes of two news sites. |
| HD34 | drift | verify-V3.md:19 (bandicootlab.com, gsmarena.com refused) | Figures match the repo's quotes; label should be [F7-other] (BandicootLab's, GSMArena's units). F11. |
| HD19 | primary-ok | TMS.java android16-release 351–363, 1947–1948 | Status is the highest SKIN status the HAL reports; threshold loop starts at LIGHT, so index 0 is NaN. |
| HD4 | primary-ok | gist MrJanuzi `d2c8df1e` line 15; lamda #31 | "AP:221(284,80)" and "AP:29(129,100)" exact. |
| HD26 | primary-ok | a16port README lines 44, 53–54; tree `port/files/dvfs` | The three files listed together; the A14's plain siop XML files present. |
| HD28 | primary-ok | sepolicy lineage-23.0 `private/adbd.te` 108, 168; `private/shell.te` | Both adbd rules present; shell has no `apk_data_file` rule. |
| HD63 | primary-ok | BatteryStatsService.java android16-release 3056–3060, 3332–3352, 3379–3381 | Options real; `--model` gives "Unknown option"; `--usage` reads only `--proto` and `--accumulated`. |
| HD58 | primary-ok | sepolicy lineage-23.0 `private/shell.te` 444–445; RD4, RD6 | AOSP grants the shell `sysfs_batteryinfo`; the phone's denials (current_now, gpuclk) are recorded in RD6, RD4. |
| GD54 | primary-ok | system_extras lineage-23.0 simpleperf README 115–116; executable_commands_reference 520; environment.cpp 300–324 | Android Q+ on-device profiling of profileable apps, `-g`, `--trace-offcpu` limits, perf_harden set by simpleperf. |
| GD43 | primary-ok | pixel `thermal-helper.cpp` 718; qcom `thermalCommon.cpp` 49–50, 493 on | hotHysteresis is Pixel's; Qualcomm's reference uses 2 °C for SKIN, 5 °C otherwise, and re-estimates on each read. |
| GD102 | primary-ok | ZramWriteback.java android16-release 60–62, 125, 170–171 | Defaults 20 min, 180 min, 24 h, and idle-only scheduling. |
| GD30 | primary-ok | gist faizauthar12 build log line 1417; gts9u `modules.load` 155 | `cpufreq_limit.o` built in; `cpufreq_limit.ko` loaded. |
| GD44 | primary-ok | dumps after run A and run E, lines 11–18 | Cached block repeats run A's values except SKIN 37.6 °C, `mStatus=0`; only the HAL block is fresh. |
| GD13 | drift | Root-My-Galaxy-Payloads issue #470 | Device and kernel strings exact, opened 20 Nov 2026; label should be [F7-other] (an SM-F966B). F11. |
| GD6 | primary-ok | TMS.java android16-release 1881, 1967–1981 | `INACTIVITY_THRESHOLD_MILLIS = 10000`; samples cleared after 10 s without a call. |
| GD25 | repo-ok | Calibrate-SoC README 84, 228, 237; lkml listing refused | Two policies, Odin 3's 4,320,000 and 3,532,800 kHz read; the 4,089,600 kHz "Mobile SM8750" figure only through the repo. |
| GD107 | unverifiable | quality.gamebench.net refused; WebSearch | Page unreachable; a GameBench Labs PDF snippet describes 15 min of warm-up then 15 min of play, not 8. |
| GD36 | repo-ok | WebSearch snippets (Galaxy Store, SamMobile refused) | Snippets show a Feb 2021 Galaxy Labs piece with a ±2 °C slider; the store text only through the repo. |
| GD95 | primary-ok | run A log line 412; `readings.tsv` RR3 | 3,610 MiB swap with 2,732 MiB available at first frame; 4,706 MiB at 01:28. |
| GD42 | primary-ok | TMS.java android16-release 351–363, 828–836 | SKIN-only status from the cached map; the dump's fresh HAL read does not touch the cache. |
| GD68 | primary-ok | run E log lines 244, 13509; RR7 | 51 % → 28 % in about 29 min, 24 % at 03:42; about 2.1 A and 8 W recomputed. |
| GD74 | repo-ok | pa2q `sb_pass_through.c` 261, 300–325, 481, 634–637 | 0.5 A steering, status forced to "charging", `min_cap` default 200 read; 25 W PPS and running-game conditions only via snippets. |
| GD109 | repo-ok | WebSearch (KIT PDF, arXiv refused) | Prakash et al., DAC 2016, Exynos 5250 confirmed by snippets; the 25 ± 0.2 °C and 68–79 °C quotes only through the repo. |
| GD85 | drift | `timeline.tsv` run-e 03:34:33–03:41:01; dump E lines 23–29 | Temperatures and 13.7 K hold; top clocks in 64 of the last 78 windows, not throughout (dip 03:36:28–58). F7. |
| GD66 | primary-ok | pa2q `pa2q_kor_singlex_w00_r10.dts` 67, 82; `sec_charging_common.h` enum | `<0x0a 0x1e 0x1e 0x1e 0xe10>` = 10, 30, 30, 30, 3,600 s in the enum's order; S25+ tree, labelled so. |
| GD87 | repo-ok | arithmetic; Corning sheet (web.archive.org refused) | 0.327 + 0.469 + 0.012 ≈ 0.81 K/W, air 2.40, 3.21 in all, −75 % recomputed; Corning's thickness only through the repo. |
| GD49 | primary-ok | developer.android.com `/agi/start`, `/agi/devices`, `/agi` | AGI 3.3.3, USB, Android 11, debuggable, validation-clean, list ends at Adreno 660, APA recommended. |
| GD12 | primary-ok | MobileModels `samsung_global_en.md` 894, 900 | SM-F966U1 is the US Unlocked Galaxy Z Fold7, codename q7q. |
| GD62 | primary-ok | developer.android.com BatteryManager | Units and sign as stated; the doc says unsupported reads give Long.MIN_VALUE; "many phones" is not in it. |
| GD56 | primary-ok | banana v0.3.54 `vka_dev.c` 128–133, `vka_gprof.c` 143; patches 0007, 0012; run E log line 18 | Switches exist as named; `env DM_VK_OQ_SPLIT_PASS=1` in run E; no debug-utils labels in the code. |
| GD97 | primary-ok | linux v6.6 `zram.rst` 323–324, 377 | Writeback of idle or incompressible pages; `mm_stat`, `bd_stat` in 4 KB units. |
| GD77 | repo-ok | WebSearch snippets (phonerepairguru, gizmochina refused) | Gizmochina snippet matches; phonerepairguru's quote only through the repo. |
| XD19 | primary-ok | linux v6.6 `Documentation/scheduler/schedutil.rst` 140 | Formula exact. |
| XD1 | primary-ok | `timeline.tsv`; derive.py rerun (one column name mapped) | 191 windows, 76.0 (74.8–81.5) reproduced byte for byte; 180 at cap 20, 11 at cap 30, all status 3. |
| XD17 | repo-ok | WebSearch snippets (patchew, lkml refused); mainline `sm8750.dtsi`; LineageOS `sun.dtsi` | Unmerged (mainline has no capacity-dmips-mhz); values match sun.dtsi; date and replies only through snippets. |
| XD24 | stale | perfetto `battery_counters.proto` at 55fac0c, v40.0, v41.0, main | Since v41 the proto says negative is drain, positive charging; the cited 2021 text is gone. F1. |
| XD11 | primary-ok | derive.py rerun; `timeline.tsv` caps | 40.8 (39.2–42.7) and 42.9 (42.6–43.15) reproduced; run E's "top caps" hold in 60 of 72 windows. |
| XD25 | repo-ok | WebSearch snippets of Samsung support pages (samsung.com refused) | PD 25 W or more with PPS, a game running, battery 20 % or more; page itself unreachable. |
| PD22 | primary-ok | `git ls-remote` xlulx/DroidDeck-Proton; grep | Repository gone; one citation, `research/08-claude-build-plan-fold7-runtime-layer.md:272`. |
| PD20 | primary-ok | git.eden-emu.dev; grep | 404; one citation, `research/13-banana-native/design-patterns-and-engines/sources.md:11`. |
| PD17 | primary-ok | `git ls-remote` NotRexed/Hookshot; grep | Gone; two citations, `research/09-…:143`, `research/10-…:225`. |
| PD29 | drift | gamenative tags; chain D16.2, D16.46; STATE.md item 12 | Tags and dates hold; "newer than the research knows" is false: the chain has held it since 2 Dec. F8. |
| PD30 | drift | proton-wine tags; chain D13.10 | Five tags and dates hold; D13.10 already names 20261126 to -20261201 and the 3 Dec rebuild. F8. |
| PD25 | primary-ok | `git ls-remote` of gamehublite and slickdaddyy gamehub-oss | Same HEAD (e795454…) under both names. |

## Findings
### F1. XD24: stale: Perfetto's proto no longer calls positive current a drain, so the "contradiction" is gone
- **Says:** "Perfetto's trace proto says positive `current_ua` is "current drained from the battery" and negative is current from a charger; Perfetto's own battery page shows negative `batt.current_ua` in its example and positive current when charging on USB"
- **Source:** the cited commit 55fac0c (2021-06-11) and tag v40.0, `protos/perfetto/trace/power/battery_counters.proto`:28–29: "Positive values indicate current drained from the battery, negative values current feeding the battery from a charge source (USB)." From v41.0 on, and on main (f9dfad9), the same lines: "Negative values indicate current being drained from the battery and positive values indicate current feeding the battery from a charge source (USB)." (raw.githubusercontent.com/google/perfetto/v41.0/…; own clone). Android's BatteryManager: "Positive values indicate net current entering the battery from a charge source". Proto, Perfetto's page and Android now agree.
- **Fix:** `Perfetto's trace proto says positive `current_ua` is "current drained from the battery" and negative is current from a charger;` → `Perfetto's trace proto (since v41; a 2021 copy said the reverse) says negative `current_ua` is drain, positive charging;`; source `…/+/55fac0c2…/perfetto_trace.proto` → `google/perfetto main, protos/perfetto/trace/power/battery_counters.proto, lines 28–29`
- **Also stated in:** `chain-inbox/2026-12-05-expert-measurement-gaps/README.md:33` ("**Kept, with a contradiction:** Perfetto's proto calls positive battery current a drain…" → `**Kept:** Perfetto's proto (since v41) and its battery page agree: negative current is discharge (XD24).`); `research/14-expert-measurement-gaps/README.md:105` ("Perfetto's proto says positive `current_ua` is drain") and `:193` (the 55fac0c link); generated copies in `chain-inbox/judge/lines/2026-12-05-expert-measurement-gaps.json` and `chain-inbox/audit.json`. The device question (which sign Samsung's `current_now` uses: XO6, D7.37) stays open.

### F2. HD14: drift: the CPU caps fell during the 10-second rise, not "about 15 s in"
- **Says:** "Run A's save load raised headroom from 0.71 to 0.84 in 10 s (36.3 → 40.2 °C, +3.9 °C) … About 15 s in, Samsung cut the CPU and GPU caps, so the rise after that cannot test any heat model"
- **Source:** `chain-inbox/2026-12-04-fold7-runs/timeline.tsv`, run-a: 01:44:08 headroom 0.70, CPU caps 3532/4473, GPU cap 1200; 01:44:13 (save loaded, RD19) 0.71, CPU 3321/4089; 01:44:18 0.77, CPU 2400/2438; 01:44:23 0.84, CPU 2227/2246; 01:44:28 0.85, GPU cap 443; 01:44:33 back to 1200 and 3532/4473.
- **Fix:** `About 15 s in, Samsung cut the CPU and GPU caps, so the rise after that cannot test any heat model` → `Samsung cut the CPU caps from the load on (2,400/2,438 MHz at +5 s) and the GPU cap at +15 s, so no part of the rise is a clean test`
- **Also stated in:** `chain-inbox/2026-12-04-gemini-research-2/logic-and-conclusions.md:52` (RD19 add: "caps were cut about 15 s in"); `chain-inbox/2026-12-04-gemini-research-2/verification/verify-V2.md:25` ("After about 15 s Samsung throttled (CPU and GPU caps fell)"); `research/12-fold7-heat-fix/logs/2026-12-04-run-a-notes.md:28` ("CPU caps at the top clocks" at 01:44:13, where the log reads 3,321/4,089, one pair below the top).

### F3. GMD12: drift: seven samples at two cap pairs, not six at 1,996 / 1,958
- **Says:** "took 43.0–48.1 ms and 48.2–62.9 ms of core time a frame at CPU caps 1,996 / 1,958 MHz (six samples, one heavy scene)"
- **Source:** `research/12-fold7-heat-fix/logs/2026-12-01-233021-fold7-oot-banana-f7.log`: line 1402 "replay thread on a core 48.1 ms … encoder on a core 53.9 ms", whose pace line 1401 reads "CPU MHz 1785/1785 1689/1689"; lines 1445, 1465, 1519 and 1575 ("encoder on a core 62.9 ms") at "CPU MHz 1996/1996 1958/1958"; lines 1547 and 1591 at 1785/1689. Without line 1402 the replay range would be 43.0–46.8. `research/STALE-FIXED.md:92` already set the ledger to "Seven samples".
- **Fix:** `at CPU caps 1,996 / 1,958 MHz (six samples, one heavy scene)` → `at CPU caps 1,785/1,689–1,996/1,958 MHz (seven samples, one heavy scene)`
- **Also stated in:** `research/13-measurement-gaps/notes/verification/gap-cpu-heat-budget.verify.md:36` ("over six samples"; "both clusters at their caps (1,996 and 1,958 MHz)"); `research/13-measurement-gaps/claims-ledger.md:72` (seven, but "at their caps (1,996 and 1,958 MHz)"); `research/14-gemini-measurement-gaps/claims-ledger.md:17` (gm-11) and `research/14-gemini-measurement-gaps/02-verification.md:119` ("at caps of 1,996 / 1,958 MHz"); `chain-inbox/2026-12-04-queue/research-13-measurement-gaps-link5.md:36` (XGD16: "with both clusters capped at 1,996 / 1,958 MHz").

### F4. XD1, XD11 (derive.py): missing: the script behind every XD interval fails on the merged tree
- **Says:** "Computes every interval from the runs' windows (stationary bootstrap, automatic block length, fixed seed). Run from the repository root" (`chain-inbox/2026-12-05-expert-measurement-gaps/README.md:18`); data.md:3: "the intervals come from derive.py".
- **Source:** a copy of derive.py with only its two paths changed, run on 7cdab40: `KeyError: 'host_cpu_ms'` (line 118 asks for `host_cpu_ms`). `timeline.tsv` column 11 is `replay_cpu_ms`, renamed in 26c6fd5 (4 Dec 21:46 UTC), before derive.py's commit 03b8c31. With that one name mapped, the output is byte-identical to `derived.tsv`: the numbers stand.
- **Fix:** derive.py line 118 `"host_cpu_ms"` → `"replay_cpu_ms"`, then regenerate (values unchanged; row names change); XD11 `(`host_cpu_ms`)` → `(`replay_cpu_ms`)`
- **Also stated in:** `chain-inbox/2026-12-05-expert-measurement-gaps/derived.tsv` (rows `host_cpu_ms`), `data.md:17` (XD11), `research/14-expert-measurement-gaps/README.md:52`. No test runs derive.py, so nothing caught it.

### F5. HD3: wrong: SM-S9010 is a Galaxy S22, not an S23
- **Says:** "a Galaxy S23 (SM-S9010) (41.1 °C)"
- **Source:** KHwang9883/MobileModels `brands/samsung_global_en.md`:268 "`SM-S9010`: Galaxy S22 China"; :330 "`SM-S9110`: Galaxy S23 China". The gist (jjaychen1e, `logs.log`) names only SM-S9010 (29 times); its line 756, "SKIN:411 SKINF:397 SKINB:411", matches the line.
- **Fix:** `a Galaxy S23 (SM-S9010)` → `a Galaxy S22 (SM-S9010)`
- **Also stated in:** only HD3 and its generated copies (`chain-inbox/judge/lines/2026-12-04-gemini-research-2.json`, `chain-inbox/audit.json`); GD17 (`chain-inbox/2026-12-04-gemini-research/data.md:40`), `verify-T1.md:30` and `verify-V1.md:39` say only "SM-S9010".

### F6. HD68: wrong: the shell command has no default forecast
- **Says:** "`cmd thermalservice headroom N` takes N from 0 to 60 (default 10)"
- **Source:** ThermalManagerService.java (aosp-mirror/platform_frameworks_base, android16-release), line 1036 `forecastSecs = Integer.parseInt(getNextArgRequired());` (a missing N prints "Error: …" and returns −1, lines 1037–1039); help, lines 1075–1077: "headroom FORECAST_SECONDS … from [0,60]". `DEFAULT_FORECAST_SECONDS = 10` (line 101) is used only for the headroom callbacks (lines 2207–2208).
- **Fix:** `takes N from 0 to 60 (default 10)` → `needs N, 0 to 60 (no default)`; source `kit/f7kit/heat.py lines 33, 77` → `kit/f7kit/heat.py lines 44, 117–119`
- **Also stated in:** GD3 (`chain-inbox/2026-12-04-gemini-research/data.md:26`: "Forecasts of 0–60 s are accepted (default 10 s)"), true only of the callbacks. The kit always passes 10 (`kit/f7kit/heat.py:44`), so nothing breaks.

### F7. GD85: drift: top clocks in 64 of the last 78 windows, not throughout
- **Says:** "the phone held status 0 with every clock at its top for the last 6 minutes"
- **Source:** `timeline.tsv` run-e 03:34:33–03:41:01: 78 windows, all status 0, 14 below the top pair, among them 03:36:33 "GPU cap 1050, CPU 2918/3283", 03:36:38 "1100, 2918/3283", 03:36:43 "3072/3513"; from 03:35:01, 60 of 72 (derive's `E_porch_s0` has 72). RD32 (`chain-inbox/2026-12-04-fold7-runs/data.md:64`) already says "CPU caps 3,532 / 4,473 on 64". The temperatures (dump E lines 23–29) and the 13.7 K hold.
- **Fix:** `with every clock at its top for the last 6 minutes` → `with every clock at its top in 64 of its last 78 windows`
- **Also stated in:** `research/12-fold7-heat-fix/logs/2026-12-04-run-e-notes.md:36` (row "03:35–03:41 … 1,200 … 3.5 / 4.5 GHz"); XD2 (`chain-inbox/2026-12-05-expert-measurement-gaps/data.md:8`); GD115 (`chain-inbox/2026-12-04-gemini-research/data.md:168`); `research/14-gemini-measurement-gaps/02-verification.md:154`. The medians they quote stand.

### F8. PD29, PD30: drift: "newer than the research knows" is false; the pool registry's `known` lags the chain
- **Says:** "GameNative has 1 release newer than the research knows (v1.4.1, 25 Nov 2026): v1.4.2-prerelease (3 Dec 2026)"; "GameNative proton-wine has 5 releases newer than the research knows (proton-11.0-2-20261120, 20 Nov 2026): proton-11.0-3-20261203 …"
- **Source:** the tags hold (gamenative clone: v1.4.2-prerelease → f674209, 3 Dec; v1.4.1 → 14c5905; proton-wine clone: c26df91 26 Nov, 8b41bf1 27 Nov, adeddb9 30 Nov, 8baa117 1 Dec, 4e69a3f 3 Dec). But chain D16.2: "v1.4.2-prerelease (2 Dec, 645da3f, 42 commits on; since 3 Dec f674209 …)", with D16.46 and STATE.md item 12; D13.10: "GameNative's Proton 11.0-3 builds (`proton-11.0-3-20261126` to `-20261201`) … were rebuilt on 1 and 3 Dec 2026". The baseline is `research/pool/registry/projects.yaml:71` (`known: {release: v1.4.1, …}`) and `:92` (`known: {release: proton-11.0-2-20261120, …}`).
- **Fix:** in the registry, not the generated files: `known: {release: v1.4.1, date: 2026-11-25` → `known: {release: v1.4.2-prerelease, date: 2026-12-03`; `known: {release: proton-11.0-2-20261120, date: 2026-11-20` → `known: {release: proton-11.0-3-20261203, date: 2026-12-03`. In the lines: `newer than the research knows` → `newer than the pool's registry knew`
- **Also stated in:** `research/pool/DIGEST.md:34`, `:36`. The same framing in PD28 (`chain-inbox/pool/README.md:34`, `research/pool/DIGEST.md:38`) for FEX-2611.1, which the chain holds (D4.14, D13.18); PD28 is also stale now: the fex clone has tag FEX-2612 (76adaa0f6, 4 Dec 14:23 −0800), after the pool's run (`research/pool/data/state.json`: `last_run` 2026-12-04T15:37:24Z).

### F9. HD57: drift: "max_map_count from the shell untested" conflicts with STATE.md and the doctor's code
- **Says:** "zram0 and `max_map_count` from the shell are untested. `dumpsys meminfo` (run by system_server) prints the zram line instead" (label [F7])
- **Source:** `research/STATE.md:20`: "The GPU clock file (`gpuclk`) and `max_map_count` are not readable over adb on this firmware". `kit/f7kit/doctor.py` at ce7128f (2 Dec 12:31 UTC, the commit that added `f7 doctor`), line 32: `("max_map_count", "cat /proc/sys/vm/max_map_count"),`, so the doctor runs of 2 Dec (D10.1) and 3 Dec (RD4) both made the read; their raw output is on the Chromebook. Against it, `research/STALE-FIXED.md:269`: "Only `gpuclk` was tried". The dumpsys sentence is AOSP code (ActivityManagerService), a [doc] fact under [F7].
- **Fix:** `zram0 and `max_map_count` from the shell are untested` → `zram0 from the shell is untested; the doctor's `max_map_count` read (2, 3 Dec) is unrecorded`; label `[F7]` → `[F7]; [doc] (dumpsys)`. Then settle it from the doctor bundles and fix STATE.md:20 or STALE-FIXED.md:269.
- **Also stated in:** `research/STATE.md:20` (the opposite); `research/STALE-FIXED.md:269`; `research/memory-maps/02-*.md:43` ("expected to print 'Permission denied' … [inferred]").

### F10. HD74: drift: "still carries" rests on a mirror last committed 19 Nov 2025
- **Says:** "android16-6.12 still carries the 247-line stub with `depends on BROKEN`"
- **Source:** `git ls-remote https://github.com/aosp-mirror/kernel_common.git`: android16-6.12 → 105b5745f1d7, android15-6.6 → e148935a1d48, both committed 2025-11-19 (authored 2025-10-08), "UPSTREAM: crypto: essiv - Check ssize …". At that head: Kconfig 526–528 `depends on BROKEN`, ntsync.c 247 lines. Linux v6.10 Kconfig 508–510 has BROKEN; v6.14 has not, ntsync.c 1,218 lines. The Fold 7 conclusion (6.6, no ntsync.c) is unaffected.
- **Fix:** `android16-6.12 still carries` → `android16-6.12 carried (mirror, Nov 2025)`
- **Also stated in:** `chain-inbox/2026-12-04-gemini-research-2/verification/verify-V5.md:16`, `:105`.

### F11. GD13, HD34: drift: another person's Fold 7 is [F7-other]
- **Says:** GD13 label "[report] (Galaxy Z Fold 7 SM-F966B); [F7]"; HD34 label "[report] review sites, Fold 7".
- **Source:** `chain-inbox/README.md:83`: "[F7-other] another person's Fold 7 (saying whose)"; the chain's own precedent, D13.28: "[F7-other] (an SM-F966U's dump, One UI 8.0)".
- **Fix:** GD13 `[report] (Galaxy Z Fold 7 SM-F966B)` → `[F7-other] (an SM-F966B, issue #470)`; HD34 `[report] review sites, Fold 7` → `[F7-other] (BandicootLab's, GSMArena's)`
- **Also stated in:** none.

## Logic, conclusions, settings, builds and open items with a problem
| ID | Problem | Evidence | Proposed fix |
|---|---|---|---|
| XO6 (`chain-inbox/2026-12-05-expert-measurement-gaps/open.md:12`) | Its "sign of current_now" arm leans on a Perfetto contradiction that no longer exists | F1 | Keep the arm as Samsung's `current_now` sign only; drop "with a contradiction" (README:33) |
| RD19 add (`chain-inbox/2026-12-04-gemini-research-2/logic-and-conclusions.md:52`) | "caps were cut about 15 s in" | F2 | `caps were cut about 15 s in` → `CPU caps fell from the load, the GPU cap at +15 s` |
| K-model-e (`verify-V2.md:25`) | Treats the first 10 s as uncapped; the fitted +3.9 °C ran under CPU caps falling to 2,400/2,438 and 2,227/2,246 | F2 | Add "CPU caps falling from +5 s" beside "not a test" |
| cpu-heat-24, gm-11 | "about 16 to 21 fps from the CPU alone at that clock": the samples straddle 1.8 and 2.0 GHz caps | F3 | `at that clock` → `at 1.8–2.0 GHz caps` |
| XD intervals (all from derive.py) | Not reproducible on the merged tree | F4 | Fix derive.py line 118 |
| STATE.md:20, HD57, STALE-FIXED.md:269 | Disagree on whether `max_map_count` was read over adb | F9 | Read the doctor bundles, then fix one side |
| `research/pool/registry/projects.yaml:71`, `:92` (and FEX's) | `known` lags the chain, so the digest calls known releases new | F8 | Update `known` |
| `chain-inbox/pool/DATES.md:26` (PD22) | "only the raw Gemini report 10 names 'DroidDeck-Proton'"; reports 08 and 09 name it too, and 08:272 cites the xlulx address | grep | → `reports 08–10 name it; 08:272 cites the xlulx address` |

## Could not verify
- GD107: quality.gamebench.net refused; one WebSearch snippet (a GameBench Labs PDF) describes 15 min of warm-up then 15 min of play, against the line's 8. The cited page would settle it.
- GD25 (part): lkml.iu.edu/2606.3/02891.html (the 4,089,600 kHz "Mobile SM8750" listing) refused.
- GD87 (part): Corning's Victus 2 sheet through web.archive.org refused.
- GD74, XD25 (part): Samsung's support pages refused; 25 W PPS, a running game and 20 % only from search snippets (the kernel's `min_cap` default 200, `sb_pass_through.c:481`, fits 20 %).
- GD36, GD77, GD109, HD10, HD34, XD17: vendor, news, academic and mailing-list pages refused; checked only against the repo's quotes and search snippets.
- HD3 (part): HD2's A25 5G line (community.samsung.com) unreachable.
- HD24 (part): "no issues" (GitHub's issues page not opened).
- HD57 (part): the doctor's raw `max_map_count` output, on the owner's Chromebook.

## Not reached
None.

## Leads (from your own knowledge; not facts)
- GD28 (not sampled), medium confidence: retail Snapdragon 8 Elite prime cores top out at 4.32 GHz and the "for Galaxy" part at 4.47 GHz; the Odin 3's 4,320,000 kHz (Calibrate-SoC README:228) fits. A search snippet hinted that the lkml thread behind GD25's "Mobile SM8750" listing concerns an Odin 3-class board; if so, that label is off. Check lkml.iu.edu/2606.3/02891.html.
- Link 13, medium confidence (the facts are from the proton-wine clone): tag `proton-11.0-2-20261120` points at a23e5548d1e, the same commit as `-20261115`; 63a44331fa (#142, 20 Nov) is on branches only and in no tag. STATE.md calls a23e5548d1 "one commit before GameNative's own 20261120 build 63a44331fa". Which commit GameNative's `proton-11.0-2-arm64ec-13` was built from should be read from its release asset or build log.
- HD74, low relevance: ACK's android16-6.12 at android.googlesource.com (refused) may have moved past the GitHub mirror's Nov 2025 head; the Fold 7 runs android15-6.6 either way.
