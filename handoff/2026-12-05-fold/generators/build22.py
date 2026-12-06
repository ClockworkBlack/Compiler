import json
R=json.load(open('/tmp/claude-0/s/413540291416/scratchpad/fold/p2-22-rows.json'))
def src(i):
    r=R[i]
    # data rows: ID, Data, Label, Checked, Source, Belongs
    if i.startswith('PD'): return r[3]
    return r[4]
P='src: dxvk@736e80bedeb4 '
out=[]
def fold(i,link,kind,cells,checked,marks=None):
    d={"staged":i,"action":"fold","link":link,"kind":kind,"cells":cells,"checked":checked}
    if marks: d["marks"]=marks
    out.append(d)
def D(i,link,fact,label,checked,marks=None):
    fold(i,link,"D",{"fact":fact,"label":label,"source":src(i)},checked,marks)
def held(i,same,checked): out.append({"staged":i,"action":"held","same_as":same,"checked":checked})
def hold(i,reason): out.append({"staged":i,"action":"hold","reason":reason})

# ---------------- data: folds ----------------
D("VED6",14,"DXVK's `DXVK_VERSION` comes from `git describe --dirty=+` at build time (`version.h.in`, `meson.build`), and the instance logs it at info level right after 'Game: <exe>', as 'DXVK: <version>' (`src/dxvk/dxvk_instance.cpp`; the same two lines in 2.4.1). So an info-level run names the DXVK build that ran, which D14.15 could only infer. Refines D14.32.","[doc]",
  P+"src/dxvk/dxvk_instance.cpp lines 26-27, version.h.in, meson.build line 219; v2.4.1 dxvk_instance.cpp lines 21-22. Twin: VPD7 (expert-dxvk-link14-12, list p2-24) states the same lines",
  [{"id":"D14.32","how":"refined","note":"the 'DXVK: <version>' line that names the build"}])
D("JMD1",14,"DXVK's 'Build: <target> <compiler> <version>' log line, printed at instance creation after 'Game:' and 'DXVK:' (`src/dxvk/dxvk_instance.cpp`), came with `8bca3646` ('Log build target and compiler used', 10 Nov 2024), first in v2.5 and not in v2.4.1. So a log of a DXVK built on 2.4.1, as GameNative's default 2.4.1-gplasync most likely is, names no build target (x86-64 or ARM64EC); 2.5 and later name it.","[doc]; [inferred] (that the gplasync build follows 2.4.1)",
  P+"git log 8bca3646 (10 Nov 2024), tag --contains: v2.5 first, not an ancestor of v2.4.1; v2.4.1 dxvk_instance.cpp has only 'Game:' and 'DXVK:'; pin lines 26-28")
D("VED10",14,"In DXVK's Windows builds (2.4.1 and the pin 736e80bedeb4) `ThreadPriority::Lowest` becomes Win32's `THREAD_PRIORITY_LOWEST` (`src/util/thread.cpp`); only native Linux builds map it to `SCHED_IDLE` (`src/util/thread.h`), and `dxvk::mutex` is an SRW lock, which the code notes Wine implements with futex. So the lowest priority of D14.18's compile workers is a Win32 request, and what Linux priority it becomes is Wine's choice. Refines D14.18.","[doc]; [inferred] (Wine's choice)",
  P+"src/util/thread.cpp line 48, src/util/thread.h lines 140, 370-372; v2.4.1 thread.cpp line 48 the same")
D("VED13",14,"`DXVK_LOG_LEVEL` takes six values: `trace`, `debug`, `info` (the default), `warn`, `error` and `none` (`Logger::getMinLogLevel()`, `src/util/log/log.cpp`, the same six in 2.4.1); each line starts with its level's prefix ('trace: ', 'debug: ', 'info:  ', 'warn:  ', 'err:   '). Refines D14.31, which leaves out `trace`.","[doc]",
  P+"src/util/log/log.cpp lines 53 (prefixes), 145-162 (six levels, Info returned by default); v2.4.1 log.cpp lines 120-125 the same six",
  [{"id":"D14.31","how":"refined","note":"`trace` is a sixth level"}])
D("VED15",14,"DXVK (2.4.1 and the pin 736e80bedeb4) reads its user configuration from the file `DXVK_CONFIG_FILE` names, else `dxvk.conf` in the working directory (logging 'Found config file: <path>'), then from `DXVK_CONFIG` ('Found config env:'), whose entries overwrite the file's (`Config::getUserConfig()`, `src/util/config/config.cpp`); built-in profiles match the executable path by case-insensitive extended regular expression, Steam Deck profiles first when `SteamDeck=1`, and log 'Found built-in config:'. So the dxvk.conf GameNative names through `DXVK_CONFIG_FILE` (D17.19) is read by DXVK, below DXVK_CONFIG.","[doc]",
  P+"src/util/config/config.cpp lines 1428-1433 (regex extended|icase), 1721 (SteamDeck), 1732, 1744-1787 (file, then env via setOption = insert_or_assign); v2.4.1 config.cpp lines 1448-1453 the same order",
  [{"id":"D17.19","how":"refined","note":"DXVK reads the file DXVK_CONFIG_FILE names, below DXVK_CONFIG"}])
D("VED17",14,"DXVK's issue forms (`.github/ISSUE_TEMPLATE`, pin 736e80bedeb4) disable blank issues and require ticking 'I have not copy-pasted an LLM-generated response into the description.'; the bug form asks for the GPU, driver, Wine version and DXVK version, an apitrace and a full Proton or Wine log. What the owner's report of B14.7 must carry.","[doc]",
  P+".github/ISSUE_TEMPLATE/config.yml line 1 (blank_issues_enabled: false), bug_report.yml lines 1-40, other.yml line 8")
D("VED18",14,"DXVK's CI workflows (`artifacts.yml`, `test-build-windows.yml`, pin 736e80bedeb4) run on every push and pull request (and by hand) and only build: no test step. A green run, and a CI artifact such as D14.42's, means the code compiled, not that it was tested.","[doc]",
  P+".github/workflows/artifacts.yml and test-build-windows.yml read whole: on [push, pull_request, workflow_dispatch]; package-release.sh / meson builds, no meson test or other test step")
