# Chain index: research/gamenative

Written by `python3 kit/f7.py chain index --write`; do not edit by hand. It maps this folder's research onto the chain of thought (`chain/`): for each file its sections and the chain lines that cite them. "not cited yet" marks a section no line cites, itself, above it or inside it: what is left to check and fold in (a fact may still be in the chain through another section or file). Look a line up with `python3 kit/f7.py chain show ID`; read a cited section with `chain read ID`; list a file's lines with `chain sources FILE [SECTION]`.

- Files: 10; cited by the chain: 9; not cited: 1.
- Sections: 76; in the chain: 40; not cited yet: 36.
- The same list for a program, `CHAIN-QUEUE.json` (`python3 kit/f7.py chain queue research/gamenative`): 0 ready to fold in, 0 need a label first, 34 staged in `chain-inbox/` (read, waiting to be folded in), 2 hold nothing to fold in.
- Labels: [F7] this phone's own logs, [F7-other] another person's Fold 7 (saying whose), [8E] another Snapdragon 8 Elite device (not a Fold 7), [other] other hardware, [doc] source or documentation, [vendor], [report], [inferred], [lead].

## Files no chain line cites

- `README.md`: GameNative on the Galaxy Z Fold 7: what the phone can use

## Files

### 01-builds-and-versions.md

- **Title:** 01. Which GameNative to run on the Fold 7
- **Labels used:** [F7] [doc] [report] [inferred]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| The answer first | D16.1, M16.1 |
| 1. The release line | D16.2 |
| 2. The two official builds are different apps underneath | D16.8, D16.9 |
| 3. What 1.4.2-prerelease adds for a Fold 7 | D16.3, D16.5, D16.7, D16.10 |
| 4. Builds this repository already makes | D16.6, D16.34, D16.35, D16.38 |
| 5. How to get each build | D13.50, D16.11 |
| Sources for this page | **not cited yet** |

### 02-what-gamenative-sets-on-a-fold-7.md

- **Title:** 02. What GameNative sets on a Fold 7 by itself
- **Labels used:** [F7] [doc] [vendor] [report] [inferred]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| The answer first | D16.12, D17.29 |
| 1. How GameNative recognises the phone | D16.13 |
| 2. The defaults, one by one | M1.1, D16.14, M16.2, D17.1, D17.2, D17.3, M17.1 |
| 3. The screen size depends on how the phone was held | D17.25 |
| 4. Power and heat start switched off | D17.27 |
| 5. Samsung-only rules that do not reach the Fold 7 | **not cited yet**; staged as YKD1, YKD2 |
| 6. What was seen on the owner's phone | **not cited yet**; staged as research-gamenative-link16 |

### 03-components-for-the-adreno-830.md

- **Title:** 03. Components: which drivers, Wine, FEX, DXVK and VKD3D the Fold 7 can use
- **Labels used:** [F7] [doc] [report] [inferred] [lead]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| The answer first | **not cited yet**; staged as YJD1 |
| 1. GPU drivers | M12.16, D17.5 |
| 2. Wine and Proton | D13.35, D13.42, M13.11 |
| 3. FEX (the x86-64 to ARM translator) | D17.21 |
| 4. DXVK (DirectX 8–11 to Vulkan) | D14.40, M14.13, D17.4 |
| 5. VKD3D (DirectX 12 to Vulkan) | D15.35 |
| 6. Box64 and WOWBox64 | D13.42 |
| 7. Adding something the list does not have | **not cited yet**; staged as YLD1 |
| Added 3 Dec 2026 (chain link 17) | D17.39, D17.40, D17.41 |

### 04-features-and-settings.md

- **Title:** 04. Every GameNative feature, and what it does on a Fold 7
- **Labels used:** [F7] [F7-other] [other] [doc] [vendor] [report] [inferred] [lead]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| The answer first | **not cited yet**; staged as YMD4 |
| 1. Screen | D17.25 |
| 2. Frame rate, heat and power | D17.26, D17.27, M17.2 |
| 3. Caches that cut stutter | **not cited yet**; staged as YMD1, YMD2 |
| 4. Sound | **not cited yet**; staged as YND1 |
| 5. Stores, accounts and saves | **not cited yet**; staged as YHD1, YHD2, YHD3, YHD4 |
| 6. Storage | D17.30 |
| 7. Controls and other screens | **not cited yet**; staged as YMD3 |
| 8. Games that do not need Wine: the HTML5 runtime | **not cited yet**; staged as YLD2 |
| 9. What other Fold 7 owners got | D16.28 |
| 10. Getting help | **not cited yet**; staged as YMD4 |
| Added 3 Dec 2026 (chain link 17) | D17.42, D17.43, D17.44 |

