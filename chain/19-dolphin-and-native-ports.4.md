# Link 19, page 4: Dolphin and the native ports, continued

Page 4 of [link 19](19-dolphin-and-native-ports.md), whose first page holds the question, what the link rests on and the earlier lines. Lines here continue link 19's numbering (`python3 kit/f7.py chain next 19` gives the next free IDs) and are never moved to another page.

## Data

| ID | Fact | Label | Source |
|---|---|---|---|
| D19.268 | Dolphin for Android (master at pin 44f6a703) shows a core alert (a panic or warning) as a dialog over the game and blocks the thread that raised it until the user answers (`displayAlertMsg()`, `NativeLibrary.kt`); while a game boots, when no game screen exists, or when the screen's state is already saved, it shows a toast and does not wait. So a panic raised on the CPU thread mid-game holds the emulated CPU until it is answered [inferred]. | [doc]; [inferred] (the CPU thread held) | [expert/dolphin/07](../expert/dolphin/07-android-app.md), section 5 |
| D19.269 | Dolphin for Android (tag 2609 and master) names its emulation thread 'NativeEmulation' (`EmulationFragment.runWithValidSurface()`; it runs `NativeLibrary.Run()`: boot, then the host-job loop), beside the core's CPU and video threads; at master 44f6a703 a 'HotkeyScheduler' thread also wakes every 5 ms (`POLL_INTERVAL_MS`, `HotkeyScheduler.cpp`) while a supported hotkey is mapped and the game screen is resumed, else waits. Refines L19.31: two more thread names a per-thread read will show. | [doc] | [expert/dolphin/07](../expert/dolphin/07-android-app.md), section 6 |
| D19.270 | Dolphin for Android's hotkey thread came with `98c229ef` ('android: add global hotkeys', 18 Sep 2026) and its battery fix `f0ef8001` (polling only while the game screen is resumed and a supported hotkey is mapped; authored 24 Sep, committed 19 Oct 2026); neither is in tag 2609, whose Android code has no hotkey polling at all, so a 2609-based release such as 2609b most likely has no such wake-ups. Refines D19.144: the hotkey thread and its fix are both newer than tag 2609. | [doc]; [inferred] (2609b, a hotfix branch the clone lacks) | [expert/dolphin/07](../expert/dolphin/07-android-app.md), section 6 |
| D19.271 | Dolphin for Android (master at pin 44f6a703) sets its cache folder to the app's external cache folder (`context.externalCacheDir`, else `cacheDir`, `DirectoryInitialization.kt`) and builds the shader-cache folder (Shaders/), the cover cache and `gamelist.cache` under it (`FileUtil.cpp`), not under the user folder; so Android's Clear cache for Dolphin removes every shader cache [inferred from the paths]. | [doc]; [inferred] (what Clear cache removes) | [expert/dolphin/07](../expert/dolphin/07-android-app.md), section 10 |
| D19.272 | Dolphin for Android's Settings › Config › User Data › Export User Data writes the user folder into a zip named `dolphin-emu.zip` (`UserDataActivity.kt`, master at pin 44f6a703); the cache folder, which holds the shader caches, is not in it, and `Sys` and the GPU drivers sit in the app's internal `filesDir`. The manifest sets `requestLegacyExternalStorage`, `preserveLegacyExternalStorage` and `hasFragileUserData`. | [doc] | [expert/dolphin/07](../expert/dolphin/07-android-app.md), section 10 |
| D19.273 | Dolphin for Android (master at pin 44f6a703) adds a game folder through Android's folder picker with a persisted read-only grant (`MainPresenter.kt`), and a library rescan drops from the saved game folders any folder that does not exist at that moment (`GameFileCache.getFolderPaths(true)`), so a folder on an absent card or an unready provider loses its games until it is added again. | [doc] | [expert/dolphin/07](../expert/dolphin/07-android-app.md), section 10 |
| D19.274 | Dolphin for Android (master at pin 44f6a703) passes a controller's key and motion events to the core and hands one back to Android only when the core has not polled that input within 1,000 ms (`ACTIVE_INPUT_TIMEOUT`, `ControllerInterface/Android/Android.cpp`), so an unused button reaches Android (Back still opens the menu); the phone's own sensors are a separate input device, 'Device Sensors'. | [doc] | [expert/dolphin/07](../expert/dolphin/07-android-app.md), section 11 |
| D19.275 | Dolphin for Android's manifest (tag 2609 and master at pin 44f6a703) declares `<profileable android:shell="true">` (`AndroidManifest.xml`), so `simpleperf` run from adb can profile the installed release app on an unrooted phone. Refines D19.128: the app is profileable from the shell. | [doc] | [expert/dolphin/07](../expert/dolphin/07-android-app.md), section 13 |
| D19.276 | Dolphin at master 44f6a703 asks Android for nothing about speed, heat or frame rate: no match under `Source/Android` or `Source/Core` for `PerformanceHint`, `setSustainedPerformanceMode`, `AThermal`, `setFrameRate`, `ANativeWindow_setFrameRate`, `preferredRefreshRate`, `GameManager` or `setGameState`, and its thread-affinity helper (`Common/Thread.cpp`) has no caller, so no thread is pinned to cores. Refines C19.9: Dolphin requests no frame rate, game mode or performance hint itself. | [doc] | [expert/dolphin/07](../expert/dolphin/07-android-app.md), section 13 |
| D19.277 | Dolphin for Android (master at pin 44f6a703) takes a game from another app's intent in this order: `clipData` content URIs, `intent.data`, the string-array extra `AutoStartFiles`, the string extra `AutoStartFile` (`StartupHandler.getGamesFromIntent()`); only `MainActivity` and `TvMainActivity` call `StartupHandler.HandleInit()`, which then starts `EmulationActivity` with the game. Refines D19.40: the code reads AutoStartFile in MainActivity, the kit's target. | [doc] | [expert/dolphin/07](../expert/dolphin/07-android-app.md), section 14 |
| D19.278 | Dolphin for Android (master at pin 44f6a703) declares no notification permission; it asks for the microphone (`RECORD_AUDIO`) only when a setting that needs it is switched on; at first start it asks once whether to send usage statistics (off unless accepted); no update checker was found in the app. | [doc] | [expert/dolphin/07](../expert/dolphin/07-android-app.md), section 14 |
| D19.279 | Dolphin for Android logs under three logcat tags: 'Dolphinemu' for the core's log (`ConsoleListenerDroid.cpp`), 'DolphinEmuNative' for `MainAndroid.cpp`'s own lines and 'Dolphin' for the Kotlin side, whose verbose and debug lines appear only in debug builds (`utils/Log.kt`); `adb logcat -s Dolphinemu DolphinEmuNative Dolphin` reads all three (master at pin 44f6a703). Refines D19.229: the other two logcat tags and the filter for all three. | [doc] | [expert/dolphin/07](../expert/dolphin/07-android-app.md), section 15 |
| D19.280 | Dolphin's core log goes to the console (on Android, logcat) by default (`WriteToConsole` true) at verbosity Notice (`LogManager.cpp`, master at pin 44f6a703); Settings › Config › Log holds Write Logs to File (User/Logs/dolphin.log), Verbosity and the log types, and in a build without debug logging Verbosity offers nothing above Info. Refines D19.229: where Android sets the log and its highest level. | [doc] | [expert/dolphin/07](../expert/dolphin/07-android-app.md), section 15 |
| D19.281 | Dolphin for Android (master at pin 44f6a703) saves a running game to filesDir/temp.sav when its game screen saves its state other than for a configuration change (`EmulationActivity.onSaveInstanceState()`), and a game screen recreated while the core is not running boots from that file (`EmulationFragment.run()`). Refines O19.14: the full lifecycle check and the resume from temp.sav after a kill. | [doc] | [expert/dolphin/07](../expert/dolphin/07-android-app.md), "How to check" |
| D19.282 | The expert note's lifecycle check for Dolphin for Android: with a game running, fold and unfold, rotate, switch apps, and kill the process in the background; the game should pause and resume each time and, after a kill, resume from temp.sav. | [doc] | [expert/dolphin/07](../expert/dolphin/07-android-app.md), "How to check" |
| D19.283 | Two Android changes in Dolphin master 44f6a703 and not in tag 2609: `847ac88a` ('Android: Allow custom drivers regardless of GPU vendor', 27 Nov 2026, merged 2 Dec 2026 as pull request 15071) and `5e03c37c` ('Android: Add hotkey for opening the emulation menu', 22 Nov 2026, merged 29 Nov 2026 as pull request 15050). Refines D19.254: its merge date and the menu hotkey that came with it on master. | [doc] | [expert/dolphin/07](../expert/dolphin/07-android-app.md), "In flux at the pin" |

