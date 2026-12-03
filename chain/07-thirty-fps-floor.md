# Link 7: holding 30 fps

**Question.** Can Ocarina and GTA V hold at least 30 fps as a floor through a 20–30 minute session, and how would we prove it?

**Rests on:** C1.1, C3.1, C5.1, C5.4, C6.2. **Leads to:** [link 9](09-next-data.md).

**Read in full:** [fps/README.md](../research/fps/README.md), then FPS 02 → 03 → 04 → 05 → 06 → 07, then [FPS 01, the action plan](../research/fps/01-action-plan.md), which draws on the others. Every claim with its check is in the [ledger](../research/fps/08-claims-ledger.md) (192 claims: 97 confirmed, 93 corrected, 1 refuted, 1 not confirmed).

## Data

| ID | Fact | Label | Source |
|---|---|---|---|
| D7.1 | Ocarina shows 60, 30 or 20 fps and nothing between: its frame step takes whole vsyncs of 1/60 s | [doc] | FPS 03 |
| D7.2 | On a fan-cooled handheld with the same chip, stock settings ran 30 at a light Kokiri spot and in the Deku Tree, and 20–22 in Kokiri village, Hyrule Field and Castle Town | [8E] | FPS 03 |
| D7.3 | The distance settings cut the GPU work by a third at one measured spot | [8E] | FPS 03 |
| D7.4 | A bare Galaxy S25 Edge held 30 for 15 minutes only at half render scale, on one build of a sibling runner | [8E] | FPS 03 |
| D7.5 | On the one profiled device (a fan-cooled Snapdragon 8 Gen 2 handheld) GTA V's main thread set the pace, not the GPU | [other] | FPS 04 |
| D7.6 | The only measured cap comparison, one user's runs on a Dimensity 9500 phone, found a 30 cap steadier than 40 and steadier than uncapped | [other] | FPS 04 |
| D7.7 | On one phone turning ntsync off cost 62% | [other] | FPS 04; corrections log |
| D7.8 | The game's VSync Half is half of whatever rate its presentation path runs at: 31.3 fps on the one measured device | [other] | FPS 04, 05 |
| D7.9 | The kit's old pass rule would pass a 30-cap run with 49% of its frames at 50 ms | [inferred] (worked from the code) | FPS 07, section 3 |
| D7.10 | Frame generation adds displayed frames and costs rendered ones; SurfaceFlinger, the kit and GameNative's counter count the generated frames | [doc] | FPS 05 |
| D7.11 | On a 12 GB handheld the game was killed for memory 15.5–20.5 minutes in, in 6 of 7 runs | [other] | FPS 06 |
| D7.12 | A Samsung service held a sideloaded app's clock ceilings at about 60% from about 14 s after launch on a Galaxy tablet, whatever the temperature. On the owner's phone, with Banana Native, the GPU cap followed heat | [other], [F7] | FPS 02, section 3 |
| D7.13 | GTA V has not been measured on a Fold 7 at all | — | FPS README, point 1 |

## Logic

| ID | From | Therefore |
|---|---|---|
| L7.1 | D7.1, D7.2, L5.2 | Ocarina's real choices are 30 or 20. Light scenes can hold 30; open areas run about 20 even when cooled, so cap 20 before open areas rather than bounce between the two |
| L7.2 | D5.8 | A GPU-bound scene holds a 30 cap once hot only if a cool phone runs it at about 58 fps uncapped (30 divided by the median 52%). A break-even estimate, untested |
| L7.3 | D7.5, D7.6 | GTA V is limited by its main thread under translation, and the one comparison favours 30: cap 30 from the first minute; 40 is only an experiment |
| L7.4 | D7.8 | Do not cap with the game's VSync; turn it off and use GameNative's FPS limiter |
| L7.5 | D7.7 | Leave ntsync, Multiblock and TSO at their defaults |
| L7.6 | D7.9 | A median cannot prove a floor. It needs a per-minute count of late frames, with void runs kept apart from failed ones |
| L7.7 | D7.10, L3.3 | Keep frame generation off while proving a floor |
| L7.8 | D7.11, D5.12 | Memory can end a session before heat does: restart the phone before a session |
| L7.9 | D7.12, D5.16 | Samsung may also hold clocks down on a cool phone; read the clock ceilings in the first two minutes of a cool start |
| L7.10 | D7.13, C5.1 | Nothing here is proven on this phone; measuring from a cool start comes before any tuning |

## Conclusions

| ID | Conclusion | Status |
|---|---|---|
| C7.1 | Ocarina: only 60, 30 and 20 are real caps; 30 in light scenes, 20 before open areas (airflow or a cooler for 30 minutes outdoors) | A standing decision; unproven on the phone |
| C7.2 | A 30 fps floor everywhere, all session, on a bare Fold 7 is not supported by any evidence | Holds |
| C7.3 | GTA V Legacy: cap 30 with GameNative's FPS limiter, the game's VSync off, Automatic FPS reduction off; ntsync, Multiblock and TSO on | A standing decision; unmeasured (the game does not start yet, C8.3) |
| C7.4 | NFL Street: target 60 | Unproven; nothing run |
| C7.5 | Frame generation off while proving a floor | Holds |
| C7.6 | The proof: `f7 bench` gives a late-frame verdict per minute (strict, practical, fail or void) | Built (2 Dec). The remaining kit gaps are O9.6 |

## Changed by later links

Nothing yet.
