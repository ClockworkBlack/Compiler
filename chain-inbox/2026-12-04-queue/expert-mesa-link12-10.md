# expert/mesa, link 12: the A8xx register and packet layer, and how Turnip's switches and logs behave on a phone

> **Slice:** `expert-mesa-link12-10` · **Prefix:** `WT` · **Sections:** 19 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 0 of 0 data lines (as staged: 21 of 32)

These sections add what the chain lacks about debugging Turnip on the phone: every switch is read once per process, the environment beats the Android property (so GameNative's TU_DEBUG always hides `debug.mesa.tu.debug`), a release Turnip never writes its Vulkan error text such as "GPU faulted or hung" to logcat, and KGSL gives no crash dump and no performance counters on an A8xx. The main correction: the report dates `noconform`'s removal "10 Apr 2026", which is its author date; it landed on Mesa main on 23 Sep 2026 (26.3), so V30, built from main of 25 Apr, still knows `noconform` (WTD20), as L12.14 already implies. The A830's UBWC 5 maps to the same swizzle and macrotile settings as UBWC 4 (WTD6).

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| 8. The register database | [expert/mesa/10](../../expert/mesa/10-adreno-hardware-generations.md), section 8 | WTD1 | — |
| 9. Packets | [expert/mesa/10](../../expert/mesa/10-adreno-hardware-generations.md), section 9 | WTD2 | — |
| 10. Concepts the driver code assumes | [expert/mesa/10](../../expert/mesa/10-adreno-hardware-generations.md), section 10 | WTD3, WTD4, WTD5, WTD6 | D11.52 (the 2,256 KiB carve-out and 10,032 KiB left), D12.33 (UBWC 1 to 6 accepted) |
| 11. Tools around the driver | [expert/mesa/10](../../expert/mesa/10-adreno-hardware-generations.md), section 11 | WTD7 | — |
| 12. The A8xx bring-up, by date | [expert/mesa/10](../../expert/mesa/10-adreno-hardware-generations.md), section 12 | WTD8, WTD9 | D12.7, D12.9, D12.65 (LRZ on since 23 Jan), D12.8 (flushall removal) |
| Invariants | [expert/mesa/10](../../expert/mesa/10-adreno-hardware-generations.md), "Invariants" | WTD10 | — |
| How to change it | [expert/mesa/10](../../expert/mesa/10-adreno-hardware-generations.md), "How to change it" | nothing new: steps and exemplar commits for adding an id, a quirk or a register | — |
| How to check | [expert/mesa/10](../../expert/mesa/10-adreno-hardware-generations.md), "How to check" | WTD11 | — |
| Not covered | [expert/mesa/10](../../expert/mesa/10-adreno-hardware-generations.md), "Not covered" | WTO1 | D12.52, D12.73 (UBWC version and fuse unread or inferred) |
| 1. The model in one screen | [expert/mesa/11](../../expert/mesa/11-debugging-and-testing.md), section 1 | WTD12, WTD13 | — |
| 2. Map | [expert/mesa/11](../../expert/mesa/11-debugging-and-testing.md), section 2 | nothing new: a file map | — |
| 3. How options are read, and when | [expert/mesa/11](../../expert/mesa/11-debugging-and-testing.md), section 3 | WTD14, WTD15, WTD16, WTD17 | D12.42 (the property exists; GameNative always sets TU_DEBUG) |
| 4. Where messages go, and what a release build hides | [expert/mesa/11](../../expert/mesa/11-debugging-and-testing.md), section 4 | WTD18, WTD19 | — |
| 5. Mesa-wide and runtime switches that matter for a Vulkan driver | [expert/mesa/11](../../expert/mesa/11-debugging-and-testing.md), section 5 | WTD20, WTD21, WTD22, WTD23 | D8.27 (the probe's TU_DEBUG), L12.14 (noconform removed in 26.3) |
| 6. TU_DEBUG as an isolation tool | [expert/mesa/11](../../expert/mesa/11-debugging-and-testing.md), section 6 | WTD24, WTD25 | D12.42 (TU_DEBUG_FILE exists) |
| 7. Locating a bug, layer by layer | [expert/mesa/11](../../expert/mesa/11-debugging-and-testing.md), section 7 | WTD26 | C12.7 (one switch per seen fault) |
| 8. Shaders: dump, replace, bisect, and the caches in the way | [expert/mesa/11](../../expert/mesa/11-debugging-and-testing.md), section 8 | WTD27 | WSD14 (staged: the cache key masks print flags) |
| 9. Command-stream capture: rd files and the decode tools | [expert/mesa/11](../../expert/mesa/11-debugging-and-testing.md), section 9 | WTD28, WTD29 | — |
| 11. Performance: u_trace, Perfetto, counters and autotune | [expert/mesa/11](../../expert/mesa/11-debugging-and-testing.md), section 11 | WTD30, WTD31, WTD32 | D15.15, D12.61 (prefer_sysmem for DXVK and vkd3d), D12.42 (TU_AUTOTUNE_ALGO) |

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

- [expert/mesa/11](../../expert/mesa/11-debugging-and-testing.md), section 5 and Pitfalls P2: `noconform` "removed in `82b868960e0` (10 Apr 2026)" and "dead since". 10 Apr is the author date; Mesa's history shows the commit landed on main on 23 Sep 2026 and is first in the 26.3 branch (WTD20). V30, from main of 25 Apr, still has the flag.
- [expert/mesa/10](../../expert/mesa/10-adreno-hardware-generations.md), section 10 ("UBWC 5 and 6 since `75fad9e2c4e`, Jan 2026") and section 12 (listed under "Dec 2025 – Jan 2026"): the commit was written 13 Jan but landed on main on 2 Apr 2026 (WTD6); it is first in Mesa 26.1, as D12.8 says.
