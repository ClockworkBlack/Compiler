#!/usr/bin/env python3
"""Writes decisions/p2-11.jsonl for list p2-11 (link 11 queue: research-link11-01,
research-objects-link11, research-vulkan-link11-04, expert-dolphin/dxvk/fex/mesa-link11)."""
import json, re, os

ROOT = '/home/user/Compiler'
FOLD = '/tmp/claude-0/s/413540291416/scratchpad/fold'
LIST = f'{FOLD}/lists/p2-11.tsv'
OUT = f'{FOLD}/decisions/p2-11.jsonl'

rows = {}
order = []
for line in open(LIST):
    sid, kind, fl, links = line.rstrip('\n').split('\t')
    f, ln = fl.rsplit(':', 1)
    text = open(os.path.join(ROOT, f)).read().split('\n')[int(ln) - 1]
    cells = [c.strip() for c in re.split(r'(?<!\\)\|', text)][1:-1]
    assert cells[0] == sid, (sid, cells[0])
    rows[sid] = dict(kind=kind, cells=cells, links=links)
    order.append(sid)


def src(sid):
    return rows[sid]['cells'][4]


dec = {}


def fold_d(sid, link, fact, label, checked, marks=None):
    d = {"staged": sid, "action": "fold", "link": link, "kind": "D",
         "cells": {"fact": fact, "label": label, "source": src(sid)}, "checked": checked}
    if marks:
        d["marks"] = marks
    dec[sid] = d


def fold_l(sid, link, frm, therefore, checked):
    dec[sid] = {"staged": sid, "action": "fold", "link": link, "kind": "L",
                "cells": {"from": frm, "therefore": therefore}, "checked": checked}


def held(sid, same, checked):
    dec[sid] = {"staged": sid, "action": "held", "same_as": same, "checked": checked}


def hold(sid, reason):
    dec[sid] = {"staged": sid, "action": "hold", "reason": reason}


OUTSIDE = ("its home is link {n} ({what}); this list folds only into links 10, 11, 12, 19 and 20, "
           "so it waits for link {n}'s fold-in{extra}")


def outside(sid, n, what, extra=''):
    hold(sid, OUTSIDE.format(n=n, what=what, extra=extra))


# ---------------------------------------------------------------- research-link11-01 (KC)
outside('KCD1', 4, 'GameHub, an app choice', '; not checked at source here')
outside('KCD2', 4, "Winlator's release, an app choice", '; not checked at source here')
outside('KCD3', '1 or 4', "an S25 Ultra video on Winlator, the route choice", '; not checked at source here')
outside('KCD4', '4 or 13', "DroidDeck's launchers", '; not checked at source here')
fold_d('KCD5', 12,
       "Banners-Turnip ships a separate 'A8xx (experimental)' package for Adreno 810–840, which reports Vulkan 1.4.368 on its recent builds (report 01).",
       "[doc]",
       "report only: research/01-windows-pc-games-on-galaxy-z-fold-7.md, section 3, line 180 ('reporting Vulkan 1.4.368 on recent builds'); the staged '(Nov 2026)' is not in the report, so replaced by the report's own reading. This is the package D12.26 describes (forced nocb, 64 KiB shared memory); D19.54 gives the AIO zip's 1.4.368. No twin in the chain.")
fold_d('KCD6', 12,
       "One AYN Odin 3 (Snapdragon 8 Elite) owner tried more than 20 Turnip versions for GTA V; some raised the frame rate but added graphical glitches (report 01).",
       "[8E] (AYN Odin 3)",
       "report only: research/01-windows-pc-games-on-galaxy-z-fold-7.md, section 3, line 185. No chain line holds it; it fits C12.3's one-driver-at-a-time order.")
outside('KCD7', 16, "GameNative's wrapper for non-Adreno GPUs", '; Adreno is not affected')
hold('KCD8', "out of scope: XDA's report that Qualcomm is considering DirectX 12 for future Snapdragon chips is speculation about chips after the Adreno 830; report 02 itself says nothing is confirmed and the 830 is unlikely to benefit")
hold('KCD9', "a claim that loses: report 02's own correction of 3 Dec (line 117) and the chain (D12.48, L12.9) rule Qualcomm 842.6 out for this phone; folding ArmSX3's ranking adds nothing")
outside('KCD10', '3 or 6', "Ocarina's Full vegetation figure on an Adreno 840", '; staged again as TYD1')
outside('KCD11', 18, "Banana Native's shader warm-up")
hold('KCD12', "a claim that loses: report 06 says no public evidence supports it (line 175), Qualcomm presents mesh shading as new in the next chip generation, and the chain's lists show no mesh shaders in Qualcomm's builds for the 830 (D11.24); GMD14 (p1-gemini2) states 891.14's lack on another A830 phone")
outside('KCD13', 18, "Banana Native's oot-perf barrier work", '; overlaps TWD12')
outside('KCD14', 18, "Banana Native's release notes")
held('KCD15', 'D10.4', "D10.4 holds the firmware history from Samsung's own SM-F966U1 update page, Android 17 / One UI 9 from UEUCCZIH (6 Oct 2026) to UESECZK2 (17 Nov); SamFW's and SamMobile's carrier-model listings (report 07, section 3.2) add no fact the chain uses")
outside('KCD16', 18, "Banana Native's alias memory path")
outside('KCD17', 3, "Anka Native's driver gap")
outside('KCD18', 18, "Banana Native issue #265", '; also a [lead] with no device named')
outside('KCD19', 18, "Banana Native's licence parts")
hold('KCD20', "a [lead] that names no device ('by the runners' notes ... no device named; needs the notes'): a figure not from this phone must name its device, and the notes are not quoted in report 07")
hold('KCD21', "a [lead] that names no device ('no device named; needs the notes'); D12.46 already holds Turnip's heavy spilling, with its devices")
fold_d('KCD22', 12,
       "Anka Native's notes (step 13): Turnip's private-memory size field wraps above 64 KiB: 96,256 bytes round up to 128 KiB, the field becomes 0 and later programs lose their spills; Anka has a standalone reproducer.",
       "[report]",
       "report only: research/07-closing-open-challenges-banana-anka.md, section 3.2, line 211; Anka's step 13 and its reproducer not opened. The mechanism is in Mesa's source at the pin (d6cc2dc2e4), read now: tu_shader.cc lines 3169-3170 set per_fiber_size = util_next_power_of_two(align(bytes, 512)), so 96,256 B becomes 131,072; registers/adreno/a6xx.xml line 3748 gives MEMSIZEPERITEM bits 0-7 with shr 9, at most 130,560 B, so 131,072 encodes as 0. Staged text kept.")
