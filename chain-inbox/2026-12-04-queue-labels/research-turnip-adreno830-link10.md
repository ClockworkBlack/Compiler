# research/turnip-adreno830, link 10: the Linux and Samsung kernel sources

> **Slice:** `research-turnip-adreno830-link10` · **Prefix:** `JZ` · **Sections:** 1 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 0 of 1 data lines (marked `src` or `repo`)

The Samsung SM8750 tree is the one D10.50 and D11.46 already rest on. New: Qualcomm posted Adreno 830 support for the mainline Linux msm driver on 9 Aug 2026; the posting was not reachable from here, so the line stays `report`. It matters for Linux handhelds, not for the Fold 7's KGSL kernel.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| Linux kernel and Samsung's kernel | [turnip-adreno830/sources](../../research/turnip-adreno830/sources.md), "Linux kernel and Samsung's kernel" | JZD1; the Samsung S25+ tree is D10.50 and D11.46 | D10.50, D11.46 |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| JZD1 | "drm/msm: Support for Adreno 830 GPU" was posted by a Qualcomm engineer to the dri-devel list on 9 Aug 2026 (as the sources list cites it; the posting was not opened). The watch list notes that this serves Linux handhelds such as the AYN Odin 3, where most A830 bugs are now found, not a Samsung phone, which runs KGSL. | [doc] | report | [turnip-adreno830/sources](../../research/turnip-adreno830/sources.md), "Linux kernel and Samsung's kernel" | link 10; adds to C10.3 (no hidden wins below the apps: the Fold 7 keeps Samsung's KGSL) and to WVD8 (the msm and KGSL names of the A830) |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|

## Corrections found

None.
