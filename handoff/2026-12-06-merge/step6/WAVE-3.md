# Step 6, Opus pass, wave 3: the 276 O lines (7 Dec 2026)

**What was checked.** Every O line new or changed since the audit commit `ffb36b84`: 276 lines in 8 batches of 34–35, in link order ([batch-W3-01.tsv](batch-W3-01.tsv) to [batch-W3-08.tsv](batch-W3-08.tsv)), built by [tools/build_batches.py](tools/build_batches.py), one agent each (Opus, high effort, the same [brief](BRIEF.md)), with a row log per batch (`out-W3-NN/rows.tsv`).

**Planted errors.** Two a batch, 16 in all: one figure changed in the agent's copy of the row ([plants-W3.json](plants-W3.json), the key, committed after scoring). **The `row` cells of the planted lines in the batch files are wrong on purpose: never copy a row from a batch file into the chain.** 15 of 16 were caught (`python3 score.py W3`, MEASURED). Missed: O7.6 ("Android 17" → "Android 12" in its first cell), a version number inside a name, read past like wave 2's GPU model name (L12.75). The next brief should ask for every number in a name (Android, One UI, Adreno, Mesa, DXVK versions) to be checked like any figure.

Across waves 2 and 3, 46 of 50 plants were caught (MEASURED): a check misses about one error in twelve (ESTIMATED, a small sample), so the second, independent pass is still needed.

**Verdicts on the 260 real lines** (MEASURED from the row logs): 170 ok, 72 partly, 12 stale, 4 wrong, 2 unsure, 0 unreadable. The 90 not ok are in [flagged-W3.tsv](flagged-W3.tsv), each with the agent's finding and proposed fix; **none is applied yet** (the fixes wait for the reset of 13 Dec, as the plan's step 4 says).
- Wrong: O12.24 (the A/B's two arms are the same, as AIO and R3 no longer parse `noconform`, and `nolrz` on one arm breaks LRZ parity), O12.28 (Banners-Turnip v27.0.0-20261202 is built from main `3d0986d`, 10:40 UTC on 2 Dec, which lacks `a4a7807c0c`, landed 13:53 UTC), O14.17 (it expects a single queue family; D11.22 and stock-driver-40 show a compute-only family, which DXVK takes as its transfer queue, D14.371), O19.9 (its mark "Replaces O19.9" names itself: the ID was reused for new text, against the chain's rule; the fixer must give the new text a new ID).
- Stale (answered in part by a newer line, with no mark): O9.5 and O9.8 (rest on C5.13, replaced by C5.14; O9.8's parts measured in D5.96, D5.180, D5.256), O9.24 (D5.166), O10.20 and O11.1, O11.17 (the 5 Dec adb reads, D11.107), O11.10 (D11.88), O12.31 (O10.3 answered by D11.106), O14.13 (D14.234, D14.298, D14.445), O16.1 (the build ref is now at `c0115b2`; B16.4's rebase first; D10.137), O18.15 (D18.400: runs A, E and A2 passed the 32,765-map hold), O19.11 (D19.330: Dolphin saves each setting at once).
- Unsure: O7.2 (its diff line counts need a Banana Native clone), O14.25 (whether Android's `ps` takes the `cls` field).
- Most partly lines name a replaced line without its mark, or expect what a newer data line already answers.
- A real point beside a plant: W3-01's checker also said O7.4 credits a Xiaomi phone where D7.79 names no device; O7.4's own text says the finding names no device and lists PR #703's test devices, so read it again in the fixes (not in flagged-W3.tsv, as planted rows are scored, not flagged).
- Checked from the reports only (no source in this container): O10.29, O10.30, O13.31, O14.24 (GameNative's source), GameNative line numbers in W3-04.

**Cost.** 8 agents of 226k to 268k tokens each (MEASURED, completion notices); weekly 75 % (15:47 UTC) to 77 % (about 16:00 UTC), MEASURED, with the lead's own work.

## The corrections

The owner's word on 7 Dec (16:10 UTC, "continue") let the fixes run this week, under 80 %.

**How.** The 90 flagged lines, and O7.4's point above, went to six fixers in groups by link order (`fix-H01.tsv` to `fix-H06.tsv`, the [fix brief](FIX-BRIEF.md), Opus at high effort; waves 1 and 2's corrections already in the chain), who read each at its sources and wrote `chain fold` edits (`fixout-H*/edits.jsonl`, reasons in `fixout-H*/notes.tsv`): of the 91 lines 90 were edited and 1 held (O14.25: whether Android's toybox `ps` takes the `cls` field needs the phone or toybox's source), plus O14.16, C12.10, S12.14 and B12.1, which rested on the moved parts. 146 edits; three verifiers read every edit again at its sources ([VERIFY-BRIEF.md](VERIFY-BRIEF.md), `verify-X1` to `verify-X3`): 115 accepted, 30 amended, 1 rejected (a second edit of O14.16's How cell; H04's stands). [W3-final-edits.jsonl](W3-final-edits.jsonl) is the merged set (145).

**Four new lines.** Link 11's first page had about 140 bytes of room, too little for the seven verified edits of O11.1, O11.9, O11.10 and O11.12, so each line's corrected text was staged in [chain-inbox/2026-12-07-step6](../../../chain-inbox/2026-12-07-step6/research-link11-step6.md) ([W3-new-lines.jsonl](W3-new-lines.jsonl)) and folded on the link's last page as O11.38 to O11.41, each "Refines" its old line, which takes a "Refined by" mark. The other 138 edits were written as they stood.

**What changed, in short:** cites of replaced lines given their marks (C5.13 now C5.14; "(partly replaced)" on C5.14, D11.107, C11.15, C20.2 and others); open items that newer data lines answer in part now say so (the 5 Dec adb reads, D11.88, D18.400, D19.330, D14.445 among them); O12.24's A/B is now TU_DEBUG cleared against `startup`; O12.28 names which Turnip builds lack `a4a7807c0c`; O14.17 expects the compute-only queue family; O19.9's note no longer names itself (step 3's renumbering of O26.1 had made it so; D11.89 and D5.193 carry the same fault: [leads-for-next-pass.tsv](leads-for-next-pass.tsv)).

**Outside the chain, in the same commit:** `banana/research/2026-12-02-build3/README.md` (the cool-down is measured in two runs: D5.180, D5.256), `research/13-fold7-firmware-and-android/01-firmware.md` (the SM-F966U package from a mirror, D10.120, O10.18), two rows in `research/STALE-FIXED.md`. README.md's corrections-log row of 3 Dec ("three alternated runs per arm decide") is a historic row and stays.

**Held or checked from the reports only:** O14.25 (above); O7.2's diff line counts (a Banana Native clone settles them); GameNative line numbers in O12.17, O13.31, O14.24 (no GameNative source here).

**Cost.** Six fixers of 161k to 206k tokens and three verifiers of 228k to 264k (MEASURED, completion notices); weekly 77 % (16:11 UTC) to 78 % (16:32 UTC), MEASURED.

**Next (after the reset of 13 Dec, 11:00 UTC):** the D lines (about 3,600) with the brief first asking for numbers inside names to be checked, then the Sonnet pass.
