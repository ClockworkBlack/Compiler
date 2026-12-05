# Chain index: research/13-wine-proton

Written by `python3 kit/f7.py chain index --write`; do not edit by hand. It maps this folder's research onto the chain of thought (`chain/`): for each file its sections and the chain lines that cite them. "not cited yet" marks a section no line cites, itself, above it or inside it: what is left to check and fold in (a fact may still be in the chain through another section or file). Look a line up with `python3 kit/f7.py chain show ID`; read a cited section with `chain read ID`; list a file's lines with `chain sources FILE [SECTION]`.

- Files: 5; cited by the chain: 5; not cited: 0.
- Sections: 58; in the chain: 40; not cited yet: 18.
- The same list for a program, `CHAIN-QUEUE.json` (`python3 kit/f7.py chain queue research/13-wine-proton`): 0 ready to fold in, 0 need a label first, 15 staged in `chain-inbox/` (read, waiting to be folded in), 3 hold nothing to fold in.
- Labels: [F7] this phone's own logs, [F7-other] another person's Fold 7 (saying whose), [8E] another Snapdragon 8 Elite device (not a Fold 7), [other] other hardware, [doc] source or documentation, [vendor], [report], [inferred], [lead].

## Files

### 01-deep-research-report.md

- **Title:** WINE/Proton for the Galaxy Z Fold 7: state of play on 2 December 2026
- **Labels used:** [F7] [8E] [doc] [report] [inferred]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| TL;DR | **not cited yet**; staged as YLD5 |
| Key Findings | D13.15 |
| Details | (inside it) |
| · 1. Upstream Wine | **not cited yet**; staged as XLD4 |
| · 2. Valve Proton | **not cited yet**; staged as XLD5, XLD6 |
| · 3. GameNative's Wine/Proton line and the app | **not cited yet**; staged as XLD7, XLD8 |
| · 4. x86-64 to ARM64 translation | **not cited yet**; staged as XLD1, XLD10, XLD2, XLD9 |
| · 5. GTA V Enhanced (DX12) and GTA V Legacy on ARM64EC | D15.31, D15.36, M15.8 |
| · 6. Graphics layers for the Adreno 830 | **not cited yet**; staged as XLD11, XLD3 |
| · 7. Other Android front-ends | D4.34 |
| · 8. Android and Samsung platform factors | D4.37 |
| · 9. Watch list, December 2026 to February 2027 | **not cited yet**; staged as research-13-wine-proton-link13 |
| Recommendations | M13.16 |
| Caveats | D13.45 |
| Sources returned with the report | **not cited yet** |

### 02-open-questions-answered.md

- **Title:** 02 · Every open question, answered
- **Labels used:** [F7] [F7-other] [8E] [other] [doc] [vendor] [report] [inferred] [lead]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| Answers at a glance | M13.3 |
| 1. The hybrid_patchable fix for GTA V Enhanced | D15.28, D15.29, M15.7 |
| 2. What changed in FEX 2611-gn-13 | D13.17, D13.262, M13.5, D16.7, D17.22 |
| 3. /dev/ntsync on the Fold 7's kernel | D10.10, D13.33, M13.6, D17.23, M17.10 |
| 4. Android 17 / One UI 9 with custom Adreno drivers | D12.5, D12.6, D16.5 |
| 5. Android's Linux Terminal (AVF) with GPU acceleration | D10.44 |
| 6. A hardware TSO mode on Oryon | D13.25, D13.26, D13.27, M13.7 |
| 7. Official Qualcomm drivers newer than the phone's 512.800.39 | D11.33, M11.12 |
| 8. Current versions of the other Android front-ends | D4.34, D13.14 |
| 9. proton-wine PRs #142 and #122, and what F7 Wine is built from | D13.1, D13.2, D13.3, D13.6, D13.7, D13.8, D13.10, M13.4 |
| 10. Mesa's A8xx state and the newest Turnip builds | D12.28, M12.14 |
| 11. FEX against Box64 on a Snapdragon 8 Elite | D13.22 |
| 12. Wine 12.0 schedule | D13.11, D13.13 |
| 13. The error-433 bug upstream (F7 patch 0001) | **not cited yet**; staged as research-13-wine-proton-link13 |
| 14. Wine's own Android driver | D4.35 |
| 15. Lazy AFP, and RDTSCP through TPIDRRO_EL0 | D13.18, D13.19, D13.20 |
| 16. Which of Valve's ARM64 Proton DLLs are ARM64EC or ARM64X | D2.22 |
| 17. FEX-2612 | D13.18 |
| 18. GameNative 1.4.2 | D16.4, M16.11 |
| 19. Kernel version and page size | M10.13 |
| 20. Samsung DeX with Wine apps | **not cited yet**; staged as XKD1, XKD2 |
| Added 3 Dec 2026 (chain link 15) | D15.38, D15.40, D15.41 |

### 03-error-433-upstream-and-default-build.md

- **Title:** 03 · The two checks that were still open: the error-433 bug upstream, and GameNative's default Proton build
- **Labels used:** [F7] [doc] [report] [inferred] [lead]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| Answers | **not cited yet**; staged as research-13-wine-proton-link13 |
| A. The error-433 bug upstream | (inside it) |
| · Where it was looked for, and what was found | D13.36, D13.37, D13.38, M13.8 |
| · The three related items | D13.39, D13.40 |
| · If you file it (the owner's call; STATE.md, open item 4) | D13.41 |
| B. What GameNative's default proton-11.0-2-arm64ec-13 is | (inside it) |
| · The default, in GameNative's source [doc] | D16.17 |
| · The package itself [doc] | D13.2, D13.4, D13.5, D13.34, M13.9 |
| Sources | **not cited yet** |

### README.md

- **Title:** Report 13: Wine and Proton for the Galaxy Z Fold 7, December 2026
- **Labels used:** [F7] [F7-other] [8E] [other] [doc] [vendor] [report] [inferred] [lead]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| 1. Bottom line | M13.1, D16.44, D17.36 |
| 2. What to do, in order | D16.43 |
| 3. Corrections to the deep-research report | D16.3, D17.22 |
| 4. Newest versions on 2 December 2026 | D13.11, D13.14, M13.2 |
| 5. Files in this folder | **not cited yet** |
| 6. How this was checked | **not cited yet**; staged as research-13-wine-proton-link13-01 |

### sources.md

- **Title:** Sources for report 13
- **Labels used:** none
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| Read directly from git | D13.9, M13.10 |
| Release pages, documentation and vendor pages | **not cited yet**; staged as HD74, NPD3 |
| News and user reports | **not cited yet**; staged as KCD1, NQD1, NQD2 |
| Repository sources relied on | **not cited yet**; staged as research-13-wine-proton-link13-01 |
| Added for 03 (read 3 December 2026, 02:00–03:00 UTC) | **not cited yet**; staged as NPD1, NPD2 |
| Could not be read | D13.22 |