hold('KCD23', "held: staged twin UGD34 (p2-10) says the same from Adreno Neural Fusion's own README (read 4 Dec 2026), a better source than report 07's reading; fold that one")
dec['KCD23'] = {"staged": "KCD23", "action": "held", "same_as": "UGD34",
                "checked": "report only: research/07 section 3.6 table ('Qualcomm says it is supported on Snapdragon 8 Elite Gen 6 and higher'); UGD34 (p2-10) holds the same from the SDK's README, read at its source"}
held('KCD24', 'UGD25', "report 07 section 3.6 says only 'BSD-3-Clause'; UGD25 (p2-10) holds Snapdragon GSR's licence and releases read at its README; the staged repository details (copyright line) could not be opened here")
held('KCD25', 'UGD27', "report 07 section 3.6: 'about 0.9-1.1 ms on an 8 Gen 3' for the two-pass fragment variant; UGD27 (p2-10) holds Qualcomm's own table, 0.905-1.107 ms for that variant, read at the README")
hold('KCD26', "out of scope for the chain: Arm's ASR upscaler is not used or planned by any app or runner of this project (Banana Native uses SGSR 1, S11.4), and report 07's only upscaling job is for Anka Native")
outside('KCD27', 2, "Hookshot, the PC recompile")
outside('KCD28', 18, "frame generation in Banana Native (S18.9)")
outside('KCL1', 18, "frame generation stays off (S18.9, C7.5)", '; it rests on KCD28, also held')
hold('KCO1', "answered at the desk in this run, so not an open item: at Mesa's pin (d6cc2dc2e4) the 24 Nov fix (791d6d0fafe, quirk QCTDD10982019) only doubles per_sp_size (tu_shader.cc line 3175); per_fiber_size still rounds 96,256 B up to 131,072 (lines 3169-3170), and MEMSIZEPERITEM is 8 bits in 512-byte units (a6xx.xml line 3748, at most 130,560 B), so the wrap KCD22 reports stays; the session can stage that reading as a [doc] line beside KCD22. C3.5's report to Mesa is still needed")

# ---------------------------------------------------------------- research-objects-link11 (KT)
for sid in ['KTD2', 'KTD3', 'KTD4', 'KTD5', 'KTD6', 'KTD7', 'KTD9', 'KTD11', 'KTD13', 'KTD15', 'KTD16', 'KTD17', 'KTD18', 'KTD20', 'KTD21', 'KTL1', 'KTL2', 'KTO1']:
    outside(sid, 6, "Ocarina's picture faults in Banana Native", '; not checked at source here')
outside('KTD1', 18, "Keep cave walls' history in Banana Native", '; not checked at source here')
outside('KTD14', 18, "Banana Native's switch list", '; not checked at source here')
outside('KTD22', 18, "Banana Native PR #790", '; not checked at source here')
hold('KTD12', "its home is link 6 (Banana Native's #661 workaround on this phone); this list folds only into links 10, 11, 12, 19 and 20. Checked and ready: research/12-fold7-heat-fix/logs/2026-12-01-233021-fold7-oot-banana-f7.log lines 160 and 164 read '[auto] DM_VK_PUSH_AFTER_SET=1 because driver_id=8' and 'draw path: push descriptors yes (32)', and five stored logs carry the auto line; the 32 push descriptors are already D11.18")
fold_d('KTD8', 11,
       "On an Adreno 840 phone with Qualcomm's 842.44, the driver's native mesh path drew Ocarina's foliage depth-only prepass as glowing white zig-zag spikes (cause open; Banana Native's notes place it inside the driver); since 12 Nov 2026 Banana Native leaves `VK_EXT_mesh_shader` off on Qualcomm's own driver (driver ID 8) unless `DM_VK_MESH=1`, and the compute path then drew every plant at the same 26–29 fps in Kokiri Forest, with Link's house at 50–52 fps against 34–44 (`docs/reference/rendering.md` at `f885e9e7`, 'Depth-only mesh prepass drawn as spikes on Qualcomm's driver').",
       "[other] (an Adreno 840 phone, Qualcomm 842.44)",
       "src: Banana Native clone (4 Dec), git show f885e9e7:docs/reference/rendering.md lines 979-991: symptom (Android, Qualcomm's driver, Adreno 840), 'Cause: open; the evidence points past the mesh stage, inside Qualcomm's driver', 'Default since 2026-11-12' (vka_dev.c, driver ID 8, DM_VK_MESH=1), 842.44, 26-29 fps, 50-52 against 34-44. Staged text kept; 'Ocarina's' added (the section's game). BBD6 (p1-sources, link 18) holds v0.3.54's DM_VK_MESH=0 switch; this line holds the driver fault behind it.")
outside('KTD9', 6, "a Banana Native switch's effect on an Adreno 740", '; not checked at source here')
hold('KTD10', "the cited section (research/objects/01, section 1.4, line 87) says only that Swap2-Native found single-frame flashes of fern shadows and missing grass in Kokiri Forest on Turnip's compute path; the staged device (POCO F7 Ultra), shares (1.3-2.8 %, 0.18 %) and rates come from the runner's raw GitHub note, which cannot be read here. Its home would also be link 12 or 6")
fold_d('KTD19', 11,
       "A fixed fault in Banana Native's Ocarina profile: the fog's light classifier `9e6b00b050e30801` read 0 through every pointer loaded past the pool table's 64th entry, because a merge had brought back a pool-table search cut to 6 steps (a white veil); with the whole search unrolled, two mesh shaders (637 helper calls) aborted Qualcomm's shader compiler (`std::bad_alloc`, about frame 1,800), so the search became a loop the driver does not unroll, and they compile in 7.0 and 7.5 s (Ocarina game note at `f885e9e7`, resolved 8 Nov 2026; the device and driver build are not named).",
       "[doc]",
       "src: Banana Native clone (4 Dec), git show f885e9e7:dm/games/0400486024DEC000/README.md line 358 (the classifier, the 6-step cut, 637 helper calls, std::bad_alloc about frame 1,800, the loop, 7.0 and 7.5 s, resolved 2026-11-08). The staged 'bleached Deku Tree cut scene' is not in that line and is left out; the note names no device or driver build, so the line says so.")

