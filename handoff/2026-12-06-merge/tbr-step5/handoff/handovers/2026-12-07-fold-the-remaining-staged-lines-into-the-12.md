# Handover: Fold the remaining staged lines into the chain (merge step 5)
Written 2026-12-07 14:42 for the session named: Compiler · resume 12 · Merge step 6, the two full checks (orchestrator) · opus/high
Run the next session as opus / high (the owner's decision: the lead and the first-check agents on Opus at high effort; the skill's default from the plan's tiers was sonnet / medium).

## Why a fresh session
MEASURED context 23.4% of your window (233,952 tokens) per request now; about 6 requests ahead (ESTIMATED). Continuing here ~168,305 weighted tokens, a fresh session ~116,829: saves about 51,476 tokens (31%). Window size 1,000,000 tokens (your setting). Threshold: suggest at 30% of the window filled, or a saving of 25% and 50,000 tokens; a different session opens by itself when a fresh session saves 25% and 50,000 tokens (change: `handover.py threshold`).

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

--- 2026-12-07T14:31:42+00:00 ---
Owner, 7 Dec ~14:30 UTC, opening resume 11 by hand (depth 0 of 8, MEASURED): use the token-budget-runner skill (version 17 uploaded and installed); Make It Go, no cards; follow the skill's depth rules, so near the limit one orchestrator session opens the later ones; never snooze an alert without the owner's word; stop at about 77 % weekly and in any case before 80 % (67 % at 09:15 UTC 7 Dec, MEASURED; 67 % again by probe at 14:31 UTC); label every figure MEASURED or ESTIMATED; lead and agents on Opus at high effort; never git add .claude/; no organisation ID or personal details in repository files.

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
  ... (3850 more characters in the file: read it)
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
  5c | done | MEASURED weekly 67% to 68% (14:31 to 14:41 UTC, resume 11): MXD1 staged and folded as D18.400; MYD1, MVD1, MZD1 staged and folded as D11.276, D12.473, D16.104 (UFO2, UGO2, UGO5, KCO1 held as answered); 544 staged lines left; this session 4.42 usd list price | /home/user/Compiler/chain/18-banana-native.6.md, /home/user/Compiler/research/STATE.md
Checkpoint: 35 recorded files verify.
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
DONE (7 Dec, resume 11, 14:30-14:45 UTC; depth 0 of 8, MEASURED, opened by the owner): skill v17 installed from the owner's upload (synced skills folder; old copy kept in scratch). Old chats: resume 7 archived (safe-check SAFE), resume 8 already archived; resume 9 (session_01SzSEKwqc2SMqTGRppVD8nV) not yet archived: it was active until 14:26 UTC, so archive it after the safe-check (auto-archive is on). Staged and folded: MXD1 as D18.400 (memory-map peaks of runs A, E, A2: 33,247 / 32,858 / 32,887 real maps; A2 passed half at line 1171 after the prewarm ended at 494; no hold line; refines D18.155, D18.154), commit c0fb75d; MYD1, MVD1, MZD1 as D11.276 (GMU thermal profile units; refines D11.158), D12.473 (Mesa 24 Nov fix leaves the 8-bit per-fiber field; refines D12.11, D12.389), D16.104 (GameNative's only hint session is its HTML5 runtime); UFO2, UGO2, UGO5, KCO1 held as answered; commit e8eea92. STATE.md: 544 staged lines wait. Ledger row 5c logged. Chain check, verify (20 pass, 3 need the network) and 376 tests pass. Weekly 67 % (14:31 UTC) to 68 % (14:41 UTC), MEASURED.
IN PROGRESS: nothing. Step 5's remaining items (the map line and the four desk answers) are done; step 5 itself waits only for `tbr.py complete`, the owner's word (an open question).
NEXT ACTION: be the ORCHESTRATOR for the merge plan's step 6 (handoff/2026-12-06-merge/PLAN.md, step 6: two full checks, Opus then Sonnet, of every line added or changed since the audit of 3 Dec, link page by link page, each check with a row log and planted errors). Start a new tbr task folder for step 6 (tbr.py init "Merge step 6: two full checks of the changed chain lines" --mode go --root handoff/2026-12-06-merge/tbr-step6), count the lines per link page by script (git diff of chain/ since the audit's commit, or IDs not in audit/2026-12-03), estimate (ESTIMATED 10-17 weekly points a pass for about 2,000+ lines; take est high from tbr.py estimate), write PLAN.md and pass gate G1. Run the Opus pass first, link page by link page, with Opus/high agents (subagents, not sessions: they add no depth), each reading its page's changed lines at their sources and writing a row log; the lead plants errors and scores. Resume 9's last summary said: Opus at high effort for the lead and first-check agents, Sonnet at medium for the second check. Gate every wave with tbr.py gate and a plan reading; stop at about 77 % weekly and in any case before 80 %; the Sonnet pass and step 7 after the reset (13 Dec 11:00 UTC) unless the budget allows.
OPEN QUESTIONS (the owner's calls; never act on them): tbr.py complete for step 5; merge into the default branch; a history rewrite; sending the two GameNative reports; f7 heat log's 0.70 advice (start mark 0.55); research/objects/01 section 1.3 misreads issue #183's driver (chain KPD6 is right). YRO1 in chain-inbox/HELD.tsv (the map-count question) is now answered by D18.400: it can leave the inbox as held, same_as MXD1.
AVOID: git add .claude/ or git add -A at the root; model names, personal details, time zones or organisation IDs in repository files; chain fold --write while another runs; waiting on tests by grepping 'problem' (wait for '^OK' or '^FAILED'). gitlab.freedesktop.org is refused by this environment's proxy and GitHub repositories other than ClockworkBlack/Compiler are out of scope: rely on recorded agent reads, and say so. The inbox checker wants a Markdown section in every 'Sections read' Source (logs alone fail).
BUDGET: weekly 68 % at 14:41 UTC 7 Dec (MEASURED); stop at about 77 %, before 80 %. Resets 13 Dec 11:00 UTC.
