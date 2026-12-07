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
- Resume 14 (session_01SzSEKuEcYFVKZ8Vps2jqtu) is idle and disconnected since 17:27 UTC; the safe-check skips a disconnected chat until 60 quiet minutes, so archive it after 18:28 UTC (auto-archive is on). Resume 12 is idle, not archived.
- Held lines needing a source not in this container: D3.22, D6.29, D17.38, L16.27, L18.47, L14.74, L14.75, O7.2, O10.29, O10.30, O13.31, O14.24, O14.25 (toybox ps); and from wave 4: Banana Native v0.3.54 docs and source, GameNative and proton-wine code, the SM-F966U kernel package, workflow logs and build refs.

## Budget
MEASURED: weekly 78 % (17:27 UTC 7 Dec) to 93 % (18:57 UTC); the owner moved the stop line to 97 % at 18:45 UTC. About 0.13 point an Opus agent (MEASURED, waves 4a-4g and the fixes). Resets 13 Dec 11:00 UTC.
ESTIMATED: the rest of wave 4's fixes about 3-4 points (21 fixers, 11 verifiers and the lead); the Sonnet pass of every line 20-27 points; step 8 3 points or less.
Set in this container only: stop_at_plan_pct=97 (the owner, 7 Dec) and budget 72 %; a fresh container sets them again (resume prompt).

## Resume prompt
Use the token-budget-runner skill. Resume the task in handoff/2026-12-06-merge/tbr-step6 (in /home/user/Compiler). Saved choices die with each cloud container, so first restore them: `${CLAUDE_SKILL_DIR}/scripts/tbr.py setup --apply --scope project --mode go --auto-archive on --hook-choice project --budget 9% --unit usage_percent --calibrate on --verbosity normal`, then `${CLAUDE_SKILL_DIR}/scripts/evaluator.py calibration add --window seven_day --usd-per-point 18.1` and again with `--usd-per-point 27.2 --model claude-opus-5-5 --effort high`, `${CLAUDE_SKILL_DIR}/scripts/units.py calibrate --percent 3 --window week --effective-tokens 20414215`, `${CLAUDE_SKILL_DIR}/scripts/tbr.py --root handoff/2026-12-06-merge/tbr-step6 standards --set stop_at_plan_pct=97 --project` and `${CLAUDE_SKILL_DIR}/scripts/tbr.py --root handoff/2026-12-06-merge/tbr-step6 budget 72%`. Then run ${CLAUDE_SKILL_DIR}/scripts/tbr.py --root handoff/2026-12-06-merge/tbr-step6 status, read handoff/HANDOFF.md and the latest handover in handoff/handovers/, and continue from the Next action (step 6, the rest of the wave-4 fixes) on Opus at high effort. The whole W4 plant key is committed (step6/plants-W4.json).
