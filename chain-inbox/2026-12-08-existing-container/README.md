# Applying GTA V's settings to an existing container (8 Dec 2026)

Staged, not in the chain.

| ID | Data | Label | Source | Belongs to |
|---|---|---|---|---|
| GX1 | GameNative returns an existing container untouched (`ContainerUtils.getOrCreateContainer`), so patch 0009's GTA V defaults reached new containers only. | [doc] | GameNative `c1dc119`, `ContainerUtils.kt` | Link 16 (D16.34) |

| ID | What follows | From | Belongs to |
|---|---|---|---|
| GX2 | Patch 0010 applies the list once to an existing GTA V container (extra `f7GtaDefaultsV1`) and logs the old values, so the ~105 GB download stays. For Enhanced it also drops `VKD3D_SHADER_MODEL`, sets X11 and `-nobattleye`. Built in CI, not run on the phone. | GX1, D8.27, OD4 | Links 16, 17 (S15.15) |

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|
| GX3 | Does Enhanced start in the F7 app with the migrated container (X11, no shader-model line)? | Open the game once; send `Download/F7/launch-trace.txt` | The owner's run | Whether the F7 app can play, or only the official app |

## Signing (8 Dec 2026)

| ID | Data | Label | Source | Belongs to |
|---|---|---|---|---|
| GX4 | Build 19's APK signer certificate is "Android Debug", dated at the build (SHA-256 `1b2b0b62…`), not the repository keystore's (`cae54be4…`), although the log said it used that keystore. So builds 17–19 each have their own key and none installs over another. Fix: Gradle init script pins the debug signing config; a workflow step compares the APK's signer to the keystore. | [F7] | APK signing block read 8 Dec 2026; run 48174621033 log | Link 16 (D16.38) |

## Gaps before Enhanced's first start in the F7 app (8 Dec 2026)

| ID | Data | Label | Source | Belongs to |
|---|---|---|---|---|
| GX5 | With Launch Steam Client on, Steam Type Normal and Bionic Steam off, GameNative starts a Steam game as `steam.exe -silent … -applaunch ID`: Valve's client starts the game. That is the route of open item 7, refused on 2–3 Dec in the official app; patch 0005 is meant to clear it and has not run. With Bionic Steam on, the game's own executable starts directly. | [doc] | GameNative `c1dc119`, `XServerScreen.kt` `getWineStartCommand` | Link 16, link 8 (O9.4) |
| GX6 | The modern build has no all-files permission, so *Write to external storage* resolves to `Android/data/<package>/files`; *Move to external* moves a game there file by file, and an installed game is found again by its download-complete marker in any install root. | [doc] | GameNative `c1dc119`: `StorageUtils.kt` (`preferredInstallRoot`, `moveDirectory`), `SteamService.kt` (`getAppDirPath`, `isAppInstalled`), the manifests | Link 16 |

| ID | What follows | From | Belongs to |
|---|---|---|---|
| GX7 | Enhanced's first start is not assured in the F7 app: its DirectX 12 probe failed there (OD4, untraced), its Steam route is unproven (GX5), and X11 is a guess. The official app has the passed probe and a working launcher. A download can be carried across with GX6 and adb (kit/gamenative/KEEP-THE-DOWNLOAD.md), untested. | GX5, GX6, OD4, D8.27 | Links 9, 16 (C16.4) |

## Licence of GameNative's closed parts (8 Dec 2026)

| ID | Data | Label | Source | Belongs to |
|---|---|---|---|---|
| GX8 | GameNative's notices: `steamhost`, `rgschost` (the Rockstar stand-in) and the other launcher helpers are downloaded at run time, are proprietary with all rights reserved, and each refuses to run outside `app.gamenative`; `libsteambootstrap.so` (Bionic Steam), `libkgslshim.so` and `libredirect.so` are proprietary files inside the repository and the APK. The rest is GPL-3.0, and the notices describe building without the closed files. | [doc] | GameNative `c1dc119`, `THIRD_PARTY_NOTICES` | Link 16 (D16.31), link 4 |
| GX9 | The F7 APKs on the public ref `refs/builds/gamenative-f7` carry `libsteambootstrap.so`, `libkgslshim.so` and `redirect.tzst` unchanged; the notices grant no right to pass them on. | [inferred] | GX8; the workflow builds the repository as it is | Link 16; an owner decision |

| ID | What follows | From | Belongs to |
|---|---|---|---|
| GX10 | The legal option closest to GameNative's solution is the official app itself: move the download into it (GX6), carry the settings with Export config and Import config (in v1.4.1), keep Gamescope and Headless there. An F7 build under the official package name is not offered. | GX8, GX6, D8.27 | Links 9, 16 (C16.4) |

## Open equivalents of GameNative's closed parts (8 Dec 2026)

| ID | Data | Label | Source | Belongs to |
|---|---|---|---|---|
| GX11 | The Wrapper driver names `/data/data/app.gamenative/files/imagefs/usr/cache` for its BCn texture caches (`WRAPPER_CACHE_PATH` overrides two of three uses; `wrapper_bcn_gpu.c` has no override) and a `wrapper_diag_*.txt` file in the same tree for diagnostics (only with `WRAPPER_DIAG`); every open is checked, so a missing folder costs the cache, not a crash. | [doc] | GameNative/mesa `9f7cb62` (20 Nov 2026), `src/vulkan/wrapper/` | Link 12, link 16 (OL3) |
| GX12 | Of the APK's own native libraries, only `libevshim.so` (handled by `EVSHIM_BASE_PATH`), `libkgslshim.so` (XR builds only) and `libredirect-bionic-wx.so` (its `ffp_stats` file) name the official package; `libredirect-bionic-wx-minimal.so` and `libgamenative_drm.so` do not. | [doc] | `strings` of `app/src/main/jniLibs/arm64-v8a/*.so` and `app/src/modern/assets/*.so` at `c1dc119`, 8 Dec 2026 | Link 16 |

| ID | What follows | From | Belongs to |
|---|---|---|---|
| GX13 | The official-folder paths seen so far explain lost caches, not the DXGI crash or the Gamescope failure in the F7 app (OD4). Patch 0011's shim covers every guest path under the official folder, logged, so the next F7 run either removes that cause or rules it out. The stand-ins are not recreated: their protocols are the publishers' anti-piracy channels; the genuine launcher and Valve's client take their place. | GX11, GX12, OD4, GX8 | Links 16, 9 |

## Start fixes for GTA V in the F7 app (9 Dec 2026)

| ID | Data | Label | Source | Belongs to |
|---|---|---|---|---|
| GX14 | GameNative sets no `WINEDLLOVERRIDES` of its own for DXVK or VKD3D-Proton: it writes `native,builtin` for the Direct3D libraries under `Software\Wine\DllOverrides` and `builtin` for six of them under `AppDefaults\SocialClubHelper.exe`. So a per-program key can give `Launcher.exe` Wine's Direct3D while the game keeps the wrappers. | [doc] | GameNative `c1dc119`, `WineUtils.java:168-183` | Link 13, link 17 (O9.10) |
| GX15 | With Steam Type Normal, Exec Arguments are written as the game's `LaunchOptions` in Valve's `localconfig.vdf` and also appended after `-applaunch ID`; `STEAMHOST_LAUNCH_PARAMS` is read only by GameNative's closed host. | [doc] | GameNative `c1dc119`, `SteamUtils.kt` `updateOrModifyLocalConfig`, `XServerScreen.kt` `getWineStartCommand` | Link 17, link 8 |
| GX16 | GameNative's public results page counts 426 GTA V Enhanced sessions on the AYN Odin3 (Adreno 830), 59 % playable (over 60 s at 15 fps or more), median 57 fps, in the official app. | [8E] [report] | research/pool/DIGEST.md, the Enhanced results page as read 7 Dec 2026 | Link 8 (C8.4), link 7 |

