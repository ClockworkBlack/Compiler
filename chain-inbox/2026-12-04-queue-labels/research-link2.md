# research, link 2: recompiles and ports from reports 01, 02 and 04 to 07 and 10

> **Slice:** `research-link2` · **Prefix:** `UZ` · **Sections:** 18 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 4 of 8 data lines (as staged: 9 of 35) (marked `src` or `repo`)

Most of these sections are already in links 1 and 2; what is new is detail around them: toolchain pins and licences re-read in the upstream files (XenonRecomp, ReXGlue, Zelda64Recomp), two native Android recompiles re-read in their READMEs (Recompia, Rayman Origins), and the trackers' counts of builds per platform. Report 10's recompile counts have no source and stand against report 02's GameCube tracker. Outside pages other than raw files could not be opened, so most lines are read in the report only.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| 2. Can a closed-source x86-64 Windows game be "recompiled" into an ARM64 APK? | [research/01](../../research/01-windows-pc-games-on-galaxy-z-fold-7.md), section 2 | UZD1, UZD2, UZD3 | D1.2, D1.18 |
| 6.1 Survey of the cutting edge | [research/02](../../research/02-cutting-edge-fixes-build-vs-use-roadmap.md), section 6.1 | UZD4, UZD5, UZD6 | D1.17 |
| 1. How big is the problem? (characterisation) | [research/04](../../research/04-native-arm64-builds-vs-avx-translation.md), section 1 | UZD7, UZD8 | D2.1, D2.8, D2.11 |
| Options compared | [research/04](../../research/04-native-arm64-builds-vs-avx-translation.md), "Options compared" | UZD9 | C2.1, C2.2, D2.13 |
| The recommended build (native Android APK) | [research/04](../../research/04-native-arm64-builds-vs-avx-translation.md), "The recommended build (native Android APK)" | UZD10, UZD11, UZD12, UZD13, UZD14 | D2.2 |
| Roadmap, hygiene and legal notes | [research/04](../../research/04-native-arm64-builds-vs-avx-translation.md), "Roadmap, hygiene and legal notes" | UZD15, UZD16, UZD17 | C2.8, D4.23 |
| 1. Bottom line: the recommended ladder | [research/05](../../research/05-day-one-system-for-new-recompilations.md), section 1 | nothing new: the ladder, build order and OoT routes are held; the runners' versions are staged as YAD22 | C2.1, L2.3, C2.3, D2.6, D2.29 |
| 2.1 The premise, corrected | [research/05](../../research/05-day-one-system-for-new-recompilations.md), section 2.1 | nothing new: Zelda 64: Recompiled's Majora's-only scope and v1.2.2 are held (re-read in its README on the dev branch) | D2.5, D2.11 |
| 3.1 Build-artifact survey | [research/05](../../research/05-day-one-system-for-new-recompilations.md), section 3.1 | UZD18, UZD19, UZD20, UZD21, UZD22 | D2.4, D2.14 |
| 3.2 Upstream Android status of shared components | [research/05](../../research/05-day-one-system-for-new-recompilations.md), section 3.2 | UZD23 | D2.2 |
| 4b. Porting upstream to Android yourself (NDK + SDL + RT64 Vulkan / ReXGlue) | [research/05](../../research/05-day-one-system-for-new-recompilations.md), "4b. Porting upstream to Android yourself (NDK + SDL + RT64 Vulkan / ReXGlue)" | UZD24, UZD25 | D2.14, L2.7 |
| 4g. Summary comparison | [research/05](../../research/05-day-one-system-for-new-recompilations.md), "4g. Summary comparison" | nothing new: the coverage shares restate D2.4, the AVF row D10.44 | D2.4, D10.44, D2.25 |
| 6.4 Phased roadmap (effort estimates are inferences) | [research/05](../../research/05-day-one-system-for-new-recompilations.md), section 6.4 | nothing new: a plan with guessed efforts; its lanes are C2.6 | C2.6, C2.3 |
| 8. Legal and repository hygiene, and open questions | [research/05](../../research/05-day-one-system-for-new-recompilations.md), section 8 | UZD26, UZD27 | D2.21, C2.8 |
| TL;DR | [research/06](../../research/06-switch-2-games-natively-alongside-windows-stack.md), "TL;DR" | nothing new: the runner choice and S25 medians are held | D3.19, C3.1, C3.2 |
| 4. All approaches compared (a–g) | [research/06](../../research/06-switch-2-games-natively-alongside-windows-stack.md), section 4 | UZD28, UZD29, UZD30; Longshot's 102.1 fps staged as TWD8 | D2.15, D4.5 |
| 7. Secondary reading: a game-specific Android recompile APK | [research/07](../../research/07-closing-open-challenges-banana-anka.md), section 7 | UZD31, UZD32 | D3.5, B4.10 |
| Day-One System for Console Static Recompilations: RecompForge-ARM64 | [research/10](../../research/10-gemini-fact-check-of-research-archive.md), "Day-One System for Console Static Recompilations: RecompForge-ARM64" | UZD33, UZD34, UZD35 | — |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| UZD6 | Box64 needed a special mode, DIRTY=2, just for heavy self-modifying code: report 02's example of why self-modifying code and embedded JITs defeat static translation (no Box64 page re-read) | [doc] | report | [research/02](../../research/02-cutting-edge-fixes-build-vs-use-roadmap.md), section 6.1 | link 13; adds to D1.17 |
| UZD13 | On an Adreno 830 the SansNope UnleashedRecomp-Android fork selects by itself a bundled Mesa 26.3 Turnip with `TU_DEBUG=sysmem,nobin`; report 04 says to check the fork has the `dmb` barrier, FPSCR and `memmove` fixes before shipping a build | [doc] | report | [research/04](../../research/04-native-arm64-builds-vs-avx-translation.md), "The recommended build (native Android APK)" | link 12 (a per-app Turnip, D12.3); adds to D2.2 |
| UZD15 | Zelda64Recomp is licensed GPL version 3 (COPYING on its dev branch, read 4 Dec 2026), so a modified build that is distributed must carry its source | [doc] | src | [research/04](../../research/04-native-arm64-builds-vs-avx-translation.md), "Roadmap, hygiene and legal notes" | link 4; adds to D4.23 (licences of the parts) |
| UZD16 | The ReXGlue SDK's LICENSE (main, read 4 Dec 2026) is a BSD 3-clause licence, with portions derived from the Xenia project | [doc] | src | [research/04](../../research/04-native-arm64-builds-vs-avx-translation.md), "Roadmap, hygiene and legal notes" | link 4; adds to D4.23 |
| UZD25 | Anka Native's on-phone Prepare rewrites the game's code and translates its shaders in the background and takes "about an hour for Ocarina of Time", which has about 42,000 shaders (EddizEge/AnkaNative README, main, read 4 Dec 2026) | [doc] | src | [research/05](../../research/05-day-one-system-for-new-recompilations.md), "4b. Porting upstream to Android yourself (NDK + SDL + RT64 Vulkan / ReXGlue)" | link 3; adds to D3.4 |
| UZD28 | Banana Native went from 0 to 11 supported titles in about 4 weeks (report 06, Nov 2026); each game still needs its own profile | [doc] | report | [research/06](../../research/06-switch-2-games-natively-alongside-windows-stack.md), section 4 | link 18 |
| UZD31 | Recompia (Pokopia) for Android, per its README (Dittobyte/Recompia, main, read 4 Dec 2026): one arm64 APK for Android 11 or later with Vulkan 1.3, which holds no game files and builds the game on the phone from the player's dump; on Adreno phones it uses the included Turnip because "the phone's own driver shows a black picture in this game"; translating its shaders on the phone takes about 1.5 to 2 hours on its test phone, a Snapdragon 8 Gen 3 (Adreno 750); 12 GB of RAM is recommended | [doc] | src | [research/07](../../research/07-closing-open-challenges-banana-anka.md), section 7 | link 3; adds to D3.5 (Recompia, the one Android recompile APK) |
| UZD35 | Report 10's counts of recompile projects (Xbox 360: 50 projects, 33 building for Android ARM64; XBE Recomp: 83 builds, 14 on Android; GameCube: 44 builds, 5 on Android) carry no source; needs the tracker they came from | [lead] | report | [research/10](../../research/10-gemini-fact-check-of-research-archive.md), "Day-One System for Console Static Recompilations: RecompForge-ARM64" | link 2; contradicts UZD5 (no GameCube project counts as a static recompile on 24 Nov 2026) |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|
| UZL1 | The ports that already run as native Android APKs (Rayman Origins at 60 fps on a Galaxy S23, Recompia on a Snapdragon 8 Gen 3) show the native-APK rung works on older Snapdragon phones; none has been run on the Fold 7, so rung 1 stays a plan here | UZD34, UZD31, D2.12, C2.1 | link 2 (C2.1) |
| UZL2 | Recompia's own guide puts Adreno phones on Turnip because the system driver draws black, the opposite of Banana Native's Ocarina pick: the driver choice is per game, which the kit's per-app driver choice already allows | UZD31, C12.1, C3.1 | link 12 (C12.1) |

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|
| UZO1 | Where report 10's recompile counts (UZD35) come from, and whether a current tracker agrees with UZD5's 24 Nov rule | Read the trackers report 02 and 05 sampled (heldgames, recomp.gg) once reachable | desk, network | Whether GameCube recompiles exist that could serve NFL Street 2 later |

## Corrections found

- ReXGlue's main branch now reads version 0.13.0 (CMakeLists.txt, 4 Dec 2026); report 04 and D2.8 name v0.12.0, the newest it found on 30 Nov.
- Report 10 gives 44 GameCube recompile builds, 5 on Android, with no source; report 02's tracker says no GameCube project met its static-recompile rules on 24 Nov 2026 (UZD35 against UZD5).
