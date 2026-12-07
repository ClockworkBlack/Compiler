# kit/wine, link 15: running the DirectX 12 probe in GameNative

> A frozen copy of the rows below, taken on 6 Dec 2026 so that folds running at the same time do not move them. The slice's meta block and notes are in `chain-inbox/2026-12-04-queue-labels/kit-wine-link15.md`.

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| NYD3 | F7 Wine's patch 0011 (package 7014) gives the programs in `WINE_F7_GFXLOG`, by default `GTA5.exe`, `GTA5_Enhanced.exe` and `f7d3d12probe.exe`, `DXVK_LOG_LEVEL=warn` and `VKD3D_DEBUG=warn` with their logs in `D:\F7` (vkd3d-proton's as `vkd3d-<program>.log`, so `vkd3d-f7d3d12probe.log`), each only where the container has not set it; its event log also records a `dll.load` event per graphics library, builtin or native. Re-read in the patch | [doc] | repo | [d3d12probe README](../../../../../kit/wine/tools/d3d12probe/README.md), "Run it in GameNative" | link 13; adds to D8.41 (which names only the two GTA V programs) |
