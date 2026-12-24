# heylisten

<!-- Written by kit/pool (python -m sourcepool). Edits here are overwritten; change research/pool/registry/ instead. -->

[doc] GitHub · https://github.com/Sacrappy/HeyListen · checked weekly · followed because in kit/watch/projects.json

## Releases

- [**v0.4.4**](https://github.com/Sacrappy/HeyListen/releases/tag/v0.4.4) “HeyListen v0.4.4” · 29 Nov 2026 · 7 files
  - HeyListen v0.4.4 HeyListen turns your own Switch 2 copy of The Legend of Zelda: Ocarina of Time into a native Windows and Linux game. The release holds only the HeyListen Builder: no game code, data, keys or shaders. You dump your own game as a .nup, the builder reads it, translates and compiles …
- [**v0.4.4-diag4**](https://github.com/Sacrappy/HeyListen/releases/tag/v0.4.4-diag4) “HeyListen v0.4.4-diag4 (diagnostic test build: Radeon new-game crash)” · 29 Nov 2026 · pre-release · 7 files
  - Diagnostic test build, not a release. It is for the AMD Radeon cards with mesh shaders (RX 7000, RX 9000) that lose the graphics card a few minutes into a new game (Kokiri Forest) since v0.4.4-test1. It plays like the candidate when you change nothing. Windows, how to install a test build. The …
- [**v0.4.4-diag3**](https://github.com/Sacrappy/HeyListen/releases/tag/v0.4.4-diag3) “HeyListen v0.4.4-diag3 (superseded by diag4: its test switch is faulty)” · 29 Nov 2026 · pre-release · 7 files
  - ⚠️ Do not use this build's test line. The RX\_VK\_OLD\_DCE=1 switch of diag3 is faulty (the shaders fail to build with it). A corrected build follows; use that one. Diagnostic test build, not a release. It is for the AMD Radeon cards with mesh shaders (RX 7000, RX 9000) that lose the graphics card a …
- [**v0.4.4-diag2**](https://github.com/Sacrappy/HeyListen/releases/tag/v0.4.4-diag2) “HeyListen v0.4.4-diag2 (diagnostic test build: Radeon new-game crash)” · 29 Nov 2026 · pre-release · 7 files
  - Diagnostic test build, not a release. It is for the AMD Radeon cards with mesh shaders (RX 7000, RX 9000) that lose the graphics card a few minutes into a new game (Kokiri Forest) since v0.4.4-test2. It plays like the candidate when you change nothing; the tests are lines in hookshot\_env.txt. Test …
- [**v0.4.4-diag1**](https://github.com/Sacrappy/HeyListen/releases/tag/v0.4.4-diag1) “HeyListen v0.4.4-diag1 (diagnostic test build: Radeon RX 7000 new-game crash)” · 29 Nov 2026 · pre-release · 7 files
  - Diagnostic test build, not a release. It is for the Radeon RX 7000 cards that lose the graphics card a few minutes into a new game (Kokiri Forest) since v0.4.4-test2. It plays like the candidate when you change nothing; the tests are lines in hookshot\_env.txt. Test sheet: …
- [**v0.4.4-rc2**](https://github.com/Sacrappy/HeyListen/releases/tag/v0.4.4-rc2) “HeyListen v0.4.4-rc2” · 28 Nov 2026 · pre-release · 7 files
  - HeyListen v0.4.4-rc2 HeyListen turns your own Switch 2 copy of The Legend of Zelda: Ocarina of Time into a native Windows and Linux game. The release holds only the HeyListen Builder: no game code, data, keys or shaders. You dump your own game as a .nup, the builder reads it, translates and …
- [**v0.4.4-test2**](https://github.com/Sacrappy/HeyListen/releases/tag/v0.4.4-test2) “HeyListen v0.4.4-test2 (test build: the order thread back on, brightness …” · 27 Nov 2026 · pre-release · 7 files
  - Test build. Not a release: don't install it over your normal game. This is main as of 27 November with one thing switched back on: the order thread (the renderer's work on a thread of its own, which gave the frame-rate gain of the late-November builds on CPUs with 8 or more logical processors). It …
- [**v0.4.4-test1**](https://github.com/Sacrappy/HeyListen/releases/tag/v0.4.4-test1) “HeyListen v0.4.4-test1 (test build: brightness flashes)” · 26 Nov 2026 · pre-release · 7 files
  - Test build. Not a release: don't install it over your normal game. This is main as of 26 November. It is here so testers can tell me whether the one-frame brightness flashes are gone: the lit ground, secondary lights and ground fog getting brighter or darker for a single frame, seen since the …
- [**v0.4.3**](https://github.com/Sacrappy/HeyListen/releases/tag/v0.4.3) “HeyListen v0.4.3” · 20 Nov 2026 · 8 files
  - HeyListen v0.4.3 HeyListen turns your own Switch 2 copy of The Legend of Zelda: Ocarina of Time into a native Windows and Linux game. The release holds only the HeyListen Builder: no game code, data, keys or shaders. You dump your own game as a .nup, the builder reads it, translates and compiles …
- [**v0.4.3-test2**](https://github.com/Sacrappy/HeyListen/releases/tag/v0.4.3-test2) “0.4.3-HDR” · 19 Nov 2026 · pre-release · 8 files
  - HeyListen v0.4.3-test2 — HDR test build This is a test build for players with an HDR screen, not a release. Install it in a new folder (the builder and the game it builds), and keep your current install as it is. The build is the v0.4.3 integration branch plus everything on main, and it adds the …

## Pull requests and issues the research follows

- [#50](https://github.com/Sacrappy/HeyListen/issues/50) issue: **closed** 20 Nov 2026 · “Grass doesnt have animations when you cut them” · cited in research/objects/sources.md
- [#66](https://github.com/Sacrappy/HeyListen/issues/66) issue: **closed** 20 Nov 2026 · “Market: one-frame flashes after arriving (banners black for a frame, bloom around Navi) on RADV, RX 9070 XT” · cited in research/objects/sources.md
- [#67](https://github.com/Sacrappy/HeyListen/issues/67) issue: **open** 11 Dec 2026 · “Visual glitches on gpus without mesh shaders” · cited in research/objects/sources.md
- [#93](https://github.com/Sacrappy/HeyListen/issues/93) issue: **closed** 10 Dec 2026 · “Flickering at night / dark scene” · cited in research/objects/sources.md
- [#112](https://github.com/Sacrappy/HeyListen/issues/112) issue: **open** 11 Dec 2026 · “Weird black flickering while changing items” · cited in research/objects/sources.md

## Issues and pull requests that match our questions

Reports, not facts: what users or developers say, unchecked.

- [#177](https://github.com/Sacrappy/HeyListen/pull/177) “fix(vk): the uniform-buffer snapshot copy is made for every binding by default” · open 18 Dec 2026 · matches ocarina-picture

## Code the research quotes

The latest commit that touched each file on its branch.

- [`docs/SWITCHES.md` on main](https://github.com/Sacrappy/HeyListen/blob/main/docs/SWITCHES.md): 18 Dec 2026 “docs: switch lists regenerated (nn\_audio.c's lines moved by the saturation knee)” · quoted in chain-inbox/pool/README.md, chain-inbox/pool/pool.json, research/objects/02-gold-flash.md, research/objects/05-upstream-work.md, research/objects/sources.md
