# Brief addendum: step 7, the second full check (the Sonnet pass)

Read [BRIEF.md](BRIEF.md) first; this page changes only what it names.

- **What is checked.** Every chain line new or changed since the audit commit `ffb36b84`, as it stands now, after step 6's corrections: 4,924 lines ([lines-since-audit-S.json](lines-since-audit-S.json), recomputed on 7 Dec; [tools/build_batches_s.py](tools/build_batches_s.py) builds the batches). This is a second, independent check: the first one's verdicts must not steer yours.
- **Your batch** is `batch-S<wave>-<nn>.tsv` in this folder; your output folder is `out-S<wave>-<nn>/` (rows.tsv as BRIEF.md says; scratch in its `tmp/`).
- **Do not open** any file of the first check or its fixes: `batch-W*`, `out-W*`, `flagged-*`, `plants-*`, `WAVE-*`, `W1-*` to `W4-*`, `fix-*`, `fixout-*`, `verify-*`, nor another agent's `out-S*` folder. They hold earlier verdicts and, in the batch files, rows that are wrong on purpose.
- **Never compare a batch row with the chain page's copy** (no diff, no grep of the row's text in `chain/`): it shows the planted rows without checking anything. Read each row's sources; open a chain line only through `f7 chain show` for the lines a row rests on or names.
- **Search only where the sources are** (`research/`, `kit/`, `expert/`, `banana/`, the trees; the chain through `f7 chain`): exclude `handoff/` and `chain-inbox/` from every recursive grep (`grep -r --exclude-dir=handoff --exclude-dir=chain-inbox`), as they hold other agents' batches and verdicts.
- **Planted errors.** Your batch, like the first check's, carries rows changed on purpose. Judge every row at its sources; a figure that differs from its source is `wrong` whatever the chain page now says.
- **The trees** are at the pins in `~/.cache/expert-src/{mesa,dxvk,fex,dolphin}` (`expert/pins.json`). Read-only.
