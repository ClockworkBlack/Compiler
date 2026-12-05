# research/pool, link 0: how far to trust each pool line

> **Slice:** `research-pool-link0` · **Prefix:** `YT` · **Sections:** 1 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 1 of 1 data lines
>
> **Folded into the chain on 5 Dec 2026:** YTD1 is chain D22.34 and YTL1 is L22.11. Nothing left out.

The pool uses only the project's labels, but narrows two of them: an issue, open pull request or user page is [report], and a press item, read only as a headline, is [lead] until the article is opened and checked. Nothing in the pool is a measurement on the phone. The section belongs to no link; it states how a pool line may enter the chain.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| How far to trust each line | [pool/README](../../research/pool/README.md), "How far to trust each line" | YTD1, YTL1 | the label set in [chain/README](../../chain/README.md), "How to read it" rules (line 9) |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| YTD1 | The pool's labels: [doc] for a project's own release, tag, merge or file (what the project did, not what it means for the Fold 7); [vendor] for a company's own channel (Samsung's firmware server and security bulletins, Rockstar's Steam announcements, the Android blog); [report] for an issue, an open pull request or a user's page (a claim, not checked); [lead] for press, of which only the headline was read. None is a measurement on the phone; a figure becomes [F7] only when the phone's own logs show it. | [doc] | repo | [pool/README](../../research/pool/README.md), "How far to trust each line"; the label set in `CLAUDE.md` and `chain/README.md` line 9 | no link (the chain's intake rules) |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|
| YTL1 | A pool line can enter the chain only at its own label or lower: a press item stays [lead] until the article is opened and its claim checked at the source, and no pool line can carry [F7]. | YTD1 | no link (the chain's intake rules) |

## Open items

None.

## Corrections found

None.