D("VFD6",14,"At DXVK's pin (736e80bedeb4, `DxvkInstance`) `DXVK_DEBUG` takes `validation`, `markers`, `capture` or `hang`. `dxvk.enableDebugUtils = True` is tested before `hang`, so with it `DXVK_DEBUG=hang` gives plain capture without hang tracking; with `DXVK_DEBUG` unset, `ENABLE_VULKAN_RENDERDOC_CAPTURE=1` or any `MESA_VK_TRACE` turns capture on; with no debug mode `VK_EXT_debug_utils` is not enabled at all. For a hang run: `DXVK_DEBUG=hang` and no `dxvk.enableDebugUtils`.","[doc]",
  P+"src/dxvk/dxvk_instance.cpp lines 166-186. Staged text tightened: MESA_VK_TRACE only matters with DXVK_DEBUG unset",
  [{"id":"S14.6","how":"refined","note":"dxvk.enableDebugUtils turns hang mode into plain capture"}])
D("VFD7",14,"DXVK treats `VK_EXT_memory_budget` as passive: it uses it but never enables it (2.4.1's `DxvkExtMode::Passive`; at the pin `s_passiveExtensions`, `dxvk_device_info.cpp`), so the log's enabled-extension list never shows it. From 2.7 (`5a4d8921`) the device log's 'Memory:' block prints a 'Budget:' line under each heap when the driver supports the extension; 2.4.1's adapter log prints only each heap's size and flags and each memory type's property flags. So a 2.4.1-gplasync log cannot show whether Turnip's budget is live (L14.3); a 2.7 or later log can.","[doc]",
  P+"src/dxvk/dxvk_device_info.cpp lines 237-266 (Budget: line under extMemoryBudget), 665-686 (passive list); 5a4d8921 first in v2.7; v2.4.1 dxvk_extensions.h line 309 (Passive), dxvk_adapter.cpp logAdapterInfo lines 692-715 (no budget line). Staged text extended with the 2.4.1 log, read at the tag")
D("VFD10",14,"Since `508ad04f` ('Throttle CS chunk submission', 31 Oct 2026, first in DXVK 3.2) the game thread waits once it is 256 chunks (`MaxQueuedCsChunks`, about 4 MiB of 16 KiB chunks) ahead of `dxvk-cs` ('Main thread can run away otherwise'; `src/dxvk/dxvk_cs.cpp`); 3.1.1 and older, GameNative's default 2.4.1-gplasync among them, have no such limit.","[doc]",
  P+"src/dxvk/dxvk_cs.h line 514, dxvk_cs.cpp lines 130-131; git log 508ad04f, first tag v3.2")
D("VFD11",14,"`dxvk-cs` (pin 736e80bedeb4) counts the time the game thread spends waiting for it (`synchronize()`) in `CsSyncCount` and `CsSyncTicks`, which DXVK_HUD's `cs` item shows (`HudCsThreadItem`): the HUD's CS sync figure is game-thread time lost waiting for dxvk-cs. Refines D14.36.","[doc]",
  P+"src/dxvk/hud/dxvk_hud_item.cpp lines 1231-1250, dxvk_hud.cpp line 28. The staged idle-time and chunk-order detail is left out (report only)")
D("VFD14",14,"On tilers (`preferRenderPassOps`, which DXVK sets for both Adreno drivers, D14.5) DXVK's Direct3D 11 immediate context caps automatic flushes at `ImplicitStrongHint` (`GetMaxFlushType()`), so weak flush hints are ignored (`80fb7e22`, first in 2.6), and a flush request turned down inside a render pass is carried out at the next render-pass boundary (`a1456344`, first in 2.7). With `d3d11.reproducibleCommandStream` the cap is `ExplicitFlush`: only the game's Flush and Present submit (`src/d3d11/d3d11_context_imm.cpp`, pin 736e80bedeb4). GameNative's 2.4.1-gplasync has neither tiler rule.","[doc]",
  P+"src/d3d11/d3d11_context_imm.cpp lines 1182-1196 (NotifyRenderPassBoundary), 1233-1241 (GetMaxFlushType); 80fb7e22 first in v2.6, a1456344 first in v2.7")
D("VFD15",14,"Since `c276b56b` (16 Apr 2026, first in DXVK 3.0) the Direct3D 11 immediate context ignores a `Flush()` without an event on tilers while a multisampled render pass is still unresolved, or always with `d3d11.ignoreExplicitFlush`; the code calls it 'a very dirty heuristic to work around some Unity Engine performance issues', and the commit says it 'May or may not cause deadlocks in some cases'. 2.4.1-gplasync does not have it, so a hang on 3.x that 2.4.1 lacks has this among its candidate causes.","[doc]; [inferred] (a candidate cause)",
  P+"src/d3d11/d3d11_context_imm.cpp lines 1186-1188 (set only with preferRenderPassOps), 1206-1216; git show c276b56b (message), first in v3.0; d3d11_options.cpp line 32")
D("VFD19",14,"DXVK (pin 736e80bedeb4) merges multi-draw calls into `vkCmdDrawMultiEXT` batches of up to 256 draws (`DirectMultiDrawBatchSize`) only when `VK_EXT_multi_draw` reports `maxMultiDrawCount` of 256 or more (`dxvk_context.cpp`), and switches multi-draw off for Qualcomm's own driver (D14.4). Upstream Turnip at the Mesa pin d6cc2dc2e495 reports 2,048 (`tu_device.cc`); V30's value is unread. Refines D14.4.","[doc]",
  P+"src/dxvk/dxvk_context.h line 27, dxvk_context.cpp line 71, dxvk_device_info.cpp line 568; mesa@d6cc2dc2e495 src/freedreno/vulkan/tu_device.cc line 1465 (maxMultiDrawCount = 2048), added to the staged 'unread'")
D("VFD28",14,"From DXVK 3.2 (`852d454f`, 8 Oct 2026, 'Improve hang detection') `dxvk-queue` waits for each command list with a 5 s timeout in every mode, logs 'DxvkSubmissionQueue: Timeout occured, GPU likely hung.' and treats the timeout as a lost device (`src/dxvk/dxvk_queue.cpp`, pin 736e80bedeb4); 3.1.1's `dxvk-queue` waits without a timeout. So on 3.2 one submission that runs 5 s ends as a lost device, where 3.1.1 and older wait. Refines D14.37.","[doc]",
  P+"src/dxvk/dxvk_queue.h line 204, dxvk_queue.cpp lines 205-250; v3.1.1 dxvk_queue.cpp line 268 (vkWaitSemaphores with ~0ull); 852d454f first in v3.2",
  [{"id":"D14.37","how":"refined","note":"from 3.2 a 5 s submission timeout in every mode, as a lost device"}])
