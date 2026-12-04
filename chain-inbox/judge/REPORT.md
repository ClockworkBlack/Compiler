# The judge: what it found

Written by `kit/judge/run.py` (the Chain judge workflow); do not edit by hand. A language model grades each staged data line in `chain-inbox/` on four questions: is the **label** right for where the figure came from, is it **one fact**, is it **faithful** to its source section, and does it agree with the **chain**. Each answer is pass, fail or cannot tell. Its verdicts count only in a run where it first scored 90 % or more on every question of the golden set's test split. It never edits a line; folding in stays the owner's step.

## Result first

- **Last run 2026-12-04** (measure): the gate **failed**. Test split: label 93 %, one fact 100 %, faithful 93 %, chain 87 %.
- Of 0 staged lines graded so far: 0 pass on all four, 0 have a fail, 0 have a 'cannot tell' and no fail.
- Cost of the run: 20 calls, 0 tokens, 4.8413 AI credits as the service reported them; model used: auto.

## The golden set, run by run

Agreement with the expected answers. *Test* is the 15 items the prompt was never tuned on; the gate needs 90 % on each question there. *Cannot tell* is the agreement on the items whose right answer is 'cannot tell'.

| Run | Variant | Gate | Test: label · one fact · faithful · chain | Train (same) | Cannot tell (all items) | Tokens a line | Calls | Credits |
|---|---|---|---|---|---|---|---|---|
| 2026-12-04 19:58 | b5 (batch 5) | fail | 100 % · 80 % · 93 % · 87 % | 93 % · 80 % · 97 % · 88 % | 60 % · 100 % · 80 % | 0.0 | 15 | 2.9527 |
| 2026-12-04 19:58 | b15 (batch 15) | fail | 100 % · 87 % · 93 % · 87 % | 93 % · 77 % · 95 % · 92 % | 80 % · 60 % · 80 % | 0.0 | 5 | 2.0082 |
| 2026-12-04 20:10 | b5 (batch 5) | fail | 87 % · 100 % · 100 % · 87 % | 87 % · 97 % · 100 % · 90 % | 0 % · 100 % · 80 % | 0.0 | 15 | 2.9058 |
| 2026-12-04 20:10 | b15 (batch 15) | pass | 93 % · 93 % · 93 % · 100 % | 93 % · 92 % · 98 % · 93 % | 0 % · 100 % · 100 % | 0.0 | 5 | 1.7064 |
| 2026-12-04 20:20 | b5 (batch 5) | fail | 93 % · 100 % · 93 % · 87 % | 88 % · 95 % · 95 % · 95 % | 60 % · 100 % · 80 % | 0.0 | 15 | 2.9482 |
| 2026-12-04 20:20 | b15 (batch 15) | fail | 93 % · 93 % · 100 % · 80 % | 90 % · 93 % · 100 % · 92 % | 100 % · 100 % · 80 % | 0.0 | 5 | 1.8931 |

## Variants measured

| Variant | Gate | Tokens a line | Tokens a verdict | Calls | Retries | Minutes | Credits |
|---|---|---|---|---|---|---|---|
| b5 (batch 5) | fail | 0.0 | 0.0 | 15 | 0 | 3.47 | 2.9482 |
| b15 (batch 15) | fail | 0.0 | 0.0 | 5 | 0 | 2.56 | 1.8931 |

## Golden items the last run missed

| Item | Split | Question | Expected | Got | Its reason |
|---|---|---|---|---|---|
| G01 | train | label | pass | cannot tell | The excerpt identifies client logs but does not say whose device produced them. |
| G15 | train | one fact | pass | fail | It combines two independently reportable measurements: screen size and pixel resolution. |
| G22 | train | one fact | pass | fail | It combines the CPU-headroom estimate with a separate GPU-limit finding. |
| B11 | train | one fact | fail | pass | It gives one FPS comparison for the AYN Thor build pair. |
| B29 | train | chain | fail | pass | The candidate reports about 4% slower on the same device and game. |
| B31 | test | chain | fail | pass | The candidate also identifies the loaded DLL as DXVK’s. |
| B33 | train | chain | fail | pass | The candidates concern refresh rate and thermal behavior, not pipeline or draw effects. |
| B34 | train | faithful | pass | fail | The excerpt does not specify the Fold 7 as the device for this recommendation. |
| B34 | train | chain | fail | pass | The candidates discuss other driver choices and fixes, not the KGSL wait fix. |
| U01 | train | faithful | pass | cannot tell | The 5.7 FPS result and disabled-WINEESYNC condition match, but the excerpt does not identify GTA V. |
| U02 | test | faithful | pass | cannot tell | The RAM figure and 1080p condition match, but the excerpt does not identify GTA V. |
| U03 | train | faithful | pass | cannot tell | The crash count and TSO condition match, but the excerpt does not identify GTA V. |
| U04 | train | label | cannot tell | fail | The excerpt attributes the measured gain to the Fold 7, not another 8 Elite device. |
| U05 | train | label | cannot tell | fail | The excerpt attributes the measured result to the Fold 7, not different hardware. |
| U06 | train | label | pass | cannot tell | The excerpt does not give the 52.3% figure or say where it came from. |
| U07 | train | label | pass | cannot tell | The excerpt does not give the frame-rate figure or identify its source. |
| U08 | test | label | pass | cannot tell | The excerpt does not give these frame rates or their measurement origin. |
| U09 | train | label | pass | cannot tell | The excerpt does not state where this finding came from. |
| U10 | train | label | pass | cannot tell | The excerpt does not give this performance finding or its measurement origin. |
| U14 | test | chain | cannot tell | pass | Candidates concern DXGI memory and budget figures, not this BN heap reading. |

## The files

- `decisions.jsonl`: one record per verdict on a staged line (and per golden miss): the line, the verdict, its reason, the model, the prompt version, the tokens, the run.
- `calls.jsonl`: every request: the prompt version and a hash of the prompt (not its text), the items, status, retry, tokens, latency, credits and the quota the service reported.
- `errors.jsonl`: every failure (timeout, rate limit, quota, bad JSON, schema, HTTP) and what was done.
- `runs.json`: per run, the golden scores per question and split, the budget used and the model.
- `latest.json`: each staged line's last grading; `chain-inbox/AUDIT.md` shows it beside the script checks.

## The stager (Part 2)



