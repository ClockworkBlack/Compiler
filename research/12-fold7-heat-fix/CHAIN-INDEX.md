# Chain index: research/12-fold7-heat-fix

Written by `python3 kit/f7.py chain index --write`; do not edit by hand. It maps this folder's research onto the chain of thought (`chain/`): for each file its sections and the chain lines that cite them. "not cited yet" marks a section no line cites, itself, above it or inside it: what is left to check and fold in (a fact may still be in the chain through another section or file). Look a line up with `python3 kit/f7.py chain show ID`; read a cited section with `chain read ID`; list a file's lines with `chain sources FILE [SECTION]`.

- Files: 66; cited by the chain: 48; not cited: 18.
- Sections: 175; in the chain: 69; not cited yet: 106.
- The same list for a program, `CHAIN-QUEUE.json` (`python3 kit/f7.py chain queue research/12-fold7-heat-fix`): 0 ready to fold in, 0 need a label first, 95 staged in `chain-inbox/` (read, waiting to be folded in), 11 hold nothing to fold in.
- Labels: [F7] this phone's own logs, [F7-other] another person's Fold 7 (saying whose), [8E] another Snapdragon 8 Elite device (not a Fold 7), [other] other hardware, [doc] source or documentation, [vendor], [report], [inferred], [lead].

## Files no chain line cites

- `04-build-changes.md`: Changes for the Banana Native F7 build
- `HANDOFF.md`: Handoff: report 12, fixing heat on the Fold 7
- `banana-f7/README.md`: For the Banana Native F7 build
- `banana-f7/picks-line-pr710.tsv`: Table (tab-separated), 7 lines; first: # PR #710 (merged 30 Nov 2026, two days after v0.3.54; closes #683): the GPU clock floor i
- `banana-f7/thermal-governor-design.md`: A thermal governor for Banana Native F7: design notes
- `evidence/L3-what-the-runner-does-about-heat-on-android-and-a-heat-governor-for-our-build.md`: Evidence L3: What the runner does about heat on Android, and a heat governor for our build
- `evidence/L6-what-this-repository-already-said-and-measured.md`: Evidence L6: What this repository already said and measured
- `evidence/README.md`: Evidence
- `evidence/W10-folded-against-unfolded-and-display-power.md`: Evidence W10: Folded against unfolded, and display power
- `evidence/W2-samsungs-settings-on-one-ui-8.md`: Evidence W2: Samsung's settings on One UI 8
- `evidence/W4-android-thermal-and-performance-apis.md`: Evidence W4: Android thermal and performance APIs
- `evidence/W6-charging-and-battery-heat.md`: Evidence W6: Charging and battery heat
- `evidence/W7-coolers-fans-cases.md`: Evidence W7: Coolers, fans, cases
- `evidence/W8-what-the-emulation-community-does-about-heat.md`: Evidence W8: What the emulation community does about heat
- `logs/2026-12-02-162444-fold7-oot-hot-start-closed-for-memory.digest.txt`: Text, 15 lines; first: == log digest: 0400486024DEC000-20261202-162444.log (1302 lines, 0.3 MB)
- `logs/2026-12-05-1447-mainline.txt`: Text, 46 lines; first: package:com.google.android.neuralnetworks versionCode:373040040
- `logs/2026-12-05-1447-vulkan.txt`: Text, 0 lines; first: 
- `sources.md`: Sources

## Files

### 01-log-analysis.md

- **Title:** The session of 1 December 2026, read line by line
- **Labels used:** [F7] [inferred]
- **Cited as a whole by:** D10.114

| Section | Chain lines |
|---|---|
| 1. What the log says, in short | (the file as a whole) |
| 2. How to read the runner's heat lines | (the file as a whole) |
| 3. Every five-second summary | (the file as a whole) |
| 4. Timeline | (the file as a whole) |
| 5. Why 3 to 5 fps | (the file as a whole) |
| 6. What was making heat during the session | (the file as a whole) |
| 7. Headroom in degrees | (the file as a whole) |
| 8. The day's sessions side by side | D11.4 |
| 9. What this log cannot tell | D5.111 |
| 10. What a passing log looks like | (the file as a whole) |

### 02-start-cool-checklist.md

