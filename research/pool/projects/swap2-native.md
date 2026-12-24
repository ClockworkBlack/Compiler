# swap2-native

<!-- Written by kit/pool (python -m sourcepool). Edits here are overwritten; change research/pool/registry/ instead. -->

[doc] GitHub · https://github.com/mamcjr/Swap2-Native · checked weekly · followed because in kit/watch/projects.json

**Why it matters:** read in source for report 11's fact-check (commit 7325c22)

## Releases

- [**v0.2.7-beta**](https://github.com/mamcjr/Swap2-Native/releases/tag/v0.2.7-beta) “Swap2-Native 0.2.7-beta” · 18 Dec 2026 · pre-release · 3 files
  - Swap2-Native 0.2.7-beta (versionCode 35) Highlights · BC -\> ASTC 4x4 / EAC transcoding on GPUs without hardware BC (ARM Mali, Samsung Xclipse): · Automatically transcodes BC1 / BC3 -\> ASTC 4x4 (4x less VRAM than RGBA8) and BC4 / BC5 -\> EAC R11 / RG11 (2x less VRAM than R8 / RG8) when the GPU lacks …
- [**v0.2.6-beta**](https://github.com/mamcjr/Swap2-Native/releases/tag/v0.2.6-beta) “Swap2-Native 0.2.6-beta” · 17 Dec 2026 · pre-release · 3 files
  - ﻿Pokémon Pokopia 3.0.0 support, GPU tiled mip-chain writeback for Zelda: Ocarina of Time, Unreal Engine 5 shader discovery and NVN2/Ampere shader translation improvements, and Mario Tennis Fever options. Install over 0.2.5-beta. Games, packs, mods, and saves are kept. The shader library ABI …
- [**v0.2.5-beta**](https://github.com/mamcjr/Swap2-Native/releases/tag/v0.2.5-beta) “Swap2-Native 0.2.5-beta” · 13 Dec 2026 · pre-release · 3 files
  - Less memory and fewer stalls on Adreno, an Occlusion culling option, and a simpler overlay. Swap2-Turnip 0.1.2 is out alongside it. With that driver, Zelda: Ocarina of Time is no longer closed for memory when it enters Kokiri Forest. Install over 0.2.4.1-beta. Games, packs, mods and saves are kept. …
- [**v0.2.4.1-beta**](https://github.com/mamcjr/Swap2-Native/releases/tag/v0.2.4.1-beta) “Swap2-Native 0.2.4.1-beta” · 9 Dec 2026 · pre-release · 3 files
  - Swap2-Native 0.2.4.1-beta A fix for 0.2.4-beta's shader translator. In Pokémon Pokopia the scenery drew dark blue or black, and Hyrule Warriors: Age of Imprisonment was hit as well. Install over 0.2.4-beta. Games, packs, mods and saves are kept, and the games are not prepared again. Each game …
- [**v0.2.4-beta**](https://github.com/mamcjr/Swap2-Native/releases/tag/v0.2.4-beta) “Swap2-Native 0.2.4-beta” · 8 Dec 2026 · pre-release · 3 files
  - Swap2-Native 0.2.4-beta The app now checks GitHub for new versions on its own, Mali phones get several fixes, and the shader translator takes Banana Native's latest changes. Install over 0.2.3-beta. Games, packs, mods and saves are kept, and the games are not prepared again. The shaders change: …
- [**v0.2.3-beta**](https://github.com/mamcjr/Swap2-Native/releases/tag/v0.2.3-beta) “Swap2-Native 0.2.3-beta” · 6 Dec 2026 · pre-release · 3 files
  - Swap2-Native 0.2.3-beta S2NSR (Swap2-Neural Super Resolution), a new upscaler that runs on the Snapdragon NPU, and DroidPlay Core's memory search fixes. Install over 0.2.2-beta. Games, packs, mods and saves are kept, and the games are not prepared again. The shader libraries do not change. The APK …
- [**v0.2.2-beta**](https://github.com/mamcjr/Swap2-Native/releases/tag/v0.2.2-beta) “Swap2-Native 0.2.2-beta” · 5 Dec 2026 · pre-release · 3 files
  - Swap2-Native 0.2.2-beta A game file check for .nup games, a keep-alive service so a game in the background is not the first one Android closes, the thermal cap on Android, and another round of fixes from Banana Native, nxnative, peanuts-native, TOTKRecompAndroid and BOTWRecomp. Install over …
- [**v0.2.1-beta**](https://github.com/mamcjr/Swap2-Native/releases/tag/v0.2.1-beta) “Swap2-Native 0.2.1-beta” · 2 Dec 2026 · pre-release · 3 files
  - Swap2-Native 0.2.1-beta Mario Kart World runs again on Qualcomm's 891 drivers, a round of fixes taken from Banana Native, nxnative and peanuts-native, and game profiles that update without a new APK. Install over 0.2.0.2-beta. Games, packs, mods and saves are kept, and the games are not prepared …
- [**v0.2.0.2-beta**](https://github.com/mamcjr/Swap2-Native/releases/tag/v0.2.0.2-beta) “Swap2-Native 0.2.0.2-beta” · 25 Nov 2026 · pre-release · 3 files
  - Swap2-Native 0.2.0.2-beta Less memory trouble in heavy places, a clearer "Compiling shaders" screen, and Pokémon Pokopia's shader update made short. Install over 0.2.0.1-beta. Games, packs, mods, saves and shader libraries are kept, and nothing is prepared again. Fixed · A game that slows to a …
- [**v0.2.0.1-beta**](https://github.com/mamcjr/Swap2-Native/releases/tag/v0.2.0.1-beta) “Swap2-Native 0.2.0.1-beta” · 25 Nov 2026 · pre-release · 3 files
  - Swap2-Native 0.2.0.1-beta A fix for 0.2.0-beta: no more black screen while a game prepares its pipelines. Install over 0.2.0-beta. Games, packs, mods, saves and shader libraries are kept, and nothing is translated or prepared again. Fixed · A black screen at the first start of a game (seen with …

## Issues and pull requests that match our questions

Reports, not facts: what users or developers say, unchecked.

- [#41](https://github.com/mamcjr/Swap2-Native/issues/41) “\[DMSH\] Resident Evil Requiem (Switch 2): 164 reflection failures (\>64 bindings) and 5 mesh shader translation failures (Ampere 927 0xb800)” · open 22 Dec 2026 · matches adreno-830
- [#2](https://github.com/mamcjr/Swap2-Native/issues/2) “game doesn't run after boot” · open 28 Nov 2026 · matches adreno-830

## Code the research quotes

The latest commit that touched each file on its branch.

- [`dm/games/0400486024DEC000/README.md` on main](https://github.com/mamcjr/Swap2-Native/blob/main/dm/games/0400486024DEC000/README.md): 24 Dec 2026 “Android pools by parts: an ask across fresh parts grows one part over them” · quoted in chain-inbox/pool/README.md, chain-inbox/pool/pool.json, research/fps/03-ocarina-of-time-in-banana-native.md, research/fps/06-memory-and-platform-stability.md, research/fps/07-proving-a-30-fps-floor.md, research/fps/08-claims-ledger.md, research/fps/notes/ocarina-adreno830-driver-mesh.md, research/fps/notes/ocarina-measurements.md, research/fps/notes/verification/ocarina-adreno830-driver-mesh.verify.md, research/fps/notes/verification/ocarina-measurements.verify.md, research/objects/01-symptoms-causes-fixes.md, research/objects/04-test-and-diagnosis.md, research/objects/sources.md
- [`docs/reference/memory.md` on main](https://github.com/mamcjr/Swap2-Native/blob/main/docs/reference/memory.md): 24 Dec 2026 “Memory reference: part growing measured on the POCO” · quoted in chain-inbox/pool/README.md, chain-inbox/pool/pool.json, research/objects/sources.md
- [`docs/reference/nvn-objects.md` on main](https://github.com/mamcjr/Swap2-Native/blob/main/docs/reference/nvn-objects.md): 24 Dec 2026 “Android GPU waits: a CPU wait gives the parks up only once the GPU is idle” · quoted in chain-inbox/pool/README.md, chain-inbox/pool/pool.json, research/objects/sources.md
