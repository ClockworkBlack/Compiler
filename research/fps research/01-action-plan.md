# FPS research 01: action plan for holding 30 fps

> Compiled on 2 December 2026 for the Samsung Galaxy Z Fold 7, model SM-F966U1 (Snapdragon 8 Elite for Galaxy, Adreno 830, 12 GB or 16 GB, no root, bare phone). The owner's phone is the 16 GB model and runs Android 16 (SDK 36) with Qualcomm's driver 512.800.39, not One UI 9 / Android 17 **[F7]**. This is the "what to do, in what order" page for the Switch 2 remake of *Ocarina of Time* in Banana Native (the owner runs this repository's Banana Native F7 build) and for *Grand Theft Auto V* in GameNative. The evidence behind each step is in reports 02–07 and in [report 12](../12-fold7-heat-fix/README.md), the study of heat on this phone. Labels: **[F7]** measured on a Fold 7 · **[8E]** measured on another Snapdragon 8 Elite / Adreno 830 device · **[other]** measured on other hardware · **[doc]** read in source, release notes or official documentation · **[vendor]** vendor statement · **[report]** user report · **[inferred]** reasoning from sourced facts · **[lead]** unverified.

## Bottom line

- **No evidence supports a 30 fps floor everywhere for a 20–30 minute session on a bare Fold 7.** Ocarina: 30 fps in interiors and light scenes is likely from a cool start, but unproven **[inferred]**; Kokiri village, Hyrule Field and Castle Town sit at 20 even on a fan-cooled AYN Odin 3 with this chip **[8E]**, so plan on 20 there. GTA V Legacy: a 30 cap is a guess to test **[inferred]**, and the owner's copy does not reach gameplay yet. Nothing supports planning on 40 in either game.
- **Start cool, every session: it is the first step.** All four Ocarina sessions on the owner's phone on 1 December started hot (thermal status 2–4; the evening three ran back to back), and the system set the clocks, not the app: at status 3 Kokiri ran 6.0–17.9 fps and at status 4 3D scenes ran 0.5–6.8 fps, while menus held about 30 **[F7]**. Start only when report 12's start check passes (section 1.1).
- **What has been measured on a Fold 7.** Ocarina on the owner's phone, from hot starts only; a cool-start frame rate is unmeasured. GTA V: no gameplay measurement, only uncontrolled telemetry medians. The first job is one logged session from a cool start ([report 07](07-proving-a-30-fps-floor.md); [report 12's proof plan](../12-fold7-heat-fix/08-proof-plan.md)).
- **Heat sets the floor.** In ten published stress runs a bare Fold 7 kept 45.4–66.9% of its best loop after about 20 minutes (median about 52%) **[F7]**. On the owner's phone thermal status 2 already cost a fifth to nearly two thirds of the GPU clock **[F7]**. Plan on about 4 W of whole-phone power; report 12 estimates 3–4 W **[inferred]**. A GPU-bound scene holds a 30 cap only if a cold phone runs it at about 58 fps uncapped **[inferred]**, a break-even estimate untested on a Fold 7.
- **Ocarina:** the F7 build on the System driver, **Recommended**, **Frame rate cap** 30 in houses, dungeons and menus and 20 before open areas, **Draw distance** Medium outdoors, and `DM_VK_PREWARM=0` until a one-off warm-up is done; **Keep GPU clock up** and frame generation off. **Keep cave walls (Qualcomm)** is on by default in the F7 build and costs frames; its test is pending (section 2).
- **GTA V Legacy: cap at 30 from the first minute** with GameNative's **FPS limiter** (on at 60 by default), the game's **VSync** Off and **Automatic FPS reduction** off. 40 with the ladder is an experiment (section 3).
- **GTA V Enhanced is unproven.** No launch of it is recorded on the owner's copy, nobody has shown it reaching gameplay in GameNative, and it needs more CPU than Legacy. Run the short test in section 3.6 and keep pursuing the Legacy key.
- **Frame generation stays off while proving a floor.** It adds displayed frames, not rendered ones, and SurfaceFlinger and GameNative's counter count the generated frames.

## 1. Start cool, then read the phone once

### 1.1 Every session: start cool

Once the phone was hot, the system set the clocks and nothing in software raised them **[F7]**. This routine comes before everything else. It is report 12's checklist in short ([02-start-cool-checklist.md](../12-fold7-heat-fix/02-start-cool-checklist.md)); it is about the phone, so it applies to GameNative and other runners too.

**Before the session**

