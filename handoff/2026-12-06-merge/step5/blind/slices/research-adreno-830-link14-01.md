# research/adreno-830, link 14: the translation-layers note's claims (DXVK, VKD3D-Proton, GameNative's wrapper)

> A frozen copy of the rows below, taken on 6 Dec 2026 so that folds running at the same time do not move them. The slice's meta block and notes are in `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link14-01.md`.

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| UUD4 | Upstream Turnip at the pinned Mesa tree (d6cc2dc2e4, `tu_device.cc` lines 299, 301, 611, 676 and 679) sets computeDerivativeGroupLinear and offers both VK_KHR_shader_maximal_reconvergence and VK_KHR_shader_quad_control where `has_getfiberid` is set, which every Adreno 830 entry (chip 0x44050001 among them) inherits from `a7xx_base` (`freedreno_devices.py`). | [doc] | src | [adreno-830/notes/translation-layers](../../../../../research/adreno-830/notes/translation-layers.md), "Claims" | link 12; adds to UFD12 and WJD17 (quad control under the same gate) |
| UUD3 | V30's source branch, whitebelyash/mesa-tu8 at HEAD (`src/freedreno/vulkan/tu_device.cc`, fetched 4 Dec 2026), sets `computeDerivativeGroupLinear = true` (line 543) and has no shader maximal reconvergence or quad control anywhere in the file, which fits the probe's shader model 6.6 with nothing forced. V30 was built from this branch on 1 May 2026, so later commits may differ. | [doc] | src | [adreno-830/notes/translation-layers](../../../../../research/adreno-830/notes/translation-layers.md), "Claims" | link 15; adds to D15.34 (6.6 in pass 2) |
