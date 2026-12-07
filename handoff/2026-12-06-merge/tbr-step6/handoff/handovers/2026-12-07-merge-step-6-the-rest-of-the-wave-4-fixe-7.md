# Handover: Merge step 6, the rest of the wave-4 fixes (resume 18)
Written 2026-12-07 16:06 for the session named: compiler · resume 7 · Merge step 6, the rest of the wave-4 fixe… · Opus 5.5/high
Run the next session as Opus 5.5 / high.

## Why a fresh session
No measured session found here, so nothing to compare (ESTIMATED figures need a measured context).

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

--- 2026-12-07T18:10:52+00:00 ---
Resume 16: waves 4e-4g (W4-69..104) launched together at 86 % weekly (gate 86 + 36 x 0.14 <= 93), all checked and scored; weekly 90 % MEASURED at 18:06 UTC; fixers wait for the reset

--- 2026-12-07T18:42:52+00:00 ---
7 Dec 18:45 UTC, the owner, on everything but the Sonnet pass at 90 % weekly: "Go til 97%". So: stop by 97 % weekly, launch no agent at 95 % or more; wave-4 fixes first (wrong, stale, unsure), then the partly lines in link order.

--- 2026-12-07T15:31:25-05:00 ---
Resume 17, 7 Dec about 20:35 UTC. The owner's plan reading (MEASURED, Settings > Usage, typed by the owner): the account is now a Pro plan; current 5-hour session 15 % (resets 00:20 UTC), weekly 3 % (resets Sat 12 Dec 22:00 UTC). Every earlier figure in this task (78-93 % weekly, 0.13 point an Opus agent, $18.1 and $27.2 a point, 3 % = 20.4M tokens) was read on the earlier plan and does not carry over: a Pro point holds far fewer tokens. This container cannot read plan usage (the probe reports no plan limits) and writes no token logs for this session, so the owner's readings are the only MEASURED figures. Lead (Make It Go): the owner's stop rule applies to both windows: launch no agent at 95 % or more of either, stop by 97 %. Order: the lead-only parts of step 6's remaining fixes first ((a) the 119 held edits, (b) J16's new line, (d) the verifiers' marks), then one small measured wave of agents ((c)'s verifier plus the first J27-J47 pairs) between two owner readings to size a Pro agent, then the rest as the readings allow.

--- 2026-12-07T15:41:11-05:00 ---
Resume 17, about 20:58 UTC. The owner's reading (MEASURED): 5-hour window 30 %, weekly 5 %, after the lead's own work since 20:35 (15 % and 3 % then): the lead alone cost about 15 points of the window and 2 weekly points on Pro. Parts (a), (b) and (d) are written and pushed (7dc8d25). Lead (Make It Go): launch one measured wave of 3 Opus/high agents now (gate: window 30 % < 95 %, weekly 5 % < 95 %): verifier Z01 for (c), the outside changes, and fixers J27 and J28 (36 partly lines, link 12). The owner's next reading after they finish sizes a Pro agent; the rest of J29-J47 is planned from it.

--- 2026-12-07T15:53:48-05:00 ---
Resume 17, about 21:15 UTC. The owner's reading (MEASURED): 5-hour window 66 %, weekly 11 %, after the measured wave (Z01 181,269 tokens, J27 214,812, J28 189,443, MEASURED, plus the lead's turns): about 36 window points and 6 weekly points, so roughly 10-12 window points and 2 weekly points an Opus/high agent with the lead's share (ESTIMATED from one wave). Results: J27 18 edits, J28 18 edits, no hold; Z01 7 accept, 7 amend, 1 reject (D10.138). Lead (Make It Go): the 5-hour window binds. This window: one verifier, Y14, for J27 and J28's edits and their 3 outside changes (gate 66 + 12 <= 95), the lead writes Z01's verified outside changes, then J27-J28 after Y14; then the handover is sealed for a fresh session after the window resets (00:20 UTC). J29-J47 (19 fixers, about 10 verifiers: ESTIMATED 300 window points over several windows and about 60 weekly points, ending near 71 % weekly) run about 6 agents a window.

## State (from `tbr.py status`: plan against ledger, checkpoint, next step)
```
Task: Merge step 6: two full checks of the changed chain lines
Folder: /home/claude/compiler/handoff/2026-12-06-merge/tbr-step6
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
  ... (8361 more characters in the file: read it)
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
Checkpoint: 19 recorded files verify.
Handoff: sealed 2026-12-07T19:13:11+00:00 and current. Read handoff/HANDOFF.md, then continue from its Next action.
```

## Earlier HANDOFF.md
# HANDOFF Merge step 6: wave 4 checked; its fixes, first part, written (440 edits), 2026-12-07T19:15Z | ROOT handoff/2026-12-06-merge/tbr-step6

