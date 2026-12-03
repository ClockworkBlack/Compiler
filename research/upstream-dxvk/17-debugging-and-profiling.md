# DXVK 17: debugging, profiling and reporting

> Compiled on 2 December 2026 from DXVK `master` at `736e80b`: `README.md`, `src/dxvk/dxvk_instance.cpp`, `dxvk_hang.*`, `dxvk_queue.cpp`, `dxvk_context.cpp`, `src/util/log/*`, `src/d3d11/d3d11_annotation.cpp`, `.github/ISSUE_TEMPLATE/*`, `AGENTS.md`, the wiki pages Using-Apitrace and Using-D3D11-GFXReconstruct, and release notes 2.0, 2.2, 2.5.3, 3.0.2. **[doc]** unless labelled.

## The short version

- **Start with the log**: it names every GPU and why one was skipped, the effective configuration, the binding model, presenter decisions, and hangs. Under Wine it goes to **stderr**; set `DXVK_LOG_PATH` for files **[doc]**.
- **`DXVK_DEBUG` has four modes:** `validation` (Vulkan validation callback), `markers` (forward the game's D3D markers and resource names), `capture` (DXVK's own labels, for RenderDoc), `hang` (find the command that hung the GPU, 3.0.2) **[doc]**.
- **`DXVK_DEBUG=hang`** records checkpoints into every command buffer and, on `DEVICE_LOST` or a 5-second timeout, prints the commands around the hang; with `VK_KHR_device_fault` it also prints fault addresses and saves the vendor's binary dump **[doc]**.
- **For bug reports upstream wants:** GPU, driver, Wine and DXVK versions, full Proton/Wine logs, an apitrace if possible, and a statement that the description is not LLM-generated. `AGENTS.md` adds: reproducer first, bisect regressions, humans file issues **[doc]**.

## 1. Logging

| Setting | Effect |
|---|---|
| `DXVK_LOG_LEVEL` | `none`, `error`, `warn`, `info` (default), `debug` (shader compile messages, early compiles and their reasons) |
| `DXVK_LOG_PATH=/dir` | One file per API: `<exe>_d3d11.log`, `<exe>_dxgi.log`, `<exe>_d3d9.log`, …; `none` = no files but still stderr |
| Windows default | Files in the game's working directory |
| Wine/Proton default | stderr only (since 2.2, to avoid creating extra files) |

**Lines worth searching for** **[doc]**:

| Log text | Meaning |
|---|---|
| `Found device: … ` then `Skipping: Device does not support required feature 'X'` | That GPU/driver cannot run this DXVK (chapter 03) |
| `Skipping: Device filter` / `UUID filter` / `Software driver` | Filters or CPU device |
| `Found config file:` / `Found config env:` / `Found built-in config:` / `Effective configuration:` | Configuration sources and result (chapter 13) |
| `Binding model: Descriptor heap` / `Descriptor buffer` / `Legacy` | Chapter 08 |
| `DXGI: Hiding actual GPU, reporting: vendor ID …` | Vendor spoofing (chapter 11) |
| `Presenter: Enabling frame rate limiter (… FPS)`, `Presenter: Relative/Absolute timing enabled`, `Present timing disabled` | Limiter and present timing (chapter 09) |
| `Found cache file:`, `Created cache file:`, `Cache was created with DXVK version …, but current version is … Discarding old cache.` | IR shader cache (chapter 06) |
| `DxvkSubmissionQueue: Timeout occured, GPU likely hung.` | Submission did not finish within 5 s; treated as device lost |
| `DXVK: Hang detected:` … `!!! Potential hang region BEGIN !!!` | Hang mode output |
| `Debug Utils are enabled. May affect performance.` | A debug mode is active |
| `HDR was configured to be enabled, but has been force disabled as a UE4 DX11 game was detected.` | UE4 HDR guard (chapter 09) |

QueryInterface warnings for unknown interfaces are logged only once per interface since 2.2 **[doc]**.

## 2. The HUD as a profiler

`DXVK_HUD=fps,frametimes,submissions,drawcalls,pipelines,memory,gpuload,cs,compiler` covers most questions **[doc]**:

- **CPU-bound?** High `cs` busy time or many CS syncs; low `gpuload` **[inferred]**.
- **Stutter from compiles?** `compiler` lights up during the hitch (chapter 07) **[doc]**.
- **Too many submissions or render passes?** `submissions`, `drawcalls` (which also counts barriers) **[doc]**.
- **Memory pressure?** `memory`/`allocations` (chapter 05) **[doc]**.
- `latency` for Reflex games, `swvp` for D3D9 software vertex processing **[doc]**.

## 3. `DXVK_DEBUG` modes

From `dxvk_instance.cpp` and the README **[doc]**:

| Value | Sets | Use |
|---|---|---|
| `validation` | Validation flag; enables `VK_LAYER_KHRONOS_validation` if the loader offers it | Vulkan validation messages in DXVK's log. Under Wine the layer must come from the host: also set `VK_INSTANCE_LAYERS=VK_LAYER_KHRONOS_validation`, because winevulkan does not load layers itself |
| `markers` | Capture + Markers | Forwards `ID3DUserDefinedAnnotation`/`BeginEvent`/`EndEvent` and D3D resource names to `VK_EXT_debug_utils`; the guidelines pair it with RenderDoc. 2.5.3 improved it |
| `capture` | Capture | DXVK's own debug names and labels for render passes, shaders, submissions (on by default under some capture tools) |
| `hang` | Capture + Hang | GPU hang localisation (section 4) |
| (unset) with `ENABLE_VULKAN_RENDERDOC_CAPTURE=1` or `MESA_VK_TRACE` set | Capture | Automatic labels under RenderDoc and Mesa tracing |
| `dxvk.enableDebugUtils = True` | Capture | Same from the config file |

