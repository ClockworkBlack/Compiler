# Handover: Fold the remaining staged lines into the chain (merge step 5)
Written 2026-12-07 06:31 for the session named: Compiler · resume 6 · Fold the remaining staged lines into the chai… · opus/high
Run the next session as opus / high.

## Why a fresh session
MEASURED context 329,427 tokens per request now; about 6 requests ahead (ESTIMATED). Continuing here ~235,594 weighted tokens, a fresh session ~136,380: saves about 99,213 tokens (42%). Threshold: at least 15% and 50,000 tokens (change: `handover.py threshold`).

## Original request (verbatim)
Using above parameters, continue work to fold All remaining data into The Chain. If things dont have proper labeling or formatting yet, label and format Them to proper Chain standards with focus premium on accuracy and precision.  If things should be change like link budget or state or documents do so and ensure everything is congruent logical organized easily readable and retrievable by AI. We must be 100% accurate and precise and make no mistakes.

Any work weve done on different branches for fold in and such should be properly organized and updates so thag we meet standards and Chain format and is ingested properly.

Make sure best evaluated agents and efforts are used for this as far as token efficiency goes while retaining 0 errors goals.

(Scope of this task folder: PLAN step 5 of handoff/2026-12-06-merge/PLAN.md, folding the 2,787 staged lines still in chain-inbox/. The full request and the owner's decisions are in handoff/2026-12-06-merge/context/.)

## Decisions (verbatim)
--- 2026-12-06T21:12:37+00:00 ---
Owner, 6 Dec, in answer to the skill's cards: mode Interactive, not kept as the default (ask each time); budget "use the estimate"; fold model "Test first, then decide": run one 30 to 40 line sample on Opus and Sonnet, score both against lines the lead verifies, and choose from the measured error rates. Standing: Opus folds at default effort and each folded link gets two full checks, Opus then Sonnet, unless the test shows otherwise and the owner agrees. Pause before the 33 batches until the models are settled.

--- 2026-12-06T21:35:59+00:00 ---
Owner, 6 Dec: "Okay so handoff dession of new Opus should be on High." The fresh Opus session that does step 4, the lead's gold check, runs at high effort (/model opus, /effort high). The two test agents ran at medium (measured with token_counter --by effort); that comparison stands as run.

--- 2026-12-06T21:40:26+00:00 ---
Owner, 6 Dec: "Instead of default effort let's change it fo 'Chosen Effort'". From here the documents say "chosen effort": the effort picked for each step on the evidence, not the environment's default. Chosen so far: the two test agents ran at medium (measured), step 4 runs on Opus at high; the fold's effort is chosen after step 4's score. The owner's earlier words in decisions.md stay verbatim.

--- 2026-12-07T02:27:20+00:00 ---
Owner, 7 Dec, in answer to the skill's cards: mode Interactive, ask again next session; budget "First tranche: 10% of the weekly limit" (set as 100 usd, the percent not being calibrated); go-ahead on "start the fold" with the final brief and Opus at high effort; the 148 lines already held as out of scope stay held unless an agent finds the reason no longer holds. Weekly limit read at 44% used before the tranche.

--- 2026-12-07T02:32:52+00:00 ---
Owner, 7 Dec: "Do 10% and calibrate for correct values". Calibrated from the status line log: weekly 25% (21:10 UTC, 6 Dec) to 44% (02:25 UTC, 7 Dec) over 327 usd of this machine's logged spend, so 17 usd a point is a lower bound (other sessions' spend is not in these logs); 10% is therefore at least 170 usd. Tranche 1 re-planned to about 460 lines in 14 batches.

--- 2026-12-07T03:31:47+00:00 ---
Owner, 7 Dec, in answer to the skill's cards for tranche 2: budget "the whole queue, 28 points" (about 510 usd at the recalibrated 18.1 usd a point, ESTIMATED; weekly 25% at 21:10 UTC 6 Dec to 49% at 03:27 UTC 7 Dec over at least 434.8 usd logged, a lower bound; step5/CALIBRATION.md); mode Interactive (ask before changing the plan or the budget; report after each wave); the lead's checks back on Opus at high effort (the session had been switched to Sonnet); fold agents stay Opus at high effort. Then: "Use our skill" for the fresh-session handover: write the handover and open a fresh session, as a document in this task's handoff folder, ask again next time. Tranche 1 is done: 366 folded, 61 held as standing lines, 24 kept staged, 11 deferred (step5/TRANCHE-1.md). Tranche 2 is 2,325 lines in 69 batches V01..V69 (step5/TRANCHE-2.md).

