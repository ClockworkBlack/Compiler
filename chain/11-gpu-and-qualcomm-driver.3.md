# Link 11, page 3: The GPU and Qualcomm's own driver, continued

Page 3 of [link 11](11-gpu-and-qualcomm-driver.md), whose first page holds the question, what the link rests on and the earlier lines. Lines here continue link 11's numbering (`python3 kit/f7.py chain next 11` gives the next free IDs) and are never moved to another page.

## Data

| ID | Fact | Label | Source |
|---|---|---|---|
| D11.110 | Vulkan-Docs' change log: spec updates 1.4.362 (4 Sep 2026) to 1.4.369 (20 Nov 2026) add nine extensions, among them VK_KHR_maintenance12, VK_INTEL_device_info and VK_ARM_cooperative_matrix_layouts; no entry names QCOM, Qualcomm or Adreno, and Samsung appears once, a header change for VK_SEC_ubm_surface in 1.4.367. Partly replaces D11.26: the newest specification is 1.4.370 of 4 Dec 2026. | [doc] | [adreno-830/notes/horizon](../research/adreno-830/notes/horizon.md), "Claims"; [horizon verification](../research/adreno-830/notes/verification/horizon.verify.md), row horizon-53 |
| D11.111 | Vulkan-Docs has a 1.4.370 spec update, dated 4 Dec 2026 (its change log on main and its tag v1.4.370), so the newest Vulkan specification is 1.4.370, not 1.4.369, as the source pool read it on 6 Dec 2026 | [doc] | [adreno-830/notes/horizon](../research/adreno-830/notes/horizon.md), "Claims"; [pool: KhronosGroup/Vulkan-Docs](../research/pool/projects/khronosgroup-vulkan-docs.md), "Tags" |
| D11.112 | Banana Native's memory-map line on the owner's Fold 7 (system driver 512.800.39) ends 'the driver's CPU maps kept after vkUnmapMemory 0 of 0' from the 1 Dec 2026 log (line 301) on, and on every such line of the stored logs of 1–5 Dec; what the two counts measure is not documented in the repository | [F7] | [adreno-830/notes/stock-driver](../research/adreno-830/notes/stock-driver.md), "Other tables", under Memory; [1 Dec log](../research/12-fold7-heat-fix/logs/2026-12-01-233021-fold7-oot-banana-f7.log), line 301 |
| D11.113 | In a Galaxy S25+ kernel source's KGSL (`kgsl_pwrscale.c`, lines 485-498), a bus hint only moves the GPU's memory vote inside the active step's range ('trim calculated change to fit range'), and when the GPU 'is thermally throttled to its lowest power level' KGSL drops its AB (average-bandwidth) vote 'as a last resort to lower CX voltage and to prevent thermal reset'. Refines D11.6: at the lowest step under heat the AB vote is dropped. | [doc] (Galaxy S25+ kernel source) | [adreno-830/notes/performance-power-observability](../research/adreno-830/notes/performance-power-observability.md), "Claims"; [performance-power-observability.verify](../research/adreno-830/notes/verification/performance-power-observability.verify.md), row perf-power-obs-25 |
| D11.114 | In the Galaxy S25+ kernel source (SM8750, Adreno 830v2; `adreno_gen8_gmu.c`), with battery current limiting (BCL) enabled the GPU's GMU throttles the GPU clock in three steps, "(25% throttle)", "(58% throttle)" and "(75% throttle)"; BCL is switched on after the first boot where the GPU lists the feature, as the Adreno 830v2 entry does. The current levels that trigger each step are not in that source. | [doc] (Galaxy S25+ kernel source) | [adreno-830/notes/performance-power-observability](../research/adreno-830/notes/performance-power-observability.md), "Claims"; [the power check](../research/adreno-830/notes/verification/performance-power-observability.verify.md), "Verdicts", perf-power-obs-28 |
| D11.115 | Android 16's CDD, section 7.1.4.6: a handheld that declares `graphics.gpu.profiler.support` must also "report as output a protobuf trace that complies with the schema for GPU counters and GPU renderstages" ([7.1.4.6/H-1-1] to H-1-3), beside the `power/gpu_frequency` tracepoint (H-1-4); the text names no debuggable-app condition. Whether the Fold 7 declares it is unread. Refines D11.68: the same CDD block also requires GPU counters and render stages (H-1-1 to H-1-3). | [doc] | [research/13-measurement-gaps/notes/verification/gap-gpu-clock-readers.verify](../research/13-measurement-gaps/notes/verification/gap-gpu-clock-readers.verify.md), section 3 |

