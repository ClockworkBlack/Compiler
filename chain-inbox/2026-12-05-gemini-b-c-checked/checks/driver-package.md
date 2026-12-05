> The working record of one checker, 5 Dec 2026. The staged lines in [../README.md](../README.md) are the final form: times there are in UTC, pins read "repo at X", and later findings are added (for Banana Native, BBD10 answers the open item on `dm_thermal_now`).

# P3 (Qualcomm pre-release GPU driver package): Gemini's G1–G34 checked at the sources

Read 5 Dec 2026. 

## Pins I resolved myself

| Repo | Tag | Tag object | Commit | How |
|---|---|---|---|---|
| aosp-mirror/platform_frameworks_base | android-16.0.0_r2 | 2a3d886f9fbc48e938b3d98f30bae9a6770e5887 | 99b01a65cc4c104933788b3143285ab6bae65827 | `git ls-remote` (annotated tag, `^{}` deref) |
| aosp-mirror/platform_packages_apps_settings | android-16.0.0_r2 | f9a6479788600680794df2cbd5100830845d5286 | 0fb38ed81e9b49d5da4be8f50d9d69865c1192e8 | `git ls-remote` (same commit as android-16.0.0_r1) |
| aosp-mirror/platform_build | android-16.0.0_r2 | 293b26f5697b5e49e4a2bcceda2d5f857b1fa790 | c2fb95ace468e52ec9146c9a6f4202ebabdc68c6 | `git ls-remote` |
| LineageOS/android_frameworks_native (**not AOSP**: a stand-in, see below) | branch lineage-23.0 (Android 16) | n/a | 2856362fe39c39ccb836f307ead0f2b056960e40 | `git ls-remote` |

What could not be reached:
- **aosp-mirror/platform_frameworks_native** isn't available here. raw.githubusercontent gives 404 for every ref, `git ls-remote` asks for credentials, and `add_repo` answers "you don't have access". **android.googlesource.com** is refused by the proxy (403). I read frameworks/native (GraphicsEnv.cpp, GpuService.cpp, GpuStats.cpp, GpuStatsInfo.cpp, vulkan/libvulkan/driver.cpp) from **LineageOS lineage-23.0 @ 2856362**, an Android 16 fork. The lines are probably AOSP's own, but I can't prove that, so every frameworks/native statement below carries the label "[doc] (LineageOS lineage-23.0, not the AOSP tag)".
- **No Android 17 tag on aosp-mirror.** frameworks_base's newest android-16 tag is android-16.0.0_r3 (tag ac202657…, commit 33b96ce8a122757002e5040ac59824bd7a262e00), and `refs/tags/android-17*` returns nothing on frameworks_base, packages_apps_settings or build. The Android 17 differences are therefore unchecked.
- I checked that Gemini's own pins are real. At b27fecd0ffb3 the file GraphicsEnvironment.java has blob 92be4c0c7dc303e0b766e0190f67c341c40fafdc, as Gemini said. Its text from `chooseDriverInternal` through the start of `chooseAbi` is **identical** to the text at android-16.0.0_r2 (diff empty). The tag's own blob is 45a7afa014a1f81e47a4e511473b5a7a07a68ef9.
- Blocked hosts, so the claims that rest on them are unchecked: bayton.org, apkmirror.com, xdaforums.com, play.google.com, fauxvkdb.canonspike.com, qualcomm.com, 9to5google.com, source.android.com and wiki.androidperformance.com (connection refused, code 000). github.com and api.github.com returned 403 for godotengine/godot, StevenMXZ/Adreno-Tools-Drivers and the other issue trackers. developer.android.com worked.

Below, "GE" means `core/java/android/os/GraphicsEnvironment.java` at base@99b01a6.

## Verdicts, G1–G34

