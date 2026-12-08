# The Fold 7 runs of 3–4 December 2026: the tables

The measurements of one evening on the owner's phone [F7]: the phone's own heat table, a finished warm-up, the charging and rest readings, run A (bare phone) and run E (with the Black Shark Magnetic Cooler 6 Pro). Every line drawn from these files is in [link 20 of the chain](../../../chain/20-cool-start-runs.md); read that first. The logs, the thermal dumps and the owner's run notes are in [logs/](../logs/) (signer ID and game file path removed). Times are the phone's local clock.

| File | What |
|---|---|
| [timeline.tsv](timeline.tsv) | One row a five-second pace line of the three logs (title-screen warm-up of 3 Dec, run A, run E): thermal, headroom, fps, draws, GPU and host CPU ms, GPU and CPU caps, the clock floor, the cap |
| [readings.tsv](readings.tsv) | RR1–RR8: the hand readings (heat check, `dumpsys thermalservice`) with room temperature |
| [charging-events.tsv](charging-events.tsv) | The battery events of the charge and rest between run A and run E |
| [make_timeline.py](make_timeline.py) | Rebuilds `timeline.tsv` from the stored logs: `python3 research/12-fold7-heat-fix/runs-2026-12-04/make_timeline.py` (byte for byte, checked 8 Dec) |

The intervals on these windows (stationary bootstrap) come from [derive.py](../../14-expert-measurement-gaps/derive.py) and are in [derived.tsv](../../14-expert-measurement-gaps/derived.tsv).

## The evening in five lines

1. The phone's heat table is the Galaxy S25 Ultra's: severe at 45 °C skin; Samsung starts cutting clocks near 38 °C, inside thermal status 0.
2. Bare phone from a 0.70 start: thermal status 3 three minutes after the save loaded, held for 27 minutes; Link's house 22 fps at a 30 cap.
3. With the cooler: Link's house 29–30 fps at status 0.
4. The village view runs 12 fps even at status 0 with every clock at its top: 48.6 ms of GPU and an encoder thread on a core about 60 ms a frame. It needs less work a frame, not more cooling.
5. A rested phone sits near headroom 0.47; memory runs short in every session; a restart does not empty the swap.

## Where each staged line went (folded in on 8 Dec 2026)

These tables were first staged in `chain-inbox/` with their own IDs; the staging folders were deleted once every line was in the chain. Each old ID and the chain line that now holds it:

| Staged | Chain |
|---|---|
| RD1–RD7 | D20.1–D20.7 |
| RD8, RD9, RD10 | D20.9, D20.10, D20.13 |
| RD11; RD12 + RD13; RD14; RD15 + RD16; RD17 | D20.14; D20.15; D20.16; D20.17; D20.18 |
| RD18–RD27 | D20.19–D20.28 |
| RD28–RD32 | D20.30–D20.34 |
| RD33; RD34 + RD35; RD36; RD37 | D20.39; D20.40; D20.41; D20.42 |
| RD38; RD39; RD40; RD41; RD42; RD43 | D20.47; D20.44; D20.43; D20.45; D20.46; D20.48 |
| RL1–RL5; RL6–RL10 | L20.1–L20.5; L20.12–L20.16 |
| RC1–RC5 | C20.1–C20.5 |
| RO1–RO6; RO7; RO8 | O20.1–O20.6; B20.1–B20.3; O20.7 |
| XD1, XD3, XD4, XD11 (porch, run A); XD2 (porch, run E); XD5 | D20.23; D20.34; D20.22 and D20.33 |
| XD6–XD10 | D20.37, D20.38, D20.35, D20.36, D20.12 |
| XD12; XD13; XD14; XD15 | D21.1; D20.41; D20.29; D20.11 |
| XD16–XD25 | D21.4, D21.5, D21.7, D21.8, D21.9, D21.10, D21.11, D21.12, D21.13, D21.14 |
| XD26 + XD27; XD28; XD29; XD30; XD31 | D21.15; D21.17; D21.2; D21.3; D21.6 |
| XL1 + XL3; XL2; XL4; XL5–XL9 | L20.5; L20.6; L20.7 and L21.10; L20.8–L20.11, L20.17 |
| XL10–XL13; XL14; XL15; XL16; XL17; XL18 | L21.1–L21.4; L20.4; L21.5; L20.18; L21.6; L21.7 |
| XC1; XC2; XC3; XC4; XC5; XC6 | C20.6; C20.3; C21.1; C21.2; C21.3; C20.2 |
| XO1; XO2; XO3–XO7; XO8; XO9; XO10 | O21.1; O20.9; O21.2–O21.6; O20.8; O21.7; O21.8 |
| MD1; MD2; MD3 | D22.1; D22.2; D22.3 and B22.1 |
| MD4; MD5; MD6; MD7; MD8 | D20.49 and D20.50; D20.51; D20.52; D20.53; D20.8 |
| MD9; MD10; MD11; MD12; MD13 | M21.4; D21.18; D21.19; D21.20; M21.5 |
| MO1; MO2; MO3; MO4 | O22.1; O22.2; O20.10; O21.9 |

Corrected on the way in, at the sources (8 Dec): RD1's "headroom = (skin − 15) / 30" became a fit to the thresholds, not a stated formula (O21.7); MD8's date is the pool's first reading, 4 Dec, not 3 Dec; MD11's 13 edits are 12 to reports and one to the kit; MD1's two guesses at why Steam did not answer are not in the source and were left out; MD4's "almost certainly" for adb became the source's "expected, untried"; MD5's "more than half" is the guest block, 18,271 maps, 58 % of the real maps. RL5's "confirms" became α 0.86 (XL1, XL3).
