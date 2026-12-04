# The Android app: Kotlin front end, JNI bridge, settings, storage, input, drivers

> **Project:** Dolphin · **Pin:** `44f6a703cbf2` (3 Dec 2026) · **AI rules:** [short form](../00-ai-rules.md#dolphin)
> **Read this when:** you change or debug the Android app; a game starts black, freezes or restarts after a fold, rotation or app switch; a setting in the app does not seem to reach the core; games or folders vanish from the list; a custom GPU driver will not install or load; you need logs from a phone; you want another app to start a game in Dolphin.
> **Read first:** [01](01-tree-build-contributing.md) (the Gradle values, the build), [08](08-config-and-game-inis.md) (the config layers the app writes to). For the Vulkan side of drivers and the swap chain, [06](06-vulkan-backend.md).
> **Covers:** `Source/Android/` (the Gradle files, `Source/Android/app/src/main/AndroidManifest.xml`, `Source/Android/app/src/main/java/org/dolphinemu/dolphinemu/`, `Source/Android/app/src/main/res/`, `Source/Android/jni/`, `Source/Android/benchmark/`), `AndroidSetup.md`, and the native code the app calls: `Source/Core/InputCommon/ControllerInterface/Android/Android.cpp`, `Source/Core/Common/Logging/ConsoleListenerDroid.cpp`, `Source/Core/Common/FileUtil.cpp`, `Source/Core/VideoBackends/Vulkan/VulkanLoader.cpp`; `git log -- Source/Android` from early 2024 (the shallow clone's boundary commits; the earliest is dated 1 Jan 2024) to the pin.

Zone: **host-side**, all of it. The app is user interface, platform plumbing and configuration. Two things it touches are not: the meaning of an emulated controller's inputs and the emulated devices behind menus (Skylanders portal, Infinity base, system update). This file describes only how the app wires them.

## 1. The model in one screen

One process, one native library (`libmain.so`, loaded by `DolphinApplication.onCreate()` with `System.loadLibrary("main")`). Kotlin owns every Android object; C++ owns the emulator. They meet in `NativeLibrary.kt` (an `object` of `@JvmStatic external fun`s) and a few dozen smaller Kotlin classes with native methods, implemented in `Source/Android/jni/`.

```
DolphinApplication.onCreate ──► DirectoryInitialization (own thread): user dir, cache dir, Sys, GPUDrivers, NativeLibrary.Initialize()
MainActivity (game list) ──► EmulationActivity.launch() ──► EmulationActivity ─┬─ EmulationFragment (SurfaceView + InputOverlay)
                                                                               └─ MenuFragment (in-game menu, opened by Back)
EmulationFragment.surfaceChanged ──► NativeLibrary.SurfaceChanged ──► g_presenter->ChangeSurface()
EmulationFragment.runWithValidSurface ──► thread "NativeEmulation" ──► NativeLibrary.Run(): waits for a surface, BootCore,
                                            then loops dispatching host jobs until the core stops, then finishEmulationActivity()
Settings UI ──► BooleanSetting/IntSetting/... enums ──► NativeConfig (JNI) ──► Config layers ([08])
```

The rules that matter most:
- **The emulation thread outlives the activity.** A fold, unfold or rotation destroys and recreates `EmulationActivity` (its manifest entry has no `android:configChanges`); the core keeps running on "NativeEmulation", is paused when the surface goes, and is resumed on the new surface (section 7).
- **Settings are read and written in the native config system.** The Kotlin enums carry only file, section, key and a default that must equal the C++ default (section 8).
- **Paths may be `content://` URIs.** The C++ file layer asks Kotlin's `ContentHandler` for a file descriptor when a path starts with `content://` (section 10).
- **Native code calls Kotlin through cached method ids.** Every Kotlin method that native code calls is `@Keep` and listed in `IDCache.cpp` (section 5).

## 2. Map

Kotlin, under `Source/Android/app/src/main/java/org/dolphinemu/dolphinemu/`:

| Package or file | What lives there | Start reading at |
|---|---|---|
| `DolphinApplication.kt`, `NativeLibrary.kt` | Process start; the main JNI surface and the callbacks native code makes | `NativeLibrary` |
| activities/ | `EmulationActivity.kt` (the game screen), `UserDataActivity.kt` (user data location, import, export, reset), `ConvertActivity.kt` (disc image conversion), `AppLinkActivity.kt` (Android TV deep links), `CustomFilePickerActivity.kt` | `EmulationActivity.onCreate()` |
| fragments/ | `EmulationFragment.kt` (surface, boot, pause), `MenuFragment.kt` (in-game menu), `SaveLoadStateFragment.kt`, `ConvertFragment.kt` | `EmulationFragment.runWithValidSurface()` |
| ui/main/ | `MainActivity.kt`, `TvMainActivity.kt`, `MainPresenter.kt` (folder picking, rescans) | `MainPresenter.onDirectorySelected()` |
| features/settings/ | model/ (setting enums, `Settings.kt`, `NativeConfig.kt`, model/view/ items), ui/ (`SettingsActivity.kt`, `SettingsFragmentPresenter.kt`, `MenuTag.kt`, view holders) | `SettingsFragmentPresenter.loadSettingsList()` |
| features/input/ | `ControllerInterface.kt`, `InputOverrider.kt`, `DolphinSensorEventListener.kt`, controlleremu/ (mirrors of the native mapping objects); ui/ (mapping dialogs, profiles) | `ControllerInterface.dispatchKeyEvent()` |
| overlay/ | `InputOverlay.kt` (touch controls, 2,386 lines) and its drawables | `InputOverlay.onTouch()` |
| features/cheats/, features/riivolution/, features/netplay/, features/skylanders/, features/infinitybase/, features/sysupdate/ | Feature screens; NetPlay is Jetpack Compose (`NetplayScreen.kt`, `NetplaySetupScreen.kt`) | — |
| `Source/Android/app/src/main/java/org/dolphinemu/dolphinemu/features/DocumentProvider.kt` | A documents provider that shows the user directory to file managers | `queryRoots()` |
| model/ | `GameFile.kt`, `GameFileCache.kt` (native-backed), `DriverPackageMetadata.kt` (`GpuDriverMetadata`), `TitleDatabase.kt` | — |
| services/ | `GameFileCacheManager.kt` (load and rescan the library), TV channel job services, `USBPermService.kt` | `GameFileCacheManager.startRescan()` |
| utils/ | `DirectoryInitialization.kt`, `ContentHandler.kt`, `GpuDriverHelper.kt`, `Log.kt`, `StartupHandler.kt`, `Analytics.kt`, `ActivityTracker.kt`, `PermissionsHandler.kt`, `AfterDirectoryInitializationRunner.kt`, `GCAdapter.kt`, `WiimoteAdapter.kt` | `DirectoryInitialization.init()` |

Native, under `Source/Android/jni/` (all linked into the `main` shared library by `Source/Android/jni/CMakeLists.txt`):

| File | What lives there |
|---|---|
| `MainAndroid.cpp` | The `NativeLibrary` natives: boot (`Run()`), surface, pause, states, paths, the `Host_*` functions the core calls, the message-alert handler |
| `IDCache.cpp`, `IDCache.h` | `JNI_OnLoad`: global class refs and method and field ids; `IDCache::GetEnvForThread()` |
| `AndroidCommon.cpp` | String and array conversion; the `content://` file functions (`OpenAndroidContent()`, `GetAndroidContentChildNames()`, …) |
| `NativeConfig.cpp`, `ConfigChangedCallback.cpp`, `PostProcessing.cpp` (in `Source/Android/jni/Config/`) | The settings bridge |
| `Source/Android/jni/GameList/` | `GameFile.cpp`, `GameFileCache.cpp`, `TitleDatabase.cpp` |
| `Source/Android/jni/Input/` | Mapping objects (`EmulatedController.cpp`, `ControlReference.cpp`, …), `InputOverrider.cpp` (touch overlay), `InputDetector.cpp`, `MappingCommon.cpp` |
| `GpuDriver.cpp` | System driver info and `supportsCustomDriverLoading` |
| `HotkeyScheduler.cpp` | The hotkey polling thread |
| `ActivityTracker.cpp` | Background execution and `UICommon::FlushUnsavedData()` |
| `Source/Android/jni/NetPlay/`, `Source/Android/jni/Cheats/`, `RiivolutionPatches.cpp`, `SkylanderConfig.cpp`, `InfinityConfig.cpp`, `WiiUtils.cpp`, `AchievementAdapter.cpp` | Feature bridges |

## 3. The Gradle project, beyond the version table

The versions, ABIs, build types, application ids and version numbering are in [01](01-tree-build-contributing.md#6-the-build). What that table does not say:

- **Two modules** (`Source/Android/settings.gradle.kts`): `:app` (`com.android.application`) and `:benchmark` (`com.android.test` plus `androidx.baselineprofile`, namespace `org.dolphinemu.baselineprofile`, `minSdk = 28`). `:app` consumes it with `baselineProfile(project(":benchmark"))`. `BaselineProfileGenerator.kt` starts the app, presses Back to dismiss the analytics dialog, opens Settings, Config and User Data; `StartupBenchmarks.kt` measures cold start 10 times with `CompilationMode.None()` and with baseline profiles required. The generator runs on a Gradle-managed device, `pixel6Api31` (`useConnectedDevices = false`). No generated profile is checked in: no baseline-prof.txt exists in the tree.
- **The `Sys` folder is copied at CMake configure time.** `Source/Android/jni/CMakeLists.txt` deletes app/src/main/assets/Sys/, copies `Data/Sys` there and removes Sys/Themes/. So a Gradle build without the CMake step ships stale or no `Sys` data.
- **Shrinking keeps names.** `Source/Android/app/proguard-rules.pro` starts with `-dontobfuscate` ("Being able to get sensible stack traces from users is more important") and keeps `androidx.core.util.Pair`'s constructor, which `JNI_OnLoad` looks up. Everything else native code calls must carry `@Keep` (I2).
- **Native build type is the same for both APKs.** Both Gradle build types pass `-DCMAKE_BUILD_TYPE=RelWithDebInfo`. `_DEBUG` is only defined for the CMake `Debug` configuration (`dolphin_compile_definitions(_DEBUG DEBUG_ONLY)` in the root `CMakeLists.txt`), so in the debug APK too `Common::Log::MAX_EFFECTIVE_LOGLEVEL` is `LINFO` and debug-level native log lines are compiled out, unless the CMake option `FASTLOG` (which defines `DEBUGFAST`) is set (`Source/Core/Common/Logging/Log.h`). The debug APK differs in `isJniDebuggable`, the `.debug` id and Kotlin's `BuildConfig.DEBUG` [inferred from the two files].
- **The C++ unit tests are built with the app** unless the commented `targets("main", "hook_impl", "main_hook", "gsl_alloc_hook", "file_redirect_hook")` line in `Source/Android/app/build.gradle.kts` is enabled [doc: its comment "Uncomment the line below if you don't want to build the C++ unit tests"; that the Android Gradle plugin builds `tests` although it is `EXCLUDE_FROM_ALL` is a [lead]: look for the `tests` binary under Source/Android/app/.cxx/ after a build]; the four hook targets are presumably libadrenotools' [inferred from the names: the submodule is not checked out at the pin] ([09](09-testing-debugging-tools.md)).
- **Lint does not fail the build** (`abortOnError = false`).
- **Formatting** for Kotlin and Java: import `Source/Android/code-style-java.xml` and reformat in Android Studio (`AndroidSetup.md`). `Tools/lint.sh` checks `.cpp`, `.h` and `.mm` files under `Source/` with clang-format 19.1 and `.java` files with Android Studio's `$ANDROID_STUDIO_ROOT/bin/format.sh`; its filter does not match `.kt`, and no Java is left in the app, so in practice nothing checks Kotlin formatting but the reviewer ([01](01-tree-build-contributing.md#8-coding-style), [09](09-testing-debugging-tools.md)).

## 4. Start-up and directory initialisation

1. `DolphinApplication.onCreate()` registers `ActivityTracker`, loads `main` (which runs `JNI_OnLoad`, section 5), hands the `UsbManager` to `GCAdapter` and `WiimoteAdapter`, and calls `DirectoryInitialization.start()` unless `shouldStart()` says it is waiting for write permission.
2. `DirectoryInitialization.init()` runs on its own thread ("Can take a few seconds to run, so don't block UI thread"):
   - `setDolphinUserDirectory()`: the user directory is `context.getExternalFilesDir(null)`, or the legacy `dolphin-emu` folder at the root of external storage when `preferLegacyUserDirectory()` holds (legacy storage, write permission not denied, the app-specific folder empty and the old folder present) and write access is granted (`getUserDirectoryPath()`). It calls `NativeLibrary.SetUserDirectory()` (`UICommon::SetUserDirectory()`).
   - The cache directory is `context.externalCacheDir`, falling back to `context.cacheDir`; `NativeLibrary.SetCacheDirectory()` sets `D_CACHE_IDX`, and `File::SetUserPath()` rebuilds `D_SHADERCACHE_IDX` (Shaders/), `D_COVERCACHE_IDX` and the others under it (`Source/Core/Common/FileUtil.cpp`, `RebuildUserDirectories()`). So on Android the shader caches live in the app's external cache directory, not under the user directory.
   - `extractSysDirectory()`: copies the APK's `Sys` assets to `filesDir/Sys` whenever the shared preference `sysDirectoryVersion` differs from `NativeLibrary.GetGitRevision()`, then calls `SetSysDirectory()`. It creates filesDir/GPUDrivers/ with `Extracted`, `Tmp` and `FileRedirect`, and calls `SetGpuDriverDirectories(driverDirectory, applicationInfo.nativeLibraryDir)`.
   - `NativeLibrary.Initialize()` (`MainAndroid.cpp`): `UICommon::CreateDirectories()`, registers `MsgAlert` as the message-alert handler, analytics hooks, `WiimoteReal::InitAdapterClass()`, `UICommon::Init()`, `UICommon::InitControllers()` with `WindowSystemType::Android`, `AchievementManager::Init()`.
   - Posts `DOLPHIN_DIRECTORIES_INITIALIZED` to a `LiveData`.
3. Anything that needs settings or paths waits for that state through `AfterDirectoryInitializationRunner` (`runWithLifecycle()` or `runWithoutLifecycle()`). `DirectoryInitialization.getUserDirectory()` throws `IllegalStateException` if called before.
4. `MainActivity` (or `TvMainActivity`) calls `StartupHandler.HandleInit()`: the analytics opt-in dialog if `MAIN_ANALYTICS_PERMISSION_ASKED` is false, TV channel sync on leanback devices, and a game launch if the intent carries one (section 14).

Why a thread and a `LiveData`: extraction of `Sys` takes seconds after an update, and the process can be recreated by Android straight into `EmulationActivity`. `EmulationActivity.onResume()` handles that case: if directories are not ready it starts initialisation itself ("this code is going to get essentially no testing, so let's go with the simplest possible fix").

## 5. The JNI bridge

**Naming.** Every native method is a C function named by JNI's rules: `Java_org_dolphinemu_dolphinemu_NativeLibrary_SurfaceChanged`. Methods of a Kotlin `companion object` get `_00024Companion_` (`Java_org_dolphinemu_dolphinemu_utils_GpuDriverHelper_00024Companion_getSystemDriverInfo`); overloads get the mangled signature (`Java_org_dolphinemu_dolphinemu_NativeLibrary_Run___3Ljava_lang_String_2Z`). Renaming or moving a Kotlin class breaks the link at run time, not at build time (P1).

**Cached ids.** `JNI_OnLoad` in `Source/Android/jni/AndroidCommon/IDCache.cpp` stores `s_java_vm`, makes global references to about 30 classes (`NativeLibrary`, `GameFile`, `ContentHandler`, `ControllerInterface` helpers, `EmulationActivity`, …) and looks up their method and field ids once. Accessors in `IDCache.h` (`IDCache::GetNativeLibraryClass()`, `IDCache::GetDisplayAlertMsg()`, `IDCache::GetFinishEmulationActivity()`, …) return them. `JNI_OnUnload` deletes the global references. A few call sites still look a method up on the spot (`GetRenderSurfaceScale()` in `MainAndroid.cpp` uses `FindClass` and `GetStaticMethodID`). The input back end caches its own ids in `InputBackend::InputBackend()` (`Source/Core/InputCommon/ControllerInterface/Android/Android.cpp`).

**Threads attach themselves.** `IDCache::GetEnvForThread()` keeps a `thread_local` `OwnedEnv`: on first use on a thread it calls `GetEnv`, and if the thread is detached it calls `AttachCurrentThread`; the destructor detaches at thread exit. So any core thread (CPU, GPU, hotkey, a callback thread) may call into Kotlin. The cost is that a Kotlin callback runs on that native thread, not on the main thread.

**Callbacks from native to Kotlin** go through static methods on `NativeLibrary` that post to the UI thread themselves:

| Native call site | Kotlin method | What it does |
|---|---|---|
| `MsgAlert()` (registered by `Initialize`) | `displayAlertMsg()` | Shows `AlertMessage` on the UI thread and blocks the calling thread on `alertMessageSemaphore` until the user answers; falls back to a toast when there is no `EmulationActivity`, when the call is non-blocking, or when the fragment manager's state is saved |
| `Host_TitleChanged()` | `onTitleChanged()` | Sets `s_game_metadata_is_valid`; the activity updates its title, overlay and display settings |
| `UpdatePointer()` via `Host_RequestRenderWindowSize()` | `updateTouchPointer()` | Re-initialises the touch pointer |
| end of `Run()` | `finishEmulationActivity()` | `runOnUiThread(finish)` |
| `HotkeyScheduler`, `HK_MENU` | `EmulationActivity.openMenu()` | Moves itself to the main thread with `MainScope().launch` |
| `OpenAndroidContent()` and friends | `ContentHandler.openFd()` … | Section 10 |
| `GetAnalyticValue()` | `Analytics.getValue()` | Device model, manufacturer, SDK level, "android-tv" or "android-mobile" |

During boot `Run()` sets `s_need_nonblocking_alert_msg`, so alerts raised while booting become toasts rather than blocking the booting thread.

**Native objects owned by Kotlin objects.** `GameFile`, `GameFileCache`, `TitleDatabase`, `ConfigChangedCallback` and others hold a `pointer: Long` field (`@Keep`) to a C++ object; the native side reads it through a cached field id and frees it in `finalize()` or an explicit method (`ConfigChangedCallback.unregister()` calls `deinitialize`). `ConfigChangedCallback` warns: "The Runnable may be called from any thread."

**Exceptions must not cross.** `ContentHandler.kt` catches `Exception` around every provider call because "We don't want any exceptions to escape to native code, as this leads to nasty crashes that often don't have stack traces that make sense". The same rule applies to any Kotlin method native code calls.

## 6. Threads: who calls what

| Thread | Created by | Runs |
|---|---|---|
| Main (UI) | Android | Activities, fragments, `SurfaceHolder.Callback` methods, settings UI, most `NativeLibrary` calls |
| Directory initialisation | `DirectoryInitialization.start()` (`thread { init(context) }`) | Section 4 |
| "NativeEmulation" | `EmulationFragment.runWithValidSurface()` | `NativeLibrary.Run()`: boot, then the host-job loop: `s_update_main_frame_event.Wait()` then `Core::HostDispatchJobs()` until `Core::IsRunning()` is false, then `Core::Shutdown()`. It is the "host thread" of [02](02-core-threads-timing-state.md#5-threads-at-run-time) on Android; `Host_Message(HostMessageID::WMUserJobDispatch)` wakes it |
| CPU and video threads | `BootManager::BootCore()` | The core ([02](02-core-threads-timing-state.md)) |
| "HotkeyScheduler" | `HotkeyScheduler::Start()`, called by `Run()` after boot | Polls hotkeys every `POLL_INTERVAL_MS` (5 ms) while `ShouldPoll()` holds, otherwise waits on `s_wakeup` (since `f0ef8001`, Sep 2026 [log]: "Only poll for hotkeys while EmulationActivity is resumed and at least one supported hotkey is mapped") |
| "Hotplug thread" | `ControllerInterface.registerInputDeviceListener()` | Android `InputDeviceListener` callbacks into native `onInputDeviceAdded`/`Removed`/`Changed` |
| `Dispatchers.IO` coroutines | `SettingsFragmentPresenter.installDriver()`, `GameFileCacheManager` | Driver unzip; library load and rescan |

Rules the code follows: `Core::SetState()` and `Core::Stop()` are called straight from the UI thread through `PauseEmulation`, `UnPauseEmulation` and `StopEmulation`; `WipeJitBlockProfilingData` and `WriteJitBlockLogDump` take a `Core::CPUThreadGuard`; `ChangeDisc` passes a `Core::CPUThreadGuard` to `DVDInterface::ChangeDisc()`. `HostThreadLock` was removed in `c73dde21` (Apr 2026) as no longer serving a purpose [log].

## 7. The emulation screen and its lifecycle

**Layout.** `EmulationActivity` holds `EmulationFragment` in `frame_emulation_fragment` and the menu in `frame_menu`. `Source/Android/app/src/main/res/layout/fragment_emulation.xml` is a full-screen `SurfaceView` (`surface_emulation`) under the `InputOverlay`; `Source/Android/app/src/main/res/layout-port/fragment_emulation.xml` gives the surface the top half (`layout_weight` 1 against an empty `RelativeLayout`), so in portrait the game is drawn above the controls. Both set `keepScreenOn`.

**Surface to video back end** (`EmulationFragment`, `MainAndroid.cpp`):
- `surfaceCreated()` does nothing; `surfaceChanged()` calls `NativeLibrary.SurfaceChanged(holder.surface)`, which under `s_surface_lock` takes an `ANativeWindow` (`ANativeWindow_fromSurface`), calls `g_presenter->ChangeSurface(s_surf)` if a presenter exists, and notifies `s_surface_cv`.
- `surfaceDestroyed()` calls `NativeLibrary.SurfaceDestroyed()`: it spins (1 ms sleeps) while `s_is_booting` is set, pauses the core if it is running ("If emulation continues running without a valid surface, we will probably crash"), then under the lock calls `ChangeSurface(nullptr)` and releases the window. The fragment sets `runWhenSurfaceIsValid`, so the next `surfaceChanged()` resumes.
- `Run()` waits on `s_surface_cv` until `s_surf` is non-null, builds `WindowSystemInfo(WindowSystemType::Android, nullptr, s_surf, s_surf)` with `render_surface_scale` from `getRenderSurfaceScale()` (the activity's `scaledDensity`), boots, and polls every 25 ms while the state is `Starting`. It takes `s_surface_lock` before the wait (the condition-variable wait releases it until a surface arrives) and holds it until boot is finished. `dcf8ab01` (Aug 2024) added that wait because the surface could be deleted between the Kotlin check and the lock [log].
- How the presenter and the Vulkan swap chain react to `ChangeSurface()`: [06](06-vulkan-backend.md#12-swap-chain-and-presentation-on-android).

**Boot.** `runWithValidSurface()`: if `NativeLibrary.IsUninitialized()` (the core is uninitialised and `s_is_booting` is clear), it calls `SetIsBooting()` and starts "NativeEmulation" with `Run(paths, riivolution)`, `RunSystemMenu()` or `RunNetPlay()`. Otherwise it unpauses, unless the user paused from the menu (`EmulationActivity.hasUserPausedEmulation`) or an alert is showing. `EmulationActivity.launch()` ignores further launch requests (`ignoreLaunchRequests`) until the emulation thread ends; before launching, `performLaunchChecks()` warns when a configured path (default ISO, NAND root, dump, load, resource packs, SD card image or sync folder) is no longer valid.

**Pause and resume.** `EmulationFragment.onPause()` calls `PauseEmulation(true)` when the core is running and no alert is shown; `true` overrides RetroAchievements' hardcore restriction, because "When Android sends Dolphin to the background, emulation *must* pause" (`c3be0495`, Jul 2025 [log]). `onResume()` reruns `run()`, which unpauses once a surface exists. `EmulationActivity.onPause()` and `onResume()` disable and enable hotkeys (`Hotkeys.setEnabled()`).

**Fold, unfold, rotation, multi-window.** The manifest gives `.activities.EmulationActivity` no `android:configChanges`, so every configuration change (orientation, screen size, which display is in use) recreates the activity and fragment [inferred from the manifest: only `SettingsActivity` declares `orientation|screenSize`]. The sequence:
1. `onSaveInstanceState()`: if `!isChangingConfigurations`, `saveTemporaryState()` writes a save state to filesDir/temp.sav (only when the process might be killed, not on a plain configuration change). Paths, the user-paused flag and figure slots go into the bundle.
2. The old surface is destroyed: the core pauses (above). The native thread keeps running.
3. The new activity has `isActivityRecreated = true`; `EmulationFragment.run()` sees the core is not uninitialised, deletes the temporary state, waits for the new surface and unpauses.
4. If instead the process died, `IsUninitialized()` is true on recreation and `run()` boots with `Run(paths, riivolution, temp.sav, deleteSavestate = true)` (`BootSessionData` with `DeleteSavestateAfterBoot::Yes`). NetPlay skips this (`480968f0`, Apr 2026 [log]: an orientation forced by the setting can trigger the path right at game start).

There is no foldable-specific code: no direct `androidx.window` dependency in `Source/Android/app/build.gradle.kts` (the only use of the library is a width size class, `WindowSizeClass` through `currentWindowAdaptiveInfo()`, for the NetPlay screen's layout in `NetplayScreen.kt`), no `WindowLayoutInfo`, no posture or hinge handling, no multi-window or picture-in-picture code; `android:resizeableActivity` is not set [src: searched `Source/Android/app/src/main/` and `Source/Android/app/build.gradle.kts`]. The manifest sets `android.max_aspect` to 2.1. Layout variants exist by orientation and width (`layout-port`, `layout-land`, `layout-w600dp`, `layout-w680dp-land`, `values-w540dp`, `values-w660dp`, `values-h500dp`, `values-h600dp`).

**Orientation and cut-outs.** `updateDisplaySettings()` (on resume and on title change) sets `requestedOrientation` from `IntSetting.MAIN_EMULATION_ORIENTATION` (Dolphin.ini `[Android]` `EmulationOrientation`, default `ActivityInfo.SCREEN_ORIENTATION_LANDSCAPE`; the menu's values are 0 landscape, 8 reverse landscape, 1 portrait, −1 automatic, `Source/Android/app/src/main/res/values/arrays.xml` `orientationValues`) and, from Android 9, `layoutInDisplayCutoutMode` from `MAIN_EXPAND_TO_CUTOUT_AREA` (`[Interface]` `ExpandToCutoutArea`, default false). The orientation item is shown only when the device reports portrait and landscape support equally (`addInterfaceSettings()`). `setInsets()` passes the cut-out's top and left insets to `NativeLibrary.SetObscuredPixelsTop()` and `SetObscuredPixelsLeft()` (`OSD::SetObscuredPixelsTop()`), so on-screen messages avoid the cut-out.

**Immersive mode.** `enableFullscreenImmersive()` (in `onCreate()` and whenever the window regains focus) calls `WindowCompat.setDecorFitsSystemWindows(window, false)`, hides `systemBars()` and sets `BEHAVIOR_SHOW_TRANSIENT_BARS_BY_SWIPE`.

**The in-game menu.** Back toggles `MenuFragment` (`onBackPressed()`); a long press of Back stops emulation (`onKeyLongPress()`); a tap outside an open menu closes it (`dispatchTouchEvent()`). `5e03c37c` (Nov 2026) added the Android-only hotkey `HK_MENU`, which calls `openMenu()` from the hotkey thread [log]. Menu actions are the MENU_ACTION_* (`MENU_ACTION_EXIT` and the rest) constants in `EmulationActivity`: pause and unpause, screenshot, quick save and load (slot 9), save and load slots 0–5, change disc, overlay controls, settings (`SettingsActivity.launch(this, MenuTag.SETTINGS)`, the *global* settings, not the game's), reset, exit.

## 8. Settings: how an item reaches the core

**The model** (`Source/Android/app/src/main/java/org/dolphinemu/dolphinemu/features/settings/model/`):
- One enum per type: `BooleanSetting`, `IntSetting`, `FloatSetting`, `StringSetting`. Each entry is `(file, section, key, defaultValue)`, with `file` one of `Settings.FILE_DOLPHIN` ("Dolphin"), `FILE_GFX` ("GFX"), `FILE_LOGGER`, `FILE_WIIMOTE` ("WiimoteNew"), `FILE_SYSCONF`, `FILE_ACHIEVEMENTS` ("RetroAchievements"), `FILE_GAME_SETTINGS_ONLY`. The comment at the top says "These entries have the same names and order as in C++".
- Reading: `BooleanSetting.boolean` calls `NativeConfig.getBoolean(NativeConfig.LAYER_ACTIVE, file, section, key, defaultValue)`. In `Source/Android/jni/Config/NativeConfig.cpp`, `Get()` returns `GetLayer(...)->Get<T>(location).value_or(default_value)`: when no layer holds the key, the **Kotlin** default is returned, not the C++ `Config::Info` default. Hence I1.
- Writing: `setBoolean(settings, value)` checks `NativeConfig.isSettingSaveable()` (`ConfigLoaders::IsSettingSaveable()`) and throws `UnsupportedOperationException` if not, then writes to `settings.writeLayer`: `LAYER_LOCAL_GAME` for per-game settings, otherwise `LAYER_BASE_OR_CURRENT` (the base layer if it is the active layer for that key, else the current-run layer). `Set()` calls `Config::OnConfigChanged()`. The layers themselves: [08](08-config-and-game-inis.md#4-layers-and-their-precedence).
- `Settings` (`Settings.kt`) is one editing session: `loadSettings()` for global, `loadSettings(gameId, revision, isWii)` for a game, which calls `NativeConfig.loadGameInis()` and refuses (`check`) while the core is running ("Loading game INIs while the core is running will mess with the game INIs loaded by the core"). `saveSettings()` saves `LAYER_BASE` (plus input mappings through `MappingCommon.save()` and a logger reload) or `LAYER_LOCAL_GAME`. `close()` unloads the game layers.
- Since `82c86221` (Oct 2025) every edit saves at once: the settings activity calls `SettingsActivityPresenter.onSettingChanged()` → `saveSettings()` [log].
- **Runtime editability.** `SettingsItem.isEditable` is true when the core is uninitialised, else `setting.isRuntimeEditable`, which is false for `FILE_SYSCONF` and for each enum's `NOT_RUNTIME_EDITABLE` set (for example `MAIN_CPU_THREAD`, `MAIN_DSP_HLE`, `MAIN_MMU`, `MAIN_FASTMEM_ARENA`, `MAIN_CPU_CORE`, the memory sizes, the RetroAchievements switches). During emulation a non-editable item is drawn struck through and a tap shows "This setting can't be changed while a game is running." (`SettingViewHolder.kt`, `setting_not_runtime_editable`).

**The view** (`Source/Android/app/src/main/java/org/dolphinemu/dolphinemu/features/settings/ui/`): `SettingsActivity` hosts `SettingsFragment`; `SettingsFragmentPresenter.loadSettingsList()` switches on `MenuTag` and calls `addGraphicsSettings()`, `addAdvancedSettings()` and so on, each appending `SettingsItem`s (`SwitchSetting`, `SingleChoiceSetting`, `SingleChoiceSettingDynamicDescriptions`, `StringSingleChoiceSetting`, `IntSliderSetting`, `FloatSliderSetting`, `PercentSliderSetting`, `SubmenuSetting`, `HeaderSetting`, `RunRunnable`, `FilePicker`, `DirectoryPicker`, …) to a list that `SettingsAdapter` renders. A composite setting is an anonymous `AbstractIntSetting`: "Synchronize GPU Thread" maps one three-way choice onto `MAIN_SYNC_GPU` and `MAIN_SYNC_ON_SKIP_IDLE`. A global search over all menus was added in `893be099` (Jul 2026) [log].

**Per-game settings.** Long-press a game → `GamePropertiesDialog` → "Edit Game Settings" → `SettingsActivity.launch(context, MenuTag.SETTINGS, gameId, revision, isWii)`. Writes go to the `LocalGame` layer, saved as `User/GameSettings/<id>.ini` ([08](08-config-and-game-inis.md#6-how-game-ini-files-reach-the-config-system)). "Clear Game Settings and Cheats" in the same dialog deletes the game's User/GameSettings/<id>.ini and its per-game controller profiles under Config/Profiles/ (`GamePropertiesDialog.clearGameSettings()`); inside the settings screen, `Settings.clearGameSettings()` deletes every key in the `LocalGame` layer. Hotkeys are global only ("Hotkeys live in Hotkeys.ini and are global"). `gameIniContainsJunk()` detects old Android game INIs that copied whole global files (a `ThemeName` key in the game layer).

Not in the Android UI at the pin, though they exist in C++ and can be set by editing the INI files: `PrecisionFrameTiming` ("not yet exposed in the UI on Android", `Source/Core/Core/Config/MainSettings.cpp`), `RushFramePresentation`, `SmoothEarlyPresentation`, `CorrectTimeDrift`, `ShaderCompilerThreads`, `ShaderPrecompilerThreads`, `CommandBufferExecuteInterval`, `VertexLoaderType`, `LoadGameIntoMemory` [src: absent from `Source/Android/app/src/main/java/org/dolphinemu/dolphinemu/features/settings/model/`].

## 9. The settings screens, with the keys behind the performance-relevant items

Menu paths as the app shows them (labels from `Source/Android/app/src/main/res/values/strings.xml`). Defaults, read sites and effects of each key: [08](08-config-and-game-inis.md#9-settings-for-host-performance-and-host-graphics). Items marked † are not runtime-editable.

| Screen (`MenuTag`) | Label | Kotlin entry | File, section, key |
|---|---|---|---|
| Settings › Config › General (`CONFIG_GENERAL`) | Dual Core (speedhack) † | `MAIN_CPU_THREAD` | Dolphin `[Core]` `CPUThread` |
| | Speed Limit (0% = Unlimited) | `MAIN_EMULATION_SPEED` | Dolphin `[Core]` `EmulationSpeed` |
| | Enable usage statistics reporting | `MAIN_ANALYTICS_ENABLED` (Kotlin default false) | Dolphin `[Analytics]` `Enabled` |
| Settings › Config › Interface (`CONFIG_INTERFACE`) | Screen Orientation During Emulation | `MAIN_EMULATION_ORIENTATION` | Dolphin `[Android]` `EmulationOrientation` |
| | Expand to Cutout Area | `MAIN_EXPAND_TO_CUTOUT_AREA` | Dolphin `[Interface]` `ExpandToCutoutArea` |
| | Show On-Screen Display Messages | `MAIN_OSD_MESSAGES` | Dolphin `[Interface]` `OnScreenDisplayMessages` |
| Settings › Config › Audio (`CONFIG_AUDIO`) | Audio Buffer Size, Fill Audio Gaps, Preserve Audio Pitch | `MAIN_AUDIO_BUFFER_SIZE` (Kotlin default 80), `MAIN_AUDIO_FILL_GAPS`, `MAIN_AUDIO_PRESERVE_PITCH` | Dolphin `[DSP]` `AudioBufferSize`; `[Core]` `AudioFillGaps`, `AudioPreservePitch` |
| Settings › Config › Advanced (`CONFIG_ADVANCED`) | CPU Core † | `MAIN_CPU_CORE` (default `NativeLibrary.DefaultCPUCore()`) | Dolphin `[Core]` `CPUCore`; on arm64 the choices are 4 (JIT), 5 (cached interpreter), 0 (interpreter), `emuCoresValuesARM64` |
| | Synchronize GPU Thread | `MAIN_SYNC_GPU` + `MAIN_SYNC_ON_SKIP_IDLE` | Dolphin `[Core]` `SyncGPU`, `SyncOnSkipIdle` |
| | Override Emulated CPU Clock Speed; Override VBI Frequency | `MAIN_OVERCLOCK_ENABLE`, `MAIN_OVERCLOCK`, `MAIN_VI_OVERCLOCK_ENABLE`, `MAIN_VI_OVERCLOCK` | Dolphin `[Core]`: these change emulated timing ([08](08-config-and-game-inis.md#10-settings-whose-effect-is-on-emulated-behaviour)) |
| Settings › Graphics Settings (`GRAPHICS`) | Video Backend | `MAIN_GFX_BACKEND` | Dolphin `[Core]` `GFXBackend`: values "OGL", "Vulkan", "Software Renderer", "Null" (`videoBackendValues`) |
| | Shader Compilation Mode | `GFX_SHADER_COMPILATION_MODE` | GFX `[Settings]` `ShaderCompilationMode`: 0 "Specialized (Default)", 1 "Exclusive Ubershaders", 2 "Hybrid Ubershaders", 3 "Skip Drawing" |
| | Compile Shaders Before Starting | `GFX_WAIT_FOR_SHADERS_BEFORE_STARTING` | GFX `[Settings]` |
| | Aspect Ratio | `GFX_ASPECT_RATIO` | GFX `[Settings]` `AspectRatio` |
| | GPU Driver | — (section 12) | GFX `[Settings]` `DriverLibName` |
| Settings › Graphics Settings › Enhancements (`ENHANCEMENTS`) | Internal Resolution, Full-scene Anti-aliasing, Anisotropic Filtering, Texture Filtering, Post-Processing Effect, Scaled EFB Copy, Per-Pixel Lighting, Widescreen Hack, … | `GFX_EFB_SCALE`, `GFX_MSAA`, `GFX_ENHANCE_MAX_ANISOTROPY`, `GFX_ENHANCE_FORCE_TEXTURE_FILTERING`, `GFX_ENHANCE_POST_SHADER`, `GFX_HACK_COPY_EFB_SCALED`, `GFX_ENABLE_PIXEL_LIGHTING`, `GFX_WIDESCREEN_HACK` | GFX `[Settings]`, `[Enhancements]`, `[Hacks]` |
| Settings › Graphics Settings › Hacks (`HACKS`) | Skip EFB Access from CPU, Store EFB Copies to Texture Only, Defer EFB Copies to RAM, Texture Cache Accuracy, GPU Texture Decoding, Store XFB Copies to Texture Only, Immediately Present XFB, Skip Presenting Duplicate Frames, Fast Depth Calculation, Disable Bounding Box, VBI Skip, … | `GFX_HACK_EFB_ACCESS_ENABLE`, `GFX_HACK_SKIP_EFB_COPY_TO_RAM`, `GFX_HACK_DEFER_EFB_COPIES`, `GFX_SAFE_TEXTURE_CACHE_COLOR_SAMPLES`, `GFX_ENABLE_GPU_TEXTURE_DECODING`, `GFX_HACK_SKIP_XFB_COPY_TO_RAM`, `GFX_HACK_IMMEDIATE_XFB`, `GFX_HACK_SKIP_DUPLICATE_XFBS`, `GFX_FAST_DEPTH_CALC`, `GFX_HACK_BBOX_ENABLE`, `GFX_HACK_VI_SKIP` | GFX `[Hacks]`, `[Settings]`. Several trade emulation accuracy for speed; see [08](08-config-and-game-inis.md#10-settings-whose-effect-is-on-emulated-behaviour) before recommending one |
| Settings › Graphics Settings › Statistics (`STATISTICS`) | Show FPS, Show Frame Times, Show VPS, Show VBlank Times, Show Performance Graphs, Show % Speed, Log Render Time to File, Performance Sample Window | `GFX_SHOW_FPS` … `GFX_PERF_SAMP_WINDOW` | GFX `[Settings]` ([09](09-testing-debugging-tools.md)) |
| Settings › Graphics Settings › Advanced (`ADVANCED_GRAPHICS`) | V-Sync, Backend Multithreading, Prefer VS for Point/Line Expansion, Cull Vertices on the CPU, Manual Texture Sampling, Enable API Validation Layers, Show Statistics, frame and texture dumping, crop | `GFX_VSYNC` (`[Hardware]`), `GFX_BACKEND_MULTITHREADING`, `GFX_PREFER_VS_FOR_LINE_POINT_EXPANSION`, `GFX_CPU_CULL`, `GFX_HACK_FAST_TEXTURE_SAMPLING`, `GFX_ENABLE_VALIDATION_LAYER`, `GFX_OVERLAY_STATS` | GFX |
| Settings › Config › Log (`CONFIG_LOG`) | Write Logs to File, Verbosity, log types | `LOGGER_WRITE_TO_FILE`, `LOGGER_VERBOSITY` | Logger `[Options]` ([09](09-testing-debugging-tools.md)) |
| Settings › Config › Debug (`DEBUG`) | Disable Fastmem, …, Enable Jit Block Profiling, Wipe Jit Block Profiling Data, Write Jit Block Log Dump, Jit … Disabled | `MAIN_FASTMEM`, `MAIN_DEBUG_JIT_ENABLE_PROFILING`, `MAIN_DEBUG_JIT_OFF`, … | Dolphin `[Core]`, `[Debug]`. "Warning: Debug settings will slow emulation" |
| Settings › Config › User Data | — | `UserDataActivity` | Section 10 |

## 10. Storage

**Where things are** (section 4): the user directory (Config/, GameSettings/, saves, Logs/, Dump/, Load/, …) is the app-specific external files directory or the legacy `dolphin-emu` folder; Settings › Config › User Data prints the path in use (`UserDataActivity`, `textPath` from `DirectoryInitialization.getUserDirectory()`) and says whether it is deleted on uninstall. The cache (shader caches, game covers, `gamelist.cache` from `DirectoryInitialization.getGameListCache()`) is the external cache directory, so Android's "Clear cache" for the app removes the shader caches [inferred from the paths]. `Sys` and the GPU drivers are in internal `filesDir`. The manifest sets `requestLegacyExternalStorage`, `preserveLegacyExternalStorage` and `hasFragileUserData`.

**Export and import.** User Data › Export writes the user directory to a zip named `dolphin-emu.zip`; Import checks the zip (`isDolphinUserDataBackup()`) and replaces the user directory's contents. The cache directory is not part of the user directory, so exports carry no shader cache [inferred]. `DocumentProvider` (enabled from API 24 by `Source/Android/app/src/main/res/values-v24/bools.xml`) exposes the user directory as a documents root titled with the app's name, so a system file manager can browse it.

**Game folders through the Storage Access Framework.** `MainPresenter.launchFileListActivity()` launches `Intent.ACTION_OPEN_DOCUMENT_TREE` (the old file picker only on pre-Android-11 leanback devices, `preferOldFolderPicker()`). `onDirectorySelected(result)` canonicalises the tree URI, takes a persistable **read** permission (`FLAG_GRANT_READ_URI_PERMISSION` only), and on the next `onResume()` `GameFileCache.addGameFolder()` appends it to the ISO paths and saves `LAYER_BASE`.

**`content://` paths in native code.** `IsPathAndroidContent()` is `uri.starts_with("content://")` (`Source/Android/jni/AndroidCommon/AndroidCommon.cpp`). The common file layer branches on it: `File::IOFile::Open()` (`Source/Core/Common/IOFile.cpp`, `fdopen(OpenAndroidContent(...))`), `DirectIOFile.cpp`, `FileUtil.cpp` (size, delete, children), `FileSearch.cpp`, `Boot.cpp` (the display name gives the extension), `GBACore.cpp`. `OpenModeToAndroid()` translates C modes ("w" → "wt", "a" → "wa", "r+" → "rw", …; "b" is dropped). Kotlin `ContentHandler.openFd()` returns `openFileDescriptor(unmangle(uri), mode)!!.detachFd()` or −1. Because the C++ code builds child paths by appending "/name", `ContentHandler.unmangle()` turns such a path back into a document URI by looking each component up with a query; it assumes "an unmangled URI contains at least one % and does not contain any slashes after the last %". A provider that breaks that assumption breaks game paths (P5).

**Library scanning.** `GameFileCacheManager` (coroutines since `9db6daad`, Aug 2026 [log]): `startLoad()` loads `TitleDatabase` and the cache file; `startRescan()` waits for the load, calls `GameFileCache.getAllGamePaths()` (folders from `getFolderPaths(true)`, recursive if `MAIN_RECURSIVE_ISO_PATHS`), `update()`, `updateAdditionalMetadata()` and `save()`. `getFolderPaths(true)` **removes** folders that no longer exist (`ContentHandler.exists()`) from the saved ISO paths (P4). `MainPresenter.onResume()` rescans on every return to the list unless `skipRescanningLibrary()` was called (as `EmulationActivity.onCreate()` does).

## 11. Input

**Physical controllers and keys.** `EmulationActivity.dispatchKeyEvent()` and `dispatchGenericMotionEvent()` pass events to `ControllerInterface.dispatchKeyEventNative()` and `dispatchGenericMotionEventNative()` when the menu is not visible. In `Source/Core/InputCommon/ControllerInterface/Android/Android.cpp` the native side finds the device by Android device id, sets the input named by `ConstructKeyName()` or `ConstructAxisName()`, and returns true only if the core polled that input within `ACTIVE_INPUT_TIMEOUT` (1,000 ms). An unused button therefore falls through to Android (Back still opens the menu). Devices appear under the source "Android"; phone sensors are a separate device, "Device Sensors" (`InputBackend::AddSensorDevice()`), fed by `DolphinSensorEventListener` (accelerometer, gyroscope, gravity and others), which suspends sensors nobody reads and is told the display rotation in `EmulationActivity.onResume()` (`setDeviceRotation()`). `59cbe5a8` (Jul 2024) works around an AOSP sensor-suspend bug [log]. Hot-plug: `registerInputDeviceListener()` on the "Hotplug thread".

**Rumble.** `AndroidMotor::SetState()` starts a vibration when the state crosses 0.5 upwards and cancels it when it falls below 0.5; Kotlin `ControllerInterface.vibrate()` plays a 10,000 ms one-shot at default amplitude with usage media (`f5d22569`, Jun 2026 [log]). The phone's own vibrator comes from `getSystemVibratorManager()`.

**Touch overlay.** `InputOverlay` draws buttons, D-pads and sticks, and on touch calls `InputOverrider.setControlState(controllerIndex, control, state)`, which feeds `ciface::Touch` overriders registered per emulated controller (`InputOverrider.registerGameCube()`/`registerWii()`, `Source/Android/jni/Input/InputOverrider.cpp`). Layout positions are stored in the app's default `SharedPreferences`, not in INI files, as pixel coordinates keyed by control, controller type and orientation (`saveControlPosition()`, `getXKey()`); defaults are fractions of the display size at the time they are computed (`gcDefaultOverlay()`). Overlay scale and opacity are `MAIN_CONTROL_SCALE` (50) and `MAIN_CONTROL_OPACITY` (65), Dolphin `[Android]`.

**Hotkeys.** `HotkeyScheduler` (section 6) handles the supported subset (`GetSupportedHotkeys()`): menu, screenshot, speed, volume, internal resolution, save-state slots. Global hotkeys came with `98c229ef` (Sep 2026) [log].

**Mapping UI.** Settings › GameCube Input or Wii Input build their lists from the native `EmulatedController` objects (`addControllerMappingSettings()`); the mapping semantics are the core's.

## 12. Custom GPU drivers

1. Settings › Graphics Settings › GPU Driver is shown only for global settings, with the core not running, when `GpuDriverHelper.supportsCustomDriverLoading()` is true (`addGraphicsSettings()`). That calls `Vulkan::SupportsCustomDriver()` (`Source/Core/VideoBackends/Vulkan/VulkanLoader.cpp`): true on arm64 when `android_get_device_api_level() >= 28`. Since `847ac88a` (27 Nov 2026) there is no GPU-vendor check ("I think we should just remove the check for what GPU the device has") [log]; `a8fc326a` had added Mali a month earlier.
2. The dialog (`SettingsFragment.showGpuDriverDialog()`) shows the current driver's name and version and offers "Install driver" (an `ACTION_GET_CONTENT` picker for "application/zip") or "Default" (the system driver).
3. `SettingsFragmentPresenter.installDriver(uri)` on `Dispatchers.IO` → `GpuDriverHelper.installDriver(stream)`: uninstall the old one, unzip into filesDir/GPUDrivers/Extracted/ (`ZipUtils.unzip()`), require meta.json, parse it (`GpuDriverMetadata.deserialize()`: only `schemaVersion` 1; fields `name`, `author`, `packageVersion`, `vendor`, `driverVersion`, `minApi`, `description`, `libraryName`), and refuse when `Build.VERSION.SDK_INT < minApi`. Results are the `GpuDriverInstallResult` values; `AlreadyInstalled` is never returned by `installDriver()` [src].
4. On success the presenter writes `libraryName` to `StringSetting.GFX_DRIVER_LIB_NAME` (GFX `[Settings]` `DriverLibName`); "Default" (`useSystemDriver()`) deletes Extracted/ and writes "".
5. At back-end start `LoadVulkanLibrary()` opens the driver through `adrenotools_open_libvulkan()` with the `Tmp`, hook (`nativeLibraryDir`), `FileRedirect` and `Extracted` directories, falling back to the system library: [06](06-vulkan-backend.md#3-start-up-library-instance-device-capabilities).

The system driver line shown in the dialog comes from `getSystemDriverInfo()` (`Source/Android/jni/GpuDriver.cpp`): it creates a headless instance, reads the first GPU, and returns the `VkDriverId` as a decimal number (not a vendor name) and `driverVersion` decoded with `VK_API_VERSION_MAJOR`, `MINOR` and `PATCH`. For a driver that does not encode its version that way the string is not the vendor's version [inferred: for the Fold 7's `0x80320027` [F7, `research/STATE.md`] those macros give 0.800.39, while the vendor's number is 512.800.39].

## 13. Performance-related platform integration: what is there and what is not

Present:
- `android:isGame="true"` on the application and `android:preferMinimalPostProcessing="true"` on `EmulationActivity` (manifest).
- `keepScreenOn` on the emulation layouts.
- Battery: hotkey polling stops while no hotkey is mapped or the activity is not resumed (`f0ef8001`); `ActivityTracker` tells native code when no activity is resumed (`setBackgroundExecutionAllowedNative(false)` → `AchievementManager::SetBackgroundExecutionAllowed()`, to "stop continuously running background threads"); and `flushUnsavedData()` runs after the state is saved when no configuration change is happening.
- `MAIN_PRECISION_FRAME_TIMING` defaults to false on Android "for concern of increased power usage while on battery"; `MAIN_CPU_THREAD` (dual core) defaults to true on Android "because the performance boost is really needed" (`MainSettings.cpp`).
- `<profileable android:shell="true">`, so `simpleperf` and Android Studio's profiler can attach to a release build [inferred from the manifest].

Absent at the pin [src: no match in `Source/Android/` or `Source/Core/` for `PerformanceHint`, `APerformanceHint`, `GameManager`, `GameState`, `setSustainedPerformanceMode`, `PowerManager`, `AThermal`, `setFrameRate`, `ANativeWindow_setFrameRate`, `preferredDisplayModeId`, `preferredRefreshRate`]: no Android performance-hint sessions, no game-state or game-mode reporting, no sustained-performance mode, no thermal-status listener, no battery listener, no frame-rate or refresh-rate request on the surface or window. `Common::SetCurrentThreadAffinity()` exists but nothing calls it outside `Source/Core/Common/Thread.cpp`, so no thread is pinned to cores.

## 14. Manifest, permissions, launching from other apps, TV, analytics

- **Activities.** `MainActivity` (launcher), `TvMainActivity` (leanback launcher), `EmulationActivity`, `SettingsActivity` (handles `orientation|screenSize` itself), `CheatsActivity`, `ConvertActivity`, `UserDataActivity`, `CustomFilePickerActivity` (a `GET_CONTENT` filter), `AppLinkActivity` (`dolphinemu://app/...` VIEW links used by TV channels: `AppLinkHelper.PLAY`, `BROWSE`), the NetPlay and Riivolution activities. Only the launchers and `AppLinkActivity` are exported.
- **Permissions.** Network state, internet, `ACCESS_LOCAL_NETWORK` (requested at run time for NetPlay on Android 17 and later, `36128b98` [log]), legacy external storage read and write, TV EPG data, vibrate, record audio (asked only when an emulated microphone needs it, `PermissionsHandler.requestRecordAudioPermission()`). No notification permission.
- **Features** are all `required="false"` (touchscreen, sensors, gamepad, microphone, leanback); `glEsVersion` 3.0 is required.
- **Starting a game from another app.** `StartupHandler.getGamesFromIntent()` reads, in this order: `clipData` content URIs (several discs), `intent.data` (one content URI), the string-array extra `AutoStartFiles`, the string extra `AutoStartFile`. Only `MainActivity` and `TvMainActivity` call `HandleInit()`, so a launcher must target one of them; the game then goes through `EmulationActivity.launch(..., fromIntent = true)`, which finishes the main activity. A content URI handed over this way needs a read grant that survives into Dolphin's process [inferred].
- **Android TV.** `TvUtil.isLeanback()`, `TvMainActivity`, channel and program job services, Leanback presenters.
- **Analytics.** Opt-in dialog at first start (`AnalyticsDialog`); `StartupHandler.reportStartToAnalytics()` sends a start event on a fresh start or after six hours away, only if enabled in the core (`DolphinAnalytics`). No update checker exists in the Android code [src: none found under `Source/Android/`].
- **Backup.** `allowBackup="true"` with `backup_rules.xml` and `backup_rules_api_31.xml`.

## 15. Build, install side by side, capture logs

- Build: `cd Source/Android && ./gradlew assembleDebug` or `assembleRelease` (`AndroidSetup.md` names `gradlew assemble`, which builds both). A release APK is unsigned unless the four signing properties are given ([01](01-tree-build-contributing.md#6-the-build)).
- Side by side: the debug APK is `org.dolphinemu.dolphinemu.debug`, label "Dolphin Debug", with its own user directory (the external files directory is per package) [inferred].
- **logcat tags:** "Dolphinemu" for the core's log (`ConsoleListenerDroid.cpp`, `__android_log_write`, levels mapped notice and info → info, warning → warn, error → error, debug → debug); "DolphinEmuNative" for `MainAndroid.cpp`'s own lines (boot path, alerts, "Error: Surface is null."); "Dolphin" for Kotlin `Log` (whose `verbose` and `debug` are no-ops when `BuildConfig.DEBUG` is false). Example: `adb logcat -s Dolphinemu DolphinEmuNative Dolphin`.
- **What reaches the core log:** `LOGGER_WRITE_TO_CONSOLE` defaults to true and `LOGGER_VERBOSITY` to `LNOTICE` (`Source/Core/Common/Logging/LogManager.cpp`); per-type switches and Verbosity are in Settings › Config › Log. With Write Logs to File on, the file is User/Logs/dolphin.log (`F_MAINLOG_IDX`, `MAIN_LOG`). Levels above `MAX_EFFECTIVE_LOGLEVEL` (`LINFO` in these builds, section 3) cannot be enabled.
- JIT block dumps: Settings › Config › Debug › Write Jit Block Log Dump writes `User/Dump/Debug/JitBlocks/<game id>.txt` (`D_DUMPDEBUG_JITBLOCKS_IDX`) and toasts the path ([09](09-testing-debugging-tools.md)).

## Invariants

- **I1.** A Kotlin setting's default equals the C++ `Config::Info` default. Assumed by `NativeConfig.cpp` `Get()` (`value_or(default_value)`). Broken: the app shows one value while the core uses another, for every user who never touched the setting (`99d82829`, Feb 2026, fixed the RetroAchievements defaults for exactly this [log]; `a3e7a47d` converted stereo settings to floats "to match C++ definitions").
- **I2.** Every Kotlin method, field or constructor that native code looks up is `@Keep` (or kept in `proguard-rules.pro`) and matches the signature string in `IDCache.cpp`. Broken: `GetStaticMethodID` returns null and the release build crashes on first call, while the debug build may work [inferred from `isMinifyEnabled = true` on release only].
- **I3.** The native video back end only sees a surface between `SurfaceChanged` and `SurfaceDestroyed`, and the core is paused whenever there is none. Enforced by `SurfaceDestroyed()` in `MainAndroid.cpp` and `EmulationFragment.surfaceDestroyed()`. Broken: a crash or black screen after app switch or fold.
- **I4.** Boot happens with a surface and holds `s_surface_lock` until the core leaves `Starting` (`Run()`, `dcf8ab01`). Broken: the boot dereferences a null window.
- **I5.** Only one emulation thread at a time: `IsUninitialized()` includes `s_is_booting`, `EmulationActivity.launch()` drops requests while `ignoreLaunchRequests` is set, and `stopIgnoringLaunchRequests()` runs when the thread's work ends.
- **I6.** Game INIs are loaded into the config system only while the core is not running (`Settings.loadSettings()` `check`). Broken: per-game edits overwrite the layers the running core loaded.
- **I7.** No Kotlin exception propagates into native code from a JNI-called method (`ContentHandler.kt` header comment). Broken: crashes without a useful stack.
- **I8.** Paths handed to native code may be `content://` URIs and every file API in `Source/Core/Common/` must branch on `IsPathAndroidContent()`. A new native file access that uses `fopen()` or `std::filesystem` directly fails for games in SAF folders.

## Pitfalls

- **P1.** Renaming a Kotlin class, package or `external fun`, or moving a function into or out of a `companion object`, compiles and then fails at run time with `UnsatisfiedLinkError`, because the C symbol name encodes all of them (`_00024Companion_`).
- **P2.** Section names typed by hand. `764bf314` (Dec 2024) fixed V-Sync not working because the constant `SECTION_GFX_HARDWARE` held "Settings" instead of "Hardware" [log]. The setting saved, displayed and did nothing.
- **P3.** Release-only build breaks. `b1d81af9` (Jun 2026): Compose preview classes were `debugImplementation` but referenced from main sources, so only the release build failed [log]. `336f604b` (Mar 2026) pinned an R8 version to get past a minify crash; `aeb3fec0` later removed the pin with the tool update [log]. Build `assembleRelease` before merging Gradle changes.
- **P4.** A game folder that is briefly unreadable (permission revoked, SD card absent, provider not ready) is deleted from the ISO paths by the next rescan (`GameFileCache.getFolderPaths(true)`), and the games disappear until the folder is added again.
- **P5.** `ContentHandler.unmangle()` relies on a heuristic about `%` in document ids. A storage provider whose ids have no `%` will make child lookups of mangled paths fail with `FileNotFoundException`, swallowed into −1 or false.
- **P6.** ABIs: Compose pulled in a native library for armeabi-v7a and x86, which made the app installable on devices where `libmain.so` was missing and it crashed at start; `5f395ab7` (Sep 2026) moved `abiFilters` into `ndk {}` [log]. Any new dependency with native code needs the same check of the APK's lib/ folders.
- **P7.** Overlay positions are absolute pixels per orientation, computed from the display at the time defaults were made. On a device with two displays of different sizes (a foldable's cover and main screens) the same "landscape" layout is reused on both, so controls can be misplaced; Overlay Controls › Reset Overlay (`MENU_ACTION_RESET_OVERLAY`) recomputes them for the current display [inferred from `saveControlPosition()` and `gcDefaultOverlay()`].
- **P8.** Settings opened from the in-game menu are the global settings, written to `LAYER_BASE_OR_CURRENT`. A user who means "this game only" must use the game list's Edit Game Settings, which cannot be opened while the game runs (I6).
- **P9.** Android 9 and older cannot use colour selectors as backgrounds; `b5748b81` (Sep 2026) fixed a settings crash on API 28 and below [log]. `minSdk` is 24, so layout changes need a check on old API levels.
- **P10.** After a temporary-state boot (`loadPreviousTemporaryState`) the emulation thread's lambda in `EmulationFragment.runWithValidSurface()` falls through to the normal `Run(paths, ...)` branch once the first `Run()` returns: there is no `else` between them, and that shape is unchanged since the clone's first commit. The second `Run()` starts with `s_is_booting` already cleared and waits on `s_surface_cv` for a surface: it boots the game again if the finishing activity's surface still exists, or blocks, so that `stopIgnoringLaunchRequests()` is never reached and later launches are ignored [inferred from the code; not reproduced: verify on a device by killing the process during a game, reopening, then exiting the game, and watching logcat for a second "Running :" line].

## How to change it

**Add a setting to the Android UI** (exemplar `db77b117`, Jun 2026, "Android: Add missing graphics debug settings", 30 lines in three files [log]):
1. Confirm the C++ `Config::Info` exists, its file, section, key and default ([08](08-config-and-game-inis.md#how-to-change-it)), and whether it can change at run time.
2. Add the entry to `BooleanSetting.kt` (or the Int, Float or String enum) with the same file constant, section constant, key and default; if it must not change while running, add it to `NOT_RUNTIME_EDITABLE_ARRAY`.
3. Add an item in the right `add…Settings()` function of `SettingsFragmentPresenter.kt` (`SwitchSetting(context, BooleanSetting.X, R.string.title, R.string.description)`).
4. Add the strings to `Source/Android/app/src/main/res/values/strings.xml` (English only: the tree has no translated `values-xx` folders, and `.tx/config` lists only the desktop `Languages/po` resource, so how Android strings are translated is not visible here [lead]).
5. Check: the item appears, toggling it changes the INI under User/Config/, and the effect shows; check the search finds it.

**Fix a surface or lifecycle problem** (exemplar `dcf8ab01`, "Android: Wait for surface in Run", 26 lines in `MainAndroid.cpp` [log]): reproduce with app switch, rotation, fold and unfold, and a forced process death (`adb shell am kill org.dolphinemu.dolphinemu` with the app in the background), and log `EmulationFragment`'s "Surface changed" and "Surface destroyed" lines (debug APK) against the core's state.

**Fix a storage problem** (exemplar `c93af1d3`, "Android: Convert ContentHandler to Kotlin and fix warnings", which kept the catch-everything structure [log]): change `ContentHandler.kt` and, on the native side, `AndroidCommon.cpp`; test with a folder on internal storage, on an SD card, and from a cloud or third-party provider.

**Change custom-driver handling** (exemplar `847ac88a`): Kotlin in `GpuDriverHelper.kt` and `SettingsFragmentPresenter.kt`, JNI in `GpuDriver.cpp`, loader in `VulkanLoader.cpp` ([06](06-vulkan-backend.md#how-to-change-it)).

## How to check

- Build both types: `./gradlew assembleDebug assembleRelease` in `Source/Android`.
- Install side by side: `adb install -r app/build/outputs/apk/debug/app-debug.apk` (a separate package from the official release).
- Logs: `adb logcat -s Dolphinemu DolphinEmuNative Dolphin`; for a JNI linkage problem add `AndroidRuntime`.
- Lifecycle: with a game running, fold and unfold, rotate, switch apps, and kill the process in the background; the game should pause and resume each time, and after a kill it should resume from `temp.sav`.
- Settings reach the core: change an item, then read User/Config/Dolphin.ini or GFX.ini (Settings › Config › User Data › Open User Data Folder, or `adb shell ls` on the printed path).
- Unit tests of the native code on a device: `Tools/run-unit-tests-android.sh` ([09](09-testing-debugging-tools.md)).

## In flux at the pin

- `847ac88a` (27 Nov 2026, merged 2 Dec): custom drivers on any arm64 device with API 28 or later. New; expect follow-ups.
- `5e03c37c` (22 Nov 2026): the Android-only `HK_MENU` hotkey; its author writes that they would like to refactor `HotkeyManager` later for Android-exclusive hotkeys.
- The conversion from Java to Kotlin and the NetPlay UI in Compose (`Source/Android/app/src/main/java/org/dolphinemu/dolphinemu/features/netplay/`) moved through 2026; for example `ContentHandler.kt` (`c93af1d3`, Apr 2026) and `DirectoryInitialization.kt` (`7ef29063`, Apr 2026) [log]. The tree holds no Java source at the pin [src: every file under the package directory is `.kt`].

## Terms

- **User directory**: Dolphin's `User` folder; on Android the app-specific external files directory, or the legacy `dolphin-emu` folder.
- **SAF**: Android's Storage Access Framework; folders and files are `content://` URIs with persisted permission grants.
- **Mangled URI**: a `content://` URI with "/name" appended by C++ code; `ContentHandler.unmangle()` resolves it.
- **Temporary state**: filesDir/temp.sav, written when the activity may be killed and loaded when the process comes back.
- **Write layer**: the config layer a `Settings` session writes to: `LAYER_LOCAL_GAME` per game, `LAYER_BASE_OR_CURRENT` otherwise.
- **Runtime-editable**: a setting that may change while the core runs (`isRuntimeEditable`).
- **Overrider**: the touch overlay's way of setting an emulated control directly (`ciface::Touch`).

## Not covered

- The NetPlay, cheats, Riivolution, Skylanders, Infinity base and system-update screens beyond their names; the RetroAchievements login UI.
- The theme system (`ThemeHelper`, `DolphinTheme.kt`) and the Android TV channel code.
- The internals of `InputOverlay.kt` beyond storage of positions and the override path; the input mapping dialogs.
- The OpenGL ES path (`EGLHelper.kt`, `NativeLibrary.eglBindAPI()`) and how the Vulkan swap chain uses the window: [06](06-vulkan-backend.md).
- libadrenotools itself (a submodule not checked out here).
- Behaviour on a real Fold 7: nothing here was measured on the phone; the fold and unfold sequence in section 7 is read from the code.

<!-- anchors-ignore: APerformanceHint GameManager GameState PerformanceHint PowerManager preferredDisplayModeId preferredRefreshRate setSustainedPerformanceMode setFrameRate ANativeWindow_setFrameRate WindowLayoutInfo resizeableActivity HostThreadLock | Android platform names searched for and absent from Dolphin's tree at the pin (HostThreadLock was removed by c73dde21) -->
<!-- anchors-ignore: assembleDebug assembleRelease debugImplementation UnsatisfiedLinkError AndroidRuntime | Gradle task and configuration names, a Java exception and a logcat tag: not identifiers in Dolphin's tree -->
