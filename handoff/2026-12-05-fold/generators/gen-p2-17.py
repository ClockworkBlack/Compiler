import json
A = json.load(open('/home/user/Compiler/chain-inbox/audit.json'))
IDX = {x['id']: x for x in A['staged']}
def src(i): return IDX[i]['source']
M = 'mesa pin d6cc2dc'
out = []
def D(i, link, fact, label, checked, marks=None, source=None):
    d = {"staged": i, "action": "fold", "link": link, "kind": "D",
         "cells": {"fact": fact, "label": label, "source": source or src(i)}, "checked": checked}
    if marks: d["marks"] = marks
    out.append(d)
def L(i, link, frm, therefore, checked):
    out.append({"staged": i, "action": "fold", "link": link, "kind": "L",
                "cells": {"from": frm, "therefore": therefore}, "checked": checked})
def O(i, link, missing, how, needs, expect, decides, checked):
    out.append({"staged": i, "action": "fold", "link": link, "kind": "O",
                "cells": {"the missing data": missing, "how to get it": how, "needs": needs,
                          "we expect": expect, "it decides": decides}, "checked": checked})
def held(i, same, checked): out.append({"staged": i, "action": "held", "same_as": same, "checked": checked})
def hold(i, reason): out.append({"staged": i, "action": "hold", "reason": reason})

# ---------------- data ----------------
D("WUD1", 12, "Mesa's CI at the pin (d6cc2dc, 3 Dec 2026) runs Turnip on A618, A660, A702 and A750 boards and an A618 Android (Cuttlefish) job; no A8xx job exists, and the KGSL back end is only compiled (the no-libdrm build), never run: nothing upstream tests the Adreno 830 on KGSL.", "[doc]",
  f"src: {M} src/freedreno/ci/gitlab-ci.yml (a618-android: CUTTLEFISH_GPU_MODE; jobs a618, a660, a702, a750 only), .gitlab-ci/build/gitlab-ci.yml lines 598-610 (debian-no-libdrm, build only, freedreno-kmds=kgsl)")
D("WUD2", 12, "Mesa CI's A750 Vulkan suite (d6cc2dc) adds runs under debug flags: `gmem-` with `TU_DEBUG=gmem,forcebin,forcecb` because \"Autotuner forces sysmem on most CTS tests\", `bypass-` with `sysmem`; its `IR3_SHADER_DEBUG=spillall` run is disabled for \"crashing the board so hard it goes into Sahara mode\" (`src/freedreno/ci/deqp-freedreno-a750-vk.toml`).", "[doc]",
  f"src: {M} src/freedreno/ci/deqp-freedreno-a750-vk.toml lines 11-67")
D("WUD4", 12, "Turnip's `pipelineCacheUUID` hashes the driver's build id, the chip id (low 32 bits), `uche_trap_base` and the compiler options (`tu_device_get_cache_uuid()`, `src/freedreno/vulkan/tu_device.cc`, Mesa d6cc2dc), and TU_DEBUG nomultipos and computeroundrobin are compiler options: a different Turnip package, or such a flag, invalidates every pipeline cache built before; only builds with the same fixed `-Dtu-build-id` (option added 4 Jun 2026, 5943d01e86) share one.", "[doc]",
  f"src: {M} tu_device.cc lines 85-137 (compiler options from TU_DEBUG nomultipos, compute_round_robin; cache UUID); meson.options 'tu-build-id' (5943d01e86, committed 4 Jun 2026). The staged 'since June 2026' made exact")
D("WUD5", 12, "Turnip has no RenderDoc integration of its own (`vk_instance_start_renderdoc_capture()` has no caller at Mesa d6cc2dc), and on a release build `vk_errorf()` text, device loss included, is delivered only to an app's debug messenger or report callback (Turnip never sets the runtime's `enable_debug_logging`).", "[doc]",
  f"src: {M} src/vulkan/runtime/vk_log.c lines 114-150 (release builds return early unless enable_debug_logging or a callback is set; only anv/hasvk set it); grep: vk_instance_start_renderdoc_capture defined, never called")
D("WUD6", 12, "Mesa's `docs/features.txt` has no column for KGSL or the fuse-dependent ray tracing, so `get_device_extensions()` in `src/freedreno/vulkan/tu_device.cc` is the reliable per-GPU list, and `git merge-base --is-ancestor <commit> 26.N-branchpoint` the reliable test of which release branch has a commit.", "[doc]",
  "report only for features.txt (expert/mesa/12, section 2); the merge-base test used throughout this fold at the mesa pin")
D("WUD7", 12, "Mesa's 2026 branch points (commit dates of the tags, Mesa d6cc2dc): 26.0 on 21 Jan, 26.1 on 15 Apr, 26.2 on 15 Jul, 26.3 on 15 Oct 2026 (25.3 on 15 Oct 2025); releases 26.0.0 on 11 Feb, 26.1.0 on 6 May, 26.2.0 on 5 Aug, 26.3.0 on 9 Nov and 26.3.1 on 18 Nov 2026.", "[doc]",
  f"src: {M} git log -1 of tags 25.3/26.0-26.3-branchpoint and mesa-26.0.0, 26.1.0, 26.2.0, 26.3.0, 26.3.1. The staged '(the release tags were not in the clone read)' dropped: they are in the pinned clone and match")
D("WUD8", 12, "By ancestry at Mesa d6cc2dc: Turnip gen8 (`a9f05399ae4`, landed 20 Jan 2026) and concurrent binning on A7xx (`ea24dce5e37`) are in 26.0; the A830 properties (`9da2ebf09c0`), gen8 LRZ (`88ae2365b26`), `VK_QCOM_image_processing`, alpha-to-coverage emulation (`e1fd5a4a573`) and the C++ autotuner (`40ffc052aff`) in 26.1; `VK_KHR_maintenance9` (`9ee6a23b8f`) and concurrent binning off by default in 26.2; software multiview with the `noconform` flag removed (`f5bf54ac837`, `82b868960e0`) and the firmware rollover workaround (`118ec7f45b1`) in 26.3.", "[doc]",
  f"src: {M} git log and git merge-base --is-ancestor against each branch point for every named commit; 82b868960e0's message 'drop the now redundant noconform TU_DEBUG option'")
D("WUD9", 12, "Mesa's release notes (d6cc2dc, docs/relnotes) list five Turnip 'New features' in 2026: `VK_KHR_robustness2` (26.0.0), `VK_QCOM_image_processing` and `VK_EXT_present_timing` (26.1.0), `VK_GOOGLE_display_timing` (26.2.0, for KHR_display, opt-in for X11 and Wayland), `VK_QCOM_rotated_copy_commands` (26.3.0); the expert report counts over thirty Turnip features in the log.", "[doc]",
  f"src: {M} docs/relnotes/26.0.0, 26.1.0, 26.2.0, 26.3.0.rst 'New features'; the 'over thirty' count report only")
D("WUD10", 12, "Turnip offers `VK_EXT_present_timing` and `VK_KHR_calibrated_timestamps` only when the GPU has a persistent counter and the kernel back end reads a GPU timestamp (`has_calibrated_timestamps`, `get_device_extensions()`, Mesa d6cc2dc). KGSL sets `has_gpu_timestamp` only since `e4415d24616` 'tu/kgsl: Implement KHR_calibrated_timestamps' (landed 11 Nov 2026, main only, not on the 26.3 staging branch); present timing itself was enabled on 27 Jan 2026 (`846390f259`, 26.1).", "[doc]",
  f"src: {M} tu_device.cc lines 222, 230, 385; tu_knl_kgsl.cc line 2186; the file before e4415d24616 has no has_gpu_timestamp; e4415d24616 committed 2026-11-11, in no branch point, not in mesa-26.3.1; 846390f259 committed 2026-01-27, in 26.1",
  marks=[{"id": "D12.55", "how": "partly replaced", "note": "on KGSL Turnip offers present timing only from e4415d24616 (11 Nov 2026, main only), not since 26.1; the Android 17 and present-wait parts stand"}])
