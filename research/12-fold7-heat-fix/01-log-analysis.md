# The session of 1 December 2026, read line by line

> *Corrected 3 Dec 2026:* 2 statements below were overturned by later work; each is marked where it stands.

This is the reading of the log attached to the request, stored as [logs/2026-12-01-233021-fold7-oot-banana-f7.log](logs/2026-12-01-233021-fold7-oot-banana-f7.log): Banana Native F7 (build `775548bf`, v0.3.54 plus fixes) running Ocarina of Time (Switch 2) on the Galaxy Z Fold 7 SM-F966U1, started at 23:30 local time. The same reading can be repeated on any later log with `python3 kit/f7.py heat log <file> --table`.

Line numbers are lines of that log. A skeptic re-checked every number in this file against the log and the runner's source; where the first reading was corrected, the corrected version is given.

## 1. What the log says, in short

- The phone was at Android thermal status 4 (critical) at the first reading (line 123). That reading comes before the Vulkan device exists (line 163), before the first swapchain (line 183) and before frame 1 (line 390, 11.7 s). This session's rendering did not cause it.
- All 26 five-second summaries read thermal status 4. The session lasted about 150 seconds and ended with `stopped by the user` (line 1598). There is no crash or kill line.
- The CPU was capped at 960 of 3,532 MHz (the six performance cores) and 1,017 of 4,473 MHz (the two prime cores) at the start. 1,017 MHz is the lowest clock the prime cores have.
- The GPU was capped at 160 or 222 MHz in every summary. Those are the two lowest of the Adreno 830's 15 clock steps; the top step on this phone is 1,200 MHz (the morning session's log read 1,200 as play began).
- Menus, the opening movie and the title held 28 to 30 fps even so: they need 0.4 to 7.9 ms of GPU time a frame.
- The first 3D scene (2,400 to 3,100 draws a frame) ran at 2.8 to 4.6 fps with 209 to 346 ms of GPU time a frame.
- Thermal headroom (1.0 is the point where severe throttling starts) read 1.16 at launch (a forecast 10 s ahead) and 1.13 in the first summary, fell to 1.05 by about two minutes, and read 1.04 to 1.05 in the last six summaries. The phone cooled slowly while the game ran throttled. The flat end is 26 seconds long, coincides with the unfolding and with the CPU clocks coming back, and is too short to say the cooling had stopped.

## 2. How to read the runner's heat lines

