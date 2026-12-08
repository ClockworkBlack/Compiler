# Brief: step 6, the first full check of a batch of chain lines

Repository `/home/user/Compiler`, branch `ccr-5756739d-dxf694`: a public research repository about running games on the owner's Galaxy Z Fold 7. Step 6 of [the merge plan](../PLAN.md) checks every chain line added or changed since the audit of 3 Dec at its sources. **You read and report; you edit nothing in the repository but your output folder.** The lead reads every line you flag again at its sources and writes the corrections. The owner's rule is zero errors: report what you find, and say "unsure" rather than guess.

## Read first

- `chain/README.md`: "How to read it" (IDs, labels, marks) and the spine.
- `CLAUDE.md`, "Working rules": the labels and "newer evidence wins".
- Before computing from data or configuration, read the documentation beside it and use its definitions.

## Your batch

A TSV in this folder, `batch-<name>.tsv`, with the columns `id`, `page`, `kind` (`new` since 3 Dec, or `changed` since then), `header` (the table's column names) and `row` (the line's full table row). **The `row` cell is the text under check.** Judge it against its sources and the chain's other lines. Do not diff it against the chain page's copy: that is no check of the sources.

## Per line

1. **Read its source.** The Source cell (data) gives a report and section, a log, a manifest, the kit's code or a patch; links resolve from the chain page's folder (`chain/`). Read the cited section itself. Check every number, unit, date, version, commit hash, name and menu path, including those inside a "Was:" quote (the replaced text a marked line keeps: check it against the replaced line's own sources) and chip or model names (wave 2 missed figures in both), and the version number inside a name (Android 16, One UI 9, Adreno 830, Mesa 26.3, DXVK 2.4.1, Dolphin 2609b: wave 3 missed an Android version changed in a line's first cell).
   - Upstream code, read-only (`git log`, `git show`, `grep`; never fetch or check out): Mesa, DXVK, FEX and Dolphin at the pins in `expert/pins.json`, in `~/.cache/expert-src/{mesa,dxvk,fex,dolphin}` (cloned at the pins by `expert/tools/fetch_sources.sh`; from wave 4d on they are present: use them, and say "src:" with the file and line). If a tree is missing, check the line in its report and write "report only".
   - A source you cannot open or find: verdict `unreadable`, saying what you tried.
2. **Check the label.** It is the weakest of the line's parts: [F7] only for the owner's phone's own logs and reads; another person's Fold 7 is [F7-other], saying whose; [8E] another 8 Elite device, naming it; the lead's or a report's arithmetic is [inferred]; a raw Gemini figure (reports 09, 10) never stands unchecked.
3. **Check its logic** (L, C, S, B, O lines): `python3 kit/f7.py chain show ID` for each ID in From or Rests on. The step must follow from those lines as they stand now; a line that rests on a replaced, answered or withdrawn line must name the new one or write "ID (replaced)". A conclusion's status, a setting's state and a build's stage must fit the evidence.
4. **Check it is still true.** `python3 kit/f7.py chain find WORDS` (two or three phrasings, with its distinctive figures) and `uses ID`. If a newer line or the phone's own logs contradict it, or answer an open item, it is stale: say which line. A mark ("Replaced by", "Refined by", "Answers" and the like) must name a line that does what the mark says.
5. **Decide the verdict:**
   - `ok`: every figure, name and step checks out at its source, the label fits, and nothing newer contradicts it;
   - `wrong`: a figure, name, date, label, source pointer or step is wrong; give the source's version;
   - `partly`: true in substance, but a detail is wrong, missing or overstated, or the line no longer stands alone;
   - `stale`: a newer line contradicts or answers it and it carries no mark;
   - `unsure`: you could not settle it; say why;
   - `unreadable`: its source cannot be read here.

## Output

In your output folder, `handoff/2026-12-06-merge/step6/out-<name>/`, write **`rows.tsv`** with the header `id	verdict	sources_read	finding	fix`, one row a line, in the batch's order:
- `sources_read`: the file and line or section you read (`research/12-fold7-heat-fix/logs/...:L120`; `src: mesa src/freedreno/vulkan/tu_device.cc:1234 at the pin`; "report only" where it applies);
- `finding`: "none" for `ok`; otherwise what is wrong, quoting the source;
- `fix`: "none" for `ok`; otherwise the exact replacement text for the cell or cells at fault, or the mark to add.

**Write as you go:** append each row the moment you decide it, never all at the end, so a stop loses nothing. If the file exists when you start, carry on after its last row.

## Rules

- If a command is refused by the permission check, say so in your reply and do not find another route.
- Edit nothing in the repository but your output folder. Never commit or push.
- Keep any script you write in `tmp/` inside your own output folder, never in a shared scratchpad: other agents run at the same time.
- The repository is public: no personal details, time zones or game material in your rows. No model names.
- **Reply in 5 lines at most:** your file's path; the count of each verdict; the IDs of every line not `ok`.