- **Title:** Start cool: the checklist
- **Labels used:** [inferred]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| Why the start matters so much | **not cited yet**; staged as QAD8 |
| Before a session | D5.44 |
| The start check | **not cited yet**; staged as TAD6, TAD7, TAD8, TAD9 |
| During a session | **not cited yet**; staged as TAD10 |
| After a session, and between test runs | D5.44 |
| Safety lines | **not cited yet**; staged as TAD12 |

### 03-runner-cool-profile.md

- **Title:** Banana Native F7: the cool profile for Ocarina of Time on the Fold 7
- **Labels used:** none
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| 1. Where the text lines go | D4.31 |
| 2. First test: two lines | **not cited yet**; staged as HAD2 |
| 3. In the game: frame cap and distances | D18.20 |
| 4. A small saving, after the first test is measured | **not cited yet**; staged as TAD13, TAD14, TAD15 |
| 5. The one-off warm-up | **not cited yet**; staged as TKD1, TKD2, TKD3, TKD4 … |
| 6. Do not use these for cooling | **not cited yet**; staged as TGD2, TGD3, TGD4, TGD5 … |
| 7. Experiments for later, one at a time, on a cool phone | **not cited yet**; staged as TAD16 |
| 8. Reading the result | **not cited yet**; staged as TAD11, TAD17, TAD18 |

### 04-build-changes.md

- **Title:** Changes for the Banana Native F7 build
- **Labels used:** [F7]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| 1. Take upstream's GPU clock floor default (ready) | **not cited yet**; staged as TLD1, TLD2, TLD3, TLD4 … |
| 2. Finish compiles before play: upstream's boot hold (to pick) | **not cited yet**; staged as TAD19 |
| 3. Pause Prepare while a game runs (to pick) | **not cited yet**; staged as TAD20, TAD21, TAD22 |
| 4. A heat governor for Android (a patch exists; not yet built or run) | **not cited yet**; staged as TAD23 |
| 5. Log what the proof needs | **not cited yet**; staged as TAD24 |
| 6. Smaller items, to test before adopting | **not cited yet**; staged as TAD16, TAD25, TAD26 |
| 7. Order | **not cited yet**; staged as research-12-fold7-heat-fix-link5-01 |

### 05-samsung-settings.md

- **Title:** Samsung's side: what throttles the phone, and which settings help
- **Labels used:** [F7] [inferred]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| 1. What is doing the throttling | **not cited yet**; staged as QAD1, TAD27 |
| 2. No setting removes the limits | **not cited yet**; staged as TAD28 |
| 3. Thermal Guardian | D5.15, D5.46 |
| 4. Is the runner a game, to Samsung? | **not cited yet**; staged as TFD1, TFD2 |
| 5. Settings worth using | **not cited yet**; staged as TJD1, TJD2, TJD3, TJD4 … |
| 6. Settings to test, one at a time, after a cool-start baseline | **not cited yet**; staged as TJD10, TJD11, TJD12, TJD13 … |
| 7. Settings to leave alone | D10.55 |
| 8. Updating to One UI 9 | D10.54 |

### 06-cooling-and-charging.md

- **Title:** The phone's body, posture, room, coolers and charging
- **Labels used:** none
- **Cited as a whole by:** D5.200, D5.201

| Section | Chain lines |
|---|---|
| 1. What the Fold 7's body can do | (the file as a whole) |
| 2. Room | (the file as a whole) |
| 3. Posture | (the file as a whole) |
| 4. Case | (the file as a whole) |
| 5. Coolers and fans | D5.51 |
| 6. Charging | (the file as a whole) |
| 7. In order of worth | (the file as a whole) |

### 07-power-budget.md

- **Title:** The power budget: what the Fold 7 can shed and what the game needs
- **Labels used:** [8E] [other]
- **Cited as a whole by:** D5.179

| Section | Chain lines |
|---|---|
| 1. What the phone can shed | D5.9 |
| 2. What the chip can produce | (the file as a whole) |
| 3. What the game needs | (the file as a whole) |
| 4. The estimate | (the file as a whole) |
| 5. How fast the phone heats and cools | (the file as a whole) |
| 6. Readings that replace the estimate | (the file as a whole) |

### 08-proof-plan.md