| Do | Why | Evidence |
|---|---|---|
| Charge earlier, then unplug. Play sessions of 20–30 minutes on battery, starting with 60–90% charge. Never play on a wireless charger | Charging adds heat in the chip's half of the phone. Bypass charging gave +4.8% average frame rate and the same floor on a OnePlus 13 | **[8E]**; report 12 |
| Take the case off | The heat sits at the top of the camera half | **[F7]**, qualitative; the gain is unmeasured |
| Restart the phone, wait two minutes and open nothing else. Aim for 8 GB or more available (Settings › Device care › Memory) | Two sessions on 1 December began with 6.2 and 8.5 GB already in compressed swap; the game added about 6 GB after its first frame, and Android closed one session for memory | **[F7]** |
| Let it rest until cool: screen off, unfolded, standing, in the coolest room (about 22 °C or cooler), out of the sun. No fridge or ice: moisture condenses inside a chilled phone | One reviewer's stress run kept 52%, and 22% "when the ambient temperatures were higher" (no temperatures given) | **[F7]**, uncontrolled |
| Nothing working in the background: in Banana Native the game's card reads plain **Ready**; no system, Play Store or Galaxy Store update and no backup running | On 1 December one compile thread used 29% of the app's CPU time | **[F7]** |
| Brightness near the middle, set by hand, with **Adaptive brightness** and **Extra brightness** off; power saving off; **Performance profile** on Standard (Settings › Device care › Performance profile) | The screen shares the watt budget; power saving can limit CPU speed and hold 60 Hz | **[inferred]**; **[report]**; **[vendor]** |
| Play open on a stand with a separate controller, hands off the camera half. Folded: fingers off the top of the cover screen and of the back | The same heat spot | **[F7]**, qualitative |

