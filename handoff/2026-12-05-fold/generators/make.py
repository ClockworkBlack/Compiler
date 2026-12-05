import json, rows
R = rows.load('/tmp/claude-0/s/413540291416/scratchpad/fold/p2-12-rows.txt')
MP = "Mesa pin d6cc2dc2e4 (expert-src/mesa)"
out = []
def src(i): return R[i][4]
def D(i, link, fact, label, checked, marks=None, source=None):
    d = {"staged": i, "action": "fold", "link": link, "kind": "D",
         "cells": {"fact": fact, "label": label, "source": source or src(i)}, "checked": checked}
    if marks: d["marks"] = marks
    out.append(d)
def Dparts(i, link, parts, checked, marks=None):
    d = {"staged": i, "action": "fold", "link": link,
         "parts": [{"kind": "D", "cells": {"fact": f, "label": l, "source": src(i)}} for f, l in parts], "checked": checked}
    if marks: d["marks"] = marks
    out.append(d)
def held(i, same, checked): out.append({"staged": i, "action": "held", "same_as": same, "checked": checked})
def hold(i, reason): out.append({"staged": i, "action": "hold", "reason": reason})
L_, O_, E_ = [], [], []
def L(i, link, frm, therefore, checked, marks=None):
    d = {"staged": i, "action": "fold", "link": link, "kind": "L", "cells": {"from": frm, "therefore": therefore}, "checked": checked}
    if marks: d["marks"] = marks
    L_.append(d)
def O(i, link, missing, how, needs, expect, decides, checked):
    O_.append({"staged": i, "action": "fold", "link": link, "kind": "O",
               "cells": {"the missing data": missing, "how to get it": how, "needs": needs, "we expect": expect, "it decides": decides}, "checked": checked})
def LH(i, same, checked): L_.append({"staged": i, "action": "held", "same_as": same, "checked": checked})
def LHo(i, reason): L_.append({"staged": i, "action": "hold", "reason": reason})
def OH(i, same, checked): O_.append({"staged": i, "action": "held", "same_as": same, "checked": checked})
def E(eid, col, old, new, why): E_.append({"edit": eid, "column": col, "old": old, "new": new, "why": why})

# ---------------- WJ (expert/mesa, link 11-02) ----------------
hold("WJD1", "out of scope: the A829's TODO and an a6xx_gen1_low quirk move; nothing in it touches the Adreno 830's entry (checked at the pin: freedreno_devices.py, 15d4459ec6d)")
D("WJD2", 11, "Mesa's glossary: a chip id is the kernel's GPU identifier, 64-bit from drm/msm and 32-bit from KGSL; on msm it holds `core.major.minor.patch` plus a fuse id.", "[doc]",
  "report only: expert/mesa/10, \"Terms\". Agrees with D11.46 and D12.168 (KGSL 0x44050001, msm 0xffff4405000x).")
D("WJD3", 12, "Mesa's Vulkan runtime (pin `d6cc2dc2e4`) reads `MESA_VK_ABORT_ON_DEVICE_LOSS` (`vk_device.c`, `vk_queue.c`), which turns the first device loss into an abort, and `MESA_VK_MAX_TIMEOUT` (`vk_sync.c`), which turns an endless wait into a device loss; both are plain environment options, read in release builds too.", "[doc]",
  "src: " + MP + ": src/vulkan/runtime/vk_device.c line 448 and vk_queue.c line 137 (MESA_VK_ABORT_ON_DEVICE_LOSS, debug_get_bool_option, not behind DEBUG); vk_sync.c line 311 (MESA_VK_MAX_TIMEOUT). Staged text as is, the pin named.")
hold("WJD4", "out of scope: TU_BREADCRUMBS is compiled out and is a Linux-board developer tool (its stdin prompt); no package the phone runs can use it")
hold("WJD5", "out of scope: a developer switch (the stale-register stomper) and Mesa's A750 CI note; not for a game session on this phone")
D("WJD6", 12, "Mesa's crash-dump tools (`crashdec` on drm/msm's devcoredump, the kernel's rd and hangrd files) serve the msm kernel only, and nothing in Mesa's tree reads a KGSL crash dump; so on the phone a Turnip GPU hang most likely leaves only the reset status and errno [inferred]; whether an unrooted adb shell can read any KGSL crash state is unknown [lead].", "[doc]; [inferred]; [lead]",
  "report only: expert/mesa/11, section 10; at the pin src/freedreno/decode/crashdec.c decodes drm/msm devcoredump traces (its header comment) and can write them out in KGSL's snapshot format (snapshot.h, 'Based on kgsl_snapshot.h'), but nothing under src/freedreno parses a KGSL dump; replay.c's KGSL mode replays recorded command streams, not crash state. Label made the weakest of its parts: the adb question is [lead].")
held("WJD7", "D12.104", "src: Mesa pin tags 26.0-26.3-branchpoint dates agree; D12.104 holds the branch points, D12.96 (WKD20) the release calendar with 26.3.2, 26.3.3 and 27.0.")
D("WJD8", 12, "Mesa 26.0 has Turnip's gen8 support (`a9f05399ae4`, landed 20 Jan 2026), but every 26.0 release (26.0.0 to 26.0.8) lists the Adreno 830 only as `GPUId(chip_id=0x44050000, name=\"FD830\")` under the comment \"Totally fake, just to get cffdump to work\"; the A830's real entries (`0xffff44050000` and, for KGSL, `0x44050001` \"Adreno (TM) 830\") first appear in 26.1. So a 26.0 Turnip most likely does not match a KGSL A830 that reports 0x44050001 [inferred].", "[doc]; [inferred]",
  "src: " + MP + " with its release tags: git tag --contains a9f05399ae4 gives 26.0-branchpoint and mesa-26.0.0; `git show mesa-26.0.8:src/freedreno/common/freedreno_devices.py` has only the 'Totally fake' FD830 entry; mesa-26.1.0 has the 0xffff44050000 and KGSL 0x44050001 entries. Corrected: the staged 'Mesa 26.0 is the first release that can start the Adreno 830' does not follow from the source (gen8 code yes, the A830's entry no).",
  marks=[{"id": "D12.7", "how": "refined", "note": "26.0 lists the A830 only as a fake cffdump entry (0x44050000); the real entry is first in 26.1"}])
D("WJD9", 12, "Only Mesa 26.0.x forces `TU_DEBUG_FLUSHALL` on A8xx (`tu_env.debug |= TU_DEBUG_FLUSHALL` in `tu_device.cc` at mesa-26.0.8): its removal `9931034dca0` (landed 20 Apr 2026) was picked into the 26.1 branch as `188d248654` and is in mesa-26.1.0-rc2, so 26.1.0 and later do not flush after every draw; the A830's own properties (`9da2ebf09c0`) are first in 26.1.", "[doc]",
  "src: " + MP + " with its release tags: mesa-26.0.8 tu_device.cc has the forced FLUSHALL; 188d248654 (cherry-pick of 9931034dca0) is in mesa-26.1.0-rc2 and mesa-26.1.0. Corrected: the staged 'first in 26.2' and 'every 26.0 or 26.1 Turnip flushed after every draw' are wrong for 26.1 (ancestry against the branch point misses the pick); D12.8 (26.1.0's notes: no more forced flushall) is right. expert/mesa/12 section 4 needs the same correction.",
  marks=[{"id": "D12.8", "how": "refined", "note": "confirmed at the tags: only 26.0.x forces flushall; the removal reached 26.1.0-rc2 as a pick"}])
