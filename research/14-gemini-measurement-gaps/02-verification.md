# Report 14, part 02: each Gemini finding checked

Checked by Claude on 4 December 2026. Each finding of [01](01-gemini-report-as-received.md) was checked against three things, newest first:
- the phone's runs of 3–4 December, staged in [chain-inbox/2026-12-04-fold7-runs](../../chain-inbox/2026-12-04-fold7-runs/README.md) (RD/RL IDs);
- the chain, by line ID;
- the primary sources, which report 13 ([13-measurement-gaps](../13-measurement-gaps/README.md)) had already re-read, or which were read again here (listed in "Sources read for this check" at the end).

**Verdicts:**
- **Holds:** every point stands.
- **Partly:** the core stands, and named points are wrong or overstated.
- **Wrong:** the core is contradicted.
- **Lead:** possible, with nothing found to check it.
- **No source:** no source is named and none was found.

Each section ends with the statement as it should stand, with its label. Those statements are the ones in [claims-ledger.md](claims-ledger.md) and the ones staged for the chain.

## Summary

Gemini's claims are [report]; the checks rest on this phone's runs [F7], the chain and primary sources [doc], each named in its section below.

| ID | Subject | Verdict | The point that matters |
|---|---|---|---|
| E1 | Ratio intervals, repeats | Partly | 2 runs per arm already give a finite t. An A/B decision needs 4 runs per arm (report 13) |
| E2 | GPU time against clock | Partly | The 3.06× and 2.71× come from the Galaxy S25 tables. "Invalid" is overstated: on this phone, scaling by clock came within 4 % |
| E3 | Pooling pairs across devices | Holds | Matches the chain's labelling practice |
| E4 | Run-to-run spread | No source | Neither the UL nor the academic figures could be found |
| C1 | Banana Native's threads | Wrong | Banana Native is not a Yuzu or Eden emulator, and the named files are not its own |
| C2 | CPU cap files | Partly | The Android parts hold. Samsung's node on this chip is `/sys/devices/system/cpu/cpufreq_limit/cpufreq_max_limit`, not `/sys/power/…` |
| C3 | Status-0 CPU cut as GOS/SIOP policy | Wrong | On this phone the caps follow headroom (skin), and a rested or cooled phone got the top clocks |
| C4 | Per-thread CPU proof without root | Partly | Its hidepid claim is wrong for stock Android 16 |
| C5 | Per-core power figures | Partly | Mainline `sm8750.dtsi` has no CPU power coefficient. Qualcomm's `sun.dtsi` has them, and report 13 has already read them |
| C6 | Dolphin and GTA V carry-over | Partly | Dolphin holds. GTA V's frame time is not linear in the clock (D7.5) |
| T1 | Perfetto config and SQL | Partly | The config is sound, but the SQL cannot run: Perfetto's `counter` table has no `dur` |
| T2 | vulkan.gpuinfo.org | Partly | Qualcomm's 891.14 reports Vulkan 1.3.351 and has no mesh shaders on the A830 (D11.27). No URLs were given |
| T3 | Display timing tools | Partly | FrameTimeline does not support SurfaceViews (Perfetto's own docs). The other tools hold |
| L1 | Explicit broadcasts, certificate pins | Partly | It overturns chain D4.27 ("a broadcast would work only between apps signed with one key"). Its claim about background limits is overstated |
| L2 | GPLv3 source obligations | Partly | Its conclusion holds, but its sections are mixed up: the three years and the spare parts belong to 6(b), and 6(d) allows a third-party server |
| L3 | Banana Native archives | Partly | "Suspended" is not established. A public mirror of v0.3.54 exists |

Gemini's list of the five findings most likely to change the plan, checked:

| # | Gemini's claim | Verdict |
|---|---|---|
| 1 | n = 1 gives no statistical confidence: take 3–5 repeats per arm | Right about n = 1. Make the threshold 4 per arm (report 13, error-bars-46) |
| 2 | Linear clock scaling is "physically invalid" | Overstated: within 4 % on this phone (RL5 of the runs inbox) |
| 3 | The status-0 cap is GOS/SIOP policy, and cooling alone won't fix it | Contradicted by RD8, RL2 and RD32 |
| 4 | FrameTimeline and timestats compare the two drivers like for like | Half: `--latency` and `--timestats` yes, FrameTimeline no |
| 5 | Mirror the exact source yourself | Holds, and it is already the plan (STATE open item 11, chain D18.39) |

---

## E1. Uncertainty statements and minimum repeats

**Verdict: Partly.** [report], checked against [doc] and [inferred]

- **Holds:**
  - Fieller's interval can be unbounded when the denominator is poorly known (report 13, error-bars-08).
  - Log-ratio and bootstrap intervals are standard for skewed timing data.
  - The delta-method variance of ln(M) is s²/(n·M²), so the formula is the usual one.
  - With n = 1 there is no run-to-run spread, so no between-run interval.
- **Wrong:** "n ≥ 3 … to achieve a finite t-value (df ≥ 2)". With 2 runs per arm the standard deviations exist and df ≥ 1, so t is finite (t₀.₉₇₅ at df = 1 is 12.71). It is only very wide.
- **Missing:**
  - An exact two-sided rank test cannot go below p = 0.10 with 3 runs against 3. It needs 4 against 4 (p = 0.029) or 6 pairs (p = 0.031) to reach the 5 % level (report 13, error-bars-46, confirmed).
  - With n = 1, one session still has within-run spread: whole minutes resampled in blocks give an interval for that session (report 13, error-bars-35).
- **Not from a source:**
  - "Battery > 20 %" has no basis given.
  - The project's start check is unplugged, battery 35 °C or less, headroom 0.70 or less, GPU cap 1,200 MHz (RC1 of the runs inbox).

**As it should stand [inferred]:**
- A single run gives no between-run error bar, only a within-run interval from minute blocks.
- An A/B decision at the 5 % level needs at least 4 runs per arm or 6 pairs.
- 2 runs per arm give a finite but very wide t interval.

## E2. Modelling GPU time against clock

**Verdict: Partly.** [report], checked against [F7] and [doc]

- **Holds:**
  - The ratios themselves: the memory request rises 3.06× (1,555 to 4,761 MHz) while the core clock rises 2.71× (443 to 1,200 MHz). This is read in Samsung's Galaxy S25 kernel tables, not on a Fold 7 ([audit 06](../../audit/2026-12-03/06-gpu-and-driver.md), "Scaling runs both ways"; chain D11.3).
  - An additive model with a fixed part is a sound way to reason about the two clocks.
  - Thermal drift makes frames dependent, so binning by steady clock plateaus is right.
- **Overstated:** "physically invalid".
  - On this phone, run A's village view took 76.0 ms of GPU time at a 734 MHz cap (RD22). Scaled by clock to 1,200 MHz that is 46.5 ms.
  - Run E measured 48.5 ms at 1,200 MHz with every cap at its top (RD32). The prediction was 4 % low (RL5 of the runs inbox).
  - Clock scaling is an approximation with an error of a few percent here, not an invalid one. It holds for this scene on this phone, once.
- **Unlikely:** "GPU active cycles via `dumpsys gpu`". `dumpsys gpu` reports the GPU service's driver and statistics data, not per-frame active cycles. This was not read on this phone.
- **Not checked:** whether `power/bw_hwmon` or `clk_set_rate` can be traced by the shell on this phone. Report 13 expects vendor event groups to be refused on a retail build (gap-gpu-clock-readers, claim 13).

**As it should stand:**
- Scaled by core clock, run A's village view (76.0 ms at 734 MHz) predicts 46.5 ms at 1,200 MHz; 48.5 ms was measured, 4 % more **[F7]**.
- Because the memory request scales 3.06× against the core's 2.71× (Galaxy S25 tables **[doc]**), carry a band of about ±10 % on any clock-scaled GPU time, not a point **[inferred]**.

## E3. Pooling ratios across devices

**Verdict: Holds.** [report]

- Ratios from an Odin 3, a POCO F7 Ultra and others share neither cooling nor resolution nor driver. The chain already keeps them apart by label ([8E], [other]) and never pools them (D18.13, D3.1, L3.15).
- "No public repeat dataset" agrees with the repo. The one repeat series the chain holds is GTA V on an AYN Thor: 11 runs, and identical runs differed by up to 10 % (D7.5). That is not a Turnip-against-Qualcomm pair.

**As it should stand [report]:** no public data set with repeated runs compares Turnip and Qualcomm's driver on an Adreno 830 or 750. Cross-device ratios stay separate, each labelled with its device.

## E4. Run-to-run variation

**Verdict: No source.** [report]

- No UL page is cited, and UL's support site was not reachable from this session.
- The "academic studies" are not named.
- The only repeat figures the repo holds are from an AYN Thor, where identical runs differed by up to 10 % (D7.5), and Kalibera and Jones's method (report 13, error-bars).

**As it should stand:** nothing. Do not use 1–3 % or 1.5–4 % until a named source is read.

## C1. Banana Native's threading model

**Verdict: Wrong.** [report], checked against [doc] and [F7]

- **The program is not Yuzu or Eden.** Banana Native comes from seedds' nxnative ([13-banana-native/01](../13-banana-native/01-identity-and-history.md), "Upstream"). The game's own ARM64 code runs directly as an Android process. Banana Native supplies the system services and translates NVN to Vulkan ([13-banana-native/02](../13-banana-native/02-architecture.md), quoted from the project).
- **The named paths are not its own:** `arm_nce.cpp`, `gpu_thread.cpp`, `vk_rasterizer.cpp` and `shader_notify.cpp` belong to Yuzu-family emulators. They are not Banana Native's own files, and nothing in the repo places them in it.
- **No emulated CPU0–CPU3 threads exist.**
- **The threads measured on this phone** are a replay thread and an encoder. In the hot 1 Dec log they took 43.0–48.1 ms and 48.2–62.9 ms of core time a frame at caps of 1,785 / 1,689 to 1,996 / 1,958 MHz, seven samples (report 13, cpu-heat-24 [F7]; corrected 5 Dec 2026).
- **Pipeline prewarm** runs on 4 threads on this phone (chain D18.44 [F7]).

**As it should stand:** Banana Native's frame work runs on two pipelined threads, a replay thread and an encoder **[F7]**. Its prewarm compiles use 4 threads here **[F7]**.

## C2. CPU cap files

**Verdict: Partly.** [report], checked against [doc] and [F7]

- **Holds:**
  - Android 16's policy lets every domain, the shell included, read `/sys/devices/system/cpu` (label `sysfs_devices_system_cpu`), which covers `scaling_max_freq`, `cpuinfo_max_freq` and `stats/time_in_state` (report 13, cpu-heat-29; read in LineageOS's copy of the Android 16 policy).
  - On this phone `f7 doctor` read each policy's top clock, 3,532 and 4,473 MHz (STATE.md, "Read by `f7 doctor` on 2 Dec") **[F7]**.
