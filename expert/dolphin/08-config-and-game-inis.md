# Configuration: the layered settings system and game INI files

> **Project:** Dolphin · **Pin:** `44f6a703cbf2` (3 Dec 2026) · **AI rules:** [short form](../00-ai-rules.md#dolphin)
> **Read this when:** a setting "does not stick" or differs between games; you need the INI key, section, default or file for a setting; you want to know what Dolphin ships for a game in `Data/Sys/GameSettings/`; you add a setting; Android and desktop disagree about a value.
> **Read first:** [02](02-core-threads-timing-state.md#6-touching-state-from-another-thread) for threads. [05](05-videocommon.md#6-configuration-latching-and-change-bits) for how graphics code latches GFX settings once per frame.
> **Covers:** `Source/Core/Common/Config/` (`Config.cpp`, `Config.h`, `ConfigInfo.h`, `Layer.cpp`, `Layer.h`, `Enums.h`), `Source/Core/Core/ConfigLoaders/` (`BaseConfigLoader.cpp`, `GameConfigLoader.cpp`, `IsSettingSaveable.cpp`; the movie and NetPlay loaders by name), `Source/Core/Core/Config/MainSettings.cpp`, `GraphicsSettings.cpp`, `SessionSettings.cpp`, `Source/Core/Core/ConfigManager.cpp`, `Source/Core/Core/BootManager.cpp`, `Source/Core/Common/CommonPaths.h`, `Source/Core/Common/IniFile.cpp`, `Source/Core/UICommon/UICommon.cpp`, `Source/Core/UICommon/CommandLineParse.cpp`, `Source/Core/VideoCommon/VideoConfig.cpp`, `Source/Android/jni/Config/NativeConfig.cpp`, the Android `DirectoryInitialization.kt`, `Data/Sys/GameSettings/`, and `git log` of these from January 2025 to the pin.

## 1. The model in one screen

Zone: all of this file is **host-side** configuration plumbing, except where a row says a setting's *effect* is emulated behaviour.

```
Config::Get(Config::MAIN_CPU_THREAD)            // Info<bool>{{System::Main, "Core", "CPUThread"}, default}
  → cached value valid for this config version? return it
  → else search layers, highest first:
       CurrentRun > Netplay > Movie > LocalGame > GlobalGame > CommandLine > Base
     first layer holding the key wins; parse it as T; on a parse failure → the Info's default
Base layer       ← User/Config/Dolphin.ini, GFX.ini, … (+ the Wii SYSCONF)      saved by Config::Save()
CommandLine      ← -C System.Section.Key=Value, -v, -a                           never saved
GlobalGame       ← Sys/GameSettings/{G,GNN,GNNE69,GNNE69r0}.ini                 never saved
LocalGame        ← User/GameSettings/{same names}.ini                            saved to <ID>.ini (or <ID>r<rev>.ini)
Movie, Netplay   ← the .dtm header, the NetPlay host's settings                 per run
CurrentRun       ← Config::SetCurrent() by code at boot or at run time           cleared after each run
```

- **A setting is a typed `Config::Info<T>`**: a `Location` (system, section, key) and a default. The Infos live in `Source/Core/Core/Config/*Settings.cpp`.
- **Every read searches the layers**, with a per-Info cache invalidated by a global version counter.
- **Game INI files are two layers**, one from Dolphin's own `Sys/GameSettings` and one from the user's `GameSettings`, each merged from up to four files per game.
- **Game INIs use legacy section names** (`[Video_Settings]`, `[Video_Hacks]`, …) that a table maps to real locations.
- **Graphics code does not read the layers directly**: it reads `g_ActiveConfig`, a struct copied from `g_Config` once per frame ([05](05-videocommon.md#6-configuration-latching-and-change-bits)).

## 2. Map

| File | What lives there | Start reading at |
|---|---|---|
| `Source/Core/Common/Config/Enums.h` | `LayerType`, `System`, `SEARCH_ORDER` | `enum class LayerType` |
| `Source/Core/Common/Config/ConfigInfo.h` | `Location`, `Info<T>`, `CachedValue<T>` | `class Info` |
| `Source/Core/Common/Config/Layer.h`, `Layer.cpp` | `Layer`, `ConfigLayerLoader`, `DefaultState` | `Layer::Get()`, `Layer::Set()` |
| `Source/Core/Common/Config/Config.h`, `Config.cpp` | `Get()`, `Set()`, `SetBase()`, `SetCurrent()`, `SetBaseOrCurrent()`, layers, callbacks | `GetAsString()`, `OnConfigChanged()` |
| `Source/Core/Core/Config/MainSettings.cpp` (and `GraphicsSettings.cpp`, `UISettings.cpp`, `SessionSettings.cpp`, `AchievementSettings.cpp`, `FreeLookSettings.cpp`, `NetplaySettings.cpp`, `SYSCONFSettings.cpp`, `WiimoteSettings.cpp`) | The `Info` declarations and defaults | `MAIN_CPU_THREAD`, `GFX_EFB_SCALE` |
| `Source/Core/Core/ConfigLoaders/BaseConfigLoader.cpp` | Base layer from and to the INI files and SYSCONF | `BaseConfigLayerLoader` |
| `Source/Core/Core/ConfigLoaders/GameConfigLoader.cpp` | Game INI layers, file name list, legacy section map | `GetGameIniFilenames()`, `MapINIToRealLocation()` |
| `Source/Core/Core/ConfigLoaders/IsSettingSaveable.cpp` | Which locations the INI savers write | `IsSettingSaveable()` |
| `Source/Core/Core/ConfigLoaders/MovieConfigLoader.cpp`, `NetPlayConfigLoader.cpp` | Movie and NetPlay layers | `GenerateNetPlayConfigLoader()` |
| `Source/Core/Core/ConfigManager.cpp` | `SConfig`: running game metadata; adds the game layers | `SConfig::SetRunningGameMetadata()` |
| `Source/Core/UICommon/UICommon.cpp`, `CommandLineParse.cpp` | User directory, Base layer start-up, command-line layer | `UICommon::Init()`, `SetUserDirectory()` |
| `Source/Core/VideoCommon/VideoConfig.cpp` | `g_Config` and `g_ActiveConfig` from GFX settings | `VideoConfig::Refresh()` |
| `Source/Android/jni/Config/NativeConfig.cpp` | Android's JNI access to layers | `GetLayer()` |
| `Data/Sys/GameSettings/` | Shipped game INIs (1,887 files) | §7 |

## 3. Where the files live

Zone: host-side.

The user directory is chosen by `UICommon::SetUserDirectory()` (`Source/Core/UICommon/UICommon.cpp`); everything else is a fixed name under it (`Source/Core/Common/CommonPaths.h`, `File::GetUserPath()`).

| Platform | User directory (in the order the code tries) |
|---|---|
| Windows | portable.txt next to the executable → `User` there; registry `LocalUserConfig` or `UserConfigPath`; the old Documents\Dolphin Emulator if it exists; otherwise AppData\Roaming\Dolphin Emulator (comments in `SetUserDirectory()`) |
| Linux | an existing `user` directory in the current working directory (`ROOT_DIR`, `EMBEDDED_USER_DIR`); portable.txt → `user` next to the executable; `$DOLPHIN_EMU_USERPATH`; `~/.dolphin-emu` if it exists and not in Flatpak; otherwise XDG: data in `$XDG_DATA_HOME/dolphin-emu` (default `~/.local/share`), config in `$XDG_CONFIG_HOME/dolphin-emu` (`~/.config`), cache in `$XDG_CACHE_HOME/dolphin-emu` (`~/.cache`) |
| macOS | an existing Contents/Resources/User relative to the current working directory (`EMBEDDED_USER_DIR`); portable.txt → `User`; `$DOLPHIN_EMU_USERPATH`; otherwise `~/Library/Application Support/Dolphin` (`NORMAL_USER_DIR`) |
| Android | Set by the app ("On Android, custom_path is set, so this code path is never reached"): `DirectoryInitialization.getUserDirectoryPath()` returns the app's external files directory (`context.getExternalFilesDir(null)`), or the legacy `dolphin-emu` folder at the root of external storage when the app has legacy storage access, write permission, an empty external files directory and an existing legacy folder (`preferLegacyUserDirectory()`) |

Files under the user directory (`CONFIG_DIR` "Config", `GAMESETTINGS_DIR` "GameSettings"):

| File | `Config::System` (`system_to_ini` in `BaseConfigLoader.cpp`) | Holds |
|---|---|---|
| Config/Dolphin.ini | `Main` | Core, DSP, Display, General, Interface, GameList, Movie, Debug, NetPlay and more |
| Config/GFX.ini | `GFX` | `[Hardware]`, `[Settings]`, `[Enhancements]`, `[ColorCorrection]`, `[Stereoscopy]`, `[Hacks]`, `[GameSpecific]` |
| Config/GCPadNew.ini, Config/WiimoteNew.ini, Config/GCKeyNew.ini | `GCPad`, `WiiPad`, `GCKeyboard` | Controller mappings (written by the input code, not by the Base layer: §4) |
| Config/Logger.ini, Config/DSUClient.ini, Config/FreeLook.ini, Config/RetroAchievements.ini | `Logger`, `DualShockUDPClient`, `FreeLook`, `Achievements` | — |
| Wii SYSCONF in the emulated NAND | `SYSCONF` | Console system settings, read and written by `LoadFromSYSCONF()` and `SaveToSYSCONF()` |
| `GameSettings/<ID>.ini` | game layer | The user's per-game overrides (§6) |

`System::Session` ("should not be added to this list") and `System::GameSettingsOnly` are never written to the INI files.

The Android debug build has its own application id (`org.dolphinemu.dolphinemu.debug`, [01](01-tree-build-contributing.md#63-android-through-gradle)) and so its own external files directory and settings, unless both apps use the shared legacy `dolphin-emu` folder of `preferLegacyUserDirectory()` [inferred: `getExternalFilesDir()` is per application id].

## 4. Layers and their precedence

Zone: host-side.

`enum class LayerType` (`Source/Core/Common/Config/Enums.h`), "in ascending order of priority": `Base`, `CommandLine`, `GlobalGame`, `LocalGame`, `Movie`, `Netplay`, `CurrentRun`, `Meta`. `SEARCH_ORDER` lists the first seven from `CurrentRun` down to `Base`. `Meta` is not a layer: `Config::Get(LayerType::Meta, info)` means "the merged value".

| Layer | Added by | Removed by | Saved |
|---|---|---|---|
| `Base` | `UICommon::Init()` (`GenerateBaseConfigLoader()`) | `Config::Shutdown()` | Yes, by `Config::Save()` (`BaseConfigLayerLoader::Save()`) |
| `CommandLine` | `CommandLineParse.cpp` (`CommandLineConfigLayerLoader`) | — | No |
| `GlobalGame`, `LocalGame` | `SConfig::SetRunningGameMetadata()` when the game id changes; Android's per-game settings (`NativeConfig.loadGameInis`). The Qt properties dialog (`GameConfigWidget.cpp`) does not add them: it builds its own `Config::Layer` objects from the same loaders | `BootManager::RestoreConfig()`; Android `unloadGameInis` | `LocalGame` only |
| `Movie` | movie playback or recording (`MovieConfigLoader.cpp`) | `RestoreConfig()` | Into the `.dtm` header |
| `Netplay` | `BootCore()` when NetPlay runs (`GenerateNetPlayConfigLoader()`) | `RestoreConfig()` | No |
| `CurrentRun` | Always present: `Config::Init()` and `ClearCurrentRunLayer()` create it empty | Cleared by `ClearCurrentRunLayer()` in `RestoreConfig()` | No |

How the search works (`Config::GetAsString()`): under a shared lock on the layer map, take the first layer in `SEARCH_ORDER` whose map has the location with a value. `GetActiveLayerForConfig()` returns that layer, or `Base` when no layer has the key. Locations compare section and key **case-insensitively** (`strcasecmp` in `ConfigInfo.cpp`).

What each kind of write does (`Source/Core/Common/Config/Config.h`):

| Call | Writes to | Persists? | Typical use |
|---|---|---|---|
| `Config::SetBase(info, v)` | `Base` | At the next `Config::Save()` | A user's choice in the settings UI |
| `Config::SetCurrent(info, v)` | `CurrentRun` | No; overrides every other layer until the run ends | Adjustments made at boot (`BootManager::BootCore()` sets region, PAL60, `FastDiscSpeed` for Riivolution, Triforce devices) |
| `Config::SetBaseOrCurrent(info, v)` | `Base` if `Base` is the active layer for that key, else `CurrentRun` | Only in the first case | Changing a value while respecting a game INI override; Android's `LAYER_BASE_OR_CURRENT` |
| `Config::Set(LayerType::LocalGame, ...)` | The user's game INI layer | When the layer is saved or destroyed | Per-game settings dialogs |
| `Layer::Set(info, Config::DefaultState{})` | Deletes the key | — | "Reset to default" |

A layer saves itself when it is destroyed: `Layer::~Layer()` calls `Save()`, which writes only if `m_is_dirty` (`GameConfigWidget.cpp` relies on it: "Layer only auto-saves when it is destroyed"). Layers are held as `std::shared_ptr`, so `Config::RemoveLayer(LayerType::LocalGame)` writes any change made to the user's game INI layer once the last holder of that pointer (the layer map, or a caller of `Config::GetLayer()`) lets go [inferred from the destructor].

## 5. Reading, setting, and reacting to changes

Zone: host-side.

- **Declaration.** `const Info<bool> MAIN_CPU_THREAD{{System::Main, "Core", "CPUThread"}, DEFAULT_CPU_THREAD};` in `MainSettings.cpp`, `extern` in `MainSettings.h`. `Info` is not assignable or movable ("would be thread unsafe"). An `Info<Enum>` converts to an `Info` of its underlying type.
- **Reading.** `Config::Get(info)` returns the cached value if its `config_version` is current, else calls `GetUncached()`: the string from the winning layer, parsed with `detail::TryParse<T>()`; **if parsing fails it returns the Info's default, not the value of a lower layer**. The cache is guarded by a `Common::SpinMutex` ("~3x faster than std::shared_mutex when uncontested", `999333c0`, Oct 2025 [log]).
- **Versions.** Every `Set()` that changes a value, `AddLayer()`, `RemoveLayer()`, `Load()` and `Save()` call `OnConfigChanged()`, which increments `s_config_version` ("this should always be done even when callbacks are suppressed") and runs the callbacks unless a `ConfigChangeCallbackGuard` is alive.
- **Callbacks.** `Config::AddConfigChangedCallback()` returns an ID (`[[nodiscard]]`); "The callback may be called from any thread". `s_callbacks_lock` is a recursive mutex: callbacks may add or remove callbacks (`f060baa2` added the locking, `31d07568` made it recursive "to fix hardcore mode deadlock" [log]). A callback that must run on the CPU thread uses `CPUThreadConfigCallback` instead ([02](02-core-threads-timing-state.md#6-touching-state-from-another-thread)).
- **Batching.** Wrap many writes in a `Config::ConfigChangeCallbackGuard`: callbacks run once, when the last guard is destroyed.
- **`SConfig`** (`Source/Core/Core/ConfigManager.h`) is no longer a settings store: it holds running-game metadata (game id, revision, title), a few run flags (`bBootToPause`, `bJITNoBlockCache`, `bJITNoBlockLinking`, `bCopyWiiSaveNetplay`), boot paths (`m_strBootROM`, `m_strSRAM`) and the game INI helpers `LoadDefaultGameIni()`, `LoadLocalGameIni()`, `LoadGameIni()`.
- **`VideoConfig`** (`Source/Core/VideoCommon/VideoConfig.cpp`): `VideoConfig::Refresh()` copies GFX settings into `g_Config` members (`iEFBScale`, `iShaderCompilationMode`, `bBackendMultithreading`, …); the video thread copies `g_Config` into `g_ActiveConfig` at each frame end ([05](05-videocommon.md#6-configuration-latching-and-change-bits)).
- **Boot-time copies.** Some settings are read once: dual core and MMU into `Core::System` at boot (`System::Initialize()`), `BackendMultithreading` at back-end start ([06](06-vulkan-backend.md#14-multithreading-options-and-their-defaults)). Changing them while a game runs takes effect at the next boot.

## 6. How game INI files reach the config system

Zone: host-side (the loaders); the effect of each value is described in §9 and §10.

### 6.1 Matching a game

`ConfigLoaders::GetGameIniFilenames(id, revision)` (`GameConfigLoader.cpp`) returns, "in ascending order of priority":

1. `<first letter>.ini`, only when the id has 6 characters ("INIs that match the system code (unique for each Virtual Console system)");
2. `<first 3 letters>.ini`, only for 6-character ids ("INIs that match all regions");
3. `<id>.ini`;
4. `<id>r<revision>.ini`, when a revision is given. The game loaders always pass one (a `u16`), so `<id>r0.ini` is tried for revision 0.

Each loader reads all of these with `IniFile::Load(path, true)`; keys in a later file replace the same key from an earlier one (`IniFile::Load()` calls `Section::Set()`), so a revision file beats the 6-character file, which beats the 3-character file. There is no wildcard syntax; the 1- and 3-character files are the wildcards. At the pin `Data/Sys/GameSettings/` holds 9 one-letter files (`C.ini`, `E.ini`, `F.ini`, `J.ini`, `L.ini`, `M.ini`, `N.ini`, `P.ini`, `Q.ini`), 1,435 three-character files, 403 six-character files and 37 revision files (for example `GALE01r2.ini`).

### 6.2 Loading

- `GlobalGame` reads `File::GetSysDirectory()` + "GameSettings/"; `LocalGame` reads `File::GetUserPath(D_GAMESETTINGS_IDX)`.
- For each section and key, `MapINIToRealLocation()` decides the location:
  1. A fixed table of legacy section-key pairs (`GetINIToLocationMap()`): `Core/ProgressiveScan`, `Core/PAL60`, `Wii/Widescreen`, `Wii/Language` (SYSCONF settings), `Core/HLE_BS2` (→ `MAIN_SKIP_IPL`), `Core/GameCubeLanguage`, `Controls/PadType0`–`3`, `Controls/WiimoteSource0`–`3`, `WiimoteSourceBB`.
  2. A legacy section table (`GetINIToSectionMap()`): `[Core]` → Main/Core, `[DSP]` → Main/DSP, `[Display]` → Main/Display, `[Video_Hardware]` → GFX/Hardware, `[Video_Settings]` → GFX/Settings, `[Video_Enhancements]` → GFX/Enhancements, `[Video_Stereoscopy]` → GFX/Stereoscopy, `[Video_Hacks]` → GFX/Hacks, `[Video]` → GFX/GameSpecific, `[Controls]` → GameSettingsOnly/Controls. "New settings do not need to be added to this mapping."
  3. Otherwise a section named `[<System>.<Section>]`, where `<System>` is the name in `system_to_name` (`Config.cpp`): `Dolphin`, `Graphics`, `GCPad`, `Wiimote`, `GCKeyboard`, `Logger`, `SYSCONF`, `DualShockUDPClient`, `FreeLook`, `Session`, `GameSettingsOnly`, `Achievements`. So any setting can be set per game, for example `[Graphics.Settings]` (illustrative).
  4. Anything else logs "Unknown game INI option in section …" (WARN, CORE) and is dropped.
- `Session` locations are skipped.
- **Controller profiles: two readers.** (a) The one the UIs use: `InputConfig::LoadConfig()` (`Source/Core/InputCommon/InputConfig.cpp`) reads PadProfile1–4, WiimoteProfile1–4 and the other `GetProfileKey()` prefixes from the legacy `[Controls]` section of the merged game INI (`SConfig::LoadGameIni()`), and Android's per-game controller setting writes there (`SettingsFragmentPresenter.kt`, `Settings.FILE_GAME_SETTINGS_ONLY`, section "Controls"); a missing profile raises "No profiles found for game setting". (b) `LoadControllerConfig()` in `GameConfigLoader.cpp` looks in the layer for the same keys under system `GCPad` (PadProfile, GBAProfile) or `WiiPad` (WiimoteProfile), section "Controls", which only a `[GCPad.Controls]` or `[Wiimote.Controls]` section fills, and copies Profiles/GCPad/<name>.ini (or GBA, Wiimote) from the user's Config directory into the layer; a missing profile there raises "Selected controller profile does not exist". Neither runs for id `00000000`. No shipped game INI sets a profile.
- **Sections that are not settings** are lines, not key-value pairs, and are read by other code: `[OnFrame]`, `[OnFrame_Enabled]` (patches, `PatchEngine.cpp`), `[ActionReplay]` (`ActionReplay.cpp`), `[Gecko]`, `[Gecko_Enabled]` (`GeckoCodeConfig.cpp`), `[WC24Patch]`, the sections ending in _RetroAchievements_Verified. Their contents change emulated behaviour.

### 6.3 Saving

`INIGameConfigLayerLoader::Save()` acts only for `LocalGame`. It reloads the user's files, writes every saveable location back under its legacy name when one exists (`GetINILocationFromConfig()`), else under `[<System>.<Section>]`, and saves to `<id>r<rev>.ini` if that file exists, otherwise to `<id>.ini`: "We don't try any INI broader than that because it will likely cause issues with cheat codes and game patches." `IsSettingSaveable()` excludes controller systems (`GCPad`, `WiiPad`, `GCKeyboard`) except the five Wii Remote source settings.

### 6.4 When the layers are loaded

`SConfig::SetRunningGameMetadata()` adds both layers when the running game id changes and is not `00000000`; `BootManager::BootCore()` reaches it through `SConfig::SetPathsAndGameMetadata()` before `System::Initialize()`, so boot-time copies see game values. `Core::Init()` re-runs `VideoBackendBase::PopulateBackendInfo()` "in case a GameINI overrides the video backend setting".

## 7. What the tree ships for one game family: NFL Street

Zone: the files are host-side configuration; what the values do in the emulation is emulated behaviour and is not described here.

`Data/Sys/wiitdb-en.txt` names `GNNE69`, `GNNP69` "NFL Street" and `GN7E69`, `GN7P69` "NFL Street 2". The matching shipped files are the 3-character ones; there are no 6-character or revision files for these ids.

```ini src=Data/Sys/GameSettings/GNN.ini
# GNNE69, GNNP69 - NFL Street

[Video_Settings]
SafeTextureCacheColorSamples = 512

[Video_Hacks]
# Avoids stuck screens during FMVs.
ImmediateXFBEnable = False
```

```ini src=Data/Sys/GameSettings/GN7.ini
# GN7E69, GN7P69 - NFL Street 2

[Video_Hacks]
# Avoids broken custom character portraits.
EFBAccessEnable = True
# Avoids stuck screens during FMVs.
ImmediateXFBEnable = False
```

Through §6.2 these become GFX/Settings/SafeTextureCacheColorSamples (`GFX_SAFE_TEXTURE_CACHE_COLOR_SAMPLES`, default 128), GFX/Hacks/ImmediateXFBEnable (`GFX_HACK_IMMEDIATE_XFB`, default false) and GFX/Hacks/EFBAccessEnable (`GFX_HACK_EFB_ACCESS_ENABLE`, default false) in the `GlobalGame` layer. `ImmediateXFBEnable = False` restates the default. The files were last changed by `939b6d95` (14 Apr 2026: `EFBAccessEnable` for NFL Street 2, comments added, empty template sections removed) [log]. Data/Sys/GameSettings/G.ini does not exist, so no system-code file applies to these ids. No file in `Data/Sys/GameSettings/` mentions "NFL Street Reborn"; a modified disc with another id would match none of these files [inferred].

Where the GFX values are read: `VideoConfig::Refresh()`; the EFB access setting's cost is in [05](05-videocommon.md#43-where-the-cpu-or-the-video-thread-waits).

## 8. How a default for a game gets into the tree

Zone: the procedure is host-side; choosing the value is a judgement about emulated behaviour and is not an AI's to make ([00-ai-rules](../00-ai-rules.md#dolphin)).

- A pull request edits `Data/Sys/GameSettings/<file>.ini`. The pattern at the pin: a first line `# <ids> - <title>`, only the sections that set something, and a `#` comment above each key saying what it avoids (`939b6d95`) [log]. 81 non-merge commits touched `Data/Sys/GameSettings/` in 2026; most subjects (64 of 81) start with `GameSettings:` or `GameINI:`; the rest are code approvals and cheat additions with free-form subjects (`e23a5adc`, "GameINI: Remove OnLoad sections", Oct 2024) [log].
- Prefer the 3-character file when all regions need the value; use a 6-character or revision file only when one region or revision differs.
- Codes and patches meant for RetroAchievements hardcore mode go in the sections ending in _RetroAchievements_Verified and must have their hash listed in `Data/Sys/ApprovedInis.json`; `Source/UnitTests/Core/PatchAllowlistTest.cpp` (`TEST(PatchAllowlist, VerifyHashes)`) recomputes the hashes from every file and fails on a mismatch.
- Users override shipped values in `User/GameSettings/<id>.ini` (the `LocalGame` layer wins over `GlobalGame`), from the game's Properties dialog on desktop or the per-game settings on Android ([07](07-android-app.md)).

## 9. Settings for host performance and host graphics

Zone: **host-side**. File and section as written in the user's INI; `Info` names in `MainSettings.cpp` and `GraphicsSettings.cpp`. Read sites: `VideoConfig::Refresh()` unless named.

| Key | File/section | Default | `Info` | Read in | Notes |
|---|---|---|---|---|---|
| `GFXBackend` | Dolphin.ini `[Core]` | `VideoBackendBase::GetDefaultBackendConfigName()`: "OGL" first on Android | `MAIN_GFX_BACKEND` | `UICommon::Init()`, `Core::Init()` | [05](05-videocommon.md#3-back-end-selection-and-start-up) |
| `CPUThread` | Dolphin.ini `[Core]` | true on Android, false elsewhere (since `ee68efee`, Jul 2025 [log]) | `MAIN_CPU_THREAD` | `System::Initialize()` at boot | Dual core: a separate video thread ([02](02-core-threads-timing-state.md#5-threads-at-run-time)) |
| `EmulationSpeed` | Dolphin.ini `[Core]` | 1.0 (0 = unlimited) | `MAIN_EMULATION_SPEED` | `CoreTimingManager::RefreshConfig()` | Speed limit |
| `PrecisionFrameTiming` | Dolphin.ini `[Core]` | false on Android, true elsewhere | `MAIN_PRECISION_FRAME_TIMING` | `RefreshConfig()` | [02](02-core-threads-timing-state.md#9-the-throttle-the-speed-limit-and-audio-host-pacing) |
| `RushFramePresentation`, `SmoothEarlyPresentation` | Dolphin.ini `[Core]` | false, false | `MAIN_RUSH_FRAME_PRESENTATION`, `MAIN_SMOOTH_EARLY_PRESENTATION` | `RefreshConfig()`, `Present.cpp` | Latency and pacing |
| `AudioBufferSize`, `AudioFillGaps`, `AudioPreservePitch`, `AudioLatency` | Dolphin.ini `[Core]` | 80, true, false, 20 | `MAIN_AUDIO_BUFFER_SIZE` … `MAIN_AUDIO_LATENCY` | `Mixer::RefreshConfig()` and the streams | — |
| `Backend`, `Volume` | Dolphin.ini `[DSP]` | `GetDefaultSoundBackend()` (OpenSL ES on Android), 100 | `MAIN_AUDIO_BACKEND`, `MAIN_AUDIO_VOLUME` | `AudioCommon.cpp` | — |
| `InternalResolution` | GFX.ini `[Settings]` | 1 (native) | `GFX_EFB_SCALE` | `iEFBScale` | `MaxInternalResolution` 12 caps the UI |
| `MSAA`, `SSAA` | GFX.ini `[Settings]` | 1, false | `GFX_MSAA`, `GFX_SSAA` | `iMultisamples`, `bSSAA` | — |
| `ShaderCompilationMode` | GFX.ini `[Settings]` | `Synchronous` (0); others `SynchronousUberShaders`, `AsynchronousUberShaders`, `AsynchronousSkipRendering` | `GFX_SHADER_COMPILATION_MODE` | `iShaderCompilationMode` | [05](05-videocommon.md#8-shaders-and-pipelines) |
| `ShaderCompilerThreads`, `ShaderPrecompilerThreads` | GFX.ini `[Settings]` | 1, −1 | `GFX_SHADER_COMPILER_THREADS`, `GFX_SHADER_PRECOMPILER_THREADS` | `iShaderCompilerThreads`, `iShaderPrecompilerThreads` | — |
| `WaitForShadersBeforeStarting`, `ShaderCache` | GFX.ini `[Settings]` | false, true | `GFX_WAIT_FOR_SHADERS_BEFORE_STARTING`, `GFX_SHADER_CACHE` | `bWaitForShadersBeforeStarting`, `bShaderCache` | — |
| `BackendMultithreading`, `CommandBufferExecuteInterval` | GFX.ini `[Settings]` | true, 100 | `GFX_BACKEND_MULTITHREADING`, `GFX_COMMAND_BUFFER_EXECUTE_INTERVAL` | `bBackendMultithreading`, `iCommandBufferExecuteInterval` | Read at back-end start ([06](06-vulkan-backend.md#14-multithreading-options-and-their-defaults)) |
| `VSync` | GFX.ini `[Hardware]` | false | `GFX_VSYNC` | `bVSync` | — |
| `MaxAnisotropy`, `ForceTextureFiltering`, `OutputResampling`, `PostProcessingShader` | GFX.ini `[Enhancements]` | `Default`, `Default`, `Default`, "" | `GFX_ENHANCE_MAX_ANISOTROPY` … `GFX_ENHANCE_POST_SHADER` | `iMaxAnisotropy`, `texture_filtering_mode`, `output_resampling_mode`, `sPostProcessingShader` | — |
| `HiresTextures`, `CacheHiresTextures`, `EnableMods` | GFX.ini `[Settings]` | false, false, false | `GFX_HIRES_TEXTURES`, `GFX_CACHE_HIRES_TEXTURES`, `GFX_MODS_ENABLE` | `bHiresTextures`, `bCacheHiresTextures`, `bGraphicMods` | Custom textures and mods |
| `CPUCull` | GFX.ini `[Settings]` | false | `GFX_CPU_CULL` | `bCPUCull` | — |
| `DriverLibName` | GFX.ini `[Settings]` | "" | `GFX_DRIVER_LIB_NAME` | `customDriverLibraryName` | Custom GPU driver on Android ([06](06-vulkan-backend.md), [07](07-android-app.md)) |
| `PreferGLES` | GFX.ini `[Settings]` | false | `GFX_PREFER_GLES` | `OGLMain.cpp` | — |
| `EnableValidationLayer` | GFX.ini `[Settings]` | false | `GFX_ENABLE_VALIDATION_LAYER` | `bEnableValidationLayer` | Debugging |
| `ShowFPS`, `ShowFTimes`, `ShowSpeed`, `ShowGraphs`, `LogRenderTimeToFile`, `OverlayStats` | GFX.ini `[Settings]` | all false | `GFX_SHOW_FPS` … `GFX_OVERLAY_STATS` | `bShowFPS` … | Measurement overlays |
| `EnablePlayTimeTracking` | Dolphin.ini `[General]` | true | `MAIN_TIME_TRACKING` | `CPUManager::Run()` | Starts a thread |

## 10. Settings whose effect is on emulated behaviour

Zone: **emulated behaviour**. Listed by name, default and location only. An AI may name them in a diagnosis; it does not explain what they do to the console or write changes to what they do.

| Key | File/section | Default | `Info` |
|---|---|---|---|
| `CPUCore` | Dolphin.ini `[Core]` | `PowerPC::DefaultCPUCore()`: `JITARM64` on arm64, `JIT64` on x86-64, else `CachedInterpreter` | `MAIN_CPU_CORE` |
| `Fastmem`, `PageTableFastmem`, `FastmemArena`, `JITFollowBranch`, `LargeEntryPointsMap` | Dolphin.ini `[Core]` | true, true, true, true, true | `MAIN_FASTMEM` … `MAIN_LARGE_ENTRY_POINTS_MAP` |
| `MMU`, `AccurateCPUCache`, `DisableICache`, `LowDCBZHack` | Dolphin.ini `[Core]` | false each | `MAIN_MMU`, `MAIN_ACCURATE_CPU_CACHE`, `MAIN_DISABLE_ICACHE`, `MAIN_LOW_DCBZ_HACK` |
| `FPRF`, `AccurateNaNs`, `AccurateFmadds`, `FloatExceptions`, `DivByZeroExceptions` | Dolphin.ini `[Core]` | false, false, **true**, false, false | `MAIN_FPRF` … `MAIN_DIVIDE_BY_ZERO_EXCEPTIONS` |
| `DSPHLE`, `DSPThread` | Dolphin.ini `[Core]`, `[DSP]` | true, false (rewritten at boot: [02](02-core-threads-timing-state.md#5-threads-at-run-time)) | `MAIN_DSP_HLE`, `MAIN_DSP_THREAD` |
| `SyncGPU`, `SyncGpuMaxDistance`, `SyncGpuMinDistance`, `SyncGpuOverclock`, `SyncOnSkipIdle`, `GPUDeterminismMode` | Dolphin.ini `[Core]` | false, 200000, −200000, 1.0, true, "auto" | `MAIN_SYNC_GPU` … `MAIN_GPU_DETERMINISM_MODE` |
| `OverclockEnable`, `Overclock`, `VIOverclockEnable`, `VIOverclock` | Dolphin.ini `[Core]` | false, 1.0, false, 1.0 | `MAIN_OVERCLOCK_ENABLE` … |
| `MaxFallback`, `TimingVariance`, `CorrectTimeDrift` | Dolphin.ini `[Core]` | 100, 40, false | `MAIN_MAX_FALLBACK` … (the throttle mechanics are host-side, [02](02-core-threads-timing-state.md#9-the-throttle-the-speed-limit-and-audio-host-pacing)) |
| `FastDiscSpeed`, `SkipIPL`, `RAMOverrideEnable`, `MEM1Size`, `MEM2Size` | Dolphin.ini `[Core]` | false, true, false, `MEM1_SIZE_RETAIL`, `MEM2_SIZE_RETAIL` | `MAIN_FAST_DISC_SPEED` … |
| `EFBAccessEnable`, `EFBAccessDeferInvalidation`, `EFBAccessTileSize`, `BBoxEnable` | GFX.ini `[Hacks]` | false, false, 64, false | `GFX_HACK_EFB_ACCESS_ENABLE` … `GFX_HACK_BBOX_ENABLE` |
| `EFBToTextureEnable`, `EFBToTextureClearByte`, `XFBToTextureEnable`, `DisableCopyToVRAM`, `DeferEFBCopies`, `EFBScaledCopy`, `EFBEmulateFormatChanges` | GFX.ini `[Hacks]` | true, 0, true, false, true, true, false | `GFX_HACK_SKIP_EFB_COPY_TO_RAM` … |
| `ImmediateXFBEnable`, `CapImmediateXFB`, `SkipDuplicateXFBs`, `EarlyXFBOutput`, `ForceProgressive`, `VISkip` | GFX.ini `[Hacks]` | false, false, true, true, true, false | `GFX_HACK_IMMEDIATE_XFB` … `GFX_HACK_VI_SKIP` |
| `VertexRounding`, `FastTextureSampling`, `MissingColorValue` | GFX.ini `[Hacks]` | false, true, 0xFFFFFFFF | `GFX_HACK_VERTEX_ROUNDING` … |
| `SafeTextureCacheColorSamples`, `FastDepthCalc`, `EnablePixelLighting`, `EnableGPUTextureDecoding`, `wideScreenHack`, `VertexLoaderType` | GFX.ini `[Settings]` | 128, true, false, false, false, `Native` | `GFX_SAFE_TEXTURE_CACHE_COLOR_SAMPLES` … `GFX_VERTEX_LOADER_TYPE` |
| `ForceTrueColor`, `DisableCopyFilter`, `ArbitraryMipmapDetection` | GFX.ini `[Enhancements]` | true, true, false | `GFX_ENHANCE_FORCE_TRUE_COLOR` … |
| `PerfQueriesEnable` | GFX.ini `[GameSpecific]` (game INI section `[Video]`) | false | `GFX_PERF_QUERIES_ENABLE` |

## 11. Command line, movies, NetPlay and Android

Zone: host-side.

- **Command line** (`Source/Core/UICommon/CommandLineParse.cpp`): `-C <System>.<Section>.<Key>=<Value>` adds a value to the `CommandLine` layer, with the system names of §6.2 (so `Dolphin.Core.CPUThread=True`, `Graphics.Settings.InternalResolution=3`; unknown system names are silently ignored); `-v` sets `MAIN_GFX_BACKEND`; `-a HLE|LLE` sets `MAIN_DSP_HLE`; `--batch` sets `MAIN_RENDER_TO_MAIN` false; `-d` sets `MAIN_ENABLE_DEBUGGING`. The layer is below the game layers, so a game INI beats the command line.
- **Movies and NetPlay** add their own layers above the game layers so that every participant or replay uses the recorded settings; `BootManager::RestoreConfig()` removes them. `dcf9ca05` (Aug 2026) fixed controllers reset to None when a recording started, because `SaveToDTM()` did not write what `LoadFromDTM()` read [log].
- **Android** (`Source/Android/jni/Config/NativeConfig.cpp`): Kotlin enums (`BooleanSetting.kt`, `IntSetting.kt`, `StringSetting.kt`, `FloatSetting.kt`) name a file (`Settings.FILE_DOLPHIN` "Dolphin", `FILE_GFX` "GFX", …), section, key and default; JNI maps the file name to a `Config::System` and picks a layer: `LAYER_BASE_OR_CURRENT` (0), `LAYER_BASE` (1), `LAYER_LOCAL_GAME` (2), `LAYER_ACTIVE` (3), `LAYER_CURRENT` (4). Per-game settings load the two game layers with `loadGameInis` and remove them with `unloadGameInis`. The app's menus are in [07](07-android-app.md).

## Invariants

- **I1. The highest layer that holds a key wins, for every key separately** (`SEARCH_ORDER`, `GetAsString()`). Broken expectation: a user's GFX.ini change has no effect for a game whose shipped INI sets the same key.
- **I2. Every `Info` has exactly one default, in C++.** The Kotlin enums repeat it (`MAIN_CPU_THREAD(..., "CPUThread", true)` in `BooleanSetting.kt`); they must match the Android value of the C++ default. Broken: the Android UI shows one value while the core uses another when the key is absent [inferred].
- **I3. `CurrentRun` is empty at the start of every boot** (`ClearCurrentRunLayer()` in `RestoreConfig()` and `Config::Init()`). Broken: an adjustment from the previous game leaks into the next.
- **I4. Only the `LocalGame` and `Base` layers write files** (`INIGameConfigLayerLoader::Save()`, `BaseConfigLayerLoader::Save()`). The shipped `Sys/GameSettings` files are read-only to the program.
- **I5. Config callbacks may run on any thread and may re-enter** (`s_callbacks_lock` recursive). Code in a callback must not assume the CPU or video thread; it must not block on a thread that may be calling `Config::Set()`.
- **I6. Locations compare case-insensitively.** `wideScreenHack` and WideScreenHack are the same key.
- **I7. Values read once at boot or back-end start change only at the next boot** (§5).

## Pitfalls

- **P1. A malformed value hides the user's setting.** `GetUncached()` falls back to the default, not to a lower layer, when the winning layer's string does not parse (§5).
- **P2. Racing callbacks.** Callbacks were added and run from several threads without a lock; `f060baa2` added one, and `31d07568` made it recursive after a deadlock in hardcore mode [log].
- **P3. A loader that saves less than it loads.** `dcf9ca05` [log] (§11).
- **P4. Writing `Base` at boot.** `SetBaseOrCurrent()` writes the user's file when no higher layer holds the key; `EmuThread()` does this for `DSP/DSPThread` on every boot ([02](02-core-threads-timing-state.md#5-threads-at-run-time)).
- **P5. Expecting a 3-character user INI to be written.** The saver writes `<id>.ini` or an existing `<id>r<rev>.ini`, never `<3 chars>.ini` (§6.3); a value the user put in `GNN.ini` by hand is read but edits from the UI go to GNNE69.ini.
- **P6. A key in a section the map does not know** (a typo such as [Video_Setting]) is dropped with a WARN log only.
- **P7. Changing a default silently changes behaviour for existing users** who never wrote the key, and only on the platforms the default applies to: `ee68efee` changed dual core on desktop and left Android on [log].

## How to change it

Zone: adding a host-side setting is work an AI may help with, disclosed. A setting that changes emulated behaviour is out of bounds.

**Add a setting end to end** (imitate `51c8f18b`, "Add an option to preserve audio pitch when emulation speed changes", Jan 2026 [log], which touched nine files):

1. Declare `const Info<T> NAME{{System::Main, "<Section>", "<Key>"}, default};` in `Source/Core/Core/Config/MainSettings.cpp` (or `GraphicsSettings.cpp` for GFX) and `extern const Info<T> NAME;` in the header.
2. Read it where it is used. Hot paths cache it in a member refreshed by a config callback (`Mixer::RefreshConfig()` registered with `Config::AddConfigChangedCallback()`; on the CPU thread `CPUThreadConfigCallback`). A GFX setting becomes a `VideoConfig` member set in `VideoConfig::Refresh()`; if a change must rebuild something, compare it in `CheckForConfigChanges()` ([05](05-videocommon.md#how-to-change-it)).
3. Desktop UI: a `ConfigBool` (or `ConfigChoice`, `ConfigInteger`, `ConfigFloatSlider`, in `Source/Core/DolphinQt/Config/ConfigControls/`) in the right pane, with `SetTitle()` and `SetDescription()` ("If unsure, leave this unchecked").
4. Android: an entry in `BooleanSetting.kt` (file, section, key, the same default), a `SwitchSetting` in `SettingsFragmentPresenter.kt`, and two strings in `Source/Android/app/src/main/res/values/strings.xml` ([07](07-android-app.md)).
5. If the setting must not be saved (`System::Session`) or must not be per game, say so in the declaration's system.

**Add a game default:** §8.

## How to check

- **Which layer won:** `Config::GetActiveLayerForConfig(info)`; `Config::GetLayerName()` gives "Base", "Command Line", "Global GameINI", "Local GameINI", "Movie", "Netplay", "Current Run". The Android UI asks `NativeConfig.isOverridden` (`GetActiveLayerForConfig() != Base`).
- **What the game layers contain:** open the files of §6.1 in both directories; the log shows "Active title: …" (NOTICE, CORE) when the game layers are added, and "Unknown game INI option in section …" for dropped keys.
- **Game INI hashes:** build and run the unit tests; `PatchAllowlist.VerifyHashes` must pass.
- **A setting reaching graphics code:** it appears in `g_ActiveConfig` after the next frame; settings read at back-end start need a restart of the game.

## In flux at the pin

- The game INI helpers were refactored in Jan 2026 (`c0e75f28`, `8e6d95ad`) [log].
- `Data/Sys/GameSettings/` changes every week (81 commits in 2026; the latest at the pin `7ef155db` and `542cce7a`, Nov 2026) [log]. Re-read the game's file before relying on §7.

## Terms

- **Layer:** one source of setting values (`Config::Layer`), searched in `SEARCH_ORDER`.
- **Location:** system, section and key of a setting.
- **Info:** a typed setting declaration with its default (`Config::Info<T>`).
- **Game INI:** a per-game INI file; *global* when shipped in `Sys/GameSettings`, *local* when in the user's `GameSettings`.
- **Legacy section:** a game-INI section name such as `[Video_Hacks]` that maps to a real system and section.
- **Base or current:** write to `Base` unless a higher layer already sets the key, then to `CurrentRun`.

## Not covered

- The SYSCONF settings (`SYSCONFSettings.cpp`) and what they mean to the console: emulated behaviour.
- `UISettings.cpp`, `NetplaySettings.cpp`, `AchievementSettings.cpp`, `FreeLookSettings.cpp`, `WiimoteSettings.cpp` beyond their names; the controller-mapping INI format (`Source/Core/InputCommon/`).
- `MovieConfigLoader.cpp` and `NetPlayConfigLoader.cpp` internals; graphics-mod configuration (`GraphicsModGroup.cpp`).
- The Android settings screens and their Kotlin model beyond the names above: [07](07-android-app.md).
- Nothing here was measured on the Fold 7.
