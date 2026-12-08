# Report 15: Gemini's audit of Adreno 830 benchmarking on the Fold 7 (raw, checked in the chain inbox)

A Gemini research run of 8 December 2026 ("Statistical and Architectural Audit of Adreno 830 GPU Benchmarking on Galaxy Z Fold 7"), asked to close a gap in how the project scales GPU times by clock, compares Turnip with Qualcomm's driver and judges a "+35 %" claim. The text below is the report as delivered (a 29-page PDF, extracted with `pdftotext -layout`; the PDF's `[span_N]` marks and broken table layout are kept as they came, and the PDF is not in the repository).

**Read first:** the checked lines in [chain-inbox/2026-12-08-gemini-adreno830-methodology](../../chain-inbox/2026-12-08-gemini-adreno830-methodology/README.md). Every claim below was read again at its source on 8 December 2026 (the [claims ledger](../../chain-inbox/2026-12-08-gemini-adreno830-methodology/claims-ledger.md)), and every number that follows from arithmetic was recomputed ([check_math.py](../../chain-inbox/2026-12-08-gemini-adreno830-methodology/check_math.py)). Where this text and those files disagree, they win. Like reports 09 and 10, this raw text is unchecked as written: its labels ([primary: code/spec], [inference: yours]) are Gemini's, not the project's.

The main corrections, in short:

- Its GPU step and bandwidth table is mainline Linux's, not Samsung's: on Samsung's SM8750 kernel the 967 MHz step votes 4,224 MHz of DDR, not the top, and the bus governor moves the vote within each step's range (chain D11.6).
- Its 1,200 MHz band (0.422–0.544 of the 443 MHz time) rests on assumed shares of compute, bandwidth and fixed time, not on a measurement.
- Its "+35 %" audit is of the wrong patch: the chain's +35 % (D13.3) is GameNative's Wine PR #142, which recycles Win32 semaphores in ntdll, not DXVK's binary-semaphore pool.
- Mesa's disk cache is off by default on Android (confirmed in Mesa's code), but GameNative's default container already sets `MESA_SHADER_CACHE_DISABLE=false`, and an Android property for it must carry a `debug.` or `vendor.` prefix on Android 13 and later.
- Android 16's CDD requires the GPU frequency and render-stage traces only of devices that declare `graphics.gpu.profiler.support`, not of every handheld.
- Its arithmetic and statistics all reproduce.


## 1. Executive summary

```text
1. Executive Summary
Single-point GPU benchmarks on a passively cooled Samsung Galaxy Z Fold 7 (SM8750-AC,
4.2 mm unfolded chassis, Adreno 830, Android 16) conflate driver or Wine/DXVK efficiency with
hardware clock coupling, pipeline-cache misses, and sustained-load thermal throttling reported
at 47.3% in editorial testing (PhoneArena Fold 7 vs. Fold 8 comparison, 2026,
https://www.phonearena.com/reviews/samsung-galaxy-z-fold-8-vs-galaxy-z-fold-7_id7903) and
roughly 57% in community 20-minute stress tests (whatgear via r/GalaxyFold, Jul 2025 — older
than 1 Nov 2026,
https://www.reddit.com/r/GalaxyFold/comments/1lwt73s/fold_7_definitely_not_a_gaming_phone
_heavy/) [secondary: article/forum]. Three decision-relevant findings govern how you should
reinterpret your existing figures and design every subsequent experiment:
   1.​ Extrapolating 1,200 MHz performance by scaling linearly with GPU core clock
       misestimates frame time by −11.5% to +47.2% from a 443 MHz hot step (and +61.5%
       to +190.2% from the 160 MHz floor): In the upstream Linux device tree for Snapdragon
       8 Elite (arch/arm64/boot/dts/qcom/sm8750.dtsi, LKML patch Aug 8, 2026 — older than 1
       Nov 2026, https://lkml.rescloud.iu.edu/hypermail/linux/kernel/2608.1/00595.html), the 15
       Operating Performance Points (OPPs) enabled for the 0x01 1,200 MHz speed bin couple
       a 2.709x core-clock rise (443 to 1,200 MHz) to a 3.062x peak interconnect bandwidth vote
       rise (6,074,218 to 18,597,656 kB/s) across four discrete staircase plateaus [primary:
       code/spec]. Because PC translation via DXVK/VKD3D-Proton and experimental Turnip
       Gen8 builds frequently bypass Adreno 830's 12 MiB on-chip GMEM into linear sysmem
       mode and incur fixed-latency synchronization waits (c > 0) on a separate 500–650 MHz
       GMU clock domain (Banners-Turnip patches/a8xx_gen8.patch, Nov–Dec 2026;
       whitebelyash/AdrenoToolsDrivers, 2026), realistic translated workloads at 1,200 MHz take
       0.422x–0.544x of their 443 MHz GPU frame time rather than the naive 0.369x core-clock
       ratio [inference: yours].
   2.​ Your 1.14x, 1.2x, and 1.9x Turnip-versus-Qualcomm ratios mix steady-state GPU
       execution with cold shader-cache invalidation and rapidly evolving experimental
       A830 patches: Switching Vulkan drivers via libadrenotools (src/hook/hook_impl.cpp,
       synced Nov 30, 2026) changes pipelineCacheUUID and driver version headers, causing
       DXVK and VKD3D-Proton to reject or nuke on-disk pipeline caches
       (HansKristian-Work/vkd3d-proton#2918, 2026; zeux.io, Jul 17, 2019 — older than 1 Nov
       2026) [primary: code/spec]. Crucially, Mesa's native on-disk shader cache is disabled by
       default on Android (src/util/disk_cache_os.c, Mesa 26.1.6, 2026) unless
       MESA_SHADER_CACHE_DISABLE=false (or Android property
       mesa.shader.cache.disable=false) and a writable MESA_SHADER_CACHE_DIR are
       explicitly configured [primary: code/spec]. Cold pipeline compilation spikes individual
       frames to 584.3 ms vs. 16.3 ms GPU execution (a 35.8x whole-frame inflation logged on
       Android Turnip 26.3.0-R5 in enjoyerofslop/droidplay-core#457, Nov 2026) while heating
       Oryon CPU cores, capable of inflating a 1.14x–1.20x warm GPU ratio into a ~1.9x first-run
       artifact [measurement: Android Switch emulator on Adreno, Turnip 26.3.0-R5, Nov 2026].
   3.​ A "+35%" claim from one hot handheld run is statistically indistinguishable from
       unmitigated mobile thermal drift—and DXVK binary-semaphore recycling
       workarounds for Turnip-KGSL are obsolete on post-Oct 2026 Mesa: Empirical mobile
       studies report 22%–41.5% sustained GPU degradation (arXiv:2603.23640, Mar 24, 2026
       — older than 1 Nov 2026, with companion Conscious Engines blog logs showing up to an
       80% Samsung clock-floor cliff) and 35% baseline thermal-drift error in unmanaged
       Android runs (Rancid, IEEE Access Aug 5, 2020 — older than 1 Nov 2026)
       [measurement: iPhone 16 Pro, Galaxy S24 Ultra, and heterogeneous Android devices,
       2020–2026]. Furthermore, the community dxvk-binary-semaphores.patch ("BinSem") pool
       built to work around Turnip-KGSL timeline-semaphore regressions was rendered
       redundant upstream when Mesa commit e984ef29 (MR 44838, Oct 8, 2026 — older than
       1 Nov 2026) fixed KGSL zero-timeout GPU waits, and BinSem was dropped from active
       Android DXVK 3.2/3.2.1 nightlies by December 2026 (The412Banner/Nightlies
       PROGRESS_LOG.md, Dec 8, 2026) [primary: code/spec].
The One Thing to Measure Next: Record a single 60-second rootless Perfetto trace
capturing power/gpu_frequency and RenderStages (both mandatory without root on
non-low-RAM 64-bit handhelds under Android 16 CDD §7.1.4.6/H-1-3 and H-1-4,
https://source.android.com/docs/compatibility/16/android-16-cdd) paired with Vulkan
vkCmdWriteTimestamp queries (docs.vulkan.org timestamp sample, 2026) on one paused,
deterministic game scene as your Galaxy Z Fold 7 thermally ramps from a cool start (battery
≤30.0 °C, Thermal Status: 0, per chrisbanes.me, Dec 4, 2026) across at least six OPP steps
spanning both the 967–1,200 MHz and 389–525 MHz constant-bandwidth plateaus [primary:
code/spec]. That single 60-second experiment yields your empirical within-step frame-time
variance, your baseline between-run Coefficient of Variation (CV), and the fitted (a, b, c)
clock-scaling parameters on your physical phone before you commit to multi-hour driver or Wine
A/B runs [inference: yours].
```

## 2a. Frame time against core clock, memory bandwidth and fixed latency

