# FPS research 01: action plan for holding 30 fps

> *Corrected 3 Dec 2026:* 13 statements below were overturned by later work; each is marked where it stands.

> Compiled on 2 December 2026 for the Samsung Galaxy Z Fold 7, model SM-F966U1 (Snapdragon 8 Elite for Galaxy, Adreno 830, 12 GB or 16 GB, no root, bare phone). The owner's phone is the 16 GB model and runs Android 16 (SDK 36) with Qualcomm's driver 512.800.39, not One UI 9 / Android 17 **[F7]**. This is the "what to do, in what order" page for the Switch 2 remake of *Ocarina of Time* in Banana Native (the owner runs this repository's Banana Native F7 build) and for *Grand Theft Auto V* in GameNative. The evidence is in reports 02–07 and in [report 12](../12-fold7-heat-fix/README.md), the study of heat on this phone. Labels: **[F7]** measured or read on the owner's Fold 7 (SM-F966U1) and nothing else · **[F7-other]** measured or read on another Fold 7 (a reviewer's unit, another owner's phone, a database or telemetry entry), named in the text · **[8E]** measured on another Snapdragon 8 Elite / Adreno 830 device, not a Fold 7 · **[other]** measured on other hardware · **[doc]** read in source, release notes or official documentation · **[vendor]** vendor statement · **[report]** user report · **[inferred]** reasoning from sourced facts · **[lead]** unverified.

## Bottom line

- **No evidence supports a 30 fps floor everywhere for a 20–30 minute session on a bare Fold 7.** Ocarina: 30 in interiors and light scenes is likely from a cool start, but unproven **[inferred]**; Kokiri village, Hyrule Field and Castle Town sit at 20 even on a fan-cooled AYN Odin 3 with this chip **[8E]**. GTA V Legacy, never measured on a Fold 7: a 30 cap is a guess to test **[inferred]**, and the owner's copy does not reach gameplay yet. Nothing supports planning on 40.
- **Start cool, every session: it comes first.** The only Fold 7 frame-rate logs of either game are four Ocarina sessions on the owner's phone on 1 December, all started hot (thermal status 2–4). The system set the clocks, not the app: Kokiri ran 6.0–17.9 fps at status 3 and the 3D scene 2.8–4.6 fps at status 4 (after a scene load at 3.8–6.8), while menus held about 30 **[F7]**. Start only when report 12's start check passes (section 1.1). The first job is report 12's run A: one logged session from a cool start with the build and settings already on the phone, so that the start is the only change. Section 2's settings come after it; to learn what each one does, change one per run ([report 07](07-proving-a-30-fps-floor.md); [report 12's proof plan](../12-fold7-heat-fix/08-proof-plan.md)).
- **Heat sets the floor.** Ten published stress runs on a bare Fold 7 kept 45.4–66.9% of the best loop after about 20 minutes (median about 52%) **[F7-other]**. Plan on about 4 W of whole-phone power (range 3–6 W; report 12: 3–4 W) **[inferred]**. A GPU-bound scene holds a 30 cap only if a cold phone runs it at about 58 fps uncapped **[inferred]**, a break-even estimate untested on a Fold 7.
- **Ocarina:** the F7 build, **Recommended**, **Frame rate cap** 30 indoors and in light scenes, 20 before open areas (30 there only where a run shows it holds), **Draw distance** Medium outdoors, `DM_VK_PREWARM=0` until a one-off warm-up; **Keep GPU clock up** and frame generation off. **Keep cave walls (Qualcomm)** is on by default in the F7 build and costs frames (section 2).
- **GTA V Legacy:** GameNative's **FPS limiter** at 30 from the first minute (it starts at 60), the game's **VSync** Off, **Automatic FPS reduction** off; 40 is an experiment (section 3).
- **GTA V Enhanced is unproven:** no launch is recorded on the owner's copy, nobody has shown it in gameplay in GameNative, and it needs more CPU than Legacy (section 3.6).
- **Frame generation stays off while proving a floor:** it adds displayed frames, not rendered ones, and the frame counters include them.

## Words used here

- **Five-second line:** the summary Banana Native writes to its log every five seconds, starting `[vk] pace up to frame`. It ends `thermal N, headroom H; CPU MHz now/cap now/cap; GPU MHz now/cap`: for each clock, the speed now and the cap the system allows. Its `GPU busy p50/p90` pair is the GPU's time per frame: the median, and the slowest tenth.
- **Thermal status** (`thermal`): Android's heat level, 0 none, 1 light, 2 moderate, 3 severe, 4 critical; 5 and 6 come just before a shutdown **[doc]**.
- **Headroom:** Android's forecast of how close the phone is to status 3; 1.0 is that line **[doc]**.
- **Game page:** tap the game's card in Banana Native. Its tabs are **Performance**, **Game**, **Saves** and **Storage**. A long press opens another menu (move, cover, rename, delete) **[doc]**.
- **F7 build 3:** this repository's Banana Native F7 build of 2 December 2026 ([banana/README.md](../../banana/README.md)); the build now in the repository adds the warm-start notice. Near the start of its log, the `GPU clock floor through KGSL` line says `the floor follows the frame` (or `does not follow`, with **Keep GPU clock up** on); an earlier F7 build's line says neither **[doc]**.
- **Runs A to K:** report 12's proof plan ([08-proof-plan.md](../12-fold7-heat-fix/08-proof-plan.md), section 4): A a cool start alone, B the GPU clock floor, C the cool profile outdoors, D folded or open, E a fan or a cooler, F **Keep cave walls**, G charging, H and I Samsung's view of the app, J the cool-down time, K hot threads.
- **Late frame:** a frame shown for more than 37.5 ms at a 30 cap. Report 07's practical test ("holds 30") allows at most 5% of them over minutes 2–30 and 10% in any minute ([report 07](07-proving-a-30-fps-floor.md), section 1).

## 1. Start cool, then read the phone once

### 1.1 Every session: start cool

Once the phone was hot, the system set the clocks and nothing in software raised them **[F7]**. This routine comes before any setting. It is report 12's checklist in short ([02-start-cool-checklist.md](../12-fold7-heat-fix/02-start-cool-checklist.md)) and applies to GameNative and other runners too.

| Before the session | Why | Evidence |
|---|---|---|
| Charge earlier, then unplug; play 20–30 minutes on battery from 60–90%; never on a wireless charger | Charging heats the chip's half. Bypass charging gave +4.8% average and the same floor on a OnePlus 13 | **[8E]** |
| Case off; play open on a stand with a separate controller, hands off the camera half | The heat sits at the top of the camera half | **[F7-other: reviewers' units]**, qualitative; gain unmeasured |
| Restart, wait two minutes, open nothing else; aim for 8 GB or more available (Settings › Device care › Memory) | Two sessions began with 6.2 and 8.5 GB in compressed swap; one was closed for memory | **[F7]** |
| Rest until cool: screen off, unfolded, standing, coolest room (about 22 °C or less), out of the sun; no fridge or ice | One review run kept 52%, and 22% "when the ambient temperatures were higher" | **[F7-other]**, uncontrolled |
| Nothing in the background: the game's card reads plain **Ready**; no update or backup running | A compile thread used 29% of the app's CPU time | **[F7]** |
| Brightness near the middle by hand (**Adaptive brightness**, **Extra brightness** off); power saving off; **Performance profile** Standard (Settings › Device care) | Screen power counts; power saving can limit the CPU and hold 60 Hz | **[inferred]**; **[report]**; **[vendor]** |
| **Motion smoothness** Adaptive (Settings › Display); one frame-rate limiter per game | A 40 cap paces evenly only at 120 Hz; two limiters settle on the lower rate | **[inferred]**; **[doc]** ([report 07](07-proving-a-30-fps-floor.md), section 5) |

**The start check.** Start the game and stop at the title screen. Open the in-game panel (the phone's Back, or a swipe in from the right edge) › Controls › **Show the log over the game**. Every five seconds a line ends `thermal N, headroom H; CPU MHz …; GPU MHz now/cap`.

| Reading | Where | Start | Do not start |
|---|---|---|---|
| `thermal` | the five-second line | 0 | 1 or more |
| `headroom` | the five-second line | 0.70 or less | above 0.70 |
| `GPU MHz`, second number | the five-second line | 1200 | anything lower |
| Battery temperature | the overlay | 35 °C or less | above 35 °C |
| CPU lines | the overlay | `2.0/3.5` and `2.0/4.5 GHz`, or higher first numbers | any first number below 2.0 |

All five must pass; if one fails, in-game panel › **Stop the game** and rest again. The F7 build now in the repository shows a notice at a warm start (thermal status 2 or more, or headroom 0.85 or more) **[doc]**: it catches a hot phone but does not prove a cool one, so do not use **Start anyway** for a session that counts. Ignore the overlay's dot: it is expected red even on a cool Fold 7, because Samsung appears to hold this app's CPU near 2.0 GHz, as on a Galaxy S25+ **[8E]**.

With a PC the kit runs the same check, waits for it, and reads the shared log after a run (game page › **Storage** › **Share log**; send the file to the PC like any other, or save it on the phone and `adb pull` it). Use wireless debugging and play unplugged: a USB cable charges the phone, which adds heat and spoils the watt readings. The kit's README says so too since 2 December 2026 ([report 07](07-proving-a-30-fps-floor.md), section 3, row 4). The verdict is about heat only; the floor needs the late-frame test ([kit/README.md](../../kit/README.md)).

```sh
python3 kit/f7.py heat check
python3 kit/f7.py heat wait --max-min 30
python3 kit/f7.py heat log <file> --table
```

**During and after.** The second `GPU MHz` number below 1200, or `thermal` above 1, is the first sign of heat: pause or stop, and stay in the app. Do not play on to let a hot phone settle: two and a half minutes of throttled play did not bring it out of status 4 **[F7]**. Never test back to back; cooling time is unmeasured, so go by the start check. Hold firmware updates until a cool-start baseline exists: they are one-way, and a new GPU driver empties Banana Native's pipeline cache **[doc]**.

A desk fan or a cooler is an experiment (report 12's run E), unmeasured on any book-style foldable. A cooler goes on the rear glass of the camera half, never across the hinge, powered from the wall or a power bank, at a low setting; stop if moisture appears ([report 02](02-fold-7-heat-power-and-samsung-limits.md), section 5). On a Galaxy S24 FE and two iPhones one clip-on cooler changed the worst stress loop by ×1.03 to ×1.43 **[other]**.

### 1.2 Once: read the phone

The owner's logs already give Android 16 (SDK 36), driver `0x80320027`, 16 GB (MemTotal 15,103 MiB) and a top GPU step of 1,200 MHz **[F7]**. Take these reads on a cool phone, and again after any firmware update. The warm half of read 2 comes right after a session; let the phone cool again before the next one. `python3 kit/f7.py doctor` does several; report 07, section 4, and report 12's proof plan, section 2, have the rest.

First turn **Auto Blocker** off (Settings › Security and privacy › Auto Blocker) for as long as you install or update a runner or use adb: it blocks updates of sideloaded apps and "commands by USB cable" **[vendor]**. It lowers the phone's protection, so turn it back on when done, and off again for the next update.

| # | Read | How | What it decides |
|---|---|---|---|
| 1 | Firmware | Settings › About phone › Software information; `adb shell getprop ro.build.id` | One UI 8.0, firmware F966U1UES5AYJ3 on Android 16, read by `f7 doctor` on 2 Dec **[F7]** (chain D10.1), which sets the Samsung options. Android 17's memory limiter comes only with One UI 9, the custom-driver crash with a later base still; updates are one-way ([report 06](06-memory-and-platform-stability.md)) |
| 2 | Heat thresholds | `adb shell dumpsys thermalservice`, rested, and again warm right after a session | Headroom in degrees for this phone ([08-proof-plan.md](../12-fold7-heat-fix/08-proof-plan.md), section 2) |
| 3 | Refresh rate, each app in front | `adb shell dumpsys SurfaceFlinger --latency "<layer>" \| head -n 1` (8,333,333 ns is 120 Hz; layers from `--list`) | A 40 cap paces evenly only at 120 Hz. Android 15 and later hold game apps at 60 Hz unless the app asks for more **[doc]**; untested on Samsung's firmware |
| 4 | GPU driver | Banana Native › Settings › Help › **Readiness check** › **Copy report** (`driver.version`); the `[vk] driver` log line | `0x80320027`, Vulkan 1.3.284 **[F7]**. A carrier SM-F966U on Android 17 reported `0x80320040` **[F7-other]**: the driver follows the firmware **[inferred]** |
| 5 | Clock ceilings, first two minutes from cool | Banana Native: the five-second lines. GameNative: the adb loop in [report 02](02-fold-7-heat-power-and-samsung-limits.md), section 3.2 | Ceilings that drop within about 15 s at thermal status 0 and return when the app closes are Samsung's policy, as on a Galaxy Tab S8 Ultra **[other]**; nothing without root lifted it. CPU caps of 1,996 / 1,958 MHz at status 0 would be Samsung's ceiling for Banana Native, as on a Galaxy S25+ **[8E]**. *Corrected 3 Dec 2026 ([the Ocarina manifest](../../kit/manifests/oot-switch2.json), `results`, 2 Dec):* this phone showed that pair at status 0 in build 4's session of 2 Dec (headroom 0.82), with brief 2,227 / 2,246 **[F7]**; that start was warm and plugged in, so the read from a cool start is still to do |
| 6 | Battery current and base draw | Unplugged, on a pause screen for 5 minutes: `adb shell cat /sys/class/power_supply/battery/current_now`, against the drop in battery percentage | Whether the kit's watt figures can be trusted: it guesses the unit and drops the sign ([report 07](07-proving-a-30-fps-floor.md), section 3, row 5). Base draw: about 1.2 W in a 2025 review **[inferred]**; owners reported about double after One UI 8.5 **[report]** |
| 7 | Game category | `adb shell cmd game list-modes <package>`: `dev.nxnative.android.f7` (F7 build), `dev.bananative.android` (official), `app.gamenative` | Whether Android's own cap (`adb shell cmd game set --fps 30 <package>`) can stand in for the app's limiter **[doc]**. *Corrected 3 Dec 2026 ([Adreno 830 report](../adreno-830/README.md), section 5.2):* the command makes a top-priority frame-rate vote for the app's visible layers; the code read does not show whether that caps a Vulkan app's frame rate or only sets the panel's rate. Use one limiter at a time; `adb shell cmd game reset <package>` undoes it |

## 2. Ocarina of Time in Banana Native

**Run A comes first.** Before changing anything below, play report 12's run A: one session from a cool start on the F7 build and settings already on the phone, logged and shared (section 1.1). Note which build it was (see "F7 build 3" above). Then install as in 2.1 and set 2.2; to learn what each change does, make one per run, in the proof plan's order.

### 2.1 Build

The owner runs **Banana Native F7** ([banana/README.md](../../banana/README.md)) **[doc]**: v0.3.54 plus upstream #629 (a cheaper **Keep cave walls**), #776 (the memory-map crash fix), #661 and #697, and its own patches, among them Keep cave walls on by default, fewer compiles at once when memory is short, a GPU clock floor that follows the frame (menus and loading on the governor) and the warm-start notice. It installs next to the official app and takes its exported pack, with no new Prepare. No log from the build now in the repository has come yet. Fetch it and sign it with the owner's own key as that README's "Signing" section says (a Claude session can do both), then install it over the F7 app already on the phone: saves, the imported pack and the pipeline cache stay (the README's "From an earlier F7 build"; its "Install" steps are for a first install from the official app). If Android refuses the update because the key differs, first back up the F7 app's saves and export its pack (game page › **Saves** › **Back up saves**; **Storage** › **Export pack…**): uninstalling it deletes them and its pipeline cache, and the warm-up (section 2.2) starts again.

Keep the official Stable v0.3.54 (28 November 2026) beside it, from the project's own home, `git.eden-emu.dev/Wick3dPhant0m/BananaNative` **[doc]**. Copies exist elsewhere and are not release channels. Neither app has #700 (texture-cache switches for 12 GB phones) or #710. The next official release installs once as a new app under a new key: first back up saves (game page › **Saves** › **Back up saves**) and export the pack (**Storage** › **Export pack…**).

### 2.2 Settings

These are the frame-rate settings. For light scenes on a cool phone, and for testing a flicker, the full-picture settings fit better: [objects/README.md](../objects/README.md) says which to use when.

| Setting as the app shows it | Where | Value | Evidence |
|---|---|---|---|
| **Recommended** (card "Recommended for this phone") | Game page › Performance | Tap it: **GPU driver** System, **Performance** resolution, **Full vegetation** off; in the F7 build also **Keep cave walls** on | **[doc]**; Turnip lost every comparison on this chip, about 20% behind on an AYN Odin 3 **[8E]** |
| **Frame rate cap** | Game page › Performance › Speed, or in-game panel › Performance | **30** in houses, dungeons, menus and light scenes; **20** before open areas (report 12), or 30 there only where a run shows it holds (section 2.4). Default 60; 45 and 40 run at 30 | **[doc]**; in Link's house the project's Adreno 840 test phone ended at 62–64 °C capped, 74 °C uncapped **[other]**; a 20 cap's saving is unmeasured |
| **Quality**, **Max resolution**, **Texture pool x2**, **Full vegetation** | Performance › Picture › **Resolution**; Game › **Game options** | Off | Together about 15 ms more a frame on an AYN Odin 3 **[8E]** |
| **Keep cave walls (Qualcomm)** | Game › **Game options**, or in-game panel › General (live). *Corrected 3 Dec 2026 (Banana Native v0.3.54 (41b24b42ee, public mirror github.com/Kaoz625/BananaNative), `SidePanel.java` lines 737–750, read 3 Dec 2026; [chain link 6](../../chain/06-ocarina-picture-and-build.md), D6.29):* in-game panel › **Performance** (live): a checkbox below frame generation, above the live sliders (in the F7 build the test sliders among them). The panel's General section holds no game option, and the official app draws it the same way: no F7 patch changes the panel | Official v0.3.54: **off**. F7 build: on by default; leave it on, and off in open fields only if 20 fps is not held (report 12). Off, walls, rocks and trees can vanish | On an AYN Odin 3: Hyrule Field 20.1 → 12.5 fps on the official build; 11–15% fewer fps than no split on the F7 build's setting **[8E]**. *Corrected 3 Dec 2026 (upstream's cave-geometry tables, quoted in [report 12's evidence L5](../12-fold7-heat-fix/evidence/L5-the-runner-projects-own-guidance-and-device-reports.md), L5-5; [chain link 6](../../chain/06-ocarina-picture-and-build.md), D6.5):* the measurements give about 10 % fewer fps at every 4th report (Kokiri village 20.0 → 17.8, Hyrule Field 20.1 → 18.2). At every 3rd, the F7 build's setting, only the field was measured: 16.2, in a separate sweep on a warm phone, so 20.1 → 16.2 is not a like-for-like pair; the village was not measured at every 3rd **[8E]**. On the owner's phone: 36–42 ms of encoder CPU a frame in dense frames, and fences still flash with it on **[F7]**. A/B pending ([banana/README.md](../../banana/README.md), "Testing the flicker") |
| **Keep GPU clock up** | Game page › Performance › Speed | Off (default). On for one start only if play sticks at 20 fps after a menu on a cool phone while the GPU clock sits far below its cap; it adds heat | AYN Odin 3 **[8E]** |
| **Frame generation**; **Upscaler** (Tester settings only) | Settings › Display; Performance › Picture | Off; SGSR 1, never Native | [Report 05](05-frame-pacing-frame-generation-upscaling.md); Native 48.7 against 42.7 ms on an Adreno 840 phone **[other]** |
| **Draw distance**, with **Fog at the cut** Light | In-game panel › Performance (live), or Performance › **Advanced** | **Medium (150)** outdoors, **Short (80)** if the phone still warms. In Castle Town Short, or 50: that is no slider stop (**Very short** is 40), so leave the slider at its default and add `DM_OOT_DRAW_DISTANCE=50` under Extra environment | Hyrule Field walk 2,600 → 1,445 draws and 21.6 → 26.5 fps at 150; market 33.4 → 24.7 ms at 50; Adreno 840 phone **[other]** |
| Only to try for 30 outdoors (section 2.4, step 3): **Foliage distance**, **Model detail distance**, **Shadow range**, **Fog at the cut** | Same places | With **Draw distance** Short: **Short (35%)**, **Nearer (0.5)**, **Very short (50)**, **Strong**. The F7 build adds a **Lowest (25%)** foliage stop: alone it cut the Kokiri spot from 30.0 to 26.2 ms on the Odin 3 **[8E]**. Report 12's cool profile for 20 outdoors leaves the first two at their defaults and sets **Shadow range** Medium (200) | All five: 30.0 → 19.9 ms of GPU at a Kokiri spot on an AYN Odin 3, with bare distance and white haze **[8E]** |
| Overlay | Settings › Display › Overlay, or in-game panel › Display | On, with the battery and CPU items | The start check's gauge |

Add `DM_VK_PREWARM=0` under **Extra environment** (game page › Performance › Advanced; on the cover screen tap **Show**; one `KEY=VALUE` a line, read at the next start). It stops background pipeline compiles beside the game (29% of the app's CPU time on 1 December **[F7]**), at the cost of a longer hitch the first time an area is drawn. On the official app or an F7 build before build 3, report 12 also adds `DM_VK_GPU_FLOOR=0` ([03-runner-cool-profile.md](../12-fold7-heat-fix/03-runner-cool-profile.md), section 2).

**The one-off warm-up.** A new install or a new GPU driver starts with an empty pipeline cache; the F7 build's first save load on the owner's phone ended in a 35.7 s frame and a close for memory **[F7]**. Once, on a cool, freshly restarted phone, take the `DM_VK_PREWARM=0` line out and stay at the title screen until the log shows `prewarm: N of N pipeline keys`. *Corrected 3 Dec 2026 ([chain link 5](../../chain/05-heat.md), D5.12; [chain link 18](../../chain/18-banana-native.md), D18.44):* the close by Android is **[F7]**, after the app had gone to the background, with no crash or GPU-hang line; that memory was the cause is **[inferred]**. The warm-up's end line reads `prewarm: N of M pipeline keys in X s …; K left out`, written when the last prewarm thread finishes; N can stay below M, so the line itself marks the end. When the log says the compiles are waiting for memory maps, stop the game and start it again; expect several starts. Then cool the phone again. Afterwards leave prewarm on, and put `DM_VK_PREWARM=0` back only if `took … ms (prewarm)` lines still appear in play (report 12's cool profile, section 5).

### 2.3 What to expect

The game shows 60, 30 or 20 fps; the same frame step applies to the other Banana Native games whose speed follows the frame rate **[doc]**. Frames that steadily cost more than about 34–35 ms are shown at 20 fps, 50 ms each **[inferred]**. *Corrected 3 Dec 2026 (the frame step of Banana Native v0.3.54, which the F7 builds keep, `nvn_fstep.h` and `hle_nvn.c`; the owner's 23:30 log of 1 December; [chain link 7](../../chain/07-thirty-fps-floor.md), D7.33, D7.34):* at a 30 cap there is no step to 20. The hold never passes 2 vsyncs there, so a frame over 33.3 ms is shown late, at the panel's next refresh: at 60 or 120 Hz frames of 34–50 ms give an uneven 20–29 fps **[doc]**, and the 23:30 session logged no `frame step: hold` line at its 30 cap **[F7]**. Only from a 60 cap does the hold rise to 3 vsyncs (20 fps). So in the table below, "20 once the GPU cap falls below about 760–830 MHz" means uneven frames under 30 at a 30 cap; an even 20 needs the 20 cap.

| Scene | AYN Odin 3, fan-cooled **[8E]** | The owner's Fold 7, hot starts **[F7]** | Bare Fold 7, cool start **[inferred]** |
|---|---|---|---|
| Menus, title, movies | – | about 30 fps at every thermal status (27.7–30.2 at status 4) | 30 |
| Light scenes | – | official app, morning: median 29.7; F7 build at status 3: 14.7–17.9 | 30, unproven |
| Deku Tree B1, a Kokiri path, the forest exit | 30 fps at 24–26 ms of GPU | no log by scene | 30; 20 once the GPU cap falls below about 760–830 MHz |
| Kokiri standing spot | 30.2 fps, 1.4–3.3 ms to spare | no log by scene | 30, thin margin |
| Kokiri village | 20.0 fps | F7 build at status 3: 7.4–8.6 in dense views | 20. *Corrected 8 Dec 2026 (chain {{ours:L7.41}}):* on 4 Dec the porch facing the village ran 11.8–12.3 fps at the 20 cap at thermal status 0, cooled, with every clock at its top: the host CPU (42–44 ms) and the encoder (about 60 ms) miss the 50 ms slot ({{ours:D5.73}}, {{ours:C7.12}}) |
| Hyrule Field; Castle Town market | 20.1; 22 fps | no log | 20 or lower |
| Open scenes, area not recorded | – | official app, morning: median 17.7 | 20 |

The Odin 3's outdoor readings had Keep cave walls off. The owner's morning session reached status 3 after 4.7 minutes of play from a start at status 2 **[F7]**. A bare Galaxy S25 Edge in a sibling runner (DroidPlay Core), 15 minutes in Kokiri Forest from cold, ran 21–29 fps at full render scale and 30.0 throughout only at 50% **[8E]**. By clock scaling even the fully trimmed Kokiri frame (19.9 ms at 1050 MHz) holds 30 only above a GPU cap of about 650 MHz **[inferred]** (*corrected 3 Dec 2026*, [chain link 7](../../chain/07-thirty-fps-floor.md), L7.16: about 630 MHz, 19.9 ms × 1,050 / 33.3, since at a 30 cap the line is 33.3 ms), more than the owner's phone allowed in play at status 3 (389–607 MHz) **[F7]**. Report 12's targets **[inferred]**: 30 in light scenes for 30 minutes is likely from a cool start; 20 outdoors for 30 minutes is expected only with the work cuts plus airflow or a cooler; both are unproven, and 30 outdoors is out of reach on the bare phone as the scene is rendered today.

### 2.4 When outdoor scenes miss

1. Check the start: a run that failed the start check (section 1.1) says nothing about a cool phone, and one whose first five-second line read `thermal` 2 or more is void (report 12).
2. Cap **20** before open areas, with **Draw distance** Medium and **Fog at the cut** Light (report 12's run C). If 20 still fails, turn **Keep cave walls** off in open fields, or add `DM_VK_OQ_SPLIT_EVERY=4` (far objects can drop out for a frame).
3. To try for 30, set the values of section 2.2's "only to try for 30" row, with **Draw distance** Short, and keep `GPU busy` on the five-second line under about 31 ms, the first number (p50) at least **[inferred]**: frames above about 34–35 ms step to 20, and on the Odin 3 the frame ran 2.2–3.5 ms above GPU busy. *Corrected 3 Dec 2026 ([chain link 7](../../chain/07-thirty-fps-floor.md), D7.33):* at a 30 cap frames above 33.3 ms do not step to 20: they are shown late, unevenly under 30 (section 2.3).
4. Remove heat: posture, room, a desk fan or a cooler (report 12's runs D and E).
5. Another runner, each a separate app with its own pack and bugs ([report 03](03-ocarina-of-time-in-banana-native.md), section 9, has versions and caveats; DroidPlay's game app is built on a PC): DroidPlay Core's **Render scale** 50% (what held 30 on the S25 Edge, on a development build); Swap2-Native's **Grass and plants: none** with **Fog** off (Hyrule Field about 22 to 28 fps on a POCO F7 Ultra) **[8E]**. Neither shows a held 30 in Hyrule Field with the picture intact.
6. Otherwise accept 20 fps outdoors, which the game runs at full speed.

No driver change is coming to help: no Qualcomm driver for this chip has mesh shaders, and the one Turnip build that has them was still about 20% slower on an AYN Odin 3 **[8E]** ([report 03](03-ocarina-of-time-in-banana-native.md)).

### 2.5 Session survival

- **16 GB, the owner's phone:** 8 GB available after a restart, and stay in the app: the morning session was killed while in the background **[F7]**. Start with **RAM saver** off ([report 06](06-memory-and-platform-stability.md)).
- **12 GB:** a 12 GB AYN Odin 2 (Adreno 740) was killed for low memory 15.5–20.5 minutes in, in 6 of 7 runs **[other]**. Until a release has #700: **RAM saver: Strong** (game page › Performance › Advanced), **Soft textures** on after a kill, `DM_VK_IMG_RESERVE_MB=1536`, nothing else open; the Preview channel's 12 GB caps are unmeasured.
- **Both:** watch `memory maps: N of 65530`; near 50,000 in the first minutes points at prewarm. The F7 build has the fix (#776); the official app peaked at 40,705 on the owner's phone **[F7]**. After an unexpected close, `adb shell dumpsys activity exit-info dev.nxnative.android.f7` tells a low-memory kill from a crash.

## 3. GTA V in GameNative

### 3.1 Which edition

All the evidence is about **Legacy**, and the owner cannot play either edition yet **[F7]**. Legacy shows "Activation Required" and closes: Steam answers `Fail` to the account's key request for both editions, so there is no key to redeem ([kit/gamenative/README.md](../../kit/gamenative/README.md)). The next step is the owner's: ask Steam Support for the copy's key ([report 04](04-gta-v-in-gamenative.md), open question 1). Starting the game through Steam on a PC is no known fix: the one report of this message, on a Windows 11 PC, was cleared only by redeeming Steam's key in Rockstar's launcher (corrected 3 Dec 2026, [chain link 8](../../chain/08-gta-v-on-the-phone.md), L8.10). Until Legacy reaches gameplay, sections 3.2 to 3.5 wait, and only the short test of **Enhanced** (section 3.6) can run. No launch of Enhanced is recorded; that the Steam link alone activates it is a deduction.

Before measuring, undo the diagnosis settings in the container: delete `STEAMHOST_LAUNCH_PARAMS`, `WINEDLLOVERRIDES` and `WINEDEBUG`, turn Wine debug logs off, and set the Wine version back to proton-11.0-2-arm64ec-13, **FEXCore Preset** to Intermediate and **Display Server** to Gamescope ([report 04](04-gta-v-in-gamenative.md)).

### 3.2 Container and launcher

| Setting | Value | Evidence |
|---|---|---|
| GameNative version | v1.4.1 (25 November 2026), the newest release; under Gamescope its limiter gates on the display's refresh grid | **[doc]** |
| Container defaults for this phone | Leave them: Bionic, proton-11.0-2-arm64ec-13, **FEXCore Preset** Intermediate, Wrapper with Turnip Gen8 V30, DXVK 2.4.1-gplasync, 1280×720, Gamescope. *Corrected 3 Dec 2026 ([GameNative 02](../gamenative/02-what-gamenative-sets-on-a-fold-7.md), section 3):* 1280×720 is the default only when GameNative starts on a screen of ratio 1.7 or wider. On the Fold 7 that should be the cover screen, while the inner screen gives 1280x960 by the code's rule **[inferred]** (not yet seen on the phone), so check **Screen Size** and set 1280×720. Check them: **Auto-apply known config** is on, and older containers stay on X11 | **[doc]** |
| ntsync, FEX Multiblock, TSO | Leave on | Off on a Xiaomi 17T Pro: 62% and 31% slower, and a crash after about 90 s; on an AYN Thor TSO off was about 9% faster, inside the run spread, with one exit in about ten runs **[other]** |
| **FPS limiter** (**Target FPS**, in the in-session quick menu; the path is not verified) | **30** from the first minute; it is on at 60 by default | **[doc]**; on a Xiaomi 17T Pro (cooling not stated) a 30 cap set in DXVK held 29.5 fps over a 15-minute route with the fewest long frames **[other]** |
| **Automatic FPS reduction** | Off at a 30 cap: its next step is 23 fps. It starts off on a Fold 7; whether its switch shows there is not verified | **[doc]** |
| Exec arguments | `-nobattleye`, Rockstar's switch for Story Mode without BattlEye | **[doc]**; without it story mode ended as it loaded on an AYN Thor **[other]** |
| DXVK memory budget | Only if GPU memory keeps growing: the container variable `DXVK_CONFIG=dxgi.maxDeviceMemory=2048;dxgi.maxSharedMemory=2048`, then 1024; the container's own setting does not reach DXVK. *Corrected 3 Dec 2026 (chain D17.16; GameNative's `GraphicsTab.kt` and `DXVKHelper.java` at v1.4.1, `14c5905`, and `GraphicsTab.kt` at `f674209`):* there is no container setting for DXVK's budget: **Max Device Memory** is the graphics driver's setting (`WRAPPER_VMEM_MAX_SIZE`), so the typed variable is the only way | **[doc]**; the failure it cures was on a Mali phone |
| **Enable LSFG-VK frame generation**, **Use FEX code caches (experimental)** | Off | FEX caches on: about 8 fps slower on the Xiaomi **[other]** |
| Developer options › **Disable child process restrictions** | On, with Developer options left on | Android trims child processes beyond 32, Wine's included; switching Developer options off restores the limit **[doc]** |

These belong to GameNative, so they carry over to other PC games in it.

### 3.3 In the game

Costs are 2015 PC measurements or AYN Thor readings **[other]** unless marked; none was measured on an Adreno 830.

| Setting | Value | Why |
|---|---|---|
| **VSync** | Off | **Half** is no 30 fps lock: 31.3 fps on an AYN Thor, possibly 60 on a 120 Hz session **[inferred]**; unmeasured on a Fold 7, so do not rely on it |
| Resolution | 1280×720, as the container | 1920×1080 cost about 10% on the Thor, and adds heat and memory |
| CPU-side sliders | **Extended Distance Scaling** 0; **Population Density** 50%, then lower; **Distance Scaling** 0–30% | Extended Distance Scaling has "the largest performance impact" in traffic; Population Density costs two to three times more in play than in the benchmark |
| Shadows and reflections | **Normal**; **Soft Shadows** Sharp; **Extended Shadows Distance** 0; **High Resolution Shadows**, **Long Shadows**, **Reflection MSAA** off | Shadow maps were about 1,000 of 4,155 draw calls in one captured frame |
| **MSAA**, **Post FX**, **Tessellation**, **Ambient Occlusion**; **Grass Quality** | Off or Normal; Normal | GPU heat, little frame rate while the CPU sets the pace **[inferred]**; grass also costs CPU outside the city |
| **Population Variety**, **Texture Quality**; **DirectX Version** | Low, Normal; DirectX 11 | Memory only; DirectX 11 was faster than 10 and 10.1 |

Check the resolution and VSync in the graphics menu before every session and after every driver change: after a crash the game rewrites `settings.xml` to 800×600 and VSync Half **[report]**, and a driver swap may reset it too **[inferred]**.

### 3.4 What to expect

A bare Fold 7 should hold the 30 cap in Legacy at these settings, with a thin margin at best **[inferred]**. That is a guess from a Lenovo Y700 Gen 4 tablet with the same chip ("just above 40 FPS" at 720p Normal; app, edition and length not stated) **[8E]** and from a Xiaomi 17T Pro whose scripted driving ran at about 0.7–0.8 of its benchmark rate **[other]**.

### 3.5 Experiments, in order

These wait until Legacy reaches gameplay. The first two settle the settings and the start, so they come before the long run.

1. **Cold headroom:** the built-in benchmark from a cool start, limiter off. Add `-benchmark -benchmarkFrameTimes` to the container's exec arguments (or to `commandline.txt` next to `GTA5.exe`). The game runs five passes, writes its results to `Documents\Rockstar Games\GTA V\Benchmarks\` in the container and exits **[doc]**. Judge the last pass (pass 4, the 117 s drive). Under about 43 fps, lower the settings first **[inferred]**: the Xiaomi's driving ran at about 0.7 of its benchmark figure (30 / 0.7 = 43). Remove the switches afterwards; the benchmark's file read about 10% high on the Thor **[other]**.
2. **Heat or Samsung's clamp?** Section 1.2, read 5, in the first two minutes of the next run.
3. **Does the 30 cap hold for 30 minutes?** One city route from a cool start, on two different occasions (report 07, section 5), recorded with `python3 kit/f7.py bench --package app.gamenative --target 30 --minutes 30 --cool-to 35 --label <name>`. Judge it by the late-frame test (see "Late frame" above). Since 2 December 2026 the kit does this itself: the run's summary starts with a floor verdict (strict, practical, fail or void) and a late-frame count for each minute ([report 07](07-proving-a-30-fps-floor.md), section 3). It does not yet void a warm start or a kill, so also check the start check and the summary's events. To count by hand, or to check the kit, use the run's `bench/<label>/frames.csv`, in the kit's session folder:

```sh
python3 -c 'import csv,sys,collections as C
n,l,g=C.Counter(),C.Counter(),C.Counter()
for r in csv.DictReader(open(sys.argv[1])):
    m,i=int(float(r["t_s"])//60)+1,float(r["interval_ms"])
    if i>1000: g[m]+=1
    else: n[m]+=1; l[m]+=i>37.5
for m in sorted(n): print("minute",m,":",n[m],"frames,",round(100*l[m]/n[m],1),"% late,",g[m],"gaps")
k=[m for m in n if m>1]; print("minutes 2 on:",round(100*sum(l[m] for m in k)/max(1,sum(n[m] for m in k)),1),"% late")' frames.csv
```

4. **Limiter 40 with Automatic FPS reduction on** (40, 30, 20), only once the panel reads 120 Hz with GameNative in front: a one-refresh miss is 33.3 ms at a 40 cap and 41.7 ms at 30 **[inferred]**. The one measured comparison, on the Xiaomi, found 40 worse than 30 **[other]**.
5. **Turnip Gen8 V38** against the default V30; recheck the graphics menu after the swap.
6. **Population Density** and **Distance Scaling** at 0, 50 and 100%; then `WINE_SLEEP0_THROTTLE=100,50` as a container variable ([report 04](04-gta-v-in-gamenative.md), section 5).

### 3.6 Enhanced: the short test

1. Install **GTA V Enhanced** in GameNative first: it is a separate Steam app (3240220) under the same licence. Then a new container at the defaults, with **VKD3D 3.1** as the DX wrapper version (the default 2.14.1 is older than the game); check that **DX Wrapper** reads VKD3D.
2. `-nobattleye` in the exec arguments (untested for Enhanced).
3. In the game: **Enable Ray Tracing**, **Frame Scaling**, frame generation, **VSync** and **Frame Limit** off, the lowest quality steps.
4. Cold reading: GameNative's FPS limiter off, five minutes of city driving, no longer.

At most three launches. Stop at a launcher or activation failure with no setting to fix it, at two crashes or kills in one session, or at a cold uncapped city rate under about 43 fps **[inferred]**, and keep pursuing the Legacy key (section 3.1). On a Steam Deck at a 40 fps target, Enhanced at lower settings drew 8–9 W of CPU power against about 3 W for Legacy **[other]**.

## 4. When the floor breaks

| What is seen | Likely cause | Check | Next step |
|---|---|---|---|
| Slow from the first minute while menus hold 30 | A hot start | The first five-second line: `thermal` 2–4, a GPU cap from the start (160–222 MHz at status 4 on the owner's phone **[F7]**) | Void: stop and cool until the start check passes |
| Ocarina falls to 20 as the session goes on | Heat | `thermal` rising, the second GPU number below 1200 | Section 1.1; section 2.4 |
| Ocarina starts at 20 after a menu on a cool phone, other starts are fine | The GPU's top clock was left lowered | The first GPU number far below the second | **Keep GPU clock up** for that start |
| Clocks capped within the first minute at thermal status 0 | Samsung's policy | Section 1.2, read 5 | Only once a cool-start baseline exists: the app out of and in Gaming Hub (Gaming Hub › My games › More options › **Add games**; if it refuses the app, Good Lock › Game Booster+ › **Game category settings**), as in [report 02](02-fold-7-heat-power-and-samsung-limits.md), section 3.2. Set **Game optimization** back to Standard afterwards |
| 1–20 fps on a first visit to an area, then normal | Pipeline cache warm-up | Compile lines in the log | Not a failure: repeat the route |
| Long hitches, single digits with little free memory, or the app closes | Memory pressure, a kill or a crash | MemAvailable and `memory maps` in the log; `dumpsys activity exit-info` | Section 2.5; report 06 |
| GTA V back at 800×600, or locked at 30 or 60 | settings.xml reset, or the limiter at its default 60 | The graphics menu | Set it again |
| GTA V paces unevenly at a 40 cap | The panel is at 60 Hz for the app | Section 1.2, read 3 | Use 30 |
| The counter shows 60 while the game feels like 30 | Frame generation is on | The app's own game-fps figure | Turn it off |

## 5. Not worth the time

- **Package-name spoofing, disabling the GOS package, `cmd game mode performance`:** none moved Samsung's clamp on a Galaxy Tab S8 Ultra **[other]**, though that app itself asked for sustained-performance mode; the command is refused unless the app declares the mode **[doc]**.
- **Raising Thermal Guardian's threshold, or a "disable thermal throttling" switch:** the slider moves at most 2 °C **[report]**, against about 4 °C past the severe line at the start of the 23:30 session on 1 December **[inferred]**; the switch does not exist on retail phones (report 12). *Corrected 3 Dec 2026 ([chain link 5](../../chain/05-heat.md), L5.19, which replaces L5.7; S5.5):* the two figures cannot be compared. The slider moves Samsung's own throttling threshold, not Android's skin line on which the 4 °C was read, and nobody has measured what it does to the clocks. Raising it stays on this list because no setting is known to lift Samsung's limits without root, and report 12 calls raising it on a phone that reaches status 4 the one unsafe change: leave the slider at 0 and start cool.
- **Waiting for mesh-shader drivers, Turnip for Ocarina, DXVK 3.x for GTA V, ntsync or TSO off, pinning threads to the prime cores:** measured slower, riskier, or no gain.
- **The Samsung Performance SDK as a clock floor:** requests were held for at most 1 s on a Galaxy Z Fold 8 Ultra, with no frame-rate gain measured **[other]**.
- **Bypass charging as a frame-rate lever:** the same floor on a OnePlus 13 **[8E]**, and only for an app Samsung treats as a game **[vendor]**.
- **A 45 or 40 fps cap in Ocarina:** both run at 30, and there is no 24 fps step **[doc]**.

## 6. What would change this plan

- The first cool-start logs, report 12's run A first: they replace every inferred figure here.
- F7 build 3's first log, and the next build's decision on **Keep cave walls** after the flicker test.
- Banana Native's first release under the new key (#700, #710), and a GameNative release after v1.4.1.
- A firmware update to One UI 8.5 or 9 (a new GPU driver; on One UI 9 Android 17's memory limiter): a separate step after a cool-start baseline, then section 1.2 again.
- A measured fan or cooler run on the phone, and a Steam answer on the Legacy key.
