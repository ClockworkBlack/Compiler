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
