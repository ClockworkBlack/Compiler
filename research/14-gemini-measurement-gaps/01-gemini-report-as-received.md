# Report 14, part 01 (Gemini): the measurement-gaps report as received

> **Raw, unchecked Gemini output.** Do not act on it. Each finding is checked in [02-verification.md](02-verification.md), and the checked statements are in [claims-ledger.md](claims-ledger.md). Where this file and the check disagree, the check is right; where either disagrees with [STATE.md](../STATE.md) or the phone's own logs, those win.

Source: "Gemini Carbon 4 High Deep Research", pasted by the owner into a Claude session on 4 December 2026. It answers the four expert-depth gaps of the [3 Dec audit](../../audit/2026-12-03/README.md) ("Expert depth: how far from the top 1%"): error bars, the CPU side of the heat budget, three unused tools, and platform and licence rules.

Changes from the paste, made for retrieval only:
- The paste's tables had lost their line breaks. Each finding is now its own section (`## E1` …), with its Finding, Source, Applies to and Confidence cells as fields.
- The wording, numbers, file paths and code are unchanged, including the errors that the check finds.
- Code and the Perfetto config are in code blocks.

Gemini's own confidence words (Documented, Inferred, Reported, Verified in source) are not the project's labels. For this file, the project label of every finding is **[report]**.

---

## Part E: error bars

### E1. Uncertainty statements and minimum repeats

- **Finding:** For comparing ratios of two means from independent, thermally limited runs:
  - Methods: While Fieller's theorem provides exact confidence intervals for normally distributed ratios, it can produce unbounded intervals if the denominator isn't significantly distinct from zero. Log-ratio t-intervals (based on the t-distribution of ln(Mean_A / Mean_B)) or non-parametric bootstrapping (e.g., BCa) are preferred for positively skewed timing/fps data.
  - Formulas: Log-ratio: `exp( (ln(M_A) - ln(M_B)) ± t_{df, 1-α/2} * sqrt( (s_A^2 / (n_A * M_A^2)) + (s_B^2 / (n_B * M_B^2)) ) )`, where df is approximated via Welch-Satterthwaite on log values.
  - Minimum Repeats: Minimum n ≥ 3 independent runs per arm to calculate standard deviation and achieve a finite t-value (df ≥ 2), though n ≥ 5–6 is required for stable nonparametric bootstrapping.
  - Constant Conditions: Must control initial chassis temperature (e.g., ambient equilibrium), battery state of charge (>20%, not actively fast charging to decouple charger heat), active background processes, and identical game save/angle.
  - With n = 1: Standard error is undefined; no valid statistical confidence interval can be constructed. Observed ratios are purely descriptive anecdotal points; no error bars or statistical significance can be asserted.
- **Source:** Statistical methods in mobile benchmarking
- **Applies to:** Our Fold 7 & other devices
- **Confidence:** Documented
- **Project label:** [report] (raw Gemini; the check is in [02-verification.md](02-verification.md))

### E2. Modeling GPU time against clock

- **Finding:** Simply scaling linearly by core clock (`Time_new = Time_old * (F_old / F_new)`) ignores that the memory-bus vote scales faster (3.06×) than the core clock (2.71×).
  - Model Structure: Should be modeled as an additive execution latency: `T_gpu(f_core, f_mem) = T_const + (C_compute / f_core) + (D_mem / f_mem)`, where T_const represents fixed latencies (e.g., driver CPU overhead, unscalable sync waits), C_compute is shader cycles, and D_mem is memory bandwidth demand.
  - Fitting & Drift: Fitting this with few clock levels leads to overfitting and collinearity. Thermal drift introduces correlated non-stationarity across frames (clock drops mid-run as temp rises), violating OLS independence assumptions. Use non-linear mixed-effects or isolate "quasi-steady-state" plateaus binned by temperature/clock.
  - Per-Frame Logging: Must log frame number, active power/gpu_frequency, GPU active cycles/ms (via dumpsys gpu or Perfetto GPU counters if available), thermal status/temp, and bus frequency (if exposed).
  - Reading Fold 7 Table without Root: Cannot directly read kernel device tree binaries or proprietary memory-vote nodes without root if SELinux blocks /sys. Workaround: run Perfetto tracing capturing power/gpu_frequency alongside ftrace/clk_set_rate or power/bw_hwmon (if readable by shell) during a controlled sweep (e.g., heavy workload stepping down through thermal states).
