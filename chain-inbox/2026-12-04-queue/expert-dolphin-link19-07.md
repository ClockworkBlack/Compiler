# expert/dolphin, link 19: Dolphin for Android's start-up, JNI, threads, storage, input, platform hooks and launch; where its config files live and how a game's INI is matched

> **Slice:** `expert-dolphin-link19-07` · **Prefix:** `QW` · **Sections:** 19 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 4 of 10 data lines (as staged: 15 of 29)

These sections tell the chain how Dolphin for Android is put together where it touches the phone: its folders (shader caches in the app's external cache folder, so Android's "Clear cache" wipes them), the platform hooks it does and does not use (no performance hint, no game mode, no frame-rate request, no thread pinning), how another app starts a game, and which logcat tags to read. The most useful finding for the kit: Dolphin reads the `AutoStartFile` extra only in `MainActivity` or `TvMainActivity`, which is what the kit's manifest launch targets (D19.40), and hands the game on to `EmulationActivity` itself. Also: NFL Street 2's shipped GN7.ini sets only EFB access and Immediately Present XFB, while NFL Street 1's GNN.ini also raises SafeTextureCacheColorSamples to 512; and the battery fix that stops hotkey polling (`f0ef8001`) is not in 2609b.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| 4. Start-up and directory initialisation | [expert/dolphin/07](../../expert/dolphin/07-android-app.md), section 4 | QWD1, QWD2 | — |
| 5. The JNI bridge | [expert/dolphin/07](../../expert/dolphin/07-android-app.md), section 5 | QWD3, QWD4 | — |
| 6. Threads: who calls what | [expert/dolphin/07](../../expert/dolphin/07-android-app.md), section 6 | QWD5, QWD6 | — |
| 10. Storage | [expert/dolphin/07](../../expert/dolphin/07-android-app.md), section 10 | QWD7, QWD8, QWD9 | — |
| 11. Input | [expert/dolphin/07](../../expert/dolphin/07-android-app.md), section 11 | QWD10, QWD11 | — |
| 13. Performance-related platform integration: what is there and what is not | [expert/dolphin/07](../../expert/dolphin/07-android-app.md), section 13 | QWD12, QWD13, QWD14 | D19.56 (`isGame` true, no app category) |
| 14. Manifest, permissions, launching from other apps, TV, analytics | [expert/dolphin/07](../../expert/dolphin/07-android-app.md), section 14 | QWD15, QWD16 | D19.40 (AutoStartFile launch untested) |
| 15. Build, install side by side, capture logs | [expert/dolphin/07](../../expert/dolphin/07-android-app.md), section 15 | QWD17, QWD18 | — |
| How to check | [expert/dolphin/07](../../expert/dolphin/07-android-app.md), "How to check" | QWD19 | — |
| In flux at the pin | [expert/dolphin/07](../../expert/dolphin/07-android-app.md), "In flux at the pin" | QWD20 | — |
| Terms | [expert/dolphin/07](../../expert/dolphin/07-android-app.md), "Terms" | nothing new: definitions only | — |
| Not covered | [expert/dolphin/07](../../expert/dolphin/07-android-app.md), "Not covered" | QWD21 | — |
| 3. Where the files live | [expert/dolphin/08](../../expert/dolphin/08-config-and-game-inis.md), section 3 | QWD22 | — |
| 6.1 Matching a game | [expert/dolphin/08](../../expert/dolphin/08-config-and-game-inis.md), section 6.1 | QWD23 | D19.53 (the four file names) |
| 6.3 Saving | [expert/dolphin/08](../../expert/dolphin/08-config-and-game-inis.md), section 6.3 | QWD24 | — |
| 6.4 When the layers are loaded | [expert/dolphin/08](../../expert/dolphin/08-config-and-game-inis.md), section 6.4 | QWD25 | D19.17 (game INI backend honoured) |
| 7. What the tree ships for one game family: NFL Street | [expert/dolphin/08](../../expert/dolphin/08-config-and-game-inis.md), section 7 | QWD26 | D19.55 (GN7.ini by version), L19.20 (another ID matches nothing) |
| 10. Settings whose effect is on emulated behaviour | [expert/dolphin/08](../../expert/dolphin/08-config-and-game-inis.md), section 10 | QWD27, QWD28 | D19.9 (EFB access default) |
| Invariants | [expert/dolphin/08](../../expert/dolphin/08-config-and-game-inis.md), "Invariants" | QWD29 | — |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| QWD4 | Dolphin's `ContentHandler.kt` catches every exception around provider calls, because an exception escaping into native code 'leads to nasty crashes that often don't have stack traces that make sense'. | [doc] | report | [expert/dolphin/07](../../expert/dolphin/07-android-app.md), section 5 | link 19; new |
| QWD21 | The Android-app note did not cover the OpenGL ES path (`EGLHelper.kt`), libadrenotools or the input-mapping dialogs, and measured nothing on a Fold 7; its fold and unfold sequence is read from the code. | [doc] | report | [expert/dolphin/07](../../expert/dolphin/07-android-app.md), "Not covered" | link 19; agrees with D19.31 |
| QWD22 | Dolphin's main config files under the user directory: Config/Dolphin.ini (`Main`), Config/GFX.ini (`GFX`: `[Hardware]`, `[Settings]`, `[Enhancements]`, `[Hacks]`, `[GameSpecific]` and others), the controller INIs, Logger.ini and RetroAchievements.ini; per-game overrides in `GameSettings/<ID>.ini`. On Android the user directory is set by the app. | [doc] | report | [expert/dolphin/08](../../expert/dolphin/08-config-and-game-inis.md), section 3 | link 19; refines D19.37 (where the kit's INI lands) |
| QWD23 | At master `44f6a703`, Dolphin's `Data/Sys/GameSettings/` holds 9 one-letter files, 1,435 three-character files, 403 six-character files and 37 revision files; a later file in the order of D19.53 replaces the same key from an earlier one, and there is no other wildcard syntax. | [doc] | src | [expert/dolphin/08](../../expert/dolphin/08-config-and-game-inis.md), section 6.1 | link 19; refines D19.53 |
| QWD24 | Dolphin saves per-game settings only to the user's `<ID>r<rev>.ini` if that file exists, else `<ID>.ini`, never to a broader file ('it will likely cause issues with cheat codes and game patches'), and never saves controller systems except the Wii Remote source settings (`INIGameConfigLayerLoader::Save()`). | [doc] | report | [expert/dolphin/08](../../expert/dolphin/08-config-and-game-inis.md), section 6.3 | link 19; new: Edit Game Settings writes GameSettings/GN7E69.ini, the file the kit also writes |
| QWD25 | Dolphin adds the game layers when the running game ID changes (not for `00000000`), before `System::Initialize()`, and `Core::Init()` re-runs `PopulateBackendInfo()` 'in case a GameINI overrides the video backend setting'. | [doc] | report | [expert/dolphin/08](../../expert/dolphin/08-config-and-game-inis.md), section 6.4 | link 19; agrees with D19.17 |
| QWD26 | Dolphin's shipped NFL Street files at master: GNN.ini (GNNE69, GNNP69, NFL Street) sets `SafeTextureCacheColorSamples = 512` (default 128) and `ImmediateXFBEnable = False`; GN7.ini (GN7E69, GN7P69, NFL Street 2) sets `EFBAccessEnable = True` and `ImmediateXFBEnable = False`; there is no G.ini, no six-character or revision file for these IDs, and no file names NFL Street Reborn. | [doc] | src | [expert/dolphin/08](../../expert/dolphin/08-config-and-game-inis.md), section 7 | link 19; agrees with D19.55; adds that GN7.ini, unlike GNN.ini, leaves the texture-cache samples at 128 |
| QWD27 | Dolphin's emulation-side defaults include `AccurateFmadds` true (the one accuracy switch on by default), `FPRF`, `AccurateNaNs`, `FloatExceptions`, `DivByZeroExceptions`, `MMU` and `AccurateCPUCache` false, `Fastmem`, `PageTableFastmem`, `FastmemArena`, `JITFollowBranch` and `LargeEntryPointsMap` true (`MainSettings.cpp`). | [doc] | src | [expert/dolphin/08](../../expert/dolphin/08-config-and-game-inis.md), section 10 | link 19; new |
| QWD28 | Dolphin's GFX `Settings/SafeTextureCacheColorSamples` defaults to 128 (`GraphicsSettings.cpp`), `VertexLoaderType` to `Native`, `EnableGPUTextureDecoding` false, and `[Hacks]` `EFBEmulateFormatChanges` false and `VISkip` false. | [doc] | src | [expert/dolphin/08](../../expert/dolphin/08-config-and-game-inis.md), section 10 | link 19; new |
| QWD29 | In Dolphin the highest layer that holds a key wins, key by key, so a user's GFX.ini change has no effect for a game whose shipped INI sets the same key; only the LocalGame and Base layers write files, and values read at boot or back-end start change only at the next boot. | [doc] | report | [expert/dolphin/08](../../expert/dolphin/08-config-and-game-inis.md), "Invariants" | link 19; explains S19.7: GN7.ini's EFB access beats a global Skip EFB Access change |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|
| QWL1 | Dolphin's shader caches live in the app's cache folder, so Android's Clear cache, a storage clean-up tool, or a user-data export and import all leave NFL Street with empty caches; any of them makes the next session a warm-up, like a Dolphin update. | QWD7, QWD8, QUD13 | link 19; adds to O19.3 |

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|
| QWO1 | Whether the kit's `AutoStartFile` launch reaches the game on the phone, and with which path form | `adb shell am start -n org.dolphinemu.dolphinemu/.ui.main.MainActivity --es AutoStartFile <path>` with the image on the phone, then `adb logcat -s Dolphinemu DolphinEmuNative Dolphin` | adb, Dolphin 2609b, the image on the phone | Whether `f7 nfl` can start the game itself, or the owner starts it by hand |

## Corrections found

None.
