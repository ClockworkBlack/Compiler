# Handover: Merge step 6: two full checks of the changed chain lines
Written 2026-12-07 17:26 for the session named: Compiler · resume 4 · Merge step 6: two full checks of the changed… · opus/high
Run the next session as opus / high.

## Why a fresh session
HOLD: the work is sealed and its handover is current, so a fresh session now would have nothing to do and would only spend plan; the sealed handover is the fresh start. No alert, no card, nothing to snooze. It clears by itself once a step is logged after the seal. (MEASURED context 49.5% of your window (495,448 tokens) per request now; about 18 requests ahead (ESTIMATED). Continuing here ~1,992,154 weighted tokens, a fresh session ~1,447,892, the work resumes after the plan reset, so the cache is cold either way: saves about 544,261 tokens (27%). Window size 1,000,000 tokens (your setting). Threshold: suggest at 30% of the window filled, or a saving of 15% and 50,000 tokens; a different session opens by itself when a fresh session saves 15% and 50,000 tokens (change: `handover.py threshold`).)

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

--- 2026-12-07T16:11:40+00:00 ---
Owner, 7 Dec about 16:10 UTC, typed: '/token-budget-runner continue' at 77% weekly (MEASURED). Lead reads it as the owner's word to continue past the 77% stop, never past 80%: step 5 (wave 3's fixes) runs with a probe before each launch and no launch at 79% or more. Fresh-session alert (38%) recomputed with the measured 72,873-token start: a fresh session costs more; continue here, not snoozed.

