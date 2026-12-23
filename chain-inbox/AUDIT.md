# Audit of the pending research

Written by `python3 kit/f7.py chain prep` (or `chain audit`); do not edit by hand. It runs with no AI: fixed checks on every staged line in `chain-inbox/` before any is folded into `chain/`. A line that passes is well formed, not proven true: folding in still means reading it at its source.

- Staged lines: 2333; pass: 2333; fail: 0.
- Lines that touch an existing chain line (compare them first): 54.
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
| ERD1 | `chain-inbox/2026-12-11-enhanced-launcher-7014/README.md:11` | touches D8.24: compare before folding in |
| ERD42 | `chain-inbox/2026-12-11-enhanced-launcher-7014/README.md:52` | possible local clock time; touches C5.1: compare before folding in |
| ERD45 | `chain-inbox/2026-12-11-enhanced-launcher-7014/README.md:55` | touches O10.2: compare before folding in |
| IHD7 | `chain-inbox/2026-12-13-installer-hang/README.md:15` | touches D13.31: compare before folding in |
| IHD28 | `chain-inbox/2026-12-13-installer-hang/README.md:36` | touches D16.45: compare before folding in |
| IHD31 | `chain-inbox/2026-12-13-installer-hang/README.md:39` | touches B8.3, D8.16: compare before folding in |
| GD1 | `chain-inbox/2026-12-14-gameplay-mode/README.md:18` | touches D13.56, S17.16: compare before folding in |
| GD2 | `chain-inbox/2026-12-14-gameplay-mode/README.md:19` | touches D13.56, L13.12: compare before folding in |
| GD4 | `chain-inbox/2026-12-14-gameplay-mode/README.md:21` | touches D4.11, L4.6: compare before folding in |
| GD5 | `chain-inbox/2026-12-14-gameplay-mode/README.md:22` | touches D14.13, L14.10, S14.4: compare before folding in |
| GD6 | `chain-inbox/2026-12-14-gameplay-mode/README.md:23` | touches D17.17, S14.3: compare before folding in |
| GD7 | `chain-inbox/2026-12-14-gameplay-mode/README.md:24` | touches L17.4, S15.8: compare before folding in |
| GD9 | `chain-inbox/2026-12-14-gameplay-mode/README.md:26` | touches L13.14: compare before folding in |
| GD10 | `chain-inbox/2026-12-14-gameplay-mode/README.md:27` | touches C7.3: compare before folding in |
| GD11 | `chain-inbox/2026-12-14-gameplay-mode/README.md:28` | touches S17.16: compare before folding in |
| GD13 | `chain-inbox/2026-12-14-gameplay-mode/README.md:30` | touches C8.5: compare before folding in |
| GD14 | `chain-inbox/2026-12-14-gameplay-mode/README.md:31` | touches B17.1, L17.2: compare before folding in |
| GD17 | `chain-inbox/2026-12-14-gameplay-mode/README.md:34` | touches D13.56: compare before folding in |
| GD18 | `chain-inbox/2026-12-14-gameplay-mode/README.md:35` | touches C5.13, D4.11: compare before folding in |
| SYD1 | `chain-inbox/2026-12-14-graphics-sync/README.md:18` | touches D15.38: compare before folding in |
| SYD2 | `chain-inbox/2026-12-14-graphics-sync/README.md:19` | touches D17.38: compare before folding in |
| SYD3 | `chain-inbox/2026-12-14-graphics-sync/README.md:20` | touches D15.41: compare before folding in |
| SYD7 | `chain-inbox/2026-12-14-graphics-sync/README.md:24` | touches D16.10, D16.50: compare before folding in |
| SYD8 | `chain-inbox/2026-12-14-graphics-sync/README.md:25` | touches D16.49: compare before folding in |
| UD15 | `chain-inbox/2026-12-14-usb-gameplay-icu/README.md:31` | touches C15.3: compare before folding in |
| UD16 | `chain-inbox/2026-12-14-usb-gameplay-icu/README.md:32` | touches D17.16: compare before folding in |
| WLD2 | `chain-inbox/2026-12-15-wrapper-loader-console/README.md:20` | touches D16.23, O16.5: compare before folding in |
| MRD13 | `chain-inbox/2026-12-16-memory-research/README.md:28` | touches D10.17, D10.55: compare before folding in |
| MRD181 | `chain-inbox/2026-12-16-memory-research/README.md:196` | no source cell; no link named; touches D12.36, D12.37, D17.44: compare before folding in |
| MRD196 | `chain-inbox/2026-12-16-memory-research/README.md:211` | no source cell; no link named; touches D15.5: compare before folding in |
| MRD225 | `chain-inbox/2026-12-16-memory-research/README.md:240` | no source cell; no link named; touches D10.50: compare before folding in |
| MRD227 | `chain-inbox/2026-12-16-memory-research/README.md:242` | no source cell; no link named; touches D10.50, O11.10: compare before folding in |
| MRD228 | `chain-inbox/2026-12-16-memory-research/README.md:243` | no source cell; no link named; touches D10.50: compare before folding in |
| MRD229 | `chain-inbox/2026-12-16-memory-research/README.md:244` | no source cell; no link named; touches D10.50: compare before folding in |
| MRD234 | `chain-inbox/2026-12-16-memory-research/README.md:249` | no source cell; no link named; touches D10.50: compare before folding in |
| MRD235 | `chain-inbox/2026-12-16-memory-research/README.md:250` | no source cell; no link named; touches D18.14: compare before folding in |
| MRD241 | `chain-inbox/2026-12-16-memory-research/README.md:256` | no source cell; no link named; touches D12.60: compare before folding in |
| MRD249 | `chain-inbox/2026-12-16-memory-research/README.md:264` | no source cell; no link named; touches L17.2: compare before folding in |
| MRD277 | `chain-inbox/2026-12-16-memory-research/README.md:292` | no source cell; no link named; touches L14.21: compare before folding in |
| PMD6 | `chain-inbox/2026-12-18-pace-monitors/README.md:21` | touches C14.5: compare before folding in |

