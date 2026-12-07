# HANDOFF Merge step 6: wave 4 checked; fixes J01-J28 written; J29-J47 fixed, not yet verified, 2026-12-07T22:00Z | ROOT handoff/2026-12-06-merge/tbr-step6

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

- Step 6, wave-4 fixes, second part (resume 17): the 119 held edits (73 in place, 39 new lines), J16's line for D11.2, the verifiers' marks, the outside changes (Z01, Y14), groups J27 and J28 (53 edits written). WAVE-4.md, "second part".
- Resume 18 (7 Dec, about 21:15-22:00 UTC): resume 17's regenerations, tests and anchor check (all clean; committed 50ecfd9); the 19 fixers for J29-J47: 486 proposed edits in fixout-J29 to fixout-J47, 336 edit, 4 none, 2 hold of 342 rows, every dry run clean. WAVE-4.md, "third part", lists what the verifiers and the write must watch (shared page room on link 14 page 1, link 18 page 3 and link 19 page 3; D19.114's two edits; edits resting on reads this container lacked; about 14 outside changes).

## In progress
Step 6: J29-J47's fixer edits wait for verifiers; nothing running once this handover is sealed.

## Remaining steps
- Step 6, the rest of wave 4's fixes: (e) groups J29-J47: about 10 Opus/high verifiers, two groups each (VERIFY-BRIEF.md; files fixout-J29..J47/edits.jsonl and newlines.tsv, plus each notes.tsv's outside column), then merge (tools/merge_verdicts.py, dry run), page room (chain plan), write (chain fold --write), the outside changes with STALE-FIXED rows, the new lines staged on their link's last page with their marks, then chain index/prep/inbox/plan --write, chain verify, the tests; (f) the 22 unreadable and 13 held lines (11 earlier, D18.361, D20.58) stay held unless a source is reachable.
- The kit faults, a test first for each: (1) kit/f7kit/fold.py resolve() rewrites any staged-ID-shaped word (MD5, a check named SL6) into a chain ID; it should rewrite only IDs the decision file stages; (2) fold.py cell_text() turns runs of spaces into one, so text with two spaces inside cannot be written as it is (J46, J32).
- Step 7: the Sonnet pass. The owner's decision of 6 Dec (context/decisions.md) is two full checks of every line, so its scope is every line; new batches with fresh plants (a key in the scratchpad), since the W1-W4 keys are committed, and a brief line that the checker must not open batch-W*, out-W*, flagged-*, plants-* or WAVE-* files.
- Step 8: the merge plan's step 7.

## Next action
The owner moves the work to a Claude Code session (their word, 7 Dec 21:20 UTC: "make handoff and we will use Claude Code and gather readings there"). There, Opus at high effort, the orchestrator: pull branch ccr-5756739d-dxf694, restore the setup (resume prompt), clone the trees (`bash expert/tools/fetch_sources.sh --pinned`, background), take a plan reading (in Claude Code `token_counter.py limits --probe` or the status line logger can read it; else the owner's Settings > Usage), then Remaining steps (e): the verifiers for J29-J47 in pairs as in Y01-Y14, merge, check page room, write. Gather readings around each wave to confirm the Max figures below. Then step 7.

## Open questions
- The owner's: the Sonnet pass's scope (every line, or a sample of the D lines); whether to schedule the resume at the reset; when the cooler went on in run E (C5.24, D5.176, L5.51, O9.32); merge to the default branch; a history rewrite; sending the two GameNative reports; f7 heat log's 0.70 advice; research/objects/01 section 1.3.
- Resume 14 and resume 15 are archived (7 Dec); resume 12 is idle, not archived.
- Held lines needing a source not in this container: D3.22, D6.29, D17.38, L16.27, L18.47, L14.74, L14.75, O7.2, O10.29, O10.30, O13.31, O14.24, O14.25 (toybox ps); and from wave 4: Banana Native v0.3.54 docs and source, GameNative and proton-wine code, the SM-F966U kernel package, workflow logs and build refs.

## Budget
MEASURED (the owner's readings, Settings > Usage, Max plan): before the 19 fixers 5-hour 1 %, weekly 0 % (7 Dec 21:15 UTC); after them 5-hour 38 %, weekly 7 % (about 21:55 UTC). The fixers' tokens: 3,262,463 (completion notices, 141,964-205,954 each). The 5-hour window resets 8 Dec 02:10 UTC, the week Sat 12 Dec 22:00 UTC.
ESTIMATED from that one wave: about 88,000 tokens a 5-hour point (85,900-90,600) and 466,000 a weekly point (408,000-544,000), so about 1.95 five-hour points and 0.37 weekly points an Opus/high agent with the lead's share. These are counts from agent completion notices, not the weighted tokens of Claude Code's logs: the earlier calibration (3 % weekly = 20.4M effective tokens, on the plan before Pro) is a different unit, so check both against Claude Code's own `token_counter.py` before trusting either. Left: about 10 verifiers (about 20 five-hour and 4 weekly points), the lead's write, then step 7 (the Sonnet pass, 20-27 points on the earlier plan) and step 8.
The owner's stop rule: launch no agent at 95 % or more of either window, stop by 97 %. Set in this container only: stop_at_plan_pct=97, budget 72 %.

## Resume prompt
Use the token-budget-runner skill. In the Compiler repository, check out and pull branch ccr-5756739d-dxf694 (push only there; never git add .claude/; no personal details or time zones in repository files: run git with TZ=UTC). Resume the task in handoff/2026-12-06-merge/tbr-step6, Opus at high effort, as the orchestrator with subagents, not sessions. Restore the setup: `${CLAUDE_SKILL_DIR}/scripts/tbr.py setup --apply --scope project --mode go --auto-archive on --hook-choice project --budget 9% --unit usage_percent --calibrate on --verbosity normal`, `${CLAUDE_SKILL_DIR}/scripts/units.py calibrate --percent 37 --window 5h --effective-tokens 3262463`, `${CLAUDE_SKILL_DIR}/scripts/units.py calibrate --percent 7 --window week --effective-tokens 3262463`, `${CLAUDE_SKILL_DIR}/scripts/tbr.py --root handoff/2026-12-06-merge/tbr-step6 standards --set stop_at_plan_pct=97 --project` and `${CLAUDE_SKILL_DIR}/scripts/tbr.py --root handoff/2026-12-06-merge/tbr-step6 budget 72%`. Clone the trees with `bash expert/tools/fetch_sources.sh --pinned` in the background, take a plan reading, then run `${CLAUDE_SKILL_DIR}/scripts/tbr.py --root handoff/2026-12-06-merge/tbr-step6 status`, read handoff/HANDOFF.md, the latest handover in handoff/handovers/ and step6/WAVE-4.md ("third part"), and continue from the Next action: the verifiers for J29-J47. Launch no agent at 95 % or more of either window; stop by 97 %. Label every figure MEASURED or ESTIMATED. Do not redo finished work.
