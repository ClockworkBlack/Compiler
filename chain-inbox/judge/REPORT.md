# The judge: what it found

Written by `kit/judge/run.py` (the Chain judge workflow); do not edit by hand. A language model grades each staged data line in `chain-inbox/` on four questions: is the **label** right for where the figure came from, is it **one fact**, is it **faithful** to its source section, and does it agree with the **chain**. Each answer is pass, fail or cannot tell. Its verdicts count only in a run where it first scored 90 % or more on every question of the golden set's test split. It never edits a line; folding in stays the owner's step.

## Result first

- **Last run 2026-12-04** (measure): the gate **failed**. Test split: label 87 %, one fact 100 %, faithful 100 %, chain 87 %.
- Of 0 staged lines graded so far: 0 pass on all four, 0 have a fail, 0 have a 'cannot tell' and no fail.
- Cost of the run: 20 calls, 0 tokens, 4.6122 AI credits as the service reported them; models used: -.

## The golden set, run by run

Agreement with the expected answers. *Test* is the 15 items the prompt was never tuned on; the gate needs 90 % on each question there. *Cannot tell* is the agreement on the items whose right answer is 'cannot tell'.

| Run | Variant | Gate | Test: label · one fact · faithful · chain | Train (same) | Cannot tell (all items) | Tokens a line | Calls | Credits |
|---|---|---|---|---|---|---|---|---|
| 2026-12-04 19:58 | b5 (batch 5) | fail | 100 % · 80 % · 93 % · 87 % | 93 % · 80 % · 97 % · 88 % | 60 % · 100 % · 80 % | 0.0 | 15 | 2.9527 |
| 2026-12-04 19:58 | b15 (batch 15) | fail | 100 % · 87 % · 93 % · 87 % | 93 % · 77 % · 95 % · 92 % | 80 % · 60 % · 80 % | 0.0 | 5 | 2.0082 |
| 2026-12-04 20:10 | b5 (batch 5) | fail | 87 % · 100 % · 100 % · 87 % | 87 % · 97 % · 100 % · 90 % | 0 % · 100 % · 80 % | 0.0 | 15 | 2.9058 |
| 2026-12-04 20:10 | b15 (batch 15) | pass | 93 % · 93 % · 93 % · 100 % | 93 % · 92 % · 98 % · 93 % | 0 % · 100 % · 100 % | 0.0 | 5 | 1.7064 |

## Variants measured

| Variant | Gate | Tokens a line | Tokens a verdict | Calls | Retries | Minutes | Credits |
|---|---|---|---|---|---|---|---|
| b5 (batch 5) | fail | 0.0 | 0.0 | 15 | 0 | 3.2 | 2.9058 |
| b15 (batch 15) | pass | 0.0 | 0.0 | 5 | 0 | 2.92 | 1.7064 |

## Golden items the last run missed

| Item | Split | Question | Expected | Got | Its reason |
|---|---|---|---|---|---|
| B11 | train | one fact | fail | pass | It gives one comparison of paired ARM64EC and x86-64 frame-rate figures. |
| B27 | train | chain | pass | cannot tell | D10.12 records a threshold but gives no value to compare. |
| B28 | train | chain | fail | cannot tell | D17.9 concerns Mesa main, not necessarily the same driver or code version. |
| B29 | train | one fact | pass | fail | It combines the separate finding that only one measurement was found with its performance result. |
| B29 | train | chain | fail | pass | D14.17 reports the same comparison and an approximately 4% slowdown. |
| B30 | train | chain | fail | cannot tell | The candidates describe loader availability and app use, not the owner's driver's support under matching settings. |
| B31 | test | chain | fail | pass | D14.15 records the same probe and identifies the DLL as DXVK's. |
| B33 | train | chain | fail | pass | The candidates do not address pipeline bursts or skipped draws during Ocarina screen changes. |
| B34 | train | chain | fail | pass | The candidates do not contradict this general D3D12 driver recommendation. |
| U01 | train | label | cannot tell | fail | The project's measured notes default to the owner's Fold 7, not other hardware. |
| U02 | test | label | cannot tell | fail | The project's measured notes default to the owner's Fold 7, not other hardware. |
| U03 | train | label | cannot tell | fail | The project's measured notes default to the owner's Fold 7, not other hardware. |
| U04 | train | label | cannot tell | fail | The source explicitly places the measured GPU gain on Fold 7, not another Snapdragon device. |
| U05 | train | label | cannot tell | fail | The source explicitly places the measured gain on Fold 7, not other hardware. |
| U06 | train | label | pass | cannot tell | The excerpt gives Fold 7 results but does not identify the source of the S25 Ultra figure. |
| U07 | train | label | pass | cannot tell | The excerpt does not identify the device or report this frame-rate result. |
| U08 | test | label | pass | cannot tell | The excerpt discusses build documentation but does not establish the source of these measurements. |
| U09 | train | label | pass | cannot tell | The excerpt does not report this result or identify its source device. |
| U10 | train | label | pass | cannot tell | The excerpt does not mention the FEX load finding or its measurement source. |
| U14 | test | chain | cannot tell | pass | The candidate addresses DXGI memory figures, not this image heap claim. |

## The files

- `decisions.jsonl`: one record per verdict on a staged line (and per golden miss): the line, the verdict, its reason, the model, the prompt version, the tokens, the run.
- `calls.jsonl`: every request: the prompt version and a hash of the prompt (not its text), the items, status, retry, tokens, latency, credits and the quota the service reported.
- `errors.jsonl`: every failure (timeout, rate limit, quota, bad JSON, schema, HTTP) and what was done.
- `runs.json`: per run, the golden scores per question and split, the budget used and the model.
- `latest.json`: each staged line's last grading; `chain-inbox/AUDIT.md` shows it beside the script checks.

## The stager (Part 2)