held("WJD10", "D12.145", "src: " + MP + ": 118ec7f45b1 in 26.3-branchpoint and mesa-26.3.0/26.3.1; df911094d36 and cc656a6ce1e landed 12 Nov 2026, in no release tag, each with only 'Assisted-by: LLM'; also not on origin/26.3 or origin/staging/26.3 in the 5 Dec clone (64d51cb791). D12.145 (the flag dropped until df911094d36, main only) and D12.116 (cc656a6ce1e carries no trailer) hold it.")
held("WJD11", "D12.116", "src: " + MP + ": 2ce86eedc5d's body says 'Fixes e.g. \"Conan Exiles\" game.', not a trailer the pick script's IS_FIX pattern (hex hash) matches; D12.116 holds it, D12.12 the main-only fix.")
held("WJD12", "D12.132", "src: " + MP + " with its release tags: 5b2db4b8e3e carries 'Fixes: f448ad3adf7'; its picks 25248e6de63 (in mesa-26.3.0 and 26.3.1) and 2d2b3a986e8 (in mesa-26.2.7 and 26.2.8) ARE in the pinned clone's tags, so the staged parenthetical 'the picks are not in the pinned clone' is wrong. D12.132 already holds the corrected fact (picked into 26.3.0 and 26.2.7).")
D("WJD13", 12, "Mesa commits on `main` from 1 Oct to 30 Nov 2026 under `src/freedreno/` that name A8xx, gen8, the A830 or KGSL and carry a `Fixes:` trailer naming a commit (checked at the pin `d6cc2dc2e4`): `901c006e67` (A8XX VPC position cache typos, 20 Nov), `5b2db4b8e3` (A8XX buffer descriptors, 4 Nov), `baa85bd078` (KGSL single-queue waits, 21 Nov), `31f1ceddff` (KGSL, A635 macrotile mode, 2 Nov) and two drm-shim fixes, `63feb84b01` and `9a10382cec` (25 Nov). `a1e9f88842` (KGSL capture/replay, 22 Oct) has a `Fixes:` line that names dEQP tests, not a commit, which Mesa's pick script does not match.", "[doc]",
  "src: " + MP + ": git log -1 of each commit (dates are commit dates); Fixes: lines read; bin/pick/core.py IS_FIX = '^\\s*fixes:\\s*([a-f0-9]{6,40})', so a1e9f88842's 'Fixes:' followed by test names on the next lines is not a nomination. Corrected: the staged list counted a1e9f88842 as carrying a Fixes trailer.",
  marks=[{"id": "D12.67", "how": "partly replaced", "note": "'only a VPC typo fix has a stable trailer' is wrong as written: 5b2db4b8e3, baa85bd078 and 31f1ceddff carry Fixes: too; it holds for the fixes not yet released or staged (WJL2); the SnapAlloc and GMEM parts stand"}])
held("WJD14", "D12.99", "report only, and at the pin: src/freedreno/ci has no A8xx job and the KGSL build is compile-only; D12.99 holds it (and D12.91/D12.92 from WKD15). The 'tested only on its author's device' is the same fact's consequence.")
D("WJD15", 12, "Turnip's KGSL back end in 2026, by landing date on Mesa main: probes that check what the kernel did, `f23e88108d4` (sparse, 16 Mar) and `7395ae7494d` (memory types, 22 May); `75fad9e2c4e` UBWC 5 and 6 (2 Apr); `9f955af118d` dma-buf fd leak (24 Jul); the sync rework `9dea49d1334`, `1da50a1b940`, `e984ef294ea` (8 Oct) and its repair `baa85bd0782` (21 Nov); `a1e9f888421` capture/replay address collisions (22 Oct); `e4415d24616` calibrated timestamps (11 Nov); `b10b47de3d9` the 256 GiB VA fallback (20 Nov); `458b5869369` Perfetto clock sync (23 Nov).", "[doc]",
  "src: " + MP + ": git log -1 --format=%cd of each of the 13 commits matches the dates. Staged text as is ('on Mesa main' added). Twins: WZD4 (the rework and repair dates), D12.107 (e4415d24616, from WUD10), D12.69.")
hold("WJD16", "out of scope: a count of AI-trailered commits to tu_knl_kgsl.cc says nothing about running these games on this phone; D12.99 already says no CI runs KGSL")
held("WJD17", "D12.109", "src: " + MP + ": tu_device.cc get_device_extensions() and tu_get_features() gate maximal_reconvergence and quad_control on has_getfiberid; 64adb6a1bf7 landed 8 Nov. D12.109 holds that Turnip exposes maximal reconvergence, D12.110 the getfiberid gate, D12.165 the 26.3.1 pick.")
held("WJD18", "D12.165", "src: " + MP + " with its tags: 64adb6a1bf7 carries 'Fixes: 825523d2eac'; its pick 01fdb126c01 is in mesa-26.3.1 (so in the pinned clone, contrary to the staged parenthetical). D12.165 lists 'tu: Advertise VK_KHR_shader_maximal_reconvergence' among 26.3.1's lines.")
D("WJD19", 12, "ir3's per-shader statistics are defined in `src/util/shader_stats.xml` (for example \"Max Waves Per Core\", shown as MaxWaves, and \"STP Count\"), and Turnip returns them through `tu_GetPipelineExecutableStatisticsKHR()` (`tu_pipeline.cc`, Mesa `d6cc2dc2e4`), so any Vulkan tool that reads pipeline executable statistics gets them.", "[doc]",
  "src: " + MP + ": src/util/shader_stats.xml (Max Waves Per Core, STP Count); tu_pipeline.cc line 5253 tu_GetPipelineExecutableStatisticsKHR. Folded the first sentence only: the exemplar commit 9e285a37f99's scheduler thresholds are a compiler detail with no use here.")
D("WJD20", 12, "Mesa's Android allow list (`src/vulkan/util/vk_extensions.py`, pin `d6cc2dc2e4`): with `android-strict`, every extension whose name starts `VK_KHX`, `VK_KHR`, `VK_GOOGLE` or `VK_ANDROID` is hidden unless `ALLOWED_ANDROID_VERSION` lists it at or below the build's API level; EXT and vendor extensions always pass. Levels at the pin: `load_store_op_none`, `maintenance5`, `maintenance6` 35; `maintenance7`, `pipeline_binary`, `compute_shader_derivatives` 36; `robustness2`, `maintenance8`, `maintenance9`, `maintenance10`, `unified_image_layouts`, `depth_clamp_zero_one` 37 (`078f58e7252`, landed 25 Mar 2026); `VK_KHR_performance_query` is commented out.", "[doc]",
  "src: " + MP + ": src/vulkan/util/vk_extensions.py (ALLOWED_ANDROID_VERSION, the prefix test in the android-strict filter, the 35/36/37 entries, performance_query commented out); 078f58e7252 commit date 25 Mar 2026. Staged text as is, the pin named. Adds the prefix rule and levels 36-37 to D12.136.",
  marks=[{"id": "D12.136", "how": "refined", "note": "the prefix rule (KHX/KHR/GOOGLE/ANDROID filtered, EXT and vendor pass) and the level-36 and level-37 lists"}])
D("WJD21", 14, "DXVK at its pin (`736e80be`) requires `khrLoadStoreOpNone`, `khrMaintenance5`, `khrMaintenance6` and `khrSwapchain` (`ENABLE_EXT(..., true)` in `src/dxvk/dxvk_device_info.cpp`) and otherwise refuses the device with \"Device does not support required feature '…' (extension: …)\"; `khrMaintenance7` to `11` are optional.", "[doc]",
  "src: DXVK pin 736e80be (expert-src/dxvk): dxvk_device_info.cpp ENABLE_EXT rows (the four required, maintenance7-11 false); the message at lines 791-794 (the extension clause added). Robustness2 there is EXT_robustness2, which passes Mesa's Android filter (WJD20).",
  marks=[{"id": "D14.2", "how": "refined", "note": "the four required extension rows by name and the refusal message"}])
held("WJD22", "D12.134", "src: " + MP + ": meson.options android-strict default true ('Disabling may cause CTS failures'); docs/android.rst -Dplatform-sdk-version=34. D12.134 holds the default, D12.87 (from WKD8) the docs' 34.")
held("WJD23", "D12.133", "src: " + MP + ": tu_knl.cc opens /dev/kgsl-3d0 before the DRM scan (ENOENT -> VK_ERROR_INCOMPATIBLE_DRIVER); freedreno_devices.py has the KGSL 0x44050001 entry. D12.133 (opens /dev/kgsl-3d0, KGSL back end) and D12.168 (the 0x44050001 entry) hold both parts.")
D("WJD24", 12, "On KGSL each Turnip command submit is one `IOCTL_KGSL_GPU_COMMAND` with `KGSL_CMDBATCH_SUBMIT_IB_LIST` and at most one syncpoint; all waits are folded into one, sync files merged as \"tu_sync\" (`tu_knl_kgsl.cc`, Mesa `d6cc2dc2e4`); sparse bind submits use `IOCTL_KGSL_GPU_AUX_COMMAND` instead.", "[doc]",
  "src: " + MP + ": tu_knl_kgsl.cc (IOCTL_KGSL_GPU_COMMAND with KGSL_CMDBATCH_SUBMIT_IB_LIST, one syncpoint, sync_merge 'tu_sync'; bind submits through IOCTL_KGSL_GPU_AUX_COMMAND). Narrowed to command submits, as bind submits take the other ioctl.")
