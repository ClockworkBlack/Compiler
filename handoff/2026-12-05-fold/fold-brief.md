# Brief: fold a batch of staged queue lines into one new chain link

Repository: /home/user/Compiler (a public research repo about running games on a Galaxy Z Fold 7). Read first: `CLAUDE.md`, `chain/README.md`, `chain-inbox/README.md` (the form of a staged line), and in `chain/22-queue-findings-4-dec.md` the rows D22.32–D22.75, L22.11–L22.20, O22.7, O22.8, M22.4 as the model of the form and tone (a pilot folded those the same way and was checked; copy its style).

**Upstream clones you can read:** the folder your task names (`expert-src/` in the lead's scratchpad) holds git clones of dolphin, dxvk, fex and mesa at the pins in `expert/pins.json` (read-only: use git log, git show, git tag --contains, grep; never fetch, checkout or edit). Check a commit hash, date, tag or code claim there when the report alone does not settle it.

**Model and effort (measured 6 Dec, `MODEL-EVAL.md`):** a fold runs on Sonnet at its default effort, and every folded link then gets a full second check. Use Opus for a fold only where a Sonnet fold of the same topic needed fixes in more than 10 % of its rows.

## Your job
You own ONE link file (named in your task, already created with empty tables) and the slice files listed in your task, in `chain-inbox/2026-12-04-queue/`. For every staged line in your slices:
1. Is it already in the chain, in links 1–22 or in another queue link (23–44)? Search with `python3 kit/f7.py chain find WORDS` (and `show ID`). If yes, do not fold it; note which chain line holds it (a line of links 1–22 by ID; a line of links 23–44 as "held by queue link NN", without its ID). If the staged line is newer or more exact than the chain line, fold it and list the change under "What this link changes in earlier links" (do NOT edit the earlier link).
2. If not: open the source it cites, at the file and section, and read it. Fold only what the source actually says: check every number, date, version, commit hash, name and menu path. Drop or flag anything you cannot find; never fill a gap from memory. Where the staged line got something wrong, fold the corrected fact and say so in your report.
3. Write the chain row in your link: data rows `| DNN.k | Fact | Label | Source |` with the research label ([F7], [8E], [other], [doc], [vendor], [report], [inferred], [lead]; your own arithmetic is [inferred]) and a Source cell in the chain's citation form, a relative link from `chain/` and then `, section N` or `, "Heading"` (e.g. `[fps/02](../research/fps/02-fold-7-heat-power-and-samsung-limits.md), section 1.7`). End the Fact cell with the staged ID in brackets, e.g. `(XUD14)`. One fact per row, tight wording, about 300 bytes.
   - Logic rows `| LNN.k | From | Therefore |`: From names the chain IDs it follows from.
   - Open items `| ONN.k | The missing data | How to get it | Needs | We expect | It decides |`: "It decides" must name at least one ID.
   - If a slice has settings or builds you need to fold, add a `## Settings` table `| ID | Setting | Where | Effect | State | From |` (State starts with: in use, untested, unknown, ruled out or not available; a "no" must say "reopen if ...") or a `## Builds` table `| ID | Build | Rests on | Proof | Status |` (Status starts with idea, specified, built, run, proven or rejected), placed after Logic. Prefer folding a staged conclusion as a logic row.
   - IDs: number from 1 in your own link (D23.1, D23.2, ...; L23.1 ...). Never use or name an ID from links 23–44 other than your own: those links are being written in parallel by other agents and their IDs are not final. Name lines of links 1–22 freely.
4. Sections that staged nothing new, and staged lines already held: cite their sections in one or more map rows `| MNN.k | Topic | Read | What is there |` (see M22.4), so every section of your slices is cited by some chain line and leaves the queue.
5. Under each slice file's meta block, add a note in the form `> **Folded into the chain on 6 Dec 2026:** XXD1 is chain D23.1, ...; XXD3 is held by D14.2; section 8 staged nothing new and is cited from M23.1.` Do not delete anything in the slice.

## Rules
- Edit only your link file and your slice files. Never edit other chain links, `chain/README.md`, `research/STATE.md`, reports, `banana/` or anything else. Do not commit or push.
- Do not run `chain index --write` or `chain inbox --write` (shared generated files; the caller runs them). Run `python3 kit/f7.py chain check` when done: it checks all 44 links, and other agents are editing theirs, so fix every problem in YOUR file and ignore the others.
- `python3 kit/f7.py chain inbox --check chain-inbox/2026-12-04-queue/FILE` must still pass for each of your slices.
- Your link must stay under 57,344 bytes (aim for under 52,000). If you get near it, stop folding, and report which slices or lines are left.
- The repository is public: no personal details (account names, serials, signer hashes, dump paths, time zones).
- Accuracy over speed: a line you are not sure of is better left out and reported than folded wrong.

## Report (under 400 words)
Staged ID to chain ID per slice; lines not folded and why (held by which ID, or not found at the source); every place the staged line or the chain was wrong; the link's final size; the result of `chain check` for your file.