```text
Section a: GPU Frame-Time Scaling Across Core Clock, Memory
Bandwidth, and Fixed Latency
On Adreno 7xx/8xx and comparable mobile tile-based GPUs, frame execution time does not
scale as a single-parameter hyperbola a / f_{\text{core}}. Instead, GPU core frequency and DDR
interconnect votes follow a coupled, quantized lookup schedule managed by the Graphics
Management Unit (GMU), while command-processor scheduling, intra-submission barriers, and
uncached latency stalls remain invariant to GPU core clock (sm8750.dtsi, Aug 8, 2026 — older
than 1 Nov 2026; qualcomm-linux/kgsl adreno_gen8_hwsched.c, Dec 2026) [primary:
code/spec]. Separating core-bound compute work from DRAM-bound traffic on a single
unrooted phone requires exploiting the multi-step constant-bandwidth plateaus built into
Snapdragon 8 Elite's OPP table [inference: yours].

Findings
●​ Exact 15-Step SM8750-AC OPP and Interconnect Coupling: In
   arch[span_4](start_span)[span_4](end_span)/arm64/boot/dts/qcom/sm8750.dtsi ([PATCH
   3/6] arm64: dts: qcom: sm8750: Add GPU and GMU nodes, submitted Aug 8, 2026 —
   older than 1 Nov 2026,
   https://lkml.rescloud.iu.edu/hypermail/linux/kernel/2608.1/00595.html), the Adreno 830
   node (qcom,adreno-44050001) defines 17 total OPP entries filtered by QFPROM
   gpu_speed_bin (opp-supported-hw), of which 15 steps match bitmask 0x01 (the 1,200
   MHz Snapdragon 8 Elite for Galaxy bin, excluding the 900 MHz 0x10 Fmax SKU entry
   and the 1,150 MHz 0x02 entry) [primary: code/spec]. From the hot gaming step of 443
   MHz (RPMH_REGULATOR_LEVEL_LOW_SVS, 6,074,218 kB/s) to peak 1,200 MHz
   (TURBO_L4, 18,597,656 kB/s), core clock rises 2.709x while the gfx-mem interconnect
   peak vote (MASTER_GFX3D on gem_noc to SLAVE_EBI1 on mc_virt) rises 3.062x
   (391.9 MHz to 1,200 MHz peak-normalized equivalent memory clock); across the full
   15-step range down to 160 MHz (LOW_SVS_D3, 2,136,718 kB/s), core clock rises
   7.500x while peak bandwidth vote rises 8.704x [primary: code/spec]. Note that
   opp-peak-kBps is a per-path Bus Control Module (BCM) interconnect vote proportional to
   voted DDR/MEMNOC frequency rather than whole-SoC 64-bit aggregate LPDDR5X peak
   bandwidth (76.8–85.33 GB/s at 4,800–5,333 MHz on SM8750, phonedb.net &
   devicespecifications.com, 2025–2026 — older than 1 Nov 2026) [inference: yours].
●​ Legacy Host KGSL pwrscale vs. Adreno Gen8 GMU-Driven Bus DCVS: In legacy
   host-driven KGSL (drivers/gpu/msm/kgsl_pwrctrl.c, kgsl_pwrscale.c, and
   drivers/devfreq/governor_msm_adreno_tz.c, AOSP — older than 1 Nov 2026,
   https://android.googlesource.com/kernel/msm/+/android-7.1.0_r0.2/drivers/gpu/msm/kgsl_
   pwrctrl.c), kgsl_pwrctrl_pwrlevel_change() set each GPU power level's default
   Instantaneous Bandwidth (IB) and Average Bandwidth (AB) vote via
   kgsl_pwrctrl_buslevel_update(), while msm-adreno-tz adjusted bus_mod upon
   ADRENO_DEVFREQ_NOTIFY_RETIRE when bus_split was active [primary: code/spec].
   On Adreno Gen8 (qualcomm-linux/kgsl branch gfx-kernel.le.0.0, adreno.h,
   adreno_gen8_gmu.c commit 2583961 ~Sep 2026 — older than 1 Nov 2026, and
   adreno_gen8_hwsched.c, repo activity Dec 6, 2026,
   https://github.com/qualcomm-linux/kgsl), gen8_gmu_scales_bandwidth() returns true,
   gen8_hwsched_gmu_first_boot() enables ADRENO_DEVICE_GMU_AB and clears the
   host Linux interconnect vote (icc_set_bw(pwr->icc_path, 0, 0)), and the GMU
   microcontroller dynamically votes DDR frequencies and quantized AB
   (adreno_gmu_bus_ab_quantize(), adreno_get_bus_counters()) over HFI [primary:
   code/spec]. Upstream drm/msm (LWN 1000907, Dec 2024 — older than 1 Nov 2026,
   https://lwn.net/Articles/1000907/) similarly generates the GMU HFI bw_table from
   dev_pm_opp_get_bw() with a 25% floor vote and synchronized OPP indices [primary:
   code/spec].
●​ Adreno 830 Sliced 12 MiB GMEM Hardware vs. Turnip tu_autotune Sysmem
   Fallback: Adreno 830 provides 12 MiB of on-chip GMEM (12 * 1024 * 1024 bytes for
   chip_id 0x44050000/0x44050001 in The412Banner/Banners-Turnip
   patches/a8xx_gen8.patch, rebased Nov 20, 2026,
   https://github.com/The412Banner/Banners-Turnip/blob/A8xx/patches/a8xx_gen8.patch)
   divided across 3 slices (r/hardware & r/EmulationOnAndroid architectural notes, 2024 —
   older than 1 Nov 2026) [primary: code/spec]. In Qualcomm's sliced Gen8/X2 architecture
   (old.chipsandcheese.com interview with Eric Demers, Jan 4, 2026 — older than 1 Nov
   2026), a full crossbar lets all slices access the entire on-chip pool, or software can
   partition up to 3 MiB as a hardware color/Z cache when rendering directly to DRAM
   [secondary: article/forum]. However, Turnip's autotuner
   (src/freedreno/vulkan/tu_autotune.cc:1273, 1280, 1328 at Mesa 27.0.0-devel commit
   adb5358d556, keks2293/turnip-patches, Nov–Dec 2026; WinNative-Emu/Drivers
   patches/apply_perf_variant.py, 2026) selects linear sysmem over tiled GMEM when draw
   counts per pass are low (<= 5 upstream, <= 10 in perf variants) or weighted tile load/store
   traffic (11/10 multiplier) exceeds draw bandwidth savings [primary: code/spec].
●​ Empirical Tiling, UBWC, and Flush Costs in PC/Console Translation: On a multi-pass
   console port (FF13: Lightning Returns recompile,
   Lazaer-YZY/ff13-lr-recomp/blob/main/DECISIONS.md, Nov 8–9, 2026), Turnip's autotuner
   picked sysmem for every pass (~13.0–13.5 Mcycles/frame default vs. 13.8 Mcycles forced
   TU_DEBUG=sysmem on Adreno 740), while forcing TU_DEBUG=gmem degraded GPU
   work to 19.0 Mcycles on Adreno 740 and 1.4x–2.6x slower on Adreno 750 [measurement:
   AYN Thor Adreno 740 & Adreno 750 device, Turnip Mesa 26.2 / v26 R8, Nov 8–9, 2026].
   Furthermore, experimental A8xx Turnip builds enforce TU_DEBUG=nocb (disabling
   concurrent binning in one_gpu_gates.py, Dec 7, 2026), frequently require
   TU_DEBUG=sysmem on A830 to avoid GMEM write page faults
   (whitebelyash/AdrenoToolsDrivers, 2026; Banners-Turnip README, Dec 8, 2026)
   [primary: code/spec], lose 25%–40% throughput if built with flushall instead of noflushall
   (r/EmulationOnAndroid, 2026) [secondary: article/forum], and suffer UBWC deactivation
   when DXVK/VKD3D sets VK_IMAGE_CREATE_MUTABLE_FORMAT_BIT (Qualcomm
   Adreno Best Practices, 2025–2026 — older than 1 Nov 2026) [primary: code/spec].
●​ Comparable Tiler Scaling on Arm Mali and Apple Silicon: Arm documents external
   DRAM traffic at ~100–120 mW per GB/s and classifies Mali workloads with ≥30% memory
   stall rate or >256-cycle read latency as memory-bound (support.arm.com 102540/0808 &
   Mali Abstract Machine Part 2 — older than 1 Nov 2026) [primary: code/spec].
   Comparative measurements of five bloom pipelines on a MediaTek Dimensity 8300
   (Mali-G615 TBDR) by Tarigan (ETASR Vol. 16 No. 4, Aug 11, 2026 — older than 1 Nov
   2026, https://doi.org/10.48084/etasr.19101) show that FBO transitions and direct DRAM
   imageLoad()/imageStore() compute dispatches (21.59 ms mean frame time) double frame
   time relative to tile-friendly hardware mipmap passes (10.29 ms) [measurement:
   MediaTek Dimensity 8300 Mali-G615, Android NDK C++17, Thermal Status 0 across 25
   runs, Aug 2026]. On Apple Silicon TBDR (developer.apple.com Metal TBDR docs — older
   than 1 Nov 2026), M2 and M3 GPUs share a 100 GB/s memory bus and ~1.38–1.39 GHz
   GPU clock and achieve identical empirical STREAM memory bandwidth ceilings
   (arXiv:2502.05317v1, Feb 2025 — older than 1 Nov 2026) [measurement: Apple M1–M4
   SoCs, Metal STREAM & SGEMM benchmarks, Feb 2025], whereas bandwidth-bound
   workloads scale linearly across Apple's 60 → 120 → 273 → 546 GB/s unified memory
   tiers (jdhodges.com, Jul 23, 2026; flopper.io, 2026 — older than 1 Nov 2026) [secondary:
   article/forum].
●​ Estimated Compute, Bandwidth, and Fixed-Latency Shares on Adreno 830: Inside a
   single GPU submission, fixed latency (c) does not scale with f_{\text{core}} or
   f_{\text{mem}} because the GMU runs on its own 500/650 MHz gmu_opp_table
   (sm8750.dtsi, Aug 8, 2026 — older than 1 Nov 2026) [primary: code/spec] and pipeline
   barriers, cache flushes, and uncached DRAM latency floors incur fixed nanosecond stalls.
   Synthesizing the tiling, UBWC, and flush evidence above, expected 1,200 MHz GPU
   submission shares span three regimes: 55%–75% compute / 15%–30% bandwidth /
   5%–15% fixed for tiled GMEM+LRZ+UBWC passes; 35%–50% compute / 35%–50%
      bandwidth / 10%–20% fixed for balanced DXVK/VKD3D mixed passes; and 15%–30%
      compute / 50%–65% bandwidth / 15%–30% fixed for forced TU_DEBUG=sysmem,
      UBWC-disabled, or barrier/flush-heavy passes [inference: yours].

Three-Term Frame-Time Model, Fitting Method, and Expected 1,200 MHz
Extrapolation Range

Model pure GPU frame execution time T_{\text{frame}} (in ms, from hardware timestamps or
Perfetto RenderStages, never VSync-clamped present intervals) as:
T_{\text{frame}}(f_{\text{core}}, f_{\text{mem}}) = \frac{a}{f_{\text{core}}} +
\frac{b}{f_{\text{mem}}} + c
where f_{\text{core}} is GPU core frequency in GHz (0.160 to 1.200 GHz), f_{\text{mem}} =
1.200 \times (\text{BW}_{\text{OPP}} / 18,597,656) is peak-normalized equivalent memory
frequency in GHz (0.1379 to 1.200 GHz, so both denominators equal 1.200 at peak turbo; using
raw GB/s simply multiplies b by 15.498 GB/s per equivalent GHz), a \ge 0 (ms·GHz) is
core-clock-scalable compute work, b \ge 0 (ms·GHz) is bandwidth-scalable memory work, and c
\ge 0 (ms) is clock-invariant intra-submission wait/barrier latency [inference: yours].
To fit (a, b, c) from 3+ clock steps on one unrooted Galaxy Z Fold 7 without multicollinearity
collapse, use this exact protocol:
   ●​ Avoid collinear 3-step subsets: Three clock steps give zero residual degrees of
        freedom (df = 0) for a 3-parameter model, and choosing steps where core and bandwidth
        votes jump together (e.g., 443, 734, 967 MHz) yields \text{corr}(1/f_{\text{core}},
        1/f_{\text{mem}}) =[span_6](start_span)[span_6](end_span) 0.9995 and a Variance
        Inflation Factor of VIF = 1,054.89 (scaled condition number 222.79), making
        unconstrained OLS estimates unstable [inference: yours].
   ●​ Sample 5 to 7+ steps spanning sm8750.dtsi constant-bandwidth plateaus: Capture
        at least two steps on the same bandwidth plateau—such as {389, 443, 525 MHz} (all
        6,074,218 kB/s), {607, 660 MHz} (both 8,171,875 kB/s), {832, 900 MHz} (both 16,500,000
        kB/s), and {967, 1050, 1100, 1200 MHz} (all 18,597,656 kB/s) [primary: code/spec]. On a
        constant-bandwidth plateau, \Delta(1/f_{\text{mem}}) = 0, isolating a directly; across the
        6-step subset [389, 525, 660, 832, 967, 1200 MHz], VIF drops to 6.49 (and 14.71 across
        [443, 525, 607, 660, 967, 1200 MHz]) [inference: yours].
   ●​ Pair DVFS-invariant 19.2 MHz timestamps with non-root Perfetto frequency traces:
        Adreno GPU timestamps (vkCmdWriteTimestamp) increment on the fixed 19.2 MHz CXO
        timer (timestampPeriod = 52.0833 ns, fd6_query.c & vkdb.niconiconi.us Adreno/Turnip
        reports — older than 1 Nov 2026) regardless of core DVFS [primary: code/spec]. Align
        frame timestamps with Perfetto's power/gpu_frequency ftrace event (mandated on
        Android 16 handhelds per CDD §7.1.4.6/H-1-4), discard frames straddling a clock
        change, compute the within-step median \bar{T}_k and standard error \text{SE}_k across
        ≥30 frames per step (Gupta et al., arXiv:2003.11740, Mar 2020 — older than 1 Nov 2026),
        and solve Weighted Non-Negative Least Squares (\min_{a,b,c \ge 0} \sum_k
        \text{SE}_k^{-2}(\bar{T}_k - a/f_{\text{core},k} - b/f_{\text{mem},k} - c)^2) with
        block-bootstrapped 95% CIs across ≥3 thermal ramps [inference: yours].
Measured Hot Clock Ratios to Naive                Theoretical    Realistic        True T_{1200}
Step              1,200 MHz         Core-Only     Bounds [Pure Translated         Deviation
(f_{\text{core}}, (r_{\text{core}}, Ratio         BW, Pure       Range            Relative to
f_{\text{mem,eq r_{\text{mem}}) (1/r_{\text{core} Compute, c=0] (T_{1200} /       Naive Core
}})                                 })                           T_{\text{hot}})  Scaling
734 MHz           1.635x, 1.494x 0.612            [0.612, 0.669] 0.665 – 0.748    +8.7% to
(803.3 MHz                                                                        +22.3% slower
eq.)                                                                              than naive
607 MHz           1.977x, 2.276x 0.506            [0.439, 0.506] 0.539 – 0.631    +6.5% to
(527.3 MHz                                                                        +24.7% slower
eq.)                                                                              than naive
443 MHz           2.709x, 3.062x 0.369            [0.327, 0.369] 0.422 – 0.544    +14.2% to
(391.9 MHz                                                                        +47.2% slower
eq.)                                                                              than naive
160 MHz           7.500x, 8.704x 0.133            [0.115, 0.133] 0.215 – 0.387    +61.5% to
(137.9 MHz                                                                        +190.2%
eq.)                                                                              slower than
                                                                                  naive
Derived from sm8750.dtsi OPPs (source: 55) across hot-step share regimes spanning GMEM
compute-heavy (65% core / 25% BW / 10% fixed) to sync/barrier-heavy (35% / 35% / 30%)
[inference: yours]. At 734 MHz, r_{\text{mem}} = 1.494 < r_{\text{core}} = 1.635, so even a
zero-fixed-latency bandwidth-bound pass (0.669) scales less than core clock (0.612) [inference:
yours].

What I Could Not Verify

  ●​ Samsung One UI 8 (SM-F966) proprietary DT overrides and closed GMU HFI AB
     quantization tables: Not found. I searched qualcomm-linux/kgsl (gfx-kernel.le.0.0:
     adreno_gen8_gmu.c, adreno_gen8_hwsched.c, adreno.h), LKML (sm8750.dtsi), and
     XDA/Samsung dumpsys documentation (CustomFrequencyManagerService / SSRM,
     ccdcoe.org 2021 — older than 1 Nov 2026). Closed a830_gmu.bin firmware parameters
     are not publicly available.
  ●​ Published hardware performance-counter stall percentages (% ALU vs. % UCHE/L2
     vs. % DRAM stall) on Adreno 830 running DXVK/VKD3D-Proton: Not found. I
     searched arXiv (arXiv:2408.04886 APGPM, Aug 2024 — older than 1 Nov 2026), Chips
     and Cheese, Igalia blogs, and Qualcomm docs. On unrooted Android builds, SELinux
     blocks /sys/class/kgsl/kgsl-3d0/gpubusy (yash-srivastava/Overdrive-release#173, 2026)
     unless a vendor Perfetto gpu.counters producer is exposed.
  ●​ Non-root Perfetto readability of actual LPDDR5X /sys/class/devfreq/*/cur_freq on Z
     Fold 7 kernel 6.6.57: Not found. I checked Perfetto linux.sys_stats (devfreq_period_ms)
     documentation (perfetto_config.proto, 2026); Samsung's One UI 8 SELinux permissions
     for traced on DDR devfreq nodes require direct probing on your phone.

Recommended Actions

  1.​ Probe non-root KGSL sysfs and Perfetto producers via adb (5 minutes): Run adb
      shell cat /sys/class/kgsl/kgsl-3d0/gpuclk and adb shell perfetto --query to verify direct
      gpuclk readability (Overdrive-release#173) and list exact GPU counter/renderstage
      producer names on your Z Fold 7.
  2.​ Verify
      [span_95](start_span)[span_95](end_span)[span_97](start_span)[span_97](end_spa
      n)timestampPeriod and log one frozen scene with Perfetto power/gpu_frequency
      (30 minutes): Confirm VkPhysicalDeviceLimits::timestampPeriod (52.0833 ns) on both
      512.800.39 and your Turnip build (avoiding custom Turnip forks like Mr Purple T30 that
      misreported GPU timestamps in ff13-lr-recomp, Nov 9, 2026) and align per-frame GPU
      timestamps with power/gpu_frequency.
  3.​ Record 6+ plateau-spanning clock steps during a controlled thermal ramp (1 hour):
      Capture ≥30 stationary frames per step across {967, 1050, 1100, 1200 MHz} and {389,
      443, 525 MHz} on a paused scene (using adb shell cmd power
      set-fixed-performance-mode-enabled true to hold mid-range steps if needed,
      developer.android.com, May 27, 2026 — older than 1 Nov 2026).
  4.​ Fit (a, b, c) via W-NNLS and replace single-point core-clock extrapolations (30
      minutes): Compute W-NNLS estimates and 10,000-iteration block-bootstrap 95% CIs for
      \hat{T}_{1200}; where historical data has only a single 443 MHz hot-step point, report the
      bounded interval [0.37, 0.54] × T_hot rather than a single extrapolated number [inference:
      yours].
```

