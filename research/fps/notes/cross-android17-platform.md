# Android 17 / One UI 9 on the Galaxy Z Fold 7 (SM-F966U1): platform facts the 30 fps plan depends on

Angle: Android 17 / One UI 9 on the Fold 7: platform changes and updates that help or break the two stacks (Banana Native for Ocarina, GameNative for GTA V).
Researched 2 December 2026. Every statement comes from a page opened in this session or a file in the repository. Nothing is from memory.
No measurement on a Galaxy Z Fold 7 was found for any point in this angle.

## Summary

1. Firmware: the newest SM-F966U1 build is still F966U1UESECZK2 (built 7 Nov 2026, November patch, bootloader binary 14). No December 2026 build or December Samsung bulletin existed on 2 Dec 2026.
2. The line so far: CZIH (One UI 9.0 / Android 17, built 20 Sep) -> CZJ1 (October patch) -> CZJB ("performance improvements", carrier release 5 Nov) -> CZK2 (November patch). The bootloader binary went 12 -> 13 -> 14, so each step is one-way.
3. One UI 9.0 on the Fold 7 is built on the June 2026 Android 17 base (carrier build string `CP2A.260605.016`), not on a quarterly release (QPR).
4. The libadrenotools crash (SIGILL in `libdl.so`) is not an "Android 17" problem as such. Google said on 9 Nov 2026 it is "not reproducible on Android 17 public builds yet"; GameNative reproduced it on Android 17 QPR3 Beta 4. A Samsung S23+ owner on Android 17 reported custom drivers working in PPSSPP before that app was patched (inferred from the report's wording). The risk for the Fold 7 starts with a later Samsung base (One UI 9.5, Q1-Q2 2027, or after), not with today's firmware.
5. GameNative PR #2520 (merged 27 Nov) is not in a stable release: v1.4.1 (25 Nov) is still the newest stable. *Corrected later on 2 Dec ([turnip-adreno830](../../turnip-adreno830/README.md)):* **v1.4.2-prerelease**, built 3 Dec 2026 from `f674209` (the 2 Dec run on `645da3f` was cancelled; corrected 5 Dec 2026), contains merge `7a79381` (#2520). Banana Native loads libadrenotools only when a custom driver is named, so its system-driver path (the faster one for Ocarina) never touches the affected code.
6. New and decisive for memory: Android 17 has a per-app Memory Limiter, 8,192 MiB on the 12 GB tier and 10,240 MiB on the 16 GB tier, throttling from 90 %. Whether One UI 9 enforces it on the Fold 7 was not found; `adb shell am memory-limiter status` answers it.
7. Confirmed unchanged in Android 17 source: apps targeting SDK 26-28 may still execute files from their data directory (GameNative's model); the phantom-process default is still 32; the install floor is still target SDK 24.
8. Android 17 adds no new thermal, performance-hint, game-mode or sustained-performance API. The one measured ADPF result on an Android 17 phone (Adreno 840) left the GPU at about 380 MHz; a vendor-specific clock floor was needed.
9. Samsung specifics: the One UI 9 changelog has one gaming line (resolution and screenshot format in the Game Booster panel). Auto Blocker blocks sideloaded installs and updates and "commands by USB cable", so runner updates need it off and adb over USB may not work while it is on (the second point is inferred, not tested). One UI 9 can block execution of apps it classes as high-risk.
10. Developer verification does not gate sideloading in the United States in 2026; adb installs stay exempt; global enforcement is announced for 2027.
11. Not found: any Fold 7 or Snapdragon 8 Elite report of gaming, heat or GPU-driver change after One UI 9; the GPU driver version One UI 9 ships; any Samsung statement on GOS changes.

## Firmware timeline (SM-F966U1 and its carrier twin SM-F966U)

| Unlocked build (samdb) | Build date | Type (samdb) | Bootloader binary | Android | Carrier twin (Verizon) | Carrier release | Patch level | Carrier note |
|---|---|---|---|---|---|---|---|---|
| F966U1UESCBZH3 | 2026-08-14 | Security | 12 | 16 | not listed | n/a | n/a | n/a |
| F966U1UEUCCZIH | 2026-09-20 (LLA, PCT: 09-24) | Feature (One UI 9.0) | 12 | 17 | CZIH (US carrier rollout from 2 Oct, SammyGuru) | 2026-10-02 | not stated | One UI 9 |
| F966U1UESDCZJ1 | 2026-10-08 (LLA, PCT: 10-10) | Security | 13 | 17 | CP2A.260605.016.F966USQSDCZJ1 | 2026-10-22 | October 2026 | "most up to date Android security patches" |
| F966U1UEUDCZJB | 2026-10-20 | Feature | 13 | 17 | CP2A.260605.016.F966USQUDCZJB | 2026-11-05 | October 2026 | "performance improvements" |
| F966U1UESECZK2 | 2026-11-07 | Security | 14 | 17 | CP2A.260605.016.F966USQSECZK2 | 2026-11-17 | November 2026 | security patches |
| (none) | n/a | n/a | n/a | n/a | n/a | n/a | December 2026 | no build, no SMR-DEC-2026 bulletin on 2 Dec 2026 |

Notes: samdb dates are build dates, 10-16 days ahead of the carrier release dates on Verizon's page. The date letter in the suffix ran I, J, K for September, October, November, so a December build would be expected to carry L (inferred from the three dated builds, not from a source).

## Claims

Grades: measured-fold7, measured-fold7-other, measured-same-soc, measured-other-device, read-in-source-or-docs, vendor-statement, community-report, inferred, unverified-lead.
BN = Banana Native, home `https://git.eden-emu.dev/Wick3dPhant0m/BananaNative` (the home the project names; `github.com/Raphix91/BananaNative` and `git.eden-emu.dev/inazuma2k8/BananaNative` are look-alikes and were not used).

| id | statement | value | grade | source | source date | device and conditions |
|---|---|---|---|---|---|---|
| android17-platform-01 | SM-F966U1 builds since August: UESCBZH3 (Android 16) -> UEUCCZIH (Android 17, One UI 9.0) -> UESDCZJ1 -> UEUDCZJB -> UESECZK2. The index holds 82 builds across 21 regions; 81 are Android 17. | 5 builds; dates 2026-08-14, 09-20, 10-08, 10-20, 11-07 | read-in-source-or-docs | https://samdb.org/model/SM-F966U1 | read 2026-12-02 | third-party firmware index; dates are build dates; suffixes confirmed by the carrier page in claim 03 |
| android17-platform-02 | The newest SM-F966U1 build on 2 Dec 2026 is F966U1UESECZK2 (November 2026 patch). No December build is listed, Samsung's bulletin page tops out at SMR-NOV-2026, and SammyFans (29 Nov) expected December details "by the end of the week". | latest = CZK2, 2026-11-07; December build: none | read-in-source-or-docs | https://samdb.org/model/SM-F966U1 ; https://security.samsungmobile.com/securityUpdate.smsb ; https://www.sammyfans.com/2026/11/29/samsung-galaxy-s26-gets-a-new-november-stability-update/ | read 2026-12-02; article 2026-11-29 | all 21 regions on CZK2 |
| android17-platform-03 | Carrier twin (SM-F966U, Verizon): System Update 17 on 22 Oct 2026 (CZJ1, October patch), System Update 18 on 5 Nov 2026 (CZJB, October patch, "performance improvements"), System Update 19 on 17 Nov 2026 (CZK2, November patch). | 3 updates; CZJB = performance update | vendor-statement | https://www.verizon.com/support/samsung-galaxy-z-fold7-update/ | 2026-10-22 to 2026-11-17 | carrier model; same suffixes as the unlocked builds; no detail on what "performance" covers |
| android17-platform-04 | One UI 9.0 for the Fold 7 is built on the Android 17 June base: the carrier version string is `CP2A.260605.016.F966USQ...` for CZJ1, CZJB and CZK2. It is not a QPR base. | AOSP build ID CP2A.260605.016 | vendor-statement (carrier string); inferred for the U1 | https://www.verizon.com/support/samsung-galaxy-z-fold7-update/ | 2026-11-17 | confirm on the phone with `adb shell getprop ro.build.id` |
| android17-platform-05 | The bootloader binary rose from 12 (Aug, Sep) to 13 (Oct) to 14 (Nov). A phone on binary 14 cannot be flashed back to a lower binary. | binary 14 since Nov 2026 | read-in-source-or-docs | https://samdb.org/model/SM-F966U1 | read 2026-12-02 | third-party firmware index |
| android17-platform-06 | Stable One UI 9.0 reached the Fold 7 in Korea on 29 Sep 2026 (F966NKSUCCZIH), US units from 2 Oct (carrier-locked first), other regions from 6 Oct (F966BXXUCCZIH, 540.83 MB). The exact OTA date for the unlocked US model was not found. *Corrected (report 13, 2 Dec 2026): Samsung's Korean update page dates F966NKSUCCZIH 28 Sep 2026 (29 Sep is the press date), and Samsung's SM-F966U1 page dates the unlocked US build F966U1UEUCCZIH 6 Oct 2026.* | Korea 29 Sep; US 2 Oct; global 6 Oct | community-report (trade press) | https://www.droid-life.com/2026/09/29/galaxy-z-fold-7-one-ui-9-updates-they-started/ ; https://sammyguru.com/galaxy-z-fold-7-flip-7-one-ui-9-stable-update-usa/ ; https://www.sammobile.com/news/galaxy-z-fold-7-z-flip-7-stable-one-ui-9-0-update-goes-global/ | 2026-09-29, 2026-10-02, 2026-10-06 | n/a |
| android17-platform-07 | Samsung's One UI 9 beta changelog (Galaxy S26) has one gaming item: "More settings in Game Booster panel" (screen resolution, screenshot format "and more" from the panel). The Fold 7 release notes, as translated by Droid Life, list no gaming, GPU driver, Vulkan, heat or performance item at all. | 1 gaming line (S26 beta); 0 in the Fold 7 notes | vendor-statement (changelog quoted by press) | https://9to5google.com/2026/05/13/samsung-one-ui-9-android-17-changelog/ ; https://www.droid-life.com/2026/09/29/galaxy-z-fold-7-one-ui-9-updates-they-started/ | 2026-05-13 ; 2026-09-29 | beta changelog (S26) and the Fold 7 Korean notes in translation |
| android17-platform-08 | Good Lock's Game Booster+ 2.0.00.33 added One UI 9 support and removed "Game controller key remapping (Gamepad Key Reset)". Before it the module "wouldn't even launch" on One UI 9. | version 2.0.00.33 | community-report (trade press) | https://sammyguru.com/game-booster-plus-one-ui-9-update-removes-key-feature/ | 2026-08-15 | One UI 9 beta devices |
| android17-platform-09 | One UI 9.5 is "Samsung's second One UI version based on Android 17". Beta 1 opened on 18 Nov 2026 for the Galaxy S26 series only (US included). Stable is expected with the Galaxy S27 in Q1 2027, older devices Q1-Q2 2027. The Fold 7 is on the eligible list; more devices "could" join the beta by the end of 2026 or early 2027. | beta 18 Nov 2026; stable Q1-Q2 2027 | community-report (trade press) | https://www.sammobile.com/news/samsung-one-ui-9-5-everything-to-know/ ; https://www.sammyfans.com/2026/11/29/samsung-galaxy-s26-gets-a-new-november-stability-update/ | modified 2026-11-20 ; 2026-11-29 | the Android base (QPR level) of One UI 9.5 is not stated |
| android17-platform-10 | Battery drain after One UI 9.0 is reported on several Galaxy phones (S24 Ultra and S25 Ultra are named). A Samsung moderator reportedly said the fix comes with One UI 9.5; the article notes that Samsung itself has not confirmed the problem. No One UI 9 heat or game-performance report for a Fold 7 or another Snapdragon 8 Elite phone was found. | fix "in One UI 9.5" (secondhand) | community-report | https://samsungmagazine.eu/en/2026/11/25/one-ui-9-battery-drain/ | 2026-11-25 | secondhand, via a leaker's post of 24 Nov |
| android17-platform-11 | Android 17's Memory Limiter caps each app (its package UID cgroup, all processes together) by RAM tier. 16 GB tier (MemTotal 14,336-18,432 MiB): `memory.max` 10,240 MiB visible, 5,120 MiB not visible, swap 5,120 MiB per process. 12 GB tier (9,216-14,336 MiB): 8,192 / 4,096 / 4,096 MiB. `memory.high` (throttle and reclaim) defaults to 90 %: 9,216 and 7,373 MiB. Limits apply to every app with UID >= 10000; production builds must not ship per-app exemptions. | 10,240 MiB (16 GB) ; 8,192 MiB (12 GB) | read-in-source-or-docs | https://source.android.com/docs/core/perf/memory-limiter | undated; read 2026-12-02 | AOSP default config `/system/etc/memory-limiter-config.xml`; needs cgroup v2 memory controller |
| android17-platform-12 | Google: "the system will enforce strict app memory limits based on a device's total RAM, abruptly terminating offending processes". A limited app exits with `REASON_OTHER` and a description containing "MemoryLimiter:AnonSwap". | n/a | vendor-statement | https://android-developers.googleblog.com/2026/06/Android-17.html ; https://developer.android.com/about/versions/17/behavior-changes-all | June 2026 ; read 2026-12-02 | applies to all apps whatever their target SDK |
| android17-platform-13 | adb (no root) can read and lift the limiter: `am memory-limiter status`, `status version` (prints 2 when enabled, 0 when disabled), `ignore <uid>\|all\|none`, `manual <pid> <limit>\|max\|none`. The commands "have no effect on a device which does not impose memory limits". | 3 subcommands | read-in-source-or-docs | https://developer.android.com/about/versions/17/behavior-changes-all ; https://source.android.com/docs/core/perf/memory-limiter | read 2026-12-02 | documented for testing; persistence across reboot not stated; not verified on One UI 9 |
| android17-platform-14 | Banana Native's repository has no reference to the limiter: code search for "MemoryLimiter" and for "memory-limiter" returns no results. | 0 results | read-in-source-or-docs | https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/search?q=MemoryLimiter&mode=exact | read 2026-12-02 | `android` branch |
| android17-platform-15 | Google's App Compat team told PPSSPP that the liblinkernsbypass crash (SIGILL, ILL_ILLOPC at `libdl.so+0x1058`, every launch) happens on "Upcoming Android 17 builds" on Pixel devices and that "The issue is not reproducible on Android 17 public builds yet." | not on public builds as of 9 Nov 2026 | vendor-statement (e-mail quoted in the issue) | https://github.com/bylaws/libadrenotools/issues/26 ; https://github.com/bylaws/liblinkernsbypass/issues/5 | 2026-11-09 | PPSSPP v1.20.4, Pixel, internal Android 17 builds |
| android17-platform-16 | GameNative reproduced the crash on `mustang:17/DP11.261030.003`. Google's release notes list that build as Android 17 QPR3 Beta 4 (12 Nov 2026). QPR3 betas ran from Beta 1 (2 Oct, DP11.260918.005/.006) to Beta 5 (1 Dec, DP11.261109.008). | QPR3 Beta 4 | read-in-source-or-docs | https://github.com/utkarshdalal/GameNative/pull/2520 ; https://developer.android.com/about/versions/17/qpr3/release-notes | 2026-11-27 ; 2026-12-01 | Pixel 10 Pro XL |
| android17-platform-17 | PR #2520 attributes the fault to the call target lying on a different 4 KB page from `dlopen` on that build while a wrong-address `mprotect` left BTI on; it does not say Android 17 guards more libraries. The fix resolves linker symbols on first use in `libextras.so`, `libhook_impl.so`, `libvulkan_renderer.so` and in five repacked wrapper archives (`wrapper-*-20261127.tzst`). Merged 27 Nov 2026; v1.4.1 (25 Nov) is still the newest release on 2 Dec. `libvortekrenderer.so` keeps the old constructor. | merged 2026-11-27; unreleased | read-in-source-or-docs | https://github.com/utkarshdalal/GameNative/pull/2520 ; https://github.com/utkarshdalal/GameNative/releases.atom | 2026-11-27 ; feed read 2026-12-02 | "Android 17 is not tested. No test device here runs it." |
| android17-platform-18 | The patched libraries cost no frames in the PR's own check: Terraria reached its main menu at about 13 fps on the test build, "the same as one run on the original APK"; the five wrapper variants gave 12.5-13 fps; "Turnip Gen8 V30" loaded in 5 game processes with no hook failure. | about 13 fps both; 12.5-13 fps across variants | measured-same-soc | https://github.com/utkarshdalal/GameNative/pull/2520 | 2026-11-27 | AYN Odin 3, Adreno 830, Android 15; one run each; a menu, not gameplay |
| android17-platform-19 | Upstream is not fixed: liblinkernsbypass PR #6 is open, libadrenotools PR #27 is a draft, issue #26 is open (all 9 Nov). PPSSPP merged its own fix on 9 Nov (v1.21 milestone), hid custom drivers on API 37+, and allowed them again on 16 Nov. DroidDeck's fix "so Android 17 Pixels can start a session" is a draft (#3328, 27 Nov). | 0 upstream merges | read-in-source-or-docs | https://github.com/bylaws/liblinkernsbypass/pull/6 ; https://github.com/bylaws/libadrenotools/pull/27 ; https://github.com/hrydgard/ppsspp/pull/23017 ; https://github.com/hrydgard/ppsspp/pull/23079 | 2026-11-09 to 2026-11-27 | n/a |
| android17-platform-20 | A Samsung phone on Android 17 loads custom drivers through libadrenotools: "Samsung S23+, Android 17. The custom drivers worked. There were no failures." PPSSPP restored the driver manager on that evidence. | works | community-report | https://github.com/hrydgard/ppsspp/issues/23022 ; https://github.com/hrydgard/ppsspp/pull/23079 | 2026-11-10 ; 2026-11-16 | Galaxy S23+, Android 17, PPSSPP; driver and app build not stated; the report says the option was "hidden in the latest pre-builds", so the working runs predate PPSSPP's fix (inferred) |
| android17-platform-21 | Banana Native builds libadrenotools and liblinkernsbypass (Eden's `8ba23b42d7`, linkernsbypass `aa3975893d`, still constructor-based) into `libnxadreno.so`, which the host opens "only when `DM_VK_DRIVER` names a driver"; "the system driver path loads none of this code". | system path: 0 exposure | read-in-source-or-docs | https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/search?q=linkernsbypass&mode=exact (android/host/CMakeLists.txt, dm/gfx/vk_android/vka_driver.c, dm/third_party/libadrenotools/README.md) | read 2026-12-02 | `android` branch |
| android17-platform-22 | Banana Native targets SDK 35 (`android/app/build.gradle`). GameNative's SDK 28 target is the earlier reports' finding (report 11, D9a). Android 17's target-37 rules do not apply to either. | targetSdk 35 ; 28 | read-in-source-or-docs | https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/search?q=targetSdk&mode=exact ; research/11-claude-fact-check-of-gemini-f7rk-unified.md | read 2026-12-02 | n/a |
| android17-platform-23 | Banana Native is developed and checked on Android 17 phones: Honor PNM-N49 (Adreno 840, 16 GB, 4K pages, 39-bit address space), Xiaomi 15 (Snapdragon 8 Elite / Adreno 830, 12 GB; system driver and Turnip Gen8 V39), Galaxy S24+ (Exynos 2400), Motorola signature (Adreno 829), POCO F7 (Adreno 825). No Android 17 platform breakage appears in the issue and pull-request titles an "Android 17" search returns. | 5 Android 17 devices named | read-in-source-or-docs | https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/search?q=Android+17&mode=exact (android/README.md, android/PORTING.md, dm/games/0400486024DEC000/README.md, docs/reference/memory.md) | read 2026-12-02 | none is a Fold 7 |
| android17-platform-24 | Android 17's SELinux policy still lets apps that target SDK 26-28 execute files in their data directory: `allow untrusted_app_27 app_data_file:file execute_no_trans;` is in the `android17-release` branch. | rule present | read-in-source-or-docs | https://android.googlesource.com/platform/system/sepolicy/+/refs/heads/android17-release/private/untrusted_app_27.te | read 2026-12-02 | AOSP; Samsung's own policy not read |
| android17-platform-25 | Android 17 kept the install floor at target SDK 24 ("unchanged" from Android 15 and 16). `adb install --bypass-low-target-sdk-block` skips the check. | minimum targetSdk 24 | community-report (specialist reference page) | https://bayton.org/android/android-minimum-targetsdk-matrix/ | read 2026-12-02 | third-party matrix with test APKs |
| android17-platform-26 | The phantom-process default is unchanged in Android 17 source: `DEFAULT_MAX_PHANTOM_PROCESSES = 32`, key `max_phantom_processes` in the `activity_manager` DeviceConfig namespace. | 32 | read-in-source-or-docs | https://android.googlesource.com/platform/frameworks/base/+/refs/heads/android17-release/services/core/java/com/android/server/am/ActivityManagerConstants.java | read 2026-12-02 | AOSP; Samsung may override |
| android17-platform-27 | Android 17 changes that bind only apps targeting SDK 37: "Safer Native DCL" (native files loaded with `System.load()` must be read-only, else `UnsatisfiedLinkError`), `ACCESS_LOCAL_NETWORK`, lock-free `MessageQueue`, unmodifiable `static final` fields, no large-screen orientation opt-out (games exempt). | 0 apply at targetSdk 28 or 35 | read-in-source-or-docs | https://developer.android.com/about/versions/17/behavior-changes-17 | read 2026-12-02 | n/a |
| android17-platform-28 | Android 17's feature list has no new thermal, performance-hint, game-mode or sustained-performance API. Its performance items are app memory limits, generational garbage collection, the lock-free MessageQueue (target 37) and new ProfilingManager triggers. The ADPF guide lists Thermal API, Game Mode and Game State API, Fixed Performance Mode and Power Efficiency Mode (Android 15). | 0 new APIs | read-in-source-or-docs | https://developer.android.com/about/versions/17/features ; https://android-developers.googleblog.com/2026/06/Android-17.html ; https://developer.android.com/games/optimize/adpf | read 2026-12-02 | n/a |
| android17-platform-29 | On an Android 17 phone the ADPF session alone did not hold the GPU clock: with the ADPF floor the GPU sat at 282-646 MHz (mean 380), 26-40 ms GPU a frame, 20-30 fps; with a KGSL power constraint it read 1,200 MHz, 10-12 ms, 30 fps. Battery 36 -> 39 C over the run, thermal status 1 -> 3. | 380 MHz mean vs 1,200 MHz | measured-other-device | https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/search?q=APerformanceHint&mode=exact (docs/reference/frame-rate.md) | 2026-11-05 | Honor PNM-N49, Adreno 840, Android 17, Turnip v32, Donkey Kong Bananza; not Adreno 830, not Samsung |
| android17-platform-30 | Banana Native uses ADPF hint sessions (from API 36 as a graphics-pipeline session) and logs which features the platform has (`ADPF features: ...`, including "auto GPU"). On that test phone the GPU clock files were "closed to apps and to adb's shell". | n/a | read-in-source-or-docs | https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/search?q=APerformanceHint&mode=exact (dm/gfx/vk_android/vka_perf.c, docs/reference/frame-rate.md) | read 2026-12-02 | Honor PNM-N49; Fold 7 not checked |
| android17-platform-31 | Game Mode interventions (Android 13+) can be set over adb: `device_config put game_overlay <PACKAGE_NAME> mode=2,downscaleFactor=0.9:mode=3,downscaleFactor=0.5` and `cmd game mode [standard\|performance\|battery] <PACKAGE_NAME>`; the app must be restarted. "Enabling resize can result in a reduction of up to 30% of GPU and 10% of overall system power usage." | up to 30 % GPU (Google's figure) | read-in-source-or-docs | https://developer.android.com/games/optimize/adpf/gamemode/gamemode-interventions | read 2026-12-02 | generic Android; not verified on One UI 9 or with either runner |
| android17-platform-32 | Developer verification: enforcement began 30 Sep 2026 only for installs from participating stores in Brazil, Indonesia, Singapore and Thailand; global expansion "in 2027". Direct sideloads are not covered yet. adb installs are exempt. The "advanced flow" for unverified apps is a one-time setup with a one-day wait. It applies to certified devices on Android 8+ through Google Play services. | US: not before 2027 | vendor-statement | https://developer.android.com/developer-verification ; https://developer.android.com/developer-verification/guides/faq | FAQ entries dated 2025-09-03 to 2026-11-30 | n/a |
| android17-platform-33 | Samsung Auto Blocker blocks installs from sources other than Galaxy Store and Play Store, blocks updates of sideloaded apps while it is on, and "Blocks commands by USB cable". Samsung says it is on by default "for Galaxy devices released with One UI 6.1.1"; the page does not name later devices. Path: Settings > Security and privacy > Auto Blocker. Whether the USB block stops adb on One UI 9 was not tested by any source. | n/a | vendor-statement | https://www.samsung.com/sg/support/mobile-devices/protect-your-galaxy-device-with-the-new-auto-blocker-feature/ | 2026-07-22 | "Menu names ... may vary depending on the model and software version" |
| android17-platform-34 | One UI 9 "warns users, blocks execution and installation, and recommends deletion" when it detects "new high-risk apps", through security policy updates. The beta added "Manage unknown apps" under Settings > Security and privacy > More security settings. | n/a | vendor-statement (press release quoted by press) | https://www.androidauthority.com/samsung-one-ui-9-manage-unknown-apps-3666922/ ; https://www.droid-life.com/2026/09/29/galaxy-z-fold-7-one-ui-9-updates-they-started/ | 2026-05-14 ; 2026-09-29 | no report found of a runner being blocked |
| android17-platform-35 | Android 17's Advanced Protection Mode, when the user turns it on, blocks installation from unknown sources and restricts USB data signalling. | opt-in | read-in-source-or-docs | https://developer.android.com/about/versions/17/features | read 2026-12-02 | n/a |
| android17-platform-36 | Turnip release notes carry a Samsung workaround that predates One UI 9: "For users with the ONE UI bug, use the following environmental variable: `FD_DEV_FEATURES = enable_tp_ubwc_flag_hint=1`". The same notes call the a8xx build "very beta and hacky". | 1 environment variable | read-in-source-or-docs (third-party driver notes) | https://github.com/K11MCH1/AdrenoToolsDrivers/releases | v26.0.0 R4-R8, 22 Nov to 8 Jan (year not shown; Mesa 26.0.0-devel, so before One UI 9, inferred; *3 Dec 2026, [adreno-830](../../adreno-830/README.md):* rc04 2025-11-22 to rc08 2026-01-08 by the release feed, not re-checked) | status on One UI 9 unknown |
| android17-platform-37 | GameNative's own compatibility page lists "Samsung Galaxy Z Fold7 · Adreno 830 · 84% of 1,250 games" rated Great or Works. It is not split by Android version or date. | 84 % of 1,250 games | community-report (aggregated user ratings published by the project) | https://gamenative.app/will-it-run/ | read 2026-12-02 | all firmware versions pooled |
| android17-platform-38 | Android 17 OEM launch failures in GameNative were on ColorOS 17 (OPPO, realme), handled by forcing libredirect off (#2293, 31 Oct). On 29 Nov that behaviour became the default for every device ("Remove the 'Disable libredirect' setting", #2532, unreleased). No One UI 9 launch failure appears in the issue or pull-request titles that match "Android 17". | 7 matches, 0 for Samsung | read-in-source-or-docs | https://github.com/utkarshdalal/GameNative/issues?q=%22Android+17%22 ; https://github.com/utkarshdalal/GameNative/pull/2289 ; https://github.com/utkarshdalal/GameNative/commits/master.atom | 2026-10-30 to 2026-12-01 | n/a |
| android17-platform-39 | Android 17 QPR cadence: QPR1 on 15 Sep 2026, QPR2 stable on 10 Nov 2026, QPR3 stable expected March 2027; one outlet expects QPR2 to reach Samsung with the Galaxy S27. | n/a | unverified-lead | search summaries of https://gadgets.beebom.com/news/android-17-qpr2-stable-update-pixel-phones-features and https://droid-developers.com/android-17-qpr2/ | November 2026 | pages not opened |
| android17-platform-40 | Inference: the unpatched libadrenotools constructor (GameNative up to v1.4.1 at app start and in every game process; Banana Native's custom-driver path; DroidDeck) will fault on the Fold 7 only after Samsung ships firmware built on a bionic with the QPR3-era `libdl.so` layout. Today's CP2A base is not such a build. The first candidate is One UI 9.5 or a later base; which QPR it merges is unknown. | earliest Q1-Q2 2027, unknown | inferred | from claims 04, 09, 15, 16, 17, 20, 21 | 2026-12-02 | no Fold 7 test exists |
| android17-platform-41 | Inference: if One UI 9 enforces the limiter, Ocarina's 9-10 GB (earlier reports) is above the 12 GB tier's 8,192 MiB cap and between `memory.high` (9,216 MiB) and `memory.max` (10,240 MiB) on the 16 GB tier. All Wine processes of a GameNative session share one package UID and so one cap. Whether GPU (KGSL) memory is charged to the cgroup is not documented. | 12 GB: over; 16 GB: in the throttle band | inferred | from claim 11 and research (digest: Ocarina 9-10 GB) | 2026-12-02 | see the memory track for detail |

| android17-platform-42 | Users report that turning Auto Blocker on switches "USB debugging" off and greys it out (Galaxy S24 Ultra thread on Samsung's developer forum; Samsung Community threads), and that turning Auto Blocker off restores it. | n/a | unverified-lead | search summary of https://forum.developer.samsung.com/t/s24-ultra-developer-option-usb-debugging-greyed-out/29526 (the page itself returned no readable text) | not read | One UI 6-era threads; One UI 9 not confirmed |

## Verbatim quotes (25 words or fewer)

- Google App Compat (libadrenotools #26): "The issue is not reproducible on Android 17 public builds yet."
- Google App Compat: "PPSSPP uses a third-party library (liblinkernsbypass) that accesses unsupported Android platform internals."
- GameNative PR #2520: "Android 17 is not tested. No test device here runs it."
- GameNative PR #2520: "Custom drivers on an Adreno device with Android 17 are unverified."
- PPSSPP #23022: "Samsung S23+, Android 17. The custom drivers worked. There were no failures."
- Verizon, System Update 18: "The current software update provides performance improvements for your device."
- samdb: "A phone already on binary 14 rejects builds with a lower binary in Odin"
- SamMobile: "One UI 9.5 is Samsung's second One UI version based on Android 17"
- Android Developers Blog: "the system will enforce strict app memory limits based on a device's total RAM, abruptly terminating offending processes"
- Behavior changes page: "(These commands have no effect on a device which does not impose memory limits.)"
- AOSP Memory Limiter: "Production builds must not ship allowlists, per-app overrides, or global switches that disable platform memory limits or app memory budgets."
- AOSP Memory Limiter: "Running `adb shell am memory-limiter status version` prints `2` when the two-threshold Memory Limiter is enabled, or `0` when disabled."
- AOSP sepolicy: "allow untrusted_app_27 app_data_file:file execute_no_trans;"
- Banana Native `vka_driver.c`: "opened here only when a driver is named: its constructor (liblinkernsbypass) changes dlopen's page protection, which the system driver path must not see"
- Samsung, One UI 9 changelog: "You can now access screen resolution, screenshot format, and more directly from the Game Booster panel."
- Samsung, Auto Blocker: "Malicious chargers, computers, and other devices won't be able to send commands to your phone when connected using a USB cable."
- Samsung press release (via Android Authority): "it now warns users, blocks execution and installation, and recommends deletion through security policy updates"
- Developer verification FAQ: "there are no changes to how ADB works. You will be able to install applications using ADB as usual."
- Developer verification FAQ: "If you distribute your app through other stores, or if users sideload your app directly, these new verification requirements won't apply to your app yet."
- Game Mode interventions: "Enabling resize can result in a reduction of up to 30% of GPU and 10% of overall system power usage."
- Bayton: "Android 17, like 16 a year before it, has maintained the minimum at API 24."
- K11MCH1: "For users with the ONE UI bug, use the following environmental variable: `FD_DEV_FEATURES = enable_tp_ubwc_flag_hint=1`"

## Measurement tables

No Fold 7 measurement exists for this angle. Two measurements on other hardware bear on platform questions.

### A. Does the Android 17 fix (PR #2520) cost frames? AYN Odin 3, Adreno 830, Android 15

| Build | Wrapper variant | Driver | Result | Runs |
|---|---|---|---|---|
| original APK | wrapper | Turnip Gen8 V30 | Terraria main menu about 13 fps | 1 |
| patched libraries | wrapper | Turnip Gen8 V30 | main menu about 13 fps; custom driver loaded in 5 game processes | 1 (an earlier run stopped after 3 min on a black screen during a prefix boot) |
| patched libraries | wrapper-v2, wrapper-legacy, wrapper-leegao, wrapper-gamenative | Turnip Gen8 V30 | main menu 12.5-13 fps, no hook failure, no crash | 1 each |

Source: https://github.com/utkarshdalal/GameNative/pull/2520 (27 Nov 2026). A menu on Android 15, cold, uncapped state not given: it shows the fix is neutral, nothing about sustained play.

### B. Does ADPF on Android 17 hold the GPU clock? Honor PNM-N49, Adreno 840, Android 17, Turnip v32

| GPU clock floor | GPU clock | GPU time a frame | Frame rate | Thermal |
|---|---|---|---|---|
| ADPF session only | 282-646 MHz, mean 380 | 26-40 ms | 20-30 fps | n/a |
| KGSL power constraint | 1,200 MHz throughout | 10-12 ms | 30 fps with a 59 fps spell | battery 36 -> 39 C, status 1 -> 3 over the run |
| Qualcomm driver, queue perf hint at 100 | n/a | 10-13 ms | 30 fps | n/a |

Source: Banana Native `docs/reference/frame-rate.md` (resolved 5 Nov 2026; Donkey Kong Bananza, mine level, about 20 s, Phone 1080p). Other device and other game: it shows the platform hint was not enough on one Android 17 phone.

### C. Memory Limiter tiers (AOSP default configuration)

| Advertised RAM | MemTotal range (MiB) | `memory.max` visible | `memory.high` visible (90 %) | `memory.max` not visible | Swap per process |
|---|---|---|---|---|---|
| 16 GB | 14,336-18,432 | 10,240 MiB | 9,216 MiB | 5,120 MiB | 5,120 MiB |
| 12 GB | 9,216-14,336 | 8,192 MiB | 7,373 MiB | 4,096 MiB | 4,096 MiB |

Source: https://source.android.com/docs/core/perf/memory-limiter (read 2 Dec 2026).

## Levers

| Lever | How to apply it on a Fold 7 | Expected effect on a 30 fps floor | Grade | Risk |
|---|---|---|---|---|
| Treat every firmware update as a one-way change | Before installing: note `adb shell getprop ro.build.display.id`, `ro.build.id`, `ro.build.version.security_patch`, and bank two passing 20-30 min runs. Install when ready, not automatically. After: repeat the check list at the end of this file. | Protects a passing setup; no fps gain by itself | read-in-source-or-docs (binary 12 -> 13 -> 14) | Delaying security patches; the exact auto-download setting name was not verified in this session |
| Re-baseline on CZJB or later | If earlier numbers were taken on CZIH or CZJ1, repeat them on the current build | Unknown; the carrier calls CZJB a "performance improvements" update without detail | vendor-statement | None |
| Find out whether the Memory Limiter is live | `adb shell am memory-limiter status` and `adb shell am memory-limiter status version` (2 = enabled, 0 = disabled) | None by itself; decides whether 8,192 / 10,240 MiB is a hard per-app ceiling | read-in-source-or-docs | None (read-only) |
| Lift the limiter for a test session | `adb shell am memory-limiter ignore <uid>` for the runner's UID; `ignore none` to restore. Classify closes with `adb shell dumpsys activity exit-info <package>` ("MemoryLimiter:AnonSwap") | If the limiter is active and the game sits above `memory.high`, removes reclaim throttling and the kill | read-in-source-or-docs (command); inferred (effect) | Documented for testing only; may not persist; pressure moves to the whole system; Samsung's build may not accept it |
| Ocarina: stay on Banana Native's system driver | Leave the driver choice on the system (Qualcomm) driver so `libnxadreno.so` is never opened | Immunity to the libadrenotools fault on future firmware. No fps loss is expected: the Ocarina track's notes report Turnip as the slower driver for this game on Adreno 830 (not verified in this angle) | read-in-source-or-docs | None found |
| GTA V: move to a GameNative build that contains PR #2520 before any firmware whose `ro.build.id` is no longer `CP2A...` | A release with #2562, or a build from master at or after `27468b6` (4 Dec 2026); let it download the `wrapper-*-20261204.tzst` archives once. *Corrected 5 Dec 2026 (chain D16.51):* was "at or after merge 7a79381 (27 Nov 2026)", whose `-20261127` archives need `libandroid.so`, which Samsung's game processes cannot load | Keeps the app and Turnip starting after a base change; about 13 fps before and after in the PR's Adreno 830 check, so no cost | read-in-source-or-docs; measured-same-soc for "no cost" | "Android 17 is not tested"; Vortek stays unpatched |
| Do not use Vortek once the base changes | Choose Wrapper/Turnip or System in the container's graphics driver setting | Avoids a crash when the renderer loads on a QPR3-era base | read-in-source-or-docs | On today's CP2A base the fault is not expected (inferred), so this costs nothing now |
| Keep Auto Blocker off while measuring and updating runners | Settings > Security and privacy > Auto Blocker: off | Allows sideloaded installs and updates of Banana Native (stated by Samsung) and removes a possible block on adb over USB for frame-time capture and limiter commands (inferred from "Blocks commands by USB cable") | vendor-statement; inferred for adb | Lower protection against malicious USB hosts and APKs |
| Prepare for 2027 developer verification | Do nothing in 2026. Before enforcement reaches the US, either install with `adb install` or enable the "advanced flow" once (24-hour wait) | Keeps Banana Native installable and updatable | vendor-statement | None in 2026 |
| Keep the phantom-process relief on | Developer options > "Disable child process restrictions" (or `adb shell settings put global settings_enable_monitor_phantom_procs false`); the default cap is still 32 | Prevents Wine child processes from being killed mid-session | read-in-source-or-docs (default); setting from the repository kit | The setting can revert after an update |
| Try a system-level resolution cut for GTA V | One UI 9: Game Booster panel > screen resolution (if the app is treated as a game). Generic Android: `adb shell device_config put game_overlay <package> mode=2,downscaleFactor=0.7` then `adb shell cmd game mode performance <package>`, restart the app | Unknown on One UI; Google quotes up to 30 % less GPU load for the resize intervention | read-in-source-or-docs (mechanism); unverified on Samsung | May be ignored by One UI or the app; scaling artefacts; not useful for Ocarina (draw-count bound) |
| Read what ADPF the firmware offers | Kit: `adb shell dumpsys performance_hint`; Banana Native log line `ADPF features: ...` | Tells whether the hint path can do anything; on an Adreno 840 Android 17 phone ADPF alone left the GPU at about 380 MHz | measured-other-device | None |

## Contradictions with the earlier reports

1. Digest and reports 08 / 11: "Android 17 enforces BTI on more system libraries, which broke the libadrenotools linker bypass". Refined. PR #2520 blames a `libdl.so` layout on one build (call target on another 4 KB page) plus a wrong-address `mprotect`. Google's e-mail of 9 Nov says "Upcoming Android 17 builds" and "not reproducible on Android 17 public builds yet". The reproducing build, DP11.261030.003, is Android 17 QPR3 Beta 4.
2. Report 08 B0 and `kit/f7kit/doctor.py` (warning for SDK >= 37: "use a GameNative build with PR #2520 ... and do not use Vortek"). Refined. The trigger is the base build, not the API level. One UI 9.0 for the Fold 7 is on CP2A.260605.016, and a Samsung S23+ on Android 17 loaded custom drivers with unpatched code. A check of `ro.build.id` would be more exact. The advice stays the safe choice; it is not known to be required on today's firmware.
3. Report 11 D2a (firmware CCZIH -> CZJ1 / CZJB -> CZK2, binary 14): confirmed, and still the newest on 2 Dec 2026. Added: carrier release dates and the meaning of each build (CZJB = "performance improvements").
4. Report 08 ("One UI 9.5 beta 1 began 18 Nov"): confirmed. Added: S26 series only so far; stable Q1-Q2 2027; the Fold 7 is on the eligible list.
5. Digest ("GameNative targets SDK 28 so that it may execute code from its data directory"): confirmed for Android 17 from AOSP policy (`untrusted_app_27`), and the install floor is still 24.
6. Digest ("phantom-process limit (32)"): confirmed in `android17-release`.
7. Never researched in reports 01-11: the Android 17 Memory Limiter; Auto Blocker's USB command block; developer verification; One UI 9's execution block for "high-risk" apps; the fact that Banana Native's system-driver path does not load libadrenotools.

## Dead ends

- Samsung's own changelog page for the unlocked model (`doc.samsungmobile.com/SM-F966U1/XAA/doc.html`): no readable text; the render attempt failed. The carrier page was used instead.
- `samfirm.shop/model/SM-F966U1`: HTTP 403 (browser check).
- Exact OTA date of One UI 9 for the unlocked US model: not found (only "US, carrier-locked first", 2 Oct 2026).
- What CZJB changed beyond the two words "performance improvements": not found.
- The Adreno driver version One UI 9 ships on the Fold 7 or S25 family: not found. One search hit (a Bevy issue) gives an S25 Ultra on Android 16 only.
- One UI 9 changes to Game Booster throttling or GOS, and any One UI 9 heat or frame-rate regression on a Fold 7 or Snapdragon 8 Elite phone: nothing found beyond the one changelog line and battery-drain reports on other models.
- Whether One UI 9 enforces the Memory Limiter on the Fold 7, and any "MemoryLimiter:AnonSwap" report from a Samsung phone or an emulator: nothing found.
- Vulkan as the default UI renderer in One UI 9: only One UI 7-era forum threads came back.
- 16 KB pages on Samsung phones under One UI 9: nothing found (Banana Native's test Honor on Android 17 uses 4K pages).
- Android 17 changes to memfd, JIT or executable memory that affect FEX, Box64 or the runners: nothing found.
- Memory tagging changes in Android 17 that touch these stacks: nothing found.
- Winlator (brunodev85) issues that mention "Android 17": 0 results. "Works on Android 17" or breakage reports for Winlator forks: none found.
- GameNative reports that name One UI 9: none found; the seven "Android 17" matches are PR #2520, ColorOS 17 items and USB-drive changes.
- OpenResearch's multi-engine search returned no results at the start of the session (all engines timed out); discovery was done with WebSearch.

## Open questions

1. Does `adb shell am memory-limiter status` on F966U1UESECZK2 show `limits=true killing=true`, and with which numbers (12 GB and 16 GB models)?
2. Does `am memory-limiter ignore <uid>` work from adb shell on One UI 9, and does it survive a reboot?
3. Is `ro.build.id` on the unlocked model `CP2A.260605.016`, as on the carrier model?
4. Which Android base will One UI 9.5 use (QPR2 or QPR3), and does its `libdl.so` put `__loader_dlopen` on a different page from `dlopen`?
5. Does GameNative v1.4.1 (unpatched) start and load Turnip on the Fold 7's current firmware? No test exists; the Samsung S23+ report suggests yes.
6. What did CZJB's "performance improvements" change (scheduler, thermal tables, GOS)? Only before/after runs can tell.
7. Which Qualcomm driver version does One UI 9 ship on the Fold 7 (`dumpsys SurfaceFlinger | grep GLES`), and did CZJB or CZK2 change it?
8. Does One UI honour `cmd game mode performance` and `game_overlay` downscaling for a sideloaded package, and does the Game Booster panel's resolution setting apply to GameNative?
9. Does the One UI "ONE UI bug" workaround (`FD_DEV_FEATURES=enable_tp_ubwc_flag_hint=1`) still matter with Turnip on One UI 9 and Adreno 830? *Answered 2 Dec ([turnip-adreno830/02](../../turnip-adreno830/02-the-fold-7-as-a-turnip-target.md#33-the-one-ui-ubwc-flag-hint-is-an-adreno-740-switch)):* no. It is an Adreno 740 switch. With Mesa's A830 profile the register it sets is not in the driver's list on A8xx (the kernel owns it), so it changes nothing.
10. Will Banana Native's first new-key release (new package, not before about 12 Dec 2026 per the Ocarina track) trip Auto Blocker or One UI 9's high-risk app block?
11. Unverified leads to test, not sourced in this session: `adb shell cmd power set-fixed-performance-mode-enabled true` (ADPF "Fixed Performance Mode") and whether Samsung supports it; whether Game Booster and GOS update through Galaxy Store independently of firmware.

## Things to re-check after every firmware update

1. `adb shell getprop ro.build.display.id`, `ro.build.id`, `ro.build.version.security_patch`, `ro.build.version.oneui`, `ro.boot.bootloader` (binary). A change of `ro.build.id` away from `CP2A...` means a new Android base: go to item 3 first.
2. `adb shell am memory-limiter status` and `status version`.
3. App start and one game launch per driver path: GameNative on System and on Wrapper/Turnip; Banana Native on the system driver (and on Turnip only if it is used). If the base changed, use a GameNative build with PR #2520 first and leave Vortek alone.
4. `adb shell getconf PAGE_SIZE`, `cat /proc/sys/vm/max_map_count`, `head -n 3 /proc/meminfo`.
5. Phantom-process relief: `settings get global settings_enable_monitor_phantom_procs`, `device_config get activity_manager max_phantom_processes`.
6. GPU driver string: `dumpsys SurfaceFlinger | grep -i GLES`.
7. `dumpsys thermalservice` (thresholds can move) and `dumpsys performance_hint`.
8. Auto Blocker still off, Developer options and USB debugging still on, the PC still authorised.
9. After any unexplained close: `adb shell dumpsys activity exit-info <package>`.
10. Two 20-30 minute runs per game with the kit; accept the new build only when they agree within 5 % and match the pre-update floor.

## Sources

| Source | Date |
|---|---|
| samdb, SM-F966U1 firmware index: https://samdb.org/model/SM-F966U1 | read 2026-12-02 |
| Verizon, Samsung Galaxy Z Fold7 software update: https://www.verizon.com/support/samsung-galaxy-z-fold7-update/ | updates of 2026-10-22, 2026-11-05, 2026-11-17 |
| Samsung Mobile Security bulletin: https://security.samsungmobile.com/securityUpdate.smsb | newest entry SMR-NOV-2026; read 2026-12-02 |
| Droid Life, November update: https://www.droid-life.com/2026/11/17/samsung-november-updates-galaxy-z-fold-7-gets-the-new/ | 2026-11-17 |
| Droid Life, One UI 9 for the Fold 7: https://www.droid-life.com/2026/09/29/galaxy-z-fold-7-one-ui-9-updates-they-started/ | 2026-09-29, modified 2026-10-20 |
| SammyGuru, One UI 9 stable in the US: https://sammyguru.com/galaxy-z-fold-7-flip-7-one-ui-9-stable-update-usa/ | 2026-10-02 |
| SamMobile, One UI 9.0 goes global: https://www.sammobile.com/news/galaxy-z-fold-7-z-flip-7-stable-one-ui-9-0-update-goes-global/ | 2026-10-06 |
| SammyFans, November patch on the Fold 7: https://www.sammyfans.com/2026/11/12/samsung-galaxy-z-fold-7-and-z-flip-7-grabbing-november-2026-security-update/ (the page also carried the 29 Nov item https://www.sammyfans.com/2026/11/29/samsung-galaxy-s26-gets-a-new-november-stability-update/, read there as an excerpt) | 2026-11-12 ; 2026-11-29 |
| SamMobile, One UI 9.5: https://www.sammobile.com/news/samsung-one-ui-9-5-everything-to-know/ | 2026-08-05, modified 2026-11-20 |
| Samsung Magazine, One UI 9 battery drain: https://samsungmagazine.eu/en/2026/11/25/one-ui-9-battery-drain/ | 2026-11-25 |
| 9to5Google, One UI 9 changelog: https://9to5google.com/2026/05/13/samsung-one-ui-9-android-17-changelog/ | 2026-05-13 |
| SammyGuru, Game Booster+ on One UI 9: https://sammyguru.com/game-booster-plus-one-ui-9-update-removes-key-feature/ | 2026-08-15 |
| Samsung support, Auto Blocker: https://www.samsung.com/sg/support/mobile-devices/protect-your-galaxy-device-with-the-new-auto-blocker-feature/ | 2026-07-22 |
| Android Authority, Manage unknown apps: https://www.androidauthority.com/samsung-one-ui-9-manage-unknown-apps-3666922/ | 2026-05-14 (archive copy) |
| Android 17 behavior changes, all apps: https://developer.android.com/about/versions/17/behavior-changes-all | read 2026-12-02 |
| Android 17 behavior changes, apps targeting 17: https://developer.android.com/about/versions/17/behavior-changes-17 | read 2026-12-02 |
| Android 17 features: https://developer.android.com/about/versions/17/features | read 2026-12-02 |
| Android Developers Blog, "Android 17 is here": https://android-developers.googleblog.com/2026/06/Android-17.html | June 2026 |
| AOSP, Memory Limiter: https://source.android.com/docs/core/perf/memory-limiter | undated; read 2026-12-02 |
| Android 17 QPR3 release notes: https://developer.android.com/about/versions/17/qpr3/release-notes | Beta 5 of 2026-12-01 |
| AOSP sepolicy, `untrusted_app_27.te` (android17-release): https://android.googlesource.com/platform/system/sepolicy/+/refs/heads/android17-release/private/untrusted_app_27.te | read 2026-12-02 |
| AOSP `ActivityManagerConstants.java` (android17-release): https://android.googlesource.com/platform/frameworks/base/+/refs/heads/android17-release/services/core/java/com/android/server/am/ActivityManagerConstants.java | read 2026-12-02 |
| Android developer verification and FAQ: https://developer.android.com/developer-verification ; https://developer.android.com/developer-verification/guides/faq | FAQ entries to 2026-11-30 |
| ADPF overview, Thermal API, Game Mode interventions: https://developer.android.com/games/optimize/adpf ; https://developer.android.com/games/optimize/adpf/thermal ; https://developer.android.com/games/optimize/adpf/gamemode/gamemode-interventions | read 2026-12-02 |
| Bayton, minimum target SDK matrix: https://bayton.org/android/android-minimum-targetsdk-matrix/ | read 2026-12-02 |
| agnostic-apollo, app data file execute restrictions: https://github.com/agnostic-apollo/Android-Docs/blob/master/site/pages/en/projects/docs/apps/processes/app-data-file-execute-restrictions.md | read 2026-12-02 |
| GameNative PR #2520: https://github.com/utkarshdalal/GameNative/pull/2520 | merged 2026-11-27 |
| GameNative releases feed: https://github.com/utkarshdalal/GameNative/releases.atom | v1.4.1 of 2026-11-25 newest on 2026-12-02 |
| GameNative commits feed: https://github.com/utkarshdalal/GameNative/commits/master.atom | to 2026-12-01 |
| GameNative PRs #2289, #2293, #2338 and the "Android 17" search: https://github.com/utkarshdalal/GameNative/pull/2289 ; https://github.com/utkarshdalal/GameNative/issues?q=%22Android+17%22 | 2026-10-30 to 2026-11-30 |
| GameNative "Will it run": https://gamenative.app/will-it-run/ | read 2026-12-02 |
| libadrenotools issue #26 and PR #27: https://github.com/bylaws/libadrenotools/issues/26 ; https://github.com/bylaws/libadrenotools/pull/27 | 2026-11-09 |
| liblinkernsbypass issue #5 and PR #6: https://github.com/bylaws/liblinkernsbypass/issues/5 ; https://github.com/bylaws/liblinkernsbypass/pull/6 | 2026-11-09 |
| PPSSPP PR #23017, PR #23079, issues #23022 and #23078: https://github.com/hrydgard/ppsspp/pull/23017 ; https://github.com/hrydgard/ppsspp/pull/23079 ; https://github.com/hrydgard/ppsspp/issues/23022 | 2026-11-09 to 2026-11-16 |
| Banana Native (official home), code search and issue lists: https://git.eden-emu.dev/Wick3dPhant0m/BananaNative | `android` branch, read 2026-12-02 |
| K11MCH1 AdrenoToolsDrivers releases: https://github.com/K11MCH1/AdrenoToolsDrivers/releases | read 2026-12-02 |
| Repository: research/08-claude-build-plan-fold7-runtime-layer.md, research/11-claude-fact-check-of-gemini-f7rk-unified.md, README.md, kit/f7kit/doctor.py | 2026-11-30 |
