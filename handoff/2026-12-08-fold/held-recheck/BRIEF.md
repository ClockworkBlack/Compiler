# The re-check of the 544 held lines (8 Dec): the brief for each child session

The owner, 8 Dec, asked for this re-check to run fanned out as child sessions. Resume 26 is the orchestrator, at depth 7, and each child runs at depth 8, the platform's limit. So a child **opens no session, scheduled task or reminder**. It uses subagents (the Agent tool) only.

## What is being re-checked

On 7 Dec, 544 staged lines in `chain-inbox/` were decided "kept staged", each with a reason (`chain-inbox/HELD.tsv`, date 2026-12-07). 395 of those reasons are "out of scope". Since then the chain has grown: the merge's steps 6–8 and the fold of the exam's 55 fixes. Your task is to read each line of your group again, against today's chain and its evidence. For each line, say whether the 7 Dec reason still holds.

`python3 handoff/2026-12-08-fold/held-recheck/groups.py <GROUP>` lists your group's lines. Each row gives the staged ID, its slice file and its 7 Dec reason. The groups are L12, L13, L14, L19 and REST. A line's group is the first link it names.

## How to decide

Read the documentation beside the data, and use its definitions, before you judge anything:
- `chain-inbox/FOLDING.md`, for the gates, the cells per kind, marks and edits.
- `chain-inbox/README.md`, section "Folding in: the protocol".
- `CLAUDE.md`, for the project's scope: this phone, its games (GTA V, Ocarina, NFL Street, Ship of Harkinian), their runners, drivers and translation layers.

For every staged ID in your group, read its row in its slice file and the cited source section. Then decide:

- **fold**, only when every gate holds and the line now matters to this project. This happens when a chain line or open item now rests on or asks about its fact, or when the 7 Dec reason was wrong. Write the cells under the link's column names, with marks where it contests a chain line (`python3 kit/f7.py chain find WORDS`, `show`, `uses`). Remember that 05-heat.md and link 10's and link 18's first pages are nearly full.
- **held**: a chain line now holds the same fact (`same_as`).
- **hold**: it stays staged. Give the reason in `reason`, starting either "7 Dec reason holds:" or "New reason:".

Do not widen the project's scope to make a line fit. "Out of scope" stays out unless a chain line, open item or STATE.md item now needs the fact. Expect most lines to stay held. Every fold costs room on a full page, so fold a line only where it changes what a reader of the chain would conclude or do.

## Output, all in `handoff/2026-12-08-fold/held-recheck/<GROUP>/`

1. `decisions.jsonl`: one line for every staged ID in your group, in the `chain fold` schema (`kit/f7kit/fold.py`'s docstring). Dry-run it with `python3 kit/f7.py chain fold <file>` and fix it until it shows 0 problems. **Never pass `--write`, and edit nothing in `chain/`, `research/` or `chain-inbox/`.** The orchestrator writes the folds later.
2. `notes.tsv`, with the columns staged, decision, why, and what you read.
3. **The verifier.** Copy your fold and held decisions, plus 20 holds picked at random, to `decisions-verify.jsonl`. Plant two errors in the copy, such as a changed figure in a fold's cell, a wrong mark target, a wrong `same_as`, or a hold's reason swapped for a wrong one. Keep the key in your scratchpad until the verifier has been scored.
   - Launch one subagent with model `opus` and effort `high`. Its brief: read every decision at its sources against FOLDING.md's gates, and write `verdicts.tsv` with the columns item, accept|amend|reject, fix, and source read. Tell it the copy contains errors, some planted on purpose, but not where they are.
   - Score the plants. Apply the verifier's real amends to `decisions.jsonl` after reading each one at its source. Dry-run again.
4. `SUMMARY.md`, of at most 12 lines:
   - counts of fold, held and hold;
   - how many 7 Dec reasons you overturned;
   - the plants found (0, 1 or 2);
   - the real amends;
   - the dry run's last line;
   - the budget figures, each labelled MEASURED or ESTIMATED.

## Budget and the rules

- The owner's limits: launch no agent at 95 % or more of either plan window, and stop work at 98 % of the 5-hour window. Read the plan before you launch the verifier: `python3 /root/.claude/skills/synced/*/token-budget-runner/scripts/token_counter.py limits --probe` (if the skill is not there, say so in SUMMARY.md and go on). If the reading is 95 % or more, do not launch. Write what you have, say so in SUMMARY.md, commit and stop.
- Git:
  - Run git with `TZ=UTC`.
  - Push only to `ccr-5756739d-dxf694`. Commit only your own group's folder, and never `.claude/`.
  - Before each push, `git fetch origin ccr-5756739d-dxf694 && git merge --no-edit origin/ccr-5756739d-dxf694`. Other children push to the same branch, and the daily chain-prep job pushes there too. On a conflict in a generated file, take theirs.
  - If a push fails on the network, retry it up to 4 times with backoff.
- The repository is public. Put no personal details, home paths, storage paths, serials or time zones in your files.
- Finish with one commit and push. Your last message names `SUMMARY.md`'s path and its counts.

## The children (opened 8 Dec 02:09–02:10 UTC by resume 26)

| Group | Lines | Session |
|---|---|---|
| L12 | 103 | session_01XRAVDSpoZ5rpPpaykHhU41 |
| L13 | 89 | session_01XRAVDT2MLQ4sak1npznaCe |
| L14 | 107 | session_01XRAVDQ42TeFZZY54oZLNmm |
| L19 | 118 | session_01XRAVDRKc6y9LUYe8jxwE3A |
| REST | 127 | session_01XRAVDR7xsgXpGy2aaVbfxF |
