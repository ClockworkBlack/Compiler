# Chain index: research/objects

Written by `python3 kit/f7.py chain index --write`; do not edit by hand. It maps this folder's research onto the chain of thought (`chain/`): for each file its sections and the chain lines that cite them. "not cited yet" marks a section no line cites, itself, above it or inside it: what is left to check and fold in (a fact may still be in the chain through another section or file). Look a line up with `python3 kit/f7.py chain show ID`; read a cited section with `chain read ID`; list a file's lines with `chain sources FILE [SECTION]`.

- Files: 7; cited by the chain: 3; not cited: 4.
- Sections: 93; in the chain: 15; not cited yet: 78.
- The same list for a program, `CHAIN-QUEUE.json` (`python3 kit/f7.py chain queue research/objects`): 0 ready to fold in, 34 need a label first, 39 staged in `chain-inbox/` (read, waiting to be folded in), 5 hold nothing to fold in.
- Labels: [F7] this phone's own logs, [8E] another Snapdragon 8 Elite device, [other] other hardware, [doc] source or documentation, [vendor], [report], [inferred], [lead].

## Files no chain line cites

- `01-symptoms-causes-fixes.md`: 01. Symptoms, causes and fixes
- `04-test-and-diagnosis.md`: 04. Test and diagnosis on the phone
- `05-upstream-work.md`: 05. Upstream work: what has to change in Banana Native
- `sources.md`: Sources

## Files

### 01-symptoms-causes-fixes.md