D("VFD29",14,"With `d3d11.reproducibleCommandStream` DXVK 3.2 sets that submission timeout to infinite ('This option might lead to long-running submissions', `src/d3d11/d3d11_device.cpp`, pin 736e80bedeb4), so an A/B run with the reproducible stream never reports a GPU hang by timeout. Refines D14.33.","[doc]",
  P+"src/d3d11/d3d11_device.cpp lines 56-58 (setSubmissionTimeout(-1ull)). The staged d3d9 half and 'after DEVICE_LOST nothing more is submitted' are left out")
D("VFD31",14,"DXVK's compile workers (`DxvkPipelineWorkers::startWorkers()`, the same rule in 2.4.1 and at the pin 736e80bedeb4): with 8 cores, workers 0-1 take low-, normal- and high-priority pipelines (named dxvk-shader-l), workers 2-4 normal and high (dxvk-shader-n), workers 5-7 only high (dxvk-shader-h), as (cores - 1) x 5 / 7 = 5 take normal work and (cores - 1) x 2 / 7 = 2 also low; all run at the lowest thread priority and the log says 'DXVK: Using 8 compiler threads'. So only 5 of D14.18's 8 workers compile anything but urgent pipelines.","[doc]",
  P+"src/dxvk/dxvk_pipemanager.cpp lines 84-125 (counts, priorities, log), 129-133 (thread names); v2.4.1 dxvk_pipemanager.cpp the same formula and names",
  [{"id":"D14.18","how":"refined","note":"only 5 of the 8 workers take normal or low-priority work"}])
D("VFD34",14,"DXVK_HUD's `submissions` item (`HudSubmissionStatsItem`, in 2.4.1 and at the pin 736e80bedeb4) shows command-list submissions per frame and the game thread's waits for the GPU (`GpuSyncCount`, `GpuSyncTicks`); beside `cs`, `drawcalls`, `pipelines` and `gpuload` it shows DXVK's core at work, e.g. `DXVK_HUD=submissions,cs,drawcalls`.","[doc]",
  P+"src/dxvk/hud/dxvk_hud.cpp lines 22-29, dxvk_hud_item.cpp lines 580-600; v2.4.1 dxvk_hud.cpp lines 49-55")
D("VGD17",14,"A Direct3D 11 `Map` without DISCARD or NO_OVERWRITE on a resource the GPU still uses makes the game thread wait for the GPU in `DxvkDevice::waitForResource()`, which counts each wait in `GpuSyncCount` and `GpuSyncTicks` (`dxvk_device.cpp`, pin 736e80bedeb4); DXVK_HUD's `submissions` item shows them. A high figure marks a game thread stalled on the GPU, not on dxvk-cs.","[doc]",
  P+"src/dxvk/dxvk_device.cpp lines 649-663 (waitForResource counts GpuSyncCount/Ticks), hud item lines 591-592; the Map path as the note reads it")
D("VGD3",14,"On tilers (`preferCachedMemory`, both Adreno drivers) DXVK 3.0 and later maps both its coherent and its host-visible-VRAM memory requests to the host-visible, coherent and cached type, because 'uncached stores are expected to be very slow' on ARM (`e3d3f69f`, 23 Apr 2026, first in 3.0; `dxvk_memory.cpp`, pin 736e80bedeb4); if the driver offers no such type, the cached entry falls back to the plain coherent, uncached type. Refines D14.6 with the fallback.","[doc]",
  P+"src/dxvk/dxvk_memory.cpp lines 2258-2289; e3d3f69f first in v3.0",
  [{"id":"D14.6","how":"refined","note":"without a cached coherent type the cached mapping falls back to uncached coherent memory"}])
D("VGD4",12,"Turnip on KGSL (Mesa pin d6cc2dc2e495) offers its host-visible, coherent and cached memory type only if the kernel accepts a test allocation with `KGSL_MEMFLAGS_IOCOHERENT` and write-back caching and echoes both flags back (`has_cached_coherent_memory`, `kgsl_is_memory_type_supported()`, `tu_knl_kgsl.cc`); its cached non-coherent type is never offered on ARM (`tu_device.cc`).","[doc]",
  "src: mesa@d6cc2dc2e495 src/freedreno/vulkan/tu_knl_kgsl.cc lines 672-692 and 2204-2206, tu_device.cc lines 1791-1792. Twins in other lists: WID5 (p2-11), QED9 (p2-21)")
D("VGD7",14,"When a device-local allocation fails, DXVK retries without `DEVICE_LOCAL`; on a phone, where every memory type is device-local, nothing is left to try, and it logs 'DxvkMemoryAllocator: Memory allocation failed' with its memory statistics (`logMemoryError()`, `logMemoryStats()`, `dxvk_memory.cpp`, pin 736e80bedeb4; 2.4.1 logs the same line); since `d9387510` (14 Nov 2026, first in 3.2) the log also names the resource's properties.","[doc]; [inferred] (nothing left to try on a phone)",
  P+"src/dxvk/dxvk_memory.cpp lines 1027-1045, 1104-1113, 2423; v2.4.1 dxvk_memory.cpp line 826; d9387510 first in v3.2")
D("VGD15",14,"With `VK_KHR_unified_image_layouts` DXVK 3.0 and later uses one image layout for every image and issues no layout transitions (`98937809`, 18 Jan 2026, first in 3.0; `dxvk.enableUnifiedImageLayouts`, default true, turns it off), and without it out-of-order image copies are off (`02c54022`, first in 3.0). Turnip has implemented the extension since Mesa `5b50f229f0` (15 Jun 2025, in the 25.2 branch) and lists it at the Mesa pin (`tu_device.cc`); whether V30 and 512.800.39 list it is unread.","[doc]",
  P+"src/dxvk/dxvk_options.cpp line 13, dxvk_device_info.cpp lines 548-550 and 1110, dxvk_context.cpp lines 6417, 6464; 98937809 and 02c54022 first in v3.0; mesa@d6cc2dc2e495 tu_device.cc line 316, git log 5b50f229f0 (15 Jun 2025, 25.2-branchpoint)")
D("JHD3",14,"Upstream DXVK 2.7 and 2.7.1 require `VK_KHR_pipeline_library` (`ENABLE_EXT(khrPipelineLibrary, true)` in `src/dxvk/dxvk_device_info.cpp`, from `5a4d8921`, 2 Jun 2025), so they refuse a driver without it with \"Device does not support required feature 'khrPipelineLibrary'\"; in 2.4.1 and 2.6.2 the extension is optional, and from 3.0 it is not required again (`3a57d414`, 4 May 2026). Refines D14.3, which holds for today's gate, not for 2.7.x.","[doc]",
  P+"git show v2.7 and v2.7.1:src/dxvk/dxvk_device_info.cpp line 878 (true), v3.0 line 1010 (false), v2.4.1 and v2.6.2 dxvk_extensions.h (Optional); v2.7 line 641 (the message); 3a57d414 first in v3.0",
  [{"id":"D14.3","how":"refined","note":"DXVK 2.7 and 2.7.1 also required VK_KHR_pipeline_library"}])
