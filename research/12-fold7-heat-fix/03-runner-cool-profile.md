# Banana Native F7: the cool profile for Ocarina of Time on the Fold 7

> *Corrected 3 Dec 2026:* 2 statements below were overturned by later work; each is marked where it stands.

These are the settings and text lines that lower the heat the runner itself makes. They exist in the build that made the 1 December log (v0.3.54 plus fixes, `775548bf`); nothing here needs a new build. [04-build-changes.md](04-build-changes.md) covers what a new build should change so most of this becomes automatic.

Two limits to keep in mind:

- The profile does not cool a phone that starts hot. Do [02-start-cool-checklist.md](02-start-cool-checklist.md) first.
- None of it has been run on the Fold 7 yet. Each line below names its evidence and what the next log must show, so one session proves or disproves it.

## 1. Where the text lines go

Open the game's page (tap its card), then **Performance** › **Advanced** › **Extra environment**. On the cover screen Advanced is folded: tap **Show**. On the open screen pick Advanced in the list at the left. Type one `KEY=VALUE` per line. Lines that start with `#` are ignored. Do not put a comment after a value on the same line: it becomes part of the value.

The lines apply at the next start. The log then begins with one `[nxlaunch] env KEY=VALUE` line and one `[adv] KEY=VALUE (Extra environment)` line for each. The 1 December log has `[adv] none` at that place (line 60). A name the build does not know gets a red line and a toast.

The same lines also work in `env.txt` in the app's files folder (all games) and as rows under Settings › System › Advanced. Extra environment wins over both.

A term used below: the **pace line** is the summary the runner writes to its log every five seconds. It starts `[vk] pace up to frame` and ends with `thermal N, headroom H; CPU MHz now/cap now/cap; GPU MHz now/cap`.

## 2. First test: two lines

**On Banana Native F7 build 3 or later the first line is not needed:** that build's GPU clock floor follows the frame by default (menus, the title and loading on the governor; gameplay frames at the top clock the system allows), which is the same saving in light scenes without the 20 fps trap described below. Its log says `the floor follows the frame (DM_VK_GPU_FLOOR_AUTO=1 by default, fixed with Keep GPU clock up)`, and the pace lines read `GPU clock floor KGSL 0 % (0)` in menus and `KGSL 100 % (0)` in play. Use `DM_VK_GPU_FLOOR=0` only on the official v0.3.54 app or an older F7 build ([04-build-changes.md](04-build-changes.md), section 1).

```
DM_VK_GPU_FLOOR=0
DM_VK_PREWARM=0
```

| Line | What it changes | Cost | Evidence | The next log must show |
|---|---|---|---|---|
| `DM_VK_GPU_FLOOR=0` | Our build asks the kernel to hold the GPU at the highest clock it allows, in every scene. With 0 the driver's own governor picks the clock from the load | A trade, not a free win. In a scene right at the limit the game may settle at 20 fps where the top clock would have held 30: a sibling runner measured 26 to 29.5 fps with the floor against 21 without on a cool Galaxy Z Fold 8. Once that phone was warm the floor was the slower setting (17.6 to 17.8 against 19.9), and on a Galaxy S25 Edge it gained nothing and ran 0.6 °C warmer | Read in our source: the default is 100, and on this phone's driver and kernel any value above 0 means "highest". Measured upstream on another Adreno 830 phone at a 30 fps cap: 832 MHz with the floor, 342 to 443 MHz without, 30.1 fps both ways. Upstream made 0 the default for this case two days after v0.3.54 (pull request 710). Not yet measured on the Fold 7 or on Qualcomm's own driver | `GPU clock floor (KGSL): 0 % (default governor): 0` near the start, `GPU clock floor KGSL 0 % (0)` on every pace line, and on a cool phone a first `GPU MHz` number well below the second in menus |
| `DM_VK_PREWARM=0` | No background threads compiling the list of pipelines from earlier runs while you play. A pipeline is made when it is first drawn; cached ones take 0.2 to 1.7 ms | A longer hitch the first time each new area is drawn. The list is not worked off, so do the warm-up in section 5 once | Measured in the 1 December log: one compile thread used 52 of the app's 178 CPU-seconds (29 %) by the first pause and a full core in the steady scene, and the list was still unfinished at the end. The saving is in the first minutes of a session: the build stops these compiles by itself once the app holds half of the system's memory-map limit (the log ended at 48 %) | `prewarm: off` in place of line 365, no `took … ms (prewarm)` lines, and `vk-prewarm` absent from the `busiest threads` lists |

