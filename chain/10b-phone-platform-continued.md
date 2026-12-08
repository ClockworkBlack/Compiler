# Link 10, continued: the phone as a platform: locked for good, read without root

The rest of [link 10](10-phone-platform.md), whose own file reached its budget on 8 December 2026. Its lines belong to link 10 and number on from that file's (`python3 kit/f7.py chain next 10`); the two files are one link, read in order. `f7 chain link 10` shows both.

## Data

| ID | Fact | Label | Source |
|---|---|---|---|
| D10.57 | `f7 doctor`, 3 Dec: kernel `6.6.57-android15-8` with 4 KB pages (page size 4096); the GPU's `gpuclk` refused (Permission denied), its `max_pwrlevel` (0) and `thermal_pwrlevel` (0) readable over adb; GameNative's game modes `standard, custom`; Samsung's `libperfsdk.performance.samsung.so` present | [F7] (the owner's phone) | [4 Dec runs](../research/12-fold7-heat-fix/runs-2026-12-04/data.md), "heat table and platform" |
| D10.58 | `/proc/meminfo`, 3 Dec: MemTotal 15,465,172 kB, MemAvailable 9,021,800 kB, SwapTotal 20,971,516 kB (about 20 GiB) with 4.1 GiB in use, one `zram0` line; `/proc/swaps` refused (Permission denied) | [F7] (the owner's phone) | [4 Dec runs](../research/12-fold7-heat-fix/runs-2026-12-04/data.md), "heat table and platform"; [meminfo](../research/12-fold7-heat-fix/logs/2026-12-03-meminfo.txt) |
| D10.59 | Over adb `/sys/class/power_supply/battery/current_now` is refused, but `dumpsys battery` prints `current now` (4,032,812 µA while charging) and, per event, `current_avg`, voltage and temperature | [F7] (the owner's phone) | [4 Dec runs](../research/12-fold7-heat-fix/runs-2026-12-04/data.md), "heat table and platform" |
| D10.60 | Wireless debugging switched itself off several times in one night; `adb pair` followed by `adb connect` lists the phone twice, and the kit then refuses to pick one | [F7] (the owner's phone) | [4 Dec runs](../research/12-fold7-heat-fix/runs-2026-12-04/data.md), "Other" |

## Where the detail is

| ID | Topic | Read | What is there |
|---|---|---|---|
| M10.1 | Report 13's bottom line | [firmware README](../research/13-fold7-firmware-and-android/README.md), section 1 | Ten labelled points; 2 the corrections, 4 what to do |
| M10.2 | Every SM-F966U1 build | [firmware 01](../research/13-fold7-firmware-and-android/01-firmware.md), section 1.7 | The 19 builds: date, patch, binary, One UI; 1.10 the Settings path |
| M10.3 | Boot chain, flashing and source | [firmware 01](../research/13-fold7-firmware-and-android/01-firmware.md), section 1.4 | Verified boot, binary, Knox, SELinux; 1.6 updates, 1.11 the source |
| M10.4 | Hardware and kernel | [firmware 02](../research/13-fold7-firmware-and-android/02-android-architecture.md), section 2.2 | The kernel per One UI, GKI, WALT, the CPU limiter, pages, RAM Plus |
| M10.5 | Native user space and the GPU driver | [firmware 02](../research/13-fold7-firmware-and-android/02-android-architecture.md), section 2.4 | Linker namespaces, driver files, GLES, updatable drivers; 2.6 folds, 2.8 sandbox |
| M10.6 | Toolchains | [firmware 03](../research/13-fold7-firmware-and-android/03-how-it-is-programmed.md), section 3.3 | The Clang of the kernel, Android and NDK r28–r30; shader caches |
| M10.7 | Android and NDK rules for an app | [firmware 04](../research/13-fold7-firmware-and-android/04-coding-for-it.md), section 4.4 | 16 KB pages, target SDK, ADPF, folds; 4.6 signing, 4.7 profilers, 4.8 the driver |
| M10.8 | No-root adb commands | [firmware 05](../research/13-fold7-firmware-and-android/05-reference-commands-glossary.md), section 5.1 | Each command, its expected value and label; 5.2 the glossary |
| M10.9 | The one adb session | [firmware 06](../research/13-fold7-firmware-and-android/06-open-questions-answered.md), "One adb session for the rest" | The 19 answers and the ten-minute script |
| M10.10 | The claim-by-claim check | [firmware 07](../research/13-fold7-firmware-and-android/07-verification-ledger.md) | The first draft's 122 claims, each with verdict and source |
| M10.11 | Measuring the GPU without root | [Adreno 830](../research/adreno-830/README.md), section 6.3 | `--gpuwork`, the Perfetto config and its limits; 6.4 kit additions |
| M10.12 | What One UI 9 would change | [Adreno 830](../research/adreno-830/README.md), section 7 | One UI 9 and Android 17 for the GPU, the builds, the risks; 8.2 calendar |
| M10.13 | Kernel, ntsync and the Linux Terminal | [Wine and Proton 02](../research/13-wine-proton/02-open-questions-answered.md), section 19 | The kernel and page size; 3 ntsync, 5 the Linux Terminal |
| M10.14 | GameNative's run file | [GameNative 06](../research/gamenative/06-privacy-and-uploads.md), section 6 | What Export last run metrics records, what to strip |
| M10.15 | Profiling tools for Vulkan | [Vulkan 09](../research/vulkan/09-performance-playbook.md), section 8 | Sokatoa, GFXReconstruct, RenderDoc, Snapdragon Profiler, AGI |
| M10.16 | The doctor's probes | [doctor.py](../kit/f7kit/doctor.py) | The 18 reads, what each check prints, doctor.json |
