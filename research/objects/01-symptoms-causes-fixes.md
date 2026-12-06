# 01. Symptoms, causes and fixes

> *Corrected 3 Dec 2026:* 3 statements below were overturned by later work; each is marked where it stands.

> Status date: 2 December 2026. Every cause known to make an object or item in the Switch 2 *Ocarina of Time* vanish, pop in, flicker or take a wrong colour on Banana Native, checked against Banana's own docs, tracker and code (`android` branch at `f885e9e7`) and, for causes found elsewhere, against the other projects that run the same game. Device in mind: Galaxy Z Fold 7 (Adreno 830) on Qualcomm's system driver. The gold-flash question has its own file, [02](02-gold-flash.md); settings are in [03](03-settings-profile.md).
>
> **Status words.** *Fixed* means in a published release. *Fixed, unreleased* means merged into `android` but in no APK yet (§0). *Workaround* means a setting avoids it. *Open* means no build fixes it yet; a proposed fix may exist as an unmerged pull request. *Fixed in Preview only* means a Preview release has the fix but Stable and `android` do not. *By design* means it is a speed lever or the game's own behaviour. Numbers are labelled **[M]** (measured, source named), **[E]** (estimate) or **[U]** (unverified).

## 0. Builds, and where to look

The current builds are **Stable v0.3.54** and **Preview v0.3.55-preview**, both from 28 November. Each adds only the hand-over notice: Stable runs v0.3.51's code (22 Nov), and Preview runs v0.3.53-preview's. Fixes merged after that reach players only in the new maintainers' first release, due at least two weeks after 28 Nov (details in [05](05-upstream-work.md)).

