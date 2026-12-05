# Proof plan: how to show the heat fix works

> *Corrected 3 Dec 2026:* 2 statements below were overturned by later work; each is marked where it stands.

Nothing in this folder has been measured on the Fold 7 from a cool start. This file lists the runs that settle it, in order, with what to hold fixed, what to read and what counts as a pass.

The readings come from the summary the runner writes to its log every five seconds (a line that starts `[vk] pace up to frame`), called the five-second line below. It ends with `thermal N, headroom H; CPU MHz now/cap now/cap; GPU MHz now/cap`.

Every run except J can be played with the phone alone: the runner's own log holds thermal status, headroom, clocks and frame rates. Battery temperature and the plug state are not in the log yet, so note them from the overlay at the start and at the end. The verdict (`f7 heat log`) needs a computer, or a Claude session given the shared log. Run J and the adb readings of section 2 need a PC with adb, which also adds degrees, watts and thresholds.

## 1. Rules for every run

1. Start only when the phone passes the start check ([02-start-cool-checklist.md](02-start-cool-checklist.md)): thermal status 0, headroom 0.70 or less, the GPU cap at 1200, battery 35 °C or less, CPU pair not below 1996 / 1958. *Corrected 5 Dec 2026 (the grading of 4 Dec, 03, P1; staged GRD5, GRL3, CPD1; `chain verify` V1, V10):* no CPU pair is a pass mark. Run E (4 Dec) had 1,996–2,745 MHz caps and a GPU cap down to 832 MHz in Link's house at thermal status 0, near its 30 cap, and every cap at its top on the porch at status 2: the caps follow the app's load as well as heat. Read them with the game closed: the start check (`heat check`) now waits for every CPU cluster at 85 % of its top clock or more and the GPU at its top, and excuses no pair.
2. Unplugged, case off, other apps closed, the phone restarted that day.
3. Same save, same spot, same route. One light scene (Link's house or a menu) and one outdoor scene (Kokiri Forest or Hyrule Field).
4. Do not leave the app during a run. On 1 December the game's memory in compressed swap grew by 3.2 GiB between two readings a minute apart that included about 7 s in the background. The log cannot say how much of that the switch caused, so keep it out of the test.
5. Change one thing between runs.
6. Write down: date and time, room temperature, folded or open, stand or hand, brightness, the app's build tag, the settings line from the log, and the Extra environment lines.
7. After the run: open the game's page (tap its card) › Storage › **Share log**, or Settings › Help › Share log for the newest log. Then, on a computer or in a Claude session, `python3 kit/f7.py heat log <file> --table`.

A run that starts at thermal status 2 or worse is not a measurement. Throw it away.

## 2. Readings to take once

| Reading | How | Why |
|---|---|---|
| The phone's own heat thresholds | `adb shell dumpsys thermalservice`, once rested and once warm. Keep the lines under "Temperature static thresholds from HAL" and "Temperature headroom thresholds" | Turns headroom into degrees for this phone. Until then the figures come from a Galaxy S25 Ultra (light 40, moderate 42, severe 45, critical 47 °C) |
| Rested values | `python3 kit/f7.py heat check` after the phone has sat unused for an hour | Shows whether headroom 0.70 and battery 35 °C are sensible limits for this phone |
| Firmware | Settings › About phone › Software information: One UI version, build number | The log says Android 16; the build decides which Samsung controls exist |
| What One UI thinks the app is | `adb shell cmd game list-modes dev.nxnative.android.f7`, and whether the app appears in Gaming Hub | Decides which Samsung settings apply ([05-samsung-settings.md](05-samsung-settings.md)) |
| Top GPU clock | The second `GPU MHz` number on a five-second line at thermal status 0 | The morning log of 1 December read 1,200 MHz; confirm it |
| The app's CPU ceiling | The `CPU MHz` pair on a five-second line at thermal status 0 | A Galaxy S25+ read 1996 / 1958 at thermal status 0. If the Fold 7 does too, that pair is the pass mark, not the top clocks. *Corrected 3 Dec 2026 ([the Ocarina manifest](../../kit/manifests/oot-switch2.json), `results`, 2 Dec):* the Fold 7 did, in build 4's session of 2 Dec (headroom 0.82, a warm start), with brief 2,227 / 2,246; confirm it from a cool start. *Corrected 5 Dec 2026 (run E of 4 Dec; staged GRD5, GRL3):* no pass mark: the pair is no fixed ceiling, as it rose to 3,532 / 4,473 at status 0–2 while the game missed its target. The grading of 4 Dec asks to drop it from this test, `heat.py` and `heatlog.py` ([fix list](../../audit/2026-12-04-grading/03-platform-heat-measurement.md), item 1; not done yet) |

## 3. The pass test

Each target is "for 30 minutes", so the full test is two sessions with the cool profile ([03-runner-cool-profile.md](03-runner-cool-profile.md)), each from a cool start: 30 minutes in the light scene, and 30 minutes outdoors. A shorter first try is one session with 10 minutes in the light scene and 20 outdoors. It can fail a target; it cannot prove one.

| Reading in the log | Pass |
|---|---|
| First `[overlay] throttle` line | thermal status 0, headroom 0.70 or less (the colour may be red from Samsung's CPU ceiling alone) (*corrected 5 Dec 2026*, staged GRL3: the caps follow the app's load as well as heat, so the colour does too) |
| `thermal` on the five-second lines | 0 or 1 on every line |
| `headroom` | levels off below about 0.90. That is where status 2 begins on the Galaxy S25 Ultra's table; replace it with this phone's own moderate threshold once `dumpsys thermalservice` gives it |
| `GPU MHz` second number (the thermal cap). *Corrected 3 Dec 2026 (chain D5.19; [01](01-log-analysis.md), section 2):* the stricter of the thermal and PM QoS caps; a user cap shows only in the first number | 1200 at the start; during play it stays at 1020 or more (85 % of 1200, the heat tool's rule). *Corrected 5 Dec 2026 (the grading of 4 Dec, 03, P1; staged GRD5, GRL3, CPD1; `chain verify` V1, V10):* not a pass mark in play: run E's house held a median 29.5 fps against its 30 cap with the GPU cap at 832–967 MHz at status 0. Record it beside the load; heat is judged by thermal status and headroom |
| `GPU MHz` first number (the clock now) | rises to what the scene needs. Stuck far below the second number while fps is under target would be a system cap that is not thermal |
| `CPU MHz` caps | stay at 1996 and 1958 or higher (Samsung's ceiling for the app; a lower pair is heat). *Corrected 5 Dec 2026 (the grading of 4 Dec, 03, P1; staged GRD5, GRL3, CPD1; `chain verify` V1, V10):* withdrawn: no fixed ceiling, and a pair is not heat by itself (above). Record the caps beside the load |
| fps, light scene, 30 cap | 29 or more |
| fps, outdoors, 20 cap | 19.5 or more |
| `GPU clock floor` | F7 build 3 or later: `KGSL 0 % (0)` in menus and loading, `KGSL 100 % (0)` in play (the floor follows the frame; the KGSL line at the start says so). An older build with `DM_VK_GPU_FLOOR=0`: `KGSL 0 % (0)` everywhere |
| `prewarm:` | either `prewarm: off` or a completion line early in the log, and no `took … ms (prewarm)` lines during play |
| `[mem] rss` lines | MemAvailable above about 2 GiB (what an 8 GiB start leaves after the game's roughly 6 GiB), and swap in use not climbing after the first scene load |

`f7 heat log` prints HOT, WARM or COOL. It judges the start line and, on every five-second line, the thermal status, the CPU caps against 1996 / 1958, the GPU cap against 85 % of the top clock and the headroom. COOL is the pass on heat. *Corrected 5 Dec 2026 (the grading of 4 Dec, 03, P1; staged GRD5, GRL3, CPD1; `chain verify` V1, V10):* it now judges heat by the thermal status and the headroom only, and reports the CPU and GPU caps as notes, with how the capped windows split between light and open scenes; only a log with no thermal status is judged by its caps. It prints WARM also for a known heat maker in the log: the GPU clock floor held at 100 % (a build-3 floor that follows the frame is not one), long compiles beside the game, or short memory. A frame rate under its mark is printed as `[SLOW]` and does not change the heat verdict. The first `GPU MHz` number is not judged: read it in the `--table` output.

Passing in the light scene and failing outdoors is the expected first result of run C. Go on to runs D and E.

## 4. The runs, in order

| Run | Question | Arms | Read | Decide |
|---|---|---|---|---|
| A | Does a cool start alone change the picture? | The 1 December settings, cool start. *Corrected 3 Dec 2026:* those of the 08:05 session, the one full record (Recommended, cap 30, Draw distance 150, Fog Light); at 23:30 Draw distance was left to the game (chain O9.2) | The first five minutes of five-second lines | If the GPU cap is at the top clock and the opening holds 30 fps, the start state was the main fault |
| B | What does the GPU clock floor cost? | On F7 build 3 or later: `DM_VK_GPU_FLOOR_AUTO=0` (the old fixed floor) against no line (the floor follows the frame); on an older build: `DM_VK_GPU_FLOOR=0` against no line. Same light scene, 10 minutes each | First `GPU MHz` number in menus, headroom slope, fps | Keep 0 if fps is the same and the clock or the slope is lower. Watch for 20 fps sticking after a menu |
| C | Does the cool profile hold outdoors? | Cap 20, Draw distance Medium, prewarm finished or off | The pass test | If headroom does not level off below about 0.90, or thermal status reaches 2, go to D and E |
| D | Folded or open? | Folded on a stand against open on a stand, 15 minutes each, order A B B A, same brightness | Headroom at minute 15, GPU cap, fps | Recommend the posture with the lower headroom at the same fps |
| E | What does airflow or a cooler buy? | Still air, desk fan, Peltier cooler in low mode | Headroom slope, minutes to thermal status 2, fps at minute 30 | Keep the cheapest arm that passes the pass test outdoors |
| F | Keep cave walls outdoors | On (every 3rd report), `DM_VK_OQ_SPLIT_EVERY=4`, off | fps, render passes a frame, flicker seen | Use the lightest setting whose flicker is acceptable in open fields |
| G | Charging | Unplugged; plugged with Battery protection holding 80 %; plugged and charging | Battery temperature (from the overlay by hand, or `f7 bench` on a PC), headroom slope, fps | Confirms the unplugged rule; shows whether the charge limit is a usable fallback |
| H | Samsung's view of the app | Not a game against classed as a game (Game Booster+ › Game category settings) | CPU caps and GPU cap at thermal status 0 to 2, fps | Keep whichever holds the targets with the lower headroom |
| I | Samsung's ceilings | Light performance profile (app not a game). Only if the phone turns out to be on One UI 8.5 and Game Booster+ shows "AP clock limitation": one more arm with both sliders at a noted position (app a game) | fps in both scenes, headroom slope; for the sliders, the CPU and GPU caps on the five-second lines, to learn what a position means | Keep only what still meets 30 and 20 fps |
| J | Cool-down time | From the end of a run (game stopped) to the start check passing: folded in case, open and bare, open with a fan | `f7 heat wait` records the curve | Sets the real waiting time between runs |
| K | Hot threads off the prime cores | `DM_VK_AFF_ALL=63` against none | Second `CPU MHz` pair, "waited for a core", fps, headroom slope | Keep only with the same fps and a lower slope |

Runs A to C answer whether settings and habits are enough. D and E answer what physical cooling adds. The rest tune.

## 5. With a PC

```
python3 kit/f7.py heat check              # is the phone cool enough to start?
python3 kit/f7.py heat wait --max-min 30  # wait until it is; records the cooling curve
python3 kit/f7.py bench ...               # during play: skin and battery temperature, clocks, battery power every 5 s
python3 kit/f7.py heat log <log> --table  # after play: the verdict and every five-second line
```

- Use wireless debugging and play unplugged. A USB cable charges the phone, and battery power readings are only valid on battery.
- Watts: `bench` records battery current times voltage. Targets from [07-power-budget.md](07-power-budget.md): light scenes at or under 2.5 W, outdoors at or under 3.5 W in still air.
- `adb shell cmd thermalservice override-status 3` makes Android report "severe" to apps without changing any temperature or clock. It is useful only to test the heat governor in our build; run `adb shell cmd thermalservice reset` afterwards (`heat check` says so if an override is still set). It is not a fix.

## 6. Without a PC

- The overlay is the gauge: the battery temperature and the CPU lines (on by default; if they are missing, turn them on in Settings › Display › Overlay or in the in-game panel › Display). The dot is not: on this phone it is expected to be red even when cool ([02-start-cool-checklist.md](02-start-cool-checklist.md)).
- In-game panel (the phone's Back, or a swipe in from the right edge) › Controls › **Show the log over the game** puts the five-second lines on screen.
- Tap **Pause the game** for two seconds every five minutes. Each pause writes the CPU time used since the last one and the six busiest threads.
- Good Guardians › Thermal Guardian shows a 24-hour temperature graph with its threshold, and which apps were running when the phone was warm.
- Share the log after each run. A Claude session can run `f7 heat log` on it.

## 7. Results go here

Add each run's numbers to the game's manifest (`kit/manifests/oot-switch2.json`, `results`) with the start state (thermal status, headroom, battery temperature, plugged or not, folded or open, room temperature) beside the frame rates. A result without its start state cannot be compared with the next one.
