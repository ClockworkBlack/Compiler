# Custom Vulkan drivers for the Adreno 830 (Galaxy Z Fold 7): state on 3 December 2026

Angle: every Vulkan driver a non-rooted Fold 7 (SM-F966U1, Adreno 830, Android 16 / SDK 36, system driver Qualcomm 512.800.39 `0x80320027`) can load inside an app: upstream Mesa Turnip, the community Turnip builds, the community-extracted Qualcomm drivers, how the apps load them, and the variables that tune Turnip.

How to read this note:
- Grades in the claims table: measured-fold7 = [F7] (the owner's phone only), measured-fold7-other = [F7-other] (another Fold 7, named), measured-same-soc = [8E] (device named, not a Fold 7), measured-other-device = [other], read-in-source-or-docs = [doc], vendor-statement = [vendor], community-report = [report], inferred = [inferred] (working shown), unverified-lead = [lead]. The short labels are used in the prose.
- Dates: GitHub release lists show day and month without a year. Where a release feed gave the exact timestamp it is quoted; otherwise the year is marked "year inferred" with the reason.
- Mesa source and documentation were read from the GitHub mirror `chaotic-cx/mesa-mirror` (branch main; its newest freedreno commit is of 2 Dec 2026 20:53 UTC), because gitlab.freedesktop.org and docs.mesa3d.org could not be reached from this session.
- This note builds on, and does not repeat: `research/fps/notes/ocarina-adreno830-driver-mesh.md` (claims adreno830-driver-mesh-NN, here "MESH-NN"), `research/fps/notes/gtav-translation-stack.md` ("translation-stack-NN"), `research/fps/notes/cross-android17-platform.md` ("android17-platform-NN"), and the sibling notes of this folder `translation-layers.md` ("translation-layers-NN", "TL-NN") and `stock-driver.md` ("stock-driver-NN", "SD-NN").

## Summary

1. **GameNative gives the Fold 7 an old Turnip by default.** Any GPU whose name matches Adreno 830–839 gets **Graphics Driver: Wrapper** with **Graphics Driver Version: "Turnip Gen8 V30"** [doc]. V30 is StevenMXZ's release of 1 May 2026, "Built from whitebelyash/mesa-tu8" (translation-stack-26) [doc]. It predates Mesa 26.1.0 (6 May 2026, where the Adreno 830 got its upstream setup), the KGSL wait fix (MR 44838, 8 Oct 2026) and the A8xx VPC cache fix (20 Nov 2026) [doc]; that V30 lacks those fixes is [inferred] from the dates. The 2 Dec DirectX 12 probe ran on it [F7] (SD-47, TL-11, TL-12).
2. **For GTA V, stay on Turnip and try newer Turnip, one change per cool session.** GameNative's own download list (updated 25 Nov 2026) already holds **Turnip Gen8 V38** (StevenMXZ, 19 Oct 2026, Vulkan 1.4.363, "for A8xx GPUs") [doc]. The same release's **Turnip v27.0.0-R1** is a separate zip and most likely the A6xx/A7xx build, because StevenMXZ merged a6xx, a7xx and a8xx into one driver only with R3 (claim 75) [inferred]. Newer builds must be imported: StevenMXZ **v27.0.0-R3 (tag v40, 23 Nov 2026)**, **faux123 v1.2.10 (10 Nov 2026)**, whose author tests every release on an Adreno 830 (an AYN Odin 3) [doc], and Banners-Turnip's daily builds (newest 2 Dec 2026, "not tested on a device") [doc].
3. **Qualcomm's extracted drivers are not a GTA V Enhanced option.** 891.7, 891.11 and 891.14 (5 Oct to 6 Nov 2026) report Vulkan 1.3.351 in FauxVkDB profiles of other Adreno 830 phones (SD-43, MESH-10) [doc]; no profile of 891.17 (24 Nov 2026) was read. On 891.14 VKD3D-Proton reaches only feature level 11_1 by itself (SD-46) [inferred]. Turnip gave 12_0 with tiled resources on the Fold 7 [F7]. The Qualcomm drivers matter for Ocarina, where Qualcomm's shader compiler is much faster than Turnip's (MESH-18, MESH-26) [8E].
4. **GameNative switches LRZ off by itself.** For any driver whose name contains "gen8" it appends `nolrz` to `TU_DEBUG`, after the container's own variables [doc]; that is why the probe shows `TU_DEBUG=noconform,nolrz` [F7]. LRZ is the GPU's early depth test, which skips hidden pixels; upstream re-enabled it for gen8 in Mesa 26.1.0 [doc]. What `nolrz` costs on an Adreno 830 is unmeasured. To test it, take a driver from GameNative's list that states A8xx support and has no "gen8" in its name: "Turnip Adreno Driver T30 (@Mr_Purple_666)" ("Unified: A6XX, A7XX, A8XX") or "Rutabaga-26.10.10" ("compatible with a6xx / a7xx / a8xx"). Run it twice, once with `nolrz` added to `TU_DEBUG` by hand; that changes only LRZ (claim 77) [inferred, untested]. The sibling note's pick, "Turnip v27.0.0-R1" (`translation-layers.md` lines 58 and 328), is probably an A6xx/A7xx build (claim 75). *Corrected 3 Dec 2026 (chain L12.10, D12.72, O12.2, D17.44):* the LRZ arm is the driver A/B's Banners-AIO of 24 Nov 2026 or later (arm B2 of chain O12.2) or R3, not T30 or Rutabaga. GameNative adds `nolrz` only to driver names with "gen8", and the AIO's and R3's names lack it, so they run with LRZ on; they also have Mesa's 4 Nov A8XX LRZ fix, which T30 and Rutabaga, by date, most likely lack, as V30 and V38 do [inferred]. A fair A/B sets `nolrz` the same on both arms: `nolrz` is one of the names in GameNative's `TU_DEBUG` list (**Edit container** › **Environment**, tick it in the `TU_DEBUG` line).
5. **`noconform` does nothing on the Fold 7.** Mesa main has no such name, and Mesa's parser skips unknown names without a warning [doc]. In Turnip Gen8 it only lets multiview count as supported on GPUs without hardware multiview (TL-33), which the Adreno 830 has [inferred].
6. **Upstream Turnip already prefers direct rendering (sysmem) for DXVK and VKD3D-Proton.** Its built-in game table sets `tu_autotune_algorithm=prefer_sysmem` for both, since Mesa 26.1.0: "DX games almost always tend to prefer SYSMEM over GMEM" [doc]. `TU_DEBUG=sysmem` stays the builders' cure when an Adreno 830 shows glitches from tiled (GMEM) rendering, "write page faults" [report]. Add it only if you see glitches.
7. **The game always sees Vulkan 1.3.284 in GameNative.** The container's **Vulkan Version** offers only 1.1, 1.2 and 1.3, and GameNative adds the system driver's patch number, 284 [doc][F7]. So Turnip's Vulkan 1.4 is hidden. DXVK and VKD3D-Proton need only 1.3 (TL-37).
8. **The "One UI" fixes are for the Adreno 740, not the 830.** `FD_DEV_FEATURES=enable_tp_ubwc_flag_hint=1` and the "8 Gen 2 One UI" / "_OneUI" builds fix UI flicker on the 8 Gen 2 [doc]. Upstream Turnip does not program that register on A8xx at all [doc], so on the Fold 7 they most likely do nothing [inferred]. Do not pick "Turnip v26.2.0_R4_OneUI".
9. **Avoid WinNative's "-p" (Performance) Turnip.** It "Forces `KGSL_PROP_PWR_CONSTRAINT = PWR_MAX` at queue creation and re-asserts it every 1000 submissions to keep the GPU at top clocks" [doc]. That breaks the project's start-cool rule. The "-b" (Balanced) build keeps "Standard KGSL power management" [doc].
10. **Ocarina in Banana Native: keep Game settings › GPU driver: System for run A.** *Corrected 3 Dec 2026 (Banana Native v0.3.54 (41b24b42ee, public mirror github.com/Kaoz625/BananaNative), `android/app/src/main/java/dev/nxnative/android/GameSettings.java` lines 353 and 427, `res/values/strings.xml` lines 1051 and 1136, read 3 Dec 2026; chain D3.22):* the path is the game's page (Game settings) › **Performance** › **Speed** › **GPU driver**: **System (the phone's own driver)**, or leave it on **Recommended (System)**. On a POCO F7 Ultra (Adreno 830) Turnip ran Kokiri Forest at 12–14 fps against 23 fps on Qualcomm 891.14 (MESH-18) [8E], and on an AYN Odin 3 R3 was "about 20% behind" the system driver (MESH-15) [8E]. Qualcomm 891.14 is the only custom candidate, unmeasured against the system driver on this game, with two GPU-loss logs (MESH-40, MESH-41).
11. **Apps without a variables screen.** Mesa's Android builds also read Android system properties when the variable is not set: `TU_DEBUG` becomes `debug.mesa.tu.debug`, then `vendor.mesa.tu.debug`, then, only in builds compiled for Android API level below 33, the bare `mesa.tu.debug` (`os_get_android_option` in `src/util/os_misc.c`) [doc]. Whether `adb shell setprop debug.mesa.tu.debug sysmem` works without root on the Fold 7, for Banana Native or Dolphin, is untested [inferred].
12. **Upstream on 3 Dec 2026.** Mesa main is 27.0.0-devel; the newest releases are 26.3.0 (9 Nov) and 26.3.1 (18 Nov 2026) [doc]. On the Adreno 830, upstream Turnip:
    - reports Vulkan 1.4 and 12 MiB of tile memory (GMEM);
    - has LRZ on and UBWC compression up to version 6 through the kernel;
    - offers sparse memory if the kernel has virtual buffers;
    - offers ray queries only if the kernel says ray tracing is enabled;
    - has concurrent binning off by default and no mesh shaders [doc].
    Rob Clark (Qualcomm address) wrote the gen8 base; others, among them Emma Anholt (Igalia address), Danylo Piliaiev, Zan Dobersek and community contributors, fix and extend it (names in Q1) [doc].
13. **Every custom driver loads only inside one app.** libadrenotools loads the driver's library in a private linker space and intercepts only the app's own load of "vulkan." libraries. If the package is missing, it falls back to the system driver without a message on screen [doc]. GameNative only writes "Driver not found: … - Falling back to System driver" to its log [doc]. Nothing on the phone changes and no root is needed.
14. **Android 17 warning.** The library under libadrenotools crashes on upcoming Android 17 builds (android17-platform-15, -19; MESH-35, -36): one more reason not to update. *Corrected 3 Dec 2026 (chain D7.29, D16.50; [FPS 06](../../fps/06-memory-and-platform-stability.md), section 6.3):* the crash (SIGILL in the loader) depends on the Android base, not the API level: Google found it "not reproducible on Android 17 public builds yet" (9 Nov) [vendor], it was reproduced on QPR3 Beta 4 on a Pixel, and a Galaxy S23+ on Samsung's Android 17 ran custom drivers [report]; so exposure starts after One UI 9's CP2A base, with One UI 9.5 at the earliest [inferred]. GameNative's fix #2520 was checked on an AYN Odin 3 under Android 15 [8E], not yet with custom drivers on an Adreno phone on Android 17.
15. **Not reachable from this session:** gitlab.freedesktop.org (open merge requests), docs.mesa3d.org, Phoronix, Android Authority, FauxVkDB, GameNative's download server (no driver package's `meta.json` could be inspected), Reddit, newreleases.io and web.archive.org (Dead ends).

## Q1. Upstream Mesa: how Adreno 830 support entered Turnip, what is on, who works on it

### Takeaway
Turnip's A8xx ("gen8") base came in Mesa 26.0.0 (11 Feb 2026, Rob Clark), and the Adreno 830 itself was set up in 26.1.0 (6 May 2026): its properties, LRZ back on, UBWC 5 and 6, forced cache flushing removed. 26.3.0 (9 Nov 2026) fixed Turnip's KGSL waits. On Mesa main (27.0.0-devel, 3 Dec 2026) the A830 gets:
- Vulkan 1.4, with GMEM and sysmem chosen by autotune (DirectX translators forced towards sysmem), LRZ, UBWC up to 6, FDM, transform feedback and BC textures;
- sparse memory and ray queries only if the kernel allows them;
- concurrent binning off by default and no mesh shaders.
Open merge request status could not be read.

