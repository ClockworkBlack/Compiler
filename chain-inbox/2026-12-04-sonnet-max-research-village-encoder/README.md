# Sonnet max research: what limits Ocarina's village on the Fold 7, staged for the chain

Track: **sonnet max research**, a separate analysis pass over the Fold 7 runs of 3–4 December, kept in its own folder so its lines can be told apart from [2026-12-04-fold7-runs](../2026-12-04-fold7-runs/README.md), which holds the raw readings and which this folder reads. Staged for the chain (see [../README.md](../README.md)); nothing here is in `chain/` or `STATE.md` yet.

IDs use an S prefix (SD data, SL logic, SC conclusions, SO open items) so they cannot collide with the chain's or the other staged folders'.

**How it was made.** [village_analysis.py](village_analysis.py) reads the three stored logs (warm-up, run A, run E) and prints every number below; run it with `python3 -I chain-inbox/2026-12-04-sonnet-max-research-village-encoder/village_analysis.py`. All numbers were recomputed from the logs by that script, so each line is **checked at its source**, except where it says otherwise. Tables 7–9 and the limiter table were added on 4 Dec, in the comparison with the chain. "A window" is one five-second pace line. "The house" is Link's house at a 30 cap (windows with 900–1,199 draws); "the village" is the porch view at a 20 cap (2,900–3,599 draws). Run A was a bare phone that went to thermal status 3; run E had the cooler and stayed at status 0–2.

**What is new against the staged folder.** The raw readings (RD lines) say the village ran 12 fps at status 0 with every cap at its top (RL5, RC3). These lines say *what* held it there: the encoder thread, not the GPU and not the heat; and they turn the GPU side into a number that changes far less than the clock (4–8 % across the steps, SD2). Compared with chain L11.3 and D10.51 on 4 Dec: [Compared with the chain](#compared-with-the-chain-4-dec), below.

## Data

| ID | Data | Label | Source | Belongs to |
|---|---|---|---|---|

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|
| SL4 | The village is not set by the CPU ceilings the way the house is: a 1.8–2.3 times higher ceiling left its encoder, replay thread and per-pass cost unchanged (+5 %, +5 %, +8 %), while a 20 % higher ceiling cut the house's by about a fifth. What the encoder thread actually ran at is unread: the log has one clock reading in five seconds and the cpu6–7 reading in run E was 1,017 MHz | SD6, SD7 | link 5; link 10 |

## Conclusions

| ID | From | Conclusion | Status |
|---|---|---|---|
| SC4 | SL4 | Do not size a village fix from CPU clocks (the CPU-side "needs 2.75–3.15 GHz for 30" reading, cpu-heat-24 in report 13's measurement-gaps notes, assumes the encoder thread scales with its clock); read the thread's own clock first (SO2) | Proposed |

## Open items

What we expect is said before the run, so a result can surprise us.

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|

## Compared with the chain (4 Dec)

The audit flags SD2 as touching L11.3 and SD8 as touching D10.51. Both were compared line by line, with tables 7–9 added to the script and Samsung's limiter table read again at its source. Nothing in `chain/` is changed here; this is what the fold-in should do.

### L11.3 (SD2, SL2)

L11.3 scaled 2 Dec's GPU times by clock to 1,200 MHz: light views (540–990 draws) 13–17 ms, dense views (2,900–3,160 draws) 38–45 ms, so 30 fps in light views and only 20 in dense ones on a cool phone; it said the scaling was unchecked (O9.2).

| L11.3's part | Verdict | Evidence |
|---|---|---|
| GPU time follows the clock | **Close, not exact.** At an unchanged draw count the cycles a frame rise 4–8 % from a run's lowest step to its highest, so GPU time falls about as the 0.75–0.9 power of the clock. Scaling up by the clock alone understates the time at 1,200 MHz | SD2; table 7 |
| Dense views 38–45 ms at 1,200 MHz | **Missed by 8 %.** Run E's village, at 3,083 draws (inside 2 Dec's dense range), took 48.6 ms at 1,200 MHz (n=170, status 0–2) | SD2; table 7 |
| Light views 13–17 ms | **Not checked like for like.** The house (1,021–1,055 draws) sits above 2 Dec's light range; it took 21.1 ms at 1,200 MHz (run E, n=23) | table 7 |
| 30 fps in light views, 20 in dense ones, on a cool phone | **Holds for the GPU, fails for the frame.** The GPU alone allows 20.6 fps in the village and 47 in the house, but the village ran 12 fps and the house 28.8 (34.7 ms) under its 30 cap at status 0, each set by the replay and encoder threads | SD1, SL1, SL2 |

The 2 Dec log behind D11.5 is not in the repository, so its 13–17 and 38–45 ms cannot be recomputed here; the comparison takes them as the manifest gives them. The staged "L11.3 **Confirmed**" and RL5's "the scaling by clock holds" in [2026-12-04-fold7-runs](../2026-12-04-fold7-runs/logic-and-conclusions.md) were corrected to this on 4 Dec.

For the fold-in: SD2 as a new data line in link 11; L11.3 stays as the record of the prediction, marked "Answered by" it, with the verdicts above; then redo C11.6 (its "fits 30 fps in light views and 20 in dense ones"), and the restatements in C5.4, C7.1 and O9.2's "We expect".

### D10.51 (SD8, SD10)

| Question | Answer | Evidence |
|---|---|---|
| Does SD8 conflict with D10.51? | **No.** SD8 reads the ceilings against skin headroom; D10.51 is the table they come from. Every pair in SD8's bins is a row of it | SD8, SD10; tables 8 and 9 |
| Does D10.51 still hold? | **Yes, and wider.** Its seven logged pairs become seventeen, the table's top 17 rows, none off the table, the uneven 2,745 / 2,649 included | SD10; table 8 |
| What stays open | The Fold 7's own board tree (O10.9); the bottom six rows, never seen; who writes the limiter (D5.49, L5.26) | – |
| What was wrong in SD8 | Its run A pair 2,572 / 2,544 was a per-column median, no logged pair and no row; corrected to the real pairs | table 9 |

For the fold-in: SD10 as a new data line in link 10 beside D10.51 (D10.51 marked "Extended by" it), and the "seven pairs" restated in D5.49, `research/13-fold7-firmware-and-android/02-android-architecture.md` and `07-verification-ledger.md`. SD8 itself belongs with RL1 and SL5 in link 5: within one headroom bin the pair spans 11–14 rows, so headroom alone does not pick the row (L5.26 already found three pairs at one headroom and put the caps down to temperature with some load, not the status; SD8 widens that to 8–12 pairs a bin, which fits it).

## Not shown

- Nothing here was run on the phone beyond the three stored logs. The 17.0–18.6 fps is arithmetic on SD4 (recording minus 75 % or 90 % of the `passes` time), assuming the encoder drain shrinks by the same amount and nothing else changes.
- The `passes` item counts begin, end and clear calls, so about half as many render passes as calls (report 12, evidence W5).
- "Under its cap" matters: SD1 holds only where the game is not held by its own frame cap.
- The cycles-a-frame idea is ordinary clock scaling. What is new is the numbers for this phone and game, and the order of levers they give.
