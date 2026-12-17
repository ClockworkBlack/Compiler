# Raw Gemini report: Adreno 830 graphics and display-timing measurement on Android 16

> **Raw, unchecked Gemini Deep Research output**, received 8 Dec 2026 as a PDF (36 pages, "Android_Adreno_830_Graphics_Profiling.pdf") and kept here as its text (`pdftotext -layout`). Like reports 09 and 10, nothing here enters the chain until a fact-check reads it at its sources: see [README.md](README.md).

```text
Android 16 Adreno 830 Graphics and
Display-Timing Measurement Guide for
Unrooted Retail Hardware
On an unrooted retail Samsung Galaxy Z Fold 7 (Snapdragon 8 Elite for Galaxy / SM8750,
Adreno 830, Android 16 / One UI 8, Linux kernel 6.6.57) where SELinux blocks direct adb shell
reads of /sys/class/kgsl/kgsl-3d0/gpuclk and /proc/sys/vm/max_map_count, you can capture
sub-millisecond GPU clock transitions, per-process GPU memory, thermal sensor tracks, and
SurfaceFlinger frame-pacing telemetry over adb shell without root or five-second app log lines
[inference: yours]. AOSP's SELinux policy
(https://android.googlesource.com/platform/system/sepolicy/+/refs/heads/main/private/genfs_co
ntexts and private/traced_probes.te blob 6a42eb281dea09d2cb238563a48c22784b07b68a,
rules authored prior to 1 Nov 2026) delegates tracefs read/write access for
power/gpu_frequency, gpu_mem/gpu_mem_total, and thermal/thermal_temperature to
traced_probes on production user builds [primary: code/doc], while /system/lib64/libvulkan.so
(https://android.googlesource.com/platform/frameworks/native/+/refs/heads/main/vulkan/libvulka
n/swapchain.cpp, blob 09b0a145aff2b8271b01faf02917de996b657c46, older than 1 Nov 2026)
retains ownership of the Android Vulkan Window System Integration (WSI) layer above both
Qualcomm's stock 512.800.39 driver and libadrenotools-loaded Mesa Turnip drivers
(https://github.com/bylaws/libadrenotools/blob/master/src/driver.cpp line 96, copyright 2021 —
older than 1 Nov 2026) [primary: code/doc].
This how-to report covers Perfetto GPU frequency and hardware counter capture on Adreno
830, capability diffs between stock Qualcomm 512.800.39 and newer Adreno 830/840 and Mesa
Turnip builds (plus VulkanCapsViewer upload privacy), Android 16/17 display-timing and WSI
mechanics under adrenotools, and the five lowest-cost additions to an adb-only measurement
kit. Relative to the December 8, 2026 report date, sources newer than November 1, 2026 are
prioritized, and every source older than November 1, 2026 is explicitly identified.

1. Executive Summary
Three Most Useful Findings
  1.​ Perfetto captures exact KGSL GPU clock transitions on unrooted retail builds
      because traced_probes holds SELinux permissions that adb shell lacks on sysfs:
      Even when vendor SELinux blocks shell from reading /sys/class/kgsl/kgsl-3d0/gpuclk,
      AOSP system/sepolicy/private/genfs_contexts (main branch, inspected Dec 2026; rule
      authored prior to 1 Nov 2026) labels /events/power/gpu_frequency/,
      /events/gpu_mem/gpu_mem_total, /events/thermal/thermal_temperature/, and
      /events/thermal/cdev_update/ as u:object_r:debugfs_tracing:s0 rather than the
      userdebug_or_eng-restricted debugfs_tracing_debug [primary: code/doc]. Because
      system/sepolicy/private/shell.te (main branch, older than 1 Nov 2026) permits adb shell to
      execute /system/bin/perfetto (domain_auto_trans(shell, perfetto_exec, perfetto)) and
      private/traced_probes.te (blob 6a42eb281dea09d2cb238563a48c22784b07b68a) grants
      rw_file_perms on debugfs_tracing on retail user builds, adb shell perfetto records every
      KGSL power-level change emitted via trace_gpu_frequency(pwrlevel->gpu_freq/1000, 0)
      in kHz
      (https://android.googlesource.com/kernel/msm/+/05fe60fb845b2d3d5514355b2c2c52cc78
      a4a182%5E%21/, drivers/gpu/msm/kgsl_pwrctrl.c line 490, Jan 10, 2020 — older than 1
      Nov 2026) [primary: code/doc].
  2.​ Qualcomm's Adreno 830 800.x Vulkan 1.3.284 branch omits
      VK_EXT_memory_budget, VK_EXT_graphics_pipeline_library,
      VK_EXT_mesh_shader, and 3D/aliased sparse residency, whereas Mesa Turnip
      exposes Vulkan 1.4, pipeline libraries, descriptor buffers, and memory budget: A
      December 6, 2026 Adreno 830 runtime log (newer than 1 Nov 2026,
      https://gist.github.com/HugsLibRecordKeeper/49010aa78ae739e90c994c3dda067549)
      reports VK_EXT_memory_budget unavailable on Vulkan 1.3.284 (driver build string
      truncated in log), corroborating Qualcomm Adreno 830 800.x capability dumps
      (https://github.com/termux/termux-packages/issues/22634 on 0.800.13, Nov 2, 2025, and
      https://github.com/Droid-Deck/DroidDeck/issues/3146 on 512.800.70, early 2026 — both
      older than 1 Nov 2026) that show VK_EXT_memory_budget: 0, graphicsPipelineLibrary:
      0, VK_EXT_mesh_shader: No, sparseResidencyImage3D: 0, and
      sparseResidencyAliased: 0 [secondary: article/forum]. Conversely, Mesa Turnip builds for
      Adreno 830 (PurpleVK 26.1.0-devel commit 1c4d081f8c in ARMSX2/ARMSX2#895, older
      than 1 Nov 2026, and DD-Turnip v1.4.0 / Mesa 27.0.0-devel commit
      f53fafe8992bc5b7fc2d46e25465bded27ae39ba in
      https://github.com/Droid-Deck/Drivers/releases, late 2026 rolling release) expose Vulkan
      1.4.344–1.4.363, VK_EXT_memory_budget, VK_KHR_pipeline_library,
      VK_EXT_graphics_pipeline_library, and VK_EXT_descriptor_buffer [primary: code/doc]
      [secondary: article/forum].
  3.​ Turnip loaded via libadrenotools uses the same VK_GOOGLE_display_timing
      implementation as the stock Qualcomm driver because /system/lib64/libvulkan.so
      stays in front of the custom ICD: In
      https://github.com/bylaws/libadrenotools/blob/master/src/driver.cpp (lines 19–97, line 96
      dlopen, copyright 2021 — older than 1 Nov 2026), adrenotools_open_libvulkan loads
      /system/lib64/libvulkan.so into an isolated linker namespace and intercepts SPHAL
      android_dlopen_ext (src/hook/hook_impl.cpp lines 38–159) only when the Android loader
      opens vulkan.<subname>.so [primary: code/doc]. As a result, AOSP
      frameworks/native/vulkan/libvulkan/swapchain.cpp (blob
      09b0a145aff2b8271b01faf02917de996b657c46) continues to execute
      VK_KHR_swapchain and VK_GOOGLE_display_timing (TimingInfo::calculate), while
      Turnip's src/vulkan/runtime/vk_android.c supplies VK_ANDROID_native_buffer
      acquire/release sync file descriptors [primary: code/doc] [inference: yours].
      (VK_EXT_present_timing is introduced on Android in Android 17 / API 37 and is not
      available on Android 16 / API 36, per
      https://developer.android.com/games/develop/vulkan/frame-pacing-extensions, updated
      Jun 5, 2026 — older than 1 Nov 2026 [primary: code/doc].)

The First Thing to Try
Execute this two-step, 10-second verification over adb shell on your unrooted Z Fold 7 while
varying GPU load in any 3D app (so KGSL transitions power levels at least once) to test OEM
GPU Perfetto producer availability and confirm power/gpu_frequency capture
(https://source.android.com/docs/compatibility/17/android-17-cdd Section 7.1.4.6 and
https://perfetto.dev/docs/data-sources/gpu, older than 1 Nov 2026) [primary: code/doc]:
# 1. Query whether Samsung/Qualcomm registered gpu.counters and
gpu.renderstages on this retail firmware​
adb shell getprop graphics.gpu.profiler.support​
adb shell perfetto --query​
​
# 2. Record a 10-second trace verifying power/gpu_frequency,
gpu_mem_total, thermal, and FrameTimeline​
adb shell perfetto -c - --txt -o
/data/misc/perfetto-traces/verify_gpu.perfetto-trace <<'EOF'​
duration_ms: 10000​
buffers: { size_kb: 16384 fill_policy: RING_BUFFER }​
data_sources: {​
   config {​
      name: "linux.ftrace"​
      ftrace_config {​
          ftrace_events: "power/gpu_frequency"​
          ftrace_events: "gpu_mem/gpu_mem_total"​
          ftrace_events: "thermal/thermal_temperature"​
          atrace_categories: "freq"​
      }​
   }​
}​
data_sources: { config { name: "android.surfaceflinger.frametimeline"
} }​
EOF​
adb pull /data/misc/perfetto-traces/verify_gpu.perfetto-trace .​



2. Technical Investigation: Sections a to d
Section a: Perfetto GPU Frequency, Utilisation, Memory, and
Snapdragon Profiler
On Android, GPU telemetry crosses two distinct privilege boundaries: kernel tracefs events
enabled by /system/bin/traced_probes
(https://android.googlesource.com/platform/system/sepolicy/+/refs/heads/main/private/traced_pr
obes.te, blob 6a42eb281dea09d2cb238563a48c22784b07b68a, older than 1 Nov 2026) and
user-space Perfetto producers connecting to /dev/socket/traced_producer (private/file_contexts
blob 2bed8ed1366ceb437e0bb63ec4bc21b6603144b5, older than 1 Nov 2026) [primary:
code/doc]. Distinguishing events labeled debugfs_tracing in AOSP's private/genfs_contexts
from unallowlisted events inheriting debugfs_tracing_debug (userdebug_or_eng only)
determines which signals work over adb shell on a locked retail phone [primary: code/doc]
[inference: yours].
On standard CTS-compliant retail user builds, power/gpu_frequency, gpu_mem/gpu_mem_total
paired with android.gpu.memory, thermal/thermal_temperature, and
android.surfaceflinger.frametimeline operate system-wide through traced_probes and
SurfaceFlinger regardless of whether an app uses the stock Qualcomm driver or adrenotools
Turnip [inference: yours]. By contrast, hardware utilization counters (gpu.counters) and stage
timelines (gpu.renderstages) require Samsung's firmware to run Qualcomm's GPU Perfetto
producer (https://perfetto.dev/docs/data-sources/gpu, older than 1 Nov 2026) and, for per-app
Vulkan instrumentation or Snapdragon Profiler captures, require target-APK manifest
permissions
(https://github.com/Gracker/android-internals-wiki/blob/master/src/part3-tools/ch15-other-tools/1
1-gpu-debug-agi-frame-analysis.md, older than 1 Nov 2026) [primary: code/doc] [secondary:
article/forum].

Findings

  ●​ power/gpu_frequency emits KGSL GPU clock transitions in kHz and works on an
     unrooted Samsung retail phone with only adb shell access: Qualcomm introduced
     power/gpu_frequency in commit 05fe60fb845b2d3d5514355b2c2c52cc78a4a182
     (https://android.googlesource.com/kernel/msm/+/05fe60fb845b2d3d5514355b2c2c52cc78
     a4a182%5E%21/, drivers/gpu/msm/kgsl_trace_power.h lines 1–49 and
     drivers/gpu/msm/kgsl_pwrctrl.c line 490, Jan 10, 2020 — older than 1 Nov 2026), calling
     trace_gpu_frequency(pwrlevel->gpu_freq/1000, 0) inside kgsl_pwrctrl_pwrlevel_change
     so state is reported in kHz (gpu_id = 0) and emitting trace_gpu_frequency(0, 0) on rail
     power-collapse (kgsl_pwrctrl.c hunk @@ -2635,12 +2635,22 @@ in commit
     d43abf64bc9ae635a1cd77b40b04e9f240cd060f, older than 1 Nov 2026) [primary:
     code/doc]. Perfetto enables this tracepoint either directly via ftrace_events:
     "power/gpu_frequency" (https://perfetto.dev/docs/data-sources/gpu, older than 1 Nov
     2026) or via atrace_categories: "freq", mapped in
     external/perfetto/src/traced/probes/ftrace/ftrace_config_muxer.cc line 293 (commit
     10e7662e7dde44aff3188d1ef0ad7db3cbe379b1, cited in
     https://github.com/google/perfetto/issues/822 on Jun 17, 2024 — older than 1 Nov 2026)
     [primary: code/doc]. Retail adb shell access works because
     system/sepolicy/private/genfs_contexts (main branch) labels
     /events/power/gpu_frequency/ as u:object_r:debugfs_tracing:s0, private/traced_probes.te
     (blob 6a42eb281dea09d2cb238563a48c22784b07b68a) grants allow traced_probes
     debugfs_tracing:file rw_file_perms outside userdebug_or_eng, and private/shell.te +
     private/perfetto.te (blob 07d43996c843c474851729c88387cc564d14b76e) allow shell to
     transition to perfetto and connect to traced_consumer [primary: code/doc]. Because
     kgsl_pwrctrl_pwrlevel_change fires only on DVFS changes, a steady GPU clock produces
     no samples until the next transition [inference: yours].
  ●​ Raw kgsl/* ftrace events (kgsl_pwrlevel, kgsl_gpubusy, kgsl_pwrstats,
     kgsl_buslevel) expose hardware busy/total duty cycles (busy_old / total_old) in the
     kernel, but do not work over adb shell on unrooted retail builds under default AOSP
     SELinux: KGSL defines kgsl_pwrlevel, kgsl_gpubusy, and kgsl_pwrstats in
     drivers/gpu/msm/kgsl_trace.h (https://github.com/qualcomm-linux/kgsl branch
     gfx-kernel.le.0.0, commit 2583961 ~Sep 2026, and
     https://android.googlesource.com/kernel/msm/+/android-7.1.0_r0.2/drivers/gpu/msm/kgsl_
     trace.h, older than 1 Nov 2026; a community kernel trace guide at
     https://blog.csdn.net/weixin_43228946/article/details/170801226, older than 1 Nov 2026,
   cites kgsl_trace.h lines 292/388/355) and emits trace_kgsl_gpubusy(device,
   stats->busy_old, stats->total_old) in kgsl_pwrctrl_busy_time
   (drivers/gpu/msm/kgsl_pwrctrl.c, android-7.1.0_r0.2) [primary: code/doc] [secondary:
   article/forum]. However, AOSP private/genfs_contexts assigns genfscon tracefs /
   u:object_r:debugfs_tracing_debug:s0 with no kgsl allowlist entry (also absent in
   private/file_contexts blob 2bed8ed1366ceb437e0bb63ec4bc21b6603144b5), and
   private/traced_probes.te gates debugfs_tracing_debug behind userdebug_or_eng(...)
   [primary: code/doc]. Unless Samsung's vendor SELinux explicitly relabels /events/kgsl/ to
   a traced_probes-readable label, adb shell perfetto cannot enable kgsl/* on a retail Z Fold
   7 [inference: yours].
●​ Total and per-process GPU memory (gpu_mem/gpu_mem_total and
   android.gpu.memory) work on an unrooted Samsung retail phone with only adb
   shell access: Added in Perfetto v5.0
   (https://github.com/google/perfetto/blob/main/CHANGELOG, Jul 1, 2020 — older than 1
   Nov 2026) and emitted by KGSL (trace_gpu_mem_total(0, 0, total_size) globally in
   drivers/gpu/msm/kgsl.c and trace_gpu_mem_total(0, pagetable->name, ...) per process in
   drivers/gpu/msm/kgsl_sharedmem.h,
   https://android.googlesource.com/kernel/msm/+/de9d7ec5355691aac6ac53e1a8186fe542
   523548%5E2..de9d7ec5355691aac6ac53e1a8186fe542523548/, Nov 6, 2020 — older
   than 1 Nov 2026), /events/gpu_mem/gpu_mem_total is labeled
   u:object_r:debugfs_tracing:s0 in AOSP private/genfs_contexts [primary: code/doc].
   Combining ftrace_events: "gpu_mem/gpu_mem_total" with data_sources: { config { name:
   "android.gpu.memory" } } (https://github.com/google/perfetto/issues/182 and
   https://perfetto.dev/docs/analysis/stdlib-docs table android_gpu_memory_per_process,
   older than 1 Nov 2026) populates per-process GPU memory timelines over adb shell
   without root [primary: code/doc]. (By contrast, specialized vulkan.memory_tracker and
   gpu.log data sources in perfetto.dev/docs/data-sources/gpu require in-process driver/layer
   producer support rather than kernel ftrace [primary: code/doc] [secondary: article/forum].)
●​ GPU utilization via gpu.counters and submission slices via gpu.renderstages work
   over adb shell perfetto only when Samsung's OEM producer is registered, and
   per-app Vulkan renderstages/layers require a debuggable or injectLayers-enabled
   APK: Android 17 CDD Section 7.1.4.6
   (https://source.android.com/docs/compatibility/17/android-17-cdd, older than 1 Nov 2026;
   continuing Android 12 CDD 7.1.4.6/H-1-1) mandates system property
   graphics.gpu.profiler.support; if true, the OEM driver must register a Mode 1 gpu.counters
   producer with at least one default counter (GpuCounterSpec#select_by_default) reporting
   GPU utilization ([C-7-7]) at <= 1 ms sampling (counter_period_ns: 1000000 in
   protos/perfetto/config/gpu/gpu_counter_config.proto), plus gpu.renderstages
   (https://perfetto.dev/docs/data-sources/gpu; Perfetto v59.0 on Oct 22, 2026 added
   drawcall_stages, while v59.2 shipped Dec 4, 2026 — newer than 1 Nov 2026) [primary:
   code/doc]. Three constraints apply on unrooted retail hardware: (1)
   perfetto.dev/docs/data-sources/gpu warns producers may register suffixed names like
   gpu.counters.adreno, requiring exact name matching from adb shell perfetto --query
   [primary: code/doc]; (2) per-app Vulkan layer/renderstage profiling (including Android
   GPU Inspector / AGI v3.3.3 commit 5f97b4fd99a9459320b782203ce2de5351a1e661,
   which does not work on non-debuggable retail APKs) requires android:debuggable="true"
   or targetSdk >= 30 with com.android.graphics.injectLayers.enable="true"
   (source.android.com/docs/compatibility/android-cdd.pdf [C-1-6] and
     Gracker/android-internals-wiki 11-gpu-debug-agi-frame-analysis.md, older than 1 Nov
     2026) [primary: code/doc] [secondary: article/forum]; and (3) Mesa Turnip's open-source
     Perfetto producer (gpu.counters.msm / gpu.renderstages.msm via pps-producer,
     https://docs.mesa3d.org/perfetto.html, older than 1 Nov 2026) requires root (sudo
     ./build/src/tool/pps/pps-producer) and does not work on an unrooted Samsung phone
     [primary: code/doc].
  ●​ Snapdragon Profiler (and Qualcomm Profiler CLI) adds 150+ Adreno
     microarchitectural counters, GMEM binning/UBWC analysis, and draw-call
     Snapshot replay over Perfetto, but does not work for sysfs clock locking or
     non-debuggable retail Vulkan APKs without root: Qualcomm's documentation
     (https://docs.qualcomm.com/bundle/publicresource/topics/80-71528-1/snapdragon_profile
     r.html, nav/home/sdp.html, nav/home/overview.html, and 80-54323-2/introduction.html,
     older than 1 Nov 2026) states Snapdragon Profiler provides 150+ counters across 22
     categories (GPU % Utilization, GPU % Bus Busy, % CP Overhead, % Shaders Busy, %
     Shader ALU Capacity Utilized, % Shaders Stalled, % Wave Context Occupancy, %
     Texture L2 Miss, % Vertex Fetch Stall), inspects Adreno Concurrent Binning (Binning
     Pipe vs. Render Pipe), UBWC ("Optimal" vs. "Linear") compression, and Fast-Z,
     supports Snapshot single-frame draw-call replay/shader editing, and exports
     .perfetto-trace files via Qualcomm Profiler CLI [primary: code/doc]. On an unrooted Z Fold
     7: sysfs clock-locking (echo 0 > /sys/class/kgsl/kgsl-3d0/min_pwrlevel in
     https://docs.qualcomm.com/doc/80-70033-19/topic/debug.html) does not work without
     root (though inside a custom app process, adrenotools_set_turbo(true) in
     bylaws/libadrenotools src/driver.cpp lines 183–196 can request max GPU clocks via ioctl
     KGSL_PROP_PWRCTRL on /dev/kgsl-3d0) [primary: code/doc]; Vulkan Trace/Snapshot
     modes require a debuggable/injectLayers APK running the stock Qualcomm driver rather
     than Turnip [inference: yours]; and sdp-cli 2026.6 has a reported crash (use-after-free in
     QPrfVkFencePl) when tracing Vulkan on Snapdragon 8 Elite / Adreno 830 (driverVersion
     2150760520 = "0800.72",
     https://mysupport.qualcomm.com/supportforums/s/question/0D5dK00000T7hESSAZ/,
     older than 1 Nov 2026) [secondary: article/forum].

What I Could Not Verify

  ●​ Samsung Z Fold 7 vendor SELinux overrides and graphics.gpu.profiler.support
     runtime state: Contents of /vendor/etc/selinux/vendor_genfs_contexts (whether
     Samsung relabels /events/kgsl/ for traced_probes) and live output of adb shell perfetto
     --query on One UI 8 retail firmware were not found (searched AOSP system/sepolicy
     private/genfs_contexts and private/file_contexts, qualcomm-linux/kgsl, and public Adreno
     830 issue trackers).
  ●​ Numeric counter_ids for Adreno 830 gpu.counters on 512.800.39: Because
     GpuCounterSpec IDs are vendor-driver-specific
     (https://perfetto.dev/docs/data-sources/gpu), the exact integer ID for GPU % Utilization on
     512.800.39 was not found in public Perfetto or Qualcomm documentation and must be
     read via adb shell perfetto --query on the handset.

Recommended Actions

  1.​ Query the phone's OEM GPU Perfetto producers and default utilization counter IDs over
   adb shell:​
   adb shell getprop graphics.gpu.profiler.support​
   adb shell perfetto --query​

2.​ Capture a 15-second Perfetto trace recording GPU frequency, CPU per-core frequency,
    per-process GPU memory, kernel thermal tracks, and SurfaceFlinger FrameTimeline into
    /data/misc/perfetto-traces/ (allowlisted for perfetto and shell in private/perfetto.te and
    private/shell.te). If Step 1 listed gpu.counters (or gpu.counters.adreno), uncomment the
    gpu.counters block and insert the utilization counter_ids returned by perfetto --query:​
    adb shell perfetto -c - --txt -o
    /data/misc/perfetto-traces/fold7_adreno830.perfetto-trace <<'EOF'​
    duration_ms: 15000​
    buffers: {​
       size_kb: 65536​
       fill_policy: RING_BUFFER​
    }​
    buffers: {​
       size_kb: 4096​
       fill_policy: DISCARD​
    }​
    ​
    data_sources: {​
       config {​
          name: "linux.ftrace"​
          target_buffer: 0​
          ftrace_config {​
             ftrace_events: "power/gpu_frequency"​
             ftrace_events: "power/cpu_frequency"​
             ftrace_events: "gpu_mem/gpu_mem_total"​
             ftrace_events: "thermal/thermal_temperature"​
             ftrace_events: "thermal/cdev_update"​
             ftrace_events: "sched/sched_switch"​
             atrace_categories: "freq"​
             atrace_categories: "gfx"​
             atrace_categories: "thermal"​
          }​
       }​
    }​
    ​
    data_sources: {​
       config {​
          name: "android.gpu.memory"​
          target_buffer: 1​
       }​
    }​
    ​
    data_sources: {​
       config {​
         name: "android.surfaceflinger.frametimeline"​
         target_buffer: 0​
      }​
   }​
   ​
   data_sources: {​
      config {​
         name: "linux.process_stats"​
         target_buffer: 1​
         process_stats_config {​
            scan_all_processes_on_start: true​
            proc_stats_poll_ms: 250​
         }​
      }​
   }​
   ​
   # Uncomment after verifying exact producer name and counter_ids
   from `adb shell perfetto --query`:​
   # data_sources: {​
   #     config {​
   #        name: "gpu.counters"​
   #        target_buffer: 0​
   #        gpu_counter_config {​
   #           counter_period_ns: 1000000​
   #           counter_ids: 1​
   #           counter_ids: 3​
   #        }​
   #     }​
   # }​
   EOF​
   ​
   adb pull /data/misc/perfetto-traces/fold7_adreno830.perfetto-trace
   .​

3.​ Execute the following standard-SQLite-compatible query in trace_processor_shell (or
    locally in https://ui.perfetto.dev, which processes traces client-side without uploading data,
    per https://github.com/google/perfetto/blob/main/README.md) to align GPU frequency in
    MHz alongside Snapdragon 8 Elite CPU cluster frequencies (cpu0, cpu6) and thermal
    tracks (https://perfetto.dev/docs/analysis/stdlib-docs gpu_counter_track /
    cpu_counter_track schemas):​
    -- Time-aligned GPU frequency (MHz), CPU cluster frequencies
    (MHz), and thermal tracks (°C)​
    -- Uses standard window epoch partitioning (avoids non-portable
    IGNORE NULLS syntax)​
    WITH raw_events AS (​
       SELECT​
          c.ts,​
          'gpu_freq' AS track_kind,​
      'gpu' || CAST(COALESCE(g.gpu_id, 0) AS TEXT) AS track_name,​
      c.value / 1000.0 AS event_val,​
      c.value / 1000.0 AS gpu_mhz,​
      NULL AS cpu0_mhz,​
      NULL AS cpu6_mhz,​
      NULL AS thermal_c​
    FROM counter AS c​
    JOIN gpu_counter_track AS g ON c.track_id = g.id​
    WHERE g.name = 'gpufreq'​
​
    UNION ALL​
​
    SELECT​
      c.ts,​
      'cpu_freq' AS track_kind,​
      'cpu' || CAST(ct.cpu AS TEXT) AS track_name,​
      c.value / 1000.0 AS event_val,​
      NULL AS gpu_mhz,​
      CASE WHEN ct.cpu = 0 THEN c.value / 1000.0 END AS cpu0_mhz,​
      CASE WHEN ct.cpu = 6 THEN c.value / 1000.0 END AS cpu6_mhz,​
      NULL AS thermal_c​
    FROM counter AS c​
    JOIN cpu_counter_track AS ct ON c.track_id = ct.id​
    WHERE ct.name = 'cpufreq'​
​
    UNION ALL​
​
  SELECT​
    c.ts,​
    'thermal' AS track_kind,​
    t.name AS track_name,​
    CASE WHEN c.value > 200.0 THEN c.value / 1000.0 ELSE c.value
END AS event_val,​
    NULL AS gpu_mhz,​
    NULL AS cpu0_mhz,​
    NULL AS cpu6_mhz,​
    CASE WHEN c.value > 200.0 THEN c.value / 1000.0 ELSE c.value
END AS thermal_c​
  FROM counter AS c​
  JOIN counter_track AS t ON c.track_id = t.id​
  WHERE (LOWER(t.name) GLOB '*temp*' OR LOWER(t.name) GLOB
'*therm*' OR LOWER(t.name) GLOB '*tj*')​
    AND t.id NOT IN (SELECT id FROM gpu_counter_track)​
    AND t.id NOT IN (SELECT id FROM cpu_counter_track)​
),​
state_epochs AS (​
  SELECT​
    ts,​
           track_kind,​
           track_name,​
           event_val,​
           gpu_mhz,​
           cpu0_mhz,​
           cpu6_mhz,​
           thermal_c,​
           COUNT(gpu_mhz) OVER (ORDER BY ts ROWS BETWEEN UNBOUNDED
      PRECEDING AND CURRENT ROW) AS gpu_epoch,​
           COUNT(cpu0_mhz) OVER (ORDER BY ts ROWS BETWEEN UNBOUNDED
      PRECEDING AND CURRENT ROW) AS cpu0_epoch,​
           COUNT(cpu6_mhz) OVER (ORDER BY ts ROWS BETWEEN UNBOUNDED
      PRECEDING AND CURRENT ROW) AS cpu6_epoch,​
           COUNT(thermal_c) OVER (ORDER BY ts ROWS BETWEEN UNBOUNDED
      PRECEDING AND CURRENT ROW) AS therm_epoch​
         FROM raw_events​
      )​
      SELECT​
         ts,​
         ROUND((ts - MIN(ts) OVER ()) / 1e6, 3) AS rel_ms,​
         track_kind,​
         track_name,​
         ROUND(event_val, 2) AS changed_value,​
         ROUND(MAX(gpu_mhz) OVER (PARTITION BY gpu_epoch), 2) AS
      active_gpu_mhz,​
         ROUND(MAX(cpu0_mhz) OVER (PARTITION BY cpu0_epoch), 2) AS
      active_cpu0_mhz,​
         ROUND(MAX(cpu6_mhz) OVER (PARTITION BY cpu6_epoch), 2) AS
      active_cpu6_mhz,​
         ROUND(MAX(thermal_c) OVER (PARTITION BY therm_epoch), 2) AS
      latest_thermal_c​
      FROM state_epochs​
      ORDER BY ts, track_kind;​


Section b: Adreno 830 and 840 Vulkan Capability Reports, Driver Diffs,
and Submission Privacy
Auditing your Z Fold 7's stock Qualcomm 512.800.39 build against newer Adreno 830 releases
(512.800.64 through 512.891.7), Snapdragon 8 Elite Gen 5's Adreno 840 (512.842.19), and
Mesa Turnip (26.1–27.0-devel) clarifies why emulators and desktop translation layers gain
stability or speed under Turnip on identical Adreno 830 hardware (vendorID 0x5143, deviceID
0x44050001, kernel GPU name Adreno830v2 in
https://github.com/Droid-Deck/DroidDeck/issues/3146, older than 1 Nov 2026) [secondary:
article/forum]. Using standard Vulkan version bit-packing (major << 22) | (minor << 12) | patch
verified against Qualcomm logs (512.800.1 = 0x80320001 in
reddit.com/r/btd6/comments/1sa9pkf/ and 512.800.72 = 2150760520 / 0x80320048 in
mysupport.qualcomm.com 0D5dK00000T7hESSAZ, older than 1 Nov 2026), your 512.800.39
driver encodes as 0x80320027 (2150760487) and Vulkan 1.3.284 encodes as 0x40311c
(4206876) [secondary: article/forum] [inference: yours].
Two architectural takeaways emerge from this capability breakdown. First, Qualcomm has kept
all observed Samsung Adreno 830 512.800.x drivers (512.800.39 through 512.800.70) at
Vulkan 1.3.284 even when paired with Android 16's 1.4.0 loader
(https://github.com/Droid-Deck/DroidDeck/issues/3146 and issues/1282, older than 1 Nov
2026), introducing stock Vulkan 1.4 on Adreno 840 (512.842.19 in
https://mysupport.qualcomm.com/supportforums/s/question/0D5dK00000Uev6OSAR/, older
than 1 Nov 2026), whereas Mesa Turnip already exposes Vulkan 1.4.344–1.4.363 across
Adreno 830 and 840 (https://github.com/ARMSX2/ARMSX2/issues/895,
https://www.reddit.com/r/AndroidNativePorts/comments/1xnjdx2/, and
https://t.me/s/EmdeePCGames?before=5943, older than 1 Nov 2026) [secondary: article/forum].
Second, Qualcomm's 800.x branch implements core Vulkan 1.3 and VK_KHR_ray_query, but
omits pipeline libraries, memory-budget reporting, 3D/aliased sparse residency, and mesh
shaders [secondary: article/forum].

Findings

  ●​ On vulkan.gpuinfo.org, Samsung Adreno 830 reports reach 512.800.64 and
     non-Samsung Adreno 830 reports reach at least 512.891.7, while nearby Adreno
     810 runs 512.800.49–.53 and Adreno 840 runs 512.842.19 (Vulkan 1.4): Automated
     HTTP access to https://vulkan.gpuinfo.org/listdevices.php?platform=android was blocked
     by host anti-bot filtering (explained by maintainer Sascha Willems in
     https://github.com/SaschaWillems/vulkan.gpuinfo.org/issues/120, Aug 6–Sep 9, 2025 —
     older than 1 Nov 2026) [primary: code/doc]. Community audits of vulkan.gpuinfo.org
     (https://www.reddit.com/r/EmulationOnAndroid/comments/1woztou/, ~Oct 2026 — older
     than 1 Nov 2026) combined with device logs (Droid-Deck/DroidDeck#3146,
     DroidDeck#1282, reddit.com/r/EmulationOnAndroid/comments/1qnltng/,
     scribd.com/document/945411233, and mysupport.qualcomm.com
     0D5dK00000T7hESSAZ, all older than 1 Nov 2026) document the Qualcomm Adreno 830
     (0x5143:0x44050001) progression: 0.800.13, 512.800.1 (0x80320001), 512.800.35,
     512.800.39 (Vulkan 1.3.284, matching your Z Fold 7), 512.800.64 (Galaxy S25 SM-S931,
     newest Samsung Adreno 830 listed on vulkan.gpuinfo.org, Vulkan 1.3.284), 512.800.70
     (Vulkan 1.3.284, loader 1.4.0, conformance 1.3.8.0, 165 extensions, build 4e394f1848,
     Id1d5872b13, 1769788652), 512.800.72 (2150760520), and 512.891.7 (with extracted
     Adreno-Tools-Drivers packages reaching v891.11) [secondary: article/forum]. Nearby
     Adreno 810 phones ship 512.800.49 (Nothing Phone 3a) and 512.800.53 (Fairphone 6,
     where https://github.com/godotengine/godot/issues/115217, older than 1 Nov 2026,
     isolated a subpass corruption bug when render area equals display surface size), while
     Snapdragon 8 Elite Gen 5's Adreno 840 (0x44050A31 in web3dsurvey.com) ships
     512.842.19 on Vulkan 1.4 (mysupport.qualcomm.com 0D5dK00000Uev6OSAR, older
     than 1 Nov 2026) [secondary: article/forum].
  ●​ Sparse residency and aliasing on Qualcomm 800.x enables 2D and buffer sparse
     residency but disables 3D sparse residency, aliased residency, and shader
     residency ops: A full DXVK/Vulkan feature log on Adreno 830 (0.800.13 in
     https://github.com/termux/termux-packages/issues/22634, Nov 2, 2025 — older than 1
     Nov 2026) reports sparseBinding: 1, sparseResidencyBuffer: 1,
     sparseResidencyImage2D: 1,
     sparseResidency2Samples/4Samples/8Samples/16Samples: 1, and sparse queue family
     0, but sparseResidencyImage3D: 0, sparseResidencyAliased: 0,
     shaderResourceResidency: 0, and shaderResourceMinLod: 0 (with DXVK reporting
     Memory type mask for sparse resources: 0x0) [secondary: article/forum].
●​   Pipeline libraries (VK_EXT_graphics_pipeline_library and
     VK_KHR_pipeline_library) are unsupported on Qualcomm 800.x (0) but supported
     in Mesa Turnip: Qualcomm 800.x logs VK_EXT_graphics_pipeline_library:
     graphicsPipelineLibrary : 0 (termux/termux-packages#22634, Nov 2, 2025 — older than 1
     Nov 2026), whereas Turnip supports graphicsPipelineLibrary
     (https://github.com/AurelioB/totk-android/blob/main/games/totk/android/APP.md,
     Droid-Deck/Drivers/releases Mesa 27.0.0-devel commit 497c9e9ef4, and
     https://pastein.ru/t/4Xf, older than 1 Nov 2026), which a community guide
     (https://droidports.com/guides/mesa-turnip-drivers-android-guide/, Oct 28, 2026 — older
     than 1 Nov 2026) credits with eliminating 200 ms+ shader-compile stalls [primary:
     code/doc] [secondary: article/forum].
●​   Mesh shaders (VK_EXT_mesh_shader) remain disabled on stock Qualcomm
     Adreno 830 drivers up to 512.891.7 and exist on Turnip only as a Linux
     compute-emulation patch: Droid-Deck/DroidDeck#3146 reports
     VK_EXT_mesh_shader: No on Qualcomm 512.800.70, and forum verification of
     vulkan.gpuinfo.org (reddit.com/r/EmulationOnAndroid/comments/1woztou/, ~Oct 2026 —
     older than 1 Nov 2026) reports that 512.800.64 and 512.891.7 still omit both
     VK_EXT_mesh_shader and VK_KHR_ray_tracing_pipeline (while exposing
     VK_KHR_ray_query: Yes) [secondary: article/forum]. In
     https://github.com/Droid-Deck/Drivers/releases (DD-Turnip v1.4.0, Mesa 27.0.0-devel
     commit f53fafe8992bc5b7fc2d46e25465bded27ae39ba), VK_EXT_mesh_shader is listed
     only under a Linux compute-emulation patch
     (linux/0001-tu-mesh-shader-emulation.patch) [primary: code/doc].
●​   Memory budget (VK_EXT_memory_budget) is absent on Adreno 830 Vulkan 1.3.284
     stock builds (confirmed in a Dec 6, 2026 log) but enabled in Mesa Turnip: A
     December 6, 2026 runtime log (newer than 1 Nov 2026,
     https://gist.github.com/HugsLibRecordKeeper/49010aa78ae739e90c994c3dda067549) on
     'Adreno (TM) 830' (IntegratedGpu, Vulkan 1.3.284) records VK_EXT_memory_budget
     unavailable, consistent with 0.800.13 (VK_EXT_memory_budget: 0, memoryPriority: 0,
     pageableDeviceLocalMemory: 0 in termux/termux-packages#22634) [secondary:
     article/forum]. Turnip exposes VK_EXT_memory_budget on Adreno 830
     (https://github.com/ARMSX2/ARMSX2/issues/895 on PurpleVK 26.1.0-devel commit
     1c4d081f8c, older than 1 Nov 2026) and tracks heap budgets across instances via Mesa
     commits 515a6b045b and a5b7ecdf79 (Droid-Deck/Drivers/releases) [primary: code/doc]
     [secondary: article/forum].
●​   Descriptor support on Qualcomm 800.x covers VK_EXT_descriptor_indexing and
     nullDescriptor, whereas Turnip adds VK_KHR_push_descriptor,
     VK_EXT_descriptor_buffer, VK_EXT_mutable_descriptor_type, and
     VK_EXT_extended_dynamic_state3: Qualcomm 512.800.70 and 0.800.13 support
     VK_EXT_descriptor_indexing, VK_EXT_robustness2 (nullDescriptor: 1,
     robustBufferAccess2: 1, robustImageAccess2: 1), VK_KHR_maintenance5, and
     textureCompressionBC: 1, while omitting VK_EXT_extended_dynamic_state3
     (DroidDeck#3146; under winevulkan.dll, 0.800.13 also logged bufferDeviceAddress: 0 in
     termux-packages#22634) [secondary: article/forum]. Turnip on Adreno 830
     (ARMSX2#895, Droid-Deck/Drivers/releases commits cd38201df6 and 39ab13b615, and
     an Adreno 830 5143:44050000 DRM/Wine vulkan:init_physical_device trace at
     https://pastein.ru/t/4Xf, older than 1 Nov 2026) exposes VK_KHR_push_descriptor,
     VK_EXT_descriptor_buffer, VK_EXT_mutable_descriptor_type, and
     VK_EXT_extended_dynamic_state3 [primary: code/doc] [secondary: article/forum].
  ●​ VulkanCapsViewer (de.saschawillems.vulkancapsviewer v4.13) works on an
     unrooted Samsung retail phone (via GUI install, no root required) and uploads no
     IMEI or Google account ID, but serializes firmware build strings, active Vulkan
     layers, and publicly searchable submitter names: Released Aug 22, 2026 (v4.13 build
     48, targeting Android 16 / API 36, SHA-256
     8c40dc818ad3ea867d5dc09112db76c17f6854afb6d4dd070ee91cfa5fece5db on
     https://www.apkmirror.com/apk/sascha-willems/hardware-capsviewer-for-vulkan/hardware
     -capsviewer-for-vulkan-4-13-release/, verified current on Nov 14, 2026 — newer than 1
     Nov 2026 check on https://hardware-capsviewer-for-vulkan.soft112.com/, and Debian
     source index https://sources.debian.org/src/vulkan-caps-viewer/4.11+dfsg-1/ dated Dec 8,
     2026), the Android APK requests only INTERNET and ACCESS_NETWORK_STATE
     [primary: code/doc] [secondary: article/forum]. Note that the non-visual CLI flags
     (--upload, -s) in
     https://github.com/SaschaWillems/VulkanCapsViewer/blob/master/main.cpp (copyright
     2016–2023, older than 1 Nov 2026) apply to desktop Qt binaries rather than adb shell, so
     submission on Android uses the app's GUI [primary: code/doc] [inference: yours]. Source
     inspection of
     https://github.com/SaschaWillems/VulkanCapsViewer/blob/master/vulkanDeviceInfo.cpp
     (readPlatformDetails() under #if defined(__ANDROID__) and toJson(), older than 1 Nov
     2026) shows the JSON uploaded to uploadreport.php
     (https://github.com/SaschaWillems/vulkan.gpuinfo.org/blob/master/submitreport.php)
     contains: (1) ro.product.manufacturer, ro.product.model, ro.build.id, and
     ro.build.version.incremental (identifying exact carrier/regional OTA firmware); (2)
     deviceUUID, driverUUID, deviceLUID, vendorID, deviceID, and enumerated layers
     (revealing any globally enabled debug layers); and (3) optional submitter and comment
     strings (settings.h), where submitter is publicly indexed at
     vulkan.gpuinfo.org/listreports.php?submitter=...
     (https://github.com/SaschaWillems/VulkanCapsViewer/issues/223, Nov 22, 2024 — older
     than 1 Nov 2026) [primary: code/doc]. Beware of
     https://github.com/SaschaWillems/VulkanCapsViewer/issues/281 (opened Sep 18, 2026
     — older than 1 Nov 2026), which reports crashes on Galaxy S25 Ultra running Android 16
     / One UI 8.5, and #277 / #266 (Aug/Feb 2026), where unreachable gpuinfo.org endpoints
     stall window startup [primary: code/doc].

What I Could Not Verify

  ●​ Direct vulkan.gpuinfo.org report IDs for Galaxy Z Fold 7 (SM-F966*) and native
     512.800.39 flags for VK_KHR_push_descriptor, VK_EXT_descriptor_buffer, and
     bufferDeviceAddress: Live scraping of
     https://vulkan.gpuinfo.org/listdevices.php?platform=android was blocked by host anti-bot
     rules, so exact displayreport.php?id=... integers and native Android (non-winevulkan.dll)
     values for those three flags on 512.800.39 vs. 512.800.64 were not found (searched
     vulkan.gpuinfo.org, SaschaWillems/VulkanCapsViewer issues, GitHub gists, and
     Reddit/XDA logs).
  ●​ Mesa Turnip sparse residency flags on Android KGSL (tu_knl_kgsl.cc) and
     vulkan.gpuinfo.org HTTP server IP-log retention: Neither a complete
     VkPhysicalDeviceFeatures sparse dump for Turnip on Adreno 830 KGSL nor server-side
     IP-logging configuration behind uploadreport.php was not found (searched
     Droid-Deck/Drivers, ARMSX2#895, and SaschaWillems/vulkan.gpuinfo.org).

Recommended Actions

  1.​ Clear any lingering global Vulkan debug-layer settings over adb shell so injected layer
      names are not recorded into VulkanCapsViewer's layers array
      (Gracker/android-internals-wiki 11-gpu-debug-agi-frame-analysis.md):​
      adb shell settings delete global enable_gpu_debug_layers​
      adb shell settings delete global gpu_debug_app​
      adb shell settings delete global gpu_debug_layers​
      adb shell settings delete global gpu_debug_layer_app​

  2.​ Install Hardware CapsViewer for Vulkan v4.13 (de.saschawillems.vulkancapsviewer) from
      Google Play (or adb install of the Sascha Willems–signed v4.13 APK) on an unfiltered
      internet connection, tap Save Report first (VulkanCapsViewer#271 offline workflow) to
      export your local 512.800.39 JSON report, and inspect
      core12Features.bufferDeviceAddress, sparseProperties, and extensions offline.
  3.​ If you tap Upload in VulkanCapsViewer to submit the stock 512.800.39 report to
      vulkan.gpuinfo.org, leave Submitter and Comment blank so no searchable name is
      indexed on listreports.php?submitter=... (accepting that ro.product.model and
      ro.build.version.incremental are always sent). Do not upload custom adrenotools Turnip
      reports to the public stock device database; inspect Turnip capabilities locally via your
      own app log or a custom bylaws/vkcaps-adrenotools build.

Section c: Frame and Display Timing, Android Vulkan Loader WSI,
and Adrenotools Turnip
Replacing Qualcomm's proprietary Vulkan ICD per-app with Mesa Turnip via libadrenotools
does not strip out Android's swapchain or display-timing support because Android's Vulkan
architecture places VK_KHR_swapchain and VK_GOOGLE_display_timing inside
/system/lib64/libvulkan.so
(https://android.googlesource.com/platform/frameworks/native/+/refs/heads/main/vulkan/libvulka
n/swapchain.cpp, blob 09b0a145aff2b8271b01faf02917de996b657c46, older than 1 Nov 2026)
rather than inside the vendor HAL driver [primary: code/doc]. Tracing the namespace hooks in
bylaws/libadrenotools down through Mesa's src/vulkan/runtime/vk_android.c shows how
presentation timestamps and kernel sync fences flow across the driver boundary [primary:
code/doc] [inference: yours].
Because swapchain.cpp derives VK_GOOGLE_display_timing outputs from ANativeWindow
timestamps backed by the GPU release-to-queue acquire fence
(vkQueueSignalReleaseImageANDROID) and SurfaceFlinger/HWComposer composition and
present fences, Turnip participates in the exact same display-timing feedback loop whenever an
app opens Vulkan through adrenotools_open_libvulkan [primary: code/doc] [inference: yours].
Only apps that bypass /system/lib64/libvulkan.so completely by calling raw
dlopen("libvulkan_freedreno.so") (such as headless compute loaders like ncnn simplevk.h in
https://github.com/nihui/mesa-turnip-android-driver, older than 1 Nov 2026) lose Android's WSI
and display-timing layer [secondary: article/forum] [inference: yours].

Findings

  ●​ VK_GOOGLE_display_timing is the active Vulkan display-timing extension on
     Android 16 (swapchain.cpp, works inside any Vulkan/Turnip app without root),
     whereas VK_EXT_present_timing requires Android 17 (API 37): Official Android
     documentation
     (https://developer.android.com/games/develop/vulkan/frame-pacing-extensions, updated
     Jun 5, 2026 — older than 1 Nov 2026) and the Android 17 CDD ([C-SR-3] in
     https://source.android.com/docs/compatibility/17/android-17-cdd and
     frameworks/native/vulkan/vkprofiles/profiles/VP_ANDROID_17_requirements.json at
     android-17.0.0_r1) state that VK_EXT_present_timing (merged in Khronos Vulkan 1.4.335
     on Nov 26, 2025,
     https://github.com/KhronosGroup/Vulkan-Docs/blob/main/ChangeLog.adoc and
     https://www.phoronix.com/news/VK_EXT_present_timing-Merged — older than 1 Nov
     2026) is introduced in Android 17 (API 37) and does not work on Android 16 [primary:
     code/doc] [secondary: article/forum]. Both extensions use CLOCK_MONOTONIC on
     Android; VK_EXT_present_timing adds
     VK_SWAPCHAIN_CREATE_PRESENT_TIMING_BIT_EXT, VkPresentId2KHR
     (VK_KHR_present_id2), VK_TIME_DOMAIN_PRESENT_STAGE_LOCAL_EXT /
     VK_TIME_DOMAIN_SWAPCHAIN_LOCAL_EXT, and VRR/ARR-capable
     relative/absolute target times
     (https://docs.vulkan.org/features/latest/features/proposals/VK_EXT_present_timing.html,
     older than 1 Nov 2026) [primary: code/doc]. On Android 16 (API 36), applications (and
     Swappy) use VK_GOOGLE_display_timing (vkGetRefreshCycleDurationGOOGLE via
     native_window_get_refresh_cycle_duration and vkGetPastPresentationTimingGOOGLE
     via TimingInfo::calculate in frameworks/native/vulkan/libvulkan/swapchain.cpp blob
     09b0a145aff2b8271b01faf02917de996b657c46, computing actualPresentTime,
     earliestPresentTime, and presentMargin from timestamp_actual_present_time_,
     timestamp_composition_latch_time_, and timestamp_render_complete_time_, capped at
     MAX_TIMING_INFOS = 10 and MIN_NUM_FRAMES_AGO = 5) [primary: code/doc].
     Additionally, Android 16 (API 36) added native ADPF surface pacing hooks
     APerformanceHint_setNativeSurfaces and ASessionCreationConfig_setUseAutoTiming in
     https://android.googlesource.com/platform/frameworks/base/+/main/native/android/libandr
     oid.map.txt (older than 1 Nov 2026) for in-app pacing [primary: code/doc]. Neither
     VK_GOOGLE_display_timing nor ADPF can be toggled externally via adb shell on a
     third-party app unless that app calls them or permits Vulkan layer injection [inference:
     yours].
  ●​ A Turnip driver loaded through libadrenotools in a third-party app exposes the
     same VK_GOOGLE_display_timing path as the system Qualcomm driver: In
     https://github.com/bylaws/libadrenotools/blob/master/include/adrenotools/driver.h (lines
     13–31) and src/driver.cpp (lines 19–97, copyright 2021 — older than 1 Nov 2026),
     adrenotools_open_libvulkan creates an isolated linker namespace
   "adrenotools-libvulkan", preloads libhook_impl.so and libmain_hook.so, and returns
   linkernsbypass_namespace_dlopen_unique("/system/lib64/libvulkan.so", ...) (line 96)
   [primary: code/doc]. When frameworks/native/vulkan/libvulkan/driver.cpp (blob
   28c1b5f66330fc8e2fece8a2ea517cf97e5c1d75) loads the hardware HAL ("vulkan." +
   lib_name + ".so"), hook_android_load_sphal_library (lines 145–159) and
   hook_android_dlopen_ext (lines 38–143) in
   https://github.com/bylaws/libadrenotools/blob/master/src/hook/hook_impl.cpp match
   strstr(filename, "vulkan.") and load libvulkan_freedreno.so inside driverNs [primary:
   code/doc]. Because /system/lib64/libvulkan.so (swapchain.cpp) remains the active WSI
   provider, VK_GOOGLE_display_timing operates identically, provided SkiaVK has not
   already loaded a Vulkan driver instance before hook setup (a limitation noted in
   hook_impl.cpp lines 127–128) [primary: code/doc] [inference: yours].
●​ Android's Vulkan loader (frameworks/native/vulkan/libvulkan) gates external adb
   layer injection on debuggability/injectLayers.enable and lowers WSI to
   VK_ANDROID_native_buffer, which Mesa's vk_android.c implements: In
   frameworks/native/vulkan/libvulkan/layers_extensions.cpp (commit d089ca1, commit
   331ea664c89d24657a533aeb16952a47762bbc42^, and commit
   978ad0539a48a36cb9497dbe258aa7cef6d43553 — older than 1 Nov 2026) and
   loader.cpp (commit a9e5703), /data/local/debug/vulkan requires ro.debuggable=1 +
   PR_GET_DUMPABLE, while global adb shell settings put global
   enable_gpu_debug_layers 1 layer injection works on unrooted retail phones only if the
   target app sets android:debuggable="true", calls prctl(PR_SET_DUMPABLE, 1), or
   targets API 30+ with <meta-data
   android:name="com.android.graphics.injectLayers.enable" android:value="true"/>
   [primary: code/doc] [secondary: article/forum]. For WSI, swapchain.cpp implements
   VK_KHR_surface, VK_KHR_android_surface, VK_KHR_swapchain, and
   VK_GOOGLE_display_timing, calling down into the ICD via VK_ANDROID_native_buffer
   (VkNativeBufferANDROID, AcquireImageANDROID with dup(fence_fd), and
   vkQueueSignalReleaseImageANDROID) [primary: code/doc]. Mesa's src/vulkan/wsi/
   (wsi_common.c lines 68–75, 1434; wsi_common_drm.c lines 48–87;
   wsi_common_wayland.c; wsi_common_x11.c, cited in
   deepwiki.com/uzairdeveloper223/mesa-anv-only/8.1-wsi-common-infrastructure and
   code.hyprland.org/fdo-mirrors/mesa/src/tag/mesa-18.1.0-rc2/src/vulkan/wsi, older than 1
   Nov 2026) handles Linux DRM/Wayland/X11 swapchains rather than Android's native
   window system [primary: code/doc] [secondary: article/forum]. On Android, Turnip
   (src/freedreno/vulkan/tu_device.cc lines 3833–3857 cited in
   AurelioB/totk-android/.../APP.md, tu_android.h, tu_knl_kgsl.cc, .ANDROID_native_buffer =
   true in tu_device.c, older than 1 Nov 2026) delegates to Mesa's shared Android runtime
   (src/vulkan/runtime/vk_android.c, plus vk_android_native_buffer.h updated at Mesa
   commit 159aec41 on Nov 1, 2026) providing vk_common_AcquireImageANDROID,
   vk_common_QueueSignalReleaseImageANDROID (SYNC_FD semaphore/fence
   import-export in docs.mesa3d.org/relnotes/22.0.0.html and commit
   bb0c3c673b48b5b26c5ca516e6634c1d926c0a63), and vk_android_init_deferred_image()
   for ANB v8+ aliased swapchain buffers—validated when Turnip passed official Khronos
   Android Vulkan 1.3 conformance
   (https://www.collabora.com/news-and-blog/news-and-events/mesa-on-android-how-we-br
   ought-turnip,-skiavk,-and-cuttlefish-to-ci.html, Sep 10, 2026 — older than 1 Nov 2026)
   [primary: code/doc] [secondary: article/forum].
●​ AChoreographer frame timelines and ASurfaceControl present-fence timestamps
   work on unrooted retail phones as in-app NDK APIs, while SurfaceFlinger
   FrameTimeline exposes their compositor-side results over adb shell perfetto for all
   apps: In
   https://android.googlesource.com/platform/frameworks/native/+/refs/tags/android-15.0.0_r
   20/include/android/choreographer.h (blob
   2622a01935e171e425375cc58f72405097afb332, older than 1 Nov 2026),
   AChoreographer_postFrameCallback64 (API 29) supplies a single CLOCK_MONOTONIC
   start time, whereas AChoreographer_postVsyncCallback (API 33) supplies
   AChoreographerFrameCallbackData candidate timelines
   (getPreferredFrameTimelineIndex, getFrameTimelineVsyncId returning AVsyncId,
   getFrameTimelineExpectedPresentationTimeNanos, and
   getFrameTimelineDeadlineNanos) [primary: code/doc]. In
   https://android.googlesource.com/platform/frameworks/native/+/refs/tags/android-15.0.0_r
   20/include/android/surface_control.h (blob
   6323333429029400a32941068013cfd9d3fb740d) and
   frameworks/base/native/android/surface_control.cpp, apps attach AVsyncId via
   ASurfaceTransaction_setFrameTimeline (API 33; API 36 adds setBufferWithRelease) and
   read actual latch time (ASurfaceTransactionStats_getLatchTime, API 29) and display
   scanout present-fence FDs (ASurfaceTransactionStats_getPresentFenceFd, API 29,
   backed by kernel drivers/dma-buf/sync_file.c and dma-fence.c) inside
   ASurfaceTransaction_setOnComplete (Gracker/android-internals-wiki
   06-surfacecontrol-hardwarebuffer-renderer.md, older than 1 Nov 2026) [primary:
   code/doc] [secondary: article/forum]. Externally over adb shell perfetto,
   services/surfaceflinger/Scheduler/FrameTimeline.cpp (android-17.0.0_r1) exports these
   exact SurfaceFrame and DisplayFrame timestamps into expected_frame_timeline_slice
   and actual_frame_timeline_slice (https://perfetto.dev/docs/data-sources/frametimeline,
   API 31+, older than 1 Nov 2026) across every app on an unrooted Samsung phone
   [primary: code/doc] [secondary: article/forum].
●​ dumpsys SurfaceFlinger --timestats (and --latency) works over adb shell on
   unrooted retail phones for Vulkan and Turnip surfaces, whereas dumpsys gfxinfo
   framestats misses native Vulkan render loops: adb shell dumpsys SurfaceFlinger
   --timestats (-clear -enable, -dump, -disable,
   https://developer.android.com/topic/performance/issues/slow-session, older than 1 Nov
   2026) works without root across all BLAST SurfaceView layers, reporting totalFrames,
   averageFPS, and per-millisecond presentToPresent histograms [primary: code/doc].
   Legacy adb shell dumpsys SurfaceFlinger --latency "<LayerName>" works without root
   and prints the display refresh period (ns) followed by up to 127 rows of
   (desiredPresentTime, actualPresentTime, frameReadyTime) in CLOCK_MONOTONIC ns
   (https://blog.csdn.net/xuanfengwuxiang/article/details/144726643 and
   https://codefuturesql.top/post/android_get_frame_data/, older than 1 Nov 2026), where
   frameReadyTime is the GPU acquire-fence signal timestamp and actualPresentTime is
   the display present-fence timestamp [secondary: article/forum] [inference: yours], though
   BLAST layers require exact SurfaceView[...]@0(BLAST)#id names and are more reliably
   captured via --timestats [inference: yours]. Conversely, adb
   sh[span_170](start_span)[span_170](end_span)ell dumpsys gfxinfo <package>
   framestats (frameworks/base/libs/hwui/FrameInfo.h and CTS
   https://android.googlesource.com/platform/cts/+/5003e65%5E%21/, older than 1 Nov
     2026) works over adb shell without root only for Android HWUI (RenderThread) Views
     (IntendedVsync..FrameCompleted..GpuCompleted), emitting zero gameplay frame rows
     for native Vulkan/Turnip SurfaceView engines
     (https://stackoverflow.com/questions/63708828, questions/78399054, and
     https://discussions.unity.com/t/no-profiledata-is-being-generated-by-the-adb-shell-dumpsy
     s-gfxinfo-package-name-framestats-command/345753, older than 1 Nov 2026) [primary:
     code/doc] [secondary: article/forum].

What I Could Not Verify

  ●​ Exact line numbers for QueuePresentKHR in AOSP main swapchain.cpp (blob
     09b0a145aff2b8271b01faf02917de996b657c46): While TimingInfo::calculate,
     get_refresh_duration, AcquireImageANDROID, and older snapshot line citations
     (swapchain.cpp#141, #1426, #1438 in blog.csdn.net/dengfuma/article/details/163616699
     and docs.rs/wgpu-hal/.../native.rs.html) were inspected, exact line numbers for
     QueuePresentKHR in blob 09b0a145aff2b8271b01faf02917de996b657c46 were not
     found because the AOSP Gitiles text extract omitted line numbers and truncated
     QueuePresentKHR.
  ●​ One UI 8 SurfaceFlinger --latency row population on BLAST SurfaceView layers:
     Whether Samsung's Android 16 SurfaceFlinger populates the 127-frame --latency buffer
     for BLAST layers or returns empty rows (requiring --timestats and Perfetto
     FrameTimeline) was not found without live execution on Z Fold 7 firmware.

Recommended Actions

  1.​ Measure live Vulkan or adrenotools Turnip SurfaceView pacing over adb shell using
      SurfaceFlinger --timestats rather than dumpsys gfxinfo framestats:​
      adb shell dumpsys SurfaceFlinger --timestats -clear -enable​
      # Run stock 512.800.39 or adrenotools Turnip workload for 30-60
      seconds​
      adb shell dumpsys SurfaceFlinger --timestats -dump >
      fold7_timestats.txt​
      adb shell dumpsys SurfaceFlinger --timestats -disable​

  2.​ Extract per-frame compositor jank attribution (jank_type, present_type, on_time_finish,
      gpu_composition) from your Section (a) Perfetto trace in trace_processor_shell
      (https://perfetto.dev/docs/data-sources/frametimeline) to compare stock 512.800.39
      against adrenotools Turnip:​
      SELECT​
         p.name AS process_name,​
         a.name AS frame_token,​
         a.ts,​
         ROUND(a.dur / 1e6, 3) AS actual_frame_ms,​
         ROUND(e.dur / 1e6, 3) AS expected_budget_ms,​
         a.jank_type,​
         a.present_type,​
         a.on_time_finish,​
         a.gpu_composition​
      FROM actual_frame_timeline_slice AS a​
      JOIN process AS p USING (upid)​
      LEFT JOIN expected_frame_timeline_slice AS e​
        ON a.upid = e.upid AND a.surface_frame_token =
      e.surface_frame_token​
      ORDER BY a.ts;​


Section d: Five Cheapest Additions to an ADB-Only Measurement Kit
Ranked from lowest setup cost to highest diagnostic depth, the five additions below eliminate
ambiguity between shader/CPU stalls, erratic swapchain pacing, hidden KGSL clock drops, and
thermal throttling on an unrooted Samsung retail phone over adb shell [inference: yours].
Rank             Addition         Uncertainty        Works on         Cost         Privacy Caveat
                                  Reduced            Unrooted
                                                     Samsung via
                                                     adb shell?
1                dumpsys          Separates          Yes (verified on 1 shell line None (sensor
                 thermalservice OS/HAL               Samsung                       temperatures &
                 1 Hz loop        thermal            S24/A52)                      listener counts
                                  throttling                                       only)
                                  (Thermal
                                  Status 1..6)
                                  and °C caps
                                  from rendering
                                  bottlenecks
2                dumpsys          Replaces           Yes (all BLAST 3 shell        Low (lists
                 SurfaceFlinger average FPS layers)                   commands     package/Activit
                 --timestats      with 1 ms                                        y names of
                                  presentToPrese                                   visible layers)
                                  nt display
                                  histograms on
                                  Vulkan/Turnip
                                  SurfaceViews
3                getprop          Reveals            Yes (shell.te    2 shell      None (static
                 graphics.gpu.pr whether OEM allowlisted)             commands     daemon &
                 ofiler.support + gpu.counters                                     counter
                 perfetto --query (% utilization) is                               descriptors
                                  active and                                       only)
                                  dumps exact
                                  counter_ids
4                15s adb shell Replaces 5s           Yes              1 heredoc    High if raw
                 perfetto         app logs with (debugfs_tracin config             .perfetto-trace
                 (gpu_frequency sub-ms KGSL g allowlisted)                         is shared
                 +                GPU clocks                                       unredacted
                 FrameTimeline aligned to CPU
                 + thermal +      clocks,
Rank             Addition       Uncertainty     Works on        Cost            Privacy Caveat
                                Reduced         Unrooted
                                                Samsung via
                                                adb shell?
                 gpu_mem)         thermals, and
                                  per-frame jank
5                VulkanCapsVie Audits exact        Yes (APK          1 APK + 1 XML Moderate (OTA
                 wer v4.13 local 512.800.39        install; manifest tag           incremental
                 JSON +           extensions/limit tag for own                     build ID &
                 injectLayers.en s offline;        APK)                            active layer
                 able in own test unlocks retail                                   names)
                 APK              adb Vulkan
                                  layer injection
Findings

    ●​ Rank 1 — adb shell dumpsys thermalservice (1 Hz polling; works on unrooted
       Samsung retail phones via adb shell): Verified on retail Samsung Galaxy S24 hardware
       in
       https://chromium.googlesource.com/infra/luci/python-adb/+/1e1b3027ae573ab5cd21d179
       746b6a35780513e1/high_test.py and Galaxy A52 in
       https://android.stackexchange.com/questions/246774/ (both older than 1 Nov 2026)
       [primary: code/doc] [secondary: article/forum]. Expected output shows Thermal
       Status:[span_193](start_span)[span_193](end_span)[span_195](start_span)[span_195](e
       nd_span) 0 (0=NONE, 1=LIGHT, 2=MODERATE, 3=SEVERE, 4=CRITICAL,
       5=EMERGENCY, 6=SHUTDOWN, scribd.com/document/894591627), HAL connection:
       ThermalHAL AIDL 1 connected: yes, Current temperatures from HAL: entries such as
       Temperature{mValue=41.5, mType=0, mName=AP, mStatus=1} [illustration] and
       Temperature{mValue=39.2, mType=3, mName=SKIN, mStatus=1} [illustration] (mType
       0=CPU/AP, 1=GPU, 2=BATTERY, 3=SKIN, 4=USB, 5=PA), and TemperatureThreshold
       arrays [primary: code/doc] [secondary: article/forum]. Privacy caveat: None—outputs
       sensor readings and callback counts with no user or package identifiers.
    ●​ Rank 2 — adb shell dumpsys SurfaceFlinger --timestats (works on unrooted
       Samsung retail phones via adb shell): Documented in
       https://developer.android.com/topic/performance/issues/slow-session (older than 1 Nov
       2026) [primary: code/doc]. Expected output per layerName =
       SurfaceView[com.example.app/com.example.MainActivity]@0(BLAST)#1024 [illustration]
       reports totalFrames = 1800 [illustration], averageFPS = 59.840 [illustration], and
       presentToPresent histogra[span_172](start_span)[span_172](end_span)m (8ms=12
       16ms=1740 25ms=30 33ms=18 [illustration]), immediately exposing bimodal 8 ms / 25 ms
       pacing judder on a 120 Hz panel [primary: code/doc] [inference: yours]. Privacy caveat:
       Dumps layerName titles (including package and Activity names of notifications,
       keyboards, and background windows) across all recently active layers; strip non-target
       layers before sharing.
    ●​ Rank 3 — adb shell g[span_173](start_span)[span_173](end_span)etprop
       graphics.gpu.profiler.support & adb shell perfetto --query (works on unrooted
       Samsung retail phones via adb shell): Defined by Android 17 CDD Section 7.1.4.6
       (https://source.android.com/docs/com[span_174](start_span)[span_174](end_span)patibili
     ty/17/android-17-cdd, older than 1 Nov 2026) and permitted by
     system/sepolicy/private/shell.te [primary: code/doc]. Expected output prints true (or false)
     for graphics.gpu.profiler.support followed by registered data_sources descriptors
     (linux.ftrace, android.surfaceflinger.frametimeline, and—when
     OEM-enabled—gpu.counters / gpu.renderstages with GpuCounterSpec lines like
     counter_id: 1 name: "GPU % Utilization" [illustration]) [primary: code/doc]. Privacy
     caveat: None (hardware/service capability metadata only).
  ●​ Rank 4 — Combined 15-second adb shell perfetto capture (power/gpu_frequency +
     power/cpu_frequency + thermal/thermal_temperature + gpu_mem/gpu_mem_total +
     android.surfaceflinger.frametimeline; works on unrooted Samsung retail phones via
     adb shell): Backed by AOSP private/genfs_contexts, private/traced_probes.te, and
     private/perfetto.te (older than 1 Nov 2026) [primary: code/doc]. Expected output via our
     Section (a) trace_processor SQL query produces time-aligned rows such as
     rel_ms=142.310 | track_kind=gpu_freq | active_gpu_mhz=900.00 |
     active_cpu0_mhz=1804.80 | active_cpu6_mhz=4320.00 | latest_thermal_c=42.10
     [illustration] correlated with actual_frame_timeline_slice.jank_type [primary: code/doc].
     Privacy caveat: High if sharing raw .perfetto-trace files, which contain running package
     names, UIDs, thread names, and window titles across the phone; either sanitize with
     /system/bin/trace_redactor (private/file_contexts blob
     2bed8ed1366ceb437e0bb63ec4bc21b6603144b5 and private/perfetto.te) or share only
     the extracted SQL CSV [primary: code/doc].
  ●​ Rank 5 — VulkanCapsViewer v4.13 local JSON save + <meta-data
     android:name="com.android.graphics.injectLayers.enable" android:value="true"/>
     in your own research APK (works on unrooted Samsung retail phones via APK
     install + adb shell): VulkanCapsViewer v4.13 (de.saschawillems.vulkancapsviewer, Aug
     22, 2026 APK verified Nov 14, 2026 — newer than 1 Nov 2026 check) exports a complete
     JSON capability snapshot of 512.800.39 without root (vulkanDeviceInfo.cpp) [primary:
     code/doc] [secondary: article/forum]. Adding
     com.android.graphics.injectLayers.enable=true to a targetSdk >= 30 test APK
     (https://android.googlesource.com/platform/frameworks/native/+/331ea664c89d24657a53
     3aeb16952a47762bbc42%5E, vulkan/libvulkan/layers_extensions.cpp — older than 1
     Nov 2026) unlocks adb shell settings put global enable_gpu_debug_layers 1 for validation
     or custom VK_GOOGLE_display_timing logging layers on retail firmware [primary:
     code/doc] [secondary: article/forum]. Privacy caveat: Exported JSON contains
     ro.build.version.incremental, ro.product.model, and active layer names
     (vulkanDeviceInfo.cpp); delete global gpu_debug_* settings after each run.

What I Could Not Verify

  ●​ Galaxy Z Fold 7 specific mName thermal sensor keys in dumpsys thermalservice:
     While Galaxy S24 reports AP, BAT, CP, PA, SKIN, SUBBAT, and USB (high_test.py),
     whether Z Fold 7's foldable dual-battery/hinge layout adds extra mName labels was not
     found in public logs (searched Chromium python-adb tests and XDA/StackExchange
     thermalservice dumps).

Recommended Actions

  1.​ Start a 1 Hz thermalservice poll over adb shell during workload runs (first inspect adb
     shell dumpsys thermalservice un-grepped once to note all Fold 7 mName strings):​
     adb shell 'while true; do date +%H:%M:%S.%N; dumpsys
     thermalservice | grep -E "Thermal
     Status:|mName=(AP|GPU|SKIN|BAT|SUBBAT)"; sleep 1; done' >
     fold7_thermal_log.txt​

  2.​ Bracket your benchmark window with SurfaceFlinger --timestats and extract only the
      target SurfaceView block before sharing logs:​
      adb shell dumpsys SurfaceFlinger --timestats -clear -enable​
      # Run workload​
      adb shell dumpsys SurfaceFlinger --timestats -dump >
      fold7_sf_timestats.txt​
      adb shell dumpsys SurfaceFlinger --timestats -disable​

  3.​ Run the one-time GPU producer check (getprop graphics.gpu.profiler.support and perfetto
      --query > fold7_perfetto_producers.txt) to record any OEM gpu.counters IDs.
  4.​ Trigger the 15-second adb shell perfetto command from Section (a) Step 2 whenever
      Step 1 or Step 2 indicates throttling or pacing jitter, and share only aggregated SQL
      outputs (or redact with /system/bin/trace_redactor).
  5.​ Save your 512.800.39 JSON locally in VulkanCapsViewer v4.13, and in any custom
      targetSdk >= 30 Vulkan/adrenotools test harness APK, declare injectLayers.enable in
      AndroidManifest.xml so adb shell layer injection works without root:​
      <application android:label="Fold7VkHarness">​
         <meta-data​
               android:name="com.android.graphics.injectLayers.enable"​
               android:value="true" />​
      </application>​



3. Master Source Table
Source / URL / Commit Date & Vintage vs. 1     Label                  Cited In
/ File Path & Line       Nov 2026
https://gist.github.com/ 2026-12-06 (Newer     [secondary:
HugsLibRecordKeeper/ than 1 Nov 2026)          article/forum]
49010aa78ae739e90c9
94c3dda067549
(Adreno 830 Vulkan
1.3.284 runtime log
showing
VK_EXT_memory_bud
get unavailable)
https://github.com/goog 2026-12-04 for v59.2   [primary: code/doc]
le/perfetto/blob/main/C (Newer than 1 Nov
HANGELOG (v59.2 on 2026; earlier entries
2026-12-04; v59.0        older)
drawcall_stages on
Source / URL / Commit Date & Vintage vs. 1      Label                 Cited In
/ File Path & Line       Nov 2026
2026-10-22; v5.0
gpu_mem_total on
2020-07-01) &
README.md
https://sources.debian. 2026-12-08 (Newer       [primary: code/doc]
org/src/vulkan-caps-vie than 1 Nov 2026)
wer/4.11+dfsg-1/
(Debian
VulkanCapsViewer
source package
directory)
https://hardware-capsvi APK uploaded            [secondary:
ewer-for-vulkan.soft112 2026-08-22 (Older);     article/forum]
.com/ &                  catalog updated
https://www.apkmirror.c 2026-11-14 (Newer)
om/apk/sascha-willems
/hardware-capsviewer-f
or-vulkan/hardware-cap
sviewer-for-vulkan-4-13
-release/
(de.saschawillems.vulk
ancapsviewer v4.13
build 48, API 36)
https://github.com/The4 2026-11-01 (At 1 Nov [secondary:
12Banner/Banners-Tur 2026 cutoff)               article/forum]
nip/blob/A8xx/build_tur
nip_wayland.sh (note
on Mesa commit
159aec41 for
vk_android_native_buff
er.h)
https://github.com/Droid Late 2026 rolling tip  [primary: code/doc]
-Deck/Drivers/releases (inspected Dec 2026;
(DD-Turnip v1.4.0,       pre-Nov commits older)
Mesa 27.0.0-devel @
f53fafe8992bc5b7fc2d4
6e25465bded27ae39ba
; commits 712e23c1b3,
515a6b045b,
a5b7ecdf79,
497c9e9ef4,
cd38201df6,
39ab13b615)
https://android.googles AOSP main inspected [primary: code/doc]
ource.com/platform/fra Dec 2026 (code
Source / URL / Commit Date & Vintage vs. 1    Label                 Cited In
/ File Path & Line       Nov 2026
meworks/native/+/refs/ authored older than 1
heads/main/vulkan/libv Nov 2026)
ulkan/swapchain.cpp
(blob
09b0a145aff2b8271b01
faf02917de996b657c46
: TimingInfo::calculate,
get_refresh_duration,
AcquireImageANDROI
D,
VkNativeBufferANDROI
D)
https://android.googles AOSP main inspected [primary: code/doc]
ource.com/platform/fra Dec 2026 (authored
meworks/native/+/refs/ older than 1 Nov 2026)
heads/main/vulkan/libv
ulkan/driver.cpp (blob
28c1b5f66330fc8e2fec
e8a2ea517cf97e5c1d7
5: HAL
vulkan.<subname>.so
loading)
https://android.googles Authored older than 1 [primary: code/doc]
ource.com/platform/fra Nov 2026
meworks/native/+/d089
ca1/vulkan/libvulkan/lay
ers_extensions.cpp,
commit
331ea664c89d24657a5
33aeb16952a47762bbc
42^, commit
978ad0539a48a36cb94
97dbe258aa7cef6d435
53, & loader.cpp
commit a9e5703
https://android.googles AOSP main /           [primary: code/doc]
ource.com/platform/sys android15-release
tem/[span_118](start_s inspected Dec 2026
pan)[span_118](end_sp (rules older than 1 Nov
an)sepolicy/+/refs/head 2026)
s/main/private/traced_p
robes.te (blob
6a42eb281dea09d2cb2
38563a48c22784b07b6
8a), private/shell.te,
Source / URL / Commit Date & Vintage vs. 1     Label                   Cited In
/ File Path & Line        Nov 2026
public/shell.te,
private/perfetto.te (blob
07d43996c843c474851
729c88387cc564d14b7
6e),
private/genfs_contexts,
private/file_contexts
(blob
2bed8ed1366ceb437e0
bb63ec4bc21b6603144
b5),
private/coredomain.te
https://android.googles 2020-01-10 (Older than [primary: code/doc]
ource.com/kernel/msm/ 1 Nov 2026)
+/05fe60fb845b2d3d55
14355b2c2c52cc78a4a
182%5E%21/
(drivers/gpu/msm/kgsl_
trace_power.h lines
1–49, kgsl_pwrctrl.c
line 490) & commit
d43abf64bc9ae635a1c
d77b40b04e9f240cd06
0f (kgsl_pwrctrl.c hunk
@@ -2635,12
+2635,22 @@)
https://android.googles 2020-11-06 (Older than [primary: code/doc]
ource.com/kernel/msm/ 1 Nov 2026)
+/de9d7ec5355691aac
6ac53e1a8186fe54252
3548%5E2..de9d7ec53
55691aac6ac53e1a818
6fe542523548/
(drivers/gpu/msm/kgsl.c
, kgsl_sharedmem.h:
trace_gpu_mem_total)
https://github.com/qualc ~Sep 2026 / 2016      [primary: code/doc] /
omm-linux/kgsl            (Older than 1 Nov    [secondary:
(gfx-kernel.le.0.0,       2026)                article/forum]
commit 2583961),
kernel/msm
android-7.1.0_r0.2
kgsl_trace.h /
kgsl_pwrctrl.c, &
https://blog.csdn.net/we
Source / URL / Commit Date & Vintage vs. 1         Label                 Cited In
/ File Path & Line         Nov 2026
ixin_43228946/article/d
etails/170801226
(kgsl_trace.h:292/388/3
55)
https://perfetto.dev/doc Inspected Dec 2026        [primary: code/doc]
s/data-sources/gpu,        (core docs older than 1
https://perfetto.dev/doc Nov 2026)
s/analysis/stdlib-docs,
https://perfetto.dev/doc
s/data-sources/frameti
meline, &
protos/perfetto/config/g
pu/gpu_counter_config.
proto
https://github.com/goog 2024-06-17 & 2021          [primary: code/doc]
le/perfetto/issues/822 (Older than 1 Nov
(ftrace_config_muxer.c 2026)
c commit
10e7662e7dde44aff318
8d1ef0ad7db3cbe379b
1 line 293) &
issues/182
https://source.android.c 2021–2026 (Older than [primary: code/doc]
om/docs/compatibility/1 1 Nov 2026)
7/android-17-cdd,
android-cdd.pdf,
android-25q4-cdd, &
12/android-12-cdd
(Sections 7.1.4.2,
7.1.4.6, [C-1-6], [C-7-7],
[C-SR-3])
https://docs.mesa3d.or 2022–2026 (Older than [primary: code/doc]
g/perfetto.html            1 Nov 2026)
(gpu.counters.msm,
sudo pps-producer),
relnotes/22.0.0.html,
relnotes/22.3.0.html, &
commit
bb0c3c673b48b5b26c5
ca516e6634c1d926c0a
63
https[span_36](start_sp Authored older than 1 [primary: code/doc]
an)[span_36](end_span Nov 2026
)[span_38](start_span)[
span_38](end_span)://d
Source / URL / Commit Date & Vintage vs. 1     Label                 Cited In
/ File Path & Line       Nov 2026
ocs.qualcomm.com/bun
dle/publicresource/topic
s/80-71528-1/snapdrag
on_profiler.html,
80-70033-19/topic/debu
g.html,
nav/home/sdp.html,
nav/home/overview.htm
l, &
80-54323-2/introduction
.html
https://mysupport.qualc 2026 (Older than 1 Nov [secondary:
omm.com/supportforum 2026)                     article/forum]
s/s/question/0D5dK000
00T7hESSAZ/ (Adreno
830 0800.72 /
2150760520
QPrfVkFencePl crash
in sdp-cli 2026.6) &
0D5dK00000Uev6OSA
R (Adreno 840
512.842.19 Vulkan 1.4)
https://gith[span_47](st 2025-08-06 to         [primary: code/doc]
art_span)[span_47](en 2025-09-09 (Older than
d_span)[span_49](start 1 Nov 2026)
_span)[span_49](end_s
pan)[span_51](start_sp
an)[span_51](end_span
)[span_53](start_span)[
span_53](end_span)[sp
an_55](start_span)[spa
n_55](end_span)ub.co
m/SaschaWillems/vulka
n.gpuinfo.org/issues/12
0&
blob/master/submitrepo
rt.php
(uploadreport.php)
https://github.com/Sasc Up to Oct 2026 / #281 [primary: code/doc]
haWillems/VulkanCaps on 2026-09-18 (Older
Viewer                   than 1 Nov 2026)
(vulkanDeviceInfo.cpp,
main.cpp, settings.h,
vulkanCapsViewer.pro,
Issues #223, #266,
Source / URL / Commit Date & Vintage vs. 1      Label            Cited In
/ File Path & Line       Nov 2026
#271, #277, #281 on
2026-09-18) &
bylaws/vkcaps-adrenot
ools
https://www.reddit.com/ 2025–Oct 2026 (Older [secondary:
r/EmulationOnAndroid/ than 1 Nov 2026)          article/forum]
comments/1woztou/,
comments/1qnltng/
(512.800.39),
r/AndroidNativePorts/co
mments/1xnjdx2/
(Turnip A840 1.4.359),
r/btd6/comments/1sa9p
kf/ (512.800.1 =
0x80320001),
t.me/s/EmdeePCGame
s?before=5943 (Mesa
26.3.0-devel
8ea6e9dd417b Vulkan
1.4.363),
web3dsurvey.com
(0x44050A31),
scribd.com/document/9
45411233 (512.800.35)
https://github.com/Droid Nov 2025–2026 (Older [secondary:
-Deck/DroidDeck/issue than 1 Nov 2026)          article/forum]
s/3146 (512.800.70),
issues/1282
(512.800.64),
godotengine/godot/issu
es/115217
(512.800.1/.49/.53),
ARMSX2/ARMSX2/issu
es/895 (PurpleVK
26.1.0-devel
1c4d081f8c),
termux/termux-package
s/issues/22634
(0.800.13 full log),
pastein.ru/t/4Xf
(5143:44050000 trace)
https://droidports.com/g 2026-10-28 (Older than [secondary:
uides/mesa-turnip-drive 1 Nov 2026)             article/forum]
rs-android-guide/
(Adreno 8xx sliced
Source / URL / Commit Date & Vintage vs. 1     Label                   Cited In
/ File Path & Line        Nov 2026
architecture & Turnip
adrenotools packaging)
https://www.collabora.c 2026-09-10 (Older than [secondary:
om/news-and-blog/new 1 Nov 2026)               article/forum]
s-and-events/mesa-on-
android-how-we-brough
t-turnip,-skiavk,-and-cut
tlefish-to-ci.html
(vk_android_init_deferr
ed_image, ANB v8+,
Android Vulkan 1.3
conformance)
https://github.com/byla Copyright 2021 /       [primary: code/doc]
ws/libadrenotools/blob/ master inspected Dec
master/include/adrenot 2026 (Older than 1 Nov
ools/driver.h (lines      2026)
1–71), src/driver.cpp
(lines 19–97, 183–196),
&
src/hook/hook_impl.cpp
(lines 38–159)
https://github.com/Aurel 2018–2026 (Older than [primary: code/doc] /
ioB/totk-android/blob/m 1 Nov 2026)            [secondary:
ain/games/totk/android/                        article/forum]
APP.md
(tu_device.cc:3833-385
7),
code.hyprland.org/fdo-
mirrors/mesa
(tu_device.cc,
tu_knl_kgsl.cc,
src/vulkan/wsi),
repos.it-feel.com
(tu_device.c
.ANDROID_native_buff
er = true),
nihui/mesa-turnip-andro
id-driver (simplevk.h),
deepwiki.com
(wsi_common.c lines
68–75, 1434)
https://developer.androi Nov 2025–Jun 2026     [primary: code/doc] /
d.com/games/develop/v (Older than 1 Nov        [secondary:
ulkan/frame-pacing-ext 2026)                   article/forum]
ensions (2026-06-05),
Source / URL / Commit Date & Vintage vs. 1     Label                 Cited In
/ File Path & Line       Nov 2026
KhronosGroup/Vulkan-
Docs/blob/main/Chang
eLog.adoc,
docs.vulkan.org
VK_EXT_present_timin
g,
phoronix.com/news/VK
_EXT_present_timing-
Merged (2025-11-26)
https://android.googles 2024–2026 (Older than [primary: code/doc]
ource.com/platform/fra 1 Nov 2026)
meworks/native/+/refs/t
ags/android-15.0.0_r20
/include/android/choreo
grapher.h (blob
2622a01935e171e4253
75cc58f72405097afb33
2),
include/android/surface
_control.h (blob
6323333429029400a32
941068013cfd9d3fb740
d), &
frameworks/base/+/mai
n/native/android/libandr
oid.map.txt
https://github.com/Grac May–Oct 2026 (Older [secondary:
ker/android-internals-wi than 1 Nov 2026)      article/forum]
ki
(05-vulkan-hwui-multi-q
ueue.md,
06-surfacecontrol-hard
warebuffer-renderer.md
, 12-game-engine.md,
11-gpu-debug-agi-fram
e-analysis.md @
android-17.0.0_r1, AGI
v3.3.3
5f97b4fd99a9459320b7
82203ce2de5351a1e66
1) &
androidperformance.co
m (2026-05-04)
https://developer.androi Authored older than 1 [primary: code/doc]
d.com/topic/performanc Nov 2026
Source / URL / Commit Date & Vintage vs. 1     Label                   Cited In
/ File Path & Line        Nov 2026
e/issues/slow-session
(SurfaceFlinger
--timestats) &
topic/performance/mem
ory/guide/process-splitti
ng (adb shell perfetto
invocation)
https://chromium.googl Authored older than 1 [primary: code/doc] /
esource.com/infra/luci/p Nov 2026              [secondary:
ython-adb/+/1e1b3027                           article/forum]
ae573ab5cd21d179746
b6a35780513e1/high_t
est.py (Samsung S24
dumpsys
thermalservice),
android.stackexchange.
com/questions/246774,
xdaforums.com/t/my-ph
one-is-getting-hot.4805
390/, &
scribd.com/document/8
94591627
https://blog.csdn.net/xu 2016–2024 (Older than [primary: code/doc] /
anfengwuxiang/article/d 1 Nov 2026)            [secondary:
etails/144726643,                              article/forum]
blog.csdn.net/dengfum
a/article/details/163616
699,
docs.rs/wgpu-hal/.../nati
ve.rs.html,
codefuturesql.top/post/
android_get_frame_dat
a/,
stackoverflow.com/que
stions/63708828,
questions/78399054,
discussions.unity.com
345753, CTS commit
5003e65^!, &
FrameInfo.h
Internal verification     2026-12-08           [inference: yours]
calculation (Vulkan
bit-packing (512 << 22)
| (800 << 12) | 39 =
0x80320027 and
Source / URL / Commit Date & Vintage vs. 1    Label                   Cited In
/ File Path & Line    Nov 2026
SQLite PerfettoSQL
syntax verification)
4. Explicit Assumptions
  1.​ Zero invented device measurements: No live hardware measurements were recorded
      on a Galaxy Z Fold 7 for this report; every example output figure (41.5, 39.2, 59.840,
      900.00, 1800, #1024) is explicitly labeled [illustration].
  2.​ AOSP CDD/CTS SELinux compliance on One UI 8: We assume Samsung's retail One
      UI 8 firmware preserves AOSP's CTS-mandated system/sepolicy/private/ rules allowing
      shell -> perfetto -> traced -> traced_probes access to debugfs_tracing tracepoints
      (power/gpu_frequency, gpu_mem/gpu_mem_total, thermal/thermal_temperature).
  3.​ KGSL kernel driver on SM8750 (kernel 6.6.57): We assume Snapdragon 8 Elite for
      Galaxy uses Qualcomm's KGSL kernel driver (drivers/gpu/msm/kgsl_pwrctrl.c) rather than
      upstream Linux drm/msm, maintaining trace_gpu_frequency(pwrlevel->gpu_freq/1000, 0)
      kHz units.
  4.​ Standard libadrenotools loading path: We assume third-party apps loading Mesa
      Turnip on this device invoke adrenotools_open_libvulkan(...,
      ADRENOTOOLS_DRIVER_CUSTOM, ...) (which loads /system/lib64/libvulkan.so before
      hooking SPHAL driver dlopen) prior to any in-process SkiaVK initialization, rather than
      calling raw dlopen("libvulkan_freedreno.so") directly.
  5.​ Qualcomm 800.x feature continuity across sub-builds: Where a specific boolean
      feature flag (sparseResidencyImage3D: 0, sparseResidencyAliased: 0,
      graphicsPipelineLibrary: 0) comes from adjacent Adreno 830 800.x logs (0.800.13 or
      512.800.70) rather than a full 512.800.39 JSON dump, we treat it as indicative of the
      shared 800.x branch pending local verification via VulkanCapsViewer v4.13 on your
      phone.

Works cited

1. private/traced_probes.te - platform/system/sepolicy - Git at Google,
https://android.googlesource.com/platform/system/sepolicy/+/refs/heads/main/private/traced_pr
obes.te 2. private/shell.te - platform/system/sepolicy - Git at Google,
https://android.googlesource.com/platform/system/sepolicy/+/main/private/shell.te 3.
private/genfs_contexts - platform/system/sepolicy - Git at Google,
https://android.googlesource.com/platform/system/sepolicy/+/refs/heads/main/private/genfs_con
texts 4. vulkan/libvulkan/swapchain.cpp - platform/frameworks/native,
https://android.googlesource.com/platform/frameworks/native/+/refs/heads/main/vulkan/libvulka
n/swapchain.cpp 5. Diff - platform/system/sepolicy - Git at Google - Android GoogleSource,
https://android.googlesource.com/platform/system/sepolicy/+/766ad4462a0d32a5b6fbe4f5078c
ee5e65463bf5%5E2..766ad4462a0d32a5b6fbe4f5078cee5e65463bf5/ 6. Diff -
05fe60fb845b2d3d5514355b2c2c52cc78a4a182^! - kernel/msm,
https://android.googlesource.com/kernel/msm/+/05fe60fb845b2d3d5514355b2c2c52cc78a4a18
2%5E%21/ 7. Rimworld output log published using HugsLib Standalone Log,
https://gist.github.com/HugsLibRecordKeeper/49010aa78ae739e90c994c3dda067549 8. Game
won't launch · Issue #3146 · Droid-Deck/DroidDeck - GitHub,
https://github.com/Droid-Deck/DroidDeck/issues/3146 9. Releases · Droid-Deck/Drivers -
GitHub, https://github.com/Droid-Deck/Drivers/releases 10. PC GAMES /
Winlator_GameHub_Switch Emulator on Android, https://t.me/s/EmdeePCGames?before=5943
11. 1c8:trace:vulkan:init_physical_device ... - Pastein, https://pastein.ru/t/4Xf 12. Mesa 22.0.0
Release Notes / 2022-03-09, https://docs.mesa3d.org/relnotes/22.0.0.html 13.
MIRRORS/AOSP-VANILLA/android_external_mesa3d.git,
https://repos.it-feel.com/MIRRORS/AOSP-VANILLA/android_external_mesa3d.git/diff/?h=androi
d-13.0&id=542211676c58b0410662e1a959e259487c103e71 14. Vulkan frame pacing
extensions | Android game development,
https://developer.android.com/games/develop/vulkan/frame-pacing-extensions 15. GPU -
Perfetto Tracing Docs, https://perfetto.dev/docs/data-sources/gpu 16. Keep background work
alive with a lean process | App quality,
https://developer.android.com/topic/performance/memory/guide/process-splitting 17.
private/file_contexts - platform/system/sepolicy - Git at Google,
https://android.googlesource.com/platform/system/sepolicy/+/refs/heads/main/private/file_conte
xts 18. Android Jank detection with FrameTimeline - Perfetto Tracing Docs,
https://perfetto.dev/docs/data-sources/frametimeline 19. Diff - kernel/msm.git - Git at Google -
Android GoogleSource,
https://android.googlesource.com/kernel/msm.git/+/d43abf64bc9ae635a1cd77b40b04e9f240cd0
60f%5E2..d43abf64bc9ae635a1cd77b40b04e9f240cd060f/ 20. about gpu_frequency capture ·
Issue #822 · google/perfetto - GitHub, https://github.com/google/perfetto/issues/822 21.
private/perfetto.te - platform/system/sepolicy - Git at Google,
https://android.googlesource.com/platform/system/sepolicy/+/refs/heads/android15-release/priv
ate/perfetto.te 22. drivers/gpu/msm/kgsl_trace.h - Android GoogleSource,
https://android.googlesource.com/kernel/msm/+/android-7.1.0_r0.2/drivers/gpu/msm/kgsl_trace.
h 23. SM8845 内核性能功耗分析手册 - CSDN博客,
https://blog.csdn.net/weixin_43228946/article/details/170801226 24. kgsl/adreno_gen8_gmu.c
at gfx-kernel.le.0.0 - GitHub,
https://github.com/qualcomm-linux/kgsl/blob/gfx-kernel.le.0.0/adreno_gen8_gmu.c 25. kgsl -
qualcomm-linux - GitHub, https://github.com/qualcomm-linux/kgsl 26.
drivers/gpu/msm/kgsl_pwrctrl.c - kernel/msm - Git at Google,
https://android.googlesource.com/kernel/msm/+/android-7.1.0_r0.2/drivers/gpu/msm/kgsl_pwrctr
l.c 27. Diff - kernel/msm - Git at Google - Android GoogleSource,
https://android.googlesource.com/kernel/msm/+/de9d7ec5355691aac6ac53e1a8186fe5425235
48%5E2..de9d7ec5355691aac6ac53e1a8186fe542523548/ 28. Changelog - google/perfetto -
GitHub, https://github.com/google/perfetto/blob/main/CHANGELOG 29. rm
/data/misc/perfetto-traces/xxx Permission Denied #182 - GitHub,
https://github.com/google/perfetto/issues/182 30. PerfettoSQL standard library - Perfetto Tracing
Docs, https://perfetto.dev/docs/analysis/stdlib-docs 31. Android Perfetto Series 16: GPU, Power
Counters, and Hardware,
https://androidperformance.com/en/2026/05/04/Android-Perfetto-16-GPU-Power-Counters/ 32.
gpu_counter_config.proto - google/perfetto - GitHub,
https://github.com/google/perfetto/blob/main/protos/perfetto/config/gpu/gpu_counter_config.prot
o 33. Android 12 Compatibility Definition,
https://source.android.com/docs/compatibility/12/android-12-cdd 34. android-cdd.pdf,
https://source.android.com/docs/compatibility/android-cdd.pdf 35. Android 16 相容性定義(25Q4
預先發布版),
https://source.android.com/docs/compatibility/17/upcoming/android-25q4-cdd?hl=zh-tw 36.
Snapdragon Profiler Documentation - Qualcomm Docs,
https://docs.qualcomm.com/bundle/publicresource/topics/80-71528-1/snapdragon_profiler.html?
product=1601111740010426 37. Snapdragon Profiler - Game Developer Guide - Qualcomm
Docs, https://docs.qualcomm.com/nav/home/sdp.html?product=1601111740035277 38.
Qualcomm Profiler user guide,
https://docs.qualcomm.com/bundle/publicresource/topics/80-54323-2/introduction.html?product
=1601111740023455 39. Overview - Snapdragon Game Toolkit Documentation,
https://docs.qualcomm.com/nav/home/overview.html?product=1601111740035277 40. Debug
graphics issues - Qualcomm Docs,
https://docs.qualcomm.com/doc/80-70033-19/topic/debug.html 41. sdp cli 2026.6 Vulkan trace
crashes the traced app - Unity 2021.3,
https://mysupport.qualcomm.com/supportforums/s/question/0D5dK00000T7hESSAZ/sdp-cli-202
66-vulkan-trace-crashes-the-traced-app-unity-2021345f1-and-minimal-renderer-both-affected-la
yer-useafterfree-in-qprfvkfencepl-fixworkaround-needed 42. README.md - google/perfetto -
GitHub, https://github.com/google/perfetto/blob/main/README.md 43. Qualcomm supposedly
added extensions found on Turnip to New,
https://www.reddit.com/r/EmulationOnAndroid/comments/1woztou/qualcomm_supposedly_adde
d_extensions_found_on/ 44. vkCmdFillBuffer doesn't work when dstOffset is a multiple of
0x10000,
https://mysupport.qualcomm.com/supportforums/s/question/0D5dK00000Uev6OSAR/adreno-84
0-vulkan-driver-51284219-vkcmdfillbuffer-doesnt-work-when-dstoffset-is-a-multiple-of-0x10000
45. Game crashed and now I am flagged for cheating? : r/btd6 - Reddit,
https://www.reddit.com/r/btd6/comments/1sa9pkf/game_crashed_and_now_i_am_flagged_for_c
heating/ 46. Donkey Kong Bananza and Mario Kart World (Switch 2) running,
https://www.reddit.com/r/AndroidNativePorts/comments/1xnjdx2/donkey_kong_bananza_and_m
ario_kart_world_switch_2/ 47. Sovereign Tower crashing after godot logo · Issue #1282 -
GitHub, https://github.com/Droid-Deck/DroidDeck/issues/1282 48. Zelda echos of wisdom
graphical glitch. Adreno 830 - Reddit,
https://www.reddit.com/r/EmulationOnAndroid/comments/1qnltng/zelda_echos_of_wisdom_grap
hical_glitch_adreno_830/ 49. Citra Emulator Log Analysis on Android | PDF - Scribd,
https://www.scribd.com/document/945411233/Citra-Log-txt-Old 50. Graphical glitch using
Vulkan renderer on some Android devices, https://github.com/godotengine/godot/issues/115217
51. Google Inc. (Qualcomm) WebGL GPU vendor share - Web3D Survey,
https://web3dsurvey.com/webgl/vendors/Google%20Inc.%20(Qualcomm) 52.
totk-android/games/totk/android/APP.md at main - GitHub,
https://github.com/AurelioB/totk-android/blob/main/games/totk/android/APP.md 53. Mesa Turnip
Vulkan Drivers Guide - DroidPorts,
https://droidports.com/guides/mesa-turnip-drivers-android-guide/ 54. Hardware CapsViewer for
Vulkan 4.13 Free Download, https://hardware-capsviewer-for-vulkan.soft112.com/ 55. Hardware
CapsViewer for Vulkan 4.13 (Android 12+) - APKMirror,
https://www.apkmirror.com/apk/sascha-willems/hardware-capsviewer-for-vulkan/hardware-capsv
iewer-for-vulkan-4-13-release/hardware-capsviewer-for-vulkan-4-13-android-apk-download/ 56.
Folder: 4.11+dfsg-1 - Debian Sources,
https://sources.debian.org/src/vulkan-caps-viewer/4.11+dfsg-1/ 57. vulkanCapsViewer.pro -
GitHub,
https://github.com/SaschaWillems/VulkanCapsViewer/blob/master/vulkanCapsViewer.pro 58.
VulkanCapsViewer/vulkanDeviceInfo.cpp at master - GitHub,
https://github.com/SaschaWillems/VulkanCapsViewer/blob/master/vulkanDeviceInfo.cpp 59.
VulkanCapsViewer/settings.h at master - GitHub,
https://github.com/SaschaWillems/VulkanCapsViewer/blob/master/settings.h 60. Linux: select
between X11 and Wayland at runtime. #223 - GitHub,
https://github.com/SaschaWillems/VulkanCapsViewer/issues/223 61.
vulkan.gpuinfo.org/submitreport.php at master · SaschaWillems,
https://github.com/SaschaWillems/vulkan.gpuinfo.org/blob/master/submitreport.php 62. Issues ·
SaschaWillems/VulkanCapsViewer - GitHub,
https://github.com/saschawillems/vulkancapsviewer/issues 63. GitHub -
bylaws/vkcaps-adrenotools: Version of Sascha Willems's,
https://github.com/bylaws/vkcaps-adrenotools 64. GitHub - nihui/mesa-turnip-android-driver,
https://github.com/nihui/mesa-turnip-android-driver 65. Vulkan-Docs/ChangeLog.adoc at main -
GitHub, https://github.com/KhronosGroup/Vulkan-Docs/blob/main/ChangeLog.adoc 66. Vulkan's
VK_EXT_present_timing Merged After Five Years In The,
https://www.phoronix.com/news/VK_EXT_present_timing-Merged 67. VK_EXT_present_timing
:: Vulkan Documentation Project,
https://docs.vulkan.org/features/latest/features/proposals/VK_EXT_present_timing.html 68.
Swapchain Present Timing - Vulkan Documentation,
https://docs.vulkan.org/samples/latest/samples/api/swapchain_present_timing/README.html
69. native/android/libandroid.map.txt - platform/frameworks/base,
https://android.googlesource.com/platform/frameworks/base/+/main/native/android/libandroid.m
ap.txt 70. vulkan/libvulkan/driver.cpp - platform/frameworks/native - Git at Google,
https://android.googlesource.com/platform/frameworks/native/+/refs/heads/main/vulkan/libvulka
n/driver.cpp 71. vulkan/libvulkan/layers_extensions.cpp - platform/frameworks/native,
https://android.googlesource.com/platform/frameworks/native/+/d089ca1/vulkan/libvulkan/layers
_extensions.cpp 72. vulkan/libvulkan/loader.cpp - platform/frameworks/native,
https://android.googlesource.com/platform/frameworks/native/+/a9e5703/vulkan/libvulkan/loader
.cpp 73. fe62271bc355a6989a3e093bd39afb7b2e249054 - platform,
https://android.googlesource.com/platform/frameworks/native/+/331ea664c89d24657a533aeb1
6952a47762bbc42%5E 74. Diff - platform/frameworks/native - Git at Google,
https://android.googlesource.com/platform/frameworks/native/+/978ad0539a48a36cb9497dbe2
58aa7cef6d43553%5E2..978ad0539a48a36cb9497dbe258aa7cef6d43553/ 75. WSI Common
Infrastructure | uzairdeveloper223/mesa-anv-only,
https://deepwiki.com/uzairdeveloper223/mesa-anv-only/8.1-wsi-common-infrastructure 76.
mesa/src/vulkan/wsi at mesa-18.1.0-rc2 - Hyprland Development,
https://code.hyprland.org/fdo-mirrors/mesa/src/tag/mesa-18.1.0-rc2/src/vulkan/wsi 77.
Banners-Turnip/build_turnip_wayland.sh at A8xx - GitHub,
https://github.com/The412Banner/Banners-Turnip/blob/A8xx/build_turnip_wayland.sh 78.
mesa/src/freedreno/vulkan at mesa-25.1.0 - fdo-mirrors/mesa,
https://code.hyprland.org/fdo-mirrors/mesa/src/tag/mesa-25.1.0/src/freedreno/vulkan 79. Mesa
22.3.0 Release Notes / 2022-12-02, https://docs.mesa3d.org/relnotes/22.3.0.html 80.
include/android/surface_control.h - platform/frameworks/native,
https://android.googlesource.com/platform/frameworks/native/+/refs/tags/android-15.0.0_r20/incl
ude/android/surface_control.h 81. Slow Sessions (games only) | App quality - Android
Developers, https://developer.android.com/topic/performance/issues/slow-session 82. 安卓帧率
获取_android 开发获取某个应用的帧率 - CSDN博客,
https://blog.csdn.net/xuanfengwuxiang/article/details/144726643 83. Android帧数据获取,
https://codefuturesql.top/post/android_get_frame_data/ 84. How to use Android dumpsys
framestats - adb - Stack Overflow,
https://stackoverflow.com/questions/63708828/how-to-use-android-dumpsys-framestats 85. Diff
- 5003e65^! - platform/cts - Git at Google - Android GoogleSource,
https://android.googlesource.com/platform/cts/+/5003e65%5E%21/ 86. unable to resolve
timestamp in android framestats data,
https://stackoverflow.com/questions/78399054/unable-to-resolve-timestamp-in-android-framesta
ts-data 87. PROFILEDATA---" is being generated by the "adb shell dumpsys,
https://discussions.unity.com/t/no-profiledata-is-being-generated-by-the-adb-shell-dumpsys-gfxin
fo-package-name-framestats-command/345753 88. frameworks/base/libs/hwui/FrameInfo.h ·
master · Rockchip ... - GitLab,
https://gitlabhost.argos-navy.ru/rockchip/rongpin/rk3588_android12/-/blob/master/frameworks/ba
se/libs/hwui/FrameInfo.h?ref_type=heads 89. 第13 章：图形与渲染流水线 - CSDN博客,
https://blog.csdn.net/dengfuma/article/details/163616699 90. native.rs - source - Docs.rs,
https://docs.rs/wgpu-hal/latest/src/wgpu_hal/vulkan/swapchain/native.rs.html 91. high_test.py -
infra/luci/python-adb - Git at Google - Chromium,
https://chromium.googlesource.com/infra/luci/python-adb/+/1e1b3027ae573ab5cd21d179746b6
a35780513e1/high_test.py 92. How do I get the temperature of my phone via ADB?,
https://android.stackexchange.com/questions/246774/how-do-i-get-the-temperature-of-my-phon
e-via-adb 93. Manage Android Thermal Status Commands | PDF - Scribd,
https://www.scribd.com/document/894591627/thermal-service-command 94. Android 17
Compatibility Definition [NO DIFFS],
https://source.android.com/docs/compatibility/17/internal/no-diffs?hl=es-419 95. Question - My
phone is getting hot! | XDA Forums, https://xdaforums.com/t/my-phone-is-getting-hot.4805390/

```
