# expert/dolphin, link 19 (queued under link 3): Dolphin's configuration layers and their precedence

> **Slice:** `expert-dolphin-link3` · **Prefix:** `QH` · **Sections:** 1 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 7 of 8 data lines (src)

> **Folded into the chain on 6 Dec 2026:** QHD1 and QHD2 are chain D23.32, QHD3 and QHD4 are D23.33, QHD5 is D23.34, QHD6 is D23.35, QHD7 and QHD8 are D23.36; QHL1 is L23.10, QHL2 is L23.11; QHO1 is O23.2. The note's `[src]` lines were taken as read in the expert note, labelled [doc], not re-read at the pin.

How Dolphin decides which value of a setting wins, re-read at the pinned tree (`44f6a703cbf2`). It belongs to link 19 (the kit's GN7E69.ini and Dolphin's settings), not link 3. What matters on the phone: a game INI's value beats the global one while the game runs, and Android writes a global setting with `LAYER_BASE_OR_CURRENT`, so changing in the global menu a key that the game's INI also sets lands in the run-only layer and is not saved; that is the mechanism under D19.17's backend override and under O19.1.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| 4. Layers and their precedence | [expert/dolphin/08](../../expert/dolphin/08-config-and-game-inis.md), section 4 | QHD1–QHD8 | D19.17 (a game INI's `GFXBackend` is honoured on Android), D19.53 (how game INIs are found) |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| QHD1 | Dolphin's `enum class LayerType` (`Source/Core/Common/Config/Enums.h`), in ascending priority: `Base`, `CommandLine`, `GlobalGame`, `LocalGame`, `Movie`, `Netplay`, `CurrentRun`, `Meta`; `SEARCH_ORDER` holds the first seven from `CurrentRun` down to `Base`; `Meta` means "the merged value" | [doc] | src | [expert/dolphin/08](../../expert/dolphin/08-config-and-game-inis.md), section 4 | link 19: a user game INI (`LocalGame`) beats Dolphin's own game INI (`GlobalGame`) and the global settings (`Base`) |
| QHD2 | `GetActiveLayerForConfig()` (`Source/Core/Common/Config/Config.cpp`) returns the first layer in `SEARCH_ORDER` that holds the key, else `Base`; section and key names compare case-insensitively (`strcasecmp` in `ConfigInfo.cpp`) | [doc] | src | [expert/dolphin/08](../../expert/dolphin/08-config-and-game-inis.md), section 4 | link 19: `[Video_Settings]` and `[video_settings]` are the same section in the kit's INI |
| QHD3 | The `GlobalGame` and `LocalGame` layers are added when the running game's ID changes (`SConfig::SetRunningGameMetadata()`) and on Android by `NativeConfig.loadGameInis`; `BootManager::RestoreConfig()` clears `CurrentRun` and removes the `Movie`, `Netplay`, `GlobalGame` and `LocalGame` layers (`Source/Core/Core/BootManager.cpp`) | [doc] | src | [expert/dolphin/08](../../expert/dolphin/08-config-and-game-inis.md), section 4 | link 19: GN7E69.ini applies only while that game runs |
| QHD4 | Only `Base` (by `Config::Save()`) and `LocalGame` (the user's game INI) are saved; `CommandLine`, `Netplay` and `CurrentRun` never are, and `Movie` goes into the `.dtm` header | [doc] | report | [expert/dolphin/08](../../expert/dolphin/08-config-and-game-inis.md), section 4 | link 19: nothing set at boot or from the command line survives a restart |
| QHD5 | `Config::SetBaseOrCurrent(info, v)` writes `Base` when `Base` is the active layer for that key, else `CurrentRun` (`Source/Core/Common/Config/Config.h`). Dolphin for Android writes every non-game setting with `NativeConfig.LAYER_BASE_OR_CURRENT` (`Settings.kt`: `LAYER_LOCAL_GAME` only when the settings are game-specific) | [doc] | src | [expert/dolphin/08](../../expert/dolphin/08-config-and-game-inis.md), section 4 | link 19: on the phone, changing a key in the global menu while a game INI sets it changes only the current run, unsaved |
| QHD6 | `BootManager::BootCore()` uses `Config::SetCurrent()` for values decided at boot (region and language, PAL60, `FastDiscSpeed` for Riivolution, Triforce devices); `CurrentRun` overrides every other layer until the run ends | [doc] | src | [expert/dolphin/08](../../expert/dolphin/08-config-and-game-inis.md), section 4 | link 19: a boot-time value cannot be overridden from GN7E69.ini |
| QHD7 | A Dolphin config layer saves itself when destroyed: `Layer::~Layer()` calls `Save()` (`Source/Core/Common/Config/Layer.cpp`), which writes only if dirty; the Qt game dialog relies on it ("Layer only auto-saves when it is destroyed", `GameConfigWidget.cpp`) | [doc] | src | [expert/dolphin/08](../../expert/dolphin/08-config-and-game-inis.md), section 4 | link 19: D19.12's report that a force-stop lost a change fits a layer never destroyed [inferred] |
| QHD8 | `Layer::Set(info, Config::DefaultState{})` deletes the key; "Reset to default" in a game's settings removes the line rather than writing the default | [doc] | src | [expert/dolphin/08](../../expert/dolphin/08-config-and-game-inis.md), section 4 | link 19: a reset game setting falls through to Dolphin's own GN7.ini, not to the global default |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|
| QHL1 | For NFL Street, settings belong in the user game INI (`LocalGame`), which beats both Dolphin's GN7.ini and the global values; a global change to a key the INI also sets does not stick (it goes to `CurrentRun`), so an A/B must edit the game INI or the game's own settings screen, never the global menu | QHD1, QHD5, D19.17, D19.37 | link 19: refines C19.2 and O19.2's method |
| QHL2 | D19.12's lost change after a force-stop has a likely source-level cause: Dolphin writes a layer when it is destroyed or saved, and a force-stop destroys nothing | QHD7, D19.12 | link 19: D19.12 was "not checked in source"; still a lead until tried |

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|
| QHO1 | Whether Dolphin for Android saves a game setting when the settings screen closes by Back, Home, or only on leaving the game | Change one game setting, leave by each route, force-stop, read `GameSettings/<ID>.ini` | phone, adb | QHL2, D19.12 |

## Corrections found

None.
