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
none

## Remaining steps
- Step 6: wave 4 on, the D lines (about 3,592), BRIEF.md first amended to check numbers inside names.
- Step 7: the Sonnet pass (the owner's scope question).
- Step 8: the merge plan's step 7.

## Next action
After the reset (13 Dec 11:00 UTC), Step 6: first amend step6/BRIEF.md to ask for every number inside a name (Android, One UI, Adreno, Mesa, DXVK versions) to be checked like any figure, then `python3 handoff/2026-12-06-merge/step6/tools/build_batches.py W4 D 35 <scratchpad>/plants-W4.json` (by link; the key stays in the scratchpad until scored) and launch Opus/high checkers a batch at a time within the week's budget. Leads for that pass: step6/leads-for-next-pass.tsv.

## Open questions
- The owner's: when the cooler went on in run E (C5.24, D5.176, L5.51, O9.32); the Sonnet pass's scope (every line or a sample of the D lines); step 5's `tbr.py complete` in tbr-step5; merge to the default branch; a history rewrite; sending the two GameNative reports; f7 heat log's 0.70 advice; research/objects/01 section 1.3.
- Resumes 12 and 13 are not archived (12's record says unpushed_work; 13 was running at 15:50 UTC): the owner may archive both.
- Held lines needing a source not in this container: D3.22, D6.29, D17.38, L16.27, L18.47, L14.74, L14.75, O7.2, O10.29, O10.30, O13.31, O14.24, O14.25 (toybox ps).

## Budget
MEASURED: weekly 68 % (about 14:45 UTC 7 Dec) to 77 % (about 16:00 UTC 7 Dec) for steps 1-4; wave 3's check 75 % to 77 %; its fixes 77 % to 78 % (16:32 UTC 7 Dec), MEASURED; the owner's "continue" allowed past 77 %, never past 80 %. ESTIMATED: the D lines about 9 points a 1,000 lines with fixes. Resets 13 Dec 11:00 UTC.

## Resume prompt
Use the token-budget-runner skill. Resume the task in handoff/2026-12-06-merge/tbr-step6 (in /home/user/Compiler): run ${CLAUDE_SKILL_DIR}/scripts/tbr.py --root handoff/2026-12-06-merge/tbr-step6 status, read handoff/HANDOFF.md and the latest handover in handoff/handovers/, then continue from the Next action (Step 6, the D lines) on Opus at high effort, after the weekly reset of 13 Dec 11:00 UTC.
