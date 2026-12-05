# kit/wine, link 15: running the DirectX 12 probe in GameNative

> **Slice:** `kit-wine-link15` · **Prefix:** `NY` · **Sections:** 1 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 3 of 4 data lines (marked `src` or `repo`)

The probe's code shows that `/quiet` skips the present test too, which the README does not say: a quiet run gives no presentation result. The rest is where the probe's files land: its report in `Download/F7`, and, on F7 Wine 7014, vkd3d-proton's and DXVK's warnings for the probe itself, because patch 0011 lists `f7d3d12probe.exe` beside the two GTA V programs (D8.41 names only those). The custom-game route is the README's own, not checked in GameNative's code.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| Run it in GameNative | [d3d12probe README](../../kit/wine/tools/d3d12probe/README.md), "Run it in GameNative" | NYD1, NYD2, NYD3, NYD4 | D8.27 (60 presents a second), D8.41, S15.12 |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| NYD1 | The probe runs in GameNative as a custom game: a folder `F7probe` in Android's Download folder holding only `f7d3d12probe.exe`, then GameNative › Library › **Add custom game** (the + button) › pick `Download/F7probe`, then Edit container for Wine Version, DX Wrapper VKD3D, VKD3D Version and Feature Level, Graphics Driver and Version, and the FEXCore preset (the kit's README and ENHANCED.md give the same path; not checked in GameNative's code) | [doc] | report | [d3d12probe README](../../kit/wine/tools/d3d12probe/README.md), "Run it in GameNative" | link 17; adds to S15.12 |
| NYD2 | The probe writes its report to `d3d12-probe.txt` next to the program and to `D:\F7\d3d12-probe.txt`, which is `Download/F7` under GameNative (`f7d3d12probe.c`, the report paths and the source's header) | [doc] | repo | [d3d12probe README](../../kit/wine/tools/d3d12probe/README.md), "Run it in GameNative" | link 15; adds to D8.27 |
| NYD3 | F7 Wine's patch 0011 (package 7014) gives the programs in `WINE_F7_GFXLOG`, by default `GTA5.exe`, `GTA5_Enhanced.exe` and `f7d3d12probe.exe`, `DXVK_LOG_LEVEL=warn` and `VKD3D_DEBUG=warn` with their logs in `D:\F7` (vkd3d-proton's as `vkd3d-<program>.log`, so `vkd3d-f7d3d12probe.log`), each only where the container has not set it; its event log also records a `dll.load` event per graphics library, builtin or native. Re-read in the patch | [doc] | repo | [d3d12probe README](../../kit/wine/tools/d3d12probe/README.md), "Run it in GameNative" | link 13; adds to D8.41 (which names only the two GTA V programs) |
| NYD4 | `f7d3d12probe.exe /quiet` (or `--quiet`) skips the window, the summary box and the present test: `present_test()` runs only when not quiet (`f7d3d12probe.c`); the present test draws 180 cleared frames | [doc] | repo | [d3d12probe README](../../kit/wine/tools/d3d12probe/README.md), "Run it in GameNative" | link 15; adds to D8.27 (a quiet run gives no present result) |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|

## Corrections found

- The README says `/quiet` skips the window and the summary box. The code also skips the present test in a quiet run (`if (!quiet) present_test( &present );`), so a scripted run reports no presentation result. Staged as NYD4.
