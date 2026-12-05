# research/memory-maps, link 10: the limit's outlook, the Fold 7's six map readings, what to do, and three source lists

> **Slice:** `research-memory-maps-link10-01` · **Prefix:** `NF` · **Sections:** 8 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 2 of 4 data lines (marked `src` or `repo`)

Most important: the stored 1 Dec log's memory line at line 1487 splits the session's maps by owner, and the driver's share is the largest single group: 12,057 maps (kgsl plus dma-buf) against 8,347 for the guest and 5,501 for the guest's unmapped pieces. Also new: the app's own count at each of the six readings with its time (6,431 before the first frame to 31,694 after at least 119.7 s), read in the log. Nearly everything else in these sections was staged by the earlier memory-map slices (YPD1–YPD16, YQD1–YQD4, YRD1–YRD12, YOD1, YOD2) or is held (D7.23, D5.28, D11.18). Two small kernel and allocator settings are staged from the source list only, as the Android source pages are not reachable from here.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| 7. What could change it | [memory-maps/02](../../research/memory-maps/02-the-fold-7-limit.md), section 7 | nothing new: the limit's footing and who may raise it are staged as YPD7, YPD9, YPD10; the rest is advice (re-run the probe after an update, C10.1's hold) | C10.1, D7.23 |
| 1. The six readings | [memory-maps/03](../../research/memory-maps/03-the-fold-7-map-budget.md), section 1 | NFD2; the last reading is staged as YRD5, the first as YPD13, the 40 % step as YRD6, the rises as YQD3 | D7.23 |
| 2. What the 31,694 lines were at the end | [memory-maps/03](../../research/memory-maps/03-the-fold-7-map-budget.md), section 2 | NFD1; the groups are staged as YRD5, the 1,795 unmerged neighbours as YQD1 and YQD2 | — |
| What to do | [memory-maps/README](../../research/memory-maps/README.md), "What to do" | nothing new: advice; the levels are staged as YRD11, the probe as YPD14, `DM_VK_PREWARM=0` is D5.28 | D5.28 |
| The owner's phone [F7] | [memory-maps/sources](../../research/memory-maps/sources.md), "The owner's phone [F7]" | nothing new: the log lines it lists are staged (YPD10, YPD3, YRD7, YRD5, YRD6, YRD12, YPD15) or held (D11.18, D5.11) | D11.18, D5.11 |
| Linux and Android's kernel [doc] | [memory-maps/sources](../../research/memory-maps/sources.md), "Linux and Android's kernel [doc]" | NFD3; the rest staged as YPD2, YPD8, YPD11, YQD1, YQD2 | — |
| Android's policy and startup [doc] | [memory-maps/sources](../../research/memory-maps/sources.md), "Android's policy and startup [doc]" | nothing new: staged as YPD9 and YPD10 | — |
| Android's allocator, Scudo [doc] | [memory-maps/sources](../../research/memory-maps/sources.md), "Android's allocator, Scudo [doc]" | NFD4; the primary class, guard pages and the 32-entry cache are staged as YRD3 | — |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| NFD1 | The owner's Fold 7, Ocarina on a Banana Native F7 test build, stored 1 Dec 2026 log, line 1487 (just before the last map reading, after an audio line stamped 119.7 s at line 1406 and the app's move to the background): maps by owner, driver 12,057 (kgsl plus dma-buf, 143 MiB resident), guest 8,347 (424 MiB resident, 3,765 MiB in swap), guest unmapped 5,501, other anonymous 3,793, files 1,771, pools in files 238. | [F7] | repo | [memory-maps/03](../../research/memory-maps/03-the-fold-7-map-budget.md), section 2 | link 10 (and link 18); adds to D7.23 and YRD5 (staged); the memory figures of that line are staged as HAD6 |
| NFD2 | The same log's six map readings, as the app counts lines (pad lines in) against 65,530, each after the last long frame named: 6,431 (9 %) before the first frame (line 301), 11,767 (17 %) after 14.3 s, 13,945 (21 %) after 19.4 s, 22,900 (34 %) after 61.1 s, 27,371 (41 %) after 68.3 s (lines 453, 550, 888, 1077) and 31,694 (48 %) at line 1488, which comes after an audio line stamped 119.7 s (line 1406), not at the 94.8 s of the last long frame. | [F7] | repo | [memory-maps/03](../../research/memory-maps/03-the-fold-7-map-budget.md), section 1 | link 10; adds the middle readings to YPD13 and YRD5 (staged) and the time base to YQD3 |
| NFD3 | Android's common kernel android15-6.6 turns its page-size compatibility on by default (`DEFINE_STATIC_KEY_TRUE(pgsize_migration_enabled)` in `mm/pgsize_migration.c`), switched by `/sys/kernel/mm/pgsize_migration/enabled`; that feature prints the `[page size compat]` lines. | [doc] | report | [memory-maps/sources](../../research/memory-maps/sources.md), "Linux and Android's kernel [doc]" | link 10; adds the switch to YPD11 (staged); writing it needs root, which no Fold 7 has (D10.6) [inferred] |
| NFD4 | Android's Scudo allocator, `AndroidNormalConfig` (64-bit, `config/custom_scudo_config.h` on AOSP main), sets `DefaultReleaseToOsIntervalMs` to 0. | [doc] | report | [memory-maps/sources](../../research/memory-maps/sources.md), "Android's allocator, Scudo [doc]" | link 10; adds to YRD3 (staged) |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|

## Corrections found

- Section 1 times each reading by "the last `[longframe]` time before the line", so it puts the last reading (line 1488) at 94.8 s and section 3 calls 1077→1488 "26.5 s of play" (staged in YQD3). In the log the last long frame is at line 1292, and line 1406 already reads "at 119.7 s"; the background note follows, then line 1488. So the last reading is at least 25 s later than 94.8 s and partly in the background; HAD6 (staged) puts the memory line at about 131 s. Per-second rates built on 94.8 s are too high. Not a chain line's contradiction; a caution for folding YQD3, YRD5 and NFD2 in.