- **Wrong for this chip:** the Samsung path.
  - On Samsung's SM8750 kernel the node is `/sys/devices/system/cpu/cpufreq_limit/cpufreq_max_limit`. One number written there picks a row of a 23-row `limit,max_table` (chain D5.49; [report 12, evidence W3](../12-fold7-heat-fix/evidence/W3-samsungs-heat-manager-and-what-adb-can-change.md), W3-2).
  - `/sys/power/cpufreq_max_limit` is not shown for this kernel.
- **No source:** "Samsung's SELinux explicitly blocks the shell from `sysfs_sec` / `sysfs_power`". Neither the Fold 7's policy nor Samsung's was read. Whether the shell can read `cpufreq_max_limit` is unknown.
- **Not checked:** the `cooling_device` and BCL lines.

**As it should stand:**
- On stock Android 16 the adb shell may read `scaling_max_freq` and `time_in_state` **[doc]**. This is untested on the Fold 7, whose `cpuinfo_max_freq` the doctor did read **[F7]**.
- Samsung's limit is `/sys/devices/system/cpu/cpufreq_limit/cpufreq_max_limit` in the Galaxy S25+ kernel **[doc]**. Whether the shell can read it is unknown.

## C3. A CPU cut at status 0 as Samsung policy

**Verdict: Wrong on its main point.** [report], checked against [F7]