D("WJD25", 12, "Turnip's KGSL start (Mesa `d6cc2dc2e4`, `tu_knl_kgsl.cc`): it opens `/dev/dma_heap/system`, else `/dev/ion`, and only warns if neither opens (\"Unable to open neither %s nor %s, VK_KHR_external_memory_fd would be unavailable\"); a missing trap-base property falls back to `0x1fffffffff000`.", "[doc]",
  "src: " + MP + ": tu_knl_kgsl.cc (the dma_heap/ion open and warning; the trap-base fallback). Narrowed: the UBWC-version failure is left out, as D12.166 holds the UBWC versions.")
held("WJD26", "D12.133", "src: " + MP + ": src/vulkan/vulkan-android.sym exports only HMI; D12.133 holds it word for word.")
hold("WJD27", "out of scope: Mesa's route for upstreaming a KGSL change; no Turnip patch is planned here (the slice's own note)")
hold("WJD28", "out of scope: a re-read warning for a later Mesa pin (the extension generator rework); the allow-list facts of WJD20 are at the pin")
held("WJD29", "D7.29", "report only: expert/mesa/15, 'In flux at the pin'. D7.29 holds the Android 17 custom-driver crash in libadrenotools (SIGILL in libdl.so), with the newer reading that the Android base decides; D16.5 holds GameNative's #2520.")
L("WJL1", 12, "D12.145, D12.116, D12.97, D12.105",
  "No Mesa release up to 26.3.1 applies the firmware rollover workaround on KGSL: the workaround itself (`118ec7f45b1`) is in 26.3 (D12.105), but its KGSL repairs `df911094d36` and `cc656a6ce1e` (12 Nov 2026) are on main only and carry no trailer the pick script reads (D12.145, D12.116, D12.97), so they reach a release only with 27.0 unless someone picks them by hand; until then only a Turnip built from main after 12 Nov 2026 has its working form [inferred].",
  "src: " + MP + " and the 5 Dec clone: neither repair is on origin/26.3 or origin/staging/26.3 (64d51cb791). Re-grounded on chain lines (WJD10 is held as D12.145; WJD13 is not needed). Possible duplicate: WKL4 (p2-14) draws the same step.")
L("WJL2", 12, "D12.132, WJD13, D12.66, D12.67",
  "D12.67's 'only a VPC typo fix has a stable trailer' holds only for main's Oct–Nov A8xx fixes not yet released or staged: the 1 GiB descriptor fix `5b2db4b8e3e` carries `Fixes:` and is in 26.3.0 (D12.132), and the KGSL wait repair `baa85bd0782` carries one too and is staged for 26.3.2 (D12.66). A trailer is what brought both into the 26.3 line, and its absence is why the rest wait for 27.0; L12.3 stands.",
  "src: " + MP + " (Fixes: lines, as WJD13). WJD12 is held as D12.132, so it is named instead.")
LH("WJL3", "L12.32", "L12.32 draws the same step (a package below API 35 with android-strict hides maintenance5/6 and load_store_op_none, so it cannot run current DXVK); the level-36/37 detail is in WJD20.")
L("WJL4", 12, "WJD3, WJD6, D12.102",
  "A Turnip device loss in a GameNative game most likely leaves only the KGSL reset status and errno, and its error text reaches only an app's debug callback (D12.102); `MESA_VK_ABORT_ON_DEVICE_LOSS=1` in the container's environment would turn the first loss into an abort with a native backtrace, a cheaper first step than flushall for locating it [inferred].",
  "Re-grounded: WID8 (p2-11's list) replaced by D12.102, which holds the release build's silent vk_errorf; the step still follows from WJD3 and WJD6.")
L("WJL5", 12, "WJD19, D12.152",
  "Turnip on KGSL offers no `VK_KHR_performance_query` (D12.152), so the ir3 statistics read through pipeline executable properties are the only per-shader cost numbers Turnip itself gives a Turnip A/B, and they are proxies, not frame times [inferred].",
  "Re-grounded: WID6 (p2-11's list) replaced by D12.152, which holds the same KGSL performance-query switch-off; narrowed from 'the phone has no GPU performance counters' to what Turnip offers.")
OH("WJO1", "O12.13", "O12.13 asks the same (each zip's platform-sdk-version and android-strict, by build script or extension list). Suggested for O12.13's 'we expect' (notes): V30 as wrapped most likely exposes maintenance5 and 6, since VKD3D-Proton 3.1 refuses a device without them (929b5da9) and the probe created a device on V30.")
O("WJO2", 12, "Whether `MESA_VK_ABORT_ON_DEVICE_LOSS=1` leaves a readable backtrace in a GameNative container",
  "Set it under the game's menu › Edit container › Environment for the session after a `DEVICE_LOST`, then read the tombstones in `adb bugreport` (D10.28)", "phone, wireless adb",
  "A tombstone with Turnip's frames, if Android's crash handler catches the abort in the game's process as it does for other native aborts [inferred]",
  "Whether a Turnip device loss can be located without a debug build (WJL4, L12.11)",
  "D10.28 holds the bugreport tombstones; the menu path is S12.8's. 'We expect' added.")

# ---------------- XD (banana design patterns) ----------------
D("XDD1", 18, R["XDD1"][1], "[doc]",
  "src: Banana clone (src/banana), v0.3.54 = 41b24b42ee: dm/games/04007EF01F8AE000/game.tsv line 45 (the driver=18 row) and line 50 (upscaler=fsr3); dm/games/040032B023CA4000/game.tsv has no recommend row. Only Ocarina's and Fire Emblem's profiles have recommend rows at v0.3.54. Staged text as is.")
D("XDD2", 18, "Banana Native v0.3.54, `dm/gfx/vk_android/vka_dev.c` line 338: `qcom_old = driver_id == VK_DRIVER_ID_QUALCOMM_PROPRIETARY && (dv >> 22) == 512 && (dv >> 12 & 0x3ff) < 800`; with `qcom_old` set, dynamic vertex input is off unless `DM_VK_VIN_DYN` says otherwise (line 346).", "[doc]",
  "src: Banana clone at v0.3.54 (41b24b42ee): vka_dev.c lines 338 and 346. Narrowed: the prewarm part (off below 512.800, Fire Emblem's README's 6 MB on the AYN Thor) is held by D18.44's prewarm gate; the README's per-pipeline figure is another device's and left out.")
held("XDD3", "D18.12", "src: Banana v0.3.54 README line 36. D18.12 holds that Recommended is a card on the game's page that applies to every unset setting.")
L("XDL1", 18, "XDD1, XDD2, D3.7, D18.44",
  "The Fold 7's driver reports 0x80320027: major 512, minor 0x320 = 800, so `qcom_old` is false. Ocarina's page offers the system driver (D3.7), no game's profile offers it Turnip by the below-512.800 rule (XDD1), and dynamic vertex input and the pipeline prewarm stay on by default on this phone (XDD2, D18.44).",
  "Arithmetic checked: 0x80320027 >> 22 = 512, (>> 12) & 0x3ff = 0x320 = 800. D18.44 added for the prewarm part.")

# ---------------- XJ (measurement gaps) ----------------
D("XJD1", 11, "Galaxy S25+ kernel source (same SM8750 chip; a mirror, `vendor/qcom/opensource/graphics-kernel/kgsl_pwrctrl.c`): at every power-level change KGSL calls `KGSL_TRACE_GPU_FREQ(pwrlevel->gpu_freq/1000, 0)` (line 268), the new clock in kHz on GPU id 0, and `KGSL_TRACE_GPU_FREQ(0, 0)` when the GPU goes to sleep (lines 2501, 2511); the macro (`kgsl_trace.h`, lines 26–30) emits both the generic `trace_gpu_frequency` and KGSL's own `trace_kgsl_gpu_frequency`.", "[doc] (Galaxy S25+ kernel source)",
  "report only: research/13-measurement-gaps/claims-ledger, 'Other ways to read the GPU clock' (the S25+ tree is not here). The mirror's account name taken out. The Fold 7's own kernel (FKD18, p1-sources) shows the same gpu_frequency call outside the SHIP guard.")
