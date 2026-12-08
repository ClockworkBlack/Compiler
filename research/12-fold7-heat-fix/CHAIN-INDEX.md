# Chain index: research/12-fold7-heat-fix

Written by `python3 kit/f7.py chain index --write`; do not edit by hand. It maps this folder's research onto the chain of thought (`chain/`): for each file its sections and the chain lines that cite them. "not cited yet" marks a section no line cites, itself, above it or inside it: what is left to check and fold in (a fact may still be in the chain through another section or file). Look a line up with `python3 kit/f7.py chain show ID`; read a cited section with `chain read ID`; list a file's lines with `chain sources FILE [SECTION]`.

- Files: 73; cited by the chain: 61; not cited: 12.
- Sections: 188; in the chain: 138; not cited yet: 50.
- The same list for a program, `CHAIN-QUEUE.json` (`python3 kit/f7.py chain queue research/12-fold7-heat-fix`): 6 ready to fold in, 5 need a label first, 33 staged in `chain-inbox/` (read, waiting to be folded in), 6 hold nothing to fold in.
- Labels: [F7] this phone's own logs, [F7-other] another person's Fold 7 (saying whose), [8E] another Snapdragon 8 Elite device (not a Fold 7), [other] other hardware, [doc] source or documentation, [vendor], [report], [inferred], [lead].

## Files no chain line cites

- `HANDOFF.md`: Handoff: report 12, fixing heat on the Fold 7
- `banana-f7/picks-line-pr710.tsv`: Table (tab-separated), 7 lines; first: # PR #710 (merged 30 Nov 2026, two days after v0.3.54; closes #683): the GPU clock floor i
- `evidence/README.md`: Evidence
- `logs/2026-12-02-162444-fold7-oot-hot-start-closed-for-memory.digest.txt`: Text, 15 lines; first: == log digest: 0400486024DEC000-20261202-162444.log (1302 lines, 0.3 MB)
- `logs/2026-12-05-1447-vulkan.txt`: Text, 0 lines; first: 
- `runs-2026-12-04/README.md`: Fold 7 runs of 3–4 December 2026, staged for the chain
- `runs-2026-12-04/charging-events.tsv`: Table (tab-separated), 18 lines; first: local_time	level_pct	status	ac	voltage_mv	battery_c	current_avg_ua	note
- `runs-2026-12-04/data.md`: Data: the Fold 7 sittings of 3 and 4 December 2026
- `runs-2026-12-04/logic-and-conclusions.md`: Logic, conclusions and what they change in the chain
- `runs-2026-12-04/open.md`: Open items after the 4 December runs
- `runs-2026-12-04/readings.tsv`: Table (tab-separated), 9 lines; first: id	local_time	context	source	thermal	skin_c	headroom	battery_c	battery_pct	plugged	room_c	
- `runs-2026-12-04/timeline.tsv`: Table (tab-separated), 977 lines; first: run	log_line	clock	thermal	headroom	fps	draws	gpu_ms_p50	span_ms_p50	recording_ms	replay_c

## Files

### 01-log-analysis.md

- **Title:** The session of 1 December 2026, read line by line
- **Labels used:** [F7] [inferred]
- **Cited as a whole by:** D10.114

| Section | Chain lines |
|---|---|
| 1. What the log says, in short | D5.261 |
| 2. How to read the runner's heat lines | D5.111, D5.268 |
| 3. Every five-second summary | (the file as a whole) |
| 4. Timeline | D5.262, D5.263, D18.149 |
| 5. Why 3 to 5 fps | D7.100 |
| 6. What was making heat during the session | D5.264 |
| 7. Headroom in degrees | (the file as a whole) |
| 8. The day's sessions side by side | D11.4 |
| 9. What this log cannot tell | (the file as a whole) |
| 10. What a passing log looks like | (the file as a whole) |

### 02-start-cool-checklist.md

- **Title:** Start cool: the checklist
- **Labels used:** [inferred]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| Why the start matters so much | **not cited yet**; staged as QAD8 |
| Before a session | D5.44 |
| The start check | D5.294, D5.470, D10.179, D18.186 |
| During a session | D5.265 |
| After a session, and between test runs | D5.44 |
| Safety lines | D5.296 |

### 03-runner-cool-profile.md

