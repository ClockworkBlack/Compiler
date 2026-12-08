# Fold 7 runs of 3–4 December 2026, staged for the chain

The measurements of one evening on the owner's phone: the phone's own heat table, a finished warm-up, the charging and rest readings, run A (bare phone) and run E (with the Black Shark Magnetic Cooler 6 Pro). Written in the chain's format so a session on the chain's branch can fold them in line by line.

## Where these lines went

Staged in `chain-inbox/` on 4 December with an R prefix (RD data, RL logic, RC conclusions, RO open items). On this repository's main line the staged folder [chain-inbox/2026-12-04-fold7-runs](../../../chain-inbox/2026-12-04-fold7-runs/README.md) stays, with each folded line's chain ID in [FOLDED.tsv](../../../chain-inbox/FOLDED.tsv). This copy keeps every line in full as the long form the chain cites; it came from the line of work merged on 8 December 2026, which folded the same lines on its own ([the merge's record](../../../audit/2026-12-08-merge/files-and-kit.md)). `timeline.tsv`, `make_timeline.py` and `readings.tsv` are the main line's newer versions (more cost columns; RR7's cached block corrected), and RD43 carries the main line's correction of 5 Dec.

## Files

| File | What | For |
|---|---|---|
| [data.md](data.md) | RD1–RD43: every measured fact with its label and source | reading and merging |
| [logic-and-conclusions.md](logic-and-conclusions.md) | RL1–RL10, RC1–RC5, and the table of chain lines each one answers, corrects or confirms | merging |
| [open.md](open.md) | RO1–RO8: the next runs, each with what we expect before it runs | planning |
| [timeline.tsv](timeline.tsv) | One row a five-second pace line of the three logs (976 rows): thermal, headroom, fps, draws, GPU and host CPU ms, GPU and CPU caps, floor | analysis by script or by eye |
| [readings.tsv](readings.tsv) | RR1–RR8: the hand readings (heat check, `dumpsys thermalservice`) with room temperature | analysis |
| [charging-events.tsv](charging-events.tsv) | The battery events of the 02:39–02:57 charge and rest | analysis |
| [make_timeline.py](make_timeline.py) | Rebuilds `timeline.tsv` from the stored logs | checking |

The logs, the thermal dumps and the owner's notes are in [research/12-fold7-heat-fix/logs/](../logs/) (signer ID and game file path removed).

## Labels

[F7] measured on the owner's Fold 7. [vendor] the maker's own material. [inferred] reasoning from other data, named in the line. A dash marks missing data.

## The evening in five lines

1. The phone's heat table is the Galaxy S25 Ultra's: severe at 45 °C skin, and Samsung starts cutting clocks near 38 °C, inside thermal status 0 (RD1, RL1).
2. Bare phone from a 0.70 start: thermal status 3 three minutes after the save loaded, held for 27 minutes; Link's house 22 fps at a 30 cap (RD19–RD21).
3. With the cooler: Link's house 29–30 fps at status 0 (RD31).
4. The village view runs 12 fps even at status 0 with every clock at its top: 48.5 ms of GPU and 43 ms of host CPU a frame. It needs less work, not more cooling (RD32, RL5).
5. A rested phone sits near headroom 0.47; memory runs short in every session; a restart does not empty the swap (RD15, RL7).