## Original request
handoff/context/request.md (verbatim); the whole merge's request and the owner's decisions are in handoff/2026-12-06-merge/context/ in the repository.

## Decisions and constraints
handoff/context/decisions.md (verbatim). In short:
- Mode Make It Go, no cards; the lead and the first-check agents on Opus at high effort; subagents, not sessions; the owner's word of 7 Dec 17:25 UTC ("You have 95% capacity now. Continue"): launch no wave at 93 % weekly or more, never pass 95 %; every figure labelled MEASURED or ESTIMATED.
- Standing: zero errors; push only to ccr-5756739d-dxf694; no pull request; no history rewrite; the repository is public (no personal details, time zones, organisation IDs or model names in repository files); never git add .claude/; never renumber or reuse a chain ID; agents read and propose, the lead verifies and writes; never copy a row from a batch file into the chain (planted rows are wrong on purpose).
- The W4 plant key stayed out of the repository until every batch was scored (a checker could read it); since 7 Dec 18:15 UTC it is all committed (step6/plants-W4.json). Any later wave with plants does the same: key in the scratchpad until scored.

## Done
- Steps 0-5: waves 1-3 checked and corrected (step6/WAVE-1.md to WAVE-3.md).
- Step 6, wave 4 checks, all 104 batches (resume 15, 17:27-17:55 UTC: W4-01..68; resume 16, 18:00-18:15 UTC: W4-69..104): 3,406 real lines checked, 844 flagged (flagged-W4a.tsv to flagged-W4g.tsv), 201 of 208 plants caught (MEASURED). Record: step6/WAVE-4.md. The whole key is committed as step6/plants-W4.json. STATE.md's last-updated line says so.
- The upstream trees at the pins (Mesa, FEX, DXVK, Dolphin) are cloned in each new container with `bash expert/tools/fetch_sources.sh --pinned` (about 5 minutes, 915 MB, writes only ~/.cache/expert-src).

- Step 6, wave-4 fixes, first part (resume 16, 18:43-19:15 UTC, after the owner's "Go til 97%"): groups J01-J26 (444 of the 844 flagged lines: all 84 wrong/stale/unsure, then the partly lines to D12.446) fixed by 26 Opus fixers and read again by 13 verifiers; 440 edits written to the chain (step6/W4-final-edits-written.jsonl), chain check, verify and the 376 tests pass. Record: WAVE-4.md, "The fixes, first part".

## In progress
Step 6: wave 4's fixes, first part written; nothing running once this handover is sealed.

## Remaining steps
- Step 6, the rest of wave 4's fixes (WAVE-4.md, "The fixes, first part", Held): (a) the 119 verified edits for full pages (step6/W4-final-edits-held-pages.jsonl: link 11 page 1, link 12 pages 2-4): few-word ones in place, longer ones staged as new lines on link 12's last page (FOLDING.md), each "Refines" its old line; (b) J16's new line for D11.2; (c) the 10 outside changes in fixout-J*/notes.tsv, read by a verifier first, with STALE-FIXED rows; (d) the marks the verifiers listed (D11.106, D11.108, D11.109, D7.4, D5.304, D5.476's Source); (e) groups J27-J47 (294 partly lines, links 12-20): fixers, verifiers, write; (f) the 22 unreadable and 11 held lines stay held unless a source is reachable.
- The kit fault: kit/f7kit/fold.py resolve() rewrites any staged-ID-shaped word (MD5, a check named SL6) into a chain ID; it should rewrite only IDs the decision file stages. A test first.
- Step 7: the Sonnet pass. The owner's decision of 6 Dec (context/decisions.md) is two full checks of every line, so its scope is every line; new batches with fresh plants (a key in the scratchpad), since the W1-W4 keys are committed, and a brief line that the checker must not open batch-W*, out-W*, flagged-*, plants-* or WAVE-* files.
- Step 8: the merge plan's step 7.

