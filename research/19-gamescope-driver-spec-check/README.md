# 19. Gamescope and the driver: which driver a Gamescope session runs, and four claims checked

15 Dec 2026. A task spec pasted on 15 Dec ("Fix Gamescope AdrenoTools Driver Shadowing, VKD3D-Proton 3.2 WaveSize(32) Crash, Overlay DLL Sync, and linker64 Leak") arrived cut off after its first required change ("### 2. Enforce `WRAPPER…"). It quoted four traces from the owner's runs (`2mgj`, `j6ph`, `2rpj`, `cfa5`). Those logs are not in the repository, so their lines enter here as [report]. Each claim was checked at its source. The answer is GameNative F7 patch 0084 ([kit/gamenative/README.md](../../kit/gamenative/README.md)). **Nothing here has run on the phone.**

## 1. Result first

- **Gamescope can run its own Turnip instead of the driver you picked.** Under Gamescope, GameNative's payload loads the driver itself. If it cannot load the one you picked, it falls back to the Turnip it ships, and by default it says nothing. In payloads before 20261212.2 this happens to every packaged Qualcomm driver. The F7 fork and the official 1.4.1 on the phone use payload 20261121.1. GameNative 1.4.2 uses 20261205.1, also before the fix. [doc]
- **On an Adreno phone a new container starts in Gamescope** (Edit container › Graphics › Display Server), in 1.4.1, 1.4.2 and today's master. [doc]
- **Under Gamescope the wrapper's settings do nothing,** Max Device Memory (`WRAPPER_VMEM_MAX_SIZE`) included, because the wrapper is not loaded. [doc]
- **The WaveSize(32) stop cannot be fixed on this phone.** The game's FidelityFX code asks for 32-wide waves; the Adreno runs only 64. The only route is to turn that FSR/FidelityFX off in the game. [doc] for the check, [report] for the game's line. *Overruled the same day by [report 20](../20-fsr-runner-wave-size/README.md): the F7 build of VKD3D-Proton 3.2 (`relax_wave_size`) runs such a shader at 64, at a correctness risk.*
- **Stale DirectX DLLs are real.** GameNative copies them again only when the picked name changes. [doc]
- **Patch 0084:**
  - says in the launch trace and in a notice which driver a Gamescope session asked for and which one ran;
  - has a one-start driver check;
  - offers one-tap X11 or Gamescope for a game;
  - carries Max Device Memory over to DXGI;
  - names the two known DirectX 12 stops and what to do about them;
  - copies DLLs again when they differ;
  - ends the processes earlier sessions left behind.

**For the owner, now.** If a game must run the driver you picked (a Qualcomm package such as `qcom-849`, or a Turnip you are testing), set Edit container › Graphics › **Display Server** › **X11** for that game. With patch 0084 you can also use Try a set-up (F7 tests) › **Gamescope and the driver…** › Use X11.

## 2. The claims, one by one

