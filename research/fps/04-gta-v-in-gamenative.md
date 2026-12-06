# FPS research 04: GTA V in GameNative: holding 30 fps under translation

> *Corrected 3 Dec 2026:* 27 statements below were overturned by later work; each is marked where it stands.

> Compiled on 2 December 2026 for a Samsung Galaxy Z Fold 7, SM-F966U1 (Snapdragon 8 Elite for Galaxy, Adreno 830, 12 or 16 GB, no root, bare phone). The owner's phone runs Android 16 (SDK 36) by its own logs; One UI 9 / Android 17 exists for the model and is not installed. It covers GTA V story mode in GameNative: app state, the limiting factor, the measurements that name a device, the cap, stack and in-game settings, session survival and the Enhanced edition. Nobody has made a controlled measurement of this game on a Fold 7. Labels: **[F7]** measured or read on the owner's Fold 7 (SM-F966U1) and nothing else · **[F7-other]** measured or read on another Fold 7 (a reviewer's unit, another owner's phone, a database or telemetry entry), named in the text · **[8E]** measured on another Snapdragon 8 Elite / Adreno 830 device, not a Fold 7 · **[other]** other hardware · **[doc]** source, release notes or documentation · **[vendor]** vendor statement · **[report]** user report · **[inferred]** reasoning from sourced facts · **[lead]** unverified.

## Bottom line

- **No controlled measurement exists.** No GTA V frame rate with stated settings has been published from a Fold 7, and no run of 15 minutes or more from any Adreno 830 device. The only Fold 7 figures are uncontrolled telemetry medians, which are not gameplay rates. The plan rests on one fan-cooled Snapdragon 8 Gen 2 handheld, one Dimensity 9500 phone and one tablet figure.
- **Expectation, a guess to test [inferred]:** Legacy at 1280x720 with reduced settings should hold a 30 cap, with a thin margin at best. Nothing supports planning on 40 (section 3).
- **The owner cannot play either edition yet.** Legacy stops at "Activation Required" [F7]; no launch of Enhanced is recorded. Undo the diagnosis settings before measuring (section 1).
- **Cap:** **FPS limiter** at 30 from the first minute (it starts at 60 [doc]), in-game **VSync** Off, **Automatic FPS reduction** off. 40 with the ladder is an experiment (section 4).
- **"VSync Half" is not a dependable 30 fps lock.** It is half of whatever rate the presentation path runs at, unmeasured on a Fold 7: do not rely on it. One user reports that the game returns to it after every crash [report]. Check the Graphics menu before every session.
- **The main thread sets the pace** on the one profiled device [other]. Lower the distance and population sliders, shadows and reflections. Resolution and GPU-only settings lower heat, not a CPU-bound floor [inferred] (sections 2 and 6).
- **Leave the stack at its defaults.** A/B only **Turnip Gen8 V38** against V30 and `WINE_SLEEP0_THROTTLE=100,50` (section 5). *Corrected 3 Dec 2026 (chain C12.3, O12.1, O12.2, O17.6):* the first driver A/B is V30 against a Banners-AIO Turnip of 24 Nov 2026 or later, with `nolrz` set the same on both; V38 against V30 comes after it. Each driver is probed first, and a pass makes it eligible, not better.
- **Survival:** **Disable child process restrictions** on, 1280x720, and a DXVK memory budget as a container variable if memory keeps growing (section 7).
- **Enhanced:** unproven in GameNative and heavier on the CPU. Run the staged test and stop early (section 8).

## 1. Where things stand

