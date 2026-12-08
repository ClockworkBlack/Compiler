# Handover: Fold the remaining staged lines into the chain (merge step 5)
Written 2026-12-07 08:10 for the session named: Compiler · resume 9 · Fold the remaining staged lines into the chai… · opus/high
Run the next session as opus / high.

## Why a fresh session
MEASURED context 30% of your window (299,700 tokens) per request now; about 6 requests ahead (ESTIMATED). Continuing here ~212,455 weighted tokens, a fresh session ~128,105: saves about 84,350 tokens (40%). Window size 1,000,000 tokens (your setting). Threshold: suggest at 30% of the window filled, or a saving of 25% and 50,000 tokens; a different session opens by itself when a fresh session saves 25% and 50,000 tokens (change: `handover.py threshold`).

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

--- 2026-12-07T07:40:38+00:00 ---
Owner, 7 Dec ~07:50 UTC, after updating the token-budget-runner skill (the uploaded version 13) and invoking it, in answer to its cards: mode "Make It Go (current)"; budget "Keep the whole queue, 28 pts (current)" (stop and ask if a wave takes more than 4 points or the reading would pass 80 %); fresh session: "Can we do fresh session and have agents reporg there" (a fresh Opus/high session takes over; wave 8's seven agents run in the resume-7 session, so their decisions are read from their files in step5/out-V50..V56); old chats: "Archive automatically" (but only once the seven wave 8 agents have finished: archiving the resume-7 chat would stop them); answers kept "for this project". Earlier, asked whether the lead's checks should run on Opus at high effort after a /model switch to Sonnet, the owner chose "Back to Opus/high (Recommended)".

--- 2026-12-07T08:09:50+00:00 ---
Owner, 7 Dec ~08:10 UTC, after wave 8's V50, V51, V53 and V54 were folded (context 29 % of the window, MEASURED; weekly 62 % to 64 %), in answer to cards: 'Hand over now (Recommended)': a fresh Opus/high session finishes wave 8 (V55, V52, V56) and runs waves 9-10; old chat: 'Archive automatically (Recommended)', once nothing runs in it. Earlier the owner uploaded token-budget-runner version 14 and asked for it to be installed: done (the old copy kept in the session's scratch).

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
  ... (2280 more characters in the file: read it)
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
  5b | paused | MEASURED weekly 57% to 59% for wave 6 (V36-V42, seven agents and seven folds, resume 6): 164 folded, 14 held, 51 kept staged; waves 7-10 (V43-V69) left | /home/user/Compiler/handoff/2026-12-06-merge/step5/TRANCHE-2.md, handoff/handovers.json
  5b | paused | MEASURED weekly 59% to 61% for wave 7 (V43-V49, seven agents and seven folds, resume 7): 145 folded, 29 held, 71 kept staged; waves 8-10 (V50-V69) left | /home/user/Compiler/handoff/2026-12-06-merge/step5/TRANCHE-2.md, handoff/handovers.json
  5b | paused | MEASURED weekly 61% at 07:34 UTC; wave 8 (V50-V56) launched and its seven agents stopped by the owner before finishing (V50 9 of 34 lines, V51 10, V52 6, V53 9, V54-V56 0 saved); handover to resume 8 (session_01SzSEKv6dMFiNixt11V9pva) | handoff/handovers.json
  5b | paused | MEASURED weekly 62% to 64% for wave 8 so far (resume 8): V50, V51, V53, V54 folded (113 folded, 13 held, 16 kept staged); V55, V52, V56 decided by their agents, not yet reviewed | /home/user/Compiler/handoff/2026-12-06-merge/step5/TRANCHE-2.md
