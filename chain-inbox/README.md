# Chain inbox: research staged for the chain

Facts wait here, in the chain's form, until a session folds them into `chain/` and `research/STATE.md`. Nothing in this folder is part of the chain yet, and nothing here changes what `STATE.md` says.

## What is here

| Folder | Holds | State |
|---|---|---|
| [2026-12-04-fold7-runs](2026-12-04-fold7-runs/README.md) | The phone's runs of 3–4 December: the heat table, run A, run E with the cooler | Staged; fold in first (the phone's own logs win) |
| [pool](pool/README.md) | The source pool's findings as staged lines (PD IDs), written by `chain prep` from `research/pool/data/` | Staged automatically; each needs reading at its source |
| [2026-12-04-merged-branches](2026-12-04-merged-branches/README.md) | Facts from the branches merged on 4 December | Staged; not checked again at their sources |
| [2026-12-04-queue-12-fold7-heat-fix-link5](2026-12-04-queue-12-fold7-heat-fix-link5/README.md) | The first queue slice: 17 sections of the phone's own runs, read by hand; 12 new lines (HAD), the rest traced to chain and RD lines | Staged; nine lines checked in the stored log |
| [judge](judge/REPORT.md) | The AI judge's verdicts on every staged line, its golden-set scores, its logs, and the stager's state; [judge/log/STATUS.md](judge/log/STATUS.md): every AI job's status, progress, errors and use against its projection, and the usage alerts | Written by the Chain judge workflow |
| [rejected-data](rejected-data/README.md) | Every staged line the judge failed or could not settle, or the audit found a problem in, with its reasons, for a person's review; lines that leave the inbox without a pass stay, dated | Written with the judge's lines after every judge run |

The research itself stays in its own folders. Each of those has a `CHAIN-QUEUE.json`: every section no chain line cites yet, with its file and line, its labels, the chain links it most likely belongs to and a status. `python3 kit/f7.py chain queue` prints the totals; `python3 kit/f7.py chain queue FOLDER --status ready --link 12` prints one slice.

