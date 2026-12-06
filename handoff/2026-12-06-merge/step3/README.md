# Step 3 of the merge: the working files

Step 3 of [the merge plan](../PLAN.md) moves every line of links 21–45 into links 1–20. These are its scripts and the
records they read, kept here so the step can be resumed or checked; the scripts were run from the session's scratch
folder and name it.

| File | What it is |
|---|---|
| `classes.json` | every row of links 21–45 and its class: `staged` (its staged line is still in the inbox), `twin` (the same staged line is already a line of links 1–20), `own` (no staged line), `map`, `held` |
| `origin.json`, `origin.py` | for each row that moves, the staged line it is folded as (else a new `MW` line) |
| `twins.json` | each twin row and the standing line it pairs with |
| `review-out-B.json` … `review-out-G.json` | the reviews (one reviewer a batch): each row's verdict against links 1–20 (`new`, `adds`, `same`, `contests`, `answered`), the link it belongs to and why |
| `review-out-T1.json`, `review-out-T2.json` | the twin reviews: `same`, `ours-adds` (with an edit or a new line proposed), `conflict` |
| `lead.json` | the lead's decisions, each read again at its sources: the contested and answered rows (moved marked "Partly replaced by" or "Answered by"), slips fixed on the way (`fix`, recorded in each line's trail), rows not moved (`drop`, with the reason), edits to standing lines |
| `build.py`, `stage.py` | write the decisions for `chain fold` and stage the own rows as `chain-inbox/2026-12-06-merge-rows/rows.md` |
| `renumbered.py`, `rewrite.py`, `retire.py` | after the fold: the rows of `chain-inbox/RENUMBERED.tsv`, the rewrite of every old ID to its new line, and the move of the retired pages |
| `quotes.py` | checks a twin review's quoted evidence against its files |
