# expert/dxvk, link 11: how DXVK negotiates with a driver, and what it does differently on Qualcomm's own driver

> **Slice:** `expert-dxvk-link11` · **Prefix:** `VB` · **Sections:** 4 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 0 of 0 data lines (as staged: 9 of 9)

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

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|
| VBO1 | Which driver ID and version DXVK sees through GameNative's Graphics Driver Wrapper on each driver choice (the Wrapper presents Vulkan 1.3.284, D14.15) | One run with `DXVK_LOG_LEVEL=info` (S14.1) per driver, reading the 'Found device:' and 'Driver   :' lines | the phone, GameNative, a Direct3D 11 program (B14.6) | Whether DXVK's Qualcomm policy lines (multi-draw off, constant arrays lowered, no calibration trust) apply when the stock driver is picked |

## Corrections found

None.
