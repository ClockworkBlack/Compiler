# research/14-gemini-measurement-gaps, link 7: what the hand-staged GM lines left out of report 14's check

> **Slice:** `research-14-gemini-measurement-gaps-ready` · **Prefix:** `LA` · **Sections:** 20 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 3 of 5 data lines (marked `src` or `repo`)

Almost every checked finding of report 14 is already staged as the GM lines in `chain-inbox/2026-12-04-gemini-measurement-gaps/`, the phone's runs (RD, RL) and report 13's slices (XG, XJ); this slice adds only five facts. The one that matters: chain D18.2 says Banana Native's GitHub account "is suspended", but the report it cites (13-banana-native/01) says only that the GitHub repository has been unreachable since 8 Nov 2026, and report 14's check found "suspended" not established (LAD1). A public mirror of v0.3.54 at `41b24b42ee` opens (LAD2), and GPLv3's definition of Corresponding Source was re-read in SPDX's text (LAD3). Two statistics facts from report 13's error-bars note (Fieller's interval blowing up; blocks for dependent data) were read only in that note. E4's run-to-run figures were rejected by the check and are not staged.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| Summary | [research/14-gemini-measurement-gaps/02-verification](../../research/14-gemini-measurement-gaps/02-verification.md), "Summary" | nothing new: the verdict table over the sections below; its findings are staged as GMD1–GMD14 and GML1–GML8 | — |
| E1. Uncertainty statements and minimum repeats | [research/14-gemini-measurement-gaps/02-verification](../../research/14-gemini-measurement-gaps/02-verification.md), "E1. Uncertainty statements and minimum repeats" | LAD4, LAD5; the finite t at 2 runs and the 4-per-arm rule are staged as GMD13, GML4 (and XGD5); the start check is RC1 of the runs inbox | L7.11, C7.6 |
| E2. Modelling GPU time against clock | [research/14-gemini-measurement-gaps/02-verification](../../research/14-gemini-measurement-gaps/02-verification.md), "E2. Modelling GPU time against clock" | nothing new: staged as GML1 (from RD22, RD32, RL5); `dumpsys gpu` and the vendor trace events were not read, only judged | D11.3, D11.6, L11.3, D10.33 |
| E3. Pooling ratios across devices | [research/14-gemini-measurement-gaps/02-verification](../../research/14-gemini-measurement-gaps/02-verification.md), "E3. Pooling ratios across devices" | nothing new: the labelling rule is the chain's practice; "no public repeat data set" is a search with no source to cite | D7.5, D18.13, D3.1, L3.15 |
| E4. Run-to-run variation | [research/14-gemini-measurement-gaps/02-verification](../../research/14-gemini-measurement-gaps/02-verification.md), "E4. Run-to-run variation" | nothing new: the check rejected the figures (no source) | D7.5 |
| C1. Banana Native's threading model | [research/14-gemini-measurement-gaps/02-verification](../../research/14-gemini-measurement-gaps/02-verification.md), "C1. Banana Native's threading model" | nothing new: staged as GMD12, GML3 and XGD16 | D18.1, D18.44 |
| C2. CPU cap files | [research/14-gemini-measurement-gaps/02-verification](../../research/14-gemini-measurement-gaps/02-verification.md), "C2. CPU cap files" | nothing new: staged as GMD4, GMD5 | D5.49 |
| C3. A CPU cut at status 0 as Samsung policy | [research/14-gemini-measurement-gaps/02-verification](../../research/14-gemini-measurement-gaps/02-verification.md), "C3. A CPU cut at status 0 as Samsung policy" | nothing new: staged as RD8, RD32, RL2 (runs inbox), GML2, GMO2 | D5.42, D5.49, L5.26, C5.13 |
| C4. Showing that one thread is clock-limited, without root | [research/14-gemini-measurement-gaps/02-verification](../../research/14-gemini-measurement-gaps/02-verification.md), "C4. Showing that one thread is clock-limited, without root" | nothing new: staged as GMD3, XGD17; the F7 build's debuggable flag is GD55 | D10.34 |
| C5. Per-core power figures | [research/14-gemini-measurement-gaps/02-verification](../../research/14-gemini-measurement-gaps/02-verification.md), "C5. Per-core power figures" | nothing new: staged as GMD6, GMD7, XGD13 | — |
| C6. Dolphin and GTA V | [research/14-gemini-measurement-gaps/02-verification](../../research/14-gemini-measurement-gaps/02-verification.md), "C6. Dolphin and GTA V" | nothing new: staged as GML8; Dolphin's CPU thread is staged as QQD14, QND3 | D7.5 |
| T1. Perfetto config and SQL | [research/14-gemini-measurement-gaps/02-verification](../../research/14-gemini-measurement-gaps/02-verification.md), "T1. Perfetto config and SQL" | nothing new: staged as GMD1, XJD6, XJD8 | D10.32, D10.33, O11.3 |
| T2. vulkan.gpuinfo.org and the Adreno 830 | [research/14-gemini-measurement-gaps/02-verification](../../research/14-gemini-measurement-gaps/02-verification.md), "T2. vulkan.gpuinfo.org and the Adreno 830" | nothing new: staged as GMD14 | D11.27, D11.35, D17.16 |
| T3. Display timing tools | [research/14-gemini-measurement-gaps/02-verification](../../research/14-gemini-measurement-gaps/02-verification.md), "T3. Display timing tools" | nothing new: staged as GMD2, GML5; `gfxinfo framestats` is TWD4 | D11.28, O9.6 |
| L1. Explicit broadcasts and certificate pinning | [research/14-gemini-measurement-gaps/02-verification](../../research/14-gemini-measurement-gaps/02-verification.md), "L1. Explicit broadcasts and certificate pinning" | nothing new: staged as GMD8, GMD9, GML6 | D4.27, D4.29 |
| L2. GPLv3 Corresponding Source | [research/14-gemini-measurement-gaps/02-verification](../../research/14-gemini-measurement-gaps/02-verification.md), "L2. GPLv3 Corresponding Source" | LAD3; 6(b) and 6(d) are staged as GMD10, GMD11, GML7 | D18.39, D18.49 |
| L3. Banana Native's archives | [research/14-gemini-measurement-gaps/02-verification](../../research/14-gemini-measurement-gaps/02-verification.md), "L3. Banana Native's archives" | LAD1, LAD2 | D18.2 |
| The result first | [research/14-gemini-measurement-gaps/README](../../research/14-gemini-measurement-gaps/README.md), "The result first" | nothing new: a summary of 02's verdicts, all staged as the GM lines above | — |
| How it was checked | [research/14-gemini-measurement-gaps/README](../../research/14-gemini-measurement-gaps/README.md), "How it was checked" | nothing new: method only | — |
| What it changes | [research/14-gemini-measurement-gaps/README](../../research/14-gemini-measurement-gaps/README.md), "What it changes" | nothing new: the list of chain lines to change, each carried by GMD1, GMD5, GMD8, GML1, GML2, GML4, GML6 | D4.27, D4.29, L11.3, C11.6, C5.13, O9.6, C7.6, O11.3, D5.49 |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| LAD1 | Banana Native's README names a GitHub repository, github.com/moceure/BananaNative, that has been unreachable since 8 Nov 2026; that it was "suspended" is not established (report 14's check). Read in 13-banana-native/01, section 1.1, "Official home" row, which says only "unreachable since November 8, 2026" | [doc] | repo | [research/14-gemini-measurement-gaps/02-verification](../../research/14-gemini-measurement-gaps/02-verification.md), "L3. Banana Native's archives" | link 18; contradicts D18.2 ("its GitHub account is suspended"): D18.2's own second source says only unreachable; FPS 03's "suspended" is the wording to drop |
| LAD2 | A public mirror of Banana Native at commit `41b24b42ee` (v0.3.54 per 13-banana-native/01, "License" row) opens at github.com/Kaoz625/BananaNative: its `android/NOTICE.md` at that commit was fetched from raw.githubusercontent.com on 4 Dec 2026 and begins "Banana Native: license notice for the Android build" | [doc] | src | [research/14-gemini-measurement-gaps/02-verification](../../research/14-gemini-measurement-gaps/02-verification.md), "L3. Banana Native's archives" | link 18; adds to D18.2 ("Mirrors and forks are not release channels"): a source copy of v0.3.54 survives outside the moved home |
| LAD3 | GPLv3 section 1: the Corresponding Source of object code is "all the source code needed to generate, install, and (for an executable work) run the object code and to modify the work, including scripts to control those activities", less the System Libraries and general-purpose tools or generally available free programs used unmodified. Re-read in spdx/license-list-data main, `text/GPL-3.0-or-later.txt`, 4 Dec 2026 | [doc] | src | [research/14-gemini-measurement-gaps/02-verification](../../research/14-gemini-measurement-gaps/02-verification.md), "L2. GPLv3 Corresponding Source" | link 18; the licence text behind D18.39's list (tag, picks, patches, build scripts and CI) and D18.49 |
| LAD4 | Fieller's confidence interval for a ratio of two measured means becomes infinite when the denominator's uncertainty approaches its size ("When g is very close to 1, the confidence interval is infinite"); for two similar systems the ratio interval is about √2 wider than either system's own (Kalibera and Jones, section 10.2), per report 13's error-bars note, claim error-bars-08 | [doc] | report | [research/14-gemini-measurement-gaps/02-verification](../../research/14-gemini-measurement-gaps/02-verification.md), "E1. Uncertainty statements and minimum repeats" | link 7; a caution for any ratio of a cap A/B (C7.6); beside the staged Fieller lines GD111, HD41 |
| LAD5 | A resampling interval for dependent data needs blocks: the `arch` package (7.2.0) offers the stationary bootstrap, the circular block bootstrap and an optimal block length, and warns that the moving-block form under-samples the ends; for one session, whole minutes resampled in blocks give a within-run interval where a single run has no between-run spread (report 13's error-bars note, claim error-bars-35) | [doc] | report | [research/14-gemini-measurement-gaps/02-verification](../../research/14-gemini-measurement-gaps/02-verification.md), "E1. Uncertainty statements and minimum repeats" | link 7; adds to D7.15 and D7.30 (how one run's figures could carry an interval) |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|
| LAL1 | When D18.2 is folded again, it should say the GitHub repository has been unreachable since 8 Nov 2026, not that the account is suspended, and may name that a public mirror of v0.3.54 exists while still not being a release channel | LAD1, LAD2, D18.2 | link 18 (D18.2) |

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|

## Corrections found

- Chain D18.2 and FPS 03 ("Home and hand-over.") call Banana Native's GitHub account "suspended"; 13-banana-native/01, section 1.1, the other source D18.2 cites, says only that the repository has been unreachable since 8 Nov 2026, and report 14's check (L3) found "suspended" not established. Staged as LAD1.
