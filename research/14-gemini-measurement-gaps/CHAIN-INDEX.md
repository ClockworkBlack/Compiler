# Chain index: research/14-gemini-measurement-gaps

Written by `python3 kit/f7.py chain index --write`; do not edit by hand. It maps this folder's research onto the chain of thought (`chain/`): for each file its sections and the chain lines that cite them. "not cited yet" marks a section no line cites, itself, above it or inside it: what is left to check and fold in (a fact may still be in the chain through another section or file). Look a line up with `python3 kit/f7.py chain show ID`; read a cited section with `chain read ID`; list a file's lines with `chain sources FILE [SECTION]`.

- Files: 4; cited by the chain: 1; not cited: 3.
- Sections: 46; in the chain: 18; not cited yet: 28.
- The same list for a program, `CHAIN-QUEUE.json` (`python3 kit/f7.py chain queue research/14-gemini-measurement-gaps`): 0 ready to fold in, 0 need a label first, 27 staged in `chain-inbox/` (read, waiting to be folded in), 1 hold nothing to fold in.
- Labels: [F7] this phone's own logs, [F7-other] another person's Fold 7 (saying whose), [8E] another Snapdragon 8 Elite device (not a Fold 7), [other] other hardware, [doc] source or documentation, [vendor], [report], [inferred], [lead].

## Files no chain line cites

- `01-gemini-report-as-received.md`: Report 14, part 01 (Gemini): the measurement-gaps report as received
- `README.md`: Report 14 (Gemini, checked by Claude): error bars, the CPU side of the heat, three tools, platform and licence
- `claims-ledger.md`: Report 14: claims ledger

## Files

### 01-gemini-report-as-received.md

- **Title:** Report 14, part 01 (Gemini): the measurement-gaps report as received
- **Labels used:** [report]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| Part E: error bars | **not cited yet**; staged as GD111, GML1, LCD5, research-14-gemini-measurement-gaps-raw |
| · E1. Uncertainty statements and minimum repeats | **not cited yet**; staged as GD111, LCD5 |
| · E2. Modeling GPU time against clock | **not cited yet**; staged as GML1 |
| · E3. Pooling disparate pairs | **not cited yet**; staged as research-14-gemini-measurement-gaps-raw |
| · E4. Run-to-run coefficient of variation | **not cited yet**; staged as research-14-gemini-measurement-gaps-raw |
| Part C: the CPU side of the heat budget | **not cited yet**; staged as GD55, GMD12, GMD4, GMD6 … |
| · C1. Banana Native's threading model | **not cited yet**; staged as GMD12 |
| · C2. SM8750 sysfs CPU cap nodes | **not cited yet**; staged as GMD4, LCD4 |
| · C3. Throttling at status 0, lifting at status 1–2 | **not cited yet**; staged as GML2, LCD3 |
| · C4. Proving a single thread is clock-limited, read-only | **not cited yet**; staged as GD55 |
| · C5. SM8750 Oryon power figures and energy model | **not cited yet**; staged as GMD6 |
| · C6. Dolphin and GTA V compared | **not cited yet**; staged as GML8 |
| Part T: three tools we have not used | **not cited yet**; staged as GMD1, GMD14, GMD2, LCD1 |
| · T1. Perfetto trace config and SQL | **not cited yet**; staged as GMD1, LCD1 |
| · T2. vulkan.gpuinfo.org for the Adreno 830 | **not cited yet**; staged as GMD14 |
| · T3. AOSP display timing tools | **not cited yet**; staged as GMD2 |
| Part L: platform and licence | **not cited yet**; staged as GMD10, GMD8, LAD1, LCD2 |
| · L1. Android 16 explicit broadcasts and certificate pinning | **not cited yet**; staged as GMD8, LCD2 |
| · L2. GPLv3 Corresponding Source obligations | **not cited yet**; staged as GMD10 |
| · L3. Banana Native's archival status | **not cited yet**; staged as LAD1 |
| Gemini's summary lists | **not cited yet**; staged as GMD2, GMD5, GMD7 |
| · Five findings most likely to change our plan (Gemini's words) | **not cited yet**; staged as GMD2 |
| · Questions Gemini could not answer, and why (Gemini's words) | **not cited yet**; staged as GMD7 |
| · Claims resting on a single source (Gemini's words) | **not cited yet**; staged as GMD5 |

### 02-verification.md

- **Title:** Report 14, part 02: each Gemini finding checked
- **Labels used:** [F7] [8E] [other] [doc] [report] [inferred]
- **Cited as a whole by:** D4.42, D4.43, D10.103, D11.73, D18.68, D18.69, D20.42

| Section | Chain lines |
|---|---|
| Summary | (the file as a whole) |
| E1. Uncertainty statements and minimum repeats | (the file as a whole) |
| E2. Modelling GPU time against clock | (the file as a whole) |
| E3. Pooling ratios across devices | (the file as a whole) |
| E4. Run-to-run variation | (the file as a whole) |
| C1. Banana Native's threading model | (the file as a whole) |
| C2. CPU cap files | (the file as a whole) |
| C3. A CPU cut at status 0 as Samsung policy | (the file as a whole) |
| C4. Showing that one thread is clock-limited, without root | (the file as a whole) |
| C5. Per-core power figures | (the file as a whole) |
| C6. Dolphin and GTA V | (the file as a whole) |
| T1. Perfetto config and SQL | (the file as a whole) |
| T2. vulkan.gpuinfo.org and the Adreno 830 | (the file as a whole) |
| T3. Display timing tools | (the file as a whole) |
| L1. Explicit broadcasts and certificate pinning | (the file as a whole) |
| L2. GPLv3 Corresponding Source | (the file as a whole) |
| L3. Banana Native's archives | (the file as a whole) |
| Sources read for this check | (the file as a whole) |

### README.md

- **Title:** Report 14 (Gemini, checked by Claude): error bars, the CPU side of the heat, three tools, platform and licence
- **Labels used:** [F7] [8E] [other] [doc] [vendor] [report] [inferred] [lead]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| The result first | **not cited yet**; staged as research-14-gemini-measurement-gaps-ready |
| Files | **not cited yet** |
| How it was checked | **not cited yet**; staged as research-14-gemini-measurement-gaps-ready |
| What it changes | **not cited yet**; staged as GMD1 |

### claims-ledger.md

- **Title:** Report 14: claims ledger
- **Labels used:** [F7] [8E] [other] [doc] [report] [inferred] [lead]
- **Cited as a whole by:** no line
