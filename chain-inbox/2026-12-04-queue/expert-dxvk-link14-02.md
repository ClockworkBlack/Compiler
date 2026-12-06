# expert/dxvk, link 14: DXVK's CS thread, render passes, flushes and submission on a tiler

> **Slice:** `expert-dxvk-link14-02` · **Prefix:** `VF` · **Sections:** 20 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 1 of 2 data lines (as staged: 30 of 34)

> **Folded into the chain on 6 Dec 2026:** VFD1 is chain D14.94; VFD2 is chain D14.95; VFD3 is chain D14.96; VFD4 is chain D14.97; VFD5 is chain D14.98; VFD6 is chain D14.99; VFD7 is chain D14.100; VFD8 is chain D14.101; VFD9 is left out (no effect on a run; cited from M38.1's section list through D14.101's section); VFD10 is chain D14.102; VFD11 is chain D14.103; VFD12 is chain D14.104; VFD13 is chain D14.105; VFD14 is chain D14.106; VFD15 is chain D14.107; VFD16 is chain D14.108; VFD17 is chain D14.109; VFD18 is chain D14.110; VFD19 is chain D14.111; VFD20 is chain D14.112; VFD21 is chain D14.113; VFD22 is chain D12.365; VFD23 is chain D14.114; VFD24 is held by D14.6 (kept image barriers) and left out (hash-table size); VFD25 is chain D14.115; VFD26 is chain D14.116; VFD27 is chain D14.117; VFD28 is chain D14.118; VFD29 is chain D14.119; VFD30 is chain D14.120; VFD31 is chain D14.121; VFD32 is chain D14.122; VFD33 is chain D14.123; VFD34 is chain D14.124; VFL1 is chain L14.34; VFL2 is chain L14.35; VFL3 is chain L14.36; VFL4 is chain L14.37; VFO1 is chain O14.17; VFO2 is chain O14.18; sections Terms, Not covered, 2, Invariants, How to change it and 6.4 staged nothing new and are cited from M38.1. Chain link 38 (`chain/38-q-dxvk-a.md`).