D("WUD11", 12, "Turnip reports Vulkan 1.4 on every A7xx and A8xx part (`props->apiVersion` is `TU_API_VERSION`, 1.4, when `chip >= 7`, else 1.3; `tu_device.cc`, Mesa d6cc2dc), and never offers `VK_EXT_physical_device_drm` on KGSL (`!is_kgsl()`).", "[doc]",
  f"src: {M} tu_device.cc lines 139, 381, 1331-1333")
D("WUD12", 12, "Upstream Turnip at Mesa d6cc2dc exposes none of `VK_EXT_mesh_shader`, `VK_KHR_ray_tracing_pipeline`, `VK_EXT_shader_object`, `VK_EXT_descriptor_heap`, `VK_EXT_depth_bias_control`, `VK_KHR_fragment_shader_barycentric`, `VK_KHR_cooperative_matrix`, `VK_KHR_pipeline_binary`, `VK_EXT_device_fault`, `VK_EXT_fragment_shader_interlock` or `VK_KHR_maintenance10` (no entry in `tu_device.cc`), while it exposes graphics pipeline library, extended dynamic state 3, memory budget and maximal reconvergence, and ray query when the ray-tracing fuse allows (`has_raytracing`).", "[doc]",
  f"src: {M} tu_device.cc: none of the eleven names occurs in the file; lines 284 (KHR_ray_query = has_raytracing), 299, 349, 356, 375. Ray query's condition added to the staged text")
D("WUD13", 12, "Turnip exposes `VK_EXT_shader_subgroup_ballot` only when the GPU has getfiberid and the subgroup size is at most 64 (`get_device_extensions()`, Mesa d6cc2dc); upstream the A830 meets it, because `a8xx_base` sets `supports_double_threadsize = False`.", "[doc]",
  f"src: {M} tu_device.cc lines 203-207, 405-406; freedreno_devices.py a8xx_base (supports_double_threadsize = False)")
D("WUD14", 12, "Turnip turned concurrent binning off by default in `5529f15f31b` (landed 14 May 2026, in 26.2), making it opt-in through the drirc toggle `tu_allow_concurrent_binning`: binning on the BV pipe can be 'sometimes more than 50% worse' than on BR and it 'hurts performance in a number of desktop games'; `TU_DEBUG=forcecb` still forces it.", "[doc]",
  f"src: {M} git show 5529f15f31b (committed 2026-05-14, first in 26.2); tu_util.cc line 57 (forcecb)",
  marks=[{"id": "D12.20", "how": "refined", "note": "dated: 5529f15f31b, landed 14 May 2026, in 26.2 (and 26.1.3)"}])
D("WUD15", 12, "Turnip's visibility-stream fix `0bcc50d880b` (landed 1 Dec 2026) emits GPU-patched packets into IB2s, because the CP could prefetch them before the patch landed and a first GMEM bin then faulted; the gen8 LRZ fixes `e1852a339be` (LRZ pitch aligned to 32) and `2ce86eedc5d` (partial LRZ fast clear, 'Fixes e.g. \"Conan Exiles\"') landed 4 Nov 2026. All three are on Mesa main only (not on the 26.3 staging branch at d6cc2dc).", "[doc]",
  f"src: {M} git show of each (commit dates 2026-12-01, 11-04, 11-04); none in a branch point, mesa-26.3.1 or origin/staging/26.3")
D("WUD16", 12, "Turnip's C++ autotuner and its 'Preempt Optimize' mode landed 6 Apr 2026 (`40ffc052aff`, `3fcec4762f`, 26.1), but on KGSL Turnip disables preempt-optimize (`18437c7a65`, 9 Apr 2026, 26.1.0); three autotune lifetime and ordering fixes (`7c9b2268a84` and two others, landed 10 Nov 2026) were picked into 26.3.1 (18 Nov).", "[doc]",
  f"src: {M} git log (3fcec4762f, 40ffc052aff committed 2026-04-06; 18437c7a65 diff gates PREEMPT_OPTIMIZE on is_perf_cntr_selectable); docs/relnotes/26.3.1.rst lines 158-160 and mesa-26.3.1 log hold the three autotune fixes. The staged 'main only' is wrong: corrected from the tree")
D("WUD18", 12, "Mesa's memory-budget accounting became runtime helpers shared across instances (`515a6b045b3`, landed 25 Nov 2026, Cc: mesa-stable), and Turnip moved to them the same day (`a5b7ecdf79` 'tu: Track heap budget across instances'); both are on Mesa main and the 26.3 staging branch (for 26.3.2), in no release at d6cc2dc.", "[doc]",
  f"src: {M} git show 515a6b045b3; a5b7ecdf79 committed 2026-11-25; both picked onto origin/staging/26.3 (6158990c0a, 414f1de8e6). The staged 'main only' corrected")
D("WUD21", 12, "Turnip's `00-turnip-defaults.conf` (Mesa d6cc2dc) sets, for every engine named DXVK or vkd3d, `tu_autotune_algorithm=prefer_sysmem` ('DX games almost always tend to prefer SYSMEM over GMEM'), `tu_use_tex_coord_round_nearest_even_mode`, `tu_emulate_alpha_to_coverage` and `tu_enable_fast_border_color_for_undefined_formats`.", "[doc]",
  f"src: {M} src/freedreno/vulkan/00-turnip-defaults.conf lines 20-50. The staged conclusion ('says nothing about GMEM') moved to logic WUL2")
D("WVD2", 12, "Mesa's stable tooling nominates a main commit for a release branch only through a parsable `Fixes:`, `Backport-to:` or `Cc: mesa-stable` trailer (`bin/pick/core.py`); the Turnip fixes `cc656a6ce1e` (landed 12 Nov 2026) and `2ce86eedc5d` (4 Nov, partial LRZ fast clear) carry none and are on no release or staging branch at Mesa d6cc2dc.", "[doc]",
  f"src: {M} bin/pick/core.py (IS_CC, IS_BACKPORT, Fixes handling); git show of both: no such trailer; neither on origin/staging/26.3 or a branch point")
D("WVD3", 12, "Turnip's drirc option `tu_enable_ssbo_emulation` takes effect only when the part's `max_storage_buffer_range_bytes` is below `TU_D3D12_MAX_STORAGE_BUFFER_RANGE_BYTES` (2^31 - 1, `tu_common.h`; `tu_device.cc` line 95). A8xx had 2^27 bytes (128 MiB) until `652864e385f` 'tu/a8xx: Set real storage/texel buffer size limits' (landed 10 Jun 2026, 26.2) raised it to 2^31 - 1, so in current Mesa the option does nothing on an Adreno 830.", "[doc]",
  f"src: {M} tu_device.cc lines 95-98, 1213-1216; tu_common.h line 113; git show 652864e385f (- 1 << 27, + (1 << 31) - 1), first in 26.2")
D("WVD4", 12, "Turnip's SSBO-emulation option came with `9b322347264` 'tu: Add option to raise the maximum SSBO size' (landed 10 Jun 2026, 26.2); `00-turnip-defaults.conf` turns it on for vkd3d-proton games that report Unreal Engine 5 (`a799b0baca9`, 22 Oct 2026, main) and for named games whose comments say what breaks without it: DOOM Eternal 'All enemies are invisible', Ratchet and Clank: Rift Apart 'All moving objects disappear'.", "[doc]",
  f"src: {M} git log (9b322347264 and a799b0baca9 commit dates); 00-turnip-defaults.conf lines 60-63, 133-142")
D("WVD5", 12, "`TU_DEBUG=gmem_warmup` (`f5f841333e`, landed 28 Aug 2026, 26.3) preallocates VSC pitches of 0x4000 and 0x80000 instead of 0x1000 and 0x4000 so that GMEM performance tests need not loop frames; a Turnip built before it, such as V30 (Mesa main of 25 Apr 2026), lacks the flag.", "[doc]; [inferred] (V30, by date)",
  f"src: {M} tu_device.cc lines 3096-3106; tu_util.cc line 59; f5f841333e committed 2026-08-28, first in 26.3")
D("WVD6", 12, "Turnip's drirc rules match the name an application gives Vulkan (`application_name_match`, a regular expression) or the engine (`engine_name_match`); Turnip moved its options to the generator `tu_drirc_gen.py` on 2 Jun 2026 (`aa26be6ea94`), and its conf at Mesa d6cc2dc has no rule for GTA V.", "[doc]",
  f"src: {M} 00-turnip-defaults.conf (no GTA5 match); aa26be6ea9 committed 2026-06-02")
