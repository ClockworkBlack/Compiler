# Chain index: chain-inbox/2026-12-04-gemini-research

Written by `python3 kit/f7.py chain index --write`; do not edit by hand. It maps this folder's research onto the chain of thought (`chain/`): for each file its sections and the chain lines that cite them. "not cited yet" marks a section no line cites, itself, above it or inside it: what is left to check and fold in (a fact may still be in the chain through another section or file). Look a line up with `python3 kit/f7.py chain show ID`; read a cited section with `chain read ID`; list a file's lines with `chain sources FILE [SECTION]`.

- Files: 14; cited by the chain: 7; not cited: 7.
- Sections: 55; in the chain: 30; not cited yet: 25.
- The same list for a program, `CHAIN-QUEUE.json` (`python3 kit/f7.py chain queue chain-inbox/2026-12-04-gemini-research`): 0 ready to fold in, 0 need a label first, 0 staged in `chain-inbox/` (read, waiting to be folded in), 25 hold nothing to fold in.
- Labels: [F7] this phone's own logs, [F7-other] another person's Fold 7 (saying whose), [8E] another Snapdragon 8 Elite device (not a Fold 7), [other] other hardware, [doc] source or documentation, [vendor], [report], [inferred], [lead].

## Files no chain line cites

- `README.md`: Gemini research of 4 December 2026, fact-checked and staged for the chain
- `data.md`: Data: what the fact-checkers established from the two Gemini reports
- `logic-and-conclusions.md`: Logic, conclusions and what they change
- `open.md`: Open items from the Gemini fact-check
- `rejected.md`: Rejected: what stays out of the chain
- `source/gemini-report-all-topics.txt`: Text, 2116 lines; first: Unrooted Galaxy Z Fold 7 Thermal,
- `source/gemini-report-topics-1-2-chat.md`: Gemini report "S1" (pasted into the chat on 4 Dec 2026), Topics 1 and 2. Verbatim except table formatting.

## Files

### README.md

- **Title:** Gemini research of 4 December 2026, fact-checked and staged for the chain
- **Labels used:** [F7] [8E] [other] [doc] [vendor] [report] [inferred] [lead]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| Topics and counts | **not cited yet** |
| Sites that could not be reached | **not cited yet** |
| Where the checkers disagree | **not cited yet** |
| How to merge into the chain | **not cited yet** |
| Labels | **not cited yet** |
| Files | **not cited yet** |
| The five things that matter most | **not cited yet** |

### data.md

- **Title:** Data: what the fact-checkers established from the two Gemini reports
- **Labels used:** [F7] [8E] [other] [doc] [vendor] [report] [inferred] [lead]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| Topic 1: Samsung's SKIN sensor and Android's headroom | **not cited yet** |
| Topic 2: Samsung's throttling rules | **not cited yet** |
| Topic 3: profiling without root | **not cited yet** |
| Topic 4: measuring power | **not cited yet** |
| Topic 5: thermal mass and the cooler | **not cited yet** |
| Topic 6: zram and memory | **not cited yet** |
| Topic 7: statistics and test design | **not cited yet** |

### logic-and-conclusions.md

- **Title:** Logic, conclusions and what they change
- **Labels used:** none
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| Logic | **not cited yet** |
| Conclusions | **not cited yet** |
| What this changes | **not cited yet** |
| · Chain lines | **not cited yet** |
| · Staged run data (../2026-12-04-fold7-runs) | **not cited yet** |
| · The kit (and the runner it reads) | **not cited yet** |

### open.md

- **Title:** Open items from the Gemini fact-check
- **Labels used:** none
- **Cited as a whole by:** no line

### rejected.md

