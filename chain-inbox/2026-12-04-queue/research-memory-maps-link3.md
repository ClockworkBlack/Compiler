# research/memory-maps, link 3: the Banana Native upstream sources behind the map figures

> **Slice:** `research-memory-maps-link3` · **Prefix:** `YO` · **Sections:** 1 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 2 of 2 data lines
>
> **Folded into the chain on 5 Dec 2026:** YOD1 is chain D22.32 and YOD2 is D22.33. Nothing left out.

This section is a source register: it lists which upstream page each Odin 3 figure of the memory-map track comes from. The figures themselves are staged with their sections in the link 10 and link 18 slices (YP, YR). Two items are staged here: issue #357's split of the 66,085 maps by owner, which the chain holds only as a total (D3.11), and where the arena and its switches live.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| Banana Native upstream [doc], [8E], [report] | [memory-maps/sources](../../research/memory-maps/sources.md), "Banana Native upstream [doc], [8E], [report]" | YOD1, YOD2 | D3.11 (#357's total, #236, #338), D7.23 (the Odin 3's crash and arena counts), D18.15 (`DM_VK_HOSTMEM_ARENA` on by itself for driver ID 8), D4.40 (report 11's scudo and kgsl reading) |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| YOD1 | Banana Native issue #357 (AYN Odin 3): 66,085 maps at the crash, of which scudo 14,060, kgsl 9,069 and dma-buf 3,360; the driver's blocks jump at area changes (4,124 to 4,844 blocks while pipelines went from 339 to 1,762). | [8E] (AYN Odin 3, Android 15, Qualcomm driver 512.800.72) | repo | [memory-maps/sources](../../research/memory-maps/sources.md), "Banana Native upstream [doc], [8E], [report]"; `research/memory-maps/facts.json`, `maps-area-change-jumps` | link 3 and link 18; splits D3.11's total by owner; with D4.40 (report 11 saw scudo and kgsl, owner unproven) |
| YOD2 | The arena is PR #776 (merged 1 Dec 2026), in `dm/gfx/vk_android/vka_hostmem.c`, on by default on Qualcomm's driver; the F7 build carries it (`banana/picks.tsv`, commit `1343d316853b`). Upstream's `docs/env_switches.tsv` names the map switches `DM_VK_HOSTMEM`, `DM_VK_HOSTMEM_ARENA`, `DM_VK_MAPS`, `DM_VK_MAPS_HIST`, `DM_VK_MAPS_BUDGET`, `DM_VK_SPEC_MAPS_PCT` and `DM_VK_PREWARM`; `docs/reference/memory.md` on the `android` branch holds the Odin 3 measurements. | [doc] | repo | [memory-maps/sources](../../research/memory-maps/sources.md), "Banana Native upstream [doc], [8E], [report]"; [banana/picks.tsv](../../banana/picks.tsv), the PR #776 block | link 18; with D18.15 and D7.23 |

## Logic

None new.

## Open items

None.

## Corrections found

None.
