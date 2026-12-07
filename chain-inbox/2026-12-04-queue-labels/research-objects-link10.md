# research/objects, link 10: the Fold 7 and its Galaxy S25 relatives as Banana Native sees them

> **Slice:** `research-objects-link10` · **Prefix:** `KW` · **Sections:** 2 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 0 of 0 data lines (as staged: 3 of 6) (marked `src` or `repo`)

The most important finding: a Galaxy S25's Banana Native log (attached to issue #248, System driver `0x80320040`, build `f61dec9117` of 26 Mar 2026) shows the same CPU cap pair as this phone, 1,996 / 1,958 MHz, at thermal status 1 with headroom 0.92, about 12 s into the run, after a status-1 reading with both clusters at full clock (KWD2): a second phone of the family capped at the same row. The same log has no pipeline libraries, no mesh shading, 32 push descriptors, no placed maps and 11,113 MiB of MemTotal (KWD1). A contributor's own Fold 7 (SM-F966W, Android 16) reported 10.9 GiB of RAM to Banana (KWD3). The rest of section 8 is held (the owner's driver D6.4, the heat cuts D5.3, the compile times D6.10) or staged (the carrier Fold 7's `0x80320040`, XZD21); Game Booster's per-game settings rest on secondary sources (KWD5).

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| 8. Fold 7 specifics | [objects/03](../../research/objects/03-settings-profile.md), section 8 | KWD1, KWD2, KWD4, KWD5; the 10.9 GiB as KWD3; the cache loss on a Fold 7 as KUD3; the Lon Lon kills are held (D7.11); the carrier Fold 7's driver staged as XZD21 | D6.4, D5.3, D6.10, D7.11, D18.26 |
| Samsung and the Fold 7 | [objects/sources](../../research/objects/sources.md), "Samsung and the Fold 7" | KWD3, KWD6 | — |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|
| KWL1 | A Galaxy S25 on another driver build shows the same 1,996 / 1,958 MHz pair at a low thermal status that this phone showed at status 0; with the pair a row of Samsung's S25 limiter table, this supports a Samsung policy applied to the app rather than heat, as C5.13 holds, now seen on a second phone of the family | KWD2, C5.13, D10.51 | link 5 (C5.13) |

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|

## Corrections found

- KPD7 (slice research-objects-link6-01) says issue #248 carries no log; its log is an attachment of the opening post, read here (KWD1, KWD2).
