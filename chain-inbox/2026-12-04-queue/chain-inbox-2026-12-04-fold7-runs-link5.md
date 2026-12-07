# chain-inbox/2026-12-04-fold7-runs, link 5: the phone's heat table, run A and run E (3–4 Dec)

> **Slice:** `chain-inbox-2026-12-04-fold7-runs-link5` · **Prefix:** `QA` · **Sections:** 6 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 1 of 4 data lines (as staged: 34 of 39) (repo)

> **Folded into the chain on 6 Dec 2026:** QAD1, QAD2 and QAD3 are held by D5.251 and D5.252; QAD4 is chain D10.57, D10.59 (the kernel is held by D10.172); QAD5 is D10.61, D10.62; QAD6 is held by D5.258; QAD7 is held by D5.60; QAD8 is held by D5.199; QAD9 is D5.215 (recounted: 93, 21 and 12 of 147 lines); QAD10 and QAD23 are D5.216; QAD11 is D18.102; QAD12 and QAD13 are D5.217; QAD14 is D5.67, D5.68; QAD15 and QAD16 are D5.218; QAD17 is D5.219 (the title screen's pace lines read 0.71–0.78, not only 0.72–0.74); QAD18 is D5.220; QAD19 is held by D5.251 and D5.253; QAD20 is D5.75, D5.76 (corrected: GPU cap 525–1,100, CPU caps from 960); QAD21 and QAD22 are D5.77, D5.78, D5.79, D5.80 (fps and GPU are in D5.253); QAD24 and QAD35's memory are D5.221; QAD25 is D5.222; QAD26 is D5.85, D5.159; QAD27 is D5.87, D5.91; QAD28 is D5.223; QAD29 is D5.89, D5.90; QAD30 is D5.91, D5.92, D5.93; QAD31 is D5.94, D5.95, D5.96 (78 status-0 lines, 0.68–0.74, not 72); QAD32 is D5.97 (the overlay reads 15–24 °C, not 17–21); QAD33 and QAD34 are D5.98, D5.99, D5.100, D20.41; QAD35's battery is D5.224 (the 24 % is RR7's, the thermal dump at the end of run E, `2026-12-04-0342-thermalservice-after-run-e.txt`; the log's last overlay line reads 28 %); QAD36 is D5.103, D5.104; QAD37 is D24.25; QAD38 is D24.26; QAD39 is D10.63, D10.64, D18.54, D18.55. QAL1 is L5.71; QAL2 is held by L5.65; QAL3 by L5.79; QAL4 by L5.80; QAL5 is L20.7, L11.34, D20.39, C20.6; QAL6 by L10.38 and L10.43; QAL7 is L18.27. QAO1 is O9.14; QAO2 is held by O9.40; QAO3 is held by D10.174 and D10.55 (RAM Plus off stays an A/B for later). The staged-only logic QAD32 and QAD34 became L5.72, and QAD35's power became L5.73.

The first readings of the Fold 7's own heat table and the first two Ocarina sessions from a status-0 start. The most important finding contradicts C5.13: at thermal status 0 the same app got the top CPU clocks (3,532 / 4,473 MHz) at headroom 0.73 and under, so the 1,996 / 1,958 MHz pair is a warm-skin step, not a fixed policy ceiling. The second: the village view from Link's porch ran 12 fps at status 0 with every cap at its top (48.5 ms of GPU, 43 ms of host CPU a frame), so outdoors at Draw distance Auto is limited by work, not heat. Checked lines were re-read in the stored logs, thermal dumps and the staging folder's `timeline.tsv`; lines from the owner's terminal or doctor bundle, which are not stored, stay `report`. Local clock times are given as times after the save loaded.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| The phone's own heat table and platform | [chain-inbox/data](../../chain-inbox/2026-12-04-fold7-runs/data.md), "The phone's own heat table and platform" | QAD1–QAD7 | D5.38 (severe line only), D5.39, D11.12 (gpuclk refused) |
| The clocks against headroom, at thermal status 0 | [chain-inbox/data](../../chain-inbox/2026-12-04-fold7-runs/data.md), "The clocks against headroom, at thermal status 0" | QAD8–QAD10 | D5.42 (the 1,996 / 1,958 pair at 0.82) |
| Warm-up, charging and rest | [chain-inbox/data](../../chain-inbox/2026-12-04-fold7-runs/data.md), "Warm-up, charging and rest" | QAD11–QAD17 | — |
| Run A: bare phone, 1 December settings (Draw distance Auto, Keep cave walls on, cap 30 then 20) | [chain-inbox/data](../../chain-inbox/2026-12-04-fold7-runs/data.md), "Run A: bare phone, 1 December settings (Draw distance Auto, Keep cave walls on, cap 30 then 20)" | QAD18–QAD26 | — |
| Run E: as run A, plus the Black Shark Magnetic Cooler 6 Pro | [chain-inbox/data](../../chain-inbox/2026-12-04-fold7-runs/data.md), "Run E: as run A, plus the Black Shark Magnetic Cooler 6 Pro" | QAD27–QAD35 | S5.1 (the cooler, untested) |
| Other | [chain-inbox/data](../../chain-inbox/2026-12-04-fold7-runs/data.md), "Other" | QAD36–QAD39 | D5.40 (a status-2 start notice existed in build 4) |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| QAD6 | Over adb on the Fold 7, `/sys/class/power_supply/battery/current_now` is Permission denied; `dumpsys battery` prints `current now` (4,032,812 µA while charging) and, per battery event, `current_avg`, voltage and temperature | [F7] | report | [chain-inbox/data](../../chain-inbox/2026-12-04-fold7-runs/data.md), "The phone's own heat table and platform" | link 7: the bench's power reading must come from `dumpsys battery`, not sysfs |
| QAD19 | Run A: thermal status 0 at the save load (headroom 0.71), status 1 10 s later (0.84), status 2 at 35 s (0.92), status 3 at 2 min 55 s (1.00) | [F7] | repo | [chain-inbox/data](../../chain-inbox/2026-12-04-fold7-runs/data.md), "Run A: bare phone, 1 December settings (Draw distance Auto, Keep cave walls on, cap 30 then 20)"; `timeline.tsv` run-a rows | link 5: far faster than O9.2's expectation of status 2 within 20 min; compare D5.33 (other phones 2–8 min) |
| QAD37 | Black Shark's companion app Shark Arsenal (`com.blackshark.flutter_toolbox`, Google Play) holds install-time grants `AD_ID`, `ACCESS_ADSERVICES_AD_ID`, `ACCESS_ADSERVICES_ATTRIBUTION`, `freemme.permission.msa`, `RECEIVE_BOOT_COMPLETED`, `REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`; no runtime permission was granted when read | [F7] | report | [chain-inbox/data](../../chain-inbox/2026-12-04-fold7-runs/data.md), "Other" | link 5: the cooler works without the app (run E used the button) |
| QAD38 | The Black Shark Magnetic Cooler 6 Pro's manual: modes Overclocking (the default when unconfigured), Intelligent, Silent, Custom; one press cycles, a double press switches lighting, a long press turns it off; it needs a 40 W or larger charger; a stick-on plate for phones without magnets | [vendor] | report | [chain-inbox/data](../../chain-inbox/2026-12-04-fold7-runs/data.md), "Other" | link 5: corrects S5.1's "low mode, automatic or medium, max" to the real mode names |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|
| QAL2 | The 1,996 / 1,958 MHz pair at status 0 came only in run E's house (0.73–0.80; corrected 5 Dec, as RL2): the same app got 3,532 / 4,473 MHz at 0.73 and under. C5.13's "policy, not heat" does not hold | QAD8, QAD28, D5.42, D5.16 | link 5: contradicts C5.13 and L5.26 (the chain lines are older) |
| QAL3 | A start at 0.70 buys 10–35 s under this game: status 1 came 10 s after the save loaded, status 2 at 35 s, and status 3 within 3 min; on the bare phone the session then sits at the severe line | QAD19, QAD20 | link 5: refines C5.4 and O9.2's expectation |
| QAL4 | In Link's house at a 30 cap the cooler turned status 3 and 21.9 fps into status 0 and 29–30 fps, from a cooler start (0.60 against 0.70) and before the AC minutes | QAD21, QAD30, QAD28, QAD29 | link 7: first support for C7.1's 30 in light scenes, with a cooler |
| QAL6 | Memory is a standing cost: about 5 GiB of the game sits in compressed swap and MemAvailable falls to 0.9–1.1 GiB in both play runs, and 4.7 GiB was in swap minutes after a restart (corrected 5 Dec, as RL7) | QAD7, QAD24, QAD35, QAD5 | link 5: bears on C5.12's restart step (a restart does not keep the swap low) |

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|
| QAO2 | The village view at Draw distance Medium (150) and Short (80) with Fog Light on a cool phone | Run C of the proof plan, porch view, one setting per session | phone, cool start | whether less work a frame reaches 20 fps outdoors (C7.1, C5.4) |
| QAO3 | Whether the swap is zram only and whether RAM Plus off changes MemAvailable and heat | `/proc/swaps` is refused; read Settings › Device care › Memory › RAM Plus, test off for one session | phone | whether swap is a heat source (QAL6) |

## Corrections found

- `chain-inbox/2026-12-04-fold7-runs/data.md`, "Run A…" (RD20) gives the GPU cap at status 3 as 607–1,050 MHz and the CPU caps from 1,785 / 1,689; `timeline.tsv` holds 525–967 MHz at status 3 and CPU caps down to 960 MHz. Staged correctly as QAD20.
- The same file, "The clocks against headroom…" (RD9), gives run E's house GPU cap at 0.76–0.80 as 900–967 MHz; `timeline.tsv` also holds 832 MHz on 12 of 120 lines. Staged as QAD9.
- The same file and run E's notes say the after-run-E dump's cached block "repeats run A's values"; it repeats AP 50.3 °C but its cached skin reads 37.6 °C (status 0), not 45.0. Staged as QAD33.
- Checked again on 4 Dec against `timeline.tsv`, by script: QAD8 (the top CPU clocks reach headroom 0.77, not 0.73; the 2,400 to 2,745 MHz pairs start at 0.68, not 0.76), QAD20 (headroom from 0.94, GPU cap up to 1,100 MHz, CPU caps up to 2,918 / 3,283) and QAD31 (the last status-0 stretch is 78 lines, with the top CPU pair on 64) were set to what the timeline holds; QAD26's "far faster than D5.34's model" was wrong and now says so (28 % of the skin's excess gone in 3.0 min against the model's 40 %). The table is in the folder's [README](../2026-12-04-fold7-runs/README.md), "Staged twice".
- Every QA line of this slice stages a fact that the folder's own RD line also stages (RD27 and RD43 apart): fold in one of each pair.