## Logic

| ID | From | Therefore |
|---|---|---|
| L19.52 | D19.276, D19.275, D19.56, L19.16, D19.79, C19.9 | Dolphin asks Android for no performance hint, sustained-performance mode, frame rate or core placement, and Game Mode most likely refuses it (L19.16), so on the phone its clocks, cores and panel rate are whatever One UI gives it by default; its only pacing is its own throttle to the game's speed (D19.79). A clock cap or heat behaviour in a Dolphin session comes from the system, not from Dolphin [inferred]. Refines C19.9: Dolphin itself asks Android for no hint, frame rate or core placement. |
| L19.53 | D19.277, D19.40, O19.1 | The kit's launch (`am start` of `.ui.main.MainActivity` with the string extra `AutoStartFile`) is a route Dolphin's code reads: a newly created `MainActivity` calls `StartupHandler.HandleInit()`, which takes the path from that extra (after clip data, the intent's data and `AutoStartFiles`) and hands the game to `EmulationActivity`. So D19.40's untested launch is expected to start the game, provided the path is one Dolphin's process can open: a file path, or a content URI it holds a read grant for [inferred]. |
| L19.54 | D19.254, D19.276, D19.144, C5.1 | Dolphin offers no GPU-clock control on the phone: at tag 2609 its `forceMaxGpuClocks` JNI hook (which calls `adrenotools_set_turbo()`) is declared but nothing calls it, and master removed it (`847ac88a`, 27 Nov 2026). With no performance hint either, link 5's heat and clock rules apply to Dolphin with no in-app lever; only the system sets the clock [inferred]. |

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
