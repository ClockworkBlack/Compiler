# DXVK 11: the DXGI implementation (adapters, vendor spoofing, memory reports, outputs, swap chains)

> Compiled on 2 December 2026 from DXVK `master` at `736e80b`: `src/dxgi/*` (27 files, ~6,800 lines: `dxgi_factory`, `dxgi_adapter`, `dxgi_output`, `dxgi_swapchain`, `dxgi_options`, `dxgi_monitor`, `dxgi_interfaces.h`), `src/wsi/*`, app profiles, and release notes 2.1, 2.3, 2.3.1, 2.4.1, 2.5, 3.0, 3.0.2, 3.1, 3.1.1. **[doc]** unless labelled.

## The short version

- **DXVK's `dxgi.dll` is the hub:** it enumerates Vulkan devices as DXGI adapters, reports monitors and modes, and hosts swap chains for **both D3D11 (DXVK) and D3D12 (vkd3d-proton)**; Proton runs vkd3d-proton on top of DXVK's DXGI, which is why app profiles have a "D3D12 games" section **[doc]**.
- **What a game sees is edited on purpose:** NVIDIA GPUs are reported as an **AMD RX 6700 XT** unless NVAPI is enabled (`DXVK_ENABLE_NVAPI=1`); Intel can be hidden when an old XeSS is loaded; profiles change vendor/device IDs for dozens of games **[doc]**.
- **Memory numbers are edited too:** never an exact power of two above 4 GiB (minus 32 MiB), an integrated GPU next to a dGPU reports only 512 MiB "dedicated", 32-bit processes see at most 3 GiB, and `dxgi.maxDeviceMemory` lowers the report further. None of this changes what DXVK may allocate **[doc]**.
- **Adreno/Qualcomm GPUs are reported as they are** (vendor 0x5143): the hide rules only cover NVIDIA, NVK, AMD and Intel **[doc]** + **[inferred]** (no rule matches another vendor).

## 1. Factories, adapters, devices

- `CreateDXGIFactory*` builds a `DxgiFactory` holding a `DxvkInstance` (chapter 03). Since 3.0.2 DXVK works around games that create a new factory **every frame** (Dying Light: The Beast with FSR), which used to be expensive **[doc]**.
- Each compatible `DxvkAdapter` becomes a `DxgiAdapter` (`IDXGIAdapter4`). Since 2.7 adapters that fail DXVK's requirements are not listed at all, which can stop crashes on systems with an outdated driver or an unsupported integrated GPU **[doc]**.
- `CheckInterfaceSupport` accepts `IDXGIDevice`, `ID3D10Device`, `ID3D10Device1` and returns a **UMD version** of `35.0.x.y`: for NVIDIA `0x0013270f` (decodes to public driver "999.99" in the way games compute it), for others `0xffffffff`. 2.4.1 fixed Hunt: Showdown crashing on a too-high reported version **[doc]**.
- `QueryVideoMemoryInfo` reports DXVK's per-heap budget and usage (from `VK_EXT_memory_budget`); `RegisterVideoMemoryBudgetChangeNotificationEvent` starts the `dxvk-adapter-N` thread, which polls every 1.5 s **[doc]**.
- DXVK-private interfaces: `IDXGIDXVKAdapter` (get the `DxvkAdapter`), `IDXGIDXVKDevice`, `IDXGIVkInteropFactory`/`1`, `IDXGIVkInteropAdapter`, `IDXGIVkInteropDevice`/`1`, `IDXGIVkInteropSurface`, `IDXGIVkInteropBuffer`, `IDXGIVkMonitorInfo` (shared monitor state with D3D9), `IDXGIVkSurfaceFactory`, `IDXGIVkSwapChain` 0–3, `IDXGIVkSwapChainFactory` **[doc]**.

## 2. Vendor and device ID reporting

`DxgiAdapter::GetAdapterDesc()` **[doc]**:

