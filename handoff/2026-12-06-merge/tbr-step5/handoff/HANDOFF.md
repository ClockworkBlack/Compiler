# HANDOFF Fold the remaining staged lines into the chain (merge step 5), tranche 2 ready 2026-12-07T03:35Z | ROOT /home/user/Compiler/handoff/2026-12-06-merge/tbr-step5

## Original request
handoff/context/request.md (verbatim); the whole merge's request and the owner's decisions are in handoff/2026-12-06-merge/context/ in the repository.

## Decisions and constraints
handoff/context/decisions.md (verbatim, last entry 7 Dec 03:31 UTC). In short:
- Tranche 2 budget: the whole queue, about 28 plan points (about 510 usd at list price, ESTIMATED), calibrated at 18.1 usd a point, a lower bound (weekly 25 % at 21:10 UTC 6 Dec to 49 % at 03:27 UTC 7 Dec over at least 434.8 usd logged; handoff/2026-12-06-merge/step5/CALIBRATION.md).
- Mode Interactive: ask the owner before changing the plan or the budget, and report after each wave of seven batches with the weekly reading (token_counter.py limits --probe).
- Stop and ask if a wave takes more than 4 points, or the reading would pass 80 % before the queue ends.
- The lead's checks run on Opus at high effort (the owner chose this on 7 Dec; the old session had been switched to Sonnet). Fold agents: Opus at high effort, general-purpose subagents, one per batch, following handoff/2026-12-06-merge/step5/BRIEF.md exactly.
- Standing: zero errors; push only to ccr-5756739d-dxf694; no pull request; no history rewrite; the repository is public (no personal details, no time zones, no game material, no model names in repository files except the out-* folder names); STATE.md (32 KB, now 29,960 bytes), its topic pages and STALE-FIXED.md change in the same commit as the fact; never renumber or reuse a chain ID; agents read and propose, the lead verifies and writes; never hand-edit generated files; commit trailers use the current attribution.
- The 148 lines already held as out of scope stay held unless an agent finds the reason no longer holds.

## Done
- Step 0: setup (handoff/context/request.md).
- Step 1: the sample (step5/batch-S.tsv, sample/planted-rows.md).
- Step 2: the Opus agent's fold of the sample (step5/out-SO/).
- Step 3: the Sonnet agent's fold of the sample (step5/out-SS/).
- Step 4: the lead's gold check and scores (step5/gold-S.jsonl, score-S.txt, handoff/checks/step-4.txt).
- Step 5a: tranche 1 (step5/TRANCHE-1.md): 366 lines folded, 61 held as standing lines, 24 kept staged, 11 deferred, from batches T01-T14; chain check, chain verify (20 pass, 3 need the network) and the 376 tests pass after every batch; weekly 44 % to 49 %, at least 107.8 usd logged (MEASURED: this machine 67.04 usd, wave 1 at least 40.8 usd). All pushed; 2,360 staged lines were left.

## In progress
Step 5b: tranche 2 is started but no agent is launched. Written and pushed: step5/TRANCHE-2.md (the plan), batch-V01.tsv to batch-V69.tsv and batches-V.json (2,325 lines, ordered by link, then source file, then kind, so twins land together), CALIBRATION.md. Nothing of tranche 2 is folded.
The tools used so far live in the previous session's scratch folder and are gone: rebuild the three you need from handoff/2026-12-06-merge/step5/ (gate5.py, review.py, merge5.py, dupcheck.py are all there; regen and commit sequences are in "Next action"). Set EXPERT_SRC=~/.cache/expert-src, and clone GameNative master as of 6 Dec 2026 (commit 9b6794910, github.com/utkarshdalal/GameNative) for the agents; run expert/tools/fetch_sources.sh ~/.cache/expert-src first.

