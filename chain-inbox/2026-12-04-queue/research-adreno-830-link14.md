# research/adreno-830, link 14: GTA V Legacy's DXVK settings on the Adreno 830

> **Slice:** `research-adreno-830-link14` · **Prefix:** `XQ` · **Sections:** 1 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 1 of 1 data lines
>
> **Folded into the chain on 5 Dec 2026:** XQD1 is chain D22.24, XQL1 is L22.8.

The note's Legacy table is already in links 14 and 17 (DXVK 2.4.1-gplasync with async and its cache, the async-cache crash step, Max Device Memory 0, `DXVK_CONFIG`). It adds one dated fact, checked in DXVK's history: DXVK turned secondary command buffers off on desktop GPUs in 3.0.1 because of "undebuggable GPU hangs" and kept them, for every render pass, on tilers such as the Adreno 830; so a DXVK 3.x arm on this phone runs the very path its author gave up on elsewhere.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| GTA V Legacy (DirectX 11) | [adreno-830/notes/translation-layers](../../research/adreno-830/notes/translation-layers.md), "GTA V Legacy (DirectX 11)" | XQD1, XQL1 | D17.3, D17.19, L17.12, C17.8, D17.16, D17.17, D14.6, D14.19, D14.40, L12.17, C14.4 |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| XQD1 | DXVK commit 8b751b0b (4 Jul 2026, "Disable secondary command buffers on desktop", body "Tired of getting undebuggable GPU hangs."), first in v3.0.1, turned secondary command buffers off on desktop GPUs; with d92226b6 ("Use secondary command buffers for all render passes on tilers") tiler mode keeps them for every render pass (read at 736e80be). | [doc] | src | [adreno-830/notes/translation-layers](../../research/adreno-830/notes/translation-layers.md), "GTA V Legacy (DirectX 11)" | link 14: dates and explains D14.6's tiler path; the Adreno 830 under Turnip gets it on DXVK 3.1 and later (3.1.1 in GameNative's list, D14.40), never on 2.4.1-gplasync |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|
| XQL1 | A DXVK 3.x arm for Legacy (C14.4's later versions) runs on the Adreno 830 the secondary-command-buffer path that DXVK's author switched off on desktop GPUs for hangs he could not debug. A hang on that arm is therefore not evidence against Turnip alone: compare it with 2.4.1-gplasync on the same driver before blaming the driver, and record the DXVK version with every hang. | XQD1, D14.6, C14.4, L12.11 | link 14: C14.4; link 12: L12.11 (only DEVICE_LOST or a hang justifies flushall) |

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|

## Corrections found

- translation-layers.md, "GTA V Legacy (DirectX 11)", the DXVK 3.x row quotes upstream calling secondary command buffers "a constant source of hard-to-debug rendering issues and GPU hangs". The commit that made the change, 8b751b0b, says "Tired of getting undebuggable GPU hangs."; the quoted wording was not found in DXVK's tree or history at 736e80be (it may come from a release page). The substance holds. Staged as XQD1.
