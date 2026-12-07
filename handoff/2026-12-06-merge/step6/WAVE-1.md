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
