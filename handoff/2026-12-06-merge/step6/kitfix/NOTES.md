# Kit fix: `chain fold`'s ID rewriting and cell spaces

The two faults of `kit/f7kit/fold.py` found in step 6 ([WAVE-4](../WAVE-4.md), "The fixes, first part" and "third part"). The fix is [kit.patch](kit.patch), a unified diff against the repository's `kit/` (two files: `kit/f7kit/fold.py`, `kit/tests/test_fold.py`); `git apply --check kit.patch` passes from the repository's root, and applying it to a clean copy of `kit/` gives exactly the files in `tree/kit/`. Nothing outside this folder was changed.

## 1. `resolve()` rewrote names that only look like staged IDs

**Fault.** `resolve()` turned every word of a staged ID's shape into a chain ID when it was a staged line or any line in `FOLDED.tsv`, in every cell, mark note and edit. `MD5` (a staged ID folded as D18.85 on 5 Dec) in "an MD5" became "an D18.85" (D14.412); a check named `SL6` (folded as L10.31) would have become L10.31.

**What FOLDING.md says.** Two of its rules apply:
- "What counts as a staged ID": a word of the shape counts only if it is a staged or folded line's ID. The old code did exactly this. The rule exists to keep names such as CRC32 and ARM64 from being read as IDs. It does not say that every folded ID found anywhere must be rewritten, and that wider reading is what caused the fault.
- "From / Rests on / It decides name chain IDs or staged IDs; the tool writes the chain ID each staged one became." This one requires rewriting in those cells, including staged IDs folded in an earlier run.

So the fix follows FOLDING.md for the ID cells and narrows only free text, as the brief asks:
- **`ID_COLUMNS`** = `from`, `rests on` (`chain.GROUND_COLUMNS`) and `it decides`. In these cells every staged or folded ID becomes its chain ID, as before.
- **Everywhere else** (fact, source, label, therefore, a mark's note, an edit of any other column), a staged-shaped word is rewritten only if this run's decisions name it. A decision names it when it is a decision's `staged` or a held decision's `same_as`, or when it appears in one of the ID cells (a fold's cell, or an edit's `new` for that column). So "As RD9 shows" in a Therefore cell still becomes "As D1.1 shows" when the line's From names RD9. "An MD5" stays as written unless some decision in the run names MD5.
- An edit's `old` and `new` are resolved by the edit's own column, so `old` still matches the cell's current text.
- **Unchanged:** the hold-back check. A fold whose text names a line that is still staged and not folded in this run is held back as before. This is the existing test `test_words_shaped_like_staged_ids_are_not_staged_ids`, and FOLDING.md's "A line that names a staged line which is not folded is held back by the tool". Only lines already folded in earlier runs are left alone in free text.

**FOLDING.md is not changed** (the brief allowed changes to `kit/` only). When the patch goes in, add one sentence to its "What counts as a staged ID": "In From, Rests on and It decides every such ID becomes its chain ID; in other cells, notes and edits only one this run's decisions name (a decision's staged line or same_as, or an ID in one of those three cells), so an earlier fold's ID used as a word (an MD5, a check named SL6) stays as written."

**Effect on earlier decision files (ESTIMATED).** I read every decision file in the repository, one file at a time; a real run can join several files, so this overstates what changes. Free-text uses of IDs folded in earlier runs: 229. Of these, 179 would still be rewritten because an ID cell names them, and 50 would now stay as written. The 50 are mostly Source cells that cite a staged row beside its slice link (for example "data.md, RD36"; `FOLDED.tsv` still resolves those), and the five known faults (MD5, SL6, KXD4, ED54, GRL3). A decider who wants such a word rewritten names its chain ID, or names the staged ID in the line's From.

## 2. `cell_text()` collapsed spaces inside backticks

**Why the collapse is there.** A table row is one line, so a cell cannot hold a line break. Decisions also carry wrapped or padded JSON text, which must become one tidy row. `set_cell()` uses `cell_text()` too, so every mark or edit rewrote the whole cell and collapsed spaces in text that was already in the chain.

**Fix.** Outside code spans, runs of white space still become one space and the cell is trimmed. Inside a code span (a run of backticks, its text, the same run again; double-backtick spans and a lone backtick are handled, and an escaped `` \` `` does not open one) spaces are kept as written. Only a line break inside a span becomes a space, which is how Markdown reads a code span. Pipes are escaped everywhere, as before, because GFM tables need `\|` even inside code. So `` `Driver   : Turnip` `` and `` `[  PASSED  ] 3 tests.` `` are kept, in new rows and through later marks and edits.

## Tests

Two tests were added to `kit/tests/test_fold.py`, in the style of the existing ones (the `tree()` fixture, `run()`, then reading the chain back):
- `test_only_ids_the_decisions_name_are_rewritten`: `FOLDED.tsv` holds MD5, SL6 and RD9. A fact with "An MD5" and a source with "check SL6" stay as written. A From cell "TTD1, RD9" becomes "D1.6, D1.1". A Therefore cell "As RD9 and TTD1 show" is rewritten, because the From names both. An edit of a Therefore cell keeps "MD5", and an edit of a From cell rewrites RD9. `chain check` stays clean.
- `test_text_in_backticks_keeps_its_spaces`: calls `cell_text()` directly (spans, pipes, line breaks, a lone backtick, double-backtick spans). Then a fold and an edit keep `` `Driver   : Turnip` `` and `` `[  PASSED  ]` ``, and a later "Refined by" mark rewrites the cell without collapsing them.

**Results** (MEASURED, run in `tree/kit/tests` with `F7_LOG_DIR=/tmp/f7-logs python3 -m unittest`):
- Before any change, the copy and the real repository each ran 376 tests, all OK.
- With only the tests added, `test_fold` ran 11 tests with 2 failures, one for each fault:
  - "An D1.5 of the log" where "An MD5 of the log" was expected;
  - `` `Driver : Turnip` `` where `` `Driver   : Turnip` `` was expected.
- After the fix, `test_fold` ran 11 tests, all OK.
- The whole suite ran 378 tests: 377 pass, 1 fails. The failure is `test_verify`'s check V30, which compares the number of kit tests with `research/STATE.fixes.md`. That file says "376 tests pass (58 check the chain)", and the suite now has 378 (the chain count is still 58, as `test_fold` is not among those counted). This is expected, and the fix is outside `kit/`. In the commit that applies the patch, change `research/STATE.fixes.md` line 24 to "378 tests pass (58 check the chain)". Nothing else failed.

**How the copy's tests read the repository.** The kit finds the repository root as `Path(__file__).parents[2]` (`chain.REPO_DIR`, `verify.REPO`, `inbox`, `test_chain.CHAIN`, `test_judge.ROOT`, ...). So `tree/` held the copied `kit/` beside symlinks to the real root's other top-level entries (`.github`, `.gitignore`, `CLAUDE.md`, `README.md`, `audit`, `banana`, `chain`, `chain-inbox`, `expert`, `handoff`, `research`). The copy's code was imported, and the real repository was read for data, without changing any code. The `handoff` symlink is needed because slice files cite `handoff/...` pages. It makes a loop, so the symlinks were removed after the runs and `tree/` holds only `kit/`. To run the tests again, from `tree/`: `for e in .github .gitignore CLAUDE.md README.md audit banana chain chain-inbox expert handoff research; do ln -s /home/user/Compiler/$e $e; done`. Remove the links afterwards.