D("WVD7", 12, "Turnip implemented `VK_EXT_primitive_restart_index` on 14 Jul 2026 (`f66e3d74cb3`, 26.2), after V30's base (Mesa main of 25 Apr 2026).", "[doc]",
  f"src: {M} f66e3d74cb committed 2026-07-14, first in 26.2; tu_device.cc lists it")
D("WVD9", 12, "Turnip wrote the gen8 texture descriptor field `TEX_LINE_OFFSET` in the wrong unit (it is in bits) until `7ea5e51c8a3` (landed 2 Sep 2026, 26.3, `Fixes: eee7a6fb3581` 'tu: gen8 descriptor support').", "[doc]",
  f"src: {M} git show 7ea5e51c8a3 (committed 2026-09-02, first in 26.3)")
D("WVD10", 12, "Turnip's alpha-to-coverage emulation (`e1fd5a4a573`, landed 20 Mar 2026, 26.1) replaces the hardware's, which 'gives visually poor results for many games', and `00-turnip-defaults.conf` turns it on for every DXVK and vkd3d engine.", "[doc]",
  f"src: {M} git show e1fd5a4a573 (comment quoted); 00-turnip-defaults.conf lines 33-42")
D("WVD11", 12, "Turnip's fix `24d7df7bc96` (landed 8 Nov 2026, picked into 26.3.1 of 18 Nov) lowers terminate to demote in fragment shaders, because terminated fibers 'incorrectly participated in subsequent subgroup operations'; it `Fixes:` the quad-control exposure `825523d2eac` (18 Sep 2026, 26.3).", "[doc]",
  f"src: {M} git show 24d7df7bc96; in mesa-26.3.1 as b7843d49db and in docs/relnotes/26.3.1.rst. The staged '(main)' corrected")
D("WVD12", 12, "Turnip has a `concurrent_binning_barrier` tracepoint (`6b0df4b01a7`, Nov 2025, 26.0) that marks concurrent-binning synchronisation points on a Perfetto or u_trace timeline.", "[doc]",
  f"src: {M} tu_tracepoints.py line 176; 6b0df4b01a committed 2025-11-07")
D("WVD13", 12, "On A8xx each LRZ slice has its own fast-clear bits (one per 128 bytes, padded to 256 bits, layers to 512), and when a fast clear needs more bits than the flag RAM holds only the slices that fit get any; `2ce86eedc5d` (landed 4 Nov 2026, main only) handles that case.", "[doc]",
  f"src: {M} git show 2ce86eedc5d (commit message)")
D("WWD3", 12, "Turnip loaded a block of zeros into constant `c0` for every pipeline without a fragment shader, because its singleton empty fragment shader was zero-allocated (`dynamic_offset_loc` 0 instead of `UINT32_MAX`); `5de9701e081` 'Fixes Assassin's Creed Rogue on A660', landed on Mesa main 2 Dec 2026, in no release or staging branch at d6cc2dc.", "[doc]",
  f"src: {M} git show 5de9701e081 (committed 2026-12-02); not on origin/staging/26.3")
D("WWD4", 12, "Turnip wrote occlusion-query availability before the accumulated result landed ('WFI/WFM/WAIT_FOR_MEM_WRITES don't wait for that write'); `62c89fff00a` and `98d1136247d` fixed the ordering, landed on Mesa main 26 Nov 2026, in no release or staging branch at d6cc2dc.", "[doc]",
  f"src: {M} git show 62c89fff00a; both committed 2026-11-26; neither on origin/staging/26.3")
D("WWD5", 12, "ir3's constant-folding pass could fold a conversion with the wrong signedness when two uses of one value differed (`175382d00f4` 'ir3/cf: check each use against the original opcode', landed 26 Nov 2026): a wrong-value fault; picked onto the 26.3 staging branch, in no release at Mesa d6cc2dc.", "[doc]",
  f"src: {M} 175382d00f4 committed 2026-11-26; on origin/staging/26.3 as 02331500d5. The staged 'main only' corrected")
D("WWD6", 12, "Turnip did not apply `CP_CCHE_INVALIDATE` at the right point, because the packet 'is just a plain register write underneath' and needs a wait-for-idle first; `c2e78f1b225` landed 29 Apr 2026, in 26.2, and was backported to 26.1.3 (18 Jun).", "[doc]",
  f"src: {M} c2e78f1b22 committed 2026-04-29, first in 26.2; in mesa-26.1.3 as 6f24da74e1")
D("WWD7", 12, "Turnip read the border colour back from an A8xx sampler descriptor from the wrong field; `ea8de0742bc` 'tu/a8xx: Fix reading border_color from sampler memory' landed 13 May 2026, in 26.2, and was backported to 26.1.3 (18 Jun).", "[doc]",
  f"src: {M} ea8de0742b committed 2026-05-13, first in 26.2; in mesa-26.1.3 as 9d6d07a7fe. Field names report only")
D("WWD8", 12, "A8xx buffer descriptors wrapped element counts at 2^30, so loads beyond 1 GiB from an 8-bit SSBO descriptor returned 0 and a 2 GiB SSBO 'as vkd3d-proton creates for the Unreal Engine 5.5+ Nanite reserved streaming pool' read as 0 elements; `5b2db4b8e3e` (landed 4 Nov 2026) was picked into 26.3.0 and 26.2.7.", "[doc]",
  f"src: {M} git show 5b2db4b8e3e; in mesa-26.3.0 (25248e6de6) and mesa-26.2.7 (2d2b3a986e). The fix D12.10 names")
D("WXD1", 12, "An Android-platform Turnip build exports a single symbol, `HMI` (`src/vulkan/vulkan-android.sym`, Mesa d6cc2dc): it is a HAL module for Android's Vulkan loader, not a Khronos ICD; on a phone it opens `/dev/kgsl-3d0` and runs Turnip's KGSL back end.", "[doc]",
  f"src: {M} src/vulkan/vulkan-android.sym; tu_knl.cc line 390 ('Found compatible device')")
D("WXD2", 12, "Mesa's Android build options at d6cc2dc (`meson.options`): `platform-sdk-version` defaults to 35 and becomes `ANDROID_API_LEVEL`; `android-strict` defaults to true (it defines `ANDROID_STRICT`); `-Dandroid-stub=true` links against stub Android libraries; `-Dfreedreno-kmds=kgsl` builds the KGSL back end.", "[doc]",
  f"src: {M} meson.options lines 32-43, 608-612; meson.build lines 1144-1146. The staged 'leaves out the IMapper 4/5 gralloc back end' not checked: left out")
D("WXD3", 12, "Mesa's Android CI build job (`debian-android`, d6cc2dc) uses NDK r29 at SDK 35 with `freedreno-kmds=msm,virtio`: the KGSL back end is not built in it.", "[doc]",
  f"src: {M} .gitlab-ci/build/gitlab-ci.yml debian-android (freedreno-kmds=msm,virtio); .gitlab-ci/container/debian/gitlab-ci.yml lines 178-179 (r29, SDK 35)")
D("WXD4", 12, "With `android-strict` on (the default), Mesa filters device extensions by an Android allow list (`ALLOWED_ANDROID_VERSION`, `src/vulkan/util/vk_extensions.py`): `VK_KHR_maintenance5`, `VK_KHR_maintenance6` and `VK_KHR_load_store_op_none` are allowed only from API level 35, so a package built at `platform-sdk-version` 34 or lower hides them and `vk_device_init()` refuses them with `VK_ERROR_EXTENSION_NOT_PRESENT`.", "[doc]",
  f"src: {M} vk_extensions.py lines 111-115, 357-359; vk_extensions_gen.py ANDROID_STRICT tables; vk_device.c lines 201-205; vk_physical_device.c line 97")
D("WXD5", 12, "An Android-only Turnip build has no `VK_KHR_swapchain` of its own (`TU_USE_WSI_PLATFORM` in `tu_wsi.h` is defined only for Wayland, XCB, Xlib or display): Android's loader builds the swapchain on `VK_ANDROID_native_buffer`, which Turnip offers whenever a gralloc back end exists (`has_gralloc`).", "[doc]",
  f"src: {M} tu_wsi.h lines 14-20; tu_device.cc lines 213, 309-310, 425. The staged 'fallback gralloc always succeeds' left out (report only)")
