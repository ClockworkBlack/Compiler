# Chain index: research/14-expert-measurement-gaps

Written by `python3 kit/f7.py chain index --write`; do not edit by hand. It maps this folder's research onto the chain of thought (`chain/`): for each file its sections and the chain lines that cite them. "not cited yet" marks a section no line cites, itself, above it or inside it: what is left to check and fold in (a fact may still be in the chain through another section or file). Look a line up with `python3 kit/f7.py chain show ID`; read a cited section with `chain read ID`; list a file's lines with `chain sources FILE [SECTION]`.

- Files: 6; cited by the chain: 3; not cited: 3.
- Sections: 31; in the chain: 7; not cited yet: 24.
- The same list for a program, `CHAIN-QUEUE.json` (`python3 kit/f7.py chain queue research/14-expert-measurement-gaps`): 8 ready to fold in, 12 need a label first, 4 hold nothing to fold in.
- Labels: [F7] this phone's own logs, [8E] another Snapdragon 8 Elite device, [other] other hardware, [doc] source or documentation, [vendor], [report], [inferred], [lead].

## Files no chain line cites

- `staged-2026-12-05/README.md`: 5 Dec: expert pass on the measurement gaps
- `staged-2026-12-05/logic-and-conclusions.md`: Logic and conclusions: expert pass on the measurement gaps (5 Dec)
- `staged-2026-12-05/open.md`: Open items: expert pass on the measurement gaps (5 Dec)

## Files

### README.md

- **Title:** Report 14: the measurement gaps at expert depth (error bars, the CPU side of the heat budget, measuring on the phone)
- **Labels used:** [F7] [other] [doc] [vendor] [inferred] [lead]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| Bottom line (as the report gave it; see the corrections above) | **not cited yet** |
| A. Error bars on derived numbers | **not cited yet** |
| · A1. Framework | **not cited yet** |
| · A2. Autocorrelated windows | **not cited yet** |
| · A3. Quantised metrics | **not cited yet** |
| · A4. GPU DVFS models | **not cited yet** |
| · A5. Small-n designs | **not cited yet** |
| · A6. How others report sustained performance | **not cited yet** |
| B. The CPU side of the heat budget | (inside it) |
| · B1. Per-core power | D5.84 |
| · B2. Who sets the clocks | D10.64 |
| · B3. Host CPU time | **not cited yet** |
| · B4. CPU share of the heat | **not cited yet** |
| · B5. Other games | **not cited yet** |
| C. Measuring on the phone | (inside it) |
| · C1. Perfetto, December 2026 | D10.66 |
| · C2. Direct power without root | **not cited yet** |
| · C3. Temperature truth | **not cited yet** |
| · C4. Frame timing | **not cited yet** |
| · C5. Protocol for the next runs | **not cited yet** |
| Caveats (the report's own) | **not cited yet** |
| Sources (as the report listed them) | **not cited yet** |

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
| The phone's figures (XD1–XD15) | D5.81, D5.82, D5.83, D7.40, D7.41, D7.42, D10.61, D10.62, D11.53 |
| Outside sources (XD16–XD31) | D5.84, D5.85, D5.86, D7.44, D10.63, D10.64, D10.65, D10.66, D10.67 |

### staged-2026-12-05/derived.tsv

- **Title:** Table (tab-separated), 32 lines; first: scene	quantity	n_windows	point	ci95_lo	ci95_hi	block_len	acf_lag1
- **Labels used:** none
- **Cited as a whole by:** D5.81, D5.82, D7.40, D7.42, D11.53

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
