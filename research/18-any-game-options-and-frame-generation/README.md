# Report 18: every option on every game, variables and launch arguments, and "FSR ×3" (15 Dec 2026)

Three requests of 14–15 Dec: make every option of the F7 tests menu usable on any game, give an option to set environment variables and launch arguments (a screenshot from another chat listed seven variables and one launch line), and say whether AMD "FSR ×3" can be used. **Nothing here has run on the phone.**

## The result first

- **Every item of the game's menu › Try a set-up (F7 tests) is now on every game** (GameNative F7 patch 0082). GTA V keeps what it had. What needed a game's name now asks for it once: the game's program (for launcher memory and the late-pad test) and its save folders (for Saves…). Only the switch that *writes* GTA V's own settings file stays with GTA V; other games get the same steps as a guide.
- **New on every game: Try a set-up (F7 tests) › Variables and launch arguments…** Paste a whole list at once, remove by ticking, set the launch arguments in one field. GameNative's own places still work: Edit container › Environment (one variable at a time) and Edit container › General › Exec Arguments.
- **AMD's FSR frame generation doubles frames; it has no ×3 mode** [report, press coverage to April 2026; search results, the pages were not opened]. Three ways to a ×3 exist: the menu's **LSFG 3x** arm (Lossless Scaling's generator: 30 drawn, 90 shown; it needs the owner's own Lossless Scaling file and the screen at 120 Hz), a runner's own generator (below), or 2× from a game's own FSR 3 on a higher base. On this phone a ×3 has no measured base yet: no game has held 30.
- **The screenshot's program is the open project LARP**, and its own documents list five of the seven variables and the launch line's options. Two variables (`LARP_ASYNC_COMPUTE`, `LARP_RT_FALLBACK`) are in none of its documents. Its documents also say a GPU without mesh shaders stops it at start with no override; the phone's probe of 2 Dec showed none on Turnip V30. Expect that stop before any of the settings matter [inferred].

## 1. Patch 0082: what changed in the menu

The menu is any game's menu › **Try a set-up (F7 tests)**.

