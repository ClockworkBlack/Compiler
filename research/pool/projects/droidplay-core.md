# droidplay-core

<!-- Written by kit/pool (python -m sourcepool). Edits here are overwritten; change research/pool/registry/ instead. -->

[doc] GitHub · https://github.com/enjoyerofslop/droidplay-core · checked weekly · followed because in kit/watch/projects.json

## Releases

- [**v0.8.14**](https://github.com/enjoyerofslop/droidplay-core/releases/tag/v0.8.14) “DroidPlay Core 0.8.14” · 25 Nov 2026 · 9 files
  - DroidPlay Core 0.8.14 makes Ocarina of Time run on more phones: it now reaches Kokiri Forest on a Pixel 9 Pro XL, draws its plants lit there, and needs less CPU. It also adds a Render scale setting for it, and Update games, which rebuilds every installed game from the current core after DroidPlay …
- [**v0.8.13**](https://github.com/enjoyerofslop/droidplay-core/releases/tag/v0.8.13) “DroidPlay Core 0.8.13” · 17 Nov 2026 · 9 files
  - DroidPlay Core 0.8.13 runs The Legend of Zelda: Tears of the Kingdom at 30 fps at a tester's save on a Galaxy S25 Edge, where 0.8.12 managed 14, and makes DroidPlay for Linux an official platform beside Windows. It also fixes: · sound that crackled on phones that refill audio in 20 ms chunks; · a …
- [**v0.8.12**](https://github.com/enjoyerofslop/droidplay-core/releases/tag/v0.8.12) “DroidPlay Core 0.8.12” · 16 Nov 2026 · 9 files
  - DroidPlay Core 0.8.12 is the first release with DroidPlay for Linux, an AppImage of the desktop app for x86\_64 Linux. It also stops The World Ends with You: Final Remix's movies from freezing, runs The Legend of Zelda: Tears of the Kingdom about five times faster at a tester's save, and gets Unreal …
- [**v0.8.11**](https://github.com/enjoyerofslop/droidplay-core/releases/tag/v0.8.11) “DroidPlay Core 0.8.11” · 14 Nov 2026 · 7 files
  - DroidPlay Core 0.8.11 adds Assassin's Creed: The Ezio Collection and Crash Bandicoot N. Sane Trilogy, both In-game on Android. It also fixes games whose picture went black or white because a buffer texture read as zero on Android, and DRAGON QUEST III HD-2D Remake's crackling, slowed-down sound on …
- [**v0.8.10**](https://github.com/enjoyerofslop/droidplay-core/releases/tag/v0.8.10) “DroidPlay Core 0.8.10” · 14 Nov 2026 · 7 files
  - DroidPlay Core 0.8.10 fixes Tears of the Kingdom hanging when it loads some saves, Skyrim's first-person hands and weapons drawn flat on Qualcomm's Adreno 740 driver, Divinity: Original Sin 2 crashing at start on an Adreno 730, and Pokémon Legends: Z-A drawn nearly black on Arm's Mali GPUs. …
- [**v0.8.9**](https://github.com/enjoyerofslop/droidplay-core/releases/tag/v0.8.9) “DroidPlay Core 0.8.9” · 13 Nov 2026 · 7 files
  - DroidPlay Core 0.8.9 is a small fix to DroidPlay for Windows (and the desktop app on other systems): when it can't read a game folder, it now says why and what to change, instead of "The build stopped" and a greyed-out Can't read it. Nothing on the phone changes. Everything since 0.8.8 is below. …
- [**v0.8.8**](https://github.com/enjoyerofslop/droidplay-core/releases/tag/v0.8.8) “DroidPlay Core 0.8.8” · 13 Nov 2026 · 7 files
  - DroidPlay Core 0.8.8 fixes building APKs on Windows, which failed for every game in 0.8.7, and stops a game from freezing when the phone's GPU driver refuses its work. Pokémon Legends: Arceus now runs at 60 fps on Android with the game's clock at real time, and Pokémon Legends: Z-A is now Playable …
- [**v0.8.7**](https://github.com/enjoyerofslop/droidplay-core/releases/tag/v0.8.7) “DroidPlay Core 0.8.7” · 13 Nov 2026 · 7 files
  - DroidPlay Core 0.8.7 fixes The Elder Scrolls V: Skyrim's flickering lights in Helgen Keep and the cause of its crashes at doors and loads, gets Paper Mario: The Thousand-Year Door past the prologue's sea scene, and keeps Mario vs. Donkey Kong at 60 fps and full speed. Games can now be removed from …
- [**v0.8.6**](https://github.com/enjoyerofslop/droidplay-core/releases/tag/v0.8.6) “DroidPlay Core 0.8.6” · 13 Nov 2026 · 7 files
  - DroidPlay Core 0.8.6 brings The Elder Scrolls V: Skyrim to In-game, lets a game's data go on the phone's SD card, and makes two long Windows build steps easier to follow: a phone decode that would fill your computer's drive now says so before it starts, and shader translation no longer sits at 100 …
- [**v0.8.5**](https://github.com/enjoyerofslop/droidplay-core/releases/tag/v0.8.5) “DroidPlay Core 0.8.5” · 13 Nov 2026 · 7 files
  - DroidPlay Core 0.8.5 makes The Legend of Zelda: Ocarina of Time (Switch 2) cheaper to draw. The foliage costs a quarter to a third less, and two new game settings trade picture or heat for speed. Metroid Dread and Metroid Prime Remastered are In-game, Donkey Kong Country Returns HD's opening movie …

## Pull requests and issues the research follows

- [#147](https://github.com/enjoyerofslop/droidplay-core/pull/147) pull request: **merged** 11 Nov 2026 · “Sampled array layers keep integer locals in the translator, so a layer is no longer a float's bits (nx2android's 5164b63; a chain change)” · cited in research/objects/05-upstream-work.md, research/objects/sources.md
- [#158](https://github.com/enjoyerofslop/droidplay-core/pull/158) pull request: **merged** 11 Nov 2026 · “Switch 2 SDK calls whose service the host does not serve are answered: refresh rates, the 120 Hz capability, GL / GR buttons, native memory …” · cited in research/06-switch-2-games-natively-alongside-windows-stack.md
- [#195](https://github.com/enjoyerofslop/droidplay-core/issues/195) issue: **open** 11 Nov 2026 · “Ocarina of Time (Switch 2) on Android: what makes it draw and run at 30 fps in nx2android, and what DroidPlay Core has of it” · cited in research/fps/08-claims-ledger.md, research/fps/notes/ocarina-banana-state.md, research/fps/notes/ocarina-measurements.md, research/objects/01-symptoms-causes-fixes.md, research/objects/02-gold-flash.md, research/objects/05-upstream-work.md, research/objects/sources.md
- [#296](https://github.com/enjoyerofslop/droidplay-core/pull/296) pull request: **merged** 11 Nov 2026 · “Android: Ocarina of Time's texture pools are backed by a file on phones under 14 GiB, so lmkd no longer ends Saria's scene on 12 GB phones” · cited in research/07-closing-open-challenges-banana-anka.md, research/fps/notes/prior-ocarina.md
- [#404](https://github.com/enjoyerofslop/droidplay-core/pull/404) pull request: **merged** 12 Nov 2026 · “Android: a Keep the GPU clock up game setting holds an Adreno at its highest clock through KGSL, off by default” · cited in research/12-fold7-heat-fix/evidence/W8-what-the-emulation-community-does-about-heat.md, research/12-fold7-heat-fix/sources.md
- [#421](https://github.com/enjoyerofslop/droidplay-core/pull/421) pull request: **merged** 18 Nov 2026 · “Ocarina of Time: a Render scale setting from the game's own resolution levels, off by default” · cited in research/fps/03-ocarina-of-time-in-banana-native.md, research/fps/05-frame-pacing-frame-generation-upscaling.md, research/fps/07-proving-a-30-fps-floor.md, research/fps/08-claims-ledger.md, research/fps/notes/ocarina-measurements.md, research/fps/notes/verification/ocarina-banana-state.verify.md

## Merged in the last 30 days that match our words

- [#474](https://github.com/enjoyerofslop/droidplay-core/pull/474) “Android: a pass whose colour targets are layers of one image draws into one-layer scratch images on Qualcomm's driver, so Ocarina of Time's …” · 24 Nov 2026 · matches adreno-830
- [#473](https://github.com/enjoyerofslop/droidplay-core/pull/473) “Android: occlusion reports no longer push timestamps out of the pending render-condition list, so Ocarina of Time's water is not cleared to …” · 24 Nov 2026 · matches ocarina-picture
- [#471](https://github.com/enjoyerofslop/droidplay-core/pull/471) “Android: a byte budget for the images (DM\_VK\_IMAGE\_BUDGET\_MB) evicts the least recently looked-up ones where memory pressure can't be read” · 24 Nov 2026 · matches memory
- [#546](https://github.com/enjoyerofslop/droidplay-core/pull/546) “Android: the GPU-written first timestamp is off by default (it slowed Link's Awakening on a Galaxy S25 Edge from 49 to 35 fps)” · 17 Nov 2026 · matches adreno-830
- [#481](https://github.com/enjoyerofslop/droidplay-core/pull/481) “Android: a texture flush that meets a submission in flight no longer deadlocks with the Vulkan replay (TotK save hang, #457)” · 14 Nov 2026 · matches adreno-830
- [#456](https://github.com/enjoyerofslop/droidplay-core/pull/456) “Game Status for 0.8.7: TTYD no longer waits on #337, Skyrim adds a Thor Pro run with #448 and #453, Crash Bandicoot boots” · 13 Nov 2026 · matches ocarina-picture
- [#411](https://github.com/enjoyerofslop/droidplay-core/pull/411) “Android: task / mesh kernels in compute form store their attributes and read their payload in place (Ocarina of Time's foliage kernels −38 …” · 12 Nov 2026 · matches adreno-830
- [#375](https://github.com/enjoyerofslop/droidplay-core/pull/375) “Android: compute dispatches are ordered by the game's barriers, not a full barrier before and after each (Ocarina of Time −2.5 % GPU on an …” · 12 Nov 2026 · matches adreno-830, ocarina-picture
- [#374](https://github.com/enjoyerofslop/droidplay-core/pull/374) “Android: Ocarina of Time leaves its occlusion queries out, which cost more than the culling saved on an Adreno 830 (DM\_VK\_OCCLUSION)” · 12 Nov 2026 · matches adreno-830, ocarina-picture
- [#370](https://github.com/enjoyerofslop/droidplay-core/pull/370) “A host write into guest memory no longer scans every pool range: Ocarina of Time's completion thread keeps up with the GPU” · 12 Nov 2026 · matches firmware
- [#363](https://github.com/enjoyerofslop/droidplay-core/pull/363) “Android: texture slots in stencil mode read the stencil, so Xenoblade Chronicles 2 and 3 are lit without a stipple or stripes” · 12 Nov 2026 · matches adreno-830
- [#348](https://github.com/enjoyerofslop/droidplay-core/pull/348) “Xenoblade Chronicles 2 is In-game, blocked on Android (Galaxy S25 Edge and Z Flip 7: no characters drawn)” · 12 Nov 2026 · matches adreno-830
- [#347](https://github.com/enjoyerofslop/droidplay-core/pull/347) “Xenoblade Chronicles 3 is In-game, blocked on Android (Galaxy S25 Edge and Z Flip 7: no characters in gameplay, world striped)” · 12 Nov 2026 · matches adreno-830
- [#346](https://github.com/enjoyerofslop/droidplay-core/pull/346) “Donkey Kong Country Returns HD is In-game on Android (Galaxy S25 Edge, 1-1 at 60 fps)” · 12 Nov 2026 · matches adreno-830
- [#344](https://github.com/enjoyerofslop/droidplay-core/pull/344) “Blasphemous 2 is In-game on Android (Galaxy S25 Edge, into the weapon room at 60 fps)” · 12 Nov 2026 · matches adreno-830
- [#343](https://github.com/enjoyerofslop/droidplay-core/pull/343) “Octopath Traveler II is Playable – major issues on Android (Galaxy S25 Edge and Z Flip 7, through Hikari's first battle)” · 12 Nov 2026 · matches adreno-830
- [#342](https://github.com/enjoyerofslop/droidplay-core/pull/342) “Android: task and mesh draws run in compute form on Qualcomm's driver, so Ocarina of Time's distant canopy isn't torn on the Adreno 840” · 12 Nov 2026 · matches ocarina-picture
- [#319](https://github.com/enjoyerofslop/droidplay-core/pull/319) “Android: a prof\_now frame's pass timestamps after the pass ends, and pieces of a cut pass marked and summed” · 12 Nov 2026 · matches adreno-830
- [#298](https://github.com/enjoyerofslop/droidplay-core/pull/298) “Android: a virtual memory pool's refused mapping no longer leaves a hole in its reservation, so Mario Kart World stops faulting when a …” · 12 Nov 2026 · matches adreno-830
- [#182](https://github.com/enjoyerofslop/droidplay-core/pull/182) “Android: conditional rendering's report addresses kept in a growing set, and occlusion conditions read once landed, as on the Mac” · 12 Nov 2026 · matches ocarina-picture
- [#172](https://github.com/enjoyerofslop/droidplay-core/pull/172) “Android: task / mesh draws in compute form on a GPU without VK\_EXT\_mesh\_shader” · 12 Nov 2026 · matches adreno-830
- [#288](https://github.com/enjoyerofslop/droidplay-core/pull/288) “Android: a read-only storage buffer's chunk copy is bound again while the dirty tracker shows its pages unwritten, instead of being …” · 11 Nov 2026 · matches adreno-830
- [#287](https://github.com/enjoyerofslop/droidplay-core/pull/287) “Ocarina of Time's row and note give its state for 0.8.0: lit with no kill on the Adreno 830 and 840, Xclipse and Mali, held at In-game, …” · 11 Nov 2026 · matches adreno-830
- [#285](https://github.com/enjoyerofslop/droidplay-core/pull/285) “bench\_android.py calls a run "killed for memory" only for the low-memory killer's lines about the game” · 11 Nov 2026 · matches memory
- [#284](https://github.com/enjoyerofslop/droidplay-core/pull/284) “bench\_android.py counts a death only when a second check confirms it, so a run no longer force-stops a live game on a device out of memory” · 11 Nov 2026 · matches memory

## Issues and pull requests that match our questions

Reports, not facts: what users or developers say, unchecked.

- [#514](https://github.com/enjoyerofslop/droidplay-core/pull/514) “Android: the game above, the touch controls below” · closed 20 Nov 2026 · matches firmware
- [#480](https://github.com/enjoyerofslop/droidplay-core/issues/480) “The World Ends With You: Final Remix reportedly crashes after the opening cutscene on Android” · open 19 Nov 2026 · matches qualcomm-driver
- [#457](https://github.com/enjoyerofslop/droidplay-core/issues/457) “Performance: Frame-time spikes, shader compilation stutters, texture streaming overhead, and inconsistent frame pacing in Tears of the …” · closed 18 Nov 2026 · matches frame-cap
- [#510](https://github.com/enjoyerofslop/droidplay-core/issues/510) “Donkey Kong Bananza on Android reportedly corrupts the game image and drops frames on Mali-G715” · open 17 Nov 2026 · matches firmware, frame-cap
- [#515](https://github.com/enjoyerofslop/droidplay-core/issues/515) “Outer Wilds gray shader bug” · open 16 Nov 2026 · matches adreno-830
- [#507](https://github.com/enjoyerofslop/droidplay-core/issues/507) “Super Mario 3D All-Stars v1.1.1 reportedly fails Windows engine build on generated profile macros” · open 15 Nov 2026 · matches firmware
- [#487](https://github.com/enjoyerofslop/droidplay-core/issues/487) “Dragon Quest III HD-2D Remake on Poco F7 reportedly has unstable frame pacing and briefly black objects during shader loading” · open 15 Nov 2026 · matches frame-cap
- [#485](https://github.com/enjoyerofslop/droidplay-core/issues/485) “Dragon Quest III HD-2D Remake on Android reportedly has severe audio crackling and frame-rate drops” · closed 14 Nov 2026 · matches frame-cap
- [#452](https://github.com/enjoyerofslop/droidplay-core/issues/452) “Skyrim on Android reportedly has severe light flickering inside Helgen Keep” · closed 13 Nov 2026 · matches qualcomm-driver, ocarina-picture
- [#408](https://github.com/enjoyerofslop/droidplay-core/issues/408) “Android: expose optional per-game frame-rate and pacing controls in the app UI” · open 13 Nov 2026 · matches frame-cap
- [#376](https://github.com/enjoyerofslop/droidplay-core/pull/376) “Android: a SetRenderTargets that names the open pass's own targets keeps the pass open, and passes count why they end (no GPU change on …” · closed 13 Nov 2026 · matches adreno-830, ocarina-picture
- [#241](https://github.com/enjoyerofslop/droidplay-core/pull/241) “Divinity is Playable – minor issues through Fort Joy's beach: the lifeboat's release mechanism is the way off the ship” · closed 13 Nov 2026 · matches adreno-830
- [#325](https://github.com/enjoyerofslop/droidplay-core/pull/325) “Frame step: a frame late by a few ms at a hold its GPU fits does not step up, and a hold the GPU fits is tried from a longer one” · open 12 Nov 2026 · matches adreno-830
- [#283](https://github.com/enjoyerofslop/droidplay-core/pull/283) “Android: image eviction follows memory pressure where the app may read it, so images a lookup can make again go before lmkd ends the game” · open 11 Nov 2026 · matches memory

## Code the research quotes

The latest commit that touched each file on its branch.

- [`dm/android/gfx_vk.c` on main](https://github.com/enjoyerofslop/droidplay-core/blob/main/dm/android/gfx_vk.c): 24 Nov 2026 “Android: an opt-in path (DM\_VK\_LAYER\_SCRATCH=1) draws a pass whose colour targets are layers of one …” · quoted in research/12-fold7-heat-fix/evidence/W8-what-the-emulation-community-does-about-heat.md, research/12-fold7-heat-fix/sources.md
- [`dm/android/plat_android.c` on main](https://github.com/enjoyerofslop/droidplay-core/blob/main/dm/android/plat_android.c): 18 Nov 2026 “Android: the replay thread's per-draw lookups made cheap, and the dirty tracker's index (Ocarina of …” · quoted in research/12-fold7-heat-fix/evidence/W8-what-the-emulation-community-does-about-heat.md, research/12-fold7-heat-fix/sources.md
- [`dm/games/0400486024DEC000/README.md` on main](https://github.com/enjoyerofslop/droidplay-core/blob/main/dm/games/0400486024DEC000/README.md): 24 Nov 2026 “Android: an opt-in path (DM\_VK\_LAYER\_SCRATCH=1) draws a pass whose colour targets are layers of one …” · quoted in research/12-fold7-heat-fix/evidence/W8-what-the-emulation-community-does-about-heat.md, research/12-fold7-heat-fix/sources.md, research/fps/02-fold-7-heat-power-and-samsung-limits.md, research/fps/03-ocarina-of-time-in-banana-native.md, research/fps/05-frame-pacing-frame-generation-upscaling.md, research/fps/07-proving-a-30-fps-floor.md, research/fps/notes/verification/ocarina-banana-state.verify.md, research/objects/01-symptoms-causes-fixes.md, research/objects/05-upstream-work.md, research/objects/sources.md
- [`docs/reference/frame-rate.md` on main](https://github.com/enjoyerofslop/droidplay-core/blob/main/docs/reference/frame-rate.md): 22 Nov 2026 “Android frame step: a longer trial grace so the GPU governor can raise the clock, without locking …” · quoted in research/12-fold7-heat-fix/evidence/W8-what-the-emulation-community-does-about-heat.md, research/12-fold7-heat-fix/sources.md
- [`docs/reference/rendering.md` on main](https://github.com/enjoyerofslop/droidplay-core/blob/main/docs/reference/rendering.md): 24 Nov 2026 “Android: an opt-in path (DM\_VK\_LAYER\_SCRATCH=1) draws a pass whose colour targets are layers of one …” · quoted in research/objects/01-symptoms-causes-fixes.md, research/objects/02-gold-flash.md, research/objects/05-upstream-work.md, research/objects/sources.md
- [`docs/reference/shaders.md` on main](https://github.com/enjoyerofslop/droidplay-core/blob/main/docs/reference/shaders.md): 14 Nov 2026 “The shader split reads Alchemy's IGA archives, so Crash Bandicoot N. Sane Trilogy packs 1,635 …” · quoted in research/objects/01-symptoms-causes-fixes.md, research/objects/02-gold-flash.md, research/objects/05-upstream-work.md, research/objects/sources.md
