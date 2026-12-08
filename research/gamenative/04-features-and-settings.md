# 04. Every GameNative feature, and what it does on a Fold 7

GameNative 1.4.1 and the 1.4.2 prerelease, read in source at `645da3f` (2 Dec 2026). Menu names are as the app shows them. In a game, the **Quick Menu** opens with the Back button or gesture; its tabs, in order, are Performance HUD, Power Control, Gamescope (only in a Gamescope session, the default on Adreno), LSFG-VK (when available), Invite (when available), Screen Effects (only outside a Gamescope session), Controller, Task Manager and Immersive (only in an XR session); the 1.4.2 prerelease adds Upscaler (NeuralScale) after Gamescope **[doc]**. *Corrected 3 Dec 2026 (`QuickMenu.kt` at v1.4.1 `14c5905`, lines 696–706, and at `f674209`, lines 720–729): the list missed Controller, and Gamescope and Screen Effects never show together.* Per-game settings are under the game's menu › **Edit container** **[doc]**. Labels as in the [README](README.md#how-sure-is-this).

## The answer first

| Use it on the Fold 7 | Try it, one change at a time | Leave it off for now |
|---|---|---|
| FPS limiter (30 for heavy games); Performance HUD with **Limiting factor**; Gamescope (default); known configs; Steam Cloud saves and local backups; **Export last run metrics**; HTML5 games | Screen Size for the inner screen; FSR; GNAudio (1.4.2); Power Control through Samsung's SDK; a USB-C drive for big games (1.4.2); the newer components of [03](03-components-for-the-adreno-830.md) | Frame generation while proving a frame-rate floor; Automatic FPS reduction; the anti-cheat mode ([05](05-anti-cheat-mode.md)); "Use FEX code caches (experimental)"; the uploads you do not want ([06](06-privacy-and-uploads.md)) |

The paid features (Optimize, AI help) do the same changes you can make by hand; GameNative's FAQ lists them **[doc]**.

## 1. Screen

**Screen Size** (Edit container › General) **[doc]**: Custom, 640x480, 800x600, 854x480, 960x540, 1024x768, 1280x720, 1280x800, 1280x960, 1280x1024, 1366x768, 1440x900, 1600x900, 1920x1080. A new container gets 1280x960 when GameNative was started on the inner screen and 1280x720 when it was started folded ([02](02-what-gamenative-sets-on-a-fold-7.md), section 3).

What fits the Fold 7's screens **[inferred]** (screen sizes from [report 01](../01-windows-pc-games-on-galaxy-z-fold-7.md)):

| Screen | Its shape | Closest preset | Custom size with the screen's own shape | Pixels against 1280x720 |
|---|---|---|---|---|
| Inner, 2184×1968 | 1.11:1 | 1280x1024 (5:4) or 1280x960 (4:3) | 1092x984 (half of each side) | 1.17× |
| Cover, 2520×1080 | 2.33:1 | 1280x720, with bars | 1260x540 (half) | 0.74× |

A game draws its own menus for the size it is given, and some games accept only sizes from their own list; check the game's options after changing it. More pixels cost GPU time, so on the inner screen 1092x984 costs about as much as 1280x720 plus a sixth **[inferred]**. Folding or unfolding the phone during a game has not been tried with GameNative on a Fold 7 **[lead]**.

**Display Server** (Edit container › Graphics): Gamescope, the default on Adreno since 1.4.0, or X11 **[doc]**. If a game that worked shows a black screen after an update, switch to X11 first (a 16 November guide) **[report]**. In-game settings for it are in Quick Menu › **Gamescope**: Scaling Mode (Auto, Integer, Fit, Stretch, Fill), Scaling Filter (Linear, Nearest, FSR, NIS, Integer, SGSR), Sharpness, Reset to Default, Color Effects and ReShade Effects; each applies while the game runs and is saved for the container **[doc]**. **Upscaling Resolution**, **OpenGL Driver** (Zink or Kopper; Kopper lets the frame limiter and frame generation reach OpenGL games) and **HDR Output (Beta)** are in Edit container › Graphics, shown only while Display Server is Gamescope **[doc]**; HDR has not been tried on a Fold 7 **[lead]**. *Corrected 3 Dec 2026 (`GamescopeQuickMenuTab.kt` and `GraphicsTab.kt` lines 142–190 at v1.4.1): Upscaling Resolution and OpenGL Driver are not in the Quick Menu.*

