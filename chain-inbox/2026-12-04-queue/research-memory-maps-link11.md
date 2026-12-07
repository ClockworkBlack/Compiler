# research/memory-maps, link 11: why the driver's maps never merge, and what each new thing costs

> **Slice:** `research-memory-maps-link11` · **Prefix:** `YQ` · **Sections:** 2 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 0 of 0 data lines (as staged: 3 of 4)

The chain has nothing on why the GPU driver's maps pile up. The memory-map track shows it in kernel and driver code: each `/kgsl-3d0` and each dma-buf map is backed by its own file, and each Scudo large block sits between guard pages, so none of them can merge. On the Fold 7, each early pipeline cost about 0.42 kgsl maps and each new image view about one; one area load cost about 4,500 maps in 7 s. The largest part, Banana Native's guest block, is the app's own and not the driver's.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| 2. When two neighbours merge | [memory-maps/01](../../research/memory-maps/01-why-the-maps-fill.md), section 2 | YQD1, YQD2 | D4.40 (report 11 saw scudo and kgsl maps, owner unproven) |
| 3. What each new thing costs, on this phone | [memory-maps/03](../../research/memory-maps/03-the-fold-7-map-budget.md), section 3 | YQD3, YQD4, YQL1 | D7.23 (2.6 blocks a pipeline on the Odin 3) |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|

## Open items

None new (who owns the kgsl maps is `maps-open-kgsl-owner` in the track; staged with YR if it is in its sections).

## Corrections found

None.
