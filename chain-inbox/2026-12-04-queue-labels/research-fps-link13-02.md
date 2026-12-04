# research/fps, link 13: the translation stack's dead ends and the earlier GTA V ledger (time, measurements, settings, FEX, A/B list, raw leads, inconsistencies)

> **Slice:** `research-fps-link13-02` · **Prefix:** `TV` · **Sections:** 8 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 4 of 10 data lines (marked `src` or `repo`)

The most useful new fact, re-read in the controlled test's own `PERFORMANCE.md`: on the AYN Thor, rendering Social Club's overlay in software lifted the TSO-on benchmark from 52.5 to 55.4 fps in pass 4 and from 40.4 to 48.7 overall, with 65 long frames against 401, because the overlay's GPU helper competed with the game for the GPU. Almost everything else in these sections is already in the chain (the Thor figures in D1.9, D1.10, D7.5, D14.17; the crowd figures in D1.8, D7.13; the stack in C1.5, D1.14, D17.21; the absences in D2.17, D13.18, L13.13, L12.14) or staged (the 59 % Social Club figure as TPD9, the other phones' crowd rows as TRD19 and TRD21, Korea's GOS order as TSD56). The raw reports' GTA V leads stay [lead]: their videos and sources could not be opened, and the "x87 14x" figure is not in FEX's commit log.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| Dead ends | [fps/notes/gtav-translation-stack](../../research/fps/notes/gtav-translation-stack.md), "Dead ends" | nothing new: every absence is held (FEX-2612, FEX against Box64, hardware TSO, `noconform`) or superseded by later measurements (ntsync off, D7.7) | D13.18, D2.17, L13.13, L12.14, D7.7, S13.4 |
| 2. Where the time goes | [fps/notes/prior-gtav](../../research/fps/notes/prior-gtav.md), section 2 | TVD1, TVD2, TVD3, TVD4, TVL1; the 59 % figure staged as TPD9; Korea's GOS order as TSD56 | D1.9, D1.10, D7.5, D4.14, D14.17, D1.11, D4.4, D10.18, D1.14 |
| 3. Measurements and database figures | [fps/notes/prior-gtav](../../research/fps/notes/prior-gtav.md), section 3 | TVD5, TVD6; other phones' crowd rows staged as TRD19, TRD21 | D1.8, D1.9, D7.13, D7.25, D2.17 |
| 4. Container, Wine and launcher settings | [fps/notes/prior-gtav](../../research/fps/notes/prior-gtav.md), section 4 | nothing new: held, or staged as YMD4 (Optimize) and TSD12 (launch without internet) | C1.5, D1.10, D1.14, D13.10, D8.2, D17.25, S17.27, D17.28 |
| 5. FEX and CPU translation settings | [fps/notes/prior-gtav](../../research/fps/notes/prior-gtav.md), section 5 | nothing new: every row is held | D1.14, D17.21, D1.28, L1.19, D4.14, D4.6, D13.35, D10.20, D8.17, D8.18 |
| 11. A/B list, protocols and pass/fail rules | [fps/notes/prior-gtav](../../research/fps/notes/prior-gtav.md), section 11 | nothing new: protocols and plans, none run | D7.14, O9.6, D7.7 |
| 14. Leads in reports 09 and 10 that report 11 did not judge | [fps/notes/prior-gtav](../../research/fps/notes/prior-gtav.md), section 14 | TVD7, TVD8, TVD9 | D13.21, D12.41, D14.43, D12.23 |
| Inconsistencies between reports | [fps/notes/prior-gtav](../../research/fps/notes/prior-gtav.md), "Inconsistencies between reports" | TVD10; the rest are settled by later chain lines (see Corrections found) | D1.9, D1.12, D7.25, D10.1, D13.10, D1.28 |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| TVD1 | On the AYN Thor (Snapdragon 8 Gen 2, GameNative 1.3.0, GTA V Legacy, 1280x720, built-in benchmark, GPU at its top clock, core pin, launchers parked), rendering Social Club's overlay in software (the project's fourth `libcef` patch, launcher v0.2.1) with TSO on gave 55.4 fps in pass 4 (median 18.7 ms) and 48.7 overall, with 65 frames over 50 ms, against 52.5, 40.4 and 401 with the overlay on the GPU, one run each: "the overlay's GPU helper had been competing with the game for the GPU" (tarikbc/gtav-android, `docs/how-it-works/PERFORMANCE.md` and `README.md` on `main`, read 4 Dec 2026) | [other] (AYN Thor) | src | [fps/notes/prior-gtav](../../research/fps/notes/prior-gtav.md), section 2 | link 1; adds to D1.9 and D1.10 (the TSO-on 52.5 run) and to TPD9 (the overlay's 59 % of a core) |
| TVD2 | On the 16 GB AYN Thor, free memory fell to 4 GB during GTA V Legacy at 1280x720 and to 3.3 GB at 1920x1080, where one of two sessions was killed by Android about 90 s into the game (tarikbc/gtav-android, `README.md` "What to expect" and `PERFORMANCE.md` on `main`, read 4 Dec 2026) | [other] (AYN Thor) | src | [fps/notes/prior-gtav](../../research/fps/notes/prior-gtav.md), section 2 | link 1; adds the 720p figure to D1.10 (which holds only the 1080p 3.3 GB) |
| TVD3 | A GameNative fork's pull request (niceandeevee/GameNative #54) measured startup falling from 46 s to 33 s with FEX's disk cache (`FEX_DISKCACHE`) together with a listing cache; report 11 relays it as "measured elsewhere", and the repository names neither the device nor the game | [report] | report | [fps/notes/prior-gtav](../../research/fps/notes/prior-gtav.md), section 2 | link 13; adds to D4.14 (`FEX_DISKCACHE` exists) and to the manifest's fex-cache A/B: a start-time gain, not a frame-rate one |
| TVD4 | DroidDeck's blog claimed that Samsung's Game Optimizing Service drops the GPU to about 300 MHz after about 10 minutes for apps it does not recognise; report 01 relays it with no link, and nothing has corroborated it | [report] | report | [fps/notes/prior-gtav](../../research/fps/notes/prior-gtav.md), section 2 | link 5; adds to D4.4 (the same blog gave no method, and issue #64 saw the clamp hold whatever the package) |
| TVD5 | A Facebook post of 21 Jun 2026 claimed "GTA V a 90fps estables en Galaxy Z Fold7" in GameHub 6.0.9 with GTA V Legacy; no settings, resolution or cap are given, and report 01 treats it as unverified | [report] | report | [fps/notes/prior-gtav](../../research/fps/notes/prior-gtav.md), section 3 | link 7; adds to D7.13 (no controlled Fold 7 figure exists; this is not one) |
| TVD6 | A YouTube comparison of FEX 2510 against Box64 0.3.8 in Winlator Ludashi on a Snapdragon 8 Gen 3 phone exists (report 03, B4), but its method and figures could not be verified: no source with numbers was found | [lead] | report | [fps/notes/prior-gtav](../../research/fps/notes/prior-gtav.md), section 3 | link 13; adds to D2.17 (no documented FEX against Box64 comparison on this chip); needs the video's settings and figures |
| TVD7 | Raw report 10 says "community tests" on Snapdragon 8 Elite devices ran GTA V Legacy at 40–55 fps uncooled in a "Balance" mode with two performance cores off (GameHub 6.2.1, Turnip v26.2.0, a 27-minute test without crashes) and up to 60 fps in "Performance" mode at 1280x720, in a 4–6 GB process; the two cited videos were not opened and the claim is tied to no passage | [lead] | report | [fps/notes/prior-gtav](../../research/fps/notes/prior-gtav.md), section 14 | link 7; would contradict D7.25 (the only same-chip figure, "just above 40") if real; needs the videos' device, scene and length |
| TVD8 | Raw report 10 says that ending `GTAVLauncher.exe` in the middle of a game triggers an anti-tamper crash within 30 minutes; no source is tied to it | [lead] | report | [fps/notes/prior-gtav](../../research/fps/notes/prior-gtav.md), section 14 | link 8; needs a source or a run that ends the launcher mid-game |
| TVD9 | Raw report 10's "x87 14x speedup" for FEX-2605 has no match in FEX's commit log at `efe2bb7` (no commit message names 14x or a speed-up for x87); FEX-2605 (8 May 2026) holds JIT-inlining of reduced-precision x87 operations (F64SCALE, F2XM1, ATAN, FYL2X), and the FPREM inlining of 14 Apr first appears in FEX-2607 | [doc] | src | [fps/notes/prior-gtav](../../research/fps/notes/prior-gtav.md), section 14 | link 13; next to D13.21 (FEX-2611's own Arxan note); the reduced-precision path matters only with x87 reduced precision on (Intermediate sets it, D17.21); overlaps WED8 (the reduced-precision x87 inlining of FEX-2604 to FEX-2607) |
| TVD10 | The controlled test's README gives GTA V Legacy's Epic download as 117 GB, about 120 GB on disk (tarikbc/gtav-android, `README.md` "What you need" on `main`, read 4 Dec 2026), against Steam's 125 GB storage requirement (D1.12) and raw report 10's "about 93–105 GB" | [doc] | src | [fps/notes/prior-gtav](../../research/fps/notes/prior-gtav.md), "Inconsistencies between reports" | link 1; adds to D1.12 (125 GB is a store requirement, not the installed size) |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|
| TVL1 | On the owner's route Rockstar's real launcher and Social Club run beside the game (D8.2), so the overlay's GPU helper may take GPU time from GTA V as it did on the Thor, where software rendering was worth 5.5 % in pass 4 (55.4 against 52.5) and 20.5 % overall (48.7 against 40.4) with TSO on. Record in the first Legacy run whether Social Club renders on the GPU, and treat its share as a candidate cause of a low floor [inferred] | TVD1, D8.2, D1.9 | link 8 (C8.4) |

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|

## Corrections found

- `research/fps/notes/prior-gtav.md`, section 2, row prior-gtav-14 (and "Claims never sourced", item 9): the 59 % Social Club figure has a source, tarikbc/gtav-android's README on `main` ("the Social Club overlay's web renderer alone took 59 % of a fast core during a benchmark"); report 11's "no source found" is wrong; staged as TPD9 by another slice.
- Same file, row prior-gtav-13 and "Claims never sourced", item 8: report 08's "3 of 12 runs" in the bad mode; the origin's `PERFORMANCE.md` says "Three of eleven runs", which D1.9 already holds.
- Same file, "Inconsistencies between reports", item 3 (56.4 against 52.5 fps): settled at the origin; every run after the first TSO-off test kept TSO off by mistake, so 57.1 against 52.5 is the like-for-like pair (D1.9).
- Same file, item 23 (the Lenovo Y700 Gen 4's 12 GB against "16gb-ram" in the cited address): the article's text says the Y700 Gen 4 had "12GB of RAM" (`research/fps/notes/verification/gtav-measurements.verify.md`, gtav-measurements-10); the 16 GB in the address belongs to the article's headline device. D7.25 stands.
- Same file, row prior-gtav-117: raw report 10's "x87 14x speedup" is not in FEX's commit log at the pin (TVD9).
- Same file, item 19 and row prior-gtav-107: "the owner's Android 17 phone" is stale; the phone runs Android 16 (D10.1), as the row's own correction already says.
