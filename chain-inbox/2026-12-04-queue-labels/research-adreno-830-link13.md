# research/adreno-830, link 13: the horizon note's translation layers and apps (section 5)

> **Slice:** `research-adreno-830-link13` · **Prefix:** `US` · **Sections:** 3 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 3 of 3 data lines (marked `src` or `repo`)

Almost all of section 5 is already in the chain: DXVK 3.2's present-timing conditions (D14.28), VKD3D-Proton 3.1's Qualcomm fixes (D15.26), FEX-2611's SHA and ARM64EC lines (D13.21) and their overlap with patch 0003 (L13.18), GameNative's releases and FEX defaults (D1.14, D16.2, L1.19), Banana Native's key change (D18.3) and the 11.0-3 question (L13.5, B13.8). New here: Banana Native v0.3.44 (18 Nov 2026) already listed "a GPU clock floor", four days before the v0.3.51 floor that D18.23 dates, and the newest Ludashi and WinNative releases on 3 Dec. All three were re-read in this repository (the source pool's release record and the note's verification).

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| Takeaway | [adreno-830/notes/horizon](../../research/adreno-830/notes/horizon.md), "5. Translation layers and the apps", under Takeaway | nothing new: restates the Cited Findings below (D15.26, D13.21, L1.19, D14.28, D18.3) | D15.26, D13.21, L1.19, D14.28, D18.3 |
| Cited Findings | [adreno-830/notes/horizon](../../research/adreno-830/notes/horizon.md), "5. Translation layers and the apps", under Cited Findings | USD1, USD2, USD3; DXVK 3.2's "Improved VRAM eviction logic" is staged as VOD13, v1.4.0-prerelease's Gamescope default as YAD24, "Rockstar: launch without internet" in the fps slices, Adreno 85x and the UBWC hint as UED33; Dolphin 2609b is D19.2 (dev build 2609-332 is older than the pinned 2609-336, QYD4) | D14.28, D15.26, D13.21, D1.14, D16.2, D18.3, D19.2, L1.19 |
| Inferences | [adreno-830/notes/horizon](../../research/adreno-830/notes/horizon.md), "5. Translation layers and the apps", under Inferences | nothing new: DXVK 3.2 changes nothing with VSync off (D14.28, C14.5), VKD3D-Proton 3.1 stays (C15.4), patch 0003 stays (L13.18, C13.6), an 11.0-3 port waits (L13.5, B13.8) | D14.28, C14.5, C15.4, L13.18, C13.6, L13.5, B13.8 |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| USD1 | Banana Native v0.3.44 (18 Nov 2026) lists "a GPU clock floor" among its changes (with a Mario Tennis Fever 30 fps cap and a wider Donkey Kong Bananza camera); v0.3.45 (19 Nov) "Fixes v0.3.44's crash at boot in every game". Release notes as the source pool records them (`research/pool/projects/banana-native.md`). | [doc] | repo | [adreno-830/notes/horizon](../../research/adreno-830/notes/horizon.md), "5. Translation layers and the apps", under Cited Findings | link 18; adds to D18.23, which dates the cap-driven clock floor to v0.3.51 (22 Nov): a floor of some kind came four days earlier; whether it is the same mechanism is unread |
| USD2 | Winlator Ludashi 5.0 came out on 13 Nov 2026 and its hotfix on 28 Nov 2026 ("Fixed empty-window composition in X++ addressing black overlays in games"), the newest release on 3 Dec 2026 (release feed quoted in the horizon verification, row horizon-44). | [doc] | repo | [adreno-830/notes/horizon](../../research/adreno-830/notes/horizon.md), "5. Translation layers and the apps", under Cited Findings | link 4; adds to D4.34 (the other front-ends change nothing for the Fold 7) |
| USD3 | WinNative's newest release on 3 Dec 2026 was still v0.8.0-beta of 12 Oct 2026; its WN-Turnip builds later appear on Adreno 830 phones in FauxVkDB (release feed quoted in the horizon verification, row horizon-44). | [doc] | repo | [adreno-830/notes/horizon](../../research/adreno-830/notes/horizon.md), "5. Translation layers and the apps", under Cited Findings | link 4; adds to D4.34 |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|

## Corrections found

None.