D("WXD6", 12, "GameNative's container for the 2 Dec 2026 DirectX 12 probe set `vk_xwayland_wait_ready=false`, `WRAPPER_VK_VERSION=1.3.284` and other `WRAPPER_` variables, and an Android Turnip has no X11 swapchain of its own (WXD5): so the game most likely presents through a swapchain from GameNative's wrapper layer above Turnip, not Turnip's own.", "[F7] (the probe's environment); [inferred] (which layer presents)",
  "repo: kit/wine/results/2026-12-02-d3d12-probe-1.txt lines 17-33; the inference unchanged")
D("WXD7", 12, "When libadrenotools cannot load the custom driver it falls back to the system driver and logs under the tag `hook_impl`: 'hook_android_dlopen_ext: hook failed: failed to load custom driver: %s!' (libadrenotools `8fae8ce`, src/hook/hook_impl.cpp line 131); its header says the driver directory must not be on shared storage.", "[doc]",
  "src: libadrenotools clone 8fae8ce (10 Sep 2024): src/hook/hook_impl.cpp lines 15, 39-40, 128-132; include/adrenotools/driver.h line 25")
D("WXD8", 12, "On Android, Mesa's drirc is compiled in (`use_xmlconfig` is refused for Android, so the built-in confs are read): no conf file on the phone is read. Rules match `VkApplicationInfo`, and DXVK passes the `.exe` name and the engine 'DXVK', so per-game Turnip rules can apply under Wine.", "[doc]",
  f"src: {M} meson.build lines 1962-1963 (xmlconfig requires not Android); xmlconfig.c parseStaticConfig; the DXVK part report only")
D("WXD9", 12, "Mesa's disk cache lives in `MESA_SHADER_CACHE_DIR`, else `XDG_CACHE_HOME`, else `$HOME/.cache`, plus its own subfolder (`disk_cache_generate_cache_dir()`), and on Android it is off unless `MESA_SHADER_CACHE_DISABLE=false` (or the property `mesa.shader.cache.disable`) turns it on; under GameNative it follows the `HOME` the game is given, a place unrecorded on the phone.", "[doc]",
  f"src: {M} src/util/disk_cache_os.c lines 985-1025, 1080-1110")
D("WXD10", 12, "Upstream Turnip reports `deviceID` as the chip id (`props->deviceID = pdevice->dev_id.chip_id`) and vendor 0x5143 unless drirc forces another (`tu_device.cc` lines 1335-1337, Mesa d6cc2dc), so 0x44050001 on a KGSL A830; DXVK's DXGI copies Vulkan's `deviceID` into `DXGI_ADAPTER_DESC::DeviceId` unchanged unless `dxgi.customDeviceId` is set (2.4.1 and 3.2), and the probe prints it with `%04x`. The probe's device 0x0001 is the low 16 bits of 0x44050001, so it was set below DXGI's copy (the Turnip build or GameNative's wrapper) or by a DXVK option.", "[doc]; [F7] (the probe's 0x0001); [inferred] (where it was set)",
  "src: mesa pin tu_device.cc lines 1335-1337; dxvk clone v2.4.1 and v3.2 src/dxgi/dxgi_adapter.cpp (DeviceId copied; customDeviceId); repo: kit/wine/tools/d3d12probe/f7d3d12probe.c line 466; kit/wine/results/2026-12-02-d3d12-probe-1.txt line 37. The staged 'the id and the name were changed' narrowed: V30's name is its own naming (D12.18)")
D("WXD11", 12, "whitebelyash's `mesa-tu8` repository now only points to `mesa-unified` branch `turnip/gen8`; the package builder's README says A8xx support 'is fine except gralloc', every release says 'Please don't report issues to Mesa', and its notes list fork-only changes (`TU_DEBUG=deck_emu`, a draft timeline-sync merge request applied from v27, concurrent binning disabled from v26). Its release names ('Mainline Turnip v30', 29 Jul 2026) are not StevenMXZ's 'Turnip Gen8 V30'.", "[doc]",
  "report only: expert/mesa/15, section 10 (web pages it quotes)")
D("WXD12", 12, "whitebelyash's builder script builds with NDK r29, `-Dbuildtype=release`, `-Dandroid-stub=true`, `-Dfreedreno-kmds=kgsl`, `-Dplatform-sdk-version` given twice (34, then 36) and `android-strict` left on, and writes a `meta.json` with `\"minApi\": 28`.", "[doc]",
  "report only: expert/mesa/15, section 10")
D("WXD13", 12, "Turnip's KGSL back end silently dropped `KGSL_MEMFLAGS_FORCE_32BIT` (bit 32 in a 32-bit flags field), so the firmware rollover workaround never applied on KGSL, until `df911094d36` (landed 12 Nov 2026, main only at Mesa d6cc2dc).", "[doc]",
  f"src: {M} git show df911094d36 (committed 2026-11-12); not in mesa-26.3.1 or origin/staging/26.3. The staged second sentence (the adapter name is no proof) is advice and goes to WXL2")
D("WXD14", 12, "Turnip logs 'Found compatible device '/dev/kgsl-3d0'.' at info level when it starts on KGSL (`tu_knl.cc` line 390, Mesa d6cc2dc); with logcat filtered to Turnip's, Mesa's and libadrenotools' `hook_impl` tags, that line and libadrenotools' fall-back message tell which driver an app loaded.", "[doc]",
  f"src: {M} tu_knl.cc lines 390, 513; libadrenotools 8fae8ce hook_impl.cpp line 131; the log tags and debug.mesa.log.level report only")
D("WXD16", 12, "On KGSL, Turnip's timeline semaphores are emulated in Mesa's Vulkan runtime (`vk_sync_timeline` over KGSL's own syncs, `tu_knl_kgsl.cc`), not in the kernel.", "[doc]",
  f"src: {M} tu_knl_kgsl.cc line 2190. The staged 'always submits through the deferred path' not confirmed (the runtime picks the mode) and left out")
D("WXD17", 12, "Turnip's device-local heap is Mesa's heuristic share of total RAM: 25 % up to 1 GiB, 50 % up to 4 GiB, 75 % above (`os_gpu_heap_size_calculate()`, `src/util/os_misc.h`), capped by the GPU's address space (`tu_get_system_heap_size()`); 75 % of this phone's 15,103 MiB is the probe's 11,327 MB.", "[doc]; [F7] (the phone's 15,103 MiB and the probe's 11,327 MB)",
  f"src: {M} src/util/os_misc.h lines 170-188; tu_device.cc lines 2160-2171; repo: probe file line 37",
  marks=[{"id": "D12.56", "how": "refined", "note": "the 11,327 MB heap is Mesa's 75 % heuristic of 15,103 MiB, read at the source"}])
D("WXD18", 12, "Turnip's heap share can be overridden with the drirc option `heap_memory_percent` (0.0 to 1.0, 0 = the heuristic), added on 1 Jun 2026 (`aa09887c54`, 26.2); a Turnip built before it, such as V30 (Mesa main of 25 Apr 2026), lacks it.", "[doc]; [inferred] (V30, by date)",
  f"src: {M} aa09887c54 committed 2026-06-01; driconf.h line 512; tu_device.cc line 2163")
D("XPD1", 15, "The kit's DirectX 12 probe prints its summary 'Shader model' line from pass 1, where GameNative's `VKD3D_SHADER_MODEL=6_0` is in force: the 2 Dec 2026 file reads 'shader model 6.0' in pass 1 (line 50), 'shader model 6.6' in pass 2 (line 66) and 'Shader model 6.0' in its summary (line 82); the probe's README says so in its reading table.", "[F7]",
  "repo: kit/wine/results/2026-12-02-d3d12-probe-1.txt lines 50, 66, 82; kit/wine/tools/d3d12probe/README.md line 36 (the reading table)",
  marks=[{"id": "D15.34", "how": "refined", "note": "the summary's 'Shader model' line is pass 1's, under the override: read pass 2"}])