| Item | Before | Now |
|---|---|---|
| **Variables and launch arguments…** | not there | Every game. Add or change (type or paste `NAME=value` lines), Remove (tick), Launch arguments…, Show everything the next Play gets |
| **This game's program…** | not there | Games that are not GTA V. The start of the name of the game's own program; empty means the container's program. Launcher memory… and the late-pad test wait for it |
| **Saves…** | GTA V | Every game. Elsewhere: tick the game's save folders once (the list offers what lies under the Windows user's Documents, Documents/My Games, Saved Games and AppData), then snapshot and restore as on GTA V. A game that saves beside its program is not covered |
| **In-game settings to try…** | GTA V | Every game: a general list (upscaling, textures, shadows, MSAA, distance, VSync off), no menu of one game named, nothing read back |
| **Launcher memory…** | GTA V | Every game: "Pages only" and "The whole browser" end the processes of a launcher's built-in Chromium browser 60 s after the game's program starts. "The launcher too" names Rockstar's program and stays with GTA V |
| **Low-memory graphics** | GTA V (writes its settings file) | GTA V as before; elsewhere a guide of the same steps to set in the game |
| **Frame generation…** › the game's own FSR 3 | GTA V | Every game, with a general guide; only for a game whose own menu offers it |
| **More tests…** › pad late, launcher pages | GTA V | Every game (they use the game's program name) |
| **Controller feel…** › In-game aim settings; the 960x540 and Cool 30 guides | GTA V | Every game, general wording |
| Set-ups A–F, driver defaults (V30, feature level 12_0) | GTA V | Still GTA V's: they are its measured starting point. Other games have set-ups W1–W4, **Driver…**, **DirectX 12 level…** and **Graphics parts…** for the same choices, one at a time |

How it reads a pasted list: one `NAME=value` per line or several on a line; bullets, numbering, code marks and a leading `set` or `export` are dropped; a value keeps its spaces and backslashes; `NAME=` with nothing after it removes the variable; a line that is not a pair is left out and named, never guessed. A variable set here that GameNative or the F7 app also sets at launch is noted (`VKD3D_SHADER_MODEL`, `VKD3D_CONFIG`, `TU_DEBUG`, `WINEDLLOVERRIDES`; `DXVK_FRAME_RATE` is removed by GameNative before launch, chain D16.15).

**Checked:** all 82 patches apply on a clean `c1dc119` and give the compiled tree; the app's Kotlin and Java compile; 15 rule tests pass (`F7EnvRulesTest` 6, `F7ScopeTest` 9). **Not checked:** any dialog on a device; launcher memory on a launcher other than Rockstar's; Saves on a real second game.

## 2. "FSR ×3"

| Route | Factor | State | Label |
|---|---|---|---|
| AMD FSR 3 / 3.1 frame generation, in a game's own menu | 2× | The menu's "game's own FSR 3" arm, now on every game. Never run here | [report] for the factor; the arm [doc] |
| AMD multi-frame generation | 3× and more | Announced or hinted, not found as shipped in coverage to April 2026 | [report], search results only |
| Lossless Scaling (LSFG) 3x | 3× | In the menu since patch 0042 (**Frame generation…** › LSFG 3x). Needs the owner's Lossless Scaling file and **More tests…** › Screen at 120 Hz | [doc] for the arm; unrun |
| F7's own generator | 2× | In the menu; 30 drawn, 60 shown | [doc]; unrun on a held 30 |
| LARP's own generator (MVFG), with FSR upscaling | 2× to 6× | Inside that runner only: `LARP_UPSCALER=fsr`, `LARP_FRAME_GENERATION=3x`, `LARP_FRAME_GENERATOR=mvfg`. Its document: "FSR frame generation (2x) and MVFG (up to 6x) are built in… FSR's multi-frame mode is not in the FidelityFX runtime larp loads" | [doc], LARP `docs/frame-generation.md` |
| GameNative 1.4.2's In-Game Upscaling (PR #2554, #2567) | upscaling, not frame generation | Routes a game's DLSS, FSR or XeSS calls to FSR 3.1, FSR 4.1 Lite or SGSR 2. Not in the F7 fork: its base is 30 Nov, and only 64 of the 81 patches apply on the 1.4.2 tag (`git am -3`, first failure 0065) | [doc] |

Generated frames do not make a game respond faster; on a base under 30 they add visible errors. The project's rule stands: frame generation only on a held 30, and off while a floor is being proven.

## 3. The screenshot's settings, checked against LARP's own documents

Read on 14 Dec from the project's `README.md`, `docs/environment-variables.md`, `docs/frame-generation.md` and `docs/troubleshooting-and-crashes.md` (two copies of the repository carry the same README). All [doc] unless marked. LARP runs a console build of a game on Windows; the files are the user's own dump, and none belong in this repository.

**S: or A:?** The screenshot's paths are on S:. In GameNative the game's own install folder is **A:** (the app starts games as `A:\…`), so with patch 0083 the F7 app writes every S: path it is given as A:, unless the container has an S: drive of its own. The list as it reads on this phone:

```
Launch arguments:  run "A:\game\<game file>" --console series-s --execute --stream-budget 1800
LARP_DATA_DIR=A:\Vodka\data
LARP_CACHE_DIR=A:\Vodka\cache
LARP_FSR_PATH=A:\Vodka\fsr
LARP_ALLOW_NO_RT=1
LARP_DSTORAGE_WORKERS=2
LARP_ASYNC_COMPUTE=0      (in none of LARP's documents)
LARP_RT_FALLBACK=no-bvh   (in none of LARP's documents)
```

This assumes the folders `game` and `Vodka` sit inside the game's install folder, the one GameNative shows for the game. If they sit elsewhere, add that folder as a drive in Edit container › **Drives** and use its letter.

| Setting in the screenshot | In LARP's documents? | Where to set it in the F7 app |
|---|---|---|
| Launch line `run "S:\game\<game file>" --console series-s --execute --stream-budget 1800` | Yes: `larp.exe run "<game file>" --execute`, with `--console series-x` or `series-s` and `--stream-budget <MB>` | The container's program must be `larp.exe`; everything after it goes into **Variables and launch arguments…** › Launch arguments… |
| `LARP_DATA_DIR`, `LARP_CACHE_DIR`, `LARP_FSR_PATH` | Yes. The FSR path is the folder with AMD's `amd_fidelityfx_loader_dx12.dll`, which the user supplies | **Variables and launch arguments…** › Add or change variables… |
| `LARP_ALLOW_NO_RT=1` | Yes: starts on a GPU with no DirectX ray tracing; "expect stalls or a crash in 3D scenes" | the same |
| `LARP_DSTORAGE_WORKERS=2` | Yes | the same |
| `LARP_ASYNC_COMPUTE=0` | **No** document names it | Settable, effect unknown |
| `LARP_RT_FALLBACK=no-bvh` | **No** document names it or the value | Settable, effect unknown |
| Present Mode `fifo` | not LARP's | Edit container › Graphics › the driver's **Present Modes** |
| Target FPS 30 (or 40) | LARP has `LARP_FRAME_RATE` (30, 40, 60) | **Try a set-up** › Frame cap…; 30 is the project's cap (chain C7.3) |
| Max Device Memory 4096 MB | not LARP's | Edit container › Graphics › **Max Device Memory** |
| VKD3D Shader Model 6_6 | LARP needs shader model 6.6 | **Try a set-up** › DirectX 12 level… (or Add or change variables…); the probe reached 6.6 on Turnip V30 (chain D8.27) |

**The stop that comes first.** LARP's troubleshooting page: when it makes its GPU device it checks the shader capabilities, then ray tracing; a GPU without `SV_Barycentrics` or shader model 6.6 mesh shaders stops with exit code 78 and `host device: unsupported GPU` in its `play.log`, and "`LARP_ALLOW_NO_RT` does not bypass this". The phone's probe of 2 Dec found no mesh shaders and no ray tracing on Turnip V30 (chain D8.27), and no stock driver has mesh shaders; only some community Turnips emulate them (STATE.md, Vulkan). So on V30 the expected result is that stop, whatever the variables say [inferred]. A session that ends in seconds with nothing in `data\` or `cache\` fits two causes: that stop, or a container whose program is the game's file itself, which is not a Windows program (patch 0081 says so at Play).

## 4. On the phone, when wanted

1. Install the F7 build with patches 0001–0083 (it replaces the build with 0001–0079).
2. On any second game: **Try a set-up (F7 tests)** shows 26 items; GTA V shows 24.
3. **Variables and launch arguments…** › Add or change variables…: paste two lines, Apply, then Show everything the next Play gets. Edit container › Environment must list the same two.
4. For a runner: set its program as the container's program, the rest in Launch arguments…, start once, and send `launch-trace.txt`: the `F7 program` line says what the program is, the `F7 wine` lines which programs ran.

## Sources

- GameNative F7 patch `kit/gamenative/patches/0082-…`; [kit/gamenative/README.md](../../kit/gamenative/README.md), patch 0082.
- LARP: `github.com/larpcity/larp`, branch `main`, read 14 Dec 2026: `README.md`, `docs/environment-variables.md`, `docs/frame-generation.md`, `docs/troubleshooting-and-crashes.md`, `docs/faq.md`.
- GameNative: tag `v1.4.2` (`5e5103b`), PR #2554 (`3a528351f`, 3 Dec 2026), PR #2567 (`41de9fdb3`, 5 Dec 2026); the dry run of this repository's 81 patches on that tag, 14 Dec.
- AMD frame generation factors: web search results of 14 Dec 2026 (press coverage to April 2026), not opened: [report].
- The phone: the DirectX 12 probe of 2 Dec (chain D8.27).
