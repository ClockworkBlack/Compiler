# Chain index: research/adreno-830

Written by `python3 kit/f7.py chain index --write`; do not edit by hand. It maps this folder's research onto the chain of thought (`chain/`): for each file its sections and the chain lines that cite them. "not cited yet" marks a section no line cites, itself, above it or inside it: what is left to check and fold in (a fact may still be in the chain through another section or file). Look a line up with `python3 kit/f7.py chain show ID`; read a cited section with `chain read ID`; list a file's lines with `chain sources FILE [SECTION]`.

- Files: 19; cited by the chain: 15; not cited: 4.
- Sections: 426; in the chain: 152; not cited yet: 274.
- The same list for a program, `CHAIN-QUEUE.json` (`python3 kit/f7.py chain queue research/adreno-830`): 1 ready to fold in, 1 need a label first, 254 staged in `chain-inbox/` (read, waiting to be folded in), 18 hold nothing to fold in.
- Labels: [F7] this phone's own logs, [F7-other] another person's Fold 7 (saying whose), [8E] another Snapdragon 8 Elite device (not a Fold 7), [other] other hardware, [doc] source or documentation, [vendor], [report], [inferred], [lead].

## Files no chain line cites

- `notes/README.md`: Working notes behind the Adreno 830 report
- `notes/horizon.md`: Adreno 830 horizon: what changed for the Fold 7 between September and December 2026, and what is expected by March 2027
- `notes/performance-power-observability.md`: Adreno 830 on the Galaxy Z Fold 7: performance, power, the clock governor, and how to watch the GPU without root
- `notes/verification/README.md`: Fact-check files

## Files

### README.md

- **Title:** The Adreno 830 in the Fold 7: what it can use
- **Labels used:** [F7] [F7-other] [8E] [other] [doc] [vendor] [report] [inferred] [lead]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| 1. The short answer | **not cited yet**; staged as research-adreno-830-link11, research-adreno-830-link15 |
| · Per app | **not cited yet**; staged as research-adreno-830-link15 |
| · The five things that matter most | **not cited yet**; staged as research-adreno-830-link11 |
| 2. The chip | M11.1, D12.22, D12.41, D18.14 |
| · Identity | D11.1, D11.2 |
| · Clock steps and memory bus | D11.3, D11.6, D11.8 |
| · Tile memory (GMEM) and how each driver uses it | D11.37, D11.52, D15.6, D15.15, D19.36 |
| · Waves, registers and compute | D15.16, D15.18 |
| · Compression, formats, addresses | D11.39, D15.6 |
| · Ray tracing, mesh shading and the AQE | (by its parent section) |
| · What the Adreno 840 has that no update brings | D11.35 |
| · How fast it is, and what heat takes | D11.40, D11.41, D11.45 |
| 3. The drivers | D12.1, M12.9 |
| · 3.1 The phone's own driver | D11.16, D11.17, D11.32, D11.33, M11.2, D15.8 |
| · 3.2 Turnip builds that know the Adreno 830 | D1.24, D1.25, D12.19, D12.21, D12.23, D12.34, D15.20, D15.21, D17.6, D17.41 |
| · 3.3 Qualcomm drivers from other firmware | D12.47, D12.48 |
| · 3.4 How GameNative picks and loads a driver | D16.13, D16.14, D16.20, D16.23, M16.9, D17.1, D17.5, D17.7, D17.16, M17.6 |
| · 3.5 Turnip's switches | D12.36, D12.42, D17.9 |
| 4. Per app | M1.2 |
| · 4.1 GTA V Enhanced (DirectX 12) in GameNative | D8.27, D11.47, D12.18, D12.56, D12.57, D15.7, M15.3, D16.21, D16.22, D17.12, D17.13, D17.14 |
| · 4.2 GTA V Legacy (DirectX 11) in GameNative | M14.10, D16.15, D16.16, D17.17, D17.19, D17.35 |
| · 4.3 Ocarina of Time in Banana Native | M3.3, D11.4, D18.24, D18.27, D18.28, D18.30, D18.41, M18.13 |
| · 4.4 NFL Street Reborn in Dolphin | M1.3, D19.2, D19.4, D19.5, D19.6, D19.8, D19.10, D19.11, D19.13, D19.15, D19.16, D19.17, D19.18, D19.19, D19.20, D19.21, D19.22, D19.27, D19.28, M19.1 |
| · 4.5 Ship of Harkinian | D10.37, D19.43, D19.44, D19.48, M19.2 |
| 5. Settings in one place, and what not to touch | (inside it) |
| · 5.1 The settings | **not cited yet**; staged as research-adreno-830-link17 |
| · 5.2 Android's own levers, without root | M5.3, D7.28, D10.35, D10.36, D12.51, D18.29, D19.24 |
| · 5.3 What not to touch | D5.45 |
| 6. Measuring the GPU without root | M11.3 |
| · 6.1 The one-minute test (once, game closed) | D11.10 |
| · 6.2 Per run | D11.9, D11.11 |
| · 6.3 Android's GPU service and Perfetto | D10.31, D10.32, D10.33, D10.34, M10.11, D11.42 |
| · 6.4 What the kit could add | (by its parent section) |
| 7. Android 17 / One UI 9, and which firmware carries which driver | D10.4, D10.41, M10.12, D11.14, D11.15, D11.29, D11.30, D11.31, M11.4, D12.5, D14.28 |
| 8. What is coming, and what changed on 2–3 December | D11.34 |
| · 8.1 Announced | (by its parent section) |
| · 8.2 The calendar, to about March 2027 | D10.40, D16.45 |
| · 8.3 Rumours and absences | (by its parent section) |
| · 8.4 Translation layers and apps | D3.6, D13.10, D13.21, D15.26, D15.27, D18.3, D19.7 |
| · 8.5 Community drivers: the newest | (by its parent section) |
| · 8.6 The sweep of 2–3 December | D13.44 |
| 9. Tests, cheapest first | M11.5, M12.10, M15.12 |
| · 9.1 Read only, about 15 minutes in all | D19.23, M19.3 |
| · 9.2 One short app run each, no measurement | D16.24, M16.10, D17.15 |
| · 9.3 Measured, one per cool session | (by its parent section) |
| 10. Corrections for the repository | (inside it) |
| · 10.1 The DirectX 12 probe and GTA V Enhanced | **not cited yet**; staged as XPD1, XPD2 |
| · 10.2 GameNative, DXVK and Turnip | D14.21, D17.8 |
| · 10.3 Dolphin and NFL Street | **not cited yet**; staged as research-adreno-830-link19-01 |
| · 10.4 Measuring | **not cited yet**; staged as XMD1 |
| · 10.5 Platform and driver notes | D7.27 |
| · 10.6 Reports 01–11 (dated note and corrections log only) | D4.39 |
| 11. How this was checked | **not cited yet**; staged as research-adreno-830-link11 |
| 12. Files in this folder | **not cited yet** |

