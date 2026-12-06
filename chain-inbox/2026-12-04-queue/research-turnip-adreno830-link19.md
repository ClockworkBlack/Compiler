# research/turnip-adreno830, link 19: Ship of Harkinian and the driver choice

> **Slice:** `research-turnip-adreno830-link19` · **Prefix:** `YW` · **Sections:** 1 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 1 of 1 data lines
>
> **Folded into the chain on 5 Dec 2026:** Nothing new went in: YWD1 and YWL1 restate D19.43 and L19.13 (Ship of Harkinian is OpenGL ES 3.0 only, no driver choice); the section is cited from M22.4.

The Turnip track's one Ship of Harkinian section finds no driver picker and keeps the app's defaults; the chain already holds the stronger reason (D19.43: the Android ports are OpenGL ES 3.0 only, so no Vulkan driver choice applies). The only new line is the manifest's first-run rule, read in the repository.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| 4. Ship of Harkinian | [turnip-adreno830/04](../../research/turnip-adreno830/04-what-to-use-in-each-app.md), section 4 | YWD1 | D19.43, C12.2 |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| YWD1 | The kit's Ship of Harkinian manifest (`kit/manifests/soh-oot-n64.json`) sets the first run as "Renderer and resolution: the app's defaults first"; no custom-driver picker is documented for the app in this repository or in the Turnip track's sources. | [doc] | repo | [turnip-adreno830/04](../../research/turnip-adreno830/04-what-to-use-in-each-app.md), section 4 | link 19; agrees with D19.43 (OpenGL ES 3.0 only, so a Turnip zip has nothing to replace) and C12.2 |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|
| YWL1 | No Turnip or other adrenotools driver can affect Ship of Harkinian on the phone: its Android ports draw with OpenGL ES 3.0 and offer no driver picker, so its first run is the app's own renderer on Qualcomm's system OpenGL ES driver, and a driver A/B is not an arm for it. | YWD1, D19.43, D12.2 | link 19; adds to C12.2 (Ship of Harkinian's row) |

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|

## Corrections found

None.