## 2b. Turnip against Qualcomm's driver 512.800.39 on the same chip

```text
Section b: Comparing Turnip with Qualcomm's Proprietary Driver
(512.800.39) on the Same SoC
Your existing 1.2x, 1.9x, and 1.14x ratios come from n = 1 run per scene across two other
Snapdragon 8 Elite phones with varying driver builds and scenes. That design confounds four
large effects: SoC speed bin and chassis cooling (SM8750-AB 1,100 MHz vs. SM8750-AC
1,200 MHz, Notebookcheck, Oct 2024 — older than 1 Nov 2026), scene rendering path
(LRZ/GMEM vs. sysmem), experimental Turnip Gen8 patch state, and cold pipeline-cache
invalidation [inference: yours].
To support a defensible statement of the form "Turnip is X times slower, 95% CI [lo, hi]", the
statistical unit of replication must be independent cool-start application runs (j = 1, \dots, n),
never pooled raw frames from a single run. Pooling ~2,000 serially correlated frames from one
run treats n = 1 thermal trajectory as n = 2,000 independent draws, yielding p \approx 0 on trivial
run-to-run jitter (sudhi001/AndroidMacroBenchmarkViewer, 2026; Kalibera & Jones, ISMM 2013
— older than 1 Nov 2026) [secondary: article/forum]. Likewise, every summary must be
computed on frame times in milliseconds, never FPS: because \text{FPS} = 1000/T is strictly
convex for T > 0, Jensen's inequality guarantees \mathbb{E}[1000/T] > 1000/\mathbb{E}[T],
meaning arithmetic averages of instantaneous FPS down-weight multi-hundred-millisecond
compile or streaming stalls (Gupta et al., arXiv:2003.11740, Mar 2020 — older than 1 Nov 2026)
[primary: code/spec].
For each independent run j, summarize steady-state rendering by its per-run median GPU
frame time M_j (for typical steady-state throughput) and per-run P95/P99 frame time (for
stutter tails) (SynergyBoat, 2025 — older than 1 Nov 2026; AndroidMacroBenchmarkViewer,
2026) [secondary: article/forum]. Apply Mann-Whitney U and the Hodges-Lehmann estimator
to natural-log-transformed run medians Y_i = \ln(M_{\text{Turnip},i}) and X_j =
\ln(M_{\text{QCOM},j}): because raw Hodges-Lehmann estimates an additive millisecond shift
and is not invariant to monotone transformations (Fay & Malinovsky, Stat. Med. 2018 /
PMC6377068 — older than 1 Nov 2026), working on the log scale under an accelerated-time /
scale-change model makes \exp(\hat{\theta}_{\text{HL}}) an exact, median-unbiased estimator
of the multiplicative slowdown ratio (Peace / Pharmaceut. Statist. 9:162–167, 2010 — older than
1 Nov 2026) [primary: code/spec]:
\hat{R}_{\text{HL}} = \exp\left(\operatorname{median}_{1 \le i \le n_1,\, 1 \le j \le n_2}\left[\ln
M_{\text{Turnip},i} - \ln M_{\text{QCOM},j}\right]\right) =
\operatorname{median}_{i,j}\left(\frac{M_{\text{Turnip},i}}{M_{\text{QCOM},j}}\right)
Sorting all n_1 n_2 pairwise log differences D_{(1)} \le \dots \le D_{(n_1 n_2)}, Bauer's
rank-inversion algorithm (Bauer, JASA 67:687–690, 1972 — older than 1 Nov 2026;
implemented in R wilcox.test(..., conf.int=TRUE)) gives an exact distribution-free ≥95%
confidence interval [\exp(D_{(k)}),\, \exp(D_{(n_1 n_2 + 1 - k)})] [primary: code/spec]. Pair this
non-parametric ratio CI with a 10,000-iteration hierarchical / run-level bootstrap 95% CI
(Kalibera & Jones, arXiv:2007.10899, Jul 2020 — older than 1 Nov 2026; Traini et al., Empir.
Softw. Eng. 28:13, 2023 — older than 1 Nov 2026) resampling run summaries with replacement
(0.025 and 0.975 quantiles of resampled mean ratios) so both median slowing and total-time
slowing (including outlier spikes) are quantified [primary: code/spec].

Findings

  ●​ Minimum Repeats (n) and Exact Bauer (1972) 95% CI Rank Cutoffs: A two-sided
     Mann-Whitney test at α = 0.05 cannot reject H_0 for n < 4 runs per driver (minimum
     two-sided p = 2/\binom{6}{3} = 0.10 at n = 3, dropping to 2/\binom{8}{4} = 0.0286 at n = 4)
     [inference: yours]. Under controlled cool-start, warm-cache, same-scene replay
     (between-run CV of 2%–5%, per AndroidMacroBenchmarkViewer 2026 and
     arXiv:2603.23640v1 Mar 24, 2026 — older than 1 Nov 2026), n = 8 to 10 independent
     runs per driver (16–20 interleaved runs total) resolves a 1.10x–1.14x ratio at >80%–95%
     power, using exact 1-based sorted pairwise indices [15, 50] of 64 pairs at n = 8 (95.01%
     exact coverage) or [25, 76] of 100 pairs at n = 10 (95.67% exact coverage); if live
     gameplay raises CV to 8%–10%, increase repeats to n = 14 to 20 per driver ([129, 272]
     of 400 pairs at n = 20, 95.09% coverage) [inference: yours].
  ●​ Pipeline-Cache UUID Invalidation When Swapping Drivers via libadrenotools:
     libadrenotools hooks android_dlopen_ext inside the sphal linker namespace
     (bylaws/libadrenotools/blob/master/src/hook/hook_impl.cpp, synced Nov 30, 2026) to load
     custom libvulkan_freedreno.so in place of Qualcomm's 512.800.39 ICD [primary:
     code/spec]. Because Vulkan pipeline-cache headers validate vendorID, deviceID, and
     pipelineCacheUUID (zeux.io, Jul 17, 2019 — older than 1 Nov 2026;
     jadderson.com/blog/VkPipelineCache/, 2026) [secondary: article/forum], swapping drivers
     triggers VKD3D-Proton and DXVK driver version mismatch checks that invalidate or nuke
     .cache/.write state, forcing full PSO recompilation from scratch on the first run
     (HansKristian-Work/vkd3d-proton#2918, 2026; WindowsForum, Dec 6, 2026) [primary:
     code/spec].
  ●​ Mesa's Disabled-by-Default Android Disk Cache: In Mesa 26.1.6
     (src/util/disk_cache_os.c,
     https://sources.debian.org/data/main/m/mesa/26.1.6-1/src/util/disk_cache_os.c, and
     docs.mesa3d.org/envvars.html, 2026), disk_cache_enabled() explicitly disables Mesa's
     native disk shader cache by default on Android (expecting Android's EGL layer to supply
     EGL_ANDROID_blob_cache) unless the user sets
     MESA_SHADER_CACHE_DISABLE=false (or system property
       mesa.shader.cache.disable=false) together with a writable
       MESA_SHADER_CACHE_DIR (jdmg28/DroidDeck-Mali & panvk-kbase-android, 2026)
       [primary: code/spec]. If your container does not set both variables, Turnip recompiles
       NIR-to-ir3 shaders on every cold process launch while Qualcomm 512.800.39 benefits
       from system/app caching [inference: yours].
   ●​ Measured Magnitude of Cold Shader-Compile and Memory Inflation: On desktop
       DX12 reference logs, uncached PSO creation takes 6–70 ms vs. 0.2–1 ms cached
       (overclockers.com SCSKiller architecture report, 2026) [secondary: article/forum], while
       on mobile ARM hardware, boot compilation of 1,064 pipelines took 60–500 ms per
       pipeline (yassinsolim/cod4-recomp/blob/main/docs/android.md, Nov 26, 2026)
       [measurement: Samsung Galaxy A35 Mali-G68 r38p1, 1,064 Vulkan pipelines, Nov 26,
       2026]. On an Android Adreno device running Turnip 26.3.0-R5
       (enjoyerofslop/droidplay-core#457, Nov 2026), compiling 21 pipelines + 20 shader
       libraries (163.3 ms) alongside 92 initial texture uploads (137.9 ms) inflated Frame 207
       whole-frame time to 584.3 ms (568.0 ms submit+present) while actual GPU execution
       was 16.3 ms—a 35.8x whole-frame inflation that also triggers 50 ms 3-VSync pacing
       drops [measurement: Android Switch emulator on Adreno, Turnip 26.3.0-R5, Nov 2026].
       Additionally, Turnip compilation speed and RAM usage vary sharply by Mesa revision:
       Mesa 27 compiled 8,399 pixel shader libraries in ~50 s vs. ~309 s on Mesa 26.2
       (ff13-lr-recomp DECISIONS.md, Nov 9, 2026) [measurement: AYN Thor Adreno 740,
       Mesa 26.2 vs. Mesa 27.0, Nov 9, 2026], and an unpatched tu6_load_state_size()
       reservation bug in tu_pipeline.cc stranded 128–532 KiB kgsl-3d0 BOs per pipeline
       (~7,058 MB pinned KGSL RAM at ~34k pipelines vs. 4,008 MB patched in
       Droid-Deck/DroidDeck#1658, 2026) [primary: code/spec].
   ●​ Late-2026 A830 Turnip Build Volatility and Confounding Wrapper Toggles:
       Comparing runs across different Turnip builds or wrapper presets introduces massive
       non-GPU variance:
          1.​ Mesa MR 44838 (e984ef29, Oct 8, 2026 — older than 1 Nov 2026) boosted an
               Adreno 750 VKD3D-Proton DX12 demo from 378 to 1,422 FPS on X11 (3.76x) by
               fixing KGSL zero-timeout waits (Banners-Turnip README, Dec 8, 2026) [primary:
               code/spec].
          2.​ Mesa 901c006e (MR 46551, Nov 20, 2026) fixed A830/A840 VPC cache-size typos
               (65 * 1024 instead of 64 * 1024) introduced in d6007622 on Nov 19, 2026
               (Banners-Turnip, Dec 7–8, 2026) [primary: code/spec].
          3.​ one_gpu_gates.py (Banners-Turnip, Dec 7, 2026) fixed an always-true C boolean
               bug (`chip_id == 0xffff44050000 |
