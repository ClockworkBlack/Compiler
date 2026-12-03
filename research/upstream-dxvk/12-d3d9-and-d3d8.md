# DXVK 12: the D3D9 and D3D8 implementations

> Compiled on 2 December 2026 from DXVK `master` at `736e80b`: `src/d3d9/*` (96 files, ~33,200 lines incl. GLSL), `src/d3d8/*` (33 files, ~5,200 lines), `src/util/util_unmap.*`, `dxvk.conf`, the app profiles, and release notes 1.5, 2.0–3.2. **[doc]** unless labelled.

## The short version

- **D3D9 came from D9VK** (Joshua Ashton), merged in **DXVK 1.5** (16 Dec 2019); **D3D8 came from D8VK** (AlpyneDreams, WinterSnowfall), merged in **2.4** (10 Jul 2024) and implemented on top of D3D9 **[doc]**.
- **3.0 rewrote the shader side:** SM 1–3 now go through dxbc-spirv's `sm3` front end (Robin Kertels), and the **fixed-function pipeline became two ubershaders** with optimised variants compiled in the background, ending the "stutter even after prolonged gameplay" of generated per-state shaders (Unreal Tournament 2004) **[doc]**.
- **D3D9 quirks are first-class:** D3D9's `0 × ∞ = 0` maths (float emulation), vendor-specific formats (INTZ, DF16/DF24, …) shown only when the reported vendor would have them, depth-bias scaling, feedback loops, software vertex processing, software cursors, multihead **[doc]**.
- **32-bit address space is the enemy:** shadow copies of managed textures live in unmappable memory on 32-bit builds (100 MiB window by default), buffers upload on demand since 3.0, state blocks only allocate what they use **[doc]**.
- **Old games are fragile:** 160 of the 258 built-in app profiles are D3D9 (121) or D3D8 (39) titles, about a quarter of them frame-rate caps **[doc]**.

## 1. D3D9 architecture

| Piece | Files | Role |
|---|---|---|
| `D3D9InterfaceEx` | `d3d9_interface.*` | `IDirect3D9Ex`: adapters, caps, mode lists, device creation |
| `D3D9Adapter` | `d3d9_adapter.*` | One per display (`d3d9.enumerateByDisplays`, Windows behaviour) or per GPU; vendor/device ID logic; format checks |
| `D3D9DeviceEx` | `d3d9_device.*` (~9,300 lines) | `IDirect3DDevice9Ex`; state, draws, CS chunks, flush tracker, constant uploads, resource locking |
| `D3D9SwapChainEx` | `d3d9_swapchain.*` | Presenter, blitter, gamma, partial presents, software cursor, HUD items `api`, `swvp`, `memory` |
| Resources | `d3d9_common_texture.*`, `d3d9_common_buffer.*`, `d3d9_surface/volume/texture/buffer.*` | Pools (DEFAULT, MANAGED, SYSTEMMEM, SCRATCH), locking, dirty tracking |
| State blocks | `d3d9_stateblock.*` | Capture/apply; since 2.2 only the used parts are allocated (fixed Total War: Shogun 2 running out of address space) |
| Shaders | `d3d9_shader.*`, `d3d9_shader_analysis.*`, `d3d9_shader_validator.*` | sm3 conversion via dxbc-spirv; analysis for linking; `IDirect3DShaderValidator9` (2.5.2) |
| Fixed function | `d3d9_fixed_function.*`, `shaders/d3d9_fixed_function_*` | Ubershader VS (~730 lines GLSL) and FS (~630) |
| Format conversion | `shaders/d3d9_convert_*.comp` | YUY2/UYVY, NV12, YV12, and the bump-map formats (L6V5U5, X8L8V8U8, A2W10V10U10, W11V11U10) on the GPU |
| Bridge | `d3d9_bridge.*` | Private interfaces for D3D8 |
| Interop | `d3d9_interop.*`, `d3d9_interfaces.h` | `ID3D9VkInteropInterface`, `ID3D9VkInteropDevice`, `ID3D9VkInteropTexture`, `ID3D9VkExtSwapchain`, `ID3D9VkExtInterface` |
| D3D9On12 | `d3d9_on_12.*` | Stubs (2.3) so Train Simulator Classic starts |

