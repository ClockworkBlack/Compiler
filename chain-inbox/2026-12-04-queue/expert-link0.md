# expert, link 0: the expert notes' rules of evidence and exclusions

> **Slice:** `expert-link0` · **Prefix:** `QC` · **Sections:** 2 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 1 of 1 data lines (as staged: 5 of 8) (repo)

> **Folded into the chain on 6 Dec 2026:** QCD1 and QCD2 are chain D4.49, QCD3, QCD4 and QCD6 are D4.50, QCD5 is D4.51, QCD7 and QCD8 are D4.52; QCL1 is L4.20.

These two sections set how far the expert notes under `expert/` can be trusted when their lines enter the chain; they belong to no game link, so the chain's own method section (`chain/README.md`, "Keeping it true") is where they fold in. The finding that matters for folding: the anchor checker proves only that a name exists at the pin, and it checks a code-span word only when it looks like code (four or more characters with an underscore, an inner capital, or six or more capitals), so a short or single-word symbol is never checked. An expert line's `[src]` therefore still needs a re-read before it is trusted as a chain fact.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| 2. Rules of evidence | [expert/CONVENTIONS](../../expert/CONVENTIONS.md), section 2 | QCD1–QCD6 | — |
| 6. Never in these files | [expert/CONVENTIONS](../../expert/CONVENTIONS.md), section 6 | QCD7, QCD8 | — (CLAUDE.md's privacy rule covers the personal details) |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| QCD8 | The expert notes cap upstream excerpts at 25 lines and name each project's licence in `expert/README.md` | [doc] | repo | [expert/CONVENTIONS](../../expert/CONVENTIONS.md), section 6 (and section 5); `expert/README.md` | no link: method; GPL and MIT excerpts in a public repository stay short |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|

## Corrections found

None.
