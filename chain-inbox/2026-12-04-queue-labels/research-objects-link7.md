# research/objects, link 7: the settings profile's trade-offs

> **Slice:** `research-objects-link7` · **Prefix:** `KY` · **Sections:** 1 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 0 of 2 data lines (marked `src` or `repo`)

The trade-offs are nearly all in the chain: Keep cave walls' cost and the every-3rd spacing (D6.5), the Adreno 840 draw-distance savings (D3.8, staged YFD1), the 30 cap's cooler run (D3.14, L3.26) and System against Turnip (C3.1). Two figures are new and neither could be traced: the Long draw-distance step's 11 % saving in Hyrule Field, from upstream's Ocarina note (not reachable here), and a full shader library of about 720 MB "from player logs", with no log named.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| 7. Trade-offs | [objects/03-settings-profile](../../research/objects/03-settings-profile.md), section 7 | KYD1, KYD2; Keep cave walls' cost and spacing are D6.5, the castle market's 33.4 → 24.7 ms is staged as YFD1, Hyrule Field's 27.5 → 16.3 ms is D3.8, the 30 cap's 62–64 °C against 74 °C is D3.14, the Background pipelines trade-off D6.17 and D18.20, System against Turnip C3.1, the RAM saver YFD5 | D6.5, D3.8, D3.14, L3.26, D6.17, D18.20, C3.1 |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| KYD1 | On the Banana Native maintainers' Adreno 840 phone (system driver), Draw distance's Long step (300 game units) saved 11 % of GPU time in Hyrule Field against Auto, where 100 saved 41 % (27.5 → 16.3 ms); per the profile, from upstream's Ocarina game note, which was not reachable to re-read. | [other] (an Adreno 840 phone) | report | [objects/03-settings-profile](../../research/objects/03-settings-profile.md), section 7 | link 7; adds to D3.8: a mild distance cut buys little in open areas, so the 20 cap outdoors stays (C7.1) |
| KYD2 | Building Ocarina's full shader library is a one-off job that takes about 720 MB of storage; the profile gives "player logs" as the source and names none. Needs the log or the game note's figure. | [lead] | report | [objects/03-settings-profile](../../research/objects/03-settings-profile.md), section 7 | link 18; adds to L3.25 (prepare the pack and its shaders before playing) |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|

## Corrections found

None.