| What you see | Most likely causes on a Fold 7 (System driver) | Section |
|---|---|---|
| Walls, rocks, roots, trees or fences missing or blinking, even standing still | Qualcomm occlusion counts reading 0 | [1.1](#11-walls-rocks-trees-and-fences-vanish-or-blink-qualcomm-occlusion-counts) |
| Objects, effects or plants appear a moment late the first time | Shaders or pipelines still being built | [2.1](#21-shaders-built-while-you-play)–[2.5](#25-the-pipeline-cache-is-lost-or-reset) |
| Scenery or plants appear as you walk, at a fixed distance | Distance sliders below Auto; the game's own handheld detail and grass radius (Full vegetation off instead leaves some ferns and leafy plants out everywhere) | [2.7](#27-distance-sliders-full-vegetation-and-the-games-own-detail-levels) |
| Hard-edged white, yellow or blue patches where an object should be | Qualcomm push-descriptor fault (PR #661), or a draw skipped during warm-up | [3.1](#31-sky-coloured-shards-in-place-of-objects-qualcomm-push-descriptors-pr-661), [2.2](#22-draws-skipped-while-pipelines-compile) |
| An object glows or turns gold, then is normal again | Several candidates; see [02](02-gold-flash.md) | [3](#3-objects-turn-gold-white-green-or-another-wrong-colour) |
| Characters' clothes change colour as you approach | Qualcomm-only, untraced (#546) | [3.2](#32-clothes-change-colour-with-distance-qualcomm) |
| A white cloud flashing at the Kokiri Forest exit | Mist shader NaN (PR #662) | [3.5](#35-white-cloud-at-the-kokiri-forest-exit-mist-nan-pr-662) |
| White sparkles or dashes along edges, grass tips | Mesh depth/colour mismatch on the compute mesh path | [1.4](#14-mesh-draws-through-compute) |
| Patches of grass or mesh-drawn scenery missing in Hyrule Field; the log says `some mesh workgroups were not drawn` | Mesh output larger than the device's storage-buffer limit (fixed only in Preview, PR #620) | [1.4](#14-mesh-draws-through-compute) |
| A surface black or flat for a frame or two after loading | Textures read only through the texture pool | [4.1](#41-lit-surfaces-black-for-a-frame-or-two-after-a-load) |
| Pop-in or missing objects that grow over a long session, or the game closing | Memory maps running out; low-memory kills on 12 GB | [4.3](#43-long-sessions-memory-maps-and-low-memory-kills) |
| Something glows that also glows on the console | Gold Skulltula trees, golden webs, the Echo Gem, Navi, markers | [5](#5-the-games-own-behaviour) |

## 1. Objects vanish, blink or flicker

### 1.1 Walls, rocks, trees and fences vanish or blink (Qualcomm occlusion counts)

**Workaround (off by default) · Qualcomm's driver only · Fold 7: high**

- **What you see:** with Keep cave walls off (the default), scenery that should be visible disappears or blinks out: the cave walls and arch on Death Mountain Trail (sky or only a shadow shows through), a rock wall and a stone block on Deku Tree B1, thin roots at the Kokiri Forest entrance and distant canopy, a tree or stump and the far fences in Hyrule Field. It depends on the camera angle and happens standing still. It can be a steady hole or a one-frame blink.
- **Why:** the game decides on the CPU what to draw from its own occlusion counts, about 1,500–1,800 a frame, which Banana measures with Vulkan occlusion queries and the game reads about two frames later. On Qualcomm's driver a run of about 15 queries late in one long render pass with a depth attachment reads 0 in 60–95 % of frames **[M, Odin 3]**, so the game culls objects that are on screen. Ending the pass right after a counted report brings the counts back. Why is unknown: a stand-alone Vulkan test on the same phone and driver counted correctly. Turnip is unaffected.
- **What to do:** turn on Game settings › Game › Game options › **Keep cave walls (Qualcomm)**; it is live, and also a switch in the in-game panel. On Stable and Preview it closes the pass at every counted report, which is expensive (Hyrule Field 20.1 → 12.5 fps, Kokiri village about 20 → 10, Castle Town about 22 → 15 on an Odin 3 **[M]**; the option's own text says about 7 fps slower in the castle). The option's text suggests turning it on where scenery vanishes and off elsewhere.
- **State:** the workaround first shipped in v0.3.15 (13 Nov), opt-in; live switching came in v0.3.40. PR #629 (merged 30 Nov, unreleased) closes the pass only at every 3rd report: no drop-outs at the spots tested, Hyrule Field about 16 fps in a separate sweep on a warm phone, in which every report gave 11.9 and every 4th 17.2 **[M, Odin 3, PR #629]**; that sweep and the drop-out counts ran on a test build that also had PR #661 and a mist-shader patch. At every 4th report single distant objects drop out for a frame (a stump in 11 of 48 screenshots, canopy pieces in 15 of 80); at every 5th, 6th and 8th report it is worse than no split at all (two Kokiri reports read 0 in 29–43 % of frames, against 8 of 309 with no split; every 7th was not measured); 8 flickers mildly and 16 strongly **[M]**. Not yet checked at every 3rd: Kokiri village, Castle Town market and Death Mountain Trail. The root cause is open; tracker #546.
- **Sources:** [game note: Death Mountain Trail cave geometry](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/dm/games/0400486024DEC000/README.md), [PR #629](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/629), [game.tsv](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/dm/games/0400486024DEC000/game.tsv), [rendering.md: samples-passed reports counted with Vulkan occlusion queries](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/docs/reference/rendering.md#samples-passed-reports-counted-with-vulkan-occlusion-queries).

### 1.2 Occlusion counting must stay on

**Fixed (since 8 Nov) · all drivers · Fold 7: only if you change it**

- **What you see:** only when counting is turned off (`DM_VK_OCCLUSION=0`, or builds before 8 Nov): walls stay, but lights, fog and leaves flicker, and fog can appear over Link.
- **Why:** the game also uses these counts for lights and fog. Writing a constant into every report makes the difference between two reports read as "hidden". Since 8 Nov reports are counted, and unknown results and skipped draws count as visible.
- **What to do:** nothing. Never use `DM_VK_OCCLUSION=0` (or `DM_VK_RC_QUERY_MEM=1`, which drew Link and the foliage black) as a fix. Switches from other projects such as `DM_VK_OQ_REUSE` do nothing in Banana.
- **Sources:** [rendering.md](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/docs/reference/rendering.md), [game note](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/dm/games/0400486024DEC000/README.md).

### 1.3 Open flicker reports on Qualcomm drivers (tracker #546)

**Open · Qualcomm drivers · Fold 7: high**

- **What you see:** players on Qualcomm drivers report objects and textures blinking between visible and invisible, rocks flickering even with Keep cave walls on, white flashes on rocks, pillars and buildings (Zora's Domain), white or black patches, and flickering plants and clothes. Turnip comparisons in these reports were mostly clean.
- **Why:** no single cause. #546 gathers eight reports, none traced. Known contributors: the occlusion counts of 1.1, the mesh position mismatch of 1.4 (likely fixed in v0.3.24, unconfirmed), and the push-descriptor fault of 3.1.
- **Fold 7 link:** a Galaxy S25 on Samsung's `0x80320040` driver (the owner's Fold 7 runs the older `0x80320027`) saw textures flicker between visible and invisible in the Deku Tree on v0.3.13 (#183). Later Galaxy S25 logs on the System driver exist: #248 (v0.3.20, which reports grass flickering) and #338 (from v0.3.25, crashes and memory maps). The last was posted on 17 Nov, so none comes from a current build.
- **What to do:** Keep cave walls on. If flicker remains, compare with Turnip, then post a log and clip to #546 ([04 §7](04-test-and-diagnosis.md#7-reporting-upstream)).
- **Sources:** [#546](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/issues/546), [#183](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/issues/183), [#495](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/issues/495), [#378](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/issues/378).

### 1.4 Mesh draws through compute

The game draws its grass, foliage, many houses and parts of Castle Town with mesh shaders. Qualcomm's Adreno 830 drivers do not offer mesh shading, so Banana runs those programs as compute and draws their output. Banana has done this since v0.3.12 on drivers without mesh shading, and since v0.3.13 also on Qualcomm drivers that offer it (Adreno 840). The game draws such objects twice, a depth-only pass and then a colour pass that must hit exactly the same depth, which is where most mesh faults come from.

**White specks, streaks and shining edges (#222). Likely fixed in v0.3.24, still reported · both drivers · Fold 7: high**

- **What you see:** grass tips and vines that shine with white specks; white dashes, streaks or blocks along doors, trees, roof edges and the Kokiri treehouse; log and wooden tunnel entrances that flash or shine. They shimmer as the camera moves.
- **Why:** in the compute form the two passes can round the position differently, because the compiler may fuse multiply-adds in one program and not the other. Where the depths differ, the exact depth test fails and the sky shows through as specks. Since v0.3.24 every float result in those programs is marked so the compiler cannot fuse them.
- **State:** shipped in v0.3.24 (14 Nov) as "a likely fix" that is "not yet confirmed on a phone", and on in every build since. Not confirmed: white grass streaks were still seen on Turnip V39 on 23 Nov, and a Galaxy S25 grass-flicker report on the System driver (#248, v0.3.20) has never been retested. An Odin 3 (Adreno 830) showed the speckles on both drivers hours before v0.3.24 shipped. The earlier suspect, unwritten triangle slots, was ruled out by reading the code.
- **What to do:** nothing to switch. Report remaining specks on the System driver with a screenshot and log in #546 (Turnip: #222). Turnip v27.0.0-R3 runs the mesh programs natively and avoids the compute form, which makes a useful A/B.

**Grass and mesh pieces missing in Hyrule Field (arena overflow). Fixed in Preview only · both drivers · Fold 7: medium**

- **What you see:** in large open areas, mainly Hyrule Field, patches of grass and parts of mesh-drawn scenery are not drawn, so the grass looks speckled. The log says `some mesh workgroups were not drawn`.
- **Why:** each submission's mesh output goes into one buffer that cannot exceed the device's storage-buffer limit (128 MiB on an Adreno 740 with both drivers); Hyrule Field asked for 128–141 MiB **[M]**. PR #620 hands the buffer out per batch instead and shrinks batches after an overflow.
- **State:** PR #620 is open and conflicts with `android`; it is only in Preview builds (v0.3.52-preview and later). Castle Town peaked at 76 MiB per submission on stock v0.3.51 (no overflow) **[M, Odin 2 (Adreno 740) on Turnip V39, PR #620]**. The Fold 7's own limit is not known **[U]**.
- **What to do:** if the log line appears on Stable, the only fix today is the Preview channel. Raising `DM_VK_MESH_EMU_MB` does not help, because the limit is the device's.

**See-through or flickering objects (the colour pass took the depth pass's data). Fixed in v0.3.13**

Before v0.3.13, both draws of the same mesh command list took the depth pass's output, so Qualcomm's driver refused the colour pipeline (`-13`) and objects turned see-through, while Turnip drew garbage. Fixed on 12 Nov (v0.3.13). A Turnip player on an Adreno 740 confirmed the flicker gone (#180); no player has confirmed the Qualcomm see-through case. If a current log shows `-13; its draws are skipped` lines, report them.

**Qualcomm's own mesh path drew white spikes. Avoided by default since v0.3.13**

On drivers that offer mesh shading (seen on an Adreno 840), Qualcomm's driver drew the foliage depth pass as glowing white zig-zag spikes, a driver fault that is still open. Banana turns native mesh off on Qualcomm's driver, so it does not arise on the Fold 7, whose driver has no mesh shading anyway. Never set `DM_VK_MESH=1`; leave Settings › Advanced › Mesh prepass workaround at Auto.

**Turning mesh emulation off.** `DM_VK_MESH_EMU=0` skips the mesh programs: about 3.5 times less GPU work on an Adreno 740 **[M, Turnip, #394]**, but turf, foliage, houses and doors vanish. Never use it.

**Turnip notes.** Turnip v27.0.0-R3 offers mesh shading on the Adreno 830, so Banana takes the native path there: Kokiri Forest drew correctly, about 20 % behind Qualcomm's driver in GPU time **[M, Odin 3]** (only Kokiri was checked). Swap2-Native, a sibling runner, found single-frame flashes of fern shadows and missing grass in Kokiri Forest on Turnip's compute path (cause open; not recorded in Banana).

Sources: [rendering.md: mesh draws through compute, white streaks](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/docs/reference/rendering.md#mesh-draws-through-compute-white-streaks-where-a-depth-prepass-and-an-equal-pass-meet), [rendering.md: wrong meeting of a record](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/docs/reference/rendering.md#mesh-draws-through-compute-matched-to-the-wrong-meeting-of-a-record), [rendering.md: depth-only prepass drawn as spikes](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/docs/reference/rendering.md#depth-only-mesh-prepass-drawn-as-spikes-on-qualcomms-driver), [v0.3.24](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/releases/tag/v0.3.24), [v0.3.13](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/releases/tag/v0.3.13), [#222](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/issues/222), [#237](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/issues/237), [#248](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/issues/248), [PR #620](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/620), [android/README.md: custom GPU drivers](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/android/README.md#custom-gpu-drivers), [Swap2-Native Ocarina note](https://github.com/mamcjr/Swap2-Native/blob/main/dm/games/0400486024DEC000/README.md).

### 1.5 Lighting work out of order (fixed)

**Fixed · all drivers · Fold 7: none with defaults**

The game hands lighting work between its GPU queues with events: the ambient-cache pass waits for the SH lighting pass. While the replay ignored those waits, lit objects read the previous frame's lighting; upstream, on the Mac, this showed as a pale outline around Link and scene-wide lighting flashes. v0.2.8, the first release that honoured the waits, passed a wait as soon as a CPU thread began waiting, which gave one to three whole dark frames every few seconds while walking (#98). Waits shipped in v0.2.8 and "gates" (the GPU waits for the game's CPU signal, with the CPU's writes made visible) in v0.2.9; #98 was fixed in v0.2.9. The CPU's per-frame lighting clear, which landed while the GPU was reading it in about 4 of 400 frames before the waits existed (8 Nov) **[M, Adreno 840]**, is now ordered by the waits and gates; that this ends it is inferred, not re-measured. **Keep `DM_VK_EVENT_WAIT`, `DM_VK_EVENT_GATE` and `DM_VK_GATE_EVENT` at their defaults.** One documented limit remains by design: work recorded for a gated frame reads memory as it was before the CPU's signal (texture uploads, render conditions, indirect counts); no symptom has been tied to it. Turnip had a related present problem (tearing, older frames flashing back), fixed in v0.3.13. Sources: [nvn-objects.md: GPU event and sync waits](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/docs/reference/nvn-objects.md#gpu-event-and-sync-waits-order-work-across-queues-on-the-vulkan-replay), [#98](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/issues/98).

## 2. Pop-in: objects appear late

### 2.1 Shaders built while you play

**By design (avoidable) · all drivers · Fold 7: high**

- **What you see:** after a code-only Prepare, the picture is half empty at first; in each new area, geometry and effects appear a few seconds after they come on screen, for several sessions. A small counter shows while it happens; set Settings › Display › Building shaders label to Full text to read it as "Building shaders (N)".
- **Why:** since v0.3.40, Prepare of a Switch 2 game is code-only by default and missing shaders are translated while you play. A draw whose shader is missing is skipped; a compute dispatch with a missing shader is skipped too, so later passes can look wrong for a while. A starter set of 547 shaders is requested at the title screen. The release notes say Ocarina "needs a few sessions" before the pop-in stops.
- **What to do:** build the whole library: tick "Also build all shaders now" at Prepare, or tap Build all on the game's page, or import a library. About 15–20 minutes on a Fold 7 **[E]** (a contributor's Fold 7 translated another game's 35,045 shaders in about 14 minutes during Prepare **[M, PR #280]**). Keep "Shaders while playing" on as a safety net. On Hokkaido, which embeds Banana, a Galaxy S24+ user (Xclipse 940 GPU, not an Adreno) reported character overexposure and white glow gone after building all 42,848 shaders.
- **Sources:** [android/SHADERS.md](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/android/SHADERS.md), [wiki: Live shader building](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/wiki/Live-Shader-Building.md), [v0.3.40 notes](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/releases/tag/v0.3.40), [Hokkaido issue #32](https://github.com/pavelgajdo/Hokkaido/issues/32).

### 2.2 Draws skipped while pipelines compile

**By design, partly fixed · all drivers · Fold 7: high**

- **What you see:** on a start without a pipeline cache (first start, new app version or driver, cleared cache) and the first time something is seen: objects missing for a moment, or an object's shape filled with the sky's colour, brightened by fog and bloom, until it draws normally. On v0.3.50 this was a white veil over the whole scene for 20–30 s **[M, Odin 3, PR #660]**. On Turnip, Castle Town's first visits showed white boxes and missing objects for a minute or more.
- **Why:** with Background pipelines on (the default), a draw whose Vulkan pipeline is not built yet is skipped while a background thread builds it. Ocarina draws the sky first, then a depth pass, then lit draws that must match that depth exactly; skip the lit draw and the sky stays in its shape. On drivers without graphics pipeline libraries, which the owner's Fold 7 log on `0x80320027` (`graphics pipeline libraries: not on this device`) and Galaxy S25 logs on `0x80320040` show, there is no quick cache-only try, so a pipeline is skipped for a moment unless prewarm already rebuilt it. Up to four compiles run at once on Qualcomm, one on Turnip or with RAM saver Strong.
- **State:** the whole-scene veil was fixed by the kept-texture rule (#466) in v0.3.51, which Stable players got with v0.3.54. PR #660 (merged 30 Nov, unreleased) makes depth, opaque, discarding, multi-target, small-target and memory-writing draws wait up to 200 ms; on an Odin 3 skipped draws per fresh run fell from 6,109–22,634 to 1,655–3,531 **[M]**. Blended full-size draws (particles, decals, overlays) are still skipped until built.
- **What to do:** warm the cache (§2.4), stay on one driver, don't clear the game's temporary files. To stop draws being skipped while their pipelines compile, set Background pipelines Off (restart). Each new pipeline then holds the frame instead: for seconds on a cold cache, a short hitch on a warm one. Draws whose shader is still missing (§2.1) or whose pipeline the driver refuses (§2.8) are skipped either way. [03](03-settings-profile.md) recommends On while warming up and Off for normal play.
- **Sources:** [rendering.md: draws that later passes read were skipped](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/docs/reference/rendering.md#draws-that-later-passes-read-were-skipped-while-their-pipelines-were-made-android), [PR #660](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/660), [PR #466](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/466).

### 2.3 Effects missing or frozen the first time (compute)

**Workaround · all drivers · Fold 7: medium**

- **What you see:** on a cold cache, the first time an effect shows up (a Deku Seed shot, for example) the frame hitches for up to 150 ms and the effect is then missing or frozen for seconds. Work a scene does once at load can stay wrong for the whole scene; in another game this left the sky black. That outcome has not been seen in Ocarina.
- **Why:** a compute pipeline not in the cache is built in the background; the dispatch waits up to 150 ms, then is skipped (v0.3.54, the F7 builds' base; on Banana's `android` branch since 4 Dec, `dfbe300a`, a dispatch waits by default and skips only with `DM_VK_CS_ASYNC=1`). Ocarina has 3,587 effect compute programs, too many to build ahead, and its compute compiles took 1–4.5 s on Qualcomm drivers **[M]**. Only one dispatch at a time gets the wait.
- **What to do:** leave and re-enter, or restart, once the pipeline is cached. For a test, `DM_VK_CS_ASYNC=0` in Extra environment makes the frame wait instead (a freeze of up to about 4 s the first time).
- **Sources:** [rendering.md: a skipped compute dispatch of work the game does once stays undone](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/docs/reference/rendering.md#a-skipped-compute-dispatch-of-work-the-game-does-once-stays-undone-android), [PR #486](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/486), [PR #697](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/697).

### 2.4 Prewarm, the profile's seed and the "Compiling shaders" hold

**Partly fixed (Preview), more unreleased · all drivers · Fold 7: high**

- **What you see:** on a first start, after a driver change, or in areas no earlier run reached: pop-in and stutter while pipelines compile (*corrected 3 Dec 2026*, chain D3.21: after a change to a driver with no cache and list of its own yet, or to a new build of it; switching back to a driver already warmed starts warm; section 2.5). On builds with the hold, a "Compiling shaders" screen with a count, time left and Skip covers the start.
- **Why:** each run records the pipelines it builds in a per-driver list next to the pipeline cache. At the next start up to four prewarm threads rebuild that list plus the profile's built-in seed. Anything outside the list and seed is compiled during play. The hold stops the game until the list is built or the cap passes.
- **State:** the hold is in Preview builds since v0.3.52-preview (90 s cap) and on `android` since 30 Nov (300 s cap); Stable has none. PR #697 (unreleased) builds graphics pipelines before slow compute ones: the Odin 3's worst cold-start frame fell from 21.7 s to 4.5 s (median) **[M]**. A Galaxy S25 warm start rebuilt 3,634 graphics pipelines from the cache in 1.5 s with one draw skipped **[M]**.
- **What to do:** let the hold finish (never tap Skip); on Stable, wait a few minutes on the title screen before loading a save; walk through the places you play once.
- **Sources:** [PR #576](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/576), [PR #697](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/697), [v0.3.52-preview notes](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/releases/tag/v0.3.52-preview), [#248](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/issues/248).

### 2.5 The pipeline cache is lost or reset

**Fixed, unreleased · all drivers · Fold 7: high (seen on a Fold 7)**

- **What you see:** the same objects pop in, or the same hitch happens, at every start in places already visited; or after an update or driver switch the first scene stalls again (one 15–23 s freeze after a big update on an Odin 3 **[M]**) (*corrected 3 Dec 2026*, chain D3.21: a driver switch only on a driver's first start, or on a new build of it; see Why).
- **Why:** while pipelines are being made, the cache is saved at most every 20 s, and a save is forced when the game goes to the background or ends. Before PR #659, slow background pipelines waited for the 20 s save and were lost when Android's low-memory killer ended the game first. On a Galaxy Z Fold 7, one Ocarina pipeline (1.2–2.2 s to build **[M, PR #659]**) was rebuilt at every start for that reason. The cache also starts empty after a GPU driver change, a new shader chain, a library update that changed more than half its shaders, or clearing Storage › game temporary files. *Corrected 3 Dec 2026 (Banana Native v0.3.54 (41b24b42ee, public mirror github.com/Kaoz625/BananaNative), `dm/gfx/vk_android/vka_pso.c` lines 141–238 and `vka_pckeep.h` lines 72–94, read 3 Dec 2026; chain D3.21):* the cache starts empty after the first start on a driver with no cache of its own yet, or on a new build of the driver; switching back to a driver already warmed keeps its file. It also starts empty after a library update whose changed or dropped shaders, counted over every update the file was carried across, exceed half its unchanged ones (`DM_VK_PCACHE_KEEP`, default 50), or after clearing the game's temporary files.
- **What to do:** until a release has #659: after reaching a new area keep playing about 20 s, or go to the Home screen for a moment; close other apps so Android doesn't kill the game; stay on one driver; don't clear the game's temporary files.
- **Sources:** [PR #659](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/659), [memory.md](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/docs/reference/memory.md), [#636](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/issues/636).

### 2.6 New scenery freezes the frame on a cold cache (compute mesh forms)

**Open (by design today) · Qualcomm's driver · Fold 7: high**

- **What you see:** on a cold cache, the picture freezes for seconds when new foliage, houses or other mesh-drawn scenery first appears, instead of the objects being missing. Their generated vertex pipeline can still pop in briefly.
- **Why:** the Fold 7's driver has no mesh shading, so since v0.3.12 Banana runs the game's mesh programs as compute "forms" and draws their output. These forms are built synchronously on the frame path; only a form the driver refuses has its draws skipped. Building them in the background, or during Prepare, is listed as future work.
- **What to do:** no setting removes this; a warm cache does. Turnip v27.0.0-R3 runs mesh programs natively on the Adreno 830, but native mesh pipelines are also built on the frame path, and it is about 20 % slower **[M, Odin 3]**.
- **Sources:** [rendering.md: mesh draws through compute](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/docs/reference/rendering.md), [PR #697](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/697).

### 2.7 Distance sliders, Full vegetation and the game's own detail levels

**By design (speed levers) · all drivers · Fold 7: high, because the Recommended card turns Full vegetation off and older speed advice lowers the sliders**

- **Distance sliders** (since v0.3.40; game page › Performance › Advanced, and the in-game menu's Performance section, both live). Each moves one of the game's own distance decisions closer to the camera:
  - *Draw distance* caps the main camera's far plane, so the game's own culling drops everything beyond it: a hard horizon in fields, and scenery that appears as Link walks. It is a clip, not a level-of-detail change.
  - *Foliage distance* scales the game's six foliage distances (low trees, their shadows and leaves, ornaments, undergrowth), so plants end nearer and appear as you walk. Grass blades are not affected.
  - *Shadow range* caps the last shadow cascade: at Short and Very short, shadows are expected to stop at a line and Kokiri trees past it to lose their shadow (the game note's reading of the game's settings; not yet phone-checked).
  - *Model detail distance* switches people, buildings and props to simpler models sooner.

  All default to **Auto** (the game's own values), and no Recommended row changes them; keep them there. Measured gains of lowering them: Castle Town market 3,018 draws and 33.4 ms of GPU time at Auto against 1,885 and 24.7 ms at Draw distance 50 **[M, Adreno 840]**; Foliage distance at 25 % saved 3.8 ms at Kokiri on an Odin 3, though the menu's lowest choice is 35 % **[M]**. With a short Draw distance, Fog at the cut hides the cut in a thick white haze; leave it Off. Pushing the game's own distances past their caps is not offered in the menu; the foliage switch accepts up to 200 % through the environment, which nobody has tested in Banana; Hookshot, a PC recompile of this game, found far foliage flickering past 150 %, so leave it at Auto.
- **Full vegetation** (game page › Game › Game options; next start). The Recommended card turns it off on every phone, which leaves seven reviewed near-field plant groups (denser ferns and leafy plants) undrawn everywhere. That is a constant omission, not pop-in. Turn it on for every plant: +0.3 ms at Kokiri on an Odin 3 on the System driver (within noise), about 1.6–1.7 ms on an Adreno 840 **[M]**. The card then shows Custom; **don't tap Recommended afterwards**, which removes your choice and turns it off again.
- **The game's own detail levels.** Banana runs the game in handheld mode on every Resolution preset, so models switch to simpler versions at the game's handheld distances (a start coefficient of 0.8 against 1.0 docked), and foliage uses its handheld set. A Switch 2 in handheld mode shows the same; judge pop-in against handheld footage, not docked. The game also stops updating and drawing far actors on its own. Console (docked) mode exists only as a tester option, is unverified on phones and costs more GPU time.
- **Turnip note:** one user on Turnip v30 (Adreno 830) reported wrong shadows on every map and red rectangles at the Temple of Time and the Great Fairy area with Draw distance at Medium (#418, no log, unanswered).

Sources: [game note: Draw distance, Foliage distance, Shadow range, Fog at the cut, vegetation detail](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/dm/games/0400486024DEC000/README.md), [game.tsv](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/dm/games/0400486024DEC000/game.tsv), [advanced_settings.tsv](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/docs/advanced_settings.tsv), [wiki: Side panel in game](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/wiki/Side-Panel-In-Game), [#418](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/issues/418).

### 2.8 Downloaded Qualcomm 891.x drivers skip foliage

**Workaround: don't use them · Fold 7: only if selected**

Qualcomm's custom drivers 891.11 and 891.14 refuse Ocarina's foliage compute pipeline (error `-13`), and a refused pipeline is skipped for good, so foliage and particles that depend on it are missing: 16–49 % of draws were skipped on a Kokiri path **[M, Adreno 840]**; the refusal was reproduced on an Odin 3 (Adreno 830). The only fix is a manual library rewrite on a computer. The app marks 891.14 "(recommended)" in its driver list as its general pick for Qualcomm phones. When Ocarina is set to a Turnip driver, the app's own note also names 891.14 as a faster choice. For Ocarina, ignore both and keep the System driver. Sources: [PR #166](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/166), [shaders.md](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/docs/reference/shaders.md), [game note](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/dm/games/0400486024DEC000/README.md).

### 2.9 Items and effects

No source names an item, pickup or token (rupees, hearts, chests, Gold Skulltula tokens, shop items, items Link holds, fairies) that fails to draw on Banana or on the PC recompiles of this game. The one item named anywhere is Link's slingshot: on nxnative's Mac host it left white streaks and lost parts for a frame, from a uniform-read bound that Banana's Android path never had (§4.5); it is still worth a look on the Fold 7. Items follow the general rules above:

- glints, sparkles, fairy glows, magic and fire are **blended** draws, which stay skipped until their pipeline exists even with PR #660's wait, so they can pop in on a cold cache (the mapping of item glints to blended draws is inferred, not traced) **[U]**;
- effect simulations are **compute**: missing or frozen while they compile (§2.3);
- small distant objects share the **occlusion** drop-outs of §1.1;
- 3D item previews in the pause menu redraw every frame and can lack parts for a moment on first view; pictures drawn once, such as the blurred item-wheel background, should be protected by v0.3.51's kept-texture rule (inferred from how the rule works, not checked) **[U]**.

The two item-adjacent reports are a shop counter flashing white and a yellow floor stain by the Rupee mini-game building, both on Qualcomm drivers only (#301), and holes in pause-menu previews on one PC recompile (AMD only). To check, cut grass and watch the debris and drops, and open the item menu twice after a cold start.

## 3. Objects turn gold, white, green or another wrong colour

The ranking of these for the "gold, then back to normal" symptom is in [02](02-gold-flash.md). Here each cause is described once.

### 3.1 Sky-coloured shards in place of objects (Qualcomm push descriptors, PR #661)

**Open, fix unmerged · Qualcomm's driver · Fold 7: high**

- **What you see:** hard-edged white, yellow and blue patches, which are the sky, where a solid object should be. First pinned down between the big roots in Kokiri Forest, from the first frame after a save loads there; builds without the workaround also showed sky shards over parts of the Kokiri path and Hyrule Field views. A tester also saw Link's tunic switch between green and red at times on the same driver, and not after the workaround (never traced).
- **Why:** Banana sends small descriptor sets as push descriptors (up to the driver's 32) and binds a full set for larger layouts (the game's root material has 33), so pushes and set binds alternate. On Qualcomm's driver a later push changed what an earlier draw read: the object used another object's matrix block, failed its exact depth test, and left the sky showing. The PR's workaround adds one push with the host's own layout after each set bind. The driver fault is the author's inference; there is no stand-alone reproduction.
- **State:** PR #661, opened 25 Nov, is open and unreviewed. It was rebased on 1 Dec onto an `android` that already had PR #772 (which changed Qualcomm push handling), but the forge again reports it not mergeable with today's `android`, so it needs another rebase and a re-test. Tested only on an Odin 3 (`0x80320048`); Turnip draws the scene correctly. A Galaxy S25 on `0x80320040` and the owner's Fold 7 on `0x80320027` (its log: `push descriptors yes (32)`) use 32 push descriptors too, so the triggering pattern exists on Samsung's driver.
- **What to do:** no setting avoids it on the System driver. A Turnip build (v27.0.0-R3) avoids it at about 20 % less speed (about 46 against 38 ms of GPU time at Kokiri) **[M, Odin 3]**. Once a build has #661 the log shows `[auto] DM_VK_PUSH_AFTER_SET=1`.
- **Sources:** [PR #661](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/661), [vka_draw.c](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/dm/gfx/vk_android/vka_draw.c).

### 3.2 Clothes change colour with distance (Qualcomm)

**Open, untraced · Qualcomm drivers · Fold 7: high**

- **What you see:** characters' tunics white from far away, red closer, and green only up close or while talking (Adreno 740, Qualcomm v863.1, #301); clothes red that turn green as Link approaches (stock Snapdragon 8 Elite Gen 5 driver, #378); some Kokiri NPCs' clothes turning from green to red (Odin 3, 512.800.72); flickering NPC clothes and plants (Adreno 830 system driver, #324). The #301 report also has a shop counter flashing white and a yellow floor stain near the Rupee mini-game building.
- **Why:** not traced. Every report is on a Qualcomm driver and every Turnip comparison was correct. Keep cave walls does not help (#301). The tunic flip that #661's tester saw went away with the push workaround, which points at 3.1 but does not prove it. The maintainer keeps it apart from 3.3.
- **What to do:** confirm with a Turnip A/B at the same spot; post screenshots and a log to #546.
- **Sources:** [#378](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/issues/378), [#301](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/issues/301), [#324](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/issues/324), [#267 comments](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/issues/267), [#546](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/issues/546).

### 3.3 NPCs and awnings untextured or flat-coloured (a 3D texture read as a 2D array, #267)

**Open · all drivers · Fold 7: high (will fire where those materials draw)**

- **What you see:** first reported as Castle Town NPCs and market awnings drawn as flat, glowing white-green shapes (Adreno 830, Qualcomm 891.14). Banana's game note says the line leaves NPCs and awnings untextured but is not the Castle Town glow (§3.6), and in one Turnip run it fired with no visible change. On Turnip the log line fired at the same moment as a red wash with a white bar in the castle courtyard crawl tunnel, and a red spot on entering Kakariko. Which picture faults it causes is not confirmed.
- **Why:** one material shader samples a slot as a 2D-array texture, and for some materials the game binds a 3D texture there. Vulkan cannot bind a 3D image that way, so Banana logs a red line and binds a zero placeholder; the shader reads zeros.
- **State:** open since 14 Nov. Two legal fixes are written up (a 3D sampler added by the translator, or copying the slices into a real 2D array) and wait for a save that reproduces it; the maintainers' Kokiri save never triggers it (0 of 762 runs). The reporter's own patch only silenced the log line.
- **What to do:** no setting avoids it. If NPCs or awnings look untextured, let warm-up finish first; if it persists, search the log for `has no view of shape 0x9` and post it with a save and screenshots to #267.
- **Sources:** [#267](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/issues/267), [game note: Open](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/dm/games/0400486024DEC000/README.md), [PR #701](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/701).

### 3.4 The whole frame white and gold (lightmap layer carried as float bits)

**Open in Banana (fixed elsewhere) · Qualcomm's driver · Fold 7: high (unconfirmed in Banana)**

- **What you see (in another runner):** in nx2android's replay on an Odin 3 (Qualcomm `0x80320048`), from 8 Nov the whole in-world frame was white and gold and far too bright, with Link and the trees lit wrong; light-probe values climbed from frame to frame.
- **Why:** the game picks one of three lightmap layers with a small integer. The shader translator that Banana shares (Ryujinx-based) types a copied temporary by its first use, and every texture-sample input counts as a float. So the layer travels as a tiny denormal float bit pattern and is converted back just before the sample. In large fragment pipelines Qualcomm's compiler turned it into 0, so every surface sampled layer 0, and the wrong light fed the probe captures, worsening each frame. A compute shader with the same steps did not show it.
- **State:** fixed in nx2android (9 Nov) and DroidPlay (PR #147, 11 Nov) by typing the layer as an integer. **Not in Banana:** its translator on `android` and in v0.3.54 still types by first use, and code search finds no equivalent; upstream nxnative lacks it too. Banana's game note has kept an "over-bright picture" item open since 8 Nov; it names the flush-to-zero compile fix (§3.11) as its lead, pending a phone check, and does not mention this cause. No Banana phone run has tested it.
- **What to do:** no setting fixes it. If the whole picture is over-bright or white-gold on the System driver, report it with a log and screenshots. The fix is a translator change (see [05](05-upstream-work.md) item 3).
- **Sources:** [DroidPlay issue #195](https://github.com/enjoyerofslop/droidplay-core/issues/195), [DroidPlay shaders.md](https://github.com/enjoyerofslop/droidplay-core/blob/main/docs/reference/shaders.md#texture-array-layers-keep-integer-locals), [nx2android 5164b63](https://github.com/DeathKhan/nx2android/commit/5164b63d07bc3613c2fba4beb4d4817ddd11a476), [Banana StructuredProgram.cs](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/dm/third_party/ryujinx/src/Ryujinx.Graphics.Shader/StructuredIr/StructuredProgram.cs).

### 3.5 White cloud at the Kokiri Forest exit (mist NaN, PR #662)

**Open, fix unmerged · both drivers · Fold 7: high**

- **What you see:** walking under the root arch from the Kokiri Forest cave mouth toward Hyrule Field, at some camera angles a soft, saturated white cloud covers the ground, up to half the screen, hiding Link's legs and flashing on and off. Seen on an Adreno 830 with Qualcomm's driver and with Turnip.
- **Why:** the ground-mist shader divides by a density sum that the game fades to exactly 0 there, so it writes NaN with alpha 0. Adreno keeps NaN × 0 as NaN when blending, and the bloom passes spread it. nxnative found that on the console NVN's driver sets a blend option under which a zero weight adds nothing; Banana's PR #662 still lists the difference from the console as unexplained.
- **State:** PR #662 writes such outputs as 0 for two mist shaders. Open; rebased on 1 Dec and mergeable; no release has it.
- **What to do:** play through it; it is brief and in one place. For a test only, `DM_VK_SKIP_FS=5ad65c0eefd09c7f` (live via adb) removes the mist everywhere; clear it afterwards.
- **Sources:** [PR #662](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/662), [nxnative issue #1839](https://github.com/seedds/nxnative/issues/1839).

### 3.6 Glowing objects with "Hidden layers off" (the Speedhack)

**Fixed in part; avoid the option · all drivers · Fold 7: only if switched on**

With Game settings › Game › Game options › **Hidden layers off** on, Banana drops every draw of the listed pixel shaders everywhere. One listed shader turned out to be a lit material that nothing covers in Castle Town, so stalls, barrels, stone walls, banners and signs glowed white-green or showed the sky's colour, every run. That key was removed on 16 Nov (in every release since v0.3.40). The remaining key was judged only in a few places. The option is off by default; keep it off. Preview's Recommended card turns it on for Turnip, so choose Custom there. Source: [rendering.md: hidden layers that are not hidden everywhere](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/docs/reference/rendering.md#hidden-layers-that-are-not-hidden-everywhere-skip_layers).

### 3.7 Turnip only: white screen and green glow (V39), gold surfaces (#285)

**Open · Turnip only · Fold 7: only if you use Turnip**

- **Turnip V39:** at the Castle Town gate after loading, the whole picture is white for about 40 s, then Link and some stalls glow green for a while, as background pipelines are made. The white phase matches the skipped-draw veil of §2.2; the green is unexplained. Not re-run on V39 since the kept-texture rule. The System driver does not show it.
- **#285, the only literal "gold" report:** on a Galaxy S24 Ultra (Adreno 750), Banners Turnip v27 r4 builds made "shaders turn gold", and an r3 build turned the floor gold or yellow once. The reporter only used Turnip because Qualcomm's driver crashed on that phone. The issue was closed into the crash tracker #409 without anyone examining the gold. Its log shows Background pipelines starved to one compile at a time by low memory (386 draws skipped waiting, longest wait 4.3 s), RAM saver's file-backed pools, and Keep cave walls on (no visual effect on Turnip).
- **What to do:** on the Fold 7, use the System driver. If you try Turnip and see gold, switch back and report it with a log.
- **Sources:** [game note: Open](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/dm/games/0400486024DEC000/README.md), [#285](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/issues/285), [#409](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/issues/409).

### 3.8 Castle Town red column and orange glow

**Open, untraced · some Qualcomm drivers · Fold 7: low**

A see-through dark-red band with a hard stepped edge from the Castle Town fountain toward the camera, an orange-yellow bar glowing on a wall left of the fountain, and in the Temple of Time see-through red slabs with glowing orange edges that move with the camera. One tester reproduces the fountain column every time on downloaded Qualcomm 819.2 and 837.6 drivers (Adreno 740), and saw the Temple of Time slabs once, on 837.6, just before a GPU hang; Turnip does not show it, and the maintainers' own A/B runs at the plaza did not reproduce it. No report names an Adreno 830 or a 512.800 driver; the first sighting, on a system driver with the Speedhack on, does not name the GPU. The planned draw bisection has no result yet. Sources: [#409 comment](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/issues/409), [game note: Open](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/dm/games/0400486024DEC000/README.md).

### 3.9 Black pond and wrong reflections (cube faces in the wrong layers)

**Unknown in Banana · Qualcomm's driver · Fold 7: medium**

In nx2android's replay on an Odin 3 (`0x80320048`), the game's reflection cubes, built one mip level per pass with the six faces as six layers of one image, had outputs land in the wrong faces: Kokiri Forest's water turned black as the camera rose and reflections were wrong. DroidPlay has a workaround (`DM_VK_LAYER_SCRATCH`, off by default because its own replay on `0x8032004a` was correct). Banana has no equivalent and no report. Look at the Kokiri pond at several camera pitches on the Fold 7; report if it goes black. Source: [DroidPlay rendering.md](https://github.com/enjoyerofslop/droidplay-core/blob/main/docs/reference/rendering.md#colour-targets-that-are-layers-of-one-image-are-drawn-into-the-wrong-layers-on-qualcomms-driver-android).

### 3.10 Candidates found by other runners of the same game

Checked against Banana's code; none has been reported on Banana yet. Details in [05 §5](05-upstream-work.md#5-what-other-runners-of-this-game-found-and-bananas-status).

- **Per-object constants read late:** the game rewrites per-object matrices and tints soon after submitting a frame. Banana binds uniform buffers in place in the shared guest memory (Adreno 830 memory is unified), which is the setup in which the other runners needed a copy at submit. The result elsewhere: objects drawn for a frame with another object's matrix or tint.
- **Texture filled after the submit that samples it:** elsewhere this gave roofs, banners or ground another material's colours, or magenta or white lightmaps, for a frame, 8–35 s after arriving in an area **[M, Hookshot and HeyListen]**. Banana's documented gate limit leaves a one-frame window.
- **Exposure meter read early:** a zero reading makes the game apply its full correction, so the whole frame flashes over-bright. Banana has no zero-read guard.
- **Uninitialised shader local memory:** the game's clustered-light loop reads local memory before writing it; elsewhere objects were lit neon or in tile patterns. Banana declares it without an initializer.
- **Sun visibility following occlusion counts:** the game derives the sun's visibility from those counts, so Qualcomm's zero counts (§1.1) may also make sunlight drop for a frame.
- **NaN spread by bloom:** one NaN pixel in the scene's colour target is spread by bloom into a whole-frame white flash or a white cloud. Hookshot, HeyListen and NX2navi keep every float colour output finite. Banana fixes NaN sources one at a time (only the mist of §3.5 has a fix, in unmerged PR #662), so another source would look the same. Testers can find the pass with `DM_VK_NANSCAN=1`.

### 3.11 Fixed colour faults (history)

These explain older reports and videos. Most were seen on Qualcomm phones, in Banana or in a sibling runner (the float atomic adds in Swap2-Native; the focus highlight only ever tinted launcher pages). All are fixed in current builds except the white sparkles, whose fix is unconfirmed (§1.4).

| Fault | Looked like | Fixed |
|---|---|---|
| Shader compiles under the game's flush-to-zero float mode | Scene far too bright: yellow-white Kokiri Forest, orange silhouettes, burnt ground, white veil | v0.2.6 (9 Nov) and every release since; Banana's own phone confirmation still listed as pending |
| FSR 1's sharpening wrote NaN into the game's exposure on Qualcomm | Whole runs over-bright | v0.2.9 (10 Nov), when SGSR 1 also became the default; not phone-confirmed, and the app's FSR 1 label still warns |
| Upscaler pre-pass views made without storage use | Yellow sky, purple and orange areas | 7 Nov, before Ocarina's first release |
| Fog light classifier read 0 past the pool table's 64th entry | White veil, bleached Deku Tree cutscene | 8 Nov |
| Float atomic adds dropped by the translator | Too bright, yellow skin and rocks, pale veil | Banana's translator has the compare-and-swap loop |
| Android's focus highlight with a controller | A tint over launcher pages (not the game picture) | Turned off in the launcher |
| White sparkles and flashing tunnel entrances (#237 on an Adreno 830; #211 on an Adreno 740 with Turnip) | White dashes and specks on edges, vines, grass; entrances flashing | Likely fixed in v0.3.24 (mesh positions made identical), never confirmed on a phone (see 1.4) |

## 4. Textures late, black or stale, and long sessions

### 4.1 Lit surfaces black for a frame or two after a load

**By design (a cost of Banana's texture-pool design, not the game's) · all drivers · Fold 7: medium**

The game's lit materials read their lightmaps through handles stored in material data, so no draw names those textures. Banana learns about them only when shaders report the texture IDs they read, in a bitmap read back after each submission, and then makes the image. Such a texture reads as zero, so the surface is black or flat, for the frame that reported it, or for as many submissions as the CPU was ahead (up to 8) on a loading spike or after the image was evicted. This replaced a v0.2.8 fix that made all 6,000 images up front and caused low-memory kills; the lasting design shipped in v0.2.9. On one Qualcomm driver (`0x8034a02c`, Adreno 840) the bitmap was never written while it shared a descriptor set with the texture array, so walls stayed black; it has its own set since v0.2.9, and Galaxy S25 logs on `0x80320040` report texture IDs read. The owner's Fold 7 log on `0x80320027` has only the first line (one readback, 0 IDs), which cannot tell; F7 build 3 prints the line every 300 readbacks. **What to do:** nothing by default. Check that the last `texture pool reads:` line of a run lasting a few minutes shows more than 0 IDs read; the first line, after a single readback, can show 0 even when reporting works. For a test, `DM_VK_POOL_EAGER=1` (experimental, unmeasured on any device) makes the host wait for the readback. Sources: [rendering.md: textures read only through the pool](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/docs/reference/rendering.md#textures-read-only-through-the-pool-stay-black-while-the-cpu-is-ahead-android-experimental-switch), [v0.2.9](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/releases/tag/v0.2.9).

### 4.2 Textures late, blurry or reloading (texture cache and RAM saver)

**Fixed (cache); by design (RAM saver) · all drivers · Fold 7: medium on 12 GB**

- **Texture cache:** Banana keeps textures as images in a cache whose limit is measured from free memory; over it, the least recently used images are evicted and uploaded again on next use. An old fixed 512 MiB limit made Ocarina evict about 250 MiB of textures in use every frame (1.0–1.5 fps in Kokiri Forest on an Adreno 840 **[M, memory.md]**). The limit has been measured from free memory since before v0.3.13 (its player logs already show it). Since v0.3.26 (PR #326) the reserve on phones of 12 GB or less grows only while Android is short of memory, and images used in the last 8 frames are never evicted. On the 12 GB model keep Settings › Advanced › Memory pressure guard On and Texture cache limit "Measured from free memory" (the defaults); turning the guard off brought back a permanent reserve that dropped a Galaxy S24+ (Exynos 2400 on the RADV driver, not an Adreno) to 0.8 fps **[M, memory.md]**. A sibling runner found the memory-pressure file unreadable to apps on one Snapdragon phone, in which case the cache follows free memory alone **[U for the Fold 7]**.
- **Images the GPU drew** (shadows, captures, menu backgrounds) have no copy in game memory; if evicted and used again, they come back empty until the game redraws them. Since v0.3.24 they are evicted only under heavy memory pressure, with a red log line.
- **RAM saver** moves large texture pools into a file and caps the cache at a quarter of RAM; Soft textures (on with RAM saver) drop the finest level of large textures, so close-ups look softer. **Strong** drops two levels, caps the cache at a sixth and compiles one pipeline at a time, so pop-in lasts longer. Hokkaido, which embeds Banana's engine, lists holes in Ocarina's terrain with RAM saver on, and, as a separate issue on 12 GB phones, some distant textures showing pink; Banana has no report of either. Keep it off; on a 12 GB Fold 7 that keeps getting killed, try plain RAM saver before Strong.
- **Preview** builds carry a 1280 MiB texture-cache ceiling and smaller pool parts for Ocarina on phones with 12 GB or less (PR #524, unmerged), which covers the 12 GB Fold 7.

Sources: [memory.md](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/docs/reference/memory.md), [PR #326](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/326), [PR #524](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/524), [PR #700](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/700), [Hokkaido 0.7.1 notes](https://github.com/pavelgajdo/Hokkaido/releases/tag/android-0.7.1).

### 4.3 Long sessions: memory maps and low-memory kills

**Open on Qualcomm's driver · Fold 7: high**

- **Memory maps:** after long play, or at area changes and cutscenes (for example leaving the Deku Tree after Gohma), the process can run out of memory maps (the kernel's limit is 65,530). Pipeline builds then fail, some objects stop being drawn, the frame rate collapses and the game may abort. The Turnip cases were fixed; the Qualcomm-driver case is open in #338 (a Galaxy S25 on the System driver). A Galaxy S25 log on v0.3.20 used 58,437 of 65,530 maps 32 s in **[M]**. A driver memory-arena change ([PR #776](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/776), merged 1 Dec, on by default on Qualcomm's driver) is on `android` only. On an Odin 3 it slowed the growth (45,498 maps after 185,000 frames, where a session without it crashed at about 220,000) **[M, PR #776]**; other phones were not checked. If pop-in or missing objects grow over a long session, restart the game.
- **Low-memory kills on 12 GB phones:** images the GPU drew stay in memory (0.7–1.2 GB): they can go only past the heavy-pressure mark of §4.2, and Android killed the game before that (at 12–20 % pressure on an Odin 2). Saria's farewell adds a 650–770 MB burst; a 12 GB Odin 2 was killed at 852 and 919 s, and at Lon Lon Ranch kills came 1.5–2 minutes after arriving in 6 of 7 runs **[M, #438 and PR #700: Adreno 740 on Turnip with RAM saver on; not run on Qualcomm's driver]**. A kill also loses slow pipelines built just before it, so the same objects pop in again at the next start (§2.5). Close other apps before long sessions; Resolution Performance; RAM saver only after kills. The 16 GB model has more headroom.

Sources: [#338](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/issues/338), [#438](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/issues/438), [#698](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/issues/698), [#248](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/issues/248), [PR #700](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/700).

### 4.4 Keep the shader library current

Some fixes live in the translated shader library, not the app: the grass wind flicker (blades shifting ten times a second, fixed in v0.3.25's translator), 46 depth-writing pixel shaders that exported the wrong register, and the fog's white veil. A library built by an older release keeps the old behaviour. If the game's tile says "Ready · update" or its page says "Shader update available", tap Update shaders. Source: [v0.3.25](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/releases/tag/v0.3.25), [shaders.md](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/docs/reference/shaders.md).

### 4.5 Smaller texture, terrain and HUD reports

- **A damaged game copy.** A `.nup` that was cut short or copied sparsely reads a run of files as zeros, though it still mounts. The game then lacks those textures or models: missing or white textures (#503 in Castle Town), missing music, crashes. Since v0.3.40 the host logs each such file, and the launcher's Copy into the app refuses short copies (a `.nup` copied with a file manager and read in place is not checked). Three lines saying `is a known damaged file: served as …` are normal for a `.nup` (the profile always serves three named textures as stand-ins, even over intact files on a `.nup`, so the Fairy Fountain floor and the Water Temple gate rock look slightly flatter and one tile of Ganon's stage may be lit differently; a folder dump uses a stand-in only when its own file fails the check). Any `is not a zstd stream … damaged` or `all zeros there` line means the copy is bad: copy the game again. Tracking issue #342.
- **Grass turning brown after minutes** (#563, Adreno 740, custom driver, open and untriaged). A contributor saw Lon Lon Ranch's ground flat and brown on stock v0.3.50 too. Nothing explains it yet. One untested candidate is GPU-drawn terrain tiles that the game moves in memory: on the Mac this gave striped "plaid" ground after several dungeon entries and exits. Banana's counterpart switch (`DM_VK_TILED_WB`, terrain write-back) is off by default, exists only in Preview and `android` builds, and has never been run on Ocarina. If it happens on the Fold 7, post a log and a short video to #563.
- **Terrain holes from CPU-written maps.** Ocarina's terrain keeps height, blend and hole maps that the CPU writes into textures. Sibling runners lost tiles when those writes were not uploaded (flat pale patches, floating grass). Banana's profile uploads them on first use and again when their pages change, and no Banana report exists (DroidPlay's flat, pale patches were on Android, a Galaxy Z Fold 8 on Qualcomm's driver). Keep `DM_VK_STORAGE_FIRST_USE` and `DM_VK_TEX_TRACK` at their defaults. PR #549's newer tracking rule (v0.3.51) lacks three checks a reviewer asked for (a live GPU-drawn image over the same memory, a missing pool, a linear layout); nothing has been reported from it.
- **Stale low-resolution depth on Adreno.** Banana carries two experimental switches from nx2android for Adreno faults seen in other games. One is whole triangles culled by another depth buffer's stale low-resolution depth; the other is slivers drawn from vertices not yet written. Neither has been seen in Banana. They are a lead if geometry vanishes on the Adreno 830 in a way that Keep cave walls does not fix ([symptoms.md](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/docs/agents/symptoms.md)).
- **No HUD in one early run** (7 Nov, Adreno 840): a stale entry. Later phone checks drew the HUD, and no later report exists. At non-16:9 aspect ratios the HUD sits in the middle 16:9 band.
- **Other runners' texture faults, and Banana's status:** a black frame when streamed textures are first read (Mac; Banana has the same one-frame cost by design, §4.1), uniform reads cut short (Mac; Banana's Android path never had that bound), and staging memory reused before a copy (Banana's protection is a per-game profile key, `tex_copy_staging`, which Ocarina's profile does not set; no Ocarina case is known).

Sources: [hle_fs.c](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/dm/host/hle_fs.c), [packing.md](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/docs/reference/packing.md), [#342](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/issues/342), [#503](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/issues/503), [#563](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/issues/563), [PR #549](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/549), [nvn-objects.md](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/docs/reference/nvn-objects.md), [nxnative Ocarina note](https://github.com/seedds/nxnative/blob/main/dm/games/0400486024DEC000/README.md), [DroidPlay Ocarina note](https://github.com/enjoyerofslop/droidplay-core/blob/main/dm/games/0400486024DEC000/README.md).

## 5. The game's own behaviour

These happen on the console too, or are the game's own settings, and are not Banana faults. Compare with Switch 2 footage of the same spot before reporting.

| What you see | What it is |
|---|---|
| Gold or glowing things: Gold Skulltulas; tall, narrow trees with a soft glow where a Gold Skulltula hides; faint golden webs on trees and walls; a glow and chime near a Skulltula | Remake content: the webs mark where a night-only Gold Skulltula will appear, and the Echo Gem (which replaces the Stone of Agony) glows and chimes near one |
| A tint on surfaces near Link or Navi | Navi is a dynamic coloured light in the remake (blue or green, red when targeting enemies) |
| Warm light on objects in Kokiri Forest | Sunbeams through the canopy, with the remake's atmospheric scattering and fog |
| Glowing letters on surfaces; purple glowing objects; chests glowing when opened; green notes in the Lost Woods; red glow on Gohma larvae | Fairy Thoughts, Big Poe objects and other markers added or kept by the remake |
| The whole picture brightens or darkens as you move between areas | The game's exposure is an authored value per environment, blended between two settings |
| Models switch to coarser versions at a distance; grass appears at a fixed radius | Banana runs the game in handheld mode, which uses the game's shorter handheld detail distances (0.8 against 1.0 docked) and handheld foliage settings; grass fades in at the game's patch radius (30 m in Zora's Domain) |
| Fine edges and foliage shimmer | The console shimmers too. Banana also replaces the game's own upscaler network with SGSR 1 by default, which is cheaper but not temporal, so edges can shimmer more than in console footage; Upscaler Native runs the game's own network at about 6 ms more GPU time on an Adreno 840 **[M]** (for Ocarina that row shows only with Settings › Help › Tester settings on) |
| The screen darkens and blurs when switching items | The game's own item-wheel background |
| Link disappears when the camera is pushed into him | The game hides him on purpose |
| Far characters stop moving or vanish | The game's own actor level of detail stops updating and drawing far actors |

Sources: [Digital Foundry's review](https://www.digitalfoundry.net/reviews/the-legend-of-zelda-ocarina-of-time-remake-one-of-nintendos-best-looking-games-ever), [Polygon's review](https://www.polygon.com/the-legend-of-zelda-ocarina-of-time-switch-2-review), [ZeldaXtreme: Gold Skulltulas](https://www.zeldaxtreme.com/ocarina-of-time-remake/gold-skulltulas/), [IGN: Fairy Thoughts](https://www.ign.com/wikis/ocarina-of-time-remake/All_Fairy_Thoughts_Locations), [IGN: Big Poes](https://www.ign.com/wikis/ocarina-of-time-remake/All_Big_Poe_Locations), [game note: Aspect ratio, Draw distance, Foliage distance](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/dm/games/0400486024DEC000/README.md), [Longshot PR #2929](https://git.magicbean.dev/MagicBeanDev/Longshot/pulls/2929) (grass radius), [Zelda Wiki: Navi](https://zelda.fandom.com/wiki/Navi), [Game Rant](https://gamerant.com/zelda-ocarina-of-time-remake-hyrule-field-heart-piece-gold-skulltula-oot/) (Big Poe glow), [IGN: Great Deku Tree](https://www.ign.com/wikis/ocarina-of-time-remake/Great_Deku_Tree_Dungeon_Walkthrough) (Gohma larvae), [Respec walkthrough](https://www.respec.net/guide/276-the-legend-zelda-ocarina-time-remake-walkthrough-100-completion-guide-with-all-switch-2-changes) (Lost Woods notes), [KeenGamer: Echo Gem](https://www.keengamer.com/articles/guides/zelda-ocarina-of-time-remake-how-to-get-the-echo-gem/), [Hookshot development guide](https://github.com/ItsNotRexed/Hookshot/blob/main/docs/development.md).

## 6. Fixed problems (history)

Older reports and videos may show some of these. Several were found in other games or by reading code and have no Ocarina report: the mip-chain feedback and kgsl placed-memory faults (Donkey Kong Bananza), the upsample fix (Breath of the Wild) and the finalized-pool image reuse (code reading). All are fixed in current builds unless marked.

| Problem | Looked like | Fixed in |
|---|---|---|
| Mesh draws skipped on drivers without mesh shading | Grass, bushes, canopies, ferns, the door of Link's house, Deku Tree walls and much of Castle Town invisible but solid | v0.3.12 (compute path), v0.3.13 (default on Qualcomm) |
| Colour pass took the depth pass's mesh data | See-through objects, black-line flicker | v0.3.13 |
| Finalizing a copy of a texture object dropped the image | Endless re-uploads; terrain normals and ground colour zeroed or stale | v0.2.8 |
| A finalized pool's image reused with old content | Terrain tiles showing the previous scene after re-entering | v0.2.8 |
| Pool-only lightmaps never made | Black walls in Link's house and dark rooms | v0.2.9 |
| Texture cache with a fixed 512 MiB limit | Continuous re-uploads, 1.0–1.5 fps in Kokiri Forest (Adreno 840) | Measured limit; reserve reworked in v0.3.26 |
| agl conditional depth clears replayed always | White 3D scene, sky through geometry | Before Ocarina's first release |
| Pool-table search cut short in the shader library | White fog veil, bleached Deku Tree | Library of 8 Nov (shipped by v0.2.5) |
| Mip-chain passes sampling the level they render | Black speckles, white blotches spread by bloom | All current releases |
| Upsample pass reading the level above | Blocky bloom and glow | On `android` only (30 Nov); unreleased |
| Small luminance targets not copied back | Whole scene over- or under-exposed | All current releases |
| kgsl placed memory split by write protection | Black cores with white bloom, magenta, colours changing per run | All current releases |
| Dead-code removal in the grass wind solver | Grass and moss shifting at 10 Hz | v0.3.25 translator (needs a shader update) |
| Wrong depth register in 46 depth-writing pixel shaders | Possibly dark walls, missing haze (never confirmed) | Shader library from about 10 Nov |
| Qualcomm dropping dynamic depth state at binds | Hangs and speckles in other games; nothing tied to Ocarina | `android` only (PRs #653, #772); unreleased |
| Memory maps exhausted on Turnip | Frame-rate collapse, objects missing, abort | Turnip cases fixed; the Qualcomm case is open (§4.3) |
| Classic render passes draining pipelines one at a time | Minutes of missing objects, washed-out picture | v0.3.11 (keep the option off anyway) |
| Eager texture slots (v0.2.8) | About 6,000 images (3–4.5 GiB), slowdown and low-memory kills; suspected of causing flicker, never shown (v0.2.8's dark frames came from the event waits, #98) | Replaced in v0.2.9 |

Sources: [rendering.md](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/docs/reference/rendering.md), [nvn-objects.md](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/docs/reference/nvn-objects.md), [memory.md](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/docs/reference/memory.md), [shaders.md](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/docs/reference/shaders.md), [game note](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/dm/games/0400486024DEC000/README.md), release notes for [v0.2.8](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/releases/tag/v0.2.8), [v0.2.9](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/releases/tag/v0.2.9), [v0.3.11](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/releases/tag/v0.3.11), [v0.3.12](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/releases/tag/v0.3.12), [v0.3.13](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/releases/tag/v0.3.13), [v0.3.25](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/releases/tag/v0.3.25), [v0.3.26](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/releases/tag/v0.3.26).

## Sources

Each section above names its own sources; the full grouped list is in [sources.md](sources.md). The ones used most:

- Banana Native's [Ocarina game note](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/dm/games/0400486024DEC000/README.md) and [game.tsv](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/dm/games/0400486024DEC000/game.tsv)
- Banana Native's references: [rendering.md](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/docs/reference/rendering.md), [nvn-objects.md](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/docs/reference/nvn-objects.md), [shaders.md](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/docs/reference/shaders.md), [memory.md](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/docs/reference/memory.md), [env_switches.tsv](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/docs/env_switches.tsv), [android/README.md](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/android/README.md), [android/SHADERS.md](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/android/SHADERS.md)
- Banana Native's [releases](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/releases), pull requests [#629](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/629), [#660](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/660), [#661](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/661), [#662](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/662) and issues [#546](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/issues/546), [#267](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/issues/267), [#285](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/issues/285)
- Other runners of the same game: [DroidPlay](https://github.com/enjoyerofslop/droidplay-core), [Swap2-Native](https://github.com/mamcjr/Swap2-Native), [nxnative](https://github.com/seedds/nxnative), [HeyListen](https://github.com/Sacrappy/HeyListen), [Hookshot](https://github.com/ItsNotRexed/Hookshot), [NX2navi](https://github.com/tangerineturtle1/NX2navi)
