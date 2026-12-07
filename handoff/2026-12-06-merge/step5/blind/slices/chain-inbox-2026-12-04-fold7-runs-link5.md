# chain-inbox/2026-12-04-fold7-runs, link 5: the phone's heat table, run A and run E (3–4 Dec)

> A frozen copy of the rows below, taken on 6 Dec 2026 so that folds running at the same time do not move them. The slice's meta block and notes are in `chain-inbox/2026-12-04-queue/chain-inbox-2026-12-04-fold7-runs-link5.md`.

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| QAD6 | Over adb on the Fold 7, `/sys/class/power_supply/battery/current_now` is Permission denied; `dumpsys battery` prints `current now` (4,302,812 µA while charging) and, per battery event, `current_avg`, voltage and temperature | [F7] | report | [chain-inbox/data](../../../../../chain-inbox/2026-12-04-fold7-runs/data.md), "The phone's own heat table and platform" | link 7: the bench's power reading must come from `dumpsys battery`, not sysfs |
| QAD19 | Run A: thermal status 0 at the save load (headroom 0.71), status 1 10 s later (0.84), status 2 at 35 s (0.92), status 3 at 2 min 55 s (1.00) | [F7] | repo | [chain-inbox/data](../../../../../chain-inbox/2026-12-04-fold7-runs/data.md), "Run A: bare phone, 1 December settings (Draw distance Auto, Keep cave walls on, cap 30 then 20)"; `timeline.tsv` run-a rows | link 5: far faster than O9.2's expectation of status 2 within 20 min; compare D5.33 (other phones 2–8 min) |
