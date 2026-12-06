# expert, link 13: the stack note's model, terms and gaps, and the folder's entry for a session

> **Slice:** `expert-link13-01` · **Prefix:** `JL` · **Sections:** 4 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 0 of 0 data lines (marked `src` or `repo`)

Nothing new to stage: the stack note's one-screen model sums up its own later sections, which earlier slices staged from the pinned trees (FEX's per-process settings, its two Wine modules and the Turnip option it sets, DXVK's configuration and tiler mode, Mesa's Android properties, Dolphin's driver mapping). Its terms are definitions, its gaps (Wine, GameNative, the Wrapper and vkd3d-proton were not read) are already staged as unread, and the folder's entry for a session is an index. One statement in the model's diagram is firmer than the chain allows (below).

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| 1. The model in one screen | [expert/01](../../expert/01-stack-on-the-fold7.md), section 1 | nothing new: FEX reads settings once per process (QDD1), its two DLLs (QED1), the Turnip option it sets (QED7), DXVK's configuration (QDD3), Mesa's Android properties (QDD7), tiler mode by driver (QDD12), Dolphin's driver mapping (QDD13), the A830's Mesa entry (QDD9), the x86-64 DXVK build (QED4) | D14.5, D12.42, D12.60, L11.26 |
| Terms | [expert/01](../../expert/01-stack-on-the-fold7.md), "Terms" | nothing new: definitions only | — |
| Not covered | [expert/01](../../expert/01-stack-on-the-fold7.md), "Not covered" | nothing new: the Wrapper's variables are staged as unread in QFD11 and QFD12; the rest lists trees the note did not read | — |
| For an AI session: start here | [expert/README](../../expert/README.md), "start here" | nothing new: an index of the folder and the checker's commands (QCD5) | — |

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

- The diagram in section 1 labels the phone's GPU "Adreno 830 (KGSL chip id 0x44050001)" without a label. At Mesa's pin `0x44050001` is the only A830 entry marked `# KGSL` in `src/freedreno/common/freedreno_devices.py` (beside `0xffff44050000` and `0xffff44050001`), so it is what Turnip matches on KGSL; that this phone reports it is inferred in the chain (L11.26: most likely revision 2) and unread on the phone (the Adreno report's test 1).
