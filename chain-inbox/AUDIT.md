# Audit of the pending research

Written by `python3 kit/f7.py chain prep` (or `chain audit`); do not edit by hand. It runs with no AI: fixed checks on every staged line in `chain-inbox/` before any is folded into `chain/`. A line that passes is well formed, not proven true: folding in still means reading it at its source.

- Staged lines: 154; pass: 154; fail: 0.
- Lines that touch an existing chain line (compare them first): 19.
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
| chain-inbox/pool | 0 | 0 | 0 |
| all | 1546 | 897 | 220 |
