# HANDOFF Merge step 6: two full checks of the changed chain lines, wave 4 (the D lines) all checked and scored, 2026-12-07T18:20Z | ROOT handoff/2026-12-06-merge/tbr-step6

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

## In progress
Step 6: the checks are finished; no wave-4 correction is written yet (844 flagged lines). Nothing is running once this handover is sealed.

## Remaining steps
- Step 6: fixers and verifiers (step6/FIX-BRIEF.md, VERIFY-BRIEF.md) for flagged-W4a..W4g, in link order: the wrong and stale lines first, then the link 11-12 lines left unsure or "report only" for want of the Mesa tree in waves 4a-4c, then D14.412's mangled "MD5" (written as "D18.85"; step5/final-V45.jsonl has MD5) and a search for other words rewritten as IDs; D18.390's README line (67 in the chain, 71 by its checker) read at the pin. Then the lead writes them with STATE.md and STALE-FIXED.md, as in waves 1-3.
- Step 7: the Sonnet pass (the owner's scope question).
- Step 8: the merge plan's step 7.

## Next action
After the reset (13 Dec 11:00 UTC), opus/high, the orchestrator: restore the setup (resume prompt), clone the trees (`bash expert/tools/fetch_sources.sh --pinned`, in the background), take a plan reading (`handover.py preflight --probe`), then the wave-4 fixers in groups by link order (one Opus/high agent per 15-20 flagged lines, FIX-BRIEF.md), then verifiers (VERIFY-BRIEF.md), then the lead writes the corrections and commits per link group. About 45-55 fixers and 22-28 verifiers (ESTIMATED, at 0.13-0.14 point an agent, about 9-11 points). Banana Native's forge (git.eden-emu.dev) is refused by the proxy; wave-4 checkers read a third party's GitHub mirror, which no one could tie to the pinned commit: treat those reads as leads.

## Open questions
- The owner's: the Sonnet pass's scope (every line, or a sample of the D lines); whether to schedule the resume at the reset; when the cooler went on in run E (C5.24, D5.176, L5.51, O9.32); merge to the default branch; a history rewrite; sending the two GameNative reports; f7 heat log's 0.70 advice; research/objects/01 section 1.3.
- Resume 14 (session_01SzSEKuEcYFVKZ8Vps2jqtu) is idle and disconnected since 17:27 UTC; the safe-check skips a disconnected chat until 60 quiet minutes, so archive it after 18:28 UTC (auto-archive is on). Resume 12 is idle, not archived.
- Held lines needing a source not in this container: D3.22, D6.29, D17.38, L16.27, L18.47, L14.74, L14.75, O7.2, O10.29, O10.30, O13.31, O14.24, O14.25 (toybox ps); and from wave 4: Banana Native v0.3.54 docs and source, GameNative and proton-wine code, the SM-F966U kernel package, workflow logs and build refs.

## Budget
MEASURED: weekly 78 % (17:27 UTC 7 Dec) to 90 % (18:06 UTC, 31 of the last 36 checkers done); about 91 % at the end of the checks (ESTIMATED). About 0.13 point an agent (MEASURED over waves 4a-4g). Resets 13 Dec 11:00 UTC.
ESTIMATED: the wave-4 fixers and verifiers about 9-11 points; the Sonnet pass 10-27 points by scope; step 8 3 points or less.
Set in this container only (a fresh container needs them again): stop_at_plan_pct=95 and budget 72 %.

## Resume prompt
Use the token-budget-runner skill. Resume the task in handoff/2026-12-06-merge/tbr-step6 (in /home/user/Compiler). Saved choices die with each cloud container, so first restore them: `${CLAUDE_SKILL_DIR}/scripts/tbr.py setup --apply --scope project --mode go --auto-archive on --hook-choice project --budget 9% --unit usage_percent --calibrate on --verbosity normal`, then `${CLAUDE_SKILL_DIR}/scripts/evaluator.py calibration add --window seven_day --usd-per-point 18.1` and again with `--usd-per-point 27.2 --model claude-opus-5-5 --effort high`, `${CLAUDE_SKILL_DIR}/scripts/units.py calibrate --percent 3 --window week --effective-tokens 20414215`, `${CLAUDE_SKILL_DIR}/scripts/tbr.py --root handoff/2026-12-06-merge/tbr-step6 standards --set stop_at_plan_pct=95 --project` and `${CLAUDE_SKILL_DIR}/scripts/tbr.py --root handoff/2026-12-06-merge/tbr-step6 budget 72%`. Then run ${CLAUDE_SKILL_DIR}/scripts/tbr.py --root handoff/2026-12-06-merge/tbr-step6 status, read handoff/HANDOFF.md and the latest handover in handoff/handovers/, and continue from the Next action (step 6, the wave-4 fixes) on Opus at high effort. The whole W4 plant key is committed (step6/plants-W4.json).
