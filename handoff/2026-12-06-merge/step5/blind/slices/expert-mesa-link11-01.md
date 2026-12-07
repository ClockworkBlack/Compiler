# expert/mesa, links 11 and 12: Turnip's KGSL back end, its memory and limits, and the Adreno 830's device entry

> A frozen copy of the rows below, taken on 6 Dec 2026 so that folds running at the same time do not move them. The slice's meta block and notes are in `chain-inbox/2026-12-04-queue/expert-mesa-link11-01.md`.

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| WID25 | Turnip offers the A830's ray-tracing extensions (`KHR_acceleration_structure`, `KHR_ray_query`, no ray-tracing pipelines) only when `has_sw_fuse` is set and KGSL's `KGSL_PROP_IS_RAYTRACING_ENABLED` says so (`tu_kgsl_get_raytracing()`). | [doc] | report | [expert/mesa/10](../../../../../expert/mesa/10-adreno-hardware-generations.md), section 6 | link 12; agrees with D12.73 |
| WID8 | Turnip on KGSL reports a hang at the next fence, semaphore or queue-idle wait, not at the submit (the runtime calls `check_status` after waits); the strings to search are "GPU faulted or hung", "submit failed" and "KGSL timestamp wait failed". | [doc] | report | [expert/mesa/05](../../../../../expert/mesa/05-turnip-architecture.md), "KGSL in depth" | link 12; where in a log a Turnip hang shows |
| WID21 | `FD_DEV_FEATURES=name=value:…` accepts every property and quirk name any entry sets (quirks by full field name, such as `QCTDD13523866_dummy_alu`); an unknown name logs "Invalid feature" and calls `exit(1)` inside the app that loaded the driver; top-level sizes (`gmem_size`, `num_ccu`) can be overridden. | [doc] | report | [expert/mesa/10](../../../../../expert/mesa/10-adreno-hardware-generations.md), section 3 | link 12 (link 17); the mechanism behind D17.15 and S17.21 |
| WID26 | Mesa's named Qualcomm quirks (`QCTDD…`, tested with `FD_QUIRK()` or `IR3_QUIRK()`) were introduced by `a3c6dff67a6` (Rob Clark, 28 Jul 2026), and older `*_quirk` properties were converted over the following weeks; builds based on Mesa after August 2026 carry the same workarounds under older property names. | [doc] | report | [expert/mesa/10](../../../../../expert/mesa/10-adreno-hardware-generations.md), section 7 | link 12; reading V30's (April 2026) source needs the old names |
