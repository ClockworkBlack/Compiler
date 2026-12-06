# expert/dxvk, link 12: what DXVK expects of Turnip: memory, Direct3D 9 paths, required extensions and the watch list

> **Slice:** `expert-dxvk-link12` · **Prefix:** `VC` · **Sections:** 7 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 4 of 5 data lines (as staged: 11 of 12)

> **Folded into the chain on 6 Dec 2026:** VCD1 to VCD12 are chain D30.84 to D30.95; VCL1 to VCL3 are L30.11 to L30.13; VCO1 is O30.6 and VCO2 is O30.7. VCD9 is folded without its commit date (21 Oct 2026), which the report does not give; VCD10 gains the issue's driver, Adreno 840 and close date from the report's table. Sections that staged nothing new are cited from M30.6.

These sections tie DXVK's behaviour to what Turnip offers, checked in DXVK (pin `736e80be`, and tag v2.4.1 for GameNative's default) and Mesa (pin `d6cc2dc2`). The finding that matters most for driver loading: DXVK has required `maintenance5` since 2.7 and `maintenance6` since 3.0, and Mesa's Android-strict build lets both through only from Android API level 35, so a Turnip built strict for an older level stops every DXVK from 3.0 on, while GameNative's 2.4.1-gplasync would still start. One symptom in the folder's index, a Direct3D 9 game taking an AMD path, holds only from DXVK 2.7.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| Pitfalls | [expert/dxvk/03](../../expert/dxvk/03-memory-and-resources.md), "Pitfalls" | VCD1, VCD2, VCD3 | D14.14 (no eviction on a phone) |
| 6. Programmable shaders, constants and samplers | [expert/dxvk/07](../../expert/dxvk/07-d3d9-and-d3d8.md), section 6 | VCD4, VCD5 | — |
| 10. Software vertex processing and ProcessVertices | [expert/dxvk/07](../../expert/dxvk/07-d3d9-and-d3d8.md), section 10 | VCD6, VCO1 | — |
| Not covered | [expert/dxvk/09](../../expert/dxvk/09-vulkan-requirements-and-drivers.md), "Not covered" | nothing new: pointers to other DXVK notes and to the Mesa folder | — |
| 9. Watch list for the phone's path | [expert/dxvk/11](../../expert/dxvk/11-bleeding-edge-2026.md), section 9 | VCD7, VCD8, VCD9, VCD10 | D14.4, D14.5, D14.7, D14.28 (Qualcomm and Turnip policy), D14.29 (ARM64X from 3.2) |
| Not covered | [expert/dxvk/12](../../expert/dxvk/12-recipes-and-pitfalls.md), "Not covered" | VCO2 | — |
| By symptom on the phone | [expert/dxvk/README](../../expert/dxvk/README.md), "By symptom on the phone" | VCD11, VCD12 | D14.1 (the gate) |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| VCD4 | DXVK's Direct3D 9 `d3d9.floatEmulation=auto` picks the strict emulation only on drivers with `hasMulz` (RADV, NVK, AMD's open driver 2.0.316 or later, and at the pin Nvidia 565.57.1 or later); Turnip and Qualcomm's driver get `Enabled`, the faster emulation, in 2.4.1 and at the pin alike. | [doc] | src | [expert/dxvk/07](../../expert/dxvk/07-d3d9-and-d3d8.md), section 6 | link 12, link 14; new: a Direct3D 9 game on either Adreno driver runs with the non-strict float rule |
| VCD5 | Turnip reports `VK_PHYSICAL_DEVICE_TYPE_INTEGRATED_GPU` (`tu_device.cc`), so with `d3d9.deviceLocalConstantBuffers` at Auto DXVK's Direct3D 9 writes shader constants to one host-visible buffer that the GPU reads directly, with no copy to device-local memory. | [doc] | src | [expert/dxvk/07](../../expert/dxvk/07-d3d9-and-d3d8.md), section 6 | link 12, link 14; new; the phone's Turnip fork is assumed to report the same type [inferred] |
| VCD6 | DXVK's `ProcessVertices()` needs `vertexPipelineStoresAndAtomics` (2.4.1 also `shaderInt8`); without it it logs 'D3D9DeviceEx::ProcessVertices: SWVP emu unsupported (vertexPipelineStoresAndAtomics)' and writes nothing; upstream Turnip sets that feature true always and `geometryShader` on every chip but A702, so on Turnip it takes the geometry-shader path. | [doc] | src | [expert/dxvk/07](../../expert/dxvk/07-d3d9-and-d3d8.md), section 10 | link 12, link 14; new |
| VCD10 | DXVK issue #5899 shows a proprietary Qualcomm driver version that broke under tiler mode, and #6022 a rounding issue on Turnip; only the titles were read. | [doc] | report | [expert/dxvk/11](../../expert/dxvk/11-bleeding-edge-2026.md), section 9 | link 12, link 14; new; adds to D14.5 |
| VCD12 | DXVK's Direct3D 9 reports any GPU not from Nvidia, AMD or Intel as an AMD Radeon RX 6700 XT only since `d121ec5d` (first in 2.7); 2.4.1 passes the real vendor ID through. | [doc] | src | [expert/dxvk/README](../../expert/dxvk/README.md), "By symptom on the phone" | link 12, link 14; qualifies the index's symptom row for GameNative's default 2.4.1-gplasync (D14.22) |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|

## Corrections found

- VCD12: [expert/dxvk/README](../../expert/dxvk/README.md), "By symptom on the phone", says a Direct3D 9 game takes an AMD path because any GPU not from NVIDIA, AMD or Intel is reported as an RX 6700 XT; that holds only from DXVK 2.7 (`d121ec5d`). On GameNative's default 2.4.1-gplasync the game sees Qualcomm's vendor ID.
