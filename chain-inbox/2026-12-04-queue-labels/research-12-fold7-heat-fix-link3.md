# research/12-fold7-heat-fix, link 3: three source lists (the runner's CPU use, the runner project's own guidance, the emulation community on heat)

> **Slice:** `research-12-fold7-heat-fix-link3` · **Prefix:** `TH` · **Sections:** 3 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 1 of 1 data lines (as staged: 19 of 20) (marked `src` or `repo`)

The three sections are lists of web addresses with dates; what each address was used for sits in report 12's evidence notes L4, L5 and W8, and the chain already holds most of it. Staged here are 20 facts the chain lacks, each read again in those notes or, for six, in a public page opened for this slice (upstream's v0.3.54 tree on a public mirror, and the sibling runner's game note). The two most useful finds: upstream's own pages record a Galaxy Z Fold 7 twice (a Prepare of 35,045 shaders in about 14 minutes, and a multiplayer test on a Turnip driver), which D3.18 says do not exist; and the sibling runner's figures for a fixed GPU clock floor, which gained frames only on a cool phone and lost them on a warm one. Other Samsung phones' clock caps at thermal status 0 and 1 are staged beside this phone's own.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| L4: Where the runner uses the CPU, and the cool profile | [research/12-fold7-heat-fix/sources](../../research/12-fold7-heat-fix/sources.md), "L4: Where the runner uses the CPU, and the cool profile" | nothing new: a list of three web addresses with dates. The first (upstream issue 683) is held and staged; the second (a mainline Linux patch of 11 Dec 2025 that puts cpu0–5 and cpu6–7 on two clock domains) is read on the phone itself and staged from mainline; the third (a Geekbench upload from an SM-F966U, which report 12 read only as a search summary) is held | D5.13, D18.24, D10.18, D10.19, L10.11; staged elsewhere: YFD15 and TKD10 (issue 683), GMD6 and GD25 (the two clock domains) |
| L5: The runner project's own guidance and device reports | [research/12-fold7-heat-fix/sources](../../research/12-fold7-heat-fix/sources.md), "L5: The runner project's own guidance and device reports" | THD1, THD2, THD3, THD4, THD5, THD6, THD7, THD8, THD9, THL1, THO1 | D7.3 (issue 636's five switches), D5.13, D18.24, D5.33, D3.19, D3.11, D3.18, D18.16, D5.24, D5.25, D5.26, D5.27, D7.20, D18.3; staged elsewhere: TAD20 (issue 627), TAD21 and TAD22 (Prepare and heat, pull request 655), TLD1 (pull request 710), TKD10 and YFD15 (issue 683), YAD10, YAD12 and YAD13 (pull request 703's frame generation), YPD12 and YAD5 (issue 338's maps), XED3 |
| W8: What the emulation community does about heat | [research/12-fold7-heat-fix/sources](../../research/12-fold7-heat-fix/sources.md), "W8: What the emulation community does about heat" | THD10, THD11, THD12, THD13, THD14, THD15, THD16, THD17, THD18, THD19, THD20, THL2, THL3 | D7.4, D5.33, D18.23, D5.13, D18.24, D18.3, D5.25, D4.4, D5.37, D7.12, D5.49, D11.10, D4.13, D16.33, D17.27, D17.45, D5.46, D5.47, D4.34; staged elsewhere: YED6 and XVD3 (the Galaxy S25 Edge runs), GD31 and GD32 (DroidDeck issue 64), TED14 to TED18 (the cap lists, the Galaxy S25's ceiling after a load cut, the target SDKs, pull request 710 not run on Qualcomm's driver, the sibling runner's heat states) |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| THD7 | How far upstream has moved past the release the F7 builds start from: the project's releases page listed v0.3.54 (28 Nov 2026) first and counted "678 commits to android since this release" at the read quoted in evidence L5, then 696 and 702 at two reads of 2 Dec 2026 quoted in evidence W8 ("count moves; was 696"); the tags page showed nothing after 28 Nov. Read in evidence L5's notes on row L5-12 and evidence W8's on row W8-3. | [doc] | repo | [research/12-fold7-heat-fix/sources](../../research/12-fold7-heat-fix/sources.md), "L5: The runner project's own guidance and device reports" | link 18; gives a size to D18.24's "in no release" and to D4.2: about 700 commits sit between the F7 base and upstream's `android` branch, pull requests 710 and 655 among them (D5.26) |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|
| THL1 | CPU caps at a low thermal status are not peculiar to this phone. A Galaxy Z Fold 8 logged 2,227 MHz on both clusters, 61 % and 47 % of their top clocks, at status 1 (THD3); a Galaxy S25 fired the app's heat line at status 0 with a cooler on (THD12); upstream's own Honor phone fell from 30 to 20 fps at a cap of 55–61 % while its status read light (THD5). This phone's 1,996 / 1,958 MHz at status 0 is 57 % and 44 %. So C5.13's "policy, not heat" is better read with L5.26 and the staged runs (QAD8): the caps follow temperature below the status steps on every phone seen, and a cap near 57 % can by itself cost the step from 30 to 20 fps in a view that loads the CPU [inferred]. | THD3, THD5, THD12, QAD8, D5.42, D5.24, C5.13, L5.26 | link 5 (C5.13) |

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|
| THO1 | What upstream's memory reference says about a Galaxy Z Fold 7. Evidence L5's re-check names a second mention at `docs/reference/memory.md` line 880 on upstream's `android` branch of 2 Dec 2026; the page at v0.3.54, and the public mirror's branches read on 4 Dec 2026, have no Fold 7 line | Open upstream's `docs/reference/memory.md` on its `android` branch (the project's own site) and search it for "Fold 7"; note the figure, the driver and the date. Expected: a memory or map count from the same Fold 7 as THD8 and THD9, on a Turnip driver | a session that can reach the project's site; no phone | Whether upstream holds a memory-map or memory figure from a Fold 7 to set beside this phone's own counts (D7.23) |

## Corrections found

- Evidence L5's re-check of row L5-12 places upstream's Fold 7 mentions at `packing.md` line 404 and `memory.md` line 880, which are line numbers of the `android` branch of 2 Dec 2026. At the release tag v0.3.54 the packing line is 303 and `memory.md` has no Fold 7 line; a further mention, `wiki/Multiplayer.md` line 8, is in neither list of that note (evidence W8's re-check of W8-5 names it in passing).
- D3.18 says "Neither runner has published a Fold 7 measurement". Upstream's packing reference holds one (THD8), though of Prepare, not of a game; the rest of D3.18 stands (the device pages list no Fold 7).
- Evidence W8's note on row W8-2 quotes "The thermal engine then cut its highest clock to 461 MHz" without the phone. In the sibling runner's game note the 461 MHz is the warm Galaxy Z Fold 8's (THD10), and the cool Fold's gain came with a battery about 2 °C warmer than the control.
- The L4 list's Geekbench entry was read "from the search summary only", and evidence L4 says the page was not opened; D10.19 rests on another reading (firmware 07), not checked here.
