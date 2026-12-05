# Chain index: research/turnip-adreno830

Written by `python3 kit/f7.py chain index --write`; do not edit by hand. It maps this folder's research onto the chain of thought (`chain/`): for each file its sections and the chain lines that cite them. "not cited yet" marks a section no line cites, itself, above it or inside it: what is left to check and fold in (a fact may still be in the chain through another section or file). Look a line up with `python3 kit/f7.py chain show ID`; read a cited section with `chain read ID`; list a file's lines with `chain sources FILE [SECTION]`.

- Files: 11; cited by the chain: 9; not cited: 2.
- Sections: 67; in the chain: 37; not cited yet: 30.
- The same list for a program, `CHAIN-QUEUE.json` (`python3 kit/f7.py chain queue research/turnip-adreno830`): 0 ready to fold in, 0 need a label first, 28 staged in `chain-inbox/` (read, waiting to be folded in), 2 hold nothing to fold in.
- Labels: [F7] this phone's own logs, [F7-other] another person's Fold 7 (saying whose), [8E] another Snapdragon 8 Elite device (not a Fold 7), [other] other hardware, [doc] source or documentation, [vendor], [report], [inferred], [lead].

## Files no chain line cites

- `data/freedreno-commits-by-domain.tsv`: Table (tab-separated), 22 lines; first: # Commits touching src/freedreno in Mesa (gitlab.freedesktop.org/mesa/mesa), 1 June to 2 D
- `sources.md`: Sources

## Files

### 01-upstream-mesa.md

- **Title:** 01 Upstream Mesa: the Adreno 830 in Turnip
- **Labels used:** [F7] [8E] [doc] [report]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| In short | **not cited yet**; staged as VND7 |
| 1. How the A830 got into Mesa | D12.7, D12.9, D12.10, D12.11, D12.12, M12.2, D15.16, D15.22 |
| 2. The A830's entry in Mesa's device table | D11.47 |
| 3. What upstream Turnip offers on an A830 through KGSL | D12.14, D12.55, D15.22 |
| 4. In flight: open merge requests that matter for the Fold 7 | D12.54, D15.25 |
| 5. Who does the work | **not cited yet**; staged as JXD1, JXD2 |
| 6. Release calendar | D12.13 |
| 7. What this means for the Fold 7 | D12.40 |

### 02-the-fold-7-as-a-turnip-target.md

- **Title:** 02 The Fold 7 as a Turnip target
- **Labels used:** [F7] [8E] [other] [doc] [report] [inferred] [lead]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| In short | **not cited yet**; staged as YVD1, YVD2 |
| 1. What Turnip finds in Samsung's kernel | D12.16, D12.33, D15.14 |
| 2. How Turnip gets onto the phone without root | D12.2, D12.3 |
| 3. Samsung and Android problems, one by one | M12.3 |
| · 3.1 SnapAlloc: the buffer allocator Mesa cannot read yet | D12.38, D12.39 |
| · 3.2 The KGSL alpha bug on every A8xx phone | D12.40 |
| · 3.3 The "One UI" UBWC flag hint is an Adreno 740 switch | D12.41 |
| · 3.4 Two GameNative switches that do less, or more, than they say | D17.7, D17.9 |
| 4. Mesh shaders, ray tracing and the AQE | D12.15, D12.17 |
| 5. Android 16 now, Android 17 later | D18.18 |
| 6. What your own probe says about Turnip on this phone | D15.19 |
| 7. How to tell which driver really ran | D12.18 |

### 03-community-builds.md

- **Title:** 03 Community builds of Turnip for the Adreno 830
- **Labels used:** [F7] [F7-other] [8E] [other] [doc] [inferred]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| In short | **not cited yet**; staged as research-turnip-adreno830-link12 |
| 1. The builds that matter | D4.39, D12.24, D12.26, D12.29, D12.30, D12.31, D12.32, D12.52, M12.4, D17.41 |
| · Banners-Turnip's five drivers (2 Dec 2026) | D12.25, D12.27 |
| 2. What each app offers or ships | **not cited yet**; staged as YUD1, YUD2 |
| 3. What each driver offers on an A830 | D11.27, M11.11, D12.44, D12.45 |
| 4. Patches that differ from Mesa on purpose | D15.17 |
| 5. How old is V30, in fixes | D15.22 |
| 6. Which build to try, for what | **not cited yet**; staged as research-turnip-adreno830-link12 |

### 04-what-to-use-in-each-app.md

