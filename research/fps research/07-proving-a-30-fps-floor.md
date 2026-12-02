# FPS research 07: Proving a 30 fps floor: definition, tools, protocol and the order of experiments

> Compiled on 2 December 2026 for a Samsung Galaxy Z Fold 7, US unlocked SM-F966U1 (Snapdragon 8 Elite for Galaxy, Adreno 830, 12 or 16 GB, One UI 9 / Android 17, no root, bare phone). It covers how to show that a game holds at least 30 fps for 20–30 minutes: the test, the tools, the gaps in the repository's kit, the day-one reads, the run protocol and the order of experiments, for *Ocarina of Time* (Switch 2) in Banana Native and GTA V in GameNative. This study measured nothing on a Fold 7, and nobody has published either game's frame rate on one.
> Labels: **[F7]** measured on a Fold 7 · **[8E]** measured on another Snapdragon 8 Elite / Adreno 830 device · **[other]** measured on other hardware · **[doc]** source, release notes or official documentation · **[vendor]** vendor statement · **[report]** user report · **[inferred]** reasoning from sourced facts · **[lead]** unverified.

## Bottom line

- **Measure first.** Every expectation for this phone is carried over from other devices. The plan in [report 01](01-action-plan.md) depends on the runs described here.
- **Use a late-frame test, not an average.** A frame is late when its interval is over 37.5 ms. Strict: at most 1% late in every minute of minutes 2–30. Practical: at most 5% late overall and 10% in any minute. Both: no step-down event, frame generation off. The thresholds are this study's proposal [inferred].
- **Do not trust the kit's PASS yet.** By its code it passes a 30-cap run in which 49% of the frames last 50 ms [inferred], and `f7 bench --manifest gtav-legacy` judges against 40 [doc]. Until the changes in section 3 are made, pass `--target 30 --minutes 30 --cool-to <start temperature>` and read the per-minute data by hand.
- **Take two frame sources per run:** SurfaceFlinger and the app's own log.
- **Measure unplugged, over wireless debugging.** A USB cable charges the phone, and the kit's watt figure cannot tell charging from discharging [doc].
- **Read the phone before any A/B** (section 4). The clock ceilings in the first two minutes, the refresh mode under each game, the memory limiter and the battery-current unit can each change the plan.
- **Run 30 minutes for a verdict.** Ten minutes, the kit's default, is too short: a bare Galaxy S25 Edge, running the game in another runner, held 30 fps for 9 minutes and then declined [8E], and a 12 GB AYN Odin 2 was killed at 15.5–20.5 minutes [other].
- **Order of work:** repeatability, clamp test, calibration run; then GTA V at a 30 cap against 40 and Ocarina's distance settings; then a cooler or a second runner (section 6).
- **Classify a failed run before changing a setting** (section 7).

## 1. The definition

A cap turns frame time into steps. On the 120 Hz panel a frame lasts a whole number of 8.33 ms refreshes, so the screen shows 30, 24 or 20 fps and never "28" [inferred]. [Report 05](05-frame-pacing-frame-generation-upscaling.md), section 1, has the arithmetic. A frame is below the floor when its interval is over 37.5 ms: 33.3 ms plus half a refresh [inferred].

**The two tests.** Measure the game's own SurfaceFlinger layer, present to present, with frame generation off. Judge minutes 2 to 30, leave out the first 60 s, and count gaps over 1 s (loads, pauses) apart. The method is Google's [doc]; no source defines the thresholds [inferred].

| | Strict ("locked 30") | Practical ("holds 30") |
|---|---|---|
| Late frames (over 37.5 ms) | at most 1% in every minute | at most 5% overall and 10% in any minute |
| Tail | P99.9 at most 50 ms; no frame over 100 ms outside loads | P99 at most 50 ms; at most 2 frames over 66.7 ms a minute on average |
| Median | 33.3 ± 0.5 ms in every minute | at least 29 fps in every minute |
| End against start | on-pace share of minutes 26–30 within 1 point of minutes 2–6 | time in late frames at most 10% of play time |
| Step-down events | none | none |

A run is void, not failed, when frames were lost between polls, a kill ended it, external power was connected or the start temperature was missed. For scale: the best published 15-minute run on a bare same-chip Samsung phone (Galaxy S25 Edge, a development build of DroidPlay Core at Render scale 50%, 18 November 2026) had 0.1% of frames over 50 ms and a P99 of 37.8 ms [8E]. By those two figures it is a practical pass at the edge of the strict line [inferred].

**Why an average or a median cannot prove it**

- Under a cap the average can only fall, and it falls slowly: 29.3–29.6 fps with 5% of frames late, 26.7–28.2 fps with 25% late [inferred] (the weighted mean of 33.3 ms with 41.7 or 50 ms).
- The median does not move until half the frames are late. A run with 49% of its frames at 50 ms has a median of 30.0 fps and an average of 24.1 fps [inferred].
- A whole-run figure hides when the frames were lost. Android vitals uses the right data but calls a session slow at 30 FPS only when more than 25% of frames exceed 34 ms [doc]. "1% low" has no single definition [doc]; the kit's is 1000 divided by the 99th-percentile interval.

**How the definition changes with the limiter**

