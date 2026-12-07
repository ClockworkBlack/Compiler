# expert/dolphin, link 19: Dolphin's Vulkan back end at work (submission, passes on a tiler, caches, the Android swap chain) and the Android Gradle project

> A frozen copy of the rows below, taken on 6 Dec 2026 so that folds running at the same time do not move them. The slice's meta block and notes are in `chain-inbox/2026-12-04-queue/expert-dolphin-link19-06.md`.

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| QVD24 | Dolphin's Android custom-driver commits after release 2609: `a8fc326a` ('Allow custom drivers on Mali devices', 28 Oct 2026) and `847ac88a` ('Allow custom drivers regardless of GPU vendor', 27 Nov 2026); neither is an ancestor of tag 2609, and for an Adreno, which already had the option, they change nothing. | [doc] | src | [expert/dolphin/06](../../../../../expert/dolphin/06-vulkan-backend.md), section 16 | link 19; agrees with D19.10 (GPU Driver item on Adreno) |
| QVD22 | Dolphin's GFX `Settings/BackendMultithreading` defaults to true (the submission thread; read at back-end start; Android: Graphics Settings › Advanced › Misc › Backend Multithreading); `ShaderCompilerThreads` −1 means clamp(cores − 3, 1, 4) and the precompiler's automatic count is max(cores − 2, 1) (`GraphicsSettings.cpp`, `VideoConfig.cpp`). | [doc] | src | [expert/dolphin/06](../../../../../expert/dolphin/06-vulkan-backend.md), section 13 | link 19; new: on the 8-core 8 Elite, −1 would give 4 compile workers instead of the default 1 |
| QVD2 | Dolphin's `BUG_BROKEN_MULTITHREADED_SHADER_PRECOMPILATION` has a Vulkan entry for `OS_ANDROID` with every vendor and driver and no version range (`DriverDetails.cpp`), so on Android the automatic precompile thread count is 1 on any driver, Turnip included (`GetShaderPreCompilerThreads()`, `VideoConfig.cpp`). | [doc] | src | [expert/dolphin/06](../../../../../expert/dolphin/06-vulkan-backend.md), section 4.1 | link 19; confirms D19.18 and extends it to Turnip |
| QVD4 | Dolphin's Vulkan descriptor pools are per frame in flight (2), with `DESCRIPTOR_SETS_PER_POOL` = 1024 sets each (`CommandBufferManager.h`); on frame advance one pool is reset, or several are replaced by one sized to the high-water mark. | [doc] | src | [expert/dolphin/06](../../../../../expert/dolphin/06-vulkan-backend.md), section 5 | link 19; new |
