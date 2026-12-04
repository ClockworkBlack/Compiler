# research/13-measurement-gaps, link 11: reading the GPU clock and its cap without root

> **Slice:** `research-13-measurement-gaps-link11` · **Prefix:** `XJ` · **Sections:** 2 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 5 of 10 data lines

Read in the same-chip Galaxy S25+ kernel source (KGSL's `kgsl_pwrctrl.c` and `kgsl_trace.h`, from the GoRhanHee/android_kernel_samsung_sm8750_pa2q mirror's main branch, fetched 4 Dec outside the four pinned trees), the study's claims hold: KGSL sends `power/gpu_frequency` in kHz at every level change and 0 on sleep, `max_gpuclk` and `thermal_pwrlevel` both give the slower of the thermal and PM-QoS levels, and Samsung's own utilisation and limit events are compiled out of shipping builds. Since the phone's adb shell can read `thermal_pwrlevel` (RD4, 3 Dec) but not `gpuclk`, the cap is readable without root as a level index; the section's "adb has never been tried" is contradicted by the phone (correction below).

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| 4. Reading the GPU clock | [research/13-measurement-gaps/README](../../research/13-measurement-gaps/README.md), section 4 | XJD1, XJD2, XJD5, XJD10 | D10.32, D10.33, D10.34, D11.10, D11.11, D11.12, C11.5, O11.2, O11.3, B11.1 |
| Other ways to read the GPU clock | [research/13-measurement-gaps/claims-ledger](../../research/13-measurement-gaps/claims-ledger.md), "Other ways to read the GPU clock" | XJD1, XJD2, XJD3, XJD4, XJD6, XJD7, XJD8, XJD9 | D10.32, D10.33, D11.10, D11.12 |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| XJD1 | Galaxy S25+ kernel source (same SM8750 chip; GoRhanHee mirror, main, `vendor/qcom/opensource/graphics-kernel/kgsl_pwrctrl.c`): at every power-level change KGSL calls `KGSL_TRACE_GPU_FREQ(pwrlevel->gpu_freq/1000, 0)` (line 268), the new clock in kHz on GPU id 0, and `KGSL_TRACE_GPU_FREQ(0, 0)` when the GPU goes to sleep (lines 2501, 2511); the macro (`kgsl_trace.h`, lines 26–30) emits both the generic `trace_gpu_frequency` and KGSL's own `trace_kgsl_gpu_frequency`. | [doc] | src | [research/13-measurement-gaps/claims-ledger](../../research/13-measurement-gaps/claims-ledger.md), "Other ways to read the GPU clock" | link 11; adds the source to D10.32; the Fold 7's own kernel is unread |
| XJD2 | Same source: `max_gpuclk_show` (lines 532–542) prints, in Hz, the frequency of `max(thermal_pwrlevel, pmqos_max_pwrlevel)`, the slower of the thermal and PM-QoS levels; `thermal_pwrlevel_show` (lines 374–384) prints that same `max(...)` as a level index (a higher index is slower). | [doc] | src | [research/13-measurement-gaps/claims-ledger](../../research/13-measurement-gaps/claims-ledger.md), "Other ways to read the GPU clock" | link 11; refines D11.10 (max_gpuclk shows both caps): `thermal_pwrlevel` does too, despite its name |
| XJD3 | Same source: the `power/clock_set_rate` events "Gpu Utilization", "Gpu Min Limit" and "Gpu Max Limit" (lines 1313–1315) are compiled only under `#if !defined(CONFIG_SAMSUNG_PRODUCT_SHIP)` (line 1290); a retail phone is expected to be a shipping build, so they are probably absent on the Fold 7 [inferred]. | [doc] | src | [research/13-measurement-gaps/claims-ledger](../../research/13-measurement-gaps/claims-ledger.md), "Other ways to read the GPU clock" | link 11; a user-reachable cap event that the phone most likely lacks |
| XJD4 | Same source: `trace_kgsl_thermal_constraint` ("Thermal max freq=…") fires when a PM-QoS limit changes the level (line 1953) and when the kernel cooling device changes state (line 1997); it is in the `kgsl` trace group, which neither Android's nor Qualcomm's reference SELinux policy opens on user builds. | [doc] | src | [research/13-measurement-gaps/claims-ledger](../../research/13-measurement-gaps/claims-ledger.md), "Other ways to read the GPU clock" | link 11; with D10.33: the cap event exists but is expected to be closed on a retail Fold 7 |
| XJD5 | Same source, KGSL's sysfs attributes (lines 1196–1222): read-only `temp`, `gpubusy`, `gpu_available_frequencies`, `gpu_clock_stats`, `thermal_time`, `num_pwrlevels`, `gpu_busy_percentage`, `clock_mhz`, `freq_table_mhz`; read-write `gpuclk`, `max_gpuclk`, `max_pwrlevel`, `min_pwrlevel`, `thermal_pwrlevel`, `default_pwrlevel`, `min_clock_mhz`, `max_clock_mhz`, `idle_timer`, `force_*`. Write access is the kernel's mode; SELinux decides who may open each. | [doc] | src | [research/13-measurement-gaps/README](../../research/13-measurement-gaps/README.md), section 4 | link 11; the names for B11.1's and doctor's reads |
| XJD6 | Android 16 (AOSP `android16-release`): `atrace.rc` sets mode 0666 at every boot, on every build type, on the enable switches of `power/gpu_frequency`, `power/gpu_work_period`, `power/cpu_frequency`, `power/cpu_frequency_limits` and `power/clock_set_rate`; `genfs_contexts` labels those and `thermal/thermal_temperature`, `thermal/cdev_update` `debugfs_tracing`, which adb's `shell` and Perfetto's `traced_probes` may read and write on user builds; `debugfs_tracing_debug` is writable only on userdebug and eng builds. | [doc] | report | [research/13-measurement-gaps/claims-ledger](../../research/13-measurement-gaps/claims-ledger.md), "Other ways to read the GPU clock" | link 10 (and 11); why D10.32's trace should work without root, unless Samsung relabels |
| XJD7 | The Android 16 CDD (7.1.4.6, H-0-1 and H-1-4) obliges a handheld to state GPU-profiling support in `graphics.gpu.profiler.support`, and only if it declares support to report a `power/gpu_frequency` tracepoint. | [doc] | report | [research/13-measurement-gaps/claims-ledger](../../research/13-measurement-gaps/claims-ledger.md), "Other ways to read the GPU clock" | link 10; one `getprop` on the phone says whether Samsung promises the event |
| XJD8 | Perfetto turns `power/gpu_frequency` into one counter per GPU, SQL name `gpufreq` in kHz, shown in the GPU group as "… Frequency" and drawn in Hz; its standard library module `android.gpu.frequency` gives the table `android_gpu_frequency(ts, dur, gpu_id, gpu_freq, prev_gpu_freq, next_gpu_freq)`. KGSL's duplicate `kgsl/kgsl_gpu_frequency` is fed into the same counter in a different unit, so it must not be added to a trace config. | [doc] | report | [research/13-measurement-gaps/claims-ledger](../../research/13-measurement-gaps/claims-ledger.md), "Other ways to read the GPU clock" | link 10; for B10.4's `f7 trace` config |
| XJD9 | In the S25+ kernel source, writing `/sys/kernel/gpu/gpu_max_clock` (or `max_clock_mhz`) sets a PM-QoS maximum-frequency request; reading it gives in MHz the same slower-of-two level as `max_gpuclk`; the node is mode 0644. | [doc] | report | [research/13-measurement-gaps/claims-ledger](../../research/13-measurement-gaps/claims-ledger.md), "Other ways to read the GPU clock" | link 11; adds to D11.10 (Samsung's gpu_max_clock) |
| XJD10 | Android GPU Inspector's supported-device list stops at the Galaxy S21, and Qualcomm's current Snapdragon Profiler pages cover only its Linux boards. | [lead] | report | [research/13-measurement-gaps/README](../../research/13-measurement-gaps/README.md), section 4 | link 10; beside D10.34: neither is a route on the Fold 7 |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|
| XJL1 | adb can read `thermal_pwrlevel` on the owner's phone (RD4: 0 on 3 Dec) and the S25+ source makes it the index of the slower of the thermal and PM-QoS caps, so with the bin-5 table of 15 steps (D11.3, D11.6) the cap in MHz can be logged for any app without root, GameNative and Dolphin included [inferred]; only the clock now still needs Perfetto. | XJD2, XJD5, D11.12, D11.3, B11.1 | link 11 |
| XJL2 | On a retail Fold 7, `power/gpu_frequency` is very probably enabled for adb and Perfetto (Android 16's permissions) and sent by KGSL (S25+ source); the 20-second probe of open item O11.3 decides it, and a trace must not add `kgsl/kgsl_gpu_frequency`. | XJD1, XJD6, XJD8, O11.3 | link 11 |

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|
| XJO1 | Whether the Fold 7 declares GPU-profiling support | `adb shell getprop graphics.gpu.profiler.support` | The phone | Whether the CDD obliges Samsung to keep `power/gpu_frequency` (XJD7) |

## Corrections found

- `research/13-measurement-gaps/README.md`, section 4, the driver's-files row: says "adb is a separate user and has never been tried". The phone's `f7 doctor` tried it on 2 Dec (chain D11.12: `gpuclk` unreadable) and on 3 Dec (RD4, `chain-inbox/2026-12-04-fold7-runs/data.md`: `gpuclk` Permission denied; `max_pwrlevel` 0 and `thermal_pwrlevel` 0 readable). Staged in slice `research-13-measurement-gaps-link7` as XHD1; XJL1 uses the readable cap.
