# research/upstream-dxvk, link 4 (belongs to link 14): DXVK's pipeline-library path, its lifetime options, the state cache and async

> **Slice:** `research-upstream-dxvk-link4` · **Prefix:** `YX` · **Sections:** 4 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 1 of 2 data lines (as staged: 8 of 10)

> **Folded into the chain on 6 Dec 2026:** YXD1 is chain D14.80, YXD2 is D14.81, YXD3 is D14.82, YXD4 is D14.83, YXD5 is D14.84, YXD6 and YXD7 are D14.85, YXD8 is D14.86, YXD9 is D14.87; YXD10 is held by D17.3 and D14.22; YXL1 is L14.31; YXO1 is O14.15. YXD6's second sentence (the interpolation property) is held by D14.66. The line numbers cited in the staged lines were not folded.

These four sections of DXVK 07 belong to link 14 (DXVK), not link 4: they hold the step-by-step pipeline-library path, the options that change it, the state cache's history and why only forks do async. The finding that matters most for the phone, read in DXVK master (736e80b): of the 8 compiler workers Wine's 8 processors give, only 2 ever build the optimised pipelines and 3 are reserved for urgent shader work, and a missing optimised pipeline is compiled on the command-stream thread whenever the fast link is refused, as on Qualcomm's driver every time.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| 2. The GPL path step by step | [upstream-dxvk/07](../../research/upstream-dxvk/07-pipelines-gpl-and-stutter.md), section 2 | YXD1, YXD2, YXD3, YXD4 | D14.11, D14.18 |
| 5. Memory and lifetime | [upstream-dxvk/07](../../research/upstream-dxvk/07-pipelines-gpl-and-stutter.md), section 5 | YXD5, YXD6, YXD7 | S14.6 |
| 6. The state cache, 2018–2025 | [upstream-dxvk/07](../../research/upstream-dxvk/07-pipelines-gpl-and-stutter.md), section 6 | YXD8 | D14.19, D14.21 |
| 7. Why upstream has no async, and what the forks do | [upstream-dxvk/07](../../research/upstream-dxvk/07-pipelines-gpl-and-stutter.md), section 7 | YXD9, YXD10 | D14.11, D14.12, D14.22, D17.3 |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| YXD7 | `VK_EXT_shader_module_identifier` lets DXVK's optimised compile name shaders by identifier so their SPIR-V need not stay in memory (most use to 32-bit games); with libraries NVIDIA may need a larger driver shader cache (2.0 notes). | [doc] | report | [upstream-dxvk/07](../../research/upstream-dxvk/07-pipelines-gpl-and-stutter.md), section 5 | link 14; D11.51 lists which A830 builds lack related extensions |
| YXD10 | GameNative's default DXVK on an 8 Elite is 2.4.1-gplasync, read in GameNative's source (FPS notes, translation-stack-18). | [doc] | repo | [upstream-dxvk/07](../../research/upstream-dxvk/07-pipelines-gpl-and-stutter.md), section 7 | link 14; already D17.3, D14.22; restated, not new (checked against `research/fps/notes/gtav-translation-stack.md`) |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|

## Corrections found

None.
