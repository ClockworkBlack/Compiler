# Link 10, continued: the phone as a platform: locked for good, read without root

The rest of [link 10](10-phone-platform.md), whose own file reached its budget on 8 December 2026. Its lines belong to link 10 and number on from that file's (`python3 kit/f7.py chain next 10`); the two files are one link, read in order. `f7 chain link 10` shows both.

## Data

| ID | Fact | Label | Source |
|---|---|---|---|
| D10.57 | `f7 doctor`, 3 Dec: kernel `6.6.57-android15-8` with 4 KB pages (page size 4096); the GPU's `gpuclk` refused (Permission denied), its `max_pwrlevel` (0) and `thermal_pwrlevel` (0) readable over adb; GameNative's game modes `standard, custom`; Samsung's `libperfsdk.performance.samsung.so` present | [F7] (the owner's phone) | [4 Dec runs](../research/12-fold7-heat-fix/runs-2026-12-04/data.md), "heat table and platform" |
| D10.58 | `/proc/meminfo`, 3 Dec: MemTotal 15,465,172 kB, MemAvailable 9,021,800 kB, SwapTotal 20,971,516 kB (about 20 GiB) with 4.1 GiB in use, one `zram0` line; `/proc/swaps` refused (Permission denied) | [F7] (the owner's phone) | [4 Dec runs](../research/12-fold7-heat-fix/runs-2026-12-04/data.md), "heat table and platform"; [meminfo](../research/12-fold7-heat-fix/logs/2026-12-03-meminfo.txt) |
| D10.59 | Over adb `/sys/class/power_supply/battery/current_now` is refused, but `dumpsys battery` prints `current now` (4,032,812 µA while charging) and, per event, `current_avg`, voltage and temperature | [F7] (the owner's phone) | [4 Dec runs](../research/12-fold7-heat-fix/runs-2026-12-04/data.md), "heat table and platform" |
| D10.60 | Wireless debugging switched itself off several times in one night; `adb pair` followed by `adb connect` lists the phone twice, and the kit then refuses to pick one | [F7] (the owner's phone) | [4 Dec runs](../research/12-fold7-heat-fix/runs-2026-12-04/data.md), "Other" |
| D10.61 | At the porch at status 0 in run E, 58 of the run's 400 pace lines read `CPU MHz 2745/3532 1017/4473` (now/cap): the performance cluster ran at 2,745 MHz under its 3,532 MHz cap and the prime cluster sat at 1,017 MHz, its lowest step | [F7] (the owner's phone) | [expert gaps](../research/14-expert-measurement-gaps/staged-2026-12-05/data.md), "The phone's figures" (XD10); [run E log](../research/12-fold7-heat-fix/logs/2026-12-04-030731-fold7-oot-run-e-cooler.log), the `CPU MHz` fields |
| D10.62 | This phone logged prime-cluster caps of 3,840, 4,281 and 4,473 MHz (the 3 Dec warm-up, headroom 0.74, and the top at 0.73 and under) | [F7] (the owner's phone) | [expert gaps](../research/14-expert-measurement-gaps/staged-2026-12-05/data.md), "The phone's figures" (XD15); [warm-up log](../research/12-fold7-heat-fix/logs/2026-12-03-204735-fold7-oot-title-warmup.log), lines 870 and 890; [timeline](../research/12-fold7-heat-fix/runs-2026-12-04/timeline.tsv), the warmup-3dec rows |
| D10.63 | An SM8750 CPU frequency-table patch (5 Jun 2026), built from a CQ8725S device's cpufreq tables, lists 16 steps for cpu0–5 (384 to 3,532.8 MHz, among them 1,996.8, 2,227.2, 2,400, 2,745.6 and 3,072) and 14 for cpu6–7 (1,017.6 to 4,089.6 MHz, among them 3,801.6), with no 3,840, 4,281.6 or 4,473.6 | [doc] (a CQ8725S device, not a Galaxy) | [expert gaps](../research/14-expert-measurement-gaps/staged-2026-12-05/data.md), "Outside sources" (XD16); checked at the source 5 Dec |
| D10.64 | Mainline schedutil asks for f = min(f_max, 1.25 × use × f_max): it settles a thread's cluster where the thread looks about 80 % busy | [doc] (Linux 6.6 documentation) | [expert gaps](../research/14-expert-measurement-gaps/staged-2026-12-05/data.md), "Outside sources" (XD19); [report 14](../research/14-expert-measurement-gaps/README.md), "B2. Who sets the clocks" |
| D10.65 | Android's SystemHealthManager.getCpuHeadroom and getGpuHeadroom, added in API level 36, return an estimate of the CPU's or GPU's spare capacity from 0 to 100 (0: nothing more can be granted), or NaN; the CPU call has a minimum polling interval | [doc] | [expert gaps](../research/14-expert-measurement-gaps/staged-2026-12-05/data.md), "Outside sources" (XD20); checked at the source 5 Dec |
| D10.66 | Perfetto's newest release is v59.1 (23 Oct 2026). Its power-rail source (ODPM) needs dedicated hardware "not yet available on most production phones"; Android Studio's Power Profiler says ODPM is on Pixel 6 and later Pixels only | [doc] | [expert gaps](../research/14-expert-measurement-gaps/staged-2026-12-05/data.md), "Outside sources" (XD21, XD22); [report 14](../research/14-expert-measurement-gaps/README.md), "C1. Perfetto"; checked at the sources 5 Dec |
| D10.67 | The AOSP Wattson page (updated 2 Dec 2026) lists Qualcomm SM8750 with the Samsung S25 as its example device for CPU power estimates from cpufreq, cpuidle and scheduler events; its how-to gives minimum builds only for Pixels, and neither page says how the chip is detected | [doc] | [expert gaps](../research/14-expert-measurement-gaps/staged-2026-12-05/data.md), "Outside sources" (XD23); checked at the source 5 Dec |
| D10.68 | The memory-map limit per process is 65,530 by inference, not read: the app's read of `vm.max_map_count` is refused (errno 13), and adb's too (D10.57). The kernel has Android's 16 KB compatibility padding on: Banana Native's map table in the 1 Dec 23:30 log holds at least 631 `[page size compat]` lines, which are not maps, so the app's percent reads about 1 point high | [F7] (the owner's phone: the log); [inferred] (the limit) | [memory-maps 02](../research/memory-maps/02-the-fold-7-limit.md), section 3; the same, section 4 |

## Logic

| ID | From | Therefore |
|---|---|---|
| L10.24 | D10.62, D10.63, D10.51, D5.58 | The phone's prime caps 3,840, 4,281 and 4,473 MHz are not in the CQ8725S table, which stops at 4,089.6: the Galaxy part has top steps of its own. D5.58's 3,840 stands, and a table from another SM8750 device cannot list this phone's top rows [inferred] |
| L10.25 | D10.66, D10.67, D10.65, D10.59, D10.32 | Without root the CPU side is measured with Perfetto: time on a core per thread, real CPU clocks and the battery's counters (D10.66, D10.32), with Wattson perhaps estimating CPU watts for this chip (D10.67). No power rails are expected on a Galaxy (D10.66), so whole-phone power comes only from the battery counters (D10.59) or a meter. Android 16's headroom calls give an app a 0–100 figure, not a clock (D10.65) [inferred] |

## Open items: the data still missing

| ID | The missing data | How to get it | Needs | We expect | It decides |
|---|---|---|---|---|---|
| O10.11 | Whether Wattson gives CPU watts per thread on this phone | Record O9.19's trace with Wattson's minimum events (power/cpu_frequency, power/cpu_idle, power/suspend_resume, sched), open it in Perfetto UI v59 and look for Wattson's estimate tracks. Never commit a trace (D10.32) | adb, a game running | Estimates appear, as SM8750 is listed with the Samsung S25 (D10.67), but the prime steps above 4,089.6 MHz (L10.24) may be outside its model [inferred] | L5.42, L10.25: a CPU line in the heat budget (link 5) |
| O10.12 | The phone's real memory-map limit | `python3 kit/f7.py maps limit --probe f7-maplimit`: the probe in `kit/tools/maplimit` makes maps in its own process until refused, no root; `python3 kit/f7.py maps log` reads a log's counts without the pad lines. Neither has run on a phone | adb, about a minute | 65,530: every published crash on 8 Elite phones fits it once the pad lines are taken out [inferred: memory-maps 02, section 4] | D10.68, B4.19, D7.23 |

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
