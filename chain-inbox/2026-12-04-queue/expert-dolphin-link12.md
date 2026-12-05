# expert/dolphin, link 19 (queued under link 12): how Dolphin tells Qualcomm's driver from Turnip on the Fold 7

> **Slice:** `expert-dolphin-link12` · **Prefix:** `QL` · **Sections:** 3 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 5 of 7 data lines (src)

How Dolphin classes the Adreno 830's two drivers and what the class changes, re-read at the pinned tree (`44f6a703cbf2`). It belongs to link 19 (and S19.3's driver A/B), touching link 12 for the Turnip side. The chain holds the outcome (D19.13: Turnip is Mesa/freedreno, no Qualcomm rows); new here are the mechanism's edge cases: Dolphin reads `driverID` only from a device reporting Vulkan 1.2 or later, so a Turnip build reporting 1.1 would be classed as Qualcomm's driver, and the game screen is recreated on every fold because `EmulationActivity` declares no configuration changes.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| 3.4 Identifying the driver | [expert/dolphin/06](../../expert/dolphin/06-vulkan-backend.md), section 3.4 | QLD1–QLD3 | D19.13 (Turnip maps to Mesa/freedreno) |
| 4.3 Qualcomm's driver against Turnip, on the Fold 7 | [expert/dolphin/06](../../expert/dolphin/06-vulkan-backend.md), section 4.3 | QLD4, QLD5 | D19.13, D19.14, D19.4 (`0x80320027` inside the gate) |
| By symptom on the phone | [expert/dolphin/README](../../expert/dolphin/README.md), "By symptom on the phone" | QLD6, QLD7 | — |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| QLD1 | Dolphin's `VulkanContext::InitDriverDetails()` first checks `DriverIsMesa(driverID)` (RADV, Intel's Mesa driver, llvmpipe, Turnip, V3DV, PanVK, Venus, Dozen, NVK, Imagination's Mesa driver, Honeykrisp): those are `VENDOR_MESA`, and `VK_DRIVER_ID_MESA_TURNIP` is `DRIVER_FREEDRENO`. Otherwise it goes by vendor ID or name: 0x5143 or "Adreno" is `VENDOR_QUALCOMM`, `DRIVER_QUALCOMM` ("Currently only the Qualcomm binary driver exists for Adreno.") | [doc] | src | [expert/dolphin/06](../../expert/dolphin/06-vulkan-backend.md), section 3.4 | link 19: held in outcome as D19.13 |
| QLD2 | Dolphin reads `driverID` only when the device reports Vulkan 1.2 or later (the `PhysicalDeviceInfo` constructor chains `VkPhysicalDeviceVulkan12Properties` only then; "driver_id may be 0 on vulkan < 1.2"); a Turnip reporting 1.1 would have `driverID` 0, fall through to vendor 0x5143 and be classed as Qualcomm's driver | [doc] | src | [expert/dolphin/06](../../expert/dolphin/06-vulkan-backend.md), section 3.4 (the consequence is the note's [inferred]) | link 19, link 12: every Turnip in C12.2 reports 1.4 (D19.54: Banners-AIO Vulkan 1.4.368), so this does not bite unless a build caps its version |
| QLD3 | Dolphin's `driverVersion` has been copied from the device only since `003c61b7` (authored 16 Aug 2026), merged with `4ba37f1d` in `eb236466` (4 Oct 2026) | [doc] | src | [expert/dolphin/06](../../expert/dolphin/06-vulkan-backend.md), section 3.4 | link 19: held as D19.2, D19.3 |
| QLD4 | On the Fold 7's system driver (512.800.39, `0x80320027`, above `0x802bc000`) all seven Vulkan rows that can match apply: D24_S8 depth, no reversed depth range, coherent staging memory, no primitive restart, the extra readback blit, the TEV colour work-around, one precompile thread | [inferred] | report | [expert/dolphin/06](../../expert/dolphin/06-vulkan-backend.md), section 4.3 | link 19: restates D19.4 and D19.14 |
| QLD5 | On Turnip Dolphin applies only the Android precompile row: the EFB depth buffer is D32F, reversed depth range and primitive restart are used, staging memory follows VMA's defaults, readbacks copy straight from the optimal image, and the TEV generator change is off; there is no `DRIVER_FREEDRENO` row in `DriverDetails.cpp` | [doc] | src | [expert/dolphin/06](../../expert/dolphin/06-vulkan-backend.md), section 4.3 | link 19: refines D19.13 with what each missing row changes; L19.4 |
| QLD6 | Dolphin's `EmulationActivity` declares no `android:configChanges` in `Source/Android/app/src/main/AndroidManifest.xml` (the settings activity declares `orientation\|screenSize`), so folding or unfolding the Fold 7 recreates the game screen while emulation keeps running; it declares `android:preferMinimalPostProcessing="true"` | [doc] | src | [expert/dolphin/README](../../expert/dolphin/README.md), "By symptom on the phone" | link 19: a black screen or restart after a fold is expected behaviour to test (QKO1 of `expert-dolphin-link11`) |
| QLD7 | The expert notes route Dolphin symptoms on the phone: first-effect stutter to shader compilation (`05`), a difference between drivers to the workaround table (`06`), a custom driver that does not load to `06` and `07`, a fold problem to `07`, an ignored per-game setting to `08` | [doc] | report | [expert/dolphin/README](../../expert/dolphin/README.md), "By symptom on the phone" | link 19: an M line pointer rather than data |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|
| QLL1 | NFL Street's driver A/B in Dolphin (S19.3) changes six Dolphin code paths at once besides the driver: depth format, depth range, primitive restart, staging memory, readback copies and the colour work-around. A picture difference between the arms is not evidence about either driver until those are ruled out | QLD4, QLD5, L19.4 | link 19: C19.3 |

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|
| QLO1 | Which Vulkan version each Turnip the owner might load reports to Dolphin | Dolphin's log line "Using Vulkan 1.{}, supported: …" and the driver block, per driver | phone | QLD2 |

## Corrections found

None.
