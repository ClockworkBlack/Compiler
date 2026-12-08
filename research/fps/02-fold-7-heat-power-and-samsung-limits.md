# FPS research 02: The Fold 7 as a heat and power problem, and what Samsung's software does to a sideloaded game

> *Corrected 3 Dec 2026:* 6 statements below were overturned by later work; each is marked where it stands.

> Compiled on 2 December 2026 for the Samsung Galaxy Z Fold 7, SM-F966U1 (Snapdragon 8 Elite for Galaxy, Adreno 830, no root, bare phone; the owner's 16 GB phone runs Android 16 by its own logs, not One UI 9 / Android 17). It covers what the phone sustains over 20–30 minutes, the cold headroom a frame cap needs, Samsung's clock policy for sideloaded apps, the software switches, coolers, charging and passive measures. Nobody has measured *GTA V* on a Fold 7; *Ocarina of Time* has been measured on the owner's phone, but only from hot starts ([report 12](../12-fold7-heat-fix/README.md)), and this study measured nothing itself. Labels: **[F7]** measured or read on the owner's Fold 7 (SM-F966U1) and nothing else · **[F7-other]** measured or read on another Fold 7 (a reviewer's unit, another owner's phone, a database or telemetry entry), named in the text · **[8E]** measured on another Snapdragon 8 Elite / Adreno 830 device, not a Fold 7 · **[other]** measured on other hardware · **[doc]** source or official documentation · **[vendor]** vendor statement · **[report]** user report · **[inferred]** reasoning from sourced facts · **[lead]** unverified.

## Bottom line

- **Start cool: it is the first lever.** Every Ocarina session logged on the owner's phone on 1 December started hot (thermal status 2–4), and the system, not the app, cut the GPU's 1,200 MHz to 443–967 MHz at status 2, 389–660 at status 3 and 160–222 at status 4 **[F7]**. Once the phone is hot, nothing in software raises that budget. No cool start has been logged yet. Use the start check in [report 12](../12-fold7-heat-fix/02-start-cool-checklist.md) and never test back to back.
- **About half is left.** After about 20 minutes of full load a bare Fold 7 kept 45.4–66.9% of its best 3DMark loop in ten published runs (median about 52%), and 22% once in warmer air **[F7-other]**. The fall starts in the first minutes.
- **Tune for about twice the cap.** A GPU-bound scene needs about 58 fps uncapped on a cold phone to hold a 30 cap once hot, about 77 for a 40 cap and about 38 for a 20 cap **[inferred]**. This is a break-even estimate, untested on a Fold 7.
- **Plan on about 4 W** of whole-phone battery power (range 3–6 W) **[inferred]**. Nobody has measured what a Fold 7 can shed. Report 12's estimate, 3–4 W, sits in the lower half of that range.
- **Tell Samsung's clock policy from heat.** On a Galaxy tablet a system service held a sideloaded launcher's clock ceilings at about 60% from about 14 s after launch, independent of temperature **[other]**; a warm Galaxy S25 showed a similar pattern **[8E]**. Nothing tried without root lifted it. With Banana Native on the owner's phone the GPU cap followed the thermal status **[F7]**. Whether Samsung also holds the app's CPU near 2.0 GHz, as a Galaxy S25+ log suggests **[8E]**, is open (section 3.1). *Corrected 3 Dec 2026 ([the Ocarina manifest](../../kit/manifests/oot-switch2.json), `results`, 2 Dec):* seen on this phone since: in build 4's session of 2 Dec the app's CPU caps read 1,996 / 1,958 MHz at thermal status 0 (headroom 0.82), with brief 2,227 / 2,246 **[F7]**. That start was warm and plugged in, so the same reading on a rested phone is still open. For GameNative it is unknown.
- **No switch is known to raise sustained performance.** Worth a test once a cool-start baseline exists: Samsung's per-game **FPS** cap, `cmd game set --fps`, the **Light** performance profile. Keep **Game optimization** on Standard and **Thermal Guardian** at 0. Do not count on the Samsung Performance SDK.
- **A cooler or a desk fan is an experiment**, unmeasured on any book-style foldable. A cooler belongs on the rear glass of the camera half. The gain could be nothing, or up to about ×1.4 **[inferred]**.
- **Play 20–30 minute sessions on battery, in a cool room**, never on a wireless charger. Bypass charging gave +4.8% average frame rate and the same floor in the one readable test on this chip family **[8E]**. Among passive measures only room temperature has a Fold 7 data point (52% against 22%, uncontrolled) **[F7-other: Tech Advisor's review unit]**.

All of this is about the phone, so it carries over to other Banana Native titles and other PC games in GameNative.

## 1. What the hardware can sustain

### 1.1 Cooling hardware

The Fold 7 has no vapour chamber. Samsung's head of smartphone planning told T3 on the record that "we changed the vapour chamber to high-density graphene sheet", of more than twice the area of the Fold 6's chamber **[vendor]**. A teardown write-up describes an air gap between the mid-frame and the graphite pad over the processor **[report]**. The missing chamber is not shown to cause the low floor: in the same lab the vapour-chamber Galaxy S25 Ultra kept 54.9% in Wild Life and 50.6% in Steel Nomad Light **[8E]**, against the Fold 7's 51.5% and 57.8% **[F7-other: Notebookcheck's review unit]**.

### 1.2 Every published stress run on a bare Fold 7

Each run is an uncapped 3DMark stress test. UL's guide says Wild Life "runs for one minute" and the stress test "loops it for twenty minutes"; stability is the lowest loop divided by the best **[doc]**. Rows are **[F7-other]** unless marked.

| Source, date | Test | Best → lowest loop | Stability | Conditions stated |
|---|---|---|---|---|
| HotHardware, 2025-08-04 | Wild Life (Unlimited) | not stated | 45.4% | 12 GB, One UI 8, 20 loops |
| Sogi, 2025-07-16 | Wild Life Extreme | 5,417 → 2,548 | 47% | 3DMark readout 30–40 °C |
| Sogi, 2025-07-16 | Wild Life | 18,512 → 8,888 | 48% | Readout 30–39 °C |
| Bandicoot Lab, undated | Wild Life Extreme | 6,615 → 3,179 | 48.1% | Low confidence: specification errors on the page |
| Notebookcheck, 2025-08-21 | Wild Life | 129.7 → 66.8 fps (mean 77.4) | 51.5% | 12 GB, One UI 8.0, room 22 °C |
| Tech Advisor, 2025-07-25 | Wild Life Extreme | not stated | 52% | 12 GB |
| Android Headlines, 2025-07-22 | Wild Life Extreme | 5,913 → 3,269 | 55.3% | Hottest surface 43.4 °C |
| GSMArena lab via GizmoChina, 2025-08-02 | Wild Life Extreme | 5,952 → 3,302 | 55.5% (computed) | – |
| SlashGear, 2025-07-31 | Wild Life Extreme | not stated | 64.3% | Never above 40 °C |
| Smartprix, 2026-03-29 | Wild Life Extreme | 5,469 → 3,657 | 66.9% | Retail unit after months |
| Tech Advisor, 2025-07-25 | Wild Life Extreme | not stated | 22% | "when the ambient temperatures were higher" |
| Samsung Community owner, 2025-09-17 | Wild Life Extreme | best loop first | "around 65%" | Screenshots only **[report]** |
| Notebookcheck, 2025-08-21 | Steel Nomad Light | 17.9 → 10.3 fps (mean 11.5) | 57.8% | Room 22 °C |
| IGN, 2025-07-21 | Steel Nomad Light | not stated | about 40% | "drop by nearly 60%" |
| UL crowd medians, page of 2026-03-12 | Steel Nomad Light | – | 66% on-screen, 63% Unlimited | Uncontrolled |
| Android Authority, 2026-05-28 | Wild Life Extreme | chart only | chart only | 39.2 °C peak, 37.2 °C mean |
| Tom's Guide, 2026-08-04 | Solar Bay Extreme | not stated | not stated | Thermal camera only |

The first ten rows are the runs behind the headline (median 51.75%, mean 53.4%). Three of them use the lighter Wild Life test. Only Notebookcheck states a room temperature, no reviewer says whether the phone was open or closed, and no best loop is shown to be a cold start. Every stated configuration is the 12 GB model on One UI 8. No run on One UI 8.5 or One UI 9 was found. The owner's phone is the 16 GB model on Android 16 (its own logs).

### 1.3 What the owner's phone allowed on 1 December

The owner logged four Ocarina sessions on 1 December: one in the official Banana Native v0.3.54 app in the morning (30 cap) and three in this repository's F7 builds of v0.3.54 in the evening (22:23, 23:20 and 23:30), run back to back. All started hot. The runner writes Android's thermal status and the CPU and GPU caps to its log every 5 s **[F7]**:

| Thermal status | GPU cap seen (top clock 1,200 MHz) | Share of the top clock |
|---|---|---|
| 0 | not yet logged on this phone | – |
| 1–2, as play began (morning) | 1,200 MHz, read once | 100% |
| 2 | 607–967 MHz in play (morning); 443–660 MHz through the 22:23 session's menus and save load | 37–81% |
| 3 | 389–607 MHz in play (morning and 23:20); 660 MHz in the 23:20 menus | 32–55% |
| 4 | 160–222 MHz | 13–19% |

3D frame rates followed the cap: medians of 26.6 fps at status 2 and 20.7 at status 3 in the morning; 6.0–17.9 fps in Kokiri gameplay at status 3, and at status 4 in the evening 3.8–6.8 fps in a scene load and 2.8–4.6 in the 3D scene after it **[F7]** (*Corrected (3 Dec 2026):* not 0.5–6.8; the 0.5 window held a trip out of the app). Menus, the title and movies held about 30 fps at every status (medians 29.9 and 30.0 at status 2 and 3; 27.7–30.2 at status 4, at 0.4–7.9 ms of GPU a frame) **[F7]**. So on this phone thermal status 2 already costs a fifth to nearly two thirds of the GPU clock, and a 30 fps floor in 3D needs status 0 or 1 for the whole session **[inferred]**. What heated the phone before each start is not in the logs; the day's pattern was back-to-back test runs **[inferred]**. The session-by-session reading is in [report 12](../12-fold7-heat-fix/01-log-analysis.md) (section 8); the game side is in [report 03](03-ocarina-of-time-in-banana-native.md).

### 1.4 The time course

The time course is not measured, on reviewers' phones or on the owner's. Notebookcheck publishes three numbers for its Wild Life run: best 129.7, lowest 66.8 and mean 77.4 fps **[F7-other]**. The mean is only 16% above the lowest loop, so the phone spends most of the 20 minutes near its floor **[inferred]**. When the floor is reached is not shown. GSMArena says the CPU and GPU "start to throttle shortly after the stress tests have started"; Android Authority says the phone "slowly tapers from start to finish" **[F7-other]**. A thermal camera saw the open phone pass 40 °C at about 80 s **[F7-other: Tom's Guide's unit]**. In a game, a bare Galaxy S25 Edge running Ocarina in the sibling runner DroidPlay Core had its GPU clock cap down to 832–734 MHz "from the first minutes" **[8E]**. On the owner's phone, from a start at status 2, the morning session stayed at status 1–2 for the first 4.7 minutes of play and then reached status 3 **[F7]**.

### 1.5 The temperature ceiling

A throttled Fold 7 reads cool **[F7-other]**: a 39.2 °C peak in Android Authority's log (sensor not named), 30–40 °C in 3DMark's readout (Sogi), 39.7 °C after a 15-minute CPU test (Mobilissimo), and 42.5–43.4 °C at the hottest surface point (Notebookcheck at 22 °C; Android Headlines). Other phones of this chip family peaked at 42.3–55.8 °C by Android Authority's method **[8E]**. That this low limit sets the floor is inference: Samsung publishes no thresholds, and the S25 Ultra's hottest surface point (43.5 °C) matches the Fold 7's. Report 12 quotes third-party notes that give a Galaxy S25 Ultra's skin thresholds as light 40, moderate 42, severe 45 and critical 47 °C **[report]**; the Fold 7's own table is printed without root by `adb shell dumpsys thermalservice` ([report 12](../12-fold7-heat-fix/05-samsung-settings.md), section 1).

### 1.6 CPU: the data conflict

Digit's CPU Throttling Test "holds at 82%", with no duration given. Mobilissimo's gives 56% after 15 minutes. GSMArena says the CPU "throttles heavily" and shows only charts **[F7-other]**. The sustained CPU share is unknown within 56–82%. A RedMagic 10S Pro with the same clocks fell to 56% of its CPU peak with its fan on and 54% with it off **[8E]**. With Banana Native in front, the lower of the two CPU caps on the owner's phone ranged 960–1,958 MHz in the 23:20 and 23:30 logs and 1,363–2,227 MHz in the 22:23 one **[F7]**; section 3.1 asks how much of that is policy.

### 1.7 The watt budget

Nobody has measured what a Fold 7 can shed. Measured on a Fold 7 **[F7-other]**: 2.37 W at 60 FPS and 3.36 W at 89.8 FPS in two light games, one match each in a 25 °C office with the cable out and the back at 40.3 and 41.3 °C (MyDrivers); and about 4 W through 30 minutes of Genshin Impact at 59.9 fps (ZOL; tool and room not stated). On a Galaxy S25 Ultra, 60 fps mobile games draw 2.5–7.2 W by title and tester; with the GPU flat out, same-chip phones draw 9.3–15.9 W at the charger **[8E]**.

Estimate **[inferred]**: roughly 3–6 W at about 22 °C; plan on about 4 W. Working, one of four methods in [notes/gap-power-budget.md](notes/gap-power-budget.md): the MyDrivers points give (40.3 − 25) / 2.37 = 6.5 and (41.3 − 25) / 3.36 = 4.9 K per watt at the back hot spot, so a 42.5 °C limit in a 22 °C room allows 3.2–4.2 W. No separate budget for the folded and the open phone is supported: two Fold 7 observations say the heat stays in the camera half when the phone is open. Report 12 works with 3–4 W, best estimate 3.5 W, from a battery-gauge reading of about 3.6 W during a 20-minute stress test on a Fold 7, a heat-balance check and published phone studies **[inferred]** ([report 12](../12-fold7-heat-fix/07-power-budget.md), section 1). That is inside this range, towards its low end; the owner's own run replaces both.

With the kit **[inferred, untested]**: `power_w` is battery current times voltage, valid only with the cable out, over wireless debugging **[doc]**. Against a budget of about 4 W, mean power over minutes 2–5 at or below 3.6 W should last 30 minutes, above 5 W should throttle within roughly 10 minutes, and in between is marginal. Replace the 4 W with the mean of minutes 20–30 of the owner's own throttled run, and cross-check against the battery (4 W is about 2% per 5 minutes). The base draw was about 1.2 W in a 2025 review (derived from a measured web-browsing runtime) **[inferred]**, and owners reported about twice that after One UI 8.5 **[report]**: read it on the pause screen.

## 2. The headroom rule

Rule **[inferred]**: a GPU-bound scene still reaches a cap after about 20 minutes if its cold uncapped frame rate is at least the cap divided by the sustained share S. Working: a scene at F fps cold runs at F × S hot. The matching cold frame time is (1000 / cap) × S.

| Sustained share | 30 cap | 40 cap | 20 cap |
|---|---|---|---|
| 45.4% (lowest run) | 66 fps cold (15.1 ms) | 88 fps (11.4 ms) | 44 fps (22.7 ms) |
| 52% (median) | 58 fps (17.3 ms) | 77 fps (13.0 ms) | 38 fps (26.0 ms) |
| 66.9% (highest run) | 45 fps (22.3 ms) | 60 fps (16.7 ms) | 30 fps (33.4 ms) |
| 22% (warm-air run) | 136 fps | – | – |

Its limits:

1. **Untested.** No published run is longer than 20 minutes. The only capped-game frame logs of a Fold 7 are the owner's Ocarina sessions of 1 December, all started hot, the longest with about 6 minutes of play (section 1.3); none starts cool, so none tests the rule.
2. **Break-even, not conservative.** 3DMark loads the GPU only. A game adds CPU and screen heat to the same budget, so the real requirement can be higher. *Corrected 8 Dec 2026 (chain {{ours:L7.41}}, {{ours:C7.12}}):* and the game's own CPU time can miss the frame slot by itself: 42–44 ms of host CPU a frame at Ocarina's village porch at status 0, every clock at its top ({{ours:D5.73}}).
3. **A capped load is not a stress test.** A cap that keeps the draw under the budget may never throttle. Genshin Impact held 59.9 fps for 30 minutes in a 29 °C room on a Fold 7, while Wuthering Waves at 60 fps showed "throttling and slowdowns" **[F7-other: reviewers' units]**.
4. **CPU-bound scenes differ.** With the CPU share unknown within 56–82%, a CPU-bound scene ([report 04](04-gta-v-in-gamenative.md)) needs 30 / 0.82 = 37 to 30 / 0.56 = 54 fps cold for a 30 cap. A Xiaomi 17T Pro (Dimensity 9500; its cooling is not stated) ran scripted GTA V city driving at about 0.7–0.8 of its benchmark figure, a different scene **[other]**, which gives 38–43 fps **[inferred]** ([report 04](04-gta-v-in-gamenative.md), section 3).
5. **Ocarina rounds down** to 60, 30 or 20 fps ([report 03](03-ocarina-of-time-in-banana-native.md)). The Kokiri spot that costs 30.0 ms of GPU time at 1050 MHz on a fan-cooled AYN Odin 3 **[8E]** would take 30.0 / 0.578 = 52 to 30.0 / 0.454 = 66 ms on a hot Fold 7, so holding 30 there needs a cold cost near 15–19 ms **[inferred]**. The owner's hot phone fits that picture: at thermal status 3, with the GPU capped at 443–607 MHz, Kokiri gameplay ran 14.7–17.9 fps in light views and 7.4–8.6 in dense village views **[F7]**. Report 12 puts outdoor play at 30 fps, as the scene is rendered today, at about 10 W or more ([07-power-budget.md](../12-fold7-heat-fix/07-power-budget.md), section 4) **[inferred]**.

In practice **[inferred]**: tune until the scene runs at about 58–66 fps uncapped on a cool phone, then play with the 30 cap on from the first minute, starting cool (section 7).

## 3. Heat or policy: Samsung's clock clamp

### 3.1 What was measured, and what did not lift it

Two users reported it in one issue thread of the launcher DroidDeck. Neither device is a Fold 7; neither app is GameNative or Banana Native.

| | Galaxy Tab S8 Ultra **[other]** | Galaxy S25 **[8E]** |
|---|---|---|
| Set-up | SM8450, Adreno 730, One UI 8; 28 September and 15 October 2026 | Adreno 830, Android 17; 31 October 2026 |
| Ceilings in session | CPU 62% of maximum; GPU 492 of 818 MHz (60%), 350 MHz in a match | GPU 222 MHz of 1,200 at 96–98% busy; CPU 0.96–1.40 GHz of 3.53 and 4.47 |
| Timing and heat | Open for about 14 s after launch, then clamped; thermal status 0, skin 37.6–40.5 °C | Thermal status MODERATE, skin about 42 °C, kernel cooling devices at state 0 |
| App closed | Full ceilings in every sample | GPU ceiling back to 832 MHz of 1,200 within seconds |

The tablet's reporter traced the locks to Samsung's SSRM service (`com.sec.android.sdhms`) in `dumpsys vendor.perfservice`. Disabling it over adb was undone within about a minute **[other]**.

Five things left the tablet's clamp in place **[other]**: launcher builds under the package names of a well-known game and of a benchmark; **Game optimization** on Performance with the app in Gaming Hub; `pm disable-user` on the GOS package; `settings put global restricted_device_performance 0,0`; `cmd game mode performance`. One confound: that launcher version itself requested Android's sustained-performance mode, which its maintainer says "caps CPU/GPU clocks on most power HALs". A later version without the request showed the same ceilings, but the five items were not repeated.

On the S25, a launcher-side GPU clock pin with a 720p session was followed by 87.7 fps over 20 s **[8E]**: three changes at once, not a sustained result.

**On the owner's phone, with Banana Native.** The GPU cap read the full 1,200 MHz as play began in the morning session and then fell step by step with the thermal status (section 1.3) **[F7]**: on the GPU, what the logs show is heat, not a policy clamp. Every CPU cap pair in the 23:30 log is a row of one table in the Galaxy S25+ kernel source **[doc]**, and the caps never went above 1,996 / 1,958 MHz in that log, about 57% and 44% of the two clusters' top clocks, or above about 2.0 GHz in the 23:20 one **[F7]**. A Galaxy S25+ running the same runner logged that pair at thermal status 0 **[8E]**, which led report 12 to read it as a ceiling Samsung keeps on the app while it is in front, with heat cuts below it ([05-samsung-settings.md](../12-fold7-heat-fix/05-samsung-settings.md), section 1). The kit's heat tool, though, read both CPU caps at 2,227 MHz or more in at least one window of the 22:23 log, at thermal status 2 (`kit/manifests/oot-switch2.json`) **[F7]**, which a fixed ceiling at that pair does not explain. Whether such a ceiling exists on this phone, and anything about GameNative, is unmeasured. *Corrected 3 Dec 2026 ([the Ocarina manifest](../../kit/manifests/oot-switch2.json), `results`, 2 Dec):* for Banana Native it has been seen since: in build 4's session of 2 Dec the CPU caps held 1,996 / 1,958 MHz at thermal status 0 (headroom 0.82) for the first minutes, with brief 2,227 / 2,246, then 960–1,785 MHz once hot **[F7]**. That start was warm and plugged in; a rested phone and GameNative are still unmeasured.

### 3.2 Telling policy from heat on the owner's phone

- **Policy:** the ceilings drop within about 15 s of launch on a cool phone at thermal status 0, and return to the hardware maximum when the app closes.
- **Heat:** the ceilings step down over minutes as the thermal status rises. On the bare S25 Edge the GPU cap fell from 1,200 to 832–734 MHz within minutes, and to 660 MHz after about 9 minutes of another run **[8E]**. On the owner's phone the GPU cap followed the thermal status (the table in section 1.3) **[F7]**.
- **Neither:** a current clock well under an open ceiling is the governor idling under a frame cap **[inferred]**.

The kit's `bench` logs current clocks, GPU load, thermal status and temperatures every 5 s, but not the ceilings. `f7 heat check` reads the ceilings once before a start, and for Banana Native `f7 heat log` reads the runner's own log, which already carries the CPU and GPU caps every 5 s **[doc]** ([kit/README.md](../../kit/README.md)). For GameNative, run this beside the bench, starting before the game launches:

```sh
adb shell 'while true; do date +%T
  for p in /sys/devices/system/cpu/cpufreq/policy*; do
    echo "$p hw=$(cat $p/cpuinfo_max_freq) max=$(cat $p/scaling_max_freq) cur=$(cat $p/scaling_cur_freq)"; done
  for f in max_gpuclk gpuclk gpu_busy_percentage; do echo "$f $(cat /sys/class/kgsl/kgsl-3d0/$f 2>&1)"; done
  echo "siop $(getprop sys.siop.level)"; dumpsys thermalservice | grep -m 1 "Thermal Status"
  sleep 1; done' | tee clocks.log
```

Once per run, with the game in front, also read `adb shell dumpsys vendor.perfservice` (who holds performance locks) and `adb shell dumpsys power` (a sustained-performance request from the app itself).

The file names are those the tablet report and the kit use; the S25 report read `max_freq` under `kgsl-3d0`. The reads worked on the tablet's One UI 8 and on the S25's Android 17; the owner's Android 16 firmware may still refuse them over adb (the kit's bench warns when the GPU clock is unreadable). Once a cool-start baseline exists, compare three arms, each from a cool phone: app not in Gaming Hub; added, with **Game optimization** on Standard; added, on Performance. Performance is a diagnostic arm here, not a setting to play on (section 4). Ceilings that fall in the first minute at thermal status 0 are policy. A cooler should not move them **[inferred]**, and the cap then has to be chosen under the clamp.

## 4. Software switches

Names follow Samsung's One UI 7 pages in US English. One UI 8.5 betas showed the modes as Performance, Balanced and Battery Saver **[report]**. The owner's phone runs Android 16, so One UI 8.0 or 8.5; report 12 reads its GPU driver build as One UI 8.0's, so items reported only for One UI 8.5 or 9 may be missing. Check the names on the phone. Nothing here has been measured on a Fold 7. Whether One UI treats Banana Native or GameNative as a game decides which Samsung settings apply at all ([report 12](../12-fold7-heat-fix/05-samsung-settings.md), section 4).

| Switch | Where | What it does | Evidence | Verdict |
|---|---|---|---|---|
| **Add games** | Gaming Hub → My games → More options | Lists an app Gaming Hub did not detect; a hand-added app can still be told it "isn't a game" | **[vendor]**; the refusal **[report]**; no effect on the clamp **[other]** | Test after a baseline; not enough on its own for bypass charging (section 6) |
| **Game category settings** | Good Lock → Game Booster+ | Marks any app as a game; warns it "may ... malfunction" | **[other]** (Galaxy S24, One UI 9) | Test if Game Booster refuses the app, after a baseline |
| **Game optimization** | Gaming Hub → More options → Game Booster | Performance, Standard or Battery saver. Samsung says Performance "may use battery power faster"; the Labs option it replaced "may increase heat or battery consumption" | **[vendor]**; no frame-rate measurement | Standard; Performance only as a test arm (section 3.2) |
| **Customizations for individual games** → **FPS** | Same menu, per game | Caps at 20, 30, 40, 50 or 60 (One UI 7) | **[vendor]**; values **[report]** | Test, one limiter at a time |
| **Gaming motion smoothness** | Game Booster (One UI 7) | 60 Hz or 120 Hz for games | **[report]** | Check |
| **Motion smoothness** | Settings → Display, on each screen | Standard caps the panel at 60 Hz, which saves an estimated 0.1–0.3 W | **[report]** (GSMArena's Fold 7 review); the saving **[inferred]** | A/B Standard at a 30 or 20 cap; Adaptive for a 40 cap |
| **Disable default frame rate for games** | Developer options | Lifts Android's 60 Hz default for game apps | **[doc]**; called Pixel-only in 2024 (9to5Google) | Check whether it exists |
| `cmd game set --fps N <package>` | adb | Android's cap for game-category apps. *Corrected 3 Dec 2026 ([Adreno 830 report](../adreno-830/README.md), section 5.2):* it sets a top-priority frame-rate vote for the app's visible layers and stops Android's global touch boost; the code read does not show whether that caps a Vulkan app's frame rate or only sets the panel's rate. It applies only to game-category apps (`adb shell cmd game list-modes <package>` says "is not of game type" otherwise) | **[doc]**; untested on Samsung firmware | Test |
| **In-Game Power Control** | GameNative, Power Control panel | Samsung Performance SDK levels | **[doc]**, **[other]** | Do not count on it |
| **Thermal Guardian** | Galaxy Store → Good Guardians | Shifts the throttle threshold by at most 2 °C | **[report]** | Leave at 0; lowering it is a later test |
| **AP clock limitation** | Good Lock → Game Booster+ → CPU/GPU Control | Per-game CPU and GPU clock limiter; reported from One UI 8.5, so most likely missing on this phone | **[report]** | Test where present, to cut heat under a cap |
| **Performance profile** | Settings → Device care | Light lowers the top speed slightly; Samsung says games are unaffected, so it acts only on an app Samsung does not treat as a game | **[vendor]**, **[inferred]** | Standard for the baseline; Light as a later heat test |
| Power saving | Settings | Can limit CPU speed and hold 60 Hz | **[report]** (One UI 8.5 beta) | Keep off |
| **Game** mode (since One UI 7 it holds the muting of Game Booster's old **Priority mode**) | Settings → Modes and Routines | Blocks calls and notifications while playing; Samsung said Priority mode also closed other apps | **[vendor]**; no measured effect | Optional |
| **Pause USB PD charging when gaming**; **Battery protection** | Game Booster; Settings | Charging pass-through | **[vendor]** | Section 6 |
| `cmd game mode performance`; `cmd game set --downscale`; `device_config put game_overlay` | adb | Refused unless the app declares the mode; shrinks a buffer whose render size both apps set themselves; not on AOSP's adb-writable list | **[doc]**, **[inferred]** | Skip |
| `pm disable-user` on the GOS package; `restricted_device_performance 0,0` | adb | No effect on the clamp | **[other]** | Skip |
| `settings put system peak_refresh_rate`, `min_refresh_rate` | adb | Reported to hold until a reboot on an unnamed Samsung phone | **[report]** | Skip |
| `am memory-limiter status`; **RAM Plus** | adb; Settings | Memory, not frame rate; the limiter exists only on Android 17, which the owner's phone does not run | [Report 06](06-memory-and-platform-stability.md) | See report 06 |

**Adding the app as a game.** GameNative and Banana Native both declare `android:appCategory="game"` **[doc]**, which is what Android's game commands check; Android's 60 Hz game default keys on the same declaration. How Samsung's Gaming Hub classifies them is not documented, and one owner who added an APK-installed game by hand was told it "isn't a game" **[report]**. Samsung's game status unlocks the Game Booster panel, the per-game cap and bypass charging. It did not lift the clamp in the one test **[other]**. Do not change it before a baseline exists.

**The per-game frame cap.** It is a system-side cap, independent of the app's limiter, and unverified on the owner's firmware, on a Fold 7 or with a Vulkan runner. One Galaxy S23 user found that the setting at 60 also locked the panel to 60 Hz **[report]**. For Ocarina the runner's own **Frame rate cap** comes first ([report 03](03-ocarina-of-time-in-banana-native.md)); two caps can fight. Test one limiter at a time.

**The refresh rate for games.** Android 15 and later give game-category apps a 60 Hz default unless the app asks for more **[doc]**. Banana Native sets its own window rate, so the default should not apply to it **[inferred]**; GameNative follows the panel's current rate **[doc]**. The owner's logs show Banana Native's display mode moving between 30 and 120 Hz within a session **[F7]** (report 12; the build 3 notes in [banana/research/2026-12-02-build3/README.md](../../banana/research/2026-12-02-build3/README.md)). Samsung's game refresh setting, power saving and heat can each hold 60 Hz. 30 fps divides both 60 and 120 Hz; 40 and 24 divide only 120 Hz. Whether Samsung's firmware applies the default is untested. Read it with the app in front:

```sh
adb shell getprop ro.surface_flinger.game_default_frame_rate_override
adb shell dumpsys display | grep -E -m 40 'mSupportedModes|refreshRate|fps='
```

**Android's game-mode frame cap.** The adb shell holds the needed permission in AOSP **[doc]**; Samsung's build was not checked. Google lists 120, 60, 40 and 30 fps on a 120 Hz display.

```sh
adb shell cmd game set --fps 30 <package>
adb shell cmd game reset <package>          # undo
```

**The Samsung Performance SDK.** An app requests CPU, GPU and bus levels 0–4, each with a timeout, and Samsung says calls "can be limited or rejected" **[vendor]**. The one test is a developer's, on a Galaxy Z Fold 8 Ultra (SM8850, a later chip): the GPU minimum clock rose from 160 to 826 MHz, but "Samsung holds a request for at most 1 s", the bare phone reached "critical" heat about 90 s into a game, and no frame-rate gain was measured **[other]**. GameNative sends timeout 0, ignores the result of the SDK's initialise call, and starts with power control off on a Fold 7; game pinning and per-cluster tuning are unavailable on Samsung phones **[doc]**. Its "Standard" APK targets SDK 28, where no manifest declaration is needed **[doc]**.

**Thermal Guardian.** A hands-on on a Galaxy S25 says "Samsung caps the adjustment at two degrees" **[report]**. A second panel picks what is restricted when hot. Version 9.0.07 supports One UI 9, and a US Fold 7 owner reports installing it on One UI 8 **[report]**. No source measured its effect on frame rate. Leave the slider at 0 until cool-start runs exist: the 23:30 session of 1 December started about 4 °C past Android's severe line, more than the slider can move **[inferred]**. *Corrected 3 Dec 2026 ([chain link 5](../../chain/05-heat.md), L5.19, which replaces L5.7; S5.5):* the two figures cannot be compared. The slider moves Samsung's own throttling threshold, not Android's skin line on which the 4 °C was read, and nobody has measured what it does to the clocks. The advice stands on other grounds: no setting is known to lift Samsung's limits without root, so leave the slider at 0 until cool-start runs exist, and start cool. Lowering it by 1–2 °C is a later test ([report 12](../12-fold7-heat-fix/05-samsung-settings.md), section 3).

**The Good Lock clock limiter.** Android Police: "this isn't a boost". A lowered range might hold a capped 30 with less heat; nobody has measured that. Report 12 finds it reported only from One UI 8.5 on (Game Booster+ 2.0.00.29 and later), so it is most likely missing on this phone.

**Myths and unproven tips.** Package-name spoofing and disabling the GOS package did nothing where measured (section 3). A Game Booster+ "performance profile" does not exist. Game Booster's Performance mode, Thermal Guardian offsets in either direction and "Pause USB PD lowers temperature by N degrees" have no traceable measurement.

## 5. Coolers

No measurement of an external cooler on a Fold 7, or on any other book-style foldable, was found. The one foldable item is a relayed user report of a water chiller on a Galaxy Z Fold 6 with a "50% performance increase": not re-checked **[lead]**.

| Source, date | Phone and cooler | Wild Life Extreme stability, bare → cooled | Lowest-loop gain | Evidence |
|---|---|---|---|---|
| pokde, 2024-10-11 | Galaxy S24 FE (Exynos 2400e), Cooler Master Cryo clip-on | 48.6% → 71.4% (lowest loop 1,963 → 2,807) | ×1.43 | **[other]**, one run |
| Same | iPhone 15 Pro Max; iPhone 16; same cooler | 68.7% → 66.8% (2,487 → 2,818); 71.1% → 72% (2,972 → 3,061) | ×1.13; ×1.03 | **[other]**, one run each |
| Trusted Reviews, 2024-11-19 | ROG Phone 9 Pro (Snapdragon 8 Elite), its own Peltier cooler | 45% → 98.5% (another review, cited in report 12: 63% → 98.5%) | Not usable: the cooler also switches the phone to X Mode+; a bare unit in X Mode scored 99.2% | **[8E]** |
| GSMArena, 2025-06-07 | RedMagic 10S Pro (same clocks as the Fold 7), built-in fan off → on | "within the margin of error" | About ×1.0 | **[8E]** |

**Where it must sit.** The heat is at the top of the camera half **[F7-other: reviewers' units]**. Notebookcheck's surface grid at full load in a 22 °C room reads up to 42.5 °C in the top row and 29.4–30.0 °C in the bottom row. Tom's Guide's thermal camera saw the heat on the open phone bloom "right where the camera bar is", "with minimal transference over to the left half". A second reviewer (163.com) says the cover-screen half takes almost no part in shedding heat. So the cooler belongs on the rear glass of the camera half, never across the hinge **[inferred]**.

**Mounting.** Open, the body is 143.2 × 158.4 × 4.2 mm. The two clip coolers checked take phones up to 90 and 92 mm wide, so neither spans it **[inferred]**; tablet-size back-clip coolers are sold, with clip ranges not checked **[lead]**. Otherwise it takes a magnetic mount, and the Fold 7 has no built-in magnets, per a press explainer **[report]**: it needs an adhesive ring or a thin magnetic case. Report 12 adds that such rings are reported to peel off the Fold's matte glass and that a magnetic case insulates and sits lower than the hot spot ([06-cooling-and-charging.md](../12-fold7-heat-fix/06-cooling-and-charging.md), section 5). Folded, the phone is 72.8 mm wide, inside both clip limits by dimensions only; no fit or pressure check exists, and the camera bump of about 5 mm probably stops a clip cooler lying flat over the chip (report 12). A Peltier cooler needs its own supply (30 W for the one checked **[vendor]**); the phone has one USB-C port, so use a power bank or a wall adapter, never the phone.

**Risks.** Condensation: in a maker's test a Galaxy S25 Ultra started at 10–13 °C under a 30 W Peltier cooler **[vendor]**, and the dew point of a 22 °C room at 50% humidity is 11.1 °C (Magnus formula) **[inferred]**; one reviewer found the gap under a Peltier cooler "dripping wet" after two stress tests (report 12). Run it at a low or middle setting so the glass stays near room temperature, and stop if moisture appears. Pressure: Samsung says of the folding screen "Do not apply excessive pressure to it" **[vendor]**, and a clip on the folded phone presses through it.

**Size of the gain [inferred].** The clean gains are ×1.43, ×1.13 and ×1.03: single runs of one clip-on cooler on phones without this chip. If ×1.43 carried over, the sustained share would go from 0.52 to 0.52 × 1.43 = 0.74, and the cold rate needed for a 30 cap from about 58 to 30 / 0.74 = about 40 fps. If ×1.0 applies, nothing changes. The Fold 7 falls to about half when bare, like the phone that gained most; against that stand the air gap inside the frame and a built-in fan that changed nothing on a same-clock phone. No cooler measurement covers a CPU-bound game.

## 6. Charging

| Option | Conditions | What is measured | Verdict |
|---|---|---|---|
| Battery | None | No charging heat. At about 4 W a 30-minute session uses about 12% of the battery **[inferred]**. Charging with a cooler on changed the lowest loop by −3.3% to +1.2% on three phones **[other]** | Use for 20–30 minute sessions |
| **Pause USB PD charging when gaming** | USB PD charger of 25 W or more with PPS, connected before Gaming Hub is opened; battery at 20% or more; a game running and in front **[vendor]**. Guides add that **Fast charging** must be on **[report]** | Nothing on a Samsung phone. OnePlus 13, BGMI, 30 minutes at 25–26 °C: 92.3 against 88.1 fps average, 41 against 42 °C, and both runs fell to 80 fps; the bypass was only partly active **[8E]** | Long sessions only |
| **Battery protection** → **Maximum** (80–95%), or Basic at 100% | Charger connected with the level at or above the limit | Nothing. Samsung: "After reaching the limit, the device runs directly on charger power" **[vendor]**. The charging converter's losses stay in the phone, and one Galaxy S24 owner reported more heat at the limit **[report]** (report 12) | A fallback to test, not an equal of unplugged |

- **Sideloaded apps.** Samsung says bypass charging operates only while "a game is running" **[vendor]**. A guide reports that a non-game app added to Gaming Hub shows "This app isn't a game. Some features will not work." and keeps charging **[report]**. One user fixed that for an APK-installed game with Game Booster+ **[report]**. Nobody has tried it with GameNative or Banana Native.
- **The Fold 7 is not named** on any Samsung page read; support "varies by model" **[vendor]**. One Galaxy S24 FE owner found the toggle greyed out after One UI 9 **[report]**.
- **Battery protection** has no app or game condition on Samsung's page. Whether the battery current stays at zero at the limit is untested. Report 12 notes that it cannot be combined with Pause USB PD, and that under Pause USB PD the phone keeps saying "charging" while the battery current stays near zero, so the charging status alone does not show the bypass.
- **No wireless charging while playing.** It is the hottest way to charge, and the Fold 7's charging coil, USB-C port and one battery cell sit in the same half as the chip (report 12, [06-cooling-and-charging.md](../12-fold7-heat-fix/06-cooling-and-charging.md), sections 1 and 6).
- **Start off the charger.** A Galaxy S25 Ultra's battery peaked at 35.3 °C during a fast charge **[8E]**, so a phone just off the charger may already be at report 12's 35 °C battery mark for a start; charge earlier, then unplug.
- **Measuring.** A USB cable to a computer is not a PPS charger, so the battery charges during a USB bench run, and the kit's power figure is wrong whenever the phone is fed **[doc]**. Test charging over wireless debugging.

## 7. Passive measures and posture

| Measure | What is measured | What is not | Verdict |
|---|---|---|---|
| Starting state (the first lever) | Every Ocarina session logged on the owner's phone on 1 December started at thermal status 2–4. The one that began at status 4, about 8.5 minutes after the previous session ended, stayed there for all of its 150 s and ran its 3D scene at 2.8–4.6 fps **[F7]**. On the Banana Native project's Adreno 840 test phone a 30 cap ended a run at 62–64 °C where the uncapped run reached 74 °C **[other]** | A cool start on the Fold 7; how long the phone takes to cool | Start cool by report 12's start check (among its readings: thermal status 0, headroom 0.70 or less, GPU cap 1,200 MHz, battery 35 °C or less), with the cap set before play; never back to back ([02-start-cool-checklist.md](../12-fold7-heat-fix/02-start-cool-checklist.md)) |
| Room temperature | 52% stability against "as low as 22% when the ambient temperatures were higher", no temperatures given **[F7-other: Tech Advisor's review unit]**. Genshin Impact still held 59.9 fps for 30 minutes at 29 °C **[F7-other: 163.com's review unit]**. Samsung's stated range for use is 0–35 °C **[vendor]** | The slope | About 22 °C or cooler, out of the sun |
| Case off | Nothing on a Fold 7. On a Galaxy S26 Ultra two ordinary cases scored about 20% below a thin vented one in a 20-minute stress test, while older tests found no change **[other]** (report 12). Samsung advises removing the case from a hot phone **[vendor]** | A Fold 7 comparison | Do it |
| Brightness | Inner screen: 419 cd/m² at manual maximum, 1,333 on automatic in bright light **[F7-other: Notebookcheck's review unit]**. Report 12 estimates 0.9 W (cover screen) to 1.5 W (main screen) between 200 nits and the manual maximum, scaled from other Samsung panels **[inferred]** | Watts measured on either screen | Near the middle, set by hand; Adaptive and Extra brightness off |
| Folded against unfolded | Surfaces only: open, the camera corner passed 40 °C at about 80 s; folded, the cover face read 35–37 °C late in a 10-minute run. Different faces were filmed **[F7-other: Tom's Guide's unit]**. On a Vivo X Fold 3 Pro, a different design, unfolding raised the worst stress-test loop by 33% and halved the temperature rise, one run each **[other]** (report 12) | Any performance comparison on a Fold 7 | Test both at one render resolution. Until then play open on a stand, with the back of the camera half in free air |
| Desk fan, stand, airplane mode | Nothing on a Fold 7. A lab note on another thin foldable says a little airflow "restored some performance" **[other]** (report 12) | Everything on this phone | A desk fan across the open phone is a cheap test arm; the rest is optional |

The long tables are in [notes/device-fold7-thermal-envelope.md](notes/device-fold7-thermal-envelope.md), [notes/gap-power-budget.md](notes/gap-power-budget.md), [notes/device-samsung-software-levers.md](notes/device-samsung-software-levers.md) and [notes/device-cooling-charging.md](notes/device-cooling-charging.md). Report 12 ([../12-fold7-heat-fix/README.md](../12-fold7-heat-fix/README.md)) has the owner's logs, the start routine, Samsung's settings on One UI 8 and the runs that would prove each step ([08-proof-plan.md](../12-fold7-heat-fix/08-proof-plan.md)).

## What changes against the earlier reports

| Earlier statement | Where it was made | What holds now | Evidence |
|---|---|---|---|
| The phone runs One UI 9 / Android 17 | [Report 08](../08-claude-build-plan-fold7-runtime-layer.md); [report 11](../11-claude-fact-check-of-gemini-f7rk-unified.md) | The owner's phone logs Android 16 (SDK 36). One UI 9 exists for the model and is not installed; updating is one-way. Switches described here for One UI 9 were seen on other phones | **[F7]** |
| "Expect clocks to fall within about 10–15 minutes"; throttling "after about 10–20 minutes" | [Report 06](../06-switch-2-games-natively-alongside-windows-stack.md) §3.1; [report 01](../01-windows-pc-games-on-galaxy-z-fold-7.md), recommendations | Throttling starts in the first minutes of full load **[F7-other: reviewers' stress tests]**. A policy clamp can arrive about 14 s after launch **[other]**. On the owner's phone, from a start at status 2, status 3 came after 4.7 minutes of play; a cool start has not been logged | **[F7-other]**, **[other]**, **[F7]** |
| Stress stability "roughly 45–64%"; an unsourced "48.1%" | [Report 11](../11-claude-fact-check-of-gemini-f7rk-unified.md) D7c; [report 10](../10-gemini-fact-check-of-research-archive.md) §3 | 45.4–66.9% in ten runs, median about 52%; 22% once in warmer air. The 48.1% run exists on one low-confidence page | **[F7-other: published reviews]** |
| Ocarina "about 20–26" fps after 15 minutes from 25–30 cold; "22–28 fps" sustained from 26–30 | Report 06 §3.5; report 07 §1 | Those keep 80–93% of the cold rate. A GPU-bound scene at full load keeps about half, and Ocarina then shows 20 **[inferred]**. On the owner's hot phone Kokiri gameplay ran 6.0–17.9 fps at thermal status 3 **[F7]** | **[inferred]**, **[F7]** |
| GOS may drop the GPU "to ~300 MHz" after about 10 minutes | Report 01 §6; [report 03](../03-running-recompiled-ports-and-open-questions.md) B8 | The one traced case is Samsung's SSRM service, about 14 s after launch, independent of temperature. On the owner's phone the GPU cap followed heat; whether a CPU ceiling for the app exists there is open | **[other]**, **[8E]**, **[F7]** |
| A Game Booster+ "performance profile"; a mode "forced for testing" with `cmd game mode performance` | Report 03 B8; [report 07](../07-closing-open-challenges-banana-anka.md) §3.5 | The module has only a clock limiter. The command is refused unless the app declares the mode | **[report]**, **[doc]** |
| Caps of 60, 40, 30, 24 and 20 pace evenly | Report 07 §3.5; report 11 §6 | Only at 120 Hz. 60, 30 and 20 divide both 60 and 120 Hz; 40 and 24 only 120 Hz | **[doc]**, **[inferred]** |
| Declare Samsung's library or the Performance SDK silently fails | Report 11 §4; kit patch 0002 | The Standard APK needs no declaration. Requests were held for at most 1 s, with no measured gain | **[doc]**, **[other]** |
| "test a clip-on Peltier cooler on the cover side" | Report 07 §3.5 | The heat is in the camera half | **[F7-other: reviewers' units]** |
| Bypass charging "needs the app to be added to Samsung's Gaming Hub" | Report 01 §6 | Adding a non-game app is reported not to be enough, and the one readable test found the same floor | **[report]**, **[8E]** |

## Open questions and what would settle them

| Question | What would settle it |
|---|---|
| What does the phone hold in minutes 20–30 at a cap from a cool start, and what is its own watt budget? | A 30-minute run per game at the 30 cap from a cool start, cable out; then one uncapped run ([report 07](07-proving-a-30-fps-floor.md); for Ocarina, [report 12's proof plan](../12-fold7-heat-fix/08-proof-plan.md)) |
| Does Samsung hold GameNative's clocks below the hardware maximum on a cool phone? Does Banana Native's CPU stop at 1,996 / 1,958 MHz at thermal status 0 on this phone, as on a Galaxy S25+, and why did the 22:23 log read higher caps? *Corrected 3 Dec 2026 ([the Ocarina manifest](../../kit/manifests/oot-switch2.json), `results`, 2 Dec):* partly answered: it did in build 4's session of 2 Dec (headroom 0.82, a warm start), with brief 2,227 / 2,246 **[F7]**; a rested phone is still unread. Does the Performance SDK hold a level? | The ceiling log of section 3.2 (for Banana Native, its own log) for the first two minutes from a cool start, in three arms; then with **In-Game Power Control** on (logcat tag `SamsungPerformanceDriver`) |
| Which refresh mode does each app get, cold and hot? Do Samsung's **FPS** cap and `cmd game set --fps 30` work on the owner's firmware? | `dumpsys display` with the app in front at minute 1 and minute 25; 10-minute runs of one scene with one limiter at a time |
| What are this phone's own skin thresholds, and how long does it take to cool from status 4, 3 and 2? | `adb shell dumpsys thermalservice` prints the thresholds; `f7 heat wait` records the cooling curve (report 12) |
| Does a cooler or a desk fan lift the floor? Folded or unfolded? How steep is the room effect? | A/B runs of one GPU-bound scene at one render resolution, three per arm, each from a cool start |
| Does bypass charging engage for these apps on SM-F966U1? | A flat battery percentage and a battery current near zero (the kit's power reading) over 30 minutes on a 25 W PPS charger, over wireless debugging; the charging status alone does not show it |
| Does the owner's 16 GB phone on Android 16 throttle like the reviewed 12 GB units on One UI 8? | Not answerable from published data. A Wild Life Extreme stress run on the owner's phone, from a cool start, gives today's figure |

## Sources

Fold 7 hardware, stress runs and temperatures

- T3, Galaxy Z Fold 7 review, 2025-07-16: https://www.t3.com/tech/phones/samsung-galaxy-z-fold-7-review
- GizmoChina, teardown write-up, 2025-09-04: https://www.gizmochina.com/2025/09/04/galaxy-z-fold-7-teardown-a-look-at-the-titanium-support-structure-under-the-display/
- GSMArena, Galaxy Z Fold7 specifications (read 2026-12-02) and review pages 3 and 4 (undated, 2025): https://www.gsmarena.com/samsung_galaxy_z_fold7-13826.php ; https://www.gsmarena.com/samsung_galaxy_z_fold7-review-2856p3.php ; https://www.gsmarena.com/samsung_galaxy_z_fold7-review-2856p4.php
- Notebookcheck, Galaxy Z Fold7 review, 2025-08-21 (modified 2026-10-05): https://www.notebookcheck.net/The-market-leader-strikes-back-Samsung-Galaxy-Z-Fold7-review.1093384.0.html
- Notebookcheck, Galaxy S25 Ultra review, 2025-02-28: https://www.notebookcheck.net/Samsung-Galaxy-S25-Ultra-review-The-AI-phone-relies-fully-on-artificial-intelligence-and-small-hardware-upgrades.968346.0.html
- HotHardware, Galaxy Z Fold7 review, page 2, 2025-08-04: https://hothardware.com/reviews/samsung-galaxy-z-fold7-review?page=2
- Sogi, Galaxy Z Fold7 benchmarks, 2025-07-16: https://www.sogi.com.tw/articles/reviews-samsung-galaxy-z-fold7/6265872
- Bandicoot Lab, Galaxy Z Fold 7 page, undated: https://bandicootlab.com/phone/samsung-galaxy-z-fold-7
- Tech Advisor, Galaxy Z Fold 7 review, 2025-07-25: https://www.techadvisor.com/article/2840708/samsung-galaxy-z-fold-7-review.html
- Android Headlines, Galaxy Z Fold 7 review, 2025-07-22 (modified 2026-10-30): https://www.androidheadlines.com/samsung-galaxy-z-fold-7-review
- GizmoChina, Galaxy Z Fold 7 benchmark scores, 2025-08-02: https://www.gizmochina.com/2025/08/02/samsung-galaxy-z-fold-7-antutu-geekbench-scores/
- SlashGear, Galaxy Z Fold 7 review, 2025-07-31 (updated 2025-08-25): https://www.slashgear.com/1927653/samsung-galaxy-z-fold-7-review-foldable-smartphone-features-price-release/
- Smartprix, Galaxy Z Fold7 long-term review, 2026-03-29: https://www.smartprix.com/bytes/samsung-galaxy-z-fold7-long-term-review/
- Samsung Community (UK), owner's Wild Life Extreme run, 2025-09-17: https://community.samsung.com/uk/conversations/galaxy-z-fold-z-flip/fold-7-extreme-3dmark-benchmarking-with-wildlife-extreme/eu_13231813
- IGN, Galaxy Z Fold 7 review, 2025-07-21: https://www.ign.com/articles/samsung-galaxy-z-fold-7-review
- UL Benchmarks, Galaxy Z Fold7 page (updated 2026-03-12) and 3DMark Android technical guide (undated): https://benchmarks.ul.com/hardware/phone/Samsung+Galaxy+Z+Fold7+review ; https://s3.amazonaws.com/download-aws.futuremark.com/3dmark-android-technical-guide.pdf
- Android Authority, Razr Fold benchmarks with Fold 7 temperatures (2026-05-28), Fold 7 review (2025-08-14), Galaxy S25 series performance (2025-02-06), Snapdragon 8 Elite heat (2025-01-17): https://www.androidauthority.com/motorola-razr-fold-benchmarks-3670168/ ; https://www.androidauthority.com/samsung-galaxy-z-fold-7-review-3584443/ ; https://www.androidauthority.com/galaxy-s25-series-performance-3521707/ ; https://www.androidauthority.com/snapdragon-8-elite-overheats-3510468/
- Tom's Guide, thermal camera comparison, 2026-08-04: https://www.tomsguide.com/phones/samsung-phones/i-used-a-thermal-camera-to-see-how-hot-the-galaxy-z-fold-8-ultra-gets-compared-to-the-galaxy-s26-ultra-heres-what-happened
- Digit, Galaxy Z Fold 7 review, 2025-08-14: https://www.digit.in/reviews/mobile-phones/samsung-galaxy-z-fold-7-review.html
- Mobilissimo, Galaxy Z Fold7 benchmarks, 2025-07-14: https://www.mobilissimo.ro/articole-telefoane/samsung-galaxy-z-fold7-benchmarks
- GSMArena, RedMagic 10S Pro throttling tests, 2025-06-07: https://www.gsmarena.com/redmagic_10s_pro_benchmarks_and_throttling_tests_-news-68118.php
- DroidPlay Core, game note for Ocarina (Galaxy S25 Edge runs), sections dated 2026-11-18: https://raw.githubusercontent.com/enjoyerofslop/droidplay-core/main/dm/games/0400486024DEC000/README.md
- Banana Native, game note (sections dated 2026-11-10 and 2026-11-26) and AndroidManifest.xml (branch android, read 2026-12-02), from the project's own home; copies exist elsewhere and are not sources: https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/raw/branch/android/dm/games/0400486024DEC000/README.md ; https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/raw/branch/android/android/app/src/main/AndroidManifest.xml
- GameNative discussion #2173 (Xiaomi 17T Pro), 2026-10-17: https://github.com/utkarshdalal/GameNative/discussions/2173

Power

- MyDrivers, Galaxy Z Fold7 review, 2025-07-22: https://news.mydrivers.com/1/1063/1063364.htm
- ZOL, Galaxy Z Fold7 review, 2025-07-21: https://mobile.zol.com.cn/1017/10177667.html
- 163.com, Galaxy Z Fold7 review, 2025-07-22: https://www.163.com/dy/article/K52MUL9G05168I5S.html
- Notebookcheck on Dame Tech's Galaxy S25 Ultra game test, 2025-02-06: https://www.notebookcheck.net/Apple-iPhone-16-Pro-Max-outshines-Galaxy-S25-Ultra-in-gaming-efficiency-and-thermals-with-Wuthering-Waves-and-Genshin-Impact.957565.0.html
- 快科技, Galaxy S25 Ultra game power, 2025-02-11: https://news.qq.com/rain/a/20250211A06PDV00
- Notebookcheck, Galaxy S25 review (GFXBench power of same-chip phones), 2025-03-28: https://www.notebookcheck.net/Samsung-Galaxy-S25-review-The-star-among-compact-smartphones-is-losing-ground.989246.0.html
- 9to5Google, Fold 7 battery life after updates, 2026-06-08: https://9to5google.com/2026/06/08/galaxy-z-fold-7-battery-life-updates-problems/
- Repository, read 2026-12-02: [kit/README.md](../../kit/README.md), `kit/f7kit/bench.py`, `kit/f7kit/thermal.py`, `kit/f7kit/heat.py`

The owner's phone (repository files, read 2026-12-02)

- Report 12, Fold 7 heat fix, 2 December 2026: [README.md](../12-fold7-heat-fix/README.md), [01-log-analysis.md](../12-fold7-heat-fix/01-log-analysis.md), [02-start-cool-checklist.md](../12-fold7-heat-fix/02-start-cool-checklist.md), [05-samsung-settings.md](../12-fold7-heat-fix/05-samsung-settings.md), [06-cooling-and-charging.md](../12-fold7-heat-fix/06-cooling-and-charging.md), [07-power-budget.md](../12-fold7-heat-fix/07-power-budget.md), [08-proof-plan.md](../12-fold7-heat-fix/08-proof-plan.md); the web pages behind its statements are listed in its [sources.md](../12-fold7-heat-fix/sources.md)
- Banana Native F7 builds 3 and 4, analysis of three Fold 7 logs of 1 December 2026: [banana/research/2026-12-02-build3/README.md](../../banana/research/2026-12-02-build3/README.md)
- Ocarina session records of 1 December 2026: `kit/manifests/oot-switch2.json` ("results")

Samsung and Android software

- DroidDeck issue #64 (2026-09-28; comments of 10, 15 and 31 October 2026) and pull request #1927 (2026-11-01, open on 2026-12-02): https://github.com/Droid-Deck/DroidDeck/issues/64 ; https://github.com/Droid-Deck/DroidDeck/pull/1927
- Android Headlines, SM-F976U certification, 2026-06-15: https://www.androidheadlines.com/2026/06/samsung-galaxy-z-fold-8-ultra-fcc-certification-sm-f976u.html
- Samsung Singapore, adding apps to Gaming Hub, 2026-05-14: https://www.samsung.com/sg/support/apps-services/how-to-add-and-remove-apps-in-the-gaming-hub-app/
- Samsung US, Gaming Hub and gaming options, 2026-01-14: https://www.samsung.com/us/support/answer/ANS10002536/
- Samsung UK, Game Booster settings and features, 2026-03-19: https://www.samsung.com/uk/support/apps-services/updates-to-game-booster-settings-and-features-on-the-samsung-galaxy-devices/
- Samsung UK, improving Galaxy S23 game performance (the Labs option's heat warning), 2024-02-12: https://www.samsung.com/uk/support/mobile-devices/how-to-improve-galaxy-s23-game-performance/
- SamMobile, One UI 7 Game Booster frame-rate options, 2025-02-07: https://www.sammobile.com/news/one-ui-7-game-booster-extra-frame-rate-options-mobile-gamers/
- Samsung Members community, Game Booster FPS setting and 60 Hz, 2025-03-28: https://r2.community.samsung.com/t5/Suggestions/Game-Booster-FPS-toggle-limits-games-to-60-FPS/td-p/18710898
- GSMArena, One UI 7 refresh rate for games, 2024-12-16: https://www.gsmarena.com/one_ui_7_changes_refresh_rate_settings_for_games-news-65755.php
- SammyGuru, Game Booster in One UI 8.5 (2025-11-24) and Game Booster Plus guide (2026-09-24, modified 2026-10-23): https://sammyguru.com/game-booster-one-ui-8-5-all-changes/ ; https://sammyguru.com/game-booster-plus-guide/
- Android Police, Good Lock customisations, 2026-08-30: https://www.androidpolice.com/good-lock-customizations-to-try/
- 9to5Google, disabling default frame rates for games (Pixel-only "for the time being"), 2024-10-22: https://9to5google.com/how-to-disable-default-frame-rates-for-games/
- Android Developers, refresh rates for games, FPS throttling and `uses-native-library`, undated (read 2026-12-02): https://developer.android.com/games/optimize/display-refresh-rate-change ; https://developer.android.com/games/optimize/adpf/gamemode/fps-throttling ; https://developer.android.com/guide/topics/manifest/uses-native-library-element
- AOSP main (read 2026-12-02), GameManagerShellCommand.java, GameManagerService.java, Shell AndroidManifest.xml, WritableNamespaces.java: https://android.googlesource.com/platform/frameworks/base/+/refs/heads/main/services/core/java/com/android/server/app/GameManagerShellCommand.java ; https://android.googlesource.com/platform/frameworks/base/+/refs/heads/main/services/core/java/com/android/server/app/GameManagerService.java ; https://android.googlesource.com/platform/frameworks/base/+/refs/heads/main/packages/Shell/AndroidManifest.xml ; https://android.googlesource.com/platform/frameworks/base/+/refs/heads/main/packages/SettingsProvider/src/com/android/providers/settings/WritableNamespaces.java
- GameNative master (read 2026-12-02), AndroidManifest.xml, XServerScreen.kt, SamsungPerformanceDriver.kt, PowerManager.kt, DeviceGate.kt: https://raw.githubusercontent.com/utkarshdalal/GameNative/master/app/src/main/AndroidManifest.xml ; https://raw.githubusercontent.com/utkarshdalal/GameNative/master/app/src/main/java/app/gamenative/ui/screen/xserver/XServerScreen.kt ; https://raw.githubusercontent.com/utkarshdalal/GameNative/master/app/src/main/java/app/gamenative/powercontrol/drivers/SamsungPerformanceDriver.kt ; https://raw.githubusercontent.com/utkarshdalal/GameNative/master/app/src/main/java/app/gamenative/powercontrol/PowerManager.kt ; https://raw.githubusercontent.com/utkarshdalal/GameNative/master/app/src/main/java/app/gamenative/powercontrol/autotuning/DeviceGate.kt
- GameNative, release workflow at v1.4.1, 2026-11-25: https://raw.githubusercontent.com/utkarshdalal/GameNative/v1.4.1/.github/workflows/tagged-release.yml
- Samsung Developers, Galaxy Performance SDK (1.0.0, 2020-05-15), CustomParams reference and FAQ, undated: https://developer.samsung.com/galaxy-performance/api-reference/com/samsung/sdk/sperf/CustomParams.html ; https://developer.samsung.com/galaxy-performance/faq.html
- MakeUseOf, Thermal Guardian on a Galaxy S25, 2026-11-04: https://www.makeuseof.com/samsung-galaxy-screen-dimming-sunlight-fix/
- SamMobile, Good Guardians plug-ins on One UI 9, 2026-07-08: https://www.sammobile.com/news/samsung-updates-three-good-guardians-plugins-with-one-ui-9-0-support
- Samsung Canada, Light performance profile, 2026-06-02: https://www.samsung.com/ca/support/mobile-devices/light-performance-profile-on-your-samsung-galaxy/
- SamMobile, One UI 8.5 power saving, 2025-12-09: https://www.sammobile.com/news/samsung-one-ui-8-5-power-saving-mode-changes
- Samsung Hong Kong, Priority mode, 2026-02-26: https://www.samsung.com/hk_en/support/apps-services/how-to-use-priority-mode-in-the-game-booster-app/
- XDA Forums, Galaxy Max Hz thread, post of 2026-09-06: https://xdaforums.com/t/app-galaxy-max-hz-refresh-rate-mods-screen-off-mods-qs-tiles-tasker-support-and-more.4668361/page-12

Coolers, charging and passive measures

- KryoZon, liquid and Peltier cooling (relays the Fold 6 report; 2026-06-05, modified 2026-06-17) and Galaxy S25 Ultra test with the S9 (2026-08-19): https://www.kryozon.com/blogs/cooling-hub/liquid-cooling-phone-vs-peltier-cooling-explained ; https://www.kryozon.com/blogs/cooling-hub/galaxy-s25-ultra-cooling-test-gaming-and-4k60-results-with-the-kryozon-s9
- pokde, Cooler Master Cryo review, 2024-10-11: https://pokde.net/review/cooler-master-cryo-phone-cooler-review
- UL Benchmarks, smartphone list (the Galaxy S24 FE's chip), updated 2026-03-12: https://benchmarks.ul.com/compare/best-smartphones
- Trusted Reviews, ROG Phone 9 Pro Edition review, 2024-11-19: https://www.trustedreviews.com/reviews/asus-rog-phone-9-pro-edition
- GSMArena, ROG Phone 9 Pro review, page 4, undated (late 2024): https://www.gsmarena.com/asus_rog_phone_9_pro-review-2765p4.php
- Android Central, ROG Phone 9 Pro review, 2024-11-19 (modified 2025-06-09): https://www.androidcentral.com/phones/asus-rog-phone-9-pro-review
- Android Central, Fold 7 and Qi2 (no magnets), 2025-06-03 (updated 2025-07-14): https://www.androidcentral.com/phones/samsung-galaxy/samsung-galaxy-z-fold-7-qi2-wireless-charging-support
- Samsung UK, precautions for foldable devices, 2021-10-11: https://www.samsung.com/uk/support/mobile-devices/precautions-when-using-the-galaxy-foldable-devices/
- Samsung US support, phone temperature (2024-07-24) and overheating (2026-09-03): https://www.samsung.com/us/support/answer/ANS10002887/ ; https://www.samsung.com/us/support/troubleshoot/TSG10013287/
- Samsung UK, "Pause USB PD charging when gaming" (2024-05-21) and Battery protection (2026-05-26): https://www.samsung.com/uk/support/apps-services/pause-usb-pd-power-delivery-charging-when-gaming-feature-on-your-galaxy-device/ ; https://www.samsung.com/uk/support/galaxy-battery/battery-protection-tips/
- TechWiser, Samsung bypass charging, 2024-12-24: https://techwiser.com/samsungs-bypass-charging-feature-what-is-it-and-how-to-enable-it/
- Android Police, bypass charging on a Galaxy S25+, 2026-05-16: https://www.androidpolice.com/knew-about-this-battery-saving-setting-sooner/
- Samsung Members community, Galaxy S24 FE toggle greyed out after One UI 9, 2026-10-18: https://community.samsung.com/in/conversations/galaxy-s/S24fe-Pause-USB-PD-charging-when-gaming-is-Grayed-out-after/r2_23099702
- Samsung US Community, non-Play-Store games in Gaming Hub, 2025-07-13: https://us.community.samsung.com/t5/Gaming/Non-playstore-games-in-gaming-launcher/td-p/3298272
- Techibee, OnePlus 13 bypass charging test, 2025-05-21: https://techibee.in/oneplus-bypass-charging-real-test-does-it-really-improve-gaming-performance/

Notes and fact-check files: the four notes linked above, [notes/prior-device.md](notes/prior-device.md), and the matching files in [notes/verification/](notes/verification/README.md).
