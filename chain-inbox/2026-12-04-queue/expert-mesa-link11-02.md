# expert/mesa, link 11: device loss, Mesa's 2026 releases for the A830, the KGSL back end and the Android allow list

> **Slice:** `expert-mesa-link11-02` · **Prefix:** `WJ` · **Sections:** 13 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 5 of 6 data lines (as staged: 22 of 29)

The finding that matters most for GTA V: a Turnip package built the way Mesa's Android documentation shows (`-Dplatform-sdk-version=34`, strict by default) hides `VK_KHR_maintenance5`, `VK_KHR_maintenance6` and `VK_KHR_load_store_op_none`, which current DXVK requires, so such a package cannot start a DXVK game whatever the phone's Android level; which level GameNative's V30 and the other candidate packages were built at is unread. Read again at the pinned Mesa tree, the two November fixes that make the firmware rollover workaround reach KGSL are only on `main` and carry no stable trailer, so 26.3.0 and 26.3.1 run the A830 without it. One chain line needs a qualifier: D12.67 says only a VPC typo fix among main's Oct–Nov A8xx fixes has a stable trailer, but the 1 GiB descriptor fix also has one; it is true only of the fixes not already released.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| In flux at the pin | [expert/mesa/10](../../expert/mesa/10-adreno-hardware-generations.md), "In flux at the pin" | WJD1 | D12.67 |
| Terms | [expert/mesa/10](../../expert/mesa/10-adreno-hardware-generations.md), "Terms" | WJD2 | D11.46 |
| 10. Faults, hangs and device loss | [expert/mesa/11](../../expert/mesa/11-debugging-and-testing.md), section 10 | WJD3, WJD4, WJD5, WJD6, WJL4, WJO2 | D12.36, L12.11, S12.8; the KGSL messages are WID7, WID8 (`expert-mesa-link11-01`) |
| 1. The model in one screen | [expert/mesa/12](../../expert/mesa/12-bleeding-edge-2026.md), section 1 | WJD7, WJD8 | D12.9, D12.13 |
| 4. Adreno 8xx at the pin | [expert/mesa/12](../../expert/mesa/12-bleeding-edge-2026.md), section 4 | WJD9, WJD10, WJD11, WJD12, WJD13, WJD14, WJL1, WJL2 | D12.10, D12.12, D12.66, D12.67, L12.3, L12.21 |
| 7. The KGSL back end in 2026 | [expert/mesa/12](../../expert/mesa/12-bleeding-edge-2026.md), section 7 | WJD15, WJD16 | D12.10, D12.69, D12.75 |
| 5. Exposing an extension or feature | [expert/mesa/13](../../expert/mesa/13-recipes.md), section 5 | WJD17, WJD18 | D12.10 |
| 10. An ir3 optimisation, with statistics | [expert/mesa/13](../../expert/mesa/13-recipes.md), section 10 | WJD19, WJL5 | — |
| 4. The Android allow list: why a package can hide KHR extensions | [expert/mesa/15](../../expert/mesa/15-turnip-on-android.md), section 4 | WJD20, WJD21, WJD22, WJL3, WJO1 | D14.2, D14.3, L14.2 |
| 5. The KGSL back end, from the Android side | [expert/mesa/15](../../expert/mesa/15-turnip-on-android.md), section 5 | WJD23, WJD24, WJD25 | D11.46, D12.41, D12.73 |
| Invariants | [expert/mesa/15](../../expert/mesa/15-turnip-on-android.md), "Invariants" | WJD26; I2 and I5 restate WJD24 and WID3 | — |
| How to change it | [expert/mesa/15](../../expert/mesa/15-turnip-on-android.md), "How to change it" | WJD27 | — |
| In flux at the pin | [expert/mesa/15](../../expert/mesa/15-turnip-on-android.md), "In flux at the pin" | WJD28, WJD29 | — |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| WJD8 | Turnip's gen8 support (`a9f05399ae4` "tu: gen8 support", landed 20 Jan 2026) is an ancestor of `26.0-branchpoint`, so Mesa 26.0 is the first release that can start the Adreno 830. | [doc] | src | [expert/mesa/12](../../expert/mesa/12-bleeding-edge-2026.md), section 1 | link 12; with D12.9 |
| WJD9 | The A830's own properties (`9da2ebf09c0`, 17 Feb 2026) are first in 26.1, and the removal of the enforced `TU_DEBUG_FLUSHALL` on A8xx (`9931034dca0`, 20 Apr 2026) first in 26.2: a 26.0 Turnip ran the A830 without its properties and every 26.0 or 26.1 Turnip flushed after every draw (ancestry against the branch-point tags). | [doc] | src | [expert/mesa/12](../../expert/mesa/12-bleeding-edge-2026.md), section 4 | link 12; a package based on 26.0 or 26.1 is not representative of current Turnip on the A830 |
| WJD16 | 46 commits of 2026 touch `src/freedreno/vulkan/tu_knl_kgsl.cc` up to the pin, and 21 of them carry an AI trailer (`Assisted-by` or `Generated-by`). | [doc] | src | [expert/mesa/12](../../expert/mesa/12-bleeding-edge-2026.md), section 7 | link 12; the KGSL back end is written by a few people and tested by no CI (WJD14) |
| WJD21 | DXVK at its pin requires `khrLoadStoreOpNone`, `khrMaintenance5`, `khrMaintenance6` and `khrSwapchain` (`ENABLE_EXT(..., true)` in `src/dxvk/dxvk_device_info.cpp`) and otherwise refuses the device with "Device does not support required feature '…'"; `khrMaintenance7` to `11` are optional. | [doc] | src | [expert/mesa/15](../../expert/mesa/15-turnip-on-android.md), section 4 | link 14; with D14.2, D14.3 |
| WJD27 | Mesa's route for a KGSL change: edit `tu_knl_kgsl.cc` only, behind a probe in `tu_knl_kgsl_load()`, keep msm untouched, and say in the merge request that it was tested on a device, since no CI job runs KGSL. | [doc] | report | [expert/mesa/15](../../expert/mesa/15-turnip-on-android.md), "How to change it" | link 12; no Turnip patch is planned here |
| WJD28 | Mesa reworked its extension generator on 20 Nov 2026 (`20781acc45e` "vulkan: Convert vk_extensions.py to use data classes", `3895a783982` "Drop beta extensions from vk_device_extension_table"); the allow-list mechanics of WJD20 need a re-read at any newer pin. | [doc] | src | [expert/mesa/15](../../expert/mesa/15-turnip-on-android.md), "In flux at the pin" | link 12 |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|
| WJL1 | No Mesa release up to 26.3.1 applies the firmware rollover workaround on KGSL, and its working form reaches a release only with 27.0 unless someone adds a trailer or picks it by hand; a Turnip built from `main` after 12 Nov 2026 is the only package that has it [inferred]. | WJD10, WJD13 | link 12; adds to L12.3, L12.21 |
| WJL2 | D12.67's "only a VPC typo fix has a stable trailer" is true of main's Oct–Nov A8xx fixes that were not yet released: `5b2db4b8e3e` (the 1 GiB descriptor fix) also carries `Fixes:` and is already in 26.3.0 (D12.10), and the KGSL repair `baa85bd0782` carries one too (D12.66's staged fix). | WJD12, WJD13 | link 12; qualifies D12.67; L12.3 stands |
| WJL3 | The allow list uses the API level the package was built for, not the phone's: a strict Turnip package built below 35 hides `maintenance5`, `maintenance6` and `load_store_op_none` and so cannot run current DXVK (GTA V Legacy), and one built for 36 still hides `maintenance8` and `maintenance9`; `-Dandroid-strict=false` removes the filter [inferred from both sources]. | WJD20, WJD21, WJD22 | link 12 (link 14); a must line for O12.1's probes |
| WJL4 | A Turnip device loss in a GameNative game leaves only the KGSL reset status and errno; `MESA_VK_ABORT_ON_DEVICE_LOSS=1` in the container's environment would turn the first loss into an abort with a native backtrace, a cheaper first step than flushall for locating it [inferred]. | WJD3, WJD6, WID8 | link 12 (link 17); adds to L12.11, S12.8 |
| WJL5 | Under KGSL the phone has no GPU performance counters (WID6), so the ir3 statistics from pipeline executable properties are the only per-shader cost numbers a Turnip A/B can read, and they are proxies, not frame times [inferred]. | WJD19, WID6 | link 12; with O11.13 |

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|
| WJO2 | Whether `MESA_VK_ABORT_ON_DEVICE_LOSS=1` leaves a readable backtrace in a GameNative container | Set it under the game's menu › Edit container › Environment for the session after a `DEVICE_LOST`, then read the tombstones in `adb bugreport` (D10.28) | phone, wireless adb | Whether a Turnip device loss can be located without a debug build (L12.11) |

## Corrections found

- **chain D12.67** says "of main's Oct–Nov A8xx fixes only a VPC typo fix has a stable trailer". At the pin `5b2db4b8e3e` (the 1 GiB descriptor fix, already in 26.3.0 per D12.10) and the KGSL repair `baa85bd0782` (D12.66's staged fix) also carry `Fixes:`; the line holds only for the fixes not yet released. Staged as WJL2, from WJD12 and WJD13.
