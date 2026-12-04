# The judge: what it found

Written by `kit/judge/run.py` (the Chain judge workflow); do not edit by hand. A language model grades each staged data line in `chain-inbox/` on four questions: is the **label** right for where the figure came from, is it **one fact**, is it **faithful** to its source section, and does it agree with the **chain**. Each answer is pass, fail or cannot tell. Its verdicts count only in a run where it first scored 90 % or more on every question of the golden set's test split. It never edits a line; folding in stays the owner's step.

## Result first

- **Last run 2026-12-04** (measure): the gate **failed**. Test split: label 93 %, one fact 93 %, faithful 100 %, chain 93 %.
- Of 0 staged lines graded so far: 0 pass on all four, 0 have a fail, 0 have a 'cannot tell' and no fail.
- Cost of the run: 20 calls, 0 tokens, 4.741 AI credits as the service reported them; model used: auto.

## The golden set, run by run

Agreement with the expected answers. *Test* is the 15 items the prompt was never tuned on; the gate needs 90 % on each question there. *Cannot tell* is the agreement on the items whose right answer is 'cannot tell'.

| Run | Variant | Gate | Test: label · one fact · faithful · chain | Train (same) | Cannot tell (all items) | Tokens a line | Calls | Credits |
|---|---|---|---|---|---|---|---|---|
| 2026-12-04 19:58 | b5 (batch 5) | fail | 100 % · 80 % · 93 % · 87 % | 93 % · 80 % · 97 % · 88 % | 60 % · 100 % · 80 % | 0.0 | 15 | 2.9527 |
| 2026-12-04 19:58 | b15 (batch 15) | fail | 100 % · 87 % · 93 % · 87 % | 93 % · 77 % · 95 % · 92 % | 80 % · 60 % · 80 % | 0.0 | 5 | 2.0082 |
| 2026-12-04 20:10 | b5 (batch 5) | fail | 87 % · 100 % · 100 % · 87 % | 87 % · 97 % · 100 % · 90 % | 0 % · 100 % · 80 % | 0.0 | 15 | 2.9058 |
| 2026-12-04 20:10 | b15 (batch 15) | pass | 93 % · 93 % · 93 % · 100 % | 93 % · 92 % · 98 % · 93 % | 0 % · 100 % · 100 % | 0.0 | 5 | 1.7064 |
| 2026-12-04 20:58 | b5 (batch 5) | pass | 93 % · 93 % · 100 % · 93 % | 85 % · 95 % · 98 % · 93 % | 80 % · 100 % · 80 % | 0.0 | 15 | 2.7627 |
| 2026-12-04 20:58 | b15 (batch 15) | fail | 93 % · 93 % · 100 % · 80 % | 92 % · 93 % · 100 % · 95 % | 100 % · 100 % · 80 % | 0.0 | 5 | 1.9782 |

## Variants measured

| Variant | Gate | Tokens a line | Tokens a verdict | Calls | Retries | Minutes | Credits |
|---|---|---|---|---|---|---|---|
| b5 (batch 5) | pass | 0.0 | 0.0 | 15 | 0 | 3.12 | 2.7627 |
| b15 (batch 15) | fail | 0.0 | 0.0 | 5 | 0 | 2.75 | 1.9782 |

## Golden items the last run missed

| Item | Split | Question | Expected | Got | Its reason |
|---|---|---|---|---|---|
| G01 | train | label | pass | cannot tell | The excerpt gives the log entry but does not identify which device produced it. |
| B03 | train | one fact | pass | fail | It combines the driver's initial merge status with its later completion version and date. |
| B11 | train | one fact | fail | pass | The fps pair and its comparison form one tied performance finding. |
| B14 | train | one fact | fail | pass | It gives one display specification, with the diagonal and dimensions belonging together. |
| B16 | test | one fact | fail | pass | It makes one claim about Turnip's tile-memory allocation. |
| B21 | train | faithful | fail | pass | The excerpt's flag list includes lrcpc. |
| B24 | train | label | pass | fail | The excerpt attributes hardware ray tracing to Qualcomm, not software-only ray tracing. |
| B29 | train | chain | fail | pass | The candidate reports about 4% slower on an 8 Gen 2 in GTA V. |
| B30 | train | chain | fail | cannot tell | The candidates discuss loader properties and app use, not this driver's support on the owner's build. |
| B33 | train | chain | fail | pass | The candidates cover refresh rate and thermal behavior, not pipeline bursts during folding. |
| B34 | train | label | pass | fail | The excerpt directly gives this recommendation, rather than a worked-out inference. |
| B34 | train | chain | fail | pass | Neither candidate contradicts the KGSL wait-fix recommendation. |
| B35 | train | label | pass | fail | The excerpt directly states this recommendation, rather than a worked-out inference. |
| B36 | train | label | pass | fail | The excerpt directly states the substitution, rather than a worked-out inference. |
| U04 | train | label | cannot tell | fail | The excerpt attributes the gain to Fold 7, not another Snapdragon 8 Elite device. |
| U06 | train | label | pass | cannot tell | The excerpt does not identify the source or device for 52.3%. |
| U07 | train | label | pass | cannot tell | The excerpt does not identify the device or source of the frame-rate figures. |
| U08 | test | label | pass | cannot tell | The excerpt does not identify the source or device for the performance figures. |
| U09 | train | label | pass | cannot tell | The excerpt does not identify the device or source of the glitch finding. |
| U14 | test | chain | cannot tell | pass | The candidate does not record the same image-heap quantity or a conflicting finding. |

## The files

- `decisions.jsonl`: one record per verdict on a staged line (and per golden miss): the line, the verdict, its reason, the model, the prompt version, the tokens, the run.
- `calls.jsonl`: every request: the prompt version and a hash of the prompt (not its text), the items, status, retry, tokens, latency, credits and the quota the service reported.
- `errors.jsonl`: every failure (timeout, rate limit, quota, bad JSON, schema, HTTP) and what was done.
- `runs.json`: per run, the golden scores per question and split, the budget used and the model.
- `latest.json`: each staged line's last grading; `chain-inbox/AUDIT.md` shows it beside the script checks.

## The stager (Part 2)



