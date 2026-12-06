# Frame generation and upscaling on an Adreno 830 phone: what can and cannot help hold 30 fps

Researcher notes, cross-cutting track. Written 2 December 2026. Every claim below comes from a page opened in this session or a file in the repository; anything else is graded `unverified-lead`.

## Summary

- **Frame generation never raises the rendered rate.** On both stacks it only adds displayed frames, costs GPU time, and holds the picture back by about one game frame (33 ms at a 30 fps base, 50 ms at 20, 67 ms at 15).
- **Banana Native (v0.3.54, 28 Nov 2026, still the latest release on 2 Dec) still needs the user's own `Lossless.dll`.** Two DLL-free generators exist only as open pull requests (#572 "Native FG", #703 "FSR 4.0.2 ML frame generation on the NPU"). Neither is released, and neither covers Ocarina on an Adreno 830 today.
- **Measured cost of LSFG in Banana Native is small in GPU time:** 1.75–1.93 ms per game frame at 2x on an Adreno 740 with Turnip, 2.50 ms on Qualcomm's driver. No Adreno 830 figure for LSFG exists; the open Native FG cost 4.6–4.7 ms per generated frame at 1080p on an Adreno 830 tablet.
- **Ocarina's own frame step is the trap.** It holds whole vsyncs (30 fps = 2, 20 fps = 3) and stays at 20 fps "until the frame costs under about 33 ms". The same-SoC AYN Odin 3 measured 30.0 ms of GPU time standing in Kokiri Forest, so 2–5 ms of frame generation can turn a rendered 30 into a rendered 20. *Corrected 3 Dec 2026 (chain D7.33, D7.34):* at a 30 cap the frame step never passes 2 vsyncs, so such frames show late, at the panel's next refresh (41.7 ms at 120 Hz, 50 ms at 60 Hz): an uneven 20 to 29 fps, not a rendered 20 [doc]. The hold rises to 3 vsyncs (20 fps) only from a 60 cap. Frame generation stays off while proving a floor.
- **A second trap is new:** an open PR reports that on Android 16/17 phones a pacing daemon read the 33.3 ms ADPF target and throttled presentation to 30 buffers a second with 2x generation on, "halving a 30 -> 60 fps game down to 15 -> 30 fps". Not tested on a Samsung phone.
- **The earlier "21–26 fps fell to 14.7" figure is one log from Banana 0.2.8 on a Xiaomi with an Adreno "850", not an 830.** The measured GPU cost cannot explain a fall that large; the step quantisation or the ADPF throttle can.
- **Upscaling in Ocarina buys 9–13 % of GPU time at most** (42.7 ms at Quality, 39.0 ms at Performance, 37.2 ms at the tester-only Max performance, Adreno 840). It is already the default. The game's own neural upscaler ("Native") costs 6 ms more and should stay off.
- **GameNative 1.4.x renders through gamescope with FSR, NIS, integer, nearest and linear scaling, and has LSFG at x2 or x3.** LSFG needs Lossless Scaling in the user's Steam library. Since v1.4.1 (25 Nov 2026) the FPS cap is honoured with LSFG on, so "cap 30, x2" should give 60 displayed on the 120 Hz panel (the PR's formula; not measured: claim 31). No cost or latency measurement on an Adreno 830 was found.
- **For GTA V, lowering the render resolution and letting gamescope scale is the only lever in this track that can raise the rendered rate**, and only in GPU-bound scenes. GTA V Enhanced's FSR 3 under VKD3D-Proton on Turnip is unverified.
- **OS level: nothing usable was confirmed.** Qualcomm lists Adreno Frame Motion Engine 2.x (AFME; *corrected 3 Dec 2026, [adreno-830](../../adreno-830/README.md):* the product page says 2.0, the 8 Elite brief Rev D, which covers the Fold 7's chip, 2.1; no public API either way) and Snapdragon GSR 2.0 for the Snapdragon 8 Elite, but no user switch is documented. Samsung documents a per-game "frame booster" setting without saying what it does.
- **Measuring a "30 fps floor" with frame generation on counts generated frames.** `dumpsys SurfaceFlinger --latency`, which the kit uses, read 60.0 frames a second for a 30 fps game. Run floor tests with generation off, or read the runner's own game-fps figure.

## Verdict per stack

| Stack | Upscaling / resolution | Frame generation |
|---|---|---|
| Ocarina in Banana Native | Helps the **rendered** rate a little (about 2–3.6 fps at a 22 fps base on an Adreno 840). Already applied by the Recommended card (Performance preset, SGSR 1). Nothing more to gain as a player. | **Displayed frames only.** Costs about 2–5 ms of GPU time per game frame and one game frame of latency. Near the 33 ms budget it can lower the rendered rate from 30 to 20. *Corrected 3 Dec 2026 (chain D7.33):* at a 30 cap to an uneven 20 to 29 fps, as late frames show at the panel's next refresh; not a step to 20. Off for any rendered-30 goal. |
| GTA V in GameNative | Can help the **rendered** rate where the GPU is the limit: render lower, gamescope scales up. Size of the gain on an Adreno 830 is not measured in any source found. No help where the CPU (FEX) is the limit. | **Displayed frames only.** LSFG x2 with a 30 cap shows 60. Below a steady 30 base it breaks every vendor's guidance. In-game FSR/DLSS frame generation in the Enhanced edition: DLSS is not available on Adreno; FSR frame generation under VKD3D-Proton on Turnip is unverified. |
| OS / vendor | No confirmed switch for an arbitrary app on a Fold 7. | No confirmed switch. A screen-capture overlay app exists (LSFG-Android) but adds 50–80 ms on top. |

## Claims

Grades: `measured-fold7`, `measured-fold7-other`, `measured-same-soc`, `measured-other-device`, `read-in-source-or-docs`, `vendor-statement`, `community-report`, `inferred`, `unverified-lead`. No claim reached `measured-fold7`: no measurement on a Galaxy Z Fold 7 was found for anything in this track.

| id | Statement | Value | Grade | Source | Source date | Device and conditions |
|---|---|---|---|---|---|---|
| 01 | Banana Native's frame generation is still Lossless Scaling's (LSFG) and needs the user's own `Lossless.dll` | 2x / 3x / 4x or a 60 / 90 / 120 target | read-in-source-or-docs | https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/docs/players/features.md | android branch, read 2 Dec 2026 | all devices |
| 02 | No Banana Native release after v0.3.54; the repository now lives at Wick3dPhant0m/BananaNative (the old moceure address redirects); the first new-team release comes "at least two weeks after" 28 Nov | v0.3.54, 28 Nov 2026; 678 commits on `android` since | read-in-source-or-docs | https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/releases | 28 Nov 2026, read 2 Dec 2026 | — |
| 03 | Open PR #572 "Native FG": a generator that uses the game's own motion vectors and depth at the DLSS call, needs no `Lossless.dll`, 2x only, per game, only Fire Emblem: Fortune's Weave profiled | open, 9 conflicting files on 2 Dec 2026 | read-in-source-or-docs | https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/572 | opened 22 Nov 2026 | — |
| 04 | Neither DLL-free generator (PR #572, PR #703) can be used for Ocarina on an Adreno 830 today: #572 covers only profiled games on the DLSS stand-in, #703 needs user-built Hexagon HTP v81 assets and was run only on Snapdragon 8 Elite Gen 5 | not available | inferred (from 03, 07, 23 and the Ocarina notes: Ocarina uses the game's own NDSR network, not the DLSS stand-in) | https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/572 | 22 Nov – 2 Dec 2026 | Ocarina, Adreno 830 |
| 05 | Native FG cost on an Adreno 740 | 2.62–2.73 ms GPU per generated frame; 30 → 60.0 frames/s for 15 min, thermal status 0 | measured-other-device | https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/572 | 22 Nov 2026 | AYN Thor, Adreno 740, Turnip T30, Fire Emblem, render 756x424, present 1280x720, 60 Hz |
| 06 | Native FG cost on an Adreno 830 | 4.6–4.7 ms per generated frame | measured-same-soc | https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/572 | 22 Nov 2026 | OnePlus Pad 3 (Adreno 830), stock Qualcomm driver, 1920x1080, a player's test on an earlier branch |
| 07 | Open PR #703: AMD FSR 4.0.2 ML frame generation on the Hexagon NPU, with no LSFG dependency; needs assets the user builds from Qualcomm's QAIRT SDK v2.47.0.260601 and AMD's FidelityFX SDK; written for HTP v81 | open; last commit 2 Dec 2026 | read-in-source-or-docs | https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/703 | 27 Nov – 2 Dec 2026 | Snapdragon 8 Elite Gen 5 only; the 8 Elite (Adreno 830) is untested |
| 08 | PR #703, cool tablet | 30.0–30.1 game fps → 60.2 presented; frame generation wall time 11.40 ms; present latency p50 / p90 56.5 / 64.9 ms | measured-other-device | https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/703 | 28 Nov 2026 | Lenovo Legion Y700 Gen 5, Snapdragon 8 Elite Gen 5, Adreno 840, Fire Emblem 960x540 → 1920x1080, thermal 0 |
| 09 | PR #703, 74-minute run on a bare phone: the 2x ratio held, the rendered base did not hold 30 | game fps 22.44 average / 22.40 median; presented 44.83; 17.4 % of samples under 20 fps; CPU recording 34.16 ms a frame | measured-other-device | https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/703 | 28 Nov 2026 | Xiaomi 2509FPN0BC, Snapdragon 8 Elite Gen 5, Turnip v27.0.0-R3, Fire Emblem, thermal status up to 3 |
| 10 | With 2x generation on a 30 fps game, leaving the ADPF target at 33.33 ms made Android 16/17 pacing daemons (named: Qualcomm/Xiaomi "Dolphin") throttle presentation to 30 buffers/s, halving the game to 15 fps; the fix is a commit inside open PR #703 and "Fixes both FSR 4 ML FG and LSFG" | 30 → 60 became 15 → 30 | read-in-source-or-docs (the PR author's own phone finding) | https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/703 | 27 Nov 2026 | Xiaomi, Snapdragon 8 Elite Gen 5, Android 17; Samsung not tested |
| 11 | LSFG GPU cost in Banana Native after PR #518 | 2x: 1.75–1.93 ms a game frame (Turnip), 2.50 ms (Qualcomm driver); 4x at 120 Hz: 3.96 ms (2.56 ms at flow 25 %); quality shader set at 2x: 8.5 ms | measured-other-device | https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/518 | merged 21 Nov 2026 | AYN Thor, Adreno 740, Donkey Kong Bananza, 1920x1080, flow 50 % |
| 12 | Banana's pacer floor is `DM_LSFG_MIN_FPS` (30) in target-rate mode; since PR #518 a game whose speed follows its frame rate generates as long as it keeps three quarters of its own rate | 30 fps floor; 3/4 rule | read-in-source-or-docs | https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/518 | merged 21 Nov 2026 | Ocarina is one of the "speed follows frame rate" games (wiki, Settings: Performance) |
| 13 | Setting names and behaviour: **Target frame rate** (Fixed, 60, 90, 120), **Frames per game frame** (2x, 3x, 4x, Fixed), **Motion estimation resolution** (25, 50, 75, 100 %); default off and 50 %; the picture is one game frame behind; no more generated frames than the refresh rate leaves room for; phone cost "not measured yet in this wiki" | — | read-in-source-or-docs | https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/wiki/Settings-Performance | page edited 22 Nov 2026 | all devices |
| 14 | Ocarina with a 30 cap and LSFG (multiplier 2, target 60) over two sessions of about 30 minutes: the screen showed 57–59 frames/s while the game rendered about 19–23. *Corrected 4 Dec 2026 (fact-check framegen-upscaling-14):* the place was the Spirit Temple with non-default settings (scale 2, vegetation off and more), and the two presented medians are two digests of the same first run; the warm second run has no presented figure | game fps median 18.9 / 19.7 (cold cache), 22.6 (warm); presented median 57.4 / 59.0; 15–20 fps in corridors (GPU 40–55 ms), locked 30 in light rooms (GPU 12–20 ms) | measured-other-device | https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/issues/626 | 23 Nov 2026 | AYN Thor, Adreno 740, Turnip Gen8 V32, Banana 0.3.51, thermal status 0 |
| 15 | The earlier "21–26 fps fell to 14.7 with frame generation" figure is one reporter's log medians on Banana 0.2.8 | 21 to 26 off; 14.7 on | measured-other-device | https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/wiki/Device-Reports | issues #97 / #98, about 10 Nov 2026 | Xiaomi M154FF, Android 17, Adreno "850 (as the reporter wrote it)", system driver |
| 16 | LSFG's GPU cost cannot explain claim 15: 21–26 fps is 38–48 ms a frame and 14.7 fps is 68 ms, a gap of 20–30 ms against a measured 2–4 ms cost. The fall matches a stepped cause: Ocarina's frame step moving to 4 vsyncs (15 fps), or the ADPF throttle of claim 10 | gap 20–30 ms vs cost 2–4 ms | inferred (from 10, 11, 15, 17) | https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/518 | — | — |
| 17 | Ocarina's frame step holds whole vsyncs: 30 fps = 2, 20 fps = 3; caps of 45 and 40 run at 30; with Hold 60 fps off it "holds 3 vsyncs (20 fps) until the frame costs under about 33 ms"; frame generation counts the limit's period as the game's. *Corrected 3 Dec 2026 (chain D7.33, D7.34):* the 3-vsync hold comes only from a 60 cap; at a 30 cap the hold never passes 2 vsyncs, and late frames show at the panel's next refresh, an uneven 20 to 29 fps [doc] | rendered rates 60 / 30 / 20 / 15. *Corrected 4 Dec 2026 (fact-check framegen-upscaling-17):* there is no 15 fps step (60, 30 or 20; below 20 the limiter waits); on the `android` branch after v0.3.54 the step-back fit `FSTEP_FIT` is 0.95, against 0.85 in v0.3.54 (chain D7.33) | read-in-source-or-docs | https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/dm/games/0400486024DEC000/README.md | android branch, entries dated 10–26 Nov 2026 | Ocarina |
| 18 | Same SoC, standing in Kokiri Forest at launcher defaults | GPU busy p50 30.0 ms; frame time p50 33.47 ms; 30.2 fps (pinned to two vsyncs at 60 Hz). A second same-day note gives the system driver about 38 ms / 24.5 fps there under other settings | measured-same-soc | https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/dm/games/0400486024DEC000/README.md | 26 Nov 2026 | AYN Odin 3 (Adreno 830; a dedicated gaming device, so its cooling is probably not a bare Fold 7's — not verified in this session), Qualcomm system driver 0x80320048, Android 15, Performance preset, Full vegetation off, warm shader cache, n = 3 |
| 19 | Ocarina's Resolution presets: **Quality** = window 1920x1080 and the game's own dynamic resolution; **Balanced** = 1920x1080 window, fixed 1280x720 scene; **Performance** = 1280x720 window, fixed about 960x540 scene; default Performance | — | read-in-source-or-docs | https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/wiki/Game-Zelda-Ocarina-of-Time | read 2 Dec 2026 | Ocarina |
| 20 | Resolution barely moves Ocarina's GPU time | Quality 42.7 ms (22 fps); Performance 39.0 ms (24.4 fps); Max performance 37.2 ms (25.6 fps, tester-only); Balanced no change | measured-other-device | https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/wiki/Getting-Higher-FPS | measured 12 Nov 2026; page edited 16 Nov 2026 | Adreno 840, Qualcomm 842.44, Kokiri Forest, phone below 45 °C at start |
| 21 | Upscaler in Ocarina: the game's own network (**Native**) is slower than the default **SGSR 1**; **Bilinear** changes nothing; the Upscaler row is hidden for Ocarina unless Tester settings are on | Native 48.7 ms vs 42.7 ms | measured-other-device | https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/wiki/Getting-Higher-FPS | 12 Nov 2026 | Adreno 840, Kokiri Forest |
| 22 | Ocarina's own dynamic resolution has ten levels (0.75 down to 0.33334 of the window); in Castle Town it dropped to 854x480 and GPU time fell only about 5 ms | 34–37 ms vs 38–41 ms | measured-other-device | https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/dm/games/0400486024DEC000/README.md | 12 Nov 2026 | "the phone", system driver (the author's Adreno 840 phone, not named in the passage) |
| 23 | Other Banana titles: games on the DLSS stand-in (Fire Emblem, Star Fox, Fast Fusion) offer **GSR 2 (smooth images)**, **FSR 1 (sharp, fast)**, **Bilinear (fastest, softest)**, **FSR 3.1 (sharp, steady)**; **Screen scaling** adds Nearest neighbor, Bilinear, Bicubic, FSR 1, SGSR 1 and **Device (power saving)**; Device measured −3.1 ± 0.4 W on a tablet with frame generation on. **Dynamic resolution** (Off, 80 … 30 %) exists only for Donkey Kong Bananza | — | read-in-source-or-docs | https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/wiki/Settings-Performance | page edited 22 Nov 2026 | general |
| 24 | Frame-rate caps: most games 60 / 30 / 20 / 15; games whose speed follows their frame rate (Ocarina among them) get a frame limit of 60 / 45 / 40 / 30 / 20, and on Ocarina 45 and 40 run at 30 | — | read-in-source-or-docs | https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/wiki/Settings-Performance | 22 Nov 2026 | general / Ocarina |
| 25 | Frame generation became a per-game setting only with PR #583 (merged 30 Nov 2026, unreleased); before that, switching it on in one game's panel ran it in every game | global in v0.3.54 | read-in-source-or-docs | https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/raw/branch/android/android/README.md | android branch, read 2 Dec 2026 | — |
| 26 | Anka Native 0.3.0 uses the same LSFG port and needs `Lossless.dll`; its Ocarina runs at about 14 fps in Kokiri Forest, "20 fps is not reached" | about 14 fps | measured-same-soc (as stated in the README) | https://github.com/EddizEge/AnkaNative | read 2 Dec 2026 | POCO F8 Pro, Adreno 830, 12 GB, Turnip |
| 27 | OoT Native (P1R4N351/oot-android) is rebased on Banana Native v0.3.43; its README documents no frame generation or upscaler setting; 15 fps in Kokiri Forest | v0.2.0-beta.2, 21 Nov 2026; 15 fps | read-in-source-or-docs | https://github.com/P1R4N351/oot-android | 21 Nov 2026 | AYN Thor, Adreno 740, Turnip |
| 28 | DroidPlay Core offers a "render scale where the game supports it"; a caption reads "Samsung Galaxy Z Fold 8: Kokiri Forest, about 20 fps"; no frame generation in the part of the README that was read | about 20 fps | read-in-source-or-docs (first 100,000 characters only) | https://github.com/enjoyerofslop/droidplay-core | read 2 Dec 2026 | Galaxy Z Fold 8 (not the Fold 7) |
| 29 | GameNative has LSFG through lsfg-vk since v0.9.1 (PR #1322, merged 1 May 2026): `Lossless.dll` is taken from the user's Steam copy of Lossless Scaling (app 993090), never bundled; controls are a multiplier, a flow scale (0.25–1.0, default 0.80) and a performance mode (default on) | — | read-in-source-or-docs | https://github.com/utkarshdalal/GameNative/pull/1322 | 1 May 2026 | no GPU named in the PR |
| 30 | GameNative uses gamescope as its default renderer since v1.4.0-prerelease (PR #2220): scalers FSR, NIS, integer, nearest, linear (the summary also lists SGSR) with a sharpness control, set in the QuickMenu; LSFG at x2 or x3 with flow scale and performance mode; run on an Odin 3 (Adreno 830) with the system driver and Turnip; no cost or latency figures | — | read-in-source-or-docs | https://github.com/utkarshdalal/GameNative/pull/2220 | 22 Oct 2026 | AYN Odin 3 (Adreno 830), Retroid Pocket 6 |
| 31 | GameNative v1.4.1 (PR #2484): before it, the FPS cap was switched off whenever LSFG was on; now the cap is sent always and generation gets `min(cap × (m−1), refresh − cap)` | cap 70, x2, 120 Hz → 120 shown; cap 40, x2, 60 Hz → 60 shown. *Corrected 4 Dec 2026 (fact-check framegen-upscaling-31):* these are the formula's output, not a measurement (what was measured is the cap reaching the shim), and "cap 30, x2, 120 Hz → 60" is our arithmetic from it | read-in-source-or-docs | https://github.com/utkarshdalal/GameNative/pull/2484 | merged 22 Nov 2026; v1.4.1 on 25 Nov 2026 | tested with one 2D game on a Retroid Pocket Nova (Adreno 740) |
| 32 | GameNative PR #1911 (an in-tree LSFG pipeline) was closed without a merge; its text names "Snapdragon 8 Elite (Adreno 830)" as a crash case of the older layer | closed | read-in-source-or-docs (through a summarising fetch; wording not checked line by line) | https://github.com/utkarshdalal/GameNative/pull/1911 | opened 9 Sep 2026 | — |
| 33 | GameNative's own demo: The Last of Us Part 1 at a 30 fps base shown as 60 / 80 / 100 at 2x / 3x / 4x; Android Authority adds that it has latency issues and "isn't a miracle tool" | 30 → 60 / 80 / 100 displayed | community-report | https://retrohandhelds.gg/lsfg-comes-to-android-via-gamenative-tripling-frame-rates-in-pc-game-tests/ | 9 May 2026 | device not named |
| 34 | LSFG-Android (FrankBarretta) runs LSFG on a MediaProjection screen capture and shows the result in an overlay, because a non-rooted Android 12+ app cannot hook another app's swapchain; it works on Adreno 7xx and newer and needs the user's DLL | adds "roughly 50–80 ms" over the Vulkan-layer route | read-in-source-or-docs | https://github.com/FrankBarretta/LSFG-Android | read 2 Dec 2026 | Adreno 7xx and newer |
| 35 | Lossless Scaling's author on LSFG 3: a 30 fps base is the minimum, 40 or more preferred, 60 ideal, at 1080p; lock the game's frame rate to avoid 100 % GPU load | 30 / 40 / 60 fps | vendor-statement | https://losslessscaling.com/lsfg-3/ | 10 Jan 2025, modified 25 Mar 2025 | PC |
| 36 | AMD on FSR 3 frame generation: best from 60 fps before interpolation; below 60 not recommended; below 30 "should be absolutely avoided" | 60 fps; never under 30 | vendor-statement | https://gpuopen.com/fidelityfx-super-resolution-3/ | read 2 Dec 2026 | PC |
| 37 | Digital Foundry on 30 → 60 interpolation (Switch 2): it holds back an extra frame; each generated frame is on screen about 16 ms; HUD and text still update at 30; a locked 60 "depends on the game holding a solid internal 30fps first" | about 16 ms per generated frame | community-report (expert press analysis, no readable measurements) | https://www.digitalfoundry.net/features/30fps-frame-generation-on-switch-2-does-interpolating-to-60fps-make-sense | 23 Sep 2026 (Internet Archive copy of 19 Nov 2026) | Switch 2, Stellar Blade demo |
| 38 | NVIDIA's own minimum base rate was not found in a primary source; TweakTown writes that NVIDIA and AMD recommend "a minimum of 40-60 FPS" | 40–60 fps | unverified-lead | https://www.tweaktown.com/news/113758/nintendo-switch-2-developers-are-using-nvidia-dlss-and-amd-fsr-frame-generation-to-hit-60-fps/index.html | 25 Sep 2026 | — |
| 39 | Latency added by holding one game frame | 66.7 ms at 15 fps; 50.0 ms at 20; 33.3 ms at 30; plus generation time (2–5 ms on the GPU paths above, 11–22 ms wall on the NPU path) | inferred (from 13, 37, 05, 06, 08, 11) | https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/wiki/Settings-Performance | — | — |
| 40 | Qualcomm lists for the Snapdragon 8 Elite: Snapdragon Game Super Resolution 2.0 and "Adreno Frame Motion Engine 2.0 doubles the frame rate of games, with little impact to power"; the page documents no user switch (*3 Dec 2026:* the 8 Elite brief, Rev D, says AFME 2.1, so read it as AFME 2.x) | — | vendor-statement | https://www.qualcomm.com/smartphones/products/8-series/snapdragon-8-elite-mobile-platform.md | Markdown generated 20 Nov 2026 | Snapdragon 8 Elite |
| 41 | Qualcomm's gaming page describes Adreno Neural Fusion as neural processing, AI super resolution and frame generation and links the September 2026 SDK blog; the blog itself (with the "8 Elite Gen 6 and higher" statement of report 07) could not be opened in this session | — | vendor-statement | https://www.qualcomm.com/snapdragon/gaming.md | read 2 Dec 2026 | — |
| 42 | Samsung: per-game customisation "allows you to configure the game optimisation level, frames per second (FPS), screen resolution, and frame booster settings" (Gaming Hub › More options › Game Booster › Customisations for individual games); what frame booster does is not documented | — | vendor-statement | https://www.samsung.com/lb/support/apps-services/updates-to-game-booster-settings-and-features-on-the-samsung-galaxy-devices/ | 19 Mar 2026 | Galaxy devices on One UI 7 and later; "may vary by software version, device model, region" |
| 43 | Frame counting from SurfaceFlinger includes generated frames: PR #572 read 60.0 frames/s from `SurfaceFlinger --latency` for a 30 fps game; Banana's overlay shows `<game>→<presented> fps` with `LSFG`; the kit's `bench.py` reads the same SurfaceFlinger call, so a kit run with generation on reports displayed frames | 60.0 shown for 30 rendered | inferred (from PR #572, android/README.md and `kit/f7kit/bench.py`) | https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/572 | 22 Nov 2026 | — |
| 44 | GTA V Enhanced exposes DLSS and FSR 3.1 as upscalers; "DLSS-FG was added"; upscaler presets are hard-coded; using OptiScaler means disabling BattlEye | — | read-in-source-or-docs (third-party wiki) | https://github.com/optiscaler/OptiScaler/wiki/Grand-Theft-Auto-V-Enhanced | edited 1 Apr 2026 | Windows 11, RX 6950 XT |
| 45 | Rockstar: FSR1, FSR3 and DLSS 3 at the Enhanced launch; FSR and DLSS frame generation added in Title Update 1.71 (12 Aug 2025); Title Update 1.72 (17 Mar 2026) allows frame generation with VSync | — | unverified-lead (search snippets only; Rockstar's pages could not be opened) | https://support.rockstargames.com/articles/5IxfVX33w3X8fKooGKswfj/gtav-title-update-1-71-notes-ps5-ps4-xbox-series-x-or-s-xbox-one-pc-enhanced | 12 Aug 2025 | PC |
| 46 | GTA V Legacy has an in-game "Frame Scaling Mode" that renders below the output resolution | — | unverified-lead (memory; the NVIDIA guide opened in this session did not return that section) | https://www.nvidia.com/en-us/geforce/news/grand-theft-auto-v-pc-graphics-and-performance-guide/ | — | PC |
| 47 | Banana's device reports for Samsung Adreno 830 phones, Ocarina on the system driver, log medians with frame generation not stated | SM-S931B: 30 (0.3.20 / 0.3.22, three logs); SM-S931W: 47.9 (0.3.13); SM-S936U: 29.2 before an abort (0.3.0); summary "25 to 40 fps … on Adreno 830 and 840 phones" | measured-same-soc | https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/wiki/Device-Reports | read 2 Dec 2026 | Samsung model numbers as listed, each with an Adreno 830 (read here as the Galaxy S25 family; not verified), Android 16 / 17; scenes unknown |
| 48 | Bloodframe 2.0 is a library for Android Vulkan hosts with two back ends: LSFG 3.1 (own DLL) and MAKO-FG, an open-weights model under CC BY-NC 4.0; its README lists an Oppo Find N5 (Adreno 830, Turnip Gen8) as tested | MAKO-FG "about 4 ms GPU per real frame" at 1080p on an Adreno 740 | community-report (a small project, numbers without logs) | https://github.com/ducvd89/bloodframe | read 2 Dec 2026 | AYN Thor; Oppo Find N5 |
| 49 | GameHub 6.0.1 gained an "AI frame generation" feature; Android Authority could not tell whether it is LSFG | — | community-report | https://www.androidauthority.com/android-frame-generation-tool-pc-port-3665332/ | 11 May 2026 | — |
| 50 | A November 2024 leak said Samsung's "Game Assist" would use AFME 2.0 to show 60 fps games at 120; no Samsung page read in this session confirms it | — | unverified-lead | https://www.sammobile.com/news/galaxy-s25-gaming-smoother-120hz-qualcomm-tech | 18 Nov 2024 | Galaxy S25 rumour |
| 51 | Upstream lsfg-vk has moved from GitHub to lsfg-vk.dev; a 2.0 release in September 2026 was seen only as a headline | — | read-in-source-or-docs for the move; unverified-lead for 2.0 | https://github.com/PancakeTAS/lsfg-vk | read 2 Dec 2026 | Linux |

## Verbatim quotes (25 words or fewer)

- Banana Native, features.md: "It needs your own `Lossless.dll` (put it in `Download/` or pick it in Settings › Frame generation)."
- Banana wiki, Settings: Performance: "the game's own frame is shown last, so the picture is one game frame behind."
- Same page: "A game that is limited by the GPU gets no free frames from it".
- Banana wiki, Getting higher FPS: "Frame generation adds frames; it does not make the game itself faster."
- Same page, ladder row 7: "needs a `Lossless.dll` you own; costs GPU; the picture is one game frame behind".
- Ocarina game note: "With Hold 60 fps off the frame step holds 3 vsyncs (20 fps) until the frame costs under about 33 ms." *Corrected 3 Dec 2026 (chain D7.33):* true from a 60 cap only; at a 30 cap the hold never passes 2 vsyncs and late frames show late.
- Ocarina wiki page: "the GPU time was 42.7 ms at Quality and 39.0 ms at Performance, so the scene size is not the main cost."
- PR #703: "halving a `30 -> 60 fps` game down to `15 -> 30 fps`".
- PR #518: "generated nothing while it ran under `DM_LSFG_MIN_FPS` (30)".
- PR #572: "It does not need Lossless.dll." and "Native FG has to be implemented per-game".
- Issue #626: "it is 15-20 fps in the temple corridors (GPU 40-55 ms, over the 33.3 ms budget) and a locked 30 fps in light rooms".
- GameNative v1.4.0-prerelease notes (as returned by the fetch): "Added gamescope as default renderer - native performance, automatic upscaling, HDR, and ReShade + support for Mali and LSFG".
- GameNative changelog quoted by Android Authority: "you will be prompted to download the lossless scaling app if entitled in Steam, otherwise told to buy it".
- LSFG-Android README (as returned by the fetch): "That adds roughly 50–80 ms of latency versus the Linux Vulkan layer."
- Lossless Scaling, LSFG 3: "A minimum of 30 FPS is required (40 FPS or higher is preferred, with 60 FPS being ideal) at 1080p."
- AMD, FSR 3: "Sub 30fps frame rate pre-interpolation should be absolutely avoided."
- Digital Foundry: "Frame generation holds back an extra frame, so a game that looks like 60fps responds more slowly than it would at plain 30fps."
- Digital Foundry: "delivering a locked 60fps depends on the game holding a solid internal 30fps first".
- Qualcomm, Snapdragon 8 Elite page: "Adreno Frame Motion Engine 2.0 doubles the frame rate of games, with little impact to power". (The 8 Elite brief, Rev D, says 2.1: AFME 2.x.)
- Samsung support: "configure the game optimisation level, frames per second (FPS), screen resolution, and frame booster settings".

Quotes from GitHub pages came through a summarising fetch tool and may differ in punctuation from the page; quotes from git.eden-emu.dev, gpuopen.com, losslessscaling.com, digitalfoundry.net, qualcomm.com and samsung.com are from the page text.

## Measurement tables

### Ocarina: what resolution and the upscaler are worth (Adreno 840, Qualcomm 842.44, Kokiri Forest, 12 Nov 2026)

| Setting | GPU time a frame | Frame rate | Change against Quality |
|---|---|---|---|
| Quality (game's own dynamic resolution) | 42.7 ms | 22 fps | — |
| Balanced | no change | — | 0 |
| Performance (default) | 39.0 ms | 24.4 fps | −3.7 ms (−8.7 %) |
| Max performance (tester-only) | 37.2 ms | 25.6 fps | −5.5 ms (−12.9 %) |
| Full vegetation off | 41.0 ms | — | −1.7 ms |
| Upscaler: Native (game's own network) | 48.7 ms | — | +6.0 ms |
| Upscaler: Bilinear | no change | — | 0 |

Source: wiki "Getting higher FPS" and the Ocarina game note. Percentages are computed here.

### Ocarina on the same SoC as the Fold 7 (AYN Odin 3, Adreno 830, 26 Nov 2026)

| Driver and settings | GPU busy p50 | Frame rate | Note |
|---|---|---|---|
| Qualcomm system driver, Performance preset, Full vegetation off, 60 cap, Kokiri standing | 30.0 ms | 30.2 fps, frame time p50 33.47 ms | 3.3 ms under the 33.3 ms budget |
| Same, with `DM_OOT_FOLIAGE_DISTANCE=25` | 26.2 ms | +0.8 fps | lower in 9 of 9 pairs |
| Qualcomm system driver, Kokiri S1, settings of the Turnip comparison | about 38 ms (37–39) | about 24.5 fps (24–25) | settings of this comparison are not listed in the passage |
| Turnip v27.0.0-R3, same comparison | 46 ms | 20.5 fps | about 20 % behind the system driver |

Source: Ocarina game note and android/README.md, android branch. The Odin 3 is a dedicated gaming device and the Fold 7 a bare phone; how their cooling differs was not verified in this session, so read these as an upper bound for a Fold 7 after 20 minutes.

### Frame generation cost in Banana Native

| Generator | Device, driver | Conditions | Cost | Source |
|---|---|---|---|---|
| LSFG, performance shaders, 2x | AYN Thor, Adreno 740, Turnip v26.3.0-R6 | Bananza, 1920x1080, flow 50 % | 1.75–1.93 ms a game frame (1.96–1.97 ms before PR #518) | PR #518 |
| LSFG, performance shaders, 2x | AYN Thor, Qualcomm driver | partial run | 2.50 ms a game frame | PR #518 |
| LSFG, 4x at 120 Hz | AYN Thor, Turnip | flow 50 % / 25 % | 3.96 ms / 2.56 ms | PR #518 |
| LSFG, quality shaders, 2x | AYN Thor, Turnip | — | 8.5 ms | PR #518 |
| Native FG (open PR), 2x | AYN Thor, Adreno 740, Turnip T30 | Fire Emblem, render 756x424 | 2.62–2.73 ms a generated frame | PR #572 |
| Native FG (open PR), 2x | OnePlus Pad 3, Adreno 830, Qualcomm driver | Fire Emblem, 1920x1080 | 4.6–4.7 ms a generated frame | PR #572 |
| FSR 4.0.2 ML FG on the NPU (open PR), 2x | Legion Y700 Gen 5, Adreno 840 | Fire Emblem, cool | wall 11.40 ms; present latency p50 / p90 56.5 / 64.9 ms | PR #703 |
| Same, hot phone | Xiaomi, Snapdragon 8 Elite Gen 5 | 74 minutes | wall 19.58 ms; game 22.44 fps → 44.83 shown | PR #703 |

### Ocarina with LSFG over 30 minutes (AYN Thor, Adreno 740, Turnip Gen8 V32, Banana 0.3.51, 30 cap, `DM_LSFG_MULT=2 DM_LSFG_TARGET=60`)

| Session | Game fps (min / median / max) | Presented fps (min / median / max) | Other |
|---|---|---|---|
| Run 1, cold cache, first digest (30 min 27 s) | 0.2 / 18.9 / 30.6 | 0.5 / 57.4 / 61.3 | GPU busy p50 per window 0.1 / 37.2 / 104 ms |
| Run 1, final digest | 0.5 / 19.7 / 33.2 | 0.5 / 59.0 / 61.3 | frame time p50 median 49.86 ms; 562 of 44,981 frames dropped |
| Run 2, warm cache (28 min) | median 22.6 | — | frame time p50 median 41.4 ms; first 6 minutes at 30.0 fps |

Source: issue #626. No frame-generation-off run of the same session exists, so this shows the gap between displayed and rendered frames, not the cost of generation.

### Latency arithmetic (inferred)

| Base rate | Base frame time | One held game frame | 2x shown | Vendor guidance |
|---|---|---|---|---|
| 15 fps | 66.7 ms | +66.7 ms | 30 | below every stated minimum |
| 20 fps | 50.0 ms | +50.0 ms | 40 | below every stated minimum |
| 30 fps | 33.3 ms | +33.3 ms | 60 | Lossless Scaling's minimum; AMD says not recommended under 60 |

Generation time comes on top: 2–5 ms on the GPU paths, 11–22 ms on the NPU path. Banana's documentation states "one game frame behind"; a 2x interpolator could in theory show the real frame half a base frame late, so treat one frame as the stated figure, not a measured one. No measured latency with and without generation on any Adreno 830 device was found.

## Levers

| Lever | How to apply it on a Fold 7 | Expected effect on a 30 fps floor | Grade | Risk |
|---|---|---|---|---|
| Keep Ocarina on the **Performance** resolution preset | Game page › **Recommended** (it selects Performance and Full vegetation off) | About −3.7 ms of 42.7 ms GPU time on an Adreno 840; roughly +2 fps at a 22 fps base | measured-other-device | softer picture; not measured on an Adreno 830 |
| Never pick the **Native** upscaler in Ocarina | Leave the Upscaler at its default **SGSR 1** (the row shows only with Tester settings) | Avoids +6.0 ms a frame | measured-other-device | none |
| Frame generation **off** whenever the goal is a rendered 30 | Settings › Frame generation off; in v0.3.54 this one switch covers every game | Removes 2–5 ms of GPU work per game frame and the risk of the step falling from 30 to 20 fps. *Corrected 3 Dec 2026 (chain D7.33):* at a 30 cap the risk is late frames, an uneven 20 to 29 fps, not a step to 20 | inferred from 11, 17, 18 | none |
| If frame generation is wanted for smoothness: fixed 2x on a 30 cap, not a target rate | Frame rate cap 30; **Frames per game frame** 2x with **Target frame rate** Fixed; **Motion estimation resolution** 25–50 % | Shows 60 from a rendered 30; keeps the multiplier from rising to 3x or 4x and hiding a fall to 20 or 15 | read-in-source-or-docs (settings); inferred (effect) | one game frame of latency; artefacts on HUD; may drop the rendered rate near the budget |
| A/B test for the halving throttle | Same scene, generation off then on; read the first number of the overlay's `<game>→<presented> fps` | Detects whether One UI 9 halves the rendered rate with generation on, as the Xiaomi did | read-in-source-or-docs (the symptom); untested on Samsung | none |
| GameNative: render lower, let gamescope scale | Set the game or container resolution down (for example 1280x720); QuickMenu › **Scaling mode**, filter **FSR** (or NIS, linear), sharpness | Raises the rendered rate in GPU-bound scenes; no effect where the CPU limits | inferred (30); no Adreno 830 measurement | softer picture; UI scales with the picture |
| GameNative: LSFG at x2 on a 30 cap | Container settings: LSFG on (needs Lossless Scaling in the Steam library); QuickMenu LSFG tab x2, flow scale low (0.25–0.5), performance mode on; FPS cap 30; v1.4.1 or newer | 60 displayed on the 120 Hz panel from a rendered 30; rendered rate unchanged at best | read-in-source-or-docs (31); cost on an Adreno 830 unmeasured | latency; cost may pull a marginal 30 below 30; the legacy layer was named as crashing on an Adreno 830 (32) |
| GTA V Enhanced: in-game FSR 3 upscaling | Graphics settings, FSR 3 at a lower quality mode | Unknown under VKD3D-Proton on Turnip; in principle a real GPU saving | unverified-lead | may not render correctly; test before relying on it |
| Measure floors with generation off | Run the kit with frame generation off; with it on, use the runner's game-fps figure, not the SurfaceFlinger count | Prevents passing a "30 fps floor" that is 15 rendered | inferred (43) | none |
| Samsung per-game settings | Gaming Hub › ⋮ › Game Booster › Customisations for individual games: check whether the runner is listed; try screen resolution and frame booster | Unknown | vendor-statement that the settings exist; effect unknown | may do nothing for a sideloaded runner; may change resolution under the runner |
| LSFG-Android overlay app | Not recommended | Displayed frames only, with 50–80 ms more latency than the in-app route | read-in-source-or-docs | latency; screen-capture consent each session |

## Contradictions with the earlier reports

1. **"Frame generation cost real frames in Ocarina (21–26 fps fell to a 14.7 fps base)" (report 06 §3.3, report 07 §3.6).** The data point is real but narrower than it reads: one reporter, Banana 0.2.8, a Xiaomi M154FF with an Adreno "850", not an Adreno 830. The stated reason ("the GPU has no spare time to give it") does not fit the later measurements: LSFG costs 1.75–2.5 ms per game frame at 2x on an Adreno 740, while the fall needs 20–30 ms. A stepped cause fits: Ocarina's frame step in whole vsyncs, or the ADPF throttle reported in PR #703. The advice (generation off for a rendered target) stands; the mechanism changes.
2. **"It pauses under 10 fps" (report 06 §3.3).** Not found in today's Banana documentation. The code-level floor named in PR #518 is `DM_LSFG_MIN_FPS` (30) in target-rate mode, relaxed to three quarters of the game's own rate for games such as Ocarina.
3. **"The Switch 2 runner accepts 60/30/20/15 only" (digest).** Refined: Banana's launcher lists 60 / 45 / 40 / 30 / 20 for games whose speed follows their frame rate, Ocarina included, but Ocarina's frame step runs 45 and 40 at 30. The effective rendered rates stay 60 / 30 / 20 / 15.
4. **"The one upscaling job worth doing: a GSR 2 path replacing Anka's bilinear NDSR stand-in" (report 07 §3.6).** In Banana Native the stand-in is already SGSR 1 by default, GSR 2 and FSR 3.1 ship as choices for DLSS-stand-in games, and for Ocarina Bilinear against SGSR 1 "changed nothing" in GPU time. No frames are left in that job.
5. **"Leave frame generation off below a 25 fps base" (report 06 §2, §3.3).** For Ocarina the rendered rate is quantised, so the practical states are 30 and 20. *Corrected 3 Dec 2026 (chain D7.33, D7.34):* not at a 30 cap: the hold never passes 2 vsyncs there, and late frames show at the panel's next refresh, so the rate falls unevenly between 20 and 29 fps; for an even 20, cap 20. Lossless Scaling's author sets 30 as the minimum, and Banana's own floor constant is 30. A 25 fps threshold has no source; use 30.
6. **Confirmed, not contradicted:** the `Lossless.dll` requirement; the three Resolution presets; "upscaling buys little in Ocarina"; Anka Native's roughly 14 fps in Kokiri Forest on an Adreno 830.

## Dead ends

- **Rockstar's pages** (Newswire and support) could not be opened: the direct fetch cannot resolve the hosts and the research fetch timed out, also with rendering. GTA V Enhanced's list of upscalers and frame generation rests on search snippets and the OptiScaler wiki.
- **GTA V Enhanced FSR 3 upscaling or FSR frame generation under VKD3D-Proton on Turnip or Qualcomm's driver:** two searches, nothing found.
- **GTA V with LSFG in GameNative, and any LSFG cost or latency figure on an Adreno 830 in GameNative:** nothing found; the PRs give no numbers.
- **Any frame generation or upscaling measurement on a Galaxy Z Fold 7:** none found.
- **Qualcomm's developer blogs** (Adreno Neural Fusion SDK, September 2026; low-power gaming, August 2025) are JavaScript-only and timed out; the `.md` variants return 404. No Adreno Frame Motion Engine integration document was found, so "can a user switch it on for any app" has no documented answer.
- **Samsung's "frame booster":** no Samsung page explains it; the "Game Assist with AFME 2.0" story is a November 2024 leak.
- **NVIDIA's own minimum base rate:** no primary page found; only TweakTown's paraphrase.
- **Lossless Scaling's Steam store page** timed out; the author's site answered instead.
- **Banana Native `docs/reference/frame-generation.md`:** 404 on the android branch; the page promised in PR #572 has not landed.
- **Tool notes for whoever repeats this:** the rendered `README.md` pages on git.eden-emu.dev time out, the `/raw/branch/android/...` URLs work; the wiki site map call timed out; github.com is reachable by direct fetch, most other hosts only through the research fetch.
- **Not researched:** Swap2-Native and Hokkaido (no time left); DXVK- or VKD3D-level upscaling and Vulkan-layer upscalers in GameNative beyond the 1.4.0–1.4.1 notes; Winlator forks' own frame generation (Bannerlator "win-fg" was seen in a snippet only); OpenFGG needs root and was not read.

## Open questions

1. What does LSFG cost per game frame on the Fold 7's Adreno 830, on Qualcomm's driver and on Turnip? Banana can log it with `DM_LSFG_GPUTIME`.
2. Does One UI 9's game pacing halve presentation when frame generation is on, as the Xiaomi daemon did in PR #703? One A/B run answers it.
3. Does Ocarina's frame step count 60 Hz vsyncs on the Fold 7's 120 Hz panel, and does generation then pace 2x evenly?
4. Will Native FG get an Ocarina profile? Ocarina uses the game's own NDSR network, not the DLSS stand-in the PR reads its motion vectors from.
5. Does PR #703's NPU path run on the Snapdragon 8 Elite's Hexagon NPU? A contributor offered to test "on the 8 Elite" after a merge.
6. Do GTA V Enhanced's FSR 3 upscaling and FSR frame generation work under VKD3D-Proton on an Adreno 830?
7. What does Samsung's per-game "frame booster" do, and does Game Booster list Banana Native or GameNative as games?
8. Does the Adreno 830 crash named in GameNative PR #1911 still occur with the gamescope engine of v1.4.1?
9. How much rendered frame rate does GTA V gain per resolution step with gamescope scaling on an Adreno 830, in a GPU-bound scene?

## Sources

Banana Native (official home; the project names git.eden-emu.dev/moceure/BananaNative, which now redirects to Wick3dPhant0m/BananaNative):
- Releases: https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/releases (v0.3.54, 28 Nov 2026; read 2 Dec 2026) and https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/releases.rss
- README: https://git.eden-emu.dev/Wick3dPhant0m/BananaNative (read 2 Dec 2026)
- docs/players/features.md and performance.md, android branch (read 2 Dec 2026)
- android/README.md, raw: https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/raw/branch/android/android/README.md (entries to 30 Nov 2026)
- Ocarina game note: https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/dm/games/0400486024DEC000/README.md (entries 7–26 Nov 2026)
- Wiki: Home (edited 28 Nov 2026), Settings-Performance (22 Nov 2026), Getting-Higher-FPS (16 Nov 2026), Game-Zelda-Ocarina-of-Time, Device-Reports, FAQ (16 Nov 2026)
- PR #518 (merged 21 Nov 2026), PR #572 (opened 22 Nov 2026, open), PR #703 (opened 27 Nov 2026, last commit 2 Dec 2026, open), issue #626 (23 Nov 2026), issue and PR search listings (read 2 Dec 2026)

Siblings:
- Anka Native: https://github.com/EddizEge/AnkaNative (read 2 Dec 2026)
- OoT Native: https://github.com/P1R4N351/oot-android (v0.2.0-beta.2, 21 Nov 2026)
- DroidPlay Core: https://github.com/enjoyerofslop/droidplay-core (first 100,000 characters, read 2 Dec 2026)

GameNative and LSFG on Android:
- Releases feed: https://github.com/utkarshdalal/GameNative/releases.atom (v1.4.1, 25 Nov 2026; v1.4.0, 6 Nov 2026; v1.4.0-prerelease, 22 Oct 2026)
- PR #1322 (merged 1 May 2026), PR #2220 (22 Oct 2026), PR #2484 (merged 22 Nov 2026), PR #1911 (opened 9 Sep 2026, closed)
- https://github.com/GameNative/lsfg-vk-android (read 2 Dec 2026)
- https://github.com/FrankBarretta/LSFG-Android (read 2 Dec 2026)
- https://github.com/ducvd89/bloodframe (read 2 Dec 2026)
- https://github.com/PancakeTAS/lsfg-vk (read 2 Dec 2026)
- Retro Handhelds, 9 May 2026; Android Authority, 11 May 2026 (Internet Archive copy of 13 Jun 2026)

GTA V:
- OptiScaler wiki: https://github.com/optiscaler/OptiScaler/wiki/Grand-Theft-Auto-V-Enhanced (edited 1 Apr 2026)
- NVIDIA guide to GTA V Legacy: https://www.nvidia.com/en-us/geforce/news/grand-theft-auto-v-pc-graphics-and-performance-guide/ (2015 guide, read 2 Dec 2026)
- Rockstar support and Newswire: seen in search snippets only

Guidance and analysis:
- AMD: https://gpuopen.com/fidelityfx-super-resolution-3/ (read 2 Dec 2026)
- Lossless Scaling: https://losslessscaling.com/lsfg-3/ (10 Jan 2025, modified 25 Mar 2025)
- Digital Foundry: https://www.digitalfoundry.net/features/30fps-frame-generation-on-switch-2-does-interpolating-to-60fps-make-sense (23 Sep 2026)
- TweakTown, 25 Sep 2026

Vendors:
- Qualcomm Snapdragon 8 Elite page (Markdown generated 20 Nov 2026) and https://www.qualcomm.com/snapdragon/gaming.md
- Samsung support, Game Booster updates (19 Mar 2026)
- SamMobile, 18 Nov 2024; Notebookcheck, 19 Nov 2024 (leak)

Repository files:
- research/06-switch-2-games-natively-alongside-windows-stack.md §3.3
- research/07-closing-open-challenges-banana-anka.md §3.6
- kit/f7kit/bench.py (reads `dumpsys SurfaceFlinger --latency`)
