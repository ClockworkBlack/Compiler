# Audit of the pending research

Written by `python3 kit/f7.py chain prep` (or `chain audit`); do not edit by hand. It runs with no AI: fixed checks on every staged line in `chain-inbox/` before any is folded into `chain/`. A line that passes is well formed, not proven true: folding in still means reading it at its source.

- Staged lines: 5413; pass: 5413; fail: 0.
- Lines that touch an existing chain line (compare them first): 2464.
- Checks: a unique ID in the inbox's form; a label on every data line; every relative link opens; every chain ID named exists; no time zone, local clock time, e-mail address, home path or serial.
- Whole files of the inbox (notes, tables, scripts beside the slices), scanned for the same personal details: 0 line(s) to fix.

## Touches the chain

| ID | Where | Notes |
|---|---|---|
| RD1 | `chain-inbox/2026-12-04-fold7-runs/data.md:13` | touches D5.38, O9.1: compare before folding in |
| RD2 | `chain-inbox/2026-12-04-fold7-runs/data.md:14` | touches D5.38: compare before folding in |
| RD3 | `chain-inbox/2026-12-04-fold7-runs/data.md:15` | touches D5.19, D5.38: compare before folding in |
| RD4 | `chain-inbox/2026-12-04-fold7-runs/data.md:16` | possible local clock time; touches C11.5, D11.12, D16.33, O9.11: compare before folding in |
| RD5 | `chain-inbox/2026-12-04-fold7-runs/data.md:17` | touches D10.17, O9.11: compare before folding in |
| RD6 | `chain-inbox/2026-12-04-fold7-runs/data.md:18` | possible local clock time; touches D7.37: compare before folding in |
| RD7 | `chain-inbox/2026-12-04-fold7-runs/data.md:19` | touches C10.5, C5.12: compare before folding in |
| RD8 | `chain-inbox/2026-12-04-fold7-runs/data.md:25` | touches C5.13: compare before folding in |
| RD9 | `chain-inbox/2026-12-04-fold7-runs/data.md:26` | touches D11.5, D5.40, D6.23: compare before folding in |
| RD10 | `chain-inbox/2026-12-04-fold7-runs/data.md:27` | touches D5.50: compare before folding in |
| RD11 | `chain-inbox/2026-12-04-fold7-runs/data.md:33` | touches C5.8, D18.32, D18.44: compare before folding in |
| RD12 | `chain-inbox/2026-12-04-fold7-runs/data.md:34` | touches D5.53: compare before folding in |
| RD14 | `chain-inbox/2026-12-04-fold7-runs/data.md:36` | touches D5.34, O9.8: compare before folding in |
| RD15 | `chain-inbox/2026-12-04-fold7-runs/data.md:37` | touches D5.34: compare before folding in |
| RD17 | `chain-inbox/2026-12-04-fold7-runs/data.md:39` | touches C5.12, C5.7: compare before folding in |
| RD18 | `chain-inbox/2026-12-04-fold7-runs/data.md:45` | touches O9.2: compare before folding in |
| RD19 | `chain-inbox/2026-12-04-fold7-runs/data.md:46` | touches D5.33, O9.2: compare before folding in |
| RD20 | `chain-inbox/2026-12-04-fold7-runs/data.md:47` | touches D11.5, D5.40: compare before folding in |
| RD21 | `chain-inbox/2026-12-04-fold7-runs/data.md:48` | touches C5.4, C7.1: compare before folding in |
| RD22 | `chain-inbox/2026-12-04-fold7-runs/data.md:49` | touches C5.4, C7.1: compare before folding in |
| RD23 | `chain-inbox/2026-12-04-fold7-runs/data.md:50` | touches O9.5: compare before folding in |
| RD24 | `chain-inbox/2026-12-04-fold7-runs/data.md:51` | touches C10.5, D5.12, D5.55: compare before folding in |
| RD26 | `chain-inbox/2026-12-04-fold7-runs/data.md:53` | touches D5.34, O9.8: compare before folding in |
| RD28 | `chain-inbox/2026-12-04-fold7-runs/data.md:60` | touches O9.8, S5.1: compare before folding in |
| RD31 | `chain-inbox/2026-12-04-fold7-runs/data.md:63` | touches C5.4, C7.1, O9.8: compare before folding in |
| RD32 | `chain-inbox/2026-12-04-fold7-runs/data.md:64` | touches C7.1, L11.3: compare before folding in |
| RD33 | `chain-inbox/2026-12-04-fold7-runs/data.md:65` | touches D5.51, S5.1: compare before folding in |
| RD35 | `chain-inbox/2026-12-04-fold7-runs/data.md:67` | touches O9.8: compare before folding in |
| RD36 | `chain-inbox/2026-12-04-fold7-runs/data.md:68` | touches D5.52: compare before folding in |
| RD38 | `chain-inbox/2026-12-04-fold7-runs/data.md:75` | possible local clock time; touches C5.1, D5.55: compare before folding in |
| RD39 | `chain-inbox/2026-12-04-fold7-runs/data.md:76` | touches S5.1: compare before folding in |
| RD40 | `chain-inbox/2026-12-04-fold7-runs/data.md:77` | touches S5.1: compare before folding in |
| RD41 | `chain-inbox/2026-12-04-fold7-runs/data.md:78` | touches C5.1: compare before folding in |
| GMD1 | `chain-inbox/2026-12-04-gemini-measurement-gaps/README.md:11` | touches D10.33, O11.3: compare before folding in |
| GMD2 | `chain-inbox/2026-12-04-gemini-measurement-gaps/README.md:12` | touches O9.6: compare before folding in |
| GMD3 | `chain-inbox/2026-12-04-gemini-measurement-gaps/README.md:13` | touches O7.1: compare before folding in |
| GMD4 | `chain-inbox/2026-12-04-gemini-measurement-gaps/README.md:14` | touches D5.49, O7.1: compare before folding in |
| GMD5 | `chain-inbox/2026-12-04-gemini-measurement-gaps/README.md:15` | touches D5.49: compare before folding in |
| GMD8 | `chain-inbox/2026-12-04-gemini-measurement-gaps/README.md:18` | touches B4.1, D4.27: compare before folding in |
| GMD9 | `chain-inbox/2026-12-04-gemini-measurement-gaps/README.md:19` | touches B4.1, D4.27: compare before folding in |
| GMD10 | `chain-inbox/2026-12-04-gemini-measurement-gaps/README.md:20` | touches B18.1, D18.39: compare before folding in |
| GMD11 | `chain-inbox/2026-12-04-gemini-measurement-gaps/README.md:21` | touches D18.39: compare before folding in |
| GMD13 | `chain-inbox/2026-12-04-gemini-measurement-gaps/README.md:23` | touches C7.6, L7.11: compare before folding in |
| GMD14 | `chain-inbox/2026-12-04-gemini-measurement-gaps/README.md:24` | touches D11.27, D11.35: compare before folding in |
| GD1 | `chain-inbox/2026-12-04-gemini-research/data.md:24` | touches O9.1: compare before folding in |
| GD9 | `chain-inbox/2026-12-04-gemini-research/data.md:32` | touches O9.1: compare before folding in |
| GD26 | `chain-inbox/2026-12-04-gemini-research/data.md:54` | touches C5.13: compare before folding in |
| GD27 | `chain-inbox/2026-12-04-gemini-research/data.md:55` | touches C5.13: compare before folding in |
| GD34 | `chain-inbox/2026-12-04-gemini-research/data.md:62` | touches C11.5: compare before folding in |
| GD38 | `chain-inbox/2026-12-04-gemini-research/data.md:66` | touches D5.38: compare before folding in |
| GD39 | `chain-inbox/2026-12-04-gemini-research/data.md:67` | touches O9.1: compare before folding in |
| GD40 | `chain-inbox/2026-12-04-gemini-research/data.md:68` | touches C5.13: compare before folding in |
| GD42 | `chain-inbox/2026-12-04-gemini-research/data.md:70` | touches O9.1: compare before folding in |
| GD45 | `chain-inbox/2026-12-04-gemini-research/data.md:78` | touches L11.3: compare before folding in |
| GD46 | `chain-inbox/2026-12-04-gemini-research/data.md:79` | touches L11.3: compare before folding in |
| GD83 | `chain-inbox/2026-12-04-gemini-research/data.md:126` | touches S5.1: compare before folding in |
| GD85 | `chain-inbox/2026-12-04-gemini-research/data.md:128` | touches S5.1: compare before folding in |
| GD88 | `chain-inbox/2026-12-04-gemini-research/data.md:131` | touches S5.1: compare before folding in |
| GD90 | `chain-inbox/2026-12-04-gemini-research/data.md:138` | touches C5.12: compare before folding in |
| GD92 | `chain-inbox/2026-12-04-gemini-research/data.md:140` | touches O9.11: compare before folding in |
| GD93 | `chain-inbox/2026-12-04-gemini-research/data.md:141` | touches O9.11: compare before folding in |
| GD94 | `chain-inbox/2026-12-04-gemini-research/data.md:142` | touches O9.11: compare before folding in |
| HD10 | `chain-inbox/2026-12-04-gemini-research-2/data.md:35` | touches S5.1: compare before folding in |
| HD11 | `chain-inbox/2026-12-04-gemini-research-2/data.md:36` | touches S5.1: compare before folding in |
| HD13 | `chain-inbox/2026-12-04-gemini-research-2/data.md:38` | touches S5.1: compare before folding in |
| HD17 | `chain-inbox/2026-12-04-gemini-research-2/data.md:42` | touches C5.13: compare before folding in |
| HD19 | `chain-inbox/2026-12-04-gemini-research-2/data.md:49` | touches O9.1: compare before folding in |
| HD21 | `chain-inbox/2026-12-04-gemini-research-2/data.md:51` | touches O9.1: compare before folding in |
| HD22 | `chain-inbox/2026-12-04-gemini-research-2/data.md:52` | touches O9.1: compare before folding in |
| HD44 | `chain-inbox/2026-12-04-gemini-research-2/data.md:96` | touches C5.4: compare before folding in |
| HD54 | `chain-inbox/2026-12-04-gemini-research-2/data.md:115` | touches C11.5: compare before folding in |
| HD55 | `chain-inbox/2026-12-04-gemini-research-2/data.md:116` | touches C11.5: compare before folding in |
| HD56 | `chain-inbox/2026-12-04-gemini-research-2/data.md:122` | touches O9.11: compare before folding in |
| HD60 | `chain-inbox/2026-12-04-gemini-research-2/data.md:126` | touches O9.11: compare before folding in |
| HD70 | `chain-inbox/2026-12-04-gemini-research-2/data.md:141` | touches O9.11: compare before folding in |
| HD74 | `chain-inbox/2026-12-04-gemini-research-2/data.md:145` | touches D13.33, O13.1: compare before folding in |
| GRD1 | `chain-inbox/2026-12-04-grading/README.md:11` | touches B16.3, D16.38, O16.1: compare before folding in |
| GRD2 | `chain-inbox/2026-12-04-grading/README.md:12` | touches C18.6: compare before folding in |
| GRD3 | `chain-inbox/2026-12-04-grading/README.md:13` | touches B13.5, B13.6, C13.3, C8.2, L13.10: compare before folding in |
| GRD4 | `chain-inbox/2026-12-04-grading/README.md:14` | touches C11.6, L11.3: compare before folding in |
| GRD5 | `chain-inbox/2026-12-04-grading/README.md:15` | touches C5.13: compare before folding in |
| GRD6 | `chain-inbox/2026-12-04-grading/README.md:16` | touches D5.10, D5.9: compare before folding in |
| GRD7 | `chain-inbox/2026-12-04-grading/README.md:17` | touches C15.1: compare before folding in |
| GRD8 | `chain-inbox/2026-12-04-grading/README.md:18` | touches C7.8: compare before folding in |
| GRD9 | `chain-inbox/2026-12-04-grading/README.md:19` | touches C7.6: compare before folding in |
| GRD11 | `chain-inbox/2026-12-04-grading/README.md:21` | touches D8.15, D8.16: compare before folding in |
| GRD12 | `chain-inbox/2026-12-04-grading/README.md:22` | touches D5.18: compare before folding in |
| MD1 | `chain-inbox/2026-12-04-merged-branches/README.md:11` | touches B8.2, D16.34, D8.46: compare before folding in |
| MD2 | `chain-inbox/2026-12-04-merged-branches/README.md:12` | touches C8.6: compare before folding in |
| MD10 | `chain-inbox/2026-12-04-merged-branches/README.md:20` | touches C11.5, D11.12: compare before folding in |
| MD11 | `chain-inbox/2026-12-04-merged-branches/README.md:21` | touches D5.5, D7.2: compare before folding in |
| MD12 | `chain-inbox/2026-12-04-merged-branches/README.md:22` | touches C7.6: compare before folding in |
| QAD1 | `chain-inbox/2026-12-04-queue/chain-inbox-2026-12-04-fold7-runs-link5.md:22` | touches D5.14, D5.18, D5.38, O9.1: compare before folding in |
| QAD2 | `chain-inbox/2026-12-04-queue/chain-inbox-2026-12-04-fold7-runs-link5.md:23` | touches D5.43: compare before folding in |
| QAD3 | `chain-inbox/2026-12-04-queue/chain-inbox-2026-12-04-fold7-runs-link5.md:24` | touches D5.19, D5.30: compare before folding in |
| QAD4 | `chain-inbox/2026-12-04-queue/chain-inbox-2026-12-04-fold7-runs-link5.md:25` | touches C11.5, O9.11: compare before folding in |
| QAD7 | `chain-inbox/2026-12-04-queue/chain-inbox-2026-12-04-fold7-runs-link5.md:28` | touches C5.12: compare before folding in |
| QAD8 | `chain-inbox/2026-12-04-queue/chain-inbox-2026-12-04-fold7-runs-link5.md:29` | touches C5.13, O9.2: compare before folding in |
| QAD9 | `chain-inbox/2026-12-04-queue/chain-inbox-2026-12-04-fold7-runs-link5.md:30` | touches D11.10, D5.43: compare before folding in |
| QAD10 | `chain-inbox/2026-12-04-queue/chain-inbox-2026-12-04-fold7-runs-link5.md:31` | touches D5.27: compare before folding in |
| QAD11 | `chain-inbox/2026-12-04-queue/chain-inbox-2026-12-04-fold7-runs-link5.md:32` | touches C5.8, D18.44: compare before folding in |
| QAD12 | `chain-inbox/2026-12-04-queue/chain-inbox-2026-12-04-fold7-runs-link5.md:33` | touches D5.35: compare before folding in |
| QAD14 | `chain-inbox/2026-12-04-queue/chain-inbox-2026-12-04-fold7-runs-link5.md:35` | touches D5.34: compare before folding in |
| QAD16 | `chain-inbox/2026-12-04-queue/chain-inbox-2026-12-04-fold7-runs-link5.md:37` | touches D5.43: compare before folding in |
| QAD17 | `chain-inbox/2026-12-04-queue/chain-inbox-2026-12-04-fold7-runs-link5.md:38` | touches C5.12: compare before folding in |
| QAD18 | `chain-inbox/2026-12-04-queue/chain-inbox-2026-12-04-fold7-runs-link5.md:39` | touches O9.2: compare before folding in |
| QAD19 | `chain-inbox/2026-12-04-queue/chain-inbox-2026-12-04-fold7-runs-link5.md:40` | touches D5.33, O9.2: compare before folding in |
| QAD20 | `chain-inbox/2026-12-04-queue/chain-inbox-2026-12-04-fold7-runs-link5.md:41` | touches L5.4: compare before folding in |
| QAD22 | `chain-inbox/2026-12-04-queue/chain-inbox-2026-12-04-fold7-runs-link5.md:43` | touches C7.1: compare before folding in |
| QAD23 | `chain-inbox/2026-12-04-queue/chain-inbox-2026-12-04-fold7-runs-link5.md:44` | touches O9.5: compare before folding in |
| QAD24 | `chain-inbox/2026-12-04-queue/chain-inbox-2026-12-04-fold7-runs-link5.md:45` | touches D5.55: compare before folding in |
| QAD26 | `chain-inbox/2026-12-04-queue/chain-inbox-2026-12-04-fold7-runs-link5.md:47` | touches D5.34, O9.8: compare before folding in |
| QAD27 | `chain-inbox/2026-12-04-queue/chain-inbox-2026-12-04-fold7-runs-link5.md:48` | touches S5.1: compare before folding in |
| QAD30 | `chain-inbox/2026-12-04-queue/chain-inbox-2026-12-04-fold7-runs-link5.md:51` | touches O9.8, S5.1: compare before folding in |
| QAD31 | `chain-inbox/2026-12-04-queue/chain-inbox-2026-12-04-fold7-runs-link5.md:52` | touches L11.3: compare before folding in |
| QAD32 | `chain-inbox/2026-12-04-queue/chain-inbox-2026-12-04-fold7-runs-link5.md:53` | touches S5.1: compare before folding in |
| QAD35 | `chain-inbox/2026-12-04-queue/chain-inbox-2026-12-04-fold7-runs-link5.md:56` | touches D5.10: compare before folding in |
| QAD36 | `chain-inbox/2026-12-04-queue/chain-inbox-2026-12-04-fold7-runs-link5.md:57` | touches D5.25: compare before folding in |
| QAD38 | `chain-inbox/2026-12-04-queue/chain-inbox-2026-12-04-fold7-runs-link5.md:59` | touches S5.1: compare before folding in |
| QBD1 | `chain-inbox/2026-12-04-queue/chain-inbox-2026-12-04-merged-branches-link16.md:17` | touches B8.2, D16.34: compare before folding in |
| QBD2 | `chain-inbox/2026-12-04-queue/chain-inbox-2026-12-04-merged-branches-link16.md:18` | touches B8.2, D8.46: compare before folding in |
| QBD3 | `chain-inbox/2026-12-04-queue/chain-inbox-2026-12-04-merged-branches-link16.md:19` | touches C8.6: compare before folding in |
| QBD6 | `chain-inbox/2026-12-04-queue/chain-inbox-2026-12-04-merged-branches-link16.md:22` | touches D5.11: compare before folding in |
| QBD10 | `chain-inbox/2026-12-04-queue/chain-inbox-2026-12-04-merged-branches-link16.md:26` | touches C10.1, D10.4: compare before folding in |
| QBD12 | `chain-inbox/2026-12-04-queue/chain-inbox-2026-12-04-merged-branches-link16.md:28` | touches C11.5: compare before folding in |
| QBD13 | `chain-inbox/2026-12-04-queue/chain-inbox-2026-12-04-merged-branches-link16.md:29` | touches O11.2, O11.3: compare before folding in |
| QBD14 | `chain-inbox/2026-12-04-queue/chain-inbox-2026-12-04-merged-branches-link16.md:30` | touches D5.5, L11.3: compare before folding in |
| QBD15 | `chain-inbox/2026-12-04-queue/chain-inbox-2026-12-04-merged-branches-link16.md:31` | touches C7.6: compare before folding in |
| QGD1 | `chain-inbox/2026-12-04-queue/expert-dolphin-link1.md:17` | touches S19.4: compare before folding in |
| QGD5 | `chain-inbox/2026-12-04-queue/expert-dolphin-link1.md:21` | touches D19.18: compare before folding in |
| QGD6 | `chain-inbox/2026-12-04-queue/expert-dolphin-link1.md:22` | touches S19.2: compare before folding in |
| QGD7 | `chain-inbox/2026-12-04-queue/expert-dolphin-link1.md:23` | touches S19.8: compare before folding in |
| QGD8 | `chain-inbox/2026-12-04-queue/expert-dolphin-link1.md:24` | touches D19.37: compare before folding in |
| QKD1 | `chain-inbox/2026-12-04-queue/expert-dolphin-link11.md:23` | touches D14.1: compare before folding in |
| QKD3 | `chain-inbox/2026-12-04-queue/expert-dolphin-link11.md:25` | touches D11.13: compare before folding in |
| QKD5 | `chain-inbox/2026-12-04-queue/expert-dolphin-link11.md:27` | touches L7.8: compare before folding in |
| QKD6 | `chain-inbox/2026-12-04-queue/expert-dolphin-link11.md:28` | touches D19.14: compare before folding in |
| QKD7 | `chain-inbox/2026-12-04-queue/expert-dolphin-link11.md:29` | touches D19.55: compare before folding in |
| QKD8 | `chain-inbox/2026-12-04-queue/expert-dolphin-link11.md:30` | touches D19.2: compare before folding in |
| QKD11 | `chain-inbox/2026-12-04-queue/expert-dolphin-link11.md:33` | touches D19.3: compare before folding in |
| QKD12 | `chain-inbox/2026-12-04-queue/expert-dolphin-link11.md:34` | touches D19.4: compare before folding in |
| QKD13 | `chain-inbox/2026-12-04-queue/expert-dolphin-link11.md:35` | touches D19.2: compare before folding in |
| QKD14 | `chain-inbox/2026-12-04-queue/expert-dolphin-link11.md:36` | touches D19.15: compare before folding in |
| QKD16 | `chain-inbox/2026-12-04-queue/expert-dolphin-link11.md:38` | touches D19.16, S19.2: compare before folding in |
| QKD18 | `chain-inbox/2026-12-04-queue/expert-dolphin-link11.md:40` | touches D19.16: compare before folding in |
| QKD22 | `chain-inbox/2026-12-04-queue/expert-dolphin-link11.md:44` | touches D19.13: compare before folding in |
| QLD1 | `chain-inbox/2026-12-04-queue/expert-dolphin-link12.md:19` | touches D19.13: compare before folding in |
| QLD2 | `chain-inbox/2026-12-04-queue/expert-dolphin-link12.md:20` | touches C12.2, D19.54: compare before folding in |
| QLD3 | `chain-inbox/2026-12-04-queue/expert-dolphin-link12.md:21` | touches D19.2, D19.3: compare before folding in |
| QLD4 | `chain-inbox/2026-12-04-queue/expert-dolphin-link12.md:22` | touches D19.14, D19.4: compare before folding in |
| QLD5 | `chain-inbox/2026-12-04-queue/expert-dolphin-link12.md:23` | touches D19.13, L19.4: compare before folding in |
| QMD3 | `chain-inbox/2026-12-04-queue/expert-dolphin-link16.md:20` | touches D19.55: compare before folding in |
| QMD6 | `chain-inbox/2026-12-04-queue/expert-dolphin-link16.md:23` | touches C4.2: compare before folding in |
| QND1 | `chain-inbox/2026-12-04-queue/expert-dolphin-link17-01.md:33` | touches D19.55: compare before folding in |
| QND8 | `chain-inbox/2026-12-04-queue/expert-dolphin-link17-01.md:40` | touches S19.1: compare before folding in |
| QND28 | `chain-inbox/2026-12-04-queue/expert-dolphin-link17-01.md:60` | touches D19.9: compare before folding in |
| QND29 | `chain-inbox/2026-12-04-queue/expert-dolphin-link17-01.md:61` | touches S19.4: compare before folding in |
| QND34 | `chain-inbox/2026-12-04-queue/expert-dolphin-link17-01.md:66` | touches S19.8: compare before folding in |
| QND42 | `chain-inbox/2026-12-04-queue/expert-dolphin-link17-01.md:74` | touches D19.55: compare before folding in |
| QOD2 | `chain-inbox/2026-12-04-queue/expert-dolphin-link17-02.md:34` | touches S19.4: compare before folding in |
| QOD3 | `chain-inbox/2026-12-04-queue/expert-dolphin-link17-02.md:35` | touches S19.3: compare before folding in |
| QOD5 | `chain-inbox/2026-12-04-queue/expert-dolphin-link17-02.md:37` | touches D19.10: compare before folding in |
| QOD6 | `chain-inbox/2026-12-04-queue/expert-dolphin-link17-02.md:38` | touches D19.35: compare before folding in |
| QOD9 | `chain-inbox/2026-12-04-queue/expert-dolphin-link17-02.md:41` | touches D19.13: compare before folding in |
| QOD13 | `chain-inbox/2026-12-04-queue/expert-dolphin-link17-02.md:45` | touches D19.51: compare before folding in |
| QOD16 | `chain-inbox/2026-12-04-queue/expert-dolphin-link17-02.md:48` | touches D19.12: compare before folding in |
| QOD18 | `chain-inbox/2026-12-04-queue/expert-dolphin-link17-02.md:50` | touches B19.1: compare before folding in |
| QOD20 | `chain-inbox/2026-12-04-queue/expert-dolphin-link17-02.md:52` | touches D19.11: compare before folding in |
| QOD25 | `chain-inbox/2026-12-04-queue/expert-dolphin-link17-02.md:57` | touches D19.55: compare before folding in |
| QOD27 | `chain-inbox/2026-12-04-queue/expert-dolphin-link17-02.md:59` | touches D19.17: compare before folding in |
| QPD5 | `chain-inbox/2026-12-04-queue/expert-dolphin-link17-03.md:35` | touches D19.16: compare before folding in |
| QPD13 | `chain-inbox/2026-12-04-queue/expert-dolphin-link17-03.md:43` | touches D19.13, S19.1: compare before folding in |
| QPD18 | `chain-inbox/2026-12-04-queue/expert-dolphin-link17-03.md:48` | touches D19.37: compare before folding in |
| QQD7 | `chain-inbox/2026-12-04-queue/expert-dolphin-link19-01.md:41` | touches B19.1: compare before folding in |
| QQD9 | `chain-inbox/2026-12-04-queue/expert-dolphin-link19-01.md:43` | touches D19.10, D19.13, D19.9: compare before folding in |
| QQD10 | `chain-inbox/2026-12-04-queue/expert-dolphin-link19-01.md:44` | touches D19.7: compare before folding in |
| QQD16 | `chain-inbox/2026-12-04-queue/expert-dolphin-link19-01.md:50` | touches D19.17: compare before folding in |
| QRD8 | `chain-inbox/2026-12-04-queue/expert-dolphin-link19-02.md:42` | touches S19.1: compare before folding in |
| QSD6 | `chain-inbox/2026-12-04-queue/expert-dolphin-link19-03.md:40` | touches D19.7: compare before folding in |
| QSD11 | `chain-inbox/2026-12-04-queue/expert-dolphin-link19-03.md:45` | touches D19.40: compare before folding in |
| QSD17 | `chain-inbox/2026-12-04-queue/expert-dolphin-link19-03.md:51` | touches C19.1, D19.1: compare before folding in |
| QSD18 | `chain-inbox/2026-12-04-queue/expert-dolphin-link19-03.md:52` | touches D19.7: compare before folding in |
| QSD25 | `chain-inbox/2026-12-04-queue/expert-dolphin-link19-03.md:59` | touches D19.1: compare before folding in |
| QSD30 | `chain-inbox/2026-12-04-queue/expert-dolphin-link19-03.md:64` | touches C19.1: compare before folding in |
| QTD8 | `chain-inbox/2026-12-04-queue/expert-dolphin-link19-04.md:42` | touches O19.3: compare before folding in |
| QTD10 | `chain-inbox/2026-12-04-queue/expert-dolphin-link19-04.md:44` | touches D19.8: compare before folding in |
| QTD12 | `chain-inbox/2026-12-04-queue/expert-dolphin-link19-04.md:46` | touches S19.4: compare before folding in |
| QTD14 | `chain-inbox/2026-12-04-queue/expert-dolphin-link19-04.md:48` | touches D19.16: compare before folding in |
| QTD15 | `chain-inbox/2026-12-04-queue/expert-dolphin-link19-04.md:49` | touches D19.16, L19.3: compare before folding in |
| QTD23 | `chain-inbox/2026-12-04-queue/expert-dolphin-link19-04.md:57` | touches D19.55, L19.5: compare before folding in |
| QTD33 | `chain-inbox/2026-12-04-queue/expert-dolphin-link19-04.md:67` | touches D19.7: compare before folding in |
| QUD2 | `chain-inbox/2026-12-04-queue/expert-dolphin-link19-05.md:36` | touches C19.3: compare before folding in |
| QUD9 | `chain-inbox/2026-12-04-queue/expert-dolphin-link19-05.md:43` | touches C19.1: compare before folding in |
| QUD10 | `chain-inbox/2026-12-04-queue/expert-dolphin-link19-05.md:44` | touches D19.18, D19.9: compare before folding in |
| QUD11 | `chain-inbox/2026-12-04-queue/expert-dolphin-link19-05.md:45` | touches L19.6: compare before folding in |
| QUD12 | `chain-inbox/2026-12-04-queue/expert-dolphin-link19-05.md:46` | touches S19.4: compare before folding in |
| QUD13 | `chain-inbox/2026-12-04-queue/expert-dolphin-link19-05.md:47` | touches D18.32: compare before folding in |
| QUD15 | `chain-inbox/2026-12-04-queue/expert-dolphin-link19-05.md:49` | touches O19.2: compare before folding in |
| QUD17 | `chain-inbox/2026-12-04-queue/expert-dolphin-link19-05.md:51` | touches D19.9, S19.7: compare before folding in |
| QUD22 | `chain-inbox/2026-12-04-queue/expert-dolphin-link19-05.md:56` | touches D19.14: compare before folding in |
| QUD23 | `chain-inbox/2026-12-04-queue/expert-dolphin-link19-05.md:57` | touches D19.9: compare before folding in |
| QUD24 | `chain-inbox/2026-12-04-queue/expert-dolphin-link19-05.md:58` | touches L19.16: compare before folding in |
| QUD25 | `chain-inbox/2026-12-04-queue/expert-dolphin-link19-05.md:59` | touches L19.16: compare before folding in |
| QUD27 | `chain-inbox/2026-12-04-queue/expert-dolphin-link19-05.md:61` | touches D19.7: compare before folding in |
| QUD32 | `chain-inbox/2026-12-04-queue/expert-dolphin-link19-05.md:66` | touches D19.31: compare before folding in |
| QUD35 | `chain-inbox/2026-12-04-queue/expert-dolphin-link19-05.md:69` | touches D19.13, D19.14: compare before folding in |
| QUD36 | `chain-inbox/2026-12-04-queue/expert-dolphin-link19-05.md:70` | touches D19.10: compare before folding in |
| QUD39 | `chain-inbox/2026-12-04-queue/expert-dolphin-link19-05.md:73` | touches D19.14: compare before folding in |
| QVD1 | `chain-inbox/2026-12-04-queue/expert-dolphin-link19-06.md:35` | touches D19.4: compare before folding in |
| QVD2 | `chain-inbox/2026-12-04-queue/expert-dolphin-link19-06.md:36` | touches D19.18: compare before folding in |
| QVD10 | `chain-inbox/2026-12-04-queue/expert-dolphin-link19-06.md:44` | touches L19.12: compare before folding in |
| QVD12 | `chain-inbox/2026-12-04-queue/expert-dolphin-link19-06.md:46` | touches S19.8: compare before folding in |
| QVD13 | `chain-inbox/2026-12-04-queue/expert-dolphin-link19-06.md:47` | touches D19.14: compare before folding in |
| QVD17 | `chain-inbox/2026-12-04-queue/expert-dolphin-link19-06.md:51` | touches D19.25: compare before folding in |
| QVD18 | `chain-inbox/2026-12-04-queue/expert-dolphin-link19-06.md:52` | touches D19.21: compare before folding in |
| QVD19 | `chain-inbox/2026-12-04-queue/expert-dolphin-link19-06.md:53` | touches D19.21: compare before folding in |
| QVD24 | `chain-inbox/2026-12-04-queue/expert-dolphin-link19-06.md:58` | touches D19.10: compare before folding in |
| QVD25 | `chain-inbox/2026-12-04-queue/expert-dolphin-link19-06.md:59` | touches D19.2, D19.3: compare before folding in |
| QVD29 | `chain-inbox/2026-12-04-queue/expert-dolphin-link19-06.md:63` | touches D19.31: compare before folding in |
| QWD1 | `chain-inbox/2026-12-04-queue/expert-dolphin-link19-07.md:35` | touches D19.40: compare before folding in |
| QWD11 | `chain-inbox/2026-12-04-queue/expert-dolphin-link19-07.md:45` | touches C19.4: compare before folding in |
| QWD12 | `chain-inbox/2026-12-04-queue/expert-dolphin-link19-07.md:46` | touches D19.56: compare before folding in |
| QWD13 | `chain-inbox/2026-12-04-queue/expert-dolphin-link19-07.md:47` | touches C19.9: compare before folding in |
| QWD15 | `chain-inbox/2026-12-04-queue/expert-dolphin-link19-07.md:49` | touches D19.40: compare before folding in |
| QWD21 | `chain-inbox/2026-12-04-queue/expert-dolphin-link19-07.md:55` | touches D19.31: compare before folding in |
| QWD22 | `chain-inbox/2026-12-04-queue/expert-dolphin-link19-07.md:56` | touches D19.37: compare before folding in |
| QWD23 | `chain-inbox/2026-12-04-queue/expert-dolphin-link19-07.md:57` | touches D19.53: compare before folding in |
| QWD25 | `chain-inbox/2026-12-04-queue/expert-dolphin-link19-07.md:59` | touches D19.17: compare before folding in |
| QWD26 | `chain-inbox/2026-12-04-queue/expert-dolphin-link19-07.md:60` | touches D19.55: compare before folding in |
| QWD29 | `chain-inbox/2026-12-04-queue/expert-dolphin-link19-07.md:63` | touches S19.7: compare before folding in |
| QXD1 | `chain-inbox/2026-12-04-queue/expert-dolphin-link19-08.md:35` | touches B19.1: compare before folding in |
| QXD3 | `chain-inbox/2026-12-04-queue/expert-dolphin-link19-08.md:37` | touches O19.1: compare before folding in |
| QXD4 | `chain-inbox/2026-12-04-queue/expert-dolphin-link19-08.md:38` | touches D19.55: compare before folding in |
| QXD19 | `chain-inbox/2026-12-04-queue/expert-dolphin-link19-08.md:53` | touches D19.52: compare before folding in |
| QXD20 | `chain-inbox/2026-12-04-queue/expert-dolphin-link19-08.md:54` | touches O19.2, O19.3: compare before folding in |
| QXD21 | `chain-inbox/2026-12-04-queue/expert-dolphin-link19-08.md:55` | touches C5.1: compare before folding in |
| QXD23 | `chain-inbox/2026-12-04-queue/expert-dolphin-link19-08.md:57` | touches S19.1: compare before folding in |
| QXD26 | `chain-inbox/2026-12-04-queue/expert-dolphin-link19-08.md:60` | touches O19.3: compare before folding in |
| QYD2 | `chain-inbox/2026-12-04-queue/expert-dolphin-link19-09.md:36` | touches D19.7: compare before folding in |
| QYD3 | `chain-inbox/2026-12-04-queue/expert-dolphin-link19-09.md:37` | touches D19.31: compare before folding in |
| QYD4 | `chain-inbox/2026-12-04-queue/expert-dolphin-link19-09.md:38` | touches D19.7: compare before folding in |
| QYD7 | `chain-inbox/2026-12-04-queue/expert-dolphin-link19-09.md:41` | touches D19.7: compare before folding in |
| QYD20 | `chain-inbox/2026-12-04-queue/expert-dolphin-link19-09.md:54` | touches D19.15: compare before folding in |
| QYD23 | `chain-inbox/2026-12-04-queue/expert-dolphin-link19-09.md:57` | touches L19.4: compare before folding in |
| QZD5 | `chain-inbox/2026-12-04-queue/expert-dolphin-link19-10.md:39` | touches D19.31: compare before folding in |
| QZD16 | `chain-inbox/2026-12-04-queue/expert-dolphin-link19-10.md:50` | touches D19.14: compare before folding in |
| QHD7 | `chain-inbox/2026-12-04-queue/expert-dolphin-link3.md:23` | touches D19.12: compare before folding in |
| QID1 | `chain-inbox/2026-12-04-queue/expert-dolphin-link4.md:17` | touches D4.23: compare before folding in |
| QID5 | `chain-inbox/2026-12-04-queue/expert-dolphin-link4.md:21` | touches D19.35: compare before folding in |
| VBD1 | `chain-inbox/2026-12-04-queue/expert-dxvk-link11.md:20` | touches D14.1: compare before folding in |
| VBD2 | `chain-inbox/2026-12-04-queue/expert-dxvk-link11.md:21` | touches D14.1, D14.32: compare before folding in |
| VBD4 | `chain-inbox/2026-12-04-queue/expert-dxvk-link11.md:23` | touches D14.13: compare before folding in |
| VBD5 | `chain-inbox/2026-12-04-queue/expert-dxvk-link11.md:24` | touches D14.28: compare before folding in |
| VBD6 | `chain-inbox/2026-12-04-queue/expert-dxvk-link11.md:25` | touches D14.15, D14.22: compare before folding in |
| VBD7 | `chain-inbox/2026-12-04-queue/expert-dxvk-link11.md:26` | touches D14.4: compare before folding in |
| VBD8 | `chain-inbox/2026-12-04-queue/expert-dxvk-link11.md:27` | touches D14.32, D5.1: compare before folding in |
| VBD9 | `chain-inbox/2026-12-04-queue/expert-dxvk-link11.md:28` | touches D14.1: compare before folding in |
| VCD2 | `chain-inbox/2026-12-04-queue/expert-dxvk-link12.md:24` | touches D14.14: compare before folding in |
| VCD3 | `chain-inbox/2026-12-04-queue/expert-dxvk-link12.md:25` | touches D14.32: compare before folding in |
| VCD7 | `chain-inbox/2026-12-04-queue/expert-dxvk-link12.md:29` | touches D14.29: compare before folding in |
| VCD9 | `chain-inbox/2026-12-04-queue/expert-dxvk-link12.md:31` | touches D14.13: compare before folding in |
| VCD10 | `chain-inbox/2026-12-04-queue/expert-dxvk-link12.md:32` | touches D14.5: compare before folding in |
| VCD12 | `chain-inbox/2026-12-04-queue/expert-dxvk-link12.md:34` | touches D14.22: compare before folding in |
| VDD1 | `chain-inbox/2026-12-04-queue/expert-dxvk-link13.md:18` | touches B14.5: compare before folding in |
| VDD2 | `chain-inbox/2026-12-04-queue/expert-dxvk-link13.md:19` | touches D15.41: compare before folding in |
| VDD4 | `chain-inbox/2026-12-04-queue/expert-dxvk-link13.md:21` | touches D2.34: compare before folding in |
| VED1 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-01.md:36` | touches D14.39: compare before folding in |
| VED2 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-01.md:37` | touches D14.1: compare before folding in |
| VED3 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-01.md:38` | touches B14.5: compare before folding in |
| VED4 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-01.md:39` | touches B14.5: compare before folding in |
| VED6 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-01.md:41` | touches D14.15, D14.32: compare before folding in |
| VED7 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-01.md:42` | touches D14.20: compare before folding in |
| VED10 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-01.md:45` | touches D14.18: compare before folding in |
| VED13 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-01.md:48` | touches D14.31: compare before folding in |
| VED14 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-01.md:49` | touches D14.31: compare before folding in |
| VED15 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-01.md:50` | touches D14.30, S14.3: compare before folding in |
| VED16 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-01.md:51` | touches L14.16: compare before folding in |
| VED17 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-01.md:52` | touches B14.7, D14.34: compare before folding in |
| VED18 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-01.md:53` | touches D14.42: compare before folding in |
| VED20 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-01.md:55` | touches D14.30: compare before folding in |
| VED21 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-01.md:56` | touches B14.1, S14.1: compare before folding in |
| VED22 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-01.md:57` | touches B14.5: compare before folding in |
| VFD1 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-02.md:36` | touches D14.16: compare before folding in |
| VFD5 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-02.md:40` | touches D14.1, O14.1: compare before folding in |
| VFD6 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-02.md:41` | touches D14.37, S14.6: compare before folding in |
| VFD7 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-02.md:42` | touches D14.13, D14.32: compare before folding in |
| VFD8 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-02.md:43` | touches D14.16: compare before folding in |
| VFD9 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-02.md:44` | touches D14.16: compare before folding in |
| VFD10 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-02.md:45` | touches D14.16, D14.21: compare before folding in |
| VFD11 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-02.md:46` | touches D14.36: compare before folding in |
| VFD13 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-02.md:48` | touches D14.6: compare before folding in |
| VFD14 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-02.md:49` | touches D14.22, D14.33, D14.6: compare before folding in |
| VFD15 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-02.md:50` | touches O14.6: compare before folding in |
| VFD19 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-02.md:54` | touches D14.4: compare before folding in |
| VFD20 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-02.md:55` | touches D14.6: compare before folding in |
| VFD21 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-02.md:56` | touches D14.6: compare before folding in |
| VFD23 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-02.md:58` | touches D14.21, D14.22: compare before folding in |
| VFD24 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-02.md:59` | touches D14.6: compare before folding in |
| VFD28 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-02.md:63` | touches D14.37, D5.3: compare before folding in |
| VFD29 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-02.md:64` | touches D14.33: compare before folding in |
| VFD30 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-02.md:65` | touches D14.37: compare before folding in |
| VFD31 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-02.md:66` | touches D14.18: compare before folding in |
| VFD32 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-02.md:67` | touches D14.7: compare before folding in |
| VFD33 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-02.md:68` | touches D11.13: compare before folding in |
| VFD34 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-02.md:69` | touches S14.2: compare before folding in |
| VGD1 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-03.md:36` | touches D14.21, D14.37: compare before folding in |
| VGD2 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-03.md:37` | touches D11.21, D14.14: compare before folding in |
| VGD3 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-03.md:38` | touches D14.6: compare before folding in |
| VGD6 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-03.md:41` | touches D14.14, D15.7: compare before folding in |
| VGD7 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-03.md:42` | touches L14.10: compare before folding in |
| VGD9 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-03.md:44` | touches D14.14: compare before folding in |
| VGD10 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-03.md:45` | touches D14.14, D15.7: compare before folding in |
| VGD12 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-03.md:47` | touches D14.14: compare before folding in |
| VGD14 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-03.md:49` | touches D14.2: compare before folding in |
| VGD17 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-03.md:52` | touches O14.4, S14.2: compare before folding in |
| VGD18 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-03.md:53` | touches D14.41: compare before folding in |
| VGD19 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-03.md:54` | touches D14.2, L14.2: compare before folding in |
| VGD21 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-03.md:56` | touches D14.7: compare before folding in |
| VHD2 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-04.md:37` | touches D14.7: compare before folding in |
| VHD4 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-04.md:39` | touches D14.7: compare before folding in |
| VHD5 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-04.md:40` | touches S14.2, S14.6: compare before folding in |
| VHD6 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-04.md:41` | touches D14.10, D8.27, L14.18: compare before folding in |
| VHD7 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-04.md:42` | touches D14.19: compare before folding in |
| VHD8 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-04.md:43` | touches D14.20: compare before folding in |
| VHD9 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-04.md:44` | touches D14.4: compare before folding in |
| VHD11 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-04.md:46` | touches D14.19, D14.38: compare before folding in |
| VHD12 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-04.md:47` | touches D14.19: compare before folding in |
| VHD14 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-04.md:49` | touches L14.6: compare before folding in |
| VHD15 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-04.md:50` | touches D14.1, D14.3: compare before folding in |
| VHD18 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-04.md:53` | touches S14.6: compare before folding in |
| VHD20 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-04.md:55` | touches D14.32, L14.5, O14.2: compare before folding in |
| VHD21 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-04.md:56` | touches D14.11, L14.5: compare before folding in |
| VHD23 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-04.md:58` | touches D14.36, D14.8: compare before folding in |
| VID1 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-05.md:36` | touches D14.18: compare before folding in |
| VID2 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-05.md:37` | touches D14.9: compare before folding in |
| VID3 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-05.md:38` | touches D14.19, L14.6: compare before folding in |
| VID4 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-05.md:39` | touches D14.19, D14.33: compare before folding in |
| VID6 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-05.md:41` | touches D14.32: compare before folding in |
| VID8 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-05.md:43` | touches D14.20: compare before folding in |
| VID9 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-05.md:44` | touches S14.6: compare before folding in |
| VID12 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-05.md:47` | touches D14.4: compare before folding in |
| VID14 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-05.md:49` | touches D14.38: compare before folding in |
| VJD1 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-06.md:36` | touches S14.6: compare before folding in |
| VJD3 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-06.md:38` | touches L14.18: compare before folding in |
| VJD4 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-06.md:39` | touches D14.34: compare before folding in |
| VJD7 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-06.md:42` | touches D14.18: compare before folding in |
| VJD8 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-06.md:43` | touches L14.18: compare before folding in |
| VJD10 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-06.md:45` | touches D14.32: compare before folding in |
| VJD11 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-06.md:46` | touches D14.39: compare before folding in |
| VJD12 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-06.md:47` | touches D14.21, D14.22: compare before folding in |
| VJD17 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-06.md:52` | touches S14.3: compare before folding in |
| VKD1 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-07.md:36` | touches D14.30, L14.16: compare before folding in |
| VKD3 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-07.md:38` | touches D14.41: compare before folding in |
| VKD8 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-07.md:43` | touches D14.38: compare before folding in |
| VKD10 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-07.md:45` | touches B14.5, D15.41: compare before folding in |
| VKD12 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-07.md:47` | touches D14.13, L14.9: compare before folding in |
| VKD13 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-07.md:48` | touches L14.18: compare before folding in |
| VKD14 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-07.md:49` | touches S14.3, S14.8: compare before folding in |
| VKD16 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-07.md:51` | touches D14.15, D14.32, O14.2: compare before folding in |
| VKD18 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-07.md:53` | touches D14.15: compare before folding in |
| VLD8 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-08.md:43` | touches D14.32: compare before folding in |
| VLD9 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-08.md:44` | touches D14.26, L14.11: compare before folding in |
| VLD13 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-08.md:48` | touches D11.28: compare before folding in |
| VLD15 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-08.md:50` | touches D14.27: compare before folding in |
| VLD18 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-08.md:53` | touches D14.26: compare before folding in |
| VLD19 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-08.md:54` | touches S14.7: compare before folding in |
| VMD1 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-09.md:36` | touches C14.4, D14.26: compare before folding in |
| VMD2 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-09.md:37` | touches B14.7, D14.38: compare before folding in |
| VMD3 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-09.md:38` | touches D14.26: compare before folding in |
| VMD4 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-09.md:39` | touches L7.21: compare before folding in |
| VMD5 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-09.md:40` | touches C14.5, D14.26: compare before folding in |
| VMD6 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-09.md:41` | touches S14.3: compare before folding in |
| VMD7 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-09.md:42` | touches S14.3: compare before folding in |
| VMD8 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-09.md:43` | touches D14.28: compare before folding in |
| VMD9 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-09.md:44` | touches D14.28: compare before folding in |
| VMD10 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-09.md:45` | touches B14.7: compare before folding in |
| VMD15 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-09.md:50` | touches D14.36, S14.2: compare before folding in |
| VMD16 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-09.md:51` | touches D14.36: compare before folding in |
| VMD17 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-09.md:52` | touches C14.5, C7.3: compare before folding in |
| VMD18 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-09.md:53` | touches C14.4, L7.21: compare before folding in |
| VMD19 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-09.md:54` | touches O14.7: compare before folding in |
| VMD20 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-09.md:55` | touches B14.1, D14.32: compare before folding in |
| VMD22 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-09.md:57` | touches D14.4: compare before folding in |
| VMD23 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-09.md:58` | touches C14.4, D14.2, L14.2: compare before folding in |
| VMD24 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-09.md:59` | touches L14.2: compare before folding in |
| VMD25 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-09.md:60` | touches D14.1: compare before folding in |
| VMD26 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-09.md:61` | touches B14.2: compare before folding in |
| VMD27 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-09.md:62` | touches D14.4: compare before folding in |
| VMD28 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-09.md:63` | touches D14.13, D14.14, D14.9: compare before folding in |
| VMD29 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-09.md:64` | touches L14.18: compare before folding in |
| VMD30 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-09.md:65` | touches D14.4, D14.7: compare before folding in |
| VND1 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-10.md:36` | touches D14.4, D14.5: compare before folding in |
| VND2 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-10.md:37` | touches D14.1: compare before folding in |
| VND4 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-10.md:39` | touches L14.4: compare before folding in |
| VND5 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-10.md:40` | touches C14.4: compare before folding in |
| VND6 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-10.md:41` | touches D15.8, L14.18: compare before folding in |
| VND7 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-10.md:42` | touches D14.3, D8.27, L14.18: compare before folding in |
| VND9 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-10.md:44` | touches B14.7: compare before folding in |
| VND10 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-10.md:45` | touches D14.7: compare before folding in |
| VND11 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-10.md:46` | touches S14.3, S14.8: compare before folding in |
| VND12 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-10.md:47` | touches D14.30: compare before folding in |
| VND13 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-10.md:48` | touches D17.17, S14.3, S14.8: compare before folding in |
| VND15 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-10.md:50` | touches D17.17, S14.6: compare before folding in |
| VND16 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-10.md:51` | touches D14.30: compare before folding in |
| VND17 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-10.md:52` | touches D14.30: compare before folding in |
| VND18 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-10.md:53` | touches D14.31: compare before folding in |
| VND19 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-10.md:54` | touches D14.19, D16.16: compare before folding in |
| VND20 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-10.md:55` | touches D14.19, L14.13: compare before folding in |
| VND21 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-10.md:56` | touches S14.6: compare before folding in |
| VND22 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-10.md:57` | touches B14.7, D14.38: compare before folding in |
| VND23 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-10.md:58` | touches D14.7: compare before folding in |
| VND24 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-10.md:59` | touches D14.13, L14.10, S14.4: compare before folding in |
| VND25 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-10.md:60` | touches B14.1, D14.32, S14.1: compare before folding in |
| VND26 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-10.md:61` | touches L14.9: compare before folding in |
| VND27 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-10.md:62` | touches B14.1, D14.32: compare before folding in |
| VND28 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-10.md:63` | touches D14.37, S14.6: compare before folding in |
| VND30 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-10.md:65` | touches B14.7, D14.34: compare before folding in |
| VOD1 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-11.md:36` | touches C14.4: compare before folding in |
| VOD2 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-11.md:37` | touches C14.4: compare before folding in |
| VOD3 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-11.md:38` | touches D14.34: compare before folding in |
| VOD4 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-11.md:39` | touches C14.4, D17.19, L14.13: compare before folding in |
| VOD6 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-11.md:41` | touches D14.21, D14.41: compare before folding in |
| VOD7 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-11.md:42` | touches D14.22, D14.5: compare before folding in |
| VOD8 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-11.md:43` | touches D14.23, D14.34: compare before folding in |
| VOD9 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-11.md:44` | touches D14.8, L14.5, L14.6: compare before folding in |
| VOD10 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-11.md:45` | touches D14.4, D14.6: compare before folding in |
| VOD11 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-11.md:46` | touches D14.37, D14.6: compare before folding in |
| VOD12 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-11.md:47` | touches D14.13: compare before folding in |
| VOD13 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-11.md:48` | touches D14.21, D14.29: compare before folding in |
| VOD14 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-11.md:49` | touches C14.4, L14.13: compare before folding in |
| VOD16 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-11.md:51` | names lines that no longer stand: B14.9; touches B14.9, D14.7: compare before folding in |
| VOD17 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-11.md:52` | touches C14.3, L14.4, S14.5: compare before folding in |
| VOD18 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-11.md:53` | touches D14.34: compare before folding in |
| VOD19 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-11.md:54` | touches B14.5: compare before folding in |
| VPD1 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-12.md:36` | touches D14.20: compare before folding in |
| VPD2 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-12.md:37` | touches D14.22: compare before folding in |
| VPD3 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-12.md:38` | touches S14.6: compare before folding in |
| VPD4 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-12.md:39` | touches S14.3, S14.9: compare before folding in |
| VPD5 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-12.md:40` | touches D14.14, D14.9, D17.42: compare before folding in |
| VPD6 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-12.md:41` | touches D17.19: compare before folding in |
| VPD7 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-12.md:42` | touches D14.15, D14.32: compare before folding in |
| VPD8 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-12.md:43` | touches B14.7, D14.34: compare before folding in |
| VPD9 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-12.md:44` | touches D14.19: compare before folding in |
| VPD10 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-12.md:45` | touches D14.30: compare before folding in |
| VPD11 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-12.md:46` | touches C14.4: compare before folding in |
| VPD13 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-12.md:48` | touches D14.4: compare before folding in |
| VQD2 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-13.md:32` | touches C14.4, D14.16, O14.4: compare before folding in |
| VQD4 | `chain-inbox/2026-12-04-queue/expert-dxvk-link14-13.md:34` | touches C14.4: compare before folding in |
| VAD1 | `chain-inbox/2026-12-04-queue/expert-dxvk-link4.md:17` | touches D4.23: compare before folding in |
| VAD2 | `chain-inbox/2026-12-04-queue/expert-dxvk-link4.md:18` | touches D4.23: compare before folding in |
| VAD3 | `chain-inbox/2026-12-04-queue/expert-dxvk-link4.md:19` | touches D4.23: compare before folding in |
| VSD1 | `chain-inbox/2026-12-04-queue/expert-fex-link10.md:17` | touches D13.51, L13.23: compare before folding in |
| VTD1 | `chain-inbox/2026-12-04-queue/expert-fex-link11.md:17` | touches D13.23: compare before folding in |
| VTD2 | `chain-inbox/2026-12-04-queue/expert-fex-link11.md:18` | touches D13.18, L13.16: compare before folding in |
| VTD3 | `chain-inbox/2026-12-04-queue/expert-fex-link11.md:19` | touches D13.18, D13.21: compare before folding in |
| VUD6 | `chain-inbox/2026-12-04-queue/expert-fex-link13-01.md:40` | touches D8.16: compare before folding in |
| VUD7 | `chain-inbox/2026-12-04-queue/expert-fex-link13-01.md:41` | touches D8.16: compare before folding in |
| VUD8 | `chain-inbox/2026-12-04-queue/expert-fex-link13-01.md:42` | touches D8.16: compare before folding in |
| VUD11 | `chain-inbox/2026-12-04-queue/expert-fex-link13-01.md:45` | touches D8.16, D8.17: compare before folding in |
| VUD12 | `chain-inbox/2026-12-04-queue/expert-fex-link13-01.md:46` | touches D8.16: compare before folding in |
| VUD13 | `chain-inbox/2026-12-04-queue/expert-fex-link13-01.md:47` | touches D13.23, D2.9: compare before folding in |
| VUD14 | `chain-inbox/2026-12-04-queue/expert-fex-link13-01.md:48` | touches D2.9: compare before folding in |
| VUD15 | `chain-inbox/2026-12-04-queue/expert-fex-link13-01.md:49` | touches D13.18: compare before folding in |
| VUD16 | `chain-inbox/2026-12-04-queue/expert-fex-link13-01.md:50` | touches D13.18: compare before folding in |
| VVD1 | `chain-inbox/2026-12-04-queue/expert-fex-link13-02.md:35` | touches D13.20: compare before folding in |
| VVD2 | `chain-inbox/2026-12-04-queue/expert-fex-link13-02.md:36` | touches D2.9: compare before folding in |
| VVD4 | `chain-inbox/2026-12-04-queue/expert-fex-link13-02.md:38` | touches C7.3: compare before folding in |
| VVD6 | `chain-inbox/2026-12-04-queue/expert-fex-link13-02.md:40` | touches D8.17: compare before folding in |
| VVD12 | `chain-inbox/2026-12-04-queue/expert-fex-link13-02.md:46` | touches L13.17: compare before folding in |
| VVD13 | `chain-inbox/2026-12-04-queue/expert-fex-link13-02.md:47` | touches D8.16: compare before folding in |
| VWD1 | `chain-inbox/2026-12-04-queue/expert-fex-link13-03.md:35` | touches D17.21, D7.7: compare before folding in |
| VWD2 | `chain-inbox/2026-12-04-queue/expert-fex-link13-03.md:36` | touches D17.21: compare before folding in |
| VWD3 | `chain-inbox/2026-12-04-queue/expert-fex-link13-03.md:37` | touches C13.5, C4.2: compare before folding in |
| VWD6 | `chain-inbox/2026-12-04-queue/expert-fex-link13-03.md:40` | touches D13.18: compare before folding in |
| VWD7 | `chain-inbox/2026-12-04-queue/expert-fex-link13-03.md:41` | touches D13.18: compare before folding in |
| VWD8 | `chain-inbox/2026-12-04-queue/expert-fex-link13-03.md:42` | touches D13.53, D17.28: compare before folding in |
| VWD11 | `chain-inbox/2026-12-04-queue/expert-fex-link13-03.md:45` | touches D13.17, S13.5: compare before folding in |
| VWD19 | `chain-inbox/2026-12-04-queue/expert-fex-link13-03.md:53` | touches D13.18: compare before folding in |
| VXD4 | `chain-inbox/2026-12-04-queue/expert-fex-link13-04.md:38` | touches D13.57: compare before folding in |
| VXD5 | `chain-inbox/2026-12-04-queue/expert-fex-link13-04.md:39` | touches D13.18: compare before folding in |
| VXD9 | `chain-inbox/2026-12-04-queue/expert-fex-link13-04.md:43` | touches D13.16: compare before folding in |
| VXD12 | `chain-inbox/2026-12-04-queue/expert-fex-link13-04.md:46` | touches D13.19, D4.14: compare before folding in |
| VXD13 | `chain-inbox/2026-12-04-queue/expert-fex-link13-04.md:47` | touches D13.18: compare before folding in |
| VXD14 | `chain-inbox/2026-12-04-queue/expert-fex-link13-04.md:48` | touches D13.20: compare before folding in |
| VXD15 | `chain-inbox/2026-12-04-queue/expert-fex-link13-04.md:49` | touches L13.17: compare before folding in |
| VXD21 | `chain-inbox/2026-12-04-queue/expert-fex-link13-04.md:55` | touches D16.7: compare before folding in |
| VXD22 | `chain-inbox/2026-12-04-queue/expert-fex-link13-04.md:56` | touches L13.22: compare before folding in |
| VXD23 | `chain-inbox/2026-12-04-queue/expert-fex-link13-04.md:57` | touches D13.23, D2.9: compare before folding in |
| VXD26 | `chain-inbox/2026-12-04-queue/expert-fex-link13-04.md:60` | touches D13.18: compare before folding in |
| VXD28 | `chain-inbox/2026-12-04-queue/expert-fex-link13-04.md:62` | touches D13.17: compare before folding in |
| VXD30 | `chain-inbox/2026-12-04-queue/expert-fex-link13-04.md:64` | touches D13.23: compare before folding in |
| VYD1 | `chain-inbox/2026-12-04-queue/expert-fex-link13-05.md:35` | touches D13.18: compare before folding in |
| VYD5 | `chain-inbox/2026-12-04-queue/expert-fex-link13-05.md:39` | touches D13.23: compare before folding in |
| VYD12 | `chain-inbox/2026-12-04-queue/expert-fex-link13-05.md:46` | touches D2.9: compare before folding in |
| VYD13 | `chain-inbox/2026-12-04-queue/expert-fex-link13-05.md:47` | touches D13.12, D2.9: compare before folding in |
| VYD17 | `chain-inbox/2026-12-04-queue/expert-fex-link13-05.md:51` | touches D13.19, D13.23, D4.14: compare before folding in |
| VYD19 | `chain-inbox/2026-12-04-queue/expert-fex-link13-05.md:53` | touches D13.23: compare before folding in |
| VYD20 | `chain-inbox/2026-12-04-queue/expert-fex-link13-05.md:54` | touches D13.12: compare before folding in |
| VYD22 | `chain-inbox/2026-12-04-queue/expert-fex-link13-05.md:56` | touches D13.12: compare before folding in |
| VYD24 | `chain-inbox/2026-12-04-queue/expert-fex-link13-05.md:58` | touches D13.12: compare before folding in |
| VZD1 | `chain-inbox/2026-12-04-queue/expert-fex-link13-06.md:35` | touches D13.57, L13.13: compare before folding in |
| VZD2 | `chain-inbox/2026-12-04-queue/expert-fex-link13-06.md:36` | touches D17.21: compare before folding in |
| VZD5 | `chain-inbox/2026-12-04-queue/expert-fex-link13-06.md:39` | names lines that no longer stand: B13.10; touches B13.10, D13.27: compare before folding in |
| VZD6 | `chain-inbox/2026-12-04-queue/expert-fex-link13-06.md:40` | touches D13.17, S13.5: compare before folding in |
| VZD7 | `chain-inbox/2026-12-04-queue/expert-fex-link13-06.md:41` | touches D13.23: compare before folding in |
| VZD8 | `chain-inbox/2026-12-04-queue/expert-fex-link13-06.md:42` | touches L13.13: compare before folding in |
| VZD9 | `chain-inbox/2026-12-04-queue/expert-fex-link13-06.md:43` | touches D13.25: compare before folding in |
| VZD11 | `chain-inbox/2026-12-04-queue/expert-fex-link13-06.md:45` | touches D17.21: compare before folding in |
| VZD13 | `chain-inbox/2026-12-04-queue/expert-fex-link13-06.md:47` | touches D13.23: compare before folding in |
| VZD14 | `chain-inbox/2026-12-04-queue/expert-fex-link13-06.md:48` | touches D8.17: compare before folding in |
| VZD18 | `chain-inbox/2026-12-04-queue/expert-fex-link13-06.md:52` | touches D13.51: compare before folding in |
| VZD19 | `chain-inbox/2026-12-04-queue/expert-fex-link13-06.md:53` | touches D13.51: compare before folding in |
| VZD21 | `chain-inbox/2026-12-04-queue/expert-fex-link13-06.md:55` | touches D13.29: compare before folding in |
| VZD24 | `chain-inbox/2026-12-04-queue/expert-fex-link13-06.md:58` | touches C7.3, D13.57, D7.7: compare before folding in |
| WAD2 | `chain-inbox/2026-12-04-queue/expert-fex-link13-07.md:36` | touches D13.18: compare before folding in |
| WAD4 | `chain-inbox/2026-12-04-queue/expert-fex-link13-07.md:38` | touches D17.21: compare before folding in |
| WAD5 | `chain-inbox/2026-12-04-queue/expert-fex-link13-07.md:39` | touches D8.16: compare before folding in |
| WAD6 | `chain-inbox/2026-12-04-queue/expert-fex-link13-07.md:40` | touches D16.7: compare before folding in |
| WAD10 | `chain-inbox/2026-12-04-queue/expert-fex-link13-07.md:44` | touches D13.29: compare before folding in |
| WAD11 | `chain-inbox/2026-12-04-queue/expert-fex-link13-07.md:45` | touches D13.53: compare before folding in |
| WAD13 | `chain-inbox/2026-12-04-queue/expert-fex-link13-07.md:47` | touches D13.53, L13.15: compare before folding in |
| WAD14 | `chain-inbox/2026-12-04-queue/expert-fex-link13-07.md:48` | touches D17.32, O17.5: compare before folding in |
| WAD17 | `chain-inbox/2026-12-04-queue/expert-fex-link13-07.md:51` | touches C10.3: compare before folding in |
| WAD18 | `chain-inbox/2026-12-04-queue/expert-fex-link13-07.md:52` | touches D17.21: compare before folding in |
| WAD22 | `chain-inbox/2026-12-04-queue/expert-fex-link13-07.md:56` | touches D13.12, O17.5: compare before folding in |
| WAD27 | `chain-inbox/2026-12-04-queue/expert-fex-link13-07.md:61` | touches D17.32, O17.5: compare before folding in |
| WBD2 | `chain-inbox/2026-12-04-queue/expert-fex-link13-08.md:36` | touches D13.16, D13.43, D13.51: compare before folding in |
| WBD3 | `chain-inbox/2026-12-04-queue/expert-fex-link13-08.md:37` | touches D13.51: compare before folding in |
| WBD5 | `chain-inbox/2026-12-04-queue/expert-fex-link13-08.md:39` | touches D13.33: compare before folding in |
| WBD7 | `chain-inbox/2026-12-04-queue/expert-fex-link13-08.md:41` | touches D13.29: compare before folding in |
| WBD11 | `chain-inbox/2026-12-04-queue/expert-fex-link13-08.md:45` | touches D13.33: compare before folding in |
| WBD15 | `chain-inbox/2026-12-04-queue/expert-fex-link13-08.md:49` | touches D13.29, L13.22: compare before folding in |
| WBD21 | `chain-inbox/2026-12-04-queue/expert-fex-link13-08.md:55` | touches D13.51: compare before folding in |
| WBD23 | `chain-inbox/2026-12-04-queue/expert-fex-link13-08.md:57` | touches D13.23: compare before folding in |
| WCD1 | `chain-inbox/2026-12-04-queue/expert-fex-link13-09.md:35` | touches D13.16: compare before folding in |
| WCD2 | `chain-inbox/2026-12-04-queue/expert-fex-link13-09.md:36` | touches D8.16, S13.6: compare before folding in |
| WCD3 | `chain-inbox/2026-12-04-queue/expert-fex-link13-09.md:37` | touches D13.19: compare before folding in |
| WCD6 | `chain-inbox/2026-12-04-queue/expert-fex-link13-09.md:40` | touches D8.17: compare before folding in |
| WCD7 | `chain-inbox/2026-12-04-queue/expert-fex-link13-09.md:41` | touches D13.30: compare before folding in |
| WCD8 | `chain-inbox/2026-12-04-queue/expert-fex-link13-09.md:42` | touches D13.18: compare before folding in |
| WCD9 | `chain-inbox/2026-12-04-queue/expert-fex-link13-09.md:43` | touches D8.16: compare before folding in |
| WCD11 | `chain-inbox/2026-12-04-queue/expert-fex-link13-09.md:45` | touches D8.16: compare before folding in |
| WCD12 | `chain-inbox/2026-12-04-queue/expert-fex-link13-09.md:46` | touches D17.21, S13.6: compare before folding in |
| WCD13 | `chain-inbox/2026-12-04-queue/expert-fex-link13-09.md:47` | touches D8.40: compare before folding in |
| WCD14 | `chain-inbox/2026-12-04-queue/expert-fex-link13-09.md:48` | touches D8.18: compare before folding in |
| WCD15 | `chain-inbox/2026-12-04-queue/expert-fex-link13-09.md:49` | touches C8.5, D8.16, L8.9: compare before folding in |
| WCD16 | `chain-inbox/2026-12-04-queue/expert-fex-link13-09.md:50` | touches B8.3, D8.16: compare before folding in |
| WCD17 | `chain-inbox/2026-12-04-queue/expert-fex-link13-09.md:51` | touches D13.27, L13.13: compare before folding in |
| WCD18 | `chain-inbox/2026-12-04-queue/expert-fex-link13-09.md:52` | names lines that no longer stand: B13.10; touches B13.10, D13.27: compare before folding in |
| WCD22 | `chain-inbox/2026-12-04-queue/expert-fex-link13-09.md:56` | touches D13.17: compare before folding in |
| WCD26 | `chain-inbox/2026-12-04-queue/expert-fex-link13-09.md:60` | touches D13.17: compare before folding in |
| WCD28 | `chain-inbox/2026-12-04-queue/expert-fex-link13-09.md:62` | touches D8.40: compare before folding in |
| WCD29 | `chain-inbox/2026-12-04-queue/expert-fex-link13-09.md:63` | touches D13.51: compare before folding in |
| WCD31 | `chain-inbox/2026-12-04-queue/expert-fex-link13-09.md:65` | touches D8.15: compare before folding in |
| WCD32 | `chain-inbox/2026-12-04-queue/expert-fex-link13-09.md:66` | touches D13.29: compare before folding in |
| WCD34 | `chain-inbox/2026-12-04-queue/expert-fex-link13-09.md:68` | touches L13.17: compare before folding in |
| WCD35 | `chain-inbox/2026-12-04-queue/expert-fex-link13-09.md:69` | touches D13.12: compare before folding in |
| WCD36 | `chain-inbox/2026-12-04-queue/expert-fex-link13-09.md:70` | touches D13.12, D13.18: compare before folding in |
| WCD37 | `chain-inbox/2026-12-04-queue/expert-fex-link13-09.md:71` | touches O13.5: compare before folding in |
| WCD43 | `chain-inbox/2026-12-04-queue/expert-fex-link13-09.md:77` | touches D13.23: compare before folding in |
| WDD4 | `chain-inbox/2026-12-04-queue/expert-fex-link13-10.md:38` | touches D8.17: compare before folding in |
| WDD11 | `chain-inbox/2026-12-04-queue/expert-fex-link13-10.md:45` | touches D17.21: compare before folding in |
| WDD14 | `chain-inbox/2026-12-04-queue/expert-fex-link13-10.md:48` | touches O13.5: compare before folding in |
| WDD17 | `chain-inbox/2026-12-04-queue/expert-fex-link13-10.md:51` | touches D8.17: compare before folding in |
| WDD19 | `chain-inbox/2026-12-04-queue/expert-fex-link13-10.md:53` | touches D16.7, D17.22: compare before folding in |
| WDD21 | `chain-inbox/2026-12-04-queue/expert-fex-link13-10.md:55` | touches D13.18: compare before folding in |
| WDD23 | `chain-inbox/2026-12-04-queue/expert-fex-link13-10.md:57` | touches B13.5: compare before folding in |
| WED2 | `chain-inbox/2026-12-04-queue/expert-fex-link13-11.md:36` | touches D13.18: compare before folding in |
| WED4 | `chain-inbox/2026-12-04-queue/expert-fex-link13-11.md:38` | touches D13.53: compare before folding in |
| WED8 | `chain-inbox/2026-12-04-queue/expert-fex-link13-11.md:42` | touches D8.17: compare before folding in |
| WED12 | `chain-inbox/2026-12-04-queue/expert-fex-link13-11.md:46` | touches D13.12: compare before folding in |
| WED16 | `chain-inbox/2026-12-04-queue/expert-fex-link13-11.md:50` | touches C13.9: compare before folding in |
| WED17 | `chain-inbox/2026-12-04-queue/expert-fex-link13-11.md:51` | touches D13.21: compare before folding in |
| WED23 | `chain-inbox/2026-12-04-queue/expert-fex-link13-11.md:57` | touches D16.7: compare before folding in |
| WED25 | `chain-inbox/2026-12-04-queue/expert-fex-link13-11.md:59` | touches D13.17: compare before folding in |
| WED28 | `chain-inbox/2026-12-04-queue/expert-fex-link13-11.md:62` | touches D8.15: compare before folding in |
| WFD2 | `chain-inbox/2026-12-04-queue/expert-fex-link13-12.md:36` | touches D13.18: compare before folding in |
| WFD12 | `chain-inbox/2026-12-04-queue/expert-fex-link13-12.md:46` | touches D13.23: compare before folding in |
| WFD14 | `chain-inbox/2026-12-04-queue/expert-fex-link13-12.md:48` | touches D13.18, D13.19: compare before folding in |
| WGD4 | `chain-inbox/2026-12-04-queue/expert-fex-link13-13.md:34` | touches C13.5: compare before folding in |
| WGD5 | `chain-inbox/2026-12-04-queue/expert-fex-link13-13.md:35` | touches B13.5, B8.3: compare before folding in |
| WGD7 | `chain-inbox/2026-12-04-queue/expert-fex-link13-13.md:37` | touches D13.51: compare before folding in |
| WGD9 | `chain-inbox/2026-12-04-queue/expert-fex-link13-13.md:39` | touches D13.23: compare before folding in |
| WGD13 | `chain-inbox/2026-12-04-queue/expert-fex-link13-13.md:43` | touches D8.16, L8.9: compare before folding in |
| VRD1 | `chain-inbox/2026-12-04-queue/expert-fex-link3.md:18` | touches D13.23: compare before folding in |
| QDD1 | `chain-inbox/2026-12-04-queue/expert-link12.md:19` | touches D8.16: compare before folding in |
| QDD3 | `chain-inbox/2026-12-04-queue/expert-link12.md:21` | touches D14.32: compare before folding in |
| QDD4 | `chain-inbox/2026-12-04-queue/expert-link12.md:22` | touches D14.30: compare before folding in |
| QDD5 | `chain-inbox/2026-12-04-queue/expert-link12.md:23` | touches D12.42: compare before folding in |
| QDD7 | `chain-inbox/2026-12-04-queue/expert-link12.md:25` | touches D12.42: compare before folding in |
| QDD8 | `chain-inbox/2026-12-04-queue/expert-link12.md:26` | touches O12.6: compare before folding in |
| QDD9 | `chain-inbox/2026-12-04-queue/expert-link12.md:27` | touches D11.35, D11.52: compare before folding in |
| QDD10 | `chain-inbox/2026-12-04-queue/expert-link12.md:28` | touches D14.3, D17.10: compare before folding in |
| QDD11 | `chain-inbox/2026-12-04-queue/expert-link12.md:29` | touches D11.47, D14.15: compare before folding in |
| QDD12 | `chain-inbox/2026-12-04-queue/expert-link12.md:30` | touches D14.5: compare before folding in |
| QDD13 | `chain-inbox/2026-12-04-queue/expert-link12.md:31` | touches D19.13, D19.14, D19.18: compare before folding in |
| QDD14 | `chain-inbox/2026-12-04-queue/expert-link12.md:32` | touches D19.10: compare before folding in |
| QDD15 | `chain-inbox/2026-12-04-queue/expert-link12.md:33` | touches D12.60, L12.14: compare before folding in |
| QDD16 | `chain-inbox/2026-12-04-queue/expert-link12.md:34` | touches S12.9: compare before folding in |
| QDD17 | `chain-inbox/2026-12-04-queue/expert-link12.md:35` | touches L12.10: compare before folding in |
| QED2 | `chain-inbox/2026-12-04-queue/expert-link13.md:19` | touches D2.9: compare before folding in |
| QED3 | `chain-inbox/2026-12-04-queue/expert-link13.md:20` | touches D2.9: compare before folding in |
| QED4 | `chain-inbox/2026-12-04-queue/expert-link13.md:21` | touches D14.17: compare before folding in |
| QED5 | `chain-inbox/2026-12-04-queue/expert-link13.md:22` | touches C7.3: compare before folding in |
| QED6 | `chain-inbox/2026-12-04-queue/expert-link13.md:23` | touches C14.4: compare before folding in |
| QFD1 | `chain-inbox/2026-12-04-queue/expert-link14.md:19` | touches D14.34: compare before folding in |
| QFD6 | `chain-inbox/2026-12-04-queue/expert-link14.md:24` | touches D14.1, D14.2: compare before folding in |
| QFD7 | `chain-inbox/2026-12-04-queue/expert-link14.md:25` | touches D14.2: compare before folding in |
| QFD8 | `chain-inbox/2026-12-04-queue/expert-link14.md:26` | touches D14.1: compare before folding in |
| QFD11 | `chain-inbox/2026-12-04-queue/expert-link14.md:29` | touches D17.10, S17.5: compare before folding in |
| QFD12 | `chain-inbox/2026-12-04-queue/expert-link14.md:30` | touches L14.2: compare before folding in |
| WID2 | `chain-inbox/2026-12-04-queue/expert-mesa-link11-01.md:30` | touches D12.2: compare before folding in |
| WID11 | `chain-inbox/2026-12-04-queue/expert-mesa-link11-01.md:39` | touches D12.56: compare before folding in |
| WID12 | `chain-inbox/2026-12-04-queue/expert-mesa-link11-01.md:40` | touches D11.21: compare before folding in |
| WID14 | `chain-inbox/2026-12-04-queue/expert-mesa-link11-01.md:42` | touches D11.47: compare before folding in |
| WID15 | `chain-inbox/2026-12-04-queue/expert-mesa-link11-01.md:43` | touches D11.21: compare before folding in |
| WID16 | `chain-inbox/2026-12-04-queue/expert-mesa-link11-01.md:44` | touches D12.21, D12.9: compare before folding in |
| WID17 | `chain-inbox/2026-12-04-queue/expert-mesa-link11-01.md:45` | touches D18.32: compare before folding in |
| WID18 | `chain-inbox/2026-12-04-queue/expert-mesa-link11-01.md:46` | touches D12.10, D12.69: compare before folding in |
| WID20 | `chain-inbox/2026-12-04-queue/expert-mesa-link11-01.md:48` | touches D11.46: compare before folding in |
| WID21 | `chain-inbox/2026-12-04-queue/expert-mesa-link11-01.md:49` | touches D17.15, S17.21: compare before folding in |
| WID22 | `chain-inbox/2026-12-04-queue/expert-mesa-link11-01.md:50` | touches D11.35, D11.38, D12.15: compare before folding in |
| WID23 | `chain-inbox/2026-12-04-queue/expert-mesa-link11-01.md:51` | touches D11.37, D12.25, D12.26: compare before folding in |
| WID24 | `chain-inbox/2026-12-04-queue/expert-mesa-link11-01.md:52` | touches D12.11: compare before folding in |
| WID25 | `chain-inbox/2026-12-04-queue/expert-mesa-link11-01.md:53` | touches D12.73: compare before folding in |
| WID27 | `chain-inbox/2026-12-04-queue/expert-mesa-link11-01.md:55` | touches D12.60, D12.67, D12.69: compare before folding in |
| WJD1 | `chain-inbox/2026-12-04-queue/expert-mesa-link11-02.md:29` | touches D12.67: compare before folding in |
| WJD2 | `chain-inbox/2026-12-04-queue/expert-mesa-link11-02.md:30` | touches D11.46: compare before folding in |
| WJD3 | `chain-inbox/2026-12-04-queue/expert-mesa-link11-02.md:31` | touches S12.8: compare before folding in |
| WJD6 | `chain-inbox/2026-12-04-queue/expert-mesa-link11-02.md:34` | touches L12.11: compare before folding in |
| WJD7 | `chain-inbox/2026-12-04-queue/expert-mesa-link11-02.md:35` | touches D12.13: compare before folding in |
| WJD8 | `chain-inbox/2026-12-04-queue/expert-mesa-link11-02.md:36` | touches D12.9: compare before folding in |
| WJD10 | `chain-inbox/2026-12-04-queue/expert-mesa-link11-02.md:38` | touches L12.3: compare before folding in |
| WJD11 | `chain-inbox/2026-12-04-queue/expert-mesa-link11-02.md:39` | touches D12.12: compare before folding in |
| WJD12 | `chain-inbox/2026-12-04-queue/expert-mesa-link11-02.md:40` | touches D12.10, D12.67: compare before folding in |
| WJD13 | `chain-inbox/2026-12-04-queue/expert-mesa-link11-02.md:41` | touches D12.67: compare before folding in |
| WJD14 | `chain-inbox/2026-12-04-queue/expert-mesa-link11-02.md:42` | touches D12.24: compare before folding in |
| WJD15 | `chain-inbox/2026-12-04-queue/expert-mesa-link11-02.md:43` | touches D12.10, D12.69: compare before folding in |
| WJD18 | `chain-inbox/2026-12-04-queue/expert-mesa-link11-02.md:46` | touches D12.10: compare before folding in |
| WJD21 | `chain-inbox/2026-12-04-queue/expert-mesa-link11-02.md:49` | touches D14.2, D14.3: compare before folding in |
| WJD23 | `chain-inbox/2026-12-04-queue/expert-mesa-link11-02.md:51` | touches D11.46: compare before folding in |
| WJD25 | `chain-inbox/2026-12-04-queue/expert-mesa-link11-02.md:53` | touches D12.41: compare before folding in |
| WKD9 | `chain-inbox/2026-12-04-queue/expert-mesa-link12-01.md:45` | touches L15.17: compare before folding in |
| WKD10 | `chain-inbox/2026-12-04-queue/expert-mesa-link12-01.md:46` | touches S17.20: compare before folding in |
| WKD15 | `chain-inbox/2026-12-04-queue/expert-mesa-link12-01.md:51` | touches D12.24: compare before folding in |
| WKD16 | `chain-inbox/2026-12-04-queue/expert-mesa-link12-01.md:52` | touches C12.7, D17.9: compare before folding in |
| WKD20 | `chain-inbox/2026-12-04-queue/expert-mesa-link12-01.md:56` | touches D12.13: compare before folding in |
| WKD21 | `chain-inbox/2026-12-04-queue/expert-mesa-link12-01.md:57` | touches D12.10: compare before folding in |
| WKD22 | `chain-inbox/2026-12-04-queue/expert-mesa-link12-01.md:58` | touches L12.3: compare before folding in |
| WLD2 | `chain-inbox/2026-12-04-queue/expert-mesa-link12-02.md:36` | touches D12.43, D12.52: compare before folding in |
| WLD3 | `chain-inbox/2026-12-04-queue/expert-mesa-link12-02.md:37` | touches C3.5: compare before folding in |
| WLD9 | `chain-inbox/2026-12-04-queue/expert-mesa-link12-02.md:43` | names lines that no longer stand: B12.5; touches B12.5: compare before folding in |
| WLD12 | `chain-inbox/2026-12-04-queue/expert-mesa-link12-02.md:46` | touches D12.66, D12.67: compare before folding in |
| WLD15 | `chain-inbox/2026-12-04-queue/expert-mesa-link12-02.md:49` | touches D12.67, L12.3: compare before folding in |
| WLD17 | `chain-inbox/2026-12-04-queue/expert-mesa-link12-02.md:51` | touches D12.46: compare before folding in |
| WLD19 | `chain-inbox/2026-12-04-queue/expert-mesa-link12-02.md:53` | touches C12.12: compare before folding in |
| WLD20 | `chain-inbox/2026-12-04-queue/expert-mesa-link12-02.md:54` | touches D12.20, D12.60, L12.4: compare before folding in |
| WLD21 | `chain-inbox/2026-12-04-queue/expert-mesa-link12-02.md:55` | touches D12.61: compare before folding in |
| WLD26 | `chain-inbox/2026-12-04-queue/expert-mesa-link12-02.md:60` | touches C3.5, D12.52: compare before folding in |
| WMD2 | `chain-inbox/2026-12-04-queue/expert-mesa-link12-03.md:36` | touches D12.46: compare before folding in |
| WMD3 | `chain-inbox/2026-12-04-queue/expert-mesa-link12-03.md:37` | touches D12.24: compare before folding in |
| WMD4 | `chain-inbox/2026-12-04-queue/expert-mesa-link12-03.md:38` | touches D12.60: compare before folding in |
| WMD6 | `chain-inbox/2026-12-04-queue/expert-mesa-link12-03.md:40` | touches D12.15, D12.63, D12.64: compare before folding in |
| WMD12 | `chain-inbox/2026-12-04-queue/expert-mesa-link12-03.md:46` | touches D12.46: compare before folding in |
| WMD17 | `chain-inbox/2026-12-04-queue/expert-mesa-link12-03.md:51` | touches D17.44: compare before folding in |
| WND1 | `chain-inbox/2026-12-04-queue/expert-mesa-link12-04.md:35` | touches D12.24: compare before folding in |
| WND6 | `chain-inbox/2026-12-04-queue/expert-mesa-link12-04.md:40` | touches D12.44: compare before folding in |
| WND7 | `chain-inbox/2026-12-04-queue/expert-mesa-link12-04.md:41` | touches L14.14: compare before folding in |
| WND12 | `chain-inbox/2026-12-04-queue/expert-mesa-link12-04.md:46` | touches C3.7, D3.21: compare before folding in |
| WND15 | `chain-inbox/2026-12-04-queue/expert-mesa-link12-04.md:49` | touches L14.12: compare before folding in |
| WND16 | `chain-inbox/2026-12-04-queue/expert-mesa-link12-04.md:50` | touches D8.27: compare before folding in |
| WND17 | `chain-inbox/2026-12-04-queue/expert-mesa-link12-04.md:51` | touches D12.55: compare before folding in |
| WND18 | `chain-inbox/2026-12-04-queue/expert-mesa-link12-04.md:52` | touches C12.7: compare before folding in |
| WND19 | `chain-inbox/2026-12-04-queue/expert-mesa-link12-04.md:53` | touches D12.54: compare before folding in |
| WOD2 | `chain-inbox/2026-12-04-queue/expert-mesa-link12-05.md:36` | touches D11.46, L11.26: compare before folding in |
| WOD3 | `chain-inbox/2026-12-04-queue/expert-mesa-link12-05.md:37` | touches D12.9, L12.4: compare before folding in |
| WOD5 | `chain-inbox/2026-12-04-queue/expert-mesa-link12-05.md:39` | touches D17.7, L12.10: compare before folding in |
| WOD6 | `chain-inbox/2026-12-04-queue/expert-mesa-link12-05.md:40` | touches S12.8: compare before folding in |
| WOD10 | `chain-inbox/2026-12-04-queue/expert-mesa-link12-05.md:44` | touches D12.61: compare before folding in |
| WOD12 | `chain-inbox/2026-12-04-queue/expert-mesa-link12-05.md:46` | touches D12.21: compare before folding in |
| WOD13 | `chain-inbox/2026-12-04-queue/expert-mesa-link12-05.md:47` | touches D12.56: compare before folding in |
| WOD15 | `chain-inbox/2026-12-04-queue/expert-mesa-link12-05.md:49` | touches D12.42, S12.9: compare before folding in |
| WOD16 | `chain-inbox/2026-12-04-queue/expert-mesa-link12-05.md:50` | touches O12.5: compare before folding in |
| WOD19 | `chain-inbox/2026-12-04-queue/expert-mesa-link12-05.md:53` | touches O12.6: compare before folding in |
| WOD20 | `chain-inbox/2026-12-04-queue/expert-mesa-link12-05.md:54` | touches L12.6: compare before folding in |
| WOD21 | `chain-inbox/2026-12-04-queue/expert-mesa-link12-05.md:55` | touches D12.10, D12.69: compare before folding in |
| WPD2 | `chain-inbox/2026-12-04-queue/expert-mesa-link12-06.md:36` | touches D12.44: compare before folding in |
| WPD8 | `chain-inbox/2026-12-04-queue/expert-mesa-link12-06.md:42` | touches D12.60, D12.8: compare before folding in |
| WPD9 | `chain-inbox/2026-12-04-queue/expert-mesa-link12-06.md:43` | touches D12.12: compare before folding in |
| WPD12 | `chain-inbox/2026-12-04-queue/expert-mesa-link12-06.md:46` | touches D12.24: compare before folding in |
| WPD13 | `chain-inbox/2026-12-04-queue/expert-mesa-link12-06.md:47` | touches D12.42, D16.14: compare before folding in |
| WPD14 | `chain-inbox/2026-12-04-queue/expert-mesa-link12-06.md:48` | touches L15.17: compare before folding in |
| WPD15 | `chain-inbox/2026-12-04-queue/expert-mesa-link12-06.md:49` | touches D12.61: compare before folding in |
| WQD1 | `chain-inbox/2026-12-04-queue/expert-mesa-link12-07.md:35` | touches S12.8: compare before folding in |
| WQD3 | `chain-inbox/2026-12-04-queue/expert-mesa-link12-07.md:37` | touches D15.15: compare before folding in |
| WQD4 | `chain-inbox/2026-12-04-queue/expert-mesa-link12-07.md:38` | touches S15.11: compare before folding in |
| WQD5 | `chain-inbox/2026-12-04-queue/expert-mesa-link12-07.md:39` | touches D19.36: compare before folding in |
| WQD6 | `chain-inbox/2026-12-04-queue/expert-mesa-link12-07.md:40` | touches O12.5: compare before folding in |
| WQD9 | `chain-inbox/2026-12-04-queue/expert-mesa-link12-07.md:43` | touches D11.52: compare before folding in |
| WQD10 | `chain-inbox/2026-12-04-queue/expert-mesa-link12-07.md:44` | touches D11.52: compare before folding in |
| WQD12 | `chain-inbox/2026-12-04-queue/expert-mesa-link12-07.md:46` | touches D12.20, D12.59: compare before folding in |
| WQD18 | `chain-inbox/2026-12-04-queue/expert-mesa-link12-07.md:52` | touches L12.10, L17.2: compare before folding in |
| WQD25 | `chain-inbox/2026-12-04-queue/expert-mesa-link12-07.md:59` | touches O12.5: compare before folding in |
| WRD24 | `chain-inbox/2026-12-04-queue/expert-mesa-link12-08.md:58` | touches L11.20: compare before folding in |
| WSD1 | `chain-inbox/2026-12-04-queue/expert-mesa-link12-09.md:35` | touches D12.7: compare before folding in |
| WSD2 | `chain-inbox/2026-12-04-queue/expert-mesa-link12-09.md:36` | touches D12.60: compare before folding in |
| WSD3 | `chain-inbox/2026-12-04-queue/expert-mesa-link12-09.md:37` | touches D12.11, D12.46: compare before folding in |
| WSD4 | `chain-inbox/2026-12-04-queue/expert-mesa-link12-09.md:38` | touches D11.38: compare before folding in |
| WSD7 | `chain-inbox/2026-12-04-queue/expert-mesa-link12-09.md:41` | touches D12.24, L12.6: compare before folding in |
| WSD8 | `chain-inbox/2026-12-04-queue/expert-mesa-link12-09.md:42` | touches C12.6, L12.6: compare before folding in |
| WSD13 | `chain-inbox/2026-12-04-queue/expert-mesa-link12-09.md:47` | touches D12.60: compare before folding in |
| WSD15 | `chain-inbox/2026-12-04-queue/expert-mesa-link12-09.md:49` | touches D12.9, D15.16: compare before folding in |
| WSD16 | `chain-inbox/2026-12-04-queue/expert-mesa-link12-09.md:50` | touches C12.5, O12.3, S15.5: compare before folding in |
| WSD17 | `chain-inbox/2026-12-04-queue/expert-mesa-link12-09.md:51` | touches C12.5: compare before folding in |
| WSD27 | `chain-inbox/2026-12-04-queue/expert-mesa-link12-09.md:61` | touches D12.24, D12.43: compare before folding in |
| WSD29 | `chain-inbox/2026-12-04-queue/expert-mesa-link12-09.md:63` | touches D17.15: compare before folding in |
| WSD30 | `chain-inbox/2026-12-04-queue/expert-mesa-link12-09.md:64` | touches D11.46: compare before folding in |
| WSD31 | `chain-inbox/2026-12-04-queue/expert-mesa-link12-09.md:65` | touches D12.41, L12.14: compare before folding in |
| WSD33 | `chain-inbox/2026-12-04-queue/expert-mesa-link12-09.md:67` | touches D11.52: compare before folding in |
| WTD2 | `chain-inbox/2026-12-04-queue/expert-mesa-link12-10.md:36` | touches D12.59: compare before folding in |
| WTD4 | `chain-inbox/2026-12-04-queue/expert-mesa-link12-10.md:38` | touches D11.52: compare before folding in |
| WTD5 | `chain-inbox/2026-12-04-queue/expert-mesa-link12-10.md:39` | touches D12.20, D12.59, S12.8: compare before folding in |
| WTD6 | `chain-inbox/2026-12-04-queue/expert-mesa-link12-10.md:40` | touches D12.33, D12.41: compare before folding in |
| WTD7 | `chain-inbox/2026-12-04-queue/expert-mesa-link12-10.md:41` | touches D10.33, D10.34: compare before folding in |
| WTD8 | `chain-inbox/2026-12-04-queue/expert-mesa-link12-10.md:42` | touches D12.12, D12.67: compare before folding in |
| WTD9 | `chain-inbox/2026-12-04-queue/expert-mesa-link12-10.md:43` | touches D12.12: compare before folding in |
| WTD10 | `chain-inbox/2026-12-04-queue/expert-mesa-link12-10.md:44` | touches D11.46: compare before folding in |
| WTD12 | `chain-inbox/2026-12-04-queue/expert-mesa-link12-10.md:46` | touches D12.42: compare before folding in |
| WTD14 | `chain-inbox/2026-12-04-queue/expert-mesa-link12-10.md:48` | touches S12.9: compare before folding in |
| WTD15 | `chain-inbox/2026-12-04-queue/expert-mesa-link12-10.md:49` | touches S12.11: compare before folding in |
| WTD16 | `chain-inbox/2026-12-04-queue/expert-mesa-link12-10.md:50` | touches O12.5: compare before folding in |
| WTD18 | `chain-inbox/2026-12-04-queue/expert-mesa-link12-10.md:52` | touches D10.28: compare before folding in |
| WTD20 | `chain-inbox/2026-12-04-queue/expert-mesa-link12-10.md:54` | touches L12.14: compare before folding in |
| WTD21 | `chain-inbox/2026-12-04-queue/expert-mesa-link12-10.md:55` | touches S17.20: compare before folding in |
| WTD22 | `chain-inbox/2026-12-04-queue/expert-mesa-link12-10.md:56` | touches D10.28: compare before folding in |
| WTD24 | `chain-inbox/2026-12-04-queue/expert-mesa-link12-10.md:58` | touches D12.26: compare before folding in |
| WTD26 | `chain-inbox/2026-12-04-queue/expert-mesa-link12-10.md:60` | touches C12.7: compare before folding in |
| WTD29 | `chain-inbox/2026-12-04-queue/expert-mesa-link12-10.md:63` | touches D10.28: compare before folding in |
| WTD31 | `chain-inbox/2026-12-04-queue/expert-mesa-link12-10.md:65` | touches L10.17: compare before folding in |
| WTD32 | `chain-inbox/2026-12-04-queue/expert-mesa-link12-10.md:66` | touches S12.9, S15.11: compare before folding in |
| WUD1 | `chain-inbox/2026-12-04-queue/expert-mesa-link12-11.md:35` | touches D12.43, D12.52: compare before folding in |
| WUD3 | `chain-inbox/2026-12-04-queue/expert-mesa-link12-11.md:37` | touches D12.3: compare before folding in |
| WUD4 | `chain-inbox/2026-12-04-queue/expert-mesa-link12-11.md:38` | touches O12.2: compare before folding in |
| WUD6 | `chain-inbox/2026-12-04-queue/expert-mesa-link12-11.md:40` | touches O12.11: compare before folding in |
| WUD10 | `chain-inbox/2026-12-04-queue/expert-mesa-link12-11.md:44` | touches D12.55, L12.23: compare before folding in |
| WUD11 | `chain-inbox/2026-12-04-queue/expert-mesa-link12-11.md:45` | touches D12.44: compare before folding in |
| WUD12 | `chain-inbox/2026-12-04-queue/expert-mesa-link12-11.md:46` | touches D12.14, D12.54: compare before folding in |
| WUD13 | `chain-inbox/2026-12-04-queue/expert-mesa-link12-11.md:47` | touches D15.16: compare before folding in |
| WUD14 | `chain-inbox/2026-12-04-queue/expert-mesa-link12-11.md:48` | touches D12.19, D12.20: compare before folding in |
| WUD15 | `chain-inbox/2026-12-04-queue/expert-mesa-link12-11.md:49` | touches D12.60, L12.10: compare before folding in |
| WUD17 | `chain-inbox/2026-12-04-queue/expert-mesa-link12-11.md:51` | touches D12.63: compare before folding in |
| WUD18 | `chain-inbox/2026-12-04-queue/expert-mesa-link12-11.md:52` | touches D12.56: compare before folding in |
| WUD21 | `chain-inbox/2026-12-04-queue/expert-mesa-link12-11.md:55` | touches D15.15: compare before folding in |
| WUD22 | `chain-inbox/2026-12-04-queue/expert-mesa-link12-11.md:56` | touches D12.8: compare before folding in |
| WVD1 | `chain-inbox/2026-12-04-queue/expert-mesa-link12-12.md:35` | touches D12.7, D15.26: compare before folding in |
| WVD2 | `chain-inbox/2026-12-04-queue/expert-mesa-link12-12.md:36` | touches L12.3: compare before folding in |
| WVD8 | `chain-inbox/2026-12-04-queue/expert-mesa-link12-12.md:42` | touches D12.18, D12.72: compare before folding in |
| WVD9 | `chain-inbox/2026-12-04-queue/expert-mesa-link12-12.md:43` | touches O12.3: compare before folding in |
| WVD12 | `chain-inbox/2026-12-04-queue/expert-mesa-link12-12.md:46` | touches L12.4: compare before folding in |
| WVD13 | `chain-inbox/2026-12-04-queue/expert-mesa-link12-12.md:47` | touches D12.12, L12.10: compare before folding in |
| WWD2 | `chain-inbox/2026-12-04-queue/expert-mesa-link12-13.md:36` | touches L12.8: compare before folding in |
| WWD6 | `chain-inbox/2026-12-04-queue/expert-mesa-link12-13.md:40` | touches D12.60: compare before folding in |
| WWD8 | `chain-inbox/2026-12-04-queue/expert-mesa-link12-13.md:42` | touches D12.10: compare before folding in |
| WWD9 | `chain-inbox/2026-12-04-queue/expert-mesa-link12-13.md:43` | touches L12.3: compare before folding in |
| WWD10 | `chain-inbox/2026-12-04-queue/expert-mesa-link12-13.md:44` | touches L12.8: compare before folding in |
| WXD1 | `chain-inbox/2026-12-04-queue/expert-mesa-link12-14.md:35` | touches D12.2: compare before folding in |
| WXD4 | `chain-inbox/2026-12-04-queue/expert-mesa-link12-14.md:38` | touches D14.3: compare before folding in |
| WXD5 | `chain-inbox/2026-12-04-queue/expert-mesa-link12-14.md:39` | touches D12.38: compare before folding in |
| WXD7 | `chain-inbox/2026-12-04-queue/expert-mesa-link12-14.md:41` | touches D12.1, O12.2: compare before folding in |
| WXD10 | `chain-inbox/2026-12-04-queue/expert-mesa-link12-14.md:44` | touches D11.47: compare before folding in |
| WXD11 | `chain-inbox/2026-12-04-queue/expert-mesa-link12-14.md:45` | touches D12.60, D12.75: compare before folding in |
| WXD13 | `chain-inbox/2026-12-04-queue/expert-mesa-link12-14.md:47` | touches B12.2, L12.22: compare before folding in |
| WXD14 | `chain-inbox/2026-12-04-queue/expert-mesa-link12-14.md:48` | touches B12.2, O12.1: compare before folding in |
| WXD16 | `chain-inbox/2026-12-04-queue/expert-mesa-link12-14.md:50` | touches D12.10: compare before folding in |
| WXD17 | `chain-inbox/2026-12-04-queue/expert-mesa-link12-14.md:51` | touches D12.56: compare before folding in |
| XCD1 | `chain-inbox/2026-12-04-queue/research-12-fold7-heat-fix-link5.md:18` | touches C5.7: compare before folding in |
| XCD2 | `chain-inbox/2026-12-04-queue/research-12-fold7-heat-fix-link5.md:19` | touches S5.1: compare before folding in |
| XDD1 | `chain-inbox/2026-12-04-queue/research-13-banana-native-link11.md:17` | touches D3.7: compare before folding in |
| XDD3 | `chain-inbox/2026-12-04-queue/research-13-banana-native-link11.md:19` | touches D3.7: compare before folding in |
| XED1 | `chain-inbox/2026-12-04-queue/research-13-banana-native-link18.md:24` | touches D18.7: compare before folding in |
| XED2 | `chain-inbox/2026-12-04-queue/research-13-banana-native-link18.md:25` | touches D18.37: compare before folding in |
| XED3 | `chain-inbox/2026-12-04-queue/research-13-banana-native-link18.md:26` | touches D18.7: compare before folding in |
| XED4 | `chain-inbox/2026-12-04-queue/research-13-banana-native-link18.md:27` | touches D18.37: compare before folding in |
| XED6 | `chain-inbox/2026-12-04-queue/research-13-banana-native-link18.md:29` | touches D18.20: compare before folding in |
| XED7 | `chain-inbox/2026-12-04-queue/research-13-banana-native-link18.md:30` | touches D10.23, D3.21, D3.7: compare before folding in |
| XED9 | `chain-inbox/2026-12-04-queue/research-13-banana-native-link18.md:32` | touches D18.12: compare before folding in |
| XED10 | `chain-inbox/2026-12-04-queue/research-13-banana-native-link18.md:33` | touches D5.12: compare before folding in |
| XFD1 | `chain-inbox/2026-12-04-queue/research-13-fold7-firmware-and-android-link10.md:26` | touches D10.4: compare before folding in |
| XFD4 | `chain-inbox/2026-12-04-queue/research-13-fold7-firmware-and-android-link10.md:29` | touches D10.4: compare before folding in |
| XFD5 | `chain-inbox/2026-12-04-queue/research-13-fold7-firmware-and-android-link10.md:30` | touches D5.37: compare before folding in |
| XFD6 | `chain-inbox/2026-12-04-queue/research-13-fold7-firmware-and-android-link10.md:31` | touches D16.33: compare before folding in |
| XFD7 | `chain-inbox/2026-12-04-queue/research-13-fold7-firmware-and-android-link10.md:32` | touches D10.38, D4.13: compare before folding in |
| XFD8 | `chain-inbox/2026-12-04-queue/research-13-fold7-firmware-and-android-link10.md:33` | touches D10.50: compare before folding in |
| XJD1 | `chain-inbox/2026-12-04-queue/research-13-measurement-gaps-link11.md:18` | touches D10.32: compare before folding in |
| XJD2 | `chain-inbox/2026-12-04-queue/research-13-measurement-gaps-link11.md:19` | touches D11.10: compare before folding in |
| XJD4 | `chain-inbox/2026-12-04-queue/research-13-measurement-gaps-link11.md:21` | touches D10.33: compare before folding in |
| XJD5 | `chain-inbox/2026-12-04-queue/research-13-measurement-gaps-link11.md:22` | touches B11.1: compare before folding in |
| XJD6 | `chain-inbox/2026-12-04-queue/research-13-measurement-gaps-link11.md:23` | touches D10.32: compare before folding in |
| XJD8 | `chain-inbox/2026-12-04-queue/research-13-measurement-gaps-link11.md:25` | touches B10.4: compare before folding in |
| XJD9 | `chain-inbox/2026-12-04-queue/research-13-measurement-gaps-link11.md:26` | touches D11.10: compare before folding in |
| XJD10 | `chain-inbox/2026-12-04-queue/research-13-measurement-gaps-link11.md:27` | touches D10.34: compare before folding in |
| XGD1 | `chain-inbox/2026-12-04-queue/research-13-measurement-gaps-link5.md:21` | touches D5.5: compare before folding in |
| XGD2 | `chain-inbox/2026-12-04-queue/research-13-measurement-gaps-link5.md:22` | touches D5.5, D5.52: compare before folding in |
| XGD3 | `chain-inbox/2026-12-04-queue/research-13-measurement-gaps-link5.md:23` | touches D7.14: compare before folding in |
| XGD4 | `chain-inbox/2026-12-04-queue/research-13-measurement-gaps-link5.md:24` | touches O12.2: compare before folding in |
| XGD6 | `chain-inbox/2026-12-04-queue/research-13-measurement-gaps-link5.md:26` | touches D7.15: compare before folding in |
| XGD8 | `chain-inbox/2026-12-04-queue/research-13-measurement-gaps-link5.md:28` | touches D5.9: compare before folding in |
| XGD9 | `chain-inbox/2026-12-04-queue/research-13-measurement-gaps-link5.md:29` | touches D11.40, D5.9: compare before folding in |
| XGD10 | `chain-inbox/2026-12-04-queue/research-13-measurement-gaps-link5.md:30` | touches D5.18: compare before folding in |
| XGD11 | `chain-inbox/2026-12-04-queue/research-13-measurement-gaps-link5.md:31` | touches D1.11, D11.40: compare before folding in |
| XGD13 | `chain-inbox/2026-12-04-queue/research-13-measurement-gaps-link5.md:33` | touches D15.2: compare before folding in |
| XGD16 | `chain-inbox/2026-12-04-queue/research-13-measurement-gaps-link5.md:36` | touches D6.33: compare before folding in |
| XGD17 | `chain-inbox/2026-12-04-queue/research-13-measurement-gaps-link5.md:37` | touches D10.28: compare before folding in |
| XHD1 | `chain-inbox/2026-12-04-queue/research-13-measurement-gaps-link7.md:17` | touches C11.5, D11.12: compare before folding in |
| XHD2 | `chain-inbox/2026-12-04-queue/research-13-measurement-gaps-link7.md:18` | touches D5.31: compare before folding in |
| XKD2 | `chain-inbox/2026-12-04-queue/research-13-wine-proton-link10.md:18` | touches D10.4: compare before folding in |
| XLD1 | `chain-inbox/2026-12-04-queue/research-13-wine-proton-link13.md:24` | touches D13.18: compare before folding in |
| XLD2 | `chain-inbox/2026-12-04-queue/research-13-wine-proton-link13.md:25` | touches D4.14: compare before folding in |
| XLD3 | `chain-inbox/2026-12-04-queue/research-13-wine-proton-link13.md:26` | touches D14.28: compare before folding in |
| XLD4 | `chain-inbox/2026-12-04-queue/research-13-wine-proton-link13.md:27` | touches D13.46, D13.47: compare before folding in |
| XLD5 | `chain-inbox/2026-12-04-queue/research-13-wine-proton-link13.md:28` | touches D13.14, D13.15: compare before folding in |
| XLD6 | `chain-inbox/2026-12-04-queue/research-13-wine-proton-link13.md:29` | touches D13.35: compare before folding in |
| XLD7 | `chain-inbox/2026-12-04-queue/research-13-wine-proton-link13.md:30` | touches D13.10: compare before folding in |
| XLD8 | `chain-inbox/2026-12-04-queue/research-13-wine-proton-link13.md:31` | touches D1.14, D1.28: compare before folding in |
| XLD9 | `chain-inbox/2026-12-04-queue/research-13-wine-proton-link13.md:32` | touches D13.42: compare before folding in |
| XND1 | `chain-inbox/2026-12-04-queue/research-adreno-830-link10.md:17` | touches D10.51, D11.3, D11.6: compare before folding in |
| XOD1 | `chain-inbox/2026-12-04-queue/research-adreno-830-link11.md:31` | touches D10.34: compare before folding in |
| XOD2 | `chain-inbox/2026-12-04-queue/research-adreno-830-link11.md:32` | touches D5.9: compare before folding in |
| XOD3 | `chain-inbox/2026-12-04-queue/research-adreno-830-link11.md:33` | touches D11.41: compare before folding in |
| XOD4 | `chain-inbox/2026-12-04-queue/research-adreno-830-link11.md:34` | touches D11.41: compare before folding in |
| XOD5 | `chain-inbox/2026-12-04-queue/research-adreno-830-link11.md:35` | touches D11.40: compare before folding in |
| XOD6 | `chain-inbox/2026-12-04-queue/research-adreno-830-link11.md:36` | touches D11.46: compare before folding in |
| XOD7 | `chain-inbox/2026-12-04-queue/research-adreno-830-link11.md:37` | touches O11.2: compare before folding in |
| XOD8 | `chain-inbox/2026-12-04-queue/research-adreno-830-link11.md:38` | touches D17.1: compare before folding in |
| XOD10 | `chain-inbox/2026-12-04-queue/research-adreno-830-link11.md:40` | touches D17.16, D17.8: compare before folding in |
| XOD11 | `chain-inbox/2026-12-04-queue/research-adreno-830-link11.md:41` | touches D17.10: compare before folding in |
| XOD14 | `chain-inbox/2026-12-04-queue/research-adreno-830-link11.md:44` | touches D14.19, D16.16: compare before folding in |
| XOD15 | `chain-inbox/2026-12-04-queue/research-adreno-830-link11.md:45` | touches D11.46: compare before folding in |
| XOD16 | `chain-inbox/2026-12-04-queue/research-adreno-830-link11.md:46` | touches O12.2: compare before folding in |
| XPD1 | `chain-inbox/2026-12-04-queue/research-adreno-830-link12.md:31` | touches D15.34, L15.19, O12.1: compare before folding in |
| XPD2 | `chain-inbox/2026-12-04-queue/research-adreno-830-link12.md:32` | touches B12.3, D15.4, O12.1: compare before folding in |
| XPD3 | `chain-inbox/2026-12-04-queue/research-adreno-830-link12.md:33` | touches D12.42, O12.6, S12.9: compare before folding in |
| XPD4 | `chain-inbox/2026-12-04-queue/research-adreno-830-link12.md:34` | touches D12.20, D17.6: compare before folding in |
| XPD5 | `chain-inbox/2026-12-04-queue/research-adreno-830-link12.md:35` | touches O12.5: compare before folding in |
| XPD6 | `chain-inbox/2026-12-04-queue/research-adreno-830-link12.md:36` | touches D12.32, D17.14, S12.10: compare before folding in |
| XPD7 | `chain-inbox/2026-12-04-queue/research-adreno-830-link12.md:37` | touches D12.42, O12.5: compare before folding in |
| XPD8 | `chain-inbox/2026-12-04-queue/research-adreno-830-link12.md:38` | touches D15.15, S12.9: compare before folding in |
| XPD10 | `chain-inbox/2026-12-04-queue/research-adreno-830-link12.md:40` | touches D15.6, S12.11: compare before folding in |
| XPD11 | `chain-inbox/2026-12-04-queue/research-adreno-830-link12.md:41` | touches D16.16, S17.20: compare before folding in |
| XPD12 | `chain-inbox/2026-12-04-queue/research-adreno-830-link12.md:42` | touches D12.7, L12.9, S12.10: compare before folding in |
| XPD13 | `chain-inbox/2026-12-04-queue/research-adreno-830-link12.md:43` | touches D12.43, D12.44: compare before folding in |
| XPD14 | `chain-inbox/2026-12-04-queue/research-adreno-830-link12.md:44` | touches D12.41, L12.14: compare before folding in |
| XPD15 | `chain-inbox/2026-12-04-queue/research-adreno-830-link12.md:45` | touches D11.39, L12.22, S17.5: compare before folding in |
| XPD17 | `chain-inbox/2026-12-04-queue/research-adreno-830-link12.md:47` | touches D14.19, D16.16: compare before folding in |
| XPD18 | `chain-inbox/2026-12-04-queue/research-adreno-830-link12.md:48` | touches L12.10, L12.9: compare before folding in |
| XPD19 | `chain-inbox/2026-12-04-queue/research-adreno-830-link12.md:49` | touches D12.65, S12.6: compare before folding in |
| XPD20 | `chain-inbox/2026-12-04-queue/research-adreno-830-link12.md:50` | touches D12.42, O12.6: compare before folding in |
| XPD21 | `chain-inbox/2026-12-04-queue/research-adreno-830-link12.md:51` | touches D12.42, S12.9: compare before folding in |
| XPD22 | `chain-inbox/2026-12-04-queue/research-adreno-830-link12.md:52` | touches D12.19, D17.16, D17.6: compare before folding in |
| XPD23 | `chain-inbox/2026-12-04-queue/research-adreno-830-link12.md:53` | touches D17.10, S17.22: compare before folding in |
| XPD24 | `chain-inbox/2026-12-04-queue/research-adreno-830-link12.md:54` | touches D12.10: compare before folding in |
| XPD25 | `chain-inbox/2026-12-04-queue/research-adreno-830-link12.md:55` | touches D12.33, D12.41: compare before folding in |
| XPD26 | `chain-inbox/2026-12-04-queue/research-adreno-830-link12.md:56` | touches D11.47: compare before folding in |
| XPD27 | `chain-inbox/2026-12-04-queue/research-adreno-830-link12.md:57` | touches D15.6: compare before folding in |
| XPD28 | `chain-inbox/2026-12-04-queue/research-adreno-830-link12.md:58` | touches D12.29: compare before folding in |
| XQD1 | `chain-inbox/2026-12-04-queue/research-adreno-830-link14.md:17` | touches D14.40, D14.6: compare before folding in |
| XRD1 | `chain-inbox/2026-12-04-queue/research-adreno-830-link15.md:19` | touches C15.4, L15.12: compare before folding in |
| XRD2 | `chain-inbox/2026-12-04-queue/research-adreno-830-link15.md:20` | touches C15.7: compare before folding in |
| XRD3 | `chain-inbox/2026-12-04-queue/research-adreno-830-link15.md:21` | touches D17.14, L15.7: compare before folding in |
| XRD4 | `chain-inbox/2026-12-04-queue/research-adreno-830-link15.md:22` | touches D17.13, S15.9: compare before folding in |
| XSD1 | `chain-inbox/2026-12-04-queue/research-adreno-830-link18.md:17` | touches D12.52, L12.6, S12.6: compare before folding in |
| XTD1 | `chain-inbox/2026-12-04-queue/research-adreno-830-link19.md:18` | touches D16.20, D19.10, D19.11: compare before folding in |
| XTD2 | `chain-inbox/2026-12-04-queue/research-adreno-830-link19.md:19` | touches D19.11: compare before folding in |
| XTD4 | `chain-inbox/2026-12-04-queue/research-adreno-830-link19.md:21` | touches D11.45, L3.15: compare before folding in |
| XTD5 | `chain-inbox/2026-12-04-queue/research-adreno-830-link19.md:22` | touches D11.43: compare before folding in |
| XTD7 | `chain-inbox/2026-12-04-queue/research-adreno-830-link19.md:24` | touches C14.4, C15.2: compare before folding in |
| XMD1 | `chain-inbox/2026-12-04-queue/research-adreno-830-link5.md:17` | touches D11.40: compare before folding in |
| XMD2 | `chain-inbox/2026-12-04-queue/research-adreno-830-link5.md:18` | touches D11.9: compare before folding in |
| XMD3 | `chain-inbox/2026-12-04-queue/research-adreno-830-link5.md:19` | touches D10.33, D10.34: compare before folding in |
| XZD1 | `chain-inbox/2026-12-04-queue/research-fps-link10.md:28` | touches S10.5: compare before folding in |
| XZD2 | `chain-inbox/2026-12-04-queue/research-fps-link10.md:29` | touches D7.37: compare before folding in |
| XZD5 | `chain-inbox/2026-12-04-queue/research-fps-link10.md:32` | touches D5.53: compare before folding in |
| XZD6 | `chain-inbox/2026-12-04-queue/research-fps-link10.md:33` | touches D5.53: compare before folding in |
| XZD7 | `chain-inbox/2026-12-04-queue/research-fps-link10.md:34` | touches D5.53: compare before folding in |
| XZD8 | `chain-inbox/2026-12-04-queue/research-fps-link10.md:35` | touches S17.33: compare before folding in |
| XZD9 | `chain-inbox/2026-12-04-queue/research-fps-link10.md:36` | touches D14.14: compare before folding in |
| XZD10 | `chain-inbox/2026-12-04-queue/research-fps-link10.md:37` | touches D7.11: compare before folding in |
| XZD15 | `chain-inbox/2026-12-04-queue/research-fps-link10.md:42` | touches D10.15, L10.13: compare before folding in |
| XZD16 | `chain-inbox/2026-12-04-queue/research-fps-link10.md:43` | touches C17.5, D13.32: compare before folding in |
| XZD17 | `chain-inbox/2026-12-04-queue/research-fps-link10.md:44` | touches D17.31: compare before folding in |
| XZD19 | `chain-inbox/2026-12-04-queue/research-fps-link10.md:46` | touches D7.23: compare before folding in |
| XZD20 | `chain-inbox/2026-12-04-queue/research-fps-link10.md:47` | touches C10.1, D11.14, L3.25: compare before folding in |
| XZD21 | `chain-inbox/2026-12-04-queue/research-fps-link10.md:48` | touches D11.14, D7.29: compare before folding in |
| XZD22 | `chain-inbox/2026-12-04-queue/research-fps-link10.md:49` | touches D18.3: compare before folding in |
| XZD24 | `chain-inbox/2026-12-04-queue/research-fps-link10.md:51` | touches D16.8: compare before folding in |
| XZD25 | `chain-inbox/2026-12-04-queue/research-fps-link10.md:52` | touches C10.1: compare before folding in |
| XZD26 | `chain-inbox/2026-12-04-queue/research-fps-link10.md:53` | touches D4.11: compare before folding in |
| XZD27 | `chain-inbox/2026-12-04-queue/research-fps-link10.md:54` | touches D10.15: compare before folding in |
| YAD1 | `chain-inbox/2026-12-04-queue/research-fps-link11.md:23` | touches D3.20, D7.2: compare before folding in |
| YAD2 | `chain-inbox/2026-12-04-queue/research-fps-link11.md:24` | touches C6.2, D6.9: compare before folding in |
| YAD3 | `chain-inbox/2026-12-04-queue/research-fps-link11.md:25` | touches D7.23: compare before folding in |
| YAD4 | `chain-inbox/2026-12-04-queue/research-fps-link11.md:26` | touches D7.23: compare before folding in |
| YAD5 | `chain-inbox/2026-12-04-queue/research-fps-link11.md:27` | touches D7.23: compare before folding in |
| YAD6 | `chain-inbox/2026-12-04-queue/research-fps-link11.md:28` | touches D7.23: compare before folding in |
| YAD10 | `chain-inbox/2026-12-04-queue/research-fps-link11.md:32` | touches D18.25, S18.9: compare before folding in |
| YAD11 | `chain-inbox/2026-12-04-queue/research-fps-link11.md:33` | touches D7.10: compare before folding in |
| YAD13 | `chain-inbox/2026-12-04-queue/research-fps-link11.md:35` | touches D7.10, S18.9: compare before folding in |
| YAD14 | `chain-inbox/2026-12-04-queue/research-fps-link11.md:36` | touches D7.10: compare before folding in |
| YAD15 | `chain-inbox/2026-12-04-queue/research-fps-link11.md:37` | touches D18.25: compare before folding in |
| YAD16 | `chain-inbox/2026-12-04-queue/research-fps-link11.md:38` | touches D7.10: compare before folding in |
| YAD18 | `chain-inbox/2026-12-04-queue/research-fps-link11.md:40` | touches D7.33: compare before folding in |
| YAD19 | `chain-inbox/2026-12-04-queue/research-fps-link11.md:41` | touches D3.8, L3.6: compare before folding in |
| YAD20 | `chain-inbox/2026-12-04-queue/research-fps-link11.md:42` | touches L11.24: compare before folding in |
| YAD22 | `chain-inbox/2026-12-04-queue/research-fps-link11.md:44` | touches D2.16, D3.10: compare before folding in |
| YAD23 | `chain-inbox/2026-12-04-queue/research-fps-link11.md:45` | touches S16.8: compare before folding in |
| YAD24 | `chain-inbox/2026-12-04-queue/research-fps-link11.md:46` | touches D1.14, D17.43, D7.10: compare before folding in |
| YAD25 | `chain-inbox/2026-12-04-queue/research-fps-link11.md:47` | touches C17.2: compare before folding in |
| YAD28 | `chain-inbox/2026-12-04-queue/research-fps-link11.md:50` | touches D7.2: compare before folding in |
| YAD30 | `chain-inbox/2026-12-04-queue/research-fps-link11.md:52` | touches D17.33: compare before folding in |
| YAD31 | `chain-inbox/2026-12-04-queue/research-fps-link11.md:53` | touches D7.10: compare before folding in |
| YAD32 | `chain-inbox/2026-12-04-queue/research-fps-link11.md:54` | touches D11.44, S11.3: compare before folding in |
| YAD33 | `chain-inbox/2026-12-04-queue/research-fps-link11.md:55` | touches D3.19: compare before folding in |
| YAD34 | `chain-inbox/2026-12-04-queue/research-fps-link11.md:56` | touches O17.10: compare before folding in |
| YAD35 | `chain-inbox/2026-12-04-queue/research-fps-link11.md:57` | touches D16.5, L10.5: compare before folding in |
| YBD1 | `chain-inbox/2026-12-04-queue/research-fps-link13.md:23` | touches D8.17, D8.18: compare before folding in |
| YBD2 | `chain-inbox/2026-12-04-queue/research-fps-link13.md:24` | touches D7.5: compare before folding in |
| YBD3 | `chain-inbox/2026-12-04-queue/research-fps-link13.md:25` | touches D7.5: compare before folding in |
| YBD4 | `chain-inbox/2026-12-04-queue/research-fps-link13.md:26` | touches D17.28, S17.29: compare before folding in |
| YBD5 | `chain-inbox/2026-12-04-queue/research-fps-link13.md:27` | touches C13.2, D13.2, D7.39: compare before folding in |
| YBD6 | `chain-inbox/2026-12-04-queue/research-fps-link13.md:28` | touches D1.9: compare before folding in |
| YBD7 | `chain-inbox/2026-12-04-queue/research-fps-link13.md:29` | touches D15.41, L2.13: compare before folding in |
| YBD8 | `chain-inbox/2026-12-04-queue/research-fps-link13.md:30` | touches L13.20: compare before folding in |
| YBD9 | `chain-inbox/2026-12-04-queue/research-fps-link13.md:31` | touches D17.27, D17.45: compare before folding in |
| YBD10 | `chain-inbox/2026-12-04-queue/research-fps-link13.md:32` | touches D15.20: compare before folding in |
| YBD11 | `chain-inbox/2026-12-04-queue/research-fps-link13.md:33` | touches C15.4: compare before folding in |
| YBD13 | `chain-inbox/2026-12-04-queue/research-fps-link13.md:35` | touches D17.29, S17.30: compare before folding in |
| YBD14 | `chain-inbox/2026-12-04-queue/research-fps-link13.md:36` | touches D10.19, D2.9: compare before folding in |
| YBD16 | `chain-inbox/2026-12-04-queue/research-fps-link13.md:38` | touches S17.29: compare before folding in |
| YBD17 | `chain-inbox/2026-12-04-queue/research-fps-link13.md:39` | touches C14.5, L14.13: compare before folding in |
| YCD1 | `chain-inbox/2026-12-04-queue/research-fps-link14.md:18` | touches D17.16, S17.23: compare before folding in |
| YCD2 | `chain-inbox/2026-12-04-queue/research-fps-link14.md:19` | touches S14.4: compare before folding in |
| YCD3 | `chain-inbox/2026-12-04-queue/research-fps-link14.md:20` | touches C14.1: compare before folding in |
| YCD4 | `chain-inbox/2026-12-04-queue/research-fps-link14.md:21` | touches D7.29: compare before folding in |
| YDD1 | `chain-inbox/2026-12-04-queue/research-fps-link16.md:18` | touches C15.4, D8.12: compare before folding in |
| YDD2 | `chain-inbox/2026-12-04-queue/research-fps-link16.md:19` | touches D8.24: compare before folding in |
| YED1 | `chain-inbox/2026-12-04-queue/research-fps-link17.md:22` | touches O12.2: compare before folding in |
| YED2 | `chain-inbox/2026-12-04-queue/research-fps-link17.md:23` | touches S17.33: compare before folding in |
| YED3 | `chain-inbox/2026-12-04-queue/research-fps-link17.md:24` | touches D7.15: compare before folding in |
| YED4 | `chain-inbox/2026-12-04-queue/research-fps-link17.md:25` | touches S17.33: compare before folding in |
| YED6 | `chain-inbox/2026-12-04-queue/research-fps-link17.md:27` | touches D7.4: compare before folding in |
| YED7 | `chain-inbox/2026-12-04-queue/research-fps-link17.md:28` | touches D18.4, D7.11: compare before folding in |
| YED8 | `chain-inbox/2026-12-04-queue/research-fps-link17.md:29` | touches D10.15, L10.13: compare before folding in |
| YED9 | `chain-inbox/2026-12-04-queue/research-fps-link17.md:30` | touches D1.10: compare before folding in |
| YFD1 | `chain-inbox/2026-12-04-queue/research-fps-link18.md:26` | touches C6.2: compare before folding in |
| YFD2 | `chain-inbox/2026-12-04-queue/research-fps-link18.md:27` | touches D7.3: compare before folding in |
| YFD3 | `chain-inbox/2026-12-04-queue/research-fps-link18.md:28` | touches D18.12: compare before folding in |
| YFD4 | `chain-inbox/2026-12-04-queue/research-fps-link18.md:29` | touches D6.5, O9.3: compare before folding in |
| YFD5 | `chain-inbox/2026-12-04-queue/research-fps-link18.md:30` | touches D5.11: compare before folding in |
| YFD6 | `chain-inbox/2026-12-04-queue/research-fps-link18.md:31` | touches D7.11: compare before folding in |
| YFD7 | `chain-inbox/2026-12-04-queue/research-fps-link18.md:32` | touches D7.11: compare before folding in |
| YFD9 | `chain-inbox/2026-12-04-queue/research-fps-link18.md:34` | touches D5.43: compare before folding in |
| YFD10 | `chain-inbox/2026-12-04-queue/research-fps-link18.md:35` | touches O18.4: compare before folding in |
| YFD11 | `chain-inbox/2026-12-04-queue/research-fps-link18.md:36` | touches L7.11: compare before folding in |
| YFD12 | `chain-inbox/2026-12-04-queue/research-fps-link18.md:37` | touches D7.23: compare before folding in |
| YFD14 | `chain-inbox/2026-12-04-queue/research-fps-link18.md:39` | touches D7.33: compare before folding in |
| YFD15 | `chain-inbox/2026-12-04-queue/research-fps-link18.md:40` | touches D18.23, D18.46: compare before folding in |
| YFD16 | `chain-inbox/2026-12-04-queue/research-fps-link18.md:41` | touches L3.26: compare before folding in |
| YFD18 | `chain-inbox/2026-12-04-queue/research-fps-link18.md:43` | touches L3.6: compare before folding in |
| YFD19 | `chain-inbox/2026-12-04-queue/research-fps-link18.md:44` | touches C10.6, O10.7: compare before folding in |
| YFD20 | `chain-inbox/2026-12-04-queue/research-fps-link18.md:45` | touches D3.7: compare before folding in |
| YFD21 | `chain-inbox/2026-12-04-queue/research-fps-link18.md:46` | touches D18.17: compare before folding in |
| YFD22 | `chain-inbox/2026-12-04-queue/research-fps-link18.md:47` | touches C12.2: compare before folding in |
| XUD1 | `chain-inbox/2026-12-04-queue/research-fps-link5-01.md:27` | touches C5.2, C5.9: compare before folding in |
| XUD2 | `chain-inbox/2026-12-04-queue/research-fps-link5-01.md:28` | touches C5.12, C7.1, D5.44: compare before folding in |
| XUD3 | `chain-inbox/2026-12-04-queue/research-fps-link5-01.md:29` | touches D5.53, L5.18: compare before folding in |
| XUD4 | `chain-inbox/2026-12-04-queue/research-fps-link5-01.md:30` | touches C5.11, D4.13, D5.37: compare before folding in |
| XUD5 | `chain-inbox/2026-12-04-queue/research-fps-link5-01.md:31` | touches C5.13: compare before folding in |
| XUD6 | `chain-inbox/2026-12-04-queue/research-fps-link5-01.md:32` | touches D5.8, L5.3, L7.13: compare before folding in |
| XUD7 | `chain-inbox/2026-12-04-queue/research-fps-link5-01.md:33` | touches D5.33, L5.16: compare before folding in |
| XUD9 | `chain-inbox/2026-12-04-queue/research-fps-link5-01.md:35` | touches D5.14, O9.1: compare before folding in |
| XUD10 | `chain-inbox/2026-12-04-queue/research-fps-link5-01.md:36` | touches L7.15: compare before folding in |
| XUD11 | `chain-inbox/2026-12-04-queue/research-fps-link5-01.md:37` | touches D5.48: compare before folding in |
| XUD12 | `chain-inbox/2026-12-04-queue/research-fps-link5-01.md:38` | touches D5.9: compare before folding in |
| XUD13 | `chain-inbox/2026-12-04-queue/research-fps-link5-01.md:39` | touches D5.10: compare before folding in |
| XUD14 | `chain-inbox/2026-12-04-queue/research-fps-link5-01.md:40` | touches D5.52, D7.37: compare before folding in |
| XUD15 | `chain-inbox/2026-12-04-queue/research-fps-link5-01.md:41` | touches D7.2, L7.2: compare before folding in |
| XVD1 | `chain-inbox/2026-12-04-queue/research-fps-link5-02.md:27` | touches D5.54, O7.1: compare before folding in |
| XVD2 | `chain-inbox/2026-12-04-queue/research-fps-link5-02.md:28` | touches O7.1: compare before folding in |
| XVD3 | `chain-inbox/2026-12-04-queue/research-fps-link5-02.md:29` | touches D5.54: compare before folding in |
| XVD4 | `chain-inbox/2026-12-04-queue/research-fps-link5-02.md:30` | touches D5.44: compare before folding in |
| XVD5 | `chain-inbox/2026-12-04-queue/research-fps-link5-02.md:31` | touches D5.9: compare before folding in |
| XVD6 | `chain-inbox/2026-12-04-queue/research-fps-link5-02.md:32` | touches O9.8, S5.2: compare before folding in |
| XVD7 | `chain-inbox/2026-12-04-queue/research-fps-link5-02.md:33` | touches D5.53, D7.37: compare before folding in |
| XVD8 | `chain-inbox/2026-12-04-queue/research-fps-link5-02.md:34` | touches D5.21: compare before folding in |
| XVD10 | `chain-inbox/2026-12-04-queue/research-fps-link5-02.md:36` | touches D7.14, O9.6: compare before folding in |
| XVD11 | `chain-inbox/2026-12-04-queue/research-fps-link5-02.md:37` | touches D7.14, L7.7: compare before folding in |
| XVD12 | `chain-inbox/2026-12-04-queue/research-fps-link5-02.md:38` | touches D5.11, L5.12, L5.21: compare before folding in |
| XVD13 | `chain-inbox/2026-12-04-queue/research-fps-link5-02.md:39` | touches C7.7: compare before folding in |
| XVD14 | `chain-inbox/2026-12-04-queue/research-fps-link5-02.md:40` | touches C5.7, C7.8: compare before folding in |
| XVD15 | `chain-inbox/2026-12-04-queue/research-fps-link5-02.md:41` | touches D5.12, D5.55: compare before folding in |
| XWD1 | `chain-inbox/2026-12-04-queue/research-fps-link7-01.md:30` | touches D7.14: compare before folding in |
| XWD2 | `chain-inbox/2026-12-04-queue/research-fps-link7-01.md:31` | touches D6.23: compare before folding in |
| XWD3 | `chain-inbox/2026-12-04-queue/research-fps-link7-01.md:32` | touches D7.33: compare before folding in |
| XWD4 | `chain-inbox/2026-12-04-queue/research-fps-link7-01.md:33` | touches L7.8: compare before folding in |
| XWD6 | `chain-inbox/2026-12-04-queue/research-fps-link7-01.md:35` | touches C7.5: compare before folding in |
| XXD1 | `chain-inbox/2026-12-04-queue/research-fps-link7-02.md:29` | touches C7.5, D3.13: compare before folding in |
| XXD2 | `chain-inbox/2026-12-04-queue/research-fps-link7-02.md:30` | touches D7.11: compare before folding in |
| XXD3 | `chain-inbox/2026-12-04-queue/research-fps-link7-02.md:31` | touches D7.11: compare before folding in |
| XXD4 | `chain-inbox/2026-12-04-queue/research-fps-link7-02.md:32` | touches C5.13: compare before folding in |
| XXD5 | `chain-inbox/2026-12-04-queue/research-fps-link7-02.md:33` | touches C7.3, D7.17: compare before folding in |
| XXD6 | `chain-inbox/2026-12-04-queue/research-fps-link7-02.md:34` | touches O9.2: compare before folding in |
| XYD1 | `chain-inbox/2026-12-04-queue/research-fps-link8.md:20` | touches L1.16: compare before folding in |
| XYD3 | `chain-inbox/2026-12-04-queue/research-fps-link8.md:22` | touches D1.10: compare before folding in |
| XYD4 | `chain-inbox/2026-12-04-queue/research-fps-link8.md:23` | touches C15.7, D8.24: compare before folding in |
| XYD5 | `chain-inbox/2026-12-04-queue/research-fps-link8.md:24` | touches C7.6, D7.15: compare before folding in |
| XYD6 | `chain-inbox/2026-12-04-queue/research-fps-link8.md:25` | touches D16.41, S17.33: compare before folding in |
| XYD7 | `chain-inbox/2026-12-04-queue/research-fps-link8.md:26` | touches O9.4: compare before folding in |
| XYD8 | `chain-inbox/2026-12-04-queue/research-fps-link8.md:27` | touches D16.26, D7.10, D7.13: compare before folding in |
| XYD9 | `chain-inbox/2026-12-04-queue/research-fps-link8.md:28` | touches D7.13: compare before folding in |
| YJD1 | `chain-inbox/2026-12-04-queue/research-gamenative-link11.md:18` | touches S12.7, S17.15: compare before folding in |
| YJD2 | `chain-inbox/2026-12-04-queue/research-gamenative-link11.md:19` | touches D12.19, D12.20: compare before folding in |
| YJD3 | `chain-inbox/2026-12-04-queue/research-gamenative-link11.md:20` | touches C12.3: compare before folding in |
| YKD1 | `chain-inbox/2026-12-04-queue/research-gamenative-link12.md:17` | touches D12.41, D17.29: compare before folding in |
| YKD2 | `chain-inbox/2026-12-04-queue/research-gamenative-link12.md:18` | touches D12.41: compare before folding in |
| YLD1 | `chain-inbox/2026-12-04-queue/research-gamenative-link13.md:21` | touches D17.44: compare before folding in |
| YLD3 | `chain-inbox/2026-12-04-queue/research-gamenative-link13.md:23` | touches L13.23: compare before folding in |
| YLD5 | `chain-inbox/2026-12-04-queue/research-gamenative-link13.md:25` | touches D13.15: compare before folding in |
| YLD6 | `chain-inbox/2026-12-04-queue/research-gamenative-link13.md:26` | touches D13.14: compare before folding in |
| YMD2 | `chain-inbox/2026-12-04-queue/research-gamenative-link16.md:30` | touches D13.53: compare before folding in |
| YMD4 | `chain-inbox/2026-12-04-queue/research-gamenative-link16.md:32` | touches C17.7: compare before folding in |
| YMD7 | `chain-inbox/2026-12-04-queue/research-gamenative-link16.md:35` | touches M11.14: compare before folding in |
| YMD8 | `chain-inbox/2026-12-04-queue/research-gamenative-link16.md:36` | touches D16.28: compare before folding in |
| YND1 | `chain-inbox/2026-12-04-queue/research-gamenative-link17.md:17` | touches C16.1, D17.2: compare before folding in |
| YGD1 | `chain-inbox/2026-12-04-queue/research-gamenative-link5.md:17` | touches C5.1, D13.43, D13.49, D17.24: compare before folding in |
| YHD1 | `chain-inbox/2026-12-04-queue/research-gamenative-link8.md:17` | touches D8.24, D8.28: compare before folding in |
| YHD2 | `chain-inbox/2026-12-04-queue/research-gamenative-link8.md:18` | touches D8.1: compare before folding in |
| YHD3 | `chain-inbox/2026-12-04-queue/research-gamenative-link8.md:19` | touches D16.9: compare before folding in |
| WZD1 | `chain-inbox/2026-12-04-queue/research-link11.md:17` | touches D11.18, L11.22: compare before folding in |
| WZD2 | `chain-inbox/2026-12-04-queue/research-link11.md:18` | touches L11.26: compare before folding in |
| WZD3 | `chain-inbox/2026-12-04-queue/research-link11.md:19` | touches O11.1: compare before folding in |
| WZD4 | `chain-inbox/2026-12-04-queue/research-link11.md:20` | touches D12.69: compare before folding in |
| XAD1 | `chain-inbox/2026-12-04-queue/research-link13.md:19` | touches C12.3, D1.10, D1.28, D1.9, D13.56: compare before folding in |
| XAD2 | `chain-inbox/2026-12-04-queue/research-link13.md:20` | touches D1.9: compare before folding in |
| XAD3 | `chain-inbox/2026-12-04-queue/research-link13.md:21` | touches C5.3: compare before folding in |
| XAD4 | `chain-inbox/2026-12-04-queue/research-link13.md:22` | touches D6.23: compare before folding in |
| XAD5 | `chain-inbox/2026-12-04-queue/research-link13.md:23` | touches D12.8, D17.43: compare before folding in |
| XAD6 | `chain-inbox/2026-12-04-queue/research-link13.md:24` | touches D13.42, D13.51: compare before folding in |
| XAD7 | `chain-inbox/2026-12-04-queue/research-link13.md:25` | touches D13.49, D16.4: compare before folding in |
| XAD9 | `chain-inbox/2026-12-04-queue/research-link13.md:27` | touches D17.42, D17.44: compare before folding in |
| XAD10 | `chain-inbox/2026-12-04-queue/research-link13.md:28` | touches D12.48: compare before folding in |
| XBD1 | `chain-inbox/2026-12-04-queue/research-link16.md:18` | touches D17.41, O12.2: compare before folding in |
| WYD1 | `chain-inbox/2026-12-04-queue/research-link5.md:17` | touches C5.13, D5.48: compare before folding in |
| WYD2 | `chain-inbox/2026-12-04-queue/research-link5.md:18` | touches O9.2: compare before folding in |
| WYD3 | `chain-inbox/2026-12-04-queue/research-link5.md:19` | touches O9.2: compare before folding in |
| YPD1 | `chain-inbox/2026-12-04-queue/research-memory-maps-link10.md:31` | touches D4.40: compare before folding in |
| YPD4 | `chain-inbox/2026-12-04-queue/research-memory-maps-link10.md:34` | touches D7.23: compare before folding in |
| YPD7 | `chain-inbox/2026-12-04-queue/research-memory-maps-link10.md:37` | touches D7.23: compare before folding in |
| YPD15 | `chain-inbox/2026-12-04-queue/research-memory-maps-link10.md:45` | touches D7.23: compare before folding in |
| YRD2 | `chain-inbox/2026-12-04-queue/research-memory-maps-link18.md:24` | touches D7.23: compare before folding in |
| YRD7 | `chain-inbox/2026-12-04-queue/research-memory-maps-link18.md:29` | touches D18.15: compare before folding in |
| YRD9 | `chain-inbox/2026-12-04-queue/research-memory-maps-link18.md:31` | touches D7.23: compare before folding in |
| YOD1 | `chain-inbox/2026-12-04-queue/research-memory-maps-link3.md:17` | touches D3.11, D4.40: compare before folding in |
| YOD2 | `chain-inbox/2026-12-04-queue/research-memory-maps-link3.md:18` | touches D18.15, D7.23: compare before folding in |
| YUD1 | `chain-inbox/2026-12-04-queue/research-turnip-adreno830-link11.md:19` | touches D16.13: compare before folding in |
| YVD1 | `chain-inbox/2026-12-04-queue/research-turnip-adreno830-link12.md:28` | touches D11.37, D11.52, D12.26: compare before folding in |
| YVD2 | `chain-inbox/2026-12-04-queue/research-turnip-adreno830-link12.md:29` | touches D11.36, D12.16, D15.8, D8.27: compare before folding in |
| YVD3 | `chain-inbox/2026-12-04-queue/research-turnip-adreno830-link12.md:30` | touches D12.30: compare before folding in |
| YVD4 | `chain-inbox/2026-12-04-queue/research-turnip-adreno830-link12.md:31` | touches D12.30: compare before folding in |
| YVD6 | `chain-inbox/2026-12-04-queue/research-turnip-adreno830-link12.md:33` | touches D12.2: compare before folding in |
| YVD8 | `chain-inbox/2026-12-04-queue/research-turnip-adreno830-link12.md:35` | touches D12.67: compare before folding in |
| YVD9 | `chain-inbox/2026-12-04-queue/research-turnip-adreno830-link12.md:36` | touches D12.11, D12.67: compare before folding in |
| YVD12 | `chain-inbox/2026-12-04-queue/research-turnip-adreno830-link12.md:39` | touches C12.2: compare before folding in |
| YVD13 | `chain-inbox/2026-12-04-queue/research-turnip-adreno830-link12.md:40` | touches D12.18, D12.72, D12.73: compare before folding in |
| YVD14 | `chain-inbox/2026-12-04-queue/research-turnip-adreno830-link12.md:41` | touches D8.27, O12.1: compare before folding in |
| YVD15 | `chain-inbox/2026-12-04-queue/research-turnip-adreno830-link12.md:42` | touches D12.42, O12.5, S12.9: compare before folding in |
| YVD16 | `chain-inbox/2026-12-04-queue/research-turnip-adreno830-link12.md:43` | touches D12.68, D13.50: compare before folding in |
| YWD1 | `chain-inbox/2026-12-04-queue/research-turnip-adreno830-link19.md:17` | touches C12.2, D19.43: compare before folding in |
| YYD1 | `chain-inbox/2026-12-04-queue/research-upstream-dxvk-link11.md:17` | touches D14.1, O14.1: compare before folding in |
| YYD2 | `chain-inbox/2026-12-04-queue/research-upstream-dxvk-link11.md:18` | touches D14.32: compare before folding in |
| YYD4 | `chain-inbox/2026-12-04-queue/research-upstream-dxvk-link11.md:20` | touches D13.1: compare before folding in |
| YZD1 | `chain-inbox/2026-12-04-queue/research-upstream-dxvk-link13.md:22` | touches L14.19: compare before folding in |
| YZD3 | `chain-inbox/2026-12-04-queue/research-upstream-dxvk-link13.md:24` | touches D14.20: compare before folding in |
| YZD4 | `chain-inbox/2026-12-04-queue/research-upstream-dxvk-link13.md:25` | touches D14.31: compare before folding in |
| YZD5 | `chain-inbox/2026-12-04-queue/research-upstream-dxvk-link13.md:26` | touches D14.36: compare before folding in |
| YZD7 | `chain-inbox/2026-12-04-queue/research-upstream-dxvk-link13.md:28` | touches D17.17: compare before folding in |
| YZD8 | `chain-inbox/2026-12-04-queue/research-upstream-dxvk-link13.md:29` | touches D17.3: compare before folding in |
| YZD10 | `chain-inbox/2026-12-04-queue/research-upstream-dxvk-link13.md:31` | touches B14.7, D14.34, D14.38: compare before folding in |
| YZD11 | `chain-inbox/2026-12-04-queue/research-upstream-dxvk-link13.md:32` | touches B14.7, C14.11, D14.34: compare before folding in |
| YZD12 | `chain-inbox/2026-12-04-queue/research-upstream-dxvk-link13.md:33` | touches D15.43, D2.22: compare before folding in |
| ZAD1 | `chain-inbox/2026-12-04-queue/research-upstream-dxvk-link14-01.md:36` | touches D4.23: compare before folding in |
| ZAD2 | `chain-inbox/2026-12-04-queue/research-upstream-dxvk-link14-01.md:37` | touches D14.21: compare before folding in |
| ZAD3 | `chain-inbox/2026-12-04-queue/research-upstream-dxvk-link14-01.md:38` | touches D14.34: compare before folding in |
| ZAD4 | `chain-inbox/2026-12-04-queue/research-upstream-dxvk-link14-01.md:39` | touches D14.15, D15.40: compare before folding in |
| ZAD6 | `chain-inbox/2026-12-04-queue/research-upstream-dxvk-link14-01.md:41` | touches D14.16, D14.7: compare before folding in |
| ZAD10 | `chain-inbox/2026-12-04-queue/research-upstream-dxvk-link14-01.md:45` | touches B14.2, D14.2: compare before folding in |
| ZAD11 | `chain-inbox/2026-12-04-queue/research-upstream-dxvk-link14-01.md:46` | touches D14.33: compare before folding in |
| ZAD12 | `chain-inbox/2026-12-04-queue/research-upstream-dxvk-link14-01.md:47` | touches D14.16: compare before folding in |
| ZAD13 | `chain-inbox/2026-12-04-queue/research-upstream-dxvk-link14-01.md:48` | touches L14.7: compare before folding in |
| ZAD14 | `chain-inbox/2026-12-04-queue/research-upstream-dxvk-link14-01.md:49` | touches D14.36, S14.2: compare before folding in |
| ZAD16 | `chain-inbox/2026-12-04-queue/research-upstream-dxvk-link14-01.md:51` | touches D14.6: compare before folding in |
| ZAD17 | `chain-inbox/2026-12-04-queue/research-upstream-dxvk-link14-01.md:52` | touches S14.5: compare before folding in |
| ZAD18 | `chain-inbox/2026-12-04-queue/research-upstream-dxvk-link14-01.md:53` | touches D14.6, S14.6: compare before folding in |
| ZAD20 | `chain-inbox/2026-12-04-queue/research-upstream-dxvk-link14-01.md:55` | touches D14.23, D14.24: compare before folding in |
| ZAD21 | `chain-inbox/2026-12-04-queue/research-upstream-dxvk-link14-01.md:56` | touches S14.2: compare before folding in |
| ZAD22 | `chain-inbox/2026-12-04-queue/research-upstream-dxvk-link14-01.md:57` | touches D14.37, D5.3: compare before folding in |
| ZAD23 | `chain-inbox/2026-12-04-queue/research-upstream-dxvk-link14-01.md:58` | touches D14.17: compare before folding in |
| ZAD24 | `chain-inbox/2026-12-04-queue/research-upstream-dxvk-link14-01.md:59` | touches D14.23: compare before folding in |
| ZAD25 | `chain-inbox/2026-12-04-queue/research-upstream-dxvk-link14-01.md:60` | touches D14.14: compare before folding in |
| ZAD26 | `chain-inbox/2026-12-04-queue/research-upstream-dxvk-link14-01.md:61` | touches D14.14, D14.6: compare before folding in |
| ZBD1 | `chain-inbox/2026-12-04-queue/research-upstream-dxvk-link14-02.md:36` | touches D14.14: compare before folding in |
| ZBD3 | `chain-inbox/2026-12-04-queue/research-upstream-dxvk-link14-02.md:38` | touches D14.6, L14.16: compare before folding in |
| ZBD4 | `chain-inbox/2026-12-04-queue/research-upstream-dxvk-link14-02.md:39` | touches D14.14: compare before folding in |
| ZBD7 | `chain-inbox/2026-12-04-queue/research-upstream-dxvk-link14-02.md:42` | touches D14.10, L14.18: compare before folding in |
| ZBD8 | `chain-inbox/2026-12-04-queue/research-upstream-dxvk-link14-02.md:43` | touches D14.41: compare before folding in |
| ZBD10 | `chain-inbox/2026-12-04-queue/research-upstream-dxvk-link14-02.md:45` | touches L14.10, S14.2: compare before folding in |
| ZBD11 | `chain-inbox/2026-12-04-queue/research-upstream-dxvk-link14-02.md:46` | touches D14.20: compare before folding in |
| ZBD13 | `chain-inbox/2026-12-04-queue/research-upstream-dxvk-link14-02.md:48` | touches D12.46: compare before folding in |
| ZBD14 | `chain-inbox/2026-12-04-queue/research-upstream-dxvk-link14-02.md:49` | touches D14.4: compare before folding in |
| ZBD15 | `chain-inbox/2026-12-04-queue/research-upstream-dxvk-link14-02.md:50` | touches D14.20: compare before folding in |
| ZBD18 | `chain-inbox/2026-12-04-queue/research-upstream-dxvk-link14-02.md:53` | touches D14.4: compare before folding in |
| ZBD20 | `chain-inbox/2026-12-04-queue/research-upstream-dxvk-link14-02.md:55` | touches D14.7: compare before folding in |
| ZCD1 | `chain-inbox/2026-12-04-queue/research-upstream-dxvk-link14-03.md:36` | touches D14.11: compare before folding in |
| ZCD2 | `chain-inbox/2026-12-04-queue/research-upstream-dxvk-link14-03.md:37` | touches D14.10, D14.9: compare before folding in |
| ZCD3 | `chain-inbox/2026-12-04-queue/research-upstream-dxvk-link14-03.md:38` | touches D14.11, L14.5: compare before folding in |
| ZCD4 | `chain-inbox/2026-12-04-queue/research-upstream-dxvk-link14-03.md:39` | touches D14.19, L14.6, S14.2: compare before folding in |
| ZCD5 | `chain-inbox/2026-12-04-queue/research-upstream-dxvk-link14-03.md:40` | touches D14.32, D14.7: compare before folding in |
| ZCD7 | `chain-inbox/2026-12-04-queue/research-upstream-dxvk-link14-03.md:42` | touches D14.7: compare before folding in |
| ZCD8 | `chain-inbox/2026-12-04-queue/research-upstream-dxvk-link14-03.md:43` | touches D14.38: compare before folding in |
| ZCD9 | `chain-inbox/2026-12-04-queue/research-upstream-dxvk-link14-03.md:44` | names lines that no longer stand: B14.9; touches B14.9: compare before folding in |
| ZCD10 | `chain-inbox/2026-12-04-queue/research-upstream-dxvk-link14-03.md:45` | touches C14.2, D14.7: compare before folding in |
| ZCD12 | `chain-inbox/2026-12-04-queue/research-upstream-dxvk-link14-03.md:47` | names lines that no longer stand: B14.9; touches B14.9, S14.6: compare before folding in |
| ZCD13 | `chain-inbox/2026-12-04-queue/research-upstream-dxvk-link14-03.md:48` | touches D14.1, D14.3: compare before folding in |
| ZCD15 | `chain-inbox/2026-12-04-queue/research-upstream-dxvk-link14-03.md:50` | touches D14.2, L14.2: compare before folding in |
| ZCD16 | `chain-inbox/2026-12-04-queue/research-upstream-dxvk-link14-03.md:51` | touches D12.54: compare before folding in |
| ZCD17 | `chain-inbox/2026-12-04-queue/research-upstream-dxvk-link14-03.md:52` | touches D14.21, L14.13: compare before folding in |
| ZCD18 | `chain-inbox/2026-12-04-queue/research-upstream-dxvk-link14-03.md:53` | touches D14.27, S14.7: compare before folding in |
| ZDD2 | `chain-inbox/2026-12-04-queue/research-upstream-dxvk-link14-04.md:37` | touches D14.32: compare before folding in |
| ZDD4 | `chain-inbox/2026-12-04-queue/research-upstream-dxvk-link14-04.md:39` | touches D14.10, L14.18: compare before folding in |
| ZDD5 | `chain-inbox/2026-12-04-queue/research-upstream-dxvk-link14-04.md:40` | touches D12.47, L14.18: compare before folding in |
| ZDD6 | `chain-inbox/2026-12-04-queue/research-upstream-dxvk-link14-04.md:41` | touches D14.26: compare before folding in |
| ZDD7 | `chain-inbox/2026-12-04-queue/research-upstream-dxvk-link14-04.md:42` | touches D14.33: compare before folding in |
| ZDD10 | `chain-inbox/2026-12-04-queue/research-upstream-dxvk-link14-04.md:45` | touches D14.41: compare before folding in |
| ZDD11 | `chain-inbox/2026-12-04-queue/research-upstream-dxvk-link14-04.md:46` | touches D14.2: compare before folding in |
| ZDD12 | `chain-inbox/2026-12-04-queue/research-upstream-dxvk-link14-04.md:47` | touches D14.4: compare before folding in |
| ZDD16 | `chain-inbox/2026-12-04-queue/research-upstream-dxvk-link14-04.md:51` | touches D14.6: compare before folding in |
| ZDD17 | `chain-inbox/2026-12-04-queue/research-upstream-dxvk-link14-04.md:52` | touches D14.15, D15.40: compare before folding in |
| ZDD18 | `chain-inbox/2026-12-04-queue/research-upstream-dxvk-link14-04.md:53` | touches D14.13, L14.9: compare before folding in |
| ZDD19 | `chain-inbox/2026-12-04-queue/research-upstream-dxvk-link14-04.md:54` | touches D14.13: compare before folding in |
| ZDD20 | `chain-inbox/2026-12-04-queue/research-upstream-dxvk-link14-04.md:55` | touches D14.15, S14.8: compare before folding in |
| ZDD22 | `chain-inbox/2026-12-04-queue/research-upstream-dxvk-link14-04.md:57` | touches S14.3, S14.4, S14.7, S14.8: compare before folding in |
| ZED6 | `chain-inbox/2026-12-04-queue/research-upstream-dxvk-link14-05.md:41` | touches D14.9: compare before folding in |
| ZED9 | `chain-inbox/2026-12-04-queue/research-upstream-dxvk-link14-05.md:44` | touches D14.38, S14.2: compare before folding in |
| ZED10 | `chain-inbox/2026-12-04-queue/research-upstream-dxvk-link14-05.md:45` | touches D14.32: compare before folding in |
| ZED11 | `chain-inbox/2026-12-04-queue/research-upstream-dxvk-link14-05.md:46` | touches D14.30: compare before folding in |
| ZED12 | `chain-inbox/2026-12-04-queue/research-upstream-dxvk-link14-05.md:47` | touches D14.30: compare before folding in |
| ZED14 | `chain-inbox/2026-12-04-queue/research-upstream-dxvk-link14-05.md:49` | touches B14.7, D14.38: compare before folding in |
| ZED15 | `chain-inbox/2026-12-04-queue/research-upstream-dxvk-link14-05.md:50` | touches D15.41: compare before folding in |
| ZED16 | `chain-inbox/2026-12-04-queue/research-upstream-dxvk-link14-05.md:51` | touches B14.5: compare before folding in |
| ZED18 | `chain-inbox/2026-12-04-queue/research-upstream-dxvk-link14-05.md:53` | touches D14.42: compare before folding in |
| ZED19 | `chain-inbox/2026-12-04-queue/research-upstream-dxvk-link14-05.md:54` | touches B14.5, D14.42: compare before folding in |
| ZED21 | `chain-inbox/2026-12-04-queue/research-upstream-dxvk-link14-05.md:56` | touches D14.42: compare before folding in |
| ZFD2 | `chain-inbox/2026-12-04-queue/research-upstream-dxvk-link14-06.md:34` | touches D14.37: compare before folding in |
| ZFD7 | `chain-inbox/2026-12-04-queue/research-upstream-dxvk-link14-06.md:39` | touches D14.22: compare before folding in |
| ZFD8 | `chain-inbox/2026-12-04-queue/research-upstream-dxvk-link14-06.md:40` | touches D14.21: compare before folding in |
| ZFD9 | `chain-inbox/2026-12-04-queue/research-upstream-dxvk-link14-06.md:41` | touches D14.43: compare before folding in |
| ZFD11 | `chain-inbox/2026-12-04-queue/research-upstream-dxvk-link14-06.md:43` | touches D14.1: compare before folding in |
| ZFD12 | `chain-inbox/2026-12-04-queue/research-upstream-dxvk-link14-06.md:44` | touches D14.25: compare before folding in |
| ZFD13 | `chain-inbox/2026-12-04-queue/research-upstream-dxvk-link14-06.md:45` | touches C14.11, C14.3, C14.4: compare before folding in |
| ZFD14 | `chain-inbox/2026-12-04-queue/research-upstream-dxvk-link14-06.md:46` | touches D14.23, D14.39: compare before folding in |
| ZFD15 | `chain-inbox/2026-12-04-queue/research-upstream-dxvk-link14-06.md:47` | touches D14.21: compare before folding in |
| ZFD16 | `chain-inbox/2026-12-04-queue/research-upstream-dxvk-link14-06.md:48` | touches D14.19, D14.29: compare before folding in |
| ZFD17 | `chain-inbox/2026-12-04-queue/research-upstream-dxvk-link14-06.md:49` | touches D14.35: compare before folding in |
| ZFD18 | `chain-inbox/2026-12-04-queue/research-upstream-dxvk-link14-06.md:50` | touches D14.21, D14.38: compare before folding in |
| ZFD19 | `chain-inbox/2026-12-04-queue/research-upstream-dxvk-link14-06.md:51` | touches D14.23: compare before folding in |
| YXD1 | `chain-inbox/2026-12-04-queue/research-upstream-dxvk-link4.md:20` | touches D14.11: compare before folding in |
| YXD2 | `chain-inbox/2026-12-04-queue/research-upstream-dxvk-link4.md:21` | touches D14.11, L14.5: compare before folding in |
| YXD4 | `chain-inbox/2026-12-04-queue/research-upstream-dxvk-link4.md:23` | touches D14.18, L14.8: compare before folding in |
| YXD6 | `chain-inbox/2026-12-04-queue/research-upstream-dxvk-link4.md:25` | touches D14.9, S14.6: compare before folding in |
| YXD7 | `chain-inbox/2026-12-04-queue/research-upstream-dxvk-link4.md:26` | touches D11.51: compare before folding in |
| YXD8 | `chain-inbox/2026-12-04-queue/research-upstream-dxvk-link4.md:27` | touches D14.19, D14.8: compare before folding in |
| YXD9 | `chain-inbox/2026-12-04-queue/research-upstream-dxvk-link4.md:28` | touches D13.49, D14.11, D14.12: compare before folding in |
| YXD10 | `chain-inbox/2026-12-04-queue/research-upstream-dxvk-link4.md:29` | touches D14.22, D17.3: compare before folding in |
| ZHD1 | `chain-inbox/2026-12-04-queue/research-vulkan-link10.md:21` | touches D14.28: compare before folding in |
| ZHD2 | `chain-inbox/2026-12-04-queue/research-vulkan-link10.md:22` | touches D12.55: compare before folding in |
| ZHD3 | `chain-inbox/2026-12-04-queue/research-vulkan-link10.md:23` | touches D11.29: compare before folding in |
| ZHD4 | `chain-inbox/2026-12-04-queue/research-vulkan-link10.md:24` | touches D11.28, D11.29: compare before folding in |
| ZHD5 | `chain-inbox/2026-12-04-queue/research-vulkan-link10.md:25` | touches D11.28: compare before folding in |
| ZHD6 | `chain-inbox/2026-12-04-queue/research-vulkan-link10.md:26` | touches D14.28: compare before folding in |
| ZHD7 | `chain-inbox/2026-12-04-queue/research-vulkan-link10.md:27` | touches D14.28: compare before folding in |
| ZHD8 | `chain-inbox/2026-12-04-queue/research-vulkan-link10.md:28` | touches D11.24: compare before folding in |
| ZHD10 | `chain-inbox/2026-12-04-queue/research-vulkan-link10.md:30` | touches D10.37, S10.10: compare before folding in |
| ZHD11 | `chain-inbox/2026-12-04-queue/research-vulkan-link10.md:31` | touches C14.6: compare before folding in |
| ZID1 | `chain-inbox/2026-12-04-queue/research-vulkan-link11-01.md:36` | touches D12.44, D19.54: compare before folding in |
| ZID3 | `chain-inbox/2026-12-04-queue/research-vulkan-link11-01.md:38` | touches D11.26: compare before folding in |
| ZID5 | `chain-inbox/2026-12-04-queue/research-vulkan-link11-01.md:40` | touches D12.54: compare before folding in |
| ZID7 | `chain-inbox/2026-12-04-queue/research-vulkan-link11-01.md:42` | touches D11.26: compare before folding in |
| ZID10 | `chain-inbox/2026-12-04-queue/research-vulkan-link11-01.md:45` | names lines that no longer stand: B11.5; touches B11.5: compare before folding in |
| ZID12 | `chain-inbox/2026-12-04-queue/research-vulkan-link11-01.md:47` | touches D11.26, D12.44: compare before folding in |
| ZJD1 | `chain-inbox/2026-12-04-queue/research-vulkan-link11-02.md:36` | touches D11.18, D15.1: compare before folding in |
| ZJD2 | `chain-inbox/2026-12-04-queue/research-vulkan-link11-02.md:37` | touches D11.28, D11.29: compare before folding in |
| ZJD3 | `chain-inbox/2026-12-04-queue/research-vulkan-link11-02.md:38` | touches D11.29, D14.28: compare before folding in |
| ZJD4 | `chain-inbox/2026-12-04-queue/research-vulkan-link11-02.md:39` | touches D12.7: compare before folding in |
| ZJD5 | `chain-inbox/2026-12-04-queue/research-vulkan-link11-02.md:40` | touches D5.1: compare before folding in |
| ZJD6 | `chain-inbox/2026-12-04-queue/research-vulkan-link11-02.md:41` | touches D11.20, L19.7: compare before folding in |
| ZKD1 | `chain-inbox/2026-12-04-queue/research-vulkan-link11-03.md:35` | touches D11.24, L12.15: compare before folding in |
| ZLD1 | `chain-inbox/2026-12-04-queue/research-vulkan-link12.md:19` | touches D12.7: compare before folding in |
| ZLD2 | `chain-inbox/2026-12-04-queue/research-vulkan-link12.md:20` | touches D12.54: compare before folding in |
| ZLD5 | `chain-inbox/2026-12-04-queue/research-vulkan-link12.md:23` | touches D12.7, D12.8: compare before folding in |
| ZMD1 | `chain-inbox/2026-12-04-queue/research-vulkan-link13.md:18` | touches D14.21: compare before folding in |
| ZMD2 | `chain-inbox/2026-12-04-queue/research-vulkan-link13.md:19` | touches D13.15: compare before folding in |
| ZND2 | `chain-inbox/2026-12-04-queue/research-vulkan-link14.md:20` | touches D11.19, D15.13: compare before folding in |
| ZND4 | `chain-inbox/2026-12-04-queue/research-vulkan-link14.md:22` | touches D14.6: compare before folding in |
| ZOD1 | `chain-inbox/2026-12-04-queue/research-vulkan-link15.md:21` | touches D12.54: compare before folding in |
| ZOD2 | `chain-inbox/2026-12-04-queue/research-vulkan-link15.md:22` | touches D8.27: compare before folding in |
| ZOD3 | `chain-inbox/2026-12-04-queue/research-vulkan-link15.md:23` | touches D14.20, D14.25: compare before folding in |
| ZPD1 | `chain-inbox/2026-12-04-queue/research-vulkan-link18.md:18` | touches D11.24, D14.11: compare before folding in |
| ZPD2 | `chain-inbox/2026-12-04-queue/research-vulkan-link18.md:19` | touches D11.24: compare before folding in |
| ZGD1 | `chain-inbox/2026-12-04-queue/research-vulkan-link5.md:17` | touches D11.19: compare before folding in |
| ZGD2 | `chain-inbox/2026-12-04-queue/research-vulkan-link5.md:18` | touches D11.19, D11.35: compare before folding in |
| HAD1 | `chain-inbox/2026-12-04-queue-12-fold7-heat-fix-link5/README.md:13` | possible local clock time; touches D5.11: compare before folding in |
| HAD2 | `chain-inbox/2026-12-04-queue-12-fold7-heat-fix-link5/README.md:14` | touches D5.11: compare before folding in |
| HAD5 | `chain-inbox/2026-12-04-queue-12-fold7-heat-fix-link5/README.md:17` | touches D5.11: compare before folding in |
| HAD7 | `chain-inbox/2026-12-04-queue-12-fold7-heat-fix-link5/README.md:19` | touches D5.7: compare before folding in |
| HAD8 | `chain-inbox/2026-12-04-queue-12-fold7-heat-fix-link5/README.md:20` | touches D5.21: compare before folding in |
| HAD12 | `chain-inbox/2026-12-04-queue-12-fold7-heat-fix-link5/README.md:24` | possible local clock time; touches D5.25: compare before folding in |
| JKD1 | `chain-inbox/2026-12-04-queue-labels/expert-link12-01.md:20` | touches L12.10, O12.2: compare before folding in |
| JMD1 | `chain-inbox/2026-12-04-queue-labels/expert-link14-01.md:19` | touches C14.4, D14.32: compare before folding in |
| JMD2 | `chain-inbox/2026-12-04-queue-labels/expert-link14-01.md:20` | touches D12.60, D12.66: compare before folding in |
| JND1 | `chain-inbox/2026-12-04-queue-labels/expert-link4.md:17` | touches D4.23: compare before folding in |
| NVD1 | `chain-inbox/2026-12-04-queue-labels/kit-gamenative-link13.md:17` | touches D8.5: compare before folding in |
| NVD2 | `chain-inbox/2026-12-04-queue-labels/kit-gamenative-link13.md:18` | touches D8.15, D8.19: compare before folding in |
| NVD3 | `chain-inbox/2026-12-04-queue-labels/kit-gamenative-link13.md:19` | touches C8.5, D8.40: compare before folding in |
| NUD1 | `chain-inbox/2026-12-04-queue-labels/kit-gamenative-link8.md:17` | touches D8.1: compare before folding in |
| NUD2 | `chain-inbox/2026-12-04-queue-labels/kit-gamenative-link8.md:18` | touches D1.21, D8.1: compare before folding in |
| NUD3 | `chain-inbox/2026-12-04-queue-labels/kit-gamenative-link8.md:19` | touches D1.21: compare before folding in |
| NXD1 | `chain-inbox/2026-12-04-queue-labels/kit-wine-link13.md:18` | touches D8.25: compare before folding in |
| NXD2 | `chain-inbox/2026-12-04-queue-labels/kit-wine-link13.md:19` | touches B15.1: compare before folding in |
| NXD3 | `chain-inbox/2026-12-04-queue-labels/kit-wine-link13.md:20` | touches D4.23: compare before folding in |
| NYD1 | `chain-inbox/2026-12-04-queue-labels/kit-wine-link15.md:17` | touches S15.12: compare before folding in |
| NYD2 | `chain-inbox/2026-12-04-queue-labels/kit-wine-link15.md:18` | touches D8.27: compare before folding in |
| NYD3 | `chain-inbox/2026-12-04-queue-labels/kit-wine-link15.md:19` | touches D8.41: compare before folding in |
| NYD4 | `chain-inbox/2026-12-04-queue-labels/kit-wine-link15.md:20` | touches D8.27: compare before folding in |
| TFD1 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link10.md:27` | touches D18.29, D5.31: compare before folding in |
| TFD2 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link10.md:28` | touches D5.31, D5.53, O9.8: compare before folding in |
| TFD3 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link10.md:29` | touches D5.31, L10.11: compare before folding in |
| TFD4 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link10.md:30` | touches D5.11: compare before folding in |
| TFD5 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link10.md:31` | touches D11.3, D11.46, D5.20, O10.9: compare before folding in |
| TLD1 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link11.md:17` | touches D18.24, D5.13: compare before folding in |
| TLD2 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link11.md:18` | touches D18.47, D5.13: compare before folding in |
| TLD3 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link11.md:19` | touches D18.46: compare before folding in |
| TLD4 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link11.md:20` | touches D5.13, D5.50: compare before folding in |
| TLD5 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link11.md:21` | touches D11.19, D5.13, O9.5: compare before folding in |
| TLD6 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link11.md:22` | touches D18.47, D5.50, L18.7: compare before folding in |
| TLD7 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link11.md:23` | names lines that no longer stand: B18.8; touches B18.8, D5.27: compare before folding in |
| TJD1 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link17.md:18` | touches D5.35, D5.53: compare before folding in |
| TJD2 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link17.md:19` | touches D5.10, D5.9: compare before folding in |
| TJD4 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link17.md:21` | touches D18.27: compare before folding in |
| TJD5 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link17.md:22` | touches D18.27: compare before folding in |
| TJD6 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link17.md:23` | touches S10.8: compare before folding in |
| TJD7 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link17.md:24` | touches D10.43, L10.7, S10.1, S10.8: compare before folding in |
| TJD8 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link17.md:25` | touches D5.10: compare before folding in |
| TJD10 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link17.md:27` | touches D18.29, D5.31: compare before folding in |
| TJD11 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link17.md:28` | touches D5.31: compare before folding in |
| TJD12 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link17.md:29` | touches D5.47, S5.4: compare before folding in |
| TJD13 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link17.md:30` | touches D4.4, D5.31, D5.37: compare before folding in |
| TJD14 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link17.md:31` | touches C10.1: compare before folding in |
| TKD1 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link18.md:18` | touches D5.11: compare before folding in |
| TKD2 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link18.md:19` | touches S18.12, S6.1: compare before folding in |
| TKD3 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link18.md:20` | touches C5.8, D18.31, D18.32, D18.44, D5.41, O18.2: compare before folding in |
| TKD4 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link18.md:21` | touches D6.10: compare before folding in |
| TKD5 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link18.md:22` | touches D3.21: compare before folding in |
| TKD6 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link18.md:23` | touches D5.29: compare before folding in |
| TKD7 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link18.md:24` | touches D3.11, D5.29, D7.23: compare before folding in |
| TKD8 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link18.md:25` | touches D5.29, O18.2: compare before folding in |
| TKD9 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link18.md:26` | touches D6.33: compare before folding in |
| TKD10 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link18.md:27` | touches D18.46, D18.47, D5.13, D7.2: compare before folding in |
| TKD11 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link18.md:28` | touches D6.33: compare before folding in |
| TKD12 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link18.md:29` | touches D6.33, D6.5, D6.8, D7.2: compare before folding in |
| TKD14 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link18.md:31` | touches D6.33, O9.3: compare before folding in |
| THD1 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link3.md:19` | touches D18.16, D3.19: compare before folding in |
| THD2 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link3.md:20` | touches D5.33: compare before folding in |
| THD3 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link3.md:21` | touches C5.13, D5.42, L5.26: compare before folding in |
| THD4 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link3.md:22` | touches C5.1, D18.23: compare before folding in |
| THD5 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link3.md:23` | touches C5.13, D5.24, D5.36: compare before folding in |
| THD6 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link3.md:24` | touches C5.3, C6.4, D5.25, L11.11: compare before folding in |
| THD7 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link3.md:25` | touches D18.24, D4.2, D5.26: compare before folding in |
| THD8 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link3.md:26` | touches D18.7, D3.18: compare before folding in |
| THD9 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link3.md:27` | touches D12.3, D3.18: compare before folding in |
| THD10 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link3.md:28` | touches D18.23, O9.5: compare before folding in |
| THD11 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link3.md:29` | touches D18.47, D7.4, L18.7, L3.16, M3.5: compare before folding in |
| THD12 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link3.md:30` | touches C5.13, D3.19, D5.49: compare before folding in |
| THD13 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link3.md:31` | touches C5.11, S5.1: compare before folding in |
| THD14 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link3.md:32` | touches D5.46, L5.19, S5.5: compare before folding in |
| THD15 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link3.md:33` | touches C5.13, D5.31, D5.47: compare before folding in |
| THD16 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link3.md:34` | touches D18.23, L3.15: compare before folding in |
| THD17 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link3.md:35` | touches L3.15: compare before folding in |
| THD18 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link3.md:36` | touches D5.8: compare before folding in |
| THD19 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link3.md:37` | touches C10.2, D10.6, D5.37: compare before folding in |
| THD20 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link3.md:38` | touches D5.33, D5.8, D7.4: compare before folding in |
| TAD1 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link5-01.md:36` | touches D5.12, D5.55, O18.4: compare before folding in |
| TAD2 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link5-01.md:37` | touches D5.48, D6.10: compare before folding in |
| TAD3 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link5-01.md:38` | touches D5.11, D5.48: compare before folding in |
| TAD4 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link5-01.md:39` | touches D5.11: compare before folding in |
| TAD5 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link5-01.md:40` | touches D5.11: compare before folding in |
| TAD6 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link5-01.md:41` | touches D5.19, D6.29: compare before folding in |
| TAD7 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link5-01.md:42` | touches D5.24: compare before folding in |
| TAD8 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link5-01.md:43` | touches S5.5: compare before folding in |
| TAD9 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link5-01.md:44` | touches D5.22: compare before folding in |
| TAD12 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link5-01.md:47` | touches D5.44, O18.4: compare before folding in |
| TAD13 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link5-01.md:48` | touches D5.28: compare before folding in |
| TAD14 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link5-01.md:49` | touches D5.12: compare before folding in |
| TAD15 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link5-01.md:50` | touches L7.8: compare before folding in |
| TAD16 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link5-01.md:51` | touches D18.23, D18.30: compare before folding in |
| TAD17 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link5-01.md:52` | touches D5.30, D7.35: compare before folding in |
| TAD18 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link5-01.md:53` | touches D18.12, D5.28: compare before folding in |
| TAD19 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link5-01.md:54` | touches D5.26, D5.27: compare before folding in |
| TAD20 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link5-01.md:55` | touches D5.26, D5.27: compare before folding in |
| TAD21 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link5-01.md:56` | touches D5.27: compare before folding in |
| TAD22 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link5-01.md:57` | names lines that no longer stand: B18.8; touches B18.8, D5.26: compare before folding in |
| TAD23 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link5-01.md:58` | names lines that no longer stand: B18.7; touches B18.7, D5.26, D5.27: compare before folding in |
| TAD24 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link5-01.md:59` | touches D5.27: compare before folding in |
| TAD25 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link5-01.md:60` | touches D18.27, D18.28: compare before folding in |
| TAD26 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link5-01.md:61` | touches D18.30: compare before folding in |
| TAD27 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link5-01.md:62` | touches C5.13, D5.16: compare before folding in |
| TAD28 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link5-01.md:63` | touches D5.37: compare before folding in |
| TAD29 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link5-01.md:64` | touches C5.13, C7.1, D5.30: compare before folding in |
| TBD1 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link5-02.md:36` | touches D5.8: compare before folding in |
| TBD2 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link5-02.md:37` | touches D5.8, S5.1, S5.2: compare before folding in |
| TBD3 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link5-02.md:38` | touches O9.8, S5.2: compare before folding in |
| TBD4 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link5-02.md:39` | touches D5.8: compare before folding in |
| TBD5 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link5-02.md:40` | touches D5.8: compare before folding in |
| TBD6 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link5-02.md:41` | touches D5.8: compare before folding in |
| TBD7 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link5-02.md:42` | touches C7.1, D5.33: compare before folding in |
| TBD9 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link5-02.md:44` | touches D5.9, O9.8, S5.2: compare before folding in |
| TBD10 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link5-02.md:45` | touches D5.9, S5.2: compare before folding in |
| TBD12 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link5-02.md:47` | touches D5.31, D5.35: compare before folding in |
| TBD13 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link5-02.md:48` | touches D5.31, D5.53: compare before folding in |
| TBD14 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link5-02.md:49` | touches D5.31, D5.35, D7.12, O10.9: compare before folding in |
| TBD15 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link5-02.md:50` | touches D5.35, D5.44: compare before folding in |
| TBD16 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link5-02.md:51` | touches D5.43: compare before folding in |
| TBD18 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link5-02.md:53` | touches D5.42: compare before folding in |
| TBD19 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link5-02.md:54` | touches D5.21, D6.33: compare before folding in |
| TBD20 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link5-02.md:55` | touches D5.34, S5.2: compare before folding in |
| TBD22 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link5-02.md:57` | touches C5.12, D5.11, L5.12: compare before folding in |
| TBD23 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link5-02.md:58` | touches D5.30, O9.8: compare before folding in |
| TBD24 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link5-02.md:59` | touches D18.14, D5.52, D6.33: compare before folding in |
| TBD25 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link5-02.md:60` | touches O9.2, S18.14: compare before folding in |
| TBD26 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link5-02.md:61` | touches D5.30, L5.21: compare before folding in |
| TBD27 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link5-02.md:62` | touches D5.22, O18.2: compare before folding in |
| TBD28 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link5-02.md:63` | touches D5.11: compare before folding in |
| TBD29 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link5-02.md:64` | touches D5.46, S5.5: compare before folding in |
| TBD30 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link5-02.md:65` | touches D5.14: compare before folding in |
| TBD31 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link5-02.md:66` | touches D5.31, D5.35, O10.9: compare before folding in |
| TCD1 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link5-03.md:36` | touches D5.32: compare before folding in |
| TCD2 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link5-03.md:37` | touches D5.32: compare before folding in |
| TCD3 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link5-03.md:38` | touches D5.35, D5.44: compare before folding in |
| TCD4 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link5-03.md:39` | touches C5.13, D5.42, D5.48, L5.26: compare before folding in |
| TCD5 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link5-03.md:40` | touches D18.44, S18.12: compare before folding in |
| TCD6 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link5-03.md:41` | touches D18.20, D5.28: compare before folding in |
| TCD7 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link5-03.md:42` | touches D5.24: compare before folding in |
| TCD9 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link5-03.md:44` | touches B18.6, C6.4: compare before folding in |
| TCD10 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link5-03.md:45` | touches C7.1, D3.14, D7.33: compare before folding in |
| TCD11 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link5-03.md:46` | names lines that no longer stand: B18.7; touches B18.7: compare before folding in |
| TCD12 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link5-03.md:47` | touches D5.25, D7.33, L5.13: compare before folding in |
| TCD13 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link5-03.md:48` | touches B5.1, S18.12: compare before folding in |
| TCD14 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link5-03.md:49` | touches B5.1, L5.11: compare before folding in |
| TCD15 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link5-03.md:50` | names lines that no longer stand: B18.7; touches B18.6, B18.7, D6.23, L5.13: compare before folding in |
| TCD16 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link5-03.md:51` | names lines that no longer stand: B18.7; touches B18.7, D18.22, D18.43, D6.22: compare before folding in |
| TCD17 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link5-03.md:52` | touches D5.18: compare before folding in |
| TCD18 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link5-03.md:53` | touches D4.31, D6.29, S4.1: compare before folding in |
| TCD19 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link5-03.md:54` | names lines that no longer stand: B18.8; touches B18.8, C18.6, D18.35, D18.45: compare before folding in |
| TCD20 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link5-03.md:55` | touches B5.1, S18.12: compare before folding in |
| TDD1 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link5-04.md:36` | touches D7.33: compare before folding in |
| TDD2 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link5-04.md:37` | touches B18.6, D6.23: compare before folding in |
| TDD3 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link5-04.md:38` | touches D5.11: compare before folding in |
| TDD4 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link5-04.md:39` | touches D4.2, D5.25: compare before folding in |
| TDD5 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link5-04.md:40` | touches D18.42, D7.33, S18.3: compare before folding in |
| TDD6 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link5-04.md:41` | touches C7.1, D7.33: compare before folding in |
| TDD7 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link5-04.md:42` | touches D5.31: compare before folding in |
| TDD8 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link5-04.md:43` | touches B18.6, D6.23: compare before folding in |
| TDD9 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link5-04.md:44` | touches D5.27: compare before folding in |
| TDD10 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link5-04.md:45` | touches D10.27, D18.27: compare before folding in |
| TDD11 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link5-04.md:46` | touches D5.30, D7.35: compare before folding in |
| TDD12 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link5-04.md:47` | touches D1.11, D5.8: compare before folding in |
| TDD13 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link5-04.md:48` | touches S5.1: compare before folding in |
| TDD14 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link5-04.md:49` | touches D5.15, D5.46, S5.5: compare before folding in |
| TDD15 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link5-04.md:50` | touches D18.27, D18.28: compare before folding in |
| TDD16 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link5-04.md:51` | touches O9.8, S5.2: compare before folding in |
| TDD17 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link5-04.md:52` | touches C10.1, D10.1: compare before folding in |
| TDD18 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link5-04.md:53` | touches D10.6, D5.37: compare before folding in |
| TDD19 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link5-04.md:54` | touches D18.23, D18.30: compare before folding in |
| TDD20 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link5-04.md:55` | touches D10.8, D18.30: compare before folding in |
| TDD21 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link5-04.md:56` | touches D10.36, D5.51: compare before folding in |
| TDD22 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link5-04.md:57` | touches D18.27: compare before folding in |
| TDD23 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link5-04.md:58` | touches D18.27, D18.28, S18.11: compare before folding in |
| TDD24 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link5-04.md:59` | touches D5.10, D5.9: compare before folding in |
| TED1 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link5-05.md:33` | touches D5.35, D5.53: compare before folding in |
| TED2 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link5-05.md:34` | touches D5.35: compare before folding in |
| TED3 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link5-05.md:35` | touches D18.29, D5.53, O11.4: compare before folding in |
| TED4 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link5-05.md:36` | touches D5.35, L5.18, O10.9: compare before folding in |
| TED5 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link5-05.md:37` | touches D5.31, D5.53: compare before folding in |
| TED6 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link5-05.md:38` | touches D5.31, O9.8: compare before folding in |
| TED7 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link5-05.md:39` | touches D5.8: compare before folding in |
| TED8 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link5-05.md:40` | touches D10.24, D5.31, S5.2: compare before folding in |
| TED9 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link5-05.md:41` | touches S5.2: compare before folding in |
| TED10 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link5-05.md:42` | touches D5.53: compare before folding in |
| TED11 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link5-05.md:43` | touches S5.1: compare before folding in |
| TED12 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link5-05.md:44` | touches S5.1: compare before folding in |
| TED13 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link5-05.md:45` | touches S5.1: compare before folding in |
| TED14 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link5-05.md:46` | touches D7.1: compare before folding in |
| TED15 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link5-05.md:47` | touches D11.10, D5.49: compare before folding in |
| TED16 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link5-05.md:48` | touches D16.33, D4.13: compare before folding in |
| TED17 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link5-05.md:49` | touches D18.24, D5.13: compare before folding in |
| TED18 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link5-05.md:50` | touches D5.25: compare before folding in |
| TED19 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link5-05.md:51` | touches S5.1: compare before folding in |
| TGD1 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link7.md:23` | touches D18.17, D5.21: compare before folding in |
| TGD2 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link7.md:24` | touches D18.23, D18.24, D5.13: compare before folding in |
| TGD3 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link7.md:25` | touches D5.28: compare before folding in |
| TGD4 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link7.md:26` | touches L7.8: compare before folding in |
| TGD6 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link7.md:28` | touches D6.32: compare before folding in |
| TGD7 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link7.md:29` | touches D5.10: compare before folding in |
| TGD8 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link7.md:30` | touches D5.10, L5.4: compare before folding in |
| TGD9 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link7.md:31` | touches C5.2, O9.5: compare before folding in |
| TGD10 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link7.md:32` | touches D5.33, D5.38, D7.20: compare before folding in |
| TGD11 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link7.md:33` | names lines that no longer stand: B18.7; touches B18.7, D18.23, D5.27: compare before folding in |
| TGD12 | `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link7.md:34` | names lines that no longer stand: B18.7; touches B18.7, D18.47, D5.27: compare before folding in |
| JQD2 | `chain-inbox/2026-12-04-queue-labels/research-13-banana-native-link10.md:22` | touches D10.4: compare before folding in |
| JQD3 | `chain-inbox/2026-12-04-queue-labels/research-13-banana-native-link10.md:23` | touches D10.40: compare before folding in |
| JQD4 | `chain-inbox/2026-12-04-queue-labels/research-13-banana-native-link10.md:24` | touches D18.11, D4.37: compare before folding in |
| JQD6 | `chain-inbox/2026-12-04-queue-labels/research-13-banana-native-link10.md:26` | touches D18.7: compare before folding in |
| JVD1 | `chain-inbox/2026-12-04-queue-labels/research-13-banana-native-link13.md:17` | touches D4.34: compare before folding in |
| JVD2 | `chain-inbox/2026-12-04-queue-labels/research-13-banana-native-link13.md:18` | touches D16.1: compare before folding in |
| JVD3 | `chain-inbox/2026-12-04-queue-labels/research-13-banana-native-link13.md:19` | touches D4.34: compare before folding in |
| JTD1 | `chain-inbox/2026-12-04-queue-labels/research-13-banana-native-link16.md:18` | touches D1.6: compare before folding in |
| JRD1 | `chain-inbox/2026-12-04-queue-labels/research-13-banana-native-link18-01.md:19` | touches D18.1: compare before folding in |
| JRD2 | `chain-inbox/2026-12-04-queue-labels/research-13-banana-native-link18-01.md:20` | touches D4.24: compare before folding in |
| JRD4 | `chain-inbox/2026-12-04-queue-labels/research-13-banana-native-link18-01.md:22` | touches D18.3, D4.32: compare before folding in |
| JRD5 | `chain-inbox/2026-12-04-queue-labels/research-13-banana-native-link18-01.md:23` | touches B18.11, O18.6: compare before folding in |
| JRD6 | `chain-inbox/2026-12-04-queue-labels/research-13-banana-native-link18-01.md:24` | touches D18.2: compare before folding in |
| JRD7 | `chain-inbox/2026-12-04-queue-labels/research-13-banana-native-link18-01.md:25` | touches D18.10: compare before folding in |
| JWD1 | `chain-inbox/2026-12-04-queue-labels/research-13-banana-native-link19.md:17` | touches D1.16, D19.26: compare before folding in |
| JWD2 | `chain-inbox/2026-12-04-queue-labels/research-13-banana-native-link19.md:18` | touches D1.18: compare before folding in |
| NND1 | `chain-inbox/2026-12-04-queue-labels/research-13-fold7-firmware-and-android-link10-01.md:24` | touches D10.9, D16.29: compare before folding in |
| NND2 | `chain-inbox/2026-12-04-queue-labels/research-13-fold7-firmware-and-android-link10-01.md:25` | touches O10.1: compare before folding in |
| NND3 | `chain-inbox/2026-12-04-queue-labels/research-13-fold7-firmware-and-android-link10-01.md:26` | touches D11.14, D11.16, D19.4: compare before folding in |
| NND4 | `chain-inbox/2026-12-04-queue-labels/research-13-fold7-firmware-and-android-link10-01.md:27` | touches D10.4: compare before folding in |
| NND5 | `chain-inbox/2026-12-04-queue-labels/research-13-fold7-firmware-and-android-link10-01.md:28` | touches D10.4, D11.15: compare before folding in |
| NND6 | `chain-inbox/2026-12-04-queue-labels/research-13-fold7-firmware-and-android-link10-01.md:29` | touches D10.40, L10.21: compare before folding in |
| NND8 | `chain-inbox/2026-12-04-queue-labels/research-13-fold7-firmware-and-android-link10-01.md:31` | touches D4.13: compare before folding in |
| NND10 | `chain-inbox/2026-12-04-queue-labels/research-13-fold7-firmware-and-android-link10-01.md:33` | touches O10.1: compare before folding in |
| NND11 | `chain-inbox/2026-12-04-queue-labels/research-13-fold7-firmware-and-android-link10-01.md:34` | touches D10.6: compare before folding in |
| NND12 | `chain-inbox/2026-12-04-queue-labels/research-13-fold7-firmware-and-android-link10-01.md:35` | touches D10.43, O10.1: compare before folding in |
| NND13 | `chain-inbox/2026-12-04-queue-labels/research-13-fold7-firmware-and-android-link10-01.md:36` | touches D10.19: compare before folding in |
| NND14 | `chain-inbox/2026-12-04-queue-labels/research-13-fold7-firmware-and-android-link10-01.md:37` | touches D10.39, O10.5: compare before folding in |
| NND15 | `chain-inbox/2026-12-04-queue-labels/research-13-fold7-firmware-and-android-link10-01.md:38` | touches D19.47, D19.48: compare before folding in |
| NND17 | `chain-inbox/2026-12-04-queue-labels/research-13-fold7-firmware-and-android-link10-01.md:40` | touches D11.33, D12.49: compare before folding in |
| JCD1 | `chain-inbox/2026-12-04-queue-labels/research-13-measurement-gaps-link11-01.md:25` | touches D10.30: compare before folding in |
| JCD2 | `chain-inbox/2026-12-04-queue-labels/research-13-measurement-gaps-link11-01.md:26` | touches D10.30: compare before folding in |
| JCD3 | `chain-inbox/2026-12-04-queue-labels/research-13-measurement-gaps-link11-01.md:27` | touches O11.2: compare before folding in |
| JCD4 | `chain-inbox/2026-12-04-queue-labels/research-13-measurement-gaps-link11-01.md:28` | touches D11.12: compare before folding in |
| JCD5 | `chain-inbox/2026-12-04-queue-labels/research-13-measurement-gaps-link11-01.md:29` | touches B11.1, D11.11: compare before folding in |
| JCD6 | `chain-inbox/2026-12-04-queue-labels/research-13-measurement-gaps-link11-01.md:30` | touches D11.10: compare before folding in |
| JCD7 | `chain-inbox/2026-12-04-queue-labels/research-13-measurement-gaps-link11-01.md:31` | touches D5.19: compare before folding in |
| JCD9 | `chain-inbox/2026-12-04-queue-labels/research-13-measurement-gaps-link11-01.md:33` | touches O11.2: compare before folding in |
| JCD10 | `chain-inbox/2026-12-04-queue-labels/research-13-measurement-gaps-link11-01.md:34` | touches D11.10: compare before folding in |
| JCD11 | `chain-inbox/2026-12-04-queue-labels/research-13-measurement-gaps-link11-01.md:35` | touches D10.32: compare before folding in |
| JCD13 | `chain-inbox/2026-12-04-queue-labels/research-13-measurement-gaps-link11-01.md:37` | touches B10.4: compare before folding in |
| JCD15 | `chain-inbox/2026-12-04-queue-labels/research-13-measurement-gaps-link11-01.md:39` | touches D7.37: compare before folding in |
| JCD16 | `chain-inbox/2026-12-04-queue-labels/research-13-measurement-gaps-link11-01.md:40` | touches B10.4: compare before folding in |
| JCD17 | `chain-inbox/2026-12-04-queue-labels/research-13-measurement-gaps-link11-01.md:41` | touches B10.4, D10.32: compare before folding in |
| JCD18 | `chain-inbox/2026-12-04-queue-labels/research-13-measurement-gaps-link11-01.md:42` | touches B10.4: compare before folding in |
| JCD19 | `chain-inbox/2026-12-04-queue-labels/research-13-measurement-gaps-link11-01.md:43` | touches D10.32: compare before folding in |
| JCD20 | `chain-inbox/2026-12-04-queue-labels/research-13-measurement-gaps-link11-01.md:44` | touches D10.33: compare before folding in |
| JCD23 | `chain-inbox/2026-12-04-queue-labels/research-13-measurement-gaps-link11-01.md:47` | touches B10.4: compare before folding in |
| JCD25 | `chain-inbox/2026-12-04-queue-labels/research-13-measurement-gaps-link11-01.md:49` | touches D10.33: compare before folding in |
| JFD1 | `chain-inbox/2026-12-04-queue-labels/research-13-measurement-gaps-link13.md:17` | touches C7.3: compare before folding in |
| JFD3 | `chain-inbox/2026-12-04-queue-labels/research-13-measurement-gaps-link13.md:19` | touches S13.3: compare before folding in |
| JFD4 | `chain-inbox/2026-12-04-queue-labels/research-13-measurement-gaps-link13.md:20` | touches C7.3, D1.9, D7.7: compare before folding in |
| KZD1 | `chain-inbox/2026-12-04-queue-labels/research-13-measurement-gaps-link5-01.md:29` | touches D10.28: compare before folding in |
| KZD2 | `chain-inbox/2026-12-04-queue-labels/research-13-measurement-gaps-link5-01.md:30` | touches D5.18, D5.6: compare before folding in |
| KZD3 | `chain-inbox/2026-12-04-queue-labels/research-13-measurement-gaps-link5-01.md:31` | touches O9.8: compare before folding in |
| KZD11 | `chain-inbox/2026-12-04-queue-labels/research-13-measurement-gaps-link5-01.md:39` | touches D5.38: compare before folding in |
| KZD12 | `chain-inbox/2026-12-04-queue-labels/research-13-measurement-gaps-link5-01.md:40` | touches O9.1: compare before folding in |
| KZD14 | `chain-inbox/2026-12-04-queue-labels/research-13-measurement-gaps-link5-01.md:42` | touches D10.34: compare before folding in |
| KZD15 | `chain-inbox/2026-12-04-queue-labels/research-13-measurement-gaps-link5-01.md:43` | touches D10.51, O7.1: compare before folding in |
| KZD17 | `chain-inbox/2026-12-04-queue-labels/research-13-measurement-gaps-link5-01.md:45` | touches D10.28: compare before folding in |
| KZD19 | `chain-inbox/2026-12-04-queue-labels/research-13-measurement-gaps-link5-01.md:47` | touches D5.31: compare before folding in |
| KZD20 | `chain-inbox/2026-12-04-queue-labels/research-13-measurement-gaps-link5-01.md:48` | touches O9.1: compare before folding in |
| KZD26 | `chain-inbox/2026-12-04-queue-labels/research-13-measurement-gaps-link5-01.md:54` | touches D1.9: compare before folding in |
| KZD27 | `chain-inbox/2026-12-04-queue-labels/research-13-measurement-gaps-link5-01.md:55` | touches D7.5, S13.3: compare before folding in |
| KZD28 | `chain-inbox/2026-12-04-queue-labels/research-13-measurement-gaps-link5-01.md:56` | touches D5.52: compare before folding in |
| KZD29 | `chain-inbox/2026-12-04-queue-labels/research-13-measurement-gaps-link5-01.md:57` | touches D7.5, O7.1: compare before folding in |
| KZD30 | `chain-inbox/2026-12-04-queue-labels/research-13-measurement-gaps-link5-01.md:58` | touches D10.51, D5.42, D5.9: compare before folding in |
| KZD31 | `chain-inbox/2026-12-04-queue-labels/research-13-measurement-gaps-link5-01.md:59` | touches O7.1: compare before folding in |
| KZD35 | `chain-inbox/2026-12-04-queue-labels/research-13-measurement-gaps-link5-01.md:63` | touches D5.52: compare before folding in |
| KZD36 | `chain-inbox/2026-12-04-queue-labels/research-13-measurement-gaps-link5-01.md:64` | touches D5.42: compare before folding in |
| KZD37 | `chain-inbox/2026-12-04-queue-labels/research-13-measurement-gaps-link5-01.md:65` | touches D5.18, D5.7: compare before folding in |
| KZD38 | `chain-inbox/2026-12-04-queue-labels/research-13-measurement-gaps-link5-01.md:66` | touches O9.1: compare before folding in |
| KZD40 | `chain-inbox/2026-12-04-queue-labels/research-13-measurement-gaps-link5-01.md:68` | touches D7.37: compare before folding in |
| KZD42 | `chain-inbox/2026-12-04-queue-labels/research-13-measurement-gaps-link5-01.md:70` | touches D5.52: compare before folding in |
| KZD43 | `chain-inbox/2026-12-04-queue-labels/research-13-measurement-gaps-link5-01.md:71` | touches D7.14, D7.15: compare before folding in |
| KZD44 | `chain-inbox/2026-12-04-queue-labels/research-13-measurement-gaps-link5-01.md:72` | touches D1.11: compare before folding in |
| KZD45 | `chain-inbox/2026-12-04-queue-labels/research-13-measurement-gaps-link5-01.md:73` | touches D5.5: compare before folding in |
| KZD46 | `chain-inbox/2026-12-04-queue-labels/research-13-measurement-gaps-link5-01.md:74` | touches L5.14: compare before folding in |
| KZD47 | `chain-inbox/2026-12-04-queue-labels/research-13-measurement-gaps-link5-01.md:75` | touches D5.21: compare before folding in |
| KZD50 | `chain-inbox/2026-12-04-queue-labels/research-13-measurement-gaps-link5-01.md:78` | touches D7.30: compare before folding in |
| KZD51 | `chain-inbox/2026-12-04-queue-labels/research-13-measurement-gaps-link5-01.md:79` | touches D7.30: compare before folding in |
| KZD52 | `chain-inbox/2026-12-04-queue-labels/research-13-measurement-gaps-link5-01.md:80` | touches L7.28: compare before folding in |
| KZD53 | `chain-inbox/2026-12-04-queue-labels/research-13-measurement-gaps-link5-01.md:81` | touches D7.15: compare before folding in |
| KZD54 | `chain-inbox/2026-12-04-queue-labels/research-13-measurement-gaps-link5-01.md:82` | touches D7.15: compare before folding in |
| KZD56 | `chain-inbox/2026-12-04-queue-labels/research-13-measurement-gaps-link5-01.md:84` | touches D5.44: compare before folding in |
| KZD58 | `chain-inbox/2026-12-04-queue-labels/research-13-measurement-gaps-link5-01.md:86` | touches D7.30: compare before folding in |
| KZD59 | `chain-inbox/2026-12-04-queue-labels/research-13-measurement-gaps-link5-01.md:87` | touches O9.8: compare before folding in |
| KZD60 | `chain-inbox/2026-12-04-queue-labels/research-13-measurement-gaps-link5-01.md:88` | touches D5.7: compare before folding in |
| KZD62 | `chain-inbox/2026-12-04-queue-labels/research-13-measurement-gaps-link5-01.md:90` | touches D5.18, D5.38: compare before folding in |
| JAD1 | `chain-inbox/2026-12-04-queue-labels/research-13-measurement-gaps-link5-02.md:28` | touches D5.21, D5.52: compare before folding in |
| JAD2 | `chain-inbox/2026-12-04-queue-labels/research-13-measurement-gaps-link5-02.md:29` | touches D5.5: compare before folding in |
| JAD3 | `chain-inbox/2026-12-04-queue-labels/research-13-measurement-gaps-link5-02.md:30` | touches D5.5, D5.7: compare before folding in |
| JAD4 | `chain-inbox/2026-12-04-queue-labels/research-13-measurement-gaps-link5-02.md:31` | touches D5.18, D5.7: compare before folding in |
| JAD5 | `chain-inbox/2026-12-04-queue-labels/research-13-measurement-gaps-link5-02.md:32` | touches D5.34: compare before folding in |
| JAD6 | `chain-inbox/2026-12-04-queue-labels/research-13-measurement-gaps-link5-02.md:33` | touches B10.4, D10.32: compare before folding in |
| JAD7 | `chain-inbox/2026-12-04-queue-labels/research-13-measurement-gaps-link5-02.md:34` | touches D10.32, O11.3: compare before folding in |
| JAD8 | `chain-inbox/2026-12-04-queue-labels/research-13-measurement-gaps-link5-02.md:35` | touches D10.28: compare before folding in |
| JAD12 | `chain-inbox/2026-12-04-queue-labels/research-13-measurement-gaps-link5-02.md:39` | touches D10.28: compare before folding in |
| JAD13 | `chain-inbox/2026-12-04-queue-labels/research-13-measurement-gaps-link5-02.md:40` | touches D5.36: compare before folding in |
| JAD14 | `chain-inbox/2026-12-04-queue-labels/research-13-measurement-gaps-link5-02.md:41` | touches D7.5: compare before folding in |
| JAD15 | `chain-inbox/2026-12-04-queue-labels/research-13-measurement-gaps-link5-02.md:42` | touches D10.18: compare before folding in |
| JAD16 | `chain-inbox/2026-12-04-queue-labels/research-13-measurement-gaps-link5-02.md:43` | touches D10.9: compare before folding in |
| JAD20 | `chain-inbox/2026-12-04-queue-labels/research-13-measurement-gaps-link5-02.md:47` | touches D7.14: compare before folding in |
| JAD21 | `chain-inbox/2026-12-04-queue-labels/research-13-measurement-gaps-link5-02.md:48` | touches D7.15: compare before folding in |
| JAD22 | `chain-inbox/2026-12-04-queue-labels/research-13-measurement-gaps-link5-02.md:49` | touches L7.19: compare before folding in |
| JAD23 | `chain-inbox/2026-12-04-queue-labels/research-13-measurement-gaps-link5-02.md:50` | touches D7.36: compare before folding in |
| JAD24 | `chain-inbox/2026-12-04-queue-labels/research-13-measurement-gaps-link5-02.md:51` | touches D7.36: compare before folding in |
| JAD26 | `chain-inbox/2026-12-04-queue-labels/research-13-measurement-gaps-link5-02.md:53` | touches L11.3: compare before folding in |
| JAD27 | `chain-inbox/2026-12-04-queue-labels/research-13-measurement-gaps-link5-02.md:54` | touches L11.3: compare before folding in |
| JAD28 | `chain-inbox/2026-12-04-queue-labels/research-13-measurement-gaps-link5-02.md:55` | touches D5.6: compare before folding in |
| JED2 | `chain-inbox/2026-12-04-queue-labels/research-13-measurement-gaps-link7-01.md:19` | touches C7.1: compare before folding in |
| JED4 | `chain-inbox/2026-12-04-queue-labels/research-13-measurement-gaps-link7-01.md:21` | touches C7.3, D7.5: compare before folding in |
| JBD2 | `chain-inbox/2026-12-04-queue-labels/research-13-measurement-gaps-link9-01.md:29` | touches D5.42: compare before folding in |
| JBD3 | `chain-inbox/2026-12-04-queue-labels/research-13-measurement-gaps-link9-01.md:30` | touches D7.15: compare before folding in |
| JBD4 | `chain-inbox/2026-12-04-queue-labels/research-13-measurement-gaps-link9-01.md:31` | touches D7.30: compare before folding in |
| JBD5 | `chain-inbox/2026-12-04-queue-labels/research-13-measurement-gaps-link9-01.md:32` | touches L7.19: compare before folding in |
| JBD6 | `chain-inbox/2026-12-04-queue-labels/research-13-measurement-gaps-link9-01.md:33` | touches D5.5: compare before folding in |
| JBD7 | `chain-inbox/2026-12-04-queue-labels/research-13-measurement-gaps-link9-01.md:34` | touches B10.4, O11.3: compare before folding in |
| JBD8 | `chain-inbox/2026-12-04-queue-labels/research-13-measurement-gaps-link9-01.md:35` | touches D10.32: compare before folding in |
| JBD9 | `chain-inbox/2026-12-04-queue-labels/research-13-measurement-gaps-link9-01.md:36` | touches D10.32: compare before folding in |
| NQD1 | `chain-inbox/2026-12-04-queue-labels/research-13-wine-proton-link10-01.md:17` | touches D7.29: compare before folding in |
| NQD2 | `chain-inbox/2026-12-04-queue-labels/research-13-wine-proton-link10-01.md:18` | names lines that no longer stand: B10.8; touches B10.8, D10.44: compare before folding in |
| NPD1 | `chain-inbox/2026-12-04-queue-labels/research-13-wine-proton-link13-01.md:20` | touches D13.5, D16.17: compare before folding in |
| NPD2 | `chain-inbox/2026-12-04-queue-labels/research-13-wine-proton-link13-01.md:21` | touches D17.2: compare before folding in |
| NPD3 | `chain-inbox/2026-12-04-queue-labels/research-13-wine-proton-link13-01.md:22` | touches D11.33: compare before folding in |
| LCD1 | `chain-inbox/2026-12-04-queue-labels/research-14-gemini-measurement-gaps-raw.md:35` | touches D10.32: compare before folding in |
| LCD2 | `chain-inbox/2026-12-04-queue-labels/research-14-gemini-measurement-gaps-raw.md:36` | touches D4.27: compare before folding in |
| LAD1 | `chain-inbox/2026-12-04-queue-labels/research-14-gemini-measurement-gaps-ready.md:36` | touches D18.2: compare before folding in |
| LAD2 | `chain-inbox/2026-12-04-queue-labels/research-14-gemini-measurement-gaps-ready.md:37` | touches D18.2: compare before folding in |
| LAD3 | `chain-inbox/2026-12-04-queue-labels/research-14-gemini-measurement-gaps-ready.md:38` | touches D18.39, D18.49: compare before folding in |
| LAD4 | `chain-inbox/2026-12-04-queue-labels/research-14-gemini-measurement-gaps-ready.md:39` | touches C7.6: compare before folding in |
| LAD5 | `chain-inbox/2026-12-04-queue-labels/research-14-gemini-measurement-gaps-ready.md:40` | touches D7.15, D7.30: compare before folding in |
| ULD1 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link10-01.md:36` | touches D15.26, O15.3: compare before folding in |
| ULD2 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link10-01.md:37` | touches D15.26, O15.3: compare before folding in |
| ULD3 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link10-01.md:38` | touches D12.68, O12.11: compare before folding in |
| ULD4 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link10-01.md:39` | touches D10.40: compare before folding in |
| ULD5 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link10-01.md:40` | touches D10.40: compare before folding in |
| ULD6 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link10-01.md:41` | touches D10.40: compare before folding in |
| ULD7 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link10-01.md:42` | touches D11.40: compare before folding in |
| ULD8 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link10-01.md:43` | touches D11.45: compare before folding in |
| ULD11 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link10-01.md:46` | touches D5.9: compare before folding in |
| ULD12 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link10-01.md:47` | touches D11.3: compare before folding in |
| ULD13 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link10-01.md:48` | touches C10.9, D11.29: compare before folding in |
| ULD14 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link10-01.md:49` | touches S11.4: compare before folding in |
| ULD15 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link10-01.md:50` | touches D11.44, S11.3: compare before folding in |
| ULD16 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link10-01.md:51` | touches D18.30: compare before folding in |
| ULD17 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link10-01.md:52` | touches D18.30: compare before folding in |
| ULD18 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link10-01.md:53` | touches D18.28: compare before folding in |
| ULD19 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link10-01.md:54` | touches L19.7: compare before folding in |
| ULD20 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link10-01.md:55` | touches D5.45: compare before folding in |
| ULD21 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link10-01.md:56` | touches D10.36: compare before folding in |
| ULD22 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link10-01.md:57` | touches D18.27, O10.6: compare before folding in |
| ULD23 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link10-01.md:58` | touches D18.29, L19.16: compare before folding in |
| UMD1 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link10-02.md:25` | touches D11.44, S11.3: compare before folding in |
| UMD2 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link10-02.md:26` | touches D11.36, D11.9: compare before folding in |
| UMD3 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link10-02.md:27` | touches D11.35: compare before folding in |
| UMD4 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link10-02.md:28` | touches D11.36: compare before folding in |
| UMD5 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link10-02.md:29` | touches D11.29: compare before folding in |
| UMD6 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link10-02.md:30` | touches D11.31, D12.47: compare before folding in |
| UED1 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link11-01.md:34` | touches D19.15: compare before folding in |
| UED2 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link11-01.md:35` | touches D19.6: compare before folding in |
| UED3 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link11-01.md:36` | touches C3.1: compare before folding in |
| UED5 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link11-01.md:38` | touches D12.47: compare before folding in |
| UED6 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link11-01.md:39` | touches D12.36, S12.8: compare before folding in |
| UED7 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link11-01.md:40` | touches D11.29, D14.28: compare before folding in |
| UED8 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link11-01.md:41` | touches C12.7, D12.36: compare before folding in |
| UED9 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link11-01.md:42` | touches D17.6: compare before folding in |
| UED10 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link11-01.md:43` | touches C12.7: compare before folding in |
| UED12 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link11-01.md:45` | touches D11.45: compare before folding in |
| UED13 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link11-01.md:46` | touches D5.8: compare before folding in |
| UED14 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link11-01.md:47` | touches D11.43: compare before folding in |
| UED15 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link11-01.md:48` | touches D11.43: compare before folding in |
| UED16 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link11-01.md:49` | touches D12.62: compare before folding in |
| UED17 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link11-01.md:50` | touches C12.3: compare before folding in |
| UED18 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link11-01.md:51` | touches D11.35: compare before folding in |
| UED19 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link11-01.md:52` | touches D11.35: compare before folding in |
| UED20 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link11-01.md:53` | touches D11.35: compare before folding in |
| UED22 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link11-01.md:55` | touches D11.15: compare before folding in |
| UED23 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link11-01.md:56` | touches C10.1: compare before folding in |
| UED24 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link11-01.md:57` | touches D10.40: compare before folding in |
| UED25 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link11-01.md:58` | touches L10.5: compare before folding in |
| UED26 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link11-01.md:59` | touches L10.5: compare before folding in |
| UED27 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link11-01.md:60` | touches L10.5: compare before folding in |
| UED28 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link11-01.md:61` | touches C12.11, D12.13: compare before folding in |
| UED29 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link11-01.md:62` | touches D12.10: compare before folding in |
| UED32 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link11-01.md:65` | touches D15.26: compare before folding in |
| UED33 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link11-01.md:66` | touches D1.14, L12.14: compare before folding in |
| UED34 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link11-01.md:67` | touches D8.48: compare before folding in |
| UED35 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link11-01.md:68` | touches D12.47, O12.10: compare before folding in |
| UED36 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link11-01.md:69` | touches D12.31, D12.52: compare before folding in |
| UED37 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link11-01.md:70` | touches D11.24, D12.63: compare before folding in |
| UED38 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link11-01.md:71` | touches D12.55, D14.10: compare before folding in |
| UED39 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link11-01.md:72` | touches D11.26: compare before folding in |
| UFD1 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link11-02.md:34` | touches D11.40, D11.45: compare before folding in |
| UFD2 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link11-02.md:35` | touches D11.40: compare before folding in |
| UFD3 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link11-02.md:36` | touches D11.9: compare before folding in |
| UFD4 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link11-02.md:37` | touches D11.48: compare before folding in |
| UFD5 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link11-02.md:38` | touches D11.6, D11.9: compare before folding in |
| UFD6 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link11-02.md:39` | touches D11.10, D11.6: compare before folding in |
| UFD7 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link11-02.md:40` | touches D11.49: compare before folding in |
| UFD8 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link11-02.md:41` | touches D11.49: compare before folding in |
| UFD9 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link11-02.md:42` | touches D11.11, O11.2: compare before folding in |
| UFD10 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link11-02.md:43` | touches D10.30: compare before folding in |
| UFD11 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link11-02.md:44` | touches D16.1: compare before folding in |
| UFD12 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link11-02.md:45` | touches D12.47: compare before folding in |
| UFD13 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link11-02.md:46` | touches B11.3, C11.1: compare before folding in |
| UFD15 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link11-02.md:48` | touches D10.34: compare before folding in |
| UGD1 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link11-03.md:34` | touches D11.45: compare before folding in |
| UGD2 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link11-03.md:35` | touches D11.45, D5.8: compare before folding in |
| UGD4 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link11-03.md:37` | touches D5.9: compare before folding in |
| UGD5 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link11-03.md:38` | touches D11.41: compare before folding in |
| UGD6 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link11-03.md:39` | touches D11.48, D11.9: compare before folding in |
| UGD7 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link11-03.md:40` | touches D11.6, D11.9: compare before folding in |
| UGD8 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link11-03.md:41` | touches D11.6: compare before folding in |
| UGD9 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link11-03.md:42` | touches D11.6, D5.3: compare before folding in |
| UGD10 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link11-03.md:43` | touches D11.36, D11.46: compare before folding in |
| UGD11 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link11-03.md:44` | touches D11.49: compare before folding in |
| UGD12 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link11-03.md:45` | touches D11.10: compare before folding in |
| UGD13 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link11-03.md:46` | touches D11.3, D11.6: compare before folding in |
| UGD15 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link11-03.md:48` | touches D10.34: compare before folding in |
| UGD16 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link11-03.md:49` | touches D11.42, O11.3: compare before folding in |
| UGD17 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link11-03.md:50` | touches D10.32: compare before folding in |
| UGD18 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link11-03.md:51` | touches D4.1: compare before folding in |
| UGD19 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link11-03.md:52` | touches D10.30, D10.34: compare before folding in |
| UGD20 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link11-03.md:53` | touches D10.34: compare before folding in |
| UGD21 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link11-03.md:54` | touches D11.40: compare before folding in |
| UGD22 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link11-03.md:55` | touches D11.40: compare before folding in |
| UGD23 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link11-03.md:56` | touches D11.40: compare before folding in |
| UGD24 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link11-03.md:57` | touches D10.32: compare before folding in |
| UGD25 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link11-03.md:58` | touches D11.44, L11.24: compare before folding in |
| UGD26 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link11-03.md:59` | touches S11.4: compare before folding in |
| UGD28 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link11-03.md:61` | touches S11.4: compare before folding in |
| UGD29 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link11-03.md:62` | touches D11.44: compare before folding in |
| UGD30 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link11-03.md:63` | touches D11.44: compare before folding in |
| UGD33 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link11-03.md:66` | touches D11.13: compare before folding in |
| UGD35 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link11-03.md:68` | touches D11.20, L19.7: compare before folding in |
| UGD36 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link11-03.md:69` | touches D18.30: compare before folding in |
| UGD37 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link11-03.md:70` | touches B11.6: compare before folding in |
| UHD1 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link11-04.md:34` | touches D18.28: compare before folding in |
| UHD2 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link11-04.md:35` | touches D7.27: compare before folding in |
| UHD3 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link11-04.md:36` | touches D18.27: compare before folding in |
| UHD4 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link11-04.md:37` | touches D11.52, D12.61: compare before folding in |
| UHD6 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link11-04.md:39` | touches L11.20: compare before folding in |
| UHD7 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link11-04.md:40` | touches D11.37, L11.20: compare before folding in |
| UHD8 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link11-04.md:41` | names lines that no longer stand: B11.5; touches B11.5, D11.27: compare before folding in |
| UHD9 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link11-04.md:42` | touches D11.40, D11.41: compare before folding in |
| UHD10 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link11-04.md:43` | touches D11.2: compare before folding in |
| UHD11 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link11-04.md:44` | touches D11.35: compare before folding in |
| UHD12 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link11-04.md:45` | touches D12.61: compare before folding in |
| UHD13 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link11-04.md:46` | touches D11.35: compare before folding in |
| UHD14 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link11-04.md:47` | touches D11.7: compare before folding in |
| UHD15 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link11-04.md:48` | touches D11.1: compare before folding in |
| UHD16 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link11-04.md:49` | touches D11.2: compare before folding in |
| UHD18 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link11-04.md:51` | touches D11.1, D11.35: compare before folding in |
| UHD19 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link11-04.md:52` | touches C12.5, D12.9: compare before folding in |
| UHD20 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link11-04.md:53` | touches D11.38, D12.9: compare before folding in |
| UHD21 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link11-04.md:54` | touches D11.24: compare before folding in |
| UHD25 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link11-04.md:58` | touches D11.10, D11.46: compare before folding in |
| UHD26 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link11-04.md:59` | touches D11.35: compare before folding in |
| UHD27 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link11-04.md:60` | touches D11.36: compare before folding in |
| UHD28 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link11-04.md:61` | touches D11.36: compare before folding in |
| UHD29 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link11-04.md:62` | touches D11.36: compare before folding in |
| UHD30 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link11-04.md:63` | names lines that no longer stand: B12.6; touches B12.6, D12.15: compare before folding in |
| UHD31 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link11-04.md:64` | touches D11.36, L11.23: compare before folding in |
| UHD32 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link11-04.md:65` | touches D12.3: compare before folding in |
| UHD33 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link11-04.md:66` | touches D11.50, O10.9: compare before folding in |
| UHD35 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link11-04.md:68` | touches D11.37: compare before folding in |
| UHD36 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link11-04.md:69` | touches D11.39: compare before folding in |
| UHD37 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link11-04.md:70` | touches D11.7: compare before folding in |
| UJD1 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link11-05.md:34` | touches D11.39: compare before folding in |
| UJD2 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link11-05.md:35` | touches D11.37, L11.20: compare before folding in |
| UJD3 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link11-05.md:36` | touches D11.6, D11.8: compare before folding in |
| UJD4 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link11-05.md:37` | touches D11.7: compare before folding in |
| UJD5 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link11-05.md:38` | touches D11.7: compare before folding in |
| UJD6 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link11-05.md:39` | touches D11.7, D12.8: compare before folding in |
| UJD7 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link11-05.md:40` | touches D11.35, D11.39: compare before folding in |
| UJD8 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link11-05.md:41` | touches D11.39: compare before folding in |
| UJD9 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link11-05.md:42` | touches D11.39: compare before folding in |
| UJD10 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link11-05.md:43` | touches C12.8, D12.73: compare before folding in |
| UJD11 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link11-05.md:44` | touches D12.15: compare before folding in |
| UJD12 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link11-05.md:45` | touches D15.5: compare before folding in |
| UJD13 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link11-05.md:46` | touches D11.24, L11.23: compare before folding in |
| UJD14 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link11-05.md:47` | touches L11.20: compare before folding in |
| UJD16 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link11-05.md:49` | touches D11.2, D11.3: compare before folding in |
| UJD18 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link11-05.md:51` | touches D11.35, D11.36: compare before folding in |
| UJD19 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link11-05.md:52` | touches D11.35, D11.52: compare before folding in |
| UJD20 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link11-05.md:53` | touches D11.35: compare before folding in |
| UJD21 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link11-05.md:54` | touches D11.35: compare before folding in |
| UJD22 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link11-05.md:55` | touches D11.3, D11.35: compare before folding in |
| UJD23 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link11-05.md:56` | names lines that no longer stand: B11.5; touches B11.5, D11.27: compare before folding in |
| UJD25 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link11-05.md:58` | touches D11.2, D11.3: compare before folding in |
| UJD26 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link11-05.md:59` | touches D11.36, D12.15: compare before folding in |
| UKD2 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link11-06.md:31` | touches D11.7: compare before folding in |
| UKD4 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link11-06.md:33` | touches D11.17: compare before folding in |
| UKD5 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link11-06.md:34` | touches D11.25, D11.30: compare before folding in |
| UKD6 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link11-06.md:35` | touches D11.27, D12.47: compare before folding in |
| UKD7 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link11-06.md:36` | touches D11.21, L11.10: compare before folding in |
| UKD8 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link11-06.md:37` | touches D11.21: compare before folding in |
| UKD9 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link11-06.md:38` | touches D11.25, D11.39: compare before folding in |
| UKD10 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link11-06.md:39` | touches D11.32, O11.11: compare before folding in |
| UKD11 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link11-06.md:40` | touches D11.32: compare before folding in |
| UKD13 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link11-06.md:42` | touches D11.43: compare before folding in |
| UKD14 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link11-06.md:43` | touches D11.29: compare before folding in |
| UKD15 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link11-06.md:44` | touches C11.9: compare before folding in |
| UND1 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link12-01.md:30` | touches D8.27: compare before folding in |
| UND2 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link12-01.md:31` | touches D11.52: compare before folding in |
| UND3 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link12-01.md:32` | touches D11.52, D15.15, L15.17: compare before folding in |
| UND4 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link12-01.md:33` | touches D11.52: compare before folding in |
| UND5 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link12-01.md:34` | touches D11.1: compare before folding in |
| UND6 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link12-01.md:35` | touches D12.15, D12.74: compare before folding in |
| UND7 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link12-01.md:36` | touches D12.42: compare before folding in |
| UND8 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link12-01.md:37` | touches D11.37: compare before folding in |
| USD1 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link13.md:19` | touches D18.23: compare before folding in |
| USD2 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link13.md:20` | touches D4.34: compare before folding in |
| USD3 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link13.md:21` | touches D4.34: compare before folding in |
| UUD1 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link14-01.md:18` | touches D15.3, L15.1: compare before folding in |
| UUD2 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link14-01.md:19` | touches D15.18, L15.1: compare before folding in |
| UUD3 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link14-01.md:20` | touches D15.34: compare before folding in |
| UUD5 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link14-01.md:22` | touches L15.16, L15.4: compare before folding in |
| UUD6 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link14-01.md:23` | touches D15.10: compare before folding in |
| UUD7 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link14-01.md:24` | touches D12.44, D15.10: compare before folding in |
| UUD9 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link14-01.md:26` | touches D16.22, L16.18: compare before folding in |
| UUD10 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link14-01.md:27` | touches D16.22: compare before folding in |
| UUD11 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link14-01.md:28` | touches D14.19, L14.10: compare before folding in |
| UUD12 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link14-01.md:29` | touches D14.21: compare before folding in |
| UUD13 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link14-01.md:30` | touches D17.19: compare before folding in |
| UUD14 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link14-01.md:31` | touches C15.4, D17.3: compare before folding in |
| UUD15 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link14-01.md:32` | touches C15.4, D15.1: compare before folding in |
| UUD16 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link14-01.md:33` | touches D17.16, D17.8, S17.6: compare before folding in |
| UWD1 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link16.md:17` | touches L10.5: compare before folding in |
| UWD3 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link16.md:19` | touches D19.48: compare before folding in |
| UTD1 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link17.md:19` | touches D19.48, S19.13: compare before folding in |
| UTD2 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link17.md:20` | touches D19.47, D19.48: compare before folding in |
| UTD3 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link17.md:21` | touches L10.18: compare before folding in |
| UPD1 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link19-01.md:24` | touches B19.5: compare before folding in |
| UPD2 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link19-01.md:25` | touches D19.2, S19.1: compare before folding in |
| UPD3 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link19-01.md:26` | touches D7.28: compare before folding in |
| UPD5 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link19-01.md:28` | touches D18.29, D7.27: compare before folding in |
| UPD6 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link19-01.md:29` | touches O19.6: compare before folding in |
| UPD7 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link19-01.md:30` | touches D18.29, D19.56: compare before folding in |
| UQD2 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link3.md:24` | touches B11.4: compare before folding in |
| UQD3 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link3.md:25` | touches D11.44, D18.37, L11.24: compare before folding in |
| UQD4 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link3.md:26` | touches S11.4: compare before folding in |
| UQD6 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link3.md:28` | touches D1.14: compare before folding in |
| URD1 | `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link5-01.md:19` | touches C10.1, D7.29: compare before folding in |
| TSD1 | `chain-inbox/2026-12-04-queue-labels/research-fps-link10-01.md:36` | touches D7.29: compare before folding in |
| TSD2 | `chain-inbox/2026-12-04-queue-labels/research-fps-link10-01.md:37` | touches D10.11: compare before folding in |
| TSD3 | `chain-inbox/2026-12-04-queue-labels/research-fps-link10-01.md:38` | touches D3.11: compare before folding in |
| TSD4 | `chain-inbox/2026-12-04-queue-labels/research-fps-link10-01.md:39` | touches D7.11: compare before folding in |
| TSD6 | `chain-inbox/2026-12-04-queue-labels/research-fps-link10-01.md:41` | touches D7.23: compare before folding in |
| TSD7 | `chain-inbox/2026-12-04-queue-labels/research-fps-link10-01.md:42` | touches D10.14: compare before folding in |
| TSD8 | `chain-inbox/2026-12-04-queue-labels/research-fps-link10-01.md:43` | touches D10.14, D3.11: compare before folding in |
| TSD10 | `chain-inbox/2026-12-04-queue-labels/research-fps-link10-01.md:45` | touches C3.1: compare before folding in |
| TSD11 | `chain-inbox/2026-12-04-queue-labels/research-fps-link10-01.md:46` | touches D10.15: compare before folding in |
| TSD12 | `chain-inbox/2026-12-04-queue-labels/research-fps-link10-01.md:47` | touches D16.1: compare before folding in |
| TSD14 | `chain-inbox/2026-12-04-queue-labels/research-fps-link10-01.md:49` | touches D14.43: compare before folding in |
| TSD17 | `chain-inbox/2026-12-04-queue-labels/research-fps-link10-01.md:52` | touches D7.29: compare before folding in |
| TSD18 | `chain-inbox/2026-12-04-queue-labels/research-fps-link10-01.md:53` | touches D7.29: compare before folding in |
| TSD19 | `chain-inbox/2026-12-04-queue-labels/research-fps-link10-01.md:54` | touches D10.24, D7.26, L7.23: compare before folding in |
| TSD20 | `chain-inbox/2026-12-04-queue-labels/research-fps-link10-01.md:55` | touches D7.26: compare before folding in |
| TSD21 | `chain-inbox/2026-12-04-queue-labels/research-fps-link10-01.md:56` | touches L10.14: compare before folding in |
| TSD22 | `chain-inbox/2026-12-04-queue-labels/research-fps-link10-01.md:57` | touches D7.27: compare before folding in |
| TSD23 | `chain-inbox/2026-12-04-queue-labels/research-fps-link10-01.md:58` | touches D18.27, D18.28: compare before folding in |
| TSD24 | `chain-inbox/2026-12-04-queue-labels/research-fps-link10-01.md:59` | touches L11.13: compare before folding in |
| TSD25 | `chain-inbox/2026-12-04-queue-labels/research-fps-link10-01.md:60` | touches D7.28: compare before folding in |
| TSD27 | `chain-inbox/2026-12-04-queue-labels/research-fps-link10-01.md:62` | touches D5.53: compare before folding in |
| TSD28 | `chain-inbox/2026-12-04-queue-labels/research-fps-link10-01.md:63` | touches D5.51: compare before folding in |
| TSD29 | `chain-inbox/2026-12-04-queue-labels/research-fps-link10-01.md:64` | touches D1.11: compare before folding in |
| TSD30 | `chain-inbox/2026-12-04-queue-labels/research-fps-link10-01.md:65` | touches D5.51, D5.8: compare before folding in |
| TSD31 | `chain-inbox/2026-12-04-queue-labels/research-fps-link10-01.md:66` | touches D5.8: compare before folding in |
| TSD32 | `chain-inbox/2026-12-04-queue-labels/research-fps-link10-01.md:67` | touches D5.8: compare before folding in |
| TSD33 | `chain-inbox/2026-12-04-queue-labels/research-fps-link10-01.md:68` | touches D11.40, D5.8: compare before folding in |
| TSD34 | `chain-inbox/2026-12-04-queue-labels/research-fps-link10-01.md:69` | touches D5.8, L5.3: compare before folding in |
| TSD35 | `chain-inbox/2026-12-04-queue-labels/research-fps-link10-01.md:70` | touches L7.13: compare before folding in |
| TSD37 | `chain-inbox/2026-12-04-queue-labels/research-fps-link10-01.md:72` | touches D5.8: compare before folding in |
| TSD38 | `chain-inbox/2026-12-04-queue-labels/research-fps-link10-01.md:73` | touches D5.9: compare before folding in |
| TSD39 | `chain-inbox/2026-12-04-queue-labels/research-fps-link10-01.md:74` | touches D5.9: compare before folding in |
| TSD40 | `chain-inbox/2026-12-04-queue-labels/research-fps-link10-01.md:75` | touches D7.21: compare before folding in |
| TSD41 | `chain-inbox/2026-12-04-queue-labels/research-fps-link10-01.md:76` | touches D7.21: compare before folding in |
| TSD42 | `chain-inbox/2026-12-04-queue-labels/research-fps-link10-01.md:77` | touches D7.21: compare before folding in |
| TSD43 | `chain-inbox/2026-12-04-queue-labels/research-fps-link10-01.md:78` | touches D5.9: compare before folding in |
| TSD45 | `chain-inbox/2026-12-04-queue-labels/research-fps-link10-01.md:80` | touches C10.1: compare before folding in |
| TSD46 | `chain-inbox/2026-12-04-queue-labels/research-fps-link10-01.md:81` | touches D10.28: compare before folding in |
| TSD47 | `chain-inbox/2026-12-04-queue-labels/research-fps-link10-01.md:82` | touches D17.45: compare before folding in |
| TSD48 | `chain-inbox/2026-12-04-queue-labels/research-fps-link10-01.md:83` | touches D7.28, S11.6: compare before folding in |
| TSD49 | `chain-inbox/2026-12-04-queue-labels/research-fps-link10-01.md:84` | touches C7.9: compare before folding in |
| TSD50 | `chain-inbox/2026-12-04-queue-labels/research-fps-link10-01.md:85` | touches D5.37: compare before folding in |
| TSD51 | `chain-inbox/2026-12-04-queue-labels/research-fps-link10-01.md:86` | touches D7.27: compare before folding in |
| TSD52 | `chain-inbox/2026-12-04-queue-labels/research-fps-link10-01.md:87` | touches D7.28, O11.4: compare before folding in |
| TSD53 | `chain-inbox/2026-12-04-queue-labels/research-fps-link10-01.md:88` | touches D10.36, L10.14: compare before folding in |
| TSD54 | `chain-inbox/2026-12-04-queue-labels/research-fps-link10-01.md:89` | touches S18.11: compare before folding in |
| TSD55 | `chain-inbox/2026-12-04-queue-labels/research-fps-link10-01.md:90` | touches D5.53, L5.18: compare before folding in |
| TSD56 | `chain-inbox/2026-12-04-queue-labels/research-fps-link10-01.md:91` | touches D5.37, D7.12: compare before folding in |
| TSD57 | `chain-inbox/2026-12-04-queue-labels/research-fps-link10-01.md:92` | touches D4.4, D7.12: compare before folding in |
| TSD58 | `chain-inbox/2026-12-04-queue-labels/research-fps-link10-01.md:93` | touches D10.28, D5.39, O11.2: compare before folding in |
| TTD1 | `chain-inbox/2026-12-04-queue-labels/research-fps-link10-02.md:34` | touches D5.52, O11.9: compare before folding in |
| TTD3 | `chain-inbox/2026-12-04-queue-labels/research-fps-link10-02.md:36` | touches D1.8, D7.38: compare before folding in |
| TTD4 | `chain-inbox/2026-12-04-queue-labels/research-fps-link10-02.md:37` | touches D7.13: compare before folding in |
| TTD5 | `chain-inbox/2026-12-04-queue-labels/research-fps-link10-02.md:38` | touches D7.13: compare before folding in |
| TTD6 | `chain-inbox/2026-12-04-queue-labels/research-fps-link10-02.md:39` | touches D7.13, D7.38: compare before folding in |
| TTD7 | `chain-inbox/2026-12-04-queue-labels/research-fps-link10-02.md:40` | touches D1.8: compare before folding in |
| TTD8 | `chain-inbox/2026-12-04-queue-labels/research-fps-link10-02.md:41` | touches D5.53: compare before folding in |
| TTD10 | `chain-inbox/2026-12-04-queue-labels/research-fps-link10-02.md:43` | touches D10.16, D10.55: compare before folding in |
| TTD11 | `chain-inbox/2026-12-04-queue-labels/research-fps-link10-02.md:44` | touches D10.4: compare before folding in |
| TTD12 | `chain-inbox/2026-12-04-queue-labels/research-fps-link10-02.md:45` | touches C10.1, D10.4: compare before folding in |
| TTD13 | `chain-inbox/2026-12-04-queue-labels/research-fps-link10-02.md:46` | touches D7.29: compare before folding in |
| TTD14 | `chain-inbox/2026-12-04-queue-labels/research-fps-link10-02.md:47` | touches D7.29: compare before folding in |
| TTD15 | `chain-inbox/2026-12-04-queue-labels/research-fps-link10-02.md:48` | touches D7.29, L10.5: compare before folding in |
| TTD16 | `chain-inbox/2026-12-04-queue-labels/research-fps-link10-02.md:49` | touches C10.1: compare before folding in |
| TTD17 | `chain-inbox/2026-12-04-queue-labels/research-fps-link10-02.md:50` | touches D7.29: compare before folding in |
| TTD18 | `chain-inbox/2026-12-04-queue-labels/research-fps-link10-02.md:51` | touches D7.29: compare before folding in |
| TTD19 | `chain-inbox/2026-12-04-queue-labels/research-fps-link10-02.md:52` | touches D5.8: compare before folding in |
| TTD20 | `chain-inbox/2026-12-04-queue-labels/research-fps-link10-02.md:53` | touches D5.8: compare before folding in |
| TTD21 | `chain-inbox/2026-12-04-queue-labels/research-fps-link10-02.md:54` | touches D5.8: compare before folding in |
| TTD22 | `chain-inbox/2026-12-04-queue-labels/research-fps-link10-02.md:55` | touches D5.8: compare before folding in |
| TTD24 | `chain-inbox/2026-12-04-queue-labels/research-fps-link10-02.md:57` | touches D5.8: compare before folding in |
| TTD25 | `chain-inbox/2026-12-04-queue-labels/research-fps-link10-02.md:58` | touches D5.8: compare before folding in |
| TTD26 | `chain-inbox/2026-12-04-queue-labels/research-fps-link10-02.md:59` | touches D5.8: compare before folding in |
| TTD27 | `chain-inbox/2026-12-04-queue-labels/research-fps-link10-02.md:60` | touches D5.8, L11.18: compare before folding in |
| TTD28 | `chain-inbox/2026-12-04-queue-labels/research-fps-link10-02.md:61` | touches D5.15, D5.46, S5.5: compare before folding in |
| TTD29 | `chain-inbox/2026-12-04-queue-labels/research-fps-link10-02.md:62` | touches D7.29: compare before folding in |
| TTD30 | `chain-inbox/2026-12-04-queue-labels/research-fps-link10-02.md:63` | touches D7.12: compare before folding in |
| TTD32 | `chain-inbox/2026-12-04-queue-labels/research-fps-link10-02.md:65` | touches D5.53: compare before folding in |
| TTD33 | `chain-inbox/2026-12-04-queue-labels/research-fps-link10-02.md:66` | touches D16.33, D18.29: compare before folding in |
| TTD34 | `chain-inbox/2026-12-04-queue-labels/research-fps-link10-02.md:67` | touches D17.45, L7.20: compare before folding in |
| TYD1 | `chain-inbox/2026-12-04-queue-labels/research-fps-link11-01.md:26` | touches D18.12, D3.8: compare before folding in |
| TYD2 | `chain-inbox/2026-12-04-queue-labels/research-fps-link11-01.md:27` | touches D1.8, D8.48: compare before folding in |
| TYD3 | `chain-inbox/2026-12-04-queue-labels/research-fps-link11-01.md:28` | touches D8.48: compare before folding in |
| TYD5 | `chain-inbox/2026-12-04-queue-labels/research-fps-link11-01.md:30` | touches D3.8: compare before folding in |
| TUD3 | `chain-inbox/2026-12-04-queue-labels/research-fps-link13-01.md:38` | touches D17.33: compare before folding in |
| TUD4 | `chain-inbox/2026-12-04-queue-labels/research-fps-link13-01.md:39` | touches D8.14: compare before folding in |
| TUD5 | `chain-inbox/2026-12-04-queue-labels/research-fps-link13-01.md:40` | touches D8.14: compare before folding in |
| TUD6 | `chain-inbox/2026-12-04-queue-labels/research-fps-link13-01.md:41` | touches D17.33: compare before folding in |
| TUD7 | `chain-inbox/2026-12-04-queue-labels/research-fps-link13-01.md:42` | touches D17.27: compare before folding in |
| TUD8 | `chain-inbox/2026-12-04-queue-labels/research-fps-link13-01.md:43` | touches D16.13: compare before folding in |
| TUD9 | `chain-inbox/2026-12-04-queue-labels/research-fps-link13-01.md:44` | touches C7.3, D7.10, S16.8: compare before folding in |
| TUD10 | `chain-inbox/2026-12-04-queue-labels/research-fps-link13-01.md:45` | touches D7.10: compare before folding in |
| TUD11 | `chain-inbox/2026-12-04-queue-labels/research-fps-link13-01.md:46` | touches D17.45: compare before folding in |
| TUD12 | `chain-inbox/2026-12-04-queue-labels/research-fps-link13-01.md:47` | touches C13.8, D17.21: compare before folding in |
| TUD13 | `chain-inbox/2026-12-04-queue-labels/research-fps-link13-01.md:48` | touches D17.21, D8.17: compare before folding in |
| TUD14 | `chain-inbox/2026-12-04-queue-labels/research-fps-link13-01.md:49` | touches D7.38: compare before folding in |
| TUD15 | `chain-inbox/2026-12-04-queue-labels/research-fps-link13-01.md:50` | touches D7.13: compare before folding in |
| TUD16 | `chain-inbox/2026-12-04-queue-labels/research-fps-link13-01.md:51` | touches D7.25: compare before folding in |
| TUD17 | `chain-inbox/2026-12-04-queue-labels/research-fps-link13-01.md:52` | touches D7.25: compare before folding in |
| TUD18 | `chain-inbox/2026-12-04-queue-labels/research-fps-link13-01.md:53` | touches D7.13: compare before folding in |
| TUD21 | `chain-inbox/2026-12-04-queue-labels/research-fps-link13-01.md:56` | touches D7.5: compare before folding in |
| TUD22 | `chain-inbox/2026-12-04-queue-labels/research-fps-link13-01.md:57` | touches D5.22, D7.25: compare before folding in |
| TUD23 | `chain-inbox/2026-12-04-queue-labels/research-fps-link13-01.md:58` | touches D1.21, D8.10: compare before folding in |
| TUD26 | `chain-inbox/2026-12-04-queue-labels/research-fps-link13-01.md:61` | touches D7.38: compare before folding in |
| TUD27 | `chain-inbox/2026-12-04-queue-labels/research-fps-link13-01.md:62` | touches D12.10, D12.31: compare before folding in |
| TUD28 | `chain-inbox/2026-12-04-queue-labels/research-fps-link13-01.md:63` | touches D1.9: compare before folding in |
| TUD29 | `chain-inbox/2026-12-04-queue-labels/research-fps-link13-01.md:64` | touches D4.14: compare before folding in |
| TUD30 | `chain-inbox/2026-12-04-queue-labels/research-fps-link13-01.md:65` | touches L13.20: compare before folding in |
| TUD31 | `chain-inbox/2026-12-04-queue-labels/research-fps-link13-01.md:66` | touches D13.9: compare before folding in |
| TVD1 | `chain-inbox/2026-12-04-queue-labels/research-fps-link13-02.md:24` | touches D1.10, D1.9: compare before folding in |
| TVD2 | `chain-inbox/2026-12-04-queue-labels/research-fps-link13-02.md:25` | touches D1.10: compare before folding in |
| TVD3 | `chain-inbox/2026-12-04-queue-labels/research-fps-link13-02.md:26` | touches D4.14: compare before folding in |
| TVD4 | `chain-inbox/2026-12-04-queue-labels/research-fps-link13-02.md:27` | touches D4.4: compare before folding in |
| TVD5 | `chain-inbox/2026-12-04-queue-labels/research-fps-link13-02.md:28` | touches D7.13: compare before folding in |
| TVD6 | `chain-inbox/2026-12-04-queue-labels/research-fps-link13-02.md:29` | touches D2.17: compare before folding in |
| TVD7 | `chain-inbox/2026-12-04-queue-labels/research-fps-link13-02.md:30` | touches D7.25: compare before folding in |
| TVD9 | `chain-inbox/2026-12-04-queue-labels/research-fps-link13-02.md:32` | touches D13.21, D17.21: compare before folding in |
| TVD10 | `chain-inbox/2026-12-04-queue-labels/research-fps-link13-02.md:33` | touches D1.12: compare before folding in |
| TZD1 | `chain-inbox/2026-12-04-queue-labels/research-fps-link16-01.md:25` | touches D17.27, D17.45: compare before folding in |
| TZD2 | `chain-inbox/2026-12-04-queue-labels/research-fps-link16-01.md:26` | touches D17.45: compare before folding in |
| TZD3 | `chain-inbox/2026-12-04-queue-labels/research-fps-link16-01.md:27` | touches D17.2: compare before folding in |
| TZD4 | `chain-inbox/2026-12-04-queue-labels/research-fps-link16-01.md:28` | touches D17.1: compare before folding in |
| TZD5 | `chain-inbox/2026-12-04-queue-labels/research-fps-link16-01.md:29` | touches D17.1, S17.6: compare before folding in |
| TZD6 | `chain-inbox/2026-12-04-queue-labels/research-fps-link16-01.md:30` | touches D15.40, D16.12: compare before folding in |
| TZD7 | `chain-inbox/2026-12-04-queue-labels/research-fps-link16-01.md:31` | touches D4.37, D4.5: compare before folding in |
| TZD8 | `chain-inbox/2026-12-04-queue-labels/research-fps-link16-01.md:32` | touches D16.49: compare before folding in |
| TZD9 | `chain-inbox/2026-12-04-queue-labels/research-fps-link16-01.md:33` | touches D1.8, D7.13: compare before folding in |
| TZD10 | `chain-inbox/2026-12-04-queue-labels/research-fps-link16-01.md:34` | touches D7.13: compare before folding in |
| TZD11 | `chain-inbox/2026-12-04-queue-labels/research-fps-link16-01.md:35` | names lines that no longer stand: C1.8; touches C1.8, C7.3: compare before folding in |
| TZD12 | `chain-inbox/2026-12-04-queue-labels/research-fps-link16-01.md:36` | touches D7.13: compare before folding in |
| TZD13 | `chain-inbox/2026-12-04-queue-labels/research-fps-link16-01.md:37` | touches D8.9: compare before folding in |
| UCD1 | `chain-inbox/2026-12-04-queue-labels/research-fps-link17-01.md:18` | touches D7.33: compare before folding in |
| UCD2 | `chain-inbox/2026-12-04-queue-labels/research-fps-link17-01.md:19` | touches D3.8, D6.9: compare before folding in |
| UCD3 | `chain-inbox/2026-12-04-queue-labels/research-fps-link17-01.md:20` | touches D3.8: compare before folding in |
| UCD4 | `chain-inbox/2026-12-04-queue-labels/research-fps-link17-01.md:21` | touches D18.22: compare before folding in |
| UCD5 | `chain-inbox/2026-12-04-queue-labels/research-fps-link17-01.md:22` | touches D7.8, S17.33: compare before folding in |
| UCD6 | `chain-inbox/2026-12-04-queue-labels/research-fps-link17-01.md:23` | touches D1.12: compare before folding in |
| TWD1 | `chain-inbox/2026-12-04-queue-labels/research-fps-link18-01.md:27` | touches S11.4: compare before folding in |
| TWD2 | `chain-inbox/2026-12-04-queue-labels/research-fps-link18-01.md:28` | touches D7.11: compare before folding in |
| TWD3 | `chain-inbox/2026-12-04-queue-labels/research-fps-link18-01.md:29` | touches D7.11: compare before folding in |
| TWD4 | `chain-inbox/2026-12-04-queue-labels/research-fps-link18-01.md:30` | touches D2.20: compare before folding in |
| TWD5 | `chain-inbox/2026-12-04-queue-labels/research-fps-link18-01.md:31` | touches D6.5, D6.8: compare before folding in |
| TWD8 | `chain-inbox/2026-12-04-queue-labels/research-fps-link18-01.md:34` | touches D3.5: compare before folding in |
| TWD9 | `chain-inbox/2026-12-04-queue-labels/research-fps-link18-01.md:35` | touches D3.18: compare before folding in |
| TWD10 | `chain-inbox/2026-12-04-queue-labels/research-fps-link18-01.md:36` | touches D3.8: compare before folding in |
| TWD11 | `chain-inbox/2026-12-04-queue-labels/research-fps-link18-01.md:37` | touches D3.8: compare before folding in |
| TWD12 | `chain-inbox/2026-12-04-queue-labels/research-fps-link18-01.md:38` | touches D3.8, D3.9: compare before folding in |
| TWD13 | `chain-inbox/2026-12-04-queue-labels/research-fps-link18-01.md:39` | touches D5.36: compare before folding in |
| TWD14 | `chain-inbox/2026-12-04-queue-labels/research-fps-link18-01.md:40` | touches D12.46, L3.15: compare before folding in |
| TWD15 | `chain-inbox/2026-12-04-queue-labels/research-fps-link18-01.md:41` | touches D3.9: compare before folding in |
| TWD16 | `chain-inbox/2026-12-04-queue-labels/research-fps-link18-01.md:42` | touches D2.16: compare before folding in |
| TWD17 | `chain-inbox/2026-12-04-queue-labels/research-fps-link18-01.md:43` | touches D3.10: compare before folding in |
| TWD18 | `chain-inbox/2026-12-04-queue-labels/research-fps-link18-01.md:44` | touches D3.11: compare before folding in |
| TWD19 | `chain-inbox/2026-12-04-queue-labels/research-fps-link18-01.md:45` | touches C6.2, D18.12: compare before folding in |
| TXD1 | `chain-inbox/2026-12-04-queue-labels/research-fps-link18-02.md:27` | touches D3.11, D7.23: compare before folding in |
| TXD2 | `chain-inbox/2026-12-04-queue-labels/research-fps-link18-02.md:28` | touches D7.23: compare before folding in |
| TXD3 | `chain-inbox/2026-12-04-queue-labels/research-fps-link18-02.md:29` | touches D3.11: compare before folding in |
| TXD4 | `chain-inbox/2026-12-04-queue-labels/research-fps-link18-02.md:30` | touches D3.10, D3.4: compare before folding in |
| TXD6 | `chain-inbox/2026-12-04-queue-labels/research-fps-link18-02.md:32` | touches D11.44: compare before folding in |
| TXD7 | `chain-inbox/2026-12-04-queue-labels/research-fps-link18-02.md:33` | touches D3.13: compare before folding in |
| TXD8 | `chain-inbox/2026-12-04-queue-labels/research-fps-link18-02.md:34` | touches L11.24, S11.4: compare before folding in |
| TXD10 | `chain-inbox/2026-12-04-queue-labels/research-fps-link18-02.md:36` | touches D3.10: compare before folding in |
| TXD11 | `chain-inbox/2026-12-04-queue-labels/research-fps-link18-02.md:37` | touches D18.34, D3.12: compare before folding in |
| TXD12 | `chain-inbox/2026-12-04-queue-labels/research-fps-link18-02.md:38` | touches D12.46: compare before folding in |
| TXD13 | `chain-inbox/2026-12-04-queue-labels/research-fps-link18-02.md:39` | touches D3.12, D4.5: compare before folding in |
| TXD14 | `chain-inbox/2026-12-04-queue-labels/research-fps-link18-02.md:40` | touches D3.10: compare before folding in |
| TXD17 | `chain-inbox/2026-12-04-queue-labels/research-fps-link18-02.md:43` | touches D10.14: compare before folding in |
| TXD18 | `chain-inbox/2026-12-04-queue-labels/research-fps-link18-02.md:44` | touches D7.10: compare before folding in |
| TXD19 | `chain-inbox/2026-12-04-queue-labels/research-fps-link18-02.md:45` | touches D18.25: compare before folding in |
| TXD20 | `chain-inbox/2026-12-04-queue-labels/research-fps-link18-02.md:46` | touches D16.10: compare before folding in |
| TXD21 | `chain-inbox/2026-12-04-queue-labels/research-fps-link18-02.md:47` | touches D17.26: compare before folding in |
| TXD22 | `chain-inbox/2026-12-04-queue-labels/research-fps-link18-02.md:48` | touches D3.18: compare before folding in |
| TXD23 | `chain-inbox/2026-12-04-queue-labels/research-fps-link18-02.md:49` | touches D5.33: compare before folding in |
| TXD24 | `chain-inbox/2026-12-04-queue-labels/research-fps-link18-02.md:50` | touches D7.2: compare before folding in |
| TXD25 | `chain-inbox/2026-12-04-queue-labels/research-fps-link18-02.md:51` | touches D3.19: compare before folding in |
| TXD27 | `chain-inbox/2026-12-04-queue-labels/research-fps-link18-02.md:53` | touches D3.4, D7.23: compare before folding in |
| TXD29 | `chain-inbox/2026-12-04-queue-labels/research-fps-link18-02.md:55` | touches D18.44, D3.21: compare before folding in |
| TXD30 | `chain-inbox/2026-12-04-queue-labels/research-fps-link18-02.md:56` | touches D7.4: compare before folding in |
| TXD31 | `chain-inbox/2026-12-04-queue-labels/research-fps-link18-02.md:57` | touches D4.32: compare before folding in |
| UBD1 | `chain-inbox/2026-12-04-queue-labels/research-fps-link3.md:20` | touches D3.20: compare before folding in |
| UBD2 | `chain-inbox/2026-12-04-queue-labels/research-fps-link3.md:21` | touches C3.1: compare before folding in |
| UBD3 | `chain-inbox/2026-12-04-queue-labels/research-fps-link3.md:22` | touches D7.4: compare before folding in |
| UBD4 | `chain-inbox/2026-12-04-queue-labels/research-fps-link3.md:23` | touches D7.4: compare before folding in |
| UBD5 | `chain-inbox/2026-12-04-queue-labels/research-fps-link3.md:24` | touches D7.23: compare before folding in |
| UBD6 | `chain-inbox/2026-12-04-queue-labels/research-fps-link3.md:25` | touches D18.4, D7.11: compare before folding in |
| UBD7 | `chain-inbox/2026-12-04-queue-labels/research-fps-link3.md:26` | touches D7.29: compare before folding in |
| UBD8 | `chain-inbox/2026-12-04-queue-labels/research-fps-link3.md:27` | touches D7.29: compare before folding in |
| UBD9 | `chain-inbox/2026-12-04-queue-labels/research-fps-link3.md:28` | touches D18.17: compare before folding in |
| UBD11 | `chain-inbox/2026-12-04-queue-labels/research-fps-link3.md:30` | touches D18.16: compare before folding in |
| UBD12 | `chain-inbox/2026-12-04-queue-labels/research-fps-link3.md:31` | names lines that no longer stand: B18.8; touches B18.8, D18.4: compare before folding in |
| TMD1 | `chain-inbox/2026-12-04-queue-labels/research-fps-link5-03.md:31` | touches D5.18, D5.24: compare before folding in |
| TMD2 | `chain-inbox/2026-12-04-queue-labels/research-fps-link5-03.md:32` | touches D10.28: compare before folding in |
| TMD4 | `chain-inbox/2026-12-04-queue-labels/research-fps-link5-03.md:34` | touches D18.23, L11.5: compare before folding in |
| TMD5 | `chain-inbox/2026-12-04-queue-labels/research-fps-link5-03.md:35` | touches C7.9, D7.28: compare before folding in |
| TMD6 | `chain-inbox/2026-12-04-queue-labels/research-fps-link5-03.md:36` | touches D5.51, L5.27: compare before folding in |
| TMD7 | `chain-inbox/2026-12-04-queue-labels/research-fps-link5-03.md:37` | touches S5.1: compare before folding in |
| TMD8 | `chain-inbox/2026-12-04-queue-labels/research-fps-link5-03.md:38` | touches D5.31, D5.53: compare before folding in |
| TMD9 | `chain-inbox/2026-12-04-queue-labels/research-fps-link5-03.md:39` | touches D5.53: compare before folding in |
| TMD10 | `chain-inbox/2026-12-04-queue-labels/research-fps-link5-03.md:40` | touches D5.51: compare before folding in |
| TMD11 | `chain-inbox/2026-12-04-queue-labels/research-fps-link5-03.md:41` | touches D5.51, S5.1: compare before folding in |
| TMD12 | `chain-inbox/2026-12-04-queue-labels/research-fps-link5-03.md:42` | touches D5.53: compare before folding in |
| TMD13 | `chain-inbox/2026-12-04-queue-labels/research-fps-link5-03.md:43` | touches D5.53: compare before folding in |
| TMD15 | `chain-inbox/2026-12-04-queue-labels/research-fps-link5-03.md:45` | touches S5.1: compare before folding in |
| TMD16 | `chain-inbox/2026-12-04-queue-labels/research-fps-link5-03.md:46` | touches S5.1: compare before folding in |
| TMD18 | `chain-inbox/2026-12-04-queue-labels/research-fps-link5-03.md:48` | touches D5.51: compare before folding in |
| TMD19 | `chain-inbox/2026-12-04-queue-labels/research-fps-link5-03.md:49` | touches D5.9, L5.18: compare before folding in |
| TMD21 | `chain-inbox/2026-12-04-queue-labels/research-fps-link5-03.md:51` | touches D1.11, D11.40: compare before folding in |
| TND1 | `chain-inbox/2026-12-04-queue-labels/research-fps-link5-04.md:31` | touches D5.8: compare before folding in |
| TND2 | `chain-inbox/2026-12-04-queue-labels/research-fps-link5-04.md:32` | touches D5.51: compare before folding in |
| TND4 | `chain-inbox/2026-12-04-queue-labels/research-fps-link5-04.md:34` | touches D5.8: compare before folding in |
| TND6 | `chain-inbox/2026-12-04-queue-labels/research-fps-link5-04.md:36` | touches D5.9, D7.21: compare before folding in |
| TND7 | `chain-inbox/2026-12-04-queue-labels/research-fps-link5-04.md:37` | touches C7.1, D7.21: compare before folding in |
| TND8 | `chain-inbox/2026-12-04-queue-labels/research-fps-link5-04.md:38` | touches D5.9: compare before folding in |
| TND9 | `chain-inbox/2026-12-04-queue-labels/research-fps-link5-04.md:39` | touches D5.9: compare before folding in |
| TND11 | `chain-inbox/2026-12-04-queue-labels/research-fps-link5-04.md:41` | touches D5.8: compare before folding in |
| TND12 | `chain-inbox/2026-12-04-queue-labels/research-fps-link5-04.md:42` | touches D5.9: compare before folding in |
| TND13 | `chain-inbox/2026-12-04-queue-labels/research-fps-link5-04.md:43` | touches D5.9: compare before folding in |
| TND14 | `chain-inbox/2026-12-04-queue-labels/research-fps-link5-04.md:44` | touches D5.9: compare before folding in |
| TND16 | `chain-inbox/2026-12-04-queue-labels/research-fps-link5-04.md:46` | touches L7.13: compare before folding in |
| TND17 | `chain-inbox/2026-12-04-queue-labels/research-fps-link5-04.md:47` | touches D5.10, D5.52: compare before folding in |
| TND18 | `chain-inbox/2026-12-04-queue-labels/research-fps-link5-04.md:48` | touches D7.37: compare before folding in |
| TND19 | `chain-inbox/2026-12-04-queue-labels/research-fps-link5-04.md:49` | touches D5.9, L7.13: compare before folding in |
| TND20 | `chain-inbox/2026-12-04-queue-labels/research-fps-link5-04.md:50` | touches D5.44: compare before folding in |
| TND21 | `chain-inbox/2026-12-04-queue-labels/research-fps-link5-04.md:51` | touches D5.9: compare before folding in |
| TND22 | `chain-inbox/2026-12-04-queue-labels/research-fps-link5-04.md:52` | touches D7.37: compare before folding in |
| TND23 | `chain-inbox/2026-12-04-queue-labels/research-fps-link5-04.md:53` | touches D7.37: compare before folding in |
| TND24 | `chain-inbox/2026-12-04-queue-labels/research-fps-link5-04.md:54` | touches D5.9: compare before folding in |
| TND25 | `chain-inbox/2026-12-04-queue-labels/research-fps-link5-04.md:55` | touches D3.20, D5.9, D7.2: compare before folding in |
| TND26 | `chain-inbox/2026-12-04-queue-labels/research-fps-link5-04.md:56` | touches S5.1: compare before folding in |
| TND28 | `chain-inbox/2026-12-04-queue-labels/research-fps-link5-04.md:58` | touches D5.9: compare before folding in |
| TND30 | `chain-inbox/2026-12-04-queue-labels/research-fps-link5-04.md:60` | touches D7.37: compare before folding in |
| TPD1 | `chain-inbox/2026-12-04-queue-labels/research-fps-link5-05.md:31` | touches D18.22, D7.2: compare before folding in |
| TPD2 | `chain-inbox/2026-12-04-queue-labels/research-fps-link5-05.md:32` | touches D6.9, D7.3: compare before folding in |
| TPD3 | `chain-inbox/2026-12-04-queue-labels/research-fps-link5-05.md:33` | touches L3.15: compare before folding in |
| TPD4 | `chain-inbox/2026-12-04-queue-labels/research-fps-link5-05.md:34` | touches D18.22, S18.8: compare before folding in |
| TPD5 | `chain-inbox/2026-12-04-queue-labels/research-fps-link5-05.md:35` | touches D7.11: compare before folding in |
| TPD6 | `chain-inbox/2026-12-04-queue-labels/research-fps-link5-05.md:36` | touches D7.14, O9.6: compare before folding in |
| TPD7 | `chain-inbox/2026-12-04-queue-labels/research-fps-link5-05.md:37` | touches D7.14, D7.9: compare before folding in |
| TPD8 | `chain-inbox/2026-12-04-queue-labels/research-fps-link5-05.md:38` | touches D7.9, O9.6: compare before folding in |
| TPD9 | `chain-inbox/2026-12-04-queue-labels/research-fps-link5-05.md:39` | touches D1.9, D10.18, D7.5: compare before folding in |
| TPD10 | `chain-inbox/2026-12-04-queue-labels/research-fps-link5-05.md:40` | touches S5.1: compare before folding in |
| TPD11 | `chain-inbox/2026-12-04-queue-labels/research-fps-link5-05.md:41` | touches D5.51, L5.27: compare before folding in |
| TPD12 | `chain-inbox/2026-12-04-queue-labels/research-fps-link5-05.md:42` | touches D5.51: compare before folding in |
| TPD13 | `chain-inbox/2026-12-04-queue-labels/research-fps-link5-05.md:43` | touches C5.13, D5.51: compare before folding in |
| TPD14 | `chain-inbox/2026-12-04-queue-labels/research-fps-link5-05.md:44` | touches D5.53: compare before folding in |
| TPD15 | `chain-inbox/2026-12-04-queue-labels/research-fps-link5-05.md:45` | touches D5.53, O9.8: compare before folding in |
| TPD16 | `chain-inbox/2026-12-04-queue-labels/research-fps-link5-05.md:46` | touches D11.40, D5.8: compare before folding in |
| TQD1 | `chain-inbox/2026-12-04-queue-labels/research-fps-link7-03.md:36` | touches C7.5, D7.10: compare before folding in |
| TQD2 | `chain-inbox/2026-12-04-queue-labels/research-fps-link7-03.md:37` | touches D7.29: compare before folding in |
| TQD3 | `chain-inbox/2026-12-04-queue-labels/research-fps-link7-03.md:38` | touches D7.29, L7.8: compare before folding in |
| TQD5 | `chain-inbox/2026-12-04-queue-labels/research-fps-link7-03.md:40` | touches C10.9, D7.29: compare before folding in |
| TQD6 | `chain-inbox/2026-12-04-queue-labels/research-fps-link7-03.md:41` | touches D7.15, D7.16: compare before folding in |
| TQD7 | `chain-inbox/2026-12-04-queue-labels/research-fps-link7-03.md:42` | touches D7.16: compare before folding in |
| TQD8 | `chain-inbox/2026-12-04-queue-labels/research-fps-link7-03.md:43` | touches D7.15: compare before folding in |
| TQD11 | `chain-inbox/2026-12-04-queue-labels/research-fps-link7-03.md:46` | touches D17.27, D7.32: compare before folding in |
| TQD13 | `chain-inbox/2026-12-04-queue-labels/research-fps-link7-03.md:48` | touches L7.21, S17.33: compare before folding in |
| TQD15 | `chain-inbox/2026-12-04-queue-labels/research-fps-link7-03.md:50` | touches B7.1: compare before folding in |
| TQD16 | `chain-inbox/2026-12-04-queue-labels/research-fps-link7-03.md:51` | touches D7.10: compare before folding in |
| TQD17 | `chain-inbox/2026-12-04-queue-labels/research-fps-link7-03.md:52` | touches D18.27: compare before folding in |
| TQD18 | `chain-inbox/2026-12-04-queue-labels/research-fps-link7-03.md:53` | touches B18.9, D18.30, L11.13: compare before folding in |
| TQD19 | `chain-inbox/2026-12-04-queue-labels/research-fps-link7-03.md:54` | touches L10.14: compare before folding in |
| TQD20 | `chain-inbox/2026-12-04-queue-labels/research-fps-link7-03.md:55` | touches D7.26: compare before folding in |
| TQD21 | `chain-inbox/2026-12-04-queue-labels/research-fps-link7-03.md:56` | touches D7.26: compare before folding in |
| TQD23 | `chain-inbox/2026-12-04-queue-labels/research-fps-link7-03.md:58` | touches D7.17: compare before folding in |
| TQD24 | `chain-inbox/2026-12-04-queue-labels/research-fps-link7-03.md:59` | touches D18.27, D18.28: compare before folding in |
| TQD25 | `chain-inbox/2026-12-04-queue-labels/research-fps-link7-03.md:60` | touches C10.9, D7.28: compare before folding in |
| TQD26 | `chain-inbox/2026-12-04-queue-labels/research-fps-link7-03.md:61` | touches C7.9: compare before folding in |
| TQD27 | `chain-inbox/2026-12-04-queue-labels/research-fps-link7-03.md:62` | touches D5.19, D5.24: compare before folding in |
| TQD29 | `chain-inbox/2026-12-04-queue-labels/research-fps-link7-03.md:64` | touches D18.23: compare before folding in |
| TQD30 | `chain-inbox/2026-12-04-queue-labels/research-fps-link7-03.md:65` | touches D5.53: compare before folding in |
| TQD31 | `chain-inbox/2026-12-04-queue-labels/research-fps-link7-03.md:66` | touches D11.40, D5.8: compare before folding in |
| TQD32 | `chain-inbox/2026-12-04-queue-labels/research-fps-link7-03.md:67` | touches D5.8: compare before folding in |
| TRD1 | `chain-inbox/2026-12-04-queue-labels/research-fps-link7-04.md:36` | touches D5.10, D5.9: compare before folding in |
| TRD2 | `chain-inbox/2026-12-04-queue-labels/research-fps-link7-04.md:37` | touches D7.21: compare before folding in |
| TRD3 | `chain-inbox/2026-12-04-queue-labels/research-fps-link7-04.md:38` | touches S5.2: compare before folding in |
| TRD4 | `chain-inbox/2026-12-04-queue-labels/research-fps-link7-04.md:39` | touches S5.2: compare before folding in |
| TRD7 | `chain-inbox/2026-12-04-queue-labels/research-fps-link7-04.md:42` | touches D7.17: compare before folding in |
| TRD8 | `chain-inbox/2026-12-04-queue-labels/research-fps-link7-04.md:43` | touches D5.8, S5.1: compare before folding in |
| TRD9 | `chain-inbox/2026-12-04-queue-labels/research-fps-link7-04.md:44` | touches S5.2: compare before folding in |
| TRD10 | `chain-inbox/2026-12-04-queue-labels/research-fps-link7-04.md:45` | touches D7.37: compare before folding in |
| TRD11 | `chain-inbox/2026-12-04-queue-labels/research-fps-link7-04.md:46` | touches S7.1: compare before folding in |
| TRD12 | `chain-inbox/2026-12-04-queue-labels/research-fps-link7-04.md:47` | touches D16.32, D17.27: compare before folding in |
| TRD13 | `chain-inbox/2026-12-04-queue-labels/research-fps-link7-04.md:48` | touches D1.9, D7.25: compare before folding in |
| TRD14 | `chain-inbox/2026-12-04-queue-labels/research-fps-link7-04.md:49` | touches D7.25: compare before folding in |
| TRD15 | `chain-inbox/2026-12-04-queue-labels/research-fps-link7-04.md:50` | touches C5.1: compare before folding in |
| TRD17 | `chain-inbox/2026-12-04-queue-labels/research-fps-link7-04.md:52` | touches D3.20: compare before folding in |
| TRD18 | `chain-inbox/2026-12-04-queue-labels/research-fps-link7-04.md:53` | touches D7.2: compare before folding in |
| TRD19 | `chain-inbox/2026-12-04-queue-labels/research-fps-link7-04.md:54` | touches D1.8: compare before folding in |
| TRD20 | `chain-inbox/2026-12-04-queue-labels/research-fps-link7-04.md:55` | touches D16.32: compare before folding in |
| TRD21 | `chain-inbox/2026-12-04-queue-labels/research-fps-link7-04.md:56` | touches D7.13: compare before folding in |
| TRD22 | `chain-inbox/2026-12-04-queue-labels/research-fps-link7-04.md:57` | touches D18.13, D3.20: compare before folding in |
| TRD23 | `chain-inbox/2026-12-04-queue-labels/research-fps-link7-04.md:58` | touches D3.11, D7.11: compare before folding in |
| TRD24 | `chain-inbox/2026-12-04-queue-labels/research-fps-link7-04.md:59` | touches D7.29: compare before folding in |
| UAD1 | `chain-inbox/2026-12-04-queue-labels/research-fps-link8-01.md:24` | touches D17.29: compare before folding in |
| UAD2 | `chain-inbox/2026-12-04-queue-labels/research-fps-link8-01.md:25` | touches D8.48: compare before folding in |
| NED1 | `chain-inbox/2026-12-04-queue-labels/research-gamenative-link12-01.md:17` | touches D12.26: compare before folding in |
| NED2 | `chain-inbox/2026-12-04-queue-labels/research-gamenative-link12-01.md:18` | touches D12.26, D12.35, D12.64: compare before folding in |
| NED3 | `chain-inbox/2026-12-04-queue-labels/research-gamenative-link12-01.md:19` | touches D12.29: compare before folding in |
| NBD1 | `chain-inbox/2026-12-04-queue-labels/research-gamenative-link16-01.md:21` | touches D16.2, D17.5: compare before folding in |
| KFD1 | `chain-inbox/2026-12-04-queue-labels/research-link1.md:22` | touches D3.5: compare before folding in |
| KFD2 | `chain-inbox/2026-12-04-queue-labels/research-link1.md:23` | touches D2.15, D3.5: compare before folding in |
| KFD3 | `chain-inbox/2026-12-04-queue-labels/research-link1.md:24` | touches D3.10, D3.11: compare before folding in |
| KFD4 | `chain-inbox/2026-12-04-queue-labels/research-link1.md:25` | touches C7.1, D3.1, D3.19: compare before folding in |
| KFD5 | `chain-inbox/2026-12-04-queue-labels/research-link1.md:26` | touches C2.3: compare before folding in |
| KFD6 | `chain-inbox/2026-12-04-queue-labels/research-link1.md:27` | touches C2.7, D2.5: compare before folding in |
| KFD7 | `chain-inbox/2026-12-04-queue-labels/research-link1.md:28` | touches D11.32: compare before folding in |
| KFD8 | `chain-inbox/2026-12-04-queue-labels/research-link1.md:29` | touches D2.21, D2.23: compare before folding in |
| KBD1 | `chain-inbox/2026-12-04-queue-labels/research-link10.md:26` | touches D1.12: compare before folding in |
| KBD2 | `chain-inbox/2026-12-04-queue-labels/research-link10.md:27` | touches D5.53: compare before folding in |
| KBD3 | `chain-inbox/2026-12-04-queue-labels/research-link10.md:28` | touches D17.45, D2.13, D5.33: compare before folding in |
| KBD4 | `chain-inbox/2026-12-04-queue-labels/research-link10.md:29` | touches D10.1, D10.9: compare before folding in |
| KBD6 | `chain-inbox/2026-12-04-queue-labels/research-link10.md:31` | names lines that no longer stand: C1.6; touches C1.6: compare before folding in |
| KBD7 | `chain-inbox/2026-12-04-queue-labels/research-link10.md:32` | touches D4.34, D4.4: compare before folding in |
| KBD8 | `chain-inbox/2026-12-04-queue-labels/research-link10.md:33` | touches D16.2: compare before folding in |
| KBD9 | `chain-inbox/2026-12-04-queue-labels/research-link10.md:34` | touches D3.11: compare before folding in |
| KBD12 | `chain-inbox/2026-12-04-queue-labels/research-link10.md:37` | touches D3.11: compare before folding in |
| KBD13 | `chain-inbox/2026-12-04-queue-labels/research-link10.md:38` | touches D3.11: compare before folding in |
| KBD14 | `chain-inbox/2026-12-04-queue-labels/research-link10.md:39` | touches D3.11, D3.4: compare before folding in |
| KBD16 | `chain-inbox/2026-12-04-queue-labels/research-link10.md:41` | touches D12.46: compare before folding in |
| KBD18 | `chain-inbox/2026-12-04-queue-labels/research-link10.md:43` | touches D3.11, D7.11: compare before folding in |
| KBD19 | `chain-inbox/2026-12-04-queue-labels/research-link10.md:44` | touches D10.16, D10.55: compare before folding in |
| KBD20 | `chain-inbox/2026-12-04-queue-labels/research-link10.md:45` | touches D18.27: compare before folding in |
| KBD22 | `chain-inbox/2026-12-04-queue-labels/research-link10.md:47` | touches D1.10, D13.31: compare before folding in |
| KBD23 | `chain-inbox/2026-12-04-queue-labels/research-link10.md:48` | touches D10.38: compare before folding in |
| KCD1 | `chain-inbox/2026-12-04-queue-labels/research-link11-01.md:24` | touches D4.34: compare before folding in |
| KCD2 | `chain-inbox/2026-12-04-queue-labels/research-link11-01.md:25` | touches D4.34: compare before folding in |
| KCD3 | `chain-inbox/2026-12-04-queue-labels/research-link11-01.md:26` | touches D1.8: compare before folding in |
| KCD4 | `chain-inbox/2026-12-04-queue-labels/research-link11-01.md:27` | touches D4.34, O13.6: compare before folding in |
| KCD5 | `chain-inbox/2026-12-04-queue-labels/research-link11-01.md:28` | touches D19.54: compare before folding in |
| KCD6 | `chain-inbox/2026-12-04-queue-labels/research-link11-01.md:29` | touches C12.3: compare before folding in |
| KCD7 | `chain-inbox/2026-12-04-queue-labels/research-link11-01.md:30` | touches D16.23: compare before folding in |
| KCD9 | `chain-inbox/2026-12-04-queue-labels/research-link11-01.md:32` | touches D12.48, L12.9: compare before folding in |
| KCD10 | `chain-inbox/2026-12-04-queue-labels/research-link11-01.md:33` | touches D3.8: compare before folding in |
| KCD11 | `chain-inbox/2026-12-04-queue-labels/research-link11-01.md:34` | touches D18.44, D3.12: compare before folding in |
| KCD12 | `chain-inbox/2026-12-04-queue-labels/research-link11-01.md:35` | touches D11.35: compare before folding in |
| KCD14 | `chain-inbox/2026-12-04-queue-labels/research-link11-01.md:37` | touches D3.11, D7.23: compare before folding in |
| KCD15 | `chain-inbox/2026-12-04-queue-labels/research-link11-01.md:38` | touches C10.1: compare before folding in |
| KCD16 | `chain-inbox/2026-12-04-queue-labels/research-link11-01.md:39` | touches D3.9: compare before folding in |
| KCD17 | `chain-inbox/2026-12-04-queue-labels/research-link11-01.md:40` | touches D3.4: compare before folding in |
| KCD18 | `chain-inbox/2026-12-04-queue-labels/research-link11-01.md:41` | touches D7.23: compare before folding in |
| KCD19 | `chain-inbox/2026-12-04-queue-labels/research-link11-01.md:42` | touches D18.37: compare before folding in |
| KCD20 | `chain-inbox/2026-12-04-queue-labels/research-link11-01.md:43` | touches D12.10, D12.12: compare before folding in |
| KCD21 | `chain-inbox/2026-12-04-queue-labels/research-link11-01.md:44` | touches D12.46: compare before folding in |
| KCD22 | `chain-inbox/2026-12-04-queue-labels/research-link11-01.md:45` | touches C3.5, D12.11: compare before folding in |
| KCD23 | `chain-inbox/2026-12-04-queue-labels/research-link11-01.md:46` | touches D11.44, L11.24: compare before folding in |
| KCD24 | `chain-inbox/2026-12-04-queue-labels/research-link11-01.md:47` | touches D11.44, S11.4: compare before folding in |
| KCD28 | `chain-inbox/2026-12-04-queue-labels/research-link11-01.md:51` | touches D18.25, S18.9: compare before folding in |
| KED1 | `chain-inbox/2026-12-04-queue-labels/research-link12.md:23` | touches D12.7: compare before folding in |
| KED4 | `chain-inbox/2026-12-04-queue-labels/research-link12.md:26` | touches C3.5, D12.26: compare before folding in |
| KED5 | `chain-inbox/2026-12-04-queue-labels/research-link12.md:27` | touches L12.9: compare before folding in |
| KED6 | `chain-inbox/2026-12-04-queue-labels/research-link12.md:28` | touches D3.10: compare before folding in |
| KED7 | `chain-inbox/2026-12-04-queue-labels/research-link12.md:29` | touches D3.4: compare before folding in |
| KED8 | `chain-inbox/2026-12-04-queue-labels/research-link12.md:30` | touches L3.15: compare before folding in |
| KED9 | `chain-inbox/2026-12-04-queue-labels/research-link12.md:31` | touches D18.34, D3.12: compare before folding in |
| KED10 | `chain-inbox/2026-12-04-queue-labels/research-link12.md:32` | touches C3.5, L3.15: compare before folding in |
| KED11 | `chain-inbox/2026-12-04-queue-labels/research-link12.md:33` | touches D3.12: compare before folding in |
| KED12 | `chain-inbox/2026-12-04-queue-labels/research-link12.md:34` | touches D7.33, L3.26: compare before folding in |
| KED13 | `chain-inbox/2026-12-04-queue-labels/research-link12.md:35` | touches D3.17: compare before folding in |
| KED16 | `chain-inbox/2026-12-04-queue-labels/research-link12.md:38` | touches D16.5: compare before folding in |
| UXD1 | `chain-inbox/2026-12-04-queue-labels/research-link13-01.md:29` | touches D13.42: compare before folding in |
| UXD3 | `chain-inbox/2026-12-04-queue-labels/research-link13-01.md:31` | touches D13.42: compare before folding in |
| UXD4 | `chain-inbox/2026-12-04-queue-labels/research-link13-01.md:32` | touches D2.9: compare before folding in |
| UXD6 | `chain-inbox/2026-12-04-queue-labels/research-link13-01.md:34` | touches D13.18: compare before folding in |
| UXD8 | `chain-inbox/2026-12-04-queue-labels/research-link13-01.md:36` | touches D13.18: compare before folding in |
| UXD10 | `chain-inbox/2026-12-04-queue-labels/research-link13-01.md:38` | touches D2.22, D2.3: compare before folding in |
| UXD11 | `chain-inbox/2026-12-04-queue-labels/research-link13-01.md:39` | touches D2.2: compare before folding in |
| UXD12 | `chain-inbox/2026-12-04-queue-labels/research-link13-01.md:40` | touches D2.9: compare before folding in |
| UYD1 | `chain-inbox/2026-12-04-queue-labels/research-link13-02.md:28` | touches D13.31: compare before folding in |
| UYD2 | `chain-inbox/2026-12-04-queue-labels/research-link13-02.md:29` | touches D10.20, D13.23: compare before folding in |
| UYD3 | `chain-inbox/2026-12-04-queue-labels/research-link13-02.md:30` | touches D13.42: compare before folding in |
| UYD5 | `chain-inbox/2026-12-04-queue-labels/research-link13-02.md:32` | touches D13.35: compare before folding in |
| UYD7 | `chain-inbox/2026-12-04-queue-labels/research-link13-02.md:34` | touches D1.14: compare before folding in |
| KHD1 | `chain-inbox/2026-12-04-queue-labels/research-link16-01.md:21` | touches D19.45, D2.2: compare before folding in |
| KHD2 | `chain-inbox/2026-12-04-queue-labels/research-link16-01.md:22` | touches D2.2, D2.4: compare before folding in |
| KHD3 | `chain-inbox/2026-12-04-queue-labels/research-link16-01.md:23` | touches D2.23: compare before folding in |
| KDD1 | `chain-inbox/2026-12-04-queue-labels/research-link18.md:24` | touches D3.5: compare before folding in |
| KDD2 | `chain-inbox/2026-12-04-queue-labels/research-link18.md:25` | touches D3.5: compare before folding in |
| KDD3 | `chain-inbox/2026-12-04-queue-labels/research-link18.md:26` | names lines that no longer stand: B4.10; touches B4.10: compare before folding in |
| KDD4 | `chain-inbox/2026-12-04-queue-labels/research-link18.md:27` | touches D18.10: compare before folding in |
| KDD5 | `chain-inbox/2026-12-04-queue-labels/research-link18.md:28` | touches D3.5: compare before folding in |
| KDD6 | `chain-inbox/2026-12-04-queue-labels/research-link18.md:29` | touches D3.5: compare before folding in |
| KDD7 | `chain-inbox/2026-12-04-queue-labels/research-link18.md:30` | touches D4.32: compare before folding in |
| KDD8 | `chain-inbox/2026-12-04-queue-labels/research-link18.md:31` | touches D3.11, L3.18: compare before folding in |
| KDD9 | `chain-inbox/2026-12-04-queue-labels/research-link18.md:32` | touches D3.12: compare before folding in |
| KDD10 | `chain-inbox/2026-12-04-queue-labels/research-link18.md:33` | touches C3.7: compare before folding in |
| KDD11 | `chain-inbox/2026-12-04-queue-labels/research-link18.md:34` | touches D2.16: compare before folding in |
| KDD12 | `chain-inbox/2026-12-04-queue-labels/research-link18.md:35` | touches D18.27, D18.41: compare before folding in |
| KDD13 | `chain-inbox/2026-12-04-queue-labels/research-link18.md:36` | touches D3.10, D3.4: compare before folding in |
| KDD14 | `chain-inbox/2026-12-04-queue-labels/research-link18.md:37` | touches D3.12: compare before folding in |
| KDD16 | `chain-inbox/2026-12-04-queue-labels/research-link18.md:39` | touches D2.16: compare before folding in |
| KDD17 | `chain-inbox/2026-12-04-queue-labels/research-link18.md:40` | touches L3.15: compare before folding in |
| KDD18 | `chain-inbox/2026-12-04-queue-labels/research-link18.md:41` | touches D18.25: compare before folding in |
| KDD20 | `chain-inbox/2026-12-04-queue-labels/research-link18.md:43` | touches D3.21, L7.8: compare before folding in |
| KDD22 | `chain-inbox/2026-12-04-queue-labels/research-link18.md:45` | touches D3.20, D7.2: compare before folding in |
| KDD23 | `chain-inbox/2026-12-04-queue-labels/research-link18.md:46` | names lines that no longer stand: B4.10; touches B4.10: compare before folding in |
| KDD25 | `chain-inbox/2026-12-04-queue-labels/research-link18.md:48` | touches D3.12: compare before folding in |
| KDD26 | `chain-inbox/2026-12-04-queue-labels/research-link18.md:49` | touches D7.33: compare before folding in |
| KGD1 | `chain-inbox/2026-12-04-queue-labels/research-link19.md:22` | touches D19.31, D19.33: compare before folding in |
| KGD2 | `chain-inbox/2026-12-04-queue-labels/research-link19.md:23` | touches D1.20, S17.33: compare before folding in |
| KGD3 | `chain-inbox/2026-12-04-queue-labels/research-link19.md:24` | touches D1.18: compare before folding in |
| KGD4 | `chain-inbox/2026-12-04-queue-labels/research-link19.md:25` | touches D19.33: compare before folding in |
| KGD5 | `chain-inbox/2026-12-04-queue-labels/research-link19.md:26` | touches D19.37, S19.8: compare before folding in |
| KGD6 | `chain-inbox/2026-12-04-queue-labels/research-link19.md:27` | touches D1.5, D19.52: compare before folding in |
| KGD7 | `chain-inbox/2026-12-04-queue-labels/research-link19.md:28` | touches D1.5: compare before folding in |
| KGD8 | `chain-inbox/2026-12-04-queue-labels/research-link19.md:29` | touches D19.13: compare before folding in |
| KGD9 | `chain-inbox/2026-12-04-queue-labels/research-link19.md:30` | touches C19.6, C7.1, C7.3, C7.4: compare before folding in |
| UZD1 | `chain-inbox/2026-12-04-queue-labels/research-link2.md:34` | touches D1.2, D1.3: compare before folding in |
| UZD2 | `chain-inbox/2026-12-04-queue-labels/research-link2.md:35` | touches D1.17: compare before folding in |
| UZD3 | `chain-inbox/2026-12-04-queue-labels/research-link2.md:36` | touches D1.2, D13.21: compare before folding in |
| UZD4 | `chain-inbox/2026-12-04-queue-labels/research-link2.md:37` | touches D2.2, D2.8: compare before folding in |
| UZD5 | `chain-inbox/2026-12-04-queue-labels/research-link2.md:38` | touches D1.17: compare before folding in |
| UZD6 | `chain-inbox/2026-12-04-queue-labels/research-link2.md:39` | touches D1.17: compare before folding in |
| UZD7 | `chain-inbox/2026-12-04-queue-labels/research-link2.md:40` | touches D2.11: compare before folding in |
| UZD8 | `chain-inbox/2026-12-04-queue-labels/research-link2.md:41` | touches D2.1, L2.1: compare before folding in |
| UZD10 | `chain-inbox/2026-12-04-queue-labels/research-link2.md:43` | touches D2.11: compare before folding in |
| UZD11 | `chain-inbox/2026-12-04-queue-labels/research-link2.md:44` | touches D2.11, D2.8: compare before folding in |
| UZD12 | `chain-inbox/2026-12-04-queue-labels/research-link2.md:45` | touches D2.2: compare before folding in |
| UZD13 | `chain-inbox/2026-12-04-queue-labels/research-link2.md:46` | touches D12.3, D2.2: compare before folding in |
| UZD14 | `chain-inbox/2026-12-04-queue-labels/research-link2.md:47` | touches D2.2: compare before folding in |
| UZD15 | `chain-inbox/2026-12-04-queue-labels/research-link2.md:48` | touches D4.23: compare before folding in |
| UZD16 | `chain-inbox/2026-12-04-queue-labels/research-link2.md:49` | touches D4.23: compare before folding in |
| UZD17 | `chain-inbox/2026-12-04-queue-labels/research-link2.md:50` | touches D1.18, D2.21: compare before folding in |
| UZD18 | `chain-inbox/2026-12-04-queue-labels/research-link2.md:51` | touches D2.4: compare before folding in |
| UZD19 | `chain-inbox/2026-12-04-queue-labels/research-link2.md:52` | touches D2.4, L2.6: compare before folding in |
| UZD20 | `chain-inbox/2026-12-04-queue-labels/research-link2.md:53` | touches D2.4, L2.6: compare before folding in |
| UZD21 | `chain-inbox/2026-12-04-queue-labels/research-link2.md:54` | touches D2.14: compare before folding in |
| UZD22 | `chain-inbox/2026-12-04-queue-labels/research-link2.md:55` | touches L2.7: compare before folding in |
| UZD23 | `chain-inbox/2026-12-04-queue-labels/research-link2.md:56` | touches L2.7: compare before folding in |
| UZD24 | `chain-inbox/2026-12-04-queue-labels/research-link2.md:57` | touches D2.14: compare before folding in |
| UZD25 | `chain-inbox/2026-12-04-queue-labels/research-link2.md:58` | touches D3.4: compare before folding in |
| UZD26 | `chain-inbox/2026-12-04-queue-labels/research-link2.md:59` | touches D2.21: compare before folding in |
| UZD27 | `chain-inbox/2026-12-04-queue-labels/research-link2.md:60` | touches D2.29, L2.10: compare before folding in |
| UZD29 | `chain-inbox/2026-12-04-queue-labels/research-link2.md:62` | touches D2.15: compare before folding in |
| UZD30 | `chain-inbox/2026-12-04-queue-labels/research-link2.md:63` | touches D2.15, D3.5: compare before folding in |
| UZD31 | `chain-inbox/2026-12-04-queue-labels/research-link2.md:64` | touches D3.5: compare before folding in |
| UZD32 | `chain-inbox/2026-12-04-queue-labels/research-link2.md:65` | touches D2.15, D3.5: compare before folding in |
| UZD33 | `chain-inbox/2026-12-04-queue-labels/research-link2.md:66` | touches D1.17, D2.11: compare before folding in |
| UZD34 | `chain-inbox/2026-12-04-queue-labels/research-link2.md:67` | touches D2.2: compare before folding in |
| KJD1 | `chain-inbox/2026-12-04-queue-labels/research-link3.md:19` | touches D1.12: compare before folding in |
| KJD2 | `chain-inbox/2026-12-04-queue-labels/research-link3.md:20` | touches D3.21, D3.22: compare before folding in |
| KJD3 | `chain-inbox/2026-12-04-queue-labels/research-link3.md:21` | touches D18.3, D3.4: compare before folding in |
| KJD4 | `chain-inbox/2026-12-04-queue-labels/research-link3.md:22` | touches C7.1, C7.6, C7.8: compare before folding in |
| KKD1 | `chain-inbox/2026-12-04-queue-labels/research-link4.md:19` | touches D4.23: compare before folding in |
| KKD2 | `chain-inbox/2026-12-04-queue-labels/research-link4.md:20` | touches D18.37, D4.23: compare before folding in |
| KKD3 | `chain-inbox/2026-12-04-queue-labels/research-link4.md:21` | touches B4.6: compare before folding in |
| KKD4 | `chain-inbox/2026-12-04-queue-labels/research-link4.md:22` | touches D3.18, L3.16: compare before folding in |
| KKD5 | `chain-inbox/2026-12-04-queue-labels/research-link4.md:23` | touches D3.18: compare before folding in |
| KLD1 | `chain-inbox/2026-12-04-queue-labels/research-link5-01.md:19` | touches D5.19: compare before folding in |
| KLD2 | `chain-inbox/2026-12-04-queue-labels/research-link5-01.md:20` | touches D3.10, D3.20: compare before folding in |
| KLD3 | `chain-inbox/2026-12-04-queue-labels/research-link5-01.md:21` | no link named; touches D11.7: compare before folding in |
| KMD1 | `chain-inbox/2026-12-04-queue-labels/research-link8.md:19` | touches D8.10, D8.9: compare before folding in |
| KMD2 | `chain-inbox/2026-12-04-queue-labels/research-link8.md:20` | touches D1.12: compare before folding in |
| KMD3 | `chain-inbox/2026-12-04-queue-labels/research-link8.md:21` | touches D1.16: compare before folding in |
| KMD4 | `chain-inbox/2026-12-04-queue-labels/research-link8.md:22` | touches D1.16: compare before folding in |
| KMD5 | `chain-inbox/2026-12-04-queue-labels/research-link8.md:23` | touches C17.7, D1.9: compare before folding in |
| KMD6 | `chain-inbox/2026-12-04-queue-labels/research-link8.md:24` | touches D1.3: compare before folding in |
| NFD1 | `chain-inbox/2026-12-04-queue-labels/research-memory-maps-link10-01.md:24` | touches D7.23: compare before folding in |
| NFD3 | `chain-inbox/2026-12-04-queue-labels/research-memory-maps-link10-01.md:26` | touches D10.6: compare before folding in |
| NGD2 | `chain-inbox/2026-12-04-queue-labels/research-memory-maps-link3-01.md:18` | touches D10.53: compare before folding in |
| KAD1 | `chain-inbox/2026-12-04-queue-labels/research-nolink.md:31` | touches D4.5: compare before folding in |
| KAD2 | `chain-inbox/2026-12-04-queue-labels/research-nolink.md:32` | touches D3.18: compare before folding in |
| KWD1 | `chain-inbox/2026-12-04-queue-labels/research-objects-link10.md:18` | touches D11.13, D11.14: compare before folding in |
| KWD2 | `chain-inbox/2026-12-04-queue-labels/research-objects-link10.md:19` | touches C5.13, D10.51: compare before folding in |
| KWD3 | `chain-inbox/2026-12-04-queue-labels/research-objects-link10.md:20` | touches D3.10: compare before folding in |
| KWD4 | `chain-inbox/2026-12-04-queue-labels/research-objects-link10.md:21` | touches D18.26: compare before folding in |
| KWD5 | `chain-inbox/2026-12-04-queue-labels/research-objects-link10.md:22` | touches D5.47: compare before folding in |
| KWD6 | `chain-inbox/2026-12-04-queue-labels/research-objects-link10.md:23` | touches D6.4: compare before folding in |
| KTD1 | `chain-inbox/2026-12-04-queue-labels/research-objects-link11.md:27` | touches D6.5, S18.6: compare before folding in |
| KTD2 | `chain-inbox/2026-12-04-queue-labels/research-objects-link11.md:28` | touches D6.13, D6.5: compare before folding in |
| KTD3 | `chain-inbox/2026-12-04-queue-labels/research-objects-link11.md:29` | touches D6.13: compare before folding in |
| KTD4 | `chain-inbox/2026-12-04-queue-labels/research-objects-link11.md:30` | touches D6.15: compare before folding in |
| KTD5 | `chain-inbox/2026-12-04-queue-labels/research-objects-link11.md:31` | touches D6.15, D6.5: compare before folding in |
| KTD6 | `chain-inbox/2026-12-04-queue-labels/research-objects-link11.md:32` | touches D6.16: compare before folding in |
| KTD7 | `chain-inbox/2026-12-04-queue-labels/research-objects-link11.md:33` | touches D6.2: compare before folding in |
| KTD8 | `chain-inbox/2026-12-04-queue-labels/research-objects-link11.md:34` | touches D6.2: compare before folding in |
| KTD11 | `chain-inbox/2026-12-04-queue-labels/research-objects-link11.md:37` | touches D6.16: compare before folding in |
| KTD12 | `chain-inbox/2026-12-04-queue-labels/research-objects-link11.md:38` | touches D6.16, D6.4: compare before folding in |
| KTD16 | `chain-inbox/2026-12-04-queue-labels/research-objects-link11.md:42` | touches D6.16: compare before folding in |
| KTD17 | `chain-inbox/2026-12-04-queue-labels/research-objects-link11.md:43` | touches D6.16: compare before folding in |
| KTD19 | `chain-inbox/2026-12-04-queue-labels/research-objects-link11.md:45` | touches D6.16: compare before folding in |
| KTD21 | `chain-inbox/2026-12-04-queue-labels/research-objects-link11.md:47` | touches D6.16: compare before folding in |
| KXD1 | `chain-inbox/2026-12-04-queue-labels/research-objects-link12.md:18` | touches D6.30: compare before folding in |
| KXD2 | `chain-inbox/2026-12-04-queue-labels/research-objects-link12.md:19` | touches D6.6: compare before folding in |
| KXD3 | `chain-inbox/2026-12-04-queue-labels/research-objects-link12.md:20` | touches D6.16, D6.30: compare before folding in |
| KXD4 | `chain-inbox/2026-12-04-queue-labels/research-objects-link12.md:21` | touches D12.1, D18.18: compare before folding in |
| KVD1 | `chain-inbox/2026-12-04-queue-labels/research-objects-link17.md:20` | touches D7.3: compare before folding in |
| KVD2 | `chain-inbox/2026-12-04-queue-labels/research-objects-link17.md:21` | touches D18.12: compare before folding in |
| KVD3 | `chain-inbox/2026-12-04-queue-labels/research-objects-link17.md:22` | touches D18.12: compare before folding in |
| KVD8 | `chain-inbox/2026-12-04-queue-labels/research-objects-link17.md:27` | touches D6.11: compare before folding in |
| KVD10 | `chain-inbox/2026-12-04-queue-labels/research-objects-link17.md:29` | touches D6.18: compare before folding in |
| KVD12 | `chain-inbox/2026-12-04-queue-labels/research-objects-link17.md:31` | touches D6.22: compare before folding in |
| KUD1 | `chain-inbox/2026-12-04-queue-labels/research-objects-link18.md:21` | touches D18.4: compare before folding in |
| KUD2 | `chain-inbox/2026-12-04-queue-labels/research-objects-link18.md:22` | touches C18.3: compare before folding in |
| KUD3 | `chain-inbox/2026-12-04-queue-labels/research-objects-link18.md:23` | touches D3.21: compare before folding in |
| KUD4 | `chain-inbox/2026-12-04-queue-labels/research-objects-link18.md:24` | touches C18.3: compare before folding in |
| KUD8 | `chain-inbox/2026-12-04-queue-labels/research-objects-link18.md:28` | touches D6.6: compare before folding in |
| KRD1 | `chain-inbox/2026-12-04-queue-labels/research-objects-link3-01.md:27` | touches D18.34: compare before folding in |
| KRD3 | `chain-inbox/2026-12-04-queue-labels/research-objects-link3-01.md:29` | touches D6.16: compare before folding in |
| KRD4 | `chain-inbox/2026-12-04-queue-labels/research-objects-link3-01.md:30` | touches D6.22: compare before folding in |
| KRD8 | `chain-inbox/2026-12-04-queue-labels/research-objects-link3-01.md:34` | touches D6.22: compare before folding in |
| KRD9 | `chain-inbox/2026-12-04-queue-labels/research-objects-link3-01.md:35` | touches D6.16: compare before folding in |
| KRD10 | `chain-inbox/2026-12-04-queue-labels/research-objects-link3-01.md:36` | touches D6.16: compare before folding in |
| KRD11 | `chain-inbox/2026-12-04-queue-labels/research-objects-link3-01.md:37` | touches D6.16: compare before folding in |
| KRD12 | `chain-inbox/2026-12-04-queue-labels/research-objects-link3-01.md:38` | touches D6.13: compare before folding in |
| KRD16 | `chain-inbox/2026-12-04-queue-labels/research-objects-link3-01.md:42` | touches D3.11: compare before folding in |
| KRD17 | `chain-inbox/2026-12-04-queue-labels/research-objects-link3-01.md:43` | touches D7.11: compare before folding in |
| KRD18 | `chain-inbox/2026-12-04-queue-labels/research-objects-link3-01.md:44` | touches D6.2: compare before folding in |
| KSD1 | `chain-inbox/2026-12-04-queue-labels/research-objects-link3-02.md:26` | touches C6.1, D18.3: compare before folding in |
| KSD2 | `chain-inbox/2026-12-04-queue-labels/research-objects-link3-02.md:27` | touches D18.3: compare before folding in |
| KSD3 | `chain-inbox/2026-12-04-queue-labels/research-objects-link3-02.md:28` | touches D6.22: compare before folding in |
| KSD4 | `chain-inbox/2026-12-04-queue-labels/research-objects-link3-02.md:29` | touches D7.11: compare before folding in |
| KSD5 | `chain-inbox/2026-12-04-queue-labels/research-objects-link3-02.md:30` | touches D6.20: compare before folding in |
| KPD1 | `chain-inbox/2026-12-04-queue-labels/research-objects-link6-01.md:27` | touches D18.3: compare before folding in |
| KPD2 | `chain-inbox/2026-12-04-queue-labels/research-objects-link6-01.md:28` | touches D6.32: compare before folding in |
| KPD3 | `chain-inbox/2026-12-04-queue-labels/research-objects-link6-01.md:29` | touches D6.13: compare before folding in |
| KPD5 | `chain-inbox/2026-12-04-queue-labels/research-objects-link6-01.md:31` | touches D6.13: compare before folding in |
| KPD8 | `chain-inbox/2026-12-04-queue-labels/research-objects-link6-01.md:34` | touches D3.11: compare before folding in |
| KPD11 | `chain-inbox/2026-12-04-queue-labels/research-objects-link6-01.md:37` | touches D6.2: compare before folding in |
| KPD12 | `chain-inbox/2026-12-04-queue-labels/research-objects-link6-01.md:38` | touches D6.16: compare before folding in |
| KPD13 | `chain-inbox/2026-12-04-queue-labels/research-objects-link6-01.md:39` | touches D6.16: compare before folding in |
| KPD14 | `chain-inbox/2026-12-04-queue-labels/research-objects-link6-01.md:40` | touches D6.16: compare before folding in |
| KPD15 | `chain-inbox/2026-12-04-queue-labels/research-objects-link6-01.md:41` | touches S18.8: compare before folding in |
| KPD16 | `chain-inbox/2026-12-04-queue-labels/research-objects-link6-01.md:42` | touches S18.8: compare before folding in |
| KPD19 | `chain-inbox/2026-12-04-queue-labels/research-objects-link6-01.md:45` | touches D6.28: compare before folding in |
| KQD1 | `chain-inbox/2026-12-04-queue-labels/research-objects-link6-02.md:27` | touches D6.16: compare before folding in |
| KQD2 | `chain-inbox/2026-12-04-queue-labels/research-objects-link6-02.md:28` | touches D6.16: compare before folding in |
| KQD3 | `chain-inbox/2026-12-04-queue-labels/research-objects-link6-02.md:29` | touches D6.16: compare before folding in |
| KQD4 | `chain-inbox/2026-12-04-queue-labels/research-objects-link6-02.md:30` | touches D6.16: compare before folding in |
| KQD5 | `chain-inbox/2026-12-04-queue-labels/research-objects-link6-02.md:31` | touches L11.24: compare before folding in |
| KQD6 | `chain-inbox/2026-12-04-queue-labels/research-objects-link6-02.md:32` | touches D6.5: compare before folding in |
| KQD9 | `chain-inbox/2026-12-04-queue-labels/research-objects-link6-02.md:35` | touches D6.2, D6.21: compare before folding in |
| KQD11 | `chain-inbox/2026-12-04-queue-labels/research-objects-link6-02.md:37` | touches D6.11, D6.22: compare before folding in |
| KQD12 | `chain-inbox/2026-12-04-queue-labels/research-objects-link6-02.md:38` | touches D6.16: compare before folding in |
| KQD14 | `chain-inbox/2026-12-04-queue-labels/research-objects-link6-02.md:40` | touches D18.3: compare before folding in |
| KYD1 | `chain-inbox/2026-12-04-queue-labels/research-objects-link7.md:17` | touches C7.1, D3.8: compare before folding in |
| KYD2 | `chain-inbox/2026-12-04-queue-labels/research-objects-link7.md:18` | touches L3.25: compare before folding in |
| NSD1 | `chain-inbox/2026-12-04-queue-labels/research-pool-link10.md:17` | touches C10.1, D10.4: compare before folding in |
| NSD2 | `chain-inbox/2026-12-04-queue-labels/research-pool-link10.md:18` | touches D8.10, D8.24, D8.9: compare before folding in |
| NSD6 | `chain-inbox/2026-12-04-queue-labels/research-pool-link10.md:22` | touches D19.26: compare before folding in |
| NTD1 | `chain-inbox/2026-12-04-queue-labels/research-pool-link18.md:17` | touches D18.3, L3.23: compare before folding in |
| LDD2 | `chain-inbox/2026-12-04-queue-labels/research-stale-fixed-ready.md:20` | touches D12.60: compare before folding in |
| JZD1 | `chain-inbox/2026-12-04-queue-labels/research-turnip-adreno830-link10.md:17` | touches C10.3: compare before folding in |
| JXD1 | `chain-inbox/2026-12-04-queue-labels/research-turnip-adreno830-link12-01.md:23` | touches L12.6: compare before folding in |
| JXD2 | `chain-inbox/2026-12-04-queue-labels/research-turnip-adreno830-link12-01.md:24` | touches D12.72, D15.22: compare before folding in |
| JGD1 | `chain-inbox/2026-12-04-queue-labels/research-upstream-dxvk-link14-07.md:27` | touches D14.37, S14.6: compare before folding in |
| JGD2 | `chain-inbox/2026-12-04-queue-labels/research-upstream-dxvk-link14-07.md:28` | names lines that no longer stand: B14.9; touches B14.9, D14.7: compare before folding in |
| JGD8 | `chain-inbox/2026-12-04-queue-labels/research-upstream-dxvk-link14-07.md:34` | touches D14.30: compare before folding in |
| JGD9 | `chain-inbox/2026-12-04-queue-labels/research-upstream-dxvk-link14-07.md:35` | touches D14.30: compare before folding in |
| JHD3 | `chain-inbox/2026-12-04-queue-labels/research-upstream-dxvk-link14-08.md:29` | touches D14.3: compare before folding in |
| NHD1 | `chain-inbox/2026-12-04-queue-labels/research-vulkan-link11-04.md:21` | touches D13.15, D15.26: compare before folding in |
| NHD2 | `chain-inbox/2026-12-04-queue-labels/research-vulkan-link11-04.md:22` | touches B10.6, D10.34, M10.15: compare before folding in |
| NLD1 | `chain-inbox/2026-12-04-queue-labels/research-vulkan-link13-01.md:17` | touches D13.16: compare before folding in |
| NMD1 | `chain-inbox/2026-12-04-queue-labels/research-vulkan-link14-01.md:17` | touches D11.26: compare before folding in |
| SD2 | `chain-inbox/2026-12-04-sonnet-max-research-village-encoder/README.md:16` | touches L11.3: compare before folding in |
| SD8 | `chain-inbox/2026-12-04-sonnet-max-research-village-encoder/README.md:22` | touches D10.51: compare before folding in |
| SD10 | `chain-inbox/2026-12-04-sonnet-max-research-village-encoder/README.md:24` | touches D10.51, D5.49, O10.9: compare before folding in |
| UD1 | `chain-inbox/2026-12-04-upstream-check-and-fixes/README.md:13` | no link named; touches D18.46, L18.7: compare before folding in |
| UD2 | `chain-inbox/2026-12-04-upstream-check-and-fixes/README.md:14` | names lines that no longer stand: B18.8; no link named; touches B18.8, D18.47: compare before folding in |
| UD3 | `chain-inbox/2026-12-04-upstream-check-and-fixes/README.md:15` | no link named; touches D18.24: compare before folding in |
| UD4 | `chain-inbox/2026-12-04-upstream-check-and-fixes/README.md:16` | names lines that no longer stand: B18.8; touches B18.8, C6.1: compare before folding in |
| UD7 | `chain-inbox/2026-12-04-upstream-check-and-fixes/README.md:19` | no link named; touches D13.36, D13.38, L13.10: compare before folding in |
| UD8 | `chain-inbox/2026-12-04-upstream-check-and-fixes/README.md:20` | no link named; touches D14.38: compare before folding in |
| UD9 | `chain-inbox/2026-12-04-upstream-check-and-fixes/README.md:21` | no link named; touches B8.3: compare before folding in |
| UD10 | `chain-inbox/2026-12-04-upstream-check-and-fixes/README.md:22` | touches C14.5, D16.15: compare before folding in |
| UD11 | `chain-inbox/2026-12-04-upstream-check-and-fixes/README.md:23` | touches B8.3, C8.5, D8.17, D8.19: compare before folding in |
| UD12 | `chain-inbox/2026-12-04-upstream-check-and-fixes/README.md:24` | touches D12.66, D12.67, L12.4, L14.21, L15.13: compare before folding in |
| UD13 | `chain-inbox/2026-12-04-upstream-check-and-fixes/README.md:25` | no link named; touches O9.4: compare before folding in |
| UD14 | `chain-inbox/2026-12-04-upstream-check-and-fixes/README.md:26` | no link named; touches B11.1, C11.5: compare before folding in |
| ED1 | `chain-inbox/2026-12-05-exam/README.md:11` | touches D5.9: compare before folding in |
| ED3 | `chain-inbox/2026-12-05-exam/README.md:13` | touches D5.34: compare before folding in |
| ED5 | `chain-inbox/2026-12-05-exam/README.md:15` | touches D11.31: compare before folding in |
| ED9 | `chain-inbox/2026-12-05-exam/README.md:19` | touches D6.8: compare before folding in |
| ED10 | `chain-inbox/2026-12-05-exam/README.md:20` | touches C12.6, D12.33, D12.41: compare before folding in |
| ED11 | `chain-inbox/2026-12-05-exam/README.md:21` | touches D12.75: compare before folding in |
| ED12 | `chain-inbox/2026-12-05-exam/README.md:22` | touches D15.20: compare before folding in |
| ED13 | `chain-inbox/2026-12-05-exam/README.md:23` | touches D18.44, D5.29, O18.2: compare before folding in |
| ED14 | `chain-inbox/2026-12-05-exam/README.md:24` | touches O18.1: compare before folding in |
| ED17 | `chain-inbox/2026-12-05-exam/README.md:27` | touches D7.15: compare before folding in |
| ED18 | `chain-inbox/2026-12-05-exam/README.md:28` | touches D1.10, D1.9: compare before folding in |
| ED19 | `chain-inbox/2026-12-05-exam/README.md:29` | touches D17.21: compare before folding in |
| ED20 | `chain-inbox/2026-12-05-exam/README.md:30` | touches D13.23: compare before folding in |
| ED21 | `chain-inbox/2026-12-05-exam/README.md:31` | touches D13.17, D16.7: compare before folding in |
| ED22 | `chain-inbox/2026-12-05-exam/README.md:32` | touches S13.3: compare before folding in |
| ED23 | `chain-inbox/2026-12-05-exam/README.md:33` | touches D13.56, D7.7: compare before folding in |
| ED25 | `chain-inbox/2026-12-05-exam/README.md:35` | touches D7.5: compare before folding in |
| ED26 | `chain-inbox/2026-12-05-exam/README.md:36` | touches D14.17: compare before folding in |
| ED28 | `chain-inbox/2026-12-05-exam/README.md:38` | touches D15.10: compare before folding in |
| ED31 | `chain-inbox/2026-12-05-exam/README.md:41` | touches D18.30, D4.11: compare before folding in |
| ED36 | `chain-inbox/2026-12-05-exam/README.md:46` | touches D18.46: compare before folding in |
| ED37 | `chain-inbox/2026-12-05-exam/README.md:47` | touches D6.14: compare before folding in |
| ED38 | `chain-inbox/2026-12-05-exam/README.md:48` | touches D6.13, D6.5: compare before folding in |
| ED39 | `chain-inbox/2026-12-05-exam/README.md:49` | touches D6.19: compare before folding in |
| ED40 | `chain-inbox/2026-12-05-exam/README.md:50` | touches D18.14: compare before folding in |
| ED44 | `chain-inbox/2026-12-05-exam/README.md:54` | touches D5.48: compare before folding in |
| ED46 | `chain-inbox/2026-12-05-exam/README.md:56` | touches D16.26, M7.1: compare before folding in |
| ED47 | `chain-inbox/2026-12-05-exam/README.md:57` | touches D7.37, L7.11: compare before folding in |
| ED48 | `chain-inbox/2026-12-05-exam/README.md:58` | touches D5.52, D5.9: compare before folding in |
| ED53 | `chain-inbox/2026-12-05-exam/README.md:63` | touches D18.34, D5.12: compare before folding in |
| ED54 | `chain-inbox/2026-12-05-exam/README.md:64` | possible local clock time; touches C6.4, D6.26: compare before folding in |
| ED55 | `chain-inbox/2026-12-05-exam/README.md:65` | touches D14.42: compare before folding in |
| ED57 | `chain-inbox/2026-12-05-exam/README.md:67` | touches D18.39: compare before folding in |
| ED58 | `chain-inbox/2026-12-05-exam/README.md:68` | touches D18.2: compare before folding in |
| ED59 | `chain-inbox/2026-12-05-exam/README.md:69` | touches D19.14: compare before folding in |
| ED64 | `chain-inbox/2026-12-05-exam/README.md:74` | touches D7.14: compare before folding in |
| ED65 | `chain-inbox/2026-12-05-exam/README.md:75` | touches C7.6: compare before folding in |
| ED66 | `chain-inbox/2026-12-05-exam/README.md:76` | touches D7.14: compare before folding in |
| ED67 | `chain-inbox/2026-12-05-exam/README.md:77` | touches D7.36: compare before folding in |
| ED68 | `chain-inbox/2026-12-05-exam/README.md:78` | touches D10.32: compare before folding in |
| ED69 | `chain-inbox/2026-12-05-exam/README.md:79` | touches O9.11: compare before folding in |
| ED71 | `chain-inbox/2026-12-05-exam/README.md:81` | touches D10.11: compare before folding in |
| ED72 | `chain-inbox/2026-12-05-exam/README.md:82` | touches D5.13, D5.50: compare before folding in |
| XD4 | `chain-inbox/2026-12-05-expert-measurement-gaps/data.md:10` | touches D7.33: compare before folding in |
| XD6 | `chain-inbox/2026-12-05-expert-measurement-gaps/data.md:12` | touches D7.33: compare before folding in |
| XD7 | `chain-inbox/2026-12-05-expert-measurement-gaps/data.md:13` | touches D18.27: compare before folding in |
| XD11 | `chain-inbox/2026-12-05-expert-measurement-gaps/data.md:17` | touches C5.13: compare before folding in |
| XD16 | `chain-inbox/2026-12-05-expert-measurement-gaps/data.md:22` | touches D10.51: compare before folding in |
| XD24 | `chain-inbox/2026-12-05-expert-measurement-gaps/data.md:30` | touches D7.37: compare before folding in |
| XD25 | `chain-inbox/2026-12-05-expert-measurement-gaps/data.md:31` | touches D7.14: compare before folding in |
| XD26 | `chain-inbox/2026-12-05-expert-measurement-gaps/data.md:32` | touches D5.8: compare before folding in |
| XD27 | `chain-inbox/2026-12-05-expert-measurement-gaps/data.md:33` | touches D5.8: compare before folding in |
| FKD1 | `chain-inbox/2026-12-05-fold7-kernel-source/README.md:22` | touches O10.9: compare before folding in |
| FKD2 | `chain-inbox/2026-12-05-fold7-kernel-source/README.md:23` | touches D10.9: compare before folding in |
| FKD3 | `chain-inbox/2026-12-05-fold7-kernel-source/README.md:24` | touches D10.50, O10.9: compare before folding in |
| FKD4 | `chain-inbox/2026-12-05-fold7-kernel-source/README.md:25` | touches D10.51, O10.9: compare before folding in |
| FKD5 | `chain-inbox/2026-12-05-fold7-kernel-source/README.md:26` | touches C5.13, D10.51, L5.26: compare before folding in |
| FKD6 | `chain-inbox/2026-12-05-fold7-kernel-source/README.md:27` | touches D11.48, O11.10: compare before folding in |
| FKD8 | `chain-inbox/2026-12-05-fold7-kernel-source/README.md:29` | touches D11.48, D11.49, L5.26: compare before folding in |
| FKD10 | `chain-inbox/2026-12-05-fold7-kernel-source/README.md:31` | touches L5.26: compare before folding in |
| FKD11 | `chain-inbox/2026-12-05-fold7-kernel-source/README.md:32` | touches C11.5, O11.3: compare before folding in |
| FKD12 | `chain-inbox/2026-12-05-fold7-kernel-source/README.md:33` | touches D10.16, D10.17: compare before folding in |
| FKD16 | `chain-inbox/2026-12-05-fold7-kernel-source/README.md:37` | touches D11.10: compare before folding in |
| FKD17 | `chain-inbox/2026-12-05-fold7-kernel-source/README.md:38` | touches D10.30, L10.16, O10.1: compare before folding in |
| FKD18 | `chain-inbox/2026-12-05-fold7-kernel-source/README.md:39` | touches B10.4, D10.32, D10.33: compare before folding in |
| FKD21 | `chain-inbox/2026-12-05-fold7-kernel-source/README.md:42` | touches D11.10, D11.49: compare before folding in |
| BXD1 | `chain-inbox/2026-12-05-gemini-b-c-checked/README.md:48` | touches D14.1, D14.2: compare before folding in |
| BXD2 | `chain-inbox/2026-12-05-gemini-b-c-checked/README.md:49` | touches D14.2, D14.21: compare before folding in |
| BXD3 | `chain-inbox/2026-12-05-gemini-b-c-checked/README.md:50` | touches D14.2: compare before folding in |
| BXD4 | `chain-inbox/2026-12-05-gemini-b-c-checked/README.md:51` | touches D14.2: compare before folding in |
| BXD5 | `chain-inbox/2026-12-05-gemini-b-c-checked/README.md:52` | touches C14.2, D14.5: compare before folding in |
| BXD6 | `chain-inbox/2026-12-05-gemini-b-c-checked/README.md:53` | touches D14.4: compare before folding in |
| BXD7 | `chain-inbox/2026-12-05-gemini-b-c-checked/README.md:54` | touches C14.5, D14.21: compare before folding in |
| BXD8 | `chain-inbox/2026-12-05-gemini-b-c-checked/README.md:55` | touches D14.41: compare before folding in |
| BXD9 | `chain-inbox/2026-12-05-gemini-b-c-checked/README.md:56` | touches D14.10, L14.18: compare before folding in |
| BXD10 | `chain-inbox/2026-12-05-gemini-b-c-checked/README.md:57` | touches D14.15, D8.23: compare before folding in |
| BXD11 | `chain-inbox/2026-12-05-gemini-b-c-checked/README.md:58` | touches D14.30: compare before folding in |
| BXD12 | `chain-inbox/2026-12-05-gemini-b-c-checked/README.md:59` | touches D14.21, D14.22: compare before folding in |
| BXD13 | `chain-inbox/2026-12-05-gemini-b-c-checked/README.md:60` | touches D14.29, D14.42, D2.34: compare before folding in |
| BTD1 | `chain-inbox/2026-12-05-gemini-b-c-checked/README.md:61` | touches D15.16, L12.4: compare before folding in |
| BTD2 | `chain-inbox/2026-12-05-gemini-b-c-checked/README.md:62` | touches D8.27, L12.4: compare before folding in |
| BTD3 | `chain-inbox/2026-12-05-gemini-b-c-checked/README.md:63` | touches D12.9: compare before folding in |
| BTD4 | `chain-inbox/2026-12-05-gemini-b-c-checked/README.md:64` | touches C12.5, D12.22: compare before folding in |
| BTD5 | `chain-inbox/2026-12-05-gemini-b-c-checked/README.md:65` | touches D12.22, D15.17: compare before folding in |
| BTD6 | `chain-inbox/2026-12-05-gemini-b-c-checked/README.md:66` | touches D12.19, D15.20: compare before folding in |
| BTD7 | `chain-inbox/2026-12-05-gemini-b-c-checked/README.md:67` | touches D12.66, D12.69: compare before folding in |
| BTD8 | `chain-inbox/2026-12-05-gemini-b-c-checked/README.md:68` | touches D12.20, D12.59: compare before folding in |
| BTD9 | `chain-inbox/2026-12-05-gemini-b-c-checked/README.md:69` | touches D12.60: compare before folding in |
| BTD11 | `chain-inbox/2026-12-05-gemini-b-c-checked/README.md:71` | touches D17.44: compare before folding in |
| BTD12 | `chain-inbox/2026-12-05-gemini-b-c-checked/README.md:72` | touches L12.10: compare before folding in |
| BFD1 | `chain-inbox/2026-12-05-gemini-b-c-checked/README.md:73` | touches D16.35, D16.49: compare before folding in |
| BFD2 | `chain-inbox/2026-12-05-gemini-b-c-checked/README.md:74` | touches D16.10, D16.3, D16.50, D16.51: compare before folding in |
| BFD3 | `chain-inbox/2026-12-05-gemini-b-c-checked/README.md:75` | touches D17.21: compare before folding in |
| BFD4 | `chain-inbox/2026-12-05-gemini-b-c-checked/README.md:76` | touches D16.12, D17.21: compare before folding in |
| BFD5 | `chain-inbox/2026-12-05-gemini-b-c-checked/README.md:77` | touches D13.57, L13.14: compare before folding in |
| BFD6 | `chain-inbox/2026-12-05-gemini-b-c-checked/README.md:78` | touches D13.23, L13.13, L13.14: compare before folding in |
| BFD7 | `chain-inbox/2026-12-05-gemini-b-c-checked/README.md:79` | touches D13.18: compare before folding in |
| BFD8 | `chain-inbox/2026-12-05-gemini-b-c-checked/README.md:80` | touches D13.18: compare before folding in |
| BFD9 | `chain-inbox/2026-12-05-gemini-b-c-checked/README.md:81` | touches D13.17, M13.5: compare before folding in |
| BFD11 | `chain-inbox/2026-12-05-gemini-b-c-checked/README.md:83` | touches D13.53: compare before folding in |
| BBD1 | `chain-inbox/2026-12-05-gemini-b-c-checked/README.md:84` | touches D18.3: compare before folding in |
| BBD2 | `chain-inbox/2026-12-05-gemini-b-c-checked/README.md:85` | touches D7.33: compare before folding in |
| BBD3 | `chain-inbox/2026-12-05-gemini-b-c-checked/README.md:86` | touches D18.41: compare before folding in |
| BBD4 | `chain-inbox/2026-12-05-gemini-b-c-checked/README.md:87` | touches D7.33: compare before folding in |
| BBD7 | `chain-inbox/2026-12-05-gemini-b-c-checked/README.md:90` | touches D18.37: compare before folding in |
| BBD8 | `chain-inbox/2026-12-05-gemini-b-c-checked/README.md:91` | touches D18.3: compare before folding in |
| BBD9 | `chain-inbox/2026-12-05-gemini-b-c-checked/README.md:92` | touches D18.44: compare before folding in |
| BBD10 | `chain-inbox/2026-12-05-gemini-b-c-checked/README.md:93` | touches D7.33: compare before folding in |
| BGD1 | `chain-inbox/2026-12-05-gemini-b-c-checked/README.md:94` | touches D12.49, D12.50: compare before folding in |
| BGD2 | `chain-inbox/2026-12-05-gemini-b-c-checked/README.md:95` | touches D12.50: compare before folding in |
| BGD3 | `chain-inbox/2026-12-05-gemini-b-c-checked/README.md:96` | touches D12.50: compare before folding in |
| BGD4 | `chain-inbox/2026-12-05-gemini-b-c-checked/README.md:97` | touches D12.50, S12.14: compare before folding in |
| BGD5 | `chain-inbox/2026-12-05-gemini-b-c-checked/README.md:98` | touches D12.58: compare before folding in |
| BGD6 | `chain-inbox/2026-12-05-gemini-b-c-checked/README.md:99` | touches D12.58: compare before folding in |
| BGD7 | `chain-inbox/2026-12-05-gemini-b-c-checked/README.md:100` | touches S12.14: compare before folding in |
| BGD8 | `chain-inbox/2026-12-05-gemini-b-c-checked/README.md:101` | touches D12.51: compare before folding in |
| BGD9 | `chain-inbox/2026-12-05-gemini-b-c-checked/README.md:102` | touches O10.3: compare before folding in |
| BGD10 | `chain-inbox/2026-12-05-gemini-b-c-checked/README.md:103` | touches M12.13, O10.3: compare before folding in |
| BGD11 | `chain-inbox/2026-12-05-gemini-b-c-checked/README.md:104` | touches B12.1: compare before folding in |
| CPD1 | `chain-inbox/2026-12-05-kit-caps/README.md:11` | touches D5.43: compare before folding in |
| KD6 | `chain-inbox/2026-12-05-predictive-models/data.md:16` | touches L11.3: compare before folding in |
| TD1 | `chain-inbox/2026-12-05-probe-tiles/README.md:11` | no link named; touches C15.1, C15.5, L14.18, O12.1: compare before folding in |
| BWD1 | `chain-inbox/2026-12-05-wave-and-battery-tests/README.md:11` | touches L15.13, O12.1, O12.3, S15.5: compare before folding in |
| BWD2 | `chain-inbox/2026-12-05-wave-and-battery-tests/README.md:12` | no link named; touches D11.10, D11.49, L5.26: compare before folding in |
| BWD3 | `chain-inbox/2026-12-05-wave-and-battery-tests/README.md:13` | touches D7.37: compare before folding in |

## The judge's verdicts (AI, beside the checks above)

A language model graded 233 staged data lines on four questions (label, one fact, faithful to its source, against the chain), in runs where it first passed its golden set ([judge/REPORT.md](judge/REPORT.md)). 103 pass on all four; the 130 below have a fail or a 'cannot tell'. A verdict is advice for the owner's reading, not a check that blocks.

| ID | Where | Label | One fact | Faithful | Chain | Why (fails first) |
|---|---|---|---|---|---|---|
| RD1 | `chain-inbox/2026-12-04-fold7-runs/data.md:13` | cannot tell | fail | fail | fail | one fact: It combines skin thresholds, headroom thresholds, severity mappings, and a formula as separate claims.; faithful: The headroom values are rounded differently from the excerpt’s figures.; chain: The newer record says the light, moderate, and critical thresholds remain unread.; label: The excerpt lists HAL thresholds but does not identify the device or how the figures were obtained. |
| RD4 | `chain-inbox/2026-12-04-fold7-runs/data.md:16` | cannot tell | fail | cannot tell | cannot tell | one fact: It combines kernel, page-size, permission, game-mode, and library-presence findings.; label: No source excerpt identifies the device or origin of these figures.; faithful: No source excerpt is available to verify the claims.; chain: Candidates mention related GPU readings, but for another date or device. |
| RD5 | `chain-inbox/2026-12-04-fold7-runs/data.md:17` | cannot tell | fail | cannot tell | pass | one fact: It combines several memory quantities, a derived swap amount, and a permission result.; label: The excerpt contains memory readings but does not identify the device or how they were obtained.; faithful: The excerpt omits the claimed `/proc/swaps` permission result. |
| RD6 | `chain-inbox/2026-12-04-fold7-runs/data.md:18` | cannot tell | fail | cannot tell | pass | one fact: It combines an access error, a current reading, and several other battery measurements.; label: The excerpt gives battery readings but does not identify whose device they came from.; faithful: The current reading is present, but the excerpt is silent about the permission error. |
| RD7 | `chain-inbox/2026-12-04-fold7-runs/data.md:19` | pass | pass | pass | fail | chain: C5.12 says a restart empties swap, contradicting the recorded 4,706 MiB. |
| RD9 | `chain-inbox/2026-12-04-fold7-runs/data.md:26` | pass | pass | fail | cannot tell | faithful: The excerpt records an 832 MHz cap at headroom 0.78, outside the stated 900–967 MHz range.; chain: The related GPU-cap candidate is from a different run, date, and thermal condition. |
| RD11 | `chain-inbox/2026-12-04-fold7-runs/data.md:33` | pass | fail | cannot tell | cannot tell | one fact: It combines warm-up counts and times with a separate claim about missing log lines.; faithful: The excerpts show both prewarm times but do not establish whether the specified lines are absent from either full log.; chain: The conflicting unfinished-warm-up candidate refers to earlier dates, so it does not settle these runs. |
| RD12 | `chain-inbox/2026-12-04-fold7-runs/data.md:34` | pass | fail | fail | cannot tell | one fact: It combines current, voltage, power, temperature, and charger state.; faithful: The excerpt does not identify the charger as the owner's wall charger.; chain: A candidate reports a battery temperature on another phone during charging. |
| RD14 | `chain-inbox/2026-12-04-fold7-runs/data.md:36` | pass | fail | pass | cannot tell | one fact: It combines cooling, room temperature, current draw, and power.; chain: A candidate gives a charging temperature on another phone, not a comparable post-unplug reading. |
| RD16 | `chain-inbox/2026-12-04-fold7-runs/data.md:38` | pass | fail | pass | cannot tell | one fact: It combines separate skin, headroom, battery, and room measurements.; chain: Candidates touch headroom or battery readings under different dates or conditions. |
| RD20 | `chain-inbox/2026-12-04-fold7-runs/data.md:47` | cannot tell | fail | fail | cannot tell | one fact: It combines status, headroom, GPU cap, and CPU cap claims.; faithful: The excerpt records a 1,100 MHz GPU cap, exceeding the claimed 1,050 MHz maximum.; label: The excerpt identifies a run log but not whose device produced it.; chain: Candidates discuss CPU or GPU caps from other dates or conditions. |
| RD21 | `chain-inbox/2026-12-04-fold7-runs/data.md:48` | cannot tell | fail | cannot tell | cannot tell | one fact: FPS, GPU time, and host CPU time are separate quantities that could each stand as a line.; label: The excerpt shows run-log readings but does not identify the device or tie them to the owner's phone.; faithful: The excerpt does not identify Link's house or substantiate the stated median.; chain: The closest house comparison is on another device, so it neither confirms nor contradicts thi |
| RD22 | `chain-inbox/2026-12-04-fold7-runs/data.md:49` | cannot tell | fail | fail | pass | one fact: FPS, draw count, GPU time, and host CPU time are separate quantities that could each stand as a line.; faithful: The excerpt gives 76.0 ms at 660 MHz, not 734 MHz; it also does not identify the porch setting.; label: The excerpt shows run-log readings but does not identify the device or tie them to the owner's phone. |
| RD23 | `chain-inbox/2026-12-04-fold7-runs/data.md:50` | cannot tell | fail | cannot tell | pass | one fact: The play-window state and title-screen state are two separate findings.; label: The excerpt shows run-log readings but does not identify the device or tie them to the owner's phone.; faithful: The excerpt shows 100% readings but does not identify a title-screen reading. |
| RD24 | `chain-inbox/2026-12-04-fold7-runs/data.md:51` | cannot tell | fail | cannot tell | cannot tell | one fact: Available memory, game memory in swap, and total swap use are separate findings.; label: The excerpt identifies a Banana Native test log but does not say whose device produced it.; faithful: The excerpt does not contain the stated 1,090 MiB, 5,190 MiB, or 6,878 MiB figures.; chain: Candidates report swap and memory readings from other dates or sessions, not these conditions. |
| RD25 | `chain-inbox/2026-12-04-fold7-runs/data.md:52` | pass | fail | pass | pass | one fact: Thermal status, skin temperature, AP temperature, and battery temperature are separate findings. |
| RD29 | `chain-inbox/2026-12-04-fold7-runs/data.md:61` | cannot tell | pass | fail | cannot tell | faithful: The excerpt supports the overlay values, but not the first-line timing or roughly 20-minute post-charge rest.; label: The excerpt shows a runtime log reading but does not identify whose device produced it.; chain: Candidates discuss headroom in other sessions or settings, so they neither confirm nor contradict this reading. |
| RD30 | `chain-inbox/2026-12-04-fold7-runs/data.md:62` | pass | fail | fail | pass | one fact: Cooler reseating and apartment airflow are separate findings that could each stand alone.; faithful: The excerpt does not establish that the cooler slid before every listed reseating. |
| RD31 | `chain-inbox/2026-12-04-fold7-runs/data.md:63` | cannot tell | fail | fail | pass | one fact: It joins multiple independent findings: status, headroom, clocks, frame rate and frame times.; faithful: The excerpt includes an 832 MHz cap and host CPU readings above 33 ms in this interval.; label: The excerpt shows run-log readings but does not identify the device as the owner's Fold 7. |
| RD32 | `chain-inbox/2026-12-04-fold7-runs/data.md:64` | cannot tell | fail | pass | pass | one fact: It combines the status timeline with several independent performance measurements.; label: The excerpt shows run-log readings but does not identify the device as the owner's Fold 7. |
| RD34 | `chain-inbox/2026-12-04-fold7-runs/data.md:66` | pass | fail | fail | cannot tell | one fact: It combines thermal status, several temperatures and the glass condition.; faithful: The glass being dry is recorded at 03:43, not at the 03:42 dump.; chain: Candidates touch skin temperature or thermal status under different dates or conditions. |
| RD37 | `chain-inbox/2026-12-04-fold7-runs/data.md:69` | pass | fail | cannot tell | cannot tell | one fact: It combines GPU floor, available memory, game swap, and total swap as separate findings.; faithful: The excerpt supports the GPU floor, but does not show the memory or swap figures.; chain: The candidates' memory and swap figures concern other dated sessions. |
| RD38 | `chain-inbox/2026-12-04-fold7-runs/data.md:75` | cannot tell | fail | cannot tell | cannot tell | one fact: It combines start conditions, a notice and launch timing, and a later background closure.; label: No source text identifies where these observations came from.; faithful: No source text was available to verify the claims.; chain: Candidates discuss other starts or sessions, not this 16:24 run. |
| RD39 | `chain-inbox/2026-12-04-fold7-runs/data.md:76` | cannot tell | fail | cannot tell | pass | one fact: It combines install-time permission grants with the separate finding about runtime grants.; label: No source text identifies where the permission findings came from.; faithful: No source text was available to verify the permissions. |
| RD40 | `chain-inbox/2026-12-04-fold7-runs/data.md:77` | cannot tell | fail | cannot tell | pass | one fact: It combines operating modes, button functions, a charger requirement, and mounting instructions.; label: No source text is available to establish that these are the maker's claims.; faithful: No source text was available to verify the manual's details. |
| RD41 | `chain-inbox/2026-12-04-fold7-runs/data.md:78` | cannot tell | fail | cannot tell | pass | one fact: It joins the debugging shutdown, duplicate listing, and kit refusal as separate findings.; label: No source excerpt identifies where these observations came from.; faithful: No source text is available to verify the claims. |
| RD42 | `chain-inbox/2026-12-04-fold7-runs/data.md:79` | cannot tell | fail | cannot tell | pass | one fact: It makes separate claims about Share log and reading older logs with adb.; label: No source excerpt identifies where these claims came from.; faithful: No source text is available to verify the claims. |
| RD43 | `chain-inbox/2026-12-04-fold7-runs/data.md:80` | pass | fail | cannot tell | pass | one fact: It lists several distinct missing measurements.; faithful: No source text is available to verify the missing-data statement. |
| MD1 | `chain-inbox/2026-12-04-merged-branches/README.md:11` | pass | pass | cannot tell | fail | chain: C16.9 says no patch had run on the phone, contrary to this reported run.; faithful: The excerpt supports the timeout but does not mention the proposed reasons for it. |
| MD2 | `chain-inbox/2026-12-04-merged-branches/README.md:12` | cannot tell | fail | cannot tell | fail | one fact: It combines the client update and running state with the web-helper failure and launch outcome.; chain: Candidates say route C is still next or its outcome is unknown, contrary to this completed run.; label: The excerpt identifies a Fold 7 run on 2 December, not the claimed 3 December route C run.; faithful: The excerpt does not contain the claimed 3 December update or web-helper result. |
| MD4 | `chain-inbox/2026-12-04-merged-branches/README.md:14` | pass | fail | pass | pass | one fact: It combines the limit, access refusals, page-size compatibility, map-line count, and percentage effect. |
| MD5 | `chain-inbox/2026-12-04-merged-branches/README.md:15` | cannot tell | fail | cannot tell | cannot tell | one fact: It combines arena blocks, refusals, maps saved, total maps, and guest-memory share.; label: The excerpt discusses Fold 7 readings but does not tie these claimed figures to that phone.; faithful: The excerpt does not contain the claimed 23:30 test figures.; chain: A candidate discusses arena map outcomes, but its conditions do not establish whether they agree. |
| MD6 | `chain-inbox/2026-12-04-merged-branches/README.md:16` | pass | fail | cannot tell | pass | one fact: It combines pipeline block rates, a map count, and an unresolved ownership finding.; faithful: The excerpt supports the block rates and open ownership, but does not give 3,613 at 95 seconds. |
| MD7 | `chain-inbox/2026-12-04-merged-branches/README.md:17` | cannot tell | fail | cannot tell | pass | one fact: It combines two command functions with the separate state that the probe has not run.; label: No source text is available to establish whether these commands are documented.; faithful: No source excerpt is available to verify the command descriptions. |
| MD9 | `chain-inbox/2026-12-04-merged-branches/README.md:19` | pass | fail | pass | pass | one fact: It combines pool coverage and commit behavior with separate activation requirements. |
| MD10 | `chain-inbox/2026-12-04-merged-branches/README.md:20` | pass | fail | cannot tell | fail | one fact: It combines separate questions about adb access, Perfetto event availability, and energy reporting.; chain: C11.5 says shell GPU-clock access is refused, contradicting the line's claim that it was untested.; faithful: The excerpt supports the untested cap access, but cuts off before covering all listed gaps. |
| MD11 | `chain-inbox/2026-12-04-merged-branches/README.md:21` | pass | fail | pass | pass | one fact: It combines the frame-time lead with a separate claim about 13 unapplied edits. |
| MD12 | `chain-inbox/2026-12-04-merged-branches/README.md:22` | pass | fail | pass | pass | one fact: It combines separate recommendations about floor testing, comparison outputs, and run counts. |
| SAD2 | `chain-inbox/2026-12-04-queue-12-fold7-heat-fix-link5-2/README.md:10` | fail | pass | pass | pass | label: The full-clock figures are scaled estimates, so they are inferred rather than measured. |
| HAD3 | `chain-inbox/2026-12-04-queue-12-fold7-heat-fix-link5/README.md:15` | pass | pass | fail | pass | faithful: The excerpt identifies a movie but does not establish that it was the opening movie. |
| HAD12 | `chain-inbox/2026-12-04-queue-12-fold7-heat-fix-link5/README.md:24` | pass | fail | pass | pass | one fact: It lists several independent missing measurements that could each stand alone. |
| SBD2 | `chain-inbox/2026-12-04-queue-mesa-link12/README.md:10` | pass | fail | pass | pass | one fact: The Mako, PyYAML, and packaging requirements could each stand alone. |
| SBD93 | `chain-inbox/2026-12-04-queue-mesa-link12/README.md:101` | pass | fail | pass | pass | one fact: The YY.N scope and wildcard or Cc scope are distinct claims that could stand alone. |
| SBD94 | `chain-inbox/2026-12-04-queue-mesa-link12/README.md:102` | pass | fail | pass | pass | one fact: The line combines multiple independent acceptance criteria. |
| SBD95 | `chain-inbox/2026-12-04-queue-mesa-link12/README.md:103` | pass | fail | pass | pass | one fact: The build condition and subdirectory ordering are separate claims. |
| SBD101 | `chain-inbox/2026-12-04-queue-mesa-link12/README.md:109` | pass | fail | pass | pass | one fact: It combines driver selection and their LLVM/compiler requirements as separate claims. |
| SBD3 | `chain-inbox/2026-12-04-queue-mesa-link12/README.md:11` | pass | fail | pass | pass | one fact: The dependency list and the LLVM and CL compiler exclusions are distinct findings. |
| SBD106 | `chain-inbox/2026-12-04-queue-mesa-link12/README.md:114` | pass | fail | pass | pass | one fact: It combines warning settings with a separate claim about which compilers CI uses. |
| SBD110 | `chain-inbox/2026-12-04-queue-mesa-link12/README.md:118` | pass | fail | pass | cannot tell | one fact: It combines separate claims about Adreno 830 coverage and KGSL coverage.; chain: A candidate mentions a different recipe tested on Adreno 830, not whether the A750 job covers it. |
| SBD111 | `chain-inbox/2026-12-04-queue-mesa-link12/README.md:119` | pass | fail | pass | pass | one fact: It combines two independently reportable claims: Fixes nomination and Backport-to handling. |
| SBD4 | `chain-inbox/2026-12-04-queue-mesa-link12/README.md:12` | pass | fail | pass | pass | one fact: Build type, language standards, assertion state, and MESA_DEBUG are separate findings. |
| SBD112 | `chain-inbox/2026-12-04-queue-mesa-link12/README.md:120` | pass | fail | pass | pass | one fact: It combines build refusal with separate guidance about bug reports. |
| SBD116 | `chain-inbox/2026-12-04-queue-mesa-link12/README.md:124` | pass | fail | pass | pass | one fact: It combines the options rework and the new form of the generator option. |
| SBD5 | `chain-inbox/2026-12-04-queue-mesa-link12/README.md:13` | pass | fail | pass | pass | one fact: The different generated artifact types could each stand as separate findings. |
| SBD6 | `chain-inbox/2026-12-04-queue-mesa-link12/README.md:14` | pass | fail | pass | pass | one fact: It combines two independent claims: CI file inclusion and the merge pipeline. |
| SBD16 | `chain-inbox/2026-12-04-queue-mesa-link12/README.md:24` | pass | fail | pass | pass | one fact: It combines the directory contents with a separate claim about the header version. |
| SBD22 | `chain-inbox/2026-12-04-queue-mesa-link12/README.md:30` | pass | fail | pass | pass | one fact: It combines two separately stateable claims: the build wraps Meson and is not the NDK route. |
| SBD23 | `chain-inbox/2026-12-04-queue-mesa-link12/README.md:31` | pass | fail | fail | pass | one fact: It combines multiple separately stateable descriptions of scripts and their functions.; faithful: The excerpt names pick-ui.sh but does not identify it as a release-selection script. |
| SBD26 | `chain-inbox/2026-12-04-queue-mesa-link12/README.md:34` | pass | fail | pass | pass | one fact: It lists several distinct kinds of documentation that could each stand as separate claims. |
| SBD28 | `chain-inbox/2026-12-04-queue-mesa-link12/README.md:36` | pass | fail | pass | pass | one fact: It combines the directory order with a separate claim about generated-header dependencies. |
| SBD29 | `chain-inbox/2026-12-04-queue-mesa-link12/README.md:37` | pass | fail | pass | pass | one fact: It combines inclusion conditions for several distinct subdirectories and tools. |
| SBD30 | `chain-inbox/2026-12-04-queue-mesa-link12/README.md:38` | pass | fail | pass | pass | one fact: It combines register locations with the separate claim about generation-specific XML files. |
| SBD31 | `chain-inbox/2026-12-04-queue-mesa-link12/README.md:39` | pass | fail | pass | pass | one fact: It combines distinct directory contents that could each stand as separate claims. |
| SBD32 | `chain-inbox/2026-12-04-queue-mesa-link12/README.md:40` | pass | fail | pass | pass | one fact: It combines the instruction-set description with separate encoder and disassembler contents. |
| SBD33 | `chain-inbox/2026-12-04-queue-mesa-link12/README.md:41` | pass | fail | pass | pass | one fact: It combines multiple compiler functions that could stand as separate claims. |
| SBD34 | `chain-inbox/2026-12-04-queue-mesa-link12/README.md:42` | pass | fail | pass | pass | one fact: It makes separate claims about the disassembler and Turnip usage. |
| SBD35 | `chain-inbox/2026-12-04-queue-mesa-link12/README.md:43` | pass | fail | pass | pass | one fact: It combines several directory contents with a separate claim about Turnip usage. |
| SBD36 | `chain-inbox/2026-12-04-queue-mesa-link12/README.md:44` | pass | fail | pass | pass | one fact: It makes separate claims about Gallium's DRM layer and Turnip's kernel backends. |
| SBD37 | `chain-inbox/2026-12-04-queue-mesa-link12/README.md:45` | pass | fail | pass | pass | one fact: It separately claims the directory has counter tables and provides the fdperf tool. |
| SBD42 | `chain-inbox/2026-12-04-queue-mesa-link12/README.md:50` | pass | fail | pass | pass | one fact: It combines the Meson minimum version with separate build-type defaults. |
| SBD50 | `chain-inbox/2026-12-04-queue-mesa-link12/README.md:58` | pass | fail | pass | pass | one fact: It combines the default list with separate consequences when msm is absent. |
| SBD51 | `chain-inbox/2026-12-04-queue-mesa-link12/README.md:59` | pass | fail | pass | pass | one fact: It combines the default platform selection with a separate Android compatibility constraint. |
| SBD52 | `chain-inbox/2026-12-04-queue-mesa-link12/README.md:60` | pass | fail | pass | pass | one fact: It combines address-sanitizer behavior with separate thread-sanitizer behavior. |
| SBD53 | `chain-inbox/2026-12-04-queue-mesa-link12/README.md:61` | pass | fail | pass | pass | one fact: It combines default enablement, compression requirements, and a Windows restriction. |
| SBD57 | `chain-inbox/2026-12-04-queue-mesa-link12/README.md:65` | pass | fail | pass | pass | one fact: It combines which generation tables are generated with how they are layered. |
| SBD58 | `chain-inbox/2026-12-04-queue-mesa-link12/README.md:66` | pass | fail | pass | pass | one fact: It joins several independently describable generated code categories in one claim. |
| SBD59 | `chain-inbox/2026-12-04-queue-mesa-link12/README.md:67` | pass | fail | pass | pass | one fact: It combines the manifest API version with development-manifest environment setup. |
| SBD60 | `chain-inbox/2026-12-04-queue-mesa-link12/README.md:68` | pass | fail | pass | pass | one fact: It combines register-header generation and pack-structure-header generation. |
| SBD65 | `chain-inbox/2026-12-04-queue-mesa-link12/README.md:73` | pass | fail | pass | pass | one fact: It combines job execution behavior with the separate claim that manual jobs are not created. |
| SBD66 | `chain-inbox/2026-12-04-queue-mesa-link12/README.md:74` | pass | fail | pass | pass | one fact: It combines separate pre-merge and fork-push job behaviors. |
| SBD75 | `chain-inbox/2026-12-04-queue-mesa-link12/README.md:83` | pass | fail | pass | pass | one fact: It combines the input's pin with a separate claim about when hardware jobs run. |
| SBD77 | `chain-inbox/2026-12-04-queue-mesa-link12/README.md:85` | pass | fail | pass | pass | one fact: It combines the parallel-job count and merge-blocking status, which could be separate claims. |
| SBD78 | `chain-inbox/2026-12-04-queue-mesa-link12/README.md:86` | pass | fail | pass | pass | one fact: It combines two independently stated configuration facts: timeout and concurrency. |
| SBD80 | `chain-inbox/2026-12-04-queue-mesa-link12/README.md:88` | pass | fail | pass | pass | one fact: It combines the parallel setting and DEQP_FRACTION, which could be separate claims. |
| SBD1 | `chain-inbox/2026-12-04-queue-mesa-link12/README.md:9` | pass | fail | pass | pass | one fact: Meson and Python are separate requirements that could each stand alone. |
| SBD84 | `chain-inbox/2026-12-04-queue-mesa-link12/README.md:92` | pass | fail | pass | pass | one fact: It combines separate claims about A8xx GPUs and KGSL. |
| SBD88 | `chain-inbox/2026-12-04-queue-mesa-link12/README.md:96` | pass | pass | fail | fail | faithful: The excerpt says 3 February is rc4 or the 27.0.0 final, not definitively a candidate.; chain: D12.13 records the 27.0.0 final around 3 February, rather than confirming an rc4 then. |
| SBD89 | `chain-inbox/2026-12-04-queue-mesa-link12/README.md:97` | pass | fail | pass | pass | one fact: It combines release cadence, branch timing, and candidate count, each independently stateable. |
| SBD91 | `chain-inbox/2026-12-04-queue-mesa-link12/README.md:99` | pass | fail | pass | pass | one fact: Who pushes and how picks are staged are separate claims that could each stand alone. |
| PD7 | `chain-inbox/pool/README.md:13` | pass | pass | fail | pass | faithful: The excerpt identifies slickdaddyy as the owner, not gamehublite. |
| PD13 | `chain-inbox/pool/README.md:19` | pass | pass | fail | pass | faithful: The excerpt confirms archiving but does not establish read-only access or that no releases or fixes will come. |
| PD14 | `chain-inbox/pool/README.md:20` | pass | pass | fail | pass | faithful: The excerpt confirms archiving but does not establish read-only access or that no releases or fixes will come. |
| PD17 | `chain-inbox/pool/README.md:23` | pass | fail | fail | pass | one fact: It combines the repository’s 404 status with a separate citation count.; faithful: The excerpt reports 404 for the API endpoint, not the GitHub page URL in the line. |
| PD18 | `chain-inbox/pool/README.md:24` | pass | fail | cannot tell | pass | one fact: It combines repository disappearance, HTTP status, and research citation count.; faithful: The 404 matches, but the citation count and date are absent. |
| PD19 | `chain-inbox/pool/README.md:25` | pass | fail | cannot tell | pass | one fact: It combines repository disappearance, HTTP status, and research citation count.; faithful: The 404 matches, but the citation count and date are absent. |
| PD20 | `chain-inbox/pool/README.md:26` | pass | fail | cannot tell | pass | one fact: It combines repository disappearance, HTTP status, and research citation count.; faithful: The 404 matches, but the citation count and date are absent. |
| PD21 | `chain-inbox/pool/README.md:27` | pass | fail | cannot tell | pass | one fact: It combines repository disappearance, HTTP status, and research citation count.; faithful: The 404 matches, but the citation count and date are absent. |
| PD22 | `chain-inbox/pool/README.md:28` | pass | fail | cannot tell | pass | one fact: It combines repository disappearance, HTTP status, and research citation count.; faithful: The 404 matches, but the citation count and date are absent. |
| PD29 | `chain-inbox/pool/README.md:35` | pass | pass | cannot tell | fail | chain: Candidate D16.2 gives 2 December, while the line and source give 3 December.; faithful: The excerpt confirms v1.4.2-prerelease and 3 December, but not the comparative count. |
| PD30 | `chain-inbox/pool/README.md:36` | pass | fail | cannot tell | pass | one fact: It reports a count and five separate release tags and dates.; faithful: The excerpt confirms only the 3 December release, not the other four releases. |
| RD2 | `chain-inbox/2026-12-04-fold7-runs/data.md:14` | cannot tell | pass | pass | pass | label: The excerpt lists HAL thresholds but does not identify the device or how the figures were obtained. |
| RD3 | `chain-inbox/2026-12-04-fold7-runs/data.md:15` | cannot tell | pass | cannot tell | pass | label: The excerpt gives readings but does not identify the device or how they were obtained.; faithful: The excerpt gives both readings but does not identify either as current or cached. |
| RD8 | `chain-inbox/2026-12-04-fold7-runs/data.md:25` | pass | pass | cannot tell | cannot tell | faithful: The excerpt supports some caps, but does not show the stated 0.73-and-under condition.; chain: Candidates discuss CPU caps at different headroom readings or on another date. |
| RD15 | `chain-inbox/2026-12-04-fold7-runs/data.md:37` | pass | pass | pass | cannot tell | chain: Candidates report similar readings on other dates or under different conditions. |
| RD17 | `chain-inbox/2026-12-04-fold7-runs/data.md:39` | pass | pass | pass | cannot tell | chain: A candidate discusses title-screen heat on a different date. |
| RD18 | `chain-inbox/2026-12-04-fold7-runs/data.md:45` | pass | pass | cannot tell | cannot tell | faithful: The excerpt does not show the claimed 01:43:23 reading.; chain: A candidate gives a related start headroom reading from another date. |
| RD19 | `chain-inbox/2026-12-04-fold7-runs/data.md:46` | cannot tell | pass | pass | cannot tell | label: The excerpt identifies a run log but not whose device produced it.; chain: Candidates mention status readings from different dates or session conditions. |
| RD33 | `chain-inbox/2026-12-04-fold7-runs/data.md:65` | pass | pass | cannot tell | cannot tell | faithful: The excerpt shows 19 °C in a log line but does not establish the full 18–20 °C range.; chain: Candidates mention battery temperatures under different dates or conditions. |
| RD35 | `chain-inbox/2026-12-04-fold7-runs/data.md:67` | pass | pass | pass | cannot tell | chain: Candidates touch these quantities under different dates or conditions. |
| RD36 | `chain-inbox/2026-12-04-fold7-runs/data.md:68` | pass | pass | cannot tell | pass | faithful: The excerpt shows 51%, but not 24% at 03:41 or the stated interval. |
| MD8 | `chain-inbox/2026-12-04-merged-branches/README.md:18` | pass | pass | cannot tell | pass | faithful: The excerpt describes the firmware-listing source but does not show this build or its regions. |
| SAD4 | `chain-inbox/2026-12-04-queue-12-fold7-heat-fix-link5-2/README.md:12` | cannot tell | pass | pass | pass | label: The excerpt gives the temperature range but does not identify its source or how it was obtained. |
| HAD2 | `chain-inbox/2026-12-04-queue-12-fold7-heat-fix-link5/README.md:14` | cannot tell | pass | pass | pass | label: The log reports measurements but does not identify whose device produced them. |
| HAD5 | `chain-inbox/2026-12-04-queue-12-fold7-heat-fix-link5/README.md:17` | pass | pass | pass | cannot tell | chain: A candidate gives a different reading later in the same session. |
| HAD6 | `chain-inbox/2026-12-04-queue-12-fold7-heat-fix-link5/README.md:18` | pass | pass | cannot tell | pass | faithful: The excerpt contains the memory figures but not the claimed elapsed time. |
| HAD7 | `chain-inbox/2026-12-04-queue-12-fold7-heat-fix-link5/README.md:19` | pass | pass | cannot tell | pass | faithful: The excerpt reports the swapchain values but does not establish the unfold or session context. |
| HAD8 | `chain-inbox/2026-12-04-queue-12-fold7-heat-fix-link5/README.md:20` | pass | pass | cannot tell | pass | faithful: The table contains the figures but does not identify them as boot screens, movie, or menus. |
| HAD11 | `chain-inbox/2026-12-04-queue-12-fold7-heat-fix-link5/README.md:23` | pass | pass | pass | cannot tell | chain: Other candidates discuss scaled GPU costs, but their matching scenes and conditions are unclear. |
| SBD115 | `chain-inbox/2026-12-04-queue-mesa-link12/README.md:123` | pass | pass | cannot tell | pass | faithful: The excerpt ends at an open shell fence, so later content is unknown. |
| SBD49 | `chain-inbox/2026-12-04-queue-mesa-link12/README.md:57` | pass | pass | pass | cannot tell | chain: A candidate discusses GLES on another device, not this build setting. |
| PD15 | `chain-inbox/pool/README.md:21` | pass | pass | cannot tell | pass | faithful: No source text is available to verify the listing. |
| PD16 | `chain-inbox/pool/README.md:22` | pass | pass | cannot tell | pass | faithful: No source text is available to verify the listing. |
| PD23 | `chain-inbox/pool/README.md:29` | pass | pass | cannot tell | pass | faithful: The excerpt identifies the new repository but does not establish that the old URL moved there. |
| PD24 | `chain-inbox/pool/README.md:30` | pass | pass | cannot tell | pass | faithful: The excerpt identifies the new repository but does not establish that the old URL moved there. |
| PD25 | `chain-inbox/pool/README.md:31` | pass | pass | cannot tell | pass | faithful: The excerpt identifies the new repository but does not establish that the old URL moved there. |
| PD26 | `chain-inbox/pool/README.md:32` | pass | pass | cannot tell | pass | faithful: The excerpt identifies the new repository but does not establish that the old URL moved there. |
| PD27 | `chain-inbox/pool/README.md:33` | pass | pass | cannot tell | pass | faithful: The excerpt identifies the new repository but does not establish that the old URL moved there. |
| PD28 | `chain-inbox/pool/README.md:34` | pass | pass | cannot tell | pass | faithful: The excerpt confirms FEX-2611.1 and 11 November, but not the comparative count. |
| PD1 | `chain-inbox/pool/README.md:7` | pass | pass | cannot tell | pass | faithful: The excerpt confirms archived status but does not state that releases or fixes will cease. |
| PD2 | `chain-inbox/pool/README.md:8` | pass | pass | cannot tell | pass | faithful: The excerpt confirms archived status but does not state that releases or fixes will cease. |

## Checks against the evidence (`chain verify`)

Each check reads the evidence itself (the phone's stored logs and dumps, the probe's result, the kit's code, the patch folders) and recomputes what the lines it guards say. 23 checks: 20 pass, 0 fail, 3 skipped (the build refs need `chain verify --refs`).

Guards: the lines the evidence must keep true. Contradicts: the lines it shows wrong as written, while the check passes.

| Check | Result | Guards | Contradicts | What it found |
|---|---|---|---|---|
| V1 | pass | GRD5, GRL3 | C5.13, L7.22 | medians as stated |
| V2 | pass | GRD4, GRL4, RD32, RL5, grading of 4 Dec: README item 1 | C11.6, L11.3 | as stated: line 12958 at status 1; 188 dense lines, 11.9 fps at status 0, 1 and 2, recording 83.85 ms against 48.6 ms of GPU |
| V3 | pass | GRD6, GRL2, grading of 4 Dec: README items 3 and 4; file 03, H1 | D5.9 | A title 2.1-4.1 W; A play 6.0-6.8 W; E 8.1-8.9 W; run E 0.83 points a minute, 8.5 W |
| V4 | pass | GRD12, GRL6 | - | as stated |
| V5 | pass | L5.6, L5.9, C5.3, D5.18, STATE: The phone (SEVERE 45.0 °C; read on 3 Dec: the heat table) | D5.38, O9.1 | the same table in all three dumps |
| V6 | pass | D5.16, D5.3, STATE: The phone (CPU cap 1,996 / 1,958) | - | 26 lines at status 4; GPU caps [160, 222] |
| V7 | pass | D18.44, C6.6, STATE: Ocarina (its row: the warm-up's end line) | - | prewarm: 3286 of 3476 in 4.7 s |
| V8 | pass | D8.27, D14.15, C15.1, STATE: GTA V Enhanced (its row: 12_0, shader model 6.6), STATE: DXVK on this phone | - | as stated |
| V10 | pass | L5.9, S18.12, CPD1, CPC1, STATE: Open items (1: headroom 0.70, battery 35 °C) | C5.7, D5.43 | 11 readings judged as stated |
| V11 | pass | C7.6, L7.11, D7.14, L7.19, STATE: Decisions (an interval over 1 s fails a floor verdict), STATE: Open items (5: `--minutes` still 10; a verdict needs 21 or more) | - | freeze in minute 2 fail, freeze in minute 1 strict, 21 minutes strict, 20 minutes void, the default void |
| V12 | pass | GRD8 | - | B's spread twice A's: 'B wins' |
| V13 | pass | GRD9 | - | cmd_report calls summarise_dir(args.run_dir); summarise_dir reads overruns only from extra |
| V14 | pass | GRD10 | - | _now() wrote the offset +14:00 in a zone 14 hours ahead |
| V15 | pass | GRD7, GRL5, GRO3, TD1, STATE: GTA V Enhanced (its row: tiled resources created, no tile mapped) | C15.1, L14.18 | 2 Dec run: no tile test; the probe maps tiles 3 times and reads an unmapped one |
| V16 | pass | C5.3, D16.32, STATE: GameNative F7 patches (0001's heat step at 0.80, 13 Kotlin tests) | - | THERMAL_STEP_HEADROOM 0.80; 13 tests |
| V17 | pass | C6.4, L5.11, D6.23, STATE: Banana Native F7 build 4 (0.85; Automatic settings off by default) | - | as stated |
| V20 | pass | STATE: GameNative F7 patches (the range) | - | the folder holds 0001–0006; STATE.md says 0001–0006 |
| V21 | pass | D13.7, STATE: F7 Wine (12 patches) | - | 12 patches, 0001–0012 |
| V22 | pass | C6.1, C6.4, STATE: Banana Native F7 build 3 (0001–0014; build 4 adds 0015), STATE: Banana Native F7 build 4 (its build 5: 0005 withdrawn, PR #710 picked) | - | 15 patches in banana/patches/ (0001, 0002, 0003, 0004, 0006, 0007, 0008, 0009, 0010, 0011, 0012, 0013, 0014, 0015, 0016); withdrawn: 0005; PR #710 in picks.tsv: yes |
| V30 | pass | STATE: Kit (the number of tests) | - | 349 tests, 53 in test_chain, test_search and test_verify; STATE.md says 349 and 53 |
| V40 | skip | GRD1, GRL1, MD3, STATE: GameNative F7 patches (the hand-over ref) | - | needs the network (--refs) |
| V41 | skip | GRD2, C18.6, STATE: Licence of the Banana Native F7 builds | - | needs the network (--refs) |
| V42 | skip | STATE: Banana Native F7 build 4 (the hand-over ref holds build 4 plus patch 0016, not build 5) | - | needs the network (--refs) |

Staged lines, by what the evidence says of them:
- wrong as written (fold in the correction, not the line): none;
- held: RD32, RL5, GRD4, GRD5, GRD6, GRD7, GRD8, GRD9, GRD10, GRD12, GRL2, GRL3, GRL4, GRL5, GRL6, GRO3, CPD1, CPC1, TD1, RD32;
- unproven while their check fails or cannot run: GRD1, GRD2, GRL1, MD3.

## Local clock times (allowed alone; never beside a public CI time)

RD4 (`chain-inbox/2026-12-04-fold7-runs/data.md:16`), RD6 (`chain-inbox/2026-12-04-fold7-runs/data.md:18`), RD38 (`chain-inbox/2026-12-04-fold7-runs/data.md:75`), HAD1 (`chain-inbox/2026-12-04-queue-12-fold7-heat-fix-link5/README.md:13`), HAD12 (`chain-inbox/2026-12-04-queue-12-fold7-heat-fix-link5/README.md:24`), ED45 (`chain-inbox/2026-12-05-exam/README.md:55`), ED54 (`chain-inbox/2026-12-05-exam/README.md:64`), EB2 (`chain-inbox/2026-12-05-exam/README.md:139`)

## The queue (sections no chain line cites yet)

| Folder | Ready | Needs a label | Staged | Nothing |
|---|---|---|---|---|
| research | 5 | 9 | 144 | 9 |
| kit/wine | 0 | 0 | 4 | 0 |
| kit/gamenative | 0 | 0 | 3 | 0 |
| kit/manifests | 0 | 0 | 0 | 0 |
| research/pool | 0 | 0 | 6 | 0 |
| expert | 0 | 0 | 39 | 2 |
| research/12-fold7-heat-fix | 0 | 0 | 131 | 15 |
| research/13-banana-native | 0 | 0 | 24 | 8 |
| research/13-fold7-firmware-and-android | 0 | 0 | 18 | 3 |
| research/13-measurement-gaps | 0 | 0 | 69 | 6 |
| research/13-wine-proton | 0 | 0 | 15 | 3 |
| research/14-expert-measurement-gaps | 8 | 10 | 0 | 4 |
| research/14-gemini-measurement-gaps | 0 | 0 | 44 | 2 |
| research/adreno-830 | 1 | 1 | 254 | 18 |
| research/fps | 0 | 0 | 329 | 19 |
| research/gamenative | 0 | 0 | 34 | 2 |
| research/memory-maps | 0 | 0 | 34 | 3 |
| research/objects | 0 | 0 | 73 | 5 |
| research/turnip-adreno830 | 0 | 0 | 28 | 2 |
| research/upstream-dxvk | 0 | 0 | 154 | 4 |
| research/vulkan | 0 | 0 | 89 | 2 |
| expert/dolphin | 0 | 0 | 266 | 1 |
| expert/dxvk | 0 | 0 | 280 | 0 |
| expert/fex | 0 | 0 | 255 | 0 |
| expert/mesa | 0 | 0 | 296 | 0 |
| chain-inbox/2026-12-04-fold7-runs | 0 | 0 | 6 | 8 |
| chain-inbox/2026-12-04-gemini-measurement-gaps | 0 | 0 | 0 | 3 |
| chain-inbox/2026-12-04-gemini-research | 0 | 0 | 0 | 55 |
| chain-inbox/2026-12-04-gemini-research-2 | 0 | 0 | 0 | 82 |
| chain-inbox/2026-12-04-grading | 0 | 0 | 0 | 3 |
| chain-inbox/2026-12-04-merged-branches | 0 | 0 | 1 | 1 |
| chain-inbox/2026-12-04-queue | 0 | 0 | 0 | 0 |
| chain-inbox/2026-12-04-queue-12-fold7-heat-fix-link5 | 0 | 0 | 0 | 2 |
| chain-inbox/2026-12-04-queue-12-fold7-heat-fix-link5-2 | 0 | 0 | 0 | 2 |
| chain-inbox/2026-12-04-queue-labels | 0 | 0 | 0 | 0 |
| chain-inbox/2026-12-04-queue-mesa-link12 | 0 | 0 | 0 | 2 |
| chain-inbox/2026-12-04-sonnet-max-research-village-encoder | 0 | 0 | 0 | 8 |
| chain-inbox/2026-12-04-upstream-check-and-fixes | 0 | 0 | 0 | 3 |
| chain-inbox/2026-12-05-exam | 0 | 0 | 0 | 2 |
| chain-inbox/2026-12-05-expert-measurement-gaps | 0 | 0 | 0 | 6 |
| chain-inbox/2026-12-05-fold7-kernel-source | 0 | 0 | 0 | 3 |
| chain-inbox/2026-12-05-gemini-b-c-checked | 0 | 0 | 0 | 52 |
| chain-inbox/2026-12-05-kit-caps | 0 | 0 | 0 | 2 |
| chain-inbox/2026-12-05-predictive-models | 0 | 0 | 0 | 13 |
| chain-inbox/2026-12-05-probe-tiles | 0 | 0 | 0 | 1 |
| chain-inbox/2026-12-05-wave-and-battery-tests | 0 | 0 | 0 | 3 |
| chain-inbox/pool | 0 | 0 | 0 | 0 |
| all | 14 | 20 | 2596 | 359 |
