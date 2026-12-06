# research/gamenative, link 13: components to add, the anti-cheat mode's limits, and upstream Proton

> **Slice:** `research-gamenative-link13` · **Prefix:** `YL` · **Sections:** 5 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 0 of 0 data lines (as staged: 3 of 6)

> **Folded into the chain on 6 Dec 2026:** YLD1 is chain D12.364, YLD2 D16.76, YLD3 D17.65, YLD4 D13.276, YLD5 D13.277, YLD6 D13.278; YLL1 is L13.63; YLO1 is O13.28. All five sections are cited from chain link 34.

The anti-cheat mode's cost and its builds are held (D13.43, D13.49 to D13.51, L13.23); new is that it cannot reach kernel-level anti-cheat at all and needs the developer's opt-in, so it is no route to GTA Online. GameNative 07 gives a [doc] source (Valve's changelog, via GamingOnLinux) for Proton 11.0-3 bundling FEX 2610, which the chain holds only as a [lead] from the raw report (D13.15). Mesa's source confirms that a Turnip option such as `heap_memory_percent` can be set by an environment variable of the same name.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| 7. Adding something the list does not have | [gamenative/03](../../research/gamenative/03-components-for-the-adreno-830.md), section 7 | YLD1 | D14.40 (Contents Manager path), B16.11 and S17.14 (Wine/Proton Manager path), S12.2 (import a driver), D17.44 |
| 8. Games that do not need Wine: the HTML5 runtime | [gamenative/04](../../research/gamenative/04-features-and-settings.md), section 8 | YLD2 | — |
| The answer first | [gamenative/05](../../research/gamenative/05-anti-cheat-mode.md), "The answer first" | YLD3 | D13.43, D13.49, D13.50, D13.51, L13.23, D16.46, D7.7, L7.5 |
| 4. What it does not do | [gamenative/05](../../research/gamenative/05-anti-cheat-mode.md), section 4 | YLD4, YLL1 | D1.4, D15.28, D8.24 |
| 3. Upstream projects | [gamenative/07](../../research/gamenative/07-bleeding-edge-and-upstream.md), section 3 | YLD5, YLD6, YLO1 | D13.9, D13.10, D13.14, D13.15, D13.18, D13.42, D14.1, D14.40, C15.4, D15.28, D1.24 |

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

None. (YLD5 strengthens D13.15's FEX 2610 from a raw-report [lead] to a changelog [doc]; the two agree.)