## 2. Shaders

- **Conversion:** `D3D9ShaderConverter` feeds the bytecode to `dxbc_spv::sm3::Converter` with `fastFloatEmulation` (from `d3d9.floatEmulation`), `isSWVP` (software vertex processing for vertex shaders) and `forceDynamicTextureType` (from `d3d9.forceSamplerTypeSpecConstants`, for games that bind the wrong texture type to a sampler, Halo CE and SpellForce). Dumps are written as `<name>.sm3_dxbc` **[doc]**.
- **Shader model reported:** `d3d9.shaderModel` (0–3, default 3; D3D8 is limited to 1). 2.6 fixed games breaking when it is lowered **[doc]**.
- **Float emulation:** see chapter 06 section 6 (Strict on drivers with native "mulz", fast elsewhere). Profiles force `Strict` for games such as Max Payne 3 and Tomb Raider: Legend **[doc]**.
- **Specialisation:** sampler types, fog, alpha test, clip planes, point sprites and similar state reach shaders through **spec data** (a small buffer on the GPL path, real specialization constants in optimised pipelines; chapter 07), so state changes do not force new shaders **[doc]**.
- **Partial precision:** `d3d9.useFP16` (`False` default; `Auto` = FP16 on GPUs without mulz instructions) **[doc]**.

## 3. The fixed-function pipeline (3.0)