| Claim in the spec | What the sources say | Verdict |
|---|---|---|
| Gamescope loads its bundled Mesa 26.2.3 whatever `ADRENOTOOLS_DRIVER_PATH` says; the cause is `/files/gamescope/lib` first in `LD_LIBRARY_PATH` | The launcher sets `VK_ICD_FILENAMES` to the payload's `adrenotools_gamescope.aarch64.json` (`BionicProgramLauncherComponent.applyGamescopeEnv`). That ICD is gn-vkshim, which opens the picked driver itself through libadrenotools from `ADRENOTOOLS_DRIVER_PATH`, `ADRENOTOOLS_DRIVER_NAME` and `ADRENOTOOLS_HOOKS_PATH`. It falls back to the payload's `libvulkan_freedreno.so` only when that fails or the driver fails its gate (gamenative-drm `icd_shim/src/lib.rs`, `try_adrenotools` and `init_once`). Each of those lines is logged only with `GNDRM_LOG_VKSHIM=1`. The library path is how the fallback is found, not what overrides the pick | **Symptom confirmed, cause different**: a fallback inside the shim, silent by default |
| The Qualcomm package `qcom-849/vulkan.adreno.so` is ignored the same way | gamenative-drm #85 (`0834645`, 12 Dec), measured on an Odin 3 (Adreno 830) [8E]: the shim refused any driver with neither `VK_KHR_wayland_surface` nor `VK_EXT_headless_surface`, every packaged Qualcomm driver among them. Every process of the session, the game included, "fell through to the payload's Turnip", and "the container's driver choice did nothing at all, silently". GameNative #2613 (`1bcd8bd07`, 13 Dec) shipped it: payload 20261212.2 ran `qcom-849` to a title screen at 59–60 fps on an Odin 3 [8E]. 20261212.1 was built before #85 | **Confirmed**; fixed upstream in payload 20261212.2, not in the F7 fork (20261121.1) or 1.4.2 (20261205.1) |
| The Banners-AIO r2 Turnip is ignored too (VKD3D-Proton reports Mesa 26.2.3, heap 11,327 MiB) | A Banners-AIO v27 build would report a Mesa 27 version, so 26.2.3 is the payload's Turnip [inferred]. Why the shim refused it is not in the quoted lines; the shim's own log would say | **Likely fallback, reason unknown**: patch 0084's driver check reads it |
| With the System driver, VKD3D-Proton 3.2 stops with "Lacking support for single texel alignment" | VKD3D-Proton 3.2 (`device.c`) stops device creation unless the driver reports single-texel alignment for storage and uniform texel buffers. Under Gamescope with no adrenotools driver, the shim drives the system Qualcomm driver through its WSI proxy | **Confirmed as a VKD3D-Proton requirement** that this path does not meet |
| Gamescope bypasses `WRAPPER_VMEM_MAX_SIZE=4096` and 64 KB GPU VA alignment ("Requested alignment of 10000, but got GPU VA of 401e4ea000") | The wrapper is not loaded under Gamescope, so no `WRAPPER_*` setting reaches it. The shim reads only `WRAPPER_DEVICE_NAME`, `WRAPPER_DEVICE_ID`, `WRAPPER_VENDOR_ID` and `WRAPPER_MAX_IMAGE_COUNT` (`placed.rs`, `proxy.rs`). The alignment line is VKD3D-Proton's `FIXME_ONCE` in `memory.c`, a warning that does not stop the game | **Memory: confirmed. Alignment: a warning, not a failure** |
| VKD3D-Proton 3.2 rejects `[WaveSize(32)]` from `amd_fidelityfx_loader_xbox` ("Required WaveSize range [32, 32], but supported range is [64, 64]"), then the game crashes | VKD3D-Proton 3.2 refuses a compute shader whose WaveSize range lies outside the device's `minSubgroupSize`–`maxSubgroupSize` (`device.c`, the meta check). The one exception is a 32-thread group. An Adreno runs 64- or 128-wide waves, never 32. *Corrected 15 Dec 2026 by [report 21](../21-gamescope-payload-and-wave32/README.md): Banners' A8xx Turnip offers 32-wide waves; and the 32-thread exception applies only where VKD3D-Proton's wave32 quirk is set.* The loader's name says it is an Xbox build of AMD FidelityFX, which can assume 32-wide waves | **Confirmed; no driver or VKD3D setting fixes it.** Turn the game's FSR/FidelityFX off |
| Stale `d3d12.dll` / `d3d12core.dll` stay in per-game overlays while the version string (`3.2-0`) is unchanged | `XServerScreen.kt`: the DLLs are copied again only when `vkd3d-<version>` or `dxvk-<version>` differs from the container's stored name, or the container variant or Wine changes | **Confirmed** |
| Orphaned `linker64` processes pile up (15 by launch 12) | Every guest program, and Gamescope, runs through `/system/bin/linker64`. A process whose parent ended is re-parented to init. Nothing in the app ends such leftovers | **Plausible; not measured here** |

## 3. What patch 0084 does

Try a set-up (F7 tests) › **Gamescope and the driver…** (every game):

- **Driver check for the next start.** That one start turns on the shim's own log (`GNDRM_LOG_VKSHIM=1`). The log writes lines every frame, so the start is slower, and the check turns itself off afterwards.
- **Use X11 for this game.** Your driver always loads; Gamescope's upscaling and HDR go. **Use Gamescope** sets it back. Both are the same setting as Edit container › Graphics › Display Server.
- **The last start's driver line.**

