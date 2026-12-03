# 01. Which GameNative to run on the Fold 7

> *Corrected 3 Dec 2026:* 13 statements below were overturned by later work; each is marked where it stands.

Written 2 December 2026 from GameNative's own repository (tags, commits and build files read at `645da3f`) and the coverage listed in [sources.md](sources.md). Labels as in the [README](README.md#how-sure-is-this).

## The answer first

- **Keep the official v1.4.1 for the GTA V work that is in progress.** It is the newest release (25 Nov 2026), and every recorded run on the owner's phone was made on it **[F7]**. Changing the app in the middle of the GTA V tests would change two things at once.
- **Try v1.4.2 first as our side-by-side F7 build, not over the official app.** The 1.4.2 prerelease was tagged on 2 December (`645da3f`) **[doc]**. Our four GameNative patches apply to it without a single conflict (checked with `git am` on 2 December; not compiled) **[doc]**. *Corrected 3 Dec 2026 (section 4):* there are five patches now, and the fifth, 0005, applies to it too. *Corrected again 3 Dec 2026 (chain D16.49, D16.35):* the tag moved on 3 Dec to `f674209`, five commits later (47 changes on top of 1.4.1), and all five patches apply there too (plain `git am`, in order; not compiled). The *GameNative F7 build* workflow takes the commit as its `upstream_ref` input, so it is one workflow run (section 5).
- **Do not uninstall the official app to switch builds.** Uninstalling deletes its containers and downloads, which includes GTA V **[doc]** ([kit/gamenative/README.md](../../kit/gamenative/README.md)).

## 1. The release line

