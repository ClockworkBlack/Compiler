# Link 18, page 5: Banana Native, the app: lineage, settings, licence, the key change, continued

Page 5 of [link 18](18-banana-native.md), whose first page holds the question, what the link rests on and the earlier lines. Lines here continue link 18's numbering (`python3 kit/f7.py chain next 18` gives the next free IDs) and are never moved to another page.

## Data

| ID | Fact | Label | Source |
|---|---|---|---|
| D18.315 | On the same AYN Odin 3 (Qualcomm 512.800.72, 1 Dec 2026), of 400 sampled driver host blocks 95 % began with zeros and 2 % with SPIR-V, so the blocks are not obviously copies of shader code. | [8E] (AYN Odin 3) | [memory-maps/01](../research/memory-maps/01-why-the-maps-fill.md), section 3; `facts.json`, `maps-driver-blocks-per-pipeline`, `maps-driver-blocks-content` |
| D18.316 | Banana Native v0.3.54 coarsens its write tracking as its map count rises: 64 KiB blocks from 40 % of the limit, 256 KiB from 50 % (speculative compiles held), 1 MiB from 60 %, 4 MiB from 70 %, compaction past 75 %. The owner's Fold 7 log of 1 Dec 2026 shows the first step at 41 % (684 regions protected so far). | [doc]; [F7] | [memory-maps/01](../research/memory-maps/01-why-the-maps-fill.md), section 5; `kit/f7kit/maps.py`, `BANANA_LEVELS`, lines 27–33 |
| D18.317 | On the owner's Fold 7 (Banana Native F7 test build `775548b`, 1 Dec 2026, log line 1488) the 34,467 maps to spare (65,530 − 31,063) fit about 7 area loads like line 1077's (about 4,500 maps each) or 3 rises like the largest between two readings (8,955). | [inferred] (from [F7] counts) | [memory-maps/03](../research/memory-maps/03-the-fold-7-map-budget.md), section 6 |
| D18.318 | Same session (Fold 7, build `775548b`, 1 Dec 2026): the rest of the prewarm list (3,469 keys; 1,875 pipelines were live) would add under 1,000 kgsl maps (about 0.4 a pipeline), and the same play without the arena about 4,500 more maps at line 1488, still under 75 %. | [inferred] (from [F7] counts) | [memory-maps/03](../research/memory-maps/03-the-fold-7-map-budget.md), section 6 |
| D18.319 | Same session (Fold 7, build `775548b`, 1 Dec 2026): from 14 s to 95 s the map count rose about 250 a second, which would reach the limit within three minutes if it went on; it cannot, as prewarm ends and the guest block grew more slowly after the 40 % step, by an amount not measured. | [inferred] (from [F7] counts) | [memory-maps/03](../research/memory-maps/03-the-fold-7-map-budget.md), section 6 |
| D18.320 | Banana Native's Keep cave walls (Qualcomm) for Ocarina first shipped in v0.3.15 (13 Nov 2026) as an opt-in option and switches live since v0.3.40; v0.3.54's switch table gives why Ocarina's profile leaves the split off: it cost 2.3x the GPU time on an Adreno 840. | [doc] | [objects/01](../research/objects/01-symptoms-causes-fixes.md), section 1.1 |
| D18.321 | Banana Native's switch list (`docs/env_switches.tsv`) on `android` at `f885e9e7` (read 5 Dec 2026), as at v0.3.54, has neither `DM_VK_PUSH_AFTER_SET` (PR #661) nor `DM_VK_FS_NAN_ZERO` (PR #662): both live only in their open pull requests and in the F7 build. | [doc] | [objects/01](../research/objects/01-symptoms-causes-fixes.md), section 3.1 |
| D18.322 | AYN Odin 3, system driver, Kokiri standing spot, Performance preset, 60 fps cap (Banana Native's Ocarina game note, 26 Nov 2026, test build `ba6094da`): Full vegetation on cost +0.3 ms of GPU at the median (30.3 against 30.0 ms; 2 of 6 pairs) and `DM_OOT_LOD_SCALE=0.5` −1.15 ms (5 of 9 pairs); neither is separable from stock there. Refines D3.62: the same switch on an Odin 3, within noise. | [8E] (AYN Odin 3) | [objects/01](../research/objects/01-symptoms-causes-fixes.md), section 2.7 |
| D18.323 | Banana Native's Ocarina profile (game note at v0.3.54, line 352): Full vegetation off leaves out seven listed depth-and-colour draw pairs of near-field plants (denser ferns and leafy plants) everywhere; three other pairs include shaders that declare guest writes and stay drawn. A constant omission, not pop-in. Refines D18.12: what Full vegetation off leaves out. | [doc] | [objects/01](../research/objects/01-symptoms-causes-fixes.md), section 2.7 |
| D18.324 | Banana Native PR #576 (merged into `android` 30 Nov 2026, unreleased): the game waits behind a Compiling shaders screen (Skip) until the prewarm list is made, `DM_VK_PREPARE_SLOTS` (4) compiles at once, at most `DM_VK_PREPARE_MAX_S` (300 s), saving the cache meanwhile; its Ocarina run on Turnip held 204 s for 177 compiles. Refines D18.189: the pull request, its limits and its one Ocarina run. | [doc] | [objects/01](../research/objects/01-symptoms-causes-fixes.md), section 2.4; [build 3 dossiers](../banana/research/2026-12-02-build3/dossiers.json) |
| D18.325 | The log attached to Banana Native issue #248 (Galaxy S25, Android 16, v0.3.20, system driver `0x80320040`, a warm start): the prewarm made 4,250 of 4,389 pipeline keys of earlier runs in 3.6 s on 4 threads, and by frame 300 the run had 3,634 graphics and 616 compute pipelines, 1,466 ms creating, 1 draw skipped waiting. | [8E] (Galaxy S25) | [objects/01](../research/objects/01-symptoms-causes-fixes.md), section 2.4 |

## Logic

| ID | From | Therefore |
|---|---|---|

## Conclusions

| ID | From | Conclusion | Status |
|---|---|---|---|

## Settings: what can be changed without building anything

| ID | Setting | Where | Effect | State | From |
|---|---|---|---|---|---|

## Builds: what could be made, and what would prove it

| ID | Build | Rests on | Proof | Status |
|---|---|---|---|---|

## Open items: the data still missing

| ID | The missing data | How to get it | Needs | We expect | It decides |
|---|---|---|---|---|---|

## Where the detail is

| ID | Topic | Read | What is there |
|---|---|---|---|