| 0x44050001) in tu_pipeline.ccthat altered FDM/sample interpolation keys across GPUs, and
keptcs_shared_mem_size = 32 KiBandsupports_double_threadsize = False
(a8xx_no_double_threadsize.py, Nov 5, 2026) after 660/660 subgroup conformance failures on
A830 [primary:
code/spec][span_143](start_span)[span_143](end_span)[span_144](start_span)[span_144](end
_span). 4. Leaving Winlator/wrapper software BCn texture emulation enabled artificially slows
Turnip, which decodes BCn natively (WindowsForum, Dec 6, 2026) [secondary:
article/forum][span_145](start_span)[span_145](end_span), while Low-Resolution-Z (LRZ)
deactivation (e.g., via vkCmdClearAttachmentsinff13-lr-recomp, Nov 2026) is documented by
Igalia (dpiliaiev, Sep 21, 2026 — older than 1 Nov 2026) as the primary driver of severe
per-scene Turnip slowdowns [secondary: article/forum]`.
   ●​ Required Experimental Controls: Validating "Turnip is X times slower, 95% CI [lo, hi]"
     requires (a) same physical Z Fold 7 in one fixed posture (folded or unfolded), (b)
     same-scene deterministic replay via LunarG GFXReconstruct (vulkan.org/tools, 2026;
     used by Igalia for draw-by-draw Turnip vs. Qualcomm comparisons on Adreno 750, Sep
     21, 2026 — older than 1 Nov 2026) or an automated fixed-camera savegame timedemo
     [primary: code/spec], (c) isolated warm shader caches (or explicitly isolated cold-cache
     runs reported separately), (d) cool-start thermal gate (Thermal Status: 0, battery ≤30.0
     °C before every run, chrisbanes.me, Dec 4, 2026) [secondary: article/forum], and (e)
     clocks logged via Perfetto power/gpu_frequency (and optionally stabilized via cmd
     power set-fixed-performance-mode-enabled true) [primary: code/spec].

What I Could Not Verify

  ●​ Internal heuristics, app-profile overrides, and shader compiler passes inside
     Qualcomm proprietary driver 512.800.39: Not found. libvulkan_adreno.so and
     libllvm-qgl.so are closed-source binaries (Qualcomm Linux Docs 80-70017-19, Dec 27,
     2024 — older than 1 Nov 2026) [primary: code/spec].
  ●​ Completed GFXReconstruct capture-and-replay validation across 512.800.39 and
     Turnip Gen8 on Adreno 830 for VKD3D-Proton DX12 titles: Not found.
     The412Banner/DriverLab (PROGRESS_LOG.md, 2026) lists GFXReconstruct per-driver
     replay on Android as ongoing research; if extension/feature mismatches block
     cross-driver .gfxr replay on a DX12 title, a deterministic in-engine camera benchmark or
     fixed static savegame scene must be used instead.
  ●​ Whether your specific Switch 2 recompile APK or Wine launcher exports
     MESA_SHADER_CACHE_DIR by default: Not found without inspecting your local
     container config (note ff13-lr-recomp only added TU_/MESA_/FD_ environment
     forwarding in November 2026 debug builds).

Recommended Actions

  1.​ Lock exact driver binaries and disable wrapper BCn emulation (10 minutes): Pin one
      exact Turnip build (e.g., Banners-Turnip v27.0.0-20261208-r3 at Mesa commit 2fef7cf)
      against Qualcomm 512.800.39 on your Z Fold 7, record all TU_DEBUG flags, and disable
      wrapper software BCn emulation.
  2.​ Wire isolated, persistent shader-cache directories per driver (20 minutes): Export
      MESA_SHADER_CACHE_DISABLE=false and
      MESA_SHADER_CACHE_DIR=<writable_app_dir>/turnip_cache for Turnip, and point
      DXVK/VKD3D state/pipeline caches to separate subdirectories per driver so interleaving
      runs never triggers a UUID cache wipe.
  3.​ Run 2 full unmeasured warm-up passes per driver before collecting data (45
      minutes): Traverse the entire test scene twice per driver and verify VKD3D/DXVK logs
      report zero new pipeline compilations; if first-run compilation stutter is a separate research
      question, run n = 5 full cache-wipe cold runs as an independent benchmark.
  4.​ Execute n = 8 to 10 interleaved cool-start replay runs per driver and compute
      log-HL + bootstrap 95% CIs (2–3 hours): Log vkCmdWriteTimestamp GPU frame times
      and Perfetto power/gpu_frequency on a deterministic replay/scene, collapse each run to
      its steady-state median M_j, and report \hat{R}_{\text{HL}} with exact Bauer (1972) rank
      CIs and 10,000-iteration run-level bootstrap CIs.
```

## 2c. The "+35 %" semaphore claim, crossover design and power

```text
Section c: Auditing the "+35%" Wine Semaphore-Recycling Claim,
Minimum Crossover Design, and Power Analysis
A single hot run on a handheld provides zero statistical evidence for a "+35%" software patch
because unmitigated mobile thermal drift, hysteretic governor stepping, and swapchain VSync
quantization routinely generate 22%–57% swings on identical code (arXiv:2603.23640, Mar 24,
2026 — older than 1 Nov 2026; Rancid, IEEE Access Aug 5, 2020 — older than 1 Nov 2026;
PhoneArena 2026) [measurement: flagship smartphones and Android boards, 2020–2026].
Moreover, binary-semaphore pool patches circulated in the 2026 Android Wine/DXVK
community (dxvk-binary-semaphores.patch / "BinSem") specifically worked around a
Turnip-KGSL timeline-semaphore wait bug that was fixed upstream in Mesa on October 8, 2026
(The412Banner/Nightlies PROGRESS_LOG.md, Dec 8, 2026) [primary: code/spec].

Findings

  ●​ How Thermal Drift, Hysteresis, and DVFS Confound Before/After Runs:
       1.​ Thermal Degradation and Binary Clock Cliffs: Controlled 20-iteration warm-start
           mobile GPU tests (arXiv:2603.23640 / alphaxiv.org, Mar 24, 2026 — older than 1
           Nov 2026) measured a sharp 38.4% single-step drop after 2 iterations on iPhone
           16 Pro (41.5% cumulative reduction) and ~22% continuous degradation plus an
           OS-enforced hard GPU frequency floor on Samsung Galaxy S24 Ultra (reported in
           the authors' companion consciousengines.com/research/llm-inference-at-the-edge
           benchmark write-up as an 80% binary cliff from ~900 MHz to 231 MHz after 5
           iterations) [measurement: iPhone 16 Pro & Samsung Galaxy S24 Ultra, N=20
           back-to-back GPU runs, Mar 2026]. Multi-device mobile benchmarks by Xiao et al.
           (arXiv:2410.03613v3/v5, rev. Feb 9, 2026 — older than 1 Nov 2026) likewise show
           10%–20% DVFS degradation within just 5 consecutive runs [measurement: COTS
           Qualcomm/MediaTek/HiSilicon/Apple phones, 5 runs, Feb 2026].
       2.​ Unmanaged Baseline Error Spikes to +35% and Hysteresis Rebounds: Almeida et
           al. (Rancid: Reliable Benchmarking on Android Platforms, IEEE Access Vol. 8, Aug
           5, 2020 — older than 1 Nov 2026, https://doi.org/10.1109/ACCESS.2020.3014533)
           demonstrated that unmanaged sequential Android runs yield skewed, multi-modal
           distributions whose systematic error spikes to 35% above baseline [measurement:
           heterogeneous Android devices, OpenCL & C/C++/Java, Aug 2020]. Sahin et al.
           (arXiv:1904.09814, Apr 2019 — older than 1 Nov 2026) similarly measured a
           31%–32% median FPS drop (35 FPS → 24 FPS) under commercial phone
           throttling [measurement: Nexus 6P commercial smartphone, mobile games, Apr
           2019]. Because mobile shell-temperature controllers use hysteresis (IAPGOŚ
           1/2026, early 2026 — older than 1 Nov 2026) [secondary: article/forum], pausing
           1–2 minutes to swap in a patched Wine DLL lets skin sensors cross a release
           threshold (e.g., jumping from 443 MHz back to 607 MHz on SM8750-AC, a 1.37x
           core and 1.35x bandwidth step in sm8750.dtsi), producing a spurious +35%
           speedup on unchanged GPU work—while running B second without cool-down
           penalizes B by the same margin [inference: yours].
       3.​ DVFS Load Masking and VSync Step Quantization: Below thermal saturation, the
           GPU governor scales clocks dynamically to keep frames at the display deadline
          (chrisbanes.me, Dec 4, 2026) [secondary: article/forum], while under VSync-locked
          presentation, shaving 1 ms near a deadline can flip frame holds from 3 refreshes
          (50.0 ms) or 2 refreshes (33.3 ms) to 1 refresh (16.7 ms) (droidplay-core#457, Nov
          2026) [[span_153](start_span)[span_153](end_span)measurement: Android
          emulator swapchain log, Nov 2026].
●​ Audit of Semaphore Recycling in Wine, DXVK, and Turnip-KGSL: Binary
   VkSemaphore objects cannot be reset on the CPU (Arm Community Blog — older than 1
   Nov 2026) [secondary: article/forum], and safe swapchain vkQueuePresentKHR /
   vkAcquireNextImageKHR recycling requires indexing semaphores per swapchain image
   (or NumSwapChainImages + 1) rather than per in-flight frame
   (KhronosGroup/Vulkan-Guide swapchain_semaphore_reuse.adoc, SDK 1.4.313+;
   UnrealEngine 5.8 commit 5c3a3626, 2026; ANGLE issue 42266319, 2023–2024 — older
   than 1 Nov 2026) [primary: code/spec]. In Android PC emulation,
   dxvk-binary-semaphores.patch ("BinSem", documented in
   The412Banner/Nightlies/blob/main/PROGRESS_LOG.md, Dec 8, 2026, and
   r/EmulationOnAndroid dxvk#4484, mid-2026 — older than 1 Nov 2026) recycled a pool of
   binary semaphores in dxvk_queue.h (DXVK_DISABLE_TIMELINE_SEMAPHORES=1) to
   avoid severe FPS regressions from emulated timeline semaphores on Turnip-KGSL
   [primary: code/spec]. However, PROGRESS_LOG.md confirms that Mesa commit
   e984ef29 (MR 44838, Oct 8, 2026 — older than 1 Nov 2026) fixed the underlying
   Turnip-KGSL wait bug, rendering BinSem redundant (and BinSem was dropped from
   DXVK 3.2/3.2.1 releases by Dec 8, 2026), while upstream Wine (wine-10.17, 10.20,
   11.12, and MR 9268, 2025–2026) standardized on cached D3DKMT sync fds and
   reserved timeline-semaphore submit arrays [primary: code/spec].
●​ Published Mobile Run-to-Run Coefficient of Variation (CV) Benchmarks:
      1.​ CV = 2.0%–2.2% (Cooled mobile GPU / quiet Android Macrobenchmark): 2.2%
          throughput CV over 20 runs on an actively cooled mobile RTX 4050
          (arXiv:2603.23640v1, Mar 24, 2026 — older than 1 Nov 2026) [measurement: RTX
          4050 laptop GPU on battery, 20 runs, Mar 2026] and ~2% typical between-iteration
          median frameDurationCpuMs CV on physical Android devices
          (AndroidMacroBenchmarkViewer, 2026) [secondary: article/forum].
      2.​ CV = 3.27%–4.58% (Controlled mobile frame-time stability): Steady-state UI
          rendering frame-time CoV (SynergyBoat, 2025 — older than 1 Nov 2026)
          [measurement: mobile 60/120 Hz scroll benchmark, 2025].
      3.​ CV < 10.0% (Run-averaged COTS smartphone ceiling & Macrobenchmark
          noise gate): Per-token smartphone latency exhibits <30% CV and drops <10% CV
          when averaged across 9–18 smartphone runs (IEEE Trans. Mobile Comput., Nov
          2026 — newer than 1 Nov 2026,
          https://www.computer.org/csdl/journal/tm/2026/11/11599643/2hXsUDNZmTe)
          [measurement: COTS ARM smartphones, llama.cpp DWI prototype, Nov 2026],
          matching the 10% maximum baseline CV threshold enforced by
          AndroidMacroBenchmarkViewer [secondary: article/forum].
      4.​ CV = 11.0%–25[span_197](start_span)[span_197](end_span).0% (Unpinned
          mobile tiler frame-time jitter even without thermal throttling): Across 25 runs of
          5 bloom shaders on a MediaTek Dimensity 8300 (Mali-G615) with Thermal Status:
          0, thermal headroom <1.0, and stable 37.8–38.0 °C battery temperature, Tarigan
          (ETASR, Aug 11, 2026 — older than 1 Nov 2026) measured 11%–25% CV driven
          purely by GPU command-queue jitter and OS background scheduling
            [measurement: MediaTek Dimensity 8300 Mali-G615, 25 runs, Thermal Status 0,
            Aug 2026]. (Unmanaged mobile/XR runs in arXiv:2502.15761v1, Feb 2025 — older
            than 1 Nov 2026, reached a 33%–40% CV instability exclusion threshold).

Minimum Crossover Design and Power Calculation (10% and 35% Differences)

To eliminate monotonic drift and hysteresis, use a Randomized Blocked AB/BA Crossover
Design:
   ●​ Interleaved Randomized Blocks (AB/BA): Partition 2m runs into m consecutive pairs
        (blocks). In each block r \in \{1, \dots, m\}, randomize execution order between AB and BA
        using balanced permuted blocks (so A runs first in m/2 blocks and B runs first in m/2
        blocks), canceling linear session or battery-state drift (chrisbanes.me, Dec 4, 2026)
        [secondary: article/forum].
   ●​ Mandatory Cool-Start Gate Before Every Individual Run: Before starting both the first
        and second run of every pair, require adb shell dumpsys thermalservice to report Thermal
        Status: 0 (THERMAL_STATUS_NONE, android.stackexchange.com / scribd.com — older
        than 1 Nov 2026) [secondary: article/forum] and adb shell dumpsys battery to report
        tem[span_154](start_span)[span_154](end_span)perature <= 300 (≤30.0 °C, per
        chrisbanes.me, Dec 4, 2026, or within +1.5 °C of room ambient with <0.5 °C change over
        60 s, tightening arXiv:2603.23640, Mar 2026 — older than 1 Nov 2026) [secondary:
        article/forum].
   ●​ Minimum m and Paired Effect-Size 95% CI: For each block r, record the paired log
        frame-time ratio d_r = \ln(M_{B,r} / M_{A,r}) on steady-state per-run median GPU frame
        times. Compute the one-sample Hodges-Lehmann estimator (the median of all
        m(m+1)/2 Walsh averages (d_r + d_s)/2 for 1 \le r \le s \le m), exponentiated to
        \hat{R}_{\text{paired}} = \exp(\hat{\theta}_{\text{HL}}), with an exact Wilcoxon
        Signed-Rank ≥95% CI and a 10,000-resample paired block-bootstrap 95% CI (Bauer
        1972; Kalibera & Jones 2020 — older than 1 Nov 2026) [primary: code/spec]. Because an
        exact two-sided Wilcoxon signed-rank test has minimum p-value 2^{1-m} (2^{-4} = 0.0625
        > 0.05 at m = 5; 2^{-5} = 0.03125 \le 0.05 at m = 6), m = 6 pairs (12 total runs) is the
        mathematical minimum for a non-parametric 95% paired CI, and m = 8 pairs (16 total
        runs, 96.09% exact coverage) is the recommended baseline design [inference: yours].
For power sizing on the log frame-time scale (\sigma_{\ln} = \sqrt{\ln(1 + \text{CV}^2)}), note that
a +10% throughput speedup corresponds to T_B/T_A = 1/1.10 = 0.9091 (|\delta_{\ln}| =
\ln(1.10) = 0.0953, vs. |\delta_{\ln}| = -\ln(0.90) = 0.1054 for a −10% frame-time cut), while a
+35% throughput speedup corresponds to T_B/T_A = 1/1.35 = 0.7407 (|\delta_{\ln}| = \ln(1.35)
= 0.3001, vs. |\delta_{\ln}| = -\ln(0.65) = 0.4308 for a −35% frame-time cut). Using exact
non-central t integration at two-sided α = 0.05 (df = 2n − 2 unpaired; df = m − 1 paired with
within-block variance \sigma_d^2 = 2(1 - \rho_{\text{block}})\sigma_{\ln}^2) scaled by Pitman's
\pi/3 \approx 1.0472 asymptotic relative efficiency (and floored at n \ge 4 for Mann-Whitney, m
\ge 6 for exact Wilcoxon signed-rank) yields [inference: yours]:
| Empirical Mobile CV Tier (Literature Anchor) | Log SD (\sigma_{\ln}) | Target Effect
(|\delta_{\ln}|) | Unpaired t (n/arm, 80% / 90% Power) | Unpaired Mann-Whitney (n/arm, 80%
Power) | Paired AB/BA (\rho=0 No Block Gain: m Pairs, t / WSR 80%) | Paired AB/BA (\rho=0.5
Drift Blocking: m Pairs, t / WSR 80%) | | :--- | :--- | :--- | :--- | :--- | :--- | :--- | | 2.2%
(arXiv:2603.23640v1 cooled GPU; Macrobenchmark ~2%) | 0.0220 | +35% speedup (0.3001)
+10% speedup (0.0953) | 2 / 2 3 / 3 | 4 (8 runs) 4 (8 runs) | 3 / 6 (12 runs) 4 / 6 (12 runs) | 3 / 6
(12 runs) 3 / 6 (12 runs) | | 5.0% (SynergyBoat 3.27%–4.58% controlled rendering) | 0.0500 |
+35% speedup (0.3001) +10% speedup (0.0953) −10% frame time (0.1054) | 2 / 3 6 / 7 5 / 6 |
4 (8 runs) 7 (14 runs) 6 (12 runs) | 3 / 6 (12 runs) 7 / 8 (16 runs) 6 / 7 (14 runs) | 3 / 6 (12 runs) 5
/ 6 (12 runs) 5 / 6 (12 runs) | | 10.0% (IEEE TMC Nov 2026 run-avg; Macrobenchmark gate) |
0.0998 | +35% speedup (0.3001) −35% frame time (0.4308) +10% speedup (0.0953) −10%
frame time (0.1054) | 4 / 4 3 / 3 19 / 25 16 / 20 | 5 (10 runs) 4 (8 runs) 20 (40 runs) 17 (34 runs) |
5 / 6 (12 runs) 4 / 6 (12 runs) 20 / 21 (42 runs) 17 / 18 (36 runs) | 4 / 6 (12 runs) 3 / 6 (12 runs)
11 / 12 (24 runs) 10 / 11 (22 runs) | | 15.0% (Tarigan ETASR Aug 2026 lower-mid jitter) | 0.1492 |
+35% speedup (0.3001) +10% speedup (0.0953) | 6 / 7 40 / 53 | 7 (14 runs) 42 (84 runs) | 7 / 8
(16 runs) 41 / 43 (86 runs) | 5 / 6 (12 runs) 22 / 24 (48 runs) | | 25.0% (Tarigan ETASR Aug 2026
upper jitter) | 0.2462 | +35% speedup (0.3001) −35% frame time (0.4308) +10% speedup
(0.0953) | 12 / 16 7 / 8 106 / 142 | 13 (26 runs) 8 (16 runs) 112 (224 runs) | 13 / 14 (28 runs) 8 /
9 (18 runs) 107 / 113 (226 runs) | 8 / 9 (18 runs) 5 / 6 (12 runs) 55 / 58 (116 runs) |

What I Could Not Verify

  ●​ Exact git commit, repository, and handheld device of the "+35%" Wine
     semaphore-recycling patch: Not found. I searched WineHQ GitLab (wine-10.11
     through wine-11.13, dlls/winevulkan/loader_thunks.c, include/wine/vulkan_driver.h, MR
     9268), ValveSoftware/Proton, The412Banner/Nightlies (PROGRESS_LOG.md and
     /releases), r/EmulationOnAndroid, Unreal Engine forums (5c3a3626), and ANGLE
     trackers (42266319). Without your patch diff, I cannot verify whether it was DXVK's retired
     BinSem pool, a winevulkan swapchain semaphore ring, or a wineserver/ntsync Win32
     sync patch.
  ●​ Empirical baseline run-to-run CV of your Wine/FEX container on Galaxy Z Fold 7:
     Not found because your existing audit consists of single-run point figures.

Recommended Actions

  1.​ Audit the semaphore patch diff against Mesa e984ef29 before running hardware
      tests (15 minutes): Check whether the patch is dxvk-binary-semaphores.patch
      (m_useTimeline / binary pool in dxvk_queue.h); if so, verify that your Turnip build is newer
      than October 8, 2026 (MR 44838), where the KGSL wait bug that BinSem worked around
      was already fixed.
  2.​ Measure a 5-run baseline CV gate on your Z Fold 7 (45 minutes): Execute 5 cool-start,
      warm-cache baseline runs on a deterministic scene; if between-run median GPU
      frame-time CV exceeds 10% (and aim for ≤5%), eliminate background processes, VSync
      quantization, or scene non-determinism before starting A/B runs.
  3.​ Run an m = 8-pair (16-run) randomized AB/BA cool-start crossover (2–3 hours):
      Execute 4 AB and 4 BA randomized blocks with mandatory pre-run cooling (Thermal
      Status: 0, battery ≤30.0 °C) and Perfetto power/gpu_frequency logging, reporting the
      paired Hodges-Lehmann ratio and exact 96.09% Wilcoxon signed-rank CI.
```

