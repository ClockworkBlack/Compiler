# DXVK 16: getting DXVK into a game (Wine prefixes, Proton, launchers, Windows)

> Compiled on 2 December 2026 from DXVK's README and wiki (Home, Driver-support, Windows, Configuration), release notes 1.6, 2.0–3.2, the Proton repository (`proton_10.0` `.gitmodules`; `proton_11.0` at `e78e123`, 19 Nov 2026), and DXVK's `proton-11` branch. **[doc]** unless labelled.

## The short version

- **Manual install:** copy the DLLs into the prefix's `system32`/`syswow64` and set **native** overrides for `d3d8`, `d3d9`, `d3d10core`, `d3d11`, `dxgi`; undo with `wineboot -u`. The helper script `setup_dxvk.sh` was removed in 2.1 **[doc]**.
- **Proton ships upstream DXVK, not a Valve fork.** Proton 10.0 pins `doitsujin/dxvk` directly; **Proton 11.0 pins upstream's `proton-11` branch**, which is a February 2026 snapshot of master (between 2.7.1 and 3.0) plus 56 cherry-picked fixes up to 24 Nov 2026 **[doc]**.
- **That Proton 11 DXVK is "2.7.1+" in its version files** but already has dxbc-spirv for D3D10/11, descriptor heaps, the IR shader cache and the D3D9 fixed-function ubershaders (Sep 2025), while D3D9 shader-model 1–3 shaders still go through the old DXSO compiler **[doc]** (contents of the branch).
- **Windows is unsupported** but works on clean systems; exclusive fullscreen is off by default, overlays and vendor libraries are frequent troublemakers **[doc]**.
- **Replacing D3D DLLs can get accounts banned** in online games (README); anti-virus tools have flagged DXVK's 32-bit builds (3.0.2, 3.1.1 notes) **[doc]**.

## 1. Which DLLs an API needs

| API | DLLs from DXVK | From Wine |
|---|---|---|
| D3D8 | `d3d8.dll` + `d3d9.dll` | — |
| D3D9 | `d3d9.dll` | — |
| D3D10 | `d3d10core.dll`, `d3d11.dll`, `dxgi.dll` | `d3d10.dll`, `d3d10_1.dll` (Effects framework, reflection) |
| D3D11 | `d3d11.dll`, `dxgi.dll` | — |
| D3D12 | `dxgi.dll` (in Proton) | `d3d12.dll`, `d3d12core.dll` from **vkd3d-proton** |

From the README **[doc]**. The D3D12 row reflects Proton's packaging, where vkd3d-proton uses DXVK's DXGI (chapter 11) **[doc]**.

## 2. A plain Wine prefix

```sh
export WINEPREFIX=/path/to/prefix
cp x64/*.dll "$WINEPREFIX/drive_c/windows/system32"
cp x32/*.dll "$WINEPREFIX/drive_c/windows/syswow64"
winecfg   # Libraries tab: add native overrides for d3d8, d3d9, d3d10core, d3d11, dxgi
```

For a pure 32-bit prefix, the `x32` DLLs go to `system32`. Verify with `DXVK_HUD=1` (if the HUD shows, DXVK is active; otherwise wined3d is). Remove by deleting the DLLs and overrides and running `wineboot -u` **[doc]**.

Wine requirements: winevulkan from **Wine 10.1** (wiki) / Wine **10.0+** (README). DXVK loads `winevulkan.dll` directly where possible (since 2.1) **[doc]**.

Logs under Wine go to **stderr** (since 2.2 no log files unless `DXVK_LOG_PATH` is set); run `wine game.exe > game.log 2>&1` to capture them **[doc]**.

## 3. Proton

