# Handover: Fold the exam's 55 staged fixes (2026-12-08-exam)
Written 2026-12-08 01:50 for the session named: Compiler · resume 1 · Fold the exam's 55 staged fixes (2026-12-08-e… · opus/high
Run the next session as opus / high.

## Why a fresh session
MEASURED context 27.3% of your window (272,827 tokens) per request now; about 15 requests ahead (ESTIMATED). Continuing here ~483,341 weighted tokens, a fresh session ~405,392: saves about 77,949 tokens (16%). Window size 1,000,000 tokens (your setting). Threshold: suggest at 30% of the window filled, or a saving of 15% and 50,000 tokens; a different session opens by itself when a fresh session saves 15% and 50,000 tokens (change: `handover.py threshold`). A fresh session is priced at a start of 73,532 tokens (MEASURED: this session's own first request) plus 15,000 to read the handover (built-in ESTIMATE). These are the skill's figures: do not recompute them by hand; if one looks wrong, fix the input (`prefs.py set handover.start_tokens N`).

## Original request (verbatim)
Start fold plan and go until 98% of session window check for session refresh using our skill /anthropic-skills:token-budget-runner

## Decisions (verbatim)
--- 2026-12-08T01:39:08+00:00 ---
Owner, 8 Dec: 'Start fold plan and go until 98% of session window check for session refresh'. Read as: the 5-hour window (claude.ai calls it the current session) is the stop line at 98 %; no agent launched at 95 % or more (the standing rule); the session-window (context) check at every wave boundary. Model: Opus/high writers and separate Opus/high verifiers with two planted errors each. Found: of the 599 unfolded staged lines, 544 were decided 'kept staged' with reasons on 7 Dec (HELD.tsv); only the 55 exam fixes of 8 Dec are new, so the fold is those 55.

## State (from `tbr.py status`: plan against ledger, checkpoint, next step)
```
Task: Fold the exam's 55 staged fixes (2026-12-08-exam)
Folder: /home/user/Compiler/handoff/2026-12-08-fold/tbr
Mode: go
Request (verbatim, handoff/context/request.md):
  Start fold plan and go until 98% of session window check for session refresh using our skill /anthropic-skills:token-budget-runner
Decisions (verbatim, handoff/context/decisions.md):
  --- 2026-12-08T01:39:08+00:00 ---
  Owner, 8 Dec: 'Start fold plan and go until 98% of session window check for session refresh'. Read as: the 5-hour window (claude.ai calls it the current session) is the stop line at 98 %; no agent launched at 95 % or more (the standing rule); the session-window (context) check at every wave boundary. Model: Opus/high writers and separate Opus/high verifiers with two planted errors each. Found: of the 599 unfolded staged lines, 544 were decided 'kept staged' with reasons on 7 Dec (HELD.tsv); only the 55 exam fixes of 8 Dec are new, so the fold is those 55.
Plan: none saved (handoff/PLAN.md).
Checkpoint: 7 recorded files verify.
Handoff: none sealed. Continue from the plan and ledger above.
```

## Notes from the previous session (done, in progress, next action, open questions, things to avoid)
# Notes from resume 25 (Claude Code; merge step 8 closed; the fold of the exam's fixes, wave A done)

Done and pushed (branch ccr-5756739d-dxf694): merge step 8 closed (exam record in chain/exam/, the 55 fixes staged in chain-inbox/2026-12-08-exam/ as EX and EY, score sentences, PLAN.md Progress, ledger complete); old chats of resumes 23 and 24 archived on the owner's yes. Then the owner: "Start fold plan and go until 98% of session window check for session refresh" (Opus/high writers, separate Opus/high verifiers with planted errors; stop at 98 % of the 5-hour window, no launch at 95 %+).

The fold: only the exam's 55 lines are new (544 others were kept staged with reasons on 7 Dec, HELD.tsv). Wave A done: handoff/2026-12-08-fold/out-EX and out-EY (decisions.jsonl, notes.tsv); together they dry-run clean (33 folded, 22 already in the chain, 35 edits, 0 problems). Read handoff/2026-12-08-fold/README.md first.

Next action (resume 26, Opus/high lead, subagents not sessions): wave B, one Opus/high verifier per file. Copy each decisions.jsonl to decisions-verify.jsonl with two planted errors (change a figure in a fold's cell, or a mark's target, or an edit's new text), key in the scratchpad until scored; brief: read every decision, edit and mark at its sources (FOLDING.md's gates), write verify-EX/verdicts.tsv (staged_or_edit, accept|amend|reject, the fix, source read). Score the plants; turn amends into lead-EX.jsonl / lead-EY.jsonl (merge5.py schema), run merge5.py EX and EY, dry-run both finals together, then `chain fold --write` both, chain check, chain index --write, chain prep, chain inbox --write, chain plan --write, the tests; STATE.md's line "599 staged lines wait ... 544 kept staged ... and the exam's 55" becomes 544 waiting (all kept staged); a STALE-FIXED row if a statement changes; TOKEN-ALLOCATION.md row 17 for wave B; commit and push.

Things to check: EY added an edit of C5.16's status (third confound: the CPU cap shift) the staged line did not ask for; 05-heat.md has about 3 bytes free after the two files; link 10 and link 18 page 1 are tight.

Budget (MEASURED 01:50 UTC): 5-hour 79 %, weekly 21 %; resets 8 Dec 04:00 and 12 Dec 22:00 UTC. Wave A: 2 agents, 544,332 notice tokens, about 2 five-hour points with the lead.
Old chat: this session (resume 25) is archived only on the owner's yes.
Things to avoid: never git add .claude/; run git with TZ=UTC; fetch and merge before each push (the daily chain-prep job pushes too); generated-file conflicts: take theirs, then regenerate.