- **Title:** Proof plan: how to show the heat fix works
- **Labels used:** none
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| 1. Rules for every run | **not cited yet**; staged as TBD25 |
| 2. Readings to take once | **not cited yet**; staged as HD72 |
| 3. The pass test | **not cited yet**; staged as TBD26 |
| 4. The runs, in order | **not cited yet**; staged as QAD18 |
| 5. With a PC | D5.44 |
| 6. Without a PC | **not cited yet**; staged as TAD6, TBD27, TBD28, TBD29 |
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
| 1. Bottom line | **not cited yet**; staged as TBD30 |
| 2. What happened on 1 December | D5.112 |
| 3. Where the heat comes from | **not cited yet**; staged as QAD1, TCD1, TCD2, TCD3 … |
| 4. The fix, in order | **not cited yet**; staged as TAD6, TCD5, TCD6, TCD7 |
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
| What the build's tests do not cover | **not cited yet**; staged as TCD10, TCD9 |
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
| 1. What the governor has to fix (facts it is built on) | **not cited yet**; staged as TCD12 |
| 2. The four parts | **not cited yet**; staged as GD7, QAD36, TAD23, TCD13 … |
| · (a) At start: a notice, never a block | **not cited yet**; staged as QAD36, TAD23, TCD13, TCD14 |
| · (b) In play: 30 to 20 fps through the frame step | **not cited yet**; staged as TAD23, TCD15 |
| · (c) Background compiles | **not cited yet**; staged as TAD23, TCD16 |
| · (d) GPU clock floor | **not cited yet**; staged as TAD23, TGD11 |
| · The sampler | **not cited yet**; staged as GD7, TAD23, TCD17 |
| 3. Files and functions | **not cited yet** |
| 4. Switches | **not cited yet**; staged as TAD23, TCD18 |
| 5. What must not be touched, and what else the build needs | **not cited yet**; staged as TCD19 |
| 6. Tests | **not cited yet**; staged as TAD23 |
| 7. Risks | **not cited yet**; staged as QAD23, QAD36, TAD23, TCD20 … |
| · (a) Start notice | **not cited yet**; staged as QAD36, TCD20 |
| · (b) Cap | **not cited yet**; staged as TAD23, TDD1, TDD2 |
| · (c) Compiles | **not cited yet**; staged as TDD3 |
| · (d) Floor | **not cited yet**; staged as QAD23 |
| · General | **not cited yet**; staged as TDD4, TDD5 |
| 8. How to prove it on the phone | **not cited yet**; staged as QAD36, TDD6 |
| 9. Variant without PR #710's pick | **not cited yet**; staged as TGD12 |
| 10. What I chose not to do | **not cited yet**; staged as TAD7, TDD7 |
| 11. Could not determine from the tree | **not cited yet**; staged as QAD1 |

### evidence/L1-the-session-log-of-1-december-2026.md

- **Title:** Evidence L1: The session log of 1 December 2026
- **Labels used:** none
- **Cited as a whole by:** D6.10

| Section | Chain lines |
|---|---|
| Sources and re-check notes | (the file as a whole) |
| Found by the re-check | (the file as a whole) |
| Open questions | (the file as a whole) |

### evidence/L2-the-runners-gpu-clock-floor.md

- **Title:** Evidence L2: The runner's GPU clock floor
- **Labels used:** [inferred]
- **Cited as a whole by:** D18.23, D18.24, D18.47

| Section | Chain lines |
|---|---|
| Sources and re-check notes | D11.50 |
| Found by the re-check | (the file as a whole) |
| Open questions | (the file as a whole) |

### evidence/L3-what-the-runner-does-about-heat-on-android-and-a-heat-governor-for-our-build.md

- **Title:** Evidence L3: What the runner does about heat on Android, and a heat governor for our build
- **Labels used:** none
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| Sources and re-check notes | **not cited yet** |
| Found by the re-check | **not cited yet**; staged as HAD2, TDD10, TDD8, TDD9 |
| Open questions | **not cited yet**; staged as QAD1 |

### evidence/L4-where-the-runner-uses-the-cpu-and-the-cool-profile.md

- **Title:** Evidence L4: Where the runner uses the CPU, and the cool profile
- **Labels used:** none
- **Cited as a whole by:** D11.78, D18.72, D18.76

| Section | Chain lines |
|---|---|
| Sources and re-check notes | D18.146 |
| Found by the re-check | (the file as a whole) |
| Open questions | (the file as a whole) |

### evidence/L5-the-runner-projects-own-guidance-and-device-reports.md

