# The merge of 6 Dec 2026: one chain from two lineages

**Why.** Two lines of work grew from the same base (`685056e`, 4 Dec) and were never merged:

- **This branch** (`ccr-5756739d-dxf694`): links 20 (the phone's runs and reads of 3–5 Dec), 21 (the branches merged on 4 Dec), 22 (the queue's findings), the queue folds in links 23–44 (written by agents on 5–6 Dec, partly checked), the kit's floor-test work of 5 Dec, and the model evaluation of 6 Dec (`handoff/2026-12-05-queue-fold/MODEL-EVAL.md`).
- **`ccr-ecf8ad58-30ngeg`**, which holds every other branch except the default branch's two automated runs: 1,499 staged lines folded into links 1–20, continuing on pages (`12-turnip-and-driver-loading.2.md`); its own link 20, "Measuring"; the fold tool (`f7 chain fold`, `chain-inbox/FOLDING.md`); STATE.md split into topic pages; the exam re-sat; the audit of 5 Dec; 362 tests.
- **The default branch** `claude/fold7-research` has two automated runs no other branch has: the source pool of 5 Dec and a chain-prep run.

**The owner's rules for this work (6 Dec):**
- Zero errors.
- Fold everything that remains.
- One organised, consistent chain that an AI can read and search.
- Use the measured best model and effort (MODEL-EVAL.md): Opus folds, then two full checks per link, Opus then Sonnet.

## Steps

1. **Before the merge, on this branch:** move this branch's link 20 to the free number 45, with every ID and every citation rewritten (X20.n → X45.n). The other lineage's link 20 keeps its number. No other link number or ID clashes: the trial merge found 34 clashing IDs, all in link 20.
2. **Merge** `ccr-ecf8ad58-30ngeg` and `claude/fold7-research`, and resolve each conflict:
   - Generated files are rebuilt, never hand-merged.
   - Chain rows are merged row by row; where the two sides changed the same row, the source decides.
   - The kit keeps both sides' features, and the tests decide.
