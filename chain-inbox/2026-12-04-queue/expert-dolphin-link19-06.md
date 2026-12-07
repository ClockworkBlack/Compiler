# expert/dolphin, link 19: Dolphin's Vulkan back end at work (submission, passes on a tiler, caches, the Android swap chain) and the Android Gradle project

> **Slice:** `expert-dolphin-link19-06` · **Prefix:** `QV` · **Sections:** 19 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 7 of 18 data lines (as staged: 16 of 33)

These sections give the chain what Dolphin's Vulkan back end does on an Android tiler: when it submits and waits, what each render-pass break costs, how its caches are invalidated, and how its swap chain reacts to a rotated surface. The finding that refines the chain most: D19.21 says Dolphin ignores `VK_SUBOPTIMAL_KHR` on purpose, which is true of the present only; when the acquire returns `VK_SUBOPTIMAL_KHR`, `VKGfx::BindBackbuffer()` submits, waits for the GPU and resizes the swap chain, so whether the phone's driver returns it from the acquire on the cover screen decides whether Dolphin rebuilds its swap chain every frame there. The two master-only custom-driver commits (`a8fc326a` Mali, `847ac88a` any vendor) are not in 2609b and change nothing for an Adreno.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| 4.1 How matching works | [expert/dolphin/06](../../expert/dolphin/06-vulkan-backend.md), section 4.1 | QVD1, QVD2 | D19.3, D19.4 (the version gate) |
| 5. Command buffers and submission | [expert/dolphin/06](../../expert/dolphin/06-vulkan-backend.md), section 5 | QVD3, QVD4, QVD5 | — |
| 6. When the back end submits, and why | [expert/dolphin/06](../../expert/dolphin/06-vulkan-backend.md), section 6 | QVD6, QVD7 | — |
| 7. State tracking and binding | [expert/dolphin/06](../../expert/dolphin/06-vulkan-backend.md), section 7 | QVD8 | — |
| 8. Render passes, and what a tiled GPU pays | [expert/dolphin/06](../../expert/dolphin/06-vulkan-backend.md), section 8 | QVD9, QVD10, QVD11 | D19.36 (tile counts at 2x and 3x) |
| 9. Memory: rings, staging, uploads, readbacks | [expert/dolphin/06](../../expert/dolphin/06-vulkan-backend.md), section 9 | QVD12, QVD13 | — |
| 10. Textures, framebuffers, pipelines | [expert/dolphin/06](../../expert/dolphin/06-vulkan-backend.md), section 10 | QVD14 | — |
| 11. Shaders: GLSL to SPIR-V | [expert/dolphin/06](../../expert/dolphin/06-vulkan-backend.md), section 11 | QVD15 | — |
| 12. Swap chain and presentation on Android | [expert/dolphin/06](../../expert/dolphin/06-vulkan-backend.md), section 12 | QVD16, QVD17, QVD18, QVD19 | D19.21, D19.25 (no pre-rotation; IMMEDIATE then MAILBOX) |
| 13. On-disk caches | [expert/dolphin/06](../../expert/dolphin/06-vulkan-backend.md), section 13 | QVD20, QVD21, QVD22 | — |
| 15. Bounding box and perf queries | [expert/dolphin/06](../../expert/dolphin/06-vulkan-backend.md), section 15 | QVD23 | — |
| 16. History, January 2025 to the pin | [expert/dolphin/06](../../expert/dolphin/06-vulkan-backend.md), section 16 | QVD24, QVD25 | D19.2 (`003c61b7` and the TEV entry in 2609b) |
| Invariants | [expert/dolphin/06](../../expert/dolphin/06-vulkan-backend.md), "Invariants" | QVD26 | — |
| Pitfalls | [expert/dolphin/06](../../expert/dolphin/06-vulkan-backend.md), "Pitfalls" | QVD27 | — |
| How to change it | [expert/dolphin/06](../../expert/dolphin/06-vulkan-backend.md), "How to change it" | QVD28 | — |
| In flux at the pin | [expert/dolphin/06](../../expert/dolphin/06-vulkan-backend.md), "In flux at the pin" | nothing new: its three commits are staged with their release status in QVD24 and QVD25, and `4fb368cf` in `expert-dolphin-link19-04` (QTD33) | — |
| Terms | [expert/dolphin/06](../../expert/dolphin/06-vulkan-backend.md), "Terms" | nothing new: definitions only | — |
| Not covered | [expert/dolphin/06](../../expert/dolphin/06-vulkan-backend.md), "Not covered" | QVD29 | D19.35 (libadrenotools pin) |
| 3. The Gradle project, beyond the version table | [expert/dolphin/07](../../expert/dolphin/07-android-app.md), section 3 | QVD30, QVD31, QVD32, QVD33 | — |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| QVD1 | Dolphin's driver-bug matcher (`DriverDetails::Init()`, `Source/Core/VideoCommon/DriverDetails.cpp`) copies every `m_known_bugs` entry whose API, OS mask, vendor, driver, family and version range match; the start version is inclusive, the end exclusive, −1 means open, and on Android `m_os` is `OS_ALL \| OS_ANDROID`, so entries for either apply. | [doc] | report | [expert/dolphin/06](../../expert/dolphin/06-vulkan-backend.md), section 4.1 | link 19; refines D19.4 (how the gate is read) |
| QVD4 | Dolphin's Vulkan descriptor pools are per frame in flight (2), with `DESCRIPTOR_SETS_PER_POOL` = 1024 sets each (`CommandBufferManager.h`); on frame advance one pool is reset, or several are replaced by one sized to the high-water mark. | [doc] | src | [expert/dolphin/06](../../expert/dolphin/06-vulkan-backend.md), section 5 | link 19; new |
| QVD5 | With threaded submission, Dolphin pushes each command buffer to the 'VK submission thread', a single-producer `WorkQueueThreadSP` (`ec940e6a`, in release 2509) that only the video thread may push to; a submit that must wait for completion first waits for that thread to go idle. | [doc] | src | [expert/dolphin/06](../../expert/dolphin/06-vulkan-backend.md), section 5 | link 19; new |
| QVD6 | Dolphin's Vulkan submits that wait for the GPU: a readback whose copy is still in the current buffer (`VKStagingTexture::Flush()`), every bounding-box read (`VKBoundingBox::Read()`), a full perf-query buffer or forced results, and surface, swap-chain, VSync, stereo, HDR and sampler changes; presents and VideoCommon's kicks do not wait. | [doc] | report | [expert/dolphin/06](../../expert/dolphin/06-vulkan-backend.md), section 6 | link 19; new |
| QVD7 | Every Dolphin Vulkan `ExecuteCommandBuffer()` ends the open render pass first and invalidates the cached state after, so the next draw rebinds everything; a full stream ring also forces a submit with a 'waiting for space' warning. | [doc] | report | [expert/dolphin/06](../../expert/dolphin/06-vulkan-backend.md), section 6 | link 19; new: each kick is also a render-pass break on the tiler |
| QVD8 | Dolphin's Vulkan pipelines have only viewport and scissor as dynamic state and no push constants; blend, depth and rasterisation state are baked into each pipeline, keyed by VideoCommon's pipeline UID (`VKPipeline::Create()`, `ObjectCache::CreatePipelineLayouts()`). | [doc] | report | [expert/dolphin/06](../../expert/dolphin/06-vulkan-backend.md), section 7 | link 19; new: why every new state combination is a new pipeline compile |
| QVD9 | Every Dolphin Vulkan render pass has one subpass, store op STORE for colour and depth and stencil DONT_CARE; each framebuffer has a load, a discard and a clear pass (`ObjectCache::GetRenderPass()`). | [doc] | report | [expert/dolphin/06](../../expert/dolphin/06-vulkan-backend.md), section 8 | link 19; new |
| QVD12 | Dolphin's Vulkan stream buffers are host-preferred rings (`VMA_MEMORY_USAGE_AUTO_PREFER_HOST`, 'Host visible VRAM is slower in practice', `VKStreamBuffer.cpp`); the texture upload ring is 32 MiB (`TEXTURE_UPLOAD_BUFFER_SIZE`), and uploads above `STAGING_TEXTURE_UPLOAD_THRESHOLD` = 4 MiB get a temporary staging buffer, a limit kept for HD texture packs (`Constants.h`). | [doc] | src | [expert/dolphin/06](../../expert/dolphin/06-vulkan-backend.md), section 9 | link 19; new: Reborn's custom textures (S19.8) take the large-upload path |
| QVD13 | Dolphin's Vulkan textures are allocated with `VMA_MEMORY_USAGE_AUTO_PREFER_DEVICE` and `VMA_ALLOCATION_CREATE_WITHIN_BUDGET_BIT`, priority 1.0 for render targets; on Qualcomm's Android driver readbacks add a blit through a linear image. | [doc] | report | [expert/dolphin/06](../../expert/dolphin/06-vulkan-backend.md), section 9 | link 19; agrees with D19.14 (slow image-to-buffer copy entry) |
| QVD14 | `~VKPipeline` calls `vkDestroyPipeline()` at once rather than deferring it; Dolphin relies on VideoCommon waiting for GPU idle before any shader reload. DXT1/3/5 map to BC1/2/3 and BPTC to BC7, and the swap chain maps sRGB formats to UNORM. | [doc] | report | [expert/dolphin/06](../../expert/dolphin/06-vulkan-backend.md), section 10 | link 19; new |
| QVD15 | Dolphin's Vulkan shaders target SPIR-V 1.3 when the device has subgroup basic, arithmetic, ballot and shuffle in the fragment stage, else 1.0 (`ShaderCompiler.cpp`); a failed compile is dumped to the Dump folder and raises a panic. | [doc] | src | [expert/dolphin/06](../../expert/dolphin/06-vulkan-backend.md), section 11 | link 19; new |
| QVD23 | Dolphin's Vulkan bounding-box read ends the pass, copies to a readback buffer and waits for the GPU on every call; perf queries are precise only with `occlusionQueryPrecise` (else 'Perf queries will be inaccurate.'). Both are off by default (`Hacks/BBoxEnable`, `GameSpecific/PerfQueriesEnable`). | [doc] | report | [expert/dolphin/06](../../expert/dolphin/06-vulkan-backend.md), section 15 | link 19; new |
| QVD24 | Dolphin's Android custom-driver commits after release 2609: `a8fc326a` ('Allow custom drivers on Mali devices', 28 Oct 2026) and `847ac88a` ('Allow custom drivers regardless of GPU vendor', 27 Nov 2026); neither is an ancestor of tag 2609, and for an Adreno, which already had the option, they change nothing. | [doc] | src | [expert/dolphin/06](../../expert/dolphin/06-vulkan-backend.md), section 16 | link 19; agrees with D19.10 (GPU Driver item on Adreno) |
| QVD27 | Latent quirks in Dolphin's Vulkan back end at the pin, none known to be hit: `BindBackbuffer()` ignores its clear colour and clears to opaque black; `UploadUtilityUniforms()` does not retry the reserve after submitting; `bSupportsSettingObjectNames` is reset by `PopulateBackendInfo()`, so object names are probably never set; `ReloadPipelineCache()` does not destroy the old `VkPipelineCache` handle. | [inferred] | report | [expert/dolphin/06](../../expert/dolphin/06-vulkan-backend.md), "Pitfalls" | link 19; new |
| QVD28 | Dolphin's own advice for a swap-chain fix: test rotation, folding, leaving and returning to the app, and toggling VSync, with the validation layer on before and after; for a new submit trigger prefer `VKGfx::Flush()` (no wait) over `WaitForGPUIdle()`. | [doc] | report | [expert/dolphin/06](../../expert/dolphin/06-vulkan-backend.md), "How to change it" | link 19; new: the Fold 7's fold is in Dolphin's own test list |
| QVD29 | Not covered by the Vulkan note: libadrenotools itself (a submodule not checked out at the pin), the other back ends, `VKPerfQuery.cpp` beyond flush and readback; nothing was measured on a Fold 7. | [doc] | report | [expert/dolphin/06](../../expert/dolphin/06-vulkan-backend.md), "Not covered" | link 19; agrees with D19.31 |
| QVD30 | Dolphin for Android's Gradle project has two modules, `:app` and `:benchmark` (baseline profiles, run on a Gradle-managed `pixel6Api31` with `useConnectedDevices = false`); no generated baseline profile is checked in (no baseline-prof.txt in the tree). | [doc] | src | [expert/dolphin/07](../../expert/dolphin/07-android-app.md), section 3 | link 19; new |
| QVD33 | Dolphin for Android's native CMake step copies `Data/Sys` into the app's assets (without Sys/Themes), so a Gradle build without it ships stale or no Sys data; lint does not fail the build (`abortOnError = false`). | [doc] | src | [expert/dolphin/07](../../expert/dolphin/07-android-app.md), section 3 | link 19; new |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|
| QVO1 | Whether Qualcomm's 512.800.39 (and Turnip) return `VK_SUBOPTIMAL_KHR` from `vkAcquireNextImageKHR` when Dolphin's IDENTITY swap chain is shown on a rotated surface | Turn on Dolphin's Video log at Info level, play a minute on the cover screen in landscape, and count 'Resizing swap chain due to suboptimal/out-of-date' lines in logcat | adb, Dolphin 2609b, a game | Whether the cover screen costs Dolphin a swap-chain rebuild per frame (QVL1) |
| QVO2 | Whether `ShaderCompilerThreads = -1` (up to 4 workers on the 8 Elite) shortens NFL Street's compile stutter without heat cost | One cool session each with 1 and −1, Hybrid Ubershaders, with Show Frame Times on | Dolphin 2609b on the phone | Whether to add −1 to the kit's NFL Street settings |

## Corrections found

D19.21 says Dolphin's Vulkan swap chain 'ignores the SUBOPTIMAL warning on purpose'. The source at the pin (`VKGfx::BindBackbuffer()`, `CommandBufferManager.cpp`) shows that only the present's `VK_SUBOPTIMAL_KHR` is ignored on Android; a `VK_SUBOPTIMAL_KHR` from the acquire makes Dolphin submit, wait and resize the swap chain. The staged line is QVD18. The same acquire branch is in tags 2603 and 2609 (`git show 2609:Source/Core/VideoBackends/Vulkan/VKGfx.cpp`), so it holds for the installed 2603a and for 2609b; the expert note's section 12 states it correctly.