- **Title:** 01. Symptoms, causes and fixes
- **Labels used:** none
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| 0. Builds, and where to look | **not cited yet**; staged as KPD1 |
| 1. Objects vanish, blink or flicker | **not cited yet**; staged as KPD10, KPD2, KPD3, KPD4 … |
| · 1.1 Walls, rocks, trees and fences vanish or blink (Qualcomm occlusion counts) | **not cited yet** |
| · 1.2 Occlusion counting must stay on | **not cited yet**; staged as KPD2, KPD3, KPD4 |
| · 1.3 Open flicker reports on Qualcomm drivers (tracker #546) | **not cited yet**; staged as KPD5, KPD6, KPD7, KPD8 |
| · 1.4 Mesh draws through compute | **not cited yet** |
| · 1.5 Lighting work out of order (fixed) | **not cited yet**; staged as KPD10, KPD9 |
| 2. Pop-in: objects appear late | **not cited yet**; staged as KPD11, KRD1, KRD2, KRD3 … |
| · 2.1 Shaders built while you play | **not cited yet**; staged as KRD1, KRD2, KRD3 |
| · 2.2 Draws skipped while pipelines compile | **not cited yet**; staged as KRD4, KRD5 |
| · 2.3 Effects missing or frozen the first time (compute) | **not cited yet**; staged as KRD6, KRD7, KRD8 |
| · 2.4 Prewarm, the profile's seed and the "Compiling shaders" hold | **not cited yet** |
| · 2.5 The pipeline cache is lost or reset | **not cited yet** |
| · 2.6 New scenery freezes the frame on a cold cache (compute mesh forms) | **not cited yet**; staged as KPD11 |
| · 2.7 Distance sliders, Full vegetation and the game's own detail levels | **not cited yet** |
| · 2.8 Downloaded Qualcomm 891.x drivers skip foliage | **not cited yet** |
| · 2.9 Items and effects | **not cited yet** |
| 3. Objects turn gold, white, green or another wrong colour | **not cited yet**; staged as KPD12, KPD13, KPD14, KPD15 … |
| · 3.1 Sky-coloured shards in place of objects (Qualcomm push descriptors, PR #661) | **not cited yet** |
| · 3.2 Clothes change colour with distance (Qualcomm) | **not cited yet** |
| · 3.3 NPCs and awnings untextured or flat-coloured (a 3D texture read as a 2D array, #267) | **not cited yet**; staged as KRD9 |
| · 3.4 The whole frame white and gold (lightmap layer carried as float bits) | **not cited yet**; staged as KPD12, KPD13, KPD14 |
| · 3.5 White cloud at the Kokiri Forest exit (mist NaN, PR #662) | **not cited yet** |
| · 3.6 Glowing objects with "Hidden layers off" (the Speedhack) | **not cited yet**; staged as KPD15, KPD16 |
| · 3.7 Turnip only: white screen and green glow (V39), gold surfaces (#285) | **not cited yet** |
| · 3.8 Castle Town red column and orange glow | **not cited yet** |
| · 3.9 Black pond and wrong reflections (cube faces in the wrong layers) | **not cited yet**; staged as KPD17, KPD18 |
| · 3.10 Candidates found by other runners of the same game | **not cited yet**; staged as KRD10, KRD11 |
| · 3.11 Fixed colour faults (history) | **not cited yet** |
| 4. Textures late, black or stale, and long sessions | **not cited yet**; staged as KPD19, KPD20, KPD21, KPD22 … |
| · 4.1 Lit surfaces black for a frame or two after a load | **not cited yet**; staged as KPD19, KPD20, KPD21 |
| · 4.2 Textures late, blurry or reloading (texture cache and RAM saver) | **not cited yet**; staged as KRD13, KRD14, KRD15 |
| · 4.3 Long sessions: memory maps and low-memory kills | **not cited yet**; staged as KRD16, KRD17 |
| · 4.4 Keep the shader library current | **not cited yet**; staged as KPD22, KPD23 |
| · 4.5 Smaller texture, terrain and HUD reports | **not cited yet**; staged as KRD19, KRD20 |
| 5. The game's own behaviour | **not cited yet** |
| 6. Fixed problems (history) | **not cited yet**; staged as KRD18 |
| Sources | **not cited yet** |

### 02-gold-flash.md

- **Title:** 02. Objects that turn gold, then back to normal
- **Labels used:** [F7]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| 1. Short answer | D6.16 |
| 2. The causes, ranked | D6.16 |
| 3. How to tell which one it is | D6.17 |
| 4. The leading causes in detail | (inside it) |
| · 4.1 Rank 1: lit draws skipped while pipelines are built | D6.30 |
| · 4.2 Rank 2: shaders missing from a code-only pack | **not cited yet**; staged as research-objects-link6-01 |
| · 4.3 Rank 3: Qualcomm's push-descriptor fault (PR #661) | **not cited yet** |
| · 4.4 Rank 4: a 3D texture read as a 2D array (#267) | **not cited yet**; staged as KQD1, KQD2 |
| · 4.5 Rank 5: the lightmap layer read as layer 0 | **not cited yet**; staged as KQD3, KQD4 |
| · 4.6 Candidates from other runners, not yet seen on Banana | **not cited yet**; staged as KRD10, KRD12 |
| 5. Ruled out | **not cited yet**; staged as KQD3, KQD5 |
| 6. What has to happen upstream | **not cited yet**; staged as research-objects-link6-02 |
| 7. Open questions | **not cited yet**; staged as YSO1 |
| Sources | **not cited yet** |

### 03-settings-profile.md

- **Title:** 03. Settings profile: every object drawn, on a Galaxy Z Fold 7
- **Labels used:** none
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| 1. Set these once | D18.20, D18.21, D18.26, M18.5 |
| 2. Which build to run | D18.4 |
| 3. Notes on the main settings | **not cited yet**; staged as KQD6, KQD7, KQD8 |
| 4. Leave these alone | D18.17 |
| 5. Driver: System first, Turnip only as a test | **not cited yet** |
| 6. First run and warm-up | M18.6 |
| 7. Trade-offs | **not cited yet**; staged as KYD1, KYD2 |
| 8. Fold 7 specifics | **not cited yet** |
| 9. Open questions | **not cited yet**; staged as KQD10, KQD9 |
| Sources | **not cited yet** |

### 04-test-and-diagnosis.md

- **Title:** 04. Test and diagnosis on the phone
- **Labels used:** none
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| 1. Before testing | **not cited yet**; staged as research-objects-link6-02 |
| 2. Tools in the release app | **not cited yet** |
| 3. Log lines to search for | **not cited yet**; staged as KQD11, KQD2 |
| 4. A/B switches | **not cited yet** |
| 5. Test spots | **not cited yet** |
| 6. Counting methods | **not cited yet**; staged as KQD12, KQD13 |
| 7. Reporting upstream | **not cited yet**; staged as research-objects-link3-01 |
| Sources | **not cited yet** |

### 05-upstream-work.md

- **Title:** 05. Upstream work: what has to change in Banana Native
- **Labels used:** none
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| 1. Where things stand | **not cited yet**; staged as KQD14, KQD15 |
| 2. Fixed, but waiting for a release | **not cited yet** |
| 3. Changes still needed | **not cited yet** |
| 4. What we can do from here | **not cited yet**; staged as KQD16 |
| 5. What other runners of this game found, and Banana's status | **not cited yet** |
| Sources | **not cited yet** |

### README.md

- **Title:** Objects: every object and item drawn in Ocarina of Time on Banana Native
- **Labels used:** none
- **Cited as a whole by:** D1.13

| Section | Chain lines |
|---|---|
| Update, 2 December: the owner's phone and the F7 build | (the file as a whole) |
| Which settings to use when | D18.43 |
| Bottom line | (the file as a whole) |
| Files | (the file as a whole) |
| How this was researched | (the file as a whole) |
| Ground rules | (the file as a whole) |

### sources.md

- **Title:** Sources
- **Labels used:** none
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| Banana Native: Ocarina of Time's own files | **not cited yet** |
| Banana Native: reference docs | **not cited yet** |
| Banana Native: code read where the docs were silent | **not cited yet** |
| Banana Native: wiki | **not cited yet** |
| Banana Native: releases | **not cited yet** |
| Banana Native: pull requests | **not cited yet** |
| Banana Native: issues | **not cited yet** |
| Other Android runners of the same game | **not cited yet** |
| PC recompiles of the same game build, and emulators | **not cited yet** |
| The game on the console | **not cited yet** |
| Samsung and the Fold 7 | **not cited yet** |
