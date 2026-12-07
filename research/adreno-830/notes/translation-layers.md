# GameNative's graphics translation on the Adreno 830: DXVK, vkd3d-proton, Zink and the Vulkan wrapper

Research notes, 3 December 2026, for the Adreno 830 report in `research/adreno-830/`. Scope: how GameNative's Windows graphics stack (DXVK for DirectX 9–11, vkd3d-proton for DirectX 12, Zink for OpenGL, and GameNative's Vulkan "Wrapper") meets the Galaxy Z Fold 7's Adreno 830, with Qualcomm's own driver (512.800.x) behind the wrapper and with Turnip Gen8 builds, and what that means for GTA V Legacy (DirectX 11) and Enhanced (DirectX 12).

How to read this:

- Every statement was read in a source opened on 3 December 2026, or measured in the repository's own DirectX 12 probe of 2 December 2026. Nothing is from memory.
- Source code was read at the head of each project's main branch on 3 December 2026. A build the phone runs (Turnip Gen8 V30 of May 2026, GameNative's wrapper packages of 27 November 2026) can differ from that code. Where it matters, this is said. *Corrected 3 Dec 2026 (GameNative's `app/src/main/assets/graphics_driver_download.json` at `14c5905`, `c1dc119` and `f674209`, lines 100–129, read 3 Dec 2026; [Adreno 830 report](../README.md), section 3.4):* the phone's official v1.4.1 downloads the undated `wrapper.tzst` for **Wrapper**, with `extra_libs-20261120.tzst`; the archives dated 27 November are those of `c1dc119` (the F7 build's base) and the 1.4.2 prerelease [doc].
- Grades and the repository's labels:

  | Grade | Label |
  |---|---|
  | measured-fold7 (the owner's phone only) | [F7] |
  | measured-fold7-other (another Fold 7, named) | [F7-other] |
  | measured-same-soc (device named, not a Fold 7) | [8E] |
  | measured-other-device (device named) | [other] |
  | read-in-source-or-docs | [doc] |
  | vendor-statement | [vendor] |
  | community-report | [report] |
  | inferred (working shown) | [inferred] |
  | unverified-lead | [lead] |

- "Qualcomm's driver" means Qualcomm's own Vulkan driver, picked in GameNative as Graphics Driver Version **System**. The Fold 7 runs 512.800.39 (`0x80320027`, STATE.md). No capability dump of that exact build was available, so its column uses dumps from other Snapdragon 8 Elite phones: 512.800.40, a build of 22 July 2025, and 512.800.72 of 12 February 2026. They are graded [8E].

## Summary

1. **For GTA V Enhanced, use the setup the probe passed.**
   - Graphics Driver **Wrapper**, Graphics Driver Version **Turnip Gen8 V30**, DX Wrapper **VKD3D**, VKD3D Version **3.1**.
   - Set VKD3D Feature Level to **12_0**, not GameNative's default **12_1**.
   - Why: on Turnip, vkd3d-proton reaches 12_0 by itself [F7]. It cannot reach 12_1, because 12_1 needs rasterizer-ordered views, and Turnip Gen8 has no fragment-shader interlock [doc]. A 12_1 setting would make vkd3d-proton *claim* those views, which the GPU lacks [doc].
   - Claims 01–05.
2. **Most "create at feature level … ok" lines in the probe are not tests.**
   - vkd3d-proton keeps one Direct3D 12 device per process. While one exists, a new request returns it with "ok" ("Returned existing singleton device"), without checking the level [doc].
   - The probe keeps its first device open while it asks for the higher levels. So the "12_1: ok" and "12_2: ok" lines say nothing [inferred].
   - The real answer is the line "highest feature level: 12_0".
   - The second pass of the probe (overrides removed) did build a new device: its shader model changed from 6.0 to 6.6 [F7]. So "12_0 is real" stands.
   - Claim 02.
3. **Qualcomm's own driver would not reach 12_0 by itself** [inferred from [8E] dumps and vkd3d-proton's rules].
   - Its sparse memory lacks `sparseResidencyAliased`, which vkd3d-proton's first tiled-resources rule needs. That means no tiled resources, so the level stops at 11_1.
   - Its shader model would stop at 6.0: `shaderDenormPreserveFloat32` is 0, and on Qualcomm's driver the wrapper also blanks the float-control properties.
   - It would also give wave size 64 only, and no "unified memory".
   - For Enhanced, Turnip Gen8 is the only driver family that passes on its own. GameNative's own tip says the same: "Use Turnip drivers to play DirectX 12 games" [vendor].
   - Claims 13–17.
4. **The shader-model lever for Enhanced.**
   - GameNative puts `VKD3D_SHADER_MODEL=6_0` in every container [doc]. On Turnip the GPU reaches 6.6 without it [F7].
   - If Enhanced stops with a shader or DirectX 12 error, delete that line under Environment Variables first [inferred, untested]. Which shader model Enhanced needs is not known (open question 3). *Corrected 3 Dec 2026 (GameNative v1.4.1 `14c5905`, `ContainerConfigDialog.kt` line 1423 and `EnvironmentTab.kt` lines 50–96, read 3 Dec 2026):* the line is in the game's menu › **Edit container** › **Environment**; the tab has no Environment Variables heading.
5. **No ray tracing and no mesh shaders on either driver.**
   - vkd3d-proton needs `VK_KHR_ray_tracing_pipeline` for DXR and `VK_EXT_mesh_shader` for mesh shaders. Neither Turnip Gen8 [doc] nor Qualcomm's driver [8E] has them, so the probe's "ray tracing tier 0.0, mesh shader tier 0" is final for now [F7].
   - Enhanced's ray-traced options will not be offered or will fail [inferred].
   - Claim 10.
6. **Leave BCn emulation alone: on the Fold 7 it is off.**
   - In automatic mode (GameNative's default), the wrapper turns BCn texture emulation off for Turnip always, and for Qualcomm's driver from 512.530 when it has native BC [doc].
   - So **BCn Emulation**, **BCn Emulation Type**, **BCn Emulation Cache**, **Transcoder** and **Quality** cost nothing and do nothing here.
   - **Transcoder** sets `WRAPPER_BCN_GPU`, which the current GameNative wrapper source does not read at all [doc].
   - Claims 40–43.
7. **GameNative forces `nolrz` on every Turnip whose name contains "gen8".**
   - LRZ is Turnip's early depth test, which skips hidden pixels [doc].
   - GameNative appends `nolrz` to `TU_DEBUG` after it merges the Environment Variables, so you cannot take it out there [doc]. The probe shows `TU_DEBUG=noconform,nolrz` [F7].
   - To try LRZ on, pick a Turnip without "gen8" in its name, such as GameNative's "Turnip v27.0.0-R1" [inferred, untested]. Nobody has measured what `nolrz` costs on an Adreno 830 (open question 5). *Corrected 3 Dec 2026 (chain L12.10, D12.72, O12.2, D17.44):* the LRZ arm is the driver A/B's Banners-AIO of 24 Nov 2026 or later (arm B2 of chain O12.2) or R3. R1 is the release's A6xx/A7xx package by its own `meta.json` ([custom-drivers check](verification/custom-drivers.verify.md), cross-note 1), so V30 against R1 compares two builds, not LRZ on and off. GameNative adds `nolrz` only to driver names with "gen8", and the AIO's and R3's names lack it, so they run with LRZ on; they also have Mesa's 4 Nov A8XX LRZ fix, which T30 and Rutabaga, by date, most likely lack, as V30 and V38 do [inferred]. A fair A/B sets `nolrz` the same on both arms: `nolrz` is one of the names in GameNative's `TU_DEBUG` list (**Edit container** › **Environment**, tick it in the `TU_DEBUG` line).
   - Claims 32–33.
8. **For GTA V Legacy, stay on GameNative's 8 Elite default.**
   - That default is DXVK 2.4.1-gplasync with async and the async cache on, behind Wrapper + Turnip Gen8 V30 [doc].
   - Turnip has the graphics pipeline library (GPL) that DXVK uses against shader stutter. Qualcomm's driver has no GPL in any of three dumps, so DXVK on it compiles whole pipelines at first draw [inferred].
   - DXVK 3.x would start on both drivers: its code gate is Vulkan 1.3, and both drivers expose every hard requirement checked [doc, [8E]]. But it has never run on this phone, and its new compiler "is not expected to improve overall performance" [doc].
   - Claims 19–28.
9. **The DXVK frame-rate field is dead in current GameNative.** *Corrected 3 Dec 2026 (GameNative v1.4.1 `14c5905`: `DXVKHelper.java` lines 11 and 40–42, `XServerScreen.kt` lines 4713–4717, read 3 Dec 2026; chain D17.42, L14.13, C14.5):* there is no such field: GameNative's `framerate` key defaults to 0 and no screen sets it, and `DXVK_FRAME_RATE` and `VKD3D_FRAME_RATE` are removed after the container's own variables are merged in. No DXVK version is capped that way; cap with GameNative's FPS limiter, with `DXVK_CONFIG=dxgi.maxFrameRate=30` as the fallback.
   - GameNative removes `DXVK_FRAME_RATE` and `VKD3D_FRAME_RATE` just before launch, even if you typed them yourself [doc]. DXVK 3.0 had dropped `DXVK_FRAME_RATE` anyway [doc].
   - Use GameNative's FPS limiter (30, per STATE.md).
   - Claim 31.
10. **The probe's memory numbers are Turnip's arithmetic, not the GPU's.**
    - 11,327 MB of "video memory" is 3/4 of 15,102 MB of RAM (Turnip's rule for phones above 4 GB).
    - The 4,805 MB budget is about 90% of the 5,334 MB that was free [inferred from [doc] and [F7]].
    - Enhanced's 4,096 MB minimum is met on paper. Free RAM is the real limit.
    - Claim 11.
11. **Newest versions as of 3 December 2026** [doc]:
    - DXVK 3.2 (26 November 2026);
    - vkd3d-proton 3.1 (28 October 2026), which adds "various fixes catering to QCOM hardware" and Wave32 workarounds for QCOM;
    - GameNative v1.4.1 (25 November 2026) and v1.4.2-prerelease (2 December 2026).
    - vkd3d-proton 3.0 (November 2025) fixed "misc rendering bugs reported on e.g. Turnip" on tiled GPUs. GameNative's 8 Elite default is still vkd3d-proton 2.14.1, older than that fix, so keep **VKD3D Version 3.1** for Enhanced [inferred].
    - Claims 18, 23, 45, 51.
12. **The wrapper's version reporting.**
    - GameNative's **Vulkan Version** (default 1.3) plus a patch number becomes `WRAPPER_VK_VERSION=1.3.284` [F7]. The wrapper writes that over the driver's own version [doc], so Turnip's newer version is hidden. That is enough for DXVK 3.x and vkd3d-proton, which both gate on 1.3 [doc].
    - The probe's adapter name "Adreno (TM) 830 ()" is Turnip Gen8's own naming. The GameNative wrapper source at HEAD would show "Wrapper(…)". So the "Wrapper" package the phone ran is probably not that exact source [inferred], and the WRAPPER_* table below may not match it line for line (open question 2).
    - Claims 12, 37.
13. **Shader caches, by layer** [doc]:
    - DXVK 2.4.1: GameNative sets `DXVK_STATE_CACHE_PATH`, and the gplasync cache is on.
    - DXVK 3.x: no state cache; its own shader cache (`DXVK_SHADER_CACHE_PATH`) is not set by GameNative.
    - vkd3d-proton: writes `vkd3d-proton.cache` in the game's working directory.
    - Turnip: uses Mesa's disk cache, which GameNative caps at 512 MB (Mesa's default is 1 GB).
    - Qualcomm's own pipeline cache: no source found.
    - Claims 47–48.
14. **OpenGL is always Zink in GameNative's Bionic containers.**
    - The defaults `ZINK_DESCRIPTORS=lazy`, `ZINK_DEBUG=compact` (at most 4 descriptor sets) and `mesa_glthread=true` are GameNative's [doc].
    - VirGL exists only in the Glibc variant. No freedreno OpenGL-over-KGSL path was found [doc].
    - No measurement of Zink on Turnip against Zink on Qualcomm's driver was found. GTA V does not use OpenGL.
    - Claims 49–50.

## Claims

| id | statement | value | grade | source | source date | device and conditions |
|---|---|---|---|---|---|---|
| translation-layers-01 | The probe, both passes: "highest feature level: 12_0". With GameNative's overrides: "shader model 6.0". With `VKD3D_FEATURE_LEVEL` and `VKD3D_SHADER_MODEL` removed: "shader model 6.6". Both: "tiled resources tier 2, resource binding tier 3, resource heap tier 2, typed UAV loads yes", "rasterizer-ordered views no, conservative rasterization tier 2", "wave ops yes (lanes 64-128)", "ray tracing tier 0.0, mesh shader tier 0, sampler feedback tier 90, variable shading tier 2, render passes tier 0", "unified memory yes, tile-based no", "tiled texture: ok". | FL 12_0 native; SM 6.6 native, 6.0 as set | measured-fold7 | [probe] | 2026-12-02 | Fold 7, Wine 7014, VKD3D 3.1, Graphics Driver Wrapper, Turnip Gen8 V30 (versions from ENHANCED.md step 2; "The VKD3D version and driver version are not written in the file") |
| translation-layers-02 | vkd3d-proton keeps a single device. When one exists it logs "Returned existing singleton device" and returns S_OK before any level check. Only a new device runs `if (!d3d12_device_supports_feature_level(object, create_info->minimum_feature_level))`, which gives E_INVALIDARG, with the rule `feature_level <= max_feature_level`. The probe's `probe_device` creates 11_0 … 12_2 in order, keeps the first device and releases the rest, then releases the first at the end of the pass (line 623). Its later "create at …: ok" lines are therefore the shared device. The second pass makes a fresh device, which its changed shader model proves. | Only the first create line per pass is a test | read-in-source-or-docs; inferred for the probe | [vkd3d-device]; [probe-src]; [probe] | read 2026-12-03 | Any GPU |
| translation-layers-03 | vkd3d-proton's level rules (`d3d12_device_caps_init_feature_level`): 11_1 needs OutputMergerLogicOp, vertexPipelineStoresAndAtomics and at least 64 storage buffers and images per stage. 12_0 needs tiled resources tier ≥ 2, binding tier ≥ 2 and TypedUAVLoadAdditionalFormats. 12_1 adds ROVs and conservative rasterization ≥ tier 1. 12_2 needs SM ≥ 6.5, ray tracing 1.1, mesh tier 1, sampler feedback ≥ 0.9, VRS tier 2, tiled tier 3, conservative raster tier 3, binding tier 3, wave ops, int64, depth bounds, copy-queue timestamps, cast formats and VP/RT index without a geometry shader. | 12_0 = tiled 2 + binding 2 + typed UAV | read-in-source-or-docs | [vkd3d-device] | read 2026-12-03 | — |
| translation-layers-04 | ROVs need fragmentShaderPixelInterlock and fragmentShaderSampleInterlock [vkd3d-device]. Turnip Gen8's feature table has no fragment-shader interlock [tu8]. The probe says "rasterizer-ordered views no". So 12_1 is out of reach on Turnip. | 12_1 not native | inferred | [vkd3d-device]; [tu8]; [probe] | 2026-12-03 | Turnip Gen8 HEAD; V30 build on the Fold 7 |
| translation-layers-05 | `VKD3D_FEATURE_LEVEL` override: at 12_0 or higher, vkd3d-proton raises tiled ≥ 2, binding ≥ 2, SM ≥ 6.0 and typed UAV loads. At 12_1 or higher it sets ROVs TRUE and conservative rasterization ≥ 1. At 12_2 it also sets RT 1.1, VRS 1, binding 3, tiled 3, conservative raster 3, SM 6.5, mesh 1 and sampler feedback 1.0. Then `caps->max_feature_level = fl_override;`. GameNative's default is 12_1: `vkd3dLevel=12_1` in DEFAULT_DXWRAPPERCONFIG, and `config.get("vkd3dFeatureLevel", "12_1")` in DXVKHelper. | Default 12_1 claims ROVs Turnip lacks | read-in-source-or-docs | [vkd3d-device]; [GN-Container]; [GN-DXVKHelper] | read 2026-12-03 | — |
| translation-layers-06 | `VKD3D_SHADER_MODEL` sets the shader model exactly, up or down. GameNative's default environment for every container: `"WRAPPER_MAX_IMAGE_COUNT=0 ZINK_DESCRIPTORS=lazy ZINK_DEBUG=compact MESA_SHADER_CACHE_DISABLE=false MESA_SHADER_CACHE_MAX_SIZE=512MB mesa_glthread=true WINEESYNC=1 MESA_VK_WSI_PRESENT_MODE=mailbox TU_DEBUG=noconform VKD3D_SHADER_MODEL=6_0 PULSE_LATENCY_MSEC=144"`. | SM 6.0 by default | read-in-source-or-docs | [vkd3d-device]; [GN-Container] | read 2026-12-03 | — |
| translation-layers-07 | vkd3d-proton's shader-model steps. It starts at 6.0, which needs subgroup basic, vote, arithmetic, ballot, shuffle and quad, scalar or std layout, and shaderInt16. It goes to 6.2 only if denorm independence is not NONE and `shaderDenormFlushToZeroFloat32 && …shaderDenormPreserveFloat32` hold (NVIDIA excepted). There is no separate 6.1 step: 6.0 goes straight to 6.2 (lines 9919–9948). 6.3 and 6.5 follow. 6.6 needs computeDerivativeGroupLinear (or NVIDIA), shaderBufferInt64Atomics, shaderInt8 and a required subgroup size for compute. 6.7 needs shaderMaximalReconvergence and shaderQuadControl. 6.9 needs micromap, maintenance9, long vector and invocation reorder. | — | read-in-source-or-docs | [vkd3d-device] | read 2026-12-03 | — |
| translation-layers-08 | Turnip Gen8 sets `computeDerivativeGroupLinear` true and exposes neither shader maximal reconvergence nor quad control. That matches the probe's 6.6 without overrides. | SM 6.6 | inferred | [tu8]; [probe] | 2026-12-03 | Turnip Gen8 HEAD; Fold 7 V30 |
| translation-layers-09 | The probe's other lines, traced. Tiled tier 2: Turnip has sparse buffers and 2D images and `shaderResourceMinLod = true`, but `sparseResidencyStandard3DBlockShape = false`, and the next tier needs 3D. *Corrected 3 Dec 2026 ([stock-driver check](verification/stock-driver.verify.md), row stock-driver-45; chain D15.2):* v3.1 has no tier-3 step: with 3D sparse images and the 3D block shape it gives tier 4, without them tier 2. Binding tier 3 is hard-coded: `ResourceBindingTier = D3D12_RESOURCE_BINDING_TIER_3`. Conservative raster tier 2: Turnip has `degenerateTrianglesRasterized` true and `fullyCoveredFragmentShaderInputVariable` false. Wave lanes 64–128: Turnip's minimum is the base thread size and its maximum double that. Sampler feedback "90" is `D3D12_SAMPLER_FEEDBACK_TIER_0_9 = 90`, given when shaderInt64 and shaderImageInt64Atomics exist ("Enough for FL 12.2"). Hard-coded too: `RenderPassesTier = D3D12_RENDER_PASS_TIER_0` ("Currently not supported"), `TileBasedRenderer = FALSE` (even on a tiling GPU), `MaxGPUVirtualAddressBitsPerResource = 40; /* XXX */`, and `EnhancedBarriersSupported = TRUE`. "Unified memory yes": vkd3d-proton says UMA only when every non-lazily-allocated memory type is host-visible. | — | read-in-source-or-docs (rules); inferred (match) | [vkd3d-device]; [d3d12-idl]; [tu8]; [probe] | 2026-12-03 | Fold 7 probe, Turnip Gen8 V30 |
| translation-layers-10 | DXR tier 1.0 needs rayTracingPipeline, accelerationStructure and the shader-handle limits; tier 1.1 adds rayQuery and rayTraversalPrimitiveCulling. Mesh tier 1 needs meshShader and taskShader. Turnip Gen8: `accelerationStructure` and `rayQuery` true, no ray-tracing pipeline, no mesh shader. Qualcomm's driver: `VK_KHR_ray_query` and `VK_KHR_acceleration_structure` present, `VK_KHR_ray_tracing_pipeline` and `VK_EXT_mesh_shader` absent in all three dumps. | DXR 0 and mesh 0 on both drivers | read-in-source-or-docs; measured-same-soc; inferred | [vkd3d-device]; [tu8]; [S2Arm]; [pinyon]; [sparkles]; [probe] | 2026-12-03; dumps 2025–2026 | Turnip Gen8; Qualcomm 512.800.x on other 8 Elite phones |
| translation-layers-11 | Turnip's heap: "If the user has 4GiB or less, we use at most half. If they have more than 4GiB, we use 3/4." 3/4 × 15,102 MB = 11,327 MB, the probe's "video memory 11327 MB". Turnip's budget: "report at most 90% of available system memory", `MIN2(heap_size, heap_used + heap_available)`. 0.9 × 5,334 MB free = 4,801 MB, against the probe's 4,805 MB (the two were read at slightly different moments). DXVK's DXGI fills the budget by summing `memoryBudget` over the device-local heaps. | 11,327 MB reported; 4,805 MB budget | inferred | [tu8]; [dxvk-dxgi]; [probe] | 2026-12-03 | Fold 7, Turnip Gen8 V30 |
| translation-layers-12 | Turnip Gen8 names the device `strcpy(devname, pdevice->name); strcat(devname, " (" TUGEN8_DRV_VERSION ")");`. "Adreno (TM) 830 ()" fits that pattern with an empty version string. The GameNative/mesa wrapper at HEAD renames every device: `asprintf(&device_name, "Wrapper(%s)", …)`. The probe shows no "Wrapper(" prefix, so the package that ran is probably not that source. Turnip reports `props->deviceID = pdevice->dev_id.chip_id`. Qualcomm's driver reports deviceID 1141178369 = 0x44050001 and the name "Adreno (TM) 830". The probe shows "device 0x0001", which is not explained. | — | inferred | [tu8]; [wrap-gn]; [S2Arm]; [pinyon]; [sparkles]; [probe] | 2026-12-03 | Fold 7 probe; dumps from other 8 Elite phones |
| translation-layers-13 | Qualcomm 512.800.72 (driver build 3967b80d3b, "Date: 02/12/26"): sparseResidencyAliased 0, sparseResidencyImage3D 0, shaderResourceResidency 0, shaderResourceMinLod 0; residencyStandard2DBlockShape 1, residencyNonResidentStrict 1, residencyAlignedMipSize 0, filterMinmaxSingleComponentFormats 1. Qualcomm 512.800.40: sparseBinding, sparseResidencyBuffer and sparseResidencyImage2D true. The 22 July 2025 build has a queue family with SPARSE_BINDING and a separate sparse-only family. | No aliased sparse residency | measured-same-soc | [S2Arm]; [pinyon]; [sparkles] | builds 2025-07-22 and 2026-02-12 | Snapdragon 8 Elite (SM8750) phones, not the Fold 7; Qualcomm's driver |
| translation-layers-14 | vkd3d-proton's tiled tier is NOT_SUPPORTED unless sparseBinding, sparseResidencyAliased, sparseResidencyBuffer, sparseResidencyImage2D, residencyStandard2DBlockShape and a sparse queue are all present. So on Qualcomm's driver it reports no tiled resources, and the native level is 11_1. The 11_1 rules are met: logicOp 1, vertexPipelineStoresAndAtomics 1, 16,777,216 storage buffers and images per stage. A 12_0 or 12_1 setting would only *claim* the level. This assumes the wrapper passes the sparse features through unchanged. | Native FL 11_1 on Qualcomm's driver | inferred | [vkd3d-device]; [S2Arm] | 2026-12-03 | Qualcomm 512.800.72 behind the wrapper (Fold 7's 512.800.39 not dumped) |
| translation-layers-15 | Qualcomm 512.800.72: denormBehaviorIndependence 1, shaderDenormFlushToZeroFloat32 1, shaderDenormPreserveFloat32 0. On Qualcomm's driver the wrapper also logs "Disabling VK_KHR_shader_float_controls" and sets `denormBehaviorIndependence = VK_SHADER_FLOAT_CONTROLS_INDEPENDENCE_NONE`, flush-to-zero false and preserve false. Either way vkd3d-proton's 6.2 step fails. No compute-shader-derivatives extension is in any dump. | SM 6.0 on Qualcomm's driver | inferred | [S2Arm]; [wrap-gn]; [vkd3d-device] | 2026-12-03 | Qualcomm's driver behind the GameNative wrapper |
| translation-layers-16 | Qualcomm 512.800.72: minSubgroupSize 64, maxSubgroupSize 64, required subgroup size for compute only (stages 32). Subgroup supportedOperations 703: basic, vote, arithmetic, ballot, shuffle, shuffle-relative, quad and rotate. | Wave lanes 64–64 | measured-same-soc | [S2Arm] | 2026-02-12 build | Other 8 Elite phone |
| translation-layers-17 | Qualcomm 512.800.72 memory types have property flags 1, 1, 1, 11, 7, 7, 15, 33 and 17: five device-local types that are not host-visible: three plain (1), a protected one (33) and a lazily allocated one (17). vkd3d-proton's rule then says "unified memory no". | UMA no on Qualcomm's driver | inferred | [S2Arm]; [vkd3d-device] | 2026-12-03 | Other 8 Elite phone |
| translation-layers-18 | Extensions in all three Qualcomm dumps. **Present:** maintenance5, maintenance6, KHR/EXT load_store_op_none, transform_feedback, robustness2, push_descriptor, depth_clip_enable, mutable_descriptor_type, descriptor_buffer, conservative_rasterization, shader_image_atomic_int64, shader_maximal_reconvergence, shader_quad_control, image_view_min_lod, fragment_shading_rate, ray_query, acceleration_structure, shader_stencil_export, shader_module_identifier, EXT_swapchain_maintenance1, custom_border_color, dynamic_rendering_local_read, vertex_attribute_divisor, multi_draw, shader_float_controls2, timeline_semaphore, line_rasterization. **Absent:** graphics_pipeline_library, extended_dynamic_state3, fragment_shader_interlock, fragment_shader_barycentric, mesh_shader, ray_tracing_pipeline, KHR_present_wait, map_memory_placed, compute_shader_derivatives (KHR and NV), memory_budget, KHR_swapchain_maintenance1, unified_image_layouts, attachment_feedback_loop_layout, pageable_device_local_memory, descriptor_heap, non_seamless_cube_map. | — | measured-same-soc | [S2Arm]; [pinyon]; [sparkles] | 2025–2026 builds | Other 8 Elite phones, Qualcomm 512.800.x, Vulkan 1.3.284 |
| translation-layers-19 | DXVK's code gate is `constexpr uint32_t DxvkVulkanApiVersion = VK_API_VERSION_1_3;`; below it the adapter fails with "Device does not support Vulkan 1.3". The wiki asks for more: "A compatible driver should support **Vulkan 1.4**". The 3.0 notes: "Many of the features and extensions added in Vulkan 1.4 are now required." So a reported 1.3.284 passes, as long as the 1.4-era extensions are there. | Gate 1.3 | read-in-source-or-docs | [dxvk-inst]; [dxvk-info]; [dxvk-wiki]; [dxvk-3.0] | master 2026-12-03; 3.0 of 25 Jun 2026 | — |
| translation-layers-20 | DXVK's hard requirements, code and wiki. Required: VK_KHR_maintenance5 and 6, VK_KHR_load_store_op_none, VK_EXT_robustness2 (robustBufferAccess2 and nullDescriptor), VK_EXT_depth_clip_enable; geometryShader, textureCompressionBC, shaderInt64, shaderInt16; Vulkan 1.1 shaderDrawParameters and storageBuffer16BitAccess; Vulkan 1.2 bufferDeviceAddress, descriptorIndexing, storageBuffer8BitAccess, descriptorBindingSampledImageUpdateAfterBind, …UpdateUnusedWhilePending, …PartiallyBound, hostQueryReset, runtimeDescriptorArray, samplerMirrorClampToEdge, scalarBlockLayout, shaderInt8, timelineSemaphore, vulkanMemoryModel; Vulkan 1.3 computeFullSubgroups, dynamicRendering, maintenance4, shaderDemoteToHelperInvocation, shaderZeroInitializeWorkgroupMemory, subgroupSizeControl, synchronization2. Without a descriptor heap, `maxPushConstantsSize` below 256 fails. Wiki: "Drivers **must** expose at least 256 bytes of push constants…". The wiki lists VK_EXT_transform_feedback as required; the code marks it optional. Qualcomm 512.800.72 has every one of these core features at 1; uniformAndStorageBuffer8BitAccess is 0 but not on DXVK's list. | — | read-in-source-or-docs; measured-same-soc | [dxvk-info]; [dxvk-limits]; [dxvk-wiki]; [S2Arm] | 2026-12-03 | — |
| translation-layers-21 | DXVK turns on the descriptor heap only on RADV, NVK, llvmpipe, Intel Mesa and NVIDIA from 595.84 ("Keep this disabled on Turnip for now…"). It uses descriptor buffers only on RADV, NVK and llvmpipe. `if (driverID == VK_DRIVER_ID_QUALCOMM_PROPRIETARY) multiDraw = VK_FALSE`, because "EXT_multi_draw is broken on proprietary qcom on some devices". GPL is optional and "Only used if the driver supports the `graphicsPipelineLibraryIndependentInterpolationDecoration` feature". | — | read-in-source-or-docs | [dxvk-info]; [dxvk-wiki] | 2026-12-03 | — |
| translation-layers-22 | DXVK and phones: "**We do not provide first-party support for Android or mobile graphics drivers.**" The 2026 notes mention tilers twice. 3.0.1: "Disabled secondary command buffer usage on all desktop GPUs… the main benefits are only seen on tiling GPUs anyway." 3.1: "Render areas in render passes are more aggressively optimized to the actual rendered image region on tiling GPUs." The 3.0, 3.0.1, 3.1 and 3.2 pages name no Qualcomm, Turnip or Adreno. | — | read-in-source-or-docs | [dxvk-wiki]; [dxvk-3.0.1]; [dxvk-3.1]; [dxvk-3.0]; [dxvk-3.2] | 2026 | Desktop-focused upstream |
| translation-layers-23 | DXVK 2026 releases. 3.0: page "25 Jun 20:02". 3.0.1: "05 Jul 18:28". 3.0.2: feed 2026-07-23 09:32 UTC. 3.1: "28 Aug 16:23". 3.1.1: feed 2026-09-19. 3.2: "26 Nov 16:01", the newest. The pages show no year; 2026 for 3.0 and 3.0.1 comes from the order. The feed gives 3.0, 3.0.1 and 3.0.2 a shared 23 July "updated" time. | 3.2 newest | read-in-source-or-docs | [dxvk-feed]; release pages | 2026-06-25 … 2026-11-26 | — |
| translation-layers-24 | DXVK 3.0: "DXVK now uses dxbc-spirv for shader compilation". "Shader compilation is now fully offloaded to worker threads". Compiled shaders are "cached on disk", and "The cache path can be changed with the environment variable `DXVK_SHADER_CACHE_PATH`"; `DXVK_SHADER_CACHE=0` turns the cache off. "the new compiler is not expected to improve overall performance". "this can save around 1 GiB of system memory" in some games. "The environment variable `DXVK_FRAME_RATE` … was removed"; use "`dxvk.maxFrameRate = n`". The descriptor buffer path "is thus deprecated". | — | read-in-source-or-docs | [dxvk-3.0] | 25 Jun 2026 | Desktop GPUs |
| translation-layers-25 | DXVK 3.2: `VK_EXT_present_timing` pacing "requires using either a recent Gamescope build with `ENABLE_GAMESCOPE_WSI=1`, or a Wayland-enabled Proton build", and "Vertical synchronization must be enabled". Also "Improved VRAM eviction logic." and "Improved behaviour D3D11 resource uploads in order to reduce stuttering in some cases." | — | read-in-source-or-docs | [dxvk-3.2] | 26 Nov 2026 | Desktop; GameNative's Gamescope not tested with it |
| translation-layers-26 | DXVK 2.7: "The Vulkan extension `VK_KHR_maintenance5` is now **required**." The state cache "has been largely unused since the introduction of `VK_EXT_graphics_pipeline_library` in DXVK 2.0" and was removed. "Vulkan devices that lack the required feature support to run DXVK will no longer be listed as DXGI / D3D9 adapters." | — | read-in-source-or-docs | [dxvk-2.7] | "05 Jul" (year not shown; before 3.0) | — |
| translation-layers-27 | dxvk-gplasync README. "Async allows frames to be drawn before shaders finish compiling, giving reduced stuttering in many games." "USE AT YOUR OWN RISK IN GAMES WITH ANTICHEAT". "Async is enabled with DXVK_ASYNC=1". The gplAsyncCache state-cache fix "May cause crashes on some drivers" and was "Removed in v2.7-1". "Graphics pipeline library can increase VRAM usage". If glitches appear after a while, "try disabling memory defrag with option dxvk.enableMemoryDefrag=false". | — | read-in-source-or-docs | [gplasync] | read 2026-12-03 | — |
| translation-layers-28 | GameNative's 8 Elite branch (`isAdreno8Elite`): VARIANT Bionic, WINE_VERSION "proton-11.0-2-arm64ec-13", DEFAULT_GRAPHICS_DRIVER "Wrapper", DXVK "2.4.1-gplasync", VKD3D "2.14.1", WRAPPER `WRAPPER_ADRENO_8ELITE = "Turnip Gen8 V30"`, STEAM_TYPE Headless, ASYNC_CACHE "1". The generic default is `DXVK = "2.6.1-gplasync"` and `WRAPPER = "System"`. | — | read-in-source-or-docs | [GN-ContainerUtils]; [GN-DefaultVersion] | master 2026-12-03 | GameNative on a Snapdragon 8 Elite |
| translation-layers-29 | GameNative's own tips: "Tip: Use the Turnip Gen8 V25/V30 or MrPurple T26 driver if you are on an 8 Elite device." "Tip: Use Turnip drivers to play DirectX 12 games. DirectX 12 support for devices that don't support Turnip is currently limited." "Tip: Use DXVK for DirectX 8/9/10/11 games and VKD3D for DirectX 12 games." | — | vendor-statement | [GN-strings] | master 2026-12-03 | GameNative app text |
| translation-layers-30 | GameNative's DXVK settings (DXVKHelper). It sets `DXVK_STATE_CACHE_PATH` to the imagefs cache and `DXVK_LOG_LEVEL` to none. maxDeviceMemory becomes `dxgi.maxDeviceMemory` and `dxgi.maxSharedMemory`. maxFeatureLevel becomes `d3d11.maxFeatureLevel` plus `DXVK_FEATURE_LEVEL`. framerate becomes `DXVK_FRAME_RATE`. customDevice becomes dxgi/d3d9 custom IDs and description. constantBufferRangeCheck and numCompilerThreads go into dxvk.conf. async becomes `DXVK_ASYNC=1`, asyncCache becomes `DXVK_GPLASYNCCACHE=1`. Everything is passed as `DXVK_CONFIG` plus `DXVK_CONFIG_FILE`. Default config: `"version="+DefaultVersion.DXVK+",framerate=0,maxDeviceMemory=0"`. | — | read-in-source-or-docs | [GN-DXVKHelper] | master 2026-12-03 | — |
| translation-layers-31 | Launch order. One `EnvVars` object goes first to `extractGraphicsDriverFiles` (which calls DXVKHelper), then to `setupXEnvironment`. That function runs `envVars.putAll(container.envVars)`, then `envVars.remove("DXVK_FRAME_RATE")` and `envVars.remove("VKD3D_FRAME_RATE")`. So the DXVK frame-rate field, and any of those two names typed under Environment Variables, never reach the game. A `DXVK_CONFIG` typed under Environment Variables replaces the one GameNative built. *Corrected 3 Dec 2026 (GameNative v1.4.1 `14c5905`: `DXVKHelper.java` lines 11 and 40–42, `XServerScreen.kt` lines 4713–4717, `ContainerConfigDialog.kt` line 1423, `EnvironmentTab.kt` lines 50–96, read 3 Dec 2026; chain D17.42, L14.13, C14.5):* v1.4.1 has no DXVK frame-rate field (its `framerate` key defaults to 0 and no screen sets it), and it removes `DXVK_FRAME_RATE` before launch. A variable is typed in the game's menu › **Edit container** › **Environment** › **+**, then Name and Value. | Frame-rate field has no effect | read-in-source-or-docs (order); inferred (effect) | [GN-XServer] lines 2583–2640, 4748–4753, 6892, 7021 | master 2026-12-03 | — |
| translation-layers-32 | `if (graphicsDriverConfig.get("version").lowercase(…).contains("gen8"))` appends "nolrz" to `TU_DEBUG`. This runs after the Environment Variables merge, so the user cannot remove it. The probe shows `TU_DEBUG=noconform,nolrz`. In Turnip, `device->use_lrz = !TU_DEBUG_START(NOLRZ)`, and `nolrz` is in the freedreno docs' hang-debugging list. | LRZ off on every "Gen8" driver | read-in-source-or-docs; measured-fold7 | [GN-XServer] 4769–4773; [tu8]; [mesa-docs]; [probe] | 2026-12-02/03 | Turnip Gen8 V30 on the Fold 7 |
| translation-layers-33 | `noconform` in Turnip Gen8: `static bool tu_has_multiview(…) { return device->info->props.has_hw_multiview \|\| TU_DEBUG(NOCONFORM); }`, under the comment "We are generally VK 1.1 except A702, which has no multiview". It is the only use in `tu_device.cc`. On a GPU with hardware multiview it likely changes nothing there. | Likely no effect on the Adreno 830 | inferred | [tu8] | HEAD 2026-12-03 | Other Turnip files not searched |
| translation-layers-34 | GameNative's Gamescope route: `if (!isX11Display)` it removes `MESA_VK_WSI_PRESENT_MODE` and `WRAPPER_MAX_IMAGE_COUNT`; the code comment: "Gamescope takes the present mode from the guest's own request, and the shim alone decides the image count it advertises (3, floored)". The probe prints every name starting with MESA_ or WRAPPER_ (line 387) and shows neither; it shows `vk_xwayland_wait_ready=false`. So the probe most likely ran under Gamescope. GameNative 1.4.0-prerelease (22 Oct 2026): "Potential breaking change: Added gamescope as default renderer". | Probe ran under Gamescope | inferred | [GN-XServer]; [probe-src]; [probe]; [GN-feed] | 2026-10-22 … 2026-12-03 | Fold 7 probe |
| translation-layers-35 | Where the wrapper sits. GameNative sets `VK_ICD_FILENAMES` to `…/vulkan/icd.d/wrapper_icd.aarch64.json`. It uses `freedreno_icd.aarch64.json` only when the version contains "turnip" and **Use Adrenotools Turnip** (`adrenotoolsTurnip`, default "1") is off. The wrapper opens the chosen driver through adrenotools when `ADRENOTOOLS_DRIVER_PATH` and the hooks are set, otherwise the system libvulkan. Its meson file builds `wrapper_icd` (api-version 1.3) and `libvulkan_wrapper.so`. | Game → DXVK/vkd3d → wrapper → Turnip or system driver | read-in-source-or-docs | [GN-XServer] 7010–7039; [wrap-gn] | 2026-12-03 | — |
| translation-layers-36 | Who wrote the wrapper (Bannerlator's table): "Wrapper (original)" by Bruno (brunodev85/winlator); "Wrapper (legacy)" by Pipetto-crypto (Winlator Bionic), "the bionic upstream that Ludashi and other bionic forks descend from"; leegao; and GameNative, "The canonical, newest build (20260719, GameNative #1743): 32-bit game support, ICD-side push-descriptor and device-fault support". GameNative's download list (`updatedAt` 2026-07-17) names `wrapper-20261127.tzst`, `wrapper-v2-…`, `wrapper-gamenative-…`, `wrapper-legacy-…` and `wrapper-leegao-20261127.tzst`, plus `libvulkan_wrapper.tar.xz`. The menu offers Wrapper, Wrapper-v2, Wrapper-gamenative, Wrapper-leegao and Wrapper-legacy. | — | community-report (authors); read-in-source-or-docs (lists) | [banner-guide]; [GN-gdd]; [GN-arrays] | 2026-07/11; read 2026-12-03 | Packages not downloadable here (host blocked) |
| translation-layers-37 | Version reporting. GameNative sets `WRAPPER_VK_VERSION` to the **Vulkan Version** value plus "." plus `GPUHelper.vkVersionPatch()`; the probe shows `WRAPPER_VK_VERSION=1.3.284`. The wrapper applies it with `if (api_version > 0) pProperties->properties.apiVersion = api_version;` and replaces the version up or down. It also sets `driverName` to "Wrapper driver" and `driverInfo` to the driver's version digits. `WRAPPER_DRIVER_ID`, `WRAPPER_DEVICE_ID` and `WRAPPER_VENDOR_ID` are read with `atoi`, so they take decimal numbers. | 1.3.284 reported | read-in-source-or-docs; measured-fold7 | [GN-XServer] 7100–7112; [wrap-gn]; [probe] | 2026-12-02/03 | — |
| translation-layers-38 | What the wrapper always adds: textureCompressionBC, depthClamp, depthBiasClamp, fillModeNonSolid, multiViewport, shaderClipDistance, shaderCullDistance and presentId. It adds `EXT_map_memory_placed` and `KHR_map_memory2` unless `WRAPPER_DISABLE_PLACED` is set. `exts->KHR_present_wait = exts->KHR_timeline_semaphore` (present-wait is offered wherever timeline semaphores exist). For DXVK and vkd3d it fakes `KHR_push_descriptor` when the driver lacks it, and raises the update-after-bind descriptor limits (`BUMP_UAB(vk12_prop, WRAPPER_D3D_BINDLESS_LIMIT)`). For DXVK 2.6+, Xclipse's push-constant limit is raised to 256 ("DXVK 2.6+ requires maxPushConstantsSize >= 256 … and skips the adapter otherwise"). | — | read-in-source-or-docs | [wrap-gn] | HEAD 2026-12-03 | May differ from the 20261127 packages |
| translation-layers-39 | The wrapper's Qualcomm-only changes ("HACK: Specific prop drivers workarounds for Adreno and Mali GPUs"). For DXVK it logs "Disabling VK_EXT_line_rasterization", and for DXVK 2.7+ "Faking VK_KHR_pipeline_library". For every engine it logs "Disabling VK_KHR_shader_float_controls" and blanks the float-control properties. For clvk on drivers above 512.744 it turns off globalPriorityQuery. | — | read-in-source-or-docs | [wrap-gn] | HEAD 2026-12-03 | Qualcomm's driver only |
| translation-layers-40 | BCn automatic mode (`WRAPPER_EMULATE_BCN=3`, also the wrapper's default when unset). If the driver is `VK_DRIVER_ID_QUALCOMM_PROPRIETARY` and `driver_version >= VK_MAKE_VERSION(512, 530, 0)`, the result is 0 when the base driver has textureCompressionBC (otherwise 1). `VK_DRIVER_ID_MESA_TURNIP` gives 0. Other drivers with native BC give 0 when `WRAPPER_NATIVE_BCN` (default on NVIDIA); the rest are probed format by format. The probe ran with `WRAPPER_EMULATE_BCN=3`. | No BCn emulation on either Fold 7 driver | read-in-source-or-docs; measured-fold7 (setting) | [wrap-gn] lines 628–651; [probe] | 2026-12-02/03 | Turnip Gen8 V30; Qualcomm 512.800.39 ≥ 512.530 |
| translation-layers-41 | GameNative's BCn settings. **BCn Emulation** auto → `WRAPPER_EMULATE_BCN=3`, full → 2, none → 0, anything else → 1. `ENABLE_BCN_COMPUTE=1` is set only when **BCn Emulation Type** is compute and `!excludeBcnCompute`, where `excludeBcnCompute = isAdreno \|\| (isWrapperGamenative && isXclipse)`. **Transcoder** sets `WRAPPER_BCN_GPU` to 1 for GPU, else 0 ("CPU (default)"). **Quality** sets `WRAPPER_ASTC_BLOCK` to 4x4 for "High (sharper images, uses more RAM)", else 8x8 ("Low (softer images, uses less RAM)"). The GameNative/mesa wrapper reads `WRAPPER_BCN_GPU_FAIL` (`wrapper_bcn_gpu.c:1090`) and `WRAPPER_BCN_FORCE_CPU`, but no `WRAPPER_BCN_GPU`. | Transcoder has no effect in this source | read-in-source-or-docs | [GN-XServer] 7138–7167; [GN-strings]; [wrap-gn] | 2026-12-03 | — |
| translation-layers-42 | The cost of BCn emulation, where it runs (Mali, Xclipse, PowerVR; not the Fold 7). "Emulated BC formats are stored as ASTC no larger than the BC data… WRAPPER_BCN_ASTC=0 decodes them exactly to RGBA instead." "ASTC block footprint: 0 = 4x4 (8bpp, crisp), 1 = 8x8 (2bpp, 4x smaller/softer)". "Uploads are decoded and encoded to ASTC on the GPU once the shaders they need are built; the CPU path serves them until then". A background high-quality pass uses 2 threads, quality 60, 4 Mtexel/s, SCHED_IDLE at nice 19 and 256 MB. The disk cache is 4,096 MB and keeps 2,048 MB free. "8x8 is taken only with bcnEmulationType=cpu and quality=low". No time cost was measured anywhere. | 8 or 2 bits per pixel | read-in-source-or-docs | [wrap-gn] (`wrapper_bcdec.c`, `wrapper_bcn_hq.c`, `wrapper_bcn_cache.c`) | HEAD 2026-12-03 | — |
| translation-layers-43 | Bannerlator: "Adreno decodes BC textures in hardware. Nothing extra needed — and BCn emulation is *automatically disabled* on Adreno, because forcing it only costs performance." Also: "Before 2.6.1 it was emitted for every GPU, which made Adreno 7xx do a pointless per-texture transcode". This is Bannerlator's own app history, not GameNative's; it agrees with claim 40. | — | community-report | [banner-guide] | read 2026-12-03 | Bannerlator (another Winlator fork) |
| translation-layers-44 | Turnip Gen8 feature table (whitebelyash/mesa-tu8 HEAD): textureCompressionBC (except A702), geometryShader, logicOp, depthBounds, KHR_maintenance5/6, load_store_op_none, KHR_push_descriptor, depthClipEnable, transformFeedback, robustBufferAccess2, nullDescriptor, `graphicsPipelineLibrary = true`, extended dynamic state 3 (many entries), shaderModuleIdentifier, descriptorBuffer, mutableDescriptorType, `shaderImageInt64Atomics = has_64b_image_atomics`, shader stencil export, conservative rasterization on chips ≥ 7, and `#define MAX_PUSH_CONSTANTS_SIZE 256`. sparseBinding comes from `has_sparse`, residency from `has_sparse_prr` (2D images also need compatible UBWC), and the KGSL backend has `kgsl_sparse_vma_map`. | — | read-in-source-or-docs | [tu8] | HEAD 2026-12-03 | V30 was built from this repository in May 2026 (translation-stack-26); later commits may differ |
| translation-layers-45 | vkd3d-proton releases. 3.1 ("28 Oct 10:19", feed 2026-10-28): "Steam Frame is now a supported platform", "various fixes catering to QCOM hardware have been added", "aarch64 builds are supported.", "Add various workarounds to make it easier to use AMD GCN hardware and QCOM hardware with games that assumes Wave32 is supported." VK_EXT_descriptor_heap is "not enabled by default in this release due to driver quality concerns"; SM 6.9 "only lights up on NVIDIA". 3.0 ("17 Nov 15:54", 2025): "Use push descriptor path on Qualcomm GPUs over BDA for speed." and "Emit render pass barriers as expected on tiled GPUs. Fixes misc rendering bugs reported on e.g. Turnip." Also 3.0.1 (2026-05-06), 3.0b (2025-12-10) and 3.0a (2025-11-18). 2.14.1 (10 Jan 2025): "Fix a crash on start-up which affected GPUs without sparse support. E.g. Intel iGPU or Turnip." | 3.1 newest | read-in-source-or-docs | [vkd3d-3.1]; [vkd3d-3.0]; [vkd3d-feed] | 2025-01-10 … 2026-10-28 | — |
| translation-layers-46 | vkd3d-proton's requirements (README): Vulkan 1.3; descriptor indexing with at least 1,000,000 update-after-bind descriptors; samplerMirrorClampToEdge; shaderDrawParameters; VK_EXT_robustness2; VK_KHR_push_descriptor. Recommended: VK_EXT_image_view_min_lod, mutable descriptor type and descriptor buffer. Qualcomm 512.800.72 has maxUpdateAfterBindDescriptorsInAllPools 83,886,088, and the needed features and extensions. | Both drivers meet it | read-in-source-or-docs; measured-same-soc | [vkd3d-readme]; [S2Arm] | 2026-12-03 | — |
| translation-layers-47 | Shader caches. vkd3d-proton: "Behavior is designed to be close to DXVK state cache"; the file is `vkd3d-proton.cache` in the working directory, `VKD3D_SHADER_CACHE_PATH` moves it and `0` turns it off. GameNative sets `DXVK_STATE_CACHE_PATH`. No `DXVK_SHADER_CACHE_PATH` or `VKD3D_SHADER_CACHE_PATH` was seen in Container.java, DXVKHelper.java or the XServerScreen.kt passages read. | — | read-in-source-or-docs | [vkd3d-readme]; [GN-DXVKHelper]; [GN-Container] | 2026-12-03 | — |
| translation-layers-48 | Mesa's disk cache, which Turnip uses. `MESA_SHADER_CACHE_DISABLE=false` "enables the on-disk shader cache when it is disabled by default". `MESA_SHADER_CACHE_MAX_SIZE` takes units K, M or G: "if unset, a maximum size of 1GB will be used". GameNative sets 512MB. | GameNative 512 MB; Mesa default 1 GB | read-in-source-or-docs | [mesa-docs]; [GN-Container] | 2026-12-03 | Turnip only; Qualcomm's driver has its own cache (no source found) |
| translation-layers-49 | Zink. `ZINK_DESCRIPTORS`: "auto" (default); `lazy` "Attempt to use the least amount of CPU by binding descriptors opportunistically."; `db` "Use EXT_descriptor_buffer when possible." `ZINK_DEBUG=compact`: "Use a maximum of 4 descriptor sets". `mesa_glthread` is not listed in envvars.rst; it is a driconf option name, and its effect was not checked. Qualcomm 512.800.72 reports maxBoundDescriptorSets 7. | — | read-in-source-or-docs; measured-same-soc | [mesa-docs]; [S2Arm] | 2026-12-03 | — |
| translation-layers-50 | GameNative's OpenGL paths. Bionic containers always use `GALLIUM_DRIVER=zink`, with `LIBGL_KOPPER_DISABLE=true` on X11. Under Gamescope, **OpenGL Driver** offers Zink or Kopper: "Kopper presents through the compositor, so frame limiting and frame generation reach OpenGL titles. Zink renders into the X server instead." For arm64ec containers on non-Mali GPUs, `zink_dlls` go into drive_c/windows. The Glibc variant has VirGL (virpipe, GL 3.1), Turnip with Zink (`TU_OVERRIDE_HEAP_SIZE=4096`, `TU_DEBUG` sysmem) and Vortek/Adreno with Zink at GL 3.3. No freedreno Gallium (native GL over KGSL) path was found. | — | read-in-source-or-docs | [GN-XServer]; [GN-strings] | master 2026-12-03 | — |
| translation-layers-51 | GameNative releases: v1.4.2-prerelease 2026-12-02; v1.4.1 2026-11-25; v1.4.1-prerelease 2026-11-19 ("Updated wrapper-gamenative to work correctly…", cut off in the feed); v1.4.0 2026-11-06; v1.4.0-prerelease 2026-10-22 (Gamescope made the default renderer). | — | read-in-source-or-docs | [GN-feed] | 2026-10-22 … 2026-12-02 | — |
| translation-layers-52 | GameNative's driver list starts: Rutabaga-26.10.10, Turnip Gen8 V38, Turnip v27.0.0-R1, Turnip Gen8 V37, Turnip Gen8 V34, Turnip v26.3.0-R6, Turnip v26.3.0-R3, Turnip Adreno Driver T30 (@Mr_Purple_666), Turnip v26.1.0 A12 Fix, turnip26.0.0_R8 … All are "bionic" downloads from downloads.gamenative.app. V30 is not among the first eleven, but it is the 8 Elite default (claim 28). | — | read-in-source-or-docs | [GN-manifest] | master 2026-12-03 | — |
| translation-layers-53 | DXVK's DXGI memory reporting. Dedicated memory = device-local heaps; shared = system memory, or the device memory when there is none. Exact powers of two lose 32 MiB. `maxDeviceMemory` and `maxSharedMemory` clamp both. The budget sums `memoryBudget` over the device-local heaps, which needs VK_EXT_memory_budget. Qualcomm's driver lacks that extension in all three dumps, so its DXGI budget is not a live reading. | — | read-in-source-or-docs; inferred (Qualcomm) | [dxvk-dxgi]; [S2Arm] | 2026-12-03 | — |
| translation-layers-54 | GameNative's driver settings (`DEFAULT_GRAPHICSDRIVERCONFIG`): `"vulkanVersion=1.3,version=<WRAPPER>,blacklistedExtensions=,maxDeviceMemory=0,presentMode=mailbox,syncFrame=0,disablePresentWait=0,resourceType=auto,bcnEmulation=auto,bcnEmulationType=compute,bcnEmulationCache=1,gpuName=Device"`. A **Present Modes** value with immediate adds `WRAPPER_MAX_IMAGE_COUNT=1`. **Sync Every Frame** adds `MESA_VK_WSI_DEBUG=forcesync`. **GPU Name** other than Device sets the wrapper's name and IDs. **Max Device Memory** above 0 sets `WRAPPER_VMEM_MAX_SIZE`. | — | read-in-source-or-docs | [GN-Container]; [GN-XServer] 7095–7168 | master 2026-12-03 | — |

## Requirements: what each layer needs, and what each driver offers

Source tags:

| Tag | What it is |
|---|---|
| [dxvk-info] / [dxvk-wiki] | DXVK's code and wiki |
| [vkd3d-device] / [vkd3d-readme] | vkd3d-proton's code and README |
| [S2Arm] | Qualcomm 512.800.72 |
| [pinyon] | Qualcomm 512.800.40 |
| [sparkles] | Qualcomm build of 22 Jul 2025 |
| "3 dumps" | all three Qualcomm dumps |
| [tu8] | Turnip Gen8 source |
| [wrap-gn] | GameNative wrapper source |
| [probe] | the Fold 7 probe |

The Qualcomm column assumes the wrapper passes a feature through unless [wrap-gn] says it changes it. "Not checked" means the source was not searched for it.

| Feature or extension | Needed by | Qualcomm 512.800.x behind the wrapper | Turnip Gen8 (a8xx) behind the wrapper |
|---|---|---|---|
| Vulkan version | DXVK 3.x: ≥ 1.3 in code, "should support Vulkan 1.4" per the wiki [dxvk-info; dxvk-wiki]. vkd3d-proton: 1.3 [vkd3d-readme] | Driver 1.3.284 (3 dumps). The wrapper reports GameNative's **Vulkan Version** [wrap-gn] | Turnip's own `TU_API_VERSION` on chips ≥ 7 [tu8], reported as 1.3.284 [probe] |
| VK_KHR_maintenance5 | DXVK required since 2.7 [dxvk-2.7; dxvk-info] | Present (3 dumps) | Present [tu8] |
| VK_KHR_maintenance6 | DXVK 3.x required [dxvk-info] | Present (3 dumps) | Present [tu8] |
| VK_KHR_load_store_op_none | DXVK required [dxvk-info] | Present (3 dumps) | Present [tu8] |
| VK_EXT_robustness2 (robustBufferAccess2, nullDescriptor) | DXVK and vkd3d-proton required [dxvk-info; vkd3d-readme] | Extension present (3 dumps); feature bits not in the dumps: unknown. The wrapper fakes it for Mali's driver, not Qualcomm's [wrap-gn] | Both bits [tu8] |
| VK_EXT_depth_clip_enable | DXVK required [dxvk-info] | Present (3 dumps) | depthClipEnable [tu8] |
| VK_EXT_transform_feedback | DXVK: required in the wiki, optional in code [dxvk-wiki; dxvk-info] | Present; transformFeedback 1, geometryStreams 1 [S2Arm] | transformFeedback [tu8] |
| maxPushConstantsSize ≥ 256 B | DXVK required without a descriptor heap [dxvk-info; dxvk-limits] | 256 (3 dumps) | 256 (`MAX_PUSH_CONSTANTS_SIZE`) [tu8] |
| textureCompressionBC | DXVK required [dxvk-info] | True (3 dumps); the wrapper's BCn emulation stays off [wrap-gn] | True except A702 [tu8]; emulation off [wrap-gn] |
| geometryShader | DXVK required [dxvk-info] | True [pinyon; S2Arm] | True [tu8] |
| tessellationShader | DXVK optional [dxvk-info] | 1 [S2Arm] | Not checked |
| shaderInt64 / shaderInt16 / shaderInt8 | DXVK: int64 and int16 required, int8 required (Vulkan 1.2) [dxvk-info]. vkd3d-proton: int16 for SM 6.0, int8 for 6.6 [vkd3d-device] | int64 true [pinyon]; int16 1, int8 1 [S2Arm] | int64 and 16-bit ops yes [probe]; int8 implied by SM 6.6 [probe; vkd3d-device] |
| Vulkan 1.1–1.3 core features on DXVK's list (claim 20) | DXVK required [dxvk-info] | All 1 [S2Arm] (uniformAndStorageBuffer8BitAccess 0, not needed) | Not checked one by one; vkd3d-proton, which needs most of them, runs [probe] |
| Update-after-bind descriptor indexing (≥ 1,000,000 descriptors) | vkd3d-proton required [vkd3d-readme]. DXVK: descriptor indexing required [dxvk-info] | 83,886,088 in all pools, 16,777,216 per stage [S2Arm]; the wrapper raises the limits for D3D engines [wrap-gn] | Met: vkd3d-proton runs [probe] |
| VK_KHR_push_descriptor | vkd3d-proton required [vkd3d-readme]; used on Qualcomm since 3.0 [vkd3d-3.0] | Present (3 dumps); faked by the wrapper if missing [wrap-gn] | Present [tu8] |
| VK_EXT_image_view_min_lod | vkd3d-proton recommended [vkd3d-readme] | Present (3 dumps) | Not checked |
| VK_EXT_mutable_descriptor_type | vkd3d-proton recommended [vkd3d-readme] | Present (3 dumps) | mutableDescriptorType [tu8] |
| VK_EXT_descriptor_buffer | vkd3d-proton recommended [vkd3d-readme]. DXVK only on RADV, NVK, llvmpipe; deprecated in 3.0 [dxvk-info; dxvk-3.0] | Present (3 dumps) | descriptorBuffer [tu8]; DXVK does not use it here [dxvk-info] |
| VK_EXT_descriptor_heap | DXVK optional, allowlist only, "Keep this disabled on Turnip for now…" [dxvk-info]. vkd3d-proton 3.1 off by default [vkd3d-3.1] | Absent (3 dumps) | Not checked; DXVK keeps it off on Turnip [dxvk-info] |
| VK_EXT_graphics_pipeline_library | DXVK optional; it replaced the state cache against shader stutter [dxvk-wiki; dxvk-2.7; gplasync] | Absent (3 dumps); the wrapper fakes only `KHR_pipeline_library` for DXVK 2.7+ [wrap-gn] | `graphicsPipelineLibrary = true` [tu8] |
| VK_EXT_extended_dynamic_state3 | DXVK optional [dxvk-info] | Absent (3 dumps) | Present [tu8] |
| VK_EXT_shader_module_identifier | DXVK optional [dxvk-info] | Present (3 dumps) | Present [tu8] |
| VK_EXT_memory_budget | DXVK optional (DXGI budget) [dxvk-info; dxvk-dxgi] | Absent (3 dumps) | Budget reported (4,805 MB) [probe]; budget code [tu8] |
| VK_KHR_present_wait | DXVK optional [dxvk-info] | Absent natively (3 dumps); the wrapper offers it when timeline semaphores exist, unless **Disable KHR_present_wait** [wrap-gn] | Same wrapper rule [wrap-gn]; Turnip's own: not checked |
| VK_KHR_unified_image_layouts | DXVK optional [dxvk-info]; used by vkd3d-proton 3.0 [vkd3d-3.0] | Absent (3 dumps) | Not checked |
| VK_EXT/KHR_swapchain_maintenance1 | DXVK optional [dxvk-wiki] | EXT present, KHR absent (3 dumps) | Not checked |
| VK_EXT_attachment_feedback_loop_layout | DXVK optional [dxvk-wiki] | Absent (3 dumps) | Not checked |
| VK_EXT_multi_draw | DXVK optional; turned off on Qualcomm's driver [dxvk-info] | Present but unused (3 dumps; [dxvk-info]) | Not checked |
| VK_EXT_line_rasterization | DXVK uses it when present (the wrapper's Qualcomm change targets DXVK); DXVK's own flag not checked | Present (3 dumps), hidden from DXVK by the wrapper [wrap-gn] | Not checked |
| Sparse binding and residency (buffer, 2D image, **aliased**, standard 2D block, non-resident strict, no aligned mip) + a sparse queue | vkd3d-proton tiled tier 1, hence FL 12_0 [vkd3d-device]. *Corrected 3 Dec 2026 ([stock-driver check](verification/stock-driver.verify.md), row stock-driver-45; chain D15.2):* these give tier 1 only; 12_0 needs tier 2, so the next row's features too | Binding, buffer, 2D image yes [pinyon]; **aliased 0** [S2Arm]; sparse queue yes [sparkles]. So **tier 0** [inferred] | Yes; tier 2 [probe]; `has_sparse`, `has_sparse_prr`, KGSL sparse map [tu8] |
| shaderResourceResidency, shaderResourceMinLod, filterMinmaxSingleComponentFormats | vkd3d-proton tiled tier 2 [vkd3d-device] | Residency 0, min LOD 0, min/max 1 [S2Arm] | Residency from `has_sparse_prr`, `shaderResourceMinLod = true` [tu8]; tier 2 [probe] |
| sparseResidencyImage3D + standard 3D block shape | vkd3d-proton tiled tier 3–4; needed for 12_2 [vkd3d-device]. *Corrected 3 Dec 2026 ([stock-driver check](verification/stock-driver.verify.md), row stock-driver-45; chain D15.2):* VKD3D-Proton v3.1 never returns tier 3: without these it gives tier 2, with them tier 4 (`device.c` lines 9003–9007) | Image3D 0 [S2Arm] | `sparseResidencyStandard3DBlockShape = false` [tu8] |
| VK_EXT_fragment_shader_interlock (pixel + sample) | vkd3d-proton ROVs, hence FL 12_1 [vkd3d-device] | Absent (3 dumps) | Absent [tu8]; "rasterizer-ordered views no" [probe] |
| VK_EXT_conservative_rasterization | vkd3d-proton tiers: 12_1 needs ≥ 1, 12_2 needs 3 [vkd3d-device] | Present (3 dumps); properties unknown | Chips ≥ 7, degenerate yes, fully-covered no, so tier 2 [tu8; probe] |
| VK_KHR_fragment_shader_barycentric | vkd3d-proton barycentrics (or emulation) [vkd3d-device] | Absent (3 dumps) | Absent [tu8]; "barycentrics no" [probe] |
| VK_EXT_mesh_shader | vkd3d-proton mesh tier 1; 12_2 [vkd3d-device] | Absent (3 dumps) | Absent [tu8]; tier 0 [probe] |
| VK_KHR_ray_tracing_pipeline (+ acceleration_structure, ray_query) | vkd3d-proton DXR 1.0 (pipeline) and 1.1 (+ ray query); 12_2 [vkd3d-device] | Acceleration structures and ray query present, pipeline absent (3 dumps): tier 0 [inferred] | AS and ray query true, no pipeline [tu8]; tier 0.0 [probe] |
| VK_KHR_fragment_shading_rate | vkd3d-proton VRS tier 1/2 (tier 2 may be emulated) [vkd3d-device] | Present (3 dumps); properties unknown | Tier 2 [probe]; native or emulated not known |
| shaderImageInt64Atomics + shaderInt64 | vkd3d-proton sampler feedback 0.9 [vkd3d-device] | Extension present (3 dumps); feature bit not in the dumps: unknown | `has_64b_image_atomics` [tu8]; "sampler feedback tier 90" = 0.9 [probe; d3d12-idl] |
| shaderBufferInt64Atomics | vkd3d-proton SM 6.6 [vkd3d-device] | 1 [S2Arm] | Implied by SM 6.6 [probe] |
| Float controls: denorm independence, FlushToZeroFloat32, DenormPreserveFloat32 | vkd3d-proton SM 6.2 [vkd3d-device] | Independence 1, FTZ32 1, **Preserve32 0** [S2Arm]; the wrapper sets NONE and false [wrap-gn]. Fails: **SM 6.0** [inferred] | Met (SM 6.6) [probe] |
| Compute shader derivatives (computeDerivativeGroupLinear) | vkd3d-proton SM 6.6 [vkd3d-device] | Absent, KHR and NV (3 dumps) | True [tu8] |
| Subgroup ops (basic, vote, arithmetic, ballot, shuffle, quad) and size control | vkd3d-proton SM 6.0, wave lanes [vkd3d-device]. DXVK subgroupSizeControl required [dxvk-info] | 703 = all six, plus shuffle-relative and rotate; 64/64; control 1 [S2Arm] | Lanes 64–128 [probe; tu8] |
| VK_KHR_shader_maximal_reconvergence + VK_KHR_shader_quad_control | vkd3d-proton SM 6.7 [vkd3d-device] | Present (3 dumps), but SM stops at 6.0 earlier [inferred] | Absent [tu8]; so 6.6 |
| All memory types host-visible | vkd3d-proton UMA flag [vkd3d-device] | No: three device-local-only types [S2Arm] | Yes [probe] |
| bufferImageGranularity ≤ 64 KiB, common memory type | vkd3d-proton heap tier 2 [vkd3d-device] | 1 [S2Arm]; tier unknown (no pageable-memory extension) | Heap tier 2 [probe] |
| logicOp, vertexPipelineStoresAndAtomics, ≥ 64 storage buffers and images per stage | vkd3d-proton FL 11_1 [vkd3d-device] | 1, 1, 16,777,216 [S2Arm] | logicOp [tu8]; met (12_0) [probe] |
| depthBounds | DXVK optional [dxvk-info]; vkd3d-proton depth bounds, 12_2 [vkd3d-device] | 1 [S2Arm] | depthBounds [tu8]; yes [probe] |
| VK_EXT_shader_stencil_export | vkd3d-proton "stencil ref from shader" [vkd3d-device] | Present (3 dumps) | Present [tu8]; yes [probe] |
| VK_EXT_map_memory_placed / VK_KHR_map_memory2 | Wine's placed mappings (32-bit games); not DXVK's or vkd3d-proton's | Absent natively (3 dumps); offered by the wrapper unless `WRAPPER_DISABLE_PLACED` [wrap-gn] | Turnip's own: not checked; same wrapper rule [wrap-gn] |
| Zink's own Vulkan needs | OpenGL in every Bionic container [GN-XServer] | Not researched in source | Not researched in source |

## WRAPPER_* variables

The variables are from GameNative/mesa `src/vulkan/wrapper` at HEAD ([wrap-gn]) and GameNative master ([GN-XServer]). The wrapper package the Fold 7 runs may be a different build (claim 12). "Not traced" means the name appears in the source but its effect was not followed.

The probe's values [F7]:

- `WRAPPER_EXTENSION_BLACKLIST=` (empty)
- `WRAPPER_EMULATE_BCN=3`
- `WRAPPER_USE_BCN_CACHE=1`
- `WRAPPER_RESOURCE_TYPE=auto`
- `WRAPPER_VK_VERSION=1.3.284`
- `WRAPPER_ASTC_BLOCK=8x8`
- `WRAPPER_DISABLE_PRESENT_WAIT=0`
- `WRAPPER_BCN_GPU=0`

| Variable | What it does (as read) | Values, default | Set by GameNative from | Source |
|---|---|---|---|---|
| WRAPPER_VK_VERSION | Replaces the Vulkan version the game sees, up or down (`requested ? requested : base_api_version`, then written into apiVersion) | e.g. 1.3.284; unset = the driver's own | **Vulkan Version** + "." + patch (default 1.3 gives 1.3.284) | [wrap-gn]; [GN-XServer]; [probe] |
| WRAPPER_ENGINE_NAME, WRAPPER_ENGINE_VK_VERSION | The same, only for one engine name (e.g. DXVK, vkd3d) | Unset | Not set | [wrap-gn] |
| WRAPPER_EXTENSION_BLACKLIST | Hides extensions; comma-separated, matched with `strstr` (substring) | Empty | **Exposed Vulkan Extensions** (blacklistedExtensions) | [wrap-gn]; [GN-XServer] |
| WRAPPER_DEVICE_NAME | Name shown inside "Wrapper(…)" | The driver's name | **GPU Name** (not "Device") | [wrap-gn]; [GN-XServer] |
| WRAPPER_DEVICE_ID, WRAPPER_VENDOR_ID | Replace the device and vendor IDs; read with `atoi` (decimal) | 0 = unchanged | **GPU Name** | [wrap-gn]; [GN-XServer] |
| WRAPPER_DRIVER_ID | Replaces the Vulkan driver ID (`atoi`) | 0 = unchanged | Not set | [wrap-gn] |
| WRAPPER_VMEM_MAX_SIZE | Name suggests a cap on reported device memory; not traced | Unset | **Max Device Memory** > 0 | [GN-XServer] |
| WRAPPER_MAX_IMAGE_COUNT | Not read by the GameNative/mesa wrapper source (no getenv found); something else may read it | 0; 1 when the present mode is immediate; removed under Gamescope | **Present Modes**; default environment | [GN-Container]; [GN-XServer]; [wrap-gn] |
| WRAPPER_RESOURCE_TYPE | Read by the wrapper; not traced | "auto" | **Memory Resource Type** | [wrap-gn]; [GN-XServer] |
| WRAPPER_DMAHEAP_CACHED | Picks the dma-heap "system" (cached) or "system-uncached" | Not traced | Not set | [wrap-gn] |
| WRAPPER_DISABLE_PRESENT_WAIT | Stops the wrapper offering KHR_present_wait | 0 | **Disable KHR_present_wait** | [wrap-gn]; [GN-strings] |
| WRAPPER_DISABLE_PLACED | Stops the wrapper offering EXT_map_memory_placed and KHR_map_memory2 | Unset (offered) | Not set | [wrap-gn] |
| WRAPPER_BYPASS_SWAPCHAIN_PLACED | Read; not traced | — | Not set | [wrap-gn] |
| WRAPPER_EMULATE_BCN | BCn texture emulation: 0 native/off, 1 basic, 2 full, 3 auto ("0 off · 1 basic · 2 full · 3 auto" in Bannerlator's dictionary). Auto is off on Turnip, and on Qualcomm ≥ 512.530 with native BC | 3 when unset | **BCn Emulation**: auto 3, full 2, none 0, other 1 | [wrap-gn]; [GN-XServer]; [banner-dict] |
| WRAPPER_NATIVE_BCN | In auto mode, use native BC where the driver has it | On for NVIDIA | Not set | [wrap-gn] |
| ENABLE_BCN_COMPUTE, BCN_COMPUTE_AUTO, DISABLE_BCN_COMPUTE | Compute (GPU) BCn path and its policy | Unset | **BCn Emulation Type** = compute, never on Adreno (`excludeBcnCompute`) | [GN-XServer]; [wrap-gn] |
| WRAPPER_USE_BCN_CACHE | Disk cache of transcoded textures | 1 | **BCn Emulation Cache** | [wrap-gn]; [GN-XServer] |
| WRAPPER_BCN_CACHE_MB, WRAPPER_BCN_CACHE_MIN_FREE_MB, WRAPPER_CACHE_PATH | Size of that cache, free space it keeps, its folder | 4,096 MB; 2,048 MB; — | Not set | [wrap-gn] |
| WRAPPER_ASTC_BLOCK | ASTC block for emulated BC: "0 = 4x4 (8bpp, crisp), 1 = 8x8 (2bpp, 4x smaller/softer)"; 8x8 "only with bcnEmulationType=cpu and quality=low" | Wrapper "4x4" default | **Quality**: High 4x4, Low (default) 8x8 | [wrap-gn]; [GN-XServer]; [GN-strings] |
| WRAPPER_BCN_ASTC | 0 = decode BC exactly to RGBA instead of ASTC | ASTC | Not set | [wrap-gn] |
| WRAPPER_ASTC_PRESET, WRAPPER_BCN_ASTC_ENCODER | ASTC encoder choice and preset; not traced | — | Not set | [wrap-gn] |
| WRAPPER_BCN_POLICY | Per-format block policy, e.g. `bc1=6x6,…,maxdim=1024` | Built-in policy | Not set | [wrap-gn] |
| WRAPPER_BCN_FORCE_CPU | 1 = transcode on the CPU only (the GPU path is otherwise used once its shaders are built) | 0 | Not set | [wrap-gn] |
| WRAPPER_BCN_GPU_FAIL | Test switch: "decode,astc,hdr,bc" drops GPU paths to check the CPU fallback | Unset | Not set | [wrap-gn] |
| WRAPPER_BCN_GPU | **Not read** by the GameNative/mesa wrapper source. Bannerlator labels it "GPU-accelerated BCn decode" (other builds may read it) | — | **Transcoder**: GPU 1, CPU (default) 0 | [GN-XServer]; [wrap-gn]; [banner-dict] |
| WRAPPER_BCN_HQ, _HQ_MB, _HQ_MTEXPS, _HQ_QUALITY, _HQ_THREADS | Background high-quality ASTC re-encode at idle priority (SCHED_IDLE, nice 19); 0 turns it off | On; 256 MB; 4 Mtexel/s; 60; 2 threads | Not set | [wrap-gn] |
| WRAPPER_BCN_KEEP_8X8 | Keeps 8x8 on Xclipse (otherwise held at parity) | Unset | Not set | [wrap-gn] |
| WRAPPER_BCN_DIRECT, WRAPPER_BCN_UPLOAD, WRAPPER_MARK_BCN, WRAPPER_NO_BCN_THREAD, WRAPPER_KEEP_BCN_LAYER | Read; not traced | — | Not set | [wrap-gn] |
| WRAPPER_EMULATE_HOST_QUERY_RESET | Fakes VK_EXT_host_query_reset ("resets go through a command buffer") | On for NVIDIA or when faking Vulkan 1.3 | Not set | [wrap-gn] |
| WRAPPER_EMULATE_DEPTH_CLIP_ENABLE, _DYNAMIC_STRIDE, _EXTENDED_DYNAMIC_STATE, _IMAGELESS_FRAMEBUFFER, _PUSH_DESCRIPTOR, _VERTEX_DIVISOR, _VULKAN_1_3 | Fake missing features or extensions for weaker drivers; defaults depend on the driver; not traced one by one | — | Not set | [wrap-gn] |
| WRAPPER_FAKE_SHADER_INT64 | Read; not traced (both Fold 7 drivers have int64) | — | Not set | [wrap-gn] |
| WRAPPER_FOLD_DESCRIPTOR_SETS | When on, reports maxBoundDescriptorSets = 8 | Off | Not set | [wrap-gn] |
| WRAPPER_GRAPHICS_QUEUE_FAMILY_ONLY, WRAPPER_CMDBUF_ENTRY_BARRIER, WRAPPER_SAFE_CREATE_DEVICE, WRAPPER_DEVICE_FAULT | Read; not traced (device-fault support is named in Bannerlator's description of the 20260719 build) | — | Not set | [wrap-gn]; [banner-guide] |
| WRAPPER_DIAG, WRAPPER_DIAG_APPID, WRAPPER_DIAG_FILE, WRAPPER_LOG_LEVEL | Diagnostics and logging | Off | Not set | [wrap-gn] |
| WRAPPER_NO_PATCH_OPCONSTCOMP | Turns off a shader patch | Off | Set for DXVK 1.11.1-sarek only | [GN-XServer]; [wrap-gn] |
| WRAPPER_NO_REMOVE_CLIP_DISTANCE | Read; not traced | — | Not set | [wrap-gn] |
| WRAPPER_SURFACE_FORMAT | Only in the Pipetto-crypto wrapper | — | Not set | [wrap-pc] |
| ADRENOTOOLS_DRIVER_PATH, ADRENOTOOLS_HOOKS_PATH (and other ADRENOTOOLS_*) | Load the chosen Turnip (or other) driver instead of the system one | Unset = system driver | **Graphics Driver Version** | [wrap-gn]; [GN-XServer] |

## What the Fold 7 can use

The menu names below are GameNative's own (strings.xml, master, 3 December 2026), under the game's **Edit container**. Change one thing per session and start cool, as STATE.md requires.

### GTA V Enhanced (DirectX 12)

| Setting | Value | Why | Label |
|---|---|---|---|
| Graphics Driver | **Wrapper** | Passed the probe | [F7] |
| Graphics Driver Version | **Turnip Gen8 V30** | Reaches 12_0 by itself, tiled texture works (*corrected 5 Dec 2026, chain-inbox GRD7, GRL5:* tier 2 is reported and a reserved buffer and texture are created, but the probe maps no tile (it never calls `UpdateTileMappings`), so binding them is untested). Qualcomm's own driver (**System**) would not | [F7]; [inferred] |
| DX Wrapper | **VKD3D** | DirectX 12 goes through vkd3d-proton | [doc] |
| VKD3D Version | **3.1** | Passed the probe. It has the tiled-GPU render-pass fix "reported on e.g. Turnip" (3.0+) and QCOM fixes (3.1). GameNative's 8 Elite default, 2.14.1, has neither | [F7]; [doc] |
| VKD3D Feature Level | **12_0** | Enhanced asks for 12_0 (repository probe README). 12_1, GameNative's default, would claim rasterizer-ordered views Turnip does not have | [doc]; [inferred] |
| Vulkan Version | Leave **1.3** | Gives 1.3.284, enough for vkd3d-proton | [F7]; [doc] |
| BCn Emulation | Leave **auto** | Auto means no emulation on Turnip | [doc] |
| BCn Emulation Type, BCn Emulation Cache, Transcoder, Quality | Leave as they are | No effect while emulation is off | [doc] |
| Exposed Vulkan Extensions | Leave all exposed | Hiding one can drop a level or a shader model | [inferred] |
| Max Device Memory | Leave **0** | DXGI already reports 11,327 MB, over Enhanced's 4,096 MB | [F7] |
| Environment Variables (*corrected 3 Dec 2026*, GameNative v1.4.1 `14c5905`, `ContainerConfigDialog.kt` line 1423 and `EnvironmentTab.kt` lines 50–96, read 3 Dec 2026: the game's menu › **Edit container** › **Environment**) | Keep `VKD3D_SHADER_MODEL=6_0` for the first start. If Enhanced stops with a shader or DirectX 12 error, delete that line and try once more | Turnip reaches 6.6 without it. Which model Enhanced needs is unknown | [F7]; [inferred, untested] |
| Frame rate | GameNative's FPS limiter at 30. *Corrected 3 Dec 2026 (`kit/wine/ENHANCED.md` step 5; STATE, decisions):* the limiter stays off for Enhanced's first, cold reading (five minutes); set 30 once that run passes | GameNative strips `DXVK_FRAME_RATE` and `VKD3D_FRAME_RATE` before launch | [doc] |
| Display Server | As the probe ran it, most likely **Gamescope** (the default since 1.4.0) | Same route as the passing probe | [inferred] |

### GTA V Legacy (DirectX 11)

| Setting | Value | Why | Label |
|---|---|---|---|
| Graphics Driver / Graphics Driver Version | **Wrapper** / **Turnip Gen8 V30** | GameNative's 8 Elite default. Turnip has the graphics pipeline library DXVK uses against stutter; Qualcomm's driver has none | [doc]; [8E] |
| DX Wrapper / DXVK Version | **DXVK** / **2.4.1-gplasync** | GameNative's 8 Elite default, with async and async cache on | [doc] |
| If the game crashes at start | Turn the async cache off first | gplasync said the cache "May cause crashes on some drivers"; v2.7-1 removed it | [doc] |
| Async | Story mode only | Async draws frames before shaders are ready. The README warns: "USE AT YOUR OWN RISK IN GAMES WITH ANTICHEAT" | [doc] |
| Max Device Memory (DX Wrapper settings) | **0** | DXGI then reports Turnip's heap (about 11.3 GB). Set a value only to test a game that misjudges memory | [doc]; [F7] |
| DXVK_CONFIG under Environment Variables (*corrected 3 Dec 2026*, GameNative v1.4.1 `14c5905`, `ContainerConfigDialog.kt` line 1423 and `EnvironmentTab.kt` lines 50–96, read 3 Dec 2026: typed in the game's menu › **Edit container** › **Environment** › **+**, then Name and Value) | Avoid unless needed | It replaces GameNative's whole DXVK_CONFIG, including the dialog's memory, device and compiler-thread values | [doc]; [inferred] |
| DXVK 3.x (3.1.1 is in GameNative's list, per translation-stack-18) | Experiment only | Both drivers meet its hard requirements, but it has never run on the phone. It drops the state cache and the async patch, and its compiler "is not expected to improve overall performance". 3.x also keeps secondary command buffers on tilers only, after upstream turned them off on desktop (commit `8b751b0b`, 4 Jul 2026: "Tired of getting undebuggable GPU hangs."; the wording "a constant source of hard-to-debug rendering issues and GPU hangs" is not in DXVK's tree or history at `736e80be`, perhaps from a release page) | [doc]; [inferred] |

### Leave alone, for both

- **TU_DEBUG.** GameNative re-adds `nolrz` to any driver named "…Gen8…", after your Environment Variables, so typing `TU_DEBUG` there cannot remove it [doc]. `noconform` most likely does nothing on the Adreno 830 [inferred].
- **Mesa shader cache.** Leave `MESA_SHADER_CACHE_DISABLE=false` and keep the cache on. It only serves Turnip.
- **Present Modes, Sync Every Frame, Disable KHR_present_wait, Memory Resource Type, GPU Name.** Leave at their defaults. Under Gamescope, the present mode and image count are dropped anyway [doc]. *Corrected 3 Dec 2026 (GameNative v1.4.1 `14c5905`: `GraphicsTab.kt` lines 252 and 314, `WineTab.kt` line 37, `strings.xml` lines 1061–1062, `Container.java` line 56; the same at `f674209`; read 3 Dec 2026; chain D17.16):* only **Present Modes** and **Memory Resource Type** (the container's Graphics tab) and **GPU Name** (its Wine tab) are on a screen. **Sync Every Frame** and **Disable KHR_present_wait** have no control (their strings are never used), so they stay at GameNative's stored default, 0 [doc].
- **Use Adrenotools Turnip.** Leave it on. With it off, a "turnip" version loads Turnip's own ICD without the wrapper [doc]. That has not been tried on the phone.

### Experiments, one per cool session

1. **Qualcomm's own driver, five minutes.** Run `f7d3d12probe` with Graphics Driver Version **System**. This answers open question 1. The expected result is level 11_1 natively, shader model 6.0, lanes 64–64, unified memory no, and probably a failing tiled texture [inferred].
2. **LRZ on.** Use Graphics Driver Version **Turnip v27.0.0-R1**, which has no "gen8" in its name, so GameNative does not add `nolrz`, against Turnip Gen8 V30. Compare GPU time per frame with `f7 bench` on the same scene. An untested lever: a driver change can bring other differences. *Corrected 3 Dec 2026 (chain L12.10, D12.72, O12.2, C12.3):* the LRZ arm is the driver A/B's Banners-AIO of 24 Nov 2026 or later (arm B2 of chain O12.2) or R3. R1 is the release's A6xx/A7xx package by its own `meta.json` ([custom-drivers check](verification/custom-drivers.verify.md), cross-note 1), so V30 against R1 compares two builds, not LRZ on and off. GameNative adds `nolrz` only to driver names with "gen8", and the AIO's and R3's names lack it, so they run with LRZ on; they also have Mesa's 4 Nov A8XX LRZ fix, which T30 and Rutabaga, by date, most likely lack, as V30 and V38 do [inferred]. A fair A/B sets `nolrz` the same on both arms: `nolrz` is one of the names in GameNative's `TU_DEBUG` list (**Edit container** › **Environment**, tick it in the `TU_DEBUG` line). It runs on another day, after the pairs of V30 against that Banners-AIO (chain O12.2, C12.3).
3. **Shader model.** For Enhanced, only if it fails at 6.0: remove `VKD3D_SHADER_MODEL`.
4. **Bigger Mesa cache** for Enhanced: `MESA_SHADER_CACHE_MAX_SIZE=1G` (Mesa's own default) instead of 512MB. Look for fewer hitches on the second session [inferred, untested].
5. **DXVK.** The A/B already planned in row 7 of the A/B table in `research/fps/notes/gtav-translation-stack.md`: 2.4.1-gplasync, then DXVK-GPLASYNC 2.7.1-1, then DXVK 3.1.1.

### OpenGL games (not GTA V)

Leave GameNative's Zink defaults (`ZINK_DESCRIPTORS=lazy`, `ZINK_DEBUG=compact`, `mesa_glthread=true`) [doc]. Under Gamescope, **OpenGL Driver** picks Zink or Kopper. Per GameNative's text, Kopper lets the frame limiter and frame generation reach OpenGL games [vendor].

## Contradictions with the repository

| File | Says | Now | Source |
|---|---|---|---|
| `research/fps/notes/gtav-translation-stack.md`, Sources | "DXVK releases 2.5, 3.0, 3.0.1 (23 Jul 2026)…" | 3.0.1's page shows "05 Jul 18:28" and 3.0's "25 Jun 20:02". 23 July 2026 09:32 UTC is the feed's shared "updated" time for 3.0, 3.0.1 and 3.0.2, and the date of 3.0.2. FPS-04 already gives 3.0 as 25 Jun 2026 | [dxvk-3.0]; [dxvk-3.0.1]; [dxvk-feed] |
| `research/fps/notes/gtav-translation-stack.md`, claim translation-stack-19 | GameNative's DXVK "framerate" value "is passed only as the environment variable DXVK_FRAME_RATE" | Current master removes `DXVK_FRAME_RATE` (and `VKD3D_FRAME_RATE`) after merging the container's variables. The field reaches no DXVK version, and a typed `DXVK_FRAME_RATE` is removed too. *Corrected 3 Dec 2026 (GameNative v1.4.1 `14c5905`: `DXVKHelper.java` lines 11 and 40–42, `XServerScreen.kt` lines 4713–4717, read 3 Dec 2026; chain D17.42, L14.13, C14.5):* there is no such field: the `framerate` key defaults to 0 and no screen sets it, and both variables are removed after the container's own are merged in. No DXVK version is capped that way; cap with GameNative's FPS limiter, with `DXVK_CONFIG=dxgi.maxFrameRate=30` as the fallback | [GN-XServer] 4748–4753 |
| `research/fps/notes/gtav-translation-stack.md`, claim translation-stack-36 | Default `TU_DEBUG=noconform` | On a driver whose name contains "gen8", GameNative appends `nolrz` after the Environment Variables merge; the probe shows `TU_DEBUG=noconform,nolrz` | [GN-XServer] 4769–4773; [probe] |
| `research/fps/notes/gtav-translation-stack.md`, gaps | "Meaning of TU_DEBUG=noconform: not in the passages…" | In Turnip Gen8's `tu_device.cc`, noconform only lets multiview count as supported on GPUs without hardware multiview (A702). On the Adreno 830 it most likely changes nothing there (other files not searched) | [tu8] |
| `kit/wine/tools/d3d12probe/README.md`, "It reports" | The probe shows "which feature levels a device can be created at" | With vkd3d-proton, only the first creation in each pass is checked; later ones return the same device with "ok". The "12_1: ok" and "12_2: ok" lines do not mean support; "highest feature level" does. Releasing the device before each attempt would make the lines real | [vkd3d-device]; [probe-src] |
| `kit/wine/tools/d3d12probe/README.md`, second bullet | A claimed 12_0 is missing, "on Adreno with Turnip: tiled resources, which need sparse memory in the driver" | On the Fold 7, Turnip Gen8 V30 has sparse memory (KGSL sparse map in the source; tiled tier 2 and a tiled texture created in the probe, with no tile mapped: *corrected 5 Dec 2026, chain-inbox GRD7, GRL5, as it said a working tiled texture*). The driver expected to miss tiled resources is Qualcomm's own (no `sparseResidencyAliased` on other 8 Elite phones). `kit/wine/ENHANCED.md` is already right | [probe]; [tu8]; [S2Arm] |
| `research/fps/04-gta-v-in-gamenative.md`, line 185 | `DXVK_CONFIG=dxgi.maxDeviceMemory=2048;dxgi.maxSharedMemory=2048` as an environment variable | It works, since the container's variables are merged after GameNative's own `DXVK_CONFIG`. But it replaces that whole value, dropping the DX Wrapper dialog's memory, custom device, constant-buffer check and compiler-thread entries. A caveat, not an error | [GN-XServer]; [GN-DXVKHelper] |

## Dead ends

- **downloads.gamenative.app**: refused by this session's network proxy (HTTP 403, "connect_rejected").
  - So none of the packages could be opened: `wrapper-20261127.tzst`, `wrapper-gamenative-20261127.tzst` and the Turnip zips.
  - Which source each "Wrapper" package holds is therefore open (question 2).
- **fauxvkdb.canonspike.com**: 403 through curl, "ENOTFOUND" through WebFetch. **vulkan.gpuinfo.org**: "ENOTFOUND" through WebFetch.
  - No Fold 7 capability report could be read, so the Qualcomm column uses dumps from other 8 Elite phones published on GitHub.
- **learn.microsoft.com**: "ENOTFOUND". The D3D12 tier values were read in `d3d12.idl` from Microsoft's DirectX-Headers on GitHub instead.
- **github.com through curl**: 403 for HTML and Atom feeds.
  - `gh api` release endpoints answered "GitHub access to this repository is not enabled for this session".
  - `gh api search/code` worked, and WebFetch read the release pages.
- **OpenResearch fetch** of three GitHub release pages timed out after 60 s.
- **Raw files from github.com/mesa3d/mesa** returned 404. Turnip and Mesa docs were read in `whitebelyash/mesa-tu8` and `GameNative/mesa`.
- **WebFetch of the dxvk-gplasync GitLab page** returned no README. The raw README worked.
- **Code search for `TUGEN8_DRV_VERSION`** returned nothing, so the V30 build's name suffix is inferred from the probe.
- **GTA V community settings and frame rates on an Adreno 830, late 2026**: not searched in this session. The repository's `research/fps/notes/gtav-translation-stack.md` (claims 06 and 18–36) remains the newest collection.

## Open questions

1. **What does the Fold 7's own Qualcomm driver (512.800.39) offer through the wrapper?** Run the probe with Graphics Driver Version **System** (Experiment 1). The Qualcomm column above comes from other phones and builds 512.800.40 and 512.800.72.
2. **Which source is GameNative's "Wrapper" package (20261127)?** The probe's name lacks the "Wrapper(…)" that GameNative/mesa HEAD adds. Do `WRAPPER_BCN_GPU`, `WRAPPER_MAX_IMAGE_COUNT`, `WRAPPER_RESOURCE_TYPE` and `WRAPPER_VMEM_MAX_SIZE` do anything in it?
3. **Which shader model does GTA V Enhanced need?** Does GameNative's `VKD3D_SHADER_MODEL=6_0` block it?
4. **Does Enhanced behave differently at VKD3D Feature Level 12_0 and 12_1?** 12_1 claims rasterizer-ordered views.
5. **What does `nolrz` cost on the Adreno 830?** GPU time per frame with LRZ on and off has not been measured on any 8 Elite device in the sources found.
6. **Why does DXGI show device 0x0001?** Qualcomm's driver reports 0x44050001; Turnip reports its chip ID.
7. **Does DXVK 3.x behind the wrapper's 1.3.284 version skip any Vulkan 1.4 path it would use on Turnip's own version?** Not traced.
8. **Where does DXVK 3.x put its shader cache when `DXVK_SHADER_CACHE_PATH` is unset?** The release-note sentence was cut off. Does that location survive GameNative's container handling?
9. **How does Qualcomm's pipeline cache behave?** Its location and size, and whether a driver update empties it. No source was found.
10. **Zink on Turnip against Zink on Qualcomm's driver.** No measurement was found.
11. **Does Turnip Gen8 V30 match mesa-tu8 HEAD** in the lines used here (names, sparse, LRZ, features)? V30 dates from May 2026.
12. **Does DXVK 3.0.1+ keep secondary command buffers on Adreno** (it only turned them off on "desktop GPUs")? If so, does it bring the hangs upstream mentioned? No report was found [lead].

## Sources

Read on 3 December 2026 unless another date is given.

**Repository**
- [probe] `kit/wine/results/2026-12-02-d3d12-probe-1.txt`: run of 2 December 2026, 15:38.
- [probe-src] `kit/wine/tools/d3d12probe/f7d3d12probe.c` and `README.md`.
- [ENH] `kit/wine/ENHANCED.md`.
- Also checked: `research/fps/notes/gtav-translation-stack.md`, `research/fps/04-gta-v-in-gamenative.md`, `research/STATE.md`.

**vkd3d-proton**
- [vkd3d-device] https://raw.githubusercontent.com/HansKristian-Work/vkd3d-proton/master/libs/vkd3d/device.c (master).
- [vkd3d-readme] https://raw.githubusercontent.com/HansKristian-Work/vkd3d-proton/master/README.md (master).
- [vkd3d-3.1] https://github.com/HansKristian-Work/vkd3d-proton/releases/tag/v3.1: 28 October 2026.
- [vkd3d-3.0] https://github.com/HansKristian-Work/vkd3d-proton/releases/tag/v3.0: "17 Nov" (2025).
- [vkd3d-feed] https://github.com/HansKristian-Work/vkd3d-proton/releases.atom:
  - 3.1, 2026-10-28;
  - 3.0.1, 2026-05-06;
  - 3.0b, 2025-12-10;
  - 3.0a, 2025-11-18;
  - 2.14.1, 2025-01-10.

**Direct3D 12**
- [d3d12-idl] https://raw.githubusercontent.com/microsoft/DirectX-Headers/main/include/directx/d3d12.idl (main).

**DXVK**
- [dxvk-info] https://raw.githubusercontent.com/doitsujin/dxvk/master/src/dxvk/dxvk_device_info.cpp (master; the v3.2 tag was also read).
- [dxvk-inst] https://raw.githubusercontent.com/doitsujin/dxvk/master/src/dxvk/dxvk_instance.h
- [dxvk-limits] https://raw.githubusercontent.com/doitsujin/dxvk/master/src/dxvk/dxvk_limits.h
- [dxvk-dxgi] https://raw.githubusercontent.com/doitsujin/dxvk/master/src/dxgi/dxgi_adapter.cpp
- [dxvk-wiki] https://github.com/doitsujin/dxvk/wiki/Driver-support (raw: https://raw.githubusercontent.com/wiki/doitsujin/dxvk/Driver-support.md; page undated).
- [dxvk-3.0] https://github.com/doitsujin/dxvk/releases/tag/v3.0: "25 Jun" (2026).
- [dxvk-3.0.1] https://github.com/doitsujin/dxvk/releases/tag/v3.0.1: "05 Jul" (2026).
- [dxvk-3.1] https://github.com/doitsujin/dxvk/releases/tag/v3.1: 28 August 2026.
- [dxvk-3.2] https://github.com/doitsujin/dxvk/releases/tag/v3.2: 26 November 2026.
- [dxvk-2.7] https://github.com/doitsujin/dxvk/releases/tag/v2.7: "05 Jul", year not shown, before 3.0.
- [dxvk-feed] https://github.com/doitsujin/dxvk/releases.atom: 3.1.1, 2026-09-19; 3.0.2, 2026-07-23.
- [gplasync] https://gitlab.com/Ph42oN/dxvk-gplasync/-/raw/main/README.md: undated, mentions v2.7-1.

**GameNative** (master; https://raw.githubusercontent.com/utkarshdalal/GameNative/master/ followed by the path)
- [GN-Container] `app/src/main/java/com/winlator/container/Container.java`
- [GN-XServer] `app/src/main/java/app/gamenative/ui/screen/xserver/XServerScreen.kt`
- [GN-ContainerUtils] `app/src/main/java/app/gamenative/utils/ContainerUtils.kt`
- [GN-DefaultVersion] `app/src/main/java/com/winlator/core/DefaultVersion.java`
- [GN-DXVKHelper] `app/src/main/java/com/winlator/core/DXVKHelper.java`
- [GN-arrays] `app/src/main/res/values/arrays.xml`
- [GN-strings] `app/src/main/res/values/strings.xml`
- [GN-gdd] `app/src/main/assets/graphics_driver_download.json`: `updatedAt` 2026-07-17, entries named 20261127.
- [GN-manifest] `manifest.json`
- [GN-feed] https://github.com/utkarshdalal/GameNative/releases.atom: v1.4.2-prerelease, 2026-12-02; v1.4.1, 2026-11-25; v1.4.0-prerelease, 2026-10-22.

**Wrapper**
- [wrap-gn] https://raw.githubusercontent.com/GameNative/mesa/HEAD/src/vulkan/wrapper/ (HEAD). Files read:
  - `wrapper_physical_device.c`, `wrapper_instance.c`, `wrapper_device.c`;
  - `wrapper_bcdec.c`, `wrapper_bcn_gpu.c`, `wrapper_bcn_gpu.h`, `wrapper_bcn_hq.c`, `wrapper_bcn_cache.c`;
  - `meson.build`.
- [wrap-pc] https://raw.githubusercontent.com/Pipetto-crypto/mesa/HEAD/src/vulkan/wrapper/ (HEAD).

**Turnip and Mesa**
- [tu8] https://raw.githubusercontent.com/whitebelyash/mesa-tu8/HEAD/src/freedreno/vulkan/ (HEAD): `tu_device.cc`, `tu_knl_kgsl.cc`, `tu_common.h`, `tu_util.cc`, `tu_lrz.cc`.
- [mesa-docs] https://raw.githubusercontent.com/GameNative/mesa/HEAD/docs/drivers/zink.rst, `docs/envvars.rst` and the freedreno driver page in the same tree.

**Qualcomm capability dumps** (other phones)
- [S2Arm] https://raw.githubusercontent.com/jhaizhou-ops/S2Arm/HEAD/graphics/tools/direct/profiles/8e-raw/platform-vkjson.json: driver 512.800.72, build "Date: 02/12/26".
- [pinyon] https://raw.githubusercontent.com/arcanite24/pinyon-shift/HEAD/docs/android/capability-sm8750-adreno-830.json: driver 512.800.40; file date not recorded.
- [sparkles] https://raw.githubusercontent.com/PetarKirov/sparkles/HEAD/docs/research/images/hardware/reports/android-adreno-830.json: SM8750P, Android SDK 36, build "Date: 07/22/25".

**Bannerlator** (community)
- [banner-guide] https://raw.githubusercontent.com/The412Banner/Bannerlator/master/docs/graphics-wrappers-guide.md: undated; describes builds of 2026-07-05 and 2026-07-19.
- [banner-dict] https://raw.githubusercontent.com/The412Banner/Bannerlator/HEAD/app/src/main/java/com/winlator/star/contents/WrapperSettingsDictionary.kt
