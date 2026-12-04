# The AI jobs' log: status, progress, errors and usage alerts

**Start with [STATUS.md](STATUS.md).** It says first whether the last run stayed within its projections, then lists every job with its progress, its use against its projection and its errors, the held jobs and how to release them, and the errors in plain words. Everything here is written by the Chain judge workflow (`kit/judge/run.py`, `kit/f7kit/observe.py`); do not edit it by hand, except this page.

## The jobs

Each run of the workflow does up to four kinds of AI work. Each piece is a job with a key:

| Key | The job |
|---|---|
| `stager-gate` | The stager's gate: its ten golden sections, before it stages anything |
| `slice:NAME` | Staging one queue slice (up to 20 report sections) into `chain-inbox/NAME/` |
| `golden:VARIANT` | Grading the golden set under a variant (`b5`, `b15`): the judge's gate |
| `staged:FOLDER` | Grading the staged lines of one `chain-inbox/FOLDER/` |

## Projections, and what happens when a job goes over one

Before a job starts it gets a projection:

1. Its plan: every request it may make. For the judge, each line is read once and, at most, once more; for the stager, three sections a request.
2. Each request priced from the size of its prompt at what the last 300 requests cost: a fixed part a request plus a part a prompt character, fitted on `../calls.jsonl`.
3. Extra requests for retries: 10 % of the planned ones, at least 2.
4. Then 30 % more.

The settings are in `kit/judge/config.json` under `usage`. Tokens are estimated as a quarter of the characters sent and received, as the service reports none.

After every request the job is checked against its projection on four counts:

- AI credits;
- requests;
- estimated tokens;
- from the fifth request on, the credits a request against their price: at twice the price the job stops. This catches a change of price or model early, long before the job's total. Normal jobs vary: on 4 December one folder ran at 1.37 times the price after five requests and still finished well within its projection, so the limit sits at 2, not at the 30 % margin.

A job that goes over any of them is **stopped at once and set aside**:

- An alert goes to `alerts.jsonl`, and a review file goes to `alerts/`. The review file holds every request of the job: its size, its cost and what it was priced at.
- The job is **held**: every later run skips it.
- At the end of the run, the step *Usage alerts* opens a **GitHub issue** for it. The issue has the label `usage-alert` and is assigned to the owner. The step then fails, so the run shows red and GitHub itself notifies the owner. Claude plays no part in this alert.
- **Every other job keeps going.** The stager moves on to its next slice, and the judge to its next folder. A slice that is set aside keeps the lines it already wrote; its other sections stay reserved. After two overruns in one run, the run's remaining AI jobs stop.

The steps that use no AI always run: the audit, the chain index, the report, the schema check and the commit.

**To release a held job, close its GitHub issue.** The next run picks the job up again. A set-aside slice is staged first, from where it stopped, and its line IDs are kept. Without issues, run the workflow by hand with the *release* input set to the job's key, or to `all`.

## The files

| File | What it holds |
|---|---|
| `STATUS.md` | The status page, the result first |
| `status.json` | The same as data: the headline, each job's last state, progress, use and projection, the holds, the releases, the last runs, the workflow's steps and today's use (schema: `kit/judge/schemas/status.schema.json`) |
| `alerts.jsonl` | Every overrun, filed issue, failure to file and release, one a line (schema: `alert.schema.json`) |
| `alerts/` | One review file an overrun |
| `runs/` | One file a workflow run with every event in order: the held jobs, each job's projection and how it was made, every request's cost against it, warnings, errors, alerts, each part's summary and the outcome of each workflow step. The newest 60 are kept; older ones stay in the git history and the run's artifact `chain-judge-RUN` |

One level up are the judge's own logs:

- `../REPORT.md`: what the judge found;
- `../calls.jsonl`: every request, now with its job, the characters sent and back, and the estimated tokens;
- `../errors.jsonl`: every error, overruns included;
- `../decisions.jsonl`, `../runs.json`, `../latest.json` and `../stager.json`.

## Exit codes of `kit/judge/run.py`

| Code | Meaning |
|---|---|
| 0 | Done. This includes stopping cleanly on the run's budget, and skipping a held job. |
| 1 | The gate was graded and failed. |
| 2 | A usage error. |
| 3 | A job went over its projection and was set aside. The workflow counts this step as done and lets *Usage alerts* raise it. |
