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
