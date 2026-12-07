# research/objects, link 11: Qualcomm-driver faults in Ocarina (occlusion counts, mesh path, push descriptors, mist NaN, colour reports)

> **Slice:** `research-objects-link11` · **Prefix:** `KT` · **Sections:** 11 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 9 of 9 data lines (as staged: 20 of 22) (marked `src` or `repo`)

The most important finding is on this phone: all five stored Ocarina logs print `push descriptors yes (32)` and turn #661's workaround on by driver ID 8, so the pattern behind the Kokiri sky shards (pushes and set binds alternating, as the game's root material needs 33 descriptors, one over the driver's 32) does occur on driver `0x80320027` (KTD11, KTD12); the workaround cost nothing measurable on an Odin 3 (KTD13). PR #629 adds what the chain lacks on the occlusion split: about 1,600 reports a frame in Hyrule Field and Castle Town, 136 render passes with no split against 1,565 at every report, and a stand-alone Vulkan test that counted exactly with up to 4,096 queries in one pass (KTD2, KTD3). Qualcomm's native mesh path has been off by default since 12 Nov because it drew foliage as white spikes on an Adreno 840 (KTD8). Already held: the cave-wall costs and spacing counts (D6.5, D6.13, D6.15), the 891.x foliage refusal (D18.17). Not traced to an origin: the Castle Town red column report (#409's comment was not opened) and the 3.5-times figure of #394.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| 1.1 Walls, rocks, trees and fences vanish or blink (Qualcomm occlusion counts) | [objects/01](../../research/objects/01-symptoms-causes-fixes.md), section 1.1 | KTD1, KTD2, KTD3, KTD4, KTD5 | D6.4, D6.5, D6.13, D6.15 |
| 1.4 Mesh draws through compute | [objects/01](../../research/objects/01-symptoms-causes-fixes.md), section 1.4 | KTD6, KTD7, KTD8, KTD9, KTD10; the 128 MiB limit and Hyrule Field's 139.6 MiB staged as KQD9; v0.3.13's fix as KRD18; Turnip R3's 20 % in L3.15 | D6.2, L3.15 |
| 2.8 Downloaded Qualcomm 891.x drivers skip foliage | [objects/01](../../research/objects/01-symptoms-causes-fixes.md), section 2.8 | nothing new: the refusal and the 16–49 % are held (D18.17) and staged (YFD21); the silent fall-back of a custom driver is staged as KXD4 | D18.17, L3.22 |
| 3.1 Sky-coloured shards in place of objects (Qualcomm push descriptors, PR #661) | [objects/01](../../research/objects/01-symptoms-causes-fixes.md), section 3.1 | KTD11, KTD12, KTD13, KTD14; #661's pixel counts staged as KQD12, its state as KQD10 | D6.16, D6.4 |
| 3.2 Clothes change colour with distance (Qualcomm) | [objects/01](../../research/objects/01-symptoms-causes-fixes.md), section 3.2 | KTD15, KTD16 | — |
| 3.5 White cloud at the Kokiri Forest exit (mist NaN, PR #662) | [objects/01](../../research/objects/01-symptoms-causes-fixes.md), section 3.5 | KTD17; its pixel counts staged as KQD13 | D6.16 (rank 9) |
| 3.8 Castle Town red column and orange glow | [objects/01](../../research/objects/01-symptoms-causes-fixes.md), section 3.8 | KTD18 | — |
| 3.11 Fixed colour faults (history) | [objects/01](../../research/objects/01-symptoms-causes-fixes.md), section 3.11 | KTD19; the flush-to-zero fix staged as KQD3, KQD4; FSR 1 and SGSR 1 as KQD5; the white sparkles as KTD6 | — |
| 4.3 Rank 3: Qualcomm's push-descriptor fault (PR #661) | [objects/02](../../research/objects/02-gold-flash.md), section 4.3 | nothing new: staged as KTD11, KTD12 (the same fault and the phone's 32 push descriptors); KTL1, KTO1 | D6.16 |
| 5. Test spots | [objects/04](../../research/objects/04-test-and-diagnosis.md), section 5 | KTD20; the spacing counts are held (D6.15), the Lon Lon kills (D7.11), the cube faces staged as KPD17 | D6.15, D7.11 |
| 3. Changes still needed | [objects/05](../../research/objects/05-upstream-work.md), section 3 | KTD21, KTD22; the other items are staged as KRD9, KRD11, KRD19, KRD20, KPD11 to KPD14, KPD17, KPD18, KQD10 | D6.5, D6.13 |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| KTD1 | Keep cave walls' history in Banana Native's release notes: v0.3.15 (13 Nov 2026) made the Qualcomm cave-wall fix (#210) an option, off by default because "it slowed some phones" (Game settings › Game › Keep cave walls (Qualcomm)); v0.3.40 (16 Nov 2026) made it switch live | [doc] | src | [objects/01](../../research/objects/01-symptoms-causes-fixes.md), section 1.1 | link 18; adds to D6.5, S18.6 |
| KTD7 | PR #620 (open), AYN Odin 2 (Adreno 740) on Turnip V39: on stock v0.3.51 Castle Town's submissions asked up to 76.3 MiB of mesh arena and grew each of the 6 arenas to 128 MiB; in Hyrule Field single batches of 128 draws asked 128.5–130.4 MiB; with the per-batch arena and its cap no batch outgrew it again, at medians of 15.9–20.3 fps; Qualcomm 819.2 on the same handheld logged no `not drawn` line in 12 min but hung entering Hyrule Field (#409) | [other] (AYN Odin 2, Adreno 740) | src | [objects/01](../../research/objects/01-symptoms-causes-fixes.md), section 1.4 | link 6; adds to D6.2, KQD9 |
| KTD8 | On an Adreno 840 phone with Qualcomm 842.44, the driver's native mesh path drew the foliage's depth-only prepass as glowing white zig-zag spikes (cause open, inside the driver by the evidence); since 12 Nov 2026 Banana leaves `VK_EXT_mesh_shader` off on Qualcomm's driver (driver ID 8) unless `DM_VK_MESH=1`, and the compute path drew every plant at the same 26–29 fps in Kokiri Forest, with Link's house at 50–52 fps against 34–44 (`rendering.md` at `f885e9e7`, "Depth-only mesh prepass drawn as spikes on Qualcomm's driver") | [other] (an Adreno 840 phone) | src | [objects/01](../../research/objects/01-symptoms-causes-fixes.md), section 1.4 | link 11; adds to D6.2 |
| KTD10 | Swap2-Native's Ocarina note (raw file, `mamcjr/Swap2-Native`, `main`, read 5 Dec 2026): on a POCO F7 Ultra in Kokiri Forest with Link still (20 Nov 2026), shadows and foliage flashed for single frames on Turnip only: peaks of 1.3–2.8 % of the picture, one such frame in 10 to 60, on Turnip V39 and its own Turnip, against at most 0.18 % on Qualcomm 891.14; all three drew through the compute mesh fallback; cause open | [8E] (POCO F7 Ultra) | src | [objects/01](../../research/objects/01-symptoms-causes-fixes.md), section 1.4 | link 12 |
| KTD14 | Neither `DM_VK_PUSH_AFTER_SET` (#661) nor `DM_VK_FS_NAN_ZERO` (#662) is in Banana's switch list on `android` at `f885e9e7` (`docs/env_switches.tsv`, read 5 Dec 2026): both live only in their open pull requests, and in the F7 build | [doc] | src | [objects/01](../../research/objects/01-symptoms-causes-fixes.md), section 3.1 | link 18; adds to KQD10 |
| KTD19 | A fixed fault: the fog's light classifier `9e6b00b050e30801` read 0 through every pointer loaded past the pool table's 64th entry, because a merge brought back a pool-table search cut to 6 steps (white veil, bleached Deku Tree cut scene); unrolling the search then made two mesh shaders abort Qualcomm's compiler (`std::bad_alloc`, about frame 1,800), so the search became a loop (Ocarina game note at `f885e9e7`) | [doc] | src | [objects/01](../../research/objects/01-symptoms-causes-fixes.md), section 3.11 | link 11; adds to D6.16 |
| KTD20 | Banana issue #495 (19 Nov 2026, AYN Odin 3 Ultra, 24 GB, Android 15, downloaded Qualcomm 891.14, v0.3.45): white flashing light on rocks, pillars and buildings and a pattern in the water in Zora's Domain; closed into #546, not traced | [8E] (AYN Odin 3 Ultra) | src | [objects/04](../../research/objects/04-test-and-diagnosis.md), section 5 | link 6 |
| KTD21 | NX2navi, a PC recompile of the same game, copies every uniform range a submission binds from CPU-written pools at the start of its replay and binds the copy (`vk_usnap.c`), because the game rewrites per-object uniform blocks soon after submitting the frame that reads them (`docs/architecture.md`, raw file, `main`, read 5 Dec 2026); Banana binds such ranges in place, and how often its gates already prevent a wrong read is unmeasured | [doc] | src | [objects/05](../../research/objects/05-upstream-work.md), section 3 | link 6; adds to D6.16 |
| KTD22 | PR #790, merged into `android` on 2 Dec 2026: imports captured compute keys into the Android pipeline prewarm, only with `DM_VK_PREWARM_COMPUTE_SEED=1`; validated on Donkey Kong Bananza on an AYN Thor; no Ocarina seed exists | [doc] | src | [objects/05](../../research/objects/05-upstream-work.md), section 3 | link 18; adds to KRD6, KRD8 |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|
| KTO1 | Whether driver `0x80320027` shows #661's Kokiri shards. Expected: yes, as it is an earlier build of the same 512.800 branch with the same 32 push descriptors | At a save between the big Kokiri roots on F7 build 4, screenshot pairs with `DM_VK_PUSH_AFTER_SET=0` and `=1` (each a restart through the game's switch file), on a warm cache | Phone | Whether the workaround matters on this phone, and whether shards seen with it on need another cause |

## Corrections found

- 01, section 3.5 and 05, section 3 call #662 "rebased on 1 Dec and mergeable"; the forge's API on 5 Dec reads it not mergeable (as KQD10 found on 4 Dec).
