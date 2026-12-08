# Audit of the pending research

Written by `python3 kit/f7.py chain prep` (or `chain audit`); do not edit by hand. It runs with no AI: fixed checks on every staged line in `chain-inbox/` before any is folded into `chain/`. A line that passes is well formed, not proven true: folding in still means reading it at its source.

- Staged lines: 502; pass: 502; fail: 0.
- Lines that touch an existing chain line (compare them first): 153.
- Checks: a unique ID in the inbox's form; a label on every data line; every relative link opens; every chain ID named exists; no time zone, local clock time, e-mail address, home path or serial.

## Touches the chain

| ID | Where | Notes |
|---|---|---|
| ADD1 | `chain-inbox/2026-12-08-adreno-830/README.md:9` | touches B11.1, B11.2, D10.57, D11.3, D11.46, O11.2: compare before folding in |
| ADD2 | `chain-inbox/2026-12-08-adreno-830/README.md:10` | touches D11.8, L11.4, O11.9: compare before folding in |
| ADD3 | `chain-inbox/2026-12-08-adreno-830/README.md:11` | touches D10.57, D11.10, D11.12, D5.19, O11.2: compare before folding in |
| ADD4 | `chain-inbox/2026-12-08-adreno-830/README.md:12` | touches D10.30, D10.32, D11.12: compare before folding in |
| ADD5 | `chain-inbox/2026-12-08-adreno-830/README.md:13` | touches C11.5, D10.32, D10.33, O11.3: compare before folding in |
| ADD6 | `chain-inbox/2026-12-08-adreno-830/README.md:14` | touches D10.30, D11.12, O11.2: compare before folding in |
| ADD7 | `chain-inbox/2026-12-08-adreno-830/README.md:15` | touches C11.5, D10.46: compare before folding in |
| ADD8 | `chain-inbox/2026-12-08-adreno-830/README.md:16` | touches D11.6, D11.9, L11.2: compare before folding in |
| ADD9 | `chain-inbox/2026-12-08-adreno-830/README.md:17` | touches D11.10, D11.49: compare before folding in |
| ADD10 | `chain-inbox/2026-12-08-adreno-830/README.md:18` | touches D12.22, D12.9, D15.16: compare before folding in |
| ADD11 | `chain-inbox/2026-12-08-adreno-830/README.md:19` | touches D11.52, D11.7, L11.2: compare before folding in |
| ADD12 | `chain-inbox/2026-12-08-adreno-830/README.md:20` | touches B11.6, O11.12: compare before folding in |
| ADD13 | `chain-inbox/2026-12-08-adreno-830/README.md:21` | touches D11.29, D14.28, L12.23: compare before folding in |
| ADD14 | `chain-inbox/2026-12-08-adreno-830/README.md:22` | touches B12.2, C12.4, D17.44: compare before folding in |
| XPD1 | `chain-inbox/2026-12-08-expert-dolphin/README.md:14` | touches L19.11, O19.3: compare before folding in |
| XPD2 | `chain-inbox/2026-12-08-expert-dolphin/README.md:15` | touches C19.9, L19.16: compare before folding in |
| XPD3 | `chain-inbox/2026-12-08-expert-dolphin/README.md:16` | touches L19.16, O19.3: compare before folding in |
| XPD4 | `chain-inbox/2026-12-08-expert-dolphin/README.md:17` | touches B19.5, O19.2, O19.3: compare before folding in |
| XPD5 | `chain-inbox/2026-12-08-expert-dolphin/README.md:18` | touches L19.16, S19.7: compare before folding in |
| XPD6 | `chain-inbox/2026-12-08-expert-dolphin/README.md:19` | touches O19.2, O19.3, O9.6: compare before folding in |
| XPD7 | `chain-inbox/2026-12-08-expert-dolphin/README.md:20` | touches L19.5, S19.7: compare before folding in |
| XPD8 | `chain-inbox/2026-12-08-expert-dolphin/README.md:21` | touches L19.12: compare before folding in |
| XPD9 | `chain-inbox/2026-12-08-expert-dolphin/README.md:22` | touches L19.12, L19.9: compare before folding in |
| XPD10 | `chain-inbox/2026-12-08-expert-dolphin/README.md:23` | touches L19.6, S19.4, S19.5: compare before folding in |
| XPD11 | `chain-inbox/2026-12-08-expert-dolphin/README.md:24` | touches L19.6, S19.4, S19.5: compare before folding in |
| XPD12 | `chain-inbox/2026-12-08-expert-dolphin/README.md:25` | touches L19.6, S19.3, S19.5: compare before folding in |
| XPD13 | `chain-inbox/2026-12-08-expert-dolphin/README.md:26` | touches L19.6: compare before folding in |
| XPD14 | `chain-inbox/2026-12-08-expert-dolphin/README.md:27` | touches O19.2, S19.3: compare before folding in |
| XPD15 | `chain-inbox/2026-12-08-expert-dolphin/README.md:28` | touches O19.2, S19.3: compare before folding in |
| XPD16 | `chain-inbox/2026-12-08-expert-dolphin/README.md:29` | touches D19.13, L19.4: compare before folding in |
| XPD17 | `chain-inbox/2026-12-08-expert-dolphin/README.md:30` | touches D19.4, S19.3: compare before folding in |
| XPD18 | `chain-inbox/2026-12-08-expert-dolphin/README.md:31` | touches O19.2: compare before folding in |
| XPD19 | `chain-inbox/2026-12-08-expert-dolphin/README.md:32` | touches C19.4, O11.5, S19.9: compare before folding in |
| XPD20 | `chain-inbox/2026-12-08-expert-dolphin/README.md:33` | touches O19.3, S19.9: compare before folding in |
| XPD21 | `chain-inbox/2026-12-08-expert-dolphin/README.md:34` | touches C19.2, D19.8, L19.20: compare before folding in |
| XPD22 | `chain-inbox/2026-12-08-expert-dolphin/README.md:35` | touches C19.1: compare before folding in |
| XPD23 | `chain-inbox/2026-12-08-expert-dolphin/README.md:36` | touches L19.11: compare before folding in |
| XPD24 | `chain-inbox/2026-12-08-expert-dolphin/README.md:37` | touches O19.2, O19.3: compare before folding in |
| XPD25 | `chain-inbox/2026-12-08-expert-dolphin/README.md:38` | touches L19.11, O19.2: compare before folding in |
| XPD26 | `chain-inbox/2026-12-08-expert-dolphin/README.md:39` | touches C19.1, L19.19: compare before folding in |
| XDD1 | `chain-inbox/2026-12-08-expert-dxvk/README.md:16` | touches D14.1, D14.2, L14.15: compare before folding in |
| XDD2 | `chain-inbox/2026-12-08-expert-dxvk/README.md:17` | touches D11.13, D14.32: compare before folding in |
| XDD3 | `chain-inbox/2026-12-08-expert-dxvk/README.md:18` | touches D14.6, L14.4: compare before folding in |
| XDD4 | `chain-inbox/2026-12-08-expert-dxvk/README.md:19` | touches D14.21, L14.21: compare before folding in |
| XDD5 | `chain-inbox/2026-12-08-expert-dxvk/README.md:20` | touches D14.19, D14.9, L14.5, S14.5: compare before folding in |
| XDD6 | `chain-inbox/2026-12-08-expert-dxvk/README.md:21` | touches D14.18, L14.8: compare before folding in |
| XDD7 | `chain-inbox/2026-12-08-expert-dxvk/README.md:22` | touches D14.19, L14.6: compare before folding in |
| XDD8 | `chain-inbox/2026-12-08-expert-dxvk/README.md:23` | touches D14.26: compare before folding in |
| XDD9 | `chain-inbox/2026-12-08-expert-dxvk/README.md:24` | touches D14.26, S14.3: compare before folding in |
| XDD10 | `chain-inbox/2026-12-08-expert-dxvk/README.md:25` | touches D14.26, S14.3: compare before folding in |
| XDD11 | `chain-inbox/2026-12-08-expert-dxvk/README.md:26` | touches D14.27, L7.21: compare before folding in |
| XDD12 | `chain-inbox/2026-12-08-expert-dxvk/README.md:27` | touches D14.36, O14.4: compare before folding in |
| XDD13 | `chain-inbox/2026-12-08-expert-dxvk/README.md:28` | touches D14.16, L14.13: compare before folding in |
| XDD14 | `chain-inbox/2026-12-08-expert-dxvk/README.md:29` | touches D17.17, O14.3, S14.3, S14.6: compare before folding in |
| XDD15 | `chain-inbox/2026-12-08-expert-dxvk/README.md:30` | touches B14.1, D14.31, D14.32: compare before folding in |
| XDD16 | `chain-inbox/2026-12-08-expert-dxvk/README.md:31` | touches D14.5, O14.2: compare before folding in |
| XDD17 | `chain-inbox/2026-12-08-expert-dxvk/README.md:32` | touches C15.3, L14.18: compare before folding in |
| XDD18 | `chain-inbox/2026-12-08-expert-dxvk/README.md:33` | touches D14.13, D14.14, S14.4: compare before folding in |
| XDD19 | `chain-inbox/2026-12-08-expert-dxvk/README.md:34` | touches D14.13: compare before folding in |
| XDD20 | `chain-inbox/2026-12-08-expert-dxvk/README.md:35` | touches D11.21, D14.30, D14.6, L14.16: compare before folding in |
| XDD21 | `chain-inbox/2026-12-08-expert-dxvk/README.md:36` | touches C14.3, C14.8, S14.5: compare before folding in |
| XDD22 | `chain-inbox/2026-12-08-expert-dxvk/README.md:37` | touches L14.15: compare before folding in |
| XFD1 | `chain-inbox/2026-12-08-expert-fex/README.md:11` | touches C13.4, L13.13: compare before folding in |
| XFD2 | `chain-inbox/2026-12-08-expert-fex/README.md:12` | touches L13.13, L13.14: compare before folding in |
| XFD3 | `chain-inbox/2026-12-08-expert-fex/README.md:13` | touches D13.23, D2.9, L13.13: compare before folding in |
| XFD4 | `chain-inbox/2026-12-08-expert-fex/README.md:14` | touches L13.14: compare before folding in |
| XFD5 | `chain-inbox/2026-12-08-expert-fex/README.md:15` | touches C13.8, L13.14, S17.15: compare before folding in |
| XFD6 | `chain-inbox/2026-12-08-expert-fex/README.md:16` | touches C13.5, D13.17: compare before folding in |
| XFD7 | `chain-inbox/2026-12-08-expert-fex/README.md:17` | touches D8.40, L8.9: compare before folding in |
| XFD8 | `chain-inbox/2026-12-08-expert-fex/README.md:18` | touches S13.5, S17.15: compare before folding in |
| XFD9 | `chain-inbox/2026-12-08-expert-fex/README.md:19` | touches B13.2, D8.16, O9.10: compare before folding in |
| XFD10 | `chain-inbox/2026-12-08-expert-fex/README.md:20` | touches D13.53, L13.15, L17.14, S17.29: compare before folding in |
| XFD11 | `chain-inbox/2026-12-08-expert-fex/README.md:21` | touches D4.14, O17.5: compare before folding in |
| XFD12 | `chain-inbox/2026-12-08-expert-fex/README.md:22` | touches D7.14: compare before folding in |
| XFD13 | `chain-inbox/2026-12-08-expert-fex/README.md:23` | touches L7.5: compare before folding in |
| XFD14 | `chain-inbox/2026-12-08-expert-fex/README.md:24` | touches D7.14: compare before folding in |
| XFD15 | `chain-inbox/2026-12-08-expert-fex/README.md:25` | touches C13.5, D13.18, L13.16: compare before folding in |
| XFD16 | `chain-inbox/2026-12-08-expert-fex/README.md:26` | touches D17.21, S17.15: compare before folding in |
| XFD17 | `chain-inbox/2026-12-08-expert-fex/README.md:27` | touches D2.10, D2.9: compare before folding in |
| XFD18 | `chain-inbox/2026-12-08-expert-fex/README.md:28` | touches O13.5: compare before folding in |
| XFD20 | `chain-inbox/2026-12-08-expert-fex/README.md:30` | touches D8.15: compare before folding in |
| XFD21 | `chain-inbox/2026-12-08-expert-fex/README.md:31` | touches C13.9: compare before folding in |
| XMD1 | `chain-inbox/2026-12-08-expert-mesa/README.md:14` | touches D12.19, D12.20, L12.4: compare before folding in |
| XMD2 | `chain-inbox/2026-12-08-expert-mesa/README.md:15` | touches D12.19, D12.69, L12.4: compare before folding in |
| XMD3 | `chain-inbox/2026-12-08-expert-mesa/README.md:16` | touches D12.24, D12.69: compare before folding in |
| XMD4 | `chain-inbox/2026-12-08-expert-mesa/README.md:17` | touches D15.22: compare before folding in |
| XMD5 | `chain-inbox/2026-12-08-expert-mesa/README.md:18` | touches C11.9, D11.29, D12.55: compare before folding in |
| XMD6 | `chain-inbox/2026-12-08-expert-mesa/README.md:19` | touches L12.11, S12.8: compare before folding in |
| XMD7 | `chain-inbox/2026-12-08-expert-mesa/README.md:20` | touches B12.2, C12.4, L12.22, O12.1: compare before folding in |
| XMD8 | `chain-inbox/2026-12-08-expert-mesa/README.md:21` | touches C12.5, O12.1, S15.5: compare before folding in |
| XMD9 | `chain-inbox/2026-12-08-expert-mesa/README.md:22` | touches C12.5, L12.5: compare before folding in |
| XMD10 | `chain-inbox/2026-12-08-expert-mesa/README.md:23` | touches D12.75, D14.23, D14.24, L14.21: compare before folding in |
| XMD11 | `chain-inbox/2026-12-08-expert-mesa/README.md:24` | touches D15.10, D15.22, D15.5, L15.4: compare before folding in |
| XMD12 | `chain-inbox/2026-12-08-expert-mesa/README.md:25` | touches D17.41, L12.10, O17.7: compare before folding in |
| XMD13 | `chain-inbox/2026-12-08-expert-mesa/README.md:26` | touches O12.5, S12.9: compare before folding in |
| XMD14 | `chain-inbox/2026-12-08-expert-mesa/README.md:27` | touches D12.61, D17.40, O17.7: compare before folding in |
| XMD15 | `chain-inbox/2026-12-08-expert-mesa/README.md:28` | touches D12.43, L12.8: compare before folding in |
| XMD16 | `chain-inbox/2026-12-08-expert-mesa/README.md:29` | touches D14.2, D14.3, L14.2: compare before folding in |
| FPD1 | `chain-inbox/2026-12-08-fps/README.md:14` | touches D7.4, L7.16: compare before folding in |
| FPD2 | `chain-inbox/2026-12-08-fps/README.md:15` | touches D3.8, L3.6: compare before folding in |
| FPD3 | `chain-inbox/2026-12-08-fps/README.md:16` | touches L3.6: compare before folding in |
| FPD4 | `chain-inbox/2026-12-08-fps/README.md:17` | touches C7.5, D7.10: compare before folding in |
| FPD5 | `chain-inbox/2026-12-08-fps/README.md:18` | touches C7.5, D18.25, D18.30: compare before folding in |
| FPD6 | `chain-inbox/2026-12-08-fps/README.md:19` | touches C7.5, D7.10: compare before folding in |
| FPD7 | `chain-inbox/2026-12-08-fps/README.md:20` | touches D7.14: compare before folding in |
| FPD8 | `chain-inbox/2026-12-08-fps/README.md:21` | touches C7.7, L7.15: compare before folding in |
| FPD9 | `chain-inbox/2026-12-08-fps/README.md:22` | touches C7.7, L7.15: compare before folding in |
| FPD10 | `chain-inbox/2026-12-08-fps/README.md:23` | touches D5.31, D5.53: compare before folding in |
| FPD11 | `chain-inbox/2026-12-08-fps/README.md:24` | touches D5.8, L5.3: compare before folding in |
| FPD12 | `chain-inbox/2026-12-08-fps/README.md:25` | touches D5.38: compare before folding in |
| FPD13 | `chain-inbox/2026-12-08-fps/README.md:26` | touches D5.9: compare before folding in |
| FPD14 | `chain-inbox/2026-12-08-fps/README.md:27` | touches C5.4, L7.1: compare before folding in |
| FPD15 | `chain-inbox/2026-12-08-fps/README.md:28` | touches D7.2, L5.2: compare before folding in |
| FPD16 | `chain-inbox/2026-12-08-fps/README.md:29` | touches C7.2, D7.2: compare before folding in |
| FPD17 | `chain-inbox/2026-12-08-fps/README.md:30` | touches D5.33, D7.4: compare before folding in |
| FPD18 | `chain-inbox/2026-12-08-fps/README.md:31` | touches C7.8, L7.19: compare before folding in |
| FPD19 | `chain-inbox/2026-12-08-fps/README.md:32` | touches D7.23, L7.8: compare before folding in |
| PGD1 | `chain-inbox/2026-12-08-pool-digest/README.md:20` | touches D16.2: compare before folding in |
| PGD2 | `chain-inbox/2026-12-08-pool-digest/README.md:21` | touches C12.11, D12.68, D17.1, D17.2, D7.32, L12.21, O12.11: compare before folding in |
| PGD3 | `chain-inbox/2026-12-08-pool-digest/README.md:22` | touches B16.4, C16.3, D16.23, L16.4, O16.1, O16.5: compare before folding in |
| PGD4 | `chain-inbox/2026-12-08-pool-digest/README.md:23` | touches O16.5: compare before folding in |
| PGD5 | `chain-inbox/2026-12-08-pool-digest/README.md:24` | touches D16.46, D16.47, D16.48, S16.1: compare before folding in |
| PGD6 | `chain-inbox/2026-12-08-pool-digest/README.md:25` | touches D16.49, L16.19: compare before folding in |
| PGD7 | `chain-inbox/2026-12-08-pool-digest/README.md:26` | touches B16.1, D16.35, L16.12, O16.3, S16.2: compare before folding in |
| PGD8 | `chain-inbox/2026-12-08-pool-digest/README.md:27` | touches C17.7, D16.49, L16.2: compare before folding in |
| PGD9 | `chain-inbox/2026-12-08-pool-digest/README.md:28` | touches D7.13, D8.48: compare before folding in |
| PGD10 | `chain-inbox/2026-12-08-pool-digest/README.md:29` | touches D7.13, D7.38: compare before folding in |
| PGD11 | `chain-inbox/2026-12-08-pool-digest/README.md:30` | touches D16.28, D7.13: compare before folding in |
| PGD12 | `chain-inbox/2026-12-08-pool-digest/README.md:31` | touches D12.60, D15.16: compare before folding in |
| PGD13 | `chain-inbox/2026-12-08-pool-digest/README.md:32` | touches D15.25, D15.44, L15.12: compare before folding in |
| PGD14 | `chain-inbox/2026-12-08-pool-digest/README.md:33` | touches D12.64, D12.74, L15.12: compare before folding in |
| PGD15 | `chain-inbox/2026-12-08-pool-digest/README.md:34` | touches D13.18, L13.16: compare before folding in |
| PGD16 | `chain-inbox/2026-12-08-pool-digest/README.md:35` | touches C13.3, D13.10: compare before folding in |
| PGD17 | `chain-inbox/2026-12-08-pool-digest/README.md:36` | touches B10.10, B13.12, B13.5, C13.3, C8.2, D13.46, D13.47, L13.10: compare before folding in |
| PGD18 | `chain-inbox/2026-12-08-pool-digest/README.md:37` | touches O12.2, S12.3: compare before folding in |
| PGD19 | `chain-inbox/2026-12-08-pool-digest/README.md:38` | touches C5.2, D18.46: compare before folding in |
| PGD20 | `chain-inbox/2026-12-08-pool-digest/README.md:39` | touches L13.24: compare before folding in |
| UDD1 | `chain-inbox/2026-12-08-upstream-dxvk/README.md:8` | touches D14.21, D14.25: compare before folding in |
| UDD2 | `chain-inbox/2026-12-08-upstream-dxvk/README.md:9` | touches D14.11, L14.5, O14.5, O14.6: compare before folding in |
| UDD3 | `chain-inbox/2026-12-08-upstream-dxvk/README.md:10` | touches C14.3, D14.19, L14.6, L17.12: compare before folding in |
| UDD4 | `chain-inbox/2026-12-08-upstream-dxvk/README.md:11` | touches S14.6: compare before folding in |
| UDD5 | `chain-inbox/2026-12-08-upstream-dxvk/README.md:12` | touches D14.15, O14.2, O14.5, S14.2: compare before folding in |
| UDD6 | `chain-inbox/2026-12-08-upstream-dxvk/README.md:13` | touches D14.30, D14.6, L14.16: compare before folding in |
| UDD7 | `chain-inbox/2026-12-08-upstream-dxvk/README.md:14` | touches D14.40, D16.18, O14.7: compare before folding in |
| UDD8 | `chain-inbox/2026-12-08-upstream-dxvk/README.md:15` | touches C14.4, D14.25: compare before folding in |
| VKD1 | `chain-inbox/2026-12-08-vulkan/README.md:9` | touches C11.8, D11.26, L11.17: compare before folding in |
| VKD2 | `chain-inbox/2026-12-08-vulkan/README.md:10` | touches C11.3, L11.9: compare before folding in |
| VKD3 | `chain-inbox/2026-12-08-vulkan/README.md:11` | touches C11.8, D11.26, L11.17: compare before folding in |
| VKD4 | `chain-inbox/2026-12-08-vulkan/README.md:12` | touches D11.27, L11.25: compare before folding in |
| VKD5 | `chain-inbox/2026-12-08-vulkan/README.md:13` | touches C14.6, O14.10: compare before folding in |
| VKD6 | `chain-inbox/2026-12-08-vulkan/README.md:14` | touches D11.39, D17.1, D17.10, S17.5: compare before folding in |
| VKD7 | `chain-inbox/2026-12-08-vulkan/README.md:15` | touches D11.19, L11.11, O11.1: compare before folding in |
| VKD8 | `chain-inbox/2026-12-08-vulkan/README.md:16` | touches B10.6, O11.13: compare before folding in |

