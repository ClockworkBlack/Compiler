# expert/dolphin, link 19 (queued under link 16): building Dolphin for Android, its invariants and a dependency update

> **Slice:** `expert-dolphin-link16` · **Prefix:** `QM` · **Sections:** 2 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 3 of 3 data lines (as staged: 11 of 13) (src)

> **Folded into the chain on 6 Dec 2026:** QMD1 and QMD5 are chain D19.82, QMD2 and QMD3 D19.83, QMD7 and QMD13 D19.84, QMD8 and QMD12 D19.85, QMD9 D19.86, QMD10 and QMD11 D19.87, QML1 L19.28; QMD4 is held by D19.246 and QMD6 by D19.131 (both cited from M25.2). Each was re-read in the pinned tree (44f6a703); the version-code times 2 is in `build.gradle.kts`.

What a self-built Dolphin APK must respect, re-read at the pinned tree (`44f6a703cbf2`). It belongs to link 19 (and link 4's build rules), not to GameNative's link 16. The fact that matters if the project ever builds Dolphin for the Fold 7: the Android version code is twice the first-parent commit count (plus 1 for a non-release build), so a shallow clone gives an APK that cannot install over the official one; and Dolphin's master now targets SDK 37 with NDK 30 and ships only arm64-v8a and x86_64.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| Invariants | [expert/dolphin/01](../../expert/dolphin/01-tree-build-contributing.md), "Invariants" | QMD1–QMD6 | — |
| 3.6 A build-system or dependency update | [expert/dolphin/11](../../expert/dolphin/11-recipes-and-pitfalls.md), section 3.6 | QMD7–QMD13 | — |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| QMD4 | Dolphin's Android `versionCode` is `getBuildVersionCode()`: `git rev-list --first-parent --count HEAD` × 2, plus 1 unless HEAD is exactly a tag (`build.gradle.kts`); 1 if git fails. The pinned clone sees 1,491 first-parent commits | [doc] | src | [expert/dolphin/01](../../expert/dolphin/01-tree-build-contributing.md), "Invariants" (it gives the count, not the × 2) | link 19: a build from a shallow clone has a far lower version code than an installed official 2609b and will not install over it [inferred] |
| QMD6 | Dolphin's emulated-behaviour code is not written by an AI, whatever library it sits in (Dolphin's contributor rules, as `expert/00-ai-rules.md` reads them) | [doc] | src | [expert/dolphin/01](../../expert/dolphin/01-tree-build-contributing.md), "Invariants"; Dolphin `AGENTS.md` (contributions "from humans, not from AI agents") | link 4: C4.2's do-not-build list should name it |
| QMD13 | Dolphin's minimum Android at the pin is `minSdk = 24` (Android 7.0) | [doc] | src | [expert/dolphin/11](../../expert/dolphin/11-recipes-and-pitfalls.md), section 3.6 (read in `build.gradle.kts`) | link 19: no constraint on the Fold 7 |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|

## Corrections found

None.
