# Handover: Merge step 6: two full checks of the changed chain lines
Written 2026-12-07 17:55 for the session named: Compiler · resume 5 · Merge step 6: two full checks of the changed… · opus/high
Run the next session as opus / high.

## Why a fresh session
MEASURED context 37.4% of your window (373,982 tokens) per request now; about 18 requests ahead (ESTIMATED). Continuing here ~1,525,578 weighted tokens, a fresh session ~1,185,068, the work resumes after the plan reset, so the cache is cold either way: saves about 340,510 tokens (22%). Window size 1,000,000 tokens (your setting). Threshold: suggest at 30% of the window filled, or a saving of 15% and 50,000 tokens; a different session opens by itself when a fresh session saves 15% and 50,000 tokens (change: `handover.py threshold`). A fresh session is priced at a start of 73,133 tokens (MEASURED: this session's own first request) plus 5,856 to read the handover (MEASURED size of the handover on disk). These are the skill's figures: do not recompute them by hand; if one looks wrong, fix the input (`prefs.py set handover.start_tokens N`).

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

--- 2026-12-07T17:29:29+00:00 ---
Lead, resume 15, 17:30 UTC: setup restored (go, stop_at_plan_pct=95, budget 72%, depth 4 of 8). Probe: weekly 78% (MEASURED), PLAN_TIGHT. Step 6 runs: 104 W4 batches of the D lines (34-35 each, 208 plants, key in the scratchpad until scored), one Opus/high checker a batch. Wave 4a = W4-01..17 (links 1-5) launched after the gate (78 + 2.4 <= 93, ESTIMATED). A probe before each wave; none launched at 93% or more. The container started on a detached HEAD; the branch was reattached and resume 14's link commit merged (37d30a3).

--- 2026-12-07T17:41:58+00:00 ---
Lead, resume 15, about 17:45 UTC: the skill's URGENT fresh-session alert (15% saving, 65k tokens, at 263k context) is deferred to the next step boundary: 24 checkers of waves 4b and 4c run as subagents in this container, and a session opened elsewhere could not receive their results. At the boundary (4b and 4c scored and committed) the lead writes the handover and opens resume 16 (opus/high), as the alert asks. Wave 4a scored: 34 of 34 plants caught; 557 real lines, 117 flagged (flagged-W4a.tsv).

--- 2026-12-07T17:44:59+00:00 ---
Lead, resume 15, 17:45 UTC: weekly 84% (MEASURED). The source trees at the pins (Mesa, FEX, DXVK, Dolphin; 916 MB) were cloned into ~/.cache/expert-src with expert/tools/fetch_sources.sh, after waves 4a-4c found them missing (many link 11-12 lines checked from reports only or unsure). Wave 4d (W4-52..68, links 12-14, the Mesa and DXVK lines) launched here so it can read them; gate 84 + 2.4 <= 93. FRESH_NOW (19% saving, about 224k tokens) is deferred to the boundary after 4d: the saving is small beside a wave's 2.4 points, and a fresh container would need the trees cloned again. Checkers' tmp/ folders are ignored from wave 4 on (fetched upstream files stay out of the repository).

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
  ... (5207 more characters in the file: read it)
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
Checkpoint: 2 of 30 recorded files DO NOT VERIFY. Resolve these before any new work:
  CHANGED  /home/user/Compiler/handoff/2026-12-06-merge/step6/BRIEF.md  -> recorded by step 0: redo step 0, then log it again
  CHANGED  handoff/HANDOFF.md  -> a record changed outside tbr.py; check it against the ledger before going on
Handoff: sealed 2026-12-07T17:26:38+00:00, but a step was logged or HANDOFF.md was edited after it. Where they differ, trust the plan and ledger above.
```

## Earlier HANDOFF.md
# HANDOFF Merge step 6: two full checks of the changed chain lines, wave 4 (the D lines) 4a-4d checked and scored, 2026-12-07T17:58Z | ROOT handoff/2026-12-06-merge/tbr-step6

## Original request
handoff/context/request.md (verbatim); the whole merge's request and the owner's decisions are in handoff/2026-12-06-merge/context/ in the repository.

## Decisions and constraints
handoff/context/decisions.md (verbatim). In short:
- Mode Make It Go, no cards; the lead and the first-check agents on Opus at high effort; subagents, not sessions; the owner's word of 7 Dec 17:25 UTC ("You have 95% capacity now. Continue"): launch no wave at 93 % weekly or more, never pass 95 %; every figure labelled MEASURED or ESTIMATED.
- Standing: zero errors; push only to ccr-5756739d-dxf694; no pull request; no history rewrite; the repository is public (no personal details, time zones, organisation IDs or model names in repository files); never git add .claude/; never renumber or reuse a chain ID; agents read and propose, the lead verifies and writes; never copy a row from a batch file into the chain (planted rows are wrong on purpose).
- The W4 plant key for a batch stays out of the repository until that batch is scored (a checker could read it): W4-01..68's is committed (step6/plants-W4-01-68.json); W4-69..104's is in the message that opens resume 16, not in any file.

## Done
- Steps 0-5: waves 1-3 checked and corrected (step6/WAVE-1.md to WAVE-3.md).
- Step 6, wave 4 (resume 15, 17:27-17:55 UTC): 104 batches of the D lines built (step6/batch-W4-01..104.tsv, 3,614 lines, 208 plants). Waves 4a-4d checked (W4-01..68, 68 Opus/high checkers): see step6/WAVE-4.md. 4a: 34/34 plants, 117 flagged (flagged-W4a.tsv); 4b: 34/34, 103 flagged (flagged-W4b.tsv); 4c: 33/34, 210 flagged (flagged-W4c.tsv); 4d: 32/34, 124 flagged (flagged-W4d.tsv). 2,227 real lines checked, 554 flagged, none corrected yet.
- The upstream trees at the pins (Mesa, FEX, DXVK, Dolphin) were cloned into ~/.cache/expert-src with expert/tools/fetch_sources.sh (916 MB); BRIEF.md now says to read code claims there. A new container starts without them.
- step6/.gitignore keeps the checkers' tmp/ folders out of the repository from wave 4 on.

## In progress
Nothing running once this handover is sealed.

## Remaining steps
- Step 6: the check of W4-69..104 (36 batches: links 14 (rest) to 20), then fixers and verifiers (FIX-BRIEF.md, VERIFY-BRIEF.md) for flagged-W4a..W4x, first the link 11-12 lines left unsure or "report only" for want of the Mesa tree.
- Step 7: the Sonnet pass (the owner's scope question).
- Step 8: the merge plan's step 7.

## Next action
Resume 16, opus/high, the orchestrator. (1) Restore the setup (resume prompt). (2) Run `bash expert/tools/fetch_sources.sh --pinned` in the background (about 5 minutes, writes only ~/.cache/expert-src) before any checker of links 12-17 or 19 starts. (3) Write the W4-69..104 key from the resume prompt to <scratchpad>/plants-W4-rest.json; for scoring, copy step6/score.py to the scratchpad and run it there with that key saved as plants-W4.json (score.py reads plants-<wave>.json from its own folder). (4) A plan probe (`handover.py preflight --probe`), then the checks in waves of up to 17 (W4-69..85, W4-86..102, W4-103..104), one Opus/high agent a batch, prompt: "Read /home/user/Compiler/handoff/2026-12-06-merge/step6/BRIEF.md and follow it exactly. Your batch: W4-NN (<path>); your output folder: <path>/out-W4-NN/. The upstream trees at the pins are in ~/.cache/expert-src (mesa, dxvk, fex, dolphin): read code claims there. Before computing from data or configuration, read the documentation beside it and use its definitions. Reply in 5 lines at most." Launch none at 93 % or more (a wave of 17 costs about 2.4 points, MEASURED 0.13-0.14 an agent). (5) Score each wave, write flagged-W4e.tsv etc. and its section of WAVE-4.md, commit and push; the scored part of the key (W4-01..68) is committed as step6/plants-W4-01-68.json; once all 104 are scored, merge it with the rest into step6/plants-W4.json and commit that. (6) Fixers and verifiers as the budget allows; the rest after the reset on 13 Dec 11:00 UTC. STATE.md's last-updated line when a wave is committed (it is at 30.6 KB of 32 KB).

## Open questions
- The owner's: the Sonnet pass's scope (every line, or a sample of the D lines); whether to schedule the resume at the reset; when the cooler went on in run E (C5.24, D5.176, L5.51, O9.32); merge to the default branch; a history rewrite; sending the two GameNative reports; f7 heat log's 0.70 advice; research/objects/01 section 1.3.
- Resume 14 (session_01SzSEKuEcYFVKZ8Vps2jqtu) is idle and disconnected since 17:27 UTC; the safe-check skips a disconnected chat until 60 quiet minutes, so archive it after 18:28 UTC (auto-archive is on). Resume 12 is idle, not archived.
- Held lines needing a source not in this container: D3.22, D6.29, D17.38, L16.27, L18.47, L14.74, L14.75, O7.2, O10.29, O10.30, O13.31, O14.24, O14.25 (toybox ps); and from wave 4: Banana Native v0.3.54 docs and source, GameNative and proton-wine code, the SM-F966U kernel package, workflow logs and build refs.

## Budget
MEASURED: weekly 78 % (17:27 UTC 7 Dec) to 86 % (17:53 UTC) for waves 4a-4d (68 checkers, 157k-297k tokens each) and the lead: about 0.12 point an agent. Resets 13 Dec 11:00 UTC.
ESTIMATED: the 36 remaining check batches about 5 points (to about 91 %); the fixers and verifiers for the wave-4 flags (about 600 lines so far: 40-50 fixers, 20-25 verifiers) about 9 points, so most wait for the reset. The Sonnet pass and step 8 after the reset (PLAN.md rows 7-8).
Set in this container only (a fresh container needs them again): stop_at_plan_pct=95 and budget 72 %.

## Resume prompt
Use the token-budget-runner skill. Resume the task in handoff/2026-12-06-merge/tbr-step6 (in /home/user/Compiler). Saved choices die with each cloud container, so first restore them: `${CLAUDE_SKILL_DIR}/scripts/tbr.py setup --apply --scope project --mode go --auto-archive on --hook-choice project --budget 9% --unit usage_percent --calibrate on --verbosity normal`, then `${CLAUDE_SKILL_DIR}/scripts/evaluator.py calibration add --window seven_day --usd-per-point 18.1` and again with `--usd-per-point 27.2 --model claude-opus-5-5 --effort high`, `${CLAUDE_SKILL_DIR}/scripts/units.py calibrate --percent 3 --window week --effective-tokens 20414215`, `${CLAUDE_SKILL_DIR}/scripts/tbr.py --root handoff/2026-12-06-merge/tbr-step6 standards --set stop_at_plan_pct=95 --project` and `${CLAUDE_SKILL_DIR}/scripts/tbr.py --root handoff/2026-12-06-merge/tbr-step6 budget 72%`. Then run ${CLAUDE_SKILL_DIR}/scripts/tbr.py --root handoff/2026-12-06-merge/tbr-step6 status, read handoff/HANDOFF.md and the latest handover in handoff/handovers/, and continue from the Next action (step 6, wave 4 from W4-69) on Opus at high effort. The W4-69..104 plant key is given in the message that opens the session.

## Notes from the previous session (done, in progress, next action, open questions, things to avoid)
DONE (7 Dec, resume 15, 17:27-17:58 UTC; depth 4 of 8, MEASURED). Step 6, wave 4: 104 batches of the D lines built (W4-01..104, 208 plants). Waves 4a-4d checked and scored (W4-01..68, 68 Opus/high checkers): 130 of 136 plants caught (two more are string-match false misses), 2,227 real lines, 554 flagged in flagged-W4a..W4d.tsv, none corrected yet (WAVE-4.md). The upstream trees at the pins were cloned into ~/.cache/expert-src (gone with this container). Checkers' tmp/ folders are git-ignored. STATE.md's last-updated line names wave 4.
IN PROGRESS: nothing running.
NEXT ACTION: restore the setup; clone the trees again (bash expert/tools/fetch_sources.sh --pinned, background, about 5 minutes); write the W4-69..104 key from the opening message to the scratchpad; a plan probe; check W4-69..104 in waves of up to 17 (launch none at 93% or more), score each with a scratchpad copy of score.py, write WAVE-4.md's sections and flagged-W4e.tsv onward, commit and push; then fixers and verifiers as the budget allows (first the link 11-12 lines left unsure or report-only without the Mesa tree, and D13.148's label); the rest after the reset of 13 Dec 11:00 UTC.
OPEN QUESTIONS (the owner's; never act on them): the Sonnet pass scope; whether to schedule the resume at the reset; when the cooler went on in run E; merge to the default branch; a history rewrite; sending the two GameNative reports. Resume 14 is idle and disconnected since 17:27 UTC: archive after 18:28 UTC when the safe-check says SAFE (auto-archive on). Resume 12 is idle, not archived.
THINGS TO AVOID: git add .claude/; committing the W4-69..104 key before those batches are scored; personal details or organisation IDs in repository files; copying a row from a batch file into the chain; passing 95%; score.py's string match counts a caught plant as missed when the checker quotes the figure without its comma: read the rows.
