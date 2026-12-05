# Audit of the pending research

Written by `python3 kit/f7.py chain prep` (or `chain audit`); do not edit by hand. It runs with no AI: fixed checks on every staged line in `chain-inbox/` before any is folded into `chain/`. A line that passes is well formed, not proven true: folding in still means reading it at its source.

- Staged lines: 263; pass: 263; fail: 0.
- Lines that touch an existing chain line (compare them first): 61.
- Checks: a unique ID in the inbox's form; a label on every data line; every relative link opens; every chain ID named exists; no time zone, local clock time, e-mail address, home path or serial.

## Touches the chain

| ID | Where | Notes |
|---|---|---|
| GD1 | `chain-inbox/2026-12-04-grading/README.md:11` | touches B16.3, D16.38, O16.1: compare before folding in |
| GD2 | `chain-inbox/2026-12-04-grading/README.md:12` | touches C18.6: compare before folding in |
| GD3 | `chain-inbox/2026-12-04-grading/README.md:13` | touches B13.5, B13.6, C13.3, C8.2, L13.10: compare before folding in |
| GD4 | `chain-inbox/2026-12-04-grading/README.md:14` | touches C11.6, L11.3: compare before folding in |
| GD5 | `chain-inbox/2026-12-04-grading/README.md:15` | touches C5.13: compare before folding in |
| GD6 | `chain-inbox/2026-12-04-grading/README.md:16` | touches D5.10, D5.9: compare before folding in |
| GD7 | `chain-inbox/2026-12-04-grading/README.md:17` | touches C15.1: compare before folding in |
| GD8 | `chain-inbox/2026-12-04-grading/README.md:18` | touches C7.8: compare before folding in |
| GD9 | `chain-inbox/2026-12-04-grading/README.md:19` | touches C7.6: compare before folding in |
| GD11 | `chain-inbox/2026-12-04-grading/README.md:21` | touches D8.15, D8.16: compare before folding in |
| GD12 | `chain-inbox/2026-12-04-grading/README.md:22` | touches D5.18: compare before folding in |
| MD1 | `chain-inbox/2026-12-04-merged-branches/README.md:11` | touches B8.2, D16.34, D8.46: compare before folding in |
| MD2 | `chain-inbox/2026-12-04-merged-branches/README.md:12` | touches C8.6: compare before folding in |
| MD10 | `chain-inbox/2026-12-04-merged-branches/README.md:20` | touches C11.5: compare before folding in |
| MD11 | `chain-inbox/2026-12-04-merged-branches/README.md:21` | touches D5.5, D7.2: compare before folding in |
| MD12 | `chain-inbox/2026-12-04-merged-branches/README.md:22` | touches C7.6: compare before folding in |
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
| KD1 | `chain-inbox/2026-12-05-kit-caps/README.md:11` | touches D5.43: compare before folding in |
| TD1 | `chain-inbox/2026-12-05-probe-tiles/README.md:11` | no link named; touches C15.1, C15.5, L14.18, O12.1: compare before folding in |

## Checks against the evidence (`chain verify`)

