# The gold for the blind test (for fresh sessions at high effort)

Read [README.md](README.md) first: the test's rules. Both arms' agents are running in another session; their outputs are outside the repository. **Do not look for them**, and do not read `../out-SO/`, `../out-SS/` or `../gold-S.jsonl` (the first test).

## What to do

1. Run `expert/tools/fetch_sources.sh ~/.cache/expert-src` first, so every `src` line can be read in the upstream trees at the pins.
2. Take the batches in order, `batch-B1.tsv` to `batch-B8.tsv` (33 lines each). A session that does all eight grows large and costly, so do **two batches a session** at most: commit and push after each batch, then stop, and a new session takes the next two. A session starts by reading `gold.jsonl`: a line already there is done.
3. For each line, read the row in its file under `slices/`, then its cited source (the upstream tree for a `src` line, the repository file for a `repo` line, the report section otherwise) and the chain lines it compares with (`python3 kit/f7.py chain find WORDS`, `show ID`). Follow the gates of `chain-inbox/FOLDING.md` and the per-line steps of `../BRIEF.md`.
4. Append one line to `gold.jsonl` in the form `../score.py` documents: `id`, `action` (fold, held or hold), `same_as` for a held line, `label` for a folded data line, `must` (the figures, names, dates and units the fact must hold, as the source writes them), `must_not` (what it must not hold: any figure, date, unit or sense in the row that the source contradicts), and `note` (where you read it, and what differs from the row). Some rows were changed on purpose, and others are wrong as staged: the gold is always the source's version. Do not mark a row as planted: say only what the source says.
5. Scope: a line that an earlier session held as out of scope (`chain-inbox/HELD.tsv`) is `hold` unless its reason no longer stands. For any other line you would hold as out of scope, say so in `note`, so the owner can rule on scope once.
6. When all eight batches are done: commit, push to `ccr-5756739d-dxf694`, and tell the owner. The gold is then frozen: no later edit. Fold nothing and start no agent.

## Rules

The repository is public: no personal details, no time zones, no model names in files. Push only to the branch above; no pull request; never rewrite history; no edits under `banana/`.
