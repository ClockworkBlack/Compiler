# research/upstream-dxvk, link 14 (part 1): DXVK's project, layers, threads, queues, command stream, render passes, barriers, submission and allocator

> **Slice:** `research-upstream-dxvk-link14-01` · **Prefix:** `ZA` · **Sections:** 20 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 5 of 11 data lines (as staged: 12 of 26)

These sections are DXVK's machinery under the chain's link 14: who writes it, how its DLLs layer, every thread it starts, how its command stream, render passes, barriers and submissions work, and the allocator's timing. The fact that matters most for the phone, read in Mesa and DXVK master: Turnip exposes a single queue family (graphics, compute, transfer, and sparse binding when present), so DXVK's "transfer queue" uploads and the sparse binds of tiled resources all land on the one graphics queue, ordered by timeline semaphores; nothing in the chain said so. The track's own 3 Dec correction (the 39 % `dxvk-cs` figure is an AYN Thor's, not the Fold 7's) is already D14.17.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| The short version | [upstream-dxvk/01](../../research/upstream-dxvk/01-what-dxvk-is-and-history.md), "The short version" | ZAD1, ZAD2 | D14.21 |
| 2. People and pace | [upstream-dxvk/01](../../research/upstream-dxvk/01-what-dxvk-is-and-history.md), section 2 | ZAD3 | — |
| The short version | [upstream-dxvk/02](../../research/upstream-dxvk/02-architecture-overview.md), "The short version" | ZAD4 | D14.16, D14.20, D14.39 |
| 1. The layers | [upstream-dxvk/02](../../research/upstream-dxvk/02-architecture-overview.md), section 1 | ZAD4, ZAD5 | D14.39 |
| 4. Threads | [upstream-dxvk/02](../../research/upstream-dxvk/02-architecture-overview.md), section 4 | ZAD6 | D14.16, D14.18 |
| 5. Queues | [upstream-dxvk/03](../../research/upstream-dxvk/03-vulkan-requirements-and-device-selection.md), section 5 | ZAD7, ZAD8 | — |
| 6. Choosing the GPU | [upstream-dxvk/03](../../research/upstream-dxvk/03-vulkan-requirements-and-device-selection.md), section 6 | ZAD9 | — |
| 8. The Vulkan profile file | [upstream-dxvk/03](../../research/upstream-dxvk/03-vulkan-requirements-and-device-selection.md), section 8 | ZAD10 | D14.2, D14.10 |
| 9. Instance setup worth knowing | [upstream-dxvk/03](../../research/upstream-dxvk/03-vulkan-requirements-and-device-selection.md), section 9 | ZAD11 | — |
| 1. The front end records closures, not Vulkan calls | [upstream-dxvk/04](../../research/upstream-dxvk/04-command-stream-context-and-submission.md), section 1 | ZAD12, ZAD13 | D14.16 |
| 2. The CS thread | [upstream-dxvk/04](../../research/upstream-dxvk/04-command-stream-context-and-submission.md), section 2 | ZAD14 | D14.36 |
| 3.1 State tracking and commit | [upstream-dxvk/04](../../research/upstream-dxvk/04-command-stream-context-and-submission.md), section 3.1 | ZAD15 | — |
| 3.2 Render passes without render-pass objects | [upstream-dxvk/04](../../research/upstream-dxvk/04-command-stream-context-and-submission.md), section 3.2 | ZAD16, ZAD17 | D14.6 |
| 3.3 Barriers and hazard tracking | [upstream-dxvk/04](../../research/upstream-dxvk/04-command-stream-context-and-submission.md), section 3.3 | ZAD18 | D14.6, S14.6 |
| 3.4 Hoisting: the init and transfer command buffers | [upstream-dxvk/04](../../research/upstream-dxvk/04-command-stream-context-and-submission.md), section 3.4 | ZAD19 | — |
| 4. Submitting a command list | [upstream-dxvk/04](../../research/upstream-dxvk/04-command-stream-context-and-submission.md), section 4 | ZAD20 | D14.23 |
| 6. The submission and completion threads | [upstream-dxvk/04](../../research/upstream-dxvk/04-command-stream-context-and-submission.md), section 6 | ZAD21, ZAD22 | D14.37 |
| 7. Every thread DXVK starts | [upstream-dxvk/04](../../research/upstream-dxvk/04-command-stream-context-and-submission.md), section 7 | ZAD6, ZAD23 | D14.17 |
| 8. Synchronisation primitives used across the stack | [upstream-dxvk/04](../../research/upstream-dxvk/04-command-stream-context-and-submission.md), section 8 | ZAD24 | D14.23 |
| The short version | [upstream-dxvk/05](../../research/upstream-dxvk/05-memory-resources-and-synchronization.md), "The short version" | ZAD25, ZAD26 | D14.14, D14.6 |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| ZAD2 | DXVK's four eras: 0.x (2018, Direct3D 11), 1.x (2019–2022, Direct3D 9 merged), 2.x (2022–2025: Vulkan 1.3, pipeline libraries, Direct3D 8, new allocator), 3.x (2026: dxbc-spirv shared with vkd3d-proton, descriptor heaps, present timing); master was 16 commits past 3.2 on 2 Dec 2026 (the pinned 736e80b). | [doc] | report | [upstream-dxvk/01](../../research/upstream-dxvk/01-what-dxvk-is-and-history.md), "The short version" | link 14; adds the eras to D14.21's tag list |
| ZAD3 | DXVK's history to 736e80b: 8,480 non-merge commits, 6,121 by Philip Rebohle (started 10 Oct 2017), 706 by Joshua Ashton (Direct3D 9, D9VK), 479 by Robin Kertels (Direct3D 9, including the Adreno MSAA checks); 232 contributors; 881 commits in 2026 to 2 Dec. Valve has funded the work since 2018 (widely reported). | [doc]; the funding [report] | src | [upstream-dxvk/01](../../research/upstream-dxvk/01-what-dxvk-is-and-history.md), section 2 | link 14; one maintainer carries nearly three quarters of the code, which is why upstream will not take Android-only work (D14.34) |
| ZAD4 | DXVK's layers: d3d8 sits on d3d9, d3d10core on d3d11, d3d11 needs dxgi, and all drive one backend, `src/dxvk` (devices, memory, pipelines, command buffers, presentation); vkd3d-proton's d3d12.dll also uses DXVK's dxgi for swap chains. The build options `enable_d3d8`…`enable_dxgi` follow the same dependencies. About 176,000 lines in `src/` plus about 76,000 in dxbc-spirv. | [doc] | report | [upstream-dxvk/02](../../research/upstream-dxvk/02-architecture-overview.md), section 1 | link 14 and link 15; confirms D14.15 and D15.40 (Enhanced's DirectX 12 runs through DXVK's dxgi) |
| ZAD5 | Under Wine, DXVK reaches the GPU through winevulkan (or, as DXVK Native, the system loader), and its window-system layer `src/wsi` covers Win32, SDL2, SDL3, GLFW, XCB and Wayland. | [doc] | report | [upstream-dxvk/02](../../research/upstream-dxvk/02-architecture-overview.md), section 1 | link 14 and link 13; on the phone the path is DXVK → winevulkan → GameNative's Wrapper or Turnip |
| ZAD9 | DXVK's GPU choice: `DXVK_FILTER_DEVICE_NAME` (a substring, falling back to `dxvk.deviceFilter`) and `DXVK_FILTER_DEVICE_UUID` (since 2.6.2); a filter that matches nothing leaves the game with no adapter. `dxvk.hideIntegratedGraphics` (default false) hides integrated GPUs when a discrete one exists; an integrated GPU beside a discrete one reports only 512 MiB of dedicated memory to DXGI. | [doc] | src | [upstream-dxvk/03](../../research/upstream-dxvk/03-vulkan-requirements-and-device-selection.md), section 6 | link 14; on the phone there is one Vulkan device, so none of these is a lever; a mistyped filter would show as "no adapter" |
| ZAD10 | DXVK's `VP_DXVK_requirements.json` (master 736e80b) defines eight Vulkan profiles: d3d9 baseline and optimal, d3d10 level 10_1 baseline, d3d11 levels 11_0 and 11_1 baseline, 11_1, 12_0 and 12_1 optimal. Its d3d11 baseline requires `VK_EXT_transform_feedback`, which DXVK's code treats as optional (only stream-output shaders fail without it); its 12_1 level adds conservative rasterization and fragment-shader interlock. | [doc] | src | [upstream-dxvk/03](../../research/upstream-dxvk/03-vulkan-requirements-and-device-selection.md), section 8 | link 14; refines D14.2: the profile file is stricter than the gate, so a "fails the d3d11 baseline profile" result does not mean DXVK refuses the driver (B14.2 should check the code's 53 rows) |
| ZAD12 | DXVK master (736e80b): a command-stream chunk is a fixed 16,384-byte array (`DxvkCsChunkSize`, `dxvk_cs.h`) of recorded lambdas, from a reference-counted pool and recycled; a single-use chunk is freed after one execution, chunks of a deferred context's command list are kept for re-execution (`d3d11.dcSingleUseMode` was removed in 2.6). DXVK's guidelines ask for 50–100 draws per Direct3D 11 command list and a few dozen lists per frame. | [doc] | src | [upstream-dxvk/04](../../research/upstream-dxvk/04-command-stream-context-and-submission.md), section 1 | link 14; already D14.16 for the chunk size; adds the deferred-context rule |
| ZAD13 | DXVK's Direct3D 11 context binds lazily: it emits a command only for state the next draw uses (`DebugLazyBinding` in `d3d11_context.h` is the compile-time switch), so a game that rebinds everything each draw (God of War, the release-note example) costs less than its call count suggests. | [doc] | report | [upstream-dxvk/04](../../research/upstream-dxvk/04-command-stream-context-and-submission.md), section 1 | link 14; part of why the game thread, not `dxvk-cs`, can be the limit (L14.7) |
| ZAD15 | DXVK applies nothing at bind time: at the next draw `commitGraphicsState()` walks the dirty bits in a fixed order, from the pipeline object for the bound shaders through render targets, barriers, the render pass, buffers, spec constants, the pipeline state vector (lookup or compile), descriptors, dynamic state and push data. | [doc] | report | [upstream-dxvk/04](../../research/upstream-dxvk/04-command-stream-context-and-submission.md), section 3.1 | link 14; the pipeline lookup of YXD2 (slice link4) happens inside this walk, on `dxvk-cs` |
| ZAD24 | DXVK implements `ID3D11Fence` and shared fences as timeline semaphores (`DxvkFence`), frame-latency waits as `sync::Signal` counters, `D3D11_QUERY_EVENT` as GPU events, and pools GPU queries 128 to a pool (occlusion, timestamps, pipeline and stream-output statistics). | [doc] | report | [upstream-dxvk/04](../../research/upstream-dxvk/04-command-stream-context-and-submission.md), section 8 | link 14; adds to D14.23 (timeline semaphores reach games' own fences too) |
| ZAD25 | DXVK master (736e80b) allocator: chunks of 4 to 256 MiB (`MinChunkSize`/`MaxChunkSize`, `dxvk_memory.h`), 64 KiB pages (`PageBits` = 16, `dxvk_allocator.h`), pool slots from 256 B up; buffers are suballocated from one big `VkBuffer` per chunk where usage allows; a write-discard renames the buffer's backing store, the old one freed when the GPU is done. An unused chunk is freed after 20 s, one per pass (`dxvk_memory.cpp`). | [doc] | src | [upstream-dxvk/05](../../research/upstream-dxvk/05-memory-resources-and-synchronization.md), "The short version" | link 14; refines D14.14 ("frees idle chunks": after 20 s, one at a time) |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|
| ZAL1 | On Turnip, DXVK's out-of-order uploads, initial data and sparse binds run on the same single queue as rendering, ordered by timeline semaphores: what DXVK calls asynchronous transfer gives no parallel copy engine on the phone, and Enhanced's tiled resources (through vkd3d-proton) add serialising sparse binds to that one queue. Queue-level overlap is not a gain to expect from any DXVK version here. | ZAD7, ZAD8, ZAD19, ZAD20, D8.27 | link 14 and link 15; adds to L14.14 (2.5+'s timelines all land on one KGSL queue) |
| ZAL2 | A thermally capped GPU that leaves one submission running over 5 s makes DXVK report device loss ("Timeout occured, GPU likely hung."), which a game shows as a crash, not a slowdown; a hot-start crash in a DXVK log with that line is a heat symptom first, a driver bug second. | ZAD22, D5.3, C5.1 | link 14 and link 5 |

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|
| ZAO1 | How many queue families and queues the phone's own driver 512.800.39 exposes (whether DXVK gets a separate transfer queue there). | Read `vkGetPhysicalDeviceQueueFamilyProperties` in a Vulkan capability report of the system driver (as O14.1), or the queue lines of an info-level DXVK log on it. | phone, adb | Whether ZAL1 holds on Qualcomm's driver too |

## Corrections found

None beyond the track's own correction of the 39 % figure (ZAD23, already D14.17).
