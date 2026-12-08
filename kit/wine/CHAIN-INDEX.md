# Chain index: kit/wine

Written by `python3 kit/f7.py chain index --write`; do not edit by hand. It maps this folder's research onto the chain of thought (`chain/`): for each file its sections and the chain lines that cite them. "not cited yet" marks a section no line cites, itself, above it or inside it: what is left to check and fold in (a fact may still be in the chain through another section or file). Look a line up with `python3 kit/f7.py chain show ID`; read a cited section with `chain read ID`; list a file's lines with `chain sources FILE [SECTION]`.

- Files: 4; cited by the chain: 4; not cited: 0.
- Sections: 21; in the chain: 18; not cited yet: 3.
- The same list for a program, `CHAIN-QUEUE.json` (`python3 kit/f7.py chain queue kit/wine`): 0 ready to fold in, 3 need a label first, 0 hold nothing to fold in.
- Labels: [F7] this phone's own logs, [8E] another Snapdragon 8 Elite device, [other] other hardware, [doc] source or documentation, [vendor], [report], [inferred], [lead].

## Files

### ENHANCED.md

- **Title:** GTA V Enhanced on the Fold 7 (DirectX 12)
- **Labels used:** [other] [report] [inferred]
- **Cited as a whole by:** D8.24, D16.27

| Section | Chain lines |
|---|---|
| What is known | D8.12, D17.13 |
| What this kit adds for it | D8.41 |
| Step 1: install Wine 7014 | (the file as a whole) |
| Step 2: run the probe (about 10 minutes, no download) | D17.15 |
| · Device result, 2 December 2026, 15:38 (Fold 7, Wine 7014, first probe run) | D8.27, D13.12, D15.5, D15.31, D17.11 |
| Step 3: download Enhanced | (the file as a whole) |
| Step 4: set Enhanced's container | (the file as a whole) |
| Step 5: play | M15.6, D17.33 |
| What to send after a run | D15.42 |
| Afterwards: Legacy once more | D8.42 |

### README.md

- **Title:** F7 Wine: GameNative's Proton 11.0-2 arm64ec with the kit's patches
- **Labels used:** none
- **Cited as a whole by:** D8.5, D8.7, D8.8

| Section | Chain lines |
|---|---|
| Get the package | (by its parent section) |
| Install and switch GTA V's container to it | D8.18 |
| See what happens | (by its parent section) |
| Reading the result | (by its parent section) |
| Device results | D8.6, D8.9, D8.15, D8.17, D8.19, D8.20, D8.25, D8.39, D8.41, D8.43, M13.15 |
| Undo | (by its parent section) |
| Changing the patches | (by its parent section) |

### results/2026-12-02-d3d12-probe-1.txt

- **Title:** Text, 86 lines; first: f7d3d12probe 1, 2026-12-02 15:38
- **Labels used:** none
- **Cited as a whole by:** D2.9, D2.19, D8.13, D8.23, D8.27, D11.47, D13.12, D14.15, D15.5, D15.34, M15.5, D16.27, D17.10, D17.51

### tools/d3d12probe/README.md

- **Title:** f7d3d12probe: what DirectX 12 a container really offers
- **Labels used:** none
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| Get it | **not cited yet** |
| Run it in GameNative | **not cited yet** |
| Reading the summary | D15.4, M15.4 |
| How it is built | **not cited yet** |
