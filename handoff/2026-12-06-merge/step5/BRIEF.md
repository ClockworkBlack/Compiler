# Brief: step 5, propose fold decisions for a batch of staged lines

Repository `/home/user/Compiler`, branch `ccr-5756739d-dxf694`: a public research repository about running games on the owner's Galaxy Z Fold 7. Step 5 of [the merge plan](../PLAN.md) folds the staged lines still in `chain-inbox/` into the chain. **You read and propose; you edit nothing in the repository.** You write a decision file. The lead checks your decisions at their sources and writes them with `chain fold`. The owner's rule is zero errors: a line you are not sure of is better held, with the reason, than folded wrong.

## Read first

- `chain/README.md`: "How to read it" and the spine.
- `chain-inbox/FOLDING.md`: the decision, the gates, the cells, the marks and the decision file. Follow it exactly.
- In `chain-inbox/README.md`, only the part on the form of a staged line.

**The chain now has links 1–20.** Links 21–45 were retired on 6 Dec and their lines moved into links 1–20.
- `python3 kit/f7.py chain show OLDID` answers an old ID (such as D45.8) with its new line.
- Where a staged line's Belongs to names a retired link or one of its IDs, use the topic link and the new ID.
- Never name an ID of links 21–45 in a cell.

## Your batch

A TSV with these columns: staged ID, kind, slice file, line, and the link the line names (blank if none). Take data lines first, then logic, conclusions and open items.

## Per staged line

1. **Read the staged row** in its slice file, with:
   - the slice's meta block;
   - its "Sections read" row;
   - any note "Folded into the chain on 6 Dec 2026". Such a note may say a line is "held by" a chain line or "is chain X"; check that claim again before you rely on it.
   - the line's row in `chain-inbox/HELD.tsv`, if it has one. That row records an earlier session's reason to keep the line staged (most say "out of scope: ..."). Read the reason again against the source and the chain. Where it still holds, decide **hold** with the same reason and add "(confirmed 6 Dec)". Where it no longer holds, decide afresh and say why in `checked`.
2. **Read the cited source** at its file and section. Links resolve from the slice file's folder. Check every number, unit, date, version, commit hash, name and menu path.
   - For a `src` line, check it at its origin too, in the upstream clones. These are read-only: use `git log`, `git show`, `git tag --contains` and `grep`; never fetch, check out or edit.
     - Mesa, DXVK, FEX and Dolphin at the pins in `expert/pins.json`: `~/.cache/expert-src/{mesa,dxvk,fex,dolphin}`. The lead runs `expert/tools/fetch_sources.sh ~/.cache/expert-src` (pinned, the default) before any agent starts; if a tree is missing there, say so in `checked` and check the line in its report ("report only").
     - GameNative master as of 6 Dec: a clone the lead names in your task, if any; otherwise "report only".
   - For a `repo` line, check it in the repository file: a log, a manifest, the kit's code or a patch.
   - For a line you can read only in its report, say "report only" in `checked`.
3. **Read the judge's verdict.** Find the line's entry in `chain-inbox/judge/lines/<its folder>.json`, then look for it in `chain-inbox/rejected-data/lines.json`. If the judge failed the line or could not tell, `checked` says why it folds anyway; otherwise the line holds. Most lines are "not graded".
4. **Compare it with the chain:**
   - `python3 kit/f7.py chain find WORDS`: try two or three phrasings, with the line's distinctive figures and names;
   - `show ID` and `uses ID`;
   - the chain IDs its Belongs to names.

   The newer evidence wins, and the phone's own logs win over everything.
5. **Decide**, by FOLDING.md:
   - **held:** a standing chain line already holds every figure and name. `same_as` names that line.
   - **fold:** it goes in. Where it is newer than a chain line or corrects one, give a mark: replaced, partly replaced, answered, withdrawn or refined. Give an **edit** for each line that rests on a line you mark replaced, answered or withdrawn.
   - **hold:** it stays staged, with the reason.

## Scope and the three rules of the blind test

The blind test of 6 Dec ([blind/](blind/README.md), 264 lines read by two arms and a gold) found that most wrong decisions broke one of these. They are rules, not judgement calls:

