# The judge: what it found

Written by `kit/judge/run.py` (the Chain judge workflow); do not edit by hand. A language model grades each staged data line in `chain-inbox/` on four questions: is the **label** right for where the figure came from, is it **one fact**, is it **faithful** to its source section, and does it agree with the **chain**. Each answer is pass, fail or cannot tell. Its verdicts count only in a run where it first scored 90 % or more on every question of the golden set's test split. It never edits a line; folding in stays the owner's step.

## Result first

- **Last run 2026-12-04** (measure): the gate **failed**. Test split: label 100 %, one fact 80 %, faithful 93 %, chain 87 %.
- Of 0 staged lines graded so far: 0 pass on all four, 0 have a fail, 0 have a 'cannot tell' and no fail.
- Cost of the run: 20 calls, 0 tokens, 4.9609 AI credits as the service reported them; models used: -.

## The golden set, run by run

Agreement with the expected answers. *Test* is the 15 items the prompt was never tuned on; the gate needs 90 % on each question there. *Cannot tell* is the agreement on the items whose right answer is 'cannot tell'.

| Run | Variant | Gate | Test: label · one fact · faithful · chain | Train (same) | Cannot tell (all items) | Tokens a line | Calls | Credits |
|---|---|---|---|---|---|---|---|---|
| 2026-12-04 19:58 | b5 (batch 5) | fail | 100 % · 80 % · 93 % · 87 % | 93 % · 80 % · 97 % · 88 % | 60 % · 100 % · 80 % | 0.0 | 15 | 2.9527 |
| 2026-12-04 19:58 | b15 (batch 15) | fail | 100 % · 87 % · 93 % · 87 % | 93 % · 77 % · 95 % · 92 % | 80 % · 60 % · 80 % | 0.0 | 5 | 2.0082 |

## Variants measured

| Variant | Gate | Tokens a line | Tokens a verdict | Calls | Retries | Minutes | Credits |
|---|---|---|---|---|---|---|---|
| b5 (batch 5) | fail | 0.0 | 0.0 | 15 | 0 | 3.85 | 2.9527 |
| b15 (batch 15) | fail | 0.0 | 0.0 | 5 | 0 | 3.22 | 2.0082 |

## Golden items the last run missed

| Item | Split | Question | Expected | Got | Its reason |
|---|---|---|---|---|---|
| G01 | train | label | pass | cannot tell | The excerpt identifies the client log but does not specify which device produced it. |
| G15 | train | one fact | pass | fail | It joins the screen size and pixel resolution, which are separate facts. |
| G19 | train | one fact | pass | fail | It joins the separate facts of a broken merge and a later finished version. |
| G21 | train | one fact | pass | fail | It joins the missing-libraries condition with the async benefit and its visual cost. |
| G22 | train | one fact | pass | fail | It joins the CPU-headroom estimate with the game's logic rate and working-set size. |
| B01 | train | one fact | pass | fail | It combines the device, performance comparison, percentage, and frame-rate figures. |
| B03 | train | one fact | pass | fail | It joins the separate facts of being merged in 6.10 and finished in 6.14. |
| B07 | train | one fact | pass | fail | It joins a performance finding with a different-chip measurement disclaimer. |
| B11 | train | one fact | fail | pass | It is one GTA V benchmark comparison with consistent fps units. |
| B16 | test | faithful | pass | fail | The source specifies 10,032 KiB, while the line omits the unit. |
| B21 | train | label | pass | fail | The figure comes from an aggregator’s submitted cpuinfo entry, not a named device’s measurement. |
| B23 | train | one fact | pass | fail | It combines step count and a clock range as separate facts. |
| B25 | test | one fact | pass | fail | It joins a percentage comparison with repeated FPS measurements. |
| B26 | train | one fact | pass | fail | It combines device, software, test, and failure timing. |
| B28 | train | chain | fail | cannot tell | The candidate's count is for Mesa main, not a stated matching upstream revision. |
| B29 | train | chain | fail | pass | D14.17 reports the same GTA V comparison and supports about 4% slower. |
| B30 | train | chain | fail | cannot tell | The candidates discuss loader availability or general pacing, not this driver's support. |
| B31 | test | chain | fail | pass | The candidate also identifies the loaded DLL as DXVK's, giving supporting code evidence. |
| B32 | train | one fact | pass | fail | It combines multiple separate flag-presence and flag-absence facts. |
| B32 | train | chain | fail | cannot tell | The matching flag lists are attributed to another device, while candidate Fold 7 readings are unread. |
| B33 | train | chain | fail | pass | The candidate concerns refresh-rate readings, not folding behavior during gameplay. |
| B34 | train | faithful | pass | fail | The line adds the Fold 7 as a target, which the excerpt does not specify. |
| B34 | train | chain | fail | pass | The candidates discuss other driver choices and do not contradict the KGSL-wait-fix recommendation. |
| U04 | train | label | cannot tell | fail | The excerpt names the Fold 7, not different hardware as required by [other]. |
| U05 | train | label | cannot tell | pass | The excerpt is documentation describing Android's phantom-process limit. |
| U05 | train | chain | pass | cannot tell | The candidate discusses the phantom-process limit but gives no child-process cap. |
| U08 | test | one fact | pass | fail | It combines multiple frame-rate figures with a separate percentage comparison. |
| U13 | train | one fact | pass | fail | It combines model, software version, kernel, page size, and issue date. |
| U13 | train | faithful | pass | fail | The excerpt's kernel string includes an omitted suffix after the stated prefix. |
| U14 | test | one fact | pass | fail | It combines device, GPU, game, driver, failure, timing, and issue reference. |
| U14 | test | chain | cannot tell | pass | The candidate concerns ray-query availability, not GPU-context invalidation. |

## The files

- `decisions.jsonl`: one record per verdict on a staged line (and per golden miss): the line, the verdict, its reason, the model, the prompt version, the tokens, the run.
- `calls.jsonl`: every request: the prompt version and a hash of the prompt (not its text), the items, status, retry, tokens, latency, credits and the quota the service reported.
- `errors.jsonl`: every failure (timeout, rate limit, quota, bad JSON, schema, HTTP) and what was done.
- `runs.json`: per run, the golden scores per question and split, the budget used and the model.
- `latest.json`: each staged line's last grading; `chain-inbox/AUDIT.md` shows it beside the script checks.