3. **One scheme.** Every row of links 21–45 moves into the topic links' pages, as the other lineage does, so each topic's facts sit in one link (revised 6 Dec: links 21 and 22 move too, as they hold facts by the day they came, not by topic, and the other lineage's scheme gives every link a topic):
   - **Through the fold tool.** Each row becomes a decision for `f7 chain fold`, which writes it on its topic link's last page with the next free ID, rewrites the IDs its cells name, writes `FOLDED.tsv` and takes the staged line out of its slice. A row from a staged line is a decision on that line, its cells our row's, minus the trailing staged-ID marker. A row from no staged line (this branch's own logic, conclusions and open items, link 21's facts and link 45's runs and reads) is first staged in its own folder under an unused prefix, then folded the same way.
   - **Twins.** A row whose staged line the other lineage already folded is not copied: its old ID maps to that line (165 rows). Each pair is compared; where our row carries a correction the other lacks, the correction is read at the source and made on the standing line as an edit. A row whose staged line the other lineage held (11) is decided again at its source.
   - **Map rows** (53) are not folded: the lines they mapped cite their own sources. They stay in the retired files.
   - **The record.** Every old ID maps to its new ID in `chain-inbox/RENUMBERED.tsv`, and every citation in the repository is rewritten, except in the handoff records of 5–6 Dec. The emptied files move to `handoff/2026-12-06-merge/retired-links/`, nothing deleted.
   - **Retired numbers.** The chain is links 1–20. The numbers 21–45 are never used again: `chain check` learns them as retired (the next new topic is link 46), and `chain show` of a retired ID names its new line. Since the merge the kit names them (`chain.RETIRED_LINKS`): `chain fold` refuses them and the queue guesses no section into them.
   - **Known errors to settle on the way:** the corrections link 24 found in D45.4, D45.5, S5.1 and S18.16 (QUEUE-FOLD.md). Settled in the merge: run A2's timing (D45.6, L45.2, O45.2: moderate about 50 s and severe about 5 minutes after the save load); L42.8, which named a staged line QSL5 that no slice holds and called the fastmem path unread, is replaced by D26.19 (it was staged as QSO2, so in this step QSO2 maps to D26.19's new line).
   - **The kit's lines.** The merged kit holds this branch's 5 Dec changes, so the other lineage's lines that describe the kit (about 146 rows in links 1–20 name it) describe a kit that no longer exists where the two differ: defaults, what `bench` reads, what voids a verdict, how `ab` and `compare` decide, and line numbers in the kit's files. The merge settled the ones `chain verify` guards (D5.192, D7.50, O9.19, C5.14); every other row is read against the merged code, and each one that moved gets a new line and its mark, or an edit where only a pointer moved. Also: `heat log` still advises a start at 0.70, against C45.1; and `chain fold` cites a staged line written as several parts by every part (D10.57–D10.60 where only D10.57 applies).
4. **Ledger.** Every staged line folded on this branch goes into `chain-inbox/FOLDED.tsv`, and the folded lines leave their slices, as `FOLDING.md` says.
5. **Fold what remains,** with `f7 chain fold`:
   - Opus agents write decision files; dry runs; the lead writes them.
   - The other lineage's phase-2 decisions are reused where a fresh check still passes.
6. **Two full checks (Opus, then Sonnet)** of every line added or changed since the audit of 3 Dec, link page by link page. Each check keeps a row log, and each carries planted errors.
7. **Synthesis:**
   - the marks each fold asked for on earlier lines;
   - STATE.md and its topic pages;
   - STALE-FIXED.md and the README corrections log;
   - the spine;
   - the exam for the changed disciplines.

## Progress

| Step | State | Commit |
|---|---|---|
| 1 | done: link 20 is link 45 (323 IDs in 46 files rewritten; the handoff records of 5–6 Dec keep their old IDs) | see git log |
| 2 | done: both lineages merged; conflicts resolved by the sources, the kit by both sides' features and the tests (375 pass); the lines `chain verify` guards made true of the merged kit; then the default branch's two runs of 5 Dec (the pool's data taken as it ran, the generated files rebuilt) | see git log |
| 2b | in progress: the 421 rows that name the kit read by six checkers against the merged kit; 29 new lines folded with their marks, and 74 edits, in two parts ([kit-lines.md](../../chain-inbox/2026-12-06-merged-kit/kit-lines.md); decisions: [first](kit-lines-decisions.jsonl), [second](kit-lines-decisions-2.jsonl)). An independent check of the 29 lines and 74 edits (Sonnet, with four planted errors) found all four plants, one error (L11.37: `heat wait` judges the GPU level too, as it calls the same `judge`), one wording it could not settle (B15.1, O15.1: which probe version is meant) and one note that said too much (seven open items: "only a vulkaninfo run gives this"). Part 3 ([third](kit-lines-decisions-3.jsonl), 27 edits, each read at the code) corrects those and the queued ones: the six open items restated in full by a new one take "Replaced by" (O7.1, O17.4, O19.7, O20.2, O20.20, O26.1), source pointers in D20.66, D20.69 and O20.2, and D7.51's step-down gap (FPS 07's gap 7, the A/B tools'). D16.58's `git am` claim was tried again by the lead: all six patches apply to `c1dc119` in order. The Opus check of the same lines (the owner's two-check rule; two agents, two planted errors each, all four found) is done, and part 4 ([fourth](kit-lines-decisions-4.jsonl), 57 edits; [4b](kit-lines-decisions-4b.jsonl), 5) applies its findings, each read again at the code: "Replaced" where a new line restates the whole of an old one (D4.36, D10.11, L45.1, C5.26, L7.11, and the builds and settings B5.1, B11.3, S15.4, B20.1, which `chain check` now lets take the mark), the lines resting on them re-grounded, the citations of replaced lines, D2.20, D7.51, D10.132, D11.89, B20.2, O7.3, O20.21 and O12.29, and every standing line that still said adb cannot read the GPU clock (D5.39, D11.12, L7.22, L7.24, L10.16, C5.7, C10.7, and link 2's and link 7's notes). A reader of the 30 findings the checks noted in passing (Opus) read each at its source, and part 5 ([fifth](kit-lines-decisions-5.jsonl), 60 edits and 6 new lines) applies them, each read again by the lead: the phantom-process switch was never read (D17.31 replaced; STATE, ENHANCED.md and report 01 corrected), run E at the 2,000-draw split (D5.196), `scaling_max_freq` reads over adb (D10.134), the doctor's app list (D10.133), the 5 Dec start check's memory (D5.197), the Wilson interval overall only (D20.79), which F7 APK ran 0004 (O16.7, open), and the citations of RD4 trimmed to the part each line rests on. Step 2b is done | see git log |
