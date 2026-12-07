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
