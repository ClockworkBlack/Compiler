# Chain index: kit/gamenative

Written by `python3 kit/f7.py chain index --write`; do not edit by hand. It maps this folder's research onto the chain of thought (`chain/`): for each file its sections and the chain lines that cite them. "not cited yet" marks a section no line cites, itself, above it or inside it: what is left to check and fold in (a fact may still be in the chain through another section or file). Look a line up with `python3 kit/f7.py chain show ID`; read a cited section with `chain read ID`; list a file's lines with `chain sources FILE [SECTION]`.

- Files: 5; cited by the chain: 2; not cited: 3.
- Sections: 112; in the chain: 103; not cited yet: 9.
- The same list for a program, `CHAIN-QUEUE.json` (`python3 kit/f7.py chain queue kit/gamenative`): 0 ready to fold in, 9 need a label first, 0 hold nothing to fold in.
- Labels: [F7] this phone's own logs, [8E] another Snapdragon 8 Elite device, [other] other hardware, [doc] source or documentation, [vendor], [report], [inferred], [lead].

## Files no chain line cites

- `KEEP-THE-DOWNLOAD.md`: Keeping GTA V Enhanced's download through the F7 app's one uninstall
- `OFFICIAL-APP-ROUTE.md`: GTA V Enhanced by GameNative's own solution: the official app
- `upstream-report-gta5-activation.md`: Reports for GameNative: Rockstar's own launcher under the arm64ec Proton, and "Activation Required" for GTA V Legacy

## Files

### FULL-STEAM.md

- **Title:** GTA V Legacy: start it once through Valve's full Steam client, on the phone
- **Labels used:** none
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| Be clear about the odds first | D8.31 |
| What the logging run showed (Fold 7, 2 December) | D8.28, D8.29, D8.30, D8.33, M8.1, D16.41 |
| Two ways past it | M8.2 |
| · A. No build: wait longer (tried 3 December: stuck) | D8.32 |
| · C. No build: let Valve's client update itself (next, about 15 minutes) | D8.33, D8.34, D8.35 |
| · B. The build: GameNative patch 0005 | D8.36, D8.37, M16.7 |
| The one-time start (C or B) | D8.38 |

### KEEP-THE-DOWNLOAD.md

- **Title:** Keeping GTA V Enhanced's download through the F7 app's one uninstall
- **Labels used:** none
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| Steps | **not cited yet** |
| What is not certain | **not cited yet** |

### OFFICIAL-APP-ROUTE.md

- **Title:** GTA V Enhanced by GameNative's own solution: the official app
- **Labels used:** none
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| Why this is the legal option closest to GameNative's | **not cited yet** |
| The plan | **not cited yet** |
| What we expect, and why | **not cited yet** |
| A point for the owner to decide | **not cited yet** |

### README.md

- **Title:** GameNative patches (F7 build)
- **Labels used:** [F7] [other] [doc] [report] [inferred]
- **Cited as a whole by:** D4.17, D4.36

