# 03 The Fold 7's map budget

Part of [memory-maps](README.md). Every Fold 7 number here comes from the one session log stored in this repository: [`2026-12-01-233021-fold7-oot-banana-f7.log`](../12-fold7-heat-fix/logs/2026-12-01-233021-fold7-oot-banana-f7.log) [F7]. That session ran:
- Ocarina of Time on the Banana Native F7 test build `775548b`, made before build 3, with the arena on (lines 1 and 143);
- the system driver 512.800.39 (line 163);
- prewarm on, with 3,469 pipeline keys from earlier runs on 4 threads (line 365).

It started at thermal status 4 ([report 12](../12-fold7-heat-fix/README.md)). Heat changes the frame rate, not the map count. `python3 kit/f7.py maps log` prints the same table from any log.

## 1. The six readings

"Real" is the app's line count less the 631 `[page size compat]` lines, which are not maps ([02](02-the-fold-7-limit.md) §4). The percent is of 65,530. Time is the last `[longframe]` time before the line.

| Log line | Time | App's lines (app's %) | Real maps (%) | Guest block | Outside it | kgsl | Live pipelines | Image views | Arena blocks |
|---|---|---|---|---|---|---|---|---|---|
| 301 | before the first frame | 6,431 (9 %) | 5,800 (8.9 %) | 1,774 | 4,657 | 116 | 1 | 19 | 0 |
| 453 | 14.3 s | 11,767 (17 %) | 11,136 (17.0 %) | 4,377 | 7,390 | 520 | 980 | 28 | 639 |
| 550 | 19.4 s | 13,945 (21 %) | 13,314 (20.3 %) | 5,910 | 8,035 | 784 | 1,583 | 31 | 991 |
| 888 | 61.1 s | 22,900 (34 %) | 22,269 (34.0 %) | 13,066 | 9,834 | 986 | 1,722 | 169 | 1,177 |
| 1077 | 68.3 s | 27,371 (41 %) | 26,740 (40.8 %) | 15,692 | 11,679 | 2,668 | 1,768 | 1,843 | 2,006 |
| 1488 | 94.8 s | 31,694 (48 %) | 31,063 (47.4 %) | 18,271 | 13,423 | 3,613 | 1,875 | 3,161 | 2,236 |

The guest block is the placed maps plus the anonymous pieces; the app's three parts add up to its total.

Milestones in the log:
- line 1076: "dirty-page tracking: in blocks of 64 KiB from now on", Banana Native's 40 % step;
- line 1081: the first map table;
- lines 1315 and 1492: two more tables;
- line 1504: the guest block's table.

## 2. What the 31,694 lines were at the end

| Group | Lines | Share | Source in the log |
|---|---|---|---|
| Guest block: anonymous pieces | 14,083 | 44.4 % | line 1488 |
| Guest block: placed dma-buf memory | 4,188 (in 4,052 segments) | 13.2 % | line 1488 |
| dma-buf outside the guest block | at least 4,044 | 12.8 % | lines 1493, 1496 and 1502 (a table lists only its largest groups) |
| `/kgsl-3d0`, the driver's GPU memory | 3,613 | 11.4 % | line 1488 |
| Files and libraries | 1,771 | 5.6 % | line 1487 |
| Anonymous, no access (`---p`): guards and reserved ranges | at least 1,682 | 5.3 % | lines 1495, 1497 and 1501 |
| `[page size compat]` (not maps) | at least 631 | 2.0 % | lines 1086 and 1091 |
| `[anon:scudo:secondary]` | at least 310 | 1.0 % | line 1500 |
| The rest: thread stacks, other anonymous maps, the arena (1), groups too small to list | about 1,372 | 4.3 % | by difference |

Inside the guest block (line 1504):
- 18,270 of the 18,271 maps touch the map before them;
- 1,795 of those have the same rights and name, but the kernel kept them apart;
- the largest groups are `---p` and `rw-p` pieces of 64 KiB or less (4,051 and 3,938) and `rw-p` pieces of up to 1 MiB (2,984).

The memory lines give the same picture another way. Line 1487 reads "driver 143/141/1 MiB (12057 maps)": kgsl plus dma-buf, inside and outside. It also lists guest 8,347 maps, guest unmapped 5,501, files 1,771, other anonymous 3,793 and pools in files 238.

## 3. What each new thing costs, on this phone

