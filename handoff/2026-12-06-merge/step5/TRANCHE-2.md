# Step 5, tranche 2: the plan (7 Dec 2026)

The owner's answers, 7 Dec: **the whole queue** as the budget (about 28 plan points, about 510 usd at the calibrated 18.1 usd a point, ESTIMATED; [CALIBRATION.md](CALIBRATION.md)); **Interactive mode** (I ask before changing the plan or the budget, and report after each wave); **the lead's checks on Opus** (the fold agents stay Opus at high effort, as in tranche 1).

## The queue

2,325 staged lines: the 2,360 left after tranche 1 less the 35 it decided or deferred (24 kept staged, 11 deferred). They include the 264 lines of the blind test (their gold is in `blind/`), the 70 lines of the pilot batch P and 28 of the sample S that were never folded.

`batch-V01.tsv` to `batch-V69.tsv` (listed in `batches-V.json`): 69 batches of 34 lines (1,963 data, 215 logic, 147 open items). Ordered by link, then by the first source file each line cites, then data before logic, conclusions and open items. Staged copies of one fact usually cite one source, so twins now land in the same batch (tranche 1's lesson).

## The run

- **Waves of seven batches**, ten waves in all (V01–V07, V08–V14, ...), each batch one Opus agent at high effort with [BRIEF.md](BRIEF.md) as it stands.
- **After each wave:** the lead's checks as in tranche 1 (`gate5.py`, `review.py`, every flag and every unsure line at its sources, `dupcheck.py` against the chain as it stands, `merge5.py`, dry run, write, regenerate, tests, one commit a batch), then a report to the owner with the weekly reading before the next wave.
- **Twin lines in a later batch** (the tranche 1 record names two in L05a, now in V batches) are held or cut to what is new.
- **Deferred lines** (11, in `deferred-T*.jsonl`) run with the batch that folds their premises.
- **Stop rule:** the budget is the weekly limit's reading, not the estimate. Before each wave, `token_counter.py limits --probe`; stop and ask if a wave takes more than 4 points, or if the reading would pass 80 % before the queue ends.
