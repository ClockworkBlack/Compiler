# Chain index: chain-inbox/2026-12-05-predictive-models

Written by `python3 kit/f7.py chain index --write`; do not edit by hand. It maps this folder's research onto the chain of thought (`chain/`): for each file its sections and the chain lines that cite them. "not cited yet" marks a section no line cites, itself, above it or inside it: what is left to check and fold in (a fact may still be in the chain through another section or file). Look a line up with `python3 kit/f7.py chain show ID`; read a cited section with `chain read ID`; list a file's lines with `chain sources FILE [SECTION]`.

- Files: 13; cited by the chain: 0; not cited: 13.
- Sections: 13; in the chain: 0; not cited yet: 13.
- The same list for a program, `CHAIN-QUEUE.json` (`python3 kit/f7.py chain queue chain-inbox/2026-12-05-predictive-models`): 0 ready to fold in, 0 need a label first, 0 staged in `chain-inbox/` (read, waiting to be folded in), 13 hold nothing to fold in.
- Labels: [F7] this phone's own logs, [F7-other] another person's Fold 7 (saying whose), [8E] another Snapdragon 8 Elite device (not a Fold 7), [other] other hardware, [doc] source or documentation, [vendor], [report], [inferred], [lead].

## Files no chain line cites

- `README.md`: 5 Dec: predictive models (frame time, heat, a scored record of predictions)
- `data.md`: Data: the predictive models (5 Dec)
- `frame-forecast.tsv`: Table (tab-separated), 53 lines; first: draws	gpu_mhz	gpu_ms	replay_ms	encoder_ms	overlap_ms	cpu_chain_ms	period_ms	period_lo90	pe
- `frame-model.json`: JSON object: `model`, `play_windows`, `scene_windows`, `scene_medians`, `cluster_use`, `parameters`, `derived`, `validation`
- `frame-validation.tsv`: Table (tab-separated), 48 lines; first: check	fitted_on	tested_on	n_windows	median_error_ms	mean_abs_error_ms	mean_abs_error_pct
- `logic-and-conclusions.md`: Logic and conclusions: the predictive models (5 Dec)
- `open.md`: Open items: the predictive models (5 Dec)
- `predictions.tsv`: Table (tab-separated), 53 lines; first: id	made	source	kind	quantity	unit	lo	hi	level	p	condition	status	observed	observed_source	
- `scores.tsv`: Table (tab-separated), 59 lines; first: id	kind	status	inside	miss_pct	winkler	brier
- `thermal-model.json`: JSON object: `model`, `b_off`, `status_lines_headroom`, `ensemble`, `anchor_factor`, `run_a_observed_s`, `cap_table`
- `thermal-validation.tsv`: Table (tab-separated), 40 lines; first: check	gamma	quantity	observed	predicted	unit
- `time-to-status.tsv`: Table (tab-separated), 25 lines; first: start_headroom	view	draws	cap_fps	s_to_status1_raw	s_to_status1	s1_lo	s1_hi	s_to_status2_r
- `windows.tsv`: Table (tab-separated), 1017 lines; first: run	cooler	log_line	t_s	window_s	frame	frames	thermal	headroom	fps	cap_fps	interval	interv

## Files

### README.md

- **Title:** 5 Dec: predictive models (frame time, heat, a scored record of predictions)
- **Labels used:** none
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| Files | **not cited yet** |
| For a program or an AI reading this | **not cited yet** |
| windows.tsv | **not cited yet** |
| Method | **not cited yet** |
| Where this overrules the 5 Dec expert pass | **not cited yet** |
| Checks | **not cited yet** |

### data.md

- **Title:** Data: the predictive models (5 Dec)
- **Labels used:** [F7]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| The frame | **not cited yet** |
| Heat | **not cited yet** |

### frame-forecast.tsv

- **Title:** Table (tab-separated), 53 lines; first: draws	gpu_mhz	gpu_ms	replay_ms	encoder_ms	overlap_ms	cpu_chain_ms	period_ms	period_lo90	pe
- **Labels used:** none
- **Cited as a whole by:** no line

### frame-model.json

- **Title:** JSON object: `model`, `play_windows`, `scene_windows`, `scene_medians`, `cluster_use`, `parameters`, `derived`, `validation`
- **Labels used:** none
- **Cited as a whole by:** no line

### frame-validation.tsv

- **Title:** Table (tab-separated), 48 lines; first: check	fitted_on	tested_on	n_windows	median_error_ms	mean_abs_error_ms	mean_abs_error_pct
- **Labels used:** none
- **Cited as a whole by:** no line

### logic-and-conclusions.md

- **Title:** Logic and conclusions: the predictive models (5 Dec)
- **Labels used:** [inferred]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| Logic: the frame-time model | **not cited yet** |
| Logic: the thermal model | **not cited yet** |
| Logic: the record of predictions | **not cited yet** |
| Conclusions | **not cited yet** |
| What this changes, when folded in | **not cited yet** |

### open.md

- **Title:** Open items: the predictive models (5 Dec)
- **Labels used:** none
- **Cited as a whole by:** no line

### predictions.tsv

- **Title:** Table (tab-separated), 53 lines; first: id	made	source	kind	quantity	unit	lo	hi	level	p	condition	status	observed	observed_source	
- **Labels used:** none
- **Cited as a whole by:** no line

### scores.tsv

- **Title:** Table (tab-separated), 59 lines; first: id	kind	status	inside	miss_pct	winkler	brier
- **Labels used:** none
- **Cited as a whole by:** no line

### thermal-model.json

- **Title:** JSON object: `model`, `b_off`, `status_lines_headroom`, `ensemble`, `anchor_factor`, `run_a_observed_s`, `cap_table`
- **Labels used:** none
- **Cited as a whole by:** no line

### thermal-validation.tsv

- **Title:** Table (tab-separated), 40 lines; first: check	gamma	quantity	observed	predicted	unit
- **Labels used:** none
- **Cited as a whole by:** no line

### time-to-status.tsv

- **Title:** Table (tab-separated), 25 lines; first: start_headroom	view	draws	cap_fps	s_to_status1_raw	s_to_status1	s1_lo	s1_hi	s_to_status2_r
- **Labels used:** none
- **Cited as a whole by:** no line

### windows.tsv

- **Title:** Table (tab-separated), 1017 lines; first: run	cooler	log_line	t_s	window_s	frame	frames	thermal	headroom	fps	cap_fps	interval	interv
- **Labels used:** none
- **Cited as a whole by:** no line
