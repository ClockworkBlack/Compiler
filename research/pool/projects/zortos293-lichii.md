# zortos293/Lichii

<!-- Written by kit/pool (python -m sourcepool). Edits here are overwritten; change research/pool/registry/ instead. -->

[doc] GitHub · https://github.com/zortos293/Lichii · checked monthly · followed because the research cites it 4 times

## Releases

- [**moltenvk-1.4.1-ryujinx-spirvcross-95fe5ad4-r651bae27**](https://github.com/zortos293/Lichii/releases/tag/moltenvk-1.4.1-ryujinx-spirvcross-95fe5ad4-r651bae27) “MoltenVK dylib (v1.4.1-ryujinx, SPIRV-Cross 95fe5ad4, recipe 651bae27)” · 1 Dec 2026 · pre-release · 1 file
  - MoltenVK from v1.4.1-ryujinx, built with SPIRV-Cross at 95fe5ad4032bb91d97c46255a2a190985d0619ed and recipe 651bae27 (tools/moltenvk/recipe-id.sh). The dylib cpmfile.json downloads for the bundled MoltenVK on macOS. Built with tools/moltenvk/build-dylib.sh; SHA512 of this asset: …
- [**build-457**](https://github.com/zortos293/Lichii/releases/tag/build-457) “Lichii nx2 build 457 (de70d31)” · 1 Dec 2026 · 10 files
  - Changes since build 410 Highlights · The new design. Browse the library in a searchable grid, list, or carousel. Filter by Switch 1 or Switch 2 and launch from the selected game's panel. Search global and per-game settings, apply graphics presets, and reset individual overrides. The setup wizard, …
- [**build-453**](https://github.com/zortos293/Lichii/releases/tag/build-453) “Lichii nx2 build 453 (cc2c592)” · 1 Dec 2026 · 10 files
  - Changes since build 410 Built from nx2 at cc2c59228adaf0159b4e2c9dc391b0cda01b8f9a. Highlights · A new design for the desktop launcher. Browse your library in a searchable grid, list, or carousel; filter by Switch 1 or Switch 2; and launch from the selected game's featured panel. Global and …
- [**lichii-tester**](https://github.com/zortos293/Lichii/releases/tag/lichii-tester) “Lichii tester packages” · 30 Nov 2026 · pre-release · 3 files
  - macOS ARM64 packages built from the pinned MoltenVK dylib for testers. No build downloads anything from here.
- [**moltenvk-1.4.1-ryujinx-spirvcross-95fe5ad4**](https://github.com/zortos293/Lichii/releases/tag/moltenvk-1.4.1-ryujinx-spirvcross-95fe5ad4) “MoltenVK dylib (v1.4.1-ryujinx, SPIRV-Cross 95fe5ad4)” · 29 Nov 2026 · pre-release · 2 files
  - MoltenVK from v1.4.1-ryujinx, built with SPIRV-Cross at 95fe5ad4032bb91d97c46255a2a190985d0619ed on macos-26 (Xcode 26.6, macOS 26.5 SDK) at deployment target 12.0, universal x86\_64 + arm64, with MVK\_USE\_METAL\_PRIVATE\_API=ON. This is the dylib cpmfile.json downloads for the bundled MoltenVK on …
- [**build-410**](https://github.com/zortos293/Lichii/releases/tag/build-410) “Lichii nx2 build 410 (fdc7cda)” · 25 Nov 2026 · 10 files
  - Changes since build 386 Built from nx2 at fdc7cdaf8df179775685d0afb57fca178f876a51. Players reported better performance in parts of Ocarina of Time and Donkey Kong Bananza, and smoother crowds in Fire Emblem: Fortune's Weave. Gains vary by scene, hardware, and settings. Game fixes · Fix a launch …
- [**build-386**](https://github.com/zortos293/Lichii/releases/tag/build-386) “Lichii nx2 build 386 (00f580a)” · 22 Nov 2026 · 12 files
  - Changes since build 366 Built from nx2 at 00f580a94b3e368b1502727e98cdd6ad80b000cf. Game fixes · Fix the build 366 boot regression in Pokémon Pokopia 2.0.1 when the NUP stores the executable only in the update. #2362 · Fix the Windows file-lock error that aborts Ori and the Will of the Wisps when …
- [**build-366**](https://github.com/zortos293/Lichii/releases/tag/build-366) “Lichii nx2 build 366 (7e2316d)” · 20 Nov 2026 · 12 files
  - Changes since build 341 Built from nx2 at 7e2316d429. It includes everything testers ran in all-in-one builds 11, 13 and 14, plus the fixes that landed after them. Big points · A third GPU thread. Eligible Switch 2 Vulkan draws are now recorded on a third thread, ported from Fritchii (Frizti). It's …
- [**build-341**](https://github.com/zortos293/Lichii/releases/tag/build-341) “Lichii nx2 build 341 (9c9a1df)” · 17 Nov 2026 · 12 files
  - Changes since build 316 Built from the all-in-one test build 10 (test/all-in-one-10 at 9c9a1dfa56), which testers and the maintainer ran before release: nx2 6b34d6ee13 plus every fix that was waiting for testers. These fixes are landing in nx2 now. Big points · Far fewer shader freezes, in every …
- [**build-316**](https://github.com/zortos293/Lichii/releases/tag/build-316) “Lichii nx2 build 316 (5a66c89)” · 16 Nov 2026 · 12 files
  - Changes since build 228 Built from nx2 at 5a66c8959f, the release candidate testers have been running (run 316). Build 228 was be1f4d9c84. That's 141 merged changes, 60 of them from community contributors. Big points · Nextendo online play (opt-in). Lichii can now play online through the Nextendo …

## Pull requests and issues the research follows

- [#1293](https://github.com/zortos293/Lichii/issues/1293) issue: **closed** 11 Nov 2026 · “\[VBug\] Ocarina of Time: Kokiri Forest light shafts and fog render as solid yellow-green triangles on Intel Arc B580” · cited in research/objects/sources.md
- [#2382](https://github.com/zortos293/Lichii/issues/2382) issue: **open** 4 Dec 2026 · “\[Bug\] OoT: some terrain/stone materials intermittently render solid black while the frame changes (GTX 1070, build 366)” · cited in research/objects/sources.md
- [#2455](https://github.com/zortos293/Lichii/issues/2455) issue: **open** 22 Nov 2026 · “\[Bug\] Build 386 experimental Render thread causes Link/Epona/NPC flickering in OoT (RX 9070); disabling fixes it” · cited in research/objects/sources.md
