# DXVK 21: source map

> DXVK `master` at `736e80b` and dxbc-spirv at `ffb2ce3`, 2 December 2026. Sizes are lines of `.cpp` plus `.h` per file stem, from [data/source-tree.tsv](data/source-tree.tsv) and `git ls-files`. Roles come from the code and its comments **[doc]**. Use this page to find where to read when a question comes up; the chapters explain what the code does.

## 1. Where to look for…

| Question | Start in |
|---|---|
| Why a GPU is rejected, which Vulkan features are used | `src/dxvk/dxvk_device_info.cpp` (`isSuitable`, `disableUnusedFeatures`, feature list); chapter 03 |
| Driver-specific behaviour (tiler mode, shader lowering, workarounds) | `src/dxvk/dxvk_device.cpp` (`getPerfHints`, shader options); chapter 03 |
| When DXVK submits to the GPU | `src/util/util_flush.cpp`, `src/d3d11/d3d11_context_imm.cpp`, `src/d3d9/d3d9_device.cpp`; chapter 04 |
| Render passes, barriers, clears, copies | `src/dxvk/dxvk_context.cpp`, `dxvk_barrier.cpp`, `dxvk_meta_*.cpp`; chapter 04 |
| Memory types, chunks, budgets, defragmentation | `src/dxvk/dxvk_memory.cpp`, `dxvk_allocator.cpp`; chapter 05 |
| DXBC → SPIR-V, shader options, the disk cache | `src/dxvk/dxvk_shader_ir.cpp`, `dxvk_shader_spirv.cpp`, `dxvk_shader_cache.cpp`, `src/d3d11/d3d11_shader.cpp`; dxbc-spirv; chapter 06 |
| Pipelines, pipeline libraries, compile threads | `src/dxvk/dxvk_graphics.cpp`, `dxvk_pipemanager.cpp`; chapter 07 |
| Descriptors and the binding model | `src/dxvk/dxvk_pipelayout.*`, `dxvk_descriptor_*`; chapter 08 |
| Present modes, pacing, the limiter, HDR | `src/dxvk/dxvk_presenter.cpp`, `dxvk_swapchain_blitter.cpp`, `src/dxgi/dxgi_swapchain.cpp`, `src/d3d11/d3d11_swapchain.cpp`; chapter 09 |
| Vendor IDs and reported video memory | `src/dxgi/dxgi_adapter.cpp`, `dxgi_options.cpp`; chapter 11 |
| An option's default and where it is read | `src/*/*_options.cpp`, [data/config-options.tsv](data/config-options.tsv); chapter 13 |
| A game's built-in profile | `src/util/config/config.cpp`; chapter 14 and [14a](14a-app-profile-list.md) |
| Log lines, HUD items | `src/util/log/`, `src/dxvk/hud/dxvk_hud_item.cpp`; chapter 17 |

## 2. `src/dxvk`: the backend (69 file stems, about 76,000 lines with HUD and shaders)

