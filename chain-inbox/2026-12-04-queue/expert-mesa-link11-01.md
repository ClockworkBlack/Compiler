# expert/mesa, links 11 and 12: Turnip's KGSL back end, its memory and limits, and the Adreno 830's device entry

> **Slice:** `expert-mesa-link11-01` · **Prefix:** `WI` · **Sections:** 13 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 0 of 1 data lines (as staged: 17 of 27)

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