- **Hold only lines about the repository's own files.** A line whose whole subject is the project's own notes, reports or folders (what a note covers or leaves out, how a folder is laid out, how many files a README lists, a naming or writing convention) and which states nothing about the phone, a game, a driver, an app, a library or a method of measuring them is out of scope: **hold**, with the reason "out of scope: about the repository's own notes". **A fact about a driver, app, library, game or the phone folds, even when it comes from a note that is itself a method note**; so does a line about the kit's behaviour that a chain line depends on. When in doubt between hold and fold for a fact about the outside world, fold it. **This never overrides a HELD.tsv reason that still holds:** library, compiler or emulator internals (a FEX source detail, a Mesa debug switch, a code path no game here uses) that bear on no setting, behaviour or version of running the games on this phone stay held as "out of scope" (confirmed 6 Dec), as step 1 says.
- **Never fold a raw Gemini figure.** A figure or claim whose only origin is report 09 or 10 (or their working notes), which no later track or source has checked, holds: "unchecked Gemini claim". Marking it "unchecked" in the fact does not make it foldable. Report 13's raw 01 enters only as [lead].
- **Held means every figure and name.** Decide **held** only when the standing chain line (or the lines you name, together) already has every figure, name, date, version and condition of the staged line. If one is missing, fold the staged line and mark the chain line refined; say in `checked` which detail the chain line lacks. Before you fold, search for it: a fold that repeats a standing line is an error too.
- **Fold the verified figures.** Where a note has a later verification, correction or "checked" file, fold its figures, never the note's earlier claim, and add that file to the source. Keep every identifier the source gives (hashes, blob IDs, function names): if one looks wrong, check it at its origin before you leave it out.

## Writing a fold

**Cells** use the link's lower-case column names:

| Kind | Cells |
|---|---|
| D | `fact`, `label`, `source` |
| L | `from`, `therefore` |
| C | `from`, `conclusion`, `status` |
| O | `the missing data`, `how to get it`, `needs`, `we expect`, `it decides` |

- **One fact a data line**, about 300 bytes or less, standing alone: a reader who sees only it must know which phone, run, build, version and date it is about. A staged line that joins facts is folded as `parts`.
- **Write the source's version**, never the staged text's where they differ, and say so in `checked`. Fill no gap from memory.
- **No staged-ID marker** (such as "(QAD3)") at the end of a cell: `FOLDED.tsv` keeps the trail.
- **Label:** the weakest of the line's parts, from the project's set ([F7], [F7-other], [8E], [other], [doc], [vendor], [report], [inferred], [lead]). Your own arithmetic is [inferred]. [F7] is the owner's phone only. A figure from another device names the device.
- **Source:** the staged citation exactly as written in the slice. Its links resolve from the slice's folder and the tool rebases them. Do not rewrite the paths.
- **From, Rests on and It decides** name chain IDs, or staged IDs folded in the same file.
  - Where a line rests on a staged line that you **held**, name the chain line it was held as.
  - Where it rests on a staged line that you **hold**, hold it too.
  - An open item's It decides names at least one ID.
- **Marks:** `"marks": [{"id": "D5.3", "how": "partly replaced", "note": "..."}]`.
  - The note is short and names no IDs. The tool writes "Partly replaces D5.3: note." at the end of the new line's text, so do not write that sentence yourself.
  - Mark "replaced" only when the new line restates the whole of the old one.
- **Which link:** the first one the line's Belongs to names, unless the spine shows that a later one fits better (say why in `checked`). A line that names no link goes where the spine puts its topic.
- **`checked`** says where you read it: the file and line, or the section, plus anything that differed or was corrected. Example: `src: mesa src/freedreno/vulkan/tu_device.cc:1234 at the pin; report section 3.2 read again`.

## Output

Write two files in the output folder your task names, which is in the repository (`handoff/2026-12-06-merge/step5/out-<batch>/`). **Write as you go:** append each decision and its notes row the moment you decide a line, never all at the end, so a stop loses nothing. Before you start, read both files if they exist: a line already decided there is done, so carry on from the next one. The files:
- **`decisions.jsonl`**, in FOLDING.md's schema: one decision a line, in the order you decide them (the lead's script sorts them).
- **`notes.tsv`**, one row a staged line, with the header `staged	action	link	compared_with	discrepancy	sure`:
  - **compared_with:** the chain lines you compared it with;
  - **discrepancy:** where the staged text and the source differ, or "none";
  - **sure:** `yes`, or `no: why`.

Then run `python3 kit/f7.py chain fold <output folder>/decisions.jsonl`, **without `--write`**: it checks every decision and writes nothing. Fix every problem it names, and send its last lines in your reply.

## Rules

- **If a command is refused by the permission check** (the dry run, for one), say so in your reply and stop trying: do not copy the working tree or find another route.
- Edit nothing in the repository but your output folder: not the chain, the slices, STATE.md, reports or `banana/`.
  - Write only in your output folder.
  - Never run `--write`, commit or push.
- The repository is public. Put no personal details in a cell (account names, serials, signer hashes, dump paths, time zones) and no game material.
- No model names in any cell.
- **Reply in 5 lines at most:**
  - your two files' paths;
  - the counts of fold, held and hold;
  - the dry run's result;
  - the lines you are not sure of.
