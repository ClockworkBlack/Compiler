# expert/mesa, link 12: Mesa's common Vulkan runtime under Turnip: dispatch, state, submission on KGSL, caches and WSI

> A frozen copy of the rows below, taken on 6 Dec 2026 so that folds running at the same time do not move them. The slice's meta block and notes are in `chain-inbox/2026-12-04-queue/expert-mesa-link12-04.md`.

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| WND10 | The runtime's stage hash (`vk_pipeline_hash_shader_stage()`, `vk_pipeline.c`) covers the module hash, entry point, specialisation data, robustness, required subgroup size and two compile-affecting pipeline flags; everything else is the driver's own key. Turnip registers two cache object types, `tu_shader_ops` and `tu_nir_shaders_ops` (`tu_device.cc`). | [doc] | report | [expert/mesa/04](../../../../../expert/mesa/04-vulkan-runtime.md), section 8 | link 12: what keys a cached Turnip shader |
