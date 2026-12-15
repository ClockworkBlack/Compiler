# 15 Dec: which driver a Gamescope session runs, Max Device Memory under Gamescope, WaveSize 32, stale DirectX DLLs

Facts from [report 19](../../research/19-gamescope-driver-spec-check/README.md), in the chain's form. Staged, not in the chain. IDs use a GS prefix (GSD data, GSL logic, GSO open items).

**Result first.**
- Under Gamescope, GameNative's payload loads the picked driver itself. When it cannot, it runs its own Turnip, silently by default.
- Every packaged Qualcomm driver is refused in payloads before 20261212.2. The F7 fork and the official 1.4.1 use 20261121.1.
- New containers on an Adreno phone start in Gamescope.
- GameNative F7 patch 0084 says which driver ran, offers X11 per game, re-copies stale DirectX DLLs and ends leftover processes. Compiled and rule-tested; not run on the phone.

## Data

| ID | Data | Label | Source | Belongs to |
|---|---|---|---|---|
| GSD1 | `Container.defaultDisplayServer` gives Gamescope on any Adreno GPU at API 29 or more, and X11 otherwise, in GameNative `v1.4.1`, `v1.4.2`, `master` `4129f1902` and the F7 base `c1dc119`: a new container on this phone starts in Gamescope (Edit container › Graphics › Display Server). Read at the source | [doc] | [report 19](../../research/19-gamescope-driver-spec-check/README.md), section 1 | link 17 (settings: a default not recorded before) |
| GSD2 | In Gamescope mode the launcher sets `VK_ICD_FILENAMES` to the payload's `adrenotools_gamescope.aarch64.json` (gn-vkshim) and puts the payload's `lib` first in `LD_LIBRARY_PATH` (`BionicProgramLauncherComponent.applyGamescopeEnv`). The wrapper ICD is not loaded. The shim reads of the wrapper's settings only `WRAPPER_DEVICE_NAME`, `WRAPPER_DEVICE_ID`, `WRAPPER_VENDOR_ID` and `WRAPPER_MAX_IMAGE_COUNT`, so Max Device Memory (`WRAPPER_VMEM_MAX_SIZE`), BCn emulation, the extension blocklist and the Vulkan version do nothing there. Read at the source | [doc] | [report 19](../../research/19-gamescope-driver-spec-check/README.md), section 2 | link 17; link 12 (driver loading) |
| GSD3 | gn-vkshim opens the picked driver through libadrenotools (`ADRENOTOOLS_DRIVER_PATH`, `ADRENOTOOLS_DRIVER_NAME`, `ADRENOTOOLS_HOOKS_PATH`). When that fails, or the driver fails its gate, it loads the payload's own `libvulkan_freedreno.so`, a Turnip build. In the shim source of 21 Nov (`8f31cbd`) every one of these decision lines is written only with `GNDRM_LOG_VKSHIM=1`, a log that also writes lines every frame. Read at the source | [doc] | [report 19](../../research/19-gamescope-driver-spec-check/README.md), section 2 | link 12 |
| GSD4 | gamenative-drm #85 (`0834645`, 12 Dec), measured on an Odin 3 (Adreno 830): the shim refused a driver with neither `VK_KHR_wayland_surface` nor `VK_EXT_headless_surface`, as every packaged Qualcomm driver is (`qcom-849`, `vulkan.adreno.so`). Every process of the session, the game included, then ran the payload's Turnip while the container named the Qualcomm driver. GameNative #2613 (`1bcd8bd07`, 13 Dec): payload 20261212.2 ran `qcom-849` to a title screen at 59–60 fps on an Odin 3; 20261212.1 was built before #85. Payloads: F7 fork and `v1.4.1` 20261121.1, `v1.4.2` 20261205.1, `master` 20261213.3 | [8E] | [report 19](../../research/19-gamescope-driver-spec-check/README.md), section 2 | link 12; link 16 (what 1.4.2 and master bring) |
| GSD5 | VKD3D-Proton 3.2 refuses a compute shader whose `[WaveSize]` range lies outside the device's subgroup sizes (`device.c`; the only exception is a 32-thread group asking for 32, and only where the wave32 quirk is set: GPD3), and refuses to make a device without single-texel alignment for storage and uniform texel buffers. Its "Requested alignment of …, but got GPU VA of …" is a one-time warning (`memory.c`, `FIXME_ONCE`), not a stop. Read at the source | [doc] | [report 19](../../research/19-gamescope-driver-spec-check/README.md), section 2 | link 15 |
| GSD6 | The owner's traces as quoted in the 15 Dec spec, not in the repository: under Gamescope with Banners-AIO v27.0.0 r2 or `qcom-849` picked, VKD3D-Proton reported "turnip Mesa driver 26.2.3" and a heap of 11,327 MiB. With System it reported the shim's proxy over Qualcomm 0.800.39 and stopped with "Lacking support for single texel alignment". A runner's `amd_fidelityfx_loader_xbox` stopped at "Required WaveSize range [32, 32], but supported range is [64, 64]", then the game crashed at `ntdll.dll+0xdb3d8`. 15 `linker64` processes were left by launch 12 | [report] | [report 19](../../research/19-gamescope-driver-spec-check/README.md), section 2 | link 12; link 15 |
| GSD7 | `XServerScreen.kt` copies the DirectX DLLs again only when the picked `vkd3d-<version>` or `dxvk-<version>` differs from the container's stored name, or the container variant or Wine changes. Read at the source | [doc] | [report 19](../../research/19-gamescope-driver-spec-check/README.md), section 2 | link 16 |
| GSD8 | GameNative F7 patch 0084 (15 Dec) adds Try a set-up (F7 tests) › **Gamescope and the driver…**: a one-start driver check (`GNDRM_LOG_VKSHIM=1`), Use X11 or Gamescope for the game, and the last start's driver line. On a Gamescope start it writes the driver asked for (full path) and a verdict line, gives notices before a known refusal and after a fallback, and carries Max Device Memory to `DXVK_CONFIG` `dxgi.maxDeviceMemory`. On every start it names the WaveSize-32 and single-texel stops with what to do, copies the DirectX DLLs again when they differ by SHA-256 from the package's, and ends orphaned linker64 processes. All 84 patches apply on `c1dc119`; the app compiles; 19 rule tests pass. Not run on the phone | [doc] | [kit/gamenative/README.md](../../kit/gamenative/README.md), patch 0084 | link 16 (builds) |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|
| GSL1 | On this phone a container left at its default runs Gamescope, and with a Qualcomm package picked it ran the payload's Turnip, in the F7 app and the official 1.4.1 alike. Any driver A/B must set Display Server to X11 first, or read the driver check, or the two arms may run the same driver | GSD1, GSD3, GSD4 | link 12 (O12.2's driver A/B); link 17 |
| GSL2 | Under Gamescope the wrapper's memory cap is gone: a DirectX 12 game sees the driver's 11,327 MiB heap. Patch 0084's `dxgi.maxDeviceMemory` changes only what DXGI reports [inferred] | GSD2, GSD6 | link 14; link 15 |
| GSL3 | The 2 Dec DirectX 12 probe (D8.27) ran in 1.4.1, where a new container defaults to Gamescope; its record names no Display Server, and its DXVK heap of 11,327 MB (D14.15) is also what the payload's Turnip reports. So the probe's driver was V30 under X11, or whichever Turnip the shim loaded under Gamescope: not decided [inferred] | GSD1, GSD4, GSD6, D8.27, D14.15 | link 8; link 15 |
| GSL4 | A shader that demands 32-wide waves cannot run on an Adreno under VKD3D-Proton 3.2; the only route is the game's own setting (its FSR/FidelityFX off). **Replaced by FRL2** for the F7 build | GSD5, GSD6 | link 15 |

## Open items

| ID | What it needs | What we expect, and why |
|---|---|---|
| GSO1 | One start of a DirectX 12 game with patch 0084's driver check on, under Gamescope, with Banners-AIO r2 picked | The shim's lines say why it fell back. Expected: a gate or open failure that the 20261212.2+ shims no longer have, as #85 and #88 changed the gate and the fallback report (GSD4) |
| GSO2 | Record Display Server with every DirectX 12 run (patch 0084's `F7 gamescope` line does this on Gamescope; X11 shows as its absence) | Decides GSL3 for future runs |