Checkpoint: 32 recorded files verify.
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
DONE (7 Dec, resume 8): token-budget-runner updated to the owner's upload (version 14; the old copy is in resume 8's scratch). Wave 8 relaunched at 07:45 UTC (weekly 62 %, MEASURED); all seven agents finished and their decisions are committed (2e8333a3). Folded, checked and pushed, in this order: V51 (ec74a642: 19 folded, 4 held, 10 kept staged), V53 (99ac84b4: 34, 2, 0), V54 (b5a2e36c: 30, 5, 1), V50 (fd8da74c: 30, 2, 5). Each has its row in TRANCHE-2.md's 'Wave 8' table; chain check, chain verify (20 pass, 3 need the network) and the 376 tests pass after each. lead-fold.sh now prints the fold's problem lines on a write (read the whole output: use tail -16 or more; a write that names problems writes NOTHING, even though its line starts 'written:'; check the data count rose). Two writes stopped this way: V53 (source cells citing a heading 'Verdict table' that the fps verification files cross-framegen-upscaling.verify.md and cross-pacing-measurement.verify.md lack: their rows sit under 'Claims' or under no heading, so cite 'row N') and V50 (a From cell naming the rejected build B18.7: write 'B18.7 (rejected)').
IN PROGRESS: V55, V52 and V56 are decided by their agents (out-V55, out-V52, out-V56, committed) and NOT yet reviewed or folded. Fold them in the order V55, V52, V56.
V55 (27 fold, 3 held, 4 hold; agent read Banana Native v0.3.54 on the public mirror raw.githubusercontent.com/Kaoz625/BananaNative/v0.3.54/...). Lead's findings so far: (1) KQD7 is held as staged KUD2, which V54 folded as D18.325: write lead-V55.jsonl {"staged":"KQD7","replace":<its decision with same_as "D18.325">}. (2) KRD15 part 2 (the Galaxy S24+ case) is right at memory.md v0.3.54 ('Texture cache thrash at a fixed image limit', its Check bullet: v0.3.1's own policy, run with DM_VK_IMG_PSI=2 DM_VK_IMG_RESERVE_MB=-2, kept a 1,400 MiB eighth and fell from 30.0 to 1.4 and then 0.8 fps; the defaults, reserve 512 MiB, ran 22.3-26.2 fps), but its clause 'a permanent reserve of an eighth of RAM that Memory pressure guard Off (DM_VK_IMG_PSI=0) brings back' over-reaches: memory.md says PSI=0 leaves the eighth permanent on a 12 GB-or-less device, not that it brings back v0.3.1's whole rule (which also pruned under its limit). Fix the part so it says v0.3.1's policy fell to 1.4 and 0.8 fps, and as a separate clause that DM_VK_IMG_PSI=0 leaves the eighth-of-RAM reserve permanent again; its figures 22.3, 26.2 and 30.0 are also D18.105's (fps/06 section 1): add that file to the part's source so the gate's 'figures not in source' flag clears. (3) KTD22's 62.2 s hold is in banana/research/2026-12-02-build3/dossiers.json (U19), which the agent cites in checked: add it to the source or cut the figure. (4) KVL1 (waiting-V.tsv, V06's, rests on KVD8, which V55 folds): decide it with a 'replace' in lead-V55.jsonl once KVD8's chain ID is known (write V55 first without it if simpler, then a follow-up), then delete its row from waiting-V.tsv. (5) Pass deferred-V50.jsonl with V55 (KSL1 rests on KSD1, KSD2, folded in V55; VIL2 waits for V67's VIO2 and is carried on). Not-sure lines the agent named: KQD10 (2 Dec state written), KSD3 (16-36 s from dossiers.json, no device), KPD22 (v0.3.54's card wording), KPD23 (grass-wind fix report only), KSD1/KTD22 (#790 merged 1-2 Dec).
V52 (30 fold, 0 held, 4 hold): pass deferred-V28.jsonl (TKL1 on TKD1) and deferred-V05.jsonl (TGL2 on TGD12; note the agent HOLDS TGD12, so TGL2 must be held too or rest on a standing line); decide TCL5 (waiting-V.tsv, rests on TCD9, which the agent folds with only its two new details) with a 'replace' in lead-V52.jsonl, then delete its row and TCD9's twins-V.tsv row. Not-sure: JRD3, JRD4, JRD6 (report 13 only), TAD22, TED3 (labelled [report], could be held as a lead), THD7 (older commit counts than D18.95's 782: could be held as superseded), TDD4 (held; could fold as a build fact).
V56 (Dolphin; 21 fold, 9 held, 4 hold): 14 of its logic lines wait on data lines in V57-V64 (merge5 defers them; pass deferred-V56.jsonl with those batches). Not-sure: KQD16, QMD4, QTL1 (held as L19.23; its 'every CPU-side wait off by default' is wrong: SyncOnSkipIdle defaults to true), QYL1.
NEXT ACTION: export CLAUDE_SESSION_URL=<your session link>; set up the clones if the container is fresh (mkdir -p ~/.cache/expert-src; bash expert/tools/fetch_sources.sh ~/.cache/expert-src; git clone https://github.com/utkarshdalal/GameNative ~/.cache/expert-src/gamenative, check out 9b6794910, ln -sfn it as ~/.cache/expert-src/gn); if git pull refuses, git fetch --deepen=200 origin ccr-5756739d-dxf694 then git merge --ff-only FETCH_HEAD. Take the weekly reading (token_counter.py limits --probe; 64 % at 08:08 UTC). Review and fold V55, V52, V56 as above (per batch: gate5.py out-B; dupcheck.py; read every flag and unsure line at its sources; lead-B.jsonl; lead-fold.sh dry B [deferred files]; lead-fold.sh write B, reading ALL its output; the batch's row in the Wave 8 table; lead-commit.sh B with the message on stdin). Then close wave 8 in TRANCHE-2.md (Result, Budget, Lessons, as wave 7's) and log it with tbr.py. Then wave 9 (V57-V63) and wave 10 (V64-V69): seven Agent calls a wave (general-purpose, model opus, effort high, run_in_background), helper folders <scratch>/w9/V5n/ etc., with the prompt in the earlier handover (...-8.md's NEXT ACTION), adding to each batch's prompt the twins and waits that concern it (twins-V.tsv, waiting-V.tsv: QOL2 with V60 and V61, TQL1 with V66, VIL2 with V67; deferred-V56.jsonl's logic lines with V57-V64). Then step 5's closing (STATE.md summary, a sealed handoff; tbr.py complete only when the owner asks).
OPEN QUESTIONS: the owner's four calls from the merge (heat log's 0.70 advice, the default branch, the two GameNative reports, a history rewrite) and the long facts (many folded facts are 350-420 bytes; the brief asks about 300); research/objects/01 section 1.3 misreads issue #183's driver (chain KPD6 is right; editing the report is the owner's call). 
DECISIONS (owner, 7 Dec ~08:10 UTC, cards; recorded in handoff/context/decisions.md): hand over now; old chats archived automatically once idle. Resume 8's own `handover.py cleanup --auto --old-session session_01SzSEKx9qdPXUQ8Z2t4oamZ` (resume 7's chat) was refused by the permission check: do not work around it; the new session runs cleanup --auto for this chat (resume 8) and, if refused again, tells the owner.
AVOID: never git add .claude/ or git add -A at the root (lead-commit.sh adds only its paths); no model names, personal details or time zones in repository files (commit trailers excepted); never run chain fold --write while another runs; never record a batch before its write shows 'written:' with 0 problems AND the chain's data count rose; a source cell may name only headings the cited file has; a From cell naming a rejected or replaced line writes it as 'ID (rejected)' or 'ID (replaced)'.
BUDGET: weekly 62 % at 07:42 UTC to 64 % at 08:08 UTC (MEASURED) for wave 8's seven agents and four folds; tranche 2 has used 49 % to 64 %, 15 of its 28 points; the rest of wave 8 and waves 9-10 need about 4-5 more (ESTIMATED at about 2 points a wave). Stop and ask if a wave takes more than 4 points or the reading would pass 80 %.