| Status | Meaning | What it needs |
|---|---|---|
| ready | The section holds facts and they carry a label (its own, or its folder's) | Reading, then staging here |
| needs a label | Facts, but nothing says where they come from | The source found in the text or its file, then a label |
| nothing to fold in | A heading over its subsections, contents, sources, a few words | Nothing |

## The job of a preparing agent

A session that prepares research for the chain does this and no more:

1. Take one slice of the queue: one folder and one link, at most 20 sections.
2. Read each section at its `file:line`. For each fact the chain does not already hold (`python3 kit/f7.py chain find WORDS`), write one staged line.
3. Put the lines in a new folder here, `YYYY-MM-DD-queue-FOLDER-linkN/README.md`, in the tables below. Run `python3 kit/f7.py chain index --write` and the tests, then commit and push to the session's branch.

It never edits `chain/`, `research/STATE.md` or a report, never renumbers anything, and never opens a pull request. Folding in is a separate step that the owner starts.

### The form of a staged line

IDs take a prefix of the folder's own (two letters and the kind, such as `QD1`, `QL1`, `QO1`) so they cannot collide with the chain's.

| Table | Columns |
|---|---|
| Data | ID · Data (one fact, with its figure and unit) · Label · Source (the file and its section, as a link) · Belongs to (the link, and the chain lines it adds to or contradicts) |
| Logic | ID · What follows · From (staged or chain IDs) · Belongs to |
| Open items | ID · The missing data · How to get it · Needs · It decides |

Rules for every line:

- **One label**, from the project's set: [F7] this phone's own logs, [F7-other] another person's Fold 7 (saying whose), [8E] another Snapdragon 8 Elite device (not a Fold 7), [other], [doc], [vendor], [report], [inferred], [lead]. A figure not from this phone names the device it came from.
- **Checked or not.** Say whether the line was read again at its outside source (the code, the page) or only in the report. Unchecked lines stay marked so.
- **Contradictions are the point.** When a section disagrees with a chain line, name that line's ID in "Belongs to" and say which is newer.
- **No game material and no personal details**: no account names, serials, signer hashes, dump paths, time zones or local clock times.

## The audit (no AI)

`.github/workflows/chain-prep.yml` runs on GitHub's runners after each source pool run, on every push of research and daily. It runs `python3 kit/f7.py chain prep`: stages the pool here, rewrites every index and queue, and checks every staged line (unique ID, a label, links that open, chain IDs that exist, no personal details). The result is [AUDIT.md](AUDIT.md) and `audit.json`. It commits only those files, never `chain/` or STATE.md. Read the audit before folding anything in.

## The judge and the stager (AI)

`.github/workflows/chain-judge.yml` runs four times a day (every six hours, one of them after Chain prep). Its **stager** takes the next queue slices and writes staged lines for them (`YYYY-MM-DD-queue-FOLDER-linkN/`, IDs with an S prefix), after passing its own gate on 10 sections whose right lines are known. **Order:** the sections marked ready first (the phone's own runs among them first, then the folders with the most ready sections), the sections that need a label after them. **Pace:** 2 slices of 20 sections a run at first, doubling after each run whose slices the judge passed, halving after a failed one, at most 12 (240 sections) a run. Its **judge** then grades every staged data line on four questions (label, one fact, faithful to its source, against the chain), after passing a golden set of 170 lines; its verdicts appear in [AUDIT.md](AUDIT.md) beside the checks above, and its page for the owner is [judge/REPORT.md](judge/REPORT.md). **A pass must hold three times** before it reaches you as a pass: the model passes the line, a second reading passes it again, and the script checks (`kit/f7kit/linechecks.py`: every figure in the source, no unit dropped, no "untested" beside a chain line that records it) find nothing; anything else is "cannot tell", for a person. The judge's gate needs 90 % agreement on each question and 95 % of its passes right, on a test split of 92 of its 170 golden lines; three in ten of the golden lines teach "cannot tell" (at least one in five, in each split, is checked on every run). Neither edits a line, the chain or STATE.md. **Usage:** every AI job (the stager's gate, each slice, the golden set, each folder's grading) has a projection; one that goes over it is stopped and set aside while the others go on, GitHub opens an issue for it (label `usage-alert`) and the run shows red; closing the issue releases it. Status, progress and errors of every job: [judge/log/STATUS.md](judge/log/STATUS.md). Code: `kit/f7kit/judge.py`, `kit/f7kit/stager.py`, `kit/f7kit/linechecks.py`, `kit/f7kit/observe.py`; golden sets: `kit/judge/golden/`.

**What the stager leaves out:** since its prompt s4 the stager lists, for every section, each fact it did not stage and why (plan or advice, already known with the chain line's ID, not about running games, and so on). It is kept in [judge/log/left-out/](judge/log/left-out/README.md): `left-out.jsonl`, never rewritten, and a page per slice, with every reply that failed its check as received. `python3 kit/judge/run.py leftout` writes the pages again.

**For agents:** every staged line is also JSON in [judge/lines/](judge/lines/) (one file per folder, plus `index.json`): its place, text, label, figures and units, source, status (passed, has a fail, needs a person, not graded) and both readings with the script checks. Search it with `python3 kit/judge/run.py find WORDS`. Every file the judge reads or writes has a JSON Schema in `kit/judge/schemas/`; `python3 kit/judge/run.py validate` checks them all, and the workflow commits nothing that fails.

### Slices for Claude sessions

A Claude session can take slices off the same queue, so the stager and the sessions never stage a section twice.

1. One session claims them, on the branch the stager runs from: `python3 kit/judge/run.py claim --claim N` reserves the next N slices (same order as the stager), writes each folder's README with its sections and an ID prefix, and records the claim in `judge/stager.json`. Commit and push that before handing slices out.
2. Each slice goes to one session, which reads every section at its source and fills the Data table in the form above (one fact a line, the label, the source, "Checked"), with the slice's prefix (`SVD1`, `SVD2`, ...), then deletes the "Claimed for a Claude session" paragraph. It edits only its slice's folder: never `judge/`, `chain/`, `research/STATE.md` or a report. A section with nothing new gets "nothing new" in the second table, with the chain or staged lines that already hold its facts.
3. The next judge run picks the lines up ("staged by a Claude session") and grades them like the stager's. A claim with no lines after three days lapses and its sections go back to the queue.

## Checking the form

`python3 kit/f7.py chain index` fails when an index or a queue is out of date; `cd kit/tests && F7_LOG_DIR=/tmp/f7-logs python3 -m unittest` runs it with the other tests. A section leaves the queue when a chain line cites it, so the queue shrinks only when facts are really folded in.