These are rates between readings, so several things change at once in each interval [F7] for the counts, [inferred] for the split:

| Interval | What happened | Rise in real maps | Of which guest block | Of which kgsl | Pipelines | Views | Images |
|---|---|---|---|---|---|---|---|
| 301 → 550 | Prewarm builds pipelines; title and menus | +7,514 | +4,136 | +668 | +1,582 | +12 | +7 |
| 550 → 888 | Prewarm continues; the game starts | +8,955 | +7,156 | +202 | +139 | +138 | +94 |
| 888 → 1077 (7 s) | An area loads | +4,471 | +2,626 | +1,682 | +46 | +1,674 | +869 |
| 1077 → 1488 (26.5 s) | Play | +4,323 | +2,579 | +945 | +107 | +1,318 | +853 |

What follows from it:
- **Per pipeline, early:**
  - about 0.42 kgsl maps [F7];
  - 0.63 to 0.68 arena blocks, which cost no maps with the arena on [F7];
  - without the arena, about 2 maps each would come on top [inferred].
- **Per new image view, at the area load:** about 1 kgsl map [F7]. One area load cost about 4,500 maps in 7 s.
- **The guest block** grew in every interval: about 300 maps a second between lines 453 and 550, 370 a second during the area load, and about 100 a second after the 40 % step (lines 1077 → 1488) [F7]. It is the largest part, and it belongs to Banana Native, not the driver.

## 4. The other Fold 7 sessions of 1 December

From [FPS 06](../fps/06-memory-and-platform-stability.md) §3.4 (the owner's logs; these two are not stored in the repository) [F7]. The figures are the app's lines, pad lines not taken out:

| Build | Condition | App's lines | Outcome |
|---|---|---|---|
| Official v0.3.54, no arena | 19 minutes, 6 in play, 30 cap | 33,488 (51 %) when play began, 40,705 (62 %) at most | Killed in the background, not at the map limit |
| F7 build, arena, 22:23 | About 30 s in, at the title | 21,029 (32 %); arena 142 blocks, 0 refused | Closed by Android later in the save load, most likely for memory [inferred; corrected 5 Dec 2026], with 626 arena blocks and none refused |

The official app's session ran 19 minutes, and the stored F7 log ends after 95 s, so the two cannot be compared directly.

## 5. The same game on other phones

| Device, driver, build | Condition | Maps | Outcome | Label |
|---|---|---|---|---|
| AYN Odin 3, 512.800.72, test build | 3-minute walk, prewarm off | 36,825 without the arena, 30,069 with it | 19.0 and 19.1 fps | [8E] |
| Same | Long sessions, prewarm off | Without: 56,846 after 144,000 frames, 60,898 after 220,000. With: 45,498 after 185,000 | Without: crashed at 66,071 and 66,084. With: no map crash | [8E] |
| Same | Prewarm on, 7,563 keys | 52,284 (80 %) two minutes after loading | Not stated | [8E] |
| Galaxy S25, system driver, v0.3.25, Android 17 | Play, unlocked frame rate | 57,807 (88 %) in the last reading | `std::bad_alloc`, abort | [8E] |

## 6. What the remaining space buys

At line 1488 the session had **34,467 maps to spare** (65,530 − 31,063) [inferred, from F7 counts]. At this session's rates [inferred]:

| If the next minutes bring | They cost | Fit in 34,467 |
|---|---|---|
| Area loads like line 1077's | about 4,500 each | about 7 |
| Rises like the largest between two readings (lines 550 → 888) | 8,955 each | 3 |
| The rest of the prewarm list (3,469 keys; 1,875 pipelines were live) | about 0.4 kgsl maps a pipeline: under 1,000 | yes |
| The same play without the arena | about 2 more maps per driver block: +4,500 at line 1488 | still under 75 % |

From 14 s to 95 s the count rose by about 250 maps a second. At that pace the limit would come within three minutes. It cannot go on like that: prewarm finishes, and the guest block's growth slowed after the 40 % step. But how far it slows is not measured.

**The test that settles it** is one 30-minute session on the F7 build from a cool start (FPS 06's open question, STATE.md open item 2). Share the log afterwards; `f7 maps log` reads it. A session that crosses 75 % (about 49,000 real maps) is the one to look at:
- which group grew;
- whether the arena refused blocks;
- whether prewarm was still running.
