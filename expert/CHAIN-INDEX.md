# Chain index: expert

Written by `python3 kit/f7.py chain index --write`; do not edit by hand. It maps this folder's research onto the chain of thought (`chain/`): for each file its sections and the chain lines that cite them. "not cited yet" marks a section no line cites, itself, above it or inside it: what is left to check and fold in (a fact may still be in the chain through another section or file). Look a line up with `python3 kit/f7.py chain show ID`; read a cited section with `chain read ID`; list a file's lines with `chain sources FILE [SECTION]`.

- Files: 7; cited by the chain: 0; not cited: 7.
- Sections: 41; in the chain: 0; not cited yet: 41.
- The same list for a program, `CHAIN-QUEUE.json` (`python3 kit/f7.py chain queue expert`): 0 ready to fold in, 0 need a label first, 39 staged in `chain-inbox/` (read, waiting to be folded in), 2 hold nothing to fold in.
- Labels: [F7] this phone's own logs, [F7-other] another person's Fold 7 (saying whose), [8E] another Snapdragon 8 Elite device (not a Fold 7), [other] other hardware, [doc] source or documentation, [vendor], [report], [inferred], [lead].
- This index covers the files directly in this folder; each subfolder has its own.

## Files no chain line cites

- `00-ai-rules.md`: What an AI may do in Mesa, FEX, DXVK and Dolphin
- `01-stack-on-the-fold7.md`: How the four projects meet on the owner's phone
- `CHANGELOG.md`: Changes to the expert files
- `CONVENTIONS.md`: How the expert files are written
- `README.md`: Expert notes on Mesa, FEX, DXVK and Dolphin
- `REFRESH.md`: Keeping the expert files current
- `pins.json`: JSON object: `_comment`, `verified_on`, `projects`

## Files

### 00-ai-rules.md

- **Title:** What an AI may do in Mesa, FEX, DXVK and Dolphin
- **Labels used:** [lead]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| 1. The model in one screen | **not cited yet**; staged as QFD1, QFD2, QFD3, QFD4 … |
| Mesa | **not cited yet**; staged as QFD1, QFD2, QFD3, QFD4 … |
| FEX | **not cited yet**; staged as QFD1, QFD2, QFD3, QFD4 … |
| DXVK | **not cited yet**; staged as QFD1, QFD2, QFD3, QFD4 … |
| Dolphin | **not cited yet**; staged as QFD1, QFD2, QFD3, QFD4 … |
| This repository's own rules still apply | **not cited yet**; staged as QFD1, QFD2, QFD3, QFD4 … |
| Writing a patch here without breaking a rule there | **not cited yet**; staged as QFD1, QFD2, QFD3, QFD4 … |
| How to check | **not cited yet**; staged as QFD1, QFD2, QFD3, QFD4 … |
| Not covered | **not cited yet**; staged as QFD1, QFD2, QFD3, QFD4 … |

### 01-stack-on-the-fold7.md

- **Title:** How the four projects meet on the owner's phone
- **Labels used:** [F7] [inferred] [lead]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| 1. The model in one screen | **not cited yet**; staged as QDD1 |
| 2. Map | **not cited yet**; staged as expert-link14-01 |
| 3. Who translates what on the Windows path | **not cited yet**; staged as QED1, QED2, QED3, QED4 … |
| 4. How a setting reaches each layer | **not cited yet**; staged as QDD1, QDD2, QDD3, QDD4 … |
| 5. FEX sets a Turnip option for you | **not cited yet**; staged as QED10, QED11, QED7, QED8 … |
| 6. The GPU, as each project sees it | **not cited yet**; staged as QDD10, QDD11, QDD12, QDD13 … |
| 7. What DXVK at the pin needs from the driver | **not cited yet**; staged as QFD10, QFD11, QFD12, QFD6 … |
| 8. Turnip's debug flags in the container | **not cited yet**; staged as QDD15, QDD16, QDD17 |
| 9. Which file to read for a symptom | **not cited yet**; staged as expert-link12-01 |
| Invariants | **not cited yet**; staged as QDD1 |
| Pitfalls | **not cited yet**; staged as QDD1 |
| How to check | **not cited yet**; staged as JMD1 |
| In flux at the pin | **not cited yet**; staged as JMD2 |
| Terms | **not cited yet**; staged as expert-link13-01 |
| Not covered | **not cited yet**; staged as QFD11 |

### CHANGELOG.md

- **Title:** Changes to the expert files
- **Labels used:** [F7] [inferred] [lead]
- **Cited as a whole by:** no line

### CONVENTIONS.md

- **Title:** How the expert files are written
- **Labels used:** [F7] [other] [doc] [inferred] [lead]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| 1. Who reads these files | **not cited yet**; staged as expert-nolink |
| 2. Rules of evidence | **not cited yet**; staged as QCD1, QCD2, QCD3, QCD4 … |
| 3. The shape of a file | **not cited yet**; staged as QCD1 |
| 4. Anchors, and the checker | **not cited yet**; staged as QCD5 |
| 5. Writing for an AI reader | **not cited yet**; staged as JKD1 |
| 6. Never in these files | **not cited yet**; staged as QCD7, QCD8 |
| 7. Dolphin: one extra rule | **not cited yet**; staged as QMD6 |
| 8. Keeping the files current | **not cited yet**; staged as expert-nolink |

### README.md

- **Title:** Expert notes on Mesa, FEX, DXVK and Dolphin
- **Labels used:** none
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| What Claude may do in each project | **not cited yet**; staged as QFD1 |
| How it stays correct | **not cited yet**; staged as JND1 |
| For an AI session: start here | **not cited yet**; staged as QCD5 |

### REFRESH.md

- **Title:** Keeping the expert files current
- **Labels used:** none
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| 1. The model in one screen | **not cited yet**; staged as expert-nolink |
| 2. Steps | **not cited yet**; staged as expert-nolink |
| 3. What goes stale first | **not cited yet**; staged as WMD1 |
| 4. Doing a large refresh with several agents | **not cited yet**; staged as expert-nolink |
| How to check | **not cited yet** |
| Not covered | **not cited yet** |

### pins.json

- **Title:** JSON object: `_comment`, `verified_on`, `projects`
- **Labels used:** none
- **Cited as a whole by:** no line
