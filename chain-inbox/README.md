# Chain inbox: research staged for the chain

Facts wait here, in the chain's form, until a session folds them into `chain/` and `research/STATE.md`. Nothing in this folder is part of the chain yet, and nothing here changes what `STATE.md` says.

## What is here

| Folder | Holds | State |
|---|---|---|
| [2026-12-04-fold7-runs](2026-12-04-fold7-runs/README.md) | The phone's runs of 3–4 December: the heat table, run A, run E with the cooler | Staged; fold in first (the phone's own logs win) |
| [pool](pool/README.md) | The source pool's findings as staged lines (PD IDs), written by `chain prep` from `research/pool/data/` | Staged automatically; each needs reading at its source |
| [2026-12-04-merged-branches](2026-12-04-merged-branches/README.md) | Facts from the branches merged on 4 December | Staged; not checked again at their sources |
| [2026-12-04-queue](2026-12-04-queue/README.md) | Every section the queue listed as ready on 4 December (1,542, 1,075 of them from `expert/`), read and staged in 146 slice files | Staged; each data line says whether it was checked at its source |
| [STAGED.json](STAGED.json) | Every line of every slice file as data: its text, label, whether checked, its source resolved to a file and section, the links and chain lines it belongs to or contradicts | Written by `python3 kit/f7.py chain inbox --write`; do not edit |
| [2026-12-04-queue-12-fold7-heat-fix-link5](2026-12-04-queue-12-fold7-heat-fix-link5/README.md) | The first queue slice: 17 sections of the phone's own runs, read by hand; 12 new lines (HAD), the rest traced to chain and RD lines | Staged; nine lines checked in the stored log |
| [judge](judge/REPORT.md) | The AI judge's verdicts on every staged line, its golden-set scores, its logs, and the stager's state | Written by the Chain judge workflow |

The research itself stays in its own folders. Each of those has a `CHAIN-QUEUE.json`: every section no chain line cites yet, with its file and line, its labels, the chain links it most likely belongs to and a status. `python3 kit/f7.py chain queue` prints the totals; `python3 kit/f7.py chain queue FOLDER --status ready --link 12` prints one slice.

