# Audit of the pending research

Written by `python3 kit/f7.py chain prep` (or `chain audit`); do not edit by hand. It runs with no AI: fixed checks on every staged line in `chain-inbox/` before any is folded into `chain/`. A line that passes is well formed, not proven true: folding in still means reading it at its source.

- Staged lines: 244; pass: 244; fail: 0.
- Lines that touch an existing chain line (compare them first): 72.
- Checks: a unique ID in the inbox's form; a label on every data line; every relative link opens; every chain ID named exists; no time zone, local clock time, e-mail address, home path or serial.

## Touches the chain

| ID | Where | Notes |
|---|---|---|
| MD1 | `chain-inbox/2026-12-04-merged-branches/README.md:11` | touches B8.2, D16.34, D8.46: compare before folding in |
| MD2 | `chain-inbox/2026-12-04-merged-branches/README.md:12` | touches C8.6: compare before folding in |
| MD10 | `chain-inbox/2026-12-04-merged-branches/README.md:20` | touches C11.5: compare before folding in |
| MD11 | `chain-inbox/2026-12-04-merged-branches/README.md:21` | touches D5.5, D7.2: compare before folding in |
| MD12 | `chain-inbox/2026-12-04-merged-branches/README.md:22` | touches C7.6: compare before folding in |
| ZKD1 | `chain-inbox/2026-12-05-fold7-kernel-source/README.md:22` | touches O10.9: compare before folding in |
| ZKD2 | `chain-inbox/2026-12-05-fold7-kernel-source/README.md:23` | touches D10.9, O10.1: compare before folding in |
| ZKD4 | `chain-inbox/2026-12-05-fold7-kernel-source/README.md:25` | touches D10.51, O10.9: compare before folding in |
| ZKD5 | `chain-inbox/2026-12-05-fold7-kernel-source/README.md:26` | touches C5.13, D10.51, L5.26: compare before folding in |
| ZKD6 | `chain-inbox/2026-12-05-fold7-kernel-source/README.md:27` | touches D11.48, O11.10: compare before folding in |
| ZKD7 | `chain-inbox/2026-12-05-fold7-kernel-source/README.md:28` | touches D11.48, D5.3: compare before folding in |
| ZKD8 | `chain-inbox/2026-12-05-fold7-kernel-source/README.md:29` | touches D11.48, D11.49, L5.26: compare before folding in |
| ZKD10 | `chain-inbox/2026-12-05-fold7-kernel-source/README.md:31` | touches L5.26: compare before folding in |
| ZKD11 | `chain-inbox/2026-12-05-fold7-kernel-source/README.md:32` | touches C11.5, O11.3: compare before folding in |
| ZKD12 | `chain-inbox/2026-12-05-fold7-kernel-source/README.md:33` | touches D10.16, D10.17: compare before folding in |
| ZKD16 | `chain-inbox/2026-12-05-fold7-kernel-source/README.md:37` | touches D11.10: compare before folding in |
| ZKD17 | `chain-inbox/2026-12-05-fold7-kernel-source/README.md:38` | touches D10.30, L10.16, O10.1: compare before folding in |
| ZKD18 | `chain-inbox/2026-12-05-fold7-kernel-source/README.md:39` | touches B10.4, D10.32, D10.33: compare before folding in |
| ZKD21 | `chain-inbox/2026-12-05-fold7-kernel-source/README.md:42` | touches D11.10, D11.49: compare before folding in |
| VXD1 | `chain-inbox/2026-12-05-gemini-b-c-checked/README.md:51` | touches D14.1, D14.2: compare before folding in |
| VXD2 | `chain-inbox/2026-12-05-gemini-b-c-checked/README.md:52` | touches D14.2, D14.21: compare before folding in |
| VXD3 | `chain-inbox/2026-12-05-gemini-b-c-checked/README.md:53` | touches D14.2: compare before folding in |
| VXD4 | `chain-inbox/2026-12-05-gemini-b-c-checked/README.md:54` | touches D14.2: compare before folding in |
| VXD5 | `chain-inbox/2026-12-05-gemini-b-c-checked/README.md:55` | touches C14.2, D14.5: compare before folding in |
| VXD6 | `chain-inbox/2026-12-05-gemini-b-c-checked/README.md:56` | touches D14.4: compare before folding in |
| VXD7 | `chain-inbox/2026-12-05-gemini-b-c-checked/README.md:57` | touches C14.5, D14.21: compare before folding in |
| VXD8 | `chain-inbox/2026-12-05-gemini-b-c-checked/README.md:58` | touches D14.41: compare before folding in |
| VXD9 | `chain-inbox/2026-12-05-gemini-b-c-checked/README.md:59` | touches D14.10, L14.18: compare before folding in |
| VXD10 | `chain-inbox/2026-12-05-gemini-b-c-checked/README.md:60` | touches D14.15, D8.23: compare before folding in |
| VXD11 | `chain-inbox/2026-12-05-gemini-b-c-checked/README.md:61` | touches D14.30: compare before folding in |
| VXD12 | `chain-inbox/2026-12-05-gemini-b-c-checked/README.md:62` | touches D14.21, D14.22: compare before folding in |
| VXD13 | `chain-inbox/2026-12-05-gemini-b-c-checked/README.md:63` | touches D14.29, D14.42, D2.34: compare before folding in |
| VTD1 | `chain-inbox/2026-12-05-gemini-b-c-checked/README.md:64` | touches D15.16, L12.4: compare before folding in |
| VTD2 | `chain-inbox/2026-12-05-gemini-b-c-checked/README.md:65` | touches D8.27, L12.4: compare before folding in |
| VTD3 | `chain-inbox/2026-12-05-gemini-b-c-checked/README.md:66` | touches D12.9: compare before folding in |
| VTD4 | `chain-inbox/2026-12-05-gemini-b-c-checked/README.md:67` | touches C12.5, D12.22: compare before folding in |
| VTD5 | `chain-inbox/2026-12-05-gemini-b-c-checked/README.md:68` | touches D12.22, D15.17: compare before folding in |
| VTD6 | `chain-inbox/2026-12-05-gemini-b-c-checked/README.md:69` | touches D12.19, D15.20: compare before folding in |
| VTD7 | `chain-inbox/2026-12-05-gemini-b-c-checked/README.md:70` | touches D12.66, D12.69: compare before folding in |
| VTD8 | `chain-inbox/2026-12-05-gemini-b-c-checked/README.md:71` | touches D12.20, D12.59: compare before folding in |
| VTD9 | `chain-inbox/2026-12-05-gemini-b-c-checked/README.md:72` | touches D12.60: compare before folding in |
| VTD11 | `chain-inbox/2026-12-05-gemini-b-c-checked/README.md:74` | touches D17.44: compare before folding in |
| VTD12 | `chain-inbox/2026-12-05-gemini-b-c-checked/README.md:75` | touches L12.10: compare before folding in |
| VFD1 | `chain-inbox/2026-12-05-gemini-b-c-checked/README.md:76` | touches D16.35, D16.49: compare before folding in |
| VFD2 | `chain-inbox/2026-12-05-gemini-b-c-checked/README.md:77` | touches D16.10, D16.3, D16.50: compare before folding in |
| VFD3 | `chain-inbox/2026-12-05-gemini-b-c-checked/README.md:78` | touches D17.21: compare before folding in |
| VFD4 | `chain-inbox/2026-12-05-gemini-b-c-checked/README.md:79` | touches D16.12, D17.21: compare before folding in |
| VFD5 | `chain-inbox/2026-12-05-gemini-b-c-checked/README.md:80` | touches D13.57, L13.14: compare before folding in |
| VFD6 | `chain-inbox/2026-12-05-gemini-b-c-checked/README.md:81` | touches D13.23, L13.13, L13.14: compare before folding in |
| VFD7 | `chain-inbox/2026-12-05-gemini-b-c-checked/README.md:82` | touches D13.18: compare before folding in |
| VFD8 | `chain-inbox/2026-12-05-gemini-b-c-checked/README.md:83` | touches D13.18: compare before folding in |
| VFD9 | `chain-inbox/2026-12-05-gemini-b-c-checked/README.md:84` | touches D13.17, M13.5: compare before folding in |
| VFD11 | `chain-inbox/2026-12-05-gemini-b-c-checked/README.md:86` | touches D13.53: compare before folding in |
| VBD1 | `chain-inbox/2026-12-05-gemini-b-c-checked/README.md:87` | touches D18.3: compare before folding in |
| VBD2 | `chain-inbox/2026-12-05-gemini-b-c-checked/README.md:88` | touches D7.33: compare before folding in |
| VBD3 | `chain-inbox/2026-12-05-gemini-b-c-checked/README.md:89` | touches D18.41: compare before folding in |
| VBD4 | `chain-inbox/2026-12-05-gemini-b-c-checked/README.md:90` | touches D7.33: compare before folding in |
| VBD7 | `chain-inbox/2026-12-05-gemini-b-c-checked/README.md:93` | touches D18.37: compare before folding in |
| VBD8 | `chain-inbox/2026-12-05-gemini-b-c-checked/README.md:94` | touches D18.3: compare before folding in |
| VBD9 | `chain-inbox/2026-12-05-gemini-b-c-checked/README.md:95` | touches D18.44: compare before folding in |
| VBD10 | `chain-inbox/2026-12-05-gemini-b-c-checked/README.md:96` | touches D7.33: compare before folding in |
| VGD1 | `chain-inbox/2026-12-05-gemini-b-c-checked/README.md:97` | touches D12.49, D12.50: compare before folding in |
| VGD2 | `chain-inbox/2026-12-05-gemini-b-c-checked/README.md:98` | touches D12.50: compare before folding in |
| VGD3 | `chain-inbox/2026-12-05-gemini-b-c-checked/README.md:99` | touches D12.50: compare before folding in |
| VGD4 | `chain-inbox/2026-12-05-gemini-b-c-checked/README.md:100` | touches D12.50, S12.14: compare before folding in |
| VGD5 | `chain-inbox/2026-12-05-gemini-b-c-checked/README.md:101` | touches D12.58: compare before folding in |
| VGD6 | `chain-inbox/2026-12-05-gemini-b-c-checked/README.md:102` | touches D12.58: compare before folding in |
| VGD7 | `chain-inbox/2026-12-05-gemini-b-c-checked/README.md:103` | touches S12.14: compare before folding in |
| VGD8 | `chain-inbox/2026-12-05-gemini-b-c-checked/README.md:104` | touches D12.51: compare before folding in |
| VGD9 | `chain-inbox/2026-12-05-gemini-b-c-checked/README.md:105` | touches O10.3: compare before folding in |
| VGD10 | `chain-inbox/2026-12-05-gemini-b-c-checked/README.md:106` | touches M12.13, O10.3: compare before folding in |
| VGD11 | `chain-inbox/2026-12-05-gemini-b-c-checked/README.md:107` | touches B12.1: compare before folding in |

