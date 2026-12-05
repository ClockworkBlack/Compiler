# Chain index: chain-inbox/2026-12-04-gemini-research-2

Written by `python3 kit/f7.py chain index --write`; do not edit by hand. It maps this folder's research onto the chain of thought (`chain/`): for each file its sections and the chain lines that cite them. "not cited yet" marks a section no line cites, itself, above it or inside it: what is left to check and fold in (a fact may still be in the chain through another section or file). Look a line up with `python3 kit/f7.py chain show ID`; read a cited section with `chain read ID`; list a file's lines with `chain sources FILE [SECTION]`.

- Files: 11; cited by the chain: 6; not cited: 5.
- Sections: 82; in the chain: 51; not cited yet: 31.
- The same list for a program, `CHAIN-QUEUE.json` (`python3 kit/f7.py chain queue chain-inbox/2026-12-04-gemini-research-2`): 0 ready to fold in, 0 need a label first, 0 staged in `chain-inbox/` (read, waiting to be folded in), 31 hold nothing to fold in.
- Labels: [F7] this phone's own logs, [F7-other] another person's Fold 7 (saying whose), [8E] another Snapdragon 8 Elite device (not a Fold 7), [other] other hardware, [doc] source or documentation, [vendor], [report], [inferred], [lead].

## Files no chain line cites

- `README.md`: Second Gemini research round (4 December 2026), fact-checked and staged for the chain
- `data.md`: Data: what the five checkers established from the Gemini Deep Research report
- `logic-and-conclusions.md`: Logic, conclusions and what they change
- `open.md`: Open items from the second Gemini fact-check
- `rejected.md`: Rejected: what stays out of the chain

## Files

### README.md

- **Title:** Second Gemini research round (4 December 2026), fact-checked and staged for the chain
- **Labels used:** [F7] [8E] [other] [doc] [vendor] [report] [inferred] [lead]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| Counts | **not cited yet** |
| Where the checkers disagree | **not cited yet** |
| Sites that could not be reached | **not cited yet** |
| Before folding in: privacy | **not cited yet** |
| How to merge into the chain | **not cited yet** |
| Labels | **not cited yet** |
| Files | **not cited yet** |
| The five things that matter most | **not cited yet** |

### data.md

- **Title:** Data: what the five checkers established from the Gemini Deep Research report
- **Labels used:** none
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| Part 1. Samsung's SKIN value and its status | **not cited yet** |
| · What other Samsung phones log | **not cited yet** |
| · What the Fold 7 itself shows | **not cited yet** |
| · Android's status rule, and what it does on this phone | **not cited yet** |
| · Samsung's SIOP policy file | **not cited yet** |
| Part 2. Repeat runs | **not cited yet** |
| · Published sources | **not cited yet** |
| · The statistics, recomputed | **not cited yet** |
| · What our own runs already answer | **not cited yet** |
| Part 3. What the adb shell user can read (Android 16) | **not cited yet** |
| · Perfetto and the GPU clock | **not cited yet** |
| · Memory, CPU and power nodes | **not cited yet** |
| · Shell commands | **not cited yet** |

### logic-and-conclusions.md

- **Title:** Logic, conclusions and what they change
- **Labels used:** [doc]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| Logic | **not cited yet** |
| Conclusions | **not cited yet** |
| What this changes | **not cited yet** |
| · Chain lines | **not cited yet** |
| · Staged run data (../2026-12-04-fold7-runs) | **not cited yet** |
| · The first Gemini round (../2026-12-04-gemini-research) | **not cited yet** |

### open.md

- **Title:** Open items from the second Gemini fact-check
- **Labels used:** none
- **Cited as a whole by:** no line

### rejected.md

- **Title:** Rejected: what stays out of the chain
- **Labels used:** [F7] [report]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| Refuted | **not cited yet** |
| Corrected parts that must not be carried over | **not cited yet** |
| Unverifiable | **not cited yet** |
| Tests not usable as written | **not cited yet** |

### source/gemini-deep-research.md

- **Title:** Gemini Deep Research report, 4 December 2026 (as pasted by the owner)
- **Labels used:** [F7] [8E] [other] [doc] [vendor] [report] [inferred] [lead]
- **Cited as a whole by:** D20.31