- **Title:** Evidence L5: The runner project's own guidance and device reports
- **Labels used:** none
- **Cited as a whole by:** D6.10

| Section | Chain lines |
|---|---|
| Sources and re-check notes | D3.19 |
| Found by the re-check | (the file as a whole) |
| Open questions | (the file as a whole) |

### evidence/L6-what-this-repository-already-said-and-measured.md

- **Title:** Evidence L6: What this repository already said and measured
- **Labels used:** [F7]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| Sources and re-check notes | **not cited yet** |
| Found by the re-check | **not cited yet**; staged as HD22, TDD11 |
| Open questions | **not cited yet**; staged as HAD12 |

### evidence/README.md

- **Title:** Evidence
- **Labels used:** none
- **Cited as a whole by:** no line

### evidence/W1-the-fold-7-as-hardware.md

- **Title:** Evidence W1: The Fold 7 as hardware
- **Labels used:** none
- **Cited as a whole by:** D5.140

| Section | Chain lines |
|---|---|
| Sources and re-check notes | (the file as a whole) |
| Found by the re-check | (the file as a whole) |
| Open questions | (the file as a whole) |

### evidence/W10-folded-against-unfolded-and-display-power.md

- **Title:** Evidence W10: Folded against unfolded, and display power
- **Labels used:** none
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| Sources and re-check notes | **not cited yet** |
| Found by the re-check | **not cited yet**; staged as TBD1, TDD15 |
| Open questions | **not cited yet**; staged as TBD9, TDD16 |

### evidence/W11-hidden-heat-sources-and-cooling-down.md

- **Title:** Evidence W11: Hidden heat sources and cooling down
- **Labels used:** none
- **Cited as a whole by:** D10.55, D10.56

| Section | Chain lines |
|---|---|
| Sources and re-check notes | (the file as a whole) |
| Found by the re-check | (the file as a whole) |
| Open questions | (the file as a whole) |

### evidence/W12-firmware-and-driver-state-of-the-sm-f966u1.md

- **Title:** Evidence W12: Firmware and driver state of the SM-F966U1
- **Labels used:** [F7] [8E]
- **Cited as a whole by:** D10.54

| Section | Chain lines |
|---|---|
| Sources and re-check notes | D3.19 |
| Found by the re-check | (the file as a whole) |
| Open questions | (the file as a whole) |

### evidence/W2-samsungs-settings-on-one-ui-8.md

- **Title:** Evidence W2: Samsung's settings on One UI 8
- **Labels used:** [F7] [other]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| Sources and re-check notes | **not cited yet** |
| Found by the re-check | **not cited yet**; staged as TDD17, TDD18 |
| Open questions | **not cited yet**; staged as TBO2 |

### evidence/W3-samsungs-heat-manager-and-what-adb-can-change.md

- **Title:** Evidence W3: Samsung's heat manager and what adb can change
- **Labels used:** none
- **Cited as a whole by:** M5.4

| Section | Chain lines |
|---|---|
| Sources and re-check notes | (the file as a whole) |
| Found by the re-check | (the file as a whole) |
| Open questions | (the file as a whole) |

### evidence/W4-android-thermal-and-performance-apis.md

- **Title:** Evidence W4: Android thermal and performance APIs
- **Labels used:** none
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| Sources and re-check notes | **not cited yet** |
| Found by the re-check | **not cited yet**; staged as QAD1, TDD19, TDD20, TDD21 … |
| Open questions | **not cited yet**; staged as HD22, TDD23 |

### evidence/W5-chip-power-and-the-thermal-budget.md

- **Title:** Evidence W5: Chip power and the thermal budget
- **Labels used:** [F7] [inferred] [lead]
- **Cited as a whole by:** D5.136

| Section | Chain lines |
|---|---|
| Sources and re-check notes | (the file as a whole) |
| Found by the re-check | (the file as a whole) |
| Open questions | (the file as a whole) |

### evidence/W6-charging-and-battery-heat.md

- **Title:** Evidence W6: Charging and battery heat
- **Labels used:** none
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| Sources and re-check notes | **not cited yet** |
| Found by the re-check | **not cited yet**; staged as TED1, TED2, TED3 |
| Open questions | **not cited yet**; staged as HAD12, TED4, TED5 |

### evidence/W7-coolers-fans-cases.md