## 3. Worked example (synthetic numbers, labelled [illustration])

```text
3. Worked Example [illustration]
Disclaimer [illustration]: Every frame-time measurement in Section 3 is a synthetic value
constructed on realistic Adreno 830 (SM8750-AC) scales () solely to demonstrate the numerical
fitting and confidence-interval procedures. None of these frame times are real measurements
from your Galaxy Z Fold 7.

Part A [illustration]: Fitting T = a/f_{\text{core}} + b/f_{\text{mem}} + c
Across Six Throttled Steps
Suppose a paused DXVK scene on your Z Fold 7 is logged across 6 thermally stepped OPPs
(443, 525, 607, 734, 832, 967 MHz) because the thin 4.2 mm chassis stepped down from 1,200
MHz before stationary sampling completed [illustration]. Because 443 and 525 MHz share the
exact 6,074,218 kB/s (0.3919 GHz eq.) bandwidth plateau in sm8750.dtsi, core and memory
scaling decouple cleanly [primary: code/spec]:
Logged OPP              Coupled                    Synthetic Step-Median W-NNLS Fitted
f_{\text{core}} (GHz)   f_{\text{mem,eq}}          GPU Time \bar{T}_k      \hat{T}_k (ms)
                        (GHz)                      \pm \text{SE}_k (ms) [illustration]
                                                   [illustration]
0.443 (443 MHz)         0.3919 (6.07 GB/s)         41.10 ± 0.35 ms         41.05 ms [illustration]
                                                   [illustration]
0.525 (525 MHz)         0.3919 (6.07 GB/s)         37.55 ± 0.30 ms         37.56 ms [illustration]
                                                   [illustration]
0.607 (607 MHz)         0.5273 (8.17 GB/s)         30.80 ± 0.25 ms         30.81 ms [illustration]
                                                   [illustration]
0.734 (734 MHz)         0.8033 (12.45 GB/s)        23.85 ± 0.22 ms         23.80 ms [illustration]
                                                   [illustration]
0.832 (832 MHz)         1.0647 (16.50 GB/s)        20.20 ± 0.20 ms         20.25 ms [illustration]
                                                   [illustration]
0.967 (967 MHz)         1.2000 (18.60 GB/s)        17.95 ± 0.18 ms         17.91 ms [illustration]
                                                   [illustration]
Solving Weighted Non-Negative Least Squares with weights w_k = 1/\text{SE}_k and 10,000
parametric bootstrap resamples gives a_hat = 9.91 ms·GHz (95% CI [7.80, 12.08]), b_hat =
6.41 ms·GHz (95% CI [5.16, 7.66]), and c_hat = 2.32 ms (95% CI [0.90, 3.72]) [illustration].
Evaluating at peak turbo (f_{\text{core}} = f_{\text{mem,eq}} = 1.200\text{ GHz}) predicts T_1200
= 8.26 + 5.34 + 2.32 = 15.93 ms (95% CI [15.32, 16.53] ms)—representing 51.9%
compute-bound, 33.6% bandwidth-bound, and 14.6% fixed latency at 1,200 MHz (versus
54.5% / 39.9% / 5.7% at 443 MHz) [illustration]. By contrast, naive linear core scaling from 443
MHz (41.10 × 443 / 1200) predicts 15.17 ms, falling below the 95% confidence interval because
2.32 ms of intra-submission wait/barrier overhead never scaled with clock [illustration].

Part B [illustration]: Turnip vs. Qualcomm 512.800.39 (n = 8
Warm-Cache Cool-Start Runs per Driver)
Suppose you run n = 8 interleaved cool-start, warm-cache replay runs per driver on one
VKD3D-Proton scene [illustration]:
  ●​ Qualcomm 512.800.39 run medians (ms) [illustration]: [15.80, 16.10, 15.65, 16.35,
     15.90, 16.50, 15.75, 16.05] (median 15.98 ms, between-run CV = 1.86%).
  ●​ Mesa Turnip A8xx run medians (ms) [illustration]: [18.90, 19.45, 18.70, 19.85, 19.10,
     20.15, 18.85, 19.30] (median 19.20 ms, between-run CV = 2.64%).
Computing all 8 \times 8 = 64 sorted pairwise log differences D_{(1)} \le \dots \le D_{(64)} yields
Mann-Whitney U = 64.0 (exact two-sided p = 0.000155), Hodges-Lehmann ratio
\hat{R}_{\text{HL}} = \exp(\text{median}(D)) = \mathbf{1.202}, and Bauer's exact 95.01% CI from
order statistics [15, 50] of [1.176, 1.233] (matching the 10,000-resample run-level bootstrap
95% CI [1.176, 1.233]) [illustration]. You report: "Turnip is 1.20x slower than Qualcomm
512.800.39, 95% CI [1.18x, 1.23x]" [illustration]. Had Turnip instead been judged from one
cold-cache run where 950 frames took 19.1 ms and 50 PSO-compile frames spiked to 220.0
ms, true mean frame time would jump to 29.14 ms (1.82x slower than Qualcomm's warm 16.0
ms, reproducing a ~1.9x artifact), while naively averaging instantaneous per-frame FPS
(\frac{1}{1000}\sum 1000/T_i) would report 49.97 FPS instead of the true 34.31 FPS
(1000/29.14)—a +45.6% Jensen's inequality error [illustration].

Part C [illustration]: Randomized AB/BA Crossover for Wine
Semaphore Patch (m = 8 Pairs = 16 Runs)
Suppose Baseline Wine (A) and Patched Wine (B) are tested across m = 8 cool-start
randomized blocks (AB, BA, BA, AB, AB, BA, AB, BA), yielding run medians T_A = [22.40,
22.95, 22.70, 22.15, 22.60, 23.10, 22.35, 22.85] ms and T_B = [21.65, 21.85, 21.90, 21.40,
21.70, 22.05, 21.55, 21.80] ms [illustration]. Forming the 8 paired log ratios d_r =
\ln(T_{B,r}/T_{A,r}) and all 8 \times 9 / 2 = 36 sorted Walsh averages W_{(1)} \le \dots \le
W_{(36)}, the exact Wilcoxon signed-rank cutoffs [5, 32] (96.09% exact coverage) give
\hat{R}_{\text{paired}} = \mathbf{0.9601}, 96.09% CI [0.9543, 0.9654] (parametric log-paired t
95% CI [0.9553, 0.9653]) [illustration]. Inverted to throughput (1/R - 1), the patch produces a
+4.15% speedup (96.1% CI [+3.58%, +4.79%]), refuting the confounded "+35%" single-hot-run
claim in this synthetic scenario [illustration].
```

## 4. Checklist for any future A/B

