# Chain index: kit/wine

Written by `python3 kit/f7.py chain index --write`; do not edit by hand. It maps this folder's research onto the chain of thought (`chain/`): for each file its sections and the chain lines that cite them. "not cited yet" marks a section no line cites, itself, above it or inside it: what is left to check and fold in (a fact may still be in the chain through another section or file). Look a line up with `python3 kit/f7.py chain show ID`; read a cited section with `chain read ID`; list a file's lines with `chain sources FILE [SECTION]`.

- Files: 11; cited by the chain: 4; not cited: 7.
- Sections: 64; in the chain: 18; not cited yet: 46.
- The same list for a program, `CHAIN-QUEUE.json` (`python3 kit/f7.py chain queue kit/wine`): 10 ready to fold in, 34 need a label first, 2 hold nothing to fold in.
- Labels: [F7] this phone's own logs, [8E] another Snapdragon 8 Elite device, [other] other hardware, [doc] source or documentation, [vendor], [report], [inferred], [lead].

## Files no chain line cites

- `INSTALLER-BACKGROUND-AND-STOPPED.md`: The install that froze behind the share sheet, and installing in the background: the fourth brief, checked and built (13 Dec 2026)
- `INSTALLER-HANG.md`: The install that stood at 0.0 %: the proposed fix, checked and improved (13 Dec 2026)
- `INSTALLER-PICK-UP-WHERE-IT-STOPPED.md`: Picking the setup up where it stopped, at the exact byte (13 Dec 2026, updated 14 Dec: 7028)
- `INSTALLER-SPEED.md`: The install that unpacked at half a megabyte a second: the second brief, checked and built (13 Dec 2026)
- `INSTALLER-UNPLUG-AND-RESUME.md`: Picking a setup up again after a stop or a lost drive: what can be built, and what cannot (13 Dec 2026)
- `INSTALLER-USB-AND-MEMORY.md`: The install that failed in four seconds, and installing from a USB drive: the third brief, checked and built (13 Dec 2026)
- `tools/setupprobe/README.md`: f7setupprobe: will a repacked installer hang here? Two minutes instead of two hours

## Files

### ENHANCED.md

- **Title:** GTA V Enhanced on the Fold 7 (DirectX 12)
- **Labels used:** none
- **Cited as a whole by:** D16.27

| Section | Chain lines |
|---|---|
| What is known | D17.13 |
| What this kit adds for it | D8.41 |
| Step 1: install Wine 7014 | (the file as a whole) |
| Step 2: run the probe (about 10 minutes, no download) | D17.15 |
| · Device result, 2 December 2026, 15:38 (Fold 7, Wine 7014, first probe run) | D8.27, D13.12, D15.31, D17.11 |
| Step 3: download Enhanced | (the file as a whole) |
| Step 4: set Enhanced's container | (the file as a whole) |
| Step 5: play | M15.6, D17.33 |
| What to send after a run | D15.42 |
| Afterwards: Legacy once more | D8.42 |

### INSTALLER-BACKGROUND-AND-STOPPED.md

- **Title:** The install that froze behind the share sheet, and installing in the background: the fourth brief, checked and built (13 Dec 2026)
- **Labels used:** [F7] [doc] [report] [inferred]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| What to do on the phone | **not cited yet** |
| What good looks like in the trace | **not cited yet** |
| Each point of the brief, and what became of it | **not cited yet** |
| The owner's own emulator options: F7_INSTALLER_FEX | **not cited yet** |
| Installing in the background: what is known | **not cited yet** |
| A lead, not a plan | **not cited yet** |
| What was checked, and how | **not cited yet** |
| The build | **not cited yet** |

### INSTALLER-HANG.md

- **Title:** The install that stood at 0.0 %: the proposed fix, checked and improved (13 Dec 2026)
- **Labels used:** [inferred] [lead]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| What to do on the phone | **not cited yet** |
| Each point of the request, and what became of it | **not cited yet** |
| How the stop works | **not cited yet** |
| What is inferred, and how sure | **not cited yet** |
| The task, rewritten | **not cited yet** |
| Sources | **not cited yet** |

