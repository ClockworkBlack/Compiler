# expert/mesa, link 12: Turnip's architecture on KGSL: device set-up, submission, drirc, TU_DEBUG, tracing and command streams

> **Slice:** `expert-mesa-link12-05` · **Prefix:** `WO` · **Sections:** 19 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 6 of 8 data lines (as staged: 21 of 24)

These sections describe how Turnip sets itself up and submits on KGSL, and the switches it reads, at Mesa's pin `d6cc2dc2e495` (3 Dec 2026). Three findings matter for the phone. First, the DirectX 12 probe's 11,327 MB heap (D12.56) is exactly Turnip's default heap of 75 % of the 15,103 MiB of RAM, rounded down to a MiB, and any drirc option, `heap_memory_percent` among them, can be set from an environment variable of the same name, which GameNative's Environment field passes. Second, Mesa main has `tu_restrict_subgroup_size_64` (merged 27 May 2026) as a drirc option, so on V38 and later bases an Environment line can force 64-wide subgroups, a cleaner lever than C12.5's `FD_DEV_FEATURES` (V30's base predates it). Third, a firmware bug in "all known" Adreno firmwares can fetch a wrong command buffer after preemption when it straddles 4 GiB; the workaround reached KGSL only on 12 Nov 2026, so V30, V38, V39 and faux123 lack it.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| Terms | [expert/mesa/04](../../expert/mesa/04-vulkan-runtime.md), "Terms" | nothing new: runtime vocabulary (runtime base, dispatch table, set and dirty, submit mode, emulated timeline, cache object) used by slice `expert-mesa-link12-04` | — |
| Not covered | [expert/mesa/04](../../expert/mesa/04-vulkan-runtime.md), "Not covered" | nothing new: what note 04 left out (sync internals, WSI back ends, present wait); the present-wait gap is held | D12.55 |
| 1. The model in one screen | [expert/mesa/05](../../expert/mesa/05-turnip-architecture.md), section 1 | WOD1, WOD2 | D11.46, L11.26 (the A830's two chip revisions) |
| 2. Map | [expert/mesa/05](../../expert/mesa/05-turnip-architecture.md), section 2 | nothing new: a file map of `src/freedreno/vulkan/`; its commit count is WLD12 | — |
| 3. Objects, and creating them | [expert/mesa/05](../../expert/mesa/05-turnip-architecture.md), section 3 | WOD3, WOD4, WOD5 | D12.18, D12.72 (the "Turnip " name prefix); D12.73 (the ray-tracing suffix) |
| msm and virtio, briefly | [expert/mesa/05](../../expert/mesa/05-turnip-architecture.md), "msm and virtio, briefly" | nothing new: the DRM back ends; the Fold 7 has no DRM node and always runs Turnip's KGSL back end (WOD1) | — |
| 6. Queue submission, end to end | [expert/mesa/05](../../expert/mesa/05-turnip-architecture.md), section 6 | WOD6, WOD7, WOD8 | — (the deferred mode is WND7) |
| 8. drirc: per-application options | [expert/mesa/05](../../expert/mesa/05-turnip-architecture.md), section 8 | WOD9, WOD10, WOD11, WOD12, WOD13, WOD14 | D12.61 (prefer_sysmem for DXVK and vkd3d); D12.20 (concurrent binning off) |
| 9. TU_DEBUG and the other variables | [expert/mesa/05](../../expert/mesa/05-turnip-architecture.md), section 9 | WOD15, WOD16 | D12.42 (debug.mesa.tu.debug); S12.8, S12.11 (the TU_DEBUG flags in use) |
| 10. Tracing: u_trace, perfetto and RMV | [expert/mesa/05](../../expert/mesa/05-turnip-architecture.md), section 10 | WOD17 | — |
| 11. One source, three generations | [expert/mesa/05](../../expert/mesa/05-turnip-architecture.md), section 11 | WOD18 | — (the per-generation tables are WND4) |
| How to change it | [expert/mesa/05](../../expert/mesa/05-turnip-architecture.md), "How to change it" | nothing new: recipes for a drirc option, a TU_DEBUG flag, an extension or a back-end operation; the drirc declaration rule is WOD9 | — |
| How to check | [expert/mesa/05](../../expert/mesa/05-turnip-architecture.md), "How to check" | WOD19 | S12.8 (flushall, then syncdraw) |
| In flux at the pin | [expert/mesa/05](../../expert/mesa/05-turnip-architecture.md), "In flux at the pin" | WOD20, WOD21 | D12.10, D12.69 (the KGSL wait fixes and their dates) |
| Not covered | [expert/mesa/05](../../expert/mesa/05-turnip-architecture.md), "Not covered" | WOO1 | D12.52, O12.6 (the phone's KGSL and UBWC unread) |
| 1. The model in one screen | [expert/mesa/06](../../expert/mesa/06-turnip-command-stream-and-state.md), section 1 | WOD22 | — |
| 2. Map | [expert/mesa/06](../../expert/mesa/06-turnip-command-stream-and-state.md), section 2 | nothing new: a file map of Turnip's command-stream code | — |
| 3. tu_cs: streams, reserving, sub-streams | [expert/mesa/06](../../expert/mesa/06-turnip-command-stream-and-state.md), section 3 | WOD23 | — |
| 4. Register packing | [expert/mesa/06](../../expert/mesa/06-turnip-command-stream-and-state.md), section 4 | WOD24 | — |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| WOD4 | Turnip's memory types (`tu_physical_device_init()`, `tu_device.cc`): device-local + host-visible + coherent first, then cached-coherent if the kernel supports it, cached non-coherent, a device-local-only type only with drirc `tu_expose_device_local_only_memory_type` (hidden by default so vkd3d-proton sees a unified-memory device), then lazily allocated memory if the kernel has lazy BOs. | [doc] | src | [expert/mesa/05](../../expert/mesa/05-turnip-architecture.md), section 3 | link 12 and link 15: VKD3D-Proton treats Turnip on the A830 as unified memory |
| WOD7 | KGSL gives Turnip one priority level (`submitqueue_priority_count = 1`, `tu_knl_kgsl.cc`) and the draw context passes none, so every queue runs at priority 0 and `TU_DEBUG=hiprio` changes only the autotuner's preemption choice. | [doc] | src | [expert/mesa/05](../../expert/mesa/05-turnip-architecture.md), section 6 | link 12: no queue-priority lever for GTA V on Turnip |
| WOD8 | drirc `tu_emulate_second_queue`, set by `00-turnip-defaults.conf` for the engine "android framework", exposes a second graphics queue that shares the first's kernel context (`vk_queue_set_emulated()`). | [doc] | src | [expert/mesa/05](../../expert/mesa/05-turnip-architecture.md), section 6 | link 12: applies only when Android's own framework uses Turnip, not in GameNative |
| WOD17 | Turnip's GPU tracepoints are enabled with `TU_GPU_TRACEPOINT` and sent to perfetto or a file with `MESA_GPU_TRACES` and `MESA_GPU_TRACEFILE`; tracepoints inside render passes are copied per tile with a wait for the RB, WFI and `CP_WAIT_FOR_ME`, so they add a stall per tile [inferred] and change the timing measured. | [doc] | report | [expert/mesa/05](../../expert/mesa/05-turnip-architecture.md), section 10 | link 12: a Turnip timing trace on the phone perturbs the frame time it measures |
| WOD18 | `TU_TESS` sizes tessellation buffers per generation (`tu_device.h`): 8K factor and 128K parameter buffers up to A7xx, 0x4040 and 0x40000 bytes from A8xx, "sized for two draws". | [doc] | src | [expert/mesa/05](../../expert/mesa/05-turnip-architecture.md), section 11 | link 12: an A8xx-only path the A830 takes |
| WOD22 | Turnip pre-builds rarely changing state into small IBs ("draw states") that the CP replays per group with `CP_SET_DRAW_STATE`; `TU_CMD_DIRTY_DRAW_STATE` makes the next draw re-send every group, and it is set at command-buffer start, at the end of each render pass, by 3D resolves and by some GMEM loads and stores. | [doc] | report | [expert/mesa/06](../../expert/mesa/06-turnip-command-stream-and-state.md), section 1 | link 12: part of Turnip's per-pass CPU cost on games with many render passes [inferred] |
| WOD23 | A `tu_cs` allocation failure points the stream at a 16,384-dword sink (`TU_CS_FAIL_SINK_SIZE`, `tu_cs.h`) so the error surfaces at `vkEndCommandBuffer`; this came with `584a0997c8e` (merged 12 Jul 2026), after V30's base. A single IB is limited to 0x0fffff dwords (`tu_cs.cc`). | [doc] | src | [expert/mesa/06](../../expert/mesa/06-turnip-command-stream-and-state.md), section 3 | link 12: out-of-memory while recording is handled differently on V30 than on V38 and later [inferred] |
| WOD24 | In a release Turnip, register-packing checks do not stop a bad packet: `tu_cs_emit_regs` with non-consecutive registers prints "assert failed" and emits anyway, and an oversized field value in a per-generation packer spills into the next field (debug builds abort). | [doc] | src | [expert/mesa/06](../../expert/mesa/06-turnip-command-stream-and-state.md), section 4 | link 12: like WMD3, a phone build hides faults a debug build would stop at |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|

## Corrections found

- expert/mesa/06, section 3, says the failure sink exists "Since `584a0997c8e` (28 May 2026)". The commit was authored on 28 May but merged into Mesa main on 12 Jul 2026 (`git log --format=%cd`), so builds of main between those dates lack it. WOD23 holds the merge date. More generally the expert notes date commits by author date; the lines of this slice give merge dates where a build's base is compared.
