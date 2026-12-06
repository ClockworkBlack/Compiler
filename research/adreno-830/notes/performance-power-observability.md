# Adreno 830 on the Galaxy Z Fold 7: performance, power, the clock governor, and how to watch the GPU without root

Angle: the Adreno 830's measured speed and power on Snapdragon 8 Elite for Galaxy phones (cool and sustained, per clock step where possible), the DCVS and power machinery that picks the clock, and every way to read GPU clock, busy, memory, counters and frame timing over adb on a non-rooted Samsung phone.
Researched 3 December 2026. Every statement comes from a page or source file opened in this session, or from a file in this repository (named). Nothing is from memory: where a name or command was not seen in a source, it is graded unverified-lead.
No reading was taken on the owner's phone in this session. The Fold 7 figures come from review units (Notebookcheck, Digital Trends) and from the owner's Banana Native F7 logs already in the repository.

Grades: measured-fold7 (the owner's phone), measured-fold7-other (another Fold 7, named), measured-same-soc (not a Fold 7), measured-other-device, read-in-source-or-docs, vendor-statement, community-report, inferred, unverified-lead.
Short source names are expanded in "Sources" at the end. K = the Galaxy S25+ (SM8750) kernel tree; DT = the GPU device tree in the same tree; NBC = Notebookcheck; BN = Banana Native.
Kernel source line numbers refer to branch `main` as read on 3 Dec 2026. The repository's W5 cites commit 72b1dfe of 20 Sep 2026; main may have moved since. This is the S25+ kernel, not the Fold 7's own (SM-F966U1) source, which I did not read. The GPU driver and device tree are Qualcomm modules shared by SM8750 phones, and bin 5 below is the 1,200 MHz "for Galaxy" part the Fold 7 logs show.

## Summary

1. **Start with the KGSL files under `/sys/class/kgsl/kgsl-3d0`.** An app on the Fold 7 already reads two of them. Banana Native F7 logged `gpuclk`/`max_gpuclk` on 1 Dec 2026 (for example 160/160 MHz at thermal status 4) [measured-fold7]. Nobody has yet tried whether the adb shell may read them on this firmware. Samsung's vendor SELinux policy decides it; I could not read that policy, and AOSP gives the shell no general right to vendor sysfs files. The one-minute test in "What the Fold 7 can use" settles it.
2. **The kit does not yet read the three most useful nodes:**
   - `gpu_clock_stats`: busy microseconds at each of the 15 clock steps since boot. Read it at the start and end of a run.
   - `max_pwrlevel` and `min_pwrlevel`: the userspace cap and floor. `max_gpuclk`, `max_clock_mhz` and Samsung's `gpu_max_clock` show only the heat / PM-QoS cap, so a userspace cap is invisible in what the kit reads now.
   - `gpubusy`: the raw busy/total pair behind the busy percentage.
3. **`gpu_busy_percentage` is a one-second figure.** It is recomputed each time 1,000,000 µs of GPU sample time has built up. When it is read while the GPU is off, the stored window is set to zero. `bench.py` samples every 5 s, so each sample shows 1 s out of every 5. Read it every second, or read `gpubusy`, if busy matters.
4. **How the clock is chosen (host DCVS):**
   - The Linux devfreq governor `msm-adreno-tz` polls every 10 ms. The up/down decision runs in Qualcomm's TrustZone, so its thresholds are not public.
   - Open-source rules: a sample with under 5 ms of time or under 1 ms of busy is skipped. Over 50 ms of busy in one sample sends the GPU straight to the top step (1,200 MHz on this part). Neither GPU device tree I read turns that jump off.
   - The memory bus has its own governor, `gpubw_mon`. It decides every 50 ms and moves the DDR vote only inside the range each GPU step allows.
5. **Memory vote per step:**
   - 1,050, 1,100 and 1,200 MHz all pin DDR at its top, 4,761 MHz.
   - Going from 1,100 to 1,200 MHz raises only the GPU's voltage corner (TURBO_L3 to TURBO_L4), for 9 % more clock.
   - 342 MHz caps DDR at 1,353 MHz; 222 and 160 MHz hold it at 547 MHz.
6. **The 1,200 MHz bin buys almost no frames and costs a lot of power** (whole phone, GFXBench Aztec Ruins Normal offscreen 1080p, Notebookcheck). The Galaxy S25 (1,200 MHz bin) gave 279 fps at 14.1 W; the Xiaomi 15 (1,100 MHz bin) gave 274 fps at 9.27 W. That is 2 % more frames for 52 % more power: 50.5 against 33.8 mJ per frame [inferred from measured-same-soc].
7. **The Fold 7 is the slowest of the five "for Galaxy" phones in every GPU test Notebookcheck lists.** The gap grows with the weight of the test: 1.8 % behind the class average in Wild Life Unlimited, 8.9 % in Wild Life Extreme, 11.6 % in Steel Nomad Light, 16.2 % in Wild Life Extreme Unlimited, 23 % in Aztec Normal offscreen and 31 % in Aztec High offscreen. In 20-minute loops it keeps 51.5 % (Wild Life, 129.7 to 66.8 fps) and 57.8 % (Steel Nomad Light, 17.9 to 10.3 fps). The S25 Ultra's Steel Nomad Light floor is about the same, 10.0 fps.
8. **No source gives watts per GPU clock step.** The best game-level figures come from launch-time tests on Qualcomm's reference phone (Beebom) and from Geekerwan, whose test phone the article does not name. Wuthering Waves ran 58.4 fps at 5.3 W (Beebom, relaying Geekerwan). Honkai Impact 3 held about 60 fps at 6.2 W for 30 minutes (Geekerwan, via Notebookcheck).
9. **GPU hardware counters are out of reach without root.**
   - AGI needs a debuggable app and a validated device, and its device list stops at Pixel 7 and Galaxy S21. Galaxy S21s with Qualcomm GPUs failed its check: "needs to be rooted to access GPU counters" (2022).
   - KGSL boots with counter save/restore off (`adreno_dev->perfcounter = false`).
   - Snapdragon Profiler's pages could not be read.
10. **New: per-app GPU time without root.** `adb shell dumpsys gpu --gpuwork` prints, per app UID, total GPU active and inactive nanoseconds. KGSL emits the `power/gpu_work_period` events it is built on, and AOSP lets the shell run the command. Android clears the table whenever statsd collects it, so take short deltas. Nobody has shown it working on a Samsung phone yet.
11. **Perfetto works from adb without root (Perfetto's documentation).** A config for GPU frequency, GPU work periods, GPU memory and thermal events is below. Run `adb shell perfetto --query` first, to see whether Qualcomm's driver registers a `gpu.counters…` or `gpu.renderstages…` source on this firmware. FrameTimeline still does not support SurfaceView windows, so frame timing stays with SurfaceFlinger `--latency` / `--timestats` (report fps/07).
12. **One repository label is wrong.** W1 calls the Fold 7's 5,575 an on-screen Wild Life Extreme score. Notebookcheck lists it as Wild Life Extreme **Unlimited** (offscreen); the on-screen Wild Life Extreme score is 6,126.

## Benchmarks: the Fold 7 and the other "for Galaxy" phones against standard 8 Elite phones

### Takeaway
In short tests the Fold 7 matches the class (1.8 % behind in Wild Life Unlimited). In heavier and longer GPU tests it falls furthest behind every other "for Galaxy" phone (up to 31 % in Aztec High offscreen). Sustained, it settles near 52–58 % of its best loop, the same band as the S25 Ultra. Its 1,200 MHz top step does not make it faster than standard 8 Elite phones in these runs.

### Cited Findings
- Fold 7 (12 GB review unit, One UI 8.0, room 22 °C):
  - Wild Life Extreme "6126 Points", against a "for Galaxy" average of "6722 Points +10%" over "6126 - 7029, n=5";
  - Wild Life Extreme Unlimited "5575 Points", against "6651 Points +19%" over "5575 - 6955, n=5";
  - Wild Life Unlimited 26,398, Steel Nomad Light 2,255;
  - Aztec Ruins Normal offscreen 1080p 196 fps, High offscreen 1440p 71 fps.

  — [NBC Fold 7 review](https://www.notebookcheck.net/The-market-leader-strikes-back-Samsung-Galaxy-Z-Fold7-review.1093384.0.html)
- Fold 7 stress loops: Wild Life "Ø77.4 (66.8-129.7)" fps, 51.5 % stability; Steel Nomad Light "Ø11.5 (10.3-17.9)" fps, 57.8 %. — [NBC Fold 7 review](https://www.notebookcheck.net/The-market-leader-strikes-back-Samsung-Galaxy-Z-Fold7-review.1093384.0.html)
- Galaxy S25 Ultra:
  - Wild Life Extreme 6,845, Solar Bay 12,395, Steel Nomad Light 2,651, Aztec Normal offscreen 237 fps;
  - stress: Wild Life "Ø91 (76-138.4)", Steel Nomad Light "Ø12.4 (10-19.8)";
  - "lost around 50% of its performance over time"; its GPU "can run at up to 1,200 MHz".

  — [NBC S25 Ultra review](https://www.notebookcheck.net/Samsung-Galaxy-S25-Ultra-review-The-AI-phone-relies-fully-on-artificial-intelligence-and-small-hardware-upgrades.968346.0.html)
- Honor Magic7 Pro (standard 8 Elite), a comparison phone in that review: Wild Life Extreme 5,800, Solar Bay 10,066, Steel Nomad Light 2,272, Aztec Normal offscreen 257 fps. — [NBC S25 Ultra review](https://www.notebookcheck.net/Samsung-Galaxy-S25-Ultra-review-The-AI-phone-relies-fully-on-artificial-intelligence-and-small-hardware-upgrades.968346.0.html)
- Galaxy S25: Aztec Normal offscreen 279 fps against the Xiaomi 15's 274 fps. The S25 "lost about 50 percent of its maximum performance in the 3DMark stress tests" and "overheated in the Burnout benchmark". — [NBC S25 review](https://www.notebookcheck.net/Samsung-Galaxy-S25-review-The-star-among-compact-smartphones-is-losing-ground.989246.0.html)
- Digital Trends' 20-minute 3DMark stress:
  - Fold 7 from 8,008 to 7,883 (98 %), using "7%" battery;
  - Galaxy S25 Ultra from 12,119 to 10,500, using 13 %.

  — [Digital Trends Fold 7 review](https://www.digitaltrends.com/phones/samsung-galaxy-z-fold-7-review/), as quoted in the repository's `research/12-fold7-heat-fix/evidence/W5-chip-power-and-the-thermal-budget.md`
- Geekerwan's launch tests: Steel Nomad Light "around 2,600 points" for the 8 Elite. — [NBC on Geekerwan](https://www.notebookcheck.net/Snapdragon-8-Elite-crushes-A18-Pro-in-GPU-performance-while-trading-blows-with-Dimensity-9400.906935.0.html)

### Inferences
- The Fold 7's shortfall grows from 1.8 % (Wild Life Unlimited, about a minute) to 31 % (Aztec High offscreen). A power or heat limit that bites as a run goes on fits this better than a slower chip. The ratios are worked in the benchmark table.
- Its offscreen Wild Life Extreme Unlimited (5,575) is lower than its on-screen Wild Life Extreme (6,126), while the class averages are nearly equal (6,651 and 6,722). That fits the Unlimited test being run on a warmer phone; the test order is not stated, so this stays an inference.
- Sustained floors are close across 8 Elite phones: Steel Nomad Light 10.0–11.3 fps, Wild Life 66.8–76 fps. A cool, short benchmark overstates what any of them holds for 20 minutes by about half.
- Against the Adreno 750 (Honor Magic V3, 8 Gen 3 foldable), the Fold 7 is 32–39 % ahead in 3DMark and 13 % ahead in Aztec Normal offscreen. Its sustained floors are 31 % (Wild Life) and 23 % (Steel Nomad Light) higher.

### Gaps
- GFXBench Manhattan 3.1: no 8 Elite for Galaxy result was found in any page opened.
- Solar Bay on the Fold 7 at Notebookcheck: not listed. Digital Trends gives only the stress loop.
- Galaxy S25+: no review with these tests was opened.
- Golden Reviewer: no data found.
- How GPU-bound each test is: UL's 3DMark technical guide (cited in the repository's fps/02) was not read this session, and no source opened measures the CPU share of these tests.

## Power and efficiency: watts, per-step energy, and the Adreno 750 and 840

### Takeaway
- **What is measured:**
  - whole-phone watts in GFXBench: 9.3 W for a standard 8 Elite (Xiaomi 15) to 15.9 W for the S25 Ultra;
  - load peaks of 16–17 W;
  - game points of about 5–6 W at 60 fps on reference hardware.
- **What is not measured anywhere:** watts per GPU clock step.
- **What the source shows:** the top three steps keep DDR at its maximum and differ only in GPU voltage corner. Together with the S25 / Xiaomi 15 pair, this says the 1,100 → 1,200 MHz step is the least efficient on the table.

### Cited Findings
- Notebookcheck's "Power consumption: GFXbench (150 cd/m²)", "1920x1080 Aztec Ruins Normal Offscreen", whole phone:
  - S25 Ultra "Ø15.9 (12.7-16.6) Watt";
  - Honor Magic7 Pro "Ø11.4 (11.1-11.7) Watt".

  — [NBC S25 Ultra review](https://www.notebookcheck.net/Samsung-Galaxy-S25-Ultra-review-The-AI-phone-relies-fully-on-artificial-intelligence-and-small-hardware-upgrades.968346.0.html)
- Same test: S25 "Ø14.1 (9.13-16.2) Watt"; Xiaomi 15 "Ø9.27 (9.11-9.3) Watt". The S25 "draws significantly more power under load than a Xiaomi 15". — [NBC S25 review](https://www.notebookcheck.net/Samsung-Galaxy-S25-review-The-star-among-compact-smartphones-is-losing-ground.989246.0.html)
- Load power:
  - S25 Ultra "Load 13.81 / 16.69 Watt";
  - "more power-hungry under load than its competitors with a Snapdragon 8 Elite".

  — [NBC S25 Ultra review](https://www.notebookcheck.net/Samsung-Galaxy-S25-Ultra-review-The-AI-phone-relies-fully-on-artificial-intelligence-and-small-hardware-upgrades.968346.0.html)
- Geekerwan, game test: "The Snapdragon 8 Elite and Dimensity 9400 managed to maintain around 60 FPS FPS at 'very high' settings over a 30-minute gaming session, with a power consumption of 6.2 and 6.0 watts respectively." In Steel Nomad Light, the A18 Pro "managed only around 2,100 points while consuming slightly more power than the rest". — [NBC on Geekerwan](https://www.notebookcheck.net/Snapdragon-8-Elite-crushes-A18-Pro-in-GPU-performance-while-trading-blows-with-Dimensity-9400.906935.0.html)
- Beebom, on Qualcomm's reference phone:
  - "each of the three GPU slices is clocked up to 1.1GHz";
  - "12MB GMEM";
  - Wuthering Waves "58.4 FPS while drawing 5.3W".

  — [Beebom](https://beebom.com/snapdragon-8-elite-vs-a18-pro/)
- Adreno 840 (8 Elite Gen 5): "At around 12 watts, the Snapdragon 8 Gen 5 Elite consumes 1 to 3 watts less than its competitors from Apple and MediaTek in 3DMark Steel Nomad Light". The original 8 Elite: "the 17 watts of the Snapdragon 8 Elite" at full CPU load. — [NBC Gen 5 efficiency](https://www.notebookcheck.net/Qualcomm-Snapdragon-8-Elite-Gen-5-vs-Dimensity-9500-and-Apple-A19-Pro-in-efficiency-analysis.1123883.0.html)
- helloklf's 8 Elite tuner file gives CPU watts per frequency. Its "# GPU" line lists clocks only ("1100000 967000 900000 832000 734000 660000 607000 525000 443000 389000 342000 222000 160000"), with no watts. — [helloklf 8GEN4](https://raw.githubusercontent.com/helloklf/scheduler/master/scene9/9.0/ep/sun/8GEN4)
- Per-step corner and memory vote (bin 5, FC_AC):
  - the top three steps: "TURBO_L4", "TURBO_L3" and "TURBO_L1", each with DDR index 11 = 4,761 MHz fixed;
  - the bottom two: DDR index 2 = 547 MHz.

  The full table is below. — [DT sun-v2-gpu-pwrlevels.dtsi](https://raw.githubusercontent.com/GoRhanHee/android_kernel_samsung_sm8750_pa2q/main/vendor/qcom/opensource/graphics-devicetree/gpu/sun-v2-gpu-pwrlevels.dtsi); [DT sun-gpu.dtsi](https://raw.githubusercontent.com/GoRhanHee/android_kernel_samsung_sm8750_pa2q/main/vendor/qcom/opensource/graphics-devicetree/gpu/sun-gpu.dtsi)
- When the DDR vote is at its top level, KGSL tags it for performance mode: "if (buslevel == pwr->pwrlevels[0].bus_max) icc_set_tag(pwr->icc_path, QCOM_ICC_TAG_ALWAYS | QCOM_ICC_TAG_PERF_MODE);". — [K kgsl_bus.c](https://raw.githubusercontent.com/GoRhanHee/android_kernel_samsung_sm8750_pa2q/main/vendor/qcom/opensource/graphics-kernel/kgsl_bus.c) (lines about 100–105). Not on this GPU: the Adreno 830 votes through the GMU (`gen8_hwsched_bus_set`), which skips this function; its performance-mode bit is set on every DDR level of 2,736 MHz or more (fact-check statement 25, chain D11.8).

### Inferences
- **Frames per watt in Aztec Normal offscreen** (whole phone):
  - S25: 19.8 fps/W (50.5 mJ per frame);
  - S25 Ultra: 14.9 (67.1 mJ);
  - Magic7 Pro: 22.5 (44.4 mJ);
  - Xiaomi 15: 29.6 (33.8 mJ).

  The two 1,100 MHz-bin phones use 34–44 mJ per frame, the two 1,200 MHz-bin Samsungs 50–67 mJ. This includes the screen and CPU, and fps and watts are from the same review and test, not necessarily the same run.
- **The top three steps:** from 1,050 MHz up, the memory bus is pinned at maximum (the performance-mode bit is set by default from 734 MHz up, not only here: fact-check statement 25), so its power no longer follows the need. The 1,050 → 1,100 → 1,200 MHz steps add 14 % clock in total, only by raising the GPU voltage corner. Dynamic power grows with voltage squared per unit of work, so energy per frame rises at these steps even when the frame's work does not.
- The source gives corner names, not voltages, so the size of the rise cannot be computed. The S25 against Xiaomi 15 pair (+2 % fps, +52 % W) is the best available hint that it is large.
- **For capped play** (the repository's targets: GTA V at 30, Ocarina at 20–30):
  - Clock steps between 607 and 900 MHz keep DDR able to reach 3,187 MHz (607/660) or 4,224 MHz (734–900), without pinning it at the top.
  - 342 MHz, where the repository saw the stock governor at 30 fps (W5-8), caps DDR at 1,353 MHz. A memory-heavy scene there can stall on bandwidth before the clock rises.
- **Against the Adreno 750:** the Fold 7 is 13–39 % faster (benchmark table). No power for the 750 phone (Magic V3) was in the pages opened, so its efficiency against the 750 is not established.

### Gaps
- Watts per clock step: none published. None could be derived either: no source gives voltages per corner, and no review fixes the GPU clock.
- Geekerwan's own power-versus-performance curve: only Notebookcheck's and Beebom's summaries were readable. The filmot transcript page refused the request (403).
- Adreno 840 against 830 at equal power: no measured pair was opened. Qualcomm's percentages for the 840 ("23% faster", "20% more efficient") and the 830 ("40% faster" than the 750) were seen only in search snippets [unverified-lead].
- A Fold 7 GFXBench power figure: none published by Notebookcheck.

## DCVS and the power machinery that sets the clock

### Takeaway
- **The clock** is set by the host (main CPU), not by the GPU's own microcontroller. A Linux governor samples every 10 ms and hands the busy figures to TrustZone, which decides. Long busy stretches jump straight to the top step.
- **The memory bus** has a 50 ms governor of its own, clamped to each step's DDR range.
- **Every heat-related cap** arrives through one PM QoS channel: the thermal cooling device "kgsl", skin mitigation and Samsung's `gpu_max_clock`. KGSL shows it as `thermal_pwrlevel` / `max_gpuclk`.
- **Battery current limits (BCL)** throttle the GPU in three fixed steps.

### Cited Findings
- Default governor: "config QCOM_ADRENO_DEFAULT_GOVERNOR … default "msm-adreno-tz"". Slumber after an idle timeout: "QCOM_KGSL_IDLE_TIMEOUT" "default 80" ("This value decides after how long the GPU will go into slumber"). — [K Kconfig](https://raw.githubusercontent.com/GoRhanHee/android_kernel_samsung_sm8750_pa2q/main/vendor/qcom/opensource/graphics-kernel/Kconfig)
- The Adreno 830 v2 entry (gen8_0_1) has no GMU-based DCVS, so the host decides — [K adreno-gpulist.h](https://raw.githubusercontent.com/GoRhanHee/android_kernel_samsung_sm8750_pa2q/main/vendor/qcom/opensource/graphics-kernel/adreno-gpulist.h):
  ```
  .features = ADRENO_APRIV | ADRENO_IOCOHERENT | ADRENO_CONTENT_PROTECTION | ADRENO_LPAC | ADRENO_AQE | ADRENO_GMU_WARMBOOT | ADRENO_L3_VOTE | ADRENO_BCL | ADRENO_IFPC | ADRENO_HW_FENCE | ADRENO_PREEMPTION | ADRENO_ACD | ADRENO_CLX | ADRENO_GMU_THERMAL_MITIGATION,
  ```
  The same entry has ".gmem_size = 12 * SZ_1M", ".bus_width = 32", ".num_ddr_channels = 4", ".fast_bus_hint = true", ".bcl_data = 1" and ".therm_profile = &therm_profile_8_0_0".
- The polling period is 10 ms: "gpu_profile->profile.polling_ms = 10;" and "#define KGSL_GOVERNOR_CALL_INTERVAL 10000". — [K kgsl_pwrscale.c](https://raw.githubusercontent.com/GoRhanHee/android_kernel_samsung_sm8750_pa2q/main/vendor/qcom/opensource/graphics-kernel/kgsl_pwrscale.c); [K kgsl_pwrscale.h](https://raw.githubusercontent.com/GoRhanHee/android_kernel_samsung_sm8750_pa2q/main/vendor/qcom/opensource/graphics-kernel/kgsl_pwrscale.h)
- The governor's sample rules — [K governor_msm_adreno_tz.c](https://raw.githubusercontent.com/GoRhanHee/android_kernel_samsung_sm8750_pa2q/main/vendor/qcom/opensource/graphics-kernel/governor_msm_adreno_tz.c):
  - "FLOOR is 5msec to capture up to 3 re-draws per frame for 60fps content", "#define FLOOR 5000";
  - "MIN_BUSY is 1 msec for the sample to be sent", "#define MIN_BUSY 1000";
  - "CEILING is 50msec, larger than any standard frame length, but less than the idle timer", "#define CEILING 50000";
  - a sample is skipped when "(priv->bin.total_time < FLOOR) || (unsigned int) priv->bin.busy_time < MIN_BUSY";
  - then "if (!priv->disable_busy_time_burst && priv->bin.busy_time > CEILING) { val = -1 * level; } else { val = __secure_tz_update_entry3(level, priv->bin.total_time, priv->bin.busy_time, context_count, priv); }". The secure call reaches `qcom_scm_dcvs_update`, `_v2` or `_ca_v2` in TrustZone.
- The burst switch is read from "qcom,disable-busy-time-burst" (kgsl_pwrscale.c line 679). Neither `sun-gpu.dtsi` nor `sun-v2-gpu-pwrlevels.dtsi` contains it. — [K kgsl_pwrscale.c](https://raw.githubusercontent.com/GoRhanHee/android_kernel_samsung_sm8750_pa2q/main/vendor/qcom/opensource/graphics-kernel/kgsl_pwrscale.c); [DT sun-gpu.dtsi](https://raw.githubusercontent.com/GoRhanHee/android_kernel_samsung_sm8750_pa2q/main/vendor/qcom/opensource/graphics-devicetree/gpu/sun-gpu.dtsi)
- Busy-time scaling: "busy_time = stats->busy_time * priv->mod_percent; do_div(busy_time, 100);", "priv->mod_percent = clamp_t(u32, val, 10, 1000);". The governor's devfreq attributes are gpu_load (read-only), suspend_time (read-only) and mod_percent (read-write). — [K governor_msm_adreno_tz.c](https://raw.githubusercontent.com/GoRhanHee/android_kernel_samsung_sm8750_pa2q/main/vendor/qcom/opensource/graphics-kernel/governor_msm_adreno_tz.c)
- Context-aware DCVS is in the code ("qcom,enable-ca-jump", "qcom,ca-target-pwrlevel", "qcom,ca-busy-penalty", lines 588–616). Neither GPU dtsi read sets it. — [K kgsl_pwrscale.c](https://raw.githubusercontent.com/GoRhanHee/android_kernel_samsung_sm8750_pa2q/main/vendor/qcom/opensource/graphics-kernel/kgsl_pwrscale.c)
- Memory-bus governor — [K governor_gpubw_mon.c](https://raw.githubusercontent.com/GoRhanHee/android_kernel_samsung_sm8750_pa2q/main/vendor/qcom/opensource/graphics-kernel/governor_gpubw_mon.c):
  - constants: "#define MIN_BUSY 1000", "LONG_FLOOR 50000", "HIST 5", "TARGET 80", "CAP 75", "WAIT_THRESHOLD 10", "BW_STEP 50";
  - "bus_profile->sampling_ms = LONG_FLOOR;" and "if (priv->bus.total_time < bus_profile->sampling_ms) return result;";
  - "Increase BW vote to avoid starving GPU for BW if required": with the GPU at its minimum allowed clock, "if (wait_active_percent > 95) return BUSMON_FLAG_SUPER_FAST_HINT; if (wait_active_percent > 80) return BUSMON_FLAG_FAST_HINT;";
  - otherwise a fast hint when "(norm_cycles > priv->bus.up[act_level] || wait_active_percent > WAIT_THRESHOLD) && gpu_percent > CAP", and a slow hint when "norm_cycles < priv->bus.down[act_level]".
- The bus monitor is a second devfreq device: KGSL creates it with `dev_set_name(dev, "kgsl-busmon")` when the tree has a bus table. — [K kgsl_pwrscale.c](https://raw.githubusercontent.com/GoRhanHee/android_kernel_samsung_sm8750_pa2q/main/vendor/qcom/opensource/graphics-kernel/kgsl_pwrscale.c)
- A bus hint only moves the vote inside the active GPU step's range: "/* trim calculated change to fit range */ if (pwr_level->bus_freq + pwr->bus_mod < pwr_level->bus_min) … else if (pwr_level->bus_freq + pwr->bus_mod > pwr_level->bus_max)". The same function adds: "When gpu is thermally throttled to its lowest power level, drop GPU's AB vote as a last resort to lower CX voltage and to prevent thermal reset." — [K kgsl_pwrscale.c](https://raw.githubusercontent.com/GoRhanHee/android_kernel_samsung_sm8750_pa2q/main/vendor/qcom/opensource/graphics-kernel/kgsl_pwrscale.c) (lines 470–500)
- One PM QoS path carries every heat cap — [K kgsl_pwrctrl.c](https://raw.githubusercontent.com/GoRhanHee/android_kernel_samsung_sm8750_pa2q/main/vendor/qcom/opensource/graphics-kernel/kgsl_pwrctrl.c) (around lines 340–350, 1930–1957, 2015–2030, 2120–2135):
  - KGSL registers a thermal cooling device named "kgsl", backed by a DEV_PM_QOS_MAX_FREQUENCY request;
  - sysfs writes go through a second request (`sysfs_thermal_req`);
  - "thermal skin mitigation event is triggered through PMQOS";
  - a notifier turns the combined limit into `pmqos_max_pwrlevel` and emits `trace_kgsl_thermal_constraint(max_freq)`.
- Samsung's `gpu_max_clock` sets the thermal limit, not the user cap: "You would think this would set max_pwrlevel but the legacy behavior is that it set thermal_pwrlevel instead". — [K kgsl_pwrctrl.c](https://raw.githubusercontent.com/GoRhanHee/android_kernel_samsung_sm8750_pa2q/main/vendor/qcom/opensource/graphics-kernel/kgsl_pwrctrl.c) (`_max_clock_mhz_store`, lines 965–989)
- Battery current limiter: "Enable BCL throttling - XOCLK1: countable: 0x13 (25% throttle) XOCLK2: countable: 0x17 (58% throttle) XOCLK3: countable: 0x19 (75% throttle)". — [K adreno_gen8_gmu.c](https://raw.githubusercontent.com/GoRhanHee/android_kernel_samsung_sm8750_pa2q/main/vendor/qcom/opensource/graphics-kernel/adreno_gen8_gmu.c) (lines 929–940)
- GMU thermal profile, sent to the GMU by `gen8_hfi_send_thermal_feature_ctrl` (adreno_gen8_hwsched_hfi.c lines 2218–2301):
  - "therm_profile_8_0_0": ".tj_limit = 900", ".tskin_limit = 0";
  - ".tsens_cfg.limit_u = 1130", ".limit_l = 10", ".margin_u = 30", ".margin_l = 20";
  - ".throttle_cfg.throttle_hyst = 250", ".num_throttle_cnt = 3";
  - ".throttle_lvls[0] = 50", "[1] = 37", "[2] = 20".

  — [K adreno-gpulist.h](https://raw.githubusercontent.com/GoRhanHee/android_kernel_samsung_sm8750_pa2q/main/vendor/qcom/opensource/graphics-kernel/adreno-gpulist.h)
- Already in the repository and not repeated here: the two-level KGSL constraint (W5-4), the 300 µs IFPC and 80 ms slumber defaults (W5-12), and Samsung's `gpu_max_clock` mapping (W3-4).

### Inferences
- **The 50 ms burst rule.** With a 10 ms poll, a bin normally holds about 10 ms. A busy stretch of over 50 ms means a long uninterrupted burst, for example a shader compile, a loading stall or a resume from slumber. Such a stretch sends the GPU to 1,200 MHz with DDR at 4,761 MHz, whatever the game's frame cap. It supports the repository's rule in W5-5: "Never let loading, compiling or a clock floor run the chip uncapped before a 30-minute session."
- **mod_percent.** Raising it makes the governor see more busy time and climb sooner; lowering it does the reverse. Writing it needs root, but reading it shows whether a vendor service changed it. That last point is inferred and depends on SELinux.
- **Two kinds of ceiling.** Because every heat cap and Samsung's own `gpu_max_clock` arrive through PM QoS, "clock equals `max_gpuclk`" means "held at the heat / PM-QoS cap". A userspace cap set through `max_pwrlevel` (on the AYN Odin 3, Android performance-hint reports moved it, per the repository's BN dossiers) is a separate ceiling. `max_gpuclk` does not show it.
- **The GMU profile's units are unknown.** 900 and 1130 look like tenths of a degree (90.0 °C and 113.0 °C), but the struct definition was not found.

### Gaps
- TrustZone's up/down thresholds: closed.
- Units of the GMU thermal profile: the `hfi_therm_profile_ctrl` definition was not found.
- Whether Samsung's Fold 7 device tree (not read) sets `qcom,disable-busy-time-burst` or context-aware DCVS.
- Whether `pwr->thermal_pwrlevel` (as distinct from the PM QoS level) is ever moved on this phone. That decides whether the `thermal_time` node grows; see the observability section.
- Samsung's own GPU governor: none was seen. The graphics kernel uses Qualcomm's governor, and Samsung adds `/sys/kernel/gpu` nodes and a debug trace (below).

## Reading the GPU without root over adb

### Takeaway
- **Clock, caps, busy, per-step busy time, GPU temperature, model and faults** all live in KGSL sysfs files. Most are world-readable by file mode, and SELinux is the only gate. On the Fold 7 an app reads `gpuclk` and `max_gpuclk`; the adb shell is untested.
- **AOSP-side tools the shell is allowed to use:**
  - `dumpsys gpu` (including per-app GPU time);
  - `cmd gpu vkjson`;
  - Perfetto with the standard GPU trace events.
- **Not usable on this phone without root:** hardware counters (AGI, KGSL counter ioctls) and per-frame GPU render stages.

### Cited Findings
- The sysfs attributes under `/sys/class/kgsl/kgsl-3d0` and their modes. Read-only: temp, gpubusy, gpu_available_frequencies, gpu_clock_stats, thermal_time, num_pwrlevels, reset_count, popp, gpu_busy_percentage, clock_mhz, freq_table_mhz. Read-write: gpuclk, max_gpuclk, idle_timer, minbw_timer, max_pwrlevel, min_pwrlevel, thermal_pwrlevel, force_clk_on, force_bus_on, force_rail_on, bus_split, default_pwrlevel, force_no_nap, min_clock_mhz, max_clock_mhz, pwrscale. — [K kgsl_pwrctrl.c](https://raw.githubusercontent.com/GoRhanHee/android_kernel_samsung_sm8750_pa2q/main/vendor/qcom/opensource/graphics-kernel/kgsl_pwrctrl.c) (lines 1196–1222)
- Print formats, same file:
  - `gpuclk`: "%ld\n" of `kgsl_pwrctrl_active_freq()` (Hz); `clock_mhz` divides it by 1000000.
  - `max_gpuclk`: "%d\n" of `pwrlevels[max(thermal_pwrlevel, pmqos_max_pwrlevel)].gpu_freq`.
  - `max_clock_mhz`: the same level in MHz. `min_clock_mhz`: "pwr->pwrlevels[pwr->min_pwrlevel].gpu_freq / 1000000".
  - `thermal_pwrlevel`: max(thermal_pwrlevel, pmqos_max_pwrlevel), a level number.
  - `gpu_available_frequencies` and `freq_table_mhz`: a list of every level's frequency in Hz and in MHz.
- Busy figures, same file (lines 38, 625–639, 870–888, 1325–1343):
  - `gpu_busy_percentage` prints "%d %%\n" of "(stats->busy_old * 100) / stats->total_old";
  - `gpubusy` prints "%7d %7d\n" of busy_old and total_old;
  - both: "/* Reset the stats if GPU is OFF */ if (!test_bit(KGSL_PWRFLAGS_AXI_ON, …)) { stats->busy_old = 0; stats->total_old = 0; }";
  - the window closes at "#define UPDATE_BUSY_VAL 1000000": "if (stats->total < UPDATE_BUSY_VAL) return; /* Update the output regularly and reset the counters. */".
- Busy time per clock step, same tree:
  - "@clock_times - Each GPU frequency's accumulated active time in us" (kgsl_pwrctrl.h line 100);
  - filled by "pwrctrl->clock_times[pwrctrl->active_pwrlevel] += stats.busy_time;" (kgsl_pwrscale.c line 116);
  - printed one number per level by `gpu_clock_stats`;
  - residency per level (`time_in_pwrlevel`) goes only to the kernel function `kgsl_gpu_stat` (EXPORT_SYMBOL), not to a sysfs file.

  — [K kgsl_pwrctrl.c](https://raw.githubusercontent.com/GoRhanHee/android_kernel_samsung_sm8750_pa2q/main/vendor/qcom/opensource/graphics-kernel/kgsl_pwrctrl.c); [K kgsl_pwrscale.c](https://raw.githubusercontent.com/GoRhanHee/android_kernel_samsung_sm8750_pa2q/main/vendor/qcom/opensource/graphics-kernel/kgsl_pwrscale.c)
- `thermal_time`: "Time in usecs the GPU is limited by thermal constraints" (kgsl_pwrctrl.h line 162). It accumulates "if (pwrctrl->thermal_pwrlevel) pwrctrl->thermal_time += stats.busy_time;" (kgsl_pwrscale.c lines 118–119). — [K kgsl_pwrscale.c](https://raw.githubusercontent.com/GoRhanHee/android_kernel_samsung_sm8750_pa2q/main/vendor/qcom/opensource/graphics-kernel/kgsl_pwrscale.c)
- GPU temperature: `temp` and Samsung's `gpu_tmu` both return the highest temperature of the zones in "qcom,tzone-names", which the device tree sets to "gpuss-0" … "gpuss-7". — [K kgsl_pwrctrl.c](https://raw.githubusercontent.com/GoRhanHee/android_kernel_samsung_sm8750_pa2q/main/vendor/qcom/opensource/graphics-kernel/kgsl_pwrctrl.c) (lines 1043–1076); [DT sun-gpu.dtsi](https://raw.githubusercontent.com/GoRhanHee/android_kernel_samsung_sm8750_pa2q/main/vendor/qcom/opensource/graphics-devicetree/gpu/sun-gpu.dtsi) (line 62)
- Samsung's `/sys/kernel/gpu` holds exactly these nodes:
  - "GPU_SYSFS_ATTR(gpu_busy, 0444, _gpu_busy_show, NULL)", "gpu_min_clock, 0644", "gpu_max_clock, 0644", "gpu_clock, 0444", "gpu_freq_table, 0444", "gpu_tmu, 0444", "gpu_info, 0660";
  - plus `gpu_model` (0444) from adreno_sysfs.c line 483;
  - `gpu_info` prints JSON-like counters "GHG_Q", "GPF_Q", "GTO_Q", "PFT_Q", "CXT_Q", "GHE_Q".

  There is no governor node. — [K kgsl_pwrctrl.c](https://raw.githubusercontent.com/GoRhanHee/android_kernel_samsung_sm8750_pa2q/main/vendor/qcom/opensource/graphics-kernel/kgsl_pwrctrl.c) (lines 1255–1263); [K adreno_sysfs.c](https://raw.githubusercontent.com/GoRhanHee/android_kernel_samsung_sm8750_pa2q/main/vendor/qcom/opensource/graphics-kernel/adreno_sysfs.c)
- Adreno nodes: ft_policy, ft_pagefault_policy, rt_bus_hint, ft_hang_intr_status, gpu_llc_slice_enable, gpuhtw_llc_slice_enable, wake_nice, wake_timeout, sptp_pc, lm, hwcg, throttling, ifpc, ifpc_count (read-only), acd, bcl, clx, l3_vote, perfcounter, lpac, dms, touch_wake, gmu_ab, gpu_model, gpufaults, gpufault_procs. — [K adreno_sysfs.c](https://raw.githubusercontent.com/GoRhanHee/android_kernel_samsung_sm8750_pa2q/main/vendor/qcom/opensource/graphics-kernel/adreno_sysfs.c)
- The governor's devfreq directory is linked under KGSL: "sysfs_create_link(&device->dev->kobj, &devfreq->dev.kobj, "devfreq")". — [K kgsl_pwrscale.c](https://raw.githubusercontent.com/GoRhanHee/android_kernel_samsung_sm8750_pa2q/main/vendor/qcom/opensource/graphics-kernel/kgsl_pwrscale.c)
- Counters:
  - performance-counter save and restore is off at boot ("adreno_dev->perfcounter = false;", adreno.c line 1484);
  - the save path returns early "if (counters == NULL || !adreno_dev->perfcounter)" (adreno_perfcounter.c lines 33 and 70);
  - the `perfcounter` sysfs switch turns it on.

  — [K adreno.c](https://raw.githubusercontent.com/GoRhanHee/android_kernel_samsung_sm8750_pa2q/main/vendor/qcom/opensource/graphics-kernel/adreno.c); [K adreno_perfcounter.c](https://raw.githubusercontent.com/GoRhanHee/android_kernel_samsung_sm8750_pa2q/main/vendor/qcom/opensource/graphics-kernel/adreno_perfcounter.c)
- On Adreno, counters are read with ioctls on the normal GPU device descriptor: "IOCTL_KGSL_PERFCOUNTER_GET", "_PUT", "_QUERY", "_READ"; "Unlike Adreno, where we use the main device file descriptor to handle perf counters". The source was the 2021 Galaxy S21 (Snapdragon 888) kernel. — [Lei.Chat](https://www.lei.chat/posts/sampling-performance-counters-from-gpu-drivers/)
- AGI on Samsung: "Samsung devices w/ Qualcomm GPU fails validation (needs to be rooted to access GPU counters)". On SM-G991U1 and SM-G996U1, Android 12, One UI 4.1: "Check failed for counter: {1 Clocks / Second 0x46e6a20}". The maintainer asked: "are you able to run adb shell "echo 1 > /sys/class/kgsl/kgsl-3d0/perfcounter"". — [AGI issue 1113](https://github.com/google/agi/issues/1113)
- AGI's requirements are "Your Android app must be debuggable" and "A supported Android device running Android 11 or higher". The device list ends at Pixel 7 and Galaxy S21, and "If the device is not listed, its GPU driver is most likely incompatible with AGI." — [AGI start](https://developer.android.com/agi/start); [AGI devices](https://developer.android.com/agi/supported-devices)
- Trace events KGSL emits:
  - "#define KGSL_TRACE_GPU_FREQ(freq, gpu_id) do { trace_gpu_frequency(freq, gpu_id); trace_kgsl_gpu_frequency(freq, gpu_id); } while (0)";
  - "kgsl_trace_gpu_mem_total(device, metadata->entry->memdesc.size)" (Kconfig "select TRACE_GPU_MEM");
  - "trace_gpu_work_period(KGSL_GPU_ID, wp->uid, device->gpu_period.begin, device->gpu_period.end, active_time);", with the comment "Emit GPU work period events via a kernel tracepoint to provide information to the Android OS about how apps are using the GPU";
  - vendor events kgsl_pwrlevel, kgsl_buslevel, kgsl_gpubusy, kgsl_pwrstats, kgsl_clock_throttling, kgsl_bcl_clock_throttling, kgsl_thermal_constraint, kgsl_constraint, kgsl_user_pwrlevel_constraint, kgsl_gmu_pwrlevel.

  — [K kgsl_trace.h](https://raw.githubusercontent.com/GoRhanHee/android_kernel_samsung_sm8750_pa2q/main/vendor/qcom/opensource/graphics-kernel/kgsl_trace.h); [K kgsl.c](https://raw.githubusercontent.com/GoRhanHee/android_kernel_samsung_sm8750_pa2q/main/vendor/qcom/opensource/graphics-kernel/kgsl.c)
- Samsung's busy trace ("trace_clock_set_rate("Gpu Utilization", busy_percent, 0)", every "UPDATE_BUSY_VAL_TRACE 8000") is inside "#if !defined(CONFIG_SAMSUNG_PRODUCT_SHIP)", so it is compiled out of ship builds. — [K kgsl_pwrctrl.c](https://raw.githubusercontent.com/GoRhanHee/android_kernel_samsung_sm8750_pa2q/main/vendor/qcom/opensource/graphics-kernel/kgsl_pwrctrl.c)
- AOSP SELinux:
  - "allow shell debugfs_tracing:file rw_file_perms;", "allow shell sysfs:dir r_dir_perms;", "allow shell sysfs_batteryinfo:file r_file_perms;";
  - "# Allow shell to run adb shell cmd gpu commands." "binder_call(shell, gpuservice);";
  - no general rule lets the shell read vendor sysfs files.

  — [AOSP shell.te](https://android.googlesource.com/platform/system/sepolicy/+/refs/heads/main/private/shell.te)
- AOSP labels:
  - "genfscon tracefs /events/power/gpu_frequency/ u:object_r:debugfs_tracing:s0", and the same label for /events/power/gpu_work_period/, /events/gpu_mem/gpu_mem_total, /events/power/clock_set_rate/, /events/thermal/thermal_temperature/ and /events/thermal/cdev_update/;
  - "genfscon sysfs /class/gpu u:object_r:sysfs_gpu:s0";
  - /sys/class/kgsl gets no AOSP label; the vendor's policy sets it.

  — [AOSP genfs_contexts](https://android.googlesource.com/platform/system/sepolicy/+/refs/heads/main/private/genfs_contexts)
- GPU service — [AOSP GpuService.cpp](https://android.googlesource.com/platform/frameworks/native/+/refs/heads/main/services/gpuservice/GpuService.cpp):
  - "if ((uid != AID_SHELL) && !PermissionCache::checkPermission(sDump, pid, uid))", so the shell may dump;
  - dump options "--gpustats", "--gpudriverinfo", "--gpumem", "--gpuwork";
  - commands "vkjson dump Vulkan properties as JSON" and "vkprofiles print support for select Vulkan profiles".
- Per-app GPU time — [AOSP GpuWork.cpp](https://android.googlesource.com/platform/frameworks/native/+/refs/heads/main/services/gpuservice/gpuwork/GpuWork.cpp):
  - output: "GPU work information.\ngpu_id uid total_active_duration_ns total_inactive_duration_ns", then one line per GPU and app, an "[errors:N]" prefix on rows with errors, and "GPU work information is not available." if not initialised;
  - the data comes from a BPF program attached to a tracepoint ("Attach the program to the tracepoint");
  - the table is cleared after each statsd pull ("clearMap()" at the end of `pullWorkAtoms`), and hourly if it is over 75 % full.
- Perfetto from adb:
  - "On non-rooted devices before Android 12, the config can only be passed as `cat config | adb shell perfetto -c -` … Since Android 12 `/data/misc/perfetto-configs` can be used for storing configs";
  - "Ctrl+C … is not propagated by ADB when using `adb shell perfetto`";
  - for long traces "use `PID=$(perfetto --background)` and then `kill $PID`".

  — [Perfetto trace config](https://perfetto.dev/docs/concepts/config)
- Perfetto flags: "`-c`, `--config` … Use `-` to read config bytes from stdin"; "`--txt` Instructs `perfetto` to parse the config file as pbtxt"; "`--query` Queries the service state and prints it as human-readable text"; "`-o`, `--out`". — [Perfetto CLI](https://perfetto.dev/docs/reference/perfetto-cli)
- Perfetto GPU sources:
  - "GPU producers commonly register data sources with a hardware-specific suffix, e.g. `gpu.counters.adreno` or `gpu.renderstages.mali`. The tracing service uses exact name matching, so the trace config must use the same suffixed name.";
  - config examples use "power/gpu_frequency", "gpu_mem/gpu_mem_total" and gpu.counters with "counter_period_ns: 1000000";
  - "Android GPU producers must use counter descriptor mode 1".

  — [Perfetto GPU](https://perfetto.dev/docs/data-sources/gpu)
- FrameTimeline: "FrameTimeline requires Android 12(S) or higher"; "SurfaceViews are currently not supported, but will be, in future."; data source `android.surfaceflinger.frametimeline`. — [Perfetto FrameTimeline](https://perfetto.dev/docs/data-sources/frametimeline)
- Banana Native on the Fold 7 (SM-F966U1, driver 0x80320027, logs of 1 Dec 2026): the pace line's "GPU MHz a/b" is "KGSL gpuclk/max_gpuclk (vka_perf.c:197-210 pace_gpu)", with readings such as "status 4 at 160 MHz" and "443-660 MHz (cur equals max_gpuclk)". — repository `banana/research/2026-12-02-build3/dossiers.json` and `patch-reviews.json`
- Galaxy S25, read from Termux, under the heading "kgsl sysfs crudo (legible, sin root)":
  - "gpu_model = Adreno830v21200000000", "gpu_busy_percentage = 8-10% durante el arranque", "ft_policy = 0xC2", "gpufaults = 0 0 0 0 0 0 0 0";
  - "/sys/kernel/debug/kgsl/*: no accesible";
  - "Shizuku (shell uid 2000) tampoco puede leer kernel log en este ROM".

  — [substrateos-s25 issue 3](https://github.com/JostinVaron/substrateos-s25/issues/3)
- On an AYN Thor with "force SELinux", MangoHud's KGSL files "are refused to apps", and "GPU clock does not show on the Thor with SELinux forced. Its policy refuses every source to apps: `gpuclk`, `clock_mhz`, devfreq `cur_freq` and `/sys/kernel/gpu/gpu_clock`. KGSL's perfcounter read ioctl returns `EPERM` even as root." Load still came from `gpubusy`. The PR also gives the order of sources that GameNative, WinNative and Bannerlator read:
  - load: gpu_busy_percentage, devfreq/gpu_load, gpuload, /sys/kernel/gpu/gpu_busy, else computed from gpubusy;
  - clock: clock_mhz, gpu_clock, gpuclk, devfreq/cur_freq, /sys/kernel/gpu/gpu_clock, /sys/class/devfreq/…/cur_freq;
  - temperature: kgsl/temp, devfreq/temp, /sys/kernel/gpu/temp, the GPU thermal zone.

  — [DroidDeck PR 127](https://github.com/Droid-Deck/DroidDeck/pull/127)
- GameNative merged "Session telemetry: GPU and thermal sources on every vendor…" (PR 2302, 1 Nov 2026), with commits "Read GPU usage on MediaTek and Mali, reject non-percent values", "Add a bottleneck classifier for CPU, GPU, thermal and capped frame rates" and "Add skin temperature to the 5-minute perf buckets". PR 2304 (closed 1 Nov 2026) carried "Read GPU usage through one sampler per session", "Skip bandwidth devfreq nodes in the GPU usage scan" and "Show missing HUD readings as -- instead of hiding the row". — [GameNative PR 2302](https://github.com/utkarshdalal/GameNative/pull/2302); [GameNative PR 2304](https://github.com/utkarshdalal/GameNative/pull/2304)
- Over adb, a Galaxy Tab S8 Ultra on One UI 8 "Read over ADB from sysfs about once a second" (2026-09-28). A Galaxy S25 (SM-S931B, Android 17) comment reports "`kgsl-3d0/max_freq` = `cur_freq` = 222 MHz out of a 1200 MHz table" and "`gpu_busy_percentage` 96-98%" (2026-10-31; the reading method is not stated). — [DroidDeck issue 64](https://github.com/Droid-Deck/DroidDeck/issues/64), as quoted in the repository's W3

### Inferences
- **Apps can read some nodes here.** Banana Native, an ordinary app, reads `gpuclk` and `max_gpuclk` on the Fold 7, so Samsung's policy lets apps read at least those two nodes on this firmware. The shell often gets the same vendor sysfs labels, but nothing opened proves it for SM-F966U1. Test before building on it.
- **Apps do not get them everywhere.** The S25 Termux report and the Thor refusals show the answer differs between vendors and nodes. Read each node separately and keep going when one is refused, as GameNative now does ("Show missing HUD readings as --").
- **Busy samples.** Reading `gpu_busy_percentage` returns the last completed window, and resets that window to zero when the GPU is off at the moment of reading. A "0 %" in a menu can therefore mean "the GPU had just gone to sleep", not "idle for a second". In play the GPU rarely slumbers, since slumber needs 80 ms idle.
- **`gpu_clock_stats` measures work, not time.** It counts busy microseconds per step, not time spent at each step. The difference between two reads gives the share of GPU work done at each clock, which is what energy per frame depends on. With `gpubusy` (total time) it also gives the average clock while busy.
- **SurfaceView games.** FrameTimeline still skips SurfaceView windows, and report fps/07 already rules it out for these games on that ground. The 3 Dec 2026 docs change nothing. Perfetto is still useful for GPU frequency, work periods and memory.
- **AGI would need three things.** The owner's own F7 builds of Banana Native and GameNative could be built debuggable, which meets AGI's first requirement. The Fold 7 is not on AGI's list, though, and counters needed root on the last Samsung Qualcomm phones tested, so AGI is very unlikely to work here.

### Gaps
- Whether the adb shell can read each KGSL and `/sys/kernel/gpu` node on SM-F966U1 / Android 16.
- Whether `dumpsys gpu --gpuwork` shows data on Samsung: the BPF program must attach to `power/gpu_work_period`.
- What `--gpumem`, `--gpustats` and `--gpudriverinfo` print: not read this session.
- `dumpsys meminfo` GPU lines and KGSL per-process memory files: not verified. DroidDeck PR 127 mentions `kgsl/proc/<pid>/gpumem_*` [community-report].
- Whether Qualcomm's driver registers `gpu.counters.*` or `gpu.renderstages.*` Perfetto producers on Samsung firmware.
- Snapdragon Profiler's current version and whether it works without root: its pages could not be read. Search snippets mention "over 150 different hardware performance counters in 22 categories" and CPU real-time metrics "only for rooted devices" [unverified-lead].
- `VK_KHR_performance_query` and `GL_AMD_performance_monitor` on Qualcomm's system driver 512.800: not established. vulkan.gpuinfo.org was blocked by robots.txt, and FauxVkDB's extension list did not come through. `cmd gpu vkjson` on the phone answers it.
- The Winlator HUD's sources: not read.

## The kit: what it reads now and what it could add

### Takeaway
- **What the kit reads now:** `gpuclk`, `gpu_busy_percentage`, `max_gpuclk`, `max_pwrlevel` / `thermal_pwrlevel` (doctor only) and `gpu_available_frequencies`, sampled every 5 s in `bench.py`.
- **The largest gains for least work:**
  - read `gpu_clock_stats` and `thermal_time` at the start and end of each run;
  - read `max_pwrlevel` / `min_pwrlevel` with every sample, so a userspace cap is not missed;
  - take busy from `gpubusy` every 1 s.
- **Doctor probes for the open questions:** `dumpsys gpu --gpuwork`, `cmd gpu vkjson` and `perfetto --query` answer three open questions in one run of `f7 doctor`.

### Cited Findings
- `bench.py` samples with `sample_s: float = 5.0` (line 165), and `SAMPLE_SCRIPT` reads "cat /sys/class/kgsl/kgsl-3d0/gpuclk … cat /sys/class/kgsl/kgsl-3d0/gpu_busy_percentage". It warns "GPU clock is not readable on this firmware (kgsl sysfs denied)". — repository `kit/f7kit/bench.py`
- `doctor.py`'s `gpu_sysfs` probe reads gpuclk, max_pwrlevel and thermal_pwrlevel (lines 44–45) and reports "GPU clock readable over adb". — repository `kit/f7kit/doctor.py`
- `heat.py` reads gpuclk, max_gpuclk and gpu_available_frequencies (lines 38–39). — repository `kit/f7kit/heat.py`
- `heatlog.py` holds `GPU_STEPS_MHZ` for "Adreno (TM) 830": (160, 222, 342, 389, 443, 525, 607, 660, 734, 832, 900, 967, 1050, 1100, 1200). — repository `kit/f7kit/heatlog.py`
- The window and reset rules of the busy nodes and the per-step busy counter are given in the observability section above. — [K kgsl_pwrctrl.c](https://raw.githubusercontent.com/GoRhanHee/android_kernel_samsung_sm8750_pa2q/main/vendor/qcom/opensource/graphics-kernel/kgsl_pwrctrl.c)

### Inferences
- **What 5-second sampling misses.** A 5 s sample of `gpu_busy_percentage` holds the last completed 1 s window, so 80 % of the run's busy time is never seen. That is fine for a 30-minute trend, but not for catching short spikes before a missed frame.
- **One file that cannot miss anything.** The difference between two `gpu_clock_stats` reads is exact for the whole run, whatever the sampling, because the kernel adds up every busy microsecond.
- **Labelling the memory bus.** A memory-bus label per clock step, taken from the table below, lets the kit flag "memory bus pinned at 4,761 MHz" whenever the clock is 1,050 MHz or more.

### Gaps
- Whether these reads work over adb on the owner's firmware decides which of these additions are possible. Nothing in the kit has been run against this phone with the new nodes.

## Claims

| id | statement | value | grade | source | source date | device and conditions |
|---|---|---|---|---|---|---|
| perf-power-obs-01 | Notebookcheck's Fold 7: Wild Life Extreme "6126 Points", Wild Life Extreme Unlimited "5575 Points", Wild Life Unlimited 26,398, Steel Nomad Light 2,255; GFXBench Aztec Ruins Normal offscreen 1080p 196 fps, High offscreen 1440p 71 fps, Normal on-screen 112 fps, High on-screen 67 fps | see benchmark table | measured-fold7-other | NBC-F7 | 2025-08-21 (modified 2026-10-05) | review unit "Adreno 830, 12288" (12 GB), One UI 8.0, room 22 °C; not the owner's 16 GB SM-F966U1 |
| perf-power-obs-02 | In each listed GPU test the Fold 7 is the bottom of the five "for Galaxy" phones' range ("6126 - 7029, n=5" for Wild Life Extreme; "5575 - 6955, n=5" for Wild Life Extreme Unlimited). Its gap to the average grows with test weight | −1.8 % (WLU), −8.9 % (WLE), −11.6 % (SNL), −16.2 % (WLE Unlimited), −23.1 % (Aztec Normal offscreen), −30.8 % (Aztec High offscreen) | inferred (arithmetic on 01) | NBC-F7 | 2025-08-21 | as 01 |
| perf-power-obs-03 | Fold 7 stress loops: Wild Life "Ø77.4 (66.8-129.7)" fps, 51.5 %; Steel Nomad Light "Ø11.5 (10.3-17.9)" fps, 57.8 % | floors 66.8 fps and 10.3 fps | measured-fold7-other | NBC-F7 (also quoted in repository W1) | 2025-08-21 | as 01; fold state not stated |
| perf-power-obs-04 | Galaxy S25 Ultra: Wild Life Extreme 6,845, Wild Life Unlimited 26,614, Solar Bay 12,395 (Unlimited 12,711), Steel Nomad Light 2,651 (Unlimited 2,397), Aztec Normal offscreen 237 fps, High offscreen 1440p 107 fps, 4K 52 fps. Stress: Wild Life "Ø91 (76-138.4)" (54.9 %), Wild Life Extreme 50.6 % (Ø26.9, 21.9–41.9 fps), Solar Bay Ø26 (19.8–39.8 fps), Steel Nomad Light "Ø12.4 (10-19.8)". "lost around 50% of its performance over time"; GPU "can run at up to 1,200 MHz" | see tables | measured-same-soc | NBC-S25U | 2025-02-28 | Galaxy S25 Ultra (8 Elite for Galaxy) |
| perf-power-obs-05 | Honor Magic7 Pro (standard 8 Elite): Wild Life Extreme 5,800, Wild Life Unlimited 23,837, Solar Bay 10,066 (Unlimited 10,634), Steel Nomad Light 2,272 (Unlimited 2,248), Aztec Normal offscreen 257 fps, High offscreen 90 fps, 4K 44 fps; Wild Life stress 57.6 % (Ø96, 74.7–129.7 fps), Steel Nomad Light stress Ø12.4 (11.3–16.6 fps) | see tables | measured-same-soc | NBC-S25U (comparison phone) | 2025-02-28 | Honor Magic7 Pro |
| perf-power-obs-06 | Galaxy S25: Aztec Normal offscreen 279 fps, High offscreen 118, Normal on-screen 120, High on-screen 120, 4K 52; Xiaomi 15: 274, 100, 120, 115, 47. The S25 "lost about 50 percent of its maximum performance in the 3DMark stress tests" and "overheated in the Burnout benchmark" | 279 against 274 fps | measured-same-soc | NBC-S25 | 2025-03-28 | Galaxy S25 (for Galaxy); Xiaomi 15 (standard 8 Elite) |
| perf-power-obs-07 | Oppo Find N5 ("Qualcomm Snapdragon 8 Elite, Adreno 830"): Wild Life Unlimited 25,231, Wild Life Extreme 6,089, WLE Unlimited 5,955, Steel Nomad Light 1,987, Aztec Normal offscreen 221 fps, High offscreen 87 fps; stress Wild Life 56.1 % (Ø87.1, 72.8–129.9), Steel Nomad Light 58.3 % (Ø11.2, 9.05–15.5) | see tables | measured-same-soc | NBC-F7 (comparison phone) | 2025-08-21 | thin foldable, standard 8 Elite |
| perf-power-obs-08 | Against the Adreno 750 (Honor Magic V3, "Snapdragon 8 Gen 3, Adreno 750") the Fold 7 is ahead in Wild Life Extreme (6,126 against 4,626), Wild Life Unlimited (26,398 against 18,997), Steel Nomad Light (2,255 against 1,633; Notebookcheck shows a second V3 entry of 1,549) and Aztec Normal offscreen (196 against 173 fps). Sustained floors: 66.8 against 50.9 fps (Wild Life) and 10.3 against 8.38 fps (Steel Nomad Light) | +32 %, +39 %, +38 %, +13 %; floors +31 %, +23 % | inferred (arithmetic on measured-other-device data) | NBC-F7 | 2025-08-21 | Magic V3 stress: Wild Life 59.2 % (Ø62.5, 50.9–85.9), Steel Nomad Light 71.7 % (Ø8.68, 8.38–11.7) |
| perf-power-obs-09 | Digital Trends' 20-minute 3DMark stress (Solar Bay, per repository W5): Fold 7 "8008 / 7883 / 7%"; S25 Ultra 12,119 to 10,500 at 13 %. Repository W5 converts the Fold 7's 7 % to about 3.6 W | 98 % stability at about 3.6 W | measured-fold7-other | DTR via repository W5 | 2025-07-17 | review unit, fold state unknown |
| perf-power-obs-10 | Geekerwan: Steel Nomad Light "around 2,600 points"; Honkai Impact 3 "around 60 FPS FPS at 'very high' settings over a 30-minute gaming session, with a power consumption of 6.2 and 6.0 watts respectively" (8 Elite, then Dimensity 9400) | 60 fps at 6.2 W | measured-same-soc (secondary report) | NBC-GW | 2024-10-23 | test phone not named in the parts read; standard 8 Elite era |
| perf-power-obs-11 | Beebom on Qualcomm's reference phone: "each of the three GPU slices is clocked up to 1.1GHz", "12MB GMEM"; Wuthering Waves "58.4 FPS while drawing 5.3W" (relaying Geekerwan) | 58.4 fps at 5.3 W | measured-same-soc (secondary report) | BB | 2024-10-22 | Qualcomm reference device, standard 8 Elite |
| perf-power-obs-12 | "Power consumption: GFXbench (150 cd/m²)", "1920x1080 Aztec Ruins Normal Offscreen": S25 Ultra "Ø15.9 (12.7-16.6) Watt", Magic7 Pro "Ø11.4 (11.1-11.7) Watt", S25 "Ø14.1 (9.13-16.2) Watt", Xiaomi 15 "Ø9.27 (9.11-9.3) Watt". No Fold 7 figure exists | 9.27–15.9 W | measured-same-soc | NBC-S25U; NBC-S25 | 2025-02-28; 2025-03-28 | whole phone, screen at 150 cd/m², external meter ("Metrahit Energy", repository W5-5) |
| perf-power-obs-13 | Frames per watt and energy per frame in that test: S25 19.8 fps/W (50.5 mJ per frame); S25 Ultra 14.9 (67.1 mJ); Xiaomi 15 29.6 (33.8 mJ); Magic7 Pro 22.5 (44.4 mJ) | 33.8–67.1 mJ per frame | inferred (fps ÷ W, W ÷ fps) | from 04–06 and 12 | — | whole phone including the screen; fps and watts from the same review and test name, not necessarily the same run |
| perf-power-obs-14 | The S25 gives 1.8 % more frames than the Xiaomi 15 (279 against 274 fps) for 52 % more power (14.1 against 9.27 W). The 1,200 MHz bin has 9.1 % more top clock than the 1,100 MHz bin | +2 % fps for +52 % W | inferred | 06, 12, 32, 34 | — | confounded by CPU, screen and Samsung's power settings |
| perf-power-obs-15 | Whole-phone load: S25 Ultra "Load 13.81 / 16.69 Watt"; S25 13.33 / 16.38 W, and in Geekbench Ø7.3 W against the Xiaomi 15's Ø5 W. The S25 "draws significantly more power under load than a Xiaomi 15"; the S25 Ultra is "more power-hungry under load than its competitors with a Snapdragon 8 Elite" | 13.3–16.7 W | measured-same-soc | NBC-S25U; NBC-S25 | 2025-02-28; 2025-03-28 | as 12 |
| perf-power-obs-16 | Adreno 840: "At around 12 watts, the Snapdragon 8 Gen 5 Elite consumes 1 to 3 watts less than its competitors from Apple and MediaTek in 3DMark Steel Nomad Light"; the same article gives "the 17 watts of the Snapdragon 8 Elite" at full CPU load. No 830-against-840 GPU watt pair is given | about 12 W | measured-other-device (secondary report) | NBC-G5 | 2025-09-25 | measuring lab not named in the parts read |
| perf-power-obs-17 | No source gives Adreno 830 watts per clock step. helloklf's 8 Elite tuner file has CPU watts, but its "# GPU" line lists only clocks ("1100000 967000 … 160000") | none | read-in-source-or-docs (absence) | HK | first added 2024-11-11 (repository W5-7) | standard 8 Elite table (1,100 MHz top) |
| perf-power-obs-18 | The default governor is msm-adreno-tz ("default "msm-adreno-tz""). The Adreno 830 v2 feature list has no ADRENO_GMU_BASED_DCVS, so the host decides the clock | host DCVS | read-in-source-or-docs | K: Kconfig, adreno-gpulist.h | read 2026-12-03 | S25+ kernel, same chip |
| perf-power-obs-19 | The governor polls every 10 ms: "gpu_profile->profile.polling_ms = 10;", "#define KGSL_GOVERNOR_CALL_INTERVAL 10000" | 10 ms | read-in-source-or-docs | K: kgsl_pwrscale.c, kgsl_pwrscale.h | read 2026-12-03 | as 18 |
| perf-power-obs-20 | Samples under 5 ms total or 1 ms busy are skipped. Over 50 ms busy in one bin gives "val = -1 * level" (jump to the top level) unless "qcom,disable-busy-time-burst" is set; neither GPU dtsi read sets it | 5 ms / 1 ms / 50 ms | read-in-source-or-docs | K: governor_msm_adreno_tz.c; kgsl_pwrscale.c:679; DT | read 2026-12-03 | as 18; the Fold 7's own dtsi was not read |
| perf-power-obs-21 | All other decisions go to TrustZone: "__secure_tz_update_entry3(level, priv->bin.total_time, priv->bin.busy_time, context_count, priv)" calls qcom_scm_dcvs_update / _v2 / _ca_v2 | thresholds not public | read-in-source-or-docs | K: governor_msm_adreno_tz.c | read 2026-12-03 | as 18 |
| perf-power-obs-22 | mod_percent scales the busy time the governor sees ("clamp_t(u32, val, 10, 1000)"). The devfreq attributes are gpu_load (read-only), suspend_time (read-only) and mod_percent (read-write) | 10–1000 % | read-in-source-or-docs | K: governor_msm_adreno_tz.c | read 2026-12-03 | writing needs root (inferred) |
| perf-power-obs-23 | Context-aware DCVS ("qcom,enable-ca-jump", "qcom,ca-target-pwrlevel", "qcom,ca-busy-penalty") is not enabled in either GPU dtsi read | off | inferred (absent from two files) | K: kgsl_pwrscale.c:588–616; DT | read 2026-12-03 | Samsung overlays not read |
| perf-power-obs-24 | Memory-bus DCVS: a second devfreq device "kgsl-busmon" runs the "gpubw_mon" governor with "MIN_BUSY 1000, LONG_FLOOR 50000, HIST 5, TARGET 80, CAP 75, WAIT_THRESHOLD 10, BW_STEP 50" and decides once "priv->bus.total_time" reaches "sampling_ms = LONG_FLOOR" | 50,000 µs = 50 ms | read-in-source-or-docs (the µs reading is inferred from KGSL's µs time stats) | K: governor_gpubw_mon.c; kgsl_pwrscale.c | read 2026-12-03 | as 18 |
| perf-power-obs-25 | Bus hints are trimmed to the active step's DDR range ("trim calculated change to fit range"). The top DDR level gets "QCOM_ICC_TAG_PERF_MODE". At the lowest step under thermal throttling the AB vote is dropped "as a last resort to lower CX voltage and to prevent thermal reset" | — | read-in-source-or-docs | K: kgsl_pwrscale.c 470–500; kgsl_bus.c | read 2026-12-03 | as 18 |
| perf-power-obs-26 | fast_bus_hint is on for the 830 (".fast_bus_hint = true"). With the GPU at its minimum allowed clock, memory waits over 80 % of RAM time give a fast hint and over 95 % a super-fast hint. Otherwise a fast hint needs the GPU over 75 % busy ("gpu_percent > CAP") | 80 % / 95 % / 75 % | read-in-source-or-docs | K: governor_gpubw_mon.c; adreno-gpulist.h | read 2026-12-03 | as 18 |
| perf-power-obs-27 | Adreno 830 v2 features: IFPC, ACD, BCL, CLX, L3 vote, GMU thermal mitigation, LPAC, AQE, HW fence, preemption, GMU warm boot; ".gmem_size = 12 * SZ_1M", ".num_ddr_channels = 4", ".bus_width = 32" | 12 MB GMEM | read-in-source-or-docs | K: adreno-gpulist.h | read 2026-12-03 | as 18 |
| perf-power-obs-28 | BCL throttles the GPU in three steps: "(25% throttle)", "(58% throttle)", "(75% throttle)" | 25 / 58 / 75 % | read-in-source-or-docs | K: adreno_gen8_gmu.c 929–940 | read 2026-12-03 | as 18 |
| perf-power-obs-29 | GMU thermal profile "therm_profile_8_0_0": ".tj_limit = 900", ".tsens_cfg.limit_u = 1130", ".throttle_cfg.throttle_hyst = 250", ".throttle_lvls" 50, 37, 20 | units unknown | read-in-source-or-docs | K: adreno-gpulist.h; adreno_gen8_hwsched_hfi.c 2218–2301 | read 2026-12-03 | as 18 |
| perf-power-obs-30 | Every heat cap arrives as a PM QoS maximum frequency: the "kgsl" thermal cooling device, sysfs writes ("sysfs_thermal_req") and skin mitigation ("thermal skin mitigation event is triggered through PMQOS"). Each change sets pmqos_max_pwrlevel and emits kgsl_thermal_constraint | — | read-in-source-or-docs | K: kgsl_pwrctrl.c (around 340–350, 1930–1957, 2015–2030, 2120–2135) | read 2026-12-03 | as 18 |
| perf-power-obs-31 | Writing Samsung's gpu_max_clock sets the thermal limit, not max_pwrlevel: "You would think this would set max_pwrlevel but the legacy behavior is that it set thermal_pwrlevel instead" | — | read-in-source-or-docs | K: kgsl_pwrctrl.c 965–989 | read 2026-12-03 | confirms repository W3-4 |
| perf-power-obs-32 | Bin 5 ("qcom,sku-codes = <SKU_CODE(PCODE_UNKNOWN, FC_AC) …>", "qcom,initial-pwrlevel = <13>") has 15 steps from 1,200 to 160 MHz, with voltage corners and DDR votes as in the clock-step table. ACD is set from 389 MHz up and absent at 342, 222 and 160 MHz | boot level 222 MHz | read-in-source-or-docs | DT: sun-v2-gpu-pwrlevels.dtsi; sun-gpu.dtsi | read 2026-12-03 | the 1,200 MHz part the Fold 7 logs show |
| perf-power-obs-33 | 1,050, 1,100 and 1,200 MHz all vote DDR index 11 (4,761 MHz) fixed and differ only in corner: TURBO_L1, TURBO_L3, TURBO_L4. 967 MHz votes 4,224 MHz, allowed up to 4,761 | top DDR pinned from 1,050 MHz | read-in-source-or-docs | DT | read 2026-12-03 | as 32 |
| perf-power-obs-34 | Bin 3 (FC_AA, FC_AB: standard 8 Elite) tops at 1,100 MHz TURBO_L3, and its 967 MHz step votes DDR index 11 fixed. Other bins top at 1,150 (bin 4), 1,100 (bin 2), 1,050 (bin 1) and 900 MHz (bin 0, speed-bin 0xbe) | 1,100 MHz top | read-in-source-or-docs | DT | read 2026-12-03 | standard parts |
| perf-power-obs-35 | /sys/class/kgsl/kgsl-3d0 attributes and modes: read-only temp, gpubusy, gpu_available_frequencies, gpu_clock_stats, thermal_time, num_pwrlevels, reset_count, popp, gpu_busy_percentage, clock_mhz, freq_table_mhz; read-write gpuclk, max_gpuclk, idle_timer, minbw_timer, max_pwrlevel, min_pwrlevel, thermal_pwrlevel, force_*, bus_split, default_pwrlevel, min_clock_mhz, max_clock_mhz, pwrscale. minbw_timer and popp print "0" (deprecated) | — | read-in-source-or-docs | K: kgsl_pwrctrl.c 1196–1222 | read 2026-12-03 | as 18 |
| perf-power-obs-36 | gpuclk prints Hz ("%ld\n" of the active frequency), clock_mhz MHz. max_gpuclk and max_clock_mhz print the frequency of max(thermal_pwrlevel, pmqos_max_pwrlevel); min_clock_mhz that of min_pwrlevel. The userspace max_pwrlevel is not in max_gpuclk | — | read-in-source-or-docs | K: kgsl_pwrctrl.c 532–575, 899–955, 1000–1004 | read 2026-12-03 | as 18 |
| perf-power-obs-37 | gpu_busy_percentage prints "%d %%\n" of the last window; gpubusy prints "%7d %7d\n" (busy, total). The window closes at "UPDATE_BUSY_VAL 1000000" of accumulated time, and both are zeroed when read while the GPU's AXI is off | 1 s window | read-in-source-or-docs | K: kgsl_pwrctrl.c 38, 625–639, 870–888, 1325–1343 | read 2026-12-03 | as 18 |
| perf-power-obs-38 | gpu_clock_stats prints one number per step: "Each GPU frequency's accumulated active time in us" since boot, i.e. busy time, not residency. Residency (time_in_pwrlevel) goes only to the kernel function kgsl_gpu_stat | µs per step | read-in-source-or-docs | K: kgsl_pwrctrl.h:100; kgsl_pwrscale.c:116; kgsl_pwrctrl.c 661–679, 2757–2781 | read 2026-12-03 | as 18 |
| perf-power-obs-39 | thermal_time is "Time in usecs the GPU is limited by thermal constraints", accumulated as busy time while pwr->thermal_pwrlevel is non-zero | µs | read-in-source-or-docs | K: kgsl_pwrctrl.h:162; kgsl_pwrscale.c 118–119 | read 2026-12-03 | whether this variable moves on Samsung is unknown |
| perf-power-obs-40 | temp and Samsung's gpu_tmu return the highest temperature of zones "gpuss-0" to "gpuss-7" | max of 8 zones | read-in-source-or-docs | K: kgsl_pwrctrl.c 1043–1076; DT sun-gpu.dtsi:62 | read 2026-12-03 | unit as the thermal framework reports it (not checked) |
| perf-power-obs-41 | /sys/kernel/gpu holds gpu_busy (0444), gpu_min_clock (0644), gpu_max_clock (0644), gpu_clock (0444), gpu_freq_table (0444), gpu_tmu (0444), gpu_info (0660) and gpu_model (0444). There is no governor node | 8 nodes | read-in-source-or-docs | K: kgsl_pwrctrl.c 1255–1263; adreno_sysfs.c:483 | read 2026-12-03 | as 18 |
| perf-power-obs-42 | gpu_info prints counters "GHG_Q", "GPF_Q", "GTO_Q", "PFT_Q", "CXT_Q", "GHE_Q" (read as hang, page fault, timeout, preemption fault, context-wait timeout and HFI error counts) and is mode 0660 | — | read-in-source-or-docs | K: kgsl_pwrctrl.c | read 2026-12-03 | likely unreadable by shell (inferred from mode) |
| perf-power-obs-43 | Adreno sysfs nodes include ifpc, ifpc_count (read-only), acd, bcl, clx, throttling, perfcounter, gpu_model, gpufaults, gpufault_procs, ft_policy, rt_bus_hint and gmu_ab | — | read-in-source-or-docs | K: adreno_sysfs.c | read 2026-12-03 | as 18 |
| perf-power-obs-44 | Counter save and restore is off at boot ("adreno_dev->perfcounter = false;"). The save path returns early "if (counters == NULL \|\| !adreno_dev->perfcounter)"; the perfcounter sysfs node switches it | off | read-in-source-or-docs | K: adreno.c:1484; adreno_perfcounter.c:33, 70; adreno_sysfs.c 291–301 | read 2026-12-03 | as 18 |
| perf-power-obs-45 | KGSL emits power/gpu_frequency (KGSL_TRACE_GPU_FREQ), gpu_mem/gpu_mem_total ("select TRACE_GPU_MEM") and power/gpu_work_period ("to provide information to the Android OS about how apps are using the GPU"), plus vendor kgsl_* events such as kgsl_pwrlevel, kgsl_buslevel, kgsl_gpubusy, kgsl_bcl_clock_throttling and kgsl_thermal_constraint | 3 standard + vendor events | read-in-source-or-docs | K: kgsl_trace.h; kgsl.c; Kconfig | read 2026-12-03 | as 18 |
| perf-power-obs-46 | Samsung's "Gpu Utilization" / "Gpu Min Limit" / "Gpu Max Limit" clock_set_rate trace is inside "#if !defined(CONFIG_SAMSUNG_PRODUCT_SHIP)" | absent from ship builds | read-in-source-or-docs | K: kgsl_pwrctrl.c | read 2026-12-03 | that retail phones are ship builds is inferred |
| perf-power-obs-47 | AOSP: "allow shell debugfs_tracing:file rw_file_perms;"; GPU tracefs directories are labelled debugfs_tracing; "binder_call(shell, gpuservice);"; /sys/class/gpu is "sysfs_gpu". AOSP gives /sys/class/kgsl no label and the shell no general vendor sysfs read | — | read-in-source-or-docs | AOSP shell.te; AOSP genfs_contexts | read 2026-12-03 (main) | main may differ from Android 16 |
| perf-power-obs-48 | GpuService: "if ((uid != AID_SHELL) && !PermissionCache::checkPermission(sDump, pid, uid))"; options "--gpustats", "--gpudriverinfo", "--gpumem", "--gpuwork"; "vkjson dump Vulkan properties as JSON" | shell allowed | read-in-source-or-docs | AOSP GpuService.cpp | read 2026-12-03 (main) | as 47 |
| perf-power-obs-49 | dumpsys gpu --gpuwork prints "gpu_id uid total_active_duration_ns total_inactive_duration_ns" per GPU and app, from a BPF program on a tracepoint. The table is cleared after each statsd pull and hourly when over 75 % full | ns per app | read-in-source-or-docs | AOSP GpuWork.cpp | read 2026-12-03 (main) | not shown on any Samsung phone |
| perf-power-obs-50 | Perfetto runs from adb on non-rooted devices: config on stdin ("cat config \| adb shell perfetto -c -"), "/data/misc/perfetto-configs" since Android 12, --txt for text configs, --query for the service state, --background for long traces; Ctrl+C is not passed through adb | — | read-in-source-or-docs | PF-cfg; PF-cli | undated pages, read 2026-12-03 | — |
| perf-power-obs-51 | Perfetto GPU sources need the producer's exact suffixed name (e.g. "gpu.counters.adreno"); Android GPU producers "must use counter descriptor mode 1" | — | read-in-source-or-docs | PF-gpu | undated, read 2026-12-03 | no producer known on Samsung |
| perf-power-obs-52 | FrameTimeline "requires Android 12(S) or higher"; "SurfaceViews are currently not supported, but will be, in future." | not for SurfaceView | read-in-source-or-docs | PF-ft | undated, read 2026-12-03 | confirms repository fps/07 |
| perf-power-obs-53 | AGI: "Your Android app must be debuggable"; Android 11 or higher; the device list ends at Pixel 7 and Galaxy S21; "If the device is not listed, its GPU driver is most likely incompatible with AGI." | Fold 7 not listed | read-in-source-or-docs | AGI-start; AGI-dev | undated, read 2026-12-03 | — |
| perf-power-obs-54 | Samsung S21s with Qualcomm GPUs (SM-G991U1, SM-G996U1, Android 12, One UI 4.1) failed AGI validation: "needs to be rooted to access GPU counters" | failed | measured-other-device (community issue) | AGI-1113 | 2022-05-23 | Adreno 660 phones |
| perf-power-obs-55 | On the Fold 7 an app reads KGSL gpuclk and max_gpuclk: Banana Native's pace line "GPU MHz a/b" is "KGSL gpuclk/max_gpuclk", logged as 160/160 at thermal status 4 and 443–660 MHz with cur equal to max_gpuclk | readable by an app | measured-fold7 | repository BN-F7 dossiers | 2026-12-02 (logs of 1 Dec) | SM-F966U1, Android 16, driver 0x80320027; app process, not adb |
| perf-power-obs-56 | Galaxy S25, from Termux: "gpu_model = Adreno830v21200000000", "gpu_busy_percentage = 8-10% durante el arranque", "ft_policy = 0xC2", "gpufaults = 0 0 0 0 0 0 0 0"; "/sys/kernel/debug/kgsl/*: no accesible" | readable by an app | measured-same-soc (community log) | SUB3 | 2026-11-17 | S25 per the project name; model number not stated |
| perf-power-obs-57 | A Galaxy S25 (SM-S931B, Android 17) comment: "`kgsl-3d0/max_freq` = `cur_freq` = 222 MHz out of a 1200 MHz table", "`gpu_busy_percentage` 96-98%". A Tab S8 Ultra on One UI 8 "Read over ADB from sysfs about once a second" | — | community-report | DD64 via repository W3 | 2026-10-31; 2026-09-28 | reading method of the S25 comment not stated |
| perf-power-obs-58 | AYN Thor with SELinux enforcing: gpuclk, clock_mhz, devfreq cur_freq and /sys/kernel/gpu/gpu_clock refused to apps; load from gpubusy worked; "KGSL's perfcounter read ioctl returns `EPERM` even as root" | refused | community-report | DD127 | date not shown | AYN Thor; chip not stated in the PR |
| perf-power-obs-59 | GameNative's telemetry PRs: 2302 merged ("Session telemetry: GPU and thermal sources on every vendor…"), 2304 closed ("Read GPU usage through one sampler per session", "Skip bandwidth devfreq nodes in the GPU usage scan") | — | read-in-source-or-docs | GN2302; GN2304 | 2026-11-01 | upstream GameNative, not the F7 build |
| perf-power-obs-60 | Adreno counters are read by ioctls on the GPU device descriptor (IOCTL_KGSL_PERFCOUNTER_GET, _PUT, _QUERY, _READ) | — | read-in-source-or-docs | LEI | 2021-07-08 | Galaxy S21 (Snapdragon 888) kernel; older than the 830 |
| perf-power-obs-61 | Snapdragon Profiler: "over 150 different hardware performance counters in 22 categories"; a v2.0 note says CPU real-time metrics are "only for rooted devices" | — | unverified-lead | search snippets only (pages unreadable) | — | — |

## Benchmark tables

Cool runs (one pass each), Notebookcheck unless noted. "for Galaxy" average = Notebookcheck's average of five Snapdragon 8 Elite for Galaxy phones (four for Steel Nomad Light).

| Test | Fold 7 | "for Galaxy" average (range) | Fold 7 vs average | S25 Ultra | Magic7 Pro (standard 8 Elite) | Find N5 (8 Elite foldable) | Magic V3 (8 Gen 3, Adreno 750) |
|---|---|---|---|---|---|---|---|
| 3DMark Wild Life Unlimited (points) | 26,398 | 26,890 (26,398–27,493) | −1.8 % | 26,614 | 23,837 | 25,231 | 18,997 |
| 3DMark Wild Life Extreme, on-screen (points) | 6,126 | 6,722 (6,126–7,029) | −8.9 % | 6,845 | 5,800 | 6,089 | 4,626 |
| 3DMark Wild Life Extreme Unlimited, offscreen (points) | 5,575 | 6,651 (5,575–6,955) | −16.2 % | — | — | 5,955 | 4,341 |
| 3DMark Steel Nomad Light (points) | 2,255 | 2,550 (2,255–2,698) | −11.6 % | 2,651 | 2,272 | 1,987 | 1,633 (and 1,549) |
| 3DMark Steel Nomad Light Unlimited (points) | — | — | — | 2,397 | 2,248 | — | — |
| 3DMark Solar Bay (points) | — (see Digital Trends below) | — | — | 12,395 | 10,066 | — | — |
| 3DMark Solar Bay Unlimited (points) | — | — | — | 12,711 | 10,634 | — | — |
| GFXBench Aztec Ruins Normal, on-screen (fps) | 112 | 118.4 (112–120) | −5.4 % | — | — | 60 | 60 |
| GFXBench Aztec Ruins Normal, offscreen 1080p (fps) | 196 | 255 (196–286) | −23.1 % | 237 | 257 | 221 | 173 |
| GFXBench Aztec Ruins High, on-screen (fps) | 67 | 105.4 (67–120) | −36.4 % | — | — | 53 | 51 |
| GFXBench Aztec Ruins High, offscreen 1440p (fps) | 71 | 102.6 (71–118) | −30.8 % | 107 | 90 | 87 | 68 |
| GFXBench Aztec Ruins, 4K (fps) | — | — | — | 52 | 44 | — | — |
| GFXBench Manhattan 3.1 | not found | — | — | not found | not found | — | — |

Galaxy S25 against Xiaomi 15 (NBC S25 review, 2025-03-28), GFXBench Aztec Ruins in fps:

| Test | Galaxy S25 (1,200 MHz bin) | Xiaomi 15 (1,100 MHz bin) |
|---|---|---|
| Normal on-screen | 120 | 120 |
| Normal offscreen 1080p | 279 | 274 |
| High on-screen | 120 | 115 |
| High offscreen 1440p | 118 | 100 |
| 4K | 52 | 47 |

Sustained (3DMark stress loops, 20 minutes):

| Phone | Wild Life stability | Wild Life loop fps, average (lowest–best) | Steel Nomad Light stability | Steel Nomad Light loop fps, average (lowest–best) | Source |
|---|---|---|---|---|---|
| Galaxy Z Fold 7 | 51.5 % | 77.4 (66.8–129.7) | 57.8 % | 11.5 (10.3–17.9) | NBC-F7, 2025-08-21 |
| Galaxy S25 Ultra | 54.9 % | 91 (76–138.4) | about 50.5 % (10/19.8, inferred) | 12.4 (10–19.8) | NBC-S25U, 2025-02-28 |
| Oppo Find N5 | 56.1 % | 87.1 (72.8–129.9) | 58.3 % | 11.2 (9.05–15.5) | NBC-F7, 2025-08-21 |
| Honor Magic7 Pro | 57.6 % | 96 (74.7–129.7) | — | 12.4 (11.3–16.6) | NBC-S25U, 2025-02-28 |
| Honor Magic V3 (8 Gen 3) | 59.2 % | 62.5 (50.9–85.9) | 71.7 % | 8.68 (8.38–11.7) | NBC-F7, 2025-08-21 |

Other loops:
- S25 Ultra: Wild Life Extreme stress 50.6 % (26.9 fps average, 21.9–41.9) and Solar Bay stress 26 fps average (19.8–39.8) [NBC-S25U].
- Digital Trends' 20-minute stress (Solar Bay per repository W5): Fold 7 8,008 to 7,883 (98 %) using 7 % battery; S25 Ultra 12,119 to 10,500 using 13 % [DTR via W5, 2025-07-17].
- Repository fps/02 holds ten Fold 7 stress runs (45.4–66.9 %, median about 52 %); they are not repeated here.

## Power and efficiency table

Whole phone, GFXBench Aztec Ruins Normal offscreen 1080p, screen at 150 cd/m², Notebookcheck's meter. Frames per watt and mJ per frame are my arithmetic [inferred].

| Phone | GPU top step | fps | Power, average (range) | fps per W | Energy per frame |
|---|---|---|---|---|---|
| Galaxy S25 | 1,200 MHz ("for Galaxy") | 279 | 14.1 W (9.13–16.2) | 19.8 | 50.5 mJ |
| Galaxy S25 Ultra | 1,200 MHz | 237 | 15.9 W (12.7–16.6) | 14.9 | 67.1 mJ |
| Xiaomi 15 | 1,100 MHz (standard) | 274 | 9.27 W (9.11–9.3) | 29.6 | 33.8 mJ |
| Honor Magic7 Pro | 1,100 MHz | 257 | 11.4 W (11.1–11.7) | 22.5 | 44.4 mJ |
| Galaxy Z Fold 7 | 1,200 MHz | 196 | not published | — | — |

The top steps of the S25 phones come from "can run at up to 1,200 MHz" [NBC-S25U]. Those of the Xiaomi 15 and Magic7 Pro come from bin 3 in the device tree and Beebom's "up to 1.1GHz"; that these two phones use bin 3 is inferred.

Other power points:

| Workload | Device | Result | Grade | Source (date) |
|---|---|---|---|---|
| Honkai Impact 3, "very high", 30 min | Snapdragon 8 Elite (Geekerwan) | about 60 fps at 6.2 W | measured-same-soc (secondary report) | NBC-GW (2024-10-23) |
| Wuthering Waves | Qualcomm reference phone | 58.4 fps at 5.3 W | measured-same-soc (secondary report) | BB (2024-10-22) |
| Game average; then 30 fps with frame doubling | Qualcomm reference phone | 4.1 W; 3.3 W | measured-same-soc | IT Home, via repository W5-10 (2024-10) |
| Full load, average / maximum | Galaxy S25 Ultra | 13.81 / 16.69 W | measured-same-soc | NBC-S25U (2025-02-28) |
| Full load, average / maximum; Geekbench | Galaxy S25; Xiaomi 15 | 13.33 / 16.38 W; 7.3 W against 5 W | measured-same-soc | NBC-S25 (2025-03-28) |
| 3DMark Steel Nomad Light | 8 Elite Gen 5 (Adreno 840) | about 12 W, "1 to 3 watts less" than Apple and MediaTek | measured-other-device (secondary report) | NBC-G5 (2025-09-25) |
| 20-minute 3DMark stress | Galaxy Z Fold 7 | 7 % battery, about 3.6 W | measured-fold7-other (W5 arithmetic) | DTR via W5 (2025-07-17) |
| Per clock step | Adreno 830 | not published anywhere found | — | — |

## Clock steps, voltage corners and memory votes (bin 5, the Fold 7's 1,200 MHz part)

Parsed with `python3 -I` from [DT sun-v2-gpu-pwrlevels.dtsi](https://raw.githubusercontent.com/GoRhanHee/android_kernel_samsung_sm8750_pa2q/main/vendor/qcom/opensource/graphics-devicetree/gpu/sun-v2-gpu-pwrlevels.dtsi) (bin with "FC_AC", "qcom,initial-pwrlevel = <13>"). DDR index to MHz is from [DT sun-gpu.dtsi](https://raw.githubusercontent.com/GoRhanHee/android_kernel_samsung_sm8750_pa2q/main/vendor/qcom/opensource/graphics-devicetree/gpu/sun-gpu.dtsi): 2 = 547, 3 = 1,353, 4 = 1,555, 5 = 1,708, 6 = 2,092, 7 = 2,736, 8 = 3,187, 9 = 3,686, 10 = 4,224, 11 = 4,761 MHz. Level numbers are the ones `max_pwrlevel`, `min_pwrlevel` and `thermal_pwrlevel` print; `gpu_clock_stats` lists the levels in this order.

| Level | GPU clock | Voltage corner | ACD | DDR vote, default | DDR range allowed |
|---|---|---|---|---|---|
| 0 | 1,200 MHz | TURBO_L4 | yes | 4,761 MHz | 4,761 only |
| 1 | 1,100 MHz | TURBO_L3 | yes | 4,761 MHz | 4,761 only |
| 2 | 1,050 MHz | TURBO_L1 | yes | 4,761 MHz | 4,761 only |
| 3 | 967 MHz | NOM_L1 | yes | 4,224 MHz | 4,224–4,761 |
| 4 | 900 MHz | NOM | yes | 4,224 MHz | 2,736–4,224 |
| 5 | 832 MHz | SVS_L2 | yes | 4,224 MHz | 2,736–4,224 |
| 6 | 734 MHz | SVS_L1 | yes | 3,187 MHz | 2,092–4,224 |
| 7 | 660 MHz | SVS_L0 | yes | 2,092 MHz | 1,555–3,187 |
| 8 | 607 MHz | SVS | yes | 2,092 MHz | 1,555–3,187 |
| 9 | 525 MHz | LOW_SVS_L1 | yes | 1,555 MHz | 547–2,092 |
| 10 | 443 MHz | LOW_SVS | yes | 1,555 MHz | 547–2,092 |
| 11 | 389 MHz | LOW_SVS_D0 | yes | 1,555 MHz | 547–2,092 |
| 12 | 342 MHz | LOW_SVS_D1 | no | 1,353 MHz | 547–1,353 |
| 13 | 222 MHz (boot level) | LOW_SVS_D2 | no | 547 MHz | 547 only |
| 14 | 160 MHz | LOW_SVS_D3 | no | 547 MHz | 547 only |

What this means for energy per frame [inferred]:
- **Top three steps.** From 1,050 MHz up the memory bus sits at its maximum. (The GPU performance-mode bit is not special to these steps: the GMU's DDR vote table sets it on every DDR level of 2,736 MHz or more, so by default on every step from 734 MHz up; fact-check statement 25, chain D11.8.) The extra 14 % of clock up to 1,200 MHz is bought only with GPU voltage, the costliest way to gain speed.
- **Middle steps.** 734–900 MHz leave DDR room to reach 4,224 MHz when a frame needs bandwidth, without pinning it. 607 and 660 MHz cap DDR at 3,187 MHz.
- **Bottom steps.** 342 MHz caps DDR at 1,353 MHz, and 222 and 160 MHz at 547 MHz. A memory-heavy frame there stalls on the bus before the GPU clock is the limit.
- **The busy-time burst rule** (over 50 ms busy in one sample) can jump from any of these levels straight to level 0.

## Observability table

"Fold 7 adb" means the adb shell on the owner's SM-F966U1 (Android 16). Nothing in this table has been run there yet.

| Method | Exact command (wireless adb) | What it returns (source) | Root needed? | Shown working on |
|---|---|---|---|---|
| GPU clock now | `adb shell cat /sys/class/kgsl/kgsl-3d0/gpuclk` (or `clock_mhz`) | active frequency in Hz (`clock_mhz`: MHz) [K] | no, if SELinux allows | Fold 7, by an app (BN F7 logs, 1 Dec 2026) [measured-fold7]. Refused to apps on an AYN Thor [community-report]. Fold 7 adb: untested |
| Heat / PM-QoS cap | `adb shell cat /sys/class/kgsl/kgsl-3d0/max_gpuclk` (also `max_clock_mhz`, `thermal_pwrlevel`) | Hz / MHz / level of max(thermal, PM QoS) [K] | as above | Fold 7, by an app (max_gpuclk) [measured-fold7] |
| Userspace cap and floor | `adb shell cat /sys/class/kgsl/kgsl-3d0/max_pwrlevel /sys/class/kgsl/kgsl-3d0/min_pwrlevel` | level numbers 0–14 (0 = 1,200 MHz) [K] | as above | AYN Odin 3: ADPF reports moved max_pwrlevel (repository BN dossiers, quoting BN docs) [measured-same-soc]. Fold 7: `f7 doctor` probes max_pwrlevel; no recorded result |
| Busy, percent | `adb shell cat /sys/class/kgsl/kgsl-3d0/gpu_busy_percentage` | "NN %" of the last window of about 1 s of GPU time; zeroed when read while the GPU is off [K] | as above | Galaxy S25 from Termux [measured-same-soc]; S25 SM-S931B comment (method not stated) [community-report] |
| Busy, raw | `adb shell cat /sys/class/kgsl/kgsl-3d0/gpubusy` | "busy total" of the last window [K] | as above | AYN Thor, read by apps [community-report] |
| Busy per clock step | `adb shell cat /sys/class/kgsl/kgsl-3d0/gpu_clock_stats` | 15 numbers: busy µs at each level since boot [K] | as above | source only |
| Busy while heat-capped | `adb shell cat /sys/class/kgsl/kgsl-3d0/thermal_time` | busy µs while pwr->thermal_pwrlevel is non-zero, since boot [K] | as above | source only |
| GPU temperature | `adb shell cat /sys/class/kgsl/kgsl-3d0/temp` (or `/sys/kernel/gpu/gpu_tmu`) | highest of zones gpuss-0…7 [K] | as above | source only; DroidDeck lists kgsl/temp as an overlay source |
| Model, faults, policy | `adb shell cat /sys/class/kgsl/kgsl-3d0/gpu_model /sys/class/kgsl/kgsl-3d0/gpufaults /sys/class/kgsl/kgsl-3d0/ft_policy` | "Adreno830v21200000000"; "0 0 0 0 0 0 0 0"; "0xC2" [SUB3] | as above | Galaxy S25 from Termux [measured-same-soc] |
| Power-collapse count | `adb shell cat /sys/class/kgsl/kgsl-3d0/ifpc_count` | a count (read-only node; meaning from its name only) [K] | as above | source only |
| Samsung GPU nodes | `adb shell 'cd /sys/kernel/gpu; cat gpu_clock gpu_max_clock gpu_min_clock gpu_busy gpu_freq_table gpu_tmu gpu_model'` | MHz; MHz; MHz; "NN %"; MHz list; temperature; model [K] | as above; gpu_info is 0660 | gpu_clock refused to apps on the Thor [community-report]; Samsung: not shown |
| Governor files (devfreq) | `adb shell ls /sys/class/kgsl/kgsl-3d0/devfreq/` then `cat …/devfreq/gpu_load …/devfreq/mod_percent …/devfreq/cur_freq` | governor load; busy scaling 10–1000 %; frequency [K; cur_freq per DD127] | as above | S25 SM-S931B max_freq / cur_freq [community-report]; Thor refused cur_freq |
| Bus governor | `adb shell ls /sys/class/devfreq/` (look for kgsl-busmon) | bus devfreq device; governor attributes cur_ab, sampling_interval [K] | unknown | source only; the path under /sys/class/devfreq is inferred |
| Per-app GPU time | `adb shell dumpsys gpu --gpuwork` | "gpu_id uid total_active_duration_ns total_inactive_duration_ns" per app; cleared on each statsd pull [AOSP GpuWork.cpp] | no (shell exempt from the dump check) | source only |
| GPU memory, driver stats | `adb shell dumpsys gpu --gpumem`; `--gpustats`; `--gpudriverinfo` | not read this session [AOSP GpuService.cpp] | no | source only |
| Vulkan properties | `adb shell cmd gpu vkjson > vkjson.json` | "dump Vulkan properties as JSON" [AOSP GpuService.cpp] | no | source only |
| Perfetto service state | `adb shell perfetto --query` | "service state … as human-readable text": which data sources exist [PF-cli] | no | docs only |
| Perfetto GPU trace | `cat gpu.pbtx \| adb shell perfetto --txt -c - -o /data/misc/perfetto-traces/gpu.perfetto-trace` (config below) | GPU frequency changes, per-app work periods, GPU memory totals, thermal events [PF-gpu; K] | no (docs) | docs only for these events; Perfetto on non-rooted devices per docs |
| Perfetto GPU counters / render stages | data source `gpu.counters.<suffix>` / `gpu.renderstages.<suffix>`, only if `--query` lists it | hardware counters, GPU stages [PF-gpu] | depends on the driver's producer | none known on Samsung |
| FrameTimeline | data source `android.surfaceflinger.frametimeline` | expected/actual frame timeline, but "SurfaceViews are currently not supported" [PF-ft] | no | docs; not usable for SurfaceView games |
| SurfaceFlinger frame timing | `dumpsys SurfaceFlinger --latency <layer>`; `--timestats` (repository fps/07) | per-layer present times; histograms | no | repository fps/07 [doc]; `bench.py` uses `--latency` |
| AGI | AGI desktop app, debuggable app | counters, frame profiler [AGI-start] | needs a debuggable app and a validated device; root for counters on S21-era Samsungs | failed on S21 SM-G991U1/G996U1 (2022) [AGI-1113] |
| Snapdragon Profiler | desktop app | counters (lead: "over 150") | unknown (lead: CPU real-time metrics "only for rooted devices") | not verified |
| KGSL counter ioctls | from an app with /dev/kgsl-3d0 open | counter values [LEI] | the perfcounter switch is root-only; Thor: "EPERM even as root" | not shown on Samsung |
| VK_KHR_performance_query, GL_AMD_performance_monitor | from an app | per-command-buffer counters | unknown | unknown on Qualcomm's system driver; check `vkjson` |
| App overlays | GameNative HUD; Banana Native pace lines | GameNative: the source orders above [DD127]. BN: gpuclk/max_gpuclk and its own GPU busy ms [BN dossiers] | no | Banana Native on the Fold 7 [measured-fold7] |

## What the Fold 7 can use

All commands are read-only (Perfetto writes one trace file under /data/misc/perfetto-traces). Run them from the Chromebook over wireless debugging, with the phone unplugged and cool, as for every measurement.

**1. The one-minute permission test** (once, game closed). Each line prints the value or the error text ("Permission denied" = SELinux refuses the shell; "No such file" = not on this firmware):

```sh
adb shell 'k=/sys/class/kgsl/kgsl-3d0; for f in gpu_model gpuclk clock_mhz max_gpuclk max_clock_mhz min_clock_mhz max_pwrlevel min_pwrlevel thermal_pwrlevel default_pwrlevel num_pwrlevels freq_table_mhz gpu_busy_percentage gpubusy gpu_clock_stats thermal_time temp idle_timer ifpc ifpc_count acd bcl throttling perfcounter gpufaults ft_policy; do echo "$f: $(cat $k/$f 2>&1)"; done'
adb shell 'for f in gpu_model gpu_clock gpu_max_clock gpu_min_clock gpu_freq_table gpu_busy gpu_tmu gpu_info; do echo "kernel/gpu/$f: $(cat /sys/kernel/gpu/$f 2>&1)"; done'
adb shell 'ls -l /sys/class/kgsl/kgsl-3d0/devfreq/ 2>&1; ls /sys/class/devfreq/ 2>&1'
adb shell 'd=/sys/class/kgsl/kgsl-3d0/devfreq; for f in cur_freq gpu_load mod_percent max_freq min_freq governor; do echo "devfreq/$f: $(cat $d/$f 2>&1)"; done'
```

Expected on a readable phone [inferred from the source]:
- `freq_table_mhz` prints `1200 1100 1050 967 900 832 734 660 607 525 443 389 342 222 160`;
- `num_pwrlevels` prints `15`;
- `max_pwrlevel` prints `0` on a cool phone with no userspace cap;
- `gpu_clock_stats` prints 15 large numbers.

`gpu_model`, `gpufaults` and `ft_policy` should look like the S25's. `max_freq`, `min_freq` and `governor` are standard Linux devfreq names that I did not see in this source [unverified-lead]; `cur_freq` and `gpu_load` are named in DroidDeck PR 127.

**2. The heat cooling device** [unverified-lead: the Linux file names `type`, `cur_state`, `max_state` are not from a source opened]:

```sh
adb shell 'for d in /sys/class/thermal/cooling_device*; do echo "$d $(cat $d/type 2>&1) $(cat $d/cur_state 2>&1)/$(cat $d/max_state 2>&1)"; done' | grep -i kgsl
```

KGSL registers its cooling device under the name "kgsl" [K]. A non-zero state means the thermal framework is capping the GPU.

**3. Per run: work done at each clock step.** Read the busy counters just before the run and right after it:

```sh
adb shell 'cat /sys/class/kgsl/kgsl-3d0/gpu_clock_stats; cat /sys/class/kgsl/kgsl-3d0/thermal_time; cat /sys/class/kgsl/kgsl-3d0/ifpc_count' > gpu-start.txt
# … play the session …
adb shell 'cat /sys/class/kgsl/kgsl-3d0/gpu_clock_stats; cat /sys/class/kgsl/kgsl-3d0/thermal_time; cat /sys/class/kgsl/kgsl-3d0/ifpc_count' > gpu-end.txt
```

How to read the result:
- **Clock steps.** Subtract start from end, column by column. The 15 columns are levels 0–14 (1,200 … 160 MHz), in microseconds of GPU busy time. The share of busy time at 1,050 MHz and above is the share of work done with the memory bus pinned at 4,761 MHz.
- **thermal_time.** Its delta is busy time spent under a thermal level. If it stays at 0 during a hot run, this phone caps through PM QoS only, and the number cannot be used.

**4. Once a second during play** (clock, both caps, raw busy, GPU temperature):

```sh
adb shell 'k=/sys/class/kgsl/kgsl-3d0; while true; do echo "$(date +%T) mhz=$(cat $k/clock_mhz) heatcap=$(cat $k/max_clock_mhz) usercap=$(cat $k/max_pwrlevel) floor=$(cat $k/min_pwrlevel) busy=$(cat $k/gpubusy) temp=$(cat $k/temp)"; sleep 1; done' | tee gpu-1s.log
```

How to read the log:
- **The real ceiling** is the lower clock of `heatcap` and the step that `usercap` names (level → MHz from the table above).
- **The GPU is held by a cap** when `mhz` equals the ceiling at high busy.
- **Busy share** is the first `busy` number divided by the second.

**5. GPU service snapshots** (start and end of a run; compare the game's UID line):

```sh
adb shell dumpsys gpu --gpuwork > gpuwork-start.txt
adb shell dumpsys gpu --gpumem > gpumem.txt
adb shell dumpsys gpu --gpudriverinfo > gpudriverinfo.txt
adb shell cmd gpu vkjson > vkjson.json; grep -c 'VK_KHR_performance_query' vkjson.json
```

The game's UID is the `UID` column of `adb shell ps -A -o PID,UID,NAME | grep <package>`; `bench.py` already runs that `ps` form. The table is cleared each time statsd collects it [AOSP GpuWork.cpp]. Treat a total that goes down as a reset, and prefer deltas over a few minutes.

**6. A 60-second Perfetto trace** (no root). Save this as `gpu.pbtx` on the Chromebook:

```
duration_ms: 60000
buffers { size_kb: 65536 fill_policy: RING_BUFFER }
data_sources {
  config {
    name: "linux.ftrace"
    ftrace_config {
      ftrace_events: "power/gpu_frequency"
      ftrace_events: "power/gpu_work_period"
      ftrace_events: "gpu_mem/gpu_mem_total"
      ftrace_events: "thermal/thermal_temperature"
      ftrace_events: "thermal/cdev_update"
    }
  }
}
data_sources { config { name: "android.surfaceflinger.frametimeline" } }
```

Then:

```sh
adb shell perfetto --query > perfetto-query.txt      # first: which data sources exist (look for gpu.counters / gpu.renderstages)
cat gpu.pbtx | adb shell perfetto --txt -c - -o /data/misc/perfetto-traces/gpu.perfetto-trace
adb pull /data/misc/perfetto-traces/gpu.perfetto-trace
```

How to use it:
- **Opening the trace.** Open the file at ui.perfetto.dev. Perfetto says the UI "runs fully locally, in-browser" and the trace "is not uploaded anywhere by default".
- **The config format.** The config form (`duration_ms`, `buffers`, `linux.ftrace`, `ftrace_events`) is the one in Perfetto's documentation, and the event names are the ones AOSP labels for tracing [PF-cfg; AOSP genfs_contexts].
- **GPU counters.** If `--query` lists a `gpu.counters…` source, add it under its exact name with the GPU page's `counter_period_ns` setting.
- **Privacy.** Do not commit traces: they list every process on the phone.

## What the kit could add

In order of value for effort:
1. **`gpu_clock_stats`, `thermal_time` and `ifpc_count` at start and end of every `f7 bench` run.** Write the per-step busy delta into the summary, as the share of GPU work at each step and the share at ≥ 1,050 MHz (memory bus pinned). No sampling error, and two reads per run.
2. **Both caps in every sample.** Add `max_pwrlevel`, `min_pwrlevel` and `thermal_pwrlevel` to `SAMPLE_SCRIPT` and to `heat.py`'s check. `max_gpuclk` alone misses a userspace cap; `f7 doctor` already reads two of these.
3. **Busy from `gpubusy` once a second.** Either a 1-s GPU loop separate from the 5-s sample, or keep 5 s and store `gpubusy`'s pair so averages are weighted by `total`. Treat "0 %" or "0 0" as "GPU asleep at read", not as idle.
4. **`temp`** (the GPU's own zones) next to the battery temperature in every sample.
5. **A per-step memory-vote table in `heatlog.py`** next to `GPU_STEPS_MHZ` (default and range from the clock-step table). Logs can then say "memory bus pinned at 4,761 MHz" for any clock of 1,050 MHz or more, and "DDR capped at 1,353 MHz" at 342 MHz.
6. **`f7 doctor` probes:**
   - `dumpsys gpu --gpuwork` (does it print rows?);
   - `cmd gpu vkjson` (driver version and whether `VK_KHR_performance_query` is listed);
   - `perfetto --query` (GPU data sources);
   - the devfreq directory listing;
   - `/sys/kernel/gpu/*`.

   Each answers an open question in one run.
7. **Per-app GPU time.** `dumpsys gpu --gpuwork` deltas for the game's UID at the start, every 5 minutes and at the end, with reset detection (a total that falls).
8. **Optional `f7 trace`.** It would push the Perfetto config above for one 60-s window, for example minutes 19–21 to match `bench.py`'s `gpu_fail` window, and pull the trace into the run folder, never into the repository.
9. **Interpretation rules in the summaries.** The ceiling is the lower clock of the heat cap and the userspace cap. "Clock equals cap" means capped, not GPU-limited. A run whose `gpu_clock_stats` delta has most work at 160–222 MHz is void (agrees with W5-6).

## Contradictions with the repository

| File | Says | Newer or better evidence | Source |
|---|---|---|---|
| `research/12-fold7-heat-fix/evidence/W1-the-fold-7-as-hardware.md` (line 156) | "in one cool on-screen Wild Life Extreme run the Fold 7 scored 5575, lowest of five 'for Galaxy' phones at Notebookcheck (average 6651, +19 %)" | Notebookcheck lists 5,575 under **Wild Life Extreme Unlimited** (offscreen): "5575 - 6955, n=5", "6651 Points +19%". The on-screen Wild Life Extreme score is "6126 Points" against "6722 Points +10%" | NBC-F7 (2025-08-21) |
| `research/12-fold7-heat-fix/evidence/W5-chip-power-and-the-thermal-budget.md`, W5-6 | "At thermal status 4 the phone sat on the bottom two, where the memory-bus vote is also 547 MHz against 4,761 MHz at the top" | Right, and more precise. 547 MHz holds only at 222 and 160 MHz; 342 MHz votes 1,353 MHz (range 547–1,353); 4,761 MHz is fixed at 1,050, 1,100 and 1,200 MHz and allowed at 967 MHz | DT (read 2026-12-03) |
| Same file, W5-12 | "A pinned top clock makes all GPU work run at the top voltage corner with the memory bus at its top step" | Right. The memory bus is already pinned at its top step from 1,050 MHz, so 1,050 → 1,200 MHz changes only the voltage corner. Its performance-mode bit is set on every DDR level of 2,736 MHz or more, so by default from 734 MHz up (the GMU's vote table, `adreno_gen8_rpmh.c`; KGSL's interconnect tag in `kgsl_bus.c` is not used on this GPU: fact-check statement 25, chain D11.8) | DT; K adreno_gen8_rpmh.c |
| `banana/research/2026-12-02-build3/dossiers.json` (several entries) | "now == cap via KGSL max_gpuclk … which fits a thermal limit" | A refinement, not a reversal. `max_gpuclk` shows max(thermal_pwrlevel, pmqos_max_pwrlevel), and the PM QoS level carries the "kgsl" cooling device, skin mitigation and Samsung's `gpu_max_clock`. So "now == max_gpuclk" means "held at the heat / PM-QoS cap", and a userspace `max_pwrlevel` cap would not show in that field at all | K kgsl_pwrctrl.c |
| `kit/f7kit/bench.py` (`sample_s` 5.0, `gpu_busy_percentage`) and `research/fps/02` §3.2 loop | GPU busy sampled every 5 s (bench) or 1 s (fps/02) as if it were a running average | The node holds the last completed 1-s window only, and reading it while the GPU is off zeroes the stored window. The 5-s samples see a fifth of the run; the 1-s loop in fps/02 is the right period | K kgsl_pwrctrl.c |
| `research/fps/07-proving-a-30-fps-floor.md` | "Android GPU Inspector (needs a debuggable app) [doc]"; FrameTimeline "SurfaceViews are currently not supported" [doc] | Both still true on 3 Dec 2026. In addition, AGI needs a validated device: the 8 Elite is not on its list, and Samsung Qualcomm phones failed without root in 2022 | AGI-dev; AGI-1113; PF-ft |
| `research/12-fold7-heat-fix/evidence/W5-…`, open question "Can the app or adb shell read gpu_busy_percentage, gpu_clock_stats and thermal_pwrlevel under One UI 8? The runner already reads clock and cap on this phone." | open | Partly answered: the app reads `gpuclk`/`max_gpuclk` (BN logs). `gpu_clock_stats` is busy time per step, not residency. The adb side: `f7 doctor` found `gpuclk` unreadable on 2 Dec and Permission denied on 3 Dec, with `max_pwrlevel` and `thermal_pwrlevel` readable [F7] (chain D11.12; `chain-inbox/2026-12-04-fold7-runs/data.md`, RD4); `gpu_busy_percentage` and `gpu_clock_stats` still untried (step 1 above) | K; BN dossiers |

No statement in the repository was found that names `/sys/kernel/gpu/gpu_governor` or `gpu_available_governor`. The S25+ source has neither, so the brief's question about governor nodes there has the answer "none".

## Dead ends

- **GitHub API** for the S25+ kernel repository: refused for this session (HTTP 403, "GitHub access to this repository is not enabled"). The raw files at raw.githubusercontent.com worked. `kgsl_sysfs.c` returned 404 (no such file).
- **AOSP sepolicy:**
  - the GitHub mirror (aosp-mirror/platform_system_sepolicy) returned 404 on every branch tried (android16-release, main, android15-release, android14-release);
  - curl to android.googlesource.com was refused by the proxy;
  - the reader tool fetched shell.te, genfs_contexts, GpuService.cpp and GpuWork.cpp from googlesource.

  I could not read `traced_probes.te` and `gpuservice.te`: the downloads were 404 pages.
- **Search engines:** the research tool's engines timed out or were rate-limited; WebSearch was used instead.
- **Geekerwan's video transcript** (filmot): 403 browser check. Only secondary summaries were used.
- **Qualcomm Snapdragon Profiler:** the product page is built by JavaScript and its render timed out; the docs page returned "page has no readable text".
- **vulkan.gpuinfo.org** (VK_KHR_performance_query coverage): blocked by robots.txt.
- **FauxVkDB:** the driver page for the Adreno 830 Samsung build (171 extensions) did not return its extension list through the reader.
- **The GMU thermal profile's units** (`hfi_therm_profile_ctrl`): the definition was not found.
- **Golden Reviewer, Manhattan 3.1 results, an S25+ GPU review, per-step GPU watts:** none found.

## Open questions

1. Can the adb shell read the KGSL nodes and `/sys/kernel/gpu` on SM-F966U1 / Android 16? (Step 1 of "What the Fold 7 can use"; five minutes.)
2. Does `dumpsys gpu --gpuwork` print rows on this phone? That needs the BPF program attached to `power/gpu_work_period`, which KGSL emits.
3. Does `perfetto --query` list `gpu.counters…` or `gpu.renderstages…` on this firmware, and does Perfetto accept the vendor `kgsl_*` events? Those would timestamp every cap change (`kgsl_thermal_constraint`) and BCL throttle; the trace-system name was not checked.
4. Does `thermal_time` grow during a hot run, i.e. is `pwr->thermal_pwrlevel` used on Samsung, or only the PM QoS level?
5. Does the system driver 512.800.39 expose `VK_KHR_performance_query`? (`cmd gpu vkjson`.)
6. **Watts per clock step on this phone.** Without root the clock cannot be fixed. Inferred method: several cool, unplugged runs at different frame caps, each with a `gpu_clock_stats` delta and battery `current_now` × `voltage_now` power, fitted together.
7. Does the Fold 7's own kernel source (SM-F966U1) match the S25+ tree: the same bin 5 table, burst not disabled, no context-aware DCVS?
8. What units do the GMU thermal profile values use (900, 1130, 250, 50/37/20)?
9. Does Snapdragon Profiler work today on a non-rooted Samsung 8 Elite phone?
10. What does Winlator's HUD read? What exactly do `dumpsys gpu --gpumem` and `dumpsys meminfo` show for GPU memory here?
11. How GPU-bound is each 3DMark and GFXBench test on this chip? UL's technical guide is cited in fps/02 but was not read this session.

## Sources

Source code (read 3 December 2026):
- [K] Samsung Galaxy S25+ (SM8750) kernel tree, `GoRhanHee/android_kernel_samsung_sm8750_pa2q`, branch main, read 2026-12-03. The repository's W5 cites commit 72b1dfe, 2026-09-20; main may have moved.
  - Graphics-kernel files (base https://raw.githubusercontent.com/GoRhanHee/android_kernel_samsung_sm8750_pa2q/main/vendor/qcom/opensource/graphics-kernel/): Kconfig, adreno-gpulist.h, adreno.c, adreno_gen8_gmu.c, adreno_gen8_hwsched_hfi.c, adreno_perfcounter.c, adreno_sysfs.c, governor_msm_adreno_tz.c, governor_gpubw_mon.c, kgsl.c, kgsl_bus.c, kgsl_pwrctrl.c, kgsl_pwrctrl.h, kgsl_pwrscale.c, kgsl_pwrscale.h, kgsl_trace.h.
  - Repository page: https://github.com/GoRhanHee/android_kernel_samsung_sm8750_pa2q
- [DT] Same tree, https://raw.githubusercontent.com/GoRhanHee/android_kernel_samsung_sm8750_pa2q/main/vendor/qcom/opensource/graphics-devicetree/gpu/sun-gpu.dtsi and …/gpu/sun-v2-gpu-pwrlevels.dtsi, read 2026-12-03.
- [AOSP shell.te] https://android.googlesource.com/platform/system/sepolicy/+/refs/heads/main/private/shell.te (main, read 2026-12-03; may differ from the Android 16 release).
- [AOSP genfs_contexts] https://android.googlesource.com/platform/system/sepolicy/+/refs/heads/main/private/genfs_contexts (main, read 2026-12-03).
- [AOSP GpuService.cpp] https://android.googlesource.com/platform/frameworks/native/+/refs/heads/main/services/gpuservice/GpuService.cpp (main, read 2026-12-03).
- [AOSP GpuWork.cpp] https://android.googlesource.com/platform/frameworks/native/+/refs/heads/main/services/gpuservice/gpuwork/GpuWork.cpp (main, read 2026-12-03).
- [HK] helloklf scheduler, 8 Elite tuner file: https://raw.githubusercontent.com/helloklf/scheduler/master/scene9/9.0/ep/sun/8GEN4 (first added 2024-11-11, per repository W5-7; read 2026-12-03).
- [LEI] Lei.Chat, "Sampling Performance Counters from Mobile GPU Drivers": https://www.lei.chat/posts/sampling-performance-counters-from-gpu-drivers/ (2021-07-08, modified 2021-07-12).

Documentation (pages carry no date; read 2026-12-03; may change):
- [PF-gpu] https://perfetto.dev/docs/data-sources/gpu
- [PF-ft] https://perfetto.dev/docs/data-sources/frametimeline
- [PF-cli] https://perfetto.dev/docs/reference/perfetto-cli
- [PF-cfg] https://perfetto.dev/docs/concepts/config
- [PF-sys] https://perfetto.dev/docs/getting-started/system-tracing
- [AGI-start] https://developer.android.com/agi/start
- [AGI-dev] https://developer.android.com/agi/supported-devices

Community:
- [AGI-1113] https://github.com/google/agi/issues/1113 (2022-05-23)
- [SUB3] https://github.com/JostinVaron/substrateos-s25/issues/3 (2026-11-17)
- [DD127] https://github.com/Droid-Deck/DroidDeck/pull/127 (date not shown in the page as read)
- [DD64] https://github.com/Droid-Deck/DroidDeck/issues/64 and https://github.com/Droid-Deck/DroidDeck/issues/64#issuecomment-6545762881 (2026-09-28 and 2026-10-31, as quoted in repository W3)
- [GN2302] https://github.com/utkarshdalal/GameNative/pull/2302 (merged 2026-11-01)
- [GN2304] https://github.com/utkarshdalal/GameNative/pull/2304 (closed 2026-11-01)

Reviews and press:
- [NBC-F7] Notebookcheck, Galaxy Z Fold7 review: https://www.notebookcheck.net/The-market-leader-strikes-back-Samsung-Galaxy-Z-Fold7-review.1093384.0.html (2025-08-21, modified 2026-10-05)
- [NBC-S25U] Notebookcheck, Galaxy S25 Ultra review: https://www.notebookcheck.net/Samsung-Galaxy-S25-Ultra-review-The-AI-phone-relies-fully-on-artificial-intelligence-and-small-hardware-upgrades.968346.0.html (2025-02-28)
- [NBC-S25] Notebookcheck, Galaxy S25 review: https://www.notebookcheck.net/Samsung-Galaxy-S25-review-The-star-among-compact-smartphones-is-losing-ground.989246.0.html (2025-03-28)
- [NBC-GW] Notebookcheck on Geekerwan's GPU tests: https://www.notebookcheck.net/Snapdragon-8-Elite-crushes-A18-Pro-in-GPU-performance-while-trading-blows-with-Dimensity-9400.906935.0.html (2024-10-23)
- [NBC-G5] Notebookcheck, 8 Elite Gen 5 efficiency: https://www.notebookcheck.net/Qualcomm-Snapdragon-8-Elite-Gen-5-vs-Dimensity-9500-and-Apple-A19-Pro-in-efficiency-analysis.1123883.0.html (2025-09-25)
- [BB] Beebom, Snapdragon 8 Elite vs A18 Pro: https://beebom.com/snapdragon-8-elite-vs-a18-pro/ (2024-10-22)
- [DTR] Digital Trends, Galaxy Z Fold 7 review: https://www.digitaltrends.com/phones/samsung-galaxy-z-fold-7-review/ (2025-07-17; quoted from repository W5, not re-opened)

Repository files used (as of 2–3 Dec 2026):
- `research/STATE.md`;
- `research/12-fold7-heat-fix/evidence/W1-the-fold-7-as-hardware.md`, `W3-samsungs-heat-manager-and-what-adb-can-change.md`, `W4-android-thermal-and-performance-apis.md` and `W5-chip-power-and-the-thermal-budget.md`;
- `research/fps/02-fold-7-heat-power-and-samsung-limits.md` and `research/fps/07-proving-a-30-fps-floor.md`;
- `banana/research/2026-12-02-build3/dossiers.json` and `patch-reviews.json`;
- `kit/f7kit/bench.py`, `doctor.py`, `heat.py` and `heatlog.py`.

Unverified leads (seen only as search snippets or unreadable pages):
- Notebookcheck's Adreno 830 page (Aztec power "min: 3.54 avg: 11 median: 9.4 max: 19.3 Watt" across phones): https://www.notebookcheck.net/Qualcomm-Adreno-830-Benchmarks-and-Specs.908507.0.html
- Notebookcheck, "Adreno 830 outperforms Adreno 750 by 40% in Geekbench's OpenCL test" (title only): https://www.notebookcheck.net/Adreno-830-outperforms-Adreno-750-by-40-in-Geekbench-s-OpenCL-test.893863.0.html
- Qualcomm's Adreno 840 claims "23% faster" and "20% more efficient": search snippets, no page opened, URL not kept.
- Geekerwan transcript via filmot ("more than 30% under the same power consumption" than the predecessor, per a search summary): page refused (403).
- Snapdragon Profiler: https://www.qualcomm.com/developer/software/snapdragon-profiler and https://docs.qualcomm.com/bundle/publicresource/topics/80-71528-1/snapdragon_profiler.html?product=1601111740010426 (unreadable).
