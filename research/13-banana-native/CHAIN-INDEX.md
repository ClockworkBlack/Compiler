# Chain index: research/13-banana-native

Written by `python3 kit/f7.py chain index --write`; do not edit by hand. It maps this folder's research onto the chain of thought (`chain/`): for each file its sections and the chain lines that cite them. "not cited yet" marks a section no line cites, itself, above it or inside it: what is left to check and fold in (a fact may still be in the chain through another section or file). Look a line up with `python3 kit/f7.py chain show ID`; read a cited section with `chain read ID`; list a file's lines with `chain sources FILE [SECTION]`.

- Files: 21; cited by the chain: 15; not cited: 6.
- Sections: 91; in the chain: 59; not cited yet: 32.
- The same list for a program, `CHAIN-QUEUE.json` (`python3 kit/f7.py chain queue research/13-banana-native`): 0 ready to fold in, 0 need a label first, 24 staged in `chain-inbox/` (read, waiting to be folded in), 8 hold nothing to fold in.
- Labels: [F7] this phone's own logs, [F7-other] another person's Fold 7 (saying whose), [8E] another Snapdragon 8 Elite device (not a Fold 7), [other] other hardware, [doc] source or documentation, [vendor], [report], [inferred], [lead].

## Files no chain line cites

- `07-alternatives-comparison.md`: 13.7 Alternatives on the Fold 7
- `design-patterns-and-engines/05-shared-services.md`: 05 · Shared services
- `design-patterns-and-engines/07-bleeding-edge.md`: 07 · Bleeding edge (October–December 2026)
- `design-patterns-and-engines/08-roadmap.md`: 08 · Roadmap (build or patch, within the decisions)
- `design-patterns-and-engines/sources.md`: Design-patterns study: sources
- `sources.md`: Report 13: sources

## Files

### 01-identity-and-history.md

