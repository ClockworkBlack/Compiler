# Handover: Merge step 6: two full checks of the changed chain lines
Written 2026-12-07 15:59 for the session named: Compiler · resume 15 · Merge step 6, wave 3 fixes and the D lines (orchestrator) · opus/high
Run the next session as opus / high.

## Why a fresh session
MEASURED context 16.4% of your window (163,697 tokens) per request now; about 24 requests ahead (ESTIMATED). Continuing here ~549,347 weighted tokens, a fresh session ~283,344: saves about 266,003 tokens (48%). Window size 1,000,000 tokens (your setting). Threshold: suggest at 30% of the window filled, or a saving of 25% and 50,000 tokens; a different session opens by itself when a fresh session saves 25% and 50,000 tokens (change: `handover.py threshold`).

## Original request (verbatim)
Orchestrator for the merge plan's step 6 (handoff/2026-12-06-merge/PLAN.md): two full checks (Opus, then Sonnet) of every chain line added or changed since the audit of 3 Dec, link page by link page, each check with a row log and planted errors. Owner's standing request for the merge (verbatim in handoff/2026-12-06-merge/context/ and tbr-step5/handoff/context/request.md): fold all data into the chain at chain standards, zero errors, best evaluated agents and efforts for token efficiency. This session's brief from the owner: Make It Go, no cards; lead and first-check agents on Opus at high effort; subagents, not sessions; stop at about 77 % weekly and in any case before 80 %; label every figure MEASURED or ESTIMATED; never git add .claude/; no organisation ID or personal details in repository files.

## Decisions (verbatim)
--- 2026-12-07T14:47:01+00:00 ---
Lead (Make It Go, the recommended option, not asked): step 6's first pass cannot finish this week (4,867 lines new or changed since ffb36b84; ESTIMATED 39-58 points a pass; 9 points left to the 77% stop). The Opus pass runs by weight: wave 1 = every new or changed C, S, B line and every line STATE.md, its topic pages, the spine or TRACES cites (400 lines, 13 batches); wave 2 = L lines; wave 1's measured points size wave 2. Planted errors: 2 a batch (26), a changed figure in the agent's copy; the key stays outside the repository until scored. Open question for the owner: two full passes of every line, or a sampled second pass of the D lines, after the reset.