**Releases.** The newest release is v1.4.1 (25 November 2026). Master has since gained, unreleased [doc]: *Corrected 3 Dec 2026 ([GameNative 01](../gamenative/01-builds-and-versions.md), sections 1 and 3):* all four below are in v1.4.2-prerelease, tagged later on 2 Dec (`645da3f`), where the x86-64 switch is **Enable anti-cheat**; v1.4.1 is still the newest stable release. *Corrected 3 Dec 2026 ([GameNative 05](../gamenative/05-anti-cheat-mode.md), section 2; GameNative #2561):* the prerelease's APK, built on 3 Dec from `f674209`, shows the switch as **Enable Anti-Cheat**.

- FEX 2611-gn-13 as the default for new containers (PR #2552; v1.4.1 defaults to 2611-gn-7);
- an experimental switch that runs a game's 64-bit programs as x86-64 Wine processes; it needs Proton 11.0-3 and turns NTSYNC off (PR #2548); *corrected 3 Dec 2026 ([GameNative 05](../gamenative/05-anti-cheat-mode.md), section 3; chain D17.24, D16.46):* only builds from before #2555, such as `645da3f`, turn NTSYNC off; the prerelease's APK, built on 3 Dec from `f674209`, keeps userspace ntsync on in this mode (esync and fsync off), and what that saves is unmeasured;
- the Android 17 custom-driver fix (PR #2520). The owner's phone runs Android 16 [F7], so the fix matters only after an Android 17 update the phone has not installed ([report 06](06-memory-and-platform-stability.md));
- Rockstar helper 20261126.2, written for Epic copies (PR #2519). Its start-folder change applies to every launch, and its author did not run a Steam copy on it.

Signed builds of master are posted to the project's Discord [doc]. Measure on v1.4.1: nothing on master is known to raise the frame rate [inferred]. The GitHub "Standard" APK is the legacy flavour (target SDK 28); the Play build is the modern flavour (target SDK 36), which the project's build workflow labels "features stripped" [doc]. Which features is not in the evidence.

**Defaults for an Adreno 830 phone** [doc]. They were read in source on master; the container type, Wine build, driver, DX wrapper, limiter and FEX-cache defaults were also read at tag v1.4.1.

| Setting | Default |
|---|---|
| Container | Bionic, 1280x720, Wine proton-11.0-2-arm64ec-13. *Corrected 3 Dec 2026 ([GameNative 02](../gamenative/02-what-gamenative-sets-on-a-fold-7.md), section 3):* 1280x720 only when GameNative was started on a screen of ratio 1.7 or wider; by the code's rule the inner screen (ratio 1.11) gives 1280x960 and the cover screen (2.33) 1280x720 [inferred; not yet seen on the phone]. Check **Screen Size** and set 1280x720 by hand (section 5) |
| Emulator | FEXCore, **FEXCore Preset** Intermediate |
| Graphics driver | **Wrapper**, **Turnip Gen8 V30** |
| DX wrapper | DXVK 2.4.1-gplasync (Legacy, DX11); VKD3D 2.14.1 (Enhanced, DX12) |
| **Display Server** | Gamescope for new containers; older ones stay on X11 |
| **FPS limiter** | on, at 60 |
| **Use FEX code caches (experimental)** | off |
| **Auto-apply known config** | on |

The last row means a GTA V container may differ. The content of its known config was not obtained, so read the container before the first run. On GameNative 1.3.0 the app's own choice for this game (Epic copy, AYN Thor) was Box64 with an x86-64 Proton, and it stopped at the Rockstar launcher [other]. The owner's container ran proton-11.0-2-arm64ec-13 on 1 December [F7].

**Off on a Fold 7** [doc]. **In-Game Power Control** and **Automatic FPS reduction** start off, because the device gate lists only two Retroid handhelds. On a Samsung phone power control can only send Samsung Performance SDK levels 0-4; **Game Pinning** and per-cluster tuning are unavailable ([report 02](02-fold-7-heat-power-and-samsung-limits.md)). The adaptive cap needs only a set FPS limiter. Whether its switch shows on a Fold 7 was not verified.

**The owner's copy** [F7]. The logs of 30 November and 1 December 2026 are in [kit/gamenative/README.md](../../kit/gamenative/README.md), [its activation report](../../kit/gamenative/upstream-report-gta5-activation.md) and [kit/wine/README.md](../../kit/wine/README.md). The Steam licence is a November 2026 purchase of GTA V Enhanced, which includes Legacy. Legacy (Steam app 271590) starts in GameNative 1.4.1, shows "Activation Required" and closes after a minute or two. Steam has issued the account no CD key, and Rockstar's own launcher, run under a patched Wine, ends at "Rockstar Activation Code". The remedy is on Steam's side. Enhanced has no CD-key entry in Steam's app information. That the Steam link alone activates it is a deduction; no launch is recorded.

Before measuring, undo any diagnosis settings still in the container: delete `STEAMHOST_LAUNCH_PARAMS`, `WINEDLLOVERRIDES` (it replaces DXVK with Wine's own D3D) and `WINEDEBUG`; turn Wine debug logs off; set the Wine version back to proton-11.0-2-arm64ec-13, **FEXCore Preset** to Intermediate and **Display Server** to Gamescope.

## 2. What limits the frame rate

One device has thread and GPU readings [other]: an AYN Thor (Snapdragon 8 Gen 2 / Adreno 740, fan at 88%) on GameNative 1.3.0 with a custom FEX build, running Legacy (Epic copy) at all Low, 1280x720, VSync Off, over 57 s of the built-in benchmark on 10 October 2026.

| Reading | Value |
|---|---|
| Main thread | 74-78% of one core; 40.3% of its samples in ntdll, none in D3D11 |
| Main thread, waiting on or signalling events and semaphores | 32% to 38% of its samples |
| Render thread, which submits the draw calls | 49-59% of a core |
| One worker in a sleep loop | 42-49% of a core |
| CPU as a whole | about 380-400% of one core; no thread fills a core |
| GPU | 40-60% busy, at 220-475 MHz of 680 MHz |
| 1920x1080 against 1280x720 | 50.1 against 55.4 fps in the driving pass, one run each: 10% for 2.25 times the pixels |

The author's reading: the main thread's critical path sets the frame rate. Three limits apply. First, on the stock governor the half-busy GPU was underclocked; holding it at its top clock gave +15% in the driving pass and +22% overall (*3 Dec 2026:* the source later found that every run from that one on kept TSO off by mistake, while the base run is not among them, so these gains may include part of TSO's ~9% [inferred]). "CPU-bound" held only with the GPU clock up. Second, "half idle" is the benchmark's reading: standing in the prologue at 58-60 fps, the same GPU was about 70-75% busy. Third, the sampled profiles were taken with TSO off, and nothing comparable exists for a Snapdragon 8 Elite. Two weaker reports point the same way: a Motorola Edge 50 Pro user saw "CPU 87-100 %, GPU only 50-66 %" and no gain from a lower resolution [report], and on the Xiaomi 17T Pro "the frame rate follows the CPU clock" [other].

What it means for settings [inferred]:

1. GPU-only settings (resolution, MSAA, Post FX, scaling) cannot lift a CPU-bound floor. They cut heat. If a hot phone's GPU became the limit, resolution would matter; that case is unmeasured on an Adreno 830.
2. The levers are fewer entities and draw calls (section 6), Wine's fast synchronisation path (section 5) and a steady CPU clock (the cap, section 4).
3. Whether the Fold 7's GPU governor underclocks here, or Samsung's own service clamps the clocks, is unknown. Log clocks in the first two minutes ([report 07](07-proving-a-30-fps-floor.md)) and show **Limiting factor** in the Performance HUD.

## 3. What has been measured

| Device and cooling | App, game, settings | Result | Length | Evidence |
|---|---|---|---|---|
| Lenovo Y700 Gen 4 tablet, Snapdragon 8 Elite, 12 GB; cooling not stated | GameHub or GameNative (not stated which); edition not stated; 720p Normal | "just above 40 FPS" | not stated | [8E] Tom's Hardware relaying ETA Prime, 21 Feb 2026 |
| AYN Odin 3, Snapdragon 8 Elite, fan | GameNative test builds; Legacy Story Mode; settings not stated | "about 31 fps", probably the game's default VSync Half [inferred] | not stated | [8E] PR #2491, 23 Nov 2026 |
| AYN Thor, Snapdragon 8 Gen 2, fan | GameNative 1.3.0, custom FEX build; Legacy, all Low, 1280x720, VSync Off; benchmark driving pass | 42.1 fps on the stock GPU governor; 48.6 with the GPU at top clock; 52.5 (TSO on) to 57.1 (TSO off) with the game pinned and launcher helpers parked | 117 s | [other] 10 Oct 2026, one run per figure |
| same | prologue, standing: defaults (800x600, VSync Half) / 1280x720, VSync Off | 31.3 fps, p99 33.4 ms / 59.5 fps, p99 42.1 ms | 60 s | [other] |
| Xiaomi 17T Pro, Dimensity 9500, Mali; cooling not stated | GameNative 1.3.0 own build; Legacy, VSync Off, near-minimum settings; built-in benchmark | 54.1 fps at 1280x720 (mean of five passes); 48.5-52.4 at 1440x720 | benchmark | [other] 17 Oct 2026, one user, not reproduced |
| same | scripted driving, uncapped | 38-40 fps; CPU at 82-90 C; big cores at 1.8-2.7 GHz of 3.5 / 4.2 GHz | not stated | [other] |
| same | city route: uncapped / 30 cap / 40 cap | 37.4 fps, 5.3 frames over 50 ms per 1,000 / 29.5, 2.8 / 32.2, 23.7 | 15 min each, one run each | [other] |
| Motorola Edge 50 Pro, Adreno 720 | GameNative 1.4.1; Legacy; `-nobattleye` | 15-25 fps in Story Mode | not stated | [report] 29 Nov 2026 |

Benchmark and driving figures are not interchangeable. On the Thor the benchmark file read about 10% above frames divided by time, runs of one configuration differed by up to 10%, and 3 of 11 runs fell to 24-27 fps when Android parked the game's threads on little cores, which the 8 Elite lacks [other]. Figures for the newer Adreno 840 are not Fold 7 evidence, and video titles for 8 Elite phones carry no readable method; neither is used.

**Crowd telemetry, uncontrolled** [F7-other]. GameNative's "Will it run" pages (180 days to 1 December 2026) list Legacy on the Galaxy Z Fold7, ten merged model numbers including SM-F966U1: 147 of 219 sessions "playable" (67%), median 32 FPS.

- "Playable" means more than 60 s at 15 FPS or better.
- Six of the twelve Adreno 830 devices with 40 or more sessions sit at 30-32 FPS, as do Adreno 740, 840, 650 and 610 devices; four Adreno 830 devices read 44-54. Such a cluster points to a 30 fps limit somewhere, not to a hardware ceiling [inferred]. No settings are published.
- The counter includes launcher, menu and loading frames, and generated frames under Gamescope [doc].

The row shows that sessions start on Fold 7s. It is not a gameplay rate. Full tables: [notes/gtav-measurements.md](notes/gtav-measurements.md).

**Cold against sustained.** One phone, the Xiaomi 17T Pro, has both figures, and its cooling is not stated [other]. Scripted driving ran at about 0.7 to 0.8 of the benchmark figure: 37.4-40 fps against 54.1 at 1280x720, or against 48.5-52.4 at 1440x720. The scenes differ, so this is a rough ratio, not a decay curve. The Thor's author did not test long sessions. Reviewers put the Fold 7's own sustained CPU share anywhere from 56% to 82% [F7-other] ([report 02](02-fold-7-heat-power-and-samsung-limits.md)).

**Expectation for a bare Fold 7** [inferred]. This is a guess to test, not a finding. If a hot phone kept 0.7 to 0.8 of its cold rate (the Xiaomi's rough ratio, borrowed because the real loss is unmeasured), cold uncapped city driving would have to reach about 38 to 43 fps to hold 30 (30 / 0.8 and 30 / 0.7); at the Fold 7's reviewed CPU range of 56% to 82% the same sum gives 37 to 54 fps. If the hot phone turned GPU-bound instead, its GPU stress-test share of about half would ask for about 58 fps ([report 02](02-fold-7-heat-power-and-samsung-limits.md)); that is a GPU test, and this game was CPU-limited where it was profiled. The only same-chip figure, "just above 40" on a tablet, sits inside the lowest of these ranges, not above them. A cap lowers the load: the 30-capped Xiaomi run held 29.5 fps with fewer long frames than the uncapped run. So a 30 cap in Legacy at 1280x720 with reduced settings should be within reach, and nothing supports 40. The earlier "28-40 fps uncapped after 15 minutes" was an extrapolation with no measurement behind it.

## 4. The cap: 30 against 40

| | 30 cap | 40 cap |
|---|---|---|
| Measured on the Xiaomi 17T Pro, 15-minute route, one run each [other] | 29.5 fps; 2.8 frames over 50 ms per 1,000 | 32.2 fps; 23.7 per 1,000 |
| Frame time at 120 Hz, one refresh = 8.33 ms [inferred] | 33.3 ms; one refresh late = 41.7 ms, a 24 fps frame | 25.0 ms; one refresh late = 33.3 ms, still a 30 fps frame |
| At 60 Hz [inferred] | even | 16.7 and 33.3 ms alternate |
| Adaptive ladder [doc] | 30, 23 | 40, 30, 20 |

The measurement favours 30 and the arithmetic favours 40. Neither settles it for this phone. The post does not state the display's refresh rate, the run order or how the 40 cap was set, and its 30 cap was DXVK's limiter, not GameNative's. The arithmetic needs a limiter that gates on a 120 Hz grid. GameNative's Gamescope path gates "on the real vblank grid" (PR #2327), but it takes its mode from the display's current refresh rate, and Android 15 and later hold game-category apps such as GameNative at 60 Hz unless the app asks for more [doc]. Whether GameNative asks was not read, and whether Samsung's firmware applies the default is untested ([report 02](02-fold-7-heat-power-and-samsung-limits.md)). AOSP has a Developer options switch, **Disable default frame rate for games** [doc]; it is not confirmed on Samsung's firmware. On the owner's phone the panel moved between about 30 and 120 Hz within one Banana Native session [F7], so read the mode with GameNative in front before trusting either column.

**"VSync Half".** The game picks Half on a fresh settings file [other: Thor]. In DXVK 2.4.1 Half means that each frame is submitted twice [doc: upstream source; GameNative's patched build was not read]. It is therefore half of whatever rate the presentation path runs at:

- Thor, GameNative 1.3.0, panel at 120 Hz: VSync Off gave 59.5 fps with a 16.8 ms median, which reads as a 60 Hz path, and Half gave 31.3 fps with median and p99 both at 33.4 ms [other].
- GameNative 1.4.x under Gamescope reports the panel's current refresh rate, so on a 120 Hz panel Half may give 60 [inferred from source].
- On Windows in 2015 it averaged 29 fps with dropped frames [other: Digital Foundry, read in a repost].

Nobody has read it on a Fold 7: do not rely on it.

**The adaptive ladder** [doc]. **Automatic FPS reduction** uses the user's cap, three quarters of it and half of it, with nothing under 20: 60 / 45 / 30, 40 / 30 / 20, 30 / 23. It steps down after 30 seconds in a row more than 3 fps under the current cap. It probes one rung up after 60 seconds of headroom, and a failed probe backs off for 300, 600 and then 1,200 seconds. It reads the frame rate, not the temperature. The rungs are where the game lands when it cannot hold the cap. From 30 the next rung is 23: under the floor and not a divisor of 120. From 40 the first rung is exactly 30; the second, 20, is a failure to count.

**Recommended start.** **FPS limiter** on with **Target FPS** 30 (in-session quick menu; exact path not verified) from the first minute; game **VSync** Off; **Automatic FPS reduction** off; the container's DXVK frame rate at 0; no `-frameLimit`, which counts vsync intervals [doc]. *Corrected 3 Dec 2026 (chain D17.8, D16.15; GameNative's `GraphicsTab.kt` and `XServerScreen.kt` at v1.4.1, `14c5905`):* there is no DXVK frame rate to set: 1.4.1's container tabs have no such field, and GameNative removes `DXVK_FRAME_RATE` and `VKD3D_FRAME_RATE` at launch anyway. The FPS limiter is on at 60 by default (`XServerScreen.kt` lines 321–335), so set 30 in each container [doc]. A GameNative-side limiter works whatever the game's settings file says [inferred], and DXVK's notes call external limiters smoother than its own [doc]. Android also has a no-root cap for game-category apps [doc]. It puts the package in a custom game mode, which the second command below undoes, and it works only for rates that divide the display's refresh rate [doc]. *Corrected 3 Dec 2026 ([Adreno 830 report](../adreno-830/README.md), section 5.2):* what AOSP's code shows is a top-priority 30 fps vote for the app's visible layers, which also stops Android's global touch boost; whether that caps a Vulkan app's frame rate or only sets the panel's rate is not shown. Check it with `adb shell dumpsys SurfaceFlinger | grep -A1 GameFrameRateOverrides`. It is untested on Samsung's firmware, which may ignore or override it, and two limiters give the lower rate:

```sh
adb shell cmd game set --fps 30 app.gamenative
adb shell cmd game reset app.gamenative    # undo
```

**The A/B that would settle it.** Same route and start temperature, 30 minutes each, frame generation off: (A) limiter 30, ladder off; (B) limiter 40 with **Automatic FPS reduction** on, only after confirming 120 Hz with GameNative in front (open question 4). A 40 cap makes more heat early in the session than 30 [inferred]. B wins if it passes the floor test of [report 07](07-proving-a-30-fps-floor.md) (frames over 37.5 ms at most 1% in every minute, or at most 5% overall and 10% in any minute) without a step to 20; a step from 40 to 30 keeps the floor. Log the steps with `adb logcat -s PowerTuner`.

## 5. Stack settings

"Xiaomi" is the Xiaomi 17T Pro (benchmark, single runs), "Thor" the AYN Thor (driving pass), "Odin 3" the fan-cooled AYN Odin 3, whose figures come from other games. "Container" is the game's container editor (the game's menu > **Edit container**; on the owner's phone variables went in its **Environment** tab [F7]).

| Setting | Where | Value | Measured effect and device | Evidence |
|---|---|---|---|---|
| ntsync (`PROTON_NO_NTSYNC`) | **Environment Variables** (*corrected 3 Dec 2026*, GameNative v1.4.1 (`14c5905`) `EnvironmentTab.kt` lines 50–96 and 99–181; chain S13.2: the game's menu › **Edit container** › **Environment** › **+**, then **Name** and **Value**) | unset | Set to 1: 18.7 against 49.9 fps, 62% lower (Xiaomi). It also disables a Wine patch that took a Unity game from 30-31 to 40-44 fps (Odin 3) | [other]; [8E] |
| Wine version | container | proton-11.0-2-arm64ec-13 | Whether this default build contains that Wine patch, merged on 20 November 2026, was not confirmed. *Corrected 3 Dec 2026 ([report 13, Wine and Proton, 03](../13-wine-proton/03-error-433-upstream-and-default-build.md), part B):* confirmed inside the package: the default is GameNative's 20261120 release, built from `63a4433`, and its `ntdll.so` contains the patch's switch `WINE_SEMAPHORE_RECYCLE`; F7 Wine 7014's does not | [doc] |
| **FEXCore Preset** | container | **Intermediate** | TSO on, Multiblock on; Performance and Extreme turn TSO off | [doc] |
| **TSO Mode** | container | on | Off: 57.1 against 52.5 fps, one run each, inside the 10% run spread, with one game exit in about ten runs (Thor); a crash after about 90 s (Xiaomi) | [other] |
| **Multiblock** | container | on | Off: 33.4 against 48.5 fps (Xiaomi) | [other] |
| **Use FEX code caches (experimental)** | app settings | off | On: about 8 fps slower (Xiaomi, GameNative 1.3.0) | [other] |
| **Processor Affinity** | container | all cores | A worker thread moved to the prime cores: 52.1 against 51.5 fps and +9 C in DOOM 2016; the main thread was not pinned (Odin 3). Game pinned by hand: 43.5 against 42.1 fps (Thor) | [8E]; [other] |
| **Graphics Driver Version** | container | **Turnip Gen8 V30**; A/B **V38**. *Corrected 3 Dec 2026 (chain C12.3, O12.2, O17.6):* the first A/B arm is a Banners-AIO Turnip of 24 Nov 2026 or later (imported; `TU_DEBUG=noconform,nolrz`); V38's A/B follows it | No measured comparison. V30 matches a build of 1 May 2026, older than upstream Adreno 830 enablement; V38 dates from 19 October 2026. *Corrected 3 Dec 2026 ([Adreno 830 report](../adreno-830/README.md), section 3.2):* V30 is StevenMXZ's build of 1 May (Mesa 26.2.0-devel) and its source already has the Adreno 830 entry, UBWC 5 and 6 and LRZ on. Against V38 it lacks the KGSL zero-timeout wait fix (Mesa MR 44838, 8 October) and bins concurrently by default; it also turns 128-wide waves on, as V38 does (chain L12.4, D12.21) | [inferred] |
| **DX Wrapper** version | container | DXVK **2.4.1-gplasync** | DXVK 3.x dropped the variable that the container's DXVK frame-rate field sets. *Corrected 3 Dec 2026 ([Adreno 830 report](../adreno-830/README.md), section 4.2):* the field reaches no DXVK version: GameNative removes `DXVK_FRAME_RATE` and `VKD3D_FRAME_RATE` before launch, the container's own included. *Corrected 3 Dec 2026 (chain D17.8, D17.3, D17.16, L14.13, C14.5; GameNative's `GraphicsTab.kt`, `DXVKHelper.java` and `XServerScreen.kt` at v1.4.1, `14c5905`, and `GraphicsTab.kt` at `f674209`):* there is no such field. The container tabs have no DXVK frame-rate field, no async or async-cache switch (both follow the DXVK version's name: `gplasync` turns both on) and no DXVK memory field (**Max Device Memory** is the graphics driver's setting, `WRAPPER_VMEM_MAX_SIZE`). So no container field caps DXVK: cap with GameNative's FPS limiter, which is on at 60 by default (set 30). DXVK's own limiter is reached only by typing `DXVK_CONFIG` = `dxgi.maxFrameRate=30` in the container's **Environment** tab, as a fallback, never with the limiter in the same test. An ARM64EC DXVK was about 4% slower (Thor) | [doc]; [other] |
| Screen size | container | 1280x720 | 1920x1080: 10% slower, 3.3 against 4 GB free, one of two sessions killed (Thor, 16 GB) | [other] |
| **In-Game Power Control** | power control panel | off | GPU held at top clock: +15% to +22% where the tool sets clocks (Thor; measured with TSO off by mistake, so possibly less like for like). On a Samsung phone it sends SDK levels with a timeout of 0 | [other]; [doc] |
| `WINE_SLEEP0_THROTTLE=100,50` | **Environment Variables** (*corrected 3 Dec 2026*, chain S13.2: the game's menu › **Edit container** › **Environment** › **+**, then **Name** and **Value**) | A/B | Render thread 64.0% to 42.8% of a core at a locked 60 fps in another game, one launch each on a test build; no temperature gain shown (Odin 3). That the default Wine build honours the variable is inferred, and whether GTA V's sleeping worker is a loop the throttle catches is not known. *Corrected 3 Dec 2026 ([report 13, Wine and Proton, 03](../13-wine-proton/03-error-433-upstream-and-default-build.md), part B):* the name `WINE_SLEEP0_THROTTLE` (PR #119) is inside GameNative's default package, its GitHub twin and F7 Wine 7014 (searched as text, not run); whether the `100,50` form is honoured is still not shown | [8E]; [inferred] |
| x86-64-process switch | container, master only. *Corrected 3 Dec 2026 ([GameNative 01](../gamenative/01-builds-and-versions.md), section 3; [GameNative 05](../gamenative/05-anti-cheat-mode.md), section 2):* it ships in v1.4.2-prerelease (tagged 2 Dec at `645da3f`) as the game's menu › **Edit container** › General › **Enable anti-cheat**; v1.4.1, still the newest stable release, does not have it. *Corrected 3 Dec 2026 ([GameNative 05](../gamenative/05-anti-cheat-mode.md), section 2; GameNative #2561):* the prerelease's APK, built from `f674209`, labels it **Enable Anti-Cheat** | off for Legacy | Turns NTSYNC off; unmeasured. *Corrected 3 Dec 2026 ([GameNative 05](../gamenative/05-anti-cheat-mode.md), section 3; chain D17.24):* only in builds from before #2555, such as `645da3f`; the prerelease's APK (`f674209`) keeps userspace ntsync on and turns esync and fsync off. The switch's cost is still unmeasured | [doc] |

Levers that cut CPU work at the same frame rate matter more for a floor than levers that raise the peak [inferred].

**A/B items that remain** [inferred]: the cap (section 4); **Turnip Gen8 V38** against V30, which may also reset the game's settings (section 6; *corrected 3 Dec 2026*, chain C12.3, O12.2, O17.6: only after the first driver A/B, V30 against a Banners-AIO Turnip of 24 Nov 2026 or later); `WINE_SLEEP0_THROTTLE`, read as temperature and long frames at the same cap; the sliders of section 6. Treat differences under 10% in the driving pass as noise. Drop the kit manifest's "sync" test: ntsync off cost 62% on the one phone that tried it. The long candidate list is in [notes/gtav-translation-stack.md](notes/gtav-translation-stack.md).

**Other PC games in GameNative.** The defaults, the limiter and ladder, ntsync, TSO, Multiblock, the DXVK budget bug and the telemetry caveats apply to any title; sizes differ per game. DX12 titles get VKD3D 2.14.1 by default, and V30 is older [inferred from dates] than a Turnip fix of 8 October 2026 that took a DX12 demo from 378 to 1,422 fps on an Adreno 750 (uncapped, X11) [other]. Whether V30 has the fault is not verified. DX11 was unaffected.

## 6. In-game settings

All costs are 2015 PC measurements or the Thor profile. Nobody has measured an in-game setting under translation on an Adreno 830. One user's benchmark runs on the Xiaomi found no gain from reflection, grass or population settings [other]; NVIDIA says the benchmark understates population cost, so judge on a driving route.

| # | Setting as the game shows it | Value | Removes; cost where measured | Evidence |
|---|---|---|---|---|
| 1 | **Extended Distance Scaling** | 0 | CPU and GPU; "largest performance impact" once traffic and grass are in view (NVIDIA) | [other] |
| 2 | **Population Density** | 50%, then lower | CPU first; a few fps in the benchmark, two to three times that in gameplay (NVIDIA) | [other] |
| 3 | **Distance Scaling** | 0-30% | CPU and GPU; no figure, and the PC guides disagree | [other] |
| 4 | **Shadow Quality** Normal, **Soft Shadows** Sharp, **Long Shadows** and **High Resolution Shadows** off | lowest | CPU and GPU; shadow maps were about 1,000 of 4,155 draw calls in one captured PC frame | [other] |
| 5 | **Reflection Quality** Normal, **Reflection MSAA** off | lowest | CPU and GPU; 650 draw calls for a water reflection in the same capture | [other] |
| 6 | **Grass Quality** | Normal | both, outside the city (NVIDIA) | [other] |
| 7 | **MSAA**, **Tessellation**, **Ambient Occlusion** off; **Post FX**, **Shader Quality** Normal; **Frame Scaling Mode** off | lowest | GPU only: heat, not floor | [inferred] |
| 8 | **Texture Quality** Normal, **Population Variety** low | lowest | memory only: variety has "no effect on performance", textures leave it "nearly identical" (NVIDIA) | [other] |
| 9 | **DirectX Version** | DirectX 11 | faster than 10 and 10.1 on PC (NVIDIA) | [other] |

Rows 1-5 are ranked by reasoning from the thread profile and the draw-call split, and the "CPU", "GPU" and "both" labels are the same reasoning: no source measures that split per setting [inferred]. **Normal** is the lowest level of the eight quality drop-downs, and **Tessellation** also has Off [doc], so "Normal preset" and "everything lowest" in the earlier reports differ only in the sliders and toggles. Full table: [notes/gtav-settings.md](notes/gtav-settings.md).

**File and launch options.** Legacy keeps `Documents\Rockstar Games\GTA V\settings.xml` in the container. Verified values are `Windowed` 2 (borderless), `ScreenWidth` 1280, `ScreenHeight` 720 and `VSync` 0 (Off) [other: Thor]. Options go in `commandline.txt` next to `GTA5.exe`, or in the container's exec arguments:

- `-nobattleye`, Rockstar's own switch for Story Mode without BattlEye: on the Thor the game ended as story mode loaded without it [other]. GameNative's own launch parameters do not contain it [doc].
- `-benchmark -benchmarkFrameTimes`: five scripted passes, then exit. Judge only the last, 117 s driving pass, and remove the line afterwards [other]. Nobody has used it on an 8 Elite device yet.
- `-ignoreDifferentVideoCard`: "Don't reset settings with a new card" in Rockstar's 2015 list; unconfirmed for the 2026 build [doc].

**Silent resets.** One user reports that GTA V rewrites `settings.xml` to 800x600 and VSync Half after every crash [report]. The game may also reset when the adapter name changes. GameNative passes the Vulkan driver's own device name, so a swap between Turnip and Qualcomm's driver can trigger it [inferred from source; untested]. Guard: open Settings > Graphics at the start of every session and after every driver change, and add `-ignoreDifferentVideoCard`.

## 7. Session survival

**DXVK memory budget.** GameNative's container setting does not reach DXVK. The app writes the value in a form that upstream DXVK's parser drops, and the fix (PR #2170) is still open [doc; the app's own DXVK builds were not read]. *Corrected 3 Dec 2026 (chain D17.16; GameNative's `GraphicsTab.kt`, `DXVKHelper.java` and `XServerScreen.kt` lines 7044–7046 at v1.4.1, `14c5905`):* the container has no DXVK memory setting. Its **Max Device Memory** (Edit container › Graphics) is the graphics driver's: above 0 it sets `WRAPPER_VMEM_MAX_SIZE`, which in the public wrapper source sets the reported size of the first memory heap, not DXVK's `dxgi.maxDeviceMemory`. GameNative's code can still write a DXVK memory value into `DXVK_CONFIG`, in the form DXVK drops, but no screen sets one [doc]. The working route is a container variable:

```
DXVK_CONFIG=dxgi.maxDeviceMemory=2048;dxgi.maxSharedMemory=2048
```

That is DXVK's own format, values in MB [doc]. A value typed in the container's **Environment** tab replaces GameNative's own, which is in a form DXVK cannot read anyway. GameNative's Optimize changes also store DXVK options in this variable: if a value is already there, add to it with ";" instead of replacing it [doc] (added 3 December 2026 from [the Adreno 830 report](../adreno-830/README.md), section 4).

The case behind it is narrow. On the Xiaomi 17T Pro GPU memory grew to 5.4 GB and the game died after about 8 minutes; with 1024, plus the author's wrapper patches, it held about 2.5 GB through two 45-minute benchmark soaks, and 512 and 2048 both failed [other]. The author ties the growth to textures that a Mali phone must decode, so it is not shown for Adreno, and DXVK calls the setting "not a hard cap" [doc]. Set it only if RAM use keeps climbing. Start with 2048, then try 1024 [inferred]: the Thor write-up used 2048, but in its graphics driver's own memory field, not in this variable. The right value for an Adreno 830 is unmeasured, and a low budget costs texture detail.

**Launcher memory burst.** In another app (DroidDeck 0.7.0) GTA V Legacy never got past the Rockstar launcher sign-in on a 12 GB AYN Thor: up to 8 helper processes held about 5.8 GB, and Android killed the session in 7 of 7 attempts. Closing other apps did not help [other]. In GameNative 1.3.0 on a 16 GB Thor, with an Epic copy started by the Rockstar launcher, nine helper processes held about 5 GB during play [other]. GameNative now uses a stand-in launcher; whether v1.4.1 avoids the helpers was not found.

**12 GB against 16 GB.** The owner's phone is the 16 GB model (MemTotal 15,103 MiB in its log of 1 December) [F7]. On 12 GB the sign-in stage is the likely failure point if the helpers run [inferred]. On a 16 GB Thor, 1280x720 left 4 GB free; 1920x1080 left 3.3 GB and one of two sessions was killed [other]. Android 17's per-app memory limiter is not part of the owner's Android 16 [F7]; it applies only after an Android 17 update the phone has not installed, and whether One UI 9 enables it is unknown. After such an update, `adb shell am memory-limiter status` prints "disabled" or the limits ([report 06](06-memory-and-platform-stability.md)).

**Child processes.** Keep Developer options > **Disable child process restrictions** on, and Developer options itself on: AOSP re-enables the restriction when the master switch goes off [doc; not confirmed on Samsung firmware].

**After any exit**, classify it before changing settings:

```sh
adb shell dumpsys activity exit-info app.gamenative
```

A low-memory kill reads `reason=3 (LOW_MEMORY)` [doc]. GameNative also writes a file per run in the container (`.gamenative/runs/<time>.json`) with frame-time percentiles and time to throttle [doc]. Whether the app can export it was not read.

## 8. The Enhanced edition

**Does it run.** The FEX wiki rates it "Unplayable" (last edited 18 May 2026): the game patches D3D12 function tables, which crashed ARM64EC builds of vkd3d-proton [doc]. That is out of date. vkd3d-proton PR #3217 (merged 19 August 2026, in v3.1) says "with this change, GTA5E is able to get in-game on ARM hosts" [doc: the author's own test, no device named]. GameNative offers **VKD3D 3.1** (PR #2343) but defaults to 2.14.1, which predates the game. The shipped build is the one its author labels x64; it runs under FEX, where the wiki's crash is not expected [inferred]. *Corrected 3 Dec 2026 (chain D15.37, D15.38, D15.39, L15.9):* the shipped build is the x64 one by its build recipe and version id [doc]: `build-wcp.yml` on GameNative's vkd3d-proton branch `gn-3.1` (`2f5cbf0`) packs `vkd3d-proton-3.1-gn1.wcp` from the x64 build, and the manifest's id is `3.1-gn1-0`. PR #3217's fix applies only under `#ifdef __arm64ec__` [doc], so the wiki's crash cannot occur with this build under FEX [inferred]. Only the hosted file's own header is unread (chain O15.2). Nobody has documented gameplay in GameNative: its author lists Enhanced as "wired but never run" (PR #2491) [doc], and the one user report (Retroid Pocket 6, Adreno 740, v1.4.0-prerelease, 25 October 2026) ends at "Please run GTA using Rockstar Games Launcher" [report]. That report predates the Rockstar helper changes of November 2026, so it does not show current behaviour.

The Fold7 telemetry row (67 sessions, 57% playable, median 108 FPS) [F7-other, uncontrolled] is not a gameplay rate. It read 148 FPS ten sessions earlier, and the same table shows 42-43 FPS medians on Mali-G57 and Adreno 619 phones, far below the game's stated minimum GPU, a GeForce GTX 1630 [vendor].

**What it costs.** On a Steam Deck at a 40 fps target, Legacy drew about 3 W of CPU power and Enhanced, at lower settings, 8-9 W [other: Steam Deck HQ, 4 March 2025; method not stated]. On a ROG Ally X any ray tracing gave under 30 fps [other: PC Gamer, 7 March 2025]. Legacy under translation was already CPU-bound where it was profiled, so a 30 fps floor in Enhanced is unproven and will not be easier [inferred]. The store lists 8 GB of RAM as the minimum [vendor]; its memory use in GameNative is not known.

**First test, in stages.**

1. Setup: stock ARM64EC container, DX wrapper version **VKD3D 3.1**, `-nobattleye` in the exec arguments (untested for Enhanced), LSFG off, **FPS limiter** off for the cold reading. Check that **DX Wrapper** reads VKD3D: the app switches a DX12 Steam game to it after a lookup that can time out [doc]. In the game: **Enable Ray Tracing** off, lowest quality steps, **Frame Scaling** and frame generation off, **VSync** Off, **Frame Limit** off (its values were not found) [doc: setting names from PCGamingWiki].
2. Start, at most three launches. A launcher or activation message has no user-side fix on record: stop. For a D3D12 error, compare one launch on VKD3D 2.14.1. Only then consider the master-only x86-64 switch or an x86-64 Proton under Box64; both are unmeasured and should cost more CPU [inferred]. *Corrected 3 Dec 2026 ([GameNative 01](../gamenative/01-builds-and-versions.md), section 3):* the switch is no longer master-only: it ships in v1.4.2-prerelease (tagged 2 Dec at `645da3f`), not in v1.4.1. The switch is shown as **Enable anti-cheat**, warns that the account could be banned, needs Proton 11.0-3 and turns NTSYNC off [doc]. *Corrected 3 Dec 2026 ([GameNative 05](../gamenative/05-anti-cheat-mode.md), section 2; GameNative #2561):* in the APK built from `f674209` it is shown as **Enable Anti-Cheat**. *Corrected 3 Dec 2026 (chain D17.24, D16.46):* NTSYNC off only in builds from before #2555, such as `645da3f`; the prerelease's APK, built on 3 Dec from `f674209`, keeps userspace ntsync on in this mode. The one record of the Box64 route, Legacy on GameNative 1.3.0, stopped at the Rockstar launcher [other].
3. Cold rate: five minutes of city driving after the prologue, uncapped. An uncapped run heats the phone more than any capped run, so keep it short [inferred]. Repeat once on **Turnip Gen8 V38** (section 5). *Corrected 3 Dec 2026 (chain C12.3, O12.1, O12.2, O17.6):* not on V38. The first start and this reading stay on V30, the set-up the probe passed on; other drivers are probed before the first start, and the one driver A/B after it is V30 against a Banners-AIO Turnip of 24 Nov 2026 or later, capped, from cool starts ([Turnip test plan](../turnip-adreno830/06-test-plan.md), section 2). V38's own A/B follows it.
4. Floor, only if city driving reaches about 43 fps (30 / 0.7, section 3) [inferred]: limiter at 30, 25-30 minutes, the floor test of [report 07](07-proving-a-30-fps-floor.md). The 43 is a rough stop rule: its ratio comes from Legacy on a Dimensity phone, not from Enhanced or an Adreno 830.

Stop and keep pursuing the Legacy key after a launcher failure, a cold city rate under about 43 fps, or two crashes or kills in one session. Detail: [notes/gap-gtav-enhanced.md](notes/gap-gtav-enhanced.md).

## 9. Frame generation and scaling in brief

LSFG-VK needs the user's own copy of Lossless Scaling and adds displayed frames only. Since v1.4.1 the cap stays active with it, so a 30 cap at x2 shows 60 on a 120 Hz panel [inferred from the rule in PR #2484]. Its cost in GameNative on an Adreno 830 is unmeasured; in Banana Native the same generator cost about 3 game fps in one case (22 to 18.7) on an Adreno 740 [other]. GameNative's counter under Gamescope includes generated frames [doc]. Keep it off while proving a floor.

Under Gamescope the game renders at the container resolution and the compositor scales to the panel (**Scaling Filter**: FSR, NIS, SGSR and others) [doc]. For GTA V that is a heat lever. [Report 05](05-frame-pacing-frame-generation-upscaling.md) has the detail.

## What changes against the earlier reports

"Earlier report NN" is a file in the parent folder.

| Earlier statement | Where it was made | What holds now | Evidence |
|---|---|---|---|
| "VSync Half locks 30 fps" | earlier reports [01](../01-windows-pc-games-on-galaxy-z-fold-7.md), [02](../02-cutting-edge-fixes-build-vs-use-roadmap.md), [08](../08-claude-build-plan-fold7-runtime-layer.md); [kit manifest](../../kit/manifests/gtav-legacy.json) | Half of the rate the presentation path runs at: 31.3 fps on the Thor, possibly 60 under Gamescope at 120 Hz | [other]; [inferred] |
| Cap 40 with the adaptive ladder as the default | earlier report 08; kit manifest and README | Start at 30 with the ladder off; 40 is an experiment | [other] |
| "GameNative has an adaptive cap" | earlier report [11](../11-claude-fact-check-of-gemini-f7rk-unified.md) | It starts off on a Fold 7, and from a 30 cap its next rung is 23 | [doc] |
| "40-50 fps bursts, 30-40 sustained"; "30 steady, 40 early" | [corrections log](../../README.md) row 1; earlier reports 01, 02, 08, 11; kit | Neither was measured; a 30 cap is a guess to test and nothing supports 40 | [inferred] |
| Population variety and texture quality as frame-rate levers | earlier report 01 | Memory settings | [other] |
| "Declare the Samsung library or the SDK fails silently" | earlier report 11; kit patch 0002 | The Standard APK targets SDK 28 and needs no declaration; the SDK is doubtful for other reasons (report 02) | [doc] |
| "Keep GameNative's FEX caches local-only" | earlier report 11 | No local-only mode: the cache is off whenever the upload is off, and one test found it slower | [doc]; [other] |
| Enhanced "may be the edition that can start"; the FEX wiki says it cannot in ARM64EC | kit notes; first pass of this study | The wiki is out of date; no launch of Enhanced is recorded, and nobody has shown gameplay in GameNative | [doc] |
| GameNative "needs" PR #2520 on Android 17 | earlier reports 08, 11; kit manifest | The owner's phone runs Android 16, so the crash cannot reach it before an update, and on Android 17 it was reproduced only on a later base than the Fold 7's firmware ([report 06](06-memory-and-platform-stability.md)); v1.4.1 started the game on the owner's phone (driver not recorded) | [doc]; [F7] |
| The owner's phone runs Android 17 / One UI 9 | earlier reports [08](../08-claude-build-plan-fold7-runtime-layer.md), 11; [the kit's activation report](../../kit/gamenative/upstream-report-gta5-activation.md) | Its own logs say Android 16 (SDK 36), Qualcomm driver 512.800.39 (0x80320027) of April 2025, and 16 GB; One UI 9 exists for the model and is not installed, and updates are one-way ([research 12](../12-fold7-heat-fix/README.md)) | [F7] |
| esync against ntsync, and core pinning, as A/B items | earlier reports 02, 11; kit manifest ("sync" test) | ntsync off cost 62% on one phone. *Corrected 3 Dec 2026 (chain D7.7, D13.56):* that run fell back to the wineserver, not to esync: GameNative's Proton 11.0-2 and 11.0-3 have no esync code, so esync against ntsync cannot be tried on them and is unmeasured. Moving one worker thread to the prime cores gave no gain and +9 C on an 8 Elite handheld, in a run that did not pin a main thread | [other]; [8E] |
| Turnip Gen8 V38 and DXVK 3.1.1 as the shipped defaults | earlier reports 02, [03](../03-running-recompiled-ports-and-open-questions.md), 08 | Turnip Gen8 V30 and DXVK 2.4.1-gplasync | [doc] |
| Pass rule (1% low at least half the median) and a default target of 40 | kit | Too loose for a floor: use report 07's test. Since 2 December 2026 the kit's `bench` applies it and the GTA V manifest's cap is 30 | [inferred]; kit code [doc] |

The claim-by-claim record is in [report 08](08-claims-ledger.md); the ledger of the earlier reports is [notes/prior-gtav.md](notes/prior-gtav.md).

## Open questions and what would settle them

1. **Does the Legacy copy activate?** Steam's answer to a repeated key request or a support ticket. A start through Steam on a PC is no known fix (corrected 3 Dec 2026): the one report, on a Windows 11 PC, was cleared only by redeeming the key ([chain link 8](../../chain/08-gta-v-on-the-phone.md), L8.10).
2. **What is the Fold 7's cold uncapped city rate, and is it CPU-bound?** One five-minute run with the limiter off, the HUD showing CPU usage, GPU usage and **Limiting factor**, and clocks logged over adb.
3. **Does 30 hold for 30 minutes, and does 40 with the ladder pace better?** The A/B of section 4.
4. **What does VSync Half give under Gamescope here, and is the panel at 120 Hz with GameNative in front?** One minute on Half with the limiter off; `adb shell getprop ro.surface_flinger.game_default_frame_rate_override`; a frame-time histogram at a 40 cap (report 07).
5. **Does GPU memory grow on Adreno without a budget, and does the stand-in start the Social Club helpers?** RAM use through sign-in and a 30-minute session, then `exit-info`, on the owner's 16 GB phone; a 12 GB phone is the harder case.
6. **How much do the population and distance sliders move the floor under translation?** The driving pass and a city route at 0, 50 and 100%.
7. **Is V38 faster than V30 in DX11, and does the swap reset the settings?** Three driving passes per driver; compare the Graphics menu before and after.
8. **Does Enhanced reach gameplay?** The staged test of section 8.

## Sources

Read on 2 December 2026 unless a date is given.

**GameNative**
- Releases and commits: https://github.com/utkarshdalal/GameNative/releases.atom ; https://github.com/utkarshdalal/GameNative/releases/tag/v1.4.1 (25 Nov 2026) ; https://github.com/utkarshdalal/GameNative/commits/master.atom
- Pull requests: https://github.com/utkarshdalal/GameNative/pull/2552 (2 Dec 2026) ; https://github.com/utkarshdalal/GameNative/pull/2548 (1 Dec 2026) ; https://github.com/utkarshdalal/GameNative/pull/2520 (27 Nov 2026) ; https://github.com/utkarshdalal/GameNative/pull/2519 (26 Nov 2026) ; https://github.com/utkarshdalal/GameNative/pull/2491 (23 Nov 2026) ; https://github.com/utkarshdalal/GameNative/pull/2484 (22 Nov 2026) ; https://github.com/utkarshdalal/GameNative/pull/2343 (4 Nov 2026) ; https://github.com/utkarshdalal/GameNative/pull/2327 (3 Nov 2026) ; https://github.com/utkarshdalal/GameNative/pull/2170 (opened 17 Oct 2026, open)
- Discussions: Xiaomi 17T Pro write-up https://github.com/utkarshdalal/GameNative/discussions/2173 (17 Oct 2026) ; Enhanced on a Retroid Pocket 6 https://github.com/utkarshdalal/GameNative/discussions/2253 (25 Oct 2026) ; Motorola Edge 50 Pro https://github.com/utkarshdalal/GameNative/discussions/2529 (29 Nov 2026)
- Source on master: https://raw.githubusercontent.com/utkarshdalal/GameNative/master/app/src/main/java/app/gamenative/utils/ContainerUtils.kt ; https://raw.githubusercontent.com/utkarshdalal/GameNative/master/app/src/main/java/com/winlator/container/Container.java ; https://raw.githubusercontent.com/utkarshdalal/GameNative/master/app/src/main/java/com/winlator/core/DefaultVersion.java ; https://raw.githubusercontent.com/utkarshdalal/GameNative/master/app/src/main/java/com/winlator/core/DXVKHelper.java ; https://raw.githubusercontent.com/utkarshdalal/GameNative/master/app/src/main/java/com/winlator/fexcore/FEXCorePresetManager.java ; https://raw.githubusercontent.com/utkarshdalal/GameNative/master/app/src/main/java/app/gamenative/PrefManager.kt ; https://raw.githubusercontent.com/utkarshdalal/GameNative/master/app/src/main/java/app/gamenative/powercontrol/autotuning/AdaptiveFpsCap.kt ; https://raw.githubusercontent.com/utkarshdalal/GameNative/master/app/src/main/java/app/gamenative/powercontrol/AdaptiveFpsCapController.kt ; https://raw.githubusercontent.com/utkarshdalal/GameNative/master/app/src/main/java/app/gamenative/powercontrol/autotuning/DeviceGate.kt ; https://raw.githubusercontent.com/utkarshdalal/GameNative/master/app/src/main/java/app/gamenative/powercontrol/PowerManager.kt ; https://raw.githubusercontent.com/utkarshdalal/GameNative/master/app/src/main/java/app/gamenative/powercontrol/drivers/SamsungPerformanceDriver.kt ; https://raw.githubusercontent.com/utkarshdalal/GameNative/master/app/src/main/java/app/gamenative/ui/screen/xserver/XServerScreen.kt ; https://raw.githubusercontent.com/utkarshdalal/GameNative/master/app/src/main/java/app/gamenative/utils/SessionReport.kt ; https://raw.githubusercontent.com/utkarshdalal/GameNative/master/app/src/main/res/values/strings.xml ; https://raw.githubusercontent.com/utkarshdalal/GameNative/master/app/src/main/AndroidManifest.xml ; https://raw.githubusercontent.com/utkarshdalal/GameNative/master/manifest.json
- Frame counter, on master: https://raw.githubusercontent.com/utkarshdalal/GameNative/master/app/src/main/java/com/winlator/widget/FrameRating.java ; https://raw.githubusercontent.com/utkarshdalal/GameNative/master/app/src/main/java/app/gamenative/display/GameNativeDrm.kt
- Gamescope renderer and its scalers: https://github.com/utkarshdalal/GameNative/pull/2220 (22 Oct 2026)
- Source at tag v1.4.1 (25 Nov 2026) and build workflows: https://raw.githubusercontent.com/utkarshdalal/GameNative/v1.4.1/app/src/main/java/app/gamenative/ui/screen/xserver/XServerScreen.kt ; https://raw.githubusercontent.com/utkarshdalal/GameNative/v1.4.1/.github/workflows/tagged-release.yml ; https://raw.githubusercontent.com/utkarshdalal/GameNative/master/.github/workflows/app-release-signed.yml
- Compatibility database (snapshot of 1 Dec 2026): https://gamenative.app/will-it-run/ ; https://gamenative.app/will-it-run/samsung-galaxy-z-fold7/ ; https://gamenative.app/will-it-run/game/grand-theft-auto-v-legacy/ ; https://gamenative.app/will-it-run/game/grand-theft-auto-v-legacy/samsung-galaxy-z-fold7/ ; https://gamenative.app/will-it-run/game/grand-theft-auto-v-enhanced/

**GTA V measurements**
- tarikbc/gtav-android, AYN Thor (10 Oct 2026): https://github.com/tarikbc/gtav-android ; https://raw.githubusercontent.com/tarikbc/gtav-android/main/docs/how-it-works/PERFORMANCE.md ; https://raw.githubusercontent.com/tarikbc/gtav-android/main/docs/guides/TESTING.md
- Xiaomi 17T Pro, fork release notes (17 Oct 2026): https://github.com/JuliusPinsker/GameNative/releases/tag/gta5-mali-g1-v1
- Tom's Hardware (21 Feb 2026): https://www.tomshardware.com/video-games/pc-gaming/youtuber-successfully-runs-several-pc-games-on-snapdragon-8-elite-android-device-with-16gb-ram-the-witcher-3-spider-man-miles-morales-and-cyberpunk-2077-playable-at-720p
- DroidDeck issue #2471 (11 Nov 2026): https://github.com/Droid-Deck/DroidDeck/issues/2471

**Translation stack**
- GameNative/proton-wine: https://github.com/GameNative/proton-wine/pull/142 (merged 20 Nov 2026) ; https://github.com/GameNative/proton-wine/pull/143 (closed 20 Nov 2026) ; https://github.com/GameNative/proton-wine/pull/121 (opened 8 Nov 2026)
- DXVK: https://github.com/doitsujin/dxvk/releases/tag/v3.0 (25 Jun 2026) ; https://raw.githubusercontent.com/doitsujin/dxvk/v2.4.1/src/d3d11/d3d11_swapchain.cpp ; https://raw.githubusercontent.com/doitsujin/dxvk/v2.4.1/src/dxvk/dxvk_presenter.cpp ; https://raw.githubusercontent.com/doitsujin/dxvk/v2.4.1/src/dxgi/dxgi_adapter.cpp ; https://raw.githubusercontent.com/doitsujin/dxvk/master/src/util/config/config.cpp ; https://raw.githubusercontent.com/doitsujin/dxvk/master/dxvk.conf
- Turnip: https://github.com/StevenMXZ/Adreno-Tools-Drivers/releases/tag/gen_8_v30 (1 May 2026) ; https://github.com/StevenMXZ/Adreno-Tools-Drivers/releases/tag/v27.0.0-R1 (19 Oct 2026) ; https://docs.mesa3d.org/relnotes/26.1.0.html (6 May 2026) ; https://raw.githubusercontent.com/The412Banner/Banners-Turnip/A8xx/docs/KGSL_ZERO_TIMEOUT_POLL.md (report of 29 Sep 2026; fix of 8 Oct 2026)
- Enhanced: https://wiki.fex-emu.com/index.php/Grand_Theft_Auto_V_Enhanced (last edited 18 May 2026) ; https://github.com/HansKristian-Work/vkd3d-proton/pull/3217 (merged 19 Aug 2026)

**Game settings**
- NVIDIA guide (2015): https://www.nvidia.com/en-us/geforce/news/grand-theft-auto-v-pc-graphics-and-performance-guide/
- GamersNexus guide (2015): https://gamersnexus.net/game-bench/1909-gta-v-graphics-optimization-guide
- ASUS ROG guide (9 Jun 2023): https://rog.asus.com/articles/rog-ally/grand-theft-auto-v-on-the-rog-ally-performance-guide--best-settings/
- Adrian Courrèges, frame capture (2 Nov 2015): https://www.adriancourreges.com/blog/2015/11/02/gta-v-graphics-study/
- Digital Foundry Face-Off of 21 Apr 2015, read in a repost: https://gamrconnect.vgchartz.com/thread/201720/face-off-grand-theft-auto-5-on-pc/
- Rockstar's launch options, copy of 14 Apr 2015: https://wccftech.com/gta-pc-bugs-fixes-command-line-arguments/
- PCGamingWiki: https://www.pcgamingwiki.com/wiki/Grand_Theft_Auto_V (27 Nov 2026) ; https://www.pcgamingwiki.com/wiki/Grand_Theft_Auto_V_Enhanced (20 Nov 2026)
- Steam Deck HQ (4 Mar 2025): https://steamdeckhq.com/news/grand-theft-auto-v-legacy-vs-enhanced/
- PC Gamer (7 Mar 2025): https://www.pcgamer.com/hardware/gta-5-enhanced-performance-analysis-forget-max-settings-my-advice-is-to-enable-very-high-rt-and-enjoy-the-show/
- Steam store, Enhanced requirements: https://store.steampowered.com/api/appdetails?appids=3240220&l=english

**Android**
- Frame-rate cap and the 60 Hz game default: https://developer.android.com/games/optimize/adpf/gamemode/fps-throttling ; https://android.googlesource.com/platform/frameworks/base/+/refs/heads/main/services/core/java/com/android/server/app/GameManagerShellCommand.java ; https://source.android.com/docs/core/graphics/frame-pacing ; https://developer.android.com/games/optimize/display-refresh-rate-change ; https://android.googlesource.com/platform/frameworks/native/+/refs/heads/main/services/surfaceflinger/sysprop/SurfaceFlingerProperties.sysprop
- Child-process switch: https://android.googlesource.com/platform/packages/apps/Settings/+/refs/heads/main/src/com/android/settings/development/PhantomProcessPreferenceController.java
- Vendor libraries and target SDK: https://developer.android.com/guide/topics/manifest/uses-native-library-element

**Frame generation cost and exit reasons** (Banana Native: this address is the project's own home; look-alike copies exist and are not release channels)
- Frame generation cost: https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/raw/branch/android/docs/reference/frame-rate.md (entry of 17 Nov 2026)
- How a low-memory kill reads in `exit-info`: https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/raw/branch/android/docs/reference/memory.md

**Repository files**
- [kit/gamenative/README.md](../../kit/gamenative/README.md), [kit/gamenative/upstream-report-gta5-activation.md](../../kit/gamenative/upstream-report-gta5-activation.md), [kit/wine/README.md](../../kit/wine/README.md), [kit/manifests/gtav-legacy.json](../../kit/manifests/gtav-legacy.json) (30 Nov and 1 Dec 2026)
- The owner's Fold 7 logs (Banana Native, 1 Dec 2026; Android version, driver, RAM and panel rate): [research/12-fold7-heat-fix/README.md](../12-fold7-heat-fix/README.md), [01-log-analysis.md](../12-fold7-heat-fix/01-log-analysis.md), [the 23:30 log](../12-fold7-heat-fix/logs/2026-12-01-233021-fold7-oot-banana-f7.log)
- Researchers' notes: [gtav-gamenative-state](notes/gtav-gamenative-state.md), [gtav-measurements](notes/gtav-measurements.md), [gtav-settings](notes/gtav-settings.md), [gtav-translation-stack](notes/gtav-translation-stack.md), [gap-gtav-enhanced](notes/gap-gtav-enhanced.md), [cross-pacing-measurement](notes/cross-pacing-measurement.md), [cross-memory-stability](notes/cross-memory-stability.md), [cross-framegen-upscaling](notes/cross-framegen-upscaling.md); their fact-check files are listed in [notes/verification/README.md](notes/verification/README.md)
