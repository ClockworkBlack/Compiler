# Fold 7 runs of 3–4 December 2026, staged for the chain

The measurements of one evening on the owner's phone: the phone's own heat table, a finished warm-up, the charging and rest readings, run A (bare phone) and run E (with the Black Shark Magnetic Cooler 6 Pro). Written in the chain's format so a session on the chain's branch can fold them in line by line.

## Why a staging folder

The chain (`chain/`) lives on branch `ccr-6bbf6e39-nm2dsy`; this session works on `ccr-8e486208-ohvg1t`. The IDs here use an R prefix (RD data, RL logic, RC conclusions, RO open items) so they cannot collide with the chain's own. When they are folded in, each RD line becomes a D line of the link named in [logic-and-conclusions.md](logic-and-conclusions.md) ("What this changes"), with a new ID of that link; never renumber an existing chain ID.

## Files

| File | What | For |
|---|---|---|
| [data.md](data.md) | RD1–RD43: every measured fact with its label and source | reading and merging |
| [logic-and-conclusions.md](logic-and-conclusions.md) | RL1–RL11, RC1–RC5, and the table of chain lines each one answers, corrects or confirms | merging |
| [open.md](open.md) | RO1–RO9: the next runs, each with what we expect before it runs | planning |
| [timeline.tsv](timeline.tsv) | One row a five-second pace line of the three logs (976 rows): thermal, headroom, fps, draws; GPU ms and the span to GPU end; the host's cost a frame (the replay's recording, its own CPU, its waits for the encoder and the GPU, the encoder thread's time on a core, render passes); GPU and CPU caps, floor. The columns are listed in [make_timeline.py](make_timeline.py) | analysis by script or by eye |
| [readings.tsv](readings.tsv) | RR1–RR8: the hand readings (heat check, `dumpsys thermalservice`) with room temperature | analysis |
| [charging-events.tsv](charging-events.tsv) | The battery events of the 02:39–02:57 charge and rest | analysis |
| [make_timeline.py](make_timeline.py) | Rebuilds `timeline.tsv` from the stored logs | checking |

The logs, the thermal dumps and the owner's notes are in [research/12-fold7-heat-fix/logs/](../../research/12-fold7-heat-fix/logs/) (signer ID and game file path removed).

## Labels

[F7] measured on the owner's Fold 7. [vendor] the maker's own material. [inferred] reasoning from other data, named in the line. A dash marks missing data.

## The evening in five lines

1. The phone's heat table is the Galaxy S25 Ultra's: severe at 45 °C skin, and Samsung starts cutting clocks near 38 °C, inside thermal status 0 (RD1, RL1).
2. Bare phone from a 0.70 start: thermal status 3 three minutes after the save loaded, held for 27 minutes; Link's house 22 fps at a 30 cap (RD19–RD21).
3. With the cooler: Link's house 29–30 fps at status 0 (RD31).
4. The village view runs 12 fps even at status 0 with every clock at its top. The GPU needs 48.5 ms a frame, but the host's frame is 84 ms: the replay thread works 43 ms and waits 41 ms for the encoder thread, which runs 61 ms. It needs less work, on the host first, not more cooling (RD32, RL5, RL11).
5. A rested phone sits near headroom 0.47; memory runs short in every session; a restart does not empty the swap (RD15, RL7).
