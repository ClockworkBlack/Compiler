# Chain inbox: research staged for the chain

Facts wait here, in the chain's form, until a session folds them into `chain/` and `research/STATE.md`. Nothing in this folder is part of the chain yet, and nothing here changes what `STATE.md` says.

## What is here

| Folder | Holds | State |
|---|---|---|
| [2026-12-04-fold7-runs](2026-12-04-fold7-runs/README.md) | The phone's runs of 3–4 December: the heat table, run A, run E with the cooler | Folded twice before the merge of 6 Dec: by `chain fold` on 5 Dec into links 5, 7, 9, 10, 11 and 18 (65 lines, [FOLDED.tsv](FOLDED.tsv); RD39, RD40 and RD43 held, [HELD.tsv](HELD.tsv)), and on the other line of work into link 45 (numbered 20 until 6 Dec); [the merge plan](../handoff/2026-12-06-merge/PLAN.md)'s step 3 makes the two one. Kept as their detail |
| [2026-12-05-fold7-reads](2026-12-05-fold7-reads/README.md) | The adb session of 5 December (platform, CPU, GPU files, drivers, zram, heat table) and the first cool-down times | In short in chain link 45 since 5 Dec (numbered 20 until 6 Dec); the lines wait for [the merge plan](../handoff/2026-12-06-merge/PLAN.md)'s ledger (step 4). IDs FRD, FRL and FRO since 6 Dec (E until then: [RENUMBERED.tsv](RENUMBERED.tsv)) |
| [2026-12-06-merged-kit](2026-12-06-merged-kit/kit-lines.md) | The chain's lines on the `f7` kit and the DirectX 12 probe, read again against the kit after the merge of 6 Dec: where the kit moved, a new line (MK IDs) | Folded by `chain fold` on 6 Dec, in two parts, into links 5, 7, 10, 11, 15, 16, 17, 19 and 20 ([FOLDED.tsv](FOLDED.tsv)), with the marks on the lines they overturn; the pointer edits made with them are in the decision files ([first part](../handoff/2026-12-06-merge/kit-lines-decisions.jsonl), [second](../handoff/2026-12-06-merge/kit-lines-decisions-2.jsonl)) |
| [pool](pool/README.md) | The source pool's findings as staged lines (PD IDs), written by `chain prep` from `research/pool/data/` | Staged automatically; each needs reading at its source. [pool/DATES.md](pool/DATES.md) (by hand, 4 Dec) gives each line's own date from the pool's data and what the chain already has: none overturns a chain line, five add to one, seven are three facts written more than once, one is no project; no source could be opened again from the preparing session |
| [2026-12-04-sonnet-max-research-village-encoder](2026-12-04-sonnet-max-research-village-encoder/README.md) | What limits Ocarina's village: the encoder thread, a clock-free GPU cost, a prediction for Keep cave walls off (a separate analysis pass over the 3–4 Dec logs; its script recomputes every number) | Folded by `chain fold` on 5 Dec into links 5, 9, 10, 11 and 20 (22 lines, [FOLDED.tsv](FOLDED.tsv)); SL4 and SC4 held as overruled by KL6 ([HELD.tsv](HELD.tsv)) |
| [2026-12-04-upstream-check-and-fixes](2026-12-04-upstream-check-and-fixes/README.md) | What upstream trackers and source showed on 4 Dec (Banana Native #683/#710/#820, Wine 12.0-rc1, DXVK, GameNative, Mesa, VKD3D-Proton), and the fixes made from them: build 5 (patch 0005 out, PR #710 in), the GameNative report's destination, three kit fixes | Folded by `chain fold` on 5 Dec into links 8, 11–16, 18 and 20 (21 lines, [FOLDED.tsv](FOLDED.tsv)) |
| [2026-12-04-merged-branches](2026-12-04-merged-branches/README.md) | Facts from the branches merged on 4 December | Staged; not checked again at their sources |
| [2026-12-05-expert-measurement-gaps](2026-12-05-expert-measurement-gaps/README.md) | Error bars, the CPU side of the heat budget and measuring on the phone, from report 14 and the 3–4 Dec windows ([derive.py](2026-12-05-expert-measurement-gaps/derive.py)) | Staged; phone lines checked in the logs, outside lines mostly read in the report only |
| [2026-12-05-predictive-models](2026-12-05-predictive-models/README.md) | A fitted frame-time model, a thermal model and a scored record of 52 predictions, from the 3–4 Dec windows ([frame_model.py](2026-12-05-predictive-models/frame_model.py), [thermal_model.py](2026-12-05-predictive-models/thermal_model.py), [predictions.tsv](2026-12-05-predictive-models/predictions.tsv)) | Staged; phone lines checked in the logs; it corrects four lines of the expert pass: compare them first |
| [2026-12-04-queue](2026-12-04-queue/README.md) | Every section the queue listed as ready on 4 December (1,542, 1,075 of them from `expert/`), read and staged in 146 slice files | Staged; each data line says whether it was checked at its source |
| [2026-12-04-queue-labels](2026-12-04-queue-labels/README.md) | Every section the queue still listed after the first batch (913: the 870 marked "needs a label" and 43 that appeared later), read and staged in 123 slice files: each fact traced to where it came from (the stored log, the kit's code, an evidence file's dated quote, a pinned upstream tree) and staged with one label; a fact whose origin cannot be found is a [lead] that says what is missing | Staged; after it the queue listed no section as ready or as needing a label (by 5 Dec, 34 newer ones: `f7 chain queue`). Each data line says whether it was re-read at its origin (`src`, `repo`) or only in its report (633 of 1,345); its README's "What changes" first |
| [2026-12-04-gemini-research](2026-12-04-gemini-research/README.md) | Gemini's two heat reports of 4 Dec, checked claim by claim by seven checkers (129 rows: 38 confirmed, 72 corrected, 6 refuted, 13 unverifiable); only what they established, as GD/GL/GC/GO lines; GX lines are the rejected claims | Staged; the lines that rest on our logs were re-derived from the files |
| [2026-12-04-gemini-research-2](2026-12-04-gemini-research-2/README.md) | Gemini's second round (the SKIN sensor, repeat-run design, one read-only adb sitting), checked by five checkers (142 rows); HD/HL/HC/HO lines, HX rejected | Staged; lines that rest on our logs re-derived from `timeline.tsv` |
| [2026-12-04-gemini-measurement-gaps](2026-12-04-gemini-measurement-gaps/README.md) | Report 14: Gemini's measurement-gaps answer, only the statements its 4 Dec check confirmed (GMD, GML, GMO IDs) | Staged; checked at the sources; fold in after the Fold 7 runs |
| [2026-12-04-queue-12-fold7-heat-fix-link5](2026-12-04-queue-12-fold7-heat-fix-link5/README.md) | The first queue slice by hand: 17 sections of the phone's own runs; 12 new lines (HAD), the rest traced to chain and RD lines; made to seed the stager's golden set | Staged; nine lines checked in the stored log |
| [2026-12-04-queue-12-fold7-heat-fix-link5-2](2026-12-04-queue-12-fold7-heat-fix-link5-2/README.md), [2026-12-04-queue-mesa-link12](2026-12-04-queue-mesa-link12/README.md) | The stager's first two slices (2 and 20 sections; SAD and SBD lines), written by a language model on the judge's branch before it held the hand-staged queue | Staged; unchecked. **Both restate what is staged or held elsewhere** (compared 4 Dec): the 20 `expert/mesa` sections are `expert/mesa/01-tree-build-ci.md`, which `2026-12-04-queue/` staged by hand as WKD1–WKD24 and WLD1–WLD2 (26 lines, each re-read in the pinned Mesa tree); the stager's 130 SBD lines cover the same sections in finer steps, none re-read in the tree, and miss hand-staged facts (no `xmlconfig` on Android, the KGSL compile-only job, `platform-sdk-version`, the `TU_DEBUG` variants of the A750 suite). Two do not stand alone: SBD111 says `Backport-to:` "is not read" (the pinned `bin/pick/core.py` reads it whenever the message has no `Fixes:`; WKD22 has it right) and SBD75 calls the commit that added `hw_jobs` "the pin". SAD1 restates chain line D5.5, and SAD3's missing cool-down time is answered by the runs of 3–4 Dec (QAD26). Fold in from the hand slices; take from these only what the hand slices lack, after reading it at the source. `chain plan` counts all 135 as waiting |
| [AUDIT.md](AUDIT.md), `audit.json` | Every staged line of every folder above, checked by the audit (no AI): its kind, text, labels, source, the links and chain lines it touches, and any fault | Written by `python3 kit/f7.py chain prep` (or `chain audit`); the data file is what `chain plan` reads |
| [PLAN.md](PLAN.md) | The fold-in plan: per link, what waits here, the room its pages have left, the chain lines the staged evidence touches most | Written by `python3 kit/f7.py chain plan --write`; do not edit |
| [STAGED.json](STAGED.json) | Every line of every slice file as data: its text, label, whether checked, its source resolved to a file and section, the links and chain lines it belongs to or contradicts | Written by `python3 kit/f7.py chain inbox --write`; do not edit |
| [judge](judge/REPORT.md) | The AI judge's verdicts on every staged line, its golden-set scores, its logs, and the stager's state; [judge/log/STATUS.md](judge/log/STATUS.md): every AI job's status, progress, errors and use against its projection, and the usage alerts | Written by the Chain judge workflow |
| [rejected-data](rejected-data/README.md) | Every staged line the judge failed or could not settle, or the audit found a problem in, with its reasons, for a person's review; lines that leave the inbox without a pass stay, dated | Written with the judge's lines after every judge run |
| [2026-12-05-fold7-kernel-source](2026-12-05-fold7-kernel-source/README.md) | The Fold 7's own kernel source (a mirror of Samsung's SM-F966U release): the 23-row CPU limiter table, the GPU steps and cooling maps, the limiter's sysfs files (FK IDs) | Staged; read in the source on 5 Dec; mirror not yet matched to Samsung's page |
| [2026-12-05-gemini-b-c-checked](2026-12-05-gemini-b-c-checked/README.md) | Gemini's reports B (DXVK, Turnip, FEX, Banana Native) and C (Android's updatable-driver path), every claim re-read at a pinned commit or tag (BX, BT, BF, BB, BG IDs) | Staged; read at the sources on 5 Dec; unchecked claims left out |
| [2026-12-04-grading](2026-12-04-grading/README.md) | Facts the grading of 4 December read at their sources: the hand-over APK, the licence files, Wine's rule on LLM code, what sets the village frame and the caps, the measured watts, the probe, kit bugs | Staged; fold in with the 3–4 Dec runs, as several correct how those were read |
| [2026-12-05-exam](2026-12-05-exam/README.md) | The exam's second sitting: the graders' 124 fixes to the chain, one line from a grader's note and one found after the sitting (EL34) | Staged; each read at its source by its grader, five again by the session: read the rest again before folding them in, with the 3–4 Dec runs and the grading of 4 Dec, which several restate |
| [2026-12-05-kit-caps](2026-12-05-kit-caps/README.md) | What the kit's start check and log reader do since the CPU pass mark went (5 Dec) | Staged; read in the code and checked by `chain verify` V10. Fold in with GRD5 and GRL3 |
| [2026-12-05-probe-tiles](2026-12-05-probe-tiles/README.md) | The DirectX 12 probe's tile test (5 Dec) and the stop rule that uses it | Staged; read in the code and checked by `chain verify` V15. Not yet run on the phone: replace it by the run's result |
| [2026-12-05-wave-and-battery-tests](2026-12-05-wave-and-battery-tests/README.md) | The probe's wave check (wave operations checked on each driver) and Banana patch 0016 (the battery on the pace line), with `f7 heat log`'s cap sort: desk facts and two open items | Staged; built 5 Dec, nothing run on the phone |
| [2026-12-08-desk](2026-12-08-desk/README.md) | Resume 26's desk lines on the F7 apps' licence and source archives (ITEM11, GNLIC), and GameNative's closed launcher helpers, which refuse to run outside `app.gamenative` (LED, LEL IDs) | Staged 8 Dec; LED1, LED2 and LED4 read again at their sources, LED3 as measured by GNLIC |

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
2. Read each section at its `file:line`. For each fact the chain does not already hold (`python3 kit/f7.py chain find WORDS`: it matches word forms and synonyms, and lists the lines already staged here after the chain's), write one staged line.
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

- **One label**, from the project's set: [F7] this phone's own logs, [F7-other] another person's Fold 7 (saying whose), [8E] another Snapdragon 8 Elite device (not a Fold 7), [other], [doc], [vendor], [report], [inferred], [lead]. A figure not from this phone names the device it came from.
- **Checked or not.** Say whether the line was read again at its outside source (the code, the page) or only in the report. Unchecked lines stay marked so.
- **Contradictions are the point.** When a section disagrees with a chain line, name that line's ID in "Belongs to" and say which is newer.
- **No game material and no personal details**: no account names, serials, signer hashes, dump paths, time zones or local clock times.

## Folding in: the protocol

Folding in is the step that moves a staged line into `chain/` and `research/STATE.md`. The owner starts it; a session does it one link at a time, in this order, and stops at any gate it cannot pass.

1. **Order.** The phone's own logs first (`2026-12-04-fold7-runs`, then the [F7] lines of the Gemini folders and the hand slice), then the merged branches, then the queue's slices link by link in the order of [PLAN.md](PLAN.md), the pool last. Inside a link: the lines that contest a standing chain line first (PLAN.md's last table), then new data, then logic and open items.
2. **Gates, per line.** It is folded in only when all hold: the audit shows no fail on it; it was checked at its source, or the folding session checks it now and says so in the new line's Source cell; its label is the weakest of its parts; the chain line it touches has been compared and the newer evidence wins (a measurement from the phone over any report, a newer report over an older one); the judge's verdict, where there is one, is pass, or the session has read why not and says so in the commit.
3. **Writing it.** A new chain ID from `python3 kit/f7.py chain next LINK`, never a reused or renumbered one; the same Source as the staged line, so the section leaves the queue; a contested line stays and is marked ("Replaced by", "Partly replaced by", "Refined by") on the same line of text, with every line that rests on it re-read (`python3 kit/f7.py chain uses ID`). A page that would pass 56 KB continues on the next page (`python3 kit/f7.py chain page N --write`; `05-heat.2.md`, `05-heat.3.md`, ...; the spine's "Growing The Chain"), and `python3 kit/f7.py chain page --write` then rewrites the first pages' Pages tables; a new topic gets a new link. `research/STATE.md` changes in the same commit when a fact, status, decision or open item moves, within its budget (detail goes onto its topic pages, `research/STATE.<topic>.md`, with the summary in STATE.md changed to match, or to a report); a stale statement corrected anywhere gets a row in `research/STALE-FIXED.md`.
4. **Keeping the trail.** The staged line is deleted from its folder once folded in, and the pair is appended to [FOLDED.tsv](FOLDED.tsv) (`staged ID`, `chain ID`, `date`, `how checked`), so a verdict or a report that names the staged ID still resolves (`chain show RD1` answers with its chain line); a line held back keeps its reason in `HELD.tsv`. [FOLDING.md](FOLDING.md) says how each line is decided and how `python3 kit/f7.py chain fold` writes the decisions, steps 3 and 4 included. Then `python3 kit/f7.py chain index --write`, `chain prep`, `chain inbox --write`, `chain plan --write`, `chain check` and the tests, all green, before the commit.
5. **After a large fold-in** (a link's whole queue, or any line that moves a C line): sit the exam (`chain/exam/`) again for that discipline and record the grade.

Nothing here is folded in yet. The audit, the judge and the plan are read before step 1.

## The audit (no AI)

`.github/workflows/chain-prep.yml` runs on GitHub's runners after each source pool run, on every push of research and daily. It runs `python3 kit/f7.py chain prep`: stages the pool here, rewrites every index and queue, and checks every staged line of every folder (unique ID, a label on data lines, links that open, chain IDs that exist, no personal details; a table whose first column is not `ID` is a list of references to lines defined elsewhere, and each must exist); the evidence checks of `chain verify` (the run logs, the probe, the kit's code, the patch folders) then mark each staged line they read as held or wrong as written. Then `chain inbox --write` and `chain plan --write` rewrite `STAGED.json` and [PLAN.md](PLAN.md). The result is [AUDIT.md](AUDIT.md) and `audit.json`, which holds every line's kind, text, labels, source, links and the chain lines it touches: the one data file over all staged folders. After its commit the run reads the build refs too (`chain verify --refs`); a failure there marks the run. It commits only those files, never `chain/` or STATE.md. Read the audit before folding anything in.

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

- `python3 kit/f7.py chain inbox --check [FILE]`: every ID unique and with its slice's prefix, one label and a Checked word on each data line, every citation opening at its section, every chain ID a real line, every "Staged as" ID defined, the meta block's counts right, no clock times.
- `python3 kit/f7.py chain inbox`: totals by folder, and whether `STAGED.json` is current; `--coverage`: the ready sections no staged line cites yet.
- `python3 kit/f7.py chain index` fails when an index or a queue is out of date; `cd kit/tests && F7_LOG_DIR=/tmp/f7-logs python3 -m unittest` runs both checks with the other tests.

A section leaves the queue when a chain line cites it, so the queue shrinks only when facts are really folded in; until then a staged section shows as `staged`, not `ready`.