### notes/README.md

- **Title:** Working notes behind the Adreno 830 report
- **Labels used:** [F7] [F7-other] [8E] [other] [doc] [vendor] [report] [inferred] [lead]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| Files | **not cited yet** |
| Grades | **not cited yet**; staged as research-adreno-830-link11 |
| Claim ids and cross-references | **not cited yet**; staged as research-adreno-830-link11-01 |
| How the sources were reached | **not cited yet**; staged as research-adreno-830-link12-01 |

### notes/custom-drivers.md

- **Title:** Custom Vulkan drivers for the Adreno 830 (Galaxy Z Fold 7): state on 3 December 2026
- **Labels used:** [F7] [F7-other] [8E] [other] [doc] [vendor] [report] [inferred] [lead]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| Summary | **not cited yet**; staged as XPD3, XPD4, XPD5, XPD6 |
| Q1. Upstream Mesa: how Adreno 830 support entered Turnip, what is on, who works on it | D12.7, D12.43 |
| · Takeaway | (by its parent section) |
| · Cited Findings | (by its parent section) |
| · Inferences | (by its parent section) |
| · Gaps | (by its parent section) |
| Q2. Community Turnip builds for Adreno 8xx: newest release, base, patches, fixes, A830 issues | D12.4, D12.35, D12.52 |
| · Takeaway | (by its parent section) |
| · Cited Findings | (by its parent section) |
| · Inferences | (by its parent section) |
| · Gaps | (by its parent section) |
| Q3. Community-extracted Qualcomm drivers for Adreno 8xx | D12.47, D12.48 |
| · Takeaway | (by its parent section) |
| · Cited Findings | (by its parent section) |
| · Inferences | (by its parent section) |
| · Gaps | (by its parent section) |
| Q4. What each app bundles, offers and picks by default | D19.11 |
| · Takeaway | (by its parent section) |
| · Cited Findings | (by its parent section) |
| · Inferences | (by its parent section) |
| · Gaps | (by its parent section) |
| Q5. How loading works on Android 16 / One UI 8.0 | **not cited yet**; staged as XOD16 |
| · Takeaway | **not cited yet**; staged as XOD16 |
| · Cited Findings | **not cited yet**; staged as XOD16 |
| · Inferences | **not cited yet**; staged as XOD16 |
| · Gaps | **not cited yet**; staged as XOD16 |
| Q6. The variables that tune Turnip | D12.37 |
| · Takeaway | (by its parent section) |
| · Cited Findings | (by its parent section) |
| · Inferences | (by its parent section) |
| · Gaps | (by its parent section) |
| Claims | D12.37 |
| Driver table | M12.11 |
| Variable table | **not cited yet**; staged as XPD10, XPD11, XPD7, XPD8 … |
| What the Fold 7 can use | **not cited yet**; staged as UQD1, XPD12, XSD1, XSD2 … |
| · GameNative: GTA V Legacy (Direct3D 11, DXVK) and Enhanced (Direct3D 12, VKD3D-Proton) | **not cited yet**; staged as XPD12 |
| · Banana Native: Ocarina | **not cited yet**; staged as XSD1, XSD2 |
| · Dolphin: NFL Street Reborn | **not cited yet**; staged as XTD1, XTD2 |
| · Ship of Harkinian | **not cited yet** |
| · If a Winlator fork or Eden is ever used | **not cited yet**; staged as UQD1 |
| Contradictions with the repository | **not cited yet**; staged as XPD13, XPD14 |
| · Updates to the Ocarina driver note (research/fps/notes/ocarina-adreno830-driver-mesh.md) | **not cited yet**; staged as XPD13, XPD14 |
| Dead ends | **not cited yet**; staged as XPD22 |
| Open questions | **not cited yet**; staged as XPO1 |
| Sources | **not cited yet** |

### notes/emulator-ecosystem.md

