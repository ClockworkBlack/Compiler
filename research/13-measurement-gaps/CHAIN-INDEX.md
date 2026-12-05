# Chain index: research/13-measurement-gaps

Written by `python3 kit/f7.py chain index --write`; do not edit by hand. It maps this folder's research onto the chain of thought (`chain/`): for each file its sections and the chain lines that cite them. "not cited yet" marks a section no line cites, itself, above it or inside it: what is left to check and fold in (a fact may still be in the chain through another section or file). Look a line up with `python3 kit/f7.py chain show ID`; read a cited section with `chain read ID`; list a file's lines with `chain sources FILE [SECTION]`.

- Files: 11; cited by the chain: 0; not cited: 11.
- Sections: 75; in the chain: 0; not cited yet: 75.
- The same list for a program, `CHAIN-QUEUE.json` (`python3 kit/f7.py chain queue research/13-measurement-gaps`): 0 ready to fold in, 0 need a label first, 69 staged in `chain-inbox/` (read, waiting to be folded in), 6 hold nothing to fold in.
- Labels: [F7] this phone's own logs, [F7-other] another person's Fold 7 (saying whose), [8E] another Snapdragon 8 Elite device (not a Fold 7), [other] other hardware, [doc] source or documentation, [vendor], [report], [inferred], [lead].

## Files no chain line cites

- `MERGE.md`: Merging report 13: how the chain works, what is already wired in, what is left
- `README.md`: Report 13 (Claude): three measurement gaps: error bars, the CPU's share of the heat, and reading the GPU clock
- `claims-ledger.md`: Report 13: claims ledger
- `notes/README.md`: Working notes behind report 13
- `notes/gap-cpu-heat-budget.md`: The CPU side of the heat budget: what the processor cores cost in watts, and how to read it without root
- `notes/gap-error-bars.md`: Error bars on derived numbers: how sure each calculated figure is
- `notes/gap-gpu-clock-readers.md`: Other ways to read the GPU clock: Perfetto, thermal service, sysfs and vendor tools, without root
- `notes/verification/README.md`: Fact-check files
- `notes/verification/gap-cpu-heat-budget.verify.md`: Verification of gap-cpu-heat-budget.md (the CPU side of the heat budget: watts per core, and what an unrooted shell can read)
- `notes/verification/gap-error-bars.verify.md`: Verification of gap-error-bars.md (error bars on derived numbers: how sure each calculated figure is)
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
| 3. Not applied: edits to the older reports | **not cited yet**; staged as MD11 |
| 4. The STATE.md lines, for a conflicted merge | **not cited yet**; staged as XGD17 |
| 5. Check before merging | **not cited yet**; staged as research-13-measurement-gaps-link9-01 |

### README.md

- **Title:** Report 13 (Claude): three measurement gaps: error bars, the CPU's share of the heat, and reading the GPU clock
- **Labels used:** [F7] [F7-other] [8E] [other] [doc] [vendor] [report] [inferred] [lead]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| 1. Bottom line | **not cited yet**; staged as XGD1, XHD1, XHD2, XHD3 |
| 2. Error bars: what to change in how numbers are stated | **not cited yet**; staged as XGD1, XGD10, XGD11, XGD2 … |
| 3. The CPU side of the heat budget | **not cited yet**; staged as XGD12, XGD17 |
| 4. Reading the GPU clock | **not cited yet**; staged as XJD1, XJD10, XJD5 |
| 5. What this changes | **not cited yet**; staged as LBL1 |
| 6. Limits | **not cited yet**; staged as JDO1 |
| 7. Files in this folder | **not cited yet** |

### claims-ledger.md

- **Title:** Report 13: claims ledger
- **Labels used:** [F7] [F7-other] [8E] [other] [doc] [vendor] [report] [inferred] [lead]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| How to read it | **not cited yet** |
| Summary | **not cited yet**; staged as research-13-measurement-gaps-link9-01 |
| Gap-fill round of 4 December 2026 | **not cited yet**; staged as XGD1, XGD12, XGD13, XGD14 … |
| · Error bars on derived numbers | **not cited yet**; staged as XGD1, XGD4, XGD5, XGD6 |
| · The CPU side of the heat budget | **not cited yet**; staged as XGD12, XGD13, XGD14, XGD15 … |
| · Other ways to read the GPU clock | **not cited yet**; staged as XJD1, XJD2, XJD3, XJD4 … |
| Further findings from the fact-checkers | **not cited yet**; staged as GMD1 |

