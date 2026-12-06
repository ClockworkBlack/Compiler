# HANDOFF the merge of 6 Dec: fold all remaining data into the chain, 2026-12-06T20:10Z

Branch `ccr-5756739d-dxf694`. Checkpoint written after step 3, so that a stop at the usage limit loses nothing. Rewrite this file and the manifest at each later checkpoint.

## Original request

[context/request.md](context/request.md), verbatim.

## Decisions and constraints

- The owner's, verbatim: [context/decisions.md](context/decisions.md). In short: zero errors; Opus folds at its default effort, and each folded link gets two independent full checks, Opus then Sonnet; stop at 99 % usage and update the handoff; log runs in the repository, delete nothing.
- Standing rules (CLAUDE.md and the session's):
  - Push only to this branch, and open no pull request.
  - Make no edits under `banana/` without asking, as a push there starts a build.
  - Never rewrite history.
  - The repository is public: no personal details, time zones included.
  - Change STATE.md, its topic pages and STALE-FIXED.md in the same commit as the fact.
  - Never renumber or reuse a chain ID; renames go in `chain-inbox/RENUMBERED.tsv`.
  - After edits run `chain index --write`, `chain inbox --write`, `chain prep`, `chain plan --write`, the tests and `chain verify`, and fix a failing `chain verify` in the same commit.
  - Commit dates are in UTC, with the session's trailers.
  - No model identifiers in the repository; never hand-edit a generated file.
  - Agents only read and propose; the lead checks each proposal at its sources and writes it.
- Made in step 3, with reasons:
  - A row that repeats a standing line maps to it; a row that a newer line overturns moves marked "Partly replaced by", its cell quoted whole, so the record keeps what it said.
  - D45.16 and D21.13 moved whole rather than mapped to several lines: a map would have made L20.40 and D20.79, which name them, cite themselves.
  - The 5 Dec driver-package logs' file dates were converted to UTC, as on 3 Dec (STALE-FIXED); the old text stays in history (the owner's call).
  - `heat log`'s 0.70 start advice stays as the code has it, an open gap against C5.29 (the 0.55 mark), because which runs a log calls warm is the owner's call.

## Done

| Step | Artifact | Check |
|---|---|---|
| 1: link 20 renumbered 45 | commits before the merge | [PLAN.md](PLAN.md), Progress |
| 2: both lines of work merged | see git log | PLAN.md, Progress |
| 2b: the kit's lines read against the merged kit | `kit-lines-decisions*.jsonl`, `chain-inbox/2026-12-06-merged-kit/` | PLAN.md, Progress; [LEDGER.md](LEDGER.md) |
| Fixes found by step 3's review: UTC log dates, `heat check`'s swap advice, two STATE.fixes slips | commit `6432d18` | tests and `chain verify` passed before the commit |
| 3: links 21–45 moved into links 1–20; their pages retired | commit `cd6fcd5`; [step3/](step3/README.md); [retired-links/](retired-links/); `chain-inbox/RENUMBERED.tsv` | [checks/step-3.txt](checks/step-3.txt) |
| 4: the ledger: no folded staged line is still in a slice | `chain-inbox/FOLDED.tsv` | [checks/step-4.txt](checks/step-4.txt) |

## In progress

Nothing is half-finished: the working tree was clean at commit `cd6fcd5` (step 3); this checkpoint adds this file, the checks of steps 3 and 4, `ARTIFACTS.txt`, the manifest and PLAN's row 4.

## Remaining steps

| # | Step | Tier | Model and effort | Estimate | Done when |
|---|---|---|---|---|---|
| 5 | Fold what remains, link by link: 3,034 staged lines (`python3 kit/f7.py chain plan`; 129 name no link). Phone logs first (`2026-12-04-fold7-runs`, the Gemini [F7] lines), then links with the fewest lines. Per link, an Opus agent proposes a decision file, the lead checks each decision at its sources, then dry run, write, regenerate, tests, commit | C | Opus, default effort | about 1–1.5 k tokens a staged line for the agent [ESTIMATED], plus the lead's checks | `chain fold` writes 0 problems; `chain check`, `chain verify` and the tests pass; one commit a link |
| 6 | Two full checks of every line added or changed since the audit of 3 Dec, page by page: Opus, then Sonnet, each with planted errors and a row log | C, then B | Opus, then Sonnet, both at default effort | about one batch-A cost (about 200 k tokens [MEASURED for 157 rows]) for each 150–200 lines | each check finds its plants; every finding fixed or answered at its source |
| 7 | Synthesis: the marks each fold asked for; STATE.md and its topic pages; STALE-FIXED and the README corrections log; the spine; then sit the exam again (`chain/exam/`) | C | Opus, default effort | about 200 k tokens [ESTIMATED] | the exam graded at its sources; STATE.md within its budget |

Follow-ups found on the way, not yet done:
- Link 10 names two ranges across links that predate step 3: "D10.120-D11.87" in `chain/10-phone-platform.2.md` and "D10.123 to D11.88" in `chain/10-phone-platform.3.md`. Write each as the lines it means.
- The queue slices' "Folded into the chain on 6 Dec 2026" notes keep old IDs where a range could not be mapped whole (for example "VCD1 to VCD12 are chain D30.84 to D30.95"). `f7 chain show` maps each old ID.

## Next action

Step 5 is paused for the model test the owner asked for. Both test agents are done (`step5/out-SO/`, `step5/out-SS/`, 40 lines each, 4 of them planted, key `step5/sample-key.json`). Next: a **fresh Opus session at high effort** (`/model opus`, `/effort high`) does the lead's gold check as [step5/STEP4-BRIEF.md](step5/STEP4-BRIEF.md) says, shows the owner the score table, and folds nothing until the owner chooses the routing. The budget-runner task folder is [tbr-step5/](tbr-step5/handoff/HANDOFF.md) (sealed); its resume prompt starts that session. Measured on 6 Dec: the weekly limit read 25 % used, reset 13 Dec 11:00 UTC; batch size drives cost (an agent's cost grows with the square of its requests, so about 36 lines an agent, not 140).

## Open questions

All four are the owner's call:
- whether to rewrite history to remove the time-zone traces (commit dates, and two log files' dates before 6 Dec);
- whether `heat log` should advise 0.55 rather than 0.70;
- whether to add the merged work to the default branch `claude/fold7-research`;
- whether to send the two GameNative reports.

## Budget

- **Spent:** not measured overall. Batch A's reviewer used 201,871 tokens [MEASURED: its completion notice]. The session cannot read the plan's usage.
- **Limit:** the owner's last reading was 99 % on 6 Dec, before this segment; the reading now is unknown.
- **Reset time:** unknown, as the session cannot read it.
- **Rule:** stop at 99 % and update this file.

## Resume prompt

> Use token-budget-runner. Resume from handoff/2026-12-06-merge/HANDOFF.md in the Compiler repository, branch ccr-5756739d-dxf694. Verify handoff/2026-12-06-merge/MANIFEST.sha256 first; stop and report on any mismatch. Budget: stop at 99 % of the plan's usage and update the handoff.