## Local clock times (allowed alone; never beside a public CI time)

RD4 (`chain-inbox/2026-12-04-fold7-runs/data.md:14`), RD6 (`chain-inbox/2026-12-04-fold7-runs/data.md:16`), RD38 (`chain-inbox/2026-12-04-fold7-runs/data.md:73`), ERD27 (`chain-inbox/2026-12-11-enhanced-launcher-7014/README.md:37`), ERD28 (`chain-inbox/2026-12-11-enhanced-launcher-7014/README.md:38`), ERD34 (`chain-inbox/2026-12-11-enhanced-launcher-7014/README.md:44`), ERD35 (`chain-inbox/2026-12-11-enhanced-launcher-7014/README.md:45`), ERD42 (`chain-inbox/2026-12-11-enhanced-launcher-7014/README.md:52`), WLD21 (`chain-inbox/2026-12-15-wrapper-loader-console/README.md:39`), WLD32 (`chain-inbox/2026-12-15-wrapper-loader-console/README.md:50`), WLD33 (`chain-inbox/2026-12-15-wrapper-loader-console/README.md:51`), WLD120 (`chain-inbox/2026-12-15-wrapper-loader-console/README.md:138`), WLD123 (`chain-inbox/2026-12-15-wrapper-loader-console/README.md:139`), WLD133 (`chain-inbox/2026-12-15-wrapper-loader-console/README.md:149`), WLD135 (`chain-inbox/2026-12-15-wrapper-loader-console/README.md:151`), WLD136 (`chain-inbox/2026-12-15-wrapper-loader-console/README.md:152`), WLD137 (`chain-inbox/2026-12-15-wrapper-loader-console/README.md:153`), WLD138 (`chain-inbox/2026-12-15-wrapper-loader-console/README.md:154`), WLD150 (`chain-inbox/2026-12-15-wrapper-loader-console/README.md:166`), WLD151 (`chain-inbox/2026-12-15-wrapper-loader-console/README.md:167`), WLL50 (`chain-inbox/2026-12-15-wrapper-loader-console/README.md:228`), MRD17 (`chain-inbox/2026-12-16-memory-research/README.md:32`), MRD26 (`chain-inbox/2026-12-16-memory-research/README.md:41`), MRD35 (`chain-inbox/2026-12-16-memory-research/README.md:50`), MRD39 (`chain-inbox/2026-12-16-memory-research/README.md:54`), MRD41 (`chain-inbox/2026-12-16-memory-research/README.md:56`), MRD42 (`chain-inbox/2026-12-16-memory-research/README.md:57`), MRD45 (`chain-inbox/2026-12-16-memory-research/README.md:60`), MRD46 (`chain-inbox/2026-12-16-memory-research/README.md:61`), MRD49 (`chain-inbox/2026-12-16-memory-research/README.md:64`), MRD50 (`chain-inbox/2026-12-16-memory-research/README.md:65`), MRD51 (`chain-inbox/2026-12-16-memory-research/README.md:66`), MRD52 (`chain-inbox/2026-12-16-memory-research/README.md:67`), MRD53 (`chain-inbox/2026-12-16-memory-research/README.md:68`), MRD56 (`chain-inbox/2026-12-16-memory-research/README.md:71`), MRD57 (`chain-inbox/2026-12-16-memory-research/README.md:72`), MRD60 (`chain-inbox/2026-12-16-memory-research/README.md:75`), MRD61 (`chain-inbox/2026-12-16-memory-research/README.md:76`), MRD62 (`chain-inbox/2026-12-16-memory-research/README.md:77`), MRD64 (`chain-inbox/2026-12-16-memory-research/README.md:79`), MRD67 (`chain-inbox/2026-12-16-memory-research/README.md:82`), MRD69 (`chain-inbox/2026-12-16-memory-research/README.md:84`), MRD75 (`chain-inbox/2026-12-16-memory-research/README.md:90`), MRD97 (`chain-inbox/2026-12-16-memory-research/README.md:112`), MRD98 (`chain-inbox/2026-12-16-memory-research/README.md:113`), MRD99 (`chain-inbox/2026-12-16-memory-research/README.md:114`), MRD100 (`chain-inbox/2026-12-16-memory-research/README.md:115`), MRD101 (`chain-inbox/2026-12-16-memory-research/README.md:116`), MRD110 (`chain-inbox/2026-12-16-memory-research/README.md:125`), MRD117 (`chain-inbox/2026-12-16-memory-research/README.md:132`), MRD120 (`chain-inbox/2026-12-16-memory-research/README.md:135`), MRD125 (`chain-inbox/2026-12-16-memory-research/README.md:140`), MRD142 (`chain-inbox/2026-12-16-memory-research/README.md:157`), MRD147 (`chain-inbox/2026-12-16-memory-research/README.md:162`), MRD149 (`chain-inbox/2026-12-16-memory-research/README.md:164`), MRD150 (`chain-inbox/2026-12-16-memory-research/README.md:165`), MRD152 (`chain-inbox/2026-12-16-memory-research/README.md:167`), MRD182 (`chain-inbox/2026-12-16-memory-research/README.md:197`), MRD204 (`chain-inbox/2026-12-16-memory-research/README.md:219`), MRD224 (`chain-inbox/2026-12-16-memory-research/README.md:239`), MRD230 (`chain-inbox/2026-12-16-memory-research/README.md:245`), MRD245 (`chain-inbox/2026-12-16-memory-research/README.md:260`), MRD255 (`chain-inbox/2026-12-16-memory-research/README.md:270`), MRD281 (`chain-inbox/2026-12-16-memory-research/README.md:296`), MRD282 (`chain-inbox/2026-12-16-memory-research/README.md:297`), MRD286 (`chain-inbox/2026-12-16-memory-research/README.md:301`), MRD287 (`chain-inbox/2026-12-16-memory-research/README.md:302`), MRD289 (`chain-inbox/2026-12-16-memory-research/README.md:304`), MRD290 (`chain-inbox/2026-12-16-memory-research/README.md:305`), MRD291 (`chain-inbox/2026-12-16-memory-research/README.md:306`), MRD292 (`chain-inbox/2026-12-16-memory-research/README.md:307`), MRD294 (`chain-inbox/2026-12-16-memory-research/README.md:309`), MRD296 (`chain-inbox/2026-12-16-memory-research/README.md:311`), MRD298 (`chain-inbox/2026-12-16-memory-research/README.md:313`), MRD299 (`chain-inbox/2026-12-16-memory-research/README.md:314`), MRD300 (`chain-inbox/2026-12-16-memory-research/README.md:315`), MRD302 (`chain-inbox/2026-12-16-memory-research/README.md:317`), MRD308 (`chain-inbox/2026-12-16-memory-research/README.md:323`), MRD310 (`chain-inbox/2026-12-16-memory-research/README.md:325`), MRD311 (`chain-inbox/2026-12-16-memory-research/README.md:326`), MRD312 (`chain-inbox/2026-12-16-memory-research/README.md:327`), MRD313 (`chain-inbox/2026-12-16-memory-research/README.md:328`), MRD319 (`chain-inbox/2026-12-16-memory-research/README.md:334`), MRD321 (`chain-inbox/2026-12-16-memory-research/README.md:336`), MRD322 (`chain-inbox/2026-12-16-memory-research/README.md:337`), MRD323 (`chain-inbox/2026-12-16-memory-research/README.md:338`), MRD328 (`chain-inbox/2026-12-16-memory-research/README.md:343`), MRD329 (`chain-inbox/2026-12-16-memory-research/README.md:344`), MRD335 (`chain-inbox/2026-12-16-memory-research/README.md:350`), MRD354 (`chain-inbox/2026-12-16-memory-research/README.md:369`), MRD360 (`chain-inbox/2026-12-16-memory-research/README.md:375`), MRD367 (`chain-inbox/2026-12-16-memory-research/README.md:382`), MRD371 (`chain-inbox/2026-12-16-memory-research/README.md:386`), MRD412 (`chain-inbox/2026-12-16-memory-research/README.md:427`), MRD413 (`chain-inbox/2026-12-16-memory-research/README.md:428`), MRL51 (`chain-inbox/2026-12-16-memory-research/README.md:501`), MRL131 (`chain-inbox/2026-12-16-memory-research/README.md:581`), MRO57 (`chain-inbox/2026-12-16-memory-research/README.md:690`), PMD14 (`chain-inbox/2026-12-18-pace-monitors/README.md:29`), PMD16 (`chain-inbox/2026-12-18-pace-monitors/README.md:31`), PMD18 (`chain-inbox/2026-12-18-pace-monitors/README.md:33`), PMO6 (`chain-inbox/2026-12-18-pace-monitors/README.md:64`)

