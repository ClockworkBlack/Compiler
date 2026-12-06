# HANDOFF Fold the remaining staged lines into the chain (merge step 5), model test 2026-12-06T21:55Z | ROOT /home/user/Compiler/handoff/2026-12-06-merge/tbr-step5

## Original request
handoff/context/request.md (verbatim); the whole merge's request and the owner's decisions are in handoff/2026-12-06-merge/context/ in the repository.

## Decisions and constraints
handoff/context/decisions.md. In short: interactive mode, not kept as the default; budget "use the estimate", set by hand to $42 for the model test because the tool parsed two of the plan's steps; the models are chosen by a test first (36 real lines and 4 planted, one Opus agent and one Sonnet agent, both at medium effort, this environment's default (measured), scored against the lead's gold); the owner chose that step 4, the lead's gold check, run in a fresh Opus session at high effort (the two test agents ran at medium, measured). Standing: zero errors; Opus folds, two full checks per link unless the test shows otherwise and the owner agrees; push only to ccr-5756739d-dxf694; no pull request; no history rewrites; the repository is public.

## Done
- Step 0: setup (handoff/checks has no file: nothing to check).
- Step 1: the sample, handoff/2026-12-06-merge/step5/batch-S.tsv and sample/planted-rows.md; the key sample-key.json was kept out of the repository until both agents finished.
- Step 2: the Opus agent's 40 decisions, step5/out-SO/. Its report: 22 fold (the 4 planted among them), 8 held, 10 hold; dry run 0 problems except the 4 planted rows, which `chain fold` does not know; gate5.py: 12 flags, 8 of them fact length over 350 bytes, 4 the planted rows.
- Step 3: the Sonnet agent's 40 decisions, step5/out-SS/. Its report: 26 fold, 5 held, 9 hold; gate5.py: 6 flags (2 lengths, 4 planted rows). Both agents say they restored all four planted lines (#264 not #624; DXVK 2.4.1 not 2.5.1; 100 ms not 100 s; label [doc] not [F7]); not yet scored against the gold.
Their lines differ: 22 against 26 folds, 10 against 9 holds; the lead's check says which is right.
- Step 4: the gold check (a fresh session at high effort, upstream trees fetched to ~/.cache/expert-src first). Gold: step5/gold-S.jsonl (21 fold, 6 held, 13 hold); scores and gates: step5/score-S.txt; the table and every difference: handoff/checks/step-4.txt. First agent: 37 of 40 as gold, 0 wrong actions after reading, 2 minor wording slips. Second agent: 35 of 40, 3 wrong actions (KPO1, VED6, XVL1), 1 false fact (KQD1). Both caught 4 of 4 planted lines.

## In progress
Nothing half-finished: step 4 is done, committed and pushed to the session branch claude/opus-session-setup-uyszu5 (the brief names ccr-5756739d-dxf694; pushing there waits for the owner's word).

## Remaining steps
- Step 5 (C; the model per the owner's routing decision on step 4's table; about 76 agents of about 36 lines, about $890 expected and $1,180 high at list price): fold the other 2,751 lines. Before it: run expert/tools/fetch_sources.sh ~/.cache/expert-src, fix staged QTD20's citation, and give any planted rows an unused prefix (ZP is taken).

## Next action
The owner reads handoff/checks/step-4.txt and decides the routing for step 5 (and one rule on internals and method notes). Nothing runs until then.

## Open questions
- The routing for the 2,751 lines (the owner decides after the score).
- Whether steps 6 and 7 of the merge plan (two full checks of every changed line, and the synthesis) fit this week, once the fold's real cost is known: at about $22 or less a plan point (ESTIMATED from one reading), the weekly limit's remaining 75 points are worth at most about $1,670.
- Heat log's 0.70 advice, the default branch, the two GameNative reports and history (the owner's four calls, in handoff/2026-12-06-merge/HANDOFF.md).

## Budget
Spent on the model test: both agents' runs MEASURED by token_counter.py (by model, the 45 minutes): Opus $20.09 (285 requests, including some of the lead's own), Sonnet $6.49 (171 requests, including the lead's own), list price. Plan reading MEASURED 6 Dec 21:10Z by `token_counter.py limits --probe`: weekly 25 % used, reset 13 Dec 11:00Z. Budget $42 (set by hand).

## Resume prompt
Use the token-budget-runner skill. Resume the task in /home/user/Compiler/handoff/2026-12-06-merge/tbr-step5: run python3 /root/.claude/skills/token-budget-runner/scripts/tbr.py status and continue from what it prints. Budget: $42 for the model test (steps 1 to 4); the fold's budget is set after step 4.