Before 3.0 DXVK generated a new SPIR-V shader for every fixed-function state combination, compiled on demand. 3.0 replaced that with **a vertex and a pixel ubershader** that read the fixed-function state (lights, materials, texture stages, fog, …) from push data and buffers, plus **optimised variants compiled in the background** for state setups the game actually uses (PR #5192). Follow-up fixes through mid-2026 covered texture-stage saturation, fog clamping, `roundEven` array access, bump-environment stages and invariance **[doc]**. Result: no compile on first use of a new fixed-function state, and the old generator (`nuke-legacy-ff`, May 2026) is gone **[doc]**.

## 4. Resources and memory

**Texture map modes** (`D3D9_COMMON_TEXTURE_MAP_MODE`) **[doc]**:

| Mode | Used for |
|---|---|
| `NONE` | Textures the CPU never locks |
| `BACKED` | Image plus a host buffer for locking (managed/default lockable) |
| `SYSTEMMEM` | `D3DPOOL_SYSTEMMEM` and `D3DPOOL_SCRATCH`: a buffer only, no image |
| `UNMAPPABLE` | **32-bit Windows builds only**, non-DEFAULT pools, when `d3d9.textureMemory > 0`: the shadow copy lives in a **file mapping** that is mapped into the address space only while needed |

- The 2.0 feature that introduced this, which kept shadow copies of textures in memory-mapped files and so freed up to several hundred megabytes of address space in 32-bit games, was **rewritten in 3.0.1** on a generic helper (`util_unmap`, `MemoryFile`), and the old `d3d9_mem` code removed. `d3d9.textureMemory` (default 100) sets how many MiB of address space may stay mapped; `dxvk.conf` warns in capitals not to change it without a very good reason **[doc]**.
- **Buffers (3.0):** several kinds of buffers that used to live directly in video memory are now uploaded on demand, with a limit on memory in flight; this fixed address-space crashes in 32-bit games and may help GTA IV without resizable BAR (PR #5350). Undocumented app-profile options `d3d9.allowDirectBufferMapping` (default true) and `d3d9.forceDrawTimeBufferUpload` (default false) tune it per game **[doc]**.
- **Locks:** `D3DLOCK_DISCARD` renames (unless `d3d9.allowDiscard = False`, used for Scarface); `d3d9.ignoreDefaultBufferLockRange` for games passing bad ranges; `d3d9.cachedWriteOnlyBuffers` for games reading back write-only buffers (20 profiles); `dxvk.zeroMappedMemory` for games that rely on zeroed memory **[doc]**.
- **Memory tracking:** `GetAvailableTextureMem` reports from `d3d9.maxAvailableMemory` (default 4096 MiB); `d3d9.memoryTrackTest` makes creation fail when that is exhausted, for games that need to see failure (16 profiles) **[doc]**.
- **Constants:** float/int/bool constant registers are uploaded as uniform buffers through constant layouts; 3.0 optimised these uploads (PRs #5686, #5689). `d3d9.deviceLocalConstantBuffers` (`Auto` = discrete GPUs) streams them into VRAM **[doc]**.
- **Submission:** since 2.3 D3D9 uses the same flush heuristic as D3D11 (more submissions, lower read-back latency); `MaxTransferMemory` 32 MiB and a 4 MiB staging buffer bound initialisation traffic **[doc]**.

## 5. Formats and vendor behaviour

- **Vendor-specific FOURCC formats** DXVK knows include `INTZ`, `RAWZ`, `RESZ`, `DF16`, `DF24`, `NULL`, `ATI1`, `ATI2`, `ATOC` (alpha-to-coverage), `NVDB` (depth bounds), `INST`, `A2M0`/`A2M1` and `GET1`/`GET4`, plus video formats (YUY2, UYVY, NV11, NV12, P010, P016, Y210, YV12) and ATI's Fetch4 sampling; `GET4` is listed as unsupported. These "vendor hack" features are exposed only when the reported vendor supports them on Windows (2.6.2). `d3d9.supportDFFormats` (default true; ignored and off on NVIDIA or when spoofing NVIDIA) **[doc]**.
- `d3d9.useD32forD24` reproduces AMD's lack of 24-bit depth on other GPUs; `VK_EXT_depth_bias_control` (2.3) keeps depth bias right when 24-bit depth is emulated with 32-bit float (F.E.A.R., Far Cry 2, Assassin's Creed Brotherhood shadows) **[doc]**.
- `d3d9.supportX4R4G4B4`, `d3d9.disableA8RT` (for The Sims 2, which a code comment calls badly broken), `d3d9.supportCubeDepthFormats` (Gothic 3 vs SimCity Societies) **[doc]**.
- **Vendor hiding** (`d3d9.hideNvidiaGpu`, `hideAmdGpu`, `hideNvkGpu`, `hideIntelGpu`) mirrors DXGI, but **Intel is hidden by default**, to avoid restrictions games apply to early Intel integrated GPUs and NVIDIA only for games known to have trouble. 2.6.2 improved the vendor-ID override logic **[doc]**.
- **Border colours** for emulated formats are fixed with `VK_EXT_border_color_swizzle` (3.0) **[doc]**.
- `d3d9.seamlessCubes`: D3D9 cube sampling is non-seamless; seamless looks better but is not correct **[doc]**.

## 6. Rendering features with D3D9-specific handling

- **Render-target feedback loops** (`VK_EXT_attachment_feedback_loop_layout`, 2.0): games that sample the bound render target (GTA IV) **[doc]**.
- **Alpha test** matches NVIDIA's behaviour (2.0; `alphaTestWiggleRoom` removed) **[doc]**.
- **`D3DRS_MULTISAMPLEANTIALIAS = FALSE` on MSAA targets** works with `VK_EXT_sample_locations` + extended dynamic state 3 (3.0; Anno 1701, Men of War UIs) **[doc]**.
- **Alpha to coverage** only on multisampled targets (2.3.1) **[doc]**.
- **Clip planes:** disabled planes are optimised away (2.5.2) **[doc]**.
- **`StretchRect`** multisample-resolve fast paths for Source Engine (2.7) **[doc]**.
- **Software vertex processing:** SWVP shaders get the larger SWVP constant files; `ProcessVertices` is emulated with a vertex-pipeline store path that needs `vertexPipelineStoresAndAtomics` and does not support instancing. 2.4.1 and 3.0 fixed SWVP performance and correctness (Vietcong, The I of the Dragon) **[doc]**.
- **Software cursor** (2.5): `SetCursorProperties` images drawn by the swapchain blitter (Dungeon Siege 2, Act of War, D3D8 games) **[doc]**.
- **Partial presentation** (2.2): `Present` to part of a window via a CPU copy, for WPF launchers and visual novels; slow by design **[doc]**.
- **Multihead / adapter groups** (3.2): `D3DCREATE_ADAPTERGROUP_DEVICE` with one adapter per display (`d3d9.adapterGroups`), added for Supreme Commander: Forged Alliance **[doc]**.
- **Device loss:** `d3d9.deviceLossOnFocusLoss` (report `D3DERR_DEVICELOST` on focus loss) and `d3d9.countLosableResources` (refuse `Reset` while DEFAULT-pool resources live; off for games that leak) **[doc]**.
- **Front buffer reads:** `d3d9.extraFrontbuffer` adds a buffer for single-buffered swap chains that call `GetFrontBufferData` (Silent Hill 2 Enhanced Edition) **[doc]**.

## 7. D3D8

- **Structure:** `d3d8.dll` implements `IDirect3D8`/`IDirect3DDevice8` as wrappers (`d3d8_wrapped_object.h`) around DXVK's own D3D9 objects. It needs **both `d3d8.dll` and `d3d9.dll`** from DXVK (README) **[doc]**.
- **The bridge:** two private interfaces, `IDxvkLegacyD3DDeviceBridge` (device: D3D8's `CopyRects`, surface format checks) and `IDxvkLegacyD3DInterfaceBridge` (`SetD3DCompatibility` to enforce legacy D3D behaviour and validation, `GetConfig`). Before 3.1 they were called `IDxvkD3D8Bridge` and `IDxvkD3D8InterfaceBridge`, with different GUIDs; the rename came with a rework of the legacy compatibility mode (`6c7162f`, 28 Jul 2026). Plain Vulkan interop goes through the D3D9 interop interfaces instead **[doc]**.
- **Shaders:** D3D8 vertex shaders come with D3D8-style declarations (`D3DVSD_*` tokens); `d3d8_shader.cpp` converts them to D3D9 declarations and bytecode for the sm3 front end. `d3d8.forceVsDecl` patches declarations for games using undeclared inputs ("0:2,3:2,7:1" style pairs of register and type) **[doc]**.
- **D3D8-only options** **[doc]**:
  - `d3d8.scaleDref`: early games expect depth texture coordinates in `[0, 2^bits − 1]`; scales them back to `[0, 1]` (typically 24).
  - `d3d8.shadowPerspectiveDivide`: forces projected texture coordinates for depth textures in stage 0, like GeForce 3/4 hardware did for Xbox-ported games.
  - `d3d8.placeP8InScratch`: P8 (palettised) textures go to SCRATCH so creation never fails.
  - `d3d8.forceLegacyBuffers`: `D3DLOCK_DISCARD` ignored except on dynamic write-only buffers, matching old drivers.
  - `d3d8.textureUAFGuard` (profile-only): guards against games using textures after releasing them.
- 2.4.1 hardened D3D8 (error handling, leaks); 2.5 added a missing entry point that fixed C&C Generals performance; 2.6.2 stopped log spam for unsupported render states **[doc]**.

## 8. Beyond D3D8: d7vk

**D7VK** (WinterSnowfall, first release October/November 2025, 1.0 in December 2025, 2.0 in July 2026 rebased on DXVK 3.0.2) implements D3D7, 6, 5 and 3 as a proxy between Wine's (or Windows') DDraw and a modified copy of DXVK's D3D9 backend. It is a separate project, not part of upstream DXVK, needs the same Vulkan level as DXVK 3.x, and DXVK-Sarek carries similar code for older GPUs **[report]** (press coverage and the project README, see [sources.md](sources.md)).

## 9. D3D9 options in one place

Every `d3d9.*` and `d3d8.*` option, with defaults and meaning, is in [chapter 13](13-configuration-reference.md); per-game uses are in [chapter 14](14-app-profiles.md) and [data/app-profiles.tsv](data/app-profiles.tsv).
