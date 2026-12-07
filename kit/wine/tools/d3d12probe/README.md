# f7d3d12probe: what DirectX 12 a container really offers

> *Corrected 3 Dec 2026:* 2 statements below were overturned by later work; each is marked where it stands.

A small Windows program (x86-64) that answers, inside a GameNative container, the questions a DirectX 12 game such as GTA V Enhanced asks when it starts, and writes the answers down. Run it before downloading a 100 GB game.

It reports:

- **the adapter** DXGI reports (name, vendor, video memory, memory budget);
- **the Direct3D 12 device**: which feature levels a device can be created at (GTA V Enhanced asks for 12_0; only the first creation in each pass is a test, because vkd3d-proton hands back the same device for every later one and it says "ok"; releasing the device before each attempt would make those lines real), the highest shader model, the tiers that make up a feature level (tiled resources, resource binding, rasterizer-ordered views, conservative rasterization), wave operations, 64- and 16-bit shader operations, ray tracing, mesh shaders, sampler feedback, enhanced barriers, and whether a 64 MB buffer and a tiled (reserved) texture can really be created;
- **the same with the container's overrides removed**: GameNative sets `VKD3D_FEATURE_LEVEL` (12_1 unless changed), and vkd3d-proton then *claims* the abilities of that level whether the GPU has them or not. The second pass shows what the GPU and driver support themselves, and the summary names what a claimed 12_0 is missing (tiled resources, which need sparse memory in the driver: on the Adreno 830, Turnip has them and Qualcomm's own driver lacks sparse aliasing). *Corrected 3 Dec 2026 ([the Adreno 830 report](../../../../research/adreno-830/README.md), section 4.1; the summary code in [`f7d3d12probe.c`](f7d3d12probe.c)):* in practice it does not: those lines compare two device creates that both say ok, so they print nothing when the GPU reaches only 11_x. Read the second pass's tiers (tiled resources, resource binding) instead;
- **a tile test** (from 5 Dec 2026): on a device made as the container configures it, one tile of a reserved buffer and one of a reserved texture are mapped to a 64 KB heap (`UpdateTileMappings`), written through a copy and read back, and the tile beside each, left unmapped, is written and read too: it must read zeros. Then a second tile is mapped to the first one's page (aliasing). It runs with `/quiet` too, and every GPU wait gives up after 5 seconds;
- **a wave check** (from version 2, 5 Dec 2026; below): wave operations run on the GPU and checked thread by thread;
- **a present test**: a window, a flip-model swap chain on a Direct3D 12 queue, and 180 cleared frames (three seconds of colour), with the time they took;
- **the CPU** as the emulator presents it (AVX, AVX2, FMA, F16C, BMI and others), the memory Windows sees, the Wine build, and the graphics and emulator settings in the environment (names that look like tokens or keys are left out).

## Get it

The **F7 proton-wine build** workflow builds it on every push that changes `kit/wine`: the run's artifact **f7d3d12probe** is a zip with `f7d3d12probe.exe`, `wavecheck.hlsl`, this README and `SHA256SUMS`, kept 30 days. The program is not stored in this repository.

## Run it in GameNative

1. Make a folder `F7probe` in Android's **Download** folder and put only `f7d3d12probe.exe` in it.
2. GameNative > Library > **Add custom game** (the + button) > pick `Download/F7probe`.
3. Open the new entry > **Edit container** and set what the game will use: **Wine Version** the F7 package (7014 or later, for the logs below); Graphics: **DX Wrapper** VKD3D, **VKD3D Version** and **VKD3D Feature Level** as you want to test, **Graphics Driver** and **Graphics Driver Version**; Emulation: the FEXCore preset.
4. **Play**. A window shows red, green and blue for three seconds, then a summary box. Tap **OK**.

