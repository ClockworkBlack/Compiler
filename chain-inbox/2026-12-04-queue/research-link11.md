# research, link 11: STATE.md's GPU and driver summary, checked against the log and Mesa

> **Slice:** `research-link11` · **Prefix:** `WZ` · **Sections:** 1 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 4 of 4 data lines

Every claim in this summary is already a chain line, and those that could be checked here hold. The phone's 1 Dec log shows Qualcomm's driver without sparse aliasing (WZD1). Mesa dates the KGSL wait repair to 21 Nov by when it landed (WZD4). And Turnip treats both Adreno 830 revisions as one device with one feature set (WZD2). One thing is new: Turnip reports the kernel's chip id as its Vulkan device id (WZD3). So a Turnip without a layer in front of it would show the A830's revision, and the probe's 0x0001 is what revision 2's id would leave if a layer kept only its low 16 bits [inferred].

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| The GPU and its drivers (report research/adreno-830/, 3 Dec; nothing new measured on the phone) | [research/STATE](../../research/STATE.md), "The GPU and its drivers (report research/adreno-830/, 3 Dec; nothing new measured on the phone)" | WZD1–WZD4 | D16.13, D17.1, S12.1 (Wrapper with V30 for the 830–839); D11.18, L11.9, L11.22, O11.6 (no sparse aliasing, 11_1 on the system driver); D12.9, D12.21, D12.22 (128-wide waves); D12.59, D17.40, D17.44 (concurrent binning, `nocb`); L12.4, L15.14, D12.69, S12.5 (V38); C15.3 (feature level 12_0); D11.29–D11.31, L11.12 (One UI 9's extensions); L11.26, D11.48, D11.49, D10.49, O10.9 (Samsung's kernel source); D11.47 (the probe's id) |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| WZD1 | The phone's 1 Dec Banana Native log, line 141, on Qualcomm's driver 512.800.39 reads `sparse: binding 1, residency buffer 1 image2D 1 image3D 0 aliased 0`: sparse binding and buffer and 2D residency, but no 3D residency and no sparse aliasing. | [F7] | repo | [research/STATE](../../research/STATE.md), "The GPU and its drivers (report research/adreno-830/, 3 Dec; nothing new measured on the phone)" | link 11 and link 15; adds the `aliased 0` field to D11.18; the basis of the 11_1 estimate (L11.22) |
| WZD2 | Mesa's device table at the pin `d6cc2dc2e495` gives the Adreno 830 a single entry with one feature set. The ids `0xffff44050000` and `0xffff44050001` match either revision whatever its fuse id (`dev_id_compare()`, `freedreno_dev_info.c`). KGSL's `0x44050001` is also listed, named "Adreno (TM) 830", and `0x44050100` is the 831. | [doc] | src | [research/STATE](../../research/STATE.md), "The GPU and its drivers (report research/adreno-830/, 3 Dec; nothing new measured on the phone)" | link 11 and link 12; agrees with L11.26 (revision 2 has revision 1's features): Turnip makes no difference between them |
| WZD3 | On KGSL, Turnip takes the chip id straight from the kernel's device information (`device->dev_id.chip_id = info.chip_id`, `tu_knl_kgsl.cc`). Turnip then reports it as Vulkan's `deviceID` (`tu_device.cc`, WXD10). | [doc] | src | [research/STATE](../../research/STATE.md), "The GPU and its drivers (report research/adreno-830/, 3 Dec; nothing new measured on the phone)" | link 11 and link 12; a second way to read the revision that test 1 (O11.1) reads with Qualcomm's driver |
| WZD4 | Mesa's KGSL wait-any rework landed on main on 8 Oct 2026, seven `tu/kgsl` commits including `e984ef294e`, "Prevent indefinite wait times for 0 timeout waits". Its repair `baa85bd078`, "Fix single-queue timestamp waits in wait_any", was written on 15 Nov and landed on 21 Nov 2026. | [doc] | src | [research/STATE](../../research/STATE.md), "The GPU and its drivers (report research/adreno-830/, 3 Dec; nothing new measured on the phone)" | link 11 and link 12; confirms D12.69 by landing date: V38's base (19 Oct) has the rework and lacks the repair |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|
| WZL1 | Revision 1 of the A830 would read 0x44050000 and revision 2 0x44050001, and Turnip passes the kernel's id on as its device id. The probe printed 0x0001, and DXGI passes the id on unchanged (WXD10). So if the layer below DXGI only cut the id to its low 16 bits, the probe already points at revision 2, as the clock table does (L11.26). Until that layer is read this is a hint, not a reading, and test 1 stays the check. | WZD2, WZD3, WXD10, D11.47, L11.26 | link 11; a candidate answer to D11.47's open id [inferred] |

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|
| WZO1 | Whether GameNative's wrapper or the V30 build only cuts the device id to 16 bits, or replaces it. | Read the wrapper's source and V30's patches for `deviceID`; or, during test 1, also run a Vulkan device list with Turnip loaded without the wrapper and compare. | a desk read, or the phone with no game running | Whether the probe's 0x0001 tells the revision (WZL1) |

## Corrections found

None. Every claim checked here held: sparse aliasing, the 21 Nov landing date and the revision's features.