held("XJD2", "FKD16", "FKD16 (the Fold 7's own kernel, p1-sources) holds that every heat and QoS cap lands in one level and that reading thermal_pwrlevel gives the larger of the thermal and PM-QoS levels; FKD11 adds max_pwrlevel. The S25+ reading is superseded by the phone's own source.")
held("XJD3", "FKD18", "FKD18 (the Fold 7's own kernel config, CONFIG_SAMSUNG_PRODUCT_SHIP=y) settles what XJD3 inferred from the S25+ source: the Gpu Utilization/Min/Max Limit events are compiled out on the retail phone.")
D("XJD4", 11, "Galaxy S25+ kernel source (same chip; `kgsl_pwrctrl.c`): `trace_kgsl_thermal_constraint` (\"Thermal max freq=…\") fires when a PM-QoS limit changes the level (line 1953) and when the kernel cooling device changes state (line 1997); it is in the `kgsl` trace group, which neither Android's nor Qualcomm's reference SELinux policy opens on user builds.", "[doc] (Galaxy S25+ kernel source; AOSP and Qualcomm SELinux policy)",
  "report only: research/13-measurement-gaps/claims-ledger, 'Other ways to read the GPU clock'. 'Same source' made explicit. Agrees with D10.33 (kgsl/* events closed on retail builds).")
D("XJD5", 11, "Galaxy S25+ kernel source (same chip), KGSL's sysfs attributes (`kgsl_pwrctrl.c` lines 1196–1222): read-only `temp`, `gpubusy`, `gpu_available_frequencies`, `gpu_clock_stats`, `thermal_time`, `num_pwrlevels`, `gpu_busy_percentage`, `clock_mhz`, `freq_table_mhz`; read-write `gpuclk`, `max_gpuclk`, `max_pwrlevel`, `min_pwrlevel`, `thermal_pwrlevel`, `default_pwrlevel`, `min_clock_mhz`, `max_clock_mhz`, `idle_timer`, `force_*`. The kernel's mode is the upper bound; SELinux decides who may open each.", "[doc] (Galaxy S25+ kernel source)",
  "report only: research/13-measurement-gaps/README, section 4; research/adreno-830/notes/performance-power-observability.md line 211 lists the same attributes. 'Same source' made explicit. FKD17 (p1-sources) holds Samsung's /sys/kernel/gpu nodes on the Fold 7's own kernel.")
D("XJD6", 10, R["XJD6"][1], "[doc]",
  "report only: research/13-measurement-gaps/claims-ledger, 'Other ways to read the GPU clock' (AOSP android16-release atrace.rc and genfs_contexts as quoted). Staged text as is; explains why D10.32's trace should work without root unless Samsung relabels.")
D("XJD7", 10, R["XJD7"][1], "[doc]",
  "report only: research/13-measurement-gaps/claims-ledger, 'Other ways to read the GPU clock' (CDD 16, 7.1.4.6). Staged text as is.")
D("XJD8", 10, R["XJD8"][1], "[doc]",
  "report only: research/13-measurement-gaps/claims-ledger, 'Other ways to read the GPU clock' (Perfetto's docs and stdlib as quoted). Staged text as is; for B10.4's trace config.",
  marks=[{"id": "B10.4", "how": "refined", "note": "the trace's GPU clock is Perfetto's gpufreq counter; leave kgsl/kgsl_gpu_frequency out of the config"}])
held("XJD9", "FKD16", "FKD16 (the Fold 7's own kernel) holds that a write to /sys/kernel/gpu/gpu_max_clock sets a PM-QoS request and that the read gives the slower level; FKD17 holds gpu_info's mode 0660. The S25+ reading is superseded by the phone's own source.")
held("XJD10", "XOD1", "XOD1 (this list, folded) holds AGI's supported list ending at the Galaxy S21; the Snapdragon Profiler half is a [lead] about web pages and adds nothing to D10.34 (its power profiling needs root).")
LH("XJL1", "FKL8", "FKL8 (p1-sources, from the Fold 7's own kernel and RD4) draws the same step: the cap comes from thermal_pwrlevel, which adb reads, and only the clock needs Perfetto.")
L("XJL2", 11, "XJD1, XJD6, XJD8, O11.3",
  "On a retail Fold 7, `power/gpu_frequency` is very probably enabled for adb and Perfetto (Android 16's permissions) and sent by KGSL at every level change (the Galaxy S25+ source; the Fold 7's own kernel source, staged on 5 Dec, agrees); the 20-second probe of open item O11.3 decides it, and a trace config must not add `kgsl/kgsl_gpu_frequency`, which Perfetto feeds into the same counter in another unit.",
  "Staged text kept, the reason for leaving kgsl_gpu_frequency out added from XJD8. The Fold 7's own source (FKD18, p1-sources) is referred to in words, not by ID, so this line does not wait on it.")
O("XJO1", 10, R["XJO1"][1], R["XJO1"][2], "the phone, adb",
  "Most likely unset or false [inferred]: D10.33 found no GPU counter or render-stage source on any Samsung phone, which a declared profiler would bring",
  "Whether the CDD obliges Samsung to keep `power/gpu_frequency` (XJD7)", "Link added (10); 'we expect' added.")

# ---------------- XO (adreno-830 notes) ----------------
D("XOD1", 10, R["XOD1"][1], "[doc]",
  "report only: research/adreno-830/notes/verification/performance-power-observability.verify, 'Corrected statements'. Staged text as is. Possible duplicate: GD49 (p1-gemini1) also refines D10.34 with AGI 3.3.3 and its device list.",
  marks=[{"id": "D10.34", "how": "refined", "note": "AGI 3.3.3 (20 Jan 2025), 3.3.2's validation bypass, list ending at the Galaxy S21"}])
D("XOD2", 5, "Same-chip game power, secondary reports on the standard Snapdragon 8 Elite (1.1 GHz GPU): Honkai Impact 3 at \"very high\" for 30 minutes held about 60 fps at 6.2 W (Geekerwan via Notebookcheck, 23 Oct 2024; test phone not named); Wuthering Waves 58.4 fps at 5.3 W (Beebom, 22 Oct 2024, Qualcomm's reference phone); a game average of 4.1 W, and 3.3 W at 30 fps with frame doubling (IT Home). Neither of the first two says whether the watts are whole-phone or chip power.", "[8E] (Qualcomm's reference phone; an unnamed 8 Elite phone)",
  "report only: research/adreno-830/notes/performance-power-observability.md, finding 8 and rows perf-power-obs-10, -11. Devices made exact: Beebom's was Qualcomm's reference phone; Geekerwan's phone is not named.")
D("XOD3", 11, R["XOD3"][1], R["XOD3"][2],
  "report only: research/adreno-830/notes/performance-power-observability.md, benchmark table and rows perf-power-obs-01, -04, -05 (196, 237, 257 fps). Staged text as is.",
  marks=[{"id": "D11.41", "how": "refined", "note": "two more phones' Aztec Normal power and fps, and a Fold 7 review unit's 196 fps"}])
D("XOD4", 11, R["XOD4"][1], R["XOD4"][2], "report only: research/adreno-830/notes/verification/performance-power-observability.verify, 'Corrected statements'. Staged text as is.")
D("XOD5", 11, R["XOD5"][1], R["XOD5"][2], "report only: research/adreno-830/notes/verification/performance-power-observability.verify, 'Corrected statements'. Staged text as is.",
  marks=[{"id": "D11.40", "how": "refined", "note": "the review unit's 4K Aztec High and Steel Nomad Light Unlimited gaps and its three largest Aztec gaps"}])
D("XOD6", 11, R["XOD6"][1], "[8E] (Galaxy S25); [doc] (Galaxy S25+ kernel source)",
  "report only: research/adreno-830/notes/performance-power-observability, 'Observability table'. Label split: the S25 reads are [8E], the source readings [doc]. gpu_info 0660 also in FKD17 (the Fold 7's own kernel).")
D("XOD7", 11, R["XOD7"][1], "[lead]", "report only: research/adreno-830/notes/verification/performance-power-observability.verify, 'Corrected statements'. Staged text as is.")
held("XOD8", "D17.46", "report only: translation-layers, 'WRAPPER_ variables' rows 40-41. D17.46 holds automatic BCn mode off on Turnip and on Qualcomm from 512.530 with native BC, and WRAPPER_BCN_GPU unread.")
D("XOD9", 17, "GameNative/mesa's Vulkan wrapper (`src/vulkan/wrapper`, public source): `WRAPPER_USE_BCN_CACHE` 1 (a disk cache of transcoded textures), `WRAPPER_BCN_CACHE_MB` 4,096 and `WRAPPER_BCN_CACHE_MIN_FREE_MB` 2,048; `WRAPPER_ASTC_BLOCK` 4x4 by default, 8x8 when GameNative's Quality is Low (its default; 8x8 is a quarter the size and softer); `WRAPPER_BCN_HQ` re-encodes at idle priority (SCHED_IDLE, nice 19) in the background, 256 MB, 4 Mtexel/s, quality 60, 2 threads. All of it acts only when BCn emulation is on.", "[doc]",
  "report only: research/adreno-830/notes/translation-layers, 'WRAPPER_ variables'. 'Same wrapper' made explicit; the last sentence is the slice's own note, from D17.46.")
