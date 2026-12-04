# The judge: what it found

Written by `kit/judge/run.py` (the Chain judge workflow); do not edit by hand. A language model grades each staged data line in `chain-inbox/` on four questions: is the **label** right for where the figure came from, is it **one fact**, is it **faithful** to its source section, and does it agree with the **chain**. Each answer is pass, fail or cannot tell. Its verdicts count only in a run where it first scored 90 % or more on every question of the golden set's test split. It never edits a line; folding in stays the owner's step.

## Result first

- **Last run 2026-12-04** (measure): the gate **failed**. Test split: label 93 %, one fact 93 %, faithful 100 %, chain 93 %.
- Of 0 staged lines graded so far: 0 pass on all four, 0 have a fail, 0 have a 'cannot tell' and no fail.
- Cost of the run: 20 calls, 0 tokens, 4.6913 AI credits as the service reported them; models used: gpt-6-luna, mai-code-2-flash.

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
| 2026-12-04 20:29 | b5 (batch 5) | pass | 93 % · 93 % · 100 % · 93 % | 88 % · 93 % · 98 % · 93 % | 100 % · 100 % · 80 % | - | 15 | 2.8099 |
| 2026-12-04 20:29 | b15 (batch 15) | fail | 93 % · 93 % · 93 % · 87 % | 90 % · 95 % · 100 % · 95 % | 80 % · 100 % · 60 % | - | 5 | 1.8813 |

## Variants measured

| Variant | Gate | Tokens a line | Tokens a verdict | Calls | Retries | Minutes | Credits |
|---|---|---|---|---|---|---|---|
| b5 (batch 5) | pass | - | - | 15 | 0 | 3.41 | 2.8099 |
| b15 (batch 15) | fail | - | - | 5 | 0 | 2.83 | 1.8813 |

## Golden items the last run missed

| Item | Split | Question | Expected | Got | Its reason |
|---|---|---|---|---|---|
| G15 | train | one fact | pass | fail | Screen size and pixel resolution are separate quantities that could each stand alone. |
| B11 | train | one fact | fail | pass | It makes one GTA V comparison using a pair and its baseline. |
| B14 | train | one fact | fail | pass | It gives one screen's size and resolution together as a single specification. |
| B16 | test | one fact | fail | pass | It states one inferred tile-memory allocation. |
| B29 | train | chain | fail | pass | The candidate reports the same GTA V comparison and approximately 4% difference. |
| B30 | train | chain | fail | cannot tell | The candidates discuss Android 16's loader and other pacing context, not this owner's driver's support. |
| B33 | train | chain | fail | pass | Neither candidate addresses folding or unfolding during an Ocarina session. |
| B34 | train | label | pass | fail | The excerpt directly gives this recommendation, rather than presenting it as an inference. |
| B34 | train | faithful | pass | fail | The excerpt does not specify the Fold 7 as the device for this recommendation. |
| B34 | train | chain | fail | pass | Neither candidate contradicts the recommendation to use a build with the KGSL wait fix. |
| B35 | train | label | pass | fail | The excerpt directly gives this recommendation, rather than presenting it as an inference. |
| B36 | train | label | pass | fail | The excerpt directly documents the substitution, rather than presenting it as an inference. |
| U06 | train | label | pass | cannot tell | The excerpt does not identify the source or device for the 52.3% figure. |
| U07 | train | label | pass | cannot tell | The excerpt does not identify the source or device for the frame-rate figures. |
| U08 | test | label | pass | cannot tell | The excerpt does not identify the source or device for the benchmark figures. |
| U09 | train | label | pass | cannot tell | The excerpt does not identify the device or source for the glitch finding. |
| U10 | train | label | pass | cannot tell | The excerpt does not mention this FEX measurement or its device. |
| U13 | train | one fact | pass | fail | It combines two separate readings: the kernel version and page size. |
| U14 | test | chain | cannot tell | pass | The candidate concerns DXGI video memory and budget, not the image heap. |

## The files

- `decisions.jsonl`: one record per verdict on a staged line (and per golden miss): the line, the verdict, its reason, the model, the prompt version, the tokens, the run.
- `calls.jsonl`: every request: the prompt version and a hash of the prompt (not its text), the items, status, retry, tokens, latency, credits and the quota the service reported.
- `errors.jsonl`: every failure (timeout, rate limit, quota, bad JSON, schema, HTTP) and what was done.
- `runs.json`: per run, the golden scores per question and split, the budget used and the model.
- `latest.json`: each staged line's last grading; `chain-inbox/AUDIT.md` shows it beside the script checks.

## The stager (Part 2)