| ID | What follows | From | Belongs to |
|---|---|---|---|
| GX17 | Patch 0012 removes two known first-start traps in the F7 app (the launcher's Direct3D against the game's; the launcher's start switches) and logs a pre-start check. It does not touch the two untraced failures (OD4) or the Valve-client redistributables refusal (D8.30, B8.1 unrun). GX16 says Enhanced does run on this GPU in the official app, which stays the best-evidenced route. | GX14, GX15, GX16, OD4 | Links 8, 9, 16 |

## GameNative's results for the Fold7 (9 Dec 2026)

| ID | Data | Label | Source | Belongs to |
|---|---|---|---|---|
| GX18 | GameNative's public results rate GTA V Enhanced **Works** on the Samsung Galaxy Z Fold7: 77 of 126 sessions (61 %) playable (over 60 s at 15 fps or more), median 58 fps, 180 days to 8 Dec 2026; across Adreno 830 devices 865 of 1,524 (57 %). These are other owners' phones in the official app. | [F7] (other owners, GameNative's own telemetry) [report] | gamenative.app/will-it-run, the Enhanced page and its Galaxy Z Fold7 page, read 9 Dec 2026 | Link 8 (C8.4, D8.48), link 7 |
| GX19 | A new container in the official app takes the server's known config for the game and GPU (`BestConfigService`, applied in `ContainerUtils.createNewContainer`); the request carries the app's signing certificate, a key attestation and a Play Integrity token. The game's menu has Use known config. | [doc] | GameNative `c1dc119`, `BestConfigService.kt`, `ContainerUtils.kt` | Link 17 |

| ID | What follows | From | Belongs to |
|---|---|---|---|
| GX20 | Enhanced reaches play on other Fold 7s in the official app, most likely on the known config and GameNative's stand-in, so the best first try is the official app with Use known config; our hand settings differ from it in display server (X11 vs most likely Gamescope), Wine (7014) and Steam route, each a risk. Patch 0013 keeps a known config in the F7 app when the server gives one. | GX18, GX19, D8.27 | Links 8, 9, 17 |

## The first F7 run of GTA V Enhanced (9 Dec 2026, 03:30 UTC)

| ID | Data | Label | Source | Belongs to |
|---|---|---|---|---|
| GX21 | GameNative F7 (patches to 0014 or 0015), GTA V Enhanced, Wine proton-11.0-2-arm64ec-13, X11, Turnip Gen8 V30 through the Wrapper, VKD3D at 12_0, Valve's client (Normal); thermal status 2 at the press, 1 at launch. 283 s passed before the Wine files phase. Valve's client started its error reporter and web helper; then a thread logged `err:seh:NtRaiseException Exception frame is not in stack limits => unable to dispatch exception`, and two other threads waited on its critical section (60 s retries) for about 4 minutes. `PlayGTAV.exe` never loaded. The session was ended from the quick menu (status 137). Exec Arguments read `- nobattleye`. | [F7] | The owner's `Download/F7/launch-trace.txt` and the last 200 lines of `guest-output.txt`, 9 Dec 2026 | Link 8 (O9.4), link 16, link 13 |

| ID | What follows | From | Belongs to |
|---|---|---|---|
| GX22 | Valve's 32-bit client, run by Box64 0.3.7 with the container's Performance preset, crashed in a way Wine could not dispatch and deadlocked before starting the game: the Valve-client route fails a second way (after D8.30's refused download). Next try: set-up C (Bionic Steam), which starts the game without it. Patch 0016 mends the arguments and the shim prefixes the workflow had rewritten. | GX21, D8.30 | Links 8, 16 |

## The second F7 run of GTA V Enhanced (9 Dec 2026, 03:45 UTC)

| ID | Data | Label | Source | Belongs to |
|---|---|---|---|---|
| GX23 | Set-up C: Wine proton-11.0-2-arm64ec-7014, Gamescope, Wrapper with Turnip Gen8 V30, VKD3D 12_0, Bionic Steam, Exec Arguments `-nobattleye`, thermal status 1. The Gamescope display daemon started (rc 0, 2520x1080), Gamescope selected DSI-1 at 1280x720, Wine 7014 ran `PlayGTAV.exe`, which loaded the Rockstar launcher's `steam_api64.dll` and started `RockstarService.exe`. Then `err:steamclient:steamclient_init unable to load native steamclient library` and an assertion at `lsteamclient/steamclient_main.c:390`, and `PlayGTAV.exe` showed "Unable to launch game, please try reinstalling the game". The session was ended from the quick menu at 107 s. The environment named `WINESTEAMCLIENTPATH64` under the F7 app's own prefix. | [F7] | The owner's `Download/F7/launch-trace.txt` and the last 200 lines of `guest-output.txt`, 9 Dec 2026 | Link 8 (O9.4), link 16 (C16.4), OD4 |

| ID | What follows | From | Belongs to |
|---|---|---|---|
| GX24 | The F7 app can run Gamescope and Wine 7014 to the game's own bootstrap, so OD4's failures were not permanent (the paths of patch 0007 are the likely fix, [inferred]). The open fault is now the Bionic Steam bridge: Wine's `lsteamclient` could not load the Linux-side client. Unknown which of these: the Android `libsteamclient.so` not extracted, the closed `libsteambootstrap.so` failing outside the official package, or the path shim in the way. Patch 0017 logs the first two and set-up G tests the third. | GX23, OD4, D16.31 | Links 8, 16 |

## Enhanced in gameplay (9 Dec 2026, after the 04:27 UTC launch)

| ID | Data | Label | Source | Belongs to |
|---|---|---|---|---|
| GX25 | **GTA V Enhanced reached gameplay in the F7 app** (set-up C: Wine proton-11.0-2-arm64ec-7014, Gamescope, Wrapper with Turnip Gen8 V30, VKD3D 12_0, Bionic Steam logged on; second Play, with the Rockstar launcher's files in place). In a mission interior the overlay read FPS 24.5 and 20.7; CPU 46 % and 42 %; GPU 56 % and 56 %; RAM 12.6 and 12.7 GB; battery 8 % and 7 %; power 7.1 and 6.6 W; CPU temperature 68 and 65 °C; GPU temperature 62 and 60 °C; **"Limited by: thermal"** in both. The run started at thermal status 2. | [F7] | The owner's two screenshots of the performance overlay and `launch-trace.txt`, 9 Dec 2026 | Link 8 (C8.4, D8.48), link 7 (C7.3), link 5 |

| ID | What follows | From | Belongs to |
|---|---|---|---|
| GX26 | The readings are not a cool-start measurement: the run began at status 2, the overlay named thermal as the limit, and the battery was at 7–8 %, where Android's power saving usually also limits the CPU [inferred]. Neither the CPU (42–46 %) nor the GPU (56 %) was saturated, which fits a clock held down by heat or power rather than by load. RAM at 12.7 GB of about 15 leaves little room. So 20–25 fps here says nothing yet about the phone's best case; the plan is a cool, charged, unplugged start (or the cooler powered from the wall as a labelled separate condition), the limiter off for 5 minutes, then the cap A/B. | GX25, D5.8, L7.2 | Links 5, 7 |

## The G run (9 Dec 2026, 05:00 UTC)

| ID | Data | Label | Source | Belongs to |
|---|---|---|---|---|
| GX27 | Set-up G: Wine 7014, Gamescope, Bionic Steam logged on (`rc=0`), thermal status 0, the path shim off (`LD_PRELOAD` without it). Gamescope's DRM daemon, Vulkan device (Adreno 830, Turnip Mesa 26.2.0-devel `d185f62a24`) and display mode 1280x720@120 Hz came up; then Xwayland: `XKB: Failed to compile keymap`, `Keyboard initialization failed ... missing or incorrect setup of xkeyboard-config`, `Failed to activate virtual core keyboard`, not ready within 15000 ms, `Failed to initialize wlserver`. Process exited with status 1 at 19.3 s; Wine and the game never started. | [F7] | The owner's `Download/F7/launch-trace.txt` and `guest-output.txt`, 9 Dec 2026 | Link 16 (D16.31, C16.4), OD4, GX24 |

| ID | What follows | From | Belongs to |
|---|---|---|---|
| GX28 | With the shim off Gamescope's Xwayland cannot compile its keymap; with it on (runs of 04:27 and earlier set-up C) Gamescope and Wine run. One controlled pair, so [inferred], but only the shim differs. The likeliest reading: a tool in the Gamescope payload (xkbcomp or Xwayland) has the official package's folder compiled in, and the shim redirects it to the F7 app's. This would also explain OD4's Gamescope black screen. It answers GX24's third cause: the Steam bridge did not need the shim, Gamescope does. | GX27, GX23, OD4 | Links 16, 9 |

### PlayStation labels on the on-screen controller (9 Dec 2026)

| ID | Data | Label | Source | Belongs to |
|---|---|---|---|---|
| GX29 | GameNative `c1dc119` has no virtual PlayStation pad: no Sony vendor ID, DualSense or DualShock anywhere in its code. Games see the controller through XInput (an Xbox pad) or DirectInput (Standard or XInput Mapper layout); its Steam Input templates are Xbox ones. The on-screen controller's face buttons have no label of their own in the stock profiles (Physical Controller Default, Virtual Gamepad, Hybrid Gamepad), so it prints the binding's name: A, B, X, Y. | [doc] | GameNative `c1dc119`: `ControllerTab.kt`, `ControlElement.getDisplayText`, `assets/inputcontrols/profiles` | Link 17 |

| ID | What follows | From | Belongs to |
|---|---|---|---|
| GX30 | The owner asked for PlayStation controls in every game (option 3 of three). What GameNative can change without breaking input is only the picture on the on-screen controller, so patch 0019 draws Cross, Circle, Square, Triangle at A, B, X, Y in every F7 container, new and existing (Edit container › Controller › PlayStation button labels (F7), on by default). The buttons send what they sent before; the in-game prompts stay the game's choice, and XInput is left on, as many games read only XInput. Unbuilt and unrun when staged. | GX29 | Links 16, 17 |

| ID | What follows | From | Belongs to |
|---|---|---|---|
| GX31 | Open, 9 Dec 2026: the owner's PS5 pad (Bluetooth) is not read by GTA V Enhanced in the F7 app (set-up C), though the on-screen buttons and pad presses register in the app. The chain's own forecast (O16.6, D16.31) was that controller input is the first thing to fail in a side-by-side build, since its files sit under the official package's folder. Patch 0011 gave libevshim the F7 folder (`EVSHIM_BASE_PATH`) and, read in code at `c1dc119`, the app side (`WinHandler`) and the Wine side agree on the folder, so no remaining official-package path is found in the controller route; no run has ever tested it. Expected: the pad works in the official app on the same game (paths right there), and in the F7 app the quick-menu slot panel (Show Controller Debug Menu) shows the pad in P1; the break is then inside Wine or Gamescope and `evshim:` lines in `guest-output.txt` say where. Controller settings read from the owner's screenshot: Use SDL API on, Steam Input off, XInput on, DirectInput on, mapper Standard. | O16.6, D16.31, GX29 | Links 16, 17 |

| ID | Data | Label | Source | Belongs to |
|---|---|---|---|---|
| GX32 | Set-up C, in game (9 Dec 2026), quick menu › Controller slots with Show Controller Debug Menu on: P1 `Connected DualSense Wireless Controller`, `deviceId=15 \| Gamepad + Joystick + Keyboard`, `Physical controller -> XInput + DirectInput (shared memory)`; P2–P4 disabled. The mouse moves the game's cursor; the pad's sticks and buttons do nothing, and GTA V Enhanced shows keyboard and mouse prompts, as when no gamepad is present. | [F7] | The owner's screenshot and report, 9 Dec 2026 | Links 16, 17; GX31 |

| ID | What follows | From | Belongs to |
|---|---|---|---|
| GX33 | Android and the app have the pad (the panel reads only the app's side), so the break is between the shared-memory file and the game: libevshim inside Wine making the virtual pad, or Wine's HID driver handing it on. In Gamescope mode the launcher puts Gamescope's `lib` folder first in `LD_LIBRARY_PATH` for Wine too, so libevshim's `dlopen("libSDL2-2.0.so.0")` (and Wine's own) may load a different SDL than on X11 [inferred, unchecked: the payload's file list is unread]. Next: the `evshim:` lines of this run's `guest-output.txt` (SDL bound, P1 virtual joystick connected, or a dlopen or attach failure), then set-up D (C on X11, only the display server differs) as the A/B. Expected: if D reads the pad and C does not, the cause is Gamescope's environment. | GX32, GX31 | Links 16, 17 |

| ID | Data | Label | Source | Belongs to |
|---|---|---|---|---|
| GX34 | Set-up D (C on X11), same result as C (9 Dec 2026): the pad reaches the app's P1 slot, not the game. The run's `guest-output.txt` (90,208 lines): in the Wine process libevshim starts and maps its four slot files, binds SDL 2.32.6 and starts its four updater threads, in every Wine process; no line `virtual joystick ... connected`, no SDL, dlopen or attach error. The guest loads `winebus.sys`, XInput 1.4 and 9.1.0 and dinput8, all builtin. | [F7] | The owner's `guest-output.txt`, 9 Dec 2026 | Links 16, 17; GX32 |

| ID | What follows | From | Belongs to |
|---|---|---|---|
| GX35 | Cause found in code and log, not by a pad test: libevshim also runs in the Android app process, where it maps the same files and its `notifyStateChanged` wakes the guest's updaters through a futex; the updaters sleep until woken. Only the Wine process was given `EVSHIM_BASE_PATH` (patch 0011); the app process fell back to the official package's folder, which the F7 app cannot open, so its slots stayed null and it never woke the guest, which therefore never made a virtual joystick. It also answers GX33: not Gamescope's SDL (the same on X11, and SDL bound). Patch 0020 sets the variable in the app process at start-up (F7 builds only). Built next; unrun. | GX34, GX33, GX31, D16.31 | Links 16, 17 |

| ID | Data | Label | Source | Belongs to |
|---|---|---|---|---|
| GX36 | First Play on the build with patches 0019 and 0020 (9 Dec 2026, 13:35 UTC; set-up C, thermal status 0, Bionic Steam logged on `rc=0`, shim on, `EVSHIM_BASE_PATH` set): Gamescope and Wine 7014 started, `RockstarService.exe` verified `Launcher.exe`'s signature (result 0, 104 ms), the launcher drew its window for about 2 s, unloaded `XINPUT9_1_0.DLL` and quit, `RockstarService.exe stop` ran, and at 14 s `PlayGTAV.exe` showed "Unable to launch game, please try reinstalling the game". The owner ended the session from the quick menu at 47.7 s (status 137 is that kill). The shared file holds only the last 200 lines of `guest-output.txt`: no `steamclient` error and no `evshim:` line is in them, so whether the virtual pad was made is unread. | [F7] | The owner's `launch-trace.txt` with the last 200 lines of `guest-output.txt`, 9 Dec 2026 | Links 8, 16; GX23, GX35 |

| ID | What follows | From | Belongs to |
|---|---|---|---|
| GX37 | The same message ended GX23's run, and the next Play reached gameplay (GX25), so one failed Play is not yet a regression. Here the launcher itself quit two seconds after its window appeared; the cause is not in the 200 lines. Patch 0020 changes one variable in the app process and no launcher path, so it is an unlikely cause, but with it the launcher may for the first time see a gamepad [inferred, unchecked]. Next: Play again once; if it repeats, the whole `guest-output.txt` (the `evshim:` and `err:` lines) and one Play with the pad switched off separate the two. | GX36, GX23, GX25 | Links 8, 16 |

| ID | Data | Label | Source | Belongs to |
|---|---|---|---|---|
| GX38 | The whole `guest-output.txt` of GX36's run (1,215 lines). (a) In each of five Wine processes libevshim now logs `P0 virtual joystick id=0 inst=0 connected` after `SDL 2.32.6 bound`: the line the runs before patch 0020 never had (GX34). (b) `Launcher.exe` loaded `lsteamclient.dll` and `steamclient64.dll`, the shim redirected the native `libsteamclient.so`, then `steamclient64.dll` was unloaded, loaded and unloaded again; no `gameoverlayrenderer64.dll`, no `Steam_BGetCallback` lines, no lookup of Rockstar's hosts, no `socialclub.dll`. In the run that reached the menu (GX34's, 05:48 UTC) the same thread kept `steamclient64.dll`, loaded the overlay DLL, received Steam callbacks, looked up `rgl-prod.ros.rockstargames.com` and loaded `socialclub.dll`. The trace of the failed run reads `SteamBootstrap.start rc=0 (logged on)` 11 ms after the bootstrap began. | [F7] | The owner's `guest-output.txt`, 9 Dec 2026, against the 05:48 UTC one | Links 8, 16, 17; GX36 |

| ID | What follows | From | Belongs to |
|---|---|---|---|
| GX39 | Patch 0020 does its job on the Wine side: the guest makes the virtual pad (whether GTA V reads it is still unseen, as this run never reached the game). The launcher quit because its Steam start-up failed twice in this run: the Windows-side client loaded but did not stay connected to the app's Bionic Steam client, so the launcher never went online and `PlayGTAV.exe` gave its general message. Nothing ties this to 0020, which touches neither Steam nor the launcher; the likeliest reading is a Steam session not ready on the first Play after the new build was installed over the old [inferred, one run]. It differs from GX23, where the native client could not be loaded at all. Next: Play again; if it repeats, compare `bionic steam:` lines of the two traces. | GX38, GX36, GX35, GX23 | Links 8, 16, 17 |

| ID | Data | Label | Source | Belongs to |
|---|---|---|---|---|
| GX40 | The Play before GX36's, 34 s earlier on the same build (13:34 UTC, Gamescope, Bionic Steam `rc=0 (logged on)`, shim on, thermal 0): Gamescope exited by itself with status 0 at 22.2 s, with no error in the trace; the owner then picked set-up C again and GX36's Play followed. The `bionic steam:` lines of the two traces are the same but for their times. So the build with patches 0019 and 0020 has failed two Plays out of two on Gamescope; the last Play that reached the menu was on the build before, on set-up D (X11), with no virtual pad. | [F7] | The owner's `launch-trace.prev.txt` and `launch-trace.txt`, 9 Dec 2026 | Links 8, 16; GX36, GX38 |

| ID | What follows | From | Belongs to |
|---|---|---|---|
| GX41 | Two failures in a row weaken GX39's "not ready on the first Play" reading. Three things changed since the last good start and are not yet separated: the virtual pad now exists (patch 0020), the display went from X11 back to Gamescope, and the app was updated. The trace cannot tell them apart, as it reads the same in both failures. The A/B that can: one Play with the pad switched off (no virtual pad is then connected), then, if that also fails, one on set-up D. | GX40, GX39, GX38 | Links 8, 16, 17 |

| ID | Data | Label | Source | Belongs to |
|---|---|---|---|---|
| GX42 | Same build, pad switched off, thermal 0. **Set-up C (13:43 UTC):** the launcher started and the owner reports it said another game was running; the log has `socialclub.dll` loaded and a lookup of `rgl.rockstargames.com` (the launcher got online, unlike GX36), then `RockstarService.exe stop`, `socialclub.dll` and `steamclient64.dll` unloaded, and Gamescope ended by itself with status 0 at 150.6 s. **Set-up D (13:47 UTC, X11):** the owner reports it hung at the Rockstar logo; the log shows the Social Club browser (`libcef.dll`, `SocialClubHelper.exe`, Chrome 143, Social Club 2.4.0.319, launcher 1.0.111.3191) and Rockstar's servers being reached; near the end `evshim: P0 virtual joystick ... connected` twice and `winexinput.sys` loaded (the pad connected while the launcher ran), then the session was ended from the quick menu at 193.6 s. Only the last 200 lines of each `guest-output.txt` were shared. | [F7] | The owner's two `f7-launch-trace` files and report, 9 Dec 2026 | Links 8, 16, 17; GX41 |

| ID | What follows | From | Belongs to |
|---|---|---|---|
| GX43 | With the pad off, the launcher got past the point where it failed twice with the pad on (GX36, GX40): 2 of 2 failed with a virtual pad present at the launcher's start, 1 of 1 went on without. Too few to call it proven, but it points at the pad: most likely the Windows-side Steam client, which handles controllers, trips over the new virtual pad and drops out [inferred]. The pad can connect later in a run (D's log: the virtual pad and Wine's XInput driver came up mid-run), so the working order for now is pad off at Play, pad on once the game is in story mode. "Another game is running" most likely came from the app's Steam session still counting the killed 13:35 run as running [inferred]; closing the F7 app fully before Play should clear it. D's hang at the logo is unexplained by the last 200 lines. | GX42, GX41, GX38 | Links 8, 16, 17 |

| ID | Data | Label | Source | Belongs to |
|---|---|---|---|---|
| GX44 | Set-up C, pad off at Play, F7 app closed first (9 Dec 2026, 13:52 UTC, thermal 0): GTA V Enhanced reached story mode; the owner then switched the DualSense on and reports that it works in the game. The session ran 467 s and was ended from the quick menu. First run in which a physical controller drove GTA V on this phone; it is also the first on patch 0020's build to reach the game. | [F7] | The owner's report and `launch-trace.txt`, 9 Dec 2026 | Links 8, 16, 17; GX43, GX35 |
| GX45 | Overlay readings in the owner's screenshots of 9 Dec, uncapped: in the pause menu on set-up D, FPS 110.5, CPU 63 %, GPU 72 %, power 9.3 W, CPU 70 °C, GPU 60 °C, battery 6 %, "Limited by: thermal"; at the Rockstar logo on set-up C, FPS 19.8, power 5.0 W, CPU 61 °C, "Limited by: nothing". Under Gamescope the display mode chosen was 1280x720 at 120 Hz. | [F7] | The owner's screenshots, 9 Dec 2026 | Links 5, 7, 17; GX25 |

| ID | What follows | From | Belongs to |
|---|---|---|---|
| GX46 | Patch 0020 is confirmed end to end by one run (GX44), and GX43's reading holds: the pad must be absent while the launcher starts. Patch 0021 does that by itself for GTA V: the pad stays unconnected until a `GTA5*.exe` process has run 60 s, then connects. The 60 s is a first guess: the only tested moment is story mode, minutes later. Unbuilt and unrun when staged. | GX44, GX43 | Links 16, 17 |
| GX47 | On heat and 30 fps, nothing new is measured, so the chain's answer stands: no setting is known to lift the phone's heat limit without root (C5.1), Samsung's Performance SDK route adds heat and showed no gain on the one phone that tried it (D17.45, S17.26), and 30 is still a target, not a result (C7.3). What the readings add: uncapped, the pause menu drew 110 fps at 9.3 W (GX45), work that a 30 cap removes; so the cap is the one lever in the app that is known to cut heat, and it must be on for play. Patch 0022 puts it in the set-up menu (30, 40, off). It cannot raise a frame rate that heat or load holds under 30: that needs the cool, charged, unplugged reading, then the cooler (run E), then the settings A/Bs. | GX45, GX25, GX26, C5.1, C7.3, D17.45 | Links 5, 7, 17 |

| ID | What follows | From | Belongs to |
|---|---|---|---|
| GX48 | Patch 0023 puts the driver arms of O12.1 and O12.2 behind one tap (Try a GTA V set-up › Driver…): V30, V30 with 64-wide waves (S15.5), V38, any imported Turnip (the Banners-AIO of 24 Nov or later is O12.2's B arm), and System for Legacy only (C12.3). Every Turnip arm gets `TU_DEBUG=noconform,nolrz`, so LRZ matches across the A/B (C12.3; O12.2's B2, LRZ on, is not offered). What each arm should do to heat and frame rate has no basis on this phone: the chain expects a KGSL-wait gain for Enhanced only from other hardware (O12.2), and 64-wide waves are a correctness test, not a speed one (S15.5). So the switcher makes the test cheap; it is not itself a heat fix. Unbuilt and unrun when staged. | O12.1, O12.2, C12.3, S15.5 | Links 12, 15, 17 |

| ID | Data | Label | Source | Belongs to |
|---|---|---|---|---|
| GX49 | The run that reached story mode (GX44) wrote 185,879 lines to `guest-output.txt` in 467 s, about 400 a second, most of them Wine `fixme:keyboard` lines from two threads, with `WINEDEBUG=+warn,+err,+fixme,+loaddll`, `DXVK_LOG_LEVEL=info` and the VKD3D logs at warn. | [F7] | The owner's `launch-trace.txt` (its "earlier lines" count), 9 Dec 2026 | Links 13, 16, 17 |

| ID | What follows | From | Belongs to |
|---|---|---|---|
| GX50 | Patch 0024 makes every switch of the heat and frame-rate tests one tap from the game's menu, and labels each Play in the trace with what it tests and the battery state the reading depends on (level, temperature, plugged). The cooling methods are run E's arms (D5.31) and run G (charging); each sets the cap to 30 and shows its checklist (D5.44, C5.10); the cooler is turned on at Play, never before (D5.51, L5.27). The extra tests and what each is grounded on: quiet logs, from GX49 (logging is CPU work: its size in heat is unmeasured [inferred]); 960x540, less GPU work a frame (L5.4's 'less work a frame' route; no GTA V figure); VKD3D 2.14.1, `kit/wine/ENHANCED.md`'s comparison arm; FEX Performance, TSO off, against C7.3 and L7.5 (it crashed another phone), so marked risky; LRZ on, O12.2's B2; FEX code maps off, D17.28. Power Control and Automatic FPS reduction stay a reminder, not a switch: they live in a global profile, and both stay off for floor tests (D17.27, S17.26). None changes heat by a known amount here; the switches make the one-change-per-session runs cheap. Unbuilt and unrun when staged. | GX49, D5.31, D5.44, C5.10, D5.51, L5.4, C7.3, L7.5, O12.2, D17.28, D17.27 | Links 5, 7, 12, 13, 17 |

| ID | Data | Label | Source | Belongs to |
|---|---|---|---|---|
| GX51 | The owner reports no sound in GTA V Enhanced in the F7 app (9 Dec 2026). Read: the container uses PulseAudio (`PULSE_SERVER` names the `.sound/PS0` socket in the F7 app's own image); in the 05:48 UTC run the game's process loaded `mmdevapi.dll`, `winepulse.drv` and `winealsa.drv` and called spatial-audio functions, with no audio error line. The APK's PulseAudio files (`libpulse*.so`, and the asset's `pactl` and four modules, `module-aaudio-sink.so` among them) hold no official-package path. The server is started with a written `default.pa` and the sink is suspended and resumed with `pactl` when the game pauses. | [F7]; [doc] | The owner's report and `guest-output.txt`; GameNative `c1dc119` `PulseAudioComponent`; the F7 APK's files | Links 16, 17 |

| ID | What follows | From | Belongs to |
|---|---|---|---|
| GX52 | The silent link is not yet known: the server's own state (up, sink present, suspended or running, the game connected or not) is not in any log. Patch 0025 reads it 20 s and 90 s into every session with the app's own `pactl` and writes it to the trace, reads which audio driver Wine's registry names in both the raw prefix and the overlay (the app writes it to the raw prefix only, once per change), repairs a missing sink and a sink left suspended under a playing stream, and can play a one-second tone through the server. The tone splits the path in two: heard, the server and speaker work and the fault is on Wine's side; not heard, it is the server or its sink. ALSA and GNAudio routes are one tap away as fallbacks. Unbuilt and unrun when staged. | GX51 | Links 16, 17 |

| ID | Data | Label | Source | Belongs to |
|---|---|---|---|---|
| GX53 | Three Plays on the 0021–0025 build, 9 Dec 2026, thermal 0, unplugged, battery 65–68 % at 27 °C, cap 30, quiet logs on. **16:10, V30 with 64-wide waves:** `gamescope DRM daemon start: rc=-16`, then Gamescope `'(null)' is not a KMS device`, `failed to find Vulkan format suitable for KMS`, `vulkan_make_output failed`; ended at 264 s. **16:19, Banners-AIO v27.0.0-20261209-r2** (`Turnip Adreno (TM) 830`, Mesa 27.0.0-devel `8eea9f60f7`, Vulkan 1.4.370): again `rc=-16`; Gamescope compiled 144 pipelines, then nothing; force-closed at 104 s. **16:22, V30 with 64-wide waves, `rc=0`:** `GTA5_Enhanced.exe` seen at 61.7 s; the pad hold released at 123 s and every Wine process logged `P0 virtual joystick ... connected`; the owner reports the game kept keyboard prompts and the pad did nothing; the sound check read at 90 s `AAudioSink ... RUNNING; clients=3; streams=2` (at 20 s IDLE, 1 client); the session ended from the quick menu at 179 s. The game loaded NVIDIA Streamline DLLs (`sl.interposer`, `sl.dlss`, `sl.dlss_g`, `sl.reflex`, `sl.pcl`) and reached Rockstar's online services. | [F7] | The owner's three launch traces and the 16:22 `guest-output.txt` | Links 8, 12, 16, 17; GX44, GX52 |

| ID | What follows | From | Belongs to |
|---|---|---|---|
| GX54 | (a) `rc=-16` is a display daemon left running by an earlier killed session, so the 16:10 and 16:19 runs say nothing about either driver; the AIO arm is still unrun. Patch 0026 stops the stale daemon and starts it again. (b) The sound path works as far as the server: the game opened two streams and the sink ran. If the owner heard nothing, the fault sits after the server (the AAudio sink or Android's output); the beep test separates it. (c) The pad reached Wine but not the game when it arrived 60 s after `GTA5_Enhanced.exe` started, most likely during loading screens, while a pad switched on in story mode worked (GX44) [inferred: one run each]. Patch 0026 releases at 90 s and plugs the pad in again 150 s later. Quiet logs hid the Wine lines (`WINEDEBUG=-all`) that would show `winexinput.sys` loading: turn it off for runs that diagnose input. | GX53, GX44, GX43 | Links 8, 12, 16, 17 |

| ID | What follows | From | Belongs to |
|---|---|---|---|
| GX55 | Read across the nine traces of 9 Dec: (a) the display size in `gamescope DRM daemon start` was 2520x1080 (the cover screen, phone folded) for the four runs from 13:34 to 13:47 and 2184x1968 (the inner screen, open) from 13:52 on, so the story-mode run (GX44) and every later run were played open [inferred from the sizes]; (b) every session ended from the quick menu reads `FAIL ... status 137`: the app's way of recording a kill, not a crash; the crashes of the day were only the launcher's "Unable to launch game" (GX36) and the two `rc=-16` display failures (GX53); (c) `rc=-16` followed a session that ended by a kill, and the run after a force close read `rc=0`. | GX53, GX44, GX36, the traces of GX36–GX53 | Links 5, 16 |

| ID | Data | Label | Source | Belongs to |
|---|---|---|---|---|
| GX56 | Two Plays on the 0021–0025 build (the pad hold still at 60 s, so before patch 0026), set-up C, **Banners-AIO v27.0.0-20261209-r2**, cap 30, bare phone, quiet logs off, unplugged, display 2184x1968 (open), thermal 0 at start. **Run 1 (16:34 UTC), `TU_DEBUG=noconform,nolrz`:** battery 60 % at 28.2 °C at start; `GTA5_Enhanced.exe` at 55 s; pad released at 117 s; the owner switched the pad off and on to make it work; session 551 s; the owner reports "a bit of stutter and shakiness at times but overall steady 30 to 29 FPS". Overlay, two screenshots at 56 % battery: FPS 30.0, CPU 36 % / 42 %, GPU 77 % / 80 %, RAM 12.8 / 12.3 GB, power 5.4 / 6.8 W, CPU 60 / 59 °C, GPU 60 / 58 °C, limited by thermal / nothing. **Run 2 (16:46 UTC), LRZ on (`TU_DEBUG=noconform`):** battery 53 % at 32.3 °C at start; game at 65 s; session 882 s; one screenshot at 49 %, in an interior: FPS 30.0, CPU 52 %, GPU 68 %, RAM 11.6 GB, power 4.7 W, CPU 59 °C, GPU 58 °C, limited by FPS cap. The owner reports no thermal warning and lower temperatures, even inside a tow truck. Both runs: sound check at 90 s `RUNNING; clients=3; streams=2`. | [F7] | The owner's two launch traces, three overlay screenshots and report, 9 Dec 2026 | Links 5, 7, 12, 17; O12.2 |

| ID | What follows | From | Belongs to |
|---|---|---|---|
| GX57 | The first readings with the 30 cap holding on this phone, both on the Banners-AIO: 30.0 fps on every screenshot, and the owner saw 29–30 over 9 and 15 minutes. That is the owner's eye and single overlay readings, not f7 bench's per-minute late-frame verdict, so the floor is not proven (C7.6). LRZ on read lower GPU load and power (68 % and 4.7 W against 77–80 % and 5.4–6.8 W) from a warmer start (battery 32.3 °C against 28.2 °C), and the overlay named the cap, not heat, as the limit. This fits LRZ removing hidden-surface work on a driver that has Mesa's 4 Nov A8XX LRZ fix (L12.10), but it is one reading per arm in different scenes, so it is a lead for O12.2's B2, not a result [inferred]. Next: the same city stretch, 10 minutes each, AIO with and without LRZ from equal cool starts; then V30 for the baseline. | GX56, C7.6, L12.10, O12.2 | Links 7, 12 |

| ID | Data | Label | Source | Belongs to |
|---|---|---|---|---|
| GX58 | Web, 9 Dec 2026: a ProtonDB user on a Steam Deck held "mostly stable 30 fps" in GTA V with in-game FSR 2 Balanced, VSync off and a 30 cap (edition not stated); a Steam Deck guide for Enhanced adds Texture Quality Normal. Reviews of the Fold 7 name its 120 Hz inner panel and advise lower brightness for heat in long sessions; 25 W PPS charging is its ceiling. | [other] (Steam Deck); [report] | ProtonDB user report; stealthoptional.com and steamdeckhq.com Steam Deck guides; GSMArena and ShopSavvy on the Fold 7 | Links 5, 7, 17 |

| ID | What follows | From | Belongs to |
|---|---|---|---|
| GX59 | Every lever against the goal (less heat, a steady 30): **known to help here:** the 30 cap (GX45, GX47) and a cool, open, unplugged, case-off start (C5.1, C5.10). **A lead from one reading:** the Banners-AIO with LRZ on (GX57). **Grounded elsewhere, untested here:** in-game FSR Balanced and Texture Normal (GX58, [other]); rendering fewer pixels (L5.4: 40 % less GPU work a frame is what 20 fps outdoors needs; 960x540 is 44 % fewer pixels); the panel at 60 Hz instead of 120 (S5.3: holding peak refresh costs power); a dimmer screen (GX58); threads off the prime cores (D5.31 run K, L10.11); the cooler (D5.51: ×1.43 on another phone, none on a foldable); bypass charging (D5.53, only if Samsung classes the app as a game); quiet logs (GX49). **Not expected to help heat:** 64-wide waves (S15.5), V38 and VKD3D 3.2 (no evidence either way; correctness and compatibility arms). **Ruled out:** Power Control and its held clocks (D17.45), Force peak refresh rate (S5.3), frame generation while proving a floor (C7.x decisions), FEX Performance for play (C7.3). **Missing until now:** a measurement every A/B could be judged by; patch 0028 writes fps, frame times, loads, temperatures, thermal status, battery and watts to the trace every 30 s with 5-minute summaries, and puts every untested lever above in the switcher. Unbuilt and unrun when staged. | GX45, GX47, GX49, GX57, GX58, C5.1, C5.10, L5.4, S5.3, D5.31, L10.11, D5.51, D5.53, S15.5, D17.45, C7.3 | Links 5, 7, 12, 17 |

| ID | Data | Label | Source | Belongs to |
|---|---|---|---|---|
| GX60 | The FEX Performance run (9 Dec 2026, 17:23 UTC): set-up C, Banners-AIO v27.0.0-20261209-r2, **tests quietLogs + fexPerf + lrzOn, cap off**, bare phone, battery 40 % at 24.3 °C, thermal 0, **display size 2520x1080 (the cover screen: phone folded)**, on the build before patch 0028 (no perf lines). `GTA5_Enhanced.exe` seen at 63.8 s; pad released at 124.6 s; sound check at 90 s `RUNNING; clients=3; streams=3`; the Wine log shows the game reaching Rockstar's services and the Streamline DLLs loading; the session ran 467 s and was ended from the quick menu. No crash line. The trace holds no fps, power or temperature, and the owner gave no reading. | [F7] | The owner's launch trace, 9 Dec 2026 | Links 7, 13, 17 |

| ID | What follows | From | Belongs to |
|---|---|---|---|
| GX61 | FEX Performance (TSO off) did not stop the game starting or crash it in 7.8 minutes. That says nothing yet about speed, heat or correctness: three arms changed at once (FEX Performance, LRZ on, cap off) against run 2 of GX56, and the phone was folded, so no comparison is possible. The perf log (0028) exists for this; the run to repeat is one change at a time, open, cap 30. | GX60, GX56, C7.3 | Links 7, 13 |

| ID | Data | Label | Source | Belongs to |
|---|---|---|---|---|
| GX62 | The Play profile run (9 Dec 2026, about 18:00 UTC): Banners-AIO v27 r2, LRZ on, quiet logs, cap 30, bare phone, open, battery 65 % at 30.3 °C, panel at 60 Hz. **30 fps for about 7.5 minutes** (first 5-minute summary: median 30.0). Thermal status 1 to 2 at about 300 s, GPU load 66 to 79 %; an 890 ms hitch at about 483 s; then status 3, GPU load 95–99 %, 16–21 fps, 4.3–5.3 W, battery 34.8 °C; second 5-minute summary median 28.6, 6 of 10 windows under 29. Pad held until 157 s, plugged in again at 308 s. The owner: aiming in first person was hard and they did not get past the police on the first mission. | [F7] | The owner's launch trace with patch 0028's perf lines, 9 Dec 2026 | Links 5, 7, 17 |

| ID | What follows | From | Belongs to |
|---|---|---|---|
| GX63 | The first run with the perf log shows the shape of the heat limit: the cap holds 30 while the phone is cool, and at status 3 the GPU sits at 95–99 % load while the frame rate falls, so its clock was most likely cut [inferred] (L5.1's pattern, now on GTA V). To hold 30 past minute 8 the GPU work per frame must fall by about 35–40 % (30 against 16–21 fps at full load) or heat must leave faster: 960x540 rendered (44 % fewer pixels, L5.4) is the one switch of that size; the 60 Hz panel, a dimmer screen and the cooler only slow the rise. Aiming: GameNative hands the right stick to the game in a straight line, so small moves already turn fast, and at 16–21 fps each frame shows the aim 50–60 ms late; both make line-ups hard. | GX62, L5.1, L5.4, GX59 | Links 5, 7, 17 |
| GX64 | Patch 0029 (built and unrun when staged): **Controller feel…** in the F7 tests hub reshapes the right stick only (radial: inner dead zone, response curve, outer edge, top speed, and a slower speed while the left trigger is held): Off, Precise (curve 1.8, aiming 65 %), Very precise (curve 2.4, top 90 %, aiming 50 %), Aim only (straight, aiming 55 %), logged as `F7 aim` at each start, with GTA V's own aim settings beside it (from players' guides; the labels are unchecked in the game). **Cool 30 profile**: the Play profile plus 960x540 with Gamescope FSR to 1280x720, 60 Hz, 40 % brightness and the new **heat step** test, which at thermal status 2 holds 60 Hz and dims to 30 % live, once, logged as `F7 heat step`, and leaves the cap at 30. What we expect: the Cool 30 run holds 30 for longer than GX62's 7.5 minutes; if status 3 still comes, the GPU load before it should read lower than 79 %. | GX62, GX63 | Links 7, 16, 17 |
| GX65 | Patch 0030 (unrun when staged): every step the owner must take inside GTA V shows in one pop-up (blue, white text), each with its menu path, the value and the reason; it opens by itself after the Cool 30 profile and the 960x540 test. The paths (Pause › Settings › Graphics or Controls) are from guides to GTA V on PC [report]; none is checked in Enhanced on the phone, and the guide sites could not be opened from the session. | GX64 | Links 16, 17 |
| GX66 | Patch 0031 (unrun when staged): the guide of GX65 hovers over the running game as a card that takes no focus; a tap or both sticks clicked together closes it; every 2 s it reads the newest `settings.xml` under the Wine user's Documents/Rockstar Games and ticks Resolution (ScreenWidth 960), VSync 0, TextureQuality 0, GrassQuality 0 and MSAA 0, closing itself when every readable step is set. The key names are GTA V Legacy's [inferred for Enhanced]; upscaling, sliders and aim settings are not read. What we expect: Enhanced writes the same file and keys; if no tick appears after Resolution is applied, it does not, and the card closes only by hand. | GX65 | Links 16, 17 |
| GX67 | Three levers, each [inferred] and unrun (patch 0032). **30 Hz panel:** the panel has a 30 Hz mode (D10 doctor read) and at a 30 cap one refresh per frame halves display work, but a late frame waits a whole refresh (D7.33), so it shows as 15 fps; expect less power and, if frames run late, a worse slow count. **Early warning:** at a fixed cap in a like scene the work per frame is constant, so GX62's rise from 66 to 79 % GPU load before the fall most likely was the clock being cut; a rise over the first 3 minutes' load (10 or 5 points) or headroom 0.80 (0.75) now sets 30 Hz and a dim screen once. Expect about two minutes' warning; scene changes can trip it falsely. **Watt limit:** a bare phone sheds a fixed power, so under some wattage the headroom should level; the 5-minute summary now gives the headroom slope and rising, level or falling, so an arm can be judged in 5 minutes. An idea only, not built: gyro aiming with a pad while the left trigger is held. | GX62, GX63, D7.33 | Links 5, 7, 17 |
| GX68 | Patch 0033: GTA V's aim options, as several players' guides name them [report]: Pause › Settings › Controls › Targeting Mode (Assisted Aim - Full … Free Aim; greyed out outside Story Mode), First Person Aiming Sensitivity, First Person Look-Around Sensitivity, First Person Aim/Look Deadzone, First Person Aim/Look Acceleration. The aim guide now uses these names. Chain check of GX67's 30 Hz lever: GameNative's limiter gates on the display's real vblank grid (D7.17) and the panel lists 30 Hz (D7.26), so a 30 cap at 30 Hz is one refresh per frame; nothing in the chain measures it. Unchecked in Enhanced on the phone. | GX65, GX67, D7.17, D7.26 | Links 7, 17 |

| ID | Data | Label | Source | Belongs to |
|---|---|---|---|---|
| GX69 | The first Cool 30 run (9 Dec 2026, 21:35 UTC; APK `GameNative-F7-1687f41`): set-up C, Banners-AIO v27 r2, cap 30, bare phone, battery 52 % at 28.4 °C, thermal 0, unplugged, tests quietLogs + res540 + hz60 + dim + lrzOn + heatStep, aim off, early warning early, pad held. The stale display was restarted (`rc=-16`, then `rc=0`); the screen went to 60 Hz and 40 %. **Gamescope ran `-W 960 -H 540 -w 960 -h 540` and Wine's desktop 960x540**: the 1280x720 output the test sets was not applied. `PlayGTAV.exe` started the launcher (`fex_tso` 1); `RockstarService.exe` verified `Launcher.exe` (result 0, 151 ms); `RockstarErrorHandler.exe` started; 8 s after the launcher, `RockstarService.exe stop`, then `PlayGTAV.exe`: "Unable to launch game, please try reinstalling the game"; ended from the quick menu at 24 s. No `virtual joystick connected` line, no `F7 guide` line. | [F7] | The owner's launch trace, 9 Dec 2026 | Links 8, 16, 17 |

| ID | What follows | From | Belongs to |
|---|---|---|---|
| GX70 | (a) The 1280x720 output was lost in the app, not on the phone: the 960x540 test (0028) put Gamescope's output size in the container's extras, then saved the container's settings, whose own copy of that field ("off") is written back over the extra (read in GameNative `c1dc119`'s `ContainerUtils.applyToContainer`); patch 0035 writes it in the settings too. (b) The launcher quit with no pad present, so GX43's pad reading does not cover it; the one setting new against the runs that reached the game is the 960x540 desktop the launcher's window opens in [inferred, one run]. (c) Patch 0035 takes 960x540 out of the Cool 30 profile and uses the game's own FSR at 1280x720 instead (GX58, [other]), so the launcher keeps its usual window; the 960x540 test stays in More tests, labelled. (d) No guide line: the overlay's guide was armed in a separate step after the profile and most likely not saved [inferred]; 0035 arms it with the profile and traces every reason it does not show. | GX69, GX43, GX44, GX58 | Links 8, 16, 17 |

| ID | Data | Label | Source | Belongs to |
|---|---|---|---|---|
| GX71 | The second Cool 30 run (9 Dec 2026, about 22:21 UTC; APK `GameNative-F7-6c0fc00`): thermal 0, battery 44 % at 29.6 °C, unplugged, **display 2520x1080 (the cover screen: phone folded)**, Gamescope and Wine's desktop **1280x720**, 60 Hz, 40 %. `F7 guide: cool30: shown over the game` at 2.6 s, closed by a tap at 34.6 s. **The launcher went on and `GTA5_Enhanced.exe` ran at 63 s.** Pad released at 154.6 s; every Wine process logged `P0 virtual joystick ... connected`; the owner reports the pad did nothing in the game. Re-plug at 306 s; the session was ended from the quick menu at 348 s; the five `disconnected` lines are the last pad lines. Frame rate 30.0–30.2 from 122 s to 302 s, p95 33.2–34.4 ms, 0 slow frames; GPU load 10–15 % before the pad release, 67–78 % after; heat headroom 0.78–0.88, status 1; 1.0–7.8 W (5.6 W at 302 s). The early warning fired at 212 s ("GPU load 78 % against 21 % in the first 3 minutes"), and the perf lines after it still read 60 Hz. First 5-minute summary: median 30.0, 2 of 10 windows under 29 (loading), mean 4.9 W, headroom rising 0.019 a minute. | [F7] | The owner's launch trace and `guest-output.txt`, 9 Dec 2026 | Links 5, 7, 8, 16, 17 |

| ID | What follows | From | Belongs to |
|---|---|---|---|
| GX72 | (a) With the launcher on its usual 1280x720 desktop it went on, which fits GX70's reading that 960x540 made it quit [inferred, one run each way]. (b) The early warning tripped on the loading screens, not on heat: its baseline was the first 3 minutes, when the game was loading at 10–15 % GPU load. Patch 0036 starts the baseline, and the 5-minute summaries, after two windows in a row at 28 fps or more. (c) The 30 Hz vote was not taken, folded on the cover screen; 0036 traces the panel's own rate 2 s after the step. (d) The pad: the virtual pad reached Wine at the same point that worked at 18:00 (GX62), yet the game ignored it; nothing in the logs shows whether any input reached the shared memory after the release. New against 18:00: the phone folded, the guide card tapped at 34 s, and 0029–0035's code in the pad path (aim off; read, it changes nothing then) [inferred]. Patch 0036 traces the first input after each connect and the Android controller bound, and adds **Select + Start held 1.5 s** to plug the pad in again at any time (GX44: a pad switched on in story mode worked). | GX71, GX70, GX62, GX44, GX53 | Links 7, 8, 16, 17 |
| GX73 | Patch 0037 (unrun when staged): the controller made observable at five stages. (1) Android: pads at start, added, changed, removed (name, vendor:product, controller number), and key and motion counts. (2) GameNative's routing in `WinHandler`, read in `c1dc119`: an event goes to its player slot, or falls through to Player 1, or is **dropped when Player 1 is reserved for the Steam Controller**, a path that logged nothing before. (3) The right stick raw, after GameNative's tuning and as sent, with how many moved samples came out zero. (4) Shared-memory changes, writes held back, and every change of a player's connected flag. (5) The UDP sends to `winhandler.exe`. A 30 s `F7 input` line sums them; More tests › Live pad panel shows them live; More tests › Wine's pad logs adds Wine's xinput, hid, winebus and dinput warnings. What we expect on the next failed-pad run: either no events (Android or the pad), a DROPPED route (GameNative's slot logic), or events and connected=true with the game ignoring them (Wine or GTA's hot-plug). | GX71, GX72 | Links 16, 17 |
| GX74 | Read in GameNative `c1dc119` and GX71's guest output. (a) The path that drops pad events while Player 1 is reserved is entered only by the Steam Controller's mapper (`TritonMapper`, when it reserves the slot), so it most likely did not affect the DualSense [inferred]. (b) In GX71 the re-plug at 306 s logged five `disconnected` lines and no `connected` line in the 42 s after: on release Player 1 is connected only if a controller is assigned to it at that instant, else at the next input event, so either no pad was bound then or no input arrived. (c) Pads arriving during loading: ignored at 60 s (GX53) and 90 s (GX71), taken at 90 s (GX62) and in story mode (GX44): timing-dependent, so most likely the game misses a plug-in notice while loading [inferred]. Patch 0038: the pad connects 2 s after `GTA5*.exe` appears, present before the game's input set-up, with no automatic re-plug; the old 90 s timing is the test padLate; on release unassigned pads are assigned first; a dropped event now triggers assignment. What we expect: the pad works from the first menu; the risk is the launcher quitting as in GX43, which padLate undoes. | GX71, GX53, GX62, GX44, GX43, GX73 | Links 8, 16, 17 |