| Case | On time | First late slot | What changes |
|---|---|---|---|
| GameNative, **FPS limiter** 30, panel at 120 Hz | 33.3 ms | 41.7 ms (24 fps) | The reference case. Step-down event: a cap-down line under the `PowerTuner` logcat tag; with **Automatic FPS reduction** on, the rung below 30 is 23 [doc] |
| GameNative, **FPS limiter** 40, panel at 120 Hz | 25.0 ms | 33.3 ms, still a 30 fps frame; then 41.7 ms | The 37.5 ms line stays; the median row moves to 25.0 ms. Report pacing apart, as the share of frames at 25.0 ± 4.2 ms. A ladder step from 40 to 30 is not a failure; a step to 20 is. At 60 Hz the case does not exist: 40 alternates 16.7 and 33.3 ms [inferred] |
| Banana Native, **Frame rate cap** 30 | 33.3 ms (hold 2) | 50.0 ms (hold 3, 20 fps) | Ocarina runs at 60, 30 or 20 fps only; 45 and 40 run at 30 [doc]. Step-down event: a `frame step: hold 2 → 3` line. The hold returns only after 30 frames within about 31.7 ms, a rule not yet run on Android [doc]. So a step-up costs at least about 30 frames at 50 ms, about 1.7% of that minute [inferred] (30 of about 1,785), and the strict test amounts to "no step-up" |

Other games: Banana Native gives the same cap list (60 / 45 / 40 / 30 / 20) to its other games whose speed follows the frame rate, such as Donkey Kong Bananza and Splatoon Raiders [doc]. GameNative's limiter, a gate on the display's vblank grid under Gamescope, belongs to the app [doc], so its two rows should hold for any PC game in it [inferred].

## 2. Tools without root

[Report 05](05-frame-pacing-frame-generation-upscaling.md), section 7, says what each counter does with frame generation on. For a floor test:

| Source | What it counts | Blind spots |
|---|---|---|
| `dumpsys SurfaceFlinger --latency <layer>` | The last 127 presents of one layer: desired present, actual present, frame ready [doc]. The time series, and the kit's method | Every presented image, generated ones included. The ring holds 4.2 s at 30 fps but 1.06 s at 120 presented fps [doc]. Under Gamescope the layer is the compositor's surface and may repeat a frame [inferred] |
| `dumpsys SurfaceFlinger --timestats` | Per layer: `totalFrames`, `averageFPS` and a `presentToPresent` histogram (1 ms buckets to 34 ms, 2 ms to 50, 4 ms to 150, 50 ms to 1000). Google's documented way to count slow frames [doc] | Cumulative: dump every 5 minutes and subtract. Its bucket edges do not sit on 37.5 ms, so it is a cross-check, not the verdict [inferred]. Nothing was found about it on One UI |
| Banana Native overlay and log | Game frames, not generated ones. Log: `frame step:` hold changes and probes; a `[vk] pace` line every 5,000 ms with interval shares, GPU busy p50/p90, draws, GPU clock now / cap, thermal status and headroom, window rate and panel refresh; `memory maps: N of 65530` [doc] | The project marks `[vk] pace` "diagnostic, not phone-checked". Share the log from a game's ⋯ button › **Share log** |
| GameNative logcat and run file | `PowerTuner` lines for cap changes. A per-run file `.gamenative/runs/<time>.json` (newest 30 kept) with `frame_p50_ms`, `frame_p99_ms`, `fps_cap_configured`, `thermal_transitions`, `time_to_throttle_s` [doc] | Under Gamescope the counter includes generated frames; launcher, menu and loading frames are not separated; whether the app can export the file was not read [doc] |
| GTA V's built-in benchmark | Five scripted passes with frame times, started by `-benchmark -benchmarkFrameTimes` in `commandline.txt` next to `GTA5.exe`. One author judges pass 4 only: 117 s of driving, 4,000–4,500 frames [doc] | A cold test of about three minutes. On an AYN Thor identical runs differed by up to 10%, 3 of 11 fell to 24–27 fps, and the file's figure read about 10% above frames ÷ time [other]. On a Xiaomi 17T Pro scripted driving ran at about 0.7–0.8 of the benchmark figure [other] |

Not usable for these games: `dumpsys gfxinfo` (HWUI frames only [inferred]); Perfetto FrameTimeline ("SurfaceViews are currently not supported") [doc]; Android GPU Inspector (needs a debuggable app) [doc].

```sh
adb shell dumpsys SurfaceFlinger --timestats -clear -enable
adb shell dumpsys SurfaceFlinger --timestats -dump > timestats-05.txt   # every 5 minutes and at the end
adb shell dumpsys SurfaceFlinger --timestats -disable
```

## 3. The kit today

Read from the code on 2 December 2026: [`bench.py`](../../kit/f7kit/bench.py), [`stats.py`](../../kit/f7kit/stats.py), [`thermal.py`](../../kit/f7kit/thermal.py), [`doctor.py`](../../kit/f7kit/doctor.py) and `cli.py`. This study does not edit the kit.

**What `f7 bench` records.** Frame intervals from `--latency`, polled once a second; intervals over 1 s are gaps. Every 5 s: temperatures and thermal status from `dumpsys thermalservice`, `dumpsys battery`, `scaling_cur_freq` per cpufreq policy, `gpuclk`, `gpu_busy_percentage` and battery `current_now` × `voltage_now`. From logcat: crashes, kills, memory-map, thermal and cap-change lines.

**How the verdict is computed.** `stats.verdict()` fails a run only when there are no frames, the whole-run median is under the target minus 1, the 1% low is under half the median, or a crash, ANR, kill or device-lost event concerns the game. The thermal rule adds a sentence and never turns PASS into FAIL. The per-minute table (median and 1% low) and the sustained ratio (last fifth over first fifth) are not judged.

