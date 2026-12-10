# Audit of the pending research

Written by `python3 kit/f7.py chain prep` (or `chain audit`); do not edit by hand. It runs with no AI: fixed checks on every staged line in `chain-inbox/` before any is folded into `chain/`. A line that passes is well formed, not proven true: folding in still means reading it at its source.

- Staged lines: 614; pass: 614; fail: 0.
- Lines that touch an existing chain line (compare them first): 82.
- Checks: a unique ID in the inbox's form; a label on every data line; every relative link opens; every chain ID named exists; no time zone, local clock time, e-mail address, home path or serial.

## Touches the chain

| ID | Where | Notes |
|---|---|---|
| MD1 | `chain-inbox/2026-12-04-merged-branches/README.md:11` | touches B8.2, D16.34, D8.46: compare before folding in |
| MD2 | `chain-inbox/2026-12-04-merged-branches/README.md:12` | touches C8.6: compare before folding in |
| MD10 | `chain-inbox/2026-12-04-merged-branches/README.md:20` | touches C11.5: compare before folding in |
| MD11 | `chain-inbox/2026-12-04-merged-branches/README.md:21` | touches D5.5, D7.2: compare before folding in |
| MD12 | `chain-inbox/2026-12-04-merged-branches/README.md:22` | touches C7.6: compare before folding in |
| XD4 | `chain-inbox/2026-12-05-expert-measurement-gaps/data.md:10` | touches D7.33: compare before folding in |
| XD6 | `chain-inbox/2026-12-05-expert-measurement-gaps/data.md:12` | touches D7.33: compare before folding in |
| XD7 | `chain-inbox/2026-12-05-expert-measurement-gaps/data.md:13` | touches D18.27: compare before folding in |
| XD11 | `chain-inbox/2026-12-05-expert-measurement-gaps/data.md:17` | touches C5.13: compare before folding in |
| XD16 | `chain-inbox/2026-12-05-expert-measurement-gaps/data.md:22` | touches D10.51: compare before folding in |
| XD24 | `chain-inbox/2026-12-05-expert-measurement-gaps/data.md:30` | touches D7.37: compare before folding in |
| XD25 | `chain-inbox/2026-12-05-expert-measurement-gaps/data.md:31` | touches D7.14: compare before folding in |
| XD26 | `chain-inbox/2026-12-05-expert-measurement-gaps/data.md:32` | touches D5.8: compare before folding in |
| XD27 | `chain-inbox/2026-12-05-expert-measurement-gaps/data.md:33` | touches D5.8: compare before folding in |
| OD1 | `chain-inbox/2026-12-08-code-reads/enhanced-container-screens.md:7` | touches D15.38, O17.10: compare before folding in |
| OD2 | `chain-inbox/2026-12-08-code-reads/enhanced-container-screens.md:8` | touches O17.10: compare before folding in |
| OD3 | `chain-inbox/2026-12-08-code-reads/enhanced-container-screens.md:9` | touches S15.15: compare before folding in |
| OD4 | `chain-inbox/2026-12-08-code-reads/enhanced-container-screens.md:15` | touches D16.31, D8.27: compare before folding in |
| OD5 | `chain-inbox/2026-12-08-code-reads/enhanced-container-screens.md:17` | no link named; touches D16.31: compare before folding in |
| GD1 | `chain-inbox/2026-12-08-code-reads/link11-gpu.md:33` | touches D11.7: compare before folding in |
| GD2 | `chain-inbox/2026-12-08-code-reads/link11-gpu.md:34` | touches D11.7: compare before folding in |
| GD3 | `chain-inbox/2026-12-08-code-reads/link11-gpu.md:35` | touches D11.7: compare before folding in |
| GD4 | `chain-inbox/2026-12-08-code-reads/link11-gpu.md:36` | touches D11.38: compare before folding in |
| GD5 | `chain-inbox/2026-12-08-code-reads/link11-gpu.md:37` | touches D11.38: compare before folding in |
| GD6 | `chain-inbox/2026-12-08-code-reads/link11-gpu.md:38` | touches D11.47: compare before folding in |
| GD7 | `chain-inbox/2026-12-08-code-reads/link11-gpu.md:39` | touches D11.28: compare before folding in |
| GD8 | `chain-inbox/2026-12-08-code-reads/link11-gpu.md:40` | touches D11.28: compare before folding in |
| GD9 | `chain-inbox/2026-12-08-code-reads/link11-gpu.md:41` | touches D11.50: compare before folding in |
| GD10 | `chain-inbox/2026-12-08-code-reads/link11-gpu.md:42` | touches D11.52: compare before folding in |
| GD11 | `chain-inbox/2026-12-08-code-reads/link11-gpu.md:43` | touches D11.52: compare before folding in |
| TD1 | `chain-inbox/2026-12-08-code-reads/link12-turnip.md:26` | touches D12.5: compare before folding in |
| CD1 | `chain-inbox/2026-12-08-code-reads/link14-dxvk.md:18` | no link named; touches D14.9: compare before folding in |
| CD2 | `chain-inbox/2026-12-08-code-reads/link14-dxvk.md:19` | no link named; touches D14.24, L14.21: compare before folding in |
| CD3 | `chain-inbox/2026-12-08-code-reads/link14-dxvk.md:20` | no link named; touches D14.12, D14.9: compare before folding in |
| CD4 | `chain-inbox/2026-12-08-code-reads/link14-dxvk.md:21` | touches D14.12: compare before folding in |
| CD5 | `chain-inbox/2026-12-08-code-reads/link14-dxvk.md:22` | no link named; touches D14.30: compare before folding in |
| CD6 | `chain-inbox/2026-12-08-code-reads/link14-dxvk.md:23` | touches D14.18: compare before folding in |
| CD7 | `chain-inbox/2026-12-08-code-reads/link14-dxvk.md:24` | no link named; touches D14.27: compare before folding in |
| CD8 | `chain-inbox/2026-12-08-code-reads/link14-dxvk.md:25` | no link named; touches D14.27: compare before folding in |
| CD9 | `chain-inbox/2026-12-08-code-reads/link14-dxvk.md:26` | no link named; touches C7.3, D14.27, D14.32, S17.33: compare before folding in |
| CD10 | `chain-inbox/2026-12-08-code-reads/link14-dxvk.md:27` | no link named; touches D14.28: compare before folding in |
| CD11 | `chain-inbox/2026-12-08-code-reads/link14-dxvk.md:28` | no link named; touches D14.36: compare before folding in |
| CD12 | `chain-inbox/2026-12-08-code-reads/link14-dxvk.md:29` | touches D14.32, S14.1: compare before folding in |
| CD13 | `chain-inbox/2026-12-08-code-reads/link14-dxvk.md:30` | no link named; touches D14.25, L14.21: compare before folding in |
| WD1 | `chain-inbox/2026-12-08-code-reads/link4-what-to-build.md:41` | touches D4.21: compare before folding in |
| WD2 | `chain-inbox/2026-12-08-code-reads/link4-what-to-build.md:42` | touches D4.21: compare before folding in |
| WD3 | `chain-inbox/2026-12-08-code-reads/link4-what-to-build.md:43` | touches D4.21: compare before folding in |
| WD4 | `chain-inbox/2026-12-08-code-reads/link4-what-to-build.md:44` | touches D4.21, D4.24: compare before folding in |
| WD5 | `chain-inbox/2026-12-08-code-reads/link4-what-to-build.md:45` | touches D4.21, D4.31: compare before folding in |
| WD6 | `chain-inbox/2026-12-08-code-reads/link4-what-to-build.md:46` | touches D4.23: compare before folding in |
| WD7 | `chain-inbox/2026-12-08-code-reads/link4-what-to-build.md:47` | touches D4.23: compare before folding in |
| WD8 | `chain-inbox/2026-12-08-code-reads/link4-what-to-build.md:48` | touches D4.23: compare before folding in |
| WD9 | `chain-inbox/2026-12-08-code-reads/link4-what-to-build.md:49` | touches D4.23: compare before folding in |
| WD10 | `chain-inbox/2026-12-08-code-reads/link4-what-to-build.md:50` | touches D4.23: compare before folding in |
| WD11 | `chain-inbox/2026-12-08-code-reads/link4-what-to-build.md:51` | touches D4.24: compare before folding in |
| WD12 | `chain-inbox/2026-12-08-code-reads/link4-what-to-build.md:52` | touches D4.24: compare before folding in |
| WD13 | `chain-inbox/2026-12-08-code-reads/link4-what-to-build.md:53` | touches D4.25: compare before folding in |
| WD14 | `chain-inbox/2026-12-08-code-reads/link4-what-to-build.md:54` | touches D4.25: compare before folding in |
| WD15 | `chain-inbox/2026-12-08-code-reads/link4-what-to-build.md:55` | touches D4.29: compare before folding in |
| WD16 | `chain-inbox/2026-12-08-code-reads/link4-what-to-build.md:56` | touches D4.30: compare before folding in |
| WD17 | `chain-inbox/2026-12-08-code-reads/link4-what-to-build.md:57` | touches D4.30: compare before folding in |
| WD18 | `chain-inbox/2026-12-08-code-reads/link4-what-to-build.md:58` | touches D4.31: compare before folding in |
| WD19 | `chain-inbox/2026-12-08-code-reads/link4-what-to-build.md:59` | touches D4.31: compare before folding in |
| WD20 | `chain-inbox/2026-12-08-code-reads/link4-what-to-build.md:60` | touches D4.32: compare before folding in |
| WD21 | `chain-inbox/2026-12-08-code-reads/link4-what-to-build.md:61` | touches D4.37: compare before folding in |
| WD22 | `chain-inbox/2026-12-08-code-reads/link4-what-to-build.md:62` | touches D4.37: compare before folding in |
| WD24 | `chain-inbox/2026-12-08-code-reads/link4-what-to-build.md:64` | touches D4.37: compare before folding in |
| WD25 | `chain-inbox/2026-12-08-code-reads/link4-what-to-build.md:65` | touches D4.39: compare before folding in |
| ND1 | `chain-inbox/2026-12-08-code-reads/other-links-triage.md:179` | touches D7.8: compare before folding in |
| ND2 | `chain-inbox/2026-12-08-code-reads/other-links-triage.md:180` | touches D17.15: compare before folding in |
| ND3 | `chain-inbox/2026-12-08-code-reads/other-links-triage.md:181` | no link named; touches D16.21, D17.6: compare before folding in |
| ND4 | `chain-inbox/2026-12-08-code-reads/other-links-triage.md:182` | touches D17.6: compare before folding in |
| ND5 | `chain-inbox/2026-12-08-code-reads/other-links-triage.md:183` | touches D17.40: compare before folding in |
| ND6 | `chain-inbox/2026-12-08-code-reads/other-links-triage.md:184` | touches D17.41: compare before folding in |
| ND7 | `chain-inbox/2026-12-08-code-reads/other-links-triage.md:185` | touches D16.2: compare before folding in |
| ND8 | `chain-inbox/2026-12-08-code-reads/other-links-triage.md:186` | touches D16.9: compare before folding in |
| ND9 | `chain-inbox/2026-12-08-code-reads/other-links-triage.md:187` | touches D16.47: compare before folding in |
| ND10 | `chain-inbox/2026-12-08-code-reads/other-links-triage.md:188` | touches D16.32: compare before folding in |
| ND11 | `chain-inbox/2026-12-08-code-reads/other-links-triage.md:189` | touches D16.48: compare before folding in |
| ND12 | `chain-inbox/2026-12-08-code-reads/other-links-triage.md:190` | touches D17.12: compare before folding in |
| ND13 | `chain-inbox/2026-12-08-code-reads/other-links-triage.md:191` | touches D17.26: compare before folding in |
| ND14 | `chain-inbox/2026-12-08-code-reads/other-links-triage.md:192` | touches D17.44: compare before folding in |