| Section | Chain lines |
|---|---|
| Summary (as written) | (the file as a whole) |
| Part 1. Samsung's SKIN Estimator | (the file as a whole) |
| · Estimator process architecture, sensor inputs, and hysteresis mechanism (prose, as written) | (the file as a whole) |
| · Quantitative estimator model and status-hold rule (prose, as written; formula re-typed) | (the file as a whole) |
| · A. Findings (Part 1) | (the file as a whole) |
| · B. Tests and Commands (Part 1) | (the file as a whole) |
| · C. Not Found (Part 1) | (the file as a whole) |
| Part 2. Repeat Runs: A Test Design That Can Be Trusted | (the file as a whole) |
| · Published sustained mobile benchmark variation (prose, as written) | (the file as a whole) |
| · Metric selection, pairing math, sample sizes, and choice of statistic (prose, as written; formulas re-typed) | (the file as a whole) |
| · Deliverable: runs per arm (nights) vs detectable effect size (two-sided α = 0.05) | (the file as a whole) |
| · Deliverable: one-page protocol for the Fold 7 owner (as written) | (the file as a whole) |
| · A. Findings (Part 2) | (the file as a whole) |
| · B. Tests and Commands (Part 2) | (the file as a whole) |
| · C. Not Found (Part 2) | (the file as a whole) |
| Part 3. One Read-Only Platform Sitting (adb, no root, Android 16, One UI 8) | (the file as a whole) |
| · SELinux access architecture and Samsung platform nuances (prose, as written) | (the file as a whole) |
| · A. Findings (Part 3) | (the file as a whole) |
| · B. Tests and Commands (Part 3; ordered cool-idle first, static inventory second, active game third, cool-down fourth) | (the file as a whole) |
| · Deliverable: single Linux host shell script (f7_sitting.sh), as written | (the file as a whole) |
| · C. Not Found (Part 3) | (the file as a whole) |
| Uncertainty audit and plan-changing findings (as written) | (the file as a whole) |
| · The 10 claims we are least sure of | (the file as a whole) |
| · The 5 findings that would most change our plan | (the file as a whole) |

### verification/verify-V1.md

- **Title:** Verification V1: Part 1 (K1–K8 and the architecture prose)
- **Labels used:** [F7] [8E] [doc] [report] [inferred]
- **Cited as a whole by:** D5.146, D5.147, D5.148, D5.149, D5.150, D5.151, D5.152, D5.153, D5.154, D5.155, D5.156, D5.157, D5.168, D5.169, D10.86

| Section | Chain lines |
|---|---|
| 1. Claims | (the file as a whole) |
| 2. Tests | (the file as a whole) |
| 3. [new] findings | (the file as a whole) |
| 4. Summary lines | (the file as a whole) |

### verification/verify-V2.md

- **Title:** Verification V2: Part 1 (K9–K16, the estimator model, the status-hold rule, tests and not-found)
- **Labels used:** [F7] [doc] [report] [inferred]
- **Cited as a whole by:** D5.156, D5.158, D5.159, D5.161, D5.162, D5.163, D5.164, D5.165, D5.166, D5.167, D5.168, D5.169, D10.84, D10.85, D10.87, D20.40

| Section | Chain lines |
|---|---|
| 1. Claims | (the file as a whole) |
| 2. Tests | (the file as a whole) |
| 3. [new] findings | (the file as a whole) |
| 4. Summary lines | (the file as a whole) |

### verification/verify-V3.md

- **Title:** Verification V3: Part 2 (repeat-run design)
- **Labels used:** [F7] [other] [doc] [vendor] [report] [inferred] [lead]
- **Cited as a whole by:** D5.159, D5.160, D20.26, D20.27, D20.28, D20.29, D20.30, D20.31, D20.32, D20.33, D20.34, D20.35, D20.36, D20.37, D20.38, D20.39, D20.40

| Section | Chain lines |
|---|---|
| 1. Claims | (the file as a whole) |
| · 1a. "Published sustained mobile benchmark variation" (prose) | (the file as a whole) |
| · 1b. "Metric selection, pairing math, sample sizes, and choice of statistic" (prose, formulas, table) | (the file as a whole) |
| · 1c. One-page protocol | (the file as a whole) |
| · 1d. Findings P1-P10, section C, and Part 2 lines elsewhere in the report | (the file as a whole) |
| 2. Recomputed sample-size table | (the file as a whole) |
| 3. Tests | (the file as a whole) |
| 4. [new] findings | (the file as a whole) |
| 5. Summary lines | (the file as a whole) |

### verification/verify-V4.md

- **Title:** Verification V4: Part 3 (SELinux prose and S1–S8)
- **Labels used:** [F7] [doc] [inferred] [lead]
- **Cited as a whole by:** D10.88, D10.89, D10.90, D10.91, D10.94, D10.95, D10.96, D10.97, D11.66, D11.67, D11.68, D11.69, D11.70, D11.71, D18.67

| Section | Chain lines |
|---|---|
| 1. Claims | (the file as a whole) |
| 2. Tests (only where my claims decide them) | (the file as a whole) |
| 3. [new] findings | (the file as a whole) |
| 4. Summary lines | (the file as a whole) |

### verification/verify-V5.md

- **Title:** Verification V5: Part 3 (S9–S16, the command table, the script, the closing lists)
- **Labels used:** [F7] [doc] [report] [inferred]
- **Cited as a whole by:** D5.170, D10.89, D10.92, D10.93, D10.95, D10.98, D10.99, D10.100, D11.71, D11.72, D13.259, D20.41

| Section | Chain lines |
|---|---|
| 1. Claims | (the file as a whole) |
| 2. Tests | (the file as a whole) |
| 3. Script review | (the file as a whole) |
| 4. The closing lists | (the file as a whole) |
| 5. [new] findings | (the file as a whole) |
| 6. Summary lines | (the file as a whole) |
