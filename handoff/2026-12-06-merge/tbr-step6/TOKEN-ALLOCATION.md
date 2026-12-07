# Token allocation on the Max plan: what a plan point holds

The owner's request (7 Dec 2026, about 21:57 UTC): test token allocation from Claude Code, log the results here on GitHub, and update the task's budget logic from them. This file is the log. Every figure is labelled MEASURED (a reading or a count) or ESTIMATED (worked out from them).

## Why

The budget gates of step 6 and later steps need to know how many tokens one point of each plan window holds. Three figures exist and disagree, because they were taken on different plans and count tokens in different ways:

| Plan | Where | How tokens were counted | Tokens a weekly point | Tokens a 5-hour point |
|---|---|---|---|---|
| The plan before Pro (to 7 Dec, about 20:30 UTC) | cloud sessions, resumes 12–16 | Claude Code's logs, weighted ("effective") tokens | about 6.8M (3 % = 20.4M, MEASURED reading, ESTIMATED split) | not read |
| Pro (7 Dec, about 20:30–21:15 UTC) | cloud session, resume 17 | completion notices | about 0.1M (6 points for about 0.6M agent tokens plus the lead, ESTIMATED) | about 17,000 (36 points, ESTIMATED) |
| Max (from 7 Dec, about 21:15 UTC) | cloud session, resume 18 | completion notices (`subagent_tokens`) | **about 466,000** (408,000–544,000) | **about 88,000** (85,900–90,600) |

The Max row is the one in force. It comes from one wave in a cloud container that cannot read plan usage itself, so the readings are the owner's.

## Results

| # | Date (UTC) | Where | Work between the readings | Agents | Tokens (MEASURED) | 5-hour reading (MEASURED) | Weekly reading (MEASURED) | Tokens a 5-hour point (ESTIMATED) | Tokens a weekly point (ESTIMATED) | Points an Opus/high agent (ESTIMATED) |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 7 Dec, 21:15–21:55 | cloud session (resume 18) | 19 Opus/high fixers, J29–J47, all at once; the lead only waited | 19 | 3,262,463 (completion notices; 141,964–205,954 each) | 1 % → 38 % | 0 % → 7 % | 88,175 (85,854–90,624 for ±1 point of rounding) | 466,066 (407,808–543,744) | 1.95 five-hour, 0.37 weekly |

The lead's own turns fall inside each row and are not counted in the tokens column, so each per-point figure is a little high (ESTIMATED: under 10 %). A weekly rise of 7 points is just above the 5 points the skill needs before it trusts a plan-% change; the 5-hour rise of 37 points is firm.

## The test in Claude Code (next session)

Claude Code on the owner's computer can read the plan itself (`token_counter.py limits --probe`, or the status line logger) and writes token logs, so it can count the same wave three ways. Run the test on the step's own work, with no extra spend:

1. **Reading 0:** `token_counter.py limits --probe` and, as a check, the owner's Settings › Usage. Note both windows and the reset times.
2. **A measured wave:** the first 4–6 verifiers of J29–J47, launched together; the lead only waits.
3. **Reading 1:** the same two readings.
4. **Count the wave three ways:** the completion notices (`subagent_tokens`, as in row 1); `token_counter.py --since <start> --by model` (raw and weighted, `--advanced` for the cache split); and the lead's own share from `token_counter.py session --spent`.
5. **Work out** tokens a point for each window and each count, with the range for ±1 point of rounding, and add a row to Results. Trust a weekly rise only at 5 points or more; repeat with the next wave until it is.
6. **Compare:** the Claude Code row against row 1. With two or more waves a side, `stats.py compare` decides whether a difference is real (p < 0.05, n ≥ 5); otherwise write "no significant difference yet (n = …)".

## Updating the logic from the results

After each new row, in the same commit:
- Calibrate the skill with the counting method the gate uses: `units.py calibrate --percent <rise> --window 5h|week --effective-tokens <tokens>`. If the logs' weighted count and the notices' count differ, say which one the gate uses in the decision log.
- Re-estimate what is left with the per-agent points of the newest trustworthy row: the rest of step 6 (verifiers and the write), step 7 (the Sonnet pass: Sonnet checkers measured separately, as they cost less than Opus) and step 8. Write the estimates into `handoff/PLAN.md`'s rows and HANDOFF.md's Budget.
- The launch rule stays the owner's: no agent at 95 % or more of either window, stop by 97 %. Size each wave so that `current + agents × points an agent` stays under 95 % of the window that binds (on Max so far, the 5-hour window: about 2 points an agent, so 28 agents at most from 38 %, ESTIMATED).
- Record the change with `tbr.py decision`, and keep this file's Results in order.