D("UUD12",14,"DXVK 3.2's release notes (26 Nov 2026): 'Improved behaviour D3D11 resource uploads in order to reduce stuttering in some cases.'","[doc]",
  "report only: research/adreno-830/notes/translation-layers.md, 'Claims' (the release page quoted there); not in D14.21's list")
D("UUD7",11,"A dump of Qualcomm's 512.800.72 (driver build 3967b80d3b of 12 Feb 2026) from another Snapdragon 8 Elite phone lists VK_KHR_shader_maximal_reconvergence, VK_KHR_shader_quad_control, VK_EXT_swapchain_maintenance1 and line rasterization, and lacks VK_KHR_pipeline_library, VK_KHR_present_wait, VK_EXT_map_memory_placed, VK_EXT_non_seamless_cube_map, VK_KHR_unified_image_layouts, VK_EXT_attachment_feedback_loop_layout, VK_EXT_pageable_device_local_memory and VK_KHR_swapchain_maintenance1. The phone's own 512.800.39 list is unread.","[8E] (an SM8750 phone, Qualcomm 512.800.72)",
  "report: research/adreno-830/notes/translation-layers.md row translation-layers-18 (the same present and absent extensions in all three Qualcomm dumps, KHR_pipeline_library aside) and verification row 13-16 (the dump's build); repo: research/turnip-adreno830/data/a830-vulkan-extensions-by-driver.tsv line 166 (VK_KHR_pipeline_library absent from both Samsung stock builds); the dump itself not re-read here")
D("UUD9",16,"GameNative's public Vulkan wrapper source (GameNative/mesa HEAD, `src/vulkan/wrapper/wrapper_physical_device.c`, read 3-4 Dec 2026), on Qualcomm's own driver only: for DXVK it hides VK_EXT_line_rasterization and, from DXVK 2.7, fakes VK_KHR_pipeline_library; for clvk on drivers above 512.744 it turns off globalPriorityQuery; for every program it hides VK_KHR_shader_float_controls. The phone's wrapper is most likely other code (L16.18).","[doc]",
  "report only: research/adreno-830/notes/translation-layers.md row translation-layers-39 and its verification (wrapper source at HEAD, read 3 Dec 2026); the wrapper tree is not cloned here")
D("UUD13",17,"dxvk-gplasync's README warns that the graphics pipeline library 'can increase VRAM usage'.","[doc]",
  "report only: research/adreno-830/notes/translation-layers.md, 'Claims'")
D("UUD1",15,"VKD3D-Proton's feature-level rules (`d3d12_device_caps_init_feature_level()`, `libs/vkd3d/device.c`, master): 11_1 needs OutputMergerLogicOp, vertexPipelineStoresAndAtomics and at least 64 storage buffers and 64 storage images per stage; 12_0 needs, on top, tiled resources tier 2 or more, resource binding tier 2 or more and TypedUAVLoadAdditionalFormats; 12_1 then adds rasterizer-ordered views and conservative rasterization (D15.3).","[doc]",
  "src: vkd3d-proton clone 16ff748b (4 Dec 2026) libs/vkd3d/device.c lines 9789-9810; verification row translation-layers-03 (D3D12_UAV_SLOT_COUNT = 64)")
D("UUD2",15,"VKD3D-Proton's shader-model steps (`libs/vkd3d/device.c`, master): 6.0 needs a subgroup size of 4 or more with the basic, vote, arithmetic, ballot, shuffle and quad operations in compute and fragment shaders, scalar or standard block layout and 16-bit integers; there is no 6.1 step; 6.2 needs independent denormal behaviour and, except on NVIDIA, both flush-to-zero and preserve for 32-bit floats; 6.3 and 6.5 follow from 6.2; 6.6 needs computeDerivativeGroupLinear, 64-bit buffer atomics, 8-bit integers and a required compute subgroup size; 6.7 needs shaderMaximalReconvergence and shaderQuadControl (or the experimental-features flag); without 6.0's needs it falls to 5.1.","[doc]",
  "src: vkd3d-proton clone 16ff748b (4 Dec 2026) libs/vkd3d/device.c lines 9900-10045; verification row translation-layers-07")
D("UUD5",15,"In the 512.800.72 dump from another Snapdragon 8 Elite phone the nine memory types have property flags 1, 1, 1, 11, 7, 7, 15, 33 and 17: three device-local types without host visibility (flags 1), besides a protected one (33). VKD3D-Proton reports unified memory only when every memory type that is not lazily allocated is host-visible (`d3d12_device_is_uma()`), so on that driver it would report 'unified memory no', where the probe on Turnip read 'yes'.","[8E] (an SM8750 phone, Qualcomm 512.800.72); [doc] (the rule)",
  "src: vkd3d-proton clone 16ff748b libs/vkd3d/device.c lines 4300-4321; report: research/adreno-830/notes/translation-layers.md row translation-layers-17 (the flags) and line 221 (probe: yes). Corrected: flag 33 (device-local, protected) is also not host-visible; the conclusion stands")
D("PD11",12,"whitebelyash/mesa-tu8, the repository of V30's source branch (D12.60), was archived (read-only) by 4 Dec 2026, the source pool's reading of that day: no further commits or releases will come from it; V30's tree, d185f62a24, stays readable.","[doc]",
  "repo: research/pool/data/events.json 'archived:whitebelyash-mesa-tu8' (2026-12-04), research/pool/DIGEST.md '4 December 2026'; state.json last_run 2026-12-04T15:37 UTC",
  [{"id":"D12.143","how":"refined","note":"the repository was archived by 4 Dec 2026"}])

