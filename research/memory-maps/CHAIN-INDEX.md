# Chain index: research/memory-maps

Written by `python3 kit/f7.py chain index --write`; do not edit by hand. It maps this folder's research onto the chain of thought (`chain/`): for each file its sections and the chain lines that cite them. "not cited yet" marks a section no line cites, itself, above it or inside it: what is left to check and fold in (a fact may still be in the chain through another section or file). Look a line up with `python3 kit/f7.py chain show ID`; read a cited section with `chain read ID`; list a file's lines with `chain sources FILE [SECTION]`.

- Files: 9; cited by the chain: 5; not cited: 4.
- Sections: 37; in the chain: 29; not cited yet: 8.
- The same list for a program, `CHAIN-QUEUE.json` (`python3 kit/f7.py chain queue research/memory-maps`): 0 ready to fold in, 0 need a label first, 5 staged in `chain-inbox/` (read, waiting to be folded in), 3 hold nothing to fold in.
- Labels: [F7] this phone's own logs, [F7-other] another person's Fold 7 (saying whose), [8E] another Snapdragon 8 Elite device (not a Fold 7), [other] other hardware, [doc] source or documentation, [vendor], [report], [inferred], [lead].

## Files no chain line cites

- `README.md`: Memory maps: what fills them, and the Fold 7's limit
- `facts.json`: JSON object: `schema`, `topic`, `title`, `updated`, `phone`, `how_to_read`, `labels`, `statuses`, `sources`, `facts`
- `results/2026-12-03-maplimit-github-runner.txt`: Text, 32 lines; first: f7-maplimit in the Kit tests workflow on GitHub's runner (ubuntu-latest, x86-64), 3 Decemb
- `results/2026-12-03-maplimit-linux-test-machine.txt`: Text, 52 lines; first: f7-maplimit on this repository's Linux test machine (a cloud VM, x86-64), 3 December 2026.

## Files

### 01-why-the-maps-fill.md

- **Title:** 01 Why the maps fill
- **Labels used:** [F7] [8E] [other] [doc] [report] [inferred]
- **Cited as a whole by:** D18.86, D18.87

| Section | Chain lines |
|---|---|
| In short | D18.109 |
| 1. What the kernel counts | D10.158 |
| 2. When two neighbours merge | D10.291, D11.256, D11.257 |
| 3. The driver's host blocks: the 2.6 figure | D10.292, D10.293, D11.260, D18.237, D18.238, D18.314, D18.315 |
| 4. The fix the F7 build carries: the driver arena | D18.85, D18.110, D18.111, D18.313 |
| 5. What fills the maps on the Fold 7 with the arena | D11.261, D18.136, D18.157, D18.158, D18.159, D18.173, D18.174, D18.175, D18.176, D18.316 |
| 6. What each part costs, and what removes it | D18.112 |

### 02-the-fold-7-limit.md

- **Title:** 02 The Fold 7's limit
- **Labels used:** [F7] [8E] [other] [doc] [inferred] [lead]
- **Cited as a whole by:** D10.118, D10.119

| Section | Chain lines |
|---|---|
| The answer | (the file as a whole) |
| 1. Where 65,530 comes from | D10.135, D10.159 |
| 2. Who may change it on Android | D10.160 |
| 3. Why nobody can read it | D10.161 |
| 4. Lines that are not maps | D10.162, D10.163 |
| 5. What happens at the limit | D10.158, D18.113 |
| 6. How to measure it: f7-maplimit | D10.164 |
| 7. What could change it | (the file as a whole) |

### 03-the-fold-7-map-budget.md

- **Title:** 03 The Fold 7's map budget
- **Labels used:** [F7] [8E] [inferred]
- **Cited as a whole by:** D18.85, D18.99, D18.135

| Section | Chain lines |
|---|---|
| 1. The six readings | D10.176 |
| 2. What the 31,694 lines were at the end | D10.175 |
| 3. What each new thing costs, on this phone | D11.258, D11.259 |
| 4. The other Fold 7 sessions of 1 December | D18.114 |
| 5. The same game on other phones | (the file as a whole) |
| 6. What the remaining space buys | D18.317, D18.318, D18.319 |

### 04-what-to-watch-and-measure.md

- **Title:** 04 What to watch and measure
- **Labels used:** [F7] [8E] [inferred]
- **Cited as a whole by:** D18.86, D18.87

| Section | Chain lines |
|---|---|
| 1. After every session: read the log | D18.226, D18.227, D18.228, D18.229 |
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
| Test machines [other] | D10.296, D10.297, D10.298 |
| Linux and Android's kernel [doc] | D10.294 |
| Android's policy and startup [doc] | **not cited yet**; staged as YPD9 |
| Android's allocator, Scudo [doc] | D10.295 |
| Vulkan [doc] | **not cited yet** |
| Banana Native upstream [doc], [8E], [report] | D18.100, D18.101 |
| This repository's earlier work | **not cited yet** |