- **Title:** Banana Native F7: the cool profile for Ocarina of Time on the Fold 7
- **Labels used:** none
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| 1. Where the text lines go | D4.31, D18.150 |
| 2. First test: two lines | **not cited yet**; staged as HAD2 |
| 3. In the game: frame cap and distances | D18.20 |
| 4. A small saving, after the first test is measured | D18.156, D18.187, D18.188 |
| 5. The one-off warm-up | D6.45, D18.152, D18.153, D18.160, D18.161, D18.162, D18.359, D18.360, D18.361 |
| 6. Do not use these for cooling | D18.209, D18.210, D18.211, D18.218, D18.219, D18.382, D18.383, D18.384 |
| 7. Experiments for later, one at a time, on a cool phone | D18.362, D18.363 |
| 8. Reading the result | D5.295, D7.91 |

### 04-build-changes.md

- **Title:** Changes for the Banana Native F7 build
- **Labels used:** [F7]
- **Cited as a whole by:** D18.45

| Section | Chain lines |
|---|---|
| 1. Take upstream's GPU clock floor default (ready) | D18.364, D18.365, D18.366, D18.367, D18.368, D18.369 |
| 2. Finish compiles before play: upstream's boot hold (to pick) | D18.189 |
| 3. Pause Prepare while a game runs (to pick) | D18.190, D18.191, D18.370, D18.371 |
| 4. A heat governor for Android (a patch exists; not yet built or run) | D5.297 |
| 5. Log what the proof needs | D18.192 |
| 6. Smaller items, to test before adopting | D18.372 |
| 7. Order | (the file as a whole) |

### 05-samsung-settings.md

- **Title:** Samsung's side: what throttles the phone, and which settings help
- **Labels used:** [F7] [inferred]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| 1. What is doing the throttling | **not cited yet**; staged as QAD1, TAD27 |
| 2. No setting removes the limits | D5.298 |
| 3. Thermal Guardian | D5.15, D5.46 |
| 4. Is the runner a game, to Samsung? | D5.275, D10.188, D10.189 |
| 5. Settings worth using | D5.278, D5.279, D5.280, D5.281, D5.283, D5.471, D5.472, D10.177, D10.190 |
| 6. Settings to test, one at a time, after a cool-start baseline | D5.276, D5.277, D5.285, D5.473, D5.474, D10.178 |
| 7. Settings to leave alone | D10.55 |
| 8. Updating to One UI 9 | D10.54 |

### 06-cooling-and-charging.md

- **Title:** The phone's body, posture, room, coolers and charging
- **Labels used:** none
- **Cited as a whole by:** D5.200, D5.201

| Section | Chain lines |
|---|---|
| 1. What the Fold 7's body can do | D5.299, D5.300, D5.301, D5.302, D5.303, D5.304, D5.305, D5.475 |
| 2. Room | (the file as a whole) |
| 3. Posture | D5.306, D5.307 |
| 4. Case | (the file as a whole) |
| 5. Coolers and fans | D5.51 |
| 6. Charging | D5.308, D5.309, D5.310, D5.323, D5.324, D5.476 |
| 7. In order of worth | D5.496 |

### 07-power-budget.md

- **Title:** The power budget: what the Fold 7 can shed and what the game needs
- **Labels used:** [8E] [other]
- **Cited as a whole by:** D5.179

| Section | Chain lines |
|---|---|
| 1. What the phone can shed | D5.9, D5.353 |
| 2. What the chip can produce | D5.311, D5.352, D5.478 |
| 3. What the game needs | D5.312, D5.313, D5.314 |
| 4. The estimate | D5.354, D5.479, D5.480 |
| 5. How fast the phone heats and cools | D5.315, D5.316, D5.317, D5.318 |
| 6. Readings that replace the estimate | D18.193, D18.194 |

### 08-proof-plan.md

- **Title:** Proof plan: how to show the heat fix works
- **Labels used:** none
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| 1. Rules for every run | D18.373, D18.374 |
| 2. Readings to take once | **not cited yet**; staged as HD72 |
| 3. The pass test | D5.319, D5.320 |
| 4. The runs, in order | **not cited yet**; staged as EXL2, EYL10, QAD18 |
| 5. With a PC | D5.44 |
| 6. Without a PC | D5.321, D5.481, D18.195, D18.196, D18.197 |
| 7. Results go here | **not cited yet**; staged as research-12-fold7-heat-fix-link5-02 |

### HANDOFF.md

