# research/memory-maps, link 10: the kernel's map limit on the Fold 7, and how to read it

> **Slice:** `research-memory-maps-link10` · **Prefix:** `YP` · **Sections:** 15 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 2 of 3 data lines (as staged: 8 of 16)

> **Folded into the chain on 6 Dec 2026:** YPD1 is chain D18.109, YPD2 D10.158, YPD3 D18.110, YPD4 D18.111 (the 25-hour wording kept as upstream's; 185,000 frames read as about 2.7 hours at 19 fps), YPD6 D18.112, YPD8 D10.159, YPD9 D10.160, YPD10 D10.161, YPD11 D10.162, YPD12 D10.163, YPD13 D18.113, YPD14 D10.164, YPD15 D18.114, YPL1 L10.40; YPD5 is held by D18.99, YPD7 by D10.135 (its reasons are D10.159–D10.161 and D10.163), YPO1 by O10.16, YPD16 and section 4 of 04 are cited from M25.3, section 2 of 04 from M25.2.

The chain holds the map crash only as "65,530 by default" (D7.23, D3.11). The memory-map track adds why: the limit is the kernel's default, only `init` may change it, and neither an app nor the adb shell may read it, so on the Fold 7 it is inferred, not read; and Banana Native's "N of 65530" counts lines, at least 631 of which on this phone are not maps, which is why every published crash sits 30 to 746 lines above 65,530. One figure is inconsistent: the arena's "25-hour session" ran 185,000 frames, about 2.5 hours at the walk's 19 fps.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| In short | [memory-maps/01](../../research/memory-maps/01-why-the-maps-fill.md), "In short" | YPD1 | D7.23, D4.40 |
| 1. What the kernel counts | [memory-maps/01](../../research/memory-maps/01-why-the-maps-fill.md), section 1 | YPD2 | — |
| 4. The fix the F7 build carries: the driver arena | [memory-maps/01](../../research/memory-maps/01-why-the-maps-fill.md), section 4 | YPD3, YPD4, YPD5 | D7.23, D18.15, YOD2 (staged) |
| 6. What each part costs, and what removes it | [memory-maps/01](../../research/memory-maps/01-why-the-maps-fill.md), section 6 | YPD6 | D18.15 (no placed maps on this driver), D11.19 |
| The answer | [memory-maps/02](../../research/memory-maps/02-the-fold-7-limit.md), "The answer" | YPD7 | D7.23, D3.11 |
| 1. Where 65,530 comes from | [memory-maps/02](../../research/memory-maps/02-the-fold-7-limit.md), section 1 | YPD8 | — |
| 2. Who may change it on Android | [memory-maps/02](../../research/memory-maps/02-the-fold-7-limit.md), section 2 | YPD9 | — |
| 3. Why nobody can read it | [memory-maps/02](../../research/memory-maps/02-the-fold-7-limit.md), section 3 | YPD10 | D10.11 (the doctor's plain adb reads) |
| 4. Lines that are not maps | [memory-maps/02](../../research/memory-maps/02-the-fold-7-limit.md), section 4 | YPD11, YPD12, YPL1 | D7.23, D3.11 |
| 5. What happens at the limit | [memory-maps/02](../../research/memory-maps/02-the-fold-7-limit.md), section 5 | YPD13 | D7.23 |
| 6. How to measure it: f7-maplimit | [memory-maps/02](../../research/memory-maps/02-the-fold-7-limit.md), section 6 | YPD14 | — |
| 4. The other Fold 7 sessions of 1 December | [memory-maps/03](../../research/memory-maps/03-the-fold-7-map-budget.md), section 4 | YPD15 | D7.23 (40,705 maps, 62 %; the earlier F7-build session's arena refused nothing) |
| 2. Once: measure the limit (about 5 minutes) | [memory-maps/04](../../research/memory-maps/04-what-to-watch-and-measure.md), section 2 | YPO1 | O9.11, O10.1 |
| 4. What does not work without root | [memory-maps/04](../../research/memory-maps/04-what-to-watch-and-measure.md), section 4 | nothing new: the same three limits as 02 section 3 (YPD9, YPD10) | — |
| How this folder fits the repository | [memory-maps/README](../../research/memory-maps/README.md), "How this folder fits the repository" | YPD16 | — |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| YPD5 | On the Fold 7 (F7 build, the stored log of 1 Dec, at 95 s): `driver arena: 2236 blocks live, 418.5 of 8192 MiB carved, 2889 carved and 144582 reused so far, 0 refused`; at about two maps a block, about 4,500 maps saved. | [F7]; [inferred] (maps saved) | repo | [memory-maps/01](../../research/memory-maps/01-why-the-maps-fill.md), section 4; `research/memory-maps/facts.json`, `maps-arena-fold7` | link 18 |
| YPD7 | The Fold 7's limit: 65,530 memory maps per process, inferred and not read on the phone. It rests on the kernel default, `init` being the only writer, stock startup scripts not writing it, the published 8 Elite crashes fitting it, and nothing on the phone saying otherwise; it would be wrong only if Samsung's own startup scripts set another value, which nobody has looked at. | [inferred] | report | [memory-maps/02](../../research/memory-maps/02-the-fold-7-limit.md), "The answer" | link 10; turns D7.23's "by default" into an open reading (YPO1) |
| YPD16 | The memory-map folder's `facts.json` is a chain of its own (each record's source, `rests_on`, `supersedes`, `used_by`); `kit/tests/test_maps.py` checks that every link resolves, labels are the repository's, and the kit's constants equal the facts (for example `FOLD7_LIMIT = 65530` with status `inferred`, `kit/f7kit/maps.py` lines 22–23, against `maps-limit-fold7`). | [doc] | repo | [memory-maps/README](../../research/memory-maps/README.md), "How this folder fits the repository"; `kit/tests/test_maps.py` lines 300–301 | link 10 and link 9 |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|
| YPO1 | The Fold 7's real map limit | On a cool phone with no game running: get `f7-maplimit` (Kit tests › Artifacts › `f7-maplimit-android-arm64`, or build it), then `python3 kit/f7.py maps limit --probe f7-maplimit` over wireless debugging (about 5 minutes) | The phone, adb | Whether YPD7's 65,530 holds; if not, `maps-limit-fold7`, `FOLD7_LIMIT` and STATE.md change |

## Corrections found

- `research/memory-maps/01-why-the-maps-fill.md`, section 4, and `facts.json` `maps-arena-long-session`: "A 25-hour session … 185,000 frames". 185,000 frames are about 2.7 hours at the walk's 19 fps or 1.7 hours at 30 fps; 25 hours would mean about 2 fps. Most likely "2.5-hour" [inferred]; to be checked against upstream `docs/reference/memory.md`. D7.23 gives no duration, so the chain is not affected.
