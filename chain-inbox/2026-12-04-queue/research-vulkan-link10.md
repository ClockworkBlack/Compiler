# research/vulkan, link 10: present timing, present modes and GL on Vulkan

> **Slice:** `research-vulkan-link10` · **Prefix:** `ZH` · **Sections:** 5 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 0 of 0 data lines (as staged: 9 of 11)

> **Folded into the chain on 6 Dec 2026:** ZHD1 is chain D12.341, ZHD2 and ZHD4 D12.342, ZHD3 D12.344, ZHD5 D12.343, ZHD6 D14.88 and D14.89, ZHD7 D14.90, ZHD8 D12.345, ZHD9 D16.65, ZHD10 D10.165, ZHD11 D15.57, ZHL1 L14.32, ZHO1 O14.16. Every commit and line number was re-read in the pinned Mesa and DXVK trees.

The chain already holds the verdict (C14.6, C11.9): DXVK's present timing does not reach this phone on Android 16 with VSync off. Read again in the pinned trees, DXVK 3.2 attaches timing only in FIFO modes and prints a "Timing:" line in its swap-chain log, and Turnip offers `VK_EXT_present_timing` only when it has calibrated timestamps; both give a run-time check the chain lacks. Mesa's history confirms the report's dates: six drivers enabled present timing for 26.1, and X11 followed in 26.2.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| The short version | [vulkan/04-presentation-and-frame-pacing](../../research/vulkan/04-presentation-and-frame-pacing.md), "The short version" | ZHD1, ZHD4, ZHD6, ZHD7 | D14.28, D11.28, D11.29, C14.6, C11.9, D18.30 |
| 2. Present modes in 2026 | [vulkan/04-presentation-and-frame-pacing](../../research/vulkan/04-presentation-and-frame-pacing.md), section 2 | ZHD5 | D14.27, D11.28, D11.29 |
| 9. What it means for the Fold 7 | [vulkan/04-presentation-and-frame-pacing](../../research/vulkan/04-presentation-and-frame-pacing.md), section 9 | ZHD3, ZHL1, ZHO1 | C14.6, C11.9, D7.33, D18.30, B18.9, L11.13 |
| 5. OpenGL on Vulkan | [vulkan/07-translation-layers](../../research/vulkan/07-translation-layers.md), section 5 | ZHD8, ZHD9, ZHD10 | D10.37 (the ANGLE developer option) |
| Presentation | [vulkan/claims-ledger](../../research/vulkan/claims-ledger.md), "Presentation" | ZHD1, ZHD2, ZHD11 | P-03, P-04 and P-05: D12.55, D11.29, D14.28 |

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

None.
