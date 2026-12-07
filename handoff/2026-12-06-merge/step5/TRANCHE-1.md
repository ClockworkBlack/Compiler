# Step 5, tranche 1: what was folded on 7 Dec 2026

The first tranche of [step 5](../PLAN.md): 462 staged lines in 14 batches (T01–T14). The phone-labelled and contradicting lines came first (T01–T03), then links 5, 7, 8, 10 and 11. The owner chose the budget (10 % of the weekly limit, about 170 usd), the brief ([BRIEF.md](BRIEF.md)) and the model: Opus at high effort, as the blind test settled.

## The result

- **366 folded, 61 held, 24 kept staged, 11 deferred.** 427 rows are added to `chain-inbox/FOLDED.tsv` (dated 2026-12-07), and 2,360 staged lines are left.
- **Checks:** `chain check` and `chain verify` (20 pass, 3 need the network) and the 376 tests pass after every batch. Each batch is one commit.
- **Pages:** links 5 and 7 each opened new pages (link 5 now runs to `05-heat.6.md`).

| Batch | Folded | Held | Kept staged | Deferred | Lead overrides | Links |
|---|---|---|---|---|---|---|
| T01 | 19 | 8 | 0 | 0 | 1 | 5, 7, 18 |
| T02 | 16 | 7 | 4 | 0 | 1 | 6, 7, 8, 10, 11, 18 |
| T03 | 21 | 5 | 1 | 0 | 1 | 6, 13, 14, 17, 18 |
| T04 | 30 | 0 | 2 | 2 | 2 | 5, 10, 18 |
| T05 | 30 | 2 | 2 | 0 | 1 | 5, 7, 10, 18 |
| T06 | 31 | 0 | 1 | 2 | 3 | 5, 7, 10, 18 |
| T07 | 28 | 1 | 2 | 3 | 1 | 5, 18 |
| T08 | 26 | 6 | 0 | 2 | 1 | 5, 18 |
| T09 | 34 | 0 | 0 | 0 | 2 | 5, 11 |
| T10 | 30 | 4 | 0 | 0 | 5 | 5 |
| T11 | 22 | 9 | 3 | 0 | 5 | 5 |
| T12 | 20 | 12 | 3 | 2 | 1 | 5, 7, 20 |
| T13 | 23 | 4 | 6 | 1 | 6 | 5, 7, 20 |
| T14 | 36 | 3 | 0 | 2 | 1 | 7 |

T07's deferred TDL2 ran with T12, which folds its premise TDD1; T12's two deferred are T07's TGL1 and TGL2 again.

## How it ran

1. **Two waves of seven Opus agents at high effort:**
   - wave 1 (T01–T07) ran in the session that planned the tranche;
   - wave 2 (T08–T14) ran in this one.

   Each wrote `out-<B>/decisions.jsonl` and `notes.tsv` by the brief, and ran the dry run.
2. **The lead's checks, per batch:**
   - `gate5.py`, then `review.py`;
   - every flag, every line the agent was unsure of, every mark that replaces, and every rewritten logic line, read again at its sources (logs, the timeline, patches, verify files, the pinned clones, GameNative master of 6 Dec at `9b6794910`);
   - `dupcheck.py` (new in this tranche, below) against the chain as it stood. Each batch was folded before the next was checked, so a twin in an earlier batch was found.
3. **Overrides** in `lead-<B>.jsonl`, then `merge5.py`, the dry run, `chain fold --write`, the regenerate sequence and the tests, and one commit.

## What the lead changed, and why

