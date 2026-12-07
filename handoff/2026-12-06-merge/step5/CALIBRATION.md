# What one plan point costs: the calibration of 7 Dec 2026

The weekly limit is the budget. The skill's gate converts points to dollars at the lowest rate measured, so the rate sets how many dollars a budget of N points allows.

## The figure: 18.1 usd a point (a lower bound), was 17

| Reading | Value | Source |
|---|---|---|
| Weekly used, 6 Dec 21:10 UTC | 25 % | MEASURED, `token_counter.py limits --probe` |
| Weekly used, 7 Dec 03:27 UTC | 49 % | MEASURED, the same probe (resets 13 Dec 11:00 UTC) |
| Points moved | 24 (23 to 25 with rounding) | MEASURED |
| Spend at list price in that time | at least 434.8 usd | 327 usd logged by the session of 6 Dec (taken from the decision record, not re-measured here); at least 40.8 usd for wave 1 (that session's cost reading rose from 1,159.28 to 1,200.06 usd, 02:36 to 02:49 UTC); 67.04 usd on this machine (MEASURED, `token_counter.py --since 3h`, 840 requests) |

434.8 / 24 = **18.1 usd a point** (17.4 to 18.9 with the rounding). It is a **lower bound**: wave 1's first minutes and every other session's use of the same limit are not in these logs, so the true rate is at least this. The earlier 17 usd (25 % to 44 %, 327 usd) used 19 points; this uses 24, so the rounding error is smaller. A budget of 10 points is at least 181 usd.

Tranche 1 moved the limit from 44 % to 49 %: 5 whole points (4 to 6), logged at least 107.8 usd (ESTIMATED 6.0 points at 18.1) for 462 lines. That is about 1.2 points, or 0.23 usd, a line.

## Tranche 2, if it runs the whole queue (ESTIMATED)

2,360 lines at 1.2 points per 100 lines is about 28 points, about 510 usd. The remaining 51 points less a 10 % reserve leave 46. Steps 6 and 7 of [the merge plan](../PLAN.md) (two full checks of every changed line, and the synthesis) are not in that figure.

## The skill

The new skill (`token-budget-runner_6.skill`) keeps this figure in `~/.claude/token-budget-runner/calibration_model.json` (`evaluator.py calibration add`), and its gate uses the lowest rate measured. It also weighs each model on its own once per-model points are measured; here nearly all spend is one model, so one rate is used.
