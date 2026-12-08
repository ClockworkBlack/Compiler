# The fold of the exam's fixes of 8 Dec (resume 25, then resume 26)

The owner, 8 Dec: fold the staged lines with Opus/high writers and separate Opus/high verifiers carrying planted errors; stop at 98 % of the 5-hour window, launch no agent at 95 % or more.

- **What waits:** of the 599 staged lines not folded, 544 were decided "kept staged" on 7 Dec with their reasons (`chain-inbox/HELD.tsv`); only the exam's 55 of 8 Dec (`chain-inbox/2026-12-08-exam/`, EX and EY) are new. This fold is those 55.
- **Wave A, done:** two writers. `out-EX/` (20 fold, 7 held as edits, 11 edits, 19 marks) and `out-EY/` (13 fold, 15 held as edits, 24 edits); each `notes.tsv` says where the staged text was changed and why. The two files dry-run together clean: 33 folded in, 22 already in the chain, 35 edits, 0 problems. `05-heat.md` has about 3 bytes free after them.
- **Next (wave B):** one Opus/high verifier per file, each given a copy with two planted errors (key kept by the lead until scored), reading every decision, edit and mark at its sources; then the lead's `lead-EX.jsonl` / `lead-EY.jsonl` overrides, `merge5.py`, the dry run of both finals together, `chain fold --write`, `chain check`, `chain index --write`, `chain prep`, `chain inbox --write`, `chain plan --write`, the tests, STATE.md (599 → 544 waiting), one commit.
- **Things to check:** EY's added edit of C5.16's status (a third confound, the CPU cap shift; the staged line did not ask for it: the writer was unsure); EXD5 partly replaces D20.72; EXL18/EXL19 go in as builds, EXL19's proof written by the writer ([inferred]).
- Tools: `gate5.py`, `review.py`, `merge5.py`, `dupcheck.py` (step 5's, with paths pointing here).