D("XPD2", 15, "The f7d3d12probe summary lines that name what a claimed 12_0 is missing compare device creates that VKD3D-Proton answers with ok (its per-adapter singleton), so they print nothing even when the GPU reaches only 11_x; the sign of 11_x is pass 2's 'highest feature level' line.", "[doc]",
  "repo: kit/wine/tools/d3d12probe/README.md lines 10-11 and 36")
D("XPD3", 12, "Mesa's Android fallback for an option not set in the environment (`os_get_android_option`, src/util/os_misc.c, Mesa d6cc2dc) lowercases the name, turns '_' into '.', replaces 'MESA_' or prepends 'mesa.', then tries three prefixes in order: `debug.mesa.`, `vendor.mesa.`, `mesa.` (so `TU_DEBUG` is looked up as `debug.mesa.tu.debug`, then `vendor.mesa.tu.debug`, then `mesa.tu.debug`).", "[doc]",
  f"src: {M} src/util/os_misc.c lines 160-180 (comment and code)")
D("XPD4", 12, "Upstream Turnip's 'tu: Disable concurrent binning by default due to perf regressions' is in Mesa 26.2.0 (5 Aug 2026) and was backported to 26.1.3 (18 Jun 2026); Mesa 26.0.0 carried 'tu/a7xx: Support concurrent binning'.", "[doc]",
  f"src: {M} docs/relnotes/26.1.3.rst line 82, 26.2.0.rst line 1308, 26.0.0.rst line 788; mesa-26.1.3 tag dated 2026-06-18")
D("XPD5", 12, "Mesa 26.1.0 lists 'tu: Disable features using performance counter for KGSL' (`18437c7a65`, landed 9 Apr 2026): on KGSL, which routes counter reads through its own uAPI, Turnip turns off `VK_KHR_performance_query` and the autotuner's preempt-optimize flag.", "[doc]",
  f"src: {M} docs/relnotes/26.1.0.rst line 1019; git show 18437c7a65 (diff and message). The staged 'which autotune parts it covers was not read' answered: preempt_optimize")
D("XPD6", 12, "WinNative's WN-Turnip '-b' (Balanced) builds keep 'Standard KGSL power management'; only the '-p' builds force `KGSL_PROP_PWR_CONSTRAINT = PWR_MAX` at queue creation and re-assert it every 1,000 submissions.", "[doc]",
  "report only: research/adreno-830/notes/custom-drivers.md, 'Summary'")
D("XPD7", 12, "Turnip's runtime flags, the ones `TU_DEBUG_FILE` can change while an app runs, are a fixed subset (`tu_runtime_debug_flags`, src/freedreno/vulkan/tu_util.cc, Mesa d6cc2dc): nir, nobin, sysmem, gmem, forcebin, layout, nolrz, nolrzfc, perf, flushall, syncdraw, rast_order, unaligned_store, log_skip_gmem_ops, 3d_load, fdm, no concurrent resolves, no concurrent unresolves and no bin merging; every other flag (noubwc, nocb, forcecb and startup among them) takes effect only at start.", "[doc]",
  f"src: {M} tu_util.cc lines 69-76",
  marks=[{"id": "D12.42", "how": "refined", "note": "the runtime subset of TU_DEBUG, the three property prefixes and the TU_AUTOTUNE_ALGO values, read at the source"}])
D("XPD8", 12, "Upstream Turnip's `TU_AUTOTUNE_ALGO` accepts bandwidth (the default), profiled, profiled_imm, prefer_sysmem and prefer_gmem; an unknown value logs 'Unknown TU_AUTOTUNE_ALGO ... using default'. The environment variable is read first and the drirc value (prefer_sysmem for DXVK and vkd3d) only when it is unset (tu_autotune.cc, Mesa d6cc2dc).", "[doc]",
  f"src: {M} tu_autotune.cc lines 96-104, 268-300")
D("XPD9", 12, "`TU_AUTOTUNE_FLAGS` takes big_gmem, tune_small and preempt_optimize; unsupported flags are logged and dropped (tu_autotune.cc, Mesa d6cc2dc), and on KGSL preempt_optimize is unsupported (XPD5).", "[doc]",
  f"src: {M} tu_autotune.cc lines 303-322; 18437c7a65. The staged quote of Mesa's notes not re-read and left out")
D("XPD10", 12, "`TU_GMEM` overrides the tile-memory size Turnip takes from KGSL (`device->gmem_size = debug_get_num_option(\"TU_GMEM\", info.gmem_sizebytes)`, tu_knl_kgsl.cc line 2180, Mesa d6cc2dc); the A830's is 12 MiB. A debug switch only.", "[doc]",
  f"src: {M} tu_knl_kgsl.cc line 2180; freedreno_devices.py A830 entry (gmem_size 12 MiB)")
D("XPD11", 16, "Mesa's `MESA_SHADER_CACHE_MAX_SIZE` reads a number with an optional K or M suffix; a bare number, G or any other suffix counts as gibibytes, and unset or 0 gives 1 GiB (src/util/disk_cache.c lines 244-290, Mesa d6cc2dc). GameNative's `512MB` is 512 MiB; a typed `512` would be 512 GiB.", "[doc]",
  f"src: {M} disk_cache.c lines 258-288; GameNative clone 7230fa92a uses MESA_SHADER_CACHE_MAX_SIZE=512MB in its known configs",
  marks=[{"id": "D16.16", "how": "refined", "note": "the 512 MB holds only with its suffix: a bare number counts as GiB"}])
D("XPD12", 12, "Weab-chan's Turnip builds do not know the A8xx: their newest (12 Oct 2025) predates Turnip's gen 8 support, so the custom-drivers note puts them on its do-not-pick list beside the One UI and '-p' builds.", "[doc]",
  "report only: research/adreno-830/notes/custom-drivers.md, GameNative section")
D("XPD14", 12, "K11MCH1's release feed carries the `FD_DEV_FEATURES = enable_tp_ubwc_flag_hint=1` 'ONE UI bug' notes from rc04 (22 Nov 2025) to rc08 (8 Jan 2026).", "[doc]",
  "report only: research/adreno-830/notes/custom-drivers.md, 'Contradictions with the repository'")
D("XPD15", 17, "In the public GameNative/mesa wrapper source, automatic BCn mode (GameNative's default) turns BCn texture emulation off for Turnip always, and for Qualcomm's driver from 512.530 when the driver has native BC; nothing in that source reads `WRAPPER_BCN_GPU`, which the Transcoder setting writes. Whether the phone's wrapper is that code is open (L12.22).", "[doc]",
  "report only: research/adreno-830/notes/translation-layers.md, 'Summary' (no local clone of the wrapper)")
D("XPD17", 15, "VKD3D-Proton writes its pipeline cache as `vkd3d-proton.cache` in the game's working directory unless `VKD3D_SHADER_CACHE_PATH` is set, and GameNative sets no such path.", "[doc]",
  "src: vkd3d-proton clone 16ff748b (4 Dec) libs/vkd3d/cache.c lines 3230-3275; GameNative clone 7230fa92a: VKD3D_SHADER_CACHE_PATH only in test data. The staged 'no source found for Qualcomm's own pipeline cache' left out")
D("XPD18", 12, "StevenMXZ's `Turnip_v27.0.0-R1.zip` says in its meta.json '27.0.0-1 for a6xx/a7xx'; the same release's `Turnip_Gen8_V38.zip` says '27.0.0-1 for a8xx'; both libraries carry 'Mesa 27.0.0-devel (git-f28352d117)' and differ in size (13,487,456 against 13,489,168 bytes); R1 lacks the gen8 branch's extras (`deck_emu`).", "[doc]",
  "report only: research/adreno-830/notes/verification/custom-drivers.verify.md, section 1")
D("XPD19", 12, "MrPurple666's T30 states 'Unified: A6XX, A7XX, A8XX' and its library names the 810, 812, 825, 829, 830 and 840; StevenMXZ's Rutabaga-26.10.10 states 'compatible with a6xx / a7xx / a8xx (and with 8Gen6 support)' and names the 810, 829, 830, 840 and 850. In GameNative both are in Graphics Driver Version only, not in Driver Manager.", "[doc]",
  "report only: research/adreno-830/notes/verification/custom-drivers.verify.md, section 1")