1. `dxgi.customVendorId`/`dxgi.customDeviceId` (four hex digits) replace the IDs outright; `dxgi.customDeviceDesc` replaces the name.
2. Otherwise, decide whether to **hide** the real vendor:
   - **NVIDIA proprietary:** hidden if `dxgi.hideNvidiaGpu` resolves true. Its default is "hide unless `DXVK_ENABLE_NVAPI=1`" (Proton sets that when NVAPI is enabled). Rationale in `dxvk.conf`: NVIDIA-specific paths, "especially Unreal Engine", crash or run slowly without NVAPI.
   - **NVK** (NVIDIA hardware on Mesa): `dxgi.hideNvkGpu`, defaulting to the NVIDIA decision.
   - **AMD:** only if `dxgi.hideAmdGpu = True` (profiles for games with AGS trouble).
   - **Intel:** if `dxgi.hideIntelGpu = True`, or automatically when the process has loaded `libxess.dll`/`libxess_dx11.dll` that is not Wine's builtin and older than **2.0.2.68**, because some XeSS versions crash under Proton on Intel GPUs for lack of Intel's interfaces. 3.0 stopped spoofing for XeSS 2 games.
3. A hidden GPU is reported as **AMD Radeon RX 6700 XT** (`1002:73df`), or, if AMD is also hidden, **NVIDIA RTX 3060** (`10de:2487`), or `dead:beef` if both are hidden. The log says `DXGI: Hiding actual GPU, reporting: …`.

D3D9 has its own parallel options (`d3d9.hide*Gpu`, `d3d9.custom*`), where hiding Intel defaults to **true**, to get around restrictions games apply to early Intel integrated GPUs (chapter 12) **[doc]**.

**On a Qualcomm GPU** none of the hide branches can trigger, so games see vendor `0x5143` and the Vulkan device name (e.g. "Turnip Adreno (TM) 830") unless `dxgi.customVendorId` is set. Games with vendor whitelists or "unknown GPU" warnings need that option **[inferred]** from the code above.

## 3. Memory reporting

Also in `GetAdapterDesc()` **[doc]**:

- Dedicated video memory = the largest device-local heap; shared system memory = the sum of the non-local heaps. If there is no non-local heap (some integrated GPUs, UMA devices such as phones), shared memory is set equal to device memory, because some games fail when it reads zero.
- An **integrated GPU linked to a discrete GPU** reports its memory as shared and only **512 MiB** as dedicated, so games that pick the adapter with the most VRAM pick the dGPU; on a system with only an iGPU (Steam Deck) memory is reported normally.
- Values that are an exact multiple of 4 GiB have **32 MiB subtracted**, because some games mishandle such exact sizes (2.4.1 fixed misbehaviour with power-of-two VRAM).
- `dxgi.maxDeviceMemory`/`dxgi.maxSharedMemory` (MiB) cap the reported values; profiles use this for texture-streaming bugs (e.g. games that misbehave with ≥ 4 GiB).
- **32-bit processes** clamp both values to `0xC0000000` (3 GiB), because DXGI returns a 32-bit `SIZE_T` there.
- The LUID comes from Vulkan when valid.

## 4. Outputs, monitors and modes

- Outputs come from the WSI layer (`wsi::enumMonitors`), with EDID parsed by libdisplay-info for names, HDR metadata and colour primaries; HDR colour space reporting is in chapter 09 **[doc]**.
- Mode lists come from the WSI: on Wine/Windows `EnumDisplaySettingsW` for the monitor (so under Proton, the modes Wine/Proton choose to report), on native builds the SDL/GLFW/XCB/Wayland backend. DXVK filters and sorts them; since 2.5 they are **ordered by refresh rate** to match wined3d and stop games picking the wrong mode. `dxgi.forceRefreshRate` exposes only one refresh rate **[doc]**.
- "Exclusive" mode changes are emulated under Wine; the requested mode's refresh rate feeds the automatic frame limiter (chapter 09) **[doc]**.
- Monitor state (gamma ramps, current mode, colour space) is shared between DXGI and D3D9 swap chains through `IDXGIVkMonitorInfo` **[doc]**.

