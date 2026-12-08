# expert, no link: how the expert notes are written, checked and refreshed

> **Slice:** `expert-nolink` · **Prefix:** `JJ` · **Sections:** 8 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 0 of 0 data lines (marked `src` or `repo`)

These eight sections are the expert folder's own method: who the notes are for, the shape of a note, how a pin is moved and how a large refresh is split between writers and checkers. They hold no fact about the phone, a driver or a game that the chain lacks. The per-project rules for AI tools that the folder's README sums up are already staged from the upstream files themselves. One count in the refresh guide does not match Mesa's history (below).

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| 1. Who reads these files | [expert/CONVENTIONS](../../expert/CONVENTIONS.md), section 1 | nothing new: method only (the reader the notes are written for) | — |
| 3. The shape of a file | [expert/CONVENTIONS](../../expert/CONVENTIONS.md), section 3 | nothing new: method only (a note's header block and section order; the pins are staged as QCD1) | — |
| 8. Keeping the files current | [expert/CONVENTIONS](../../expert/CONVENTIONS.md), section 8 | nothing new: method only (points to REFRESH.md) | — |
| What the assistant may do in each project | [expert/README](../../expert/README.md), "may do in each project" | nothing new: Mesa's rules staged as WLD5, WLD24, WUD19; FEX's as part of VWD3; DXVK's as QFD1–QFD3; Dolphin's as QZD6, QZD7 | D14.34 (DXVK's AGENTS.md bars agents from issues and pull requests) |
| 1. The model in one screen | [expert/REFRESH](../../expert/REFRESH.md), section 1 | nothing new: method only (pins.json, a note's Pin line, the changelog) | — |
| 2. Steps | [expert/REFRESH](../../expert/REFRESH.md), section 2 | nothing new: method only (fetch, read the rules, git log over the Covers paths, run the checker, re-read, move the pin) | — |
| 3. What goes stale first | [expert/REFRESH](../../expert/REFRESH.md), section 3 | nothing new: Mesa's AI-rule history is staged as WMD1 and WUD19; the rest is method (see "Corrections found" for the count) | — |
| 4. Doing a large refresh with several agents | [expert/REFRESH](../../expert/REFRESH.md), section 4 | nothing new: method only (one writer per area, one refuting checker per two to four files, the anchor checker last) | — |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|

## Corrections found

- REFRESH.md section 3 says Mesa's AI and contribution rules "changed five times" between September and November 2026. Mesa's history at the pin (`d6cc2dc2e495`) shows `AGENTS.md` added by `015ae9847e` (landed 16 Sep 2026) and changed by seven more commits landing 15 Oct to 11 Nov (`953676afc5`, `827d538ed9`, `dfc21d4fad`, `8e21f0441f`, `2ddd691c20`, `482dee68a4`, `47d4c9ac15`), besides the contribution-guide changes `2a54dde047` (2 Sep) and `cd876c445d` (22 Oct). The count depends on what is counted; WMD1's "seven more commits" matches the history, "five" does not.
