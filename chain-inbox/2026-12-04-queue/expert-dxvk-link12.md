# expert/dxvk, link 12: what DXVK expects of Turnip: memory, Direct3D 9 paths, required extensions and the watch list

> **Slice:** `expert-dxvk-link12` · **Prefix:** `VC` · **Sections:** 7 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 11 of 12 data lines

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
| VCD1 | Mesa's Turnip (pin `d6cc2dc2`) does not implement `VK_EXT_memory_priority`: no file under `src/freedreno/vulkan/` names `memory_priority`; so DXVK's memory priorities, and its fix of the 0.0 priority for host-visible VRAM (`29dd21b3`, first in 3.2), never reach the phone on Turnip. | [doc] | src | [expert/dxvk/03](../../expert/dxvk/03-memory-and-resources.md), "Pitfalls" | link 12, link 14; new |
| VCD2 | On a unified-memory device DXVK sets `enforceBudget` false for every heap (`dxvk_memory.cpp`), so `dxvk.maxMemoryBudget` only changes when empty chunks are freed and when defragmentation starts; it does not stop allocations. | [doc] | src | [expert/dxvk/03](../../expert/dxvk/03-memory-and-resources.md), "Pitfalls" | link 12, link 14; refines D14.14 ('a debug cap') |
| VCD3 | When DXVK runs out of samplers it logs 'Failed to allocate sampler, using default one.' at error level and draws with the default sampler (`dxvk_sampler.cpp`). | [doc] | src | [expert/dxvk/03](../../expert/dxvk/03-memory-and-resources.md), "Pitfalls" | link 12, link 14; adds to D14.32: a log line that explains wrong texture filtering |
| VCD4 | DXVK's Direct3D 9 `d3d9.floatEmulation=auto` picks the strict emulation only on drivers with `hasMulz` (RADV, NVK, AMD's open driver 2.0.316 or later, and at the pin Nvidia 565.57.1 or later); Turnip and Qualcomm's driver get `Enabled`, the faster emulation, in 2.4.1 and at the pin alike. | [doc] | src | [expert/dxvk/07](../../expert/dxvk/07-d3d9-and-d3d8.md), section 6 | link 12, link 14; new: a Direct3D 9 game on either Adreno driver runs with the non-strict float rule |
| VCD5 | Turnip reports `VK_PHYSICAL_DEVICE_TYPE_INTEGRATED_GPU` (`tu_device.cc`), so with `d3d9.deviceLocalConstantBuffers` at Auto DXVK's Direct3D 9 writes shader constants to one host-visible buffer that the GPU reads directly, with no copy to device-local memory. | [doc] | src | [expert/dxvk/07](../../expert/dxvk/07-d3d9-and-d3d8.md), section 6 | link 12, link 14; new; the phone's Turnip fork is assumed to report the same type [inferred] |
| VCD6 | DXVK's `ProcessVertices()` needs `vertexPipelineStoresAndAtomics` (2.4.1 also `shaderInt8`); without it it logs 'D3D9DeviceEx::ProcessVertices: SWVP emu unsupported (vertexPipelineStoresAndAtomics)' and writes nothing; upstream Turnip sets that feature true always and `geometryShader` on every chip but A702, so on Turnip it takes the geometry-shader path. | [doc] | src | [expert/dxvk/07](../../expert/dxvk/07-d3d9-and-d3d8.md), section 10 | link 12, link 14; new |
| VCD7 | DXVK's ARM64 path by release: ARM64EC builds since v2.3.1 (`0776d764`, 20 Mar 2024), `hybrid_patchable` on ARM64EC since 3.1 (`8c4fd272`) with the swap-chain dispatcher added in 3.2 (`c6f453f7`), and the ARM64X cross file and CI build in 3.2 (`7dd5edc1`, `0f5c295c`). | [doc] | src | [expert/dxvk/11](../../expert/dxvk/11-bleeding-edge-2026.md), section 9 | link 12, link 14; agrees with D14.29 |
| VCD8 | Since DXVK 3.0 (`ec9111c0`, 'Potential tiler optimization … Needs maintenance10 to not regress performance') image copies inside a render pass may be drawn with input attachments, but only when the device has `dynamicRenderingLocalRead` and `maintenance10` (`dxvk_context.cpp`); Turnip at the Mesa pin has no `maintenance10` (no match under `src/freedreno/vulkan/`), so on Turnip DXVK keeps the ordinary copy. | [doc] | src | [expert/dxvk/11](../../expert/dxvk/11-bleeding-edge-2026.md), section 9 | link 12, link 14; new: one tiler optimisation of DXVK 3.x that the phone does not get until Turnip adds `maintenance10` |
| VCD9 | DXVK `02e2028c` (21 Oct 2026, first in 3.2) makes DXGI report the video-memory budget also for the non-local segment on unified-memory devices, because Unreal Engine treats a missing non-local heap as a very old Intel GPU and switches effects off; before it (2.4.1, 3.1.1) the non-local figure counts only heaps that are not device-local, which a phone has none of, so it reads 0 [inferred]. | [doc] | src | [expert/dxvk/11](../../expert/dxvk/11-bleeding-edge-2026.md), section 9 | link 12, link 14; adds to D14.13: an Unreal Engine game may look worse on DXVK before 3.2 [inferred] |
| VCD10 | DXVK issue #5899 shows a proprietary Qualcomm driver version that broke under tiler mode, and #6022 a rounding issue on Turnip; only the titles were read. | [doc] | report | [expert/dxvk/11](../../expert/dxvk/11-bleeding-edge-2026.md), section 9 | link 12, link 14; new; adds to D14.5 |
| VCD11 | DXVK has required `maintenance5` since 2.7 (`5fa2adc9`) and `maintenance6` since 3.0 (`9ca8f647`); 2.4.1 only enables `maintenance5` when present. Mesa's Android-strict build lists both as allowed only when `ANDROID_API_LEVEL >= 35` (`vk_extensions.py`), so a Turnip built strict for API level 34 or lower hides them. | [doc] | src | [expert/dxvk/README](../../expert/dxvk/README.md), "By symptom on the phone" | link 12, link 14; new: a Turnip build for GameNative must be built for API level 35 or later, or without strict mode, to start DXVK 2.7 or later |
| VCD12 | DXVK's Direct3D 9 reports any GPU not from Nvidia, AMD or Intel as an AMD Radeon RX 6700 XT only since `d121ec5d` (first in 2.7); 2.4.1 passes the real vendor ID through. | [doc] | src | [expert/dxvk/README](../../expert/dxvk/README.md), "By symptom on the phone" | link 12, link 14; qualifies the index's symptom row for GameNative's default 2.4.1-gplasync (D14.22) |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|
| VCL1 | In the version ladder of C14.4, the step from 2.4.1-gplasync to 2.7.1-1 is also the first to need `maintenance5`, and 3.x the first to need `maintenance6`; a 'Device does not support required feature' at that step points at the Turnip build, not the DXVK version. | VCD11, C14.4, VBD2 | link 12, link 14; adds to C14.4 and L14.15 |
| VCL2 | Memory on the phone stays the low-memory killer's matter: Turnip has no memory priority and DXVK enforces no budget on unified memory, so neither DXVK setting nor priority holds GTA V's memory down. | VCD1, VCD2, L14.10 | link 12, link 14; supports C14.7 |
| VCL3 | Of DXVK 3.x's tiler work, the input-attachment copy waits on Turnip's `maintenance10`, so 3.x on today's Turnip is 2.6's tiler path plus the timeline semaphores of 2.5 that L14.21 already weighs; judge 3.x against 2.4.1-gplasync by measurement, from a cool start. | VCD8, L14.21, L14.4 | link 12, link 14; adds to L14.21 |

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|
| VCO1 | Whether the phone's Turnip (V30 through GameNative's wrapper) reports `vertexPipelineStoresAndAtomics`, `maintenance5`, `maintenance6` and `maintenance10` | `vulkaninfo` in the container, or a DXVK info log (S14.1) and the absence of 'SWVP emu unsupported' in a `d3d9.log` | the phone, GameNative | Whether DXVK 2.7 and 3.x start on V30 at all, and whether DXVK's Direct3D 9 `ProcessVertices()` works |
| VCO2 | Whether a single Vulkan feature can be hidden from a Turnip build for testing, and with which variable | Read Mesa's Turnip debug options (`TU_DEBUG`) and the wrapper's settings | the Mesa tree; GameNative's wrapper source | Whether a feature A/B (such as multi-draw on and off) can be run on Turnip without a new build |

## Corrections found

- VCD12: [expert/dxvk/README](../../expert/dxvk/README.md), "By symptom on the phone", says a Direct3D 9 game takes an AMD path because any GPU not from NVIDIA, AMD or Intel is reported as an RX 6700 XT; that holds only from DXVK 2.7 (`d121ec5d`). On GameNative's default 2.4.1-gplasync the game sees Qualcomm's vendor ID.