- **Title:** What emulator and PC-on-Android communities know about the Adreno 830, and what of it a bare Fold 7 can use
- **Labels used:** [inferred]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| Summary | **not cited yet**; staged as XTD3, XTD4, XTD5, XTD6 … |
| Claims | **not cited yet**; staged as UED1, UED10, UED11, UED12 … |
| Per-emulator table | D19.49, M19.4 |
| What the Fold 7 can use | **not cited yet**; staged as UPD1, UPD2 |
| Dolphin on the Adreno 830 (NFL Street Reborn) | D14.44, D19.31 |
| · Takeaway | (by its parent section) |
| · Cited Findings | (by its parent section) |
| · Inferences | (by its parent section) |
| · Gaps | (by its parent section) |
| Switch emulators, and what carries over to Banana Native | **not cited yet**; staged as UED3, UQD2, UQL1, XTD4 … |
| · Takeaway | **not cited yet**; staged as UED3, UQD2, UQL1, XTD4 … |
| · Cited Findings | **not cited yet**; staged as UED3, UQD2, UQL1, XTD4 … |
| · Inferences | **not cited yet**; staged as UED3, UQD2, UQL1, XTD4 … |
| · Gaps | **not cited yet**; staged as UED3, UQD2, UQL1, XTD4 … |
| Winlator, GameNative, GameHub and DroidDeck (Windows games, GTA V) | **not cited yet**; staged as UED6, UED9, UND1, UNL1 |
| · Takeaway | **not cited yet**; staged as UED6, UED9, UND1, UNL1 |
| · Cited Findings | **not cited yet**; staged as UED6, UED9, UND1, UNL1 |
| · Inferences | **not cited yet**; staged as UED6, UED9, UND1, UNL1 |
| · Gaps | **not cited yet**; staged as UED6, UED9, UND1, UNL1 |
| Other emulators that show driver behaviour, and Ship of Harkinian | D19.33, D19.50 |
| · Takeaway | (by its parent section) |
| · Cited Findings | (by its parent section) |
| · Inferences | (by its parent section) |
| · Gaps | (by its parent section) |
| Same-chip handhelds against the bare Fold 7 | D19.32, M19.5 |
| · Takeaway | (by its parent section) |
| · Cited Findings | (by its parent section) |
| · Inferences | (by its parent section) |
| · Gaps | (by its parent section) |
| Contradictions with the repository | **not cited yet**; staged as research-adreno-830-link19-01 |
| Dead ends | **not cited yet**; staged as research-adreno-830-link3 |
| Open questions | **not cited yet**; staged as research-adreno-830-link19-01 |
| Sources | **not cited yet** |

### notes/horizon.md

- **Title:** Adreno 830 horizon: what changed for the Fold 7 between September and December 2026, and what is expected by March 2027
- **Labels used:** none
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| Summary | **not cited yet**; staged as UED18 |
| Claims | **not cited yet**; staged as UED18, UED19, UED20, UED21 … |
| Timeline, 4 September to 3 December 2026 | **not cited yet**; staged as UED5 |
| Forward look, to about March 2027 | **not cited yet**; staged as UED5, ULD1, ULD2, ULD3 |
| 1. Qualcomm: the Summit, official drivers, upstream work, and what newer chips have | **not cited yet**; staged as UED18, UEL2, research-adreno-830-link11-01 |
| · Takeaway | **not cited yet**; staged as UED18 |
| · Cited Findings | **not cited yet**; staged as UED18 |
| · Inferences | **not cited yet**; staged as UEL2 |
| · Gaps | **not cited yet**; staged as research-adreno-830-link11-01 |
| 2. Samsung: One UI 9, One UI 9.5 and the newest Fold 7 firmware | **not cited yet**; staged as UED22, ULD4, ULD5, ULD6 … |
| · Takeaway | **not cited yet**; staged as UED22, ULD4, ULD5, ULD6 … |
| · Cited Findings | **not cited yet**; staged as UED22, ULD4, ULD5, ULD6 … |
| · Inferences | **not cited yet**; staged as UED22, ULD4, ULD5, ULD6 … |
| · Gaps | **not cited yet**; staged as UED22, ULD4, ULD5, ULD6 … |
| 3. Google and Android 17: graphics changes, QPR3 and the custom-driver crash | **not cited yet**; staged as TTD15, UED25, UWD1, UWD2 … |
| · Takeaway | **not cited yet**; staged as TTD15, UED25, UWD1, UWD2 … |
| · Cited Findings | **not cited yet**; staged as TTD15, UED25, UWD1, UWD2 … |
| · Inferences | **not cited yet**; staged as TTD15, UED25, UWD1, UWD2 … |
| · Gaps | **not cited yet**; staged as TTD15, UED25, UWD1, UWD2 … |
| 4. Mesa and Turnip | **not cited yet**; staged as UED28, research-adreno-830-link11-01, research-adreno-830-link12-01 |
| · Takeaway | **not cited yet**; staged as UED28, research-adreno-830-link11-01, research-adreno-830-link12-01 |
| · Cited Findings | **not cited yet**; staged as UED28, research-adreno-830-link11-01, research-adreno-830-link12-01 |
| · Inferences | **not cited yet**; staged as UED28, research-adreno-830-link11-01, research-adreno-830-link12-01 |
| · Gaps | **not cited yet**; staged as UED28, research-adreno-830-link11-01, research-adreno-830-link12-01 |
| 5. Translation layers and the apps | **not cited yet**; staged as QYD4, USD1, USD2, USD3 … |
| · Takeaway | **not cited yet**; staged as QYD4, USD1, USD2, USD3 … |
| · Cited Findings | **not cited yet**; staged as QYD4, USD1, USD2, USD3 … |
| · Inferences | **not cited yet**; staged as QYD4, USD1, USD2, USD3 … |
| · Gaps | **not cited yet**; staged as QYD4, USD1, USD2, USD3 … |
| 6. The bleeding edge: driver families, extractions, extensions, profiling tools | **not cited yet**; staged as UED35, UFD12 |
| · Takeaway | **not cited yet**; staged as UED35, UFD12 |
| · Cited Findings | **not cited yet**; staged as UED35, UFD12 |
| · Inferences | **not cited yet**; staged as UED35, UFD12 |
| · Gaps | **not cited yet**; staged as UED35, UFD12 |
| What the Fold 7 can use | **not cited yet**; staged as UED23, UFD13 |
| Contradictions with the repository | **not cited yet**; staged as UED5 |
| Dead ends | **not cited yet**; staged as research-adreno-830-link11-02 |
| Open questions | **not cited yet**; staged as research-adreno-830-link11-02 |
| Sources | **not cited yet** |

