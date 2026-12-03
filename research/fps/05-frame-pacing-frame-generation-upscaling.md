# FPS research 05: Frame pacing, where to cap, and what frame generation and upscaling can and cannot do

> *Corrected 3 Dec 2026:* 6 statements below were overturned by later work; each is marked where it stands.

> Compiled on 2 December 2026 for a Samsung Galaxy Z Fold 7, SM-F966U1 (Snapdragon 8 Elite for Galaxy, Adreno 830, no root, bare phone). The owner's phone runs Android 16 (SDK 36) by its own logs; One UI 9 / Android 17 exists for the model and is not installed. It covers how a capped frame rate behaves on this phone, where to set the cap for GTA V in GameNative and for Ocarina of Time in Banana Native, adaptive caps, frame generation, upscaling, and what each frame counter counts. On a Fold 7 only two things were measured: one uncontrolled telemetry row, and the owner's own Banana Native logs of 1 December 2026, all started hot. Labels: **[F7]** measured on a Fold 7 · **[8E]** measured on another Snapdragon 8 Elite / Adreno 830 device · **[other]** other hardware · **[doc]** source, release notes, wiki or platform documentation · **[vendor]** vendor statement · **[report]** user report · **[inferred]** reasoning from sourced facts · **[lead]** unverified lead.

## Bottom line

- **A capped game shows whole refreshes, not "28 fps".** A missed refresh costs 41.7 ms at a 30 cap in GameNative on a 120 Hz panel and 33.3 ms at a 40 cap [inferred]. In Banana Native frames that stay late move the frame step to 20 fps, 50 ms each, and it tends to stay there [doc]. Averages hide it: 5% of frames at 50 ms still average 29.3 fps [inferred]. Judge a floor by late frames ([report 07](07-proving-a-30-fps-floor.md)).
- **Read the refresh mode first.** Android 15 and later default game apps to 60 Hz, Samsung has its own setting, and heat can force 60 Hz [doc] [report]. A 30 cap paces evenly at 60 and at 120 Hz; 40 only at 120 Hz [inferred]. Nobody has read the mode of a Fold 7 under GameNative. Under Banana Native the owner's panel went between about 30 and 120 Hz within one session [F7].
- **GTA V:** GameNative's **FPS limiter** at **30** (it is on at 60 by default), in-game **VSync** Off, **Automatic FPS reduction** off, on v1.4.1 [doc]. VSync Half is not a 30 fps lock: it is unmeasured on a Fold 7, so do not rely on it [other] [inferred]. Limiter 40 with the ladder (40 / 30 / 20) is an experiment for a confirmed 120 Hz panel: the one measured comparison on a phone found 40 worse than 30 [other]. [Report 04](04-gta-v-in-gamenative.md) has the settings around the cap.
- **Ocarina:** Banana Native's **Frame rate cap** at **30** in interiors and light scenes and **20** before open areas, or 30 there only where a run shows it holds (the default is 60). The real rates are 60, 30 and 20; 45 and 40 run at 30 [doc]. There is no heat-driven cap and nothing between 30 and 20.
- **Outside caps, untested on Samsung's firmware:** `adb shell cmd game set --fps 30 <package>` [doc] and Samsung's per-game FPS [vendor]. *Corrected 3 Dec 2026 ([Adreno 830 report](../adreno-830/README.md), section 5.2):* the first is a top-priority frame-rate vote for the app's visible layers; the code read does not show whether it caps a Vulkan app's frame rate or only sets the panel's rate, and it applies only to game-category apps. Use one limiter at a time.
- **Frame generation adds displayed frames only.** It costs 1.75 to 2.5 ms of GPU time per game frame at 2x on an Adreno 740, about 3 game fps in one measured case, and one game frame of delay [other] [doc]. In Ocarina it can turn a marginal 30 into 20 [inferred]. Keep it off while proving a floor.
- **Resolution:** Ocarina's presets are worth 9 to 13% of GPU time on an Adreno 840, and Performance, the fastest a player can pick, is already the default [other]; pixels mattered more once a bare phone's GPU clock was capped [8E]. In GTA V 1080p cost 10% against 720p on the one profiled device [other]: stay at 1280x720.
- **Counting:** SurfaceFlinger, the kit and GameNative's counter under Gamescope count generated frames; Banana Native's overlay shows game and presented rates apart [doc].

## 1. What a capped 30 looks like on this phone

A limiter on the display's refresh grid shows every frame for a whole number of refreshes. A frame is on time, or it is at least one refresh late.

| Limiter and state | Frame on time | One refresh late | Evidence |
|---|---|---|---|
| GameNative, panel at 120 Hz, cap 30 | 4 refreshes, 33.3 ms | 5 refreshes, 41.7 ms (a 24 fps frame) | [inferred]; the gate works on the vblank grid [doc] |
| Same, cap 40 | 3 refreshes, 25.0 ms | 4 refreshes, 33.3 ms (still a 30 fps frame) | [inferred] |
| Banana Native frame step, cap 30 | 2 vsyncs of 1/60 s, 33.3 ms | 3 vsyncs, 50.0 ms (20 fps) | [doc] |

The Banana Native row counts vsyncs of 1/60 s. A single late frame waits for the panel's next refresh: at worst 8.3 ms more at 120 Hz, 16.7 ms at 60 Hz and 33.3 ms at 30 Hz [inferred] ([the F7 build's notes](../../banana/research/2026-12-02-build3/README.md)). On the owner's phone the panel moved between about 30 and 120 Hz within one session [F7].

In Banana Native a miss is seldom one frame. A frame is late when it runs more than 1.7 ms past its hold. Three late frames in a row raise the hold if the last 30 frames, without the longest, are late on average too [doc]. Scaled to the 30 fps hold, frames that steadily cost more than about 34.3 to 35.0 ms are shown at 20 fps, 50 ms each; the project gives no number for this hold [inferred]. The step returns to 30 only when the cost stays within about 31.7 ms for 30 frames, a rule marked as not yet run on Android [doc]. [Report 03](03-ocarina-of-time-in-banana-native.md) covers the switches around this rule.

Under a cap the average can only fall, and it falls slowly [inferred] (arithmetic):

| Late frames at a 30 cap | Average if a late frame is 41.7 ms | Average if a late frame is 50 ms |
|---|---|---|
| 1% | 29.9 fps | 29.9 fps |
| 5% | 29.6 fps | 29.3 fps |
| 10% | 29.3 fps | 28.6 fps |
| 25% | 28.2 fps | 26.7 fps |

