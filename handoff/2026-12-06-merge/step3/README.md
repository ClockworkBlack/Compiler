# Step 3 of the merge: the working files

Step 3 of [the merge plan](../PLAN.md) moves every line of links 21–45 into links 1–20. These are its scripts and the
records they read, kept here so the step can be resumed or checked; the scripts were run from the session's scratch
folder and name it.

| File | What it is |
|---|---|
| `classes.json` | every row of links 21–45 and its class: `staged` (its staged line is still in the inbox), `twin` (the same staged line is already a line of links 1–20), `own` (no staged line), `map`, `held` |
| `origin.json`, `origin.py` | for each row that moves, the staged line it is folded as (else a new `MW` line) |
| `twins.json` | each twin row and the standing line it pairs with |
| `review-out-A.json` … `review-out-G.json` | the reviews (one reviewer a batch): each row's verdict against links 1–20 (`new`, `adds`, `same`, `contests`, `answered`), the link it belongs to and why |
| `review-out-T1.json`, `review-out-T2.json` | the twin reviews: `same`, `ours-adds` (with an edit or a new line proposed), `conflict` |
| `lead.json` | the lead's decisions, each read again at its sources: the contested and answered rows (moved marked "Partly replaced by" or "Answered by"), slips fixed on the way (`fix`, recorded in each line's trail), rows not moved (`drop`, with the reason), edits to standing lines |
| `build.py`, `stage.py` | write the decisions for `chain fold` and stage the own rows as `chain-inbox/2026-12-06-merge-rows/rows.md` (prefix `MW`) and the twins' new lines as `twins.md` there (prefix `MT`); a twin the lead decided on as a row (its pairing was wrong: D45.16) moves like a row |
| `verify-in.json` | the 58 twin proposals (an edit to the standing line or a new line) sent to a second reader, who checks each at its sources (apply, fix or reject) |
| `twinfinal.py`, `twin-lead.json` | after that check: each twin's old ID and the lines that hold it, the edits and new lines to fold, and, in `twin-lead.json`, the lead's reason wherever a twin adds something that is not carried (not at the source, stale, or held out of scope) |
| `twin-final.json`, `twin-edits.jsonl`, `twin-new.json`, `twin-corrects.json`, `verify-out.json` | written by `twinfinal.py` from the second reader's rulings (`verify-out.json`): each twin's lines, the edits to standing lines, the new `MT` lines, and the three edits that correct a standing line (for STALE-FIXED) |
| `step3-decisions.jsonl`, `renumber-plan.json` | what `build.py` wrote: the decisions `chain fold --write` ran (816 folds, 61 helds, 105 edits) and each old ID's plan |
| `stalefix.py` | after the fold and `renumbered.py`: the rows of `research/STALE-FIXED.md` for what the step corrected, their "Now" cells with the new IDs |
| `renumbered.py`, `rewrite.py`, `retire.py`, `rewrite-files.txt` | after the fold: the rows of `chain-inbox/RENUMBERED.tsv`, the rewrite of every old ID to its new line in the files listed (a range that cannot be mapped whole is left as written), and the move of the retired pages with every link to them |
| `quotes.py` | checks a twin review's quoted evidence against its files |