## Logic

| ID | From | Therefore |
|---|---|---|
| L11.41 | D12.350, D12.352, D11.26 | No Adreno 830 driver meets Roadmap 2026: the stock driver is 1.3, and Turnip at main still lacks four required extensions (pipeline binary, cooperative matrix, untyped pointers, indirect memory copy), so 'Roadmap 2026 device' claims will not apply to the Fold 7 in 2026, whatever the driver. Adds to L11.9. Refines D11.26. |
| L11.42 | D11.67, D10.169, D10.170, O11.3 | On a retail Fold 7 `power/gpu_frequency` is very probably enabled for adb and Perfetto (Android 16's permissions) and sent by KGSL (the S25+ source); the 20-second probe of O11.21 decides it, and a trace must not add `kgsl/kgsl_gpu_frequency` [inferred]. Refines L11.32. |
| L11.43 | D5.254, D5.253 | **Partly replaced by L11.27, L11.31: the host's frame was 84 ms and the encoder thread alone ran 61 ms a frame, so the lever is the host's work, fewer render passes first.** Was: "At status 0 with every clock at its top the porch still ran about 12 fps: GPU 48.5 ms and host CPU about 43 ms a frame, against 50 ms for 20 fps. So 20 fps outdoors needs less work per frame (draw distance, fog), not only a cool phone; the cooler alone does not reach it" |
| L11.44 | D11.107, D11.12, D10.57, D11.89 | Only `gpuclk` is refused to the shell; the clock, cap, busy share, temperature and time per step all read. So the kit can take the GPU clock over adb (`clock_mhz`) and a run's clock profile from two `gpu_clock_stats` reads (5 Dec: `clock_mhz` in `f7 doctor`, `heat check` and `bench`, `gpu_clock_stats` in `heat check` and `heat wait`: D11.89). Partly replaces L10.16: only `gpuclk` is refused (the two levels read on 3 Dec: D10.57; `max_gpuclk` on 5 Dec), so GPU clocks no longer come only from Banana Native's lines. Partly replaces L7.22 and L7.24: adb reads the GPU's clock and cap, and `f7 bench` logs both in any app's run, GameNative's too (read on this phone only idle so far). Refines L10.37. Refines D11.89. Refines D11.11. |
| L11.45 | D11.106, D12.49 | On this phone both updatable driver packages are shells too small to hold a driver: there is nothing to load from them without a firmware or store update. Partly replaces L10.19: Qualcomm's pre-release package on this phone, read on 5 Dec, is a shell with no libraries too. Partly replaces L11.16: what Qualcomm's pre-release package holds was read on 5 Dec: no libraries. Partly replaces L12.18: Qualcomm's package on this phone, read on 5 Dec, holds no .so files. |
| L11.46 | D11.9, D11.12, D11.67, D11.102, D11.107 | Under full GPU load the governor asks for the top step and KGSL clamps it to the strictest cap (D11.9), as the 1 Dec log shows: the clock equalled the cap on all 26 lines at status 4 (D11.12). So in a saturated stretch of a `power/gpu_frequency` trace the highest clock is the cap; in menus and capped light scenes the clock sits below the cap, and such a trace shows no cap at all, as the cap's own event is probably closed on a retail phone (D11.102), so the cap needs the adb read of `max_clock_mhz` beside it (D11.107) [inferred] |
| L11.47 | D10.222, D11.67, D10.170 | Perfetto's GPU-frequency track comes from `power/gpu_frequency`, which KGSL emits only at a power-level change and at power-off (D11.67, D10.170), and Perfetto records no starting CPU frequency (D10.222), most likely no starting GPU one either: so a GPU-clock track can begin with a gap, a flat stretch is a held clock, not lost data, and time-at-clock sums must start from the first event [inferred] |
| L11.48 | D11.113, D11.4, D11.6, D11.10, L5.67 | On the 22 five-second lines of 1 Dec at status 4 where the GPU cap sat at 160 MHz, the lowest step (D11.4), KGSL most likely had also dropped the GPU's average-bandwidth vote (D11.113), so the GPU ran at its lowest clock with its lowest memory request (547 MHz, D11.6) and no AB vote; on the four lines at 222 MHz it kept the vote. This adds to why frame time there need not scale with clock alone (L5.67) [inferred]. Refines L5.67: at the 160 MHz step KGSL also drops the AB vote. |
| L11.49 | D11.114, D11.87, L5.61, D11.10, L11.5 | Two GPU throttles act inside the GMU, below the caps the kit and Banana Native read: its battery-current limiter (25, 58 or 75 % throttle, D11.114) and its own thermal profile (D11.87). Neither sets a KGSL power level, so `gpuclk`, `max_gpuclk` or `clock_mhz` would most likely not show them, as L5.61 says of the thermal profile; a session whose frame time is worse than its logged clock explains is a candidate for one [inferred: how they show in sysfs is not in the sources]. Refines L5.61: the GMU's battery-current throttle is a second such path. |

## Conclusions

| ID | From | Conclusion | Status |
|---|---|---|---|
| C11.15 | L11.44 | The GPU clock, cap, busy share, temperature and time per step are read over adb without root; only `gpuclk` is refused. Partly replaces C11.5: its first sentence. Partly replaces C10.7: that the GPU clock comes only from Banana Native's lines. Partly replaces C5.7: its Status's 'adb read no GPU clock here'. Refines L10.37. | Holds: read once, phone idle; not yet during a game (O11.2) |
| C11.16 | L11.45 | No driver can come from the phone's updatable driver packages on this firmware; STATE's open item 10 is closed. Refines C11.8. | Holds |

## Settings: what can be changed without building anything

| ID | Setting | Where | Effect | State | From |
|---|---|---|---|---|---|

## Builds: what could be made, and what would prove it

| ID | Build | Rests on | Proof | Status |
|---|---|---|---|---|

## Open items: the data still missing

| ID | The missing data | How to get it | Needs | We expect | It decides |
|---|---|---|---|---|---|
| O11.25 | The Fold 7's own Vulkan extension list (whether its 512.800.39 build matches FauxVkDB's lists). Refines O11.1. | Dolphin's log with `HOST_GPU` info, or `vulkaninfo` from an app | phone | The same list as the March and June 2026 builds (D11.25): range extension yes, clamp control no | D19.148, L19.36 |
| O11.26 | Whether any Samsung driver for the Adreno 830 (the owner's 512.800.39 or One UI 9's .64) lists `VK_SEC_throttle_hint` | The extension list of the owner's driver (`adb shell cmd gpu vkjson`) and FauxVkDB's .64 lists | One read on the phone, no session | Absent: no driver in the lists read so far is shown to have it [inferred] | Whether a native runner has a Samsung per-submit heat hint to try (D11.98) |
| O11.27 | Whether the Fold 7 declares GPU-profiling support. Refines O11.21. | `adb shell getprop graphics.gpu.profiler.support` | The phone | Declared, as a Galaxy handheld on Android 16 should [inferred] | Whether the CDD obliges Samsung to keep `power/gpu_frequency` (D11.68, L11.42) |
| O11.28 | The driver's Vulkan version over adb. Refines O11.1. | `cmd gpu vkjson` past its first 400 bytes, identifiers left out | adb | 1.3.284 and 512.800.39, as the 1 Dec log | D11.109, a record before any update |

## Where the detail is

| ID | Topic | Read | What is there |
|---|---|---|---|