- **Source:** Qualcomm Adreno architecture profiling
- **Applies to:** Our Fold 7
- **Confidence:** Inferred
- **Project label:** [report] (raw Gemini; the check is in [02-verification.md](02-verification.md))

### E3. Pooling disparate pairs

- **Finding:** Ratios measured across different devices (Odin 3 vs POCO F7 Ultra), runners (Banana Native vs Swap2-Native), and driver pairs (512 vs 891 vs R3 vs V39) cannot be statically pooled into a single population parameter without violating homogeneity assumptions. Active thermal envelopes, display resolutions, and cooling hardware introduce systematic confounding bias. If pooling is attempted for exploration, a Random-Effects Meta-Analysis model is required, which will likely yield an extremely wide prediction interval reflecting high I^2 heterogeneity.
  - Public Repeat Datasets: For Adreno 830 and Adreno 750 comparisons running Turnip vs Qualcomm proprietary drivers in Switch/Windows emulation contexts: not found. Public benchmarks rely heavily on single-run YouTube showcases and Telegram screenshots without variance or n > 1 reporting.
- **Source:** Community testing logs
- **Applies to:** Adreno 830 / 750 devices
- **Confidence:** Reported
- **Project label:** [report] (raw Gemini; the check is in [02-verification.md](02-verification.md))

### E4. Run-to-run coefficient of variation

- **Finding:**
  - 3DMark: UL Solutions documents that in sustained Stress Tests (e.g., Wild Life Extreme Stress Test, 20 loops), passively cooled phones routinely display massive frame drops due to throttling (stability scores often 40%–70%), meaning variance within runs is extreme. For short single benchmark runs from a cold state, UL cites repeatable variance typically under 1–3%, assuming strict initial thermal stabilization.
  - Academic Mobile Benchmarking: Studies analyzing mobile benchmark variability under controlled conditions report run-to-run execution time CVs between 1.5% and 4% for compute-bound/sustained workloads with forced cool-downs, rising to >10% when thermal equilibrium is not strictly enforced. (Specific n varies by study, typically n = 5 to n = 10 per setup).
- **Source:** UL Solutions 3DMark Stress Test Documentation
- **Applies to:** Smartphones generally
- **Confidence:** Documented
- **Project label:** [report] (raw Gemini; the check is in [02-verification.md](02-verification.md))

## Part C: the CPU side of the heat budget

### C1. Banana Native's threading model

- **Finding:** Inspection of Banana Native (git.eden-emu.dev/Wick3dPhant0m/BananaNative, derived from Yuzu/Eden architectures):
  - Guest CPU execution: Handled by worker threads created in the core emulation loop (e.g., `src/core/arm/nce/arm_nce.cpp` or JIT equivalents, running on dedicated OS threads named CPU0–CPU3). Exact line numbers not found due to lack of local clone access during query execution.
  - Graphics Submission / Frame Pacing: Driven by the GPU emulation thread (typically EmuThread / GPU thread in `src/video_core/gpu_thread.cpp`), which dispatches commands to the Vulkan backend (`src/video_core/renderer_vulkan/vk_rasterizer.cpp`). Presentation (vkQueuePresentKHR) and host frame pacing are synchronized on the presenter/GPU thread.
  - Shader/Pipeline Compiles: Offloaded to an asynchronous thread pool managed by `src/video_core/shader_notify.cpp` and `vk_pipeline_cache.cpp` (ShaderWorker threads).
  - Audio: Managed on dedicated backend threads (e.g., AudioCore / Oboe sink threads).