- **Its premise is not this phone's.** All at thermal status 0, the caps followed headroom, that is skin temperature (RD8 of the runs inbox, 3 Dec) **[F7]**:

  | Headroom | CPU caps |
  |---|---|
  | 0.73 and under | the top clocks, 3,532 / 4,473 MHz |
  | 0.75 | 3,072 / 3,513–3,840 MHz |
  | 0.77–0.78 | 2,745 / 2,649–3,072 MHz |

- **The 2.0 GHz pair is the step of a warm skin,** near headroom 0.80, not a fixed ceiling for the app (RL2).
- **Cooling does lift the caps.** With the cooler, at status 0 and headroom 0.69–0.74, the GPU cap was 1,200 MHz and the CPU caps 3,532 / 4,473 MHz, every cap at its top (RD32).
- **The same pair appears at status 4** in the 1 Dec log (chain D5.42, L5.26). Thermal status lags the cuts, and headroom says more (RL1).
- **What stands:**
  - A Samsung program in user space most likely writes the cap. The S25+ kernel file does not say who writes it (D5.49), and STATE.md marks this [inferred].
  - Charger state and the rate of heating are untested as extra inputs.
  - Gemini's read-only signals are worth recording: `sys.siop.level` (already the audit's fix-queue item 6), `dumpsys activity service com.samsung.android.game.gos` (whether the shell may run it is unknown), and `scaling_max_freq` beside headroom.