## Remaining steps
- 5b: tranche 2 as above | tier C | opus/high | about 28 points (about 510 usd, ESTIMATED from 1.2 points per 100 lines in tranche 1) | done when all 69 batches are written, chain check, chain verify and the tests pass, and a sealed handoff exists. Ten waves of seven batches (V01-V07 first). Each wave: launch seven background Opus/high agents with the BRIEF.md prompt; then per batch, in order: gate5.py, review.py, read every flag and every unsure line at its sources, dupcheck.py (twins and duplicates), lead-Vnn.jsonl for overrides, merge5.py Vnn [deferred files], chain fold final-Vnn.jsonl (dry run), --write, regenerate (chain index --write, chain inbox --write, chain prep, chain plan --write), chain check, chain verify, the tests (cd kit/tests && F7_LOG_DIR=/tmp/f7-logs python3 -m unittest), then one commit per batch (TZ=UTC) adding chain, chain-inbox, research/STALE-FIXED.md and every CHAIN-INDEX.md and CHAIN-QUEUE.json (also under expert/ and kit/); report to the owner after the wave.
- The 11 deferred lines (step5/deferred-T04, -T06, -T07, -T08, -T12, -T13, -T14 .jsonl) run with the batch that folds their premises (JAL3 needs JAD28, JAL5 JAD6, LCL1 LCD1, TBL3 TBD3, TBL6 TBD14, TFL3 TFD5, TGL1 TGD7, TGL2 TGD12 and THD11, TKL1 TKD1, TWL1 TWD5, UCL1 UCD1).
- Twins already folded that later batches must hold: TBD14's twin is D5.341-D5.342 and TBD17's is D5.356-D5.357 (TED4 and KZD4).
- Steps 6 and 7 of the merge plan (two full checks of each folded link, Opus then Sonnet, and the synthesis) are separate tasks; not in this budget.

## Next action
Run on Opus at high effort: set EXPERT_SRC, run expert/tools/fetch_sources.sh ~/.cache/expert-src, clone GameNative master (9b6794910), read handoff/2026-12-06-merge/step5/BRIEF.md, TRANCHE-1.md (the lead's lessons) and TRANCHE-2.md, check the weekly reading (token_counter.py limits --probe; 49 % at 03:27 UTC), then launch wave 1: seven Agent calls (general-purpose, model opus, effort high, run_in_background) for batches V01-V07 with the prompt "Follow handoff/2026-12-06-merge/step5/BRIEF.md exactly; your batch handoff/2026-12-06-merge/step5/batch-Vnn.tsv; output folder handoff/2026-12-06-merge/step5/out-Vnn/; helper files only in your scratch folder; upstream clones at ~/.cache/expert-src; GameNative at the clone path; if a command is refused say so, never work around it; never run chain fold --write, commit or push; end with the dry run". Review each batch as its agent reports, in the order above, committing one batch at a time; the agents commit nothing.

## Open questions
- Heat log's 0.70 advice, the default branch, the two GameNative reports and a history rewrite: the owner's four calls, still open (handoff/2026-12-06-merge/HANDOFF.md).
- Whether 124 data facts over 350 bytes folded in tranche 1 (the brief says about 300) should be split: replacing standing lines, so the owner decides.

## Budget
Spent (tranche 1, MEASURED): this machine 67.04 usd at list price (840 requests, by token_counter.py), wave 1 at least 40.8 usd (the old session's cost reading); weekly 44 % (02:25 UTC 7 Dec) to 49 % (03:27 UTC 7 Dec). Plan reading MEASURED 7 Dec 03:27 UTC by token_counter.py limits --probe: weekly 49 % used, resets 13 Dec 11:00 UTC. Calibration: 18.1 usd a point (lower bound). Tranche 2 budget: about 28 points.

## Resume prompt
Use the token-budget-runner skill. Resume the task in /home/user/Compiler/handoff/2026-12-06-merge/tbr-step5: run the installed skill's tbr.py status (scripts/tbr.py in the token-budget-runner skill; the v6 skill file the owner attached is not in a fresh container) with --root /home/user/Compiler/handoff/2026-12-06-merge/tbr-step5 and continue from what it prints. Budget: tranche 2, the whole queue, about 28 points (Interactive). Model/effort: opus/high.
