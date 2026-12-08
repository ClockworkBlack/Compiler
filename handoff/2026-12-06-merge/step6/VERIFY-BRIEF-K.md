# Brief addendum: verifiers of step 7's fixes (groups K01–K23)

Read [VERIFY-BRIEF.md](VERIFY-BRIEF.md) first, then [VERIFY-BRIEF-J29-J47.md](VERIFY-BRIEF-J29-J47.md) (its rules for new lines, outside changes and reads this container cannot repeat apply here); this page changes only what it names.

- **Your edits** are those of the groups your prompt names: `fixout-K<nn>/edits.jsonl`, the fixer's reasons in `fixout-K<nn>/notes.tsv`, any `newlines.tsv`. The fixers worked from [FIX-BRIEF-K.md](FIX-BRIEF-K.md).
- **Holds and nones.** Read each `hold` and `none` row of the groups' notes too: where you can settle a hold, or a `none` is wrong, write the edit you would make as a row of `verdicts.tsv` with `file` = the notes file, `n` = the notes row number counted from 1 after the header, `column` = the cell, `verdict` = `add`, and the full new cell text in `new` plus the exact `old` text in `why`.
- **Do not open** `batch-*`, `plants-*`, `out-*` or `flagged-*` files: the batch rows hold text changed on purpose. Read every line through `python3 kit/f7.py chain show ID`.
- Your folder: `verify-W<nn>/` (W01 for the first pair of groups, ...; W11 for K21–K23). Keep scratch in its `tmp/`.
