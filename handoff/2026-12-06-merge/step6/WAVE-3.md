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

**Next (after the reset of 13 Dec, 11:00 UTC):** wave 3's fixes the same way as waves 1 and 2 (fixers in groups by link order with [FIX-BRIEF.md](FIX-BRIEF.md), then [VERIFY-BRIEF.md](VERIFY-BRIEF.md)); then the D lines (about 3,600) and the Sonnet pass.