- **Title:** Handoff: report 12, fixing heat on the Fold 7
- **Labels used:** none
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| Done | **not cited yet**; staged as research-12-fold7-heat-fix-link5-02 |
| Still open: things only the phone can settle | **not cited yet**; staged as QAD18 |
| Rules to keep | **not cited yet**; staged as research-12-fold7-heat-fix-link5-02 |

### README.md

- **Title:** Report 12 (Claude): fixing heat on the Galaxy Z Fold 7 for Banana Native and other game runners
- **Labels used:** [other] [inferred]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| 1. Bottom line | D5.322 |
| 2. What happened on 1 December | D5.112 |
| 3. Where the heat comes from | D5.269, D5.325, D5.326, D5.327, D5.328, D5.329 |
| 4. The fix, in order | D5.270, D18.375, D18.376, D18.377 |
| 5. What to expect | **not cited yet**; staged as QAD19 |
| 6. What not to do | D5.113, D5.114, D5.200, D5.201 |
| 7. Other runners on this phone | **not cited yet**; staged as QAD1 |
| 8. Open questions | **not cited yet**; staged as QAD1 |
| 9. Corrections to earlier reports | **not cited yet**; staged as research-12-fold7-heat-fix-link5-03 |
| 10. How this was checked | **not cited yet**; staged as TCD8 |
| 11. Files in this folder | **not cited yet** |

### banana-f7/README.md

- **Title:** For the Banana Native F7 build
- **Labels used:** none
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| To use them | **not cited yet**; staged as TAD23 |
| What the build's tests do not cover | D7.85, D7.86, D18.378 |
| First run on the phone | **not cited yet**; staged as TAD23 |

### banana-f7/picks-line-pr710.tsv

- **Title:** Table (tab-separated), 7 lines; first: # PR #710 (merged 30 Nov 2026, two days after v0.3.54; closes #683): the GPU clock floor i
- **Labels used:** none
- **Cited as a whole by:** no line

### banana-f7/thermal-governor-design.md

- **Title:** A thermal governor for Banana Native F7: design notes
- **Labels used:** none
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| 0. Where this stands | **not cited yet**; staged as TAD23, TCD11 |
| 1. What the governor has to fix (facts it is built on) | D7.162 |
| 2. The four parts | (inside it) |
| · (a) At start: a notice, never a block | D18.151, D18.220 |
| · (b) In play: 30 to 20 fps through the frame step | D18.198, D18.199, D18.200, D18.224 |
| · (c) Background compiles | D18.165, D18.166 |
| · (d) GPU clock floor | D18.212, D18.213, D18.214 |
| · The sampler | D5.330, D5.331 |
| 3. Files and functions | **not cited yet** |
| 4. Switches | D18.216, D18.217, D18.288 |
| 5. What must not be touched, and what else the build needs | D18.379, D18.380 |
| 6. Tests | D18.223 |
| 7. Risks | (inside it) |
| · (a) Start notice | D18.201 |
| · (b) Cap | D7.95, D7.96, D7.97, D18.221 |
| · (c) Compiles | D18.202, D18.203 |
| · (d) Floor | **not cited yet**; staged as QAD23 |
| · General | D18.225 |
| 8. How to prove it on the phone | D7.87, D7.88 |
| 9. Variant without PR #710's pick | **not cited yet**; staged as TGD12 |
| 10. What I chose not to do | D18.204 |
| 11. Could not determine from the tree | **not cited yet**; staged as QAD1 |

### evidence/L1-the-session-log-of-1-december-2026.md

- **Title:** Evidence L1: The session log of 1 December 2026
- **Labels used:** none
- **Cited as a whole by:** D5.470, D6.10

| Section | Chain lines |
|---|---|
| Sources and re-check notes | D7.99, D18.192 |
| Found by the re-check | (the file as a whole) |
| Open questions | (the file as a whole) |

### evidence/L2-the-runners-gpu-clock-floor.md

- **Title:** Evidence L2: The runner's GPU clock floor
- **Labels used:** [inferred]
- **Cited as a whole by:** D18.23, D18.24, D18.47, D18.177, D18.208

| Section | Chain lines |
|---|---|
| Sources and re-check notes | D7.94, D11.50 |
| Found by the re-check | (the file as a whole) |
| Open questions | (the file as a whole) |

### evidence/L3-what-the-runner-does-about-heat-on-android-and-a-heat-governor-for-our-build.md

