# Chain index: research/14-expert-measurement-gaps

Written by `python3 kit/f7.py chain index --write`; do not edit by hand. It maps this folder's research onto the chain of thought (`chain/`): for each file its sections and the chain lines that cite them. "not cited yet" marks a section no line cites, itself, above it or inside it: what is left to check and fold in (a fact may still be in the chain through another section or file). Look a line up with `python3 kit/f7.py chain show ID`; read a cited section with `chain read ID`; list a file's lines with `chain sources FILE [SECTION]`.

- Files: 6; cited by the chain: 3; not cited: 3.
- Sections: 31; in the chain: 23; not cited yet: 8.
- The same list for a program, `CHAIN-QUEUE.json` (`python3 kit/f7.py chain queue research/14-expert-measurement-gaps`): 3 ready to fold in, 3 need a label first, 0 staged in `chain-inbox/` (read, waiting to be folded in), 2 hold nothing to fold in.
- Labels: [F7] this phone's own logs, [F7-other] another person's Fold 7 (saying whose), [8E] another Snapdragon 8 Elite device (not a Fold 7), [other] other hardware, [doc] source or documentation, [vendor], [report], [inferred], [lead].

## Files no chain line cites

- `staged-2026-12-05/README.md`: 5 Dec: expert pass on the measurement gaps
- `staged-2026-12-05/logic-and-conclusions.md`: Logic and conclusions: expert pass on the measurement gaps (5 Dec)
- `staged-2026-12-05/open.md`: Open items: expert pass on the measurement gaps (5 Dec)

## Files

### README.md

- **Title:** Report 14: the measurement gaps at expert depth (error bars, the CPU side of the heat budget, measuring on the phone)
- **Labels used:** [F7] [other] [doc] [vendor] [inferred] [lead]
- **Cited as a whole by:** D5.177, D10.107, D10.108, D10.109, D10.110, D10.111, D10.112, D20.58, D20.59, D20.60, D20.61, D20.62

| Section | Chain lines |
|---|---|
| Bottom line (as the report gave it; see the corrections above) | (the file as a whole) |
| A. Error bars on derived numbers | (the file as a whole) |
| · A1. Framework | (the file as a whole) |
| · A2. Autocorrelated windows | (the file as a whole) |
| · A3. Quantised metrics | (the file as a whole) |
| · A4. GPU DVFS models | (the file as a whole) |
| · A5. Small-n designs | (the file as a whole) |
| · A6. How others report sustained performance | (the file as a whole) |
| B. The CPU side of the heat budget | (the file as a whole) |
| · B1. Per-core power | (the file as a whole) |
| · B2. Who sets the clocks | (the file as a whole) |
| · B3. Host CPU time | (the file as a whole) |
| · B4. CPU share of the heat | (the file as a whole) |
| · B5. Other games | (the file as a whole) |
| C. Measuring on the phone | (the file as a whole) |
| · C1. Perfetto, December 2026 | (the file as a whole) |
| · C2. Direct power without root | (the file as a whole) |
| · C3. Temperature truth | (the file as a whole) |
| · C4. Frame timing | (the file as a whole) |
| · C5. Protocol for the next runs | (the file as a whole) |
| Caveats (the report's own) | (the file as a whole) |
| Sources (as the report listed them) | (the file as a whole) |

### staged-2026-12-05/README.md

- **Title:** 5 Dec: expert pass on the measurement gaps
- **Labels used:** none
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| Files | **not cited yet** |
| Where this overrules the report | **not cited yet** |
| Checks | **not cited yet** |
| Folded into the chain | **not cited yet** |

### staged-2026-12-05/data.md

- **Title:** Data: expert pass on the measurement gaps (5 Dec)
- **Labels used:** [F7] [8E] [other] [doc] [vendor] [lead]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| The phone's figures (XD1–XD15) | D5.495 |
| Outside sources (XD16–XD31) | **not cited yet** |

### staged-2026-12-05/derived.tsv

- **Title:** Table (tab-separated), 32 lines; first: scene	quantity	n_windows	point	ci95_lo	ci95_hi	block_len	acf_lag1
- **Labels used:** none
- **Cited as a whole by:** D5.495

### staged-2026-12-05/logic-and-conclusions.md

- **Title:** Logic and conclusions: expert pass on the measurement gaps (5 Dec)
- **Labels used:** [inferred] [lead]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| Logic | **not cited yet** |
| Conclusions | **not cited yet** |
| What this changes, when folded in | **not cited yet** |

### staged-2026-12-05/open.md

- **Title:** Open items: expert pass on the measurement gaps (5 Dec)
- **Labels used:** none
- **Cited as a whole by:** no line