- **One chain page states the opposite:** [chain/01-routes.md](../../chain/01-routes.md)'s section "Changed by later links" still calls the pair "Samsung's ceiling for the app, not heat". That contradicts RL2 and the audit's downgrade of C5.13. Fix it when the runs inbox is folded in.

**As it should stand:**
- On this phone the CPU caps at thermal status 0 follow headroom and the scene's load: the top pair at 0.73 and under, the 2.0 GHz pair only in run E's house, at 0.73–0.80 **[F7]** (*corrected 5 Dec 2026:* this said "near 0.80"; run E's porch kept the top pair at status 2).
- A Samsung program most likely writes the cap **[inferred]**. Charger state and rate of heating are untested as inputs.

## C4. Showing that one thread is clock-limited, without root

**Verdict: Partly.** [report], checked against [doc]

- **Wrong:** "hidepid restrictions prevent shell from inspecting other apps' `/proc/<pid>`".
  - On stock Android 16, `/proc` is mounted `hidepid=2` with the `readproc` group, and adbd gives the shell that group.
  - The shell policy allows reading every domain's files, and the shell is `mlstrustedsubject`.
  - So adb can read another app's `/proc/<pid>/task/<tid>/stat` (report 13, cpu-heat-30, confirmed in Google's `android16-release` sources).
  - Samsung's build is untested.
- **Not needed:** `run-as`. It works only for a debuggable APK, and whether the F7 build is debuggable was not checked.
- **Holds:**
  - `schedstat` gives run time and wait time.
  - `time_in_state` is per cluster, not per thread.
  - Perfetto's `sched/sched_switch` with `power/cpu_frequency` places each thread on a core at a clock.

**As it should stand [doc]:**
- On stock Android 16 an adb shell may read any app's per-thread `/proc/<pid>/task/<tid>/stat` and `schedstat`, with no debuggable build. Untested on the Fold 7.
- Perfetto's `sched_switch` and `cpu_frequency` give each thread's core and clock.

## C5. Per-core power figures

**Verdict: Partly.** [report], checked against [doc]

