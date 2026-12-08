# expert/mesa, link 12: Turnip's architecture on KGSL: device set-up, submission, drirc, TU_DEBUG, tracing and command streams

> A frozen copy of the rows below, taken on 6 Dec 2026 so that folds running at the same time do not move them. The slice's meta block and notes are in `chain-inbox/2026-12-04-queue/expert-mesa-link12-05.md`.

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| WOD8 | drirc `tu_emulate_second_queue`, set by `00-turnip-defaults.conf` for the engine "android framework", exposes a second graphics queue that shares the first's kernel context (`vk_queue_set_emulated()`). | [doc] | src | [expert/mesa/05](../../../../../expert/mesa/05-turnip-architecture.md), section 6 | link 12: applies only when Android's own framework uses Turnip, not in GameNative |