# ---------------------------------------------------------------- research-vulkan-link11-04 (NH)
outside('NHD1', 13, "the Steam Frame beside D13.15", '; not checked at source here')
fold_d('NHD2', 10,
       "Samsung's Sokatoa, a free multi-frame GPU profiler and debugger for Vulkan on Android, launched in March 2026, is built on LunarG's GFXReconstruct and supports Xclipse, Qualcomm and Arm GPUs (Samsung's and LunarG's posts, per the Vulkan track's claims ledger, H-07); Samsung promised to open its source later in 2026. Whether it profiles a retail, non-debuggable app is not stated.",
       "[vendor]",
       "report only: research/vulkan/11 section 6 (line 92: open source 'promised for later in 2026', a free Android GPU profiler that understands Qualcomm GPUs) and research/vulkan/claims-ledger.md row H-07 (launched March 2026, built on GFXReconstruct, Xclipse, Qualcomm and Arm; primary: Samsung and LunarG). The staged 'Eclipse Theia' is in neither and is left out. B10.6 already names Sokatoa as built on GFXReconstruct; D10.34 holds which profilers need a debuggable app.")

# ---------------------------------------------------------------- expert-dolphin-link11 (QK)
PIN = "dolphin@44f6a703cb (expert-src, clean)"
fold_d('QKD1', 19,
       "Dolphin's Vulkan instance (pin 44f6a703cbf2) asks for Vulkan 1.2 when the loader offers it, else 1.1, else 1.0, and logs 'Using Vulkan 1.{}, supported: {}.{}' on `HOST_GPU` (`Source/Core/VideoBackends/Vulkan/VulkanContext.cpp`); its VMA is built for Vulkan 1.2 (`VMA_VULKAN_VERSION 1002000`, `VulkanLoader.h`).",
       "[doc]",
       f"src: {PIN} VulkanContext.cpp lines 205-221 (used_version 1.2, else 1.1, else 1.0; the WARN_LOG_FMT line), VulkanLoader.h line 66. Staged text kept; the pin added. O19.8 uses the log line; no chain line holds the 1.2 ceiling.")
held('QKD2', 'QZD16', "src: VKMain.cpp lines 103-181 (validation check, instance, EnumerateGPUs, surface, VulkanContext::Create, PopulateBackendInfoFeatures). QZD16 (p2-31) holds the load-bearing part, InitDriverDetails() before CreateDevice() and SelectDeviceExtensions(), so a workaround gate can decide the device extensions")
fold_d('QKD3', 19,
       "Dolphin's device extensions (`SelectDeviceExtensions()`, `VulkanContext.cpp`, pin 44f6a703cbf2): the swapchain (required with a surface); `VK_EXT_memory_budget` if present, which turns on VMA's `VMA_ALLOCATOR_CREATE_EXT_MEMORY_BUDGET_BIT`; and, unless `BUG_BROKEN_DEPTH_CLAMP_CONTROL`, `VK_EXT_depth_clamp_control` and then `VK_EXT_depth_range_unrestricted` only if the first was found.",
       "[doc]",
       f"src: {PIN} VulkanContext.cpp lines 653-672 (swapchain required, memory budget optional, the depth pair behind the bug check) and 849-850 (the VMA budget flag). Staged text kept; the pin added.")
hold('QKD4', "no effect on this phone: the depth-clamp path that would need the missing feature structure never turns on with either driver (QKL2), so whether depth-clamp control works without its feature bit is a Dolphin developer's question. Verified: VulkanContext.cpp line 756 device_info.pNext = nullptr, line 805 pEnabledFeatures")
fold_d('QKD5', 19,
       "Dolphin's VMA allocator (pin 44f6a703cbf2, `CreateAllocator()`, `VulkanContext.cpp`) uses `VMA_ALLOCATOR_CREATE_EXTERNALLY_SYNCHRONIZED_BIT` and 64 MiB large-heap blocks (`preferredLargeHeapBlockSize = 64 << 20`), so its device memory grows in 64 MiB blocks.",
       "[doc]",
       f"src: {PIN} VulkanContext.cpp lines 837 and 840. Staged fact kept; 'grows in 64 MiB blocks' is VMA's meaning of that field.")
