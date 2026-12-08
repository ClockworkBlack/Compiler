# Evaluation report: Merge step 6: two full checks of the changed chain lines

Mode: go. Written 2026-12-08T01:28:53+00:00.

| step | state | plan est high | gate expected | gate high | actual | actual / expected | within high | requests (planned) | check |
|---|---|---|---|---|---|---|---|---|---|
| 1 | done | 5 | - | 5 | not measured | - | - | ? (?) | passed |
| 2 | done | 1 | - | 2 | not measured | - | - | ? (?) | - |
| 3 | done | - | - | 1.5 | not measured | - | - | ? (?) | - |
| 4 | done | 1 | - | - | not measured | - | - | ? (?) | - |
| 5 | done | 1.5 | - | - | not measured | - | - | ? (?) | - |
| 6 | done | - | - | 2.4 | not measured | - | - | ? (?) | - |
| 7 | done | - | - | - | not measured | - | - | ? (?) | - |
| 8 | done | - | - | - | not measured | - | - | ? (?) | passed |

## Each step, estimated against actual
- Step 1: estimated 5, actual not measured.
- Step 2: estimated 1, actual not measured.
- Step 3: estimated no estimate, actual not measured.
- Step 4: estimated 1, actual not measured.
- Step 5: estimated 1.5, actual not measured.
- Step 6: estimated no estimate, actual not measured.
- Step 7: estimated no estimate, actual not measured.
- Step 8: estimated no estimate, actual not measured.

## Precision of the estimates
- No step was both gated with --spent auto and logged done in the same session, so no step estimate can be compared with a measurement.

## Measured spend
- MEASURED from Claude Code's logs: 492,214,170 tokens (42,629,897 weighted), $166.2014 at list price, 2840 requests, in 6 session(s), from init to now. Requests made before the first measurement in a session are not included.
- Total usage: 492,214,170 tokens (42,629,897 weighted); in your display unit (usage_percent): about 16% of your 5-hour limit (≈ 42.6M tokens).

## Time
- Estimated: no time estimate.
- Actual: 10 h 44 min, from init to complete.

## Plan usage
- Weekly: 68% before, 20% after, change -48 points
- 5-hour: no reading before; 77% after
- Plan readings: seven_day -48 points (start seven_day 68% read 2026-12-07 14:45, end five_hour 77%, seven_day 20% read 2026-12-08 01:26). Readings move in whole points, and usage elsewhere on the account counts too; a reading taken long before the start or end (take fresh ones with `init --probe` and `report --probe`) blurs this.

## Accuracy of the task
- Steps done: 8 of 8 planned.
- Checks: 2 of 2 passed (each step's own check; it cannot prove the result right beyond what it tests).
- User's verdict: not given yet (`tbr.py report --verdict accepted|partial|rejected`).
