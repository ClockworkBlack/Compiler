# 02. Objects that turn gold, then back to normal

> Status date: 2 December 2026. What could make an object in the Switch 2 *Ocarina of Time* look gold (or white, yellow or another glowing colour) for a moment on Banana Native and then return to normal, ranked for a Galaxy Z Fold 7 on Qualcomm's system driver, with a way to tell the causes apart on the phone. Built from the verified catalogue in [01](01-symptoms-causes-fixes.md), a separate adjudication pass that re-read the key sources, and a check of what other runners of the same game found. Labels: **[M]** measured, **[E]** estimate, **[U]** unverified.

## 1. Short answer

- **Nobody has documented this exact symptom on a Qualcomm driver.** No Banana doc, issue or pull request describes objects turning gold and back on Qualcomm's driver. The only report that literally says "gold" (#285) came from Banner's Turnip v27 builds on an Adreno 750, and it was closed into a crash tracker without anyone examining the colour. So the ranking below rests on mechanisms that produce bright, wrongly coloured objects, not on a confirmed diagnosis. The colour "gold" itself is an inference in every case except #285 and one fault seen in another runner (§4.5).
- **Rule out the game first.** The remake has gold and glowing things by design: Gold Skulltulas, faint golden webs that mark where a night-only Skulltula will appear, the Echo Gem's glow near a Skulltula, sunbeams through the Kokiri canopy, Navi's light, dawn and dusk light, glowing Fairy notes, chests that glow when opened, Big Poe objects, and whole-picture brightness changes when leaving a dark interior. These follow a light or a marker; a fault hits ordinary objects with no light nearby.
- **Most likely on a Fold 7:** an object's lit draw is **skipped while its pipeline or shader is still being built**, so the object's shape shows the sky, fog and bloom behind it until the build finishes (ranks 1 and 2). This fits "then back to normal" well: it happens the first time something is seen in a session and fades as the cache fills. The fix is settings and patience: a full shader library, a warm pipeline cache, and Background pipelines Off once warm ([03](03-settings-profile.md)), or a build with PR #660.
- **If it comes back at the same spot every visit with a warm cache,** and only on the System driver, the leading suspect is **Qualcomm's push-descriptor fault** (PR #661, not merged): an object drawn with another object's data, showing white, yellow and blue sky shards (rank 3). Only Turnip avoids it today.
- **If whole lit objects are steadily too bright and warm** on System only, the **lightmap-layer fault** that turned another runner's whole frame white and gold on the same GPU and driver branch is a candidate: Banana's translator still has the faulty code path (rank 5).

## 2. The causes, ranked