held('QKD6', 'ED59', "src: FramebufferManager.cpp lines 137-140 (D24_S8 under BUG_BROKEN_D32F_CLEAR), StagingBuffer.cpp lines 149-156 (HOST_VISIBLE and HOST_COHERENT required for every staging buffer under BUG_SLOW_CACHED_READBACK_MEMORY). ED59 (p1-exam, link 19) holds both, uploads included")
held('QKD7', 'ED59', "src: VKTexture.cpp lines 811-815 and 968 (a linear image and vkCmdBlitImage for single-sample readbacks under BUG_SLOW_OPTIMAL_IMAGE_TO_BUFFER_COPY). ED59 (p1-exam, link 19) holds it")
held('QKD8', 'UPD2', "src: git log 4ba37f1d (ad 2026-10-01, cd 2026-10-04, 'VideoCommon: Work around Adreno TEV zero input miscompilation'), eb236466 (merge of PR #14899, 4 Oct 2026); PixelShaderGen.cpp line 1440. UPD2 (p2-29) dates the work-around by the same merge, eb236466 on 4 Oct 2026 (2609-57); the author date 1 Oct adds nothing the chain uses")
hold('QKD9', "out of scope: where the clone's history starts (boundary commit b191c0f7) is a fact about the expert notes' clone, not about Dolphin on this phone")
hold('QKD10', "out of scope: the recipe for adding a Dolphin driver-bug row is for Dolphin's developers; the project builds no Dolphin of its own (C4.2) and has found no Fold 7 driver bug to add")
held('QKD11', 'D19.3', "src: git log 003c61b7 (ad 2026-08-16, cd 2026-09-30, 'Vulkan: Fetch driverVersion'), VulkanContext.cpp line 79. D19.3 holds the fault and D19.2 the release that fixes it; FOLDED.tsv already records QLD3's reading of the same commit")
held('QKD12', 'QVD1', "src: DriverDetails.cpp lines 228-229 (start inclusive, end exclusive, -1 open), VulkanContext.cpp line 1058 (driverVersion cast to double). QVD1 (p2-30) holds the same matcher semantics; D19.4 holds the 0x802bc000 gate")
held('QKD13', 'D19.2', "src: DriverDetails.cpp line 319 ('broken-tev-color-zero'); the change-log wording is the note's [doc]. D19.2 holds the work-around and the release; the analytics name adds nothing for this phone")
hold('QKD14', "out of scope: how Dolphin retired a macOS work-around (98ca6537, 26e58ea3, merged 5e95d5e7, PR #14492) is an example of Dolphin's process, not a fact about this phone; D19.15 and L19.19 hold what #14819 would change here")
held('QKD15', 'QTD33', "src: git log 4fb368cf (ad 2026-10-04, cd 2026-10-31), merge d182533d (1 Nov 2026, PR #14916), not an ancestor of 2609b. QTD33 (p2-29) holds the same commit and refactor")
held('QKD16', 'D19.16', "src: git log f708ac2b (31 Aug 2026, 'VideoCommon: Prefer Vulkan over OpenGL on Linux'), merge 370585aa (7 Oct 2026, PR #14835), fc470915 (20 Apr 2026, 'Remove GLX support'). D19.16 holds that Android lists OpenGL first; QTD14 (p2-29) adds the commit; Linux and GLX do not touch this phone")
held('QKD17', 'QYD23', "src: ShaderGenCommon.cpp GetDiskShaderCacheFileName() (API, type, game ID, ShaderHostConfig bits, '.cache'); BUG_BROKEN_TEV_COLOR_ZERO is read only in PixelShaderGen.cpp line 1440. QYD23 (p2-31) holds the same, with the consequence")
held('QKD18', 'QTD17', "src: Core/Config/MainSettings.cpp lines 59-65 (DEFAULT_CPU_THREAD true on Android) and 243-248 (DEFAULT_PRECISION_FRAME_TIMING false on Android). QTD17 (p2-29) holds the dual-core default and QJD5 (p2-04) the precision timing; 'presentation settings INI-only' not checked")
held('QKD19', 'QYD12', "src: git log c73dde21 (29 Apr 2026, 'Android: Remove HostThreadLock'), an ancestor of 2609b. QYD12 (p2-31) holds the same; D19.60 holds that a fold recreates the game screen")
held('QKD20', 'QWD6', "src: git log f0ef8001 (ad 2026-09-24, cd 2026-10-19), not an ancestor of 2609b. QWD6 (p2-30) holds the commit and that 2609b polls hotkeys for the whole session; the negative 'nothing else adapts to heat or battery' was not checkable by search and is left out")
fold_d('QKD21', 19,
       "The depth-clamp history in Dolphin: `0ace5f5d` (21 Jul 2025) first gated the unrestricted-depth extensions on `!HasBug(BUG_BROKEN_D32F_CLEAR)`, a Qualcomm-only row; `59e9267e` and `0d87f835` (27 Jul 2025, merged `812c6c2e` on 31 Jul, PR #13830) gave AMD's official driver its own `BUG_BROKEN_DEPTH_CLAMP_CONTROL` and widened that row from Windows to every OS; since then Qualcomm's driver is no longer excluded from the path.",
       "[doc]",
       f"src: {PIN} git show 0ace5f5d (the D32F gate), 59e9267e (the gate becomes BUG_BROKEN_DEPTH_CLAMP_CONTROL, an OS_WINDOWS ATI row), 0d87f835 (the row to OS_ALL, 'Official AMD (RADV is unaffected)'), merge 812c6c2e (31 Jul 2025, PR #13830); DriverDetails.cpp lines 168-169 at the pin. Staged text kept; the PR number added.")
hold('QKD22', "out of scope: how Dolphin keeps AMD rows off RADV concerns AMD GPUs; D19.13 and D19.59 already hold the same mechanism for Qualcomm rows and Turnip")
fold_d('QKD23', 19,
       "Dolphin's `VideoBackend::InitBackendInfo()` (pin 44f6a703cbf2, `VKMain.cpp`), which fills the settings screen's feature list, calls `PopulateBackendInfoFeatures()` on a temporary instance without `DriverDetails::Init()`, so its `HasBug()` checks there see whatever an earlier `Init()` left.",
       "[doc]; [inferred] (that the screen's list can then differ from what a running game gets)",
       f"src: {PIN} VKMain.cpp lines 28-57 (temporary instance, EnumerateGPUs, PopulateBackendInfoFeatures, no DriverDetails call). The staged label [inferred] covered the whole line; the code half is read at the source, the consequence stays inferred.")
fold_d('QKD24', 19,
       "Dolphin's `AddExtension(name, false)` returns whether the extension exists and adds it if so; with `&&` the second extension (`VK_EXT_depth_range_unrestricted`, which 'changes the behavior of Vulkan just by being enabled') is added only when `VK_EXT_depth_clamp_control` was (`SelectDeviceExtensions()`), and `VKPipeline.cpp` chains `VkPipelineViewportDepthClampControlCreateInfoEXT` only when `bSupportsUnrestrictedDepthRange` is set (pin 44f6a703cbf2).",
       "[doc]",
       f"src: {PIN} VulkanContext.cpp lines 665-672 (the comment and the && pair); 0d87f835 'VKPipeline: Don't include depth clamp control struct when not supported'. Staged text kept; the pin added.")
fold_d('QKD25', 19,
       "By FauxVkDB's lists for the Adreno 830 (other owners' devices), Qualcomm's stock driver (builds of March and June 2026, Vulkan 1.3.284) has `VK_EXT_depth_range_unrestricted` but not `VK_EXT_depth_clamp_control`; Turnip Gen8 V29, V32 and V39 (and the WN and faux123 Turnips listed) have `VK_EXT_depth_clamp_control` but not `VK_EXT_depth_range_unrestricted`; Qualcomm's app-loaded 891.14 lists both. Mesa at its pin (d6cc2dc2e4) sets `.EXT_depth_clamp_control = true` and lists no unrestricted range for Turnip (`tu_device.cc`).",
       "[8E] (other owners' Adreno 830 devices, on FauxVkDB); [doc] (Mesa)",
       "repo: research/turnip-adreno830/data/a830-vulkan-extensions-by-driver.tsv, rows VK_EXT_depth_clamp_control (stock -, -; 891.14 yes; every Turnip yes) and VK_EXT_depth_range_unrestricted (stock yes, yes; 891.14 yes; every Turnip -); src: Mesa pin tu_device.cc line 335, no depth_range_unrestricted. Corrected: the staged line left out 891.14, which lists both; the other Turnips of the file added.")
