# Chain index: research/fps

Written by `python3 kit/f7.py chain index --write`; do not edit by hand. It maps this folder's research onto the chain of thought (`chain/`): for each file its sections and the chain lines that cite them. "not cited yet" marks a section no line cites, itself, above it or inside it: what is left to check and fold in (a fact may still be in the chain through another section or file). Look a line up with `python3 kit/f7.py chain show ID`; read a cited section with `chain read ID`; list a file's lines with `chain sources FILE [SECTION]`.

- Files: 46; cited by the chain: 23; not cited: 23.
- Sections: 494; in the chain: 146; not cited yet: 348.
- The same list for a program, `CHAIN-QUEUE.json` (`python3 kit/f7.py chain queue research/fps`): 0 ready to fold in, 0 need a label first, 329 staged in `chain-inbox/` (read, waiting to be folded in), 19 hold nothing to fold in.
- Labels: [F7] this phone's own logs, [F7-other] another person's Fold 7 (saying whose), [8E] another Snapdragon 8 Elite device (not a Fold 7), [other] other hardware, [doc] source or documentation, [vendor], [report], [inferred], [lead].

## Files no chain line cites

- `01-action-plan.md`: FPS research 01: action plan for holding 30 fps
- `README.md`: FPS research: holding at least 30 fps on a Galaxy Z Fold 7
- `notes/README.md`: Working notes behind the FPS research
- `notes/cross-framegen-upscaling.md`: Frame generation and upscaling on an Adreno 830 phone: what can and cannot help hold 30 fps
- `notes/cross-memory-stability.md`: Cross-cutting track: memory and process stability
- `notes/cross-pacing-measurement.md`: Frame pacing and measurement: what "holding 30 fps" means, where to cap, how to prove it without root
- `notes/device-cooling-charging.md`: External levers on a Galaxy Z Fold 7: coolers, charging and passive measures
- `notes/device-fold7-thermal-envelope.md`: Galaxy Z Fold 7 sustained performance: the thermal envelope in numbers
- `notes/device-samsung-software-levers.md`: Device track: One UI 9 / Android 17 software switches (no root) and a 30 fps floor
- `notes/gap-power-budget.md`: Galaxy Z Fold 7: the sustained power budget in watts, and what frame-capped games draw
- `notes/gtav-gamenative-state.md`: GameNative: current state and every performance-relevant feature and setting (GTA V track)
- `notes/gtav-measurements.md`: GTA V frame rates measured on Snapdragon 8 Elite devices under Windows-game translation layers
- `notes/prior-device.md`: Device track: what the earlier research already says (ledger)
- `notes/prior-gtav.md`: GTA V in GameNative on Snapdragon 8 Elite phones: what this repository's earlier research already says
- `notes/prior-ocarina.md`: Prior-research ledger: the Switch 2 Ocarina of Time remake on Adreno 830 class phones
- `notes/verification/README.md`: Fact-check files
- `notes/verification/cross-android17-platform.verify.md`: Verification of cross-android17-platform.md (adversarial check, 2 December 2026)
- `notes/verification/cross-framegen-upscaling.verify.md`: Verification: frame generation and upscaling on an Adreno 830 phone
- `notes/verification/cross-memory-stability.verify.md`: Verification of cross-memory-stability.md
- `notes/verification/device-cooling-charging.verify.md`: Verification of device-cooling-charging.md
- `notes/verification/device-fold7-thermal-envelope.verify.md`: Verification: Galaxy Z Fold 7 sustained performance, the thermal envelope in numbers
- `notes/verification/device-samsung-software-levers.verify.md`: Verification: device-samsung-software-levers (One UI 9 / Android 17 software switches)
- `notes/verification/ocarina-measurements.verify.md`: Verification of ocarina-ocarina-measurements.md

## Files

### 01-action-plan.md

- **Title:** FPS research 01: action plan for holding 30 fps
- **Labels used:** [F7] [F7-other] [8E] [other] [doc] [vendor] [report] [inferred] [lead]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| Bottom line | **not cited yet**; staged as XWL1 |
| Words used here | **not cited yet**; staged as XUD1 |
| 1. Start cool, then read the phone once | **not cited yet**; staged as XUD2, XUD3, XZD1, XZD2 |
| · 1.1 Every session: start cool | **not cited yet**; staged as XUD2, XUD3 |
| · 1.2 Once: read the phone | **not cited yet**; staged as XZD1, XZD2 |
| 2. Ocarina of Time in Banana Native | **not cited yet**; staged as RD5, XWL1, YFD1, YFD2 … |
| · 2.1 Build | **not cited yet**; staged as research-fps-link18 |
| · 2.2 Settings | **not cited yet**; staged as YFD1, YFD2, YFD3, YFD4 |
| · 2.3 What to expect | **not cited yet**; staged as XWL1 |
| · 2.4 When outdoor scenes miss | **not cited yet**; staged as research-fps-link5-01 |
| · 2.5 Session survival | **not cited yet**; staged as RD5 |
| 3. GTA V in GameNative | **not cited yet**; staged as XWD1, YBD1, YBD4, YED4 … |
| · 3.1 Which edition | **not cited yet**; staged as YBD1 |
| · 3.2 Container and launcher | **not cited yet**; staged as YBD4 |
| · 3.3 In the game | **not cited yet**; staged as YED4 |
| · 3.4 What to expect | **not cited yet**; staged as research-fps-link7-01 |
| · 3.5 Experiments, in order | **not cited yet**; staged as XWD1 |
| · 3.6 Enhanced: the short test | **not cited yet**; staged as research-fps-link8 |
| 4. When the floor breaks | **not cited yet**; staged as XWL4 |
| 5. Not worth the time | **not cited yet**; staged as XUD4 |
| 6. What would change this plan | **not cited yet**; staged as research-fps-link10-01 |

### 02-fold-7-heat-power-and-samsung-limits.md

- **Title:** FPS research 02: The Fold 7 as a heat and power problem, and what Samsung's software does to a sideloaded game
- **Labels used:** [F7] [F7-other] [8E] [other] [doc] [vendor] [report] [inferred] [lead]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| Bottom line | **not cited yet**; staged as XUL2 |
| 1. What the hardware can sustain | (inside it) |
| · 1.1 Cooling hardware | D5.8 |
| · 1.2 Every published stress run on a bare Fold 7 | D1.11 |
| · 1.3 What the owner's phone allowed on 1 December | **not cited yet**; staged as XUD5 |
| · 1.4 The time course | **not cited yet**; staged as XUD6, XUD7 |
| · 1.5 The temperature ceiling | **not cited yet**; staged as XUD8, XUD9 |
| · 1.6 CPU: the data conflict | **not cited yet**; staged as XUD10, XUD11 |
| · 1.7 The watt budget | **not cited yet**; staged as XUD12, XUD13, XUD14 |
| 2. The headroom rule | **not cited yet**; staged as XUD15 |
| 3. Heat or policy: Samsung's clock clamp | (inside it) |
| · 3.1 What was measured, and what did not lift it | D4.4 |
| · 3.2 Telling policy from heat on the owner's phone | **not cited yet**; staged as XVD1, XVD2, XVD3 |
| 4. Software switches | D5.47, D17.45 |
| 5. Coolers | D5.51 |
| 6. Charging | **not cited yet**; staged as XZD3, XZD4, XZD5, XZD6 … |
| 7. Passive measures and posture | **not cited yet**; staged as XVD4, XVD5, XVD6 |
| What changes against the earlier reports | **not cited yet**; staged as research-fps-link5-02 |
| Open questions and what would settle them | **not cited yet**; staged as XVD7 |
| Sources | **not cited yet** |

