# Step 5 of the merge: the working files

Step 5 of [the merge plan](../PLAN.md) folds the staged lines still in `chain-inbox/` (2,787 on 6 Dec, after step 3) into links 1–20.
- **Agents propose.** Opus agents, at their chosen effort, read each staged line at its sources and write a decision file, following [BRIEF.md](BRIEF.md).
- **The lead checks.** The lead reads each proposal's changes to the staged text, and every mark and edit, again at their sources, then folds them with `chain fold --write`.

The scripts were run from the session's scratch folder and name it. They are copied here at each commit.

| File | What it is |
|---|---|
| `BRIEF.md` | the agents' brief |
| `batch-<B>.tsv`, `batches.json` | the batches: each staged line's ID, kind, slice file, line and the link it names; `P` is the pilot (links 1, 4, 9 and 15), and `L05a` … `L19c` are the rest, grouped by the link most of each slice's lines name, a slice never split |
| `out-<B>/decisions.jsonl`, `out-<B>/notes.tsv` | each agent's decisions, written as it goes, in the schema of `chain-inbox/FOLDING.md`, and its notes: the chain lines compared, where the staged text and the source differ, and whether it is sure |
| `gate5.py` | the scripted gate, run on a batch before the lead reads it: the cells and labels, the fact's length, figures and hashes the fold adds that occur in neither its staged text nor its sources (or, for a hash, the clones), ranges across links, IDs of retired links, model names, e-mail addresses, UTC offsets, time-zone names, serials, staged-ID markers, and the marks' and edits' targets |
| `review.py` | the lead's view of a batch: a word diff of each fold against its staged line, label and source changes, marks, edits, and the lines the agent was not sure of |
| `lead-<B>.jsonl` | the lead's overrides, each read again at its sources: a decision replaced, a cell fixed, a label changed, marks dropped or set, an edit dropped or added |
| `merge5.py` | writes `final-<B>.jsonl` (what `chain fold --write` ran) from the agent's decisions and the lead's overrides. A line that names a staged line not yet folded moves to `deferred-<B>.jsonl` and runs with a later batch. |
| `dupcheck.py` | the lead's duplicate check: for each fold, the standing lines that share at least 60 % of its distinctive figures (run against the chain as it stands, after the batches before it are folded) |
| [`TRANCHE-1.md`](TRANCHE-1.md) | tranche 1 (T01–T14, 7 Dec): its result, the lead's changes, what waits, its budget |
| [`CALIBRATION.md`](CALIBRATION.md) | what one plan point costs, 7 Dec: 18.1 usd, a lower bound |
| [`TRANCHE-2.md`](TRANCHE-2.md), `batch-V01.tsv` … `batch-V69.tsv`, `batches-V.json` | tranche 2's plan and its 69 batches (2,325 lines) |