| # | Gap | What the code does, and why it falls short | Change to make |
|---|---|---|---|
| 1 | Pass rule | `stats.py` `verdict()` passes on median ≥ target − 1 and 1% low ≥ half the median. A 30-cap run with 49% of its frames at 50 ms passes: median 30.0 fps, 1% low 20 ≥ 15 [inferred] (worked from the code) | `stats.py`: add the late-frame share, P99.9 and counts over 66.7 and 100 ms to `frame_stats()` and `per_minute()`; make `verdict()` return strict, practical, fail or void over minutes 2 to the end; void under 20 minutes or with overruns |
| 2 | Default target and length | `cli.py` `_bench_from_args()` takes `--target`, else the manifest's `user_cap`: 40 for `gtav-legacy`, 30 for `oot-switch2`. With `--package` alone there is no median test. `--minutes` defaults to 10. No code reads the manifests' `targets` blocks. So GTA V is judged against 40, and a default run ends before the declines named in the bottom line | `cli.py`: add `--floor`, taken by default from the manifest's `targets` block; keep the cap for pacing; 30 minutes for a verdict. [`gtav-legacy.json`](../../kit/manifests/gtav-legacy.json): `user_cap` 30, `adaptive_cap` false, swap the `cap` test's arms, drop "VSync Half locks 30 fps". [`oot-switch2.json`](../../kit/manifests/oot-switch2.json): `valid_caps` 60 / 30 / 20, the project's home, the `gpu-clock` note; **Draw distance** is not part of **Recommended** |
| 3 | Thermal rule | `bench.py` `summarise_dir()` sets `gpu_fail` when mean `gpuclk` at minutes 19–21 is under half of the first 60 s, as a note only. It reads the current clock, not the ceiling: in GTA V on an AYN Thor the governor sat at 220–475 MHz because the GPU was 40–60% busy [other]. Minute 1 is no clean reference once a clamp or throttling starts inside it. There is no CPU counterpart, and the rule is silent when kgsl is unreadable | `bench.py`: report the time to the first ceiling drop, the ceilings at minutes 2, 10, 20 and 30 as a share of the hardware maximum, and thermal-status changes with times; classify as in section 7 |
| 4 | Charging over USB | [`README.md`](../../kit/README.md) (lines 45, 142) and `cli.py` `cmd_repeat()` say USB, not Wi-Fi; `bench` waits for no start temperature (`--cool-to 0`). A USB cable charges the phone: extra heat, and a watt figure that is only the battery's net current [doc] | `README.md`, `cli.py`: wireless debugging with the cable out for any run whose heat or watts matter; no floor verdict when a sample shows external power; require `--cool-to` |
| 5 | Sign of the power reading | `thermal.py` `power_watts()` takes `abs(current_now)` and guesses the unit by size (under 20,000 = mA). `bench.py` logs `charging` but averages every sample into `power_w_avg` and `fps_per_watt`, and drops the parsed `usb_powered`. A plugged-in run prints a plausible wrong number | `thermal.py`: keep the sign; take the unit from one day-one read. `bench.py`: store the power-source flags, average unplugged samples only, add means for minutes 2–5 and 20–30 and a check against the battery percentage |
| 6 | Clamp diagnostics | `SAMPLE_SCRIPT` reads `scaling_cur_freq` and `gpuclk` every 5 s; `doctor.py` reads `max_pwrlevel` once and game mode for `app.gamenative` only. A policy clamp shows in the ceilings during the first two minutes, in the perf-lock holders and in `sys.siop.level`; none is logged | `bench.py`: add `scaling_max_freq`, the kgsl ceiling nodes and `sys.siop.level`, every 1 s for the first 120 s; snapshot `dumpsys vendor.perfservice`, `dumpsys power` and `dumpsys performance_hint` at 60 s. `doctor.py`: the reads of section 4 |
| 7 | Step events and the A/B metric | `fps_cap` lines are counted, not judged. Banana Native's `frame step:` lines sit in the app's own log, which the kit does not read. `cmd_ab()` compares median fps, 1% low, frame-time deviation and on-pace share with a 5% rule, and `repeatability()` uses median fps and 1% low. Under a cap both medians read the cap, and 99% against 95% on pace counts as "no clear difference" [inferred] (worked from the code) | `stats.py`, `cli.py` `cmd_ab()`: decide on late-frame share, step count and minutes to the first step. `bench.py`: accept the shared Banana Native log and GameNative's run file and count their events |
| 8 | Second source, refresh, memory | No timestats. A refresh mismatch warns once. `dumpsys meminfo` runs at start and end only, and a kill is seen only in logcat | `bench.py`: timestats clear, dump every 5 minutes, disable; log the refresh period per poll and `MemAvailable` per sample; `dumpsys activity exit-info <package>` at the end |

## 4. Day-one reads

No read-out of this phone is committed to the repository. Take these once, before any run, and again after a firmware update. [Report 01](01-action-plan.md), section 1, lists the same core reads. The child-process switch that GameNative needs, and why the kit's doctor can misreport it, are in [report 06](06-memory-and-platform-stability.md).

