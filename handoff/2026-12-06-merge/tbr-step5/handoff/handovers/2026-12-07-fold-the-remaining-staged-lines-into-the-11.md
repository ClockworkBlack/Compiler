# Handover: Fold the remaining staged lines into the chain (merge step 5)
Written 2026-12-07 14:01 for the session named: Compiler · resume 11 · Fold the remaining staged lines into the cha… · opus/high
Run the next session as opus / high.

## Why a fresh session
MEASURED context 53.1% of your window (531,113 tokens) per request now; about 6 requests ahead (ESTIMATED). Continuing here ~353,240 weighted tokens, a fresh session ~153,183: saves about 200,056 tokens (57%). Window size 1,000,000 tokens (your setting). Threshold: suggest at 30% of the window filled, or a saving of 25% and 50,000 tokens; a different session opens by itself when a fresh session saves 25% and 50,000 tokens (change: `handover.py threshold`).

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

--- 2026-12-07T13:30:14+00:00 ---
Mode switched from Make It Go to Make It Go at 2026-12-07T13:30:14+00:00, kept for this project (saved settings in force; nothing re-asked).

--- 2026-12-07T13:30:15+00:00 ---
Owner, 7 Dec ~09:25-09:40 UTC: 'Why are You asking questions and why didnt You go automatically on Make It Go mode', then 'Wait You arent doing any of this token budget stuff at all. Why didnt You make different session either? Run this budget skill', then 'Literally run our skill. Use it.' Read as: Make It Go stands for this project (the rest of the merge); run the skill at every step (preflight, gate, check, log, fresh-session handover); the lead continues without cards. The fresh session for resume 10 was written and pushed (338a5c4c) but create_session is refused at lineage depth 8 of 8, so the owner was given its name and prompt; until the owner opens it, the lead continues here under the skill's gates.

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
  ... (3209 more characters in the file: read it)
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
  5b | paused | MEASURED weekly 62% to 64% (07:42 to 08:27 UTC) for wave 8 (V50-V56, resumes 8 and 9): 181 folded, 25 held, 29 kept staged; waves 9-10 (V57-V69) left | /home/user/Compiler/handoff/2026-12-06-merge/step5/TRANCHE-2.md, handoff/handovers.json
  5b | paused | MEASURED weekly 64% to 66% (08:27 to 08:52 UTC) for wave 9 (V57-V63): 117 folded, 23 held, 111 kept staged; wave 10 (V64-V69) left | /home/user/Compiler/handoff/2026-12-06-merge/step5/TRANCHE-2.md
  5b | done | MEASURED weekly 66% to 67% (08:52 to 09:15 UTC) for wave 10 (V64-V69): 115 folded, 34 held, 40 kept staged. Tranche 2 done: 69 batches, 1,518 folded, 294 held, 538 kept staged; weekly 49% to 67% (18 of 28 points); 548 staged lines left, none waiting | /home/user/Compiler/handoff/2026-12-06-merge/step5/TRANCHE-2.md, /home/user/Compiler/research/STATE.md
  5b | done | MEASURED weekly 66% to 67% (08:52 to 09:15 UTC) for wave 10; tranche 2 done (re-logged to record HANDOFF.md and the resume-10 handover) | /home/user/Compiler/handoff/2026-12-06-merge/step5/TRANCHE-2.md, /home/user/Compiler/research/STATE.md, handoff/HANDOFF.md, handoff/handovers.json