One measured case shows the trap. On a Xiaomi 17T Pro (Dimensity 9500, cooling not stated; GTA V Legacy, 15-minute city route, one run per setting, 17 October 2026) a 40 cap averaged 32.2 fps with 23.7 frames over 50 ms per 1,000; a 30 cap averaged 29.5 fps with 2.8 [other]. The higher average carried eight times the long frames.

## 2. Refresh rate: which mode the panel is really in

The Fold 7's panels are 120 Hz LTPO, and **Motion smoothness** Standard holds them at 60 Hz [report]. No published mode list for the Fold 7 was found; the owner's own logs show the panel at about 30 and about 120 Hz [F7]. Three things can put a game on a 60 Hz grid:

| What | Detail | Evidence |
|---|---|---|
| Android's default for games | Android 15 and later hold game-category apps at 60 Hz unless the app requests more. The Developer options switch is **Disable default frame rate for games**. Whether Samsung ships the mechanism is not documented | [doc]; untested on Samsung's firmware |
| Samsung's game settings | **Gaming motion smoothness** (60 or 120 Hz) in Game Booster since One UI 7; its state on later One UI versions is unconfirmed. For one user a per-game FPS of 60 also locked the refresh rate to 60 Hz (One UI 7 beta, Galaxy S23) | [report] |
| Heat and power saving | The system "might still limit the refresh rate to 60Hz due to factors like power saving mode or thermal throttling" | [doc] |

- **GameNative** declares the game category, so the default can apply; whether it requests a rate itself was not read. Its limiter ceiling and its Gamescope session mode come from the rate the display is in now, "not the fastest it supports" [doc]. In a 60 Hz session a miss at a 30 cap is a 50 ms frame, and VSync Half would be 30 [inferred].
- **Banana Native** declares the category too, but gives its window the game's own rate, so the default does not apply [doc] [inferred]. On an Honor phone (Adreno 840) the panel followed that request down to 30 Hz [other]. On the owner's Fold 7, at a request for 30, the panel went between about 30 and 120 Hz within one session; in another it went from 30 to about 120 Hz within a second with a controller connected and the on-screen controls hidden, so touch is not the only cause [F7]. Why is not known.
- **The F7 build in this repository** ([banana/README.md](../../banana/README.md), patch 0010) reads the panel's rate live in gameplay and adds two opt-in A/B switches [doc]. `DM_VK_FRAME_RATE_COMPAT=1` gives the window's rate as Android's value for game content instead of a fixed source rate, from the next rate change, so set it before the start. `DM_VK_FRAME_RATE_TOUCH=0` turns the window's touch frame-rate boost off (Android 15 and later, at a restart). Both are off by default: a lower panel rate saves an estimated 0.1-0.3 W, unmeasured on a Fold 7, while a frame that misses its slot waits longer for the next refresh [inferred]. No log from the build with them has come yet.

| Cap | Panel at 120 Hz | Panel at 60 Hz | Verdict |
|---|---|---|---|
| 30 | 4 refreshes | 2 refreshes | even in every state |
| 40 (and 24) | 3 (and 5) refreshes | uneven: 40 alternates 16.7 and 33.3 ms | only at a confirmed 120 Hz |
| 20 | 6 refreshes | 3 refreshes | even in both, and under the floor |
| 45, 23 | uneven | uneven | avoid; both are rungs of GameNative's official ladder |

[inferred] (arithmetic). A whole divisor is necessary, not sufficient: the limiter must also be aligned to the refresh.

Read the mode with the game in front, cold and again after 20 minutes:

```sh
# modes the display offers (the kit's doctor runs this)
adb shell dumpsys display | grep -E -m 40 'mSupportedModes|refreshRate|fps='
# Android's game default: 60 if unset in AOSP
adb shell getprop ro.surface_flinger.game_default_frame_rate_override
# first line = refresh period in ns: about 8.33 million is 120 Hz, 16.67 million is 60 Hz
adb shell dumpsys SurfaceFlinger --latency "<layer>" | head -1
```

