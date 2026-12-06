# expert/dxvk, link 14: DXVK's allocator, resources, staging and samplers on a one-heap phone

> **Slice:** `expert-dxvk-link14-03` · **Prefix:** `VG` · **Sections:** 20 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 0 of 0 data lines (as staged: 17 of 21)

> **Folded into the chain on 6 Dec 2026:** VGD1 is chain D14.125; VGD2 is chain D14.126; VGD3 is chain D14.127; VGD4 is chain D12.366; VGD5 is chain D14.128; VGD6 is chain D14.129; VGD7 is chain D14.130; VGD8 is chain D14.131; VGD9 is chain D14.132; VGD10 is chain D14.133; VGD11 is chain D14.134; VGD12 is chain D14.135; VGD13 is chain D14.136; VGD14 is chain D14.137; VGD15 is chain D14.138; VGD16 is chain D14.139; VGD17 is chain D14.140; VGD18 is chain D14.141; VGD19 is chain D14.142; VGD20 is chain D14.143; VGD21 is chain D14.144; VGL1 is chain L14.38; VGL2 is chain L14.39; VGL3 is chain L14.40; VGL4 is chain L14.41; VGO1 is chain O14.19; Terms (expert/dxvk/02), Not covered (expert/dxvk/02), sections 1, 2, 7.1, 7.2 and 7.4 staged nothing new and are cited from M38.2. Chain link 38 (`chain/38-q-dxvk-a.md`).

These sections give the chain DXVK's memory side at the pin `736e80bedeb4` (v3.2 + 16), read against Turnip at the Mesa pin `d6cc2dc2e495`: why a one-heap phone gets no budget enforcement and no eviction, how big DXVK's chunks are on Turnip's 11,327 MiB heap, where mapped memory lands on a tiler, and what an out-of-memory failure looks like in the log. The most useful finding is that DXVK's info-level log already prints every memory heap, its budget and every memory type with its flags, so the one open question here (does the phone's Turnip offer a cached coherent type) is answered by the same run as O14.2. No correction to the chain: D14.6 and D14.14 hold, with the commits and numbers added below.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| In flux at the pin | [expert/dxvk/02](../../expert/dxvk/02-device-context-and-cs-thread.md), "In flux at the pin" | VGD1 | D14.37 |
| Terms | [expert/dxvk/02](../../expert/dxvk/02-device-context-and-cs-thread.md), "Terms" | nothing new: a glossary of the CS thread, chunks, tiler mode, deferred clears, unsynchronized passes, out-of-order transfers and tracking ids, all staged in `expert-dxvk-link14-02` | D14.5, D14.16 |
| Not covered | [expert/dxvk/02](../../expert/dxvk/02-device-context-and-cs-thread.md), "Not covered" | nothing new: what the file did not read; its one device question (Turnip's queue families checked only in Mesa's source) is VFO1 of `expert-dxvk-link14-02` | — |
| 1. The model in one screen | [expert/dxvk/03](../../expert/dxvk/03-memory-and-resources.md), section 1 | nothing new: a summary of sections 3 to 9, staged there | D14.14 |
| 2. Map | [expert/dxvk/03](../../expert/dxvk/03-memory-and-resources.md), section 2 | nothing new: a file index | — |
| 3.1 Heaps, types and pools | [expert/dxvk/03](../../expert/dxvk/03-memory-and-resources.md), section 3.1 | VGD2 | D14.14 |
| 3.2 Choosing a memory type | [expert/dxvk/03](../../expert/dxvk/03-memory-and-resources.md), section 3.2 | VGD3, VGD4, VGD5 | D14.6 |
| 3.3 Chunks and suballocation | [expert/dxvk/03](../../expert/dxvk/03-memory-and-resources.md), section 3.3 | VGD6, VGD7 | D14.14, D15.7 |
| 3.4 Small mappable allocations: the caches | [expert/dxvk/03](../../expert/dxvk/03-memory-and-resources.md), section 3.4 | VGD8 | — |
| 3.5 Freeing chunks | [expert/dxvk/03](../../expert/dxvk/03-memory-and-resources.md), section 3.5 | VGD9, VGD10 | D14.14, D15.7 |
| 3.6 Timed tasks, defragmentation and eviction | [expert/dxvk/03](../../expert/dxvk/03-memory-and-resources.md), section 3.6 | VGD11, VGD12 | D14.14 |
| 4. DxvkResourceAllocation: the storage | [expert/dxvk/03](../../expert/dxvk/03-memory-and-resources.md), section 4 | VGD13 | — |
| 5. Buffers | [expert/dxvk/03](../../expert/dxvk/03-memory-and-resources.md), section 5 | VGD14 | — |
| 6. Images | [expert/dxvk/03](../../expert/dxvk/03-memory-and-resources.md), section 6 | VGD15, VGD16 | — |
| 7.1 One counter per resource | [expert/dxvk/03](../../expert/dxvk/03-memory-and-resources.md), section 7.1 | nothing new: DXVK's internal use counter (20-bit fields per access kind); no figure a run on the phone can see | — |
| 7.2 What a command list holds | [expert/dxvk/03](../../expert/dxvk/03-memory-and-resources.md), section 7.2 | nothing new: internal tracking (`DxvkObjectTracker`, `trackId()`); the 1,024-slot lists are VFD-side detail with no effect a game shows | — |
| 7.3 CPU waits | [expert/dxvk/03](../../expert/dxvk/03-memory-and-resources.md), section 7.3 | VGD17 | — |
| 7.4 The recycler | [expert/dxvk/03](../../expert/dxvk/03-memory-and-resources.md), section 7.4 | nothing new: it only recycles up to 32 command lists (`MaxNumQueuedCommandBuffers`, staged as VFD16 and VFD28) | — |
| 8. Uploads: staging and the unbound buffer | [expert/dxvk/03](../../expert/dxvk/03-memory-and-resources.md), section 8 | VGD18, VGD19 | D14.41, D14.2 |
| 9. Samplers | [expert/dxvk/03](../../expert/dxvk/03-memory-and-resources.md), section 9 | VGD20, VGD21 | — |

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
