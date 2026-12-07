# Chain index: research/13-measurement-gaps

Written by `python3 kit/f7.py chain index --write`; do not edit by hand. It maps this folder's research onto the chain of thought (`chain/`): for each file its sections and the chain lines that cite them. "not cited yet" marks a section no line cites, itself, above it or inside it: what is left to check and fold in (a fact may still be in the chain through another section or file). Look a line up with `python3 kit/f7.py chain show ID`; read a cited section with `chain read ID`; list a file's lines with `chain sources FILE [SECTION]`.

- Files: 11; cited by the chain: 9; not cited: 2.
- Sections: 75; in the chain: 42; not cited yet: 33.
- The same list for a program, `CHAIN-QUEUE.json` (`python3 kit/f7.py chain queue research/13-measurement-gaps`): 0 ready to fold in, 0 need a label first, 30 staged in `chain-inbox/` (read, waiting to be folded in), 3 hold nothing to fold in.
- Labels: [F7] this phone's own logs, [F7-other] another person's Fold 7 (saying whose), [8E] another Snapdragon 8 Elite device (not a Fold 7), [other] other hardware, [doc] source or documentation, [vendor], [report], [inferred], [lead].

## Files no chain line cites

- `notes/verification/README.md`: Fact-check files
- `notes/verification/gap-gpu-clock-readers.verify.md`: Verification of gap-gpu-clock-readers.md (other ways to read the GPU clock without root: Perfetto, thermal service, sysfs, vendor tools)

## Files

### MERGE.md

- **Title:** Merging report 13: how the chain works, what is already wired in, what is left
- **Labels used:** [F7] [8E] [other] [doc] [vendor] [report] [inferred] [lead]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| 1. The chain this repository uses | **not cited yet**; staged as research-13-measurement-gaps-link9 |
| 2. Already wired in by this branch | **not cited yet**; staged as research-13-measurement-gaps-link9-01 |
| 3. Not applied: edits to the older reports | D5.198 |
| 4. The STATE.md lines, for a conflicted merge | **not cited yet**; staged as XGD17 |
| 5. Check before merging | **not cited yet**; staged as research-13-measurement-gaps-link9-01 |

### README.md

- **Title:** Report 13 (Claude): three measurement gaps: error bars, the CPU's share of the heat, and reading the GPU clock
- **Labels used:** [F7] [F7-other] [8E] [other] [doc] [vendor] [report] [inferred] [lead]
- **Cited as a whole by:** D11.89, D11.90, D20.65, D20.76

| Section | Chain lines |
|---|---|
| 1. Bottom line | D5.214, D10.140 |
| 2. Error bars: what to change in how numbers are stated | D5.226, D5.227, D5.228, D5.229, D20.80 |
| 3. The CPU side of the heat budget | D5.230, D10.141 |
| 4. Reading the GPU clock | D10.171, D11.103 |
| 5. What this changes | (the file as a whole) |
| 6. Limits | (the file as a whole) |
| 7. Files in this folder | (the file as a whole) |

### claims-ledger.md

- **Title:** Report 13: claims ledger
- **Labels used:** [F7] [F7-other] [8E] [other] [doc] [vendor] [report] [inferred] [lead]
- **Cited as a whole by:** D18.70, D20.43

| Section | Chain lines |
|---|---|
| How to read it | (the file as a whole) |
| Summary | (the file as a whole) |
| Gap-fill round of 4 December 2026 | (inside it) |
| · Error bars on derived numbers | D5.225, D5.229, D7.65, D7.66, D20.80 |
| · The CPU side of the heat budget | D5.230, D5.231, D5.232, D10.141, D18.103 |
| · Other ways to read the GPU clock | D10.169, D10.170, D11.101, D11.102, D11.104 |
| Further findings from the fact-checkers | (the file as a whole) |

### notes/README.md

- **Title:** Working notes behind report 13
- **Labels used:** none
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| Files | **not cited yet** |
| Read with the fact-check | D5.486, D10.206 |

### notes/gap-cpu-heat-budget.md

- **Title:** The CPU side of the heat budget: what the processor cores cost in watts, and how to read it without root
- **Labels used:** none
- **Cited as a whole by:** D5.181, D10.102, D18.76, D20.65, D20.66

