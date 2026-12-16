# Staged: report 15, part 2 (Gemini's Adreno 830 profiling guide), checked at its sources

The lines the four batches of 8 Dec 2026 wrote under "What this changes in the chain", for Gemini's [report 02](../../research/15-gemini-platform-and-observability/02-raw-adreno-830-profiling.md). The verdicts are in the fact-check, [report 15, part 2](../../research/15-gemini-platform-and-observability/04-fact-check-adreno-830-profiling.md); the batches are [R2a](../../research/15-gemini-platform-and-observability/work/r2a-perfetto.md), [R2b](../../research/15-gemini-platform-and-observability/work/r2b-driver-diffs.md), [R2c](../../research/15-gemini-platform-and-observability/work/r2c-display-timing.md) and [R2d](../../research/15-gemini-platform-and-observability/work/r2d-kit-additions.md). Every line was checked at its outside source by its batch, unless it says otherwise; the batch IDs are kept.

The lines that move a chain line were folded into links 7, 9, 10, 11, 12, 14 and 15 on 8 Dec and are gone from here: where each went is in the first table. The rest stay staged in full below, each with why it was not folded: a duplicate, a confirmation that moves no chain line, or a line for a link another session owns (the fact-check's section 7 proposes those changes).

## Where each line went

| Staged | Chain line | Note |
|---|---|---|
| `GED1` | D10.69 | D10.66 marked partly replaced |
| `GED2` | D11.71 | with `GHD5`; D11.58's AOSP part checked at source |
| `GED3` | D11.72 | D11.54 marked partly replaced |
| `GED4` | D11.73 | added to C11.5, O11.2 |
| `GED6` | D11.74 | |
| `GEL1` | L11.39 | |
| `GEL2` | L11.40 | added to O11.3; D10.33 marked partly replaced |
| `GEO1` | O11.17 | |
| `GFD1` | D11.76 | added to L11.37 |
| `GFD2`, `GFD3` | D11.79 | with `GHD6`'s JSON part |
| `GFD4` | D11.80 | with `GHD6`'s version part |
| `GFD7` | D14.67 | |
| `GFD8` | D14.68 | D14.3 marked partly replaced |
| `GFD9` | D12.97 | with `GGD4`; D12.83's source checked |
| `GFL1` | L11.41 | added to C11.2 |
| `GFL2` | L11.42 | added to O11.1 |
| `GFL3` | L14.30 | |
| `GGD1`, `GGD2` | D11.78 | |
| `GGD3` | D12.96 | D12.95's source checked |
| `GGD4` | D12.97 | with `GFD9` |
| `GGD6` | D11.77 | |
| `GGD8` | D7.55 | D7.49 marked partly replaced; L7.38, O7.2 changed |
| `GGD9` | D7.56 | |
| `GGD10` | D10.33 | no new line: D10.33 already said it; its marking records the check |
| `GGD11` | D10.70 | D10.28 marked partly replaced; O9.6 changed |
| `GGL1` | L15.24 | L12.26 marked partly replaced; L15.23, C14.6 changed |
| `GGO1`, `GHO1` | O7.3 | one open item, one bench run |
| `GHD2` | D7.57 | O9.6 changed |
| `GHD3` | D11.75 | O11.3 changed |
| `GHD5` | D11.71 | with `GED2` |
| `GHD6` | D11.79, D11.80 | |
| `GHL1` | L7.43 | |
| R2d's note on `--minutes` | D7.58 | D7.14 marked partly replaced; FPS 07 row 2 corrected |

## Data not folded

| ID | Data | Label | Source | Belongs to |
|---|---|---|---|---|
| GED5 | `android.gpu.memory` is GpuService's Perfetto source, not Perfetto's: it writes each process's GPU memory once, at the trace's start, from a BPF map on `gpu_mem/gpu_mem_total`; the ftrace event gives the changes. Trace processor's `android_gpu_memory_per_process` table reads the result. Checked at source | [doc] | [R2a](../../research/15-gemini-platform-and-observability/work/r2a-perfetto.md), row 11; [GpuMemTracer.h](https://github.com/LineageOS/android_frameworks_native/blob/2856362fe39c39ccb836f307ead0f2b056960e40/services/gpuservice/tracing/include/tracing/GpuMemTracer.h) line 69 | link 10; adds to D10.32. Not folded: no chain line moves (B10.4's config already records both sources) |
| GFD5 | Mesa main `2fef7cf` (8 Dec 2026): Turnip reports Vulkan 1.4.(header) on A7xx and newer (1.4.370 today) and always lists KHR_pipeline_library, EXT_graphics_pipeline_library, EXT_descriptor_buffer, EXT_memory_budget, KHR_push_descriptor, EXT_mutable_descriptor_type and EXT_extended_dynamic_state3; no EXT_mesh_shader, EXT_fragment_shader_interlock, EXT_descriptor_heap or KHR_ray_tracing_pipeline. Checked at source | [doc] | [R2b](../../research/15-gemini-platform-and-observability/work/r2b-driver-diffs.md), row 7; [tu_device.cc](https://github.com/chaotic-cx/mesa-mirror/blob/2fef7cf79188f5e0dae6b7f118e7c5c0cd0fcf57/src/freedreno/vulkan/tu_device.cc) lines 139, 276–378, 1332–1334 | link 12; confirms D12.14 and D12.44 in Mesa's tree. Not folded: no chain line moves |
| GFD6 | Turnip on KGSL (Mesa main): sparseBinding = `kgsl_is_virtual_bo_supported()`; residency buffer, aliased and shaderResourceResidency follow it, shaderResourceMinLod is always true, image2D also needs `ubwc_all_formats_compatible`, and sparseResidencyImage3D is never set. Checked at source | [doc] | [R2b](../../research/15-gemini-platform-and-observability/work/r2b-driver-diffs.md), "What this changes in the chain"; `tu_device.cc` lines 500–509, `tu_knl_kgsl.cc` lines 2209–2211 | link 15; confirms D15.12 in source. Not folded: the probe already showed tiled resources on V30 (D8.27), so no line moves |
| GFD10 | Droid-Deck/Drivers: tag DD-Turnip-v1.4.0 is `3e36512` (7 Dec 2026); its Mesa-main reference `f53fafe` is dated 7 Dec 2026; its mesh-shader emulation patch targets Linux only, so no Android DD-Turnip has mesh shaders. Checked at source | [doc] | [R2b](../../research/15-gemini-platform-and-observability/work/r2b-driver-diffs.md), rows 9–10; [Droid-Deck/Drivers](https://github.com/Droid-Deck/Drivers) `patches/series.json` | link 12; consistent with L12.15 and D15.24. Not folded: no chain line moves |
| GFD11 | Android's global GPU debug-layer settings load layers only into the app named in `gpu_debug_app`, and only if it is debuggable, runs on a userdebug build, or declares `com.android.graphics.injectLayers.enable`; VulkanCapsViewer's manifest declares no such meta-data. Checked at source | [doc] | [R2b](../../research/15-gemini-platform-and-observability/work/r2b-driver-diffs.md), row 21; [validation layers](https://developer.android.com/ndk/guides/graphics/validation-layer) | link 4 (D4.21; another session's link: proposed in the fact-check's section 7). Duplicate of GGD13 and GHD7 |
| GGD5 | libadrenotools (master `8fae8ce`, 10 Sep 2024): `adrenotools_open_libvulkan` (driver.cpp lines 19–94) returns a private copy of `/system/lib64/libvulkan.so` (line 93), and its hook swaps any library named `vulkan.*` that the loader opens for the custom driver (hook_impl.cpp lines 38–140); if a Vulkan driver is already loaded in the process ("skiavk generally") the hooks are not applied (lines 125–126). Checked at source | [doc] | [R2c](../../research/15-gemini-platform-and-observability/work/r2c-display-timing.md), rows 1, 3–5; [libadrenotools](https://github.com/bylaws/libadrenotools/blob/8fae8ce254dfc1344527e05301e43f37dea2df80/src/driver.cpp) | link 12; confirms D12.2 at source. Not folded: no chain line moves |
| GGD7 | `VK_EXT_present_timing` entered the Vulkan spec in 1.4.335, dated 28 Nov 2025, and depends on `VK_KHR_swapchain`, `VK_KHR_present_id2`, `VK_KHR_get_surface_capabilities2` and `VK_KHR_calibrated_timestamps`. Checked at source | [doc] | [R2c](../../research/15-gemini-platform-and-observability/work/r2c-display-timing.md), row 10; [Vulkan-Docs ChangeLog](https://github.com/KhronosGroup/Vulkan-Docs/blob/ec77e84a2a1d5c56f4fead970a1db9150ec39d1b/ChangeLog.adoc) lines 1715, 1757 | link 14; adds to D14.28. Not folded: D14.28 gives no date, so no line moves |
| GGD12 | `APerformanceHint_setNativeSurfaces` and `ASessionCreationConfig_setUseAutoTiming` are API 36 NDK calls, with `APerformanceHint_isFeatureSupported` to ask first; this phone reports surface binding and auto timing unsupported (D11.64). Checked at source | [doc] | [R2c](../../research/15-gemini-platform-and-observability/work/r2c-display-timing.md), row 14; [LineageOS frameworks_base](https://github.com/LineageOS/android_frameworks_base) lineage-23.2 `native/android/libandroid.map.txt` lines 418, 419, 433 | link 11; adds to D11.64. Not folded: the phone's own log already answers it |
| GGD13 | Android loads debug Vulkan layers into an app only if the app is dumpable (debuggable, or opted in with `com.android.graphics.injectLayers.enable`) or the build is debuggable, and `enable_gpu_debug_layers` is set and `gpu_debug_app` names the package; `/data/local/debug/vulkan` is searched under the same test. No target-SDK check. Checked at source | [doc] | [R2c](../../research/15-gemini-platform-and-observability/work/r2c-display-timing.md), row 16; lineage-23.2 `libs/graphicsenv/GraphicsEnv.cpp` lines 210–219 | link 4; confirms D4.21 at source. Not folded: link 4 is another session's (proposed in the fact-check's section 7) |
| GHD1 | The phone's `dumpsys thermalservice` names seven sensors: AP (type 0, CPU), BAT and SUBBAT (2), CP (12, modem), PA (5), SKIN (3), USB (4). It has no GPU sensor, no hinge sensor and no cooling devices, and the HAL line reads `ThermalHAL AIDL 3  connected: yes`. Re-read in the committed dump, not new data | [F7] (the owner's phone, the committed dump of 3 Dec) | [2026-12-03-thermalservice.txt](../../research/12-fold7-heat-fix/logs/2026-12-03-thermalservice.txt), lines 12–32; [R2d](../../research/15-gemini-platform-and-observability/work/r2d-kit-additions.md), row 6 | link 5; adds to D5.56. Not folded: link 5 is another session's (proposed in the fact-check's section 7) |
| GHD4 | `/system/bin/trace_redactor` is in AOSP's policy, but only `system_server` transitions into it (for ProfilingService), and it keeps one named package (`<input> <output> <package name>`). No rule lets adb's shell use it. Checked at source | [doc] | [R2d](../../research/15-gemini-platform-and-observability/work/r2d-kit-additions.md), row 19; system/sepolicy `private/trace_redactor.te`, `private/system_server.te` (LineageOS lineage-23.0) | link 10; adds to D10.32. Not folded: the rule stays "never commit a trace", so no line moves |
| GHD7 | Layer injection without root needs, for that one app: the manifest meta-data `com.android.graphics.injectLayers.enable` (target SDK 30 or higher, per Android's guide), `enable_gpu_debug_layers 1`, `gpu_debug_app` = its package, and `gpu_debug_layers`. The settings persist across reboots; the meta-data also makes the process dumpable. Checked at source | [doc] | [R2d](../../research/15-gemini-platform-and-observability/work/r2d-kit-additions.md), row 23; [validation layers](https://developer.android.com/ndk/guides/graphics/validation-layer) | link 12 (no line yet). Duplicate of GGD13; not folded: no chain line moves |

## Logic not folded

| ID | What follows | From | Belongs to |
|---|---|---|---|
| GEL3 | The F7 builds are the project's own APKs, so a measuring build could be marked debuggable or carry `com.android.graphics.injectLayers.enable`, the gate Android checks for Vulkan layers and AGI's stated need; whether Qualcomm's driver then gives render stages is unknown [lead] | GGD13, D11.42 | links 18 and 16 (another session's: proposed in the fact-check's section 7) |
| GHL2 | The report's five additions are already in the kit or the plan: 1 is `f7 bench --sample-s 1`; 2 is FPS 07 gap 8 (O9.6); 3 is O11.3; 4 is B10.4, O9.19 and O9.21; 5 is open item 1, or `cmd gpu vkjson` (D11.42). What the check adds are its corrections, not new work [inferred] | GHD3, GHD4, D11.42 | no chain line moves |

## Open items not folded

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|
| GFO1 | gpuinfo.org reports of the Adreno 830 and 840: report IDs for 512.800.64, 512.891.7 and any SM-F966; whether 512.842.19 is Vulkan 1.4; whether 891.7 lists ray-tracing pipelines. We expect: Samsung 830 builds end at .64 and stay 1.3.284 (D11.14), the Adreno 840 builds show 1.4.29x–1.4.30x, and 891.7 lacks ray-tracing pipelines while 891.14 has them (D15.24) | Read vulkan.gpuinfo.org from a browser (it refused the batch's shell and web fetch on 8 Dec) | gpuinfo.org reachable | Nothing in the plan: O11.7's first step already searches gpuinfo for 512.800.39. Not folded for that reason |
