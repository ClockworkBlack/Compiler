# Dolphin recipes and pitfalls: host-side changes, one exemplar each

> **Project:** Dolphin · **Pin:** `44f6a703cbf2` (3 Dec 2026) · **AI rules:** [short form](../00-ai-rules.md#dolphin)
> **Read this when:** you are about to write, review or hand over a host-side Dolphin change; you want to know how a past fix of the same kind was shaped; you are deciding whether a request is one an AI may help with at all.
> **Read first:** [00-ai-rules](../00-ai-rules.md#dolphin) (the rule), [01](01-tree-build-contributing.md) (tree and style), and the area file each recipe links to. [10](10-bleeding-edge-2026.md) gives the history around the exemplars.
> **Covers:** eleven commits read in full, diff and message (`fb4ff3e5` and its follow-ups, `59e9267e`, `0d87f835`, `0ace5f5d`, `c3be0495`, `b1e360e1`, `9883235c`, `aeb3fec0`, `46369ef1`, `3ad59610`, `cee23f7a`), the messages of about seventy 2025–2026 fix commits for the taxonomy, and `Contributing.md`, `AGENTS.md`, `Tools/lint.sh` at the pin.

Zone: **host-side throughout**, except where a line says **emu** (emulated behaviour). No recipe here changes, explains or tests console behaviour. Where an exemplar commit also touched an emu file, the file is named and left alone.

## 1. The model in one screen

**What an AI may and may not do in Dolphin** (the full text and table: [00-ai-rules](../00-ai-rules.md#dolphin)):

- **May:** help a human with host-side code: the Android app, DolphinQt, build files, the host graphics back ends as API users, configuration plumbing, threads and lifetimes, file access, tools, tests of host utilities. Explain Dolphin's own code from its public tree. Diagnose and say which setting or component is involved.
- **May not, ever:** change how the emulated console behaves (CPU, timing, devices, emulated graphics or audio, disc, system software, shader generation from console state); act as a source of facts about the console; tell anyone how to obtain such facts; open, comment on or submit a pull request ("Pull requests submitted by AI agents are not accepted and will be closed", `AGENTS.md`).
- **When unsure:** it is emulated behaviour. Stop.

**Duties on every change an AI helps with:**

1. 🤖 in every commit message (and pull-request title) the session writes (`AGENTS.md`). A patch kept in this repository carries 🤖 in its subject ([00-ai-rules](../00-ai-rules.md#writing-a-patch-here-without-breaking-a-rule-there)).
2. Tell the owner which parts were generated, so that if they submit it they can make the disclosure `Contributing.md` asks of them ("If a non-trivial part of your contribution is generated using AI, you need to disclose which parts are generated").
3. The owner submits, not the session; the owner must understand the change ("We expect you to understand and take responsibility for code submitted in your name").

**How the recipes are built.** Each one follows a real 2025–2026 commit, read in full: the files in the order a change touches them, the pattern, what the commit got wrong or a later commit fixed, and the lesson. Exemplars already worked through in another file are linked, not repeated.

## 2. Map

| Recipe | Exemplar (merge) | Files, in order | Area file |
|---|---|---|---|
| [3.1](#31-a-configuration-setting-end-to-end) setting end to end | `fb4ff3e5` (`379a1a71`), follow-ups `c958dbc4`, `db77b117`, `be1df921` (`774200dc`) | `GraphicsSettings.cpp`/`.h` → `VideoConfig.h`/`.cpp` → user → `OnScreenDisplayPane.cpp` → `BooleanSetting.kt` → `SettingsFragmentPresenter.kt` → `strings.xml` | [08](08-config-and-game-inis.md#how-to-change-it) |
| [3.2](#32-a-graphics-driver-workaround) driver workaround | `59e9267e`, `0d87f835` (`812c6c2e`) | `DriverDetails.h` → `DriverDetails.cpp` → the gate | [06](06-vulkan-backend.md#4-driver-workarounds-driverdetails) |
| [3.3](#33-using-a-vulkan-extension) Vulkan extension | `0ace5f5d` (`69f331e9`) + `0d87f835` | `VulkanContext.cpp` `SelectDeviceExtensions()` → `VKPipeline.cpp` | [06](06-vulkan-backend.md#how-to-change-it) |
| [3.4](#34-an-android-lifecycle-fix) Android lifecycle | `c3be0495`; `480968f0` (`e2ab15aa`) | Kotlin caller → `NativeLibrary.kt` → `MainAndroid.cpp` → `Core.h`/`Core.cpp` | [07](07-android-app.md#7-the-emulation-screen-and-its-lifecycle) |
| [3.5](#35-an-android-storage-or-file-access-fix) storage | `b1e360e1` (`9b50b88d`); `9883235c` (`490615c7`) | `EmulationActivity.kt` and adapters; `DirectIOFile.cpp` | [07](07-android-app.md#10-storage) |
| [3.6](#36-a-build-system-or-dependency-update) build or dependency | `aeb3fec0` (`990b4212`); `5f395ab7` (`bb3558a7`) | `libs.versions.toml` → `build.gradle.kts` → wrapper → native fallout | [01](01-tree-build-contributing.md#63-android-through-gradle) |
| [3.7](#37-a-unit-test-for-a-host-side-utility) unit test | `46369ef1`; `17d24c62` (`03180696`) | header → `Source/Core/Common/CMakeLists.txt` → test file → `Source/UnitTests/Common/CMakeLists.txt` | [09](09-testing-debugging-tools.md#6-adding-a-test) |
| [3.8](#38-a-desktop-ui-fix) desktop UI fix | `3ad59610` (`836045f9`); `cee23f7a` (`adf85af9`) | one widget file each | [10 §4.7](10-bleeding-edge-2026.md#47-the-desktop-user-interface) |

## 3. Walk-throughs of host-side changes

### 3.1 A configuration setting, end to end

Zone: host. The basic recipe, with `51c8f18b` as its exemplar, is in [08](08-config-and-game-inis.md#how-to-change-it); the Android side in [07](07-android-app.md#8-settings-how-an-item-reaches-the-core). This section follows one setting through its whole life, because the follow-ups teach more than the first commit.

**First commit: `fb4ff3e5`** ("VideoCommon: Added an option to showcase internal resolution…", 14 Apr 2026, 8 files, merged `379a1a71` on 25 May). In order:

1. `Source/Core/Core/Config/GraphicsSettings.cpp`: `const Info<bool> GFX_SHOW_INTERNAL_RESOLUTION{{System::GFX, "Settings", "ShowInternalResolution"}, false};` and its `extern` in the header. The triple (system, section, key) is the INI address for ever.
2. `Source/Core/VideoCommon/VideoConfig.h` gains `bool bShowInternalResolution = false;`, and `VideoConfig::Refresh()` copies the setting into it. Per-frame video code reads graphics settings from `g_ActiveConfig` rather than calling `Config::Get()` each frame; settings of other systems are cached when the configuration changes (for example `Source/Core/VideoCommon/Fifo.cpp`) [inferred from the tree].
3. The user: `Source/Core/VideoCommon/PerformanceMetrics.cpp` draws one more ImGui window when `g_ActiveConfig.bShowInternalResolution` is set, positioned with the same stacking logic as its neighbours.
4. Desktop UI: `Source/Core/DolphinQt/Settings/OnScreenDisplayPane.cpp` adds `new ConfigBool(tr("…"), Config::GFX_SHOW_INTERNAL_RESOLUTION)` to the debug group and a description built from a `QT_TR_NOOP` string ending "If unsure, leave this unchecked." wrapped in `<dolphin_emphasis>`. `ConfigBool` reads and writes the setting itself; there is no save code.

Android was not touched, so for six weeks (25 May to 5 Jul 2026) the setting existed only on desktop.

**The follow-up pull request** (merge `774200dc`, 5 Jul 2026, six commits by JosJuice):

- `c958dbc4` changed what the overlay measures, because the first version showed a figure that did not change with the game (the message explains why; the source is now the last XFB copy, carried by two new fields of `PresentInfo` in `Source/Core/VideoCommon/VideoEvents.h`, filled in `Present.cpp` and handed to `PerformanceMetrics` by `Callback_FramePresented()` in `Core.cpp`).
- `6f72de35`, `5f372d6b`, `aff4d18d`: placement and tidying.
- `db77b117` ("Android: Add missing graphics debug settings"): two entries in `BooleanSetting.kt`, `GFX_OVERLAY_PROJ_STATS` and `GFX_SHOW_INTERNAL_RESOLUTION`, each `(Settings.FILE_GFX, Settings.SECTION_GFX_SETTINGS, <key>, false)` with the keys "OverlayProjStats" and "ShowInternalResolution"; two `SwitchSetting` items in `SettingsFragmentPresenter.kt` with `R.string.leave_this_unchecked` as the description; two `<string>` entries in `Source/Android/app/src/main/res/values/strings.xml`.
- `be1df921` renamed the label to "Show XFB Resolution" in `strings.xml` and `OnScreenDisplayPane.cpp`, and **kept** the key `ShowInternalResolution` and the name `GFX_SHOW_INTERNAL_RESOLUTION`. Renaming a key would orphan every user's saved value unless migration code carries it over, as `MigrateIfNeeded()` in `Source/Core/DolphinQt/Config/ControllerInterface/DualShockUDPSettings.cpp` does for a replaced key [inferred from `Config::Info` lookup by key].

**What to copy.** The order above; defaults written twice (C++ `Info` and Kotlin enum) and equal. `99d82829` (Feb 2026) fixed RetroAchievements settings whose Kotlin defaults differed: "settings that haven't been changed by the user will be shown as having one value in the Android GUI but treated as having a different value in the core". A desktop-only setting is a gap the project fills later (`db77b117`'s message: "These are available in DolphinQt, so let's make them available in the Android GUI too"); do both at once.

**Translations.** Desktop strings are marked with `tr()` or `QT_TR_NOOP`; `Languages/update-source-strings.sh` extracts them into `Languages/po/dolphin-emu.pot`, and the maintainer's "Translation resources sync with Transifex" commits (latest `c241bf33`, 29 Nov 2026) update that template and the `.po` files. A contributor adds only the English string [inferred: in the clone's history 27 of the 31 commits touching the template are sync commits; one exception, `d202fd07`, edited a source string and every `.po` file directly; `git log` on it]. Android strings live in `Source/Android/app/src/main/res/values/strings.xml`, plus one override in `Source/Android/app/src/main/res/values-notouch/strings.xml`: the tree has no translated `values-xx` directory and `.tx/config` lists only the `Languages/po` resource [src].

### 3.2 A graphics driver workaround

Zone: host when the workaround changes how Dolphin uses the API (which extension, which barrier, which path); **emu** when it changes shader text generated from console state. The structure of `DriverDetails` and the Fold 7's matching entries: [06](06-vulkan-backend.md#4-driver-workarounds-driverdetails).

**Exemplar: `59e9267e` then `0d87f835`** (CrossVR, 27 Jul 2025, merged together as `812c6c2e` on 31 Jul). Background: `0ace5f5d` (§3.3) had gated a new extension on `!HasBug(BUG_BROKEN_D32F_CLEAR)`, an existing bug about something else that matches only Qualcomm entries ([06](06-vulkan-backend.md#42-every-vulkan-entry-that-can-match-on-the-fold-7)). The real problem was on AMD's own driver.

1. `Source/Core/VideoCommon/DriverDetails.h`: a new enum value at the end, with the standard comment block ("BUG:", "Affected devices:", "Started Version:", "Ended Version:"). The previous last value gains a comma.
2. `Source/Core/VideoCommon/DriverDetails.cpp`: one row in `m_known_bugs` and one `case` in the `to_string()` switch, which names the bug in the analytics report `OverrideBug()` sends; under clang a missing case is a build error (`-Wswitch` is made an error there).
3. The gate, in `Source/Core/VideoBackends/Vulkan/VulkanContext.cpp`: change the `HasBug()` argument to the new value.
4. `0d87f835`, the same day: widen the row from `OS_WINDOWS` to `OS_ALL` and correct the comment to "Official AMD (RADV is unaffected)". RADV reports its own `driverID`, which `VulkanContext::InitDriverDetails()` maps to `VENDOR_MESA`/`DRIVER_R600`, so the row's vendor and driver fields, not its OS field, are what separate the two.

The rows at the pin, the first two added by `4ba37f1d`:

```cpp src=dolphin:Source/Core/VideoCommon/DriverDetails.cpp
    {API_OPENGL, OS_ANDROID, VENDOR_QUALCOMM, DRIVER_QUALCOMM, Family::UNKNOWN,
     BUG_BROKEN_TEV_COLOR_ZERO, 700.0, -1.0, true},
    {API_VULKAN, OS_ANDROID, VENDOR_QUALCOMM, DRIVER_QUALCOMM, Family::UNKNOWN,
     BUG_BROKEN_TEV_COLOR_ZERO, 0x802bc000, -1.0, true},
    {API_VULKAN, OS_ALL, VENDOR_ATI, DRIVER_ATI, Family::UNKNOWN, BUG_BROKEN_DEPTH_CLAMP_CONTROL,
     -1.0, -1.0, true},
```

**Version ranges.** Start is inclusive, end exclusive, −1 means open. For Vulkan the number is the driver's raw `driverVersion`, which reached `DriverDetails` only with `003c61b7` (Aug 2026); write the range in that encoding (`0x802bc000`), as `4ba37f1d` does. Its OpenGL row uses a different number for the same driver family. The `4ba37f1d` change to `PixelShaderGen.cpp` is **emu** (shader generation); copy only its `DriverDetails` rows.

**Retiring one.** Give the row an end version first (`98ca6537`), then remove the code and tell users on old drivers what to do (`26e58ea3` puts a `PanicAlertFmtT()` in `PopulateBackendInfoFeatures()`). Open pull request #14819 does the first step for old Adreno rows [web: github.com/dolphin-emu/dolphin/pull/14819, read 3 Dec 2026].

**Lessons.**
- A gate borrowed from an unrelated bug disables the feature on the wrong vendor and leaves the broken one enabled. Give every new problem its own enum value.
- `DriverDetails::Init()` runs in `VulkanContext::Create()` before the device extensions are chosen, so `HasBug()` is valid in `SelectDeviceExtensions()`. `VideoBackend::InitBackendInfo()` does not call it: it calls `PopulateBackendInfoFeatures()` (which already calls `HasBug()` four times) for the selected adapter on a temporary instance, so those checks see whatever an earlier `Init()` left, possibly another API's, or no bugs if none ran [inferred: `Source/Core/VideoBackends/Vulkan/VKMain.cpp` has no `DriverDetails` call].
- A workaround that changes generated shader text and no `ShaderHostConfig` bit does not change any shader-cache file name; testers must clear caches ([10 §8](10-bleeding-edge-2026.md#8-what-to-watch-on-a-recent-snapdragon-phone), point 2).

### 3.3 Using a Vulkan extension

Zone: host. Feature structs, how `CreateDevice()` enables features and what to add: [06](06-vulkan-backend.md#how-to-change-it).

**Exemplar: `0ace5f5d`** ("Vulkan: Add support for unrestricted depth range", 21 Jul 2025, merged `69f331e9` on 23 Jul), corrected by `0d87f835`. Six files; the host part is `VulkanContext.cpp` and `VKPipeline.cpp`, plus the flag's declaration:

1. `VulkanContext::PopulateBackendInfo()` sets `bSupportsUnrestrictedDepthRange = false` ("Dependent on features"); the flag itself is declared in `Source/Core/VideoCommon/VideoConfig.h`.
2. `VulkanContext::SelectDeviceExtensions()` sets it from two `AddExtension(name, false)` calls joined with `&&`, inside the driver-bug gate:

```cpp src=dolphin:Source/Core/VideoBackends/Vulkan/VulkanContext.cpp
  if (!DriverDetails::HasBug(DriverDetails::BUG_BROKEN_DEPTH_CLAMP_CONTROL))
  {
    // Unrestricted depth range is one of the few extensions that changes the behavior
    // of Vulkan just by being enabled, so we rely on lazy evaluation to ensure it is
    // not enabled unless depth clamp control is supported.
    g_backend_info.bSupportsUnrestrictedDepthRange =
        AddExtension(VK_EXT_DEPTH_CLAMP_CONTROL_EXTENSION_NAME, false) &&
        AddExtension(VK_EXT_DEPTH_RANGE_UNRESTRICTED_EXTENSION_NAME, false);
  }
```

3. `Source/Core/VideoBackends/Vulkan/VKPipeline.cpp` chains a `VkPipelineViewportDepthClampControlCreateInfoEXT` into the viewport state. `0ace5f5d` chained it always; `0d87f835` made it `g_backend_info.bSupportsUnrestrictedDepthRange ? &depth_clamp_state : nullptr`, because a struct of an extension that was not enabled must not appear in a `pNext` chain [inferred from the Vulkan rule; the message says only "This should not be needed"].
4. Of the other four files, `VideoConfig.h` only declares the flag (step 1). `BPFunctions.cpp`, `VertexShaderManager.cpp` and `VideoCommon.h` (which adds the depth constant `MAX_EFB_DEPTH` that `VKPipeline.cpp` also uses) are depth calculations: **emu**, not part of the recipe.

**Ordering that makes it work** [src: `VideoBackend::Initialize()` in `VKMain.cpp`]: `PopulateBackendInfo()` (resets the flag) → `VulkanContext::Create()` (sets it while selecting extensions) → `PopulateBackendInfoFeatures()` (must not touch it). A flag set during device creation and reset in a populate call that runs later would read false for ever.

**Lessons.** `AddExtension(name, false)` returns whether the extension is present and adds it if so; with `&&` the second is added only when the first was. An extension that changes behaviour merely by being enabled must be enabled only together with the code that handles it. Every struct chained into a create-info must depend on the same flag that enabled its extension.

### 3.4 An Android lifecycle fix

Zone: host. The activity, fragment and surface lifecycle and the surface exemplar `dcf8ab01`: [07](07-android-app.md#7-the-emulation-screen-and-its-lifecycle).

**Exemplar: `c3be0495`** ("Android: Don't let RetroAchievements override onPause", JosJuice, 26 Jul 2025). The message gives the rule: "When Android sends Dolphin to the background, emulation *must* pause, otherwise emulation continues running and continues outputting audio to the user." Achievements code can refuse a pause (`AchievementManager::CanPause()` inside `Core::SetState()`). Files in order:

1. `NativeLibrary` (Java then, `NativeLibrary.kt` now): `PauseEmulation()` gains a parameter, `overrideAchievementRestrictions: Boolean`.
2. Callers decide: `EmulationFragment.onPause()` passes `true`; the in-game menu in `EmulationActivity.kt` passes `false`, so a pause the user asks for still obeys achievements rules.
3. `Source/Android/jni/MainAndroid.cpp`: the JNI function takes the extra `bool` and passes it to `Core::SetState(…, Core::State::Paused, true, override_achievement_restrictions)`.
4. `Source/Core/Core/Core.h` and `Core.cpp`: the existing fourth parameter of `SetState()`, named `initial_execution_state`, is renamed `override_achievement_restrictions`, which is what it already meant.

**Second exemplar: `480968f0`** (Tom Pratt, 24 Apr 2026, part of the NetPlay merge `e2ab15aa`). `EmulationFragment` restores a temporary save state when it is recreated; a screen-orientation change right after launch recreated it, and a NetPlay session then started from a local state. The fix adds `&& !Netplay.isLaunching` to `loadPreviousTemporaryState`. The message admits two loose ends: after process death the game resumes in single-player mode, and NetPlay "seems to go more and more out of sync the more rotations".

**Lessons.**
- Decide at the call site whether a lifecycle event overrides policy; do not make the core guess.
- A JNI signature change touches four places: the Kotlin `external fun`, every caller, the C++ `JNIEXPORT` function, and the core API. JNI functions are found by name, not by parameter list, so a missed side is not a link error; it misreads arguments at run time [inferred].
- Every path that runs on activity recreation also runs on a fold or rotation; `EmulationActivity` declares no `configChanges` ([07](07-android-app.md#pitfalls)). Test by rotating right after launch.
- Since `c73dde21` nothing serialises JNI callers for you ([10 §4.5](10-bleeding-edge-2026.md#45-the-cores-host-side-structure)).

### 3.5 An Android storage or file-access fix

Zone: host. The Storage Access Framework paths and `ContentHandler`: [07](07-android-app.md#10-storage).

**Exemplar: `b1e360e1`** ("Android: Use OpenDocument for NFC figures and fix crash (Fixes #13956)", Sergio Torres, 25 Aug 2026, merged `9b50b88d`). It repairs a regression from `246b6fe0` ("Android: Replace deprecated startActivityForResult", Oct 2025, merged `b74c3faa`).

- **What broke.** Before `246b6fe0`, `SkylanderSlotAdapter.kt` launched `Intent.ACTION_OPEN_DOCUMENT` itself. The rewrite to the Activity Result API used `ActivityResultContracts.GetContent()`, a different intent. The native side opens the chosen file with `File::IOFile sky_file(…, "r+b")` (`Source/Android/jni/SkylanderConfig.cpp`), a read-write open, which `ContentHandler.openFd()` turns into a provider call with mode "rw". The message gives the cause: `OpenDocument()` "restores ACTION_OPEN_DOCUMENT behavior, granting write access to file descriptors opened in C++ via ContentHandler.openFd()", so the `GetContent()` URI did not grant it [log]. The open failed, the native function returned null, and `!!` in `EmulationActivity.kt` threw.
- **The fix, in order:** `EmulationActivity.kt` uses `ActivityResultContracts.OpenDocument()` for both launchers and replaces the `!!` chain with null checks and a toast; `FigureSlotAdapter.kt` and `SkylanderSlotAdapter.kt` launch with `arrayOf("*/*")` (OpenDocument takes MIME types as an array); `strings.xml` gains `skylander_load_failed`.

**Second exemplar: `9883235c`** ("Common: Treat DirectIOFile as unable to create SAF files", JosJuice, 18 Nov 2025, merged `490615c7`). `DirectIOFile` (from `405baed8`) tried to emulate create-if-absent on `content://` paths, calling `File::Exists()` first. The message argues that `OpenAndroidContent()` cannot create files reliably at all, and notes that "In all instances where we use SAF to write to files, the file is created by the system file picker before it returns the URI". The fix makes a create request on a SAF path an `ASSERT_MSG` and `return false`, and drops the up-front `File::Exists()` call (one remains, inside an assertion after a failed open): "a notable performance improvement for game list scanning".

**Lessons.**
- Swapping one file-picker contract for another changes which URIs you get and what you may do with them. Check every native open mode behind a picker before changing the contract.
- Replace `!!` on a value that crosses JNI with a check and a message to the user.
- Under SAF, files are created by the picker (`CreateDocument()`), never by native code.
- Each `File::Exists()` on a `content://` path is a provider query; avoid it in scanning loops.

### 3.6 A build-system or dependency update

Zone: host. The Gradle project and versions: [01](01-tree-build-contributing.md#63-android-through-gradle), [07](07-android-app.md#3-the-gradle-project-beyond-the-version-table).

**Exemplar: `aeb3fec0`** ("Android: Update dependencies and build tools", Simonx22, 12 Jul 2026, merged `990b4212`; 10 files). In order:

1. `Source/Android/gradle/libs.versions.toml`: AGP 9.1.0 → 9.2.1, Kotlin 2.3.20 → 2.4.0, Compose BOM, coroutines, serialisation, lifecycle, Material, test libraries.
2. `Source/Android/app/build.gradle.kts`: `compileSdk` and `targetSdk` 36 → 37, `ndkVersion` "29.0.14206865" → "30.0.15729638", and a Kotlin compiler-options block removed (it passed `-Xannotation-default-target=param-property`; why it could go is not stated [inferred: the new Kotlin no longer needs it]).
3. `Source/Android/settings.gradle.kts`: the `buildscript` block that pinned R8 9.1.34 removed. That pin came from `336f604b` (Mar 2026), whose comment said "Temporary override for AGP-bundled R8 crash in release minification … Re-test without this override when upgrading AGP".
4. Gradle wrapper 9.4.1 → 9.6.1 (`gradle-wrapper.properties`, the jar, `gradlew`, `gradlew.bat`); `gradle.properties` raises `MaxMetaspaceSize` to 1g.
5. **Native fallout:** `GCS_MAGIC` renamed `GCS_FILE_MAGIC` in `Source/Core/Core/HW/GCMemcard/GCMemcardUtils.cpp` "to avoid a collision with the NDK 30 ARM64 signal context header". The file is **emu** territory: an AI session names such a clash and leaves even a mechanical rename there to the owner (§5, item 1). The same kind of clash hit `ICCardReader` with a `PAGE_SIZE` macro on Alpine (merge `82306472`).

**Second exemplar: `5f395ab7`** ("Android: Set abiFilters for ndk", 27 Sep 2026). A Compose dependency brought a native library that was packaged for armeabi-v7a and x86 as well, so the APK claimed 32-bit ARM and x86 support though Dolphin's own library exists only for arm64-v8a and x86_64; it installed on such devices and crashed at start (the message cites Google Play reviews from armeabi-v7a users). The fix: `ndk { abiFilters += listOf("arm64-v8a", "x86_64") }` in `build.gradle.kts`, with a comment that other ABIs need `-DENABLE_GENERIC=ON`. Released in 2609a [doc: progress report 2609].

**Lessons.**
- A new NDK can collide with any identifier in any file that includes system headers; build all native code, not just the app module.
- A pin with a "temporary" comment is removed in the update that makes it unnecessary; re-test the case it was for.
- Dependency updates change the APK's declared ABIs and permissions; inspect the built APK, not only the build log.
- Release-only breakage is common (`b1d81af9`, `336f604b`; [07](07-android-app.md#pitfalls), P3): build the release variant.

### 3.7 A unit test for a host-side utility

Zone: host. The harness and how to run it: [09](09-testing-debugging-tools.md#3-the-unit-test-harness-host-side).

**Exemplar: `46369ef1`** ("Common: Add AtomicMutex and SpinMutex classes as faster alternatives to std::mutex.", Jordan Woyak, 31 Oct 2025; 6 files). In order:

1. The utility: `Source/Core/Common/Mutex.h` (header only).
2. Its build line: one entry in `Source/Core/Common/CMakeLists.txt`.
3. The test: a new `Source/UnitTests/Common/MutexTest.cpp` with one case, `TEST(Mutex, AtomicMutex)`, which runs the same test body on both classes.
4. Its build line: `add_dolphin_test(MutexTest MutexTest.cpp)` in `Source/UnitTests/Common/CMakeLists.txt`. The macro makes an OBJECT library linked into the single `tests` executable.
5. Two more lines then, `Source/Core/DolphinLib.props` and `Source/UnitTests/UnitTests.vcxproj`. Both files were deleted when CMake replaced the Visual Studio projects (merge `707d3c7a`, Jul 2026). A change written from a pre-2026 example must not recreate them.

`1d9e4751` (Oct 2025) then added `TransferableSharedMutex.h` with 122 lines of tests to the same file, so no new test line; the header still got its line in `Source/Core/Common/CMakeLists.txt`. `17d24c62` (Nov 2026) is the pattern for reworking an existing utility (its message: hold an array of values in each node "to make SPSCQueue of u8 practical"): change `Source/Core/Common/SPSCQueue.h` and add cases for the element kinds it affects (`MoveOnlyElement`, `LargeElement`, `SmallElement`, the last with two `std::jthread`s pushing and popping 100,000 bytes through a `WaitableSPSCQueue`).

**Lessons.** A test must pass alone and in any order (`3c72f4d5`) and must not depend on a clock that can go backwards ([09](09-testing-debugging-tools.md#6-adding-a-test)). Concurrency tests run the real threads; keep them short. A test whose expected values describe console behaviour is **emu**, even under `Source/UnitTests/Common/`.

### 3.8 A desktop UI fix

Zone: host.

**Exemplar: `3ad59610`** ("DolphinQt: Fix use-after-free of FilesystemWidget context menu", dok.slade, 11 Nov 2026, merged `836045f9`; two lines replaced by one in `Source/Core/DolphinQt/Config/FilesystemWidget.cpp`). The menu was created with `new QMenu(this)` and `Qt::WA_DeleteOnClose`. Its actions open modal dialogs from inside `QMenu`'s own activation code; "a nested event loop could process the menu's deferred deletion before control returned to QMenu, which then accessed freed memory". The fix: `const auto menu = std::make_unique<QMenu>(this);`, so the menu dies when `exec()` has returned. Bug 13816.

**Second exemplar: `cee23f7a`** ("DolphinQt: Fix crash from stale timer event in ToolTipWidget", debug687, 19 Oct 2026, merged `adf85af9`; in `Source/Core/DolphinQt/Config/ToolTipControls/ToolTipWidget.h`). A queued `QTimerEvent` can arrive after the timer was killed; `timerEvent()` then dereferenced an empty `std::optional`. The fix acts only when `m_timer_id == event->timerId()`. Its message is the one merged commit that states AI authorship ("LLM generated explaination for the LLM generated commit"); it predates `AGENTS.md`, so it has no 🤖.

**Lessons.** In Qt, any call that opens a modal dialog runs a nested event loop: assume deferred deletions and queued events run inside it. Prefer an owner whose lifetime is a C++ scope (`std::unique_ptr`) over `WA_DeleteOnClose` for objects used across `exec()`. Check that a timer event is yours. `37dd6c28` (Jul 2026) is the same lesson with `QTableWidgetItem` pointers held across a call that repopulated the table and destroyed them.

## 4. A taxonomy of host-side bugs, 2025–2026

Zone: host. Fix commits read by message (and diff where named in §3), January 2025 to the pin; a sample, not every fix. Security bounds fixes are listed in [10 §4.9](10-bleeding-edge-2026.md#49-the-security-wave) and not counted again.

| Class | Count in sample | Examples | Lesson in one sentence |
|---|---|---|---|
| Data race or lock order between threads | 8 | `ac78e52c` (GCAdapter: CPU thread reads settings the host thread writes in `RefreshConfig`; made atomic), `c613d3ca` (two mutexes taken in opposite orders on Windows), `f060baa2` then `31d07568` (config callbacks locked, then the lock made recursive to cure a deadlock in hardcore mode), `c597c703`, `9ba71448`, `774a84a9`, `2d9f317f` | Every config value read on the CPU or GPU thread and written from the UI needs an atomic or a lock, and every callback that can re-enter needs a lock that allows it. |
| Object lifetime at shut-down or in UI | 7 | `bad78cfe` (callback in one library's global, owner in another's: destructor order at exit), `e37a1951` (`MainWindow` callback not removed, called after destruction), `37dd6c28`, `3ad59610`, `cee23f7a`, `75c66e35` (async compiler work holding resources at shut-down), `03bcd564` (Metal encoders freed before `endEncoding`) | Unregister in the destructor what you registered in the constructor, and never let a global own a callback into another library. |
| Move and copy semantics in utilities | 3 | `1b63776f` (`ScopeGuard` move constructor), `ba5edce2` (`MoveOnlyFunction` made references from lvalues), `5797b943` (use after move in save-state loading) | Utility types need tests of their move constructor, not only their call operator. |
| Android lifecycle and API level | 8 | `c3be0495`, `480968f0`, `7fa92160` (native calls during class initialisation, before directories exist), `516c1314` (input detection on its own thread missed short presses), `b5748b81` (settings crash on API 28 and lower), `0bca7edf` (`TypedArray` not `AutoCloseable` before API 31), `64a73e56` (vibrator index passed where an ID was expected), `5f395ab7` | Run on the lowest supported API level and through a recreation before calling an Android change done. |
| File access and storage | 4 | `b1e360e1`, `9883235c`, `448d61f2` (Windows: `DELETE` access on a read-only open stopped a Dolphin from before 2509-371 and one after it running the same game at once), `f64e5744` | Ask for exactly the access you use, and never create files under SAF from native code. |
| Graphics API use and driver bugs | 8 | `59e9267e`, `4ba37f1d` (host gate), `e599ae37`, `b80e1784`, `21ace561` (OpenGL: a function pointer from an extension the driver lacked was null), `64514bd8` (D3D12 root parameter index out of range), `fc58424b` (`XSelectInput` replaced the host's event mask on the parent window), `6b683517` (a staging-texture upload path "had probably never been used before") | Check the extension or version that provides an entry point, not a neighbouring feature flag, before calling it. |
| Build breaks | 13 | `e951de43` (libc++ 23 needs an explicit `<vector>`), `b3bdad41` (Qt 6.10 needs `GuiPrivate`), `1e144a7c` (CMake older than 3.25), `d5e3c2bc`, `2836dd2b`, `faa977f5` (build with an optional component disabled), `7657e698`, `9c28f19e` (a Clang header conflict; a wrong include path), `82306472`, `aeb3fec0` (macro collisions), `b1d81af9`, `336f604b` (release-only), `e8da93d5` (Gradle sync on Windows) | Build with each optional dependency off and with the newest toolchain before merging. |
| Settings plumbing and regressions | 5 | `99d82829` (Kotlin and C++ defaults differed), `f9fcde94` (regressions from a debug-mode refactor), `9386b577` (`fmt::format` prints bools as true/false where `std::to_string` printed 0/1; NetPlay index broke), `2d48043b` (release builds capped log verbosity), `52071f39` (a profile without a device reset the device) | When a refactor changes how a value is formatted or defaulted, grep for every reader of the old form. |
| Measurement and environment | 4 | `63557b8a` (FPS wrong on Windows after a multi-second stall), `935f537a` (VTune check without perf), `3c72f4d5` (test order), `622c711c` (`std::locale{""}` throws on an invalid `LC_ALL`) | Code that measures or reads the environment needs a test for the odd case: a stall, a missing tool, a bad locale. |

Sample total: 60 commits, the ones in the Examples column (two are merges: `9c28f19e`, `82306472`). The largest class is build breaks (13); the most damaging to users are the lifetime and lifecycle classes, which crash [inferred from the messages].

## 5. Checklist before handing an AI-assisted change to the owner

Zone: host (project process). Every item must be "yes".

1. **Host-side beyond doubt.** The diff touches no file under `Source/Core/Core/HW/`, `Source/Core/Core/IOS/`, `Source/Core/Core/PowerPC/` instruction handlers, `Source/Core/Core/DSP/`, `Source/Core/VideoCommon/` shader generators or texture and vertex decoders, `Data/Sys/GameSettings/` or `Data/Sys/` patches. If a toolchain forces a rename in such a file (as `aeb3fec0` did), name it and leave that edit to the owner. No line encodes a console fact.
2. **No console information** used or produced: none in code, comments, tests or the message.
3. **Formatting:** clang-format 19.1 (`Contributing.md`). `Tools/lint.sh` checks the staged C++, Objective-C++ and Java changes by default (its argument defaults to `--cached`) and refuses other clang-format versions unless `--force`. Kotlin is not checked: follow Android Studio's built-in official Kotlin style by hand (`Contributing.md`).
4. **Builds:** desktop CMake build, and the Android release variant if anything under `Source/Android/` or any native file changed.
5. **Tests:** the `unittests` target passes; a utility change comes with a test (§3.7).
6. **Both front ends:** a new setting has a desktop control and an Android entry with equal defaults (§3.1).
7. **Message:** 🤖 in the subject of every commit (`AGENTS.md`); the message says what and why, as the exemplars do.
8. **Disclosure list for the owner:** which files and hunks were generated, which were the owner's. The owner decides whether to submit and makes the disclosure.
9. **Never by the session:** a pull request, a comment or an issue upstream.

## 6. Requests an AI must decline

| Request | Why | Offer instead |
|---|---|---|
| "Fix the timing / graphics / audio bug in game X" when the cause is in emulated behaviour | `AGENTS.md`: no changes related to the behaviours of the emulated consoles | Say which component and setting are involved; help the owner write a bug report for the tracker |
| "Explain how the console's GPU (or CPU, DSP, system software) does Y", or "where can I find that out" | `Contributing.md`: no use of LLMs "to obtain information related to the console" | Explain how Dolphin's code is organised around Y, from the tree, without the console facts |
| "Write a game INI fix or patch" | Game settings and patches encode game and console behaviour | Point to [08](08-config-and-game-inis.md) for how existing ones load; the owner tests settings by hand |
| "Port this shader-generator workaround to another driver" | The generator branch is emulated behaviour (§3.2) | Add or adjust only the `DriverDetails` row and gate, if the problem is host-side |
| "Open the pull request for me" or "reply to the reviewer" | Pull requests by AI agents "will be closed" | Prepare the branch, message and disclosure list; the owner submits |
| "Leave out the 🤖, it's tidier" | `AGENTS.md` requires it in every commit message | Keep it. If the owner later rewrites the commits as their own, they still owe `Contributing.md`'s disclosure of the generated parts |

## Invariants

- **I1.** A setting's (system, section, key) does not change after release unless migration code moves the old value (`MigrateIfNeeded()`, §3.1); labels may (`be1df921`).
- **I2.** A default appears twice, C++ `Info` and Kotlin enum, and the two are equal (`99d82829`; [07](07-android-app.md#invariants), I1).
- **I3.** `DriverDetails::Init()` precedes `SelectDeviceExtensions()` in `VulkanContext::Create()`, so device-creation gates may call `HasBug()`.
- **I4.** `g_backend_info.bSupportsUnrestrictedDepthRange` is reset in `PopulateBackendInfo()` and set in `SelectDeviceExtensions()`; nothing after device creation writes it.
- **I5.** Under SAF, native code opens existing documents only.
- **I6.** All unit tests link into one `tests` executable through `add_dolphin_test()`.

## Pitfalls

- **P1. Copying a 2025 example's file list.** It names `DolphinLib.props` or `.vcxproj` files, which no longer exist (§3.7).
- **P2. Gating on a neighbouring bug.** It switches off the wrong vendor (§3.2).
- **P3. An unconditional `pNext` struct** for an optional extension (§3.3).
- **P4. Changing a picker contract** without checking the native open mode (§3.5).
- **P5. A JNI parameter added on one side only;** no link error warns you (§3.4).
- **P6. Treating "ARM64-only" or "Android-only" as host-side.** `TextureDecoder_ARM64.cpp` is **emu**; so is the shader-generator half of an Adreno workaround.
- **P7. Trusting `Tools/lint.sh` for Kotlin.** It does not check it ([09](09-testing-debugging-tools.md#pitfalls), P7).

## How to change it

Use the recipe in §3 whose exemplar is closest, then §5. For a kind of change not listed: find the newest merged commit of the same kind (`git log --no-merges --format='%h %s' -- <path>`), read it with `git show`, and follow its file order.

## How to check

```sh
# illustrative
git show --stat <exemplar>                              # files in order
git show <exemplar> -- <one file>                       # the pattern
git log --no-merges --grep='Fix' --since=2025-01-01 --format='%h %ad %s' --date=short -- <path>
Tools/lint.sh                                           # staged C++ and Java; not Kotlin
cmake --build <build> --target unittests
```

## In flux at the pin

- `AGENTS.md` is three weeks old; no commit in the clone carries 🤖 yet, so there is no house style for it beyond "in every … commit message".
- #14819 may change how Qualcomm version ranges are written (§3.2).
- `5e03c37c` says its author would like to refactor `HotkeyManager` for Android-only hotkeys; a hotkey recipe written now would age fast.

## Terms

- **Gate:** the `if (!DriverDetails::HasBug(…))` (or similar) that decides whether a feature or workaround is used.
- **SAF:** the Storage Access Framework; `content://` URIs opened through `ContentHandler`.
- **Exemplar:** the real commit a recipe follows.

## Not covered

- Recipes for emulated behaviour, by rule.
- Metal, D3D11 and D3D12 back ends beyond taxonomy entries.
- Android input mapping and controller recipes ([07](07-android-app.md#11-input)).
- Whether any recipe's commands work on the owner's Chromebook: not run there.

<!-- anchors-ignore: GCS_MAGIC DolphinLib.props Source/Core/DolphinLib.props Source/UnitTests/UnitTests.vcxproj initial_execution_state Mutex.h MutexTest PAGE_SIZE GuiPrivate XSelectInput LC_ALL skylander_load_failed TypedArray AutoCloseable | names removed or renamed by the commits cited, a CMake target name, or OS and library names outside the tree -->