# ---------------- data: held ----------------
held("VED14","D14.31",P+"src/util/log/log.cpp lines 97-140: the same as D14.31 (Wine's debug output, files only with DXVK_LOG_PATH, 'none')")
held("VED16","D14.30",P+"config.cpp line 1551-1554 (merge inserts without overwrite); D14.30 already holds that a user dxvk.conf or DXVK_CONFIG beats a built-in profile (as QDD4 was held)")
held("VED21","S14.1","report only: expert/dxvk/01 'How to check'; S14.1 (DXVK_LOG_LEVEL=info for one run) and D14.32 (the lines to read) hold it")
held("VFD1","D14.16",P+"src/d3d11/d3d11_context_imm.h, d3d9_device.h: one DxvkCsThread each; D14.16 already holds one dxvk-cs thread replaying the game thread's chunks")
held("VFD8","D14.16",P+"src/dxvk/dxvk_cs.h DxvkCsChunkSize 16384; D14.16 holds the 16 KiB chunk; the weak-hint part is VFD14's")
held("VFD20","D14.6",P+"00299b26 (v2.6), 8b751b0b (v3.0.1), d92226b6 (v3.1): D14.6 already holds secondary command buffers for every pass on tilers since 3.1")
held("VFD24","D14.6","src: dxvk@736e80bedeb4 DxvkBarrierBatch m_keepImageBarriers = preferRenderPassOps; D14.6 holds kept image barriers on tilers")
held("VFD30","D14.37","src: mesa@d6cc2dc2e495 tu_device.cc line 423 (AMD_buffer_marker), no device_fault (D12.109) or NV checkpoints; D14.37 already holds that Turnip builds have AMD buffer markers and Qualcomm's only VK_EXT_device_fault")
held("VGD2","D14.14","src: dxvk@736e80bedeb4 dxvk_memory.cpp enforceBudget only for a discrete non-UMA GPU; D14.14 holds it (as VCD2 was held)")
held("VGD12","D14.14","report only: expert/dxvk/03 section 3.6; D14.14 holds that DXVK never evicts on a phone")
held("VGD18","D14.41","src: dxvk@736e80bedeb4 D3D11Initializer 48 MiB, x4 from 3.2; D14.41 already holds 48 MiB and 'over three times that (four from 3.2)'; the 32-bit figure does not apply to GTA V")
held("VGD19","D14.2","report only: expert/dxvk/03 section 8; D14.2 lists robustness2's nullDescriptor as required and L14.2 ties it to the phone's log")
held("VGD20","D14.46","src: dxvk@736e80bedeb4 dxvk_sampler.cpp: D14.46 already holds 'Failed to allocate sampler, using default one.' and its meaning")
held("JGD8","D14.30",P+"src/util/config/config.cpp: the seven D3D12 profiles only change what DXGI shows; D14.30 already holds that no profile matches Enhanced's executable")
held("JHD2","JHD3",P+"3a57d414 first in v3.0 (folded in JHD3); 5d62622c only on origin/proton-11, which bears on nothing here")
held("UUD4","D12.109","src: mesa@d6cc2dc2e495 tu_device.cc lines 299-301, 676-679 (has_getfiberid), freedreno_devices.py line 778 (a7xx_base); D12.109 holds maximal reconvergence on upstream Turnip and D12.124 its quad-control exposure (825523d2ea, 18 Sep 2026). Twins elsewhere: WJD17 (p2-12), UFD12 (p2-09)")
held("UUD11","D14.20","report only: translation-layers 'Claims'; D14.20 already holds 3.0's notes: about 1 GiB less memory in some games, no general speed gain")
held("UUD15","D15.1","report: verification row translation-layers-45; D15.1 already holds 3.0's render-pass barrier fix for tiled GPUs (Turnip)")
held("PD15","D10.4","repo: research/pool/data/events.json 'fw:sm-f966u1:USC:F966U1UESECZK2...' (2026-12-04); D10.4 already holds UESECZK2 (17 Nov 2026) as the newest build, on Android 17, as of 3 Dec; the pool's 4 Dec reading agrees")
held("PD16","D10.4","repo: research/pool/data/events.json 'fw:sm-f966u1:XAA:...' (2026-12-04); the same build as PD15, held by D10.4")
held("PD24","D13.19","repo: research/pool/data/events.json 'moved:fex-k1r0h:K1r0h/FEX-xla'; D13.19 already says the repository is now K1r0h/FEX-xla")
held("PD28","D13.18","repo: events.json (2026-12-04); src: FEX clone tags; D13.18 already holds FEX-2611.1 of 11 Nov as the newest tag before FEX-2612 (4 Dec)")
held("PD29","D16.2","repo: events.json (2026-12-04); D16.2 and D16.46 already hold v1.4.2-prerelease (2 Dec tag, APKs from 3 Dec)")
held("PD30","D13.10","src: proton-wine clone tags proton-11.0-3-20261126 to -20261203 (dates 26 Nov to 3 Dec); D13.10 already holds the 11.0-3 builds from 20261126 and their rebuilds of 1 and 3 Dec")

