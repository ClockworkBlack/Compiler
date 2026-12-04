# Vulkan 06: the drivers in 2026 (Mesa, Turnip and the vendors)

> Compiled on 2 December 2026 from the Mesa 26.0–26.3 release notes, Khronos and LunarG posts, vendor and press reports, and the repository's own driver evidence. Labels as in [README](README.md#labels). Sources: [sources.md](sources.md).

## The short version

- **Mesa shipped four releases in 2026:** 26.0 (11 February), 26.1 (6 May), 26.2 (5 August) and 26.3 (9 November). On the quarterly rhythm, 27.0 is due around February 2027 **[doc]** **[inferred]**.
- **Mesa is now *the* Linux Vulkan stack.** AMD discontinued its own AMDVLK driver on 15 September 2025 and backs RADV as its official open driver **[doc]**. Valve's Steam Deck runs RADV and its Steam Frame runs Turnip **[doc]**.
- **Turnip (Qualcomm Adreno) gained the Adreno 8xx generation upstream in 2026** (26.0 laid the foundations; later releases added A830 set-up, Android plumbing and A8xx fixes) and is the Vulkan driver of Valve's Snapdragon-based Steam Frame **[doc]**.
- **Big features landed driver by driver:** present timing in six Mesa drivers at once (26.1), descriptor heaps on by default in RADV and Intel's ANV (26.2), mesh shaders in NVK (26.2), KosmicKrisp upstream (26.0) and Vulkan 1.4 conformant (September 2026) **[doc]**.
- **Qualcomm's own drivers lag on the Adreno 830:** every stock build seen reports Vulkan 1.3.284; the newest Qualcomm build loaded as a custom driver reports 1.3.351; only Adreno 840 drivers report 1.4 **[report]**.

## 1. Mesa release by release (Vulkan highlights)

