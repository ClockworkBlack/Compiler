# Report 16: playing from a USB drive, the .NET start crash, the full storage and the switcher for every game (14 December 2026)

Two requests of 14 December. A task spec, written from that day's runs on F7 Wine 7029 and the GameNative F7 app: .NET 8 programs that end at start, games on a USB drive that run as installer sessions, a copy that filled the phone's storage, DirectX 12 settings, and one odd log figure. And one line: "Enable setup switcher for All Games". This report checks each claim at its source, says what was built, and what was left out and why.

Labels as everywhere: [F7] this phone's own logs (here: the lines the owner quoted in the spec; the logs themselves were not shared), [doc] source code read on 14 Dec, [inferred], [lead]. Where each was read: [sources.md](sources.md). Staged for the chain: [chain-inbox/2026-12-14-usb-gameplay-icu](../../chain-inbox/2026-12-14-usb-gameplay-icu/README.md).

## The result first

- **The .NET crash is real, and the spec's cause is right.** Wine's `icu.dll` is only a list of forwards to ICU 68, and no GameNative or F7 Wine package up to 7029 has ICU 68. .NET takes a loadable `icu.dll` for a working ICU and aborts (exit code 3) at the first forward that fails; with no `icu.dll` it uses Windows' own tables and starts [doc]. **Three fixes, any one of which is enough:** F7 Wine **7030** carries the ICU 68 libraries; Wine patch **0026** keeps `icu.dll` from loading while they are missing; the app (patch **0079**) links them in before a launch, or sets `DOTNET_SYSTEM_GLOBALIZATION_USENLS=1` on an older Wine.
- **The installer misrouting is real.** The game's menu › Run Installer / Setup.exe… › Pick a program… armed any program as a setup, whatever its own classifier said. **Fixed (patch 0078):** a program that is not a setup gets **Play it where it is**, a normal game session; **Run as a setup** is its own button.
- **The full storage is real.** Add custom game copied without looking at the free space. **Fixed (patch 0078):** the folder is measured first and the copy starts only if its size plus 10 GB is free; **Play where it is (nothing copied)** is offered in the dialog and again when a copy is refused; a running copy stops under 2 GB free; **Settings › Debug › F7 storage clean-up** lists and deletes unfinished copies. This overturns report 15's verdict on storage ("Already there. Nothing built").
- **The DirectX 12 settings were half there.** The feature level picker and Max Device Memory already existed; a shader model picker did not. **Built (patch 0077):** **DirectX 12 level…** in the switcher, with both as separate settings and the spec's values as one profile.
- **The log figure is not a bug.** `"size_mb":2097152` is 2 TiB, and that is what CoreCLR really reserves [doc]. The line now also carries `size_bytes`, `reserve` and `sec`, so it explains itself.
- **The switcher is on every game (patch 0077):** any game's menu › **Try a set-up (F7 tests)**.
- **Child process tracking was already there.** Nothing built.
- **Both are built (14 Dec), and nothing has run on the phone.** F7 Wine **7030** (run 167, prerelease `f7-proton-11.0-2-arm64ec-7030-run167`: `proton-11.0-2-arm64ec-7030.wcp`, 118,608,562 bytes, SHA-256 `a8035b98a6243b824504fbaa8b821214db5551143b5607d69f03d446a82bf16e`) and the GameNative F7 app with patches 0001–0079 (run 98: `GameNative-F7-ff2809e-app-modern-release.apk`, 168,879,059 bytes, SHA-256 `c3ab4daabdb5563430162dc448d7877d6a971a699a2853b022d663428047c4c0`, on `refs/builds/gamenative-f7` in two parts). What was checked off the phone is in [What was checked](#what-was-checked).

## The claims, one by one

| # | The spec says | What the sources say | Verdict |
|---|---|---|---|
| 1 | .NET 8 x86_64 programs abort because `icu.dll` forwards to `icuuc68.dll`, which is missing | Wine's `dlls/icu/icu.spec` at the F7 base: 564 forwards to `icuuc68`, 461 to `icuin68`, no code [doc]. Valve's Proton ships the ICU 68.2 libraries apart from Wine and its launcher script links them into each prefix [doc]; GameNative starts Wine without that script, and its packages have no ICU [doc]. .NET 8 opens `icu.dll` in the system directory first and calls `abort()` when a symbol is missing; `abort` ends a Windows program with code 3 [doc] | **Right.** Built, three ways |
| 1b | Fallback: do not ship a forwarder without its targets | Deleting the file from the package would not help a prefix that already has it; GameNative copies every file of the package's DLL folders into a new prefix and reuses an old one [doc] | Built as a loader rule (0026), which also covers every existing prefix |
| 2 | Non-setup programs on USB are forced into installer mode, with its FEX file, no arguments, no pad, detach and a stop at low battery | The menu's pick armed the container for whatever was picked; the classifier's "not a setup program" was only shown as a warning (the fork's patches 0065–0074, read) [doc] | **Right.** Built: 0078 |
| 3 | Add custom game copies 150+ GB to `/data` with no check | True for the modern flavour, which the F7 build is: `CustomGameImporter` copies file by file with no free-space check; a failed copy kept its partial folder [doc]. The legacy flavour never copies [doc] | **Right.** Built: 0078 |
| 4 | Expose `VKD3D_SHADER_MODEL` and the feature level separately; 6_6 with 12_1; 12_2 crashes on Turnip; device memory 4096 MB; fifo; cap 30 or 40 | Edit container › Graphics already has **VKD3D Feature Level** (default 12_1) and **Max Device Memory**; the shader model is a container variable with default 6_0 and no picker [doc]. Turnip has no ray tracing, which 12_2 claims (chain C15.3) | Half there. Built: the shader model picker and the profile (0077) |
| 5 | `section.anon` logged `size_mb` 2,097,152 for a .NET heap: check the unit | The log divides bytes by 1,048,576, correctly [doc]. CoreCLR's executable allocator reserves `2048ULL*1024*1024*1024` bytes, 2 TiB, with `SEC_RESERVE` [doc] | **Not a bug.** The line gained three fields |
| 6 | Emit `dll.forward_fail` from `find_forwarded_export` | Wine only printed an `ERR`, which GameNative's `WINEDEBUG=-all` hides in most runs | Built: 0026, at both places the function gives up |
| 7 | Track the child game process | The session's top process is Wine's `explorer` with `winhandler`; the session ends only when no Windows process that is not a helper remains, and the run log follows the busiest non-helper process [doc] | Already there. Nothing built |
| 8 | `process.env` should list `WRAPPER_VMEM_MAX_SIZE`, `VKD3D_FEATURE_LEVEL`, `VKD3D_CONFIG`, `WINEDLLOVERRIDES`, `DOTNET_SYSTEM_GLOBALIZATION_USENLS` | 7029's list had the first and third; the others were missing [doc] | Built: 0026 adds the rest |

## 1. The .NET crash

- **What the phone showed** [F7, as quoted by the owner]: on `proton-11.0-2-arm64ec-7029`, a self-contained .NET 8 program ended after 2.05 s with exit code 3 and `err:module:find_forwarded_export module not found for forward 'icuuc68.u_charsToUChars_68' used by L"C:\\windows\\system32\\icu.dll"`.
- **Why .NET ends** [doc]. .NET 5 and later use ICU on Windows when they can load it. `pal_icushim.c` (v8.0.11) calls `LoadLibraryExW(L"icu.dll", NULL, LOAD_LIBRARY_SEARCH_SYSTEM32)`, then looks every function up; one missing symbol is `fprintf(stderr, "Cannot get symbol …"); abort();`. When the library does not load at all, `LoadICU` fails quietly and `GlobalizationMode` falls back to NLS, the tables Windows always had, which Wine implements. So a half-present ICU is worse than none.
- **Why Proton does not show it** [doc]. Proton's build unpacks `icu-6.8.2-x86_64.tar.xz` and `icu-6.8.2-x86.tar.xz` into `lib/wine/icu/`, and its `proton` script links `icuuc68.dll`, `icuin68.dll` and `icudt68.dll` into `system32` and `syswow64` at every start. GameNative builds the same Wine and starts it directly, so the forwarder arrives alone.
- **Fix A, the package (7030).** The build workflow fetches those two archives from `ValveSoftware/Proton` at a pinned commit, checks each against a SHA-256 written in the workflow, checks each library's machine type, and puts the 64-bit three into `lib/wine/aarch64-windows/` and the 32-bit three into `lib/wine/i386-windows/`. GameNative copies every file of those two folders into a new prefix's `system32` and `syswow64` [doc], so they land beside `icu.dll` with no change to the app. ICU's licence goes into the package. Nothing is stored in this repository.
- **Fix B, the loader (patch 0026).** While `icuuc68.dll` or `icuin68.dll` is missing beside it, loading Wine's own `icu.dll` from `system32` or `syswow64` answers "not found", and one `dll.icu_hidden` line says so. .NET then takes its NLS path. A program that brings its own ICU is untouched (only the builtin in the system directory is treated so); `WINE_F7_ICU=keep` turns the rule off.
- **Fix C, the app (patch 0079).** For any Wine the container uses, before the launch: link the libraries in when a package has them, else set `DOTNET_SYSTEM_GLOBALIZATION_USENLS=1`, unless the owner typed that variable. This is what makes a .NET game start today on 7029, or on GameNative's own Wine.
- **An existing prefix.** A container made on 7029 already holds `icu.dll` without its targets, and GameNative does not copy the package's DLLs again once a prefix exists [doc]. Fix B covers it without a rebuild; fix C links the libraries in from the 7030 package.
- **NLS against ICU** [inferred]. With NLS, culture data (sorting, dates, number formats) comes from Wine's tables, not ICU's. A game is most unlikely to care; one that does (a text-heavy tool, a launcher that sorts by culture) gets ICU on 7030.

## 2. A game on a drive that ran as a setup

- **The cause** [doc]. The fork's patch 0065 made **Run Installer / Setup.exe…** arm the container with the picked program; 0069 let that program sit on a USB drive. The classifier (`F7InstallerRules`) already said "not a setup program, machine 0x8664, 156 MB", but that was a warning on the same button. Everything the spec lists follows from installer mode being on: the strict FEX file (Multiblock 0, TSO on), no launch arguments, the pad off, `WINE_F7_DETACH`, and the pause at a low battery.
- **Built** (patch 0078). A program with no installer marker and no setup-like name is not armed. The dialog reads **"X is not a setup program"** with **Play it where it is** and **Run as a setup**.
  - *Play it where it is*, custom game: the container gets a drive letter for the program's game folder, the program becomes its start program, and installer mode is taken off. Play is then an ordinary session.
  - *Play it where it is*, a Steam, GOG, Epic or Amazon game: those sessions start their own game, so the program's folder is added to the library as a custom game of its own (in place, nothing copied), and the first game stays as it is.
  - A container an older build armed with a non-setup is disarmed at the next Play, with a line in the trace.
- **The game folder** is the program's folder, or its parent when the program sits in a `bin`, `Binaries`, `x64` or similar sub-folder, and never a drive's top folder. A unit test caught the first version returning the whole drive for `/mnt/media_rw/<volume>/bin/game.exe`; fixed before the patch was written.
- **The low-battery stop** belonged to installer mode alone (patch 0071). A game session never had it; the new pre-start line reports the battery as a notice.

## 3. The copy that filled the storage

- **The cause** [doc]. In the modern flavour **Add custom game** hands the picked folder to `CustomGameImporter`, which copies it into `CustomGames/` in the app's own storage. Nothing compared the folder's size with the free space, and a failed copy left its partial folder behind.
- **Built** (patch 0078):
  - **A second storage mode in the dialog**, **Play where it is (nothing copied)**. It needs All files access, which the installer mode already asks for.
  - **A gate before a copy.** The folder is measured through the picker's own listing; the copy starts only when free space is at least the folder plus 10 GB (the spec's figure). When it is not, nothing is written, and the dialog gives both numbers and offers **Play where it is**.
  - **A stop while copying**, under 2 GB free, checked every 256 MB: a second line of defence when something else fills the storage meanwhile.
  - **No strays.** A failed copy removes its folder; a failed *move* keeps it, because its source files are already deleted; each copy carries `.f7-import-unfinished` until it is whole.
  - **Settings › Debug › F7 storage clean-up**: the folders directly under `CustomGames/`, `files/installed_games/` and `files/installer_tmp/`, each with its size and what it is. Unfinished copies and setup leftovers come ticked; a game the library uses never does. It deletes only real folders directly under those roots.
  - **At Play**, the pre-start line warns under 5 GB free and names the clean-up.
- **Where the build differs from the spec.** The spec asks for a clean-up *dialog* before launch; it is a notice, because a dialog between Play and the game would also meet every launch of a phone that is simply full of games. And the storage-mode switch is in Add custom game, not in Edit container: changing a copied 150 GB game to in-place means moving it back out, which is a file manager's job (add it again with **Play where it is**, then delete the copy in the clean-up).
- **Speed from a drive** is unmeasured here. Report 15, section 1: reads and writes pass straight through FUSE since Android 12 [doc], opening and listing do not [inferred]. Expect longer loads than from the app's storage, not a lower frame rate.

## 4. DirectX 12: shader model and feature level

- **What existed** [doc]: Edit container › Graphics › **VKD3D Feature Level** (default 12_1), **Max Device Memory**, **Present Modes**; `VKD3D_SHADER_MODEL` only as a container variable, 6_0 for a new container.
- **Built** (patch 0077): **Try a set-up (F7 tests)** › **DirectX 12 level…** with **Shader model…**, **Feature level…**, the one-tap **DirectX 12 profile** (6_6, 12_1, 4096 MB, fifo, cap 30) and **What the next Play gets**.
- **Against the chain.** C15.3 says: Feature Level 12_0 for GTA V Enhanced, never 12_1 or 12_2, because 12_1 claims rasterizer-ordered views and 12_2 ray tracing, and Turnip has neither. That stands for Enhanced, whose probe passed at 12_0 (chain D8.27), so the new item is not shown for GTA V. The owner's report of 14 Dec, that another DirectX 12 game needed 12_1 and that 12_2 crashed, is new data for *that* game: a game that refuses to start under 12_1 gets 12_1 and may draw wrongly where it uses what Turnip lacks [inferred]. The picker says so on the 12_1 and 12_2 lines. Which game it was, and its log, were not shared; staged as a [lead].
- **`TU_DEBUG=noconform`, fifo and the cap.** Nothing new was needed: a new container's variables already hold `TU_DEBUG=noconform` [doc], the present mode is a container setting, and the cap is the FPS limiter (chain C14.5, L17.3). `process.env` shows what reached the game.

## 5. The 2 TiB section

- `f7diag`'s `section.anon` wrote `size / 1048576` as `size_mb`: correct. 2,097,152 MB is 2 TiB.
- CoreCLR maps its code twice, once writable and once executable (its W^X scheme). For that it creates one section of `MaxDoubleMappedSize = 2048ULL*1024*1024*1024` bytes with `PAGE_EXECUTE_READWRITE | SEC_RESERVE` [doc]: address room, not memory. Only what it commits later is real.
- The line now reads `size_mb`, `size_bytes`, `reserve` (1 for a reservation) and `sec` (the raw flags), so the next reader need not ask.

## 6. The switcher on every game

- **Before**: the entry was in the Steam screen's menu and only for GTA V's two app IDs. **Now** (patch 0077): in the menu every game shares, as **Try a set-up (F7 tests)**.
- **What another game gets**: everything that does not read GTA V's own files. The table is in [`kit/gamenative/README.md`](../../kit/gamenative/README.md), patch 0077. Set-ups A–F are GTA V's (they also set the driver, the DirectX layer and the Steam route); another game gets W1–W4, which change only the Wine build and the display server.
- **A rule, tested**: `F7Scope` decides per item, and its tests pin that GTA V's own menu is unchanged.
- **Honest limits.** The tests were made and (some) tried on GTA V. On another game each is an arm to try, not a known gain; the profiles leave another game's Wine, driver and DirectX level alone for that reason.

## Inferences, and what would overturn them

1. **A .NET game starts once `icu.dll` is whole or hidden** [inferred from .NET's source]. Overturned by a 7030 run that still ends with code 3; the event log's `dll.forward_fail` or `dll.icu_hidden` would then say what else is missing.
2. **The ICU libraries Valve ships load under GameNative's Wine** [inferred]: same Wine family, same DLL names, plain PE files; their machine types are checked at build. Not run. If they fail to load, the loader rule still hides `icu.dll` and .NET takes NLS.
3. **12_1 is right for the owner's game and wrong for Enhanced** [inferred]: two different programs. Overturned by Enhanced refusing 12_0 in a later build, or by the other game drawing wrongly at 12_1.
4. **Playing from a drive costs load time, not frame rate** [inferred]. Unmeasured.

## What to do on the phone, in order

Nothing here jumps STATE.md's queue. Each numbered step stands alone.

1. **Install** the new GameNative F7 APK over the installed one (same key, so the containers stay), and F7 Wine 7030: GameNative F7 › Settings › Emulation › Wine/Proton Manager › Import .wcp Package.
2. **The .NET game.** Its menu › Edit container › General › Wine Version: the 7030 package, then Play. Expected: it starts. Then its menu › **Export AI Diagnostics…**: no `dll.forward_fail` line, and the trace's **F7 icu** line says what the app found. (On 7029 it should start as well, with the trace saying it set `DOTNET_SYSTEM_GLOBALIZATION_USENLS=1`.)
3. **A game on the USB drive.** Library › **+** › Add custom game › **Play where it is (nothing copied)**, pick its folder, Play. Expected: the pad works, the arguments in Edit container › General › Exec Arguments reach the game, and the session log has no `WINE_F7_INSTALLER`, `WINE_F7_DETACH` or `WINE_F7_RESUME`.
4. **The gate.** Add custom game › **Continue** with a folder larger than the free space less 10 GB. Expected: **Not copied: too little free space**, and nothing new under the app's storage.
5. **The clean-up.** Settings › Debug › **F7 storage clean-up**: the half-made copy of 14 Dec should be listed with its size. It was made before this build, so it has no unfinished-copy marker: it comes ticked as "no game program in it; not in the library" only if the game's program had not been copied yet, and otherwise shows as "a game in the library", which you tick yourself (the app asks once more before deleting such a folder). Delete it there.
6. **DirectX 12.** The game's menu › Try a set-up (F7 tests) › DirectX 12 level… › **DirectX 12 profile**, Play, export. Expected in `process.env`: `VKD3D_SHADER_MODEL` 6_6, `VKD3D_FEATURE_LEVEL` 12_1, `WRAPPER_VMEM_MAX_SIZE` 4096, `TU_DEBUG` with `noconform`, present mode fifo.

## What was checked

| Check | Result |
|---|---|
| All 26 Wine patches apply to `a23e5548d1`; all 79 app patches to `c1dc119` | pass |
| Wine patch 0026: `loader.c`, `f7diag.c`, `sync.c`, syntax check with clang 18 for x86_64, i686 and aarch64 Windows targets | pass |
| The app at patch 0079: `:app:compileModernDebugKotlin` and `:app:compileModernDebugJavaWithJavac` | pass |
| The three new rule files and their 22 tests, compiled with Kotlin 2.1.21 and run with JUnit | pass |
| The kit's tests (228, four new for the ICU findings of `f7 winediag analyze`) | pass |
| GameNative's own unit-test task | not run on the desk (the Maven mirror refused one test library, HTTP 429); **passed in the workflow** (run 98), the 22 new tests among them |
| The Wine build with the workflow's toolchain (run 167) | pass: the six ICU 68 libraries are in the `.wcp`, both `icu.dll` files forward only to `icuuc68` and `icuin68`, and both `ntdll.dll` and `kernelbase.dll` files hold the new events and fields |
| The APK (run 98) | built and signed with the repository's keystore; the workflow's side-by-side install check on an emulator passed |
| Anything on the phone | **not run** |

## Files

- [sources.md](sources.md): every outside source, with its commit and file.
- `kit/wine/patches/0026-…patch`; `.github/workflows/f7-proton-wine.yml` (the ICU step, `icu_ref`).
- `kit/gamenative/patches/0077-…patch`, `0078-…patch`, `0079-…patch`; `.github/workflows/gamenative-f7.yml` (three test classes).
- `kit/f7kit/winediag.py` and `kit/tests/test_winediag.py`: `f7 winediag analyze` names a failed forward, on a 7029 log too, and says what to do.
