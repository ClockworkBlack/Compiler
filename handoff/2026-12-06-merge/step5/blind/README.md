# The blind test of the fold's effort: 264 lines, two arms

The owner's decision of 6 Dec: test the fold on Opus at medium and at high effort, blind, on a sample large enough to be clear (240 lines plus 24 more; with no error found in a sample, the true error rate is below about 3 divided by its size, at 95 %).

- `slices/`: frozen copies of 264 staged rows, drawn by script from the lines still staged and not used in the first test: 14 that carry a hold reason, 96 with a `src` check, 96 `report`, 34 `repo`, 16 logic, 8 open items. The rows keep their IDs and their links are written from this folder.
- `batch-B1.tsv` … `batch-B8.tsv`: the 264 lines in 8 batches of 33.
- **The gold** (`gold.jsonl`, in the form `../score.py` documents): written by a fresh session at high effort from each line's sources, and committed before any agent's output is in the repository. Once committed it is not edited: a dispute is written beside it (`gold-disputes.md`) and the score is reported both ways.
- **The arms:** each batch is folded once at medium and once at high effort by agents that see only `../BRIEF.md`, their batch and their own output folder. Their outputs stay outside the repository until the gold is committed, then go to `out-M/` and `out-H/`.
- Some rows were changed on purpose before the copy. Which ones, and how, is in a key kept outside the repository until both arms and the gold are done.
