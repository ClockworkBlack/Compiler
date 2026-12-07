# HANDOFF Fold the remaining staged lines into the chain (merge step 5), tranche 2 after wave 3, 2026-12-07T05:05Z | ROOT /home/user/Compiler/handoff/2026-12-06-merge/tbr-step5

## Original request
handoff/context/request.md (verbatim); the whole merge's request and the owner's decisions are in handoff/2026-12-06-merge/context/ in the repository.

## Decisions and constraints
handoff/context/decisions.md (verbatim). In short:
- Tranche 2 budget: the whole queue, about 28 plan points (calibrated at 18.1 usd a point, a lower bound; handoff/2026-12-06-merge/step5/CALIBRATION.md).
- Mode Interactive: ask the owner before changing the plan or the budget; report after each wave of seven batches with the weekly reading (token_counter.py limits --probe). Stop and ask if a wave takes more than 4 points, or the reading would pass 80 % before the queue ends.
- The lead runs on Opus at high effort; fold agents are Opus at high effort, general-purpose, one per batch, following handoff/2026-12-06-merge/step5/BRIEF.md exactly.
- Owner, 7 Dec ~05:00 UTC, after wave 3: "Fresh session (Recommended)": write the handover and continue waves 4-10 in a fresh Opus/high session.
- Standing: zero errors; push only to ccr-5756739d-dxf694; no pull request; no history rewrite; the repository is public (no personal details, no time zones, no game material, no model names in repository files except the out-* folder names); STATE.md (32 KB; 30,168 bytes now), its topic pages and STALE-FIXED.md change in the same commit as the fact; never renumber or reuse a chain ID; agents read and propose, the lead verifies and writes; never hand-edit generated files; commit trailers use the current attribution.

## Done
- Steps 0-4 and 5a (tranche 1): see handoff/2026-12-06-merge/step5/TRANCHE-1.md.
- Step 5b, waves 1-3 of tranche 2 (V01-V21), 7 Dec: 567 folded, 110 held, about 39 kept staged; one commit a batch; chain check, chain verify (20 pass, 3 need the network) and the 376 tests pass after every batch. Record: handoff/2026-12-06-merge/step5/TRANCHE-2.md (a section per wave). STATE.md's summary updated (e3a55d3). 1,683 staged lines are left.
- A correction found on the way (V19): KGSL's `gpu_clock_stats` counts busy time per step, not time at each step. D11.107, C11.15 and L11.44 are partly replaced, O11.9 edited, STATE.md, kit/f7kit/heat.py (output 'GPU busy time per step'), kit/README.md and a test corrected, STALE-FIXED row.

## In progress
Nothing half-done. Waves 4-10 (V22-V69, 48 batches) are not launched.

## Remaining steps
- 5b, waves 4-10 | tier C | opus/high | about 12-13 points (ESTIMATED from waves 1-3: 5 points for 677 rows) | done when V22-V69 are written, every deferred and waiting line is decided, chain check, chain verify and the tests pass, the record is written and a sealed handoff exists.
- Steps 6 and 7 of the merge plan (two full checks of each folded link, Opus then Sonnet, and the synthesis) are separate tasks; not in this budget.

## Next action
On Opus at high effort. Setup in a fresh container: set EXPERT_SRC=~/.cache/expert-src; `mkdir -p ~/.cache/expert-src` first, then `bash expert/tools/fetch_sources.sh ~/.cache/expert-src`; clone GameNative (github.com/utkarshdalal/GameNative) into ~/.cache/expert-src/gamenative, check out 9b6794910, and link ~/.cache/expert-src/gn to it (gate5.py looks for `gn`). Read handoff/2026-12-06-merge/step5/BRIEF.md and TRANCHE-2.md (the lessons and what waits). Rebuild the lead's per-batch script (it lived in the old scratch folder):
`merge5.py B [deferred files]` -> `chain fold final-B.jsonl` (dry) -> `--write` -> `chain index --write` -> `chain inbox --write` -> `chain prep` -> `chain plan --write` -> `chain check` -> `chain verify` -> `cd kit/tests && F7_LOG_DIR=/tmp/f7-logs python3 -m unittest` (all with TZ=UTC), then `git add -A chain chain-inbox research expert kit handoff/2026-12-06-merge/step5`, one commit a batch, `git fetch` and merge before push (Chain prep's bot pushes to the branch).
Then launch wave 4: seven Agent calls (general-purpose, model opus, effort high, background) for V22-V28 with the prompt used in waves 2-3 (helper files in a scratch subfolder named after the batch; the clones; never --write, commit or push; end with the dry run; reply in 5 lines). Per batch, in order: gate5.py, review.py, read every flag and unsure line at its sources (web reads with the web reader when the proxy refuses curl; the S25+ kernel mirror's raw files work at raw.githubusercontent.com/GoRhanHee/android_kernel_samsung_sm8750_pa2q/72b1dfeb/), dupcheck.py against the chain as it stands, lead-B.jsonl for overrides, then the script above.

## What waits (pass with the batch that folds the premise)
- deferred-V21.jsonl: ZKL1 (V22: ZKD1), UHL7 and UKL1 (V28: UHD19, UJD8), TKL1 (V52). deferred-V05: TGL2 (V52). deferred-V15: WEL3 (V33). deferred-V03: UQL1 (V53). deferred-V08: UCL1 (V54).
- waiting-V.tsv (kept staged; the lead writes their decision when the premise folds): KPL1 (V22), TQL1 (V66), QOL2 (V60, V61), NUL1 (V48), WFL2 (V33), WGL1 (V34), TCL5 (V52), KVL1 (V55); UFD6 and UFD8 (checkable at the S25+ mirror's raw files).
- twins-V.tsv: TCD9 (V52), TYD1 and UGD36 (V53), TSD6 (KPD8's 54,975), and any the duplicate check finds.

## Open questions
- The owner's four calls from the merge (heat log's 0.70 advice, the default branch, the two GameNative reports, a history rewrite) and the long facts (about a third of folded facts over 350 bytes): unchanged.
- research/objects/01 section 1.3 misreads issue #183's driver (a downloaded Qualcomm 842.8, not Samsung's): the chain has the correct line (KPD6); editing the report is the owner's call.

## Budget
MEASURED: weekly 49 % (03:27 UTC 7 Dec) -> 51 % after wave 1 -> 52 % after wave 2 -> 54 % (04:55 UTC) after wave 3; resets 13 Dec 11:00 UTC. Each wave's seven agents used 2.10-2.15 M tokens (the harness). Remaining for tranche 2: about 23 points of the 28; the rest of the queue needs about 12-13 (ESTIMATED).

## Resume prompt
Use the token-budget-runner skill. Resume the task in /home/user/Compiler/handoff/2026-12-06-merge/tbr-step5: run tbr.py status (scripts/tbr.py in the token-budget-runner skill) with --root /home/user/Compiler/handoff/2026-12-06-merge/tbr-step5, read handoff/HANDOFF.md, then follow the newest handover's notes (handovers/...-5.md): review and fold V26, V28, V23, then wave 5 (V29-V35). Budget: tranche 2, the whole queue, about 28 points (Make It Go, chosen 7 Dec). Model/effort: opus/high.