| Status | Meaning | What it needs |
|---|---|---|
| ready | The section holds facts and they carry a label (its own, or its folder's) | Reading, then staging here |
| staged | A staged line here cites the section (`staged_as` names the lines) | Folding in |
| needs a label | Facts, but nothing says where they come from | The source found in the text or its file, then a label |
| nothing to fold in | A heading over its subsections, contents, sources, a few words | Nothing |

## The job of a preparing agent

A session that prepares research for the chain does this and no more:

1. Take one slice of the queue: one folder and one link, at most 20 sections.
2. Read each section at its `file:line`. For each fact the chain does not already hold (`python3 kit/f7.py chain find WORDS`), write one staged line.
3. Put the lines in one slice file, `YYYY-MM-DD-queue/FOLDER-linkN[-NN].md` (the folder's slashes as dashes), in the form below; a new batch on another day gets its own dated folder. Run `python3 kit/f7.py chain inbox --check FILE` until it passes, then `python3 kit/f7.py chain inbox --write`, `python3 kit/f7.py chain index --write` and the tests, then commit and push to the session's branch.

It never edits `chain/`, `research/STATE.md` or a report, never renumbers anything, and never opens a pull request. Folding in is a separate step that the owner starts.

### The form of a staged line

IDs take a prefix of the slice's own (two capitals, then the kind and a number, such as `QAD1`, `QAL1`, `QAO1`) so they cannot collide with the chain's or another slice's. The older folders use one letter (`MD1`, `RD1`).

A slice file opens with a meta block that the tool reads:

```markdown
# <source folder>, link <N>: <what the slice covers>

> **Slice:** `<file name without .md>` · **Prefix:** `<PP>` · **Sections:** <n> · **Prepared:** <date> · **Checked at the source:** <k> of <m> data lines (marked `src` or `repo`)
```

then a few plain sentences (the most important finding first) and these tables, with these column names in this order:

| Table | Columns |
|---|---|
| Sections read | Section (the heading) · Source (a citation, below) · Staged as (the IDs, or "nothing new: why") · Already in the chain (chain IDs, or —) |
| Data | ID · Data (one fact, with its figure and unit, standing alone) · Label · Checked (`src`, `repo` or `report`) · Source (a citation) · Belongs to (the link, and the chain lines it adds to or contradicts) |
| Logic | ID · What follows · From (staged or chain IDs) · Belongs to |
| Open items | ID · The missing data · How to get it · Needs · It decides |

and last a section "Corrections found": where a report says what its source contradicts (or "None.").

**A citation** is a link from the slice file to the report, then the section, exactly as a chain line cites one: `[expert/mesa/05](../../expert/mesa/05-turnip-architecture.md), section 3` for a numbered heading, `, "Pitfalls"` (the heading's words, in straight quotes) for one without a number. The index then marks the section `staged`, and a chain line can take the same citation when the fact is folded in.

**Checked**: `src` re-read in the pinned upstream source (`expert/pins.json`, fetched with `expert/tools/fetch_sources.sh`) by the session that staged it; `repo` re-read in another file of this repository (a log, a manifest, a patch); `report` only read in the report.

Rules for every line:

- **One label**, from the project's set: [F7] this phone's own logs, [8E] another Snapdragon 8 Elite device, [other], [doc], [vendor], [report], [inferred], [lead]. A figure not from this phone names the device it came from.
- **Checked or not.** Say whether the line was read again at its outside source (the code, the page) or only in the report. Unchecked lines stay marked so.
- **Contradictions are the point.** When a section disagrees with a chain line, name that line's ID in "Belongs to" and say which is newer.
- **No game material and no personal details**: no account names, serials, signer hashes, dump paths, time zones or local clock times.

## The audit (no AI)

`.github/workflows/chain-prep.yml` runs on GitHub's runners after each source pool run, on every push of research and daily. It runs `python3 kit/f7.py chain prep`: stages the pool here, rewrites every index and queue, and checks every staged line (unique ID, a label, links that open, chain IDs that exist, no personal details). The result is [AUDIT.md](AUDIT.md) and `audit.json`. It commits only those files, never `chain/` or STATE.md. Read the audit before folding anything in.

## The judge and the stager (AI)

`.github/workflows/chain-judge.yml` runs four times a day (every six hours, one of them after Chain prep). Its **stager** takes the next queue slices and writes staged lines for them (`YYYY-MM-DD-queue-FOLDER-linkN/`, IDs with an S prefix), after passing its own gate on 10 sections whose right lines are known. **Order:** the sections marked ready first (the phone's own runs among them first, then the folders with the most ready sections), the sections that need a label after them. **Pace:** 2 slices of 20 sections a run at first, doubling after each run whose slices the judge passed, halving after a failed one, at most 12 (240 sections) a run. Its **judge** then grades every staged data line on four questions (label, one fact, faithful to its source, against the chain), after passing a golden set of 75 lines; its verdicts appear in [AUDIT.md](AUDIT.md) beside the checks above, and its page for the owner is [judge/REPORT.md](judge/REPORT.md). Neither edits a line, the chain or STATE.md. Code: `kit/f7kit/judge.py`, `kit/f7kit/stager.py`; golden sets: `kit/judge/golden/`.

### Slices for Claude sessions

A Claude session can take slices off the same queue, so the stager and the sessions never stage a section twice.

1. One session claims them, on the branch the stager runs from: `python3 kit/judge/run.py claim --claim N` reserves the next N slices (same order as the stager), writes each folder's README with its sections and an ID prefix, and records the claim in `judge/stager.json`. Commit and push that before handing slices out.
2. Each slice goes to one session, which reads every section at its source and fills the Data table in the form above (one fact a line, the label, the source, "Checked"), with the slice's prefix (`SVD1`, `SVD2`, ...), then deletes the "Claimed for a Claude session" paragraph. It edits only its slice's folder: never `judge/`, `chain/`, `research/STATE.md` or a report. A section with nothing new gets "nothing new" in the second table, with the chain or staged lines that already hold its facts.
3. The next judge run picks the lines up ("staged by a Claude session") and grades them like the stager's. A claim with no lines after three days lapses and its sections go back to the queue.

## Checking the form

- `python3 kit/f7.py chain inbox --check [FILE]`: every ID unique and with its slice's prefix, one label and a Checked word on each data line, every citation opening at its section, every chain ID a real line, every "Staged as" ID defined, the meta block's counts right, no clock times.
- `python3 kit/f7.py chain inbox`: totals by folder, and whether `STAGED.json` is current; `--coverage`: the ready sections no staged line cites yet.
- `python3 kit/f7.py chain index` fails when an index or a queue is out of date; `cd kit/tests && F7_LOG_DIR=/tmp/f7-logs python3 -m unittest` runs both checks with the other tests.

A section leaves the queue when a chain line cites it, so the queue shrinks only when facts are really folded in; until then a staged section shows as `staged`, not `ready`.