### notes/performance-power-observability.md

- **Title:** Adreno 830 on the Galaxy Z Fold 7: performance, power, the clock governor, and how to watch the GPU without root
- **Labels used:** [F7] [doc] [inferred]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| Summary | **not cited yet**; staged as UFD3 |
| Benchmarks: the Fold 7 and the other "for Galaxy" phones against standard 8 Elite phones | **not cited yet**; staged as TND9, UFD1, ULD10, ULD7 … |
| · Takeaway | **not cited yet**; staged as research-adreno-830-link11-02 |
| · Cited Findings | **not cited yet**; staged as TND9, ULD10, ULD7, ULD8 … |
| · Inferences | **not cited yet**; staged as UFD1 |
| · Gaps | **not cited yet**; staged as XOD4 |
| Power and efficiency: watts, per-step energy, and the Adreno 750 and 840 | **not cited yet**; staged as GD71, UFD14, UFD2, ULD11 … |
| · Takeaway | **not cited yet**; staged as GD71, UFD14, UFD2, ULD11 … |
| · Cited Findings | **not cited yet**; staged as GD71, UFD14, UFD2, ULD11 … |
| · Inferences | **not cited yet**; staged as GD71, UFD14, UFD2, ULD11 … |
| · Gaps | **not cited yet**; staged as GD71, UFD14, UFD2, ULD11 … |
| DCVS and the power machinery that sets the clock | **not cited yet**; staged as UFD3, UFD4, UFD5, UFD6 … |
| · Takeaway | **not cited yet**; staged as UFD3, UFD4, UFD5, UFD6 … |
| · Cited Findings | **not cited yet**; staged as UFD3, UFD4, UFD5, UFD6 … |
| · Inferences | **not cited yet**; staged as UFD3, UFD4, UFD5, UFD6 … |
| · Gaps | **not cited yet**; staged as UFD3, UFD4, UFD5, UFD6 … |
| Reading the GPU without root over adb | **not cited yet**; staged as HD54, UFD10, UFD11, UFD15 … |
| · Takeaway | **not cited yet**; staged as HD54, UFD10, UFD11, UFD15 … |
| · Cited Findings | **not cited yet**; staged as HD54, UFD10, UFD11, UFD15 … |
| · Inferences | **not cited yet**; staged as HD54, UFD10, UFD11, UFD15 … |
| · Gaps | **not cited yet**; staged as HD54, UFD10, UFD11, UFD15 … |
| The kit: what it reads now and what it could add | **not cited yet**; staged as research-adreno-830-link11-02, research-adreno-830-link11-03 |
| · Takeaway | **not cited yet**; staged as research-adreno-830-link11-02, research-adreno-830-link11-03 |
| · Cited Findings | **not cited yet**; staged as research-adreno-830-link11-02, research-adreno-830-link11-03 |
| · Inferences | **not cited yet**; staged as research-adreno-830-link11-02, research-adreno-830-link11-03 |
| · Gaps | **not cited yet**; staged as research-adreno-830-link11-02, research-adreno-830-link11-03 |
| Claims | **not cited yet**; staged as UGD1, UGD10, UGD11, UGD12 … |
| Benchmark tables | **not cited yet**; staged as UGD21, UGD22, UGD23 |
| Power and efficiency table | **not cited yet**; staged as XOD2, XOD3 |
| Clock steps, voltage corners and memory votes (bin 5, the Fold 7's 1,200 MHz part) | **not cited yet**; staged as XND1 |
| Observability table | **not cited yet**; staged as XOD6 |
| What the Fold 7 can use | **not cited yet**; staged as UGD24 |
| What the kit could add | **not cited yet**; staged as research-adreno-830-link5-01 |
| Contradictions with the repository | **not cited yet**; staged as XMD1, XMD2, XMD3 |
| Dead ends | **not cited yet**; staged as UGO2 |
| Open questions | **not cited yet**; staged as UGO1 |
| Sources | **not cited yet** |

### notes/platform-vendor-features.md

- **Title:** Platform and vendor GPU features the Fold 7's Adreno 830 can use (Android 16, One UI 8.0)
- **Labels used:** none
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| Summary (most useful first) | **not cited yet**; staged as ULD13, ULD14, ULD15 |
| Q1. SGSR 1 and SGSR 2: what they are, licence, cost on Adreno, who integrates them | **not cited yet**; staged as TXD8, UGD25, UGD26, UGD27 … |
| · Takeaway | **not cited yet**; staged as UGD25, UGD28 |
| · Cited Findings | **not cited yet**; staged as TXD8, UQD3, UQD4, UQD5 … |
| · Inferences | **not cited yet**; staged as UGD26, UGD27 |
| · Gaps | **not cited yet**; staged as UGO4 |
| Q2. AFME on the 8 Elite: version, who can turn it on, does Samsung use it | **not cited yet**; staged as UGD29, UGD30, UGD31, UMD1 … |
| · Takeaway | **not cited yet**; staged as UGD29, UGD30, UGD31, UMD1 … |
| · Cited Findings | **not cited yet**; staged as UGD29, UGD30, UGD31, UMD1 … |
| · Inferences | **not cited yet**; staged as UGD29, UGD30, UGD31, UMD1 … |
| · Gaps | **not cited yet**; staged as UGD29, UGD30, UGD31, UMD1 … |
| Q3. Other Snapdragon Elite Gaming features: real APIs against OEM-only | **not cited yet**; staged as UEL2, UGD32, UGD33, UGD34 … |
| · Takeaway | **not cited yet**; staged as UEL2, UGD32, UGD33, UGD34 … |
| · Cited Findings | **not cited yet**; staged as UEL2, UGD32, UGD33, UGD34 … |
| · Inferences | **not cited yet**; staged as UEL2, UGD32, UGD33, UGD34 … |
| · Gaps | **not cited yet**; staged as UEL2, UGD32, UGD33, UGD34 … |
| Q4. Samsung, One UI 8.0 against 8.5: Game Booster, Game Booster+, GOS, Developer options, refresh rate | D5.45 |
| · Takeaway | (by its parent section) |
| · Cited Findings | (by its parent section) |
| · Inferences | (by its parent section) |
| · Gaps | (by its parent section) |
| Q5a. ADPF: hint sessions, GPU work duration, CPU and GPU headroom | **not cited yet**; staged as TAD26, UGD36, UGD37, UGD38 … |
| · Takeaway | **not cited yet**; staged as TAD26, UGD36, UGD37, UGD38 … |
| · Cited Findings | **not cited yet**; staged as TAD26, UGD36, UGD37, UGD38 … |
| · Inferences | **not cited yet**; staged as TAD26, UGD36, UGD37, UGD38 … |
| · Gaps | **not cited yet**; staged as TAD26, UGD36, UGD37, UGD38 … |
| Q5b. The Game Mode API and adb shell cmd game | **not cited yet**; staged as QYD9, UMO3, UPD3, UPD4 … |
| · Takeaway | **not cited yet**; staged as QYD9, UMO3, UPD3, UPD4 … |
| · Cited Findings | **not cited yet**; staged as QYD9, UMO3, UPD3, UPD4 … |
| · Inferences | **not cited yet**; staged as QYD9, UMO3, UPD3, UPD4 … |
| · Gaps | **not cited yet**; staged as QYD9, UMO3, UPD3, UPD4 … |
| Q5c. Frame rate and refresh: setFrameRate, adaptive refresh rate, Swappy, display timing, present timing | **not cited yet**; staged as HAD7, UHD1, UHD2, UHD3 … |
| · Takeaway | **not cited yet**; staged as HAD7, UHD1, UHD2, UHD3 … |
| · Cited Findings | **not cited yet**; staged as HAD7, UHD1, UHD2, UHD3 … |
| · Inferences | **not cited yet**; staged as HAD7, UHD1, UHD2, UHD3 … |
| · Gaps | **not cited yet**; staged as HAD7, UHD1, UHD2, UHD3 … |
| Q5d. The swapchain: present modes, pre-rotation, panel orientation, overlays, 10-bit and HDR | D19.25, D19.51 |
| · Takeaway | (by its parent section) |
| · Cited Findings | (by its parent section) |
| · Inferences | (by its parent section) |
| · Gaps | (by its parent section) |
| Q6. ANGLE on Samsung: can the owner switch an app to it, and would it help? | **not cited yet**; staged as UPD6, UTD1, UTD2, UTD3 … |
| · Takeaway | **not cited yet**; staged as UPD6, UTD1, UTD2, UTD3 … |
| · Cited Findings | **not cited yet**; staged as UPD6, UTD1, UTD2, UTD3 … |
| · Inferences | **not cited yet**; staged as UPD6, UTD1, UTD2, UTD3 … |
| · Gaps | **not cited yet**; staged as UPD6, UTD1, UTD2, UTD3 … |
| Claims table | **not cited yet**; staged as ULD13, ULD18, ULD19, ULD20 … |
| Inventory table | **not cited yet**; staged as ULD13 |
| What the Fold 7 can use | **not cited yet**; staged as research-adreno-830-link19-01 |
| Contradictions with the repository | **not cited yet**; staged as TAD26, UMD1 |
| Dead ends | **not cited yet**; staged as research-adreno-830-link19-01 |
| Open questions | **not cited yet**; staged as UMO1 |
| Sources | **not cited yet** |

### notes/silicon-architecture.md

- **Title:** Adreno 830: silicon and microarchitecture, for the Galaxy Z Fold 7
- **Labels used:** [F7] [doc] [inferred]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| Summary | **not cited yet**; staged as UHD4, UHD5 |
| Claims table | **not cited yet**; staged as UHD10, UHD11, UHD12, UHD21 … |
| Spec and measurement tables | (inside it) |
| · Table 1. The 830 against its neighbours (from the drivers unless marked) | **not cited yet**; staged as UHD13 |
| · Table 2. GPU clock tables in Samsung's SM8750 tree ([sun-v2-gpu-pwrlevels.dtsi](https://raw.githubusercontent.com/GoRhanHee/android_kernel_samsung_sm8750_pa2q/72b1dfe/vendor/qcom/opensource/graphics-devicetree/gpu/sun-v2-gpu-pwrlevels.dtsi), 20 Sep 2026) | D11.3 |
| · Table 3. The for-Galaxy table: each GPU step, its DRAM request and its peak rates | D11.6, D11.7 |
| · Table 4. Tiles (bins) per frame under Turnip on the A830 (inferred: a script mirroring Turnip's code, using Mesa main's A830 values) | **not cited yet**; staged as UND2, UND3, UND4 |
| · Table 5. Waves in flight per SP against registers used (inferred from Mesa's formula) | D11.38 |
| · Table 6. Frame-buffer memory traffic per frame (inferred; the assumptions are stated) | **not cited yet**; staged as UHD14 |
| 1. Identity and naming | **not cited yet**; staged as UHD15, UHD16, UHD17, XAD5 … |
| · Takeaway | **not cited yet**; staged as research-adreno-830-link11-04 |
| · Cited Findings | **not cited yet**; staged as UHD15, UHD16, UHD17 |
| · Inferences | **not cited yet**; staged as XAD5 |
| · Gaps | **not cited yet**; staged as XOD15 |
| 2. Organization: slices, shader processors, waves, registers, ALUs | **not cited yet**; staged as TXD16, UHD18, UHD19, UHD20 … |
| · Takeaway | **not cited yet**; staged as TXD16, UHD18, UHD19, UHD20 … |
| · Cited Findings | **not cited yet**; staged as TXD16, UHD18, UHD19, UHD20 … |
| · Inferences | **not cited yet**; staged as TXD16, UHD18, UHD19, UHD20 … |
| · Gaps | **not cited yet**; staged as TXD16, UHD18, UHD19, UHD20 … |
| 3. Command processor, AQE, GMU and power features | **not cited yet**; staged as UHD25, UHD26, UHD27, UHD28 … |
| · Takeaway | **not cited yet**; staged as UHD25, UHD26, UHD27, UHD28 … |
| · Cited Findings | **not cited yet**; staged as UHD25, UHD26, UHD27, UHD28 … |
| · Inferences | **not cited yet**; staged as UHD25, UHD26, UHD27, UHD28 … |
| · Gaps | **not cited yet**; staged as UHD25, UHD26, UHD27, UHD28 … |
| 4. Tile rendering: GMEM, FlexRender, concurrent binning, LRZ | **not cited yet**; staged as UHD32, UHD34, UHD35, UHD4 … |
| · Takeaway | **not cited yet**; staged as UHD32, UHD34, UHD35, UHD4 … |
| · Cited Findings | **not cited yet**; staged as UHD32, UHD34, UHD35, UHD4 … |
| · Inferences | **not cited yet**; staged as UHD32, UHD34, UHD35, UHD4 … |
| · Gaps | **not cited yet**; staged as UHD32, UHD34, UHD35, UHD4 … |
| 5. Memory system: UBWC, system cache, DRAM, addresses | **not cited yet**; staged as UHD36, UHD37, UJD1, UJD2 … |
| · Takeaway | **not cited yet**; staged as UHD36, UHD37, UJD1, UJD2 … |
| · Cited Findings | **not cited yet**; staged as UHD36, UHD37, UJD1, UJD2 … |
| · Inferences | **not cited yet**; staged as UHD36, UHD37, UJD1, UJD2 … |
| · Gaps | **not cited yet**; staged as UHD36, UHD37, UJD1, UJD2 … |
| 6. Fixed-function features: textures, sparse resources, ray tracing, VRS, mesh | **not cited yet**; staged as UJD10, UJD11, UJD12, UJD13 … |
| · Takeaway | **not cited yet**; staged as UJD10, UJD11, UJD12, UJD13 … |
| · Cited Findings | **not cited yet**; staged as UJD10, UJD11, UJD12, UJD13 … |
| · Inferences | **not cited yet**; staged as UJD10, UJD11, UJD12, UJD13 … |
| · Gaps | **not cited yet**; staged as UJD10, UJD11, UJD12, UJD13 … |
| 7. Peak rates at 1.2 GHz | **not cited yet**; staged as UJD14, UJD15, UJD16, UJD17 … |
| · Takeaway | **not cited yet**; staged as UJD14, UJD15, UJD16, UJD17 … |
| · Cited Findings | **not cited yet**; staged as UJD14, UJD15, UJD16, UJD17 … |
| · Inferences | **not cited yet**; staged as UJD14, UJD15, UJD16, UJD17 … |
| · Gaps | **not cited yet**; staged as UJD14, UJD15, UJD16, UJD17 … |
| 8. Generations: what changed from the Adreno 750, what the 840 added, and the X1-85 | **not cited yet**; staged as UJD18, UJD19, UJD20, UJD21 … |
| · Takeaway | **not cited yet**; staged as UJD18, UJD19, UJD20, UJD21 … |
| · Cited Findings | **not cited yet**; staged as UJD18, UJD19, UJD20, UJD21 … |
| · Inferences | **not cited yet**; staged as UJD18, UJD19, UJD20, UJD21 … |
| · Gaps | **not cited yet**; staged as UJD18, UJD19, UJD20, UJD21 … |
| 9. Worked implications: tiles, direct against tiled rendering, memory traffic, DirectX wave size | **not cited yet**; staged as UND2, UND3, WQD10, research-adreno-830-link11-05 |
| · Takeaway | **not cited yet**; staged as UND2, UND3, WQD10, research-adreno-830-link11-05 |
| · Cited Findings | **not cited yet**; staged as UND2, UND3, WQD10, research-adreno-830-link11-05 |
| · Inferences | **not cited yet**; staged as UND2, UND3, WQD10, research-adreno-830-link11-05 |
| · Gaps | **not cited yet**; staged as UND2, UND3, WQD10, research-adreno-830-link11-05 |
| What the Fold 7 can use | **not cited yet**; staged as XOD11 |
| Contradictions with the repository | **not cited yet**; staged as UJD25, UJD26 |
| Dead ends | **not cited yet**; staged as UKD1, UKD2, UKD3 |
| Open questions | **not cited yet**; staged as XOO1 |
| Sources | **not cited yet** |

### notes/stock-driver.md

- **Title:** The Fold 7's own GPU driver: Qualcomm 512.800.39 on the Adreno 830, and what an update would change
- **Labels used:** [inferred]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| Summary | D18.17, D19.4 |
| Claims | D19.14 |
| · Verbatim words that pin the numbers | D15.8, D15.9 |
| Feature matrix | D11.23, M11.6 |
| · Identity | (by its parent section) |
| · Shader features and storage | (by its parent section) |
| · Pipelines, state and descriptors | (by its parent section) |
| · Fixed-function and draw features | (by its parent section) |
| · Memory and sparse | M15.2 |
| · Ray tracing, presentation and vendor | (by its parent section) |
| · Textures | (by its parent section) |
| Other tables | (inside it) |
| · Stock driver builds on Adreno 830 phones, oldest first | **not cited yet**; staged as UKD4, UKD5, UKD6, UKD7 … |
| · Limits | D11.21, D11.22 |
| · Memory | **not cited yet**; staged as UKD7, UKD8 |
| · Formats (.64.8; .39 inferred the same, claim 17) | **not cited yet**; staged as UKD7, UKD8, UKD9 |
| · The VK_QCOM extensions | D11.20 |
| · What each project does about Qualcomm's driver, and whether it applies to .39 | D11.43 |
| · Driver defects reported in 2026 on Samsung's newer builds | **not cited yet**; staged as UKD10, UKD11, UKD7, UKD8 |
| · The update path | **not cited yet**; staged as UKD7, UKD8, research-adreno-830-link10-02 |
| What the Fold 7 can use | **not cited yet**; staged as QVD2 |
| Contradictions with the repository | **not cited yet**; staged as research-adreno-830-link11-06 |
| Dead ends | **not cited yet**; staged as ZID12 |
| Open questions | **not cited yet**; staged as UKD12, UKD13 |
| Sources | **not cited yet** |

### notes/translation-layers.md

- **Title:** GameNative's graphics translation on the Adreno 830: DXVK, vkd3d-proton, Zink and the Vulkan wrapper
- **Labels used:** [F7] [F7-other] [8E] [other] [doc] [vendor] [report] [inferred] [lead]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| Summary | **not cited yet**; staged as XPD15, XPD16, XPD17 |
| Claims | **not cited yet**; staged as UUD1, UUD10, UUD11, UUD12 … |
| Requirements: what each layer needs, and what each driver offers | D14.3 |
| WRAPPER_ variables | **not cited yet**; staged as XOD10, XOD11, XOD8, XOD9 |
| What the Fold 7 can use | **not cited yet**; staged as XOD12, XOD13, XQD1, XRD1 … |
| · GTA V Enhanced (DirectX 12) | **not cited yet**; staged as XRD1, XRD2 |
| · GTA V Legacy (DirectX 11) | **not cited yet**; staged as XQD1 |
| · Leave alone, for both | **not cited yet**; staged as research-adreno-830-link12 |
| · Experiments, one per cool session | **not cited yet**; staged as research-adreno-830-link12 |
| · OpenGL games (not GTA V) | **not cited yet**; staged as XOD12, XOD13 |
| Contradictions with the repository | **not cited yet**; staged as ZMD1 |
| Dead ends | **not cited yet**; staged as XOD8 |
| Open questions | **not cited yet**; staged as XOD14 |
| Sources | **not cited yet** |

### notes/verification/README.md

- **Title:** Fact-check files
- **Labels used:** none
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| What "checked" counts in each file | **not cited yet**; staged as research-adreno-830-link11-06 |
| What each check changed most | **not cited yet**; staged as XPD2 |
| How the checks were made | **not cited yet**; staged as research-adreno-830-link11-06 |

### notes/verification/custom-drivers.verify.md

- **Title:** Verification: Custom Vulkan drivers for the Adreno 830
- **Labels used:** [F7] [doc] [inferred]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| Verdicts | D12.8, D12.10, D12.16, D12.19, D15.14, D15.15, D16.19 |
| Cross-note questions | **not cited yet**; staged as XPD18, XPD19, XPD20, XPD21 … |
| · 1. "Turnip v27.0.0-R1" (translation-layers.md lines 58 and 328) against "the A6xx/A7xx build of V38's release"; T30 and Rutabaga | **not cited yet**; staged as XPD18, XPD19 |
| · 2. UBWC 6 (this note) against UBWC 5.0 (silicon-architecture.md) | **not cited yet**; staged as research-adreno-830-link11 |
| · 3. Can the adb shell set debug.mesa. on a non-rooted Samsung, and can an app read it? | **not cited yet**; staged as XPD20, XPD21 |
| Corrected statements for the final report | **not cited yet**; staged as XPD22, XPD23, XPD24, XPD25 |
| Further findings the researcher missed | M12.12, D15.20 |
| · Added 3 Dec 2026: link 12's desk reads | D12.15, D12.16, D12.21, D12.59, D12.60, D12.61, D12.62, D12.63, D12.64, D12.65, D12.66, D12.67, D12.68, D12.69, D12.71, D12.72, D12.73, D12.74, D12.75 |
| Sources | **not cited yet** |

### notes/verification/emulator-ecosystem.verify.md

- **Title:** Verification: Emulator communities on the Adreno 830
- **Labels used:** [other] [inferred]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| Verdicts | D12.36, D19.4, D19.5, D19.7, D19.9, D19.12, D19.13, D19.14, D19.18, D19.19, D19.26, D19.28, D19.29, D19.30, D19.35, D19.55, M19.6 |
| Cross-note questions | D17.29 |
| · 1. Which driver GameNative uses on a Fold 7 by default | (by its parent section) |
| · 2. Dolphin for Android's exact menu names, and whether a game INI's backend is honoured | M19.7 |
| Corrected statements for the final report | D19.2 |
| Further findings the researcher missed | D19.3, M19.8 |
| Sources | **not cited yet** |

### notes/verification/horizon.verify.md

- **Title:** Verification: Adreno 830 news and horizon
- **Labels used:** none
- **Cited as a whole by:** D4.37, D13.44

| Section | Chain lines |
|---|---|
| Verdicts | D10.41, D15.26, D16.23 |
| Sweep: 2–3 December 2026 | (the file as a whole) |
| Corrected statements for the final report | (the file as a whole) |
| Further findings the researcher missed | (the file as a whole) |
| Sources | (the file as a whole) |

### notes/verification/performance-power-observability.verify.md

- **Title:** Verification: Adreno 830 performance, power and observability
- **Labels used:** [F7] [8E] [doc] [report] [inferred] [lead]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| Verdicts | D11.9 |
| Cross-note questions | D10.30 |
| · 1. Can the adb shell read /sys/class/kgsl/kgsl-3d0/ and /sys/kernel/gpu/ on a non-rooted Samsung Snapdragon 8 Elite phone? | (by its parent section) |
| · 2. Does dumpsys gpu --gpuwork show data on any Samsung phone, and does Qualcomm's driver register Perfetto gpu.counters or gpu.renderstages sources on Samsung firmware? | (by its parent section) |
| Corrected statements for the final report | **not cited yet**; staged as XOD1, XOD4, XOD5, XOD7 |
| Further findings the researcher missed | D11.48, D11.49, D11.50 |
| Sources | **not cited yet** |

### notes/verification/platform-vendor-features.verify.md

- **Title:** Verification: Qualcomm, Samsung and Android GPU features on the Fold 7
- **Labels used:** none
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| Verdicts | D7.28, D19.24 |
| Cross-note questions | **not cited yet**; staged as UKD14, UKD15, UMD5, UMD6 … |
| · 1. Does Android's Vulkan loader, not Qualcomm's driver, supply the six presentation extensions? | **not cited yet**; staged as UMD5, UMD6 |
| · 2. What would an update to One UI 9 really add for apps? | **not cited yet**; staged as UKD14, UKD15 |
| · 3. What this changes in the stock-driver note | **not cited yet**; staged as research-adreno-830-link10-02 |
| Corrected statements for the final report | D7.27, D11.44 |
| Further findings the researcher missed | D10.36, D11.2, D19.48, M19.9 |
| Sources | **not cited yet** |
| Method and limits | **not cited yet**; staged as research-adreno-830-link10-02 |

### notes/verification/silicon-architecture.verify.md

- **Title:** Verification: Adreno 830 silicon and microarchitecture
- **Labels used:** [F7] [8E] [doc] [vendor] [report] [inferred] [lead]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| Verdicts | D11.36, D11.52 |
| Cross-note questions | D15.17, M15.11 |
| · 1. V30's wave size: does Turnip Gen8 V30 allow 128 on A8xx, and is wave128 a correctness risk? | (by its parent section) |
| Re-read 5 Dec 2026 | **not cited yet** |
| · 2. UBWC 5 against "up to 6" in custom-drivers.md | **not cited yet** |
| Corrected statements for the final report | **not cited yet**; staged as XPD26, XPD27 |
| Further findings the researcher missed | D11.46, D11.48, D12.20, D15.18, D17.15 |
| Sources | **not cited yet** |

### notes/verification/stock-driver.verify.md

- **Title:** Verification: The Fold 7's own Qualcomm GPU driver
- **Labels used:** [8E] [inferred]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| Verdicts | D11.27, D15.2, D15.11, D15.12, M15.1 |
| Cross-note questions | M11.7 |
| · Q1. Which Samsung firmware carries which driver build (Fold 7 and S25 family)? | D3.19, D11.16 |
| · Q2. Are the six presentation extensions Qualcomm's or Android 17's loader's? | D11.28 |
| Corrected statements for the final report | D11.25, D15.12 |
| Further findings the researcher missed | D18.9 |
| Sources | **not cited yet** |
| Method and limits | **not cited yet**; staged as research-adreno-830-link11-06 |

### notes/verification/translation-layers.verify.md

- **Title:** Verification: DXVK, VKD3D-Proton and GameNative's wrapper on the Adreno 830
- **Labels used:** [F7] [8E] [doc] [inferred] [lead]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| Verdicts | D15.4, D15.7, D15.10, D15.23 |
| Cross-note questions | **not cited yet**; staged as XPD28, XRD3, XRD4 |
| · 1. "Turnip v27.0.0-R1": an A8xx driver, or the A6xx/A7xx build? | **not cited yet**; staged as XPD28 |
| · 2. DroidDeck's nodxr + VKD3D_FEATURE_LEVEL=12_1, and GTA V Enhanced at 12_0 | **not cited yet**; staged as XRD3, XRD4 |
| Corrected statements for the final report | **not cited yet**; staged as XPD1 |
| Further findings the researcher missed | D15.27, D17.12 |
| Sources | **not cited yet** |