### Cited Findings
- Mesa 26.0.0 is dated 2026-02-11; 26.1.0 2026-05-06; 26.2.0 2026-08-05; 26.3.0 2026-11-09; 26.3.1 2026-11-18 ("Mesa 26.3.1 Release Notes / 2026-11-18") — [26.0.0](https://github.com/chaotic-cx/mesa-mirror/blob/main/docs/relnotes/26.0.0.rst), [26.1.0](https://github.com/chaotic-cx/mesa-mirror/blob/main/docs/relnotes/26.1.0.rst), [26.2.0](https://github.com/chaotic-cx/mesa-mirror/blob/main/docs/relnotes/26.2.0.rst), [26.3.0](https://github.com/chaotic-cx/mesa-mirror/blob/main/docs/relnotes/26.3.0.rst), [26.3.1](https://github.com/chaotic-cx/mesa-mirror/blob/main/docs/relnotes/26.3.1.rst)
- Mesa main's version file reads `27.0.0-devel` — [VERSION](https://github.com/chaotic-cx/mesa-mirror/blob/main/VERSION)
- 26.0.0's A8xx work is Rob Clark's series ("freedreno: Add gen8 device info", "freedreno/common: Add placeholder a8xx device", "freedreno/drm-shim: Add a830", "tu: gen8 descriptor support", "tu: gen8 sampler support", "tu: gen8 support", "freedreno/common: Add A840 and X2-85"), plus Zan Dobersek's "tu/kgsl: wait-only submit handling should not ignore sparse bind commands" — [26.0.0 notes](https://github.com/chaotic-cx/mesa-mirror/blob/main/docs/relnotes/26.0.0.rst)
- 26.1.0 has the A830 setup:
  - Rob Clark: "tu: Re-enable LRZ for gen8", "tu/kgsl: Add UBWC_5 and UBWC_6 support", "freedreno: Rename a830", "freedreno/common: Fix upstream a830 chip_id", "freedreno: Add a829";
  - Zan Dobersek: "freedreno/common: set up a830 properties", "freedreno/common: make a8xx magic regs common between all such devices", "tu/a8xx: remove enforced TU_DEBUG_FLUSHALL";
  - Alexander Koskovich: "freedreno/common: add support for the Adreno 810";
  - Dhruv Mark Collins: the autotune rewrite ("tu: Rewrite autotune in C++", "tu/autotune: Add "Profiled" algorithm", "tu/autotune: Add prefer SYSMEM/GMEM mode"), plus "tu+util: Prefer SYSMEM for DXVK/VKD3D".
  — [26.1.0 notes](https://github.com/chaotic-cx/mesa-mirror/blob/main/docs/relnotes/26.1.0.rst)
- 26.2.0:
  - Danylo Piliaiev: "tu: Disable concurrent binning by default due to perf regressions", "tu/a8xx: Set real storage/texel buffer size limits", "tu/a8xx: Fix reading border_color from sampler memory";
  - Rob Clark: "tu: Disable preemption for counters on gen8", and performance-counter table work ("freedreno/registers: Generate perfcntr tables");
  - Connor Abbott: gen8 firmware support in qrisc;
  - Valentine Burley: "tu: Implement deferred image creation for ANB and AHB", "tu: Add shared image support on Android".
  — [26.2.0 notes](https://github.com/chaotic-cx/mesa-mirror/blob/main/docs/relnotes/26.2.0.rst)
- 26.3.0:
  - 13 `tu/kgsl:` commits by Danylo Piliaiev (waits, sync files, error handling), among them "tu/kgsl: Prevent indefinite wait times for 0 timeout waits", "tu/kgsl: Correctly merge timestamps and sync files" and "tu/kgsl: Select the earliest timestamp for wait-any";
  - Lakshman Chandu Kondreddy: "freedreno: Add chip-id support for A830v1";
  - Rob Clark: "tu: Fix gen8 TEX_LINE_OFFSET";
  - Utkarsh Dalal: "freedreno: add 2 slice Adreno 840 chip id";
  - airidosas252: "freedreno/fdl: Use NUM_ELEMENTS for A8XX buffer descriptors".
  — [26.3.0 notes](https://github.com/chaotic-cx/mesa-mirror/blob/main/docs/relnotes/26.3.0.rst)
- 26.3.1 has no A8xx line; its Turnip lines are "tu: Disable LRZ for imported depth images" and "vulkan/android: Force linear for depth AHBs when compression disabled" (Valentine Burley) — [26.3.1 notes](https://github.com/chaotic-cx/mesa-mirror/blob/main/docs/relnotes/26.3.1.rst)
- Turnip features new per release: 26.0.0 "VK_KHR_robustness2 on Turnip"; 26.1.0 "VK_QCOM_image_processing on Turnip", "VK_EXT_present_timing"; 26.3.0 "VK_QCOM_rotated_copy_commands on Turnip"; main's pending list has no Turnip mesh-shader entry — [26.3.0 notes](https://github.com/chaotic-cx/mesa-mirror/blob/main/docs/relnotes/26.3.0.rst); [new_features.txt](https://github.com/chaotic-cx/mesa-mirror/blob/main/docs/relnotes/new_features.txt)
- Device-table changes after 26.3.0, from the commit feed of `freedreno_devices.py`:
  - 2026-11-19 "freedreno/common: Rework gen8 VPC GMEM cache" (rob.clark@oss.qualcomm.com);
  - 2026-11-20 "freedreno/common: fix A8XX VPC position cache size typos" and "freedreno: Add chip-id support for Adreno 831";
  - 2026-11-24 "freedreno/a8xx: Implement QCTDD10982019 for gen8" and "freedreno/a8xx: Fix gen8 fibers_per_sp";
  - 2026-11-25 "freedreno: name the a830 drm/msm reports "Adreno (TM) 830"" (lumag);
  - 2026-11-27 "freedreno: Add Adreno 825";
  - 2026-12-01 "freedreno: Add chip-id support for Adreno X2-45".
  — [feed](https://github.com/chaotic-cx/mesa-mirror/commits/main/src/freedreno/common/freedreno_devices.py.atom)
- The Adreno 830 entry, verbatim:
  - `GPUId(chip_id=0x44050001, name="Adreno (TM) 830"), # KGSL` and `GPUId(chip_id=0x44050100, name="Adreno (TM) 831"), # KGSL`;
  - `[a7xx_base, a7xx_gen3, a8xx_base, a8xx_gen1, a8xx_vpc_cache_lg]`;
  - `gmem_size = 12 * 1024 * 1024`, `num_ccu = 6`, `num_slices = 3`, `cs_shared_mem_size = 32 * 1024`.
  — [freedreno_devices.py](https://github.com/chaotic-cx/mesa-mirror/blob/main/src/freedreno/common/freedreno_devices.py)
- The current device table has no `65 * 1024` left (the VPC typo is gone) — [freedreno_devices.py](https://github.com/chaotic-cx/mesa-mirror/blob/main/src/freedreno/common/freedreno_devices.py)
- `a8xx_base` sets `supports_double_threadsize = False`, and `a7xx_gen3` sets `has_ray_intersection = True, has_sw_fuse = True`. The table notes "For a8xx, the chicken bit and most other non-ctx reg programming moves into the kernel" — [freedreno_devices.py](https://github.com/chaotic-cx/mesa-mirror/blob/main/src/freedreno/common/freedreno_devices.py)
- Vulkan version: `#define TU_API_VERSION VK_MAKE_VERSION(1, 4, VK_HEADER_VERSION)` and `props->apiVersion = ((pdevice->info->chip >= 7) ? TU_API_VERSION : VK_MAKE_VERSION(1, 3, VK_HEADER_VERSION))`. The conformance field is the constant `.major = 1, .minor = 4, .subminor = 6, .patch = 1` for every GPU — [tu_device.cc](https://github.com/chaotic-cx/mesa-mirror/blob/main/src/freedreno/vulkan/tu_device.cc)
- Mesa's own driver page still says "Turnip is a Vulkan 1.3 driver for Adreno 6xx GPUs." (outdated against the code above) — [freedreno.rst](https://github.com/chaotic-cx/mesa-mirror/blob/main/docs/drivers/freedreno.rst)
- Identity: `p->driverID = VK_DRIVER_ID_MESA_TURNIP`; `props->deviceID = pdevice->dev_id.chip_id`; name "Turnip Adreno (TM) %s" or "Turnip %s" plus `" (raytracing disabled)"` when the fuse says so — [tu_device.cc](https://github.com/chaotic-cx/mesa-mirror/blob/main/src/freedreno/vulkan/tu_device.cc)
- Ray query: `.KHR_ray_query = has_raytracing`. The rule is `bool has_raytracing = device->info->props.has_ray_intersection && (!device->info->props.has_sw_fuse || device->has_raytracing);`, and on KGSL `device->has_raytracing = tu_kgsl_get_raytracing(fd)` reads `KGSL_PROP_IS_RAYTRACING_ENABLED` — [tu_device.cc](https://github.com/chaotic-cx/mesa-mirror/blob/main/src/freedreno/vulkan/tu_device.cc); [tu_knl_kgsl.cc](https://github.com/chaotic-cx/mesa-mirror/blob/main/src/freedreno/vulkan/tu_knl_kgsl.cc)
- Sparse: `features->sparseBinding = pdevice->has_sparse` with `device->has_sparse = kgsl_is_virtual_bo_supported(fd)` on KGSL; 26.1.0 has "tu/kgsl: Better detection of sparse support" — [tu_device.cc](https://github.com/chaotic-cx/mesa-mirror/blob/main/src/freedreno/vulkan/tu_device.cc); [tu_knl_kgsl.cc](https://github.com/chaotic-cx/mesa-mirror/blob/main/src/freedreno/vulkan/tu_knl_kgsl.cc)
- UBWC: the KGSL backend maps `KGSL_UBWC_1_0` to `KGSL_UBWC_6_0`; GMEM size is `debug_get_num_option("TU_GMEM", info.gmem_sizebytes)`; "preemption is always supported on kgsl" — [tu_knl_kgsl.cc](https://github.com/chaotic-cx/mesa-mirror/blob/main/src/freedreno/vulkan/tu_knl_kgsl.cc)
- FDM, transform feedback, BC: `.EXT_fragment_density_map = true`, `.EXT_transform_feedback = true`, `features->textureCompressionBC = !pdevice->info->props.is_a702` — [tu_device.cc](https://github.com/chaotic-cx/mesa-mirror/blob/main/src/freedreno/vulkan/tu_device.cc)
- GMEM or sysmem per render pass: `use_sysmem_rendering()` forces sysmem for `TU_DEBUG(SYSMEM)`, "Can't fit attachments into gmem", "Render area is empty", "Uses tessellation shaders", a pass that disabled GMEM, transform feedback or primitive-generated queries without hardware binning, and "Too many tiles and HW binning is not possible". `TU_DEBUG(GMEM)` forces GMEM; otherwise autotune decides — [tu_cmd_buffer.cc](https://github.com/chaotic-cx/mesa-mirror/blob/main/src/freedreno/vulkan/tu_cmd_buffer.cc)
- Turnip's game table: `<engine engine_name_match="DXVK|vkd3d">` with the comment "DX games almost always tend to prefer SYSMEM over GMEM, so we just hardcode this for DXVK and VKD3D-Proton." and `<option name="tu_autotune_algorithm" value="prefer_sysmem" />`. vkd3d also gets `tu_enable_softfloat32` and `tu_dont_reserve_descriptor_set`; no GTA V entry — [00-turnip-defaults.conf](https://github.com/chaotic-cx/mesa-mirror/blob/main/src/freedreno/vulkan/00-turnip-defaults.conf)
- Concurrent binning: `B("tu_allow_concurrent_binning", False, "Allow concurrent binning on A7XX+, the CB is disabled by default because it regresses performance on desktop games", …)` — [tu_drirc_gen.py](https://github.com/chaotic-cx/mesa-mirror/blob/main/src/freedreno/vulkan/tu_drirc_gen.py)
- The One UI hint is an Adreno 740 toggle: "On a740 TPL1_DBG_ECO_CNTL1.TP_UBWC_FLAG_HINT must be the same between all drivers in the system, somehow having different values affects BLIT_OP_SCALE. We cannot automatically match blob's value, so the best thing we could do is a toggle." (`bool enable_tp_ubwc_flag_hint`). It is used only when Turnip writes `REG_A6XX_TPL1_DBG_ECO_CNTL1`, and the A8xx magic-register list has no `TPL1_DBG_ECO_CNTL1` — [freedreno_dev_info.h](https://github.com/chaotic-cx/mesa-mirror/blob/main/src/freedreno/common/freedreno_dev_info.h); [tu_cmd_buffer.cc](https://github.com/chaotic-cx/mesa-mirror/blob/main/src/freedreno/vulkan/tu_cmd_buffer.cc); [freedreno_devices.py](https://github.com/chaotic-cx/mesa-mirror/blob/main/src/freedreno/common/freedreno_devices.py)
- Who: the commit feeds show Rob Clark at rob.clark@oss.qualcomm.com and Emma Anholt at anholt@igalia.com; other recent freedreno authors are werman, 39ali, valentineburley, lkondred, lumag, zdobersek, kkajallll and slimstalker — [freedreno feed](https://github.com/chaotic-cx/mesa-mirror/commits/main/src/freedreno.atom); [device-table feed](https://github.com/chaotic-cx/mesa-mirror/commits/main/src/freedreno/common/freedreno_devices.py.atom)
- Upstream has no Turnip mesh shaders; the only hardware A8xx mesh path is out of tree and needs the kernel's AQE (MESH-30, MESH-31) — repository note `research/fps/notes/ocarina-adreno830-driver-mesh.md`

### Inferences
- The Adreno 830 is usable upstream from Mesa 26.1.0 (6 May 2026). Earlier "gen8" builds (Jan–Apr 2026) ran on the A830 through out-of-tree patches (whitebelyash's mesa-tu8), the base of GameNative's default V30.
- A build from Mesa main dated after 20 Nov 2026 has the 26.3 KGSL fixes, the VPC cache rework and the typo fix. One dated after 25 Nov 2026 also has the "Adreno (TM) 830" naming and the gen8 `fibers_per_sp` fix.
- `enable_tp_ubwc_flag_hint` only changes a register that Turnip writes on A6xx/A7xx, and that register is not in the A8xx list. So on an Adreno 830 the flag most likely changes nothing in upstream Turnip; a fork could differ.
- With `prefer_sysmem` built in for DXVK and VKD3D-Proton, `TU_DEBUG=sysmem` for GTA V on a Mesa ≥ 26.1 build only also stops "the other mode … in some high-confidence cases" (Mesa's words, Q6). It changes little for speed and is a glitch workaround, not a speed setting.
- Whether the Fold 7's kernel reports ray tracing as enabled is unknown. Through GameNative the name is rewritten (TL-12), so the " (raytracing disabled)" suffix could not show in the probe. *Corrected 3 Dec 2026 ([custom-drivers check](verification/custom-drivers.verify.md), "Added 3 Dec 2026", item 15; chain D12.73):* the name is not rewritten: "Adreno (TM) 830 ()" is Turnip Gen8's own (TL-12). The fuse is most likely on [inferred]: V30's source (mesa-tu8 at `d185f62a24`) offers the A830's ray queries only if KGSL reports the fuse on, and otherwise, or if the query fails, ends the GPU name " (raytracing disabled)" [doc]; the probe's name on the phone, "Adreno (TM) 830 ()", lacks that suffix [F7]. A direct read is still to come.

### Gaps
- Open merge requests for a8xx (mesh shaders, AQE, performance) and their status: GitLab was unreachable (proxy refusal, then "disallowed by the site's robots.txt" through the research tool).
- Employers of Danylo Piliaiev, Zan Dobersek, Connor Abbott, Dhruv Mark Collins, Valentine Burley, Dmitry Baryshkov and the others, and the real names behind feed handles such as lumag and slimstalker: not visible in the feeds read; no funding statement (Valve, Google, Linaro) was read.
- No Khronos conformance submission for Turnip on any A8xx GPU was looked up in this session; repository report 02 found none.

## Q2. Community Turnip builds for Adreno 8xx: newest release, base, patches, fixes, A830 issues

### Takeaway
On 3 Dec 2026 the newest A830-capable community Turnips are:
- Banners-Turnip's daily build (2 Dec);
- Swap2-Turnip 0.1.1 (28 Nov), tested on a POCO F7 Ultra;
- StevenMXZ R3/v40 (23 Nov), one driver for A6xx–A8xx with mesh by compute;
- faux123 v1.2.10 (10 Nov), tested on an AYN Odin 3;
- StevenMXZ V39 (7 Nov).
GameNative's list stops at V38/R1 and Rutabaga (October). Weab-chan's builds (Oct 2025) predate gen8, K11MCH1's A8xx build is a January 2026 beta, and MrPurple's newest is T30 (17 Aug 2026).

### Cited Findings
- StevenMXZ, page 1 and feed:
  - "Turnip v27.0.0-R3" (tag v40), updated 2026-11-23T13:21:03Z: "v27-R3/v40 build from upstream mesa", "Vulkan Version 1.4.368", "Now, a6xx, a7xx, a8xx, and all patches are built into a single driver, making future builds easier to maintain." — [releases](https://github.com/StevenMXZ/Adreno-Tools-Drivers/releases); [feed](https://github.com/StevenMXZ/Adreno-Tools-Drivers/releases.atom)
  - "Turnip Gen8 V39 / Turnip v27.0.0-R2" (tag v39), 2026-11-07T16:03:53Z: "V39 / v27-R2 build from upstream mesa", "V39 patched with extra patchs unmerged for AAA games/performance", "use unpatched if you have issues", "Vulkan Version 1.4.367" — [releases](https://github.com/StevenMXZ/Adreno-Tools-Drivers/releases); [feed](https://github.com/StevenMXZ/Adreno-Tools-Drivers/releases.atom)
  - "Turnip Gen8 V38 / Turnip v27.0.0-R1" (tag v27.0.0-R1), 2026-10-19T08:53:15Z: "for A8xx GPUs ( a840, a830, a829, a825, 810)", built from whitebelyash/mesa-unified turnip/gen8 "+ mesa Upstream", "V38 patched with Winnative patchs/hacks", "added some new patchs from Hugo/Vauzi", "mesa now is 27.0.0, some previous patchs were merged to upstream", "Vulkan Version 1.4.363" — [releases](https://github.com/StevenMXZ/Adreno-Tools-Drivers/releases); [feed](https://github.com/StevenMXZ/Adreno-Tools-Drivers/releases.atom)
  - "Gamesir Turnip Drivers (Rutabaga)" (tag gamesir), 2026-10-14T15:56:03Z: "Turnip drivers extracted from Gamehub", "compatible with a6xx / a7xx / a8xx (and with 8Gen6 support)", "It seems to have fixes for some PC games like Uncharted / Cyberpunk / Spiderman." — [releases](https://github.com/StevenMXZ/Adreno-Tools-Drivers/releases)
- StevenMXZ, page 2 (year inferred 2026, between V38 of Oct 2026 and the January 2026 V-series):
  - "Turnip Gen8 V37 / Turnip v26.3.0-R6" (tag v37), 30 Sep: "Vulkan Version 1.4.363", a fix for "a740 devices with tearing bug";
  - V36, 8 Sep (1.4.359); V35, 24 Aug (1.4.359); V34, 4 Aug (1.4.354): all "build from: https://github.com/whitebelyash/mesa-unified/tree/turnip/gen8 + Mesa Upstream";
  - V33, 14 Jul (1.4.354, "Experimental support for A8xx GPUs"); V32, 9 Jun (1.4.352, mesa-unified only).
  — [page 2](https://github.com/StevenMXZ/Adreno-Tools-Drivers/releases?page=2)
- StevenMXZ, pages 3–6 (year inferred 2026):
  - "Turnip Gen8 V31" (gen_8_v31), 15 May, mesa-unified turnip/gen8;
  - "Turnip Gen8 V30" (gen_8_v30), 1 May, "Built from whitebelyash/mesa-tu8", no Vulkan version stated; "Turnip Gen8 V29", 26 Apr; "Turnip Gen8 V28", 15 Apr; "Turnip Gen8 V27", 30 Mar; "Turnip Gen8 V26", 2 Mar, "Upstream Mesa commits plus mesa-tu8 patchset-head-v2";
  - "Turnip Gen8 V25" (tag v27), 9 Feb: "fix rendering in some games like Cyberpunk, Forza Horizon 4/5, and Resident Evil 4 Remake";
  - "Turnip (Gen8) V23", 26 Jan: "Use TU_DEBUG deck_emu if you have problems starting any game";
  - V10 to V19, 12–15 Jan: "Turnip with initial support for Adreno a8xx Series (a810/a825/a829/a830/a840)".
  — [page 3](https://github.com/StevenMXZ/Adreno-Tools-Drivers/releases?page=3); [page 4](https://github.com/StevenMXZ/Adreno-Tools-Drivers/releases?page=4); [page 5](https://github.com/StevenMXZ/Adreno-Tools-Drivers/releases?page=5); [page 6](https://github.com/StevenMXZ/Adreno-Tools-Drivers/releases?page=6)
- StevenMXZ's R-series up to v26.3.0-R5 (8 Sep) is "for Adreno A7xx And A6xx" ("Based on latest commits from mesa"); R3/v40 is the first one stated to cover a8xx — [page 2](https://github.com/StevenMXZ/Adreno-Tools-Drivers/releases?page=2); [releases](https://github.com/StevenMXZ/Adreno-Tools-Drivers/releases)
- Banners-Turnip: hourly-to-daily builds from Mesa main, all marked "Automated build from Mesa `main`: checked by CI, **not tested on a device.**":
  - newest "Turnip v27.0.0-20261202" (assets 2026-12-02T11:15:14Z), Mesa `3d0986d` of 2026-12-02, Vulkan 1.4.368;
  - five variants: Standard, A8xx (experimental), A710/A720/A722, 8 Gen 2 One UI, Banners-AIO.
  — [releases](https://github.com/The412Banner/Banners-Turnip/releases)
- Banners-Turnip tips and the One UI variant: "`TU_DEBUG=sysmem` if an A830 looks glitchy, `TU_DEBUG=deck_emu` if a game won't start"; "Equivalent switch without changing driver: `FD_DEV_FEATURES=enable_tp_ubwc_flag_hint=1`"; the 8 Gen 2 row reads "Adreno 740 (8 Gen 2) with UI flicker, e.g. Samsung One UI" — [releases](https://github.com/The412Banner/Banners-Turnip/releases)
- Banners-Turnip in every driver:
  - the DirectX 12 wait fix (MR 44838, Danylo Piliaiev, found by The412Banner; large gains on an Adreno 750);
  - a sync crash fix (commit `1da50a1b`);
  - `tu_enable_ssbo_emulation` for MIO and UNCHARTED on Adreno 7xx;
  - `mr46551_vpc_typos.py`, which now only checks that Mesa has the A8xx VPC fix.
  — [releases](https://github.com/The412Banner/Banners-Turnip/releases)
- Banners-Turnip A8xx patches:
  - `a8xx_shared_mem.py` raises compute shared memory from 32 to 64 KiB, known issue "Vulkan conformance tests above 32 KiB fail on an Adreno 830" (Banners-AIO keeps 32 KiB);
  - `a8xx_no_double_threadsize.py` keeps Mesa's `supports_double_threadsize = False`; without it subgroup operations "returns wrong results on an Adreno 830";
  - Max's WinNative series 0001–0005 (mesh shaders via compute, wave32, cube-map sanitizing, bindless descriptor invalidation, command-stream fetch fixes);
  - DroidDeck's `0006-ir3-shuffle-broadcast.patch`;
  - Banners-AIO: "Its recipe was tested on an Adreno 830, 750 and 722 before it joined these builds; each hourly build is still only checked by CI."
  — [releases](https://github.com/The412Banner/Banners-Turnip/releases)
- faux123 v1.2.10, updated 2026-11-10T18:43:07Z. Adreno 8xx fixes:
  - buffers over 1 GiB no longer wrap (Unreal Engine 5.5+ through vkd3d-proton);
  - partial LRZ fast clears fixed (Conan Exiles named upstream);
  - random GPU faults from stale addresses of unused shader stages;
  - a wait before register read-back (650 and 8xx);
  - also an autotune crash risk with multi-threaded recording.
  Tested devices include "AYN Odin 3 (830)". v1.2.9 (2026-11-09) added the Adreno 825; v1.2.8 cheaper render-pass clears; v1.2.5 reverted v1.2.4 ("compressed display buffers are back on" for Adreno 8xx; Odin 3 `oit_linked_lists` 16.5 ms, down from 17.4 ms on v1.2.4) — [feed](https://github.com/faux123/turnip-faux123-driver/releases.atom)
- faux123's README: "**Everything here is verified on one device: my AYN Odin 3, the 12 GB model, Adreno 830.**"; tested on "Android 15, rootless"; packaging "AdrenoTools `.adpkg.zip`: `libvulkan_freedreno.so` plus `meta.json`"; GameNative install "Settings, then Emulation, then Driver Manager, then import. The imported driver appears under **Graphics Driver Version**" — [README](https://github.com/faux123/turnip-faux123-driver)
- whitebelyash/AdrenoToolsDrivers:
  - "Mainline Turnip v32" (tu_v32, turnip/gen8 branch) and "Stable Turnip v2" (stu_v2, turnip/26.2, updated to 26.2.3), both updated 2026-09-19;
  - GPUs 840, 830, 829, 825, 812, 810; v32 known issue: swizzling glitches in Eden;
  - most entries: "GMEM rendering produces glitchy picture on A830 (write page faults)", fix `TU_DEBUG=sysmem`; GMEM is "pretty much useless for PC emulation anyway"; `TU_DEBUG=deck_emu` spoofs a Steam Deck.
  — [feed](https://github.com/whitebelyash/AdrenoToolsDrivers/releases.atom)
- WinNative-Emu: "WN-Turnip 1.19", updated 2026-09-30T17:46:51Z, Mesa `30da39187` (26.3.0-devel), "a Mesa-only refresh"; 1.18 (2026-09-29) lists "add mesh shaders and wave32 subgroups for DX12 Ultimate" and "Cache retired A8XX command buffers to avoid Rebirth GPU hangs" — [feed](https://github.com/WinNative-Emu/Drivers/releases.atom)
- WinNative variants: Balanced "Slightly relaxed GMEM autotuner. Standard KGSL power management. Best for most games and battery life."; Performance "Aggressive GMEM autotuner. Forces `KGSL_PROP_PWR_CONSTRAINT = PWR_MAX` at queue creation and re-asserts it every 1000 submissions to keep the GPU at top clocks. Higher framerate, higher power draw." — [README](https://github.com/WinNative-Emu/Drivers)
- Swap2-Turnip:
  - 0.1.1, updated 2026-11-28T09:38:47Z, Mesa `2648b2059f` plus patches 0001, 0002, 0004, 0005, "For: Swap2-Native on Adreno 8xx phones with Android 16", tested on a POCO F7 Ultra (Adreno 830);
  - 0.1.0 (2026-11-23) added an IMapper 5 backend for "Android 16 devices that ship only IMapper 5".
  — [feed](https://github.com/mamcjr/Swap2-Turnip/releases.atom)
- Swap2-Turnip README patches:
  - 0002: linear swapchain buffers "when the gralloc backend is the fallback";
  - 0003: a build-time `TU_DEBUG` default, because "the app loads the driver before it sets the game's environment, so TU_DEBUG cannot be passed there";
  - 0004: "a u_gralloc backend for IMapper 5's stable C API without libui … loaded through libvndksupport's `android_load_sphal_library`";
  - 9003: `TU_RP_NOWFI=1` (property `debug.mesa.tu.rp.nowfi`).
  — [README](https://github.com/mamcjr/Swap2-Turnip)
- MrPurple666, release list (year inferred 2026 from Mesa 26.x-devel):
  - "turnip_mrpurple_T30-toasted.adpkg", 17 Aug, "Driver 26.3.0-devel; Vulkan 1.4.359", "Unified: A6XX, A7XX, A8XX", "Partially dropped A710 and A720 for now";
  - T29, 9 Jul ("Improved compatibility with 810/829/830"); T26, 7 Mar (26.1.0-devel, 1.4.344, "Update of the Whitebelyash MESA source").
  The Atom feed shows only older entries, all updated 2025-06-01 (newest "turnip-24.1.0 … T-Alpha-15", Vulkan 1.3.279) — [releases](https://github.com/MrPurple666/purple-turnip/releases); [feed](https://github.com/MrPurple666/purple-turnip/releases.atom)
- K11MCH1:
  - "v26.0.0 - Revision 8 + super beta 8xx support" (rc08), updated 2026-01-08T13:52:20Z, Vulkan 1.4.335: a8xx support "very" beta and hacky, with an "a830v2 descriptor hack";
  - known issue: a crash on an a840 with Minecraft (Pojav glow-worm) that left the default driver unrecoverable until a reboot;
  - the "ONE UI bug" setting `FD_DEV_FEATURES = enable_tp_ubwc_flag_hint=1` appears in rc04 (2025-11-22) to rc08;
  - newest releases are Qualcomm v840 and v837 (2026-01-14).
  — [feed](https://github.com/K11MCH1/AdrenoToolsDrivers/releases.atom)
- Weab-chan/freedreno_turnip-CI: newest "Turnip - 25.3.0-devel - Oct 11, 2025" (updated 2025-10-12T08:39:22Z, commit `bbdd688`, a `force_sysmem_no_autotuner` patch in the `_patched` zip); no A8xx mention — [feed](https://github.com/Weab-chan/freedreno_turnip-CI/releases.atom)
- airidosas252's out-of-tree native mesh path needs the kernel's AQE; developed on an Adreno X2-90 laptop and partly an Adreno 840 phone; base 20 Nov 2026 (MESH-31) — repository note
- R3/v40 mesh is compute emulation (MESH-14). On the Odin 3 R3 is about 20 % behind the system driver at Kokiri (MESH-15) and hung twice in Mario Kart World (MESH-17). FauxVkDB on an Adreno 830: R3 "68% slower overall", V39 Patched "5% faster overall" against a stock build (MESH-33) — repository note

### Inferences
- Only faux123 (Odin 3, Android 15) and Swap2-Turnip (POCO F7 Ultra, Android 16) state tests on an Adreno 830. Banners' daily builds are CI-only; StevenMXZ states no test device. No build states a test on a Samsung phone with an Adreno 8xx or on One UI 8.0 (faux123 v1.2.10 was tested on Galaxy S10 to S23, Adreno 640 to 740).
- GameNative's default V30 (1 May 2026) predates Mesa 26.1.0 (6 May), so it relies on mesa-tu8's own A830 setup rather than upstream's. It predates MR 44838 (8 Oct), so it most likely has the blocking-wait fault that translation-stack-28 describes for DirectX 12, unless mesa-tu8 fixed it separately (not checked).
- V38 (19 Oct) is the newest A8xx driver in GameNative's own list and postdates MR 44838. It predates the 20 Nov VPC fix. Banners says one VPC typo "reportedly hung apps on an Adreno 840"; the A830 is in the same cache group (report 02), but no A830 hang is reported.
- "Turnip v27.0.0-R1" is most likely not an A8xx build. The V38/R1 release text describes only V38 ("V38 build from:" the gen8 branch, "for A8xx GPUs"); GameNative stores the two as separate zips (`Turnip_Gen8_V38.zip`, `Turnip_v27.0.0-R1.zip`); StevenMXZ's R-series up to R5 is "for Adreno A7xx And A6xx"; and R3's note says "Now, a6xx, a7xx, a8xx, and all patches are built into a single driver". R1 is built on Mesa 27.0.0-devel, which knows the A830 upstream, so it may still start on the Fold 7; untested.
- `deck_emu` exists only in patched gen8 builds (`a8xx_gen8.patch`, "the Steam Deck spoof"). Upstream skips the name (Q6).
- Repository stale point: the `whitebelyash/freedreno_turnip-CI` name used by Eden and Banana Native probably points at the same project as `whitebelyash/AdrenoToolsDrivers`. Both READMEs downloaded byte-identical (1,698 bytes each), which suggests a rename with a redirect. Not verified on GitHub's side.

### Gaps
- MaxsTechReview/Turnip: README not found (404); its mesh and wave32 work is known only through Banners' credits and MESH-14.
- Release notes of GameNative's own "Turnip Gen8 V30" package (its exact Mesa commit, whether it forces `FLUSHALL` on a8xx): the package host was unreachable.
- No zip of any build was inspected; `meta.json` names (which decide GameNative's `nolrz` rule) are unknown for imported builds.

## Q3. Community-extracted Qualcomm drivers for Adreno 8xx

### Takeaway
The newest Qualcomm drivers for the Adreno 830 are the 891.x series:
- 891.7 (5 Oct 2026, "extracted from Honor Firmware");
- 891.11 (23 Oct 2026, "extracted from Xiaomi sources");
- 891.14 (6 Nov 2026) and 891.17 (24 Nov 2026), credited to OnickerMeow.
They report Vulkan 1.3.351 on Adreno 830 phones, keep Qualcomm's fast compiler and add a few features. But they do not give VKD3D-Proton feature level 12_0 by themselves, and none is in GameNative's list. Older lines (800.x, 819, 837, 840, 842.x, 849, 863.1) come from GameHub, Quest headsets, Ray-Ban glasses and an "8Gen6" source. Most target A7xx; 842.x and 863.1 target 8 Elite or A8xx.

### Cited Findings
- v891.17: page "24 Nov, 16:32", feed updated 2026-11-24T16:44:18Z, "Qualcomm Driver v891.17 for Adreno A8xx", "Credits to OnickerMeow"; no source device stated — [releases](https://github.com/StevenMXZ/Adreno-Tools-Drivers/releases); [feed](https://github.com/StevenMXZ/Adreno-Tools-Drivers/releases.atom)
- v891.14: 2026-11-06T00:23:02Z, "Qualcomm Driver v891.14 for Adreno A8xx", "Credits to OnickerMeow" — [feed](https://github.com/StevenMXZ/Adreno-Tools-Drivers/releases.atom)
- v891.11: 2026-10-23 (feed 21:58:26Z), "extracted from Xiaomi sources" — [releases](https://github.com/StevenMXZ/Adreno-Tools-Drivers/releases)
- v891.7: page "05 Oct, 19:49", feed updated 2026-10-20T15:21:24Z (a later edit), "extracted from Honor Firmware." — [releases](https://github.com/StevenMXZ/Adreno-Tools-Drivers/releases); [feed](https://github.com/StevenMXZ/Adreno-Tools-Drivers/releases.atom)
- v886.6 (2026-11-24): "for Adreno A7xx (android 13 or newer)", "Credits to OnickerMeow and Hugo" — not for the 830 — [releases](https://github.com/StevenMXZ/Adreno-Tools-Drivers/releases)
- v863.1 exists twice:
  - tag v863.1, 7 Mar (year inferred 2026): "Only for Adreno A8xx", "Qualcomm driver v863.1 from 8Gen6 Sources";
  - tag v863.1_a7xx, 2026-05-23: "for Adreno A7xx, And A6xx", "extracted from Quest Ray-Ban Display".
  — [page 4](https://github.com/StevenMXZ/Adreno-Tools-Drivers/releases?page=4); [releases](https://github.com/StevenMXZ/Adreno-Tools-Drivers/releases)
- v849 (StevenMXZ, 8 Mar, year inferred 2026): "extracted from Quest Ray-Ban Display", A7xx and A6xx — [page 4](https://github.com/StevenMXZ/Adreno-Tools-Drivers/releases?page=4)
- K11MCH1's extracted drivers:
  - v842.6, 30 Sep (year inferred 2025): "Qualcomm drivers v842.6 extracted from 8 gen 5 device for Elite devices", works in Winlator and GameHub, other emulators "may have issues";
  - v819.2, 13 Aug (year inferred 2025): "extracted from Meta Quest 3";
  - v837 (Quest 3, Vulkan 1.3.295) and v840 ("Meta Ray-Ban Glasses"), both 2026-01-14: "For a7xx. Maybe a6xx."
  — [page 2](https://github.com/K11MCH1/AdrenoToolsDrivers/releases?page=2); [feed](https://github.com/K11MCH1/AdrenoToolsDrivers/releases.atom)
- crueter/GameHub-8Elite-Drivers (the feed now shows the eden-emulator organisation): "GameHub's 842.8 Adreno 8xx Driver" and 842.6 (2025-10-27); 800.51, 800.46, 800.40 (2025-09-13); 800.35 (2025-05-27); 800.34 (2025-05-25); no changelogs — [feed](https://github.com/crueter/GameHub-8Elite-Drivers/releases.atom)
- On Adreno 830 phones (FauxVkDB): 891.14 is build `bb2281a779` of 12 Oct 2026, Vulkan 1.3.351, 189 extensions; 891.11 and 891.7 also 1.3.351; Qualcomm 849 reports Vulkan 1.4.295 with 177 extensions (SD-43). Against the stock build 891.14 has "+24 −6" extensions and three more residency features (SD-44) — sibling note `stock-driver.md`
- On 891.14 VKD3D-Proton reaches 11_1 by itself (tiled resources tier 1 at best); on any stock build 12_0 only by the override (SD-46) — sibling note `stock-driver.md`
- 891.14 has no `VK_EXT_mesh_shader` on the Adreno 830 (MESH-10). It ran Kokiri Forest at 22.7–23.3 fps against 12–14 fps on Turnip (MESH-18, POCO F7 Ultra). It has two GPU-loss logs and 3.5–4.4 s first-use stalls in Banana Native (MESH-41) — repository note
- A picked custom Qualcomm driver (842.8) was silently replaced by the system driver on an S25 with Android 17 (MESH-39) — repository note
- GameNative patches "v762" for stock drivers "512.530" and "512.502" by writing one byte into `notadreno_utils.so` (`FileUtils.writeToBinaryFile(driverPath + "notadreno_utils.so", 0x2680, 3)`, value 2 for 512.502) — [AdrenotoolsManager.java](https://github.com/utkarshdalal/GameNative/blob/master/app/src/main/java/com/winlator/contents/AdrenotoolsManager.java)

### Inferences
- For GTA V Enhanced, every Qualcomm driver fails the gate the probe checks: feature level 12_0 needs tiled resources tier 2, which Turnip had on the Fold 7 and 891.14 lacks (SD-46). For GTA V Legacy (Direct3D 11 through DXVK) the 12_0 gate does not apply, so a Qualcomm driver could be tried there. It is unmeasured on the Fold 7.
- The v762 patch targets 512.530 and 512.502 stock drivers. The Fold 7 runs 512.800.39, so it does not apply.
- The source device is stated only for 891.7 (Honor) and 891.11 (Xiaomi). 891.14 and 891.17 have no stated origin; treat them as unverified binaries.

### Gaps
- Origin of GameNative's "v762", "v805", "8E-805.0" and "adreno_762.10": two searches found nothing.
- No measurement of any extracted Qualcomm driver on the Fold 7 itself.
- Whether 891.x keeps working on Samsung's One UI 8.0 kernel: no Samsung report found; the S25 reports in MESH-38 to -41 are on Android 17.

## Q4. What each app bundles, offers and picks by default

### Takeaway
- **GameNative** picks Wrapper + "Turnip Gen8 V30" for Adreno 83x, adds `nolrz`, reports Vulkan 1.3.x, and offers 120 downloadable drivers (newest Turnip V38/R1, Rutabaga 26.10.10, MrPurple T30; Qualcomm 842.x/849/800.x) plus import.
- **Banana Native** defaults to the system driver and fetches from six sources.
- **Dolphin** installs a driver package from a file.
- **Eden's** fetcher recommends "Mr. Purple T30" for Adreno 711–899.
- **Winlator forks** install from Settings › Adrenotools GPU Drivers; **Bannerlator** defaults Adreno to "turnip-sdk36".

### Cited Findings
- GameNative's defaults by GPU, in this order:
  - Adreno 6xx/7xx: "Turnip v26.2.0 R4" ("System" for 710/720/732);
  - A12: "Turnip v26.1.0 A12 Fix";
  - 85x: "Rutabaga-26.10.10";
  - 84x–85x: "Turnip Adreno Driver T26 (@Mr_Purple_666)";
  - 83x–85x: `WRAPPER_ADRENO_8ELITE = "Turnip Gen8 V30"`.
  Every Adreno branch sets `DEFAULT_GRAPHICS_DRIVER = "Wrapper"` (the last branch gives non-Adreno GPUs "Wrapper-gamenative"); the Adreno 8xx branches also set DXVK "2.4.1-gplasync", VKD3D "2.14.1", Wine "proton-11.0-2-arm64ec-13" — [ContainerUtils.kt](https://github.com/utkarshdalal/GameNative/blob/master/app/src/main/java/app/gamenative/utils/ContainerUtils.kt)
- GameNative's GPU tests: `isAdreno8Elite` matches `.*\\b8(3[0-9]|4[0-9]|5[0-9])\\b.*`, `isAdreno8EliteGen5` `.*\\b8(4[0-9]|5[0-9])\\b.*`, `isAdreno85x` `.*\\b85[0-9]\\b.*`, `isTurnipCapable` `.*\\b[67][0-9]{2}\\b.*` — [GPUInformation.java](https://github.com/utkarshdalal/GameNative/blob/master/app/src/main/java/com/winlator/core/GPUInformation.java)
- GameNative adds `nolrz`: `if (graphicsDriverConfig.get("version").lowercase(Locale.getDefault()).contains("gen8")) { var tuDebug = envVars.get("TU_DEBUG"); if (!tuDebug.contains("nolrz")) tuDebug = … + "nolrz"; envVars.put("TU_DEBUG", tuDebug) }` — [XServerScreen.kt](https://github.com/utkarshdalal/GameNative/blob/master/app/src/main/java/app/gamenative/ui/screen/xserver/XServerScreen.kt) (lines 4770–4773 at master, 3 Dec 2026)
- GameNative's Vulkan version: `vulkanVersion = "$vulkanVersion.$vulkanVersionPatch"; envVars.put("WRAPPER_VK_VERSION", vulkanVersion)`, with the patch from `vkGetApiVersionSafe() & 0xFFF` of the system's Vulkan. The container's choices are 1.1, 1.2 and 1.3 — [XServerScreen.kt](https://github.com/utkarshdalal/GameNative/blob/master/app/src/main/java/app/gamenative/ui/screen/xserver/XServerScreen.kt); [GPUHelper.java](https://github.com/utkarshdalal/GameNative/blob/master/app/src/main/java/com/winlator/core/GPUHelper.java); [arrays.xml](https://github.com/utkarshdalal/GameNative/blob/master/app/src/main/res/values/arrays.xml)
- GameNative's other driver variables:
  - `MESA_VK_WSI_DEBUG=sw` when DRI3 is off, `forcesync` when **Sync Every Frame** is on; *Corrected 3 Dec 2026 (GameNative v1.4.1 `14c5905`, the same at `f674209`, read 3 Dec 2026: `XServerScreen.kt` lines 7057–7058, `Container.java` line 56, `GeneralTab.kt` lines 202 and 235, `ContainerConfigDialog.kt` lines 876–877; chain D17.16):* no screen shows a **Sync Every Frame** switch (the string `sync_frame`, `strings.xml` line 1061, is never used). `forcesync` is added only when the container's stored `syncFrame` reads 1; it defaults to 0, and a change of **Container Variant** writes 0;
  - `VK_ICD_FILENAMES` points at `wrapper_icd.aarch64.json`, except that a Graphics Driver whose name contains "turnip" with **Use Adrenotools Turnip** off gets `freedreno_icd.aarch64.json`;
  - **BCn Emulation** auto/full/none sets `WRAPPER_EMULATE_BCN` 3/2/0 (else 1).
  — [XServerScreen.kt](https://github.com/utkarshdalal/GameNative/blob/master/app/src/main/java/app/gamenative/ui/screen/xserver/XServerScreen.kt); [strings.xml](https://github.com/utkarshdalal/GameNative/blob/master/app/src/main/res/values/strings.xml)
- Default container variables: `"WRAPPER_MAX_IMAGE_COUNT=0 ZINK_DESCRIPTORS=lazy ZINK_DEBUG=compact MESA_SHADER_CACHE_DISABLE=false MESA_SHADER_CACHE_MAX_SIZE=512MB mesa_glthread=true WINEESYNC=1 MESA_VK_WSI_PRESENT_MODE=mailbox TU_DEBUG=noconform VKD3D_SHADER_MODEL=6_0 PULSE_LATENCY_MSEC=144"` — [Container.java](https://github.com/utkarshdalal/GameNative/blob/master/app/src/main/java/com/winlator/container/Container.java)
- GameNative's built-in **Graphics Driver Version** list: System, v762, v805, Turnip_Gen8_V25, turnip25.1.0, turnip25.3.0_R3_Auto, turnip25.3.0_R3_Gmem, turnip25.3.0_R6_Gmem, turnip25.3.0_R11, turnip26.0.0_R4, turnip26.0.0_R8. **Graphics Driver** choices: Vortek (Universal), Turnip (Adreno), VirGL (Universal), Adreno (Adreno), SD 8 Elite (SD 8 Elite); bionic: Wrapper, Wrapper-v2, Wrapper-gamenative, Wrapper-leegao, Wrapper-legacy — [arrays.xml](https://github.com/utkarshdalal/GameNative/blob/master/app/src/main/res/values/arrays.xml)
- GameNative's download list, `"updatedAt": "2026-11-25"`, has 120 driver entries (also 22 DXVK, 15 Proton, 11 FEXCore, 7 VKD3D):
  - first entries: Rutabaga-26.10.10, Turnip Gen8 V38, Turnip v27.0.0-R1, Turnip Gen8 V37, Turnip Gen8 V34, Turnip v26.3.0-R6, Turnip v26.3.0-R3, "Turnip Adreno Driver T30 (@Mr_Purple_666)";
  - also Turnip v26.2.0_R4_OneUI and Turnip Gen8 V30;
  - Qualcomm: qcom-849, qcom-842.19, qcom-842.16, qcom-842.13, 8eGen5-842.8, 8Elite2-842.6, 842.1, qcom-800.64, 8Elite-800.51 down to 8E-800.21, qcom-840, qcom-837, Adreno_819, Adreno_814, 8E-805.0, adreno_762.10, v762, v805;
  - absent: V39, R3/v40, any 891.x, faux123, Banners and Swap2.
  — [manifest.json](https://github.com/utkarshdalal/GameNative/blob/master/manifest.json)
- GameNative's menus: Settings › Emulation › **Driver Manager** ("Install or remove custom graphics driver packages") with **Import ZIP from device**; in the container **Graphics Driver**, **Graphics Driver Version**, **Vulkan Version**, **Use Adrenotools Turnip**, **BCn Emulation** — [strings.xml](https://github.com/utkarshdalal/GameNative/blob/master/app/src/main/res/values/strings.xml)
- Banana Native: Game settings › **GPU driver**: System is the F7 build's run-A setting (*corrected 3 Dec 2026*, Banana Native v0.3.54 (41b24b42ee, public mirror github.com/Kaoz625/BananaNative), `android/app/src/main/java/dev/nxnative/android/GameSettings.java` lines 353 and 427, `res/values/strings.xml` lines 1051 and 1136, read 3 Dec 2026; chain D3.22: the path is the game's page › **Performance** › **Speed** › **GPU driver**, set to **System (the phone's own driver)** or left on **Recommended (System)**); Banana Native loads custom drivers through libadrenotools, from MrPurple666, K11MCH1, whitebelyash, Weab-chan, crueter and StevenMXZ (MESH-34) — [banana/README.md](../../../banana/README.md) step 4; repository note
- Eden (GitHub mirror): driver fetcher repositories "Mr. Purple Turnip" (MrPurple666/purple-turnip), "GameHub Adreno 8xx" (crueter/GameHub-8Elite-Drivers), "KIMCHI Turnip" (K11MCH1/AdrenoToolsDrivers), "Weab-Chan Freedreno", "Whitebelyash Turnip" (whitebelyash/freedreno_turnip-CI); recommended driver `IntRange(711, 899) to "Mr. Purple T30"` — [DriverFetcherFragment.kt](https://github.com/eden-emulator/mirror/blob/master/src/android/app/src/main/java/org/yuzu/yuzu_emu/fragments/DriverFetcherFragment.kt)
- Dolphin: a package needs `meta.json`; `if (Build.VERSION.SDK_INT < driverMetadata.minApi) uninstallDriver()`; it uninstalls the old driver before installing; native `supportsCustomDriverLoading()` — [GpuDriverHelper.kt](https://github.com/dolphin-emu/dolphin/blob/master/Source/Android/app/src/main/java/org/dolphinemu/dolphinemu/utils/GpuDriverHelper.kt)
- Dolphin menu: "Tap on the Settings cog on the main screen", "Graphics Settings", "GPU driver", "Install driver", then pick the package — [K11MCH1 docs/dolphin.md](https://github.com/K11MCH1/AdrenoToolsDrivers/blob/main/docs/dolphin.md) (undated)
- Winlator Bionic menu: settings › "Adrenotools GPU Drivers" › "Install"; then in the container the Graphics Driver cog. K11MCH1 releases say "Compatible with Winlator Bionic through Adrenotools settings and "Wrapper" graphics driver." — [K11MCH1 docs/winlator.md](https://github.com/K11MCH1/AdrenoToolsDrivers/blob/main/docs/winlator.md); [K11MCH1 page 4](https://github.com/K11MCH1/AdrenoToolsDrivers/releases?page=4)
- Bannerlator guide ("as shipped with 2.8"): Adreno uses "Wrapper (default) + a Turnip driver (`turnip-sdk36`, or a newer one you install)"; BCn emulation "Automatically inert on Adreno … Before 2.6.1 it was emitted for every GPU, which made Adreno 7xx do a pointless per-texture transcode — a global slowdown that broke BC-heavy DX11 games like *Skyrim AE*." — [graphics-wrappers-guide.md](https://github.com/The412Banner/Bannerlator/blob/master/docs/graphics-wrappers-guide.md)
- GameNative's wrapper with `WRAPPER_EMULATE_BCN=3` gives 0 (no emulation) for `VK_DRIVER_ID_MESA_TURNIP` (TL-40) — sibling note `translation-layers.md`
- GameHub Lite patches GameHub 5.1.0. Its variants use other apps' package names (AnTuTu, Ludashi, PUBG `com.tencent.ig`) "to enable performance optimizations on certain devices"; its README names no driver — [README](https://github.com/Producdevity/gamehub-lite)
- Winlator-Ludashi's README points to "Kimchi's AdrenoToolsDrivers Releases" for Turnip — [README](https://github.com/StevenMXZ/Winlator-Ludashi)

### Inferences
- The Fold 7 reports "Adreno (TM) 830", so in GameNative it falls through to the 83x branch and gets V30, not T26 or Rutabaga.
- GameNative's own defaults for Adreno 84x and 85x ("Turnip Adreno Driver T26 (@Mr_Purple_666)", "Rutabaga-26.10.10") have no "gen8" in their names, so those GPUs run with LRZ on. The 83x default V30 runs with LRZ off.
- GameNative's `nolrz` rule tests the name, not the driver. Any imported package whose `meta.json` "name" contains "gen8" also gets `nolrz`; renaming a package removes it.
- Banana Native, Dolphin and Eden have no per-game environment variables in the sources read. Turnip's `TU_DEBUG` can reach them only through a driver's built-in default (Swap2's patch 0003, in its README but not in release 0.1.1) or Android properties (Q6).
- GameHub Lite's `com.tencent.ig` variant is the package disguise the project decided not to build (STATE.md); it is listed here only as what exists.

### Gaps
- GameHub's own default driver for the 8 Elite: not found.
- Citron's driver fetcher: source path not found.
- Ship of Harkinian (Android): no evidence found that it loads custom drivers; not researched further.
- Bannerlator's "turnip-sdk36": version and date not found.

## Q5. How loading works on Android 16 / One UI 8.0

### Takeaway
All these apps use libadrenotools (Banana Native and GameNative's wrapper explicitly). It hides a copy of the system Vulkan loader in a private linker namespace, intercepts only that copy's loads of "vulkan." libraries, and opens the driver package's library from the app's own storage. If the package is missing it silently uses the system driver. No root is needed and nothing system-wide changes. The format is a zip with `meta.json` plus the driver `.so`. For Android 16 the known extra step concerns swapchain buffers (IMapper 5 gralloc), solved inside the drivers. No Samsung-specific (One UI 8.0, KGSL) loading quirk was found in the sources. libadrenotools itself has not changed since September 2024.

### Cited Findings
- API: `void *adrenotools_open_libvulkan(int dlopenMode, int featureFlags, const char *tmpLibDir, const char *hookLibDir, const char *customDriverDir, const char *customDriverName, const char *fileRedirectDir, void **userMappingHandle);` with flags `ADRENOTOOLS_DRIVER_CUSTOM = 1 << 0`, `ADRENOTOOLS_DRIVER_FILE_REDIRECT = 1 << 1`, `ADRENOTOOLS_DRIVER_GPU_MAPPING_IMPORT = 1 << 2`; `void adrenotools_set_turbo(bool turbo);` ("thermal constraints will still be applied") — [driver.h](https://github.com/bylaws/libadrenotools/blob/master/include/adrenotools/driver.h)
- The hook passes through anything that is not a Vulkan driver (`if (!strstr(filename, "vulkan.")) return android_dlopen_ext(...)`) and opens the custom driver in a namespace made with `android_create_namespace` over `customDriverDir`, through `linkernsbypass_namespace_dlopen` — [hook_impl.cpp](https://github.com/bylaws/libadrenotools/blob/master/src/hook/hook_impl.cpp)
- `main_hook.c` overrides `android_dlopen_ext` and `android_load_sphal_library`; separate hooks redirect files (`libfile_redirect_hook.so`) and GPU memory allocation (`libgsl_alloc_hook.so`) — [main_hook.c](https://github.com/bylaws/libadrenotools/blob/master/src/hook/main_hook.c); [hook CMakeLists](https://github.com/bylaws/libadrenotools/blob/master/src/hook/CMakeLists.txt)
- Maintenance: the newest merged pull requests are #22 and #23 (10 Sep 2024). Open: #27 "hook_impl: Check linkernsbypass_load_status() before using it" (opened 9 Nov 2026), issue #26 "Incompatibility with upcoming Android 17" (9 Nov 2026), issue #29 "Mali GPU support" (24 Nov 2026) — [pull requests](https://github.com/bylaws/libadrenotools/pulls?q=is%3Apr); [issues](https://github.com/bylaws/libadrenotools/issues?q=is%3Aissue)
- Package format (Weab-chan's builder): `{"schemaVersion": 1, "name": "Turnip - $date - $commit_short$suffix", "description": "Compiled from Mesa, Commit $commit_short$suffix", "author": "mesa", "packageVersion": "1", "vendor": "Mesa", "driverVersion": "$mesa_version/vk$vulkan_version", "minApi": 27, "libraryName": "vulkan.ad07XX.so"}` — [turnip_builder.sh](https://github.com/Weab-chan/freedreno_turnip-CI/blob/main/turnip_builder.sh)
- GameNative's install and load:
  - installs a zip under its `meta.json` "name" and drops it if that name already exists (`if (!dst.exists() && !name.equals("")) tmpDir.renameTo(dst); else { name = ""; FileUtils.delete(tmpDir); }`);
  - at launch sets `ADRENOTOOLS_DRIVER_PATH`, `ADRENOTOOLS_HOOKS_PATH` (the image's lib folder) and `ADRENOTOOLS_DRIVER_NAME` (the `libraryName`);
  - if the folder is missing it logs "Driver not found: " + id + " - Falling back to System driver".
  — [AdrenotoolsManager.java](https://github.com/utkarshdalal/GameNative/blob/master/app/src/main/java/com/winlator/contents/AdrenotoolsManager.java)
- Android 16 swapchains: Swap2-Turnip added "a u_gralloc backend for IMapper 5's stable C API without libui", for "Android 16 devices that ship only IMapper 5". Its patch 0002 asks for linear swapchain buffers when the fallback gralloc "cannot read a buffer's layout", because "Turnip laid them out as it liked (UBWC) while the display read them linear" — [README](https://github.com/mamcjr/Swap2-Turnip); [feed](https://github.com/mamcjr/Swap2-Turnip/releases.atom)
- Upstream Android work in 26.2.0: "tu: Implement deferred image creation for ANB and AHB", "tu: Add shared image support on Android", "tu: Emulate second graphics queue for skiavk on Android"; 26.3.1: "vulkan/android: Force linear for depth AHBs when compression disabled" — [26.2.0 notes](https://github.com/chaotic-cx/mesa-mirror/blob/main/docs/relnotes/26.2.0.rst); [26.3.1 notes](https://github.com/chaotic-cx/mesa-mirror/blob/main/docs/relnotes/26.3.1.rst)
- Android 17: Google's App Compat team reported the liblinkernsbypass crash (SIGILL at `libdl.so+0x1058`) on "Upcoming Android 17 builds" on Pixels (android17-platform-15; MESH-35); upstream fix not merged (android17-platform-19; MESH-36) — repository notes

### Inferences
- Because the driver lives in the app's own storage, two apps can use different drivers at the same time, and a bad driver cannot break the phone. The worst case reported is K11MCH1's a840 crash that "left the default driver unrecoverable until a reboot" (a reboot fixes it).
- The silent fallback means a run can happen on the system driver while the menu shows a Turnip name. Check the driver line in the app's log, or the probe's adapter name (Turnip Gen8: "Adreno (TM) 830 ()", TL-12), before trusting a comparison.
- On the Fold 7, Android 16 itself raised no reported blocker for libadrenotools; the Fold 7 probe loaded Turnip Gen8 V30 [F7].

### Gaps
- Samsung-specific behaviour (One UI 8.0 KGSL kernel version, UBWC version the kernel reports, GPU fault handling): no source found.
- Whether Banana Native's or Dolphin's libadrenotools copies include the September 2024 fixes: not read.
- How GameNative's wrapper uses the `ADRENOTOOLS_*` variables inside Wine: see translation-layers.md; not re-read here.

## Q6. The variables that tune Turnip

### Takeaway
Upstream Turnip has 39 `TU_DEBUG` names. *Corrected 3 Dec 2026 (Mesa main via chaotic-cx/mesa-mirror, `src/freedreno/vulkan/tu_util.h` lines 40–77 and `tu_util.cc` lines 22–59, read 3 Dec 2026; chain D17.9):* 38 names: bits 0–38 with bit 23 unused. Unknown names (`noconform`, `deck_emu` on upstream) are skipped silently, and "all" sets every flag. Nineteen flags can be changed while running through `TU_DEBUG_FILE`. The speed-relevant ones are `sysmem`/`gmem`/`nobin`/`forcebin`, `nolrz`/`nolrzfc`, `noubwc` and `nocb`/`forcecb`. For performance Mesa recommends `TU_AUTOTUNE_ALGO` over `TU_DEBUG=sysmem`. `FD_DEV_FEATURES` overrides device-table properties. On Android every Mesa option falls back to a `debug.mesa.*` system property. GameNative's `MESA_SHADER_CACHE_MAX_SIZE=512MB` means 512 MiB (default 1 GB). `MESA_VK_VERSION_OVERRIDE` cannot raise the version; `MESA_NO_ERROR` is OpenGL-only.

### Cited Findings
- Parser: `if (!strncmp("all", s, n) || (strlen(control->string) == n && !strncmp(control->string, s, n))) flag |= control->flag;`: only listed names set a flag — [u_debug.c](https://github.com/chaotic-cx/mesa-mirror/blob/main/src/util/u_debug.c)
- The full name list: startup, nir, nobin, sysmem, gmem, forcebin, layout, noubwc, nomultipos, nolrz, nolrzfc, perf, perfc, flushall, syncdraw, push_consts_per_stage, rast_order, unaligned_store, log_skip_gmem_ops, dynamic, bos, 3d_load, fdm, rd, hiprio, noconcurrentresolves, noconcurrentunresolves, dumpas, nobinmerging, perfcraw, fdmoffset, check_cmd_buffer_status, comm, nofdm, nocb, forcecb, computeroundrobin, gmem_warmup (bits 0–38; bit 23 unused) — [tu_util.cc](https://github.com/chaotic-cx/mesa-mirror/blob/main/src/freedreno/vulkan/tu_util.cc); [tu_util.h](https://github.com/chaotic-cx/mesa-mirror/blob/main/src/freedreno/vulkan/tu_util.h)
- Documented meanings: "``nobin`` Disable hardware binning.", "``sysmem`` Force sysmem rendering.", "``gmem`` Force gmem rendering.", "``forcebin`` Force hardware binning.", "``noubwc`` Disable UBWC compression.", "``nolrz`` Disable LRZ.", "``nolrzfc`` Disable LRZ fast-clear.", "``flushall`` Flush all caches before each draw, dispatch, blit, etc.", "``syncdraw`` Wait for GPU to finish after each draw, dispatch, blit, etc.", "``nocb`` Disable concurrent binning.", "``forcecb`` Force enable concurrent binning." (and the rest in the variable table) — [envvars.rst](https://github.com/chaotic-cx/mesa-mirror/blob/main/docs/envvars.rst)
- Runtime toggling: "setting the ``TU_DEBUG_FILE`` environment variable to a file path … The driver will check the file at startup and apply all debug options (runtime and non-runtime) but then will continue to monitor the file for changes and only apply runtime options."
  - The runtime set: nir, nobin, sysmem, gmem, forcebin, layout, nolrz, nolrzfc, perf, flushall, syncdraw, rast_order, unaligned_store, log_skip_gmem_ops, 3d_load, fdm, noconcurrentresolves, noconcurrentunresolves, nobinmerging.
  - "``nolrz`` will still result in LRZ allocation which would not happen if the option was set in the environment variable."
  - "The folder containing the file should exist prior to running the application".
  — [freedreno.rst](https://github.com/chaotic-cx/mesa-mirror/blob/main/docs/drivers/freedreno.rst)
- Runtime options set in `TU_DEBUG` cannot be changed through the file: "TU_DEBUG_FILE is set (%s), but TU_DEBUG is also set. Any runtime options (0x%" PRIx64 ") set in TU_DEBUG cannot be changed at runtime." — [tu_util.cc](https://github.com/chaotic-cx/mesa-mirror/blob/main/src/freedreno/vulkan/tu_util.cc)
- `TU_DEBUG=startup` logs the parsed value: `if (TU_DEBUG(STARTUP)) mesa_logi("TU_DEBUG=0x%" PRIx64, …)`; `TU_DEBUG=rd` maps to `FD_RD_DUMP_ENABLE` — [tu_util.cc](https://github.com/chaotic-cx/mesa-mirror/blob/main/src/freedreno/vulkan/tu_util.cc)
- Autotune:
  - `bandwidth` "is the default algorithm";
  - `profiled` "tends to be far more accurate … but may result in larger FPS variance";
  - `prefer_sysmem`/`prefer_gmem` "setting this is better than using ``TU_DEBUG=sysmem``/``TU_DEBUG=gmem`` when done for performance reasons, since these still allow the other mode to be used in some high-confidence cases";
  - flags `big_gmem`, `tune_small` ("By default, small RPs always use SYSMEM mode") and `preempt_optimize` ("should not be used unless the rest of the system is affected by preemption delays").
  — [freedreno.rst](https://github.com/chaotic-cx/mesa-mirror/blob/main/docs/drivers/freedreno.rst)
- `FD_DEV_FEATURES`: "Props could be modified with env var: FD_DEV_FEATURES=%feature_name%=%value%:%feature_name%=%value%:... e.g. FD_DEV_FEATURES=has_fs_tex_prefetch=0:max_sets=4" — [freedreno_devices.py](https://github.com/chaotic-cx/mesa-mirror/blob/main/src/freedreno/common/freedreno_devices.py)
- `IR3_SHADER_DEBUG` flags: nouboopt, nofp16, nocache, spillall, nopreamble, fullsync, fullnop, noearlypreamble, nodescprefetch, expandrpt, noaliastex, noaliasrt. `FD_MESA_DEBUG` is "Debug flags for the Freedreno driver" (the OpenGL driver) — [envvars.rst](https://github.com/chaotic-cx/mesa-mirror/blob/main/docs/envvars.rst)
- Android property fallback: "Get an option value from android's property system, as a fallback to getenv() … 1) convert to lowercase 2) replace '_' with '.' 3) replace "MESA_" or prepend with "mesa." 4) look for "debug.mesa." prefix 5) look for "vendor.mesa." prefix 6) look for "mesa." prefix". The code adds "mesa." only when the name does not start with "MESA_" (`if (strstr(name, "MESA_") != name)`), then searches the prefixes "debug." and "vendor."; the bare name is searched only `#if ANDROID_API_LEVEL < 33` ("Before Android T, non-prefixed sysprops were allowed"), a value fixed when the driver is compiled, not the phone's Android version. `getenv` runs first: `if (!opt) { opt = os_get_android_option(name); }` — [os_misc.c](https://github.com/chaotic-cx/mesa-mirror/blob/main/src/util/os_misc.c)
- Shader cache: `MESA_SHADER_CACHE_MAX_SIZE` "Should be set to a number optionally followed by ``K``, ``M``, or ``G`` … And if unset, a maximum size of 1GB will be used." The code reads the number, then only the first suffix letter (`case 'M': case 'm': max_size *= 1024*1024;`) — [envvars.rst](https://github.com/chaotic-cx/mesa-mirror/blob/main/docs/envvars.rst); [disk_cache.c](https://github.com/chaotic-cx/mesa-mirror/blob/main/src/util/disk_cache.c)
- `MESA_SHADER_CACHE_DISABLE`: "if set to ``true``, disables the on-disk shader cache. If set to ``false``, enables the on-disk shader cache when it is disabled by default." `MESA_DISK_CACHE_SINGLE_FILE` "does not support cache size limits via MESA_SHADER_CACHE_MAX_SIZE" — [envvars.rst](https://github.com/chaotic-cx/mesa-mirror/blob/main/docs/envvars.rst)
- `MESA_VK_VERSION_OVERRIDE`: "This will not let you force a version higher than the driver's instance version"; "(For developers only)". `MESA_VK_WSI_PRESENT_MODE`: "Values can be ``fifo``, ``relaxed``, ``mailbox`` or ``immediate``." `MESA_NO_ERROR`: "error checking is disabled as per GL_KHR_no_error" — [envvars.rst](https://github.com/chaotic-cx/mesa-mirror/blob/main/docs/envvars.rst)
- `MESA_VK_WSI_DEBUG` is not documented in envvars.rst; GameNative sets it to `sw` or `forcesync` — [envvars.rst](https://github.com/chaotic-cx/mesa-mirror/blob/main/docs/envvars.rst); [XServerScreen.kt](https://github.com/utkarshdalal/GameNative/blob/master/app/src/main/java/app/gamenative/ui/screen/xserver/XServerScreen.kt)
- In Turnip Gen8, `noconform` only appears in `tu_has_multiview(…) { return device->info->props.has_hw_multiview || TU_DEBUG(NOCONFORM); }` (TL-33) — sibling note `translation-layers.md`

### Inferences
- In the probe `TU_DEBUG=noconform,nolrz` [F7], only `nolrz` acts on the Adreno 830.
- `TU_DEBUG_FILE` is the cheap way to A/B `nolrz`, `sysmem` or `nobin` in one session without restarting a game. But GameNative's own `nolrz` sits in `TU_DEBUG`, so it cannot be switched off through the file on a "gen8"-named driver.
- Speed flags with an A830 story: `sysmem` (GMEM glitch workaround) and `nolrz` (GameNative). `noubwc`: faux123's v1.2.4 turned compressed display buffers off and was reverted in v1.2.5, `oit_linked_lists` 17.4 → 16.5 ms on the Odin 3 [8E]. `nocb`: off by default anyway. Everything else is for debugging.

### Gaps
- No measurement of `nolrz`, `sysmem`, `noubwc` or `nobin` on any 8 Elite device in a game.
- Whether the shell user can set `debug.mesa.*` properties on the Fold 7 without root: not verified.
- Undocumented flags (startup, nir, layout, nomultipos, perf, push_consts_per_stage, log_skip_gmem_ops, bos, rd, hiprio, dumpas, comm, computeroundrobin, gmem_warmup): only names read.
- Whether the `profiled` autotune works on KGSL: 26.1.0 lists "tu: Disable features using performance counter for KGSL" and "tu/autotune: Fail gracefully when CP counters are unavailable", but the code path was not traced.

## Claims

| id | statement | value | grade | source | source date | device and conditions |
|---|---|---|---|---|---|---|
| custom-drivers-01 | Mesa 26.0.0 brought Turnip's gen8 base, all from Rob Clark ("tu: gen8 support", "freedreno/drm-shim: Add a830", "freedreno/common: Add A840 and X2-85"); for the A830 only a drm-shim entry and a placeholder a8xx device | 26.0.0, 11 Feb 2026 | read-in-source-or-docs | REL-26.0.0 | 2026-02-11 | upstream Mesa |
| custom-drivers-02 | Mesa 26.1.0 set up the A830: "freedreno/common: set up a830 properties", "freedreno/common: Fix upstream a830 chip_id", "tu: Re-enable LRZ for gen8", "tu/kgsl: Add UBWC_5 and UBWC_6 support", "tu/a8xx: remove enforced TU_DEBUG_FLUSHALL" | 26.1.0, 6 May 2026 | read-in-source-or-docs | REL-26.1.0 | 2026-05-06 | upstream; KGSL path (Android) |
| custom-drivers-03 | Mesa 26.1.0 added the autotune modes and "tu+util: Prefer SYSMEM for DXVK/VKD3D" (Dhruv Mark Collins) | 26.1.0 | read-in-source-or-docs | REL-26.1.0 | 2026-05-06 | upstream |
| custom-drivers-04 | Mesa 26.2.0: "tu: Disable concurrent binning by default due to perf regressions"; "tu/a8xx: Set real storage/texel buffer size limits"; "tu: Disable preemption for counters on gen8"; Android image work (ANB/AHB deferred creation, shared images) | 26.2.0, 5 Aug 2026 | read-in-source-or-docs | REL-26.2.0 | 2026-08-05 | upstream |
| custom-drivers-05 | Mesa 26.3.0 has 13 `tu/kgsl:` commits by Danylo Piliaiev (waits, sync files, error handling; 16 `tu/kgsl:` lines in all) ("Prevent indefinite wait times for 0 timeout waits", "Correctly merge timestamps and sync files"), "Add chip-id support for A830v1", "tu: Fix gen8 TEX_LINE_OFFSET" | 26.3.0, 9 Nov 2026 | read-in-source-or-docs | REL-26.3.0 | 2026-11-09 | upstream |
| custom-drivers-06 | Mesa 26.3.1 has no A8xx-specific line; Turnip: "tu: Disable LRZ for imported depth images", "vulkan/android: Force linear for depth AHBs when compression disabled" | 26.3.1, 18 Nov 2026 | read-in-source-or-docs | REL-26.3.1 | 2026-11-18 | upstream |
| custom-drivers-07 | Mesa main is "27.0.0-devel" | 27.0.0-devel | read-in-source-or-docs | MESA-VERSION | read 2026-12-03 | mirror of main |
| custom-drivers-08 | A8xx changes on main after 26.3.0: gen8 VPC GMEM cache rework (19 Nov), VPC position cache typo fix and Adreno 831 chip ID (20 Nov), "Implement QCTDD10982019 for gen8" and "Fix gen8 fibers_per_sp" (24 Nov), "name the a830 drm/msm reports "Adreno (TM) 830"" (25 Nov), "Add Adreno 825" (27 Nov), X2-45 (1 Dec) | 7 changes, 19 Nov to 1 Dec 2026 | read-in-source-or-docs | MESA-FEED-DEV | 2026-11-19 to 2026-12-01 | upstream main |
| custom-drivers-09 | The A830 device entry: `GPUId(chip_id=0x44050001, name="Adreno (TM) 830"), # KGSL`; `gmem_size = 12 * 1024 * 1024`, `num_ccu = 6`, `num_slices = 3`, `cs_shared_mem_size = 32 * 1024`; properties `a7xx_base, a7xx_gen3, a8xx_base, a8xx_gen1, a8xx_vpc_cache_lg` | 12 MiB GMEM; 32 KiB shared memory | read-in-source-or-docs | MESA-DEVICES | read 2026-12-03 | upstream main |
| custom-drivers-10 | `a8xx_base` has `supports_double_threadsize = False`; Banners says without it subgroup operations "returns wrong results on an Adreno 830" | off | read-in-source-or-docs | MESA-DEVICES; BANNERS-REL | read 2026-12-03; 2026-12-02 | upstream; Banners A8xx notes |
| custom-drivers-11 | Turnip reports Vulkan 1.4 for chip ≥ 7: `props->apiVersion = ((pdevice->info->chip >= 7) ? TU_API_VERSION : VK_MAKE_VERSION(1, 3, VK_HEADER_VERSION))`, `TU_API_VERSION` = `VK_MAKE_VERSION(1, 4, VK_HEADER_VERSION)`; builds from main of 1–2 Dec report 1.4.368 | Vulkan 1.4 (1.4.368) | read-in-source-or-docs | MESA-TUDEV; BANNERS-REL | read 2026-12-03; 2026-12-02 | upstream; Banners builds |
| custom-drivers-12 | The conformance field is a constant for every GPU: `.major = 1, .minor = 4, .subminor = 6, .patch = 1`; Mesa's driver page still says "Turnip is a Vulkan 1.3 driver for Adreno 6xx GPUs." | 1.4.6.1 (not an A830 certification) | read-in-source-or-docs | MESA-TUDEV; MESA-FDDOC | read 2026-12-03 | upstream |
| custom-drivers-13 | Ray query is offered only if `has_ray_intersection && (!has_sw_fuse \|\| device->has_raytracing)`; on KGSL that reads `KGSL_PROP_IS_RAYTRACING_ENABLED`; a7xx_gen3 (in the A830 entry) sets `has_sw_fuse = True`; the name gets " (raytracing disabled)" otherwise | depends on the kernel | read-in-source-or-docs | MESA-TUDEV; MESA-KGSL; MESA-DEVICES | read 2026-12-03 | upstream |
| custom-drivers-14 | Sparse memory is offered when `kgsl_is_virtual_bo_supported(fd)` | depends on the kernel | read-in-source-or-docs | MESA-KGSL; MESA-TUDEV | read 2026-12-03 | upstream |
| custom-drivers-15 | On the Fold 7, Turnip Gen8 V30 through GameNative's wrapper gave tiled resources tier 2 and feature level 12_0 without overrides | tier 2; 12_0 | measured-fold7 | PROBE | 2026-12-02 15:38 | SM-F966U1, Wine 7014, VKD3D-Proton 3.1, Wrapper + Turnip Gen8 V30 |
| custom-drivers-16 | KGSL UBWC versions 1.0 to 6.0 are handled; GMEM size can be overridden with `TU_GMEM` (`debug_get_num_option("TU_GMEM", info.gmem_sizebytes)`) | UBWC ≤ 6 | read-in-source-or-docs | MESA-KGSL | read 2026-12-03 | upstream |
| custom-drivers-17 | FDM, transform feedback and BC textures are on: `.EXT_fragment_density_map = true`, `.EXT_transform_feedback = true`, `textureCompressionBC = !…is_a702` | on | read-in-source-or-docs | MESA-TUDEV | read 2026-12-03 | upstream |
| custom-drivers-18 | Turnip's game table forces `tu_autotune_algorithm=prefer_sysmem` for engines matching "DXVK\|vkd3d": "DX games almost always tend to prefer SYSMEM over GMEM, so we just hardcode this for DXVK and VKD3D-Proton." No GTA V entry | prefer_sysmem | read-in-source-or-docs | MESA-DRICONF | read 2026-12-03 | upstream, Mesa ≥ 26.1.0 |
| custom-drivers-19 | Concurrent binning is off by default: "the CB is disabled by default because it regresses performance on desktop games" | default False | read-in-source-or-docs | MESA-DRIRCGEN | read 2026-12-03 | upstream |
| custom-drivers-20 | `enable_tp_ubwc_flag_hint` is an Adreno 740 toggle ("On a740 TPL1_DBG_ECO_CNTL1.TP_UBWC_FLAG_HINT must be the same between all drivers in the system"), read only where Turnip writes `REG_A6XX_TPL1_DBG_ECO_CNTL1`; the A8xx magic-register list has no TPL1_DBG_ECO_CNTL1; "For a8xx, the chicken bit and most other non-ctx reg programming moves into the kernel" | A740 only | read-in-source-or-docs | MESA-DEVINFO; MESA-CMDBUF; MESA-DEVICES | read 2026-12-03 | upstream |
| custom-drivers-21 | So `FD_DEV_FEATURES=enable_tp_ubwc_flag_hint=1` and the "One UI" Turnip variants most likely change nothing on an Adreno 830 in upstream-based builds | no effect | inferred | from 20; Banners lists the variant for "Adreno 740 (8 Gen 2) with UI flicker, e.g. Samsung One UI" | 2026-12-02 | forks may differ |
| custom-drivers-22 | Upstream Turnip has no mesh shaders; the only hardware A8xx mesh path is out of tree and needs the AQE (MESH-30, MESH-31); main's pending feature list has no Turnip mesh entry | none | read-in-source-or-docs | MESA-NEWFEAT; MESH | read 2026-12-03; 2026-12-02 | upstream |
| custom-drivers-23 | Contributors seen: Rob Clark at rob.clark@oss.qualcomm.com (gen8 base, VPC rework, QCTDD10982019), Emma Anholt at anholt@igalia.com, Danylo Piliaiev (KGSL), Zan Dobersek (A830 properties), Connor Abbott, Dhruv Mark Collins (autotune), Valentine Burley (Android), Lakshman Chandu Kondreddy (A830v1), lumag, slimstalker (825, 812, 831, VPC typos) | — | read-in-source-or-docs | MESA-FEED-DEV; MESA-FEED-FD; REL-26.x | 2026-02 to 2026-12 | affiliations only where the address shows it |
| custom-drivers-24 | StevenMXZ "Turnip v27.0.0-R3" (tag v40): "v27-R3/v40 build from upstream mesa", "Vulkan Version 1.4.368", "a6xx, a7xx, a8xx, and all patches are built into a single driver" | 23 Nov 2026 13:21 UTC | read-in-source-or-docs | SMX-REL; SMX-FEED | 2026-11-23 | not stated tested; Odin 3 results in MESH-15 to -17 |
| custom-drivers-25 | StevenMXZ "Turnip Gen8 V39 / Turnip v27.0.0-R2": "patched with extra patchs unmerged for AAA games/performance", "use unpatched if you have issues", Vulkan 1.4.367 | 7 Nov 2026 16:03 UTC | read-in-source-or-docs | SMX-REL; SMX-FEED | 2026-11-07 | — |
| custom-drivers-26 | StevenMXZ "Turnip Gen8 V38 / Turnip v27.0.0-R1": "for A8xx GPUs ( a840, a830, a829, a825, 810)", mesa-unified turnip/gen8 "+ mesa Upstream", "patched with Winnative patchs/hacks", Vulkan 1.4.363 | 19 Oct 2026 08:53 UTC | read-in-source-or-docs | SMX-REL; SMX-FEED | 2026-10-19 | — |
| custom-drivers-27 | StevenMXZ "Turnip Gen8 V30" (gen_8_v30): "Built from whitebelyash/mesa-tu8", no Vulkan version stated | 1 May (year inferred 2026; translation-stack-26 gives 1 May 2026) | read-in-source-or-docs | SMX-REL page 3 | read 2026-12-03 | — |
| custom-drivers-28 | V30 predates Mesa 26.1.0 (6 May 2026), MR 44838 (8 Oct 2026) and the A8xx VPC fix (20 Nov 2026), so it most likely lacks the KGSL wait fix and the VPC fix unless mesa-tu8 carried its own | — | inferred | from 2, 5, 8, 27; translation-stack-28 | — | — |
| custom-drivers-29 | StevenMXZ R-series up to v26.3.0-R5 (8 Sep) is "for Adreno A7xx And A6xx"; R3/v40 is the first R build stated to include a8xx | — | read-in-source-or-docs | SMX-REL pages 1–2 | read 2026-12-03 | — |
| custom-drivers-30 | Gamesir "Rutabaga" Turnip: "Turnip drivers extracted from Gamehub", "compatible with a6xx / a7xx / a8xx (and with 8Gen6 support)", "It seems to have fixes for some PC games like Uncharted / Cyberpunk / Spiderman." | 14 Oct 2026 | read-in-source-or-docs | SMX-REL; SMX-FEED | 2026-10-14 | — |
| custom-drivers-31 | Banners-Turnip newest: "Turnip v27.0.0-20261202", Mesa `3d0986d` of 2026-12-02, Vulkan 1.4.368, "Automated build from Mesa `main`: checked by CI, **not tested on a device.**" | 2 Dec 2026 11:15 UTC | read-in-source-or-docs | BANNERS-REL | 2026-12-02 | CI only |
| custom-drivers-32 | Banners tips: "`TU_DEBUG=sysmem` if an A830 looks glitchy, `TU_DEBUG=deck_emu` if a game won't start"; the One UI variant is for "Adreno 740 (8 Gen 2) with UI flicker, e.g. Samsung One UI" | — | community-report | BANNERS-REL | 2026-12-02 | — |
| custom-drivers-33 | Banners A8xx: `a8xx_shared_mem.py` raises compute shared memory 32 → 64 KiB; known issue "Vulkan conformance tests above 32 KiB fail on an Adreno 830"; Banners-AIO keeps 32 KiB and "was tested on an Adreno 830, 750 and 722" | 64 KiB vs 32 KiB | community-report | BANNERS-REL | 2026-12-02 | Adreno 830 (device not named) |
| custom-drivers-34 | faux123 v1.2.10: Adreno 8xx fixes for buffers over 1 GiB (UE 5.5+ via vkd3d-proton), partial LRZ fast clears, stale shader-stage addresses, register read-back wait; tested on an "AYN Odin 3 (830)" among others | 10 Nov 2026 18:43 UTC | read-in-source-or-docs | FAUX-FEED | 2026-11-10 | AYN Odin 3 |
| custom-drivers-35 | faux123: "Everything here is verified on one device: my AYN Odin 3, the 12 GB model, Adreno 830", "Android 15, rootless" | 1 test device | read-in-source-or-docs | FAUX-README | read 2026-12-03 | AYN Odin 3, Android 15 |
| custom-drivers-36 | faux123 v1.2.5 restored compressed display buffers on Adreno 8xx; Odin 3 `oit_linked_lists` 16.5 ms against 17.4 ms on v1.2.4 | −0.9 ms (−5 %) | measured-same-soc | FAUX-FEED | 2026-11-03 | AYN Odin 3, FauxVkDB scene |
| custom-drivers-37 | whitebelyash: "GMEM rendering produces glitchy picture on A830 (write page faults)", disable with `TU_DEBUG=sysmem`; GMEM "pretty much useless for PC emulation anyway"; newest builds tu_v32 and stu_v2 (26.2.3) | 19 Sep 2026 | community-report | WBY-FEED | 2026-09-19 | A830 (device not named) |
| custom-drivers-38 | WinNative Performance builds: "Forces `KGSL_PROP_PWR_CONSTRAINT = PWR_MAX` at queue creation and re-asserts it every 1000 submissions to keep the GPU at top clocks. Higher framerate, higher power draw."; Balanced: "Standard KGSL power management" | every 1,000 submissions | read-in-source-or-docs | WN-README | read 2026-12-03 | — |
| custom-drivers-39 | WinNative newest Android Turnip: "WN-Turnip 1.19", Mesa `30da39187` (26.3.0-devel); 1.18 lists "add mesh shaders and wave32 subgroups for DX12 Ultimate" | 30 Sep 2026 | read-in-source-or-docs | WN-FEED | 2026-09-30 | — |
| custom-drivers-40 | Swap2-Turnip 0.1.1: Mesa `2648b2059f` plus 4 patches, "For: Swap2-Native on Adreno 8xx phones with Android 16", tested on a POCO F7 Ultra (Adreno 830); 0.1.0 added an IMapper 5 backend for "Android 16 devices that ship only IMapper 5" | 28 Nov 2026 | read-in-source-or-docs | SWAP2-FEED; SWAP2-README | 2026-11-23; 2026-11-28 | POCO F7 Ultra, Android 16 |
| custom-drivers-41 | MrPurple666 "turnip_mrpurple_T30-toasted": "Driver 26.3.0-devel; Vulkan 1.4.359", "Unified: A6XX, A7XX, A8XX"; T26: 26.1.0-devel, 1.4.344; the Atom feed only shows 2025-06-01 entries | T30: 17 Aug (year inferred 2026) | read-in-source-or-docs | PURPLE-REL; PURPLE-FEED | read 2026-12-03 | — |
| custom-drivers-42 | K11MCH1's only A8xx build: "v26.0.0 - Revision 8 + super beta 8xx support", "a830v2 descriptor hack", Vulkan 1.4.335; an a840 crash "left the default driver unrecoverable until a reboot" | 8 Jan 2026 13:52 UTC | read-in-source-or-docs | K11-FEED | 2026-01-08 | a840 crash report |
| custom-drivers-43 | Weab-chan's newest build is "Turnip - 25.3.0-devel - Oct 11, 2025", which predates gen8 in Mesa (26.0.0) | 12 Oct 2025 | read-in-source-or-docs | WEAB-FEED | 2025-10-12 | — |
| custom-drivers-44 | Qualcomm v891.17 "for Adreno A8xx", "Credits to OnickerMeow"; v891.14 same wording; no source device for either | 24 Nov 2026; 6 Nov 2026 | read-in-source-or-docs | SMX-REL; SMX-FEED | 2026-11-24; 2026-11-06 | — |
| custom-drivers-45 | Qualcomm v891.11 "extracted from Xiaomi sources"; v891.7 "extracted from Honor Firmware." (page 5 Oct, feed updated 20 Oct) | 23 Oct 2026; 5 Oct 2026 | read-in-source-or-docs | SMX-REL; SMX-FEED | 2026-10-23; 2026-10-05/20 | — |
| custom-drivers-46 | On Adreno 830 phones 891.14 is Vulkan 1.3.351 with 189 extensions; Qualcomm 849 is Vulkan 1.4.295 with 177 (SD-43); on 891.14 VKD3D-Proton reaches 11_1 by itself (SD-46) | 1.3.351; FL 11_1 | read-in-source-or-docs / inferred | SD (FauxVkDB) | read 2026-12-03 | other Adreno 830 phones |
| custom-drivers-47 | Qualcomm v863.1 (tag v863.1): "Only for Adreno A8xx", "from 8Gen6 Sources"; v849 and v863.1_a7xx: "extracted from Quest Ray-Ban Display", A7xx/A6xx | 7 Mar (year inferred 2026); 8 Mar (2026); 23 May 2026 | read-in-source-or-docs | SMX-REL pages 1, 4 | read 2026-12-03 | — |
| custom-drivers-48 | K11MCH1 v842.6 "extracted from 8 gen 5 device for Elite devices"; v819.2 "extracted from Meta Quest 3"; v837 (Quest 3) and v840 (Meta Ray-Ban glasses) "For a7xx. Maybe a6xx." | 30 Sep and 13 Aug (years inferred 2025); 14 Jan 2026 | read-in-source-or-docs | K11-REL page 2; K11-FEED | read 2026-12-03 | — |
| custom-drivers-49 | crueter's GameHub drivers: "GameHub's 842.8 Adreno 8xx Driver" and 842.6 (27 Oct 2025), 800.51/800.46/800.40 (13 Sep 2025), 800.35, 800.34 (May 2025) | 7 packages | read-in-source-or-docs | CRUETER-FEED | 2025-05-25 to 2025-10-27 | — |
| custom-drivers-50 | GameNative's default for Adreno 83x–85x (after the 84x/85x and 85x branches) is `"Turnip Gen8 V30"` with Wrapper, DXVK 2.4.1-gplasync, VKD3D 2.14.1, Wine proton-11.0-2-arm64ec-13; 84x–85x get "Turnip Adreno Driver T26 (@Mr_Purple_666)", 85x "Rutabaga-26.10.10" | V30 | read-in-source-or-docs | GN-CU; GN-GPUINFO | master, read 2026-12-03 | — |
| custom-drivers-51 | GameNative appends `nolrz` to `TU_DEBUG` when the driver version name contains "gen8"; the probe shows `TU_DEBUG=noconform,nolrz` | nolrz on | read-in-source-or-docs; measured-fold7 | GN-XS 4770–4773; PROBE | read 2026-12-03; 2026-12-02 | Fold 7, Turnip Gen8 V30 |
| custom-drivers-52 | GameNative sets `WRAPPER_VK_VERSION` to the container's Vulkan Version plus the system driver's patch (`vkGetApiVersionSafe() & 0xFFF`); choices 1.1, 1.2, 1.3; the probe shows 1.3.284 | 1.3.284 | read-in-source-or-docs; measured-fold7 | GN-XS; GN-GPUHELPER; GN-ARRAYS; PROBE | read 2026-12-03; 2026-12-02 | Fold 7 |
| custom-drivers-53 | GameNative's download list (updated 25 Nov 2026) has 120 drivers; newest Turnip V38/R1 and Rutabaga 26.10.10; Qualcomm up to qcom-849 and qcom-842.19; no V39, R3/v40, 891.x, faux123, Banners or Swap2 | 120 entries | read-in-source-or-docs | GN-MANIFEST | 2026-11-25 | — |
| custom-drivers-54 | GameNative installs an imported zip under its `meta.json` "name" and deletes it if that name already exists; a missing driver logs "Driver not found: … - Falling back to System driver" | silent on screen | read-in-source-or-docs | GN-ATM | read 2026-12-03 | — |
| custom-drivers-55 | GameNative's menus: Settings › Emulation › Driver Manager › Import ZIP from device; container Graphics Driver, Graphics Driver Version, Vulkan Version, Use Adrenotools Turnip, BCn Emulation | — | read-in-source-or-docs | GN-STRINGS; FAUX-README | read 2026-12-03 | — |
| custom-drivers-56 | GameNative writes `dxgi.customDeviceId`/`customDeviceDesc` only when the container's DXVK config has a "customDevice" value; the default is `"version=…,framerate=0,maxDeviceMemory=0"` | no rename by default | read-in-source-or-docs | GN-DXVK | read 2026-12-03 | — |
| custom-drivers-57 | Eden's fetcher recommends `IntRange(711, 899) to "Mr. Purple T30"` and lists MrPurple666, crueter, K11MCH1, Weab-chan and whitebelyash (freedreno_turnip-CI) | T30 | read-in-source-or-docs | EDEN-FETCH | read 2026-12-03 | — |
| custom-drivers-58 | Dolphin requires `meta.json`, uninstalls a driver whose `minApi` is above the phone's SDK, and installs through Settings cog › Graphics Settings › GPU driver › Install driver | — | read-in-source-or-docs | DOLPHIN-GDH; K11-DOCS | read 2026-12-03 (docs undated) | — |
| custom-drivers-59 | Bannerlator 2.8: Adreno default "Wrapper (default) + a Turnip driver (`turnip-sdk36` …)"; BCn emulation forced off on Adreno since 2.6.1 after it "made Adreno 7xx do a pointless per-texture transcode" | — | read-in-source-or-docs | BANNERLATOR | undated ("as shipped with 2.8") | Adreno 7xx report |
| custom-drivers-60 | libadrenotools intercepts only "vulkan." library loads, loads the driver in a namespace made over the package folder, and overrides `android_dlopen_ext` and `android_load_sphal_library` | — | read-in-source-or-docs | LAT-HOOK; LAT-MAIN | master, read 2026-12-03 | — |
| custom-drivers-61 | `adrenotools_set_turbo(bool)` exists, with "thermal constraints will still be applied" | — | read-in-source-or-docs | LAT-H | master | — |
| custom-drivers-62 | libadrenotools' newest merged pull requests are of 10 Sep 2024; open: PR #27 (9 Nov 2026), issues #26 (Android 17, 9 Nov 2026) and #29 (24 Nov 2026) | last merge 10 Sep 2024 | read-in-source-or-docs | LAT-PRS; LAT-ISSUES | read 2026-12-03 | — |
| custom-drivers-63 | Driver package format: `schemaVersion` 1, `name`, `description`, `author`, `packageVersion`, `vendor`, `driverVersion`, `minApi` 27, `libraryName` | — | read-in-source-or-docs | WEAB-BUILDER | read 2026-12-03 | — |
| custom-drivers-64 | Unknown `TU_DEBUG` names are ignored; "all" sets every flag | — | read-in-source-or-docs | MESA-UDEBUG | read 2026-12-03 | — |
| custom-drivers-65 | Upstream has 39 `TU_DEBUG` names (bits 0–38, bit 23 unused); `noconform` and `deck_emu` are not among them. *Corrected 3 Dec 2026 (`tu_util.h` lines 40–77, `tu_util.cc` lines 22–59 on Mesa main, read 3 Dec 2026; chain D17.9):* bits 0–38 with bit 23 unused make 38 names | 39 names (*corrected 3 Dec 2026:* 38) | read-in-source-or-docs | MESA-TUUTIL; MESA-TUUTILH | read 2026-12-03 | upstream main |
| custom-drivers-66 | In Turnip Gen8, `noconform` only makes multiview count as supported where `has_hw_multiview` is false (TL-33); so in the probe's `TU_DEBUG=noconform,nolrz` only `nolrz` acts on the A830 | no effect of noconform | inferred | TL-33; 9; 51 | 2026-12-03 | — |
| custom-drivers-67 | `TU_DEBUG_FILE` toggles 19 runtime flags while running; `nolrz` set at runtime "will still result in LRZ allocation"; runtime options already in `TU_DEBUG` cannot be changed through the file | 19 flags | read-in-source-or-docs | MESA-FDDOC; MESA-TUUTIL | read 2026-12-03 | — |
| custom-drivers-68 | `TU_AUTOTUNE_ALGO=prefer_sysmem` "is better than using ``TU_DEBUG=sysmem``… when done for performance reasons"; default algorithm `bandwidth` | — | read-in-source-or-docs | MESA-FDDOC | read 2026-12-03 | — |
| custom-drivers-69 | `FD_DEV_FEATURES=%feature_name%=%value%:…` overrides device properties, e.g. `has_fs_tex_prefetch=0:max_sets=4` | — | read-in-source-or-docs | MESA-DEVICES | read 2026-12-03 | — |
| custom-drivers-70 | On Android, an unset Mesa variable is looked up as a property: lowercase, "_" → ".", "mesa." prefix, then "debug." and "vendor." prefixes (the bare name only in builds compiled with `ANDROID_API_LEVEL < 33`); `TU_DEBUG` → `debug.mesa.tu.debug`; Swap2 uses `debug.mesa.tu.rp.nowfi` the same way | debug.mesa.tu.debug | read-in-source-or-docs | MESA-OSMISC; SWAP2-README | read 2026-12-03 | Android builds of Mesa |
| custom-drivers-71 | Setting `debug.mesa.tu.debug` with `adb shell setprop` would reach apps with no variables screen (Banana Native, Dolphin) if the shell may set `debug.*` properties and the app starts after the change | untested | inferred | from 70 | — | Fold 7, no root: not tried |
| custom-drivers-72 | `MESA_SHADER_CACHE_MAX_SIZE=512MB` is 512 MiB: the code reads the number and the first suffix letter only; unset means 1 GB | 512 MiB (default 1 GB) | read-in-source-or-docs | MESA-DISKCACHE; MESA-ENVVARS | read 2026-12-03 | — |
| custom-drivers-73 | `MESA_VK_VERSION_OVERRIDE` "will not let you force a version higher than the driver's instance version"; `MESA_NO_ERROR` is OpenGL's `GL_KHR_no_error` | — | read-in-source-or-docs | MESA-ENVVARS | read 2026-12-03 | — |
| custom-drivers-74 | No measurement of `nolrz`, `sysmem`, `noubwc` or `nobin` in a game on any 8 Elite device was found | none | read-in-source-or-docs | all sources above; TL open question 5 | 2026-12-03 | — |
| custom-drivers-75 | "Turnip v27.0.0-R1" is most likely the A6xx/A7xx build of the V38 release. The release text describes only V38 ("V38 build from:" the gen8 branch, "for A8xx GPUs"); GameNative keeps two zips (`Turnip_Gen8_V38.zip`, `Turnip_v27.0.0-R1.zip`); StevenMXZ's R-series up to R5 is "for Adreno A7xx And A6xx"; R3 says "Now, a6xx, a7xx, a8xx, and all patches are built into a single driver" | A6xx/A7xx (likely) | inferred | SMX-REL; SMX-FEED; GN-MANIFEST | 2026-10-19; 2026-11-23; 2026-11-25 | not tried on an A830 |
| custom-drivers-76 | GameNative's list holds two A8xx-capable Turnips without "gen8" in the name: "Turnip Adreno Driver T30 (@Mr_Purple_666)" (zip `turnip_mrpurple_T30-toasted.adpkg.zip`; "Unified: A6XX, A7XX, A8XX") and "Rutabaga-26.10.10" ("compatible with a6xx / a7xx / a8xx (and with 8Gen6 support)") | 2 drivers | read-in-source-or-docs | GN-MANIFEST; PURPLE-REL; SMX-REL | 2026-11-25; 17 Aug (year inferred 2026); 2026-10-14 | — |
| custom-drivers-77 | On those two drivers GameNative adds no `nolrz` (its rule tests the driver name for "gen8"), so running one of them with and without a hand-added `nolrz` changes only LRZ. *Corrected 3 Dec 2026 (chain L12.10, D12.72, O12.2):* the LRZ arm is the driver A/B's Banners-AIO of 24 Nov 2026 or later (arm B2 of chain O12.2) or R3, not T30 or Rutabaga. GameNative adds `nolrz` only to driver names with "gen8", and the AIO's and R3's names lack it, so they run with LRZ on; they also have Mesa's 4 Nov A8XX LRZ fix, which T30 and Rutabaga, by date, most likely lack, as V30 and V38 do [inferred]. A fair A/B sets `nolrz` the same on both arms: `nolrz` is one of the names in GameNative's `TU_DEBUG` list (**Edit container** › **Environment**, tick it in the `TU_DEBUG` line) | clean LRZ A/B | inferred | from 51, 76 | — | untested on the Fold 7 |

## Driver table

All "Vulkan on Adreno 830" values are what the source states for the build. Behind GameNative's wrapper the game sees the container's version (1.3.284 on the Fold 7, claim 52).

| name | maker | newest version and date | base | Vulkan on Adreno 830 | key additions | known Adreno 830 issues | which apps offer it |
|---|---|---|---|---|---|---|---|
| Qualcomm system driver | Qualcomm, via Samsung firmware | 512.800.39 (`0x80320027`), build of 25 Apr 2025 [F7] | proprietary | 1.3.284 [F7] (SD-02) | Qualcomm's compiler (fast on Ocarina, MESH-18) | no placed maps (MESH-45); VKD3D 12_0 only by override (SD-46) | every app ("System") |
| Upstream Mesa Turnip | Mesa (Rob Clark, Qualcomm; Igalia; others) | main 27.0.0-devel (3 Dec 2026); releases 26.3.0 (9 Nov), 26.3.1 (18 Nov 2026) | Mesa | 1.4 (1.4.368 in 1–2 Dec builds) [doc] | A830 entry; LRZ; UBWC ≤ 6; prefer_sysmem for DXVK/vkd3d; KGSL wait fixes (26.3) | GMEM page faults reported by builders (claim 37); 32 KiB shared memory; no mesh | none as plain upstream, except Banners "Standard" |
| Banners-Turnip daily | The412Banner | v27.0.0-20261202 (2 Dec 2026 11:15 UTC) | Mesa main `3d0986d` | 1.4.368 [doc] | A8xx variant: mesh by compute, wave32, 64 KiB shared memory, Deck spoof; AIO variant | "not tested on a device"; 64 KiB fails conformance on an A830 | import (Bannerlator's picker lists the repository) |
| Turnip v27.0.0-R3 (v40) | StevenMXZ | 23 Nov 2026 | Mesa main (27.0.0-devel) + patches, one driver for A6xx–A8xx | 1.4.368 [doc] | mesh-shader emulation (MESH-13, -14) | about 20 % behind Qualcomm at Kokiri (MESH-15); 2 hangs in Mario Kart World (MESH-17); FauxVkDB "68% slower overall" (MESH-33) [8E] | import; Banana Native source |
| Turnip Gen8 V39 / v27.0.0-R2 | StevenMXZ | 7 Nov 2026 | "build from upstream mesa" + unmerged patches | 1.4.367 [doc] | "extra patchs unmerged for AAA games/performance" | Kokiri 12 fps vs 23 on 891.14 (MESH-18) [8E]; FauxVkDB "5% faster overall" (MESH-33) | import; Banana Native source |
| Turnip Gen8 V38 / v27.0.0-R1 | StevenMXZ | 19 Oct 2026 | whitebelyash/mesa-unified turnip/gen8 + upstream (27.0.0) | 1.4.363 [doc] | WinNative patches; Hugo/Vauzi patches. *Corrected 3 Dec 2026 (chain D12.62, D12.63):* those describe the release's `Turnip_Gen8_V38_Patched.zip`, another recipe. GameNative serves `Turnip_Gen8_V38.zip` at 2,765,405 bytes, the size of the release's plain zip, so most likely that build [inferred]; the plain recipe adds the gen8 stack, five KGSL and A8XX fixes and 64 KiB compute shared memory [doc] | none stated; R1 is a separate zip, most likely the A6xx/A7xx build (claim 75) | GameNative list (two zips, `Turnip_Gen8_V38`, `Turnip_v27.0.0-R1`); import |
| Turnip Gen8 V37 / V34 | StevenMXZ | 30 Sep / 4 Aug 2026 (years inferred) | mesa-unified gen8 + upstream | 1.4.363 / 1.4.354 [doc] | V37: A740 tearing fix | none stated | GameNative list |
| Turnip Gen8 V30 | StevenMXZ | 1 May 2026 | whitebelyash/mesa-tu8 | not stated; 1.3.284 shown through the wrapper [F7] | early A8xx support | predates 26.1.0, MR 44838 and the VPC fix (claim 28, [inferred]) | GameNative default for Adreno 83x |
| Gamesir Turnip "Rutabaga" | GameSir/GameHub (extracted), reposted by StevenMXZ | 14 Oct 2026; GameNative "Rutabaga-26.10.10" | not stated | not stated | "fixes for some PC games like Uncharted / Cyberpunk / Spiderman" [report] | none stated | GameNative list (default for 85x) |
| Mr. Purple T30 | MrPurple666 | 17 Aug (year inferred 2026) | 26.3.0-devel, "Upstream to latest Mesa source" | 1.4.359 [doc] | unified A6xx–A8xx | none stated for A830 | GameNative list; Eden's recommendation for 711–899; Banana Native source |
| faux123 Turnip | faux123 | v1.2.10, 10 Nov 2026 | upstream Mesa (commit in notes and `meta.json`) | not stated in the feed | >1 GiB buffer fix, LRZ partial fast clear fix, stale stage addresses, register wait | tested only on an AYN Odin 3 (Android 15) [8E] | import (README gives the GameNative path) |
| Mainline Turnip v32 / Stable v2 | whitebelyash | 19 Sep 2026 | turnip/gen8; turnip/26.2 (26.2.3) | not stated | A8xx gen8 stack used by others | "GMEM rendering produces glitchy picture on A830 (write page faults)"; Eden swizzling glitches | Eden fetcher, Banana Native source, import |
| WN-Turnip | WinNative-Emu | 1.19, 30 Sep 2026 | Mesa `30da39187` (26.3.0-devel) | not stated | mesh + wave32 (1.18); -b and -p variants | -p forces PWR_MAX (heat) | WinNative; import |
| Swap2-Turnip | mamcjr | 0.1.1, 28 Nov 2026 | Mesa `2648b2059f` + 4 patches | not stated | IMapper 5 gralloc for Android 16, faster shuffles | Kokiri 12.2–14.2 fps (MESH-18) [8E, POCO F7 Ultra] | Swap2-Native; import |
| K11MCH1 v26.0.0 R8 | K11MCH1 | 8 Jan 2026 | 26.0.0-devel | 1.4.335 [doc] | "super beta 8xx support", A830v2 descriptor hack | "very" beta; a840 crash until reboot | Eden fetcher ("KIMCHI"), Winlator, Banana Native source |
| Weab-chan Turnip | Weab-chan | 25.3.0-devel, 12 Oct 2025 | Mesa `bbdd688` | — (predates gen8) | sysmem-forcing patch option | does not know the A830 [inferred] | Eden fetcher, Banana Native source |
| airidosas252 patches | airidosas252 | base 20 Nov 2026 (MESH-31) | Mesa main | — | native mesh only with the kernel's AQE | X2-90 / A840 only | none (source patches) |
| Qualcomm 891.17 / 891.14 | Qualcomm, extracted (OnickerMeow credit) | 24 Nov 2026 / 6 Nov 2026 | proprietary 512.891.x | 1.3.351 (891.14) [8E] (SD-43) | +24 −6 extensions and more residency features vs stock (SD-44) | no mesh (MESH-10); VKD3D 11_1 by itself (SD-46); GPU-loss logs (MESH-41) | import; Banana Native ("best results" on one phone, MESH-40) |
| Qualcomm 891.11 / 891.7 | Qualcomm, "extracted from Xiaomi sources" / "from Honor Firmware" | 23 Oct / 5 Oct 2026 | proprietary | 1.3.351 [8E] (SD-43) | as 891.14 | as 891.14 | import |
| Qualcomm 886.6 | Qualcomm, extracted | 24 Nov 2026 | proprietary | — | "for Adreno A7xx (android 13 or newer)" | not for the A830 | — |
| Qualcomm 863.1 | Qualcomm, "from 8Gen6 Sources" | 7 Mar (year inferred 2026) | proprietary | not stated | "Only for Adreno A8xx" | none reported | import |
| Qualcomm 849 | Qualcomm, "extracted from Quest Ray-Ban Display" | 8 Mar (year inferred 2026) | proprietary | 1.4.295 seen on A830 phones (SD-43) | — | listed for A7xx/A6xx by StevenMXZ | GameNative "qcom-849" |
| Qualcomm 842.x | Qualcomm (842.6 "from 8 gen 5 device"; 842.8 from GameHub) | 842.6 30 Sep 2025; 842.8 27 Oct 2025; GameNative 842.13/.16/.19 undated | proprietary | not stated | — | 842.8 silently replaced by the system driver on an S25, Android 17 (MESH-39) | GameNative list; crueter; K11MCH1 |
| Qualcomm 800.x | Qualcomm, repackaged from GameHub | 800.34 to 800.51 (May–Sep 2025); GameNative also qcom-800.64 | proprietary | not stated | — | — | GameNative list; crueter |
| Qualcomm 819.2 / 837 / 840 | Qualcomm, Meta Quest 3 / Ray-Ban glasses | 13 Aug 2025 (inferred) / 14 Jan 2026 | proprietary | 837: 1.3.295 [doc] | — | "For a7xx. Maybe a6xx." | GameNative (Adreno_819, qcom-837, qcom-840); K11MCH1 |
| v762 / v805 / 8E-805.0 / adreno_762.10 | unknown | undated | proprietary (patched for 512.530/512.502 stock) | — | — | provenance not found | GameNative |

## Variable table

"Runtime" means the flag can be changed while a game runs, through `TU_DEBUG_FILE`. Costs on the Adreno 830 are unmeasured unless a grade says otherwise.

| variable or flag | what it does (source words where quoted) | runtime | on the Adreno 830: cost or fix | source |
|---|---|---|---|---|
| `TU_DEBUG=sysmem` | "Force sysmem rendering." | yes | The builders' fix for "glitchy picture on A830 (write page faults)" [report]. Loses tile-memory savings; for DXVK/vkd3d upstream already prefers sysmem (claim 18) | MESA-ENVVARS; WBY-FEED; BANNERS-REL |
| `gmem` | "Force gmem rendering." | yes | risky on gen8 builds (same glitch reports) [report] | MESA-ENVVARS |
| `nobin` / `forcebin` | "Disable hardware binning." / "Force hardware binning." | yes | debug | MESA-ENVVARS |
| `nolrz` | "Disable LRZ." | yes (but LRZ memory is still allocated) | GameNative adds it to every "gen8" driver (claim 51); cost unmeasured | MESA-ENVVARS; MESA-FDDOC; GN-XS |
| `nolrzfc` | "Disable LRZ fast-clear." | yes | faux123 v1.2.10 fixed partial LRZ fast clears on 8xx (claim 34) | MESA-ENVVARS; FAUX-FEED |
| `noubwc` | "Disable UBWC compression." | no | turning compression off cost 0.9 ms in one Odin 3 scene (claim 36) [8E] | MESA-ENVVARS; FAUX-FEED |
| `nocb` / `forcecb` | "Disable concurrent binning." / "Force enable concurrent binning." | no | off by default anyway (claim 19); Banners A8xx forces it off (MESH-30) | MESA-ENVVARS; MESA-DRIRCGEN |
| `flushall` | "Flush all caches before each draw, dispatch, blit, etc." | yes | very slow; it was forced on a8xx until "tu/a8xx: remove enforced TU_DEBUG_FLUSHALL" (Mesa 26.1.0) | MESA-ENVVARS; REL-26.1.0 |
| `syncdraw` | "Wait for GPU to finish after each draw, dispatch, blit, etc." | yes | debugging GPU hangs only | MESA-ENVVARS |
| `rast_order` | "Force enable rast order access…" | yes | debug | MESA-ENVVARS |
| `unaligned_store` | "Force all GMEM stores to be unaligned." | yes | debug | MESA-ENVVARS |
| `dynamic` | "Force translate old renderpasses into dynamic renderpasses." | no | debug | MESA-ENVVARS |
| `3d_load` | "Force GMEM loads via 3D engine." | yes | debug | MESA-ENVVARS |
| `fdm` / `nofdm` / `fdmoffset` / `nobinmerging` | force FDM on / off / offset 0 / "Disable bin merging (used for FDM)" | fdm, nobinmerging: yes | not used by GTA V or Ocarina paths read | MESA-ENVVARS |
| `noconcurrentresolves` / `noconcurrentunresolves` | "Disable concurrent resolves." / "…unresolves." | yes | debug | MESA-ENVVARS |
| `perfc` / `perfcraw` | enable `VK_KHR_performance_query` / "raw performance counters" | no | profiling only | MESA-ENVVARS |
| `check_cmd_buffer_status` | "Check that command buffers are done executing on destruction." | no | debug | MESA-ENVVARS |
| `startup` | logs `TU_DEBUG=0x…` at start (code) | no | the way to see which flags took effect | MESA-TUUTIL |
| `rd` | sets `FD_RD_DUMP_ENABLE` (command-stream dump) | no | large files; debug | MESA-TUUTIL |
| nir, layout, nomultipos, perf, push_consts_per_stage, log_skip_gmem_ops, bos, hiprio, dumpas, comm, computeroundrobin, gmem_warmup | names only, not described in envvars.rst | nir, layout, perf, log_skip_gmem_ops: yes | unknown | MESA-TUUTIL |
| `all` | sets every flag (parser) | — | never use | MESA-UDEBUG |
| `noconform` | not an upstream flag (ignored); in Turnip Gen8 only multiview without hardware multiview (TL-33) | — | no effect [inferred] | MESA-TUUTIL; TL |
| `deck_emu` | Steam Deck spoof in patched gen8 builds ("if a game won't start") | — | patched builds only; ignored upstream | BANNERS-REL; SMX-REL |
| `TU_DEBUG_FILE` | file watched for runtime flags; "The folder containing the file should exist prior to running the application" | — | live A/B of nolrz/sysmem/nobin, except flags already in `TU_DEBUG` | MESA-FDDOC; MESA-TUUTIL |
| `TU_AUTOTUNE_ALGO` | bandwidth (default), profiled, profiled_imm, prefer_sysmem, prefer_gmem | no | prefer_sysmem already applied to DXVK/vkd3d by driconf (Mesa ≥ 26.1.0) | MESA-FDDOC; MESA-DRICONF |
| `TU_AUTOTUNE_FLAGS` | big_gmem, tune_small, preempt_optimize | no | preempt_optimize "should not be used unless the rest of the system is affected by preemption delays" | MESA-FDDOC |
| `TU_GMEM` | overrides the GMEM size (default 12 MiB on the A830) | no | debug | MESA-KGSL; MESA-DEVICES |
| `FD_DEV_FEATURES` | `name=value:name=value` device-property overrides | no | `enable_tp_ubwc_flag_hint=1` is an A740 fix, likely no effect on the A830 (claim 21) | MESA-DEVICES; MESA-DEVINFO |
| `IR3_SHADER_DEBUG` | shader compiler flags (nocache, nofp16, spillall, nopreamble, nodescprefetch, …) | no | debug; `nocache` slows starts | MESA-ENVVARS |
| `FD_MESA_DEBUG` | "Debug flags for the Freedreno driver" (OpenGL) | — | not Turnip | MESA-ENVVARS |
| `MESA_SHADER_CACHE_DISABLE` / `_MAX_SIZE` / `_DIR` | cache on/off; size with K/M/G (default 1 GB); folder | no | GameNative: false / 512MB (= 512 MiB) | MESA-ENVVARS; MESA-DISKCACHE; GN-CONTAINER |
| `MESA_VK_VERSION_OVERRIDE` | changes the reported version, never above the instance version; "(For developers only)" | — | not needed behind GameNative's wrapper | MESA-ENVVARS |
| `MESA_VK_WSI_PRESENT_MODE` | overrides present mode: fifo, relaxed, mailbox, immediate | — | GameNative default mailbox | MESA-ENVVARS; GN-CONTAINER |
| `MESA_VK_WSI_DEBUG` | undocumented; GameNative sets `sw` (no DRI3) or `forcesync` (Sync Every Frame). *Corrected 3 Dec 2026 (GameNative v1.4.1 `14c5905`, `XServerScreen.kt` lines 7057–7058, `Container.java` line 56, read 3 Dec 2026; chain D17.16):* `forcesync` comes only from a stored `syncFrame` of 1; it defaults to 0 and no screen shows a Sync Every Frame switch | — | unknown | GN-XS |
| `MESA_NO_ERROR` | OpenGL `GL_KHR_no_error` | — | no effect on Vulkan | MESA-ENVVARS |
| `debug.mesa.*` properties | Android fallback for every Mesa variable (`TU_DEBUG` → `debug.mesa.tu.debug`) | — | untested on the Fold 7 (claim 71) | MESA-OSMISC |
| `WRAPPER_VK_VERSION` | GameNative wrapper's reported Vulkan version (TL-37) | — | 1.3.284 on the Fold 7 [F7] | GN-XS; TL |
| `WRAPPER_EMULATE_BCN` | wrapper BCn emulation; 3 = auto, 0 for Turnip (TL-40) | — | off on the Fold 7 with Turnip | GN-XS; TL |
| `ADRENOTOOLS_DRIVER_PATH` / `_HOOKS_PATH` / `_DRIVER_NAME` | GameNative's hand-over of the picked package | — | absent → system driver | GN-ATM |

## What the Fold 7 can use

Rules that apply to every row: start cool, change one thing per session, write down the driver name, and check that the driver you picked is the one that ran (a missing package silently falls back to System).

### GameNative: GTA V Legacy (Direct3D 11, DXVK) and Enhanced (Direct3D 12, VKD3D-Proton)

1. **Keep Graphics Driver = Wrapper with a Turnip.** Turnip is what gave Enhanced feature level 12_0 on this phone [F7]; Qualcomm 891.14 would give 11_1 (SD-46) [inferred].
2. **Next driver to try: Turnip Gen8 V38.** *Corrected 3 Dec 2026 (chain C12.3, O12.1, O12.2, O17.6):* not next on its own. GTA V's one driver order: before Enhanced's first start, probe V30, V38 and a Banners-AIO of 24 Nov 2026 or later (R3 optional; O12.1's list also has System and V30 with `FD_DEV_FEATURES=supports_double_threadsize=0`); a driver that fails a must line (12_0, tiled buffer and texture lines ok) is out. V30 starts the game, since a pass makes a driver eligible, not better. Then one A/B, V30 against that Banners-AIO, with `nolrz` set the same on both (O12.2); V38's own game A/B follows (O17.6). System is only Legacy's DirectX 11 fallback. It is already in GameNative's list:
   - Library › the game › **Edit container** › Graphics › **Graphics Driver Version** › Turnip Gen8 V38 (kit/wine/ENHANCED.md, Step 2 item 5, already plans it).
   - It is Mesa 27.0.0-devel of 19 Oct 2026 with WinNative's patches [doc]. It is named "gen8", so GameNative still adds `nolrz`. *Corrected 3 Dec 2026 (chain D12.62, D12.63, L12.4):* GameNative's V38 is most likely the plain zip (2,765,405 bytes) [inferred], which shares only three A8XX fixes with the WinNative recipe; against V30 it changes at least five things at once: the KGSL wait, forced `nocb`, 64 KiB compute shared memory, per-sample interpolation off and a base six months newer [doc].
3. **The LRZ test, on a driver without "gen8" in its name.** Pick **Turnip Adreno Driver T30 (@Mr_Purple_666)** ("Unified: A6XX, A7XX, A8XX") or **Rutabaga-26.10.10** ("compatible with a6xx / a7xx / a8xx") from GameNative's list. GameNative adds no `nolrz` to these [doc]. Run the same scene twice on the same driver: once as is, once with `nolrz` added to `TU_DEBUG` in the container's Environment Variables (for example `TU_DEBUG=noconform,nolrz`). Only LRZ changes, so the difference is LRZ's cost or gain [inferred, untested]. Do not use "Turnip v27.0.0-R1" for this: it is most likely the release's A6xx/A7xx build (claim 75). *Corrected 3 Dec 2026 (chain L12.10, D12.72, O12.2, D17.44; GameNative v1.4.1 `14c5905`, `ContainerConfigDialog.kt` line 1423 and `EnvironmentTab.kt` lines 50–96, read 3 Dec 2026):* the LRZ arm is the driver A/B's Banners-AIO of 24 Nov 2026 or later (arm B2 of chain O12.2) or R3, not T30 or Rutabaga. GameNative adds `nolrz` only to driver names with "gen8", and the AIO's and R3's names lack it, so they run with LRZ on; they also have Mesa's 4 Nov A8XX LRZ fix, which T30 and Rutabaga, by date, most likely lack, as V30 and V38 do [inferred]. A fair A/B sets `nolrz` the same on both arms: `nolrz` is one of the names in GameNative's `TU_DEBUG` list (**Edit container** › **Environment**, tick it in the `TU_DEBUG` line). The tab is titled Environment and has no Environment Variables heading.
4. **Builds newer than GameNative's list need an import:**
   - put the `.zip` in the phone's Download folder;
   - GameNative › **Settings** › **Emulation** › **Driver Manager** › **Import ZIP from device**;
   - then pick it under **Graphics Driver Version** in the container.
   Candidates, newest first:
   - Banners-Turnip daily, the "A8xx" or "Banners-AIO" zip, dated after 20 Nov 2026 (2 Dec build: "not tested on a device");
   - StevenMXZ v27.0.0-R3 (tag v40, 23 Nov 2026);
   - faux123 v1.2.10 (10 Nov 2026; its author tests every release on an Adreno 830, an AYN Odin 3 with Android 15).
   If GameNative already holds a driver with the same `meta.json` name, it silently drops the new zip [doc]: delete the old one in **Driver Manager** first.
5. **After each driver change, re-run `f7d3d12probe`** (kit/wine/tools/d3d12probe). Feature level 12_0 and tiled resources come from the driver (with the kernel under it), so a new driver can change them. The adapter name tells you which driver ran: "Adreno (TM) 830 ()" is Turnip Gen8's naming (TL-12).
6. **Variables** (the container's Environment Variables): *Corrected 3 Dec 2026 (GameNative v1.4.1 `14c5905`, `ContainerConfigDialog.kt` line 1423, `EnvironmentTab.kt` lines 50–96 and `EnvVarInfo.kt` lines 197–205, read 3 Dec 2026; chain D17.44):* the path is the game's menu › **Edit container** › **Environment**; a new variable is **+**, then Name and Value. `TU_DEBUG` there is a pick-list of 26 names, so `sysmem` and `startup` are ticked in its line, not typed.
   - leave `TU_DEBUG` as GameNative sets it;
   - add `sysmem` only if a game shows tile-shaped glitches or flicker;
   - add `startup` once: Turnip then logs the parsed `TU_DEBUG` value [doc] (on Android Mesa's log most likely goes to logcat, `adb logcat`; not checked);
   - never add `flushall`, `syncdraw`, `forcecb` or `all`;
   - do not add `FD_DEV_FEATURES=enable_tp_ubwc_flag_hint=1` (an Adreno 740 fix);
   - keep **Vulkan Version** 1.3.
7. **Do not pick:**
   - "Turnip v26.2.0_R4_OneUI" (the 740 fix);
   - WinNative "-p" builds (forced top GPU clock);
   - Weab-chan builds (no A8xx);
   - Qualcomm drivers for Enhanced.
   For Legacy (Direct3D 11), a Qualcomm 842.x/849 from GameNative's list is a possible later A/B, unmeasured on the Fold 7.

### Banana Native: Ocarina

1. **Run A:** Game settings › **GPU driver**: **System** (banana/README.md step 4). *Corrected 3 Dec 2026 (Banana Native v0.3.54 (41b24b42ee, public mirror github.com/Kaoz625/BananaNative), `android/app/src/main/java/dev/nxnative/android/GameSettings.java` lines 353 and 427, `res/values/strings.xml` lines 1051 and 1136, read 3 Dec 2026; chain D3.22):* the path is the game's page (Game settings) › **Performance** › **Speed** › **GPU driver**: **System (the phone's own driver)**, or leave it on **Recommended (System)**. Turnip is slower than Qualcomm's driver on this game on an AYN Odin 3 and a POCO F7 Ultra, both Adreno 830 (MESH-15, MESH-18) [8E].
2. **After run A,** the only custom candidate is Qualcomm 891.14 (or 891.17). Install it through Banana Native's driver picker (sources in MESH-34). It is unmeasured against System on this game on an A830, with GPU-loss logs and first-use stalls (MESH-40, MESH-41). Check the driver line in the log; a custom Qualcomm driver can silently fall back (MESH-39).
3. **Turnip flags:** Banana Native has no variables screen. The only routes are a driver with a built-in default (Swap2-Turnip's README describes one, patch 0003, but its release 0.1.1 carries only 0001, 0002, 0004 and 0005) or `adb shell setprop debug.mesa.tu.debug <flags>` before starting the app [inferred, untested].

### Dolphin: NFL Street Reborn

1. Start on the system driver.
2. Only if graphics are wrong, install a Turnip that knows the A8xx (R3/v40, faux123 v1.2.10 or a Banners A8xx build dated after 20 Nov 2026): Dolphin › **Settings cog** › **Graphics Settings** › **GPU driver** › **Install driver**, then pick the zip.
3. Dolphin uninstalls a driver whose `meta.json` `minApi` is above the phone's SDK (36). Weab-chan's package builder writes `"minApi": 27` [doc]; no other package's `meta.json` was inspected.
4. Nothing on the Fold 7 is measured.

### Ship of Harkinian

No evidence that it loads custom drivers; it uses the system driver (gap).

### If a Winlator fork or Eden is ever used

- Winlator Bionic: settings › **Adrenotools GPU Drivers** › **Install**; container Graphics Driver = Wrapper.
- Eden's fetcher suggests "Mr. Purple T30" for Adreno 711–899.

## Contradictions with the repository

| file | says | now | evidence |
|---|---|---|---|
| `kit/wine/ENHANCED.md` Step 2, item 3 (line 37) | "Turnip Gen8 V30 (GameNative's default for Adreno 8xx)" | V30 is GameNative's default for Adreno 83x only; 84x gets "Turnip Adreno Driver T26 (@Mr_Purple_666)", 85x "Rutabaga-26.10.10" | claim 50 (GN-CU, GN-GPUINFO, master 3 Dec 2026) |
| `kit/f7kit/manifest.py` line 27; `research/fps/notes/gtav-translation-stack.md` translation-stack-36 and its gap (line 197) "Meaning of TU_DEBUG=noconform" | default `TU_DEBUG=noconform`, meaning unknown | `noconform` is not an upstream flag (ignored); in Turnip Gen8 it only affects multiview on GPUs without hardware multiview, so it does nothing on the Adreno 830. Harmless; keep or drop | claims 64–66 |
| `research/10-gemini-fact-check-of-research-archive.md` lines 47, 82, 108, 143 and 153 (raw Gemini, unchecked) | `enable_tp_ubwc_flag_hint=1` "Matches Samsung One UI firmware's gralloc texture-processor UBWC hint, preventing severe screen flickering and UI corruption" (line 108), a "One UI UBWC hint" in the planned Fold7-Turnip (lines 47, 82, 143), and a plan to "bake in FD_DEV_FEATURES=enable_tp_ubwc_flag_hint=1 for One UI gralloc" (line 153) | an Adreno 740 toggle that upstream Turnip never applies on A8xx; Banners lists the One UI variant for the 8 Gen 2 only; no effect expected on the Fold 7 | claims 20, 21, 32 |
| `research/fps/notes/gtav-translation-stack.md` translation-stack-28 | "Whether 'Turnip Gen8 V30' has the fault is not verified" | still not verified, but V30 (1 May 2026) predates MR 44838 (8 Oct 2026) by five months; assume it has the fault until a V30-vs-V38 run says otherwise | claims 27, 28 [inferred] |
| `research/fps/notes/cross-android17-platform.md` line 59 (android17-platform-19); `ocarina-adreno830-driver-mesh.md` MESH-36 | libadrenotools PR #27 "is a draft" | the 3 Dec summary of the pull-request list, asked for "open/draft/merged/closed", gave PR #27 as "Open". That is a weak signal, since a draft is also open and a summary can drop the badge; the 2 Dec verification file (`verification/ocarina-adreno830-driver-mesh.verify.md` line 57) says "Draft". Unresolved; read the PR page itself | LAT-PRS |
| `research/fps/notes/cross-android17-platform.md` line 76 (android17-platform-36) | K11MCH1 One UI note, "year not shown" | the release feed dates the `FD_DEV_FEATURES = enable_tp_ubwc_flag_hint=1` "ONE UI bug" notes from rc04 (2025-11-22) to rc08 (2026-01-08) | claim 42; K11-FEED |
| `research/02-cutting-edge-fixes-build-vs-use-roadmap.md` line 50 | "The Mesa freedreno docs page is outdated (it still describes Turnip as a Vulkan 1.3 driver for Adreno 6xx)" | confirmed (no change): the page says 1.3; the code reports 1.4 for chip ≥ 7 | claim 12 |
| `research/02-cutting-edge-fixes-build-vs-use-roadmap.md` line 57 | per faux123's notes, "ray queries work" | upstream offers ray queries only when the kernel reports ray tracing enabled (fuse); on the Fold 7 unknown, and the D3D12 probe showed ray tracing tier 0. *Corrected 3 Dec 2026 (chain D12.73):* the fuse is most likely on [inferred]: V30's source (mesa-tu8 at `d185f62a24`) offers the A830's ray queries only if KGSL reports the fuse on, and otherwise, or if the query fails, ends the GPU name " (raytracing disabled)" [doc]; the probe's name on the phone, "Adreno (TM) 830 ()", lacks that suffix [F7]. A direct read is still to come | claim 13; PROBE |
| `research/adreno-830/notes/translation-layers.md` lines 58 and 328 (sibling note, 3 Dec) | for an LRZ-on test use "Turnip v27.0.0-R1", "which has no "gen8" in its name" | R1 is most likely the A6xx/A7xx build of the V38 release, so it may not be a fair A8xx comparison or may not start. Use T30 or Rutabaga (A8xx stated, no "gen8" in the name) and add `nolrz` by hand for the other arm. *Corrected 3 Dec 2026 (chain L12.10, D12.72, O12.2, D17.44):* the LRZ arm is the driver A/B's Banners-AIO of 24 Nov 2026 or later (arm B2 of chain O12.2) or R3, not T30 or Rutabaga. GameNative adds `nolrz` only to driver names with "gen8", and the AIO's and R3's names lack it, so they run with LRZ on; they also have Mesa's 4 Nov A8XX LRZ fix, which T30 and Rutabaga, by date, most likely lack, as V30 and V38 do [inferred]. A fair A/B sets `nolrz` the same on both arms: `nolrz` is one of the names in GameNative's `TU_DEBUG` list (**Edit container** › **Environment**, tick it in the `TU_DEBUG` line) | claims 75–77 |

### Updates to the Ocarina driver note (`research/fps/notes/ocarina-adreno830-driver-mesh.md`)

- **MESH-09** (dates of 891.x): 891.7's release page shows 5 Oct 2026, while its feed entry is updated 2026-10-20T15:21:24Z, probably a later edit; 891.11 was 23 Oct, 891.14 6 Nov 2026 00:23 UTC and 891.17 24 Nov 2026 16:44 UTC.
- **MESH-30:** the 2 Dec 2026 Banners build (Mesa `3d0986d`) supersedes the 1 Dec build. Its tips still say "`TU_DEBUG=sysmem` if an A830 looks glitchy".
- **MESH-32:** Mesa 26.3.1 is dated 18 Nov 2026.
- **MESH-34:** Eden's own fetcher lists five of Banana Native's six sources (not StevenMXZ). It recommends "Mr. Purple T30" (17 Aug 2026, 26.3.0-devel) for Adreno 711–899; Weab-chan's newest build (12 Oct 2025) does not know the A8xx.
- **MESH-36:** see the PR #27 row above.
- **MESH-39:** GameNative falls back the same way; its only trace is the log line "Driver not found: … - Falling back to System driver" (claim 54).
- **MESH-43:** faux123 v1.2.10 is of 2026-11-10T18:43:07Z. Its README says all results come from one AYN Odin 3, "Android 15, rootless".

## Dead ends

- **gitlab.freedesktop.org:** merge request pages and the API returned a proxy refusal; the research tool reported "disallowed by the site's robots.txt". So there is no status for open a8xx merge requests (mesh, AQE, performance).
- **docs.mesa3d.org:** host not resolvable. Used the GitHub mirror `chaotic-cx/mesa-mirror` instead (same docs in `docs/`).
- **www.phoronix.com, www.androidauthority.com:** not resolvable. The Mesa 26.0 gen8 article and the Rob Clark A830/A840 statement were not read.
- **fauxvkdb.canonspike.com:** not resolvable. FauxVkDB figures come only through the repository's MESH and SD claims.
- **downloads.gamenative.app:** blocked, so no driver zip and no `meta.json` were inspected; GameNative's V30 package contents are unknown.
- **reddit.com / old.reddit.com, lists.freedesktop.org, newreleases.io, web.archive.org, git.eden-emu.dev, mesamatrix.net:** blocked or not resolvable.
- **GameNative issue search** ("Adreno 830"): the page returned "0 results" (client-rendered search); dropped.
- **OpenResearch tools:** Bad Gateway; dropped after the first failures.
- **Searches for "v805", "v762", "v819" provenance:** nothing beyond the release lists above.
- **MaxsTechReview/Turnip README:** 404.
- **Mesa3D/mesa raw paths on GitHub:** 404; the chaotic-cx mirror worked.

These hosts would have to be allowed in the session's network settings for a later check: gitlab.freedesktop.org, docs.mesa3d.org, www.phoronix.com, www.androidauthority.com, fauxvkdb.canonspike.com, downloads.gamenative.app, reddit.com, git.eden-emu.dev, lists.freedesktop.org, newreleases.io, web.archive.org.

## Open questions

1. **What does `nolrz` cost on the Adreno 830?** Use one driver without "gen8" in its name that states A8xx support (GameNative's T30 or Rutabaga). Run it with and without a hand-added `nolrz` in `TU_DEBUG`: same scene, cool start, `f7 bench` (claim 77). A second route is a Gen8 zip whose `meta.json` "name" has "gen8" removed (rezip on a computer) [inferred]. Do not use V38 against R1: they are probably different builds for different GPU families (claim 75). *Corrected 3 Dec 2026 (chain L12.10, D12.72, O12.2, D17.44):* the LRZ arm is the driver A/B's Banners-AIO of 24 Nov 2026 or later (arm B2 of chain O12.2) or R3, not T30 or Rutabaga. GameNative adds `nolrz` only to driver names with "gen8", and the AIO's and R3's names lack it, so they run with LRZ on; they also have Mesa's 4 Nov A8XX LRZ fix, which T30 and Rutabaga, by date, most likely lack, as V30 and V38 do [inferred]. A fair A/B sets `nolrz` the same on both arms: `nolrz` is one of the names in GameNative's `TU_DEBUG` list (**Edit container** › **Environment**, tick it in the `TU_DEBUG` line).
2. **Does V30 have the KGSL blocking-wait fault (MR 44838)?** A V30 against V38 run of the D3D12 probe and of one GTA V scene would show it as CPU and GPU taking turns.
3. **Does `adb shell setprop debug.mesa.tu.debug sysmem` work without root on the Fold 7,** and does Banana Native's or Dolphin's Turnip pick it up? Check with `adb shell getprop debug.mesa.tu.debug` and a driver log that prints `TU_DEBUG` (add `startup`).
4. **Is the ray-tracing fuse on?** Through the wrapper the name is rewritten, so the " (raytracing disabled)" suffix cannot show. `vulkaninfo` outside Wine or a Turnip log line would answer it. *Corrected 3 Dec 2026 ([custom-drivers check](verification/custom-drivers.verify.md), "Added 3 Dec 2026", item 15; chain D12.73):* the name is not rewritten: "Adreno (TM) 830 ()" is Turnip Gen8's own (TL-12). The fuse is most likely on [inferred]: V30's source (mesa-tu8 at `d185f62a24`) offers the A830's ray queries only if KGSL reports the fuse on, and otherwise, or if the query fails, ends the GPU name " (raytracing disabled)" [doc]; the probe's name on the phone, "Adreno (TM) 830 ()", lacks that suffix [F7]. A direct read is still to come.
5. **The probe's "device 0x0001"** is unexplained: Turnip reports the chip ID, and Qualcomm reports 0x44050001 (TL-12).
6. **Provenance of GameNative's v762, v805 and 8E-805.0.**
7. **Open Mesa merge requests for A8xx** (mesh shaders, AQE, performance, concurrent binning on gen8): GitLab unreachable.
8. **Does any build fix the A830 GMEM "write page faults"** that whitebelyash and Banners still work around with `sysmem` (Banners tip of 2 Dec 2026)?
9. **Does `TU_AUTOTUNE_ALGO=profiled` work on KGSL** (it needs CP counters; 26.1.0 disabled counter-based features for KGSL)?
10. **Is `TU_DEBUG_FILE` usable from a GameNative container?** It needs a folder that both Wine and the Android side can reach before start.
11. **One UI 8.0 specifics:** KGSL version, reported UBWC version and fault handling on the Fold 7 (read `dumpsys` or a Turnip log once).

## Sources

Mesa (GitHub mirror `chaotic-cx/mesa-mirror`, branch main, read 3 Dec 2026; newest freedreno commit 2 Dec 2026 20:53 UTC):
- MESA-TUUTIL: https://github.com/chaotic-cx/mesa-mirror/blob/main/src/freedreno/vulkan/tu_util.cc (read 2026-12-03)
- MESA-TUUTILH: https://github.com/chaotic-cx/mesa-mirror/blob/main/src/freedreno/vulkan/tu_util.h (read 2026-12-03)
- MESA-TUDEV: https://github.com/chaotic-cx/mesa-mirror/blob/main/src/freedreno/vulkan/tu_device.cc (read 2026-12-03)
- MESA-KGSL: https://github.com/chaotic-cx/mesa-mirror/blob/main/src/freedreno/vulkan/tu_knl_kgsl.cc (read 2026-12-03)
- MESA-CMDBUF: https://github.com/chaotic-cx/mesa-mirror/blob/main/src/freedreno/vulkan/tu_cmd_buffer.cc (read 2026-12-03)
- MESA-AUTOTUNE: https://github.com/chaotic-cx/mesa-mirror/blob/main/src/freedreno/vulkan/tu_autotune.cc (read 2026-12-03)
- MESA-DRICONF: https://github.com/chaotic-cx/mesa-mirror/blob/main/src/freedreno/vulkan/00-turnip-defaults.conf (read 2026-12-03)
- MESA-DRIRCGEN: https://github.com/chaotic-cx/mesa-mirror/blob/main/src/freedreno/vulkan/tu_drirc_gen.py (read 2026-12-03)
- MESA-DEVICES: https://github.com/chaotic-cx/mesa-mirror/blob/main/src/freedreno/common/freedreno_devices.py (read 2026-12-03)
- MESA-DEVINFO: https://github.com/chaotic-cx/mesa-mirror/blob/main/src/freedreno/common/freedreno_dev_info.h (read 2026-12-03)
- MESA-UDEBUG: https://github.com/chaotic-cx/mesa-mirror/blob/main/src/util/u_debug.c (read 2026-12-03)
- MESA-OSMISC: https://github.com/chaotic-cx/mesa-mirror/blob/main/src/util/os_misc.c (read 2026-12-03)
- MESA-DISKCACHE: https://github.com/chaotic-cx/mesa-mirror/blob/main/src/util/disk_cache.c (read 2026-12-03)
- MESA-ENVVARS: https://github.com/chaotic-cx/mesa-mirror/blob/main/docs/envvars.rst (read 2026-12-03)
- MESA-FDDOC: https://github.com/chaotic-cx/mesa-mirror/blob/main/docs/drivers/freedreno.rst (read 2026-12-03)
- MESA-VERSION: https://github.com/chaotic-cx/mesa-mirror/blob/main/VERSION (read 2026-12-03)
- MESA-NEWFEAT: https://github.com/chaotic-cx/mesa-mirror/blob/main/docs/relnotes/new_features.txt (read 2026-12-03)
- REL-26.0.0: https://github.com/chaotic-cx/mesa-mirror/blob/main/docs/relnotes/26.0.0.rst (2026-02-11); official copy https://docs.mesa3d.org/relnotes/26.0.0.html (not reachable)
- REL-26.1.0: https://github.com/chaotic-cx/mesa-mirror/blob/main/docs/relnotes/26.1.0.rst (2026-05-06)
- REL-26.2.0: https://github.com/chaotic-cx/mesa-mirror/blob/main/docs/relnotes/26.2.0.rst (2026-08-05)
- REL-26.3.0: https://github.com/chaotic-cx/mesa-mirror/blob/main/docs/relnotes/26.3.0.rst (2026-11-09)
- REL-26.3.1: https://github.com/chaotic-cx/mesa-mirror/blob/main/docs/relnotes/26.3.1.rst (2026-11-18)
- MESA-FEED-DEV: https://github.com/chaotic-cx/mesa-mirror/commits/main/src/freedreno/common/freedreno_devices.py.atom (entries 2026-11-09 to 2026-12-02)
- MESA-FEED-FD: https://github.com/chaotic-cx/mesa-mirror/commits/main/src/freedreno.atom (entries of 2026-12-02)

Community drivers:
- SMX-REL: https://github.com/StevenMXZ/Adreno-Tools-Drivers/releases and ?page=2 … ?page=6 (read 2026-12-03; list dates without year)
- SMX-FEED: https://github.com/StevenMXZ/Adreno-Tools-Drivers/releases.atom (entries 2026-05-23 to 2026-11-24)
- BANNERS-REL: https://github.com/The412Banner/Banners-Turnip/releases (newest 2026-12-02 11:15 UTC)
- FAUX-FEED: https://github.com/faux123/turnip-faux123-driver/releases.atom (entries 2026-11-03 to 2026-11-10)
- FAUX-README: https://github.com/faux123/turnip-faux123-driver (README, read 2026-12-03)
- PURPLE-REL: https://github.com/MrPurple666/purple-turnip/releases (T30 17 Aug, year inferred 2026); PURPLE-FEED: https://github.com/MrPurple666/purple-turnip/releases.atom (entries updated 2025-06-01)
- K11-FEED: https://github.com/K11MCH1/AdrenoToolsDrivers/releases.atom (entries 2025-11-12 to 2026-01-14); K11-REL: https://github.com/K11MCH1/AdrenoToolsDrivers/releases?page=2 (and ?page=3, ?page=4; dates without year)
- K11-DOCS: https://github.com/K11MCH1/AdrenoToolsDrivers/blob/main/docs/dolphin.md and https://github.com/K11MCH1/AdrenoToolsDrivers/blob/main/docs/winlator.md (undated)
- WBY-FEED: https://github.com/whitebelyash/AdrenoToolsDrivers/releases.atom (entries 2026-06-16 to 2026-09-19)
- WEAB-FEED: https://github.com/Weab-chan/freedreno_turnip-CI/releases.atom (newest 2025-10-12); WEAB-BUILDER: https://github.com/Weab-chan/freedreno_turnip-CI/blob/main/turnip_builder.sh (read 2026-12-03)
- CRUETER-FEED: https://github.com/crueter/GameHub-8Elite-Drivers/releases.atom (entries 2025-05-25 to 2025-10-27)
- WN-FEED: https://github.com/WinNative-Emu/Drivers/releases.atom (entries 2026-09-21 to 2026-09-30); WN-README: https://github.com/WinNative-Emu/Drivers (read 2026-12-03)
- SWAP2-FEED: https://github.com/mamcjr/Swap2-Turnip/releases.atom (2026-11-23, 2026-11-28); SWAP2-README: https://github.com/mamcjr/Swap2-Turnip (read 2026-12-03)

Apps and loader:
- GN-CU: https://github.com/utkarshdalal/GameNative/blob/master/app/src/main/java/app/gamenative/utils/ContainerUtils.kt (master, read 2026-12-03)
- GN-GPUINFO: https://github.com/utkarshdalal/GameNative/blob/master/app/src/main/java/com/winlator/core/GPUInformation.java (master, read 2026-12-03)
- GN-XS: https://github.com/utkarshdalal/GameNative/blob/master/app/src/main/java/app/gamenative/ui/screen/xserver/XServerScreen.kt (master, read 2026-12-03)
- GN-CONTAINER: https://github.com/utkarshdalal/GameNative/blob/master/app/src/main/java/com/winlator/container/Container.java (master, read 2026-12-03)
- GN-ATM: https://github.com/utkarshdalal/GameNative/blob/master/app/src/main/java/com/winlator/contents/AdrenotoolsManager.java (master, read 2026-12-03)
- GN-GPUHELPER: https://github.com/utkarshdalal/GameNative/blob/master/app/src/main/java/com/winlator/core/GPUHelper.java (master, read 2026-12-03)
- GN-DXVK: https://github.com/utkarshdalal/GameNative/blob/master/app/src/main/java/com/winlator/core/DXVKHelper.java (master, read 2026-12-03)
- GN-ARRAYS: https://github.com/utkarshdalal/GameNative/blob/master/app/src/main/res/values/arrays.xml; GN-STRINGS: https://github.com/utkarshdalal/GameNative/blob/master/app/src/main/res/values/strings.xml (master, read 2026-12-03)
- GN-MANIFEST: https://github.com/utkarshdalal/GameNative/blob/master/manifest.json ("updatedAt": "2026-11-25")
- LAT-H: https://github.com/bylaws/libadrenotools/blob/master/include/adrenotools/driver.h; LAT-HOOK: https://github.com/bylaws/libadrenotools/blob/master/src/hook/hook_impl.cpp; LAT-MAIN: https://github.com/bylaws/libadrenotools/blob/master/src/hook/main_hook.c (master; newest merge 10 Sep 2024)
- LAT-ISSUES: https://github.com/bylaws/libadrenotools/issues?q=is%3Aissue; LAT-PRS: https://github.com/bylaws/libadrenotools/pulls?q=is%3Apr (read 2026-12-03)
- DOLPHIN-GDH: https://github.com/dolphin-emu/dolphin/blob/master/Source/Android/app/src/main/java/org/dolphinemu/dolphinemu/utils/GpuDriverHelper.kt (master, read 2026-12-03)
- EDEN-FETCH: https://github.com/eden-emulator/mirror/blob/master/src/android/app/src/main/java/org/yuzu/yuzu_emu/fragments/DriverFetcherFragment.kt (master mirror, read 2026-12-03)
- BANNERLATOR: https://github.com/The412Banner/Bannerlator/blob/master/docs/graphics-wrappers-guide.md (undated; "as shipped with 2.8")
- GHLITE: https://github.com/Producdevity/gamehub-lite (README, undated)
- LUDASHI: https://github.com/StevenMXZ/Winlator-Ludashi (README, undated)

Repository files (read 3 Dec 2026):
- PROBE: `kit/wine/results/2026-12-02-d3d12-probe-1.txt` (2026-12-02 15:38, the owner's Fold 7)
- ENH: `kit/wine/ENHANCED.md`; `kit/wine/tools/d3d12probe/README.md`
- MESH: `research/fps/notes/ocarina-adreno830-driver-mesh.md` (claims 01–47)
- `research/fps/notes/gtav-translation-stack.md` (claims 24–36); `research/fps/notes/cross-android17-platform.md` (claims 15, 19)
- TL: `research/adreno-830/notes/translation-layers.md` (claims 11, 12, 32, 33, 37, 40; lines 58 and 328; sibling note of 3 Dec 2026)
- SD: `research/adreno-830/notes/stock-driver.md` (claims 01, 02, 43, 44, 46, 47; sibling note of 3 Dec 2026)
- `research/fps/notes/verification/ocarina-adreno830-driver-mesh.verify.md` (line 57, 2 Dec 2026)
- `banana/README.md` (step 4); `research/02-cutting-edge-fixes-build-vs-use-roadmap.md`; `research/10-gemini-fact-check-of-research-archive.md`; `kit/f7kit/manifest.py`
