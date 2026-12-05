# research/objects, link 6: gold-flash ranks 4 and 5, the settings notes, log lines and upstream state

> **Slice:** `research-objects-link6-02` · **Prefix:** `KQ` · **Sections:** 11 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 12 of 16 data lines (marked `src` or `repo`)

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
| KQD1 | Banana Native issue #267 (opened 14 Nov 2026, still open): on a vivo iQOO 13 (Snapdragon 8 Elite, Adreno 830) with a downloaded Qualcomm 891.14 driver on v0.3.22, Castle Town market NPCs and stall awnings drew as glowing white-green untextured shapes while the game ran 20–22 fps (GPU 37–44 ms); the material samples a slot as a 2D array where the game binds a 3D texture | [8E] (vivo iQOO 13) | src | [objects/02](../../research/objects/02-gold-flash.md), section 4.4 | link 6; adds to D6.16 (rank 4) |
| KQD2 | None of the five stored Ocarina logs of this phone (1, 2, 3 Dec and runs A and E of 4 Dec) has the #267 line `has no view of shape 0x9`; none of these sessions is recorded as reaching Castle Town | [F7] | repo | [objects/02](../../research/objects/02-gold-flash.md), section 4.4 | link 6; adds to D6.16 (rank 4 unseen here so far) |
| KQD3 | Banana's Vulkan replay threads ran with the game's flush-to-zero FPCR (`0x1000000`), which Qualcomm's pipeline compiles inherited; the host fixed it on 8 Nov 2026 (the Ocarina game note at `f885e9e7`, its over-bright picture entries) | [doc] | src | [objects/02](../../research/objects/02-gold-flash.md), section 4.5 | link 6; adds to D6.16 (rules out the flush-to-zero cause) |
| KQD4 | The fix is active on this phone: run A's log (4 Dec 2026) has one line `vk-replay: started with the game's FPCR 0x1000000, the host's (0) set` | [F7] | repo | [objects/02](../../research/objects/02-gold-flash.md), section 4.5 | link 6; adds to D6.16 |
| KQD5 | Banana Native v0.2.9 (10 Nov 2026) made SGSR 1 the default upscaler, with FSR 1 a choice, both replacing Ocarina's slower built-in upscaler (release notes); the FSR 1 NaN fault of Qualcomm's driver therefore needs FSR 1 picked by hand | [doc] | src | [objects/02](../../research/objects/02-gold-flash.md), section 5 | link 18; adds to L11.24 |
| KQD6 | With Keep cave walls on at every report, an Adreno 840 phone ran Ocarina at 5.4 fps; the option's own text in Stable says about 7 fps slower in the castle | [other] (an Adreno 840 phone) | report | [objects/03](../../research/objects/03-settings-profile.md), section 3 | link 6; adds to D6.5 |
| KQD7 | A Galaxy S25 warm start on Qualcomm's driver rebuilt 3,634 graphics pipelines from the cache in 1.5 s with one draw skipped. The folder cites Banana issues #183 and #248; not found in their logs or comments, nor in #338's (#183's log ran a downloaded 842.8 driver, #248's post has none). Needs its log named | [lead] | report | [objects/03](../../research/objects/03-settings-profile.md), section 3 | link 18; staged again as KUD2 (found: the log is attached to issue #248) |
| KQD8 | With Shaders while playing off and a library not built in full, Banana skips the draws of missing shaders for good, not only until they are translated | [doc] | report | [objects/03](../../research/objects/03-settings-profile.md), section 3 | link 18 |
| KQD9 | Banana's mesh arena of one submission is bound whole as one storage buffer, so it cannot pass the device's `maxStorageBufferRange`: 128 MiB on an Adreno 740 with both Turnip V39 and Qualcomm 819.2; Hyrule Field asked 139.6 MiB in one submission and logged `some mesh workgroups were not drawn` (PR #620's description) | [other] (an Adreno 740 handheld) | src | [objects/03](../../research/objects/03-settings-profile.md), section 9 | link 6; adds to D6.2, D6.21 |
| KQD10 | PR #620 (mesh arena per batch) and PR #524 (Ocarina's 12 GB memory caps) were still open and not mergeable on the forge on 4 Dec 2026; #661 and #662 also read open and not mergeable that day | [doc] | src | [objects/03](../../research/objects/03-settings-profile.md), section 9 | link 18; see Corrections (#662 "mergeable") |
| KQD11 | Run A's log (4 Dec 2026, F7 build, this phone) prints the lines the folder's table lists: `pipeline warmup (last 741.1 s): 1 pipelines waited (0 made in time, 1 timed out, 100 ms waiting), 2 draws skipped waiting`; 3 `not in the prewarm list` lines; and one `is a known damaged file: served as …` line (one of the three stand-ins the profile serves on a `.nup`) | [F7] | repo | [objects/04](../../research/objects/04-test-and-diagnosis.md), section 3 | link 6; adds to D6.11, D6.22 |
| KQD12 | PR #661 counted white pixels in two boxes over the Kokiri shards, at one save with the switch changed live: 5,045–5,142 and 2,037 with the push workaround off, 0 and 0 with it on (three screenshots) | [8E] (AYN Odin 3, per the PR) | src | [objects/04](../../research/objects/04-test-and-diagnosis.md), section 6 | link 6; adds to D6.16 (rank 3) |
| KQD13 | PR #662, on an AYN Odin 3 Portal (Adreno 830, 16 GB, Android 15) with the system driver `0x80320048`: with `DM_VK_FS_NAN_ZERO=0` the mist cloud covered 0.6–0.8 % of the picture in saturated white in three screenshots, against 0.0 % with the profile's rows on Turnip | [8E] (AYN Odin 3 Portal) | src | [objects/04](../../research/objects/04-test-and-diagnosis.md), section 6 | link 6 |
| KQD14 | Banana Native's lead maintainer answered issue #792 ("why no updates") on 2 Dec 2026: time is needed to sort out and test the last days' merges, and the new release is targeted for the following week | [doc] | src | [objects/05](../../research/objects/05-upstream-work.md), section 1 | link 18; adds to D18.3; see Corrections |
| KQD15 | More than 100 pull requests were merged into Banana's `android` branch between 30 Nov and 2 Dec 2026, none of them in an APK | [doc] | report | [objects/05](../../research/objects/05-upstream-work.md), section 1 | link 18 |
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
