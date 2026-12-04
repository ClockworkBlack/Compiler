# Audit of the pending research

Written by `python3 kit/f7.py chain prep` (or `chain audit`); do not edit by hand. It runs with no AI: fixed checks on every staged line in `chain-inbox/` before any is folded into `chain/`. A line that passes is well formed, not proven true: folding in still means reading it at its source.

- Staged lines: 157; pass: 157; fail: 0.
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
| SD2 | `chain-inbox/2026-12-04-sonnet-max-research-village-encoder/README.md:16` | touches L11.3: compare before folding in |
| SD8 | `chain-inbox/2026-12-04-sonnet-max-research-village-encoder/README.md:22` | touches D10.51: compare before folding in |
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
| chain-inbox/2026-12-04-fold7-runs | 6 | 5 | 2 |
| chain-inbox/2026-12-04-merged-branches | 1 | 1 | 0 |
| chain-inbox/2026-12-04-sonnet-max-research-village-encoder | 1 | 4 | 0 |
| chain-inbox/2026-12-04-upstream-check-and-fixes | 3 | 0 | 0 |
| chain-inbox/pool | 0 | 0 | 0 |
| all | 1546 | 902 | 220 |
