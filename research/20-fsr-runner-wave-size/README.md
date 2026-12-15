# 20. The FSR runner's two stops: missing FidelityFX DLLs (error 126) and WaveSize 32

15 Dec 2026. A follow-up spec pasted on 15 Dec ("Combined Follow-Up (`5gsr` Verified)") sent the missing second part of report 19's task. It quoted run `5gsr`, which is not in the repository, so its lines enter here as [report]. The spec's acceptance list was cut off at its third item. The answers are GameNative F7 patch 0085 ([kit/gamenative/README.md](../../kit/gamenative/README.md)) and VKD3D-Proton 3.2 with `relax_wave_size` ([kit/vkd3d/README.md](../../kit/vkd3d/README.md)). **Nothing here has run on the phone.**

## 1. Result first

- **Error 126 is a missing file, not a broken game.** At +32.3 s `vodka.exe` could not load `amd_fidelityfx_upscaler_dx12.dll` or `amd_fidelityfx_framegeneration_dx12.dll` from `A:\vodka-linux-amd-main\` [report]. That came right after `LARP_FSR_PATH` was changed from `A:\vodka-legacy-vodka-patch\fsr` to `A:\vodka-linux-amd-main\fsr` [report]. Windows' error 126 means the module, or a DLL it imports, was not found [doc]. So the new folder most likely lacks the DLLs that the old one had [inferred].
- **Patch 0085 copies your own FidelityFX DLLs into place on every start.** It searches the game's drive for them (x86-64 and not empty) and copies them into the program's folder and into `LARP_FSR_PATH`, with their companions. It writes `F7 fsr: staged N FidelityFX/runtime DLLs into <folder> and <fsr folder>` in the launch trace. If no copy is on the drive, a notice says so.
- **AMD's DLLs are not shipped in the APK.** They are binaries, and the repository is public and holds none. The split upscaler and frame-generation DLLs come from FidelityFX SDK 2.x; SDK 1.1.4, which the spec named, ships one combined `amd_fidelityfx_dx12.dll` [doc]. Keep a copy anywhere on the game's drive and patch 0085 finds it.
- **The WaveSize 32 stop can now be passed, at a risk.** VKD3D-Proton 3.2 refuses a shader that asks for 32-wide waves on a GPU that runs only 64. The F7 build's `relax_wave_size`, on by default, warns and runs it at 64 instead [doc: our patch]. A shader written for 32 lanes can then give wrong results, such as a wrong picture or wrong frame-generation output, instead of a crash [inferred]. Opt out with `VKD3D_CONFIG=no_relax_wave_size`, or per game in Graphics parts. This overrules report 19's "cannot be fixed on this phone": the stop is now passed, but correctness is not proven.
- **Existing containers get the new `d3d12core.dll` without a wipe.** On VKD3D 3.2, every start copies the F7 build over `d3d12.dll` and `d3d12core.dll` in the container's upper layer, by SHA-256. It writes `F7 vkd3d: synced d3d12core.dll (<bytes> B, relax_wave_size=default_on)`.
- **The app now says 1.4.2.** Its code is still GameNative `c1dc119` (1.4.1's) plus the 85 F7 patches; only the number changed, as the spec asked. It is signed with the same key, so it installs over the earlier F7 build.

## 2. The claims, one by one

| Claim in the spec | What the sources say | Verdict |
|---|---|---|
| Gamescope driver isolation, the 2,453 MB memory clamp and the linker64 clean-up passed in `5gsr`; the pipeline cache moved from Mesa 26.2.3 to Banners-AIO v27.0.0 | Only quoted. Patch 0084 reports the driver and carries the memory figure to DXGI; it does not isolate anything | **Reported, not checked here** |
| Error 126 for the two FidelityFX DLLs after the `LARP_FSR_PATH` change | Error 126 is `ERROR_MOD_NOT_FOUND`: the DLL or one of its imports is missing [doc] | **Most likely a missing file** [inferred]; patch 0085's f7diag line now names which one |
| Bundle AMD-signed DLLs from FidelityFX SDK 1.1.4 | SDK 1.1.x ships one `amd_fidelityfx_dx12.dll`; the split names are SDK 2.x [doc]. No binaries go into the repository (CLAUDE.md) | **Not done**: only the owner's own copies are staged |
| 17 × "Required WaveSize range [32, 32], but supported range is [64, 64]", then 0xc0000005 at `ntdll.dll+0xdb3d8` | VKD3D-Proton 3.2 `d3d12_device_validate_shader_meta` refuses the pipeline (report 19, GSD5); the runner then used a pipeline it never got [inferred] | **Passed by `relax_wave_size`**, at the risk above |
| The overlay's upper layer kept the unpatched `d3d12core.dll` | GameNative copies the DLLs only when the picked name changes (report 19, GSD7). The F7 build keeps GameNative's name `3.2-0` in the container, so only a copy by content can reach it | **Confirmed**; patch 0085 copies by SHA-256 on every start |
| Remove `00000000-0000-0000-0000-000000000000.dmp` under `LARP_DATA_DIR/*/temp/` | A crash dump of an earlier run | **Done** on every start (trace line `F7 larp`) |
| Check that msvcp140, vcruntime140, vcruntime140_1, concrt140 and d3dcompiler_47 are 64-bit in system32 | A 32-bit copy in the overlay's upper layer hides a good 64-bit one below it | **Done**: a 32-bit upper copy is removed when the lower copy is 64-bit; a missing one is named, not fetched |

## 3. What to do on the phone

1. Install the new GameNative F7 APK over the old one. The game's menu › **Try a set-up (F7 tests)** keeps every earlier item.
2. Put the runner's FidelityFX DLLs somewhere on the game's drive (A:), for example in the old `vodka-legacy-vodka-patch\fsr` folder, which is where they were before.
3. Start the game once. In the launch trace (`launch-trace.txt` in the launch's evidence folder) look for three lines:
   - `F7 fsr: staged …`;
   - `F7 vkd3d: synced d3d12core.dll (… B, relax_wave_size=default_on)`;
   - `F7 fsr runtimes: …`.
4. If the picture or frame generation looks wrong, first turn off the game's FSR frame generation. Then try VKD3D-Proton's own refusal: the game's menu › Try a set-up (F7 tests) › Graphics parts… › **relax_wave_size on VKD3D 3.2 for this game** (tap to switch it off).
5. The VKD3D part is fetched once on the first start (about 2 MB). The phone needs internet for that start.

## 4. Not checked

- Anything on a device.
- Whether the FidelityFX shaders that ask for 32-wide waves give a right picture at 64 lanes.
- Whether the ARM64X build runs; the x86-64 build is the one GameNative's own 3.2 matches.
- The spec's third acceptance item, which was cut off.