Each check reads the evidence itself (the phone's stored logs and dumps, the probe's result, the kit's code, the patch folders) and recomputes what the lines it guards say. 23 checks: 20 pass, 0 fail, 3 skipped (the build refs need `chain verify --refs`).

Guards: the lines the evidence must keep true. Contradicts: the lines it shows wrong as written, while the check passes.

| Check | Result | Guards | Contradicts | What it found |
|---|---|---|---|---|
| V1 | pass | GD5, GL3 | C5.13, L7.22, RL1, RL2, RC4 | medians as stated |
| V2 | pass | GD4, GL4, RD32, RL5, grading of 4 Dec: README item 1 | C11.6, L11.3 | as stated: line 12958 at status 1; 188 dense lines, 11.9 fps at status 0, 1 and 2, recording 83.85 ms against 48.6 ms of GPU |
| V3 | pass | GD6, GL2, grading of 4 Dec: README items 3 and 4; file 03, H1 | D5.9, RD43 | A title 2.1-4.1 W; A play 6.0-6.8 W; E 8.1-8.9 W; run E 0.83 points a minute, 8.5 W |
| V4 | pass | GD12, GL6 | - | as stated |
| V5 | pass | L5.6, L5.9, C5.3, D5.18, STATE: The phone (SEVERE 45.0 °C; read on 3 Dec: the heat table) | D5.38, O9.1 | the same table in all three dumps |
| V6 | pass | D5.16, D5.3, STATE: The phone (CPU cap 1,996 / 1,958) | - | 26 lines at status 4; GPU caps [160, 222] |
| V7 | pass | D18.44, C6.6, STATE: Ocarina (its row: the warm-up's end line) | - | prewarm: 3286 of 3476 in 4.7 s |
| V8 | pass | D8.27, D14.15, C15.1, STATE: GTA V Enhanced (its row: 12_0, shader model 6.6), STATE: DXVK on this phone | - | as stated |
| V10 | pass | L5.9, S18.12, KD1, KC1, STATE: Open items (1: headroom 0.70, battery 35 °C) | C5.7, D5.43 | 8 readings judged as stated |
| V11 | pass | C7.6, L7.11, D7.14, L7.19, STATE: Decisions (an interval over 1 s fails a floor verdict), STATE: Open items (5: `--minutes` still 10; a verdict needs 21 or more) | - | freeze in minute 2 fail, freeze in minute 1 strict, 21 minutes strict, 20 minutes void, the default void |
| V12 | pass | GD8 | - | B's spread twice A's: 'B wins' |
| V13 | pass | GD9 | - | cmd_report calls summarise_dir(args.run_dir); summarise_dir reads overruns only from extra |
| V14 | pass | GD10 | - | _now() wrote the offset +14:00 in a zone 14 hours ahead |
| V15 | pass | GD7, GL5, GO3, TD1, STATE: GTA V Enhanced (its row: tiled resources created, no tile mapped) | C15.1, L14.18 | 2 Dec run: no tile test; the probe maps tiles 3 times and reads an unmapped one |
| V16 | pass | C5.3, D16.32, STATE: GameNative F7 patches (0001's heat step at 0.80, 13 Kotlin tests) | - | THERMAL_STEP_HEADROOM 0.80; 13 tests |
| V17 | pass | C6.4, L5.11, D6.23, STATE: Banana Native F7 build 4 (0.85; Automatic settings off by default) | - | as stated |
| V20 | pass | STATE: GameNative F7 patches (the range) | - | the folder holds 0001–0006; STATE.md says 0001–0006 |
| V21 | pass | D13.7, STATE: F7 Wine (12 patches) | - | 12 patches, 0001–0012 |
| V22 | pass | C6.1, C6.4, STATE: Banana Native F7 build 3 (0001–0014; build 4 adds 0015) | - | 15 patches, 0001–0015 |
| V30 | pass | STATE: Kit (the number of tests) | - | 230 tests, 49 in test_chain, test_search and test_verify; STATE.md says 230 and 49 |
| V40 | skip | GD1, GL1, MD3, STATE: GameNative F7 patches (the hand-over ref) | D16.38, B16.3 | needs the network (--refs) |
| V41 | skip | GD2, C18.6, STATE: Licence of the Banana Native F7 builds | - | needs the network (--refs) |
| V42 | skip | STATE: Banana Native F7 build 4 (the hand-over ref holds build 4's tree again) | - | needs the network (--refs) |

Staged lines, by what the evidence says of them:
- wrong as written (fold in the correction, not the line): RD43, RL1, RL2, RC4;
- held: RD32, RL5, GD4, GD5, GD6, GD7, GD8, GD9, GD10, GD12, GL2, GL3, GL4, GL5, GL6, GO3, KD1, KC1, TD1;
- unproven while their check fails or cannot run: GD1, GD2, GL1, MD3.

## Local clock times (allowed alone; never beside a public CI time)

RD4 (`chain-inbox/2026-12-04-fold7-runs/data.md:14`), RD6 (`chain-inbox/2026-12-04-fold7-runs/data.md:16`), RD38 (`chain-inbox/2026-12-04-fold7-runs/data.md:73`), ED45 (`chain-inbox/2026-12-05-exam/README.md:55`), ED54 (`chain-inbox/2026-12-05-exam/README.md:64`), EB2 (`chain-inbox/2026-12-05-exam/README.md:139`)

## The queue (sections no chain line cites yet)

| Folder | Ready | Needs a label | Nothing |
|---|---|---|---|
| research | 8 | 128 | 21 |
| kit/wine | 0 | 3 | 0 |
| kit/gamenative | 0 | 3 | 0 |
| kit/manifests | 0 | 0 | 0 |
| research/pool | 1 | 5 | 0 |
| expert | 10 | 29 | 2 |
| research/12-fold7-heat-fix | 4 | 126 | 16 |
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
| chain-inbox/2026-12-04-grading | 2 | 1 | 0 |
| chain-inbox/2026-12-04-merged-branches | 1 | 1 | 0 |
| chain-inbox/2026-12-05-exam | 2 | 0 | 0 |
| chain-inbox/2026-12-05-kit-caps | 1 | 1 | 0 |
| chain-inbox/2026-12-05-probe-tiles | 1 | 0 | 0 |
| chain-inbox/pool | 0 | 0 | 0 |
| all | 1551 | 902 | 220 |
