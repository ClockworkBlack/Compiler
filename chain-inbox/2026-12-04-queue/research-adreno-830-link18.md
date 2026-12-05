# research/adreno-830, link 18: Banana Native's driver choice and Turnip switches

> **Slice:** `research-adreno-830-link18` · **Prefix:** `XS` · **Sections:** 1 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 1 of 2 data lines
>
> **Folded into the chain on 5 Dec 2026:** XSD1 is chain D22.44, XSD2 is D22.45 and XSL1 is L22.16 (it leans on D12.42 and S12.9, which hold the `debug.mesa.tu.debug` route that XPL2 staged in another slice). The custom-drivers note's item 3 correction (patch 0003 is in the README, not release 0.1.1) is in D22.45.

The section's driver advice for Ocarina is already in the chain (System for run A, an 891.x only as a later A/B, the silent fallback). What it adds is a route for Turnip switches in an app without a variables screen, and that route is weaker than the note says: the switch default it names is Swap2-Turnip's README patch 0003, but the released Swap2-Turnip 0.1.1 lists patches 0001, 0002, 0004 and 0005, not 0003. So the only route left for Banana Native is the `debug.mesa.tu.debug` property (staged in this queue as XPL2).

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| Banana Native: Ocarina | [adreno-830/notes/custom-drivers](../../research/adreno-830/notes/custom-drivers.md), "Banana Native: Ocarina" | XSD1, XSD2, XSL1 | D3.22, C3.1, L3.15, D18.13, D18.17, L12.19, S12.7, O12.10, S12.9, D12.39, D12.52 |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| XSD1 | Swap2-Turnip 0.1.1 (28 Nov 2026, a prerelease) is upstream Mesa 2648b2059f, the commit Turnip Gen8 V39 reports, plus four patches, 0001, 0002, 0004 and 0005, "For: Swap2-Native on Adreno 8xx phones with Android 16", tested on a POCO F7 Ultra (Adreno 830); 0.1.0 (23 Nov) had three and added the IMapper 5 backend. | [doc] | repo | [adreno-830/notes/custom-drivers](../../research/adreno-830/notes/custom-drivers.md), "Banana Native: Ocarina" | link 18: adds the base and patch set to S12.6 and D12.52; its base predates the 24 Nov private-memory fix (L12.6) |
| XSD2 | Swap2-Turnip's README describes patch 0003 as a build-time `TU_DEBUG` default, because "the app loads the driver before it sets the game's environment, so TU_DEBUG cannot be passed there", and patch 9003 as `TU_RP_NOWFI=1` (property `debug.mesa.tu.rp.nowfi`). | [doc] | report | [adreno-830/notes/custom-drivers](../../research/adreno-830/notes/custom-drivers.md), "Banana Native: Ocarina" | link 18: the reason a runner of this family cannot take Turnip switches from the game's settings; Banana Native's own order is unread |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|
| XSL1 | For Turnip switches in Banana Native (the Turnip arm of O12.7, never run A), a driver with a built-in `TU_DEBUG` default is not on offer: the released Swap2-Turnip lists no 0003, and no other build is known to carry one. The one route is `adb shell setprop debug.mesa.tu.debug …` before the app starts, untested on this phone (O12.6). | XSD1, XSD2, XPL2, O12.6, O12.7 | link 18: S12.9 as it applies to Banana Native |

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|

## Corrections found

- custom-drivers.md, "Banana Native: Ocarina", item 3, names "a driver with a built-in default (Swap2-Turnip patch 0003)" as a route for Turnip flags. The same note's release feed (Q2, "Swap2-Turnip") and the repository's source pool (`research/pool/data/projects.json`, v0.1.1: "with four patches") give 0.1.1 as 0001, 0002, 0004 and 0005: patch 0003 is in the README, not in the released build. Staged as XSD1 and XSL1.
