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
| D18.326 | Banana Native v0.3.54's Foliage distance for Ocarina (an Advanced row, live, stored per game) offers Long (75%), Medium (50%) and Short (35%) beside its default "Full (the game's own)" (`docs/advanced_settings.tsv`); its switch `DM_OOT_FOLIAGE_DISTANCE` scales the game's six foliage distances and takes up to 200 %, so values past the menu, such as 25 % or over 100 %, are set only through the environment. Refines D6.9: the Foliage distance menu's three stops and the switch's range up to 200 %. | [doc] | [objects/01](../research/objects/01-symptoms-causes-fixes.md), section 2.7; F7 patch 0012 (`banana/patches/0012-Banana-Native-F7-four-live-A-B-sliders-for-Ocarina-a.patch`), the row it replaces |
| D18.327 | Hookshot, a PC recompile of the same Ocarina build, found far foliage flickering with its foliage distance past 150 %; nobody has tried Banana Native's `DM_OOT_FOLIAGE_DISTANCE` above the game's own distances (100 %), so the objects study (4 Dec 2026) says to leave Foliage distance at the game's own. | [other] (Hookshot, a PC recompile); [report] | [objects/01](../research/objects/01-symptoms-causes-fixes.md), section 2.7 |

## Logic

| ID | From | Therefore |
|---|---|---|
| L18.43 | D18.102, D18.165, D18.166, D18.43, D6.22, B18.7 (rejected) | With the cache warm (D18.102), Background pipelines had three pipelines to decide in runs A and E of 4 Dec together, all shaders first met in that run, made in 67–342 ms (D18.166). Off, each would have held one frame for that long, well under half a second, instead of costing up to 5 skipped draws; D18.43 puts the same choice at a hitch of seconds on an Odin 3 [inferred]. With the prewarm list unfinished it is another matter: on 2 Dec most pipelines the prewarm had not reached were made on the frame path with the switch on (D18.165), which is B18.7's reason for not holding the prewarm. |
| L18.44 | D18.265, D18.75, D18.28, D18.27 | Of the four levers on Banana Native's frame-rate vote (DEFAULT compatibility, touch boost off, the ALWAYS change strategy, a vote after every new swapchain), Android 16's source supports DEFAULT as the value for game content but does not show which of them keeps the inner panel at 30 Hz. |
| L18.45 | D18.265, D18.75, D18.27, D18.170 | A possible, untested reason for the inner screen's return to 120 Hz on 1 Dec: if its 120 to 30 Hz switch is not seamless, the runner's ONLY_IF_SEAMLESS vote leaves it at 120. The first inner swapchains read 30 Hz, so this explains at most part of it [inferred]. |
| L18.46 | D18.278, D18.126, D10.14, D7.169 | Banana Native's memory class rules (the eighth-of-RAM texture reserve while memory stalls, the low-RAM profile keys) stop at a MemTotal of 12 GiB, and the owner's phone reads 15,103 MiB, so none applies there: whether RAM saver is needed on the 16 GB phone is read from its own log (MemAvailable and swap), not from the 12 GB phones' results. Refines L18.30: the texture reserve's rule also stops at 12 GiB, and the phone's own log decides RAM saver. |
| L18.47 | D18.308, D18.309, D18.238, L18.4, C18.2 | A Turnip arm for Ocarina in Banana Native risks the compile storm of its first minutes: on Turnip some shaders take 8–22 s every run, and three or four at once held about 27,000 driver blocks and 54,000 memory maps and took free memory under 1 GB, with stutter, and a crash after four unknown long compiles; the owner's system-driver runs have not met it. Such an arm's first session is a warm-up, not a test, as for a new cache. Refines L18.4: on Turnip the first session also risks a compile storm and a map crash. |
| L18.48 | D18.252, D7.166, D18.25, C7.5 | One extra rendered frame at a 15–25 fps base, the range report 07 uses for Ocarina here, is 40–67 ms more input latency, on top of the GPU time the generator takes from a GPU that is already the limit: frame generation stays off while proving a floor [inferred]. |
| L18.49 | D18.325, D18.102, D18.165, D18.166, D3.21, C18.2 | A warm cache on this chip and driver family brings a start to play in seconds with almost no skipped draws: 4,250 pipelines in 3.6 s and 1 skip on a Galaxy S25, and on this phone 3,286 in 3.5 s at run A's start, with 5 skips in the run. A run on this phone that skips hundreds of draws or holds for minutes ran on a cache that was empty or thrown away (D3.21), or before its prewarm finished (D18.165), and is a warm-up, not a test [inferred]. |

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
