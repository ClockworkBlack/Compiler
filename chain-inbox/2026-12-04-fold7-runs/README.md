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

## Staged twice (checked 4 Dec)

The queue staged this folder's own tables a second time, in the slice form, as the QA lines of [chain-inbox-2026-12-04-fold7-runs-link5.md](../2026-12-04-queue/chain-inbox-2026-12-04-fold7-runs-link5.md). So 41 of the 43 RD lines stand in the inbox under two IDs. **Fold in one of each pair**: the RD line's text (corrected 4–5 Dec) under the QA line's check and chain lines, with this folder's files as its origin, and take both IDs out together. RD27 and RD43 have no QA line.

| Line | Staged again as |
|---|---|
| RD1 to RD26 | the QA line of the same number (QAD1 to QAD26) |
| RD28, RD29, RD30, RD31, RD32, RD33, RD34, RD35 | QAD27, QAD28, QAD29, QAD30, QAD31, QAD32, QAD33, QAD34 |
| RD36 and RD37 | QAD35 |
| RD38, RD39, RD40 | QAD36, QAD37, QAD38 |
| RD41 and RD42 | QAD39 |

Where the two texts gave different figures, both were set on 4 Dec to what [timeline.tsv](timeline.tsv) holds (recomputed by script from its 976 rows; the stored logs rebuild it with `make_timeline.py`):

| Lines | Was | The timeline holds |
|---|---|---|
| RD8, QAD8 | RD8: the top clocks "at 0.73 and under"; QAD8: the top clocks at headroom 0.55–0.73, the 2,400 to 2,745 MHz pairs at 0.76–0.80 | Of 500 status-0 lines, the top pair 3,532 / 4,473 MHz on 234, at headroom 0.55–0.77; a lower pair on 32 lines under 0.73; the 2,400 to 2,745 pairs at 0.68–0.80; 1,996 / 1,958 on 25 lines at 0.73–0.80, in run E's house minutes only. The clean staircase is the title screen's (3 Dec): top clocks at 0.71–0.74, 2,400 / 2,438 at 0.77–0.80 |
| RD9 | 832 MHz "on 12 of those 147 lines (03:15–03:24)" | 147 is every status-0 line of run E at headroom 0.76–0.80 (900 MHz on 93, 967 on 21, 832 on 12, the rest 1,050–1,200); 03:15–03:24 alone is 120 lines (900 on 89, 967 on 19, 832 on 12), as QAD9 says |
| QAD20 | Status 3 at headroom 0.95–1.03, GPU cap 525–967 MHz, CPU caps up to 2,745 / 2,841 | 331 lines at headroom 0.94–1.03; GPU cap 525–1,100 MHz (607–734 on 287); CPU caps up to 2,918 / 3,283, as RD20 says |
| RD31 | Headroom 0.75–0.80, GPU cap "1,200 then 900–967", GPU 21–27 ms, host CPU 24–33 ms | 162 house lines from 03:11: headroom 0.73–0.80; GPU cap 1,200 then 832–967; medians 27.0 ms of GPU and 26.1 ms of replay-thread CPU (ranges 21–29 and 23–37); 28.8 fps median, 29.7 from 03:16 |
| RD32, QAD31 | RD32: status 2 at headroom 0.85–0.94; status 0 at 0.69–0.74 with "every clock at its top", GPU 48.5 ms; QAD31: the top CPU clocks "on 60 of 72 lines" | Status 2 on 89 lines, headroom 0.83–0.94; the last status-0 stretch is 78 lines (03:34:33 to 03:41:01), headroom 0.68–0.74, GPU cap 1,200 MHz on 76 and the top CPU pair on 64; 11.95 fps, 48.6 ms of GPU and 42.9 ms of replay-thread CPU median a frame |
| QAD26 (its Belongs to cell) | The cool-down was "far faster than D5.34's model" | Not faster: the skin's excess over the 20.6 °C room fell 28 % in 3.0 min (42.0 to 36.0 °C); the model for the open phone, half in 4 min, gives 40 % |

Run A's status times (RD19), its house and porch medians (RD21, RD22) and the 120-line count of QAD9 were recomputed too and stand as written.

At fold-in the chain's Source cells cannot point into this folder, which is emptied as its lines go in: move `timeline.tsv`, `readings.tsv`, `charging-events.tsv` and `make_timeline.py` beside the logs in `research/12-fold7-heat-fix/` first, or cite the stored logs.

## Labels

[F7] measured on the owner's Fold 7. [F7-other] measured on another Galaxy Z Fold 7, naming whose. [vendor] the maker's own material. [inferred] reasoning from other data, named in the line. A dash marks missing data.

## The evening in five lines

1. The phone's heat table: light 40, moderate 42, severe 45, critical 47 °C skin (RD1); Samsung trims the caps inside thermal status 0, and the scene's load moves them too (RL1).
2. Bare phone from a 0.70 start: thermal status 3 three minutes after the save loaded, held for 27 minutes; Link's house 22 fps at a 30 cap (RD19–RD21).
3. With the cooler: Link's house 29–30 fps at status 0 (RD31).
4. The village view runs 12 fps even at status 0 with every cap at its top. The GPU needs 48.5 ms a frame, but the host's frame is 84 ms: the replay thread works 43 ms and waits 41 ms for the encoder thread, which runs 61 ms. It needs less work, on the host first, not more cooling (RD32, RL5, RL11).
5. A rested phone sits near headroom 0.47; memory runs short in every session; a restart does not empty the swap (RD15, RL7).