hold('QKD26', "out of scope: the order in which Dolphin resets and sets bSupportsUnrestrictedDepthRange is an invariant for Dolphin's developers; QKD3 and QKD24 hold what decides the path on this phone")
fold_l('QKL1', 19, "QYD23, D19.4, D19.2",
       "After a driver A/B in Dolphin (the system driver against Turnip, or a driver update across 0x802bc000), the shader cache made on the other arm is reused, because its file name carries no driver and the colour work-around changes shader text but no host-config bit: delete the game's files in `Cache/Shaders` before judging colours or stutter on the new arm.",
       "follows from QYD23 (p2-31; the cache name, the twin of QKD17, read at the pin) and the gate of D19.4 and D19.2; QKD12's matcher semantics are D19.4's gate. A step for O19.2's driver A/B")
fold_l('QKL2', 19, "QKD21, QKD24, QKD25, L19.21",
       "Dolphin's unrestricted depth range stays off on the Fold 7 with either driver it is planned to use, by other owners' Adreno 830 lists: the stock driver and the listed Turnips each offer only one of the two extensions (QKD25), and Dolphin enables the second only with the first (QKD24); no bug row excludes Qualcomm's driver any more (QKD21). Only Qualcomm's app-loaded 891.14 lists both. So a depth difference between the arms of NFL Street's driver A/B comes from the work-arounds L19.21 names (depth format, reversed depth range), not from this path [inferred]; the phone's own lists are unread (O11.1).",
       "follows from QKD21, QKD24, QKD25. Corrected: the staged line named only D32F against D24_S8 (QKD6) as the source of a depth difference; L19.21 (folded 5 Dec) also names the reversed depth range. 891.14 added, which lists both")
fold_l('QKL3', 19, "QKD1, D19.58, D14.1",
       "Dolphin asks for Vulkan 1.2 at most and builds VMA for 1.2, so any Turnip that loads and reports 1.2 or later gives Dolphin every instance version it asks for; unlike DXVK (D14.1) it has no Vulkan 1.3 gate, and it reads the driver ID from 1.2 on (D19.58) [inferred].",
       "follows from QKD1 and D19.58. The staged mention of QFD9 (another list's line on Turnip's Android strictness) is left out, as the step does not need it")
held('QKO1', 'QZO1', "QZO1 (p2-31) asks the same: whether Dolphin 2609b keeps NFL Street running through a fold and an unfold on the Fold 7; O10.6 asks it for every app")
held('QKO2', 'O11.1', "O11.1 (test 1) already reads the phone's own driver profile (cmd gpu vkjson, a Vulkan capability report), which holds its extension list")

# ---------------------------------------------------------------- expert-dxvk-link11 (VB)
held('VBD1', 'D14.1', "src: dxvk@736e80be src/dxvk has no VkPhysicalDeviceVulkan14Features query (git grep Vulkan14: none). D14.1 holds the Vulkan 1.3 gate and that 1.4 is not checked; the order of the capability queries adds nothing for this phone")
held('VBD2', 'D14.1', "src: dxvk@736e80be dxvk_device_info.cpp lines 787, 791, 801 (the three messages). D14.1 holds the four refusal conditions and the 'Skipping: <reason>' log line they appear in")
held('VBD3', 'VFD5', "src: dxvk@736e80be dxvk_adapter.cpp lines 206 and 294. VFD5 (p2-22, link 14) holds the safe-mode retry and its message; note for that fold: VBD3 adds that the retry came with 60978eb9 (DXVK 3.0) and 2.4.1 tries once")
held('VBD4', 'VFD7', "src: dxvk@736e80be dxvk_device_info.cpp lines 669-686 (s_passiveExtensions, one entry). VFD7 (p2-22) and VMD28 (p2-23) hold it")
held('VBD5', 'D14.28', "src: dxvk@736e80be dxvk_presenter.cpp lines 1982-2006 (isTrustedDriver: ANV, RADV, llvmpipe, Turnip, NVK, Nvidia; others set m_calibrationFailed), from ca53d543 (9 Oct 2026, v3.2). D14.28 holds 'DXVK trusts Turnip's clock calibration, not Qualcomm's'; VMD9 (p2-23) adds the trigger and log line")
hold('VBD6', "out of scope: DXVK's Direct3D 9 vendor masking; no game of this project runs on Direct3D 9 (its twin VCD12 was held for the same reason in p2-15; VKD18 is another twin)")
held('VBD7', 'D14.4', "src: dxvk@736e80be DxvkGpuVendor has Amd, Nvidia, Intel only; workarounds use matchesDriver(VK_DRIVER_ID_QUALCOMM_PROPRIETARY / MESA_TURNIP). D14.4 holds that DXVK tells Turnip (ID 18) from Qualcomm's driver (ID 8); VND8 (p2-24) adds the vendor enum")
held('VBD8', 'ZJD5', "ZJD5 (p2-12) holds the same decoding of 0x80320027 as 0.800.39 in DXVK's 'Found device' line, read at the source; VND8 (p2-24) also")
held('VBD9', 'D14.4', "D14.4 holds that DXVK identifies drivers by driver ID; that a policy line must never switch off a required feature is an invariant for DXVK's developers")
held('VBL1', 'ZJL1', "ZJL1 (p2-12) is the same step: '0.800.39' after Qualcomm's driver name in a DXVK log is the stock 512.800.39")
hold('VBL2', "rests on VBD3, held as VFD5's twin (p2-22, link 14); C14.3 already makes Turnip DXVK's driver and Qualcomm's the fallback, so the step adds little; restage beside VFD5 in link 14 if wanted")
held('VBO1', 'O14.2', "O14.2 asks what DXVK decided on the phone, the driver that ran included, from one DXVK_LOG_LEVEL=info run (S14.1); VNO2 (p2-24) asks the version line")

# ---------------------------------------------------------------- expert-fex-link11 (VT)
for sid in ['VTD1', 'VTD2', 'VTD3', 'VTD4', 'VTL1']:
    outside(sid, 13, "FEX's instruction support", '; not checked at source here')