## Local clock times (allowed alone; never beside a public CI time)

RD4 (`chain-inbox/2026-12-04-fold7-runs/data.md:14`), RD6 (`chain-inbox/2026-12-04-fold7-runs/data.md:16`), RD38 (`chain-inbox/2026-12-04-fold7-runs/data.md:73`), GX85 (`chain-inbox/2026-12-08-existing-container/README.md:302`), GX87 (`chain-inbox/2026-12-08-existing-container/README.md:307`), GX124 (`chain-inbox/2026-12-08-existing-container/README.md:393`), GX126 (`chain-inbox/2026-12-08-existing-container/README.md:395`)

## The queue (sections no chain line cites yet)

| Folder | Ready | Needs a label | Nothing |
|---|---|---|---|
| research | 7 | 123 | 21 |
| kit/wine | 0 | 3 | 0 |
| kit/gamenative | 0 | 9 | 0 |
| kit/manifests | 0 | 0 | 0 |
| research/pool | 1 | 5 | 0 |
| expert | 10 | 29 | 2 |
| research/12-fold7-heat-fix | 2 | 128 | 16 |
| research/13-banana-native | 9 | 15 | 8 |
| research/13-fold7-firmware-and-android | 10 | 8 | 3 |
| research/13-measurement-gaps | 9 | 56 | 10 |
| research/13-wine-proton | 9 | 6 | 3 |
| research/14-expert-measurement-gaps | 8 | 10 | 4 |
| research/adreno-830 | 39 | 179 | 54 |
| research/fps | 99 | 207 | 42 |
| research/gamenative | 25 | 9 | 2 |
| research/memory-maps | 25 | 9 | 3 |
| research/objects | 1 | 68 | 9 |
| research/turnip-adreno830 | 16 | 12 | 2 |
| research/upstream-dxvk | 128 | 22 | 8 |
| research/vulkan | 80 | 9 | 2 |
| expert/dolphin | 255 | 0 | 12 |
| expert/dxvk | 269 | 0 | 11 |
| expert/fex | 247 | 0 | 8 |
| expert/mesa | 294 | 0 | 2 |
| chain-inbox/2026-12-04-fold7-runs | 6 | 5 | 2 |
| chain-inbox/2026-12-04-merged-branches | 1 | 1 | 0 |
| chain-inbox/2026-12-05-expert-measurement-gaps | 2 | 2 | 2 |
| chain-inbox/2026-12-08-code-reads | 10 | 21 | 2 |
| chain-inbox/2026-12-08-existing-container | 14 | 0 | 0 |
| chain-inbox/pool | 0 | 0 | 0 |
| all | 1576 | 936 | 228 |