The kit's bench makes the third read on every poll and warns when the rate is not 120 Hz. GameNative clamps its limiter to the rate it detected (its strings include `Max: N Hz`); Banana Native's `[vk] pace` log line prints the window's rate and the panel's refresh [doc]. In v0.3.54 that panel value is read only at a new swapchain and for 300 presents after a rate change unless frame generation is on, so it can be stale (two of the owner's logs repeat 120.04 Hz to the end); the F7 build reads it every 240 presents and logs `[vk] display refresh` lines [doc].

## 3. Where to cap, per stack

| Limiter (as the app shows it) | Where it is | What it does | Evidence | Use |
|---|---|---|---|---|
| **FPS limiter**, **Target FPS** (GameNative) | In-session quick menu | On at 60 by default. Under Gamescope it is a gate at swapchain acquire in GameNative's Vulkan shim, timed on the display's real vblank grid. On X11 it delays the Present extension's idle notification | [doc] source and pull requests #2327, #2336, #2484. v1.4.0 has the gate and its fix; until v1.4.1 the cap was dropped while frame generation was armed. No measurement on an Adreno 830 | **Yes: 30**, on v1.4.1 |
| **VSync** Off / On / Half (GTA V) | Game graphics menu; `VSync` in settings.xml (0 = Off) | Under DXVK 2.4.1 a sync interval of 2 presents each frame twice, and after a fullscreen mode change it also limits the rate to the mode's refresh rate divided by 2 | [doc] DXVK source (GameNative's patched build was not read). AYN Thor (Adreno 740 handheld), GameNative 1.3.0, 10 October 2026: Half 31.3 fps (median and p99 33.4 ms); Off 59.5 fps with the panel at 120 Hz, so the presented cadence was 60 Hz [other]. Under Gamescope in 1.4.x Half may be 60 [inferred]. The game picks Half by itself [other: Thor] and rewrites settings.xml to 800x600 and Half after a crash [report] | **Off.** Check settings.xml before each session |
| DXVK's limiter | Container's DXVK frame-rate value (sent as `DXVK_FRAME_RATE`), or `dxgi.maxFrameRate=N` in a `DXVK_CONFIG` container variable | DXVK's own limiter. The container value works on DXVK 2.x only: DXVK 3.0 (25 June 2026) removed `DXVK_FRAME_RATE`, kept `dxvk.maxFrameRate` and advises external limiters as usually smoother. *Corrected 3 Dec 2026 ([Adreno 830 report](../adreno-830/README.md), section 4.2):* the container value reaches no DXVK version: GameNative removes `DXVK_FRAME_RATE` and `VKD3D_FRAME_RATE` from the environment before launch, the container's own included. Only the `DXVK_CONFIG` route is left; a typed value replaces GameNative's own, so if Optimize already wrote one, add to it with ";". *Corrected 3 Dec 2026 (chain D17.8; GameNative's code at v1.4.1, `14c5905`, and at `f674209`):* nor is there a container value to set: no container screen has a DXVK frame-rate field, and the stored `framerate` key is set by none | [doc]. The one 15-minute capped GTA V run on a phone used `dxgi.maxFrameRate=30` (the Xiaomi 17T Pro of section 1) [other] | Fallback, on the default 2.4.1-gplasync only |
| Android's game-mode cap | `adb shell cmd game set --fps 30 <package>`; undo: `adb shell cmd game reset <package>`. The official GameNative is `app.gamenative`; the official Banana Native v0.3.54 is `dev.bananative.android` (read on the owner's phone, 2 Dec) and the F7 build `dev.nxnative.android.f7`. Check with `adb shell pm list packages` | SurfaceFlinger holds the app's frames until frame rate and vsync are in phase. It works for divisors of the refresh rate and for game-category packages, which both apps are. With an app limiter as well, the lower rate generally wins. *Corrected 3 Dec 2026 ([Adreno 830 report](../adreno-830/README.md), section 5.2):* what AOSP's code shows is a top-priority 30 fps vote for the app's visible layers, which also stops Android's global touch boost; whether that holds a Vulkan app's frames or only sets the panel's rate is not shown. Check it with `adb shell dumpsys SurfaceFlinger \| grep -A1 GameFrameRateOverrides` | [doc] AOSP and Android documentation. The older `device_config put game_overlay` route is probably refused on current builds [inferred]. No report from Samsung's firmware | A test, not a setting; untested with Ocarina's frame step |
| Samsung per-game **FPS** | Gaming Hub › More options › Game Booster › **Customizations for individual games** › game › FPS, after adding the app under My games › More options › Add games | A system-side cap; 20 / 30 / 40 / 50 / 60 on One UI 7 | [vendor] path, on a One UI 7 page; [report] values. [Research 12](../12-fold7-heat-fix/05-samsung-settings.md) lists the same per-game FPS (20 to 60) for One UI 8, the owner's version; untested with either app | A lead to test |
| **Frame rate cap** (Banana Native) | Game page › Performance › Speed; in-game panel › Performance | "The app writes the cap into the game's own frame limiter"; the frame step paces the presents. Ocarina's list is 60 / 45 / 40 / 30 / 20, where 45 and 40 run at 30. Default 60 since 11 November 2026 | [doc]. Link's house, 10 November 2026, on the project's phone (not named in the passage; its test phone has an Adreno 840): 30.0 fps and 51 to 62-64 °C at the 30 cap; uncapped 37-38 fps cool, 27-32 fps hot, 50 to 74 °C [other] | **Yes: 30** in interiors and light scenes; **20** before open areas ([report 12](../12-fold7-heat-fix/03-runner-cool-profile.md)), or 30 there only where a run shows it holds. Never 45 or 40 |

Notes on the table:

- **Other in-game limits.** Legacy has no frame limiter besides VSync; Enhanced has a **Frame Limit** option whose values were not found [doc], not fact-checked.
- **Display server.** Gamescope is the default only for new Bionic containers on Adreno; containers saved earlier stay on X11 [doc]. Check **Display Server**. Gamescope failed at launch on a Galaxy Z Fold 5 until a fix of 22 October 2026 [other]; GameNative 1.4.1 ran the owner's GTA V container under Gamescope on 1 December 2026 [F7] ([kit/gamenative/README.md](../../kit/gamenative/README.md)).
- **Latency.** Nobody has measured GameNative's gate. On PC an in-game limiter adds almost no delay, while the Steam Deck's compositor limiter of 2022 measured 145.9 ms at a 30 cap against 31.8 ms uncapped [other].

## 4. Adaptive caps

**GameNative.** The setting is **Automatic FPS reduction**. On a Fold 7 it starts off, because the app's device gate lists only two Retroid handhelds; it can be switched on by hand (the menu path was not verified) and needs only a set FPS limiter [doc]. Its rungs are the cap, three quarters of it and half of it, rounded, with none under 20:

| **Target FPS** | Official rungs (v1.4.1 and master) | Kit patch 0001, panel at 120 Hz |
|---|---|---|
| 60 | 60, 45, 30 | 60, 40, 30, 24, 20 |
| 40 | 40, 30, 20 | 40, 30, 24, 20 |
| 30 | 30, 23 | 30, 24, 20 |

[doc]: `AdaptiveFpsCap.kt`; the kit column is computed from `kit/f7kit/ladder.py`, the patch's line-for-line twin.

The official ladder steps down one rung after 30 one-second cycles in a row more than 3 fps under the current cap, and probes upward after 60 cycles with headroom. It reads the frame rate and the clock tuner's state, never temperature [doc].

No ladder defends a 30 floor [inferred]. From a 30 cap every lower rung is under the floor; from a 40 cap the first step lands on 30 and any later step is a failed floor. So start at 30 with the ladder off. Run 40 with the ladder on only after a 30 cap has passed the floor test and the panel reads 120 Hz with GameNative in front.

**The kit's patch** ([kit/gamenative/README.md](../../kit/gamenative/README.md), patch 0001) makes the rungs the whole divisors of the refresh rate and adds a heat step: when the thermal-headroom forecast stays at or above 0.80 for 20 cycles, the cap drops one rung. The step sat at 0.85 until 2 December 2026: on a Galaxy S25 Ultra's thresholds Samsung's light and moderate lines sit at headroom 0.83 and 0.90 [8E], so [research 12](../12-fold7-heat-fix/README.md) judged 0.85 probably late on a Samsung and suggested about 0.80 until the Fold 7's own thresholds are read [inferred]. It passes 13 unit tests. An APK with the kit's four GameNative patches (`GameNative-F7-3686bc9`) was built and signed on 2 December as a separate app (`app.gamenative.f7`) with its own storage; it has not been run on the phone. For the official app its README now advises the **FPS limiter** at 30 with **Automatic FPS reduction** off, as above [doc].

