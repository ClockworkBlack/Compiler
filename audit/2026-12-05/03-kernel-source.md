# 03: chain-inbox/2026-12-05-fold7-kernel-source (FKD1–FKD22, FKL1–FKL9, FKO1–FKO8, cpu-limiter-q7q.tsv)

*The reviewer's report of 5 December 2026, as written, kept as the evidence behind the fixes. Only its scratch paths were shortened. This session read each finding again at its source before changing anything; the [README](README.md) says what changed and which findings were not taken up, and why.*
Reviewed 5 Dec 2026. Sources read: the package itself, fetched from archive.org item `samsung-opensource-13292` (`SM-F966U_NA_16_Opensource.zip`, 641,658,301 bytes, md5 `037291dc63e4de3ba76e1cd1a4441182`, equal to the item's own metadata JSON; `unzip -l` dates 2025-08-27), unpacked in my work folder: `README_Kernel.txt`; in `Kernel.tar.gz` the nine board files `kernel_platform/msm-kernel/arch/arm64/boot/dts/samsung/foldable/q7q/q7q_usa_singlew_w00_r00…r08.dts`, `msm-kernel/Makefile`, `arch/arm64/configs/oem/sun_sec.config`, `drivers/cpufreq/cpufreq_limit.c`, `drivers/thermal/qcom/{bcl_soc.c, qti_bcl_pmic5.c, qti_bcl_common.h, thermal_pause.c}`, `common/drivers/thermal/{thermal_core.c, thermal_of.c}`, the SoC base tree `kernel_platform/qcom/opensource/devicetree/qcom/sun-v2.dts`, `vendor/qcom/opensource/graphics-devicetree/gpu/sun-v2-gpu{,-pwrlevels}.dtsi`, `vendor/qcom/opensource/graphics-kernel/{kgsl_pwrctrl.c, kgsl_pwrscale.c, kgsl.c, kgsl_trace.h, kgsl_power_trace.h, adreno-gpulist.h, adreno_hfi.h, adreno_gen8.c, adreno_gen8_hwsched.c, adreno_gen8_hwsched_hfi.{c,h}}`, `vendor/qcom/opensource/thermal-hal/thermalConfig.cpp`, `vendor/qcom/opensource/thermal-engine/`, the full file lists of both tarballs. The S25+ mirror `GoRhanHee/android_kernel_samsung_sm8750_pa2q` (blob:none clone, HEAD `72b1dfeb1fcf`, 20 Sep 2026): `pa2q_kor_singlex_w00_r10.dts`, the same driver and GPU files, `bcl_soc.c`, its tree listing and the `dts/vendor` link. In the repository: `research/12-fold7-heat-fix/logs/*.log` and the three thermalservice dumps; `chain-inbox/2026-12-04-fold7-runs/timeline.tsv` (all 976 windows, recomputed) and `data.md` (RD1, RD4, RD9, RD36); `chain-inbox/2026-12-05-predictive-models/logic-and-conclusions.md` (KL6); `chain/05-heat.md`, `chain/10-phone-platform.md`, `chain/11-gpu-and-qualcomm-driver.md`; `research/STATE.md`; `research/14-expert-measurement-gaps/README.md`; the Banana Native clone's `dm/gfx/vk_android/vka_perf.c`; `handoff/2026-12-05-gemini-primary-sources/` (README, prompt A, `results/P1-…/raw-report.md`, `checked-against-real-source.md`); `audit/2026-12-05/README.md`. One WebSearch (snippets only).

## Counts
| Verdict | Data lines |
|---|---|
| primary-ok | 14 |
| repo-ok | 0 |
| drift | 5 |
| wrong | 3 |
| stale | 0 |
| unverifiable | 0 |

## Every data line
| ID | Verdict | Checked at | Note |
|---|---|---|---|
| FKD1 | primary-ok | the zip (size, md5, `unzip -l`); archive.org metadata JSON (`publicdate` 2025-08-27); `README_Kernel.txt` lines 11, 19 | All figures hold: `BUILD_TARGET=q7q_usa_singlew`, `CHIPSET_NAME=sun`, four files dated 27 Aug 2025. Not matched to Samsung's portal (blocked here too). |
| FKD2 | drift | `msm-kernel/Makefile` lines 2–4; `chain-inbox/2026-12-04-fold7-runs/data.md:16` (RD4) | 6.6.57 holds. "The phone's own kernel line is unread" is not so: RD4 read `6.6.57-android15-8-…-4k` on the phone, 3 Dec (F7). |
| FKD3 | drift | board folder listing, `wc -l` (26,434–28,153); pa2q tree listing | Files, counts and camera/audio `q7q` trees hold. "Replaces 'no q7q board tree in the S25 releases'": the S25+ tree still has none (F6). |
| FKD4 | primary-ok | r08 lines 875–886; same node in r00–r07; `cpufreq_limit.c` 45–49, 728–744 | Rebuilt the TSV from r08: identical byte for byte. All three tables equal in r00–r08 and in pa2q r10. |
| FKD5 | primary-ok | TSV rows 3, 10–16; timeline.tsv | Seven pairs are rows 10–16; row 3 prime 3,840. Belongs-to's "confirms … rows are the chip's own steps" is more than a limiter table can show. |
| FKD6 | primary-ok | `sun-v2-gpu.dtsi` 9–13; `sun-v2-gpu-pwrlevels.dtsi` 26–31, 901–1097 | Six bins, their step counts and tops, bin 5's 15 steps, initial 13, the selectors hold; both files byte-identical in pa2q. |
| FKD7 | drift | the stored logs' `GPU MHz now/cap`; chain D5.3, D11.48 | Fact holds: the logs show all 15 steps (now ∪ cap). Cited lines do not: D11.48 is the busy burst and cache, D5.3 lists 1 Dec caps. |
| FKD8 | wrong | r08 2611–2614, 2835–2858, 3509–3546, 3724–3932, fixups 18367–18382; `bcl_soc.c` 89–107 | `socd` is the battery's charge (100 − %), trip at 10 % left, not SoC overcurrent (F1). "Shutdown trip" is type `hot`; 78 °C also pauses cpu2–7. |
| FKD9 | wrong | r08 3114–3124, 3177–3179, 478–560; r00–r07; pa2q r10 | Handle 0x02 is the PMK8550 ADC; channel 0x44 is labelled `pmk8550_xo_therm` in the same file; the six `sec-*` thermistors use 0x144–0x14b (F3). |
| FKD10 | wrong | `cpufreq_limit.c` 599–621, 753–805, 887–899, 1095–1106 | Files are made under kobject `cpufreq_limit` on the CPU subsystem root: `/sys/devices/system/cpu/cpufreq_limit/`; line 753's "/sys/power" comment is stale (F2). |
| FKD11 | primary-ok | `kgsl_pwrctrl.c` 90–120, 339–392, 394–420, 1204–1206, 1983–2008 | Holds as written. |
| FKD12 | primary-ok | `sun_sec.config` line 42 | `CONFIG_ZRAM_WRITEBACK=y`. |
| FKD13 | primary-ok | `Kernel.tar.gz` file list (207,186 entries); the two `drivers/misc/Kconfig`; `sun_sec.config` | No `ntsync` anywhere. |
| FKD14 | primary-ok | `thermalConfig.cpp` 1392–1420, 1761–1786, 2214–2215, 2270–2273 | Soc IDs 618/639, `sys-therm-2` thresholds, sensor limits hold. |
| FKD15 | primary-ok | `research/12-fold7-heat-fix/logs/2026-12-03-thermalservice.txt` 11–35 and the two later dumps; `Platform.tar.gz` list; `thermal-engine/` | Sensors and thresholds hold; no Samsung thermal code in the package. |
| FKD16 | drift | `kgsl_pwrctrl.c` 93–100, 374–383, 394–420, 532–542 | "Every path … lands in one level" overstated: `max_pwrlevel` clamps separately and shows in neither `thermal_pwrlevel` nor `max_gpuclk`; the GMU throttle too (F10). |
| FKD17 | primary-ok | `kgsl_pwrctrl.c` 1254–1274; `kgsl.c` 5136–5137 | Files and modes hold. |
| FKD18 | primary-ok | `sun_sec.config` 103; `kgsl_pwrctrl.c` 26–28, 263–268, 1290–1316; `kgsl_trace.h` 26–30; `kgsl_power_trace.h` | Guarded events and the unguarded `gpu_frequency` hold. |
| FKD19 | primary-ok | timeline.tsv (976 windows) against the TSV, recomputed | Every pair a row (rows 0–16 used, none outside); every GPU cap a bin-5 step (states 0–10). |
| FKD20 | drift | timeline.tsv, recomputed | Counts hold (116, 286/275, 310, 96, 93, 85). "93 at status 0, headroom 0.76–0.90": those 93 span 0.76–0.80; 0.90 is a status-2 window (F9). |
| FKD21 | primary-ok | `adreno-gpulist.h` 2902–2919, 2960, 2963–3003; `adreno_gen8_hwsched_hfi.h` 50–82; `.c` 2218–2243, 2301; `adreno_gen8_hwsched.c` 713–714 | Values hold. `gen8_0_0` carries the same flag and profile, so the GPU revision does not change it. |
| FKD22 | primary-ok | `adreno-gpulist.h` 2963–2980 | Values hold (same in `gen8_0_0`). |

## Findings

### F1. FKD8, FKL3, FKL7, FKO6, README Result bullets 3 and 6 (lines 8, 11): wrong: the `socd` zone is the battery's state of charge, not SoC overcurrent
- **Says:** FKD8 "`socd_gpu0` (SoC overcurrent trip, state 4)"; FKL3 "fixed caps from battery current and SoC overcurrent (1,100 to 900 MHz)"; FKL7 "900 MHz is exactly state 4, the fixed level of the SoC overcurrent map … If APC1 is the prime pair and the plateau was overcurrent, the cooler let the chip draw more current than the SoC limit allows"; README line 8 "the SoC overcurrent one at 900 MHz"; line 11 "Run E's 900 MHz plateau at status 0 may be the SoC overcurrent limit: a lead (FKL7)".
- **Source:** r08 2835–2858: zone `socd { … thermal-sensors = <0x36>; … socd-trip { temperature = <0x5a>; hysteresis = <0x00>; type = "passive"; phandle = <0x42>; }`; r08 2611–2614: `bcl-soc { compatible = "qcom,msm-bcl-soc"; #thermal-sensor-cells = <0x00>; phandle = <0x36>; }`; `kernel_platform/msm-kernel/drivers/thermal/qcom/bcl_soc.c` 97–106: `batt_psy = power_supply_get_by_name("battery"); … POWER_SUPPLY_PROP_CAPACITY, &ret); … *val = 100 - ret.intval;` (line 120 names it `battery_depletion`). So the 90 trip fires at 10 % charge or less. pa2q: same zone on `qcom,msm-bcl-soc` (r10 line 2483), `bcl_soc.c` byte-identical. Run E's 96 windows at 900 MHz ran 03:14:44–03:30:11 (timeline.tsv); RD36 (`chain-inbox/2026-12-04-fold7-runs/data.md:68`): "Battery 51 % at 03:07, 24 % at 03:41". The map could not act; FKL7's lead is ruled out and FKO6 answered.
- **Fix:** FKD8 `` `socd_gpu0` (SoC overcurrent trip, state 4)`` → `` `socd_gpu0` (battery at 10 % or less: `socd` reads 100 − charge %, trip 90; state 4)``. FKL3 `fixed caps from battery current and SoC overcurrent (1,100 to 900 MHz)` → `fixed caps from battery current (1,100 to 967 MHz) and a charge of 10 % or less (900 MHz)`. FKL7 → `Withdrawn 5 Dec: the 900 MHz map is the low-battery one (10 % or less); run E's battery read 51–24 % (RD36).` README line 8 `the SoC overcurrent one at 900 MHz` → `the low-battery one (10 % or less) at 900 MHz`; line 11 `Run E's 900 MHz plateau at status 0 may be the SoC overcurrent limit: a lead (FKL7).` → `Run E's 900 MHz plateau was not the kernel's low-battery map (battery 51–24 %).` FKO6: mark answered.
- **Also stated in:** `chain/11-gpu-and-qualcomm-driver.md:79` (D11.49 `an SoC overcurrent trip` → `a trip at 10 % charge`); `research/STATE.md:29` (`moves only at overcurrent, battery current limits or 78–95 °C` → `moves only at 10 % charge, battery current limits or 78–95 °C`, same length); `research/adreno-830/notes/verification/performance-power-observability.verify.md:218` ("at the SoC overcurrent trip (level 90…)"); `handoff/2026-12-05-gemini-primary-sources/PROMPT-A-fold7-kernel-and-firmware.md:147`; `…/results/P1-fold7-kernel-and-firmware/raw-report.md:22, 100, 196, 210, 280`; `…/checked-against-real-source.md:14`.

### F2. FKD10, FKO1, FKO7, README Result bullet 4 (line 9): wrong: the limiter files are in `/sys/devices/system/cpu/cpufreq_limit/`, not `/sys/power/`
- **Says:** "Samsung's limiter driver publishes `/sys/power/cpufreq_table` (mode 0444), `cpufreq_max_limit` …"; FKO1 and FKO7 ask the shell to read `/sys/power/cpufreq_table` and the others; README line 9 "publishes the live table and the cap in `/sys/power/`".
- **Source:** `cpufreq_limit.c` 1095–1106: `dev_root = bus_get_dev_root(&cpu_subsys); if (dev_root) { cflm_kobj = kobject_create_and_add("cpufreq_limit", &dev_root->kobj); … ret = sysfs_create_group(cflm_kobj, &cflm_attr_group);`. The group (lines 890–899) also holds `info` (0444, line 888) and `ab_enabled` (0644). Line 753 `/* sysfs in /sys/power */` is a stale comment. No other file in the package creates these (the only other users, the fingerprint and `sec_argos` drivers, call the in-kernel API). pa2q's file is identical.
- **Fix:** FKD10 `` publishes `/sys/power/cpufreq_table` `` → `` publishes `/sys/devices/system/cpu/cpufreq_limit/cpufreq_table` ``; FKO1 and FKO7 `` `/sys/power/cpufreq_table` `` → `` `/sys/devices/system/cpu/cpufreq_limit/cpufreq_table` `` (and add `info`); README line 9 `` in `/sys/power/` `` → `` in `/sys/devices/system/cpu/cpufreq_limit/` ``.
- **Also stated in:** `handoff/2026-12-05-gemini-primary-sources/results/P1-fold7-kernel-and-firmware/checked-against-real-source.md:24`. Already right, and contradicted by FKD10 as written: GD29 (`chain-inbox/2026-12-04-gemini-research/data.md:57`), GMD5 (`chain-inbox/2026-12-04-gemini-measurement-gaps/README.md:15`), gm-13 (`research/14-gemini-measurement-gaps/claims-ledger.md:19`).

### F3. FKD9, FKO2: wrong: `sys-therm-0`'s sensor is named in the same file: the PMK8550 XO thermistor
- **Says:** "`thermal-sensors = <0x02 0x44>` (a numbered channel, not named in the file) … Which one the trip reads is not stated in the files read"; FKO2 "The package cannot answer it: the SoC's base tree is not in it".
- **Source:** r08 3114–3124 `vadc@9000 { compatible = "qcom,spmi-adc5-gen3"; … phandle = <0x02>;` (the only handle 0x02 in the file; `__local_fixups__` marks sys-therm-0's `thermal-sensors` as local); 3177–3179 `pmk8550_xo_therm { reg = <0x44>; label = "pmk8550_xo_therm";`. The six Samsung thermistors read `io-channels = <0x02 0x146>`, `0x14b`, `0x144`, `0x14a`, `0x149`, `0x145` (lines 478–560): none is 0x44. Same in r00–r07 and in pa2q r10. The SoC base trees are in the package (`kernel_platform/qcom/opensource/devicetree/qcom/sun-v2.dts`, `sunp-v2.dts`; the kernel's `dts/vendor` is a link to that folder).
- **Fix:** FKD9 `(a numbered channel, not named in the file)` → `` (PMK8550 ADC channel 0x44, labelled `pmk8550_xo_therm`: lines 3114–3124, 3177–3179) ``; `Which one the trip reads is not stated in the files read` → `none of them is the trip's sensor`. FKO2: question → `What does sys-therm-0 (the PMK8550 XO thermistor) read in play; does it near 78 °C`; delete `The package cannot answer it: the SoC's base tree is not in it, and Samsung's HAL is closed (FKD15)`.
- **Also stated in:** `handoff/…/P1-fold7-kernel-and-firmware/checked-against-real-source.md:15` ("which one `sys-therm-0` reads is not in the package").

### F4. FKL7, FKO6: wrong: APC1 is cpu6–7, read in this package; a thermal pause leaves the CPUs online
- **Says:** FKL7 "Which cores APC1 holds is in the SoC's base tree, not in this package [lead]"; FKO6 reads "`/sys/devices/system/cpu/cpu6/online`".
- **Source:** `kernel_platform/qcom/opensource/devicetree/qcom/sun-v2.dts` 21544–21547: `apc1-mx-cx-pause { qcom,cpus = <0x16 0x17>; qcom,cdev-alias = "thermal-pause-C0";`; handles 0x16 and 0x17 are `cpu@10000` and `cpu@10100` (lines 164–199), the seventh and eighth CPU nodes: cpu6–7. `apc0-mx-cx-pause` holds cpu2–5 (`<0x12 0x13 0x14 0x15>`, alias "thermal-pause-3C"). `drivers/thermal/qcom/thermal_pause.c` 111: `ret = walt_pause_cpus(&cpus_to_pause, PAUSE_THERMAL);`: a pause, not a hot-plug, so `cpu6/online` stays 1.
- **Fix:** FKL7 withdrawn (F1). FKO6, if kept as a check: `` and `/sys/devices/system/cpu/cpu6/online` `` → `` and the `cur_state` of the cooling device typed `thermal-pause-C0` (cpu6–7) ``. FKL7's `staged KL6, on branch ccr-a0930d64-h6ei0x` is stale: KL6 is in this tree (`chain-inbox/2026-12-05-predictive-models/logic-and-conclusions.md:14`).
- **Also stated in:** none found.

### F5. FKL9, FKO8: wrong: 443 MHz is not "the only cap near" the GMU levels, and the logged cap cannot show a GMU cut
- **Says:** "Its levels, applied to 1,200 MHz, are 600, 444 and 240 MHz; the logs hold one window at 443 MHz (run A, headroom 0.85, thermal status 1), the only cap near any of them. … Whether the GMU's cut shows in the cap Banana Native reads is not known [lead]".
- **Source:** timeline.tsv: one window at 443 (run A 01:44:28, status 1, 0.85), but **44 at 607 MHz**, the step nearest 600 (run A from 01:49:08, status 3, headroom 0.99–1.03). Logs: `2026-12-02-162444-…log` has 5 at 443 (status 2, 0.95–0.97); `2026-12-01-233021-…log` 4 at 222 (status 4). The cap Banana Native logs is KGSL `max_gpuclk` (banana `dm/gfx/vk_android/vka_perf.c` 194–198), and `max_gpuclk_show` returns `pwrlevels[max(thermal_pwrlevel, pmqos_max_pwrlevel)].gpu_freq` (`kgsl_pwrctrl.c` 532–542): a kernel step. The GMU profile is sent one way (`H2F_MSG_THERM_TBL`, `adreno_gen8_hwsched_hfi.c` 2234); the F2H messages in `adreno_hfi.h` 470–496 include none for heat, so nothing read lets a GMU cut change that file or the `gpu_frequency` event (written at the kernel's level changes, `kgsl_pwrctrl.c` 263–268) [inferred from absence].
- **Fix:** FKL9 `the logs hold one window at 443 MHz (run A, headroom 0.85, thermal status 1), the only cap near any of them. A single window, so a lead, not a finding. Whether the GMU's cut shows in the cap Banana Native reads is not known [lead]` → `logged caps sit at these steps often (443: 1 window in run A, 5 on 2 Dec; 607: 44 in run A), but the cap is a kernel step (max_gpuclk) that the GMU's table does not set, so no logged cap can point to it [lead]`. FKO8: add `gpu_frequency may not show a GMU cut either (no GMU-to-kernel heat message in the files read)`.
- **Also stated in:** none.

### F6. FKD3, README Result bullet 1 (line 6): overreach: the package does not overturn "no q7q board file in the S25 trees"
- **Says:** README line 6 "It overturns "no q7q board file exists in the S25 trees" (Gemini report P1 and our own note)"; FKD3 Belongs to "replaces "no q7q board tree in the S25 releases"".
- **Source:** pa2q HEAD `72b1dfeb` tree: no path under `kernel_platform/msm-kernel/arch/arm64/boot/dts/samsung/foldable/`; its 76 `q7q` paths are audio and camera trees and audio configs only. The statement stays true (chain D10.50: "only the board tree is per model"); the Fold 7's own package supplies the board tree.
- **Fix:** README `It overturns "no q7q board file exists in the S25 trees" (Gemini report P1 and our own note).` → `The S25 trees lack it (D10.50); this package answers O10.9's board part.`; FKD3 `replaces "no q7q board tree in the S25 releases"` → `answers O10.9's board part (the S25 trees still lack it)`.
- **Also stated in:** none beyond the two.

### F7. FKD2, FKD1–FKD22: drift: the match with the owner's firmware (assignment step 2)
- **Says:** FKD2 "the phone's own kernel line is unread (O10.1)"; only FKD1, the last Result bullet and FKO3 say the package is not the phone's build.
- **Source:** RD4 (`chain-inbox/2026-12-04-fold7-runs/data.md:16`): "`f7 doctor`, 3 Dec 20:45: kernel `6.6.57-android15-8-…-4k`, page size 4096" [F7]; the package's Makefile: 6.6.57. Package: SM-F966U (not U1), Android 16, files of 27 Aug 2025; phone: F966U1UES5AYJ3, One UI 8.0, Android 16, a later month by its code [inferred]. Stability: `cpufreq_limit.c`, `kgsl_pwrctrl.c`, `adreno-gpulist.h`, `bcl_soc.c`, `sun-v2-gpu.dtsi` and `sun-v2-gpu-pwrlevels.dtsi` are byte-identical to the S25+ tree of Sept 2026; the limiter tables, the GPU, `socd`, BCL, PMIC and `sys-therm-0` maps and trips are identical in r00–r08 and match pa2q r10. So the values FKD4–FKD9 and FKD21–FKD22 rest on most likely hold on the phone's build [inferred]; the exact build is unproven (FKO3). Lines that assume the match without saying: FKD3, FKD4, FKD8, FKD21, FKD22 ("the Fold 7's"), FKL1, FKL3, FKL6, FKL9.
- **Fix:** FKD2 `the phone's own kernel line is unread (O10.1)` → `the phone's kernel, read 3 Dec, is 6.6.57-android15-8 (RD4)`. In "Where each Source points", add once: `All values are the SM-F966U release of Aug 2025, not proven to be the phone's build (FKO3).`
- **Also stated in:** none.

### F8. FKD8, FKL5: drift: the 90 °C trip is type `hot`, and the 78 °C trip also pauses cpu2–7
- **Says:** FKD8 "a shutdown trip at 90 °C"; FKL5 "An 80 °C trip on `sys-therm-0` maps CPU hot-plug devices for cpu3–cpu7. If that sensor can reach 80 °C, cores go offline."
- **Source:** r08 3542–3546 `shutdown-trip { temperature = <0x15f90>; hysteresis = <0x00>; type = "hot"; }`; `common/drivers/thermal/thermal_core.c` 342 `if (trip_type == THERMAL_TRIP_HOT && tz->ops->hot)`, and no thermal driver in the package sets `.hot`: the kernel only traces it. r08 3864–3877: at `trip-config0` (78 °C) `apc1_cdev` and `apc0_cdev` state 1 (fixups 18367, 18371: `APC1_MX_CX_PAUSE`, `APC0_MX_CX_PAUSE`, cpu6–7 and cpu2–5, F4) and `cdsp_cdev` 5 to max, beside `gpu_cdev`.
- **Fix:** FKD8 `and a shutdown trip at 90 °C` → `and a 90 °C trip named shutdown of type hot, which the kernel only traces; its 78 °C trip also pauses cpu2–5 and cpu6–7`. FKL5 `An 80 °C trip on` → `A 78 °C trip pauses cpu2–7 and an 80 °C trip on`.
- **Also stated in:** none.

### F9. FKD20: drift: the headroom range belongs to all 96 windows, not the 93 at status 0
- **Says:** "the GPU sat at state 4, 900 MHz, in 96 windows, 93 of them at status 0, headroom 0.76–0.90, 85 of them with CPU rows 8 or 9".
- **Source:** timeline.tsv recomputed: at 900 MHz, status 0: 93 windows, headroom 0.76–0.80; status 1: 2 (0.87–0.88); status 2: 1 (0.90). Also: run E has GPU states 5–8 in 14 windows, 12 of them at status 0 (832 MHz), so "those GPU states occur only at thermal status 3" holds for run A only, as the line's "Run A (bare):" frames it.
- **Fix:** `93 of them at status 0, headroom 0.76–0.90` → `93 of them at status 0 (headroom 0.76–0.80; all 96: 0.76–0.90)`.
- **Also stated in:** RD9 (`chain-inbox/2026-12-04-fold7-runs/data.md:26`) already has it right ("at 0.76–0.80").

### F10. FKD16, FKL3: drift: not every GPU cap lands in `thermal_pwrlevel`
- **Says:** FKD16 "Every path that caps the GPU lands in one level"; FKL3 "goes through PM QoS and moves the same `thermal_pwrlevel` (FKD16)".
- **Source:** `kgsl_pwrctrl.c` 394–420: `max_pwrlevel_store` sets `pwr->max_pwrlevel` directly; 93–100 `_adjust_pwrlevel` clamps to `max_t(u32, pwr->max_pwrlevel, thermal_pwrlevel)` where `thermal_pwrlevel = max(thermal_pwrlevel, pmqos_max_pwrlevel)`; `thermal_pwrlevel_show` (374–383) and `max_gpuclk_show` (532–542) show only the thermal and QoS levels. A `max_pwrlevel` cap shows in neither file the app or the kit reads; QoS writes move `pmqos_max_pwrlevel`, not `thermal_pwrlevel`; the GMU throttle (FKD21) is separate.
- **Fix:** FKD16 `Every path that caps the GPU lands in one level:` → `Every heat and QoS path lands in one level (max_pwrlevel and the GMU's throttle do not):`. FKL3 `` moves the same `thermal_pwrlevel` `` → `` moves `pmqos_max_pwrlevel`, which the `thermal_pwrlevel` file also shows ``.
- **Also stated in:** none.

### F11. FKD7: drift: the cited chain lines do not record 15 logged steps
- **Says:** "The phone logs 15 steps from 1,200 to 160 MHz (chain D5.3, D11.48)".
- **Source:** `chain/11-gpu-and-qualcomm-driver.md:78` D11.48 is "the busy burst … the cache table"; `chain/05-heat.md:23` D5.3 lists 1 Dec caps (607–967, 443–660, 389–607, 160/222). The stored logs do show all 15 as now or cap values (342 only as a "now" value).
- **Fix:** `(chain D5.3, D11.48)` → `(the stored logs' GPU MHz lines, now and cap)`; Source `FKD6; chain D5.3, D11.48` → `FKD6; research/12-fold7-heat-fix/logs/*.log`.
- **Also stated in:** none.

### F12. cpu-limiter-q7q.tsv: drift: column `logged_pair_on_the_phone` marks only rows 10–16
- **Says:** "yes" on rows 10–16 only (the 1–2 Dec pairs of D10.51).
- **Source:** FKD19 (recomputed): the 3–4 Dec logs use rows 0–16, row 3 included (FKD5). My rebuild of columns 1–4 from r08 is identical to the file.
- **Fix:** header `logged_pair_on_the_phone` → `pair_in_D10_51`, or mark rows 0–9 "3–4 Dec".
- **Also stated in:** none.

### F13. README line 3; handoff P1 files: stale: the prefix is FK since today's rename
- **Says:** README line 3 "Prefix **ZK** (ZKD data, ZKL logic, ZKO open items)"; `handoff/2026-12-05-gemini-primary-sources/README.md:15` and `…/checked-against-real-source.md:3` "ZK lines".
- **Source:** `audit/2026-12-05/README.md:57`: "ZKD1–22, ZKL1–9, ZKO1–8 | FKD, FKL, FKO, same numbers".
- **Fix:** `Prefix **ZK** (ZKD data, ZKL logic, ZKO open items)` → `Prefix **FK** (FKD data, FKL logic, FKO open items)`; `ZK lines` → `FK lines` (both handoff files).
- **Also stated in:** the two handoff files named.

### F14. Gemini P1 (assignment step 5): what the staged lines rightly rejected, and what they should flag
- **Rests on Gemini:** no staged line; every figure was re-read in the package (FKD22's note on K10 is right: 12 MiB is `adreno-gpulist.h` 2976, not `sun-gpu.dtsi`).
- **Rightly rejected:** the padded hash `aa4ef590…`; the paraphrased quotes of K4, K5, K6; K6's function `kgsl_pwrctrl_set_thermal_pwrlevel` (does not exist); K10's `qcom,gmem-size` in `sun-gpu.dtsi`; K3's path `kernel_platform/msm-kernel/arch/arm64/boot/dts/vendor/qcom/opensource/graphics-devicetree/…` (raw-report.md:81): wrong in pa2q too, where `dts/vendor` is a link (mode 120000) to `../../../../../qcom/opensource/devicetree` and the file sits at `vendor/qcom/opensource/graphics-devicetree/gpu/`; so the check file's "the S25+ mirror may lay it out that way; not checked" (line 11) can read "pa2q lays it out the same: Gemini's path is wrong there too". K5's "likely has additional skin or hinge sensors": the GPU maps equal the S25+'s.
- **Should flag:** K5 and prompt A's S4 "SoC overcurrent" (F1: battery charge), which the check file passes as "Number holds"; the check file's "which one `sys-therm-0` reads is not in the package" (F3) and "limiter files under `/sys/power/`" (F2). K1, K2, K9: see below.

## Logic, conclusions, settings, builds and open items with a problem
| ID | Problem | Evidence | Proposed fix |
|---|---|---|---|
| FKL1 | Assumes the package is the phone's build without saying | F7 | `The Fold 7's CPU caps are` → `The Fold 7's CPU caps (in this SM-F966U release) are` |
| FKL3 | `socd` misread (F1); QoS writes move `pmqos_max_pwrlevel` (F10) | `bcl_soc.c` 97–106; `kgsl_pwrctrl.c` 339–353, 374–383 | F1 and F10 fixes |
| FKL5 | Leaves out the 78 °C pause of cpu2–5 and cpu6–7; the sensor is known (XO thermistor) | r08 3864–3872, 3177–3179 | F8 fix |
| FKL6 | Omits the PMIC path: `pm8550ve_d_gpu` at 95 °C also gives states 5 to max. Could add: at 78 °C cpu6–7 would be paused, yet run A's threads ran there (KL6) | r08 3821–3826; KL6 | `unless sys-therm-0 passed 78 °C, which nothing logged shows` → `unless sys-therm-0 passed 78 °C (which would have paused cpu6–7, where run A ran: KL6) or a PMIC 95 °C` |
| FKL7 | Rests on the `socd` misread; APC1's cores are in the package; KL6 is merged | F1, F4 | Withdraw (F1 text) |
| FKL8 | "if the shell can read them": RD4 read `thermal_pwrlevel` 0 and `max_pwrlevel` 0 over adb on 3 Dec | `chain-inbox/2026-12-04-fold7-runs/data.md:16` | `` `thermal_pwrlevel` or `/sys/kernel/gpu/` if the shell can read them `` → `` `thermal_pwrlevel` (adb reads it: RD4) or `/sys/kernel/gpu/` if readable `` |
| FKL9 | "the only cap near any of them" wrong; a GMU cut cannot reach the logged cap as far as the source shows | F5 | F5 fix |
| FKO1 | Wrong path; `info` (0444) left out | F2 | F2 fix |
| FKO2 | Sensor already answered by the package; only the reading in play is open | F3 | F3 fix |
| FKO5 | Partly answered in this README: thermal-HAL thresholds (FKD14); revision-2 flags are in `adreno-gpulist.h` 2963–2980 (FKD21, FKD22), not `sun-v2-gpu.dtsi` | FKD14, FKD21, FKD22 | Delete `` the `vendor/qcom/opensource/thermal-hal` thresholds, `graphics-kernel` revision-2 feature flags (`sun-v2-gpu.dtsi`), `` |
| FKO6 | Answered no: the 900 MHz map needs 10 % charge; run E read 51–24 %. Its `cpu6/online` check cannot see a pause | F1, F4 | `Answered 5 Dec: not the low-battery map (RD36); FKL7 withdrawn` |
| FKO7 | Wrong path (F2); `thermal_pwrlevel`, `max_pwrlevel` already readable and `gpuclk` refused (RD4) | RD4 | F2 fix; drop `thermal_pwrlevel` from the list (RD4) |
| FKO8 | The test as written may not see a GMU cut (F5) | F5 | F5 fix |

## Could not verify
- FKD1, FKO4: that the archive.org zip is Samsung's own file. Samsung's sites are blocked here; the md5 matches only archive.org's listing. Verify: opensource.samsung.com's SM-F966U row (size 641,658,301, md5).
- FKO3: whether F966U1UES5AYJ3's kernel source equals this release. Verify: Samsung's SM-F966U1 package for that build (compare `README_Kernel.txt`, the board file hashes).
- Gemini K1 (portal refused) fits this session's block; K2 (no Fold 7 kernel mirror on code hosts): one WebSearch for "q7q" Samsung kernel source on GitHub returned no q7q repository (weak, snippets only); K9 not tested.
- Whether the adb shell may read the limiter, `/sys/kernel/gpu/` and cooling-device files (SELinux): the phone only.

## Not reached
None.

## Leads (from your own knowledge; not facts)
- Samsung's US carrier and unlocked Fold 7 (SM-F966U, SM-F966U1) most likely share the `q7q_usa_singlew` kernel build. Confidence medium. Check: `README_Kernel.txt` in Samsung's SM-F966U1 package.
- The GMU's percentage throttle is most likely clock-cycle skipping inside the GPU, like BCL's (which the kernel counts: `adreno_gen8.c` 2781–2801, `trace_kgsl_bcl_clock_throttling`), so it may show only as lower throughput at an unchanged clock. Confidence low to medium. Check: a Perfetto trace with GPU counters over a hot run.
- Perfetto's `power/gpu_frequency` on a retail (user) build depends on the tracefs SELinux labels as well as the kernel config. Confidence medium. Check: a 10 s `perfetto` trace with that ftrace event over adb.