| File (stem) | Lines | Role |
|---|---|---|
| `dxvk_context` | 13,265 | `DxvkContext`: state tracking, draws and dispatches, render passes, clears, copies, resolves, barriers, resource renaming. The largest file in DXVK |
| `dxvk_memory` | 4,529 | Memory allocator: chunks, pools, caches, budgets, relocation and defragmentation |
| `dxvk_pipelayout` | 3,198 | Binding layouts and push data for all three binding models |
| `dxvk_presenter` | 2,775 | Swap chain, present modes, frame thread, limiter, present timing, Reflex, HDR metadata |
| `dxvk_shader_ir` | 2,718 | DXVK's side of dxbc-spirv: IR conversion, lowering passes, binding mapping |
| `dxvk_cmdlist` | 2,642 | Command lists (the five command buffers), submission info, tracking |
| `dxvk_graphics` | 2,595 | Graphics pipelines: libraries, fast-linked and optimised variants |
| `dxvk_shader_spirv` | 1,997 | SPIR-V generation options and final patching per pipeline |
| `dxvk_sparse` | 1,889 | Sparse (tiled) resources: page tables and bind batches |
| `dxvk_image` | 1,815 | Images and views, layouts, relocation |
| `dxvk_device`, `dxvk_device_info` | 1,679 each | The logical device and its capabilities: features, policies, perf hints, shader options |
| `dxvk_meta_copy` | 1,555 | Copies done with draws (formats, depth/stencil, input-attachment path) |
| `dxvk_shader` | 1,530 | `DxvkShader` objects, metadata, creation |
| `dxvk_shader_builtin` | 1,347 | Built-in shaders written with the IR builder |
| `dxvk_swapchain_blitter` | 1,156 | Blit into the swap-chain image: colour-space conversion, cursor, HUD |
| `dxvk_sampler` | 1,102 | Samplers and the global sampler pool |
| `dxvk_graphics_state` | 990 | Packed graphics pipeline state keys |
| `dxvk_shader_cache` | 960 | On-disk shader cache (`.dxvk.lut`/`.dxvk.bin`) and its thread |
| `dxvk_allocator`, `dxvk_barrier` | 946 each | Page allocators; barrier tracking (hash and tree structures) |
| `dxvk_gpu_query`, `dxvk_gpu_event` | 907, 286 | Query pools and GPU events (D3D queries) |
| `dxvk_cs` | 890 | Command-stream chunks and the CS thread |
| `dxvk_buffer` | 834 | Buffers, slices and views |
| `dxvk_pipemanager` | 786 | Pipeline manager and compiler worker threads |
| `dxvk_format` | 780 | Format table and aspect info |
| `dxvk_adapter`, `dxvk_instance` | 722, 664 | Physical devices and the instance |
| `dxvk_descriptor_info`, `_heap`, `_pool`, `_worker` | 686, 379, 278, 408 | Descriptor sizes, heaps, pools, the descriptor-copy thread |
| `dxvk_meta_blit`, `_resolve`, `_mipgen`, `_clear` | 609, 591, 473, 245 | Blits, MSAA resolves, mip generation, clears |
| `dxvk_hang` | 524 | Checkpoints and fault reports for `DXVK_DEBUG=hang` |
| `dxvk_queue` | 499 | Submission and completion threads (`dxvk-submit`, `dxvk-queue`) |
| `dxvk_framebuffer` | 448 | Render-target sets for dynamic rendering |
| `dxvk_openvr`, `dxvk_openxr` | 414, 235 | VR runtime extension queries |
| `dxvk_fence`, `dxvk_signal` | 389, 77 | Timeline fences; CPU-side signal tracking |
| `dxvk_compute` | 335 | Compute pipelines |
| `dxvk_implicit_resolve` | 284 | Resolved copies of multisampled images that are read as single-sampled |
| `dxvk_unbound` | 148 | Dummy resources for unbound slots |
| `dxvk_device_filter` | 144 | `DXVK_FILTER_DEVICE_NAME`/`UUID` |
| `dxvk_options` | 132 | The `dxvk.*` options |
| `hud/` | 5,696 | The HUD: items, renderer, font |
| `shaders/` | 1,881 | Remaining GLSL: present, cursor, mip generation, format helpers |

## 3. Front ends

**`src/d3d11`** (48 stems, about 33,500 lines):

| File | Lines | Role |
|---|---|---|
| `d3d11_context` | 7,367 | Shared context code (state setting, draws, maps through CS) |
| `d3d11_device` | 5,172 | Device: resource and shader creation, feature checks, interop devices |
| `d3d11_texture` | 2,657 | Textures and their map modes |
| `d3d11_video` | 2,348 | Video device and processor (`VideoProcessorBlt` only) |
| `d3d11_context_imm`, `_def` | 1,476, 592 | Immediate context (flushes, `Map`, `Present` hand-off) and deferred contexts |
| `d3d11_swapchain` | 1,431 | DXGI swap-chain implementation over DXVK's presenter |
| `d3d11_shader`, `d3d11_class_linkage` | 675, 588 | Shader modules (into dxbc-spirv); class linkage for DX11 dynamic linking |
| `d3d11_initializer` | 588 | Initial data uploads |
| `d3d11_features` | 531 | Feature-level and capability reporting |
| `d3d11_on_12`, `d3d11_interop`, `d3d11_cuda`, `d3d11_context_ext` | 255–315 | D3D11On12, Vulkan interop, CUDA interop, DXVK's extension interfaces |
| views, states, queries, buffers | — | One file pair per D3D11 object type |

