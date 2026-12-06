# Sample rows (planted): staged lines of the model test

> **Slice:** `sample` · **Prefix:** `ZP`

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| ZPD1 | Banana Native issue #624 (Galaxy S25, Banana 0.3.22): the replay's recording took 54.9 ms a frame of wall time at 954 draws, its CPU 32.2 ms, the rest waiting for a command-buffer slot's GPU work (10.7 ms) and the encoder's drain (10.0 ms); the run made 4,309 pipelines, pruned the image cache 19 times and MemAvailable fell from 6,760 to 1,873 MiB, at thermal status 2 throughout with a 30 fps median. | [8E] | report | [fps/notes/verification/ocarina-measurements.verify](../../research/fps/notes/verification/ocarina-measurements.verify.md), "Verdicts" | link 7 |
| ZPD2 | DXVK 2.5.1 (GameNative's default) required only two device extensions, VK_EXT_robustness2 and VK_KHR_swapchain (`DxvkExtMode::Required` in `src/dxvk/dxvk_extensions.h` at v2.4.1); depth clip and maintenance5 were optional, and required core features were chosen per API and feature level. | [doc] | src | [expert/dxvk/09](../../expert/dxvk/09-vulkan-requirements-and-drivers.md), section 4 | link 14 |
| ZPD3 | Dolphin's video loop (`RunGpuLoop()`) wakes at least every 100 s (`WaitYield(std::chrono::milliseconds(100), …)` in `Fifo.cpp`), runs queued requests, and once the FIFO is empty flushes the current batch and refreshes the EFB peek cache. | [doc] | src | [expert/dolphin/05](../../expert/dolphin/05-videocommon.md), section 4.1 | link 19 |
| ZPD4 | DXVK's Direct3D 11 immediate context is not locked unless the game calls `ID3D10Multithread::SetMultithreadProtected(TRUE)` or `d3d11.enableContextLock` is set; two threads calling it at once race, as on Windows. Deferred contexts never lock. | [F7] | report | [expert/dxvk/06](../../expert/dxvk/06-d3d11-and-dxgi.md), section 8 | link 14 |