| Section | Chain lines |
|---|---|
| Summary | D5.355 |
| Claims | D5.356, D5.357, D5.358, D5.360, D5.361, D5.362, D5.363, D5.365, D5.366, D5.367, D7.102, D10.207, D10.208, D10.209, D10.210, D10.211, D10.212 |
| Verbatim quotes | D5.368 |
| Measurement and working tables | (inside it) |
| · A. One busy core, by clock (inferred from the tuner's table, base 1.0 W) | D5.369, D5.487 |
| · B. Device-tree model against the tuner's table (inferred) | D5.359 |
| · C. What an unrooted adb shell can read (Android 16 source; all untested on the Fold 7 unless marked) | D5.364 |
| · D. Worked estimates (inferred; every input labelled) | D5.467, D5.468, D5.469 |
| Levers | D6.61, D7.101 |
| Readings to take once, on a cool phone | (the file as a whole) |
| Contradictions with the earlier reports | D5.370, D7.103 |
| Dead ends | (the file as a whole) |
| Open questions | (the file as a whole) |
| Sources | (the file as a whole) |

### notes/gap-error-bars.md

- **Title:** Error bars on derived numbers: how sure each calculated figure is
- **Labels used:** [8E] [other]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| Summary | **not cited yet**; staged as KZD51 |
| Claims | D5.271, D5.371, D5.372, D5.373, D5.374, D5.375, D5.376, D7.104, D7.105, D7.106, D7.107, D7.108, D7.109, D7.110, D7.116, D20.83, D20.84, D20.85, D20.86, D20.88, D20.90, D20.91, D20.92 |
| Verbatim quotes | **not cited yet**; staged as KZD37 |
| Working tables | (inside it) |
| · A. The repository's derived numbers, with an honest interval (inferred) | D5.377, D5.378 |
| · B. How many frames, minutes and sessions (inferred) | D20.89 |
| · C. Which unit to count | **not cited yet**; staged as JAD21 |
| Levers | **not cited yet**; staged as XGD3 |
| Contradictions with the earlier reports | **not cited yet**; staged as JAD1 |
| Dead ends | **not cited yet**; staged as JAO1 |
| Open questions | **not cited yet**; staged as JAO1 |
| Sources | **not cited yet** |

### notes/gap-gpu-clock-readers.md

- **Title:** Other ways to read the GPU clock: Perfetto, thermal service, sysfs and vendor tools, without root
- **Labels used:** none
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| Summary | **not cited yet**; staged as JCD1 |
| Claims | **not cited yet**; staged as GD8, JCD1, JCD10, JCD11 … |
| Verbatim quotes | **not cited yet**; staged as JCD1 |
| What each source can and cannot show | **not cited yet**; staged as GD8 |
| Recipes | (inside it) |
| · A. The 30-minute low-overhead trace (GPU clock, CPU clock, thermal, battery) | **not cited yet**; staged as HD49, JAD6, JAD7, JAD8 |
| · B. The 20-second smoke test (no config file) | **not cited yet**; staged as UGD17 |
| · C. SQL (in the Perfetto UI's query box, or trace_processor_shell) | **not cited yet**; staged as GMD1, JBD10, JBD7 |
| · D. Without a computer | **not cited yet**; staged as JBD8, JBD9 |
| · E. Overhead and heat of tracing | D5.379 |
| The five-minute probe | **not cited yet**; staged as GD8 |
| Levers | **not cited yet**; staged as JCD1 |
| Contradictions with the earlier reports | **not cited yet**; staged as JCD5 |
| Dead ends | **not cited yet**; staged as JCO4 |
| Open questions | **not cited yet**; staged as JCD4 |
| Sources | **not cited yet** |

### notes/verification/README.md

- **Title:** Fact-check files
- **Labels used:** none
- **Cited as a whole by:** no line

### notes/verification/gap-cpu-heat-budget.verify.md

- **Title:** Verification of gap-cpu-heat-budget.md (the CPU side of the heat budget: watts per core, and what an unrooted shell can read)
- **Labels used:** none
- **Cited as a whole by:** D10.101, D10.104, D10.206

| Section | Chain lines |
|---|---|
| 1. Verdicts | D5.365, D5.366, D5.467, D5.468, D5.469 |
| 2. Statements as the final report should carry them | (the file as a whole) |
| 3. New findings | D5.380, D5.381 |
| 4. Pages to keep out of the report, and leads not opened | (the file as a whole) |

### notes/verification/gap-error-bars.verify.md

- **Title:** Verification of gap-error-bars.md (error bars on derived numbers: how sure each calculated figure is)
- **Labels used:** none
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| 1. Verdicts | D5.272, D7.111, D7.113, D20.87, D20.90 |
| 2. Statements as the final report should carry them | **not cited yet**; staged as JAD2 |
| 3. New findings | D5.273, D5.374, D5.376, D5.377, D5.382, D5.486, D7.112, D7.114, D7.115 |
| 4. Pages to keep out of the report, and leads not opened | **not cited yet**; staged as research-13-measurement-gaps-link9-01 |

### notes/verification/gap-gpu-clock-readers.verify.md

- **Title:** Verification of gap-gpu-clock-readers.md (other ways to read the GPU clock without root: Perfetto, thermal service, sysfs, vendor tools)
- **Labels used:** none
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| 1. Verdicts | **not cited yet**; staged as JCD25, JCD4, JCD7 |
| 2. Statements as the final report should carry them | **not cited yet**; staged as HD52 |
| 3. New findings | **not cited yet**; staged as HD50, JCD20, JCD21, JCD22 … |
| 4. Pages to keep out of the report, and leads not opened | **not cited yet**; staged as JCO4 |
