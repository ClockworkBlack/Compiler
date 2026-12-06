# expert, link 0: the expert notes' rules of evidence and exclusions

> **Slice:** `expert-link0` · **Prefix:** `QC` · **Sections:** 2 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 5 of 8 data lines (repo)

> **Folded into the chain on 6 Dec 2026:** QCD1 and QCD2 are chain D23.54, QCD3, QCD4 and QCD6 are D23.55, QCD5 is D23.56, QCD7 and QCD8 are D23.57; QCL1 is L23.17.

These two sections set how far the expert notes under `expert/` can be trusted when their lines enter the chain; they belong to no game link, so the chain's own method section (`chain/README.md`, "Keeping it true") is where they fold in. The finding that matters for folding: the anchor checker proves only that a name exists at the pin, and it checks a code-span word only when it looks like code (four or more characters with an underscore, an inner capital, or six or more capitals), so a short or single-word symbol is never checked. An expert line's `[src]` therefore still needs a re-read before it is trusted as a chain fact.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| 2. Rules of evidence | [expert/CONVENTIONS](../../expert/CONVENTIONS.md), section 2 | QCD1–QCD6 | — |
| 6. Never in these files | [expert/CONVENTIONS](../../expert/CONVENTIONS.md), section 6 | QCD7, QCD8 | — (CLAUDE.md's privacy rule covers the personal details) |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| QCD1 | The expert notes' rule: every statement about Mesa, FEX, DXVK or Dolphin code is read in the pinned tree of `expert/pins.json` by the session that writes it (Mesa `d6cc2dc2e495`, FEX `efe2bb7c6373`, DXVK `736e80bedeb4`, Dolphin `44f6a703cbf2`, all verified 3 Dec 2026); memory supplies search terms only | [doc] | repo | [expert/CONVENTIONS](../../expert/CONVENTIONS.md), section 2; `expert/pins.json` | no link: method; an expert `[src]` line is anchored to these four commits, not to the versions GameNative or Dolphin 2609b ship |
| QCD2 | The expert notes' labels: `[src]` (read at the pin, with a path and symbol), `[log]` (git history, with a hash), `[doc]` (project documentation), `[web]` (another page, with its date), `[F7]`, `[other]`, `[inferred]`, `[lead]`. `[src]`, `[log]` and `[web]` are finer splits of the FPS research's `[doc]` | [doc] | report | [expert/CONVENTIONS](../../expert/CONVENTIONS.md), section 2 | no link: method; maps every expert `[src]`, `[log]`, `[web]` to the chain's `[doc]` when folded |
| QCD3 | The expert notes mark defaults, numbers, units, flag names, environment variables, option names, versions, orderings and "always"/"never" as the claims to check against the line that sets them; where source and documentation disagree, the source wins and the note says so | [doc] | report | [expert/CONVENTIONS](../../expert/CONVENTIONS.md), section 2 | no link: method; the same check list this queue uses |
| QCD4 | The expert notes cite a path and a symbol, never a line number; `expert/tools/check_anchors.py` reports a code span of the form `file.ext:NN` as an error ("line numbers rot") | [doc] | repo | [expert/CONVENTIONS](../../expert/CONVENTIONS.md), section 2; `expert/tools/check_anchors.py`, `check_file()` | no link: method; an expert anchor survives a pin move; a chain Source cell to an expert note should cite its section, not a line |
| QCD5 | `expert/tools/check_anchors.py` checks five things at the pin: a path in a code span exists, an identifier occurs in the tree, a commit hash is in the local history, a `src=` fence is verbatim, and a link to another note resolves. It checks an identifier only when `code_like()` accepts it: four or more characters after stripping underscores and either an underscore, a lower-to-upper change, or all capitals of six or more; it cannot tell whether a sentence is true | [doc] | repo | [expert/CONVENTIONS](../../expert/CONVENTIONS.md), section 2 (and section 4); `expert/tools/check_anchors.py` (module docstring, `code_like()`) | no link: method; a passing checker does not make an expert fact `src`-checked; short names such as `Shutdown` or `CPU` are never tested |
| QCD6 | Each expert note must end with "Not covered" and corrections go in `expert/CHANGELOG.md`; newer evidence wins, as in the rest of the repository | [doc] | repo | [expert/CONVENTIONS](../../expert/CONVENTIONS.md), section 2; `expert/CHANGELOG.md` exists | no link: method; the changelog is where an overturned expert fact is recorded before the chain line changes |
| QCD7 | The expert notes exclude the owner's personal details (names, e-mail, account names, serials, device paths holding a user name, time zones), all game material (binaries, assets, dumps, keys, firmware, captured shaders, generated code), GPU driver blobs and proprietary headers, long upstream code, AI model names and versions, people except as the tree names them, and rumour (a forum post is `[lead]` at most) | [doc] | report | [expert/CONVENTIONS](../../expert/CONVENTIONS.md), section 6 | no link: method; matches CLAUDE.md's rule; adds "no AI model name" and "forum post = lead" |
| QCD8 | The expert notes cap upstream excerpts at 25 lines and name each project's licence in `expert/README.md` | [doc] | repo | [expert/CONVENTIONS](../../expert/CONVENTIONS.md), section 6 (and section 5); `expert/README.md` | no link: method; GPL and MIT excerpts in a public repository stay short |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|
| QCL1 | An expert note's `[src]` is a writer's read at the pin, and its anchor check proves only the names; when a chain line rests on an expert value (a default, a flag, an ordering) the folding session should re-read it at the pin or keep the line `[doc]` with "read in the expert note" | QCD1, QCD3, QCD5 | no link: method; guards links 12–14 and 19 against an unchecked expert value |

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|

## Corrections found

None.
