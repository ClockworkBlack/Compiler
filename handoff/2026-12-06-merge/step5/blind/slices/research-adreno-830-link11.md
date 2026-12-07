# research/adreno-830, link 11: observability nodes, power points, the wrapper's variables and DXVK 3's cache path

> A frozen copy of the rows below, taken on 6 Dec 2026 so that folds running at the same time do not move them. The slice's meta block and notes are in `chain-inbox/2026-12-04-queue/research-adreno-830-link11.md`.

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| XOD9 | Same wrapper: `WRAPPER_USE_BCN_CACHE` 1 (a disk cache of transcoded textures), `WRAPPER_BCN_CACHE_MB` 4,096 and `WRAPPER_BCN_CACHE_MIN_FREE_MB` 2,048; `WRAPPER_ASTC_BLOCK` 4x4 by default, 8x8 when GameNative's Quality is Low (its default; 8x8 is a quarter the size and softer); `WRAPPER_BCN_HQ` re-encodes at idle priority (SCHED_IDLE, nice 19) in the background, 256 MB, 4 Mtexel/s, quality 60, 2 threads. | [doc] | report | [research/adreno-830/notes/translation-layers](../../../../../research/adreno-830/notes/translation-layers.md), "WRAPPER_ variables" | link 17; matters only when emulation is on, so not for GTA V on Turnip or 512.800.39 |