Any debug mode enables `VK_EXT_debug_utils` and costs performance; some games do not work with it **[doc]**.

**Frame capture markers:** with a capture mode active, `DXVK_CAPTURE_FRAMES=first[:count]` (frame numbers counted from 0) inserts the labels `capture-marker,begin_capture` and `capture-marker,end_capture` around those frames (8 Aug 2026, `840930c`), for tools that start and stop captures on such labels **[doc]** for the behaviour, **[inferred]** for the intended tools.

## 4. Hang debugging (3.0.2)

With `DXVK_DEBUG=hang` **[doc]**:

- DXVK enables `VK_KHR_device_fault` (+ vendor binary), `VK_NV_device_diagnostic_checkpoints` or `VK_AMD_buffer_marker`, whichever exist; it works best on AMD and NVIDIA GPUs.
- Each command buffer gets numbered checkpoints (`vkCmdSetCheckpointNV` or buffer markers) tied to DXVK's debug labels.
- On `VK_ERROR_DEVICE_LOST`, or when a submission does not complete within the **5 s** timeout, `printHangInfo()` logs, per queue, the last completed and last started checkpoints and the list of commands with a **"Potential hang region"** marked; then device-fault groups with memory and instruction addresses and vendor error codes.
- A vendor fault binary, if offered, is written to **`$DXVK_LOG_PATH/<exe>_device_fault.bin`**.

This is the data `AGENTS.md` asks for when triaging hangs ("the hanging/buggy shaders if applicable"), together with `DXVK_SHADER_DUMP_PATH` dumps of the shaders named in the hang region **[doc]** + **[inferred]**.

## 5. Capture tools

- **RenderDoc** works on DXVK's Vulkan output; DXVK switches to capture mode automatically when RenderDoc's layer variable is set, and `markers` adds the game's own markers **[doc]**.
- **apitrace** (wiki): records the game's **D3D** calls so developers can replay them with DXVK. On Linux, copy apitrace's `d3d9.dll`/`d3d11.dll`/`dxgi.dll`/`dxgitrace.dll` wrappers next to the game; use DXVK for visual/performance bugs, or wined3d (`PROTON_USE_WINED3D=1 WINEDLLOVERRIDES="d3d8,d3d9,d3d11,dxgi=n,b"`) for crashes; on Windows tracing uses the native driver and is replayed later with DXVK. Traces are often gigabytes; compress and share via a durable host. Advanced: `apitrace.exe trace -a <API> <game.exe>` or `APITRACE_FORCE_MODULE_PATH` for games that load only system DLLs. DXVK automatically puts all dynamic D3D11 resources in cached memory when `dxgitrace.dll` is loaded, because apitrace reads them back **[doc]**.
- **GFXReconstruct with D3D11:** not merged upstream in LunarG's tool; the wiki points to a community build of the PR with `d3d11.dll`, `d3d12.dll`, `d3d12_capture.dll`, `dxgi.dll` placed next to the game **[doc]**.
- **Shader dumps:** `DXVK_SHADER_DUMP_PATH` (chapter 06) **[doc]**.

## 6. Making problems reproducible

- `d3d11.reproducibleCommandStream`/`d3d9.reproducibleCommandStream`: identical submissions run to run, for A/B benchmarking (may break games that misuse queries; D3D9 also disables the hang timeout) **[doc]**.
- `d3d11.enableContextLock`: force the context lock to expose threading bugs **[doc]**.
- `DXVK_SHADER_CACHE=0`: avoid stale cached IR when testing shader changes **[doc]**.
- `dxvk.enableGraphicsPipelineLibrary`, `dxvk.enableDescriptorHeap/Buffer`, `dxvk.enableUnifiedImageLayouts`, `dxvk.enableImplicitResolves`, `dxvk.enableMemoryDefrag`, `dxvk.tilerMode`: toggle one subsystem at a time to localise a regression **[doc]** + **[inferred]**.
- **Bisecting:** every upstream commit has a CI artifact (`dxvk-win-<branch>-<sha>`, now including `arm64x/`), so regressions can be bisected without building **[doc]**.

## 7. Reporting upstream

The bug template requires **[doc]**:

- A checkbox confirming that the description was not pasted from an AI model.
- Description, game and settings (mods included), **GPU, driver, Wine version, DXVK version**.
- **Apitrace** link when possible.
- **Logs:** Proton with `PROTON_LOG=1 %command%` and the `steam-<id>.log`; Wine via `wine game.exe > game.log 2>&1`; on Windows the log files next to the game.
- Windows users should read the Windows wiki page first; games with Gold/Platinum ProtonDB ratings and no mention of the problem are likely not DXVK bugs.

`AGENTS.md` rules for AI-assisted triage **[doc]**: provide a clear reproducer and debug info and let the user upload it through the template; do not open issues or PRs or write their descriptions; bisect regressions; do not speculate about fixes before a reproducer exists.

For this repository: DXVK problems seen on the phone are almost always in the Android stack (wrapper, driver, emulator) rather than upstream DXVK, and upstream explicitly does not support Android drivers, so reports belong with the front end or driver project first **[doc]** + **[inferred]** (chapter 20).
