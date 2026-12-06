# research/upstream-dxvk, link 14 (part 4): fullscreen and pacing checks, Direct3D 11's feature levels, contexts and map paths, and DXGI's adapters, IDs, memory and options

> A frozen copy of the rows below, taken on 6 Dec 2026 so that folds running at the same time do not move them. The slice's meta block and notes are in `chain-inbox/2026-12-04-queue/research-upstream-dxvk-link14-04.md`.

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| ZDD14 | DXVK's extension interfaces (`ID3D11VkExtDevice`/`Context` for multi-draw-indirect, depth bounds, barrier control and CUDA; `ID3D11VkInteropDevice`; `ID3DLowLatencyDevice`; `ID3D11On12Device`, needing vkd3d-proton 26c4fed or later) serve NVAPI, AGS, VR runtimes and vkd3d-proton; DXVK's guidelines say none of the vendor libraries work on non-AMD/NVIDIA GPUs such as ARM systems. | [doc] | report | [upstream-dxvk/10](../../../../../research/upstream-dxvk/10-d3d11-and-d3d10.md), section 6 | link 14; no vendor-library path (NVAPI, AGS, Intel's) applies on an Adreno |
| ZDD15 | DXVK's Direct3D 11 video API serves mainly `VideoProcessorBlt` (YUV to RGB and scaling, used by cut-scene players); decode and encode are not implemented; 2.7 fixed invalid Vulkan usage in Unity games' video playback. | [doc] | report | [upstream-dxvk/10](../../../../../research/upstream-dxvk/10-d3d11-and-d3d10.md), section 7 | link 14; a game decoding video through Direct3D 11 would need another path |
