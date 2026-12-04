# research/vulkan, link 12: Mesa release by release, tiler rules, and the short list for translated games

> **Slice:** `research-vulkan-link12` · **Prefix:** `ZL` · **Sections:** 3 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 4 of 5 data lines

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
| ZLD1 | Mesa's release notes in the pinned tree (d6cc2dc, `docs/relnotes`) date 26.0.0 at 11 Feb, 26.1.0 at 6 May, 26.2.0 at 5 Aug and 26.3.0 at 9 Nov 2026. The 26.1.0 notes list "VK_QCOM_image_processing on Turnip" and present timing on RADV, NVK, Turnip, ANV, Honeykrisp and panvk; Turnip's `VK_EXT_depth_clamp_control` (b26838ed37) is also first in 26.1. | [doc] | src | [vulkan/06-drivers-2026](../../research/vulkan/06-drivers-2026.md), section 1 | link 12; confirms the table's dates and D12.7's 26.1.0 date; the Mesa base of a Turnip build decides which of these it has |
| ZLD2 | The 26.2.0 notes (line 88) read "VK_EXT_descriptor_heap enabled by default on anv, RADV"; ANV's commit 247afa047e, "anv: enable VK_EXT_descriptor_heap by default" (26 Jun 2026), is first in the 26.2 branch point, and `anv_physical_device.c` line 494 sets `.EXT_descriptor_heap = true` at main. | [doc] | src | [vulkan/06-drivers-2026](../../research/vulkan/06-drivers-2026.md), section 1 | link 11 and link 14; contradicts the report's "ANV experimental" (see Corrections); no effect on the phone, whose drivers have no heaps (D12.54) |
| ZLD3 | Turnip's `TU_DEBUG=computeroundrobin` came with 3dc789215d (5 Jun 2026), first in 26.2; it sets the shader compiler's `compute_round_robin` option (`tu_device.cc` line 109; flag bit 37 in `tu_util.h`). | [doc] | src | [vulkan/06-drivers-2026](../../research/vulkan/06-drivers-2026.md), section 1 | link 12; another runtime `TU_DEBUG` flag; like `nolrz` it can only be set at start, and a build older than 26.2 does not know it |
| ZLD4 | Turnip advertises `VK_EXT_image_compression_control` and its swap-chain twin from 40f9c3bdb0 (12 Aug 2026), first in 26.3: an app can see whether an image is UBWC-compressed and switch it off. | [doc] | src | [vulkan/06-drivers-2026](../../research/vulkan/06-drivers-2026.md), section 1; [vulkan/09-performance-playbook](../../research/vulkan/09-performance-playbook.md), section 1 | link 12; GameNative's Turnip Gen8 V30 (Mesa 26.2.0-devel, link 12) predates it; matters only to an app that asks |
| ZLD5 | Mesa 26.2 also brought Turnip deferred image creation and shared images for Android buffers, gen8 performance counters and a compute round-robin hardware workaround; 26.3 brought Vulkan 1.3 and multiview on every a6xx and subgroup size from the hardware's thread size. | [doc] | report | [vulkan/06-drivers-2026](../../research/vulkan/06-drivers-2026.md), section 1 | link 12; adds to D12.7 and D12.8 what a Turnip on a 26.2 or 26.3 base has beyond V30 |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|

## Corrections found

- **ZLD2:** [vulkan/06-drivers-2026](../../research/vulkan/06-drivers-2026.md) sections 1 and 3, [vulkan/02-new-extensions-2025-2026](../../research/vulkan/02-new-extensions-2025-2026.md) section 1, [vulkan/03-descriptor-heaps](../../research/vulkan/03-descriptor-heaps.md) "The short version", and the ledger's L-01 ([vulkan/claims-ledger](../../research/vulkan/claims-ledger.md), "Not confirmed (used only as leads)") say ANV's descriptor heaps are experimental (26.3) and that only RADV has them by default. Mesa 26.2.0's own release notes and commit 247afa047e enable them by default on ANV too from 26.2. Desktop only; no Fold 7 fact changes.
