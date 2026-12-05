# Frame pacing and measurement: what "holding 30 fps" means, where to cap, how to prove it without root

> *Corrected 3 Dec 2026:* 10 statements below were overturned by later work; each is marked where it stands.

Researcher notes, cross-cutting track. Written 2 December 2026. Every claim below was read in a page opened on 2 Dec 2026 or in a file of the repository; anything else is marked `unverified-lead`. No measurement in this file was made on a Galaxy Z Fold 7.

## Summary

1. "30 fps" under a cap is quantized. On the 120 Hz panel a 30 fps frame is 4 refreshes (33.3 ms); a frame that misses is 41.7 ms (GameNative's vblank gate) or 50.0 ms (Banana Native's frame step, which counts 60 Hz vsyncs). There is no "28 fps": the screen shows 30, 24 or 20. *Corrected 3 Dec 2026 (chain D7.33, D7.34):* not in Banana Native at a 30 cap: its frame step never passes 2 vsyncs there, and a late frame shows at the panel's next refresh, 41.7 ms at 120 Hz (50 ms at 60 Hz), so averages fall unevenly between 20 and 29 fps [doc]. The owner's 23:30 session of 1 Dec, at a 30 cap, read 27.7 to 29.3 fps in some five-second windows: late frames, not a step [F7].
2. Average fps cannot prove a capped floor (it can only fall below the cap). The proof is the share of late frames per minute on the game's SurfaceFlinger layer, plus the count of step-down events in the app's own log. Strict and practical definitions are proposed below.
3. Android vitals calls a session slow at 30 FPS only when more than 25 % of frames take over 34 ms. That line is too loose for this owner (it allows an average near 26.7 fps), but its method (present-to-present per layer, first minute left out) is the right one and `dumpsys SurfaceFlinger --timestats` gives it without root.
4. Ocarina in Banana Native: the cap is engine-level (the host's frame step). Effective rates are 60, 30 and 20 fps only; a chosen 40 or 45 is held at 30. Holding 30 means the frame's cost stays under about 35 ms on average; otherwise the frame step drops to 20 fps for at least about 30 presents. *Corrected 3 Dec 2026 (chain D7.33, D7.34; Banana Native v0.3.54 (41b24b42ee, public mirror github.com/Kaoz625/BananaNative), `dm/gfx/nvn/nvn_fstep.h` line 36, read 3 Dec 2026):* not at a 30 cap. There the hold never passes 2 vsyncs: a frame over 33.3 ms shows late, at the panel's next refresh, an uneven 20 to 29 fps [doc], and the owner's 23:30 session at a 30 cap logged no `frame step: hold` line [F7]. The rise to 3 vsyncs (20 fps) happens only from a 60 cap, and the hold drops back after 30 frames within 0.85 of 2 vsyncs (28.3 ms).
5. Same-SoC evidence (AYN Odin 3, Adreno 830, Qualcomm driver v800.72): Ocarina started play at 20 fps in 1 of 6 starts because the system lowered the GPU's top clock in a menu; the opt-in setting **Keep GPU clock up** gave 30 fps in 6 of 6.
6. GTA V in GameNative: the launcher's limiter is a present-side gate. Since payload 20261103.1 (in v1.4.0/v1.4.1) it gates "on the real vblank grid" under gamescope; a regression that let caps below the panel rate slip was fixed in payload 20261103.7; v1.4.1 (25 Nov 2026) carries one more fps-limit fix. Use 1.4.1 or newer.
7. Cap at 40 where the phone sustains it: at a 40 cap a one-refresh miss is 33.3 ms, still a 30 fps frame. At a 30 cap any miss is below the floor. *Corrected 3 Dec 2026 (chain C7.3, L7.13, L7.28):* the standing decision for GTA V is a 30 cap with GameNative's FPS limiter from the first minute; 40 is only the cap A/B (40 against 30), judged on one 30 floor by the late frames per minute.
8. "VSync Half locks 30 fps" holds for a 60 Hz guest mode. Under gamescope the session reports the panel's mode (120 Hz), so Half would be 60 fps: inferred, to be checked on the phone.
9. New since 30 Nov: DXVK 3.2's present-timing limiter confirmed in DXVK's own notes (needs VSync on and gamescope WSI; not GameNative's default DXVK); Banana Native changed lead maintainer and repository path (old path redirects), next release installs as a new app; a no-root OS-level FPS cap exists in Android (`cmd game set --fps`, `device_config game_overlay`), GameNative is eligible by manifest, behaviour on One UI 9 not found.
10. Not found: whether the Fold 7 on One UI 9 does Android ARR (`hasArrSupport`), its mode list, Samsung's ADPF statements, any latency measurement of GameNative's limiter.

## Definitions

### What serious sources measure

| Source | Metric | Definition as stated |
|---|---|---|
| Android vitals (Google Play) | Slow session (20 FPS / 30 FPS) | Session where more than 25 % of frames are slow; slow = present-to-present of 50 ms or more (20 FPS) or over the 34 ms target (30 FPS); monitoring starts after 1 minute; computed from SurfaceFlinger's present-to-present histogram of any layer owned by the app |
| Android "Frame Rate" guide | Average FPS, P90 FPS, P99 FPS | P90 = "consistent baseline", P99 = "stutter indicator"; frame-count percentiles from the `presentToPresent` histogram |
| CapFrameX | P1 / P0.1 FPS, "x% low average", "x% low integral" | Percentile counts frames, not time; "low average" = mean of the slowest x % of frames; "low integral" = the FPS you are below for x % of the benchmark time. No single industry definition |
| Blur Busters | Added input delay of a limiter, in frames | In-game 0, RTSS up to 1, legacy NVIDIA driver limiter 2 or more |
| The kit (`kit/f7kit/stats.py`) | median fps, 1 % low (P99 frame time), 0.1 % low, stutters (> 2x target), on-pace % (within half a refresh of target) | Pass = median at target - 1 and 1 % low at least half the median |

Quotes:
- "a slow session is a session in which more than 25% of the frames are slow" (developer.android.com, Slow Sessions)
- "Android vitals also reports a second Slow Sessions metric with a target of 34ms (equivalent to 30 FPS)" (same)
- "Android vitals only begins monitoring frame rate after your game has been running for one minute" (same)
- "Most games on Google Play should aim for 30 FPS or higher." (Play Console Help)
- "Sessions are evaluated based on the present-to-present histogram of frames handled by any SurfaceFlinger layer owned by the app." (Play Developer Reporting API)
- "there is no clear definition of how x% low values are to be calculated" and "percentiles are not about times, but only about frames" (CapFrameX blog)

Digital Foundry and GamersNexus pages were not opened (see Dead ends); nothing is attributed to them here.

### Arithmetic of a capped floor (computed, 120 Hz panel, one refresh = 8.33 ms)

| Cap | Refreshes per frame | Frame time | One-refresh miss | Instantaneous rate of the missed frame |
|---|---|---|---|---|
| 60 | 2 | 16.67 ms | 25.0 ms | 40 fps |
| 40 | 3 | 25.0 ms | 33.3 ms | 30 fps |
| 30 | 4 | 33.33 ms | 41.7 ms | 24 fps |
| 30 (Banana frame step, 60 Hz vsyncs) | 4 (hold 2) | 33.33 ms | 50.0 ms (hold 3) | 20 fps. *Corrected 3 Dec 2026 (chain D7.33):* at a 30 cap the hold never reaches 3; a late frame shows at the panel's next refresh, 41.7 ms (24 fps) as in the row above, 50 ms only on a 60 Hz panel |
| 24 | 5 | 41.67 ms | 50.0 ms | 20 fps |
| 20 | 6 | 50.0 ms | 58.3 ms | 17.1 fps |
| 45 | 2.67 (uneven: 2, 3, 3) | 16.7 / 25 / 25 ms | n/a | judder |
| 22.5 (3/4 of 30) | 5.33 (uneven) | 41.7 / 41.7 / 50 ms | n/a | judder, below floor |

At 60 Hz (Motion smoothness **Standard**, or a power-saving mode that holds the panel at 60 Hz) only 60, 30, 20 and 15 are even; 40 alternates 16.7 and 33.3 ms.

| Share of late frames at a 30 cap | Average fps if late = 41.7 ms | Average fps if late = 50 ms |
|---|---|---|
| 1 % | 29.9 | 29.9 |
| 5 % | 29.6 | 29.3 |
| 10 % | 29.3 | 28.6 |
| 25 % (Android vitals' slow-session line) | 28.2 | 26.7 |

### Recommended definition of "maintains at least 30 fps"

Measured on the game's own SurfaceFlinger layer (present-to-present), frame generation off, first 60 s left out, gaps over 1 s (loads, pauses) counted apart, judged per minute for minutes 2 to 30. T = 33.33 ms, R = one refresh.

**Strict ("locked 30"), every minute:**
- median interval T +/- 0.5 ms;
- late frames (interval > T + R/2 = 37.5 ms) at most 1 % of frames, so the 1 % low reads the cap;
- P99.9 at most 50 ms and no frame over 100 ms outside loads;
- no step-down event (Banana Native: no `frame step: hold 2 → 3` line; GameNative: no `PowerTuner` cap-down line); *corrected 3 Dec 2026 (chain D7.33, D7.34, C7.6):* at a 30 cap Banana Native logs no such line whatever happens, since its hold never passes 2 vsyncs there, and a late frame shows at the panel's next refresh, an uneven 20 to 29 fps. At a 30 cap the test is the late frames themselves, as the kit's late-frame verdict (`f7 bench`) counts them; the rise to 3 vsyncs (20 fps) happens only from a 60 cap;
- on-pace share of minutes 26-30 within 1 percentage point of minutes 2-6.

**Practical ("holds 30"):**
- per-minute median at least 29 fps in every minute;
- late frames (> 37.5 ms) at most 5 % overall and at most 10 % in any minute;
- P99 at most 50 ms overall (1 % low at least 20 fps);
- hitches over 66.7 ms at most 2 per minute on average;
- time spent in late frames at most 10 % of play time (CapFrameX's time-based view);
- no minute with more than 25 % of frames over 34 ms (the Android vitals 30 FPS line, as an outer guard).

A 40 cap that keeps frames over 37.5 ms under 1 % meets the strict floor with one refresh of slack per frame.

The kit's present verdict would pass a 30-cap run whose slowest 1 % of frames are 66.7 ms (15 fps). It needs the late-frame share and the step-down count.

## Pacing on the Fold 7 panels

- Panels: 8.0 in main and 6.5 in cover, LTPO, 120 Hz. GSMArena's review: "The displays can go down to 24Hz to preserve power when the system deems necessary" and "The standard caps the refresh rate to 60Hz." No Fold 7 mode list for One UI 9 was found.
- One UI 9 beta added 20 Hz, 26.67 Hz and 40 Hz modes on S24 Ultra, S25 and S25 Ultra (user-spotted, SamMobile 7 Sep 2026): "Phones in these lineups have reportedly received support for 20Hz, 26.67Hz, and 40Hz refresh rates." The Fold 7 is not named. This points to fixed discrete modes, not continuous variable refresh (inference).
- Android ARR (Android 15+): refresh adapts "using discrete VSync steps"; "Panels can run at refresh rates that are divisors of the panel's tearing effect (TE)." It needs the OEM's Composer3 `vrrConfig`; a display configuration is MRR or ARR, not both. `Display.hasArrSupport()` and `getSuggestedFrameRate(int)` are API 36. Whether the Fold 7 reports ARR: not found.
- Game Booster since One UI 7 has **Gaming motion smoothness** with 60 Hz or 120 Hz only (older One UI offered 48 Hz): "Samsung says this feature won't affect games that have their own refresh rate setting." (GSMArena news, 16 Dec 2024; state in One UI 9 not checked.)
- Frame-rate API: SurfaceFlinger picks a refresh rate that is a multiple of the layers' requested rates ("if two active layers set their frame rate to 24 and 60, SurfaceFlinger will pick 120Hz"); the app should keep passing its preferred rate whatever the platform does.
- Banana Native gives the window the game's rate with `ANativeWindow_setFrameRate` and times presents with `VK_GOOGLE_display_timing`. On an Honor LTPO panel the panel followed the request down to 30 Hz and hitched on the way back to 60, so the window now gets the highest rate used within `DM_VK_FRAME_RATE_HOLD` (5000 ms). At a fixed 30 cap the request is 30; what a Samsung panel does with it is not known. If the panel switches to a 30 Hz mode, `--latency`'s first line reads 33.3 ms and the kit warns "display runs at 30 Hz": expected, not an error.
- Android Frame Pacing (Swappy) documents the problem and the cure: without pacing, 30 fps on 60 Hz gives "49 milliseconds, 16 milliseconds, 33 milliseconds"; Swappy uses presentation timestamps (`VK_GOOGLE_display_timing`) and sync fences. Its list for 60+90+120 Hz devices: 120 / 90 / 60 / 45 / 40 / 30 FPS. Neither runner is stated to use Swappy; Banana Native uses the same two mechanisms itself.
- OS-level cap (Game Mode "FPS throttling", Android 13+): `adb shell device_config put game_overlay <PACKAGE> mode=2,fps=90:mode=3,fps=30`, values "`fps` [0|30|40|45|60|90|120]", "120 Hz displays: 120 FPS, 60 FPS, 40 FPS, 30 FPS". AOSP's `cmd game` has `set [--mode n] [--fps n] [--downscale r] <PACKAGE>` ("--fps: Integer value to set app to run at the specified fps, if supported. 0 to disable.") and `reset`. The package must be a game ("it must specify game category in the manifest as android:appCategory=\"game\""); an app can opt out with `android:allowGameFpsOverride="false"`. GameNative's manifest on master has `android:isGame="true"` and `android:appCategory="game"`. "When both the app frame-pacing implementation and FPS throttling are enforced, generally the final frame rate is the lower targeting frame rate." Whether One UI 9 applies it: not found.

## Where to cap

### PC and Linux evidence

| Limiter place | Evidence | Pacing | Added latency |
|---|---|---|---|
| In-game / engine | Blur Busters G-SYNC 101 p.11 (2017, page modified 29 Nov 2026): "In-game framerate limiters, being at the game's engine-level, are almost always free of additional latency" | depends on the game | none measured |
| External CPU-level (RTSS; NVCP "Max Frame Rate" is comparable) | same page: "RTSS still introduces up to 1 frame of delay" | good | up to 1 frame |
| Legacy driver limiter (NVIDIA Inspector v1/v2) | same page | uneven with G-SYNC | 2 frames; 2 to 3.5 with G-SYNC |
| Compositor (Steam Deck's gamescope limiter, SteamOS 3.2 beta, May 2022) | one tester, 240 fps camera, Rogue Legacy 2, quoted by Wccftech 2 May 2022 | even | see table below |
| DXVK built-in | DXVK 3.0 notes (25 Jun 2026): `DXVK_FRAME_RATE` removed; "Users are encouraged to use external limiters such as those of Gamescope or Mangohud instead, which will usually provide a smoother experience."; `dxvk.maxFrameRate = n` kept | weaker than external, by DXVK's own account | not stated |
| DXVK built-in with present timing | DXVK 3.2 notes (26 Nov 2026): `VK_EXT_present_timing` gives "more consistent frame pacing" for `dxvk.maxFrameRate`; "Vertical synchronization must be enabled for this to work in all cases."; needs gamescope with `ENABLE_GAMESCOPE_WSI=1` or a Wayland Proton; "XWayland as well as Windows do not sufficiently support timing" | consistent when the chain supports it | not stated |

Steam Deck limiter latency (measured-other-device, 2022, may not describe current SteamOS):

| Setting | Input latency |
|---|---|
| 60 Hz uncapped | 31.8 ms |
| 60 fps cap | 75.8 ms |
| 30 fps cap | 145.9 ms |
| 40 Hz uncapped | 34.3 ms |
| 40 Hz / 40 fps cap | 121.1 ms |
| 40 Hz / 20 fps cap | 232.0 ms |
| In-game cap (Rocket League 50 fps at 50 Hz) | "minimal to no increased input latency" |

### GameNative (GTA V)

Read in source and PR text:
- Cap entry point: `PowerManager.applyFpsCapToEngines()` pushes the cap into "the same ones the quick menu limiter drives": `xServerView.setFrameRateLimit`, the X11 Present extension and `ShmFramePacer`; a `fpsCapApplier` reroutes it "while frame generation owns pacing".
- X11 path: the Present extension is a "back-pressure limiter": it delays the idle notification to a per-window target time on the Choreographer vsync callback, fires 0.7 ms early, resets the schedule when more than one frame behind, and falls back to a CPU pacer thread.
- gamescope path (default renderer on Adreno since v1.4.0, 6 Nov 2026): payload 20261103.1 (PR #2327): "a cap below the display's rate stays mailbox, enforced by the gate on the real vblank grid instead of gamescope's divisor limiter". Payload 20261103.7 (PR #2336) fixed a rule that made caps below the panel rate stop holding: "MGS V at cap 20 on a 120 Hz panel ran at 40-50 fps". v1.4.1 (25 Nov 2026) adds PR #2484 "fix: gamescope issues in 1.4.1 (fps limit, lsfg, cursor, and GL titles on the shim)". Source comment: "Under gamescope a capped game is FIFO on the display's vblank grid".
- Adaptive cap: `AdaptiveFpsCapController` runs a 1 s cycle and steps down only once the clock tuner "has nothing left to give"; official ladder is the cap, 3/4 and 1/2 of it (kit README), so a user cap of 40 steps 40, 30, 20 (all even at 120 Hz) and a user cap of 30 steps 30, 22, 15 (22 is uneven and under the floor).
- DXVK: v1.4.0's manifest lists DXVK 3.1.1; the kit records the container default as 2.4.1-gplasync. DXVK 3.2's present-timing limiter is therefore not on the default path as of v1.4.1.
- GTA V itself: PCGamingWiki (page dated 27 Nov 2026): VSync has a "Half Refresh Rate option"; "Double buffered in fullscreen mode, triple buffered in bordeless windowed mode."

**Recommended placement:** in-game VSync Off; GameNative's frame limiter at **40** (30 when 40 is not sustained), gamescope renderer, v1.4.1 or newer; Adaptive FPS cap on only with a user cap whose rungs divide 120 (40 on the official build; the kit's build makes every rung a divisor). Reasons: the gate sits on the panel's vblank grid (best pacing available here), the in-game alternative is VSync Half whose rate depends on the guest's display mode and whose buffering changes with the window mode, and at 40 a one-refresh miss still makes a 30 fps frame. Cost: an external back-pressure limiter adds up to about one frame of input delay by the PC evidence; nothing was measured on this stack.

### Banana Native (Ocarina)

Read in the project's `docs/reference/frame-rate.md` (branch `android`) and wiki (22 Nov 2026):
- Setting: game page › Performance › Speed › **Frame rate cap** (also in the in-game panel › Performance). "The app writes the cap into the game's own frame limiter, so the game runs at that rate and at the right speed."
- For Ocarina (a game whose speed follows its frame rate) the list is "60 / 45 / 40 / 30 / 20 fps", but the frame limit is the frame step's cap: "60, 30 or 20 fps, 1, 2 or 3 vsyncs a frame"; "a limit between them is held at the whole-vsync rate below (45 and 40: 30)". The wiki: "a stored 40 or 45 reads as 30". 15 is not in this game's list.
- The frame step paces the presents itself ("the limiter does not wait as well"); frames "stay on screen exactly that long".
- With no limit, Ocarina's profile sets `fps_target 60`: "60 fps while it holds, else two or three vsyncs a frame at full speed".
- Step-up rule: a frame is late when more than `FSTEP_LATE` (1.7 ms) past its hold; three late frames in a row raise the hold only if the last 30 frames (`FSTEP_RUN`), without the longest, are late on average; "steady 18.7 ms frames (53 fps) still go to 30". Applied to a 30 cap (inference): steady frames over about 35 ms go to 20 fps; the trial back comes after about 30 presents and a failed trial doubles the hold-off. *Corrected 3 Dec 2026 (chain D7.33, D7.34):* the inference was wrong: at a 30 cap the hold never passes 2 vsyncs, so late frames show late, at the panel's next refresh, and never step to 20; the owner's 23:30 session at a 30 cap logged no `frame step: hold` line [F7].
- v0.3.50 (21 Nov 2026): "The GPU clock floor and the power hint follow an active frame rate cap, so there is less heat with a 30 or 40 fps cap".
- v0.3.52-preview (23 Nov 2026): "Frame pacing and frame generation: new present path and the current upstream frame step" (PRs #604, #612).

**Recommended placement:** Frame rate cap **30** in the app (engine-level, lowest latency class, even pacing). Do not pick 40 or 45 for Ocarina. Frame generation off. **Keep GPU clock up** off unless a start sticks at 20 fps after a menu.

Measurements quoted by the project:

| What | Device | Result |
|---|---|---|
| Ocarina, start of play after a menu, Qualcomm driver v800.72 | AYN Odin 3 (Adreno 830) | 20 fps in 1 of 6 starts; with **Keep GPU clock up**: "OoT at 30 fps in 6 of 6 (5 of 6 before)", GPU 1036 MHz average in play (864 before); menu clock about 572 → 986 MHz |
| GPU floor 100 → 0 at a 30 fps cap (Xenoblade X; Ocarina showed the same symptom), Turnip Gen8 V39, 26 Nov 2026 | REDMAGIC Astra (Adreno 830, Android 16) | "took the GPU from 832 to 342 MHz within 5 s, GPU busy p50 9.8 → 19.4 ms, still 30.1 fps" |
| Uncapped 32-38 fps wandering vs `DM_FPS_LIMIT=30` | phone and game not named in the passage | "33.33 ms every frame, the phone 12 C warmer over a run in place of 23 C" |
| Present latency p50, new present path (PR #604), Turnip | AYN Thor (SD 8 Gen 2, Adreno 740, Android 13) | Orbitals 96-102 → 50-54 ms; Donkey Kong Bananza 14.1-14.5 ms |
| Frame generation x2 on a 60 Hz panel, Ocarina | Honor PNM-N49 (Adreno 840), 10 Nov 2026 | "24.7 game frames a second … 48.4 presented" |
| Frame generation, Orbitals | fork branch, device as PR #604 | presented gaps "SurfaceFlinger: 65 % of the gaps 8 ms, the rest 34-42 ms"; cost about 3 game fps (22 → 18.7) |
| Ocarina, Link's house, Qualcomm driver | phone not named | 38-39 fps warm; 30-33 fps at thermal status 2 |
| Scene of about 25,000 draws | "an Adreno 830", game not named in the passage | 50 ms frames, 20 fps |

## No-root measurement on Android 17

| Tool | Measures | Use for this job | Limits and distortions |
|---|---|---|---|
| `dumpsys SurfaceFlinger --latency <layer>` | Per layer, the last 127 frames of a 128-record ring: desired present, actual present (fence time), frame ready; unsignaled = INT64_MAX | Time series of presented frames; the kit's method | 127 frames = 4.2 s at 30 fps but 1.06 s at 120 presented fps (frame generation x4): poll overruns. Counts every presented image, generated ones included |
| `dumpsys SurfaceFlinger --timestats -clear -enable` / `-dump` / `-disable` | Per layer `totalFrames`, `averageFPS`, `presentToPresent` histogram (1 ms buckets to 34 ms, 2 ms to 50, 4 ms to 150, 50 ms to 1000) | Whole-session share of frames over 34 ms and at 50 ms or more; Google's documented method and the data Android vitals uses | Cumulative, no time series unless dumped per interval; coarse above 50 ms |
| `dumpsys gfxinfo <pkg> framestats` | HWUI (View) pipeline stages | Not for these games | A Vulkan SurfaceView does not pass through HWUI (inference from the docs) |
| Perfetto FrameTimeline | Expected vs actual timelines, jank types, Android 12+ | Whole-display present intervals; jank attribution for SurfaceFlinger | "SurfaceViews are currently not supported, but will be, in future." Google's APA query measures SurfaceFlinger's display frames, not the game layer |
| Android GPU Inspector | GPU counters, frame captures | Not usable on release builds | "Your Android app must be debuggable"; device must be on the supported list |
| Samsung GPUWatch | Overlay: "GPU work, resource allocation, processor status" | On-screen sanity check | Developer options › GPUWatch; Samsung's page lists devices only up to Android R; what its FPS number counts is not stated |
| Shizuku overlays (example: F-Droid FPS Meter 4.0, 28 Nov 2026) | Two sources: Choreographer ("Measures display refresh and vsync pace") or SurfaceFlinger via Shizuku | Live number without a PC | A Choreographer counter shows the display cadence, not the game's frames; use the SurfaceFlinger mode |
| Banana Native overlay and log | Frame rate, frame time, GPU time a frame, throttle dot, CPU caps; log lines `frame step: …`, `[vk] pace` every 5000 ms (interval shares, GPU busy and span p50/p90, thermal status and headroom, panel refresh), `present latency:`, `[longframe]` | Game frames (not generated ones); step-down events; Settings → Share log | `[vk] pace` is marked "diagnostic, not phone-checked" |
| GameNative performance HUD, `PowerTuner` logcat, fpscap JSONL | Frame stats in base units (`frameSampleStride` = LSFG multiplier), cap changes, "Limiting factor" | Cap changes and base rate | Stutter definition of its Optimize verdict not read |
| Game Booster overlay, GameBench | not found | - | no primary source reached |

Distortions to control:
- Frame generation: SurfaceFlinger counts presented images. Prove the floor with frame generation off, or take the game rate from the app's own log.
- gamescope inside GameNative: SurfaceFlinger sees the compositor's surface. GameNative's code mentions a "repeated-frame input" for gamescope sessions, so a layer may be re-presented without a new game frame (inference). Check once: at a known cap the layer's fps must equal the cap and the HUD.
- Captures: Banana Native's doc found 125-135 ms spikes at in-window screenshots on its Mac route. No screenshots or screen recording inside a measured window.
- Warm-up: leave the first minute out, as Android vitals does.

### Recipe

1. Before: Motion smoothness Adaptive, power saving off, frame generation off, no recording, bare phone, same start temperature; note app version and build.
2. Start the game, reach the scene, wait 60 s.
3. `adb shell dumpsys SurfaceFlinger --timestats -clear -enable`.
4. Run the kit's bench (`--latency` polled every 1 s) for 20-30 minutes on a fixed route.
5. Every 5 minutes and at the end: `adb shell dumpsys SurfaceFlinger --timestats -dump`, keep the game layer's block; at the end `-disable`.
6. Pull the app's log (Banana Native: Share log; GameNative: logcat `PowerTuner` and the fpscap JSONL).
7. Per minute: median, share over 37.5 ms, P99, P99.9, max, hitches over 66.7 ms; from timestats: share over 34 ms and share at 50 ms or more; from the app log: step-down events.
8. Judge against the strict or practical definition; repeat once; the two runs must agree within 5 % (kit rule) and the last five minutes must match minutes 2-6.

## Adaptive caps

- `PowerManager.getThermalHeadroom(forecastSeconds 0-60)`: 1.0 = `THERMAL_STATUS_SEVERE`; "there is no benefit to calling this function more frequently than about once per second" (NaN when called far more often). The ADPF guide's rule for older devices: "You shouldn't call it more than once every 10 seconds." Fallback heuristics there: 0.85 light, 0.95 moderate, over 1.0 severe. `getThermalHeadroomThresholds()` (API 35) gives the device's own map; a headroom listener is API 36.
- CPU and GPU headroom: `SystemHealthManager.getCpuHeadroom` / `getGpuHeadroom` (API 36), range 0-100 where 0 means no more resources, `UnsupportedOperationException` when the device lacks it. Samsung support: not found.
- Performance hints with GPU time: Banana Native reports CPU and GPU time with `APerformanceHint_reportActualWorkDuration2` and, from API 36, creates the session with `ASessionCreationConfig_setGraphicsPipeline`. Its doc records a trap: reports equal to the present period "always read on target", which keeps a game at 20 fps; on the Odin 3 the system moved the GPU's `max_pwrlevel` cap with those reports.
- Banana Native has no confirmed thermal cap on Android (the wiki: "Whether this applies on Android is **not confirmed**"); its throttle dot turns yellow at headroom 0.85 and red at 1.0.
- GameNative: adaptive cap as above; v1.4.1 adds **Optimize** ("make games run at smoother, higher FPS with less heat", PR #2363) with "fps hold" steps (PR #2500, 25 Nov) and a stutter judgement (PR #2539, merged 30 Nov 2026); definitions not read.
- Google's own figure for the OS-level FPS throttle: "up to a 50% GPU power reduction and a 20% system power reduction" (vendor statement, device not named).

## Claims

Grades: MF7 measured-fold7, MF7O measured-fold7-other, MSS measured-same-soc, MOD measured-other-device, DOC read-in-source-or-docs, VS vendor-statement, CR community-report, INF inferred, UL unverified-lead. Dates are the source's own; "read 2 Dec 2026" means undated.

| id | Statement | Value | Grade | Source | Source date | Device / conditions |
|---|---|---|---|---|---|---|
| 01 | Android vitals slow session: more than 25 % of frames slow; slow = 50 ms (20 FPS) or 34 ms target (30 FPS); monitoring starts after 1 min | 25 %; 50 ms; 34 ms; 60 s | DOC | https://developer.android.com/games/optimize/vitals/slow-session | read 2 Dec 2026 | Play, all devices |
| 02 | Play's quality bar is 30 FPS; the 30 FPS slow-session metric tolerates variability | 30 FPS; 25 % | VS | https://support.google.com/googleplay/android-developer/answer/9844486 | read 2 Dec 2026 | Play |
| 03 | Vitals frame data is SurfaceFlinger's present-to-present histogram of any layer owned by the app | - | DOC | https://developers.google.com/play/developer/reporting/reference/rest/v1beta1/vitals.slowrenderingrate | read 2 Dec 2026 | Play |
| 04 | Google's guide: track average, P90 FPS and P99 FPS; computed from the timestats histogram | example avg 60, P99 15 FPS (66.6 ms) | DOC | https://developer.android.com/games/optimize/framerate | read 2 Dec 2026 | general |
| 05 | No single definition of "1 % low": frame-count percentile, average of the slowest 1 %, or time-based integral | - | DOC | https://www.capframex.com/blog/post/Explanation%20of%20different%20performance%20metrics | 31 May 2020, updated 10 Aug 2022 | PC tool |
| 06 | Proposed strict and practical definitions of "maintains at least 30 fps" (see Definitions) | strict: late (> 37.5 ms) ≤ 1 % per minute, P99.9 ≤ 50 ms, no step-down; practical: late ≤ 5 % overall, ≤ 10 % per minute, P99 ≤ 50 ms | INF | this file, from 01, 04, 05 and kit/f7kit/stats.py | 2 Dec 2026 | 30 cap, 120 Hz |
| 07 | Under a cap the average only falls; 25 % of frames at 50 ms (the vitals line) is 26.7 fps average | 26.7 fps | INF | arithmetic on 01 | 2 Dec 2026 | 30 cap |
| 08 | The kit's verdict (median ≥ target - 1, 1 % low ≥ half the median) passes a 30-cap run whose slowest 1 % are 66.7 ms | 15 fps 1 % low passes | INF | kit/f7kit/stats.py | 30 Nov 2026 | kit |
| 09 | Even frame rates at 120 Hz per Android docs: 120, 60, 40, 30 (throttling); Swappy list 120/90/60/45/40/30 with rate switching | - | DOC | https://developer.android.com/games/optimize/adpf/gamemode/fps-throttling ; https://developer.android.com/games/sdk/frame-pacing | read 2 Dec 2026 | general |
| 10 | Unpaced 30 fps on 60 Hz gives 49/16/33 ms frames; Swappy cures it with presentation timestamps and sync fences | 49, 16, 33 ms | DOC | https://developer.android.com/games/sdk/frame-pacing | read 2 Dec 2026 | general |
| 11 | Android ARR (15+) uses discrete steps that divide the panel's TE rate; needs OEM Composer3 `vrrConfig`; `hasArrSupport()` is API 36 | - | DOC | https://source.android.com/docs/core/graphics/arr ; https://developer.android.com/about/versions/16/features | read 2 Dec 2026 | platform |
| 12 | Fold 7 panels: 120 Hz LTPO, seen down to 24 Hz; Standard mode caps at 60 Hz | 24-120 Hz; 60 Hz | CR | https://www.gsmarena.com/samsung_galaxy_z_fold7-review-2856p3.php | 2025 review, date not shown | Fold 7, launch firmware, method not stated |
| 13 | One UI 9 beta added 20, 26.67 and 40 Hz modes on S24 Ultra / S25 / S25 Ultra; Fold 7 not named | 20, 26.67, 40 Hz | CR | https://www.sammobile.com/news/one-ui-9-brings-a-minor-feature-that-can-help-improve-battery-life-of-galaxy-devices/ | 7 Sep 2026 | S24/S25, user-spotted |
| 14 | Game Booster "Gaming motion smoothness" offers 60 or 120 Hz only and does not affect games with their own refresh setting | 60 / 120 Hz | CR | https://www.gsmarena.com/one_ui_7_changes_refresh_rate_settings_for_games-news-65755.php | 16 Dec 2024 | One UI 7 beta |
| 15 | Samsung LTPO panels appear to run fixed discrete modes rather than continuous VRR for games; Fold 7 ARR support not found | - | INF | from 11, 12, 13 | 2 Dec 2026 | Fold 7 |
| 16 | SurfaceFlinger picks a refresh rate that is a multiple of the layers' requested rates; battery saver restricts refresh to 60 Hz or lower (AOSP policy) | 24 + 60 → 120 Hz | DOC | https://source.android.com/docs/core/graphics/multiple-refresh-rate | read 2 Dec 2026 | AOSP |
| 17 | Banana Native sets the window rate with `ANativeWindow_setFrameRate`; an LTPO panel followed it to 30 Hz; hold is 5000 ms | 5000 ms; 29-46 panel switches per 3 min before | DOC | https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/raw/branch/android/docs/reference/frame-rate.md | read 2 Dec 2026 | Honor PNM-N49 (Adreno 840); fix "Not yet checked on the phone" |
| 18 | Android has a no-root per-app FPS cap: `device_config put game_overlay <pkg> mode=2,fps=..` and `cmd game set --fps n <pkg>`; values 30/40/45/60/90/120; game category required; app can opt out. *Corrected 3 Dec 2026 ([Adreno 830 report](../../adreno-830/README.md), section 5.2):* in AOSP's code `cmd game set --fps` makes a top-priority frame-rate vote for the app's visible layers and stops Android's global touch boost; whether that caps a Vulkan app's frame rate or only sets the panel's rate is not shown in the code read | 30, 40 at 120 Hz | DOC | https://developer.android.com/games/optimize/adpf/gamemode/fps-throttling ; https://android.googlesource.com/platform/frameworks/base/+/refs/heads/main/services/core/java/com/android/server/app/GameManagerShellCommand.java | read 2 Dec 2026 | Android 13+; One UI 9 behaviour not found |
| 19 | GameNative's manifest declares `android:isGame="true"` and `android:appCategory="game"` | - | DOC | https://raw.githubusercontent.com/utkarshdalal/GameNative/master/app/src/main/AndroidManifest.xml | master, read 2 Dec 2026 | GameNative |
| 20 | Google: the FPS throttle can cut GPU power up to 50 % and system power up to 20 % | 50 %; 20 % | VS | https://developer.android.com/games/optimize/adpf/gamemode/fps-throttling | read 2 Dec 2026 | device not named |
| 21 | Limiter latency on PC: in-game none, RTSS up to 1 frame, legacy NVIDIA driver limiter 2 frames (2 to 3.5 with G-SYNC) | 0 / 1 / 2+ frames | MOD | https://blurbusters.com/gsync/gsync101-input-lag-tests-and-settings/11/ | 20 Jun 2017, modified 29 Nov 2026 | PC, Overwatch, high-speed camera |
| 22 | Steam Deck's compositor limiter (2022): 31.8 ms uncapped, 75.8 ms at a 60 cap, 145.9 ms at a 30 cap; an in-game cap added none | +114 ms at 30 | MOD | https://wccftech.com/steam-deck-framerate-limiter-adds-substantial-input-latency-new-report-suggests/ | 2 May 2022 | Steam Deck, SteamOS 3.2 beta, one tester |
| 23 | DXVK 3.0 removed `DXVK_FRAME_RATE` and recommends external limiters as smoother; `dxvk.maxFrameRate` remains | - | DOC | https://github.com/doitsujin/dxvk/releases | 25 Jun 2026 | DXVK |
| 24 | DXVK 3.2 paces `dxvk.maxFrameRate` with `VK_EXT_present_timing`; needs VSync on and gamescope WSI or Wayland Proton | - | DOC | https://github.com/doitsujin/dxvk/releases/tag/v3.2 | 26 Nov 2026 | DXVK |
| 25 | GameNative's default DXVK is not 3.2: v1.4.0 manifest lists 3.1.1; kit records the container default 2.4.1-gplasync | 3.1.1; 2.4.1 | DOC | https://github.com/utkarshdalal/GameNative/releases/tag/v1.4.0 ; kit/manifests/gtav-legacy.json | 6 Nov 2026; 30 Nov 2026 | GameNative |
| 26 | GameNative's X11 limiter is a Present-extension back-pressure limiter on the Choreographer vsync, 0.7 ms early fire, CPU pacer fallback | 0.7 ms | DOC | https://raw.githubusercontent.com/utkarshdalal/GameNative/master/app/src/main/java/com/winlator/xserver/extensions/PresentExtension.java | master, read 2 Dec 2026 | GameNative, X11 renderer |
| 27 | Under gamescope GameNative enforces a cap below the panel rate with a gate on the real vblank grid; a regression (cap 20 ran at 40-50 fps on 120 Hz) was fixed in payload 20261103.7 | - | DOC | https://github.com/utkarshdalal/GameNative/pull/2484 | merged 22 Nov 2026 | GameNative gamescope; MGS V on a 120 Hz device |
| 28 | GameNative v1.4.1 carries a further gamescope fps-limit fix; gamescope is the default renderer on Adreno since v1.4.0 | v1.4.1; v1.4.0 | DOC | https://github.com/utkarshdalal/GameNative/releases/tag/v1.4.1 ; https://github.com/utkarshdalal/GameNative/releases/tag/v1.4.0 | 25 Nov 2026; 6 Nov 2026 | GameNative |
| 29 | GameNative's adaptive cap runs a 1 s cycle, steps down only when the tuner has nothing left, and drives the same limiter as the quick menu | 1000 ms | DOC | https://raw.githubusercontent.com/utkarshdalal/GameNative/master/app/src/main/java/app/gamenative/powercontrol/AdaptiveFpsCapController.kt | master, read 2 Dec 2026 | GameNative |
| 30 | GTA V's VSync has a Half Refresh Rate option; under gamescope the guest sees the panel's mode, so Half is likely 60 fps on a 120 Hz Fold 7, not 30 | 60 vs 30 fps | INF | https://www.pcgamingwiki.com/wiki/Grand_Theft_Auto_V ; PowerManager.kt (`panelRefreshHz`) ; PR #2484 ("selecting mode 1280x960@120Hz") | wiki page 27 Nov 2026 | to be checked on the phone |
| 31 | Recommended GTA V placement: in-game VSync Off, launcher limiter 40 (or 30), gamescope, v1.4.1+, adaptive ladder on divisors | 40 / 30 | INF | from 21-30 and kit/gamenative/README.md | 2 Dec 2026 | Fold 7, 120 Hz |
| 32 | At a 40 cap a one-refresh miss is 33.3 ms (30 fps); at a 30 cap it is 41.7 ms (24 fps); in Banana's frame step it is 50 ms (20 fps). *Corrected 3 Dec 2026 (chain D7.33):* in Banana Native at a 30 cap a late frame also shows at the panel's next refresh, 41.7 ms at 120 Hz; 50 ms (20 fps) is a 60 Hz panel's next refresh, or a hold of 3 vsyncs, which comes only from a 60 cap | 33.3 / 41.7 / 50.0 ms | INF | arithmetic on 09, 27, 33 | 2 Dec 2026 | 120 Hz |
| 33 | Ocarina's frame limit in Banana Native is the frame step's cap: 60, 30 or 20 fps; 45 and 40 are held at 30; below 20 the limiter waits | 60 / 30 / 20 fps | DOC | https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/raw/branch/android/docs/reference/frame-rate.md ; https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/wiki/Settings-Performance | read 2 Dec 2026; wiki 22 Nov 2026 | Banana Native, Ocarina v131072 |
| 34 | The cap is engine-level: the app writes it into the game's own limiter; the frame step paces the presents | - | DOC | same wiki and doc | 22 Nov 2026 | Banana Native |
| 35 | Frame-step rule: late = more than 1.7 ms past the hold; three late in a row plus a late average over 30 frames raise the hold; at a 30 cap that means steady frames over about 35 ms show at 20 fps | 1.7 ms; 30 frames; about 35 ms | DOC + INF | frame-rate.md (rule); the 30-cap reading is inferred | read 2 Dec 2026 | rule checked in `t_fstep`, Mac reports |
| 36 | With no limit Ocarina's profile targets 60 and the host steps 60/30/20 itself | - | DOC | frame-rate.md | read 2 Dec 2026 | Ocarina profile |
| 37 | New present path in v0.3.52-preview; present latency p50 96-102 → 50-54 ms (Orbitals), 14.1-14.5 ms (DKB) | 50-54 ms; 14.1-14.5 ms | MOD | https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/604 | in release of 23 Nov 2026 | AYN Thor, SD 8 Gen 2, Turnip |
| 38 | **Keep GPU clock up**: Ocarina started at 20 fps in 1 of 6 starts; with it 30 fps in 6 of 6, GPU 1036 vs 864 MHz; costs 572 → 986 MHz in menus | 6/6 vs 5/6 | MSS | frame-rate.md ; wiki Settings-Performance | read 2 Dec 2026 | AYN Odin 3, Adreno 830, Qualcomm driver v800.72 |
| 39 | On that phone the system caps the GPU (`max_pwrlevel`, level 5 = 734 MHz) and moves the cap with ADPF reports; menu frames walked it to 389-525 MHz in 5 of 6 runs | 734 MHz; 389-525 MHz | MSS | frame-rate.md | read 2 Dec 2026 | AYN Odin 3 |
| 40 | A 30 fps cap was held with the GPU at 342 MHz instead of 832 MHz after the floor default changed | 832 → 342 MHz, 30.1 fps | MSS | frame-rate.md | 26 Nov 2026 | REDMAGIC Astra, Adreno 830, Android 16, Turnip Gen8 V39, Xenoblade X |
| 41 | GPU clock floor and power hint follow an active cap since v0.3.50: less heat at a 30 or 40 cap | - | DOC | https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/releases | 21 Nov 2026 | Banana Native |
| 42 | A 30 fps frame limit halved the temperature rise of an uncapped 32-38 fps run | 12 C vs 23 C | MOD | frame-rate.md | read 2 Dec 2026 | phone and game not named in the passage |
| 43 | Banana Native's own measurement sources: overlay, `frame step:` lines, `[vk] pace` every 5000 ms, `present latency:` | 5000 ms | DOC | frame-rate.md ; wiki Settings-Performance | read 2 Dec 2026 | `[vk] pace` not phone-checked |
| 44 | Throttle dot: yellow at thermal status light, headroom ≥ 0.85 or main cluster under 85 % of top clock; red at moderate, headroom ≥ 1.0 or under 65 % | 0.85; 1.0; 85 %; 65 % | DOC | https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/wiki/Heat-and-Battery | 22 Nov 2026 | Banana Native |
| 45 | Ocarina, Link's house: 38-39 fps warm, 30-33 fps at thermal status 2; Castle Town can drop below 30 on Qualcomm's driver while shaders build; slow on Turnip | 38-39; 30-33 fps | MOD | wiki Heat-and-Battery ; releases v0.3.50 | 22 Nov 2026; 21 Nov 2026 | single runs, phone not named |
| 46 | Banana Native has no confirmed thermal cap on Android (the iPhone/Mac host caps to 30 at thermal state serious) | - | DOC | wiki Heat-and-Battery ; frame-rate.md | 22 Nov 2026 | Banana Native |
| 47 | Frame generation: SurfaceFlinger counts generated images (24.7 game vs 48.4 presented; gaps 65 % at 8 ms, rest 34-42 ms); cost about 3 game fps (22 → 18.7) | 24.7 vs 48.4; -3.3 fps | MOD | frame-rate.md | 10 Nov 2026 and later | Honor PNM-N49; Orbitals on a fork branch |
| 48 | In-window screenshots cause 125-135 ms frame spikes | 125-135 ms | MOD | frame-rate.md | read 2 Dec 2026 | Mac route |
| 49 | Banana Native changed lead maintainer on 30 Nov 2026; repository path is now Wick3dPhant0m/BananaNative (old path redirects); next release installs as a new app, at least two weeks after v0.3.54 | v0.3.54, 28 Nov 2026 | DOC | https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/releases | 28 Nov 2026 | Banana Native |
| 50 | `--latency` reads a 128-record ring per layer (127 printed): desired present, actual present, frame ready | 127 frames = 4.2 s at 30 fps | DOC | https://android.googlesource.com/platform/frameworks/native/+/refs/heads/main/services/surfaceflinger/FrameTracker.cpp | AOSP main, read 2 Dec 2026 | Android |
| 51 | `--timestats` gives per-layer totalFrames, averageFPS and a presentToPresent histogram; it is Google's documented way to compute slow-frame shares | buckets 1 ms to 34, 2 ms to 50, 4 ms to 150, 50 ms to 1000 | DOC | https://developer.android.com/games/optimize/vitals/slow-session | read 2 Dec 2026 | Android |
| 52 | `gfxinfo framestats` covers HWUI frames and not a Vulkan SurfaceView game | - | INF | https://developer.android.com/topic/performance/rendering/inspect-gpu-rendering | read 2 Dec 2026 | Android |
| 53 | Perfetto FrameTimeline needs Android 12+, its doc says SurfaceViews are not supported; Google's APA query measures SurfaceFlinger's display frames | - | DOC | https://perfetto.dev/docs/data-sources/frametimeline ; https://developer.android.com/games/optimize/framerate | read 2 Dec 2026 | Android |
| 54 | AGI needs a debuggable app and a supported device | - | DOC | https://developer.android.com/agi/start | read 2 Dec 2026 | Android 11+ |
| 55 | GPUWatch is enabled in Developer options; Samsung's device table ends at Android R | - | VS | https://developer.samsung.com/galaxy-gamedev/gpuwatch.html | read 2 Dec 2026 | Samsung |
| 56 | A Shizuku overlay can read SurfaceFlinger; a Choreographer counter shows the display's pace | v4.0 | DOC | https://f-droid.org/en/packages/com.rdevzph.fpsmeter/ | 28 Nov 2026 | Android 8+ |
| 57 | GameNative keeps HUD frame stats in base units under frame generation (`frameSampleStride`) and has a "Limiting factor" HUD toggle | - | DOC | https://raw.githubusercontent.com/utkarshdalal/GameNative/master/app/src/main/java/app/gamenative/powercontrol/PowerManager.kt ; releases v1.4.0 | master, read 2 Dec 2026 | GameNative |
| 58 | Under gamescope the measured layer may include repeated frames; validate the layer against a known cap | - | INF | PowerManager.kt ("the tuner's repeated-frame input") | read 2 Dec 2026 | GameNative gamescope |
| 59 | Thermal headroom: 1.0 = severe; forecast 0-60 s; about one call a second at most (10 s on older devices); thresholds API 35; fallback heuristics 0.85 / 0.95 / 1.0 | - | DOC | https://developer.android.com/reference/android/os/PowerManager ; https://developer.android.com/games/optimize/adpf/thermal | read 2 Dec 2026 | Android |
| 60 | CPU and GPU headroom APIs exist from API 36 (0-100), optional per device; Samsung support not found | 0-100 | DOC | https://developer.android.com/reference/android/os/health/SystemHealthManager | read 2 Dec 2026 | Android 16+ |
| 61 | Banana Native reports CPU and GPU time to a performance-hint session; reports equal to the present period always read on target and can hold 20 fps | - | DOC | frame-rate.md | read 2 Dec 2026 | Banana Native; "no measured symptom yet" for the first part |
| 62 | GameNative v1.4.1 adds Optimize with "fps hold" steps and a stutter judgement (changed 30 Nov 2026) | - | DOC | https://github.com/utkarshdalal/GameNative/pull/2363 ; /pull/2500 ; /pull/2539 | 11, 25 and 30 Nov 2026 | titles only; definitions not read |
| 63 | A scene of about 25,000 draws takes 50 ms a frame (20 fps) on an Adreno 830 whatever the temperature | 50 ms | MSS | frame-rate.md | read 2 Dec 2026 | game not named in the passage |

## Levers

| Lever | How to apply on a Fold 7 | Expected effect on a 30 fps floor | Grade | Risk |
|---|---|---|---|---|
| Banana Native Frame rate cap 30 | Game page › Performance › Speed › Frame rate cap: 30 (or in-game panel › Performance) | Even 33.3 ms frames from the engine's own step; less heat than the 60 target | DOC | A scene costing over about 35 ms shows at 20 fps, not 25-28 |
| Do not pick 40 or 45 for Ocarina | same row | None: held at 30 | DOC | Wasted test time |
| Keep GPU clock up | Game page › Performance › Speed › Keep GPU clock up: on, only if a start sticks at 20 fps after a menu | 30 fps in 6 of 6 starts instead of 5 of 6 on an Odin 3 | MSS | Warmer in menus (about 570 → 990 MHz); Samsung's kernel may not show the trap |
| Frame generation off while proving the floor | Banana Native: Frame generation off; GameNative: LSFG off | Counts stay honest; no 3 fps base loss | MOD | None |
| GameNative limiter at 40 | v1.4.1+, gamescope renderer; quick menu frame limiter 40; in-game VSync Off | A one-refresh miss is still 33.3 ms | INF | 40 may not be sustainable for 30 minutes on a bare phone; then 30 |
| Adaptive FPS cap on a divisor ladder | Power control: Adaptive FPS cap on with user cap 40 (official: 40, 30, 20) or the kit's build | Step-downs stay even; first step-down is still 30 | DOC | Official build with user cap 30 steps to 22 fps (uneven) |
| Check what VSync Half does | In GTA V's Graphics menu, read the refresh rate list, then test Half | Avoids a wrong assumption (30 vs 60) | INF | None |
| OS-level FPS cap | `adb shell cmd game set --fps 40 <package>`; undo with `cmd game reset <package>` (or `device_config put game_overlay …`) | A second, compositor-side cap on divisors of 120. *Corrected 3 Dec 2026 ([Adreno 830 report](../../adreno-830/README.md), section 5.2):* the code shows a top-priority frame-rate vote for the app's layers, not a proven frame cap for a Vulkan app; check it with `adb shell dumpsys SurfaceFlinger \| grep -A1 GameFrameRateOverrides` | DOC | Unknown on One UI 9; two limiters stack to the lower rate; Banana Native's manifest not read (*corrected 3 Dec 2026 ([verification](verification/cross-pacing-measurement.verify.md), new finding 2):* read on 2 Dec: it declares `android:appCategory="game"`) |
| DXVK 3.2 present-timing limiter | Container with DXVK ≥ 3.2, `DXVK_CONFIG="dxvk.maxFrameRate=40"`, in-game VSync On, gamescope | Possibly as even as the gate, inside the translation layer | DOC | Needs gamescope WSI timing support in GameNative's build: not verified; VSync On changes latency |
| Keep the panel at 120 Hz | Display › Motion smoothness: Adaptive; power saving off | 40, 30, 24, 20 all divide evenly | CR / DOC | At 60 Hz a 40 cap judders |
| Add timestats to the bench | `dumpsys SurfaceFlinger --timestats -clear -enable`, `-dump` every 5 min, `-disable` | A second proof of the slow-frame share, the same data Play uses | DOC | Cumulative; needs layer filtering |
| Tighten the kit verdict | Add late-frame share (> target + half a refresh), P99.9 and step-down count | Stops a 20 fps tail from passing | INF | None |
| No captures in the window | No screenshots or screen recording while measuring | Avoids 125-135 ms artefacts | MOD | None |

## Contradictions with the earlier reports

- Report 07 (pacing) proposed a 24 fps step for the Switch 2 runner as a better fallback than 20. Banana Native's frame-rate reference says a frame-step game takes whole 60 Hz vsyncs only (60, 30, 20) and holds any limit between them at the rate below. A 24 fps step is not available to Ocarina without changing game speed.
- Digest and `kit/manifests/oot-switch2.json` list valid caps 60/30/20/15 (from Swap2-Native's README). In Banana Native's wiki of 22 Nov 2026 Ocarina's list is 60/45/40/30/20, where 45 and 40 are held at 30; 15 belongs to other games' lists.
- Reports 01 and 02 and the GTA manifest say "VSync Half locks 30 fps". That was measured before gamescope on a Snapdragon 8 Gen 2. Half means half the refresh rate the game sees; under gamescope on a 120 Hz panel that is probably 60 fps (inferred, unverified).
- Reports 03, 06 and 11 list `dumpsys gfxinfo` beside SurfaceFlinger as a frame source. gfxinfo covers HWUI frames; for these Vulkan games it gives none, and SurfaceFlinger's per-layer data is one source beside the apps' own (Banana Native's `fps:` lines, GameNative's run metrics) (inferred; the docs page says only that the tool does not work with NDK apps; corrected 5 Dec 2026). The kit already uses `--latency`.
- Report 11, row 6, uses "Keep GPU clock up" only while thermal headroom is below a threshold. Banana Native documents it as a per-game switch against a menu-induced GPU cap, default off, with a heat cost; it is not tied to headroom.
- Report 08 (from Linuxiac) on DXVK 3.2: confirmed from DXVK's own release notes, no contradiction. Addition: it is not GameNative's default DXVK.
- The kit's pass rule (report 03 section 4.2) is too loose for a capped floor (claim 08).

## Dead ends

- Fold 7 on One UI 9: `Display.hasArrSupport()`, the refresh mode list, behaviour when a SurfaceView asks for 30 fps. No source; SamMobile names S24, S25 and S26 only.
- Whether One UI 9 applies `game_overlay` FPS interventions or Game Booster overrides them. No source; Samsung community threads appeared only as snippets (One UI 7 beta "Game Booster FPS toggle limits games to 60 FPS": unverified-lead).
- Samsung's own statements on ADPF, thermal headroom or CPU/GPU headroom: searches returned only Google's pages.
- Samsung Game Booster's overlay and GameBench's method: no primary page reached.
- Digital Foundry and GamersNexus definition pages: not opened (budget). NVIDIA FrameView's "average of the slowest 1 %" appeared only in a snippet: unverified-lead.
- Tom's Hardware's Steam Deck article returned no body; Wccftech's quote of the same test was used. Current SteamOS limiter latency: not searched further.
- Latency of GameNative's limiter: no measurement found.
- GameNative Optimize's stutter definition: PR pages carry titles only.
- Banana Native's AndroidManifest (game category) and whether GameNative calls `Surface.setFrameRate`: not read.
- Android's "game default frame rate override" property: not verified in this session (memory only): unverified-lead.
- `www.gsmarena.com` and `www.sammobile.com` are outside this session's allowed network for the built-in fetch; both were read through the research server instead. Several multi-query research calls timed out.

## Open questions

1. Under GameNative's gamescope on the Fold 7, which refresh rate does GTA V list, and what do VSync On and Half give?
2. Does `dumpsys SurfaceFlinger --latency` on GameNative's gamescope surface count repeated frames? (Cap at 30 and compare with the HUD.)
3. Does `cmd game set --fps` take effect on One UI 9 for GameNative and Banana Native, and does it pace better or worse than the app's own limiter?
4. When Banana Native asks for 30 fps, does the Fold 7's panel switch to a 30 Hz mode, and does that change touch or controller latency?
5. Does the Fold 7's kernel move the GPU's `max_pwrlevel` with ADPF reports as the Odin 3 does (is `/sys/class/kgsl/kgsl-3d0/max_pwrlevel` readable from adb shell on Samsung)?
6. How much input delay does GameNative's gate add at 30 and 40 fps (240 fps camera)?
7. Does GameNative's gamescope build expose present timing so that DXVK 3.2's limiter can be tried?
8. What cost margin does Ocarina have against the 35 ms line in Hyrule Field on the Fold 7 after 20 minutes?

## Sources

- Android Developers, Slow Sessions: https://developer.android.com/games/optimize/vitals/slow-session (read 2 Dec 2026)
- Android Developers, Frame Rate: https://developer.android.com/games/optimize/framerate (read 2 Dec 2026)
- Play Console Help, Android vitals: https://support.google.com/googleplay/android-developer/answer/9844486 (read 2 Dec 2026)
- Play Developer Reporting API, vitals.slowrenderingrate: https://developers.google.com/play/developer/reporting/reference/rest/v1beta1/vitals.slowrenderingrate (read 2 Dec 2026)
- Android Developers, Game Mode interventions and FPS throttling: https://developer.android.com/games/optimize/adpf/gamemode/gamemode-interventions ; https://developer.android.com/games/optimize/adpf/gamemode/fps-throttling (read 2 Dec 2026)
- AOSP, GameManagerShellCommand.java (main): https://android.googlesource.com/platform/frameworks/base/+/refs/heads/main/services/core/java/com/android/server/app/GameManagerShellCommand.java (read 2 Dec 2026)
- AOSP, FrameTracker.h/.cpp (main): https://android.googlesource.com/platform/frameworks/native/+/refs/heads/main/services/surfaceflinger/FrameTracker.cpp (read 2 Dec 2026)
- Android Developers, Frame Pacing library: https://developer.android.com/games/sdk/frame-pacing (read 2 Dec 2026)
- AOSP docs, Adaptive refresh rate; Multiple refresh rate: https://source.android.com/docs/core/graphics/arr ; https://source.android.com/docs/core/graphics/multiple-refresh-rate (read 2 Dec 2026)
- Android 16 features: https://developer.android.com/about/versions/16/features (read 2 Dec 2026)
- Android Developers, Frame rate (media): https://developer.android.com/media/optimize/performance/frame-rate (read 2 Dec 2026)
- Android Developers, Thermal API: https://developer.android.com/games/optimize/adpf/thermal ; PowerManager and SystemHealthManager references (read 2 Dec 2026)
- Perfetto, FrameTimeline: https://perfetto.dev/docs/data-sources/frametimeline (read 2 Dec 2026)
- Android GPU Inspector quickstart: https://developer.android.com/agi/start (read 2 Dec 2026)
- Samsung Developer, GPUWatch: https://developer.samsung.com/galaxy-gamedev/gpuwatch.html (read 2 Dec 2026)
- Banana Native (project home as named by the project; old path git.eden-emu.dev/moceure/BananaNative redirects here): releases https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/releases (v0.3.54, 28 Nov 2026); `docs/reference/frame-rate.md` on branch `android`; wiki pages Settings-Performance, Side-Panel-In-Game, Heat-and-Battery (22 Nov 2026), Home (28 Nov 2026); PRs #604 and #548
- GameNative: releases v1.4.1 (25 Nov 2026) and v1.4.0 (6 Nov 2026); PRs #2484 (merged 22 Nov 2026), #2363 (11 Nov), #2500 (25 Nov), #2539 (30 Nov); master files AndroidManifest.xml, powercontrol/PowerManager.kt, powercontrol/AdaptiveFpsCapController.kt, winlator/xserver/extensions/PresentExtension.java (read 2 Dec 2026)
- DXVK releases: https://github.com/doitsujin/dxvk/releases (3.0, 25 Jun 2026; 3.2, 26 Nov 2026)
- Blur Busters, G-SYNC 101 p.11: https://blurbusters.com/gsync/gsync101-input-lag-tests-and-settings/11/ (20 Jun 2017, modified 29 Nov 2026)
- CapFrameX blog: https://www.capframex.com/blog/post/Explanation%20of%20different%20performance%20metrics (31 May 2020)
- Wccftech on the Steam Deck limiter: https://wccftech.com/steam-deck-framerate-limiter-adds-substantial-input-latency-new-report-suggests/ (2 May 2022)
- GSMArena, Galaxy Z Fold7 review p.3: https://www.gsmarena.com/samsung_galaxy_z_fold7-review-2856p3.php (2025)
- GSMArena news, One UI 7 game refresh setting: https://www.gsmarena.com/one_ui_7_changes_refresh_rate_settings_for_games-news-65755.php (16 Dec 2024)
- SamMobile, One UI 9 refresh modes: https://www.sammobile.com/news/one-ui-9-brings-a-minor-feature-that-can-help-improve-battery-life-of-galaxy-devices/ (7 Sep 2026)
- PCGamingWiki, Grand Theft Auto V: https://www.pcgamingwiki.com/wiki/Grand_Theft_Auto_V (page dated 27 Nov 2026)
- F-Droid, FPS Meter: https://f-droid.org/en/packages/com.rdevzph.fpsmeter/ (v4.0, 28 Nov 2026)
- Repository: kit/f7kit/stats.py, kit/f7kit/bench.py, kit/gamenative/README.md, kit/manifests/gtav-legacy.json, kit/manifests/oot-switch2.json, research/07-closing-open-challenges-banana-anka.md, research/08-claude-build-plan-fold7-runtime-layer.md, research/11-claude-fact-check-of-gemini-f7rk-unified.md (30 Nov 2026)