On every Gamescope start, the launch trace gets these lines:

- `F7 gamescope`: the payload, the driver asked for with its full path (spaces and brackets included), whether its file is on the phone, the prediction, and the wrapper settings that do nothing.
- `F7 gamescope driver`: one verdict. Either `gn-vkshim: loaded custom driver '<path>' -> <driver>`, or `FALLBACK: …` with the shim's reason, or which driver DXVK or VKD3D-Proton saw.

A notice comes before the start when the known refusal applies (a Qualcomm package on this payload). Another comes during the session when the driver that ran surely is not the one asked for. Max Device Memory is carried over to `DXVK_CONFIG` `dxgi.maxDeviceMemory`: that changes what the game sees, not the heap. The two known DirectX 12 stops above each get a trace line and a notice that says what to do.

Two jobs happen at every start, Gamescope or not:

- The DirectX DLLs are copied again when the container's `d3d12.dll`, `d3d12core.dll`, `dxgi.dll` or `d3d11.dll` differ by SHA-256 from the picked package's, or when a built-in archive comes from another app build.
- Processes earlier sessions left behind are ended: those run through linker64 whose parent is gone, never a shader-cache replay. SIGTERM goes first, so a wineserver can write its registry, then SIGKILL.

**What it does not do:**

- It does not change the shim. Shim fixes need payload 20261212.2 or later and its matching daemon library, `libgamenative_drm.so`, from GameNative #2613. Taking those means carrying GameNative's upscaler changes (#2554, #2567), which touch the same library: a move of the fork's base (report 18, AOL3). *Corrected 15 Dec 2026 by [report 21](../21-gamescope-payload-and-wave32/README.md): patch 0086 brings payload 20261213.3 and its library in without that.*
- It cannot make an Adreno run 32-wide waves. *Corrected 15 Dec 2026: a Banners A8xx Turnip does offer them (report 21).*

## 4. What the 2 Dec probe may have run on

The DirectX 12 probe of 2 Dec (chain D8.27) ran in the official 1.4.1. In that app a new container on this phone defaults to Gamescope with payload 20261121.1. The probe's record names the Wrapper and V30 "as recorded; the file names no driver", and its DXVK saw a heap of 11,327 MB (D14.15). The traces quoted in this spec show the same 11,327 MiB under the payload's Turnip. Two readings fit:

- the probe ran under X11 on V30, which is what was recorded;
- or it ran under Gamescope on whichever Turnip the shim loaded.

Nothing recorded tells them apart [inferred]. The next DirectX 12 run should write its Display Server down, and patch 0084's trace line does.

## 5. Sources

- GameNative (`utkarshdalal/GameNative`):
  - `master` `4129f1902` (14 Dec);
  - tags `v1.4.1` and `v1.4.2` (`GamescopePayload.kt`, `Container.defaultDisplayServer`);
  - commit `1bcd8bd07` (#2613, 13 Dec);
  - the F7 fork's base `c1dc119` (`BionicProgramLauncherComponent.applyGamescopeEnv`, `XServerScreen.kt`, `AdrenotoolsManager.setDriverById`).
- gamenative-drm (`GameNative/gamenative-drm`, GPL-3.0):
  - `master` `38a73dc` (14 Dec): `icd_shim/src/lib.rs`, `placed.rs` and `proxy.rs`;
  - `8f31cbd` (21 Nov), the shim source nearest the fork's payload (build stamp 202611211628) [inferred];
  - `0834645` (#85) and `f043cf5` (#88).
- VKD3D-Proton `v3.2` (`HansKristian-Work/vkd3d-proton`): `libs/vkd3d/device.c` (single-texel alignment, the WaveSize meta check), `libs/vkd3d/state.c` (subgroup size choice), `libs/vkd3d/memory.c` (the alignment `FIXME_ONCE`).
- The owner's traces `2mgj`, `j6ph`, `2rpj` and `cfa5`, as quoted in the spec [report]; not in the repository.