### notes/README.md

- **Title:** Working notes behind report 13
- **Labels used:** none
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| Files | **not cited yet** |
| Read with the fact-check | **not cited yet**; staged as KZD1, KZD2 |

### notes/gap-cpu-heat-budget.md

- **Title:** The CPU side of the heat budget: what the processor cores cost in watts, and how to read it without root
- **Labels used:** none
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| Summary | **not cited yet**; staged as KZD3 |
| Claims | **not cited yet**; staged as GD71, KZD10, KZD11, KZD12 … |
| Verbatim quotes | **not cited yet**; staged as KZD33, KZD4 |
| Measurement and working tables | **not cited yet**; staged as JBD1, JBD2, JED1, JED2 … |
| · A. One busy core, by clock (inferred from the tuner's table, base 1.0 W) | **not cited yet**; staged as JBD1, JBD2 |
| · B. Device-tree model against the tuner's table (inferred) | **not cited yet**; staged as KZD7 |
| · C. What an unrooted adb shell can read (Android 16 source; all untested on the Fold 7 unless marked) | **not cited yet**; staged as KZD16, KZD17, KZD19 |
| · D. Worked estimates (inferred; every input labelled) | **not cited yet**; staged as JED1, JED2, JED3, JED4 … |
| Levers | **not cited yet**; staged as JFD1, JFD2, JFD3, JFD4 |
| Readings to take once, on a cool phone | **not cited yet**; staged as KZO1 |
| Contradictions with the earlier reports | **not cited yet**; staged as KZD34, KZD35, KZD36 |
| Dead ends | **not cited yet**; staged as JDO2 |
| Open questions | **not cited yet**; staged as KZO3 |
| Sources | **not cited yet** |

### notes/gap-error-bars.md

- **Title:** Error bars on derived numbers: how sure each calculated figure is
- **Labels used:** [8E] [other]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| Summary | **not cited yet**; staged as KZD51 |
| Claims | **not cited yet**; staged as GD111, KZD37, KZD38, KZD39 … |
| Verbatim quotes | **not cited yet**; staged as KZD37 |
| Working tables | **not cited yet**; staged as JAD21, JBD3, JBD4, JBD5 … |
| · A. The repository's derived numbers, with an honest interval (inferred) | **not cited yet**; staged as KYD1, KZD61, KZD62 |
| · B. How many frames, minutes and sessions (inferred) | **not cited yet**; staged as JBD3, JBD4, JBD5, JBD6 |
| · C. Which unit to count | **not cited yet**; staged as JAD21 |
| Levers | **not cited yet**; staged as XGD3 |
| Contradictions with the earlier reports | **not cited yet**; staged as JAD1, JAD4, JAD5 |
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
| Recipes | **not cited yet**; staged as GMD1, HD49, JAD6, JAD7 … |
| · A. The 30-minute low-overhead trace (GPU clock, CPU clock, thermal, battery) | **not cited yet**; staged as HD49, JAD6, JAD7, JAD8 |
| · B. The 20-second smoke test (no config file) | **not cited yet**; staged as UGD17 |
| · C. SQL (in the Perfetto UI's query box, or trace_processor_shell) | **not cited yet**; staged as GMD1, JBD10, JBD7 |
| · D. Without a computer | **not cited yet**; staged as JBD8, JBD9 |
| · E. Overhead and heat of tracing | **not cited yet**; staged as JAD9 |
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
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| 1. Verdicts | **not cited yet**; staged as GMD3, JAD10, JAD11, JAD12 … |
| 2. Statements as the final report should carry them | **not cited yet**; staged as GMD3 |
| 3. New findings | **not cited yet**; staged as JAD12, JAD15, JAD16, JAD17 … |
| 4. Pages to keep out of the report, and leads not opened | **not cited yet**; staged as JAO6 |

### notes/verification/gap-error-bars.verify.md

- **Title:** Verification of gap-error-bars.md (error bars on derived numbers: how sure each calculated figure is)
- **Labels used:** none
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| 1. Verdicts | **not cited yet**; staged as GD3, JAD2, JAD20, JAD22 … |
| 2. Statements as the final report should carry them | **not cited yet**; staged as JAD2 |
| 3. New findings | **not cited yet**; staged as GD3, JAD21, JAD24, JAD25 … |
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
