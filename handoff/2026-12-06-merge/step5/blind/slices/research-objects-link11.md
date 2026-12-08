# research/objects, link 11: Qualcomm-driver faults in Ocarina (occlusion counts, mesh path, push descriptors, mist NaN, colour reports)

> A frozen copy of the rows below, taken on 6 Dec 2026 so that folds running at the same time do not move them. The slice's meta block and notes are in `chain-inbox/2026-12-04-queue-labels/research-objects-link11.md`.

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| KTD6 | Banana Native v0.3.24 (14 Nov 2026) shipped the fix for white edges and flicker on drivers without mesh shaders (the depth and colour passes' mesh results made to agree in position) as "a likely fix" and "not yet confirmed on a phone" (release notes); the folder records white grass streaks still seen on Turnip V39 on 23 Nov | [doc] | src | [objects/01](../../../../../research/objects/01-symptoms-causes-fixes.md), section 1.4 | link 6; adds to D6.16 |
| KTD9 | `DM_VK_MESH_EMU=0` skips the game's mesh programs: about 3.5 times less GPU work on an Adreno 740 on Turnip (#394, per the folder), but turf, foliage, houses and doors vanish | [other] (an Adreno 740 device, Turnip) | report | [objects/01](../../../../../research/objects/01-symptoms-causes-fixes.md), section 1.4 | link 6 |