- **Title:** Evidence L3: What the runner does about heat on Android, and a heat governor for our build
- **Labels used:** none
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| Sources and re-check notes | **not cited yet** |
| Found by the re-check | D18.205, D18.222, D18.223, D18.230, D18.231, D18.232 |
| Open questions | **not cited yet**; staged as QAD1 |

### evidence/L4-where-the-runner-uses-the-cpu-and-the-cool-profile.md

- **Title:** Evidence L4: Where the runner uses the CPU, and the cool profile
- **Labels used:** none
- **Cited as a whole by:** D5.295, D5.481, D11.78, D18.72, D18.76

| Section | Chain lines |
|---|---|
| Sources and re-check notes | D5.265, D18.146 |
| Found by the re-check | D6.46, D6.47, D6.48, D6.49, D6.50, D6.51, D6.60, D7.94, D18.154, D18.155, D18.233, D18.385, D18.386 |
| Open questions | D5.260, D18.180, D18.181, D18.400 |

### evidence/L5-the-runner-projects-own-guidance-and-device-reports.md

- **Title:** Evidence L5: The runner project's own guidance and device reports
- **Labels used:** none
- **Cited as a whole by:** D5.485, D6.10, D18.389

| Section | Chain lines |
|---|---|
| Sources and re-check notes | D3.19, D7.98 |
| Found by the re-check | (the file as a whole) |
| Open questions | (the file as a whole) |

### evidence/L6-what-this-repository-already-said-and-measured.md

- **Title:** Evidence L6: What this repository already said and measured
- **Labels used:** [F7]
- **Cited as a whole by:** D5.470

| Section | Chain lines |
|---|---|
| Sources and re-check notes | (the file as a whole) |
| Found by the re-check | D7.92, D7.93 |
| Open questions | (the file as a whole) |

### evidence/README.md

- **Title:** Evidence
- **Labels used:** none
- **Cited as a whole by:** no line

### evidence/W1-the-fold-7-as-hardware.md

- **Title:** Evidence W1: The Fold 7 as hardware
- **Labels used:** none
- **Cited as a whole by:** D5.113, D5.114, D5.140, D5.475

| Section | Chain lines |
|---|---|
| Sources and re-check notes | (the file as a whole) |
| Found by the re-check | D1.40 |
| Open questions | D5.332, D5.482 |

### evidence/W10-folded-against-unfolded-and-display-power.md

- **Title:** Evidence W10: Folded against unfolded, and display power
- **Labels used:** none
- **Cited as a whole by:** D5.280, D5.281, D5.282, D5.315, D5.316, D5.471, D5.475

| Section | Chain lines |
|---|---|
| Sources and re-check notes | D5.496 |
| Found by the re-check | D18.381 |
| Open questions | D5.333 |

### evidence/W11-hidden-heat-sources-and-cooling-down.md

- **Title:** Evidence W11: Hidden heat sources and cooling down
- **Labels used:** none
- **Cited as a whole by:** D5.283, D5.284, D5.325, D5.326, D10.55, D10.56, D10.179

| Section | Chain lines |
|---|---|
| Sources and re-check notes | (the file as a whole) |
| Found by the re-check | (the file as a whole) |
| Open questions | (the file as a whole) |

### evidence/W12-firmware-and-driver-state-of-the-sm-f966u1.md

- **Title:** Evidence W12: Firmware and driver state of the SM-F966U1
- **Labels used:** [F7] [8E]
- **Cited as a whole by:** D10.54, D10.198, D11.124, D11.129

| Section | Chain lines |
|---|---|
| Sources and re-check notes | D3.19 |
| Found by the re-check | (the file as a whole) |
| Open questions | (the file as a whole) |

### evidence/W2-samsungs-settings-on-one-ui-8.md

- **Title:** Evidence W2: Samsung's settings on One UI 8
- **Labels used:** [F7] [other]
- **Cited as a whole by:** D5.275, D5.276, D5.284, D5.332, D5.473, D5.474, D10.177, D10.188, D10.189

| Section | Chain lines |
|---|---|
| Sources and re-check notes | (the file as a whole) |
| Found by the re-check | D5.334, D10.178, D10.180 |
| Open questions | (the file as a whole) |

### evidence/W3-samsungs-heat-manager-and-what-adb-can-change.md

- **Title:** Evidence W3: Samsung's heat manager and what adb can change
- **Labels used:** none
- **Cited as a whole by:** D5.275, D5.349, M5.4

