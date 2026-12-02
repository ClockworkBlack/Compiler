# FPS research 01: action plan for holding 30 fps

> Compiled on 2 December 2026 for the Samsung Galaxy Z Fold 7, model SM-F966U1 (Snapdragon 8 Elite for Galaxy, Adreno 830, One UI 9 / Android 17, no root). This is the "what to do, in what order" page for the Switch 2 remake of *Ocarina of Time* in Banana Native and for *Grand Theft Auto V* in GameNative. The evidence behind each step is in reports 02–07. Labels: **[F7]** measured on a Fold 7 · **[8E]** measured on another Snapdragon 8 Elite / Adreno 830 device · **[other]** measured on other hardware · **[doc]** read in source, release notes or official documentation · **[vendor]** vendor statement · **[report]** user report · **[inferred]** reasoning from sourced facts · **[lead]** unverified.

## Bottom line

- **Nobody has measured either game on a Fold 7.** Everything below is carried over from other devices. The first step is therefore to measure, and [report 07](07-proving-a-30-fps-floor.md) says how.
- **Heat sets the floor.** In ten published stress runs a bare Fold 7 kept 45–67% of its cold GPU rate after about 20 minutes (median about 52%) **[F7]**. Plan on about 4 W of whole-phone power **[inferred]**. A setup holds 30 fps for a session only if it needs about half of what the cold phone can do.
- **GTA V Legacy: cap at 30 from the first minute.** A 30 cap at 1280×720 with reduced settings is the realistic target; it is a guess to test, not a finding. Nothing supports planning on 40.
- **Ocarina: 30 in light scenes, 20 in the heavy outdoor ones.** The game shows only 60, 30 or 20 fps. On a fan-cooled handheld with the Fold 7's chip, stock settings hold 30 indoors and in the Deku Tree and sit at 20 in Kokiri village, Hyrule Field and Castle Town **[8E]**. The distance settings and a cool phone are the only measured ways to move that. A 30 fps floor everywhere, for a whole session, on a bare Fold 7 is not supported by any evidence.
- **GTA V Enhanced is unproven.** It is the only edition the owner's copy can activate today, nobody has shown it reaching gameplay in GameNative, and it needs more CPU than Legacy. Run the short test in section 4.6 and keep pursuing the Legacy key.
- **Frame generation is off while proving a floor.** It adds displayed frames, not rendered ones, and the measuring tools count the generated frames.

## 1. Read the phone once

These reads take about 15 minutes and decide which branches of the plan apply. The kit's `f7 doctor` already does several of them.

| # | Read | How | What the answer decides |
|---|---|---|---|
| 1 | Firmware and Android base | `adb shell getprop ro.build.display.id` and `adb shell getprop ro.build.id` | Expect `F966U1UESECZK2` and a build ID starting `CP2A` **[doc]**. A later base changes the memory limiter and may expose the custom-driver crash: see [report 06](06-memory-and-platform-stability.md) |
| 2 | RAM tier | `adb shell cat /proc/meminfo` (first line, MemTotal) | About 11 GiB is the 12 GB model, about 15 GiB the 16 GB model. It picks the memory checklist in report 06. The one Fold 7 driver report on record came from a 12 GB unit **[F7]** |
| 3 | Android 17 memory limiter | `adb shell am memory-limiter status` | Prints `disabled` or the limits. Unknown on One UI 9 |
| 4 | Refresh rate with each app in front | `f7 doctor`, or `adb shell dumpsys display`; also `adb shell getprop ro.surface_flinger.game_default_frame_rate_override` | A 40 fps cap paces evenly only at 120 Hz. Android 15 and later default game apps to 60 Hz unless the app asks for more **[doc]**; whether One UI 9 does is untested |
| 5 | GPU driver | Banana Native → Settings → Readiness check → Copy report | Expect `driver.version 0x80320040` (Qualcomm 512.800.64), Vulkan 1.3.284 **[F7 on the carrier model]**. Read it again after every firmware update |
| 6 | Clock clamp | Start each game and log CPU and GPU clocks and their ceilings every second for two minutes, with the thermal status ([report 02](02-fold-7-heat-power-and-samsung-limits.md) lists the reads) | Ceilings that fall within the first minute on a cool phone are Samsung's policy clamp, not heat. Nothing is known to lift it, so it changes what is reachable |
| 7 | Base power | Unplugged, over wireless debugging, on a game's pause screen: the kit's power reading | The budget left for the game. About 1.2 W in a 2025 review; owners reported about double after One UI 8.5 **[report]** |
| 8 | Game category | `adb shell cmd game list-modes <package>` for each app | Whether Android's own frame cap (`cmd game set --fps`) can be used as a backstop |