### 05-anti-cheat-mode.md

- **Title:** 05. The new anti-cheat mode ("Enable Anti-Cheat")
- **Labels used:** [F7] [other] [doc] [report] [inferred]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| The answer first | **not cited yet**; staged as YLD3 |
| 1. How it works | D13.43, M13.12 |
| 2. What it needs | D13.43, D17.24, M17.3 |
| 3. What is about to change | **not cited yet**; staged as research-gamenative-link16 |
| 4. What it does not do | **not cited yet**; staged as YLD4 |
| 5. If you try it | **not cited yet**; staged as YGD1 |

### 06-privacy-and-uploads.md

- **Title:** 06. What GameNative sends, and the switches that stop it
- **Labels used:** [other] [doc] [report] [inferred]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| The answer first | M16.3 |
| 1. Sent with every game session, always | D16.25 |
| 2. Upload FEX code data (on by default) | D17.28 |
| 3. Upload shader caches (on by default) | **not cited yet**; staged as YMD1 |
| 4. The two paid helpers | **not cited yet**; staged as YMD4 |
| 5. Settings for the Fold 7 | M17.4 |
| 6. A useful side effect: the run file | D10.46, M10.14, D16.26 |

### 07-bleeding-edge-and-upstream.md

- **Title:** 07. What is about to land
- **Labels used:** [F7] [doc] [report] [inferred] [lead]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| The answer first | **not cited yet**; staged as YMD5, YMD7 |
| 1. GameNative branches in flight | **not cited yet**; staged as YMD5 |
| 2. GameNative's roadmap | **not cited yet**; staged as YMD6 |
| 3. Upstream projects | **not cited yet**; staged as YLD5, YLD6 |
| 4. Drivers for the Adreno 830 | **not cited yet**; staged as YJD2, YJD3 |
| 5. Qualcomm's own plans | D11.34, M11.14 |
| 6. Android 17 and One UI 9 | **not cited yet**; staged as research-gamenative-link10 |

### 08-action-plan.md

- **Title:** 08. What to do on the Fold 7, in order
- **Labels used:** [doc] [inferred] [lead]
- **Cited as a whole by:** D10.46

| Section | Chain lines |
|---|---|
| The answer first | M16.4 |
| Step 1. Privacy switches (official app, now) | (the file as a whole) |
| Step 2. Keep each session's run file | D16.26 |
| Step 3. Try 1.4.2 as the F7 build | (the file as a whole) |
| Step 4. Moving the official app to 1.4.2 | (the file as a whole) |
| Step 5. Experiments, one per cool start | D17.34, M17.5 |
| Step 6. Big games and storage | (the file as a whole) |

### README.md

- **Title:** GameNative on the Galaxy Z Fold 7: what the phone can use
- **Labels used:** [F7] [F7-other] [8E] [other] [doc] [vendor] [report] [inferred] [lead]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| The short answer | **not cited yet**; staged as YMD8 |
| Reports | **not cited yet**; staged as research-gamenative-link16-01 |
| How sure is this | **not cited yet**; staged as research-gamenative-link16 |
| What this changes in the earlier reports | **not cited yet**; staged as NBD1 |
| Next steps | **not cited yet**; staged as research-gamenative-link16-01 |

### sources.md

- **Title:** Sources
- **Labels used:** none
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| Checked by running something | **not cited yet**; staged as research-gamenative-link16-01 |
| Releases and builds | D16.2 |
| GameNative pull requests cited | D16.26, M16.5 |
| Source files read (GameNative, 645da3f) | **not cited yet** |
| GameNative's other repositories and site | **not cited yet**; staged as YMD8 |
| Upstream components | **not cited yet**; staged as XLD5 |
| Drivers | **not cited yet**; staged as KED5, NED1, NED2, NED3 |
| Qualcomm, the developer, the phone | **not cited yet**; staged as YMD7 |
| This repository | **not cited yet**; staged as research-gamenative-link13-01 |
