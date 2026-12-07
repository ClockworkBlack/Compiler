# expert/dxvk, link 12: what DXVK expects of Turnip: memory, Direct3D 9 paths, required extensions and the watch list

> A frozen copy of the rows below, taken on 6 Dec 2026 so that folds running at the same time do not move them. The slice's meta block and notes are in `chain-inbox/2026-12-04-queue/expert-dxvk-link12.md`.

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| VCD5 | Turnip reports `VK_PHYSICAL_DEVICE_TYPE_INTEGRATED_GPU` (`tu_device.cc`), so with `d3d9.deviceLocalConstantBuffers` at Auto DXVK's Direct3D 9 writes shader constants to one host-visible buffer that the GPU reads directly, with no copy to device-local memory. | [doc] | src | [expert/dxvk/07](../../../../../expert/dxvk/07-d3d9-and-d3d8.md), section 6 | link 12, link 14; new; the phone's Turnip fork is assumed to report the same type [inferred] |
