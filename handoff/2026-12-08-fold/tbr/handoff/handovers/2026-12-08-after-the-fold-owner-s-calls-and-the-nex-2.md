# Handover: After the fold: owner's calls and the next work
Written 2026-12-08 04:08 for the session named: Compiler · resume 2 · After the fold: owner's calls and the… · opus/high/medium
Run the next session as opus/high / medium.

## Why a fresh session
MEASURED context 36.8% of your window (368,018 tokens) per request now; about 15 requests ahead (ESTIMATED). Continuing here ~649,940 weighted tokens, a fresh session ~496,938: saves about 153,001 tokens (24%). Window size 1,000,000 tokens (your setting). Threshold: suggest at 30% of the window filled, or a saving of 15% and 50,000 tokens; a different session opens by itself when a fresh session saves 15% and 50,000 tokens (change: `handover.py threshold`). A fresh session is priced at a start of 103,654 tokens (MEASURED: this session's own first request) plus 2,000 to read the handover (MEASURED size of the handover on disk). These are the skill's figures: do not recompute them by hand; if one looks wrong, fix the input (`prefs.py set handover.start_tokens N`).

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
# Notes from resume 26 (Claude Code, orchestrator at depth 7 of 8)

Done and pushed (branch ccr-5756739d-dxf694), each piece written by a child or subagent and checked by a separate Opus/high verifier or reviewer carrying two planted errors (all 22 plants found across the night):
- The exam's 55 fixes folded: 33 new chain lines, 22 already in, 35 edits (handoff/2026-12-08-fold/README.md).
- The 544 held lines re-checked by five child sessions: 17 already in the chain (held), 527 kept staged with reasons dated 8 Dec, none to fold (held-recheck/).
- Open item 5's desk work closed: ITEM5 (f7 report overruns, idle re-find, stub minute), KIT2 (heat log advises 0.55; ab runs A B B A B A A B), KIT3 (ab/compare/report give frame step-downs and minutes to the first; FPS 07 gap 7 closed). 403 tests pass; chain verify 20 pass, 0 fail.
- Open item 11: Banana Native F7's licence files and workflow patch prepared in desk/ITEM11/ (not pushed: a push under banana/ starts a build); GameNative F7's dispatch-only workflow now hands each APK over with licence, notices and source (GNLIC; not dispatched).

Owner's calls (waiting):
- Item 11, Banana Native F7: apply desk/ITEM11/APPLY.md's one push (starts the build; overwrites refs/builds/banana-f7); upstream's dm/games/ in a public ref.
- Item 11, GameNative F7: the four closed parts every GameNative APK carries (libredirect.so, libsteambootstrap.so, libkgslshim.so, perfsdk-v1.0.0.jar) in a public hand-over, or move it off the public repository; about 155 MB a run.
- Archive the finished child sessions (held-recheck L12, L13, L14, L19, REST; desk ITEM5, ITEM11, KIT2, KIT3, GNLIC) and resume 25's chat (it showed unpushed_work true; look first).
- Adding the merged work to the default branch claude/fold7-research.

Next action (the owner starts the next session; this one is at depth 7): no desk item is left that needs no phone, except C5.27 (one set of heat marks to replace the four: a decision) and staging three small lines (desk/ITEM11/new-line.jsonl, desk/GNLIC/new-line.jsonl). The next real data is the phone's: open item 1's reads, Ocarina's run C and the clean cooler A/B, GTA V's Legacy key. After the first dispatched GameNative F7 run, update V41 and D18.63 (desk/GNLIC/STATE-EDITS.md).

Budget (MEASURED, probe): the 5-hour window went 79 % → 89 % from 01:52 to 03:50 UTC, then reset at 04:00 (0 % at 04:06); weekly 21 % → 24 %. TOKEN-ALLOCATION.md rows 17–22.
Things to avoid: never git add .claude/; git with TZ=UTC; fetch and merge before each push (Chain prep pushes too); never push under banana/ or dispatch a workflow without the owner's word.
