# research/fps, link 5: the thermal envelope's comparisons and the watt budget's working

> **Slice:** `research-fps-link5-04` · **Prefix:** `TN` · **Sections:** 15 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 1 of 2 data lines (as staged: 13 of 30) (marked `src` or `repo`)

The most important finding is about the watts the chain leans on: Notebookcheck's 13.8–16.7 W "flat out" figures for same-chip Samsung phones (D5.9) are read at the charger's mains side at maximum brightness, and about 16.5 W is reached by Samsung phones on three different chips, so it looks like a Samsung-wide ceiling at the plug, not the chip's own draw (TND8, checked in the note's verification file). The two notes' headline facts are mostly held already: the missing vapour chamber and the 45.4–66.9 % stress range (D5.8), the break-even rule (L7.2), the 3–4 W budget (D5.9), the Genshin 30-minute run (D7.21), the kit's unsigned watts (D7.37), MyDrivers' two watt points (XUD12) and much of the reviewers' data (XUD6–XUD14, TBD1–TBD10). What is new: the comparison phones' temperature ceilings (a ROG Phone 9 throttles hard at 34.9 °C in its default mode and holds steady at 55.8 °C in X-Mode), the instability of the notes' decay fit, the budget's four methods and its corrected form (plan on about 4 W; the folded and open split has no support), the per-frame energy allowance, a doubled emulator overlay reading, and AOSP's `cmd battery get current_now`, which exists only behind a flag (read in the source). The kit's README has since moved to wireless debugging for watt readings, so the note's complaint about it is overtaken (TND30). Not traced: a rated 4,272 mAh for the Fold 7's two cells (search summary only, TND24).

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| CPU throttling tests | [fps/notes/device-fold7-thermal-envelope](../../research/fps/notes/device-fold7-thermal-envelope.md), "CPU throttling tests" | TND1, TND2 (Digit's 82 %, GSMArena and the RedMagic 10S Pro: nothing new, staged as XUD10) | D5.51 |
| Temperature ceilings under 3DMark stress | [fps/notes/device-fold7-thermal-envelope](../../research/fps/notes/device-fold7-thermal-envelope.md), "Temperature ceilings under 3DMark stress" | TND3, TND4, TNL1 (the Fold 7's 39.2 °C: staged as XUD8) | D5.8 |
| Working for the derived figures (all inferred) | [fps/notes/device-fold7-thermal-envelope](../../research/fps/notes/device-fold7-thermal-envelope.md), "Working for the derived figures (all inferred)" | TND5, TND6 (the median and the headroom rule are in the chain; the surface-shedding sum is staged as TBD9; the mean 16 % over the floor as XUD6) | D5.8, L7.2, D5.9 |
| Levers | [fps/notes/device-fold7-thermal-envelope](../../research/fps/notes/device-fold7-thermal-envelope.md), "Levers" | nothing new: advice; its facts are D5.44 (case off, start cool), D5.53 (Pause USB PD), XVD4 (Samsung's case advice), TED8 (the screens' area) and S5.1 (where the cooler goes) | D5.44, D5.53, S5.1, L7.2 |
| Contradictions with the earlier reports | [fps/notes/device-fold7-thermal-envelope](../../research/fps/notes/device-fold7-thermal-envelope.md), "Contradictions with the earlier reports" | nothing new: the chamber is D5.8 and TBD1; the earlier "10–15" and "10–20 minutes" are already marked in links 1 and 3; the mixed tests are labelled in D1.11; report 10's 48.1 % is staged as HD34; item 6 is under "Corrections found" | D5.8, D1.11, D5.6 |
| Dead ends | [fps/notes/device-fold7-thermal-envelope](../../research/fps/notes/device-fold7-thermal-envelope.md), "Dead ends" | TND7 (no folded-against-open stress test, no cooler test and no update before-and-after: O9.8 and D10.54 already hold these; Mobilissimo's figure is staged as XUD10) | O9.8, D10.54 |
| Open questions | [fps/notes/device-fold7-thermal-envelope](../../research/fps/notes/device-fold7-thermal-envelope.md), "Open questions" | nothing new: questions only; the headroom at the plateau is answered by the phone's own thresholds (RD1, staged), the rest are O9.8 and XUO1 | O9.8 |
| Summary | [fps/notes/gap-power-budget](../../research/fps/notes/gap-power-budget.md), "Summary" | nothing new: it sums the claims and tables, staged from those sections below | D5.9, D7.21, D7.37 |
| Claims | [fps/notes/gap-power-budget](../../research/fps/notes/gap-power-budget.md), "Claims" | TND8–TND24, TNL2, TNO1, TNO2 (claims 03, 06, 25, 27, 34, 40, 43, 44, 46, 48 are held: XUD12, D7.21, GD73, XOD2, XGD14, XZD2, D7.37, XUD14) | D5.9, D7.21, D7.37, D11.41 |
| Verbatim quotes | [fps/notes/gap-power-budget](../../research/fps/notes/gap-power-budget.md), "Verbatim quotes" | nothing new: the quotes behind the claims staged above | — |
| A. Measured watts (and watts derived from measured runtimes) | [fps/notes/gap-power-budget](../../research/fps/notes/gap-power-budget.md), "A. Measured watts (and watts derived from measured runtimes)" | TND25 (every other row repeats a claim staged above, or XUD12, TBD13, GD73) | D5.9, D11.41 |
| B. Heat balance from Notebookcheck's surface grids (inferred) | [fps/notes/gap-power-budget](../../research/fps/notes/gap-power-budget.md), "B. Heat balance from Notebookcheck's surface grids (inferred)" | TND26, TND27 (the grid itself is staged as TBD2) | D5.9 |
| Estimated steady-state budget for a bare Fold 7 at 22 °C (inferred) | [fps/notes/gap-power-budget](../../research/fps/notes/gap-power-budget.md), "Estimated steady-state budget for a bare Fold 7 at 22 °C (inferred)" | TND28, TNL3 | D5.9, D7.21 |
| Rule for the first five minutes of a capped run (inferred) | [fps/notes/gap-power-budget](../../research/fps/notes/gap-power-budget.md), "Rule for the first five minutes of a capped run (inferred)" | TND29 (the bands themselves are staged as XUD14) | D5.52, D7.37 |
| Contradictions with the earlier reports | [fps/notes/gap-power-budget](../../research/fps/notes/gap-power-budget.md), "Contradictions with the earlier reports" | TND30 (items 1 and 2 under "Corrections found"; items 3–5 confirm D5.9, L7.2 and D7.37) | D5.9, L7.2, D7.37 |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| TND16 | Near the top of the curve power goes roughly with the square of the frame rate: a Galaxy S25 Ultra's Wild Life floor was 76.0 of 138.4 fps (55 %) for about 5.2 of 15.9 W (33 %), an exponent of 1.9–2.1. It mixes a GPU stress test with a CPU and GPU battery run, so treat it as "about 2". | [inferred] (from [8E] Galaxy S25 Ultra, Notebookcheck) | report | [fps/notes/gap-power-budget](../../research/fps/notes/gap-power-budget.md), "Claims" | link 7; behind L7.13's "cap from the first minute" (bursts above the cap cost heat out of proportion) |
| TND30 | The kit's README (4 Dec 2026, lines 49 and 96) now says to measure over wireless debugging with the cable out, as "a USB cable charges the phone, which adds heat and spoils the watt readings", and `heat check` only notes a USB cable; the note's "the README steers users to USB" (claim 44, contradiction 6, read 2 Dec) is overtaken. `power_w_avg` still averages every sample whatever the charging flag says (`kit/f7kit/bench.py` lines 537–540). | [doc] | repo | [fps/notes/gap-power-budget](../../research/fps/notes/gap-power-budget.md), "Contradictions with the earlier reports" | link 7; the first half of D7.37's problem (the connection) is fixed in the kit's advice, the second (unsigned averaging) is not |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|
| TNO1 | One game's whole-phone watts at a 30 and a 60 cap on the owner's Fold 7 (no such pair exists for any Snapdragon 8 Elite phone). Expected: well under double at 60, as Honor of Kings suggests (TND15), unless the game is near the GPU's top (TND16). | `f7 bench` unplugged over wireless debugging, the same scene at each cap from a cool start, minutes 2–5, cross-checked with the battery percentage | phone, adb, cool start | Whether a 30 cap saves enough power to matter (L7.13), and TNL3's per-frame allowance |
| TNO2 | Whether `cmd battery get current_now` answers on the owner's firmware (AOSP gates it behind a flag). Expected: no output, as the flag is new and Samsung's `dumpsys battery` already prints its own current line (GD59, staged). | `adb shell cmd battery get current_now` and `-f`, once, unplugged | phone, adb | A second current source for the kit beside `dumpsys battery` (D7.37) |

## Corrections found

- Report 12/07 (section 1's table) dates the Electronics Cooling figure of 2.2–3.8 W at a 45 °C skin limit to 2023; the gap note and its verification file give the article's date as 30 November 2015 (TND12).
- The gap note's contradiction 2 and TND27 read Notebookcheck's grid as heat crossing the hinge when open; the verification file's new finding 5 quotes 163.com (22 Jul 2025) that the cover-screen half "基本不参与散热" (basically takes no part in shedding heat), and Tom's Guide's thermal camera (TBD3, staged) agrees; so the note's larger open-phone budget (4.5 W against 3.5 W folded) has no support (TND28).
- The gap note's contradiction 6 and claim 44 say the kit's README steers users to USB; on 4 Dec it steers to wireless debugging with the cable out (TND30).
- The gap note's contradiction 1: the GTA V note's "40 W (45 W peak)" for a RedMagic 11 Pro came from the same channel and GameHub overlay that Wccftech found doubled (TND18), so it is probably about 20 W [inferred]; not in the chain.
- The thermal note's contradiction 6: report 06's "about 20–26" fps after 15 minutes and report 07's "about 22–28" for Ocarina keep 80–93 % of the cold figure, while the reviewers' stress runs keep 45–67 % (D5.8); the owner's own run A read 21.9 fps median in Link's house under a 30 cap from a warm-ish start (XVL3, staged). The earlier estimates are optimistic unless the cap keeps the load inside the budget.
- The thermal note's "Temperature ceilings" table and summary give 46–56 °C for other 8 Elite phones; the verification file widens it to 42–56 °C with the S25 family by the same method (S25 Ultra 42.3, S25 44.8, S25+ 46.2 °C), as XUD8 (staged) already has.
