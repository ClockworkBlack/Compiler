# 15 Dec: the FSR runner's missing FidelityFX DLLs, VKD3D-Proton 3.2 relax_wave_size, the overlay copy

Facts from [report 20](../../research/20-fsr-runner-wave-size/README.md), in the chain's form. Staged, not in the chain. IDs use an FR prefix (FRD data, FRL logic, FRO open items).

**Result first.**
- The runner's error 126 most likely means its FidelityFX DLLs are not in the new `LARP_FSR_PATH` folder.
- GameNative F7 patch 0085 copies the owner's own copies into place on every start, and nothing is bundled.
- The F7 build of VKD3D-Proton 3.2 runs a shader that asks for 32-wide waves at 64 instead of refusing it. This overrules GSL4's "the only route", at a correctness risk.
- Patch 0085 puts that build into existing containers by SHA-256.
- Compiled and rule-tested; not run on the phone.

## Data

| ID | Data | Label | Source | Belongs to |
|---|---|---|---|---|
| FRD1 | Run `5gsr` as quoted in the 15 Dec follow-up spec, not in the repository. At +32.3 s `vodka.exe` failed to load `A:\vodka-linux-amd-main\amd_fidelityfx_upscaler_dx12.dll` and `…framegeneration_dx12.dll` with error 126. That came after `LARP_FSR_PATH` moved from `A:\vodka-legacy-vodka-patch\fsr` to `A:\vodka-linux-amd-main\fsr`. Then 17 × "Required WaveSize range [32, 32], but supported range is [64, 64]" and 0xc0000005 at `ntdll.dll+0xdb3d8`. The container's upper layer kept GameNative's `d3d12core.dll` | [report] | [report 20](../../research/20-fsr-runner-wave-size/README.md), section 1 | link 15; link 16 |
| FRD2 | FidelityFX SDK 1.1.x ships one `amd_fidelityfx_dx12.dll`; the split `amd_fidelityfx_upscaler_dx12.dll` and `amd_fidelityfx_framegeneration_dx12.dll` are SDK 2.x | [doc] | [report 20](../../research/20-fsr-runner-wave-size/README.md), section 2 | link 15 |
| FRD3 | `kit/vkd3d/patches-3.2/0001` (15 Dec) adds `relax_wave_size` to VKD3D-Proton 3.2, on unless `VKD3D_CONFIG=no_relax_wave_size`. A `[WaveSize]` range outside the device's subgroup sizes then gives a warning, at most 8 times, and the pipeline is made with no required subgroup size. Built by `f7-vkd3d.yml` run 12 as prerelease `f7-vkd3d-v3.2-f7relax-9320-run12`: x86-64 `3.2-f7relax` (`d3d12core.dll` 6,279,168 B) and ARM64X `3.2-f7relax-arm64x`, each holding the switch's name | [doc] | [kit/vkd3d/README.md](../../kit/vkd3d/README.md) | link 15 (builds) |
| FRD4 | GameNative F7 patch 0085 (15 Dec). On every launch of an FSR runner it copies the two FidelityFX DLLs, x86-64 and non-empty, from the game's drive into the program's folder and `LARP_FSR_PATH`, with their companions. It removes a 32-bit runtime DLL from the upper layer where the lower one is 64-bit, and deletes the stale `00000000-…dmp`. On VKD3D 3.2 it copies the F7 build over `d3d12.dll` and `d3d12core.dll` by SHA-256 (per game: Graphics parts… › relax_wave_size). f7diag's DLL load failures name existence, machine and missing imports. versionName 1.4.2 on the `c1dc119` code. All 85 patches apply on `c1dc119`; the app compiles; 40 rule tests pass. Not run on the phone | [doc] | [kit/gamenative/README.md](../../kit/gamenative/README.md), patch 0085 | link 16 (builds) |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|
| FRL1 | The runner's error 126 most likely comes from the folder change, not from Wine or the driver: the DLLs were found under the old path [inferred] | FRD1 | link 15 |
| FRL2 | GSL4 ("the only route is the game's own setting") no longer holds for the F7 build: the pipeline is made. Whether a shader written for 32 lanes gives right results at 64 is unknown [inferred] | FRD3, GSL4, GSD5 | link 15 |
| FRL3 | Because the F7 build keeps GameNative's name `3.2-0` in the container, GameNative never copies it by itself (GSD7). Only a copy by content, as patch 0085 makes, can reach containers that exist already | FRD4, GSD7 | link 16 |

## Open items

| ID | What it needs | What we expect, and why |
|---|---|---|
| FRO1 | One start of the runner on the 0085 APK with the FidelityFX DLLs somewhere on A: | `F7 fsr: staged 2…` or more, and no error 126 (FRL1) |
| FRO2 | The same start, judged by eye with frame generation on and off | No WaveSize error and no crash. The picture may be wrong where a shader relies on 32 lanes (FRL2); if so, turn the game's FSR frame generation off |