- **Holds:** no per-core watt table is published.
- **Wrong path:** mainline Linux's `arch/arm64/boot/dts/qcom/sm8750.dtsi` gives its eight `qcom,oryon` CPU nodes no `dynamic-power-coefficient` and no `operating-points-v2`. CPU frequency there goes through SCMI performance domains (`power-domains = <&cpu_pdN>, <&scmi_dvfs 0>`, `<&scmi_dvfs 1>` for CPUs 6–7). This was read on master at `5dff0c81e94c`, 4 Dec.
- **Right path, already read:**
  - Qualcomm's own tree for the chip, `sun.dtsi`, gives CPUs 0–5 `capacity-dmips-mhz = <1792>` and `dynamic-power-coefficient = <238>`, and CPUs 6–7 `<1894>` and `<588>`: 2.47× at equal voltage and clock.
  - Linux's binding defines Pdyn = coefficient × V² × f, in µW/MHz/V².
  - The voltages are not in the file, so these are not watts (report 13, cpu-heat-09 and cpu-heat-10, confirmed).
  - Samsung's Fold 7 tree is unread.

**As it should stand [doc]:**
- Qualcomm's SM8750 tree (`sun.dtsi`) gives a dynamic-power coefficient of 238 for CPUs 0–5 and 588 for CPUs 6–7 (µW/MHz/V²).
- Without voltages these are ratios, not watts. Mainline Linux's `sm8750.dtsi` has neither coefficients nor CPU OPPs.

## C6. Dolphin and GTA V

**Verdict: Partly.** [report], checked against [doc] and [other]

