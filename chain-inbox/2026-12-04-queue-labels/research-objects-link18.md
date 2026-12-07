# research/objects, link 18: Banana Native's warm-up hold, pipeline-cache saves and the game's own look

> **Slice:** `research-objects-link18` · **Prefix:** `KU` · **Sections:** 5 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 1 of 1 data lines (as staged: 4 of 8) (marked `src` or `repo`)

The most important finding answers a staged lead: the Galaxy S25 warm start behind "3,634 graphics pipelines in 1.5 s with one draw skipped" is the log attached to Banana issue #248 (v0.3.20, System driver `0x80320040`), whose opening post looked empty; it prewarmed 4,250 of 4,389 keys in 3.6 s on 4 threads and had 3,634 graphics and 616 compute pipelines by frame 300, 1,466 ms creating, 1 draw skipped (KUD2; answers KQD7). PR #659's slow-save fix came from a Fold 7, but a contributor's, not the owner's: one 1.2–2.2 s pipeline was compiled again at every start because Android killed the game before the 20 s save (KUD3). PR #576's hold runs up to 300 s on `android` and keeps Turnip at one compile at a time (KUD1). The game-behaviour section rests on guides and reviews that were not opened here (KUD5 to KUD8, all `report`).

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| 2.4 Prewarm, the profile's seed and the "Compiling shaders" hold | [objects/01](../../research/objects/01-symptoms-causes-fixes.md), section 2.4 | KUD1, KUD2; #697 staged as KRD8; the four prewarm threads are held (D18.44) | D18.4, D18.44, D3.21 |
| 2.5 The pipeline cache is lost or reset | [objects/01](../../research/objects/01-symptoms-causes-fixes.md), section 2.5 | KUD3, KUD4; the 20 s save staged as TAD14; the 15–23 s freeze as TXD29 | D3.21 |
| 5. The game's own behaviour | [objects/01](../../research/objects/01-symptoms-causes-fixes.md), section 5 | KUD5, KUD6, KUD7, KUD8 | D18.26 |
| Other Android runners of the same game | [objects/sources](../../research/objects/sources.md), "Other Android runners of the same game" | nothing new: a source list (the Turnip builds behind the gold report are staged as KXD2; Swap2-Native's Turnip flicker as KTD10) | — |
| The game on the console | [objects/sources](../../research/objects/sources.md), "The game on the console" | nothing new: a source list; it records that console footage was not reviewed | — |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| KUD4 | PR #659's kill test on an AYN Odin 3 (System driver, fresh cache, built together with #660): six background pipelines took 2.0–2.5 s; the app was force-stopped 5 s after the first of them, and the next start read the saved cache and made none of the six again (its longest frame 378 ms) | [8E] (AYN Odin 3) | src | [objects/01](../../research/objects/01-symptoms-causes-fixes.md), section 2.5 | link 18; adds to C18.3 |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|

## Corrections found

- KQD7 (slice research-objects-link6-02) and KPD7 (research-objects-link6-01) found no log in #248; the issue carries one as an attachment (read through the forge on 5 Dec 2026), and it holds the warm start (KUD2) and the S25 driver facts of objects/03, section 8 (KWD1, KWD2).
