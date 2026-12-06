# research/objects, link 6: the gold flash's open questions

> **Slice:** `research-objects-link6` · **Prefix:** `YS` · **Sections:** 1 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 0 of 0 data lines

> **Folded into the chain on 6 Dec 2026:** YSO1 is chain O23.6, YSO2 is O23.7, YSO3 is O23.8, YSO4 is O23.9. The correction about the build the owner runs is already in D6.25 and D18.15.

The section lists six questions; the chain holds two (the flicker A/B, O9.3, and the unfold, O18.6 with D18.27), and one is partly answered: the owner runs Banana Native F7 builds and the official v0.3.54, not an `android` build. Four are not in the chain as open items and are staged here: whether the pack is code-only, whether the phone's `0x80320027` driver has the push-descriptor fault, whether the lightmap layer is read as 0 on this driver family, and a side-by-side with console footage.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| 7. Open questions | [objects/02](../../research/objects/02-gold-flash.md), section 7 | YSO1, YSO2, YSO3, YSO4 | D6.1 (the owner's words), D6.16, D6.17 (the ranks and their order), O9.3 (first sight or every visit; which slider stops it), O18.6 and D18.27 (the unfold), D18.15 (`DM_VK_PUSH_AFTER_SET` on by itself for driver ID 8), D6.25, D7.23 (the builds the owner ran) |

## Data

None new.

## Logic

None new.

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|
| YSO1 | Whether the Ocarina pack on the phone is code-only (no translated shaders), rank 2 of the gold flash | Game page › Storage: read what the pack holds, or the log's pack line at start; record it with the run | The phone | Whether a first-sight flash can be a missing shader (rank 2) rather than a pipeline still building (rank 1), D6.17 |
| YSO2 | Whether the phone's driver `0x80320027` has Qualcomm's push-descriptor fault, and whether characters' clothes colour changes with distance (#301, #378, #546) are the same fault | Screenshot pairs from one save on the System driver with `DM_VK_PUSH_AFTER_SET` at 0 and at 1 (the F7 build turns it on for driver ID 8, D18.15), and once on Turnip | The phone; a save at a Kokiri spot | Whether rank 3 applies on this phone and whether PR #661's workaround is needed here or only carried |
| YSO3 | Whether Banana Native's own pipelines read the lightmap layer as 0 on Qualcomm's `0x8032004x` drivers (rank 5, seen in nx2android on an Odin 3), and whether it is the game note's open "over-bright picture" item | Upstream or an Odin 3 owner first (the fault was seen on `0x80320048`); on the Fold 7's `0x80320027`, a still frame in a lit area compared with Turnip | An `0x8032004x` device, or upstream | Whether a steady warm cast on Qualcomm's driver is a translator fault (to report upstream) rather than a flash |
| YSO4 | Console footage of the same spots, side by side with the phone | Record the fence and wooden-object spots of D6.1 on the phone and find the same spots in console footage | The phone; public footage | Whether some "flashes" are the game's own lighting, not a fault |

## Corrections found

- `research/objects/02-gold-flash.md`, section 7: "Is the phone on Stable, Preview or an `android` build?" is partly answered: the owner's logged sessions are on the official v0.3.54 (D7.23) and on F7 builds 3 and 4, based on v0.3.54 (D18.15, D6.25). Whether the pack is code-only (the question's second half) stays open (YSO1).