D("XPD20", 12, "In Android 16's SELinux policy as read in LineageOS `android_system_sepolicy` lineage-23.0: `debug.` properties are `debug_prop`, the shell may set them without a debug-build condition (`shell.te` line 169), every domain, apps included, may read them (`domain.te` line 485), and only init and vendor_init may set `vendor_default_prop` (line 802). Samsung's own additions were not read.", "[doc]",
  "report only: research/adreno-830/notes/verification/custom-drivers.verify.md, section 3")
D("XPD21", 12, "V30's and R1's machine code holds Mesa's option lookup: `getenv` first, then the property key with the 'debug.' prefix, V30 also 'vendor.'; V38, T30 and Rutabaga were not disassembled. A property set over adb is gone after a reboot and must be set before the app makes its first Vulkan instance.", "[doc]",
  "report only: research/adreno-830/notes/verification/custom-drivers.verify.md, section 3")
D("XPD22", 12, "The meta.json of GameNative's Turnip Gen8 V30 (StevenMXZ, 1 May 2026, from whitebelyash/mesa-tu8 `d185f62a24`) gives Vulkan 1.4.348.", "[doc]",
  "report only: custom-drivers.verify.md, 'Corrected statements for the final report'; the build date, Mesa 26.2.0-devel and base already in D12.19, D12.60 and D17.6, so only the meta.json version is folded")
D("XPD23", 17, "`MESA_VK_VERSION_OVERRIDE` does nothing in Turnip: its reader `vk_get_version_override()` (src/vulkan/util/vk_util.c line 56, Mesa d6cc2dc) is called by other drivers (Asahi, PowerVR, PanVK, Venus, KosmicKrisp), never by Turnip. `MESA_NO_ERROR` is for OpenGL only; GameNative sets it to 1 itself (`XServerScreen.kt`), which is why the probe lists it.", "[doc]",
  f"src: {M} grep vk_get_version_override (callers in asahi, imagination, panfrost, virtio, kosmickrisp; none in freedreno); GameNative clone 7230fa92a XServerScreen.kt line 4594. The staged 'has no caller in Mesa main' is wrong and corrected; 'none of the five packages holds the name' left out (report only)")
D("XPD24", 12, "Mesa 26.3.1 (18 Nov 2026) has no A8xx line; its Turnip and Android lines are 'tu: Lower terminate to demote in fragment shaders', 'tu: Advertise VK_KHR_shader_maximal_reconvergence', 'tu: Disable LRZ for imported depth images', the revert of 'tu: Reject VK_FORMAT_S8_UINT AHB import', 'vulkan/android: Force linear for depth AHBs when compression disabled' and three autotune fixes.", "[doc]",
  f"src: {M} docs/relnotes/26.3.1.rst lines 158-160, 414-419; 26.3-branchpoint..mesa-26.3.1 log")
D("XPD25", 12, "Upstream Turnip reads the UBWC version from KGSL (`KGSL_PROP_UBWC_MODE`) and sets the same layout for 4.0, 5.0 and 6.0 (bank swizzle levels 0x6, 8-channel macrotiles); 1.0 to 3.0 get 4-channel macrotiles, and any other value fails device creation with 'unknown UBWC version 0x%x' (tu_knl_kgsl.cc, Mesa d6cc2dc).", "[doc]",
  f"src: {M} tu_knl_kgsl.cc lines 2157, 2238-2261")
D("XPD28", 12, "R1's GPU name table has 62 entries, 'Adreno (TM) 830' and 'Adreno (TM) 830v1' among them; V38's has 64, adding 'Adreno (TM) 812' and 'Adreno (TM) 825'. StevenMXZ first merged A6xx, A7xx and A8xx into one driver in R3 (tag v40, 23 Nov 2026).", "[doc]",
  "report only: research/adreno-830/notes/verification/translation-layers.verify.md, section 1")
D("YKD1", 17, "GameNative adds `FD_DEV_FEATURES=enable_tp_ubwc_flag_hint=1` by itself only on Samsung phones with an Adreno 740 (when the container has no FD_DEV_FEATURES); a known config that carries the hint keeps it on any Samsung phone, the Fold 7 included, and has it stripped on other brands.", "[doc]",
  "src: GameNative clone 7230fa92a (5 Dec 2026) ContainerUtils.kt lines 1404-1409, BestConfigService.kt lines 1068-1076")
D("YVD1", 12, "Mesa main (d6cc2dc, 3 Dec 2026), `src/freedreno/common/freedreno_devices.py`: one entry serves the Adreno 830 (chip IDs 0xffff44050000, 0xffff44050001 and, under KGSL, 0x44050001) and the 831 (0x44050100): A8XX with `a8xx_vpc_cache_lg`, 12 MiB GMEM, 6 CCUs, 3 slices, tile alignment 96x32, 32 KiB compute shared memory, wave granularity 2.", "[doc]",
  f"src: {M} freedreno_devices.py lines 1569-1588")
D("YVD7", 12, "Mesa #16161 (AYN Odin 3, Linux, Mesa 26.2.0 and main): a translated Xbox 360 shader (rexglue) failed with 'Unhandled ALU op: fmadz' and left a black screen; fixed in main by !46588 (`3fb7bed416` 'ir3: run late algebraic to a fixed point', landed 25 Nov 2026), picked onto the 26.3 staging branch, in no release on 3 Dec.", "[8E] (AYN Odin 3); [doc] (the fix)",
  f"src: {M} 3fb7bed416 committed 2026-11-25; on origin/staging/26.3 as 680fc63f05; the issue report only")
D("YVD8", 12, "The A830's two-typo VPC position-cache bug came from main's gen8 VPC GMEM cache rework (`d600762233`, authored 12 Nov, landed 19 Nov 2026); the fix is `901c006e67` (landed 20 Nov, 'fix A8XX VPC position cache size typos'); Banners-Turnip reported one typo 'to hang every app on an Adreno 840'.", "[doc]; [report] (the hang, Adreno 840)",
  f"src: {M} d600762233 author date 2026-11-12, commit date 2026-11-19; 901c006e67 2026-11-20; neither on origin/staging/26.3. The staged '12 Nov' is the author date: landing corrected to 19 Nov")
D("YVD10", 12, "Open A830 issues in Mesa's tracker on 3 Dec 2026: #16970, Detroit: Become Human runs out of memory compiling shaders (AYANEO Pocket FIT Elite, Android 16 KGSL, Turnip 27.0-devel, `TU_DEBUG=sysmem`; 22 Nov); #16686, RPCS3's shader-interpreter pipelines hang the GPU with a CP translation fault (AYN Odin 3, Linux msm, 26.2.0; 24 Oct); #15853, Unleashed Recompiled vertex 'explosions' on the internal display only (AYN Odin 3, ROCKNIX, 26.1.2; 11 Jul).", "[8E] (AYANEO Pocket FIT Elite, AYN Odin 3)",
  "report only: research/turnip-adreno830/05, section 1")
D("YVD11", 12, "Open on the Adreno 840 (A8xx gen 2), possibly shared with the A830: #16460, a GPU hang with DirectX 12 games under Winlator; #16832, DOOM Eternal slower with shader preambles; #17096 (2 Dec 2026), a GPU fault in Jusant without `nopreamble`.", "[other] (Adreno 840)",
  "report only: research/turnip-adreno830/05, section 1")
D("YVD12", 12, "Community trackers: Banana Native #34, '[Adreno 830] Ocarina of Time: preparation issues, missing graphics, low FPS and crashes (Turnip Gen8 V39)', closed 9 Nov 2026 by a pull request; MrPurple666 #31 traces BotW shrine corruption on A750 and A830 to Turnip's occlusion-query and Z-mode interaction, only with occlusion queries active.", "[doc] (Banana Native #34); [report] (MrPurple666 #31)",
  "report only: research/turnip-adreno830/05, section 1")
D("YVD15", 12, "A runtime flag that is also set in `TU_DEBUG` stays on for the whole run: Turnip warns 'Any runtime options ... set in TU_DEBUG cannot be changed at runtime' and ORs the start-up `TU_DEBUG` into every re-read of `TU_DEBUG_FILE` (tu_util.cc, Mesa d6cc2dc).", "[doc]",
  f"src: {M} tu_util.cc lines 102-114, 144-148. The flag list is folded as XPD7")
