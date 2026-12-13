# Installer mode and session diagnostics, 13 December 2026, staged for the chain

GameNative F7 patches 0065 and 0066 and F7 Wine patch 0015, written for the owner's `setup.exe` in `Download/gt`. Prefix `IM`. Nothing here has run on the phone; the phone lines are the owner's report of a run whose logs are not in the repository.

## Data

| ID | Data | Label | Source | Belongs to |
|---|---|---|---|---|
| IMD1 | In the F7 app (GameNative 1.4.1 base, F7 Wine 7014), `D:\gt\setup.exe`, a 32-bit Inno Setup loader, showed a message box reading "Hile not fpund." about 240 ms after it started and never started `%TEMP%\is-XXXXX.tmp\setup.tmp`; the launch's environment held 18 `BOX64_*` variables and no `FEX_*` one | [F7] (the owner's report of the launch trace and event log, 13 Dec; the files were not shared) | the request of 13 Dec, recorded in [kit/gamenative/README.md](../../kit/gamenative/README.md), "Installer mode" | link 13, link 16; new |
| IMD2 | "Hile not fpund." differs from "File not found." in two bytes: 0x46 to 0x48 and 0x6F to 0x70, each the low byte of an 8-byte block (offsets 0 and 8) rounded up to the next multiple of 8 or 16, as a 64-bit integer rounded to a 53-bit mantissa would be | [inferred] from IMD1's text | the same section | link 13 |
| IMD3 | GameNative's FEXCore presets Intermediate (the default), Performance, Extreme and Denuvo set `X87ReducedPrecision` to 1; Stability and Compatibility set 0. GameNative runs GOG's pre-install steps (Inno Setup installers) on the Stability preset. It moves the preset's options out of the environment into `<container>/.fex-emu/Config.json` (`FEXCoreManager.takeAppConfigOptions`), where `SMCChecks` is not one of them | [doc] GameNative `c1dc119`: `FEXCorePresetManager`, `FEXCoreManager`, `XServerScreen.chainPreInstallSteps` | the same section | link 13, link 17; adds to the FEX preset lines |
| IMD4 | Every container's Z: is the app's Linux root (imagefs), which has no `/storage`; D: is Download. A path such as `Z:\storage\emulated\0\Download\…` does not exist in GameNative | [doc] GameNative `WineUtils.createDosdevicesSymlinks`, `Container.DEFAULT_DRIVES` | the same section | link 16 |
| IMD5 | `libgnoverlay.so` is a prebuilt file in GameNative's tree (`app/src/main/jniLibs/arm64-v8a`); its source (`app/src/main/cpp/gnoverlay`) rewrites path calls and copies a lower file up when it is first opened for writing; it does not hook `read` or `write`. With `GN_OVERLAY_DEBUG=1` it logs copy-ups, unlinks, renames and failures to `GN_OVERLAY_LOG` | [doc] GameNative `c1dc119`, `gnoverlay_core.c`, `gnoverlay_hooks.c` | the same section | link 16 |
| IMD6 | The F7 app's 30-second `F7 perf` loop ended only when the next session started (`F7Session.perfLoop` ran `while (session == mine)`, and only `start()` changed `session`), so it wrote lines after `session end` | [doc] kit patches 0028–0064 as applied | the same section | link 16 |
| IMD7 | Patches 0065 (installer mode: a game's menu › Run Installer / Setup.exe…) and 0066 (a session folder per launch, `ai-summary.md`, Export AI Diagnostics…) apply on `c1dc119` after 0001–0064; their 25 unit tests pass with Kotlin 2.0.21 on a desktop | [doc] | the same section, "Checked here" | link 16; build state: built, not run |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|
| IML1 | The garbled text is most likely FEX's reduced x87 precision acting on a Delphi memory copy that moves 8 bytes at a time through the x87 unit (`fild qword` / `fistp qword`); the same corruption would break any path or file name the loader copies, which explains a "file not found" with nothing missing. Unconfirmed until a run with `FEX_X87REDUCEDPRECISION=0` | IMD1, IMD2, IMD3 | link 13 |
| IML2 | Setting the option in the environment is the reliable place: the environment is FEX's last configuration layer, and every child of the setup inherits it, whatever its file name; a per-program AppConfig file would miss `setup.tmp` and the unpackers | IMD3; `expert/fex/09` on the layer order | link 13, link 17 |

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|
| IMO1 | Whether `setup.exe` runs with full x87 precision | The F7 app with 0065: the game's menu › Run Installer / Setup.exe… › pick it › Arm › Play; then the session's `ai-summary.md` | The owner, the APK signed | IML1. **Expect:** the wizard appears and `setup.tmp` starts, because the two wrong bytes fit the rounding exactly; a second cause (a path or drive fault) would show as `file.miss` lines |
| IMO2 | Whether code checks before every run (`FEX_SMCCHECKS=full`) are needed, and what they cost | The same install twice, the option on and off, comparing the strip's MB/s | A working install | The default of the switch. **Expect:** `mtrack` is enough and clearly faster; `full` slowed nothing measurable in the one launcher run that tried it (ERD18), but that was not an unpacker |
| IMO3 | Whether the overlay library adds any cost to an install to E: | `overlay-shim.log` and the upper layer's size at the start and the end, both in the session folder | An installer session | Whether anything more is needed there. **Expect:** no copy-up of game data, as E: and TEMP are outside the prefix |
