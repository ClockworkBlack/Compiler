# research/fps, link 14: DXVK's memory values in GameNative, and the DXVK and VKD3D versions

> A frozen copy of the rows below, taken on 6 Dec 2026 so that folds running at the same time do not move them. The slice's meta block and notes are in `chain-inbox/2026-12-04-queue/research-fps-link14.md`.

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| YCD4 | DXVK's presenter (main at `736e80b`, the v3.2 line) uses present timing only when the surface reports `presentTimingSupported` (`VK_EXT_present_timing`) and `presentId2Supported`, then picks a present stage it can query (`src/dxvk/dxvk_presenter.cpp`, lines 829–855); otherwise it presents as before. | [doc] | src | [fps/notes/prior-gtav](../../../../../research/fps/notes/prior-gtav.md), section 6, row prior-gtav-56; DXVK at `736e80b`, `src/dxvk/dxvk_presenter.cpp` | link 14; with D7.29 (present timing comes with Android 17's API 37): no DXVK 3.2 pacing on this phone's Android 16 driver |