D("ZLD3", 12, "Turnip's `TU_DEBUG=computeroundrobin` came with `3dc789215d` (landed 5 Jun 2026, 26.2); it sets the shader compiler's `compute_round_robin` option and is not a runtime flag, so it acts only from start.", "[doc]",
  f"src: {M} 3dc789215d committed 2026-06-05, first in 26.2; tu_device.cc line 109; tu_util.cc lines 58, 69-76. The staged belongs-to's 'like nolrz' is wrong: nolrz is a runtime flag")
D("ZLD4", 12, "Turnip advertises `VK_EXT_image_compression_control` and its swapchain twin from `40f9c3bdb0` (landed 12 Aug 2026, 26.3): an app can see whether an image is UBWC-compressed and switch it off.", "[doc]",
  f"src: {M} 40f9c3bdb0 committed 2026-08-12, first in 26.3; tu_device.cc lines 361, 363")
D("ZLD5", 12, "Mesa 26.2 also brought Turnip deferred image creation and shared images for Android buffers, gen8 performance counters and a compute round-robin hardware workaround; 26.3 brought Vulkan 1.3 and multiview on every a6xx and a subgroup size taken from the hardware's thread size.", "[doc]",
  "report only: research/vulkan/06-drivers-2026.md, section 1; 82b868960e0 (Vulkan 1.3 and multiview on all a6xx, 26.3) seen at the mesa pin")

# ---------------- logic ----------------
L("WUL1", 12, "WUD10, D12.55, L12.23, D12.28, D12.29, D12.60",
  "Under GameNative on this phone, V30 (Mesa main of 25 Apr 2026), V38 and V39 (bases of 19 Oct and 7 Nov) cannot offer present timing on KGSL, as they predate the KGSL timestamp read of 11 Nov 2026; R3 (base 23 Nov) and a Banners-AIO of 24 Nov or later are builds of main after it and are unread for it. Any of them could use it only on Android 17 (D12.55), so L12.23's 'present timing gives nothing now' holds for a firmer reason.",
  "follows from WUD10 and the build dates of D12.28, D12.29, D12.60; the staged 'no Turnip in link 12 offers present timing' contradicted its own 'R3 and AIO unread' and was narrowed")
L("WUL2", 12, "WUD21, D12.61, O12.2",
  "Under DXVK and VKD3D-Proton Turnip prefers direct (sysmem) rendering unless GMEM is clearly better, so a driver A/B compares mostly sysmem passes: a difference in the tiled (GMEM) path between V30 and a current Turnip shows only where the autotuner still picks GMEM, or under TU_DEBUG=gmem.",
  "follows from WUD21 and D12.61; the staged LRZ part dropped: Turnip runs LRZ in sysmem passes too (tu_lrz_sysmem_begin, tu_cmd_buffer.cc, mesa pin), so the LRZ arm of O12.2 is not reduced to GMEM passes")
L("WUL3", 12, "WUD4, O12.2, D18.32",
  "Each driver arm's first session compiles every pipeline afresh (the cache UUID includes the build id), so the first run on V30, AIO or R3 measures compiles, not play; O12.2's rule to count each arm's second run is required by the source.",
  "follows from WUD4")
L("WVL1", 12, "WVD3, WVD4, D12.60, D8.27, L12.4",
  "V30 (Mesa main of 25 Apr 2026) most likely reports the old 128 MiB storage-buffer range for the A830 and has no SSBO-emulation option: a DirectX 12 game on it that binds larger storage buffers may lose geometry silently, as DOOM Eternal's enemies do without the option, and no switch helps. A Turnip built after 10 Jun 2026 (AIO, R3) reports 2 GiB. The probe's 12_0 pass does not test this.",
  "follows from WVD3, WVD4 and D12.60's base date; rests on WVD3 for the 128 MiB instead of the staged WSD32 (another slice); V30's own limit unread")
L("WWL1", 12, "WWD3, WWD4, D12.11, L12.6",
  "For a DXVK or VKD3D-Proton game, only a Turnip built from Mesa main of 2 Dec 2026 or later has both the empty-fragment-shader c0 fix and the occlusion-query ordering; a Banners-AIO of 24 Nov has the A830 private-memory fix (D12.11) but, by date, neither.",
  "follows from WWD3, WWD4 (landing dates) and D12.11; the staged parts resting on WSD7 and WSD8 (another slice) and on WWD5 (picked for 26.3.2) left out")
L("WWL2", 12, "WWD6, WWD7, WVD3, D12.60, O12.2",
  "V30 (Mesa main of 25 Apr 2026) lacks, by date, fixes that landed between late April and June 2026 (CCHE invalidation 29 Apr, A8xx border colour 13 May, real A8xx buffer limits 10 Jun) unless its fork picked them: a picture fault seen only on V30 in GTA V points first at the driver's age, and the A/B against a current Turnip (O12.2) is the test.",
  "follows from the landing dates of WWD6, WWD7, WVD3 against D12.60; WVD3 replaces the staged WSD32")
L("WXL1", 12, "WXD4, D14.2, O12.1",
  "A Turnip package built at platform-sdk-version 34 or lower with android-strict on hides maintenance5, maintenance6 and load-store-op-none, which DXVK's gate requires in current releases (maintenance5 since 2.7, D14.2): such a zip cannot run those DXVK versions. So a probe of each imported zip (O12.1) should also read its extension list, not only VKD3D-Proton's feature level, and the Legacy launcher run on V30 is no evidence for AIO or R3.",
  "follows from WXD4 and D14.2; checked in the dxvk clone: maintenance5 required from v2.7, maintenance6 and load-store-op-none from v3.0; DXVK 2.4.1, GameNative's default, needs none of the three (optional maintenance5), so the staged 'cannot run any DXVK game' narrowed. Assumes the wrapper does not re-add filtered extensions (WXO2)")
L("WXL2", 12, "WXD7, WXD14, B12.2, O12.2",
  "A failed custom-driver load falls back to the system driver with only a log line, so each A/B arm needs a check that the intended driver ran: the probe's adapter line plus the hook_impl and Turnip lines in logcat, or the driver ID, not the adapter name alone.",
  "follows from WXD7 and WXD14")
L("XPL1", 12, "XPD18, XPD28, L12.9, L12.10, O12.2",
  "Turnip v27.0.0-R1 is out of GTA V's driver order: it is the A6xx/A7xx package of V38's release, so V30 or V38 against R1 compares two builds, not LRZ on and off; it joins L12.9's builds not for this phone unless its maker states an A830 test. The LRZ arm stays O12.2's B2.",
  "follows from XPD18 and XPD28")
L("XPL2", 12, "XPD3, XPD20, XPD21, D12.42",
  "Without root, only the debug.mesa. form of a Turnip switch can be set from adb (vendor.mesa. needs init; Mesa tries debug. first anyway): adb shell setprop debug.mesa.tu.debug ..., set before the app starts and gone after a reboot, reaching only apps that leave TU_DEBUG unset, never GameNative.",
  "follows from XPD3, XPD20 and XPD21 (Samsung's own policy additions unread)")
L("XPL3", 12, "WXD10, D11.47, L11.26, L12.22",
  "Upstream Turnip plus DXVK would show the chip ID (0x44050001 under KGSL) as the probe's device ID, so the probe's 0x0001 was set by something else in the chain: most likely the V30 fork or the wrapper package, or a DXVK customDeviceId option; a Vulkan read of the device ID outside Wine (O11.1) settles both the ID and the chip revision.",
  "follows from WXD10 (which holds XPD26's fact) and D11.47; DXVK option added as a possibility")
L("YVL1", 12, "YVD15, XPD7, D12.42, D12.59, O12.5, O12.2",
  "A TU_DEBUG_FILE LRZ comparison is impossible on any driver whose name holds 'gen8' in GameNative, because GameNative's TU_DEBUG already holds nolrz, a runtime flag Mesa then keeps on; there the file can only add switches (sysmem, gmem, flushall). An LRZ on/off test needs a driver named without 'gen8' (an imported AIO or R3 zip) or a rebuilt GameNative, which matches O12.5's 'a driver without forced nolrz'.",
  "follows from YVD15 and XPD7")