## 2. Set the phone up for every session

| Do | Why | Evidence |
|---|---|---|
| Play in a room at about 22 °C or cooler, out of the sun | One stress run kept 52% of its cold rate at normal room temperature and 22% in a warmer one | **[F7]**, uncontrolled |
| Start with the phone at room temperature and the cap already set. No benchmark, shader build, download or charging just before | Under full load the phone is near its floor for most of a 20-minute run, and reviewers saw throttling start shortly after a test began | **[F7]**; the time course itself was not measured |
| Play on battery for sessions of 20–30 minutes, starting above about 60% | Charging adds heat. Bypass charging was worth +4.8% average frame rate and nothing at the floor in the one readable test on this chip family | **[8E]** |
| Take the case off; hold the phone by the cover-screen half or stand it up, so the back of the camera half is in free air | The heat sits at the camera-bar corner and mostly stays in that half | **[F7]**, qualitative; the gain is unmeasured |
| Performance profile on Standard, power saving off, moderate manual brightness | Avoids a lowered clock ceiling and a 60 Hz lock; the screen shares a budget of about 4 W | **[vendor]**, **[inferred]** |
| Close other apps and stay in the game | Free memory under about 1 GB costs frames before it costs the session | **[8E]** |
| Developer options on, with **Disable child process restrictions** on | Wine's child processes are otherwise trimmed at 32 across the device. Turning Developer options off turns the restriction back on | **[doc]** |
| Auto Blocker off while measuring or updating sideloaded apps | It blocks sideloaded updates and commands over USB | **[vendor]** |

A cooler is an experiment, not a setting. No cooler has been measured on any book-style foldable. If one is tried, it belongs on the rear glass of the camera half, on a magnetic mount when the phone is open (the phone has no magnets), never clamped across the hinge. On other phones one clip-on cooler lifted the worst stress loop by between 3% and 43% **[other]**.

## 3. Ocarina of Time in Banana Native

### 3.1 Build

Use v0.3.54 (Stable, 28 November 2026) from the project's own home, `git.eden-emu.dev/Wick3dPhant0m/BananaNative` **[doc]**. Copies of the project exist elsewhere and are not release channels. The next release is signed with a new key and installs once as a new app: before it arrives, back up saves (per-game **Saves → Back up saves**) and export the pack. Fixes for this game that are merged but in no release yet: a cheaper **Keep cave walls**, texture-cache switches against low-memory kills on 12 GB phones, and the memory-map crash fix.

### 3.2 Settings