| ID | Gemini's claim (short) | Verdict | What the source supports | Pin (repo @ commit, path, lines) | Quote copied from the source | Gemini's quote at its stated lines? | Label | Chain |
|---|---|---|---|---|---|---|---|---|
| Gemini's G1 | BP2A.250605.031.A3 = android-16.0.0_r2 | **confirmed** through build_id.mk. The build-numbers page is blocked, and the security patch date is unchecked | The build ID at the tag is BP2A.250605.031.A3 | platform_build @ c2fb95ace468e52ec9146c9a6f4202ebabdc68c6, core/build_id.mk L21 | `BUILD_ID=BP2A.250605.031.A3` | Gemini gave no lines (a web page) | [doc] | agrees with the brief ("we checked build/make core/build_id.mk") |
| Gemini's G2 | base tag 2a3d886f… → commit 99b01a65… | **confirmed** for the hashes. The tag and author dates are unchecked (no API) | as claimed | git ls-remote on aosp-mirror/platform_frameworks_base | `2a3d886f9fbc48e938b3d98f30bae9a6770e5887	refs/tags/android-16.0.0_r2` / `99b01a65cc4c104933788b3143285ab6bae65827	refs/tags/android-16.0.0_r2^{}` | n/a | [doc] | n/a |
| Gemini's G3 | android-17.0.0_r1 = CP2A.260605.016, build commit 5ce6f787… | **unchecked** | No Android 17 tag on aosp-mirror; googlesource is blocked | n/a | n/a | n/a | n/a | n/a |
| Gemini's G4 | base android-17.0.0_r1 → 94b4c163… | **unchecked** | same as G3 | n/a | n/a | n/a | n/a | n/a |
| Gemini's G5 | GE and Settings.java "could not be opened" at the tag | **refuted** as a fact about the sources: both open at android-16.0.0_r2 through aosp-mirror. The failure was in Gemini's tool | GE has 971 lines; Settings.java 22,097 | base @ 99b01a65… | n/a | n/a | n/a | n/a |
| Gemini's G6 | native and Settings-app files not openable at the tag | **corrected**: the Settings app opens at the tag (0fb38ed…). frameworks/native is truly unreachable on both AOSP hosts from here, so I read it from LineageOS lineage-23.0 instead | n/a | n/a | n/a | n/a | n/a | n/a |
| Gemini's G7 | ro.gfx.driver.0 / .1 / ro.gfx.driver_build_time constants | **confirmed at the tag** | as claimed | GE L77–79 | `private static final String PROPERTY_GFX_DRIVER_PRERELEASE = "ro.gfx.driver.1";` | Gemini gave no lines. The text appears at L77–79 of the tag, and at b27fecd, whose blob is identical in this region | [doc] | agrees with D12.49 (the names) |
| Gemini's G8 | AGI docs: apps on beta drivers "must include" the developerdriver.enable meta-data | **confirmed, wording softened**: the page says "include", not "must". Last updated 2026-05-19 UTC ✓ | The meta-data goes in `<application>` when beta GPU drivers are used. The same page separately requires the app to be debuggable *for AGI* | developer.android.com/agi/start (read 5 Dec 2026) | `If you are using beta GPU drivers, include the following metadata in the <application> tag of the Android manifest` | n/a (web) | [doc] | agrees with D12.50, B12.1 |
| Gemini's G9 | Privileged apps and non-updated system apps are excluded (→ system driver) | **confirmed at the tag** | as claimed. The code returns null *before* any setting is read | GE L764–772 | `if (ai.isPrivilegedApp() \|\| (ai.isSystemApp() && !ai.isUpdatedSystemApp())) {` | yes, at L767 (Gemini gave no line) | [doc] | agrees with D12.50 |
| Gemini's G10 | enablePrereleaseDriver = meta-data OR isDebuggable(); isDebuggable = PR_GET_DUMPABLE or ANDROID_DEBUGGABLE | **confirmed, with a correction**: the gate applies in **two** places. One is the per-app opt-in list (L808–813). The other is `updatable_driver_all_apps=2` (L793–795), which Gemini's wording ("only when … opted in") leaves out. An app on `updatable_driver_production_opt_out_apps` never reaches the opt-in (L801–806) | An ordinary installed app with the meta-data set to true, and opted in, passes the gate on a user build. The package must then still pass the checks in G12 | GE L775–777; core/jni/android_os_GraphicsEnvironment.cpp L29–30 (base@99b01a6); GraphicsEnv.cpp L212–226 (Lineage) | `(ai.metaData != null && ai.metaData.getBoolean(METADATA_DEVELOPER_DRIVER_ENABLE))` / `bool appDebuggable = prctl(PR_GET_DUMPABLE, 0, 0, 0, 0) > 0;` | yes, at GE L776–777 | [doc] | adds to D12.50 |
| Gemini's G11 | Order: all_apps, then prod opt-out, then pre-release opt-in, then production (supported?, opt-in/allowlist, denylist) | **confirmed at the tag** | The order is written in the code's own comment (L779–785) and followed by the code (L786–845). Values 0–3. **"Invalid values fallback to default"** (L107). The lists are split on "," and matched as exact names (L359–361, `List.contains`) | GE L106–114, L779–845, L347–366 | `// 3. UPDATABLE_DRIVER_PRERELEASE_OPT_IN_APPS` / `Log.v(TAG, "App opts in for updatable prerelease driver.");` | yes: "App opts in for updatable prerelease driver." is at L812 | [doc] | adds to D12.50, S12.14 |
| Gemini's G12 | Package looked up with MATCH_SYSTEM_ONLY; targetSdk ≥ O; silent fallback when missing or no ABI | **confirmed, with corrections and additions**: (a) a *missing* package is not silent: it logs `Log.w` at L864. The targetSdk and no-ABI cases are silent, as their logs sit under `DEBUG=false` (L67, L872, L880). AOSP calls the no-ABI case "the normal case for the pre-installed empty driver package" (L881). (b) MATCH_SYSTEM_ONLY means the driver package must be a system package (preinstalled or an update to one): a user-installed APK under that name is not found. (c) **Not silent**: a package that has a matching ABI but no meta-data throws `NullPointerException` (L901–903). A malformed `com.android.graphics.driver.build_time` makes `Long.parseLong` throw (L909–913). If the driver namespace builds but holds no Vulkan driver, the loader calls `LOG_ALWAYS_FATAL` (driver.cpp L240–245, Lineage). A namespace that fails to link falls back to the built-in driver (L235–237, L267–273) | as stated | GE L851–916, L918–929; vulkan/libvulkan/driver.cpp L232–273 (Lineage) | `pm.getPackageInfo(driverPackageName,` … `PackageManager.MATCH_SYSTEM_ONLY \| PackageManager.GET_META_DATA);` / `// This is the normal case for the pre-installed empty driver package, don't spam` / `throw new NullPointerException("apk's meta-data cannot be null");` | yes, the quote is at L861–862 | [doc]; the loader part is [doc] (LineageOS lineage-23.0, not the AOSP tag) | adds to D12.58, L12.18 (the "silent fallback" holds only for an empty package) |
| Gemini's G13 | Isolated namespace "updatable gfx driver"; links LLNDK, VNDK-SP and sphal libraries from sphal_libraries.txt; nullptr on failure | **confirmed in Lineage, not at the AOSP tag**. The sphal list comes from the driver package's **assets/sphal_libraries.txt** (GE L93, L931–952), not from the global setting `updatable_driver_sphal_libraries`: GE never reads that setting at this tag, though CoreSettingsObserver passes it on (L122). The search path is `nativeLibraryDir` + `:` + `sourceDir!/lib/<abi>` (GE L889–895) | as stated | GraphicsEnv.cpp L249–288, L290–339 (Lineage); GE L889–899 | `mDriverNamespace = android_create_namespace("updatable gfx driver",` / `ALOGE("Failed to link sphal namespace[%s]", dlerror());` | yes, the quote is at Lineage L283 (Gemini's main-branch lines unchecked) | [doc] (LineageOS lineage-23.0, not the AOSP tag) | adds to D12.58 |
| Gemini's G14 | Global settings: signature-level protection, shared across users, under the device owner, no validation, persisted asynchronously | **confirmed at the tag**. "Persist across reboots" is [inferred]: the code says "asynchronously persisted on mutation" | as claimed | packages/SettingsProvider/…/SettingsProvider.java L170–179 (base@99b01a6). Gemini's commit 97e5130…, blob 973d21c…: the same sentence at L118 | `Global settings are stored under the device owner.` / `instantiation of a SettingsState and asynchronously persisted on mutation.` | yes, at 97e5130 L118 (Gemini gave no lines) | [doc] | adds to S12.14 |
| Gemini's G15 | Shell holds WRITE_SECURE_SETTINGS and DUMP at L52 and L58 | **confirmed, lines corrected**: at the tag they are **L150 and L164**. Gemini's L52/L58 are right only at its old commit cd824ef. SettingsProvider requires WRITE_SECURE_SETTINGS for every global write (L1553–1557) | as claimed | packages/Shell/AndroidManifest.xml L150, L164 (base@99b01a6) | `<uses-permission android:name="android.permission.WRITE_SECURE_SETTINGS" />` | yes at cd824ef L52, not at the tag | [doc] | n/a |
| Gemini's G16 | gpuservice dump: AID_SHELL allowed; --gpustats, --gpudriverinfo; "Stable Game Driver:" / "Pre-release Game Driver:" | **confirmed in Lineage, not at the AOSP tag**. When a property is unset the default printed is `unsupported` | as claimed | services/gpuservice/GpuService.cpp L206–207, L218–221, L288–298 (Lineage) | `StringAppendF(result, "Pre-release Game Driver: %s\n", preReleaseGameDriver);` | the quote appears at Lineage L297; Gemini's L250–260 at AOSP main is unchecked | [doc] (LineageOS lineage-23.0, not the AOSP tag) | adds to O10.3 |
| Gemini's G17 | gpustats prints driverPackageName/VersionName/VersionCode/BuildTime (global) and appPackageName + driverVersionCode (per app) | **confirmed in substance, file corrected**: the strings are written in `libs/graphicsenv/GpuStatsInfo.cpp`, not in GpuStatsTest.cpp (not opened). Global blocks are keyed by driverVersionCode (GpuStats.cpp L142–153). The system driver is recorded as name `system`, version code 0, with build time from ro.gfx.driver_build_time (GE L69–71, L156–163). `--clear` empties the stats (GpuStats.cpp L341–357) | as stated | GpuStatsInfo.cpp L65–68, L129–130, L150–153 (Lineage); GE L156–163 | `StringAppendF(&result, "driverPackageName = %s\n", driverPackageName.c_str());` | not checked at Gemini's commit | [doc] (LineageOS lineage-23.0, not the AOSP tag); GE part [doc] | refines O10.3, M12.13 |
| Gemini's G18 | Android 17 Zygote/gralloc changes; no updatable-driver change | **holds in a stand-in** (5 Dec fact-check: LineageOS `lineage-24.0`, on android-17.0.0_r1, has GE's updatable-driver functions line for line as 99b01a6; the AOSP tag itself unread) | n/a | n/a | n/a | n/a | n/a | n/a |
| Gemini's G19 | XDA SM-F966U dump: ro.gfx.driver.* not visible in the opened text | **unchecked** (xdaforums blocked) | n/a | n/a | n/a | n/a | n/a | D12.49 rests on the same thread |
| Gemini's G20 | BAYTON has no version or size columns (contradicts P1's "16.0.00.0, 0.0 MB") | **unchecked** (bayton.org blocked). P1's version/size remains unconfirmed until someone reads it | n/a | n/a | n/a | n/a | n/a | bears on D12.49 ("empty placeholder") |
| Gemini's G21 | BAYTON lists gpudrivers.canoe.api36, pineapple.api34, kalama.api33 | **unchecked** (blocked) | n/a | n/a | n/a | n/a | n/a | n/a |
| Gemini's G22 | APKMirror: gamedriver.sm8850 16.0.00.0, 13,101 bytes, no ABIs | **unchecked** (apkmirror blocked) | n/a | n/a | n/a | n/a | n/a | n/a |
| Gemini's G23 | GameDriver-Adreno (S20/N20) on Play, last updated 7 Dec 2020 | **unchecked** (Play, 9to5google blocked) | n/a | n/a | n/a | n/a | n/a | D11.33 already holds the 2020 S20/N20 fact |
| Gemini's G24 | Qualcomm's Adreno page offers no phone driver updates | **unchecked** (qualcomm.com blocked) | n/a | n/a | n/a | n/a | n/a | D11.33 |
| Gemini's G25 | godot#124406: SM8550 gamedriver and gpudrivers.kalama.api33 are stubs | **unchecked** (GitHub 403) | Note: AOSP itself expects "the pre-installed empty driver package" (GE L881). That is consistent, but it is not evidence about any one phone | n/a | n/a | n/a | n/a | n/a |
| Gemini's G26 | StevenMXZ releases: 891.17, 891.14, 891.11, 891.7 (A8xx), 886.6 (A7xx) | **unchecked** (GitHub API 403) | n/a | n/a | n/a | n/a | n/a | D3.20 / L3.22 use 891.14 / 891.17 |
| Gemini's G27 | 512.842.6 build string has epoch 1756381958 = 28 Aug 2025 | **unchecked** (issue blocked). Only the arithmetic is checked: `date -u -d @1756381958` = Thu Aug 28 11:52:38 UTC 2025 | n/a | n/a | n/a | n/a | n/a | n/a |
| G28–G30 | termux 842.8 JSON 1.4.318; orbis Fold 7 0800.64.8 / 0603ba43d2; Issue-Reports 512.891.7 = Vulkan 1.4.351 | **unchecked** (GitHub 403) | n/a | n/a | n/a | n/a | n/a | n/a |
| Gemini's G31 | No source ties sun.api35 to a driver build | **unchecked** (a "none found" claim, made on blocked sources) | n/a | n/a | n/a | n/a | n/a | consistent with O10.3 being open |
| Gemini's G32 | FauxVkDB has S25 rows, no Fold 7 | **unchecked** (blocked) | n/a | n/a | n/a | n/a | n/a | n/a |
| Gemini's G33 | No public report of an 8 Elite phone loading through ro.gfx.driver.* | **unchecked** (blocked) | n/a | n/a | n/a | n/a | n/a | n/a |
| Gemini's G34 | No store licence terms for either package | **unchecked** (blocked) | n/a | n/a | n/a | n/a | n/a | n/a |

### What the source adds that Gemini missed or got wrong

1. **The Settings menu already shows whether a package holds a driver** (packages_apps_settings @ 0fb38ed, `src/com/android/settings/development/graphicsdriver/GraphicsDriverEnableForAllAppsPreferenceController.java` L174–200 and L202–218):
   - The per-app list (called with `withSystem=true`, GraphicsDriverAppPreferenceController.java L96–97) offers "Developer Driver" (the pre-release package) or "Game Driver" (the production package) only if `hasDriverPackage` passes. That check uses the same MATCH_SYSTEM_ONLY, targetSdk ≥ O and ABI tests as the platform.
   - AOSP's labels are "Default", "Developer Driver", "Game Driver" and "System Graphics Driver" (res/values/strings.xml L12277–12283).
   - D12.51 says Samsung's menu shows "only Default and the system driver". If Samsung kept the AOSP logic, that would mean neither package passed the ABI test on those phones [inferred]. Samsung's Settings app is not in AOSP, so this is unproven for the Fold 7.
   - The app list shows only apps without FLAG_SYSTEM (GraphicsDriverAppPreferenceController.java L216–219).
2. **`dumpsys package` does not print meta-data.** The package dump (`services/core/java/com/android/server/pm/Settings.java` L5145–5195, base@99b01a6) prints `codePath=`, `legacyNativeLibraryDir=`, `extractNativeLibs=`, `primaryCpuAbi=`, `secondaryCpuAbi=`, `versionCode=… minSdk=… targetSdk=…`, `versionName=`, `flags=[ … ]` and `privateFlags=[ … ]`. No line prints `metaData`. So Gemini's checks 4 and 7 cannot show `com.android.graphics.driver.build_time` or `developerdriver.enable` that way. Flag names come from L4989–5023: `SYSTEM`, `DEBUGGABLE`, `UPDATED_SYSTEM_APP`, `PRIVILEGED`.
3. **Logcat shows the decision lines unless a `log.tag` property filters them** (corrected at the fact-check of 5 Dec: liblog writes `Log.v` when no property is set, `__android_log_is_loggable` returning prio ≥ VERBOSE; whether Samsung sets `log.tag` or `persist.log.tag` is unread). Every decision line in GE is `Log.v`. Only `updatable driver package '<pkg>' not installed` (L864) and `com.android.graphics.driver.build_time is not set` (L907) are `Log.w`.
4. **Settings reach an app only at its process start.** They travel in the `coreSettings` bundle (CoreSettingsObserver.java L109–122). So an opt-in applies at the app's next process start [inferred from the bundle path].

## Corrected read-only phone checks (none changes anything; no root)

1. `adb shell getprop ro.gfx.driver.0; adb shell getprop ro.gfx.driver.1; adb shell getprop ro.gfx.driver_build_time`
   - [doc] GE L77–79.
   - Expected: the two package names. A blank `ro.gfx.driver.1` means no pre-release slot: stop there (GE L756–761).
   - `ro.gfx.driver_build_time` is the system driver's build time recorded in gpustats (GE L160). Blank means 0.
2. `adb shell dumpsys gpu --gpudriverinfo`
   - [doc] (Lineage) GpuService.cpp L206, L220, L288–298.
   - Prints `Stable Game Driver: <ro.gfx.driver.0>` and `Pre-release Game Driver: <ro.gfx.driver.1>`, or `unsupported` when unset.
   - `Permission Denial: can't dump gpu…` would mean the caller is not the shell (L206–207).
3. `adb shell pm list packages -f | grep -i -e gamedriver -e gpudrivers`
   - [inferred]. Expected lines: `package:<apk path>=<name>`.
   - Empty means not installed: chooseDriver logs `Log.w` and falls back to the system driver (GE L860–866).
4. **Decisive:** `adb shell dumpsys package com.qualcomm.qti.gpudrivers.sun.api35 | grep -E 'codePath=|legacyNativeLibraryDir=|extractNativeLibs=|primaryCpuAbi=|secondaryCpuAbi=|versionCode=|versionName=|flags=|privateFlags='`
   - [doc] pm/Settings.java L5145–5195; the test itself is GE L918–929.
   - `primaryCpuAbi=null` and `secondaryCpuAbi=null`: the package can never be used (a placeholder in the platform's own terms, GE L881).
   - `primaryCpuAbi=arm64-v8a` and `targetSdk=` ≥ 26: a candidate.
   - `flags=` should include `SYSTEM`, which MATCH_SYSTEM_ONLY needs.
   - Repeat for `com.samsung.gamedriver.sm8750`.
5. **Look at the menu without choosing anything.** Developer options › Graphics Driver Preferences › any app, then Back.
   - [doc] for AOSP (point 1 above); [inferred] for Samsung's menu.
   - A "Developer Driver" entry would mean the pre-release package passed the ABI test.
   - Do not tap an entry: tapping writes a setting.
6. `adb shell 'for k in updatable_driver_all_apps updatable_driver_prerelease_opt_in_apps updatable_driver_production_opt_in_apps updatable_driver_production_opt_out_apps updatable_driver_production_allowlist updatable_driver_production_denylist updatable_driver_production_denylists updatable_driver_sphal_libraries; do echo "$k=$(settings get global $k)"; done'`
   - [doc] for the names (Settings.java L17045–17119). [inferred] that an unset key prints `null`.
   - Record these before any opt-in, so an undo can restore them.
7. `adb shell dumpsys package <app> | grep -E 'flags=|privateFlags='` for GameNative, Banana Native and Dolphin.
   - [doc] (same dump lines as check 4).
   - `DEBUGGABLE` means the app passes the gate without meta-data.
   - `PRIVILEGED`, or `SYSTEM` without `UPDATED_SYSTEM_APP`, means the app is excluded (GE L767).
   - The meta-data is not shown here: read it from the app's own source or manifest.
8. `adb shell dumpsys gpu --gpustats`, **never with `--clear`** (it empties the stats: GpuStats.cpp L341–357, Lineage).
   - [doc] (Lineage) GpuStatsInfo.cpp L65–77, L129–153; GE L156–163.
   - On the system driver: a global block with `driverPackageName = system`, `driverVersionCode = 0`, and app blocks with `appPackageName = <pkg>`, `driverVersionCode = 0`.
   - A package driver gets a second global block, `driverPackageName = <pkg>`, with that package's versionCode. The app's block then carries the same non-zero `driverVersionCode` (GE L912–913).
9. `adb shell logcat -d -s GraphicsEnvironment`, after starting the app.
   - [doc] GE L864, L907.
   - Shows only the two `Log.w` lines, if they fire. The decision lines are `Log.v`; they show unless a `log.tag` property filters them (corrected 5 Dec).
10. On-phone file listing (Gemini's check 5): `adb shell ls -l <legacyNativeLibraryDir from check 4>` and `unzip -l <codePath>/*.apk`.
    - [lead]: SELinux may deny it, and whether toybox has `unzip` is unverified. Check 4 answers the same question through the platform.

### Changes state (not for the read-only list)

- `adb shell setprop log.tag.GraphicsEnvironment VERBOSE`: shows the `Log.v` decision lines until reboot [inferred].
- `adb shell settings put global updatable_driver_prerelease_opt_in_apps <pkg>`, then `adb shell am force-stop <pkg>`.
  - Affects only the named package. Exact-name match: GE L359–361, L809–811.
  - Privileged and non-updated system apps are never affected (GE L767).
- **Undo:** `adb shell settings delete global updatable_driver_prerelease_opt_in_apps`, or `put` the old value back if check 6 showed one.
- **Never set `updatable_driver_all_apps` to 1 or 2.** It reaches every non-privileged, non-system app, or every gated one for 2 (GE L790–795). Undo is `settings delete global updatable_driver_all_apps`; invalid values fall back to the default (GE L107).
- What can go wrong is confined to the opted-in app's process: `NullPointerException` (GE L902) or `LOG_ALWAYS_FATAL` (driver.cpp L241–244, Lineage).

## Staged lines

Moved to [../README.md](../README.md), the only copy, so each ID is defined once.