```text
4. Checklist for Any Future A/B on the Galaxy Z Fold 7
  1.​ Lock physical posture and active display: Test exclusively unfolded (2184×1968 main
      OLED) on an open-air stand or exclusively folded (2520×1080 cover OLED), as folding
      alters both convective cooling area and pixel count
      (en.wikipedia.org/wiki/Samsung_Galaxy_Z_Fold_7, 2025–2026) [secondary:
      article/forum].
  2.​ Quiesce Android OS and charging heat: Enable Airplane Mode, fix manual display
      brightness and refresh rate, force-stop background apps (blog.p-y.wtf, 2024–2026 —
      older than 1 Nov 2026; chrisbanes.me, Dec 4, 2026), and hold battery charge ≥80% if
      USB-tethered so fast-charging PMIC dissipation does not add thermal drift
      (arXiv:2403.12844, Jul 25, 2024 — older than 1 Nov 2026) [measurement: COTS
      smartphones, Monsoon/thermal setup, Jul 2024].
  3.​ Record Samsung thermal/power profile and software SHAs: Log One UI performance
      mode (Standard vs. Light), Game Optimizing Service / Game Booster settings
      (gizmochina.com, Jun 12, 2025 — older than 1 Nov 2026), cmd power
      set-fixed-performance-mode-enabled state (developer.android.com, May 27, 2026 —
      older than 1 Nov 2026), and exact commit SHAs for Wine, FEXCore,
      DXVK/VKD3D-Proton, and Turnip or Qualcomm 512.800.39 [primary: code/spec].
  4.​ Disable wrapper BCn emulation and isolate per-driver shader caches: Turn off
      Winlator/wrapper software BCn emulation on Turnip (WindowsForum, Dec 6, 2026)
      [secondary: article/forum], set MESA_SHADER_CACHE_DISABLE=false and a
      dedicated writable MESA_SHADER_CACHE_DIR (docs.mesa3d.org/envvars.html &
      disk_cache_os.c, 2026), and separate DXVK/VKD3D cache folders per driver [primary:
      code/spec].
  5.​ Pre-warm pipeline caches (unless explicitly testing cold startup): Run ≥2 full
      unmeasured scene passes per configuration and verify zero new PSO compilation logs
      (vkd3d-proton#2918, 2026; Traini et al., 2023 — older than 1 Nov 2026) [primary:
      code/spec].
  6.​ Enforce the cool-start gate before every individual run: Require adb shell dumpsys
      thermalservice Thermal Status: 0 (android.stackexchange.com — older than 1 Nov 2026)
      and adb shell dumpsys batte[span_146](start_span)[span_146](end_span)ry temperature
      <= 300 (≤30.0 °C, chrisbanes.me, Dec 4, 2026) prior to launching both A and B in every
      pair [secondary: article/forum].
  7.​ Execute randomized AB/BA crossover blocks with Perfetto + GPU timestamps: Run
      m \ge 8 balanced randomized AB/BA pairs (16 runs; raise to m \ge 12 if CV ≈ 10% for
      10% targets) [inference: yours] while recording rootless Perfetto (power/gpu_frequency,
      power/gpu_work_period, RenderStages, android.power per Android 16 CDD §7.1.4.6 &
      wattson, 2026) and vkCmdWriteTimestamp (timestampPeriod = 52.0833 ns) on a
      deterministic GFXReconstruct trace or fixed camera path [primary: code/spec].
  8.​ Analyze per-run GPU frame-time medians (never FPS) and gate on CV ≤ 10%:
      Collapse each run to steady-state median and P95/P99 GPU ms, check baseline
      between-run CV ≤ 10% (AndroidMacroBenchmarkViewer, 2026) [secondary:
      article/forum], verify Perfetto clock logs for throttling anomalies, and report multiplicative
      log-Hodges-Lehmann + exact Wilcoxon/Bauer 95% CIs alongside 10,000-iteration
      run-level bootstrap CIs (Bauer 1972; Kalibera & Jones 2020 — older than 1 Nov 2026)
      [primary: code/spec].
```

## 5. Table of every source

```text
5. Table of Every Source
Source Description  URL, Commit Hash,        Date & Vintage (vs. 1 Label
                    File Path & Line, or     Nov 2026)
                    Paper
SM8750 GPU & GMU https://lkml.rescloud.iu. 2026-08-08 (Older than [primary: code/spec]
Device Tree Patch   edu/hypermail/linux/ker 1 Nov 2026)
                    nel/2608.1/00595.html
                    (arch/arm64/boot/dts/qc
                    om/sm8750.dtsi)
Qualcomm KGSL       https://github.com/qualc 2026-09 to 2026-12-06 [primary: code/spec]
Gen8 Open Source    omm-linux/kgsl           (Newer than 1 Nov
Repo                (gfx-kernel.le.0.0:      2026)
                    adreno.h,
                    adreno_gen8_gmu.c
                    @2583961,
                    adreno_gen8_hwsched
                    .c, merges
                    @81faf41..4eb5f8a)
AOSP Legacy KGSL https://android.googles 2016–2019 (Older than [primary: code/spec]
Power & TZ Governor ource.com/kernel/msm/ 1 Nov 2026)
                    +/android-7.1.0_r0.2/dri
Source Description    URL, Commit Hash,        Date & Vintage (vs. 1 Label
                      File Path & Line, or     Nov 2026)
                      Paper
                      vers/gpu/msm/kgsl_pwr
                      ctrl.c (&
                      kgsl_pwrscale.c,
                      governor_msm_adreno
                      _tz.c)
Upstream drm/msm https://lwn.net/Articles/1 2024-12 (Older than 1 [primary: code/spec]
GMU Bandwidth         000907/ (Neil            Nov 2026)
Patchset              Armstrong drm/msm:
                      adreno GMU bw_table)
Qualcomm Linux        https://docs.qualcomm. 2024-12-27 (Older than [primary: code/spec]
Graphics Architecture com/bundle/publicresou 1 Nov 2026)
Docs                  rce/topics/80-70017-19
Qualcomm Adreno       https://docs.qualcomm. 2025–2026 (Older than [primary: code/spec]
Best Practices Guide com/bundle/publicresou 1 Nov 2026)
                      rce/topics/80-78185-2/
                      mobile_best_practices.
                      html (&
                      pc_best_practices.html)
Android 16            https://source.android.c 2025–2026 (Android 16 [primary: code/spec]
Compatibility         om/docs/compatibility/1 Spec; pre-Nov 2026)
Definition (CDD)      6/android-16-cdd
                      (§7.1.4.6/H-1-3 &
                      H-1-4)
Android ADPF Fixed https:[span_78](start_s 2026-05-27 (Older than [primary: code/spec]
Performance Mode      pan)[span_78](end_spa 1 Nov 2026)
Docs                  n)//developer.android.c
                      om/games/optimize/ad
                      pf/fixed-performance-m
                      ode
Android Wattson &     https://source.android.c 2026 (Perfetto v54–v60 [primary: code/spec]
Perfetto Trace Config om/docs/core/power/wa docs)
Docs                  ttson/how-to-wattson &
                      https://perfetto.dev/doc
                      s/data-sources/gpu
                      (perfetto_config.proto)
Chris Banes           https://chrisbanes.me/p 2026-12-04 (Newer       [secondary:
Non-Root GPU Power osts/gpu-power-not-just than 1 Nov 2026)           article/forum]
& Clocks              -jank/
Android Performance https://androidperforma 2026-10 (Reviewed Oct [secondary:
Perfetto v58.3 Guide nce.com/en/2026/05/04 2026 — older than 1        article/forum]
                      /Android-Perfetto-16-G Nov 2026)
                      PU-Power-Counters/
Overdrive Issue #173 https://github.com/yash 2026 (Pre-Nov 2026       [measurement:
Non-Root KGSL         -srivastava/Overdrive-r firmware probe)         QCM6125
Source Description    URL, Commit Hash,      Date & Vintage (vs. 1   Label
                      File Path & Line, or   Nov 2026)
                      Paper
SELinux               elease/issues/173                              Ad[span_49](start_spa
                                                                     n)[span_49](end_span)
                                                                     reno 610, Android
                                                                     non-root UID 2000 adb
                                                                     probe]
ADB dumpsys           https://android.stackexc 2016–2025 (Older than [secondary:
Thermal, Battery &    hange.com/questions/2 1 Nov 2026)              article/forum]
SSRM                  46774,
                      https://stackoverflow.co
                      m/questions/38948397,
                      https://www.scribd.com/
                      document/894591627,
                      https://ccdcoe.org/uplo
                      ads/2021/03/Android-D
                      umpsys-Analysis-to-Ind
                      icate-Driver-Distraction.
                      pdf
Banners-Turnip A8xx https://github.com/The4 2026-11-05 to            [primary: code/spec]
Repo & Patch Scripts 12Banner/Banners-Tur 2026-12-08 (Newer
                      nip (@2fef7cf,            than 1 Nov 2026)
                      @42ebaf8, e984ef29,
                      d6007622, 901c006e,
                      patches/a8xx_gen8.pat
                      ch, one_gpu_gates.py,
                      a8xx_no_double_threa
                      dsize.py)
The412Banner          https://github.com/The4 2026-11-26 to          [primary: code/spec]
Nightlies & Progress 12Banner/Nightlies/blo 2026-12-08 (Newer
Log                   b/main/PROGRESS_L than 1 Nov 2026)
                      OG.md & /releases
                      (DXVK 3.2.1
                      @83247ae0, VKD3D
                      3.2, FEX 2612, BinSem
                      retirement)
Turnip tu_autotune.cc https://github.com/keks 2026-11 to 2026-12     [primary: code/spec]
Zero-Draw & Perf      2293/turnip-patches/rel (Newer than 1 Nov
                      eases                     2026)
                      (src/freedreno/vulkan/tu
                      _autotune.cc:1273,128
                      0,1328
                      @adb5358d556) &
                      https://github.com/Win
                      Native-Emu/Drivers/blo
                      b/main/patches/apply_p
Source Description    URL, Commit Hash,         Date & Vintage (vs. 1   Label
                      File Path & Line, or      Nov 2026)
                      Paper
                      erf_variant.py
Mesa                  https://sources.debian. 2025–2026 (Mesa           [primary: code/spec]
disk_cache_os.c &     org/data/main/m/mesa/ 25.1–26.1.6)
Env Vars Docs         26.1.6-1/src/util/disk_ca
                      che_os.c, disk_cache.c
                      (Mesa 25.1.0),
                      https://docs.mesa3d.or
                      g/envvars.html
DroidDeck-Mali &      https://github.com/jdmg 2026                      [primary: code/spec]
PanVK Android         28/DroidDeck-Mali &
Cache Notes           https://github.com/zenit
                      hblue-oss/panvk-kbase
                      -android/blob/main/wor
                      klogs/g615-dxvk/PROG
                      RESS.md
bylaws/libadrenotools https://github.com/byla 2026-11-30 (Synced        [primary: code/spec]
sphal Linker Hook     ws/libadrenotools/blob/ post-1 Nov 2026)
                      master/src/hook/hook_i
                      mpl.cpp (mirror synced
                      2026-11-30 at
                      git.ryujinx.app)
DroidDeck #1658       https://github.com/Droid 2026                     [primary: code/spec]
tu_pipeline.cc BO     -Deck/DroidDeck/issue
RCA                   s/1658
                      (tu6_load_state_size
                      KGSL BO stranding on
                      A7XX/A8XX)
FF13-LR Recomp        https://github.com/Laza 2026-11-08 to        [measurement: AYN
Driver & GMEM         er-YZY/ff13-lr-recomp/b 2026-11-20 (Newer    Thor Adreno 740 &
Benchmarks            lob/main/DECISIONS. than 1 Nov 2026)         Adreno 750, Turnip
                      md                                           Mesa 26.2–27.0 vs.
                                                                   QCOM v819.2, 60g
                                                                   bench]
COD4 Recomp Mobile https://github.com/yassi 2026-11-26 (Newer      [measurement: Galaxy
Pipeline Boot       nsolim/cod4-recomp/bl than 1 Nov 2026)         A35 Mali-G68 r38p1 &
Compile             ob/main/docs/android.                          Adreno 650/740, 1,064
                    md                                             pipelines]
DroidPlay-Core #457 https://github.com/enjoy 2026-11 (Newer than 1 [measurement: Android
Compile Spike       erofslop/droidplay-core/ Nov 2026)             Switch emulator on
Telemetry           issues/457                                     Adreno, Turnip
                                                                   26.3.0-R5, frames
                                                                   206–600]
WindowsForum        https://windowsforum.c 2026-12-06 (Newer       [secondary:
Turnip & RADV Audit om/news/mesa-turnip-a than 1 Nov 2026)         article/forum]
Source Description   URL, Commit Hash,         Date & Vintage (vs. 1 Label
                     File Path & Line, or      Nov 2026)
                     Paper
                     nd-radv-drivers-for-win
                     dows-games-on-androi
                     d-performance-claims-a
                     nd-risks.455624/latest
whitebelyash         https://github.com/wh[s 2024 to 2026-12 (Mixed [secondary:
AdrenoTools & Reddit pan_140](start_span)[s pre/post 1 Nov 2026) article/forum]
A830 Posts           pan_140](end_span)ite
                     belyash/AdrenoToolsDri
                     vers/releases &
                     r/EmulationOnAndroid
                     (1r3wyaf noflushall,
                     1qnltng 512.800.39,
                     1ts0q8w dxvk#4484,
                     1hg74io)
Igalia 5-Year Turnip https://blogs.igalia.com/ 2026-09-21 (Older than [secondary:
Retrospective        dpiliaiev/turnip-my-5y-r 1 Nov 2026)             article/forum]
                     etrospective/
VKD3D-Proton #2918 https://github.com/Hans 2026 (Older than 1 Nov [primary: code/spec]
Driver UUID Mismatch Kristian-Work/vkd3d-pr 2026)
                     oton/issues/2918
Vulkan Pipeline      https://zeux.io/2019/07/ 2019-07-17 to 2026      [secon[span_57](start_
Cache Headers &      17/serializing-pipeline-c (zeux.io older than 1  span)[span_57](end_sp
SCSKiller            ache/,                    Nov 2026)              an)dary: article/forum]
                     https://jadderson.com/b
                     log/VkPipelineCache/,
                     https://www.overclocker
                     s.com/forums/threads/h
                     ow-to-permanently-fix-s
                     hader-compilation-stutt
                     er-scskiller.809794/
Khronos Swapchain https://github.com/Khro 2025–2026                   [primary: code/spec]
Semaphore Reuse      nosGroup/Vulkan-Guid
Guide                e/blob/main/chapters/s
                     wapchain_semaphore_
                     reuse.adoc (Vulkan
                     SDK 1.4.313+)
Arm Blog, UE 5.8 &   https://developer.arm.c 2020–2026 (Arm &         [primary: code/spec]
ANGLE Semaphore om/community/arm-co ANGLE older than 1
Reuse                mmunity-blogs/b/mobile Nov 2026)
                     -graphics-and-gaming-
                     blog/posts/vulkan-timeli
                     ne-semaphores,
                     forums.unrealengine.co
                     m (5c3a3626),
Source Description URL, Commit Hash,          Date & Vintage (vs. 1 Label
                   File Path & Line, or       Nov 2026)
                   Paper
                   issues.angleproject.org/
                   issues/42266319
WineHQ GitLab      https://gitlab.winehq.org 2025–2026              [primary: code/spec]
Vulkan & Sync      /wine/wine
Releases           (loader_thunks.c,
                   vulkan_driver.h,
                   wine-10.17, 10.20,
                   11.12, MR 9268)
Chips and Cheese   ht[span_22](start_span) 2026-01-04 (Older than [secondary:
Sliced Adreno X2   [span_22](end_span)tp 1 Nov 2026)                article/forum]
Interview          s://old.chipsandcheese.
                   com/2026/01/04/diving-
                   into-qualcomms-upcom
                   ing-adreno-x2-gpu-with
                   -eric-demers/ (&
                   muckrack.com Sep 19,
                   2026)
Arm Mali Bandwidth https://support.arm.com Pre-2026 (Older than 1 [primary: code/spec]
& TBDR             /documentation/102540 Nov 2026)
Documentation      /0808/Analyzing-memor
                   y-bandwidth &
                   developer.arm.com
                   Mali Abstract Machine
                   Part 2
Apple Metal TBDR & https://developer.apple. 2025-02 to 2026-07-23 [measurement: Apple
M1–M4 Bandwidth    com/documentation/me (Older than 1 Nov           M1–M4 & A18 Pro,
Studies            tal/tailor-your-apps-for- 2026)                  STREAM/SGEMM/Met
                   apple-gpus-and-tile-bas                          al, 2025–2026]
                   ed-deferred-rendering,
                   https://arxiv.org/html/25
                   02.05317v1,
                   https://www.jdhodges.c
                   om/blog/macbook-neo-
                   benchmarks-analysis/,
                   https://flopper.io/docs/a
                   pple-silicon-explained
Adreno 19.2 MHz    https://github.com/intel/ 2020–2026 (Older than [primary: code/spec]
Timestamp Clock & external-mesa/blob/ma 1 Nov 2026)
VK Sample          ster/src/gallium/drivers/f
                   reedreno/a6xx/fd6_que
                   ry.c,
                   https://vkdb.niconiconi.
                   us/gpus/11 (& /23),
                   https://docs.vulkan.org/
Source Description    URL, Commit Hash,         Date & Vintage (vs. 1 Label
                      File Path & Line, or      Nov 2026)
                      Paper
                      samples/latest/samples
                      /api/hpp_timestamp_qu
                      eries/README.html
LunarG                https://vulkan.org/tools 2026                    [primary: code/spec]
GFXReconstruct &      &
DriverLab Notes       https://github.com/The4
                      12Banner/DriverLab/blo
                      b/main/PROGRESS_L
                      OG.md
Galaxy Z Fold 7 &     https://www.devicespec 2024-10 to 2026-12-05 [secondary:
SM8750 Specs &        ifications.com/en/model (Reviews Jul–Aug 2025 article/forum]
Reviews               /43b46434,                older; Fold 8 comp &
                      phonedb.net               pricing 2026)
                      (SM8750-AB),
                      Notebookcheck
                      (908507, 1093384),
                      PhoneArena (id7903),
                      Wikipedia, r/GalaxyFold
                      (1lwt73s),
                      gizmochina.com
IEEE TMC Nov 2026 https://www.computer.o 2026-11 (Newer than 1 [measurement: COTS
Smartphone Inference rg/csdl/journal/tm/2026/ Nov 2026)                ARM smartphones,
CV                    11/11599643/2hXsUDN                              llama.cpp DWI
                      ZmTe                                             prototype, 9–18 runs]
Tarigan (2026) Mobile https://doi.org/10.48084 2026-08-11 (Older than [measurement:
TBDR Bloom & CV       /etasr.19101 (ETASR 1 Nov 2026)                  MediaTek Dimensity
Study                 Vol. 16 No. 4, pp.                               8300 Mali-G615,
                      37793–37799)                                     Android NDK, 25 runs
                                                                       at Thermal Status 0]
Edge Thermal Plateau https://arxiv.org/html/26 2026-03-24 (Older than [measurement: iPhone
Study & Lab Blog      03.23640v1                1 Nov 2026)            16 Pro, Galaxy S24
                      (a[span_63](start_span                           Ultra, RTX 4050,
                      )[span_63](end_span)[s                           Hailo-10H, N=20 runs]
                      pan_65](start_span)[sp
                      an_65](end_span)lphax
                      iv.org/abs/2603.23640)
                      &
                      https://consciousengine
                      s.com/research/llm-infe
                      rence-at-the-edge
MELTing Point &       https://arxiv.org/abs/24 2024-07-25 to           [measurement: COTS
COTS Mobile LLM       03.12844 (ACM             2026-02-09 (Older than smartphones & XR
DVFS Studies          MobiCom 2024) &           1 Nov 2026)            devices, sustained
                      https://arxiv.org/html/24                        inference]
Source Description  URL, Commit Hash,          Date & Vintage (vs. 1 Label
                    File Path & Line, or       Nov 2026)
                    Paper
                    10.03613v5 (v3 Sep
                    2025, v5 Feb 9, 2026)
                    &
                    https://arxiv.org/html/25
                    02.15761v1
Rancid & Smartphone https://doi.org/10.1109/ 2019-04 to 2026 (Older [measurement: Android
Thermal Throttling  ACCESS.2020.301453 than 1 Nov 2026)               boards & commercial
Papers              3 (Rancid),                                       smartphones,
                    https://arxiv.org/pdf/190                         OpenCL/games]
                    4.09814 (Nexus 6P),
                    https://ph.pollub.pl/inde
                    x.php/iapgos/en/article/
                    download/8086/5387/4
                    1889 (IAPGOŚ 1/2026)
GPU Frame-Time &    https://arxiv.org/html/20 2020-03 to 2024-08      [primary: code/spec]
Power Modeling      03.11740v1 (Gupta et (Older than 1 Nov
Literature          al.) &                     2026)
                    https://arxiv.org/abs/24
                    08.04886 (Dash et al.
                    APGPM)
Android             https://github.com/sudhi 2024 to 2026             [secondary:
Macrobenchmark & UI 001/AndroidMacroBenc (SynergyBoat 2025            article/forum]
CoV Guides          hmarkViewer,               older than 1 Nov 2026)
                    https://blog.p-y.wtf/stati
                    stically-rigorous-androi
                    d-macrobenchmarks,
                    https://www.synergyboa
                    t.com/blog/flutter-vs-rea
                    ct-native-vs-native-perf
                    ormance-benchmark-2
                    025
Rigorous            Kalibera & Jones           1972 to 2023 (Older    [primary: code/spec]
Benchmarking &      (ISMM 2013 &               than 1 Nov 2026)
Rank-CI Statistics  https://arxiv.org/abs/20
                    07.10899), Traini et al.
                    (Empir. Softw. Eng.
                    2023), Bauer (JASA
                    1972 via stat.ethz.ch
                    wilcox.test),
                    Pharmaceut. Statist.
                    9:162–167 (2010),
                    https://pmc.ncbi.nlm.nih
                    .gov/articles/PMC6377
                    068/
6. List of Assumptions Made
  1.​ SM8750-AC Speed-Bin Mapping (0x01): I assumed your Galaxy Z Fold 7 ("Snapdragon
      8 Elite for Galaxy", 1,200 MHz peak GPU clock) maps to the 0x01 opp-supported-hw
      bitmask in upstream sm8750.dtsi because 0x01 is the specific bitmask assigned to the
      1,200 MHz OPP in that table and enables 15 OPPs from 160 to 1,200 MHz whose
      443-to-1,200 MHz core (2.709x) and bandwidth-vote (3.062x) ratios match your prompt.
  2.​ First-Order Additive Decomposition (T = a/f_{\text{core}} + b/f_{\text{mem}} + c):
      Because Adreno 830 overlaps wave ALU execution with memory fetches
      (old.chipsandcheese.com, Jan 4, 2026), exact frame time theoretically lies between
      \max(T_{\text{core}}, T_{\text{mem}}) + c and T_{\text{core}} + T_{\text{mem}} + c. Over a
      multi-pass frame where individual passes are predominantly compute-stalled or
      memory-stalled and tu_autotune decisions (GMEM vs. sysmem) remain fixed across
      clock steps, the additive three-term model is assumed as a tractable first-order local
      response surface.
  3.​ Proportionality of opp-peak-kBps to Effective GPU Memory Bandwidth Under
      Stationary CPU Load: In Section a, f_{\text{mem,eq}} is assumed proportional to each
      OPP's opp-peak-kBps interconnect vote while rendering a GPU-bound (>95% busy)
      frozen scene with stationary CPU load, assuming CPU/display interconnect votes and
      internal GMU AB quantization do not independently override DDR clocks mid-step.
  4.​ Log-Normal Multiplicative Scale-Shift Error Structure in Power Calculations: In
      Section c, between-run medians M_j from independent cool-start runs are assumed
      approximately log-normally distributed (\sigma_{\ln} = \sqrt{\ln(1 + \text{CV}^2)}) with
      homogeneous log variance across A and B, supporting log-scale location-shift
      equivalence (\exp(\hat{\theta}_{\text{HL}})) and Pitman's \pi/3 rank-test efficiency
      adjustment.
  5.​ Zero Fabricated Device Measurements: No empirical measurements were invented for
      your phone; all worked-example numbers in Section 3 are explicitly marked [illustration],
      and all architectural share estimates in Section a are marked [inference: yours].
```