| Setting as the app shows it | Where | Value | Evidence |
|---|---|---|---|
| **Recommended** (card "Recommended for this phone") | Game page, Performance tab | Tap it: System driver, **Performance** resolution, **Full vegetation** off | **[doc]** |
| **Frame rate cap** | Game page → Performance → Speed, or the in-game panel → Performance | **30**. The default is 60. 45 and 40 run at 30 | **[doc]**; in Link's house on the project's test phone a capped run settled at 62–64 °C where an uncapped one reached 74 °C **[other]** |
| **GPU driver** | Game page → Performance | **System**. Turnip was about 20% slower in the one comparison on this chip | **[8E]** |
| Quality, **Max resolution**, **Texture pool x2**, **Full vegetation**, the Native upscaler | Game options | Off. Together they cost about 15 ms a frame on an AYN Odin 3 | **[8E]** |
| **Keep cave walls (Qualcomm)** | Game options, or the in-game panel → General | Off on the released build. On, it took Hyrule Field from 20.1 to 12.5 fps. With it off, walls and rocks can vanish on Qualcomm's driver | **[8E]** |
| **Frame generation** | Settings | Off | [report 05](05-frame-pacing-frame-generation-upscaling.md) |
| **Keep GPU clock up** | Game page → Performance → Speed | Off. Turn it on only if a start sticks at 20 fps after a menu while other starts run at 30. It adds heat | **[8E]** |
| **Draw distance** | In-game panel → Performance (a live slider), or Game settings → Advanced | **Medium (150)** in fields; **Short (80)** or **Very short (40)** in Castle Town | Hyrule Field: about 2,600 to 1,445 draws and 21.6 to 26.5 fps at 150 on an Adreno 840 phone **[other]** |
| **Fog at the cut**, **Foliage distance**, **Model detail distance**, **Shadow range** | Same places | With **Draw distance** Short: fog Strong, foliage 35%, model detail 0.5, shadow range Very short (50) | All five together: 30.0 to 19.9 ms of GPU time at one Kokiri spot on an Odin 3, with bare distance and white haze **[8E]** |
| Overlay | Settings → Display | On: throttle dot, GPU time, CPU clock caps, battery temperature | It shows whether a drop is heat |

### 3.3 What to expect

The game's frame step shows 60, 30 or 20 fps and nothing in between. Frames that steadily cost more than about 34–35 ms are shown at 20 fps **[doc]**.

| Scene | Fan-cooled handheld, same chip, stock settings **[8E]** | Bare Fold 7 **[inferred]** |
|---|---|---|
| Indoors, Deku Tree, light Kokiri paths | 30 fps, with 1.4–3.3 ms to spare at one Kokiri spot | 30 while the phone is cool. Expect falls to 20 once the GPU clock is capped, unless the distance settings are on |
| Kokiri village | 20.0 fps | 20 at stock settings |
| Hyrule Field | 20.1 fps | 20 at stock settings |
| Castle Town market | 22 fps | 20 at stock settings |

The closest evidence from a bare Samsung phone is a Galaxy S25 Edge in a sibling runner (DroidPlay Core), standing in Kokiri Forest for 15 minutes from a cold start **[8E]**: 21–29 fps at full render scale with the GPU clock capped from the first minutes, 30 fps for 9 minutes at 75%, and 30.0 fps for all 15 minutes only at 50%. By scaling, the fully trimmed Kokiri frame (19.9 ms at 1050 MHz) holds 30 only while the GPU cap stays above about 650 MHz **[inferred]**.

### 3.4 When outdoor scenes sit at 20

1. Turn on all five distance settings and read **GPU time** in the overlay. It has to stay under about 31 ms.
2. Remove heat (section 2). Watch the throttle dot and the CPU clock caps.
3. If that is not enough, the remaining options are other apps of the same family, each with its own pack and bugs. DroidPlay Core has a **Render scale** (50% is what held 30 on the S25 Edge). Swap2-Native has **Grass and plants: none** with **Fog** off (Hyrule Field about 22 to 28 fps on a POCO F7 Ultra) and **Mesh geometry** off (30 fps at one spot, at the cost of much of the foliage) **[8E]**. Neither shows a held 30 in Hyrule Field with the picture intact.
4. Otherwise accept 20 fps outdoors, which the game runs at full speed, and re-measure when Banana Native's next release ships.

No driver change is coming to help: [report 03](03-ocarina-of-time-in-banana-native.md) has the detail.

### 3.5 Session survival

- **12 GB model:** on a 12 GB handheld the game was killed for low memory after 15.5–20.5 minutes in 6 of 7 runs **[other]**. Until the next release: **RAM saver: Strong**, **Soft textures** on, nothing else open, and consider the Preview channel, which carries lower memory caps for 12 GB phones (effect unmeasured).
- **Both models:** watch the log line `memory maps: N of 65530`. If it passes about half in the first minutes, add `DM_VK_PREWARM=0` under **Extra environment**. The fix is merged upstream but unreleased.
- After any unexpected close, run `adb shell dumpsys activity exit-info <package>` to tell a low-memory kill from a limiter kill from a crash ([report 06](06-memory-and-platform-stability.md)).

