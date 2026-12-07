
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
