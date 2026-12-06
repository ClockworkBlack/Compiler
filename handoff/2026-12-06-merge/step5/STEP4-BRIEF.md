# Step 4 of the model test: the lead's gold check (for a fresh Opus session at high effort)

The owner asked for this step to run in a fresh Opus session at high effort (`/model opus`, then `/effort high`), started from the handoff, because this session's context is large and each request in it costs about six times a fresh one. The owner's rules are in [../context/decisions.md](../context/decisions.md) and `../PLAN.md`; `CLAUDE.md` loads the project's.

## What was done

Two agents, one on Opus and one on Sonnet (both at medium effort, this environment's default: measured in the usage logs), folded the same 40 staged lines with [BRIEF.md](BRIEF.md): `batch-S.tsv` lists them, in 36 real lines (12 with a `src` check, 8 `report`, 4 `repo`, 6 that carry a hold reason from an earlier session, 4 logic, 2 open items) and 4 planted lines, `ZPD1` to `ZPD4`, in `sample/planted-rows.md`: real staged rows with one figure, version, unit or label changed on purpose. Their outputs are in `out-SO/` (Opus) and `out-SS/` (Sonnet): `decisions.jsonl` and `notes.tsv`. The planted lines' key is `sample-key.json`: the real line each came from, the change made, and its original text.

## What to do

0. **Fetch the upstream trees first:** `expert/tools/fetch_sources.sh ~/.cache/expert-src` (pinned to `expert/pins.json`; it writes nothing into the repository, about 1 GB). The `src` lines are checked there, not in the report alone. Run it again before step 5's agents start.
1. **Read every one of the 40 lines at its sources yourself**, without reading the agents' decisions first: the staged row in its slice file, its cited section, and the chain lines it compares with (`python3 kit/f7.py chain find WORDS`, `show ID`). For a `src` line read the upstream clone, as BRIEF.md says (the clones are not in the repository; step 0 fetches them to `~/.cache/expert-src`; if one is still missing, check the line in the report and say "report only"; clone nothing else). For each line write the gold decision as a line of `gold-S.jsonl`, in the form `score.py` documents: the action, the chain line it is held as, the label, the strings the fact must contain and must not contain, and whether it is planted. Where the staged text is wrong, the gold is the source's version.
2. **Run** `python3 handoff/2026-12-06-merge/step5/score.py handoff/2026-12-06-merge/step5/out-SO handoff/2026-12-06-merge/step5/out-SS`, and `python3 handoff/2026-12-06-merge/step5/gate5.py` on each output folder.
3. **Read the two agents' decisions for the lines where they differ from the gold or from each other**, and say which model is wrong and why. The score counts only what the gold can test by string; judge the rest (a mark that is missing or wrong, a source cell, a label, a fact that joins two facts) by reading.
4. **Write the result** to `checks/step-4.txt` in `../tbr-step5/handoff/`, and a table for the owner: per model, the lines decided, wrong actions, facts that are wrong or incomplete, wrong labels, planted lines caught, and each model's tokens (from `python3 /root/.claude/skills/token-budget-runner/scripts/token_counter.py --since 3h --by model --cost`, read once when both agents are done, MEASURED). Say what each error would have cost had it been folded.
5. **Do not fold anything, and start no other agent.** Stop and show the owner the table. The owner decides the routing for the other 2,751 lines from it (Opus for all, Opus for some lines and Sonnet for the rest, or another split).
6. Commit and push to `ccr-5756739d-dxf694` with the session's trailers (`gold-S.jsonl`, the score output, `checks/step-4.txt`, the ledger line).

## Rules that still hold

The repository is public: no personal details, no time zones, no model names in files (the folder names `out-SO` and `out-SS` are the exception: they name the runs; write "the first agent" and "the second agent" in prose). No edits under `banana/`. Push only to the branch above, open no pull request, never rewrite history.
