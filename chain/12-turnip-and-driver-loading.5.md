# Link 12, page 5: Turnip, and how an app loads a driver of its own, continued

Page 5 of [link 12](12-turnip-and-driver-loading.md), whose first page holds the question, what the link rests on and the earlier lines. Lines here continue link 12's numbering (`python3 kit/f7.py chain next 12` gives the next free IDs) and are never moved to another page.

## Data

| ID | Fact | Label | Source |
|---|---|---|---|
| D12.371 | Mesa's Adreno 830 entry at d6cc2dc (`freedreno_devices.py`) applies the templates `[a7xx_base, a7xx_gen3, a8xx_base, a8xx_gen1, a8xx_vpc_cache_lg]` in order, a later one overriding an earlier, and sets tiles of at most 16416 × 16384, 32 VSC pipes, 4096 fibers per SP and `reg_size_vec4` 96; a KGSL chip id with no exact entry, such as a revision-1 A830's 0x44050000 (D11.46), would still match the fuse-wildcard entry 0xffff44050000 and so get the same entry [inferred]. Refines D12.168: the entry's template list and other sizes, and how a revision-1 chip would match. Refined by D12.373, D12.374. | [doc]; [inferred] (revision 1) | [expert/mesa/10](../expert/mesa/10-adreno-hardware-generations.md), sections 3, 4 and 6 |
| D12.372 | Upstream Turnip (Mesa main `d6cc2dc`, 3 Dec 2026) reports `timestampPeriod` as 1e9 / 19,200,000, about 52.08 ns a tick (`ALWAYS_ON_FREQUENCY`, `tu_device.cc` lines 1197 and 1313), beside `apiVersion` 1.4 on A7xx and later, vendor 0x5143 and the chip id as `deviceID`. Refines D12.142: Turnip's timestamp period. | [doc] | [expert/mesa/05](../expert/mesa/05-turnip-architecture.md), section 7 |
| D12.373 | In Mesa (main `d6cc2dc`) a chip id is core << 24 \| major << 16 \| minor << 8 \| patch, with a fuse id in bits 47..32 on drm/msm; on KGSL Turnip reads it from `KGSL_PROP_DEVICE_INFO` as 32 bits with no fuse id (`tu_knl_kgsl.cc` lines 2144 and 2178), so the Fold 7's A830 is matched as 0x44050001. Refines D12.371: the chip id's layout and the order in which ids are matched. | [doc] | [expert/mesa/10](../expert/mesa/10-adreno-hardware-generations.md), section 3 |
| D12.374 | Mesa's `dev_id_compare()` (main `d6cc2dc`) accepts an exact chip id, then a patch wildcard (0xff), then the same two with the device's fuse bits forced to 0xffff; `85dea57e567`, which sorts exact entries first, was authored 15 Sep and landed 25 Nov 2026 | [doc] | [expert/mesa/10](../expert/mesa/10-adreno-hardware-generations.md), section 3 |
| D12.375 | Mesa main (`d6cc2dc`) puts the Adreno 830 in template `a8xx_gen1` with the A810, A812 and A825 (`reg_size_vec4` 96, `QCTDD10982019` on), and the A829, A840 and X2-85, X2-45 and X2-90 in `a8xx_gen2` (`reg_size_vec4` 128, `has_fs_tex_prefetch` False, `QCTDD10982019` off); all are chip A8XX, so code tested on an A840 or X2 part does not cover the A830's own properties. Refines D12.279: which parts each A8xx template covers. | [doc]; [inferred] (the testing point) | [expert/mesa/10](../expert/mesa/10-adreno-hardware-generations.md), section 5 |
| D12.376 | Mesa main at the pin `d6cc2dc`: the KGSL rework that landed on 8 Oct 2026 is 13 `tu/kgsl` commits, `e984ef294e` ('Prevent indefinite wait times for 0 timeout waits') among them; its repair `baa85bd078`, 'tu/kgsl: Fix single-queue timestamp waits in wait_any' (MR 46332), was written on 15 Nov and landed on 21 Nov 2026, for a fence test that failed after `9dea49d1334`, one of the 8 Oct commits. Refines D12.368: the repair's title and writing date, and the 8 Oct rework's size. | [doc] (Mesa) | [research/STATE](../research/STATE.md), "The GPU and its drivers"; Mesa commits `e984ef294e` and `baa85bd078`, checked at the pin `d6cc2dc` |
| D12.377 | Upstream Turnip at Mesa d6cc2dc (not the phone's V30 fork, whose values are unread): `maxPushConstantsSize` 256 (`MAX_PUSH_CONSTANTS_SIZE`, `tu_common.h`), exactly DXVK's 256-byte push-data minimum; `shaderFloat64` false, so DXVK reports no Direct3D 11 doubles; no `VK_KHR_maintenance11`; `maxMultiDrawCount` 2048 (`tu_device.cc`). Refines D12.109: the push-constant, fp64 and multi-draw limits, and no maintenance11. Refines D14.111: upstream Turnip reports 2048, above the 256 DXVK needs; V30 still unread. | [doc] | [expert/dxvk/09](../expert/dxvk/09-vulkan-requirements-and-drivers.md), section 10 |

## Logic

| ID | From | Therefore |
|---|---|---|
| L12.68 | D13.146, D12.199, D14.60, L12.53, O12.2 | A GTA V Turnip A/B (V30 against a newer Turnip) also changes FEX's host-memory caching, V30's depth compression and the adapter name the game keys its settings on. Pin the name with `DXVK_CONFIG` `dxgi.customDeviceDesc=…`, and open Settings › Graphics after each driver change. Refines L16.6. |
| L12.69 | D12.330, D17.41, O12.2 | A Turnip has the A8XX LRZ fixes only if built from Mesa main after 4 Nov 2026, as no 26.3.x release has them: O12.2's LRZ-on arm (B2) should name its build's Mesa commit, and a depth glitch there points first at a missing fix. Refines L12.10. Refines D12.112. Refines O12.2. |
| L12.70 | D12.331, D12.332, D12.42, S12.9, O12.6, O12.7 | For Turnip switches in Banana Native (the Turnip arm of O12.7, never run A), a driver with a built-in `TU_DEBUG` default is not on offer: the released Swap2-Turnip lists no 0003, and no other build is known to carry one. The one route is `adb shell setprop debug.mesa.tu.debug …` before the app starts, untested on this phone (O12.6). Refines L12.47. Refines L12.35. |
| L12.71 | D12.338, D12.337, D12.46 | A suspected Turnip shader miscompile in a game on the phone cannot be cornered with `NIR_DEBUG` in GameNative's release driver; it needs the shader captured and replayed off the phone on a debug build of the same Mesa commit [inferred]. Refines L12.43. |
| L12.72 | D12.358, D12.54, D15.25 | Until !46729 lands, a game that tessellates runs every such render pass in direct (sysmem) mode on any upstream-based Turnip, which costs memory bandwidth on a tiled GPU; until !46400, !45146 or !46204 land, VKD3D-Proton on Turnip runs without pipeline binaries, descriptor heaps or device-generated commands. Neither can change before a Mesa build after 3 Dec [inferred]. Refines L12.50. |
| L12.73 | D14.50, D14.57, D12.136, C14.4, L12.32 | In C14.4's version ladder the step from 2.4.1-gplasync to gplasync 2.7.1-1 is the first to require `maintenance5`, and 3.1.1 the first to require `maintenance6` and load-store-op-none (both required from 3.0: D14.50, D14.57); so a DXVK log line 'Skipping: Device does not support required feature … (extension: …)' at either step points at the Turnip build (D12.136), not at the DXVK version [inferred]. Refines L12.32: which ladder step first meets each hidden extension. |

## Conclusions

| ID | From | Conclusion | Status |
|---|---|---|---|
| C12.13 | L12.68 | In every GTA V driver A/B, pin DXVK's device name and check the game's graphics settings after the swap | holds (5 Dec) |

## Settings: what can be changed without building anything

| ID | Setting | Where | Effect | State | From |
|---|---|---|---|---|---|

## Builds: what could be made, and what would prove it

| ID | Build | Rests on | Proof | Status |
|---|---|---|---|---|

## Open items: the data still missing

| ID | The missing data | How to get it | Needs | We expect | It decides |
|---|---|---|---|---|---|
| O12.33 | Each candidate Turnip's `platform-sdk-version`. Refines O12.13. | Each package's build recipe, or its extension list | desk; phone | 35 or more for V30 and V38 | D12.136, O12.1 |
| O12.34 | Whether GameNative's wrapper or the V30 build only cuts the device id to 16 bits, or replaces it. Refines O12.14. | Read the wrapper's source and V30's patches for `deviceID`; or a Vulkan device list with Turnip loaded without the wrapper, during test 1 | a desk read, or the phone with no game running | A cut to 16 bits is the simplest reading of 0x0001, but nothing read supports it yet [inferred] | Which layer set the probe's 0x0001 (L11.40); the revision itself is read (L11.26) |

## Where the detail is

| ID | Topic | Read | What is there |
|---|---|---|---|
