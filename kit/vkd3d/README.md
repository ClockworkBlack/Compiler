# F7 VKD3D-Proton: DirectX ray tracing without ray-tracing pipelines

A test build of vkd3d-proton v3.1 (`4522cc1`) with one patch, for the Xbox Series runtimes of [`kit/xbox-series`](../xbox-series/README.md). **It has not run on the phone.**

## Why

The phone's Turnip (Banners-AIO v27 r2) lists acceleration structures and ray queries but no ray-tracing pipelines (the probe, 10 Dec 2026). Stock vkd3d-proton reports DirectX ray tracing only with pipelines, so the runtimes stop at their start check. They trace rays inline, which needs no pipelines.

## What patch 0001 changes

- The acceleration-structure features are asked of the driver without the pipeline extension.
- With acceleration structures, ray queries and the vertex formats of tiers 1.0 and 1.1, and no pipelines, the device reports **ray tracing tier 1.1**.
- Building, copying and binding acceleration structures follow the new check; `DispatchRays`, ray-generation pipeline layouts and the ray-tracing shader stage keep the old one and stay off.
- A driver that has pipelines takes the old paths unchanged.

## Build

The workflow **F7 VKD3D-Proton build** (`.github/workflows/f7-vkd3d.yml`) runs on a push that changes `kit/vkd3d`. It builds x64 only and packs `vkd3d-proton-f7-ray-query-v3.1-<code>.wcp` (`d3d12.dll`, `d3d12core.dll`, `profile.json`), kept as the artifact **f7-vkd3d** and on `refs/builds/f7-vkd3d` with the patch and the upstream commit beside it. vkd3d-proton is LGPL-2.1-or-later.

## Try it (no game needed)

1. GameNative F7 › Settings › Emulation › **Contents Manager** › import the `.wcp`.
2. In the probe's container: Edit container › Graphics › **VKD3D Version** › `v3.1-f7-rayquery-9001`; driver Banners-AIO v27.
3. Play the probe (`kit/wine/tools/d3d12probe`, version 6). In its report, the first device section's line `ray tracing tier` should read **1.1** (it read 0.0 with the stock build).

Use this version only in containers for the probe and the Xbox Series runtimes. Leave GTA V on its stock 3.1: a game that sees ray tracing may switch it on.

## What it does not show

Whether a runtime's first 3D scene works: `rayTraversalPrimitiveCulling` stays off, and whether the runtimes ever call `DispatchRays` is unread. Memory, about 95,000 pipelines and speed stand as before.

## ARM64X package (10 Dec 2026)

The same workflow's `arm64x` job builds the patched vkd3d-proton by upstream's recipe (`build-arm64x.txt`, llvm-mingw 20260908) and packs `vkd3d-proton-f7-arm64x-v3.1-<code>.wcp` (`system32`: ARM64X `d3d12.dll`, `d3d12core.dll`; `syswow64`: x86), on `refs/builds/f7-vkd3d-arm64x`. The CI log shows both DLLs as `COFF-ARM64X` (machine 0xA64E) with ARM64 and ARM64EC code maps. **Not run on the phone.** Only an ARM64 or ARM64EC program loads it natively; x86 games under FEX use the x64 package. Test it with the ARM64EC probe (`f7d3d12probe-arm64ec.exe`, probe version 10): import the `.wcp`, set VKD3D Version to `v3.1-f7-arm64x-9001`, run the probe; the report line "Probe code: native ARM64EC" confirms the build, and the device sections show whether d3d12 loaded.

## relax_wave_size on VKD3D-Proton 3.2 (15 Dec 2026)

`patches-3.2/0001` (on `v3.2`, `16ff748b`). A game's compute shader can demand a wave size with SM 6.6 `[WaveSize(32)]`. When an Adreno's subgroups are all 64 wide, stock VKD3D-Proton refuses that shader ("Required WaveSize range [32, 32], but supported range is [64, 64]"), and the game crashes after the failed `CreateComputePipelineState` (report 19). With the patch:

- the check warns, at most eight times, and lets the shader through;
- the pipeline sets no required subgroup size, so the driver runs the shader at its own size.

It is on by default; `VKD3D_CONFIG=no_relax_wave_size` turns it off. **The risk:** a shader written for exactly 32 lanes may compute wrong results (a picture error) where stock crashes. It spends one reserved config bit.

Built here with mingw-w64 13 (x64, 15 Dec): `d3d12core.dll` 6,279,168 bytes, `d3d12.dll` 167,936. The workflow builds the x64 and ARM64X packages: `vkd3d-proton-3.2-f7relax-x64-9320.wcp` and `vkd3d-proton-3.2-f7relax-arm64x-9320.wcp`. A run by hand with *publish_release* attaches both to a prerelease. GameNative F7 patch 0085 fetches them from there on the phone. **Not run on the phone.**

**Published (run 12, 15 Dec):** prerelease `f7-vkd3d-v3.2-f7relax-9320-run12`. Both packages were downloaded and checked: their profiles, machine types and the switch's name in `d3d12core.dll`. Patch 0085 pins them by these SHA-256 values:

| Package | Bytes | SHA-256 |
|---|---|---|
| `vkd3d-proton-3.2-f7relax-x64-9320.wcp` (versionName `3.2-f7relax`) | 2,137,694 | `652f1d71d3bacad8b11cd032b9eb5dea8178b349033d7e5a407d90694f6eef87` |
| `vkd3d-proton-3.2-f7relax-arm64x-9320.wcp` (versionName `3.2-f7relax-arm64x`) | 4,318,490 | `f53fd853a8923c235965c4b44a6d92665cf95e278e6eae57c0eeafd49974b6c9` |

A new release under another tag needs a new patch to the app's pins.