--- 2026-12-07T05:36:22+00:00 ---
Owner, 7 Dec ~05:00 UTC, after wave 3 (V01-V21 folded: 567 folded, 110 held; weekly 49 % to 54 %): asked how waves 4-10 should run, chose "Fresh session (Recommended)": write the handover with the skill and continue in a fresh Opus/high session.

--- 2026-12-07T05:40:41+00:00 ---
Owner, 7 Dec ~06:00 UTC, in answer to the skill's cards in the resumed session: "Continue here (Recommended)" (no further fresh session); mode "Make It Go" for waves 4-10; budget "Keep the whole queue, 28 pts" (stop if a wave takes over 4 points or the reading would pass 80 %); show as "Usage % (Recommended)". Weekly reading 54 % (MEASURED, probe) at the start.

--- 2026-12-07T05:40:42+00:00 ---
Mode switched from Interactive to Make It Go at 2026-12-07T05:40:42+00:00 (saved settings in force; nothing re-asked).

## State (from `tbr.py status`: plan against ledger, checkpoint, next step)
```
Task: Fold the remaining staged lines into the chain (merge step 5)
Folder: /home/user/Compiler/handoff/2026-12-06-merge/tbr-step5
Mode: go
Request (verbatim, handoff/context/request.md):
  Using above parameters, continue work to fold All remaining data into The Chain. If things dont have proper labeling or formatting yet, label and format Them to proper Chain standards with focus premium on accuracy and precision.  If things should be change like link budget or state or documents do so and ensure everything is congruent logical organized easily readable and retrievable by AI. We must be 100% accurate and precise and make no mistakes.
  
  Any work weve done on different branches for fold in and such should be properly organized and updates so thag we meet standards and Chain format and is ingested properly.
  
  Make sure best evaluated agents and efforts are used for this as far as token efficiency goes while retaining 0 errors goals.
  
  (Scope of this task folder: PLAN step 5 of handoff/2026-12-06-merge/PLAN.md, folding the 2,787 staged lines still in chain-inbox/. The full request and the owner's decisions are in handoff/2026-12-06-merge/context/.)
Decisions (verbatim, handoff/context/decisions.md):
  --- 2026-12-06T21:12:37+00:00 ---
  Owner, 6 Dec, in answer to the skill's cards: mode Interactive, not kept as the default (ask each time); budget "use the estimate"; fold model "Test first, then decide": run one 30 to 40 line sample on Opus and Sonnet, score both against lines the lead verifies, and choose from the measured error rates. Standing: Opus folds at default effort and each folded link gets two full checks, Opus then Sonnet, unless the test shows otherwise and the owner agrees. Pause before the 33 batches until the models are settled.
  
  --- 2026-12-06T21:35:59+00:00 ---
  Owner, 6 Dec: "Okay so handoff dession of new Opus should be on High." The fresh Opus session that does step 4, the lead's gold check, runs at high effort (/model opus, /effort high). The two test agents ran at medium (measured with token_counter --by effort); that comparison stands as run.
  
  --- 2026-12-06T21:40:26+00:00 ---
  Owner, 6 Dec: "Instead of default effort let's change it fo 'Chosen Effort'". From here the documents say "chosen effort": the effort picked for each step on the evidence, not the environment's default. Chosen so far: the two test agents ran at medium (measured), step 4 runs on Opus at high; the fold's effort is chosen after step 4's score. The owner's earlier words in decisions.md stay verbatim.
  
  --- 2026-12-07T02:27:20+00:00 ---
  Owner, 7 Dec, in answer to the skill's cards: mode Interactive, ask again next session; budget "First tranche: 10% of the weekly limit" (set as 100 usd, the percent not being calibrated); go-ahead on "start the fold" with the final brief and Opus at high effort; the 148 lines already held as out of scope stay held unless an agent finds the reason no longer holds. Weekly limit read at 44% used before the tranche.
  
  --- 2026-12-07T02:32:52+00:00 ---
  Owner, 7 Dec: "Do 10% and calibrate for correct values". Calibrated from the status line log: weekly 25% (21:10 UTC, 6 Dec) to 44% (02:25 UTC, 7 Dec) over 327 usd of this machine's logged spend, so 17 usd a point is a lower bound (other sessions' spend is not in these logs); 10% is therefore at least 170 usd. Tranche 1 re-planned to about 460 lines in 14 batches.
  
  --- 2026-12-07T03:31:47+00:00 ---
  Owner, 7 Dec, in answer to the skill's cards for tranche 2: budget "the whole queue, 28 points" (about 510 usd at the recalibrated 18.1 usd a point, ESTIMATED; weekly 25% at 21:10 UTC 6 Dec to 49% at 03:27 UTC 7 Dec over at least 434.8 usd logged, a lower bound; step5/CALIBRATION.md); mode Interactive (ask before changing the plan or the budget; report after each wave); the lead's checks back on Opus at high effort (the session had been switched to Sonnet); fold agents stay Opus at high effort. Then: "Use our skill" for the fresh-session handover: write the handover and open a fresh session, as a document in this task's handoff folder, ask again next time. Tranche 1 is done: 366 folded, 61 held as standing lines, 24 kept staged, 11 deferred (step5/TRANCHE-1.md). Tranche 2 is 2,325 lines in
  ... (876 more characters in the file: read it)
Plan (handoff/PLAN.md) against the ledger:
  1 | done | draw a 36-line sample by script: 12 src, 12 report, 6 repo, 6 with a hold reason, plus 4 planted wrong lines
  2 | done | Opus agent folds the sample (the brief as written, chosen effort: it ran at medium)
  3 | done | Sonnet agent folds the same sample
  4 | done | the lead checks every sample line at its sources and scores both models: errors, planted lines caught, flags
Next step: none left. Run the final checks, then `tbr.py complete`.
Ledger rows outside the plan:
  0 | done | ESTIMATED 2 requests | handoff/context/request.md
  5a | done | MEASURED: this machine 67.04 usd list price (840 requests, wave 2 and the lead); wave 1 at least 40.8 usd (the session's cost reading); weekly 44% to 49% | /home/user/Compiler/handoff/2026-12-06-merge/step5/TRANCHE-1.md
  5b | started | ESTIMATED 0 requests so far: the plan and 69 batches are written, no agent launched | /home/user/Compiler/handoff/2026-12-06-merge/step5/TRANCHE-2.md
  5b | paused | ESTIMATED 0 requests: plan and 69 batches written, no agent launched; resumes in a fresh Opus/high session | /home/user/Compiler/handoff/2026-12-06-merge/step5/TRANCHE-2.md
  5b | paused | MEASURED weekly 49% to 54% (03:27 to 04:55 UTC) for waves 1-3: 21 agents at 2.10-2.15M tokens a wave (harness), 567 folded, 110 held; waves 4-10 (V22-V69) left, resumes in a fresh Opus/high session | /home/user/Compiler/handoff/2026-12-06-merge/step5/TRANCHE-2.md
  5b | paused | MEASURED weekly 54% to 56% for wave 4's seven agents and four folds (V22, V24, V25, V27: 55 folded, 11 held); V23, V26, V28 decided by their agents, not yet reviewed | /home/user/Compiler/handoff/2026-12-06-merge/step5/TRANCHE-2.md
  5b | paused | MEASURED weekly 56% to 56% for the review and fold of V26, V28, V23 (resume 5): wave 4 done, 120 folded, 29 held, 93 kept staged; wave 5 (V29-V35) launching | /home/user/Compiler/handoff/2026-12-06-merge/step5/TRANCHE-2.md
  5b | paused | MEASURED weekly 56% to 57% for wave 5 (V29-V35, seven agents and seven folds): 109 folded, 30 held, 101 kept staged; waves 6-10 (V36-V69) left | /home/user/Compiler/handoff/2026-12-06-merge/step5/TRANCHE-2.md
Checkpoint: 29 recorded files verify.
Handoff: sealed 2026-12-07T05:59:14+00:00, but a step was logged or HANDOFF.md was edited after it. Where they differ, trust the plan and ledger above.
```

