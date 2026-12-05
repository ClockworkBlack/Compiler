# Link 14, page 2: DXVK: Direct3D 8 to 11 on Vulkan, what GTA V Legacy runs on, continued

Page 2 of [link 14](14-dxvk.md), whose first page holds the question, what the link rests on and the earlier lines. Lines here continue link 14's numbering (`python3 kit/f7.py chain next 14` gives the next free IDs) and are never moved to another page.

## Data

| ID | Fact | Label | Source |
|---|---|---|---|
| D14.45 | DXVK `6554d58d` (3 Dec 2026, on master, in no release on 5 Dec: v3.2 is of 26 Nov), "Do not link preraster-only pipelines on Turnip" (body: "Seems to crash inside the driver"): on Turnip a pipeline with rasterizer discard (vertex stages only) is no longer linked from its libraries; `createInstance` then builds the optimised pipeline in full at its first use, as without pipeline libraries (D14.11). Other drivers still link it. DXVKs before it, GameNative's 2.4.1-gplasync and 3.1.1 among them, most likely link such pipelines on Turnip too. | [doc]; [inferred] (the older versions) | doitsujin/dxvk at `6554d58d`: `src/dxvk/dxvk_graphics.cpp` lines 1406–1419 (the change) and 1222–1236 (`createInstance`); `git tag --contains` (none); read 5 Dec 2026 |
| D14.46 | When DXVK (pin 736e80bedeb4) cannot allocate a sampler it logs 'Failed to allocate sampler, using default one.' at error level and draws with the default sampler (`src/dxvk/dxvk_sampler.cpp`): a log line that explains wrong texture filtering. | [doc] | [expert/dxvk/03](../expert/dxvk/03-memory-and-resources.md), "Pitfalls" |
| D14.47 | DXVK's ARM64 path by release: ARM64EC builds since v2.3.1 (`0776d764`, 9 Mar 2024; the tag of 20 Mar 2024); on ARM64EC its hot-patchable entry points carry `hybrid_patchable` since 3.1 (`8c4fd272`, 20 Aug 2026) and the DXGI swap-chain dispatcher's methods since 3.2 (`c6f453f7`, 16 Nov 2026, for games that hook them on ARM64EC Proton); the ARM64X cross file and CI build since 3.2 (`7dd5edc1`, `0f5c295c`, 17 Sep 2026). | [doc] | [expert/dxvk/11](../expert/dxvk/11-bleeding-edge-2026.md), section 9 |
| D14.48 | Since DXVK 3.0 (`ec9111c0`, 'Potential tiler optimization … Needs maintenance10 to not regress performance') image copies inside a render pass may be drawn with input attachments, but only when the device has `dynamicRenderingLocalRead` and `maintenance10` (`src/dxvk/dxvk_context.cpp`, pin 736e80bedeb4). Turnip lacks `maintenance10` (D12.109), also in Mesa main of 5 Dec 2026, so on Turnip DXVK 3.x keeps the ordinary copy. | [doc] | [expert/dxvk/11](../expert/dxvk/11-bleeding-edge-2026.md), section 9 |
| D14.49 | DXVK `02e2028c` (21 Oct 2026, first in 3.2) makes DXGI's QueryVideoMemoryInfo report the device-local budget for the non-local segment too on unified-memory devices, because Unreal Engine treats a missing non-local heap as a very old Intel GPU and switches effects off. Before it (2.4.1 to 3.1.1) the non-local segment counts only heaps that are not device-local, which a phone's driver does not have, so it reads 0. | [doc]; [inferred] (0 on a phone before 3.2) | [expert/dxvk/11](../expert/dxvk/11-bleeding-edge-2026.md), section 9 |
| D14.50 | DXVK has required `maintenance5` since 2.7 (`5fa2adc9`) and `maintenance6` since 3.0 (`9ca8f647`) (`src/dxvk/dxvk_device_info.cpp`, pin 736e80bedeb4); 2.4.1 enables `maintenance5` only when the driver offers it. Refines D14.2: maintenance6 required from DXVK 3.0, maintenance5 from 2.7. | [doc] | [expert/dxvk/README](../expert/dxvk/README.md), "By symptom on the phone" |
| D14.51 | DXVK at `736e80bedeb4` chains `VkAttachmentFeedbackLoopInfoEXT` for attachments with the feedback-loop usage when the driver exposes `unifiedImageLayouts`; no file in Mesa's `src/vulkan/` or `src/freedreno/` at `d6cc2dc2e495` reads that structure, so on Turnip it changes nothing. | [doc] | [expert/mesa/07](../expert/mesa/07-turnip-tiled-rendering.md), section 8 |
| D14.52 | DXVK at `736e80bedeb4` chains a view-format list to every non-planar image it creates with view formats ('so that drivers can better enable compression', `dxvk_image.cpp`), and enables `customBorderColorWithoutFormat` whenever the driver offers it (`dxvk_device_info.cpp`); DXVK 2.4.1's Direct3D 11 device also enables it whenever supported (`d3d11_device.cpp`). | [doc] | [expert/mesa/08](../expert/mesa/08-turnip-images-formats-blits.md), section 4 |

## Logic

| ID | From | Therefore |
|---|---|---|
| L14.22 | D14.48, L14.4, L14.21 | On Turnip without maintenance10, DXVK 3.x keeps the ordinary image copy inside render passes: of its tiler work it brings what L14.4 names (image barriers kept and mapped memory cached from 3.0), not the input-attachment copy. So 3.x on today's Turnip is judged against 2.4.1-gplasync by measurement from a cool start, as C14.4's ladder does, not by its tiler features. |

## Conclusions

| ID | From | Conclusion | Status |
|---|---|---|---|

## Settings: what can be changed without building anything

| ID | Setting | Where | Effect | State | From |
|---|---|---|---|---|---|

## Builds: what could be made, and what would prove it

| ID | Build | Rests on | Proof | Status |
|---|---|---|---|---|

## Open items: the data still missing

| ID | The missing data | How to get it | Needs | We expect | It decides |
|---|---|---|---|---|---|

## Where the detail is

| ID | Topic | Read | What is there |
|---|---|---|---|
