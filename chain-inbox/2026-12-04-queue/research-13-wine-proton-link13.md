# research/13-wine-proton, link 13: Wine, Proton, FEX, Box64 and graphics-layer versions to December 2026

> **Slice:** `research-13-wine-proton-link13` · **Prefix:** `XL` · **Sections:** 8 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 3 of 11 data lines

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
| XLD1 | FEX's release tags (pinned tree efe2bb7, 2 Dec 2026): FEX-2609 at 395b132f3 (committed 7 Sep 2026), FEX-2610 at 14c92681f (7 Oct), FEX-2611 at 8f92e80dc (5 Nov), FEX-2611.1 at 4f9c1f1e3 (11 Nov); there is no FEX-2612 tag at the pin. | [doc] | src | [research/13-wine-proton/01](../../research/13-wine-proton/01-deep-research-report.md), section 4 | link 13; adds the commits to D13.18; GameNative's 2611-gn packs start from FEX-2611.1 |
| XLD2 | FEX's `DiskCache` option defaults to "false" in `FEXCore/Source/Interface/Config/Config.json.in` at FEX-2611 and at the pin; FEX's Steam compatibility-tool template `Source/Steam/ConfigTemplate.json` sets `"DiskCache": "1"` and `"X87ReducedPrecision": "1"`, from commit 63eb604b6 "Steam: Enable DiskCache by default" (28 Sep 2026), contained in FEX-2610, FEX-2611 and FEX-2611.1. | [doc] | src | [research/13-wine-proton/01](../../research/13-wine-proton/01-deep-research-report.md), section 4 | link 13; adds to D4.14 (`FEX_DISKCACHE` is real): FEX's own cache is off in a GameNative container unless set |
| XLD3 | DXVK's v3.2 tag is commit 1011dd97, dated 26 Nov 2026 (pinned DXVK tree). | [doc] | src | [research/13-wine-proton/01](../../research/13-wine-proton/01-deep-research-report.md), section 6 | link 14; beside D14.28 (3.2's present timing); GameNative ships 2.4.1-gplasync |
| XLD4 | Wine development releases: 11.21 (30 Oct 2026) better WoW64 OpenGL performance [report]; 11.22 (13 Nov) AVX in x86 emulation on ARM64 for 64-bit code, address-space randomisation, Unicode CLDR 49; 11.23 (27 Nov) AVX in 32-bit emulation on ARM64, vkd3d 2.2, ARM64 macOS, and "ntdll: Skip missing page protection tables in get_vprot_range_size". The AVX work is Wine-side plumbing (register state in thread contexts, exception handling for ARM64EC/WoW64 emulators), not translation, which FEX already does. | [doc] | report | [research/13-wine-proton/01](../../research/13-wine-proton/01-deep-research-report.md), section 1 | link 13; adds contents to D13.46 and D13.47; none is in Proton 11 [inferred] |
| XLD5 | Valve's Proton 11.0-3 (24 Nov 2026): FEX 2610, Wine Mono 11.3.0, Xalia 0.5.0.1, the Proton 11 branches of DXVK and vkd3d-proton, the FFXIV launcher fixed on Steam Frame, early 32-bit OpenXR; it is the base of GameNative's 11.0-3 builds. | [doc] | report | [research/13-wine-proton/01](../../research/13-wine-proton/01-deep-research-report.md), section 2 | link 13; adds to D13.15 and D13.14 |
| XLD6 | Other Proton forks for Android: The412Banner/proton-wine publishes bionic arm64ec ports of GE-Proton 11.0-3, -5, -6, -7 and -7.1 and Proton-CachyOS 11 (release "versionCode 12", 3 Oct 2026); Vauzi-17/proton-wine ships proton-cachyos 11 with userspace ntsync (26 Sep 2026) and a fix for a wait-lifetime bug in the userspace backend; mihsian77/wine-proton-builder builds GameNative's proton_11.0-3 automatically (`proton-11.0-3-auto-20261130`, arm64ec with xtajit64). No official GE-Proton ARM64 build exists. | [doc] | report | [research/13-wine-proton/01](../../research/13-wine-proton/01-deep-research-report.md), section 2 | link 13; candidate bases for an F7 Wine besides GameNative's (D13.35) |
| XLD7 | GameNative's proton-wine tags after proton-11.0-2-20261120: proton-11.0-3-20261126 (the first 11.0-3; ntsync-android v0.2.0; `PROTON_NO_KERNEL_NTSYNC=1`; a v9→v10 shared-memory layout break), -20261127 (built from db338ed, x86_64 and arm64ec, SDK 28, 16 KB pages), -20261130 (marked Latest when checked), -20261201 (pinned by GameNative PR #2548 as proton-11.0-3-arm64ec-1 and x86_64-1; the default Proton does not change). | [doc] | report | [research/13-wine-proton/01](../../research/13-wine-proton/01-deep-research-report.md), section 3 | link 13; adds to D13.10; an old prefix moved to 11.0-3 meets the v10 layout, so its ntsync shm file goes first |
| XLD8 | GameNative changes by number: v1.4.1 (25 Nov) brought shared shader and FEX caching (#2356), "Optimize" (#2363), FEX overrides applied correctly (#2430), Gamescope fixes (#2393) and Rockstar launch without internet (#2491); #2515 makes Bionic Steam find the bundled lsteamclient by the "proton-11.0-2 / 11.0-3" prefix, so new Proton rebuilds need no app update; #2454 set 2611-gn-7 (built on FEX-2611.1) as the default. | [doc] | report | [research/13-wine-proton/01](../../research/13-wine-proton/01-deep-research-report.md), section 3 | link 16; adds PR numbers to D1.14 and D1.28 |
| XLD9 | Box64 v0.4.4 (2 Aug 2026): DynaCache on by default (up to 2 GB), box64-configurator, `wowbox64.dll` for Hangover/WoW64, x87/SSE/AVX accuracy; GameNative offers 0.4.4 (bionic and WowBox64) as an option while 0.3.7 stays its default (PR #2178). Box64 0.4.6, a preview in a 7 Aug 2026 blog post, improves non-4K page handling and is not released. | [doc] | report | [research/13-wine-proton/01](../../research/13-wine-proton/01-deep-research-report.md), section 4 | link 13; refines D13.42 ("it ships Box64 0.4.4"): shipped as an option, not the default |
| XLD10 | WinNative-Emu/Components publishes automated FEXCore nightlies (for example `fex-nightly-2610-e9c103412`, 13 Oct 2026). | [doc] | report | [research/13-wine-proton/01](../../research/13-wine-proton/01-deep-research-report.md), section 4 | link 13; a source of FEX newer than GameNative's packs, untested on the phone |
| XLD11 | Community graphics builds for the Adreno 830: VKD3D-Proton master 3.1-30b0eb9b (SeaNaxxx build, 24 Nov 2026) and an arm64ec 3.1-bfdb811c (17 Nov); weltenaichaos/FEX-D2-reforged 3.0b-arm64ec-fex (Oct 2026, frame-pacing and latency patches for GameNative); ShineeX1/A8xx-Mesa-Turnip "A830 Tuned" (Sep–Oct 2026, Vulkan 1.4.363, "EXPERIMENTAL"), which by date can only be a Mesa 26.3.0-devel snapshot. | [doc] | report | [research/13-wine-proton/01](../../research/13-wine-proton/01-deep-research-report.md), section 6 | link 15 (and 12); options for an Enhanced test only, beside VKD3D-Proton 3.1 and V30 |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|
| XLL1 | GameNative's FEX packs read FEXCore's defaults, not FEX's Steam template, so in GTA V's container FEX's disk cache is off unless `FEX_DISKCACHE=1` is set; GameNative's own shared cache (#2356) is the one in use, and FEX's is a per-game experiment that also needs its first run discarded. | XLD2, XLD8, D4.14 | link 13 |
| XLL2 | A container moved from Proton 11.0-2 to an 11.0-3 build meets ntsync-android's v10 shared-memory layout, so it is a new prefix in effect; a frame-rate comparison across that move mixes the Proton change with the sync change. | XLD7, D13.35, D13.49 | link 13 |

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|

## Corrections found

None.