- **Title:** Rejected: what stays out of the chain
- **Labels used:** none
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| Refuted claims | **not cited yet** |
| Unverifiable claims | **not cited yet** |
| Refuted or unsupported parts of claims corrected into data.md | **not cited yet** |
| Unusable tests | **not cited yet** |
| Held back (a checker's estimate that rests on an unsourced value) | **not cited yet** |

### source/gemini-report-all-topics.txt

- **Title:** Text, 2116 lines; first: Unrooted Galaxy Z Fold 7 Thermal,
- **Labels used:** [F7] [8E] [other] [doc] [inferred]
- **Cited as a whole by:** no line

### source/gemini-report-topics-1-2-chat.md

- **Title:** Gemini report "S1" (pasted into the chat on 4 Dec 2026), Topics 1 and 2. Verbatim except table formatting.
- **Labels used:** [F7] [8E] [doc] [inferred]
- **Cited as a whole by:** no line

### verification/verify-T1.md

- **Title:** Verification T1: Topic 1 (Samsung's SKIN temperature), PDF pages 1-8 and S1 Topic 1
- **Labels used:** [F7] [doc]
- **Cited as a whole by:** D5.120, D5.121, D5.122, D5.464, D10.65, D20.1, D20.2, D20.3, D20.4, D20.5

| Section | Chain lines |
|---|---|
| 1. Claims | (the file as a whole) |
| 2. Tests | (the file as a whole) |
| 3. [new] findings | (the file as a whole) |
| 4. Summary lines | (the file as a whole) |

### verification/verify-T2.md

- **Title:** Fact-check T2: Topic 2 (Samsung's throttling rules)
- **Labels used:** [8E] [doc] [inferred]
- **Cited as a whole by:** D5.123, D5.124, D5.125, D5.126, D5.127, D5.128, D5.129, D5.130, D5.131, D10.65, D10.66, D10.67, D18.64

| Section | Chain lines |
|---|---|
| 1. Claims | (the file as a whole) |
| 2. Tests | (the file as a whole) |
| 3. New findings [new] | (the file as a whole) |
| 4. Summary lines | (the file as a whole) |

### verification/verify-T3.md

- **Title:** Verification T3: Topic 3, profiling GPU and CPU frame time without root (PDF pages 15-21)
- **Labels used:** [F7] [doc] [inferred]
- **Cited as a whole by:** D10.68, D10.69, D10.70, D10.71, D10.72, D11.62, D11.63, D11.64, D11.65, D18.65, D18.66

| Section | Chain lines |
|---|---|
| Intro paragraph (p. 15) | (the file as a whole) |
| A. Findings | (the file as a whole) |
| B. Tests | (the file as a whole) |
| [new] findings | (the file as a whole) |
| Three lines | (the file as a whole) |

### verification/verify-T4.md

- **Title:** Verify T4: Topic 4, measuring whole-phone power without root (PDF pages 21-26)
- **Labels used:** [F7] [8E] [doc] [inferred]
- **Cited as a whole by:** D5.132, D5.133, D5.134, D5.135, D5.136, D7.45, D10.73, D20.7, D20.8, D20.9, D20.10, D20.11, D20.12, D20.13, D20.14

| Section | Chain lines |
|---|---|
| Claims | (the file as a whole) |
| Tests | (the file as a whole) |
| New findings [new] | (the file as a whole) |
| Summary lines | (the file as a whole) |

### verification/verify-T5.md

- **Title:** Verification T5: PDF Topic 5 (pages 26-32) and the PDF introduction's teardown claims (page 1)
- **Labels used:** [F7] [other] [doc] [inferred]
- **Cited as a whole by:** D5.137, D5.138, D5.139, D5.140, D5.141, D5.142, D5.143, D5.144, D5.145, D20.6

| Section | Chain lines |
|---|---|
| Claims | (the file as a whole) |
| Tests (section B, p31-32) | (the file as a whole) |
| [new] findings | (the file as a whole) |
| Three lines | (the file as a whole) |

### verification/verify-T6.md

- **Title:** verify-T6: Topic 6 (zram, RAM Plus, compression cost; PDF pages 32-37) and the page 1 swap paragraph
- **Labels used:** [F7] [other] [doc] [inferred]
- **Cited as a whole by:** D10.74, D10.75, D10.76, D10.77, D10.78, D10.79, D10.80, D10.81, D10.82, D10.83

| Section | Chain lines |
|---|---|
| A. Claims | (the file as a whole) |
| B. Tests | (the file as a whole) |
| C. [new] findings | (the file as a whole) |
| D. Summary lines | (the file as a whole) |

### verification/verify-T7.md

- **Title:** Verification T7: Topic 7 (statistics and experimental design), PDF pages 37-46
- **Labels used:** [F7] [other] [doc] [vendor] [inferred]
- **Cited as a whole by:** D20.15, D20.16, D20.17, D20.18, D20.19, D20.20, D20.21, D20.22, D20.23, D20.24, D20.25

| Section | Chain lines |
|---|---|
| 1. Claims | (the file as a whole) |
| 2. Tests (section B) | (the file as a whole) |
| 3. New findings | (the file as a whole) |
| 4. Three lines | (the file as a whole) |
| 5. Proposed design for our runs (two 30-minute runs a night, one phone, cool-down between) | (the file as a whole) |
