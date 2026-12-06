# research/vulkan, link 11: the Vulkan versions, Roadmap 2026 and the 2025–2026 extensions, against the phone's drivers

> **Slice:** `research-vulkan-link11-01` · **Prefix:** `ZI` · **Sections:** 20 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 3 of 3 data lines (as staged: 11 of 12)

> **Folded into the chain on 6 Dec 2026:** ZID1 is chain D12.350; ZID2 and ZID11 are D12.351; ZID3 and ZID6 are D12.352; ZID4 is D11.97; ZID5 is D12.353; ZID7 and ZID9 are D12.354; ZID8 is D11.98; ZID10 is D12.355; ZID12 is D11.99; ZIL1 is L11.41; ZIO1 is O11.26. Commit hashes of Turnip's extension commits were not folded (history not re-read). The sections staged as nothing new are cited from M28.3 and the others from M28.1–M28.4. Chain link 28 (`chain/28-q-gpu-a.md`).

Even Turnip at Mesa main (d6cc2dc) does not meet Roadmap 2026 on the Adreno 830: it lacks four required extensions (pipeline binary, cooperative matrix, untyped pointers, indirect memory copy), so the 2026 milestone changes nothing for this phone with either driver. Most of these sections are spec history that the chain already holds (D11.26, D12.54) or that no app on the phone uses; what is new is a code-level read of Turnip's extension list and Samsung's own `VK_SEC_throttle_hint`, a per-submit heat hint that no driver seen on the phone offers.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| 1. Versions and how to read them | [vulkan/01-vulkan-in-december-2026](../../research/vulkan/01-vulkan-in-december-2026.md), section 1 | ZID1, ZID2 | D11.26 (1.3.284), D11.27 and D12.44 (891.14's 1.3.351), D19.54 |
| 2. What Vulkan 1.4 guarantees | [vulkan/01-vulkan-in-december-2026](../../research/vulkan/01-vulkan-in-december-2026.md), section 2 | nothing new: the core list and the 1.4 rules are spec history; the phone's side is D11.26 and L11.9 (stock 1.3.284), and ZID1 gives Turnip's gate | D11.26, L11.9 |
| 3. Roadmap milestones: the "you can rely on this" lists | [vulkan/01-vulkan-in-december-2026](../../research/vulkan/01-vulkan-in-december-2026.md), section 3 | ZID3, ZIL1 | D11.26 |
| 4. Direction: replacing subsystems instead of patching them | [vulkan/01-vulkan-in-december-2026](../../research/vulkan/01-vulkan-in-december-2026.md), section 4 | nothing new: Khronos policy; descriptor heaps are on no Adreno 830 driver (D12.54) and the presentation entries are D11.29 | D12.54, L12.23, D11.29 |
| 5. Deprecations and removals | [vulkan/01-vulkan-in-december-2026](../../research/vulkan/01-vulkan-in-december-2026.md), section 5 | ZID4 | — |
| 6. Conformance, SDK and people | [vulkan/01-vulkan-in-december-2026](../../research/vulkan/01-vulkan-in-december-2026.md), section 6 | nothing new: Qualcomm's 830 drivers at 1.3 and 840 at 1.4 are D11.26; Turnip at 1.4 is D12.44 (ZID1 gives the code); SDKs, meetings and surveys do not touch the phone | D11.26, D12.44 |
| 7. What to watch in 2027 | [vulkan/01-vulkan-in-december-2026](../../research/vulkan/01-vulkan-in-december-2026.md), section 7 | nothing new: forecasts labelled [inferred] and [lead]; the descriptor-heap watch is B12.4 | B12.4 |
| The short version | [vulkan/02-new-extensions-2025-2026](../../research/vulkan/02-new-extensions-2025-2026.md), "The short version" | nothing new: change-log counts; ZID4 checks the registry totals and ZID10 the tile-based entries on Turnip | D11.24 |
| 1. Binding resources and addressing memory | [vulkan/02-new-extensions-2025-2026](../../research/vulkan/02-new-extensions-2025-2026.md), section 1 | ZID5, ZID6 | D12.54 |
| 2. Synchronization, queues and memory | [vulkan/02-new-extensions-2025-2026](../../research/vulkan/02-new-extensions-2025-2026.md), section 2 | ZID7, ZID8, ZIO1 | — |
| 3. Shaders, pipelines and debugging | [vulkan/02-new-extensions-2025-2026](../../research/vulkan/02-new-extensions-2025-2026.md), section 3 | ZID6, ZID9 | — |
| 4. Presentation and frame pacing | [vulkan/02-new-extensions-2025-2026](../../research/vulkan/02-new-extensions-2025-2026.md), section 4 | nothing new: the Android 17 loader's entries and the 512.800.39 / .64 split are D11.29 and D14.28; Mesa's dates are in the link-10 file of this queue | D11.29, D14.28, D12.55 |
| 5. Mobile and tile-based GPUs | [vulkan/02-new-extensions-2025-2026](../../research/vulkan/02-new-extensions-2025-2026.md), section 5 | ZID10 | D11.24, D11.35, B11.5 |
| 6. Ray tracing and very large geometry | [vulkan/02-new-extensions-2025-2026](../../research/vulkan/02-new-extensions-2025-2026.md), section 6 | nothing new: the .39 driver has no ray-tracing pipelines (D11.24); these are desktop extensions | D11.24 |
| 7. Machine learning and new number types | [vulkan/02-new-extensions-2025-2026](../../research/vulkan/02-new-extensions-2025-2026.md), section 7 | nothing new: no game route on the phone uses them | — |
| 8. Video | [vulkan/02-new-extensions-2025-2026](../../research/vulkan/02-new-extensions-2025-2026.md), section 8 | nothing new: no game route on the phone uses Vulkan Video | — |
| 9. Platforms and tools | [vulkan/02-new-extensions-2025-2026](../../research/vulkan/02-new-extensions-2025-2026.md), section 9 | nothing new: platform and tool extensions; `VK_SEC_ubm_surface` has no proposal and no app on the phone is shown to use it | — |
| 10. The full timeline | [vulkan/02-new-extensions-2025-2026](../../research/vulkan/02-new-extensions-2025-2026.md), section 10 | ZID11 | — |
| The short version | [vulkan/03-descriptor-heaps](../../research/vulkan/03-descriptor-heaps.md), "The short version" | ZID5 | D12.54, L12.23 |
| 1. The problem it solves | [vulkan/03-descriptor-heaps](../../research/vulkan/03-descriptor-heaps.md), section 1 | nothing new: the history of the binding model | — |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| ZID6 | Turnip commits and their first Mesa release: `VK_EXT_shader_uniform_buffer_unsized_array` (b828bba6f6) and `VK_KHR_depth_clamp_zero_one` (ff4e1b9ed9), both 11 Feb 2026, in 26.1; `VK_KHR_maintenance9` (9ee6a23b8f, 20 Mar 2026) in 26.2. | [doc] | src | [vulkan/02-new-extensions-2025-2026](../../research/vulkan/02-new-extensions-2025-2026.md), sections 1 and 3 | link 12; confirms the section's Turnip entries; a Turnip build on a base older than 26.2 lacks maintenance9 (whether GameNative's Gen8 V30 has it depends on its Mesa base, link 12) |
| ZID9 | Turnip implements `VK_EXT_custom_resolve` since 520e3f3a47 (first in Mesa 26.0); it is listed at main (`tu_device.cc` line 333). | [doc] | src | [vulkan/02-new-extensions-2025-2026](../../research/vulkan/02-new-extensions-2025-2026.md), section 3 | link 12; the section names no driver; a tile-friendly MSAA resolve that only Turnip offers here [inferred]; no app on the phone is shown to use it |
| ZID11 | Mesa's header imports match the timeline's spec updates where both exist: 1.4.340 on 23 Jan 2026 (b30f780c4f), 1.4.348 on 3 Apr 2026 (eff4c00112), 1.4.350 on 1 May 2026 (7a56d8112f), 1.4.368 on 6 Nov 2026 (10981f211f); 1.4.369 is not in Mesa main yet. | [doc] | src | [vulkan/02-new-extensions-2025-2026](../../research/vulkan/02-new-extensions-2025-2026.md), section 10 | link 11; dates the timeline; no effect on the phone |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|

## Corrections found

None.
