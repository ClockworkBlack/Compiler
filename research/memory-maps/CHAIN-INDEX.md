# Chain index: research/memory-maps

Written by `python3 kit/f7.py chain index --write`; do not edit by hand. It maps this folder's research onto the chain of thought (`chain/`): for each file its sections and the chain lines that cite them. "not cited yet" marks a section no line cites, itself, above it or inside it: what is left to check and fold in (a fact may still be in the chain through another section or file). Look a line up with `python3 kit/f7.py chain show ID`; read a cited section with `chain read ID`; list a file's lines with `chain sources FILE [SECTION]`.

- Files: 9; cited by the chain: 4; not cited: 5.
- Sections: 37; in the chain: 25; not cited yet: 12.
- The same list for a program, `CHAIN-QUEUE.json` (`python3 kit/f7.py chain queue research/memory-maps`): 0 ready to fold in, 0 need a label first, 9 staged in `chain-inbox/` (read, waiting to be folded in), 3 hold nothing to fold in.
- Labels: [F7] this phone's own logs, [F7-other] another person's Fold 7 (saying whose), [8E] another Snapdragon 8 Elite device (not a Fold 7), [other] other hardware, [doc] source or documentation, [vendor], [report], [inferred], [lead].

## Files no chain line cites

- `README.md`: Memory maps: what fills them, and the Fold 7's limit
- `facts.json`: JSON object: `schema`, `topic`, `title`, `updated`, `phone`, `how_to_read`, `labels`, `statuses`, `sources`, `facts`
- `results/2026-12-03-maplimit-github-runner.txt`: Text, 32 lines; first: f7-maplimit in the Kit tests workflow on GitHub's runner (ubuntu-latest, x86-64), 3 Decemb
- `results/2026-12-03-maplimit-linux-test-machine.txt`: Text, 52 lines; first: f7-maplimit on this repository's Linux test machine (a cloud VM, x86-64), 3 December 2026.
- `sources.md`: Sources

## Files

### 01-why-the-maps-fill.md

- **Title:** 01 Why the maps fill
- **Labels used:** [F7] [8E] [other] [doc] [report] [inferred]
- **Cited as a whole by:** D18.86, D18.87

| Section | Chain lines |
|---|---|
| In short | (the file as a whole) |
| 1. What the kernel counts | (the file as a whole) |
| 2. When two neighbours merge | (the file as a whole) |
| 3. The driver's host blocks: the 2.6 figure | (the file as a whole) |
| 4. The fix the F7 build carries: the driver arena | (the file as a whole) |
| 5. What fills the maps on the Fold 7 with the arena | (the file as a whole) |
| 6. What each part costs, and what removes it | (the file as a whole) |

### 02-the-fold-7-limit.md

- **Title:** 02 The Fold 7's limit
- **Labels used:** [F7] [8E] [other] [doc] [inferred] [lead]
- **Cited as a whole by:** D10.118, D10.119

| Section | Chain lines |
|---|---|
| The answer | (the file as a whole) |
| 1. Where 65,530 comes from | (the file as a whole) |
| 2. Who may change it on Android | (the file as a whole) |
| 3. Why nobody can read it | (the file as a whole) |
| 4. Lines that are not maps | (the file as a whole) |
| 5. What happens at the limit | (the file as a whole) |
| 6. How to measure it: f7-maplimit | (the file as a whole) |
| 7. What could change it | (the file as a whole) |

### 03-the-fold-7-map-budget.md

- **Title:** 03 The Fold 7's map budget
- **Labels used:** [F7] [8E] [inferred]
- **Cited as a whole by:** D18.85

| Section | Chain lines |
|---|---|
| 1. The six readings | (the file as a whole) |
| 2. What the 31,694 lines were at the end | (the file as a whole) |
| 3. What each new thing costs, on this phone | (the file as a whole) |
| 4. The other Fold 7 sessions of 1 December | (the file as a whole) |
| 5. The same game on other phones | (the file as a whole) |
| 6. What the remaining space buys | (the file as a whole) |

### 04-what-to-watch-and-measure.md

- **Title:** 04 What to watch and measure
- **Labels used:** [F7] [8E] [inferred]
- **Cited as a whole by:** D18.86, D18.87

| Section | Chain lines |
|---|---|
| 1. After every session: read the log | (the file as a whole) |
| 2. Once: measure the limit (about 5 minutes) | (the file as a whole) |
| 3. Tests that would settle the open questions | (the file as a whole) |
| 4. What does not work without root | (the file as a whole) |

### README.md

- **Title:** Memory maps: what fills them, and the Fold 7's limit
- **Labels used:** [F7] [F7-other] [8E] [other] [doc] [vendor] [report] [inferred] [lead]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| The answer | **not cited yet**; staged as YPD7 |
| What to do | **not cited yet**; staged as YPD14 |
| Files | **not cited yet** |
| How this folder fits the repository | **not cited yet**; staged as YPD16 |

### facts.json

- **Title:** JSON object: `schema`, `topic`, `title`, `updated`, `phone`, `how_to_read`, `labels`, `statuses`, `sources`, `facts`
- **Labels used:** [F7] [8E] [other] [doc] [vendor] [report] [inferred] [lead]
- **Cited as a whole by:** no line

### results/2026-12-03-maplimit-github-runner.txt

- **Title:** Text, 32 lines; first: f7-maplimit in the Kit tests workflow on GitHub's runner (ubuntu-latest, x86-64), 3 Decemb
- **Labels used:** none
- **Cited as a whole by:** no line

### results/2026-12-03-maplimit-linux-test-machine.txt

- **Title:** Text, 52 lines; first: f7-maplimit on this repository's Linux test machine (a cloud VM, x86-64), 3 December 2026.
- **Labels used:** none
- **Cited as a whole by:** no line

### sources.md

- **Title:** Sources
- **Labels used:** [F7] [8E] [other] [doc] [report]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| The owner's phone [F7] | **not cited yet**; staged as YPD3 |
| Test machines [other] | **not cited yet**; staged as NGD1, NGD2 |
| Linux and Android's kernel [doc] | **not cited yet**; staged as NFD3 |
| Android's policy and startup [doc] | **not cited yet**; staged as YPD9 |
| Android's allocator, Scudo [doc] | **not cited yet**; staged as NFD4 |
| Vulkan [doc] | **not cited yet** |
| Banana Native upstream [doc], [8E], [report] | **not cited yet**; staged as YOD1, YOD2 |
| This repository's earlier work | **not cited yet** |