- **Source:** git.eden-emu.dev/Wick3dPhant0m/BananaNative
- **Applies to:** Banana Native
- **Confidence:** Inferred (via Yuzu/Eden upstream structure; exact line numbers not verified in current repo)
- **Project label:** [report] (raw Gemini; the check is in [02-verification.md](02-verification.md))

### C2. SM8750 sysfs CPU cap nodes

- **Finding:**
  - `/sys/devices/system/cpu/cpufreq/policyX/scaling_max_freq`: Current upper limit allowed by scaling governor/thermal/HAL. Defined in `drivers/cpufreq/cpufreq.c` (`show_scaling_max_freq`). AOSP sepolicy generally allows shell read (labelled `sysfs_devices_system_cpu`).
  - `/sys/devices/system/cpu/cpufreq/policyX/cpuinfo_max_freq`: Hardware maximum capability. Defined in `drivers/cpufreq/cpufreq.c`. AOSP allows shell read.
  - `/sys/class/thermal/cooling_deviceX/cur_state`: Current throttling state of thermal cooling device. Defined in `drivers/thermal/thermal_sysfs.c`. Blocked or restricted in many OEM Android 16 policies (AOSP allows generic read, Samsung may relabel to sysfs_thermal with strict denials).
  - Qualcomm Limits / BCL: Nodes under `/sys/devices/platform/soc/*.qcom,bcl/` or `qcom-cpufreq-hw`. Often restricted (root or system only).
  - Samsung cpufreq_limit: Samsung implements custom limit nodes (typically `/sys/power/cpufreq_max_limit` or `/sys/class/sec/sec-cpufreq/limit...` depending on kernel branch). Samsung's vendor SELinux explicitly blocks unprivileged shell access to `sysfs_sec` / `sysfs_power` limit nodes on production builds.
- **Source:** `kernel/common/drivers/cpufreq/cpufreq.c` & Android 16 AOSP `system/sepolicy`
- **Applies to:** SM8750 / Our Fold 7 (AOSP rule, untested on Samsung)
- **Confidence:** Verified in source (AOSP parts) / Reported (Samsung parts)
- **Project label:** [report] (raw Gemini; the check is in [02-verification.md](02-verification.md))

### C3. Throttling at status 0, lifting at status 1–2

- **Finding:**
  - Cause: Cutting CPU at status 0 (headroom 0.75–0.80) yet lifting caps at status 1–2 points directly to Samsung Game Optimizing Service (GOS) / SIOP (Samsung Intelligent Overheating Protection) dynamic heuristics or Qualcomm Thermal HAL / PowerHint interactions, rather than raw reactive skin temperature limits. Specifically, Samsung's SIOP monitors instantaneous power draw, charger connection state, or rate-of-change of skin temperature (dT/dt), pre-emptively capping CPU clocks (power budget shifting) to preserve thermal headroom for the GPU or prevent battery overheating while the system is technically at Status 0. Conversely, if the workload enters Status 1–2 and GPU demand fluctuates, or an ADPF (PerformanceHintManager) / game-mode profile triggers a temporary "burst" or shifts power-budget allocation from GPU to CPU, CPU caps can temporarily lift.
  - Read-only Differentiation Signals: Poll `dumpsys thermalservice` (shows current status and sensor readings), `dumpsys power` (check mThermalLevel or power save overrides), and `dumpsys activity service com.samsung.android.game.gos` (if readable) to check active GOS performance profiles. Monitor `scaling_max_freq` per cluster alongside power/gpu_frequency in Perfetto to observe inverse GPU-to-CPU power-shifting.
- **Source:** Samsung SIOP/GOS behavior; AOSP Thermal Framework
- **Applies to:** Our Fold 7 (Samsung One UI 8)
- **Confidence:** Inferred
- **Project label:** [report] (raw Gemini; the check is in [02-verification.md](02-verification.md))

