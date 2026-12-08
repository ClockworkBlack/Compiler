# KIT2: STATE edits proposed for the orchestrator (not applied)

The brief keeps `research/STATE*.md` for the orchestrator. Apply these with the chain edits in `decisions.jsonl`, in one commit; `chain verify` V30 fails until the first one is in (the kit has 394 tests since commit `5cb5301b`).

1. `research/STATE.fixes.md`, the **Kit** paragraph:
   - old: `386 tests pass (59 check the chain;`
   - new: `394 tests pass (59 check the chain;`
   - and add at its end: `Changed on 8 Dec (commit `5cb5301b`): `f7 heat log` advises a start at headroom 0.55, heat check's constant, and still judges a log's start warm only past 0.70; `f7 ab` runs A B B A B A A B by default, `--shuffle` a random order (chain D5.192, D7.50; V10, V12).`
2. `research/STATE.md`, open item 1:
   - old: `start at 0.55, `f7 heat check`'s mark since the merge, though `f7 heat log` still advises 0.70 (chain C5.29, D5.192)`
   - new: `start at 0.55, the mark `f7 heat check` uses and, since 8 Dec, `f7 heat log` advises (chain C5.29, D5.192)`
3. `research/STATE.md`, "Start cool, every session":
   - old: `since the merge of 6 Dec `f7 ab` runs four an arm by default and names no winner with fewer, but in the order A B A B unless `--shuffle` (chain L20.41, L7.41, D7.50)`
   - new: ``f7 ab` runs four an arm by default, names no winner with fewer and, since 8 Dec, runs them A B B A B A A B, or in a random order with `--shuffle` (chain L20.41, L7.41, D7.50)`
4. `research/STALE-FIXED.md`: a row each for 2 and 3 (the old statements were true of the kit until commit `5cb5301b`).

Left as they are: `research/STATE.open-items.md` item 1 names "`f7 heat log`'s 0.70" as one of the four marks, which is still its judging mark (C5.27 decides that).