## Earlier HANDOFF.md
# HANDOFF Fold the remaining staged lines into the chain (merge step 5), tranche 2 after wave 3, 2026-12-07T05:05Z | ROOT /home/user/Compiler/handoff/2026-12-06-merge/tbr-step5

## Original request
handoff/context/request.md (verbatim); the whole merge's request and the owner's decisions are in handoff/2026-12-06-merge/context/ in the repository.

## Decisions and constraints
handoff/context/decisions.md (verbatim). In short:
- Tranche 2 budget: the whole queue, about 28 plan points (calibrated at 18.1 usd a point, a lower bound; handoff/2026-12-06-merge/step5/CALIBRATION.md).
- Mode Interactive: ask the owner before changing the plan or the budget; report after each wave of seven batches with the weekly reading (token_counter.py limits --probe). Stop and ask if a wave takes more than 4 points, or the reading would pass 80 % before the queue ends.
- The lead runs on Opus at high effort; fold agents are Opus at high effort, general-purpose, one per batch, following handoff/2026-12-06-merge/step5/BRIEF.md exactly.
- Owner, 7 Dec ~05:00 UTC, after wave 3: "Fresh session (Recommended)": write the handover and continue waves 4-10 in a fresh Opus/high session.
- Standing: zero errors; push only to ccr-5756739d-dxf694; no pull request; no history rewrite; the repository is public (no personal details, no time zones, no game material, no model names in repository files except the out-* folder names); STATE.md (32 KB; 30,168 bytes now), its topic pages and STALE-FIXED.md change in the same commit as the fact; never renumber or reuse a chain ID; agents read and propose, the lead verifies and writes; never hand-edit generated files; commit trailers use the current attribution.

