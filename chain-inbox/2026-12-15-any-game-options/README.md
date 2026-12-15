# 15 Dec: every option on every game, variables and launch arguments, frame generation factors, a runner's start checks

Facts from [report 18](../../research/18-any-game-options-and-frame-generation/README.md), in the chain's form. Staged, not in the chain. IDs use an AO prefix (AOD data, AOL logic, AOO open items).

**Result first.**
- GameNative F7 patch 0082 puts every item of the tests menu on every game and adds **Variables and launch arguments…**. Compiled and rule-tested; not run on the phone.
- AMD's FSR frame generation is 2×; a ×3 on this phone means LSFG 3x or a runner's own generator.
- The runner in the owner's screenshot (LARP) stops at start on a GPU without mesh shaders, by its own documents; Turnip V30 showed none on 2 Dec.

## Data

| ID | Data | Label | Source | Belongs to |
|---|---|---|---|---|
| AOD1 | GameNative F7 patch 0082 (15 Dec): game's menu › Try a set-up (F7 tests) › **Variables and launch arguments…** on every game sets the container's environment variables from typed or pasted `NAME=value` lines, removes ticked ones and sets Exec Arguments; **This game's program…** (games that are not GTA V) names the game's own program. Saves…, In-game settings to try…, Launcher memory… (pages, whole browser), the late-pad test, the game's own FSR 3 arm and the aim, 960x540 and Cool 30 guides are on every game; only the writer of GTA V's settings file stays with GTA V. GTA V's menu has 24 items, any other game's 26. All 82 patches apply on `c1dc119`; the app compiles; 15 rule tests pass. Not run on the phone | [doc] | [kit/gamenative/README.md](../../kit/gamenative/README.md), patch 0082 | link 16 (builds); link 17 (settings: where variables and launch arguments are set) |
| AOD8 | GameNative F7 patch 0083 (15 Dec): in Variables and launch arguments…, an S: path in a pasted value or the launch arguments becomes A:, the drive GameNative mounts the game's install folder on (`XServerScreen.kt` starts games as `A:\…` and sets `WINEPATH=A:\`), unless the container maps S:; a menu line rewrites stored values. Compiled; 7 rule tests pass. Not run on the phone | [doc] | [kit/gamenative/README.md](../../kit/gamenative/README.md), patches 0082 and 0083 | link 16 (builds); link 17 |
| AOD2 | AMD's FSR 3 and 3.1 frame generation doubles frames (2×); a multi-frame mode was announced or hinted and not found as shipped in press coverage to April 2026. Search results of 14 Dec, the pages not opened | [report] | [report 18](../../research/18-any-game-options-and-frame-generation/README.md), section 2 | link 7 (frame generation); link 17 |
| AOD3 | LARP (`larpcity/larp`, `main`, read 14 Dec 2026) runs a console build of a game on Windows: `larp.exe run "<game file>" --execute [--console series-x or series-s] [--stream-budget <MB>]`. Its `docs/environment-variables.md` names `LARP_DATA_DIR`, `LARP_CACHE_DIR`, `LARP_FSR_PATH`, `LARP_ALLOW_NO_RT`, `LARP_DSTORAGE_WORKERS`, `LARP_UPSCALER`, `LARP_FRAME_GENERATION` (`off`, `2x` to `6x`), `LARP_FRAME_GENERATOR` and `LARP_FRAME_RATE` (30, 40, 60); it names neither `LARP_ASYNC_COMPUTE` nor `LARP_RT_FALLBACK`. Checked at the source | [doc] | [report 18](../../research/18-any-game-options-and-frame-generation/README.md), section 3 | link 16; link 17 |
| AOD4 | LARP's `docs/frame-generation.md`: "FSR frame generation (2x) and MVFG (up to 6x) are built in… FSR's multi-frame mode is not in the FidelityFX runtime larp loads." Checked at the source | [doc] | [report 18](../../research/18-any-game-options-and-frame-generation/README.md), section 2 | link 7 |
| AOD5 | LARP's `docs/troubleshooting-and-crashes.md`: when it makes its GPU device it checks shader capabilities, then ray tracing; a GPU without `SV_Barycentrics` or shader model 6.6 mesh shaders stops with exit code 78 and `host device: unsupported GPU`, and `LARP_ALLOW_NO_RT` does not bypass that gate (it bypasses only the ray-tracing one). Checked at the source | [doc] | [report 18](../../research/18-any-game-options-and-frame-generation/README.md), section 3 | link 15; link 12 |
| AOD6 | GameNative tag `v1.4.2` (`5e5103b`) holds PR #2554 (`3a528351f`, 3 Dec 2026: In-Game Upscaling, a game's DLSS, FSR or XeSS calls routed to FSR 3.1, FSR 4.1 Lite, SGSR 2 or XeSS) and PR #2567 (`41de9fdb3`, 5 Dec: the XeSS and FSR 4.0 backends retired). It is upscaling, not frame generation. The F7 fork's base `c1dc119` (30 Nov) lacks it. Checked at the source | [doc] | [report 18](../../research/18-any-game-options-and-frame-generation/README.md), section 2 | link 16 (adds to item 12's list of what 1.4.2 brings) |
| AOD7 | Of this repository's 81 GameNative F7 patches, 64 apply on the `v1.4.2` tag with `git am -3`; the first that fails is 0065. Dry run of 14 Dec, nothing built | [doc] | [report 18](../../research/18-any-game-options-and-frame-generation/README.md), section 2 | link 16 (corrects STATE's "all five also apply to the v1.4.2-prerelease tag" for the fork's later patches: that line is about 0001–0005) |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|
| AOL1 | On Turnip V30 LARP most likely stops at its first gate (no mesh shaders), so none of the screenshot's variables is reached; a driver that emulates mesh shaders would be the first thing to change, and `LARP_ALLOW_NO_RT=1` then covers the missing ray tracing [inferred] | AOD5, D8.27 | link 15; link 12 |
| AOL2 | A ×3 on this phone is LSFG 3x (the owner's Lossless Scaling file, 120 Hz) or a runner's own generator; AMD's generator gives 2×. None has a measured base: no game has held 30 here | AOD2, AOD4, C7.3 | link 7 |
| AOL3 | Taking GameNative 1.4.2's in-game upscaler into the F7 app means moving the fork's base, with 17 patches to remake: a job of its own, after a game runs | AOD6, AOD7 | link 16 |

## Open items

| ID | What it needs | What we expect, and why |
|---|---|---|
| AOO1 | Patch 0082 on the phone: a second game's Try a set-up menu, a pasted variable list, launch arguments, one Saves snapshot | The menu shows 26 items; the pasted pairs appear in Edit container › Environment. Unknown: whether launcher memory's browser levels are safe on a launcher other than Rockstar's |
| AOO2 | If the owner runs LARP: one start with the runner as the container's program, and its `play.log` | Exit code 78 with `host device: unsupported GPU` naming mesh shaders, on V30 (AOL1) |
