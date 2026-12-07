# research/fps, link 7: watts per frame, the screen's share, the adaptive cap's probe, and the earlier ledgers

> **Slice:** `research-fps-link7-04` · **Prefix:** `TR` · **Sections:** 20 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 2 of 3 data lines (as staged: 14 of 24) (marked `src` or `repo`)

The most useful new fact is the energy a frame may cost: at the chain's 3.5 W budget (D5.9) and a 1.2 W base a frame may spend about 77 mJ at 30 fps and 115 mJ at 20, while D5.10's outdoor-20 estimate needs 120 to 220 mJ, so outdoor play sits past the budget unless the phone is cooled (TRL1). Two sources the earlier Ocarina ledger called missing were found and read: Swap2-Native's README gives the "30 in Kokiri, 17-18 in the heaviest views" figures on a POCO F7 Ultra, and its game note the Castle Town collapse to 0.1-0.5 fps with 5.9 GiB in swap. GameNative's adaptive cap was re-read on master for its upward probe and backoff, which the chain does not hold. Most of the rest was already in the chain or staged: the frame-generation claims (research-fps-link11), the watt budget and kit watts (research-fps-link5-01), the telemetry and the Thor's runs (D1.8, D1.9, D7.13, D7.25). The screen and brightness costs and two outside game tests could be read only in the notes.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| C. Energy per frame (inferred) | [fps/notes/gap-power-budget](../../research/fps/notes/gap-power-budget.md), "C. Energy per frame (inferred)" | TRD1, TRD2, TRL1 | D5.9, D5.10, D7.21 |
| D. Display share (measured and derived) | [fps/notes/gap-power-budget](../../research/fps/notes/gap-power-budget.md), "D. Display share (measured and derived)" | TRD3, TRD4, TRD5, TRD6, TRD7, TRL2 | — |
| E. Battery percentage as a watt meter on the Fold 7 (inferred, 17.1 Wh) | [fps/notes/gap-power-budget](../../research/fps/notes/gap-power-budget.md), "E. Battery percentage as a watt meter on the Fold 7 (inferred, 17.1 Wh)" | nothing new: the 17.1 Wh and "about 2 % per 5 minutes at 4 W" are staged as XUD14 and HD48; the rest of the table is the same arithmetic | D5.9 |
| Levers | [fps/notes/gap-power-budget](../../research/fps/notes/gap-power-budget.md), "Levers" | TRD8, TRD9, TRD10, TRD11 | S7.1, D7.37, S5.2, D7.17 |
| Open questions | [fps/notes/gap-power-budget](../../research/fps/notes/gap-power-budget.md), "Open questions" | TRO1, TRO2, TRO3 (question 1 and 4 are XUO1, staged) | D7.37, O9.8 |
| Adaptive cap ladder (AdaptiveFpsCap.kt, master) | [fps/notes/gtav-gamenative-state](../../research/fps/notes/gtav-gamenative-state.md), "Adaptive cap ladder (AdaptiveFpsCap.kt, master)" | TRD12 | D17.27, D16.32 |
| C. Video titles confirmed through YouTube oEmbed (no readable numbers) | [fps/notes/gtav-measurements](../../research/fps/notes/gtav-measurements.md), "C. Video titles confirmed through YouTube oEmbed (no readable numbers)" | nothing new: video titles only, no figure; the frame-generated 300 and 130 fps are no rendered frames (D7.10) | D7.10 |
| D. Ratios | [fps/notes/gtav-measurements](../../research/fps/notes/gtav-measurements.md), "D. Ratios" | TRD13, TRD14, TRD15, TRD16 | D7.25, D1.9, D1.8 |
| Short verbatim quotes | [fps/notes/ocarina-banana-state](../../research/fps/notes/ocarina-banana-state.md), "Short verbatim quotes" | TRD17, TRD18; the other quotes: nothing new | D3.1, D7.1, D7.33, D7.2, D5.33, L3.15, D18.3, D18.23, D7.23, D6.5, D7.11, D18.2, D7.4, D3.8 |
| Summary: the earlier position on holding 30 fps | [fps/notes/prior-device](../../research/fps/notes/prior-device.md), "Summary: the earlier position on holding 30 fps" | nothing new: a summary of reports 01-11, held in links 1-9; its item 2 is stale (see Corrections) | D1.8, D7.13, C7.3, D7.1, D5.53, D7.14, D10.1 |
| C. Frame rates the earlier research expects to hold | [fps/notes/prior-device](../../research/fps/notes/prior-device.md), "C. Frame rates the earlier research expects to hold" | TRD19 | D1.8, D1.9, D7.25, D3.1, D3.8, D3.14, D3.3, D3.19, C7.3 |
| 1. Position on holding 30 fps, targets and edition choice | [fps/notes/prior-gtav](../../research/fps/notes/prior-gtav.md), section 1 | nothing new: the VSync Half lock, the targets and the streaming fallback are in the chain | D1.9, L1.6, C7.3, D1.20, C1.10 |
| 10. Frame cap strategy | [fps/notes/prior-gtav](../../research/fps/notes/prior-gtav.md), section 10 | TRD20 | D17.27, D16.32, L7.28, C7.3, D7.10 |
| What a new study should check first | [fps/notes/prior-gtav](../../research/fps/notes/prior-gtav.md), "What a new study should check first" | TRD21 | D7.13, D1.8, D7.14 |
| Claims never sourced | [fps/notes/prior-ocarina](../../research/fps/notes/prior-ocarina.md), "Claims never sourced" | TRD22, TRD23; the other items: nothing new (answered by the lines named) | D7.1, D7.33, D18.23, D3.19, D3.3, D3.14, D3.8, D6.4, D18.27 |
| Open questions and planned experiments | [fps/notes/prior-ocarina](../../research/fps/notes/prior-ocarina.md), "Open questions and planned experiments" | nothing new: questions and plans, since answered (the driver D6.4, the frame step D7.33, the refresh D18.27, the GPU clock over adb C11.5) or held as open items | D6.4, D7.33, D18.27, C11.5, D7.30, D7.14 |
| Corrections the final report needs | [fps/notes/verification/cross-android17-platform.verify](../../research/fps/notes/verification/cross-android17-platform.verify.md), "Corrections the final report needs" | TRD24; items 2-4: nothing new | D7.29, D10.4, D10.40 |
| Claims | [fps/notes/verification/cross-framegen-upscaling.verify](../../research/fps/notes/verification/cross-framegen-upscaling.verify.md), "Claims" | nothing new: staged as YAD10-YAD16, YAD18, YAD20, YAD24, YAD25, YAD28, YAD31 (research-fps-link11); claim 18's figures are D7.2's, claim 20's D3.8's | D18.25, D7.2, D7.33, D3.8, D7.10 |
| Could not be opened | [fps/notes/verification/cross-memory-stability.verify](../../research/fps/notes/verification/cross-memory-stability.verify.md), "Could not be opened" | nothing new: a list of pages the check could not open | — |
| Tool notes | [fps/notes/verification/device-fold7-thermal-envelope.verify](../../research/fps/notes/verification/device-fold7-thermal-envelope.verify.md), "Tool notes" | nothing new: method only (which pages failed to load) | — |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| TRD12 | GameNative's adaptive cap on master (AdaptiveFpsCap.kt, raw file read 4 Dec 2026): rungs are the cap, round(3/4) and round(1/2), never under 20, so 45 gives 45, 34, 23, 36 gives 36, 27 and 30 gives 30, 23. It steps up as well as down: after 60 cycles in a row within 1 fps of the cap while the clock tuner reports spare headroom, it probes one rung up and opens all clocks; it watches 15 cycles, and after 3 grace cycles one cycle more than 3 fps under the new cap steps back down and starts a backoff of 300, 600, then 1,200 cycles (`CYCLES_PER_MINUTE` 60: 5, 10, 20 min), during which no probe starts; a clean watch commits the rung. The downward step waits while a tuner holds the clocks back. | [doc] | src | [fps/notes/gtav-gamenative-state](../../research/fps/notes/gtav-gamenative-state.md), "Adaptive cap ladder (AdaptiveFpsCap.kt, master)" | link 17; adds to D17.27 (the downward rule) and D16.32 (patch 0001 keeps this probe) |
| TRD20 | None of the kit's GameNative patches (0001-0006) calls `Surface.setFrameRate`, which report 11's cap-ladder item (section 6, item 4) asked for on the game surface, with the acceptance "no 1% low below the rung minus 10%" over a 30-minute run at 120 Hz (a text search of the six patches finds no call). | [doc] | repo | [fps/notes/prior-gtav](../../research/fps/notes/prior-gtav.md), section 10 | link 16; adds to D16.32 |
| TRD24 | On Android 17's first release (android-17.0.0_r1, One UI 9's base `CP2A.260605.016`) the memory limiter works per process, takes its numbers from a vendor file and is off without it; the documented example for MemTotal of 14,336 MiB or more (the owner's phone reads 15,103) is 8,192 MiB of memory.high plus 4,096 MiB of swap, with a kill 30 s after anonymous memory plus swap passes the sum, 12,288 MiB. The check on a phone is `adb shell am memory-limiter status` ("disabled" or four limits); r1 has no `status version`. What Samsung ships is unknown. | [doc] | report | [fps/notes/verification/cross-android17-platform.verify](../../research/fps/notes/verification/cross-android17-platform.verify.md), "Corrections the final report needs" | link 10; adds to D7.29 (the per-process limit on `CP2A`) |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|
| TRL1 | At the chain's 3.5 W budget and a 1.2 W base a frame may cost about 77 mJ at 30 fps and 115 mJ at 20. D5.10's outdoor estimate at a 20 cap, 3.6-5.6 W, is 120-220 mJ a frame, 4-91 % over that allowance, and outdoors at 30 (about 10 W) is about 290 mJ. Light games on reviewers' Fold 7s cost 20-47 mJ. So outdoor Ocarina needs either a cooler (a larger budget) or about half the GPU work a frame, as XUL3 (staged) and C5.4 say. | TRD1, TRD2, D5.9, D5.10 | link 5 (C5.4) |

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|
| TRO1 | Whether `current_now` on the two-cell Fold 7 covers both cells, and whether `adb shell cmd battery get -f current_now` answers on this firmware | One unplugged session over wireless debugging: compare the kit's mean `power_w` with the battery-percentage drop (1 % is about 0.17 Wh) | phone, adb, 30 min unplugged | Whether the kit's watts can be trusted (D7.37) and TRD1's per-frame figures read on this phone. Expected: within about 10 % of the percentage, as the battery reading is the only one the kit has |
| TRO2 | Watts and skin temperature folded against open at one cap and one scene | Two cool-start runs, one per posture, unplugged, same brightness | phone, adb, two cool sessions | Whether S5.2 (play open) gains budget (TRD9 expects little, as the heat stays in the camera half) |
| TRO3 | What the 60 Hz panel mode saves on the Fold 7 at a 30 fps cap | Two runs at one cap with Motion smoothness Standard and Adaptive, the watts by the battery percentage | phone, adb | Whether a 60 Hz mode is worth its pacing limits (TRD7 gives at most about 0.2 W on an older panel) |

## Corrections found

- [fps/notes/gap-power-budget](../../research/fps/notes/gap-power-budget.md), "Contradictions with the earlier reports" item 6 says the kit's README steers users to USB: the README now steers watt and heat runs to wireless debugging (TRD11); the note is stale there.
- Same note, "Levers" (play unfolded, +1 W) and its 4.5 / 3.5 W posture split: its own verification finds them unsupported (TRD9).
- [fps/notes/prior-device](../../research/fps/notes/prior-device.md), "Summary", item 2: the phone is "now on Android 17 / One UI 9". The owner's phone runs Android 16, One UI 8.0 (`F966U1UES5AYJ3`; D10.1); One UI 9 exists for the model and is not installed.
- [fps/notes/prior-ocarina](../../research/fps/notes/prior-ocarina.md), "Claims never sourced", items 1 and 4: both have a readable source now (Swap2-Native's README and Ocarina note; TRD22, TRD23). Item 15's driver `0x80320040` is not the phone's: it reads `0x80320027` (D6.4).
- [fps/notes/verification/cross-android17-platform.verify](../../research/fps/notes/verification/cross-android17-platform.verify.md), item 3: samdb gives 7 Nov 2026 for UESECZK2, Samsung's own update page 17 Nov (D10.4 holds the latter).
