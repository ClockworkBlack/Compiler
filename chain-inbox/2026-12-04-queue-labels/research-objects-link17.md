# research/objects, link 17: Ocarina's distance and vegetation settings, items, and Banana Native's diagnostic tools and switches

> **Slice:** `research-objects-link17` · **Prefix:** `KV` · **Sections:** 4 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 10 of 13 data lines (marked `src` or `repo`)

The most important finding for testing: Banana's "Part of the picture is not drawn" notice counts only device causes (refused pipelines and shaders, mesh draws without mesh shaders, missing features) above 5 % of draws over two 300-frame windows from frame 900, so pipelines still compiling never raise it and a run without the notice can still be full of warm-up pop-in (KVD8). Full vegetation on cost +0.3 ms at an AYN Odin 3 Kokiri spot, not separable from noise (KVD2), and the Foliage distance switch takes 25–200 % though the menu stops at 35 % (KVD1). The diagnostic switches the folder lists for A/B runs are confirmed in Banana's switch list at `f885e9e7` (KVD10 to KVD13). Not traced: Hookshot's 150 % foliage flicker and the slingshot report on nxnative's Mac.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| 2.7 Distance sliders, Full vegetation and the game's own detail levels | [objects/01](../../research/objects/01-symptoms-causes-fixes.md), section 2.7 | KVD1, KVD2, KVD3, KVD4, KVD5; the Castle Town draw-distance figures staged as KYD1; Foliage distance 25 % as YFD2; Full vegetation on an Adreno 840 as TYD1, UCD2; the handheld detail levels as KUD5 | D7.3, D18.12, C3.3 |
| 2.9 Items and effects | [objects/01](../../research/objects/01-symptoms-causes-fixes.md), section 2.9 | KVD6, KVD7 | D6.22 |
| 2. Tools in the release app | [objects/04](../../research/objects/04-test-and-diagnosis.md), section 2 | KVD8, KVD9; the #576 hold staged as KUD1 | D4.31, S4.1 |
| 4. A/B switches | [objects/04](../../research/objects/04-test-and-diagnosis.md), section 4 | KVD10, KVD11, KVD12, KVD13; `DM_VK_PUSH_AFTER_SET` staged as KTD14; the occlusion switch as KPD2 | D6.18, D3.22 |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| KVD1 | Ocarina's Foliage distance (Game settings › Advanced, experimental) offers Long 75 %, Medium 50 % and Short 35 %, Auto being the game's own; it sets `DM_OOT_FOLIAGE_DISTANCE`, which accepts 25 to 200 % of the game's foliage draw distances on six observation gates (`oot_foliage.c`), so values beyond the menu are reachable only through the environment (game note at `f885e9e7`) | [doc] | src | [objects/01](../../research/objects/01-symptoms-causes-fixes.md), section 2.7 | link 17; adds to D7.3, YFD2 |
| KVD2 | AYN Odin 3, System driver, Kokiri standing spot, Performance preset, 60 fps cap (game note, 26 Nov 2026, build `ba6094da`): Full vegetation on cost +0.3 ms of GPU at the median (30.3 against 30.0 ms; 2 of 6 pairs, n = 2 against 3) and `DM_OOT_LOD_SCALE=0.5` −1.15 ms (5 of 9 pairs); both 95 % intervals cross zero, so neither is separable from stock there | [8E] (AYN Odin 3) | src | [objects/01](../../research/objects/01-symptoms-causes-fixes.md), section 2.7 | link 18; adds to D18.12, TYD1 (the Adreno 840's 1.7 ms) |
| KVD3 | Full vegetation off leaves out seven reviewed depth-and-colour draw pairs of near-field ferns and leafy plants everywhere; three other pairs stay drawn because their shaders declare guest writes (game note at `f885e9e7`): a constant omission, not pop-in | [doc] | src | [objects/01](../../research/objects/01-symptoms-causes-fixes.md), section 2.7 | link 18; adds to D18.12 |
| KVD4 | Banana issue #418 (17 Nov 2026, open): an AYN Odin 3 Pro (12 GB, Android 15) on a Turnip v30 build: wrong shadows on every map with Turnip only, and red rectangles at the Temple of Time and the Great Fairy area with Draw distance at Medium; still under 30 fps in Hyrule Castle on Turnip | [8E] (AYN Odin 3 Pro) | src | [objects/01](../../research/objects/01-symptoms-causes-fixes.md), section 2.7 | link 12 |
| KVD5 | Hookshot, a PC recompile of the same game, found far foliage flickering when its foliage distance went past 150 %; nobody has tried Banana's switch above 100 % (per the folder; Hookshot's guide not opened) | [other] (a PC recompile) | report | [objects/01](../../research/objects/01-symptoms-causes-fixes.md), section 2.7 | link 17 |
| KVD6 | No Banana or PC-recompile source the folder read names an item, pickup or token that fails to draw; the one item named anywhere is Link's slingshot, which on nxnative's Mac host left white streaks and lost parts for a frame, from a uniform-read bound that Banana's Android path never had | [doc] | report | [objects/01](../../research/objects/01-symptoms-causes-fixes.md), section 2.9 | link 6 |
| KVD7 | Banana issue #301 (15 Nov 2026, Adreno 740, Qualcomm v863.1, Keep cave walls on): in the Kokiri shop the counter flashes white from time to time, and a yellow stain shows on the floor near the Rupee and chest mini-game building; none of it on Turnip T30 | [report] (a player's Adreno 740 device) | src | [objects/01](../../research/objects/01-symptoms-causes-fixes.md), section 2.9 | link 6 |
| KVD8 | Banana's skipped-work notice ("Part of the picture is not drawn", `DM_VK_SKIP_WARN`, default 5 %, Settings › Advanced) fires only when more than that share of draws and dispatches is skipped for device causes (pipelines and shaders the driver refused, mesh draws without `VK_EXT_mesh_shader`, missing features) in two 300-frame windows in a row from frame 900; draws skipped while a pipeline compiles are not among its causes (`docs/env_switches.tsv` and `docs/advanced_settings.tsv` at `f885e9e7`) | [doc] | src | [objects/04](../../research/objects/04-test-and-diagnosis.md), section 2 | link 18; adds to D6.11 |
| KVD9 | The Building shaders label ("Building shaders (N)") counts shaders not yet translated, whose draws are skipped while N is above 0; it does not count Vulkan pipeline compiles (per the folder) | [doc] | report | [objects/04](../../research/objects/04-test-and-diagnosis.md), section 2 | link 18 |
| KVD10 | `DM_VK_OQ_SPLIT_EVERY=<n>` (live) closes the depth pass at only every n-th report while Keep cave walls is on; its default is the profile's `occlusion_split_every`, 3 for Ocarina, 1 for a profile without it; it exists on `android` from #629 (30 Nov 2026), not in v0.3.54 (`docs/env_switches.tsv` at `f885e9e7`) | [doc] | src | [objects/04](../../research/objects/04-test-and-diagnosis.md), section 4 | link 18; adds to D6.18 (the F7 build's spacing slider) |
| KVD11 | `DM_VK_GUEST_FPCR=1` (restart) lets the replay threads and the driver's compiles keep the game's inherited FPCR (often flush-to-zero), as before 8 Nov 2026; in that mode the pipeline cache keeps no file, so every pipeline is made again (`docs/env_switches.tsv` at `f885e9e7`) | [doc] | src | [objects/04](../../research/objects/04-test-and-diagnosis.md), section 4 | link 18; adds to KQD3 |
| KVD12 | `DM_VK_PSO_WAIT_MS` (live, 200 by default) set to 0 queues every missing graphics pipeline and skips its draws at once, bringing the pre-24-Nov skips back on purpose (`docs/env_switches.tsv` at `f885e9e7`) | [doc] | src | [objects/04](../../research/objects/04-test-and-diagnosis.md), section 4 | link 18; adds to D6.22 |
| KVD13 | `DM_VK_NANSCAN=1` (restart, needs push descriptors; not for play) scans the float colour attachments after every render pass, and the float storage images each dispatch wrote, for NaN or infinite texels and logs the passes with any (frame, attachment, shaders); `2` also splits passes to find the draw (`docs/env_switches.tsv` at `f885e9e7`) | [doc] | src | [objects/04](../../research/objects/04-test-and-diagnosis.md), section 4 | link 18; adds to KTD17 (the mist's NaN) |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|
| KVL1 | A test run cannot use the absence of the skipped-work notice as proof that nothing was skipped: warm-up skips never count toward it, and it looks only from frame 900 on. The pipeline summary's `draws skipped waiting` total is the measure for warm-up loss | KVD8, D6.11 | link 6 (D6.11) |

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|

## Corrections found

None.
