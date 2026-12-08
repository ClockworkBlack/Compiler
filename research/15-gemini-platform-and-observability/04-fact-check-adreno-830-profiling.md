# Report 15, part 2 (Claude): fact-check of Gemini's "Android 16 Adreno 830 Graphics and Display-Timing Measurement Guide for Unrooted Retail Hardware"

> The chain IDs in this file were rewritten to the merged chain's IDs by the merge of 8 Dec 2026; the old-to-new map is [map-gemini-fact-check.tsv](../../audit/2026-12-08-merge/map-gemini-fact-check.tsv) (this round's IDs) and the other `map-*.tsv` files beside it (the earlier line of work's).

> **Status on 8 December 2026.** [STATE.md](../STATE.md) has what is true now; where it and this report disagree, STATE.md wins. Raw report: [02-raw-adreno-830-profiling.md](02-raw-adreno-830-profiling.md) (Gemini Deep Research, received 8 Dec 2026). Every claim was read at its own source by four batches: [R2a, Perfetto](work/r2a-perfetto.md), [R2b, driver differences](work/r2b-driver-diffs.md), [R2c, display timing](work/r2c-display-timing.md), [R2d, kit additions](work/r2d-kit-additions.md). Their verdicts and quotes are kept here; nothing was run on the phone.

Gemini's guide is right about the big picture: without root, adb on Android 16 can record the GPU clock, GPU memory and the thermal sensors with Perfetto, and SurfaceFlinger can count a game's frames. It is wrong or out of date in several details that matter to the kit, and it misses the one fact that matters most for GTA V: GameNative's Wrapper gives the game no pacing extension at all.

## 1. Bottom line

1. **Perfetto without root: the permission core holds.** Android 16's own policy opens `power/gpu_frequency`, `gpu_mem/gpu_mem_total` and the two thermal events to Perfetto, and to the adb shell itself, on retail builds; Qualcomm's `kgsl/*` events stay closed (userdebug only). That is AOSP's policy: Samsung's is unread, so one trace on the phone settles it (open item O11.3).
2. **The GPU clock comes as relayed steps, not "sub-millisecond" truth.** On the Adreno 830 the GPU's own microcontroller (GMU) changes the clock, and the kernel stamps the event when it reads the GMU's buffer. Every step is reported, so a clock per second or per five seconds is safe; step times to the millisecond are not. A steady clock gives no events; Perfetto can also poll the clock file, if Samsung's policy allows it.
3. **An empty `perfetto --query` proves nothing about GPU counters,** because Android's own test starts the vendor's counter library itself before it looks. And `--query` never prints counter IDs (the report is wrong there): they are only in `--query-raw`, as binary data. `--query` also lists process IDs, so keep only its data-source block before anything is committed.
4. **Android 17 brings no better driver for the GPU.** A log of 6 Dec shows Qualcomm's stock Adreno 830 driver on Android 17 still at Vulkan 1.3.284 with no memory budget. Android 17's Vulkan 1.4 profile binds only chips that launch on Android 17. Nothing here is a reason to update.
5. **GTA V gets no pacing extension behind GameNative's Wrapper.** The report's "a Turnip keeps Android's display timing" holds only for apps that present through Android's loader (Banana Native, Dolphin). GameNative's Wrapper runs its own window-system code, drops `VK_GOOGLE_display_timing` and has no `VK_EXT_present_timing`, on Android 16 or 17, with any Turnip. The 30 cap stays GameNative's FPS limiter.
6. **The kit's frame window may be 64 frames, not 127.** On Android 16, `dumpsys SurfaceFlinger --latency` reads 127 frames, or FrameTimeline's last 64 when a fixed build flag is on; One UI 8's setting is unread. SurfaceFlinger's timestats count every present and are a ready second frame source, but Android's stats collector clears them each time it pulls them: check that `totalFrames` only grows.
7. **Saving a Vulkan capability report is safe; uploading is a choice.** Hardware CapsViewer for Vulkan saves a local file and sends nothing. An upload publishes the model, the build and firmware strings and the GPU's IDs, nothing personal if Submitter stays blank, over plain HTTP. Use 4.14 (5 Dec): 4.13 crashes on a Galaxy S25 Ultra on One UI 8.5 and 9 when a deeper section is tapped.
8. **Two wrong claims, one citation not found, many small slips.** Wrong: "bufferDeviceAddress: 0" as a missing feature (DXVK prints only what it enabled, and Vulkan 1.3 requires it) and "`--query` dumps counter IDs". Not found: a test "verified on a Galaxy S24" in a repository last changed in 2017. Mislabelled: the swapchain file it calls AOSP main is Android 15's, DroidDeck #3146's driver is on an HONOR, not a Samsung, and termux #22634 dates from Dec 2024.
9. **None of its five kit additions is new.** The thermal poll is already `f7 bench --sample-s 1`; timestats is FPS 07's gap 8; the Perfetto checks are O11.3 and B10.4; the capability report is open item 1. What the check adds is the corrections above.
10. **Found on the way:** the kit's `--minutes` default is 21 since commit `ef7a5f7`, not 10 as FPS 07 and STATE.md said.

## 2. Scorecard

| Batch | Claims | Confirmed | Partly | Wrong | Unverifiable here | Not found |
|---|---|---|---|---|---|---|
| [R2a, Perfetto](work/r2a-perfetto.md) | 22 | 13 | 7 | 0 | 2 | 0 |
| [R2b, driver differences](work/r2b-driver-diffs.md) | 24 | 11 | 10 | 1 | 2 | 0 |
| [R2c, display timing](work/r2c-display-timing.md) | 24 | 12 | 11 | 0 | 1 | 0 |
| [R2d, kit additions](work/r2d-kit-additions.md) | 29 | 11 | 16 | 1 | 0 | 1 |
| **All batches** | **99** | **47** | **44** | **2** | **5** | **1** |

Five rows were true duplicates and are merged below (P1, P39, P45, P46, P66), so the table has 94 claims: 42 confirmed, 44 partly, 2 wrong, 5 unverifiable, 1 not found. R2d's row 17 is confirmed for AOSP; its Samsung half is unverifiable here.

How useful: about 60/100 as a measurement guide. Its map of what adb can reach is sound and its SQL runs unchanged, but its blob hashes, dates and two driver readings need care, and it misses the Wrapper, the 64-frame window and the timestats reset.

## 3. Claim-by-claim table

Raw line numbers are those of [02-raw-adreno-830-profiling.md](02-raw-adreno-830-profiling.md). "Batch" names the work file and its row.

| ID | Claim (short; raw line) | Verdict | Evidence (source, exact quote or line) | What it changes |
|---|---|---|---|---|
| P1 | AOSP labels `power/gpu_frequency`, `gpu_mem/gpu_mem_total`, `thermal/thermal_temperature`, `thermal/cdev_update` (and `sched_switch`, `cpu_frequency`) `debugfs_tracing`, not userdebug-only (L13–17, L35–41, L162–166, L206–208, L955–960) | Confirmed (AOSP); Samsung unverifiable | R2a 1, R2d 17: LineageOS lineage-23.0 `private/genfs_contexts` lines 261, 296–298 `genfscon tracefs /events/power/gpu_frequency/ u:object_r:debugfs_tracing:s0`; line 195 `genfscon tracefs / u:object_r:debugfs_tracing_debug:s0` | D10.169 (D10.227 checked at source) |
| P2 | Blobs `6a42eb281dea…` (traced_probes.te), `2bed8ed1…` (file_contexts), `07d43996…` (perfetto.te) are "main branch, Dec 2026" (L13–15, L41, L130–131, L170) | Partly | R2a 2: all three exist, but on lineage-23.0, the first Android 16 release; on 23.2 (QPR2) traced_probes.te is `52e11fad…`, tracing rules unchanged | D10.169 |
| P3 | traced_probes may read and write `debugfs_tracing` outside `userdebug_or_eng`, `debugfs_tracing_debug` only inside (L40–41, L168–170) | Confirmed | R2a 3: traced_probes.te lines 14–15 `allow traced_probes debugfs_tracing:file rw_file_perms;`, lines 26–29 inside `userdebug_or_eng(` | D10.169 |
| P4 | shell.te lets adb run perfetto and reach `traced_consumer`; `/data/misc/perfetto-traces` open (L39–40, L170–172, L284–285) | Confirmed | R2a 4: shell.te line 51 `domain_auto_trans(shell, perfetto_exec, perfetto)`, line 37 `unix_socket_connect(shell, traced_consumer, traced)`. Missed: lines 8–9 give the shell itself `debugfs_tracing` ("systrace support") | D10.169 |
| P5 | KGSL emits `trace_gpu_frequency(gpu_freq/1000, 0)` in kHz, 0 at collapse; commits `05fe60fb…`, `d43abf64…` (L42–47, L149–157) | Partly | R2a 5: qualcomm-linux/kgsl `adreno.c` line 4475 `KGSL_TRACE_GPU_FREQ(level->gpu_freq/1000, 0, 0);`, `kgsl_pwrctrl.c` 2623, 2633 on slumber; the 2020 commits could not be read | D11.287 |
| P6 | Perfetto captures "exact", "sub-millisecond" KGSL clock transitions (L7–8, L34, L41–42) | Partly | R2a 6: on the 830 GMU steps arrive as packets, `kgsl_gmu_core.c` 822–823, drained by a kernel thread; the event has no GMU time field. Every step reported; sub-ms unshown | D11.287, L11.73, D10.32 marked |
| P7 | A steady clock gives no samples until the next change (L174–176) | Confirmed | R2a 7: calls only on a level change (`kgsl_gmu_core.c` 808), wake and sleep. Unnamed alternative: `linux.sys_stats` `gpufreq_period_ms` reads `devfreq/cur_freq` | D10.217, O11.2 |
| P8 | `ftrace_events: "power/gpu_frequency"` or `atrace_categories: "freq"`, mapped at commit `10e7662e` (L151–155) | Confirmed | R2a 8: `ftrace_config_muxer.cc` 293–295 at `10e7662`; today `predefined_tracepoints.cc` 196–220 | None |
| P9 | `kgsl/*` events give busy and total time but are closed to adb on retail (L177–201) | Confirmed | R2a 9: `kgsl_pwrctrl.c` 1249 `trace_kgsl_gpubusy(...)`; no `kgsl` line in genfs_contexts; commit `2583961` is of Jul 2026, not "~Sep" | D10.169 |
| P10 | `gpu_mem_total` added in Perfetto v5.0 (1 Jul 2020); KGSL emits it globally and per process (L203–209) | Confirmed | R2a 10: CHANGELOG 2457–2459 "v5.0 - 2020-07-01 … Added gpu_mem_total ftrace event"; `kgsl_mmu.c` 202; only with `CONFIG_TRACE_GPU_MEM` | D11.287 |
| P11 | `gpu_mem_total` plus `android.gpu.memory` give per-process timelines; table `android_gpu_memory_per_process` (L210–214) | Confirmed, with a nuance | R2a 11: `android.gpu.memory` is GpuService's (`GpuMemTracer.h` 69) and writes only the start totals; the ftrace event gives the changes | Not folded (GED5) |
| P12 | `vulkan.memory_tracker` and `gpu.log` need an in-process producer (L215–218) | Confirmed | R2a 12: Perfetto `docs/data-sources/gpu.md` table | None |
| P13 | `gpu.counters`/`gpu.renderstages` need the OEM producer; CDD 7.1.4.6 "[C-7-7] at <= 1 ms" (L219–232) | Partly | R2a 13: gpu.md "counter descriptor mode 1 … required for CDD/CTS"; CTS lines 55–57; the CDD text and "[C-7-7]" unread. Missed: CTS starts `/vendor/lib64/libgpudataproducer.so` itself | D11.288, L11.74 |
| P14 | `counter_period_ns: 1000000` in `gpu_counter_config.proto` (L224–225, L340–346) | Partly | R2a 14: field exists; 1,000,000 is gpu.md's example, IDs 1 and 3 are examples | None |
| P15 | Perfetto v59.0 (22 Oct 2026) added `drawcall_stages`; v59.2 on 4 Dec 2026 (L225–227) | Confirmed | R2a 15: CHANGELOG line 120 `v59.2 - 2026-12-04`, line 151 drawcall_stages; v59.0 "was never released" | D20.99, D20.59 marked |
| P16 | Producers may register suffixed names, matched exactly (L228–230) | Confirmed | R2a 16: gpu.md "e.g. `gpu.counters.adreno` … exact name matching" | None |
| P17 | Render stages and AGI need `debuggable`, or targetSdk ≥ 30 with `injectLayers.enable` (L231–235) | Partly | R2a 17: AGI quickstart "must be debuggable"; `GraphicsEnvironment.java` 212–214 lets layers in, no targetSdk check; not shown to turn on render stages | Not folded (GEL3: link 18) |
| P18 | Mesa's `pps-producer` needs root, fails on an unrooted Samsung (L236–240) | Unverifiable here | R2a 18: docs.mesa3d.org and gitlab.freedesktop.org refused | None (Turnip runs inside GameNative, D12.3) |
| P19 | Snapdragon Profiler 150+ counters; sdp-cli 2026.6 crash; `min_pwrlevel` needs root (L241–266) | Unverifiable here (root part agrees) | R2a 19: Qualcomm hosts refused; `gpuclk` refused to the shell (D10.57) | None |
| P20 | `adrenotools_set_turbo(true)` asks for top clocks via `KGSL_PROP_PWRCTRL` (L255–258) | Partly | R2a 20: libadrenotools `driver.cpp` lines 196–209, not 183–196; header "thermal constraints will still be applied"; untried on Samsung | None (C5.2: Keep GPU clock up adds heat) |
| P21 | The two trace configs and `perfetto --query` are valid (L67–94, L286–358) | Confirmed | R2a 21: `trace_config.proto` 51, 56; `data_source_config.proto` 113; `perfetto_cmd.cc` 178 `--query [--long]` | None (B10.4) |
| P22 | The SQL aligns GPU MHz, CPU MHz and thermal °C in trace_processor (L359–461) | Confirmed | R2a 22: ran unchanged on trace_processor_shell v59.1 against a synthetic trace: `gpu0 1200.0`, `900.0`, `0.0`; cooling-device tracks miss its filter; a sleeping GPU shows 0 MHz | None (B10.4 could reuse it) |
| P23 | 512.800.x lacks memory budget, pipeline libraries, mesh shaders, 3D and aliased sparse (L41–55, L482–484) | Confirmed (already in the chain) | R2b 1: termux#22634 "sparseResidencyAliased : 0", "graphicsPipelineLibrary : 0"; DroidDeck#3146 "VK_EXT_mesh_shader: no" | None (D11.13, D15.8) |
| P24 | A 6 Dec 2026 A830 log: no memory budget on 1.3.284, "build string truncated" (L50–55, L506–510) | Partly | R2b 2: gist "Vulkan 1.3.284, driver QualcommProprietaryKHR", "VK_EXT_memory_budget unavailable", build "53a40df626, I4a8465d626, 1790589655" (not truncated); "OS: Android (API level 37)" | D11.290, L11.75, L11.71, C11.2 |
| P25 | termux#22634 is a "full DXVK/Vulkan feature log" on 0.800.13, "Nov 2, 2025" (L55–57, L506–516) | Partly | R2b 3: opened 21 Dec 2024; OnePlus 13, Android 15, through mesa-vulkan-icd-wrapper; DXVK prints enabled features (`dxvk_adapter.cpp` 453) | D14.452, D14.3 marked |
| P26 | "0.800.13 also logged bufferDeviceAddress: 0" as a missing feature (L564–565) | **Wrong** | R2b 4: DXVK 2.5.1 enables it only for NVIDIA (`dxvk_adapter.cpp` 283–293 "VK_KHR_buffer_device_address is expensive on some drivers"); Vulkan 1.3 requires it (`versions.adoc` 298–307) | D14.451, L14.84 |
| P27 | DroidDeck#3146: 0x44050001, Adreno830v2, 512.800.70, "all observed Samsung 830 drivers (.39 through .70)", "early 2026" (L58, L470, L479–481, L496–499) | Partly | R2b 5: opened 24 Nov 2026; driver of 30 Jan 2026; the phone is an HONOR PTP-N49, so .70 is no Samsung driver | None (D11.16 agrees) |
| P28 | Version packing: 0x80320027 = 512.800.39; 1.3.284 = 0x40311c (L471–476) | Confirmed | R2b 6: `vk.xml` 161–162 `VK_MAKE_VERSION`, computed | None |
| P29 | Turnip exposes Vulkan 1.4, pipeline libraries, GPL, descriptor buffer, budget, push and mutable descriptors, EDS3 (L57–64, L519–528, L539–545) | Confirmed | R2b 7: Mesa `2fef7cf` `tu_device.cc` 139 `VK_MAKE_VERSION(1, 4, VK_HEADER_VERSION)`, 1332–1334; no mesh shader, interlock, descriptor heap or ray-tracing pipeline | Not folded (GFD5 confirms D12.14, D12.44) |
| P30 | Turnip "exposes 1.4.344–1.4.363"; ARMSX2#895 shows budget, pipeline library, GPL, descriptor buffer (L62, L483) | Partly | R2b 8: ARMSX2#895 shows API 1.4.344 and budget, not GPL or descriptor buffer; the patch number is each build's Vulkan header (main 1.4.370) | None |
| P31 | "DD-Turnip v1.4.0 / Mesa f53fafe…", "older than 1 Nov 2026" (L58–61, L551–554) | Partly | R2b 9: `f53fafe` dated 7 Dec 2026; tag DD-Turnip-v1.4.0 is `3e36512` of 7 Dec: after 1 Nov | Not folded (GFD10) |
| P32 | In DD-Turnip, mesh shaders exist only as a Linux compute-emulation patch (L548–554) | Confirmed | R2b 10: `patches/series.json` `linux/0001-tu-mesh-shader-emulation.patch ['linux']` | Not folded (GFD10; L12.15 holds) |
| P33 | Stock builds up to 512.891.7 omit mesh shaders and ray-tracing pipelines (L536–547) | Unverifiable here | R2b 11: gpuinfo.org refused; the chain has 891.14 listing ray-tracing pipelines (D11.27) | Not folded (GFO1) |
| P34 | gpuinfo: Samsung 830 to .64, non-Samsung 891.7, Adreno 840 842.19 at Vulkan 1.4 (L487–505) | Unverifiable here | R2b 12: vulkan.gpuinfo.org refused; the report read no gpuinfo page; "891.11" is stale (891.17 exists, D12.47) | Not folded (GFO1) |
| P35 | 830 is 0x44050001, 840 is 0x44050A31 (L468, L504) | Confirmed | R2b 13: `freedreno_devices.py` line 1583 `GPUId(chip_id=0x44050001, name="Adreno (TM) 830")` | None |
| P36 | Turnip tracks heap budget across instances (Mesa a5b7ecdf79) (L511–514) | Confirmed (as cited) | R2b 14: Droid-Deck/Drivers `87afeda` quotes "tu: Track heap budget across instances" | None |
| P37 | gpuinfo blocks automated access, "explained" in its issue #120 (L489–492) | Partly | R2b 15: #120 is a regional block after a bot attack, closed 9 Sep 2025 "available again from every region" | None |
| P38 | VulkanCapsViewer v4.13 (build 48, 22 Aug 2026) is current; API 36; two permissions; SHA-256 8c40dc81… (L575–585) | Partly | R2b 16: 4.13 is `4226d17`; **4.14 tagged 5 Dec 2026** (`3271ee1`); permissions and target SDK are set by Qt at build time; hash unverifiable | D11.294 |
| P39 | The uploaded JSON holds manufacturer, model, build ID, incremental, UUIDs, LUID, layers, optional submitter; no IMEI or account (L592–600, L982–984) | Confirmed (with additions) | R2b 17, R2d 22: `vulkanDeviceInfo.cpp` 904–907, 319–321, 950–957, 1059, 1165–1175; base URL **`http://vulkan.gpuinfo.org/`** (`vulkanDatabase.cpp` 34) | D11.293, L11.76 |
| P40 | The submitter is publicly indexed (VulkanCapsViewer#223) (L600–603) | Partly (claim right, citation wrong) | R2b 18: server `reportdisplay/device.php` 73 links `listreports.php?submitter=`; default blank (`settings.cpp` 29); #223 is about X11 and Wayland | D11.293 |
| P41 | CLI flags are desktop-only; on Android use the GUI (L586–591) | Partly | R2b 19: `main.cpp` 71–75 has no Android guard; in practice the GUI [inferred] | None |
| P42 | VulkanCapsViewer#281: crashes on a Galaxy S25 Ultra on Android 16 / One UI 8.5 (L604–606) | Confirmed (with additions) | R2b 20: "When trying to tap anything other than core1.0/1.1/1.2/1.3, the application will crash immediately"; also One UI 9 | D11.294, L11.76 |
| P43 | Action 1: clear the four GPU debug-layer settings before a report (L626–633) | Partly | R2b 21: layers load only into a debuggable app, a userdebug build or one with `injectLayers.enable`; CapsViewer has none; harmless, not needed | Not folded (GFD11) |
| P44 | Action 3: leave Submitter and Comment blank; keep Turnip reports out (L640–646) | Confirmed | R2b 22: rows P39, P40; the firmware strings are already public in STATE.md; the Turnip advice is opinion | L11.76 |
| P45 | libadrenotools loads `/system/lib64/libvulkan.so` in an isolated namespace and hooks `vulkan.*` names; apps call `adrenotools_open_libvulkan(…, CUSTOM)` (L80–97, L1484–1488) | Confirmed (line 93, not 96) | R2b 23, R2d 28: `driver.cpp` line 93 `linkernsbypass_namespace_dlopen_unique("/system/lib64/libvulkan.so", …)`; `hook_impl.cpp` 47 `if (!strstr(filename, "vulkan."))`; Turnip's own present extensions only under `TU_USE_WSI_PLATFORM` | D12.137 |
| P46 | `VK_EXT_present_timing` comes with Android 17 (API 37), not 16 (L84–88, L96–100, L672–683) | Confirmed | R2b 24, R2c 9: developer.android.com frame-pacing page, updated 2026-06-05, "introduced in Android 17 (API level 37) and higher". Missed: also needs `service.sf.present_timestamp`, the loader's flag and the driver's calibrated timestamps | D11.291 |
| P47 | Android's `libvulkan.so` keeps the WSI above both Qualcomm's driver and an adrenotools Turnip (L19–26, L647–655) | Confirmed (for apps presenting through Android's loader) | R2c 1: `driver.cpp` line 93; for GameNative see P52 | D12.516 |
| P48 | swapchain.cpp blob `09b0a145…` is AOSP main; driver.cpp `28c1b5f6…` (L18–21, L80–82, L652–654, L694, L818) | Partly | R2c 2: `09b0a145` is at the tips of lineage-22.1 and 22.2, Android 15; Android 16's is `5e2b55ef`/`dd6aa998`, 17's `48e25861` | D11.292 |
| P49 | `driver.cpp` "line 96" is the dlopen; function spans 19–97 (L24, L75, L709–712) | Partly | R2c 3: lines 19–94, load at 93; line 96 starts `adrenotools_import_user_mem` | None |
| P50 | `hook_android_dlopen_ext` and the sphal hook load the custom driver in its own namespace (L76–78, L713–720) | Confirmed (lines off by a few) | R2c 4: `hook_impl.cpp` 38–140, line 129 `android_dlopen_ext(hook_params->customDriverName.c_str(), …)` | None |
| P51 | Hooks fail if SkiaVK already loaded a driver (L720–722) | Confirmed (lines 125–126) | R2c 5: "If there is already an instance of a Vulkan driver loaded hooks won't be applied … skiavk generally" | None |
| P52 | A Turnip through adrenotools "uses the same VK_GOOGLE_display_timing implementation as the stock driver" (L71–86, L656–663, L706–722) | Partly | R2c 6: true for Banana Native or Dolphin; **not for GameNative's games**: GameNative/mesa `9f7cb62` `wrapper_physical_device.c` 371 `wsi_device_init(...)`, `wrapper_device.c` 39–44 `wrapper_filter_extensions = { … .GOOGLE_display_timing, … }`; no present_timing | D12.516, L15.36, L12.26 and C14.6 marked |
| P53 | Turnip supplies `VK_ANDROID_native_buffer` through Mesa's `vk_android.c` (L82–84, L745–757) | Confirmed (commit `159aec41` unverifiable) | R2c 7: `vk_android.c` 471 `vk_common_AcquireImageANDROID`, 568; `tu_device.cc` 426 `.ANDROID_native_buffer = has_gralloc` | D12.137 |
| P54 | Mesa's WSI serves DRM, Wayland, X11, not Android; direct dlopen of Turnip loses Android's WSI (L664–667, L738–745) | Confirmed | R2c 8: `tu_wsi.h` 15–20 `TU_USE_WSI_PLATFORM` only for Wayland, XCB, Xlib, Display; present id, wait, timing and display timing inside it | D12.137 |
| P55 | Present timing "merged in Vulkan 1.4.335 on Nov 26, 2025" (L679–681) | Partly | R2c 10: Vulkan-Docs ChangeLog line 1715 "November 28, 2025 Vulkan 1.4.335", line 1757 "New Extensions: VK_EXT_present_timing" | Not folded (GGD7) |
| P56 | The Android 17 CDD ([C-SR-3]) and `VP_ANDROID_17_requirements.json` name present timing (L676–679) | Partly | R2c 11: the profile is real, "mandated for chipsets that launch (or renew Google Requirements Freeze) on Android 17"; the CDD text unread | D11.291, L11.75 |
| P57 | Both extensions use CLOCK_MONOTONIC; present timing has PRESENT_STAGE_LOCAL and SWAPCHAIN_LOCAL domains and relative or absolute targets (L684–689) | Partly | R2c 12: clock right; Android 17's loader gives only `kStageLocal` and `presentAtRelativeTimeSupported = false` | D11.291 |
| P58 | Display timing internals, `MAX_TIMING_INFOS = 10`, `MIN_NUM_FRAMES_AGO = 5` (L689–698) | Partly | R2c 13: true of the Android 15 blob; Android 16 (`dd6aa998`) dropped `MIN_NUM_FRAMES_AGO`, reports each present once its stamps arrive | D11.292 |
| P59 | Android 16 added `APerformanceHint_setNativeSurfaces` and `ASessionCreationConfig_setUseAutoTiming` (L699–702) | Confirmed (unsupported on this phone) | R2c 14: `libandroid.map.txt` 418, 433 `# introduced=36`; Banana Native's log "surface binding 0 … auto GPU 0" (D10.191) | Not folded (GGD12) |
| P60 | Neither display timing nor ADPF can be turned on from adb for another app (L702–705) | Confirmed | R2c 15: an app must call them; layer injection is gated | None (D4.21) |
| P61 | `/data/local/debug/vulkan` needs `ro.debuggable=1` and dumpable; debug layers need a debuggable app or targetSdk 30+ with `injectLayers.enable` (L723–736) | Partly | R2c 16: `GraphicsEnv.cpp` 210–219: dumpable **or** a debuggable build; `gpu_debug_app` must equal the package; no API 30 check in the code | Not folded (GGD13: link 4) |
| P62 | swapchain.cpp implements surface, swapchain and display timing and calls the driver through `VK_ANDROID_native_buffer` (L736–738) | Confirmed | R2c 17: lineage-23.2 swapchain.cpp 2361 `fence_clone = dup(fence_fd);`, 2369, 2519 | None |
| P63 | Turnip passed Android Vulkan 1.3 conformance (Collabora, 10 Sep 2026) (L755–757) | Unverifiable here | R2c 18: Khronos list unread | None |
| P64 | Choreographer and SurfaceTransaction timing calls and their API levels (L761–781) | Confirmed | R2c 19: `libandroid.map.txt` 54, 58–64, 301–302, 311, 322, 329 | None |
| P65 | FrameTimeline gives expected and actual frame slices "across every app" on an unrooted Samsung (L781–787) | Partly | R2c 20: Perfetto `frametimeline.md` lines 13–15 "SurfaceViews are currently not supported" | D10.33 checked |
| P66 | `--timestats -clear -enable / -dump / -disable` works without root, with `totalFrames`, `averageFPS`, a `presentToPresent` histogram (L789–795, L831–838, L932–934, L1002–1009) | Confirmed (1 ms bins only to 34 ms) | R2c 21, R2d 8: developer.android.com slow-session (updated 2026-12-01) "totalFrames = 274", "averageFPS = 30.179"; SurfaceFlinger.cpp 6362 lets `AID_SHELL` dump | D7.68, L7.75 |
| P67 | `--latency "<layer>"` prints the refresh period and up to 127 rows (L795–803) | Partly | R2c 22: `FrameTracker.h` 42 `NUM_FRAME_RECORDS = 128`; but `Layer.cpp` 615–631 `if (FlagManager::getInstance().deprecate_frame_tracker())` → FrameTimeline, at most `kDefaultMaxDisplayFrames = 64` | D7.204, D7.202 marked, O7.11 |
| P68 | `gfxinfo <pkg> framestats` covers only HWUI frames (L803–813) | Confirmed (from source; not run) | R2c 23: `FrameInfo.h` 36–66; `ThreadedRenderer.java` 681–706 | D10.311, D10.28 marked |
| P69 | Compare drivers with FrameTimeline's `jank_type`, `present_type`, `on_time_finish`, `gpu_composition` (L840–862) | Partly | R2c 24: columns in `frametimeline.md` 218–243 (`gpu_composition` unchecked); SurfaceView limit; for GTA V it measures the Wrapper's presents | None |
| P70 | `dumpsys thermalservice` works on an unrooted retail Samsung (L866–872, L916) | Confirmed | R2d 1: `ThermalManagerService.dumpInternal` checks only DUMP (line 895); the phone's dump of 3 Dec is in the repository | None (D10.28, D5.56) |
| P71 | "Verified on a Galaxy S24" in Chromium's python-adb `high_test.py` at `1e1b3027…`; A52 on StackExchange 246774 (L917–921) | **Not found** | R2d 2: luci/python-adb last changed 30 Aug 2017; no revision mentions thermalservice; the commit is "not our ref" | None |
| P72 | Thermal status codes 0–6 (L924–925) | Confirmed | R2d 3: PowerManager reference `THERMAL_STATUS_SHUTDOWN` "Constant Value: 6" | None |
| P73 | Output layout, "ThermalHAL AIDL 1 connected: yes", type numbers (L925–931) | Partly | R2d 4: layout right; the HAL line prints the framework's version: the phone reads `ThermalHAL AIDL 3  connected: yes` | None |
| P74 | Thermal dump privacy: none (L930–931) | Confirmed | R2d 5: only callback counts, temperatures and thresholds | None |
| P75 | Fold 7 sensor names "could not verify"; S24 has AP, BAT, CP, PA, SKIN, SUBBAT, USB (L987–991) | Partly (answered here) | R2d 6: the phone's 3 Dec dump lists AP, BAT, SUBBAT, CP, PA, SKIN, USB; no GPU, hinge or cooling devices | Not folded (GHD1: link 5) |
| P76 | Action 1: a 1 Hz `date … ; dumpsys thermalservice \| grep …` loop (L995–1000) | Partly | R2d 7: runs, but `GPU` never matches here, each sensor matches twice (cached and HAL); the kit already does it (`f7 bench --sample-s 1`, `thermal.parse_thermalservice`) | None |
| P77 | Timestats gives "1 ms presentToPresent display histograms" (L880–883) | Partly | R2d 9: 1 ms to 34 ms, 2 ms to 50, 4 ms to 150, 50 ms to 1,000 (`TimeStatsHelper.cpp` `histogramConfig`) | D7.68 |
| P78 | (Found at source, not in the report) a timestats dump covers a whole bracketed run | Partly: a gap in rank 2 | R2d 10: `populateLayerAtom` "// Always clear data. clearLayersLocked();"; `onPullAtom` enables timestats at the first pull | D7.205, O7.11, O9.6 |
| P79 | Timestats lists package and activity names of recent layers (L940–942) | Confirmed | R2d 11: "layerName = SurfaceView[com.google.test/com.devrel.MainActivity]@0(BLAST)#132833" | D7.68 |
| P80 | Rank 2 (timestats) is new to the kit (L909–912) | Partly | R2d 12: no `timestats` in `kit/`, but it is FPS 07's gap 8 and O9.6; unlike `--latency` it cannot lose frames [inferred] | L7.75 |
| P81 | `graphics.gpu.profiler.support` is defined by the Android 17 CDD and "permitted by shell.te" (L944–948) | Partly | R2d 13: readable through `graphics_config_prop` for every coredomain, not a shell.te rule; Android 16 CDD read 4 Dec | D11.288 |
| P82 | `perfetto --query` "dumps exact counter_ids" (L891–892, L949–953) | **Wrong** | R2d 14: `perfetto_cmd.cc` prints producers, data sources, sessions; `--query-raw` "prints raw proto-encoded bytes" | D11.289, O11.3 |
| P83 | Rank 3 privacy: none (L889–895, L953–954) | Partly | R2d 15: `--query` prints each producer's PID, UID and process name; keep only the data-source block | D11.289, O11.3, O11.17 |
| P84 | Rank 3 is a cheap addition (L909–912) | Confirmed, duplicates the plan | R2d 16: already O11.3's test | None |
| P85 | Rank 4 aligns clocks per frame with FrameTimeline's `jank_type` (L884–886, L961–964) | Partly | R2d 18: "SurfaceViews are currently not supported"; `gpu_frequency` fires only on change | D10.33 checked |
| P86 | Redact with `/system/bin/trace_redactor` or share only the SQL CSV (L965–968, L1010–1013) | Partly | R2d 19: only `system_server` transitions into it; it keeps one package; the project never commits a trace (D10.32) | Not folded (GHD4) |
| P87 | Rank 4 is a cheap new addition (L909–912) | Partly | R2d 20: already B10.4, O9.21, O9.22, O11.3 | None |
| P88 | VulkanCapsViewer 4.13 saves a full JSON locally without root (L969–975, L1020) | Partly | R2d 21: tag 4.13 `5e9b073`; `slotSaveReport` writes `<deviceName>.json`, no upload; 4.14 tagged 5 Dec | D11.293, D11.294 |
| P89 | An APK with `injectLayers.enable` "unlocks" `enable_gpu_debug_layers` on retail (L975–982, L1015–1025) | Partly | R2d 23: needs `gpu_debug_app` = its package; works only for the APK that declares it; settings persist across reboots | Not folded (GHD7) |
| P90 | Rank 5 is an adb-only addition (L909–912) | Partly | R2d 24: an app install or a rebuilt APK; `cmd gpu vkjson` (D11.42) needs neither | None |
| P91 | No invented measurements; examples labelled [illustration] (L1471–1474) | Confirmed | R2d 25: 41.5, 39.2, 59.840 and others are labelled | None |
| P92 | One UI 8 keeps AOSP's "CTS-mandated" trace rules (L1475–1479) | Partly | R2d 26: the CDD requires `gpu_frequency` only where `graphics.gpu.profiler.support` is declared | None |
| P93 | The 8 Elite uses KGSL with `trace_gpu_frequency(…/1000, 0)` in kHz (L1480–1483) | Confirmed | R2d 27: the phone reads `/sys/class/kgsl/kgsl-3d0/max_pwrlevel` (D10.57); kHz from the S25+ source (D10.32) | None |
| P94 | Sparse and GPL flags come from neighbouring 800.x logs, pending a phone check (L1489–1493) | Partly: superseded | R2d 29: the phone's own log of 1 Dec reads "image3D 0 aliased 0" (D15.8) | None |

## 4. What changes in the chain

Every chain line added or changed by this fact-check (links 7, 9, 10, 11, 12, 14 and 15):

| ID | File | Change | Why |
|---|---|---|---|
| D7.204 | `chain/07b-thirty-fps-floor-continued.md` | added | `--latency` holds 127 rows, or 64 with a fixed build flag (P67) |
| D7.68 | `chain/07b-thirty-fps-floor-continued.md` | added | timestats commands, counts and bins (P66, P77, P79) |
| D7.205 | `chain/07b-thirty-fps-floor-continued.md` | added | statsd clears timestats at every pull (P78) |
| D7.52 | `chain/07b-thirty-fps-floor-continued.md` | added | the kit's default run is 21 minutes (`ef7a5f7`) |
| L7.75 | `chain/07b-thirty-fps-floor-continued.md` | added | timestats as a lossless second frame source, with its limits |
| O7.11 | `chain/07b-thirty-fps-floor-continued.md` | added | count `--latency` rows and bracket timestats beside one bench run |
| D7.202 | `chain/07b-thirty-fps-floor-continued.md` | marked partly replaced by D7.204 | 127 rows only with the flag off |
| L7.68 | `chain/07b-thirty-fps-floor-continued.md` | changed (From + D7.204, D7.68; a sentence) | the window may be 64; timestats is a second route |
| O7.10 | `chain/07b-thirty-fps-floor-continued.md` | changed (expectation) | 64 rows would overrun every poll |
| D7.14 | `chain/07-thirty-fps-floor.md` | marked partly replaced by D7.52 | the default 10 minutes is now 21 |
| O9.6 | `chain/09-next-data.md` | changed (expectation) | timestats reset (D7.205); gfxinfo is HWUI only (D10.311) |
| D20.99 | `chain/10b-phone-platform-continued.md` | added | Perfetto v59.2, 4 Dec (P15) |
| D10.311 | `chain/10b-phone-platform-continued.md` | added | gfxinfo framestats cover only HWUI frames (P68) |
| D20.59 | `chain/10b-phone-platform-continued.md` | marked partly replaced by D20.99 | newest release is v59.2, not v59.1 |
| D10.28 | `chain/10-phone-platform.md` | marked partly replaced by D10.311 | gfxinfo's frame statistics are not a Vulkan game's |
| D10.33 | `chain/10-phone-platform.md` | marked partly replaced by L11.74 | an empty source list does not rule counters out; rest checked at source |
| D10.169 | `chain/11b-gpu-and-qualcomm-driver-continued.md` | added | AOSP's tracing policy read at source; the shell itself may use atrace (P1–P4, P9) |
| D11.287 | `chain/11b-gpu-and-qualcomm-driver-continued.md` | added | KGSL relays GMU clock steps, stamped when read (P5–P7, P10) |
| D10.217 | `chain/11b-gpu-and-qualcomm-driver-continued.md` | added | Perfetto's sys_stats can poll devfreq (P7) |
| D11.288 | `chain/11b-gpu-and-qualcomm-driver-continued.md` | added | CTS starts the vendor counter producer itself (P13, P81) |
| D11.289 | `chain/11b-gpu-and-qualcomm-driver-continued.md` | added | what `--query` prints; counter IDs only in `--query-raw` (P82, P83) |
| D11.290 | `chain/11b-gpu-and-qualcomm-driver-continued.md` | added | Android 17's stock A830 driver is 1.3.284, no budget (P24) |
| D11.291 | `chain/11b-gpu-and-qualcomm-driver-continued.md` | added | Android 17's loader: one domain, absolute only; VPA17 binds new chips (P56, P57) |
| D11.292 | `chain/11b-gpu-and-qualcomm-driver-continued.md` | added | Android 16's loader reports display timing without the 5-frame wait (P48, P58) |
| D11.293 | `chain/11b-gpu-and-qualcomm-driver-continued.md` | added | what a CapsViewer upload holds, over plain HTTP (P39, P40, P88) |
| D11.294 | `chain/11b-gpu-and-qualcomm-driver-continued.md` | added | CapsViewer 4.14; 4.13's crash on One UI 8.5 and 9 (P38, P42) |
| L11.73 | `chain/11b-gpu-and-qualcomm-driver-continued.md` | added | trust a clock series, not millisecond step times |
| L11.74 | `chain/11b-gpu-and-qualcomm-driver-continued.md` | added | an empty `--query` proves nothing; the read-only check |
| L11.75 | `chain/11b-gpu-and-qualcomm-driver-continued.md` | added | an update would most likely bring neither 1.4 nor a budget |
| L11.76 | `chain/11b-gpu-and-qualcomm-driver-continued.md` | added | saving is safe, uploading is the owner's call; use 4.14 |
| O11.17 | `chain/11b-gpu-and-qualcomm-driver-continued.md` | added | read the profiler property and the producer library |
| D10.32 | `chain/11b-gpu-and-qualcomm-driver-continued.md` | marked partly replaced by D11.287, L11.73 | GMU steps are stamped when the kernel reads them |
| D10.227 | `chain/11b-gpu-and-qualcomm-driver-continued.md` | changed (Source) | its AOSP part checked at source (D10.169) |
| L11.71 | `chain/11b-gpu-and-qualcomm-driver-continued.md` | changed (From + D11.290; a sentence) | Android 17's own driver is still 1.3.284 |
| C11.2 | `chain/11-gpu-and-qualcomm-driver.md` | changed (From + L11.75; status) | strengthened |
| C11.5 | `chain/11-gpu-and-qualcomm-driver.md` | changed (conclusion) | step timing caveat; devfreq poll route |
| O11.1 | `chain/11-gpu-and-qualcomm-driver.md` | changed (how) | CapsViewer 4.14; saving sends nothing; O11.17's reads |
| O11.2 | `chain/11-gpu-and-qualcomm-driver.md` | changed (how) | also `devfreq/cur_freq` |
| O11.3 | `chain/11-gpu-and-qualcomm-driver.md` | changed (how, expectation) | trim `--query`; no counter IDs; empty does not rule out |
| D12.516 | `chain/12b-turnip-and-driver-loading-continued.md` | added | GameNative's Wrapper drops display timing, has no present timing (P52) |
| D12.137 | `chain/12b-turnip-and-driver-loading-continued.md` | added | Turnip's present extensions only with a non-Android WSI (P45, P53, P54) |
| D12.107 | `chain/12b-turnip-and-driver-loading-continued.md` | changed (Source) | mechanism checked in Mesa's tree (D12.137) |
| D16.94 | `chain/12b-turnip-and-driver-loading-continued.md` | changed (Source) | checked at the wrapper's source of 20 Nov (D12.516) |
| L12.26 | `chain/12b-turnip-and-driver-loading-continued.md` | marked partly replaced by L15.36 | behind the Wrapper no Turnip gives present timing |
| D14.451 | `chain/14b-dxvk-continued.md` | added | DXVK logs enabled features; bufferDeviceAddress only for NVIDIA (P26) |
| D14.452 | `chain/14b-dxvk-continued.md` | added | termux #22634's DXVK log on 512.800.13 (P25) |
| L14.84 | `chain/14b-dxvk-continued.md` | added | how to read DXVK's feature rows |
| D14.3 | `chain/14-dxvk.md` | marked partly replaced by D14.452 | robustness2's bits read 1 on one 512.800 build |
| C14.6 | `chain/14-dxvk.md` | changed (From + L15.36; status) | the Wrapper too would have to pass present timing |
| L15.36 | `chain/15b-vkd3d-proton-continued.md` | added | GTA V gets neither pacing extension behind the Wrapper |
| L15.35 | `chain/15b-vkd3d-proton-continued.md` | changed (From + D12.516; a sentence) | strengthened by the Wrapper's source |

The "Changed by later links" lists of 07b, 11b, 12b and 14b each got one line. Report outside the chain: [FPS 07](../fps/07-proving-a-30-fps-floor.md), section 3, row 2, corrected in place (`--minutes` now defaults to 21).

## 5. Assumptions and limits

- **Hosts refused** (shell and web fetch): android.googlesource.com, source.android.com (so the Android 16 and 17 CDD text, "[C-7-7]" and "[C-SR-3]" were not read), docs.mesa3d.org, gitlab.freedesktop.org, docs.qualcomm.com, mysupport.qualcomm.com, vulkan.gpuinfo.org (no report ID read), chromium.googlesource.com, android.stackexchange.com, and the GitHub API (no release notes of Droid-Deck/Drivers or VulkanCapsViewer).
- **Read on mirrors:** AOSP sepolicy, frameworks/native, frameworks/base and CTS on LineageOS's GitHub branches (22.x for Android 15, 23.x for 16, 24.0 for 17) and aosp-mirror's `android16-release`/`android16-qpr1-release`; Mesa on the chaotic-cx GitHub mirror at `2fef7cf`. We assume Lineage did not change the lines quoted.
- **Samsung's own policy, kernel and builds were not read.** Every "works on retail" here is AOSP's default; Samsung can relabel files, compile events out, or set `deprecate_frame_tracker`. KGSL was read in Qualcomm's Linux tree (1 Dec 2026), not the Galaxy or Fold 7 kernel.
- **GameNative's Wrapper** was read at its source of 20 Nov 2026; the archive on the phone may differ (chain L12.22).
- **Other phones' data:** the 6 Dec Android 17 log names no model; termux #22634 is a OnePlus 13 through a wrapper; DroidDeck #3146 is an HONOR. None is this phone's.
- **The SQL** was run on a synthetic trace, not a phone trace; the Fold 7's thermal zone names and units may differ.
- Nothing in this report was measured on the Fold 7; its only [F7] facts are re-reads of logs already in the repository.

## 6. For the orchestrator

**(a) STATE.md** (old → new):

- "No Turnip in GameNative's list can offer present timing here, on any Android, so Enhanced too is capped by the FPS limiter (chain L12.26, L15.35)." → "GameNative's Wrapper drops display timing and has no present timing, so no Turnip can pace GTA V: the FPS limiter caps it (chain L15.36)."
- Open item 5: "`--minutes` still 10, while a verdict, and each A/B arm, needs 21 or more, as minute 1 is not judged: chain D7.14, L7.19" → "`--minutes` now defaults to the 21 a verdict needs: chain D7.52, L7.19".
- Open item 1: "a Vulkan Hardware Capability Viewer report of driver 512.800.39" → "a Vulkan Hardware Capability Viewer (4.14) report of driver 512.800.39, saved, not uploaded (chain L11.76)".
- Optional, the phone's Perfetto clause: "Perfetto's is untried (chain C11.5, O11.3)" → "Perfetto's is untried; its steps are stamped late (chain C11.5, L11.73, O11.3)".

**(b) STALE-FIXED rows:**

| File | Said | Now |
|---|---|---|
| `chain/10b-phone-platform-continued.md` D20.59 | Perfetto's newest release is v59.1 (23 Oct 2026) | v59.2 (4 Dec 2026); v59.0 was never released (D20.99) |
| `chain/07b-thirty-fps-floor-continued.md` D7.202 | `--latency` keeps the last 127 presents of a layer | 127 only while the fixed flag `deprecate_frame_tracker` is off; with it on, FrameTimeline's last 64 (D7.204; One UI 8's value unread) |
| `chain/07-thirty-fps-floor.md` D7.14 | The default 10 minutes is void | The kit runs 21 minutes by default since `ef7a5f7` (D7.52) |
| `research/fps/07-proving-a-30-fps-floor.md` section 3, row 2 | `--minutes` defaults to 10; still defaults to 10 | 21 by default since commit `ef7a5f7` (chain D7.52) |
| `research/STATE.md` open item 5 | `--minutes` still 10 | 21 by default (chain D7.52) |
| `chain/11b-gpu-and-qualcomm-driver-continued.md` D10.32 | KGSL sends the event at every clock change (timing implied exact) | Every step is sent, but GMU-made steps are stamped when the kernel reads them (D11.287, L11.73) |
| `chain/12b-turnip-and-driver-loading-continued.md` L12.26 | A Mesa-main Turnip of 6 Nov on could give present timing on Android 17 | Not for GameNative's games: the Wrapper has no present timing and drops display timing (D12.516, L15.36) |
| `chain/14-dxvk.md` D14.3 | Robustness2's feature bits are not in the dumps | One DXVK log on 512.800.13, through a wrapper, shows them at 1 (D14.452) |
| `chain/10-phone-platform.md` D10.28 | gfxinfo gives frame statistics | Only of Android's UI renderer, not of a Vulkan game's SurfaceView (D10.311) |
| `chain/10-phone-platform.md` D10.33 | No gpu.counters source found (read as none) | An empty source list does not rule counters out: CTS starts the vendor producer first (D11.288, L11.74) |

**(c) Corrections-log rows:** none. Report 02 is raw Gemini output and overturns no earlier report; the earlier reports' points it touches (FPS 07's default, the Adreno 830 report's section 6.3) are sharpened, not overturned, and the stale default is a kit change.

## 7. Changes for other links

Proposed for the session that owns these links; not applied here.

- **Link 4, D4.21** (layer injection): confirmed at source. Android loads debug Vulkan layers into an app only if it is dumpable (debuggable, or opted in with `com.android.graphics.injectLayers.enable`) or the build is debuggable, and `enable_gpu_debug_layers` is set and `gpu_debug_app` names the package; no target-SDK check in the code (R2c GGD13, R2b GFD11, R2d GHD7; P61, P89). Add "checked at source 8 Dec" to D4.21's Source.
- **Link 5, D5.56** (thermal table): the committed dump of 3 Dec names seven sensors, AP (type 0), BAT and SUBBAT (2), CP (12), PA (5), SKIN (3), USB (4), with no GPU or hinge sensor and no cooling devices; the HAL line reads `ThermalHAL AIDL 3` (R2d GHD1; P75). A data line in link 5, or a phrase in D5.56.
- **Link 18, B18.9 and D18.41** (Banana Native's display-timing pacing): Android 16's loader reports each present's timing as soon as its stamps arrive, with no five-present wait (now chain D11.292; R2c GGD2). B18.9's feedback loop can act one present after the stamps land.
- **Links 16 and 18** (a lead): the F7 builds are the project's own APKs, so a measuring build could be debuggable or carry `injectLayers.enable`; whether Qualcomm's driver then gives render stages is unknown (R2a GEL3; P17). A [lead] line, not a plan.