### 03-ocarina-of-time-in-banana-native.md

- **Title:** FPS research 03: Ocarina of Time (Switch 2) in Banana Native: what holds 30 fps and what does not
- **Labels used:** [F7] [F7-other] [8E] [other] [doc] [vendor] [report] [inferred] [lead]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| Bottom line | **not cited yet**; staged as XWL1 |
| 1. Where the project stands | D18.2, D18.3, D18.4, D18.24 |
| 2. How the frame rate works in this game | **not cited yet**; staged as XWD3 |
| 3. What has been measured on this chip | **not cited yet**; staged as XVD8, XVD9, YAD1, research-fps-link18 |
| · 3.1 The owner's Fold 7, 1 December 2026: every session started hot [F7] | **not cited yet**; staged as XVD8 |
| · 3.2 Fan-cooled: AYN Odin 3, Banana Native v0.3.51 and test builds based on it, system driver 512.800.72, Performance preset [8E] | **not cited yet**; staged as YAD1 |
| · 3.3 Other thin Samsung phones in Kokiri Forest (DroidPlay Core unless noted) | **not cited yet**; staged as research-fps-link18 |
| · 3.4 Thermal records, and how short they are | **not cited yet**; staged as XVD9 |
| 4. Why outdoor scenes sit at 20 | D3.20 |
| 5. The levers, ranked | D18.12 |
| 6. Driver | D18.13, D18.17, D18.18 |
| 7. Heat and clocks | D18.23 |
| 8. Session survival in brief | **not cited yet**; staged as XWD4 |
| 9. Other runners as a plan B | M3.5 |
| 10. What to expect on a Fold 7, scene by scene | **not cited yet**; staged as XWD5 |
| What changes against the earlier reports | **not cited yet**; staged as YAD2 |
| Open questions and what would settle them | **not cited yet**; staged as XVL2 |
| Sources | **not cited yet** |

### 04-gta-v-in-gamenative.md

- **Title:** FPS research 04: GTA V in GameNative: holding 30 fps under translation
- **Labels used:** [F7] [F7-other] [8E] [other] [doc] [vendor] [report] [inferred] [lead]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| Bottom line | **not cited yet**; staged as research-fps-link17 |
| 1. Where things stand | D1.14, D16.8 |
| 2. What limits the frame rate | **not cited yet**; staged as YBD2, YBD3 |
| 3. What has been measured | D7.38 |
| 4. The cap: 30 against 40 | D17.27 |
| 5. Stack settings | **not cited yet**; staged as ED35, YBD10, YBD4, YBD5 … |
| 6. In-game settings | **not cited yet**; staged as YED1, YED2, YED3, YED4 … |
| 7. Session survival | D14.43 |
| 8. The Enhanced edition | D8.14 |
| 9. Frame generation and scaling in brief | **not cited yet**; staged as YAD25 |
| What changes against the earlier reports | **not cited yet**; staged as XZD8 |
| Open questions and what would settle them | **not cited yet**; staged as research-fps-link7-03 |
| Sources | **not cited yet** |

### 05-frame-pacing-frame-generation-upscaling.md

- **Title:** FPS research 05: Frame pacing, where to cap, and what frame generation and upscaling can and cannot do
- **Labels used:** [F7] [F7-other] [8E] [other] [doc] [vendor] [report] [inferred] [lead]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| Bottom line | **not cited yet**; staged as research-fps-link7-01 |
| 1. What a capped 30 looks like on this phone | **not cited yet**; staged as research-fps-link7-01 |
| 2. Refresh rate: which mode the panel is really in | D7.27, M7.1 |
| 3. Where to cap, per stack | D7.32 |
| 4. Adaptive caps | **not cited yet**; staged as XWD2 |
| 5. Frame generation | **not cited yet**; staged as XWD6 |
| 6. Upscaling and resolution | **not cited yet**; staged as YED6 |
| 7. Counting frames honestly | **not cited yet**; staged as research-fps-link7-02 |
| What changes against the earlier reports | **not cited yet**; staged as XXD1 |
| Open questions and what would settle them | **not cited yet**; staged as TQO2 |
| Sources | **not cited yet** |
| Added 3 Dec 2026 (chain link 7) | D7.33 |

### 06-memory-and-platform-stability.md

