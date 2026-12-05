# research/vulkan, link 13: the translation layers in short, and what they mean for the Fold 7

> **Slice:** `research-vulkan-link13` · **Prefix:** `ZM` · **Sections:** 2 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 1 of 2 data lines
>
> **Folded into the chain on 5 Dec 2026:** ZMD1 is chain D22.35 (the tag dates were re-read in the upstream repository on 5 Dec and agree) and ZMD2 is D22.36. Section 8 staged nothing new and is cited from M22.4.

Both sections repeat what links 12–15 of the chain already hold: DXVK's gate is Vulkan 1.3 (D14.1), no heaps on the phone (D12.54), vkd3d-proton 3.1's Qualcomm fixes (D15.26) and a 12_0 ceiling measured only on Turnip V30 (D12.73, L12.15). The DXVK 3.x tags in the pinned tree confirm the dates and fill in the three point releases D14.21 leaves out; the 3.1 tag is from 27 Aug 2026, a day before the date the report's ledger gives.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| The short version | [vulkan/07-translation-layers](../../research/vulkan/07-translation-layers.md), "The short version" | ZMD1, ZMD2 | D14.1, D14.20, D14.21, D15.26, D13.15, D17.1, D12.54 |
| 8. What it means for the Fold 7 | [vulkan/07-translation-layers](../../research/vulkan/07-translation-layers.md), section 8 | nothing new: the 1.3 gate is D14.1; no heaps is D12.54 and D14.7; vkd3d-proton 3.1 as the floor is D15.26; the 12_0 ceiling, corrected in place, is D12.73 and L12.15; the DXVK A/B order is D14.25 | D14.1, D12.54, D14.7, D15.26, D12.73, L12.15, D14.25 |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| ZMD1 | DXVK's annotated tags in the pinned tree (736e80b): v3.0 tagged 25 Jun 2026 (97fe0c66), v3.0.1 5 Jul (c850747f), v3.0.2 17 Jul UTC (6b20f622), v3.1 27 Aug (70d7508c), v3.1.1 15 Sep (b1a1c99a), v3.2 26 Nov 2026 (1011dd97). | [doc] | src | [vulkan/07-translation-layers](../../research/vulkan/07-translation-layers.md), "The short version" | link 14; confirms the section's 3.0 and 3.2 dates and adds 3.0.1, 3.0.2 and 3.1 to D14.21's list; the ledger's X-04 gives 3.1 as 28 Aug, most likely the release page's date (D14.21: page dates differ by up to four days) [inferred] |
| ZMD2 | Proton 11's betas (April–May 2026) ship Arm64 builds with FEX for x86 code, and the Steam Frame runs Proton, FEX, Turnip and Zink. | [doc] | report | [vulkan/07-translation-layers](../../research/vulkan/07-translation-layers.md), "The short version" | link 13; adds the beta timing to D13.15; matters only as the source of upstream fixes GameNative can take, as the section's item 5 says |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|

## Corrections found

None.
