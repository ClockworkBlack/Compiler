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
| 2 | 7 Dec, 22:01–22:10 | Claude Code, cloud session (resume 19) | wave A: 5 Opus/high verifiers, Y15–Y19 (J29–J38), all at once; the lead only waited | 5 | notices 1,199,449 (206,689–267,436 each); logs 71,401,196 raw, 6,271,297 effective, $25.08 at list price, 420 requests (the lead 23 requests, 3,958,656 raw) | 39 % → 53 % (probe); the owner's check 53 % | 6 % → 8 % (probe); the owner's check 9 % | notices 85,675 (79,963–92,265); effective 447,950 (418,086–482,407) | not trusted (2 points): notices about 600,000, effective about 3.1M (2.1M–6.3M) | 2.8 five-hour (2.6–3.0), about 0.4 weekly |
| 3 | 7 Dec, 22:12–22:21 | Claude Code, cloud session (resume 19) | wave B: 5 Opus/high verifiers, Y20–Y24 (J39–J47), all at once; the lead only waited and committed | 5 | notices 1,139,734 (194,427–256,167 each); logs 64,404,167 raw, 5,532,608 effective, $22.13 at list price, 388 requests (the lead 15 requests, 3,091,649 raw) | 53 % → 65 % (probe); the owner's check 65 % | 8 % → 10 % (probe); the owner's check 10 % (9 % after wave A) | notices 94,978 (87,672–103,612); effective 461,051 (425,585–502,964) | not trusted (2 points) | 2.4 five-hour (2.2–2.6), about 0.4 weekly |
| 2+3 | 7 Dec, 22:01–22:21 | the two Claude Code waves together | 10 Opus/high verifiers | 10 | notices 2,339,183; effective 11,803,905; $47.21 | 39 % → 65 % | 6 % → 10 % (probe) | notices 89,968 (86,636–93,567); effective 453,996 (437,182–472,156) | not trusted (4 points, under 5): about 2.95M effective (2.36M–3.93M), ESTIMATED | 2.6 five-hour, about 0.4 weekly |
| 4 | 7 Dec, 22:21–22:36 | Claude Code, cloud session (resume 19) | the lead alone, no agent: merge of the verdicts, two folds, 37 outside changes, check V42, regenerations, 376 tests, commits | 0 | logs 14,948,472 raw, 1,086,066 effective, $4.34 at list price, 61 requests (about 18,400 effective a request at a 250,000-token context) | 65 % → 67 % (probe) | 10 % → 10 % (probe) | effective about 543,000 (362,000–1,086,000 for a 2-point rise read as 1–3): too small a rise to calibrate, but inside rows 2–3's range | — | — |
| 5 | 7 Dec, 22:37–22:47 | Claude Code, cloud session (resume 19) | wave C: fixer J48 (the verifiers' 18 notes) and one kit agent (fold.py's two faults, test first), both Opus/high | 2 | notices 397,727 (204,205 and 193,522); logs 23,099,996 raw, 2,104,300 effective, $8.42 at list price, 145 requests (the lead 16) | 67 % → 72 % (probe) | 10 % → 11 % (probe) | notices 79,545 (66,288–99,432); effective 420,860 (350,717–526,075) | — | 2.5 five-hour |
| all | 7 Dec, 22:01–22:47 | the whole Claude Code span, waves A–C and the lead | 12 Opus/high agents and the lead's write | 12 | logs 15,286,755 effective (MEASURED, one span) | 39 % → 72 % (probe) | 6 % → 11 % (probe) | effective 463,235 (449,610–477,711) | **effective about 3.06M (2.55M–3.82M): the first weekly figure the skill trusts (5 points)** | 2.6 five-hour, about 0.4 weekly |

The lead's own turns fall inside each row and are not counted in the tokens column, so each per-point figure is a little high (ESTIMATED: under 10 %). A weekly rise of 7 points is just above the 5 points the skill needs before it trusts a plan-% change; the 5-hour rise of 37 points is firm.

### What row 2 shows (ESTIMATED from MEASURED counts)

- **The notices' count is each agent's context, not its spend.** Y16's notice (206,689) is within 0.4 % of its log's cache writes (205,958), while its log reads 10.6M raw tokens, mostly the same context read again at a tenth of the price. So the notices count a different thing from the logs, but a steady one: tokens a 5-hour point by the notices were 88,175 in row 1 and 85,675 here, 3 % apart.
- **The gate's unit in Claude Code is the logs' effective tokens** (`token_counter.py --effective`; input + 1.25 or 2 × cache writes + 0.1 × cache reads + 5 × output): one 5-hour point held about 448,000 of them (418,000–482,000), so the whole 5-hour window about 45M, and one point cost about $1.79 at list price. Resume 18's calibration (37 % = 3.26M) used the notices' count as if it were effective tokens, 5.1 times too small; it is replaced.
- **An agent cost more than in row 1**: 2.8 five-hour points against 1.95, because each verifier carried a larger context (240,000 notice tokens on average against the fixers' 172,000). The cost scales with the notices' count, so size a wave by the agents' expected context: about 1 five-hour point per 86,000 notice tokens.
- **The lead's share** of the span: 23 of the span's 420 requests and 5.5 % of the raw tokens.
- **The weekly window** rose 2 points by the probe and 1 more by the owner's reading (they round differently): below the 5 points the skill trusts. Sum the waves until it passes 5.

### What row 3 adds (ESTIMATED from MEASURED counts)

- **The 5-hour figure holds:** 461,051 effective tokens a point in wave B against 447,950 in wave A, 3 % apart and inside each other's rounding range; by the notices 94,978 against 85,675, 11 % apart. Two waves a side is too few for `stats.py compare` (n ≥ 5): no significant difference yet (n = 2). The gate uses the two waves together: **about 454,000 effective tokens a 5-hour point**, so the whole 5-hour window about 45M on Max.
- **The owner's reading and the probe agree** on the 5-hour window at every check (53 %, 65 %); on the week they differ by one point at most, from rounding.
- **The week** rose 4 points by the probe over both waves: still under 5. Against the 5-hour window it moved about 1 point for 6.5 five-hour points (ESTIMATED), so a week holds about 6.5 five-hour windows' worth, and one weekly point about 2.95M effective tokens (2.36M–3.93M).
- **An Opus/high verifier** cost 2.4–2.8 five-hour points (2.6 on average) with the lead's share, and its notice count runs 195,000–267,000 tokens.

### What row 4 adds (ESTIMATED from MEASURED counts)

- **The lead's own work is cheap beside an agent's**: 61 requests for the whole write cost about 1.1M effective tokens, about 2.4 five-hour points at the calibrated 454,000 a point (the probe read 2), less than one Opus verifier (2.6). Each lead request re-reads the lead's context (about 250,000 tokens here) at a tenth of the price, so a long lead session grows dearer request by request; the skill's fresh-session check weighs that against the cost of a new session's first reads.

### What row 5 and the whole span add (ESTIMATED from MEASURED counts)

- **The weekly window has now risen 5 points** (6 % → 11 % by the probe over 22:01–22:47 UTC): one weekly point holds about 3.06M effective tokens (2.55M–3.82M), so the week about 306M on Max. One weekly point is about 6.6 five-hour points, and a full 5-hour window (about 46M) about 15 weekly points: five full windows would use three quarters of the week.
- **The 5-hour figure is steady across four spans**: 447,950, 461,051, about 543,000 (2 points, loose) and 420,860 effective tokens a point; the whole span gives 463,235. No significant difference between the waves (n = 2–4 a side, under the n ≥ 5 that `stats.py compare` needs).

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
