# research/upstream-dxvk, link 14 (part 3): pipeline objects and refused fast links, the binding models, push data and samplers, and the present blit, Reflex and HDR

> A frozen copy of the rows below, taken on 6 Dec 2026 so that folds running at the same time do not move them. The slice's meta block and notes are in `chain-inbox/2026-12-04-queue/research-upstream-dxvk-link14-03.md`.

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| ZCD10 | DXVK master (736e80b) `dxvk_device_info.cpp`: descriptor heaps are kept only on RADV, NVK, llvmpipe and Intel's Mesa ANV, and on NVIDIA from 595.84; the comment: "Keep this disabled on Turnip for now to give the driver as much information about resources used as possible; CPU overhead should not matter there." `dxvk.enableDescriptorHeap` overrides. | [doc] | src | [upstream-dxvk/08](../../../../../research/upstream-dxvk/08-descriptors-and-binding-model.md), section 3.3 | link 14; confirms D14.7 and C14.2 in today's code |