--- 2026-12-07T16:39:59+00:00 ---
Owner, 7 Dec about 16:45 UTC, switched this session to Sonnet and typed: '/token-budget-runner evaluate how much will take to complete task and do setup'. Lead (Make It Go, nothing asked): sized the rest of step 6 and step 7 at about 56 plan points expected, 68 high, from 78 agents for about 11 points in waves 1-3 (0.14 a point an agent, MEASURED to +-1 point per reading); budget set to 72% for the task (high plus 10% reserve); standards stop_at_plan_pct set to 80 (the owner's 'before 80%') in this container's .claude/tbr-standards.json; PLAN.md rows 6-8 carry the estimates; no resume scheduled and no fresh session opened (nothing can run before the reset on 13 Dec 11:00 UTC; the sealed handover is the fresh start). Fresh-session alert (54% saving) recomputed: it counts a cold cache after a pause, which holds for any later request, but a session opened now has no work to do until the reset, so it would only cost; not snoozed.

--- 2026-12-07T16:51:24+00:00 ---
Owner, 7 Dec about 17:05 UTC, answered the setup cards after the skill update: Make It Go, archive old chats automatically, reminder hook in this project, keep for this project (skipped the fresh-session card twice). Lead: applied with tbr.py setup --apply --scope project --mode go --auto-archive on --hook-choice project; setup recorded done. Fresh session NOT opened: with this project's measured start (72,873 tokens plus about 15,000 to read the handover) and a warm 1-hour cache, a fresh session saves about 8% over the next 15 requests (ESTIMATED), under the 15% bar; nothing runs before the reset on 13 Dec 11:00 UTC and the sealed handover is the fresh start. Not snoozed: the alert stays. The .claude files are not committed, so the resume prompt now carries the restore commands.

--- 2026-12-07T17:25:28+00:00 ---
Owner, 7 Dec about 17:25 UTC: 'You have 95% capacity now. Continue' (weekly usage reads 78%, MEASURED). Lead (Make It Go): read as the stop line moving from 80% to 95%: stop_at_plan_pct=95; launch no wave at 93% or more (a wave overshoots 1-2 points), never pass 95%; about 15 points (ESTIMATED 100 agents) this week. Order: step 6 now, the Opus check of the D lines by link in batches of 35 first (about 14 points for 103 checkers), fixes after, as the budget allows, the rest after the reset on 13 Dec 11:00 UTC; the brief first asks for numbers inside names to be checked. A fresh Opus/high orchestrator session runs it (this session's context is 450k tokens a request).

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
  ... (3383 more characters in the file: read it)
Plan (handoff/PLAN.md) against the ledger:
  1 | done | Opus pass, wave 1: the 400 weightiest lines (every new or changed C, S and B line, and every line STATE.md, its topic pages, the spine or TRACES cites) in 13 batches with 2 planted errors each (26)
  2 | done | the lead reads every line flagged in wave 1 at its sources and writes the corrections (chain fold edits), with STATE.md and STALE-FIXED.md in the same commit
  3 | done | Opus pass, wave 2: the L lines next (577), as far as the budget allows, the same way
  4 | done | Opus pass, wave 3: check the 276 O lines (8 batches of about 35, 2 plants each, key in the scratchpad until scored; fixes after the reset), then handover and seal; the rest of the Opus pass (D lines, about 3,600), the fixes, the Sonnet pass and step 7 after the reset
  5 | done | after the reset (13 Dec 11:00 UTC): wave 3's fixes: the 90 lines in step6/flagged-W3.tsv (and O7.4's Xiaomi point, WAVE-3.md) to fixers in groups by link order (FIX-BRIEF.md), then verifiers (VERIFY-BRIEF.md), then the lead writes them with STATE.md and STALE-FIXED.md
  6 | STARTED, NOT FINISHED | Opus pass, wave 4 on: the D lines (about 3,592, by link), the same way, as far as each week allows; BRIEF.md first asks for numbers inside names (Android, One UI, Adreno, Mesa, DXVK versions) to be checked like any figure | C | opus/high | 38 points high, about 30 expected (ESTIMATED: 103 checkers of 35 lines, 60-84 fixers, 30-42 verifiers at 0.14 plan points an agent, MEASURED over waves 1-3) | rows scored, corrections committed
  7 | not started | the Sonnet pass (the owner's open question: every line, or a sample of the D lines) | B | sonnet/medium for checkers, opus/high for fixers and verifiers | 27 points high, about 23 expected for every line (ESTIMATED: 139 checkers at half the Opus price, then 74-122 Opus fixers and verifiers for 15-25 % flagged); about 10 points for a sample of the D lines only | rows scored
  8 | not started | the merge plan's step 7 | B | sonnet/medium (the plan's step 7 may raise it) | not sized (ESTIMATED 3 points or less) | its own record
Next step: 6. It was started and not logged done: redo it from its start.
Ledger rows outside the plan:
  0 | done | ESTIMATED 10 requests | /home/user/Compiler/handoff/2026-12-06-merge/step6/BRIEF.md
Checkpoint: 1 of 29 recorded files DO NOT VERIFY. Resolve these before any new work:
  CHANGED  handoff/handovers.json  -> a record changed outside tbr.py; check it against the ledger before going on
Handoff: sealed 2026-12-07T17:25:49+00:00 and current. Read handoff/HANDOFF.md, then continue from its Next action.
```

## Earlier HANDOFF.md
# HANDOFF Merge step 6: two full checks of the changed chain lines, waves 1-3 checked and corrected, 2026-12-07T16:35Z | ROOT handoff/2026-12-06-merge/tbr-step6

## Original request
handoff/context/request.md (verbatim); the whole merge's request and the owner's decisions are in handoff/2026-12-06-merge/context/ in the repository.

## Decisions and constraints
handoff/context/decisions.md (verbatim). In short:
- Mode Make It Go, no cards; the lead and the first-check agents on Opus at high effort; subagents, not sessions; stop at about 77 % weekly, before 80 %; every figure labelled MEASURED or ESTIMATED.
- Standing: zero errors; push only to ccr-5756739d-dxf694; no pull request; no history rewrite; the repository is public (no personal details, time zones, organisation IDs or model names in repository files); never git add .claude/; never renumber or reuse a chain ID; agents read and propose, the lead verifies and writes; never copy a row from a batch file into the chain (planted rows are wrong on purpose).
- The skill's fresh-session alert assumes a 22,000-token start; this project's sessions start at 72,873 tokens (MEASURED): recompute before acting on it.

## Done
- Step 0: setup, the 4,867 lines new or changed since ffb36b84 listed (step6/lines-since-audit.json), step6/BRIEF.md.
- Step 1: wave 1, the 400 weightiest lines checked (step6/WAVE-1.md).
- Step 2: wave 1's corrections written (950e901; step6/WAVE-1.md, "The corrections").
- Step 3: wave 2, the 577 L lines checked and corrected (92f82f0; step6/WAVE-2.md).
- Step 4: wave 3, the 276 O lines checked and scored: 15 of 16 plants caught, 90 of 260 real lines flagged (step6/WAVE-3.md, step6/flagged-W3.tsv).
- Step 5: wave 3's fixes, on the owner's "continue" (16:10 UTC): 6 fixers, 3 verifiers (115 accept, 30 amend, 1 reject); 138 edits written and 4 new lines O11.38-O11.41 (link 11's first page is full); two outside pages and STALE-FIXED.md; chain check holds, chain verify 20 pass 0 fail 3 skipped, 376 tests pass (step6/WAVE-3.md, "The corrections").

## In progress
Step 6: started, not yet run. BRIEF.md now asks for version numbers inside names to be checked; the batches (W4) are not built; no D line is checked yet. Handed to a fresh Opus/high lead (see Next action).

## Remaining steps
- Step 6: wave 4 on, the D lines (about 3,592), BRIEF.md first amended to check numbers inside names.
- Step 7: the Sonnet pass (the owner's scope question).
- Step 8: the merge plan's step 7.

## Next action
Step 6 starts NOW, not after the reset: the owner said at 17:25 UTC 7 Dec "You have 95% capacity now. Continue" (weekly 78 %, MEASURED), read as the stop line moving to 95 %: launch no wave at 93 % or more (a wave overshoots 1-2 points), never pass 95 % (stop_at_plan_pct=95; restore it in a new container, see the resume prompt). About 15 points this week (ESTIMATED 100 agents at 0.14 a point). Lead: opus/high. Order: (1) the Opus check of the 3,592 D lines (and the 22 M lines) by link with `python3 handoff/2026-12-06-merge/step6/tools/build_batches.py W4 D 35 <your scratchpad>/plants-W4.json` (the key stays in your scratchpad until scored; the brief already asks for version numbers inside names), one Opus/high agent a batch, as waves 1-3 (BRIEF.md; prompt: "Read .../step6/BRIEF.md and follow it exactly. Your batch: W4-NN ... Reply in 5 lines at most."), 8 to 17 agents a wave, a plan probe before each wave; score with score.py, commit each wave (a Stop hook asks for commits whenever agents write output). The D lines per link (unchecked): 1:28, 2:53, 3:67, 4:37, 5:428, 6:86, 7:171, 8:33, 10:253, 11:255, 12:418, 13:341, 14:434, 15:39, 16:63, 17:73, 18:371, 19:353, 20:89; link 14's and link 5's first pages are full, so their long corrections go in staged lines (chain-inbox/2026-12-07-step6 shows the form; link 11 is full too). (2) Fixers and verifiers (FIX-BRIEF.md, VERIFY-BRIEF.md) for what the checks flag, as far as the budget allows; the rest, the Sonnet pass and the merge plan's step 7 after the reset on 13 Dec 11:00 UTC. Write WAVE-4.md like WAVE-3.md; keep HANDOFF.md and the seal current at each wave; STATE.md's last-updated line when a wave is committed.

## Open questions
- The owner's: whether to schedule the resume at reset + 5 minutes (`tbr.py schedule --tool claude --at auto --model opus --effort high`; not done, as it spends plan while nobody is watching); whether the lead of step 6 runs on opus/high as PLAN.md says or on sonnet (the owner switched this session to sonnet for the sizing); when the cooler went on in run E (C5.24, D5.176, L5.51, O9.32); the Sonnet pass's scope (every line or a sample of the D lines); step 5's `tbr.py complete` in tbr-step5; merge to the default branch; a history rewrite; sending the two GameNative reports; f7 heat log's 0.70 advice; research/objects/01 section 1.3.
- Resumes 12 and 13 are not archived (12's record says unpushed_work; 13 was running at 15:50 UTC): the owner may archive both.
- Held lines needing a source not in this container: D3.22, D6.29, D17.38, L16.27, L18.47, L14.74, L14.75, O7.2, O10.29, O10.30, O13.31, O14.24, O14.25 (toybox ps).

## Budget
MEASURED: weekly 68 % (about 14:45 UTC 7 Dec) to 78 % (about 16:45 UTC) for steps 1-5, 78 agents (38 checkers, 27 fixers, 13 verifiers), about 11 points with the lead's own use: 0.14 a point an agent (whole-percent readings, +-1 point each). The owner's "continue" of 16:10 UTC allowed past 77 %, never past 80 %; resets 13 Dec 11:00 UTC.
ESTIMATED, steps 6-8 (PLAN.md rows 6-8 hold the working): the Opus pass over the 3,592 D lines (and 22 M lines) about 30 points expected, 38 high (103 checkers of 35 lines, 60-84 fixers, 30-42 verifiers); the Sonnet pass over every line about 23 expected, 27 high (139 Sonnet checkers at half the Opus price, then 74-122 Opus fixers and verifiers), or about 10 points for a sample of the D lines only; step 8 (the merge plan's step 7) not sized, 3 or less. Total about 56 expected, 68 high; budget 72 % of a weekly limit with the 10 % reserve; about $1,000 expected at the lower-bound $18.1 a point. It fits the first week after the reset only if no other session spends that week (77 points to the 77 % stop). The earlier estimate of 39-58 points a pass (0.8-1.2 a 100 lines) is replaced: a pass is about 30.
Set in this container only (a fresh container needs them again): `tbr.py standards --set stop_at_plan_pct=80 --project` and `tbr.py budget 72%`. After the reset the weekly reading starts near 0, so `tbr.py budget` will then show an end well under 77 %.

## Resume prompt
Use the token-budget-runner skill. Resume the task in handoff/2026-12-06-merge/tbr-step6 (in /home/user/Compiler), after the weekly reset of 13 Dec 11:00 UTC. Saved choices die with each cloud container, so first restore them: `${CLAUDE_SKILL_DIR}/scripts/tbr.py setup --apply --scope project --mode go --auto-archive on --hook-choice project --budget 9% --unit usage_percent --calibrate on --verbosity normal`, then `${CLAUDE_SKILL_DIR}/scripts/evaluator.py calibration add --window seven_day --usd-per-point 18.1` and again with `--usd-per-point 27.2 --model claude-opus-5-5 --effort high` (this project's own reading of 7 Dec: 3 plan points for 81.61 usd, an upper bound; 18.1 is the lower bound), `${CLAUDE_SKILL_DIR}/scripts/units.py calibrate --percent 3 --window week --effective-tokens 20414215` (the same 3 points as 20.4M effective tokens: about 6.8M a point, 680M a week, +-1 point), `${CLAUDE_SKILL_DIR}/scripts/tbr.py --root handoff/2026-12-06-merge/tbr-step6 standards --set stop_at_plan_pct=80 --project` and `${CLAUDE_SKILL_DIR}/scripts/tbr.py --root handoff/2026-12-06-merge/tbr-step6 budget 72%`. Then run ${CLAUDE_SKILL_DIR}/scripts/tbr.py --root handoff/2026-12-06-merge/tbr-step6 status, read handoff/HANDOFF.md and the latest handover in handoff/handovers/, and continue from the Next action (Step 6, the D lines) on Opus at high effort. Once running, archive the old chat with `${CLAUDE_SKILL_DIR}/scripts/handover.py cleanup --auto --old-session session_01SzSEKuEcYFVKZ8Vps2jqtu` (it archives only a chat that is idle with nothing running).

## Notes from the previous session (done, in progress, next action, open questions, things to avoid)
DONE (7 Dec, resume 14, 15:48-17:35 UTC; depth 3 of 8, MEASURED). Steps 1-5 done and sealed (waves 1-3 checked and corrected; WAVE-3.md). The rest was sized (PLAN.md rows 6-8: steps 6-8 about 56 plan points expected, 68 high from 0.14 points an agent) and the skill calibrated to this project's own readings (3 plan points = 81.61 usd = 20.4M effective tokens; restore commands in HANDOFF.md's resume prompt). Resume 13 archived after its safe-check. The owner answered the setup cards: Make It Go, automatic archive, reminder hook, kept for this project.
IN PROGRESS: nothing running. Step 6 is logged started, no batch built, no D line checked.
NEXT ACTION: the owner said at 17:25 UTC "You have 95% capacity now. Continue" (weekly 78%, MEASURED): the stop line is 95%, so step 6 runs NOW. You are the orchestrator, opus/high. Restore the saved choices first (HANDOFF.md's resume prompt: setup, calibration, stop_at_plan_pct=95, budget), then HANDOFF.md's Next action: build the W4 batches of the D lines with build_batches.py (key in your scratchpad), check them with Opus/high subagents in waves of 8-17 with a plan probe before each (launch none at 93% or more), score, commit each wave, then fixers and verifiers as the budget allows. Archive the old chat with `handover.py cleanup --auto --old-session session_01SzSEKuEcYFVKZ8Vps2jqtu` when it is idle.
OPEN QUESTIONS (the owner's; never act on them): the Sonnet pass scope; whether to schedule the resume at the reset; when the cooler went on in run E; merge to the default branch; a history rewrite; sending the two GameNative reports. Resume 12 is idle, not archived.
THINGS TO AVOID: git add .claude/; personal details or organisation IDs in repository files; copying a row from a batch file into the chain; recomputing the skill's fresh-session figures by hand; passing 95%.
