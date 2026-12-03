# DXVK 02: architecture overview

> Compiled on 2 December 2026 from DXVK `master` at `736e80b` (`src/meson.build`, the module directories, `setThreadName` calls) and dxbc-spirv at `ffb2ce3`. **[doc]** unless labelled. Line counts come from [data/source-tree.tsv](data/source-tree.tsv).

## The short version

- **Front ends translate APIs; one core talks to Vulkan.** `d3d8` sits on `d3d9`; `d3d10core` sits on `d3d11`; `d3d11` needs `dxgi`. All of them drive one backend, `src/dxvk`, which owns devices, memory, pipelines, command buffers and presentation **[doc]**.
- **Calls are recorded, not executed, on the game's thread.** The front end packs each call into a command-stream chunk; a separate `dxvk-cs` thread replays chunks into Vulkan command buffers, and `dxvk-submit` sends them to the GPU (chapter 04) **[doc]**.
- **Shaders go through dxbc-spirv** (a separate project, since 3.0 for every shader model), then DXVK binds resources and builds pipelines on worker threads (chapters 06–07) **[doc]**.
- **About 176,000 lines** in `src/` (544 files), plus about 76,000 in dxbc-spirv **[doc]**.

## 1. The layers

```
 Game (x86-64 or x86 Windows code)
   │  D3D8 / D3D9 / D3D10 / D3D11 / DXGI calls          D3D12 game
   ▼                                                      │
 d3d8.dll ──► d3d9.dll        d3d10core.dll ──► d3d11.dll ──► dxgi.dll ◄── vkd3d-proton (d3d12.dll)
   (D3D8 bridge)  (D3D9 front end)   (D3D10 wrappers)  (D3D11 front end)  (adapters, outputs,
                                                                           swap chains, also
                                                                           for D3D12 swap chains)
   └───────────────────────┬──────────────────────────────┘
                           ▼
            DXVK core, src/dxvk (DxvkInstance, DxvkAdapter, DxvkDevice,
            DxvkContext, memory allocator, pipeline manager, presenter, HUD)
                           │
            src/vulkan (loader tables)  ·  src/wsi (windows, monitors, modes)
                           ▼
            winevulkan (in Wine) or the system loader (DXVK Native) ──► Vulkan driver
```

| Module | Built as | Depends on | Role | Size |
|---|---|---|---|---|
| `src/d3d8` | `d3d8.dll` | `d3d9` | D3D8 wrapped around D3D9 objects, with private "legacy D3D" bridge interfaces (chapter 12) | 33 files, 5,230 lines |
| `src/d3d9` | `d3d9.dll` | core | D3D9/9Ex front end; fixed-function ubershaders; shaders through dxbc-spirv's `sm3/` front end (chapter 12) | 96 files, 33,188 lines |
| `src/d3d10` | the wrapper sources are compiled into `d3d11.dll`; `d3d10core.dll` is a small separate DLL | `d3d11` | D3D10 interfaces as thin wrappers over D3D11 objects (chapter 10) | 35 files, 4,589 lines |
| `src/d3d11` | `d3d11.dll` | `dxgi`, core | D3D11.0–11.4 front end, D3D11On12, interop interfaces (chapter 10) | 88 files, 33,529 lines |
| `src/dxgi` | `dxgi.dll` | core | Factories, adapters, outputs, swap chains; vendor-ID and memory reporting (chapter 11) | 27 files, 6,828 lines |
| `src/dxvk` | static library | `vulkan`, `wsi`, `util`, dxbc-spirv | The backend: everything Vulkan (chapters 03–09) | 155 files, 75,994 lines (with HUD and built-in shaders) |
| `src/vulkan` | static library | — | Vulkan function tables and names | 6 files, 1,556 lines |
| `src/wsi` | static library | — | Window system: Win32, SDL2, SDL3, GLFW, XCB, Wayland; EDID parsing | 30 files, 4,218 lines |
| `src/spirv` | static library | — | SPIR-V code buffers for DXVK's remaining built-in code | 5 files, 594 lines |
| `src/util` | static library | — | Config and app profiles, logging, COM helpers, threads and sync, SHA-1, flush heuristics, sleeping, environment | 68 files, 10,153 lines |
| `subprojects/dxbc-spirv` | static library | SPIR-V headers | DXBC and SM1–3 bytecode → IR → SPIR-V (chapter 06) | ~76,000 lines incl. tests |

Line counts include headers and in-tree GLSL. `include/` (5,000 lines) holds bundled headers such as OpenVR's and DXVK Native's Windows-type headers.

**Build switches** (`meson_options.txt`): `enable_d3d8`, `enable_d3d9`, `enable_d3d10`, `enable_d3d11`, `enable_dxgi`; D3D11 requires DXGI, D3D10 requires D3D11, D3D8 requires D3D9 (`src/meson.build`) **[doc]**.

## 2. The object model