- **Title:** 04 What to use in each app on the Fold 7
- **Labels used:** [F7] [8E] [other] [doc] [report] [inferred] [lead]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| In short | **not cited yet**; staged as research-turnip-adreno830-link12 |
| 1. GameNative (GTA V) | D12.42, M12.6, M17.8 |
| · What runs now | (by its parent section) |
| · How to try another Turnip | (by its parent section) |
| · Switches worth knowing in GameNative | (by its parent section) |
| · DXVK and VKD3D on Turnip | (by its parent section) |
| 2. Banana Native (Ocarina of Time, Switch 2) | M3.2, D18.19 |
| 3. Dolphin (NFL Street Reborn) | D19.34 |
| 4. Ship of Harkinian | **not cited yet**; staged as YWD1 |
| 5. Termux and Linux builds (report 03's Linux path) | **not cited yet**; staged as YVD3, YVD4, YVD5 |
| 6. Other apps, for reference | **not cited yet**; staged as YVD6 |

### 05-known-issues-and-measurements.md

- **Title:** 05 Known issues and measurements on the Adreno 830
- **Labels used:** [F7] [8E] [other] [doc] [report] [inferred]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| In short | **not cited yet**; staged as research-turnip-adreno830-link12 |
| 1. A830 issues in Mesa's tracker | **not cited yet**; staged as YUD3, YVD10, YVD11, YVD12 … |
| · Issues in community trackers that touch the A830 | **not cited yet**; staged as YUD3, YVD10, YVD11, YVD12 … |
| 2. Measurements on the same chip | M3.1, D12.23, D18.13, D18.14 |
| · Ocarina of Time (Switch 2), from the FPS research | (by its parent section) |
| · Synthetic and other workloads | (by its parent section) |
| · On the owner's Fold 7 | (by its parent section) |
| 3. Not measured anywhere found | D12.53 |

### 06-test-plan.md

- **Title:** 06 Test plan: one driver A/B on the Fold 7, without root
- **Labels used:** [F7] [doc] [inferred] [lead]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| 0. Before any run | **not cited yet**; staged as research-turnip-adreno830-link12-01 |
| 1. Probe each driver first (2 minutes each, no game needed) | **not cited yet**; staged as YVD13, YVD14 |
| 2. The game A/B | M12.7 |
| 3. What would change the default | **not cited yet**; staged as research-turnip-adreno830-link12 |
| 4. Smaller checks worth one run each | **not cited yet**; staged as YVD15 |

### 07-watch-list.md

- **Title:** 07 Watch list: what will change the answers
- **Labels used:** [inferred]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| Dated | M12.8, D16.43, M16.13 |
| Upstream merge requests to follow | **not cited yet**; staged as YUD4 |
| Community builders | **not cited yet**; staged as research-turnip-adreno830-link12-01 |
| Vendor side | **not cited yet**; staged as JXD1 |

### README.md

- **Title:** Turnip on the Adreno 830: what the Galaxy Z Fold 7 can use
- **Labels used:** [F7] [F7-other] [8E] [other] [doc] [vendor] [report] [inferred] [lead]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| The short answer | M12.1, D15.23 |
| Files | **not cited yet** |
| Labels | **not cited yet** |
| What this changes in earlier reports | **not cited yet**; staged as YVD16 |

### data/a830-vulkan-extensions-by-driver.tsv

- **Title:** Table (tab-separated), 229 lines; first: # Vulkan extensions each driver reports on an Adreno 830, as listed on FauxVkDB (community
- **Labels used:** none
- **Cited as a whole by:** D12.54, M12.5, D14.9, D14.37, M14.11, D15.13, D15.24

### data/freedreno-commits-by-domain.tsv

- **Title:** Table (tab-separated), 22 lines; first: # Commits touching src/freedreno in Mesa (gitlab.freedesktop.org/mesa/mesa), 1 June to 2 D
- **Labels used:** none
- **Cited as a whole by:** no line

### sources.md

- **Title:** Sources
- **Labels used:** none
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| Mesa (gitlab.freedesktop.org/mesa/mesa) | **not cited yet**; staged as research-turnip-adreno830-link12-01 |
| Linux kernel and Samsung's kernel | **not cited yet**; staged as JZD1 |
| GameNative (github.com/utkarshdalal/GameNative) | **not cited yet**; staged as UED33 |
| Turnip builders | **not cited yet**; staged as research-turnip-adreno830-link12-01 |
| FauxVkDB (fauxvkdb.canonspike.com) | **not cited yet**; staged as research-turnip-adreno830-link11-01 |
| Other pages | **not cited yet**; staged as UED4 |
| This repository | **not cited yet**; staged as research-turnip-adreno830-link11-01 |