## Done
- Steps 0-4 and 5a (tranche 1): see handoff/2026-12-06-merge/step5/TRANCHE-1.md.
- Step 5b, waves 1-3 of tranche 2 (V01-V21), 7 Dec: 567 folded, 110 held, about 39 kept staged; one commit a batch; chain check, chain verify (20 pass, 3 need the network) and the 376 tests pass after every batch. Record: handoff/2026-12-06-merge/step5/TRANCHE-2.md (a section per wave). STATE.md's summary updated (e3a55d3). 1,683 staged lines are left.
- A correction found on the way (V19): KGSL's `gpu_clock_stats` counts busy time per step, not time at each step. D11.107, C11.15 and L11.44 are partly replaced, O11.9 edited, STATE.md, kit/f7kit/heat.py (output 'GPU busy time per step'), kit/README.md and a test corrected, STALE-FIXED row.

## In progress
Nothing half-done. Waves 4-10 (V22-V69, 48 batches) are not launched.

## Remaining steps
- 5b, waves 4-10 | tier C | opus/high | about 12-13 points (ESTIMATED from waves 1-3: 5 points for 677 rows) | done when V22-V69 are written, every deferred and waiting line is decided, chain check, chain verify and the tests pass, the record is written and a sealed handoff exists.
- Steps 6 and 7 of the merge plan (two full checks of each folded link, Opus then Sonnet, and the synthesis) are separate tasks; not in this budget.

