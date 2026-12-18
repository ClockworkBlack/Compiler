# zortos293/Lichii

<!-- Written by kit/pool (python -m sourcepool). Edits here are overwritten; change research/pool/registry/ instead. -->

[doc] GitHub · https://github.com/zortos293/Lichii · checked monthly · followed because the research cites it 4 times

## Releases

- [**build-715**](https://github.com/zortos293/Lichii/releases/tag/build-715) “Lichii 2026.12.1” · 16 Dec 2026 · 10 files
  - Highlights · Metroid Prime 4: Beyond (Nintendo Switch 2 Edition) no longer skips the shader that draws the Scan Visor crosshair. The fix corrects a conversion that made the crosshair jump and flash. Video upscaling does less GPU work, and HDR10 output now takes a single pass for frames with one …
- [**build-650**](https://github.com/zortos293/Lichii/releases/tag/build-650) “Lichii nx2 build 650 (4c0e80c)” · 10 Dec 2026 · 10 files
  - Highlights · Metroid Prime 4: Beyond – Nintendo Switch 2 Edition boots past startup, plays its videos, and draws textures, lighting, the Morph Ball projector handles and the arm cannon, troopers and ships correctly. #3355 #3360 #3340 #3362 #3373 #3375 · Zelda Switch 2 Editions: Tears of the Kingdom …
- [**nightly**](https://github.com/zortos293/Lichii/releases/tag/nightly) “Nightly · 18 Dec 2026 · 12:42 UTC” · 10 Dec 2026 · pre-release · 10 files
  - Nightly build of nx2 at a80f231c6bc334cfddaa3c7bee0ee24cbe5ed980, built 2026-12-18 12:42 UTC. Untested. A nightly can break games or settings. It is replaced whenever nx2 changes (checked every 4 hours); the numbered build-N releases are the stable channel. In Lichii, Settings › General › General › …
- [**build-596**](https://github.com/zortos293/Lichii/releases/tag/build-596) “Lichii nx2 build 596 (bacd3ee)” · 8 Dec 2026 · 10 files
  - Highlights · The Switch 2 GPU and CPU updates reduce the work Lichii does for each frame. On one setup, mean FPS in the Mario Kart World 24-kart race-start test rose by 17.4%, then by another 12% over the first update. A third round of changes reached 60 FPS during active racing on that setup. …
- [**moltenvk-1.4.1-ryujinx-spirvcross-95fe5ad4-r651bae27**](https://github.com/zortos293/Lichii/releases/tag/moltenvk-1.4.1-ryujinx-spirvcross-95fe5ad4-r651bae27) “MoltenVK dylib (v1.4.1-ryujinx, SPIRV-Cross 95fe5ad4, recipe 651bae27)” · 1 Dec 2026 · pre-release · 1 file
  - MoltenVK from v1.4.1-ryujinx, built with SPIRV-Cross at 95fe5ad4032bb91d97c46255a2a190985d0619ed and recipe 651bae27 (tools/moltenvk/recipe-id.sh). The dylib cpmfile.json downloads for the bundled MoltenVK on macOS. Built with tools/moltenvk/build-dylib.sh; SHA512 of this asset: …
- [**build-457**](https://github.com/zortos293/Lichii/releases/tag/build-457) “Lichii nx2 build 457 (de70d31)” · 1 Dec 2026 · 10 files
  - Changes since build 410 Highlights · The new design. Browse the library in a searchable grid, list, or carousel. Filter by Switch 1 or Switch 2 and launch from the selected game's panel. Search global and per-game settings, apply graphics presets, and reset individual overrides. The setup wizard, …
- [**build-453**](https://github.com/zortos293/Lichii/releases/tag/build-453) “Lichii nx2 build 453 (cc2c592)” · 1 Dec 2026 · 10 files
  - Changes since build 410 Built from nx2 at cc2c59228adaf0159b4e2c9dc391b0cda01b8f9a. Highlights · A new design for the desktop launcher. Browse your library in a searchable grid, list, or carousel; filter by Switch 1 or Switch 2; and launch from the selected game's featured panel. Global and …
- [**lichii-tester**](https://github.com/zortos293/Lichii/releases/tag/lichii-tester) “Lichii tester packages” · 30 Nov 2026 · pre-release · 10 files
  - macOS ARM64 packages built from the pinned MoltenVK dylib for testers. No build downloads anything from here.
- [**moltenvk-1.4.1-ryujinx-spirvcross-95fe5ad4**](https://github.com/zortos293/Lichii/releases/tag/moltenvk-1.4.1-ryujinx-spirvcross-95fe5ad4) “MoltenVK dylib (v1.4.1-ryujinx, SPIRV-Cross 95fe5ad4)” · 29 Nov 2026 · pre-release · 2 files
  - MoltenVK from v1.4.1-ryujinx, built with SPIRV-Cross at 95fe5ad4032bb91d97c46255a2a190985d0619ed on macos-26 (Xcode 26.6, macOS 26.5 SDK) at deployment target 12.0, universal x86\_64 + arm64, with MVK\_USE\_METAL\_PRIVATE\_API=ON. This is the dylib cpmfile.json downloads for the bundled MoltenVK on …
- [**build-410**](https://github.com/zortos293/Lichii/releases/tag/build-410) “Lichii nx2 build 410 (fdc7cda)” · 25 Nov 2026 · 10 files
  - Changes since build 386 Built from nx2 at fdc7cdaf8df179775685d0afb57fca178f876a51. Players reported better performance in parts of Ocarina of Time and Donkey Kong Bananza, and smoother crowds in Fire Emblem: Fortune's Weave. Gains vary by scene, hardware, and settings. Game fixes · Fix a launch …

## Pull requests and issues the research follows

- [#1293](https://github.com/zortos293/Lichii/issues/1293) issue: **closed** 11 Nov 2026 · “\[VBug\] Ocarina of Time: Kokiri Forest light shafts and fog render as solid yellow-green triangles on Intel Arc B580” · cited in research/objects/sources.md
- [#2382](https://github.com/zortos293/Lichii/issues/2382) issue: **open** 7 Dec 2026 · “\[Bug\] OoT: some terrain/stone materials intermittently render solid black while the frame changes (GTX 1070, build 366)” · cited in research/objects/sources.md
- [#2455](https://github.com/zortos293/Lichii/issues/2455) issue: **open** 22 Nov 2026 · “\[Bug\] Build 386 experimental Render thread causes Link/Epona/NPC flickering in OoT (RX 9070); disabling fixes it” · cited in research/objects/sources.md
