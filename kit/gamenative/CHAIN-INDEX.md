# Chain index: kit/gamenative

Written by `python3 kit/f7.py chain index --write`; do not edit by hand. It maps this folder's research onto the chain of thought (`chain/`): for each file its sections and the chain lines that cite them. "not cited yet" marks a section no line cites, itself, above it or inside it: what is left to check and fold in (a fact may still be in the chain through another section or file). Look a line up with `python3 kit/f7.py chain show ID`; read a cited section with `chain read ID`; list a file's lines with `chain sources FILE [SECTION]`.

- Files: 4; cited by the chain: 3; not cited: 1.
- Sections: 19; in the chain: 15; not cited yet: 4.
- The same list for a program, `CHAIN-QUEUE.json` (`python3 kit/f7.py chain queue kit/gamenative`): 0 ready to fold in, 3 need a label first, 1 staged in `chain-inbox/` (read, waiting to be folded in), 0 hold nothing to fold in.
- Labels: [F7] this phone's own logs, [F7-other] another person's Fold 7 (saying whose), [8E] another Snapdragon 8 Elite device (not a Fold 7), [other] other hardware, [doc] source or documentation, [vendor], [report], [inferred], [lead].

## Files no chain line cites

- `ci/SOURCE.md`: GameNative F7: where this APK's source is

## Files

### FULL-STEAM.md

- **Title:** GTA V Legacy: start it once through Valve's full Steam client, on the phone
- **Labels used:** none
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| Be clear about the odds first | D8.31 |
| What the logging run showed (Fold 7, 2 December) | D8.28, D8.29, D8.30, D8.33, M8.1, D16.41 |
| Two ways past it | M8.2 |
| · A. No build: wait longer (tried 3 December: stuck) | D8.32 |
| · C. No build: let Valve's client update itself (next, about 15 minutes) | D8.33, D8.34, D8.35 |
| · B. The build: GameNative patch 0005 | D8.36, D8.37, M16.7 |
| The one-time start (C or B) | D8.38 |

### README.md

- **Title:** GameNative patches (F7 build)
- **Labels used:** none
- **Cited as a whole by:** D4.17, D4.36, D8.50

| Section | Chain lines |
|---|---|
| How they were checked | D4.36, D16.34, D16.37, D16.38, D16.58 |
| Build | (by its parent section) |
| Before installing | D16.40 |
| GTA V Legacy: "Activation Required" | D1.21, D8.37, D8.38, D8.39, D8.62, D8.63, D8.64, M8.4 |
| Upstreaming | (by its parent section) |
| Downloads in the background: patch 0006 | (by its parent section) |

### ci/SOURCE.md

- **Title:** GameNative F7: where this APK's source is
- **Labels used:** none
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| What it was built from | **not cited yet** |
| The archives | **not cited yet** |
| To build it again | **not cited yet** |

### upstream-report-gta5-activation.md

- **Title:** Reports for GameNative: Rockstar's own launcher under the arm64ec Proton, and "Activation Required" for GTA V Legacy
- **Labels used:** none
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| Issue A | D8.62, D8.63, D13.290 |
| Issue B | D8.64, D8.66, D16.84, D16.85 |
| Related, same device (not part of either issue) | **not cited yet**; staged as kit-gamenative-link16 |