## 4. GTA V in GameNative

### 4.1 Which edition

All the evidence is about **Legacy**. The owner's Legacy copy stops at Rockstar's activation screen because Steam has issued no CD key for it (see `kit/gamenative/README.md`). Section 4.6 is the short test for **Enhanced**.

### 4.2 Container and launcher

| Setting | Value | Evidence |
|---|---|---|
| GameNative version | v1.4.1, the newest release. Its limiter is a gate on the display's own refresh grid, and since v1.4.1 the cap also holds with frame generation armed | **[doc]** |
| Container defaults for this phone | Leave them: Bionic, proton-11.0-2-arm64ec-13, **FEXCore Preset** Intermediate, Turnip Gen8 V30, DXVK 2.4.1-gplasync, 1280×720. Check them, because **Auto-apply known config** is on by default | **[doc]** |
| ntsync, FEX Multiblock, TSO | Leave on. Off cost 60%, a third, and a crash after about 90 s on another phone | **[other]** |
| **FPS limiter** | **30**, set before the game loads. It is on at 60 by default | **[doc]**; on another bare phone a 30 cap held 29.5 fps for 15 minutes with the fewest long frames **[other]** |
| **Automatic FPS reduction** | Off at a 30 cap: its next step is 23 fps. It starts off on a Fold 7 | **[doc]** |
| Exec arguments | `-nobattleye` (story mode only) | **[report]** |
| DXVK memory budget | Only if GPU memory keeps growing: container variable `DXVK_CONFIG=dxgi.maxDeviceMemory=2048;dxgi.maxSharedMemory=2048`. The container's own setting does not reach DXVK | **[doc]**; the failure it cures was seen on a Mali phone, not on Adreno |
| **LSFG-VK frame generation**, FEX code caches | Off | reports 04 and 05 |

### 4.3 In the game

| Setting | Value | Why |
|---|---|---|
| **VSync** | Off. Do not rely on **Half** as a 30 fps lock: it gave 30 on one device and may give 60 on a 120 Hz session | **[other]**, **[inferred]** |
| Resolution | 1280×720, matching the container | 1080p cost about 10% on a CPU-bound device and adds heat and memory **[other]** |
| **Extended Distance Scaling** | 0 | The largest cost of all settings once traffic, chases and grass are in view **[other]**, a PC measurement with no figure given |
| **Population Density** | 50% or lower | Costs two to three times more in play than in the benchmark **[other]** |
| **Distance Scaling** | Low | Fewer objects for the main thread |
| Shadows and reflections | **Normal**, with Soft Shadows on Sharp, **Extended Shadows Distance** at 0, and High Resolution Shadows, Long Shadows and Reflection MSAA off | Shadow maps were about a quarter of one captured frame's draw calls **[doc]** |
| MSAA, Post FX, tessellation, ambient occlusion, grass | Off or Normal | Less GPU heat; little or no frame-rate gain while the CPU sets the pace **[inferred]** |
| **Population Variety**, **Texture Quality** | Low and Normal | Memory only; no frame-rate effect **[other]** |
| **DirectX Version** | DirectX 11 | Faster than 10 and 10.1 on PC **[other]** |

Before every session open `Documents\Rockstar Games\GTA V\settings.xml` or the graphics menu and check the resolution and VSync. After a crash the game rewrites the file to its defaults (800×600, VSync Half) **[report]**.

### 4.4 What to expect

A bare Fold 7 should be able to hold the 30 cap in Legacy at these settings. That is a guess from a tablet with the same chip ("just above 40 FPS" at 720p Normal **[8E]**) and from another bare phone that kept about 0.7–0.8 of its benchmark rate in sustained driving **[other]**. It has not been measured.

### 4.5 Experiments, in order