| # | Read | Command | The answer decides |
|---|---|---|---|
| 1 | Identity, RAM tier, CPU policies, thresholds | `python3 kit/f7.py doctor` | the 12 GB or 16 GB path ([report 06](06-memory-and-platform-stability.md)); whether adb can read the GPU clock; the skin SEVERE threshold behind the kit's headroom column, unknown for this phone |
| 2 | Android base and memory limiter | `adb shell getprop ro.build.id`; `adb shell am memory-limiter status` | `CP2A.260605.016` is the first Android 17 release; a `CP4A` id is the QPR2 line, with other limiter numbers. The second command prints "disabled" or the limits [doc] |
| 3 | Stock GPU driver | Banana Native › Settings › **Readiness check** › **Copy report**; the `[vk] driver` line of the game's log | Expected `0x80320040` (Qualcomm 512.800.64), as a carrier SM-F966U reported on 15 November 2026 [F7]; that the unlocked model matches is [inferred]. A picked custom driver can fall back silently: no driver A/B counts without the log line |
| 4 | Layer and refresh mode under each game | `adb shell dumpsys SurfaceFlinger --list`; `adb shell dumpsys SurfaceFlinger --latency "<layer>" \| head -n 1`; `adb shell getprop ro.surface_flinger.game_default_frame_rate_override` | The first `--latency` line is the refresh period in ns: 8,333,333 is 120 Hz. Android 15 and later hold game-category apps at 60 Hz unless the app asks for more [doc]; One UI 9 is untested. At 60 Hz there is no 40-cap experiment. At a 30 cap the layer must read 30.0 and match the app's own counter |
| 5 | Game category | `adb shell cmd game list-modes <package>`, for each app | whether Android's own cap (`adb shell cmd game set --fps 30 <package>`, undone by `cmd game reset <package>`) can serve as a second limiter [doc]; untested on One UI 9 |
| 6 | Clock ceilings, first two minutes from cool | the loop in [report 02](02-fold-7-heat-power-and-samsung-limits.md), section 3.3: `scaling_max_freq`, `max_gpuclk`, `sys.siop.level` and thermal status, once a second | experiment 2 in section 6. Any node may be unreadable on One UI 9 |
| 7 | Who holds the clocks | `adb shell dumpsys vendor.perfservice`; `adb shell dumpsys power`; `adb shell dumpsys performance_hint` | Samsung's SSRM (`com.sec.android.sdhms`) among the lock holders, as on a Tab S8 Ultra [other]; a sustained-performance request by the app itself; hint-session support |
| 8 | Battery current: unit, sign, base draw | unplugged, on a pause screen for 5 minutes: `adb shell cat /sys/class/power_supply/battery/current_now`, against the percentage drop | Whether the kit's watts are right: the kernel defines microamps, negative when discharging [doc]; Samsung phones were reported in milliamps [report]. The base draw: about 1.2 W in a 2025 review [inferred] (from a measured runtime); owners reported about twice that after One UI 8.5 [report] |
| 9 | GameNative and GTA V | in the app and in the game | **FPS limiter** is on at 60 by default; **Automatic FPS reduction** and **In-Game Power Control** start off on a Fold 7 [doc]. Note Gamescope or X11, and what "Auto-apply known config" changed. **VSync** Half gives 30 or 60: half of the rate the presentation path runs at [inferred]. After a crash `settings.xml` returns to 800x600 and VSync Half [report] |

## 5. The run protocol

| Item | Rule | Basis |
|---|---|---|
| Start temperature | thermal status 0 and battery at or below 30 °C; the same within 1 °C across a series | The protocol of the only 15-minute runs on a bare same-chip Samsung phone; a warm S25 Edge ran 19.9–20.7 fps where a cool one held about 30 [8E]. Earlier reports named 32, 35 and 45 °C without a reason. No value is justified for this phone |
| Room | measured; within 1 °C across a series; printed with every result | The only Fold 7 data point: 52% stress stability fell to 22% "when the ambient temperatures were higher" [F7] (uncontrolled) |
| Power and cable | unplugged; wireless debugging; 60–90% charge at the start | Section 3, row 4. A nearly empty battery cost about 5 fps on a Xiaomi 17T Pro [other]. At a 30 or 40 cap the 127-frame ring holds 4.2 or 3.2 s, so a 1 s poll over Wi-Fi has slack [inferred] |
| Posture | unfolded, inner screen, no case, the rear glass of the camera half uncovered, the same stand or grip, no fan or cooler | The heat sits in the camera half [F7] (qualitative). Folded against unfolded, a case and a fan are unmeasured: fix them |
| Display and limiters | **Motion smoothness** Adaptive; power saving off; fixed manual brightness; one limiter only | A 40 cap paces evenly only at 120 Hz [inferred]; two limiters settle on the lower rate [doc] |
| App state | frame generation off; no screenshots, recording or pause menu inside the window; caches warm (play the route once on the build and driver under test) | Generated frames count as frames [doc]. Screenshots cost 125–135 ms spikes on Banana Native's Mac route [other]. A menu lowered the GPU cap on an AYN Odin 3 [8E]. First visits run at 1–20 fps until the pipeline cache fills [doc] |
| Ocarina scenes | a standing spot in Kokiri Forest for 15 minutes; then one route from one save: indoors, Kokiri village, Hyrule Field on foot, Castle Town market; on 12 GB add the arrival at Lon Lon Ranch | The scenes with published Adreno 830 numbers ([report 03](03-ocarina-of-time-in-banana-native.md)). The sources do not describe their spots exactly: choose spots once and record them |
| GTA V scenes | the built-in benchmark once, cold, as a reference; then one city driving loop from one save | The only sustained phone record is a scripted 15-minute city route on a Xiaomi 17T Pro, cooling not stated [other]; benchmark and route are different scenes |
| Length and exclusions | 30 minutes for a verdict, 15–20 for an A/B. Leave out the first 60 s, gaps over 1 s, launcher and menus, and the first run after a driver, DXVK or app change | Bottom line; section 1 |
| Repeats | verdict: two passing runs from a cool start on different occasions. A/B: three runs per arm, alternating; one run per arm is a hint | Identical runs differed by up to 10%, and 3 of 11 fell into a slow mode, on an AYN Thor [other]. The kit's rule: more than 5% and more than the spread between runs |
| Early read | mean unplugged power over minutes 2–5 against a budget of about 4 W: up to 3.6 W should last, 3.6–5 W is marginal, above 5 W expect throttling within about 10 minutes. 4 W is about 2% of battery per 5 minutes | An untested rule of thumb [inferred]. Its one support: a Fold 7 held about 4 W through 30 minutes of a 60 fps game [F7]. Replace the budget with the mean of minutes 20–30 of experiment 3 |

