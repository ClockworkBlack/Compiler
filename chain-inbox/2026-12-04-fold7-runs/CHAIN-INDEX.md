# Chain index: chain-inbox/2026-12-04-fold7-runs

Written by `python3 kit/f7.py chain index --write`; do not edit by hand. It maps this folder's research onto the chain of thought (`chain/`): for each file its sections and the chain lines that cite them. "not cited yet" marks a section no line cites, itself, above it or inside it: what is left to check and fold in (a fact may still be in the chain through another section or file). Look a line up with `python3 kit/f7.py chain show ID`; read a cited section with `chain read ID`; list a file's lines with `chain sources FILE [SECTION]`.

- Files: 7; cited by the chain: 5; not cited: 2.
- Sections: 14; in the chain: 6; not cited yet: 8.
- The same list for a program, `CHAIN-QUEUE.json` (`python3 kit/f7.py chain queue chain-inbox/2026-12-04-fold7-runs`): 0 ready to fold in, 0 need a label first, 0 staged in `chain-inbox/` (read, waiting to be folded in), 8 hold nothing to fold in.
- Labels: [F7] this phone's own logs, [F7-other] another person's Fold 7 (saying whose), [8E] another Snapdragon 8 Elite device (not a Fold 7), [other] other hardware, [doc] source or documentation, [vendor], [report], [inferred], [lead].

## Files no chain line cites

- `README.md`: Fold 7 runs of 3–4 December 2026, staged for the chain
- `logic-and-conclusions.md`: Logic, conclusions and what they change in the chain

## Files

### README.md

- **Title:** Fold 7 runs of 3–4 December 2026, staged for the chain
- **Labels used:** [F7] [F7-other] [vendor] [inferred]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| Why a staging folder | **not cited yet** |
| Files | **not cited yet** |
| Staged twice (checked 4 Dec) | **not cited yet** |
| Labels | **not cited yet** |
| The evening in five lines | **not cited yet** |

### charging-events.tsv

- **Title:** Table (tab-separated), 18 lines; first: local_time	level_pct	status	ac	voltage_mv	battery_c	current_avg_ua	note
- **Labels used:** none
- **Cited as a whole by:** D5.65, D5.66, D5.67, D5.68, D5.88, D5.180, D7.41, D20.7, D20.8, D20.12, D24.6, D24.7

### data.md

- **Title:** Data: the Fold 7 sittings of 3 and 4 December 2026
- **Labels used:** [F7] [vendor]
- **Cited as a whole by:** D20.66, D20.69, D20.77, D22.3, D22.74, D23.12, D45.14, D45.16, M45.2

| Section | Chain lines |
|---|---|
| The phone's own heat table and platform | D22.22, D24.1, M24.1 |
| The clocks against headroom, at thermal status 0 | D22.1, D24.3, D24.4 |
| Warm-up, charging and rest | D24.6 |
| Run A: bare phone, 1 December settings (Draw distance Auto, Keep cave walls on, cap 30 then 20) | D24.13 |
| Run E: as run A, plus the Black Shark Magnetic Cooler 6 Pro | D24.23 |
| Other | D24.25, D24.26, D24.27 |

### logic-and-conclusions.md

- **Title:** Logic, conclusions and what they change in the chain
- **Labels used:** none
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| Logic | **not cited yet** |
| Conclusions | **not cited yet** |
| What this changes in the chain (for the session that merges it) | **not cited yet** |

### open.md

- **Title:** Open items after the 4 December runs
- **Labels used:** none
- **Cited as a whole by:** D45.16

### readings.tsv

- **Title:** Table (tab-separated), 9 lines; first: id	local_time	context	source	thermal	skin_c	headroom	battery_c	battery_pct	plugged	room_c	
- **Labels used:** none
- **Cited as a whole by:** D5.60, D5.69, D5.70, D5.71, D5.84, D5.85, D5.98, D5.100, D5.119, D5.144, D5.159, D5.160, D5.180, D20.41, D24.8, D24.9, D24.15, D24.17, D24.22, D24.23

### timeline.tsv

- **Title:** Table (tab-separated), 977 lines; first: run	log_line	clock	thermal	headroom	fps	draws	gpu_ms_p50	span_ms_p50	recording_ms	replay_c
- **Labels used:** none
- **Cited as a whole by:** D5.61, D5.62, D5.63, D5.64, D5.71, D5.73, D5.74, D5.75, D5.76, D5.77, D5.78, D5.79, D5.80, D5.81, D5.91, D5.92, D5.93, D5.94, D5.95, D5.96, D5.105, D5.106, D5.119, D5.123, D5.129, D5.158, D5.161, D5.165, D5.166, D5.179, D5.182, D5.185, D7.47, D11.74, D11.75, D11.76, D11.81, D20.24, D20.35, D20.36, D20.37, D20.38, D20.39, D20.73, D24.3, D24.4, D24.9, D24.11, D24.12, D24.19, D24.20, M45.1
