# Report 17: VKD3D-Proton 3.2, DXVK 3.2.1, the wrapper, the shader model default, `d3dcompiler_47.dll` and a program that is not a Windows program (14 December 2026)

A task spec of 14 December asked for four things in the GameNative F7 app: bring VKD3D-Proton 3.2, GameNative's wrapper of 12 December and DXVK 3.2.1 in; stop `VKD3D_SHADER_MODEL=6_0` from hiding shader model 6.6; route a game's own `d3dcompiler_47.dll` in by itself; and catch a container that is pointed at a console program (PE subsystem 14) instead of a Windows one. **The spec arrived cut off** in the middle of its Part 1.2 (after the `6_6` line of the shader model selector), so the last two were built from its title and its "root causes" alone. This report checks each claim at its source, says what was built, and what was left out and why.

Labels as everywhere: [F7] this phone's own logs (here: what the owner quoted; no log was shared), [doc] source code or a package read on 14 Dec, [inferred], [lead]. Where each was read: [sources.md](sources.md). Staged for the chain: [chain-inbox/2026-12-14-graphics-sync](../../chain-inbox/2026-12-14-graphics-sync/README.md).

## The result first

- **VKD3D-Proton 3.2 was already one tap away**, and now it is one tap in one place. The F7 app reads GameNative's component list from GameNative's own master branch once a day, so "VKD3D 3.2" has been in Edit container › Graphics › VKD3D Version since 11 Dec without any patch [doc]. **Built (patch 0080):** the game's menu › **Try a set-up (F7 tests)** › **Graphics parts…** fetches and selects it for the game in one tap.
- **DXVK 3.2.1 is in no GameNative list** (its newest is 3.1.1) [doc]. **Built (0080):** the same menu fetches WinlatorWCPHub's DXVK 3.2.1 package, checks its SHA-256 against the file read on 14 Dec, and selects it. Its `dxgi.dll` is the one a DirectX 12 game loads too, as VKD3D-Proton's packages hold only `d3d12.dll` and `d3d12core.dll` [doc].
- **ARM64EC builds of both exist** and are offered in the same menu, marked untested: the DirectX layer then runs as native code, not through FEX. Nothing shows yet whether that is faster or safe here.
- **The wrapper of 12 Dec is not for this phone.** PR #2615 rebuilt `wrapper-gamenative` alone, for Mali, PowerVR and Xclipse GPUs [doc]. What the Fold 7's **Wrapper** got upstream is PR #2562's rebuild of 4 Dec ("custom drivers load again on Samsung and Xiaomi"). **Built (0080):** a choice, **Wrapper archives, for every game…**: *as tested* (27 Nov, the default: every run so far used them) or *GameNative's newest* (4 Dec, and 12 Dec for wrapper-gamenative). One tap back.
- **The `gn-vkshim 202611211628` line is neither.** It is part of the Gamescope payload (20261121.1 in this build), which neither pull request touches [doc]. Upstream's payload is 20261213.3; taking it means taking the app code it was made with. Left out: see below.
- **`VKD3D_SHADER_MODEL=6_0` is real and does hide 6.6.** GameNative writes it into every new container; VKD3D-Proton then reports exactly 6.0 [doc]. **Built (0080):** at the next Play of a DirectX 12 container (not GTA V's, which its own defaults handle) the default is taken out once, with a notice; a shader model picked in **DirectX 12 level…** (patch 0077) is never touched. The picker already had "Not set" (the spec's Auto) and 6_6.
- **VKD3D-Proton's switches** have a menu: **VKD3D-Proton switches (VKD3D_CONFIG)…**, five of them, `no_descriptor_heap` included (which changes nothing today: no Adreno driver lists descriptor heaps).
- **A game's own `d3dcompiler_47.dll` was already used.** Wine builds its own copy "prefer native", so a real copy beside the game wins without any override, whatever the case of its name [doc]. The spec's cause is wrong for this Wine. **Built (patch 0081):** a launch check that says in the trace which compiler the game gets, adds `d3dcompiler_47=n,b` for a real copy anyway (it costs nothing and holds on any Wine), and warns about the two things that really do switch a game's copy off: a copy of the wrong width, and a `WINEDLLOVERRIDES` entry that says builtin.
- **A program that is not a Windows program** is now named, at the pick and at Play (0081): "made for Xbox (PE subsystem 14, x86-64), not for Windows… Pick the Windows .exe that runs the game". Wine itself never looks at the subsystem [doc]; F7 Wine already writes `process.spawn_fail` when a start fails, so no Wine patch was needed.
- **No stale-cache clean-up was built:** VKD3D-Proton stamps every cache with its own build and refuses another build's [doc].
- **Nothing here has run on the phone.** What was checked off the phone is in [What was checked](#what-was-checked).

## The claims, one by one

| # | The spec says | What the sources say | Verdict |
|---|---|---|---|
| 1 | GameNative merged PR #2607 (`2be517f`, VKD3D-Proton 3.2 in `manifest.json`) and PR #2615 (`b4854de`, wrapper-gamenative 20261212) | Both exist: `2be517fb5` of 11 Dec adds id `3.2-0`, "VKD3D 3.2", `vkd3d-proton-3.2.wcp` on GameNative's host; `b4854de66` of 12 Dec changes one line of `graphics_driver_download.json` and one bundled archive [doc] | **Right** |
| 2 | Cherry-pick both into the F7 app | `ManifestRepository` fetches `manifest.json` from GameNative's master at run time, so #2607 needs no pick [doc]. #2615 touches only `wrapper-gamenative`, whose title says Mali, PowerVR and Xclipse; all five wrappers were rebuilt on 4 Dec by #2562 [doc] | **Not needed** (#2607); **not this phone's wrapper** (#2615). Built as a choice |
| 3 | Current sessions load `gn-vkshim 202611211628` and that is the outdated wrapper | The name appears only in the Gamescope payload's settings (`GamescopePayload.VERSION = "20261121.1"` at `c1dc119`); the Vulkan wrapper is a different archive [doc] | **Wrong component.** Not built |
| 4 | VKD3D-Proton 3.2 is `16ff748b`; GE-Proton 11-18 has `v3.2-1-g91320c71` | Tag `v3.2` is `16ff748b`, 4 Dec; `91320c71` is the one commit after it ("Disable UAV compression for 007 First Light") [doc]. GE-Proton itself was not read | **Right** |
| 5 | 3.2 replaces the legacy structurizer, adds wave32 workarounds, changes per-sample shading, turns descriptor heaps on by default with `no_descriptor_heap` as the way back | `71cae091` removes the legacy structurizer; `f8c1cae8` and `9b800ba0` are wave32 workarounds for two named games; `87983f34` "Do not explicitly enable sample shading"; `de580e75` flips the descriptor heap default, and 3.2's option list has `no_descriptor_heap` where 3.1's had `descriptor_heap` [doc] | **Right** |
| 5b | 3.2 has AgilitySDK 619.5, Qualcomm workarounds and Turnip render-pass barrier work | No commit between `v3.1` and `v3.2` names Turnip, Adreno, Qualcomm or 619 in its subject [doc]; the release notes were not read | **Not found** [lead] |
| 6 | DXVK 3.2.1 exists; its `dxgi.dll` is what VKD3D-Proton shares | DXVK v3.2.1 is of 8 Dec (the source pool). VKD3D-Proton's packages hold `d3d12.dll` and `d3d12core.dll` only, so `dxgi.dll` comes from the DXVK version the container names [doc]. What 3.2.1 changed in memory budgets was not read | **Right** on the sharing; the budget claim is [lead] |
| 7 | Package ARM64EC and x86_64 `.wcp` files of both | WinlatorWCPHub publishes all four; each was downloaded, unpacked and its headers read (see section 1) [doc]. A package may not be stored in this repository | Built as a fetch with a hash check; nothing stored |
| 8 | Delete stale `vkd3d-proton.cache` files when the version changes, or old pipelines misrender | Every cache blob and the cache file's header carry `vkd3d_build`; a blob of another build is refused (`libs/vkd3d/cache.c`) [doc] | **Not needed.** Not built |
| 9 | Preset logic (`99f4e55`) exports `VKD3D_SHADER_MODEL=6_0` even at feature level 12_1 | `Container.DEFAULT_ENV_VARS` holds `VKD3D_SHADER_MODEL=6_0` at `c1dc119` and on master; no commit `99f4e55` exists in GameNative [doc] | **Right** in substance; the commit id is not GameNative's |
| 10 | 6_0 caps the reported shader model and stops games that need 6.6 | `d3d12_device_caps_shader_model_override` sets `max_shader_model` to the variable's value, up or down, after the driver's own level is worked out [doc]. That a given game then exits with code 3 is the owner's observation | **Right** [doc]; the exit is [F7, as quoted] |
| 11 | Wine uses its builtin `d3dcompiler_47.dll` unless `WINEDLLOVERRIDES` has `d3dcompiler_47=n,b` | The default load order is native first; `dlls/d3dcompiler_47/Makefile.in` builds Wine's copy with `--prefer-native`, and the loader then keeps a real copy it found (`dlls/ntdll/unix/loader.c`) [doc] | **Wrong** for this Wine. A check was built instead |
| 12 | Case-sensitive paths stop `D3DCompiler_47.dll` from being found | Wine resolves Windows file names without regard to case itself [inferred: not re-read on 14 Dec]. The app's own look into the game folder does have to ignore case, and does | **Wrong** for Wine; observed in the new check |
| 13 | Wine's builtin compiler fails modern HLSL and gives black 3D with working 2D menus | Not checked: no failing game or log was shared. Wine's compiler is vkd3d's HLSL compiler [doc]; that it lacks features Microsoft's has is known in general | [lead] |
| 14 | A program with PE subsystem 14 makes `CreateProcessW` fail silently | Wine copies the subsystem into the process record and never refuses on it (`server/mapping.c`); it refuses a processor it cannot run. F7 Wine writes `process.spawn_fail` for a failed start (the patches' own event list) [doc] | **Half right:** the silent end is real, the cause is the processor or the first missing import. Built: a check in the app |

## 1. The graphics parts

- **Where a version comes from** [doc]. Edit container › Graphics has two version pickers: **DXVK Version** (`dxwrapperConfig` key `version`) and **VKD3D Version** (`vkd3dVersion`). Each lists what is bundled, what is installed, and GameNative's manifest, greyed until fetched. The manifest is `manifest.json` on GameNative's master branch, fetched when the cached copy is a day old.
- **The four packages** (downloaded on 14 Dec, unpacked in a scratch folder, PE headers read; nothing kept in the repository):

| Package | Inside | Code | SHA-256 |
|---|---|---|---|
| `vkd3d-proton-3.2.wcp` (WinlatorWCPHub; GameNative's own `3.2-0` is on a host this session could not reach) | `d3d12.dll`, `d3d12core.dll`, 64- and 32-bit; name "3.2" | x86-64 | `402cad79…674c095` |
| `vkd3d-proton-arm64ec-3.2.wcp` | the same four; name "3.2-arm64ec" | ARM64EC (64-bit), x86 (32-bit) | `786e7a43…cc63eeb` |
| `dxvk-3.2.1.wcp` | `d3d8`, `d3d9`, `d3d10core`, `d3d11`, `dxgi`, 64- and 32-bit; name "3.2.1" | x86-64 | `1dc6c01c…b3df0e0` |
| `dxvk-arm64ec-3.2.1.wcp` | the same ten; name "3.2.1-arm64ec" | ARM64EC (64-bit), x86 (32-bit) | `bdcf677c…dd297c5` |

- **What the menu does** (patch 0080). Game's menu › Try a set-up (F7 tests) › **Graphics parts…**: four items, one per package. A tap looks for the package among the installed parts by its exact name; when it is missing it is fetched (GameNative's own entry for VKD3D 3.2 x86-64; WinlatorWCPHub's release file for the other three, installed only when its SHA-256 is the one above) and then written into this game's container. **Back to VKD3D 3.1 and DXVK 2.4.1-gplasync** undoes it.
- **ARM64EC** [inferred]. GameNative's own DXVK and VKD3D packages are x86-64 code that FEX translates (chain O15.2). An ARM64EC build runs natively inside the same process. That may save CPU time in the DirectX layer; nothing measured here says so. For GTA V Enhanced there is a known trap: the game writes x86 code into Direct3D 12's functions, which an ARM64EC build survives only with the fix VKD3D-Proton has carried since 3.1 (chain D15.28, D15.39). A 3.2 build made from the tag should have it; whether this one does is unread. The menu says so when it is set for GTA V, and the x86-64 package stays the first choice there (chain L15.9).
- **The wrapper archives** [doc]. A launch unpacks the wrapper again every time (`ALWAYS_REEXTRACT`), from the archive `graphics_driver_download.json` names, fetched once into the app's cache. So the archive set is one switch for every game, and switching back is one tap and one launch. The F7 build's list is `c1dc119`'s (all five of 27 Nov). Upstream's list at `b4854de`: four of 4 Dec, `wrapper-gamenative` of 12 Dec. The 4 Dec rebuild dropped a dependency on `libandroid.so` that "a game process cannot load on Samsung and Xiaomi devices" with a custom driver (PR #2562's text) [doc]; the 27 Nov set has run GTA V on this phone with Turnip [F7, the fork's runs], so that fault does not show here on Android 16.
- *Corrected 15 Dec 2026 ([report 24](../24-wrapper-loader-and-console/README.md)):* the 27 Nov set was never shown working in the F7 app; its driver loader fails to load inside a game on this phone, so from 1.4.4 (patch 0089) the rebuilt archives are the default and the 27 Nov set is the choice.
- **Why a choice and not a swap.** A wrapper that fails means no game starts, and the only way back would be a new APK. As a choice, the tested set stays the default and the new one is one tap, with the way back beside it. When a newer archive cannot be fetched, that launch uses the 27 Nov one and says so.

## 2. The shader model default

- **What sets it** [doc]. `Container.DEFAULT_ENV_VARS` ends in `VKD3D_SHADER_MODEL=6_0 PULSE_LATENCY_MSEC=144`. Every new container gets it as an ordinary variable; nothing marks it as a default.
- **What it does** [doc]. VKD3D-Proton works out the shader model the driver supports (6.6 on Turnip V30: the probe of 2 Dec, chain D8.27), then, if the variable is set, replaces the result with the variable's value. So `6_0` lowers 6.6 to 6.0, and `6_6` would also *raise* a driver's 6.5 to 6.6: the picker's "Not set" is the only honest "automatic".
- **Built** (patch 0080). At Play, when the container's DX Wrapper is VKD3D, the variable is exactly `6_0`, and the container asks for feature level 12_1 or 12_2 or runs VKD3D-Proton 3.1 or newer, the variable is removed from the container and from that launch, once. A notice says so and how to go back. Not for GTA V (its defaults remove the variable for Enhanced themselves). A value picked in **DirectX 12 level… › Shader model…** marks the container as settled, so a picked 6_0 stays.
- **The risk** [inferred]. A DirectX 12 game that ran at 6.0 will now be offered 6.6 and may take a different path through its shaders. If a game that worked draws wrong after this build, set 6_0 back in the picker first.

## 3. `d3dcompiler_47.dll`

- **Wine already prefers a real copy** [doc]. `get_load_order` ends in the default order (native, then builtin). For a DLL Wine has its own build of, the loader swaps a found file for Wine's build only when that build is not marked prefer-native; `d3dcompiler_47` and `d3dcompiler_43` are marked. So a Microsoft `d3dcompiler_47.dll` beside the game, or in `system32`, is the one that loads.
- **What does switch it off:**
  - a copy of the wrong width (a 32-bit DLL beside a 64-bit game): Wine cannot map it and falls back to its own [inferred from the loader's machine check];
  - `WINEDLLOVERRIDES` naming `d3dcompiler_47` as builtin (`=b`) or off (`=`);
  - a copy placed in `system32` and later overwritten: GameNative copies its Wine package's DLLs into a new prefix (report 16, UD6), so **beside the game is the safe place** [inferred].
- **Built** (patch 0081). At Play the app finds the container's program, reads its PE header, and looks for `d3dcompiler_47.dll` in any letter case beside it and in the system folder of the program's width. One trace line, `F7 program`, says what was found. A real copy of the right width gets `d3dcompiler_47=n,b` added to that launch's `WINEDLLOVERRIDES` unless an entry already names the DLL; a wrong-width copy or a builtin-only entry gets a notice.
- **Licence.** Nothing of Microsoft's is fetched, bundled or stored. The owner places their own copy.

## 4. A program that is not a Windows program

- **What Wine does** [doc]. `server/mapping.c` reads `Subsystem` into the image record; the only later use is to decide whether a console is needed. A processor Wine cannot run is refused when the process is created. So a console game's program either fails at creation (a PowerPC Xbox 360 program) or starts and dies at its first import (an x86-64 program with subsystem 14): either way a few seconds, no window, and Gamescope closes with status 0.
- **Built** (patch 0081):
  - **At the pick** (game's menu › Run Installer / Setup.exe… › Pick a program…): a `.exe` that is no PE file, has a subsystem other than Windows' two (2 window, 3 console), or is for a processor other than x86, x86-64 and Arm64, gets the dialog title **"X is not a Windows program"** and one sentence saying what it is ("made for Xbox (PE subsystem 14, x86-64)", "an Xbox 360 program (XEX)") and what to pick instead.
  - **At Play:** the same sentence as a notice, and `WARN` in the `F7 program` trace line. The launch is not stopped: the check may be wrong about a file it has never seen, and a notice costs nothing.
- **In the Wine log** nothing was added: `process.spawn_fail` (app, command line, error) is already written by F7 Wine when a program cannot be created.

## What was left out, and why

| Asked for | Why not |
|---|---|
| Cherry-picking `2be517f` | The app reads the manifest from GameNative's master; the pick would change a bundled file only debug builds read |
| Swapping the wrapper archives for everyone | A failed wrapper stops every game; built as a choice with the tested set as default |
| A newer `gn-vkshim` | It is the Gamescope payload. Four upstream bumps since `c1dc119` came with app code (upscaling, Android 17 fixes, "lower CPU and GPU usage" on 13 Dec, PR #2613); that is a move of the fork's base, a job of its own [lead] |
| The exact builds `v3.2-1-g91320c71` and `v3.2.1-8-g167f9de1` | Those are GE-Proton's builds, one and eight commits past the tags; no Android package of them exists. The menu installs the tagged releases |
| Deleting `vkd3d-proton.cache` on a version change | VKD3D-Proton refuses another build's cache itself |
| Storing a `.wcp` or any DLL in the repository | The repository's rule: no binaries. The packages are fetched on the phone, three of them against a SHA-256 |
| Blocking the launch of a non-Windows program | A notice instead: see section 4 |
| Whatever stood after the spec's cut-off (the rest of Part 1.2, Parts 2 to 4, the verification list) | Not received |

## What was checked

Off the phone, on 14 Dec:

| Check | Result |
|---|---|
| Every claim of the spec at its source (the table above; [sources.md](sources.md)) | Done; what was not read is listed at the end of sources.md |
| The four packages: download, SHA-256, unpack, DLL headers | Done (section 1) |
| Patches 0001–0081 apply in order on GameNative `c1dc119` (`git am`) | Pass |
| The app's Kotlin and Java compile with 0080 and 0081 (Gradle, the modern flavour the F7 build uses) | Pass |
| `F7GraphicsRulesTest` (7 tests: the parts and their hashes, the installed-part lookup, the ARM64EC refusal, the wrapper archive names, the switch merge, version reading, the shader model rule) | Pass, compiled and run alone with the same Kotlin compiler: Gradle's test task could not fetch its test libraries (Maven answered 429). The build workflow runs it |
| `F7PeRulesTest` (7 tests on made-up PE headers: Windows programs, subsystem 14, an Arm 32-bit program, non-PE files, the compiler copy's width, Wine's own DLL told from a real one, the override reading) | Pass, the same way. It found one slip before any build: "builtin" read as an order with native in it |
| The build workflow, tests only (run 49420672189 on GitHub, 14 Dec): the 81 patches applied on `c1dc119` and the app's unit tests, both new classes included | Pass |
| The kit's tests and the chain's checks | Pass |

Not checked:

- **Anything on the phone.** No APK was built with these patches: a build replaces the APK on `refs/builds/gamenative-f7`, where the build of patches 0001–0079 of 14 Dec waits, so it is the owner's call.
- That GameNative's server holds `wrapper-20261204.tzst` and its four siblings under the names upstream's list gives (the host is outside this session's network). If one is missing, that launch says so and uses the 27 Nov archive.
- GameNative's own `vkd3d-proton-3.2.wcp` (the same host). The menu installs it through GameNative's own installer.
- The menus themselves: dialogs cannot be run off the phone.

## On the phone

1. Install the new F7 APK over the old one. Nothing changes until a menu item is tapped, except the shader model default (step 2).
2. **A DirectX 12 game that stopped at start** (not GTA V): press Play once. If the container still had the default, a notice says "DirectX 12: this game's container still said shader model 6.0…". Check: game's menu › Try a set-up (F7 tests) › **DirectX 12 level…** now reads "shader model not set".
3. **VKD3D-Proton 3.2:** game's menu › Try a set-up (F7 tests) › **Graphics parts…** › *VKD3D-Proton 3.2 · x86-64 code*. Needs the internet once. Play. Back: **Back to VKD3D 3.1 and DXVK 2.4.1-gplasync**.
4. **DXVK 3.2.1:** the same menu › *DXVK 3.2.1 · x86-64 code*. One change per cool session, as for every A/B.
5. **The ARM64EC builds:** only after the x86-64 ones ran, one at a time.
6. **The newer wrapper archives:** the same menu › **Wrapper archives, for every game…** › *GameNative's newest*. Play one game. No picture or a stop at start: set it back to *As tested*.
7. **A game with black 3D and working menus:** put a 64-bit Windows 10 or 11 `d3dcompiler_47.dll` beside the game's `.exe` (not in `system32`), Play, and read the `F7 program` line of `launch-trace.txt`: it should say "used first".
8. **A console game's port:** game's menu › Run Installer / Setup.exe… › Pick a program…, pick the console program: the dialog should say "is not a Windows program". Pick the runner's `.exe` instead.
9. Send `launch-trace.txt` (or Export AI Diagnostics) after any of these: the `F7 graphics` and `F7 program` lines say what the launch really used.
