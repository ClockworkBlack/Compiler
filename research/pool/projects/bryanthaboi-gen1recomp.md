# bryanthaboi/gen1recomp

<!-- Written by kit/pool (python -m sourcepool). Edits here are overwritten; change research/pool/registry/ instead. -->

[doc] GitHub · https://github.com/bryanthaboi/gen1recomp · checked monthly · followed because the research cites it 2 times

## Releases

- [**v0.4.9**](https://github.com/bryanthaboi/gen1recomp/releases/tag/v0.4.9) “0.4.9” · 4 Dec 2026 · 14 files
  - security.ubuntu.com now 403s the openssl pool listing the love-ps4 runtime scrapes for libssl1.1, which failed the PS4 release job. The release job now downloads a pinned libssl1.1 .deb by name, checks its sha256 and hands it to make-pkg-plus.sh through PS4\_PKGTOOL\_OPENSSL\_LIB. Issues closed · …
- [**v0.4.8**](https://github.com/bryanthaboi/gen1recomp/releases/tag/v0.4.8) “0.4.8” · 17 Nov 2026 · 14 files
  - Added recomp launcher support and some other junk type stuff Issues closed · #887 MacOS Closing game just keeps reopening · #960 Missing sounds for logging off & walking into NPCs · #1151 \[Gold\] Following up of #1127 · #1153 Battle hooks can't gate whether an action happens at all · #1154 Red rom …
- [**v0.4.7**](https://github.com/bryanthaboi/gen1recomp/releases/tag/v0.4.7) “0.4.7” · 15 Nov 2026 · 14 files
  - fixes gen 2 mods that reach into engine internals dying on boot since 0.4.6 (engine flags werent bound before game.ready) heads up mod authors, 0.4.6 moved a bunch of gen 2 stuff onto the cache so if ur mod pokes at engine internals u may need to update: · gen 2 engine flags are names now, read …
- [**v0.4.6**](https://github.com/bryanthaboi/gen1recomp/releases/tag/v0.4.6) “0.4.6” · 15 Nov 2026 · 14 files
  - ripped out hand typed rom text and fallbacks, fixed crystal engine flags, odd egg ids, frlg mail, quest log, link names and transitions Contributors · @bryanthaboi
- [**v0.4.5**](https://github.com/bryanthaboi/gen1recomp/releases/tag/v0.4.5) “0.4.5” · 14 Nov 2026 · 14 files
  - Download the right version for your device below. Issues closed · #3138 Battle Bag in Battle Pyramid doesn't work in Battle · #3139 when using a controller and navigating though menus and such, sometimes when navigating through them, one dpad click or joystick move move through two options instead …
- [**v0.4.4**](https://github.com/bryanthaboi/gen1recomp/releases/tag/v0.4.4) “0.4.4” · 12 Nov 2026 · 14 files
  - Bingo Issues closed · #3132 \[GB audio\] Emulation bugs · #3133 A nickname on a trainer.party row shows in Gold, Silver and Crystal but is dropped in Red, Blue, Yellow and the Gen 3 games · #3134 Opponent held items fail Contributors · @bryanthaboi · @Nexhas28
- [**v0.4.3**](https://github.com/bryanthaboi/gen1recomp/releases/tag/v0.4.3) “0.4.3” · 11 Nov 2026 · 14 files
  - Download the right version for your device below. Issues closed · #3121 Mod API 3 returns broken mon with fieldmove.eligibility · #3122 Gen 3: a mod can't change which metatiles a map shows · #3124 \[Red/Android/0.4.1\] Professor Oak missing after Champion · #3126 Quest Log recap doesn’t draw the …
- [**v0.4.2**](https://github.com/bryanthaboi/gen1recomp/releases/tag/v0.4.2) “0.4.2” · 8 Nov 2026 · 14 files
  - fox me silly Contributors · @AverageConsumer · @bryanthaboi · @Nexhas28
- [**v0.4.1**](https://github.com/bryanthaboi/gen1recomp/releases/tag/v0.4.1) “0.4.1” · 6 Nov 2026 · 14 files
  - squashed some shiz tyvm iykyk Issues closed · #3099 Patch notes aren't working on switch · #3112 cartridge failing checksum prevening save exports??? · #3113 Keep Update button Visible without scroll · #3116 bunch of emerald bugs, missing text and battle freeze · #3117 Poke flute gen 3 not working …
- [**v0.4.0**](https://github.com/bryanthaboi/gen1recomp/releases/tag/v0.4.0) “0.4.0” · 2 Nov 2026 · 14 files
  - bugs and some switch stuff Issues closed · #3083 Whitescreen on Trendy Phrase/Gabbys Interview screen · #3088 Scrolling issues on iOS · #3089 Missing phone jingle · #3090 Gen2 Bug-Catching Contest ignores the encounters registry · #3091 Gold: script.command's ctx.mapId is never the map label · …

## Pull requests and issues the research follows

- [#1612](https://github.com/bryanthaboi/gen1recomp/issues/1612) issue: **closed** 21 Aug 2026 · “Fold 7 infinite scrolling mouse.” · cited in research/12-fold7-heat-fix/evidence/W12-firmware-and-driver-state-of-the-sm-f966u1.md, research/12-fold7-heat-fix/sources.md, research/adreno-830/notes/stock-driver.md, research/adreno-830/notes/verification/stock-driver.verify.md
- [#3165](https://github.com/bryanthaboi/gen1recomp/issues/3165) issue: **closed** 4 Dec 2026 · “EMERALD B button sticks?” · cited in research/12-fold7-heat-fix/evidence/W12-firmware-and-driver-state-of-the-sm-f966u1.md, research/12-fold7-heat-fix/sources.md, research/adreno-830/notes/verification/stock-driver.verify.md
