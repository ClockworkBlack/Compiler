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
| 6 | 7 Dec, 22:50–22:56 | Claude Code, cloud session (resume 20) | verifier Y25 (J48's 13 edits and 9 outside rows), Opus/high; the lead meanwhile applied the kit patch, ran the 378 tests and built step 7's batches | 1 | notice 187,851; logs 1,090,456 effective for the whole span (lead and Y25), 78 requests | 73 % → 76 % (probe) | 11 % → 11 % (probe) | effective about 363,000 (273,000–545,000 for ±1 point): loose, 3 points | — | about 3 five-hour with the lead's work |
| 7 | 7 Dec, 22:57–23:02 | Claude Code, cloud session (resume 20) | wave S1 (step 7), 10 Sonnet/medium checkers, S1-01..S1-10 (34–35 lines each, 2 plants each), all at once; the lead only waited and committed their rows | 10 | notices 1,864,740 (161,690–211,781 each); logs: Sonnet 5,850,271 effective ($11.70 at list price, 368 requests), the lead (Opus) 468,451 effective ($1.87, 30 requests); 6,318,721 effective, $13.57 in all | 76 % → 86 % (probe) | 11 % → 13 % (probe) | effective about 632,000 (575,000–702,000); notices about 186,000 | not trusted (2 points) | **a Sonnet checker about 1.0 five-hour point** and about 0.2 weekly (with the lead's share) |
| 8 | 7 Dec, 23:03–23:07 | Claude Code, cloud session (resume 20) | wave S1b, 5 Sonnet/medium checkers (S1-11..S1-15); the lead meanwhile wrote J48's 13 edits and Y25's outside changes, ran the tests and regenerated | 5 | notices 897,766 (157,016–200,831 each); logs: Sonnet 2,650,697 effective ($5.30), the lead 321,598 ($1.29); 2,972,295 effective, $6.59 in all | 86 % → 91 % (probe) | 13 % → 13 % (probe) | effective about 594,000 (495,000–743,000) | — | a Sonnet checker about 1.0 five-hour point with the lead's write inside it (two waves agree, n = 2) |
| 9 | 7 Dec, 23:08–23:18 | Claude Code, cloud session (resume 20), **Ultra** (from 23:08 UTC) | 24 Sonnet/medium checkers: S1-16..S1-23 and S2-01..S2-16 (S1-16..18 started on Max at 23:07 and ran into this row), at most 20 at once (Claude Code's limit); the lead committed their rows | 24 | logs: Sonnet 16,389,673 effective ($32.78, 1,258 requests), the lead (Opus) 1,101,498 ($4.41, 53); 17,495,232 effective, $37.19 in all | 0 % → 7 % (probe) | 0 % → 2 % (probe) | effective about 2.5M (2.2M–2.9M for ±0.5 point); $5.31 a point | not trusted (2 points): about 8.7M effective | **a Sonnet checker about 0.3 five-hour and 0.08 weekly points on Ultra** |
| 10 | 7 Dec, 23:22–23:43 | Claude Code, cloud session (resume 21), Ultra | the rest of step 7's checks: 103 Sonnet/medium checkers, S2-17..S2-119, kept at 20 at once (Claude Code's limit); the lead only launched, logged and committed rows | 103 | notices 18,672,802 (128,843–267,986 each, 181,289 on average); logs: Sonnet 64,656,032 effective (5,173 requests), the lead (Opus) 3,854,092 (186), Haiku probes 4,060; 68,514,185 effective in all | 7 % → 33 % (probe) | 2 % → 9 % (probe) | effective about 2.64M (2.58M–2.69M for ±0.5 point) | **trusted (7 points): about 9.8M effective (9.1M–10.5M)** | **a Sonnet checker about 0.25 five-hour and 0.07 weekly points on Ultra**, the lead inside it |
| 11 | 7 Dec, 23:47–23:57 (to the reading; the last 2 fixers ended by 00:00) | Claude Code, cloud session (resume 22), Ultra | step 7's fixes: 20 Opus/high fixers, K01–K20 (384 flagged lines, 19–20 each), all at once; the lead launched, logged and committed | 20 | notices 3,810,697 for all 20 (166,110–239,412 each, 190,535 on average; 4.4–11.3 minutes each, 6.7 on average); logs to the reading: Opus 18,335,697 effective (1,433 requests: 18 fixers done, 2 part-way, and the lead) | 33 % → 43 % (probe, 23:46 and 23:57) | 9 % → 11 % (probe) | effective about 1.83M (1.67M–2.04M for ±0.5 point) | 2 points, not trusted (under 5) | **an Opus/high fixer of 19 lines about 0.5 five-hour points on Ultra** (10 points for 18 done and 2 part-way), the lead inside it |
| 12 | 7 Dec 23:57 – 8 Dec 00:11 | Claude Code, cloud session (resume 22), Ultra | step 7: 10 Opus/high verifiers (W01–W10, two fix groups each) and the second look, 26 Opus/high checkers (S3-01..26, the 796 ok rows of the 26 missed-plant batches), kept at 20 at once, launched as slots freed; the tails of fixers K12 and K17 | 36 | notices 7,251,512 (146,906–294,387 each, 201,431 on average; verifiers about 237,000, checkers about 184,000); logs: Opus 32,098,452 effective (2,472 requests, the lead and the two fixer tails inside), Haiku probes 6,091 | 43 % → 60 % (probe, 23:57 and 00:11) | 11 % → 16 % (probe) | effective about 1.89M (1.83M–1.95M for ±0.5 point) | **trusted (5 points): about 6.4M effective for Opus** (5.8M–7.1M) | **an Opus/high verifier or checker about 0.47 five-hour and 0.14 weekly points**, the lead inside it |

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

### What rows 6 and 7 add (ESTIMATED from MEASURED counts)

- **Sonnet is measured on Max.** A Sonnet/medium checker of 35 lines cost about 1.0 five-hour point with the lead's share (10 points for 10 checkers), against the 1.3 assumed (half an Opus agent) and 2.6 for an Opus/high verifier. Its context, by the notices, was about the same as an Opus agent's (186,000 on average).
- **The plan does not count effective tokens alike across models.** A five-hour point held about 632,000 effective tokens in the Sonnet wave against about 463,000 in the Opus waves, but about $1.36 at list price against about $1.79: closer to the list price, not equal to it. So the gate's calibration (effective tokens, set from Opus waves) overstates a Sonnet wave's cost by about a third; size Sonnet waves by this row (1.0 point a checker), not by the calibration.
- **Weekly:** 2 points for the wave (under the 5 the skill trusts): about 0.2 weekly points a Sonnet checker.
- **What it does to the plan (PLAN.md row 7):** the 131 checker batches left cost about 130 five-hour and 26 weekly points; with the fixers and verifiers for 15–25 % flagged (about 2.6 five-hour and 0.4 weekly points each) and the lead's writes, the rest of the job is about 315–420 five-hour and 50–70 weekly points.
- **Quality:** the 10 checkers flagged all 20 plants (19 with the right value; L5.33's checker named another figure) and 24 of the 322 real lines (7 %, against 25 % in step 6's Opus pass of the D lines, which these lines had already been corrected by). One checker (S1-01) said it compared its batch rows with the chain pages, which shows the plants without reading the sources: the brief now forbids it in so many words.


### What row 8 adds (ESTIMATED from MEASURED counts)

- **The Sonnet figure holds:** about 530,000 effective tokens a checker (585,000 in row 7) and 1.0 five-hour point each with the lead's share; $1.32 a five-hour point at list price (row 7: $1.36). Quality the same: 10 of 10 plants flagged, 8 of 161 real lines (5 %).

### What row 9 adds: the first Ultra figures (ESTIMATED from MEASURED counts)

- **An Ultra five-hour point holds about 2.5M effective tokens of a Sonnet wave**, about 4 times Max's 632,000 (row 7); the whole 5-hour window about 250M. Calibrated (units.py, 7 % = 17,495,232 effective tokens). The weekly rise (2 points) is under the 5 the skill trusts: about 8.7M a weekly point, to be confirmed.
- **Sizing on Ultra:** a Sonnet checker about 0.3 five-hour and about 0.08 weekly points; an Opus/high fixer or verifier, scaled from Max (2.6 five-hour points there, the same 4 times), about 0.65 five-hour points (ESTIMATED, not yet measured on Ultra). The binding limit is now Claude Code's 20 agents at once, not the plan.
- **What is left (ESTIMATED):** 103 checker batches (about 30 five-hour and 9 weekly points), then fixers and verifiers for about 10 % flagged (about 500 lines: about 28 fixer groups and 14 verifiers, about 27 five-hour points) and the lead's writes: about 60–70 five-hour and 15–20 weekly points in all, about one 5-hour window.
- **Quality on the D lines is lower:** 42 of 48 plants flagged (88 %), against 30 of 30 on the C, S, B and L lines; the six missed were small digit changes in dates, IDs and counts (L14.42, D1.29, D2.35, D3.55, D5.184, D5.271). 94 of 780 real lines flagged (12 %). The first check (Opus, step 6) read every D line too, so a line passes only if both missed it; the missed plants' batches are noted for the lead.


### What row 10 adds: Ultra confirmed (ESTIMATED from MEASURED counts)

- **The 5-hour figure holds on Ultra:** about 2.64M effective tokens a point (row 9: 2.5M), so the whole 5-hour window about 264M; calibrated (units.py: 26 % = 68,514,185 effective tokens, beside row 9's 7 %).
- **The first trusted weekly figure on Ultra:** 7 points for 68.5M effective tokens, about 9.8M a weekly point (the week about 980M), so a full 5-hour window is about 27 weekly points; calibrated (units.py, week).
- **A Sonnet checker of 35 lines** costs about 0.25 five-hour and 0.07 weekly points with the lead's share (103 checkers: 26 and 7 points). The lead's share was 5.6 % of the effective tokens, though its context grew to about 430,000 tokens by the end: each lead turn re-read it, so a long-running lead costs more per wave than a fresh one.
- **The binding limit was Claude Code's 20 agents at once**, not the plan: 103 checkers took 21 minutes.
- **Quality:** 180 of 206 plants caught (87 %), the same rate as row 9 on the D lines (88 %); the 26 missed were mostly small digit changes in dates, section numbers and counts. 258 of 3,376 real lines flagged (7.6 %): 12 wrong, 1 stale, 141 partly, 88 unsure, 16 unreadable. Many unsure and unreadable rows rest on upstream trees this container lacks (GameNative, Banana Native, AOSP, the Samsung kernel), not on a fault in the line.
- **What it does to the plan:** step 7's fixes are about 258 lines (plus step 7's first 47 batches' flags): about 22 Opus/high fixer groups of 18 and about 11 verifiers, about 0.65 five-hour points each (scaled from Max, not yet measured on Ultra): about 22 five-hour and 6 weekly points, well inside the window (33 % now).

### What row 11 adds: the first Opus wave on Ultra (ESTIMATED from MEASURED counts)

- **An Opus/high fixer costs about 0.5 five-hour points on Ultra**, not the 0.65 scaled from Max: 20 fixers of 19–20 lines each moved the window 10 points (33 % to 43 %) with 2 of them still part-way. Each read about 190,000 tokens by its notice (row 1's Max fixers: about the same per line).
- **An Opus five-hour point holds about 1.8M effective tokens** by the logs (1.7M–2.0M for ±0.5 point), against 2.64M for the Sonnet wave of row 10: the effective-token weights do not price Opus and Sonnet the way the plan does, so calibrate each model's waves separately, or gate on points an agent, not on effective tokens.
- **Weekly:** 2 points (9 % to 11 %), under the 5 the skill trusts; consistent with row 10's 9.8M a weekly point within rounding.
- **Quality:** of 384 flagged lines, the fixers decided edit for 241 rows (some outside the groups), none for 121 and hold for 27, most for sources the proxy refuses (git.eden-emu.dev, gitlab.winehq.org, github.com issue pages, some news sites); many unsure and unreadable flags were settled by public raw files and shallow clones. Every dry run was clean (counts from the 20 replies; the verifiers' counts in row 12).
- **What it does to the plan:** the verifiers (10, about 0.5 points each) and the second look (26 Opus checkers of about 31 lines, about 0.5 points each) cost about 18 five-hour points: about 61 % at the end, under the 95 % launch rule; the fixes the second look finds come after.

### What row 12 adds: Opus on Ultra confirmed, and the weekly price of Opus (ESTIMATED from MEASURED counts)

- **The Opus five-hour figure holds:** about 1.89M effective tokens a point (row 11: 1.83M); rows 11 and 12 together: 27 points for 50.4M effective, 1.87M a point. An Opus/high agent costs about 0.47–0.5 five-hour points whatever its job (fixer, verifier or checker), about 190,000–200,000 tokens by its notice.
- **The weekly price of Opus is about 1.5 times Sonnet's:** 5 points for 32.1M effective (6.4M a point) against row 10's 9.8M for Sonnet; rows 11 and 12 together, 7 points for 50.4M (7.2M). So a full 5-hour window of Opus work is about 26–29 weekly points, like Sonnet's 27: the plan prices the two windows alike, the effective-token weights do not. The skill's calibration (units.py, set from row 10's Sonnet wave) is left as it is; gate on points an agent, not on effective tokens, and say which model a calibration came from.
- **Quality of the second look:** of the 796 rows the first (Sonnet) check passed in the 26 missed-plant batches, 747 held, 45 are partly right and 4 wrong (6.2 % flagged); every wrong one is a cited line range off by one or a blank line (D6.37, D10.92, D10.93, D10.129), and no fact's figure was found wrong. The partly rows are mostly Source cells naming a section that lacks a detail, a missing [inferred], or a mark. So the Sonnet check's ok rows carry about 6 % small citation faults (95 % range about 4.6–8.1 %, Wilson) and, here, no wrong figure: the other 116 batches' ok rows are likely similar.
- **Throughput:** 36 agents in 14 minutes at 20 at once. Leaving 3–4 slots idle while the last fixers ran cost nothing measurable.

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