- **Title:** 13.1 What Banana Native is
- **Labels used:** none
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| 1. What Banana Native Is | (inside it) |
| · 1.1 Identity | D18.1, D18.2 |
| · 1.2 Version history (confirmed from release notes and LoveGame's tracking) | D6.2, D18.3, D18.15, D18.23, M18.2 |
| · 1.3 Related projects (same lineage) | **not cited yet**; staged as JRD1, JRD2, JRD3, JRD4 … |

### 02-architecture.md

- **Title:** 13.2 How Banana Native works
- **Labels used:** none
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| 2. How It Works: Architecture | (inside it) |
| · 2.1 The official description (from docs/players/how-it-works.md, v0.2.0, November 8, 2026) | **not cited yet**; staged as research-13-banana-native-link18-01 |
| · 2.2 Pipeline components | D18.6, D18.7 |
| · 2.3 The Wine/Proton checklist from the brief, applied honestly | D18.8, D18.25 |
| · 2.4 What "Native" buys you, and what it costs (inference) | **not cited yet**; staged as JRD7 |

### 03-fold7-hardware-thermals-oneui.md

- **Title:** 13.3 Banana Native on the Fold 7: hardware, thermals, One UI
- **Labels used:** [F7]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| 3. Banana Native on the Galaxy Z Fold 7 | (inside it) |
| · 3.1 Hardware that matters | M11.15, D18.7 |
| · 3.2 Firmware status (December 2026) | **not cited yet**; staged as JQD1, JQD2, JQD3, JQD4 |
| · 3.3 Root and bootloader | **not cited yet**; staged as research-13-banana-native-link10 |
| · 3.4 Real data from the closest devices (issue tracker, November 2026) | D18.15, D18.16 |
| · 3.5 Thermals: Black Shark Magnetic Cooler 6 Pro and the OtterBox Defender Pro XT | M5.1 |
| · 3.6 One UI settings (general Samsung guidance; Banana Native-specific behavior is marked) | **not cited yet**; staged as JQD5, JQD6, JQD7 |
| · 3.7 Foldable-specific behavior | D18.26 |
| · 3.8 Controllers on the Fold 7 | D18.20 |

### 04-setup-guide.md

- **Title:** 13.4 Setting Banana Native up on the Fold 7
- **Labels used:** [8E] [other]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| 4. Step-by-Step Setup on the Fold 7 | (inside it) |
| · 4.1 Get a legitimate build | M3.4, M18.3 |
| · 4.2 Recommended storage layout (1 TB device) | D18.25 |
| · 4.3 First run | D18.8 |
| · 4.4 GPU driver selection for Adreno 830 | D18.9, D18.17, D18.18, M18.4 |
| · 4.5 Recommended per-game settings for the Fold 7 | D18.22 |

### 05-compatibility.md

- **Title:** 13.5 Game compatibility, and the owner's titles
- **Labels used:** none
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| 5. Game Compatibility and Your Titles | (inside it) |
| · 5.1 Official Banana Native list (README and wiki, December 1–2, 2026; numbers from the developer's Adreno 840 phone unless stated) | D18.10, M18.7 |
| · 5.2 Your named titles | **not cited yet**; staged as JWD1, JWD2 |

### 06-bleeding-edge.md

- **Title:** 13.6 Bleeding edge, December 2026
- **Labels used:** none
- **Cited as a whole by:** D18.20

| Section | Chain lines |
|---|---|
| 6. Bleeding Edge, December 2026 | (the file as a whole) |

### 07-alternatives-comparison.md

- **Title:** 13.7 Alternatives on the Fold 7
- **Labels used:** none
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| 7. Alternatives on the Fold 7 | **not cited yet**; staged as JRD2, JVD1, JVD2, JVD3 |

### 08-troubleshooting.md

- **Title:** 13.8 Troubleshooting
- **Labels used:** none
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| 8. Troubleshooting | D18.8, M18.8 |

### 09-compiler-project-relevance.md

- **Title:** 13.9 What the Compiler project can take from Banana Native
- **Labels used:** none
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| 9. Relevance to the Compiler Project | (inside it) |
| · 9.1 Can you fork it? Yes, but note the licence split. | D4.20 |
| · 9.2 What to reuse for a unified, high-FPS launcher | D4.20 |
| · 9.3 Gaps you would have to build yourself | D4.20 |
| · 9.4 Recommended architecture (the researcher's position) | D4.19 |

### README.md

- **Title:** Report 13 (Claude research): Banana Native on the Galaxy Z Fold 7
- **Labels used:** [F7] [F7-other] [8E] [other] [doc] [vendor] [inferred]
- **Cited as a whole by:** D18.16, M18.1

| Section | Chain lines |
|---|---|
| Bottom line | D18.6 |
| Key findings | D18.10 |
| Files | (the file as a whole) |
| Recommendations | (the file as a whole) |
| Caveats | (the file as a whole) |

### design-patterns-and-engines/01-design-patterns.md

- **Title:** 01 · Banana Native's design patterns
- **Labels used:** [doc] [vendor] [inferred] [lead]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| P1. Ahead-of-time code rewrite into a per-game "pack" | D18.7 |
| P2. Code key + incremental re-prepare | **not cited yet**; staged as XED1 |
| P3. Shader translation to SPIR-V with a vendored translator | **not cited yet**; staged as XED2, XED3, XED4 |
| P4. Background pipeline compile + warm-up | **not cited yet**; staged as XED5 |
| P5. Per-game, per-version profiles + "Recommended" | **not cited yet**; staged as XDD1, XDD2, XDD3 |
| P6. Frame cap that also sets clocks and power hints | D18.23 |
| P7. Readiness check | **not cited yet**; staged as research-13-banana-native-link18 |
| P8. Log digest and issue bot | **not cited yet**; staged as XED6 |
| P9. Pinned upstream + patch files + verified archives | **not cited yet**; staged as XED7, XED8 |
| P10. Update channels, pack export/import, save backup before update | D18.4 |
| P11. Memory patterns: placed mapping, fd aliasing, file-backed pools, RAM saver | **not cited yet**; staged as XED10, XED11, XED9 |
| P12. Developer switches through a file | D4.31 |
| P13. Engine selection per game ("Auto") | D4.32 |
| P14. AI-written code, hand-tested | D18.1 |

### design-patterns-and-engines/02-engines.md

- **Title:** 02 · The engines
- **Labels used:** [doc] [report] [inferred] [lead]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| GameNative (Winlator lineage) | D4.24, M17.12 |
| Winlator forks, GameHub | D4.24 |
| Banana Native (and family) | D4.24, D18.1, D18.11 |
| Dolphin for Android | D4.25, D19.39, M19.10 |
| Native ports | D19.45, D19.50 |
| Streaming | **not cited yet** |

### design-patterns-and-engines/03-launcher-and-android.md

- **Title:** 03 · Launcher architecture and Android mechanics
- **Labels used:** [doc] [inferred] [lead]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| Prior art | D4.25 |
| Android mechanics | (by its parent section) |
| Cross-app levers without root (through Shizuku or wireless adb) | D7.28 |

### design-patterns-and-engines/04-contract-profiles-day-one.md

- **Title:** 04 · Control contract, profile schema, day-one strategy
- **Labels used:** [F7] [doc] [inferred] [lead]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| Contract f7.launch@1 | D4.26, M4.3 |
| Status f7.status@1 | D4.27 |
| Profile schema (one manifest → engine-native files) | (by its parent section) |
| Day-one strategy | (by its parent section) |
| Update management | D4.29 |

### design-patterns-and-engines/05-shared-services.md

- **Title:** 05 · Shared services
- **Labels used:** [doc] [vendor] [inferred] [lead]
- **Cited as a whole by:** no line

### design-patterns-and-engines/06-licensing-and-legal.md

- **Title:** 06 · Licensing and legal
- **Labels used:** [doc] [vendor] [inferred]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| 1. Why Banana Native's translator, and the app, are GPL-3.0-or-later | D4.23, M4.4, D18.37, D18.38, D18.48 |
| 2. What it means for Banana Native F7 | D4.23, D18.39 |
| 3. The shell's licence | D4.22 |
| Compliance checklist | M18.9 |
| 4. Legal exposure | D18.40 |

### design-patterns-and-engines/07-bleeding-edge.md

- **Title:** 07 · Bleeding edge (October–December 2026)
- **Labels used:** [doc] [report] [lead]
- **Cited as a whole by:** no line

### design-patterns-and-engines/08-roadmap.md

- **Title:** 08 · Roadmap (build or patch, within the decisions)
- **Labels used:** none
- **Cited as a whole by:** no line

### design-patterns-and-engines/README.md

- **Title:** Report 13, part 2 (Claude research): Banana Native's design patterns, the engines, and a thin launcher on top
- **Labels used:** [F7] [8E] [other] [doc] [vendor] [report] [inferred] [lead]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| Bottom line | D4.21, D4.24, M4.1 |
| What changed since report 13 (all checked 2 Dec 2026) | D18.1, D18.10 |
| What to do next, in order | D4.33, M18.10 |
| Files | **not cited yet** |
| Caveats | **not cited yet**; staged as research-13-banana-native-link18 |

### design-patterns-and-engines/sources.md

- **Title:** Design-patterns study: sources
- **Labels used:** [report] [lead]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| Banana Native, nxnative and forks | **not cited yet**; staged as JRD5 |
| Hokkaido and Peanuts Native | **not cited yet** |
| GameNative, GameHub, Winlator | **not cited yet**; staged as research-13-banana-native-link16 |
| Front ends and launch rules | **not cited yet** |
| Native ports | **not cited yet**; staged as research-13-banana-native-link2 |
| Android platform and Game Mode | **not cited yet**; staged as TMD2 |
| Drivers and frame generation | **not cited yet** |
| Ryujinx licence history | **not cited yet** |

### sources.md

- **Title:** Report 13: sources
- **Labels used:** none
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| Banana Native and its lineage | **not cited yet**; staged as JRD1 |
| GPU drivers | **not cited yet** |
| The Fold 7: hardware, stress tests, firmware, bootloader | **not cited yet**; staged as JQD1 |
| Cooling | **not cited yet** |
| Other engines and titles | **not cited yet**; staged as JTD1 |
