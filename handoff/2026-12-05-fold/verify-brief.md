# Brief: check one newly folded chain link line by line

Repository: /home/user/Compiler. Read `CLAUDE.md` and `chain/README.md` first. Another agent has just folded staged lines into ONE chain link (named in your task). You are the second reader: your job is to make sure every row in that link is true to its source, before it is committed.

**Check EVERY row, all of them, whatever else your task names. Items your task flags are in addition to the full check, never instead of it. Do not report until every row is done.**

**Upstream clones you can read:** the folder your task names (`expert-src/` in the lead's scratchpad) holds git clones of dolphin, dxvk, fex and mesa at the pins in `expert/pins.json` (read-only: use git log, git show, git tag --contains, grep; never fetch, checkout or edit). Check a commit hash, date, tag or code claim there when the report alone does not settle it.

**Model and effort (the owner's decision, 6 Dec: zero errors; `MODEL-EVAL.md`):** every folded link gets two full checks, Opus first and then Sonnet, both at default effort. The second checker reads the link as the first left it.

For every row of your link:
1. **Data rows:** open the Source cell's file at the cited section and confirm every number, date, version, commit hash, name, menu path and quantity in the Fact. Where an upstream repository or page is the source (a commit, tag or code line), the report or expert note cited must say it; you need not go online. Confirm the label fits ([F7] only for the owner's own Fold 7 logs or runs; [inferred] for arithmetic or reasoning).
2. **Logic rows:** the From IDs exist (`python3 kit/f7.py chain show ID`) and the Therefore follows from them without adding facts they do not hold.
3. **Open items:** "It decides" names real IDs; "We expect" is grounded.
4. **Duplicates:** search links 1–44, the other queue links included (`python3 kit/f7.py chain find WORDS`) for each data row; a row that only restates an existing line is a duplicate.
5. **Map rows:** their Read cells open (`chain check` tells you).

**Never cut a detail only because you cannot confirm it** (for example a note that something was confirmed against a clone): flag it in your report with what you tried. Cut or correct only what a source contradicts, or a claim no source makes.

Fix what is wrong, in place, in that link file only: correct a cell; or, for a row that is a duplicate or that the source does not support, delete the row, remove its ID wherever your link names it, and update the slice notes (`> **Folded into the chain ...`) in the slice files your link's rows cite by staged ID, so they say what became of it. Never edit other links, `chain/README.md`, STATE.md or reports; do not commit. Do not run `chain index --write` or `chain inbox --write`. Run `python3 kit/f7.py chain check` when done; fix every problem in your link and ignore problems in other links (agents are editing them in parallel).

Report (under 250 words): rows checked; rows correct as written; rows fixed (ID and what changed); rows removed (ID and why); anything you could not verify and left, with why.