## Next action
On Opus at high effort. Setup in a fresh container: set EXPERT_SRC=~/.cache/expert-src; `mkdir -p ~/.cache/expert-src` first, then `bash expert/tools/fetch_sources.sh ~/.cache/expert-src`; clone GameNative (github.com/utkarshdalal/GameNative) into ~/.cache/expert-src/gamenative, check out 9b6794910, and link ~/.cache/expert-src/gn to it (gate5.py looks for `gn`). Read handoff/2026-12-06-merge/step5/BRIEF.md and TRANCHE-2.md (the lessons and what waits). Rebuild the lead's per-batch script (it lived in the old scratch folder):
`merge5.py B [deferred files]` -> `chain fold final-B.jsonl` (dry) -> `--write` -> `chain index --write` -> `chain inbox --write` -> `chain prep` -> `chain plan --write` -> `chain check` -> `chain verify` -> `cd kit/tests && F7_LOG_DIR=/tmp/f7-logs python3 -m unittest` (all with TZ=UTC), then `git add -A chain chain-inbox research expert kit handoff/2026-12-06-merge/step5`, one commit a batch, `git fetch` and merge before push (Chain prep's bot pushes to the branch).
Then launch wave 4: seven Agent calls (general-purpose, model opus, effort high, background) for V22-V28 with the prompt used in waves 2-3 (helper files in a scratch subfolder named after the batch; the clones; never --write, commit or push; end with the dry run; reply in 5 lines). Per batch, in order: gate5.py, review.py, read every flag and unsure line at its sources (web reads with the web reader when the proxy refuses curl; the S25+ kernel mirror's raw files work at raw.githubusercontent.com/GoRhanHee/android_kernel_samsung_sm8750_pa2q/72b1dfeb/), dupcheck.py against the chain as it stands, lead-B.jsonl for overrides, then the script above.

## What waits (pass with the batch that folds the premise)
- deferred-V21.jsonl: ZKL1 (V22: ZKD1), UHL7 and UKL1 (V28: UHD19, UJD8), TKL1 (V52). deferred-V05: TGL2 (V52). deferred-V15: WEL3 (V33). deferred-V03: UQL1 (V53). deferred-V08: UCL1 (V54).
- waiting-V.tsv (kept staged; the lead writes their decision when the premise folds): KPL1 (V22), TQL1 (V66), QOL2 (V60, V61), NUL1 (V48), WFL2 (V33), WGL1 (V34), TCL5 (V52), KVL1 (V55); UFD6 and UFD8 (checkable at the S25+ mirror's raw files).
- twins-V.tsv: TCD9 (V52), TYD1 and UGD36 (V53), TSD6 (KPD8's 54,975), and any the duplicate check finds.

## Open questions
- The owner's four calls from the merge (heat log's 0.70 advice, the default branch, the two GameNative reports, a history rewrite) and the long facts (about a third of folded facts over 350 bytes): unchanged.
- research/objects/01 section 1.3 misreads issue #183's driver (a downloaded Qualcomm 842.8, not Samsung's): the chain has the correct line (KPD6); editing the report is the owner's call.

## Budget
MEASURED: weekly 49 % (03:27 UTC 7 Dec) -> 51 % after wave 1 -> 52 % after wave 2 -> 54 % (04:55 UTC) after wave 3; resets 13 Dec 11:00 UTC. Each wave's seven agents used 2.10-2.15 M tokens (the harness). Remaining for tranche 2: about 23 points of the 28; the rest of the queue needs about 12-13 (ESTIMATED).

## Resume prompt
Use the token-budget-runner skill. Resume the task in /home/user/Compiler/handoff/2026-12-06-merge/tbr-step5: run tbr.py status (scripts/tbr.py in the token-budget-runner skill) with --root /home/user/Compiler/handoff/2026-12-06-merge/tbr-step5, read handoff/HANDOFF.md, then follow the newest handover's notes (handovers/...-5.md): review and fold V26, V28, V23, then wave 5 (V29-V35). Budget: tranche 2, the whole queue, about 28 points (Make It Go, chosen 7 Dec). Model/effort: opus/high.

## Notes from the previous session (done, in progress, next action, open questions, things to avoid)
DONE (7 Dec, resume 5): wave 4 closed (V26, V28, V23 reviewed and folded; wave 4: 120 folded, 29 held, 93 kept staged) and wave 5 run and closed (V29-V35: 109 folded, 30 held, 101 kept staged), one commit a batch, all pushed to ccr-5756739d-dxf694; chain check, chain verify (20 pass, 3 need the network) and the 376 tests pass after each. Record: handoff/2026-12-06-merge/step5/TRANCHE-2.md, sections 'Wave 4' and 'Wave 5'. Weekly 56 % -> 57 % (MEASURED) for wave 5 and the last three wave-4 folds. lead-commit.sh fixed (the session-link check moved out of the heredoc: an apostrophe in its message had stopped every commit).
IN PROGRESS: nothing half-done. Waves 6-10 (V36-V69, 34 batches) are not launched.
NEXT ACTION: export CLAUDE_SESSION_URL=<your session link>; set up the clones (mkdir -p ~/.cache/expert-src; bash expert/tools/fetch_sources.sh ~/.cache/expert-src; git clone https://github.com/utkarshdalal/GameNative ~/.cache/expert-src/gamenative, check out 9b6794910, ln -sfn it as ~/.cache/expert-src/gn). If git pull refuses, the clone is shallow: git fetch --deepen=200 origin ccr-5756739d-dxf694, then git merge --ff-only FETCH_HEAD. Take the weekly reading (token_counter.py limits --probe), then launch wave 6 (V36-V42) as seven Agent calls (general-purpose, model opus, effort high, run_in_background), helper folders /tmp/<scratch>/w6/Vnn/, with this prompt (it worked in wave 5): "Follow /home/user/Compiler/handoff/2026-12-06-merge/step5/BRIEF.md exactly (repository /home/user/Compiler, branch ccr-5756739d-dxf694). Your batch: handoff/2026-12-06-merge/step5/batch-Vnn.tsv. Output folder (in the repository): handoff/2026-12-06-merge/step5/out-Vnn/. Helper files only in your scratch folder <scratch>/w6/Vnn/. Upstream clones (read-only) at ~/.cache/expert-src/{mesa,dxvk,fex,dolphin} at the pins in expert/pins.json; GameNative master (9b6794910) at ~/.cache/expert-src/gn. Run commands with TZ=UTC and EXPERT_SRC=~/.cache/expert-src. Lessons from the earlier waves (they apply the brief's rules): held needs every figure and name in the standing line(s), else fold and mark refined; a staged line whose only addition to a standing line is a code name that spells an effect the chain already states (Mesa, ir3, NIR or FEX internals) is kept staged (hold) as out of scope, not folded; before folding, search the chain for twins of its distinctive figures and fold only what they lack; a line resting on a staged line from another batch is fine to fold (the lead's tool defers it). If a command is refused by the permission check, say so and stop trying; never work around it. Never run chain fold --write, never commit or push, edit nothing outside your output and scratch folders. End with the dry run (python3 kit/f7.py chain fold handoff/2026-12-06-merge/step5/out-Vnn/decisions.jsonl, no --write). Reply in 5 lines at most: your two files' paths; the counts of fold, held and hold; the dry run's last line; the lines you are not sure of, each with why."
Per batch, as each agent reports: gate5.py out-B; dupcheck.py out-B/decisions.jsonl; read every fold and every unsure line (review.py out-B --all, or print decisions.jsonl directly while another fold is writing: review.py reads STAGED.json); check flagged figures at the origin; lead-B.jsonl for overrides; lead-fold.sh dry B [deferred files], then lead-fold.sh write B (about 3 minutes; run one at a time), then lead-commit.sh B with the message on stdin. Add the batch's row to TRANCHE-2.md (a new '## Wave 6' section) before committing. After each wave: take the weekly reading, close the section, tbr.py log.
WHAT WAITS (pass the deferred file with the batch that holds the premise): YZL1 (deferred-V35.jsonl) waits for YZD3 in V36; TKL1 (deferred-V28) for TKD1 and TGL2 (deferred-V05) for TGD12, both V52; UQL1 (deferred-V03) for XTD6, V53; UCL1 (deferred-V08) for UCD1, V54. Older deferred files list lines since folded: ignore them. waiting-V.tsv (decide with a 'replace' in lead-B.jsonl when the premise folds, then delete the row): NUL1 (V48), TCL5 (V52), KVL1 (V55), QOL2 (V60, V61), TQL1 (V66); UFD6 and UFD8 (checkable at the S25+ mirror's raw files). twins-V.tsv: TCD9 (V52), TYD1 and UGD36 (V53).
LESSONS (resume 5): scope calls kept consistent across batches: commit and authorship counts are held as out of scope (WUD20, WJD16, WED30, WGD1); FEX or Mesa test-writing and code-name-only additions are held (WFD17-WFD19, QFD9); code paths the phone's CPU cannot take are held (VTD1 SVE256, VTD4 FEAT_MOPS; D10.173); a line resting on a line kept staged is held too or given a standing premise in its From (VTL1 held; WEL1 and WFL1 refolded on D13.60 and WED19). When a fold's premise is held as a chain line in the same file, the tool writes that chain ID and can write it twice in From (L13.76, L13.77): check From after each write and remove a doubled ID by hand. A staged line that misreads its source in part is kept staged as wrong, not held (WJD9). Check commit messages and source lines yourself for any figure the gate flags (WED8's 'JIT-inline' was the merge titles; at the pin F64SIN is a dispatcher routine, D13.221). Never write a count you have not measured into the record.
AVOID: never run chain fold --write while another fold runs, or review.py while a fold writes; never git add .claude/ or git add -A at the root (lead-commit.sh adds only its paths); no model names, personal details or time zones in repository files.
BUDGET: weekly 57 % at about 07:45 UTC 7 Dec (MEASURED); tranche 2 has used 49 % -> 57 %, 8 of its 28 points; waves 6-10 need about 5-6 more (ESTIMATED from waves 4-5 at 1-2 points a wave). Stop and ask if a wave takes more than 4 points or the reading would pass 80 %.