| Rank | Cause | Likely on Fold 7 System / Turnip | Looks like | Ends when | Status |
|---|---|---|---|---|---|
| 1 | Lit draws skipped while Background pipelines are built | high / high | The object's shape filled with sky, fog and bloom; recorded as white, white-green or green; gold is an inference | The pipeline is built (a frame to a few seconds; a minute or more on Turnip) | Mitigated: whole-scene veil fixed in v0.3.51; PR #660 (200 ms wait) merged, unreleased |
| 2 | Shaders missing from a code-only pack | medium / medium | As rank 1; a Hokkaido user saw characters overexposed and glowing white until all shaders were built | The phone translates the shader | By design; Build all removes it |
| 3 | Qualcomm push-descriptor fault (PR #661) | medium / very low | Hard-edged white, yellow and blue sky shards in an object's shape; an object in another object's colours; possibly tunic and clothes colour flips | The draw order changes (camera, LOD, other objects) | Open; fix unmerged |
| 4 | A 3D texture read as a 2D array (#267) | low / low | Flat untextured colours: glowing white-green NPCs and awnings, red washes | The material or object leaves view | Open |
| 5 | Lightmap layer carried as float bits (fixed in DroidPlay and nx2android, not Banana) | low / very low | Lit surfaces evenly too bright and warm; "white and gold" in the other runner | Steady per pipeline; could change with a different shader variant (inference) | Open in Banana; unconfirmed there |
| 6 | "Hidden layers off" Speedhack | low (only if on) / low | White-green or sky-coloured flat slabs, every run | Never, while the option is on | Avoid the option |
| 7 | Mesh depth/colour mismatch on the compute mesh path | low / low | White glints on foliage edges, vines, tunnel entrances | Flickers with camera movement | Likely fixed in v0.3.24, unconfirmed |
| 8 | Lighting work out of order for a frame | low / low | The whole scene's lighting changes for one frame | The next frame | Fixed since 9–10 Nov |
| 9 | NaN spread by blending and bloom (mist at the Kokiri exit) | low / low | A white cloud tied to the camera angle, at one place | The view changes | Open; fix unmerged (PR #662) |
| 10 | Occlusion counts read 0 (objects or lights culled for a frame) | low / very low | Objects blink out, showing what is behind them | The next frame | Workaround: Keep cave walls |
| 11 | Textures read only through the pool read zero for a frame or two | low / low | Dark or flat surfaces after a load | The image is made | By design; experimental switch |
| 12 | Turnip only: #285's gold and V39's warm-up glow | very low / medium | Gold shaders or floor (#285); white screen then green glow (V39) | Warm-up ends (if it is rank 1) | Unknown / open |

## 3. How to tell which one it is

Follow the steps in order; stop at the first "yes". Tools and log lines are explained in [04](04-test-and-diagnosis.md).

1. **Is it part of the game?** Does it follow Navi, a Gold Skulltula, a golden web, the Echo Gem, a sunbeam, torch or lantern light, dawn or dusk light, Fairy notes, a chest being opened, or a brightness change when leaving a dark room? Then it is by design; compare with console footage of the same spot.
2. **Is a non-default setting in play?** In Share log, read the `[nxlaunch] settings` line and any `env` lines. Look for Hidden layers off on, an Upscaler other than SGSR 1, frame generation, lowered distance levers, or Extra environment lines such as `DM_VK_SKIP_FS`, `DM_VK_EVENT_WAIT=0`, `DM_VK_GUEST_FPCR=1` or `DM_VK_PSO_WAIT_MS=0`. Return them to default and retest.
3. **Is the pack code-only?** The game's page says "Shaders: built while playing", a "Building shaders (N)" label shows during play, or the log has `[shaders-missing]`, `is not in the shader library` or `compute shader … missing` lines. Run Build all on the charger and revisit the spots (rank 2).
4. **Does it appear only the first time something is seen in a session,** last a frame to a few seconds, and not come back on a second look? Then it is a background-pipeline skip (rank 1). Confirm that the log's `draws skipped waiting` count rises at that moment, then set Background pipelines Off and restart: the gold should turn into short freezes.
5. **Does the log show `binding 257 … has no view of shape 0x9`** at that moment (typically Castle Town market, the castle courtyard crawl tunnel, or the Kakariko entrance)? Then it is #267 (rank 4); add the log and the spot to that issue.
6. **Switch to Turnip v27.0.0-R3** (Settings › GPU driver), restart, stay a minute so its cache warms, and look again from the same save. Gone on Turnip and back on System? Go to 7. The same on both? Go to 8.
7. **On System, are the gold parts hard-edged sky-coloured shards in an object's shape, or an object in another object's colours, changing as you turn?** Then it is the push-descriptor fault (rank 3): play those areas on Turnip until a build with PR #661 ships, and post screenshot pairs and logs to #546. If instead whole lit objects are evenly too bright and warm but keep their texture and shading, it matches the lightmap-layer candidate (rank 5); report screenshot pairs upstream.
8. **Is it one frame in which the whole scene's lighting changes?** Check the log for `a GPU wait parked queue` and that `GPU waits up to present … released early by` says nothing (rank 8).
9. **Is it a white cloud tied to the camera angle at the Kokiri Forest exit?** Then it is the mist NaN (rank 9).
10. **Do objects blink out rather than change colour?** Turn on Keep cave walls (rank 10).
11. **Do lightmapped surfaces go dark or flat for a frame or two after a load?** Try `DM_VK_POOL_EAGER=1` and read evictions with `DM_VK_IMG_DIAG=10` (rank 11). Otherwise record a 60 fps video, Share log at the moment, and post both to #546 with the place, time, build and driver.

## 4. The leading causes in detail

### 4.1 Rank 1: lit draws skipped while pipelines are built

Ocarina draws the sky first, then a depth-only pass, then lit draws that must hit exactly that depth. If a lit draw is skipped because its Vulkan pipeline is still being built in the background, nothing else can draw into those pixels: the shape keeps the sky, and fog and bloom brighten it. On v0.3.50 this turned the whole scene into a white veil for 20–30 s on a cold start (Odin 3, System driver) **[M]**; v0.3.51's kept-texture rule removed the veil, but a cold start on v0.3.51 still skipped 6,109–22,634 draws on that phone **[M]**. PR #660 makes opaque and depth draws wait up to 200 ms; in its test, 8 heavy pipelines per cold run still outlasted the wait, and blended draws (particles, decals, overlays) are always skipped. It is merged but in no release.

- **Pattern:** the first time an object, level of detail, effect or area is drawn in a session, often as the camera turns into something new; worst after an install, an update or a driver switch; fewer events every session on the same route.
- **Why it could look gold:** an inference. The recorded colours are white, white-green, the sky's colour and green. The sky behind objects in Kokiri Forest reads white, yellow and blue (PR #661's pictures of the same sky), and warm sunbeams and haze, brightened by bloom, could read as gold.
- **Expected if true:** `draws skipped waiting` climbs at that moment; with Background pipelines Off there is no gold, only hitches.
- **Fix:** [03](03-settings-profile.md)'s first-run procedure, then Background pipelines Off; or a release with PR #660. Upstream, DroidPlay builds such depth-matched colour pipelines at once, and NX2navi skips the depth draw together with its colour draw, so a late object is missing rather than sky-coloured.

### 4.2 Rank 2: shaders missing from a code-only pack

The same skip happens one step earlier when the shader itself has not been translated yet ([01 §2.1](01-symptoms-causes-fixes.md#21-shaders-built-while-you-play)). It also skips lighting compute work until the shader exists. Turning Background pipelines Off does **not** remove this cause, which separates it from rank 1. The fix is Build all.

### 4.3 Rank 3: Qualcomm's push-descriptor fault (PR #661)

On Qualcomm's driver a later descriptor push changed what an earlier draw read, so one object in Kokiri Forest used another object's matrix block, failed its exact depth test and showed the sky as hard-edged white, yellow and blue shards, from the first frame after loading **[M, Odin 3, `0x80320048`]**. A tester also saw Link's tunic switch between green and red at times, and not after the workaround. Turnip draws the same save correctly.

- **Pattern:** at fixed spots on every visit, warm cache or not; it comes and goes as the camera moves, because the draw order changes. Background pipelines makes no difference.
- **Fold 7:** untested. The Fold 7's driver (`0x80320040`, 512.800.64) is an earlier build of the same 512.800 branch, and a Galaxy S25 on that version uses the same 32 push descriptors, so the triggering pattern exists.
- **Test:** screenshot pairs from the same save on System and on Turnip v27.0.0-R3; the definitive test needs a build of PR #661 with `DM_VK_PUSH_AFTER_SET` at 0 and 1.
- The characters whose clothes change colour with distance (#301, #378, #546; Qualcomm only) may be the same fault; a #661 build would show it.

### 4.4 Rank 4: a 3D texture read as a 2D array (#267)

One material shader samples a slot as a 2D array, and for some materials the game binds a 3D texture there; Vulkan cannot bind that, so the shader reads zeros. Seen as glowing white-green untextured NPCs and awnings (Adreno 830, Qualcomm 891.14) and red washes on Turnip. It happens on every driver and at specific places. The log line names it.

### 4.5 Rank 5: the lightmap layer read as layer 0

In nx2android's replay on an Odin 3 (`0x80320048`), the whole in-world frame turned white and gold, with Link and the trees lit wrong, and light-probe values climbed frame by frame. The game picks one of three lightmap layers with a small integer; the shared Ryujinx-based translator carried it as a float bit pattern (a denormal), and Qualcomm's compiler read it as 0 in large fragment pipelines. Every surface then used layer 0, and the wrong light fed the probes. DroidPlay and nx2android fixed it by typing the layer as an integer.

Banana's translator still has the faulty path: on the `android` branch (`f885e9e7`) and in v0.3.54, `StructuredProgram.cs` types copied locals by their first use, texture-sample inputs count as floats, and the SPIR-V generator reinterprets and converts the layer just as before the fix; no equivalent change or test exists. Banana's game note has kept an "over-bright picture" item open since 8 November without naming this cause. Whether Banana's own pipelines read layer 0 on a `0x8032004x` driver has not been tested. This would be a steady fault per pipeline, so it fits a persistent warm cast better than a brief flash; it could only come and go if an object switched between shader variants, which is an inference.

A related older fault is ruled out: compiling shaders under the game's flush-to-zero float mode would flush exactly these layer values, but every Banana compile path has run with flush-to-zero off since v0.2.6, and the cache file was renamed so older pipelines are never reloaded.

### 4.6 Candidates from other runners, not yet seen on Banana

Other projects that run this game found these, and Banana's code is exposed to them; none has been reported or measured on Banana ([05 §5](05-upstream-work.md#5-what-other-runners-of-this-game-found-and-bananas-status)).

- **Per-object constants read late.** The game rewrites per-object matrices and tints soon after submitting a frame. Banana binds uniform buffers in place in the phone's shared memory, the setup in which other runners had to copy them at submit. Elsewhere this drew objects for a frame with another object's matrix or tint. A one-frame effect, so more flicker than a lasting gold.
- **A texture filled after the submit that samples it.** Elsewhere, roofs, banners or ground took another material's colours, or lightmaps flashed magenta or white, for a frame, 8–35 s after arriving in an area. Banana's gates leave a documented one-frame window.
- **Uninitialised shader local memory.** The game's clustered-light loop reads local memory before writing it; elsewhere objects were lit neon or in tile patterns. Banana declares it with no initializer.
- **Exposure meter read early.** A zero reading makes the game apply its full correction: a whole-frame over-bright flash. Banana has no zero-read guard.

## 5. Ruled out

| Candidate | Why it is not the cause |
|---|---|
| Shader compiles under the game's flush-to-zero float mode | Fixed in v0.2.6; every compile path runs with it off, and old cached pipelines are never reloaded. It was a steady whole-scene fault anyway |
| Android's focus highlight | Tints whole launcher pages with a controller, never single game objects; turned off in the launcher |
| Upscaler pre-pass false colours (yellow sky) | Fixed on 7 Nov; affected the whole frame steadily |
| Float atomic adds dropped (yellow skin and rocks elsewhere) | Banana translates every one of them correctly |
| FSR 1 writing NaN into the exposure | Only with Upscaler FSR 1 (SGSR 1 is the default) and whole runs, not single objects |
| Dark frames from waits passed early (#98) | Fixed in v0.2.9; frames went darker, not gold |
| Fog at the cut and the distance levers | Opt-in; they give a white haze and bare distance by choice |
| Navi's light | By design, and blue, green or red, not gold |
| Reflection cube faces in the wrong layers (another runner) | Gives black water and flat reflections, not gold |
| Texture-object copies coming back as zeros or stale bytes | Fixed on 9 Nov |

## 6. What has to happen upstream

The changes that would settle this are in [05](05-upstream-work.md): ship PR #660, merge PR #661 (and test it on a Samsung driver), port the lightmap-layer typing fix, fix #267, and add a log count of skipped depth-matched colour draws so a player's log can tie a gold shape to a skip. The most useful thing a Fold 7 owner can add is a 60 fps screen recording plus Share log at the moment it happens, with the place, the build and the driver: that alone separates ranks 1 to 3.

## 7. Open questions

- What exactly does the Fold 7 player see: gold, white or sky colours; one object or the whole scene; one frame or seconds; first sight only or every visit?
- Is the phone on Stable, Preview or an `android` build, and is its pack code-only?
- Does Samsung's `0x80320040` driver have the push-descriptor fault, and do the clothes colour changes go away with PR #661?
- Do Banana's pipelines read texture array layers as 0 on a `0x8032004x` driver, and is that the game note's open "over-bright picture" item?
- Does folding or unfolding the Fold 7 cause a burst of new pipelines and skipped draws? (Banana handles the screen change without restarting the game; untested with Ocarina.)
- Console footage of the same spots has not been compared side by side.

## Sources

- Banana Native: [rendering.md: draws that later passes read were skipped](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/docs/reference/rendering.md#draws-that-later-passes-read-were-skipped-while-their-pipelines-were-made-android), [rendering.md: pipelines made on the frame path](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/docs/reference/rendering.md#pipelines-made-on-the-frame-path-on-the-vulkan-replay), [rendering.md: hidden layers](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/docs/reference/rendering.md#hidden-layers-that-are-not-hidden-everywhere-skip_layers), [nvn-objects.md: GPU event and sync waits](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/docs/reference/nvn-objects.md#gpu-event-and-sync-waits-order-work-across-queues-on-the-vulkan-replay), [android/SHADERS.md](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/android/SHADERS.md), [Ocarina game note](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/dm/games/0400486024DEC000/README.md), translator: [StructuredProgram.cs](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/dm/third_party/ryujinx/src/Ryujinx.Graphics.Shader/StructuredIr/StructuredProgram.cs), [InstructionInfo.cs](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/dm/third_party/ryujinx/src/Ryujinx.Graphics.Shader/StructuredIr/InstructionInfo.cs)
- Pull requests and issues: [#660](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/660), [#661](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/661), [#662](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/662), [#701](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/701), [#267](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/issues/267), [#285](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/issues/285), [#301](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/issues/301), [#378](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/issues/378), [#546](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/issues/546)
- Other runners: [DroidPlay issue #195](https://github.com/enjoyerofslop/droidplay-core/issues/195), [DroidPlay shaders.md](https://github.com/enjoyerofslop/droidplay-core/blob/main/docs/reference/shaders.md#texture-array-layers-keep-integer-locals), [DroidPlay rendering.md: draws left out over a depth pre-pass](https://github.com/enjoyerofslop/droidplay-core/blob/main/docs/reference/rendering.md#draws-left-out-while-their-pipeline-builds-over-a-depth-pre-pass-android), [nx2android 5164b63](https://github.com/DeathKhan/nx2android/commit/5164b63d07bc3613c2fba4beb4d4817ddd11a476), [NX2navi architecture](https://github.com/tangerineturtle1/NX2navi/blob/main/docs/architecture.md), [HeyListen SWITCHES.md](https://raw.githubusercontent.com/Sacrappy/HeyListen/main/docs/SWITCHES.md), [Hookshot development guide](https://github.com/ItsNotRexed/Hookshot/blob/main/docs/development.md), [Hokkaido issue #32](https://github.com/pavelgajdo/Hokkaido/issues/32)
- The game's own effects: [Digital Foundry's written review](https://www.digitalfoundry.net/reviews/the-legend-of-zelda-ocarina-of-time-remake-one-of-nintendos-best-looking-games-ever) (Navi as a dynamic light, lighting and fog), [Polygon's review](https://www.polygon.com/the-legend-of-zelda-ocarina-of-time-switch-2-review) (Kokiri sunbeams), Gold Skulltula, web and Echo Gem guides ([ZeldaXtreme](https://www.zeldaxtreme.com/ocarina-of-time-remake/gold-skulltulas/), [games.gg](https://games.gg/the-legend-of-zelda-ocarina-of-time-2026/guides/ocarina-of-time-remake-gold-skulltula-locations-all-100-and-rewards)), [IGN: Fairy Thoughts](https://www.ign.com/wikis/ocarina-of-time-remake/All_Fairy_Thoughts_Locations), [IGN: Big Poes](https://www.ign.com/wikis/ocarina-of-time-remake/All_Big_Poe_Locations). Console footage itself was not reviewed
