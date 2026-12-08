# Chain index: kit/manifests

Written by `python3 kit/f7.py chain index --write`; do not edit by hand. It maps this folder's research onto the chain of thought (`chain/`): for each file its sections and the chain lines that cite them. "not cited yet" marks a section no line cites, itself, above it or inside it: what is left to check and fold in (a fact may still be in the chain through another section or file). Look a line up with `python3 kit/f7.py chain show ID`; read a cited section with `chain read ID`; list a file's lines with `chain sources FILE [SECTION]`.

- Files: 12; cited by the chain: 5; not cited: 7.
- Sections: 0; in the chain: 0; not cited yet: 0.
- The same list for a program, none here: 0 ready to fold in, 0 need a label first, 0 staged in `chain-inbox/` (read, waiting to be folded in), 0 hold nothing to fold in.
- Labels: [F7] this phone's own logs, [F7-other] another person's Fold 7 (saying whose), [8E] another Snapdragon 8 Elite device (not a Fold 7), [other] other hardware, [doc] source or documentation, [vendor], [report], [inferred], [lead].

## Files no chain line cites

- `gtav-enhanced.json`: JSON object: `schema`, `id`, `title`, `category`, `status`, `user_supplied`, `paths`, `ab_tests`, `targets`, `known_issues`, `evidence`, `results`
- `templates/gamenative-arm64.json`: JSON object: `schema`, `id`, `title`, `template`, `category`, `paths`, `known_issues`, `ab_tests`, `targets`, `results`
- `templates/gamenative-x64.json`: JSON object: `schema`, `id`, `title`, `template`, `category`, `paths`, `ab_tests`, `targets`, `evidence`, `results`
- `templates/linux-arm64.json`: JSON object: `schema`, `id`, `title`, `template`, `category`, `paths`, `known_issues`, `targets`, `results`
- `templates/native-apk.json`: JSON object: `schema`, `id`, `title`, `template`, `category`, `paths`, `checks`, `targets`, `results`
- `templates/stream.json`: JSON object: `schema`, `id`, `title`, `template`, `category`, `paths`, `targets`, `results`
- `templates/switch2-runner.json`: JSON object: `schema`, `id`, `title`, `template`, `category`, `paths`, `observability`, `known_issues`, `ab_tests`, `targets`, `results`

## Files

### gtav-enhanced.json

- **Title:** JSON object: `schema`, `id`, `title`, `category`, `status`, `user_supplied`, `paths`, `ab_tests`, `targets`, `known_issues`, `evidence`, `results`
- **Labels used:** none
- **Cited as a whole by:** no line

### gtav-legacy.json

- **Title:** JSON object: `schema`, `id`, `title`, `category`, `status`, `user_supplied`, `paths`, `ab_tests`, `targets`, `known_issues`, `evidence`, `results`
- **Labels used:** none
- **Cited as a whole by:** M1.5, D7.31, D7.36, D8.47, D17.32

### nfl-street-reborn.json

- **Title:** JSON object: `schema`, `id`, `title`, `category`, `status`, `user_supplied`, `paths`, `ab_tests`, `targets`, `known_issues`, `observability`, `results`
- **Labels used:** none
- **Cited as a whole by:** D7.31, D19.41, D19.57

### oot-switch2.json

- **Title:** JSON object: `schema`, `id`, `title`, `category`, `status`, `user_supplied`, `paths`, `ab_tests`, `targets`, `known_issues`, `observability`, `evidence` …
- **Labels used:** [inferred]
- **Cited as a whole by:** D5.40, D5.41, D5.42, D5.55, D6.25, M6.1, D7.31, D10.15, D11.4, D11.5, D18.31, D18.32, D18.34, D18.42, D18.80, D18.397

### soh-oot-n64.json

- **Title:** JSON object: `schema`, `id`, `title`, `category`, `status`, `user_supplied`, `paths`, `targets`, `results`
- **Labels used:** none
- **Cited as a whole by:** D19.46

### templates/gamecube-dolphin.json

- **Title:** JSON object: `schema`, `id`, `title`, `template`, `category`, `paths`, `observability`, `ab_tests`, `targets`, `results`
- **Labels used:** none
- **Cited as a whole by:** D19.42, D19.57

### templates/gamenative-arm64.json

- **Title:** JSON object: `schema`, `id`, `title`, `template`, `category`, `paths`, `known_issues`, `ab_tests`, `targets`, `results`
- **Labels used:** none
- **Cited as a whole by:** no line

### templates/gamenative-x64.json

- **Title:** JSON object: `schema`, `id`, `title`, `template`, `category`, `paths`, `ab_tests`, `targets`, `evidence`, `results`
- **Labels used:** none
- **Cited as a whole by:** no line

### templates/linux-arm64.json

- **Title:** JSON object: `schema`, `id`, `title`, `template`, `category`, `paths`, `known_issues`, `targets`, `results`
- **Labels used:** none
- **Cited as a whole by:** no line

### templates/native-apk.json

- **Title:** JSON object: `schema`, `id`, `title`, `template`, `category`, `paths`, `checks`, `targets`, `results`
- **Labels used:** none
- **Cited as a whole by:** no line

### templates/stream.json

- **Title:** JSON object: `schema`, `id`, `title`, `template`, `category`, `paths`, `targets`, `results`
- **Labels used:** none
- **Cited as a whole by:** no line

### templates/switch2-runner.json

- **Title:** JSON object: `schema`, `id`, `title`, `template`, `category`, `paths`, `observability`, `known_issues`, `ab_tests`, `targets`, `results`
- **Labels used:** none
- **Cited as a whole by:** no line
