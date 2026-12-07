# Link 14, page 6: DXVK: Direct3D 8 to 11 on Vulkan, what GTA V Legacy runs on, continued

Page 6 of [link 14](14-dxvk.md), whose first page holds the question, what the link rests on and the earlier lines. Lines here continue link 14's numbering (`python3 kit/f7.py chain next 14` gives the next free IDs) and are never moved to another page.

## Data

| ID | Fact | Label | Source |
|---|---|---|---|
| D14.434 | DXVK's issue tracker, read 3 Dec 2026: 44 issues match 'turnip'; #6022 (Hedgehog Engine 2 games on Turnip, UNORM8 halfway rounding; the reporter's workaround subtracts 1/127500) was closed on 3 Nov 2026 and #6077 (AC Syndicate's missing terrain, Adreno 7xx through Winlator) on 27 Nov 2026: Android reports are taken and sometimes fixed. Refines D14.93: the issues' closing dates, a second Adreno report and the count for Turnip. | [other] (Adreno 7xx and Turnip user reports) | [expert/dxvk/11](../expert/dxvk/11-bleeding-edge-2026.md), section 6 |
| D14.435 | All 261 of DXVK's built-in profile patterns at the pin (736e80b, `src/util/config/config.cpp`) compile under libstdc++'s `std::regex` in extended, case-insensitive mode; GTA V's `\\GTA5\.exe$` matches GTA5.exe in any folder and not GTA5_Enhanced.exe. Refines D14.330: every pattern compiles with libstdc++. | [doc] | [expert/dxvk/12](../expert/dxvk/12-recipes-and-pitfalls.md), section 4 |
| D14.436 | DXVK `7e03c549` (18 Oct 2026, first in v3.2) makes the CS thread wake every thread waiting on it (`notify_all()` in `DxvkCsThread::threadFunc()`, where v3.1.1 and v2.4.1 call `notify_one()`): per its message, 'injectCsChunk can hang if the immediate context was waiting too on a separate thread'. | [doc] | [expert/dxvk/12](../expert/dxvk/12-recipes-and-pitfalls.md), section 11 |
| D14.437 | DXVK `866228a3` (24 Feb 2025, first in v2.6: 'Fixes potential memory allocation issues on unified memory setups that have unique memory types for different resources') fixed memory-type selection in the allocator v2.5 brought (`m_memTypesByPropertyFlags`, absent at v2.4.1); it is most likely the 2.5 UMA regression on Qualcomm's driver that 2.6's notes name, so 2.4.1 never had it. | [doc]; the match with the notes [inferred] | [expert/dxvk/12](../expert/dxvk/12-recipes-and-pitfalls.md), section 12 |
| D14.438 | DXVK `0cfe0898` (28 Oct 2026, first in v3.2) fixed different vertex-input states comparing equal (`DxvkGraphicsPipelineVertexInputState::eq`), a bug from `1e56f2b7` (v2.0), so 2.4.1 to 3.1.1 can reuse a pipeline for the wrong vertex input; it was found 'only when running d3d8 traces on Android with DXVK natively compiled via clang'. Refines D14.182: what two of those fixes repaired, and that one bug never reached a release. | [doc]; the pipeline reuse [inferred] | [expert/dxvk/12](../expert/dxvk/12-recipes-and-pitfalls.md), section 12 |
| D14.439 | Two DXVK bugs lived only between releases: an out-of-bounds queue-family index on a device without a sparse queue, from `9157dcc0` (18 Feb 2026) to its fix `c42bd323` (23 Feb), both inside the v3.0 range; and an endless loop in D3D11 staging allocation, from `d6e0e947` (30 Sep 2026) to `3200bb10` (5 Oct), both inside v3.2's. No release carried either. | [doc] | [expert/dxvk/12](../expert/dxvk/12-recipes-and-pitfalls.md), section 12 |
| D14.440 | Of the KHR extensions, DXVK at its pin (736e80b, `src/dxvk/dxvk_device_info.cpp`) requires only `VK_KHR_load_store_op_none`, `VK_KHR_maintenance5`, `VK_KHR_maintenance6` and `VK_KHR_swapchain` (`ENABLE_EXT(..., true)`); `VK_KHR_maintenance7` to `VK_KHR_maintenance11` are optional, so a driver package that hides them still passes DXVK's gate. Refines D14.2: maintenance7 to maintenance11 are among the optional rows. | [doc] | [expert/mesa/15](../expert/mesa/15-turnip-on-android.md), section 4 |
| D14.441 | On an OPPO Find X8 Ultra (Snapdragon 8 Elite, Android 17, DroidDeck 0.5.0, the WN-Turnip-1.19-b driver), Hitman: World of Assassination's log repeats 'Calibrated timestamps not supported by device' (DroidDeck issue 1293, 22 Oct 2026): that Turnip build gave no calibrated timestamps, which present timing needs. Refines D14.28: an 8 Elite phone's Turnip build of Oct 2026 without calibrated timestamps. | [8E] (OPPO Find X8 Ultra); the reading [inferred] | [adreno-830/notes/emulator-ecosystem](../research/adreno-830/notes/emulator-ecosystem.md), "Claims"; [emulator-ecosystem.verify](../research/adreno-830/notes/verification/emulator-ecosystem.verify.md), "Verdicts", emu-eco-36 |
| D14.442 | A handheld driver guide (overclockedhq, 20 Nov 2026) advises, with no device, figure or method: on 8 Elite handhelds 'only use builds labelled a8xx or Gen8, or Qualcomm v8xx'; 'some Turnip builds lose speed with DXVK newer than 2.4.1. Pair them with 2.4.1 builds'; 'newer Qualcomm packages are sometimes faster in modern DX12 games'. | [report] | [adreno-830/notes/emulator-ecosystem](../research/adreno-830/notes/emulator-ecosystem.md), "Summary"; [emulator-ecosystem.verify](../research/adreno-830/notes/verification/emulator-ecosystem.verify.md), "Verdicts", emu-eco-39 |
| D14.443 | DXVK 3.2's release notes (26 Nov 2026) list "Improved behaviour D3D11 resource uploads in order to reduce stuttering in some cases."; which commits that names, and whether it helps on the phone, was not read. Refines D14.21: 3.2's notes on Direct3D 11 upload stutter. | [doc] | [adreno-830/notes/translation-layers](../research/adreno-830/notes/translation-layers.md), "Claims" |
| D14.444 | When DXVK 3.x finds no folder for its shader cache (no `DXVK_SHADER_CACHE_PATH`, `LOCALAPPDATA`, `XDG_CACHE_HOME` or `HOME`, or no executable path), it logs the warning 'No path found for shader cache, consider setting DXVK_SHADER_CACHE_PATH.' and runs with the cache off (`tryInitializeLocked()`, `dxvk_shader_cache.cpp`, pin 736e80b). Refines D14.242: the warning when the shader cache has no folder. | [doc] | [research/adreno-830/notes/translation-layers](../research/adreno-830/notes/translation-layers.md), "Open questions" |

