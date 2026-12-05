# Data: what the fact-checkers established from the two Gemini reports

Staged for the chain (see [README.md](README.md)). Only confirmed claims, the corrected wording of corrected claims, and verified [new] findings are here. Refuted and unverifiable claims are in [rejected.md](rejected.md).

**Belongs to** (added later on 4 Dec, when the fold-in plan was drawn up) names the chain link each line is bound for, by its fact, and the chain or staged lines it adds to, refines, confirms or corrects, as the "What this changes" tables of [logic-and-conclusions.md](logic-and-conclusions.md) have them. A line that names two links belongs in the first and is cited from the second.

**From** names the verify file and its row: T1 = [verification/verify-T1.md](verification/verify-T1.md), and so on to T7. "new" means a [new] finding of that checker. Where a line rests on our own logs, I re-derived the number myself on 4 Dec 2026 (python3 over the files named) and say so.

Short source names:

- **A** = [run A log](../../research/12-fold7-heat-fix/logs/2026-12-04-013335-fold7-oot-run-a.log), **E** = [run E log](../../research/12-fold7-heat-fix/logs/2026-12-04-030731-fold7-oot-run-e-cooler.log).
- **dump 3 Dec**, **dump A**, **dump E** = [2026-12-03-thermalservice.txt](../../research/12-fold7-heat-fix/logs/2026-12-03-thermalservice.txt), [2026-12-04-0214-thermalservice-after-run-a.txt](../../research/12-fold7-heat-fix/logs/2026-12-04-0214-thermalservice-after-run-a.txt), [2026-12-04-0342-thermalservice-after-run-e.txt](../../research/12-fold7-heat-fix/logs/2026-12-04-0342-thermalservice-after-run-e.txt).
- **TL** = [timeline.tsv](../2026-12-04-fold7-runs/timeline.tsv), **CE** = [charging-events.tsv](../2026-12-04-fold7-runs/charging-events.tsv), **RR** = [readings.tsv](../2026-12-04-fold7-runs/readings.tsv), **RD** = the run data in [../2026-12-04-fold7-runs/data.md](../2026-12-04-fold7-runs/data.md).
- **AOSP-TMS** = ThermalManagerService.java in the GitHub mirror raw.githubusercontent.com/aosp-mirror/platform_frameworks_base, branch android16-release (googlesource itself was blocked; T1 read it 4 Dec 2026).
- **pa2q** = Samsung's public SM8750 kernel source, raw.githubusercontent.com/GoRhanHee/android_kernel_samsung_sm8750_pa2q (commit 72b1dfeb, 20 Sep 2026, per T4). pa2q is a Galaxy S25 model with the same SM8750 chip: T2 and T4 call it the S25+, T1 calls it the S25 Ultra. I name it "pa2q" to stay with what all three agree on.
- **runner source** = the Banana Native source copy the checkers read (`dm/gfx/vk_android/…`, `android/app/…`); I re-read the lines quoted.

Labels: [F7] measured on the owner's Fold 7; [8E] another Snapdragon 8 Elite device (named); [other] different hardware (named); [doc] official documentation or source code; [vendor] maker's material; [report] a user's report (device named); [inferred] reasoning (from the lines named); [lead] a pointer not yet confirmed. Gemini's "[Samsung]" is replaced by [report] or [other] with the device named, or by [doc] where the checker read Samsung source code.

## Topic 1: Samsung's SKIN sensor and Android's headroom

