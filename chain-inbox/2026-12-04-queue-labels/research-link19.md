# research, link 19: NFL Street and GTA V downgrades in reports 01, 02, 10 and 11

> **Slice:** `research-link19` · **Prefix:** `KG` · **Sections:** 6 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 2 of 9 data lines (marked `src` or `repo`)

The most important finding, re-read in Dolphin's source (master `44f6a703`): Dolphin's **Import User Data** takes only a Dolphin backup zip (one holding `Config/Dolphin.ini`) and deletes the whole user directory before unpacking it, so the step that reports 02 and 03 give for bringing NFL Street Reborn's `GN7E69` texture folder into Dolphin would wipe Dolphin's settings and saves unless the zip is a full export with the textures added. Second: the Mesa commit that report 10 ties to Dolphin crashes, `1da50a1b`, says nothing about Dolphin or the first frame; it fixes merging timestamps across queues and timestamps with sync files. Most of report 01's game verdicts and report 11's targets are held (D1.3, D1.4, D1.12, D1.16, C7.1–C7.4, C19.6, D19.46). New, from the reports only: GTA V Legacy's launch-option file, Rockstar's single-player mod policy and the PS2 and PSP emulator advice.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| TL;DR | [01-windows-pc-games-on-galaxy-z-fold-7](../../research/01-windows-pc-games-on-galaxy-z-fold-7.md), "TL;DR" | KGD1; the rest is held | D1.3, D1.4, D1.8, D1.12, D1.16 |
| Verdict per game | [01-windows-pc-games-on-galaxy-z-fold-7](../../research/01-windows-pc-games-on-galaxy-z-fold-7.md), "Verdict per game" | nothing new: held; the 30–40 cap advice is overruled by C7.3 (cap 30, 40 only an experiment) | D1.3, D1.16, D1.20, C7.3 |
| 5. "Massively downgrading": what you can and can't cut | [01-windows-pc-games-on-galaxy-z-fold-7](../../research/01-windows-pc-games-on-galaxy-z-fold-7.md), section 5 | KGD2, KGD3, KGD4; the settings levers are held in D1.20 and the VSync correction in D1.9 | D1.20, D1.9, C7.3, D19.33 |
| 5.3 Step-by-step (✅ verified by a source · ⚠️ unverified) | [02-cutting-edge-fixes-build-vs-use-roadmap](../../research/02-cutting-edge-fixes-build-vs-use-roadmap.md), section 5.3 | KGD5, KGD6, KGD7; the texture switches are S19.8, the 2609b date D19.7, the menu paths D19.8 and D19.10 | S19.8, D19.7, D19.8, D19.10, D19.37, D1.5 |
| 2. NFL Street Reborn (GameCube GN7E69 Overhaul Mod) | [research/10](../../research/10-gemini-fact-check-of-research-archive.md), "2. NFL Street Reborn (GameCube GN7E69 Overhaul Mod)" | KGD8; its Windows-launcher-under-FEX warning is held in D1.27's route and its RebornSync and fork-port proposals are proposals only | D1.5, D1.16, D19.26, D19.31 |
| 8. Honest sustained targets (bare 16 GB SM-F966U1, 20–30 min) | [research/11](../../research/11-claude-fact-check-of-gemini-f7rk-unified.md), section 8 | KGD9 (the grades only); the targets themselves are held | C7.1, C7.3, C7.4, C19.6, D19.46 |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| KGD1 | Report 01: the original NFL Street 1–3 (2004–2006) play well on the Fold 7 class of chip through NetherSX2 or ARMSX2 (PS2), Dolphin (GameCube) or PPSSPP (PSP), from discs the owner dumps; no device or frame rate is given for these games. | [report] | report | [01-windows-pc-games-on-galaxy-z-fold-7](../../research/01-windows-pc-games-on-galaxy-z-fold-7.md), "TL;DR" | link 19; adds to D19.33 (PPSSPP and ARMSX2 on an AYN Odin 3 Portal) and D19.31 (no NFL Street run on any Android device) |
| KGD2 | Report 01's launch options for GTA V Legacy, one per line in `commandline.txt` in the game folder: `-width 1280`, `-height 720`, `-ignoreDifferentVideoCard`; `-DX10` forces the lighter DirectX 10 mode at a visual cost (to be tested against DirectX 11); Enhanced takes none of the DX10/DX11 options. Long-standing switches, not checked against the current build. | [report] | report | [01-windows-pc-games-on-galaxy-z-fold-7](../../research/01-windows-pc-games-on-galaxy-z-fold-7.md), section 5 | link 17; adds to D1.20 and S17.33 (1280x720 is checked each session); `-DX10` is an untried A/B; the `-frameLimit` removal is staged as UCD5 |
| KGD3 | Rockstar's policy on mods, as report 01 cites it: Take-Two "generally will not take legal action" against single-player, non-commercial mods, so texture-downscaling mods (OpenIV) are a single-player-only option with a small to moderate memory gain (the gain is the report's estimate). | [vendor] (Rockstar) | report | [01-windows-pc-games-on-galaxy-z-fold-7](../../research/01-windows-pc-games-on-galaxy-z-fold-7.md), section 5 | link 1; adds to D1.18 (Take-Two's enforcement targets ports, not single-player mods) |
| KGD4 | Retro Game Corps' Android emulator advice, as report 01 cites it: ARMSX2 as the main PS2 emulator with NetherSX2 kept for games that run better there; Vulkan on Snapdragon 8 Gen 2, Gen 3 and 8 Elite; 2x–3x internal resolution easy on an 8 Elite; PSP games at 2x–4x in PPSSPP. No device, game or frame rate named. | [report] | report | [01-windows-pc-games-on-galaxy-z-fold-7](../../research/01-windows-pc-games-on-galaxy-z-fold-7.md), section 5 | link 19; adds to D19.33 |
| KGD5 | Dolphin for Android's Import User Data (master `44f6a703`, 3 Dec 2026: `UserDataActivity.kt` `importUserData`, string `user_data_import_warning`) accepts only a zip that holds `Config/Dolphin.ini`, warns "All existing user data will be deleted!", deletes every file in the user directory and the game-list cache, unpacks the zip and restarts the app. It cannot add a lone `Load/Textures/GN7E69` folder. | [doc] | src | [02-cutting-edge-fixes-build-vs-use-roadmap](../../research/02-cutting-edge-fixes-build-vs-use-roadmap.md), section 5.3 | link 19; corrects report 02's step 5 and report 03's B11 (see Corrections); adds to D19.37 and S19.8 (where the textures must land) |
| KGD6 | Report 02's route to the patched image: dump the owner's own US GameCube NFL Street 2 with a homebrew-enabled Wii (for example CleanRip), install Reborn's Windows launcher 3.0.40 on a PC, Mac or Steam Deck, run its first-time setup, confirm current rosters on the splash, then copy the launcher's patched image and `User/Textures/GN7E69` to the phone; after each roster update run the PC launcher again and copy both again. | [report] | report | [02-cutting-edge-fixes-build-vs-use-roadmap](../../research/02-cutting-edge-fixes-build-vs-use-roadmap.md), section 5.3 | link 19; adds to D1.5 and D19.52 (`f7 nfl prepare` takes that image and folder) |
| KGD7 | The ImRetroidGaming guide (17 Jan 2026, pre-3.0 Reborn), as report 02 reads it: with PlayStation button icons the mod itself swaps Square and Circle; a Bluetooth controller is mapped in Dolphin. | [report] | report | [02-cutting-edge-fixes-build-vs-use-roadmap](../../research/02-cutting-edge-fixes-build-vs-use-roadmap.md), section 5.3 | link 19; adds to D1.5 |
| KGD8 | Mesa commit `1da50a1b94` ("tu/kgsl: Correctly merge timestamps and sync files", authored 1 Oct 2026, merged 8 Oct with MR 44838; in the 26.3 branch point) says it fixes two cases: merging timestamps from different queues, and merging a timestamp with a sync file. It names no Dolphin crash and no first frame, which report 10 claims for it. | [doc] | src | [research/10](../../research/10-gemini-fact-check-of-research-archive.md), "2. NFL Street Reborn (GameCube GN7E69 Overhaul Mod)" | link 12; the commit is staged as part of the KGSL sync rework (WJD15, WID18); for Dolphin only D19.13 applies (Turnip only through the GPU Driver item) |
| KGD9 | Report 11's grades for its targets on a bare 16 GB Fold 7 over 20–30 minutes: GTA V Legacy 30 "extrapolated"; Ocarina 30 in light scenes "measured elsewhere (Adreno 830 and 840 phones)" and 20 outdoors "extrapolated from 17–26 fps logs"; NFL Street 60 and Ship of Harkinian 60 "unknown (not measured)". | [inferred] | report | [research/11](../../research/11-claude-fact-check-of-gemini-f7rk-unified.md), section 8 | link 7; agrees with C7.1, C7.3, C7.4 and C19.6 (none proven on this phone) |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|
| KGL1 | To bring Reborn's textures into Dolphin on the phone, use a file manager with Storage Access Framework access (or Dolphin's own file provider) into the user directory's `Load/Textures/GN7E69`, or first Export User Data, add the folder to that zip and import it; never import a zip of the textures alone, which Dolphin refuses, nor any zip without a fresh export, which wipes saves and settings. | KGD5, D19.37, S19.8 | link 19 (S19.8) |

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|

## Corrections found

- Report 02, section 5.3 step 5 (and report 03, B11) advise bringing the `GN7E69` texture folder in "with Dolphin's own Import User Data". In Dolphin's source that action takes only a full user-data backup and deletes the existing user directory first (KGD5): it cannot add a folder, and used with an edited export it replaces every setting and save.
- Report 10, section 2 says Mesa `1da50a1b` "fixed frame-1 timestamp + sync_file crashes in Dolphin"; the commit names neither Dolphin nor the first frame (KGD8). Report 10 is raw output.