--- 2026-12-07T14:47:01+00:00 ---
Lead, 14:50 UTC: the skill's URGENT fresh-session alert (42% saving) assumes a new session starts at 22,000 tokens (FRESH_BASE). This project's sessions start at 72,873 (MEASURED, this session's first request: CLAUDE.md loads STATE.md and the spine). Its own cost() with that start gives 14.5%, and 3.8% with the 15,000 tokens a fresh session needs to read the handover, brief and plant key: under the 15% threshold. Continue here; not snoozed; re-checked at each wave boundary with the measured start.

--- 2026-12-07T15:01:48+00:00 ---
Lead, resume 13, about 15:15 UTC: the fresh-session ALERT (36% saving at 150,400 tokens of context) assumes a 22,000-token start. With this project's MEASURED start of 72,873 tokens the skill's own cost() gives -5.2% (a fresh session costs more), and -17.6% with the 15,000 tokens of reading a fresh session needs. Continue here; not snoozed. Steps 2 and 3 run together: 9 Opus/high fixer agents (FIX-BRIEF.md, fix-F1..F9.tsv) and wave 2's 17 Opus/high checkers (the 578 L lines, 2 plants a batch, key in the scratchpad until scored). Gate: GO, spent 2 + next 2 <= 8.1 points.

--- 2026-12-07T15:46:20+00:00 ---
Lead, resume 13, 15:47 UTC: waves 1 and 2 are checked and corrected (68% to 75% weekly, MEASURED). The fresh-session ALERT (context 396k) recomputed with the measured start of 72,873 tokens gives 8-36% saving for 8-12 requests ahead; wave 3 adds about 8 agents' notifications, so hand over now at this step boundary. Resume 14 (opus/high) runs wave 3's check of the 276 O lines only (about 0.7 point), scores it, commits, writes the handover and seals before 77%. The D lines (about 3,600), wave 3's fixes and the Sonnet pass wait for the reset (13 Dec 11:00 UTC).

--- 2026-12-07T15:48:37+00:00 ---
Lead, resume 14, about 15:55 UTC: preflight PLAN_TIGHT at 75% weekly (MEASURED); this skill copy has depth and cleanup; depth 3 of 8 (MEASURED, get_session). Step 4 started: wave 3's 276 O lines in 8 batches (W3-01..08, 2 plants each, key in the scratchpad), 8 Opus/high checkers. ESTIMATED 0.7 point; gate: 75 + 0.7 < 77. Resume 13 is idle with its commits on the remote but its record says unpushed_work (most likely local .claude state): not archived, like resume 12.

--- 2026-12-07T15:58:47+00:00 ---
Lead, resume 14, about 16:00 UTC: wave 3 checked and scored (15 of 16 plants caught, 90 of 260 real lines flagged, MEASURED). A plan probe reads 77% weekly (MEASURED), the stop line: wave 3's fixes are not started; records committed, then the handover and seal for after the reset (13 Dec 11:00 UTC). The probe's FRESH_NOW alert is not acted on by opening a session now: any session now would spend past the stop; the next one opens after the reset.

## State (from `tbr.py status`: plan against ledger, checkpoint, next step)
```
Task: Merge step 6: two full checks of the changed chain lines
Folder: /home/user/Compiler/handoff/2026-12-06-merge/tbr-step6
Mode: go
Request (verbatim, handoff/context/request.md):
  Orchestrator for the merge plan's step 6 (handoff/2026-12-06-merge/PLAN.md): two full checks (Opus, then Sonnet) of every chain line added or changed since the audit of 3 Dec, link page by link page, each check with a row log and planted errors. Owner's standing request for the merge (verbatim in handoff/2026-12-06-merge/context/ and tbr-step5/handoff/context/request.md): fold all data into the chain at chain standards, zero errors, best evaluated agents and efforts for token efficiency. This session's brief from the owner: Make It Go, no cards; lead and first-check agents on Opus at high effort; subagents, not sessions; stop at about 77 % weekly and in any case before 80 %; label every figure MEASURED or ESTIMATED; never git add .claude/; no organisation ID or personal details in repository files.
Decisions (verbatim, handoff/context/decisions.md):
  --- 2026-12-07T14:47:01+00:00 ---
  Lead (Make It Go, the recommended option, not asked): step 6's first pass cannot finish this week (4,867 lines new or changed since ffb36b84; ESTIMATED 39-58 points a pass; 9 points left to the 77% stop). The Opus pass runs by weight: wave 1 = every new or changed C, S, B line and every line STATE.md, its topic pages, the spine or TRACES cites (400 lines, 13 batches); wave 2 = L lines; wave 1's measured points size wave 2. Planted errors: 2 a batch (26), a changed figure in the agent's copy; the key stays outside the repository until scored. Open question for the owner: two full passes of every line, or a sampled second pass of the D lines, after the reset.
  
  --- 2026-12-07T14:47:01+00:00 ---
  Lead, 14:50 UTC: the skill's URGENT fresh-session alert (42% saving) assumes a new session starts at 22,000 tokens (FRESH_BASE). This project's sessions start at 72,873 (MEASURED, this session's first request: CLAUDE.md loads STATE.md and the spine). Its own cost() with that start gives 14.5%, and 3.8% with the 15,000 tokens a fresh session needs to read the handover, brief and plant key: under the 15% threshold. Continue here; not snoozed; re-checked at each wave boundary with the measured start.
  
  --- 2026-12-07T15:01:48+00:00 ---
  Lead, resume 13, about 15:15 UTC: the fresh-session ALERT (36% saving at 150,400 tokens of context) assumes a 22,000-token start. With this project's MEASURED start of 72,873 tokens the skill's own cost() gives -5.2% (a fresh session costs more), and -17.6% with the 15,000 tokens of reading a fresh session needs. Continue here; not snoozed. Steps 2 and 3 run together: 9 Opus/high fixer agents (FIX-BRIEF.md, fix-F1..F9.tsv) and wave 2's 17 Opus/high checkers (the 578 L lines, 2 plants a batch, key in the scratchpad until scored). Gate: GO, spent 2 + next 2 <= 8.1 points.
  
  --- 2026-12-07T15:46:20+00:00 ---
  Lead, resume 13, 15:47 UTC: waves 1 and 2 are checked and corrected (68% to 75% weekly, MEASURED). The fresh-session ALERT (context 396k) recomputed with the measured start of 72,873 tokens gives 8-36% saving for 8-12 requests ahead; wave 3 adds about 8 agents' notifications, so hand over now at this step boundary. Resume 14 (opus/high) runs wave 3's check of the 276 O lines only (about 0.7 point), scores it, commits, writes the handover and seals before 77%. The D lines (about 3,600), wave 3's fixes and the Sonnet pass wait for the reset (13 Dec 11:00 UTC).
  
  --- 2026-12-07T15:48:37+00:00 ---
  Lead, resume 14, about 15:55 UTC: preflight PLAN_TIGHT at 75% weekly (MEASURED); this skill copy has depth and cleanup; depth 3 of 8 (MEASURED, get_session). Step 4 started: wave 3's 276 O lines in 8 batches (W3-01..08, 2 plants each, key in the scratchpad), 8 Opus/high checkers. ESTIMATED 0.7 point; gate: 75 + 0.7 < 77. Resume 13 is idle with its commits on the remote but its record says unpushed_work (most likely local .claude state): not archived, like resume 12.
  
  --- 2026-12-07T15:58:47+00:00 ---
  Lead, res
  ... (440 more characters in the file: read it)
Plan (handoff/PLAN.md) against the ledger:
  1 | done | Opus pass, wave 1: the 400 weightiest lines (every new or changed C, S and B line, and every line STATE.md, its topic pages, the spine or TRACES cites) in 13 batches with 2 planted errors each (26)
  2 | done | the lead reads every line flagged in wave 1 at its sources and writes the corrections (chain fold edits), with STATE.md and STALE-FIXED.md in the same commit
  3 | done | Opus pass, wave 2: the L lines next (577), as far as the budget allows, the same way
  4 | done | Opus pass, wave 3: check the 276 O lines (8 batches of about 35, 2 plants each, key in the scratchpad until scored; fixes after the reset), then handover and seal; the rest of the Opus pass (D lines, about 3,600), the fixes, the Sonnet pass and step 7 after the reset
  5 | not started | after the reset (13 Dec 11:00 UTC): wave 3's fixes: the 90 lines in step6/flagged-W3.tsv (and O7.4's Xiaomi point, WAVE-3.md) to fixers in groups by link order (FIX-BRIEF.md), then verifiers (VERIFY-BRIEF.md), then the lead writes them with STATE.md and STALE-FIXED.md | C | opus/high | 1.5 points (ESTIMATED from waves 1 and 2) | chain check, verify and tests pass; one commit
  6 | not started | Opus pass, wave 4 on: the D lines (about 3,592, by link), the same way, as far as each week allows; BRIEF.md first asks for numbers inside names (Android, One UI, Adreno, Mesa, DXVK versions) to be checked like any figure | C | opus/high | about 9 points a 1,000 lines with fixes (ESTIMATED) | rows scored, corrections committed
  7 | not started | the Sonnet pass (the owner's open question: every line, or a sample of the D lines) | B | sonnet/medium | ESTIMATED once 6 is sized | rows scored
  8 | not started | the merge plan's step 7 | B | as that step says |  | its own record
Next step: 5.
Ledger rows outside the plan:
  0 | done | ESTIMATED 10 requests | /home/user/Compiler/handoff/2026-12-06-merge/step6/BRIEF.md
Checkpoint: 1 of 23 recorded files DO NOT VERIFY. Resolve these before any new work:
  CHANGED  handoff/PLAN.md  -> a record changed outside tbr.py; check it against the ledger before going on
Handoff: none sealed. Continue from the plan and ledger above.
```

## Notes from the previous session (done, in progress, next action, open questions, things to avoid)
UPDATE 16:35 UTC (resume 14, after this handover was written): on the owner's "continue" step 5 (wave 3's fixes) ran and is DONE (138 edits, new lines O11.38-O11.41, 376 tests pass; step6/WAVE-3.md, "The corrections"); weekly 78% (MEASURED). Start at step 6, the D lines: see HANDOFF.md's Next action, which supersedes the NEXT ACTION below.
DONE (7 Dec, resume 14, about 15:48-16:05 UTC; depth 3 of 8, MEASURED with get_session; this skill copy has `handover.py depth` and `cleanup`). Step 4 of tbr-step6's PLAN: wave 3's check of the 276 O lines, 8 Opus/high checkers (BRIEF.md), scored: 15 of 16 plants caught (missed: O7.6's "Android 17" changed to 12, a version number inside a name), 260 real lines: 170 ok, 72 partly, 12 stale, 4 wrong (O12.24, O12.28, O14.17, O19.9: an ID reused for new text), 2 unsure; 90 flagged in step6/flagged-W3.tsv, NONE applied. Record: step6/WAVE-3.md; key step6/plants-W3.json committed after scoring. STATE.md's last-updated line says waves 1-3 checked. chain check holds. Weekly 75% (15:47) to 77% (about 16:00 UTC), MEASURED: the stop line, so the fixes did not start.
IN PROGRESS: nothing; every agent has reported and its output is committed.
NEXT ACTION (after the reset, 13 Dec 11:00 UTC; opus/high): PLAN step 5, wave 3's fixes (fixers in groups by link order from flagged-W3.tsv with FIX-BRIEF.md, then VERIFY-BRIEF.md, then write with `chain fold`; also O7.4's Xiaomi point, WAVE-3.md). Then step 6, the D lines (about 3,592) with build_batches.py (kinds D), the brief first amended to check numbers inside names. Then the Sonnet pass (step 7, owner's scope question) and the merge plan's step 7.
OPEN QUESTIONS (the owner's; never act on them): when the cooler went on in run E (C5.24, D5.176, L5.51, O9.32); the Sonnet pass's scope; step 5's `tbr.py complete`; merge to the default branch; a history rewrite; sending the two GameNative reports; f7 heat log's 0.70 advice; research/objects/01 section 1.3; resumes 12 and 13 are not archived (13 was running again at 15:50 recording its depth; 12's record says unpushed_work): the owner may archive both.
HELD LINES (need a source not in this container): D3.22, D6.29, D17.38, L16.27, L18.47, L14.74/L14.75; from wave 3, O7.2 (Banana Native clone), O10.29, O10.30, O13.31, O14.24 (GameNative source). Leads: step6/leads-for-next-pass.tsv, expert/dxvk/10 section 8 against D14.445.
AVOID: copying a row from a batch file into the chain (planted rows are wrong on purpose); git add .claude/; model names, personal details, time zones or organisation IDs in repository files; agents sharing a scratchpad. Links 5's and 14's first pages are full: long corrections go in a new staged line (chain-inbox/2026-12-07-step6 shows the form). The stop hook asks for a commit whenever agents write output: checkpoint commits of out-W*/ are fine (the key stays outside until scored). A "Chain prep" Actions run pushes here: on a rejected push, fetch and merge. The skill's fresh-session alert assumes a 22,000-token start; this project's is 72,873 (MEASURED): recompute before acting.
BUDGET: weekly 77% at about 16:00 UTC 7 Dec (MEASURED); nothing more this week. Resets 13 Dec 11:00 UTC.
