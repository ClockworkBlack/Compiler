# 03. Settings profile: every object drawn, on a Galaxy Z Fold 7

> *Corrected 3 Dec 2026:* 3 statements below were overturned by later work; each is marked where it stands.

> Status date: 2 December 2026. Banana Native builds: **Stable v0.3.54** (28 Nov), which is v0.3.51's code plus the hand-over notice, and **Preview v0.3.55-preview** (28 Nov). Fixes merged to the `android` branch on or after 30 Nov are in no APK yet (§2). Game: the Switch 2 *Ocarina of Time*, title ID `0400486024DEC000`, update 2.0 (v131072). Device: Galaxy Z Fold 7, Snapdragon 8 Elite for Galaxy (Adreno 830), on Qualcomm's system driver. The owner's phone logs `0x80320027` (512.800.39, April 2025), older than the `0x80320040` this file first assumed.
>
> **Read first:** [the folder README](README.md) has an update for this repository's F7 build and a table of which settings to use when. This file is the picture profile; it is right for light scenes on a cool phone and for testing, not for open areas in normal play.
>
> Goal: every object and item drawn, no pop-in, no flicker, and no object turning a wrong colour, in normal play. Frame rate comes second. Most Adreno 830 numbers here were measured on an AYN Odin 3 by contributors to Banana in their pull requests and the game note; that phone has the same chip and the same 512.800 driver branch as the Fold 7 but has a fan. Other figures name their phone (an Adreno 840, Galaxy S25 logs, an Odin 2). Labels: **[M]** measured (source named), **[E]** estimate, **[U]** unverified.

## 1. Set these once

UI paths are written the way the app shows them. "Game settings" is the game's own page (tap the game on Home). Values marked *live* change while you play. Fog at the cut, the Upscaler, Instanced draws, Frame generation and the Building shaders label also apply at once, and Resolution changes the window at once but the 3D scene at the next start; the rest apply at the next start.

