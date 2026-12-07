# research/objects, link 6: symptom causes in Banana Native, from the release map to the texture pool

> **Slice:** `research-objects-link6-01` · **Prefix:** `KP` · **Sections:** 11 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 6 of 8 data lines (as staged: 17 of 23) (marked `src` or `repo`)

The most important finding is the phone's own: texture pool reads do report on this phone's driver `0x80320027`. The report says the owner's only log line (one readback, 0 IDs) cannot tell; the stored logs of 2 and 4 Dec show 3,879 and then 444,401 IDs read, so lightmaps reached only through the pool are made on this driver (KPD19). Second, a correction: the Galaxy S25 flicker report #183, which the folder cites as Samsung's `0x80320040` driver, ran a downloaded Qualcomm 842.8 driver in its first log (KPD6). Most other facts were re-read at Banana Native's forge (docs at commit `f885e9e7`, release notes and issues through the forge's API) or in DroidPlay's raw docs; the chain held only the occlusion mechanism (D6.13), the release lineage of v0.3.54 (D18.3) and the gold-flash ranks (D6.16, D6.17). Not traced to an origin: the lighting-clear count on an Adreno 840, the synchronous build of mesh compute forms, the v0.3.25 grass-wind fix and the reflection-cube fault in another runner.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| 0. Builds, and where to look | [objects/01](../../research/objects/01-symptoms-causes-fixes.md), section 0 | KPD1 | D18.3 (v0.3.54 is v0.3.51's code plus the notice; next release at least two weeks after 28 Nov) |
| 1.2 Occlusion counting must stay on | [objects/01](../../research/objects/01-symptoms-causes-fixes.md), section 1.2 | KPD2, KPD3, KPD4 | D6.32 (`DM_VK_OCCLUSION=0` reads every report as 1) |
| 1.3 Open flicker reports on Qualcomm drivers (tracker #546) | [objects/01](../../research/objects/01-symptoms-causes-fixes.md), section 1.3 | KPD5, KPD6, KPD7, KPD8 | D6.13 (#546 as the open root cause) |
| 1.5 Lighting work out of order (fixed) | [objects/01](../../research/objects/01-symptoms-causes-fixes.md), section 1.5 | KPD9, KPD10 | — |
| 2.6 New scenery freezes the frame on a cold cache (compute mesh forms) | [objects/01](../../research/objects/01-symptoms-causes-fixes.md), section 2.6 | KPD11 | D6.2 (every mesh draw on this phone takes the compute path); D3.1 and L3.15 (Turnip about 20 % behind on an Odin 3) |
| 3.4 The whole frame white and gold (lightmap layer carried as float bits) | [objects/01](../../research/objects/01-symptoms-causes-fixes.md), section 3.4 | KPD12, KPD13, KPD14 | D6.16 (rank 5 named only) |
| 3.6 Glowing objects with "Hidden layers off" (the Speedhack) | [objects/01](../../research/objects/01-symptoms-causes-fixes.md), section 3.6 | KPD15, KPD16 | S18.8 (the switch, state unknown) |
| 3.9 Black pond and wrong reflections (cube faces in the wrong layers) | [objects/01](../../research/objects/01-symptoms-causes-fixes.md), section 3.9 | KPD17, KPD18 | — |
| 4.1 Lit surfaces black for a frame or two after a load | [objects/01](../../research/objects/01-symptoms-causes-fixes.md), section 4.1 | KPD19, KPD20, KPD21, KPL1 | D6.28 (the pool-read line as a later step) |
| 4.4 Keep the shader library current | [objects/01](../../research/objects/01-symptoms-causes-fixes.md), section 4.4 | KPD22, KPD23 | — |
| 4.2 Rank 2: shaders missing from a code-only pack | [objects/02](../../research/objects/02-gold-flash.md), section 4.2 | nothing new: the rank and its test (Background pipelines Off leaves rank 2, turns rank 1 into freezes) are held | D6.16, D6.17; YSO1 staged (is the pack code-only) |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| KPD1 | Banana Native v0.3.55-preview (28 Nov 2026) is, by its own release notes, the preview line of v0.3.53-preview plus the hand-over notice and nothing else; v0.3.54 of the same day says the same of its own line (release notes read through the forge's API) | [doc] | src | [objects/01](../../research/objects/01-symptoms-causes-fixes.md), section 0 | link 18; adds to D18.3 (which gives only v0.3.54's lineage) |
| KPD4 | `DM_VK_OQ_REUSE`, a switch of other runners, is not in Banana Native's switch list (`docs/env_switches.tsv` at `f885e9e7`), so setting it in Banana does nothing | [doc] | src | [objects/01](../../research/objects/01-symptoms-causes-fixes.md), section 1.2 | link 18 |
| KPD8 | Banana Native issue #338 (15 Nov 2026, open, Galaxy S25, Android 17, v0.3.25, System driver): crashes leaving the Deku Tree after Gohma or during the cut scene, and 7–14 fps in Gohma's dungeon where it had run 30; its log has memory maps at 54,975–57,807 of 65,530 | [8E] (Galaxy S25) | src | [objects/01](../../research/objects/01-symptoms-causes-fixes.md), section 1.3 | link 10; adds to D3.11 (which cites #338 for kills) |
| KPD15 | Banana's "Hidden layers off" (the Speedhack) sends the profile's `skip_layers` keys to `DM_VK_SKIP_FS`, which drops every draw of those pixel shaders everywhere; key `5684f5e658eda176` was a lit material nothing covers in Castle Town, so stalls, barrels, stone walls, banners and signs glowed white-green or showed the sky's colour on Qualcomm's driver every run; the key left the profile on 16 Nov 2026 (`rendering.md`, "Hidden layers that are not hidden everywhere") | [doc] | src | [objects/01](../../research/objects/01-symptoms-causes-fixes.md), section 3.6 | link 18; adds to S18.8 (keep it off) |
| KPD16 | Preview's Recommended card turns Hidden layers off on for Turnip, so on Preview with Turnip choose Custom; the key's removal is in every release since v0.3.40 | [doc] | report | [objects/01](../../research/objects/01-symptoms-causes-fixes.md), section 3.6 | link 18; adds to S18.8 |
| KPD20 | On an Adreno 840 with Qualcomm's driver `0x8034a02c`, Banana's 128 KiB texture-use bitmap was never written by shaders while it sat in the same descriptor set as the pool's 2^20 sampled images (Link's house walls stayed black; Turnip V39 wrote it); every write landed with the bitmap in a set of its own, which is now set 2 binding 0 on every driver (`rendering.md`, "Texture pool reads report nothing on Qualcomm's driver") | [other] (an Adreno 840 phone) | src | [objects/01](../../research/objects/01-symptoms-causes-fixes.md), section 4.1 | link 11 |
| KPD22 | v0.3.25 (15 Nov 2026) changed the shader translator (upstream nxnative's, PR #316). A game prepared earlier keeps its old shaders: its tile says "Ready · update" and its page shows a "Shader update available" card with an Update shaders button; a first Prepare gets the new shaders (release notes) | [doc] | src | [objects/01](../../research/objects/01-symptoms-causes-fixes.md), section 4.4 | link 18 |
| KPD23 | Fixes that live in the translated library, not the app: the grass wind flicker (blades shifting ten times a second, fixed by v0.3.25's translator), 46 depth-writing pixel shaders that exported the wrong register, and the fog's white veil; a library built by an older release keeps them. Not found in v0.3.25's notes or by search of `shaders.md`; needs the folder's source for each | [doc] | report | [objects/01](../../research/objects/01-symptoms-causes-fixes.md), section 4.4 | link 18 |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|
| KPL1 | Rank 11 of the gold flash (pool-only textures black for a frame or two) cannot be a lasting fault on this phone: the driver writes the bitmap and Banana makes the read textures (thousands of IDs, about a hundred images, none evicted and re-read in runs A and E). It can still cost the frame that first reads a texture after a load, as on every driver | KPD19, KPD20, KPD21, D6.16 | link 6 (D6.16) |

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|
| KPO1 | Whether this phone's Kokiri pond turns black as the camera rises (the reflection-cube fault of another runner on an Odin 3); expected: no, as DroidPlay's replay on `0x8032004a` drew it right and Banana has no report | Stand at the Kokiri pond in a cool, warm-cache session and pitch the camera up slowly; screenshots at three pitches | The phone | Whether a cube-layer workaround is needed here at all |

## Corrections found

- `research/objects/01-symptoms-causes-fixes.md`, section 1.3 (and 03 section 3, "Galaxy S25 logs on `0x80320040` report no graphics pipeline libraries [M, issues #183 and #248]"): #183's log ran a downloaded Qualcomm 842.8 driver that reports version `0x80320040`, not Samsung's system driver, and #248's opening post has no log. The "no pipeline libraries" line in #183 is that custom driver's.
- `research/objects/01-symptoms-causes-fixes.md`, section 4.1: "The owner's Fold 7 log on `0x80320027` has only the first line (one readback, 0 IDs), which cannot tell" is overtaken by the logs of 2 and 4 Dec (KPD19): reporting works on this driver.
