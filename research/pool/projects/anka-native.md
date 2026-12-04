# Anka Native

<!-- Written by kit/pool (python -m sourcepool). Edits here are overwritten; change research/pool/registry/ instead. -->

[doc] GitHub · https://github.com/EddizEge/AnkaNative · checked weekly · followed because in the registry

**Why it matters:** A second Switch 2 runner for Ocarina: compare against Banana Native only from a cool start (STATE).

**What the research learned:**
- The author's repository. An earlier report linked a look-alike copy; look-alikes re-host the release notes (report 06).
- Release 0.1.1 publishes a signing-certificate SHA-256 and releases ship SHA256SUMS.txt (report 06).
- Most code is MIT, but the app as a whole is GPL-3.0-or-later (report 07).

## Releases

- [**v0.3.0**](https://github.com/EddizEge/AnkaNative/releases/tag/v0.3.0) “Anka Native 0.3.0” · 15 Nov 2026 · 2 files
  - Anka Native 0.3.0 draws the tree canopies, plants and the arch beside Link's door that 0.2.2 left out, adds a 3D resolution setting, a faster Prepare on the phone and three new languages. It is still slow: Kokiri Forest runs at about 14 fps on our test phone, and frames are slower than in 0.2.2 …
- [**v0.2.2**](https://github.com/EddizEge/AnkaNative/releases/tag/v0.2.2) “Anka Native 0.2.2” · 9 Nov 2026 · 2 files
  - Security fix · The launcher no longer takes control commands from other apps (#7). · Before this release, any app on the phone could ask Anka Native's launcher to install or pick a GPU driver, add a game, start Prepare, or export or import a pack. These are commands meant for testing over adb. · …
- [**v0.2.1**](https://github.com/EddizEge/AnkaNative/releases/tag/v0.2.1) “Anka Native 0.2.1” · 8 Nov 2026 · 2 files
  - Fixes · Prepare on the phone stopped at the end for Ocarina of Time (#3): "76 of 42346 shaders did not build: no library written". The same 76 shaders don't build on a computer either, and the game runs without them. Ocarina of Time's profile was missing the list that tells the phone which shaders …
- [**v0.2.0**](https://github.com/EddizEge/AnkaNative/releases/tag/v0.2.0) “Anka Native 0.2.0” · 8 Nov 2026 · 2 files
  - Prepare on the phone (experimental). The app can now make a game's pack from your dump on the phone itself. You no longer need a computer. How Copy your dump (or .nup) to the phone, open Anka Native, tap Add game, pick the dump and tap Prepare. The app does three things in the background, with a …
- [**v0.1.1**](https://github.com/EddizEge/AnkaNative/releases/tag/v0.1.1) “Anka Native 0.1.1” · 8 Nov 2026 · 2 files
  - A fix for 0.1.0: Prepare on the phone looked done but made nothing to play. 0.1.0 was built without the on-phone packer. Its Prepare ran a simulated engine: the progress finished, but the pack it made was an empty placeholder with no game code and no shaders, so Play could not start the game. What …
- [**v0.1.0**](https://github.com/EddizEge/AnkaNative/releases/tag/v0.1.0) “Anka Native 0.1.0” · 8 Nov 2026 · 2 files
  - Note: Prepare on the phone does not work in 0.1.0: it finishes, but the pack it makes is an empty placeholder, so Play cannot start the game. Prepare the game on a computer as the README says, or update to 0.1.1, which says so in the app. The first release of Anka Native: The Legend of Zelda: …

## Pull requests and issues the research follows

- [#6](https://github.com/EddizEge/AnkaNative/issues/6) issue: **open** 15 Nov 2026 · “Objects invisible and see through walls in oot” · cited in research/objects/sources.md
- [#10](https://github.com/EddizEge/AnkaNative/issues/10) issue: **open** 15 Nov 2026 · “\[OOT\] Stutters That Flash HQ” · cited in research/objects/sources.md
- [#11](https://github.com/EddizEge/AnkaNative/pull/11) pull request: **open** 28 Nov 2026 · “Android (Adreno): free pool memory the driver kept, memory report and texture-pool count” · cited in research/07-closing-open-challenges-banana-anka.md
- [#12](https://github.com/EddizEge/AnkaNative/issues/12) issue: **open** 15 Nov 2026 · “OoT 0400486024DEC000 crashes on boot, SIGSEGV main+0x4efb7c (Adreno 830, Turnip v32)” · cited in research/07-closing-open-challenges-banana-anka.md, research/fps/notes/prior-ocarina.md
- [#14](https://github.com/EddizEge/AnkaNative/issues/14) issue: **open** 15 Nov 2026 · “The FPS is extremely low” · cited in research/objects/sources.md
- [#15](https://github.com/EddizEge/AnkaNative/issues/15) issue: **closed** 27 Nov 2026 · “Android 12” · cited in research/06-switch-2-games-natively-alongside-windows-stack.md
- [#16](https://github.com/EddizEge/AnkaNative/issues/16) issue: **open** 27 Nov 2026 · “Game crash” · cited in research/06-switch-2-games-natively-alongside-windows-stack.md, research/07-closing-open-challenges-banana-anka.md
- [#19](https://github.com/EddizEge/AnkaNative/pull/19) pull request: **open** 28 Nov 2026 · “Android (Vulkan): retype float-typed sampled bindings of compute shaders fed integer textures” · cited in research/objects/sources.md
- [#20](https://github.com/EddizEge/AnkaNative/pull/20) pull request: **open** 28 Nov 2026 · “Android (Vulkan): mark mesh shader positions Invariant (white doorway); Vulkan library version 41e379b3dcee” · cited in research/objects/sources.md

## Issues and pull requests that match our questions

Reports, not facts: what users or developers say, unchecked.

- [#5](https://github.com/EddizEge/AnkaNative/issues/5) “GPU hang (device lost) when gameplay starts on Adreno 840” · open 30 Nov 2026 · matches "Ocarina"
- [#21](https://github.com/EddizEge/AnkaNative/pull/21) “Android: thermal status and headroom for the frame step's thermal cap, off by default” · open 28 Nov 2026 · matches heat, "Ocarina"
- [#18](https://github.com/EddizEge/AnkaNative/pull/18) “Android (Vulkan): draw into block-compressed colour targets through an uncompressed shadow” · open 28 Nov 2026 · matches "Ocarina"
- [#17](https://github.com/EddizEge/AnkaNative/pull/17) “Android (Vulkan): clear integer colour targets instead of dropping them” · open 28 Nov 2026 · matches "Ocarina"
- [#2](https://github.com/EddizEge/AnkaNative/issues/2) “Türkçe Dil Desteği” · closed 15 Nov 2026 · matches adreno-830, "8 Elite"
- [#13](https://github.com/EddizEge/AnkaNative/issues/13) “Always failin at writing shader Library” · closed 11 Nov 2026 · matches "Samsung"
- [#9](https://github.com/EddizEge/AnkaNative/issues/9) “Ocarina of Time (0400486024DEC000): GPU hang on the first depth clear of the 12288x12288 D16 target at an area load” · closed 10 Nov 2026 · matches adreno-830, "8 Elite", "Ocarina"

## Code the research quotes

The latest commit that touched each file on its branch.

- [`CHANGELOG_ANKA_NATIVE.md` on main](https://github.com/EddizEge/AnkaNative/blob/main/CHANGELOG_ANKA_NATIVE.md): 15 Nov 2026 “Changelog: add the approved frontend-setup bullet” · quoted in research/objects/sources.md
- [`README.md` on main](https://github.com/EddizEge/AnkaNative/blob/main/README.md): 15 Nov 2026 “README and docs: Adreno 840 known issues, run length” · quoted in research/fps/notes/verification/ocarina-measurements.verify.md
- [`dm/games/0400486024DEC000/README.md` on main](https://github.com/EddizEge/AnkaNative/blob/main/dm/games/0400486024DEC000/README.md): 15 Nov 2026 “Prepare: a job of another pack folder no longer blocks a card's update” · quoted in research/objects/sources.md
- [`docs/reference/rendering.md` on main](https://github.com/EddizEge/AnkaNative/blob/main/docs/reference/rendering.md): 14 Nov 2026 “Merge work/mesh-compute into work/big” · quoted in research/objects/05-upstream-work.md, research/objects/sources.md