## The queue (sections no chain line cites yet)

| Folder | Ready | Needs a label | Nothing |
|---|---|---|---|
| research | 7 | 126 | 21 |
| kit/wine | 0 | 3 | 0 |
| kit/gamenative | 0 | 3 | 0 |
| kit/manifests | 0 | 0 | 0 |
| research/pool | 1 | 6 | 1 |
| expert | 10 | 29 | 2 |
| research/12-fold7-heat-fix | 2 | 124 | 18 |
| research/13-banana-native | 9 | 15 | 8 |
| research/13-fold7-firmware-and-android | 10 | 8 | 3 |
| research/13-measurement-gaps | 6 | 56 | 10 |
| research/13-wine-proton | 9 | 6 | 3 |
| research/14-expert-measurement-gaps | 8 | 12 | 4 |
| research/adreno-830 | 39 | 179 | 54 |
| research/fps | 99 | 207 | 42 |
| research/gamenative | 25 | 9 | 2 |
| research/memory-maps | 23 | 8 | 3 |
| research/objects | 1 | 68 | 9 |
| research/turnip-adreno830 | 16 | 12 | 2 |
| research/upstream-dxvk | 128 | 22 | 8 |
| research/vulkan | 80 | 9 | 2 |
| expert/dolphin | 255 | 0 | 12 |
| expert/dxvk | 269 | 0 | 11 |
| expert/fex | 247 | 0 | 8 |
| expert/mesa | 294 | 0 | 2 |
| chain-inbox/2026-12-08-adreno-830 | 3 | 1 | 0 |
| chain-inbox/2026-12-08-audit-queue | 2 | 1 | 0 |
| chain-inbox/2026-12-08-expert-dolphin | 3 | 1 | 0 |
| chain-inbox/2026-12-08-expert-dxvk | 2 | 2 | 0 |
| chain-inbox/2026-12-08-expert-fex | 4 | 0 | 0 |
| chain-inbox/2026-12-08-expert-mesa | 2 | 2 | 0 |
| chain-inbox/2026-12-08-fps | 2 | 2 | 0 |
| chain-inbox/2026-12-08-pool-digest | 5 | 0 | 0 |
| chain-inbox/2026-12-08-upstream-dxvk | 1 | 3 | 0 |
| chain-inbox/2026-12-08-vulkan | 2 | 2 | 0 |
| chain-inbox/pool | 0 | 0 | 0 |
| all | 1564 | 916 | 225 |
