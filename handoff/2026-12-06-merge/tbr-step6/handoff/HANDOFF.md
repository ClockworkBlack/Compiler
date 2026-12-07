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
Step 6: started, not finished. Wave 4 checks: W4-01..68 checked and scored (2,227 real lines, 554 flagged); W4-69..104 (36 batches, links 14-20) not started; no wave-4 correction written. Nothing running once this handover is sealed.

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