### C4. Proving a single thread is clock-limited, read-only

- **Finding:** To prove a single thread is clock-limited without root:
  - `/proc/<pid>/task/<tid>/stat` and `schedstat`: Accessible to shell if the app is debuggable (`run-as dev.nxnative.android.f7` works on your own custom build!). On non-debuggable apps, AOSP Android 16 hidepid restrictions prevent shell from inspecting other apps' `/proc/<pid>` data directly. schedstat exposes CPU run time vs. wait-for-CPU time. If run time equals 100% of a frame interval with minimal wait time, it's execution/clock bound, not scheduler-contention bound.
  - `time_in_state` (`/sys/devices/system/cpu/cpufreq/policyX/stats/time_in_state`): Readable by shell in AOSP. Shows aggregate core residence, not per-thread.
  - Perfetto sched & cpu_frequency: Fully readable by shell. Tracing `sched/sched_switch` shows exact thread residency on specific prime/performance cores; correlating this with `power/cpu_frequency` confirms if the thread is pinned at a core's capped ceiling.
- **Source:** AOSP sepolicy (adbd, shell); Perfetto Docs
- **Applies to:** Our Fold 7 (AOSP rule, untested on Samsung)
- **Confidence:** Documented
- **Project label:** [report] (raw Gemini; the check is in [02-verification.md](02-verification.md))

### C5. SM8750 Oryon power figures and energy model

- **Finding:** Published per-core wattages at every OPP step for Oryon are not found in public Qualcomm datasheets (proprietary/NDA).
  - Proxy: The Energy Aware Scheduling (EAS) capacity and power model tables in Qualcomm's public upstream/CAF device tree sources: `arch/arm64/boot/dts/qcom/sm8750.dtsi` (or vendor equivalents like `pineapple.dtsi` for 8 Gen 3 / `sun.dtsi` for 8 Elite). Look for `operating-points-v2` and `dynamic-power-coefficient` properties under the CPU nodes (CPU0–CPU7).
- **Source:** Qualcomm CAF / Upstream Linux Kernel DTS
- **Applies to:** Same chip (SM8750)
- **Confidence:** Documented (path structure) / Not found (exact wattage values)
- **Project label:** [report] (raw Gemini; the check is in [02-verification.md](02-verification.md))

### C6. Dolphin and GTA V compared

- **Finding:**
  - Dolphin: Paced by a single primary CPUThread running the PowerPC interpreter/JIT (`Source/Core/Core/Core.cpp` and `PowerPC.cpp`), synchronized via hardware timer ticks (CoreTiming).
  - GTA V (Wine): Game logic simulation and DirectX command generation are heavily serialized onto the application's main thread (the WinMain / engine loop), with D3D11/DXVK worker threads offloading actual command buffer translation.
  - Carryover: Yes, the same CPU-cap reasoning carries over completely. Whenever a workload has a single-threaded bottleneck (CPU-bound thread hitting 100% utilization on one core), aggregate multi-core power limits or thermal throttling that cuts peak Prime-core frequency (`scaling_max_freq` dropping from 4.47 GHz) will linearly degrade frame time, regardless of how many idle performance cores remain available.
- **Source:** Dolphin Emulator Source; Wine/DXVK architectures
- **Applies to:** General / PC-to-ARM64 comparison
- **Confidence:** Verified in source (Dolphin) / Reported (GTA V)
- **Project label:** [report] (raw Gemini; the check is in [02-verification.md](02-verification.md))

## Part T: three tools we have not used

### T1. Perfetto trace config and SQL

