# Chain index: research/15-gemini-platform-and-observability

Written by `python3 kit/f7.py chain index --write`; do not edit by hand. It maps this folder's research onto the chain of thought (`chain/`): for each file its sections and the chain lines that cite them. "not cited yet" marks a section no line cites, itself, above it or inside it: what is left to check and fold in (a fact may still be in the chain through another section or file). Look a line up with `python3 kit/f7.py chain show ID`; read a cited section with `chain read ID`; list a file's lines with `chain sources FILE [SECTION]`.

- Files: 13; cited by the chain: 10; not cited: 3.
- Sections: 32; in the chain: 20; not cited yet: 12.
- The same list for a program, `CHAIN-QUEUE.json` (`python3 kit/f7.py chain queue research/15-gemini-platform-and-observability`): 6 ready to fold in, 6 need a label first, 0 staged in `chain-inbox/` (read, waiting to be folded in), 0 hold nothing to fold in.
- Labels: [F7] this phone's own logs, [F7-other] another person's Fold 7 (saying whose), [8E] another Snapdragon 8 Elite device (not a Fold 7), [other] other hardware, [doc] source or documentation, [vendor], [report], [inferred], [lead].

## Files no chain line cites

- `01-raw-security-and-gplv3.md`: Raw Gemini report: Android 14–16 platform security and GPLv3 compliance
- `02-raw-adreno-830-profiling.md`: Raw Gemini report: Adreno 830 graphics and display-timing measurement on Android 16
- `README.md`: Gemini round of 8 December 2026: platform rules and observability (raw, fact-checked)

## Files

### 01-raw-security-and-gplv3.md

- **Title:** Raw Gemini report: Android 14–16 platform security and GPLv3 compliance
- **Labels used:** none
- **Cited as a whole by:** no line

### 02-raw-adreno-830-profiling.md

- **Title:** Raw Gemini report: Adreno 830 graphics and display-timing measurement on Android 16
- **Labels used:** none
- **Cited as a whole by:** no line

### 03-fact-check-security-and-gplv3.md

- **Title:** Report 15, part 1 (Claude): fact-check of Gemini's "Android 14–16 Platform Security and GPLv3 Compliance Audit for a Multi-Engine Shell and CI Release Pipeline"
- **Labels used:** [doc] [inferred] [lead]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| 1. Bottom line | **not cited yet** |
| 2. Scorecard | **not cited yet** |
| 3. Claim-by-claim table | D4.72, D4.73, D4.74, D4.75, D4.76, D4.77, D4.78, D18.404, D18.405, D18.406, D18.407, D18.408, D18.409 |
| 4. What changes in the chain | **not cited yet** |
| 5. Assumptions and limits | **not cited yet** |
| Changes for other links | **not cited yet** |
| 6. For the orchestrator | **not cited yet** |

### 04-fact-check-adreno-830-profiling.md

- **Title:** Report 15, part 2 (Claude): fact-check of Gemini's "Android 16 Adreno 830 Graphics and Display-Timing Measurement Guide for Unrooted Retail Hardware"
- **Labels used:** [F7] [inferred] [lead]
- **Cited as a whole by:** D7.204, D7.205, D10.311, D11.287, D11.288, D11.289, D11.290, D11.291, D11.292, D11.293, D11.294, D12.516, D14.451, D14.452, D20.99

| Section | Chain lines |
|---|---|
| 1. Bottom line | (the file as a whole) |
| 2. Scorecard | (the file as a whole) |
| 3. Claim-by-claim table | (the file as a whole) |
| 4. What changes in the chain | (the file as a whole) |
| 5. Assumptions and limits | (the file as a whole) |
| 6. For the orchestrator | (the file as a whole) |
| 7. Changes for other links | (the file as a whole) |

### README.md

- **Title:** Gemini round of 8 December 2026: platform rules and observability (raw, fact-checked)
- **Labels used:** none
- **Cited as a whole by:** no line

### work/r1a-broadcasts-ipc.md

- **Title:** Batch A: inter-app broadcasts and IPC between independently signed apps (Android 14–16)
- **Labels used:** [F7] [doc] [inferred]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| What this changes in the chain | D4.73, D4.74, D4.75 |
| Assumptions and limits | **not cited yet** |

### work/r1b-pinning-signing.md

- **Title:** Batch R1b (B): update integrity, certificate pinning, key rotation and the installer APIs
- **Labels used:** [F7] [doc] [report] [inferred] [lead]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| What this changes in the chain | D4.72, D4.76, D4.77, D4.78 |
| Assumptions and limits | **not cited yet** |

### work/r1c-gplv3.md

- **Title:** Batch C (R1c): GPL-3.0-or-later duties when CI publishes patched APKs on GitHub Releases
- **Labels used:** [doc] [inferred] [lead]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| The claims | **not cited yet** |
| What this changes in the chain | D18.404, D18.405, D18.406 |
| Assumptions and limits | **not cited yet** |

### work/r1d-ci-release.md

- **Title:** Batch D: the CI release checklist, the three highest-risk mistakes and the assumptions
- **Labels used:** [F7] [doc] [inferred]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| · The workflow against the checklist (.github/workflows/banana-native-f7.yml, read 8 Dec) | **not cited yet** |
| What this changes in the chain | D4.72, D18.406, D18.407, D18.408, D18.409 |
| Assumptions and limits | **not cited yet** |

### work/r2a-perfetto.md

- **Title:** Batch E: Perfetto GPU clock, memory and heat capture without root (report 02, lines 1–124 and 126–461)
- **Labels used:** [doc] [inferred] [lead]
- **Cited as a whole by:** D11.287, D11.288, D20.99

| Section | Chain lines |
|---|---|
| What this changes in the chain | (the file as a whole) |
| Assumptions and limits | (the file as a whole) |

### work/r2b-driver-diffs.md

- **Title:** Batch F: Adreno 830 and 840 Vulkan reports, driver diffs and VulkanCapsViewer privacy
- **Labels used:** [8E] [doc] [report] [inferred]
- **Cited as a whole by:** D11.290, D11.293, D11.294, D14.451, D14.452

| Section | Chain lines |
|---|---|
| What this changes in the chain | (the file as a whole) |
| Assumptions and limits | (the file as a whole) |

### work/r2c-display-timing.md

- **Title:** Batch G: frame and display timing, Android's Vulkan loader, adrenotools and frame measurement without root (report 02, lines 1–124 and 647–862)
- **Labels used:** [doc] [inferred] [lead]
- **Cited as a whole by:** D7.204, D10.311, D11.291, D11.292, D12.516

| Section | Chain lines |
|---|---|
| What this changes in the chain | (the file as a whole) |
| Assumptions and limits | (the file as a whole) |

### work/r2d-kit-additions.md

- **Title:** Batch H: the five cheapest additions to an adb-only measurement kit, and the report's assumptions
- **Labels used:** [F7] [doc] [inferred]
- **Cited as a whole by:** D7.205, D11.288, D11.289, D11.293, D11.294

| Section | Chain lines |
|---|---|
| What this changes in the chain | (the file as a whole) |
| Assumptions and limits | (the file as a whole) |
