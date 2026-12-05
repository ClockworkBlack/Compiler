# research/vulkan, link 12: Mesa release by release, tiler rules, and the short list for translated games

> **Slice:** `research-vulkan-link12` · **Prefix:** `ZL` · **Sections:** 3 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 1 of 1 data lines (as staged: 4 of 5)

The Mesa table holds against the release notes in Mesa's own tree, with one error: Intel's ANV turned descriptor heaps on by default in 26.2, not "experimental" as the report and its ledger say. Nothing changes for the phone because of it. For Turnip the tree adds a TU_DEBUG flag (`computeroundrobin`, 26.2) and image-compression control (26.3), which only newer Turnip builds than GameNative's V30 can have; the tiler rules and the short list are already in the chain or corrected in place.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| 1. Mesa release by release (Vulkan highlights) | [vulkan/06-drivers-2026](../../research/vulkan/06-drivers-2026.md), section 1 | ZLD1, ZLD2, ZLD3, ZLD4, ZLD5 | D12.7, D12.8 (26.0 and the 26.1 A830 set-up), D12.55 |
| 1. Render passes and bandwidth | [vulkan/09-performance-playbook](../../research/vulkan/09-performance-playbook.md), section 1 | ZLD4 | D11.37 (GMEM, FlexRender, LRZ), D11.35, L19.7 (pre-rotation) |
| 9. A short list for translated games on this phone | [vulkan/09-performance-playbook](../../research/vulkan/09-performance-playbook.md), section 9 | nothing new: items 1 and 2 are corrected in place from C12.3, O12.1 and the `nolrz` test; the KGSL fix is D15.20; tiler mode on both drivers is C14.2 | C12.3, O12.1, D15.20, C14.2, D14.13 |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| ZLD2 | The 26.2.0 notes (line 88) read "VK_EXT_descriptor_heap enabled by default on anv, RADV"; ANV's commit 247afa047e, "anv: enable VK_EXT_descriptor_heap by default" (26 Jun 2026), is first in the 26.2 branch point, and `anv_physical_device.c` line 494 sets `.EXT_descriptor_heap = true` at main. | [doc] | src | [vulkan/06-drivers-2026](../../research/vulkan/06-drivers-2026.md), section 1 | link 11 and link 14; contradicts the report's "ANV experimental" (see Corrections); no effect on the phone, whose drivers have no heaps (D12.54) |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|

## Corrections found

- **ZLD2:** [vulkan/06-drivers-2026](../../research/vulkan/06-drivers-2026.md) sections 1 and 3, [vulkan/02-new-extensions-2025-2026](../../research/vulkan/02-new-extensions-2025-2026.md) section 1, [vulkan/03-descriptor-heaps](../../research/vulkan/03-descriptor-heaps.md) "The short version", and the ledger's L-01 ([vulkan/claims-ledger](../../research/vulkan/claims-ledger.md), "Not confirmed (used only as leads)") say ANV's descriptor heaps are experimental (26.3) and that only RADV has them by default. Mesa 26.2.0's own release notes and commit 247afa047e enable them by default on ANV too from 26.2. Desktop only; no Fold 7 fact changes.
