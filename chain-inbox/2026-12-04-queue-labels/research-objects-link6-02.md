# research/objects, link 6: gold-flash ranks 4 and 5, the settings notes, log lines and upstream state

> **Slice:** `research-objects-link6-02` · **Prefix:** `KQ` · **Sections:** 11 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 2 of 3 data lines (as staged: 12 of 16) (marked `src` or `repo`)

The most important finding: Banana Native's lead maintainer answered issue #792 on 2 Dec 2026, "targeting a new release somewhen next week" (the week from 7 Dec), which the folder says nobody had done; with the two-week rule of D18.3 that puts the first release under the new key in the week of 7–13 Dec (KQD14, KQL1). Second, the phone's own run A log shows the flush-to-zero compile fix active (KQD4) and, in five stored logs, no line of the #267 3D-texture fault (KQD2). The pull-request counts behind the folder's counting methods (#661, #662) and the mesh arena's 128 MiB limit (#620) were re-read in the forge's API; #620 and #524 are still open. The kit already follows the project's new home, so the folder's last to-do is done (KQD16). Not traced: the Galaxy S25 warm start that rebuilt 3,634 pipelines in 1.5 s (KQD7).

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| 4.4 Rank 4: a 3D texture read as a 2D array (#267) | [objects/02](../../research/objects/02-gold-flash.md), section 4.4 | KQD1, KQD2 | D6.16 (rank 4 named) |
| 4.5 Rank 5: the lightmap layer read as layer 0 | [objects/02](../../research/objects/02-gold-flash.md), section 4.5 | KQD3, KQD4 (the layer typing itself is staged in slice research-objects-link6-01) | D6.16; YSO3 staged |
| 5. Ruled out | [objects/02](../../research/objects/02-gold-flash.md), section 5 | KQD5 (the rest: the flush-to-zero fix as KQD3, KQD4) | L11.24 (SGSR 1 is Banana's default) |
| 6. What has to happen upstream | [objects/02](../../research/objects/02-gold-flash.md), section 6 | nothing new: a list of asks and the advice to record a 60 fps clip with Share log | D6.16 |
| 3. Notes on the main settings | [objects/03](../../research/objects/03-settings-profile.md), section 3 | KQD6, KQD7, KQD8 | D6.5, D6.13, D6.15 (cost and spacing on an Odin 3), D6.9 (sliders, Full vegetation), D6.22 (the 200 ms wait), D18.34 (42,848 shaders) |
| 9. Open questions | [objects/03](../../research/objects/03-settings-profile.md), section 9 | KQD9, KQD10, KQO1 | O9.3 (the flicker A/B), D6.33 (the split's CPU cost), YSO2 staged (#661 on this driver) |
| 1. Before testing | [objects/04](../../research/objects/04-test-and-diagnosis.md), section 1 | nothing new: method only (warm cache, one change at a time, fixed conditions, a control run) | D6.19 (the A/B's conditions) |
| 3. Log lines to search for | [objects/04](../../research/objects/04-test-and-diagnosis.md), section 3 | KQD11 (and KQD2, KQD4 from the same logs) | D6.2 (the mesh-through-compute line), D6.11 (draws skipped waiting), D6.14 (occlusion counts) |
| 6. Counting methods | [objects/04](../../research/objects/04-test-and-diagnosis.md), section 6 | KQD12, KQD13 | D6.15 (screenshot and video-frame counts) |
| 1. Where things stand | [objects/05](../../research/objects/05-upstream-work.md), section 1 | KQD14, KQD15, KQL1 | D18.3 (release lineage, new key, at least two weeks), D6.1 (the owner's observation) |
| 4. What we can do from here | [objects/05](../../research/objects/05-upstream-work.md), section 4 | KQD16 | — |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| KQD8 | With Shaders while playing off and a library not built in full, Banana skips the draws of missing shaders for good, not only until they are translated | [doc] | report | [objects/03](../../research/objects/03-settings-profile.md), section 3 | link 18 |
| KQD14 | Banana Native's lead maintainer answered issue #792 ("why no updates") on 2 Dec 2026: time is needed to sort out and test the last days' merges, and the new release is targeted for the following week | [doc] | src | [objects/05](../../research/objects/05-upstream-work.md), section 1 | link 18; adds to D18.3; see Corrections |
| KQD16 | The kit already names the project's new home: `kit/watch/projects.json` watches `Wick3dPhant0m/BananaNative` (line 108) and the Ocarina manifest's `home` is the Wick3dPhant0m releases page (`kit/manifests/oot-switch2.json` line 22) | [doc] | repo | [objects/05](../../research/objects/05-upstream-work.md), section 4 | link 18; see Corrections |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|
| KQL1 | The first release under the new key is aimed at the week of 7–13 Dec 2026, at or soon after the earliest date the notes allowed (12 Dec); a maintainer's target, not a date announced on the releases page. The save backup and pack export of L3.23 should be done before then | KQD14, D18.3, L3.23 | link 18 (L3.23) |

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|
| KQO1 | This phone's `maxStorageBufferRange` on `0x80320027`; expected 128 MiB or more, as on the Adreno 740's drivers, though no Adreno 830 figure is read | A Vulkan Hardware Capability Viewer report of the driver (STATE open item 1 already asks for one), or the line in Banana's log if it prints it | The phone | Whether Hyrule Field's mesh batches can overflow on this phone, and so whether F7 patch 0006's larger arenas meet a device limit |

## Corrections found

- `research/objects/05-upstream-work.md`, section 1: "no maintainer has answered" #792 is wrong; the lead maintainer answered on 2 Dec with a target of the following week (KQD14).
- `research/objects/05-upstream-work.md`, section 4, item 4: the manifest and the release watch no longer name `moceure`; both name Wick3dPhant0m's home (KQD16).
- `research/objects/01-symptoms-causes-fixes.md`, section 3.5, and 05 section 3, item 5 (outside this slice's sections): PR #662 is said to be mergeable after its 1 Dec rebase; the forge read it not mergeable on 4 Dec (KQD10).
