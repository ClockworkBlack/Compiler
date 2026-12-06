# expert/mesa, link 12: Mesa's common Vulkan runtime under Turnip: dispatch, state, submission on KGSL, caches and WSI

> **Slice:** `expert-mesa-link12-04` · **Prefix:** `WN` · **Sections:** 19 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 8 of 11 data lines (as staged: 15 of 19)

These sections cover the Vulkan runtime that every Turnip build shares with Mesa's other drivers, at Mesa's pin `d6cc2dc2e495` (3 Dec 2026). The finding that matters most for the phone: on KGSL, as on the Fold 7, Turnip has no kernel timelines, so the runtime emulates timeline semaphores in user space and runs every queue in deferred submit mode, where a submit that waits on an unsignalled timeline is held and later submitted from another thread's API call; `MESA_VK_ENABLE_SUBMIT_THREAD` does nothing there. That is the path DXVK 2.5 and later and VKD3D-Proton take (L14.14). Also: `VK_ENABLE_PIPELINE_CACHE=false` clears no cache, it only makes every pipeline compile again.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| In flux at the pin | [expert/mesa/03](../../expert/mesa/03-nir.md), "In flux at the pin" | WND1 | — |
| Terms | [expert/mesa/03](../../expert/mesa/03-nir.md), "Terms" | nothing new: NIR vocabulary (impl, def, use, metadata, LCSSA, divergent, fp_math_ctrl, fuse) used by slice `expert-mesa-link12-03` | — |
| Not covered | [expert/mesa/03](../../expert/mesa/03-nir.md), "Not covered" | nothing new: names what note 03 left out; its one fact, no ray-tracing pipelines or mesh shaders in Turnip at the pin, is held | D12.14 |
| 1. The model in one screen | [expert/mesa/04](../../expert/mesa/04-vulkan-runtime.md), section 1 | WND2 | — |
| 2. Map | [expert/mesa/04](../../expert/mesa/04-vulkan-runtime.md), section 2 | nothing new: a file map of `src/vulkan/runtime/` | — |
| 3. Objects: bases, casts, lifetimes | [expert/mesa/04](../../expert/mesa/04-vulkan-runtime.md), section 3 | WND3 | — |
| 4. Dispatch: generated tables, per-generation entry points, common fallbacks | [expert/mesa/04](../../expert/mesa/04-vulkan-runtime.md), section 4 | WND4, WND5 | — |
| 6. Graphics state: dynamic state, pipeline state, libraries | [expert/mesa/04](../../expert/mesa/04-vulkan-runtime.md), section 6 | WND6 | — |
| 7. Queues, submission and sync | [expert/mesa/04](../../expert/mesa/04-vulkan-runtime.md), section 7 | WND7, WND8, WND9 | L14.14 (DXVK 2.5's timeline semaphores on KGSL's sync path) |
| 8. Shader stages, pipeline caches and the disk cache | [expert/mesa/04](../../expert/mesa/04-vulkan-runtime.md), section 8 | WND10, WND11, WND12 | D3.21 (Banana Native keeps one cache per driver) |
| 9. Render passes: the runtime's versus Turnip's | [expert/mesa/04](../../expert/mesa/04-vulkan-runtime.md), section 9 | WND13 | — |
| 10. Command buffers | [expert/mesa/04](../../expert/mesa/04-vulkan-runtime.md), section 10 | nothing new: the runtime's command-buffer states and recorded errors; no figure or switch that bears on the phone | — |
| 11. Helpers: errors, logging, pNext chains, out-arrays, allocation, formats | [expert/mesa/04](../../expert/mesa/04-vulkan-runtime.md), section 11 | WND14 | — |
| 12. Android glue and WSI | [expert/mesa/04](../../expert/mesa/04-vulkan-runtime.md), section 12 | WND15, WND16, WND17 | D16.14, L14.12 (GameNative's MESA_VK_WSI_PRESENT_MODE, removed under Gamescope); D12.55 (no present wait in adrenotools apps) |
| Invariants | [expert/mesa/04](../../expert/mesa/04-vulkan-runtime.md), "Invariants" | nothing new: I4 restates WND8; I1–I3 and I5–I8 are code rules for driver writers | — |
| Pitfalls | [expert/mesa/04](../../expert/mesa/04-vulkan-runtime.md), "Pitfalls" | WND11 (P6), WND8 (P3); P1, P2, P4, P5, P7, P8 are code rules for driver writers | — |
| How to change it | [expert/mesa/04](../../expert/mesa/04-vulkan-runtime.md), "How to change it" | nothing new: where to add an entry point, extension or dynamic state in Turnip | — |
| How to check | [expert/mesa/04](../../expert/mesa/04-vulkan-runtime.md), "How to check" | WND18 | — |
| In flux at the pin | [expert/mesa/04](../../expert/mesa/04-vulkan-runtime.md), "In flux at the pin" | WND19 | D12.54 (no Turnip descriptor heaps) |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| WND1 | At Mesa's pin NIR was still moving: `nir_opt_varyings` largely rewritten (`6c4dac774d9`, merged 20 Jun 2026) and its progress reporting changed in Nov 2026; `nir_opt_generate_bfi` removed (`db900862c6f`, merged 26 Nov 2026); `nir_opt_algebraic` `bfe` rules rewritten (`d6767255ce2`, merged 1 Dec 2026) so none relies on rule order. | [doc] | src | [expert/mesa/03](../../expert/mesa/03-nir.md), "In flux at the pin" | link 12: Turnip builds of Mesa main from late Nov 2026 (Banners-AIO, DD-Turnip, D12.24) carry these compiler changes, V30 and V38 do not |
| WND2 | Mesa's Vulkan runtime implements for Turnip fences, semaphores and `vkQueueSubmit2` (`vk_queue`), command pools, every `vkCmdSet*` dynamic-state setter, pipeline-cache objects and the disk-cache hook, feature and property queries, the Android buffer glue and WSI; Turnip keeps its own render passes, pipelines and shaders (not `vk_device_shader_ops`), descriptor sets and all command emission. | [doc] | report | [expert/mesa/04](../../expert/mesa/04-vulkan-runtime.md), section 1 | link 12: a runtime fix reaches every Turnip build of its date; a Turnip-only fault is in `src/freedreno/vulkan/` |
| WND3 | `vk_device_init()` (`src/vulkan/runtime/vk_device.c`) rejects a device whose requested features are not supported (`vk_physical_device_check_device_features()`, `VK_ERROR_FEATURE_NOT_PRESENT`) and, in `ANDROID_STRICT` builds, extensions outside `vk_android_allowed_device_extensions`. | [doc] | report | [expert/mesa/04](../../expert/mesa/04-vulkan-runtime.md), section 3 | link 12: a game or translator that asks for a feature Turnip lacks fails at device creation, not later |
| WND4 | Turnip's entry points are generated by `vk_entrypoints_gen.py` with template variants `<A6XX>`, `<A7XX>` and `<A8XX>` and `--device-prefix tu_rmv` (`src/freedreno/vulkan/meson.build`); a `vk*` command Turnip does not define falls through to the runtime's `vk_common_*` version. | [doc] | src | [expert/mesa/04](../../expert/mesa/04-vulkan-runtime.md), section 4 | link 12: the A830 runs the `<A8XX>` instantiations |
| WND5 | The runtime gained a per-application workaround layer selected by drirc `vk_app_layer` (`vk_device_init_app_workarounds()`, `358c9e045a6`, merged 4 Nov 2026); Turnip does not call it at the pin. | [doc] | src | [expert/mesa/04](../../expert/mesa/04-vulkan-runtime.md), section 4 | link 12: no runtime-level game workaround applies to Turnip; its per-game fixes stay in `00-turnip-defaults.conf` (WLD21) |
| WND6 | The runtime's `vkCmdSet*` setters skip a value equal to the last dynamic value (`SET_DYN_VALUE`, `src/vulkan/runtime/vk_graphics_state.c`); Turnip clears the `set` bits of a bound pipeline's static state in `tu_CmdBindPipeline()` so a later identical set is still emitted, and zeroes `dirty` at the end of `tu6_draw_common()`. | [doc] | src | [expert/mesa/04](../../expert/mesa/04-vulkan-runtime.md), section 6 | link 12: the dynamic-state path DXVK's and VKD3D-Proton's pipeline libraries and extended dynamic state use on Turnip (D12.44) |
| WND10 | The runtime's stage hash (`vk_pipeline_hash_shader_stage()`, `vk_pipeline.c`) covers the module hash, entry point, specialisation data, robustness, required subgroup size and two compile-affecting pipeline flags; everything else is the driver's own key. Turnip registers two cache object types, `tu_shader_ops` and `tu_nir_shaders_ops` (`tu_device.cc`). | [doc] | report | [expert/mesa/04](../../expert/mesa/04-vulkan-runtime.md), section 8 | link 12: what keys a cached Turnip shader |
| WND13 | Turnip records render passes with its own `tu_render_pass` (`tu_pass.cc`), because tiling needs the whole pass up front; the runtime's `vk_render_pass.c` (render passes over dynamic rendering) is used only under `TU_DEBUG=dynamic` (`TU_DEBUG_DYNAMIC`, checked in `tu_CreateRenderPass2()`). | [doc] | src | [expert/mesa/04](../../expert/mesa/04-vulkan-runtime.md), section 9 | link 12: `TU_DEBUG=dynamic` changes Turnip's render-pass path, a diagnosis switch only |
| WND14 | `vk_foreach_struct` was rewritten by `5ecf1f76324` (merged 21 Aug 2026) to read pNext chains by `memcpy`, because the old cast broke strict aliasing and LTO dropped writes in RADV; every Turnip caller changed. | [doc] | src | [expert/mesa/04](../../expert/mesa/04-vulkan-runtime.md), section 11 | link 12: one more Mesa-main change a fork based before Aug 2026 (V30, of 25 Apr) lacks |
| WND17 | Mesa's `vk_frame_pacer` (merged Oct 2026) measures frame and queueing times for low-latency extensions; at the pin only RADV's anti-lag (`src/amd/vulkan/radv_anti_lag.c`) uses it. | [doc] | src | [expert/mesa/04](../../expert/mesa/04-vulkan-runtime.md), section 12 | link 12: no Turnip frame pacing from the runtime; adds to D12.55 |
| WND18 | `TU_DEBUG=dynamic` routes Turnip's render passes through the runtime to split a bug between Turnip's pass code and its dynamic-rendering code; `MESA_VK_ENABLE_SUBMIT_THREAD=true` separates ordering bugs only on msm kernels 6.15 or later, never on KGSL. | [doc] | src | [expert/mesa/04](../../expert/mesa/04-vulkan-runtime.md), "How to check" | link 12: diagnosis switches; adds to C12.7's list as not for play |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|

## Corrections found

None.