- **Title:** Evidence W7: Coolers, fans, cases
- **Labels used:** none
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| Sources and re-check notes | **not cited yet** |
| Found by the re-check | **not cited yet**; staged as TED10, TED6, TED7, TED8 … |
| Open questions | **not cited yet**; staged as QAD27, TED11, TED12, TED13 |

### evidence/W8-what-the-emulation-community-does-about-heat.md

- **Title:** Evidence W8: What the emulation community does about heat
- **Labels used:** none
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| Sources and re-check notes | **not cited yet** |
| Found by the re-check | **not cited yet**; staged as GD31, TED14, TED15, TED16 … |
| Open questions | **not cited yet**; staged as QAD9, TED18 |

### logs/2026-12-01-233021-fold7-oot-banana-f7.log

- **Title:** Log, 1599 lines; first: [nxlaunch] build Banana Native test · HEAD@775548b · signer [removed]
- **Labels used:** none
- **Cited as a whole by:** D2.19, D3.23, D5.109, D5.110, D5.225, D5.242, D5.243, D7.34, D10.51, D11.13, D11.18, D11.19, D11.80, M11.13, D14.8, M14.14, D18.56, D18.57, D18.58, D18.59, D18.60, D18.72, D18.75, D18.103, D19.51

### logs/2026-12-02-162444-fold7-oot-hot-start-closed-for-memory.digest.txt

- **Title:** Text, 15 lines; first: == log digest: 0400486024DEC000-20261202-162444.log (1302 lines, 0.3 MB)
- **Labels used:** none
- **Cited as a whole by:** no line

### logs/2026-12-02-162444-fold7-oot-hot-start-closed-for-memory.log

- **Title:** Log, 1302 lines; first: [nxlaunch] build Banana Native test · HEAD@3924821 · signer [removed]
- **Labels used:** none
- **Cited as a whole by:** D5.103, D5.104

### logs/2026-12-03-204735-fold7-oot-title-warmup.log

- **Title:** Log, 1732 lines; first: [nxlaunch] build Banana Native test · HEAD@3924821 · signer [removed]
- **Labels used:** none
- **Cited as a whole by:** D5.61, D18.52, D18.53, D18.72, D18.102, D18.148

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
- **Cited as a whole by:** D5.59, D5.82, D5.83, D5.181, D5.186, D5.243, D10.66, D11.79, D18.52, D18.53, D18.64, D18.71, D18.73, D18.76, D18.102, D20.53, D20.67

### logs/2026-12-04-0214-thermalservice-after-run-a.txt

- **Title:** Text, 35 lines; first: IsStatusOverride: false
- **Labels used:** none
- **Cited as a whole by:** D5.84, D5.117, D5.118, D5.119, D5.155, D5.156, D5.166, D5.222, D20.6, D20.41

### logs/2026-12-04-030731-fold7-oot-run-e-cooler.log

- **Title:** Log, 14564 lines; first: [nxlaunch] build Banana Native test · HEAD@3924821 · signer [removed]
- **Labels used:** none
- **Cited as a whole by:** D5.88, D5.97, D5.101, D5.102, D5.179, D5.181, D5.182, D5.183, D5.184, D5.186, D5.195, D5.196, D5.223, D5.224, D6.35, D6.37, D7.47, D7.53, D10.77, D10.114, D11.60, D11.62, D11.63, D11.78, D11.79, D11.81, D18.53, D18.66, D18.71, D18.73, D18.76, D18.77, D20.45, D20.52, D20.53, D20.56, D20.73

### logs/2026-12-04-0342-thermalservice-after-run-e.txt

- **Title:** Text, 35 lines; first: IsStatusOverride: false
- **Labels used:** none
- **Cited as a whole by:** D5.98, D5.117, D5.143, D5.155, D5.156, D20.6, D20.41

### logs/2026-12-04-run-a-notes.md

- **Title:** Run A, 4 December 2026: the baseline (bare phone, no cooler)
- **Labels used:** [inferred]
- **Cited as a whole by:** D5.60, D5.71, D5.72, D5.73, D5.86, D5.243, D5.253, D5.258

| Section | Chain lines |
|---|---|
| Set-up | D5.220 |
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
| Times (local) | (the file as a whole) |
| Read from the log | (the file as a whole) |
| After | (the file as a whole) |
| Also stored | (the file as a whole) |