D("XOD10", 17, "GameNative/mesa's Vulkan wrapper (public source): `WRAPPER_MAX_IMAGE_COUNT` is not read by it; `WRAPPER_DISABLE_PLACED` stops it offering `VK_EXT_map_memory_placed` and `VK_KHR_map_memory2` (unset: offered); `WRAPPER_VK_VERSION` replaces the reported Vulkan version up or down; `WRAPPER_DEVICE_ID` and `WRAPPER_VENDOR_ID` are read as decimal (`atoi`); `WRAPPER_EXTENSION_BLACKLIST` hides extensions by substring (`strstr`). The package the Fold 7 runs may be another build.", "[doc]",
  "report only: research/adreno-830/notes/translation-layers, 'WRAPPER_ variables' table (rows WRAPPER_VK_VERSION, _EXTENSION_BLACKLIST, _DEVICE_ID, _MAX_IMAGE_COUNT, _DISABLE_PLACED) and rows translation-layers-37, -38. WRAPPER_BCN_GPU left out: D17.46 holds it.")
D("XOD11", 17, R["XOD11"][1], "[F7]",
  "repo: kit/wine/results/2026-12-02-d3d12-probe-1.txt holds exactly these eight WRAPPER_ variables and values. Staged text as is. Possible duplicate: QFD11 (another list) names the same probe variables.",
  marks=[{"id": "D17.10", "how": "refined", "note": "the probe's other six WRAPPER_ variables (BCn auto, its cache, ASTC 8x8, BCN_GPU 0, resource type auto, empty blacklist)"}])
hold("XOD12", "out of scope: OpenGL games through Zink (the slice's own note: OpenGL games only); p2-17 held its twin XPD16 for the same reason")
hold("XOD13", "out of scope: Kopper and OpenGL games; none of the project's games uses that path")
D("XOD14", 14, "DXVK (pinned tree v3.2-16-g736e80be), `src/dxvk/dxvk_shader_cache.cpp`, `getDefaultFilePaths()` (lines 612–668): the cache folder is `DXVK_SHADER_CACHE_PATH`, else `%LOCALAPPDATA%` (Windows builds, so under Wine), else `XDG_CACHE_HOME`, else `$HOME/.cache`, each with `dxvk` appended; the files are `<16-hex FNV-1a hash>.dxvk.lut` and `.dxvk.bin`. The comment says the hash covers the executable \"including the containing directory\", but the second `find_last_of` starts at the last separator itself, so the hash covers only the separator and the executable's file name: moving or renaming the game's folder keeps the cache, renaming the executable starts a new one. With no path at all it logs \"No path found for shader cache, consider setting DXVK_SHADER_CACHE_PATH.\"", "[doc]",
  "src: DXVK pin 736e80be (expert-src/dxvk) dxvk_shader_cache.cpp lines 612-668; the newer clone (06ecdaa2) has the same two find_last_of calls (lines 648, 651). std::string::find_last_of(ch, pos) searches [0, pos] inclusive: a test program on 'C:\\\\Games\\\\GTAV\\\\GTA5.exe' returns the same index twice and hashes '\\\\GTA5.exe'. Corrected: the staged 'hash of the executable's path from its parent folder' and 'moving or renaming the game's folder starts a new cache' are wrong at this code. Possible duplicate: VHD11 (another list), which may carry the same misreading.",
  marks=[{"id": "D14.19", "how": "refined", "note": "DXVK 3.x's cache folder order and file names; the name hashes only the executable's file name"}])
D("XOD15", 11, R["XOD15"][1], "[doc]",
  "report only: research/adreno-830/notes/silicon-architecture, 'Gaps'. Staged text as is. Possible duplicate: UHD17 (queue-labels) on the N3E node.")
held("XOD16", "D12.139", "report only: custom-drivers, Q5. D12.139 holds libadrenotools' silent fall-back to the system driver, D12.18 Turnip Gen8's 'Adreno (TM) 830 ()' name; the K11MCH1 Adreno 840 crash is another GPU and left out.")
L("XOL1", 17, "D17.46, XOD9, XOD11, D11.39",
  "On the Fold 7 BCn emulation is off with either driver (Turnip, and Qualcomm's 512.800.39, above 512.530 with native BC), and the probe's container runs automatic mode, so the BCn cache, ASTC block, Quality and Transcoder settings do nothing for GTA V; changing them is not an A/B.",
  "XOD8 is held as D17.46, so D17.46 is named.")
L("XOL2", 14, "XOD14, D14.19",
  "DXVK 3.x's own shader cache sits in the prefix's `%LOCALAPPDATA%\\dxvk` under a hash of the executable's file name, so a DXVK 3.x A/B on GTA V keeps one cache per version only through D14.19's rule: discard each version's first run; moving the game's folder does not reset it, renaming the executable would.",
  "Rewritten after XOD14's correction (the hash covers the file name only).")
L("XOL3", 5, "XOD2, D5.9",
  "Same-chip games at about 60 fps draw 5.3–6.2 W, against the Fold 7's estimated 3–4 W sustained, so 60 fps is far over the budget for a long session; the only same-chip figure near 30 fps, 3.3 W with frame doubling, sits inside it, which supports a 30 cap as the most a long session can hold [inferred].",
  "Narrowed: the staged '3.3-4.1 W at a 30 cap' joined a 30 fps figure with a game average (4.1 W) that is not at a cap.")
O("XOO1", 11, R["XOO1"][1], R["XOO1"][2], R["XOO1"][3],
  "If the 1,536-lane count holds, about 3.7 TFLOPS FP32 at 1,200 MHz (1,536 × 2 × 1.2 GHz) and twice that at FP16 [inferred]; a figure well off that questions the lane count",
  R["XOO1"][4], "Link added (11); 'we expect' computed from the staged lane count.")
O("XOO2", 11, R["XOO2"][1], R["XOO2"][2], R["XOO2"][3],
  "LPDDR5X, as on other 8 Elite phones [inferred]; which speed grade has no basis either way",
  R["XOO2"][4], "'we expect' added.")

# ---------------- YA (fps) ----------------
D("YAD1", 7, R["YAD1"][1], "[8E] (POCO F7 Ultra)",
  "report only: research/fps/03, section 3.2 (line 83: 25.1-25.3 and about 14.5 fps on a POCO F7 Ultra in Swap2-Native, 891.14). Staged text as is.",
  marks=[{"id": "D7.2", "how": "refined", "note": "a POCO F7 Ultra's Hyrule Field (25 fps) and Castle Town (about 14.5 fps) on 891.14"}])
D("YAD2", 6, "Report 07's Castle Town market draw count (3,018 → 1,885) was taken at Draw distance 50; the menu's Medium is 150 and barely changes the market, though it does cut work in Hyrule Field.", "[other] (the device of report 07's count)",
  "report only: research/fps/03, 'What changes against the earlier reports', line 258. Label names that the count is not from the Fold 7.",
  marks=[{"id": "C6.2", "how": "refined", "note": "Draw distance Medium (150) cuts work in Hyrule Field but barely in the Castle Town market"}])
D("YAD3", 7, R["YAD3"][1], "[8E] (AYN Odin 3)", "repo: research/fps/06, section 3.4. Staged text as is.")
D("YAD4", 7, R["YAD4"][1], "[8E] (AYN Odin 3); [inferred] (the minutes)", "repo: research/fps/06, section 3.4. Staged text as is.",
  marks=[{"id": "D7.23", "how": "refined", "note": "with prewarm on and a long key list, 80 % of the limit two minutes after loading on an Odin 3"}])
D("YAD5", 7, R["YAD5"][1], "[8E] (Galaxy S25)", "repo: research/fps/06, section 3.4. Names the std::bad_alloc abort behind D7.23's 57,807.")
D("YAD6", 7, "The owner's phone, official Banana Native v0.3.54 without the arena (1 Dec 2026): 33,488 maps (51 %) when play began; the F7 build with the arena (the earlier F7-build session of 1 Dec): 21,029 (32 %) about 30 s in at the title, 142 arena blocks live and none refused, then closed for memory later in the save load with 626 arena blocks live and none refused. The arena held about 0.63–0.68 blocks per pipeline while the prewarm ran and 1.13–1.19 after an area load; Banana Native's own guest memory was 58 % of the maps at 95 s; the `/kgsl-3d0` maps (the driver's own CPU-visible GPU allocations, which never merge) were 3,613 at 95 s, against 9,000–11,000 on an AYN Odin 3.", "[F7]; [8E] (the Odin 3 count)",
  "repo: research/fps/06, section 3.4 (now 0.63-0.68 while prewarm runs, 1.13-1.19 after an area load); research/memory-maps/03, the session table. Corrected: the staged single range 0.63-1.19 split by phase as the report now gives it.",
  marks=[{"id": "D7.23", "how": "refined", "note": "the phone's map counts at the start of play, the arena's per-pipeline blocks by phase, and the F7-build session's close for memory, not maps"}])
