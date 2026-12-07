# expert/dolphin, link 19: VideoCommon's config latching, batching, shader caches, copies and presentation; the Vulkan back end's shape

> **Slice:** `expert-dolphin-link19-05` · **Prefix:** `QU` · **Sections:** 19 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 6 of 18 data lines (as staged: 17 of 39)

These sections explain, from Dolphin's source, where its stutters and waits come from: shader and pipeline compiles (which on Vulkan recur at every boot, since Vulkan has no pipeline-binary cache), framebuffer copies and EFB peeks that read back from the GPU, and the early submits that trade a readback wait for more command buffers. The finding that matters most for NFL Street's first sessions: on Vulkan every known pipeline UID is queued again at each boot on one worker thread, and after a Dolphin update the shader caches are empty too, so the first session after the 2603a → 2609b update (C19.1) is a warm-up, the way D18.32 treats a new Banana Native cache. Several 2026 changes the notes describe are not in tag 2609.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| 5.4 Capability flags and how features are gated | [expert/dolphin/05](../../expert/dolphin/05-videocommon.md), section 5.4 | QUD1, QUD2 | — |
| 6. Configuration: latching and change bits | [expert/dolphin/05](../../expert/dolphin/05-videocommon.md), section 6 | QUD3, QUD4, QUD5 | — |
| 7. Batching and draw submission | [expert/dolphin/05](../../expert/dolphin/05-videocommon.md), section 7 | QUD6, QUD7, QUD8 | — |
| 8.1 Unique IDs | [expert/dolphin/05](../../expert/dolphin/05-videocommon.md), section 8.1 | QUD9 | — |
| 8.4 Start-up, reload and waiting | [expert/dolphin/05](../../expert/dolphin/05-videocommon.md), section 8.4 | QUD10, QUD11 | D19.9, D19.18 (Compile Shaders Before Starting off; one thread on Android) |
| 8.5 What causes a compile stall, and what trades it | [expert/dolphin/05](../../expert/dolphin/05-videocommon.md), section 8.5 | QUD12, QUD13 | — |
| 9. On-disk shader caches | [expert/dolphin/05](../../expert/dolphin/05-videocommon.md), section 9 | QUD14, QUD15, QUD16 | — |
| 11. Framebuffer copies as data paths | [expert/dolphin/05](../../expert/dolphin/05-videocommon.md), section 11 | QUD17, QUD18, QUD19 | D19.55 (Immediately Present XFB off in GN7.ini) |
| 12. CPU access to the frame (EFB peeks and pokes) | [expert/dolphin/05](../../expert/dolphin/05-videocommon.md), section 12 | QUD20, QUD21, QUD22, QUD23 | D19.9, D19.14 (24-bit depth substitute on Qualcomm Vulkan) |
| 14. Presentation | [expert/dolphin/05](../../expert/dolphin/05-videocommon.md), section 14 | QUD24, QUD25, QUD26 | — |
| 16. History, January 2025 to the pin | [expert/dolphin/05](../../expert/dolphin/05-videocommon.md), section 16 | QUD27 | — |
| Invariants | [expert/dolphin/05](../../expert/dolphin/05-videocommon.md), "Invariants" | QUD28 | — |
| Pitfalls | [expert/dolphin/05](../../expert/dolphin/05-videocommon.md), "Pitfalls" | QUD29, QUD30 | — |
| In flux at the pin | [expert/dolphin/05](../../expert/dolphin/05-videocommon.md), "In flux at the pin" | QUD31 | — |
| Terms | [expert/dolphin/05](../../expert/dolphin/05-videocommon.md), "Terms" | nothing new: definitions only | — |
| Not covered | [expert/dolphin/05](../../expert/dolphin/05-videocommon.md), "Not covered" | QUD32 | — |
| 1. The model in one screen | [expert/dolphin/06](../../expert/dolphin/06-vulkan-backend.md), section 1 | QUD33, QUD34, QUD35 | D19.13, D19.14 (Turnip as Mesa; Qualcomm's entries) |
| 2. Map | [expert/dolphin/06](../../expert/dolphin/06-vulkan-backend.md), section 2 | QUD36 | — |
| 3.3 The capability struct | [expert/dolphin/06](../../expert/dolphin/06-vulkan-backend.md), section 3.3 | QUD37, QUD38, QUD39 | — |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| QUD1 | Dolphin's `BackendInfo` (`Source/Core/VideoCommon/VideoConfig.h`) holds 42 `bSupports…` flags and `MaxTextureSize` (default 16384); with `bSupportsBackgroundCompiling` false there are no shader worker threads at all, and without `bSupportsBBox` a game that needs bounding box gets a one-time panic. | [doc] | src | [expert/dolphin/05](../../expert/dolphin/05-videocommon.md), section 5.4 | link 19; new |
| QUD3 | A Dolphin settings change pauses the GPU loop, refreshes and validates `g_Config`, and resumes; the video thread copies it to `g_ActiveConfig` at the next XFB copy (`CheckForConfigChanges()`), although the header comment says 'at the start of every frame'. | [doc] | report | [expert/dolphin/05](../../expert/dolphin/05-videocommon.md), section 6 | link 19; new |
| QUD6 | Dolphin's stream buffers are vertex 48 MiB, index 8 MiB, uniform 64 MiB and texel 16 MiB (`VERTEX_STREAM_BUFFER_SIZE` and siblings in `VertexManagerBase.h`); a batch ends on a new primitive type, a full buffer, any `AsyncRequests` request, a utility draw, an empty FIFO or a present. | [doc] | src | [expert/dolphin/05](../../expert/dolphin/05-videocommon.md), section 7 | link 19; new |
| QUD7 | Dolphin schedules early submits ('kicks') so CPU readbacks wait less: at each frame end `OnEndFrame()` turns last frame's CPU accesses into submit points, the midpoint between accesses or every `Settings/CommandBufferExecuteInterval` draws (default 100, though the code comment says 250), ignoring gaps under `MINIMUM_DRAW_CALLS_PER_COMMAND_BUFFER_FOR_READBACK` = 10; a frame with no CPU access stays in one command buffer. | [doc] | src | [expert/dolphin/05](../../expert/dolphin/05-videocommon.md), section 7 | link 19; new: a game that reads the frame back (EFB peeks, RAM copies) is split into several submits per frame |
| QUD8 | When a draw has no pipeline object yet, Dolphin skips the draw but still runs `OnDraw()`, and `OnEndFrame()` invalidates the pipeline object each frame so a specialised pipeline finished in the background replaces the uber one at once. | [doc] | report | [expert/dolphin/05](../../expert/dolphin/05-videocommon.md), section 7 | link 19; new |
| QUD16 | Dolphin truncates and rewrites a shader-cache file whose header fails and stops reading at the first bad entry (`Source/Core/Common/LinearDiskCache.h`). | [doc] | report | [expert/dolphin/05](../../expert/dolphin/05-videocommon.md), section 9 | link 19; new |
| QUD22 | Dolphin's EFB depth format is D32F, or D24_S8 when `BUG_BROKEN_D32F_CLEAR` matches (Qualcomm's Vulkan driver); the EFB size is the native size times the scale, capped in one step at `MaxTextureSize / EFB_WIDTH` (`CalculateTargetSize()`). | [doc] | report | [expert/dolphin/05](../../expert/dolphin/05-videocommon.md), section 12 | link 19; agrees with D19.14 |
| QUD23 | Dolphin's GFX `Settings/InternalResolution` defaults to 1 and `Settings/MaxInternalResolution` to 12 (`GraphicsSettings.cpp`). | [doc] | src | [expert/dolphin/05](../../expert/dolphin/05-videocommon.md), section 12 | link 19; agrees with D19.9 |
| QUD26 | Dolphin's video frame dumps need `HAVE_FFMPEG`; the Android `build.gradle.kts` passes no FFmpeg option and `Externals/FFmpeg-bin` holds Windows binaries, so whether the Android build has video dumps was not read. | [doc] | report | [expert/dolphin/05](../../expert/dolphin/05-videocommon.md), section 14 | link 19; new |
| QUD27 | VideoCommon commits after tag 2609 that the notes list: `4fb368cf` (vertex-manager contract), `8c1f30bb`, `f5438ce0` (save-state FIFO bounds check), `6103e4f5`, `9c60ba93` and `f22dd867` (`VertexLoaderARM64` optimisations) and `63557b8a` (FPS arithmetic, 13 Nov 2026); none is an ancestor of tag 2609. | [doc] | src | [expert/dolphin/05](../../expert/dolphin/05-videocommon.md), section 16 | link 19; refines D19.7: the arm64 vertex-loader speed-ups are not in 2609b |
| QUD28 | Dolphin destroys pipelines only after the GPU is idle (`CheckForConfigChanges()` and `AbstractGfx::OnConfigChanged()` call `WaitForGPUIdle()`), and caches and pipeline maps change only on the video thread; workers only create shaders and pipelines. | [doc] | report | [expert/dolphin/05](../../expert/dolphin/05-videocommon.md), "Invariants" | link 19; new |
| QUD29 | Fixes in VideoCommon with their first release: `ec36fce7` (queries put back around the draw after a Mali driver broke) in 2509; `21ac489d` (`FinishedRendering()` after `BeginUtilityDrawing()`, wrong Vulkan layout) and `700abd68` (AsyncRequests passthrough set once) in 2512; `f5438ce0` (save-state FIFO offsets checked) not in 2609. | [doc] | src | [expert/dolphin/05](../../expert/dolphin/05-videocommon.md), "Pitfalls" | link 19; new |
| QUD31 | iwubcode's texture-cache and resource series in Dolphin (Aug–Nov 2026) says more is coming ('a future enhancement', 'Materials in the future'); with `4fb368cf` and the Oct 2026 arm64 vertex-loader paths it is the moving part of VideoCommon at the pin. | [doc] | report | [expert/dolphin/05](../../expert/dolphin/05-videocommon.md), "In flux at the pin" | link 19; new |
| QUD32 | Not read in the VideoCommon note: the shader generators, TEV and texture decoders, `TextureCacheBase.cpp` beyond the functions named, the graphics-mod JSON format and `FrameDumpFFMpeg.cpp`; nothing was measured on a Fold 7. | [doc] | report | [expert/dolphin/05](../../expert/dolphin/05-videocommon.md), "Not covered" | link 19; agrees with D19.31 (no Dolphin run on a Fold 7) |
| QUD33 | Dolphin's Vulkan back end uses one instance (API at most 1.2), one device, one graphics and one present queue and one VMA allocator; only the video thread records commands, and the optional 'VK submission thread' only submits and presents. | [doc] | report | [expert/dolphin/06](../../expert/dolphin/06-vulkan-backend.md), section 1 | link 19; new |
| QUD36 | Dolphin's Android JNI `Source/Android/jni/GpuDriver.cpp` reports the system driver's ID and version (split with `VK_API_VERSION_MAJOR`, `_MINOR`, `_PATCH`) and whether custom drivers can load (`supportsCustomDriverLoading`). | [doc] | report | [expert/dolphin/06](../../expert/dolphin/06-vulkan-backend.md), section 2 | link 19; adds to D19.10 (the GPU Driver item's condition) |
| QUD37 | Dolphin's Vulkan `PopulateBackendInfo()` assumes, among others, background compiling, shader binaries, copy to VRAM, reversed depth range, dynamic vertex loader and HDR output true, and dual-source blend, geometry shaders, bounding box, depth clamp, BC formats, logic op and large points false until the device says otherwise; `bSupportsPipelineCacheData` is false ('Handled via pipeline caches'). | [doc] | report | [expert/dolphin/06](../../expert/dolphin/06-vulkan-backend.md), section 3.3 | link 19; new |
| QUD39 | Three Dolphin driver bugs remove Vulkan features at device read: `BUG_PRIMITIVE_RESTART`, `BUG_BROKEN_REVERSED_DEPTH_RANGE` and `BUG_BROKEN_DYNAMIC_SAMPLER_INDEXING`; the settings UI's probe (`VideoBackend::InitBackendInfo()`) never calls `InitDriverDetails()`, so its bug-gated flags reflect whatever table the process last matched (the note's inference). | [doc] | report | [expert/dolphin/06](../../expert/dolphin/06-vulkan-backend.md), section 3.3 | link 19; adds to D19.14: two of these are Qualcomm entries on this phone's driver |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|
| QUO1 | How often NFL Street peeks the EFB per frame in Dolphin | Settings › Graphics Settings › Statistics, overlay stats (`Settings/OverlayStats`), which count EFB peeks and pokes per frame | Dolphin 2609b and the game on the phone | Whether EFB access is a real cost for this game, and whether `EFBAccessDeferInvalidation` is worth an A/B |
| QUO2 | The Adreno 830's `pointSizeRange` and `largePoints` on Qualcomm's 512.800.39 and on Turnip | `vulkaninfo` on the phone, or the driver's Vulkan profile (O11-style read) | adb and a Vulkan info tool | Whether Dolphin draws EFB pokes as points or triangles on each driver |

## Corrections found

None.