These sections give the chain the inside of DXVK's core at the pin `736e80bedeb4` (v3.2 + 16): how far the game thread may run ahead of `dxvk-cs`, when a Direct3D 11 frame is submitted on a tiler, what a render pass costs, and what Turnip's single queue family and marker extensions mean for uploads and hang reports. The most important finding is how much of DXVK's tiler behaviour is newer than GameNative's default 2.4.1-gplasync: the tiler flush rules (2.6, 2.7, 3.0), secondary command buffers for every pass (3.1) and the 256-chunk brake on the game thread (3.2) are all absent from it. No correction to the chain; the report's one pitfall that touches tilers (a dropped local-read flag in 3.0 to 3.2) cannot fire on Turnip at the Mesa pin, which lacks maintenance10.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| Terms | [expert/dxvk/01](../../expert/dxvk/01-tree-build-contributing.md), "Terms" | nothing new: a glossary of ARM64EC, ARM64X, private references, CS commands and app profiles | D14.29, D2.34, D14.30 |
| Not covered | [expert/dxvk/01](../../expert/dxvk/01-tree-build-contributing.md), "Not covered" | nothing new: its open point (whether GameNative's DXVKs use the ARM64X cross file) is moot, as every DXVK GameNative lists is x86-64 | D15.41, D14.40 |
| 1. The model in one screen | [expert/dxvk/02](../../expert/dxvk/02-device-context-and-cs-thread.md), section 1 | VFD1, VFD2 | D14.16 |
| 2. Map | [expert/dxvk/02](../../expert/dxvk/02-device-context-and-cs-thread.md), section 2 | nothing new: a file index; its constants are staged under sections 4, 5 and 7 | — |
| 3. Start-up: instance, adapters, device | [expert/dxvk/02](../../expert/dxvk/02-device-context-and-cs-thread.md), section 3 | VFD3, VFD4, VFD5, VFD6, VFD7 | D14.1, D14.4, D14.5, D14.7, D14.10, D14.30 |
| Recording | [expert/dxvk/02](../../expert/dxvk/02-device-context-and-cs-thread.md), "Recording" | VFD8, VFD9 | D14.16 |
| Dispatch and execution | [expert/dxvk/02](../../expert/dxvk/02-device-context-and-cs-thread.md), "Dispatch and execution" | VFD10, VFD11, VFD12 | D14.16 |
| 5. When work is submitted | [expert/dxvk/02](../../expert/dxvk/02-device-context-and-cs-thread.md), section 5 | VFD13, VFD14, VFD15, VFD16 | D14.6 |
| 6.1 State and dirty flags | [expert/dxvk/02](../../expert/dxvk/02-device-context-and-cs-thread.md), section 6.1 | VFD17 | — |
| 6.2 How a draw is prepared | [expert/dxvk/02](../../expert/dxvk/02-device-context-and-cs-thread.md), section 6.2 | VFD18, VFD19 | D14.4 |
| 6.3 Render passes, clears, discards and resolves | [expert/dxvk/02](../../expert/dxvk/02-device-context-and-cs-thread.md), section 6.3 | VFD20, VFD21, VFD22, VFD23 | D14.6 |
| 6.4 Barriers | [expert/dxvk/02](../../expert/dxvk/02-device-context-and-cs-thread.md), section 6.4 | VFD24 | D14.6 |
| 6.5 Side command buffers ("init" and "SDMA") | [expert/dxvk/02](../../expert/dxvk/02-device-context-and-cs-thread.md), section 6.5 | VFD25, VFD26 | — |
| 6.6 Queries and events | [expert/dxvk/02](../../expert/dxvk/02-device-context-and-cs-thread.md), section 6.6 | VFD27 | — |
| 7. Command lists, submission and completion | [expert/dxvk/02](../../expert/dxvk/02-device-context-and-cs-thread.md), section 7 | VFD28, VFD29, VFD30 | D14.37 |
| 8. Threads, and what each may touch | [expert/dxvk/02](../../expert/dxvk/02-device-context-and-cs-thread.md), section 8 | VFD31, VFD32 | D14.16, D14.18 |
| Invariants | [expert/dxvk/02](../../expert/dxvk/02-device-context-and-cs-thread.md), "Invariants" | nothing new: I1 to I7 restate sections 4 to 7 as rules for a DXVK developer (staged there: VFD8, VFD21, VFD25, VFD30) | — |
| Pitfalls | [expert/dxvk/02](../../expert/dxvk/02-device-context-and-cs-thread.md), "Pitfalls" | VFD33 | — |
| How to change it | [expert/dxvk/02](../../expert/dxvk/02-device-context-and-cs-thread.md), "How to change it" | nothing new: where a DXVK developer puts a context operation, a tiler optimisation or a per-driver work-around (`getPerfHints()`, `disableUnusedFeatures()`); nothing a run on the phone can use | — |
| How to check | [expert/dxvk/02](../../expert/dxvk/02-device-context-and-cs-thread.md), "How to check" | VFD34 | D14.32, D14.36 |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| VFD9 | Chunks of the Direct3D 11 immediate context, its initializer and Direct3D 9 are single-use (`DxvkCsChunkFlag::SingleUse`: each command is destroyed right after it runs, releasing what it captured); Direct3D 11 deferred contexts record without the flag so a command list can be executed many times. | [doc] | report | [expert/dxvk/02](../../expert/dxvk/02-device-context-and-cs-thread.md), "Recording" | link 14; context for link 14's CPU model (D14.16) |
| VFD24 | DXVK's hazard tracker (`DxvkBarrierTracker`, pin 736e80bedeb4) is a 32-entry hash table (`HashTableSize`) of address-range trees, one set for reads and one for writes; on tilers `DxvkBarrierBatch` keeps image barriers as image barriers (`m_keepImageBarriers = preferRenderPassOps`). | [doc] | src | [expert/dxvk/02](../../expert/dxvk/02-device-context-and-cs-thread.md), section 6.4 | link 14; confirms D14.6's kept image barriers in the code |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|

## Corrections found

None.
