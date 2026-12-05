# research/objects, link 18: Banana Native's warm-up hold, pipeline-cache saves and the game's own look

> **Slice:** `research-objects-link18` · **Prefix:** `KU` · **Sections:** 5 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 4 of 8 data lines (marked `src` or `repo`)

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
| KUD1 | PR #576 (merged into `android` 30 Nov 2026): on a start whose pipeline cache lacks earlier runs' pipelines, the game waits until the prewarm list is made, with a Compiling shaders screen (count, time left, Skip) from 1 s in; the hold admits 4 compiles at once (`DM_VK_PREPARE_SLOTS`), fewer when memory or memory maps run short and 1 under RAM saver Strong, but Turnip keeps 1 unless set; it ends after `DM_VK_PREPARE_MAX_S`, 300 s (also in `docs/env_switches.tsv` at `f885e9e7`); the prewarm threads now save the cache during the hold, as before runs of Ocarina on Turnip stopped at 90 s and 200 s of a 204 s hold had saved nothing | [doc] | src | [objects/01](../../research/objects/01-symptoms-causes-fixes.md), section 2.4 | link 18; adds to D18.4 (Preview's 90 s hold) |
| KUD2 | The log attached to Banana issue #248 (Galaxy S25, Android 16, v0.3.20, System driver `0x80320040`, a warm start): the prewarm made 4,250 of 4,389 pipeline keys of earlier runs in 3.6 s on 4 threads, and by frame 300 the run had 3,634 graphics and 616 compute pipelines, 1,466 ms creating, 1 draw skipped waiting, background compiles 3 at once by memory | [8E] (Galaxy S25) | src | [objects/01](../../research/objects/01-symptoms-causes-fixes.md), section 2.4 | link 18; answers KQD7 (staged as a lead); adds to C18.3 |
| KUD3 | PR #659 (merged 30 Nov 2026): on a Galaxy Z Fold 7 (a contributor's, driver not named, not the owner's phone) Ocarina's pipeline `4b2a10fa4db26f2e`, 1.2–2.2 s to make, was compiled again at every start, because background pipelines over 1 s waited for the 20 s cache save and Android's low-memory killer ended the game first; since #659 any graphics pipeline over 1 s except prewarm's asks for a save 3 s after the last one, and a request inside that window waits instead of being dropped | [F7-other] (a Banana contributor's Fold 7, not the owner's) | src | [objects/01](../../research/objects/01-symptoms-causes-fixes.md), section 2.5 | link 18; adds to D3.21, TAD14 |
| KUD4 | PR #659's kill test on an AYN Odin 3 (System driver, fresh cache, built together with #660): six background pipelines took 2.0–2.5 s; the app was force-stopped 5 s after the first of them, and the next start read the saved cache and made none of the six again (its longest frame 378 ms) | [8E] (AYN Odin 3) | src | [objects/01](../../research/objects/01-symptoms-causes-fixes.md), section 2.5 | link 18; adds to C18.3 |
| KUD5 | Banana runs Ocarina in handheld mode on every Resolution preset, so models switch to simpler versions at the game's handheld distances (a start coefficient of 0.8 against 1.0 docked) and foliage uses its handheld set; docked mode exists only as a tester option (per the folder; the coefficient not found in the game note by search) | [doc] | report | [objects/01](../../research/objects/01-symptoms-causes-fixes.md), section 5 | link 18 |
| KUD6 | Upscaler Native (the game's own upscaler network) costs about 6 ms more GPU time than SGSR 1 on an Adreno 840 phone, and for Ocarina its row shows only with Settings › Help › Tester settings on (per the folder; origin not found) | [other] (an Adreno 840 phone) | report | [objects/01](../../research/objects/01-symptoms-causes-fixes.md), section 5 | link 18; adds to KQD5 |
| KUD7 | Grass fades in at the game's own patch radius, 30 m in Zora's Domain (Longshot PR #2929, a PC recompile; not opened here) | [report] | report | [objects/01](../../research/objects/01-symptoms-causes-fixes.md), section 5 | link 6 |
| KUD8 | Glows that the remake shows on the console too, by game guides: faint golden webs mark where a night-only Gold Skulltula will appear, the Echo Gem (which replaces the Stone of Agony) glows and chimes near one, Navi is a dynamic coloured light (blue or green, red when targeting), and Fairy Thoughts and Big Poe objects glow (guides not opened here) | [report] | report | [objects/01](../../research/objects/01-symptoms-causes-fixes.md), section 5 | link 6; adds to D6.6 (what is not a fault) |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|
| KUL1 | A warm cache on the same chip and driver family brings a start to play in seconds with almost no skipped draws (4,250 pipelines in 3.6 s, 1 skip on a Galaxy S25). A run on this phone that skips hundreds of draws or holds for minutes therefore ran on a cache that was empty or thrown away, and is a warm-up, not a test | KUD2, D3.21, C18.3 | link 18 (C18.3) |

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|

## Corrections found

- KQD7 (slice research-objects-link6-02) and KPD7 (research-objects-link6-01) found no log in #248; the issue carries one as an attachment (read through the forge on 5 Dec 2026), and it holds the warm start (KUD2) and the S25 driver facts of objects/03, section 8 (KWD1, KWD2).