**The start check.** Start the game and stop at the title screen. Open the in-game panel (the phone's Back, or a swipe in from the right edge) › Controls › **Show the log over the game**. Every five seconds the log shows a line that ends `thermal N, headroom H; CPU MHz …; GPU MHz now/cap`.

| Reading | Where | Start | Do not start |
|---|---|---|---|
| `thermal` | the five-second line | 0 | 1 or more |
| `headroom` | the five-second line | 0.70 or less | above 0.70 |
| `GPU MHz`, second number | the five-second line | 1200 | anything lower |
| Battery temperature | the overlay | 35 °C or less | above 35 °C |
| CPU lines | the overlay | `2.0/3.5` and `2.0/4.5 GHz`, or higher first numbers | a first number of 1.8, 1.7 or less |

All five must pass. If one fails, in-game panel › **Stop the game**, and rest again. The marks are report 12's: 35 °C is a test-lab habit, not a Samsung limit, to be adjusted once the phone's rested values are read.

- The F7 build now in the repository shows a notice at a start on a warm phone (thermal status 2 or more, or a headroom of 0.85 or more) **[doc]**. It catches a hot phone; it does not say the phone is cool enough. **Start anyway** is always offered: do not use it for a session that counts.
- Do not go by the overlay's dot. It is expected red even on a cool Fold 7, because Samsung appears to hold this app's CPU near 2.0 GHz, as a Galaxy S25+ log shows **[8E]**.
- With a PC, over wireless debugging and with the phone unplugged, the kit runs the same check, adds no charger, 8 GB available and less than 4 GB in swap, and records the cooling curve while it waits ([kit/README.md](../../kit/README.md)). After a Banana Native run, share the log (game page ⋯ › **Share log**) and read it: COOL is the pass on heat. The floor itself needs report 07's late-frame test.

```sh
python3 kit/f7.py heat check
python3 kit/f7.py heat wait --max-min 30
python3 kit/f7.py heat log <file> --table
```

**During and after**

- Watch the five-second line. The second `GPU MHz` number falling below 1200, or `thermal` above 1, is the first sign of heat: pause or stop. Stay in the app during a run.
- Do not play on to let a hot phone settle: on 1 December two and a half minutes of throttled play did not bring it out of status 4 **[F7]**. Stop the game, unfold the phone, stand it up, screen off.
- Never test back to back. How long this phone takes to cool is not measured: go by the start check, not the clock.
- Hold firmware updates (One UI 8.5 or 9) until a cool-start baseline exists. They are one-way, and a new GPU driver empties Banana Native's pipeline cache **[doc]** ([report 06](06-memory-and-platform-stability.md)).

A desk fan or a cooler is an experiment, not a setting (report 12's run E). No cooler has been measured on any book-style foldable. A desk fan across the open phone is the cheap arm. A cooler belongs on the rear glass of the camera half, never across the hinge; the phone has no magnets, so a magnetic cooler needs an adhesive ring or a thin magnetic case **[report]**. Power it from the wall or a power bank, never from the phone, run it at a low or middle setting, and stop if moisture appears. One clip-on cooler changed the worst stress loop by ×1.03 to ×1.43 on a Galaxy S24 FE and two iPhones, single runs **[other]**; on a Fold 7 the gain could be anything from nothing to about ×1.4 **[inferred]**.

### 1.2 Once: read the phone

The owner's logs of 1 December already give Android 16 (SDK 36), driver `0x80320027`, 16 GB (MemTotal 15,103 MiB) and a top GPU step of 1,200 MHz **[F7]**. Take the reads below once, on a cool phone, and again after any firmware update. `python3 kit/f7.py doctor` does several of them; for Banana Native, report 12's proof plan, section 2, adds the rest.

| # | Read | How | What the answer decides |
|---|---|---|---|
| 1 | Firmware | Settings › About phone › Software information (One UI version, build number); `adb shell getprop ro.build.display.id` and `adb shell getprop ro.build.id` | The logs say Android 16, most likely One UI 8.0 **[inferred]**; the One UI version decides which Samsung settings exist. Android 17's memory limiter comes only with an update to One UI 9, and the custom-driver crash needs a later Android base still; updates cannot be undone ([report 06](06-memory-and-platform-stability.md)) |
| 2 | RAM tier | `adb shell cat /proc/meminfo` (first line, MemTotal) | About 15 GiB is the 16 GB model, the owner's **[F7]**; about 11 GiB the 12 GB model. It picks the memory checklist of report 06 |
| 3 | The phone's heat thresholds | `adb shell dumpsys thermalservice`, rested and warm | Turns headroom into degrees for this phone; until then the figures come from a Galaxy S25 Ultra ([08-proof-plan.md](../12-fold7-heat-fix/08-proof-plan.md), section 2) |
| 4 | Refresh rate with each app in front | `adb shell dumpsys SurfaceFlinger --latency "<layer>" \| head -n 1` (8,333,333 ns is 120 Hz; the layer name from `adb shell dumpsys SurfaceFlinger --list`); `adb shell getprop ro.surface_flinger.game_default_frame_rate_override` | A 40 fps cap paces evenly only at 120 Hz. Android 15 and later default game apps to 60 Hz unless the app asks for more **[doc]**; untested on Samsung's firmware. Under Banana Native the owner's panel moved between about 30 and 120 Hz within a session **[F7]** |
| 5 | GPU driver | Banana Native › Settings › **Readiness check** › **Copy report** (`driver.version`), and the `[vk] driver` line of the game's log | `0x80320027` (Qualcomm 512.800.39, April 2025), Vulkan 1.3.284 on the owner's phone **[F7]**. A carrier SM-F966U on Android 17 reported `0x80320040` **[F7]**, so the driver changes with the firmware **[inferred]** |
| 6 | Clock ceilings in the first two minutes from a cool start | Banana Native: the five-second lines carry the CPU and GPU caps **[F7]**. GameNative: the adb loop in [report 02](02-fold-7-heat-power-and-samsung-limits.md), section 3.2, once a second | Ceilings that drop within about 15 s of launch at thermal status 0 and return when the app closes are Samsung's policy, not heat, as on a Galaxy Tab S8 Ultra **[other]**. With Banana Native the owner's GPU cap followed the thermal status **[F7]**; a CPU pair of 1,996 / 1,958 MHz at status 0 would be Samsung's ceiling for the app, as on a Galaxy S25+ **[8E]**. Nothing tried without root has lifted a clamp |
| 7 | Base power | Unplugged, over wireless debugging, on a game's pause screen: the kit's power reading (`f7 bench`) | The budget left for the game. About 1.2 W in a 2025 review **[inferred]**; owners reported about double after One UI 8.5 **[report]** |
| 8 | Game category | `adb shell cmd game list-modes <package>`: `dev.nxnative.android.f7` (the F7 build), `dev.nxnative.android` (the official app), `app.gamenative` | Whether Android's own cap (`cmd game set --fps`) can serve as a second limiter **[doc]**, and which Samsung settings apply |

Once, in Android's settings: **Auto Blocker** off (Settings › Security and privacy › Auto Blocker) while installing or updating a runner or using adb over USB. It blocks updates of sideloaded apps and "commands by USB cable" **[vendor]**. GameNative's one Developer options switch is in section 3.2.

## 2. Ocarina of Time in Banana Native

### 2.1 Build

The owner runs **Banana Native F7** from this repository ([banana/README.md](../../banana/README.md)) **[doc]**: v0.3.54 plus upstream #629 (a cheaper **Keep cave walls**), #776 (the memory-map crash fix), #661 (the Kokiri shards), #697 (graphics pipelines prewarmed first) and the bounded pipeline waits of 24 November. Its own patches put Keep cave walls on by default with Qualcomm's driver, make fewer compiles at once when memory is short, let the GPU clock floor follow the frame (menus and loading on the governor, gameplay at the top clock the system allows), size the mesh arenas, add four test sliders and battery lines to the log, and show the start notice of section 1.1. It installs next to the official app and takes its exported pack, with no new Prepare. Install the newest F7 build as banana/README.md, section "Install", describes; the build now in the repository has not yet run on the phone.

Keep the official Stable v0.3.54 (28 November 2026) beside it, from the project's own home, `git.eden-emu.dev/Wick3dPhant0m/BananaNative` **[doc]**. Copies of the project exist elsewhere and are not release channels. Neither app has #700 (texture-cache switches against low-memory kills on 12 GB phones) or #710. The next official release is signed with a new key and installs once as a new app: before it arrives, back up saves (game page › **Saves** › **Back up saves**) and export the pack (**Storage** › **Export pack…**).

### 2.2 Settings

| Setting as the app shows it | Where | Value | Evidence |
|---|---|---|---|
| **Recommended** (card "Recommended for this phone") | Game page, Performance tab | Tap it: System driver, **Performance** resolution, **Full vegetation** off. In the F7 build it also turns **Keep cave walls** on | **[doc]** |
| **Frame rate cap** | Game page › Performance › Speed, or the in-game panel › Performance | **30** in houses, dungeons and menus; **20** before open areas (field, forest, town), as report 12 advises. The default is 60. 45 and 40 run at 30 | **[doc]**; in Link's house the project's Adreno 840 test phone ended a capped run at 62–64 °C against 74 °C uncapped **[other]**. What a 20 cap saves on this phone is unmeasured |
| **GPU driver** | Game page › Performance | **System** | Turnip lost every comparison on this chip: about 20% behind at a Kokiri spot on an AYN Odin 3 **[8E]** |
| **Quality**, **Max resolution**, **Texture pool x2**, **Full vegetation** | Resolution row; Game options | Off | Together about 15 ms more a frame at a Kokiri spot on an AYN Odin 3 **[8E]** |
| **Upscaler** (shown only with Settings › Help › Tester settings on) | Game page | SGSR 1, the default. Never Native | Native 48.7 against 42.7 ms on an Adreno 840 phone **[other]** |
| **Keep cave walls (Qualcomm)** | Game options, or the in-game panel › General (live) | Official v0.3.54: **off**. F7 build: on by default; leave it on, and turn it off in open fields only if 20 fps is not held (report 12). With it off, walls, rocks and trees can vanish, in Hyrule Field too | Official build, on: Hyrule Field 20.1 → 12.5 fps on an AYN Odin 3 **[8E]**. F7 build: 11–15% fewer fps than no split on the Odin 3 **[8E]**, and 36–42 ms of encoder CPU a frame in dense frames on the owner's phone, where fences and wooden things still flash with it on **[F7]**. Its A/B is pending ([banana/README.md](../../banana/README.md), "Testing the flicker") |
| **Keep GPU clock up** | Game page › Performance › Speed | Off, the default. On for one start only if play sticks at 20 fps after a menu on a cool phone while the five-second line shows the GPU clock far below its cap. It adds heat | AYN Odin 3 **[8E]** |
| **Frame generation** | Settings | Off | [report 05](05-frame-pacing-frame-generation-upscaling.md) |
| **Draw distance** | In-game panel › Performance (a live slider), or Game settings › Advanced | **Medium (150)** outdoors; **Short (80)** if the phone still warms; about 50 in Castle Town (**Very short** is 40) | Hyrule Field walk: about 2,600 → 1,445 draws and 21.6 → 26.5 fps at 150; Castle Town market 33.4 → 24.7 ms of GPU at 50; Adreno 840 phone **[other]** |
| **Fog at the cut** | Same places | **Light**, with a Draw distance | Hides the cut **[doc]** |
| For margin at 30: **Fog at the cut**, **Foliage distance**, **Model detail distance**, **Shadow range** | Same places | With Draw distance Short: fog Strong, foliage Short (35%), model detail 0.5, shadow range Very short (50) | All five: 30.0 → 19.9 ms of GPU at a Kokiri spot on an AYN Odin 3, with bare distance and white haze **[8E]** |
| Overlay | Settings › Display › Overlay, or the in-game panel › Display | On, with the battery and CPU items | The gauge for the start check; its dot is not (section 1.1) |

**Extra environment** (game page › Performance › Advanced › **Extra environment**; on the cover screen tap **Show**) takes one `KEY=VALUE` line each and applies at the next start:

```
DM_VK_PREWARM=0
```

It stops background pipeline compiles beside the game; on 1 December one compile thread used 29% of the app's CPU time **[F7]**. The cost is a longer hitch the first time each new area is drawn. On the official app or an F7 build before build 3, report 12 also adds `DM_VK_GPU_FLOOR=0`; build 3's floor already follows the frame ([03-runner-cool-profile.md](../12-fold7-heat-fix/03-runner-cool-profile.md), section 2).

**The one-off warm-up.** A new install, and any new GPU driver, starts with an empty pipeline cache: the F7 build's first save load on the owner's phone ended in a 35.7 s frame and a close for memory **[F7]**. Once, on a cool, freshly restarted phone, take the `DM_VK_PREWARM=0` line out, stay at the title screen until the log shows `prewarm: N of N pipeline keys`, expect several starts, then cool the phone again before playing (report 12's cool profile, section 5).

### 2.3 What to expect

The game shows 60, 30 or 20 fps and nothing between. Frames that steadily cost more than about 34–35 ms are shown at 20 fps, 50 ms each **[inferred]**, scaled from the documented rule.

| Scene | AYN Odin 3, fan-cooled, same chip **[8E]** | The owner's Fold 7, hot starts **[F7]** | Bare Fold 7, cool start **[inferred]** |
|---|---|---|---|
| Menus, title, movies | – | 27.7–30.2 fps at every thermal status | 30 |
| Light scenes | – | official app, morning: median 29.7 fps; F7 build at status 3: 14.7–17.9 in light Kokiri views | 30, unproven |
| Deku Tree B1, a Kokiri path, the forest exit | 30 fps at 24–26 ms of GPU | no log by scene | 30; 20 once the GPU cap falls below about 760–830 MHz |
| Kokiri standing spot | 30.2 fps, 1.4–3.3 ms to spare | no log by scene | 30, with a thin margin |
| Kokiri village | 20.0 fps | F7 build at status 3: 7.4–8.6 in dense views | 20 |
| Hyrule Field | 20.1 fps | no log | 20 |
| Castle Town market | 22 fps | no log | 20 or lower |
| Open scenes, area not recorded | – | official app, morning: median 17.7 fps | 20 |

The Odin 3's village, field and market readings had Keep cave walls off. No session on the owner's phone started cool; the morning one reached thermal status 3 after 4.7 minutes of play from a start at status 2 **[F7]**. The closest bare-phone evidence is a Galaxy S25 Edge in a sibling runner (DroidPlay Core), standing in Kokiri Forest for 15 minutes from a cold start **[8E]**: 21–29 fps at full render scale with the GPU clock capped from the first minutes, 30 fps for 9 minutes at 75%, and 30.0 fps for all 15 minutes only at 50%. By clock scaling, even the fully trimmed Kokiri frame (19.9 ms at 1050 MHz) holds 30 only while the GPU cap stays above about 650 MHz **[inferred]**, more than the owner's phone allowed in play at status 3 (389–607 MHz) **[F7]**.

Report 12's targets **[inferred]**: 30 fps in light scenes for 30 minutes is likely from a cool start, unproven; 20 fps outdoors for 30 minutes is expected only with the work cuts plus airflow or a cooler, unproven; 30 fps outdoors is not reachable on the bare phone as the scene is rendered today.

### 2.4 When outdoor scenes miss

1. Check the start. A run whose first five-second line read `thermal` 2 or more is void, not a result (section 1.1).
2. Cap **20** before open areas, with **Draw distance** Medium and **Fog at the cut** Light (report 12's run C). If 20 is still not held, turn **Keep cave walls** off in open fields, or add `DM_VK_OQ_SPLIT_EVERY=4` under Extra environment (single far objects can drop out for a frame).
3. To try for 30, turn on all five distance settings and read GPU busy on the five-second line. It has to stay under about 31 ms **[inferred]**: frames above about 34–35 ms step to 20, and on the Odin 3 the frame ran 2.2–3.5 ms above GPU busy.
4. Remove heat: posture, room, then a desk fan or a cooler (section 1.1; report 12's runs D and E).
5. If that is not enough, the remaining options are other apps of the same family, each with its own pack and bugs. DroidPlay Core has a **Render scale** (50% is what held 30 on the S25 Edge, on a development build). Swap2-Native has **Grass and plants: none** with **Fog** off (Hyrule Field about 22 to 28 fps on a POCO F7 Ultra) and **Mesh geometry** off (30 fps at one spot, at the cost of much of the foliage) **[8E]**. Neither shows a held 30 in Hyrule Field with the picture intact.
6. Otherwise accept 20 fps outdoors, which the game runs at full speed, and re-measure when a new build or release arrives.

No driver change is coming to help: no Qualcomm driver for this chip has mesh shaders, and the one Turnip build that has them was still about 20% slower on an AYN Odin 3 **[8E]** ([report 03](03-ocarina-of-time-in-banana-native.md)).

### 2.5 Session survival

- **16 GB (the owner's phone):** start with 8 GB or more available after a restart (section 1.1), and stay in the app: the morning session was killed while the app was in the background **[F7]**. Start with **RAM saver** off and decide from the log ([report 06](06-memory-and-platform-stability.md)).
- **12 GB:** on a 12 GB AYN Odin 2 (Adreno 740) the game was killed for low memory 15.5–20.5 minutes in, in 6 of 7 runs **[other]**. Until a release carries #700: **RAM saver: Strong** on (game page, Performance tab, Advanced), **Soft textures** on after a kill, `DM_VK_IMG_RESERVE_MB=1536` under Extra environment, nothing else open. The Preview channel's lower memory caps for 12 GB phones are unmeasured.
- **Both:** watch the log line `memory maps: N of 65530`. Near 50,000 in the first minutes points at prewarm: set `DM_VK_PREWARM=0`. The F7 build carries the fix (#776); the official app has none, and its session on the owner's phone peaked at 40,705 **[F7]**.
- After any unexpected close, run `adb shell dumpsys activity exit-info dev.nxnative.android.f7` (or the official app's package) to tell a low-memory kill from a crash ([report 06](06-memory-and-platform-stability.md)).

## 3. GTA V in GameNative

### 3.1 Which edition

All the evidence is about **Legacy**, and the owner cannot play either edition yet **[F7]**. Legacy shows "Activation Required" and closes after a minute or two: Steam has issued the account no CD key, so the fix is on Steam's side (see `kit/gamenative/README.md`). No launch of **Enhanced** is recorded; that the Steam link alone activates it is a deduction. Section 3.6 is the short test for Enhanced.

Before measuring, undo the diagnosis settings left in the container: delete `STEAMHOST_LAUNCH_PARAMS`, `WINEDLLOVERRIDES` (it replaces DXVK with Wine's own D3D) and `WINEDEBUG`, turn Wine debug logs off, and set the Wine version back to proton-11.0-2-arm64ec-13, **FEXCore Preset** to Intermediate and **Display Server** to Gamescope ([report 04](04-gta-v-in-gamenative.md)).

### 3.2 Container and launcher

| Setting | Value | Evidence |
|---|---|---|
| GameNative version | v1.4.1 (25 November 2026), the newest release. Under Gamescope its limiter gates on the display's refresh grid, and since v1.4.1 the cap holds with frame generation armed | **[doc]** |
| Container defaults for this phone | Leave them: Bionic, proton-11.0-2-arm64ec-13, **FEXCore Preset** Intermediate, Wrapper with Turnip Gen8 V30, DXVK 2.4.1-gplasync, 1280×720, Gamescope. Check them: **Auto-apply known config** is on by default, and containers saved before Gamescope became the default stay on X11 | **[doc]** |
| ntsync, FEX Multiblock, TSO | Leave on | On a Xiaomi 17T Pro ntsync off was 62% slower, Multiblock off 31% slower, and TSO off crashed after about 90 s; on an AYN Thor TSO off was about 9% faster, inside the run-to-run spread, with one game exit in about ten runs **[other]** |
| **FPS limiter** (**Target FPS**, in the in-session quick menu) | **30** from the first minute. It is on at 60 by default | **[doc]**; on a Xiaomi 17T Pro (cooling not stated) a 30 cap, set with DXVK's limiter, held 29.5 fps over a 15-minute city route with the fewest long frames **[other]** |
| **Automatic FPS reduction** | Off at a 30 cap: its next step is 23 fps. It starts off on a Fold 7 | **[doc]** |
| Exec arguments | `-nobattleye`, Rockstar's switch for Story Mode without BattlEye | **[doc]**; without it the game ended as story mode loaded on an AYN Thor **[other]** |
| DXVK memory budget | Only if GPU memory keeps growing: the container variable `DXVK_CONFIG=dxgi.maxDeviceMemory=2048;dxgi.maxSharedMemory=2048`, then 1024. The container's own budget setting does not reach DXVK | **[doc]**; the failure it cures was seen on a Mali phone, not on Adreno |
| **LSFG-VK frame generation**, **Use FEX code caches (experimental)** | Off | FEX caches on: about 8 fps slower on the Xiaomi 17T Pro **[other]**; reports 04 and 05 |
| Developer options › **Disable child process restrictions** | On, and Developer options stay on | Android trims child processes beyond 32, and Wine's processes are GameNative's children; turning Developer options off turns the restriction back on **[doc]**. The switch's name on the owner's firmware is not checked |

The defaults, the limiter and the ladder belong to GameNative, so they apply to any PC game in it ([report 04](04-gta-v-in-gamenative.md)).

### 3.3 In the game

| Setting | Value | Why |
|---|---|---|
| **VSync** | Off. Do not rely on **Half** as a 30 fps lock: it gave 31.3 fps on an AYN Thor and may give 60 on a 120 Hz session | **[other]**, **[inferred]** |
| Resolution | 1280×720, matching the container | 1920×1080 cost about 10% on an AYN Thor, where the CPU set the pace, and adds heat and memory **[other]** |
| **Extended Distance Scaling** | 0 | "The largest performance impact" of all settings once traffic, chases and grass are in view; a PC test with no figure **[other]** |
| **Population Density** | 50%, then lower | Costs two to three times more in play than in the benchmark, on PC **[other]** |
| **Distance Scaling** | 0–30% | Fewer objects for the main thread; no figure, and the PC guides disagree **[other]** |
| Shadows and reflections | **Normal**, with **Soft Shadows** on Sharp, **Extended Shadows Distance** at 0, and **High Resolution Shadows**, **Long Shadows** and **Reflection MSAA** off | Shadow maps were about 1,000 of 4,155 draw calls in one captured PC frame **[other]** |
| **Grass Quality** | Normal | CPU and GPU work outside the city, on PC **[other]** |
| **MSAA**, **Post FX**, **Tessellation**, **Ambient Occlusion** | Off or Normal | Less GPU heat; little or no frame-rate gain while the CPU sets the pace **[inferred]** |
| **Population Variety**, **Texture Quality** | Low and Normal | Memory only; no frame-rate effect, on PC **[other]** |
| **DirectX Version** | DirectX 11 | Faster than 10 and 10.1 on PC **[other]** |

Before every session, and after every driver change, open the graphics menu or `Documents\Rockstar Games\GTA V\settings.xml` and check the resolution and VSync. After a crash the game rewrites the file to its defaults (800×600, VSync Half) **[report]**, and a driver swap may reset it too **[inferred]**.

### 3.4 What to expect

A bare Fold 7 should be able to hold the 30 cap in Legacy at these settings, with a thin margin at best **[inferred]**. That is a guess from a Lenovo Y700 Gen 4 tablet with the same chip ("just above 40 FPS" at 720p Normal; app, edition and length not stated **[8E]**) and from a Xiaomi 17T Pro (Dimensity 9500, cooling not stated) whose scripted driving ran at about 0.7–0.8 of its benchmark rate **[other]**. It has not been measured on a Fold 7; GameNative's telemetry medians for the Fold 7 are not gameplay rates.

### 3.5 Experiments, in order

1. **Does the 30 cap hold for 30 minutes?** One fixed city route from a cool start, judged by the floor test of report 07.
2. **Is the limit heat or Samsung's clamp?** The clock log of section 1.2, read 6.
3. **Cold headroom:** the built-in benchmark (`-benchmark -benchmarkFrameTimes` in `commandline.txt` next to `GTA5.exe`; judge pass 4, the 117 s drive) with the limiter off. Under about 43 fps cold, lower settings before anything else **[inferred]**: the Xiaomi 17T Pro's scripted driving ran at about 0.7 of its benchmark figure, and 30 / 0.7 = 43. Remove the two switches afterwards, and note that the benchmark's own file read about 10% above frames divided by time on an AYN Thor **[other]**.
4. **Limiter 40 with Automatic FPS reduction on** (steps 40, 30, 20), only once the panel is confirmed at 120 Hz with GameNative in front. A frame that misses by one refresh at a 40 cap is still 33.3 ms; at a 30 cap it is 41.7 ms **[inferred]**. The one measured comparison, on the Xiaomi 17T Pro, found 40 worse than 30 **[other]**.
5. **Turnip Gen8 V38** against the default V30; check the graphics menu after the swap.
6. **In-game sliders:** Population Density and Distance Scaling at 0, 50 and 100%.
7. `WINE_SLEEP0_THROTTLE=100,50` as a container variable, judged by temperature and long frames at the same cap ([report 04](04-gta-v-in-gamenative.md), section 5).

### 3.6 Enhanced: the short test

1. A new container at the defaults, with **VKD3D 3.1** chosen as the DX wrapper version (the default 2.14.1 is older than the game). Check that **DX Wrapper** reads VKD3D.
2. `-nobattleye` in the exec arguments (untested for Enhanced).
3. In the game: **Enable Ray Tracing** off, the lowest quality steps, **Frame Scaling** and frame generation off, **VSync** Off, **Frame Limit** off. A later try of the game's FSR 1 or FSR 3 scaling is a test: it can help only if the GPU is the limit, and nobody has shown it working on this stack.
4. For the cold reading, switch GameNative's FPS limiter off and drive in the city for five minutes, no longer: an uncapped run heats the phone most.

Allow at most three launches. Stop at a launcher or activation failure that has no setting to fix it, at two crashes or kills in one session, or if the cold uncapped rate in city driving is under about 43 fps **[inferred]**, and go back to the Legacy key. On a Steam Deck at a 40 fps target, Enhanced at lower settings drew 8–9 W of CPU power against about 3 W for Legacy **[other]**, so it will not be the easier edition.

## 4. When the floor breaks

| What is seen | Likely cause | Check | Next step |
|---|---|---|---|
| Slow from the first minute while menus still hold 30 | A hot start | The first five-second line: `thermal` 2–4 and a GPU cap from the first reading (160–222 MHz at status 4 on the owner's phone **[F7]**) | Void: stop the game and cool the phone until the start check passes (section 1.1) |
| Ocarina falls to 20 as the session goes on | Heat | The five-second line: `thermal` rising, the second GPU number below 1200 | Section 1.1; the 20 cap and the distance settings (section 2.4) |
| Ocarina starts at 20 after a menu on a cool phone, other starts are fine | The GPU's top clock was left lowered | The five-second line: the first GPU number far below the second | **Keep GPU clock up**, for that symptom only. The F7 build 3 already keeps gameplay at the top clock allowed; whether that ends the symptom is unmeasured |
| Clocks are capped within the first minute at thermal status 0 | Samsung's policy | The clock log (section 1.2, read 6) | Compare with the app added to Gaming Hub and without; nothing tried without root has lifted it |
| 1–20 fps on a first visit to an area, then normal | Pipeline cache warm-up | Compile lines in the log | Not a failure: repeat the route |
| Long hitches or a slide to single digits with little free memory | Memory pressure | MemAvailable and the `memory maps` line in the log | Section 2.5; report 06 |
| The app closes | Low-memory kill or crash | `adb shell dumpsys activity exit-info <package>` | Report 06 |
| GTA V comes back at 800×600, or locked at 30 or 60 | settings.xml was reset, or the limiter is at its default 60 | The graphics menu | Set it again |
| GTA V paces unevenly at a 40 cap | The panel is at 60 Hz for the app | Section 1.2, read 4 | Use 30 |
| The counter shows 60 while the game feels like 30 | Frame generation is on | The app's own game-fps figure | Turn it off |

## 5. Not worth the time

- **Package-name spoofing, disabling the GOS package, `cmd game mode performance`:** none moved Samsung's clamp on a Galaxy Tab S8 Ultra **[other]**, in a test whose app itself asked for sustained-performance mode; the command is refused unless the app declares the mode **[doc]**.
- **Raising Thermal Guardian's threshold, or looking for a "disable thermal throttling" switch:** the slider moves at most 2 °C **[report]**, against about 4 °C past the severe line at the 23:30 start **[inferred]**, and the switch does not exist on retail phones (report 12).
- **Waiting for mesh-shader drivers:** the one Turnip build that has them on this chip was still about 20% slower on an AYN Odin 3 **[8E]**.
- **Turnip for Ocarina, DXVK 3.x for GTA V, turning ntsync or TSO off, pinning threads to the prime cores:** measured slower, riskier, or no gain.
- **The Samsung Performance SDK as a clock floor:** requests were held for at most 1 s on a Galaxy Z Fold 8 Ultra, and no frame-rate gain has been measured **[other]**.
- **Bypass charging as a frame-rate lever:** +4.8% average and the same floor on a OnePlus 13 **[8E]**. It only lets a long session run plugged in, and only for an app Samsung treats as a game **[vendor]**.
- **A 45 or 40 fps cap in Ocarina:** the game runs both at 30, and it has no 24 fps step **[doc]**.

## 6. What would change this plan

- The first cool-start logs on the phone, report 12's run A first: they replace every inferred figure here.
- The F7 build 3's first log, and the next F7 build's decision on **Keep cave walls** after the flicker test.
- Banana Native's first release under the new key (#700's 12 GB switches, #710), which installs as a new app.
- A GameNative release after v1.4.1 (the Android 17 driver fix, FEX 2611-gn-13, a newer Rockstar helper).
- A firmware update to One UI 8.5 or 9: a new GPU driver and, on One UI 9, Android 17's memory limiter. Take it as a separate step after a cool-start baseline, then repeat section 1.2.
- A measured fan or cooler run on the phone, and a Steam answer on the Legacy key.
