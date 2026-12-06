# Prompt C, Gemini's report as received (5 Dec 2026): UNCHECKED, kept for later review

**Checked on 5 Dec 2026:** every claim was re-read at its pinned source; the verdicts are in [chain-inbox/2026-12-05-gemini-b-c-checked/checks/](../../../../chain-inbox/2026-12-05-gemini-b-c-checked/checks/) and the lines that passed are staged as BG lines (VG until the merge of 5 Dec) in [its README](../../../../chain-inbox/2026-12-05-gemini-b-c-checked/README.md). Use those, not this text.

Text taken from the PDF Gemini produced (`original.pdf`, 56 pages) with `pdftotext -raw`; nothing edited. Table layout is flattened and lines are broken by the PDF. Split at the `=== FILE: ===` marks when it is filed. Nothing in it is in the chain or STATE.md.

Seen on a first read, before any check (not verified at the sources):
- **The Android code was not read at the tag.** G5 and G6 (GraphicsEnvironment.java and GraphicsEnv.cpp at `android-16.0.0_r2`, and at the Android 17 tag) are COULD NOT OPEN; the decision list rests on a Gitiles view of one commit (`b27fecd0ffb3`, a short hash) and the Android developer pages, and the report marks C1 (b) to (e) LOW. This container reads Android's source through the GitHub `aosp-mirror`, so the ordered list is ours to check at the tag.
- **Machine-check fields are almost empty.** Of the 25 claim lines that parse from the PDF (9 more did not), 1 has a 40-character `ref` and none has line numbers; 24 are `web` pages. The tag hashes it gives for `android-16.0.0_r2` (`99b01a65…`) and `android-17.0.0_r1` (`94b4c163…`) are written in full in the text and can be checked.
- **Gemini's citation markers sit inside the text:** 35 strings of the form `[span_N](start_span)…(end_span)`, one inside the phrase "developer.android.com". Treat any hash from this file as unverified until fetched.
- **"No evidence" is not "a placeholder".** The headline says no source ties `com.qualcomm.qti.gpudrivers.sun.api35` to a real driver; the siblings it found (Samsung's `gamedriver.sm8850` at 13,101 bytes, a Qualcomm `kalama.api33`) are stubs, but nothing opened shows what `sun.api35` holds. Only the on-phone check settles it.
- **It contradicts two of our starting claims; read both at the sources:**
  - **P1/G20:** BAYTON's table has no version or size columns, so "16.0.00.0, 0.0 MB" for `com.samsung.gamedriver.sm8750` came from APK metadata of a sibling, not BAYTON.
  - **P3/G27:** the 842.6 and 842.8 drivers' internal build date is 28 Aug 2025 (Vulkan 1.4.295), not 27 Oct 2025 (a community upload date).
- **A rule worth testing first:** opting in a normal release APK through adb does nothing on a user build unless the app's own manifest sets `com.android.graphics.developerdriver.enable` or it is debuggable (G8, G10); and `updatable_driver_production_opt_out_apps` overrides the pre-release opt-in (G11). This agrees with what our own P2 claim said.
- **One suggested check is wrong for us to rely on.** The report says `dumpsys package com.qualcomm.qti.gpudrivers.sun.api35` showing `primaryCpuAbi` settles whether native libraries exist; that is [inferred] from AOSP, not from a phone, and has not been run.

---

Evidence Research Report: Qualcomm
Pre-Release GPU Driver Package (Task
C)
This deliverable provides the twelve plain-Markdown and JSON-Lines research files for
P3-qualcomm-gpu-driver-package/ as of 5 Dec 2026. Across 28 opened primary source files,
vendor pages, APK metadata listings, system-app tables, and developer issue trackers, no
evidence ties com.qualcomm.qti.gpudrivers.sun.api35 to a real updatable Adreno 830 driver.
Sibling Samsung packages (com.samsung.gamedriver.sm8850 at 12.79 KB / 13,101 bytes and
com.samsung.gamedriver.sm8550 alongside com.qualcomm.qti.gpudrivers.kalama.api33) are
empty placeholder stubs, while circulating Qualcomm 842.x and 891.x builds are user-space
adrenotools archives extracted from third-party firmware or GameHub rather than Android
updatable-driver APKs.
Furthermore, AOSP GraphicsEnvironment and GraphicsEnv code shows that even if
ro.gfx.driver.1 held a real driver, opting in a standard release APK of GameNative, Banana
Native, or Dolphin via adb shell on a locked user phone silently falls back to the built-in
512.800.39 firmware driver unless the target APK declares android:debuggable="true" or
com.android.graphics.developerdriver.enable="true" in its own manifest, and
PackageManager.MATCH_SYSTEM_ONLY prevents sideloading custom driver APKs without
root. Running the read-only dumpsys package com.qualcomm.qti.gpudrivers.sun.api35 check
(primaryCpuAbi) on the real phone settles immediately and without risk whether the slot holds
native .so libraries or an empty stub.
=== FILE: P3-qualcomm-gpu-driver-package/README.md ===
Qualcomm Pre-Release GPU Driver
Package (Task C)
1. BOTTOM LINE
●​ No opened source shows com.qualcomm.qti.gpudrivers.sun.api35 holds a real GPU
driver on Samsung phones; run the read-only primaryCpuAbi check before
changing any setting. On sibling Samsung Snapdragon devices, both
com.samsung.gamedriver.* (12.79 KB / 13,101 bytes on Android 16 sm8850) and
com.qualcomm.qti.gpudrivers.* (kalama.api33 on SM8550) are empty stubs, forcing apps
onto the firmware driver (G22, G25, G31, G33).
●​ Circulating Qualcomm Adreno 8xx drivers (842.6, 842.8, 891.7, 891.11, 891.14,
891.17) do not come from com.qualcomm.qti.gpudrivers.sun.api35. Opened release
logs and issues show they circulate as user-space adrenotools .zip archives extracted
from Xiaomi sources, Honor firmware, or other OEM builds and loaded inside emulators
via custom dlopen (G26, G27, G28, G31).
●​ Opting in a normal release APK via adb has no effect on a locked user phone
unless that APK's own manifest enables developer drivers. In AOSP
GraphicsEnvironment, enablePrereleaseDriver requires the target app to either be
debuggable (android:debuggable="true") or set <meta-data
android:name="com.android.graphics.developerdriver.enable" android:value="true" />
inside <application> (G8, G10).
●​ Custom driver APKs cannot be sideloaded into ro.gfx.driver.0 or ro.gfx.driver.1
without root. AOSP resolves driver packages with
PackageManager.MATCH_SYSTEM_ONLY, accepting only preinstalled system/vendor
packages or updates signed with the same platform/vendor key (G12).
●​ When a driver package is missing, empty, or lacks matching native .so libraries,
Android silently falls back to the firmware system driver without crashing.
chooseDriver returns false when chooseAbi returns null, and setup() records "system"
(driverVersionCode = 0) in GpuStats (G12, G17).
●​ adb shell can read dumpsys gpu and write Settings.Global opt-ins on a non-root
user build, and written settings persist across reboots. com.android.shell holds
WRITE_SECURE_SETTINGS and DUMP, and GpuService::doDump explicitly permits
AID_SHELL (G14, G15, G16).
●​ Prior "System Graphics Driver" selection overrides pre-release opt-in.
chooseDriverInternal checks updatable_driver_production_opt_out_apps before
updatable_driver_prerelease_opt_in_apps, so any app in opt_out_apps receives the
system driver even if added to prerelease_opt_in_apps (G11).
●​ Neither Qualcomm nor Samsung announces Google Play or Galaxy Store GPU
driver updates for Snapdragon 8 Elite or the Galaxy Z Fold 7. Samsung's Play Store
GameDriver - Adreno (S20/N20) stopped on 7 Dec 2020, and Qualcomm's Adreno
product page contains no Play Store driver update claim for Snapdragon 8 Elite (G23,
G24).
2. WHERE OUR STARTING CLAIMS WERE WRONG
OR IMPRECISE
Starting claim Result One-line correction Claim ID
P1: BAYTON lists
com.samsung.gamedri
ver.sm8750 as "version
16.0.00.0, 0.0 MB (an
empty placeholder)"
CONTRADICTED BAYTON's
seven-column table has
no version or size fields
(it lists models and API
levels 36, 37, 35);
16.0.00.0 and 12.79 KB
(0.0 MB rounded) come
from Samsung APK
metadata.
G20, G22
P3: Drivers 842.6 and
842.8 are dated 27 Oct
2025
VERIFIED WITH
CAVEAT
Qualcomm's internal
build date for 512.842.6
(957cf69fc5, epoch
1756381958) is
08/28/25 (28 Aug 2025,
Vulkan 1.4.295),
G27
Starting claim Result One-line correction Claim ID
whereas late October
2025 reflects
community GitHub
uploads.
P3: Driver 891.14 (6
Nov 2026) reports
Vulkan 1.3.351
VERIFIED WITH
CAVEAT
v891.14 released 6 Nov
2026 on GitHub, but no
opened log confirms
1.3.351, whereas
sibling 512.891.7
reports Vulkan 1.4.351
(patch 351 is Vulkan
1.4, following 842.6 at
1.4.295).
G26, G30
P4: adb shell dumpsys
gpu --gpustats shows
the driver package
each app loaded
VERIFIED WITH
CAVEAT
--gpustats prints
driverPackageName =
in global driver blocks,
while per-app blocks
(appPackageName = )
link to the driver via
driverVersionCode = (0
for system, non-zero for
updatable).
G17
P4: Pull base.apk from
codePath and list .so
files
VERIFIED WITH
CAVEAT
Project rules forbid
copying APKs
off-device, and
dumpsys package
(primaryCpuAbi=null vs
arm64-v8a) already
proves whether .so
libraries exist via
system_server without
root or file pulls.
G12, G15
P2: Pre-release opt-in
rules in
GraphicsEnvironment
at android-16.0.0_r1
VERIFIED WITH
CAVEAT
Confirmed in
b27fecd0ffb3 and
developer[span_9](start
_span)[span_9](end_sp
an).android.com,
adding that
updatable_driver_produ
ction_opt_out_apps
overrides
updatable_driver_prerel
ease_opt_in_apps;
android-16.0.0_r2 raw
lines could not be
opened.
G5, G10, G11
Starting claim Result One-line correction Claim ID
P3: One UI 9 brought
build 0603ba43d2
(V@0800.64.8, June
2026) to Fold 7
VERIFIED WITH
CAVEAT
sargunv/orbis#23
confirms 0603ba43d2,
0800.64.8, and
compiler E031.47.18.56
on a Galaxy Z Fold 7,
without stating "One UI
9" or "June 2026".
G29
P1: XDA Fold 7
(SM-F966U) dump
shows ro.gfx.driver.0
and ro.gfx.driver.1, and
BAYTON shows
sun.api35 on OnePlus
13
NOT FOUND Opened XDA 4781263
confirmed SM-F966U
(BP2A.250605.031.A3)
without ro.gfx.driver.* in
the visible post, and
sun.api35 fell outside
the opened BAYTON
table excerpt (both
seen only in un-opened
search snippets).
G19, G21
P3: FauxVkDB reports
show 891.14 adds
pipeline libraries,
ray-tracing pipelines,
and fragment-shader
interlock on Adreno 830
COULD NOT OPEN FauxVkDB's index lists
S25/S25+/S25 Ultra
(SM8750), not Fold 7,
and its client-side JS
/support page returned
no feature-matrix text
when opened.
G32
3. WHAT I COULD NOT OPEN AND WHY
1.​ https://android.googlesource.com/platform/frameworks/base/+/HEAD/core/java/and
roid/os/GraphicsEnvironment.java (plus android-16.0.0_r2 at
99b01a65cc4c104933788b3143285ab6bae65827, android-17.0.0_r1 at
94b4c163b7dfe5ce3607f7bb8456f9573f7de57d, and line-numbered/full extraction on
b27fecd0ffb3): Gitiles raw extraction returned "The content of the given URL cannot be
used to fulfil the given request." Standard view on b27fecd0ffb3 omitted line numbers and
truncated chooseAbi and getSphalLibraries (G5).
2.​ https://android.googlesource.com/platform/frameworks/native/+/master/libs/graphic
senv/GraphicsEnv.cpp (line-numbered pass, plus GpuService.cpp lines 1–168 /
222–end, GpuStats.cpp, and packages/apps/Settings/.../graphicsdriver/* at
android-16.0.0_r2 and android-17.0.0_r1): Gitiles extraction returned "The content of
the given URL cannot be used to fulfil the given request." (G6).
3.​ https://android.googlesource.com/platform/build/+refs: Paginated Gitiles refs index
omitted android-16* and android-17.0.0_r* tags ("The information you have requested is
unavailable in the document"), resolved instead by opening refs/tags/android-17.0.0_r1
directly.
4.​ https://fauxvkdb.canonspike.com/support: Client-side JavaScript app returned "The
information you have requested is unavailable in the document." (G32).
5.​ https://doc-3io0-4ra0-issuetracker.googleusercontent.com/issues/592266442:
Google IssueTracker web app returned "The information you have requested is
unavailable in the document.".
4. COVERAGE
●​ C1 (a) Properties, settings, meta-data, and ordered checks: Partly done —
properties, settings, meta-data, and 12-step decision logic read in AOSP (b27fecd0ffb3,
GpuService.cpp, developer.android.com), and release tags pinned (android-16.0.0_r2 =
99b01a65..., android-17.0.0_r1 = 94b4c163...); exact line numbers at android-16.0.0_r2
and android-17.0.0_r1 could not be opened.
●​ C1 (b) Excluded apps and developerdriver.enable on user builds: Partly done —
exact logic read in GraphicsEnvironment.java (b27fecd0ffb3) and GraphicsEnv.cpp
(main), marked LOW [lead] pending android-16.0.0_r2 line check.
●​ C1 (c) Permissions, multi-user scope, and reboot persistence: Partly done — read in
SettingsProvider.java (97e51302...) and Shell/AndroidManifest.xml (cd824ef lines 52, 58),
marked LOW pending android-16.0.0_r2 line check.
●​ C1 (d) Package lookup, MATCH_SYSTEM_ONLY, sphal, allowlist, empty/missing
behavior: Partly done — MATCH_SYSTEM_ONLY, targetSdkVersion >= 26, silent
fallback, and sphal linking read in b27fecd0ffb3 and GraphicsEnv.cpp; chooseAbi and
getSphalLibraries bodies were truncated.
●​ C1 (e) Platform recording (gpustats, gpudriverinfo, logcat): Partly done — exact
dumpGameDriverInfo lines (250–260), doDump lines (169–221), and GpuStatsTest.cpp
(cbb331be...) output strings read; marked LOW pending android-16.0.0_r2 pin.
●​ C1 (f) Samsung/Qualcomm non-AOSP rules: Done — separated AOSP visibility from
third-party Samsung developer reports.
●​ C2 Packages and official vendor statements: Done — documented opened BAYTON,
APKMirror, Google Play, and Qualcomm pages, with un-opened search leads segregated
under NOT VERIFIED.
●​ C3 Driver versions table: Done — compiled opened Adreno 8xx driver records
(512.842.6, 842.8, 0800.64.8, 512.891.7, v891.11, v891.14, v891.17, plus v886.6 A7xx)
and marked un-opened fields NOT VERIFIED.
●​ C4 Public reports of updatable/pre-release driver use: Done — confirmed zero Fold 7
or 8 Elite slot-load reports across opened pages and documented Godot #124406.
●​ C5 Safety and undo: Done — derived strictly from AOSP code.
●​ C6 Final on-phone read-only checks (and separate state-changing list): Done —
rewrote P4 with primaryCpuAbi and gpustats corrections.
●​ C7 Terms: Done — verified Play Store and Qualcomm product pages.
5. FOUND ON THE WAY
●​ Android 17 CP2A.260605.016 is AOSP tag android-17.0.0_r1: source.android.com and
platform/build (refs/tags/android-17.0.0_r1, tagged 16 Jun 2026 UTC) pin
CP2A.260605.016 to commit 5ce6f787337d0223710bf7d4a16dbe6d2a35f777, and
platform/frameworks/base android-17.0.0_r1 to commit
94b4c163b7dfe5ce3607f7bb8456f9573f7de57d (G3, G4). (Not verified lead: search
indexing also shows a newer manifest tag android-17.0.0_r2 at
8946a827cad2f74782fc4aa96ce9196e56a40d15 dated 1 Dec 2026 UTC.)
●​ Next-generation Samsung flagships keep the 13 KB placeholder GameDriver stub:
APKMirror metadata for com.samsung.gamedriver.sm8850 (16.0.00.0, from Galaxy S26
SM-S942U) is 12.79 KB (13,101 bytes, nodpi), and BAYTON already lists
com.qualcomm.qti.gpudrivers.canoe.api36 on SM-F971B and SM-S948U (G21, G22).
●​ Non-app shell binaries have a separate UPDATABLE_GFX_DRIVER=1 path: In
GraphicsEnv.cpp, native CLI processes launched from adb shell check
getenv("UPDATABLE_GFX_DRIVER") == "1" and query
GpuService::getUpdatableDriverPath() (G13).
6. NOT VERIFIED (Un-opened Search Leads Excluded
From Claims)
Per Section 1 and Section 8, the following items appeared in search snippets or the task brief
without an opened primary page and are not used as verified findings:
●​ A Realme Android 15 vendor dump snippet (babadook.keenetic.link) listing
com.qualcomm.qti.gpudrivers.sun.api35.apk at 8,503 bytes (~8.3 KB).
●​ Search snippets from bayton.org and universal-android-debloater-next-generation#1455
listing com.qualcomm.qti.gpudrivers.sun.api35 on SM-F966W,
SM-S931B/S936B/S937B/S938B, and OnePlus 13 (CPH2653).
●​ Search snippets on APKMirror listing com.samsung.gamedriver.ex2500 (16.0.00.0 at
12.79 KB / 13,101 bytes and 17.0.00.0 at 20.86 KB / 21,357 bytes),
com.samsung.gamedriver.sm8550 (13.0.00.0 at 24.76 KB / 25,355 bytes), and
com.samsung.gamedriver.S11Adreno650 (10.0.02.1 at 50.73 MB / 53,196,109 bytes).
●​ Search snippets from deviceinfohw.ru showing 3.2 V@0800.39 (GIT@4316f069ec,
I2417731fa9, 1745604389) (Date:04/25/25) and 3.2 V@0800.64.8 (GIT@0603ba43d2,
Id52d3f334b, 1782110333) (Date:06/22/26).
●​ Community forum/Reddit snippets using SetEdit to write
updatable_driver_prerelease_opt_in_apps without verifying loaded drivers, and a
Samsung Community post reporting an OS reset after forcing Experimental: Enable
ANGLE.
7. COUNTS
●​ Sources opened and read: 28 unique URLs
●​ Sources tried that failed / could not open: 7 URLs (3 completely unreadable + 4
partial/raw-line extraction failures)
●​ Total claims (G1–G34): 34
●​ Claims VERIFIED: 9 (G1, G2, G3, G4, G8, G22, G25, G26, G28)
●​ Claims VERIFIED WITH CAVEAT: 17 (G7, G9, G10, G11, G12, G13, G14, G15, G16,
G17, G18, G21, G23, G27, G29, G30, G34)
●​ Claims CONTRADICTED: 1 (G20)
●​ Claims NOT FOUND: 4 (G19, G24, G31, G33)
●​ Claims downgraded to LOW in self-audit: 10 (G7, G9, G10, G11, G12, G13, G14, G15,
G16, G17)
●​ Claims COULD NOT OPEN: 3 (G5, G6, G32) === END FILE ===
=== FILE: P3-qualcomm-gpu-driver-package/claims.md ===
Claim Records (G1–G34)
ID: G1 CLAIM: Android's official build-numbers reference maps build ID BP2A.250605.031.A3 to
AOSP tag android-16.0.0_r2 (Android16, security patch level 2025-06-05). STATUS: VERIFIED
ABOUT: AOSP build BP2A.250605.031.A3 (tag android-16.0.0_r2, pointing to
99b01a65cc4c104933788b3143285ab6bae65827 in platform/frameworks/base), matching the
SM-F966U1 firmware F966U1UES5AYJ3 build ID stated in the project brief. SOURCE:
https://source.android.com/docs/setup/reference/build-numbers , web page table "Source code
tags and builds", lines null QUOTE: BP2A.250605.031.A3 READ: 5 Dec 2026 (UTC), official
documentation web page CHECKED BY:
https://android.googlesource.com/platform/manifest/+/refs/tags/android-16.0.0_r2/default.xml
AGAINST: none found after searching source.android.com and android.googlesource.com
LABEL: [doc] CONFIDENCE: HIGH, because the official AOSP build table and the
android-16.0.0_r2 manifest independently agree.
ID: G2 CLAIM: In AOSP platform/frameworks/base, tag android-16.0.0_r2 (tag hash
2a3d886f9fbc48e938b3d98f30bae9a6770e5887, tagged 10 Jun 2025 -0700) points to commit
99b01a65cc4c104933788b3143285ab6bae65827 (authored 7 May 2025 -0700). STATUS:
VERIFIED ABOUT: platform/frameworks/base tag android-16.0.0_r2 (commit
99b01a65cc4c104933788b3143285ab6bae65827), corresponding to the phone's platform build
BP2A.250605.031.A3. SOURCE:
https://android.googlesource.com/platform/frameworks/base/+/android-16.0.0_r2 , Gitiles
tag/commit header page, lines null QUOTE: Merge cherrypicks of
['googleplex-android-review.googlesource.com/33419866'] into 25Q2-release. READ: 5 Dec
2026 (UTC), Gitiles tag summary view CHECKED BY:
https://android.googlesource.com/platform/manifest/+/refs/tags/android-16.0.0_r2/default.xml
(default revision refs/tags/android-16.0.0_r2) AGAINST: none found after searching
android.googlesource.com/platform/frameworks/base LABEL: [doc] CONFIDENCE: HIGH,
because the Gitiles tag object directly resolves android-16.0.0_r2 to commit
99b01a65cc4c104933788b3143285ab6bae65827.
ID: G3 CLAIM: Android 17 build ID CP2A.260605.016 (security patch level 2026-06-05) maps to
AOSP tag android-17.0.0_r1 (tag hash 2868938810740549bb85d727e0a5084e0210fcfa,
tagged 16 Jun 2026 23:22:27 UTC), pointing to platform/build commit
5ce6f787337d0223710bf7d4a16dbe6d2a35f777 (authored 3 Jun 2026 -0700). STATUS:
VERIFIED ABOUT: platform/build tag android-17.0.0_r1 (commit
5ce6f787337d0223710bf7d4a16dbe6d2a35f777); not known to be what SM-F966U1 currently
runs (phone runs Android 16 BP2A.250605.031.A3, while sibling Fold 7 Android 17 builds use
CP2A.260605.016). SOURCE:
https://android.googlesource.com/platform/build/+/refs/tags/android-17.0.0_r1 , Gitiles
tag/commit header page, lines null QUOTE: Version bump to CP2A.260605.016
[core/build_id.mk] READ: 5 Dec 2026 (UTC), Gitiles tag summary view CHECKED BY:
https://source.android.com/docs/setup/reference/build-numbers (maps CP2A.260605.016 to
android-17.0.0_r1) AGAINST: none found after searching source.android.com and
android.googlesource.com/platform/build LABEL: [doc] CONFIDENCE: HIGH, because both the
platform/build tag object and Google's official build-numbers table independently match
CP2A.260605.016 to android-17.0.0_r1.
ID: G4 CLAIM: In AOSP platform/frameworks/base, tag android-17.0.0_r1 (tag hash
23149ba144e850fe494a91ffa13f8019455c0804, tagged 16 Jun 2026 23:22:56 UTC) points to
commit 94b4c163b7dfe5ce3607f7bb8456f9573f7de57d (authored 21 May 2026 -0700).
STATUS: VERIFIED ABOUT: platform/frameworks/base tag android-17.0.0_r1 (commit
94b4c163b7dfe5ce3607f7bb8456f9573f7de57d); not known to be what the phone runs.
SOURCE: https://android.googlesource.com/platform/frameworks/base/+/android-17.0.0_r1 ,
Gitiles tag/commit header page, lines null QUOTE: Merge cherrypicks of
['googleplex-android-review.googlesource.com/40009846'] into 26Q2-release. READ: 5 Dec
2026 (UTC), Gitiles tag summary view CHECKED BY:
https://android.googlesource.com/platform/build/+/refs/tags/android-17.0.0_r1 (tagged in the
same 16 Jun 2026 23:22 UTC release batch) AGAINST: none found on opened
android.googlesource.com pages LABEL: [doc] CONFIDENCE: HIGH, because Gitiles directly
resolves tag android-17.0.0_r1 to commit 94b4c163b7dfe5ce3607f7bb8456f9573f7de57d.
ID: G5 CLAIM: Full line-numbered raw text of core/java/android/os/GraphicsEnvironment.java
and core/java/android/provider/Settings.java could not be opened at pinned tags
android-16.0.0_r2 (99b01a65cc4c104933788b3143285ab6bae65827) or android-17.0.0_r1
(94b4c163b7dfe5ce3607f7bb8456f9573f7de57d). STATUS: COULD NOT OPEN ABOUT:
platform/frameworks/base commits 99b01a65cc4c104933788b3143285ab6bae65827 (tag
android-16.0.0_r2) and 94b4c163b7dfe5ce3607f7bb8456f9573f7de57d (tag android-17.0.0_r1).
SOURCE:
https://android.googlesource.com/platform/frameworks/base/+/HEAD/core/java/android/os/Grap
hicsEnvironment.java , core/java/android/os/GraphicsEnvironment.java, lines null QUOTE:
READ: 5 Dec 2026 (UTC), attempted raw/line-numbered file view; Gitiles extraction returned
"The content of the given URL cannot be used to fulfil the given request." CHECKED BY: none
found AGAINST: none found after searching android.googlesource.com LABEL: [doc]
CONFIDENCE: LOW, because the tag-pinned Java source files could not be opened with line
numbers.
ID: G6 CLAIM: Tag-pinned commits and full line-numbered raw files for
libs/graphicsenv/GraphicsEnv.cpp, services/gpuservice/GpuService.cpp,
services/gpuservice/gpustats/GpuStats.cpp, and
packages/apps/Settings/src/com/android/settings/development/graphicsdriver/ could not be
opened at android-16.0.0_r2 or android-17.0.0_r1. STATUS: COULD NOT OPEN ABOUT:
platform/frameworks/native and platform/packages/apps/Settings at tags android-16.0.0_r2 and
android-17.0.0_r1. SOURCE:
https://android.googlesource.com/platform/frameworks/native/+/master/libs/graphicsenv/Graphic
sEnv.cpp , libs/graphicsenv/GraphicsEnv.cpp, lines null QUOTE: READ: 5 Dec 2026 (UTC),
attempted line-numbered Gitiles file extraction; returned "The content of the given URL cannot
be used to fulfil the given request." CHECKED BY: none found AGAINST: none found after
searching android.googlesource.com LABEL: [doc] CONFIDENCE: LOW, because only
unpinned main/master views and historical commit diffs were readable.
ID: G7 CLAIM: In core/java/android/os/GraphicsEnvironment.java (short commit b27fecd0ffb3,
blob 92be4c0c7dc303e0b766e0190f67c341c40fafdc), Android defines
PROPERTY_GFX_DRIVER_PRODUCTION as "ro.gfx.driver.0",
PROPERTY_GFX_DRIVER_PRERELEASE as "ro.gfx.driver.1", and
PROPERTY_GFX_DRIVER_BUILD_TIME as "ro.gfx.driver_build_time". STATUS: VERIFIED
WITH CAVEAT ABOUT: platform/frameworks/base short commit b27fecd0ffb3 (blob
92be4c0c7dc303e0b766e0190f67c341c40fafdc); caveat: read without line numbers at a
12-character commit rather than android-16.0.0_r2. SOURCE:
https://android.googlesource.com/platform/frameworks/base/+/b27fecd0ffb3/core/java/android/o
s/GraphicsEnvironment.java , class constants in GraphicsEnvironment.java, lines null QUOTE:
ro.gfx.driver.1 READ: 5 Dec 2026 (UTC), Gitiles file view without line numbers CHECKED BY:
https://android.googlesource.com/platform/frameworks/native/+/main/services/gpuservice/GpuS
ervice.cpp lines 254–258 (property_get for ro.gfx.driver.0 and ro.gfx.driver.1) AGAINST: none
found after searching android.googlesource.com LABEL: [lead] CONFIDENCE: LOW,
downgraded in self-audit per Section 5 because b27fecd0ffb3 is a 12-character hash without
line numbers at android-16.0.0_r2.
ID: G8 CLAIM: Official Android GPU Inspector documentation states that an Android app using
beta (pre-release) GPU drivers must include <meta-data
android:name="com.android.graphics.developerdriver.enable" android:value="true" /> inside the
<application> tag of AndroidManifest.xml. STATUS: VERIFIED ABOUT: Android developer
documentation last updated 19 May 2026 UTC; applies to Android updatable/beta GPU drivers.
SOURCE: https://developer.android.com/agi/start , web page section on Android app
requirements, lines null QUOTE: com.android.graphics.developerdriver.enable READ: 5 Dec
2026 (UTC), official Android developer documentation page CHECKED BY:
GraphicsEnvironment.java at b27fecd0ffb3 (METADATA_DEVELOPER_DRIVER_ENABLE =
"com.android.graphics.developerdriver.enable") AGAINST: AGI profiling additionally requires
android:debuggable="true" for layer injection, whereas GraphicsEnvironment.java uses logical
OR between developerdriver.enable and isDebuggable() for pre-release driver selection.
LABEL: [doc] CONFIDENCE: HIGH, because official Android documentation and AOSP
GraphicsEnvironment.java agree on the exact manifest metadata key.
ID: G9 CLAIM: In GraphicsEnvironment.java (short commit b27fecd0ffb3, blob
92be4c0c7dc303e0b766e0190f67c341c40fafdc), chooseDriverInternal excludes privileged apps
and non-updated system apps via if (ai.isPrivilegedApp() |
| (ai.isSystemApp() && !ai.isUpdatedSystemApp())), returning null so they receive the system
driver. STATUS: VERIFIED WITH CAVEAT ABOUT: platform/frameworks/base short commit
b27fecd0ffb3 (blob 92be4c0c7dc303e0b766e0190f67c341c40fafdc); caveat: not verified at
android-16.0.0_r2 commit 99b01a65cc4c104933788b3143285ab6bae65827. SOURCE:
https://android.googlesource.com/platform/frameworks/base/+/b27fecd0ffb3/core/java/android/o
s/GraphicsEnvironment.java , method chooseDriverInternal, lines null QUOTE: if
(ai.isPrivilegedApp() |
| (ai.isSystemApp() && !ai.isUpdatedSystemApp())) READ: 5 Dec 2026 (UTC), Gitiles file view
without line numbers CHECKED BY: Matches starting claim P2's prior read at android-16.0.0_r1
AGAINST: none found after searching android.googlesource.com LABEL: [lead] CONFIDENCE:
LOW, downgraded in self-audit because b27fecd0ffb3 is a 12-character commit hash without
line numbers.
ID: G10 CLAIM: In GraphicsEnvironment.java (short commit b27fecd0ffb3),
chooseDriverInternal computes enablePrereleaseDriver as (ai.metaData != null &&
ai.metaData.getBoolean(METADATA_DEVELOPER_DRIVER_ENABLE)) |
| isDebuggable(), while GraphicsEnv::isDebuggable() (GraphicsEnv.cpp blob
4874dbde9ca65196584d4d22ece6cca6af3d7ded) checks prctl(PR_GET_DUMPABLE, 0, 0, 0,
0) > 0 or ANDROID_DEBUGGABLE, allowing a non-debuggable installed app on a user build to
use ro.gfx.driver.1 only when com.android.graphics.developerdriver.enable is true and opted in.
STATUS: VERIFIED WITH CAVEAT ABOUT: platform/frameworks/base short commit
b27fecd0ffb3 (blob 92be4c0c7dc303e0b766e0190f67c341c40fafdc); caveat: not re-opened at
android-16.0.0_r2. SOURCE:
https://android.googlesource.com/platform/frameworks/base/+/b27fecd0ffb3/core/java/android/o
s/GraphicsEnvironment.java , method chooseDriverInternal, lines null QUOTE: (ai.metaData !=
null && ai.metaData.getBoolean(METADATA_DEVELOPER_DRIVER_ENABLE)) |
| isDebuggable() READ: 5 Dec 2026 (UTC), Gitiles file view without line numbers CHECKED
BY: https://developer.android.com/agi/start and GraphicsEnv::isDebuggable() in
GraphicsEnv.cpp AGAINST: Standard release APKs lacking
com.android.graphics.developerdriver.enable=true evaluate enablePrereleaseDriver=false on a
user build even if added to updatable_driver_prerelease_opt_in_apps. LABEL: [lead]
CONFIDENCE: LOW, downgraded in self-audit because b27fecd0ffb3 lacks a 40-character
commit pin and line numbers.
ID: G11 CLAIM: In GraphicsEnvironment.java (short commit b27fecd0ffb3),
chooseDriverInternal evaluates UPDATABLE_DRIVER_ALL_APPS (0 default, 1 production, 2
pre-release gated by enablePrereleaseDriver, 3 off) first, then checks
UPDATABLE_DRIVER_PRODUCTION_OPT_OUT_APPS before
UPDATABLE_DRIVER_PRERELEASE_OPT_IN_APPS, and finally checks production driver
support, opt-in/allowlist, and denylist. STATUS: VERIFIED WITH CAVEAT ABOUT:
platform/frameworks/base short commit b27fecd0ffb3 (blob
92be4c0c7dc303e0b766e0190f67c341c40fafdc); caveat: an app listed in
updatable_driver_production_opt_out_apps returns null before
updatable_driver_prerelease_opt_in_apps is checked. SOURCE:
https://android.googlesource.com/platform/frameworks/base/+/b27fecd0ffb3/core/java/android/o
s/GraphicsEnvironment.java , method chooseDriverInternal, lines null QUOTE: App opts in for
updatable prerelease driver. READ: 5 Dec 2026 (UTC), Gitiles file view without line numbers
CHECKED BY: none found on opened pages AGAINST: none found after searching
android.googlesource.com LABEL: [lead] CONFIDENCE: LOW, downgraded in self-audit
because b27fecd0ffb3 lacks a 40-character commit pin and line numbers.
ID: G12 CLAIM: In GraphicsEnvironment.java (short commit b27fecd0ffb3), chooseDriver looks
up the selected driver package via pm.getPackageInfo(driverPackageName,
PackageManager.MATCH_SYSTEM_ONLY | PackageManager.GET_META_DATA), requires
targetSdkVersion >= Build.VERSION_CODES.O (API 26), and returns false so setup() silently
falls back to "system" (driverVersionCode 0) when the package is missing or chooseAbi returns
null. STATUS: VERIFIED WITH CAVEAT ABOUT: platform/frameworks/base short commit
b27fecd0ffb3 (blob 92be4c0c7dc303e0b766e0190f67c341c40fafdc); caveat: the body of
chooseAbi and getSphalLibraries was truncated in Gitiles. SOURCE:
https://android.googlesource.com/platform/frameworks/base/+/b27fecd0ffb3/core/java/android/o
s/GraphicsEnvironment.java , method chooseDriver, lines null QUOTE:
pm.getPackageInfo(driverPackageName, PackageManager.MATCH_SYSTEM_ONLY |
PackageManager.GET_META_DATA) READ: 5 Dec 2026 (UTC), Gitiles file view without line
numbers CHECKED BY: Godot issue #124406 confirming stub driver packages silently fall back
to the default vendor driver AGAINST: Silent fallback applies when the package is absent or
lacks matching ABI libraries; a package holding corrupted or incompatible .so binaries could still
fail at runtime. LABEL: [lead] CONFIDENCE: LOW, downgraded in self-audit because
b27fecd0ffb3 lacks a 40-character commit pin and chooseAbi was truncated.
ID: G13 CLAIM: In libs/graphicsenv/GraphicsEnv.cpp (unpinned main branch, blob
4874dbde9ca65196584d4d22ece6cca6af3d7ded), getDriverNamespace() creates an isolated
linker namespace "updatable gfx driver" (also checking UPDATABLE_GFX_DRIVER=1 for
non-app processes via GpuService::getUpdatableDriverPath()) and
linkDriverNamespaceLocked() links LLNDK, VNDKSP, and vendor "sphal" libraries listed in
sphal_libraries.txt, setting mDriverNamespace to nullptr on link failure. STATUS: VERIFIED
WITH CAVEAT ABOUT: platform/frameworks/native unpinned main branch (blob
4874dbde9ca65196584d4d22ece6cca6af3d7ded); caveat: not verified at android-16.0.0_r2.
SOURCE:
https://android.googlesource.com/platform/frameworks/native/+/master/libs/graphicsenv/Graphic
sEnv.cpp , methods getDriverNamespace and linkDriverNamespaceLocked, lines null QUOTE:
Failed to link sphal namespace[%s] READ: 5 Dec 2026 (UTC), Gitiles file view without line
numbers CHECKED BY: GraphicsEnvironment.java constant
UPDATABLE_DRIVER_SPHAL_LIBRARIES_FILENAME = "sphal_libraries.txt" AGAINST: none
found after searching android.googlesource.com/platform/frameworks/native LABEL: [lead]
CONFIDENCE: LOW, downgraded in self-audit because master/main is not a commit pin under
Section 5 and line numbers were omitted.
ID: G14 CLAIM: In
packages/SettingsProvider/src/com/android/providers/settings/SettingsProvider.java (commit
97e5130234bcdc1c4a705be4e548302934499bd4, blob
973d21c80616f6efdabad77ca26ee17df76a2cef), Settings.Global entries have signature-level
protection, are shared across all users under the device owner without value validation, and
persist asynchronously across reboots. STATUS: VERIFIED WITH CAVEAT ABOUT:
platform/frameworks/base commit 97e5130234bcdc1c4a705be4e548302934499bd4; caveat:
not re-opened with line numbers at android-16.0.0_r2. SOURCE:
https://android.googlesource.com/platform/frameworks/base/+/97e5130234bcdc1c4a705be4e54
8302934499bd4/packages/SettingsProvider/src/com/android/providers/settings/SettingsProvider
.java , packages/SettingsProvider/src/com/android/providers/settings/SettingsProvider.java,
lines null QUOTE: Global settings are stored under the device owner. READ: 5 Dec 2026 (UTC),
Gitiles file view without line numbers CHECKED BY: Shell/AndroidManifest.xml granting
WRITE_SECURE_SETTINGS to shell for settings mutations AGAINST: none found after
searching android.googlesource.com LABEL: [doc] CONFIDENCE: LOW, downgraded in
self-audit because Gitiles hid line numbers and the commit precedes android-16.0.0_r2.
ID: G15 CLAIM: In packages/Shell/AndroidManifest.xml (short commit cd824ef, lines 52 and
58), com.android.shell (AID_SHELL) holds both
android.permission.WRITE_SECURE_SETTINGS and android.permission.DUMP without root.
STATUS: VERIFIED WITH CAVEAT ABOUT: platform/frameworks/base short commit cd824ef;
caveat: 7-character commit hash rather than a 40-character pin at android-16.0.0_r2. SOURCE:
https://android.googlesource.com/platform/frameworks/base/+/cd824ef/packages/Shell/Android
Manifest.xml , packages/Shell/AndroidManifest.xml, lines 52-58 QUOTE: <uses-permission
android:name="android.permission.WRITE_SECURE_SETTINGS" /> READ: 5 Dec 2026
(UTC), Gitiles file view CHECKED BY: GpuService::doDump line 176 explicitly permitting uid ==
AID_SHELL AGAINST: Device-owner enterprise restrictions can block settings mutations on
managed devices, though consumer unlocked SM-F966U1 has no such restriction documented.
LABEL: [lead] CONFIDENCE: LOW, downgraded in self-audit because cd824ef is a 7-character
commit hash rather than a 40-character pin.
ID: G16 CLAIM: In services/gpuservice/GpuService.cpp (unpinned main branch, blob
fadb1fd4269bc6dff8c08c099389e11b9c5171ad, lines 169–221 and 250–260),
GpuService::doDump permits AID_SHELL, handles --gpustats and --gpudriverinfo, and
dumpGameDriverInfo prints "Stable Game Driver: %s\n" (ro.gfx.driver.0) and "Pre-release
Game Driver: %s\n" (ro.gfx.driver.1). STATUS: VERIFIED WITH CAVEAT ABOUT:
platform/frameworks/native unpinned main branch (blob
fadb1fd4269bc6dff8c08c099389e11b9c5171ad); caveat: not verified at android-16.0.0_r2.
SOURCE:
https://android.googlesource.com/platform/frameworks/native/+/main/services/gpuservice/GpuS
ervice.cpp , services/gpuservice/GpuService.cpp, lines 250-260 QUOTE: StringAppendF(result,
"Pre-release Game Driver: %s\n", preReleaseGameDriver); READ: 5 Dec 2026 (UTC), Gitiles
file view with line numbers CHECKED BY: GraphicsEnvironment.java property names
ro.gfx.driver.0 and ro.gfx.driver.1 AGAINST: none found after searching
android.googlesource.com/platform/frameworks/native LABEL: [lead] CONFIDENCE: LOW,
downgraded in self-audit because main is not a valid commit pin under Section 5.
ID: G17 CLAIM: In services/gpuservice/tests/unittests/GpuStatsTest.cpp (commit
cbb331be5dfb4b7bdfcd67ece7c26bc8e7db09f1), GpuStats --gpustats output formats global
driver entries with "driverPackageName = ", "driverVersionName = ", "driverVersionCode = ",
and "driverBuildTime = ", while per-app entries format "appPackageName = " and
"driverVersionCode = " (0 for system driver, or the package versionCode for an updatable
driver). STATUS: VERIFIED WITH CAVEAT ABOUT: platform/frameworks/native commit
cbb331be5dfb4b7bdfcd67ece7c26bc8e7db09f1; caveat: refines P4 because per-app blocks
identify the loaded driver via driverVersionCode rather than repeating driverPackageName.
SOURCE:
https://android.googlesource.com/platform/frameworks/native/+/cbb331be5dfb4b7bdfcd67ece7c
26bc8e7db09f1/services/gpuservice/tests/unittests/GpuStatsTest.cpp ,
services/gpuservice/tests/unittests/GpuStatsTest.cpp, lines null QUOTE: "driverPackageName =
" READ: 5 Dec 2026 (UTC), Gitiles commit diff view CHECKED BY: GpuService.cpp
setGpuStats passing driverPackageName, driverVersionName, driverVersionCode,
driverBuildTime, and appPackageName into mGpuStats->insertDriverStats AGAINST: none
found after searching android.googlesource.com/platform/frameworks/native LABEL: [doc]
CONFIDENCE: LOW, downgraded in self-audit because diff line numbers were elided and
GpuStats.cpp at android-16.0.0_r2 could not be opened.
ID: G18 CLAIM: A third-party source walkthrough of AOSP android-17.0.0_r1
(wiki.androidperformance.com) reports that Android 17 changed
GraphicBufferMapper::preloadHal() in Zygote so devices with requireMapper4() (API >= 36)
preload only Gralloc4Mapper and Gralloc5Mapper (plus flag-gated perfetto_framework_jni
preloading in ZygoteInit), while documenting no GraphicsEnvironment updatable-driver
changes. STATUS: VERIFIED WITH CAVEAT ABOUT: Third-party analysis comparing Android
14–16 with android-17.0.0_r1; caveat: not re-read in android-17.0.0_r1 raw C++/Java files, and
the opened chapter did not cover GraphicsEnvironment. SOURCE:
https://wiki.androidperformance.com/part1-fundamentals/ch01-architecture/03-boot-zygote-grap
hics-preload.html , web page section on Zygote graphics preload, lines null QUOTE:
Gralloc4Mapper::preload(); READ: 5 Dec 2026 (UTC), web page view CHECKED BY: none
found on opened AOSP android-17.0.0_r1 files AGAINST: none found after searching
android.googlesource.com LABEL: [report] CONFIDENCE: MEDIUM, because the page was
opened and quoted directly without a second primary AOSP check at android-17.0.0_r1.
ID: G19 CLAIM: In the opened XDA thread for a US Galaxy Z Fold 7 system-properties dump
(SM-F966U, codename q7q, board sun, Android 16 SDK 36, build BP2A.250605.031.A3,
firmware F966USQS8AZB6), neither ro.gfx.driver.0 nor ro.gfx.driver.1 appeared in the opened
page text. STATUS: NOT FOUND ABOUT: Another owner's SM-F966U firmware
F966USQS8AZB6 (built 13 Feb 2026 KST, BP2A.250605.031.A3) on XDA. SOURCE:
https://xdaforums.com/t/request-galaxy-z-fold-7-system-props-dump-no-root-needed.4781263/ ,
web forum thread page, lines null QUOTE: READ: 5 Dec 2026 (UTC), forum web page view
CHECKED BY: none found AGAINST: Search snippets for the same URL indexed
"[ro.gfx.driver.0]: [com.samsung.gamedriver.sm8750] [ro.gfx.driver.1]:
[com.qualcomm.qti.gpudrivers.sun.api35]" (likely in a reply or attachment not shown in the
opened view, excluded under Section 8). LABEL: [report] CONFIDENCE: MEDIUM, because
the thread's main post was opened directly and lacked those two properties in the visible text.
ID: G20 CLAIM: Contrary to P1's claim that BAYTON lists com.samsung.gamedriver.sm8750 as
"version 16.0.00.0, 0.0 MB (an empty placeholder)", BAYTON's Android System App Database
contains seven columns with no version or size fields, recording App Name ("Samsung SM8750
GameDriver"), Package Name ("com.samsung.gamedriver.sm8750"), Manufacturer
("Samsung"), Device Models ("SM-S931B, SM-S936B, SM-F966W, SM-S937B, SM-S938B"),
API Versions ("36, 37, 35"), and Launcher status ("False"). STATUS: CONTRADICTED ABOUT:
com.samsung.gamedriver.sm8750 entry in BAYTON Android System App Database (covering
Canadian Fold 7 SM-F966W and Galaxy S25 models SM-S931B/S936B/S937B/S938B across
API 35–37). SOURCE: https://bayton.org/android/android-system-app-database/ , web table
row for com.samsung.gamedriver.sm8750, lines null QUOTE:
com.samsung.gamedriver.sm8750 READ: 5 Dec 2026 (UTC), system-app database web page
CHECKED BY: APKMirror metadata for com.samsung.gamedriver.sm8850 (showing 16.0.00.0
and 12.79 KB come from Samsung APK metadata rather than BAYTON) AGAINST: none found;
BAYTON's seven-column schema was verified directly on the opened page LABEL: [report]
CONFIDENCE: HIGH, because both BAYTON's table schema and the
com.samsung.gamedriver.sm8750 row were opened and verified against APKMirror metadata.
ID: G21 CLAIM: BAYTON's opened Android System App Database lists Qualcomm's
preinstalled "Adreno Graphics Drivers" siblings across Snapdragon generations—including
com.qualcomm.qti.gpudrivers.canoe.api36 (SM-F971B, SM-S948U, API 37, 36),
com.qualcomm.qti.gpudrivers.pineapple.api34 (SM-S928B, SM-S928U1, SM-S921U, API 36,
35), and com.qualcomm.qti.gpudrivers.kalama.api33 (SM-X716B, SM-X910, API 35, 36,
34)—whereas com.qualcomm.qti.gpudrivers.sun.api35 fell outside the opened table excerpt.
STATUS: VERIFIED WITH CAVEAT ABOUT: com.qualcomm.qti.gpudrivers.* entries in BAYTON
Android System App Database; caveat: sibling packages were read directly on the opened
page, whereas sun.api35 appeared only in un-opened search snippets. SOURCE:
https://bayton.org/android/android-system-app-database/ , web table rows for Adreno Graphics
Drivers, lines null QUOTE: com.qualcomm.qti.gpudrivers.canoe.api36 READ: 5 Dec 2026
(UTC), system-app database web page CHECKED BY: Godot issue #124406 independently
confirming com.qualcomm.qti.gpudrivers.kalama.api33 on Samsung SM8550 devices AGAINST:
sun.api35 itself was truncated when browsing bayton.org and is therefore listed under NOT
VERIFIED LABEL: [report] CONFIDENCE: MEDIUM, because the sibling rows were read
directly on bayton.org while the sun.api35 row was truncated in the page viewer.
ID: G22 CLAIM: APKMirror listing metadata for Samsung's Android 16 GameDriver package
com.samsung.gamedriver.sm8850 (from Galaxy S26 SM-S942U firmware S942USQU1AZCF,
uploaded 30 Aug 2026 21:38 UTC) shows version 16.0.00.0 (version code 1600000000), size
12.79 KB (13,101 bytes), min/target SDK 36 (Android 16), and nodpi with no native CPU ABIs,
confirming Samsung's Android 16 GameDriver APK is a tiny placeholder stub. STATUS:
VERIFIED ABOUT: com.samsung.gamedriver.sm8850 v16.0.00.0 on Samsung Galaxy S26
(SM8850, Android 16); other hardware, not known to be identical to SM-F966U1. SOURCE:
https://www.apkmirror.com/apk/samsung-electronics-co-ltd/samsung-sm8850-gamedriver/sams
ung-sm8850-gamedriver-16-0-00-0-release/samsung-sm8850-gamedriver-16-0-00-0-android-ap
k-download/ , APK listing metadata page, lines null QUOTE: 12.79 KB (13,101 bytes) READ: 5
Dec 2026 (UTC), APKMirror listing page (metadata only; no APK downloaded) CHECKED BY:
Godot issue #124406 confirming Samsung's com.samsung.gamedriver.* preinstalls are empty
stubs AGAINST: In 2020 only, Samsung shipped full-sized GameDriver packages on Google
Play for Galaxy S20/Note20 LABEL: [other] CONFIDENCE: HIGH, because the opened
APKMirror metadata and Godot developer inspection independently confirm Samsung's stub
GameDriver pattern.
ID: G23 CLAIM: Samsung's standalone Google Play Store GPU driver package for Snapdragon,
GameDriver - Adreno (S20/N20) (com.samsung.gamedriver.S11Adreno650), was last updated
Dec 7, 2020 (reported launched on Google Play Store and Samsung Galaxy Store for Galaxy
S20 and Note 20 devices by 9to5Google on Dec 11 2020), and neither
com.samsung.gamedriver.sm8750 nor com.qualcomm.qti.gpudrivers.sun.api35 appears on
Google Play. STATUS: VERIFIED WITH CAVEAT ABOUT:
com.samsung.gamedriver.S11Adreno650 on Google Play; caveat: Google Play and 9to5Google
(11 Dec 2020) were opened and verified, whereas SamMobile's 11 Dec 2020 article named in
P1 was not opened. SOURCE:
https://play.google.com/store/apps/details?id=com.samsung.gamedriver.S11Adreno650 ,
Google Play Store listing page, lines null QUOTE: Game drivers to enable best gaming
experience with improved graphics performance on Galaxy devices READ: 5 Dec 2026 (UTC),
official Google Play listing page CHECKED BY:
https://9to5google.com/2020/12/11/samsung-gamedriver-app-launches-to-boost-gaming-perfor
mance-on-select-galaxy-devices/ AGAINST: none found after searching play.google.com and
galaxystore.samsung.com LABEL: [vendor] CONFIDENCE: HIGH, because Samsung's official
Play Store listing and 9to5Google's launch report were both opened directly.
ID: G24 CLAIM: Qualcomm's official Adreno GPU product page
(https://www.qualcomm.com/processors/adreno) contains no statement offering Google Play
Store or Galaxy Store GPU driver updates for the Snapdragon 8 Elite generation and does not
name the Galaxy Z Fold 7. STATUS: NOT FOUND ABOUT: Qualcomm official Adreno product
page checked on 5 Dec 2026 UTC. SOURCE: https://www.qualcomm.com/processors/adreno ,
official vendor product page, lines null QUOTE: READ: 5 Dec 2026 (UTC), official Qualcomm
web page CHECKED BY: Google Play Store searches finding no Qualcomm gpudrivers listing
AGAINST: Search snippets show a two-word feature bullet "Updatable GPU drivers" and 2020
Play Store press releases on qualcomm.com, with no Snapdragon 8 Elite Play Store program.
LABEL: [vendor] CONFIDENCE: MEDIUM, because qualcomm.com/processors/adreno was
opened directly while other Qualcomm blog results were seen only in search snippets.
ID: G25 CLAIM: In Godot Engine issue #124406 (updated 27 Nov 2026), a developer inspection
on a Samsung Snapdragon 8 Gen 2 (SM8550) phone reported that both
com.samsung.gamedriver.sm8550 and com.qualcomm.qti.gpudrivers.kalama.api33 are stubs,
preventing per-app driver preferences from switching away from the default vendor firmware
driver (0676.77.1). STATUS: VERIFIED ABOUT: Samsung Snapdragon 8 Gen 2 (SM8550 /
kalama) device running firmware driver 0676.77.1; other hardware, not SM-F966U1. SOURCE:
https://github.com/godotengine/godot/issues/124406 , GitHub issue page, lines null QUOTE:
com.qualcomm.qti.gpudrivers.kalama.api33 READ: 5 Dec 2026 (UTC), GitHub issue view
CHECKED BY: APKMirror metadata for com.samsung.gamedriver.sm8850 (12.79 KB stub) and
AOSP chooseDriver silent fallback AGAINST: none found after searching github.com LABEL:
[other] CONFIDENCE: HIGH, because the opened developer issue agrees with both Samsung's
stub APK metadata and AOSP's fallback code.
ID: G26 CLAIM: The StevenMXZ/Adreno-Tools-Drivers releases page distributes user-space
Adreno A8xx Qualcomm driver archives v891.17 (24 Nov 2026), v891.14 (6 Nov 2026), v891.11
(23 Oct 2026, extracted from Xiaomi sources), and v891.7 (5 Oct 2026, extracted from Honor
firmware), while v886.6 (24 Nov 2026) is explicitly for Adreno A7xx rather than A8xx. STATUS:
VERIFIED ABOUT: Community AdrenoTools .zip driver releases on GitHub (not installed on
Fold 7 firmware by default). SOURCE:
https://github.com/StevenMXZ/Adreno-Tools-Drivers/releases , GitHub releases listing page,
lines null QUOTE: Qualcomm Driver v886.6 for Adreno A7xx (android 13 or newer). READ: 5
Dec 2026 (UTC), GitHub releases web page (release notes only; no binary assets downloaded)
CHECKED BY: Matches starting claim P3's release dates (6 Nov 2026 for 891.14, 24 Nov 2026
for 891.17) and A7xx label for 886.6 AGAINST: none found after searching github.com LABEL:
[report] CONFIDENCE: HIGH, because release titles, tags, dates, provenance notes, and GPU
targets were read directly on the Releases page.
ID: G27 CLAIM: In yassinsolim/aw-recomp#18 (updated 4 Dec 2026), Qualcomm Adreno
Vulkan driver 512.842.6 (qualcomm-842.6-k11mch1, loaded via adrenotools on Adreno 840)
reports Driver Build 957cf69fc5, Iab8da11f92, 1756381958, internal build Date 08/28/25 (28 Aug
2025), Compiler Version E031.50.19.01, and Vulkan 1.4.295. STATUS: VERIFIED WITH
CAVEAT ABOUT: Qualcomm driver 512.842.6 loaded via adrenotools on Adreno 840 (device
0x44050A31); caveat: corrects P3's "27 Oct 2025" date, which reflects late-October 2025
community GitHub uploads rather than Qualcomm's 28 Aug 2025 build date. SOURCE:
https://github.com/yassinsolim/aw-recomp/issues/18 , GitHub issue log output, lines null
QUOTE: 957cf69fc5, Iab8da11f92, 1756381958 READ: 5 Dec 2026 (UTC), GitHub issue page
CHECKED BY: Unix epoch timestamp 1756381958 inside the build string converts to 28 Aug
2025 11:52:38 UTC, matching Date: 08/28/25 AGAINST: Search snippets show community
re-upload dates of 30 Sep – 26 Oct 2025 on GitHub driver archives. LABEL: [other]
CONFIDENCE: HIGH, because the verbatim driver self-test log and embedded Unix timestamp
independently agree.
ID: G28 CLAIM: In sabamdarif/termux-desktop#235, a Galaxy Z Fold 7 (fold7) user running
unpacked adreno-driver-842.8.zip (Bionic libc.so-linked user-space libraries) in Termux
configured its Vulkan ICD JSON with api_version "1.4.318". STATUS: VERIFIED ABOUT:
User-space Termux/VirGL setup using adreno-driver-842.8.zip on another owner's Galaxy Z
Fold 7 (model and firmware unspecified); not loaded via ro.gfx.driver.1. SOURCE:
https://github.com/sabamdarif/termux-desktop/issues/235 , GitHub issue page, lines null
QUOTE: adreno-driver-842.8.zip READ: 5 Dec 2026 (UTC), GitHub issue page CHECKED BY:
Sits chronologically and numerically between 512.842.6 (Vulkan 1.4.295) and 512.891.7 (Vulkan
1.4.351) AGAINST: The ICD api_version in a user-written JSON file reflects the JSON manifest
rather than vkGetPhysicalDeviceProperties directly. LABEL: [report] CONFIDENCE: MEDIUM,
because the issue was opened directly, though the ICD JSON is user-configured rather than a
raw vulkaninfo dump.
ID: G29 CLAIM: In sargunv/orbis#23, a Samsung Galaxy Z Fold 7 (Snapdragon 8 Elite, Adreno
830) reported Qualcomm Vulkan driver version 0800.64.8, build hash 0603ba43d2, and shader
compiler E031.47.18.56. STATUS: VERIFIED WITH CAVEAT ABOUT: Another owner's
Samsung Galaxy Z Fold 7 running driver 0800.64.8 (build 0603ba43d2, model/firmware
unspecified); caveat: confirms Fold 7, build hash, version, and compiler, without stating "One UI
9" or "June 2026". SOURCE: https://github.com/sargunv/orbis/issues/23 , GitHub issue page,
lines null QUOTE: Qualcomm build 0603ba43d2 READ: 5 Dec 2026 (UTC), GitHub issue page
CHECKED BY: Matches build hash 0603ba43d2 and version 0800.64.8 in starting claim P3
AGAINST: none found after searching github.com LABEL: [report] CONFIDENCE: MEDIUM,
because the issue was opened directly with no second opened page confirming the One UI 9
firmware label.
ID: G30 CLAIM: In eden-emulator/Issue-Reports#798, system firmware driver Qualcomm
512.891.7 (on a vivo iQOO 16 V2606A, SM8975, Adreno 850, Android API 37) reports Vulkan
1.4.351. STATUS: VERIFIED WITH CAVEAT ABOUT: Qualcomm 512.891.7 firmware driver on
Adreno 850 (SM8975, Android API 37); caveat: indicates Qualcomm's 891.x branch implements
Vulkan 1.4.351 rather than P3's "Vulkan 1.3.351", while direct vulkaninfo headers for 891.14 and
891.17 were not found on opened pages. SOURCE:
https://github.com/eden-emulator/Issue-Reports/issues/798 , GitHub issue page, lines null
QUOTE: Vulkan 1.4.351 READ: 5 Dec 2026 (UTC), GitHub issue page CHECKED BY:
Qualcomm 512.842.6 already reported Vulkan 1.4.295 in August 2025 AGAINST: An app
requesting VK_API_VERSION_1_3 or misformatting major.minor could print 1.3.351, and
891.14 itself was not opened in a raw vulkaninfo log. LABEL: [other] CONFIDENCE: MEDIUM,
because 512.891.7's Vulkan 1.4.351 report was read directly while 891.14's own header was
not opened.
ID: G31 CLAIM: Across all opened repositories, system-app databases, and issue trackers
(StevenMXZ/Adreno-Tools-Drivers, BAYTON, godot#124406, aw-recomp#18,
Issue-Reports#798, orbis#23, azahar#1559, onnxruntime#28899), no source ties any version of
com.qualcomm.qti.gpudrivers.sun.api35 to any Qualcomm Adreno driver build. STATUS: NOT
FOUND ABOUT: com.qualcomm.qti.gpudrivers.sun.api35 across opened public sources as of 5
Dec 2026. SOURCE: https://github.com/StevenMXZ/Adreno-Tools-Drivers/releases , GitHub
releases page, lines null QUOTE: READ: 5 Dec 2026 (UTC), searched
StevenMXZ/Adreno-Tools-Drivers, bayton.org, xdaforums.com, and github.com CHECKED BY:
Godot issue #124406 confirming Samsung's preinstalled com.qualcomm.qti.gpudrivers.* sibling
is an empty stub AGAINST: none found; an un-opened Realme dump search snippet lists
sun.api35.apk at 8,503 bytes (~8.3 KB), consistent with an empty stub. LABEL: [report]
CONFIDENCE: HIGH, because opened Adreno driver repositories identify third-party OEM
extractions rather than sun.api35.
ID: G32 CLAIM: FauxVkDB's home page (https://fauxvkdb.canonspike.com/) lists SM8750
Adreno 830 reports for Samsung Galaxy S25, S25+, and S25 Ultra (up to 5 drivers and 11
reports, latest 4 Dec 2026 UTC) with no Galaxy Z Fold 7 entry, while
https://fauxvkdb.canonspike.com/support could not be opened due to client-side rendering.
STATUS: COULD NOT OPEN ABOUT: SM8750 / Adreno 830 entries on FauxVkDB (Samsung
Galaxy S25, S25+, S25 Ultra) as of 4–5 Dec 2026 UTC. SOURCE:
https://fauxvkdb.canonspike.com/support , web application page, lines null QUOTE: READ: 5
Dec 2026 (UTC), attempted web view; client-side page returned "The information you have
requested is unavailable in the document." CHECKED BY: https://fauxvkdb.canonspike.com/
(index page opened and read, confirming S25/S25+/S25 Ultra rows and absence of Fold 7)
AGAINST: none found LABEL: [8E] CONFIDENCE: LOW, because the per-driver extension
columns inside FauxVkDB could not be opened.
ID: G33 CLAIM: Across all opened pages (FauxVkDB, godot#124406,
xdaforums.com/t/...4781263, onnxruntime#28899, azahar#1559, orbis#23,
termux-desktop#235), no developer or owner report on Android 15 to 17 documents a Galaxy Z
Fold 7 or any Snapdragon 8 Elite phone loading a non-system GPU driver through Android's
ro.gfx.driver.1 or ro.gfx.driver.0 updatable-driver slot. STATUS: NOT FOUND ABOUT: Android
15–17 updatable/pre-release GPU driver slot usage on Snapdragon 8 Elite and Galaxy Z Fold 7
as of 5 Dec 2026. SOURCE: https://fauxvkdb.canonspike.com/ , web database index page,
lines null QUOTE: READ: 5 Dec 2026 (UTC), searched FauxVkDB, GitHub issues, and XDA
CHECKED BY: Godot issue #124406 showing Samsung's updatable driver packages are stubs
that fall back to the system driver AGAINST: Un-opened forum/Reddit snippets instruct users to
write updatable_driver_prerelease_opt_in_apps via SetEdit without verifying any loaded driver.
LABEL: [report] CONFIDENCE: HIGH, because both the AOSP manifest gate and Samsung's
stub APK design explain the absence of verified load reports.
ID: G34 CLAIM: Neither com.qualcomm.qti.gpudrivers.sun.api35 nor
com.samsung.gamedriver.sm8750 has an official public store listing with standalone licence
terms, while Samsung's GameDriver - Adreno (S20/N20) Google Play listing links only Google
Play Terms of Service (binding Play Store users). STATUS: VERIFIED WITH CAVEAT ABOUT:
Public listing terms checked on play.google.com and qualcomm.com as of 5 Dec 2026; caveat:
preinstalled firmware files on SM-F966U1 are governed by on-device Samsung/Qualcomm
firmware EULAs rather than a store page. SOURCE:
https://play.google.com/store/apps/details?id=com.samsung.gamedriver.S11Adreno650 ,
Google Play Store listing page, lines null QUOTE: Terms of Service READ: 5 Dec 2026 (UTC),
official Google Play listing page CHECKED BY: https://www.qualcomm.com/processors/adreno
(showing no standalone Android driver package licence text) AGAINST: none found after
searching play.google.com and qualcomm.com LABEL: [vendor] CONFIDENCE: MEDIUM,
because the Play Store and Qualcomm web pages were opened directly while on-device
firmware EULAs cannot be read off-device. === END FILE ===
=== FILE: P3-qualcomm-gpu-driver-package/claims.jsonl ===
{"id":"G1","status":"VERIFIED","label":"[doc]","confidence":"HIGH","host":"web","repo":null,"ref":n
ull,"path":null,"line_start":null,"line_end":null,"quote":"BP2A.250605.031.A3","url":"https://source.
android.com/docs/setup/reference/build-numbers","read_utc":"5 Dec 2026","about":"AOSP build
BP2A.250605.031.A3 (tag android-16.0.0_r2, pointing to
99b01a65cc4c104933788b3143285ab6bae65827 in platform/frameworks/base), matching
SM-F966U1 firmware F966U1UES5AYJ3."}
{"id":"G2","status":"VERIFIED","label":"[doc]","confidence":"HIGH","host":"web","repo":null,"ref":n
ull,"path":null,"line_start":null,"line_end":null,"quote":"Merge cherrypicks of
['googleplex-android-review.googlesource.com/33419866'] into
25Q2-release.","url":"https://android.googlesource.com/platform/frameworks/base/+/android-16.
0.0_r2","read_utc":"5 Dec 2026","about":"platform/frameworks/base tag android-16.0.0_r2 (tag
hash 2a3d886f9fbc48e938b3d98f30bae9a6770e5887, commit
99b01a65cc4c104933788b3143285ab6bae65827), matching BP2A.250605.031.A3 on
SM-F966U1."}
{"id":"G3","status":"VERIFIED","label":"[doc]","confidence":"HIGH","host":"web","repo":null,"ref":n
ull,"path":null,"line_start":null,"line_end":null,"quote":"Version bump to CP2A.260605.016
[core/build_id.mk]","url":"https://android.googlesource.com/platform/build/+/refs/tags/android-17.
0.0_r1","read_utc":"5 Dec 2026","about":"platform/build tag android-17.0.0_r1 (tag hash
2868938810740549bb85d727e0a5084e0210fcfa, commit
5ce6f787337d0223710bf7d4a16dbe6d2a35f777); not known to be what SM-F966U1 runs."}
{"id":"G4","status":"VERIFIED","label":"[doc]","confidence":"HIGH","host":"web","repo":null,"ref":n
ull,"path":null,"line_start":null,"line_end":null,"quote":"Merge cherrypicks of
['googleplex-android-review.googlesource.com/40009846'] into
26Q2-release.","url":"https://android.googlesource.com/platform/frameworks/base/+/android-17.
0.0_r1","read_utc":"5 Dec 2026","about":"platform/frameworks/base tag android-17.0.0_r1 (tag
hash 23149ba144e850fe494a91ffa13f8019455c0804, commit
94b4c163b7dfe5ce3607f7bb8456f9573f7de57d); not known to be what SM-F966U1 runs."}
{"id":"G5","status":"COULD NOT
OPEN","label":"[doc]","confidence":"LOW","host":"web","repo":null,"ref":null,"path":null,"line_start
":null,"line_end":null,"quote":"","url":"https://android.googlesource.com/platform/frameworks/base
/+/HEAD/core/java/android/os/GraphicsEnvironment.java","read_utc":"5 Dec
2026","about":"platform/frameworks/base tag android-16.0.0_r2
(99b01a65cc4c104933788b3143285ab6bae65827) and tag android-17.0.0_r1
(94b4c163b7dfe5ce3607f7bb8456f9573f7de57d)."} {"id":"G6","status":"COULD NOT
OPEN","label":"[doc]","confidence":"LOW","host":"web","repo":null,"ref":null,"path":null,"line_start
":null,"line_end":null,"quote":"","url":"https://android.googlesource.com/platform/frameworks/nativ
e/+/master/libs/graphicsenv/GraphicsEnv.cpp","read_utc":"5 Dec
2026","about":"platform/frameworks/native and platform/packages/apps/Settings at tags
android-16.0.0_r2 and android-17.0.0_r1."} {"id":"G7","status":"VERIFIED WITH
CAVEAT","label":"[lead]","confidence":"LOW","host":"web","repo":null,"ref":null,"path":null,"line_s
tart":null,"line_end":null,"quote":"ro.gfx.driver.1","url":"https://android.googlesource.com/platform/
frameworks/base/+/b27fecd0ffb3/core/java/android/os/GraphicsEnvironment.java","read_utc":"5
Dec 2026","about":"platform/frameworks/base short commit b27fecd0ffb3 (blob
92be4c0c7dc303e0b766e0190f67c341c40fafdc); not known to be identical in line numbers to
android-16.0.0_r2."}
{"id":"G8","status":"VERIFIED","label":"[doc]","confidence":"HIGH","host":"web","repo":null,"ref":n
ull,"path":null,"line_start":null,"line_end":null,"quote":"com.android.graphics.developerdriver.enab
le","url":"https://developer.android.com/agi/start","read_utc":"5 Dec 2026","about":"Official
Android GPU Inspector documentation updated 19 May 2026 UTC; applies to Android
updatable/beta GPU drivers."} {"id":"G9","status":"VERIFIED WITH
CAVEAT","label":"[lead]","confidence":"LOW","host":"web","repo":null,"ref":null,"path":null,"line_s
tart":null,"line_end":null,"quote":"if (ai.isPrivilegedApp() |
| (ai.isSystemApp() &&
!ai.isUpdatedSystemApp()))","url":"https://android.googlesource.com/platform/frameworks/base/
+/b27fecd0ffb3/core/java/android/os/GraphicsEnvironment.java","read_utc":"5 Dec
2026","about":"platform/frameworks/base short commit b27fecd0ffb3 (blob
92be4c0c7dc303e0b766e0190f67c341c40fafdc); not known to be identical to what the phone
runs."} {"id":"G10","status":"VERIFIED WITH
CAVEAT","label":"[lead]","confidence":"LOW","host":"web","repo":null,"ref":null,"path":null,"line_s
tart":null,"line_end":null,"quote":"(ai.metaData != null &&
ai.metaData.getBoolean(METADATA_DEVELOPER_DRIVER_ENABLE)) |
|
isDebuggable()","url":"https://android.googlesource.com/platform/frameworks/base/+/b27fecd0ff
b3/core/java/android/os/GraphicsEnvironment.java","read_utc":"5 Dec
2026","about":"platform/frameworks/base short commit b27fecd0ffb3 (blob
92be4c0c7dc303e0b766e0190f67c341c40fafdc); not known to be identical to what the phone
runs."} {"id":"G11","status":"VERIFIED WITH
CAVEAT","label":"[lead]","confidence":"LOW","host":"web","repo":null,"ref":null,"path":null,"line_s
tart":null,"line_end":null,"quote":"App opts in for updatable prerelease
driver.","url":"https://android.googlesource.com/platform/frameworks/base/+/b27fecd0ffb3/core/ja
va/android/os/GraphicsEnvironment.java","read_utc":"5 Dec
2026","about":"platform/frameworks/base short commit b27fecd0ffb3 (blob
92be4c0c7dc303e0b766e0190f67c341c40fafdc); not known to be identical to what the phone
runs."} {"id":"G12","status":"VERIFIED WITH
CAVEAT","label":"[lead]","confidence":"LOW","host":"web","repo":null,"ref":null,"path":null,"line_s
tart":null,"line_end":null,"quote":"pm.getPackageInfo(driverPackageName,
PackageManager.MATCH_SYSTEM_ONLY |
PackageManager.GET_META_DATA)","url":"https://android.googlesource.com/platform/framew
orks/base/+/b27fecd0ffb3/core/java/android/os/GraphicsEnvironment.java","read_utc":"5 Dec
2026","about":"platform/frameworks/base short commit b27fecd0ffb3 (blob
92be4c0c7dc303e0b766e0190f67c341c40fafdc); not known to be identical to what the phone
runs."} {"id":"G13","status":"VERIFIED WITH
CAVEAT","label":"[lead]","confidence":"LOW","host":"web","repo":null,"ref":null,"path":null,"line_s
tart":null,"line_end":null,"quote":"Failed to link sphal
namespace[%s]","url":"https://android.googlesource.com/platform/frameworks/native/+/master/li
bs/graphicsenv/GraphicsEnv.cpp","read_utc":"5 Dec 2026","about":"platform/frameworks/native
unpinned main branch (blob 4874dbde9ca65196584d4d22ece6cca6af3d7ded); not known to be
what the phone runs."} {"id":"G14","status":"VERIFIED WITH
CAVEAT","label":"[doc]","confidence":"LOW","host":"googlesource","repo":"platform/frameworks/
base","ref":"97e5130234bcdc1c4a705be4e548302934499bd4","path":"packages/SettingsProvid
er/src/com/android/providers/settings/SettingsProvider.java","line_start":null,"line_end":null,"quot
e":"Global settings are stored under the device
owner.","url":"https://android.googlesource.com/platform/frameworks/base/+/97e5130234bcdc1c
4a705be4e548302934499bd4/packages/SettingsProvider/src/com/android/providers/settings/Se
ttingsProvider.java","read_utc":"5 Dec 2026","about":"platform/frameworks/base commit
97e5130234bcdc1c4a705be4e548302934499bd4; not known to be identical in line numbers to
what the phone runs."} {"id":"G15","status":"VERIFIED WITH
CAVEAT","label":"[lead]","confidence":"LOW","host":"web","repo":null,"ref":null,"path":null,"line_s
tart":null,"line_end":null,"quote":"<uses-permission
android:name="android.permission.WRITE_SECURE_SETTINGS"
/>","url":"https://android.googlesource.com/platform/frameworks/base/+/cd824ef/packages/Shell/
AndroidManifest.xml","read_utc":"5 Dec 2026","about":"platform/frameworks/base short commit
cd824ef; not known to be identical to what the phone runs."} {"id":"G16","status":"VERIFIED
WITH
CAVEAT","label":"[lead]","confidence":"LOW","host":"web","repo":null,"ref":null,"path":null,"line_s
tart":null,"line_end":null,"quote":"StringAppendF(result, "Pre-release Game Driver: %s\n",
preReleaseGameDriver);","url":"https://android.googlesource.com/platform/frameworks/native/+/
main/services/gpuservice/GpuService.cpp","read_utc":"5 Dec
2026","about":"platform/frameworks/native unpinned main branch (blob
fadb1fd4269bc6dff8c08c099389e11b9c5171ad); not known to be what the phone runs."}
{"id":"G17","status":"VERIFIED WITH
CAVEAT","label":"[doc]","confidence":"LOW","host":"googlesource","repo":"platform/frameworks/
native","ref":"cbb331be5dfb4b7bdfcd67ece7c26bc8e7db09f1","path":"services/gpuservice/tests/
unittests/GpuStatsTest.cpp","line_start":null,"line_end":null,"quote":""driverPackageName =
"","url":"https://android.googlesource.com/platform/frameworks/native/+/cbb331be5dfb4b7bdfcd
67ece7c26bc8e7db09f1/services/gpuservice/tests/unittests/GpuStatsTest.cpp","read_utc":"5
Dec 2026","about":"platform/frameworks/native commit
cbb331be5dfb4b7bdfcd67ece7c26bc8e7db09f1; not known to be identical to what the phone
runs."} {"id":"G18","status":"VERIFIED WITH
CAVEAT","label":"[report]","confidence":"MEDIUM","host":"web","repo":null,"ref":null,"path":null,"l
ine_start":null,"line_end":null,"quote":"Gralloc4Mapper::preload();","url":"https://wiki.androidperfo
rmance.com/part1-fundamentals/ch01-architecture/03-boot-zygote-graphics-preload.html","read
_utc":"5 Dec 2026","about":"Third-party analysis of AOSP android-17.0.0_r1 vs Android 14-16;
not known to be what the phone runs."} {"id":"G19","status":"NOT
FOUND","label":"[report]","confidence":"MEDIUM","host":"web","repo":null,"ref":null,"path":null,"li
ne_start":null,"line_end":null,"quote":"","url":"https://xdaforums.com/t/request-galaxy-z-fold-7-sys
tem-props-dump-no-root-needed.4781263/","read_utc":"5 Dec 2026","about":"Another owner's
Samsung Galaxy Z Fold 7 SM-F966U running firmware F966USQS8AZB6
(BP2A.250605.031.A3); not known to be identical to F966U1UES5AYJ3."}
{"id":"G20","status":"CONTRADICTED","label":"[report]","confidence":"HIGH","host":"web","repo"
:null,"ref":null,"path":null,"line_start":null,"line_end":null,"quote":"com.samsung.gamedriver.sm87
50","url":"https://bayton.org/android/android-system-app-database/","read_utc":"5 Dec
2026","about":"BAYTON system-app database entry for com.samsung.gamedriver.sm8750 on
SM-F966W and SM-S931B/S936B/S937B/S938B; not known to be what SM-F966U1 runs."}
{"id":"G21","status":"VERIFIED WITH
CAVEAT","label":"[report]","confidence":"MEDIUM","host":"web","repo":null,"ref":null,"path":null,"l
ine_start":null,"line_end":null,"quote":"com.qualcomm.qti.gpudrivers.canoe.api36","url":"https://b
ayton.org/android/android-system-app-database/","read_utc":"5 Dec 2026","about":"BAYTON
system-app database entries for Qualcomm Adreno Graphics Drivers sibling packages; not
known to be what SM-F966U1 runs."}
{"id":"G22","status":"VERIFIED","label":"[other]","confidence":"HIGH","host":"web","repo":null,"ref
":null,"path":null,"line_start":null,"line_end":null,"quote":"12.79 KB (13,101
bytes)","url":"https://www.apkmirror.com/apk/samsung-electronics-co-ltd/samsung-sm8850-gam
edriver/samsung-sm8850-gamedriver-16-0-00-0-release/samsung-sm8850-gamedriver-16-0-00-
0-android-apk-download/","read_utc":"5 Dec 2026","about":"Samsung SM8850 GameDriver
16.0.00.0 from Galaxy S26 SM-S942U (Android 16); other hardware, not known to be what
SM-F966U1 runs."} {"id":"G23","status":"VERIFIED WITH
CAVEAT","label":"[vendor]","confidence":"HIGH","host":"web","repo":null,"ref":null,"path":null,"lin
e_start":null,"line_end":null,"quote":"Game drivers to enable best gaming experience with
improved graphics performance on Galaxy
devices","url":"https://play.google.com/store/apps/details?id=com.samsung.gamedriver.S11Adre
no650","read_utc":"5 Dec 2026","about":"Samsung GameDriver - Adreno (S20/N20)
com.samsung.gamedriver.S11Adreno650 updated Dec 7, 2020; not what SM-F966U1 runs."}
{"id":"G24","status":"NOT
FOUND","label":"[vendor]","confidence":"MEDIUM","host":"web","repo":null,"ref":null,"path":null,"
line_start":null,"line_end":null,"quote":"","url":"https://www.qualcomm.com/processors/adreno","r
ead_utc":"5 Dec 2026","about":"Qualcomm official Adreno product page as of 5 Dec 2026."}
{"id":"G25","status":"VERIFIED","label":"[other]","confidence":"HIGH","host":"web","repo":null,"ref
":null,"path":null,"line_start":null,"line_end":null,"quote":"com.qualcomm.qti.gpudrivers.kalama.ap
i33","url":"https://github.com/godotengine/godot/issues/124406","read_utc":"5 Dec
2026","about":"Samsung Snapdragon 8 Gen 2 (SM8550 / kalama) phone running firmware
driver 0676.77.1; other hardware, not SM-F966U1."}
{"id":"G26","status":"VERIFIED","label":"[report]","confidence":"HIGH","host":"web","repo":null,"re
f":null,"path":null,"line_start":null,"line_end":null,"quote":"Qualcomm Driver v886.6 for Adreno
A7xx (android 13 or
newer).","url":"https://github.com/StevenMXZ/Adreno-Tools-Drivers/releases","read_utc":"5 Dec
2026","about":"Community AdrenoTools driver archives (v891.17, v891.14, v891.11, v891.7,
v886.6) on GitHub; not known to be what the phone runs."} {"id":"G27","status":"VERIFIED
WITH
CAVEAT","label":"[other]","confidence":"HIGH","host":"web","repo":null,"ref":null,"path":null,"line_
start":null,"line_end":null,"quote":"957cf69fc5, Iab8da11f92,
1756381958","url":"https://github.com/yassinsolim/aw-recomp/issues/18","read_utc":"5 Dec
2026","about":"Qualcomm driver 512.842.6 loaded via adrenotools on Adreno 840; other
hardware, not known to be what the phone runs."}
{"id":"G28","status":"VERIFIED","label":"[report]","confidence":"MEDIUM","host":"web","repo":nul
l,"ref":null,"path":null,"line_start":null,"line_end":null,"quote":"adreno-driver-842.8.zip","url":"https:
//github.com/sabamdarif/termux-desktop/issues/235","read_utc":"5 Dec
2026","about":"adreno-driver-842.8.zip unpacked in Termux on another owner's Galaxy Z Fold 7
(model/firmware unspecified); not known to be what SM-F966U1 runs."}
{"id":"G29","status":"VERIFIED WITH
CAVEAT","label":"[report]","confidence":"MEDIUM","host":"web","repo":null,"ref":null,"path":null,"l
ine_start":null,"line_end":null,"quote":"Qualcomm build
0603ba43d2","url":"https://github.com/sargunv/orbis/issues/23","read_utc":"5 Dec
2026","about":"Another owner's Samsung Galaxy Z Fold 7 running driver 0800.64.8 (build
0603ba43d2, firmware unspecified); not what F966U1UES5AYJ3 runs (512.800.39)."}
{"id":"G30","status":"VERIFIED WITH
CAVEAT","label":"[other]","confidence":"MEDIUM","host":"web","repo":null,"ref":null,"path":null,"li
ne_start":null,"line_end":null,"quote":"Vulkan
1.4.351","url":"https://github.com/eden-emulator/Issue-Reports/issues/798","read_utc":"5 Dec
2026","about":"Qualcomm 512.891.7 firmware driver on vivo iQOO 16 V2606A (SM8975,
Adreno 850, Android API 37); other hardware, not known to be what the phone runs."}
{"id":"G31","status":"NOT
FOUND","label":"[report]","confidence":"HIGH","host":"web","repo":null,"ref":null,"path":null,"line_
start":null,"line_end":null,"quote":"","url":"https://github.com/StevenMXZ/Adreno-Tools-Drivers/rel
eases","read_utc":"5 Dec 2026","about":"com.qualcomm.qti.gpudrivers.sun.api35 across
opened public repositories and databases as of 5 Dec 2026."} {"id":"G32","status":"COULD NOT
OPEN","label":"[8E]","confidence":"LOW","host":"web","repo":null,"ref":null,"path":null,"line_start"
:null,"line_end":null,"quote":"","url":"https://fauxvkdb.canonspike.com/support","read_utc":"5 Dec
2026","about":"FauxVkDB Adreno 830 (SM8750) reports on Samsung Galaxy S25, S25+, and
S25 Ultra; not known to be what SM-F966U1 runs."} {"id":"G33","status":"NOT
FOUND","label":"[report]","confidence":"HIGH","host":"web","repo":null,"ref":null,"path":null,"line_
start":null,"line_end":null,"quote":"","url":"https://fauxvkdb.canonspike.com/","read_utc":"5 Dec
2026","about":"Opened Android 15-17 reports of updatable/pre-release GPU driver slot usage
on Snapdragon 8 Elite and Galaxy Z Fold 7 as of 5 Dec 2026."} {"id":"G34","status":"VERIFIED
WITH
CAVEAT","label":"[vendor]","confidence":"MEDIUM","host":"web","repo":null,"ref":null,"path":null,
"line_start":null,"line_end":null,"quote":"Terms of
Service","url":"https://play.google.com/store/apps/details?id=com.samsung.gamedriver.S11Adre
no650","read_utc":"5 Dec 2026","about":"Google Play Store GameDriver listing terms and
Qualcomm product page checked on 5 Dec 2026."} === END FILE ===
=== FILE: P3-qualcomm-gpu-driver-package/sources.md ===
Sources Opened and Failed (5 Dec 2026
UTC)
1. Sources Opened and Read (28 Unique URLs)
1.​ 5 Dec 2026 (UTC) — https://source.android.com/docs/setup/reference/build-numbers —
Codenames, Tags, and Build Numbers (AOSP Official Documentation) — Official build
table mapping BP2A.250605.031.A3 to android-16.0.0_r2 and CP2A.260605.016 to
android-17.0.0_r1; read as web page.
2.​ 5 Dec 2026 (UTC) —
https://android.googlesource.com/platform/frameworks/base/+/android-16.0.0_r2 —
platform/frameworks/base tag android-16.0.0_r2 — Gitiles tag summary resolving
android-16.0.0_r2 (2a3d886f9fbc48e938b3d98f30bae9a6770e5887) to commit
99b01a65cc4c104933788b3143285ab6bae65827; read as tag summary page.
3.​ 5 Dec 2026 (UTC) —
https://android.googlesource.com/platform/manifest/+/refs/tags/android-16.0.0_r2/default.
xml — platform/manifest default.xml at android-16.0.0_r2 — Manifest XML setting
<default revision="refs/tags/android-16.0.0_r2" ... />; read as Gitiles file view.
4.​ 5 Dec 2026 (UTC) —
https://android.googlesource.com/platform/build/+/refs/tags/android-17.0.0_r1 —
platform/build tag android-17.0.0_r1 — Gitiles tag summary
(2868938810740549bb85d727e0a5084e0210fcfa) resolving to commit
5ce6f787337d0223710bf7d4a16dbe6d2a35f777 (CP2A.260605.016); read as tag
summary page.
5.​ 5 Dec 2026 (UTC) —
https://android.googlesource.com/platform/frameworks/base/+/android-17.0.0_r1 —
platform/frameworks/base tag android-17.0.0_r1 — Gitiles tag summary
(23149ba144e850fe494a91ffa13f8019455c0804) resolving to commit
94b4c163b7dfe5ce3607f7bb8456f9573f7de57d; read as tag summary page.
6.​ 5 Dec 2026 (UTC) —
https://android.googlesource.com/platform/frameworks/base/+/b27fecd0ffb3/core/java/and
roid/os/GraphicsEnvironment.java — GraphicsEnvironment.java (blob
92be4c0c7dc303e0b766e0190f67c341c40fafdc) — AOSP Java implementation of
constants, chooseDriver, and chooseDriverInternal; read as Gitiles file view without line
numbers.
7.​ 5 Dec 2026 (UTC) —
https://android.googlesource.com/platform/frameworks/native/+/master/libs/graphicsenv/G
raphicsEnv.cpp — GraphicsEnv.cpp on main (blob
4874dbde9ca65196584d4d22ece6cca6af3d7ded) — Native C++ loader namespace
(isDebuggable, getDriverNamespace, linkDriverNamespaceLocked); read as Gitiles file
view without line numbers.
8.​ 5 Dec 2026 (UTC) —
https://android.googlesource.com/platform/frameworks/native/+/main/services/gpuservice/
GpuService.cpp — GpuService.cpp on main (blob
fadb1fd4269bc6dff8c08c099389e11b9c5171ad) — Native gpuservice (shellCommand
lines 152–167, doDump lines 169–221, dumpGameDriverInfo lines 250–260); read with
line numbers.
9.​ 5 Dec 2026 (UTC) —
https://android.googlesource.com/platform/frameworks/native/+/cbb331be5dfb4b7bdfcd67
ece7c26bc8e7db09f1%5E1..cbb331be5dfb4b7bdfcd67ece7c26bc8e7db09f1/ —
GpuStats.cpp and GpuStatsTest.cpp commit diff — 40-character commit diff showing
--gpustats dump output strings; read as diff view.
10.​5 Dec 2026 (UTC) —
https://android.googlesource.com/platform/frameworks/base/+/97e5130234bcdc1c4a705b
e4e548302934499bd4/packages/SettingsProvider/src/com/android/providers/settings/Sett
ingsProvider.java — SettingsProvider.java (blob
973d21c80616f6efdabad77ca26ee17df76a2cef) — 40-character commit file view on
Settings.Global permissions, multi-user storage, and reboot persistence; read without line
numbers.
11.​5 Dec 2026 (UTC) —
https://android.googlesource.com/platform/frameworks/base/+/cd824ef/packages/Shell/An
droidManifest.xml — Shell AndroidManifest.xml — Manifest granting
WRITE_SECURE_SETTINGS (line 52) and DUMP (line 58) to com.android.shell; read
with line numbers.
12.​5 Dec 2026 (UTC) — https://developer.android.com/agi/start — Get started with Android
GPU Inspector (updated 19 May 2026 UTC) — Official Android developer documentation
on com.android.graphics.developerdriver.enable; read as web page.
13.​5 Dec 2026 (UTC) —
https://wiki.androidperformance.com/part1-fundamentals/ch01-architecture/03-boot-zygot
e-graphics-preload.html — Boot and Zygote Graphics Preload (Android 14–16 vs Android
17) — Third-party AOSP architecture walkthrough; read as web page.
14.​5 Dec 2026 (UTC) — https://bayton.org/android/android-system-app-database/ —
BAYTON Android System App Database — System-app table listing
com.samsung.gamedriver.sm875[span_36](start_span)[span_36](end_span)0 and
com.qualcomm.qti.gpudrivers.* siblings; read as web page.
15.​5 Dec 2026 (UTC) —
https://play.google.com/store/apps/details?id=com.samsung.gamedriver.S11Adreno650
— GameDriver - Adreno (S20/N20) on Google Play — Official Samsung Google Play
Store listing; read as listing page.
16.​5 Dec 2026 (UTC) —
https://9to5google.com/2020/12/11/samsung-gamedriver-app-launches-to-boost-gaming-p
erformance-on-select-galaxy-devices/ — Samsung GameDriver app launches
(9to5Google, 11 Dec 2020) — News article on Samsung's 2020 Play Store and Galaxy
Store launch; read as web page.
17.​5 Dec 2026 (UTC) —
https://www.apkmirr[span_222](start_span)[span_222](end_span)or.com/apk/samsung-el
ectronics-co-ltd/samsung-sm8850-gamedriver/samsung-sm8850-gamedriver-16-0-00-0[s
pan_253](start_span)[span_253](end_span)-release/samsung-sm8850-gamedriver-16-0-
00-0-android-apk-download/ — Samsung SM8850 GameDriver 16.0.00.0 APKMirror
Listing — Metadata only (no APK downloaded); read as listing page.
18.​5 Dec 2026 (UTC) — https://www.qualcomm.com/processors/adreno — Qualcomm
Adreno GPU Official Product Page — Checked for Snapdragon 8 Elite updatable driver
claims and legal text; read as web page.
19.​5 Dec 2026 (UTC) — https://github.com/StevenMXZ/Adreno-Tools-Drivers/releases —
StevenMXZ/Adreno-Tools-Drivers Releases — Release notes and tags for v891.17,
v891.14, v891.11, v891.7, and v886.6 (no binaries downloaded); read as listing page.
20.​5 Dec 2026 (UTC) — https://github.com/yassinsolim/aw-recomp/issues/18 — aw-recomp
Issue #18 (updated 4 Dec 2026) — Driver self-test log for 512.842.6 (957cf69fc5,
08/28/25, E031.50.19.01, Vulkan 1.4.295); read as GitHub issue page.
21.​5 Dec 2026 (UTC) — https://github.com/sargunv/orbis/issues/23 — orbis Issue #23 —
Galaxy Z Fold 7 report of driver 0800.64.8 (0603ba43d2, E031.47.18.56); read as GitHub
issue page.
22.​5 Dec 2026 (UTC) —
https://github.com/eden-emulator/Issue-Repor[span_272](start_span)[span_272](end_spa
n)ts/issues/798 — Eden Issue-Reports #798 — Report of system driver Qualcomm
512.891.7 (Vulkan 1.4.351) and Qualcomm 842.8 package; read as GitHub issue page.
23.​5 Dec 2026 (UTC) — https://github.com/godotengine/godot/issues/124406 — Godot
Issue #124406 (updated 27 Nov 2026) — Developer report confirming
com.samsung.gamedriver.sm8550 and com.qualcomm.qti.gpudrivers.kalama.api33 are
stubs; read as GitHub issue page.
24.​5 Dec 2026 (UTC) — https://github.com/sabamdarif/termux-desktop/issues/235 —
termux-desktop Issue #235 — Galaxy Z Fold 7 Termux user-space setup with
adreno-driver-842.8.zip (1.4.318); read as GitHub issue page.
25.​5 Dec 2026 (UTC) — https://fauxvkdb.canonspike.com/ — FauxVkDB Home Page —
Device index listing SM8750 Adreno (TM) 830 reports on Galaxy S25/S25+/S25 Ultra;
read as web page.
26.​5 Dec 2026 (UTC) —
https://xdaforums.com/t/request-galaxy-z-fold-7-system-props-dump-no-root-needed.4781
263/ — XDA Galaxy Z Fold 7 System Props Dump Thread — Read SM-F966U
(BP2A.250605.031.A3, F966USQS8AZB6) properties; read as web page.
27.​5 Dec 2026 (UTC) — https://github.com/microsoft/onnxruntime/issues/28899 — ONNX
Runtime Issue #28899 — Galaxy S25 SM8750 (sun, Adreno830v2) properties; read as
GitHub issue page.
28.​5 Dec 2026 (UTC) — https://github.com/azahar-emu/azahar/issues/1559 — Azahar Issue
#1559 — European Galaxy Z Fold 7 (SM-F966B, SM8750, API 36) issue report; read as
GitHub issue page.
2. Links Tried That Failed (7 Entries)
1.​ https://android.googlesource.com/platform/frameworks/base/+/HEAD/core/java/and
roid/os/GraphicsEnvironment.java — Failed full-file/line-numbered extraction with error:
"The content of the given URL cannot be used to fulfil the given request."
2.​ https://android.googlesource.com/platform/frameworks/base/[span_213](start_span
)[span_213](end_span)+/b27fecd0ffb3/core/java/android/os/GraphicsEnvironment.ja
va (raw line-numbered & chooseAbi / getSphalLibraries passes) — Returned "The
content of the given URL cannot be used to fulfil the given request." on full-line pass;
unnumbered partial view succeeded.
3.​ https://android.googlesource.com/platform/frameworks/native/+/master/libs/graphic
senv/GraphicsEnv.cpp (line-numbered pass) — Returned "The content of the given
URL cannot be used to fulfil the given request." on line-numbered pass; unnumbered view
succeeded.
4.​ https://android.googlesource.com/platform/frameworks/native/+/main/services/gpu
service/GpuService.cpp (lines 1–168 and 222–end raw pass) — Returned "The
content of the given URL cannot be used to fulfil the given request." on full-file pass; lines
116–260 succeeded.
5.​ https://android.googlesource.com/platform/build/+refs — Paginated refs page
omitted android-16* and android-17.0.0_r* tags: "The information you have requested is
unavailable in the document."
6.​ https://fauxvkdb.canonspike.com/support — Client-side JavaScript app returned: "The
information you have requested is unavailable in the document."
7.​ https://doc-3io0-4ra0-issuetracker.googleusercontent.com/issues/592266442 —
Dynamic Google IssueTracker page returned: "The information you have requested is
unavailable in the document." === END FILE ===
=== FILE: P3-qualcomm-gpu-driver-package/expert-notes.md ===
Expert Notes: How Android's Updatable
GPU Driver Path Works on the Fold 7
An updatable GPU driver lets Android load a user-space Vulkan and OpenGL ES driver from an
installed system APK instead of /vendor/lib64, without root or a full OS firmware update (G11,
G12). On this phone (BP2A.250605.031.A3, android-16.0.0_r2), platform code reads two
system properties: ro.gfx.driver.0 for the production slot and ro.gfx.driver.1 for the pre-release
developer slot (G1, G7, G16). Each time an application process starts,
GraphicsEnvironment.setup() runs before Vulkan or OpenGL ES initializes, checks whether the
app is eligible and opted into either slot, verifies that the named driver APK is a system-trusted
package carrying matching native .so libraries, and—if all checks pass—creates an isolated
linker namespace (a private dynamic-library sandbox) pointing at that APK's libraries (G11, G12,
G13). On post-S20 Samsung devices, however, opened metadata and developer inspections
show these preinstalled driver APKs are empty placeholder stubs (~13 KB), and even if
com.qualcomm.qti.gpudrivers.sun.api35 held a real driver, AOSP blocks release APKs of
GameNative, Banana Native, and Dolphin from using ro.gfx.driver.1 on a locked user phone
unless those APKs declare com.android.graphics.developerdriver.enable="true" or
android:debuggable="true" in their manifests (G8, G10, G22, G25).
1. From System Property to Loaded Library
When Zygote forks an application process, GraphicsEnvironment.setup() receives a snapshot of
Settings.Global (coreSettings) before any graphics context is created, meaning subsequent
changes to Settings.Global take effect only after the target app process is stopped and restarted
[inferred]. Inside chooseDriverInternal(), Android immediately rejects privileged apps
(isPrivilegedApp()) and un-updated system apps (isSystemApp() && !isUpdatedSystemApp())
by returning null, ensuring critical OS components always use the built-in firmware driver (G9).
Next, Android evaluates enablePrereleaseDriver, which is true only when the app's
AndroidManifest.xml sets <meta-data
android:name="com.android.graphics.developerdriver.enable" android:value="true" /> OR C++
GraphicsEnv::isDebuggable() returns true (prctl(PR_GET_DUMPABLE) > 0 for
android:debuggable="true" apps, or ANDROID_DEBUGGABLE on userdebug/eng OS builds)
(G8, G10). On the Fold 7's locked user firmware, platformDebuggable is false, so any release
APK lacking that manifest meta-data tag fails enablePrereleaseDriver regardless of adb settings
[inferred].
After checking the global override updatable_driver_all_apps (0 = per-app rules, 1 = production
for all eligible apps, 2 = pre-release for all eligible apps still gated by enablePrereleaseDriver, 3
= off), chooseDriverInternal() checks updatable_driver_production_opt_out_apps before
updatable_driver_prerelease_opt_in_apps (G11). Consequently, any app previously set to
"System Graphics Driver" in Developer Options sits in opt_out_apps and silently bypasses
prerelease_opt_in_apps until cleared [inferred]. When chooseDriverInternal() returns a driver
package name, chooseDriver() looks it up via PackageManager.MATCH_SYSTEM_ONLY |
PackageManager.GET_META_DATA, preventing any user-sideloaded APK with a third-party
signature from ever acting as an updatable system driver (G12) [inferred]. chooseDriver() then
verifies targetSdkVersion >= 26 and calls chooseAbi() to locate a matching native library
directory (G12). If valid libraries exist, Java passes the library path and the vendor SPHAL
(Same-Process HAL, vendor helper libraries in /vendor/lib64) list from assets/sphal_libraries.txt
into C++ GraphicsEnv, where getDriverNamespace() creates the isolated "updatable gfx driver"
namespace and linkDriverNamespaceLocked() links LLNDK, VNDKSP, and "sphal" libraries into
it (G13).
2. Placeholder Stub Versus Real Driver Package
A placeholder stub package and a real updatable driver package differ sharply in package
metadata and GpuStats output (G12, G17, G22). A placeholder stub—such as
com.samsung.gamedriver.sm8850 v16.0.00.0 at 12.79 KB (13,101 bytes) on Galaxy S26 or the
sm8550 and kalama.api33 stubs documented in Godot #124406—declares nodpi with no CPU
ABIs (primaryCpuAbi=null) and holds zero .so libraries (G22, G25). When an app opts into a
stub, chooseAbi() returns null, cho[span_39](start_span)[span_39](end_span)oseDriver()
returns false without logging a warning on un-updated system stubs, and dumpsys gpu
--gpustats records driverPackageName = system and driverVersionCode = 0 (G12, G17). By
contrast, a real updatable driver package weighs tens of megabytes, exposes
prima[span_40](start_span)[span_40](end_span)ryCpuAbi=arm64-v8a with uncompressed .so
binaries plus assets/sphal_libraries.txt and com.android.graphics.driver.build_time, and
produces a global driverPackageName = com.qualcomm.qti.gpudrivers.sun.api35 entry with a
matching non-zero driverVersionCode under the opted-in app in dumpsys gpu --gpustats (G12,
G13, G17) [inferred].
3. What Could Go Wrong When an App Opts In
Opting a single app into updatable_driver_prerelease_opt_in_apps cannot prevent the phone
from booting because privileged and non-updated system apps return null at the top of
chooseDriverInternal(), and missing or empty driver packages silently fall back to the firmware
driver (G9, G12) [inferred]. The primary operational risk for benchmarking is a silent no-op: if
sun.api35 is a stub, or the test APK lacks developerdriver.enable="true" and
android:debuggable="true", or the app remains in updatable_driver_production_opt_out_apps,
the app runs normally on stock 512.800.39 while appearing opted in unless verified in dumpsys
gpu --gpustats (G10, G11, G12, G17, G25) [inferred]. If sun.api35 unexpectedly held an older
pre-release .so binary incompatible with kernel 6.6.57 or /vendor/lib64 sphal libraries, only that
single opted-in app would fail
linkDriverNamespa[span_123](start_span)[span_123](end_span)ceLocked() or crash during
Vulkan initialization, and deleting updatable_driver_prerelease_opt_in_apps followed by am
force-stop immediately restores the system driver (G13, G14, G15) [inferred]. Global overrides
(updatable_driver_all_apps=1 or 2) persist across reboots without value validation and widen
blast radius across multiple apps, so testing must remain strictly per-app (G11, G14) [inferred].
=== END FILE ===
=== FILE: P3-qualcomm-gpu-driver-package/staged-lines.md ===
Staged Lines (GD, GL, GO)
Data Lines
ID Data: one fact,
with its figure and
unit
Label Source: pinned
link, path, lines;
date read; "read at
the source" or "not
re-read at the
origin"
Belongs to: the
area, and what it
adds to or
contradicts
GD1 Build ID
BP2A.250605.031.
A3 maps to AOSP
tag
android-16.0.0_r2
(security patch
2025-06-05),
pointing to commit
99b01a65cc4c104
933788b3143285a
b6bae65827 in
platform/framewor
ks/base.
[doc] https://android.goo
glesource.com/plat
form/frameworks/b
ase/+/android-16.0
.0_r2, tag header,
lines null; 5 Dec
2026 UTC; read at
the source.
Android
mechanism: pins
the SM-F966U1
Android 16
platform base.
GD2 Build ID
CP2A.260605.016
maps to AOSP tag
android-17.0.0_r1
(security patch
2026-06-05),
pointing to
5ce6f787337d022
3710bf7d4a16dbe
6d2a35f777 in
platfo[span_81](st
art_span)[span_81
](end_span)rm/buil
d and
94b4c163b7dfe5c
e3607f7bb8456f95
73f7de57d in
platform/framewor
ks/base.
[doc] https://android.goo
glesource.com/plat
form/build/+/refs/ta
gs/android-17.0.0_
r1, tag header,
lines null; 5 Dec
2026 UTC; read at
the source.
Android
mechanism: pins
the Android 17
comparison tag.
GD3 Android apps
using
beta/pre-release
GPU drivers must
declare
<meta-data
android:name="co
[doc] https://developer.a
ndroid.com/agi/sta
rt, web page, lines
null; 5 Dec 2026
UTC; read at the
source.
Android
mechanism:
confirms P2's
manifest
meta-data
requirement.
ID Data: one fact,
with its figure and
unit
Label Source: pinned
link, path, lines;
date read; "read at
the source" or "not
re-read at the
origin"
Belongs to: the
area, and what it
adds to or
contradicts
m.android.graphic
s.developerdriver.e
nable"
android:value="tru
e" /> inside
<application> in
AndroidManifest.x
ml.
GD4 In
GraphicsEnvironm
ent.java
(b27fecd0ffb3),
chooseDriverIntern
al excludes
isPrivilegedApp() ||
(isSystemApp() &&
!isUpdat[span_44](
start_span)[span_
44](end_span)edS
ystemApp()), gates
pre-release drivers
on
developerdriver.en
able ||
isDebuggable(),
and checks
updatable_driver_
production_opt_ou
t_apps before
updatable_driver_
prerelease_opt_in
_apps.
[lead] https://android.goo
glesource.com/plat
form/frameworks/b
ase/+/b27fecd0ffb
3/core/java/androi
d/os/GraphicsEnvir
onment.java,
chooseDriverIntern
al, lines null; 5 Dec
2026 UTC; read at
the source
(12-char commit;
android-16.0.0_r2
raw file could not
be opened).
Android
mechanism: adds
opt-out
precedence caveat
to P2.
GD5 In
GraphicsEnvironm
ent.java
(b27fecd0ffb3),
chooseDriver
queries
PackageManager
with
MATCH_SYSTEM
[lead] https://android.goo
glesource.com/plat
form/frameworks/b
ase/+/b27fecd0ffb
3/core/java/androi
d/os/GraphicsEnvir
onment.java,
chooseDriver, lines
null; 5 Dec 2026
Android
mechanism:
shows sideloaded
user APKs cannot
supply system
updatable drivers
and empty stubs
silently fall back.
ID Data: one fact,
with its figure and
unit
Label Source: pinned
link, path, lines;
date read; "read at
the source" or "not
re-read at the
origin"
Belongs to: the
area, and what it
adds to or
contradicts
_ONLY |
GET_META_DATA
, requires
targetSdkVersion
>= 26, and silently
falls back to
"system"
(driverVersionCod
e = 0) if the
package is missing
or chooseAbi
returns null.
UTC; read at the
source (12-char
commit).
GD6 Settings.Global
entries require
signature-level
permission
(WRITE_SECURE
_SETTINGS, held
by
com.android.shell
in
Shell/AndroidManif
est.xml line 52),
are shared across
all users under the
device owner, and
persist
asynchronously
across reboots.
[doc] https://android.goo
glesource.com/plat
form/frameworks/b
ase/+/97e5130234
bcdc1c4a705be4e
548302934499bd4
/packages/Settings
Provider/src/com/a
ndroid/providers/s
ettings/SettingsPro
vider.java, class
Javadoc, lines null;
5 Dec 2026 UTC;
read at the source.
Safety and
permissions:
confirms non-root
adb shell can opt
apps in and undo
across reboots.
GD7 dumpsys gpu
--gpustats
(GpuStatsTest.cpp
at
cbb331be5dfb4b7
bdfcd67ece7c26bc
8e7db09f1) prints
driverPackageNa
me = in global
driver blocks and
links each
appPackageName
[doc] https://android.goo
glesource.com/plat
form/frameworks/n
ative/+/cbb331be5
dfb4b7bdfcd67ece
7c26bc8e7db09f1/
services/gpuservic
e/tests/unittests/G
puStatsTest.cpp,
diff, lines null; 5
Dec 2026 UTC;
read at the source.
Phone checks:
refines P4's
expectation of
--gpustats output
format.
ID Data: one fact,
with its figure and
unit
Label Source: pinned
link, path, lines;
date read; "read at
the source" or "not
re-read at the
origin"
Belongs to: the
area, and what it
adds to or
contradicts
= block via
driverVersionCode
= (0 for system,
non-zero APK
versionCode for
updatable).
GD8 BAYTON's Android
System App
Database has 7
columns with no
version or size
fields, listing
com.samsung.gam
edriver.sm8750 on
SM-S931B,
SM-S936B,
SM-F966W,
SM-S937B,
SM-S938B across
API levels 36, 37,
35.
[report] https://bayton.org/
android/android-sy
stem-app-databas
e/, web table, lines
null; 5 Dec 2026
UTC; read at the
source (third-party
database).
Packages:
contradicts P1's
claim that
BAYTON lists
16.0.00.0 and 0.0
MB.
GD9 Samsung's
Android 16
GameDriver
package
com.samsung.gam
edriver.sm8850
v16.0.00.0
(1600000000,
Galaxy S26
SM-S942U) is a
12.79 KB (13,101
bytes) nodpi
placeholder APK
with no native .so
ABIs.
[other] https://www.apkmir
ror.com/apk/samsu
ng-electronics-co-lt
d/samsung-sm885
0-gamedriver/sam
sung-sm8850-[spa
n_45](start_span)[
span_45](end_spa
n)gamedriver-16-0
-00-0-release/sam
sung-sm8850-gam
edriver-16-0-00-0-
android-apk-downl
oad/, web listing,
lines null; 5 Dec
2026 UTC; read at
the source
(third-party APK
metadata listing on
Galaxy S26).
Packages:
explains where
16.0.00.0 and 0.0
MB (rounded)
originate and
confirms
Samsung's
placeholder
pattern.
ID Data: one fact,
with its figure and
unit
Label Source: pinned
link, path, lines;
date read; "read at
the source" or "not
re-read at the
origin"
Belongs to: the
area, and what it
adds to or
contradicts
GD10 On a Samsung
SM8550 phone
(godotengine/godo
t#124406, 27 Nov
2026), both
com.samsung.gam
edriv[span_224](st
art_span)[span_22
4](end_span)er.sm
8550 and
com.qualcomm.qti.
gpudrivers.kalama.
api33 are empty
stubs, forcing
per-app
preferences onto
firmware driver
0676.77.1.
[other] https://github.com/
godotengine/godot
/issues/124406,
GitHub issue, lines
null; 5 Dec 2026
UTC; read at the
source (third-party
developer report
on SM8550).
Packages and
public reports:
shows
Qualcomm's
gpudrivers.<soc>.
api* APK on
Samsung phones
is also a stub on
tested siblings.
GD11 StevenMXZ/Adren
o-Tools-Drivers
releases v891.17
(24 Nov 2026),
v891.14 (6 Nov
2026), v891.11 (23
Oct 2026, Xiaomi),
and v891.7 (5 Oct
2026, Honor) for
Adreno A8xx, and
v886.6 (24 Nov
2026) for Adreno
A7xx.
[report] https://github.com/
StevenMXZ/Adren
o-Tools-Drivers/rel
eases, GitHub
releases, lines
null; 5 Dec 2026
UTC; read at the
source (third-party
driver archive
listing).
Driver versions:
confirms release
dates, A7xx target
of 886.6, and
non-APK
provenance of
891.x.
GD12 Qualcomm Adreno
driver 512.842.6
(qualcomm-842.6-
k11mch1, Adreno
840) has build
hash 957cf69fc5
(1756381958),
internal build date
08/28/25, compiler
E031.50.19.01,
[other] https://github.com/
yassinsolim/aw-rec
omp/issues/18,
GitHub issue log,
lines null; 5 Dec
2026 UTC; read at
the source
(third-party issue
log on Adreno
840).
Driver versions:
corrects P3's 27
Oct 2025 upload
date to
Qualcomm's 28
Aug 2025 build
date.
ID Data: one fact,
with its figure and
unit
Label Source: pinned
link, path, lines;
date read; "read at
the source" or "not
re-read at the
origin"
Belongs to: the
area, and what it
adds to or
contradicts
and Vulkan
1.4.295.
GD13 On a Galaxy Z
Fold 7
(sargunv/orbis#23)
, Qualcomm driver
0800.64.8 reports
build hash
0603ba43d2 and
shader compiler
E031.47.18.56.
[report] https://github.com/
sargunv/or[span_2
73](start_span)[sp
an_273](end_span
)bis/issues/23,
GitHub issue, lines
null; 5 Dec 2026
UTC; read at the
source (third-party
issue report on
Fold 7).
Driver versions:
confirms
0603ba43d2 /
0800.64.8 on Fold
7 and adds
compiler
E031.47.18.56.
GD14 System driver
Qualcomm
512.891.7 on
Adreno 850
(eden-emulator/Iss
ue-Reports#798)
reports Vulkan
1.4.351, while
adreno-driver-842.
8.zip in Termux on
Fold 7
(termux-desktop#2
35) uses ICD
1.4.318.
[other] https://github.com/
eden-emulator/Iss
ue-Reports/issues/
798, GitHub issue,
lines null; 5 Dec
2026 UTC; read at
the source
(third-party issue
report on
SM8975).
Driver versions:
challenges P3's
Vulkan 1.3.351
major/minor
version for 891.14.
GD15 Samsung's Play
Store GameDriver
- Adreno
(S20/N20)
(S11Adreno650)
stopped on 7 Dec
2020, and
Qualcomm's
official Adreno
page contains no
Play Store GPU
driver update
program for
Snapdragon 8
[vendor] https://play.google.
com/store/apps/de
tails?id=com.sams
ung.gamedriver.S1
1Adreno650 and
https://www.qualco
mm.com/processo
rs/adreno, web
pages, lines null; 5
Dec 2026 UTC;
read at the source.
Packages: shows
no public
store-delivered
driver update path
exists for Fold 7.
ID Data: one fact,
with its figure and
unit
Label Source: pinned
link, path, lines;
date read; "read at
the source" or "not
re-read at the
origin"
Belongs to: the
area, and what it
adds to or
contradicts
Elite or the Fold 7.
Logic Lines
ID What follows From (the IDs it follows
from)
Belongs to
GL1 Writing
updatable_driver_prerel
ease_opt_in_apps via
adb shell for a stock
release APK of
GameNative, Banana
Native, or Dolphin on
the locked user Fold 7
will silently fall back to
512.800.39 unless the
APK's own
AndroidManifest.xml
carries
android:debuggable="tr
ue" or
com.android.graphics.d
eveloperdriver.enable="
true".
GD3, GD4, GD5 Test planning for
GameNative, Banana
Native, and Dolphin
GL2 By sibling Samsung
evidence (sm8850,
sm8550,
kalama.api33),
com.qualcomm.qti.gpu
drivers.sun.api35 on
F966U1UES5AYJ3 is
likely an empty stub
(primaryCpuAbi=null); if
confirmed by on-device
check, user-space
adrenotools loading
inside GameNative is
the practical non-root
path to test 842.x or
891.x.
GD5, GD9, GD10,
GD11, GD15
Driver testing strategy
on SM-F966U1
GL3 Running the read-only
dumpsys package
GD5, GD6, GD7, GD9 Immediate first step on
the owner's Fold 7
ID What follows From (the IDs it follows
from)
Belongs to
com.qualcomm.qti.gpu
drivers.sun.api35 check
(primaryCpuAbi) on the
real phone settles
without risk or binary
copying whether
sun.api35 is an empty
stub or holds a real
driver.
GL4 Any app previously set
to "System Graphics
Driver" in Developer
Options sits in
updatable_driver_produ
ction_opt_out_apps,
which must be cleared
before any
updatable_driver_prerel
ease_opt_in_apps test
can take effect.
GD4, GD6 Test execution hygiene
Open Items
ID The missing data How to get it Needs It decides
GO1 Whether
com.qualcomm.qti.
gpudrivers.sun.api
35 and
com.samsung.gam
edriver.sm8750 on
SM-F966U1
(F966U1UES5AYJ
3) report
primaryCpuAbi=nu
ll (empty stub) or
primar[span_148](
start_span)[span_
148](end_span)[sp
an_156](start_spa
n)[span_156](end_
span)yCpuAbi=ar
m64-v8a (real .so
driver).
Run Check 4 in
phone-checks.md
(adb shell
"dumpsys package
com.qualcomm.qti.
gpudrivers.sun.api
35 | grep -E
'versionCode|versi
onName|codePath
|primaryCpuAbi|ex
t[span_149](start_
span)[span_149](e
nd_span)[span_15
7](start_span)[spa
n_157](end_span)r
actNativeLibs'").
Owner with USB
adb on
SM-F966U1 (no
root).
Whether
ro.gfx.driver.1 can
supply a driver at
all (arm64-v8a) or
is closed
immediately
(primaryCpuAbi=n
ull).
GO2 Whether
GameNative,
Banana Native,
Run Check 7 in
phone-checks.md
(adb shell
Owner with adb on
SM-F966U1 (no
root).
Whether those
APKs can opt into
ro.gfx.driver.1 as
ID The missing data How to get it Needs It decides
and Dolphin APKs
declare
android:debuggabl
e="true" or
com.android.graph
ics.developerdriver
.enable="true" in
their manifests.
"dumpsys package
<app_pkg> | grep
-E -C 1
'flags=\[|developer
driver\.enable'"),
needed only if
GO1 finds
arm64-v8a.
installed or require
a manifest rebuild.
GO3 Exact line
numbers of
GraphicsEnvironm
ent.java,
Settings.java,
GraphicsEnv.cpp,
GpuService.cpp,
and GpuStats.cpp
at
android-16.0.0_r2
(99b01a65cc4c10
4933788b3143285
ab6bae65827) vs
android-17.0.0_r1
(94b4c163b7dfe5c
e3607f7bb8456f95
73f7de57d).
Fetch
?format=TEXT
from
android.googlesou
rce.com via curl
and base64 -d on
a workstation and
run diff -u with line
counts.
Workstation with
curl and base64.
Upgrades claims
G5–G7 and
G9–G17 from
LOW to HIGH in
the repository
record.
GO4 Exact internal build
hashes, compiler
strings, build
dates, and Vulkan
feature flags
(VK_EXT_graphic
s_pipeline_library,
VK_KHR_ray_traci
ng_pipeline,
VK_EXT_fragment
_shader_interlock)
of Qualcomm
891.14 and 891.17
vs stock
512.800.39 on
Adreno 830.
Load 891.14 and
891.17 in
FauxVkTest or
GameNative's
Vulkan logger on
the Fold 7 (or
inspect
fauxvkdb.canonspi
ke.com/support in
a full desktop
browser).
Owner on
SM-F966U1 or
desktop browser
access to
FauxVkDB.
Which user-space
driver inside
GameNative
unlocks
DXVK/VKD3D
features missing
from stock
512.800.39 for
GTA V.
=== END FILE
===
=== FILE: P3-qualcomm-gpu-driver-package/open-questions.md ===
Open Questions
1. Does com.qualcomm.qti.gpudrivers.sun.api35 on
F966U1UES5AYJ3 hold native libraries or an empty
stub?
Opened metadata for Samsung's com.samsung.gamedriver.sm8850 (12.79 KB / 13,101 bytes,
nodpi) and Godot developer inspection #124406 (com.samsung.gamedriver.sm8550 and
com.qualcomm.qti.gpudrivers.kalama.api33) show Samsung ships stub driver APKs with no .so
files, while dumpsys package from a US unlocked SM-F966U1 on F966U1UES5AYJ3 has not
yet been read. The phone owner can answer this without root over USB adb by running Check 4
(adb shell "dumpsys package com.qualcomm.qti.gpudrivers.sun.api35 | grep -E
'versionCode|versionName|codePath|legacyNativeLibraryDir|primaryCpuAbi|extractNativeLibs'")
and Check 5 (stat / unzip -l in-place on the APK path) in phone-checks.md. If
primaryCpuAbi=null, ro.gfx.driver.1 holds no driver and testing of newer Qualcomm builds
(842.8, 891.14, 891.17) must proceed exclusively through GameNative's user-space
adrenotools loader; if primaryCpuAbi=arm64-v8a, sun.api35 holds a real Qualcomm driver and
proceeds to Question 2.
2. Do GameNative, Banana Native, and Dolphin
declare developerdriver.enable="true" or
android:debuggable="true"?
On a locked user build, AOSP GraphicsEnvironment.chooseDriverInternal() refuses
ro.gfx.driver.1 unless the target app sets android:debuggable="true" or <meta-data
android:name="com.android.graphics.developerdriver.enable" android:value="true" />. If
Question 1 finds primaryCpuAbi=arm64-v8a on sun.api35, the phone owner should run Check 7
(adb shell "dumpsys package <app_package_name> | grep -E -C 1
'flags=\[|developerdriver\.enable'") for each test app. If either flag is present, adb shell settings
put global updatable_driver_prerelease_opt_in_apps <app_package_name> plus am force-stop
switches that app onto sun.api35; if neither appears, settings put global silently stays on
512.800.39 unless the open-source APK (Banana Native, Dolphin, or GameNative) is rebuilt
with com.android.graphics.developerdriver.enable="true" in AndroidManifest.xml.
3. What are the exact line numbers and tag-to-tag diffs
in GraphicsEnvironment and GraphicsEnv between
android-16.0.0_r2 and android-17.0.0_r1?
Gitiles web extraction blocked full line-numbered raw text of GraphicsEnvironment.java,
Settings.java, GraphicsEnv.cpp, GpuService.cpp, and GpuStats.cpp at
99b01a65cc4c104933788b3143285ab6bae65827 (android-16.0.0_r2) and
94b4c163b7dfe5ce3607f7bb8456f9573f7de57d (android-17.0.0_r1), as well as the body of
chooseAbi() and getSphalLibraries(). On a workstation with curl and base64, a developer can
download
https://android.googlesource.com/platform/frameworks/base/+/99b01a65cc4c104933788b31432
85ab6bae65827/core/java/android/os/GraphicsEnvironment.java?format=TEXT and its
94b4c163b7dfe5ce3607f7bb8456f9573f7de57d counterpart, decode both, and run diff -u with
line counts. Completing that check upgrades claims G5–G7 and G9–G17 from LOW to HIGH
and verifies whether Android 17 (One UI 9) altered any chooseAbi() or ANGLE interaction.
4. What are the exact build strings and Vulkan feature
flags of Qualcomm 891.14 and 891.17 versus
512.800.39 on Adreno 830?
FauxVkDB's client-side /support matrix could not be opened, and opened GitHub issues lacked
raw vulkaninfo headers (GIT@..., E031..., apiVersion) for 891.14 and 891.17 on Adreno
830—leaving P3's claim that 891.14 reports Vulkan 1.3.351 (versus 1.4.351 seen on sibling
512.891.7) and adds VK_EXT_graphics_pipeline_library, VK_KHR_ray_tracing_pipeline, and
VK_EXT_fragment_shader_interlock unverified. Running FauxVkTest or GameNative's Vulkan
info dump on SM-F966U1 across stock 512.800.39, 891.14, 891.17, and Turnip Gen8 v40 will
determine which user-space driver avoids DXVK shader stutter
(VK_EXT_graphics_pipeline_library) or VKD3D-Proton feature fallbacks
(VK_EXT_fragment_shader_interlock) in GTA V. === END FILE ===
=== FILE: P3-qualcomm-gpu-driver-package/android-mechanism.md ===
C1 and C5: The Android Updatable GPU
Driver Mechanism and Safety Rules
Pinned Tags and Source Read Status
Android's official build-numbers table maps the phone's platform build BP2A.250605.031.A3
(security patch 2025-06-05) to AOSP tag
android-16.0.0_r[span_10](start_span)[span_10](end_span)2, which resolves to commit
99b01a65cc4c104933788b3143285ab6bae65827 in platform/frameworks/base (tag hash
2a3d886f9fbc48e938b3d98f30bae9a6770e5887, tagged 10 Jun 2025 -0700) (G1, G2). The
sibling Android 17 build CP2A.260605.016 (API 37, security patch 2026-06-05) maps to AOSP
tag android-17.0.0_r1, resolving to commit 5ce6f787337d0223710bf7d4a16dbe6d2a35f777 in
platform/build (tag hash 2868938810740549bb85d727e0a5084e0210fcfa, tagged 16 Jun 2026
UTC) and commit 94b4c163b7dfe5ce3607f7bb8456f9573f7de57d in platform/frameworks/base
(tag hash 23149ba144e850fe494a91ffa13f8019455c0804, tagged 16 Jun 2026 UTC) (G3, G4).
Full line-numbered raw text at 99b01a65cc4c104933788b3143285ab6bae65827
(android-16.0.0_r2) and 94b4c163b7dfe5ce3607f7bb8456f9573f7de57d (android-17.0.0_r1)
could not be opened due to Gitiles extraction errors (G5, G6). Every step below cites the exact
AOSP file and commit/blob opened: b27fecd0ffb3 (blob
92be4c0c7dc303e0b766e0190f67c341c40fafdc) for GraphicsEnvironment.java,
97e5130234bcdc1c4a705be4e548302934499bd4 for SettingsProvider.java, cd824ef for
Shell/AndroidManifest.xml, cbb331be5dfb4b7bdfcd67ece7c26bc8e7db09f1 for
GpuStatsTest.cpp, main blob 4874dbde9ca65196584d4d22ece6cca6af3d7ded for
GraphicsEnv.cpp, and main blob fadb1fd4269bc6dff8c08c099389e11b9c5171ad for
GpuService.cpp.
C1(a) and C1(b): Inputs and Ordered Decision
Sequence
Inputs Read by the Platform
Input Category Identifier File Where Read (and
Commit/Blob)
Purpose
System property ro.gfx.driver.0
(PROPERTY_GFX_DR
IVER_PRODUCTION)
frameworks/base/core/j
ava/android/os/Graphic
sEnvironment.java
(b27fecd0ffb3, lines
hidden) &
GpuService.cpp line
254 (main blob
fadb1fd4...)
Package name of the
production updatable
GPU driver (G7, G16).
System property ro.gfx.driver.1
(PROPERTY_GFX_DR
IVER_PRERELEASE)
GraphicsEnvironment.j
ava (b27fecd0ffb3,
lines hidden) &
GpuService.cpp line
258
Package name of the
pre-release developer
GPU driver (G7, G16).
System property ro.gfx.driver_build_time
(PROPERTY_GFX_DR
IVER_BUILD_TIME)
GraphicsEnvironment.j
ava (b27fecd0ffb3,
lines hidden)
Build epoch timestamp
reported for the built-in
system driver (G7).
App manifest
meta-data
com.android.graphics.d
eveloperdriver.enable
(METADATA_DEVELO
PER_DRIVER_ENABL
E)
GraphicsEnvironment.j
ava (b27fecd0ffb3) &
developer.android.com/
agi/start
Boolean under
<application> allowing
a non-debuggable app
to use ro.gfx.driver.1
(G8, G10).
Driver manifest
meta-data
com.android.graphics.d
river.build_time
(METADATA_DRIVER_
BUILD_TIME)
GraphicsEnvironment.j
ava (b27fecd0ffb3,
lines hidden)
Build timestamp
declared inside an
updatable driver APK.
Global setting updatable_driver_all_a
pps
(Settings.Global.UPDA
TABLE_DRIVER_ALL_
APPS)
GraphicsEnvironment.j
ava (b27fecd0ffb3,
referenced from
Settings.java)
Integer override: 0
default, 1 all
production, 2 all
pre-release, 3 off / all
system (G11).
Global setting updatable_driver_produ
ction_opt_out_apps
GraphicsEnvironment.j
ava (b27fecd0ffb3,
referenced from
Settings.java)
Apps forced onto the
system driver (checked
before pre-release
opt-in; G11).
Input Category Identifier File Where Read (and
Commit/Blob)
Purpose
Global setting updatable_driver_prerel
ease_opt_in_apps
GraphicsEnvironment.j
ava (b27fecd0ffb3,
referenced from
Settings.java)
Apps opted into the
pre-release driver
ro.gfx.driver.1 (G10,
G11).
Global settings updatable_driver_produ
ction_opt_in_apps,
updatable_driver_produ
ction_allowlist ("*" =
all),
updatable_driver_produ
ction_denylist
GraphicsEnvironment.j
ava (b27fecd0ffb3,
referenced from
Settings.java)
Per-app opt-in,
allowlist, and denylist
governing the
production driver
ro.gfx.driver.0 (G11).
Settings UI com.android.settings.d
evelopment.graphicsdri
ver.GraphicsDriverDas
hboard
packages/apps/Setting
s/res/xml/development_
settings.xml (search
lead; controller Java
files could not be
opened at
android-16.0.0_r2; G6)
Developer Options
"Graphics driver"
preference screen.
Ordered Decision List (Steps 1–12)
1.​ Process-Startup Snapshot (GraphicsEnvironment.java, class Javadoc and setup(),
b27fecd0ffb3, lines hidden): setup(Contex[span_49](start_span)[span_49](end_span)t
context, Bundle coreSettings) runs once during process initialization using the
coreSettings bundle read from Settings.Global; changes to Settings.Global never affect
already-running processes.
2.​ ANGLE Evaluation (GraphicsEnvironment.java, setup(), b27fecd0ffb3, lines hidden):
Evaluates shouldUseAngle(context, coreSettings, packageName) prior to calling
chooseDriver().
3.​ System and Privileged App Exclusion Gate (GraphicsEnvironment.java,
chooseDriverInternal(), b27fecd0ffb3, lines hidden): Evaluates `if (ai.isPrivilegedApp() |
| (ai.isSystemApp() && !ai.isUpdatedSystemApp()))and returnsnull. **Answer to C1(b)**:
Privileged apps (even if updated) and non-updated preinstalled system apps are unconditionally
excluded and always get the system driver; ordinary user-installed apps and updated
non-privileged system apps proceed (G9). 4. **Pre-Release Eligibility Gate
(enablePrereleaseDriver)** (GraphicsEnvironment.java, chooseDriverInternal(), b27fecd0ffb3,
lines hidden; frameworks/native/libs/graphicsenv/GraphicsEnv.cpp, isDebuggable(),
mainblob4874dbde..., lines hidden): Computes enablePrereleaseDriver = (ai.metaData != null
&& ai.metaData.getBoolean(METADATA_DEVELOPER_DRIVER_ENABLE)) |
| isDebuggable(), where C+[span_98](start_span)[span_98](end_span)+
isDebuggable()returnsappDebuggable | | platformDebuggable (prctl(PR_GET_DUMPABLE, 0,
0, 0, 0) > 0forandroid:debuggable="true"apps, or#if defined(ANDROID_DEBUGGABLE)on
debuggable platform builds). **Answer to C1(b)**: On a locked retailuser build
(platformDebuggable == false), an ordinary non-debuggable installed app **does** get the
pre-release driver when com.android.graphics.developerdriver.enableistruein its manifest and it
is opted in; without that manifest meta-data (orandroid:debuggable="true"),
i[span_51](start_span)[span_51](end_span)t **never** gets the pre-release driver (G10). 5.
**Global Override Switch (UPDATABLE_DRIVER_ALL_APPS)** (GraphicsEnvironment.java,
chooseDriverInternal(), b27fecd0ffb3, lines hidden): Switches on
coreSettings.getInt(Settings.Global.UPDATABLE_DRIVER_ALL_APPS, 0)—returning nullif3
(OFF), returning hasProductionDriver ? productionDriver : nullif1, returning hasPrereleaseDriver
&& enablePrereleaseDriver ? prereleaseDriver : nullif2(still gated
by[span_53](start_span)[span_53](end_span) Step 4), and falling through to Step 6 if0 or any
invalid integer (G11). 6. **Per-App Production Opt-Out Check** (GraphicsEnvironment.java,
chooseDriverInternal(), b27fecd0ffb3, lines hidden): If
UPDATABLE_DRIVER_PRODUCTION_OPT_OUT_APPScontainsappPackageName, logs
"App opts out for updatable production driver."and returnsnull—short-circuiting **before**
pre-release opt-in (G11). 7. **Per-App Pre-Release Opt-In Check** (GraphicsEnvironment.java,
chooseDriverInternal(), b27fecd0ffb3, lines hidden):
[span_55](start_span)[span_55](end_span)If
UPDATABLE_DRIVER_PRERELEASE_OPT_IN_APPScontainsappPackageName, logs "App
opts in for updatable prerelease driver."and returnshasPrereleaseDriver &&
enablePrereleaseDriver ? prereleaseDriver : null (G10, G11). 8. **Production Driver Presence
Check** (GraphicsEnvironment.java, chooseDriverInternal(), b27fecd0ffb3, lines hidden): If
!hasProductionDriver (ro.gfx.driver.0empty), returnsnull (G11). 9. **Production Opt-In and
Allowlist Check** (GraphicsEnvironment.java, chooseDriverInternal(), b27fecd0ffb3, lines
hidden): Sets
isOptInifUPDATABLE_DRIVER_PRODUCTION_OPT_IN_APPScontainsappPackageName; if
!isOptIn, allowlist index 0is not"*", and allowlist lacks appPackageName, returns null (G11). 10.
**Production Denylist Check and[span_56](start_span)[span_56](end_span) Default Return**
(GraphicsEnvironment.java, chooseDriverInternal(), b27fecd0ffb3, lines hidden): If
!isOptInandUPDATABLE_DRIVER_PRODUCTION_DENYLISTcontainsappPackageName,
retur[span_57](start_span)[span_57](end_span)ns null; otherwise returns productionDriver
(G11). 11. **Driver Package Resolution, SDK Check, and ABI Match**
(GraphicsEnvironment.java, chooseDriver(), b27fecd0ffb3, lines hidden): Calls
pm.getPackageInfo(driverPackageName, PackageManager.MATCH_SYSTEM_ONLY |
PackageManager.GET_META_DATA), requires driverAppInfo.targetSdkVersion >=
Build.VERSION_CODES.O(26), and callschooseAbi(driverAppInfo). If the package is missing, <
O, or abi == null, chooseDriver()returnsfalseandsetup()recordssetGpuStats("system", "", 0,
SystemProperties.getLong("ro.gfx.driver_build_time", 0), packageName, getVulkanVersion(pm))
(G12). 12. **Isolated Native Linker Namespace Creation**
(frameworks/native/libs/graphicsenv/GraphicsEnv.cpp,
getDriverNamespace()andlinkDriverNamespaceLocked(), mainblob4874dbde..., lines hidden):
Creates isolated namespace "updatable gfx driver"withmDriverPathand linksLLNDK, VNDKSP,
and vendor "sphal"libraries read fromassets/sphal_libraries.txt` (G13).
Differences at the Android 17 Tag (android-17.0.0_r1,
CP2A.260605.016)
Direct file-by-file diffs of GraphicsEnvironment.java and GraphicsEnv.cpp between
99b01a65cc4c104933788b3143285ab6bae65827 (android-16.0.0_r2) and
94b4c163b7dfe5ce3607f7bb8456f9573f7de57d (android-17.0.0_r1) could not be opened (G5,
G6). A third-party AOSP walkthrough of android-17.0.0_r1 (wiki.androidperformance.com)
documents that Android 17 changed GraphicBufferMapper::preloadHal() in Zygote so devices
with requireMapper4() (API >= 36 and flags::require_gralloc4_or_newer()) preload only
Gralloc4Mapper and Gralloc5Mapper (calling LOG_ALWAYS_FATAL if absent rather than
preloading Gralloc 2/3), and added flag-gated perfetto_framework_jni preloading in
ZygoteInit.preloadSharedLibraries(), while documenting no changes to GraphicsEnvironment
updatable-driver rules (G18). Search excerpts from HEAD of GraphicsEnvironment.java also
show addition of VULKAN_1_4 = 0x00404000 and renaming shouldUseAngle to setupAngle,
with all ro.gfx.driver.* and UPDATABLE_DRIVER_* constants unchanged.
C1(c), C1(d), C1(e), and C1(f): Permissions, Loading,
Stats, and Vendor Rules
C1(c) Permissions, Multi-User Scope, and Persistence:
SettingsProvider.jav[span_60](start_span)[span_60](end_span)a
(97e5130234bcdc1c4a705be4e548302934499bd4) documents that Settings.Global entries
carry signature-level protection (android.permission.WRITE_SECURE_SETTINGS), are shared
across all users under the device owner (user 0) without value validation, and persist
asynchronously across reboots (G14). packages/Shell/AndroidManifest.xml
(c[span_61](start_span)[span_61](end_span)d824ef, lines 52 and 58) grants com.android.shell
(AID_SHELL) both WRITE_SECURE_SETTINGS and DUMP, so adb shell can read and write
all updatable_driver_* settings on a retail user build without root (G15).
C1(d) Package Lookup, sphal, Allowlist, and Missing/Empty Fallback: chooseDriver()
resolves the package name from ro.gfx.driver.0 or ro.gfx.driver.1 using
PackageManager.MATCH_SYSTEM_ONLY | PackageManager.GET_META_DATA, meaning
the package must be a preinstalled system/vendor app or a same-cert updated system app
(G12). chooseAbi(driverAppInfo) checks ABI compatibility for the package's native library
directory (internal chooseAbi lines were truncated in Gitiles), while sphal_libraries.txt
(UPDATABLE_DRIVER_SPHAL_LIBRARIES_FILENAME) lists vendor /vendor/lib64
Same-Process HAL libraries linked from the exported "sphal" linker namespace by
GraphicsEnv::linkDriverNamespaceLocked() (G12, G13). updatable_driver_production_allowlist
gates which non-opted-in apps receive the production driver (ro.gfx.driver.0) under default mode
(0) and plays no role in ro.gfx.driver.1 (G11). When the named package is missing, < API 26,
empty, or lacks matching .so libraries (abi == null), chooseDriver() returns false and the app
silently receives the firmware system driver without failing (G12).
C1(e) Platform Recording (gpudriverinfo,
gpus[span_65](start_span)[span_65](end_span)tats, Logcat): In
services/gpuservice/GpuService.cpp (main blob fadb1fd42..., doDump lines 169–221 and
dumpGameDriverInfo lines 250–260), adb shell dumpsys gpu --gpudriverinfo prints exact lines
Stable Game Driver: <ro.gfx.driver.0> and Pre-release Game Driver: <ro.gfx.driver.1> (G16).
Under adb shell dumpsys gpu --gpustats (GpuStatsTest.cpp at
cbb331be5dfb4b7bdfcd67ece7c26bc8e7db09f1), global driver blocks print driverPackageName
= , driverVersionName = , driverVersionCode = , driverBuildTime = , glLoadingCount = ,
glLoadingFailureCount = , vkLoadingCount = , and vkLoadingFailureCount = , while per-app
blocks print appPackageName = , driverVersionCode = (0 for "system", or the driver APK's
non-zero versionCode), glDriverLoadingTime: , and vkDriverLoadingTime: (G17). In logcat,
GraphicsEnvironment has DEBUG = false (suppressing verbose choice logs, logging W
GraphicsEnvironment: updatable driver package '<pkg>' not installed if missing), while C++
GraphicsEnv logs ALOGI("Driver path is setup via UPDATABLE_GFX_DRIVER: %s") and
ALOGE("Failed to link sphal namespace[%s]").
C1(f) Samsung and Qualcomm Non-AOSP Rules: Samsung's SecSettings app and
Qualcomm's proprietary driver .so binaries are outside AOSP. On Samsung Snapdragon
phones, developer inspection in Godot #124406 [other] confirms both
com.samsung.gamedriver.* and com.qualcomm.qti.gpudrivers.* are empty stubs, preventing
Developer Options per-app preferences from switching away from the firmware driver (G25).
C5: Safety and Undo (Strictly From Code)
Writing an app's package name to updatable_driver_prerelease_opt_in_apps updates only that
single string key in Settings.Global under user 0 (SettingsProvider.java) (G14). Because
chooseDriverInternal() matches that list against
[span_188](start_span)[span_188](end_span)appPackageName inside each app process at
startup, no other app is affected (G11). Opting in a privileged or non-updated system app has
zero effect because Step 3 (`isPrivilegedApp() |
| (isSystemApp() && !isUpdatedSystemApp())) returns nullfirst, so an opt-in cannot
breaksystem_server, SystemUI, or booting (G9). Passing an invalid integer to
updatable_driver_all_appsfalls back safely to0 (Default), whereas
updatable_driver_all_apps=2widens pre-release selection to all debuggable
ordeveloperdriver.enableapps, andupdatable_driver_all_apps=1widens production selection to
all non-privileged installed/updated apps (G9, G10, G11). Leaving the test app
inupdatable_driver_production_opt_out_appssilently
overridesupdatable_driver_prerelease_opt_in_apps(Step 6 precedes Step 7) (G11). To undo
completely, deleteupdatable_driver_prerelease_opt_in_apps(andupdatable_driver_all_appsif
touched) viaadb shell settings delete globaland terminate the app withadb shell am force-stop
<pkg>` (G14, G15). === END FILE ===
=== FILE: P3-qualcomm-gpu-driver-package/packages.md ===
C2 and C7: Updatable GPU Driver
Packages, Vendor Statements, and
Terms
1. Verified Package Records From Opened Sources
Package Name App Name &
Publisher
Delivery
Channel
Version / Size /
SDK / ABIs /
Permissions
Known Devices
Carrying It
Opened Source
& Label
com.samsung.
gamedriver.sm
8750
Samsung
SM8750
GameDriver,
Samsung
Electronics Co.,
Ltd.
Preinstalled in
firmware; not
on Google Play
Store
BAYTON has
no version,
size, ABI, or
permission
columns;
observed on
SM-S931B,
SM-S936B,
SM-F966W
(Fold 7
Canada),
SM-S937B,
BAYTON
[report] (G20)
Package Name App Name &
Publisher
Delivery
Channel
Version / Size /
SDK / ABIs /
Permissions
Known Devices
Carrying It
Opened Source
& Label
Android API 36,
37, 35,
Launcher:
False
SM-S938B
com.samsung.
gamedriver.sm
8850
Samsung
SM8850
GameDriver,
Samsung
Electronics Co.,
Ltd.
Preinstalled in
firmware
(S942USQU1A
ZCF)
Version
16.0.00.0
(1600000000),
12.79 KB
(13,101 bytes
— placeholder
stub),
uploaded 30
Aug 2026
21:38 UTC,
Min/Target SDK
36 (Android
16), nodpi (no
CPU ABIs), no
permissions
listed (1
feature:
faketouch)
Samsung
Galaxy S26
(SM-S942U)
APKMirror
[other] (G22)
com.samsung.
gamedriver.sm
8550
Samsung
GameDriver
(SM8550)
Preinstalled in
firmware
Confirmed
empty stub in
developer
inspection
(prevents
per-app driver
switching)
Samsung
SM8550 device
(running vendor
driver
0676.77.1)
Godot #124406
[other] (G25)
com.samsung.
gamedriver.S11
Adreno650
GameDriver -
Adreno
[span_225](star
t_span)[span_2
25](end_span)(
S20/N20),
Samsung
Electronics Co.,
Ltd.
Google Play
Store &
Samsung
Galaxy Store
Updated Dec 7,
202[span_69](s
tart_span)[span
_69](end_span)
0 on Google
Play (launched
Dec 11 2020
per
9to5Google);
permissions not
listed on Play
page
Galaxy S20
and Note 20
devices
Google Play &
9to5Google
[[span_227](sta
rt_span)[span_
227](end_span)
vendor] (G23)
com.qualcomm
.qti.gpudrivers.
canoe.api36
Adreno
Graphics
Drivers,
Preinstalled in
firmware
Version/size/pe
rmissions not in
BAYTON;
Samsung
SM-F971B,
SM-S948U
BAYTON
[report] (G21)
Package Name App Name &
Publisher
Delivery
Channel
Version / Size /
SDK / ABIs /
Permissions
Known Devices
Carrying It
Opened Source
& Label
Qualcomm QTI
(on Samsung)
observed on
Android API 37,
36
com.qualcomm
.qti.gpudrivers.
pineapple.api3
4
Adreno
Graphics
Drivers,
Qualcomm QTI
Preinstalled in
firmware
Version/size/pe
rmissions not in
BAYTON;
observed on
Android API 36,
35
Samsung
SM-S928B,
SM-S928U1,
SM-S921U
BAYTON
[report] (G21)
com.qualcomm
.qti.gpudrivers.
kalama.api33
Adreno
Graphics
Drivers,
Qualcomm QTI
Preinstalled in
firmware
Confirmed
empty stub on
Samsung
SM8550 in
Godot
#124406; API
35, 36, 34 in
BAYTON
Samsung
SM-X716B,
SM-X91[span_
246](start_span
)[span_246](en
d_span)0, and
SM8550 phone
BAYTON &
Godot #124406
[other] (G21,
G25)
com.qualcomm
.qti.gpud[span_
255](start_span
)[span_255](en
d_span)rivers.t
aro.api32,
.msmnile.api30,
.lito.api30,
.sm6150.api30,
.sm7250.api29
Adreno
Graphics
Drivers,
Qualcomm QTI
Preinstalled in
firmware
Version/size/pe
rmissions not in
BAYTON; API
29–35
Samsung
(SM-F721B,
SM-G973U),
OnePlus
(HD1903),
Xiaomi
(M2101K6G),
Fairphone
(FP4), HMD
(Nokia 8.3 5G)
BAYTON
[report] (G21)
2. NOT VERIFIED Package Leads (Seen in Search
Snippets Only, Not Opened Directly)
Per Section 1 and Section 8, the following package metadata appeared in search snippets
whose full pages were not opened (or were truncated in the browser view) and are recorded
strictly under NOT VERIFIED:
●​ c[span_73](start_span)[span_73](end_span)om.qualcomm.qti.gpudr[span_233](star
t_span)[span_233](end_span)ivers.sun.api35: Truncated from the opened bayton.org
excerpt, while search snippets for
bayton.[span_234](start_span)[span_234](end_span)org and
universal-android-debloater-next-gen[span_235](start_span)[span_235](end_span)eration
#1[span_236](start_span)[span_236](end_span)455 describe it as "Adreno Graphics
Drivers — updatable driver APK for Qualcomm platform codename sun; api35 is the
Android 15 driver ABI build" on Samsung (SM-S931B, SM-S936B, SM-F966W,
SM-S937B, SM-S938B) and OnePlus 13 (CPH2653) across API 35, 36, 37, and a
Realme Android 15 vendor dump snippet
(babadook.keenetic[span_237](start_span)[span_237](end_span).link) shows
/vendor/app/com.qualcomm.qti.gpudrivers.sun.api35/com.qualcomm.qti.gpudrivers.sun.a
pi35.apk has size 8,503 bytes (~8.3 KB — an empty stub).
●​ Sibling Samsung GameDriver APKMirror search snippets:
com.samsung.gamedriver.ex2500 (16.0.00.0 at
12.[span_239](start_span)[span_239](end_span)79 KB / 13,101 bytes, API 36, noarch on
SM-F766U; 17.0.00.0 at 20.86 KB / 21,357 bytes, API 37),
com.sa[span_240](start_span)[span_240](end_span)msung.gam[span_241](start_span)[s
pan_241](end_span)edriver.sm8550 (13.0.00.0 at 24.76 KB / 25,355 bytes, API 33),
com.samsung.gamedriver.sm8450 (12.0.00.0 at 16.18 KB),
com.samsung.gamedriver.sm8350 (15.0.00.0 at 12.77 KB),
com.samsung.gamedriver.sm8250 (13.0.00.0 at 24.75 KB),
com.samsung.gamedriver.sm8150 (12.0.00.0 at 16.21 KB), and 2020 Play Store releases
com.samsung.gamedriver.S11Adreno650 (10.0.02.1 at 50.73 MB /
53,[span_242](start_span)[span_242](end_span)196,109 bytes, arm64-v8a, armeabi-v7a)
and com.samsung.gamedriver.S11MaliG77 (10.0.02.1 at 61.22 MB / 64,189,772 bytes).
3. Official Qualcomm and Samsung Statements on
Snapdragon 8 Elite Driver Updates
Qualcomm: Opening Qualcomm's official Adreno product page
(https://www.qualcomm.com/processors/adreno) found no statement offering Google Play
Store or Galaxy Store GPU driver updates for the Snapdragon 8 Elite generation and no
mention of the Galaxy Z Fold 7 (G24). (Not verified search-snippet context: Qualcomm's
February 2025 Snapdragon 8 Elite software-support post covers 8 years of OEM-delivered
Android OS and ACK kernel updates with no Play Store GPU driver mention, while Qualcomm's
2025–2026 standalone Adreno driver downloads target Windows on Snapdragon X Series.)
Samsung: Samsung's official Google Play Store listing for GameDriver - Adreno (S20/N20)
(https://play.google.com/store/apps/details?id=com.samsung.gamedriver.S11Adreno650, last
updated Dec 7, 2020) states verbatim: "Game drivers to enable best gaming experience with
improved graphics performance on Galaxy devices", "GPU drivers for enhanced gaming
experience", and "This release supports the following games: Black Desert, Fortnite, Call of
Duty: Mobile. Game GPU driver support will continue to expand to other games" (G23). On 11
Dec 2020, 9to5Google reported the launch for Galaxy S20 and Note 20 devices on Google Play
Store and Samsung Galaxy Store, quoting Samsung: "Samsung keeps working closely with
more than 50 partners including game studio, publisher, tool developers, game engine
companies, and GPU vendors". Neither Samsung nor Qualcomm has published any Play Store
or Galaxy Store GameDriver listing for Snapdragon 8 Elite (SM8750) or named the Galaxy Z
Fold 7 on an updatable GPU driver page (G23, G24).
4. C7: Licence and Distribution Terms
Neither com.qualcomm.qti.gpudrivers.sun.api35 nor com.samsung.gamedriver.sm8750 has an
official public store listing or download page, so no standalone package licence or
distribution terms are shown publicly for either package (G34). On Samsung's 2020
GameDriver - Adreno (S20/N20) Play Store listing
(https://play.google.com/store/apps/details?id=com.samsung.gamedriver.S11Adreno650), no
custom Samsung licence text appears; the page links Google Play "Terms of
S[span_256](start_span)[span_256](end_span)ervice", which bind Google Play end users
downloading from the store (G34). Preinstalled files inside /system and /vendor on SM-F966U1
are governed by the on-device Samsung and Qualcomm firmware end-user licence agreements
accepted on the phone (binding the device end user). === END FILE ===
=== FILE: P3-qualcomm-gpu-driver-package/driver-versions.md ===
C3: Public Qualcomm Adreno 8xx Driver
Builds
Relationship to
com.qualcomm.qti.gpudrivers.sun.api35
No opened source ties any package version of com.qualcomm.qti.gpudrivers.sun.api35
to any Qualcomm Adreno driver build (G31). Every non-firmware Adreno 8xx driver build
documented in opened repositories and issue reports (512.842.6, 842.8, v891.7, v891.11,
v891.14, v891.17) circulates as a user-space adrenotools .zip archive extracted from third-party
OEM firmware (Xiaomi, Honor) or GameHub and loaded inside individual apps, never from
ro.gfx.driver.1 (G26, G27, G28, G30, G31).
1. Driver Builds Verified From Opened Pages (Plus
Project Baseline)
Version
String
Build Hash Compiler
Version
Build Date
(vs
Release/Up
load Date)
Vulkan
Version
Reported
Phone /
GPU Seen
On
Firmware
vs Package
Opened
Source
Link &
Label
512.800.39
(0x803200
27)
4316f069ec
(stated in
brief; NOT
VERIFIED
in opened
pages)
E031.47.18
.30 (stated
in brief;
NOT
VERIFIED
in opened
pages)
25 Apr
2025
(stated in
brief;
174560438
9 = 25 Apr
2025 UTC)
1.3.284
(stated in
brief)
Samsung
Galaxy Z
Fold 7
SM-F966U
1
(F966U1U
ES5AYJ3,
Adreno
830); also
SM-F966B
(default
driver) in
azahar#15
59
Built into
Samsung
Android 16
(One UI
8.0)
firmware
Project
brief
baseline &
https://githu
b.com/azah
ar-emu/aza
har/issues/
1559
[report]
0800.64.8 0603ba43d E031.47.18 NOT NOT Samsung Built into https://githu
Version
String
Build Hash Compiler
Version
Build Date
(vs
Release/Up
load Date)
Vulkan
Version
Reported
Phone /
GPU Seen
On
Firmware
vs Package
Opened
Source
Link &
Label
2 .56 VERIFIED
in orbis#23
(brief says
June 2026)
VERIFIED
in orbis#23
Galaxy Z
Fold 7
(Snapdrago
n 8 Elite,
Adreno
830)
newer
Samsung
Fold 7
firmware
(brief
identifies
as One UI
9)
b.com/sarg
unv/orbis/is
sues/23
[report]
(G29)
512.842.6
(qualcomm
-842.6-k11
mch1)
957cf69fc5,
Iab8da11f9
2,
175638195
8
E031.50.19
.01
08/28/25
(28 Aug
2025
internal
build; P3's
27 Oct
2025 was a
community
GitHub
upload
date)
1.4.295 Adreno
(TM) 840
(Vendor
0x5143,
Device
0x44050A3
1)
Loaded
from
user-space
adrenotools
package
(vulkan.ad0
7xx.so)
https://githu
b.com/yass
insolim/aw-
recomp/iss
ues/18
[other]
(G27)
842.8
(adreno-dri
ver-84[spa
n_151](star
t_span)[spa
n_151](end
_span)[spa
n_159](star
t_span)[spa
n_159](end
_span)2.8.z
ip)
NOT
VERIFIED
in opened
pages
NOT
VERIFIED
in opened
pages
NOT
VERIFIED
internal
build date
(uploaded
Oct 2025 in
search
snippets)
1.4.318
(configured
in Termux
ICD JSON)
Galaxy Z
Fold 7
(fold7 in
Termux) &
vivo iQOO
16
(SM8975,
Adreno
850)
Loaded
from
user-space
.zip archive
in Termux /
Eden
https://githu
b.com/saba
mdarif/term
ux-desktop/
issues/235
[report] &
https://githu
b.com/ede[
span_275](
start_span)
[span_275]
(end_span)
n-emulator/
Issue-R[sp
an_276](st
art_span)[s
pan_276](e
nd_span)e
ports/issue
s/798
[other]
(G28)
V@0842.4
4.1
78e6e1f34
4,
N[span_27
7](start_sp
06/08/26 (8
Jun 2026)
1.4.0
(system
Adreno
(TM) 840
Built into
OEM
https://githu
b.com/[spa
Version
String
Build Hash Compiler
Version
Build Date
(vs
Release/Up
load Date)
Vulkan
Version
Reported
Phone /
GPU Seen
On
Firmware
vs Package
Opened
Source
Link &
Label
(OpenGL
ES 3.2)
I0dcba155e
e,
178092203
2
an)[span_2
77](end_sp
an)OT
VERIFIED
in log
declared
feature)
device in
aw-recomp
#18
system
firmware
n_280](star
t_span)[spa
n_280](end
_span)yass
insolim/aw-
recomp/iss
ues/18
[other]
512.891.7
(v891.7)
NOT
VERIFIED
in opened
pages
NOT
VERIFIED
in opened
pages
Released
05 Oct
2026 19:49
on
StevenMXZ
(extracted
from Honor
firmware)
1.4.351 vivo iQOO
16
(V2606A,
SM8975,
Adreno
850,
Android
API 37) &
Honor A8xx
firmware
System
firmware on
iQOO 16 /
Honor;
extracted
adrenotools
.zip on
StevenMXZ
https://githu
b.com/eden
-emulator/I
ssue-Repor
ts/issues/7
98 [other] &
https://githu
b.com/Stev
enMXZ/Adr
eno-Tools-
Drivers/rele
ases
[report]
(G26, G30)
v891.11 NOT
VERIFIED
in opened
pages
NOT
VERIFIED
in opened
pages
Released
23 Oct
2026 21:45
on
StevenMXZ
NOT
VERIFIED
in opened
pages
Extracted
from
Xiaomi
sources for
Adreno
A8xx
Extracted
user-space
adrenotool[
span_284](
start_span)
[span_284]
(end_span)
s .zip
package
https://gith[
span_285](
start_span)
[span_285]
(end_span)
ub.com/Ste
venMXZ/Ad
reno-Tools-
Drivers/rele
ases
[repor[span
_286](start
_span)[spa
n_286](end
_span)t]
(G26)
v891.14
(891.14)
NOT
VERIFIED
in opened
pages
NOT
VERIFIED
in opened
pages
Released
06 Nov
2026 00:23
on
StevenMXZ
NOT
VERIFIED
(P3 states
1.3.351,
whereas
Adreno
A8xx
Extracted
user-space
adrenotools
.zip
package
https://githu
b.com/Stev
enMXZ/Adr
eno-Tools-
Drivers/rele
Version
String
Build Hash Compiler
Version
Build Date
(vs
Release/Up
load Date)
Vulkan
Version
Reported
Phone /
GPU Seen
On
Firmware
vs Package
Opened
Source
Link &
Label
sibling
512.891.7
reports
1.4.351)
ases
[report]
(G26, G30)
v891.17
(891.17)
NOT
VERIFIED
in opened
pages
NOT
VERIFIED
in opened
pages
Released
24 Nov
2026 16:32
on
StevenMXZ
NOT
VERIFIED
in opened
pages
Adreno
A8xx
Extracted
user-space
adrenotools
.zip
package
https://githu
b.com/Stev
enMXZ/Adr
eno-Tools-
Drivers/rele
ases
[report]
(G26)
v886.6
(A7xx
check)
NOT
VERIFIED
in opened
pages
NOT
VERIFIED
in opened
pages
Released
24 Nov
2026 18:06
on
StevenMXZ
NOT
VERIFIED
in opened
pages
Adreno
A7xx only
(Android
13+), not
Adreno
A8xx
Extracted
user-space
adrenotools
.zip
package
https://githu
b.com/Stev
enMXZ/Adr
eno-Tools-
Drivers/rele
ases
[report]
(G26)
2. NOT VERIFIED Driver Leads (Seen Only in
Un-opened Search Snippets)
●​ deviceinfohw.ru search snippets: Show OpenGL ES strings 3.2 V@0800.39
(GIT@4316f069ec, I2417731fa9, 1745604389) (Date:04/25/25) and 3.2 V@0800.64.8
(GIT@0603ba43d2, Id52d3f334b, 1782110333) (Date:06/22/26) on Adreno 830.
●​ Swap2-Native and peanuts-native#791 search snippets: Report 891.14 and 891.17
loaded via app-internal custom driver pickers on POCO F7 Ultra (SM8750, Adreno 830).
●​ crueter/GameHub-8Elite-Drivers and Qualcomm forum search snippets: Mention
800.51 (uploaded 13 Sep 2025) and firmware driver 512.842.19 on an OPPO SM8850
(Adreno 840) device. === END FILE ===
=== FILE: P3-qualcomm-gpu-driver-package/public-reports.md ===
C4: Public Reports of Phones Loading
Pre-Release or Updatable Drivers
(Android 15–17)
Summary Finding
Across all opened pages, there is no report of a Galaxy Z Fold 7—or any Snapdragon 8
Elite phone on Android 15, 16, or 17—loading a non-system GPU driver through
Android's ro.gfx.driver.1 (com.qualcomm.qti.gpudrivers.sun.api35) or ro.gfx.driver.0
(com.samsung.gamedriver.sm8750) updatable-driver slot (G33).
1. Opened Reports Addressing Android's Updatable /
Pre-Release Driver Slot
Godot Engine Issue #124406 — Samsung Updatable and Pre-Release
Packages Confirmed as Stubs
In https://github.com/godotengine/godot/issues/124406 (last updated 27 Nov 2026), a developer
investigating Vulkan behavior on a Samsung Snapdragon 8 Gen 2 (SM8550) phone checked
Android's per-app Developer Options driver preference and the two firmware-configured
updatable driver packages (com.samsung.gamedriver.sm8550 and
com.qualcomm.qti.gpudrivers.kalama.api33) (G25). Both packages were confirmed to be empty
stubs, so per-app driver preferences could not switch GPU drivers and the device always
loaded the default vendor firmware driver (0676.77.1), with no crash or boot issue. Reliability is
high ([other]): it directly matches APKMirror's 12.79 KB (13,101 bytes) stub size on
com.samsung.gamedriver.sm8850 and AOSP chooseDriver()'s silent fallback when chooseAbi()
returns null (G12, G22, G25).
FauxVkDB Device Index — Snapdragon 8 Elite (SM8750) Reports Use
App-Level Custom Drivers, Zero Fold 7 Entries
Opening https://fauxvkdb.canonspike.com/ on 5 Dec 2026 UTC showed SM8750 Adreno (TM)
830 entries for Samsung Galaxy S25 (2 drivers, 3 reports, latest 14 Oct 2026 UTC), Galaxy
S25+ (1 driver, 2 reports, latest 12 Oct 2026 UTC), and three Galaxy S25 Ultra listings (up to 5
drivers and 11 reports, latest 4 Dec 2026 15:56 UTC), with no Galaxy Z Fold 7 entry (G32,
G33). Those multi-driver entries come from FauxVkTest's in-app adrenotools .zip loader rather
than Android's ro.gfx.driver.1 slot, and https://fauxvkdb.canonspike.com/support could not be
opened due to client-side rendering (G32).
2. Disambiguation: Opened Fold 7 and Adreno 8xx
Reports Using User-Space Archives (Not
ro.gfx.driver.1)
In every opened report where a non-stock Qualcomm driver (842.6 or 842.8) ran on a Galaxy Z
Fold 7 or other Adreno 8xx device, the user loaded unpacked .so binaries inside an app or
Termux environment rather than Android's ro.gfx.driver.1 slot:
1.​ https://github.com/sabamdarif/termux-desktop/issues/235 (Galaxy Z Fold 7,
fold7[span_170](start_span)[span_170](end_span)[span_172](start_span)[span_172
](end_span)): Unpacked adreno-driver-842.8.zip (Bionic libc.so-linked binaries, Vulkan
ICD 1.4.318) inside Termux and bridged OpenGL via virgl_test_server + Zink; direct
execution inside Debian proot failed due to libc.so vs libc.so.6, while Termux-side Zink
acceleration succeeded (G28).
2.​ https://github.com/yassinsolim/aw-recomp/issues/18 (updated 4 Dec 2026, Adreno
840): Loaded qualcomm-842.6-k11mch1 (512.842.6, build 957cf69fc5, 08/28/25, Vulkan
1.4.295) via adrenotools (vulkan.ad07xx.so) alongside three Turnip builds (G27).
3.​ https://github.com/eden-emulator/Issue-Reports/issues/798 (vivo iQOO 16 V2606A,
SM8975, Adreno 850, API 37): Compared firmware driver Qualcomm 512.891.7 (Vulkan
1.4.351) against an imported Qualcomm 842.8 package and DD Turnip v0.4.0 inside
Eden (G30).
3. NOT VERIFIED Community Leads (Un-opened
Search Snippets)
Search snippets from Reddit and XDA (r/oneui,
xdaforums.com/t/change-graphics-driver-t220.4638913/) instruct Samsung users to write
package names into updatable_driver_prerelease_opt_in_apps using SetEdit
(WRITE_SECURE_SETTINGS), reporting no crashes but providing zero dumpsys gpu or
vulkaninfo verification that any driver switched. By AOSP chooseDriverInternal(), setting that key
for a non-debuggable game lacking com.android.graphics.developerdriver.enable="true" on a
user build is a silent no-op (G10). Separately, a Samsung UK Community snippet
(eu_11998604) warns that forcing the unrelated Developer Options Experimental: Enable
ANGLE toggle (persi[span_287](start_span)[span_287](end_span)st.graphics.egl) prevented
booting and required a factory reset—do not touch Enable ANGLE on One UI. === END FILE
===
=== FILE: P3-qualcomm-gpu-driver-package/phone-checks.md ===
C6: On-Phone Commands (Read-Only
Checks Versus State-Changing
Commands)
Evaluation of Draft P4
Draft P4's first command (pm list packages -f), second command (dumpsys package), and undo
command (settings delete global updatable_driver_prerelease_opt_in_apps) work without root
because com.android.shell holds DUMP and WRITE_SECURE_SETTINGS in
packages/Shell/AndroidManifest.xml (lines 52 and 58) (G15). Two parts of P4 require correction
before touching the phone:
1.​ Do NOT pull base.apk (P4 item 3): Project rules forbid copying APKs off the phone,
vendor-preinstalled APKs under /vendor/app/<pkg>/ are typically named <pkg>.apk rather
than base.apk, and SELinux on a locked user build can deny shell direct file reads under
/vendor/app (Permission denied). Instead, dumpsys package (Check 4 below) queries
system_server for primaryCpuAbi, proving cleanly whether native .so libraries exist
(arm64-v8a) or the package is an empty placeholder (primaryCpuAbi=null) (G12, G15,
G22).
2.​ Read dumpsys gpu --gpustats (P4 item 4) by matching driverVersionCode: In
GpuStatsTest.cpp (cbb331be5dfb4b7bdfcd67ece7c26bc8e7db09f1), driverPackageName
= ... is printed in the global driver summary blocks, while each per-app block
(appPackageName = ...) identifies the loaded driver via driverVersionCode = 0 (system)
versus a non-zero APK versionCode (G17).
List A: Read-Only Checks (Change Nothing on the
Phone, Need No Root)
1.​ Check the firmware's two driver-slot properties and system driver build timestamp
[lead] (property names verified in GraphicsEnvironment.java at b27fecd0ffb3 and
GpuService.cpp lines 254–259; G7, G16):​
adb shell "getprop ro.gfx.driver.0; getprop ro.gfx.driver.1;
getprop ro.gfx.driver_build_time"​
Whether placeholder or real driver, this prints com.samsung.gamedriver.sm8750,
com.qualcomm.qti.gpudrivers.sun.api35, and an epoch integer (or blank if unset). An
empty line for ro.gfx.driver.1 means F966U1UES5AYJ3 defines no pre-release slot; stop
there if empty.
2.​ Check gpuservice driver-slot registration [lead] (GpuService.cpp doDump lines 176,
190–191, 250–260 explicitly allow AID_SHELL; G16):​
adb shell dumpsys gpu --gpudriverinfo​
Prints Stable Game Driver: com.samsung.gamedriver.sm8750 and Pre-release Game
Driver: com.qualcomm.qti.gpudrivers.sun.api35 (or unsupported if unset). If empty, run
adb shell service check gpu to verify gpuservice is running.
3.​ List installed APK file paths for both driver packages [inferred] (standard pm package
query using shell permissions in G15):​
adb shell "pm list packages -f | grep -i -e gamedriver -e
gpudrivers"​
Prints package:<apk_path>=com.samsung.gamedriver.sm8750 and
package:<apk_path>=com.qualcomm.qti.gpudrivers.sun.api35. An empty answer means
neither package is installed on SM-F966U1, so chooseDriver() will always fall back to
system (G12).
4.​ Inspect PackageManager ABI and metadata for sun.api35 and sm8750 (decisive
check, no file pull) [inferred] (follows from chooseDriver() / chooseAbi() in G12, DUMP
permission in G15, and stub metadata in G22):​
adb shell "dumpsys package com.qualcomm.qti.gpudrivers.sun.api35 |
grep -E
'versionCode|versionName|codePath|legacyNativeLibraryDir|primaryCp
uAbi|secondaryCpuAbi|extractNativeLibs|flags=|build_time'"​
If sun.api35 is an empty placeholder stub, this prints primaryCpuAbi=null, meaning zero
matching .so libraries exist and chooseDriver() will always return false. If it holds a real
driver, this prints primaryCpuAbi=arm64-v8a, extractNativeLibs=false, flags=[ SYSTEM ...
], and (if present) com.android.graphics.driver.build_time. Repeat the exact command for
com.samsung.gamedriver.sm8750.
5.​ Check on-device APK byte size and zip TOC in-place (without copying off-phone)
[inferred] (follows from 13,101-byte stub in G22 vs multi-megabyte .so drivers):​
adb shell "stat -c '%s %n'
/vendor/app/com.qualcomm.qti.gpudrivers.sun.api35/*.apk; unzip -l
/vendor/app/com.qualcomm.qti.gpudrivers.sun.api35/*.apk"​
(Substitute the exact APK path printed by Check 3 if different.) If placeholder, stat prints
roughly 8000–26000 bytes and unzip
-l[span_193](start_span)[span_193](end_span)[span_197](start_span)[span_197](end_sp
an) shows only AndroidManifest.xml, resources.arsc, and META-INF/* with no
lib/arm64-v8a/*.so. If real driver, stat prints tens of megabytes and
un[span_74](start_span)[span_74](end_span)zip -l lists lib/arm64-v8a/*.so plus
assets/sphal_libraries.txt. If this returns Permission denied, SELinux blocks shell from
reading /vendor/app directly—ignore it and rely on Check 4 (primaryCpuAbi), which
already read the package via system_server.
6.​ Read all six Settings.Global updatable-driver keys before any test [inferred] (follows
from Settings.Global keys in G11 and SettingsProvider in G14): ```sh adb shell "for k in
updatable_driver_all_apps updatable_driver_prerelease_opt_in_apps
updatable_driver_production_opt_in_apps updatable_driver_production_opt_out_apps
updatable_driver_production_allowlist updatable_driver_production_denylist; do printf
'%s=' $k; settings get global $k; done"​
Clean stock state prints `null` (or `0` for
`updatable_driver_all_apps`). If a target app appears in
`updatable_driver_production_opt_out_apps`, that opt-out
wil[span_314](start_span)[span_314](end_span)[span_317](start_span
)[span_317](end_span)l block
`updatable_driver_prerelease_opt_in_apps` (G11).​
​
7.​ Check whether a target test app (GameNative, Banana Native, Dolphin) passes
enablePrereleaseDriver [inferred] (follows from G8 and G10):​
adb shell "dumpsys package <app_package_name> | grep -E -C 1
'flags=\[|developerdriver\.enable'"​
The app can use ro.gfx.driver.1 on this locked user phone only if flags=[ ... ] contains
DEBUGGABLE OR com.android.graphics.developerdriver.enable is present. If neither
appears, opting the app in via adb will silently run system (512.800.39).
8.​ Read active gpuservice per-driver and per-app loading statistics [doc] (confirmed by
GpuService.cpp lines 188–189 and GpuStatsTest.cpp at
cbb331be5dfb4b7bdfcd67ece7c26bc8e7db09f1; G16, G17):​
adb shell dumpsys gpu --gpustats​
If placeholder (or not opted in), only driverPackageName = system (driverVersionCode =
0) appears in the global section, and appPackageName = <pkg> shows
driverVersionCode = 0. If a real driver in sun.api35 loaded, a global block shows
driverPackageName = com.qualcomm.qti.gpudrivers.sun.api35 with its non-zero
driverVersionCode, and appPackageName = <pkg> shows that same non-zero
driverVersionCode alongside vkDriverLoadingTime:.
List B: Changes State (Run ONLY If Check 4 Finds
arm64-v8a and Check 7 Succeeds)
Caution: Settings.Global writes persist across reboots (G14). Never set
updatable_driver_all_apps=1 or 2, and never toggle Developer Options Experimental: Enable
ANGLE.
1.​ Opt one eligible app (<app_package_name>) into ro.gfx.driver.1 and restart its
process (after confirming via Check 6 that <app_package_name> is not in
updatable_driver_production_opt_out_apps) (G11, G15):​
adb shell settings put global
updatable_driver_prerelease_opt_in_apps <app_package_name>​
adb shell am force-stop <app_package_name>​
Launch <app_package_name>, then run Read-Only Check 8 (adb shell dumpsys gpu
--gpustats) to verify driverVersionCode (G17).
2.​ Undo the opt-in and restore stock driver selection (G14, G15):​
adb shell settings delete global
updatable_driver_prerelease_opt_in_apps​
adb shell settings delete global updatable_driver_all_apps​
adb shell am force-stop <app_package_name>​
(If Check 6 showed a prior value in updatable_driver_prerelease_opt_in_apps, restore
that value with settings put global instead of delete.) === END FILE ===
Works cited
1. Bug scope · Issue #18 · yassinsolim/aw-recomp - GitHub,
https://github.com/yassinsolim/aw-recomp/issues/18 2. Android system app database | Jason
Bayton, https://bayton.org/android/android-system-app-database/ 3.
core/java/android/os/GraphicsEnvironment.java - Git at Google,
https://android.googlesource.com/platform/frameworks/base/+/b27fecd0ffb3/core/java/android/o
s/GraphicsEnvironment.java 4. services/gpuservice/GpuService.cpp -
platform/frameworks/native,
https://android.googlesource.com/platform/frameworks/native/+/main/services/gpuservice/GpuS
ervice.cpp 5. packages/SettingsProvider/src/com/android/providers/settings,
https://android.googlesource.com/platform/frameworks/base/+/97e5130234bcdc1c4a705be4e54
8302934499bd4/packages/SettingsProvider/src/com/android/providers/settings/SettingsProvider
.java 6. GameDriver - Adreno (S20/N20) - Apps on Google Play,
https://play.google.com/store/apps/details?id=com.samsung.gamedriver.S11Adreno650 7.
Integrated GPU chipset | Qualcomm Adreno GPU,
https://www.qualcomm.com/processors/adreno 8.
core/java/android/os/GraphicsEnvironment.java - Google Git,
https://android.googlesource.com/platform/frameworks/base/+/HEAD/core/java/android/os/Grap
hicsEnvironment.java 9. android-17.0.0_r2 - platform/manifest - Git at Google,
https://android.googlesource.com/platform/manifest/+/android-17.0.0_r2 10.
com.qualcomm.qti.gpudrivers.sun.api35 « app « vendor,
https://babadook.keenetic.link/dumps/realme/re602cl1/-/tree/qssi-user-15-AP3A.240617.008-17
57338470155-release-keys--ALLNET/vendor/app/com.qualcomm.qti.gpudrivers.sun.api35 11.
pkg(onyx): add 22 unlisted packages from POCO F7 — HyperOS 3,
https://github.com/Universal-Debloater-Alliance/universal-android-debloater-next-generation/iss
ues/1455 12. Samsung Exynos2500 GameDriver 16.0.00.0 (Android 16+),
https://www.apkmirror.com/apk/samsung-electronics-co-ltd/samsung-exynos2500-gamedriver/sa
msung-exynos2500-gamedriver-16-0-00-0-release/samsung-exynos2500-gamedriver-16-0-00-0
-android-apk-download/ 13. Samsung GameDriver - Adreno (S20/N20) 10.0.02.1 - APKMirror,
https://www.apkmirror.com/apk/samsung-electronics-co-ltd/samsung-gamedriver-adreno-s20-n2
0/samsung-gamedriver-adreno-s20-n20-10-0-02-1-release/samsung-gamedriver-adreno-s20-n2
0-10-0-02-1-android-apk-download/ 14. Samsung Exynos2500 GameDriver 17.0.00.0 (Android
17+),
https://www.apkmirror.com/apk/samsung-electronics-co-ltd/samsung-exynos2500-gamedriver/sa
msung-exynos2500-gamedriver-17-0-00-0-release/samsung-exynos2500-gamedriver-17-0-00-0
-android-apk-download/ 15. Samsung SM8550 GameDriver 13.0.00.0 - APKMirror,
https://www.apkmirror.com/apk/samsung-electronics-co-ltd/samsung-sm8550-gamedriver/sams
ung-sm8550-gamedriver-13-0-00-0-release/samsung-sm8550-gamedriver-13-0-00-0-android-ap
k-download/ 16. Device SM-S938U, http://deviceinfohw.ru/devices/item.php?item=127324 17.
Device XQ-FS54, https://deviceinfohw.ru/devices/item.php?item=127143 18. Question - Change
graphics driver T220 | XDA Forums,
https://xdaforums.com/t/change-graphics-driver-t220.4638913/ 19. Graphics Setting you should
try : r/oneui - Reddit,
https://www.reddit.com/r/oneui/comments/1bqqe3c/graphics_setting_you_should_try/ 20. Isn't it
supposed to use Vulkan instead of OpenGL?,
https://community.samsung.com/uk-bp/conversations/discussion/isn-t-it-supposed-to-use-vulkan
-instead-of-opengl/eu_11998604 21. [REQUEST] Galaxy Z Fold 7 System Props Dump (No
Root Needed),
https://xdaforums.com/t/request-galaxy-z-fold-7-system-props-dump-no-root-needed.4781263/
22. Gaming on Snapdragon now faster with Google and updateable,
https://www.qualcomm.com/news/onq/2020/03/gaming-snapdragon-now-faster-google-and-upd
ateable-gpu-drivers 23. Releases · eden-emulator/GameHub-8Elite-Drivers - GitHub,
https://github.com/crueter/GameHub-8Elite-Drivers/releases?ysclid=min4chkp3426083883 24.
Releases · zoerakk/qualcomm-adreno-driver - GitHub,
https://github.com/zoerakk/qualcomm-adreno-driver/releases 25. Releases ·
Pipetto-crypto/Adrenotools-Drivers - GitHub,
https://github.com/Pipetto-crypto/Adrenotools-Drivers/releases 26. Samsung GameDriver - Mali
(S20/N20) 10.0.02.1 - APKMirror,
https://www.apkmirror.com/apk/samsung-electronics-co-ltd/samsung-gamedriver-mali-s20-n20/s
amsung-gamedriver-mali-s20-n20-10-0-02-1-release/samsung-gamedriver-mali-s20-n20-10-0-0
2-1-android-apk-download/ 27. Download Samsung SM8450 GameDriver APKs for Android,
https://www.apkmirror.com/apk/samsung-electronics-co-ltd/samsung-sm8450-gamedriver/ 28.
Samsung SM8250 GameDriver 13.0.00.0 - APKMirror,
https://www.apkmirror.com/apk/samsung-electronics-co-ltd/samsung-sm8250-gamedriver/sams
ung-sm8250-gamedriver-13-0-00-0-release/ 29. Samsung SM8150 GameDriver 12.0.00.0
(Android 12+) - APKMirror,
https://www.apkmirror.com/apk/samsung-electronics-co-ltd/samsung-sm8150-gamedriver/sams
ung-sm8150-gamedriver-12-0-00-0-release/samsung-sm8150-gamedriver-12-0-00-0-android-ap
k-download/ 30. Samsung SM8350 GameDriver (Android 15+) APKs - APKMirror,
https://www.apkmirror.com/apk/samsung-electronics-co-ltd/samsung-sm8350-gamedriver/varian
t-%7B%22minapi_slug%22%3A%22minapi-35%22%7D/ 31. Snapdragon X Series – Get the
latest Qualcomm Adreno GPU driver,
https://www.qualcomm.com/developer/blog/2025/10/upgrade-latest-graphics-driver-snapdragon-
x-elite-devices-310121 32. Qualcomm extends support for updates on Android devices with,
https://www.qualcomm.com/news/onq/2025/02/qualcomm-extends-support-for-updates-on-andr
oid-devices-with-snapdragon-8-elite 33. Releases · mamcjr/Swap2-Native - GitHub,
https://github.com/mamcjr/Swap2-Native/releases 34. Hogwarts Legacy (0100F7E00C70E000,
v1.0.5 / 327680 ... - GitHub, https://github.com/igawa6/peanuts-native/issues/791 35. GitHub -
mamcjr/Swap2-Native: Switch 2 games running natively on,
https://github.com/mamcjr/Swap2-Native 36. Android - Qualcomm Support,
https://mysupport.qualcomm.com/supportforums/s/topic/0TOdK0000003DGuWAM/android 37.
FauxVkTest: Vulkan Driver Test - Apps on Google Play,
https://play.google.com/store/apps/details?id=com.faux.vktest&hl=en 38. Start here: which driver
to use, how to install it, and how to get help,
https://www.reddit.com/r/faux123/comments/1xcvzig/start_here_which_driver_to_use_how_to_i
nstall_it/