## 5. Swap chains

**Architecture** **[doc]**:

- `DxgiFactory::CreateSwapChainForHwnd` asks the device for `IDXGIVkSwapChainFactory`. D3D11 devices implement it (creating a `D3D11SwapChain`, which owns the `Presenter` and blitter); vkd3d-proton's command queue implements it too. DXGI then wraps the result in a generic `DxgiSwapChain` (`IDXGISwapChain4`) that handles window and fullscreen logic, frame-rate targets and statistics. Devices without the interface get `DXGI_ERROR_UNSUPPORTED`.
- Since 2.1 this layering requires vkd3d-proton 2.8 or newer; older versions stop working **[doc]**.

**Features and fixes worth knowing** **[doc]**:

- Flip and blit models, all `DXGI_SWAP_EFFECT`s including **SEQUENTIAL** (2.5), frame-latency waitable objects, `SetMaximumFrameLatency`, `GetFrameStatistics` (improved in 2.0 and 2.3; still inexact with multiple displays or VRR).
- **`Present1` dirty rectangles → `VK_KHR_incremental_present`** (3.1; fixes VirtualDJ's UI and helps launchers such as Ubisoft Connect).
- **`DXGI_SCALING_NONE` and `SetBackgroundColor`** (3.1.1; "reportedly fixes some Adobe software").
- **Composition swap chains:** DXVK does not implement DirectComposition. `dxgi.enableDummyCompositionSwapchain` makes `CreateSwapChainForComposition` succeed with a dummy window for games that need it (profiles: Assassin's Creed Shadows, Anno 117), while others need it to fail.
- **HDR:** `SetColorSpace1`, `CheckColorSpaceSupport`, `SetHDRMetaData` (chapter 09).
- **Hot-patchable entry points:** overlays and mods hook DXGI swap-chain methods. 3.1 improved compatibility (PRs #5846, #5851); in Aug–Nov 2026 the `DXVK_HOTPATCHABLE` marker was extended to the swap-chain dispatcher and, on **ARM64EC**, mapped to the `hybrid_patchable` attribute, so hooks work in arm64ec Proton (Shrek 2 Remastered; a gcc-mingw bug with `ms_hook_prologue` on vtable entries broke Deadlock). The commit suggests "switching over to llvm-mingw entirely" **[doc]**.
- `dxgi.syncInterval` overrides `Present`'s sync interval, for D3D12 games too (2.3.1) **[doc]**.

## 6. DXGI options at a glance

| Option | Default | Use |
|---|---|---|
| `dxgi.customVendorId`, `dxgi.customDeviceId`, `dxgi.customDeviceDesc` | unset | Spoof IDs/name |
| `dxgi.hideNvidiaGpu`, `dxgi.hideNvkGpu`, `dxgi.hideAmdGpu`, `dxgi.hideIntelGpu` | Auto | Vendor hiding (section 2) |
| `dxgi.maxDeviceMemory`, `dxgi.maxSharedMemory` | 0 (no cap) | Reported memory caps in MiB |
| `dxgi.maxFrameLatency` | 0 (app decides) | Cap on frames in flight (D3D10/11) |
| `dxgi.maxFrameRate` | 0 | Limiter (chapter 09); `dxvk.maxFrameRate` wins |
| `dxgi.syncInterval` | -1 (app decides) | Force VSync on/off/interval |
| `dxgi.forceRefreshRate` | 0 | Show only one refresh rate |
| `dxgi.deferSurfaceCreation` | False | Create the Vulkan surface at first present |
| `dxgi.enableHDR` | `DXVK_HDR == 1` | Expose HDR10 |
| `dxgi.enableUe4Workarounds` | False | Treat the game as UE4 for the HDR guard |
| `dxgi.enableDummyCompositionSwapchain` | False | Fake composition swap chains |

Full descriptions of every option, including D3D9 and core ones, are in [chapter 13](13-configuration-reference.md) **[doc]**.
