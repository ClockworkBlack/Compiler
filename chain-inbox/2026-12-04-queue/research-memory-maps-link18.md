# research/memory-maps, link 18: what fills Banana Native's maps on the Fold 7, and how to watch it

> **Slice:** `research-memory-maps-link18` · **Prefix:** `YR` · **Sections:** 7 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 5 of 8 data lines (as staged: 8 of 12)

With the F7 build's arena, the driver is no longer the largest user of memory maps on the Fold 7: at 95 s Banana Native's own guest block held 18,271 of 31,694 lines (58 %), against 3,613 kgsl maps, and the session had 34,467 real maps to spare. The arena's blocks follow image views as well as pipelines here: 0.63 to 0.68 a live pipeline while prewarm ran, then 1.13 to 1.19 after an area load. FPS 06's single range of 0.63 to 1.19 mixes those two phases. The chain holds only the Odin 3's 2.6 a pipeline and the official app's 62 % (D7.23). New: the breakdown, the remaining space, the kit's OK/WATCH/DANGER levels, and the tests that would settle the open questions.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| 3. The driver's host blocks: the 2.6 figure | [memory-maps/01](../../research/memory-maps/01-why-the-maps-fill.md), section 3 | YRD1, YRD2, YRD3, YRD4, YRL1 | D7.23 (2.6 a pipeline, the Odin 3 crashes), YOD1 (staged: #357's area jumps) |
| 5. What fills the maps on the Fold 7 with the arena | [memory-maps/01](../../research/memory-maps/01-why-the-maps-fill.md), section 5 | YRD5, YRD6, YRD7, YRD8, YRL2 | D18.15 (no placed maps on this driver, line 144), YQD3 (staged: the rises) |
| 5. The same game on other phones | [memory-maps/03](../../research/memory-maps/03-the-fold-7-map-budget.md), section 5 | YRD9 | D7.23 (the Odin 3's long sessions, the S25's 57,807), YPD4 (staged: the walk) |
| 6. What the remaining space buys | [memory-maps/03](../../research/memory-maps/03-the-fold-7-map-budget.md), section 6 | YRD10, YRO1 | O9.2 (run A) |
| 1. After every session: read the log | [memory-maps/04](../../research/memory-maps/04-what-to-watch-and-measure.md), section 1 | YRD11, YRD12, YRL3 | L7.8, YPL1 (staged: the count reads about 1 point high) |
| 3. Tests that would settle the open questions | [memory-maps/04](../../research/memory-maps/04-what-to-watch-and-measure.md), section 3 | YRO1, YRO2, YRO3, YRO4 | YPO1 (staged: the limit) |
| The answer | [memory-maps/README](../../research/memory-maps/README.md), "The answer" | nothing new beyond YRD2 to YRD10 and YPD7 to YPD11 (staged): the folder's summary of the same figures | D7.23 |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| YRD1 | Vulkan host-memory callbacks (`VkAllocationCallbacks`) carry a scope (command, object, cache, device, instance); Qualcomm's driver sends its object-scope blocks through the callbacks the app gives the device, which is how Banana Native counts them (`DM_VK_HOSTMEM=1`) and places them (the arena). | [doc]; [8E] (the driver's behaviour, on the Odin 3) | repo | [memory-maps/01](../../research/memory-maps/01-why-the-maps-fill.md), section 3; `research/memory-maps/facts.json`, `maps-vulkan-scopes` | link 18 and link 11 |
| YRD2 | At the Castle Town gate on an AYN Odin 3 (driver 512.800.72, `0x80320048`): 2,629 object-scope blocks of 64 KiB or more (308.5 MiB), 253 cache-scope and 24 instance-scope, 2,906 in all, for 997 live pipelines; 2,629 / 997 = 2.64. Of 400 sampled blocks 95 % began with zeros and 2 % with SPIR-V, so they are not obviously copies of shader code. | [8E] (AYN Odin 3) | repo | [memory-maps/01](../../research/memory-maps/01-why-the-maps-fill.md), section 3; `facts.json`, `maps-driver-blocks-per-pipeline`, `maps-driver-blocks-content` | link 18; the counts behind D7.23's "about 2.6" |
| YRD3 | Android's allocator, Scudo (AndroidNormalConfig, 64-bit), serves up to 65,536 bytes from its primary allocator (largest class 0x10010 with a 16-byte header), which adds no maps; larger requests go to the secondary allocator, which maps each block between two no-access guard pages (three entries alone, about two in a dense run) and keeps at most 32 freed blocks of up to 2 MiB for reuse. | [doc] | repo | [memory-maps/01](../../research/memory-maps/01-why-the-maps-fill.md), section 3; `facts.json`, `maps-scudo-secondary-threshold`, `maps-scudo-cache` | link 18 and link 10 |
| YRD4 | The Odin 3's crash session, prewarm off: 5,197 pipelines, 10,438 `scudo:secondary` blocks (947 MiB), 10,004 `---p` guard maps of 4 KiB or less and 7,757 of 64 KiB or less, in all about 28,000 of its 66,084 maps, about 5.4 a pipeline. On Turnip, compile storms held 27,000 blocks, about 54,000 maps. | [8E] (AYN Odin 3; Turnip, device as upstream reports) | repo | [memory-maps/01](../../research/memory-maps/01-why-the-maps-fill.md), section 3; `facts.json`, `maps-maps-per-pipeline-noarena` | link 18 and link 12 (Turnip) |
| YRD6 | Banana Native coarsens its write tracking by its own count: blocks of 64 KiB from 40 % of the limit, 256 KiB (and speculative compiles held) from 50 %, 1 MiB from 60 %, 4 MiB from 70 %, compaction past 75 %. The Fold 7's log shows the first step at 41 % ("in blocks of 64 KiB from now on (684 regions protected so far)"). | [doc]; [F7] | repo | [memory-maps/01](../../research/memory-maps/01-why-the-maps-fill.md), section 5; `kit/f7kit/maps.py`, `BANANA_LEVELS`, lines 27–33 | link 18 |
| YRD7 | At the end the log counts 4,172 live memory allocations, 4,188 placed maps in the guest block and at least 4,044 dma-buf maps outside it: each guest allocation is very likely mapped twice, once by Banana Native at its guest address and once by the driver. The driver does not advertise placed maps (line 144), so newer drivers may differ. | [F7]; [inferred] (the reading) | report | [memory-maps/01](../../research/memory-maps/01-why-the-maps-fill.md), section 5 | link 18 and link 11; with D18.15 |
| YRD9 | Other phones: the Odin 3 (512.800.72, a test build) with prewarm on and 7,563 keys was at 52,284 maps (80 %) two minutes after loading, outcome not stated; a Galaxy S25 (system driver, v0.3.25, Android 17, uncapped) logged 57,807 (88 %) last and aborted with `std::bad_alloc`. | [8E] | report | [memory-maps/03](../../research/memory-maps/03-the-fold-7-map-budget.md), section 5 | link 18; the prewarm figure is new beside D7.23 |
| YRD10 | At line 1488 the session had 34,467 real maps to spare (65,530 − 31,063): about 7 area loads like line 1077's (about 4,500 each), or 3 rises like the largest (8,955); the rest of the prewarm list (3,469 keys; 1,875 pipelines live) under 1,000 kgsl maps; the same play without the arena about +4,500 at line 1488, still under 75 %. From 14 s to 95 s the count rose about 250 maps a second, which would reach the limit within three minutes if it went on; it cannot, as prewarm ends and the guest block slowed after the 40 % step, by an amount not measured. | [inferred] (from [F7] counts) | report | [memory-maps/03](../../research/memory-maps/03-the-fold-7-map-budget.md), section 6 | link 18 |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|
| YRL1 | Without the arena the driver's blocks cost about 5 maps a pipeline (2.6 blocks times about 2 maps), and the Odin 3's crash session fits (5.4); since the replay never destroys pipelines, the count only grows. So the official app's long sessions meet the limit, and the arena is what keeps the F7 build away from it. | YRD2, YRD3, YRD4, YPD1 (staged), D7.23 | link 18 |
| YRL2 | On the Fold 7 with the arena, the driver's blocks and kgsl maps follow image views as well as pipelines (0.63 to 0.68 blocks a pipeline in prewarm, 1.13 to 1.19 after an area load), which fits the Odin 3's block jumps at area changes (YOD1). A single "0.63 to 1.19 blocks a pipeline" (FPS 06, 3.4) mixes the two phases. | YRD8, YOD1 (staged), YQD4 (staged) | link 18 and link 11 |
| YRL3 | The guest block, Banana Native's own, is the largest and fastest-growing part with the arena (YRD5), so the remaining risk is a long session with many area loads; the 30-minute session decides whether the Fold 7 needs anything beyond the arena. | YRD5, YRD10, YQL1 (staged) | link 18 |

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|
| YRO1 | Whether the arena holds for 30 minutes on this driver (`maps-open-long-session`) | One 30-minute session on the F7 build from a cool start (it can be run A, O9.2), log shared and read with `f7 maps log`; in a session past 75 % (about 49,000 real maps) note which group grew, whether the arena refused blocks and whether prewarm still ran | The phone, a cool start | Whether the Fold 7 needs anything beyond the arena |
| YRO2 | Who owns the `/kgsl-3d0` maps (`maps-open-kgsl-owner`) | At one spot, compare readings across a scene with new images and no new pipelines, and across the prewarm's end; the `maps outside` tables give kgsl by size | The phone; a log with `DM_VK_MAPS_HIST` tables | Whether image views (descriptors) or pipelines (shader code) drive them |
| YRO3 | What prewarm costs in maps on the Fold 7 | One session with `DM_VK_PREWARM=0`, the same route, read at the same times | The phone | Whether prewarm or the guest block is the early riser |
| YRO4 | Whether destroying a pipeline frees its driver blocks (`maps-open-destroy-frees`) | Upstream only: the replay never destroys pipelines | Banana Native upstream | Whether a pipeline cache limit could also cap maps |

## Corrections found

- `research/fps/06-memory-and-platform-stability.md`, section 3.4: its range of 0.63 to 1.19 arena blocks a pipeline mixes two phases (0.63 to 0.68 while prewarm made pipelines; 1.13 to 1.19 after an area load), as `research/memory-maps/01-why-the-maps-fill.md` section 5 splits it. Already noted in YA (`research-fps-link11`); the memory-map track is the newer source.