| Release | Date (tag commit) | What mattered for a Fold 7 |
|---|---|---|
| v1.3.0 | 14 Oct 2026 | Headless Steam client; Rockstar support (GTA V Legacy among the tested titles) **[doc]** |
| v1.4.0-prerelease | 22 Oct | Gamescope becomes the display server **[doc]** |
| v1.4.0 | 5 Nov | Gamescope is the default on Adreno; Turnip Gen8 V38, Turnip v27.0.0-R1, DXVK 3.1.1 and vkd3d-proton 3.1 join the download list (#2343); "Limiting factor" in the HUD **[doc]** |
| v1.4.1-prerelease | 19 Nov | Optimize; shared shader and FEX caches; themes; local cloud-save backups **[doc]** **[report]** |
| v1.4.1 | 25 Nov | Gamescope fixes (FPS limit, LSFG, cursor, OpenGL games); Proton 11.0-2 rebuild 13 as default; "Rockstar: launch without internet" **[doc]** |
| **v1.4.2-prerelease** | **2 Dec** | 42 changes on top of 1.4.1; the Fold 7 items are listed in section 3 **[doc]**. *Corrected 3 Dec 2026 (chain D16.49):* tagged on 2 Dec at `645da3f`, then moved on 3 Dec to `f674209`: 47 changes on top of 1.4.1. The five of 3 Dec are #2554 (in-game upscaling), #2555 and #2558 (the anti-cheat mode's sync), #2560 (a code-map recorder for Mono and .NET games) and #2561 (a label) |

A prerelease has come about a week before each release this autumn (19 → 25 Nov; 22 Oct → 5 Nov) **[inferred]** from the tag dates. On that pattern 1.4.2 would follow in about a week; nothing published says when **[inferred]**. *Corrected 3 Dec 2026 (the dates in the table above):* the gaps were 6 days for 1.4.1 and 14 days for 1.4.0, so on that pattern 1.4.2 would follow in one to two weeks.

Members get "early access to builds" as well as the paid features (the in-app membership text) **[doc]**. Those builds were not examined here.

## 2. The two official builds are different apps underneath

GameNative is built in four flavours from the same code **[doc]** (`app/build.gradle.kts`):

| Flavour | Who gets it | Android | Target SDK | Notes |
|---|---|---|---|---|
| `legacy` | The APK on GitHub and gamenative.app ("Download") | 8 and newer (min SDK 26) | 28 | ARM64 and 32-bit ARM libraries. This is what the owner runs |
| `modern` | Google Play | 10 and newer (min SDK 29) | 36 | ARM64 only |
| `legacyXr`, `modernXr` | Meta Quest | — | — | Landscape, VR options |

- **Google Play.** GameNative has been on Google Play since about November 2026: AppBrain lists one app from a developer active for "less than a month" with 10,000+ installs, and a 16 November guide says it is "on the Play Store now" **[report]**. That guide says the Play build gave up some features at launch (games added from your own folder, the D drive, the glibc container) and that "not everything has come back" **[report]**.
- **Same package name.** Both use the package `app.gamenative` **[doc]**. Android installs one over the other only when the signatures match. Whether the Play build is signed with the same key as the GitHub APK is not known, so treat a switch between them as an uninstall, which deletes the containers **[inferred]**.
- **Why our F7 patch 0002 is a Play-build patch.** Declaring Samsung's performance library matters for apps that target newer Android versions; the GitHub APK targets SDK 28. The corrections log in the main [README](../../README.md#corrections-log) already records this.

## 3. What 1.4.2-prerelease adds for a Fold 7

All 42 commits between `v1.4.1` and `v1.4.2-prerelease` were read **[doc]**. *Corrected 3 Dec 2026 (chain D16.48, D16.49; `GamescopePayload.kt`, `NeuralscaleSettings.kt` and `PluviaDatabase.kt` at `14c5905`, `645da3f` and `f674209`, read 3 Dec 2026):* since the tag moved to `f674209` on 3 Dec it holds 47; the two rows added at the end of the table cover #2554 and #2560, and [05](05-anti-cheat-mode.md) covers #2555, #2558 and #2561. The ones a Fold 7 owner would notice:

| Change | Pull request | Why it matters here |
|---|---|---|
| **No crash on Android 17** when a custom driver loads (the adrenotools linker trick moved out of a library constructor; the five wrapper archives were replaced) | #2520 (27 Nov) | The owner's phone is on Android 16, so this only matters after a One UI 9 update. STATE.md says not to update yet |
| **USB drives as install targets on Samsung phones**, and Steam downloads that finish on them | #2527 (30 Nov), #2542 (2 Dec) | Samsung mounts a USB drive only at `/mnt/media_rw/<id>`; before this, *Write to external storage* stayed greyed out, then every Steam download to the drive stopped at 0% on its first file. The commits name a Galaxy S25 Ultra and a Z Fold6. The Fold 7 has no memory-card slot, so a USB-C drive is its only external storage |
| **GNAudio**, a third audio driver ("pulseaudio equivalent features and lower cpu usage") | #2476 (30 Nov) | Less CPU for sound is less heat. Bionic containers only. Unmeasured anywhere in this repository |
| **FEX 2611-gn-13** the default for new containers | #2549, #2550, #2552 (1–2 Dec) | Existing containers keep their FEX. gn-10 to gn-13 add code-map recording (see [06](06-privacy-and-uploads.md)). *Corrected 3 Dec 2026 ([03](03-components-for-the-adreno-830.md), section 3; [report 13, Wine and Proton, 02](../13-wine-proton/02-open-questions-answered.md), section 2):* gn-9 to gn-13 add it; gn-9 (targets of indirect jumps) became the default with #2518 on 26 Nov, also after 1.4.1 |
| **Proton 11.0-3** in the download list | #2548 (1 Dec) | Needed for the anti-cheat mode; otherwise a newer base to try. *Corrected 3 Dec 2026 (chain D1.28; GameNative's `ManifestRepository.kt` and `ContainerConfigDialog.kt` at v1.4.1, `14c5905`):* not new in 1.4.2. The download lists come from the manifest on GameNative's master branch, which 1.4.1 also reads, at most once a day, so 1.4.1 already lists Proton 11.0-3 and FEX 2611-gn-9, gn-10, gn-11 and gn-13. What 1.4.2 adds is gn-13 as the default for new containers (the row above) and the switch that needs 11.0-3 (the row below) |
| **"Enable anti-cheat"**: a Steam game's 64-bit programs run as x86-64 Wine processes under FEX | #2548 (1 Dec) | Experimental. Read [05](05-anti-cheat-mode.md) before switching it on. *Corrected 3 Dec 2026 (GameNative's `strings.xml` at `f674209`, line 979; #2561):* the APK built from `f674209` shows the switch as **Enable Anti-Cheat** |
| .NET Framework installed from a game's own installer; quoted programs in pre-install steps | #2551 (2 Dec) | Fewer first-launch failures for games that bring their own .NET installer |
| The "Disable libredirect" setting is gone; its behaviour is the default | #2532 (29 Nov) | One fewer setting; *Faster loading from external storage* works on the GitHub build again (#2533) |
| Rockstar titles owned on Epic; EA and Ubisoft as stores of their own | #2509, #2519 (26 Nov) | GTA V bought on Epic now starts through GameNative's Rockstar helper |
| Cloud-save rules (`*.*` matches files without an extension; sibling files a Steam rule lists) | #2534, #2535 (29 Nov) | Fewer missed saves |
| Steam invites under headless Steam; playtime and "in game" status under Gamescope | #2536, #2524 | Social features work on the default setup |
| Soft keyboard types Cyrillic, CJK and accented letters | #2547 (2 Dec) | — |
| Several HTML5 (RPG Maker, Electron, Construct) fixes | #2512, #2514, #2523, #2543–#2545 | These games run without Wine at all (see [04](04-features-and-settings.md)) |
| Optimize judging rules | #2528–#2531, #2539 | Paid feature; see [04](04-features-and-settings.md) |
| **In-game upscaling** of a game's own DLSS, FSR or XeSS calls ("FSR 4.1 Lite, SGSR 2, XeSS 3.0, FSR 3.1", through NeuralScale) | #2554 (3 Dec) | Off by default, bionic containers only. It also regroups the **Graphics** tab of **Edit container** into six sections: Driver, Display, Translation, Upscaling, Frame Generation and Advanced. *Added 3 Dec 2026 (chain D16.49)* |
| A code-map recorder for Mono and .NET games | #2560 (3 Dec) | Downloaded at a game start only while **Upload FEX code data** is on and GameNative's server asks for its records (see [06](06-privacy-and-uploads.md)). *Added 3 Dec 2026 (chain D16.49)* |

What happens to an existing install when 1.4.2 goes over 1.4.1 **[doc]**:
- Containers keep their Wine, FEX, DXVK and driver versions; only new containers get the new defaults (#2518, #2454: "Existing containers keep the FEX version they have").
- The five wrapper archives replaced by #2520 are downloaded once, at the next launch (the FPS notes, [gtav-gamenative-state.md](../fps/notes/gtav-gamenative-state.md), claim 02).
- An imported Wine such as our F7 Wine 7014 stays installed; nothing in the 42 commits removes imported components.
- *Added 3 Dec 2026 (chain D16.49):* in the build of 3 Dec (`f674209`), the first Gamescope launch fetches a new Gamescope payload, 20261202.1 in place of 20261121.1 (the APK carries none), and every Gamescope container then uses it.
- *Added 3 Dec 2026 (chain D16.48):* the move cannot be undone. 1.4.2 moves the app's database from version 30 to 31, and 1.4.1 has no way down, so 1.4.1 put back over it would most likely fail to start; clearing its data deletes the containers (section 5).

## 4. Builds this repository already makes

The *GameNative F7 build* workflow ([kit/gamenative/README.md](../../kit/gamenative/README.md)) builds GameNative plus patches 0001–0004 as a separate app, `app.gamenative.f7`, signed with the owner's key. *Corrected 3 Dec 2026 ([the workflow](../../.github/workflows/gamenative-f7.yml); GameNative's `app/build.gradle.kts` at `c1dc119`):* the workflow never holds the owner's key. It runs `assembleModernRelease`, and GameNative's release build is signed with its debug signing setup: a saved debug key when the repository secret `F7_DEBUG_KEYSTORE_B64` is set, otherwise a new key on every run. The workflow leaves the APK on `refs/builds/gamenative-f7`, and a session then signs it again with the owner's key (`banana/scripts/sign_apk_v2.py`), as was done for `3686bc9` on 2 Dec **[doc]**. Its last build (`GameNative-F7-3686bc9`, 2 Dec) is on `c1dc119` (30 Nov). *Corrected 3 Dec 2026 ([kit/gamenative/README.md](../../kit/gamenative/README.md)):* patch 0005 (the full Steam client gets Steam's current redistributables manifest) came on 3 Dec. The last build is now `GameNative-F7-51f07a6`, patches 0001–0005 on `c1dc119` (workflow run 47017894477), not yet signed with the owner's key or run on the phone; `3686bc9` (0001–0004) is the build signed with the owner's key on 2 Dec. That base already has the Android 17 fix, USB drives as install targets, GNAudio and the Rockstar-on-Epic change. It lacks the 11 commits after it: the anti-cheat mode with Proton 11.0-3 in the list, FEX gn-10 to gn-13, the fix that lets Steam downloads finish on a Samsung USB drive, the .NET step, the keyboard fix and three HTML5 fixes **[doc]**. *Corrected 3 Dec 2026 (chain D1.28; GameNative's `ManifestRepository.kt` and `DefaultVersion.java` at `c1dc119`):* the list entries do not depend on the build. The F7 build is a release build (`assembleModernRelease`) and reads the manifest on GameNative's master branch, as 1.4.1 does, so it already lists Proton 11.0-3 and FEX 2611-gn-10, gn-11 and gn-13. What it lacks is the switch that needs 11.0-3, and gn-13 as the default: its default is gn-9.

| Patch | Applies to `645da3f` (1.4.2-prerelease)? | Still needed upstream? |
|---|---|---|
| 0001 Power control: refresh-divisor caps and a heat step | Yes, plain `git am` | Yes: upstream's ladder is still cap, 3/4, 1/2 |
| 0002 Samsung Performance SDK library declaration | Yes | Upstream still has no `uses-native-library`; matters only for a build that targets a newer SDK (the Play build) |
| 0003 Upload FEX code data off by default | Yes | Upstream default is still on (`PrefManager.fexCodeMapUploadEnabled` defaults to `true`) |
| 0004 Show CD key | Yes | Upstream has no equivalent |

(Checked on 2 December 2026 by applying each patch with plain `git am` to a branch at `645da3f`. The Kotlin was not compiled and no APK was built.)

*Corrected 3 Dec 2026:* the table lacks 0005, Full Steam client: Steam's current Steamworks Common Redistributables manifest. It applies to `645da3f` too: on 3 December all five patches applied with plain `git am`, in order, to the files they touch, fetched at `645da3f`. 0005 changes only `SteamService.kt` and `SteamUtils.kt`, which are the same at `c1dc119` and `645da3f`, so upstream there still writes the old stand-in manifest. Not compiled. *Corrected again 3 Dec 2026 (chain D16.35):* all five also apply at `f674209`, where the tag points since 3 Dec (plain `git am`, in order, 3 Dec; not compiled). Of the 13 files they change, upstream's 16 commits since `c1dc119` touch only `PrefManager.kt` and `strings.xml`. A build on `c1dc119` therefore lacks 16 commits now, the five of 3 Dec included (section 3).

## 5. How to get each build

| Build | How | Keeps the official app's games? |
|---|---|---|
| Official 1.4.1 (now) | Already installed | — |
| Official 1.4.2-prerelease | GitHub → GameNative → Releases → v1.4.2-prerelease → **gamenative-v1.4.2-prerelease.apk** ("Standard build"; not the `-legacy-xr` file, which is for Quest headsets). Install over 1.4.1. *Corrected 3 Dec 2026 (chain O16.2, D13.50):* the release had no APK on 2 Dec: its workflow run on `645da3f` was cancelled before its release job. GameNative's "Android CI" built test APKs of master that day (Actions artifacts, linked on its Discord); those are not the release. Both release APKs were published on 3 Dec at 13:29 UTC, built from `f674209`. The tag has moved twice and every push rebuilds the APK under the same name, so note its SHA-256 | Yes, if installed over the old app: same package `app.gamenative`, same signing, same versionCode 28 [inferred, not installed]. Going back is the problem: 1.4.2 moves the app's database from version 30 to 31, and 1.4.1 has no way down, so 1.4.1 would most likely fail to start [inferred from the code] |
| F7 build on 1.4.2 | GitHub → ClockworkBlack/Compiler → Actions → **GameNative F7 build** → Run workflow → `upstream_ref` = `645da3f105a03fd8d48e17361d81b15650fd46c1`, side by side on. *Corrected 3 Dec 2026:* the tag moved; use `f674209e7dc2130f4f1495d51a1d7cb7da7550b1`, the commit the official APK was built from (the five patches apply there, `git am`, not built). Write the hash out in full: the workflow's `git fetch --depth 1` cannot fetch a short one | It is a separate app with its own storage; games have to be downloaded or imported there |
| Play Store build | Google Play | No: same package name as the GitHub APK; switching means uninstalling |

## Sources for this page

GameNative repository at `645da3f` (`app/build.gradle.kts`, the `.github/workflows` release files, `git log v1.4.1..v1.4.2-prerelease`), the release tags, and the coverage in [sources.md](sources.md) under "Releases and builds".