| ID | Data | Label | Source | From | Belongs to |
|---|---|---|---|---|---|
| GD15 | Samsung kernels have a `samsung,sec-thermistor` driver (drivers/hwmon/sec_thermistor.c). It turns ADC readings into temperature through device-tree `adc_array`/`temp_array` tables in tenths of °C, for board sensors such as `sec-ap-thermistor`. Seen on the Galaxy Note10 (d2 tree), the Galaxy A71 (built in, not a .ko) and pa2q | [doc] (Note10, A71 and pa2q source; A71 build and boot logs) | raw ianmacd/d2s exynos9820-d2_common.dtsi lines 768–779: `compatible = "samsung,sec-thermistor"; … thermistor_name = "sec-ap-thermistor";`; gist.github.com/faizauthar12/744c4b02… (11 Sep 2020): "CC drivers/hwmon/sec_thermistor.o"; gist …/1947b242… (31 May 2020, SM-A715F): "sec-ap-thermistor successfully probed." | T1 P-T1-07 / S-T1-06 confirmed with corrections | link 10 |
| GD16 | pa2q's device tree defines thermistor nodes sec-ap, sec-lp, sec-pa, sec-cf and sec-wf. It is the closest public stand-in for the missing Fold 7 (q7q) kernel. Whether the Fold 7 has the same nodes is not known | [doc] (pa2q source) | pa2q `…/dts/samsung/pa/pa2q/pa2q_kor_singlex_w00_r10.dts` lines 418–483 | T1 new N6 | link 10 |
| GD18 | A Galaxy S9+ log (2019) has SDHMS "ATC" lines with an ambient-temperature estimate and front and back skin sub-models per source (F_AP, F_RF, B_AP, B_RF …) | [report] (Galaxy S9+) | gist.github.com/MrJanuzi/d2c8df1e… ("Unlock s9plus", 11 May 2019): "ATC: Ambient Temperature = 23.49, Skin temperature = F_AP[26.50], F_RF[26.30], B_AP[26.30], B_RF[26.10]" | T1 S-T1-09 confirmed | link 5 |
| GD21 | Older Samsung Qualcomm phones carry a HIDL thermal extension `vendor.samsung.hardware.thermal@1.0` (Galaxy Tab A7 framework matrix; Galaxy S23 tree next to Qualcomm's thermal-engine-v2). The Fold 7 talks to an AIDL v3 thermal HAL instead (GD8) | [doc] (LineageOS device trees for Tab A7 and S23) | raw gta4l-common lineage-24.0 framework_compatibility_matrix.xml lines 26–33; raw LineageOS/android_device_samsung_sm8550-common/lineage-24.0/proprietary-files.txt lines 1047–1054 ("# Thermal engine", vendor/bin/thermal-engine-v2 …) | T1 S-T1-04 corrected; T1 P-T1-13 / S-T1-03 corrected | link 5 |
| GD23 | Qualcomm kernels define virtual thermal zones as the maximum or a weighted average of named sensors (qti_virtual_sensor.c). Nothing links the Fold 7's SKIN to this driver | [doc] | raw LineageOS/android_kernel_qcom_sm8250/lineage-20/drivers/thermal/qcom/qti_virtual_sensor.c lines 167–171: `.virt_zone_name = "gpu-skin-avg-step"`, `.logic = VIRT_WEIGHTED_AVG` | T1 S-T1-05 corrected | link 5 |

## Topic 2: Samsung's throttling rules

| ID | Data | Label | Source | From | Belongs to |
|---|---|---|---|---|---|
| GD30 | Samsung kernels build `cpufreq_limit`: built in on the Galaxy A71, loaded as `cpufreq_limit.ko` on the Galaxy Tab S9 Ultra (SM8550) | [doc] (A71 build log; Tab S9 Ultra device tree) | gist faizauthar12/744c4b02…: "CC drivers/cpufreq/cpufreq_limit.o"; raw samsung-gts9u/android_device_samsung_gts9uwifi/lineage-23.2/modules.load lines 155–156: "cpufreq_limit.ko" | T2 P-T2-03 confirmed; T2 S-T2-04 corrected | link 10 |

## Topic 3: profiling without root

| ID | Data | Label | Source | From | Belongs to |
|---|---|---|---|---|---|

## Topic 4: measuring power

| ID | Data | Label | Source | From | Belongs to |
|---|---|---|---|---|---|

## Topic 5: thermal mass and the cooler

| ID | Data | Label | Source | From | Belongs to |
|---|---|---|---|---|---|
| GD80 | The Fold 6 had a vapor chamber about 1.6 times the Fold 5's and a single-layer main board | [vendor] (Galaxy Z Fold 6) | news.samsung.com/global/galaxy-unpacked-2024-a-look-inside-the-galaxy-z-fold6 (2024-07-23): "approximately 1.6 times the size of the Galaxy Z Fold5's" | T5 P-T5-03 confirmed | link 5 |
| GD82 | Panasonic's PGS graphite sheet is 10–100 µm thick with in-plane conductivity 700 W/(m·K) at 100 µm to 1,950 W/(m·K) at 10 µm, and keeps it "if sharp folds are avoided". Which grade the Fold 7 uses is unknown | [vendor] | farnell.com/datasheets/1952012.pdf (Panasonic paper, undated): "700 to 1950W/m.K which is two to five times higher than copper"; "its thermal conductivity is unaffected if sharp folds are avoided" | T5 P-T5-05 confirmed (figures) | link 5 |
| GD87 | With assumed layers (0.55 mm glass at 1.05 W/(m·K), 0.15 mm adhesive at 0.20, 0.30 mm steel) over 16 cm², the stack is 0.81 K/W. A uniform 0.10 mm air gap adds 2.40 K/W, 3.21 K/W in all, which cuts that path's conductance by about 75 %. Corning gives Victus 2 a thickness of 0.4–1.2 mm and no conductivity; the Fold 7's back-glass thickness is unknown | [inferred] (assumed values) | T5's recomputation; corning.com Gorilla_Glass_Victus_2_PI_Sheet.pdf (archive 2024-11-16): "Thickness ... 0.4 mm – 1.2 mm" | T5 P-T5-intro-R confirmed (arithmetic); T5 P-T5-09 corrected | link 5 |
| GD89 | The PinePhone battery model Gemini cited uses a specific heat of 1,100 J/(kg·K) and one convection coefficient of 15 W/(m²·K). Its 10 s and 100 s time constants are electrochemical, not thermal | [other] (PinePhone, computational model) | pmc.ncbi.nlm.nih.gov/articles/PMC13456260/ (PLOS ONE): "cpr 1100 J/(kg·K) Specific heat"; "τ1(−R1C1) 10 s Electrochemical time constant" | T5 P-T5-06 corrected | link 5 |

## Topic 6: zram and memory

| ID | Data | Label | Source | From | Belongs to |
|---|---|---|---|---|---|
| GD95 | Swap use after the 4 Dec restart was not a fixed footprint: 4,706 MiB at 01:28, then 3,610 MiB at run A's first frame with 2,732 MiB available, so memory pressure was present at the start too | [F7] | RR3; A line 412: "MemAvailable 2732 of 15103 MiB, swap in use 3610 of 20480 MiB (zram) … (first frame, DM_MEM_RSSLOG)" (re-read) | T6 new 5; T6 P-T6-intro-c corrected | link 10 |
| GD99 | A leaked early One UI 8 build for the Galaxy Z Flip 6 showed a 12 GB RAM Plus option besides 2, 4, 6 and 8 GB | [report] (press; Galaxy Z Flip 6 leaked build) | androidauthority.com/samsung-ram-plus-limit-one-ui-8-3550309/ (2 May 2025, archive copy): "a leaked One UI 8 build for the Galaxy Z Flip 6 includes a new 12GB option." | T6 P-T6-06 corrected | link 10 |

## Topic 7: statistics and test design

| ID | Data | Label | Source | From | Belongs to |
|---|---|---|---|---|---|
| GD106 | A cooler seller warns that higher stability can go with lower absolute scores; it rests on one YouTube comparison of two RedMagic runs on different dates | [vendor] (KryoZon) | kryozon.com blog (published 21 Nov 2026): "Higher stability can accompany **lower absolute scores** in a comparison." | T7 P-T7-01 corrected | link 7 |
