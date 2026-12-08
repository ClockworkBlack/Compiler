# Audit of the pending research

Written by `python3 kit/f7.py chain prep` (or `chain audit`); do not edit by hand. It runs with no AI: fixed checks on every staged line in `chain-inbox/` before any is folded into `chain/`. A line that passes is well formed, not proven true: folding in still means reading it at its source.

- Staged lines: 272; pass: 272; fail: 0.
- Lines that touch an existing chain line (compare them first): 4.
- Checks: a unique ID in the inbox's form; a label on every data line; every relative link opens; every chain ID named exists; no time zone, local clock time, e-mail address, home path or serial.

## Touches the chain

| ID | Where | Notes |
|---|---|---|
| GAD7 | `chain-inbox/2026-12-08-gemini-security/README.md:39` | touches D4.47: compare before folding in |
| GBD8 | `chain-inbox/2026-12-08-gemini-security/README.md:40` | touches B4.2: compare before folding in |
| GCD7 | `chain-inbox/2026-12-08-gemini-security/README.md:41` | touches D18.48: compare before folding in |
| GCD8 | `chain-inbox/2026-12-08-gemini-security/README.md:42` | touches D18.48: compare before folding in |

## The queue (sections no chain line cites yet)

| Folder | Ready | Needs a label | Nothing |
|---|---|---|---|
| research | 8 | 57 | 7 |
| kit/wine | 0 | 3 | 0 |
| kit/gamenative | 0 | 0 | 0 |
| kit/manifests | 0 | 0 | 0 |
| research/pool | 1 | 6 | 1 |
| expert | 10 | 29 | 2 |
| research/12-fold7-heat-fix | 0 | 83 | 11 |
| research/13-banana-native | 9 | 15 | 8 |
| research/13-fold7-firmware-and-android | 10 | 8 | 3 |
| research/13-measurement-gaps | 6 | 56 | 10 |
| research/13-wine-proton | 9 | 6 | 3 |
| research/14-expert-measurement-gaps | 8 | 12 | 4 |
| research/15-gemini-platform-and-observability | 11 | 9 | 0 |
| research/adreno-830 | 34 | 111 | 39 |
| research/fps | 75 | 197 | 37 |
| research/gamenative | 25 | 9 | 2 |
| research/memory-maps | 23 | 8 | 3 |
| research/objects | 1 | 58 | 6 |
| research/turnip-adreno830 | 14 | 12 | 2 |
| research/upstream-dxvk | 110 | 21 | 7 |
| research/vulkan | 61 | 9 | 2 |
| expert/dolphin | 226 | 0 | 9 |
| expert/dxvk | 245 | 0 | 8 |
| expert/fex | 229 | 0 | 5 |
| expert/mesa | 266 | 0 | 2 |
| chain-inbox/2026-12-08-gemini-security | 1 | 2 | 1 |
| chain-inbox/pool | 0 | 0 | 0 |
| all | 1382 | 711 | 172 |