| Section | Chain lines |
|---|---|
| Sources and re-check notes | (the file as a whole) |
| Found by the re-check | D5.322 |
| Open questions | (the file as a whole) |

### evidence/W4-android-thermal-and-performance-apis.md

- **Title:** Evidence W4: Android thermal and performance APIs
- **Labels used:** none
- **Cited as a whole by:** D5.282, D7.162

| Section | Chain lines |
|---|---|
| Sources and re-check notes | (the file as a whole) |
| Found by the re-check | D5.335, D5.336, D10.191, D18.167, D18.206, D18.207 |
| Open questions | D18.168 |

### evidence/W5-chip-power-and-the-thermal-budget.md

- **Title:** Evidence W5: Chip power and the thermal budget
- **Labels used:** [F7] [inferred] [lead]
- **Cited as a whole by:** D5.136, D5.314, D5.317, D5.352, D5.353, D5.466, D5.478, D5.480, D11.122, D11.194

| Section | Chain lines |
|---|---|
| Sources and re-check notes | (the file as a whole) |
| Found by the re-check | D5.337 |
| Open questions | (the file as a whole) |

### evidence/W6-charging-and-battery-heat.md

- **Title:** Evidence W6: Charging and battery heat
- **Labels used:** none
- **Cited as a whole by:** D5.279, D5.323, D5.324, D5.345

| Section | Chain lines |
|---|---|
| Sources and re-check notes | (the file as a whole) |
| Found by the re-check | D5.338, D5.339, D5.340, D18.387 |
| Open questions | D5.341, D5.342, D5.343 |

### evidence/W7-coolers-fans-cases.md

- **Title:** Evidence W7: Coolers, fans, cases
- **Labels used:** none
- **Cited as a whole by:** D5.351

| Section | Chain lines |
|---|---|
| Sources and re-check notes | (the file as a whole) |
| Found by the re-check | D5.344, D5.345, D5.483, D5.484 |
| Open questions | D5.346, D5.347, D5.348 |

### evidence/W8-what-the-emulation-community-does-about-heat.md

- **Title:** Evidence W8: What the emulation community does about heat
- **Labels used:** none
- **Cited as a whole by:** D5.350, D7.162, D18.215, D18.389

| Section | Chain lines |
|---|---|
| Sources and re-check notes | (the file as a whole) |
| Found by the re-check | D5.349, D7.98, D18.208, D18.388 |
| Open questions | (the file as a whole) |

### logs/2026-12-01-233021-fold7-oot-banana-f7.log

- **Title:** Log, 1599 lines; first: [nxlaunch] build Banana Native test · HEAD@775548b · signer [removed]
- **Labels used:** none
- **Cited as a whole by:** D2.19, D3.23, D5.109, D5.110, D5.111, D5.225, D5.242, D5.243, D5.265, D5.271, D6.46, D6.47, D6.48, D7.34, D10.51, D10.175, D10.176, D10.191, D11.13, D11.18, D11.19, D11.80, D11.112, D11.257, M11.13, D14.8, M14.14, D18.56, D18.57, D18.58, D18.59, D18.60, D18.72, D18.75, D18.103, D18.149, D18.156, D18.157, D18.158, D18.174, D18.175, D18.176, D18.178, D18.187, D18.193, D18.216, D18.266, D19.51

### logs/2026-12-02-162444-fold7-oot-hot-start-closed-for-memory.digest.txt

- **Title:** Text, 15 lines; first: == log digest: 0400486024DEC000-20261202-162444.log (1302 lines, 0.3 MB)
- **Labels used:** none
- **Cited as a whole by:** no line

### logs/2026-12-02-162444-fold7-oot-hot-start-closed-for-memory.log

- **Title:** Log, 1302 lines; first: [nxlaunch] build Banana Native test · HEAD@3924821 · signer [removed]
- **Labels used:** none
- **Cited as a whole by:** D5.103, D5.104, D6.45, D18.154, D18.375

### logs/2026-12-03-204735-fold7-oot-title-warmup.log

- **Title:** Log, 1732 lines; first: [nxlaunch] build Banana Native test · HEAD@3924821 · signer [removed]
- **Labels used:** none
- **Cited as a whole by:** D5.61, D7.85, D18.52, D18.53, D18.72, D18.102, D18.148, D18.375

### logs/2026-12-03-meminfo.txt

- **Title:** Text, 56 lines; first: MemTotal:       15465172 kB
- **Labels used:** none
- **Cited as a whole by:** D10.61, D10.62, D10.77