outside('VTO1', 13, "the CPU flags FEX sees", '; O13.23 already asks for the Features line of /proc/cpuinfo')

# ---------------------------------------------------------------- expert-mesa-link11-01 (WI)
MP = "Mesa pin d6cc2dc2e4 (expert-src, clean)"
hold('WID1', "out of scope: how Mesa's runtime derives the SPIR-V capability set is a compiler internal with no consequence named for these games on this phone (the same reason p2-15 held WOD7). Verified: vk_physical_device_spirv_caps_gen.py lines 28-45, spirv_to_nir.c lines 5059-5068")
hold('WID2', "out of scope in what the chain lacks: KGSL picks GPU addresses and offers one queue priority (WOD7, held out of scope in p2-15); the parts that matter are held: no VK_EXT_physical_device_drm on KGSL (D12.108), emulated timelines (D12.147), per-queue reset status (D12.195). Verified: tu_knl_kgsl.cc lines 332-333, 1964-1976, 2188; tu_device.cc line 381")
held('WID3', 'D12.188', "D12.188 holds that Mesa runs KGSL Turnip in VK_QUEUE_SUBMIT_MODE_DEFERRED because its timelines are emulated, and D12.189 what a deferred submit does")
hold('WID4', "out of scope: KGSL draw-context flags, KHR_display's refusal and the dma-heap or ION requirement are back-end internals (WJD25 in p2-12 holds the dma-heap start); 'no priority' is WOD7's fact, held out of scope in p2-15. Verified: tu_knl_kgsl.cc lines 51-57, 2104-2109, 2117-2137")
fold_d('WID5', 12,
       "Turnip on KGSL offers cached-coherent memory only if a test allocation with `KGSL_MEMFLAGS_IOCOHERENT` and write-back caching keeps those flags (`kgsl_is_memory_type_supported()`, `tu_knl_kgsl.cc`, Mesa pin d6cc2dc2e4); `7395ae7494d` (22 May 2026) made the probe check the flags the kernel echoes back, because some KGSL versions silently strip unsupported flags instead of failing.",
       "[doc]",
       f"src: {MP} tu_knl_kgsl.cc lines 675-692 (the echo check and its comment) and 2205-2207 (IOCOHERENT with KGSL_CACHEMODE_WRITEBACK); git log 7395ae7494 (22 May 2026, 'tu/kgsl: Fix memory type support detection for unsupported flags'). Reworded from the staged 'write-back allocation works' to what the probe does. Twin in part: QED9 (p2-21, expert-link13) names the same probe without the fix; O12.21 asks the phone's answer.")
fold_d('WID6', 12,
       "Turnip on KGSL takes its GPU address-space size (`va_size`, which is also its `sparseAddressSpaceSize`) from `KGSL_PROP_GPU_VA64_SIZE`, and when that property is missing but virtual buffers work it assumes the 256 GiB region from 0x4000000000 (`tu_knl_kgsl_load()`, Mesa pin d6cc2dc2e4).",
       "[doc]",
       f"src: {MP} tu_knl_kgsl.cc lines 2212-2220, tu_device.cc line 1221. Trimmed: 'is_perf_cntr_selectable false, so no VK_KHR_performance_query on KGSL' is D12.152; the suspend count of 0 is left out (no use here). O12.21 asks the phone's address-space size.")
fold_d('WID7', 12,
       "Turnip's KGSL timestamp waits (`kgsl_timestamp_error()`, `tu_knl_kgsl.cc`, Mesa pin d6cc2dc2e4): `ETIMEDOUT` returns `VK_TIMEOUT`; `EDEADLK`, `EPROTO` (the device faulted since the last check) and `ENOENT` (the context was detached) mark the device lost with 'KGSL timestamp <operation> failed: context …, timestamp …, errno …'; any other error returns `VK_ERROR_UNKNOWN` without losing the device.",
       "[doc]",
       f"src: {MP} tu_knl_kgsl.cc lines 897-913, the wait at line 952 ('wait'). Trimmed: the reset-status half ('GPU faulted or hung', innocent resets) is D12.195.")
held('WID8', 'D12.195', "D12.195 holds it: hangs reported at the next wait, not the submit, and the log lines 'GPU faulted or hung' and 'submit failed'; WID7 adds the timestamp-wait line")
held('WID9', 'D12.199', "src: tu_knl.cc lines 62-68, tu_device.cc lines 1794-1811 (preferred_uncached_as_cached_index). D12.199 holds the drirc option and what it does")
held('WID10', 'D12.201', "src: git log 118ec7f45b1 (cd 2026-08-25), df911094d36 and cc656a6ce1e (cd 2026-11-12). D12.201 and D12.145 hold all of it")
fold_d('WID11', 12,
       "On KGSL `tu_knl_kgsl_load()` sets Turnip's heap size (`tu_get_system_heap_size()`) before it reads `va_size`, so that function's cap at the address-space size never applies there and the heap is Mesa's RAM heuristic alone; the budget Turnip reports is the heap or 90 % of available system memory plus what the device already uses, whichever is less (`tu_get_budget_memory()`, `vk_physical_device_heap_budget()`; Mesa pin d6cc2dc2e4).",
       "[doc]",
       f"src: {MP} tu_knl_kgsl.cc line 2196 (heap) before lines 2212-2220 (va_size); tu_device.cc lines 2161-2172 (the va_size cap) and 2175-2188 (0.9); vk_physical_device.h lines 190-221. Trimmed: the 25/50/75 % rule and 11,327 MiB are D12.148, the 90 % budget in words D15.7. Refines D12.148, which says the heap is 'capped by the GPU's address space'.",
       marks=[{"id": "D12.148", "how": "refined", "note": "on KGSL the heap is set before va_size is read, so no address-space cap applies"}])
