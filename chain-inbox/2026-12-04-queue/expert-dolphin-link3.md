# expert/dolphin, link 19 (queued under link 3): Dolphin's configuration layers and their precedence

> **Slice:** `expert-dolphin-link3` · **Prefix:** `QH` · **Sections:** 1 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 1 of 1 data lines (as staged: 7 of 8) (src)

> **Folded into the chain on 6 Dec 2026:** QHD1 and QHD2 are chain D19.68, QHD3 and QHD4 are D19.69, QHD5 is D19.70, QHD6 is D19.71, QHD7 and QHD8 are D19.72; QHL1 is L19.24, QHL2 is L19.25; QHO1 is O19.11. The note's `[src]` lines were taken as read in the expert note, labelled [doc], not re-read at the pin.

How Dolphin decides which value of a setting wins, re-read at the pinned tree (`44f6a703cbf2`). It belongs to link 19 (the kit's GN7E69.ini and Dolphin's settings), not link 3. What matters on the phone: a game INI's value beats the global one while the game runs, and Android writes a global setting with `LAYER_BASE_OR_CURRENT`, so changing in the global menu a key that the game's INI also sets lands in the run-only layer and is not saved; that is the mechanism under D19.17's backend override and under O19.1.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| 4. Layers and their precedence | [expert/dolphin/08](../../expert/dolphin/08-config-and-game-inis.md), section 4 | QHD1–QHD8 | D19.17 (a game INI's `GFXBackend` is honoured on Android), D19.53 (how game INIs are found) |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| QHD2 | `GetActiveLayerForConfig()` (`Source/Core/Common/Config/Config.cpp`) returns the first layer in `SEARCH_ORDER` that holds the key, else `Base`; section and key names compare case-insensitively (`strcasecmp` in `ConfigInfo.cpp`) | [doc] | src | [expert/dolphin/08](../../expert/dolphin/08-config-and-game-inis.md), section 4 | link 19: `[Video_Settings]` and `[video_settings]` are the same section in the kit's INI |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|

## Corrections found

None.