### logs/2026-12-03-thermalservice.txt

- **Title:** Text, 35 lines; first: IsStatusOverride: false
- **Labels used:** none
- **Cited as a whole by:** D5.56, D5.57, D5.58, D5.59, D5.117, D5.118, D5.167, D5.251, D5.252

### logs/2026-12-04-013335-fold7-oot-run-a.log

- **Title:** Log, 17387 lines; first: [nxlaunch] build Banana Native test · HEAD@3924821 · signer [removed]
- **Labels used:** none
- **Cited as a whole by:** D5.59, D5.82, D5.83, D5.118, D5.181, D5.186, D5.243, D7.85, D7.86, D7.87, D10.66, D11.79, D18.52, D18.53, D18.64, D18.71, D18.73, D18.76, D18.102, D18.155, D18.375, D18.400, D20.53, D20.67, D20.94

### logs/2026-12-04-0214-thermalservice-after-run-a.txt

- **Title:** Text, 35 lines; first: IsStatusOverride: false
- **Labels used:** none
- **Cited as a whole by:** D5.84, D5.117, D5.118, D5.119, D5.155, D5.156, D5.166, D5.222, D20.6, D20.41, D20.98

### logs/2026-12-04-030731-fold7-oot-run-e-cooler.log

- **Title:** Log, 14564 lines; first: [nxlaunch] build Banana Native test · HEAD@3924821 · signer [removed]
- **Labels used:** none
- **Cited as a whole by:** D5.88, D5.95, D5.96, D5.97, D5.101, D5.102, D5.108, D5.179, D5.181, D5.182, D5.183, D5.184, D5.186, D5.195, D5.196, D5.223, D5.224, D5.347, D6.35, D6.37, D7.47, D7.53, D7.85, D7.86, D7.88, D10.77, D10.114, D10.305, D11.60, D11.62, D11.63, D11.78, D11.79, D11.81, D18.53, D18.66, D18.71, D18.73, D18.76, D18.77, D18.155, D18.375, D18.400, D20.45, D20.52, D20.53, D20.56, D20.73

### logs/2026-12-04-0342-thermalservice-after-run-e.txt

- **Title:** Text, 35 lines; first: IsStatusOverride: false
- **Labels used:** none
- **Cited as a whole by:** D5.98, D5.117, D5.143, D5.155, D5.156, D20.6, D20.41, D20.98

### logs/2026-12-04-run-a-notes.md

- **Title:** Run A, 4 December 2026: the baseline (bare phone, no cooler)
- **Labels used:** [inferred]
- **Cited as a whole by:** D5.60, D5.71, D5.72, D5.73, D5.86, D5.243, D5.253, D5.258

| Section | Chain lines |
|---|---|
| Set-up | D5.220, D5.257 |
| Times (local) | D5.219, D18.61 |
| Read from the log | D5.251, D11.61 |
| After | (the file as a whole) |

### logs/2026-12-04-run-e-notes.md

- **Title:** Run E, 4 December 2026: the same route with the Black Shark Magnetic Cooler 6 Pro
- **Labels used:** none
- **Cited as a whole by:** D5.87, D5.88, D5.89, D5.90, D5.97, D5.99, D5.107, D5.173, D5.183, D5.185, D5.254, D5.258

| Section | Chain lines |
|---|---|
| Set-up | (the file as a whole) |
| Times (local) | D5.176, D5.347 |
| Read from the log | (the file as a whole) |
| After | (the file as a whole) |
| Also stored | (the file as a whole) |

### logs/2026-12-05-140215-fold7-oot-run-a2.log

- **Title:** Log, 9996 lines; first: [nxlaunch] build Banana Native test · HEAD@3924821 · signer [removed]
- **Labels used:** none
- **Cited as a whole by:** D5.194, D5.255, D18.148, D18.375, D18.400

### logs/2026-12-05-1447-cpu.txt

- **Title:** Text, 5 lines; first: Features        : fp asimd evtstrm aes pmull sha1 sha2 crc32 atomics fphp asimdhp cpuid as
- **Labels used:** none
- **Cited as a whole by:** D10.173, D13.248, D19.338

### logs/2026-12-05-1447-device-states.txt

