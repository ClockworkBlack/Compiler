# expert/dolphin, link 19: JitArm64's host checks and history; VideoCommon's start-up, threads and back-end contract

> A frozen copy of the rows below, taken on 6 Dec 2026 so that folds running at the same time do not move them. The slice's meta block and notes are in `chain-inbox/2026-12-04-queue/expert-dolphin-link19-04.md`.

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| QTD26 | Dolphin's GPU sync defaults: `Core/SyncGPU` false, `SyncGpuMaxDistance` 200000, `SyncGpuMinDistance` −200000, `SyncGpuOverclock` 1.0 (`MainSettings.cpp`); only with SyncGPU on does the CPU thread wait once it leads by the maximum distance. | [doc] | src | [expert/dolphin/05](../../../../../expert/dolphin/05-videocommon.md), section 4.3 | link 19; new |
| QTD4 | JitArm64's code-space warnings, all under `DYNA_REC` in `JitArm64/Jit.cpp`: 'flushing code caches, please report if this happens a lot', 'Failed to find free memory region in near code regions.' / 'far code regions.', 'JIT ran out of space in near code region during code generation.' / 'far code region'. | [doc] | src | [expert/dolphin/04](../../../../../expert/dolphin/04-jitarm64.md), section 13 | link 19; new: strings to search a phone logcat for |
| QTD3 | Dolphin's host FPCR is per thread: `PowerPC::RoundingModeUpdated()` asserts it runs on the CPU thread, and in single-core mode `FifoManager::RunGpuOnCpu()` saves the CPU thread's SIMD state, loads the default for video work and restores it afterwards (`Source/Core/VideoCommon/Fifo.cpp`). | [doc] | report | [expert/dolphin/04](../../../../../expert/dolphin/04-jitarm64.md), section 12 | link 19; new |
| QTD2 | Without FEAT_AFP, the first request for non-IEEE floating-point mode makes Dolphin log 'Non-IEEE mode was requested, but host CPU is not known to support FEAT_AFP' once (`Source/Core/Common/ArmFPURoundMode.cpp`). Whether the Snapdragon 8 Elite reports `HWCAP2_AFP` under Android 16 was not read. | [doc] | src | [expert/dolphin/04](../../../../../expert/dolphin/04-jitarm64.md), section 12 | link 19; new, see QTO1 |