## Local clock times (allowed alone; never beside a public CI time)

RD4 (`chain-inbox/2026-12-04-fold7-runs/data.md:14`), RD6 (`chain-inbox/2026-12-04-fold7-runs/data.md:16`), RD38 (`chain-inbox/2026-12-04-fold7-runs/data.md:73`)

## The queue (sections no chain line cites yet)

| Folder | Ready | Needs a label | Nothing |
|---|---|---|---|
| research | 7 | 124 | 21 |
| kit/wine | 0 | 3 | 0 |
| kit/gamenative | 0 | 3 | 0 |
| kit/manifests | 0 | 0 | 0 |
| research/pool | 1 | 5 | 0 |
| expert | 10 | 29 | 2 |
| research/12-fold7-heat-fix | 2 | 128 | 16 |
| research/13-banana-native | 9 | 15 | 8 |
| research/13-fold7-firmware-and-android | 10 | 8 | 3 |
| research/13-measurement-gaps | 9 | 56 | 10 |
| research/13-wine-proton | 9 | 6 | 3 |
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
| chain-inbox/2026-12-04-fold7-runs | 7 | 4 | 2 |
| chain-inbox/2026-12-04-merged-branches | 1 | 1 | 0 |
| chain-inbox/2026-12-05-fold7-kernel-source | 3 | 0 | 0 |
| chain-inbox/2026-12-05-gemini-b-c-checked | 44 | 1 | 7 |
| chain-inbox/pool | 0 | 0 | 0 |
| all | 1590 | 898 | 227 |
