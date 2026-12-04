# Audit of the pending research

Written by `python3 kit/f7.py chain prep` (or `chain audit`); do not edit by hand. It runs with no AI: fixed checks on every staged line in `chain-inbox/` before any is folded into `chain/`. A line that passes is well formed, not proven true: folding in still means reading it at its source.

- Staged lines: 125; pass: 125; fail: 0.
- Lines that touch an existing chain line (compare them first): 11.
- Checks: a unique ID in the inbox's form; a label on every data line; every relative link opens; every chain ID named exists; no time zone, local clock time, e-mail address, home path or serial.

## Touches the chain

| ID | Where | Notes |
|---|---|---|
| MD1 | `chain-inbox/2026-12-04-merged-branches/README.md:11` | touches B8.2, D16.34, D8.46: compare before folding in |
| MD2 | `chain-inbox/2026-12-04-merged-branches/README.md:12` | touches C8.6: compare before folding in |
| MD10 | `chain-inbox/2026-12-04-merged-branches/README.md:20` | touches C11.5: compare before folding in |
| MD11 | `chain-inbox/2026-12-04-merged-branches/README.md:21` | touches D5.5, D7.2: compare before folding in |
| MD12 | `chain-inbox/2026-12-04-merged-branches/README.md:22` | touches C7.6: compare before folding in |
| HAD1 | `chain-inbox/2026-12-04-queue-12-fold7-heat-fix-link5/README.md:13` | possible local clock time; touches D5.11: compare before folding in |
| HAD2 | `chain-inbox/2026-12-04-queue-12-fold7-heat-fix-link5/README.md:14` | touches D5.11: compare before folding in |
| HAD5 | `chain-inbox/2026-12-04-queue-12-fold7-heat-fix-link5/README.md:17` | touches D5.11: compare before folding in |
| HAD7 | `chain-inbox/2026-12-04-queue-12-fold7-heat-fix-link5/README.md:19` | touches D5.7: compare before folding in |
| HAD8 | `chain-inbox/2026-12-04-queue-12-fold7-heat-fix-link5/README.md:20` | touches D5.21: compare before folding in |
| HAD12 | `chain-inbox/2026-12-04-queue-12-fold7-heat-fix-link5/README.md:24` | possible local clock time; touches D5.25: compare before folding in |

## Local clock times (allowed alone; never beside a public CI time)

RD4 (`chain-inbox/2026-12-04-fold7-runs/data.md:14`), RD6 (`chain-inbox/2026-12-04-fold7-runs/data.md:16`), RD38 (`chain-inbox/2026-12-04-fold7-runs/data.md:73`), HAD1 (`chain-inbox/2026-12-04-queue-12-fold7-heat-fix-link5/README.md:13`), HAD12 (`chain-inbox/2026-12-04-queue-12-fold7-heat-fix-link5/README.md:24`)

## The queue (sections no chain line cites yet)

| Folder | Ready | Needs a label | Nothing |
|---|---|---|---|
| research | 7 | 123 | 21 |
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
| chain-inbox/2026-12-04-fold7-runs | 6 | 5 | 2 |
| chain-inbox/2026-12-04-merged-branches | 1 | 1 | 0 |
| chain-inbox/2026-12-04-queue-12-fold7-heat-fix-link5 | 1 | 1 | 0 |
| chain-inbox/pool | 0 | 0 | 0 |
| all | 1543 | 898 | 220 |
