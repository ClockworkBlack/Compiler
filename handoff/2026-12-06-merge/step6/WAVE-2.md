# Step 6, Opus pass, wave 2: the 577 L lines (7 Dec 2026)

**What was checked.** Every L line new or changed since the audit commit `ffb36b84` and not in wave 1: 577 lines in 17 batches of 33–34, in link order ([batch-W2-01.tsv](batch-W2-01.tsv) to [batch-W2-17.tsv](batch-W2-17.tsv)), one agent each (Opus, high effort, the same [brief](BRIEF.md)), with a row log per batch (`out-W2-NN/rows.tsv`).

**Planted errors.** Two a batch, 34 in all: one figure changed in the agent's copy of the row ([plants-W2.json](plants-W2.json), the key, committed after scoring). **The `row` cells of the planted lines in the batch files are wrong on purpose: never copy a row from a batch file into the chain.** 31 of 34 were caught (`python3 score.py W2`, MEASURED). Missed:
- L5.71 (1,100 → 1,106) and L5.74 (63 → 69), both inside a "Was:" quote, the replaced text a marked line keeps. Checkers read the quote as history and did not check its figures, though W2-01 caught two plants in such quotes. The next brief asks for them to be checked like any other figure.
- L12.75 (Adreno 840 → 880, beside `gen80200_aqe.fw`): a model name, read past.

So a check misses about one error in eleven (3 of 34; ESTIMATED, a small sample): the second, independent pass is needed.

**Verdicts on the 543 real lines** (MEASURED from the row logs): 350 ok, 176 partly, 9 wrong, 4 stale, 4 unsure, 0 unreadable. The 193 not ok are in [flagged-W2.tsv](flagged-W2.tsv), each with the agent's finding and proposed fix; none is applied yet. They are settled as wave 1's were: fixers in 12 groups (`fix-G01.tsv` to `fix-G12.tsv`, the [fix brief](FIX-BRIEF.md)), then a second reading of every edit ([VERIFY-BRIEF.md](VERIFY-BRIEF.md)) before the lead writes them.
- Wrong: L5.51 (run E's bare title screen read 0.61–0.69, not 0.61–0.65; D5.176 likewise), L5.108, L7.62, L12.43, L19.25 (and D19.67), L19.32 (and D19.115), L19.48, L14.65, L14.66 (and D14.26, D14.62).
- Most of the partly lines cite a line that is now partly replaced without writing "(partly replaced)", or point at a moved line.
- Data lines named in passing as wrong (outside the batch): D5.176, D14.26, D14.62, D19.67, D19.115, D19.148, D12.352.

**Cost.** Wave 2 and the nine fixers of wave 1 ran together: weekly 70 % (15:00 UTC) to 73 % (15:12 UTC), MEASURED, about 3 points for 26 agents of 165k to 263k tokens each (MEASURED, completion notices).

## The corrections

**How.** The 193 flagged lines went to twelve fixers in groups by link order (`fix-G01.tsv` to `fix-G12.tsv`, the [fix brief](FIX-BRIEF.md), Opus at high effort; wave 1's corrections already in the chain), who read each at its sources and wrote `chain fold` edits (`fixout-G*/edits.jsonl`, reasons in `fixout-G*/notes.tsv`): 329 edits; of the 193 lines 186 were edited, 3 found right as they stood and 4 held (L16.27: GameNative v1.4.1's source is not in this container; L14.74, L14.75: their reverse marks do not fit link 14's first page; L18.47: no source here gives its "8–22 s"), plus edits on lines that rest on the corrected ones and on data lines named as wrong (D5.176, D12.352, D14.26, D14.62, D19.12, D19.67, D19.70, D19.115, D19.148 among them). Six verifiers read every edit again at its sources ([VERIFY-BRIEF.md](VERIFY-BRIEF.md), `verify-V5` to `verify-V11`): 279 accepted, 50 amended, 0 rejected. [W2-final-edits.jsonl](W2-final-edits.jsonl) is the merged set; [W2-lead-edits.jsonl](W2-lead-edits.jsonl) holds five small edits the verifiers asked the lead for. 332 edits were written.

**Two new lines** (link 14's first page had no room for their detail), staged in [chain-inbox/2026-12-07-step6](../../../chain-inbox/2026-12-07-step6/research-link14-step6.md) and folded: D14.445 (DXVK's own limiter by version: its thread and log line; it also takes wave 1's three held edits S14.1, S14.3 and S14.7), read at v2.4.1, v2.7.1, v3.1.1, v3.2 and the pin by fixer G08 and verifier V11; D14.446 (2.4.1's DXBC compiler bound-checks register-indexed scratch), read at v2.4.1 by fixer G09 and verifier V8. To fit, S14.3 and D14.26 name D14.445 in their own cells instead of taking a "Refined by" mark, and L14.15's and L14.16's edits were shortened by the lead.

**Outside the chain, in the same commit:** `research/upstream-dxvk/20-dxvk-on-the-fold-7.md` (the limiter's log line from 3.2 only), two rows in `research/STALE-FIXED.md`. Run E's bare title-screen headroom stays the owner's call: the log shows 0.61–0.65 for 80 s, then 0.68–0.69, and when the cooler went on is unsettled (D5.176, L5.51, C5.24, O9.32 now say so).

**Leads for the next pass:** [leads-for-next-pass.tsv](leads-for-next-pass.tsv) (L3.22 and O13.1 stale; L18.47 held), and `expert/dxvk/10` section 8 against D14.445.

**Checks:** chain check holds; chain verify 20 pass, 0 fail, 3 skipped (network); index, prep, inbox and plan current; the kit's 376 tests pass.