**Banana Native** has only the frame step, which follows load (60 to 30 to 20 and back) by the rule of section 1 and logs each change (for example `frame step: hold 1 → 2 vsyncs at present …`) [doc]. It has no heat-driven cap on Android (`DM_THERMAL_CAP` is marked "Mac or iOS only"), no rate between 30 and 20, and no ladder: the cap is changed by hand in the in-game panel [doc]. **Keep GPU clock up** answers a different fault, a start stuck at 20 fps after a menu (1 of 6 starts on a fan-cooled AYN Odin 3 [8E]); it adds heat and stays off ([report 03](03-ocarina-of-time-in-banana-native.md)).

**Games like these.** Banana Native's frame step applies to the games whose speed follows their frame rate (the wiki names Donkey Kong Bananza, Splatoon Raiders, Ocarina of Time and Pokopia) [doc]. GameNative's limiter and ladder apply to any PC game in it.

## 5. Frame generation

Both apps use Lossless Scaling's LSFG. It interpolates between finished game frames, so it adds displayed frames and never rendered ones.

| | Banana Native (v0.3.54) | GameNative (v1.4.1) |
|---|---|---|
| Needs from the user [doc] | The user's own copy of Lossless Scaling (`Lossless.dll`, never in the repository or the APK) | Lossless Scaling in the user's Steam library; a Bionic container |
| Settings [doc] | **Frame generation** (off by default; one switch for every game in this release), **Frames per game frame** (2x, 3x, 4x, Fixed), **Target frame rate** (Fixed, 60, 90, 120), **Motion estimation resolution** | **Enable LSFG-VK frame generation**, **Frame multiplier**, **Flow scale**, **Performance mode** |
| With a 30 cap at 2x | One generated frame per game frame, 60 shown [doc] | The limiter "Caps the base rate"; 60 shown on a 120 Hz panel [inferred] from the v1.4.1 rule |

| Cost | Value | Device and conditions | Evidence |
|---|---|---|---|
| GPU pass at 2x | 1.75-1.93 ms per game frame on Turnip; 2.50 ms on Qualcomm's driver (partial run) | AYN Thor (Adreno 740), Donkey Kong Bananza at 1920x1080, motion estimation 50%, November 2026 | [other] |
| Effect on the game's own rate | 22 to 18.7 game fps: about 8 ms a frame, four times the pass time | Orbitals on an AYN Thor, docked 1080p, 2x to 60, 17 November 2026 | [other] |
| Delay | "one game frame behind": 33.3 ms at a 30 fps base, 50.0 ms at 20, 66.7 ms at 15, plus generation time | Banana Native's wiki; arithmetic | [doc] [inferred] |

No LSFG cost or delay figure exists for an Adreno 830 in either app. Lossless Scaling's own notes set a 30 fps base as the minimum, prefer 40 and advise locking the game's frame rate [vendor].

Traps in Ocarina:

