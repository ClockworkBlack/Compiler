# Vulkan 07: translation layers on Vulkan (DXVK, vkd3d-proton, Proton on Arm, Zink, ANGLE)

> *Corrected 3 Dec 2026:* 6 statements below were overturned by later work; each is marked where it stands.

> Compiled on 2 December 2026 from release notes, project READMEs and wikis, the DXVK source code (main branch at 736e80b, 2 December 2026, and the v3.0 tag), press reports on the Steam Frame, and the DirectX 12 probe run on the owner's phone. Labels as in [README](README.md#labels). Sources: [sources.md](sources.md).

## The short version

- **DXVK 3.x is a different DXVK.** 3.0 (25 June 2026) moved every shader model to the new `dxbc-spirv` compiler, uses descriptor heaps where it can, and needs many Vulkan 1.4 features. 3.2 (26 November 2026) added present-timing pacing **[doc]**.
- **DXVK's own code checks for Vulkan 1.3, not 1.4.** The wiki tells users to have a Vulkan 1.4 driver, but the source rejects a device only if it is below 1.3 or lacks a specific list of features (maintenance5, maintenance6, load/store-op-none, robustness2 with null descriptors, depth-clip enable, BC textures and others). A 1.3 driver that has those passes **[doc]**. This answers part of an open question in the repository ([section 2](#2-dxvk-3x-what-the-code-actually-requires)).
- **vkd3d-proton 3.1 (28 October 2026) lists Valve's Steam Frame as a supported platform,** with fixes for Qualcomm GPUs, Arm64 builds and workarounds for games that assume 32-wide waves **[doc]**. Valve is now paying for Proton to run well on Adreno.
- **Proton went Arm64 in 2026:** Proton 11 betas (April–May) ship Arm64 builds with FEX for x86 code; the Steam Frame runs Proton, FEX, Turnip and Zink **[doc]**.
- **OpenGL is becoming a layer on Vulkan everywhere:** ANGLE on Android (required for most apps on newer devices from Android 17) and Zink on the Steam Frame **[doc]**.
- **On the owner's phone,** GameNative runs DXVK or vkd3d-proton over Turnip or Qualcomm's driver through its own "Wrapper" layer, whose settings are visible in the D3D12 probe output: Vulkan version 1.3.284, BC texture emulation, and Turnip with `nolrz` **[F7]**. That last flag switches off a hidden-surface feature and deserves an A/B test ([section 7](#7-gamenatives-wrapper-as-seen-on-the-owners-phone)).

## 1. DXVK 3.x, release by release

| Version | Date | What changed |
|---|---|---|
| 3.0 | 25 Jun 2026 | `dxbc-spirv` for all shader models (fixes games relying on undefined behaviour or broken compiler output; more compact SPIR-V, about 1 GiB less memory in some games; translation fully on worker threads; an on-disk cache of DXVK's intermediate shaders, since compiles got slower); D3D9 shader models 1–3 rewritten; descriptor heaps by default where supported (NVIDIA needs 595.84+), descriptor-buffer path deprecated; D3D9 fixed function as background-compiled ubershaders; D3D9 upload changes; `DXVK_FRAME_RATE` removed (use `dxvk.maxFrameRate`); shared resources on upstream Wine; less GPU synchronization, especially with unified image layouts; more use of the async transfer queue **[doc]** |
| 3.0.1 | 5 Jul 2026 | Secondary command buffers disabled on desktop GPUs, because their "main benefits are only seen on tiling GPUs"; descriptor buffers forced on for older Intel GPUs to dodge an ANV hang **[doc]** |
| 3.0.2 | 17 Jul 2026 | `DXVK_DEBUG=hang` to locate GPU hangs and device-lost errors **[doc]** |
| 3.1 | 28 Aug 2026 | DXGI incremental presentation via `VK_KHR_incremental_present`; render areas shrunk more aggressively to the region actually drawn on tiling GPUs; D3D11 render targets on buffers; an out-of-memory workaround for NVIDIA with descriptor heaps **[doc]** |
| 3.1.1 | 15 Sep 2026 | Fixes **[doc]** |
| 3.2 | 26 Nov 2026 | `VK_EXT_present_timing` pacing (needs VSync, plus Gamescope's WSI layer or Wayland); Reflex rewrite; better VRAM eviction; descriptor heaps disabled on AMD's Windows driver **[doc]** |

DXVK's own position: **"We do not provide first-party support for Android or mobile graphics drivers."** **[doc]** Everything on the phone is community-supported.

## 2. DXVK 3.x: what the code actually requires

**What the wiki says** (Driver support page) **[doc]**: a Vulkan 1.4 driver and Wine 10.1+; the required extensions `VK_EXT_depth_clip_enable`, `VK_KHR_maintenance5`, `VK_KHR_maintenance6`, `VK_KHR_load_store_op_none`, `VK_EXT_robustness2` and `VK_EXT_transform_feedback`; at least 256 bytes of push constants; descriptor indexing; 8-, 16- and 64-bit integers; scalar block layout. Optional: maintenance8–11, present wait, unified image layouts, descriptor heaps, graphics pipeline libraries (only with the independent-interpolation feature), swapchain maintenance1, memory budget, shader-module identifiers, extended dynamic state 3, attachment feedback-loop layouts.

**What the code does** (`src/dxvk/dxvk_instance.h` and `dxvk_device_info.cpp`, the same in the v3.0 tag and in main on 2 December 2026) **[doc]**:

- `DxvkVulkanApiVersion` is `VK_API_VERSION_1_3`. A device is rejected if its `apiVersion` is lower than that, if it has no graphics queue, if any feature marked "required" is missing, or (without descriptor heaps) if it has less than 256 bytes of push data. The reason goes to DXVK's log as an info line beginning `Skipping:` (in `dxvk_device_filter.cpp`).
- **Required core features:** depth-bias clamp, depth clamp, dual-source blend, non-solid fill, fragment stores and atomics, 32-bit draw indices, geometry shaders, cube arrays, independent blend, multi-draw indirect, multiple viewports, precise occlusion queries, robust buffer access, sample-rate shading, anisotropy, clip and cull distances, extended gathers, 16- and 64-bit integers, dynamic indexing of sampled-image arrays, **BC texture compression**.
- **Required Vulkan 1.1–1.3 features:** draw parameters, 16- and 8-bit storage, buffer device addresses, descriptor indexing with update-after-bind for sampled images, partially bound and update-unused-while-pending bindings, runtime arrays, host query reset, mirror-clamp sampling, scalar layout, 8-bit integers, timeline semaphores, standard uniform layout, the memory model, inline uniform blocks, full compute subgroups, dynamic rendering, maintenance4, demote-to-helper, zero-initialised workgroup memory, subgroup-size control, synchronization2.
- **Required extensions:** depth-clip enable, robustness2 (`robustBufferAccess2` and `nullDescriptor`), load/store-op-none, maintenance5, maintenance6, swapchain.
- **Transform feedback is optional in the code**, although the wiki lists it as required.

So the "Vulkan 1.4" requirement is really "the Vulkan 1.4 features DXVK uses, on at least a 1.3 driver" **[inferred]**.

**Against the Adreno 830 drivers** **[inferred]** (working shown):

- **Qualcomm's One UI 9 driver (512.800.64)** reports 1.3.284, so it passes the version check. Its extension list has maintenance5, maintenance6, both load/store-op-none extensions, `VK_EXT_robustness2`, depth-clip enable, transform feedback and the swapchain **[doc]**; FauxVkDB reports BC compression and the push-constant limit as passing **[doc]**. `nullDescriptor` is marked untested there **[doc]**, and many required core features are simply untested, so this is "likely", not proven.
- **The owner's Android 16 driver (512.800.39)** is older and its list was not read **[lead]**.
- **Under GameNative's Wrapper** the reported version is set by `WRAPPER_VK_VERSION=1.3.284` **[F7]**, which also passes the check; whether the wrapper passes every required feature through is not known **[lead]**.
- **Turnip** builds report Vulkan 1.4 and implement these features on Adreno 6xx/7xx **[doc]**; Adreno 8xx coverage depends on the build **[inferred]**.

**Tiler mode.** DXVK switches on a "tiler" path for Turnip, Qualcomm's driver, Honeykrisp, MoltenVK, panvk, Arm's driver, v3dv, Broadcom, both Imagination drivers and KosmicKrisp: it then prefers render-pass load/store operations and cached host memory. The code's own comment notes that most of these drivers probably cannot run DXVK anyway. `dxvk.tilerMode` overrides the choice **[doc]**.

**Compute mip generation** is enabled only on RADV with 32-wide subgroups **[doc]**.

## 3. vkd3d-proton 3.x

**Hard requirements** (README) **[doc]**: Vulkan 1.3; descriptor indexing with at least 1,000,000 update-after-bind descriptors for every type except uniform buffers; mirror-clamp sampling; draw parameters; `VK_EXT_robustness2`; `VK_KHR_push_descriptor`. Should have: `VK_EXT_image_view_min_lod`. Highly recommended: mutable descriptor types and descriptor buffers. RADV 26.1+ and NVIDIA 595+ recommended.

| Version | Date | Highlights |
|---|---|---|
| 3.0 | 17 Nov 2025 | Shared DXBC front end with DXVK (Red Dead Redemption 2 works in D3D12 mode); FSR 4 via cooperative matrices and FP8 (RDNA4 only in official builds); experimental D3D12 **work graphs** emulated with ordinary compute (sometimes faster than native drivers); experimental opacity micromaps; anti-lag; unified image layouts for copy batching; **push descriptors instead of buffer device addresses on Qualcomm GPUs, for speed**; render-pass barriers fixed for tiled GPUs (Turnip bugs) **[doc]** |
| 3.0a, 3.0b | Nov–Dec 2025 | Fixes in the unified-layout path **[doc]** |
| 3.0.1 | 6 May 2026 | Last release before descriptor heaps; **`VK_EXT_present_timing` for smooth pacing when a game presents with SyncInterval above 1**; experimental D3D12 view instancing; new AMD matrix ops for FSR 4 ray reconstruction and denoising; NVAPI and AGS shader intrinsics **[doc]** |
| 3.1 | 28 Oct 2026 | **Descriptor heaps** (opt-in, `VKD3D_CONFIG=descriptor_heap`; default "imminently" on main); `KHR_opacity_micromap` and DXR 1.2; **Shader Model 6.9** (SER and long vectors; NVIDIA only so far); NVAPI intrinsics; Agility SDK 619 features; view instancing on by default; **Steam Frame supported: Qualcomm fixes, Arm64 builds**; **workarounds for Qualcomm and AMD GCN in games that assume Wave32**; UE5 and RE Engine detection for Mesa driver workarounds **[doc]** |
| 3.2 | upcoming | "A ton of important changes" **[doc]** |

**D3D12 feature levels in Vulkan terms** **[doc]** (from FauxVkDB's check of the One UI 9 driver against vkd3d-proton):

| D3D12 level | Needs (Vulkan side) | Adreno 830, Qualcomm 512.800.64 |
|---|---|---|
| 12_0 | The baseline set | Yes **[doc]**; the owner's probe confirms 12_0 is real on the phone (through Turnip and the Wrapper) **[F7]**. *Corrected 3 Dec 2026 ([the Adreno 830 report](../adreno-830/README.md), section 3.1; [its check of the stock driver](../adreno-830/notes/verification/stock-driver.verify.md), rows stock-driver-42 and -46):* for Qualcomm's driver most likely no. FauxVkDB's own verdict for that build is "maybe", with sparse aliasing, resource residency and min-LOD not advertised, and the phone's 512.800.39 has no sparse aliasing ("aliased 0", its 1 Dec log **[F7]**), so vkd3d-proton stops at 11_1 **[inferred]**. 12_0 is measured only on Turnip Gen8 V30 |
| 12_1 | Rasterizer-ordered views (`VK_EXT_fragment_shader_interlock`) and conservative rasterization | No: interlock not advertised **[doc]** |
| 12_2 ("Ultimate") | Ray-tracing pipelines, mesh shaders, sparse 3D images and more | No: `VK_KHR_ray_tracing_pipeline`, `VK_EXT_mesh_shader` and `sparseResidencyImage3D` missing **[doc]** |

GTA V Enhanced asks for 12_0 ([ENHANCED.md](../../kit/wine/ENHANCED.md)), which the phone has **[F7]**. *Corrected 3 Dec 2026 ([the Adreno 830 report](../adreno-830/README.md), section 4.1):* on Turnip Gen8 V30 behind GameNative's Wrapper; with the phone's own Qualcomm driver it would most likely stop at 11_1 **[inferred]**.

## 4. Proton on Arm, and the Steam Frame

- **Proton 11.0 Beta 1** (16 April 2026) added "ARM64 Builds" with FEX-2604; **Beta 3** (13 May) moved to FEX-2605 with 32- and 64-bit speed-ups and Snapdragon X2 Elite work **[doc]**.
- With a proper Arm environment, FEX translates only the game's CPU code and forwards Vulkan and OpenGL calls to native libraries **[doc]**.
- **The Steam Frame:** a standalone VR headset on a Snapdragon 8 Gen 3 (Adreno 750) with 16 GB, running an Arch-based SteamOS **[doc]**. Its stack is Proton plus FEX for Windows games, Lepton for Android games, Turnip for Vulkan and Zink for OpenGL **[doc]**. Valve delayed it because of the 2026 memory shortage and said it would ship "later this year" **[doc]**; whether it has shipped by December was not checked **[lead]**.
- Why it matters here: the same chip family, the same open driver and the same translation layers as the Fold 7's path, now funded by Valve. Fixes for Adreno in DXVK, vkd3d-proton, FEX and Turnip will keep coming from that work **[inferred]**.

## 5. OpenGL on Vulkan

- **ANGLE** implements OpenGL ES 3.2 on Vulkan and is already the GL driver on some phones. Google's plan: Android 16 requires newer devices to use it for some apps, Android 17 for most. Android 17 also lets an app ask for ANGLE in its manifest (`com.android.graphics.driver.prefer_angle`) **[doc]**.
- **Zink** implements desktop OpenGL on Vulkan; it is the Steam Frame's only GL driver and the GL path in GameNative's Wine containers (the probe shows `GALLIUM_DRIVER=zink`) **[doc]** **[F7]**.
- `VK_EXT_primitive_restart_index` (April 2026) exists partly to make GL layers like these exact without index-buffer rewrites **[doc]**.

## 6. Apple and Windows layers (for completeness)

- **KosmicKrisp** is now the recommended Vulkan on Apple-silicon Macs with macOS 26+; MoltenVK stays for older systems and iOS **[doc]**.
- **Dozen** (Vulkan on D3D12, Microsoft) never needed the portability extensions **[doc]**.

## 7. GameNative's Wrapper, as seen on the owner's phone

The D3D12 probe (2 December 2026) printed the container's graphics environment **[F7]**:

| Variable | Value | What it most likely does |
|---|---|---|
| `WRAPPER_VK_VERSION` | 1.3.284 | The Vulkan version the wrapper reports to DXVK or vkd3d-proton **[inferred]** |
| `WRAPPER_EMULATE_BCN` | 3 | Emulates BC texture formats; the number is a mode **[inferred]** |
| `WRAPPER_USE_BCN_CACHE`, `WRAPPER_BCN_GPU` | 1, 0 | Caches decoded BC textures; decodes on the CPU rather than the GPU **[inferred]** |
| `WRAPPER_ASTC_BLOCK` | 8x8 | Block size when textures are re-encoded to ASTC **[inferred]** |
| `WRAPPER_DISABLE_PRESENT_WAIT` | 0 | Present wait left on **[inferred]** |
| `TU_DEBUG` | noconform,nolrz | Turnip: do not refuse when not conformant; **switch off LRZ** **[doc]**. *Corrected 3 Dec 2026 ([the Adreno 830 report](../adreno-830/README.md), sections 3.4 and 3.5):* `noconform` is not an upstream Mesa name; in Turnip Gen8 it only lets multiview count as supported on GPUs without hardware multiview. GameNative appends `nolrz` itself for every driver name containing "gen8" |
| `GALLIUM_DRIVER`, `ZINK_DESCRIPTORS`, `ZINK_DEBUG`, `mesa_glthread` | zink, lazy, compact, true | OpenGL through Zink with its lazy descriptor mode and threaded GL **[doc]** |
| `VKD3D_FEATURE_LEVEL`, `VKD3D_SHADER_MODEL` | 12_0, 6_0 | Cap what vkd3d-proton reports (the probe showed the hardware itself reaches shader model 6.6) **[F7]**. *Corrected 3 Dec 2026 ([the Adreno 830 report](../adreno-830/README.md), sections 3.1 and 4.1):* that is Turnip Gen8 V30's reading; with the phone's own Qualcomm driver vkd3d-proton would most likely give shader model 6.0 **[inferred]** |

The "most likely does" column is read from the names and from GameNative and Winlator conventions, not from the wrapper's source **[inferred]**.

**LRZ is worth a test.** LRZ ("low-resolution Z") is Adreno's coarse depth buffer, built during binning, that rejects hidden geometry before full-resolution rasterization **[doc]**. Switching it off costs GPU time in scenes with heavy overdraw **[inferred]**. Builders used `nolrz` and `sysmem` to work around A830 rendering faults in 2025–2026 Turnip builds, and Mesa 26.1 re-enabled LRZ for gen8 upstream (repository notes) **[doc]**. So: on a Turnip build from after Mesa 26.1, run the same GTA V Enhanced scene with and without `nolrz` in `TU_DEBUG`, from a cool start, and keep it off only if the picture breaks **[inferred]**. *Corrected 3 Dec 2026 ([the Adreno 830 report](../adreno-830/README.md), sections 3.2, 3.4 and 9.3, test 14):* GameNative appends `nolrz` after the container's own variables for every driver name containing "gen8" (V30 and V38), so taking it out there changes nothing; the pair runs on Turnip T30 or Rutabaga-26.10.10. V30's own source already has LRZ on. This is a single A/B with the project's usual rules (cool start, `f7 bench` late-frame verdict), not a recommendation to change the default yet.

## 8. What it means for the Fold 7

1. **DXVK 3.x is testable under the Wrapper with "Vulkan Version" 1.3.** The version check passes; the feature list decides. The repository's DXVK A/B (2.4.1-gplasync against 2.7.1 and 3.1.1, [FPS notes](../fps/notes/gtav-translation-stack.md)) can include 3.2, which is DXVK's own newest release **[inferred]**.
2. **No descriptor heaps on the phone,** so DXVK and vkd3d-proton use their older binding paths ([file 03](03-descriptor-heaps.md)).
3. **vkd3d-proton 3.1 is the right floor for DX12** (Qualcomm fixes, Wave32 workarounds); it is already what [ENHANCED.md](../../kit/wine/ENHANCED.md) uses **[doc]**.
4. **DX12 ceiling is 12_0** on this hardware through vkd3d-proton (no interlock, no ray-tracing pipelines, no mesh shaders on Qualcomm's driver) **[doc]**. *Corrected 3 Dec 2026 ([the Adreno 830 report](../adreno-830/README.md), sections 3.1 and 4.1):* 12_0 is the ceiling on Turnip Gen8 V30, where it was measured; on Qualcomm's own driver the ceiling is most likely 11_1, because it has no sparse aliasing **[inferred]**.
5. **Watch Valve's Arm work:** Proton Arm64 builds, FEX releases and Turnip fixes driven by the Steam Frame are upstream improvements GameNative can pick up without anyone building new layers, which fits the project's "do not build a new Wine, Proton or translator" decision ([STATE.md](../STATE.md)).
