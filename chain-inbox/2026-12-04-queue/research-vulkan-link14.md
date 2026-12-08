# research/vulkan, link 14: DXVK 3.x and its presentation, release notes and memory on the phone

> **Slice:** `research-vulkan-link14` · **Prefix:** `ZN` · **Sections:** 3 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 0 of 0 data lines (as staged: 2 of 4)

> **Folded into the chain on 6 Dec 2026:** ZND1 is chain D14.164; ZND2 is chain D12.367; ZND3 is chain D14.165; ZND4 is chain D11.105; section 6 of vulkan/04 is also cited from M38.5; every section is cited from a data row. Chain link 38 (`chain/38-q-dxvk-a.md`).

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

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|

## Corrections found

None.