- **Wrong or incomplete against the source:**
  - TCD7 (T01): the overlay-dot record. It now has the red dot at thermal status 0 (run E's lines 1602, 5494 and 6403), the yellow at 2,400 MHz and the green at 3,321 MHz.
  - QBD3 (T02): Steam "kept running and showed" the steamwebhelper message; it did not stop.
- **Duplicates.** A twin folded first in another batch, or a standing line, already held most of the figures. So these became held, or were cut to what was new and mark the twin refined:
  - TED7 (T07);
  - TSD32 and TSD55 (T09);
  - TMD21, TND3, TND5 and TND6 (T10);
  - TQD31, TQD32, TPD10 and TQD27 (T11);
  - TKD10 (T12);
  - JBD3, JBD4, JBD6 and JAD24 (T13).
- **Sources.** Each figure the gate could not find now has its file named:
  - YRD5 (the 1 Dec log);
  - TJD1 and TBD31 (evidence W6, the S25+ kernel commit `72b1dfeb`);
  - TLD5 (evidence L2);
  - LCD3 (AOSP's `PowerManagerService.java`, android16-release, read again by the lead).
- **Labels.** The agent's own arithmetic is [inferred]: YRD5 and TBD4.
- **Rules:**
  - TUD17 dropped report 10's raw figure (no raw Gemini figure in a cell) and its leading dash (missing data is marked in the label cell);
  - TCD15's "refined" mark on the rejected build B18.7 was dropped;
  - TCL4 names it as "B18.7 (rejected)" (`chain check`);
  - TPD12 is held as D5.274, T01's TMD10.
- **A trail error from step 3.** FOLDED.tsv's row for QAD9 named D10.135, the memory-map limit. It is D5.215 (old D24.3), as its own note says. It was corrected in T04's commit, and STALE-FIXED records it. Every other row step 3 renumbered was checked (1,534 rows, 0 wrong).
- **Standing lines partly replaced:**
  - D5.199 (status-0 caps from headroom 0.68, not 0.76);
  - D5.24 (the dot is green at the top clocks on a cool start);
  - D11.26 (Vulkan 1.4.370 of 4 Dec 2026 is the newest);
  - D18.2 (Banana Native's GitHub repository unreachable since 8 Nov; "suspended" not established).

  Each has its row in [STALE-FIXED](../../../research/STALE-FIXED.md). None changes a fact in STATE.md.

## Waiting

- **Deferred:** 11 logic lines rest on staged lines in later batches.
  - JAL3: JAD28
  - JAL5: JAD6
  - LCL1: LCD1
  - TBL3: TBD3
  - TBL6: TBD14
  - TFL3: TFD5
  - TGL1: TGD7
  - TGL2: TGD12, THD11
  - TKL1: TKD1
  - TWL1: TWD5
  - UCL1: UCD1

  Pass `deferred-T04`, `-T06`, `-T08`, `-T12`, `-T13` and `-T14` to `merge5.py` with the batch that folds their premises.
- **Kept staged (24):** each decision's `checked` gives its reason.
  - unchecked Gemini claims (TVD7, KBD23, UYD2, LCD5);
  - sources that are not stored (QAD37, QAD38);
  - out of scope: notes about the repository itself (TAD27, TCD8, WYD5);
  - premises the phone's runs or the kit have overturned (THL1, TJL1, TDL4, TEL4, JED2, JED3, KZD54, KZL2, JEL1, XOL3, ZAL2, TAL1, TRL1, KWL1);
  - TQD29: cannot be settled from the repository.
- **Twins in a later batch:** batch L05a holds TBD14 and TBD17. Their twins are already folded: TED4 as D5.341–D5.342 and KZD4 as D5.356–D5.357. Hold the later copies, or fold only what is new.
- **Long facts:** 124 of the 394 facts folded are over 350 bytes, against the brief's "about 300". They are accurate but long. Splitting a standing line means replacing it, so that is left for the owner to decide.
- **Not in this tranche:**
  - the blind test's 264 lines (TED8 and TED9 among them, which T07's agent decided first and then dropped);
  - QTD20's citation fix.

## Lessons for tranche 2

- **Order the batches so that twins meet.** Staged copies of one fact sit in different slices. The agents saw the chain, not each other's batches, so the lead's duplicate check against the chain as each batch folded found twins that the earlier batches had just written. Batches ordered by source file would put twins together.
- **Agents read the web when a clone was missing.** For example: AOSP, Banana Native's public mirror, the S25+ kernel mirror and reviewers' pages. The brief allows it for checking, but the source cell must name what was read; the gate's figure check finds the cases where it does not.
- **`dupcheck.py`** (this folder) lists, for each fold, the standing lines that share at least 60 % of its distinctive figures. Most hits are coincidental numbers; read the pair.

## Budget

- **Wave 1:** at least 40.8 usd, MEASURED: the planning session's cost rose from 1,159.28 to 1,200.06 usd between 02:36 and 02:49 UTC. Counting its first minutes, about 50–70 usd (ESTIMATED).
- **Wave 2:** 296K–346K tokens an agent, MEASURED by the harness. This session has no usage reader, so its cost and the lead's are ESTIMATED from wave 1's rate: about 65 usd for wave 2 and 25–40 usd for the lead.
- **The weekly limit:** 44 % used at 02:25 UTC before the tranche, 46 % at 02:50 after wave 1 (MEASURED, as the planning session read it). At 17 usd a point, the lowest rate measured, that is at least 34 usd.
- **The tranche:** about 140–175 usd (ESTIMATED), against 170. The weekly limit's own reading is the check.
