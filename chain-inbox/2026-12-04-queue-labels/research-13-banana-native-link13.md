# research/13-banana-native, link 13: the alternatives table of report 13

> **Slice:** `research-13-banana-native-link13` · **Prefix:** `JV` · **Sections:** 1 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 1 of 3 data lines (marked `src` or `repo`)

The table's Bannerlator row is out of date: Bannerlator's own README (The412Banner/Bannerlator, branch `main`, read 4 Dec 2026) gives version 3.3.1, built from Star "marcescence", not v2.7.1. Its GameNative row describes the old v0.8 line, whose v0.8.1 added Steam achievements and a performance HUD; the repository tracks 1.4.1 (D16.1). The other rows are held: Hokkaido's engines (D4.32, staged KDD7), Peanuts Native (D4.24, JRD2), the other front-ends (D4.34), Dolphin for NFL Street (C1.3), the front-end launch (D18.50).

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| 7. Alternatives on the Fold 7 | [13-banana-native/07](../../research/13-banana-native/07-alternatives-comparison.md), section 7 | JVD1, JVD2, JVD3 (Banana Native's licence D18.37; Hokkaido D4.32 and staged KDD7, TWD9; Peanuts Native D4.24 and JRD2; Winlator Ludashi and the other front-ends D4.34; Dolphin for NFL Street C1.3; launch from ES-DE, Daijisho or Pegasus D18.50, D4.24) | D18.37, D4.32, D4.24, D4.34, C1.3, D18.50, D16.1 |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| JVD1 | Bannerlator (The412Banner) is at version 3.3.1 (`versionName 3.3.1`, `versionCode 111`, targetSdk 28), built from Star "marcescence", in the line Winlator, cmod, Bionic Nightly, Star Bionic, marcescence, Bannerlator; its README (branch `main`, read 4 Dec 2026) lists Proton 10.0-4 and 11.0-2 among its Wine layers and a first-run download of Proton, DXVK, VKD3D, FEXCore, WOWBox64 and a Banners-Turnip driver | [doc] | src | [13-banana-native/07](../../research/13-banana-native/07-alternatives-comparison.md), section 7 | link 13; adds to D4.34 (Bannerlator does not change the choice of GameNative); report 13's v2.7.1 is older |
| JVD2 | GameNative v0.8.1 added Steam achievements and a performance HUD (report 13, from GameNative's release page) | [doc] | report | [13-banana-native/07](../../research/13-banana-native/07-alternatives-comparison.md), section 7 | link 16; history only: the phone runs 1.4.1 (D16.1) |
| JVD3 | GameHub was at v5.3.5 in DroiX's comparison, a closed app with its own tuned DXVK and VKD3D and FSR 3 (report 13, from DroiX's blog) | [report] | report | [13-banana-native/07](../../research/13-banana-native/07-alternatives-comparison.md), section 7 | link 13; adds to D4.34 (GameHub read at its newest version on 2–3 Dec 2026, which is later than 5.3.5) |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|

## Corrections found

- Section 7 gives Bannerlator as v2.7.1 with Proton 10.0-4; its README of 4 Dec 2026 gives 3.3.1, with Proton 11.0-2 and 11.0-3 layers beside 10.0-4.
- Section 7's GameNative row ("v0.8.x") is the old line; the section's own repository note already points to 1.4.1.
