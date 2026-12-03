# DXVK 13: configuration reference (every option, every environment variable, the HUD)

> Compiled on 2 December 2026 from DXVK `master` at `736e80b`: every `getOption<…>()` call in `src/` (111 options), every `getEnvVar()` call (24 variables), `dxvk.conf`, `README.md`, `src/util/config/config.cpp`, `src/dxvk/hud/*`. Machine-readable versions: [data/config-options.tsv](data/config-options.tsv) (with file:line of each read) and [data/env-vars.tsv](data/env-vars.tsv). Descriptions are written for this repository; the authoritative wording is `dxvk.conf` itself. **[doc]** unless labelled.

## 1. How configuration is resolved

**Sources, strongest first** **[doc]**:

1. **`DXVK_CONFIG`** environment variable: the same syntax as the file, options separated by `;`, e.g. `DXVK_CONFIG="dxvk.maxFrameRate=30;dxgi.syncInterval=1"`.
2. **The config file**: `$DXVK_CONFIG_FILE`, or `dxvk.conf` in the **current working directory** when Direct3D initialises (usually next to the game's executable).
3. **Built-in app profiles** (`src/util/config/config.cpp`), matched against the full executable path (chapter 14). On `SteamDeck=1`, the Deck list is checked first and, if it matches, the general list is skipped.
4. The **code default** in the option tables below.

User settings (1 and 2) are merged first, with the environment variable applied after the file so it wins; the app profile is merged afterwards **without overwriting** anything the user set. The log prints `Found config file:`, `Found config env:`, `Found built-in config:` and the final `Effective configuration:` list **[doc]**.

**Syntax rules** (`parseUserConfigLine`, `parseOptionValue`) **[doc]**:

- `key = value`, one per line; keys contain letters, digits, `.` and `_`. Lines that do not start with a key (such as `#` comments) are ignored.
- `[game.exe]` starts a section that applies only when the executable **name** equals the text in brackets exactly (no wildcards; `[` and `]` inside the name are fine); options before the first section apply to every program.
- Values end at the first unquoted space; double quotes group text and are removed.
- **Booleans** `True`/`False` and **tristates** `True`/`False`/`Auto` are case-insensitive. **Integers**: optional `-`, digits only (no `+`, no hex). **Floats**: digits with an optional fraction, optional `-`, no exponent. Invalid values fall back to the default.
- Hex IDs (`customVendorId`) are strings of exactly four hex digits.

## 2. Environment variables

All 24 variables DXVK reads, plus how they combine **[doc]**:

| Variable | Values | Effect |
|---|---|---|
| `DXVK_HUD` | comma list (section 4) | HUD elements; overrides `dxvk.hud` |
| `DXVK_LOG_LEVEL` | `none`, `error`, `warn`, `info` (default), `debug`, `trace` | Log verbosity; any other value means `info` |
| `DXVK_LOG_PATH` | directory, or `none` | Write `<exe>_<api>.log` files there; under Wine the default is **stderr only** since 2.2; `none` disables files. Also where hang reports go |
| `DXVK_CONFIG_FILE` | path | Config file to read instead of `./dxvk.conf` |
| `DXVK_CONFIG` | `opt=value;opt=value` | Inline options (strongest) |
| `DXVK_DEBUG` | `validation`, `markers`, `capture`, `hang` | Debug modes (chapter 17) |
| `DXVK_CAPTURE_FRAMES` | `first[:count]` | With a capture mode active, emits `capture-marker,begin_capture`/`end_capture` labels around those frames (Aug 2026) |
| `ENABLE_VULKAN_RENDERDOC_CAPTURE` | `1` | Implies the `capture` debug mode when `DXVK_DEBUG` is unset |
| `MESA_VK_TRACE` | any | Same, for Mesa's tracing |
| `DXVK_FILTER_DEVICE_NAME` | substring | Only GPUs whose Vulkan name contains it; overrides `dxvk.deviceFilter` |
| `DXVK_FILTER_DEVICE_UUID` | 32 hex digits | Only that GPU (2.6.2) |
| `DXVK_SHADER_CACHE` | `0` | Disable the IR shader cache |
| `DXVK_SHADER_CACHE_PATH` | directory | Where `*.dxvk.lut`/`*.dxvk.bin` live |
| `LOCALAPPDATA`, `XDG_CACHE_HOME`, `HOME` | system | Fallback cache locations, in that order |
| `DXVK_SHADER_DUMP_PATH` | directory | Dump bytecode and SPIR-V; disables the cache |
| `DXVK_HDR` | `1` | Default for `dxgi.enableHDR` |
| `DXVK_ENABLE_NVAPI` | `1` | Stop hiding NVIDIA GPUs from DXGI (Proton sets it with `PROTON_ENABLE_NVAPI=1`) |
| `DXVK_FORCE_WINDOWED` | `1` | Force D3D9 swap chains windowed |
| `DXVK_NO_VR` | any | Disable the OpenVR extension provider |
| `DXVK_WSI_DRIVER` | `SDL3`, `SDL2`, `GLFW`, `XCB`, `Wayland` | **DXVK-native only**, required: which window system backend to use |
| `ENABLE_GAMESCOPE_WSI` | `1` | Tells the presenter about a Gamescope WSI fence quirk; also the switch that makes present timing work under Gamescope |
| `SteamDeck` | `1` | Use Steam Deck app profiles |

**Removed** variables still found in old guides **[doc]**: `DXVK_FRAME_RATE` (removed Nov 2025, use `dxvk.maxFrameRate`), `DXVK_ASYNC` (never upstream; forks only), `DXVK_STATE_CACHE` and `DXVK_STATE_CACHE_PATH` (state cache removed in 2.7), `DXVK_PERF_EVENTS` (renamed to `DXVK_DEBUG` in 2.0), `DXVK_SHADER_READ_PATH` (removed 2018), `DXVK_GPLASYNCCACHE` (gplasync fork only).

## 3. Options

Legend: **Type** B = bool, T = tristate (Auto/True/False), I = integer, F = float, S = string. "conf" = listed in `dxvk.conf`; options marked *profile-only* exist only in code and app profiles.

### 3.1 `dxvk.*` (backend, all APIs)

| Option | Type | Default | What it does |
|---|---|---|---|
| `dxvk.allowFse` | B | False | Windows only: let the driver use exclusive fullscreen (VRR/HDR, but breaks alt-tab and GDI dialogs) |
| `dxvk.deviceFilter` | S | "" | Only GPUs whose name contains this; `DXVK_FILTER_DEVICE_NAME` wins |
| `dxvk.enableDebugUtils` | B | False | Turn on `VK_EXT_debug_utils` markers like `DXVK_DEBUG=markers`/`capture` |
| `dxvk.enableDescriptorBuffer` | T | Auto | Descriptor-buffer binding model (allow-listed drivers); ignored when heaps are used |
| `dxvk.enableDescriptorHeap` | T | Auto | Descriptor-heap binding model (RADV, NVK, ANV, llvmpipe, NVIDIA 595.84+) |
| `dxvk.enableDescriptorUpdateTemplates` | B | False | *Profile-only.* Legacy model: write descriptor sets through update templates |
| `dxvk.enableGraphicsPipelineLibrary` | T | Auto | `Auto`: GPL plus background optimised pipelines; `True`: GPL only; `False`: off |
| `dxvk.enableImplicitResolves` | B | True | Resolve MSAA images that games sample as single-sampled |
| `dxvk.enableMemoryDefrag` | T | Auto | Memory defragmentation (Auto = off on older Intel ANV) |
| `dxvk.enableNvCudaInterop` | B | True | `VK_NVX_*` for DLSS on 64-bit NVIDIA; disable to troubleshoot OOM |
| `dxvk.enableNvLowLatency2` | T | Auto | Reflex via `VK_NV_low_latency2` (Auto = off on 32-bit) |
| `dxvk.enableNvRawAccessChains` | B | True | `VK_NV_raw_access_chains` (debug only to disable) |
| `dxvk.enablePresentTiming` | B | **True in code** (`dxvk.conf` shows False) | Use `VK_EXT_present_timing` when fully supported |
| `dxvk.enableUnifiedImageLayouts` | B | True | `VK_KHR_unified_image_layouts` and the opportunistic `GENERAL`-layout paths |
| `dxvk.hideIntegratedGraphics` | B | False | Hide iGPUs when a dGPU exists (prefer the device filter) |
| `dxvk.hud` | S | "" | HUD elements if `DXVK_HUD` is unset |
| `dxvk.lowerSinCos` | T | Auto | Software sin/cos (Auto = Intel before Xe3) |
| `dxvk.maxFrameRate` | I | 0 | Frame limiter for every API; `0` auto, `n` cap, `-n` cap only when exceeded, `-1` never (chapter 09). Wins over `dxgi.`/`d3d9.maxFrameRate` |
| `dxvk.maxMemoryBudget` | I (MiB) | 0 | Debug: limit DXVK's VRAM budget ("expect severe performance degradation") |
| `dxvk.numCompilerThreads` | I | 0 | Shader/pipeline worker count; 0 = all cores (capped at 64, and 8 on 32-bit) |
| `dxvk.tearFree` | T | Auto | `True`: MAILBOX when VSync is off; `False`: FIFO_RELAXED when VSync is on |
| `dxvk.tilerMode` | T | Auto | Tiler optimisations (Auto = on for Turnip, Qualcomm, Mali, PowerVR, Broadcom, Apple-silicon drivers) |
| `dxvk.trackPipelineLifetime` | T | Auto | Free unused GPL base pipelines (Auto = 32-bit, not RADV) |
| `dxvk.useRawSsbo` | T | Auto | Raw storage buffers for raw/structured views (Auto = when SSBO alignment is 4 bytes) |
| `dxvk.zeroMappedMemory` | B | False | Zero suballocated mapped memory when freed (CPU-expensive game workaround) |
| `dxvk.zeroShaderScratchMemory` | B | False | *Profile-only.* Zero-initialise shader scratch (indexable temp) arrays |

### 3.2 `dxgi.*` (DXGI, D3D10/11 and D3D12 via vkd3d-proton)

| Option | Type | Default | What it does |
|---|---|---|---|
| `dxgi.customDeviceDesc` | S | "" | Adapter name reported to the game |
| `dxgi.customDeviceId` | S (4 hex) | unset | PCI device ID reported |
| `dxgi.customVendorId` | S (4 hex) | unset | PCI vendor ID reported (e.g. `10de` NVIDIA, `1002` AMD, `8086` Intel) |
| `dxgi.deferSurfaceCreation` | B | False | Create the Vulkan surface at the first `Present` |
| `dxgi.enableDummyCompositionSwapchain` | B | False | Fake DirectComposition swap chains with a dummy window |
| `dxgi.enableHDR` | B | `DXVK_HDR=1` | Expose the HDR10 colour space |
| `dxgi.enableUe4Workarounds` | B | False | Apply the UE4 HDR guard to games without the `-Win64-Shipping` name |
| `dxgi.forceRefreshRate` | I (Hz) | 0 | Report only this refresh rate |
| `dxgi.hideAmdGpu` | T | Auto | Report AMD as NVIDIA (profiles only by default) |
| `dxgi.hideIntelGpu` | T | Auto | Report Intel as AMD (Auto = when an old XeSS DLL is loaded) |
| `dxgi.hideNvidiaGpu` | T | Auto | Report NVIDIA as AMD (Auto = unless `DXVK_ENABLE_NVAPI=1`) |
| `dxgi.hideNvkGpu` | T | Auto | Same for NVK (Auto = follow `hideNvidiaGpu`) |
| `dxgi.maxDeviceMemory` | I (MiB) | 0 | Cap reported dedicated VRAM (not a real limit) |
| `dxgi.maxFrameLatency` | I (0–16) | 0 | Cap frames in flight |
| `dxgi.maxFrameRate` | I | 0 | Limiter for D3D10/11/12 (`dxvk.maxFrameRate` wins) |
| `dxgi.maxSharedMemory` | I (MiB) | 0 | Cap reported shared memory |
| `dxgi.syncInterval` | I | -1 | Force sync interval: 0 = VSync off, *n* = VSync every *n*th refresh, negative = app decides |

### 3.3 `d3d11.*`

| Option | Type | Default | What it does |
|---|---|---|---|
| `d3d11.cachedDynamicResources` | S | "" | Letters `v` vertex, `i` index, `c` constant, `r` shader-resource buffers, `a` all: put such `DYNAMIC` resources in cached system memory for games that read them back. All on automatically when apitrace's `dxgitrace.dll` is loaded |
| `d3d11.clampNegativeLodBias` | B | False | Clamp negative LOD bias to 0 (after `samplerLodBias`) |
| `d3d11.disableDirectImageMapping` | B | False | Never map images directly (games that ignore row pitch) |
| `d3d11.disableMsaa` | B | False | Force all textures single-sampled, fixing up resolves and shaders |
| `d3d11.enableContextLock` | B | False | Force the `ID3D10Multithread` context lock (debug races) |
| `d3d11.exposeDriverCommandLists` | B | True | Report driver command-list support |
| `d3d11.forceComputeLdsBarriers` | B | False | Extra barriers after groupshared writes (broken games) |
| `d3d11.forceComputeUavBarriers` | B | False | Extra barriers after RW UAV access in compute (broken games) |
| `d3d11.forceSampleRateShading` | B | False | Per-sample shading with MSAA (quality, very costly) |
| `d3d11.ignoreExplicitFlush` | B | False | *Profile-only.* Ignore `Flush()` calls without an event |
| `d3d11.maxFeatureLevel` | S | 12_1 | Cap the feature level (`9_1` … `12_1`) |
| `d3d11.maxTessFactor` | I (8–64) | 0 | Cap tessellation factors for games that overuse tessellation |
| `d3d11.relaxedBarriers` | B | False | Ignore WAW hazards in compute and all UAV hazards in graphics ("may introduce rendering issues") |
| `d3d11.relaxedGraphicsBarriers` | B | False | Same for graphics UAVs only |
| `d3d11.reproducibleCommandStream` | B | False | Deterministic submissions for benchmarking |
| `d3d11.samplerAnisotropy` | I (0–16) | -1 | Force AF (0 disables; negative keeps the game's) |
| `d3d11.samplerLodBias` | F (−2.0…1.0) | 0.0 | Added to every sampler's LOD bias (clamped to that range) |

### 3.4 `d3d9.*` (also used by D3D8)

| Option | Type | Default | What it does |
|---|---|---|---|
| `d3d9.adapterGroups` | B | True | Report displays on one GPU as an adapter group (multihead devices) |
| `d3d9.allowDirectBufferMapping` | B | True | *Profile-only.* Allow mapping buffers directly |
| `d3d9.allowDiscard` | B | True | *Profile-only.* Honour `D3DLOCK_DISCARD` |
| `d3d9.cachedWriteOnlyBuffers` | B | False | Write-only DEFAULT-pool buffers in cached memory (games that read them) |
| `d3d9.clampNegativeLodBias` | B | False | As in D3D11 |
| `d3d9.countLosableResources` | B | True | Fail `Reset` while losable resources are alive (Windows behaviour) |
| `d3d9.customDeviceDesc` / `customDeviceId` / `customVendorId` | S | unset | ID and name spoofing |
| `d3d9.deferSurfaceCreation` | B | False | Surface at first present |
| `d3d9.deviceLocalConstantBuffers` | T | Auto | Stream constants into VRAM (Auto = discrete GPUs) |
| `d3d9.deviceLossOnFocusLoss` | B | False | Report device loss when losing focus in fullscreen |
| `d3d9.disableA8RT` | B | False | No A8 render targets |
| `d3d9.dpiAware` | B | True | Call `SetProcessDPIAware` at device creation |
| `d3d9.enumerateByDisplays` | B | True | One adapter per display (Windows) instead of per GPU |
| `d3d9.extraFrontbuffer` | B | False | Extra buffer so `GetFrontBufferData` works with 1-buffer swap chains |
| `d3d9.floatEmulation` | S | auto | `True` fast, `Strict` exact, `False` off, `Auto` per driver (chapter 06) |
| `d3d9.forceAspectRatio` | S | "" | Only expose modes of this ratio, e.g. `4:3` |
| `d3d9.forceDrawTimeBufferUpload` | B | False | *Profile-only.* Upload DEFAULT buffers at draw time (Source games writing after unlock) |
| `d3d9.forceRefreshRate` | I (Hz) | 0 | Only expose this refresh rate |
| `d3d9.forceSampleRateShading` | B | False | Per-sample shading with MSAA |
| `d3d9.forceSamplerTypeSpecConstants` | B | False | Resolve texture types dynamically (games binding wrong types) |
| `d3d9.hideAmdGpu` | T | Auto | Report AMD as NVIDIA |
| `d3d9.hideIntelGpu` | T | **True** | Report Intel as another vendor |
| `d3d9.hideNvidiaGpu` | T | Auto | Report NVIDIA as AMD (profiles only) |
| `d3d9.hideNvkGpu` | T | Auto | Same for NVK |
| `d3d9.ignoreDefaultBufferLockRange` | B | False | Treat DEFAULT-pool buffer locks as whole-buffer |
| `d3d9.lenientClear` | B | False | Use fast clears for "almost full" clears |
| `d3d9.maxAvailableMemory` | I (MiB) | 4096 | Value behind `GetAvailableTextureMem` |
| `d3d9.maxFrameLatency` | I (0–20) | 0 | Cap frames in flight |
| `d3d9.maxFrameRate` | I | 0 | Limiter for D3D8/9 (`dxvk.maxFrameRate` wins) |
| `d3d9.memoryTrackTest` | B | False | Fail allocations beyond `maxAvailableMemory` |
| `d3d9.modeCountCompatibility` | B | False | Expose only the desktop mode plus a few fallbacks (AquaNox games) |
| `d3d9.presentInterval` | I | -1 | Force the present interval |
| `d3d9.reproducibleCommandStream` | B | False | Deterministic submissions; also disables the 5 s hang timeout |
| `d3d9.samplerAnisotropy` | I | -1 | Force AF |
| `d3d9.samplerLodBias` | F | 0.0 | LOD bias offset (clamped −2…1) |
| `d3d9.seamlessCubes` | B | False | Seamless cube filtering (not D3D9-correct) |
| `d3d9.shaderModel` | I (0–3) | 3 | Reported shader model (D3D8 capped at 1) |
| `d3d9.supportCubeDepthFormats` | B | False | Allow depth formats on cube textures |
| `d3d9.supportDFFormats` | B | True | DF16/DF24 depth formats (off on NVIDIA) |
| `d3d9.supportX4R4G4B4` | B | True | Expose X4R4G4B4 |
| `d3d9.textureMemory` | I (MiB) | 100 | Address space for mapped shadow textures on 32-bit; 0 disables the limit |
| `d3d9.useD32forD24` | B | False | Use D32F for D24 formats (reproduce AMD behaviour) |
| `d3d9.useFP16` | T | False | FP16 for partial-precision instructions (Auto = GPUs without mulz) |

### 3.5 `d3d8.*`

| Option | Type | Default | What it does |
|---|---|---|---|
| `d3d8.forceLegacyBuffers` | B | False | Old-driver `D3DLOCK_DISCARD` semantics |
| `d3d8.forceVsDecl` | S | "" | Patch vertex declarations, `reg:type` pairs |
| `d3d8.placeP8InScratch` | B | False | Put P8 textures in SCRATCH |
| `d3d8.scaleDref` | I (bits) | 0 | Rescale depth texture coordinates (typically 24) |
| `d3d8.shadowPerspectiveDivide` | B | False | Projected coordinates for depth textures in stage 0 |
| `d3d8.textureUAFGuard` | B | False | *Profile-only.* Validate textures in `SetTexture` against use-after-free |

### 3.6 Options that no longer exist (seen in old guides)

`d3d11.dcSingleUseMode` (2.6), `d3d11.maxDynamicImageBufferSize`/`d3d11.maxImplicitDiscardSize` (2.5), `d3d11.zeroWorkgroupMemory` (2.7), `d3d11.longMad`/`d3d9.longMad` (2.4.1), `dxvk.maxChunkSize` (2.4.1), `dxgi.nvapiHack` (deprecated 2.3, replaced by `dxgi.hideNvidiaGpu`; no longer read since 2.3.1), `dxgi.tearFree`/`d3d9.tearFree` (2.3, replaced by `dxvk.tearFree`), `d3d9.forceSwapchainMSAA` (2.7), `d3d9.enableDialogMode` (2.5.2), `d3d9.noExplicitFrontBuffer` (2.2), `d3d9.alphaTestWiggleRoom` (2.0), `d3d11.apitraceMode` (1.10, replaced by `cachedDynamicResources`) **[doc]** (release notes). Setting them does nothing.

## 4. The HUD

`DXVK_HUD` (or `dxvk.hud`) takes a comma-separated list; `key=value` items are parameters **[doc]**:

| Item | Shows |
|---|---|
| `devinfo` | GPU name and driver version |
| `fps` | Frame rate |
| `frametimes` | Frame-time graph (GPU-computed) |
| `submissions` | Command buffers submitted per frame |
| `drawcalls` | Draw calls, dispatch calls, render passes and barriers per frame |
| `pipelines` | Graphics pipelines, graphics libraries, compute pipelines |
| `descriptors` | Descriptor pools and sets (legacy model) or descriptor heaps and usage (heap/buffer models) |
| `memory` | Allocated vs used per heap; D3D9 adds its texture-memory counter |
| `allocations` | Per-chunk occupancy map |
| `gpuload` | Estimated GPU load ("may be inaccurate") |
| `version` | DXVK version |
| `api` | Feature level / API (D3D9, D3D11) |
| `cs` | CS thread syncs and busy time |
| `compiler` | Shader compiler activity |
| `latency` | Approximate input latency (Reflex games) |
| `swvp` | D3D9: vertex processing mode and SWVP shader count |
| `scale=x` | HUD scale, clamped 0.25–4.0 |
| `opacity=y` | HUD opacity, clamped 0.1–1.0 |
| `1` | Same as `devinfo,fps` |
| `full` | Everything |

The README still lists `samplers` (a D3D9 count of sampler pairs); the item was removed from the code on 13 June 2025 (`5afe688`, released in 2.7) **[doc]** (documentation drift).

## 5. Ready-made snippets

```ini
# dxvk.conf next to the game (or DXVK_CONFIG="...;...")

# Cap at 30 FPS inside DXVK (DXVK 3.x; replaces DXVK_FRAME_RATE)
dxvk.maxFrameRate = 30

# Force VSync on for D3D10/11/12 games
dxgi.syncInterval = 1

# Hide the GPU vendor (pretend NVIDIA) for one game only
[Game.exe]
dxgi.customVendorId = 10de
```

These are configuration examples built from the rules above **[inferred]**; test any of them per game.