## Logic

| ID | From | Therefore |
|---|---|---|
| L14.74 | D14.93, D14.429, D14.5, S14.5, L14.4, C14.3 | If a DXVK 2.6+ arm runs GTA V on Qualcomm's stock driver (C14.3's fallback) and freezes, the first single switch is `dxvk.tilerMode=False`, as on the Adreno 840 in DXVK issue #5899; on Turnip, tiler mode stays Auto (S14.5, L14.4). GameNative's 2.4.1-gplasync has no tiler mode, so the default arm cannot show this. Refines S14.5: on Qualcomm's driver a freeze on a 2.6+ arm is the case for False. |
| L14.75 | D14.430, C14.4 | C14.4's arm order already skips 2.5.x, which by 2.6's notes carried a UMA memory regression on Qualcomm's driver; any extra arm should likewise avoid 2.5.x on that driver. Refines C14.4: a further reason to skip 2.5.x on Qualcomm's driver. |
| L14.76 | D14.438, D14.439, D14.426, C14.4 | Use tagged releases (or hub packages built from tags) for C14.4's arms: snapshot builds from inside a cycle carried bugs no release had (the staging loop, the sparse-queue index, the broken profile pattern). |
| L14.77 | D16.93, D11.248, L15.8, L16.18, D14.32 | On Qualcomm's own driver behind the public wrapper, DXVK 2.7 or newer would see a pipeline-library extension the driver does not have and no line rasterization; this touches only Legacy's System fallback (L15.8), and the phone's wrapper is most likely not this source (L16.18), so it is a thing to read in the first System run's DXVK log, not a known fault. |
| L14.78 | D14.166, D14.396, D16.93, D14.3, C14.3, C14.4 | On Turnip, which lists `VK_KHR_pipeline_library` (Mesa main `tu_device.cc`), the 2.7.x requirement changes nothing, so the V30 order of C14.4 stands. On Qualcomm's own driver an upstream 2.7 or 2.7.1 starts only if the driver or GameNative's wrapper supplies the extension: GameNative's public wrapper fakes it for DXVK from 2.7 (D16.93), which is why that fake exists, and 3.x would not need it. So in a Legacy System-driver fallback (C14.3), gplasync 2.7.1-1 is the one arm of C14.4's list that can fail at device creation, if it keeps upstream's requirement and the phone's wrapper does not fake it. Refines L14.25: GameNative's public wrapper fakes the extension for DXVK from 2.7. |

## Conclusions

| ID | From | Conclusion | Status |
|---|---|---|---|

## Settings: what can be changed without building anything

| ID | Setting | Where | Effect | State | From |
|---|---|---|---|---|---|

## Builds: what could be made, and what would prove it

| ID | Build | Rests on | Proof | Status |
|---|---|---|---|---|

## Open items: the data still missing

| ID | The missing data | How to get it | Needs | We expect | It decides |
|---|---|---|---|---|---|
| O14.21 | Whether the phone's Turnip V30 and Qualcomm's 512.800.39 list `VK_KHR_unified_image_layouts`, and Turnip V30's `minStorageBufferOffsetAlignment` (Qualcomm's .39 gives 64 bytes in the 1 Dec log, D11.21). Refines O14.19: adds Turnip V30's storage-buffer offset alignment, which picks DXVK's buffer path. | A Vulkan capability report of each driver on the phone (O14.1's report), or the extensions an info-level DXVK log on each driver lists (O14.19) | phone, adb; or an app on each driver | V30 lists the extension, which Turnip has had since Mesa commit 5b50f229f0 (15 Jun 2025), and keeps upstream Turnip's 4-byte alignment (D12.402); .39 lacks the extension, as Qualcomm's 512.800.72 does on another 8 Elite phone (D11.248) [inferred] | D11.269 (how many layout barriers DXVK 3.x issues on each driver) and D11.270 (whether DXVK's shaders take typed buffer views or raw storage buffers on each driver) |

## Where the detail is

| ID | Topic | Read | What is there |
|---|---|---|---|
