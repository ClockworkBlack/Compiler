# research/vulkan, link 14: DXVK 3.x and its presentation, release notes and memory on the phone

> **Slice:** `research-vulkan-link14` · **Prefix:** `ZN` · **Sections:** 3 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 2 of 4 data lines

> **Folded into the chain on 6 Dec 2026:** ZND1 is chain D38.78; ZND2 is chain D38.79; ZND3 is chain D38.80; ZND4 is chain D38.81; section 6 of vulkan/04 is also cited from M38.5; every section is cited from a data row. Chain link 38 (`chain/38-q-dxvk-a.md`).

DXVK 3.1's incremental presentation is used only when the surface is not transformed, and on Turnip DXVK gets a memory budget and placed maps but no memory priority; both read in the pinned trees. The rest of these sections is already in link 14: present timing (D14.28, C14.6), the limiter options (D14.26, L14.13), tiler-mode secondary command buffers on every pass since 3.1 (D14.6), the 3.x tags (D14.21) and the probe's memory figures (D14.13, L14.9). The release notes in section 1 match the DXVK history in the pinned tree.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| 6. Translation layers | [vulkan/04-presentation-and-frame-pacing](../../research/vulkan/04-presentation-and-frame-pacing.md), section 6 | ZND1 | D14.28, C14.6, D14.26, L14.13, S14.3, D17.42, D14.27 |
| 1. DXVK 3.x, release by release | [vulkan/07-translation-layers](../../research/vulkan/07-translation-layers.md), section 1 | ZND1, ZND3 | D14.20, D14.21, D14.6 (secondary command buffers on every tiler pass since 3.1: d92226b6, 7 Aug 2026, read again), D14.7 (heaps), D14.37 (`DXVK_DEBUG=hang`) |
| 5. Memory | [vulkan/09-performance-playbook](../../research/vulkan/09-performance-playbook.md), section 5 | ZND2, ZND4 | D14.13, L14.9, D15.13, D11.19, D12.56, D14.6 (cached CPU-mapped memory) |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| ZND1 | DXVK enables `VK_KHR_incremental_present` if supported (f49aff09, 25 Aug 2026; D3D11 side 67768fb4, 22 Aug), both first in v3.1; the presenter uses it only when the surface's `currentTransform` is `IDENTITY`, since present rectangles follow the surface transform (`dxvk_presenter.cpp` lines 1016–1020 at 736e80b). Turnip lists the extension (`tu_device.cc` line 257, Mesa d6cc2dc). | [doc] | src | [vulkan/07-translation-layers](../../research/vulkan/07-translation-layers.md), section 1; [vulkan/04-presentation-and-frame-pacing](../../research/vulkan/04-presentation-and-frame-pacing.md), section 6 | link 14 and link 10; a game that presents only a changed region can save work, but only on an unrotated surface; whether GameNative's path reports a transform is not shown [inferred] |
| ZND2 | DXVK master (736e80b) enables `VK_EXT_memory_priority` when present (`dxvk_device_info.cpp` line 1009). Turnip at Mesa main (d6cc2dc) lists `VK_EXT_map_memory_placed` (`tu_device.cc` line 374) but not `VK_EXT_memory_priority`. | [doc] | src | [vulkan/09-performance-playbook](../../research/vulkan/09-performance-playbook.md), section 5 | link 14 and link 12; adds to D15.13 (budget on every Turnip, none on the stock driver) and D11.19 (no placed maps on .39): on Turnip DXVK has budget and placed maps but cannot rank allocations, on the stock driver it has none of the three |
| ZND3 | DXVK's position on its wiki: "We do not provide first-party support for Android or mobile graphics drivers." The README at 736e80b has no such line. | [doc] | report | [vulkan/07-translation-layers](../../research/vulkan/07-translation-layers.md), section 1 | link 14; every DXVK problem on the phone is a community one: report it to GameNative or the Turnip builders, not to DXVK |
| ZND4 | In the One UI 9 driver's list all nine memory types are device-local and four are also host-visible (cached, coherent or both). | [doc] | report | [vulkan/09-performance-playbook](../../research/vulkan/09-performance-playbook.md), section 5 | link 11 and link 14; from another device's One UI 9 list, not the owner's .39; fits D14.6 (DXVK maps from cached types on tilers) |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|

## Corrections found

None.