fold_d('WID12', 12,
       "Turnip fails `vkAllocateMemory` with `VK_ERROR_OUT_OF_DEVICE_MEMORY` ('Out of heap memory') when the allocation would take the heap's tracked usage past the heap size (`tu_add_to_heap()`, `tu_device.cc`, Mesa pin d6cc2dc2e4); since `a5b7ecdf797` ('tu: Track heap budget across instances', landed 25 Nov 2026) that usage is counted across all of a process's Vulkan instances, where before it was counted per instance.",
       "[doc]",
       f"src: {MP} tu_device.cc lines 3586-3596 (vk_memory_budget_try_add, 'Out of heap memory'); git show a5b7ecdf797 (ad 2026-11-23, cd 2026-11-25; 'We used to track heap budget per heap inside each instance ... needs to be tracked across instances'). The staged 'process-wide counter, moved into Mesa's runtime' reworded to the commit's own words.")
held('WID13', 'D12.149', "D12.149 holds heap_memory_percent: 0.0 to 1.0, 0 = the heuristic, added 1 Jun 2026")
held('WID14', 'D12.142', "D12.142 holds deviceID = chip id and vendor 0x5143 unless drirc forces another (tu_device.cc lines 1335-1337), D12.108 the 1.4 apiVersion; the 52.08 ns timestamp period equals the stock driver's (D11.21)")
fold_d('WID15', 12,
       "Upstream Turnip's limits at Mesa's pin (d6cc2dc2e4; `tu_device.cc`, `tu_common.h`): `maxUniformBufferRange` 0x10000, `minUniformBufferOffsetAlignment` 64, `minStorageBufferOffsetAlignment` 4, `maxPushConstantsSize` 256, `maxPushDescriptors` 32, `nonCoherentAtomSize` 64, `sparseAddressSpaceSize` equal to `va_size`; it exposes no `VK_EXT_shader_object`, `VK_EXT_mesh_shader` or device-generated commands. V30's own values are unread.",
       "[doc]",
       f"src: {MP} tu_device.cc lines 1212, 1217, 1221, 1289, 1290, 1329, 1392; tu_common.h lines 87, 88, 119; no shader_object, mesh_shader or generated_commands in tu_device.cc's extension table. Against D11.21 (the stock .39: uniform alignment 256 B, storage 64 B). VND7 (p2-24) overlaps on maxPushConstantsSize only.")
held('WID16', 'D12.110', "src: freedreno_devices.py lines 1421-1428 (a8xx_base: supports_double_threadsize False, texel 2^29-1, storage 2^31-1) and 1576 (the A830's templates). D12.110 and D12.9 hold the 64-lane result; the texel and storage limits change nothing on this phone")
held('WID17', 'D12.101', "D12.101 holds the pipeline-cache UUID's inputs and that any Turnip build change empties the cache; L12.28 the consequence")
fold_d('WID18', 12,
       "Mesa `baa85bd0782` ('tu/kgsl: Fix single-queue timestamp waits in wait_any', authored 15 Nov, landed 21 Nov 2026), the 21 Nov repair of D12.69, fixes `kgsl_syncobj_wait_any()` using an uninitialised `poll_fds` vector when it waits on single-queue timestamps without sync files, which let the compiler take the `poll()` path with no files; like the 8 Oct fixes `e984ef294ea` and `1da50a1b940`, it carries 'Assisted-by: LLM'.",
       "[doc]",
       f"src: {MP} git show baa85bd0782 (message read in full; Fixes: 9c808043f350 'tu: KGSL backend rewrite'; MR 46332), e984ef294ea and 1da50a1b940 (cd 2026-10-08, both 'Assisted-by: LLM'). D12.10 holds the 8 Oct fixes' release, D12.69 which builds lack the repair; this adds what the repair fixes.")
fold_d('WID19', 12,
       "At Mesa's pin (d6cc2dc2e4) Turnip's `queue_submit()` (`tu_queue.cc`) takes `submit_mutex` and leaves it held on three early error paths: a failed `tu_insert_dynamic_cmdbufs()` returns at once, a failed `tu_submit_create()` jumps past every unlock and returns the earlier `VK_SUCCESS`, and a failed patchpoint resolve jumps to the exit without unlocking; after such a failure (out of memory) the next submit on that device would deadlock.",
       "[doc]; [inferred] (the deadlock)",
       f"src: {MP} tu_queue.cc line 439 (lock), 444-447 (return), 459-460 (goto fail_create_submit), 462-473 (goto out), 569-571 and 598-599 (the only unlocks), 604-611 (out and fail_create_submit unlock nothing). Staged text kept; the pin added. Upstream slip, reported nowhere.")
fold_d('WID20', 12,
       "On KGSL Turnip sets its 32-bit chip id from `KGSL_PROP_DEVICE_INFO` (no fuse bits) and finds its device entry in `fd_dev_recs[]` by exact id, then by a patch wildcard, then by both again ignoring the fuse bits (`dev_id_compare()`, `freedreno_dev_info.c`, Mesa pin d6cc2dc2e4); the Adreno 830 entry lists 0xffff44050000, 0xffff44050001 and 0x44050001, so both chip revisions, 0x44050000 and 0x44050001, find it. `85dea57e567` ('freedreno: prefer the entry that names a chip id exactly', authored 15 Sep, landed 25 Nov 2026) makes exact entries sort first.",
       "[doc]",
       f"src: {MP} tu_knl_kgsl.cc lines 2144 and 2178; freedreno_dev_info.c lines 25-65 (rules a to d); freedreno_devices.py lines 1570-1573; git log 85dea57e567 (ad 2026-09-15, cd 2026-11-25). D12.168 holds the entry; this adds the matching, so D11.46's two revisions both resolve to it.")
held('WID21', 'D17.15', "src: freedreno_dev_info.py lines 350-390 (any property name; 'Invalid feature' and exit(1) otherwise). D17.15 holds the mechanism and its failure mode; quirk names and the non-overridable top-level sizes add nothing for S17.21")
fold_d('WID22', 12,
       "Mesa (pin d6cc2dc2e4, `freedreno_devices.py`) builds the Adreno 830 from `a8xx_gen1`, with the A810, A812 and A825 (`reg_size_vec4` 96, quirk QCTDD10982019 on), while the A829, the A840 and the X2-45, X2-85 and X2-90 take `a8xx_gen2` (`reg_size_vec4` 128, `has_fs_tex_prefetch` False, QCTDD10982019 off); all are CHIP A8XX, so code tested on an A840 or an X2 part does not cover the A830's own properties.",
       "[doc]; [inferred] (the coverage)",
       f"src: {MP} freedreno_devices.py lines 1467-1497 (a8xx_gen1, a8xx_gen2) and the entries at 1527-1698. Corrected: the staged line listed has_salu_int_narrowing_quirk as a gen1 property; both templates set it, so it is left out. With D11.35 and D11.38; weighs against Turnip results from 840 or X2 devices (D12.15).")