# ---------------- data: hold ----------------
OOS="out of scope: DXVK internals that bear on no setting, build, open item or decision for this phone's games"
for i,why in [
 ("VED1","the DLL set and C++ standard; D14.39 holds what matters (Direct3D 10 inside d3d11.dll)"),
 ("VED2","the RELEASE file, the option count and an unused profiles JSON"),
 ("VED3","Meson version and options; B14.5 builds with package-release.sh, which sets them"),
 ("VED4","MinGW link flags; B14.5's package-release.sh handles them"),
 ("VED5","x86 SSE flags and an AVX guard; the ARM64X remark is an inference with no build behind it"),
 ("VED7","DXVK's own internal shaders; D14.20 holds the shader compiler that matters"),
 ("VED8","commit counts by prefix and author"),
 ("VED9","COM reference counting, for patch writers"),
 ("VED11","spin-lock tuning; its FEX remark is an inference with no measurement or setting behind it"),
 ("VED12","destructor behaviour at process exit"),
 ("VED19","one class using std::thread"),
 ("VED20","how a profile is committed upstream; no Enhanced profile is planned (L14.16, C14.8)"),
 ("VED22","the package folder names of CI builds between 17 Sep and 21 Nov 2026; the 3.2 tag ships x64/ (D2.34) and D14.47 holds the ARM64EC timeline"),
 ("VFD2","the command list's five buffers; background for VFD25 and VFD26, held too"),
 ("VFD3","which Vulkan loader DLL DXVK opens under Wine; nothing on the phone can change it"),
 ("VFD4","adapter filters; the phone has one GPU"),
 ("VFD5","the safe-mode retry changes nothing on either Adreno driver"),
 ("VFD9","single-use CS chunks"),
 ("VFD12","a 3.2 fix for two threads waiting on dxvk-cs; nothing shows GTA V waits that way"),
 ("VFD13","flush-heuristic constants; VFD14 keeps the tiler rule that matters"),
 ("VFD16","a 3.2 cap of 32 queued submissions on Flush"),
 ("VFD17","dirty-state bits per render pass"),
 ("VFD18","unsynchronized render passes, a speculative fault candidate"),
 ("VFD21","load and store ops per attachment; D14.6 holds the tiler effect"),
 ("VFD22","Turnip's depth-stencil store rule; no setting moves it"),
 ("VFD23","3.0's resolve and mip paths; its inline copy is D14.48"),
 ("VFD25","out-of-order transfer limits; no setting moves them"),
 ("VFD26","Turnip's single queue family for DXVK's transfer work; no setting or driver choice moves it"),
 ("VFD27","event queries ending a render pass, an inferred cost"),
 ("VFD32","the descriptor worker (never runs here) and atomics ordering"),
 ("VFD33","a 3.x local-read bug that cannot fire on Turnip (no maintenance10, D14.48)"),
 ("VGD1","which late-2026 commits each tag holds; D14.21 holds the tags that matter"),
 ("VGD5","zeroMappedMemory, an option only a game profile sets"),
 ("VGD6","chunk sizes; D14.14 holds 4 to 256 MiB"),
 ("VGD8","per-context allocation caches"),
 ("VGD9","chunk-freeing rules; C14.7 holds that no driver stops an allocation"),
 ("VGD10","budget reserve arithmetic; D15.7 and D14.14 hold what matters"),
 ("VGD11","defragmentation, on by default, no setting needed"),
 ("VGD13","view rebuilds and a 3.0.1 race fix"),
 ("VGD14","buffer device address on every buffer; a required row already (D14.2)"),
 ("VGD16","image storage upgrades"),
 ("VGD21","the sampler descriptor set's layout"),
 ("JGD1","when DXVK_PERF_EVENTS became DXVK_DEBUG (2.0); every DXVK here reads DXVK_DEBUG (S14.6)"),
 ("JGD3","Direct3D 9 line counts; no game here runs Direct3D 9 through DXVK"),
 ("JGD4","Direct3D 9 fixed-function shaders"),
 ("JGD5","Direct3D 9 format conversion"),
 ("JGD6","Direct3D 9-on-12 stubs"),
 ("JGD7","Direct3D 9 adapter enumeration"),
 ("JGD9","GTA IV's profile; GTA IV is not one of this project's games"),
 ("JHD1","a Direct3D 8 option for two other games"),
 ("JHD4","a fork's former name"),
]:
    hold(i, OOS+": "+why)
hold("JGD2","a [lead] whose version is untraced (DXVK 01 says 3.2, DXVK 08 says 3.0, the code marks neither); it bears on B14.9, rejected either way (D14.7)")
hold("JMD2","out of scope: two Mesa KGSL portability commits (u_cnd_monotonic, mtx_t) with no stated change of behaviour; no driver choice or setting moves (D12.66 holds the KGSL wait fixes that matter)")
hold("UUD3","reads whitebelyash/mesa-tu8 at its 4 Dec HEAD, not V30's commit d185f62a24 (D12.60), and cannot be re-read here; UUL1 rests on V30's base date instead")
hold("UUD6","out of scope: the 512.800.72 dump's subgroup operations; L15.1 already rests on its shader model 6.0 (D15.10)")
hold("UUD8","out of scope: descriptor-set limits for Zink, OpenGL games only (as XPD16 was held)")
hold("UUD10","out of scope: what the public wrapper source adds for any driver; the phone's wrapper is most likely other code (L16.18) and no setting here moves")
hold("UUD14","out of scope: a 2.14.1 crash fix for GPUs without sparse; V30 has sparse and Enhanced uses 3.1 (C15.4)")
hold("UUD16","no bearing: under Gamescope, the default, the present-mode and image-count variables are dropped (D17.8), a Bionic container has no Sync Every Frame control (D17.16), and GPU Name stays Device; checked at gamenative 7230fa92a Container.java line 57, XServerScreen.kt lines 7134, 7142")
hold("NMD1","cannot be checked here (no Vulkan-Docs tree in this session; the line rests on a raw web read of 5 Dec) and out of scope: the specification's release cadence; 1.4.370 itself is UED39's (p2-09)")
for i,why in [
 ("PD1","android/adpf-unreal-plugin, cited by no chain line"),
 ("PD2","an AOSP mirror, cited by no chain line"),
 ("PD3","an AOSP mirror, cited by no chain line"),
 ("PD4","an AOSP mirror, cited by no chain line"),
 ("PD5","an AOSP mirror, cited by no chain line"),
 ("PD6","catapult, cited by no chain line"),
 ("PD7","gamehublite/gamehub-oss, which now answers as slickdaddyy/gamehub-oss (PD25); GameHub is no route here (D4.34)"),
 ("PD8","a Galaxy S25 kernel mirror, cited by no chain line; an archived repository stays readable"),
 ("PD9","slickdaddyy/gamehub-oss; GameHub is no route here (D4.34)"),
 ("PD10","Sporif/dxvk-async, cited by no chain line; GameNative's async DXVK is gplasync (D17.19)"),
 ("PD12","WinNative-Emu/Components; no WinNative build is chosen here (C12.6)"),
 ("PD13","WinNative-Emu/Drivers; no WinNative build is chosen here (C12.6)"),
 ("PD14","WinNative-Emu/WinNative; no WinNative build is chosen here (C12.6)"),
 ("PD17","NotRexed/Hookshot gone; HOOKSHOT-ARM is on the do-not-build list already (B4.10)"),
 ("PD18","Rinto02/RE5-Android-Recomp gone, cited by no chain line"),
 ("PD19","shamonj03/BananaNative gone, cited by no chain line (D18.2 names the project's home)"),
 ("PD20","Wick3dPhant0m/BananaNativeFork gone, not the project's home (D18.2: Wick3dPhant0m/BananaNative)"),
 ("PD21","github.com/wiki/doitsujin, a malformed citation in a report"),
 ("PD22","xlulx/DroidDeck-Proton gone; the chain's DroidDeck lines (D4.4, D4.34) rest on reports, and the route is not taken"),
 ("PD23","crueter/GameHub-8Elite-Drivers moved, cited by no chain line"),
 ("PD25","gamehublite/gamehub-oss moved to slickdaddyy/gamehub-oss, archived (PD9)"),
 ("PD26","whitebelyash/freedreno_turnip-CI moved to AdrenoToolsDrivers, cited by no chain line"),
 ("PD27","zFitness/nx2androidX moved to nx2arm, cited by no chain line"),
]:
    hold(i,"out of scope for the chain: a citation-upkeep item from the source pool (as of 4 Dec 2026), for research/pool/registry and the reports, not a fact about running these games: "+why)