1. **The frame step.** At the one measured Adreno 830 spot (Kokiri Forest standing, fan-cooled AYN Odin 3, 26 November 2026) the margin under 33.3 ms is 1.4 to 3.3 ms, and under a 30 cap the median frame was already 34.1 ms [8E]. Add 1.75 to 2.5 ms and the frame is at about 35.9 to 36.6 ms, past the line near 34.3 to 35.0 ms where the step goes to 20 fps [inferred]; this assumes the Adreno 740 pass cost.
2. **A target rate hides the fall.** With a 30 cap and a target of 60, an AYN Thor (Adreno 740) showed a median of 57.4 to 59.0 frames a second while the game rendered a median of 18.9 to 19.7 (Spirit Temple, non-default settings, one run, 23 November 2026) [other].
3. **A reported halving.** An open pull request (#703) says that with 2x on, an unchanged performance-hint target made pacing daemons on Android 16 and 17 throttle presentation, "halving a `30 -> 60 fps` game down to `15 -> 30 fps`". It shows no before-and-after measurement and was not tested on Samsung [report].

In GTA V the game is limited by its main thread on the one profiled device [other], so generation relieves nothing on the CPU and adds GPU work and heat. Before v1.4.1, arming LSFG also dropped the cap [doc].

| Stack | Helps hold a rendered 30 | Gives a displayed 60 | Verdict |
|---|---|---|---|
| Ocarina in Banana Native | No. It adds GPU work to a GPU-limited frame and can turn 30 into 20 | Only where the game already renders a steady 30 with margin (light rooms on the Thor: GPU 12-20 ms [other]). Outdoors the base is 20 to 22 fps at stock settings even on a fan-cooled AYN Odin 3 [8E], and Kokiri gameplay ran 6.0 to 17.9 fps on the owner's hot Fold 7 at thermal status 3 [F7] | **Off.** Neither outdoors; a displayed 60 indoors, one game frame late |
| GTA V Legacy in GameNative | No | In principle, on top of a 30 cap that already holds [inferred]; cost and delay on an Adreno 830 are unmeasured | **A displayed 60 only.** Off until the floor is proved |
| GTA V Enhanced; other titles | No | Untested for Enhanced. Banana Native's own generator for other games is an open, unreleased pull request (#572) | **Off** while measuring |

## 6. Upscaling and resolution

**Ocarina.** At full GPU clock the pixels are a small part of the cost. Once the clock was capped they decided whether 30 held.

| Setting or test | Result | Device and conditions | Evidence |
|---|---|---|---|
| **Resolution** Quality to Performance (the default: 1280x720 window, about 960x540 scene) | 42.7 to 39.0 ms GPU (22 to 24.4 fps), 8.7% less. Balanced: no change. Max performance (tester-only): 37.2 ms, 12.9% less | Adreno 840 phone, Qualcomm 842.44, Kokiri Forest path, 12 November 2026, one spot | [other] |
| DroidPlay Core (a sibling runner) **Render scale**, 15-minute runs from a cold start on three development hosts | 100%: 24.9 / 21.0 / 25.6 fps (third host: GPU cap at 832-734 MHz from the first minutes). 75%: 24.9 / 29.2 / 28.1 fps (second host: 30 fps for 9 minutes, then a decline once the cap reached 660 MHz). 50%: 26.5 and 30.0 fps on the first two (second host: 30 fps throughout, GPU about 25 ms at 734 MHz) | Bare Galaxy S25 Edge, Kokiri Forest standing, 18 November 2026 | [8E] |
| Same runner, warm phone, 100 / 85 / 75 / 65% | 20.4 / 19.9 / 20.6 / 20.7 fps at GPU clock medians of 734 / 525 / 607 / 566 MHz | Galaxy S25 Edge, one run per level, 12 November 2026 | [8E] |

The project's reading of its preset figures: "most of the GPU time went to per-draw and per-query cost, not to the pixels" [doc]. Banana Native's default scene (960x540) is already about the size of DroidPlay Core's 65% level, and players get no smaller step [inferred] from the two projects' figures. Keep **Recommended** (Performance, SGSR 1) and never pick the **Upscaler** Native, the game's own network: 48.7 against 42.7 ms on the same Adreno 840 phone [other], not fact-checked. The scene levers that do move the frame are in [report 03](03-ocarina-of-time-in-banana-native.md). Other Banana Native titles differ: games on its DLSS stand-in offer GSR 2, FSR 1, Bilinear and FSR 3.1 [doc].

**GTA V.** On the one profiled device (AYN Thor, Adreno 740, fan on, 10 October 2026) 1920x1080 against 1280x720 cost 10% in the benchmark's driving pass (50.1 against 55.4 fps, one run each), and the first 1080p session was killed by Android about 90 seconds in [other]. The main thread set the pace and the GPU was 40 to 60% busy [other], so pixels cost heat and memory more than frames [inferred]. No Adreno 830 measurement exists. If the GPU becomes the limit once the phone is hot, resolution would matter more; the same split holds for other PC games [inferred].

| Option (as the app shows it) | Where | What it does | Evidence |
|---|---|---|---|
| Container screen size, 1280x720 by default. *Corrected 3 Dec 2026 ([GameNative 02](../gamenative/02-what-gamenative-sets-on-a-fold-7.md), section 3):* a new container gets 1280x720 only when GameNative was started on a screen of ratio 1.7 or wider (the cover screen); started on the inner screen it should get 1280x960 [inferred; not yet seen on the phone]. Check **Screen Size** (the game's menu › **Edit container** › General) and set 1280x720 | Container settings | The game renders at this size and Gamescope scales the frame to the panel | [doc] |
| **Scaling Mode**, **Scaling Filter** (Linear, Nearest, FSR, NIS, Integer, SGSR), **Sharpness**; **Upscaling Resolution** | The first three: Quick Menu › Gamescope, applied while the game runs and saved for the container; Upscaling Resolution: the game's menu › Edit container › Graphics, shown only with Display Server Gamescope, at the next launch. *Corrected 3 Dec 2026 (GameNative v1.4.1 `GamescopeQuickMenuTab.kt`, `GraphicsTab.kt`): the container editor has no Gamescope tab* | Chooses the scaler | [doc]; no cost figures |
| **Screen Effects**: **Scaling mode**, **FSR 1.0** with **FSR quality** and **FSR sharpness** | Quick menu, only outside a Gamescope session (Display Server X11) | A lower internal resolution with FSR 1 | [doc] |
| **Frame Scaling Mode** (Legacy); **Frame Scaling** with FSR 1, FSR 3 or DLSS (Enhanced) | In-game graphics menu | A render scale | [doc]; unmeasured under translation |

## 7. Counting frames honestly

| Source | What it counts | With frame generation on | Other traps | Evidence |
|---|---|---|---|---|
| `dumpsys SurfaceFlinger --latency <layer>` (the kit's bench) | The last 127 present times of one layer | Every presented image: 60.0 a second for a 30 fps game at 2x (AYN Thor, 60 Hz display) | 127 frames last 4.2 s at 30 fps but 1.06 s at 120, so the bench's 1 s poll has almost no margin there (it counts each overrun). Under Gamescope the layer is the compositor's surface and may repeat frames: check it once against a known cap | [doc] [other] [inferred] |
| `dumpsys SurfaceFlinger --timestats` | Per layer: total frames, average FPS, a present-to-present histogram | The same presented images | Cumulative; coarse above 50 ms | [doc] |
| Banana Native overlay and log | Game frames; `frame step:` lines; a `[vk] pace` line every 5 s | Shows `<game>→<presented> fps` and `LSFG` | `[vk] pace` lines were read in the owner's Fold 7 logs [F7]; before the F7 build their panel value could be stale (section 2). Share the log from the game page › Storage › Share log | [doc] |
| GameNative HUD, frame counter and run file (`.gamenative/runs/<time>.json`: frame-time p50 and p99, thermal transitions, time to throttle) | Under Gamescope, every frame the display daemon publishes | Generated frames are in ("a 40 cap at x4 produces and counts 160 on a 120 Hz mode") | Launcher windows, menus and loading are not excluded. Whether the app exports the run file was not read | [doc] |
| GameNative "Will it run" medians | Built from session averages of that counter; how the site computes the median is not published | Generated frames are in under Gamescope; on X11 not established | Fold 7, GTA V Enhanced: 67 sessions, median 108 FPS; not a gameplay rate | [F7], uncontrolled |

Rules that follow. Frame generation is off for every floor test; with it on, take the game rate from the runner's own figure, never from SurfaceFlinger. With VSync Half, DXVK 2.4.1 presents each rendered frame twice, so a counter of Vulkan presents could read double [inferred] from DXVK's source. GTA V's benchmark file read about 10% above frames divided by time on the AYN Thor [other] ([report 04](04-gta-v-in-gamenative.md)). The pass rule, the run protocol and the kit's gaps are in [report 07](07-proving-a-30-fps-floor.md).

## What changes against the earlier reports

| Earlier statement | Where it was made | What holds now | Evidence |
|---|---|---|---|
| "VSync Half locks 30 fps" | [01](../01-windows-pc-games-on-galaxy-z-fold-7.md), [02](../02-cutting-edge-fixes-build-vs-use-roadmap.md) §3.2, [08](../08-claude-build-plan-fold7-runtime-layer.md), kit manifest | Half is half of the rate the presentation path runs at: 31.3 fps on the Thor, possibly 60 under Gamescope on a 120 Hz panel | [other] [inferred] |
| Cap 40 in the launcher's limiter (report 08), with the adaptive cap on (kit) | [08](../08-claude-build-plan-fold7-runtime-layer.md) §4.1, kit manifest, [kit README](../../kit/gamenative/README.md) | Start at 30 with the ladder off; 40 is an experiment for a confirmed 120 Hz panel | [other] one comparison; [inferred] |
| Caps should divide 120 Hz: 60, 40, 30, 24, 20 | [07](../07-closing-open-challenges-banana-anka.md) §3.5, [11](../11-claude-fact-check-of-gemini-f7rk-unified.md) | True only while the panel is at 120 Hz for that app; at 60 Hz only 60, 30 and 20 stay even. On the owner's phone the panel went between about 30 and 120 Hz within one Banana Native session | [doc] [inferred] [F7] |
| "GameNative has an adaptive cap" | [11](../11-claude-fact-check-of-gemini-f7rk-unified.md) | It starts off on a Fold 7, and from a 30 cap its only lower rung is 23 | [doc] |
| The runner accepts 60/30/20/15; a 24 fps step would be a better fallback than 20 | [11](../11-claude-fact-check-of-gemini-f7rk-unified.md), kit manifest; [07](../07-closing-open-challenges-banana-anka.md) §3.5 | Ocarina's list is 60 / 45 / 40 / 30 / 20 and the real rates are 60, 30 and 20. No 15 fps step is documented, and a 24 fps step is not possible: the frame step takes whole vsyncs of 1/60 s | [doc] |
| Frame generation cost real frames (21-26 fps fell to a 14.7 fps base) because the GPU has no spare time | [06](../06-switch-2-games-natively-alongside-windows-stack.md) §3.3, [07](../07-closing-open-challenges-banana-anka.md) §3.6 | One reporter's log on Banana 0.2.8, on a phone reported as an Adreno "850". The measured pass (1.75-2.5 ms) cannot explain it; a since-fixed pacing fault that slowed games near 20 fps is documented (Orbitals 19 to 15 fps). The advice stands | [other] [doc] |
| It "pauses under 10 fps"; off "until the base rate is ≥ 25 fps" | [06](../06-switch-2-games-natively-alongside-windows-stack.md) §3.3 | Neither figure is in today's documentation. The documented floor is 30 fps in target-rate mode, Ocarina renders 30 or 20 with nothing between, and Lossless Scaling's stated minimum is 30 | [doc] [vendor] |
| Upscalers buy little in Ocarina; "the one upscaling job worth doing" is GSR 2 in place of the bilinear stand-in | [06](../06-switch-2-games-natively-alongside-windows-stack.md) §3.1, [07](../07-closing-open-challenges-banana-anka.md) §3.6 | The first holds at full clock (9-13%), but on a bare S25 Edge with a capped clock render scale decided whether 30 held. The second is moot: Banana Native's stand-in is SGSR 1 by default, and Bilinear against it changed nothing in GPU time | [other] [8E] |
| A game mode "can be forced for testing" with `cmd game mode performance` | [07](../07-closing-open-challenges-banana-anka.md) §3.5 | Refused unless the package supports the mode. New: `cmd game set --fps` gives a no-root frame cap for both apps. *Corrected 3 Dec 2026 ([Adreno 830 report](../adreno-830/README.md), section 5.2):* it gives a no-root frame-rate vote; whether that caps a Vulkan app's frames is not shown, and it is untested on One UI | [doc] |

## Open questions and what would settle them

1. **Which refresh mode is active under each app, on both screens, cold and hot?** The three reads of section 2 at minute 1 and minute 20.
2. **Does the phone's Samsung firmware apply Android's 60 Hz game default to GameNative?** The `getprop` read and a `--timestats` histogram at a 40 cap: alternating 16.7 and 33.3 ms means a 60 Hz grid.
3. **What does VSync Half give under Gamescope on the Fold 7?** Set Half and read the layer's intervals.
4. **Does GameNative's Gamescope layer repeat frames in SurfaceFlinger's count?** Cap at 30 and compare the layer's rate with the HUD.
5. **Does a 40 cap with the ladder beat a 30 cap on this panel, and does `cmd game set --fps 30` pace as well as the app's limiter?** Each arm through the floor test of report 07.
6. **What does LSFG cost on the Adreno 830, and does Samsung's firmware halve presentation with it on?** One scene, generation off then on, reading the first number of Banana Native's `<game>→<presented> fps`.
7. **How much delay does GameNative's gate add at 30 and at 40?** A 240 fps camera.
8. **Why does the Fold 7's panel leave 30 Hz when Banana Native asks for 30, and does it stay at 30 in touch play with `DM_VK_FRAME_RATE_TOUCH=0` or `DM_VK_FRAME_RATE_COMPAT=1`?** One session per switch on the F7 build, reading its `[vk] display refresh` lines and the first line of `--latency`.

## Sources

Banana Native's own home is git.eden-emu.dev/Wick3dPhant0m/BananaNative (the older moceure address redirects there). Copies of the repository exist under other accounts and hosts; they are not release channels and none is cited here. The long tables are in the researchers' notes: [notes/cross-pacing-measurement.md](notes/cross-pacing-measurement.md), [notes/cross-framegen-upscaling.md](notes/cross-framegen-upscaling.md), [notes/device-samsung-software-levers.md](notes/device-samsung-software-levers.md), [notes/gtav-gamenative-state.md](notes/gtav-gamenative-state.md) and [notes/ocarina-banana-state.md](notes/ocarina-banana-state.md). Their fact-check files are in [notes/verification/](notes/verification/README.md) and the verdicts in [report 08](08-claims-ledger.md).

- Banana Native, frame-rate reference, branch `android` (entries of 3 to 26 Nov 2026; read 2 Dec 2026): https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/raw/branch/android/docs/reference/frame-rate.md
- Banana Native, Ocarina game note (entries of 10 to 26 Nov 2026): https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/raw/branch/android/dm/games/0400486024DEC000/README.md
- Banana Native wiki, Settings: Performance (22 Nov 2026) and Getting higher FPS (16 Nov 2026): https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/wiki/Settings-Performance , https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/wiki/Getting-Higher-FPS
- Banana Native wiki, Device reports (reports of about 10 Nov 2026): https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/wiki/Device-Reports
- Banana Native README, features page at tag v0.3.54 (28 Nov 2026), Android README, manifest and switch table (read 2 Dec 2026): https://git.eden-emu.dev/Wick3dPhant0m/BananaNative , https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/raw/tag/v0.3.54/docs/players/features.md , https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/raw/branch/android/android/README.md , https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/raw/branch/android/android/app/src/main/AndroidManifest.xml , https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/raw/branch/android/docs/advanced_settings.tsv
- Banana Native pull requests #518 (merged 21 Nov 2026), #572 (opened 22 Nov 2026, open) and #703 (opened 27 Nov 2026, open), and issue #626 (23 Nov 2026): https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/518 , https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/572 , https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/703 , https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/issues/626
- DroidPlay Core, Ocarina game note (18 Nov 2026) and pull request #421 (merged 18 Nov 2026): https://raw.githubusercontent.com/enjoyerofslop/droidplay-core/main/dm/games/0400486024DEC000/README.md , https://github.com/enjoyerofslop/droidplay-core/pull/421
- GameNative releases v1.4.1 (25 Nov 2026) and v1.4.0 (6 Nov 2026): https://github.com/utkarshdalal/GameNative/releases/tag/v1.4.1 , https://github.com/utkarshdalal/GameNative/releases/tag/v1.4.0
- GameNative pull requests #1322 (1 May 2026), #2220 and #2223 (22 Oct 2026), #2327 and #2336 (3 Nov 2026), #2484 (merged 22 Nov 2026): https://github.com/utkarshdalal/GameNative/pull/1322 , https://github.com/utkarshdalal/GameNative/pull/2220 , https://github.com/utkarshdalal/GameNative/pull/2223 , https://github.com/utkarshdalal/GameNative/pull/2327 , https://github.com/utkarshdalal/GameNative/pull/2336 , https://github.com/utkarshdalal/GameNative/pull/2484
- GameNative source, master (read 2 Dec 2026; the limiter default also at tag v1.4.1): https://raw.githubusercontent.com/utkarshdalal/GameNative/master/app/src/main/java/app/gamenative/ui/screen/xserver/XServerScreen.kt , https://raw.githubusercontent.com/utkarshdalal/GameNative/v1.4.1/app/src/main/java/app/gamenative/ui/screen/xserver/XServerScreen.kt , https://raw.githubusercontent.com/utkarshdalal/GameNative/master/app/src/main/java/app/gamenative/powercontrol/autotuning/AdaptiveFpsCap.kt , https://raw.githubusercontent.com/utkarshdalal/GameNative/master/app/src/main/java/app/gamenative/powercontrol/AdaptiveFpsCapController.kt , https://raw.githubusercontent.com/utkarshdalal/GameNative/master/app/src/main/java/app/gamenative/powercontrol/autotuning/DeviceGate.kt , https://raw.githubusercontent.com/utkarshdalal/GameNative/master/app/src/main/java/com/winlator/xserver/extensions/PresentExtension.java , https://raw.githubusercontent.com/utkarshdalal/GameNative/master/app/src/main/java/com/winlator/core/DXVKHelper.java , https://raw.githubusercontent.com/utkarshdalal/GameNative/master/app/src/main/java/app/gamenative/utils/SessionReport.kt , https://raw.githubusercontent.com/utkarshdalal/GameNative/master/app/src/main/java/app/gamenative/display/GameNativeDrm.kt , https://raw.githubusercontent.com/utkarshdalal/GameNative/master/app/src/main/res/values/strings.xml , https://raw.githubusercontent.com/utkarshdalal/GameNative/master/app/src/main/AndroidManifest.xml , https://raw.githubusercontent.com/utkarshdalal/GameNative/master/app/src/main/java/app/gamenative/utils/ContainerUtils.kt , https://raw.githubusercontent.com/utkarshdalal/GameNative/master/app/src/main/java/com/winlator/container/Container.java
- GameNative discussion #2173, the Xiaomi 17T Pro write-up (17 Oct 2026): https://github.com/utkarshdalal/GameNative/discussions/2173
- GameNative compatibility database, GTA V Enhanced (snapshot of 1 Dec 2026): https://gamenative.app/will-it-run/game/grand-theft-auto-v-enhanced/
- AYN Thor write-up for GTA V: README, testing guide and performance notes (10 Oct 2026): https://github.com/tarikbc/gtav-android , https://raw.githubusercontent.com/tarikbc/gtav-android/main/docs/guides/TESTING.md , https://raw.githubusercontent.com/tarikbc/gtav-android/main/docs/how-it-works/PERFORMANCE.md
- DXVK source at tag v2.4.1, and release notes 3.0 (25 Jun 2026): https://raw.githubusercontent.com/doitsujin/dxvk/v2.4.1/src/d3d11/d3d11_swapchain.cpp , https://raw.githubusercontent.com/doitsujin/dxvk/v2.4.1/src/dxgi/dxgi_swapchain.cpp , https://github.com/doitsujin/dxvk/releases/tag/v3.0
- Android Developers: FPS throttling, display refresh rate, Slow Sessions (undated; read 2 Dec 2026): https://developer.android.com/games/optimize/adpf/gamemode/fps-throttling , https://developer.android.com/games/optimize/display-refresh-rate-change , https://developer.android.com/games/optimize/vitals/slow-session
- AOSP main (read 2 Dec 2026): game manager shell command and service, writable namespaces, SurfaceFlinger properties and frame tracker, frame-pacing page: https://android.googlesource.com/platform/frameworks/base/+/refs/heads/main/services/core/java/com/android/server/app/GameManagerShellCommand.java , https://android.googlesource.com/platform/frameworks/base/+/refs/heads/main/services/core/java/com/android/server/app/GameManagerService.java , https://android.googlesource.com/platform/frameworks/base/+/refs/heads/main/packages/SettingsProvider/src/com/android/providers/settings/WritableNamespaces.java , https://android.googlesource.com/platform/frameworks/native/+/refs/heads/main/services/surfaceflinger/sysprop/SurfaceFlingerProperties.sysprop , https://android.googlesource.com/platform/frameworks/native/+/refs/heads/main/services/surfaceflinger/FrameTracker.cpp , https://source.android.com/docs/core/graphics/frame-pacing
- Samsung UK, Game Booster settings (19 Mar 2026), and Samsung Singapore, adding apps to Gaming Hub (14 May 2026): https://www.samsung.com/uk/support/apps-services/updates-to-game-booster-settings-and-features-on-the-samsung-galaxy-devices/ , https://www.samsung.com/sg/support/apps-services/how-to-add-and-remove-apps-in-the-gaming-hub-app/
- SamMobile, One UI 7 Game Booster frame-rate options (7 Feb 2025): https://www.sammobile.com/news/one-ui-7-game-booster-extra-frame-rate-options-mobile-gamers/
- GSMArena, One UI 7 refresh rate for games (16 Dec 2024), and Galaxy Z Fold7 review, page 3 (2025): https://www.gsmarena.com/one_ui_7_changes_refresh_rate_settings_for_games-news-65755.php , https://www.gsmarena.com/samsung_galaxy_z_fold7-review-2856p3.php
- Samsung Members community, Game Booster FPS toggle (28 Mar 2025, modified 16 Sep 2026): https://r2.community.samsung.com/t5/Suggestions/Game-Booster-FPS-toggle-limits-games-to-60-FPS/td-p/18710898
- Android Central, AYN Odin 3 specifications, which list active cooling (6 Sep 2025): https://www.androidcentral.com/gaming/ayn-odin-3-is-the-first-snapdragon-8-elite-handheld-starting-at-just-usd299
- Lossless Scaling, LSFG 3 notes (10 Jan 2025, modified 25 Mar 2025): https://losslessscaling.com/lsfg-3/
- Blur Busters, G-SYNC 101, page 11 (20 Jun 2017, modified 29 Nov 2026): https://blurbusters.com/gsync/gsync101-input-lag-tests-and-settings/11/
- Wccftech on the Steam Deck's frame limiter (2 May 2022): https://wccftech.com/steam-deck-framerate-limiter-adds-substantial-input-latency-new-report-suggests/
- PCGamingWiki, Grand Theft Auto V (27 Nov 2026) and Grand Theft Auto V Enhanced (20 Nov 2026): https://www.pcgamingwiki.com/wiki/Grand_Theft_Auto_V , https://www.pcgamingwiki.com/wiki/Grand_Theft_Auto_V_Enhanced
- Repository files: `kit/gamenative/README.md`, `kit/f7kit/bench.py`, `kit/f7kit/ladder.py`, `kit/f7kit/doctor.py`, `kit/manifests/gtav-legacy.json`, `kit/manifests/oot-switch2.json` (30 Nov to 1 Dec 2026).
- The owner's Fold 7 logs and the F7 build (1-2 Dec 2026): [research/12-fold7-heat-fix/README.md](../12-fold7-heat-fix/README.md), [01-log-analysis.md](../12-fold7-heat-fix/01-log-analysis.md), [banana/README.md](../../banana/README.md), [patch 0010](../../banana/patches/0010-Banana-Native-F7-live-panel-readings-and-two-panel-A.patch), [banana/research/2026-12-02-build3/README.md](../../banana/research/2026-12-02-build3/README.md), [banana/pins.env](../../banana/pins.env) (the F7 build's package name).

## Added 3 Dec 2026 (chain link 7)

Banana Native's frame step as the F7 builds' code has it: the detail behind chain [D7.33](../../chain/07-thirty-fps-floor.md). It is v0.3.54's own: the review export's `changes.diff` changes nothing in it, and no F7 patch touches it. At a 30 cap it never steps to 20, which section 1 inferred it would.

- **The hold.** Each frame is presented for the frame step's hold, otherwise `60 / cap` vsyncs of 1/60 s (`present_itv`, `hle_nvn.c` line 2356). The cap is rounded down to 60, 30 or 20 (`fps_step_cap`, `hle_nvn.c` lines 2298–2308; `limit_step`, `hle_fpslock.c` line 737), so the menu's 45 and 40 run as 30.
- **How far it can rise.** `fstep_tick` (`hle_nvn.c` lines 2418–2438) gives the step its longest hold: 3 vsyncs (`FSTEP_MAX`) from a 60 cap, 2 at a 30 cap, and the cap's own hold with **Hold 60 fps** on (`fstep_hold` then returns 0, so `kmax = kmin`). A 20 cap holds 3 vsyncs from the start.
- **A late frame.** One that, or whose GPU work, runs more than `FSTEP_LATE`, 0.1 vsync (1.7 ms), past its hold (`nvn_fstep.h` lines 33–42).
- **Raising the hold.** Three late frames in a row raise it, to the cheapest of the three frames' cost and at most the longest hold, when the last `FSTEP_RUN` (30) frames are also late on average by 0.1 vsync. The log says `frame step: hold 1 → 2 vsyncs`, or `2 → 3` (`nvn_fstep_next`, `nvn_fstep.h` lines 69–139).
- **Dropping back.** After 30 frames in a row whose cost fits `FSTEP_FIT`, 0.85, of the shorter hold (28.3 ms from 3 vsyncs to 2), and at least 1 s after the last rise (`FSTEP_HOLD0`), the step tries the shorter hold for 30 frames; each failed trial doubles that wait, up to 8 s (`FSTEP_HOLD_MAX`). Upstream's later android branch (`c185427f`, in the export's `upstream/diff-ours-to-android.patch.gz`) sets `FSTEP_FIT` to 0.95 (31.7 ms) and keeps the same longest-hold line.
- **Catching up.** Time the game falls behind is paid back one extra vsync a frame: while it is a vsync or more behind, the step handed to the game is the hold plus one, up to the game's largest step; at most 0.25 s is kept, and the rest of a long stall is dropped (`FSTEP_DEBT_MAX`). So at a 30 cap the game is stepped 3 vsyncs a frame until it has caught up and keeps real-time speed down to 20 fps. A 20 cap is already at 3 and pays nothing back: below 20 fps the game slows.
- **What the panel shows.** Presentation is FIFO (`vka_present.c` line 7), and when the panel refreshes faster than the game presents, `VK_GOOGLE_display_timing` holds each image for at least its present period (lines 1021–1024). So at a 30 cap a frame that misses its 33.3 ms slot is shown at the panel's next refresh: 41.7 ms at 120 Hz, 50 ms at 60 Hz, at least 66.7 ms at 30 Hz. At 60 or 120 Hz, frames of 34–50 ms give an uneven 20–29 fps. Lines 807–809 record the owner's panel following the game's 30 fps request down to about 30 Hz and back to about 120 Hz in play (1 Dec), and estimate that a frame missing its slot waits about half a refresh for the next (4 ms at 120 Hz, 17 ms at 30 Hz).
- **Checks.** The build 3 dossiers' "settings" S13 and SL18, which assumed a step to 20 at a 30 cap, were each refuted twice. The owner's 23:30 log of 1 December, at a 30 cap, has 26 pace lines at `interval 2 100 %` and no `frame step: hold` line (chain D7.34).

Read on 3 December 2026 in the patched source on `refs/builds/banana-f7-review` (commit `503e1228`, the export of 3 Dec), files under `src/dm/` (`gfx/nvn/hle_nvn.c`, `gfx/nvn/nvn_fstep.h`, `host/hle_fpslock.c`, `gfx/vk_android/vka_present.c`) at the lines given, and its `changes.diff`; and in v0.3.54's `dm/gfx/nvn/nvn_fstep.h`, which has the same constants and rules.
