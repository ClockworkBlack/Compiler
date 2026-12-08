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

## Wave 4c: W4-35 to W4-51 (links 11–12, D11.33 to D12.412)

Launched at 17:37 UTC after a plan reading of 81 % (MEASURED), with wave 4b in flight (81 + 2.4 + 2.4 ≤ 93, ESTIMATED).

**Plants:** 33 of 34 caught (MEASURED). Missed: D12.342 (a year in its date, "2026" changed to "2029" in the agent's copy), read past as `ok`; its checker flagged the next line's date (D12.343) instead. The chain's own D12.342 is unchanged and needs no fix. Across waves 2–4c, 147 of 152 plants were caught (MEASURED): about one error in thirty missed (ESTIMATED, a small sample).

**Verdicts on the 556 real lines** (MEASURED): 346 ok, 169 partly, 8 wrong, 3 stale, 23 unsure, 7 unreadable. The 210 not ok are in [flagged-W4c.tsv](flagged-W4c.tsv); none is applied yet.
- Wrong (real lines): D11.105 (FauxVkDB's One UI 9 list needs [8E] or [F7-other], not [other]), D11.251 (cites "Corrected statements"; the S25 comment is in "Further findings", item 6), D11.254 (read 4 Dec; the note says checked 3 Dec), D11.272 (the cited source says nothing about Turnip), D12.141 (the property is `debug.mesa.shader.cache.disable`, as D12.179 says), D12.168 (cites Turnip 02 "In short", which is about the kernel; the facts are in mesa/15 §9 and mesa/10 §6), D12.230 (`blit_can_resolve()` applies to resolves only and refuses every channel wider than 10 bits), D12.315 (its cited source, objects/03 section 5, holds none of its facts).
- Stale: D11.65 (D11.108 partly answers "producer unknown"), D11.72 (D11.109 ran `cmd gpu vkjson` over adb), D12.15 (D11.88 shows AQE in the SM-F966U package).
- Unsure and partly: link 12's lines were checked without the Mesa tree, so dates, hashes, commit subjects and line numbers read in the tree at fold time (FOLDED.tsv) could not be re-read: 17 of W4-43's 34 lines are unsure for that reason alone. These go to the fixers with the tree, now in `~/.cache/expert-src`.
- Unreadable: the SM-F966U kernel package (D11.82, D11.84–D11.88, D11.275), not in this container.

**Cost (waves 4b and 4c).** 34 agents of 175k to 297k tokens each (MEASURED, completion notices); weekly 81 % (17:37 UTC) to 84 % (17:44 UTC, with 30 of 34 done), MEASURED, with the lead's own work.

## Wave 4d: W4-52 to W4-68 (links 12–14, D12.413 to D14.191)

Launched at 17:45 UTC after a plan reading of 84 % (MEASURED; gate 84 + 2.4 ≤ 93), the first wave with the upstream trees at the pins: Mesa, FEX and DXVK code claims were read in the code itself ("src:" in the rows).

**Plants:** 32 of 34 caught (MEASURED, read row by row: `score.py` marks D13.47 and D14.134 missed only because its string match wants the planted figure with its comma; both rows name the source's figure). Missed: D13.148 ("12" changed to "16"; its checker flagged the line for its label instead, a real point: "the marker Wine looks for" is [inferred] in report 09, not [doc]) and D13.284 ("5.4" changed to "5.6", read past as `ok`). Across waves 2–4d, 179 of 186 plants caught (MEASURED): about one in 27 missed (ESTIMATED).

**Verdicts on the 557 real lines** (MEASURED): 433 ok, 116 partly, 6 wrong, 2 unsure, 0 stale, 0 unreadable. The 124 not ok are in [flagged-W4d.tsv](flagged-W4d.tsv), plus D13.148's label (above); none is applied yet.
- Wrong (real lines): D13.111 (the path is `Source/Windows/WOW64/`), D13.210 (labelled [doc] where the report says [inferred]; 065ea01e1 changed JITPointers, not CPUState), D13.213 ("newest" overstated; its GameNative part is an inference labelled [doc]), D13.218 (the consistency claim is [inferred]), D14.70 (DXVK 2.4.1 reads `dxvk.numCompilerThreads`, `enableGraphicsPipelineLibrary` and `tearFree` too), D14.91 (DXVK never enables both swapchain_maintenance1 versions: `dxvk_device_info.cpp:345–360`).
- The partly lines: Source cells that do not name the git history or file read at the pin, missing [inferred] labels, marks that name the wrong line (D14.157's "Refined by D14.271"), and overstatements the code shows (D12.455: residency needs `ubwc_all_formats_compatible` too; D13.122: TSOEnabled is on by default).

**Cost.** 17 agents of 183k to 245k tokens each (MEASURED, completion notices); weekly 84 % (17:44 UTC) to 86 % (17:53 UTC, with 16 of 17 done), MEASURED, with the lead's own work.

**The key.** W4-01..68's plants were committed first as [plants-W4-01-68.json](plants-W4-01-68.json); since every batch was scored (7 Dec, 18:15 UTC) the whole key is in [plants-W4.json](plants-W4.json).

## Wave 4e: W4-69 to W4-85 (links 14–18, D14.192 to D18.187)

Launched at 18:00 UTC by resume 16 after a plan reading of 86 % (MEASURED; gate 86 + 36 × 0.14 ≈ 91 ≤ 93, ESTIMATED), together with waves 4f and 4g, with the upstream trees at the pins in `~/.cache/expert-src` (cloned again in the new container).

**Plants:** 32 of 34 caught (MEASURED, read row by row: `score.py` marks D17.17 and D18.20 missed only because its string match wants the planted figure with its comma; both rows flag the planted figure as a range that runs backwards). Missed: D14.275 ("28" changed to "21", read past as `ok`). Across waves 2–4e, 211 of 220 plants caught (MEASURED): about one in 24 missed (ESTIMATED).

**Verdicts on the 557 real lines** (MEASURED): 420 ok, 126 partly, 5 wrong, 4 unsure, 2 unreadable, 0 stale. The 137 not ok are in [flagged-W4e.tsv](flagged-W4e.tsv); none is applied yet.
- Wrong (real lines): D14.215 (carries D14.216's "Refines D14.99" clause), D14.412 (reads "an D18.85 of the stream-output declaration" where step 5's fold record, `step5/final-V45.jsonl`, has "an MD5": the word was rewritten as if it were a staged ID when the line was written; the fixers should look for other words mangled the same way), D17.103 (v1.4.0 is dated 5 Nov in GameNative 01, D16.2 and D1.14; the payload is 20261031.1), D18.150 and D18.173 (Source cells that miss the section or file holding the figure).
- Unsure: D15.45 (no vkd3d-proton tree), D15.54 (issue #3246 unconfirmed), D16.56 (opening date unsourced; the PR page was refused), D17.19 (rests on GameNative code not in this container). Unreadable: D18.54 and D18.55 (Banana Native v0.3.54 code and the owner's chat).
- The partly lines: Source cells that do not name the clone or mirror read the figure came from (FOLDED.tsv), Refines marks that describe the next line's content (D14.205, D14.380, D14.390, D14.406, D16.79, D18.157), missing [inferred] labels, and duplicates (D16.64 and D16.88).

**Sources outside the pins.** No GameNative or Banana Native tree is in the container. The proxy refused Banana Native's own forge (git.eden-emu.dev), so the checkers of W4-83 to W4-85 (and of W4-88, W4-90 and W4-102 in wave 4f) read v0.3.54's files from a third party's public GitHub mirror, read-only; none could tie the mirror's tag to the pinned commit `41b24b42ee`, so those reads are leads for the fixers, not proof. W4-77 read GameNative's README and one Kotlin file at `4e1ccf5` from raw.githubusercontent.com.

**Cost (waves 4e–4g).** Weekly 86 % (17:58 UTC) to 90 % (18:06 UTC, with 31 of 36 checkers done), MEASURED, with the lead's own work: about 0.13 point an agent. 174k to 252k tokens an agent (MEASURED, completion notices).

## Wave 4f: W4-86 to W4-102 (links 18–20, D18.188 to D20.19)

Launched at 18:00 UTC with wave 4e (the gate above).

**Plants:** 32 of 34 caught (MEASURED). Missed, read past as `ok`: D19.301 ("376" changed to "373") and D19.318 ("12" changed to "15"). D18.390's plant ("67" changed to "64") was caught, but its checker gives the README line as 71, not 67: the fixer reads that README at the pinned commit before writing either figure.

**Verdicts on the 556 real lines** (MEASURED): 419 ok, 132 partly, 4 wrong, 1 unsure, 0 stale, 0 unreadable. The 137 not ok are in [flagged-W4f.tsv](flagged-W4f.tsv); none is applied yet.
- Wrong (real lines): D18.294 (report 07 is dated 30 Nov, not 2 Dec), D19.253 (its Source says the spec was "not read"; the facts are in stock-driver.md and the 7 Dec Khronos fetch), D20.9 and D20.13 (pa2q is the Galaxy S25+, not the S25).
- Unsure: D18.306 (the release notes, not in the repository, may name a device).
- The partly lines: as before, Source cells that miss the file or mirror read holding the figure (21 of W4-86's 34 lines), Refines marks that describe the next line (D18.267, D18.269, D18.286, D18.359, D18.362, D18.379, D18.382, D19.259, D19.360), report dates (reports 06 and 07 are dated 30 Nov, the objects study 2 Dec: D18.235, D18.295, D18.302, D18.327), missing [inferred] labels, and overstatements the Dolphin code shows (D19.21, D19.304, D19.320). D19.114's mark "Refined by D19.293, D19.294" should name D19.293 only (W4-99, W4-94).

## Wave 4g: W4-103 to W4-104 (link 20, D20.20 to D20.90)

**Plants:** 4 of 4 caught (MEASURED).

**Verdicts on the 66 real lines** (MEASURED): 50 ok, 14 partly, 2 unreadable. The 16 not ok are in [flagged-W4g.tsv](flagged-W4g.tsv); none is applied yet. Unreadable: D20.60 and D20.62 (the proxy refused source.android.com and the ISPASS paper). Partly, among others: D20.24 (run E's house GPU cap was 832–967 MHz, not 900–1,200), D20.36 (run E's later porch ran 10.7–15.3 fps), D20.39 (23 windows at 1,200 MHz, not 18), D20.65, D20.66 and D20.69 (they point at staged pages the fold-in emptied).

## Wave 4 in all

- **Checked:** all 104 batches, 3,614 lines: 3,406 real lines, 844 flagged (MEASURED: 554 in waves 4a–4d, 137 in 4e, 137 in 4f, 16 in 4g); none corrected yet.
- **Plants:** 201 of 208 caught (MEASURED); across waves 2–4, 247 of 258: about one error in 23 read past (ESTIMATED; Wilson 95 % range one in 13 to one in 42). A clean row is therefore no proof: the fixers and verifiers re-read each flagged line at its source, and the Sonnet pass (step 7) is a second, independent read.
- **Cost:** weekly 78 % (17:27 UTC, MEASURED) to 90 % (18:06 UTC, MEASURED, with 31 of the last 36 done) and about 91 % at the end (ESTIMATED), for 104 checkers and the leads, about 0.13 point an agent.
- **Next (after the reset of 13 Dec, 11:00 UTC):** fixers and verifiers ([FIX-BRIEF.md](FIX-BRIEF.md), [VERIFY-BRIEF.md](VERIFY-BRIEF.md)) for flagged-W4a to flagged-W4g, in link order, first the wrong and stale lines, then the link 11–12 lines left unsure or "report only" for want of the Mesa tree in waves 4a–4c, then D14.412's mangled "MD5" and any like it; the seven missed plants' lines need no fix (the chain's own lines were never changed).

## The fixes, first part (7 Dec, 18:43–19:15 UTC)

The owner's word of 7 Dec, 18:45 UTC ("Go til 97%") moved the stop line to 97 % weekly; no agent was launched at 95 % or more.

**How.** The 844 flagged lines were sorted in link order into 47 groups (`fix-J01.tsv` to `fix-J47.tsv`): J01–J06 the 84 wrong, stale and unsure lines, J07–J47 the 738 partly lines; the 22 unreadable lines wait. Groups J01–J26 (444 lines: the 84, then the partly lines of links 1–12 up to D12.446) went to 26 fixers ([FIX-BRIEF.md](FIX-BRIEF.md), Opus at high effort, the upstream trees at the pins), then two groups at a time to 13 verifiers ([VERIFY-BRIEF.md](VERIFY-BRIEF.md), `verify-Y01` to `verify-Y13`). Fixers' decisions (MEASURED, `fixout-J*/notes.tsv`): 427 edit, 24 none (the line was right; the checker's lead was wrong), 11 hold. Verifiers: 514 edits accepted, 46 amended, 8 rejected; [W4-final-edits.jsonl](W4-final-edits.jsonl) is the merged set (`tools/merge_verdicts.py`, which since today reads verdicts tab-split without quote handling: a cell may start with a quoted heading).

**Written:** 440 edits to 326 lines in links 1–20 ([W4-final-edits-written.jsonl](W4-final-edits-written.jsonl)), with `chain check`, `chain verify` (20 pass, 3 skipped) and the 376 tests passing. The lead's changes to the merged set: J08's edit of D5.218 dropped (J10's edit of the same words, with the log time, stands); four staged IDs in new text reworded (KXD4, ED54: "this line's row"; GRL3: the FOLDED.tsv row; SL6, a check's name in the verification file, folded as "S-L6" and restored by hand), because `chain fold` rewrites any word shaped like a staged ID into its chain ID (the cause of D14.412's "an D18.85" for "an MD5", fixed in J06 with other words). **That is a kit fault to fix:** `kit/f7kit/fold.py` `resolve()` should rewrite only IDs the decision file names as staged.

**Held:**
- 119 verified edits on four pages with no room: link 11's first page (4) and link 12's pages 2–4 (115): [W4-final-edits-held-pages.jsonl](W4-final-edits-held-pages.jsonl). By FOLDING.md, the next session writes the few-word ones in place and stages the longer ones as new lines on link 12's last page, each marked "Refines" its old line.
- J16's new line for D11.2 (`fixout-J16/newlines.tsv`, accepted by Y01): to stage and fold on link 11's last page.
- 11 lines the fixers held for a source this container cannot read: D3.37, D5.387, D7.153, D10.45, D11.263, D11.264, D13.265, D13.368, D15.54, D17.19, D18.306 (their notes say what settles each).
- 10 proposed changes outside the chain (the `outside` column of `fixout-J10`, `J15`, `J16`, `J21`, `J23`, `J24`, `J25` notes: `expert/mesa/04`, `expert/mesa/11`, `expert/dxvk/03`, `research/adreno-830/notes/custom-drivers.md`, firmware 01, turnip-adreno830 sources, report 13-wine-proton/02, STALE-FIXED rows): not yet read by a verifier; the next session checks and writes them with their STALE-FIXED rows.
- Marks the verifiers asked the lead to add: "Refines D12.49" on D11.106, "Refines D11.65" on D11.108, "Refines D11.72" on D11.109; D7.4 and D5.304's "Refined by D3.38, D3.39, D3.40" to match the edited lines; D5.476's Source cell (its cited section does not hold the LRP definition).
- Groups J27–J47 (294 partly lines, links 12–20) and the 22 unreadable lines: after the reset.

**Sources outside the container.** As in the checks, Banana Native's forge, GitHub's API, gsmarena.com, androidauthority.com, android.googlesource.com and lists.freedesktop.org were refused; edits resting only on a third party's mirror were amended or rejected. AOSP lines were read in the aosp-mirror copy on GitHub (D4.67, D10.191), accepted as AOSP's own code. Fixer J13 read Banana Native's code in this repository's own `refs/builds/banana-f7-review`.

**Cost.** 26 fixers of 154k to 232k tokens and 13 verifiers of 158k to 269k (MEASURED, completion notices); weekly 90 % (18:41 UTC) to 93 % (18:57 UTC, MEASURED, with 13 of 39 agents still running).

## The fixes, second part (7 Dec, resume 17)

**Held edits for full pages, (a) and (b), written by the lead; no agent.** Of the 119 verified edits held for page room ([W4-final-edits-held-pages.jsonl](W4-final-edits-held-pages.jsonl)), 76 were written in place as 73 edits (four cells with two edits each, D12.141, D12.230, D12.343 and D12.359, each written as one edit of both): 1 on link 11's first page, 10 on link 12's page 2, 31 on page 3, 34 on page 4, chosen smallest-first so each page also keeps room for the marks below. The other 43, on 38 lines, are staged with the correction applied as new data lines on their link's last page, each "Refines" its old line, which takes a "Refined by" mark: D11.1 and D11.24 as D11 lines from [research-link11-step6-w4](../../../chain-inbox/2026-12-07-step6/research-link11-step6-w4.md), the other 36 as D12 lines from [research-link12-step6-w4](../../../chain-inbox/2026-12-07-step6/research-link12-step6-w4.md). J16's new line for D11.2 (accepted by Y01) folded with them. The decisions: [W4-held-pages-written.jsonl](W4-held-pages-written.jsonl). Pages after the write (MEASURED, `chain plan`): link 11 page 1 61,426 bytes, link 12 pages 2–4 61,414, 61,392 and 61,283, each under its limit of 61,440 (budget plus the 4 KB reserve).

**The verifiers' marks, (d):** D7.4's group mark now reads "Refined by D3.38, D3.40" and D5.304's "Refined by D3.39" (Y08); D11.106, D11.108 and D11.109 carry "Refines D12.49", "Refines D11.65" and "Refines D11.72" (Y02, Y10). D5.476's Source needed nothing more: J02's edit, accepted by Y07, had already rewritten it in the first part.

**Checks:** `chain check` holds; `chain verify` 20 pass, 3 skipped; the 376 tests pass.

**Still to do:** (c) the 10 outside changes, after a verifier reads them; (e) groups J27–J47 (294 partly lines, links 12–20); the 11 held and 22 unreadable lines stay held. The account is now on a Pro plan (the owner's reading, 7 Dec about 20:35 UTC: weekly 3 %, the 5-hour window 15 %, MEASURED); the earlier plan's 0.13 point an agent does not carry over, so the first agents run as a small measured wave between two of the owner's readings.

**The outside changes, (c):** verifier Z01 read the fixers' proposed changes outside the chain ([verify-Z01/verdicts.tsv](verify-Z01/verdicts.tsv)): 7 accepted, 7 amended (among them six rows Z01 added: the STALE-FIXED rows CLAUDE.md requires and one `expert/CHANGELOG.md` row), 1 rejected (D10.138: optional, no proposed text, and the article could not be read here). Written by the lead: six report and expert-file edits (firmware 01, turnip-adreno830 sources, adreno-830 custom-drivers note, expert mesa/04, mesa/11, dxvk/03), seven STALE-FIXED rows and the CHANGELOG row. `check_anchors.py` shows no new error in the edited expert files (the one error each in `CHANGELOG.md` and `mesa/04` was there before).

**Groups J27 and J28** (36 partly lines; J28's were link 13's): 36 edits proposed, none held, dry run clean; three more outside changes (`expert/fex/08` line 84, `expert/fex/09` lines 88 and 205). Verifier Y14 reads them before the lead writes them. **Cost on Pro** (MEASURED, the owner's readings): the wave of three agents (181k, 215k and 189k tokens) moved the 5-hour window from 30 % to 66 % and the week from 5 % to 11 %: about 10–12 window points and 2 weekly points an Opus/high agent with the lead's share (ESTIMATED from one wave).

**J27 and J28 written (7 Dec, resume 17).** Verifier Y14 read all 53 line edits (52 accepted, 1 amended: D13.115) and the three outside changes (1 accepted, 2 amended). Written: 53 edits ([W4-J27-J28-verified.jsonl](W4-J27-J28-verified.jsonl); `chain fold --write`, 0 problems, `chain check` holds), the three changes to `expert/fex/08` and `expert/fex/09`, three STALE-FIXED rows and one CHANGELOG row. **Not yet run after this write:** `chain index --write`, `chain prep`, `chain inbox --write`, `chain plan --write`, `chain verify`, the kit tests and the anchor checker on the two fex files. Stopped at the 5-hour window's 97 % line (the owner's reading: window 97 %, week 16 %). **Left:** groups J29–J47 (19 fixer groups, about 10 verifiers), the kit fault in `fold.py resolve()`, steps 7 and 8.

## The fixes, third part (7 Dec, resume 18): groups J29–J47, fixers only

**Before them.** Resume 17's regenerations, run first: `chain index --write`, `chain prep`, `chain inbox --write`, `chain plan --write` found every generated file current; `chain verify` 20 pass, 0 fail, 3 skipped (network); `chain check` holds; the 376 tests pass; `check_anchors.py` on `expert/fex/08` and `09`: 0 errors.

**Fixers.** 19 Opus/high fixers, one a group ([FIX-BRIEF.md](FIX-BRIEF.md); the trees at the pins), all at once: 342 rows, 336 edit, 4 none (D14.48, D16.42, D19.246, D19.294), 2 hold (D18.361: two earlier reads of Banana Native's `GameActivity.java` at v0.3.54 disagree and the mirror was refused here; D20.58: whether Perfetto v59.2 exists needs a fresh read of its CHANGELOG). 486 edits in `fixout-J29/edits.jsonl` to `fixout-J47/edits.jsonl`, about 30 of them on lines outside the groups (mostly marks moved to the line that holds the fact); new lines for full pages in `fixout-J31/newlines.tsv` (D14.60) and `fixout-J45/newlines.tsv` (D19.199, D19.263). Every dry run: 0 problems. **Nothing is written yet**: the verifiers read them first.

**For the verifiers and the write:**
- Page room is shared: link 14's first page had 11 bytes left (J30 adds 10, J31 adds 3: together over); link 18's page 3 takes J40's 2.9 KB of about 4.2 KB, with J38 and J41 on the same link; link 19's page 3 is near full (J45 kept its edits short). Check `chain plan` on the merged set before `--write`.
- Two edits of one cell fail the write: D19.114's mark (J46 names it, J44 edits it) and any other pair the merge finds.
- Edits that rest on reads this container lacks (the fold record's GameNative, Banana Native and Banana mirror reads): J37 (eleven D17 lines), J38 (D17.104, D18.51; D18.18's line ranges left), J40 (six D18 lines), J41 (D18.232, D18.233, D18.290), J34 (D14.393's GameNative hash). J30 read one upstream page on the web (D13.365).
- Proposed changes outside the chain (the `outside` column of each `notes.tsv`): `research/STATE.md` (build 5's line, J38), `research/fps/06` line 134 (J39), `kit/wine/tools/d3d12probe/README.md` (J29), `research/adreno-830/notes/translation-layers.md` line 118 (J35), `research/upstream-dxvk/10` section 4 (J34), `expert/dxvk/01`, `02`, `03`, `04`, `05`, `08`, `09` (J31, J32, J33), `expert/dolphin/05` and `chain/exam/grading/dolphin.md` (J43); J40 leaves reports 04 and 07 to the lead. Each needs a verifier and, where it corrects a statement, a STALE-FIXED row.
- C5.9 still says build 5 is "not built" on a page with about 15 bytes left (J38): the lead's call.
- A second kit point: `chain fold`'s `cell_text` turns runs of spaces into one, so text with two spaces inside (gtest's banners, DXVK's `Driver   :` label) cannot be written as it is (J46, J32).

**Cost on Max** (the owner's readings, MEASURED: 5-hour 1 % to 38 %, weekly 0 % to 7 %; the 19 fixers' 3,262,463 tokens, MEASURED, 141,964 to 205,954 each, plus the lead's small share): about 88,000 tokens a 5-hour point and 466,000 a weekly point, about 1.95 five-hour points and 0.37 weekly points an Opus/high agent (ESTIMATED from this one wave). The roughly 10 verifiers left: about 20 five-hour points and 4 weekly points (ESTIMATED).

**Next:** the owner moves the work to a Claude Code session, which gathers its own readings there: verifiers for J29–J47 (two groups each, [VERIFY-BRIEF.md](VERIFY-BRIEF.md)), merge (`tools/merge_verdicts.py`, dry run), page room, write, the outside changes with their STALE-FIXED rows, then the regenerations and tests.

## The fixes, the end (7 Dec, resumes 19 and 20, Claude Code)

**Verifiers.** Y15–Y24 (Opus/high, two groups each, [VERIFY-BRIEF-J29-J47.md](VERIFY-BRIEF-J29-J47.md)) read J29–J47's 486 edits: 451 accept, 33 amend, 2 reject; 3 new lines; 37 outside rows. Written ([W4-J29-J47-verified.jsonl](W4-J29-J47-verified.jsonl); D14.3 worded shorter for page room): 484 edits, the new lines D14.447, D19.387 and D19.388, D6.110 (build 5 plus patch 0016 on `refs/builds/banana-f7` since 7 Dec; C5.9, STATE.md, STATE.fixes.md and check V42 follow it), and the 37 outside changes with 17 STALE-FIXED and 3 corrections-log rows.

**J48.** One Opus/high fixer took the verifiers' 18 notes for the lead ([fixout-J48](fixout-J48/): 13 edits, 0 hold); verifier Y25 accepted all 13 and amended 6 of the 9 outside rows (report 04 credits PR #6047, not #6048, with the inlined 128-bit division, and `dc zva` on Oryon is slow around barriers and overlapping stores, not a stall; FPS 06's bottom line now says memory most likely ended the sessions). Written: the 13 edits ([W4-J48-verified.jsonl](W4-J48-verified.jsonl)), research/04 lines 20 and 43, research/fps/06 lines 11, 26, 79 and 261, two STALE-FIXED rows and one corrections-log row. Left for the owner: whether dates are written in UTC (two FEX commits read a day later in UTC than in git's own dates: D13.345). J48's notes on D17.104, D18.133 and D20.24 are not edits and stay open.

**The kit.** One Opus/high agent fixed `chain fold`'s two faults, test first ([kitfix/NOTES.md](kitfix/NOTES.md)); the lead applied the patch: an earlier fold's ID is rewritten in free text only when the run's decisions name it, and spaces inside backticks are kept. FOLDING.md states the rule. 378 tests pass.

**Checks after the write:** `chain check` holds, `chain verify` 20 pass, 0 fail, 3 skipped (network), the indexes, staged list and plan regenerated, 378 tests pass. The 22 unreadable and 11 held lines stay held (D18.361 and D20.58 too) until a source is reachable. Step 6 is done; step 7, the Sonnet pass, has started ([BRIEF-S.md](BRIEF-S.md)).
