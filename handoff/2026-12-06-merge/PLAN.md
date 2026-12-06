# The merge of 6 Dec 2026: one chain from two lineages

**Why.** Two lines of work grew from the same base (`685056e`, 4 Dec) and were never merged:

- **This branch** (`ccr-5756739d-dxf694`): links 20 (the phone's runs and reads of 3–5 Dec), 21 (the branches merged on 4 Dec), 22 (the queue's findings), the queue folds in links 23–44 (written by agents on 5–6 Dec, partly checked), the kit's floor-test work of 5 Dec, and the model evaluation of 6 Dec (`handoff/2026-12-05-fold/MODEL-EVAL.md`).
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
3. **One scheme.** Re-home the rows of links 45 (formerly 20) and 23–44 into the topic links' pages, as the other lineage does, so each topic's facts sit in one link:
   - A row whose staged line the other lineage already folded is not copied; its old ID maps to that twin.
   - Every old ID maps to its new ID in `chain-inbox/RENUMBERED.tsv`, and every citation in the repository is rewritten.
   - Links 21 and 22 keep their numbers. So the chain is links 1–22, and the numbers 23–45 are never used again.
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
| 2 | under way | |