# ---------------- logic ----------------
def L(i,link,frm,therefore,checked,marks=None): fold(i,link,"L",{"from":frm,"therefore":therefore},checked,marks)
L("VEL3",14,"VED10, VFD31, D14.18, L14.8","D14.18's 'lowest priority' is a Win32 request that Wine maps, or not, to a Linux priority; it is not a measured scheduling class. So whether DXVK's compile workers really yield to the game thread and dxvk-cs on the phone, as L14.8 assumes, is open until their nice value is read.",
  "follows from VED10 and D14.18; VFD31 added for the workers' names")
L("VFL1",14,"VFD10, VFD14, VFD15, D14.6, D14.21, D14.22, D14.48, L14.15","Moving GTA V off 2.4.1-gplasync changes more than compilation: 2.6 brings tiler mode and ignored weak flush hints, 2.7 the render-pass-boundary flush (VFD14), 3.0 the dropped-Flush heuristic (VFD15), kept image barriers and cached mapping (D14.6) and inline copies where the driver allows (D14.48), 3.1 secondary command buffers for every pass (D14.6), and 3.2 the 256-chunk brake on the game thread (VFD10). So a difference between two arms of C14.4's ladder cannot be put on the async model alone.",
  "follows from the folded lines; the staged VFD20 and VFD23 are replaced by D14.6 and D14.48, which hold them",
  [{"id":"L14.15","how":"refined","note":"each step also changes DXVK's tiler and CS rules, not only the async model"}])
L("VFL3",14,"VFD6, D14.37, S14.6","For a hang hunt on the phone, DXVK_DEBUG=hang (3.0.2 and later) can give a location only on Turnip, whose builds list AMD buffer markers; Qualcomm's stock builds list only VK_EXT_device_fault, which DXVK does not use (D14.37). dxvk.enableDebugUtils must stay unset in such a run, or hang mode becomes plain capture (VFD6).",
  "follows from VFD6 and D14.37")
L("VFL4",14,"VFD11, VFD34, VGD17, D14.36, D14.16","On a CPU-bound game DXVK_HUD separates DXVK's waits on this phone: `cs` sync time is the game thread waiting for dxvk-cs (VFD11), the `submissions` item's GPU-sync time the game thread waiting for the GPU (VGD17), and its submissions per frame how often work is split (VFD34). Adding `submissions` to S14.2's string lets O14.4 be read without a profiler.",
  "follows from the folded lines; the staged VFD14 and VFD27 grounds are left out (VFD27 held)",
  [{"id":"S14.2","how":"refined","note":"add `submissions` to the HUD string"}])
L("VGL1",14,"VGD3, VGD4, D11.21, D14.6","With Qualcomm's stock driver DXVK 3.x's cached mapping finds its type: the phone's own log lists a device-local, host-visible, coherent and cached type (D11.21). With Turnip it finds one only if the Fold 7's KGSL accepts I/O-coherent write-back memory (VGD4); if not, DXVK 3.x maps uncached coherent memory, the slow case on ARM its tiler rule means to avoid (VGD3).",
  "follows from VGD3, VGD4 and D11.21 (512.800.39's type 6, 0xf)")
L("VGL2",14,"VGD7, D14.14, L14.10","On the phone a DXVK out-of-memory is final and logged ('Memory allocation failed'), while a process killed by Android's low-memory killer leaves DXVK no chance to log [inferred]; so the DXVK log of a crashed GTA V run tells the two apart (L14.10).",
  "follows from VGD7 and L14.10")
L("VGL4",14,"VGD3, VGD15, D14.22, L14.4","Between 2.4.1-gplasync and DXVK 3.x the memory and image path changes too: mapped memory cached on tilers (3.0, VGD3) and, where the driver lists unified image layouts, no layout transitions (3.0, VGD15). A memory or CPU difference between DXVK arms cannot be put on the async model alone.",
  "follows from the folded lines; the staged 3.2 chunk-freeing ground (VGD9) and VGD1 are held, so that part is left out")
L("JHL1",14,"JHD3, D14.9, UUD7, UUD9, L16.18, C14.3, C14.4","On Turnip, which lists VK_KHR_pipeline_library (D14.9's lists), 2.7.x's requirement changes nothing, so C14.4's V30 ladder stands. Qualcomm's driver lacks it in the Samsung stock lists and a 512.800.72 dump (D14.9, UUD7), so there upstream 2.7 or 2.7.1 starts only if the wrapper supplies it: the public wrapper source fakes it for DXVK from 2.7 (UUD9), which this requirement explains, but the phone's wrapper is most likely other code (L16.18). So in Legacy's System-driver fallback (C14.3) gplasync 2.7.1-1 is the one DXVK of C14.4's list that could fail at device creation, if it keeps upstream's requirement.",
  "follows from JHD3, D14.9 (repo TSV line 166: no VK_KHR_pipeline_library in either Samsung stock build) and UUD9")
L("UUL2",14,"UUD9, UUD7, L15.8, L16.18, D14.32","On Qualcomm's own driver behind the public wrapper source, DXVK would see no line rasterization and, from 2.7, a faked pipeline-library extension. This touches only Legacy's System fallback (L15.8), and the phone's wrapper is most likely other code (L16.18), so it is a thing to read in the first System run's DXVK log ('Enabled extensions:', D14.32), not a known fault.",
  "follows from UUD9 and L16.18")
L("UUL1",15,"UUD2, D12.60, D12.124, D12.165, D12.109, D15.34, L15.19, C15.5","VKD3D-Proton needs maximal reconvergence and quad control for shader model 6.7 (UUD2). Upstream Turnip offers both on the Adreno 830 (D12.109; quad control from 18 Sep 2026, D12.124; maximal reconvergence in 26.3.1, D12.165), but V30 is Mesa main of 25 Apr 2026 plus fork commits (D12.60), so it most likely has neither, which fits the probe's 6.6 (D15.34). A Turnip from Mesa 26.3.1 or later would most likely report 6.7 [inferred]. Nothing changes while GameNative's default VKD3D_SHADER_MODEL=6_0 stays in the container (L15.19), and only a probe on that driver can show it (C15.5).",
  "src: mesa@d6cc2dc2e495 git log: 825523d2ea (committed 18 Sep 2026) and 64adb6a1bf (committed 8 Nov 2026), both gated on has_getfiberid; vkd3d-proton clone device.c lines 10034-10042. Rewritten on chain lines: the staged UUD3 (mesa-tu8 HEAD) is held, and UFD12 belongs to another list")

