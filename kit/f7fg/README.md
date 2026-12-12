# F7 frame generation: our own, no Lossless Scaling

Written 10 Dec 2026; the picture part was reworked on 12 Dec ("Second round" below). **On the phone it has run on the launcher's picture (10 Dec), in front of moving frames (12 Dec: "all types of artifacts and glitches") and, with the frame meter, in GTA V Enhanced for about 6 minutes (12 Dec 21:39 UTC; "Third round" below). The pacing was reworked after that run.**

**First APK with it:** `GameNative-F7-9ee955d` (SHA-256 `9d4152481c7d8dfe4c8162f5d309c0e58b1faf6459949f89a3fa1353ebc945b5`), built from this repository's commit `0070390` on 10 Dec 2026 and handed to the owner; `libf7fg.so` and the menu text were checked inside the APK, and the daemon in that APK has the import layout described at the end of this page.

## First run on the phone (10 Dec 2026, 17:58 UTC, APK 9ee955d)

What the launch trace shows [F7]. The game itself never started (Rockstar's launcher stayed on screen and went still after about 2 minutes), so every number below is from the launcher's own picture:

- **It is in.** `stand-ins taken 5 of 5`: the daemon's five look-ups all went through ours.
- **The pacing is right.** The game frame landed 16.8 to 16.9 ms after its in-between frame, which is one refresh at 60 Hz, every 30 s window.
- **It shows twice what is drawn.** Drawn 24.9 to 25.0 fps, shown 48.4 to 48.7 fps (in-between 23.5 to 23.7 a second, game frames after one 23.5 to 23.7, direct 1.3 to 1.5). No frame overtaken, none failed.
- **CPU cost:** 0.61 to 0.91 ms of work a frame in our code (submitting the drawing; the GPU time is not in that number, and the next build reads it).
- **Quality: no reading.** Match error 0.000, 0 % badly matching blocks, 0 of 71 sampled taken for a cut: the launcher picture was almost still. Whether it smears in a game is still unknown.
- **Power:** 3.4 to 3.6 W in the launcher phase with it on against 2.2 to 2.7 W in the same phase of the earlier run with it off. The two runs differ in battery (38 % against 74 %), network and pad, so this is a lead, not a cost [inferred]. A fair reading needs the game running, once with it on and once off.

## Second round: the picture part, 12 Dec 2026

The owner's report after the first run with moving frames: it works, with "all types of artifacts and glitches". No trace or picture came with it, so the faults below were found on the desk, with eleven new drawn scenes built like a driving game (a fixed car over a moving scene, posts and signs crossing fast, fences, a see-through HUD, a turning camera) and a second measure, the worst 2 % of 32x32 squares, which shows local faults that the whole-picture figure averages away. Nothing here is measured on the phone or on game frames.

**Three faults found, two fixed:**

- **A smeared band along the screen's edges in every pan or turn.** At the edge a moving picture is in one of the two frames only, so the search had nothing to compare and returned chance vectors. Now a pixel near the edge takes the vector found further inside, whenever that vector would have taken one of its two samples off the frame, and is drawn from the one frame that shows it. This was the largest fault: a pan of 90 px a frame went from 27.9 to 38.4 dB.
- **Fine regular detail tearing, and motion "between two steps" coming out soft.** The two middle search stages stepped in whole texels (8 and 4 px). A motion that fell between two steps settled on either neighbour by chance, often with a sideways error, and a fence was matched one bar off. Both stages now step in half texels.
- **Not fixed: thin things that cross faster than the scene behind them** (posts, poles, a sign on a post). Where the post is in the middle frame, the scene behind it shows in both frames and matches perfectly, so the post vanishes and leaves two faint ghosts. See "Tried and left out".

| Scene (dB against the true middle frame; worst 2 % of squares after the slash) | Before | After | Plain mix |
|---|---|---|---|
| Camera pan, 12 px a frame | 38.0 / 24.4 | 42.0 / 34.1 | 28.0 / 18.4 |
| Camera pan, 40 px | 33.9 / 18.1 | 43.8 / 30.9 | 22.5 / 13.2 |
| Camera pan, 90 px | 27.9 / 13.1 | 38.4 / 23.9 | 18.7 / 11.8 |
| Camera pan up, 40 px | 33.9 / 20.0 | 45.8 / 35.0 | 22.2 / 13.0 |
| Pan with a fixed HUD, 60 px | 30.8 / 14.7 | 35.0 / 20.0 | 20.7 / 13.0 |
| A fixed car over a scene moving 24 px | 36.8 / 22.4 | 40.9 / 27.1 | 25.1 / 15.2 |
| The same, 56 px | 31.0 / 15.3 | 38.6 / 23.4 | 21.3 / 13.1 |
| A turning camera (2 degrees) behind the car | 31.0 / 16.1 | 34.3 / 18.9 | 22.4 / 13.9 |
| A fence, bars 24 px apart, moving 40 px | 23.1 / 10.8 | 36.6 / 21.4 | 20.3 / 11.7 |
| A see-through HUD over a moving scene | 34.7 / 21.0 | 34.8 / 21.5 | 23.0 / 13.9 |
| Thin posts crossing at 48 px over a scene at 12 px | 24.1 / 11.0 | 23.9 / 10.9 | 21.0 / 9.6 |
| A street: posts, a sign, the car | 23.9 / 11.3 | 24.9 / 12.5 | 20.4 / 8.8 |

**Cost:** the finer steps add about a quarter more texture look-ups per in-between frame [inferred from counting them; the phone read 3.1 to 3.3 ms of GPU time before, on the launcher's picture]. Expect about 4 ms; the `F7 fg` line will say.

**Tried and left out** (so nobody repeats them blind):

- *A second, one-sided search for small fast things*, per frame, with a cross-check between the two frames. It brought the posts back in part (+1 to +3 dB) but also drew pieces of a repeated HUD mark where none was (a see-through HUD lost up to 5 dB), and a narrow window that fits a thin post matches any plain area of the same brightness. Not robust enough for a game picture.
- *Using the frame before to tell which side of a hidden strip is in front* (the strip beside a thing that moves differently from what is behind it; two frames alone cannot tell). Right on paper, but on the scenes gains and losses cancelled (between -0.5 and +1.7 dB), and a wrong choice replaces a soft ghost with a hard error. After the edge rule most of what looked like this fault was gone.

**What the desk cannot show**, and the next phone run should: whether the game holds 30 with it on. Under 30 the in-between frame stays on screen longer than the game frame and motion stutters; above about 36 game frames overtake each other on a 60 Hz screen. The `F7 fg` line gives the drawn rate and the frames overtaken. Both look like "glitches" and neither is a fault of the picture part.

## What it is

A frame generator of our own inside the F7 GameNative app. For a game capped at 30 it draws the frame halfway between every two game frames and shows it one screen refresh before the later one, so the screen shows 60. It needs no Lossless Scaling and uses no code, shader or file from it or from lsfg-vk. Everything here is this project's own code, GPL-3.0-or-later like the app it goes into.

It works only in a **Gamescope session** (GTA V's set-up C), because it works on the frames GameNative's display daemon puts on the screen.

## In the app

GTA V's menu › **Try a GTA V set-up** › **Frame generation…** › **F7 frame generation 2x**, or **FG 60 profile** (Cool 30 plus this). It sets the frame cap to 30 and holds the screen at 60 Hz. The app's own counter keeps counting drawn frames (30); the trace gets an `F7 fg` line every 30 s with both rates. To see both rates and the smoothness on screen, with and without it, use the frame meter (next section).

## Third round: pacing, 12 Dec 2026

The first game run with the meter (GTA V Enhanced, cap 30, 60 Hz) [F7]: with frame generation the game drew 23 to 29 fps and the screen got 41 to 49, against 19 to 29 without; even 73 to 93 % with it, 41 to 81 % without. Not the doubling and not even, for three reasons found in the timing code:

1. **Two refreshes for the in-between frame under 25.4 fps.** The game frame was asked for half the smoothed game-frame gap after its in-between frame, less 3 ms. Over a 39.3 ms gap that fell past the first refresh, so the in-between frame stayed up two refreshes and the game frame one: judder, and an in-between frame (the one that can smear) on screen twice as long. The game drew 25 fps or less in most windows. Now the wait is whole refreshes, rounded down: one refresh at 60 Hz up to a 58 ms gap, two at 120 Hz for a 33 ms gap as before. The refresh is learnt from the frames on screen (the shortest of the last 32 intervals), 60 Hz until then.
2. **Game frames dropped.** When the game sent two frames close together, the first was dropped before its turn (50 in a 30 s window, a jump in the motion each time). Now it is carried: the next frame's transaction shows it, in order, and the next frame waits one refresh in its place, with no in-between frame. Only one frame waits at a time, so the delay never grows past one refresh. The `F7 fg` line counts these as `carried`.
3. **Smear at low rates.** At 9 to 18 fps (the last minutes of that run) an in-between frame spans more motion than the search reaches. Frame generation now takes frames 22 to 60 ms apart (17 to 45 a second), down from 80 ms; slower frames pass as they are.

What it cannot fix: a game frame that comes late leaves a gap no in-between frame can fill without holding every frame back longer. The fall to 9 fps after 5 minutes was in both halves of the test, with free RAM under 1 GB and 12 GB in swap: most likely memory (chain inbox ERO17), not frame generation.

## The frame meter: fps and smoothness, with and without (12 Dec 2026)

Built and tested on a desktop; ran on the phone on 12 Dec (21:39 UTC run). It is in APK builds from GameNative patch 0055 on; 0056 adds free RAM and swap to each window, keeps the panel through a fold or unfold, and leaves windows from before the game out of the summary.

GTA V's menu › **Try a GTA V set-up** › **Frame meter…**, then one of:

- **Panel over the game (top left)**: measures whatever the session runs, frame generation or not.
- **With and without test**: frame generation runs 30 s, is held 30 s, and so on, in one session, at the same heat and in the same place. Choose **Frame generation…** › **F7 frame generation 2x** first. Stay in one place or drive one road for 4 minutes or more.
- **Last report** › **Share**: the report as text, into any app.

Each applies from the next Play. With F7 frame generation on, the trace lines and the report are written even with the meter set to Off.

What it shows:

| Word | Meaning | Good, at a 30 cap on the 60 Hz screen |
|---|---|---|
| drawn | frames the game made each second | 30 |
| shown | frames that reached the screen each second | 60 with frame generation, 30 without |
| even | share of shown frames that stayed up the usual time, within 3 ms | near 100 % |
| hitches | shown frames that stayed up at least a quarter longer than usual | few |
| longest | the longest any frame stayed up | 17 ms with, 33 ms without |
| the strip | one bar per shown frame, newest on the right: green the usual time, amber longer, red twice as long or more | all green, all one height |

Where it goes:

- **The panel**: the last 3 s, renewed twice a second. In the test it also says which half is running and each half's result so far. It hides when the game's frames stop.
- **The trace**: one `F7 meter` line every 30 s (the last 28 s, so the 2 s after a switch are not judged).
- **`Download/F7/frame-report.txt`**, rewritten every 30 s: a summary with and without (middle values of the 30 s windows), a few plain sentences as a rule of thumb, and one line per window with the time between game frames (usual, 95 %, 99 %, longest), in-between frames made, game frames overtaken, GPU ms per in-between frame, the share of badly matching blocks, heat and the screen's rate. It holds no names or paths. Windows with fewer than 30 frames (loading, a paused game) are left out.

How it measures: the library sees every game frame on its way to the screen. "Drawn" is counted when a game frame arrives; "shown" from the time Android reports for each frame it put up (the latch time of that frame's transaction), the same way with generation on, held or off. Held, every frame passes straight through and the picture part keeps its memory.

What it cannot show: what the picture looks like. Smears and double edges need a screen recording; the share of badly matching blocks is only a hint. Outside a Gamescope session the panel falls back to the app's own counter (drawn only).

## How it works

Three parts, each small enough to test alone (`src/`):

| File | Part | What it does |
|---|---|---|
| `f7fg_core.c` | The picture | OpenGL ES 3 shaders. A coarse-to-fine, two-sided block search on brightness finds, for each 8x8 block of the middle frame, where it was in the earlier frame and where it is in the later one. The middle frame is the average of those two places. Fall-backs: a pixel that did not change stays as it is (keeps the HUD steady); where the two places disagree, a plain mix; near the frame's edge, the vector of the picture further inside and the one frame that shows the pixel; at a cut, the later frame. |
| `f7fg_present.c` | The timing | Stands in for the calls the daemon makes to show a frame. The daemon's own transaction shows the in-between frame; as soon as Android reports it on screen, a second transaction shows the game frame. The daemon's bookkeeping stays true. |
| `f7fg_hook.c` | The way in | The daemon (`libgamenative_drm.so`, prebuilt) finds Android's surface functions with `dlsym`. Its `dlsym` import is pointed at ours, which hands it stand-ins for five of them. The file on disk is not changed. |
| `f7fg_android.c` | The glue | The OpenGL ES context, reading the game's `AHardwareBuffer`s, four buffers of our own for the in-between frames, fences, and the JNI calls of `app.gamenative.f7.F7Fg`. |

Switched off, every call passes straight through.

## What it costs and what it cannot do

- **One refresh of delay** (16.7 ms at 60 Hz): the game frame is shown after its in-between frame.
- **GPU work** for every in-between frame, on the phone's own driver: unmeasured here. The `F7 perf` lines show GPU load and heat; compare with a run without it.
- It only helps a game that **already holds 30**. Under 17 fps it now stands aside by itself.
- Motion is estimated from two pictures, so it can be wrong: expect a faint double edge beside a thing that moves differently from what is behind it (the character or car when the camera turns), and thin things that cross faster than the scene (posts, poles) vanish or flicker. Motion over about 96 px a frame at 1280x720 is beyond the search and comes out as a mix. The HUD should stay steady.
- 60 Hz only for now. At 120 Hz the in-between frame would stay on screen for a shorter time than the game frame.

## Tests (desktop)

`cd kit/f7fg/test && python3 -m unittest test_f7fg` (needs a C compiler; the picture test also needs Mesa's EGL and OpenGL ES 3 development files, numpy and Pillow). No workflow runs them (12 Dec: the repository has none named for `kit/f7fg`): run them by hand after any change here; on Debian or Ubuntu the picture test needs `apt-get install libegl-dev libgles-dev libegl1 libgles2 libgl1-mesa-dri libegl-mesa0`. The APK workflow compiles the library for Android with the NDK.

- **Picture** (`host_core.c`, `scenes.py`, `run_scenes.py`): 29 drawn scenes with a known true middle frame, on Mesa's software renderer; `python3 run_scenes.py /path/to/host_core [folder for PNGs]` prints every scene's dB and its worst areas. The test holds each scene a few dB under what it reaches today (table in "Second round" above). A cut to an unlike picture shows the later frame exactly; a cut between two look-alike pictures gives a mix for one frame, which is accepted.
- **Timing** (`host_present.c`): this file plays the daemon and Android. Checked: the order (in-between frame, then game frame), an overtaken frame is carried (shown a refresh later by the next frame's transaction) and the next frame made from the right pair, the game frame asked for one refresh after its in-between frame at 25 and 18 fps and two at 15 fps, a small plane (the pointer) passes untouched, a released layer gets no late frame, a failing picture part passes frames through and switches itself off. The meter: with generation off every frame passes in order and both rates read 30; with it on, 30 drawn and 60 shown, and a late frame counts as a hitch; held, frames pass straight through, the waiting frame is given back, and generation goes on when released.
- **Hook** (`host_hook.c`): one library's `dlsym` import is redirected, nothing else.

What the desktop cannot show: whether the phone's driver takes the shaders, whether Android paces the two transactions one refresh apart, and what it costs. The `F7 fg` trace line reports each: `stand-ins taken 5 of 5`, `game frame 16.7 ms after its in-between frame`, `ms of work a frame`, and the last problem. From APK builds after 9ee955d the line also carries `GPU x ms per in-between frame`, read from the driver's timer query (EXT_disjoint_timer_query) on one frame in 32: multiply by the frames a second for the GPU share it takes. About once a second it also reads back how well the motion search did (`match error`, `badly matching blocks`, how often a frame was `taken for a cut`): the numbers to tune from after the first run. The cut test is cautious on purpose (60 % of blocks must fail): calling ordinary motion a cut would switch the generation off without a word.

## Building it into the app

Patch `kit/gamenative/patches/0043` adds the app side and `tools/build-f7-fg.sh`. The APK workflow runs that script with `F7FG_SRC` pointing at `kit/f7fg/src`. To rebuild the tree by hand: clone GameNative at `c1dc119`, `git am` the patches, then `F7FG_SRC=<this repo>/kit/f7fg/src bash tools/build-f7-fg.sh`.

Checked on GameNative `c1dc119`'s daemon (build 20260926-1): it imports `dlsym` through one jump slot and has no `JNI_OnLoad`, so the stand-ins are in place before its first look-up. A different daemon build may differ; the app then says frame generation is not possible and nothing is changed.
