# research/13-wine-proton, link 13: Wine, Proton, FEX, Box64 and graphics-layer versions to December 2026

> **Slice:** `research-13-wine-proton-link13` · **Prefix:** `XL` · **Sections:** 8 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 1 of 3 data lines (as staged: 3 of 11)

Read against the pinned FEX tree (efe2bb7), FEX's own disk cache is off by default at FEX-2611 and at the pin, and only FEX's Steam compatibility-tool template turns it on (with reduced x87 precision) since 28 Sep 2026; GameNative's FEX packs do not use that template, so a GameNative container has no FEX disk cache unless the variable is set. The rest stages release facts the chain lacks: Wine 11.21–11.23's AVX-on-ARM64 plumbing (robustness, not speed), Valve's Proton 11.0-3 contents, GameNative's proton-wine 11.0-3 tags with their ntsync shared-memory layout break, Box64's default staying 0.3.7 in GameNative, and the community VKD3D-Proton and Turnip builds. Sections 13 and the error-433 "Answers" are already held in the chain.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| 1. Upstream Wine | [research/13-wine-proton/01](../../research/13-wine-proton/01-deep-research-report.md), section 1 | XLD4 | D13.46, D13.47, D13.18, D13.36 |
| 2. Valve Proton | [research/13-wine-proton/01](../../research/13-wine-proton/01-deep-research-report.md), section 2 | XLD5, XLD6 | D13.15, D13.14 |
| 3. GameNative's Wine/Proton line and the app | [research/13-wine-proton/01](../../research/13-wine-proton/01-deep-research-report.md), section 3 | XLD7, XLD8 | D13.10, D13.35, D4.14, D16.3, D13.43, D13.49, D13.50, D1.14, D1.28 |
| 4. x86-64 to ARM64 translation | [research/13-wine-proton/01](../../research/13-wine-proton/01-deep-research-report.md), section 4 | XLD1, XLD2, XLD9, XLD10 | D13.18, D4.14, D13.42 |
| 6. Graphics layers for the Adreno 830 | [research/13-wine-proton/01](../../research/13-wine-proton/01-deep-research-report.md), section 6 | XLD3, XLD11 | D14.28, D2.34, D15.31 |
| 9. Watch list, December 2026 to February 2027 | [research/13-wine-proton/01](../../research/13-wine-proton/01-deep-research-report.md), section 9 | nothing new: its rows (1.4.2-prerelease, FEX-2612, Box64 0.4.6, Wine 12.0) are the facts staged above or held | D16.46, D13.18, D13.46, D13.47 |
| 13. The error-433 bug upstream (F7 patch 0001) | [research/13-wine-proton/02](../../research/13-wine-proton/02-open-questions-answered.md), section 13 | nothing new: held line by line | D13.36, D13.37, D13.38, D13.40, C13.3 |
| Answers | [research/13-wine-proton/03](../../research/13-wine-proton/03-error-433-upstream-and-default-build.md), "Answers" | nothing new: the unreported bug and PR #142 in the default build are held | D13.1, D13.2, D13.36, D13.37, D13.38 |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| XLD3 | DXVK's v3.2 tag is commit 1011dd97, dated 26 Nov 2026 (pinned DXVK tree). | [doc] | src | [research/13-wine-proton/01](../../research/13-wine-proton/01-deep-research-report.md), section 6 | link 14; beside D14.28 (3.2's present timing); GameNative ships 2.4.1-gplasync |
| XLD8 | GameNative changes by number: v1.4.1 (25 Nov) brought shared shader and FEX caching (#2356), "Optimize" (#2363), FEX overrides applied correctly (#2430), Gamescope fixes (#2393) and Rockstar launch without internet (#2491); #2515 makes Bionic Steam find the bundled lsteamclient by the "proton-11.0-2 / 11.0-3" prefix, so new Proton rebuilds need no app update; #2454 set 2611-gn-7 (built on FEX-2611.1) as the default. | [doc] | report | [research/13-wine-proton/01](../../research/13-wine-proton/01-deep-research-report.md), section 3 | link 16; adds PR numbers to D1.14 and D1.28 |
| XLD11 | Community graphics builds for the Adreno 830: VKD3D-Proton master 3.1-30b0eb9b (SeaNaxxx build, 24 Nov 2026) and an arm64ec 3.1-bfdb811c (17 Nov); weltenaichaos/FEX-D2-reforged 3.0b-arm64ec-fex (Oct 2026, frame-pacing and latency patches for GameNative); ShineeX1/A8xx-Mesa-Turnip "A830 Tuned" (Sep–Oct 2026, Vulkan 1.4.363, "EXPERIMENTAL"), which by date can only be a Mesa 26.3.0-devel snapshot. | [doc] | report | [research/13-wine-proton/01](../../research/13-wine-proton/01-deep-research-report.md), section 6 | link 15 (and 12); options for an Enhanced test only, beside VKD3D-Proton 3.1 and V30 |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|
| XLL2 | A container moved from Proton 11.0-2 to an 11.0-3 build meets ntsync-android's v10 shared-memory layout, so it is a new prefix in effect; a frame-rate comparison across that move mixes the Proton change with the sync change. | XLD7, D13.35, D13.49 | link 13 |

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|

## Corrections found

None.