## Works cited

```text
Works cited

1. Fold 7 definitely NOT a gaming phone. Heavy throttling, and ... - Reddit,
https://www.reddit.com/r/GalaxyFold/comments/1lwt73s/fold_7_definitely_not_a_gaming_phone
_heavy/ 2. Samsung Galaxy Z Fold 8 Ultra vs Galaxy Z Fold 7 - PhoneArena,
https://www.phonearena.com/reviews/samsung-galaxy-z-fold-8-vs-galaxy-z-fold-7_id7903 3.
Samsung Galaxy Z Fold7 - Specifications - DeviceSpecifications,
https://www.devicespecifications.com/en/model/43b46434 4. [PATCH 3/6] arm64: dts: qcom:
sm8750: Add GPU and GMU nodes,
https://lkml.rescloud.iu.edu/hypermail/linux/kernel/2608.1/00595.html 5. Releases ·
whitebelyash/AdrenoToolsDrivers - GitHub,
https://github.com/whitebelyash/AdrenoToolsDrivers/releases 6. vkd3d-proton.cache always
reports "driver version mismatch" with,
https://github.com/HansKristian-Work/vkd3d-proton/issues/2918 7. Robust pipeline cache
serialization - zeux.io, https://zeux.io/2019/07/17/serializing-pipeline-cache/ 8.
libadrenotools/src/hook/hook_impl.cpp at master - bylaws - GitHub,
https://github.com/bylaws/libadrenotools/blob/master/src/hook/hook_impl.cpp 9.
Kenji-NX/libadrenotools: A library for applying rootless Adreno GPU,
https://git.ryujinx.app/Kenji-NX/libadrenotools 10. Environment Variables - The Mesa 3D
Graphics Library, https://docs.mesa3d.org/envvars.html 11. Performance: Frame-time spikes,
shader compilation stutters, texture, https://github.com/enjoyerofslop/droidplay-core/issues/457
12. (PDF) Rancid: Reliable Benchmarking on Android Platforms,
https://www.researchgate.net/publication/343456709_Rancid_Reliable_Benchmarking_on_Andr
oid_Platforms 13. LLM Inference at the Edge: Mobile, NPU & GPU Benchmarks,
https://consciousengines.com/research/llm-inference-at-the-edge 14. Releases ·
The412Banner/Nightlies - GitHub, https://github.com/The412Banner/Nightlies/releases 15.
Nightlies/PROGRESS_LOG.md at main - GitHub,
https://github.com/The412Banner/Nightlies/blob/main/PROGRESS_LOG.md 16. Android 16
Compatibility Definition, https://source.android.com/docs/compatibility/16/android-16-cdd 17.
Measuring GPU power, not just jank - Chris Banes,
https://chrisbanes.me/posts/gpu-power-not-just-jank/ 18. Timestamp queries with Vulkan-Hpp,
https://docs.vulkan.org/samples/latest/samples/api/hpp_timestamp_queries/README.html 19.
Qualcomm Snapdragon 8 Elite (Gen 4): specs and benchmarks,
https://nanoreview.net/en/soc/qualcomm-snapdragon-8-gen-4 20. Qualcomm Snapdragon 8
Elite SM8750-AB (Sun) | Processor Specs,
https://phonedb.net/index.php?m=processor&id=999&c=qualcomm_snapdragon_8_elite_sm875
0-ab__sun 21. drm/msm: adreno: add support for DDR bandwidth scaling via GMU,
https://lwn.net/Articles/1000907/ 22. drivers/gpu/msm/kgsl_pwrctrl.c - kernel/msm - Git at
Google,
https://android.googlesource.com/kernel/msm/+/android-7.1.0_r0.2/drivers/gpu/msm/kgsl_pwrctr
l.c 23. 高通平台GPU动态调频DCVS . 篇2 . Framework & Procedure 原创,
https://blog.csdn.net/memory01/article/details/97273453 24. adreno.h - qualcomm-linux/kgsl -
GitHub, https://github.com/qualcomm-linux/kgsl/blob/gfx-kernel.le.0.0/adreno.h 25.
kgsl/adreno_gen8_gmu.c at gfx-kernel.le.0.0 - GitHub,
https://github.com/qualcomm-linux/kgsl/blob/gfx-kernel.le.0.0/adreno_gen8_gmu.c 26. Activity ·
qualcomm-linux/kgsl - GitHub,
https://github.com/qualcomm-linux/kgsl/activity?ref=gfx-kernel.le.0.0 27. Where can I find
architectural details of the Adreno 830 GPU? - Reddit,
https://www.reddit.com/r/EmulationOnAndroid/comments/1hg74io/where_can_i_find_architectur
al_details_of_the/ 28. Banners-Turnip/patches/a8xx_gen8.patch at A8xx - GitHub,
https://github.com/The412Banner/Banners-Turnip/blob/A8xx/patches/a8xx_gen8.patch 29.
Diving into Qualcomm's Upcoming Adreno X2 GPU with Eric Demers,
https://old.chipsandcheese.com/2026/01/04/diving-into-qualcomms-upcoming-adreno-x2-gpu-wi
th-eric-demers/ 30. ff13-lr-recomp/DECISIONS.md at main - GitHub,
https://github.com/Lazaer-YZY/ff13-lr-recomp/blob/main/DECISIONS.md 31.
Banners-Turnip/patches/one/one_gpu_gates.py at A8xx - GitHub,
https://github.com/The412Banner/Banners-Turnip/blob/A8xx/patches/one/one_gpu_gates.py 32.
Nee Mesa Turnip Update! Mesa Turnip v26.1.0 - Reddit,
https://www.reddit.com/r/EmulationOnAndroid/comments/1r3wyaf/nee_mesa_turnip_update_me
sa_turnip_v2610/ 33. Adreno GPU on PC: Best Practices - Game Developer Guide,
https://docs.qualcomm.com/nav/home/pc_best_practices.html?product=1601111740035277 34.
Mali memory bandwidth - Arm support,
https://support.arm.com/documentation/102540/0808/Analyzing-memory-bandwidth 35. The
Mali GPU: An Abstract Machine, Part 2 - Tile-based Rendering,
https://developer.arm.com/community/arm-community-blogs/b/mobile-graphics-and-gaming-blog
/posts/the-mali-gpu-an-abstract-machine-part-2---tile-based-rendering 36. Bloom
Post-Processing Methods on a Mobile Tile-Based GPU,
https://etasr.com/index.php/ETASR/article/download/19101/6940/98649 37. (PDF) Bloom
Post-Processing Methods on a Mobile Tile-Based GPU,
https://www.researchgate.net/publication/412178312_Bloom_Post-Processing_Methods_on_a_
Mobile_Tile-Based_GPU_A_Comparative_Performance_and_Thermal_Study 38. Evaluating the
Apple Silicon M-Series SoCs for HPC Performance, https://arxiv.org/html/2502.05317v1 39.
Tailor your apps for Apple GPUs and tile-based deferred rendering,
https://developer.apple.com/documentation/metal/tailor-your-apps-for-apple-gpus-and-tile-based
-deferred-rendering 40. Apple Silicon GPU Architecture Explained | Complete Guide,
https://flopper.io/docs/apple-silicon-explained 41. MacBook Neo Benchmarks: A18 Pro CPU vs
M1 and M4 - J.D. Hodges, https://www.jdhodges.com/blog/macbook-neo-benchmarks-analysis/
42. external-mesa/src/gallium/drivers/freedreno/a6xx/fd6_query.c at,
https://github.com/intel/external-mesa/blob/master/src/gallium/drivers/freedreno/a6xx/fd6_query.
c 43. Microsoft Direct3D12 (Qualcomm(R) Adreno(TM) X1-85 GPU) — vkdb,
https://vkdb.niconiconi.us/gpus/23 44. Turnip Adreno (TM) 650 — vkdb,
https://vkdb.niconiconi.us/gpus/11 45. An Online Learning Methodology for Performance
Modeling ... - arXiv, https://arxiv.org/html/2003.11740v1 46. Android Dumpsys Analysis to
Indicate Driver Distraction,
https://ccdcoe.org/uploads/2021/03/Android-Dumpsys-Analysis-to-Indicate-Driver-Distraction.pdf
47. Chips and Cheese - Muck Rack, https://muckrack.com/media-outlet/chipsandcheese 48.
Automated PMC-based Power Modeling Methodology for Modern,
https://arxiv.org/abs/2408.04886 49. Turnip's evolution over the years, supporting flat-screen
and VR, https://blogs.igalia.com/dpiliaiev/turnip-my-5y-retrospective/ 50. Performance UI reports
a fabricated constant GPU load (92.3%) on,
https://github.com/yash-srivastava/Overdrive-release/issues/173 51. Android Perfetto Series 16:
GPU, Power Counters, and Hardware,
https://androidperformance.com/en/2026/05/04/Android-Perfetto-16-GPU-Power-Counters/ 52.
protos/perfetto/config/perfetto_config.proto - platform/external/perfetto,
https://android.googlesource.com/platform/external/perfetto/+/HEAD/protos/perfetto/config/perfe
tto_config.proto 53. perfetto高阶使用：新增数据源 - 稀土掘金,
https://juejin.cn/post/7207063000145838136 54. Fixed Performance Mode | Android game
development, https://developer.android.com/games/optimize/adpf/fixed-performance-mode 55.
Qualcomm Adreno 830 - Benchmarks and Specs - Notebookcheck,
https://www.notebookcheck.net/Qualcomm-Adreno-830-Benchmarks-and-Specs.908507.0.html
56. Mesa Turnip and RADV Drivers for Windows Games on Android,
https://windowsforum.com/news/mesa-turnip-and-radv-drivers-for-windows-games-on-android-p
erformance-claims-and-risks.455624/latest 57. (PDF) Rigorous Benchmarking in Reasonable
Time - ResearchGate,
https://www.researchgate.net/publication/257193308_Rigorous_Benchmarking_in_Reasonable_
Time 58. Benchmark Precision and Random Initial State,
https://www.cs.kent.ac.uk/pubs/2005/3143/content.pdf 59. Android MacroBenchmark Viewer is
an open-source tool ... - GitHub, https://github.com/sudhi001/AndroidMacroBenchmarkViewer
60. Flutter vs React Native vs Native: 2025 Performance Benchmark,
https://www.synergyboat.com/blog/flutter-vs-react-native-vs-native-performance-benchmark-202
5 61. Confidence Intervals of the Mann-Whitney Parameter that are ... - PMC,
https://pmc.ncbi.nlm.nih.gov/articles/PMC6377068/ 62. (PDF) A note on the Hodges–Lehmann
estimator - ResearchGate,
https://www.researchgate.net/publication/26778525_A_note_on_the_Hodges-Lehmann_estimat
or 63. Wilcoxon Rank Sum and Signed Rank Tests - R,
https://stat.ethz.ch/R-manual/R-patched/library/stats//help/wilcox.test.html 64. Wilcoxon Rank
Sum and Signed Rank Tests,
https://docs.tibco.com/pub/enterprise-runtime-for-R/6.0.0/doc/html/Language_Reference/stats/w
ilcox.test.html 65. Towards effective assessment of steady state performance in Java,
https://ricerca.univaq.it/bitstream/11697/195687/1/s10664-022-10247-x-1.pdf 66. [2007.10899]
Quantifying Performance Changes with Effect Size, https://arxiv.org/abs/2007.10899 67. LLM
Inference at the Edge: Mobile, NPU, and GPU ... - arXiv, https://arxiv.org/html/2603.23640v1 68.
Zelda echos of wisdom graphical glitch. Adreno 830 - Reddit,
https://www.reddit.com/r/EmulationOnAndroid/comments/1qnltng/zelda_echos_of_wisdom_grap
hical_glitch_adreno_830/ 69. Speeding up Tempest by Pipeline Caching - Gabriel Jadderson,
https://jadderson.com/blog/VkPipelineCache/ 70. DroidDeck Mali brings the SteamOS
experience to Android - GitHub, https://github.com/jdmg28/DroidDeck-Mali 71.
panvk-kbase-android/worklogs/g615-dxvk/PROGRESS.md at main,
https://github.com/zenithblue-oss/panvk-kbase-android/blob/main/worklogs/g615-dxvk/PROGR
ESS.md 72. How to Permanently Fix Shader Compilation Stutter, SCSKiller,
https://www.overclockers.com/forums/threads/how-to-permanently-fix-shader-compilation-stutter
-scskiller.809794/ 73. cod4-recomp/docs/android.md at main - GitHub,
https://github.com/yassinsolim/cod4-recomp/blob/main/docs/android.md 74. Detroit: Become
Human: Black screen / crash after bypassing GPU,
https://github.com/Droid-Deck/DroidDeck/issues/1658 75. The412Banner/Banners-Turnip
v27.0.0-20261207-r4 on GitHub,
https://newreleases.io/project/github/The412Banner/Banners-Turnip/release/v27.0.0-20261207-r
4 76. Tools | Vulkan | Cross platform 3D Graphics, https://vulkan.org/tools 77. Overview -
Qualcomm Linux Graphics Technology Guide,
https://docs.qualcomm.com/bundle/publicresource/topics/80-70017-19 78.
DriverLab/PROGRESS_LOG.md at main - The412Banner - GitHub,
https://github.com/The412Banner/DriverLab/blob/main/PROGRESS_LOG.md 79. Performance
Study on COTS Mobile Devices - arXiv, https://arxiv.org/html/2410.03613v5 80. Power and
Thermal Analysis of Commercial Mobile Platforms - arXiv, https://arxiv.org/pdf/1904.09814 81.
Smartphone shell temperature controller automatic tuning method,
https://ph.pollub.pl/index.php/iapgos/en/article/download/8086/5387/41889 82. Timeline
Semaphores - Arm Developer,
https://developer.arm.com/community/arm-community-blogs/b/mobile-graphics-and-gaming-blog
/posts/vulkan-timeline-semaphores 83.
Vulkan-Guide/chapters/swapchain_semaphore_reuse.adoc at main,
https://github.com/KhronosGroup/Vulkan-Guide/blob/main/chapters/swapchain_semaphore_reu
se.adoc 84. Vulkan: Rework present semaphore recycling [42266319] - ANGLE,
https://issues.angleproject.org/issues/42266319 85. DXVK 2.7.1 Patch with fix for the FPS
regression on Turnip (Timeline,
https://www.reddit.com/r/EmulationOnAndroid/comments/1ts0q8w/dxvk_271_patch_with_fix_for
_the_fps_regression_on/ 86. Question on improvement of every new update for pc emulation?,
https://www.reddit.com/r/EmulationOnAndroid/comments/1terkpq/question_on_improvement_of
_every_new_update_for/ 87. [PATCH 0/6] MR9268: win32u: Implement keyed mutex acquire,
https://list.winehq.org/hyperkitty/list/wine-gitlab@list.winehq.org/thread/5IKJEKRY65WOX363VZ
6TNTLVT2RKNCD3/ 88. Wine 11.12 - GitLab,
https://gitlab.winehq.org/wine/wine/-/releases/wine-11.12 89. Wine 10.17 - GitLab,
https://gitlab.winehq.org/wine/wine/-/releases/wine-10.17 90. Wine 10.20 - GitLab,
https://gitlab.winehq.org/wine/wine/-/releases/wine-10.20 91. [PATCH 5/6] win32u: Reserve an
array of timeline semaphore,
https://list.winehq.org/hyperkitty/list/wine-gitlab@list.winehq.org/message/BZ4A2I6YBRHSPBW
3IAKJFWUGUAGDCUYH/ 92. DWI: Efficient On-Device LLM Decoding Through Dynamic
Width, https://www.computer.org/csdl/journal/tm/2026/11/11599643/2hXsUDNZmTe 93.
Performance Evaluation of Locally Executing LLMs on XR Devices,
https://arxiv.org/html/2502.15761v1 94. How do I get the temperature of my phone via ADB?,
https://android.stackexchange.com/questions/246774/how-do-i-get-the-temperature-of-my-phon
e-via-adb 95. Manage Android Thermal Status Commands | PDF - Scribd,
https://www.scribd.com/document/894591627/thermal-service-command 96. How to find CPU
temperature on any android with adb command,
https://stackoverflow.com/questions/38948397/how-to-find-cpu-temperature-on-any-android-with
-adb-command 97. dlls/winevulkan/loader_thunks.c · master - GitLab,
https://gitlab.winehq.org/wine/wine/-/blob/master/dlls/winevulkan/loader_thunks.c?ref_type=hea
ds 98. Statistically Rigorous Android Macrobenchmarks - PY's blog,
https://blog.p-y.wtf/statistically-rigorous-android-macrobenchmarks 99. Samsung Galaxy Z Fold
7 - Wikipedia, https://en.wikipedia.org/wiki/Samsung_Galaxy_Z_Fold_7 100. Samsung Galaxy Z
Fold 7 Full Specifications - PhoneArena,
https://www.phonearena.com/phones/Samsung-Galaxy-Z-Fold-7_id12645 101. Are your folds
actually running this hot? Testing thermal throttling,
https://www.reddit.com/r/GalaxyFold/comments/1vtqytk/are_your_folds_actually_running_this_h
ot_testing/ 102. Mobile Evaluation of Language Transformers - MELTing point - arXiv,
https://arxiv.org/pdf/2403.12844? 103. Page 573 – Gizmochina,
https://www.gizmochina.com/page/573/?attachment_id=hwodklhsydemukpg

```