D("YAD7", 10, R["YAD7"][1], "[8E]; [F7] (631); [doc] (the kit)",
  "repo: research/fps/06, section 3.4; kit/f7kit/maps.py lines 18-24 (KERNEL_DEFAULT_LIMIT = 65530, FOLD7_LIMIT = 65530 with status 'inferred', PAD_MARK = '[page size compat]'); the staged citation says 20-25. Staged text as is.")
D("YAD8", 10, R["YAD8"][1], "[doc]; [inferred]", "report only: research/fps/06, section 3.4. Staged text as is; kit/f7kit/maps.py marks FOLD7_LIMIT as inferred, and `f7 maps limit` with the f7-maplimit probe is the read.")
D("YAD9", 7, R["YAD9"][1], "[doc]",
  "report only: research/fps/README, 'How sure is this' (752 claims; 192 decisive re-checked: 97 confirmed, 93 corrected, 1 refuted, 1 not confirmed). Placed in link 7, whose floor reasoning rests most on the FPS study.")
D("YAD10", 18, R["YAD10"][1], "[doc]", "repo: research/fps/notes/cross-framegen-upscaling, rows 01-04 and 07, and its verify file -01, -04. Staged text as is.")
D("YAD11", 7, R["YAD11"][1], "[other] (AYN Thor); [8E] (OnePlus Pad 3)", "report only: cross-framegen-upscaling, rows 05-06. Native FG, not LSFG: D7.10's 'no figure for an Adreno 830' stands for LSFG.",
  marks=[{"id": "D7.10", "how": "refined", "note": "Native FG's cost per generated frame, on an AYN Thor and on an Adreno 830 tablet (OnePlus Pad 3)"}])
D("YAD12", 7, R["YAD12"][1], "[other] (Lenovo Legion Y700 Gen 5, Xiaomi 2509FPN0BC: Adreno 840)", "report only: cross-framegen-upscaling, rows 08-09. Label names the two devices.")
D("YAD13", 7, R["YAD13"][1], "[doc] (the PR author's own finding)", "repo: cross-framegen-upscaling row 10 and verify -10 (agrees). Staged text as is.")
D("YAD14", 7, R["YAD14"][1], "[other] (AYN Thor)", "repo: cross-framegen-upscaling row 11 and verify -11 (agrees). Staged text as is.",
  marks=[{"id": "D7.10", "how": "refined", "note": "LSFG's cost at 4x and with the quality shader set, AYN Thor, after PR #518"}])
D("YAD15", 18, R["YAD15"][1], "[doc]", "report only: cross-framegen-upscaling rows 12-13. Staged text as is.",
  marks=[{"id": "D18.25", "how": "refined", "note": "the pacer floor DM_LSFG_MIN_FPS (30), PR #518's three-quarters rule and the settings' defaults"}])
D("YAD16", 7, R["YAD16"][1], "[other] (AYN Thor)", "repo: cross-framegen-upscaling row 14 and verify -14 (agrees). Staged text as is.")
D("YAD17", 3, R["YAD17"][1], "[other] (Xiaomi M154FF); [inferred] (the reading)", "report only: cross-framegen-upscaling rows 15-16. Staged text as is.",
  marks=[{"id": "D3.13", "how": "refined", "note": "the 14.7 does not fit frame generation's GPU cost; a stepped cause fits better"}])
D("YAD18", 7, R["YAD18"][1], "[doc]",
  "src: Banana clone: android branch dm/gfx/nvn/nvn_fstep.h line 56 '#define FSTEP_FIT 0.95'; v0.3.54 (41b24b42ee) line 36 '0.85'; repo: cross-framegen-upscaling row 17 and verify -17. Staged text as is.",
  marks=[{"id": "D7.33", "how": "refined", "note": "upstream after v0.3.54 drops back at FSTEP_FIT 0.95 (about 31.7 ms); 0.85 stays the F7 builds'"}])
D("YAD19", 3, R["YAD19"][1], "[doc]; [other] (Adreno 840 phone)", "report only: cross-framegen-upscaling rows 19 and 22. Staged text as is.")
D("YAD20", 18, R["YAD20"][1], "[other] (Adreno 840 phone)", "report only: cross-framegen-upscaling row 21. Staged text as is; with S11.4 (SGSR 1 in use).")
D("YAD21", 18, R["YAD21"][1], "[doc]", "report only: cross-framegen-upscaling row 25. Staged text as is.")
D("YAD22", 2, R["YAD22"][1], "[other] (AYN Thor); [doc]; [other] (Galaxy Z Fold 8, not the Fold 7)", "report only: cross-framegen-upscaling rows 26-28. Label names the Fold 8.",
  marks=[{"id": "D2.16", "how": "refined", "note": "OoT Native's base (Banana Native 0.3.43), DroidPlay Core's Fold 8 figure and Anka's LSFG port"}])
D("YAD23", 16, R["YAD23"][1], "[doc]", "report only: cross-framegen-upscaling row 29. Staged text as is.")
D("YAD24", 17, R["YAD24"][1], "[doc]", "repo: cross-framegen-upscaling row 30 and verify -30 (agrees). Staged text as is.",
  marks=[{"id": "D17.43", "how": "refined", "note": "Gamescope became the default for new containers only (PR #2220); an older container may still be X11"}])
D("YAD25", 17, R["YAD25"][1], "[doc]", "repo: cross-framegen-upscaling row 31 and verify -31 (agrees). Staged text as is.")
D("YAD26", 16, R["YAD26"][1], "[lead]", "report only: cross-framegen-upscaling row 32, which read the PR through a summarising fetch. Label lowered to [lead]: the wording is unchecked.")
D("YAD27", 10, R["YAD27"][1], "[doc]", "report only: cross-framegen-upscaling row 34. Staged text as is.")
D("YAD28", 7, R["YAD28"][1], "[vendor]", "repo: cross-framegen-upscaling rows 35-36 and verify -35 (agrees). Staged text as is.")
D("YAD29", 7, R["YAD29"][1], "[report]", "report only: cross-framegen-upscaling row 37. Staged text as is.")
D("YAD30", 17, R["YAD30"][1], "[doc] (third-party wiki); [lead] (Rockstar's notes, Frame Scaling Mode)", "report only: cross-framegen-upscaling rows 44-46. Staged text as is.")
D("YAD31", 7, R["YAD31"][1], "[doc]; [inferred] (the kit's reading)",
  "repo: cross-framegen-upscaling row 43 and verify -43 (agrees); kit/f7kit/bench.py parse_latency reads 'dumpsys SurfaceFlinger --latency' (line 70). Staged text as is.",
  marks=[{"id": "D7.10", "how": "refined", "note": "the measured case: SurfaceFlinger's latency read 60.0 for a 30 fps game with 2x generation"}])
D("YAD32", 11, R["YAD32"][1], "[vendor]; [lead] (the leak)", "report only: cross-framegen-upscaling rows 42 and 50. Staged text as is.")
D("YAD33", 3, R["YAD33"][1], "[8E] (Galaxy S25+)", "report only: cross-framegen-upscaling row 47. Staged text as is.",
  marks=[{"id": "D3.19", "how": "refined", "note": "a third Samsung Adreno 830 log, an SM-S936U at 29.2 fps median"}])