| Setting and where | Ocarina default | 12 GB Fold 7 | 16 GB Fold 7 | What it prevents | Cost |
|---|---|---|---|---|---|
| **GPU driver**: Settings › GPU driver, or Game settings › Performance › Speed › GPU driver. *Corrected 3 Dec 2026 (Banana Native v0.3.54 (41b24b42ee, public mirror github.com/Kaoz625/BananaNative), `GpuDriver.java` lines 93–101, `Recommend.java` lines 13–18, read 3 Dec 2026; chain D3.22):* Game settings (tap the game's tile) › Performance › Speed › GPU driver. Settings › System › GPU driver does not reach Ocarina while the Recommended card's driver applies, as it does on this phone: a game starts on its own pick, else the recommended driver, else the all-games pick | System (the Recommended card picks it for Qualcomm drivers from `0x80320000`) | **System** | **System** | Turnip's own warm-up glow; the 16–49 % of draws that downloaded Qualcomm 891.x drivers skipped at Kokiri on an Adreno 840 **[M]** | Qualcomm-only faults stay (§5) |
| **Keep cave walls (Qualcomm)**: Game settings › Game › Game options; also a live switch in the in-game panel | **Off** in the official app; **on** in the F7 build | **On** (live) | **On** (live) | Walls, rocks, roots, trees and fences that vanish or blink because occlusion counts read 0 on Qualcomm's driver ([01 §1.1](01-symptoms-causes-fixes.md#11-walls-rocks-trees-and-fences-vanish-or-blink-qualcomm-occlusion-counts)) | Stable and Preview close the render pass at every counted report: Hyrule Field 20.1 → 12.5 fps on an Odin 3 **[M]**. `android`-branch builds (PR #629, in no release yet) close it at every 3rd report: about 16 fps there, in a later, hotter sweep in which every report gave 11.9 **[M]**. The next release should carry this, but its content and date are not announced |
| **Draw distance**, **Foliage distance**, **Shadow range**, **Model detail distance**: Game settings › Performance › Advanced; also sliders in the in-game panel (live) | Auto | **Auto** | **Auto** | Far scenery cut off at a hard horizon, plants appearing as Link walks, shadows ending at a line, model swaps | Auto is the slowest. Castle Town market: 3,018 draws and 33.4 ms of GPU time at Auto against 1,885 and 24.7 ms at a test distance of 50 game units (the slider's steps are Long 300, Medium 150, Short 80 and Very short 40) **[M, Adreno 840]** |
| **Fog at the cut**: same place | Off | **Off** | **Off** | A white haze in place of the game's fog (it only acts with a Draw distance set) | None |
| **Full vegetation**: Game settings › Game › Game options | Off, set by the Recommended card (the built-in default is On) | **On** (the card then shows Custom; don't tap Recommended afterwards, which turns it off again) | **On** | Seven near-field plant groups (denser ferns, leafy plants) that are simply not drawn when off | +0.3 ms at Kokiri on an Odin 3 (within noise) to 1.7 ms on an Adreno 840 **[M]** |
| **Hidden layers off** (the "Speedhack"): Game settings › Game › Game options | Off | **Off** | **Off** | Draws of one shader left out everywhere. A former key, removed in v0.3.40, made Castle Town stalls, barrels and walls glow white-green or show the sky's colour; the remaining key was judged only in a few views | None |
| **Upscaler**: hidden for Ocarina; check Settings › Defaults for all games › Upscaler | SGSR 1 | **SGSR 1** | **SGSR 1** | Whole runs over-bright with FSR 1 on Qualcomm's driver (it wrote NaN into the game's exposure). A fix shipped in v0.2.9 but is not phone-confirmed, and the app's own FSR 1 label still warns | None |
| **Shader library**: tick "Also build all shaders now" at Prepare, or Build all on the game's page | Code-only Prepare; shaders are built while you play | **Build all** before the first play | **Build all** | Geometry missing until the run-time layer builds its shader: pop-in for several sessions | One build of about 15–20 min on the phone **[E]** and about 720 MB **[M, player logs]** |
| **Background pipelines**: Game settings › Performance › Advanced (restart) | On (2 threads) | On for the warm-up runs, **Off** once warm (§6) | Same | Draws skipped while their pipeline compiles: missing objects, and object shapes filled with sky, fog and bloom colour | Off: the frame waits for each new pipeline: short for graphics, but 1–4.5 s for a new effect's compute pipeline **[M, PR #697]** |
| **RAM saver**: Game settings › Performance › Advanced | Off | **Off**. Use RAM saver (never Strong) only if the phone keeps killing the game | **Off** | Softer textures; Strong also compiles one pipeline at a time, so pop-in lasts longer | Off uses more RAM |
| **Classic render passes**, **Instanced draws**: Game settings › Performance › Advanced | Off | **Off** | **Off** | Classic passes once drained pipelines one at a time (minutes of missing objects) and have crash reports; instanced draws are untested against these faults | None |
| **Frame rate cap**: Game settings › Performance › Speed, or the in-game panel (live) | 60 (45 and 40 run at 30) | **30** | **30** | Indirect: a cooler phone compiles pipelines faster, so warm-up pop-in is shorter | No 60 fps peaks, which the Adreno 830 rarely reaches outdoors anyway |
| **Frame generation**: Settings › Defaults for all games. *Corrected 3 Dec 2026 (Banana Native v0.3.54 (41b24b42ee, public mirror github.com/Kaoz625/BananaNative), `MainActivity.java` lines 823–830 and 883–913, `Prefs.java` lines 425–431, read 3 Dec 2026; chain D18.21):* Settings › Display › Frame generation | Off | **Off** | **Off** | Generated in-between frames | None |
| **Resolution**: Game settings › Performance › Picture | Performance (Recommended card) | **Performance** | **Performance**, or Balanced if there is GPU time left | Nothing about visibility; Quality's dynamic scene changes size under load | Balanced (a fixed 1280×720 scene) has not been measured; on an Adreno 840, Quality cost 3.7 ms more GPU time than Performance (42.7 against 39.0 ms) **[M]** |
| **Aspect ratio**: Game settings › Performance › Picture | 16:9 | **16:9** | **16:9** | Other shapes are read only at the start and show 2D art beyond 16:9 | Bars on both Fold screens |
| **Building shaders label**: Settings › Display | Number only | **Full text** | **Full text** | A detector, not a fix: shows when draws are still skipped for missing shaders | None |

Leave every Extra environment line empty for play. [§4](#4-leave-these-alone) lists the switches that make things worse.

## 2. Which build to run

| What it brings for visibility | Stable v0.3.54 | Preview v0.3.55-preview | `android` branch (expected in the next release) |
|---|---|---|---|
| Keep cave walls, split at every report | yes | yes | replaced by every 3rd |
| Keep cave walls split at every 3rd report (PR #629, merged 30 Nov) | no | no | **yes** |
| Draws into kept targets wait for their pipeline (#466, v0.3.51) | yes | yes | yes |
| Draws that later passes read wait up to 200 ms for their pipeline (PR #660, merged 30 Nov) | no | no | **yes** |
| "Compiling shaders" hold before play (#575/#576) | no | yes (90 s cap) | yes (300 s cap) |
| Mesh arena handed out per batch: no dropped mesh workgroups or speckled grass in Hyrule Field (PR #620) | no | **yes** | no (PR still open) |
| Lower Ocarina memory caps on 12 GB phones (PR #524) | no | yes | no (PR still open) |
| Slow background pipelines saved before Android kills the game (PR #659; seen on a Fold 7) | no | no | **yes** |
| Prewarm builds graphics pipelines before slow compute ones (PR #697) | no | no | **yes** |
| Qualcomm push-descriptor workaround (PR #661) and mist NaN fix (PR #662) | no | no | no (both open) |

- **On the F7 build** (build 3 and later; the two F7 builds the owner logged on 1 Dec predate #662 and #697): it is Stable v0.3.54 plus #629, #661, #662, #776, #697 and the 200 ms pipeline waits with the cache save, so of the rows above it lacks only the "Compiling shaders" hold, #620 (it enlarges the mesh arena instead) and #524. Stay on it; the rest of this section is for the official app.
- **Today:** Preview carries the boot hold and the mesh-arena fix, both of which cut missing or speckled geometry. It is labelled experimental ("may break a game"), but its notes say Ocarina was run on it. Pick it under Settings › Updates › Update channel › Preview if you accept that. Stable is the safe choice.
- **Next:** the new maintainers' first release should carry the `android` fixes (#629, #660, #659, #697). It comes at least two weeks after 28 Nov, its date is announced first, and it is signed with a new key, so it installs as a new app. Back up saves (game page › Saves › Back up saves) and export the pack before switching. Check its notes for #620, #524, #661 and #662, which are not on `android` yet.

## 3. Notes on the main settings

**Keep cave walls (Qualcomm).** Ocarina decides what to draw from about 1,500–1,800 occlusion counts a frame. On Qualcomm's driver a run of counts late in a long render pass reads 0, so the game stops drawing objects that are in view. The option closes the pass after a counted report. It has no visible effect on Turnip. Banana keeps it off by default because of its cost: an Adreno 840 ran at 5.4 fps with it on at every report **[M]**, and the Stable option's own text says about 7 fps slower in the castle. On the Fold 7 the cost is unmeasured. If the frame rate drops too far on Stable, the option's text suggests turning it on where scenery vanishes and off elsewhere; it is live, so this can be done from the in-game panel (Performance section). Never set its spacing above 3 on builds that have the spacing switch (`DM_VK_OQ_SPLIT_EVERY`): at 4, single distant objects drop out for a frame (a tree stump in 11 of 48 screenshots), and 8 and 16 flicker **[M, Odin 3]**.

**Background pipelines.** With it on, a draw whose Vulkan pipeline is not built yet is skipped. Ocarina draws a depth pass first and then lit draws that must match that depth exactly. So a skipped lit draw leaves the object's shape filled with the sky that was drawn before it, which fog and bloom then brighten, until the pipeline exists ([02](02-gold-flash.md)). Galaxy S25 logs on `0x80320040` report no graphics pipeline libraries **[M, Banana issues #183 and #248]**, and so does the owner's Fold 7 on `0x80320027` **[M, the owner's logs]**. On such drivers Banana has no cache-only try on the frame path, so a pipeline is skipped for a moment unless prewarm has already rebuilt it. In practice prewarm covers most of a warm start: in the S25 log it rebuilt 3,634 graphics pipelines from the cache in 1.5 s, with one draw skipped **[M]**. What remains are pipelines no earlier run recorded: new areas, new effects, first cutscenes. With Background pipelines off, no draw or dispatch is skipped while its pipeline compiles; each genuinely new pipeline holds the frame instead, which costs seconds on a cold cache and only short hitches on a warm one. Draws whose shader is missing from a code-only library, or whose pipeline the driver refuses, are still skipped. That is why the advice is On while warming up and **Off for normal play**. On builds with PR #660, On becomes an acceptable choice too, because opaque and depth draws wait up to 200 ms. Blended draws are still skipped there, and that probably includes item glints, fairy glows, magic and fire (an inference: which draws these effects use has not been traced) **[U]**.

**Shader library.** Banana prepares Switch 2 games code-only by default and translates missing shaders while you play. Until a shader exists, its draws are left out, and the wiki says Ocarina needs several sessions before the pop-in stops. "Build all" makes the whole library first. A Fold 7 translated another game's 35,045 shaders in about 14 minutes **[M]**, so Ocarina's 42,848 should take about 15–20 minutes **[E]**. Keep "Shaders while playing" on as a safety net: with it off and an incomplete library, missing shaders stay skipped for good.

**Distance sliders.** These are speed levers that work by clipping, not by smoother level-of-detail: Draw distance moves the camera's far plane, Foliage distance ends plants nearer, Shadow range ends shadows nearer, and Model detail distance switches to coarser models sooner. Anything below Auto causes pop-in by design. Report 07's earlier advice (Draw distance Medium, Full vegetation off) chose speed. It trades away exactly what this folder is about.

**Full vegetation.** Off is not pop-in. Seven reviewed plant groups are simply left out everywhere. The Recommended card turns it off on every phone; turning it back on costs little.

## 4. Leave these alone

| Setting or switch | Why |
|---|---|
| `DM_VK_OCCLUSION=0` (occlusion counting off) | Geometry stays, but lights and fog flicker. A diagnostic, not a fix |
| `DM_VK_EVENT_WAIT=0`, `DM_VK_EVENT_GATE=0`, `DM_VK_GATE_EVENT=0` | Lighting runs out of order: lighting flashes, a pale outline around Link, dark frames |
| `DM_VK_RC_QUERY_MEM=1` | Link and the foliage are drawn black |
| `DM_VK_MESH=1` on Qualcomm, or `DM_VK_MESH_EMU=0` | Qualcomm's native mesh path draws the foliage depth pass as white spikes; turning mesh emulation off makes trees, plants, houses and doors vanish |
| Keep cave walls spacing above 3 (`DM_VK_OQ_SPLIT_EVERY` ≥ 4) | Objects blink out for single frames |
| Hidden layers off, or any hand-set `DM_VK_SKIP_FS` / draw-skip key | Drops every draw of a shader; one former key made Castle Town objects glow |
| `DM_VK_PSO_WAIT_MS=0`, `DM_VK_CS_WAIT_MS=0` | (v0.3.54; on `android` since 4 Dec `DM_VK_CS_WAIT_MS` applies only with `DM_VK_CS_ASYNC=1`) Brings back skipping at once: sky-coloured object shapes and missing or frozen effects (the whole-scene veil stays fixed by v0.3.51's kept-texture rule) |
| Tapping Skip on "Compiling shaders"; `DM_VK_PREPARE=0`, `DM_VK_PREWARM=0`, `DM_VK_PREWARM_SEED=0` | The game starts before known pipelines exist: stutter and pop-in. One exception: report 12 sets `DM_VK_PREWARM=0` until the one-off warm-up at the title screen is done, because on the owner's phone the compiles beside the game took 29 % of its CPU time; afterwards prewarm stays on |
| `DM_VK_PCACHE=0`, or clearing the game's temporary folder or pipeline cache | Every start becomes a cold start |
| Shaders while playing Off with a code-only library | Missing shaders stay skipped for good |
| RAM saver: Strong | One compile at a time, two texture levels dropped |
| Upscaler FSR 1 (also as the global default) | Over-bright runs on Qualcomm; the fix is not phone-confirmed |
| Downloaded Qualcomm 891.11 / 891.14 drivers, even though the app's driver list marks 891.14 "(recommended)" as its general pick for Qualcomm phones | 16–49 % of draws skipped on a Kokiri path on an Adreno 840 **[M]** (the foliage compute pipeline is refused) |
| Classic render passes, Instanced draws | No gain for Ocarina; crash reports with classic passes |
| Switching GPU drivers back and forth | Each driver has its own pipeline cache, so each switch is a cold start. *Corrected 3 Dec 2026 (Banana Native v0.3.54 (41b24b42ee, public mirror github.com/Kaoz625/BananaNative), `dm/gfx/vk_android/vka_pso.c` lines 141–238, read 3 Dec 2026; chain D3.21):* each driver keeps its own pipeline cache file, so switching back to a driver already warmed starts warm. Only a driver's first start, or a new build of it (as after a firmware update), starts empty |
| On Preview with Turnip: accepting the Recommended card | Preview's Turnip row turns on the Speedhack, Hold 60 fps and Unlocked frame rate. Pick Custom and turn the Speedhack off |
| Raising the texture cache limit on the 12 GB model | Android kills the game; a kill also loses unsaved pipelines |

## 5. Driver: System first, Turnip only as a test

Use the **System** (Qualcomm) driver on both models:

- It is the project's own pick for this game. The profile chooses System for Qualcomm driver versions from `0x80320000`, and the owner's `0x80320027` qualifies. That version is also new enough for prewarm (4 threads) to stay on.
- It is the fastest. Turnip v27.0.0-R3 on an Adreno 830 is about 20 % slower (about 46 against 38 ms of GPU time at Kokiri) **[M, Odin 3]**. A Turnip v27 build of 23 Nov (Banners-AIO, Mesa `dd7dc906`) ran Castle Town at 8.4 fps against 18.8 on Qualcomm's driver with Keep cave walls at every 4th report **[M, Odin 3]**. Speed matters here, because Keep cave walls costs frames and a hot phone compiles pipelines more slowly.
- It compiles up to four background pipelines at once while memory allows (four need about 3.5 GiB free; fewer near the memory-map limit); Turnip compiles one, so its warm-up pop-in lasts longer.
- Turnip has faults of its own: on V39 a white screen for about 40 s after loading, then Link and stalls glowing green during warm-up. The only report in the tracker that literally says "gold" (#285) came from Banners Turnip v27 builds on an Adreno 750.

What System does not fix, all specific to Qualcomm's driver:

- vanishing walls, rocks and trees: turn on Keep cave walls;
- hard-edged white, yellow and blue shards between the Kokiri Forest roots, and occasional tunic colour flips (open PR #661, no setting);
- characters' clothes changing colour with distance (tracker #546, no setting);
- possibly whole lit objects or the whole frame evenly too bright and warm: in another runner on the same GPU and driver branch, a lightmap layer read as layer 0 turned the frame white and gold. Banana's shader translator still has that code path; untested on a phone ([02](02-gold-flash.md) rank 5, no setting).

**When to try Turnip:** if shards or colour flips remain after a full shader library, a warm cache and Background pipelines Off. Use Turnip v27.0.0-R3, which runs the game's mesh programs natively on the Adreno 830, as a one-off A/B. Check the log for "did not take" (a custom driver that silently fell back to the system one) and for driver ID 18. Expect a new cold cache. Never install the downloaded Qualcomm 891.x builds.

## 6. First run and warm-up

1. **Pick the build** (§2). Back up saves before any channel or app change.
2. **Prepare on the charger** with other apps closed and several GB free. Tick "Also build all shaders now", or tap Build all on the game's page afterwards, or import a library built on a PC or Mac.
3. **Set the driver once:** System, before the first start.
4. **Set the table in §1** before the first start, and check that the global Upscaler is SGSR 1. Leave Background pipelines On for now.
5. **First start:** on Preview (and later builds), let "Compiling shaders" finish and do not tap Skip. Stable has no hold, so wait a few minutes on the title screen before loading a save; the prewarm threads use that time.
6. **Warm-up sessions,** capped at 30 fps with the phone cool: visit the places you will play (Kokiri Forest, Hyrule Field, Castle Town market, Kakariko, Death Mountain Trail, Lon Lon Ranch, the dungeons), and stay at least half a minute in each. The pipeline cache is saved at most every 20 s while new pipelines are made. Pop-in is expected only now. Don't switch to other apps mid-session: a game in the background is the low-memory killer's first target.
7. **Let the cache save.** While new pipelines are being made, the cache is saved at most every 20 s, and going to the background or ending a run forces a save. After reaching a new area, keep playing for about 20 s, or press Home briefly. What loses work is Android killing the game: on Stable and Preview a slow pipeline lost to a kill is compiled again at the next start, which was seen on a Fold 7. Ending a run with Stop the game, or by swiping its card away in Recents, is not the low-memory kill described above: the launcher ends the game the same way for both. To be sure new pipelines are kept, keep playing about 20 s after reaching a new area, or go to the Home screen for a moment, before you stop.
8. **Restart and check:** the Building shaders label should show nothing, and the visited areas should have no pop-in.
9. **Then set Background pipelines Off** for normal play (restart). A pipeline that is still new then holds the frame instead of leaving an object missing or wrongly coloured: about 30–60 ms for a graphics pipeline at full clocks, but 1–4.5 s for a new effect's compute pipeline **[M, PR #697, Odin 3]**.
10. **If something still looks wrong,** identify it with [04](04-test-and-diagnosis.md) before changing anything else.

## 7. Trade-offs

- **Keep cave walls:** correct geometry on Qualcomm at a large cost on Stable and Preview (Odin 3: Hyrule Field 20.1 → 12.5 fps, Kokiri village about 20 → 10, Castle Town about 22 → 15 **[M]**). With every-3rd spacing, Hyrule Field ran at 16.2 fps against 20.1 with no split, from two separate sweeps (about 4 fps) **[M, Odin 3, PR #629]**; three spots capped at 30 fps stayed at 30. Kokiri village and Castle Town were not measured at every 3rd report.
- **Auto distances:** keep all scenery but give up the biggest speed lever. Cutting Draw distance to 50 game units saved 26 % of GPU time in the castle market (33.4 → 24.7 ms), and cutting it to 100 saved 41 % in Hyrule Field (27.5 → 16.3 ms); the Long step (300) saved 11 % there **[M, Adreno 840]**.
- **Background pipelines Off:** nothing skipped while pipelines compile, but the frame waits for each new pipeline, up to seconds for a new effect's compute pipeline. On: no long freezes, but brief pop-in and coloured shapes until pipelines exist.
- **Full shader library:** a one-off build and about 720 MB **[M, player logs]**, against several sessions of pop-in.
- **30 fps cap:** steadier and cooler, and faster warm-up. In Banana's Link's house test (Ocarina game note, 10 Nov), a 30 fps cap kept the phone at 62–64 °C against 74 °C uncapped **[M]**.
- **System against Turnip:** System is faster and recommended but keeps the Qualcomm-only faults. Turnip avoids those but is slower, compiles one pipeline at a time and has its own warm-up glow.
- **12 GB and RAM saver:** Off keeps full textures and up to four compile slots but raises the risk of low-memory kills; a kill costs the session and unsaved pipelines.

## 8. Fold 7 specifics

- **Driver version:** the owner's Fold 7 logs `0x80320027` (512.800.39, build of 25 April 2025) on Android 16 **[M, the owner's logs]**. Galaxy S25 logs and a carrier Fold 7 on Android 17 report `0x80320040` (512.800.64). Read it under Settings › Help › Readiness check. The Odin 3 behind most measurements runs `0x80320048` (512.800.72), a later build of the same branch. Results there are likely but unconfirmed on a Fold 7.
- **What the Fold 7's driver family offers:** Galaxy S25 logs on `0x80320040` report no graphics pipeline libraries (#183: driver build `0603ba43d2`; #248: build `f61dec9117`, dated 26 March 2026). The #248 log also shows no mesh shading (so mesh draws go through compute), 32 push descriptors, no placed memory maps and 11,113 MiB of memory on the 12 GB model **[M, Banana issues #183 and #248]**. A Fold 7 on a newer One UI may carry a newer driver build; read it from the Readiness check.
- **Clock caps:** the same S25 log shows CPU caps near 2 GHz at thermal status 1 (a red throttle dot) **[M]**. Banana measured 30–60 ms per pipeline at full clocks and 150–500 ms with the CPU capped at 1 GHz, so caps stretch warm-up pop-in. Samsung's Game Booster can also set per-game resolution, frame rate and Frame Booster; nobody has tested it with Banana **[U]**. Keep Game Booster's resolution at default and Frame Booster off.
- **Memory:** the 12 GB model reports about 10.9 GiB to apps **[M, Banana PR work on a Fold 7]**. Low-memory kills at Lon Lon Ranch hit 6 of 7 runs on a 12 GB Odin 2 **[M]**.
- **Cache loss seen on a Fold 7:** Android killed the game before the cache save, so one 1.2–2.2 s pipeline was compiled again at every start (PR #659, fixed on `android` only).
- **Heat:** the Fold 7 has no fan. On the owner's phone every logged session started hot, and the system cut the GPU to 389–660 MHz of 1,200 at thermal status 3 and to 160–222 MHz at status 4 **[M]** ([report 12](../12-fold7-heat-fix/README.md)). Hot phones compile pipelines several times slower (150–500 ms instead of 30–60 ms each), and the shader layer drops to one worker **[M]**.
- **Screens:** the inner screen is 2184×1968 and letterboxes the 16:9 picture; the cover screen is 2520×1080 (21:9) and pillarboxes it. The aspect ratio is read only at the start, so folding mid-game keeps it. Whether folding mid-run causes glitches is untested **[U]**.
- **Long sessions:** Qualcomm runs can end at the kernel's memory-map limit; the driver-arena fix (PR #776) is on `android` only.

## 9. Open questions

- Is every-3rd-report spacing enough on the Fold 7's driver build? Not by itself: on the owner's `0x80320027` fences still flash with it on, and the cause is unproven (the A/B in [banana/README.md](../../banana/README.md), "Testing the flicker"). Its cost there: 36–42 ms of CPU a frame in dense frames on a hot phone **[M]**.
- Does the Fold 7's driver show the Kokiri shards (#661) and the clothes colour flips? Neither has been tested on a Samsung driver build.
- What is the Fold 7 driver's `maxStorageBufferRange`? If it is 128 MiB, Hyrule Field mesh batches can overflow on Stable and `android` builds (Preview has the per-batch arena).
- When will the new maintainers' first release ship, and will it include #620 and #524 from the preview branch?

## Sources

- [Ocarina game note: Recommended settings, Draw distance, Foliage distance, Shadow range, Fog at the cut, Found on this game, Open](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/dm/games/0400486024DEC000/README.md)
- [Ocarina profile game.tsv](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/dm/games/0400486024DEC000/game.tsv)
- [docs/advanced_settings.tsv](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/docs/advanced_settings.tsv) and [docs/env_switches.tsv](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/docs/env_switches.tsv)
- [rendering.md: draws that later passes read were skipped while their pipelines were made](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/docs/reference/rendering.md#draws-that-later-passes-read-were-skipped-while-their-pipelines-were-made-android)
- [rendering.md: hidden layers that are not hidden everywhere](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/docs/reference/rendering.md#hidden-layers-that-are-not-hidden-everywhere-skip_layers)
- [shaders.md: FSR's RCAS wrote NaN on Qualcomm's driver](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/docs/reference/shaders.md#fsrs-rcas-wrote-nan-on-qualcomms-driver-android)
- [memory.md: RAM saver](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/docs/reference/memory.md#ram-saver-also-trims-the-texture-cache-and-the-finest-texture-level-android)
- [wiki: Live shader building](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/wiki/Live-Shader-Building.md)
- [android/README.md: custom GPU drivers](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/android/README.md#custom-gpu-drivers)
- Pull requests [#629](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/629), [#660](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/660), [#659](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/659), [#697](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/697), [#661](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/661), [#662](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/662), [#700](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/700)
- Releases [v0.3.54](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/releases/tag/v0.3.54), [v0.3.55-preview](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/releases/tag/v0.3.55-preview), [v0.3.52-preview](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/releases/tag/v0.3.52-preview)
- Issues [#183](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/issues/183), [#248](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/issues/248), [#285](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/issues/285), [#546](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/issues/546)