- **Which DXVK:** Proton's `.gitmodules` points at `https://github.com/doitsujin/dxvk.git`. In `proton_11.0` the submodule is at `4ea31ab` on upstream's **`proton-11`** branch; the branch's merge base with master is `3731c2f` (9 Feb 2026), and it carries 56 commits cherry-picked until 24 Nov 2026 (`05c7689`, which turns compute mip generation off on NVIDIA). Proton's pin sits 3 commits behind that tip, because Proton's last update (19 Nov) came before them. Its `RELEASE` and `meson.build` still say **2.7.1** **[doc]**.
- **What that DXVK contains:** `subprojects/dxbc-spirv` (D3D10/11 via the new compiler), `dxvk_descriptor_heap.cpp`, `dxvk_shader_cache.cpp`, the GLSL fixed-function ubershaders, no state cache; but `src/dxso` is still present and `d3d9_fixed_function.cpp` still holds the older generator (3,016 lines against 149 on master), so **D3D9 shaders in Proton 11 use the legacy compiler**, unlike DXVK 3.0+ **[doc]**.
- Upstream also keeps `v2.6.x` and `v3.0.x` maintenance branches and an older `proton-9.0-4` branch **[doc]**.
- **Useful Proton switches** **[doc]** (DXVK wiki and README): `PROTON_USE_WINED3D=1` (use wined3d instead of DXVK, used when tracing with apitrace), `PROTON_ENABLE_NVAPI=1` (dxvk-nvapi; makes DXVK stop hiding NVIDIA GPUs through `DXVK_ENABLE_NVAPI`), `PROTON_LOG=1` (writes `steam-<appid>.log`, what bug reports ask for). All `DXVK_*` variables pass through.
- **Version couplings** from release notes **[doc]**: DXVK 2.1+ needs **vkd3d-proton ≥ 2.8**; D3D11On12 (2.2) needs vkd3d-proton `26c4fed`+; dxvk-nvapi before `ac00a42` broke Red Dead Redemption 2 with DXVK 2.1; NVAPI-driven HDR (2.3) needs dxvk-nvapi `c3a1c48`+; Reflex (2.6) needed Proton Experimental at the time.

## 4. Launchers

Steam Play, Lutris, Bottles and Heroic install and configure DXVK themselves (README). Android front ends (Winlator forks, GameNative) ship DXVK as selectable "WCP" packages and pass options through environment variables; chapter 20 covers them **[doc]** + **[report]**.

## 5. Windows

The wiki's Windows page **[doc]**:

- **Not officially supported**; many issues are outside DXVK's control. Put DLLs **next to the game's executable**, never into `System32`/`SysWOW64`, which the wiki says will break Windows. Some games load system DLLs only; `DevOverride` in the registry can redirect them, at your own risk.
- **Exclusive fullscreen** is blocked by default (since 2.5.2) to avoid alt-tab and GDI problems; `dxvk.allowFse = True` re-enables it for VRR/HDR (2.5.3). Prefer borderless fullscreen.
- **Overlays and hooks** often break DXVK: Steam/Epic/Uplay/Origin overlays, GeForce Experience, RivaTuner (a Vulkan layer even when idle), OBS, Bandicam, FiveM. 3.1 improved compatibility with overlays that hook DXGI.
- **Vendor libraries** (AMD AGS, NVAPI) talk to the native D3D11 driver and fail with DXVK objects; games without fallbacks crash.
- **Drivers:** AMD and Intel Windows drivers are not tested; NVIDIA shares its Vulkan driver with Linux. AMD's Windows driver on RDNA1/2 lacks newer features and is stuck on the slow legacy binding model, so 3.0 advises staying on 2.x there; 3.2 also disabled descriptor heaps on AMD's Windows driver for all GPUs.
- **Dozen** (Microsoft's Vulkan-on-D3D12 layer for Qualcomm Windows devices, from the "OpenCL, OpenGL & Vulkan Compatibility Pack") cannot run DXVK and can interfere on systems with real Vulkan drivers.
- **D3D12 games** that also create D3D11 devices need vkd3d-proton alongside DXVK on Windows.
- **Windows 7/8.1** reports are ignored.

## 6. Checking what is actually running

1. `DXVK_HUD=devinfo,version,api` (or `1`) on screen **[doc]**.
2. The log's first lines: `Game:`, `DXVK: v…`, `Build: …`, the effective configuration, every Vulkan device with any `Skipping:` reason, `Binding model: …`, and the presenter's present mode and frame-limiter lines **[doc]**.
3. A Proton log (`PROTON_LOG=1`) contains the same DXVK lines interleaved with Wine's **[doc]**.