- **Holds for Dolphin:**
  - In dual-core mode the CPU thread runs the PowerPC loop through `CPUManager::Run()` and `CoreTiming::Advance()` ([expert/dolphin/02](../../expert/dolphin/02-core-threads-timing-state.md), read in Dolphin's code).
  - So a single-thread cap carries over. Audit fix-queue item 9 already asks for it in link 19.
- **Overstated for GTA V:** "will linearly degrade frame time".
  - On the one profiled device (AYN Thor, chain D7.5 [other]), the main thread used 74–78 % of a core, and 32–38 % of its samples were waits on and signals of events and semaphores.
  - "CPU-bound" held only with the GPU clock up.
  - Frame time follows the CPU clock only in the part of the frame that is CPU work.
- **Also:** the 8 Elite has no little cores (D7.5's note). The policies here are cpu0–5 up to 3,532 MHz and cpu6–7 up to 4,473 MHz (STATE.md) **[F7]**.

**As it should stand [inferred]:** a cap on the CPU clock slows Dolphin's CPU thread and GTA V's main thread in proportion to their CPU-bound share of the frame, not the whole frame. For GTA V that share was well under 100 % on the one profiled device (D7.5 [other]).

## T1. Perfetto config and SQL

**Verdict: Partly.** [report], checked against [doc]

- **Holds:**
  - The ftrace config: `power/gpu_frequency`, `power/cpu_frequency`, `sched/sched_switch`.
  - `adb shell perfetto -c - --txt -o /data/misc/perfetto-traces/…`.
  - The note that ftrace gives the clock, not the cap.
  - Report 13 adds that Android 16 opens `power/gpu_frequency` to the shell on retail builds, and that Qualcomm's KGSL driver sends it at each clock change (gap-gpu-clock-readers, claims 1–3; S25+ source, not the Fold 7's).
- **Wrong:** the SQL.
  - Perfetto's `counter` table has the columns `id`, `ts`, `track_id`, `value` and `arg_set_id`, and no `dur`, so `SUM(dur)` fails.
  - Use the standard library: `INCLUDE PERFETTO MODULE android.gpu.frequency;`, then `SELECT gpu_freq, SUM(dur)/1e6 AS ms FROM android_gpu_frequency GROUP BY gpu_freq ORDER BY ms DESC;`. That table has `ts`, `dur`, `gpu_id`, `gpu_freq`, `prev_gpu_freq` and `next_gpu_freq`, and is built from tracks named `gpufreq`.
  - Read on Perfetto main, 4 Dec.
- **Expected to fail:** the thermal events, and KGSL's own events, on a retail build (chain D10.33; report 13, claim 13). Report 13's recipe B handles this.

**As it should stand [doc]:**
- Time at each GPU clock comes from Perfetto's `android_gpu_frequency` table (module `android.gpu.frequency`). The raw `counter` table has no duration.
- Untested on the Fold 7.

## T2. vulkan.gpuinfo.org and the Adreno 830

**Verdict: Partly.** [report], checked against [8E] and [F7]

- **Wrong:**
  - "891.x (Vulkan 1.4.x)". Qualcomm's 891.14, loaded through adrenotools on a OnePlus 13, reports Vulkan **1.3.351** (chain D11.27 [8E]).
  - "Qualcomm … mesh shading earlier". 891.14 still has no mesh shaders on this chip (D11.27). In Qualcomm's driver they appear only on the Adreno 840 (D11.35).
- **Holds:** the stock 512.800 drivers are Vulkan 1.3. This phone's is 1.3.284 (STATE.md) **[F7]**.
- **No source:** the Turnip comparisons ("fewer driver-side shader compiler bugs", "superior support"). No report URL was given.
- **Missing:** games in GameNative see 1.3.284 whichever driver runs (chain D17.16).

**As it should stand:**
- Qualcomm's app-loaded 891.14 reports Vulkan 1.3.351 on an Adreno 830 and lacks mesh shaders **[8E]**.
- The phone's stock 512.800.39 reports 1.3.284 **[F7]**.

## T3. Display timing tools

**Verdict: Partly.** [report], checked against [doc]

- **Wrong:** "FrameTimeline … works for Vulkan apps via SurfaceView". Perfetto's own page says "SurfaceViews are currently **not supported**, but will be, in future" (`docs/data-sources/frametimeline.md`, lines 14–15, Perfetto main, read 4 Dec). The repo already said so ([fps cross-pacing note](../fps/notes/cross-pacing-measurement.md), Perfetto FrameTimeline row).
- **Holds, and already in the repo** (the same note):
  - `dumpsys SurfaceFlinger --latency <layer>` gives the last 127 frames: desired present, actual present, frame ready. `f7 bench` polls it.
  - `--timestats` gives per-layer histograms. It needs `-clear -enable` before `-dump`, a step Gemini leaves out.
  - `gfxinfo framestats` does not see a Vulkan SurfaceView.
- **Holds, with a caveat:** SurfaceFlinger's figures are the same measure for Turnip and Qualcomm's driver, since both present through Android's BufferQueue.
- **Also:** Android 16's loader adds `VK_GOOGLE_display_timing` ahead of any driver, Turnip included (chain D11.28). That is the pacing tool the audit meant by "AOSP's display-timing layer".

**As it should stand [doc]:**
- For a game drawn into a SurfaceView, time frames with `dumpsys SurfaceFlinger --latency` and `--timestats`, not FrameTimeline.
- Both measure at SurfaceFlinger, so they compare Turnip and Qualcomm's driver like for like.

## L1. Explicit broadcasts and certificate pinning

**Verdict: Partly.** [report], checked against [doc]

- **Holds:** an explicit broadcast reaches an exported, unguarded receiver in an app signed with another key. **This overturns chain D4.27**, which says "a broadcast would work only between apps signed with one key". The audit had already flagged it ([audit 01](../../audit/2026-12-03/01-routes-ports-build.md); README, "Expert depth", item 4).
- **Overstated:** "background execution limits … heavily restrict starting cold receivers".
  - Android's page: since API 26, apps "can't register broadcast receivers for implicit broadcasts in their manifest unless the broadcast is sent specifically to them" (developer.android.com, broadcast exceptions, read 4 Dec).
  - An explicit broadcast is sent specifically to the receiver, so the manifest limit does not apply to it.
- **Partly checked:**
  - Package visibility "also affects explicit interactions with other apps, such as starting another app's service" (developer.android.com, package visibility, read 4 Dec). The page names no rule for broadcasts. Declaring `<queries>` for the target is the safe course.
  - The stopped-state rule (`FLAG_INCLUDE_STOPPED_PACKAGES`) is not on the two broadcast pages read.
- **Holds:** a certificate pin guards against an uninstall-and-reinstall of a different app under the same package name. That adds less than D4.29's plan claims, since Android already refuses an update signed with another key.

**As it should stand [doc]:**
- An app can send an explicit broadcast to an exported, unguarded receiver in an app signed with another key, and the manifest-receiver limit of Android 8 does not apply to it.
- The sender should declare the target in `<queries>`.
- Untested on One UI.

## L2. GPLv3 Corresponding Source

**Verdict: Partly.** [report], checked against [doc]

Read in SPDX's copy of the GPL-3.0-or-later text, 4 Dec.

- **Holds:**
  - Section 1: Corresponding Source is "all the source code needed to generate, install, and (for an executable work) run the object code and to modify the work, including scripts to control those activities", without the System Libraries or general-purpose tools used unmodified.
  - The repo already concludes that each F7 APK needs its Corresponding Source beside it (chain D18.39, D18.49; STATE open item 11).
- **Wrong:** the duration.
  - "at least three years" and "for as long as you offer spare parts or customer support for that product model" are both in **6(b)**, the written offer that comes with a physical product.
  - 6(d) says instead: "Regardless of what server hosts the Corresponding Source, you remain obligated to ensure that it is available for as long as needed to satisfy these requirements."
- **Wrong in its absolute form:** "Pointing to upstream does NOT satisfy the licence".
  - 6(d) allows the source "on a different server (operated by you or a third party) … provided you maintain clear directions next to the object code".
  - So a third-party server is allowed, but the distributor stays responsible for keeping it available.
  - For the F7 builds the question does not arise: upstream holds neither the F7 patches nor the build scripts, so only a self-hosted archive is complete.
- **Loose but not wrong:** "6(d) (network server conveyance)". 6(d) is conveying "by offering access from a designated place", which may be a network server.

**As it should stand [doc]:**
- An F7 APK offered for download is conveyed under GPLv3 6(d). Its Corresponding Source must be offered "in the same way through the same place at no further charge", and stay available "for as long as needed".
- A third party's server may host it, with clear directions, but the distributor stays responsible.
- The three-year minimum belongs to 6(b).

## L3. Banana Native's archives

**Verdict: Partly.** [report], checked against [doc]

- **Not established:** "suspended". The repo records that github.com/moceure/BananaNative "has been unreachable since November 8, 2026". The project's home moved from git.eden-emu.dev/moceure to Wick3dPhant0m/BananaNative ([13-banana-native/01](../13-banana-native/01-identity-and-history.md), "Official home").
- **Missing:** a public mirror of v0.3.54 at `41b24b42ee` exists (github.com/Kaoz625/BananaNative, same file, "License" row).
- **Not checked by Gemini or here:** archives of v0.3.51 to v0.3.55-preview in Software Heritage or the Wayback Machine.
- **Holds:** keep a complete, immutable copy (a git bundle or tarball) of each built tree beside each APK.

**As it should stand:**
- Banana Native's first GitHub repository has been unreachable since 8 Nov 2026, and its home is git.eden-emu.dev/Wick3dPhant0m/BananaNative **[doc]**.
- Each F7 APK needs its own archived source tree beside it **[doc]**.

---

## Sources read for this check

Read on 4 December 2026, through the session's proxy or a public web reader; nothing personal was sent.

| Source | What was read |
|---|---|
| Perfetto `docs/data-sources/frametimeline.md` (main), raw.githubusercontent.com/google/perfetto | Lines 14–15: SurfaceViews "not supported" |
| Perfetto `src/trace_processor/perfetto_sql/stdlib/prelude/after_eof/views.sql` and `src/trace_processor/tables/counter_tables.py` (main) | The `counter` view's columns: id, ts, track_id, value, arg_set_id |
| Perfetto `src/trace_processor/perfetto_sql/stdlib/android/gpu/frequency.sql` (main) | The `android_gpu_frequency` table and its columns |
| Linux `arch/arm64/boot/dts/qcom/sm8750.dtsi` (torvalds/linux master, `5dff0c81e94c`) | CPU nodes: `qcom,oryon`, SCMI performance domains, no power coefficient |
| SPDX `text/GPL-3.0-or-later.txt` (spdx/license-list-data, main) | Sections 1 and 6(b)–6(d) |
| developer.android.com: broadcasts; broadcast exceptions; package visibility | The implicit-broadcast limit "unless the broadcast is sent specifically to them"; visibility "also affects explicit interactions … such as starting another app's service" |
| Could not be read | www.gnu.org and support.benchmarks.ul.com (refused by the network); vulkan.gpuinfo.org not tried |
