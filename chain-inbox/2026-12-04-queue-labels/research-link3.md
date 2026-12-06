# research, link 3: report 06's coexistence checklist, manifest example and measurement plan

> **Slice:** `research-link3` · **Prefix:** `KJ` · **Sections:** 3 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 1 of 4 data lines (marked `src` or `repo`)

Report 06's checklist was written for both Fold 7 models; its storage squeeze (a 256 GB phone holding GTA V's 125 GB beside the Switch runners' packs) does not touch the owner's phone, which as a 16 GB model is the 1 TB one (D1.12). Its manifest example's pass rule (average 24 fps, 1 % lows 15, no kill, 20 minutes) was not taken into the kit: the kit's Ocarina manifest, re-read, targets 30 in light scenes and 20 outdoors for 30 minutes. Two app facts are new from the report only: removing a picked driver in Banana Native deletes the app's copy and returns the game to the system driver, and Anka Native installs one app per game. The measurement plan is method, overtaken by C7.8 and the kit's start check.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| 6.2 Coexistence checklist (Fold 7) | [06-switch-2-games-natively-alongside-windows-stack](../../research/06-switch-2-games-natively-alongside-windows-stack.md), section 6.2 | KJD1, KJD2, KJD3; the pipeline cache size is held in D3.12, per-app drivers in D12.3, the key change in D18.3, RAM Plus in D10.55, its "Keep GPU clock up helps thermals" is overturned (report 12; STATE: it adds heat) | D3.12, D3.21, D12.3, D18.3, D10.55, D1.12, B4.4 |
| 6.3 Manifest example | [06-switch-2-games-natively-alongside-windows-stack](../../research/06-switch-2-games-natively-alongside-windows-stack.md), section 6.3 | KJD4; the settings it lists are held in D18.22 and D3.7 | D18.22, D3.7, C3.3 |
| 7. Measurement plan (Fold 7) | [06-switch-2-games-natively-alongside-windows-stack](../../research/06-switch-2-games-natively-alongside-windows-stack.md), section 7 | nothing new: method only; replaced by the floor proof (C7.8) and the cool-start rule | C7.8, C7.6, C5.1 |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| KJD1 | Report 06's storage budget for a Fold 7 without microSD: GTA V Legacy 125 GB; GameNative containers with Proton and FEX about 5–10 GB (an estimate); a Banana Native pack about 1 GB plus 2 GB of temporary space when prepared on the phone; the Ocarina copy's size unmeasured. It was written for the 256 GB model. | [inferred] | report | [06-switch-2-games-natively-alongside-windows-stack](../../research/06-switch-2-games-natively-alongside-windows-stack.md), section 6.2 | link 10; adds to D1.12 (the 16 GB phone is the 1 TB model) |
| KJD2 | In Banana Native, removing a picked GPU driver deletes the app's own copy of it and the game goes back to the system driver (report 06, from Banana Native's documentation; not re-read in source). | [doc] | report | [06-switch-2-games-natively-alongside-windows-stack](../../research/06-switch-2-games-natively-alongside-windows-stack.md), section 6.2 | link 18; adds to D3.21 (one pipeline cache per driver) and D3.22 (where the driver is set) |
| KJD3 | Anka Native installs one app (package ID) per game; report 06 found no package conflict between Anka, Banana Native and GameNative, and Banana Native's key change makes it install once as a second app. | [doc] | report | [06-switch-2-games-natively-alongside-windows-stack](../../research/06-switch-2-games-natively-alongside-windows-stack.md), section 6.2 | link 3; adds to D3.4; the key change is D18.3 |
| KJD4 | Report 06's example manifest proposed passing an Ocarina profile at an average of 24 fps or more, 1 % lows of 15 or more, no low-memory kill, over 20 minutes on a route of Kokiri spawn, Kokiri loop and the Hyrule Field gate. The kit's `kit/manifests/oot-switch2.json` (re-read 5 Dec 2026) sets instead `targets` of 30 fps in light scenes and 20 outdoors for 30 minutes. | [doc] | repo | [06-switch-2-games-natively-alongside-windows-stack](../../research/06-switch-2-games-natively-alongside-windows-stack.md), section 6.3 | link 7; the kit's targets match C7.1 and C7.8; report 06's averages-based rule is superseded by the late-frame verdict (C7.6) |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|
| KJL1 | Storage is no constraint on the owner's 1 TB phone: GTA V Legacy or Enhanced, GameNative's containers and one Switch runner's pack fit together, so report 06's "one pack per game, prepare on the PC" rule is a choice there, not a need. | KJD1, D1.12, D1.1 | link 10 |

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|

## Corrections found

None.