1. **Does the 30 cap hold for 30 minutes?** One fixed city route, judged by the floor test of report 07.
2. **Is the limit heat or Samsung's clamp?** The clock log from section 1.
3. **Cold headroom:** the built-in benchmark (`-benchmark -benchmarkFrameTimes` in `commandline.txt` next to `GTA5.exe`, pass 4 only) with the limiter off. Under about 43 fps cold, lower settings before anything else **[inferred]**: one bare phone kept about 0.7–0.8 of its benchmark rate in sustained driving. Remove the two switches afterwards, and note that the benchmark's own file read about 10% above frames divided by time on one device **[other]**.
4. **Limiter 40 with Automatic FPS reduction on** (steps 40, 30, 20), only once the panel is confirmed at 120 Hz with GameNative in front. A frame that misses by one refresh at a 40 cap is still 33.3 ms; at a 30 cap it is 41.7 ms. The one measured comparison on a bare phone found 40 worse than 30.
5. **Turnip Gen8 V38** against the default V30.
6. **In-game sliders:** Population Density and Distance Scaling at 0, 50 and 100%.

### 4.6 Enhanced: the short test

1. A new container at the defaults, with **VKD3D 3.1** chosen as the DX wrapper version (the default 2.14.1 is older than the game).
2. `-nobattleye` in the exec arguments.
3. In the game: every ray tracing option off, frame generation off, quality at the lowest level. The game's own FSR scaling is worth trying; nobody has shown it working on this stack.
4. For the cold reading, switch GameNative's FPS limiter off.

Stop at a launcher or activation failure that has no setting to fix it, or if the cold uncapped rate in city driving is under about 43 fps **[inferred]**, and go back to the Legacy key. Enhanced drew 8–9 W of CPU power against about 3 W for Legacy at the same 40 fps on a Steam Deck **[other]**, so it will not be the easier edition.

## 5. When the floor breaks

| What is seen | Likely cause | Check | Next step |
|---|---|---|---|
| Ocarina falls to 20 with the throttle dot red or CPU clock caps showing | Heat | Overlay; thermal status | Section 2; the distance settings |
| Ocarina starts at 20 after a menu on a cool phone, other starts are fine | The GPU's top clock was left lowered | Overlay GPU clock | **Keep GPU clock up**, for that symptom only |
| Clocks are capped within the first minute on a cool phone | Samsung's policy clamp | The clock log | Compare with the app added to Gaming Hub and without; nothing is known to lift it |
| Long hitches or a slide to single digits with little free memory | Memory pressure | Free memory; the `memory maps` line | Section 3.5; report 06 |
| The app closes | Low-memory kill, limiter kill or crash | `adb shell dumpsys activity exit-info <package>` | Report 06 |
| GTA V comes back at 800×600, or locked at 30 or 60 | settings.xml was reset, or the limiter is at its default 60 | The graphics menu | Set it again |
| GTA V paces unevenly at a 40 cap | The panel is at 60 Hz for the app | Section 1, read 4 | Use 30 |
| The counter shows 60 while the game feels like 30 | Frame generation is on | The app's own game-fps figure | Turn it off |

## 6. Not worth the time

- **Package-name spoofing, disabling the GOS package, `cmd game mode performance`:** none moved Samsung's clamp where it was measured **[other]**.
- **Waiting for mesh-shader drivers:** the one Turnip build that has them on this chip was still about 20% slower **[8E]**.
- **Turnip for Ocarina, DXVK 3.x for GTA V, turning ntsync or TSO off, pinning threads to the prime cores:** measured slower, riskier, or no gain.
- **The Samsung Performance SDK as a clock floor:** requests time out, and no frame-rate gain has been measured.
- **Bypass charging as a frame-rate lever:** it lets a long session run plugged in; it does not lift the floor.
- **A 24 fps or 40 fps cap in Ocarina:** the game runs them at 20 and 30.

## 7. What would change this plan

- The first bench runs on the phone: they replace every inferred figure here.
- Banana Native's first release under the new key (cheaper cave walls, the 12 GB switches, the memory-map fix).
- A GameNative release after v1.4.1 (the Android 17 driver fix, FEX 2611-gn-13, a newer Rockstar helper).
- A firmware update whose build ID no longer starts with `CP2A`: repeat section 1.
- A measured cooler run on the phone, and a Steam Support answer on the Legacy key.
