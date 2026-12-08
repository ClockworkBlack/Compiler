# Audit of the pending research

Written by `python3 kit/f7.py chain prep` (or `chain audit`); do not edit by hand. It runs with no AI: fixed checks on every staged line in `chain-inbox/` before any is folded into `chain/`. A line that passes is well formed, not proven true: folding in still means reading it at its source.

- Staged lines: 462; pass: 462; fail: 0.
- Lines that touch an existing chain line (compare them first): 30.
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
| GD1 | `chain-inbox/2026-12-08-gemini-adreno830-methodology/data.md:7` | touches D11.3: compare before folding in |
| GD2 | `chain-inbox/2026-12-08-gemini-adreno830-methodology/data.md:8` | touches D11.6, D11.8: compare before folding in |
| GD3 | `chain-inbox/2026-12-08-gemini-adreno830-methodology/data.md:9` | touches D11.6: compare before folding in |
| GD5 | `chain-inbox/2026-12-08-gemini-adreno830-methodology/data.md:11` | touches D11.37, D11.52: compare before folding in |
| GD6 | `chain-inbox/2026-12-08-gemini-adreno830-methodology/data.md:12` | touches D15.15, L14.4: compare before folding in |
| GD7 | `chain-inbox/2026-12-08-gemini-adreno830-methodology/data.md:13` | touches S17.20: compare before folding in |
| GD8 | `chain-inbox/2026-12-08-gemini-adreno830-methodology/data.md:14` | touches D12.60, D12.67: compare before folding in |
| GD9 | `chain-inbox/2026-12-08-gemini-adreno830-methodology/data.md:15` | touches O12.1: compare before folding in |
| GD10 | `chain-inbox/2026-12-08-gemini-adreno830-methodology/data.md:16` | touches D12.22: compare before folding in |
| GD11 | `chain-inbox/2026-12-08-gemini-adreno830-methodology/data.md:17` | touches D3.21, L14.6: compare before folding in |
| GD12 | `chain-inbox/2026-12-08-gemini-adreno830-methodology/data.md:18` | touches D14.21: compare before folding in |
| GD14 | `chain-inbox/2026-12-08-gemini-adreno830-methodology/data.md:20` | touches D7.14: compare before folding in |
| GD15 | `chain-inbox/2026-12-08-gemini-adreno830-methodology/data.md:21` | touches D12.46, D15.15: compare before folding in |
| GD18 | `chain-inbox/2026-12-08-gemini-adreno830-methodology/data.md:24` | touches L12.10: compare before folding in |
| GD19 | `chain-inbox/2026-12-08-gemini-adreno830-methodology/data.md:25` | touches D10.32, D10.33: compare before folding in |
| GD21 | `chain-inbox/2026-12-08-gemini-adreno830-methodology/data.md:27` | touches D5.43: compare before folding in |

## Local clock times (allowed alone; never beside a public CI time)

RD4 (`chain-inbox/2026-12-04-fold7-runs/data.md:14`), RD6 (`chain-inbox/2026-12-04-fold7-runs/data.md:16`), RD38 (`chain-inbox/2026-12-04-fold7-runs/data.md:73`)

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
| research/14-expert-measurement-gaps | 8 | 10 | 4 |
| research/15-gemini-adreno830-methodology | 0 | 8 | 0 |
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
| chain-inbox/2026-12-08-gemini-adreno830-methodology | 1 | 9 | 2 |
| chain-inbox/pool | 0 | 0 | 0 |
| all | 1553 | 926 | 228 |