## Next action
After the reset (13 Dec 11:00 UTC), opus/high, the orchestrator: restore the setup (resume prompt), clone the trees (`bash expert/tools/fetch_sources.sh --pinned`, background), a plan reading, then Remaining steps (a)-(e) of step 6 in order; fixers and verifiers in pairs as in J01-J26 (the prompts are in WAVE-4.md's method; merge with tools/merge_verdicts.py, dry-run, then write with `--write`; check page room first with `chain plan`, as the dry run passes edits that `--write` refuses for room, and two edits of one cell pass a dry run but fail the write). Then step 7.

## Open questions
- The owner's: the Sonnet pass's scope (every line, or a sample of the D lines); whether to schedule the resume at the reset; when the cooler went on in run E (C5.24, D5.176, L5.51, O9.32); merge to the default branch; a history rewrite; sending the two GameNative reports; f7 heat log's 0.70 advice; research/objects/01 section 1.3.
- Resume 14 and resume 15 are archived (7 Dec); resume 12 is idle, not archived.
- Held lines needing a source not in this container: D3.22, D6.29, D17.38, L16.27, L18.47, L14.74, L14.75, O7.2, O10.29, O10.30, O13.31, O14.24, O14.25 (toybox ps); and from wave 4: Banana Native v0.3.54 docs and source, GameNative and proton-wine code, the SM-F966U kernel package, workflow logs and build refs.

## Budget
MEASURED: weekly 78 % (17:27 UTC 7 Dec) to 93 % (18:57 UTC); the owner moved the stop line to 97 % at 18:45 UTC. About 0.13 point an Opus agent (MEASURED, waves 4a-4g and the fixes). Resets 13 Dec 11:00 UTC.
ESTIMATED: the rest of wave 4's fixes about 3-4 points (21 fixers, 11 verifiers and the lead); the Sonnet pass of every line 20-27 points; step 8 3 points or less.
Set in this container only: stop_at_plan_pct=97 (the owner, 7 Dec) and budget 72 %; a fresh container sets them again (resume prompt).

## Resume prompt
Use the token-budget-runner skill. Resume the task in handoff/2026-12-06-merge/tbr-step6 (in /home/user/Compiler). Saved choices die with each cloud container, so first restore them: `${CLAUDE_SKILL_DIR}/scripts/tbr.py setup --apply --scope project --mode go --auto-archive on --hook-choice project --budget 9% --unit usage_percent --calibrate on --verbosity normal`, then `${CLAUDE_SKILL_DIR}/scripts/evaluator.py calibration add --window seven_day --usd-per-point 18.1` and again with `--usd-per-point 27.2 --model claude-opus-5-5 --effort high`, `${CLAUDE_SKILL_DIR}/scripts/units.py calibrate --percent 3 --window week --effective-tokens 20414215`, `${CLAUDE_SKILL_DIR}/scripts/tbr.py --root handoff/2026-12-06-merge/tbr-step6 standards --set stop_at_plan_pct=97 --project` and `${CLAUDE_SKILL_DIR}/scripts/tbr.py --root handoff/2026-12-06-merge/tbr-step6 budget 72%`. Then run ${CLAUDE_SKILL_DIR}/scripts/tbr.py --root handoff/2026-12-06-merge/tbr-step6 status, read handoff/HANDOFF.md and the latest handover in handoff/handovers/, and continue from the Next action (step 6, the rest of the wave-4 fixes) on Opus at high effort. The whole W4 plant key is committed (step6/plants-W4.json).

## Notes from the previous session (done, in progress, next action, open questions, things to avoid)
# Notes from resume 17 (step 6, the rest of the wave-4 fixes)

Done and pushed (branch ccr-5756739d-dxf694, last commit d578442):
- (a) 119 held edits: 73 in place, 39 new lines for full pages (WAVE-4.md "second part").
- (b) J16's line for D11.2; (d) the verifiers' marks.
- (c) the outside changes: Z01's (14 of 15 written; D10.138 rejected) and Y14's three (fex/08 line 84, fex/09 lines 88 and 205), with STALE-FIXED rows and CHANGELOG rows.
- Groups J27 and J28: 53 verified edits written (W4-J27-J28-verified.jsonl); chain check holds.

NOT yet run after the J27/J28 write (the auto-mode check denied the call at the 97 % stop): `chain index --write`, `chain prep`, `chain inbox --write`, `chain plan --write`, `chain verify`, the kit tests (cd kit/tests && F7_LOG_DIR=/tmp/f7-logs python3 -m unittest), the anchor checker on expert/fex/08 and 09. Run them first, commit what they regenerate. Also update research/STATE.md's "Last updated" line (groups J27 and J28 done; rest J29-J47 to come).

Left: groups J29-J47 (294 partly lines in all, J27 and J28 done) as fixer/verifier pairs; the kit fault in kit/f7kit/fold.py resolve() (test first); step 7 (Sonnet pass of every line, fresh plants, key in the scratchpad) and step 8.

Plan (Pro): the 5-hour window binds. MEASURED by the owner's readings: one wave of 3 agents took the window 30 % to 66 % and the week 5 % to 11 %. Y14 (one verifier, 243k tokens) and the lead's work took the window to 97 % and the week to 16 %. ESTIMATED: about 10-12 window points and 2 weekly points an Opus/high agent. About 6 agents a window; J29-J47 needs about 19 fixers and 10 verifiers, so 3-4 windows. Ask the owner for a reading before each launch; none at 95 %.

Habits that held: the orchestrator must be Opus (the owner switched the model to Sonnet twice; ask for Opus again); merge verdicts with tools/merge_verdicts.py (dry run first); check page room (pages stop at 61,440 bytes) and duplicate (id, column) pairs before `chain fold --write`; check new text for staged-ID-shaped words (WOW64 is not one); never git add .claude/; no personal details in repository files.
