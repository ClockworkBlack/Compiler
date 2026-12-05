# expert/mesa, link 12: Turnip's draw state, pipelines, shaders, descriptors and draws, and how a render pass is recorded

> **Slice:** `expert-mesa-link12-06` · **Prefix:** `WP` · **Sections:** 19 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 0 of 0 data lines (as staged: 13 of 18)

These sections cover how Turnip turns recorded Vulkan state into command streams, at Mesa's pin `d6cc2dc2e495` (3 Dec 2026). The finding that matters most for the driver choice: A8xx GPUs need large indirect multi-draws split into chunks, or they "may trigger GPU faults"; the split landed in Mesa main on 22 Oct 2026, three days after V38's base, so V30 and V38 lack it while V39, R3 and a Banners-AIO of 24 Nov have it. Also: a fix for every pipeline without a fragment shader loading zeros into constant c0 (it broke a DirectX game on an A660) landed on 2 Dec 2026, the day before the pin, so only a Mesa main build of 2 Dec or later has it; and because GameNative always sets `TU_DEBUG`, Turnip skips one per-draw fast path in every GameNative game.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| 5. Draw-state groups | [expert/mesa/06](../../expert/mesa/06-turnip-command-stream-and-state.md), section 5 | WPD1 | — |
| 6. Dirty tracking and tu6_draw_common | [expert/mesa/06](../../expert/mesa/06-turnip-command-stream-and-state.md), section 6 | nothing new: the order of Turnip's per-draw state emission and its two dirty sets, with no switch, figure or version that bears on the phone; the runtime side is WND6 | — |
| 7. What a pipeline bakes, and binding it | [expert/mesa/06](../../expert/mesa/06-turnip-command-stream-and-state.md), section 7 | WPD2 | — |
| 8. Pipelines, libraries and the cache | [expert/mesa/06](../../expert/mesa/06-turnip-command-stream-and-state.md), section 8 | WPD3, WPD4 | D12.44 (Turnip lists graphics pipeline library) |
| 9. Shaders from the driver side | [expert/mesa/06](../../expert/mesa/06-turnip-command-stream-and-state.md), section 9 | WPD5 | — |
| 10. Descriptor sets | [expert/mesa/06](../../expert/mesa/06-turnip-command-stream-and-state.md), section 10 | WPD6, WPD7 | D12.54 (no descriptor heaps) |
| 11. Draws: buffers, parameters, indirect, tessellation, feedback | [expert/mesa/06](../../expert/mesa/06-turnip-command-stream-and-state.md), section 11 | WPD8, WPD9 | D12.12 (the indirect split as main-only for releases); D12.8 (no forced flushall) |
| 12. Compute dispatch | [expert/mesa/06](../../expert/mesa/06-turnip-command-stream-and-state.md), section 12 | nothing new: the dispatch sequence; no figure or switch for the phone beyond the instruction-cache workaround, which acts by itself | — |
| 13. Secondaries and stale state | [expert/mesa/06](../../expert/mesa/06-turnip-command-stream-and-state.md), section 13 | WPD10, WPD11 | — |
| Invariants | [expert/mesa/06](../../expert/mesa/06-turnip-command-stream-and-state.md), "Invariants" | nothing new: code rules for Turnip developers (I1–I8); their release-build consequence is WOD24 | — |
| Pitfalls | [expert/mesa/06](../../expert/mesa/06-turnip-command-stream-and-state.md), "Pitfalls" | WPD12 (P1); P4 is WPD9, P7 is WPD11; P2, P3, P5, P6, P8, P9 are developer pitfalls fixed in builds the chain names or not phone-visible | — |
| How to change it | [expert/mesa/06](../../expert/mesa/06-turnip-command-stream-and-state.md), "How to change it" | nothing new: recipes for dynamic states, draw-state groups and dirty bits (no free group slot is WPD1) | — |
| How to check | [expert/mesa/06](../../expert/mesa/06-turnip-command-stream-and-state.md), "How to check" | WPD13 | S12.8 (flushall, syncdraw) |
| In flux at the pin | [expert/mesa/06](../../expert/mesa/06-turnip-command-stream-and-state.md), "In flux at the pin" | nothing new: A8xx work and renumbering, each staged with its date in WPD9, WPD12 and WPD3 | — |
| Terms | [expert/mesa/06](../../expert/mesa/06-turnip-command-stream-and-state.md), "Terms" | nothing new: vocabulary (draw state, sub-stream, baked, safe-const variant, preamble, reserved set, stomper) | — |
| Not covered | [expert/mesa/06](../../expert/mesa/06-turnip-command-stream-and-state.md), "Not covered" | nothing new: points to notes 07 and 08 | — |
| 1. The model in one screen | [expert/mesa/07](../../expert/mesa/07-turnip-tiled-rendering.md), section 1 | WPD14, WPD15 | D12.61 (V30's prefer_sysmem for DXVK and vkd3d); L15.17 (Turnip draws D3D games direct) |
| 2. Map | [expert/mesa/07](../../expert/mesa/07-turnip-tiled-rendering.md), section 2 | nothing new: a file map of Turnip's render-pass code | — |
| 3. Recording a render pass | [expert/mesa/07](../../expert/mesa/07-turnip-tiled-rendering.md), section 3 | WPD16, WPD17, WPD18 | — |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|

## Corrections found

None.