The report is `Download/F7/d3d12-probe.txt` (and `d3d12-probe.txt` next to the program). With the F7 Wine package, vkd3d-proton's own warnings land in `Download/F7/vkd3d-f7d3d12probe.log`, DXVK's in `Download/F7/f7d3d12probe_dxgi.log`, and the graphics libraries each process loaded (Wine's own or native) in `Download/F7/wine-events.log` as `dll.load` events.

`f7d3d12probe.exe /quiet` skips the window and the summary box, for running it from a script.

## Reading the summary

| Line | Good | If not |
|---|---|---|
| Feature level 12_0 | `yes`, but this line rests on a create call that always says ok: read the second pass's "highest feature level" (the next row). The summary's "Shader model" line is the first pass's, with GameNative's override | `NO`: the container's DirectX 12 is not vkd3d-proton, or vkd3d-proton could not start on the driver. Check DX Wrapper = VKD3D and look at `vkd3d-f7d3d12probe.log` |
| without VKD3D_FEATURE_LEVEL … reaches | 12_0 or higher | 11_x and "12_0 is only claimed": the game will start if it only checks, and can fail when it uses what is missing. Set VKD3D Feature Level to 12_0 rather than 12_1, so vkd3d-proton claims no more than the game asks for. *Corrected 3 Dec 2026 ([the Adreno 830 report](../../../../research/adreno-830/README.md), section 4.1):* "12_0 is only claimed" does not print in that case, for the same reason as the line above; 11_x on this line is the sign |
| Tile mapping (from 5 Dec 2026) | `works`: a tile of a reserved buffer and of a reserved texture mapped to a heap, written and read back, and an unmapped tile read as zeros (the tier 2 rule) | `FAILS at …`: the step that failed (a GPU wait that took over 5 s is a hang); `FAILS (buffer …, texture …)`: which reads were wrong. A game that streams through tiled resources cannot run right on that driver. `aliasing FAILS` after `works` (a second tile mapped to the same page does not read the first one's data) is reported, not a stop |
| Tiled texture created | `yes` (before 5 Dec the line read "Tiled texture: works" and meant only that the texture was created) | `NO`: the driver has no sparse memory |
| Present test | frames in about 3 s | FAILED: the swap chain or the driver's presentation does not work; try another Graphics Driver Version |
| Wave check, driver's choice | `all right`, with the wave width it ran at | `WRONG`: the driver gives wrong wave-operation results at that width (the report names the operation and the first wrong value); compare V30 with `FD_DEV_FEATURES=supports_double_threadsize=0` and System |
| Wave check, WaveSize(64) and (128) | `all right`, or `did not run` for a width the driver cannot run | `WRONG` at one width only: that width is the fault |
| CPU as emulated | AVX yes | AVX no: FEX is not offering AVX; games built for AVX stop at start |

A crash of the probe itself is reported in the box and in the report with the step it was in.

## The wave check

Why: V30 turns on 128-wide waves, and a Turnip builder found that setting gives wrong subgroup results on another Snapdragon 8 Elite handheld (an AYANEO Pocket FIT Elite) in Vulkan's conformance tests (chain D15.17). Those tests are Vulkan's; a game reaches the same hardware through VKD3D-Proton's translation of DirectX 12 wave operations. This check makes the DirectX 12 side visible on the phone itself, with no game.

What: `wavecheck.hlsl`, 64 groups of 256 threads, three dispatches per arm. Every thread stores its lane, the wave's width, a value v and the results of `WaveActiveSum(v)`, `WavePrefixSum(v)`, `WaveActiveBallot(true)` (all four words, so lanes 64-127 count) and `WaveReadLaneAt(v, last lane)`, then the same four inside `if (lane % 3 != 0)`, where only two lanes in three are active (`WaveReadLaneAt` reads the highest active lane there). The probe recomputes each value from the lanes the GPU reported and counts the threads that disagree.

Three arms in one run:

- **driver's choice**: shader model 6.0 with no wave size, as a game's shaders are; the line names the width the driver picked;
- **WaveSize(64)** and **WaveSize(128)**: shader model 6.6, which asks VKD3D-Proton for that subgroup size. A driver that cannot run a width says `did not run` (a pipeline failure); one without shader model 6.6 skips both.

What it cannot show: a pass covers these four operations in these two shapes, not every wave operation or shader a game has; a fail on V30 that disappears with `FD_DEV_FEATURES=supports_double_threadsize=0` points at the 128-wide setting, not at a game. Waves are taken to be consecutive threads, lane 0 first, as every DirectX 12 driver packs them; a run that breaks that is counted apart ("not packed"), not as a wrong result.

## How it is built

`f7d3d12probe.c` is plain C against `windows.h` only: it calls DXGI and Direct3D 12 through each interface's methods in the order Wine's IDL files define them and declares the structures it passes, so it needs no Windows SDK and builds with any MinGW-w64. The workflow compiles it with the same LLVM MinGW the Wine build uses (`-municode -mwindows -static`, warnings as errors). Before that it compiles `wavecheck.hlsl` three times with Microsoft's DXC v1.8.2505.1 (its Linux release, checked against a pinned SHA-256; the root signature is inside the shader) into `wavecheck_dxil.h`, which the probe includes; a build without that header says the wave check is not built in. The DXIL is generated in the workflow, never stored here. Original code of this kit, LGPL 2.1 or later like Wine.
