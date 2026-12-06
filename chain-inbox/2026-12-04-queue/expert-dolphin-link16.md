# expert/dolphin, link 19 (queued under link 16): building Dolphin for Android, its invariants and a dependency update

> **Slice:** `expert-dolphin-link16` · **Prefix:** `QM` · **Sections:** 2 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 11 of 13 data lines (src)

> **Folded into the chain on 6 Dec 2026:** QMD1 and QMD5 are chain D25.49, QMD2 and QMD3 D25.50, QMD7 and QMD13 D25.53, QMD8 and QMD12 D25.54, QMD9 D25.55, QMD10 and QMD11 D25.56, QML1 L25.5; QMD4 is held by D42.98 and QMD6 by D26.47 (both cited from M25.2). Each was re-read in the pinned tree (44f6a703); the version-code times 2 is in `build.gradle.kts`.

What a self-built Dolphin APK must respect, re-read at the pinned tree (`44f6a703cbf2`). It belongs to link 19 (and link 4's build rules), not to GameNative's link 16. The fact that matters if the project ever builds Dolphin for the Fold 7: the Android version code is twice the first-parent commit count (plus 1 for a non-release build), so a shallow clone gives an APK that cannot install over the official one; and Dolphin's master now targets SDK 37 with NDK 30 and ships only arm64-v8a and x86_64.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| Invariants | [expert/dolphin/01](../../expert/dolphin/01-tree-build-contributing.md), "Invariants" | QMD1–QMD6 | — |
| 3.6 A build-system or dependency update | [expert/dolphin/11](../../expert/dolphin/11-recipes-and-pitfalls.md), section 3.6 | QMD7–QMD13 | — |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| QMD1 | Dolphin's style is `Source/.clang-format` with clang-format 19 (`Tools/lint.sh`: `REQUIRED_CLANG_FORMAT_MAJOR=19`) | [doc] | src | [expert/dolphin/01](../../expert/dolphin/01-tree-build-contributing.md), "Invariants" | link 19: any F7 patch to Dolphin |
| QMD2 | Dolphin's Android native build is the root CMake build: `externalNativeBuild` points at `../../../CMakeLists.txt` (`Source/Android/app/build.gradle.kts`), so desktop options apply on Android unless the root file overrides them for `ANDROID` | [doc] | src | [expert/dolphin/01](../../expert/dolphin/01-tree-build-contributing.md), "Invariants" | link 19 |
| QMD3 | `Data/Sys/` (Dolphin's own game INIs, GN7.ini among them) reaches the APK by a configure-time `file(COPY …)` in `Source/Android/jni/CMakeLists.txt`; an edited game INI appears in a rebuilt APK only after CMake configures again [inferred] | [doc] | src | [expert/dolphin/01](../../expert/dolphin/01-tree-build-contributing.md), "Invariants" | link 19: D19.55's GN7.ini ships this way |
| QMD4 | Dolphin's Android `versionCode` is `getBuildVersionCode()`: `git rev-list --first-parent --count HEAD` × 2, plus 1 unless HEAD is exactly a tag (`build.gradle.kts`); 1 if git fails. The pinned clone sees 1,491 first-parent commits | [doc] | src | [expert/dolphin/01](../../expert/dolphin/01-tree-build-contributing.md), "Invariants" (it gives the count, not the × 2) | link 19: a build from a shallow clone has a far lower version code than an installed official 2609b and will not install over it [inferred] |
| QMD5 | Every new Dolphin source file gets the copyright and SPDX lines; 28 older files lack them | [doc] | report | [expert/dolphin/01](../../expert/dolphin/01-tree-build-contributing.md), "Invariants" | link 4: as QID1 of `expert-dolphin-link4` |
| QMD6 | Dolphin's emulated-behaviour code is not written by an AI, whatever library it sits in (Dolphin's contributor rules, as `expert/00-ai-rules.md` reads them) | [doc] | src | [expert/dolphin/01](../../expert/dolphin/01-tree-build-contributing.md), "Invariants"; Dolphin `AGENTS.md` (contributions "from humans, not from AI agents") | link 4: C4.2's do-not-build list should name it |
| QMD7 | Dolphin `aeb3fec0` (12 Jul 2026, "Android: Update dependencies and build tools", merged `990b4212` on 13 Jul, PR #14728) moved AGP 9.1.0 → 9.2.1, Kotlin 2.3.20 → 2.4.0, `compileSdk` and `targetSdk` 36 → 37, `ndkVersion` "29.0.14206865" → "30.0.15729638" and the Gradle wrapper 9.4.1 → 9.6.1 | [doc] | src | [expert/dolphin/11](../../expert/dolphin/11-recipes-and-pitfalls.md), section 3.6 | link 19, link 10: Dolphin master targets SDK 37 (Android 17); at the pin `compileSdk = 37`, `targetSdk = 37`, `minSdk = 24`, AGP 9.2.1, Kotlin 2.4.0, Gradle 9.6.1 |
| QMD8 | The same update removed the R8 9.1.34 pin of `336f604b` (23 Mar 2026, "Temporary override for AGP-bundled R8 crash in release minification") from `settings.gradle.kts` | [doc] | src | [expert/dolphin/11](../../expert/dolphin/11-recipes-and-pitfalls.md), section 3.6 | link 19: minor |
| QMD9 | NDK 30's ARM64 signal-context header collided with `GCS_MAGIC` in `Source/Core/Core/HW/GCMemcard/GCMemcardUtils.cpp`, renamed `GCS_FILE_MAGIC` in that update; a `PAGE_SIZE` macro clash on Alpine hit `ICCardReader` (merge `82306472`, 23 Jun 2026) | [doc] | src | [expert/dolphin/11](../../expert/dolphin/11-recipes-and-pitfalls.md), section 3.6 | link 19: a newer NDK can break files an AI may not edit (emulated behaviour) |
| QMD10 | `5f395ab7` (27 Sep 2026, "Android: Set abiFilters for ndk") restricts Dolphin's APK to `arm64-v8a` and `x86_64` (`abiFilters += listOf("arm64-v8a", "x86_64")`); a Compose dependency had made it claim armeabi-v7a and x86 and crash there. Released in 2609a | [doc] | src | [expert/dolphin/11](../../expert/dolphin/11-recipes-and-pitfalls.md), section 3.6 (2609a from the progress report) | link 19 |
| QMD11 | Release-only Android breakage recurs in Dolphin (`b1d81af9`, 29 Jun 2026, "Android: Fix release build"; `336f604b`): build the release variant before trusting a build | [doc] | src | [expert/dolphin/11](../../expert/dolphin/11-recipes-and-pitfalls.md), section 3.6 | link 19: a debug F7 build proves nothing about release minification |
| QMD12 | The update also raised `MaxMetaspaceSize` to 1g in `gradle.properties` and dropped a Kotlin compiler option (`-Xannotation-default-target=param-property`) | [doc] | report | [expert/dolphin/11](../../expert/dolphin/11-recipes-and-pitfalls.md), section 3.6 | link 19: minor |
| QMD13 | Dolphin's minimum Android at the pin is `minSdk = 24` (Android 7.0) | [doc] | src | [expert/dolphin/11](../../expert/dolphin/11-recipes-and-pitfalls.md), section 3.6 (read in `build.gradle.kts`) | link 19: no constraint on the Fold 7 |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|
| QML1 | An F7 build of Dolphin, if ever made, needs a full-history clone (or a set version code) to install as an update over the official app, NDK 30 and a release-variant build; otherwise it installs side by side only under a changed application ID | QMD4, QMD7, QMD11 | link 19, link 4: the same trap as Banana Native's key change (D18.3) |

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|

## Corrections found

None.
