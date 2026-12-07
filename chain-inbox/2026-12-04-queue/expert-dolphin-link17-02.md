# expert/dolphin, link 19 (queued under link 17, part 2): Dolphin's driver loading, thread settings, the Android app's lifecycle and settings, and the config layers

> **Slice:** `expert-dolphin-link17-02` · **Prefix:** `QO` · **Sections:** 17 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 10 of 15 data lines (as staged: 20 of 28) (src)

How Dolphin for Android loads a driver, saves a setting and survives a fold, re-read at the pinned tree (`44f6a703cbf2`, 3 Dec 2026). All lines belong to link 19 (Dolphin), not to link 17. The key finding: ordinary settings save at once (since `82c86221`, 29 Oct 2025, so in 2609a and 2609b), but choosing a GPU Driver writes `DriverLibName` without that save, so the choice reaches the INI only when the settings screen closes with Back; this confirms, at the source, the half of the Odin 3 tester's report about the driver that chain D19.12 left unchecked, and contradicts the half about the backend. Also new: folding or unfolding the Fold 7 recreates Dolphin's game screen with the emulation paused and resumed, not restarted; Dolphin's GPU Driver dialog shows the phone's system driver as "0.800.39", not 512.800.39; and since 2 Dec master no longer checks the GPU kernel device for custom drivers.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| How to check | [expert/dolphin/05](../../expert/dolphin/05-videocommon.md), "How to check" | QOD1, QOD2 | QND39–QND42 (slice `expert-dolphin-link17-01`) |
| 3.1 Loading the library, and a user-supplied driver on Android | [expert/dolphin/06](../../expert/dolphin/06-vulkan-backend.md), section 3.1 | QOD3–QOD6 | D19.10, D19.13 (custom drivers only through Vulkan), D19.35 (libadrenotools 8fae8ce) |
| 14. Multithreading options and their defaults | [expert/dolphin/06](../../expert/dolphin/06-vulkan-backend.md), section 14 | QOD7, QOD8 | QND28 (ShaderCompilationMode default); QGD4, QGD5, QGD8 (slice `expert-dolphin-link1`: the thread counts, restated here) |
| How to check | [expert/dolphin/06](../../expert/dolphin/06-vulkan-backend.md), "How to check" | QOD9 | — |
| 1. The model in one screen | [expert/dolphin/07](../../expert/dolphin/07-android-app.md), section 1 | QOD10 | — |
| 2. Map | [expert/dolphin/07](../../expert/dolphin/07-android-app.md), section 2 | nothing new: a file map of the Android app; the files that matter here are cited in the other lines | — |
| 7. The emulation screen and its lifecycle | [expert/dolphin/07](../../expert/dolphin/07-android-app.md), section 7 | QOD11–QOD14 | D19.51 (the screens' rotation, Banana Native); QLD6 (slice `expert-dolphin-link12`: no `configChanges`, restated in QOD11) |
| 8. Settings: how an item reaches the core | [expert/dolphin/07](../../expert/dolphin/07-android-app.md), section 8 | QOD15–QOD18 | D19.8 (menu paths), D19.12 (the tester's save report) |
| 9. The settings screens, with the keys behind the performance-relevant items | [expert/dolphin/07](../../expert/dolphin/07-android-app.md), section 9 | QOD19 | D19.9, S19.1–S19.8 (paths and keys) |
| 12. Custom GPU drivers | [expert/dolphin/07](../../expert/dolphin/07-android-app.md), section 12 | QOD20, QOD21 | D19.10, D19.11 (meta.json, minApi) |
| Invariants | [expert/dolphin/07](../../expert/dolphin/07-android-app.md), "Invariants" | QOD22 | — |
| Pitfalls | [expert/dolphin/07](../../expert/dolphin/07-android-app.md), "Pitfalls" | QOD23, QOD24 | — |
| How to change it | [expert/dolphin/07](../../expert/dolphin/07-android-app.md), "How to change it" | nothing new: steps for adding an Android setting or fixing the lifecycle; no setting or figure for the Fold 7 | — |
| 1. The model in one screen | [expert/dolphin/08](../../expert/dolphin/08-config-and-game-inis.md), section 1 | QOD25 | D19.53 (game INI file names); QHD1, QHD2 (slice `expert-dolphin-link3`: the layer order, restated in QOD25) |
| 2. Map | [expert/dolphin/08](../../expert/dolphin/08-config-and-game-inis.md), section 2 | nothing new: a file map; the 1,887 shipped game INIs are QND1 | — |
| 5. Reading, setting, and reacting to changes | [expert/dolphin/08](../../expert/dolphin/08-config-and-game-inis.md), section 5 | QOD26 | QND7 (boot-time copies) |
| 6.2 Loading | [expert/dolphin/08](../../expert/dolphin/08-config-and-game-inis.md), section 6.2 | QOD27, QOD28 | D19.17 (`GFXBackend` under `[Core]` honoured), D19.37 (the kit's `[Video_Settings]` keys) |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| QOD1 | Dolphin's shader-cache log lines (log type VIDEO): "Loaded {} cached shaders from {}" (`ShaderCache.cpp`); on screen "Compiling shaders: n/m" and, after a graphics change that needs it, "Video config changed, reloading shaders." (`VideoConfig.cpp`) | [doc] | src | [expert/dolphin/05](../../expert/dolphin/05-videocommon.md), "How to check" | link 19: a second NFL Street start should log the cached count, which shows the cache works on the phone |
| QOD2 | The expert's stutter test for Dolphin: Show Frame Times on, Synchronous against Hybrid Ubershaders on the same scene from a cool start, with Log Render Time to File for the per-frame record | [inferred] | report | [expert/dolphin/05](../../expert/dolphin/05-videocommon.md), "How to check" | link 19: a method for an S19.4 A/B, under C5's cool-start rule |
| QOD4 | `GFX [Settings] DriverLibName` defaults to empty (`GraphicsSettings.cpp`); the folders are `GPUDrivers/Extracted`, `Tmp` and `FileRedirect` in the app's files folder, the hook folder is the APK's native library folder (`DirectoryInitialization.kt`, `FileUtil.cpp`); the unused `GPU_DRIVERS` macro spells "GpuDrivers" | [doc] | src | [expert/dolphin/06](../../expert/dolphin/06-vulkan-backend.md), section 3.1 | link 19 |
| QOD5 | `847ac88a` (27 Nov 2026, "Android: Allow custom drivers regardless of GPU vendor", merged in `6b78bcf3` on 2 Dec, pull request 15071) removed the KGSL and Mali device checks: on master any arm64 device on API 28 or later is offered the GPU Driver item | [doc] | src | [expert/dolphin/06](../../expert/dolphin/06-vulkan-backend.md), section 3.1 | link 19: updates D19.10 for releases after 2609b; 2609b keeps the Adreno kernel-device check |
| QOD6 | Dolphin's libadrenotools is a submodule not in the pinned checkout; its search and hook behaviour is unread there | [lead] | report | [expert/dolphin/06](../../expert/dolphin/06-vulkan-backend.md), section 3.1 | link 19: D19.35 holds the submodule commit |
| QOD10 | Dolphin for Android is one process with one native library (`libmain.so`); the emulation runs on a thread named "NativeEmulation" that outlives the activity | [doc] | report | [expert/dolphin/07](../../expert/dolphin/07-android-app.md), section 1 | link 19 |
| QOD11 | `EmulationActivity` declares no `android:configChanges` (only `SettingsActivity` declares `orientation\|screenSize`, `AndroidManifest.xml`), so a fold, unfold or rotation recreates the game screen: the surface goes, the core is paused, and on the new surface it is resumed; the game is not rebooted unless the process died | [doc] | src | [expert/dolphin/07](../../expert/dolphin/07-android-app.md), section 7 | link 19: on the Fold 7 a fold mid-game is a pause, not a restart; a fold during a timed run breaks the run |
| QOD12 | Dolphin has no foldable code: no `WindowLayoutInfo`, posture or hinge handling, no picture-in-picture; `android.max_aspect` is 2.1 and `resizeableActivity` is not set | [doc] | src | [expert/dolphin/07](../../expert/dolphin/07-android-app.md), section 7 | link 19 |
| QOD13 | Screen Orientation During Emulation (`[Android] EmulationOrientation`) defaults to landscape (`IntSetting.kt`); Expand to Cutout Area (`[Interface] ExpandToCutoutArea`) defaults to false (`BooleanSetting.kt`) | [doc] | src | [expert/dolphin/07](../../expert/dolphin/07-android-app.md), section 7 | link 19: with D19.51, the cover screen needs a 90° turn for Dolphin's default landscape |
| QOD14 | Sending Dolphin to the background always pauses emulation, even in RetroAchievements hardcore mode (`c3be0495`, Jul 2025) | [doc] | report | [expert/dolphin/07](../../expert/dolphin/07-android-app.md), section 7 | link 19: a notification pulled over the game does not pause it, a switch to another app does [inferred] |
| QOD15 | Since `82c86221` (29 Oct 2025, "Android: Save settings instantly after edits") every settings item that reports a change saves at once (`SettingsActivityPresenter.onSettingChanged()` → `saveSettings()`); the settings screen also saves when it closes (`onStop(finishing)`) | [doc] | src | [expert/dolphin/07](../../expert/dolphin/07-android-app.md), section 8 | link 19: the commit is older than 2609a, so the Video Backend choice saves at once in 2609a and 2609b [inferred] |
| QOD16 | The GPU Driver dialog does not go through that path: `installDriver()` and `useSystemDriver()` in `SettingsFragmentPresenter.kt` call `libNameSetting.setString()` and never `onSettingChanged()`, so `DriverLibName` reaches GFX.ini only when the settings screen closes (Back), or when another item is changed afterwards | [doc] | src | [expert/dolphin/07](../../expert/dolphin/07-android-app.md), section 8 (read further at the pin) | link 19: confirms D19.12's tester for the driver; a force-stop before leaving settings loses the driver choice while the unzipped driver stays installed |
| QOD17 | A Kotlin setting's read returns the Kotlin default when no layer holds the key (`NativeConfig.cpp` `Get()`), so a Kotlin default that differs from C++ shows one value while the core uses another; `MAIN_CPU_THREAD`'s Kotlin default is true, matching C++ on Android | [doc] | src | [expert/dolphin/07](../../expert/dolphin/07-android-app.md), section 8 | link 19 |
| QOD18 | Settings that exist in C++ but not in the Android UI at the pin, settable only by editing the INI: `PrecisionFrameTiming` ("not yet exposed in the UI on Android"), `RushFramePresentation`, `SmoothEarlyPresentation`, `CorrectTimeDrift`, `ShaderCompilerThreads`, `ShaderPrecompilerThreads`, `CommandBufferExecuteInterval`, `VertexLoaderType`, `LoadGameIntoMemory` | [doc] | src | [expert/dolphin/07](../../expert/dolphin/07-android-app.md), section 8 | link 19: the kit's GN7E69.ini (B19.1) can set them |
| QOD28 | Patch and code sections (`[OnFrame]`, `[ActionReplay]`, `[Gecko]` and their `_Enabled` forms) are read by other code and change emulated behaviour | [doc] | report | [expert/dolphin/08](../../expert/dolphin/08-config-and-game-inis.md), section 6.2 | link 19 |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|
| QOL2 | A fold or unfold during an NFL Street session pauses and resumes the game on a new surface and swap chain; a timed floor run must stay on one screen, and a run that folds is void | QOD11, QOD23, C5 cool-start rules | link 19, link 7 |

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|
| QOO1 | Whether 2609b's GPU Driver install path is the same as the pin's (no immediate save) | `git show 2609b:Source/Android/app/src/main/java/org/dolphinemu/dolphinemu/features/settings/ui/SettingsFragmentPresenter.kt`, `installDriver` | a PC | QOD16, QOL1 |

## Corrections found

- Chain D19.12 says the Odin 3 tester's "only saved the backend and driver when I left settings with Back" is "Not checked in source". At the pin the driver choice is indeed saved only when the settings screen closes (QOD16), but the backend, like every ordinary item, saves at once since `82c86221` (29 Oct 2025), which is in 2609a (QOD15). Half confirmed, half contradicted (D19.12 is older).
- Chain D19.10's Adreno kernel-device condition holds for 2609b only: master dropped it on 2 Dec 2026 (QOD5). Not a contradiction of D19.10, an update for later releases.