```sh
python3 kit/f7.py bench --package <package> --target 30 --minutes 30 --cool-to 30 --label <name>
```

## 6. The order of experiments

GTA V rows assume the Legacy edition and wait until an edition reaches gameplay; the first test of Enhanced and its stop rules are in [report 04](04-gta-v-in-gamenative.md). Rows 1–3 come first because their results change what every later row means.

| # | Question | Arm A | Arm B | Expected size, from the evidence | The result decides |
|---|---|---|---|---|---|
| 1 | Is the scene repeatable? | run 1 | run 2, same setup and start | up to 10% between identical runs on an AYN Thor [other] | whether a later difference under about 10% can be read |
| 2 | Does One UI 9 hold the app's clocks down at any temperature? | game in front, minutes 0–2, cool phone | the same phone with the game closed | Ceilings at about 60% from about 14 s on a Tab S8 Ultra, One UI 8 [other]; GPU near 222 of 1200 MHz on an already warm Galaxy S25, Android 17 [8E]. Five no-root tricks did not move it, on an app version that itself asked for sustained-performance mode | Clamped: cold rates are not the hardware's, and no cap or setting fixes it ([report 02](02-fold-7-heat-power-and-samsung-limits.md)). Not clamped: heat is the limit and the rows below apply |
| 3 | What does this phone sustain? | minutes 2–5 | minutes 20–30 of one heavy run with no effective cap, unplugged | lowest loop 45.4–66.9% of the best in ten 20-loop 3DMark runs on a bare Fold 7, median about 52% [F7]; 3–6 W of whole-phone power [inferred] | The owner's own share and budget: the cold rate a 30 cap needs (about 58 fps at 52% [inferred], from 30 / 0.52) and whether 40 (about 77 fps) deserves a run |
| 4 | GTA V: 30, or 40 with the ladder? | **FPS limiter** 30, **Automatic FPS reduction** off | **FPS limiter** 40, **Automatic FPS reduction** on, panel confirmed at 120 Hz | On a Xiaomi 17T Pro 40 was worse than 30 and than no cap: 23.7 against 2.8 and 5.3 frames over 50 ms per 1,000 [other] (refresh rate and the 40 cap's limiter not stated). On a 120 Hz grid a one-refresh miss at 40 is still 33.3 ms [inferred] | the default cap for GTA V and for other CPU-bound PC games |
| 5 | Ocarina: do the distance settings hold 30 past the first clock steps? | **Recommended**, **Frame rate cap** 30 | plus **Draw distance** Medium; then the five distance switches of [report 03](03-ocarina-of-time-in-banana-native.md), section 5 | Kokiri GPU busy 30.0 to 19.9 ms with all five on a fan-cooled AYN Odin 3 [8E]. Hyrule Field 21.6 to 26.5 fps at Medium on an Adreno 840 phone, heat-affected [other]. The trimmed frame holds 30 only above a GPU cap of about 650 MHz [inferred] (19.9 ms × 1050 / 33.3) | whether Banana Native alone holds 30 outdoors on a bare Fold 7; if not, rows 6 and 7 |
| 6 | Does a cooler move the floor? | bare | cooler on the rear glass of the camera half, on its own power | worst loop ×1.43 on a Galaxy S24 FE that fell to 48.6% bare; ×1.03–1.13 on two iPhones that held about 70% [other] (one clip-on cooler, single runs, no foldable) | whether to buy one; whether 30 outdoors in Ocarina is reachable |
| 7 | Ocarina: is another runner's render scale worth a second app? | Banana Native, best of row 5 | DroidPlay Core, Render scale 50%, same spot | 30.0 fps for 15 minutes on a bare S25 Edge at 50%; 21–29 fps at 100% [8E] | plan B for the scenes that fail |
| 8 | Ocarina outdoors: a 30 that drops, or a steady 20? | **Frame rate cap** 30 | **Frame rate cap** 20 | 20.1 fps in Hyrule Field at stock settings even on a fan-cooled Odin 3 [8E]; a 20 cap's effect on heat is unmeasured | the outdoor setting where 30 fails; not a route to 30 |
| 9 | GTA V: CPU-side settings | Normal preset | **Population Density** and **Distance Scaling** low, **Extended Distance Scaling** 0, shadow and reflection extras off | PC measurements only: Population Density costs two to three times more in play than in the benchmark [other]; nothing under translation | the settings baseline; test it on the route, not in the benchmark |
| 10 | GTA V: driver | "Turnip Gen8 V30" (default) | "Turnip Gen8 V38" | no measured comparison exists [doc] | the driver; check `settings.xml` after the swap |
| 11 | Where to cap | the app's limiter at 30 | Android's `cmd game` cap at 30, app limiter off | unknown on One UI 9 | a fallback limiter |
| 12 | Passive measures | the reference posture | folded on the cover screen; case on; desk fan; lower brightness | unmeasured; only the room has a Fold 7 data point [F7] (uncontrolled) | cheap gains, or none |
| 13 | Play on a charger? | on battery | on a charger at Samsung's Battery protection limit | bypass charging gave +4.8% average and the same floor on a OnePlus 13 [8E]; the Battery protection route is untested [vendor] | only whether long sessions can run plugged in |

Not worth a session, because the answer exists: ntsync off (62% lower) and FEX Multiblock off (31% lower) on a Xiaomi 17T Pro [other]; the system driver against Turnip for Ocarina (Turnip about 20% behind on an Odin 3 [8E]); **Keep cave walls (Qualcomm)** on the released build (Hyrule Field 20.1 to 12.5 fps [8E]); frame generation. The kit manifests' `sync` and `driver` tests can go; `fex-cache`, `cores` and `power-control` move to the end. **Keep GPU clock up** is a remedy for one symptom (section 7), not an experiment.

## 7. Reading a failed run

| Frame data | Clocks and thermal status | Logs | Cause | Next step |
|---|---|---|---|---|
| late frames from the first minute on a cool phone; no trend | ceilings drop to a fixed share within seconds of launch and reopen when the game closes; thermal status 0 or unchanged, as on a Tab S8 Ultra [other] | `com.sec.android.sdhms` among the perf-lock holders; check `dumpsys power` for the app's own sustained-performance request | policy clamp | not a settings problem: [report 02](02-fold-7-heat-power-and-samsung-limits.md) |
| on time at first; the late share grows minute by minute | thermal status rises; the GPU ceiling steps down (832, 734, 660, then 525–461 MHz on a Galaxy S25 Edge [8E] and a Galaxy Z Fold 8 [other]); CPU ceilings fall | Banana Native: throttle dot yellow or red, `[vk] pace` shows GPU clock now / cap. GameNative's run file: `time_to_throttle_s` | heat | cut the cost per frame ([report 03](03-ocarina-of-time-in-banana-native.md), [report 04](04-gta-v-in-gamenative.md)), then the cooler arm |
| sudden collapse (30 to 9–10 fps on a 16 GB Xiaomi Poco F9 Ultra, Adreno 840 [other]), frames of 0.6–1.7 s on a POCO F7 Ultra [8E], or the app closes | no clock change needed; `MemAvailable` falls towards 1 GiB | `dumpsys activity exit-info <package>`: `LOW_MEMORY` or `MemoryLimiter:AnonSwap`; `memory maps:` climbing towards 65,530; `std::bad_alloc`; `lowmemorykiller` in logcat [doc] | memory | [report 06](06-memory-and-platform-stability.md); the run is void for frame rate |
| the average sits at the cap but intervals alternate, or the rate sits at a wrong fixed value | normal | the `--latency` first line reads 60 Hz; GTA V is back at 800x600 and VSync Half; two limiters are on; frame generation is on | pacing | fix the refresh mode or the limiter: [report 05](05-frame-pacing-frame-generation-upscaling.md) |
| Ocarina at 20 fps from the first frame after a menu, phone cool | GPU cap low without heat: 389–525 MHz after menus on an AYN Odin 3 [8E] | hold 3 from the start; thermal status 0 | menu-induced clock cap | restart the game; **Keep GPU clock up** for this symptom only (it adds heat) |
| 1–20 fps on a first visit to an area, then normal [doc] | none | pipeline builds in the log | cache warm-up | not a failure: repeat the route |

Low reported temperatures do not rule out heat: at its stress-test floor a Fold 7's hottest surface read 42.5 °C in a 22 °C room [F7].

## What changes against the earlier reports

| Earlier statement | Where it was made | What holds now | Evidence |
|---|---|---|---|
| Pass = median at the target, 1% low at least half the median, no crash or kill | [report 03](../03-running-recompiled-ports-and-open-questions.md) §4.2; `kit/f7kit/stats.py` | Too loose for a floor; use the per-minute late-frame test | [inferred]; kit code [doc] |
| Bench GTA V at a user cap of 40 with the adaptive ladder | [report 08](../08-claude-build-plan-fold7-runtime-layer.md); kit manifest | Start at 30; 40 with **Automatic FPS reduction** is experiment 4; judge both against a 30 floor | [other]; [doc] |
| "VSync Half locks 30 fps" | reports [01](../01-windows-pc-games-on-galaxy-z-fold-7.md), [02](../02-cutting-edge-fixes-build-vs-use-roadmap.md), 08; kit manifest | Half of whatever rate the presentation path runs at; read it on the phone | [inferred] |
| Thermal fail = GPU clock at minute 20 under half of minute 1; clocks fall within about 10–15 minutes | report 03 §4.2; reports 01, [06](../06-switch-2-games-natively-alongside-windows-stack.md); `bench.py` | Throttling starts in the first minutes and a policy clamp within seconds; log ceilings, not the current clock | [F7]; [other] |
| The runner accepts 60 / 30 / 20 / 15 | [report 11](../11-claude-fact-check-of-gemini-f7rk-unified.md); kit manifest | Ocarina's list is 60 / 45 / 40 / 30 / 20; the real rates are 60, 30 and 20 | [doc] |
| "Keep GPU clock up": 30 fps in 6 of 6 runs, a "Swap2-Native measurement"; use it by thermal headroom | kit manifest; report 11 | Measured on an AYN Odin 3 in Banana Native; a per-game switch against a menu-induced clock cap; it adds heat | [8E] |
| Use USB, not Wi-Fi | `kit/README.md` | Unplugged over wireless debugging for any run whose heat or watts matter | [doc] |
| `dumpsys gfxinfo` listed beside SurfaceFlinger as a frame source | reports 03, 06, 11 | It covers HWUI frames; use SurfaceFlinger per layer | [inferred] |
| Start temperatures of 32, 35 and 45 °C; runs of 10, 15, 20 or 30 minutes | reports 03, 06, 08, 11; kit | One protocol (section 5) | [8E]; this study's proposal |
| New: GameNative's run file, Android's `cmd game set --fps`, `--timestats` | in no earlier report | Three further sources or controls, all untested on One UI 9 | [doc] |

## Open questions and what would settle them

| Question | What would settle it |
|---|---|
| Does One UI 9 clamp GameNative or Banana Native on this phone? | The two-minute ceiling log, with the app outside and inside Samsung's Gaming Hub |
| What share of its cold rate, and how many watts, does this phone hold at minutes 20–30? | Experiment 3, in the owner's room and posture |
| Which refresh mode runs under each app, and does it stay at 120 Hz when hot? | The `--latency` first line logged through a 30-minute run |
| Does the measured layer count repeated frames under Gamescope? | A 30 cap: layer against HUD against the run file |
| Do `--timestats`, `dumpsys vendor.perfservice`, the kgsl nodes and `current_now` answer to adb on One UI 9? | The first pass through section 4 |
| What start temperature can this phone reach in the owner's room within 15 minutes? | One cool-down log; then fix the value |
| Are 37.5 ms, 1% and 5% the right lines for the owner? | Compare a strict pass with a practical-only pass by eye; change the thresholds, keep the method |

## Sources

Notes and fact-checks: [notes/cross-pacing-measurement.md](notes/cross-pacing-measurement.md), [notes/verification/cross-pacing-measurement.verify.md](notes/verification/cross-pacing-measurement.verify.md), [notes/gap-power-budget.md](notes/gap-power-budget.md), [notes/device-samsung-software-levers.md](notes/device-samsung-software-levers.md), [notes/prior-device.md](notes/prior-device.md). Every decisive claim with its verdict is in [report 08](08-claims-ledger.md). Repository files read on 2 December 2026: `kit/README.md`, `kit/f7kit/bench.py`, `stats.py`, `thermal.py`, `doctor.py`, `cli.py`, `kit/manifests/gtav-legacy.json`, `kit/manifests/oot-switch2.json`.

Banana Native has look-alike copies. The project's own home is the first address below; the copies are not release channels.

- Banana Native, project home and README (read 2 Dec 2026): https://git.eden-emu.dev/Wick3dPhant0m/BananaNative
- Banana Native, `docs/reference/frame-rate.md` (entries to 26 Nov 2026): https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/raw/branch/android/docs/reference/frame-rate.md
- Banana Native, wiki, Settings: Performance (22 Nov 2026): https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/wiki/Settings-Performance
- Banana Native, Ocarina game note (sections of 10–26 Nov 2026): https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/raw/branch/android/dm/games/0400486024DEC000/README.md
- Banana Native, `android/README.md`, Readiness check and Custom GPU drivers (26 Nov 2026): https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/raw/branch/android/android/README.md
- Banana Native, `docs/reference/memory.md` (entries to 1 Dec 2026): https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/raw/branch/android/docs/reference/memory.md
- Banana Native, pull requests #629 (23 Nov 2026) and #700 (27 Nov 2026), issue #698 (27 Nov 2026): https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/629 ; https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/700 ; https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/issues/698
- DroidPlay Core, Ocarina game note (18–19 Nov 2026) and pull request 421 (merged 18 Nov 2026): https://raw.githubusercontent.com/enjoyerofslop/droidplay-core/main/dm/games/0400486024DEC000/README.md ; https://github.com/enjoyerofslop/droidplay-core/pull/421
- Swap2-Native, Ocarina game note (8 Nov 2026): https://raw.githubusercontent.com/mamcjr/Swap2-Native/main/dm/games/0400486024DEC000/README.md
- GameNative, `XServerScreen.kt` at tag v1.4.1 (25 Nov 2026): https://raw.githubusercontent.com/utkarshdalal/GameNative/v1.4.1/app/src/main/java/app/gamenative/ui/screen/xserver/XServerScreen.kt
- GameNative, `AdaptiveFpsCap.kt`, `DeviceGate.kt`, `SessionReport.kt`, `PrefManager.kt` (master, read 2 Dec 2026): https://raw.githubusercontent.com/utkarshdalal/GameNative/master/app/src/main/java/app/gamenative/powercontrol/autotuning/AdaptiveFpsCap.kt ; https://raw.githubusercontent.com/utkarshdalal/GameNative/master/app/src/main/java/app/gamenative/powercontrol/autotuning/DeviceGate.kt ; https://raw.githubusercontent.com/utkarshdalal/GameNative/master/app/src/main/java/app/gamenative/utils/SessionReport.kt ; https://raw.githubusercontent.com/utkarshdalal/GameNative/master/app/src/main/java/app/gamenative/PrefManager.kt
- GameNative, pull request #2327 (3 Nov 2026) and discussion #2173 (17 Oct 2026): https://github.com/utkarshdalal/GameNative/pull/2327 ; https://github.com/utkarshdalal/GameNative/discussions/2173
- tarikbc/gtav-android, README, TESTING.md and PERFORMANCE.md (10 Oct 2026): https://github.com/tarikbc/gtav-android ; https://github.com/tarikbc/gtav-android/blob/main/docs/guides/TESTING.md ; https://github.com/tarikbc/gtav-android/blob/main/docs/how-it-works/PERFORMANCE.md
- NVIDIA, Grand Theft Auto V PC Graphics & Performance Guide (2015): https://www.nvidia.com/en-us/geforce/news/grand-theft-auto-v-pc-graphics-and-performance-guide/
- PCGamingWiki, Grand Theft Auto V (27 Nov 2026), and DXVK `dxgi_swapchain.cpp` (master, read 2 Dec 2026): https://www.pcgamingwiki.com/wiki/Grand_Theft_Auto_V ; https://raw.githubusercontent.com/doitsujin/dxvk/master/src/dxgi/dxgi_swapchain.cpp
- DroidDeck, issue #64 (28 Sep 2026; comments of 10, 15 and 31 Oct 2026): https://github.com/Droid-Deck/DroidDeck/issues/64
- Android Developers, Slow Sessions; FPS throttling; Optimize refresh rates; Android 17 behaviour changes (undated, read 2 Dec 2026): https://developer.android.com/games/optimize/vitals/slow-session ; https://developer.android.com/games/optimize/adpf/gamemode/fps-throttling ; https://developer.android.com/games/optimize/display-refresh-rate-change ; https://developer.android.com/about/versions/17/behavior-changes-all
- AOSP main, `GameManagerShellCommand.java`, `GameManagerService.java`, `FrameTracker.cpp` (read 2 Dec 2026): https://android.googlesource.com/platform/frameworks/base/+/refs/heads/main/services/core/java/com/android/server/app/GameManagerShellCommand.java ; https://android.googlesource.com/platform/frameworks/base/+/refs/heads/main/services/core/java/com/android/server/app/GameManagerService.java ; https://android.googlesource.com/platform/frameworks/native/+/refs/heads/main/services/surfaceflinger/FrameTracker.cpp
- AOSP, build numbers, and `ActivityManagerShellCommand.java` at tag android-17.0.0_r1 (read 2 Dec 2026): https://source.android.com/docs/setup/reference/build-numbers ; https://android.googlesource.com/platform/frameworks/base/+/refs/tags/android-17.0.0_r1/services/core/java/com/android/server/am/ActivityManagerShellCommand.java
- Perfetto, FrameTimeline; Android GPU Inspector quickstart; Android Developers, Inspect GPU rendering (undated, read 2 Dec 2026): https://perfetto.dev/docs/data-sources/frametimeline ; https://developer.android.com/agi/start ; https://developer.android.com/topic/performance/rendering/inspect-gpu-rendering
- CapFrameX, explanation of performance metrics (31 May 2020, updated 10 Aug 2022): https://www.capframex.com/blog/post/Explanation%20of%20different%20performance%20metrics
- Linux kernel, power-supply sysfs ABI, and Perfetto, battery counters (read 2 Dec 2026): https://kernel.org/doc/Documentation/ABI/testing/sysfs-class-power ; https://perfetto.dev/docs/data-sources/battery-counters
- wattz issue 5 (17 Sep 2022) and Home Assistant Android issue 2846 (3 Sep 2022): https://github.com/dubrowgn/wattz/issues/5 ; https://github.com/home-assistant/android/issues/2846
- FauxVkDB, report 2484, Galaxy Z Fold7 SM-F966U (15 Nov 2026): https://fauxvkdb.canonspike.com/report/2484.json
- Notebookcheck, Galaxy Z Fold7 review (21 Aug 2025, modified 5 Oct 2026): https://www.notebookcheck.net/The-market-leader-strikes-back-Samsung-Galaxy-Z-Fold7-review.1093384.0.html
- HotHardware, Galaxy Z Fold7 review, page 2 (4 Aug 2025): https://hothardware.com/reviews/samsung-galaxy-z-fold7-review?page=2
- Smartprix, Galaxy Z Fold7 long-term review (29 Mar 2026): https://www.smartprix.com/bytes/samsung-galaxy-z-fold7-long-term-review/
- Tech Advisor, Galaxy Z Fold 7 review (25 Jul 2025): https://www.techadvisor.com/article/2840708/samsung-galaxy-z-fold-7-review.html
- Tom's Guide, thermal camera comparison (4 Aug 2026): https://www.tomsguide.com/phones/samsung-phones/i-used-a-thermal-camera-to-see-how-hot-the-galaxy-z-fold-8-ultra-gets-compared-to-the-galaxy-s26-ultra-heres-what-happened
- ZOL, Galaxy Z Fold7 review (21 Jul 2025): https://mobile.zol.com.cn/1017/10177667.html
- 9to5Google, Fold 7 battery life after updates (8 Jun 2026): https://9to5google.com/2026/06/08/galaxy-z-fold-7-battery-life-updates-problems/
- pokde, Cooler Master Cryo review (11 Oct 2024): https://pokde.net/review/cooler-master-cryo-phone-cooler-review
- Techibee, OnePlus 13 bypass-charging test (21 May 2025): https://techibee.in/oneplus-bypass-charging-real-test-does-it-really-improve-gaming-performance/
- Samsung UK, Battery protection tips (26 May 2026): https://www.samsung.com/uk/support/galaxy-battery/battery-protection-tips/