Checkpoint: 34 recorded files verify.
Handoff: none sealed. Continue from the plan and ledger above.
```

## Earlier HANDOFF.md
# HANDOFF Fold the remaining staged lines into the chain (merge step 5), tranche 2 done, 2026-12-07T09:20Z | ROOT /home/user/Compiler/handoff/2026-12-06-merge/tbr-step5

## Original request
handoff/context/request.md (verbatim); the whole merge's request and the owner's decisions are in handoff/2026-12-06-merge/context/ in the repository.

## Decisions and constraints
handoff/context/decisions.md (verbatim). In short:
- Tranche 2 budget: the whole queue, about 28 plan points (calibrated at 18.1 usd a point, a lower bound; handoff/2026-12-06-merge/step5/CALIBRATION.md). Mode Make It Go (the owner's saved choice for the rest of tranche 2).
- The lead runs on Opus at high effort; fold agents were Opus at high effort, general-purpose, one per batch, following handoff/2026-12-06-merge/step5/BRIEF.md.
- Standing: zero errors; push only to ccr-5756739d-dxf694; no pull request; no history rewrite; the repository is public (no personal details, no time zones, no game material, no model names in repository files except the out-* folder names); STATE.md (32 KB; 30,168 bytes now), its topic pages and STALE-FIXED.md change in the same commit as the fact; never renumber or reuse a chain ID; agents read and propose, the lead verifies and writes; never hand-edit generated files; never git add .claude/.

## Done
- Steps 0-4 and 5a (tranche 1): handoff/2026-12-06-merge/step5/TRANCHE-1.md.
- Step 5b, tranche 2, all ten waves (V01-V69), 7 Dec: 1,518 folded, 294 held as standing lines, 538 kept staged with their reasons; one commit a batch; chain check, chain verify (20 pass, 3 need the network) and the 376 tests pass after every batch. Record: handoff/2026-12-06-merge/step5/TRANCHE-2.md (a section and a table per wave, and 'Tranche 2 closed'). STATE.md's summary says so (1,518 folded, 294 standing, 548 left in the inbox).
- Every deferred and waiting line is decided: waiting-V.tsv is empty; no deferred file holds a line still to fold.
- Kit change (resume 9, V55): the chain's search raises a line a little by the lines that rest on it (SEARCH_RESTING 0.06 in kit/f7kit/chain.py; kit/README.md), as new flicker lines had pushed L6.3 out of the top 10 for recall case R23; the recall benchmark reaches 47 of 52, no required case missed.

## In progress
Nothing. Step 5 (tranche 2) is complete; `tbr.py complete` waits for the owner's word.

## Remaining steps
- Steps 6 and 7 of the merge plan (two full checks of each folded link, Opus then Sonnet, and the synthesis) are separate tasks; not in this budget.
- Stage and fold, by the inbox protocol: (1) a data line from the stored logs of runs A, E and A2, whose memory maps peak at 33,247, 32,858 and 32,887 (50.1-50.7 % of the assumed 65,530; `f7 maps log`; no hold line in the logs), refining D18.72 (V68's YRO1); (2) the desk answers in the hold reasons of UFO2, UGO2, UGO5 and KCO1 (V66).
- 548 staged lines remain in chain-inbox/, each kept staged with its reason (out of scope, a lead, unreadable at its source, or twins); chain-inbox/rejected-data/ is rebuilt after the next judge run.

## Next action
Ask the owner: mark step 5 complete (`tbr.py complete`), then either start the merge plan's step 6 (two full checks of each folded link, Opus then Sonnet) or first stage and fold the map-count data line from runs A, E and A2 (Remaining steps, item 2).

## Open questions
- The owner's four calls from the merge (heat log's 0.70 advice, the default branch, the two GameNative reports, a history rewrite) and the long facts (many folded facts are 350-420 bytes; the brief asks about 300): unchanged.
- research/objects/01 section 1.3 misreads issue #183's driver (chain KPD6 is right); editing the report is the owner's call.
- The installed token-budget-runner copy in a fresh container may lack `handover.py cleanup`; resume 9 archived resume 8's idle chat directly, per the owner's auto-archive choice.

## Budget
MEASURED: weekly 49 % (03:27 UTC 7 Dec) to 67 % (09:15 UTC 7 Dec) for all of tranche 2: 18 of its 28 points. Wave 8: 62 % to 64 %; wave 9: 64 % to 66 %; wave 10: 66 % to 67 %. Resets 13 Dec 11:00 UTC.

## Resume prompt
Use the token-budget-runner skill. Resume the task in /home/user/Compiler/handoff/2026-12-06-merge/tbr-step5: run tbr.py status with --root /home/user/Compiler/handoff/2026-12-06-merge/tbr-step5 and read handoff/HANDOFF.md. Step 5 is done; ask the owner whether to mark it complete (tbr.py complete) and whether to start the merge plan's step 6 (two full checks of each folded link) or to stage the map-count data line first.

## Notes from the previous session (done, in progress, next action, open questions, things to avoid)
DONE (7 Dec, resume 9): wave 8 finished (V55, V52, V56), waves 9 (V57-V63) and 10 (V64-V69) launched, reviewed, folded and pushed; tranche 2 closed: 1,518 folded, 294 held, 538 kept staged (sums of TRANCHE-2.md's batch rows); every deferred and waiting line decided (waiting-V.tsv empty); 548 staged lines left in chain-inbox/, none waiting. STATE.md's summary updated (d1018802). Kit change: chain search raises a line by the lines resting on it (SEARCH_RESTING 0.06, kit/f7kit/chain.py; kit/README.md), as V55's flicker lines pushed L6.3 out of recall case R23's top 10; recall 47 of 52, no required case missed. Weekly 64 % (08:08 UTC) to 67 % (09:15 UTC), MEASURED.
DECISION (owner, 7 Dec ~09:25 UTC): Make It Go stands for the rest of the merge, not only tranche 2; the lead goes on without cards. The owner also asked why the budget skill was not run each step and why no fresh session was opened: run handover.py preflight at every load, act on FRESH_NOW/SUGGEST at once in Make It Go (handover.py write --auto, then create_session), never snooze an URGENT alert without the owner's word. Record this decision with tbr.py decision (its text on stdin) in the new session; resume 9 could not (the command takes no argument).
IN PROGRESS: nothing written. Started (not committed): staging the memory-map finding. Plan for it: a slice file chain-inbox/2026-12-07-maps/research-12-fold7-heat-fix-link18.md in the protocol's form (chain-inbox/README.md, 'The form of a staged line'; model: chain-inbox/2026-12-06-merged-kit/kit-lines.md's header), prefix MX (free), one data line MXD1: 'Runs A (4 Dec), E (4 Dec) and A2 (5 Dec) of Banana Native F7 build 4 on the owner's Fold 7 peaked at 33,247, 32,858 and 32,887 real memory maps (50.7, 50.1 and 50.2 % of the assumed 65,530; the app's own counts, 33,878, 33,489 and 33,518, include 631 [page size compat] lines that are not maps), just past the 50 % step at which Banana Native holds speculative compiles; none of the three logs has the hold's line (D18.385), which it writes at the first held compile.' Label [F7]; Checked repo; Source: the three logs with lines 14241, 11200 and 5854 (run A: 2026-12-04-013335-fold7-oot-run-a.log; run E: 2026-12-04-030731-fold7-oot-run-e-cooler.log; run A2: 2026-12-05-140215-fold7-oot-run-a2.log) and `f7 maps log`; Belongs to: link 18, refines D18.72 (its 'hold not reached in a log' is the warm-up). Then chain inbox --check FILE, chain inbox --write, chain index --write, tests; then fold it with a lead decisions file (fold, link 18, marks D18.72 refined) through `python3 kit/f7.py chain fold FILE` (dry, then --write) and the regeneration steps of handoff/2026-12-06-merge/step5/lead-fold.sh; STATE.md if the fact changes a line there (the phone section mentions max_map_count; check). Also the four desk answers in V66's hold reasons (UFO2, UGO2, UGO5, KCO1) can be staged the same way.
NEXT ACTION: tbr.py status; take the weekly reading (token_counter.py limits --probe); stage and fold MXD1 as above; then the merge plan's step 6 (handoff/2026-12-06-merge/PLAN.md line 34: two full checks, Opus then Sonnet, of every line added or changed since the audit of 3 Dec, link page by link page, each with a row log and planted errors). Write step 6 as a plan with tbr.py (estimate first: about 2,000+ lines; ESTIMATED 10-17 points a pass), run the Opus pass link by link with agents (Opus/high), stop at about 77 % weekly (the tranche's 28-point budget) and in any case before 80 %; the Sonnet pass and step 7 after the reset (13 Dec 11:00 UTC) unless the budget allows.
OPEN QUESTIONS (owner's calls, never acted on by a session): merge into the default branch; a history rewrite; sending the two GameNative reports; f7 heat log's 0.70 advice (start mark is 0.55); tbr.py complete for step 5. research/objects/01 section 1.3 misreads issue #183's driver (chain KPD6 is right). The handoff is unsealed only because tbr.py seal wants the skill's absolute path (it holds an organisation ID) in the committed resume prompt: keep such paths out of the public repository.
AVOID: git add .claude/ or git add -A at the root; model names, personal details, time zones or organisation IDs in repository files; running chain fold --write while another runs; recording a batch before its write shows 'written:' with 0 problems and the counts rose; waiting on a test run by grepping for 'problem' (the first line says '0 problems'): wait for '^OK' or '^FAILED'; sed replacements on lead files whose old and new texts share the pattern (V59's first dry run failed that way).
BUDGET: weekly 67 % at 09:15 UTC 7 Dec (MEASURED); the tranche budget (28 points from 49 %) leaves about 10 points, to about 77 %; stop before 80 %. Resets 13 Dec 11:00 UTC.
UPDATE (resume 9, after the handover above was first written): the owner uploaded token-budget-runner version 16 and it is installed in resume 9's container (the synced skills folder; a fresh container loads the owner's own copy, so check `handover.py depth --help` exists). It reads the session depth: resume 9 is depth 8 of 8, so it could not open resume 10 (create_session, scheduled tasks and reminders are refused; archiving does not lower it); the owner opens resume 10 by hand, which has depth 0 and can fan out later: with the skill's depth rules, once within two levels of the limit one orchestrator session opens every later session instead of chaining. FIRST ACTIONS in resume 10: `get_session` (no id), then `handover.py depth --set N`; `tbr.py setup --apply --scope project --mode go --budget 10% --unit usage_percent --calibrate on --verbosity normal --auto-archive on` (these project answers live in the uncommitted .claude/ folder, so a fresh clone lacks them); then `handover.py preflight`; `handover.py cleanup` should list resume 9's and 8's chats for archiving (auto-archive is on, per the owner's 7 Dec answer: old chats archived automatically once idle). The model on resume 9 was switched by the owner to Sonnet; resume 10 runs on Opus/high (the owner's decision for the lead's checks).