D("YAD34", 12, R["YAD34"][1], "[doc]; [inferred]", "report only: research/fps/notes/prior-gtav, section 7, rows -60 and -63. Staged text as is; D12.24 holds Banners' daily builds.")
held("YAD35", "D16.5", "src: GameNative clone (5 Dec): 7a79381ec 'Android 17: no crash at app start or game launch from the linker namespace bypass (#2520)', 27 Nov 2026, after v1.4.1 (25 Nov). D16.5 holds #2520's date, scope, test devices and that it is not in v1.4.1.")
L("YAL1", 7, "D7.10, YAD12, YAD13, YAD16, YAD21, YAD28, S18.9, S16.8", R["YAL1"][1], "All grounds are chain lines or folded in this list.")
L("YAL2", 18, "YAD18, D7.33, D4.33", R["YAL2"][1], "Staged text as is.")
L("YAL3", 18, "YAD4, YAD6, D7.23", R["YAL3"][1], "`f7 maps log` exists (kit/f7.py maps {log,limit}).")
O("YAO1", 7, R["YAO1"][1], R["YAO1"][2], R["YAO1"][3],
  "Probably no halving on this phone [inferred]: the PR names Qualcomm and Xiaomi pacing daemons on 8 Elite Gen 5 phones on Android 17, and no Samsung phone was tested (YAD13)",
  R["YAO1"][4], "Link added (7); 'we expect' added.")

# ---------------- YJ (gamenative) ----------------
D("YJD1", 17, "GameNative report 03's \"leave alone on a Fold 7\" column: drivers for Adreno 6xx/7xx, 840 and 85x; Wine's x86-64 builds except as a last resort; FEX older than 2611; VKD3D older than 2.13.", "[report]",
  "repo: research/gamenative/03, the table under 'The answer first' (lines 11-15). Label [report]: it is the project's own advice, not a source document.")
D("YJD2", 12, R["YJD2"][1], "[doc]; [report] (WinNative)", "repo: research/gamenative/07, section 4; the FPS note's claim 13. Staged text as is.")
held("YJD3", "D12.24", "report only: gamenative/07, section 4. D12.24 holds Banners-Turnip's v27.0.0-20261202 and its 'not tested on a device' notes; the whitebelyash tu_v32 basis is a [report] aside.")

# ---------------- WZ (research/STATE checks) ----------------
held("WZD1", "D15.8", "repo: Banana Native's 1 Dec log line 141 (as D15.8 quotes it). D15.8 holds the line word for word, aliased 0 included.")
held("WZD2", "D12.168", "src: " + MP + ": freedreno_devices.py and dev_id_compare(); D12.168 holds the single A830 entry with its three ids and the 831.")
held("WZD3", "D12.142", "src: " + MP + ": tu_knl_kgsl.cc dev_id.chip_id = info.chip_id; D12.142 holds deviceID = chip_id and DXGI's copy.")
held("WZD4", "WJD15", "src: " + MP + ": the rework landed 8 Oct, baa85bd078 committed 21 Nov 2026; WJD15 (this list, folded) holds both dates, D12.69 V38's base against them.")
LH("WZL1", "L12.36", "L12.36 (from D12.142, D11.47, L11.26) already says the probe's 0x0001 was set below DXGI and that a read outside Wine settles the id and the revision.")
OH("WZO1", "O12.14", "O12.14 asks whether GameNative's wrapper re-exposes the device ID; O11.1 reads it outside Wine.")

# ---------------- YQ (memory maps) ----------------
D("YQD1", 10, R["YQD1"][1], "[doc]", "repo: research/memory-maps/01, section 2 (line 30). Staged text as is.")
D("YQD2", 10, R["YQD2"][1], "[doc]; [F7] (the 1,795)", "repo: research/memory-maps/01, section 2 (lines 41-44); memory-maps/03 line 47 (1,795). Staged text as is.")
D("YQD3", 7, R["YQD3"][1], "[F7] (the counts); [inferred] (the split)", "repo: research/memory-maps/03, section 3, table lines 58-61: every figure matches. Staged text as is.")
D("YQD4", 7, R["YQD4"][1], "[F7]; [inferred] (without the arena)", "repo: research/memory-maps/03, section 3 (lines 65, 69; 0.42 per pipeline; 300, 370 and 100 a second). Staged text as is; 0.63-0.68 is the early phase, as YAD6 now says.")
L("YQL1", 7, "YQD2, YQD3, YQD4, D7.23", R["YQL1"][1], "Re-grounded: YPD6 and YPD13 (another list) left out; the step stands on YQD2-YQD4 and D7.23.")

# ---------------- YU (turnip-adreno830) ----------------
D("YUD1", 12, R["YUD1"][1], "[doc]", "repo: research/turnip-adreno830/03, section 2; the FPS note's claim 34; chain D16.13 (GameNative's defaults agree). Staged text as is; D18.18's 'six repositories' are these six.",
  marks=[{"id": "D18.18", "how": "refined", "note": "the six repositories Banana Native's driver picker downloads from and its list's label"}])
hold("YUD2", "out of scope and held elsewhere: Eden and Termux containers are not routes here, and Dolphin's GPU Driver menu is in the chain (STATE.md's Dolphin row; D19 lines)")
held("YUD3", "D12.173", "report only: turnip-adreno830/05. D12.173 holds both trackers' issues word for word.")
D("YUD4", 12, "Turnip at Mesa `d6cc2dc` (3 Dec 2026): `use_sysmem_rendering()` returns true with reason \"Uses tessellation shaders\" for any render pass with tessellation (`tu_cmd_buffer.cc` lines 1508–1510), and !46729 (GMEM rendering with tessellation) is unmerged; also unmerged on the watch list: !46400 (`VK_KHR_pipeline_binary`), !45146 (`VK_EXT_descriptor_heap`), !46204 (device-generated commands), !47010 and !47011 (2 Dec: large-image overflows; clean shutdown with VM_BIND): none has a commit with its `Part-of: …/merge_requests/<n>` trailer at the pin.", "[doc]",
  "src: " + MP + ": tu_cmd_buffer.cc line 1509 'Uses tessellation shaders'; git log --grep for each MR's Part-of trailer finds none. Narrowed: the extension absences are D12.109's.")
L("YUL1", 12, "YUD4, D12.54, D15.25, D12.109", R["YUL1"][1], "D12.109 added for the extension absences.")

# ---------------- YY (upstream-dxvk) ----------------
D("YYD1", 14, R["YYD1"][1], "[doc]",
  "src: DXVK pin 736e80be: dxvk_device_info.cpp lines 779-804 (the four returns in this order), 697-702 (the graphics queue needs graphics and compute bits), dxvk_limits.h line 22 (256). Staged text as is. Possible duplicates: QFD6 and BXD1 (other lists).",
  marks=[{"id": "D14.1", "how": "refined", "note": "the four refusal strings in order; only the first failure is reported"}])
D("YYD2", 14, R["YYD2"][1], "[doc]", "src: DXVK pin 736e80be: dxvk_device_filter.cpp lines 44-78. Staged text as is.",
  marks=[{"id": "D14.32", "how": "refined", "note": "the 'Found device' line and the four 'Skipping:' reasons"}])
D("YYD3", 14, R["YYD3"][1], "[doc]", "src: DXVK pin 736e80be: dxvk_instance.cpp lines 299-304 (SkipCpuDevices set when a non-CPU device exists); dxvk_device_filter.cpp lines 31-34 (a name or UUID filter clears it). Staged text as is.")
D("YYD4", 14, R["YYD4"][1], "[doc]", "src: DXVK pin 736e80be: README.md line 115 'wine 10.0 or newer'; 525d54b6 dated 2026-01-09. The wiki's 10.1+ is report only. Staged text as is.")
L("YYL1", 14, "YYD1, YYD2, D14.32, O14.1", R["YYL1"][1], "Staged text as is.")

# ---------------- ZI (vulkan 01/02) ----------------
held("ZID1", "D12.108", "src: " + MP + ": tu_device.cc line 139 TU_API_VERSION 1.4.VK_HEADER_VERSION, lines 1331-1333 chip >= 7; D12.108 holds it, D12.78 the header version 368.")
hold("ZID2", "out of scope: the Vulkan header's licence line; no effect on the phone (the slice's own note)")
D("ZID3", 12, "Turnip at Mesa main (`d6cc2dc`) advertises these Roadmap 2026 extensions (`tu_device.cc`): robustness2, present_id2, present_wait2, swapchain_maintenance1, maintenance7, 8 and 9, shader_clock, workgroup_memory_explicit_layout, compute_shader_derivatives, depth_clamp_zero_one, and fragment_shading_rate when the GPU has attachment shading rate; it does not list `KHR_pipeline_binary`, `KHR_cooperative_matrix`, `KHR_shader_untyped_pointers` or `KHR_copy_memory_indirect`, all four required by Roadmap 2026. FIFO-latest-ready is handled in Mesa's common window-system code (`wsi_common.c`).", "[doc]",
  "src: " + MP + ": tu_device.cc lines 231-321 (each listed entry), no entry for the four; research/vulkan/01 line 59 lists Roadmap 2026's required extensions (the four among them). 'All four required by Roadmap 2026' added from that list.",
  marks=[{"id": "D11.26", "how": "refined", "note": "Turnip at main also misses Roadmap 2026: four required extensions absent"}])
