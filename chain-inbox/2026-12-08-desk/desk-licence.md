# Desk work of 8 Dec, links 16 and 18: the F7 apps' licence and source archives

> **Slice:** `desk-licence` · **Prefix:** `LE` · **Sections:** 6 · **Prepared:** 8 Dec 2026, by resume 27 from the desk children ITEM11 and GNLIC of resume 26 (their `new-line.jsonl`, each read by a separate verifier), with LED1's sizes and LED2's licence lines read again at their sources by this session · **Checked at the source:** 0 of 0 data lines (as staged: 4 of 5) (marked `src` or `repo`); LED5 and LEL1's answer added 8 Dec by resume 28 from GameNative's code at `c1dc119`

GameNative's licence is GPL-3.0-or-later by its own LICENSE notice, and every GameNative APK carries four closed parts with no source offered. A source archive of either F7 app's exact tree is too big for one file in a GitHub push (Banana Native's 95.6 MB, GameNative F7's about 154 MB once the driver packages are left out), so both workflows split it into parts of 45 MiB.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| What that push starts, and what it costs | [ITEM11 APPLY.md](../../handoff/2026-12-08-fold/desk/ITEM11/APPLY.md), "What that push starts, and what it costs" | LED1 | B18.1, B18.14 |
| GNLIC's summary | [GNLIC SUMMARY.md](../../handoff/2026-12-08-fold/desk/GNLIC/SUMMARY.md), "GNLIC, desk work of 8 Dec: summary" | LED2, LED3 | D4.23, D18.63 |
| Launcher Compatibility Helpers (Source Withheld) | [this folder's README](README.md), "GameNative's notices at c1dc119, read 8 Dec" | LED4, LEL1 | D8.75, D16.31 |
| GameNative's launch of a Rockstar title on Steam Type Normal, read 8 Dec | [this folder's README](README.md), "GameNative's launch of a Rockstar title, by Steam Type, read 8 Dec" | LED5, LEL1 | D16.31 |
| GameNative v1.4.2, read 8 Dec | [this folder's README](README.md), "GameNative v1.4.2, read 8 Dec" | LED6, LEL2 | D16.46, D16.57, B16.4 |
| The owner's calls GNLIC raises | [GNLIC STATE-EDITS.md](../../handoff/2026-12-08-fold/desk/GNLIC/STATE-EDITS.md), "Owner's calls this raises (for STATE.open-items.md item 11)" | nothing new: the closed parts are LED2, the size LED3 | — |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| LED6 | GameNative released **v1.4.2** on 7 Dec 2026: the tag `v1.4.2` is commit `5e5103b20d92ba77490221592fa3bbcdd0bc09a7` (7 Dec 2026, "bumped version code again for google play (#2582)"), `versionName` 1.4.2, `versionCode` 30 (the prerelease `f674209` has 28), database version 31 (as the prerelease, D16.48). It descends from the prerelease's `f674209` (16 commits later) and holds all six master commits of 4–5 Dec (D16.57), #2562 `27468b6` ("Wrapper driver: custom drivers load again on Samsung and Xiaomi") among them. Its release assets and their SHA-256 were not read (GitHub's API refused this session). | [doc] | src | [this folder's README](README.md), "GameNative v1.4.2, read 8 Dec": `git ls-remote` tags, `git merge-base --is-ancestor` and `app/build.gradle.kts` lines 76–77 and `app/src/main/java/app/gamenative/db/PluviaDatabase.kt` line 75 at `v1.4.2`, read 8 Dec 2026 by resume 28; [the pool's finding](../pool/README.md) PD265 | link 16; adds to D16.46, D16.57, B16.4; STATE open item 12 |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|
| LEL2 | [inferred] The release 1.4.2 meets open item 12's condition for "a later 1.4.2": it holds #2562, the lack of which was the reason to skip the prerelease (D16.51), so on this phone Turnip should load in it again as in 1.4.1 (test 6 checks it). It stays one-way from 1.4.1 (database 31, D16.48): install it only between GTA V tests, after saves are backed up. The F7 app may be rebased on `v1.4.2` (B16.4 asks for a base at or after #2562) | LED6, D16.48, D16.51, B16.4 | link 16; STATE open item 12 |

## Open items

None.

## Corrections found

ITEM11's staged line (`new-line.jsonl`) gave the xz archive as 97.2 MB and its APPLY.md as 95.6 MB; LED1 shows the gap is xz's thread setting, not a change in the tree.
