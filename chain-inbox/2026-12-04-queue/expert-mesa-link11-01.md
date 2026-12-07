# expert/mesa, links 11 and 12: Turnip's KGSL back end, its memory and limits, and the Adreno 830's device entry

> **Slice:** `expert-mesa-link11-01` · **Prefix:** `WI` · **Sections:** 13 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 5 of 10 data lines (as staged: 17 of 27)

These sections describe how upstream Turnip (Mesa main at `d6cc2dc2e4`, 3 Dec 2026) runs on Qualcomm's KGSL kernel driver, the path GameNative's Turnip takes on the Fold 7, and how the Adreno 830 is identified and described. Most of it belongs to link 12 (Turnip) rather than link 11 (Qualcomm's driver), and two findings tighten chain lines from the source: Turnip's heap is 75 % of RAM with no address-space cap on KGSL, which gives exactly D12.56's 11,327 MiB from the phone's 15,103 MiB; and Turnip reports the KGSL chip id as `deviceID`, so the probe's "device 0x0001" (D11.47) is the low half of 0x44050001, the revision-2 id of D11.46. A builds-window finding for link 12: Mesa main from 25 Aug to 12 Nov 2026 ran on KGSL without a working 4 GiB IB1-rollover workaround, which covers the bases of Turnip Gen8 V38 and V39.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| 5. Extensions, features and properties | [expert/mesa/04](../../expert/mesa/04-vulkan-runtime.md), section 5 | WID1 | — |
| 4. The kernel back ends | [expert/mesa/05](../../expert/mesa/05-turnip-architecture.md), section 4 | WID2, WID3 | D12.2 |
| KGSL in depth | [expert/mesa/05](../../expert/mesa/05-turnip-architecture.md), "KGSL in depth" | WID4, WID5, WID6, WID7, WID8, WIL1 | D12.10, D12.73, D12.75 |
| 5. Buffer objects and memory | [expert/mesa/05](../../expert/mesa/05-turnip-architecture.md), section 5 | WID9, WID10, WID11, WID12, WID13, WIL2, WIL3 | D12.56, D11.21 |
| 7. Features and properties | [expert/mesa/05](../../expert/mesa/05-turnip-architecture.md), section 7 | WID14, WID15, WID16, WIL4 | D12.9, D12.43, D12.44, D12.14 |
| Invariants | [expert/mesa/05](../../expert/mesa/05-turnip-architecture.md), "Invariants" | WID17 | — |
| Pitfalls | [expert/mesa/05](../../expert/mesa/05-turnip-architecture.md), "Pitfalls" | WID18, WID19 | D12.10 |
| Terms | [expert/mesa/05](../../expert/mesa/05-turnip-architecture.md), "Terms" | nothing new: a glossary of the back-end terms staged above | — |
| 3. Identifying the GPU | [expert/mesa/10](../../expert/mesa/10-adreno-hardware-generations.md), section 3 | WID20, WID21 | D11.46, D11.47, D17.15 |
| 5. The generations as the code sees them | [expert/mesa/10](../../expert/mesa/10-adreno-hardware-generations.md), section 5 | WID22 | D11.35, D11.38 |
| 6. The Adreno 830's entry, and who reads it | [expert/mesa/10](../../expert/mesa/10-adreno-hardware-generations.md), section 6 | WID23, WID24, WID25 | D12.11, D12.73, D11.37 |
| 7. Quirks | [expert/mesa/10](../../expert/mesa/10-adreno-hardware-generations.md), section 7 | WID26 | — |
| Pitfalls | [expert/mesa/10](../../expert/mesa/10-adreno-hardware-generations.md), "Pitfalls" | WID27 | D12.67 |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| WID9 | Turnip's `tu_bo_init_new_explicit_iova()` (`tu_knl.cc`) swaps an uncached memory request for the cached-coherent type when the drirc option `tu_override_uncached_as_cache_coherent` set `preferred_uncached_as_cached_index`. | [doc] | report | [expert/mesa/05](../../expert/mesa/05-turnip-architecture.md), section 5 | link 12; the consumer of FEX's variable (WCD38) |
| WID17 | Turnip's pipeline-cache UUID (`tu_device_get_cache_uuid()`) hashes the driver's build id, the low 32 bits of the chip id, `uche_trap_base` and the device's compiler-options bitfield, so any Turnip build change empties the app's Turnip pipeline cache. | [doc] | src | [expert/mesa/05](../../expert/mesa/05-turnip-architecture.md), "Invariants" | link 12 (link 14); a driver swap in GameNative costs a cold DXVK/VKD3D pipeline cache, like D18.32's rule |
| WID18 | Mesa `e984ef294ea` (8 Oct 2026) and `1da50a1b940` (8 Oct) fixed KGSL zero-timeout waits ("wait forever") and lost sync objects on merge; `baa85bd0782` (21 Nov 2026) fixed `kgsl_syncobj_wait_any()` reading an uninitialised vector and carries "Assisted-by: LLM", as do several KGSL fixes of autumn 2026. | [doc] | src | [expert/mesa/05](../../expert/mesa/05-turnip-architecture.md), "Pitfalls" | link 12; refines D12.10, D12.69 |
| WID19 | Turnip's `queue_submit()` returns from early error paths with `submit_mutex` still held (a failed `tu_insert_dynamic_cmdbufs()`, a failed `tu_submit_create()` that then returns `VK_SUCCESS`, a failed patchpoint resolve), so after such an out-of-memory failure the next submit on that device deadlocks. | [doc]; [inferred] (the deadlock) | report | [expert/mesa/05](../../expert/mesa/05-turnip-architecture.md), "Pitfalls" | link 12; a hang under memory pressure, with WID12 |
| WID21 | `FD_DEV_FEATURES=name=value:…` accepts every property and quirk name any entry sets (quirks by full field name, such as `QCTDD13523866_dummy_alu`); an unknown name logs "Invalid feature" and calls `exit(1)` inside the app that loaded the driver; top-level sizes (`gmem_size`, `num_ccu`) cannot be overridden. | [doc] | report | [expert/mesa/10](../../expert/mesa/10-adreno-hardware-generations.md), section 3 | link 12 (link 17); the mechanism behind D17.15 and S17.21 |
| WID23 | Mesa's Adreno 830 entry (`add_gpus()` for "Adreno (TM) 830"): GMEM 12 MiB, 6 CCUs, 3 slices, tiles aligned 96 × 32 and at most 16416 × 16384, 32 VSC pipes, `cs_shared_mem_size` 32 KiB, `wave_granularity` 2, `fibers_per_sp` 4096 (64 × 2 × 32). | [doc] | src | [expert/mesa/10](../../expert/mesa/10-adreno-hardware-generations.md), section 6 | link 12; agrees with D11.37 (12 MiB GMEM); the 32 KiB compute shared memory D12.25 and D12.26 compare against |
| WID24 | On the Adreno 830 the quirk `QCTDD10982019_double_pvtmem_size` doubles per-wave private memory ("Hw calculates pvtmem address using wave128", `791d6d0fafe`, 24 Nov 2026), and `QCTDD12766770_r8g8_fc_alignment` keeps R8G8 images out of the generic clear, which "may lead to a GPU fault" (`use_generic_clear_for_image_clear()`, `tu_clear_blit.cc`). | [doc] | src | [expert/mesa/10](../../expert/mesa/10-adreno-hardware-generations.md), section 6 | link 12; the first is D12.11's private-memory fix in Mesa's form |
| WID25 | Turnip offers the A830's ray-tracing extensions (`KHR_acceleration_structure`, `KHR_ray_query`, no ray-tracing pipelines) only when `has_sw_fuse` is set and KGSL's `KGSL_PROP_IS_RAYTRACING_ENABLED` says so (`tu_kgsl_get_raytracing()`). | [doc] | report | [expert/mesa/10](../../expert/mesa/10-adreno-hardware-generations.md), section 6 | link 12; agrees with D12.73 |
| WID26 | Mesa's named Qualcomm quirks (`QCTDD…`, tested with `FD_QUIRK()` or `IR3_QUIRK()`) were introduced by `a3c6dff67a6` (Rob Clark, 28 Jul 2026), and older `*_quirk` properties were converted over the following weeks; builds based on Mesa before August 2026 carry the same workarounds under older property names. | [doc] | report | [expert/mesa/10](../../expert/mesa/10-adreno-hardware-generations.md), section 7 | link 12; reading V30's (April 2026) source needs the old names |
| WID27 | Mesa's A830 properties (`9da2ebf09c0`, 17 Feb 2026) had a wrong `reg_size_vec4` on `a8xx_gen1` until `36109534948` (authored 23 Feb, landed 20 Mar 2026), and VPC position-cache sizes until `901c006e67b` (20 Nov 2026); a wrong property is a silent misrender, not an error. | [doc] | src | [expert/mesa/10](../../expert/mesa/10-adreno-hardware-generations.md), "Pitfalls" | link 12; with D12.67 (the VPC typo fix): builds based before 20 Nov 2026, V30, V38 and V39 included, lack the VPC fix [inferred from their bases, D12.60, D12.69] |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|
| WIL1 | A `DEVICE_LOST` in GTA V on Turnip can be sorted from the log alone: "GPU faulted or hung" (a reset charged to this context), "KGSL timestamp wait failed" with `EPROTO`/`ENOENT`, or "submit failed"; an innocent reset caused by another app does not lose the device [inferred]. | WID7, WID8, D12.36 | link 12 (link 15); what to read before any TU_DEBUG A/B (C12.7) |
| WIL2 | The probe's 11,327 MB heap (D12.56) is exactly upstream Turnip's 75 % rule on the phone's 15,103 MiB with no KGSL address-space cap, which confirms it came from Turnip's heap code; GTA V Enhanced on Turnip therefore has a hard GPU-allocation ceiling about 3.7 GiB below the stock driver's heap [inferred]. | WID11, WID12, D12.56, D11.21 | link 12 (link 15); turns D12.56's heap point from [inferred] into arithmetic on source |
| WIL3 | Turnip builds based on Mesa main between 25 Aug and 12 Nov 2026 ran on KGSL with the rollover flag silently dropped, so no 4 GiB workaround acted; V38 (base 19 Oct) and V39 (base 7 Nov) fall in that window, V30 (base 25 Apr) predates it, and only builds after 12 Nov carry both the working flag and its IB1-only scope [inferred]. A rare preemption-time wrong-IB hang is possible on V38/V39, not shown on any phone. | WID10, D12.60, D12.69 | link 12; one more difference between V30 and V38 for O12.1's A/B |

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|
| WIO1 | The full 32-bit `deviceID` Turnip reports on the phone, and whether KGSL offers cached-coherent memory there | `adb shell cmd gpu vkjson` cannot load Turnip; instead run the DirectX 12 probe or a Vulkan info tool inside a GameNative container on V30 with `TU_DEBUG=startup`, and read `deviceID` and the memory types (a type with HOST_CACHED and HOST_COHERENT) | phone | WIL4 (revision 2) and whether FEX's Turnip variable (WCD38) has any effect on this phone |

## Corrections found

None. (The queue's link guess, 11, is right for WIL4 only; the other lines belong to link 12.)
