# research, no link: caveats, open questions and housekeeping of reports 01, 02, 04, 06, 07, 10 and 11

> **Slice:** `research-nolink` · **Prefix:** `KA` · **Sections:** 15 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 1 of 2 data lines (marked `src` or `repo`)

These sections are caveats, open questions, specs of rejected builds and repository housekeeping; nearly every fact in them is already in the chain or staged. Two small facts about Anka Native are new, one re-read in its README. Report 07's guess at the phone's driver version is overturned by the phone's own log.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| Caveats | [research/01](../../research/01-windows-pc-games-on-galaxy-z-fold-7.md), "Caveats" | nothing new: the crowd data is D1.8, the GOS claim is staged as TVD4, the rest are notes on source quality | D1.8, D1.3 |
| 4.6 Game-side CPU load | [research/02](../../research/02-cutting-edge-fixes-build-vs-use-roadmap.md), section 4.6 | nothing new: GTA V's CPU-side settings, unmeasured under translation, are held | D7.22, L7.24 |
| Caveats | [research/04](../../research/04-native-arm64-builds-vs-avx-translation.md), "Caveats" | nothing new: the AVX costs come from other platforms (D2.10); the rest are notes on source quality | D2.10, D2.7 |
| 3.5 Expected frame rates on a Fold 7 (Kokiri Forest) | [research/06](../../research/06-switch-2-games-natively-alongside-windows-stack.md), section 3.5 | nothing new: the measured rows are held, the estimates were replaced | D3.19, D2.16, C3.2 |
| 6.4 GTA V regression check (after the Switch-side set-up) | [research/06](../../research/06-switch-2-games-natively-alongside-windows-stack.md), section 6.4 | nothing new: a check method; the default Proton rebuild 13 is held | D17.2 |
| Open questions | [research/06](../../research/06-switch-2-games-natively-alongside-windows-stack.md), "Open questions" | nothing new: questions only; the driver version is answered by D5.1 | D5.1, D3.7 |
| 4.1 Anka exported-alias memory (top priority) | [research/07](../../research/07-closing-open-challenges-banana-anka.md), section 4.1 | nothing new: the spec of a rejected build | B4.14, D4.5 |
| 4.2 Prepare farm | [research/07](../../research/07-closing-open-challenges-banana-anka.md), section 4.2 | KAD1 | D4.5 |
| 4.4 Mesh dispatch merge and static cache | [research/07](../../research/07-closing-open-challenges-banana-anka.md), section 4.4 | nothing new: the spec of a rejected build | B4.13, D4.5 |
| 8. Risks, hygiene and open questions | [research/07](../../research/07-closing-open-challenges-banana-anka.md), section 8 | KAD2 | D5.1, D3.18 |
| 4. Zero-Copy Foldable Display Pipeline and Hinge Continuity | [research/10](../../research/10-gemini-fact-check-of-research-archive.md), "4. Zero-Copy Foldable Display Pipeline and Hinge Continuity" | nothing new: raw unchecked proposal; the DAC port is rejected | B4.20, D4.40, D10.24 |
| 2. Scorecard | [research/11](../../research/11-claude-fact-check-of-gemini-f7rk-unified.md), section 2 | nothing new: the scores are held | D4.10 |
| 7. What not to build | [research/11](../../research/11-claude-fact-check-of-gemini-f7rk-unified.md), section 7 | nothing new: every item is held | C4.2, D4.5, D4.6, D4.40 |
| Stale statements fixed on 3 December 2026: the kit's tests on Windows | [research/STALE-FIXED](../../research/STALE-FIXED.md), "Stale statements fixed on 3 December 2026: the kit's tests on Windows" | nothing new: repository housekeeping (the kit's Windows test fix), no chain fact | — |
| Housekeeping | [research/STATE](../../research/STATE.md), "Housekeeping" | nothing new: repository housekeeping (branches, privacy, ground rules), no chain fact | C1.11 |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| KAD1 | Anka Native turned off its external control commands in 0.2.2 (its issue #7) for security, so a PC-side tool cannot drive it from outside; packs reach it by `adb push` and the in-app Import pack | [doc] | report | [research/07](../../research/07-closing-open-challenges-banana-anka.md), section 4.2 | link 3; adds to D4.5 (PC-side prepare) |
| KAD2 | Anka Native's releases carry the APK (`anka-native-<version>.apk`, app id `dev.ankanative.android`) and a `SHA256SUMS.txt` to check it, and the README says to download only from the repository's Releases (EddizEge/AnkaNative README, main, read 4 Dec 2026) | [doc] | src | [research/07](../../research/07-closing-open-challenges-banana-anka.md), section 8 | link 3; adds to D3.18 |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|

## Corrections found

- Report 07, section 8, guesses the Fold 7's `driver.version` as likely `0x80320040`; the phone's own log reads `0x80320027` (512.800.39), held in D5.1.
- Report 07, section 8, says Anka publishes a certificate hash beside `SHA256SUMS.txt`; the README's download section (main, 4 Dec 2026) names only `SHA256SUMS.txt`.
