# expert/dxvk, link 11: how DXVK negotiates with a driver, and what it does differently on Qualcomm's own driver

> **Slice:** `expert-dxvk-link11` · **Prefix:** `VB` · **Sections:** 4 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 9 of 9 data lines

DXVK knows Qualcomm only by Vulkan driver ID; it has no Qualcomm vendor constant, and it decodes driver versions with the standard Vulkan macro, which keeps 7 bits of the major number. So on the phone's own driver (0x80320027, 512.800.39 by Qualcomm's reading) every DXVK log line prints the version as 0.800.39, and a DXVK version cut-off written as 512.x could never match. A device-creation failure gets one retry in "safe mode", which drops only Nvidia's CUDA extensions, so it is no fallback for a Qualcomm driver fault.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| 3. Negotiation: how a device's answer becomes DXVK's choice | [expert/dxvk/09](../../expert/dxvk/09-vulkan-requirements-and-drivers.md), section 3 | VBD1, VBD2, VBD3, VBD4 | D14.1 (the gate: 1.3, graphics queue, 53 rows, 256 bytes of push data) |
| Elsewhere | [expert/dxvk/09](../../expert/dxvk/09-vulkan-requirements-and-drivers.md), "Elsewhere" | VBD5, VBD6 | D14.28 (Turnip's calibration trusted, Qualcomm's not), D14.15 (DXGI passes 0x5143) |
| Qualcomm and Turnip, in one list | [expert/dxvk/09](../../expert/dxvk/09-vulkan-requirements-and-drivers.md), "Qualcomm and Turnip, in one list" | VBD7, VBD8 | D14.4 (multi-draw off, constant arrays lowered), D14.5 (tiler mode), D14.7 (no descriptor heap), D14.28 |
| Invariants | [expert/dxvk/09](../../expert/dxvk/09-vulkan-requirements-and-drivers.md), "Invariants" | VBD9 | D14.1 |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| VBD1 | DXVK (pin `736e80be`) builds a device's capabilities in a fixed order: properties (stopping at once if `apiVersion` is below `VK_API_VERSION_1_3`), extensions, features through `vkGetPhysicalDeviceFeatures2` (core blocks for 1.1, 1.2 and 1.3; none for 1.4), properties, queues, memory, then its policy (`disableUnusedFeatures`), then enables every remaining supported feature. | [doc] | src | [expert/dxvk/09](../../expert/dxvk/09-vulkan-requirements-and-drivers.md), section 3 | link 11, link 14; adds to D14.1: Vulkan 1.4 features are never asked for |
| VBD2 | DXVK refuses a device with one of these messages: 'Device does not have a graphics queue', 'Device does not support required feature '<name>' (extension: <ext>)', or 'Device does not support 256 of push data' (without a descriptor heap, `maxPushConstantsSize` under `MaxTotalPushDataSize` = 256). | [doc] | src | [expert/dxvk/09](../../expert/dxvk/09-vulkan-requirements-and-drivers.md), section 3 | link 11, link 14; adds the exact log text to D14.1 and D14.32: what to look for after 'Skipping:' |
| VBD3 | DXVK creates the device from a fresh capability query; if `vkCreateDevice` fails it logs 'Failed to create Vulkan device: <result>, retrying 'safe mode'.' and tries once more, and safe mode only switches off `nvxBinaryImport` and `nvxImageViewHandle` (CUDA interop); a second failure throws 'Failed to initialize DXVK device.'. The retry came with `60978eb9`, first in DXVK 3.0; 2.4.1 tries once. | [doc] | src | [expert/dxvk/09](../../expert/dxvk/09-vulkan-requirements-and-drivers.md), section 3 | link 11, link 14; new: DXVK has no fallback for a driver that advertises a feature it cannot create |
| VBD4 | DXVK enables an extension only if one of its features is enabled; the one passive extension, enabled without a feature, is `VK_EXT_memory_budget` (`s_passiveExtensions`). | [doc] | src | [expert/dxvk/09](../../expert/dxvk/09-vulkan-requirements-and-drivers.md), section 3 | link 11, link 14; adds to D14.13 |
| VBD5 | DXVK's present-timing calibration trusts only ANV, RADV, llvmpipe, Turnip, NVK and Nvidia's driver; on any other driver, Qualcomm's included, a calibration that drifts past twice the allowed deviation is treated as an error rather than corrected from DXVK's own clock (`dxvk_presenter.cpp`). | [doc] | src | [expert/dxvk/09](../../expert/dxvk/09-vulkan-requirements-and-drivers.md), "Elsewhere" | link 11, link 14; agrees with D14.28 |
| VBD6 | DXVK's Direct3D 9 reports a GPU whose vendor is not AMD, Nvidia or Intel as an AMD RX 6700 XT (logging 'D3D9: Detected nonclassical vendor ID: 0x…'), unless options hide AMD; on Adreno 7xx it queries 8x MSAA per format, because those GPUs lack 8x MSAA for 128-bit formats (`d3d9_adapter.cpp`). The masking came with `d121ec5d`, first in DXVK 2.7; 2.4.1 passes the real vendor ID through. | [doc] | src | [expert/dxvk/09](../../expert/dxvk/09-vulkan-requirements-and-drivers.md), "Elsewhere" | link 11, link 14; new: a Direct3D 9 game on DXVK 2.7 or later sees an AMD card on the Fold 7, while on GameNative's default 2.4.1-gplasync (D14.22) it sees Qualcomm's 0x5143, as DXGI does (D14.15) |
| VBD7 | DXVK's `DxvkGpuVendor` has only Amd (0x1002), Nvidia (0x10de) and Intel (0x8086); Qualcomm's proprietary driver and Turnip are recognised only by driver ID (`matchesDriver(VK_DRIVER_ID_QUALCOMM_PROPRIETARY)`, `VK_DRIVER_ID_MESA_TURNIP`). | [doc] | src | [expert/dxvk/09](../../expert/dxvk/09-vulkan-requirements-and-drivers.md), "Qualcomm and Turnip, in one list" | link 11, link 14; agrees with D14.4 |
| VBD8 | DXVK's `decodeDriverVersion()` treats only Nvidia's and Intel's Windows drivers specially and decodes all others with `VK_API_VERSION_MAJOR/MINOR/PATCH`; the major keeps 7 bits, so the phone's `0x80320027` prints as 0.800.39 in DXVK's 'Found device: … (<driver> <version>)' and 'Driver   :' lines; DXVK 2.4.1 decodes the same way (`DxvkAdapter::decodeDriverVersion`). No version cut-off at the pin names Qualcomm's driver. | [inferred] | src | [expert/dxvk/09](../../expert/dxvk/09-vulkan-requirements-and-drivers.md), "Qualcomm and Turnip, in one list" | link 11, link 14; adds to D5.1 and D14.32: how a DXVK log from the phone shows 512.800.39 |
| VBD9 | DXVK checks required features on the enabled set, after its own policy, so a policy line must never switch off a required feature; and it identifies drivers by driver ID, using vendor IDs only for front-end masking and a few Direct3D 9 caps. | [doc] | src | [expert/dxvk/09](../../expert/dxvk/09-vulkan-requirements-and-drivers.md), "Invariants" | link 11, link 14; adds to D14.1 |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|
| VBL1 | In a DXVK log from the phone, 'Qualcomm … 0.800.39' is the stock driver 512.800.39, not a broken or different driver; reading tools (B14.1) must decode it as such. | VBD8, D5.1, D14.32, B14.1 | link 11, link 14; adds to B14.1 and O14.2 |
| VBL2 | If DXVK fails to create a device on Qualcomm's driver, retrying inside DXVK will not help (safe mode changes only Nvidia extensions); the remedy is the other driver, Turnip, the chain's default for DXVK. | VBD3, C14.3 | link 11, link 14; supports C14.3 |

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|
| VBO1 | Which driver ID and version DXVK sees through GameNative's Graphics Driver Wrapper on each driver choice (the Wrapper presents Vulkan 1.3.284, D14.15) | One run with `DXVK_LOG_LEVEL=info` (S14.1) per driver, reading the 'Found device:' and 'Driver   :' lines | the phone, GameNative, a Direct3D 11 program (B14.6) | Whether DXVK's Qualcomm policy lines (multi-draw off, constant arrays lowered, no calibration trust) apply when the stock driver is picked |

## Corrections found

None.
