# research/memory-maps, link 11: why the driver's maps never merge, and what each new thing costs

> **Slice:** `research-memory-maps-link11` · **Prefix:** `YQ` · **Sections:** 2 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 3 of 4 data lines

The chain has nothing on why the GPU driver's maps pile up. The memory-map track shows it in kernel and driver code: each `/kgsl-3d0` and each dma-buf map is backed by its own file, and each Scudo large block sits between guard pages, so none of them can merge. On the Fold 7, each early pipeline cost about 0.42 kgsl maps and each new image view about one; one area load cost about 4,500 maps in 7 s. The largest part, Banana Native's guest block, is the app's own and not the driver's.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| 2. When two neighbours merge | [memory-maps/01](../../research/memory-maps/01-why-the-maps-fill.md), section 2 | YQD1, YQD2 | D4.40 (report 11 saw scudo and kgsl maps, owner unproven) |
| 3. What each new thing costs, on this phone | [memory-maps/03](../../research/memory-maps/03-the-fold-7-map-budget.md), section 3 | YQD3, YQD4, YQL1 | D7.23 (2.6 blocks a pipeline on the Odin 3) |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| YQD1 | Linux 6.6 merges two touching VMAs only if their flags match (soft-dirty aside), they map the same file (or none) at offsets that run on, their `anon_vma` is compatible, no `close` handler stands in the way when an entry would be removed, and their userfaultfd context and anonymous name match (`is_mergeable_vma()` and its callers). | [doc] | repo | [memory-maps/01](../../research/memory-maps/01-why-the-maps-fill.md), section 2; `research/memory-maps/facts.json`, `maps-merge-rules` | link 11 and link 10 |
| YQD2 | Families that never merge: `/kgsl-3d0 (deleted)`, each GPU allocation backed by its own unlinked shmem file (`shmem_file_setup("kgsl-3d0", size, VM_NORESERVE)`, an older Qualcomm kernel tree), with a `close` handler; `/dmabuf:system`, `dma_buf_mmap()` sets the map's file to each buffer's own file; `[anon:scudo:secondary]`, each block between no-access guard pages (alone three VMAs, about two in a dense run); `[anon:nxnative guest]` pieces, write-protected parts for write tracking, where on the Fold 7 1,795 neighbours with the same rights and name stayed apart too (log line 1504). | [doc]; [F7] (the 1,795) | repo | [memory-maps/01](../../research/memory-maps/01-why-the-maps-fill.md), section 2; `facts.json`, `maps-kgsl-own-file`, `maps-dmabuf-own-file`, `maps-scudo-guard-pages`, `maps-guest-unmerged` | link 11 and link 18 |
| YQD3 | Rises between readings of the stored F7-build log of 1 Dec on the Fold 7 (real maps, pad lines out): 301→550, prewarm and menus, +7,514 (guest +4,136, kgsl +668, pipelines +1,582); 550→888, the game starts, +8,955 (guest +7,156, kgsl +202, pipelines +139); 888→1077, an area loads in 7 s, +4,471 (guest +2,626, kgsl +1,682, image views +1,674, images +869); 1077→1488, 26.5 s of play, +4,323 (guest +2,579, kgsl +945, views +1,318). | [F7] (the counts); [inferred] (the split) | repo | [memory-maps/03](../../research/memory-maps/03-the-fold-7-map-budget.md), section 3; `facts.json`, `maps-kgsl-fold7` | link 11 and link 18 |
| YQD4 | What the rates give: early, about 0.42 kgsl maps a pipeline (668 / 1,582) and 0.63 to 0.68 arena blocks a pipeline, which cost no maps with the arena on (about 2 maps each without it [inferred]); at the area load about 1 kgsl map per new image view; the guest block grew about 300 maps a second (lines 453→550), about 370 a second in the area load and about 100 a second after the 40 % step. | [F7]; [inferred] (without the arena) | report | [memory-maps/03](../../research/memory-maps/03-the-fold-7-map-budget.md), section 3 | link 11 and link 18; the 0.63 to 0.68 is the early phase only (see YA's note on fps06 3.4 and YR) |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|
| YQL1 | On the Fold 7 with the arena, the driver's share that remains is kgsl maps, which only the driver can reduce, and they jump with image views at an area load; the largest and fastest-growing part is Banana Native's guest block, which a driver change cannot touch. So a different driver or Turnip would not by itself remove the map risk, and area loads, about 4,500 maps in 7 s, are where it is greatest. | YQD2, YQD3, YQD4, YPD6 (staged), YPD13 (staged) | link 11 and link 18 |

## Open items

None new (who owns the kgsl maps is `maps-open-kgsl-owner` in the track; staged with YR if it is in its sections).

## Corrections found

None.