| Line | Written by | What the numbers are |
|---|---|---|
| `[overlay] throttle red: thermal status 4, headroom 1.16, CPU caps (MHz) 960/3532 1017/4473` | the launcher's overlay, once at start and again whenever the dot changes colour | Android's thermal status (0 none, 1 light, 2 moderate, 3 severe, 4 critical); headroom forecast 10 s ahead; each CPU pair is cap / top clock |
| `[vk] pace up to frame N (5.0 s): … thermal 4, headroom 1.13; CPU MHz 960/960 1017/1017; GPU MHz 160/160` | the game host, every 5 s | headroom now (no forecast); each CPU pair is clock now / cap; the GPU pair is clock now / thermal cap. The second GPU number equals the top clock when nothing caps it. *Corrected 3 Dec 2026 (`kgsl_pwrctrl.c` lines 532–542, `max_gpuclk_show`, in the Galaxy S25+ kernel source, commit `aa4ef59`, read 3 Dec 2026; [L1-9](evidence/L1-the-session-log-of-1-december-2026.md)'s re-check; chain D5.19, D11.10):* the GPU pair is the clock now / KGSL's `max_gpuclk`, which is the stricter of the thermal (cooling-device) and PM QoS caps, and the top clock when neither caps. A user `max_pwrlevel` cap lowers only the first number. That is the S25+ kernel's code; this phone's kernel is unread, so for the Fold 7 it is [inferred] |
| `GPU clock floor KGSL 100 % (0)` inside the pace line | the game host | the way the floor is applied, the percentage last asked for, and the kernel's answer (0 means accepted) |
| `[nvn] on-screen … brightness -1.00; thermal -1` | the game host | not a reading: these two hooks exist only for iOS, so on Android they print -1 |

The dot is red from thermal status 2, from headroom 1.0, or when the main CPU cluster is capped below 65 % of its top clock.

## 3. Every five-second summary

| At (s) | Log line | fps | GPU busy (ms, median) | Recording (ms) | Draws | Headroom | CPU caps (MHz) | GPU cap (MHz) | Panel (Hz) |
|---|---|---|---|---|---|---|---|---|---|
| 17 | 484 | 27.7 | 0.4 | 2.4 | 1 | 1.13 | 960 / 1017 | 160 | 121 |
| 22 | 572 | 29.3 | 0.9 | 2.7 | 2 | 1.13 | 960 / 1017 | 160 | 30 |
| 27 | 644 | 28.2 | 1.3 | 2.3 | 2 | 1.13 | 960 / 1017 | 160 | 30 |
| 32 | 674 | 30.2 | 1.3 | 2.4 | 2 | 1.13 | 960 / 1017 | 160 | 30 |
| 37 | 712 | 30.0 | 1.3 | 2.2 | 2 | 1.13 | 960 / 1017 | 160 | 30 |
| 42 | 724 | 30.2 | 2.6 | 2.3 | 17 | 1.12 | 960 / 1017 | 160 | 30 |
| 47 | 753 | 30.0 | 2.6 | 1.9 | 19 | 1.12 | 1152 / 1401 | 160 | 30 |
| 52 | 768 | 30.0 | 2.6 | 1.6 | 19 | 1.11 | 1555 / 1689 | 160 | 30 |
| 57 | 803 | 30.0 | 7.9 | 2.7 | 43 | 1.09 | 1785 / 1689 | 160 | 30 |
| 62 | 853 | 29.8 | 1.1 | 1.6 | 12 | 1.09 | 1785 / 1689 | 160 | 30 |
| 68 | 961 | 21.6 | 1.1 | 13.4 | 43 | 1.09 | 1555 / 1689 | 160 | 30 |
| 73 | 1131 | 5.7 | 27.4 | 172.0 | 1200 | 1.10 | 1363 / 1401 | 160 | 30 |
| 78 | 1185 | 6.8 | 129.5 | 134.9 | 795 | 1.10 | 960 / 1017 | 160 | 30 |
| 84 | 1208 | 3.8 | 118.6 | 250.4 | 915 | 1.11 | 960 / 1017 | 160 | 30 |
| 92 | 1246 | 0.5 | 133.4 | 618.3 | 2751 | 1.10 | 960 / 1017 | 160 | 121 |
| 97 | 1297 | 3.1 | 304.8 | 318.9 | 2792 | 1.09 | 1152 / 1401 | 160 | 121 |
| 103 | 1341 | 3.3 | 303.5 | 306.7 | 2667 | 1.08 | 1363 / 1401 | 160 | 30 |
| 108 | 1359 | 3.0 | 303.4 | 334.0 | 2948 | 1.07 | 1555 / 1689 | 160 | 30 |
| 113 | 1382 | 2.8 | 346.3 | 351.3 | 3134 | 1.07 | 1785 / 1689 | 222 | 121 |
| 118 | 1401 | 4.4 | 221.4 | 228.8 | 2440 | 1.06 | 1785 / 1689 | 160 | 121 |
| 123 | 1444 | 4.5 | 209.0 | 220.7 | 2424 | 1.05 | 1996 / 1958 | 222 | 30 |
| 128 | 1464 | 4.6 | 210.7 | 215.2 | 2455 | 1.05 | 1996 / 1958 | 222 | 30 |
| 134 | 1518 | 4.1 | 210.1 | 245.8 | 2409 | 1.05 | 1996 / 1958 | 160 | 120 |
| 139 | 1546 | 3.5 | 284.8 | 287.9 | 2807 | 1.05 | 1785 / 1689 | 160 | 120 |
| 144 | 1574 | 3.5 | 255.7 | 287.7 | 3041 | 1.04 | 1996 / 1958 | 222 | 120 |
| 149 | 1590 | 3.5 | 288.6 | 285.0 | 2820 | 1.05 | 1785 / 1689 | 160 | 120 |

Thermal status is 4 in every row. "Recording" is the time the host takes to turn one game frame into Vulkan calls, including the time it waits for the GPU.

## 4. Timeline

| Time (s) | Lines | What happened |
|---|---|---|
| 0 | 1–122 | The app starts |
| first seconds | 123 | First heat reading: status 4, headroom 1.16, CPU capped at 27 % and 23 % of top clock |
| 11.7 | 390 | Frame 1 (450 ms, one pipeline compiled on the frame path) |
| 11.3 | 361–365 | Pipeline cache read (66.5 MB); background compile ("prewarm") starts on a list of 3,469 pipelines |
| 12–18 | 484 | Boot screens, 1 draw a frame, 27.7 fps |
| 18–58 | 529, 572–803 | Opening movie through the phone's hardware AV1 decoder, 28 to 30 fps |
| 21 onward | 654–1597 | Cache-miss pipeline compiles, one at a time, with almost no break until the end |
| 58–66 | 853, 961 | Menus, 30 fps |
| 66–92 | 1000–1275 | The first 3D scene loads: 2.6 CPU cores busy on average, 563 MB of files read, 660 MB of textures uploaded |
| 72 | 1124 | 909 MiB of memory available; 3,994 MiB in compressed swap |
| 85–92 | 1217–1241 | The app is in the background for about 7 s, then continues |
| 92–129 | 1246–1464 | Heavy 3D scene on the cover screen, 2.8 to 4.6 fps |
| 129 | 1466–1478 | The picture moves to the 2184 x 1968 main screen: the phone was unfolded here |
| 131 | 1487 | 4,421 MiB of the game's own memory is in compressed swap; 1,145 MiB is resident |
| 130–149 | 1518–1590 | Same scene on the main screen, 3.5 to 4.1 fps |
| 150 | 1598 | Stopped by the user |

The log has no scene names or button presses, so it cannot say whether the heavy scene was gameplay or the title's own 3D scene.

## 5. Why 3 to 5 fps

**The GPU clock is the main reason.** In the heavy scene the frame time equals the GPU's busy time.

| GPU clock | GPU busy a frame | Frame rate seen | Same work at 1,200 MHz, this phone's top step (scaled by clock) |
|---|---|---|---|
| 160 MHz | 285 to 305 ms | 3.0 to 3.5 fps | 38 to 41 ms |
| 222 MHz | 209 to 211 ms | 4.5 to 4.6 fps | 39 ms |

Both clock steps give the same full-clock figure, which is the log's own check that GPU time follows the clock. That is about 20 fps on this runner, whose frames last a whole number of 60 Hz ticks (this game holds 60, 30 or 20 fps). The same game on another Adreno 830 device at full clock needed 28 to 31 ms in Kokiri Forest (a different driver and view, so not a like-for-like figure).

*Corrected 5 Dec 2026 ([report 13](../13-measurement-gaps/MERGE.md), section 3, item 1, from its fact-checked error-bars-25 and -26; [chain link 7](../../chain/07-thirty-fps-floor.md), D7.33; the exam's second sitting):* the log has no such check. Its 11 heavy windows (GPU busy over 200 ms) read 210–305 ms on lines that say 160 MHz and 209–346 ms on lines that say 222; the times sort by view (about 2,400 draws against 2,700–3,100), not by clock, and the table above uses 7 of the 11. Scaled to 1,200 MHz they give 28–64 ms (16–36 fps), or 38–47 ms if the clock reading lags one window, so about 20 fps is a lead and 30 is not excluded. Nor do frames last a whole number of 60 Hz ticks: the caps are 60, 30 and 20, and at a 30 cap a late frame shows at the panel's next refresh, an uneven 20–29 fps on a 60 or 120 Hz panel and at least 66.7 ms on a 30 Hz one. This log's pace lines read the panel at 30.16–30.17 Hz on 17 of 26 lines and 120.0–120.7 Hz on 9. The first reading at full clock came on 4 Dec: with every cap at its top, the village view (about 3,090 draws) took 48.5 ms of GPU a frame and ran 11–12 fps, as the driver's CPU-side recording (88.8 ms a frame) set the frame (staged in [chain-inbox](../../chain-inbox/2026-12-04-fold7-runs/data.md), RD32, and [the grading of 4 Dec](../../chain-inbox/2026-12-04-grading/README.md), GRD4).

**The CPU caps are a second limit.** With the caps at 1.7 to 2.0 GHz the host's CPU work alone took 75 to 94 ms a frame, which allows 11 to 13 fps. That figure is inflated by this session's own troubles (a compile thread running beside the game, memory being swapped): the runner's notes record 20 to 24 fps for this game at a 1,996 MHz cap on the same chip.

**What it means for the targets.** By the log's own scaling, 20 fps (50 ms) needs the GPU allowed to about 950 MHz in this scene, and 30 fps (33 ms) would need more than the phone's top clock. The scaling may overstate the cost, because the two lowest clock steps also run the memory bus at its lowest step; the handheld's 28 to 31 ms says 30 fps may just fit at full clock. Either way a GPU held near its top clock is more than this phone can cool for 30 minutes, so the outdoor target also needs less work per frame, not only a cool phone ([07-power-budget.md](07-power-budget.md)).

## 6. What was making heat during the session

| Workload | Size in this session | Evidence |
|---|---|---|
| Background pipeline compiles (prewarm) | 1,930 of 3,469 pipelines made; 199 cache misses took 120.8 s (median 453 ms, longest 6.4 s); never finished. By 85 s the compile thread had used 52 of the app's 178 CPU-seconds, more than any game thread | lines 365, 581, 654–1597, 1229, 1585 |
| Scene load | 66 to 92 s: 2.6 busy cores on average, 3 to 5 at first; the CPU caps fell back from 1,785 to 960 MHz right after | lines 1000–1275 |
| Memory compression | Memory available fell from 4,502 to 909 MiB; compressed swap in use grew from 625 to 8,443 MiB between the first frame and 131 s, about two minutes | lines 368, 384, 1124, 1487 |
| GPU clock floor | The runner asked for the highest allowed GPU clock on every pace line, and the kernel accepted. With the cap already at the bottom step this changed nothing here. On a cool phone the request is for the top clock in every scene; whether Samsung's driver build lets it hold has not been measured on this phone | lines 147, 148, 240 and every pace line |
| Movie, audio, sensors | Small: hardware video decoding, audio 2 to 7 % of one core, gyroscope at 233 samples a second | lines 529, 439 |

Two details matter for the fix:

- Only one compile ran at a time, because less than 4,608 MiB of memory was available (4,374 MiB when the compiles began); our build then allows a single background compile, one more for each further 512 MiB, and four from 5,632 MiB. Short memory stretched the compile work across the whole session.
- The first 1,670 pipelines came out of the cache in 3.6 s. Once the cache is complete, a start costs seconds, not minutes.

## 7. Headroom in degrees

Android computes headroom from the skin-temperature sensor on a 30-degree scale: 1.0 is the severe threshold, and 0.1 is 3 °C. This is read in Android's source; Samsung's copy is assumed to match. *Corrected 7 Dec 2026:* it does: the Fold 7's own dumps of 3 and 5 Dec hold headroom thresholds 0.83, 0.90, 1.00 and 1.07 for skin 40, 42, 45 and 47 °C, which is (skin − 15) / 30 (chain D5.57, D5.251).

| Reading | Degrees past the severe threshold | If the Fold 7 uses the Galaxy S25 Ultra's thresholds (severe 45 °C) |
|---|---|---|
| 1.16 at launch | 4.8 °C | about 49.8 °C |
| 1.13 at 17 s | 3.9 °C | about 48.9 °C |
| 1.05 from 123 s | 1.5 °C | about 46.5 °C |

The Fold 7's own thresholds are not public. `adb shell dumpsys thermalservice` prints them without root; that reading is the first item of the proof plan ([08-proof-plan.md](08-proof-plan.md)). *Read 3 Dec 2026 ([the dump](logs/2026-12-03-thermalservice.txt), lines 33–35; staged RD1):* skin light 40, moderate 42, severe 45, critical 47 °C, at headroom 0.8333, 0.90, 1.00 and 1.0667.

## 8. The day's sessions side by side

The same phone ran the game at least four times on 1 December, and every start has a thermal reading: 2, 2, 3 and 4. The 08:05 session is known from its record in the game's manifest, read from that session's log; that record came with pull request #1 (`claude/oot-fold7-first-session`); the merge of 2 December dropped it from the default branch's copy of the manifest, and it was restored there on 3 December (the first `results` entry). The 22:23 and 23:20 sessions were first known only from records too, which split the 22:23 log into two runs and missed 23:20; on 2 December both logs were read with `python3 kit/f7.py heat log` and in the F7 build's analysis ([banana/research/2026-12-02-build3/](../../banana/research/2026-12-02-build3/README.md)), and the rows below are from them. Those two logs are the owner's and are not stored in this folder.

| Session | Start | During play | GPU clock | Frame rate |
|---|---|---|---|---|
| 08:05, official v0.3.54, 19 minutes | thermal status 2 five seconds after launch; 8.5 GB already in compressed swap | status 1 to 2 for the first 4.7 minutes of play, then status 3 (headroom 0.97 to 1.03) | 1,200 MHz as play began; 607 to 967 at status 2; 389 to 607 at status 3 | light scenes 29.7 fps median; open scenes 17.7; 26.6 at status 2 and 20.7 at status 3 |
| 22:23, F7 build `fa69b84`, 83 s, the first save load on an empty pipeline cache | thermal status 2, headroom 0.89 | status 2 throughout; CPU caps down to 1,363 MHz; Android closed the game for memory during the save load (a 35.7 s frame, MemAvailable 1,554 MiB, 2,324 MiB of the game in swap). *Corrected 3 Dec 2026 (chain D5.12; the build 3 analysis, step 21):* Android closed it after that 35.7 s frame, during which the app had gone to the background, and the log stops without a crash or GPU-hang line [F7]; that memory was the cause is [inferred] | 443 to 660 MHz (the running clock equalled the cap) | menus 29.9 median; the save load 10.9, then 1.9 |
| 23:20, F7 build `fa69b84`, 81 s | thermal status 3, headroom 1.00 | status 3 throughout; CPU caps down to 960 / 1,017 MHz during a compile burst | 443 to 660 MHz (607 at most in play) | menus 30.0 median; light scenes (100 to 999 draws) 15.0 median of 2 windows, 12.2 and 17.9; open scenes (1,000 draws or more) 8.6 median, 6.0 to 15.6, GPU-bound |
| 23:30, F7 build `775548bf`, 2.5 minutes (this file) | thermal status 4, headroom 1.16 | status 4 throughout | 160 to 222 MHz | menus 28 to 30; 3D scene 2.8 to 4.6 |

No recorded start that day was cool. Together they give this phone's ladder so far:

| Thermal status | GPU clock allowed | Share of the 1,200 MHz top |
|---|---|---|
| 0 | not yet observed on this phone | — |
| 1 | no cap recorded; 1,200 MHz was read once, as play began in the morning session at status 1 or 2 | all, once |
| 2 (moderate) | 607 to 967 MHz in play in the morning session; 443 to 660 MHz through the 22:23 session's menus and save load | 37 to 81 % |
| 3 (severe) | 389 to 607 MHz in play (the morning and 23:20 sessions); 660 in the 23:20 session's menus | 32 to 55 % |
| 4 (critical) | 160 to 222 MHz | 13 to 19 % |

So thermal status 2 already takes a fifth to nearly two thirds of the GPU. The targets need status 0 or 1 for the whole session.

The CPU caps never went above 1,996 / 1,958 MHz in this log. A Galaxy S25+ running this runner logged the same pair at thermal status 0 (headroom about 0.80); the research notes hold a second such line from a Galaxy S25 (headroom 0.62) that was not re-checked. That pair is most likely a ceiling Samsung keeps on the app while it is in front, not a heat step: about 57 % and 44 % of the two clusters' top clocks. It is not a fixed ceiling at every start: the 22:23 session's overlay line read 2,227 / 2,246 MHz at thermal status 2, above the pair. The runner's dot turns red below 65 %, so on this phone the dot can be red with no heat at all. The pair says nothing the other way either: this log has it at thermal status 4 (lines 1444 to 1574).

The readings do not fit one simple threshold table: status 3 was seen at headroom 0.97 while warming, and status 4 was still held at 1.04 while cooling. Samsung's heat manager either holds a status for a while as the phone cools or uses more than one sensor.

## 9. What this log cannot tell

- Any temperature in degrees, the battery level, or whether the phone was charging. The overlay shows them on screen but does not write them to the log.
- Why the phone was at status 4 before launch. The one earlier run that evening with a reading began at status 2; no recorded start that day was cool.
- At which headroom this phone changes status. Section 8 has the points seen so far.
- Whether the phone was in a case, the room temperature, the screen brightness.
- Power in watts.
- The fold state, except through the picture size.

[04-build-changes.md](04-build-changes.md) lists the log lines our build should add so the next log answers these.

## 10. What a passing log looks like

A 30-minute run that meets the targets shows, on the same lines as this log: a first `[overlay] throttle` line with thermal status 0 and headroom 0.70 or less; `thermal` 0 or 1 on every five-second line; a headroom that levels off below about 0.90; the second `GPU MHz` number at 1,200 and the CPU caps at 1,996 / 1,958 or higher throughout; 29 fps or more in light scenes and 19.5 or more outdoors; on F7 build 3 or later `GPU clock floor KGSL 0 % (0)` in menus and loading and `KGSL 100 % (0)` in play (an older build with `DM_VK_GPU_FLOOR=0`: `KGSL 0 % (0)` everywhere); either `prewarm: off` or a `prewarm:` completion line early, and no `took … ms (prewarm)` lines during play.

The full pass table, with the reason for each mark, is in [08-proof-plan.md](08-proof-plan.md), section 3. `python3 kit/f7.py heat log <file>` judges the start line and, on every five-second line, the thermal status, the CPU and GPU caps and the headroom, and prints a heat verdict. A frame rate under its mark is printed as `[SLOW]` and does not change that verdict.
