# research/adreno-830, link 18: Banana Native's driver choice and Turnip switches

> **Slice:** `research-adreno-830-link18` · **Prefix:** `XS` · **Sections:** 1 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 0 of 0 data lines (as staged: 1 of 2)
>
> **Folded into the chain on 5 Dec 2026:** XSD1 is chain D12.331, XSD2 is D12.332 and XSL1 is L12.70 (it leans on D12.42 and S12.9, which hold the `debug.mesa.tu.debug` route that XPL2 staged in another slice). The custom-drivers note's item 3 correction (patch 0003 is in the README, not release 0.1.1) is in D12.332.

The section's driver advice for Ocarina is already in the chain (System for run A, an 891.x only as a later A/B, the silent fallback). What it adds is a route for Turnip switches in an app without a variables screen, and that route is weaker than the note says: the switch default it names is Swap2-Turnip's README patch 0003, but the released Swap2-Turnip 0.1.1 lists patches 0001, 0002, 0004 and 0005, not 0003. So the only route left for Banana Native is the `debug.mesa.tu.debug` property (staged in this queue as XPL2).

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| Banana Native: Ocarina | [adreno-830/notes/custom-drivers](../../research/adreno-830/notes/custom-drivers.md), "Banana Native: Ocarina" | XSD1, XSD2, XSL1 | D3.22, C3.1, L3.15, D18.13, D18.17, L12.19, S12.7, O12.10, S12.9, D12.39, D12.52 |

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

- custom-drivers.md, "Banana Native: Ocarina", item 3, names "a driver with a built-in default (Swap2-Turnip patch 0003)" as a route for Turnip flags. The same note's release feed (Q2, "Swap2-Turnip") and the repository's source pool (`research/pool/data/projects.json`, v0.1.1: "with four patches") give 0.1.1 as 0001, 0002, 0004 and 0005: patch 0003 is in the README, not in the released build. Staged as XSD1 and XSL1.
