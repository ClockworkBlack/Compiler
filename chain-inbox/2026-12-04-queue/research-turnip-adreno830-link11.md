# research/turnip-adreno830, link 11: what each app offers, two tracker issues, and the Mesa merge requests to follow

> **Slice:** `research-turnip-adreno830-link11` · **Prefix:** `YU` · **Sections:** 3 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 0 of 0 data lines (as staged: 2 of 4)

> **Folded into the chain on 6 Dec 2026:** YUD1 is chain D18.144 (the picker's sources only; GameNative's defaults are held by D16.13), YUD2 D12.357, YUD3 D12.173, YUD4 D12.358; YUL1 is L12.72. Chain link 28 (`chain/28-q-gpu-a.md`).

None of the ten Mesa merge requests on the watch list was in Mesa main on 3 Dec 2026: at the pinned `d6cc2dc` no commit carries their Part-of trailers, Turnip offers none of pipeline binaries, descriptor heaps or device-generated commands, and it still forces direct (sysmem) rendering for any render pass with tessellation. The chain holds four of them (!44464, !45973, !46687, !39751); the other six are staged here. Also new: where Dolphin, Eden and Linux containers take a driver from, and two tracker issues, one of which ties a BotW shrine corruption on the A830 to Turnip's occlusion queries.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| 2. What each app offers or ships | [turnip-adreno830/03](../../research/turnip-adreno830/03-community-builds.md), section 2 | YUD1, YUD2 | D16.13, D17.5, L12.10 (GameNative's defaults and `nolrz` for "gen8"), D18.12 (Banana's system driver for Ocarina from `0x80320000`), S12.4, S12.6, D11.43 (Eden) |
| Issues in community trackers that touch the A830 | [turnip-adreno830/05](../../research/turnip-adreno830/05-known-issues-and-measurements.md), "Issues in community trackers that touch the A830" | YUD3 | S12.6 (V39), D6.13 (the occlusion cause open on Qualcomm's driver) |
| Upstream merge requests to follow | [turnip-adreno830/07](../../research/turnip-adreno830/07-watch-list.md), "Upstream merge requests to follow" | YUD4, YUL1 | D12.38, D12.67, L12.12 (!44464), B12.7, D12.40 (!45973), D12.14, B12.6 (!46687), D12.75 (!39751), D12.54, D15.25 (descriptor heaps) |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|

## Open items

None new (the watch list itself is the follow-up; D12.67 and D12.75 already track !44464 and !39751).

## Corrections found

None.
