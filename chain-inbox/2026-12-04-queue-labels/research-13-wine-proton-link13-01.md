# research/13-wine-proton, link 13: how report 13 (Wine and Proton) was checked, and its source lists

> **Slice:** `research-13-wine-proton-link13-01` · **Prefix:** `NP` · **Sections:** 4 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 0 of 3 data lines (marked `src` or `repo`)

Nearly everything these four sections name is already a chain line: the dry run at `63a44331fa` (D13.7), the 773 open WineHQ merge requests and wine-staging (D13.37), the bug searches (D13.36, D13.39, D13.40), Valve's branches (D13.38), the F7 7014 and GitHub release packages (D13.4, D13.5, D16.17), the default since #2488 (D17.2), FEX's TSO article and the TSO interface (D13.25, D13.27), Wine's release days (D13.47) and Qualcomm's laptop-only driver channel (D11.33). Three details are new: the GameNative default package's own size, checksum and versionCode, the pull request that first listed it, and the Snapdragon Control Panel release behind D11.33. The pages could not be opened from here, so each stays `report`.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| 6. How this was checked | [13-wine-proton/README](../../research/13-wine-proton/README.md), section 6 | nothing new: method; the dry run is D13.7, the merge-request check D13.37, the packages D13.4, D13.5, D16.17 | D13.7, D13.37, D13.4, D13.5, D16.17 |
| Release pages, documentation and vendor pages | [13-wine-proton/sources](../../research/13-wine-proton/sources.md), "Release pages, documentation and vendor pages" | NPD3 (the release built from 63a4433 is D16.17; PR #3217 D15.28, D8.12; #2520 and liblinkernsbypass #6 D16.5, D7.29; Banners-Turnip v27.0.0-20261202 D12.24; FEX's TSO article D13.25; LWN's TSO interface D13.27; ntsync in Linux 6.14 is staged as HD74; Wine's schedule D13.47) | D16.17, D15.28, D16.5, D12.24, D13.25, D13.27, D13.47, D11.33 |
| Repository sources relied on | [13-wine-proton/sources](../../research/13-wine-proton/sources.md), "Repository sources relied on" | nothing new: a list of this repository's files the report read | — |
| `Added for 03 (read 3 December 2026, 02:00–03:00 UTC)` | [13-wine-proton/sources](../../research/13-wine-proton/sources.md), "Added for 03" | NPD1, NPD2 (the bug searches D13.36, D13.39, D13.40; the merge requests and wine-staging D13.37; Valve's branches D13.38; the default since #2488 D17.2; the two other packages D13.4, D13.5, D16.17) | D13.36, D13.37, D13.38, D13.39, D13.40, D17.2, D13.4, D13.5, D16.17 |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| NPD1 | GameNative's default Wine package as its own server serves it, `proton-11.0-2-arm64ec-13.wcp` (last modified 20 Nov 2026): 100,059,303 bytes, sha256 starting `2c53d73c0e2f762d`, versionCode 13; its `ntdll.so` holds `WINE_SEMAPHORE_RECYCLE` and `WINE_SLEEP0_THROTTLE` and no `WINE_F7_` string (downloaded and searched as an archive on 3 Dec 2026, not run; report 13's file 03, part B) | [doc] | report | [13-wine-proton/sources](../../research/13-wine-proton/sources.md), "Added for 03" | link 13; adds the checksum to D16.17 (file for file the GitHub release, D13.5, but for its versionCode): a hash to compare a later download against, as the manifest carries none |
| NPD2 | GameNative pull request #2483 added "Proton 11.0-2 rebuild 13" to the component manifest on 20 Nov 2026, two days before #2488 made it the default for new containers (report 13's file 03, part B, from GameNative's git history) | [doc] | report | [13-wine-proton/sources](../../research/13-wine-proton/sources.md), "Added for 03" | link 16; adds to D17.2 (the default since #2488, 22 Nov 2026) |
| NPD3 | Qualcomm's Snapdragon Control Panel 2026.3 (VideoCardz, 10 Sep 2026) brought game optimisation and driver updates for Snapdragon X2 laptops; report 13 gives Adreno 32.0.181.0 as the October 2026 laptop driver | [report] | report | [13-wine-proton/sources](../../research/13-wine-proton/sources.md), "Release pages, documentation and vendor pages" | link 11; adds to D11.33 (Qualcomm's updatable drivers are for Windows laptops only) |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|

## Corrections found

None.
