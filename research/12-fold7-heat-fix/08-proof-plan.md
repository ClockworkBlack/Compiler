# Proof plan: how to show the heat fix works

Nothing in this folder has been measured on the Fold 7 from a cool start. This file lists the runs that settle it, in order, with what to hold fixed, what to read and what counts as a pass.

Every run can be done with the phone alone: the runner's own log holds the readings. A PC with adb adds degrees, watts and thresholds.

## 1. Rules for every run

1. Start only when the phone passes the start check ([02-start-cool-checklist.md](02-start-cool-checklist.md)): thermal status 0, battery 35 °C or less, CPU pair not below 1996 / 1958.
2. Unplugged, case off, other apps closed, the phone restarted that day.
3. Same save, same spot, same route. One light scene (Link's house or a menu) and one outdoor scene (Kokiri Forest or Hyrule Field).
4. Do not leave the app during a run. On 1 December, between the memory readings before and after seven seconds in the background, 3.3 GiB more of the game went to compressed swap.
5. Change one thing between runs.
6. Write down: date and time, room temperature, folded or open, stand or hand, brightness, the app's build tag, the settings line from the log, and the Extra environment lines.
7. After the run: game page › ⋯ › **Share log**, then `python3 kit/f7.py heat log <file> --table`.

A run that starts at thermal status 2 or worse is not a measurement. Throw it away.

## 2. Readings to take once

| Reading | How | Why |
|---|---|---|
| The phone's own heat thresholds | `adb shell dumpsys thermalservice`, once rested and once warm. Keep the lines under "Temperature static thresholds from HAL" and "Temperature headroom thresholds" | Turns headroom into degrees for this phone. Until then the figures come from a Galaxy S25 Ultra (light 40, moderate 42, severe 45, critical 47 °C) |
| Rested values | `python3 kit/f7.py heat check` after the phone has sat unused for an hour | Shows whether headroom 0.70 and battery 35 °C are sensible limits for this phone |
| Firmware | Settings › About phone › Software information: One UI version, build number | The log says Android 16; the build decides which Samsung controls exist |
| What One UI thinks the app is | `adb shell cmd game list-modes dev.nxnative.android.f7`, and whether the app appears in Gaming Hub | Decides which Samsung settings apply ([05-samsung-settings.md](05-samsung-settings.md)) |
| Top GPU clock | The second `GPU MHz` number on a pace line at thermal status 0 | The morning log of 1 December read 1,200 MHz; confirm it |
| The app's CPU ceiling | The `CPU MHz` pair on a pace line at thermal status 0 | Two Galaxy S25 models read 1996 / 1958 when cool. If the Fold 7 does too, that pair is the pass mark, not the top clocks |

## 3. The pass test

One 30-minute session: 10 minutes in the light scene, 20 minutes outdoors, with the cool profile ([03-runner-cool-profile.md](03-runner-cool-profile.md)).

| Reading in the log | Pass |
|---|---|
| First `[overlay] throttle` line | thermal status 0, headroom 0.70 or less (the colour may be red from Samsung's CPU ceiling alone) |
| `thermal` on the pace lines | 0 or 1 on every line |
| `headroom` | levels off below 1.0; best below 0.90 |
| `GPU MHz` second number | stays at the top clock |
| `CPU MHz` caps | stay at 1996 and 1958 or higher (Samsung's ceiling for the app; a lower pair is heat) |
| fps, light scene | 29 or more |
| fps, outdoors | 19.5 or more |
| `GPU clock floor` | `KGSL 0 % (0)` |
| `[mem] rss` lines | MemAvailable above about 3 GiB, swap in use not climbing |

`f7 heat log` prints HOT, WARM or COOL from these. If the run passes in the light scene and fails outdoors, that is the expected first result: go on to runs C, D and E.

## 4. The runs, in order

| Run | Question | Arms | Read | Decide |
|---|---|---|---|---|
| A | Does a cool start alone change the picture? | The 1 December settings, cool start | The first five minutes of pace lines | If the GPU cap is at the top clock and the opening holds 30 fps, the start state was the main fault |
| B | What does the GPU clock floor cost? | `DM_VK_GPU_FLOOR=0` against no line, same light scene, 10 minutes each | First `GPU MHz` number in menus, headroom slope, fps | Keep 0 if fps is the same and the clock or the slope is lower. Watch for 20 fps sticking after a menu |
| C | Does the cool profile hold outdoors? | Cap 20, Draw distance Medium, prewarm finished or off | The pass test | If headroom still climbs through 1.0, go to D and E |
| D | Folded or open? | Folded on a stand against open on a stand, 15 minutes each, order A B B A, same brightness | Headroom at minute 15, GPU cap, fps | Recommend the posture with the lower headroom at the same fps |
| E | What does airflow or a cooler buy? | Still air, desk fan, Peltier cooler in low mode | Headroom slope, minutes to thermal status 2, fps at minute 30 | Keep the cheapest arm that passes the pass test outdoors |
| F | Keep cave walls outdoors | On (every 3rd report), `DM_VK_OQ_SPLIT_EVERY=4`, off | fps, render passes a frame, flicker seen | Use the lightest setting whose flicker is acceptable in open fields |
| G | Charging | Unplugged; plugged with Battery protection holding 80 %; plugged and charging | Battery temperature, headroom slope, fps | Confirms the unplugged rule; shows whether the charge limit is a usable fallback |
| H | Samsung's view of the app | Not a game against classed as a game (Game Booster+ › Game category settings) | CPU caps and GPU cap at thermal status 0 to 2, fps | Keep whichever holds the targets with the lower headroom |
| I | Samsung's ceilings | Light performance profile (app not a game); Game Booster+ AP clock limitation near two thirds (app a game) | fps in both scenes, headroom slope | Keep only what still meets 30 and 20 fps |
| J | Cool-down time | From the end of a run to the start check passing: folded in case, open and bare, open with a fan | `f7 heat wait` records the curve | Sets the real waiting time between runs |
| K | Hot threads off the prime cores | `DM_VK_AFF_ALL=63` against none | Second `CPU MHz` pair, "waited for a core", fps, headroom slope | Keep only with the same fps and a lower slope |

Runs A to C answer whether settings and habits are enough. D and E answer what physical cooling adds. The rest tune.

## 5. With a PC

```
python3 kit/f7.py heat check              # is the phone cool enough to start?
python3 kit/f7.py heat wait --max-min 30  # wait until it is; records the cooling curve
python3 kit/f7.py bench ...               # during play: skin and battery temperature, clocks, battery power every 5 s
python3 kit/f7.py heat log <log> --table  # after play: the verdict and every pace line
```

- Use wireless debugging and play unplugged. A USB cable charges the phone, and battery power readings are only valid on battery.
- Watts: `bench` records battery current times voltage. Targets from [07-power-budget.md](07-power-budget.md): light scenes at or under 2.5 W, outdoors at or under 3.5 W in still air.
- `adb shell cmd thermalservice override-status 3` makes Android report "severe" to apps without changing any temperature or clock. It is useful only to test a future heat governor in our build; run `adb shell cmd thermalservice reset` afterwards. It is not a fix.

## 6. Without a PC

- The overlay is the gauge: the throttle dot, and the battery temperature and CPU items (turn them on in Settings › Performance › Overlay).
- Controls › Show the log over the game puts the pace lines on screen.
- Tap **Pause the game** for two seconds every five minutes. Each pause writes the CPU time used since the last one and the six busiest threads.
- Good Guardians › Thermal Guardian shows a 24-hour temperature graph with its threshold, and which apps were running when the phone was warm.
- Share the log after each run. A Claude session can run `f7 heat log` on it.

## 7. Results go here

Add each run's numbers to the game's manifest (`kit/manifests/oot-switch2.json`, `results`) with the start state (thermal status, headroom, battery temperature, plugged or not, folded or open, room temperature) beside the frame rates. A result without its start state cannot be compared with the next one.