### INSTALLER-PICK-UP-WHERE-IT-STOPPED.md

- **Title:** Picking the setup up where it stopped, at the exact byte (13 Dec 2026, updated 14 Dec: 7028)
- **Labels used:** [F7] [other] [doc] [inferred] [lead]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| What to do on the phone | **not cited yet** |
| Reading the Resume line | **not cited yet** |
| What good looks like in the trace and the summary | **not cited yet** |
| The limits, plainly | **not cited yet** |
| What was checked, and how | **not cited yet** |
| The builds | **not cited yet** |

### INSTALLER-SPEED.md

- **Title:** The install that unpacked at half a megabyte a second: the second brief, checked and built (13 Dec 2026)
- **Labels used:** [other] [doc]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| What to do on the phone | **not cited yet** |
| Each point of the brief, and what became of it | **not cited yet** |
| Why it was slow: what is known and what is inferred | **not cited yet** |
| What was checked, and how | **not cited yet** |
| Sources | **not cited yet** |

### INSTALLER-UNPLUG-AND-RESUME.md

- **Title:** Picking a setup up again after a stop or a lost drive: what can be built, and what cannot (13 Dec 2026)
- **Labels used:** [other] [doc]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| What each kind of stop means now | **not cited yet** |
| Why a stopped setup cannot carry on | **not cited yet** |
| What to do on the phone | **not cited yet** |
| What good looks like in the trace | **not cited yet** |
| The limits, plainly | **not cited yet** |
| What was checked, and how | **not cited yet** |
| The builds | **not cited yet** |

### INSTALLER-USB-AND-MEMORY.md

- **Title:** The install that failed in four seconds, and installing from a USB drive: the third brief, checked and built (13 Dec 2026)
- **Labels used:** [doc] [inferred]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| What to do on the phone | **not cited yet** |
| Each point of the brief, and what became of it | **not cited yet** |
| The USB drive: what is known | **not cited yet** |
| What was checked, and how | **not cited yet** |
| The builds | **not cited yet** |

### README.md

- **Title:** F7 Wine: GameNative's Proton 11.0-2 arm64ec with the kit's patches
- **Labels used:** [F7] [doc] [inferred]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| Get the package | (by its parent section) |
| Install and switch GTA V's container to it | (by its parent section) |
| See what happens | (by its parent section) |
| Reading the result | (by its parent section) |
| Device results | D8.39, D8.41, D8.43, M13.15 |
| Undo | (by its parent section) |
| Changing the patches | (by its parent section) |

### results/2026-12-02-d3d12-probe-1.txt

- **Title:** Text, 86 lines; first: f7d3d12probe 1, 2026-12-02 15:38
- **Labels used:** none
- **Cited as a whole by:** D2.9, D2.19, D8.13, D8.23, D8.27, D11.47, D13.12, D14.15, D15.5, D15.34, M15.5, D16.27, D17.10

### tools/d3d12probe/README.md

- **Title:** f7d3d12probe: what DirectX 12 a container really offers
- **Labels used:** none
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| Get it | **not cited yet** |
| Run it in GameNative | **not cited yet** |
| The game's own memory used by the GPU (version 3, 16 Dec) | **not cited yet** |
| Reading the summary | D15.4, M15.4 |
| How it is built | **not cited yet** |

### tools/setupprobe/README.md

- **Title:** f7setupprobe: will a repacked installer hang here? Two minutes instead of two hours
- **Labels used:** none
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| Get it | **not cited yet** |
| Run it in GameNative F7 | **not cited yet** |
| Reading the summary | **not cited yet** |
| What it showed on a desktop computer (13 Dec 2026) | **not cited yet** |
| How it is built | **not cited yet** |
