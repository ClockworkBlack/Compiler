# The AI jobs: status, progress and errors

Written by `kit/judge/run.py` after every part of every run of the Chain judge workflow; do not edit by hand. Every AI job gets a projection before it starts (its planned requests, priced from what the last requests cost, plus 30 %); a job that goes over it is stopped at once, set aside and held, GitHub opens an issue for it (label `usage-alert`) and the run shows as failed. Every other job keeps going. [README.md](README.md) explains each file.

## Result first

**Every AI job of run 47706838431 stayed within its projection.**

- Last run: 47706838431, 2026-12-06 22:24 UTC (measure): 20.94 credits in 94 requests. Its every event: [runs/2026-12-06-run47706838431.md](runs/2026-12-06-run47706838431.md).
- Today (2026-12-06, UTC): 20.94 credits in 94 requests, every run so far.
- Held jobs: 0.
- Errors in the last run: 2 (below).
- The stager: Last stager run 2026-12-04: its gate passed (88 % of the golden sections' lines found, 80 % needed); slices staged: 2026-12-04-queue-12-fold7-heat-fix-link5-2 (5 lines), 2026-12-04-queue-mesa-link12 (130 lines). Backlog: 2387 sections still to stage (1513 ready, the rest need a label; in research/, expert/ and kit/); at this run's pace, 160 sections a day, that is about 15 days. Slices so far: 3, of which 2 staged, 1 staged by hand.

## Jobs

Progress, then use against the projection: AI credits, requests and estimated tokens (the service reports no tokens: a quarter of the characters sent and received).

| Job | State | Run | Progress | Credits used / projected | Requests | Tokens (est.) | Errors | Note |
|---|---|---|---|---|---|---|---|---|
| the golden set under variant b15 (`golden:b15`) | done | 47706838431 | 170 of 170 golden items | 8.12 / 11.69 | 24 / 27 | 221,925 / 326,160 | 0 | the gate passed |
| the golden set under variant b5 (`golden:b5`) | done | 47706838431 | 170 of 170 golden items | 12.81 / 19.92 | 70 / 75 | 304,168 / 426,337 | 2 | the gate passed |

## The workflow's steps in the last run

| Step | Outcome |
|---|---|
| the judge's offline tests | success |
| reading the held jobs (open usage-alert issues) | success |
| the stager | skipped |
| the judge | success |
| the audit and the chain index | success |
| the usage alerts (GitHub issues) | success |

## Errors in the last run, in plain words

| When | What happened | What was done |
|---|---|---|
| 21:58 | the answer did not have the expected shape: no answer for B12 | retried once |
| 22:06 | the answer did not have the expected shape: B60: one_fact is 'It states one behavior, including its related frame rate and threshold.' | retried once |

## Runs

| Run | When (UTC) | Parts | Credits | Requests | Set aside | Held, skipped |
|---|---|---|---|---|---|---|
| 47706838431 | 2026-12-06 22:24 | measure | 20.94 | 94 | - | - |
| 47478145031 | 2026-12-05 04:34 | golden | 8.47 | 24 | - | - |
| 47474962637 | 2026-12-05 04:14 | golden | 0.00 | 24 | - | - |
| 47474867384 | 2026-12-05 04:13 | measure | 21.35 | 93 | - | - |
| 47471217136 | 2026-12-05 03:34 | measure | 18.78 | 91 | - | - |
| 47441489890 | 2026-12-04 23:18 | measure | 17.70 | 78 | - | - |
| 47440241737 | 2026-12-04 22:59 | measure | 17.76 | 79 | - | - |

## Where everything is

- `runs/`: one file a workflow run, every event in order (the newest 60 are kept).
- `alerts.jsonl`: every overrun, filed issue, failure to file and release; `alerts/`: one review file an overrun, with every request the job made.
- `status.json`: this page as data.
- One level up: `REPORT.md` (the judge's findings), `calls.jsonl` (every request), `errors.jsonl` (every error), `decisions.jsonl`, `runs.json`, `stager.json`.
