# Handover: Fold the exam's 55 staged fixes (2026-12-08-exam)
Written 2026-12-08 06:36 for the session named: Compiler · resume 3 · Fold the exam's 55 staged fixes (2026-12-… · sonnet/medium
Run the next session as sonnet / medium.

## Why a fresh session
MEASURED context 45.3% of your window (181,310 tokens) per request now; about 15 requests ahead (ESTIMATED). Continuing here ~363,852 weighted tokens, a fresh session ~341,400: saves about 22,452 tokens (6%). Window size 400,000 tokens (your setting). Threshold: suggest at 30% of the window filled, or a saving of 15% and 50,000 tokens; a different session opens by itself when a fresh session saves 15% and 50,000 tokens (change: `handover.py threshold`). A fresh session is priced at a start of 65,171 tokens (MEASURED: this session's own first request) plus 2,000 to read the handover (MEASURED size of the handover on disk). These are the skill's figures: do not recompute them by hand; if one looks wrong, fix the input (`prefs.py set handover.start_tokens N`).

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
# Notes from resume 27 (Claude Code, depth 0, started by the owner)

Done and pushed (commit 679f63ca on ccr-f177fc09-nrpnrs, one commit ahead of ccr-5756739d-dxf694):
- Staged resume 26's three desk lines in chain-inbox/2026-12-08-desk/ (slice desk-licence, prefix LE): LED1 (Banana Native v0.3.54's source archive; sizes measured again: 95.6 MB with one xz thread, 97.1 MB with three, 132.4 MB gzip, so APPLY.md's 95.6 and ITEM11's 97.2 differ only by xz threads), LED2 (GameNative's LICENSE is GPL-3.0-or-later; four closed parts; re-read at c1dc119), LED3 (GameNative F7's archive, 154.1 MB in 4 parts, as GNLIC measured).
- New find while checking: LED4, GameNative's THIRD_PARTY_NOTICES at c1dc119 lists closed launcher helpers (steamhost, eahost, rgschost = the Rockstar stand-in, ubihost), downloaded, not in the APK, source in private repositories (answers D8.75's 404), and "each binary also refuses to run outside the app.gamenative package". LEL1 [inferred]: in the F7 app (app.gamenative.f7) a GTA V start through the Rockstar stand-in should fail; route B (Steam Type Normal, Valve's real client) is not touched by the Steam host, but whether GameNative puts the Rockstar stand-in in place on that route is unread.
- Audit, plan, index, STAGED.json rewritten; 403 tests pass; chain verify 20 pass, 0 fail.
- token-budget-runner: setup saved for this project (Make It Go, normal budget, usage %, calibration on, auto-archive on, prompt hook in .claude/settings.json, never committed). This session's window is 400,000 tokens per get_session (saved for this session only; the project setting still says 1,000,000).

Not done, on purpose:
- Resume 25's old chat (session_01XRAVDRZ6EEaNg5PnPSfxUz) was not archived: it shows unpushed_work true. Owner: look first.
- Nothing folded: LED1-LED4 and LEL1 wait in the inbox for a fold the owner starts (decisions can be made from desk/ITEM11 and desk/GNLIC new-line.jsonl, renamed to the LE IDs).

Next action: no desk item is left that needs no phone or owner's word. Owner's calls: C5.27 (one set of heat marks), item 11's Banana Native push (desk/ITEM11/APPLY.md), GameNative F7's closed parts and 155 MB a run, merging the session branches into claude/fold7-research. Phone: open item 1's reads, Ocarina run C and the cooler A/B, GTA V's Legacy key. Worth a desk read when asked: whether GameNative fetches rgschost for a Rockstar title on Steam Type Normal (settles LEL1 for route B).
Things to avoid: never git add .claude/; git with TZ=UTC; never push under banana/ or dispatch a workflow without the owner's word.