| Section | Chain lines |
|---|---|
| How they were checked | D4.36, D16.37 |
| Build | (by its parent section) |
| Before installing | D16.40 |
| GTA V Legacy: "Activation Required" | D1.21, D8.37, D8.38, D8.39, M8.4 |
| Upstreaming | (by its parent section) |
| The GPU's clock in the run log, and simpleperf over adb, version 1.4.34: patches 0120 and 0121 (23 Dec 2026) | (by its parent section) |
| Taps a 1 to 3 fps game can see, and the performance HUD back on, version 1.4.33: patches 0118 and 0119 (23 Dec 2026) | (by its parent section) |
| A run switcher in Edit container › Environment, version 1.4.32: patch 0117 (19 Dec 2026) | (by its parent section) |
| VKD3D-Proton build 10, an override of only the programs named, version 1.4.31: patch 0116 (19 Dec 2026) | (by its parent section) |
| VKD3D-Proton build 9, a dump of only the programs named, version 1.4.30: patch 0115 (19 Dec 2026) | (by its parent section) |
| The run log says how long the game's threads wait, and on what, version 1.4.28: patch 0113 (18 Dec 2026) | (by its parent section) |
| VKD3D-Proton build 7, each shader named, version 1.4.27: patch 0112 (17 Dec 2026) | (by its parent section) |
| VKD3D-Proton build 6, keeping build 5's pipelines, version 1.4.26: patch 0111 (17 Dec 2026) | (by its parent section) |
| Game mode keeps the heavy apps down, version 1.4.25: patch 0110 (17 Dec 2026) | (by its parent section) |
| The fed heap in place stands alone, and geometry in place only where it can be, version 1.4.24: patch 0109 (17 Dec 2026) | (by its parent section) |
| The F7mem2 driver in the driver menu, version 1.4.23: patch 0108 (17 Dec 2026) | (by its parent section) |
| Direct memory in two steps, back-pressure, and smaller card heaps and windows, version 1.4.22: patch 0107 (17 Dec 2026) | (by its parent section) |
| The swap pressure for the runner and how the kernel pages, version 1.4.21: patch 0106 (17 Dec 2026) | (by its parent section) |
| Direct memory one tap each, and the F7mem1k driver, version 1.4.20: patch 0105 (17 Dec 2026) | (by its parent section) |
| The pipeline guard keys on the driver's build ID, version 1.4.19: patch 0104 (16 Dec 2026) | (by its parent section) |
| Driver… makes a glibc container bionic, version 1.4.18: patch 0103 (16 Dec 2026) | (by its parent section) |
| Memory savers one tap each, the F7host1 driver and VKD3D-Proton build 5, version 1.4.17: patch 0102 (16 Dec 2026) | (by its parent section) |
| What the game's memory is, by kind, version 1.4.16: patch 0101 (16 Dec 2026) | (by its parent section) |
| A fixed GPU memory budget for a LARP runner, version 1.4.15: patch 0100 (16 Dec 2026) | (by its parent section) |
| The F7spill Turnip from the driver menu, version 1.4.14: patch 0099 (16 Dec 2026) | (by its parent section) |
| Who asks for the big native blocks, and a block a write for a LARP runner, version 1.4.13: patch 0098 (16 Dec 2026) | (by its parent section) |
| What the game's mappings are, version 1.4.12: patch 0097 (16 Dec 2026) | (by its parent section) |
| Who ended the run, and what the game's memory is made of, version 1.4.11: patch 0096 (16 Dec 2026) | (by its parent section) |
| Memory that tells the truth to a LARP runner, and a record when Android ends the app, version 1.4.10: patch 0095 (16 Dec 2026) | (by its parent section) |
| Banners-AIO v27.0.0-20261215-r2 from the driver menu, version 1.4.9: patch 0094 (16 Dec 2026) | (by its parent section) |
| VKD3D-Proton build 4, a play service, Game mode when memory is low, refusal reasons, LARP presets, version 1.4.8: patch 0093 (15 Dec 2026) | (by its parent section) |
| Files…: copy, paste and edit inside a game's container, version 1.4.7: patch 0092 (15 Dec 2026) | (by its parent section) |
| Game mode: stop every app that is not essential while you play, version 1.4.6: patch 0091 (15 Dec 2026) | (by its parent section) |
| What became of a game's sound output, and the code at a fault, in ai-summary.md, version 1.4.5: patch 0090 (15 Dec 2026) | (by its parent section) |
| GameNative's rebuilt wrapper files by default, Max Device Memory under Gamescope, the runner's crash report and console output, version 1.4.4: patch 0089 (15 Dec 2026) | (by its parent section) |
| · How 0089 was checked | (by its parent section) |
| The runner's own logs in the session folder, and the callers of a fault: patch 0088 (15 Dec 2026) | (by its parent section) |
| · How 0088 was checked | (by its parent section) |
| Inline ray queries that never hit, DirectX DLLs kept native, a Gamescope driver preflight, version 1.4.3: patch 0087 (15 Dec 2026) | (by its parent section) |
| · How 0087 was checked | (by its parent section) |
| Gamescope on GameNative's newer files, the driver read from the game's memory map, a pipeline cache made new once: patch 0086 (15 Dec 2026) | (by its parent section) |
| · How 0086 was checked | (by its parent section) |
| The FSR runner's FidelityFX DLLs, VKD3D-Proton 3.2 relax_wave_size in every container, version 1.4.2: patch 0085 (15 Dec 2026) | (by its parent section) |
| · How 0085 was checked | (by its parent section) |
| Gamescope and the driver, stale DirectX DLLs, leftover processes: patch 0084 (15 Dec 2026) | (by its parent section) |
| · How 0084 was checked | (by its parent section) |
| Variables and launch arguments in one place, and every tests-menu item on every game: patches 0082 and 0083 (15 Dec 2026) | (by its parent section) |
| · What is where | (by its parent section) |
| · How 0082 was checked | (by its parent section) |
| VKD3D-Proton 3.2 and DXVK 3.2.1 in one tap, the shader model default, d3dcompiler_47.dll, a program that is not a Windows program: patches 0080 and 0081 (14 Dec 2026) | (by its parent section) |
| · Patch 0080: Graphics parts… | (by its parent section) |
| · Patch 0081: what the program is, and which shader compiler it gets | (by its parent section) |
| · How 0080 and 0081 were checked | (by its parent section) |
| The switcher on every game, playing from a drive, free space, ICU: patches 0077–0079 (14 Dec 2026) | (by its parent section) |
| · Patch 0077: the switcher on every game | (by its parent section) |
| · Patch 0078: play where it is, free space before a copy, clean-up | (by its parent section) |
| · Patch 0079: the ICU guard | (by its parent section) |
| · How they were checked | (by its parent section) |
| A Turnip LRZ switch, and a run log with a hint-session test: patches 0075 and 0076 (14 Dec 2026) | (by its parent section) |
| · Patch 0075: Turnip LRZ (F7) | (by its parent section) |
| · Patch 0076: the run log and the hint-session test | (by its parent section) |
| Where a stopped setup carried on, and what was not written again: patch 0074 (14 Dec 2026) | (by its parent section) |
| What the pick-up is doing, on screen, and the Wine that can do it: patch 0073 (14 Dec 2026) | (by its parent section) |
| Picking a setup up where it stopped, an earlier try included: patch 0072 (13 Dec 2026) | (by its parent section) |
| A drive that may be unplugged, and a setup paused at a low battery: patch 0071 (13 Dec 2026) | (by its parent section) |
| An install that is never stopped and runs on in the background: patch 0070 (13 Dec 2026) | (by its parent section) |
| A setup and a game on a USB drive, and the install that failed in four seconds: patch 0069 (13 Dec 2026) | (by its parent section) |
| The install that moved, slowly: patch 0068 (13 Dec 2026) | (by its parent section) |
| The install that stood at 0.0 %: patch 0067 (13 Dec 2026) | (by its parent section) |
| Installer mode, and a folder of evidence per launch: patches 0065 and 0066 (13 Dec 2026) | (by its parent section) |
| · Patch 0065: Run Installer / Setup.exe… | (by its parent section) |
| · Patch 0066: a session folder, ai-summary.md, Export AI Diagnostics | (by its parent section) |
| Rockstar's service, and a registry that is kept: patches 0045 and 0046 (11 Dec 2026) | (by its parent section) |
| Seeing why a launch fails, and GTA V's settings: patch 0009 (8 Dec 2026) | (by its parent section) |
| GameNative's closed parts and our open equivalents: patch 0011 (8 Dec 2026) | (by its parent section) |
| Finer aiming, and a Cool 30 profile: patch 0029 (9 Dec 2026) | (by its parent section) |
| Memory: free it, keep it free, see where it went: patch 0041 (10 Dec 2026) | (by its parent section) |
| The 23:29 run, and patch 0040 (9 Dec 2026) | (by its parent section) |
| The pad from the game's first second: patch 0038 (9 Dec 2026) | (by its parent section) |
| Seeing the controller: patch 0037 (9 Dec 2026) | (by its parent section) |
| Every heat and 30 fps lever in the switcher, and a log to judge them: patch 0028 (9 Dec 2026) | (by its parent section) |
| Saves you can go back to: patch 0027 (9 Dec 2026) | (by its parent section) |
| The display busy at start, and the pad plugged in again: patch 0026 (9 Dec 2026) | (by its parent section) |
| A sound check: patch 0025 (9 Dec 2026) | (by its parent section) |
| Every GTA V test in one menu: patch 0024 (9 Dec 2026) | (by its parent section) |
| The driver tests in one tap: patch 0023 (9 Dec 2026) | (by its parent section) |
| The controller waits for the game, and the frame cap in the set-up menu: patches 0021 and 0022 (9 Dec 2026) | (by its parent section) |
| A controller reaches the game: patch 0020 (9 Dec 2026) | (by its parent section) |
| PlayStation button labels for every game: patch 0019 (9 Dec 2026) | (by its parent section) |
| The G run: the path shim is what lets Gamescope start (9 Dec 2026), and patch 0018 | (by its parent section) |
| The second F7 run of Enhanced (set-up C, 9 Dec 2026), and patch 0017 | (by its parent section) |
| The first F7 run of Enhanced, and patch 0016 (9 Dec 2026) | (by its parent section) |
| One tap between set-ups: patch 0014 (9 Dec 2026) | (by its parent section) |
| GTA V start fixes at every launch: patch 0012 (9 Dec 2026) | (by its parent section) |
| Downloads in the background: patch 0006 | (by its parent section) |
| Select + Start reconnects the pad in every game, version 1.4.29: patch 0114 (19 Dec 2026) | (by its parent section) |

### upstream-report-gta5-activation.md

- **Title:** Reports for GameNative: Rockstar's own launcher under the arm64ec Proton, and "Activation Required" for GTA V Legacy
- **Labels used:** none
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| Issue A | **not cited yet** |
| Issue B | **not cited yet** |
| Related, same device (not part of either issue) | **not cited yet** |