# ---------------- open items ----------------
O("WVO1", 12, "Whether GTA V Enhanced shows missing objects on V30 that a current Turnip draws.",
  "Read V30's maxStorageBufferRange first (vulkaninfo or the probe's Vulkan dump, as O12.1); after Enhanced starts (O9.4), compare the same scene on V30 and a Banners-AIO with screenshots, as O12.3.",
  "game running, cool start",
  "V30 reports 128 MiB (WVL1) [inferred]; whether GTA V Enhanced binds storage buffers larger than that is unknown: no basis.",
  "C12.3", "an open item from WVL1; WSO1 (another slice) replaced by reading the range directly")
O("WXO1", 12, "The platform-sdk-version and android-strict setting each Turnip zip was built with (V30, V38, AIO, R3).",
  "Read each project's build script or CI log; or list the device extensions under each driver (vulkaninfo or the probe's dump) and look for maintenance5 and 6.",
  "a desk read, or the phone with no game running",
  "No basis per zip; one builder passes 34 then 36 (WXD12). DXVK 2.4.1, GameNative's default, needs none of the three, so only a newer DXVK would fail [inferred].",
  "WXL1", "an open item from WXL1")
O("WXO2", 12, "Which layer gives the game its swapchain and present modes under GameNative's Wrapper, and whether that wrapper narrows or re-exposes Vulkan extensions and the device ID.",
  "Read GameNative's wrapper source for WRAPPER_VK_VERSION and the swapchain path.",
  "a desk read",
  "The wrapper presents, as an Android Turnip has no X11 swapchain (WXD6) [inferred]; the device ID change is unknown.",
  "WXD6, WXD10, WXL1", "an open item from WXD6 and WXD10")
O("XPO1", 12, "Where GameNative's Qualcomm driver entries v762, v805 and 8E-805.0 come from (no source names their device or build).",
  "Read their meta.json and the library's version string from GameNative's manifest entries, or ask GameNative's maintainers.",
  "a desk read; an allowed download host",
  "No basis.", "L12.19, S12.7", "an open item from report adreno-830's custom-drivers note")
O("YVO1", 12, "Whether the Turnip builds the phone may load carry the 25 Nov fmadz fix (3fb7bed416) and the 20 Nov VPC typo fix (901c006e67), build by build (V30, V38, AIO of 24 Nov or later, R3).",
  "Read each build's recorded Mesa base against 3fb7bed416 and 901c006e67 (git merge-base --is-ancestor in a Mesa clone).",
  "nothing but reading",
  "By date [inferred]: V30, V38 and V39 predate both the VPC rework and its fix; R3 (base 23 Nov) and an AIO of 24 Nov have the VPC fix but not the fmadz fix; only builds of 25 Nov or later have both.",
  "YVD7, YVD8", "an open item from YVD7 and YVD8; the expectation worked out from their landing dates")

# ---------------- held ----------------
held("WUD22", "D12.8", "src: mesa pin docs/relnotes/26.1.0.rst line 4776 and mesa-26.1.0 log (188d248654): 26.1.0 has no forced flushall, as D12.8 says; the pick detail adds nothing for the phone")
held("WVD1", "D12.7", "report only (Phoronix headline): Turnip gen8 merged for Mesa 26.0, as D12.7 holds; the Steam Frame item is out of scope")
held("WVL2", "L12.3", "the same step: fixes without a trailer reach a release only with Mesa 27.0 (L12.3, L12.21)")
held("XPD13", "WUD11", "the apiVersion rule is WUD11's (folded here); the outdated docs page adds nothing")
held("XPD26", "WXD10", "the same source facts (deviceID = chip id; DXVK copies it unless customDeviceId), folded as WXD10")
held("XPD27", "D15.6", "D15.6 holds the 40-bit constant and KGSL's 48-bit device; the 256 GiB window detail is report only and decides nothing")
held("YKD2", "D12.41", "src: mesa pin freedreno_devices.py lines 828, 841, 1192, 1338, 1569-1588 (A830 entry does not set the hint): D12.41's 'does nothing with Mesa's A830 profile' holds")
held("YVD9", "D12.67", "src: mesa pin 791d6d0faf and f6e1717e24 committed 24 Nov 2026: as D12.67 says")
held("YVD13", "D12.72", "src: mesa pin tu_device.cc lines 1737-1742; 2a1934e29b committed 30 Nov 2026 (!46694): as D12.18, D12.72 and D12.73 say")
held("YVD14", "O12.1", "the probe's must lines and V30 baseline are O12.1's and D8.27's")
held("YVD16", "D13.50", "the prerelease built on 3 Dec from f674209 (run on 645da3f cancelled) is D13.50 and D12.68")
held("ZLD1", "WUD7", "the release dates are WUD7's (folded here); depth_clamp_control in 26.1 decides nothing")

# ---------------- hold ----------------
hold("WUD3", "an inference the source does not carry: Mesa's runner pushes to /data/deqp, which itself needs root, and a shell binary could bring its own loader; whether dEQP can run a Turnip package on this unrooted phone is not shown")
hold("WUD17", "out of scope: a NIR API change that matters only to someone rebasing Turnip patches; the project builds no Turnip (B12.5)")
hold("WUD19", "out of scope: Mesa's AI-disclosure trailer rule; no Turnip patch is planned (B12.5)")
hold("WUD20", "out of scope and report only: who writes Turnip's KGSL code and review-trailer counts")
hold("WUO1", "decides nothing: present timing gives nothing on Android 16 (L12.23, WUL1), and VK_EXT_shader_subgroup_ballot is not shown to matter to DXVK or VKD3D-Proton; the probe's lanes (D12.56) already show V30's 128")
hold("WVD8", "out of scope: the naming change is for drm/msm's fuse-less id; under KGSL the name was always 'Adreno (TM) 830' (D12.18, D12.72)")
hold("WWD1", "out of scope: counts of Mesa fix trailers by hand classification, with no consequence for this phone beyond L12.8")
hold("WWD2", "out of scope and report only: a classification of Mesa fix classes")
hold("WWD9", "out of scope: further detail of Mesa's stable tooling beyond WVD2")
hold("WWD10", "report only and [inferred]: a reading of Mesa's fix counts; L12.8 already makes every import a first test")
hold("WXD15", "not a fact: the expert README's symptom table restates WXD4 and the TU_DEBUG parser as advice")
hold("XPD16", "out of scope: OpenGL games in GameNative (Zink, VirGL); none of the project's games uses that path")
hold("YVD2", "report only, 'as the track reads it', with no file or line named; the virtual buffers and preemption it adds feed no chain step")
hold("YVD3", "out of scope: the Termux and Linux-container route (lfdevs), used by none of the project's games")
hold("YVD4", "out of scope: an lfdevs Termux/X11 present-wait patch, absent from every adrenotools Turnip")
hold("YVD5", "out of scope: a Termux-X11 artefact report and PRoot benchmarks on a REDMI K80 Pro")
hold("YVD6", "out of scope: Eden and Winlator forks, apps the project does not use")
hold("ZLD2", "out of scope: Intel ANV's descriptor heaps on desktop; no effect on the phone (D12.54)")

# ---------------- edits ----------------
out.append({"edit": "L12.23", "column": "from", "old": "D12.54, D12.55", "new": "D12.54, D12.55, WUD10",
            "why": "D12.55 partly replaced by WUD10: on KGSL present timing needs e4415d24616 (11 Nov 2026); the step still holds"})

order = {"D": 0, "L": 1, "C": 2, "O": 3}
def key(d):
    if "edit" in d: return (9, 0)
    if d.get("action") == "fold": return (order[d["kind"]], 0)
    return (5, 0)
out_sorted = sorted(out, key=key)
with open('/tmp/claude-0/s/413540291416/scratchpad/fold/decisions/p2-17.jsonl', 'w') as f:
    for d in out_sorted:
        f.write(json.dumps(d, ensure_ascii=False) + "\n")
ids = [l.split('\t')[0] for l in open('/tmp/claude-0/s/413540291416/scratchpad/fold/lists/p2-17.tsv')]
done = [d.get("staged") for d in out if "staged" in d]
print("missing:", [i for i in ids if i not in done]); print("extra:", [i for i in done if i not in ids])
print("dups:", [i for i in set(done) if done.count(i) > 1])
from collections import Counter
print(Counter(d.get("action", "edit") for d in out))