**Screen Effects** (Quick Menu, only outside a Gamescope session, so on Adreno only with Display Server X11; in a default container FSR is Quick Menu › Gamescope › Scaling Filter › FSR): No scaling, Nearest, Linear, Fill, Stretch, FSR, FSR Fit, DLS, Natural; **FSR 1.0** with quality Ultra Quality, Quality, Balanced or Performance and sharpness 0–5; CAS and DLS sharpening through vkBasalt; brightness, contrast, gamma; Toon, FXAA, Vivid, CRT and NTSC filters **[doc]**. Each effect is one more pass over every frame, so leave them off unless the picture needs one **[inferred]**. GameNative's FAQ pairs a lower Screen Size with FSR as the way to trade resolution for frame rate **[doc]**.

## 2. Frame rate, heat and power

| Feature | Where | Fold 7 note |
|---|---|---|
| **FPS limiter** ("Target FPS" or Unlimited; "Max" is the panel rate) | Quick Menu › Performance HUD | The repository's rule for GTA V: 30 from the first minute ([STATE.md](../STATE.md)). On a 120 Hz panel the even steps are 120, 60, 40, 30, 24, 20 **[inferred]**. Under Gamescope the cap is held on the panel's vsync grid (#2327, #2336) **[doc]**. GameNative's FAQ calls the limiter "the best way to cut heat" **[doc]** |
| **Performance HUD**: frame rate and graph, CPU and GPU use, RAM, battery level, power draw, runtime left, battery, CPU and GPU temperature, clock, **Limiting factor** (CPU, GPU or heat), tuner clock caps | Quick Menu › Performance HUD | Limiting factor reads thermal throttling from the thermal service, or from kernel cooling devices where that reports nothing (#2434) **[doc]**. On Samsung phones the thermal service does report (the Banana Native logs of report 12 carry its status) **[F7]**, so the heat reading should work **[inferred]** |
| **Power Control**: In-Game Power Control, Min/Max CPU, GPU and RAM levels, Automatic FPS reduction, Auto-Tuning, Game Pinning | Quick Menu › Power Control; default in Settings › Performance › **Power Control** | Off by default on a Fold 7. On Samsung phones it works through Samsung's Performance SDK in five levels (0–4) per CPU, GPU and RAM; Auto-Tuning, per-cluster tuning, fan control and Game Pinning are for other devices ([02](02-what-gamenative-sets-on-a-fold-7.md), section 4). Whether the SDK starts on the owner's phone shows in `adb logcat -s SamsungPerformanceDriver` ([kit/gamenative/README.md](../../kit/gamenative/README.md)) |
| **Automatic FPS reduction** | Power Control | Steps the cap to 3/4 and 1/2 of the limit (a 30 cap gives 30 → 23). The repository keeps it off; our F7 patch 0001 replaces the steps with whole divisors of the refresh rate and adds a heat step |
| **Optimize** (goals Balanced, Quality, Performance, Power and heat, Potato, Off) | The game's menu › Optimize | Paid: a membership of about $5 a month, three games free (Android Authority, 19 Nov) **[report]**; Basic covers a set number of games a month, Pro unlimited (in-app text) **[doc]**. It changes one thing per launch and judges it from your next session; the server decides what to try (#2363, #2480) **[doc]**. Its changes are all things this repository's kit can test by hand. Nothing read says it waits for a cool start before judging a session, which this repository requires **[inferred]** |
| **Export last run metrics** | The game's menu | Shares "the same performance data Optimize uses" (FAQ) **[doc]**. Useful to send to a Claude session next to a kit log **[inferred]** |

## 3. Caches that cut stutter

| Feature | Default | Fold 7 note |
|---|---|---|
| **Shared shader cache** ("Preparing shaders" before a launch): pipelines recorded with Fossilize, uploaded after play, downloaded and replayed per game and per DXVK/VKD3D version (#2356, #2416, #2420, #2446) | On (Settings › Performance › **Upload shader caches**); switching it off also stops the downloads | The downloads help a first launch only if someone with the same driver and wrapper versions uploaded first **[inferred]** |
| **FEX code caches** ("Building code cache…"): translated code kept between launches (#2358) | Off (Settings › Emulation › **Use FEX code caches (experimental)**) | Cannot be on unless **Upload FEX code data** is on ([06](06-privacy-and-uploads.md)). On one other phone GameNative's code cache was about 8 fps slower (GameNative 1.3.0; main [README](../../README.md#corrections-log)) **[other]**. Keep off |

## 4. Sound

**Audio Driver** (Edit container › General) **[doc]**: ALSA, PulseAudio (the default) and, from 1.4.2, **GNAudio**: an in-process ALSA plugin with "pulseaudio equivalent features and lower cpu usage", its own **Low latency** switch (off by default), bionic containers only, no microphone (#2476). Less CPU for sound means a little less heat; how much is not measured anywhere **[inferred]**. Worth one A/B run on a CPU-bound game once 1.4.2 is in use.

## 5. Stores, accounts and saves

| Store | State in 1.4.2 | Note |
|---|---|---|
| Steam | Library, downloads, DLC, Workshop, branches, playtime, invites, Steam Cloud | **Steam Type** Headless (default), Normal, Light or Ultralight; **Launch Steam Client** is needed for EA, Rockstar, Ubisoft and other launchers, multiplayer, some DRM and anti-cheat (the app's own description) **[doc]** |
| Epic | Library, downloads, DLC (#2457), cloud saves, offline | Rockstar titles owned on Epic start through GameNative's helper (#2509, #2519) **[doc]** |
| GOG | Library, downloads, per-DLC installs, cloud saves | — |
| Amazon | Library, downloads | — |
| EA, Ubisoft | Stores of their own since #2509 (26 Nov); Ubisoft Connect also for Steam copies, with cloud saves (#2428, #2438, #2442) | Settings › **Game launcher accounts** |
| Rockstar | Launcher stand-in for Steam and Epic copies; "launch without internet" (1.4.1) | The owner's GTA V Legacy is blocked by activation, not by GameNative ([STATE.md](../STATE.md)) |
| Xbox | Not in any build; a branch exists ([07](07-bleeding-edge-and-upstream.md)) | — |

Saves: **local cloud-save backups with restore** (#2355, in 1.4.1) **[doc]**. Saves kept only inside a container are lost when the container is deleted; check before deleting one (a 16 November guide) **[report]**.

Mods: Nexus Mods download and import, now up to 150 GiB per import (#2477) **[doc]**.

## 6. Storage

The owner's phone has 16 GB of memory, which Samsung's US line-up pairs with 1 TB of storage, and Samsung says the Fold 7 does not support microSD cards **[vendor]**. So GameNative's internal storage is the normal place for games, and a USB-C drive is the only way to add more.

- **USB-C drive** (Settings › Interface › Downloads & Storage › **Write to external storage**; *corrected 3 Dec 2026:* Downloads & Storage sits under Interface, read in `SettingsGroupInterface.kt` at `c1dc119` and at the prerelease's `f674209`): works on Samsung phones only from 1.4.2. Samsung mounts a USB drive only at `/mnt/media_rw/<id>`; 1.4.1 greys the option out there, and before 2 December every Steam download to such a drive stopped at 0% (#2527, #2542) **[doc]**. The drive is mounted without permission to run programs from it; GameNative's own fix notes this and keeps writing **[doc]**. Whether a game runs well from a USB drive on a Fold 7 is untested **[lead]**.
- **Faster loading from external storage**: "can significantly speed up game boot … but may cause issues in some games" (the app's text) **[doc]**; leave off unless start-up from a drive is slow.
- **Container and Storage Manager** moves games and shows what uses space **[doc]**.

## 7. Controls and other screens

- Physical controllers over Bluetooth or USB, several at once; per-game **Steam Input**; gyro aiming; an on-screen control editor and a control-profile library; shooter mode; touch gestures; **Hide on-screen controls with controller** **[doc]**.
- **External Display Input** (Do not use external display, Use as touchpad surface, Use as full keyboard, Hybrid) and **Show Game on External Display**, which swaps the screens so the game goes to the monitor and the phone becomes the touch surface **[doc]**. GameNative also handles Samsung's DeX touchpad app **[doc]**. With the Fold 7 driving a monitor over USB-C this would put the game on the monitor and the phone in the hand; not tried **[lead]**.

## 8. Games that do not need Wine: the HTML5 runtime

Since 1.4.1, GameNative runs Chromium-based games (RPG Maker MV and MZ, Electron and Construct games) in Android's own WebView instead of Wine (#1570) **[doc]**. No x86 translation and no DirectX layer are involved, so on a Fold 7 these games cost far less CPU than the same games under Wine **[inferred]**. 1.4.2 adds playtime and fixes for wide RPG Maker MV games and CrossCode's DLC (#2543–#2545).

## 9. What other Fold 7 owners got

GameNative's public statistics for the Galaxy Z Fold7 (all model numbers merged, SM-F966U1 included), 180 days to 1 December 2026 **[F7-other]**, crowd telemetry, settings and conditions unknown:

| | |
|---|---|
| Games with enough data | 1,250: 1,051 Great or Works (84%), 148 Unreliable, 51 Broken |
| Sessions | 48,738, of which 81% "playable" (more than 60 s at 15 fps or better; "this does not mean smooth") |

Some of the most-played games, with median frame rates: Skyrim Special Edition, Great, 46 fps; Fallout 4, Great, 61; Cyberpunk 2077, Great, 74% playable, 32; Monster Hunter Rise, Great, 37; Palworld, Great, 30; Resident Evil 2, Great, 49; Half-Life 2, Great, 45; Portal 2, Great, 113. Popular games rated Unreliable on the Fold 7: GTA IV (53% playable), GTA V Legacy (67%, 32 fps), Grim Dawn, Monster Hunter: World (26 fps), The Sims 4 (23%), The Witcher 3 Remastered (41%), Terraria, Hogwarts Legacy **[F7-other]**. The page warns that the most-played games are mostly lighter or older ones.

Across every device on Adreno with Turnip, GameNative's nightly worklist of 1 December rates 2,034 games: 1,027 work, 428 mixed, 272 fail on the first launch and then work, 178 probably do not work, 112 do not work, and 17 wait for ratings after a fix **[doc]**. It covers games with 20 or more ratings, and its "rendered" figures come from Adreno phones on Turnip only (the worklist's README).

## 10. Getting help

- **Auto-apply known config** (Settings › Emulation, on) and the community configs browser (Highest rated, Newest, Same device) **[doc]**.
- **Get AI help** (the game's menu): the first analysis is free, more needs a plan; **Share instead** sends the same logs to an AI of your choice, which can be a Claude session on this repository (GameNative FAQ) **[doc]**.
- Support is on Discord; GitHub issues are closed automatically (GameNative README) **[doc]**.

## Added 3 Dec 2026 (chain link 17)

Three reads of GameNative's code, the detail behind chain [D17.42 to D17.44](../../chain/17-gamenative-settings.md): where DXVK's log goes, what the Gamescope settings change, and why TU_DEBUG cannot be given nocb in the app. Code lines are v1.4.1's (`14c5905`) unless the moved 1.4.2 tag `f674209` is named; menu names are 1.4.1's.

- **DXVK's log.** For DX Wrapper DXVK GameNative sets `DXVK_LOG_LEVEL=none`, or `info` for a debug run or diagnostics, then merges the container's Environment over it, so a value typed there wins (`DXVKHelper.java` lines 11, 21 and 40–42; `XServerScreen.kt` lines 2590, 2605, 4578–4616 and 4713; at `f674209` lines 2636, 2651, 4624–4662 and 4759). It sets `DXVK_FRAME_RATE` only from a `framerate` key that defaults to 0 and that no screen sets, though Environment › + offers the name (`EnvVarInfo.kt` lines 236–238). Under Wine, DXVK 2.4.1 writes to Wine's output, and to a file only if `DXVK_LOG_PATH` names a folder (https://github.com/doitsujin/dxvk/blob/v2.4.1/src/util/log/log.cpp lines 57–68 and 97–115). GameNative keeps that output, in `Android/data/app.gamenative/files/wine_logs/wine_debug.log`, only in a debug run or with Settings › Debug › **Enable Wine Debug Logs** or **Enable Box86/64 Logs** (`XServerScreen.kt` lines 6820–6821, at `f674209` 6903–6904; `ProcessHelper.java` lines 322–324; `strings.xml` lines 1439–1442). F7 Wine 7014 names the folder, `D:\F7` (`kit/wine/patches/0011`, lines 325–332); 7013 does not **[doc]**.
- **Gamescope's settings.** With Display Server **Gamescope**, Edit container › Graphics adds **Upscaling Resolution** (default **Disabled**, which is the Screen Size; **Device's Resolution**; or a size), **OpenGL Driver** and **HDR Output (Beta)**; 1.4.2 puts them under **Display**. Gamescope gets `-W`/`-H` from Upscaling Resolution and `-w`/`-h` from Screen Size (`GraphicsTab.kt` lines 142–192; `GamescopeState.kt` lines 38–44 and 63–86; `BionicProgramLauncherComponent.java` lines 818–824). The Quick Menu then has a **Gamescope** tab and no **Screen Effects** tab: Scaling Mode; Scaling Filter (Linear, Nearest, Integer, FSR, NIS and, on some phones, SGSR); Sharpness; Reset to Default; Color Effects; ReShade Effects (`QuickMenu.kt` lines 609 and 696–708; `GamescopeQuickMenuTab.kt` lines 82–88 and 184–277; `strings.xml` lines 1020–1042). `f674209` adds **In-Game Upscaler** (NeuralScale) (`GraphicsTab.kt` lines 62, 247–310 and 513; `NeuralscaleQuickMenuTab.kt` line 177) **[doc]**.
- **nocb cannot be picked.** In Edit container › **Environment** the TU_DEBUG line is a pick-list of 26 names without nocb (`EnvVarInfo.kt` lines 197–205); ticking a name rewrites the line from the listed names only (`SettingsEnvVars.kt` lines 45–64); and **+** offers the same list once Name reads TU_DEBUG (`EnvironmentTab.kt` lines 155–170). All three files are the same at v1.4.1, `645da3f` and `f674209` **[doc]**. Two routes are untested:
  - in **+**, type the Value before the Name: the dialog keeps the typed value unless a name is then ticked (`EnvironmentTab.kt` lines 101, 157–170 and 246) **[inferred]**;
  - the game's menu › **Export config**, edit TU_DEBUG in the file, then **Import config**, which applies the file's variables as text when the GPU matches exactly, on a Samsung phone stripping only DXVK_FRAME_RATE and VKD3D_FRAME_RATE (`ContainerConfigTransfer.kt` lines 78–121; `BestConfigService.kt` lines 1060–1074) **[doc]**.

Read on 3 December 2026 in GameNative's code at the lines given (https://github.com/utkarshdalal/GameNative), DXVK 2.4.1's source and the kit's patch 0011.