| Object | What it represents | Notes |
|---|---|---|
| `DxvkInstance` | The Vulkan instance plus DXVK's options | Created once per process; enumerates adapters, applies the device filter (chapter 03) |
| `DxvkAdapter` | A Vulkan physical device that passed DXVK's checks | Holds capabilities, memory heap stats, format support |
| `DxvkDevice` | The logical Vulkan device | Owns queues, the memory allocator, the pipeline manager, shader options, perf hints (tiler mode etc.) |
| `DxvkContext` | A recording context bound to one command list | Lives on the CS thread; tracks state, barriers, render passes (chapter 04) |
| `DxvkCommandList` | A set of Vulkan command buffers for one submission | Five buffers, so transfers and init work can be hoisted ahead of rendering (chapter 04) |
| `DxvkBuffer`, `DxvkImage`, views | GPU resources | Backed by allocator slices; can be renamed or relocated (chapter 05) |
| `DxvkShader` | One shader in DXVK's IR | Translated and cached (chapter 06) |
| `DxvkGraphicsPipeline`, `DxvkComputePipeline` | Pipeline variants keyed by state | Pipeline libraries, fast-linked bases, optimised variants (chapter 07) |
| `Presenter` | A Vulkan swap chain and its frame thread | Present modes, pacing, HDR (chapter 09) |
| `DxvkCsChunk`, `DxvkCsThread` | Recorded front-end commands and their replay thread | 16 KiB chunks (chapter 04) |

Front-end objects (`D3D11Device`, `D3D11ImmediateContext`, `D3D9DeviceEx`, `DxgiSwapChain`, …) implement the COM interfaces and hold references to these core objects.

## 3. One draw call, end to end

1. **Game thread:** `ID3D11DeviceContext::Draw` lands in `D3D11ImmediateContext`. Changed state is folded into a lambda with copies of what it needs, and `EmitCs()` appends it to the current CS chunk. Nothing touches Vulkan yet.
2. **Flush decision:** when a chunk fills, or the flush heuristic decides (chapter 04), the chunk goes to the CS thread's queue; the game continues.
3. **`dxvk-cs` thread:** replays the chunk into `DxvkContext`. At the draw, `commitGraphicsState()` resolves the pipeline (possibly fast-linking or waiting for a compile), updates descriptors, starts or continues a render pass, and records barriers it has tracked.
4. **Submission:** at a flush, the context closes the command list, and `dxvk-submit` submits it with timeline semaphores; `dxvk-queue` waits for completion and recycles resources.
5. **Present:** `Present()` records a blit of the game's back buffer into a swap-chain image (with HUD and cursor), the presenter submits it, and `dxvk-frame` paces and signals the frame (chapter 09).

## 4. Threads

| Thread name | Created by | Job |
|---|---|---|
| `dxvk-cs` | `DxvkCsThread` | Replays front-end commands into Vulkan command buffers; the most CPU-heavy DXVK thread |
| `dxvk-submit` | `DxvkSubmissionQueue` | Submits command lists and presents; also runs the allocator's timed tasks |
| `dxvk-queue` | `DxvkSubmissionQueue` | Waits for submissions to finish and releases what they used |
| `dxvk-descriptor` | descriptor worker | Copies descriptors off the CS thread where the binding model allows (chapter 08) |
| `dxvk-frame` | `Presenter` | Present waits, frame-rate limiting, frame signals |
| `dxvk-shader-h`, `-n`, `-l` | pipeline manager | Pipeline and shader compilation by priority (chapter 07) |
| `dxvk-cache` | shader cache | Reads and writes the on-disk shader cache (chapter 06) |
| `dxvk-adapter-N` | DXGI adapter | Polls memory budgets for `RegisterVideoMemoryBudgetChangeNotificationEvent` |

The game's own threads do the API work and the recording. Under an x86 emulator, every one of these threads runs emulated code unless DXVK is built as ARM64EC or ARM64X (chapter 20) **[inferred]**.

## 5. Configuration flow

1. `DxvkInstance` builds a `Config`: first the user's settings (`dxvk.conf` or `DXVK_CONFIG_FILE`, with `DXVK_CONFIG` applied on top), then the built-in app profile for the running executable (`src/util/config/config.cpp`, chapter 14), merged without overwriting anything the user set. A few environment variables, such as `DXVK_HUD`, override single options (chapter 13).
2. Each module reads its options once: `DxvkOptions` (`dxvk.*`), `DxgiOptions` (`dxgi.*`), `D3D11Options` (`d3d11.*`), `D3D9Options` (`d3d9.*`, also read by D3D8), `D3D8Options` (`d3d8.*`).
3. The log prints the effective configuration at info level.

## 6. Outside dependencies

| Dependency | Used for |
|---|---|
| Vulkan headers (`include/vulkan`, submodule) | API definitions |
| SPIR-V headers (`include/spirv`, submodule) | SPIR-V enums |
| `mingw-directx-headers` (`include/native/directx`, submodule, Joshua Ashton's) | D3D and DXGI headers for DXVK Native and MinGW builds |
| `libdisplay-info` (`subprojects/`, doitsujin's `dxvk` branch) | EDID parsing for HDR metadata and display info |
| dxbc-spirv (`subprojects/`, submodule) | The shader compiler |
| glslang (build tool) | Compiling the remaining GLSL built-in shaders |

Build details: chapter 15. The full file map: [21](21-source-map.md).