- **Title:** Text, 8 lines; first: Supported states: [
- **Labels used:** none
- **Cited as a whole by:** D10.172

### logs/2026-12-05-1447-driver-files.txt

- **Title:** Text, 61 lines; first: /vendor/lib64/egl:
- **Labels used:** none
- **Cited as a whole by:** D11.108, D11.280

### logs/2026-12-05-1447-driver-packages.txt

- **Title:** Text, 2 lines; first: package:/vendor/app/com.qualcomm.qti.gpudrivers.sun.api35/com.qualcomm.qti.gpudrivers.sun.
- **Labels used:** none
- **Cited as a whole by:** D11.106

### logs/2026-12-05-1447-getprop.txt

- **Title:** Text, 24 lines; first: ro.build.display.id=BP2A.250605.031.A3.F966U1UES5AYJ3
- **Labels used:** none
- **Cited as a whole by:** D10.172, D10.173, D10.307

### logs/2026-12-05-1447-gunyah.txt

- **Title:** Text, 1 lines; first: crw-rw-rw- 1 root root 10, 122 1970-01-08 06:43 /dev/gunyah
- **Labels used:** none
- **Cited as a whole by:** D10.172, D10.197

### logs/2026-12-05-1447-heat-check.txt

- **Title:** Text, 8 lines; first: Logs: ~/.f7kit/logs/20261205-144730-heat-d63a54
- **Labels used:** none
- **Cited as a whole by:** D5.197, D5.257, D10.134

### logs/2026-12-05-1447-heat-wait.txt

- **Title:** Text, 9 lines; first: Logs: ~/.f7kit/logs/20261205-144748-heat-00a484
- **Labels used:** none
- **Cited as a whole by:** D5.197, D5.256, D10.134

### logs/2026-12-05-1447-kernel.txt

- **Title:** Text, 3 lines; first: 6.6.57-android15-8-31566393-abogkiF966USQS5AYJ3-4k
- **Labels used:** none
- **Cited as a whole by:** D10.172, D10.307, D19.106

### logs/2026-12-05-1447-kgsl.txt

- **Title:** Text, 65 lines; first: acd
- **Labels used:** none
- **Cited as a whole by:** D11.107

### logs/2026-12-05-1447-mainline.txt

- **Title:** Text, 46 lines; first: package:com.google.android.neuralnetworks versionCode:373040040
- **Labels used:** none
- **Cited as a whole by:** D10.309

### logs/2026-12-05-1447-meminfo.txt

- **Title:** Text, 56 lines; first: MemTotal:       15465172 kB
- **Labels used:** none
- **Cited as a whole by:** D5.197, D10.308

### logs/2026-12-05-1447-perfetto.txt

- **Title:** Text, 2 lines; first: 5      1870     1072            /system/bin/gpuservice                     Perfetto v49.0 
- **Labels used:** none
- **Cited as a whole by:** D11.108

### logs/2026-12-05-1447-swap.txt

- **Title:** Text, 2 lines; first: cat: /proc/swaps: Permission denied
- **Labels used:** none
- **Cited as a whole by:** D10.174

### logs/2026-12-05-1447-thermalservice.txt

- **Title:** Text, 35 lines; first: IsStatusOverride: false
- **Labels used:** none
- **Cited as a whole by:** D5.251, D5.252, D11.281, D20.98

### logs/2026-12-05-1447-vulkan.txt

- **Title:** Text, 0 lines; first: 
- **Labels used:** none
- **Cited as a whole by:** no line

### logs/2026-12-05-1458-kgsl-reads.txt

- **Title:** Text, 13 lines; first: clock_mhz: 222
- **Labels used:** none
- **Cited as a whole by:** D11.107, D11.281

### logs/2026-12-05-1458-qualcomm-driver-package.txt

- **Title:** Text, 7 lines; first: package:/vendor/app/com.qualcomm.qti.gpudrivers.sun.api35/com.qualcomm.qti.gpudrivers.sun.
- **Labels used:** none
- **Cited as a whole by:** D11.106

### logs/2026-12-05-1458-samsung-driver-package.txt

- **Title:** Text, 7 lines; first: package:/system/priv-app/GameDriver-SM8750/GameDriver-SM8750.apk
- **Labels used:** none
- **Cited as a whole by:** D11.106

### logs/2026-12-05-1458-vkjson-head.txt

- **Title:** Text, 24 lines; first: {
- **Labels used:** none
- **Cited as a whole by:** D11.109

### logs/2026-12-05-1458-zram.txt

- **Title:** Text, 5 lines; first: bd_stat:        0    17728  2207232  2307328    43266    15556   124736   121402        0 
- **Labels used:** none
- **Cited as a whole by:** D10.174, D10.310

### runs-2026-12-04/README.md

- **Title:** Fold 7 runs of 3–4 December 2026, staged for the chain
- **Labels used:** [F7] [vendor] [inferred]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| Where these lines went | **not cited yet** |
| Files | **not cited yet** |
| Labels | **not cited yet** |
| The evening in five lines | **not cited yet** |

### runs-2026-12-04/charging-events.tsv

- **Title:** Table (tab-separated), 18 lines; first: local_time	level_pct	status	ac	voltage_mv	battery_c	current_avg_ua	note
- **Labels used:** none
- **Cited as a whole by:** no line

### runs-2026-12-04/data.md

- **Title:** Data: the Fold 7 sittings of 3 and 4 December 2026
- **Labels used:** [F7] [vendor]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| The phone's own heat table and platform | **not cited yet** |
| The clocks against headroom, at thermal status 0 | **not cited yet** |
| Warm-up, charging and rest | **not cited yet** |
| Run A: bare phone, 1 December settings (Draw distance Auto, Keep cave walls on, cap 30 then 20) | **not cited yet** |
| Run E: as run A, plus the Black Shark Magnetic Cooler 6 Pro | **not cited yet** |
| Other | **not cited yet** |

### runs-2026-12-04/logic-and-conclusions.md

- **Title:** Logic, conclusions and what they change in the chain
- **Labels used:** none
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| Logic | **not cited yet** |
| Conclusions | **not cited yet** |
| What this changes in the chain (for the session that merges it) | **not cited yet** |

### runs-2026-12-04/open.md

- **Title:** Open items after the 4 December runs
- **Labels used:** [inferred]
- **Cited as a whole by:** no line

### runs-2026-12-04/readings.tsv

- **Title:** Table (tab-separated), 9 lines; first: id	local_time	context	source	thermal	skin_c	headroom	battery_c	battery_pct	plugged	room_c	
- **Labels used:** none
- **Cited as a whole by:** no line

### runs-2026-12-04/timeline.tsv

- **Title:** Table (tab-separated), 977 lines; first: run	log_line	clock	thermal	headroom	fps	draws	gpu_ms_p50	span_ms_p50	recording_ms	replay_c
- **Labels used:** none
- **Cited as a whole by:** no line

### sources.md

- **Title:** Sources
- **Labels used:** none
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| L1: The session log of 1 December 2026 | **not cited yet**; staged as research-12-fold7-heat-fix-link10 |
| L2: The runner's GPU clock floor | **not cited yet**; staged as research-12-fold7-heat-fix-link10 |
| L3: What the runner does about heat on Android, and a heat governor for our build | **not cited yet** |
| L4: Where the runner uses the CPU, and the cool profile | **not cited yet**; staged as research-12-fold7-heat-fix-link3 |
| L5: The runner project's own guidance and device reports | D3.37, D5.286, D5.287, D5.485, D18.163, D18.164, D18.182, D18.183, D18.184 |
| L6: What this repository already said and measured | **not cited yet**; staged as research-12-fold7-heat-fix-link5-05 |
| W1: The Fold 7 as hardware | **not cited yet**; staged as research-12-fold7-heat-fix-link10 |
| W2: Samsung's settings on One UI 8 | **not cited yet**; staged as TFD1 |
| W3: Samsung's heat manager and what adb can change | **not cited yet**; staged as GD31 |
| W4: Android thermal and performance APIs | **not cited yet**; staged as research-12-fold7-heat-fix-link5-05 |
| W5: Chip power and the thermal budget | D11.122, D11.123 |
| W6: Charging and battery heat | **not cited yet**; staged as TED1 |
| W7: Coolers, fans, cases | D5.351 |
| W8: What the emulation community does about heat | D3.38, D3.39, D3.40, D3.41, D3.42, D5.288, D5.289, D5.290, D5.291, D5.292, D5.293, D18.185 |
| W10: Folded against unfolded, and display power | **not cited yet**; staged as research-12-fold7-heat-fix-link10 |
| W11: Hidden heat sources and cooling down | **not cited yet**; staged as research-12-fold7-heat-fix-link5-05 |
| W12: Firmware and driver state of the SM-F966U1 | **not cited yet**; staged as research-12-fold7-heat-fix-link10 |