# ---------------- open items ----------------
def O(i,link,cells,checked): fold(i,link,"O",cells,checked)
O("VEO1",14,{"the missing data":"The Linux nice value and scheduling class of DXVK's compile workers on the phone, under GameNative's Wine",
 "how to get it":"During a GTA V session on DXVK: `adb shell ps -T -o tid,ni,cls,name -p <pid>` for the game's process; DXVK names its workers dxvk-shader-l, -n and -h (VFD31), if Wine passes thread names on; compare them with the game's other threads",
 "needs":"the phone, wireless adb, a Direct3D 11 game running on DXVK",
 "we expect":"The same nice value as the game's other threads [inferred]: upstream Wine's server changes a thread's niceness only when it may also raise priorities (CAP_SYS_NICE, or RLIMIT_NICE above 20: `apply_thread_priority()`, `server/thread.c`, wine-12.0-rc1), which an Android app most likely lacks; GameNative's Proton fork is unread",
 "it decides":"VEL3, L14.8: whether shader compiles compete on equal terms with the game thread and dxvk-cs"},
 "src: wine clone 42c95e67 (wine-12.0-rc1) server/thread.c lines 182-216; dxvk@736e80bedeb4 dxvk_pipemanager.cpp lines 129-133 (thread names)")
O("VFO2",14,{"the missing data":"Submissions per frame, and CS- and GPU-sync time, for GTA V on Turnip with 2.4.1-gplasync and with each later arm of C14.4",
 "how to get it":"DXVK_HUD with `submissions` added to S14.2's string (VFL4), one run per arm, from cool starts (C7.8)",
 "needs":"phone, GTA V in gameplay on DXVK, cool starts",
 "we expect":"Fewer submissions per frame on the arms from 2.6 on, which ignore weak flush hints on tilers (VFD14) [inferred]; how many fewer, and whether frame times show it, has no basis",
 "it decides":"VFL1, O14.6: whether DXVK's tiler rules, not only the async model, explain a difference between arms"},
 "follows from VFD14, VFD34 and VFL1")
O("VGO1",14,{"the missing data":"Which memory types the phone's Turnip V30 and Qualcomm's 512.800.39 give DXVK (has V30 a host-visible, coherent and cached type?), and whether either lists VK_KHR_unified_image_layouts",
 "how to get it":"The info-level run of S14.1 and O14.2: DXVK's log prints each heap and every memory type with its flags (2.4.1 as hex property flags, 3.x by name) and, on 3.x, the enabled extensions; or a Vulkan capability report of each driver (O14.1)",
 "needs":"phone, a Direct3D 11 program on DXVK; for the layouts line, DXVK 3.x or a capability report",
 "we expect":"Qualcomm's driver: a cached coherent type, as its own log shows (D11.21), and no unified image layouts, as the 512.800.72 dump lacks them (UUD7). V30: unified image layouts listed, as Turnip has had them since June 2025 and V30's base is of April 2026 (VGD15, D12.60) [inferred]; a cached coherent type only if the Fold 7's KGSL accepts I/O-coherent memory (VGD4), no basis yet",
 "it decides":"VGL1, VGL4: whether DXVK 3.x's cached mapping and unified layouts apply on this phone's Turnip"},
 "src: dxvk v2.4.1 dxvk_adapter.cpp logAdapterInfo (types as hex flags); pin dxvk_device_info.cpp lines 237-290 (types by name)")
O("JHO1",14,{"the missing data":"Whether Qualcomm's 512.800.39, as GameNative's wrapper shows it on the phone, lists VK_KHR_pipeline_library, and whether dxvk-gplasync 2.7.1-1 keeps upstream 2.7.1's requirement",
 "how to get it":"The Vulkan capability report of STATE open item 1 for the System driver; gplasync's `dxvk_device_info.cpp` at its v2.7.1-1 tag; or the DXVK info log of a System-driver run, looking for \"Device does not support required feature 'khrPipelineLibrary'\"",
 "needs":"the phone and a capability app, or reading only",
 "we expect":"The driver itself lacks it, as the Samsung stock lists and the 512.800.72 dump do (D14.9, UUD7), and the phone's wrapper may or may not fake it (the public source does, UUD9; the phone's is most likely other code, L16.18); no basis for gplasync",
 "it decides":"JHL1: whether gplasync 2.7.1-1 can be the DXVK of Legacy's System-driver fallback (C14.3)"},
 "the staged item as written, its expectation grounded on D14.9 and UUD9")

# ---------------- logic / open: held and hold ----------------
held("VEL1","L14.20","L14.20 already holds that one info-level run answers which DXVK version ran; VED6 is folded as its mechanism")
hold("VEL2","no bearing: no A/B of d3d11.cachedDynamicResources is planned (L14.16, C14.8 leave GTA V's profile alone)")
hold("VFL2","rests on VFD25 and VFD26, held as out of scope; no setting or driver choice follows")
hold("VFO1","its first question rests on VFD26 (held); maintenance10 and maxMultiDrawCount on the stock driver come from the same capability report as O14.1")
hold("VGL3","rests on VGD9 and VGD10 (held); C14.7 and L14.9 already hold that neither driver stops an allocation")
hold("JML1","moot: D15.41 already read the machine type of every DXVK package GameNative lists (all x86-64), so C14.4's arms do not change what FEX translates")
held("JMO1","D15.41","D15.41 (3 Dec header reads) already answers it: GameNative's 2.4.1-gplasync, 2.6.1-gplasync, the hub's 3.1.1 and gplasync 2.7.1-1 are x86-64; the hub's arm64ec-3.1.1 is ARM64EC")

order={"D":0,"L":1,"C":2,"O":3}
def k(d):
    if d.get("action")=="fold": return order[d["kind"]]
    # held/hold: place by staged kind
    sid=d["staged"]
    import re
    m=re.match(r'[A-Z]+?([DLCO])\d+$',sid)
    return order.get(m.group(1),0) if m else 0
out.sort(key=k)
with open('/tmp/claude-0/s/413540291416/scratchpad/fold/decisions/p2-22.jsonl','w') as f:
    for d in out: f.write(json.dumps(d,ensure_ascii=False)+"\n")
ids=[d['staged'] for d in out]
want=[l.split('\t')[0] for l in open('/tmp/claude-0/s/413540291416/scratchpad/fold/lists/p2-22.tsv')]
print(len(ids), len(set(ids)), 'missing', set(want)-set(ids), 'extra', set(ids)-set(want))
import collections; print(collections.Counter(d['action'] for d in out))