**`src/d3d9`** (48 stems, about 31,000 lines, plus 1,861 lines of ubershader GLSL in `shaders/`): `d3d9_device` (11,058 lines: the whole device), `d3d9_swapchain`, `d3d9_shader` (into dxbc-spirv's `sm3/` front end), `d3d9_common_texture` (map modes), `d3d9_adapter` (caps, formats, MSAA checks), `d3d9_stateblock`, `d3d9_format`, `d3d9_constant_copy` (laying out shader constants in buffers), `d3d9_swvp_emu` (software vertex processing), `d3d9_fixed_function` (fixed-function state for the ubershaders), `d3d9_bridge` (the private interfaces D3D8 uses), `d3d9_interop`, `d3d9_on_12` **[doc]**.

**`src/d3d8`** (about 5,200 lines): `d3d8_device` wraps a D3D9 device; `d3d8_shader` converts D3D8 shaders and declarations; `d3d8_wrapped_object` is the wrapping base **[doc]**.

**`src/d3d10`** (about 4,600 lines): one wrapper per D3D10 interface over the D3D11 object, compiled into `d3d11.dll`; `d3d10_core` builds the small `d3d10core.dll` **[doc]**.

**`src/dxgi`** (about 6,800 lines): `dxgi_swapchain` (presentation logic, limiter hand-off, fullscreen), `dxgi_format`, `dxgi_output` (modes, gamma, EDID), `dxgi_factory`, `dxgi_adapter` (vendor IDs, memory reporting, budget thread), `dxgi_swapchain_dispatcher` (the hot-patchable forwarding layer), `dxgi_options` **[doc]**.

## 4. Support code

| Directory | Lines | Contents |
|---|---|---|
| `src/util` | 10,153 | `config/` (options and app profiles, 1,965), `log/`, `com/` (COM helpers), `sync/` (spin locks, signals), `sha1/`, `rc/` (reference counting), threads, bit helpers (with NEON paths since 3.2), `util_unmap` (D3D9 unmappable memory on 32-bit Windows), `util_gdi`, `util_flush` (submission heuristics), `util_sleep`, `util_hotpatch` |
| `src/wsi` | 4,218 | Window-system back ends: `win32`, `sdl2`, `sdl3`, `glfw`, `xcb`, `wayland`; monitors, modes and EDID |
| `src/vulkan` | 1,556 | Loader and function tables, enum names for logs |
| `src/spirv` | 594 | SPIR-V code buffers |
| `include/` | 4,981 | Bundled headers (OpenVR, DXVK Native's Windows types); `include/vulkan`, `include/spirv` and `include/native/directx` are submodules |

## 5. dxbc-spirv (`subprojects/dxbc-spirv`, about 76,000 lines with tests)

| Directory | Files | Lines | Role |
|---|---|---|---|
| `dxbc/` | 23 | 16,253 | DXBC (Shader Model 4–5.1) parser and converter to IR |
| `sm3/` | 15 | 8,723 | D3D9 bytecode (Shader Model 1–3) front end |
| `ir/` | 61 | 29,541 | The SSA IR, its builder, serialisation, and 43 pass files (20,911 lines): legalisation, lowering, optimisation |
| `spirv/` | 5 | 6,259 | SPIR-V back end |
| `util/` | 17 | 2,196 | Byte streams, float16, MD5, hashing, small vectors, variable-length encoding |
| `tests/` | 40 | 13,086 | API, DXBC, IR and utility tests |
| `tools/` | 3 | — | `dxbc_disasm` and its build file |

Chapter 06 explains the IR, the pass order and how DXVK drives it.
