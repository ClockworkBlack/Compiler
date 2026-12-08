# research/pool, no link: how the source pool is switched on, kept and changed

> **Slice:** `research-pool-nolink` · **Prefix:** `NR` · **Sections:** 3 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 3 of 4 data lines (marked `src` or `repo`)

These sections describe the repository's own source-watching tool, not the phone or a game, so no line belongs to a chain link. Three of its facts were re-read in the tool's own files: the daily run waits for a repository variable and runs on the cron `41 9 * * *` (UTC), the digest keeps 45 days, and every push that touches the tool or its registry runs its tests. GitHub's request limits are only as the README and the workflow's comment give them. The "Change what it reads" section is instructions only.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| Turn it on (once) | [pool/README](../../research/pool/README.md), "Turn it on (once)" | NRD1, NRD2 (the merge of the branch is done: STATE, Housekeeping) | — |
| Folders | [pool/README](../../research/pool/README.md), "Folders" | NRD3 (the folders themselves are a table of contents) | — |
| Change what it reads | [pool/README](../../research/pool/README.md), "Change what it reads" | NRD4 (the rest is instructions: method only) | — |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| NRD1 | The source pool's scheduled run happens only when the repository variable `POOL_ENABLED` is `true` (or on a manual run), on the cron `41 9 * * *`, which is daily in UTC (`.github/workflows/source-pool.yml`, lines 17 and 103, read 4 Dec 2026) | [doc] | repo | [pool/README](../../research/pool/README.md), "Turn it on (once)" | no link: the repository's own tool; `data/state.json` shows a run on 4 Dec 2026, so it has run |
| NRD2 | GitHub answers 1,000 requests an hour for the workflow's own token and 5,000 for a fine-grained token, so without the optional secret `POOL_GITHUB_TOKEN` the pool's first full read may take two days (the README and the workflow's comment; GitHub's limits not re-read) | [doc] | report | [pool/README](../../research/pool/README.md), "Turn it on (once)" | no link: the repository's own tool |
| NRD3 | The pool's DIGEST.md keeps 45 days, after which entries move to `history/`; project pages show 30 days of merges and issues, and `news/` keeps 6 months (`research/pool/registry/settings.yaml` `keep`, and the defaults in `kit/pool/sourcepool/registry.py` line 37) | [doc] | repo | [pool/README](../../research/pool/README.md), "Folders" | no link: the repository's own tool; a change older than 45 days is found in `history/`, not the digest |
| NRD4 | Every push that changes `kit/pool/`, `research/pool/registry/` or the pool's workflow runs the pool's offline tests and a small live check that commits nothing (`.github/workflows/source-pool.yml`, comment at line 12 and the path filters at lines 32 and 34) | [doc] | repo | [pool/README](../../research/pool/README.md), "Change what it reads" | no link: the repository's own tool |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|

## Corrections found

None.