- **Title:** FPS research 06: Memory and platform stability: what ends a 30-minute session before heat does
- **Labels used:** [F7] [F7-other] [8E] [other] [doc] [vendor] [report] [inferred] [lead]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| Bottom line | **not cited yet**; staged as XZD8, XZD9 |
| 1. Why memory belongs in a frame-rate study | **not cited yet**; staged as XZD10, XZD11, XZD12, XZD13 … |
| 2. Android 17's per-app memory limit (only after an update) | D7.29 |
| 3. Ocarina on 12 GB and on 16 GB | **not cited yet**; staged as XXD2, XXD3, YAD3, YAD4 … |
| · 3.1 The measured kills | **not cited yet**; staged as XXD2, YAD3, YFD5, YFD7 … |
| · 3.2 Settings in the released app | **not cited yet**; staged as YAD3, YED7, YED8, YFD5 … |
| · 3.3 Merged but unreleased | **not cited yet**; staged as XXD3, YAD3, YFD5, YFD6 … |
| · 3.4 The memory-map crash | **not cited yet**; staged as YAD3, YAD4, YAD5, YAD6 … |
| · 3.5 What to watch | **not cited yet**; staged as YAD3, YFD10, YFD11, YFD12 … |
| 4. GTA V | **not cited yet**; staged as XYD1, XYD2, XYD3, YCD1 … |
| · 4.1 The DXVK memory budget | **not cited yet**; staged as YCD1, YCD2 |
| · 4.2 The launcher's helper processes | **not cited yet**; staged as XYD1, XYD2, XYD3 |
| · 4.3 Resolution and texture settings as memory levers | **not cited yet**; staged as YED5, YED9 |
| 5. Process and background limits | **not cited yet**; staged as XZD16, XZD17, XZD18, XZD19 |
| 6. Firmware and platform | (inside it) |
| · 6.1 Where the owner's phone stands, and what an update does | **not cited yet**; staged as XZD20 |
| · 6.2 The Android base and the driver after an update to One UI 9 | **not cited yet**; staged as XZD21 |
| · 6.3 What the custom-driver crash depends on | D18.18 |
| · 6.4 Auto Blocker and sideloading rules | **not cited yet**; staged as XZD1, XZD22, XZD23, XZD24 |
| · 6.5 What Android 17 would and would not add for performance | **not cited yet**; staged as XZD25, XZD26 |
| 7. Checklists | **not cited yet**; staged as TSD1, TSD2, YFD13, YFL2 |
| · 12 GB model | **not cited yet**; staged as YFD13 |
| · 16 GB model (the owner's phone) | **not cited yet**; staged as YFL2 |
| · After every firmware update | **not cited yet**; staged as TSD1, TSD2 |
| What changes against the earlier reports | **not cited yet**; staged as XZD27 |
| Open questions and what would settle them | **not cited yet**; staged as XYO1 |
| Sources | **not cited yet** |

### 07-proving-a-30-fps-floor.md

- **Title:** FPS research 07: Proving a 30 fps floor: definition, tools, protocol and the order of experiments
- **Labels used:** [F7] [F7-other] [8E] [other] [doc] [vendor] [report] [inferred] [lead]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| Bottom line | **not cited yet**; staged as XXL2 |
| 1. The definition | **not cited yet**; staged as ED17, XXD4 |
| 2. Tools without root | **not cited yet**; staged as XVD10, XVD11, XVD12, XVD13 |
| 3. The kit today | D7.35, D7.36, D7.37 |
| 4. Day-one reads | **not cited yet**; staged as XZD2 |
| 5. The run protocol | **not cited yet**; staged as XVD14, XVD15 |
| 6. The order of experiments | **not cited yet**; staged as XXD6 |
| 7. Reading a failed run | D5.54 |
| What changes against the earlier reports | **not cited yet**; staged as research-fps-link7-02 |
| Open questions and what would settle them | **not cited yet**; staged as XVL2 |
| Sources | **not cited yet** |

### 08-claims-ledger.md

- **Title:** FPS research 08: claims ledger
- **Labels used:** [F7] [F7-other] [8E] [other] [doc] [vendor] [report] [inferred] [lead]
- **Cited as a whole by:** D4.13

| Section | Chain lines |
|---|---|
| How to read it | (the file as a whole) |
| Summary | (the file as a whole) |
| Ocarina of Time in Banana Native | (the file as a whole) |
| · Banana Native and sibling runners: state, releases and settings | (the file as a whole) |
| · Measured frame rates of the remake on Snapdragon 8 Elite and neighbouring chips | (the file as a whole) |
| · Adreno 830 drivers on the Fold 7 and the mesh-shader problem | (the file as a whole) |
| GTA V in GameNative | (the file as a whole) |
| · GameNative: current state and performance-relevant settings | (the file as a whole) |
| · Measured GTA V frame rates under translation layers | (the file as a whole) |
| · GTA V settings, files and launch options | (the file as a whole) |
| · FEX, Proton, DXVK / VKD3D-Proton and Turnip settings | (the file as a whole) |
| Gap-fill round | (the file as a whole) |
| · GTA V Enhanced on Snapdragon 8 Elite Android phones | (the file as a whole) |
| The Fold 7 itself | (the file as a whole) |
| · Galaxy Z Fold 7 sustained performance | (the file as a whole) |
| · One UI 9 and Android 17 software switches | (the file as a whole) |
| · Coolers, charging and passive measures | (the file as a whole) |
| Gap-fill round | (the file as a whole) |
| · The Fold 7's sustained power budget in watts | (the file as a whole) |
| Cross-cutting | (the file as a whole) |
| · Frame generation and upscaling | (the file as a whole) |
| · Memory and process stability | (the file as a whole) |
| · Frame pacing and measurement | (the file as a whole) |
| · Android 17 / One UI 9 platform | (the file as a whole) |
| Claims the fact-check refuted or could not confirm | (the file as a whole) |
| Further findings from the fact-checkers | (the file as a whole) |

### README.md

- **Title:** FPS research: holding at least 30 fps on a Galaxy Z Fold 7
- **Labels used:** [F7] [F7-other] [8E] [other] [doc] [vendor] [report] [inferred] [lead]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| The short answer | **not cited yet**; staged as XVL3 |
| Reports | **not cited yet**; staged as research-fps-link7-03 |
| How sure is this | **not cited yet**; staged as YAD9 |
| What this changes in the earlier reports | **not cited yet**; staged as research-fps-link5-03 |
| The kit | **not cited yet**; staged as research-fps-link7-03 |

### notes/README.md

- **Title:** Working notes behind the FPS research
- **Labels used:** none
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| Files | **not cited yet** |

### notes/cross-android17-platform.md

- **Title:** Android 17 / One UI 9 on the Galaxy Z Fold 7 (SM-F966U1): platform facts the 30 fps plan depends on
- **Labels used:** none
- **Cited as a whole by:** D16.50

| Section | Chain lines |
|---|---|
| Summary | (the file as a whole) |
| Firmware timeline (SM-F966U1 and its carrier twin SM-F966U) | (the file as a whole) |
| Claims | (the file as a whole) |
| Verbatim quotes (25 words or fewer) | (the file as a whole) |
| Measurement tables | (the file as a whole) |
| · A. Does the Android 17 fix (PR #2520) cost frames? AYN Odin 3, Adreno 830, Android 15 | (the file as a whole) |
| · B. Does ADPF on Android 17 hold the GPU clock? Honor PNM-N49, Adreno 840, Android 17, Turnip v32 | (the file as a whole) |
| · C. Memory Limiter tiers (AOSP default configuration) | (the file as a whole) |
| Levers | (the file as a whole) |
| Contradictions with the earlier reports | (the file as a whole) |
| Dead ends | (the file as a whole) |
| Open questions | (the file as a whole) |
| Things to re-check after every firmware update | (the file as a whole) |
| Sources | (the file as a whole) |

### notes/cross-framegen-upscaling.md

- **Title:** Frame generation and upscaling on an Adreno 830 phone: what can and cannot help hold 30 fps
- **Labels used:** [doc]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| Summary | **not cited yet**; staged as YAD10 |
| Verdict per stack | **not cited yet**; staged as YAD10 |
| Claims | **not cited yet**; staged as YAD10, YAD11, YAD12, YAD13 … |
| Verbatim quotes (25 words or fewer) | **not cited yet**; staged as YAD10 |
| Measurement tables | **not cited yet**; staged as TQD1, TYD1, YAD11, YAD16 … |
| · Ocarina: what resolution and the upscaler are worth (Adreno 840, Qualcomm 842.44, Kokiri Forest, 12 Nov 2026) | **not cited yet**; staged as TYD1 |
| · Ocarina on the same SoC as the Fold 7 (AYN Odin 3, Adreno 830, 26 Nov 2026) | **not cited yet**; staged as YFD2 |
| · Frame generation cost in Banana Native | **not cited yet**; staged as YAD11 |
| · Ocarina with LSFG over 30 minutes (AYN Thor, Adreno 740, Turnip Gen8 V32, Banana 0.3.51, 30 cap, DM_LSFG_MULT=2 DM_LSFG_TARGET=60) | **not cited yet**; staged as YAD16 |
| · Latency arithmetic (inferred) | **not cited yet**; staged as TQD1 |
| Levers | **not cited yet**; staged as YAD15 |
| Contradictions with the earlier reports | **not cited yet**; staged as TWD1 |
| Dead ends | **not cited yet**; staged as YAD32 |
| Open questions | **not cited yet**; staged as TWO1 |
| Sources | **not cited yet** |

### notes/cross-memory-stability.md

- **Title:** Cross-cutting track: memory and process stability
- **Labels used:** none
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| Summary | **not cited yet**; staged as TSD3 |
| Claims | **not cited yet**; staged as TSD10, TSD11, TSD12, TSD13 … |
| Verbatim quotes (25 words or fewer) | **not cited yet**; staged as TSD17, TSD18 |
| Measurement tables | **not cited yet**; staged as TQD2, TQD3, TQD4, TSD6 … |
| · A. Ocarina on a 12 GB phone, low-memory kills (Banana Native PR #700, 27 Nov 2026) | **not cited yet**; staged as TWD2, TWD3 |
| · B. Memory maps against the 65,530 limit | **not cited yet**; staged as TSD6 |
| · C. Android 17 Memory Limiter platform limits (AOSP documentation) | **not cited yet**; staged as TQD2, TQD3, TQD4 |
| · D. GTA V memory in a Wine container | **not cited yet**; staged as XYD1 |
| Levers | **not cited yet**; staged as TQD5 |
| Checklists | **not cited yet**; staged as TQD2, XYD3 |
| · 12 GB Fold 7 (256 GB and 512 GB models) | **not cited yet**; staged as TQD2 |
| · 16 GB Fold 7 (1 TB model) | **not cited yet**; staged as XYD3 |
| Contradictions with the earlier reports | **not cited yet**; staged as XXD2 |
| Dead ends | **not cited yet**; staged as TSD17 |
| Open questions | **not cited yet**; staged as TSO1 |
| Sources | **not cited yet** |

### notes/cross-pacing-measurement.md

- **Title:** Frame pacing and measurement: what "holding 30 fps" means, where to cap, how to prove it without root
- **Labels used:** [F7] [doc]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| Summary | **not cited yet**; staged as XXD5 |
| Definitions | **not cited yet**; staged as TQD6, TQD7, TQD8, research-fps-link7-03 |
| · What serious sources measure | **not cited yet**; staged as TQD6, TQD7, TQD8 |
| · Arithmetic of a capped floor (computed, 120 Hz panel, one refresh = 8.33 ms) | **not cited yet**; staged as research-fps-link7-03 |
| · Recommended definition of "maintains at least 30 fps" | **not cited yet**; staged as research-fps-link7-03 |
| Pacing on the Fold 7 panels | **not cited yet**; staged as TSD19, TSD20, TSD21, TSD22 … |
| Where to cap | **not cited yet**; staged as TQD10, TQD11, TQD12, TQD13 … |
| · PC and Linux evidence | **not cited yet**; staged as TQD10, TQD9 |
| · GameNative (GTA V) | **not cited yet**; staged as TQD11, TQD12, TQD13 |
| · Banana Native (Ocarina) | **not cited yet**; staged as YFD14, YFD15, YFD16, YFD17 … |
| No-root measurement on Android 17 | **not cited yet**; staged as TQD14, TQD15, TQD16, TQD17 … |
| · Recipe | **not cited yet**; staged as TQD14, TQD15, TQD16, TQD17 … |
| Adaptive caps | **not cited yet**; staged as TMD1, TMD2, TMD3, TMD4 … |
| Claims | **not cited yet**; staged as TQD18, TQD19, TQD20, TQD21 … |
| Levers | **not cited yet**; staged as research-fps-link7-03 |
| Contradictions with the earlier reports | **not cited yet**; staged as TWD4 |
| Dead ends | **not cited yet**; staged as TSD26 |
| Open questions | **not cited yet**; staged as TQD24 |
| Sources | **not cited yet** |

### notes/device-cooling-charging.md

- **Title:** External levers on a Galaxy Z Fold 7: coolers, charging and passive measures
- **Labels used:** none
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| Summary | **not cited yet**; staged as TMD10, TMD11, TMD6, TML2 |
| Claims | **not cited yet**; staged as TMD12, TMD13, TMD14, TMD15 … |
| Verbatim quotes | **not cited yet**; staged as TML2, TSD27, TSD28, TSD29 |
| Measurement tables | **not cited yet**; staged as TBD2, TED19, TMD18, TML2 … |
| · Cooler against no cooler (3DMark stress tests) | **not cited yet**; staged as TMD18, TML2 |
| · Temperatures with a strong cooler (maker-published, creator-run) | **not cited yet**; staged as TED19, TML2 |
| · Charging against not charging | **not cited yet**; staged as TML2, TQD30 |
| · Fold 7 surface temperatures at maximum load (Notebookcheck, room 22 °C) | **not cited yet**; staged as TBD2, TML2 |
| Estimate (inferred; working shown) | **not cited yet**; staged as TMD19, TML2 |
| Levers | **not cited yet**; staged as TML2 |
| Contradictions with the earlier reports | **not cited yet**; staged as TMD8, TML2 |
| Dead ends | **not cited yet**; staged as TBD13, TML2 |
| Open questions | **not cited yet**; staged as TBL4, TML2 |
| Sources | **not cited yet**; staged as TML2 |

### notes/device-fold7-thermal-envelope.md

- **Title:** Galaxy Z Fold 7 sustained performance: the thermal envelope in numbers
- **Labels used:** none
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| Summary | **not cited yet**; staged as TMD20 |
| Claims | **not cited yet**; staged as GD77, TSD30, TSD31, TSD32 … |
| Verbatim quotes | **not cited yet**; staged as research-fps-link5-03 |
| Measurement tables | **not cited yet**; staged as TBD5, TMD21, TND1, TND2 … |
| · GPU stress tests on a Galaxy Z Fold 7 | **not cited yet**; staged as TMD21 |
| · CPU throttling tests | **not cited yet**; staged as TND1, TND2 |
| · Same test, same lab, other Snapdragon 8 Elite phones (Notebookcheck) | **not cited yet**; staged as TBD5, TQD31, TQD32 |
| · Temperature ceilings under 3DMark stress | **not cited yet**; staged as TND3, TND4 |
| Working for the derived figures (all inferred) | **not cited yet**; staged as TBD9, TND5, TND6 |
| Levers | **not cited yet**; staged as TED8 |
| Contradictions with the earlier reports | **not cited yet**; staged as HD34 |
| Dead ends | **not cited yet**; staged as TND7 |
| Open questions | **not cited yet**; staged as RD1 |
| Sources | **not cited yet** |

### notes/device-samsung-software-levers.md

- **Title:** Device track: One UI 9 / Android 17 software switches (no root) and a 30 fps floor
- **Labels used:** none
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| Summary | **not cited yet**; staged as TSD46 |
| Claims | **not cited yet**; staged as HD72, TSD17, TSD46, TSD47 … |
| Verbatim quotes (25 words or fewer) | **not cited yet**; staged as TSD46 |
| Measurement tables | **not cited yet**; staged as TED15, TSD57 |
| Levers | **not cited yet**; staged as TSD58 |
| Myths and unproven tips | **not cited yet**; staged as TSD25 |
| Contradictions with the earlier reports | **not cited yet**; staged as TSD22 |
| Dead ends | **not cited yet**; staged as TBD13 |
| Open questions (to settle on the phone) | **not cited yet**; staged as TPO1 |
| Sources | **not cited yet** |

### notes/gap-gtav-enhanced.md

- **Title:** GTA V Enhanced (DX12, Steam app 3240220) on Snapdragon 8 Elite Android phones: does it start, in which container, at what frame rate
- **Labels used:** [doc] [inferred]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| Summary | **not cited yet**; staged as YDD1, YDD2 |
| Claims | D13.42, D15.28, D15.31, M15.9 |
| Verbatim quotes (25 words or fewer) | **not cited yet**; staged as TUD1, TUD2 |
| Measurement tables | (inside it) |
| · A. GameNative telemetry for GTA V Enhanced, 180 days to 1 Dec 2026 (uncontrolled) | **not cited yet**; staged as TYD2, TYD3 |
| · B. Linux and Windows proxies for Enhanced (x86, no CPU translation) | **not cited yet**; staged as TUD3, TUD4, TUD5 |
| · C. ARM64EC against x64 wrapper builds (GameNative PR #2343, 4 Nov 2026) | D15.35 |
| Decision table | **not cited yet**; staged as YBD11 |
| First-test protocol for the owner | **not cited yet**; staged as XYD4, XYD5, XYD6, XYD7 |
| Levers | **not cited yet**; staged as TUD3, TUD6 |
| Contradictions with the earlier reports | **not cited yet**; staged as XYD8, XYD9 |
| Dead ends | **not cited yet**; staged as UAD1, UAD2 |
| Open questions | **not cited yet**; staged as research-fps-link8-01 |
| Sources | **not cited yet** |

### notes/gap-power-budget.md

- **Title:** Galaxy Z Fold 7: the sustained power budget in watts, and what frame-capped games draw
- **Labels used:** none
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| Summary | **not cited yet**; staged as research-fps-link5-04 |
| Claims | **not cited yet**; staged as GD73, TND10, TND11, TND12 … |
| Verbatim quotes | **not cited yet**; staged as research-fps-link5-04 |
| Measurement tables | **not cited yet**; staged as GD73, HD48, TBD2, TND25 … |
| · A. Measured watts (and watts derived from measured runtimes) | **not cited yet**; staged as GD73, TND25 |
| · B. Heat balance from Notebookcheck's surface grids (inferred) | **not cited yet**; staged as TBD2, TND26, TND27 |
| · C. Energy per frame (inferred) | **not cited yet**; staged as TRD1, TRD2 |
| · D. Display share (measured and derived) | **not cited yet**; staged as TRD3, TRD4, TRD5, TRD6 … |
| · E. Battery percentage as a watt meter on the Fold 7 (inferred, 17.1 Wh) | **not cited yet**; staged as HD48 |
| Estimated steady-state budget for a bare Fold 7 at 22 °C (inferred) | **not cited yet**; staged as TND28 |
| Rule for the first five minutes of a capped run (inferred) | **not cited yet**; staged as TND29 |
| Levers | **not cited yet**; staged as TRD10, TRD11, TRD8, TRD9 |
| Contradictions with the earlier reports | **not cited yet**; staged as TND30 |
| Dead ends | **not cited yet**; staged as QAD6, TTD1, TTD2 |
| Open questions | **not cited yet**; staged as TRO1 |
| Sources | **not cited yet** |

### notes/gtav-gamenative-state.md

- **Title:** GameNative: current state and every performance-relevant feature and setting (GTA V track)
- **Labels used:** [inferred]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| Summary | **not cited yet**; staged as research-fps-link16-01 |
| Claims | **not cited yet**; staged as TRD12, TZD1, TZD10, TZD3 … |
| Verbatim quotes (25 words or fewer) | **not cited yet**; staged as TUD10, TUD11, TUD7, TUD8 … |
| Measurement tables | **not cited yet**; staged as TRD12, TRD19, TRD21, TTD3 … |
| · GTA V Legacy (Steam 271590), Snapdragon 8 Elite / Adreno 830 devices | **not cited yet**; staged as TRD19, TTD3 |
| · GTA V Enhanced (Steam 3240220), Adreno 830 devices | **not cited yet**; staged as TRD21, TTD4, TTD5 |
| · FEXCore presets (FEXCorePresetManager.java, master) | **not cited yet**; staged as TUD12, TUD13 |
| · Adaptive cap ladder (AdaptiveFpsCap.kt, master) | **not cited yet**; staged as TRD12 |
| Levers | **not cited yet**; staged as YBD12, YBD13, YBD4 |
| Contradictions with the earlier reports | **not cited yet**; staged as TZD3 |
| Dead ends | **not cited yet**; staged as TZD13 |
| Open questions | **not cited yet**; staged as XYD9 |
| Sources | **not cited yet** |

### notes/gtav-measurements.md

- **Title:** GTA V frame rates measured on Snapdragon 8 Elite devices under Windows-game translation layers
- **Labels used:** none
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| Summary | **not cited yet**; staged as TUD14 |
| Claims | **not cited yet**; staged as TPD9, TUD14, TUD15, TUD16 … |
| Verbatim quotes | **not cited yet**; staged as TRD16 |
| Measurement tables | **not cited yet**; staged as TRD13, TRD14, TRD15, TRD16 … |
| · A. GameNative telemetry, Adreno 830 devices (180 days to 1 Dec 2026) | **not cited yet**; staged as TTD3, TTD6, TTD7 |
| · B. Runs with stated settings | **not cited yet**; staged as TUD20 |
| · C. Video titles confirmed through YouTube oEmbed (no readable numbers) | **not cited yet**; staged as research-fps-link7-04 |
| · D. Ratios | **not cited yet**; staged as TRD13, TRD14, TRD15, TRD16 |
| Levers | **not cited yet**; staged as TUD22 |
| Contradictions with the earlier reports | **not cited yet**; staged as TPD9 |
| Dead ends | **not cited yet**; staged as TZD11, TZD12 |
| Open questions | **not cited yet**; staged as research-fps-link8-01 |
| Sources | **not cited yet** |

### notes/gtav-settings.md

- **Title:** GTA V settings, files and launch options ranked by the CPU and GPU work they remove
- **Labels used:** none
- **Cited as a whole by:** D7.22

| Section | Chain lines |
|---|---|
| Summary | (the file as a whole) |
| Ranked table: what to set on a CPU-limited translated phone at 1280x720 | (the file as a whole) |
| Claims | (the file as a whole) |
| Verbatim quotes (25 words or fewer) | (the file as a whole) |
| Measurement tables | (the file as a whole) |
| · A. Where the CPU time goes under GameNative (AYN Thor, Snapdragon 8 Gen 2, all settings Low, 720p; tarikbc PERFORMANCE.md, 10 Oct 2026) | (the file as a whole) |
| · B. Draw calls in one frame (Courrèges, 2 Nov 2015, PC, DirectX 11) | (the file as a whole) |
| · C. PC processors (Digital Foundry, 2 May 2015: 1920x1080, FXAA, maximum settings, Titan X) | (the file as a whole) |
| · D. VSync Half against Off under DXVK (AYN Thor, 60 s in the prologue, player standing still; tarikbc README) | (the file as a whole) |
| · E. Legacy against Enhanced on x86 handhelds (not translated) | (the file as a whole) |
| · F. settings.xml field to menu option (field names verified; the pairing is by name unless marked) | (the file as a whole) |
| Levers | (the file as a whole) |
| Contradictions with the earlier reports | (the file as a whole) |
| Dead ends | (the file as a whole) |
| Open questions | (the file as a whole) |
| Sources | (the file as a whole) |

### notes/gtav-translation-stack.md

- **Title:** GTA V track: the translation stack (FEX, Box64, Proton ARM64EC, DXVK / VKD3D-Proton, Turnip)
- **Labels used:** [doc] [inferred]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| Summary | **not cited yet**; staged as YBD5 |
| Claims | D13.3, D13.9 |
| Verbatim quotes (25 words or fewer) | D13.57 |
| Measurement tables | **not cited yet**; staged as TUD28, TUD29, YBD5, research-fps-link12 |
| · GTA V Legacy, AYN Thor (Snapdragon 8 Gen 2, Adreno 740), 10 Oct 2026 | **not cited yet**; staged as TUD28 |
| · Wine-side changes on an 8 Elite (AYN Odin 3), November 2026 | **not cited yet**; staged as YBD5 |
| · Turnip KGSL zero-timeout fix (Mesa MR 44838, 8 Oct 2026) | **not cited yet**; staged as research-fps-link12 |
| · ntsync-android wait-deadline overshoot (not a 30 fps lever; shown so nobody re-tests it for that purpose) | **not cited yet**; staged as TUD29 |
| Candidate A/B items for GTA V, ranked by evidence | **not cited yet**; staged as VWD2 |
| Levers | **not cited yet**; staged as TUD30 |
| Contradictions with the earlier reports | **not cited yet**; staged as TUD31 |
| Dead ends | **not cited yet**; staged as research-fps-link13-02 |
| Open questions | **not cited yet**; staged as YBD14, YBD15, YBD16, YBD17 … |
| Sources | **not cited yet** |

### notes/ocarina-adreno830-driver-mesh.md

- **Title:** Adreno 830 drivers on the Fold 7 and the mesh-shader problem: what sets Ocarina's GPU cost and what could change it
- **Labels used:** [F7] [vendor]
- **Cited as a whole by:** D18.14

| Section | Chain lines |
|---|---|
| Summary | (the file as a whole) |
| Claims | (the file as a whole) |
| Verbatim quotes that pin a number or a setting | (the file as a whole) |
| Measurement tables | (the file as a whole) |
| · A. Stock driver builds seen on Adreno 830 phones (FauxVkDB, read 2 Dec 2026) | (the file as a whole) |
| · B. Ocarina driver comparisons on Adreno 830 | (the file as a whole) |
| · C. Where a GPU frame goes on Qualcomm 891.14 (POCO F7 Ultra, Swap2-Native) | (the file as a whole) |
| · D. Hardware mesh shaders against compute lowering where both exist | (the file as a whole) |
| Levers | (the file as a whole) |
| Contradictions with the earlier reports | D18.13 |
| Dead ends | (the file as a whole) |
| Open questions | (the file as a whole) |
| Sources | (the file as a whole) |

### notes/ocarina-banana-state.md

- **Title:** Banana Native and sibling runners: state on 2 December 2026, and every frame-rate setting
- **Labels used:** [F7] [inferred]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| Summary | **not cited yet**; staged as TRD17, TYD4 |
| Claims | D4.31 |
| Short verbatim quotes | **not cited yet**; staged as TRD17, TRD18 |
| Measurement tables | **not cited yet**; staged as TMD4, TRD17, TWD5, TYD5 … |
| · A. Banana Native, Ocarina, same SoC (Adreno 830), Qualcomm system driver | **not cited yet**; staged as TWD5 |
| · B. Lever effects | **not cited yet**; staged as TMD4, TYD5 |
| · C. Sibling runners on Adreno 830 | **not cited yet**; staged as TRD17, UBD1, UBD2, UBD3 … |
| Every frame-rate or pacing setting (exact names) | **not cited yet**; staged as TFD3, UCD1, UCD2, UCD3 … |
| Levers | **not cited yet**; staged as TPD1, TPD2, TPD3, TPD4 |
| Contradictions with the earlier reports | **not cited yet**; staged as XSD1 |
| Dead ends | **not cited yet**; staged as TWD6, TWD7 |
| Open questions | **not cited yet**; staged as YFD19 |
| Sources | **not cited yet** |

### notes/ocarina-measurements.md

- **Title:** Measured frame rates of the Switch 2 Ocarina of Time remake on Snapdragon 8 Elite (Adreno 830) and neighbouring chips
- **Labels used:** [F7] [doc]
- **Cited as a whole by:** D7.2

| Section | Chain lines |
|---|---|
| Summary | (the file as a whole) |
| Claims | D3.19 |
| Short verbatim quotes | (the file as a whole) |
| Measurement tables | (inside it) |
| · M1. Samsung phones and foldables (the nearest analogs to a Fold 7) | D3.19 |
| · M2. AYN Odin 3 and OnePlus Pad 3 (Adreno 830, large devices) | (the file as a whole) |
| · M3. POCO F7 Ultra (Adreno 830, 16 GB), Swap2-Native | D18.13 |
| · M4. Other devices | (the file as a whole) |
| · M5. Heat and session length, all devices | (the file as a whole) |
| Scene ladder for Adreno 830 (rendered frames, no frame generation) | (the file as a whole) |
| Levers | (the file as a whole) |
| Contradictions with the earlier reports | (the file as a whole) |
| Dead ends | (the file as a whole) |
| Open questions | (the file as a whole) |
| Sources | (the file as a whole) |

### notes/prior-device.md

- **Title:** Device track: what the earlier research already says (ledger)
- **Labels used:** [F7]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| Summary: the earlier position on holding 30 fps | **not cited yet**; staged as research-fps-link7-04 |
| Ledger (108 entries) | **not cited yet**; staged as GD65, HD34, TPD5, TPD6 … |
| · A. Hardware and firmware facts | **not cited yet**; staged as GD65, TTD8 |
| · B. Stress tests, heat and the throttling timeline | **not cited yet**; staged as HD34 |
| · C. Frame rates the earlier research expects to hold | **not cited yet**; staged as TRD19 |
| · D. Samsung software and clock controls | **not cited yet**; staged as TSD56, TTD10, TTD9 |
| · E. Android APIs (thermal headroom, ADPF, game mode, memory killer) | **not cited yet**; staged as TPD5 |
| · F. Refresh rate and frame pacing | **not cited yet**; staged as research-fps-link7-02 |
| · G. Coolers, charging and test conditions | **not cited yet**; staged as research-fps-link5-05 |
| · H. Memory on 12 GB and 16 GB | **not cited yet**; staged as TRD23 |
| · I. Measurement method and pass rules (the kit) | **not cited yet**; staged as TPD6, TPD7, TPD8 |
| · J. On-device evidence so far | **not cited yet**; staged as research-fps-link8-01 |
| Inconsistencies between reports | **not cited yet**; staged as research-fps-link5-05 |
| Claims never sourced | **not cited yet**; staged as research-fps-link5-05 |
| Open questions and planned experiments | **not cited yet**; staged as research-fps-link5-05 |
| · Open questions | **not cited yet**; staged as research-fps-link5-05 |
| · Experiments the earlier research planned (device track) | **not cited yet**; staged as research-fps-link5-05 |
| What a new study should check first | **not cited yet**; staged as research-fps-link10-02 |

### notes/prior-gtav.md

- **Title:** GTA V in GameNative on Snapdragon 8 Elite phones: what this repository's earlier research already says
- **Labels used:** [F7] [doc]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| How to read it | **not cited yet** |
| Summary: the earlier position on holding 30 fps | **not cited yet**; staged as research-fps-link8-01 |
| Ledger | **not cited yet**; staged as TPD9, TRD19, TRD20, TSD12 … |
| · 1. Position on holding 30 fps, targets and edition choice | **not cited yet**; staged as research-fps-link7-04 |
| · 2. Where the time goes | **not cited yet**; staged as TPD9, TVD1, TVD2, TVD3 … |
| · 3. Measurements and database figures | **not cited yet**; staged as TRD19, TVD5, TVD6 |
| · 4. Container, Wine and launcher settings | **not cited yet**; staged as TSD12 |
| · 5. FEX and CPU translation settings | **not cited yet**; staged as research-fps-link13-02 |
| · 6. DXVK, VKD3D-Proton and presentation | **not cited yet**; staged as YCD3, YCD4, YCD5 |
| · 7. Vulkan driver and firmware | **not cited yet**; staged as YAD34, YAD35 |
| · 8. In-game settings | **not cited yet**; staged as UCD5, UCD6 |
| · 9. Phone, Android and Samsung settings | **not cited yet**; staged as TTD9 |
| · 10. Frame cap strategy | **not cited yet**; staged as TRD20 |
| · 11. A/B list, protocols and pass/fail rules | **not cited yet**; staged as research-fps-link13-02 |
| · 12. Reliability and crash causes | **not cited yet**; staged as TRD19 |
| · 13. Status of the owner's copy | **not cited yet**; staged as research-fps-link8-01 |
| · 14. Leads in reports 09 and 10 that report 11 did not judge | **not cited yet**; staged as TVD7, TVD8, TVD9 |
| Inconsistencies between reports | **not cited yet**; staged as TVD10 |
| Claims never sourced | **not cited yet**; staged as TPD9 |
| Open questions and planned experiments | **not cited yet**; staged as research-fps-link16-01 |
| What a new study should check first | **not cited yet**; staged as TRD21 |

### notes/prior-ocarina.md

- **Title:** Prior-research ledger: the Switch 2 Ocarina of Time remake on Adreno 830 class phones
- **Labels used:** [F7] [doc]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| Summary: the earlier position on holding 30 fps | **not cited yet**; staged as XXL4 |
| Ledger | **not cited yet**; staged as HD34, RD18, TPD5, TRD22 … |
| · 1. Position and targets | **not cited yet**; staged as TWD8, TWD9 |
| · 2. Bottleneck analysis | **not cited yet**; staged as TWD10, TWD11, TWD12, TWD13 … |
| · 3. Measurements | **not cited yet**; staged as TRD22, TWD16, TWD17, TWD18 |
| · 4. Settings and their effect | **not cited yet**; staged as TWD19 |
| · 5. Frame caps and game speed | **not cited yet**; staged as XXL4 |
| · 6. Thermal behaviour | **not cited yet**; staged as RD18 |
| · 7. Memory limits that end sessions | **not cited yet**; staged as TPD5, TXD1, TXD2, TXD3 … |
| · 8. Frame generation and upscaling | **not cited yet**; staged as TXD10, TXD6, TXD7, TXD8 … |
| · 9. Drivers and mesh shaders | **not cited yet**; staged as YFD20, YFD21, YFD22 |
| · 10. Shader compilation and first start | **not cited yet**; staged as TXD11, TXD12, TXD13 |
| · 11. What the kit holds and plans to measure | **not cited yet**; staged as research-fps-link18-02 |
| · 12. Measurement plans and experiment designs in the reports | **not cited yet**; staged as research-fps-link18-02 |
| · 13. Leads in reports 09 and 10 that report 11 did not judge | **not cited yet**; staged as HD34, TXD14, TXD15, TXD16 … |
| Inconsistencies between reports | **not cited yet**; staged as research-fps-link7-02 |
| Claims never sourced | **not cited yet**; staged as TRD22, TRD23 |
| Open questions and planned experiments | **not cited yet**; staged as research-fps-link7-04 |
| What a new study should check first | **not cited yet**; staged as research-fps-link18-02 |

### notes/verification/README.md

- **Title:** Fact-check files
- **Labels used:** none
- **Cited as a whole by:** no line

### notes/verification/cross-android17-platform.verify.md

- **Title:** Verification of cross-android17-platform.md (adversarial check, 2 December 2026)
- **Labels used:** none
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| Verdicts | **not cited yet**; staged as TTD11, TTD12, TTD13, TTD14 … |
| Corrections the final report needs | **not cited yet**; staged as TRD24 |
| New findings (not in the researcher's notes) | **not cited yet**; staged as TSD17, TTD17, TTD18 |
| Working notes | **not cited yet**; staged as research-fps-link10-02 |

### notes/verification/cross-framegen-upscaling.verify.md

- **Title:** Verification: frame generation and upscaling on an Adreno 830 phone
- **Labels used:** none
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| Claims | **not cited yet**; staged as YAD10 |
| New findings | **not cited yet**; staged as TMD4, TXD18, TXD19, TXD20 … |

### notes/verification/cross-memory-stability.verify.md

- **Title:** Verification of cross-memory-stability.md
- **Labels used:** none
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| Verdict table | **not cited yet**; staged as TQD2, UBD5, UBD6 |
| New findings (not in the researcher's notes, or correcting them) | **not cited yet**; staged as TQD3, UBD10, UBD11, UBD12 … |
| Could not be opened | **not cited yet**; staged as research-fps-link7-04 |

### notes/verification/cross-pacing-measurement.verify.md

- **Title:** Verification of cross-pacing-measurement.md
- **Labels used:** none
- **Cited as a whole by:** D18.29

| Section | Chain lines |
|---|---|
| New findings (not in the researcher's notes, or correcting them) | (the file as a whole) |
| Not reached | (the file as a whole) |

### notes/verification/device-cooling-charging.verify.md

- **Title:** Verification of device-cooling-charging.md
- **Labels used:** none
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| Verdicts | **not cited yet**; staged as TPD10, TPD11 |
| Searches run to refute | **not cited yet**; staged as research-fps-link5-05 |
| New findings | **not cited yet**; staged as TPD12, TPD13, TPD14, TPD15 |

### notes/verification/device-fold7-thermal-envelope.verify.md

- **Title:** Verification: Galaxy Z Fold 7 sustained performance, the thermal envelope in numbers
- **Labels used:** none
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| Claims | **not cited yet**; staged as TPD16 |
| New findings the researcher missed | **not cited yet**; staged as TMD20, TTD19, TTD20, TTD21 … |
| Tool notes | **not cited yet**; staged as research-fps-link7-04 |

### notes/verification/device-samsung-software-levers.verify.md

- **Title:** Verification: device-samsung-software-levers (One UI 9 / Android 17 software switches)
- **Labels used:** none
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| Verdicts | **not cited yet**; staged as GD31, TTD28, TTD29 |
| New findings (not in the researcher's notes) | **not cited yet**; staged as TSD17, TTD30, TTD31, TTD32 … |
| Not re-opened or not reachable | **not cited yet**; staged as research-fps-link10-02 |

### notes/verification/gap-gtav-enhanced.verify.md

- **Title:** Verification: GTA V Enhanced (DX12, Steam app 3240220) on Snapdragon 8 Elite Android phones
- **Labels used:** none
- **Cited as a whole by:** D8.48

| Section | Chain lines |
|---|---|
| Verdicts | D15.35 |
| Corrected statements for the report | (the file as a whole) |
| New findings | D7.32 |
| Dead ends in this check | (the file as a whole) |

### notes/verification/gap-power-budget.verify.md

- **Title:** Verification of gap-power-budget.md (Fold 7 sustained power budget; watts of frame-capped games)
- **Labels used:** none
- **Cited as a whole by:** D7.21

| Section | Chain lines |
|---|---|
| 1. Verdicts | (the file as a whole) |
| 2. Statements as the final report should carry them | (the file as a whole) |
| 3. New findings | (the file as a whole) |
| 4. Pages to keep out of the report, and leads not opened | (the file as a whole) |

### notes/verification/gtav-gamenative-state.verify.md

- **Title:** Verification of gtav-gamenative-state.md
- **Labels used:** none
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| Verdict table | **not cited yet**; staged as TZD2 |
| New findings (not in the researcher's notes) | D16.33 |
| Not done / limits | **not cited yet**; staged as research-fps-link16-01 |

### notes/verification/gtav-measurements.verify.md

- **Title:** Verification: GTA V frame rates measured on Snapdragon 8 Elite devices under Windows-game translation layers
- **Labels used:** none
- **Cited as a whole by:** D7.5, D7.6, D7.7, D7.13, D7.25, D7.38, D14.43

| Section | Chain lines |
|---|---|
| How the sources were read | (the file as a whole) |
| Claims | (the file as a whole) |
| Statements as the final report should carry them | (the file as a whole) |
| New findings | (the file as a whole) |
| Not found | (the file as a whole) |

### notes/verification/gtav-settings.verify.md

- **Title:** Verification: GTA V settings, files and launch options (gtav-gtav-settings.md)
- **Labels used:** none
- **Cited as a whole by:** D7.8

| Section | Chain lines |
|---|---|
| Verdicts | (the file as a whole) |
| New findings | (the file as a whole) |

### notes/verification/gtav-translation-stack.verify.md

- **Title:** Verification: GTA V track, the translation stack (FEX, Box64, Proton ARM64EC, DXVK / VKD3D-Proton, Turnip)
- **Labels used:** none
- **Cited as a whole by:** D1.10, D7.5, D15.20

| Section | Chain lines |
|---|---|
| Claims | (the file as a whole) |
| Statements as the report should carry them | (the file as a whole) |
| New findings (not in the researcher's notes, or contradicting them) | (the file as a whole) |
| Not checked | (the file as a whole) |

### notes/verification/ocarina-adreno830-driver-mesh.verify.md

- **Title:** Verification: Adreno 830 drivers on the Fold 7 and the mesh-shader problem
- **Labels used:** none
- **Cited as a whole by:** D3.20

| Section | Chain lines |
|---|---|
| Verdicts | (the file as a whole) |
| Corrected statements for the final report | (the file as a whole) |
| New findings (not in the notes, or stronger than the notes) | (the file as a whole) |
| Method and limits | (the file as a whole) |

### notes/verification/ocarina-banana-state.verify.md

- **Title:** Verification of ocarina-banana-state.md (adversarial check, 2 Dec 2026)
- **Labels used:** none
- **Cited as a whole by:** D7.4

| Section | Chain lines |
|---|---|
| Verdict table | (the file as a whole) |
| Corrections to carry into the report | (the file as a whole) |
| New findings (missed by the researcher) | (the file as a whole) |
| Pages that failed | (the file as a whole) |

### notes/verification/ocarina-measurements.verify.md

- **Title:** Verification of ocarina-ocarina-measurements.md
- **Labels used:** none
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| Verdicts | **not cited yet**; staged as TXD22, TXD23, TXD24, TXD25 … |
| New findings the researcher missed | **not cited yet**; staged as TXD27, TXD28, TXD29, TXD30 … |
| Not done | **not cited yet**; staged as research-fps-link18-02 |