These two act on different parts (GPU clock, CPU threads) and each has its own line in the log, so one run tells them apart.

How long each stays: `DM_VK_GPU_FLOOR=0` stays for good on a build without the new floor (F7 build 3 has its own: see above). `DM_VK_PREWARM=0` stays until the warm-up in section 5 is done. After it, keep the line only if `took … ms (prewarm)` lines still appear.

## 3. In the game: frame cap and distances

Set these in the in-game panel (the phone's Back, or a swipe in from the right edge). They are live sliders and switches; no restart. Two rows of the table are elsewhere: Keep GPU clock up is on the game's page (Performance › Speed) and applies at the next start, and the Upscaler row shows only with Settings › Help › Tester settings on.

| Setting | 1 December | Use | Why |
|---|---|---|---|
| Frame rate cap | 30 | 30 in houses, dungeons and menus; **20 before open areas** (field, forest, town) | The game holds whole 60 Hz ticks: 60, 30 or 20 fps (a cap of 45 or 40 runs as 30). 20 is the lowest cap this game offers. Open areas reach about 20 fps on this chip even with a fan (AYN Odin 3: Hyrule Field 20.1, Kokiri village 20.0, market 22). A 20 cap makes that steady and lets the GPU clock fall. *Corrected 5 Dec 2026 ([chain link 7](../../chain/07-thirty-fps-floor.md), D7.33; staged RD32 and GRD4):* frames do not last whole 60 Hz ticks: at a 30 cap a late frame shows at the panel's next refresh, so a scene that misses 30 runs an uneven 20–29 fps on a 60 or 120 Hz panel, not an even 20, which is why the 20 cap comes before open areas. And on this phone the village view did not reach 20: with the cooler and every clock at its top (4 Dec, Keep cave walls on, Draw distance Auto) it ran 11–12 fps, held back by the driver's CPU-side recording, not by the GPU or heat |
| Draw distance | Auto | **Medium (150)** outdoors; Short (80) if the phone still warms | The largest per-frame lever measured: Hyrule Field 2,345 draws and 27.5 ms of GPU time on Auto, 1,110 draws and 16.3 ms at distance 100 (Adreno 840 phone). A walk test ran 21.6 fps on Auto and 26.5 at 150 |
| Fog at the cut | off | Light, together with a Draw distance | Hides the cut-off |
| Shadow range | Auto | Medium (200) | 10 to 20 % fewer draws at 100 or 50 in the walk test; 200 is not yet phone-checked |
| Keep cave walls (Qualcomm) | on | **Leave on.** Turn it off in open fields only if 20 fps is not held, and back on for caves, Death Mountain Trail and the Deku Tree | The switch exists because walls, rocks and trees vanish on Qualcomm's driver, and Hyrule Field is one of the places named: with it off, scenery can blink out there too. Its cost, on an Odin 3 standing in Hyrule Field: 20.1 fps with it off and 18.2 with a split at every 4th report. In a second sweep on a warm phone, every 4th gave 17.2 and every 3rd, our build's value, 16.2. The 1 December log shows the load: about 660 to 900 render passes a frame in the 3D scene (1,370 to 1,819 begin, end and clear calls; upstream counted 136 passes with the split off), and those calls took over half of one host thread's CPU time |
| Foliage distance, Model detail | Auto | Leave on Auto | No drop in draws was measured |
| Resolution | Performance | Keep | There is no lower preset. The removed 640 x 360 preset saved about 5 % of GPU time |
| Upscaler | SGSR 1 | Keep | Bilinear changed nothing; Native costs 6 ms |
| Frame generation | off | Keep off | It adds GPU work |
| Keep GPU clock up | off | Keep off | It raises the GPU clock in menus and light scenes (a menu on an Odin 3 went from about 570 MHz to about 990 MHz with it on). Turn it on for one session only if the game sticks at 20 fps after a menu while the pace line shows the GPU clock far below its cap |
| Overlay | on | Keep on, with the battery and CPU items (in-game panel › Display) | It is the thermometer |

The same as text lines, if you want a fixed start state:

```
DM_OOT_DRAW_DISTANCE=150
DM_OOT_FOG_AT_CUT=1
DM_OOT_SHADOW_RANGE=200
```

If open areas still miss 20 fps with Keep cave walls on, this line splits less often (single far objects can drop out for a frame):

```
DM_VK_OQ_SPLIT_EVERY=4
```

## 4. A small saving, after the first test is measured

```
DM_VK_ENC_SPIN=0
```

Two host threads then sleep at once instead of busy-waiting up to 200 microseconds for each other. It is worth about 3 % of one core in menus and almost nothing in heavy scenes.

Leave these alone:

- `DM_VK_PCACHE_SAVE_S` (how often the pipeline cache file is saved). The session rewrote the 66 to 77 MB file 8 times, but that took 2.2 s in all, and a longer interval loses compiles if Android closes the game, which happened in an earlier run that evening.
- `DM_LONGFRAME_THREADS`, `DM_MEM_RSSLOG` and `DM_VK_MAPS`. They cost little and are the measurements the proof needs; the last one guards the memory-map limit.

## 5. The one-off warm-up

The driver builds its pipeline cache on the phone, and a new install starts with an empty one. Until the list is done, every start compiles the rest again beside the game. Do it once, on purpose:

1. Cool phone (it passes the start check), unfolded, on a stand, other apps closed. Memory decides how fast this goes: under 4,608 MiB available the build compiles one pipeline at a time, each further 512 MiB allows one more, and from 5,632 MiB it runs four.
2. Take the `DM_VK_PREWARM=0` line out. Start the game and stay on the title screen. Open the in-game panel (the phone's Back, or a swipe in from the right edge) and turn on Controls › **Show the log over the game**.
3. Wait for a line `prewarm: N of N pipeline keys in X s on 4 threads`. *Corrected 3 Dec 2026 (Banana Native v0.3.54 (41b24b42ee, public mirror github.com/Kaoz625/BananaNative), `dm/gfx/vk_android/vka_pso.c` lines 1245–1249 and 1275–1289, read 3 Dec 2026; the F7 builds log the same line; chain D18.44):* wait for the end line `prewarm: N of M pipeline keys in X s …; K left out`, which the build writes when the last prewarm thread finishes. N can stay below M: keys whose compile did not finish in an earlier run are left out (K), so the line itself, not N reaching M, marks the end. Expect to need several starts: the build pauses these compiles once the app holds half of the system's memory-map limit, and the log then says they are waiting for memory maps. When it does, stop the game and start it again.
4. Stop the game and let the phone cool until it passes the start check again ([02-start-cool-checklist.md](02-start-cool-checklist.md)).
5. Play. If a start now finishes the list in seconds, leave prewarm on. If `took … ms (prewarm)` lines still appear, put `DM_VK_PREWARM=0` back.

The count of `took … ms (prewarm)` lines is not a progress meter: only the first 200 slow ones are logged.

After a GPU driver change or a new install of the app, the cache starts again and so does this warm-up. *Corrected 3 Dec 2026 (Banana Native v0.3.54 (41b24b42ee, public mirror github.com/Kaoz625/BananaNative), `dm/gfx/vk_android/vka_pso.c` lines 141–238, read 3 Dec 2026; chain D3.21, L3.25):* the build keeps one cache per driver. The cache, and this warm-up, start again after the first start on a driver that has no cache of its own yet, a new build of the phone's own driver (a firmware update), updates of the app's shaders that, added up, changed or dropped more than half as many of the cached shaders as stayed the same (`DM_VK_PCACHE_KEEP`, default 50), or a new install of the app. Going back to a driver already warmed keeps its cache.

## 6. Do not use these for cooling

| Switch | Why not |
|---|---|
| Keep GPU clock up, `DM_VK_ADPF_SPAN_ANY=1`, `DM_VK_GPU_FLOOR=100` | Hotter: a higher GPU clock in menus and light scenes |
| `DM_VK_GPU_FLOOR_AUTO=1` | No help on this kernel: every step but the last still means the highest clock |
| `DM_VK_GPU_FLOOR_KGSL=0` | It does not turn the floor off; it switches to another kind of floor |
| `DM_THERMAL_CAP` | The 30 fps heat cap exists for iOS only. On Android it never engages |
| `DM_VK_PREPARE` and its relatives | The boot hold that finishes compiles before play is an upstream change after v0.3.54. Our build does not read it yet |
| `DM_SPIN=0`, `DM_YIELD_BACKOFF=0` | They turn sleeps back into busy waits |
| `DM_VK_PREWARM_OVERLAP=1` | More compiles at once, more memory |
| `DM_VK_MAPS=0` | Removes the guard against the memory-map crash |
| `DM_VK_REPLAY_NICE`, `DM_VK_WORKER=0`, `DM_VK_ENC=0` | They move work between threads; none removes work. Priority is not the limit in the log |
| `DM_VK_OCCLUSION=0`, `DM_VK_EVENT_WAIT=0` | A/B switches that broke lighting or fog in this game |

## 7. Experiments for later, one at a time, on a cool phone

| Line | Question | Watch |
|---|---|---|
| `DM_VK_AFF_ALL=63` | Does keeping every thread on the six performance cores (CPUs 0 to 5) and off the two prime cores (6 and 7) lower heat at the same frame rate? A prime core costs about twice a performance core at the same clock, by one tuner's measurements | `DM_VK_AFF_ALL=0x3f: N threads` in the log; the second `CPU MHz` pair stays low; "waited for a core" in the pace cost line |
| `DM_VK_ADPF_SPAN=100` with `DM_VK_GPU_FLOOR_PERIOD=33.3` | Do honest work reports let the system lower clocks in menus? Today every report reads "exactly on target" while the cap is held, so in menus the system never sees slack | CPU and GPU clocks in menus, headroom slope over 10 minutes |
| `DM_VK_ADPF=0` | Does One UI move the GPU cap from the app's reports, as another Adreno 830 device's system did? | `GPU MHz` first number against the second at thermal status 0 |

## 8. Reading the result

In the next log:

1. The `[adv]` lines list every switch you set.
2. The first `[overlay] throttle` line reads thermal status 0 and headroom 0.70 or less. Its colour may still be red on this phone, from Samsung's CPU ceiling alone (1996 of 3532 MHz). *Corrected 5 Dec 2026 (staged GRD5, GRL3):* the pair is no fixed ceiling, so the colour also follows the app's load.
3. Every 5 s the pace line gives fps, GPU busy, draws, the floor, thermal status, headroom, CPU clock now / cap and GPU clock now / cap. Targets: `interval 2 100 %; 30.0 fps` in light scenes, `interval 3 100 %; 20.0 fps` outdoors, thermal 0 or 1, CPU caps at 1996 / 1958 or higher (Samsung's ceiling for the app; lower means heat) and the GPU cap at its top value, 1200. *Corrected 5 Dec 2026 (the grading of 4 Dec, 03, P1; staged GRD5, GRL3, CPD1; `chain verify` V1, V10):* the caps are no target and no sign of heat by themselves (run E: low caps in a cool, well-running house, top caps at status 2); thermal 0 or 1 is the target, and `heat log` reports the caps beside the load.
4. For the CPU each thread uses: open the in-game menu and tap **Pause the game** for two seconds every five minutes. Each pause prints the CPU-seconds used since the last one and the six busiest threads.

`python3 kit/f7.py heat log <file> --table` (on a computer, or in a Claude session given the shared log) reads items 2 and 3 and prints a heat verdict with every five-second line as a table. It does not check the `[adv]` lines of item 1, and of item 4 it reports only the compile thread's share: read those two yourself.
