# Step 6, Opus pass, wave 4: the D lines (7 Dec 2026)

**What is checked.** Every D line (and M line) new or changed since the audit commit `ffb36b84` and not in an earlier batch: 3,614 lines in 104 batches of 34–35, in link order ([batch-W4-01.tsv](batch-W4-01.tsv) to [batch-W4-104.tsv](batch-W4-104.tsv)), built by [tools/build_batches.py](tools/build_batches.py), one agent each (Opus, high effort, the same [brief](BRIEF.md), which since wave 3 asks for the version numbers inside names to be checked like any figure), with a row log per batch (`out-W4-NN/rows.tsv`). The owner's word of 7 Dec, 17:25 UTC ("You have 95% capacity now. Continue") moved the stop line to 95 % weekly: no wave is launched at 93 % or more. The waves run in groups of 17 batches (4a, 4b, ...), with a plan reading before each.

**Planted errors.** Two a batch, 208 in all: one figure changed in the agent's copy of the row. The key stays outside the repository until every W4 batch is scored, then is committed as `plants-W4.json`. **The `row` cells of the planted lines in the batch files are wrong on purpose: never copy a row from a batch file into the chain.**

## Wave 4a: W4-01 to W4-17 (links 1–5, D1.4 to D5.472)

**Plants:** 34 of 34 caught (MEASURED, `score.py W4` run on the key outside the repository), all but one as `wrong`; the version number in a name (D2.77's "Adreno 740" changed to 747) was caught, as the amended brief asked.

**Verdicts on the 557 real lines** (MEASURED from the row logs): 440 ok, 97 partly, 9 wrong, 2 stale, 7 unsure, 2 unreadable. The 117 not ok are in [flagged-W4a.tsv](flagged-W4a.tsv), each with the agent's finding and proposed fix; **none is applied yet** (fixers and verifiers follow the checks, as far as the week's budget allows; the rest after the reset of 13 Dec, 11:00 UTC).
- Wrong (real lines): D1.37 (labelled [vendor], its sources are hone.gg and dor.gg), D1.46 (the cited section holds no 117 GB), D5.198 (report 13's MERGE.md says items 1 and 12 were made), D5.202 (patch 0005 now in `banana/withdrawn/`), D5.204 (the OnePlus 13 test compared bypass with charging), D5.236 and D5.237 (another person's Fold 7 needs [F7-other]; "up to a third" is about two fifths), D5.248 (heat.py reads memory at line 63), D5.316 (17/37 is 46 %).
- Stale: D5.122 (D5.476 now defines LRP), D5.342 (the SM-F966U board file in a mirror: D10.120, D20.13).
- Most partly lines: a Source cell that names the wrong section or leaves out the file that holds the figure, a missing [inferred] or [8E] label, or a cite of a replaced line without its mark. D5.188 and D5.193 carry marks that name the line itself (as D11.89 and D5.193 in [leads-for-next-pass.tsv](leads-for-next-pass.tsv)).

**Read from the reports only.** No upstream source trees (`~/.cache/expert-src`) and no Banana Native or GameNative source are in this container, so lines resting on Mesa, DXVK, AOSP or Banana Native code were checked against the reports and step 5's records; some agents read public READMEs and review pages on the web, read-only, where the proxy allowed (gsmarena.com, techadvisor.com, hothardware.com and git.eden-emu.dev were refused). Each row says which.

**Cost.** 17 agents of 157k to 278k tokens each (MEASURED, completion notices); weekly 78 % (17:27 UTC) to 80 % (17:36 UTC, with 15 of 17 done) and 81 % (17:37 UTC, wave 4b launched at 17:36), MEASURED, with the lead's own work: about 0.13 point an agent, as in waves 1–3.

## Wave 4b: W4-18 to W4-34 (links 5–11, D5.473 to D11.32)

Launched at 17:36 UTC after a plan reading of 80 % (MEASURED) and the gate (80 + 2.4 ≤ 93, ESTIMATED).

**Plants:** 34 of 34 caught (MEASURED), 33 as `wrong` and one as `partly` with the source's figure named.

**Verdicts on the 557 real lines** (MEASURED): 454 ok, 84 partly, 5 wrong, 2 stale, 3 unsure, 9 unreadable. The 103 not ok are in [flagged-W4b.tsv](flagged-W4b.tsv); none is applied yet.
- Wrong (real lines): D5.476 and D5.477 (cite report 06 section 6; their kernel facts were read in the battery-driver mirror on 7 Dec), D5.494 ("Android 16" has no source), D7.85 (its "Refines L7.39" mark describes D7.86; its Source holds none of the readings), D10.238 (its Source is raw Gemini output, which says the opposite; the line was staged from Linux v6.6's cpufreq.c).
- Stale: D10.30 (answered by D10.57 and D11.107), D11.1 (L11.26 and D11.107: this phone runs revision 2).
- Unreadable: Banana Native v0.3.54 docs (D7.150–D7.152), GameNative and proton-wine code (D8.16, D8.52), the workflow logs and build refs (D6.26), the 3 Dec bundle and chat (D10.59, D10.60, D10.63): none is in this container.
- The partly lines are again mostly Source cells that miss the evidence file or fold record holding the figure, missing [inferred], [F7-other] or [doc] labels, and cites of replaced lines without their marks.

**Upstream trees.** From wave 4d on, Mesa, FEX, DXVK and Dolphin are in `~/.cache/expert-src` at the pins of `expert/pins.json` (cloned with `expert/tools/fetch_sources.sh`, 916 MB, at 17:43 UTC), and the brief says to read code claims there. The lines of waves 4a–4c that were checked from the reports only, or left unsure for want of a tree, go to the fixers with the trees.

**Scratch files.** From wave 4 on, the checkers' `tmp/` folders are left out of the repository ([.gitignore](.gitignore)): some held read-only copies of upstream files fetched for a check.