| Release | Date | Highlights |
|---|---|---|
| 26.0 | 11 Feb 2026 | **KosmicKrisp** (Vulkan on Metal) added; **Adreno gen8 foundations** in Turnip and freedreno (A840 and X2-85 device entries, a placeholder A8xx device, an A830 drm-shim for testing, gen8 descriptors, samplers, LRZ, queries and instruction encodings); CI moved to Android 16 **[doc]** |
| 26.1 | 6 May 2026 | **`VK_EXT_present_timing` in RADV, NVK, Turnip, ANV, Honeykrisp and panvk**; RADV descriptor heaps behind `RADV_EXPERIMENTAL=heap`; `device_address_commands`, `internally_synchronized_queues`, `primitive_restart_index` in RADV; `copy_memory_indirect` in NVK and RADV; Turnip: `QCOM_image_processing`, compute derivatives on a6xx, `depth_clamp_zero_one`, `depth_clamp_control`, unsized uniform arrays, device memory reports; Zink can be built against Turnip on Android's KGSL kernel driver; Android CI with ANGLE on Turnip **[doc]**. The repository's reading adds upstream A830 set-up and LRZ re-enabled for gen8 ([notes](../fps/notes/gtav-translation-stack.md)) **[doc]** |
| 26.2 | 5 Aug 2026 | **RADV and ANV turn descriptor heaps on by default** (ANV: commit `247afa047e`, landed 26 Jun 2026); RADV `shader_constant_data`, `shader_abort`, `device_fault`, `maintenance11`, `shader_fma`, `extended_flags`; **NVK gets `VK_EXT_mesh_shader`**; present timing on X11; `GOOGLE_display_timing` for direct display in all Mesa drivers; Turnip: `maintenance9`, deferred image creation and shared images for Android buffers, gen8 performance counters, the enforced flush-all removed on a8xx (*corrected 3 Dec 2026 ([Turnip 01](../turnip-adreno830/01-upstream-mesa.md), section 1; Mesa 26.1.0's release notes):* that removal first shipped in 26.1.0, so it belongs to the row above), a compute round-robin hardware workaround (`TU_DEBUG=computeroundrobin`); Arm Mali G1-Ultra, G1-Premium and G1-Pro support; OpenCL 3.1 in rusticl **[doc]** |
| 26.3 | 9 Nov 2026 | Turnip: `QCOM_rotated_copy_commands`, Vulkan 1.3 and multiview on every a6xx, image-compression control (UBWC can be reported and switched off), subgroup size from the hardware's thread size; NVK: `device_address_commands`, `internally_synchronized_queues`, `maintenance11`, `primitive_restart_index`, H.264 decode; Honeykrisp: untyped pointers, `maintenance10`, `shader_fma`; RADV: `AMD_anti_lag`, cooperative-matrix maintenance1 and more NV cooperative-matrix-2 features; panvk: `KHR_cooperative_matrix`, `maintenance10`/`11`, Vulkan 1.3 on Bifrost (v6–7); ANV descriptor-heap path bug fixed; KosmicKrisp reports conformance 1.4.6.2 **[doc]** |

## 2. Turnip, the open driver for Adreno

**Who works on it.** Igalia (for Valve) and Valve's own engineers, with Collabora on Android CI; Qualcomm's Rob Clark works on the upstream Adreno 8xx support **[doc]**.

**Conformance.** Vulkan 1.4 on Adreno 700-series hardware; full Vulkan 1.3 on the 600 series (previously officially conformant only at 1.1); Adreno 800-series support is newer **[doc]**.

**Android.** Since 2026, every merge request that touches Turnip or Mesa's common Vulkan code is tested on real Android environments (Cuttlefish with a virtio Turnip, ANGLE on Turnip, Skia's Vulkan back end, Android CTS graphics tests) **[doc]**. Mesa 26.2 added Android hardware-buffer plumbing to Turnip **[doc]**.

**The Steam Frame.** Valve's headset (Snapdragon 8 Gen 3, Adreno 750) uses Turnip as its Vulkan driver and Zink for all OpenGL ("zink all the way down", on Android and native) **[doc]**. Igalia says it implemented many extensions for it and reached higher correctness than the proprietary driver **[doc]**. Valve added foveated rendering to Turnip through fragment density maps and plans Adreno 800-series support for it **[doc]**. Detail: [file 07](07-translation-layers.md).

**Ray tracing.** Turnip has hardware ray queries on Adreno 740 and newer, using the ray-tracing unit Qualcomm introduced with the Snapdragon 8 Gen 2; it was the fourth Mesa driver with ray-tracing acceleration **[doc]**. The Adreno 830 stock driver exposes ray queries and acceleration structures but not ray-tracing pipelines **[doc]**.

**Mesh shaders.** No Mesa release has Turnip mesh shaders. Community A8xx builds emulate them with compute; one out-of-tree hardware path exists for the X2 Elite laptop chip **[doc]** ([repository notes](../fps/notes/ocarina-adreno830-driver-mesh.md)).

**Community builds.** Android emulators load Turnip through `libadrenotools`. Builders such as StevenMXZ, Banners-Turnip, Piperella, whitebelyash and faux123 ship Mesa-main builds with A8xx patches; the repository tracks them build by build ([translation-stack notes](../fps/notes/gtav-translation-stack.md)) **[doc]**. Piperella's A8xx set, for example, carries whitebelyash's `mesa-tu8` patches (UBWC gralloc detection, a `disable_gmem` property, A8xx registers and A810/A825/A829/A830 configs) and is labelled experimental **[doc]**.

## 3. The other Mesa drivers

| Driver | Hardware | 2026 notes |
|---|---|---|
| RADV | AMD | The reference Proton driver. Descriptor heaps by default (26.2), present timing, anti-lag, cooperative matrices; DXVK's minimum is RADV 25.0, vkd3d-proton recommends 26.1+ **[doc]** |
| ANV | Intel Arc / Xe | Present timing (26.1); descriptor heaps on by default from 26.2; Panther Lake fixes **[doc]** |
| NVK | NVIDIA | Mesh shaders (26.2), many 2026 KHR extensions (26.3), H.264 decode; DXVK supports it but says it is often slower than NVIDIA's driver **[doc]** |
| panvk | Arm Mali | Vulkan 1.3 on Bifrost, cooperative matrices, Mali G1 family, G715/G615 support **[doc]** |
| Honeykrisp | Apple M-series on Asahi Linux | Vulkan 1.3 conformant in 2024 and part of Mesa's 1.4 conformance on Apple hardware; 2026 KHR extensions **[doc]** |
| KosmicKrisp | Apple silicon on macOS 26+ (over Metal 4) | Upstream in 26.0; 1.3 conformant October 2025, 1.4 September 2026; about three times faster than at 1.3; now the recommended Vulkan on Macs **[doc]** |
| pvr | Imagination PowerVR | Many 1.3/1.4 features in 26.3 **[doc]** |
| v3dv | Raspberry Pi | Unified image layouts, `map_memory2`, Perfetto tracepoints **[doc]** |
| lavapipe | CPU (software) | Two queues per family, cooperative-matrix features **[doc]** |
| Venus | Vulkan over virtio (VMs) | CI on Android and Turnip **[doc]** |
| Zink | OpenGL on any Vulkan driver | Default GL on the Steam Frame; works on KosmicKrisp **[doc]** |
| Dozen | Vulkan on Direct3D 12 (Microsoft) | Never needed Apple's portability extensions **[doc]** |

## 4. Vendor drivers

**NVIDIA** **[doc]**:

- First with descriptor heaps (R595); DXVK requires 595.84 or newer for them, and vkd3d-proton recommends 595-series drivers as a minimum.
- 615.71.09 (Linux) enabled Reflex for Vulkan-native games under Proton.
- DXVK 3.2 recommends 620.70.06 or newer for its Reflex rewrite.
- A descriptor-heap bug with acceleration structures in 610.74 is described in [file 03](03-descriptor-heaps.md) **[report]**.

**AMD** **[doc]**:

- On Linux, RADV is official (AMDVLK is discontinued).
- On Windows, AMD's driver has descriptor heaps, but DXVK 3.2 disables them there because of reported problems.
- DXVK says AMD's Windows driver for RDNA1/2 gets no feature updates and runs only a slow legacy binding path; such users should stay on DXVK 2.x.

**Intel:** ANV on Linux (above).

**Qualcomm (Adreno)**:

| Build | Where seen | Reports |
|---|---|---|
| 512.800.39 (`0x80320027`) | The owner's Fold 7, Android 16 | Version from the phone's own logs **[F7]** |
| 512.800.64, build 0603ba43d2 (22 June 2026) | One UI 9 on the Fold 7 (FauxVkDB report 2484), S25 and S25 Ultra | Vulkan 1.3.284, conformance 1.3.8.0, 171 extensions **[report]** |
| f61dec9117 (26 March 2026) | Android 16 firmware on the S25 family | 165 extensions **[report]** |
| 512.800.72 | AYN Odin 3 (Android 15) | Vulkan 1.3.284 **[report]** |
| 891.14 (`0x8037b00e`, built 12 October 2026) | Loaded as a custom driver on Adreno 830 handhelds and phones | Vulkan 1.3.351, 189 extensions, still no mesh shaders on the 830 **[report]** |
| 842.x (for example `0x8034a02c`) | Adreno 840 phones | Vulkan 1.4.295–1.4.304; the only drivers seen with `VK_QCOM_queue_perf_hint` **[report]** |

All of this is from the repository's earlier driver research ([notes](../fps/notes/ocarina-adreno830-driver-mesh.md), [W12](../12-fold7-heat-fix/evidence/W12-firmware-and-driver-state-of-the-sm-f966u1.md)). What the One UI 9 driver offers and lacks is listed in [file 08](08-android-and-adreno.md).

Qualcomm promised GPU driver updates through the Play Store back in 2019, starting with the Snapdragon 865 **[doc]**. No such update for the Adreno 830 was found in the repository's searches; Samsung delivers drivers inside firmware updates **[report]**.

**Arm, Samsung, Imagination.** Arm and Samsung were among the 1.4-conformant development drivers of December 2024 **[vendor]**; Arm drivers keep appearing on the conformant-products list (for example December 2025) **[doc]**. Samsung's Xclipse GPUs are supported by its new Sokatoa profiler ([file 09](09-performance-playbook.md)) **[vendor]**.

## 5. How to tell which driver an app is really using

This matters on Android, where a custom driver can silently fall back to the system one (the repository has a case: the app showed a custom Qualcomm driver while the device reported the system build) **[report]**. Rules of thumb **[doc]**:

- `VkPhysicalDeviceDriverProperties::driverID` tells Turnip (`VK_DRIVER_ID_MESA_TURNIP`) from Qualcomm's driver (`VK_DRIVER_ID_QUALCOMM_PROPRIETARY`); DXVK uses exactly this to switch on its tiler mode ([file 07](07-translation-layers.md)).
- `driverVersion` packs Qualcomm's version as 10 bits major, 10 bits minor and 12 bits patch, so `0x80320027` is 512.800.39 (the packing checked against known pairs in the repository's notes) **[inferred]**.
- `apiVersion` gives the core version and header revision ([file 01](01-vulkan-in-december-2026.md), section 1).
