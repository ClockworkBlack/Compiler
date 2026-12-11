# F7 frame generation: our own, no Lossless Scaling

Written 10 Dec 2026. **Built and tested on a desktop; not yet run on the phone.**

**First APK with it:** `GameNative-F7-9ee955d` (SHA-256 `9d4152481c7d8dfe4c8162f5d309c0e58b1faf6459949f89a3fa1353ebc945b5`), built from this repository's commit `0070390` on 10 Dec 2026 and handed to the owner; `libf7fg.so` and the menu text were checked inside the APK, and the daemon in that APK has the import layout described at the end of this page.

## First run on the phone (10 Dec 2026, 17:58 UTC, APK 9ee955d)

What the launch trace shows [F7]. The game itself never started (Rockstar's launcher stayed on screen and went still after about 2 minutes), so every number below is from the launcher's own picture:

- **It is in.** `stand-ins taken 5 of 5`: the daemon's five look-ups all went through ours.
- **The pacing is right.** The game frame landed 16.8 to 16.9 ms after its in-between frame, which is one refresh at 60 Hz, every 30 s window.
- **It shows twice what is drawn.** Drawn 24.9 to 25.0 fps, shown 48.4 to 48.7 fps (in-between 23.5 to 23.7 a second, game frames after one 23.5 to 23.7, direct 1.3 to 1.5). No frame overtaken, none failed.
- **CPU cost:** 0.61 to 0.91 ms of work a frame in our code (submitting the drawing; the GPU time is not in that number, and the next build reads it).
- **Quality: no reading.** Match error 0.000, 0 % badly matching blocks, 0 of 71 sampled taken for a cut: the launcher picture was almost still. Whether it smears in a game is still unknown.
- **Power:** 3.4 to 3.6 W in the launcher phase with it on against 2.2 to 2.7 W in the same phase of the earlier run with it off. The two runs differ in battery (38 % against 74 %), network and pad, so this is a lead, not a cost [inferred]. A fair reading needs the game running, once with it on and once off.

## What it is

A frame generator of our own inside the F7 GameNative app. For a game capped at 30 it draws the frame halfway between every two game frames and shows it one screen refresh before the later one, so the screen shows 60. It needs no Lossless Scaling and uses no code, shader or file from it or from lsfg-vk. Everything here is this project's own code, GPL-3.0-or-later like the app it goes into.

It works only in a **Gamescope session** (GTA V's set-up C), because it works on the frames GameNative's display daemon puts on the screen.

## In the app

GTA V's menu › **Try a GTA V set-up** › **Frame generation…** › **F7 frame generation 2x**, or **FG 60 profile** (Cool 30 plus this). It sets the frame cap to 30 and holds the screen at 60 Hz. The app's own counter keeps counting drawn frames (30); the trace gets an `F7 fg` line every 30 s with both rates.

## How it works

Three parts, each small enough to test alone (`src/`):

| File | Part | What it does |
|---|---|---|
| `f7fg_core.c` | The picture | OpenGL ES 3 shaders. A coarse-to-fine, two-sided block search on brightness finds, for each 8x8 block of the middle frame, where it was in the earlier frame and where it is in the later one. The middle frame is the average of those two places. Fall-backs: a pixel that did not change stays as it is (keeps the HUD steady); where the two places disagree, a plain mix; at a cut, the later frame. |
| `f7fg_present.c` | The timing | Stands in for the calls the daemon makes to show a frame. The daemon's own transaction shows the in-between frame; as soon as Android reports it on screen, a second transaction shows the game frame. The daemon's bookkeeping stays true. |
| `f7fg_hook.c` | The way in | The daemon (`libgamenative_drm.so`, prebuilt) finds Android's surface functions with `dlsym`. Its `dlsym` import is pointed at ours, which hands it stand-ins for five of them. The file on disk is not changed. |
| `f7fg_android.c` | The glue | The OpenGL ES context, reading the game's `AHardwareBuffer`s, four buffers of our own for the in-between frames, fences, and the JNI calls of `app.gamenative.f7.F7Fg`. |

Switched off, every call passes straight through.

## What it costs and what it cannot do

- **One refresh of delay** (16.7 ms at 60 Hz): the game frame is shown after its in-between frame.
- **GPU work** for every in-between frame, on the phone's own driver: unmeasured here. The `F7 perf` lines show GPU load and heat; compare with a run without it.
- It only helps a game that **already holds 30**. Under that, turn it off.
- Motion is estimated from two pictures, so it can be wrong: expect smearing at the edges of fast objects, and things that move further than their own size in one frame show as a faint double. The HUD should stay steady.
- 60 Hz only for now. At 120 Hz the in-between frame would stay on screen for a shorter time than the game frame.

## Tests (desktop)

`cd kit/f7fg/test && python3 -m unittest test_f7fg` (needs a C compiler; the picture test also needs Mesa's EGL and OpenGL ES 3 development files, numpy and Pillow). The workflow **F7 frame generation (kit/f7fg)** runs them on every push here, and compiles the library for Android with the NDK.

- **Picture** (`host_core.c`, `scenes.py`): drawn scenes with a known true middle frame, on Mesa's software renderer. dB against the truth, higher is better [doc, this repository's own test, 10 Dec 2026]:

  | Scene | Ours | Plain mix |
  |---|---|---|
  | Camera pan, 16 px a frame | 40.7 | 26.7 |
  | Camera pan, 40 px | 33.9 | 22.5 |
  | Camera pan, 90 px | 28.0 | 18.7 |
  | Pan with a fixed HUD, 60 px | 30.7 | 20.7 |
  | Zoom, 4 % | 36.7 | 26.3 |
  | Three moving boxes on a still scene | 31.6 | 29.6 |
  | A cut to an unlike picture (dark to bright) | the later frame, exactly | a mix |
  | A cut between two look-alike pictures | a mix for one frame | a mix |

- **Timing** (`host_present.c`): this file plays the daemon and Android. Checked: the order (in-between frame, then game frame), an overtaken frame is dropped with its buffer and fence given back, a small plane (the pointer) passes untouched, a released layer gets no late frame, a failing picture part passes frames through and switches itself off.
- **Hook** (`host_hook.c`): one library's `dlsym` import is redirected, nothing else.

What the desktop cannot show: whether the phone's driver takes the shaders, whether Android paces the two transactions one refresh apart, and what it costs. The `F7 fg` trace line reports each: `stand-ins taken 5 of 5`, `game frame 16.7 ms after its in-between frame`, `ms of work a frame`, and the last problem. From APK builds after 9ee955d the line also carries `GPU x ms per in-between frame`, read from the driver's timer query (EXT_disjoint_timer_query) on one frame in 32: multiply by the frames a second for the GPU share it takes. About once a second it also reads back how well the motion search did (`match error`, `badly matching blocks`, how often a frame was `taken for a cut`): the numbers to tune from after the first run. The cut test is cautious on purpose (60 % of blocks must fail): calling ordinary motion a cut would switch the generation off without a word.

## Building it into the app

Patch `kit/gamenative/patches/0043` adds the app side and `tools/build-f7-fg.sh`. The APK workflow runs that script with `F7FG_SRC` pointing at `kit/f7fg/src`. To rebuild the tree by hand: clone GameNative at `c1dc119`, `git am` the patches, then `F7FG_SRC=<this repo>/kit/f7fg/src bash tools/build-f7-fg.sh`.

Checked on GameNative `c1dc119`'s daemon (build 20260926-1): it imports `dlsym` through one jump slot and has no `JNI_OnLoad`, so the stand-ins are in place before its first look-up. A different daemon build may differ; the app then says frame generation is not possible and nothing is changed.