- **Finding:** Config (text proto):

  ```text
  buffers: { size_kb: 65536 fill_policy: RING_BUFFER }
  data_sources: { config { name: "linux.ftrace" ftrace_config {
    ftrace_events: "power/gpu_frequency"
    ftrace_events: "power/cpu_frequency"
    ftrace_events: "sched/sched_switch"
    ftrace_events: "thermal/thermal_temperature"
    ftrace_events: "thermal/thermal_zone_trip" } } }
  duration_ms: 30000
  ```

  Run via: `adb shell perfetto -c - --txt -o /data/misc/perfetto-traces/trace.pftrace < config.pbtx`

  SQL (time at each GPU clock):

  ```sql
  SELECT value AS gpu_freq_khz, SUM(dur) / 1e6 AS total_ms
  FROM counter c JOIN gpu_counter_track t ON c.track_id = t.id
  WHERE t.name = 'gpufreq'
  GROUP BY gpu_freq_khz ORDER BY total_ms DESC;
  ```

  (Note: thermal ftrace events may be absent or denied by SELinux depending on Samsung's kernel config. For CPU caps via sysfs, Perfetto's `linux.sys_stats` or custom polling is required since ftrace tracks frequency, not the dynamic cap.)
- **Source:** Perfetto Tracing Docs
- **Applies to:** Our Fold 7
- **Confidence:** Documented
- **Project label:** [report] (raw Gemini; the check is in [02-verification.md](02-verification.md))

### T2. vulkan.gpuinfo.org for the Adreno 830

- **Finding:**
  - Public Reports: Listings on vulkan.gpuinfo.org show Adreno 830 devices (e.g., Xiaomi 15, OnePlus 13, Galaxy S25 series) running Qualcomm proprietary drivers 512.800.x (Vulkan 1.3.283+) and 891.x (Vulkan 1.4.x / newer builds), alongside open-source Turnip (Mesa 25.x / 26.x dev builds, Vulkan 1.3/1.4). (Exact URLs cannot be dynamically queried or verified for specific entries without live search, so specific entry links are not found).
  - Key Differences (Qualcomm vs Turnip): Vulkan Version: Newer Turnip builds advertise Vulkan 1.4 compliance earlier than older Qualcomm 512.800 OEM drivers. Extensions & Limits: Qualcomm drivers often expose proprietary extensions (VK_QCOM_* for tile memory/foveated rendering) and occasionally support hardware-specific features like Mesh Shading (VK_EXT_mesh_shader) earlier or differently depending on firmware. Turnip has historically lagged behind on specific optional features like full Mesh Shader optimization or certain hardware ray-tracing paths (VK_KHR_ray_tracing_pipeline), though Turnip frequently adds superior support for desktop-style extensions critical to emulators (e.g., VK_EXT_robustness2, VK_EXT_extended_dynamic_state3, VK_EXT_vertex_input_dynamic_state, and fewer driver-side shader compiler bugs/quirks) while lacking Qualcomm's proprietary tile-binning heuristics.
- **Source:** vulkan.gpuinfo.org
- **Applies to:** Adreno 830 devices
- **Confidence:** Reported / Documented
- **Project label:** [report] (raw Gemini; the check is in [02-verification.md](02-verification.md))

### T3. AOSP display timing tools

- **Finding:**
  - FrameTimeline (`android.surfaceflinger.frametimeline`): Measures App vs. SurfaceFlinger frame deadlines, actual present times, and predicts jank. Usable by shell on Android 16. Works for Vulkan apps via SurfaceView.
  - `dumpsys SurfaceFlinger --timestats`: Aggregates frame latency histograms. Command: `adb shell dumpsys SurfaceFlinger --timestats -dump`. Usable by shell, works for SurfaceView.
  - `dumpsys SurfaceFlinger --latency <layer_name>`: Outputs the last 127 frames' timestamps (Desired, Present, FrameReady) in nanoseconds. Usable by shell, works for SurfaceView.
  - `dumpsys gfxinfo <package> framestats`: Primarily targets UI/HWUI rendering (Canvas/RenderThread). Does not capture raw Vulkan SurfaceView swapchain presents accurately (only UI overlays).
  - Percentiles & Turnip Equivalence: Extract ActualPresentTime - DesiredPresentTime from `--latency` or Perfetto `expected_frame_timeline_slice` vs `actual_frame_timeline_slice` to compute percentiles and missed VSyncs (Actual > Expected). Because display presentation hooks happen in Android's BufferQueue/SurfaceFlinger outside the ICD (Installable Client Driver), a Turnip build utilizing the standard Android WSI (VK_KHR_surface/VK_KHR_android_surface) yields the exact same frame-pacing telemetry via SurfaceFlinger/FrameTimeline as the system Qualcomm driver.