## The queue (sections no chain line cites yet)

| Folder | Ready | Needs a label | Nothing |
|---|---|---|---|
| research | 9 | 127 | 21 |
| kit/wine | 10 | 34 | 2 |
| kit/gamenative | 0 | 9 | 0 |
| kit/manifests | 0 | 0 | 0 |
| research/pool | 1 | 5 | 0 |
| expert | 10 | 29 | 2 |
| research/12-fold7-heat-fix | 8 | 133 | 18 |
| research/13-banana-native | 9 | 15 | 8 |
| research/13-fold7-firmware-and-android | 10 | 8 | 3 |
| research/13-measurement-gaps | 9 | 56 | 10 |
| research/13-wine-proton | 9 | 6 | 3 |
| research/14-expert-measurement-gaps | 12 | 13 | 6 |
| research/14-gemini-measurement-gaps | 39 | 0 | 7 |
| research/15-gameplay-mode-spec-check | 10 | 11 | 1 |
| research/15-gemini-adreno830-methodology | 0 | 8 | 0 |
| research/15-gemini-platform-and-observability | 19 | 13 | 0 |
| research/16-usb-gameplay-icu-spec-check | 8 | 8 | 1 |
| research/17-graphics-sync-spec-check | 8 | 6 | 0 |
| research/18-any-game-options-and-frame-generation | 3 | 2 | 1 |
| research/19-gamescope-driver-spec-check | 3 | 1 | 1 |
| research/20-fsr-runner-wave-size | 2 | 2 | 0 |
| research/21-gamescope-payload-and-wave32 | 3 | 2 | 0 |
| research/22-ray-query-stub-and-dx-sync | 2 | 3 | 1 |
| research/23-xstate-context-fault | 5 | 1 | 1 |
| research/24-wrapper-loader-and-console | 5 | 4 | 1 |
| research/25-gpu-time-on-turnip | 4 | 2 | 1 |
| research/26-gta-vi-steady-fps | 6 | 7 | 1 |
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
| chain-inbox/2026-12-11-enhanced-launcher-7014 | 3 | 0 | 0 |
| chain-inbox/2026-12-13-installer-hang | 3 | 0 | 0 |
| chain-inbox/2026-12-13-installer-mode | 1 | 2 | 0 |
| chain-inbox/2026-12-14-gameplay-mode | 3 | 0 | 0 |
| chain-inbox/2026-12-14-graphics-sync | 3 | 0 | 0 |
| chain-inbox/2026-12-14-usb-gameplay-icu | 3 | 0 | 0 |
| chain-inbox/2026-12-15-any-game-options | 2 | 1 | 0 |
| chain-inbox/2026-12-15-fsr-runner | 2 | 1 | 0 |
| chain-inbox/2026-12-15-gamescope-driver | 2 | 1 | 0 |
| chain-inbox/2026-12-15-gamescope-payload | 3 | 0 | 0 |
| chain-inbox/2026-12-15-ray-query-stub | 2 | 1 | 0 |
| chain-inbox/2026-12-15-wrapper-loader-console | 3 | 0 | 0 |
| chain-inbox/2026-12-15-xstate-fault | 2 | 1 | 0 |
| chain-inbox/2026-12-16-memory-research | 3 | 0 | 0 |
| chain-inbox/2026-12-17-shader-census | 3 | 0 | 0 |
| chain-inbox/2026-12-18-pace-monitors | 2 | 1 | 0 |
| chain-inbox/pool | 0 | 0 | 0 |
| all | 1731 | 1036 | 248 |
