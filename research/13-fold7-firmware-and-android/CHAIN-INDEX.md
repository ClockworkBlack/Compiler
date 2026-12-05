# Chain index: research/13-fold7-firmware-and-android

Written by `python3 kit/f7.py chain index --write`; do not edit by hand. It maps this folder's research onto the chain of thought (`chain/`): for each file its sections and the chain lines that cite them. "not cited yet" marks a section no line cites, itself, above it or inside it: what is left to check and fold in (a fact may still be in the chain through another section or file). Look a line up with `python3 kit/f7.py chain show ID`; read a cited section with `chain read ID`; list a file's lines with `chain sources FILE [SECTION]`.

- Files: 9; cited by the chain: 8; not cited: 1.
- Sections: 55; in the chain: 34; not cited yet: 21.
- The same list for a program, `CHAIN-QUEUE.json` (`python3 kit/f7.py chain queue research/13-fold7-firmware-and-android`): 0 ready to fold in, 0 need a label first, 18 staged in `chain-inbox/` (read, waiting to be folded in), 3 hold nothing to fold in.
- Labels: [F7] this phone's own logs, [F7-other] another person's Fold 7 (saying whose), [8E] another Snapdragon 8 Elite device (not a Fold 7), [other] other hardware, [doc] source or documentation, [vendor], [report], [inferred], [lead].

## Files no chain line cites

- `sources.md`: Sources

## Files

### 01-firmware.md

- **Title:** 01 Firmware
- **Labels used:** [F7] [8E] [doc] [vendor] [report] [inferred] [lead]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| 1.1 The update package | **not cited yet**; staged as XFD1, XFD2 |
| 1.2 Partitions and slots | D10.8, D10.43 |
| 1.3 Firmware outside Android | D11.36 |
| 1.4 Boot chain and security | D10.3, D10.5, D10.7, M10.3 |
| 1.5 Unlocking and custom firmware, December 2026 | D10.6 |
| 1.6 How updates arrive | D10.47 |
| 1.7 Every SM-F966U1 build, and the binary in each | D10.4, M10.2, D11.15 |
| 1.8 Reading a build string | D10.2 |
| 1.9 Support window and the One UI 9 timeline | **not cited yet**; staged as XFD3, XFD4 |
| 1.10 Reading every version without root | D10.13 |
| 1.11 Samsung's open source | D10.45, D10.49 |
| 1.12 What the public repository may hold | D2.24 |

### 02-android-architecture.md

- **Title:** 02 Android architecture on the Fold 7
- **Labels used:** [F7] [8E] [doc] [vendor] [report] [inferred]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| 2.1 Hardware | D10.24, D13.30, D15.33 |
| 2.2 The Linux kernel | D10.9, D10.16, D10.17, M10.4, D13.28, D13.29, M13.13 |
| 2.3 Treble: the vendor interface | **not cited yet**; staged as research-13-fold7-firmware-and-android-link10 |
| 2.4 Native user space | D10.37, M10.5, D12.49, D12.50, D19.47 |
| 2.5 ART and the framework | D10.39 |
| 2.6 The foldable parts | D10.25, D10.26, D16.30 |
| 2.7 One UI's layers | **not cited yet**; staged as XFD5 |
| 2.8 The app sandbox, and what it means for emulators and translators | D13.30, D13.31, D16.29, M16.12 |
| 2.9 Stack map | **not cited yet**; staged as NND1, NND2 |

### 03-how-it-is-programmed.md

- **Title:** 03 How it is programmed
- **Labels used:** [F7] [8E] [other] [doc] [report] [inferred] [lead]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| 3.1 Languages and hardening | **not cited yet**; staged as research-13-fold7-firmware-and-android-link10 |
| 3.2 Build systems | **not cited yet**; staged as XFD8 |
| 3.3 Toolchains and compilers | D10.21, D10.22, M10.6 |
| 3.4 How Samsung maintains the firmware | **not cited yet**; staged as NND3 |
| 3.5 Kernel programming on this phone (study only) | **not cited yet**; staged as research-13-fold7-firmware-and-android-link10 |

### 04-coding-for-it.md

- **Title:** 04 Coding for it
- **Labels used:** [F7] [8E] [other] [doc] [inferred] [lead]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| 4.1 The Chromebook | D10.22, D10.23 |
| 4.2 The CPU (Oryon) | D10.20, D13.23, D13.25, M13.14, D17.21, M17.11 |
| 4.3 The GPU (Adreno 830) | D11.37, M11.10 |
| 4.4 Android and NDK rules for game runners | D10.27, D10.38, M10.7, D16.30 |
| 4.5 Samsung's developer resources | **not cited yet**; staged as XFD6 |
| 4.6 Build, sign, install | D18.33 |
| 4.7 Debugging and profiling without root | D10.28, D10.34 |
| 4.8 Trying Qualcomm's pre-release driver package (a lead; nothing tried yet) | D12.58, M12.13 |

### 05-reference-commands-glossary.md

- **Title:** 05 Reference: commands and glossary
- **Labels used:** [F7] [vendor] [inferred]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| 5.1 No-root adb commands | D10.29, M10.8, D16.30 |
| 5.2 Glossary | **not cited yet**; staged as research-13-fold7-firmware-and-android-link10 |

### 06-open-questions-answered.md

- **Title:** 06 Open questions, answered
- **Labels used:** [F7] [8E] [other] [doc] [vendor] [report] [inferred]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| The answers | D10.17, D10.42, D12.49 |
| One adb session for the rest | M10.9 |

### 07-verification-ledger.md

- **Title:** 07 Verification ledger
- **Labels used:** [F7] [8E] [other] [doc] [vendor] [report] [inferred] [lead]
- **Cited as a whole by:** M10.10

| Section | Chain lines |
|---|---|
| Firmware | D10.6 |
| Architecture | D10.19 |
| How it is programmed | D10.21 |
| Coding | (the file as a whole) |
| Reference commands | (the file as a whole) |
| Counts | (the file as a whole) |

### README.md

- **Title:** Report 13 (Claude): the Fold 7's firmware, Android architecture, how it is programmed, and coding for it
- **Labels used:** [F7] [F7-other] [8E] [other] [doc] [vendor] [report] [inferred] [lead]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| 1. Bottom line | M10.1 |
| 2. Other corrections and findings that matter | **not cited yet**; staged as XFD7, XFD9 |
| 3. Files | **not cited yet** |
| 4. What the owner can do with this | **not cited yet**; staged as research-13-fold7-firmware-and-android-link10-01 |
| 5. Labels | **not cited yet** |

### sources.md

- **Title:** Sources
- **Labels used:** none
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| The phone's own data, in this repository | **not cited yet**; staged as research-13-fold7-firmware-and-android-link10-01 |
| Samsung | **not cited yet**; staged as NND4, NND5, NND6, NND7 … |
| Firmware trackers and device databases | **not cited yet**; staged as NND10, NND9 |
| News and community reports | **not cited yet**; staged as NND11, NND12, NND13, NND14 … |
| Source code | **not cited yet** |
| Documentation | **not cited yet**; staged as research-13-fold7-firmware-and-android-link10-01 |