hold("ZID4", "out of scope: extension counts in the Vulkan registry; no effect on the phone (the slice's own note)")
held("ZID5", "D12.109", "src: " + MP + ": no file under src/freedreno/vulkan mentions descriptor_heap; D12.109 holds VK_EXT_descriptor_heap absent at d6cc2dc and D12.54 the open MR !45146. RADV's dates are another driver.")
D("ZID6", 12, "Turnip commits and their first Mesa release: `VK_EXT_shader_uniform_buffer_unsized_array` (`b828bba6f6`) and `VK_KHR_depth_clamp_zero_one` (`ff4e1b9ed9`), both landed 12 Feb 2026, in 26.1; `VK_KHR_maintenance9` (`9ee6a23b8f`, written 20 Mar, landed 1 May 2026) in 26.2.", "[doc]",
  "src: " + MP + ": commit dates 2026-02-12, 2026-02-12, 2026-05-01 (author dates 11 Feb, 11 Feb, 20 Mar); git tag --contains: 26.1-branchpoint for the first two, mesa-26.2.0 for maintenance9. Corrected: the staged dates were author dates; landing dates are used, as elsewhere in link 12.")
D("ZID7", 12, "Turnip implements `VK_KHR_unified_image_layouts` since `5b50f229f0` (landed 15 Jun 2025), first in Mesa 25.2; it is listed at main (`tu_device.cc` line 316, `d6cc2dc`).", "[doc]",
  "src: " + MP + ": 5b50f229f0 commit date 2025-06-15, in mesa-25.2.0; tu_device.cc line 316. Staged text as is.")
D("ZID8", 11, R["ZID8"][1], "[doc]",
  "src: " + MP + ": vulkan_core.h lines 27071-27074 (VK_SEC_throttle_hint, spec version 1) and the structure types 1000674000/1 (extension number 675); src/vulkan/registry/vk.xml is the only file under src/ naming it, so no Mesa driver implements it. Staged text as is.")
hold("ZID9", "out of scope: VK_EXT_custom_resolve in Turnip; no app on the phone is shown to use it (the slice's own note)")
D("ZID10", 12, R["ZID10"][1], "[doc]",
  "src: " + MP + ": tu_device.cc has no entry for the five; lines 353 and 444 list fragment_density_map_offset and VALVE_fragment_density_map_layered (has_hw_multiview). Staged text as is.",
  marks=[{"id": "B11.5", "how": "refined", "note": "Turnip has neither Qualcomm tile extension either, so the rejection holds on both drivers"}])
hold("ZID11", "out of scope: dates of Mesa's Vulkan header imports; no effect on the phone (the slice's own note)")
D("ZID12", 11, R["ZID12"][1], "[vendor]", "report only: research/vulkan/01, section 6. Staged text as is.")
L("ZIL1", 11, "D12.108, ZID3, D11.26", R["ZIL1"][1], "ZID1 is held as D12.108, so D12.108 is named.")
O("ZIO1", 11, R["ZIO1"][1], R["ZIO1"][2], R["ZIO1"][3],
  "Absent [inferred]: the extension entered the registry long after 512.800.39's May 2024 headers (D11.26), and no FauxVkDB list cited in the chain names it",
  R["ZIO1"][4], "Link added (11); 'we expect' added.")

# ---------------- ZJ (vulkan 03/04/06/08) ----------------
held("ZJD1", "D15.1", "report only: vulkan/03, section 8. D15.1 holds that VKD3D-Proton 3.0 uses push descriptors instead of buffer device addresses on Qualcomm GPUs, for speed.")
D("ZJD2", 14, R["ZJD2"][1], "[doc]", "src: DXVK pin 736e80be: dxvk_device_info.cpp lines 1041 and 1104 (both ENABLE_EXT_FEATURE rows, optional); dxvk_presenter.cpp lines 45-47 ('KHR and EXT variants of this extension are completely identical'). Staged text as is.")
held("ZJD3", "D14.28", "src: " + MP + ": vulkan_core.h and vk.xml as cited. D14.28 holds present timing's dependencies (present_id2, calibrated timestamps) and D11.29 Android 17's condition; the enum names add nothing for the phone.")
held("ZJD4", "D12.105", "src: " + MP + ": 9da2ebf09c in 26.1-branchpoint (author 14 Feb, landed 17 Feb 2026). D12.105 holds the A830 properties first in 26.1, D12.7 the merge on 17 Feb; the rename cd1770a077 adds nothing.")
D("ZJD5", 14, R["ZJD5"][1], "[doc]",
  "src: DXVK pin 736e80be: dxvk_device_filter.cpp lines 44-50, dxvk_device_info.cpp lines 1147-1165 (NVIDIA and Intel Windows special, else VK_API_VERSION_MAJOR/MINOR/PATCH); 0x80320027: major (>>22)&0x7f = 0, minor 0x320 = 800, patch 0x27 = 39. Staged text as is. Possible duplicates: VBD8 and VND8 (other lists).")
D("ZJD6", 12, "Turnip at Mesa main (`d6cc2dc`) lists six `VK_QCOM` extensions (`tu_device.cc` lines 435–441): fragment_density_map_offset, image_processing (when the GPU has it), multiview_per_view_render_areas, multiview_per_view_viewports (with per-view viewports), render_pass_shader_resolve and rotated_copy_commands (`5d9cde042b`, landed 1 Oct 2026, first in 26.3). No file under `src/freedreno/vulkan` names render_pass_transform, render_pass_store_ops, tile_properties, image_processing2, filter_cubic_weights or ycbcr_degamma.", "[doc]",
  "src: " + MP + ": tu_device.cc lines 435-441; grep of src/freedreno/vulkan finds none of the six names; 5d9cde042b committed 2026-10-01 (author 21 Sep), in 26.3-branchpoint and mesa-26.3.0. Corrected: the staged date was the author date.",
  marks=[{"id": "D11.20", "how": "refined", "note": "Turnip offers six of .39's twelve VK_QCOM extensions; no render-pass transform or tile-properties query"}])
L("ZJL1", 14, "ZJD5, D14.4, D5.1", R["ZJL1"][1], "Staged text as is. Possible duplicate: VBL1 (another list).")

# ---------------- ZK (vulkan 10, claims ledger) ----------------
held("ZKD1", "D12.109", "src: " + MP + ": tu_device.cc lists none of the seven; ray query and acceleration structure gated on has_raytracing (lines 214-227, 284). D12.109 holds the absences, D12.73 the ray-query gate.")
hold("ZKD2", "out of scope: registry promotions and deprecations in vk.xml; no effect on the phone (the slice's own note)")
LH("ZKL1", "L12.15", "L12.15 (no driver gives this phone mesh shaders or DirectX 12 ray tracing before Mesa 27.0) and L3.15 (Qualcomm's compiler ahead in Ocarina) hold the step.")

# ---------------- edits for D12.67 partly replaced ----------------
E("L12.3", "from", "D12.67", "D12.67 (partly replaced), WJL2", "WJD13 partly replaces D12.67's trailer clause; WJL2 re-grounds the step: the trailer-less fixes still wait for 27.0, so L12.3 stands")
E("L12.40", "from", "D12.67", "D12.67 (partly replaced), WJD13", "WJD13 corrects D12.67's trailer count; L12.40's rule (only a parsable trailer nominates a fix) is what WJD13 shows, so it stands")
E("L12.12", "from", "D12.67", "D12.67 (partly replaced: its SnapAlloc clause stands)", "L12.12 rests on D12.67's !44464 (SnapAlloc) clause, which WJD13 does not touch")
E("S12.11", "from", "D12.67", "D12.67 (partly replaced: its GMEM clause stands)", "S12.11 rests on D12.67's 'no 2026 commit fixes the A830's GMEM faults', which WJD13 does not touch")

data = [d for d in out]
with open('/tmp/claude-0/s/413540291416/scratchpad/fold/decisions/p2-12.jsonl', 'w', encoding='utf-8') as f:
    for d in data + L_ + O_ + E_:
        f.write(json.dumps(d, ensure_ascii=False) + "\n")
ids = [d["staged"] for d in data + L_ + O_]
print(len(ids), len(set(ids)))
missing = set(R) - set(ids); print("missing", sorted(missing)); print("extra", sorted(set(ids)-set(R)))
