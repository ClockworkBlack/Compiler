# Report 13 (Claude): three measurement gaps: error bars, the CPU's share of the heat, and reading the GPU clock

Author: Claude (Anthropic), 4 December 2026. The request was expert-level knowledge on three subjects the earlier heat and frame-rate work left out, written in the repository's research chain so it can be merged as it stands:

- error bars on derived numbers;
- the CPU side of the heat budget;
- other ways to read the GPU clock, such as Perfetto, which was never tried.

Status: **nothing in this folder was run on the phone.** It is reading (the phone's 1 December log, Android 16's source, Qualcomm's and Samsung's published kernel source for the same chip, Perfetto's source, the measurement literature) plus recalculation. Every command below is untested on the Fold 7. Labels are the FPS research ones: **[F7]**, **[F7-other]**, **[8E]**, **[other]**, **[doc]**, **[vendor]**, **[report]**, **[inferred]**, **[lead]**.

How it was made, in the chain the repository already uses ([MERGE.md](MERGE.md) describes the chain and has the lines to paste):

1. One researcher per subject wrote a note with every claim, its source and date ([notes/](notes/README.md): 166 claims).
2. A second, independent reader re-opened the source of each note's 12 decisive claims, re-ran the arithmetic and tried to refute them ([notes/verification/](notes/verification/README.md)): 27 confirmed, 9 corrected, none refuted.
3. The corrected statements are listed in [claims-ledger.md](claims-ledger.md), and this page is written from them. Where a note and its fact-check disagree, the fact-check is right.

## 1. Bottom line

1. **The GPU clock can very probably be read for every app, with no root, through Perfetto.** Android 16 opens the kernel's `power/gpu_frequency` event to adb on retail builds **[doc]**, and Qualcomm's driver for this chip sends it at every clock change (read in the Galaxy S25+ kernel source, not the Fold 7's) **[doc]**. It does not depend on the app, so it would cover GameNative and Dolphin, which have no clock log of their own. A 20-second test decides it (section 4).
2. **That event gives the clock now, not the heat cap.** The cap has to come from the driver's own files. Banana Native reads two of them on this phone **[F7]**. adb cannot read the clock file: `f7 doctor` found `gpuclk` unreadable on 2 Dec (chain D11.12) and read it as Permission denied on 3 Dec, while `max_pwrlevel` and `thermal_pwrlevel` (both 0) were readable **[F7]** (`chain-inbox/2026-12-04-fold7-runs/data.md`, RD4). The kit's line "this firmware does not let adb read the GPU clock" comes from that live read (`kit/f7kit/doctor.py`), not from a test fixture.
3. **Perfetto was ruled out once, for a different job.** FPS report 07 calls it "not usable for these games". That is true only of its frame-timing source. Its clock, heat and battery sources work for any app.
4. **Report 12's "about 20 fps at full clock" is a lead, not a result.** The log's own check does not hold: the eleven heavy five-second windows marked 160 MHz read 210–305 ms and those marked 222 MHz read 209–346 ms **[F7]**. The clock in each line is one reading at the end of the window. The honest outer bound is 28–64 ms at 1,200 MHz (16–36 fps); if the clock label is simply one window late it is 38–47 ms, which is still 20 fps. So 20 is the likelier answer, and 30 is not excluded **[inferred]**.
5. **The strict floor test is harder than it reads.** "No minute over 1 % late" passes reliably only when the true late share is about 0.5 % or less: at 0.6 % a 30-minute run fails by chance about one time in three **[inferred]**. In Banana Native one step-up (about 30 frames) fails a minute on its own, so count late events as well as late frames.
6. **Three runs per arm cannot decide an A/B.** The smallest possible p-value is 0.10. Four per arm (0.029) or six pairs (0.031) can **[doc]**. The kit's `compare()` names a false winner between identical setups in about 7 % of trials at 3 % run scatter and 21 % at 5 % **[inferred]**; under a cap the weak point is the 1 % low, which can only read 30, 24 or 20.
7. **The CPU is roughly a third of the heat in a capped game, and nobody has measured it on this chip in a game.** The only rail-level split found is Google's study of a 30 fps game on a Pixel: CPU 43 % of 3.2 W, GPU 11 % **[other]**. For Ocarina outdoors at a 20 cap the estimate is about 1.0–1.8 W of CPU in a 3.3–5.7 W total **[inferred]**. Every per-core watt figure rests on one tuner's unlabelled table for the standard chip **[report]**.
8. **The CPU is a second limit on the frame rate, as report 12 already said, and now it has numbers.** In the 23:30 log the runner's two frame threads needed 43–48 ms and 48–63 ms of core time a frame with both clusters capped near 2.0 GHz **[F7]**. They run as a pipeline, so the slower one bounds that scene at about 16–21 fps whatever the GPU does. The phone was at thermal status 4, swapping and compiling, so a cool phone may do better. GPU cuts alone will not reach 30 there.
9. **The compile thread is the clearest CPU lever**: about 0.45–0.85 W while it runs, a tenth to a fifth of a 4 W budget **[inferred]**. Finishing compiles before play is already step D of report 12.
10. **Moving threads off the prime cores is an experiment, not a saving.** A prime core costs about twice a performance core at the same clock **[inferred]**, but it is a different, wider design and may be up to about 1.4 times as fast per clock **[lead]**. Only an A/B on the phone decides it.

## 2. Error bars: what to change in how numbers are stated

The full working, with sixteen of the repository's own numbers recalculated, is table A of [notes/gap-error-bars.md](notes/gap-error-bars.md); the checked versions are in its [fact-check](notes/verification/gap-error-bars.verify.md).

| Number in the reports | Where | What it should say | Why |
|---|---|---|---|
| "Scaled to full clock that is about 40 ms, about 20 fps"; "both clock steps give the same figure, which is the log's own check" | Report 12, `01-log-analysis.md` section 5 and README section 2 | Outer bound 28–64 ms (16–36 fps); 38–47 ms if the clock label lags one window. A lead | The check used 5 of the 7 windows marked 160 MHz and 2 of the 4 marked 222 MHz. The eleven windows are two camera views (about 2,400 draws against 2,667–3,134), and the last four came after the phone was unfolded. No source supports "time goes exactly with 1/clock" over a 5.4–7.5 times step **[F7]**, **[inferred]** |
| 3.6 W (3.3–3.8) from 7 % of battery in 20 minutes | Report 12, `07-power-budget.md` section 1 | 3.6 W, bounds 3.1–4.1 | A difference of two whole-percent readings is good to ±1 point, not ±0.5 (a Galaxy S25 Ultra reading, as in the report) **[inferred]** |
| "2 % per 5 minutes" as a watt cross-check | FPS 02 section 1.7; `gap-power-budget.md` | Use the percent drop over the whole 30 minutes | Over 5 minutes the check is good to ±50 %, so it cannot tell 2 W from 6 W; over 30 minutes ±9 % **[inferred]** |
| "A cool phone must run it at about 58 fps uncapped"; "58–66" | FPS 02 bottom line and section 2 | Keep 58–66 as the cautious target. The median of the ten stress runs is 52 % (47–64 %), so break-even is 47–64 fps | The ten runs are different phones, rooms and tests, not one population. 58–66 is the safe half of the range, which the report's own table shows; label it a target **[inferred]** |
| Outdoors "borderline to 1.6 times over" a 3–4 W budget | Report 12, `07-power-budget.md` section 4 | Right against 3.5 W. Say also that the verdict turns on the budget: against FPS 02's 3–6 W the same need fits about half the time | The two reports use different budgets and neither is measured **[inferred]** |
| "0.1 of headroom is about 3 °C"; skin temperatures of 49.8, 48.9 and 46.5 °C | Report 12, `01-log-analysis.md` section 7 | The scale is confirmed (30 degrees between 0 and 1 in Android 16's source). Keep differences; drop absolute temperatures | Android lets a maker report a temperature that "doesn't have to be the actual temperature" **[doc]**, and the thresholds used were a Galaxy S25 Ultra's |
| "Two passing runs" as proof of a floor | FPS 07 section 1 | Two passes of two only bound the share of bad sessions below 78 % | Small-sample bound **[inferred]** |
| "Three runs per arm" | FPS 07 section 5 | Four per arm, alternated A B B A, or six pairs | Smallest possible p-value **[doc]** |

Rules for new text and for the kit (the full list is the note's Levers table):

- Print **n and the unit** beside every figure: frames, minutes, or sessions. Frames in one session are not independent; sessions are the top unit.
- A **min-to-max of sightings is not a bound**. Write "seen: 443–967 MHz (2 sessions)".
- **Two digits at most** on anything uncertain (the GUM's rule, section 7.2.6) **[doc]**.
- A number carried from **another device keeps its device label and gets no ± of its own**. Same-model phones differed by 10–12 % in one 2019 study on other chips **[other]**.
- In the kit: add a Wilson interval and a late-event count to `floor_test()`; drop `low1_fps` from `compare()` and `repeatability()` under a cap; refuse to print "wins" below four runs per arm. *Done 5 Dec 2026 (`kit/f7kit/stats.py`; chain D21.13).*

## 3. The CPU side of the heat budget

Detail: [notes/gap-cpu-heat-budget.md](notes/gap-cpu-heat-budget.md) and its [fact-check](notes/verification/gap-cpu-heat-budget.verify.md).

**What one busy core costs (estimates, not measurements).** Divided out of one tuner's whole-phone table for the standard Snapdragon 8 Elite, which names no phone, load or meter **[report]**, **[inferred]**:

| Core | Near 2.0 GHz | Higher |
|---|---|---|
| Performance (CPUs 0–5) | about 0.45 W | about 1.0 W at 2.9 GHz; 1.5 W or more at 3.3 GHz |
| Prime (CPUs 6–7) | about 0.85 W | about 4.5 W at 4.1 GHz; a single-core benchmark at top clock is reported at 6–7.6 W, measurement point unknown **[8E]** |

Power climbs faster than the clock (about the 2.3rd power in that table), so the ceiling near 2.0 GHz that Samsung appears to hold for the app is itself the largest CPU heat saving. Whether that ceiling exists on a cool Fold 7 is still unread (reading 2 below).

**The split for a capped game (all [inferred]).**

| Case | CPU | Share | Rests on |
|---|---|---|---|
| Ocarina, menus and light scenes, 30 cap | small; the frame threads use about a tenth of one core in menus | under a tenth | the 23:30 log **[F7]**, hot session |
| Ocarina outdoors, 20 cap, ceiling near 2 GHz | about 1.0–1.8 W of 3.3–5.7 W | about a third | the log's thread times **[F7]** times the table above. The log's encoder thread needed 52.5 ms a frame, more than a 50 ms frame allows, so 20 fps is not shown to be reachable in that scene |
| Compile thread while it runs | adds 0.45–0.85 W | 11–21 % of a 4 W budget | one thread at the ceiling |
| GTA V, 30 cap | about 1.0–1.7 W near 2 GHz; 1.6–3.3 W with free clocks | 28–59 % | an AYN Thor profile (Snapdragon 8 Gen 2) with unrecorded clocks **[other]**: the weakest row |

**What adb can read without root on Android 16 [doc], each untested on the Fold 7:** the clock ceilings and time at each clock step for both clusters, every thread's CPU time and last core for any app, `dumpsys batterystats --power-profile`, `--cpu` and `--measured-energy`, `dumpsys powerstats`, and `dumpsys performance_hint` (CPU and GPU headroom support). No measured CPU rail is expected: Android's interface has a CPU-cluster energy type and no GPU type, and measured rails are documented only for Pixel 6 and later.

**Levers, in order of expected saving:**

1. Finish the pipeline compiles before play (report 12, step D).
2. Cap from the first minute, menus and loading included.
3. As an A/B only: keep busy threads off the prime cores (`DM_VK_AFF_ALL=63` in Banana Native's Extra environment; GameNative's Processor Affinity). It may save about 0.4 W a thread and cost anywhere from 6 % to about 30 % of that thread's speed.
4. Leave boost modes off.

**Readings to take once, cool** (the note's section "Readings to take once, on a cool phone" has all eight, with what each decides). The three that matter first:

```sh
# 1. Core map and steps (closes "the cpufreq core numbering" in STATE.md)
adb shell 'for p in /sys/devices/system/cpu/cpufreq/policy*; do echo "$p cpus=$(cat $p/related_cpus) hw=$(cat $p/cpuinfo_max_freq) max=$(cat $p/scaling_max_freq)"; done'

# 2. Is there a 2.0 GHz ceiling on a cool phone? Run idle, then 30 s after the game is in front
adb shell 'cat /sys/devices/system/cpu/cpufreq/policy*/scaling_max_freq; dumpsys thermalservice | grep -m 1 "Thermal Status"'

# 3. Does the phone report any measured energy, or headroom?
adb shell 'dumpsys batterystats --measured-energy | head -n 20; dumpsys performance_hint | grep -i headroom'
```

In reading 2, `1996800` and `1958400` at thermal status 0 with Banana Native in front would confirm the policy ceiling; full values would overturn it. Nobody has read it with GameNative in front.

## 4. Reading the GPU clock

Detail, the full 30-minute trace config and the SQL: [notes/gap-gpu-clock-readers.md](notes/gap-gpu-clock-readers.md) and its [fact-check](notes/verification/gap-gpu-clock-readers.verify.md).

| Method | Gives | Needs | Will it work here | 
|---|---|---|---|
| Perfetto, `power/gpu_frequency` | The clock now, at every change, for any app. 0 while the GPU sleeps | adb; no root, no debuggable app | Probably. Android 16 opens it to adb **[doc]** and the S25+ driver source sends it **[doc]**. Perfetto's maintainers only guarantee such events on Pixels, and one older Qualcomm phone lacked it, so test first |
| The driver's files (`gpuclk`, `max_gpuclk`, `thermal_pwrlevel`, `gpubusy`) | Clock, cap, busy share | adb | Unknown. Banana Native, an ordinary app, reads the first two on this phone **[F7]**, so Samsung's rules are wider than Qualcomm's reference for apps. adb is a separate user: `f7 doctor` got Permission denied on `gpuclk` (2 and 3 Dec) but read `max_pwrlevel` and `thermal_pwrlevel` (0 and 0, 3 Dec) **[F7]** (chain D11.12; `chain-inbox/2026-12-04-fold7-runs/data.md`, RD4); `max_gpuclk` and `gpubusy` untried |
| `/sys/kernel/gpu/gpu_clock`, `gpu_max_clock` | Clock and cap in MHz | adb | Unknown |
| `dumpsys thermalservice`, cooling devices | A level number, not MHz | adb | May show nothing: on a Galaxy S25 the cooling devices read 0 while the GPU was capped **[8E]** |
| A logging patch in the GameNative F7 build | Clock and cap in GameNative's own file | a fifth patch | Likely, since Banana Native F7 (target SDK 35) already reads both files **[F7]** |
| Android GPU Inspector, Perfetto `gpu.counters` | GPU counters | a debuggable app; AGI's device list stops at the Galaxy S21 | No |
| `getGpuHeadroom` (Android 16) | A 0–100 figure, not MHz; may be unsupported | an app | Not a clock |
| Snapdragon Profiler | — | — | Not established: Qualcomm's current pages cover only its Linux boards **[lead]** |

**The five-minute probe.** Cool phone, unplugged, wireless debugging. Stop as soon as one step gives the clock.

```sh
# 1. Does the kernel have the event? Expect a format with "state" and "gpu_id"
adb shell 'cat /sys/kernel/tracing/events/power/gpu_frequency/format'

# 2. 20-second trace, then pull it
adb shell perfetto -o /data/misc/perfetto-traces/probe.pftrace -t 20s power/gpu_frequency power/cpu_frequency power/clock_set_rate thermal/cdev_update
adb pull /data/misc/perfetto-traces/probe.pftrace .

# 3. The driver's files, by both paths (the short path may be refused where the real one is not)
adb shell 'cd /sys/class/kgsl/kgsl-3d0 && for f in gpuclk max_gpuclk gpubusy thermal_pwrlevel; do echo "== $f"; cat $f 2>&1; done'
adb shell 'for d in /sys/devices/platform/soc/*kgsl-3d0/kgsl/kgsl-3d0; do for f in gpubusy gpu_model gpuclk max_gpuclk thermal_pwrlevel; do echo "== $d/$f"; cat $d/$f 2>&1; done; done'
adb shell 'for f in /sys/kernel/gpu/*; do echo "== $f"; cat $f 2>&1; done'

# 4. The heat thresholds and cooling devices (also closes open item 1 in STATE.md)
adb shell dumpsys thermalservice > thermalservice-cool.txt
```

Open `probe.pftrace` at ui.perfetto.dev (the file stays in the browser). In the **GPU** group look for a track whose name ends in "Frequency". If it moves when a game runs, the method works for every app. A message about `kgsl/…` events being refused is expected and harmless. Do not add `kgsl/kgsl_gpu_frequency` to any trace config: Perfetto would write it into the same counter in a different unit.

What each outcome means:

- **Step 2 shows the track:** build an `f7 trace` wrapper around the note's recipe A and run it beside `f7 bench`. GameNative and Dolphin sessions then carry the GPU clock.
- **Step 3 prints numbers:** the kit's existing GPU columns work as they are, and `max_gpuclk` is the cap.
- **Neither:** the GameNative F7 logging patch is the route, and the cap for other apps has to be inferred from the clock under full load.

## 5. What this changes

Not applied to the older reports by this study; [MERGE.md](MERGE.md) lists each edit.

| Earlier position | Where | Now |
|---|---|---|
| The log's two clock steps give the same full-clock time, about 40 ms, about 20 fps | Report 12 | A lead: 28–64 ms outer bound, 38–47 ms if the clock label lags. 30 fps is not excluded |
| Perfetto is not usable for these games | FPS 07 section 2; `cross-pacing-measurement.md` | Only its frame-timing source is not. Its GPU clock, CPU clock, heat and battery sources are, and were never tried |
| This firmware does not let adb read the GPU clock | `kit/README.md`, `kit/f7kit/bench.py` | True for the clock file: `f7 doctor` read `gpuclk` as unreadable on 2 Dec and Permission denied on 3 Dec **[F7]**; the cap step (`thermal_pwrlevel`) was readable (chain D11.12; `chain-inbox/2026-12-04-fold7-runs/data.md`, RD4). The kit also reads `gpu_busy_percentage`; the file to try is `gpubusy` |
| For GameNative and Dolphin the GPU clock is invisible | implied throughout | Very probably readable through Perfetto; the cap is the open part |
| Replay and encoder threads use little CPU | Report 12, evidence L4 | True at the 3–5 fps of the hot session. At 20 fps the same per-frame cost is about two full cores |
| `DM_VK_AFF_ALL=63` is a late A/B | Report 12, proof plan item K | Worth an early A/B after run A, as an experiment with an unknown sign |
| The strict floor is "at most 1 % late in every minute" | FPS 07 | Unchanged as a rule; say that it passes reliably only at about 0.5 % |
| Three runs per arm | FPS 07 section 5 | Four per arm or six pairs |

## 6. Limits

- Nothing was run on the phone, and no trace or SQL was executed anywhere.
- Qualcomm's own site and its source host could not be reached; its kernel and policy code were read in public mirrors (a Galaxy S25+ kernel tree and LineageOS's copy of the SM8750 reference policy). Samsung's policy for the Fold 7 is unread.
- The Fold 7's own kernel source was not read; "the driver sends the event" comes from the S25+ tree.
- Geekerwan's per-core power curves exist only as chart images and could not be read, so no measured per-core watts for this chip are in the folder.
- The simulations assume normal run-to-run scatter of 3–5 %; the scatter of a capped game on the Fold 7 is unmeasured.
- Only the 36 decisive claims were fact-checked. The other 130 keep their researcher's grade.

## 7. Files in this folder

| File | What |
|---|---|
| [notes/gap-error-bars.md](notes/gap-error-bars.md) | 56 claims: combining uncertainties, clock scaling, frame-time statistics, small A/B runs, gauge and headroom resolution, how to state a number |
| [notes/gap-cpu-heat-budget.md](notes/gap-cpu-heat-budget.md) | 58 claims: watts per core, the split in games, what adb can read, Samsung's limits, worked estimates, eight readings |
| [notes/gap-gpu-clock-readers.md](notes/gap-gpu-clock-readers.md) | 52 claims: the trace event, the driver's files and who may read them, other tools, the 30-minute trace config, SQL, the probe |
| [notes/verification/](notes/verification/README.md) | The three fact-check files |
| [claims-ledger.md](claims-ledger.md) | The 36 checked claims as they stand |
| [MERGE.md](MERGE.md) | How the chain works, and the lines to paste when merging |
