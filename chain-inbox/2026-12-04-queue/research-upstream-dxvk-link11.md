# research/upstream-dxvk, link 11: DXVK's version and feature gate, as the phone's drivers meet it

> **Slice:** `research-upstream-dxvk-link11` · **Prefix:** `YY` · **Sections:** 1 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 4 of 4 data lines

D14.1 already holds the gate; this section adds the exact log strings a reader will see on the phone, the rule that skips software drivers, and DXVK's Wine minimum. Read again in DXVK master (736e80b): the queue test asks for one family with both graphics and compute, and a CPU driver is skipped only when a hardware GPU is also present and no name or UUID filter is set.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| 1. The version and feature gate | [upstream-dxvk/03](../../research/upstream-dxvk/03-vulkan-requirements-and-device-selection.md), section 1 | YYD1, YYD2, YYD3, YYD4 | D14.1, D14.2, L14.1 |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| YYD1 | DXVK master (736e80b) `DxvkDeviceCapabilities::checkDeviceCompatibility()` (`src/dxvk/dxvk_device_info.cpp`) returns, in this order: "Device does not support Vulkan 1.3"; "Device does not have a graphics queue" (no queue family with both graphics and compute bits, `enableQueues()`); "Device does not support required feature '<name>' (extension: <ext>)"; and, without descriptor heaps, "Device does not support 256 of push data" (`MaxTotalPushDataSize` = 256, `dxvk_limits.h`). Only the first failure is reported. | [doc] | src | [upstream-dxvk/03](../../research/upstream-dxvk/03-vulkan-requirements-and-device-selection.md), section 1 | link 11 and link 14; refines D14.1 with the strings O14.1's info-level run would print, one missing row per run |
| YYD2 | DXVK master (736e80b) `DxvkDeviceFilter::testAdapter()` logs "Found device: <name> (<driver> <version>)" for every Vulkan device, then "  Skipping: <reason>" for an incompatible one, "  Skipping: Device filter" or "UUID filter" for one excluded by `DXVK_FILTER_DEVICE_NAME` (or `dxvk.deviceFilter`) or `DXVK_FILTER_DEVICE_UUID`, and "  Skipping: Software driver" for a CPU device. | [doc] | src | [upstream-dxvk/03](../../research/upstream-dxvk/03-vulkan-requirements-and-device-selection.md), section 1 | link 11 and link 14; adds to D14.32 (the device lines of the log) |
| YYD3 | DXVK master (736e80b) `DxvkInstance` sets the skip-CPU-devices flag only when at least one non-CPU device is enumerated, and a name or UUID filter clears it; so llvmpipe or lavapipe is used when it is the only device or when a filter names it. | [doc] | src | [upstream-dxvk/03](../../research/upstream-dxvk/03-vulkan-requirements-and-device-selection.md), section 1 | link 11; refines the section's "skipped unless a filter is set": a phone whose GPU driver failed to load would fall to a software device if one were present, not to nothing |
| YYD4 | DXVK's README at master (736e80b) lists "wine 10.0 or newer" as a build requirement, raised on 9 Jan 2026 (commit 525d54b6, "[meta] Update minimum wine version in readme"); the DXVK wiki asks for Wine 10.1+ for winevulkan. | [doc] | src | [upstream-dxvk/03](../../research/upstream-dxvk/03-vulkan-requirements-and-device-selection.md), section 1 | link 13 and link 14; F7 Wine 7013/7014 (Proton 11.0-2, Wine 11 base, D13.1) clears both |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|
| YYL1 | The first info-level DXVK log on the phone answers the gate in one line per Vulkan device: "Found device: … (… <version>)" names the driver the Wrapper exposed, and either nothing or a single "Skipping:" reason follows. A driver missing two required rows shows only the first, so a failed gate on one driver needs a fixed rerun before a second gap is known. | YYD1, YYD2, D14.32, O14.1 | link 14; refines O14.1 and B14.2 (B14.2's check should list every missing row, which DXVK's log does not) |

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|

## Corrections found

None. The section's "Software (CPU) devices … are skipped too, unless the user sets a name or UUID filter" leaves out that the skip applies only when a hardware device is also present (YYD3); a precision, not a contradiction.