held('WID23', 'D12.168', "D12.168 holds the A830 entry (12 MiB GMEM, 6 CCUs, 3 slices, 96x32 tiles, 32 KiB compute shared memory, wave granularity 2); the tile maximum, 32 VSC pipes and fibers_per_sp (freedreno_devices.py lines 1582-1587) add nothing the chain uses")
fold_d('WID24', 12,
       "On the Adreno 830 Mesa (pin d6cc2dc2e4) sets quirk `QCTDD10982019`, under which Turnip doubles the per-wave private memory ('Hw calculates pvtmem address using wave128'; `791d6d0fafe`, 24 Nov 2026, D12.11's fix in Mesa's own terms), and quirk `QCTDD12766770`, which keeps R8G8 images out of the generic clear because a fast clear of them 'may lead to a GPU fault' (`use_generic_clear_for_image_clear()`, `tu_clear_blit.cc`).",
       "[doc]",
       f"src: {MP} freedreno_devices.py lines 1480 (gen1 QCTDD10982019) and 891 (a8xx_vpc_cache_lg QCTDD12766770); freedreno_dev_info.h line 596; tu_shader.cc line 3175; tu_clear_blit.cc lines 4461-4465 (its comment names A7XX); git log 791d6d0fafe (cd 2026-11-24).")
held('WID25', 'D12.73', "src: freedreno_devices.py line 878 (has_sw_fuse in a8xx_vpc_cache_lg). D12.73 holds the same rule in V30's source (ray queries only if KGSL reports the fuse on) and the probe's reading")
fold_d('WID26', 12,
       "Mesa's named Qualcomm quirks (`QCTDD…`, tested with `FD_QUIRK()` or `IR3_QUIRK()`) came with `a3c6dff67a6` ('freedreno: Add device quirks section', Rob Clark, authored 28 Jul, landed 23 Sep 2026); Turnip builds based on Mesa main before that, V30 (25 Apr 2026) among them, name their workarounds the older way, as `*_quirk` properties.",
       "[doc]; [inferred] (V30, by its base date)",
       f"src: {MP} git log a3c6dff67a6 (author Rob Clark, ad 2026-07-28, cd 2026-09-23). Corrected: the staged 'builds based on Mesa before August 2026' used the author date; it landed on 23 Sep. 'Carry the same workarounds' narrowed: later quirks such as QCTDD10982019 (24 Nov) are not in older builds at all.")
fold_d('WID27', 12,
       "Mesa's A830 properties (`9da2ebf09c0`, landed 17 Feb 2026) had a wrong `reg_size_vec4` on `a8xx_gen1` until `36109534948` ('tu: fix reg size for a8xx_gen1', authored 23 Feb, landed 20 Mar 2026), and wrong VPC position-cache sizes until `901c006e67b` ('freedreno/common: fix A8XX VPC position cache size typos', 20 Nov 2026); a wrong property gives a silent misrender, not an error. So V30 (base 25 Apr 2026) has the register fix and, like V38 and V39 (bases 19 Oct and 7 Nov), lacks the VPC fix.",
       "[doc]; [inferred] (the silent misrender; V30, V38 and V39 by their base dates, D12.60, D12.69)",
       f"src: {MP} git log 9da2ebf09c0 (cd 2026-02-17), 36109534948 (ad 2026-02-23, cd 2026-03-20), 901c006e67b (cd 2026-11-20). The builds' half moved from the staged Belongs to cell into the line, labelled inferred. D12.67 holds the VPC fix's stable trailer.")
fold_l('WIL1', 12, "WID7, D12.195, D12.36",
       "A `DEVICE_LOST` in GTA V on Turnip can be sorted from the log alone: 'GPU faulted or hung' (a reset charged to one of the game's contexts), 'KGSL timestamp … failed' with EDEADLK, EPROTO or ENOENT (a fault or a detached context seen at a wait), or 'submit failed'; an innocent reset caused by another app does not lose the device [inferred]. Read these lines before any TU_DEBUG A/B (C12.7, S12.8).",
       "follows from WID7 and D12.195 (the strings, read at the pin) and D12.36 (a DEVICE_LOST in sysmem on another 8 Elite phone)")
fold_l('WIL2', 12, "D12.148, WID11, WID12, D11.21, L15.16",
       "On Turnip a game's GPU allocations fail with VK_ERROR_OUT_OF_DEVICE_MEMORY once the process's tracked usage would pass the heap, 11,327 MiB on this phone (75 % of its 15,103 MiB, with no address-space cap on KGSL: D12.148, WID11), about 3.7 GiB below the stock driver's 15,103 MiB heap (D11.21) [inferred]; free memory is the nearer limit in practice (L15.16).",
       "follows from D12.148, WID11 and WID12; 15,103 - 11,327 = 3,776 MiB. Trimmed: 'confirms the probe's heap came from Turnip's code' is D12.148's own refinement of D12.56")
held('WIL3', 'L12.46', "L12.46 and D12.201 hold it: builds based before 12 Nov 2026 run on KGSL without the rollover workaround, V30, V38 and V39 among them")
held('WIL4', 'D12.142', "D12.142 and L12.36 hold it: the probe's 0x0001 is the low 16 bits of 0x44050001, set below DXGI's copy or by a DXVK option, and a Vulkan read settles the revision (O11.1)")
held('WIO1', 'O12.21', "O12.21 asks what KGSL reports to Turnip on the phone (cached-coherent memory, address space, fuse) from a TU_DEBUG=startup run in a GameNative container; the full deviceID is O11.1's and L12.36's read")

# ---------------------------------------------------------------- write
missing = [s for s in order if s not in dec]
assert not missing, missing
extra = [s for s in dec if s not in rows]
assert not extra, extra
kind_rank = {'D': 0, 'L': 1, 'C': 2, 'O': 3}
out = sorted(order, key=lambda s: (kind_rank[rows[s]['kind']], order.index(s)))
with open(OUT, 'w') as f:
    for s in out:
        f.write(json.dumps(dec[s], ensure_ascii=False) + '\n')
from collections import Counter
print(Counter(d['action'] for d in dec.values()), len(dec))