### logs/2026-12-05-140215-fold7-oot-run-a2.log

- **Title:** Log, 9996 lines; first: [nxlaunch] build Banana Native test · HEAD@3924821 · signer [removed]
- **Labels used:** none
- **Cited as a whole by:** D5.194, D5.255, D18.148

### logs/2026-12-05-1447-cpu.txt

- **Title:** Text, 5 lines; first: Features        : fp asimd evtstrm aes pmull sha1 sha2 crc32 atomics fphp asimdhp cpuid as
- **Labels used:** none
- **Cited as a whole by:** D10.173, D13.248

### logs/2026-12-05-1447-device-states.txt

- **Title:** Text, 8 lines; first: Supported states: [
- **Labels used:** none
- **Cited as a whole by:** D10.172

### logs/2026-12-05-1447-driver-files.txt

- **Title:** Text, 61 lines; first: /vendor/lib64/egl:
- **Labels used:** none
- **Cited as a whole by:** D11.108

### logs/2026-12-05-1447-driver-packages.txt

- **Title:** Text, 2 lines; first: package:/vendor/app/com.qualcomm.qti.gpudrivers.sun.api35/com.qualcomm.qti.gpudrivers.sun.
- **Labels used:** none
- **Cited as a whole by:** D11.106

### logs/2026-12-05-1447-getprop.txt

- **Title:** Text, 24 lines; first: ro.build.display.id=BP2A.250605.031.A3.F966U1UES5AYJ3
- **Labels used:** none
- **Cited as a whole by:** D10.172, D10.173

### logs/2026-12-05-1447-gunyah.txt

- **Title:** Text, 1 lines; first: crw-rw-rw- 1 root root 10, 122 1970-01-08 06:43 /dev/gunyah
- **Labels used:** none
- **Cited as a whole by:** D10.172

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
- **Cited as a whole by:** D10.172

### logs/2026-12-05-1447-kgsl.txt

- **Title:** Text, 65 lines; first: acd
- **Labels used:** none
- **Cited as a whole by:** D11.107

### logs/2026-12-05-1447-mainline.txt

- **Title:** Text, 46 lines; first: package:com.google.android.neuralnetworks versionCode:373040040
- **Labels used:** none
- **Cited as a whole by:** no line

### logs/2026-12-05-1447-meminfo.txt

- **Title:** Text, 56 lines; first: MemTotal:       15465172 kB
- **Labels used:** none
- **Cited as a whole by:** D5.197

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
- **Cited as a whole by:** D5.251, D5.252

### logs/2026-12-05-1447-vulkan.txt

- **Title:** Text, 0 lines; first: 
- **Labels used:** none
- **Cited as a whole by:** no line

### logs/2026-12-05-1458-kgsl-reads.txt

- **Title:** Text, 13 lines; first: clock_mhz: 222
- **Labels used:** none
- **Cited as a whole by:** D11.107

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
- **Cited as a whole by:** D10.174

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
| L5: The runner project's own guidance and device reports | **not cited yet**; staged as THD1, THD2, THD3, THD4 … |
| L6: What this repository already said and measured | **not cited yet**; staged as research-12-fold7-heat-fix-link5-05 |
| W1: The Fold 7 as hardware | **not cited yet**; staged as research-12-fold7-heat-fix-link10 |
| W2: Samsung's settings on One UI 8 | **not cited yet**; staged as TFD1 |
| W3: Samsung's heat manager and what adb can change | **not cited yet**; staged as GD31 |
| W4: Android thermal and performance APIs | **not cited yet**; staged as research-12-fold7-heat-fix-link5-05 |
| W5: Chip power and the thermal budget | **not cited yet**; staged as TFD5 |
| W6: Charging and battery heat | **not cited yet**; staged as TED1 |
| W7: Coolers, fans, cases | **not cited yet**; staged as TED19 |
| W8: What the emulation community does about heat | **not cited yet**; staged as THD10, THD11, THD12, THD13 … |
| W10: Folded against unfolded, and display power | **not cited yet**; staged as research-12-fold7-heat-fix-link10 |
| W11: Hidden heat sources and cooling down | **not cited yet**; staged as research-12-fold7-heat-fix-link5-05 |
| W12: Firmware and driver state of the SM-F966U1 | **not cited yet**; staged as research-12-fold7-heat-fix-link10 |