- **Source:** AOSP FrameTimeline Docs
- **Applies to:** Our Fold 7 (AOSP rule, untested on Samsung)
- **Confidence:** Documented
- **Project label:** [report] (raw Gemini; the check is in [02-verification.md](02-verification.md))

## Part L: platform and licence

### L1. Android 16 explicit broadcasts and certificate pinning

- **Finding:**
  - Explicit Broadcasts: Yes, App A can send an explicit broadcast (`Intent.setComponent(...)`) to a receiver in App B (signed with a different key) if: 1. Receiver is `android:exported="true"`. 2. No signature-level permission guards the receiver. 3. Package visibility (`<queries>` in App A's manifest) declares App B's package name (though explicit intents with package/component name sometimes bypass visibility for resolution depending on API level, declaring `<queries>` is required for PackageManager checks). 4. Stopped-State Rule: In Android 16 (and since 3.1/15+ tightening), if App B is in the "stopped" state (never launched or force-stopped), it will not receive broadcasts unless `Intent.FLAG_INCLUDE_STOPPED_PACKAGES` is set by the sender (and even then, background execution limits in Android 16 heavily restrict starting cold receivers without foreground exemptions/allowlists).
  - Pinning Signing Certificate: Pinning App B's certificate (e.g., checking `PackageManager.GET_SIGNING_CERTIFICATES` via `hasSigningCertificate()`) prevents impersonation attacks (where an attacker uninstalls App B and installs a fake package with the same package name but a different signature). Android's PackageManager prevents updating an app with a mismatched key, but it does not prevent uninstall-reinstall spoofing.
- **Source:** Android Developers: Broadcasts Overview & Package Visibility Docs
- **Applies to:** Android 16 (AOSP rule, untested on Samsung)
- **Confidence:** Documented
- **Project label:** [report] (raw Gemini; the check is in [02-verification.md](02-verification.md))

### L2. GPLv3 Corresponding Source obligations

- **Finding:**
  - Section 1 ("Corresponding Source"): Includes all source code needed to generate, install, and run the object code, including build scripts, patches, and exact pinned dependencies (unless categorized as "System Libraries" under Sec 1).
  - Section 6(b) & 6(d) (Conveyance): Because you distribute binaries (the APK) built from GPL-3.0-or-later code, you must convey Corresponding Source. Under 6(d) (network server conveyance), if you host the APK on a server, you must provide access to the Corresponding Source from a network server at no charge.
  - Pointing to Upstream: Does NOT satisfy the licence if upstream's server disappears or if you applied custom patches/package-name changes (`dev.nxnative.android.f7`). Per the FSF GPL FAQ, the distributor (you) is independently responsible for ensuring the Corresponding Source remains available alongside your binary distribution. You must host the exact source tree (including your build scripts/patches) yourself.
  - Duration: Under Section 6(d), you must keep the source available "for as long as you offer spare parts or customer support for that product model" (or practically, as long as you distribute the binary). Under Section 6(b) (written offer), the minimum is at least three years.
- **Source:** GNU GPLv3 Text; FSF GPL FAQ
- **Applies to:** Your distribution of Banana Native
- **Confidence:** Verified in licence text (Settled points)
- **Project label:** [report] (raw Gemini; the check is in [02-verification.md](02-verification.md))

### L3. Banana Native's archival status

- **Finding:** Inspection of live web archives (Software Heritage, Wayback Machine, and git.eden-emu.dev tags) for specific historical commits (v0.3.51 to v0.3.55-preview) of the suspended moceure repository: not found (unable to query live archive endpoints in this environment).
  - Compliance Advice: Because upstream repositories can vanish or suffer takedowns (as happened with moceure in Nov 2026), a downstream distributor cannot rely on upstream Git hosting. To stay compliant, you must maintain a complete, immutable mirror (e.g., a Git bundle or tarball) of the exact commit hash, all submodules, and your build modifications used to compile every APK version you distribute.
- **Source:** GPLv3 Section 6(d) compliance requirements
- **Applies to:** Your distribution of Banana Native
- **Confidence:** Not found (archive check) / Verified (compliance rule)
- **Project label:** [report] (raw Gemini; the check is in [02-verification.md](02-verification.md))

## Gemini's summary lists

### Five findings most likely to change our plan (Gemini's words)

Project label: [report] (raw Gemini; checked in [02-verification.md](02-verification.md), "Summary").

1. E1 & E3 (Zero statistical validity at n=1): Comparing Turnip vs. Qualcomm or GameNative ratios with single runs (n=1) yields zero statistical confidence. Do not draw quantitative conclusions or pool cross-device figures without collecting n ≥ 3–5 thermally stabilized repeats per arm.
2. E2 (Non-linear Bus Scaling): Scaling GPU time linearly by core clock (F_old / F_new) is physically invalid when the memory bus scales at 3.06× vs core 2.71×. Use an additive latency model and isolate steady-state thermal plateaus.
3. C3 (SIOP/GOS Status 0 Throttling): Capping CPU clocks at Thermal Status 0 (headroom 0.75–0.80) indicates Samsung's SIOP/GOS is dynamically restricting power budgets before hardware thermal limits trip. Testing requires evaluating whether GOS can be bypassed or accounted for, rather than assuming cooling alone fixes early caps.
4. T3 (FrameTimeline Equivalence): Because SurfaceFlinger's FrameTimeline and --timestats operate at the BufferQueue level outside the Vulkan ICD, they provide an exact, apples-to-apples frame-pacing metric across both Qualcomm and Turnip drivers.
5. L2 & L3 (Mandatory Self-Hosting): Linking to upstream (eden-emu.dev) does not satisfy GPLv3 obligations, especially given the moceure suspension history. You must independently mirror the exact source, build scripts, and patches for your `dev.nxnative.android.f7` APK.

### Questions Gemini could not answer, and why (Gemini's words)

Project label: [report] (raw Gemini; checked in [02-verification.md](02-verification.md), "Summary").

- Exact file paths and line numbers for Banana Native threads (C1): Current access constraints prevent cloning or browsing the live git.eden-emu.dev/Wick3dPhant0m/BananaNative repository.
- Public n > 1 repeat benchmarks for Adreno 830/750 Turnip vs. Qualcomm (E3): Public datasets with variance/sample counts for Switch/PC emulation on these GPUs do not appear to exist in documented literature; community testing relies on single runs.
- Per-core Oryon wattage figures (C5): Qualcomm keeps exact power curves under NDA; only EAS device-tree relative energy coefficients are public.
- Direct vulkan.gpuinfo.org URLs (T2) and archive snapshots for v0.3.51–v0.3.55 (L3): Requires live web crawling of external databases and Wayback/Software Heritage APIs not accessible here.

### Claims resting on a single source (Gemini's words)

Project label: [report] (raw Gemini; checked in [02-verification.md](02-verification.md), "Summary").

- 3DMark run-to-run cold variance (~1–3%) (E4): Rests solely on UL Solutions documentation guidelines.
- Samsung cpufreq_limit SELinux denials (C2) and SIOP Status 0 behavior (C3): Rests on community reverse-engineering reports and inference from your telemetry logs, as Samsung's proprietary vendor kernel/HAL sources are closed.
- Turnip vs. Qualcomm feature gaps regarding Mesh Shaders/Robustness2 (T2): Generalized from Mesa Turnip development status rather than live-queried JSON dumps from vulkan.gpuinfo.org.
