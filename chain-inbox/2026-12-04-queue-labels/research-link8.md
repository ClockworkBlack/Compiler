# research, link 8: report 01's game status and GTA V crowd figures, and report 02's tuning without root

> **Slice:** `research-link8` · **Prefix:** `KM` · **Sections:** 3 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 1 of 6 data lines (marked `src` or `repo`)

The most important finding, re-read in the controlled test's own README (tarikbc/gtav-android, main): on the AYN Thor the GPU at its top clock (GameNative's Power Control 8/8) lifted the built-in benchmark's overall rate from 38.6 to 47.0 fps (+22 %, the figure report 02 quotes), while its steady pass 4 went from 42.1 to 48.6 (+15 %), both with TSO left off by mistake in that run; the chain holds only the pass-4 pair and the correction (D1.9). Report 01's crowd table is held or staged (D1.8, D7.13, D7.38, TRD19, TRD21, TZD10), as are its GTA VI and Take-Two facts (D1.3, D1.18), and the 59 % Social Club figure (TPD9). New from report 01 only: both GTA V editions need a Rockstar account and periodic online entitlement checks, the two editions' minimum PC specs, EA's 2026 football games, and NFL Street 3 being a PS2 and PSP game only.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| 1. Status of each game (verified late November 2026) | [01-windows-pc-games-on-galaxy-z-fold-7](../../research/01-windows-pc-games-on-galaxy-z-fold-7.md), section 1 | KMD1, KMD2, KMD3, KMD4, KMD6; GTA VI's launch, streaming and the Leonida takedown are held; its sales figures and GTA V's 2015 PC history have no bearing on the phone and are left out | D1.3, D1.4, D1.12, D1.16, D1.18, D1.5 |
| 4. Real-world GTA V performance on Snapdragon 8 Elite phones | [01-windows-pc-games-on-galaxy-z-fold-7](../../research/01-windows-pc-games-on-galaxy-z-fold-7.md), section 4 | nothing new: the crowd table is held or staged (TRD19, TRD21, TZD10), the 90 fps post as TVD5, the stress tests in D1.11, Rockstar support and "launch without internet" in D1.14 and YHD2 | D1.8, D1.11, D1.14, D1.15, D7.13, D7.38 |
| 4.5 Android-side tuning without root | [02-cutting-edge-fixes-build-vs-use-roadmap](../../research/02-cutting-edge-fixes-build-vs-use-roadmap.md), section 4.5 | KMD5; the pin's 3 % and the core layout are held, Social Club's 59 % staged as TPD9, the ADPF claim corrected by D4.1 | D1.9, D1.19, D10.18, D4.1, C17.7 |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| KMD1 | Report 01: both GTA V editions need a Rockstar Games account, the Rockstar Games Launcher and periodic online entitlement checks, even when bought on Steam or Epic. Not re-read at Rockstar's pages. | [vendor] (Rockstar) | report | [01-windows-pc-games-on-galaxy-z-fold-7](../../research/01-windows-pc-games-on-galaxy-z-fold-7.md), section 1 | link 8; adds to D8.9 and D8.10 (activation is the blocker), and means play needs the network after activation too |
| KMD2 | Report 01's minimum PC specs for GTA V (Steam, Nov 2026): Legacy 4 GB RAM, a GeForce 9800 GT or Radeon HD 4870, an older quad-core; Enhanced 8 GB RAM, a GTX 1630 or RX 6400 (4 GB), a Core i7-4770 or FX-9590, ray tracing, DLSS/FSR and DirectStorage. | [vendor] (Rockstar, Steam store) | report | [01-windows-pc-games-on-galaxy-z-fold-7](../../research/01-windows-pc-games-on-galaxy-z-fold-7.md), section 1 | link 1; adds to D1.12 (sizes and APIs) |
| KMD3 | EA's 2026 football games, as report 01 lists them: Madden NFL 27 (13 Aug 2026; PS5, Xbox Series X/S, Switch 2, PC) and EA Sports College Football 27 (9 Jul 2026; PS5, Xbox Series X/S and, for the first time, PC); neither is a "Street" game nor on Android, and Madden 27 is a Frostbite game with online modes and EA's account and anti-cheat stack. | [vendor] (EA) | report | [01-windows-pc-games-on-galaxy-z-fold-7](../../research/01-windows-pc-games-on-galaxy-z-fold-7.md), section 1 | link 1; adds to D1.16 (no "NFL Street 2026") |
| KMD4 | The original NFL Street games, by report 01: NFL Street (13 Jan 2004; PS2, Xbox, GameCube), NFL Street 2 (Dec 2004; PS2, Xbox, GameCube; PSP *Unleashed* Mar 2005) and NFL Street 3 (Nov 2006; PS2 and PSP only). So NFL Street 3 has no GameCube version for Dolphin. | [report] | report | [01-windows-pc-games-on-galaxy-z-fold-7](../../research/01-windows-pc-games-on-galaxy-z-fold-7.md), section 1 | link 19; adds to D1.16 and KGD1 (staged: the PS2 and PSP emulators) |
| KMD5 | On the AYN Thor (Snapdragon 8 Gen 2, GameNative 1.3.0, GTA V Legacy, built-in benchmark, all Low, 1280x720), setting GameNative's Power Control GPU power level to 8/8 (the top clock), with TSO left off by mistake (D1.9), lifted the overall rate from 38.6 to 47.0 fps (+22 %, "the single biggest gain measured") and pass 4 from 42.1 to 48.6 fps (median frame 23.9 to 19.2 ms); runs of one set-up differ by up to 10 %; with TSO on, the top clock, a pin and parking together gave 40.4 overall (run 18) (tarikbc/gtav-android README on main and its TESTING and PERFORMANCE pages, read 5 Dec 2026). | [other] (AYN Thor) | src | [02-cutting-edge-fixes-build-vs-use-roadmap](../../research/02-cutting-edge-fixes-build-vs-use-roadmap.md), section 4.5 | link 17; adds to D1.9 (which holds the pass-4 pair only); C17.7 keeps Power Control out of every baseline, and on the phone a raised GPU floor adds heat (STATE, Keep GPU clock up); overlaps XAD2 (the overall rate, 38.6 to 47.0 fps with the GPU at its top clock; read here in the test's own README: src) |
| KMD6 | A secondary guide (cloudloadout.com) says PS Plus Premium streaming carries GTA VI on PS5 and PlayStation Portal only; report 01 could not confirm it with Sony, and it would not include Android phones either way. | [report] | report | [01-windows-pc-games-on-galaxy-z-fold-7](../../research/01-windows-pc-games-on-galaxy-z-fold-7.md), section 1 | link 1; adds to D1.3 (Remote Play from one's own console is the route) |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|

## Corrections found

None. Report 02's "+22 % overall" for the GPU floor is the benchmark's overall rate; the steady pass rose 15 % (KMD5), and both ran with TSO off by mistake (D1.9).
