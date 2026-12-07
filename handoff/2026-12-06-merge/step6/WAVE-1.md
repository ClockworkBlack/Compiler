# Step 6, Opus pass, wave 1: the 400 weightiest lines (7 Dec 2026)

**What was checked.** The 4,867 chain lines new or changed since the audit commit `ffb36b84` (4,190 new, 677 changed; [lines-since-audit.json](lines-since-audit.json)) are checked by weight. Wave 1 held every new or changed C, S and B line and every line that STATE.md, its topic pages, the spine or TRACES cites: 400 lines in 13 batches ([batch-W1-01.tsv](batch-W1-01.tsv) to [batch-W1-13.tsv](batch-W1-13.tsv)), one agent each (Opus, high effort, the [brief](BRIEF.md)), with a row log per batch (`out-W1-NN/rows.tsv`).

**Planted errors.** Two a batch, 26 in all: one figure changed in the agent's copy of the row ([plants-W1.json](plants-W1.json), the key, committed after scoring). **The `row` cells of the planted lines in the batch files are wrong on purpose: never copy a row from a batch file into the chain.** All 26 were caught, each with the source's true figure (`python3 score.py W1`).

**Verdicts on the 374 real lines** (MEASURED from the row logs): 258 ok, 95 partly, 10 stale, 4 unsure, 6 unreadable, 1 wrong. The 116 not ok are in [flagged-W1.tsv](flagged-W1.tsv), each with the agent's finding and proposed fix; none is applied yet. The lead reads each at its sources before any edit (step 2 of `tbr-step6/handoff/PLAN.md`).
- Wrong: D10.136 (the pool dates One UI 9's build 4 Dec, not 3 Dec; STATE.md repeats it).
- Stale: C5.9, D5.18, S5.1, C6.1, S7.1, C12.3, O12.2, C16.3, B18.6, C20.1.
- Unsure: L5.62, D12.139, D13.268, D17.38. Unreadable here: D3.22, D6.29 (Banana Native's source is not in this container), D10.57 (the doctor bundle is not stored), D10.123, D10.125, D10.126 (archive.org refused by the proxy).
- Partly (95): most cite a replaced or answered line without naming the new one, point at a line number that moved, or say a little more than the source; each row says which.
- Found in passing, outside the batch: `research/STALE-FIXED.md` line 234 says Wine's !11051 and !11256 were merged "by the maintainers", which the 5 Dec API read in the fold's record contradicts (W1-09).

**Incident.** The agents shared one scratchpad; one ran a script another had left there, so five of W1-12's rows landed in W1-03's folder (kept as `out-W1-03/foreign-rows-not-W1-03.tsv`). W1-12 rewrote all five, and its rows from L18.23 on, from its own readings; every row file now holds exactly its batch. [BRIEF.md](BRIEF.md) now tells each agent to keep its scripts in its own output folder.

**Cost.** Weekly 68 % (14:41 UTC) to 69 % (14:57 UTC), MEASURED: about 1 point (0 to 2 with the whole-percent rounding) for 400 lines; the 13 agents used 179k to 275k tokens each, about 2.9M in all (MEASURED, completion notices). The plan's estimate of 5 points was high.

## The corrections (7 Dec 2026)

**How.** The 116 flagged lines went to nine fixers in groups by link (`fix-F1.tsv` to `fix-F9.tsv`, the [fix brief](FIX-BRIEF.md), Opus at high effort), who read each at its sources again and wrote `chain fold` edits (`fixout-F*/edits.jsonl`, reasons in `fixout-F*/notes.tsv`): 167 edits, 102 of the 116 lines edited, 8 found right as they stood, 3 held (D3.22 and D6.29: Banana Native's source at 41b24b42ee is not in this container; D17.38: GameNative's manifest.json at two commits), plus edits on lines that rest on the corrected ones. Four verifiers then read every edit again at its sources ([VERIFY-BRIEF.md](VERIFY-BRIEF.md), `verify-V1` to `verify-V4`): 129 accepted, 38 amended, 0 rejected. [W1-final-edits.jsonl](W1-final-edits.jsonl) is the merged set (`tools/merge_verdicts.py`); 164 were written.

**Held back:** S14.1, S14.3 and S14.7's effect ([W1-held-edits.jsonl](W1-held-edits.jsonl)): link 14's first page has 22 bytes of room, so they go to wave 2's group G08 with L14.65 and L14.66 on the same facts, as a new line on the link's last page.

**Outside the chain, in the same commit:** `research/STATE.md` (One UI 9 on Samsung's server 4 Dec, not 3; Banana Native's heat response is its pack builds', not the frame rate's), `research/STALE-FIXED.md` (its row on Wine's !11051 and !11256, and nine new rows), `README.md` (the Legacy row's Show CD key), `kit/gamenative/FULL-STEAM.md` (c0115b2 on the ref), the two GTA V manifests and `research/turnip-adreno830/06-test-plan.md` (four runs an arm), `research/fps/07` (gap 10), `research/12-fold7-heat-fix/01`, `07` and `evidence/W10` (the headroom scale; 1.4 °C a minute), `chain-inbox/2026-12-05-predictive-models/README.md` (0.13–0.16).

**Checks:** chain check holds, chain verify 20 pass, 0 fail, 3 skipped (network); index, prep, inbox and plan current; the kit's 376 tests pass.

**For the owner** (not settled here): when the cooler went on in run E (C5.24's 0.61–0.65 against windows.tsv's 0.61–0.69: the owner's own time or a timestamped photo settles it). Settled at the second reading: heat never pauses Banana Native's pack builds; from severe they run one worker (`LayerGuard.java` line 137; chain L5.62).
