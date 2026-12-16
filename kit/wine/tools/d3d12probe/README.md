# f7d3d12probe: what DirectX 12 a container really offers

> *Corrected 3 Dec 2026:* 2 statements below were overturned by later work; each is marked where it stands.

A small Windows program (x86-64) that answers, inside a GameNative container, the questions a DirectX 12 game such as GTA V Enhanced asks when it starts, and writes the answers down. Run it before downloading a 100 GB game.

It reports:

- **the adapter** DXGI reports (name, vendor, video memory, memory budget);
- **the Direct3D 12 device**: which feature levels a device can be created at (GTA V Enhanced asks for 12_0; only the first creation in each pass is a test, because vkd3d-proton hands back the same device for every later one and it says "ok"; releasing the device before each attempt would make those lines real), the highest shader model, the tiers that make up a feature level (tiled resources, resource binding, rasterizer-ordered views, conservative rasterization), wave operations, 64- and 16-bit shader operations, ray tracing, mesh shaders, sampler feedback, enhanced barriers, and whether a 64 MB buffer and a tiled (reserved) texture can really be created;
- **the same with the container's overrides removed**: GameNative sets `VKD3D_FEATURE_LEVEL` (12_1 unless changed), and vkd3d-proton then *claims* the abilities of that level whether the GPU has them or not. The second pass shows what the GPU and driver support themselves, and the summary names what a claimed 12_0 is missing (tiled resources, which need sparse memory in the driver: on the Adreno 830, Turnip has them and Qualcomm's own driver lacks sparse aliasing). *Corrected 3 Dec 2026 ([the Adreno 830 report](../../../../research/adreno-830/README.md), section 4.1; the summary code in [`f7d3d12probe.c`](f7d3d12probe.c)):* in practice it does not: those lines compare two device creates that both say ok, so they print nothing when the GPU reaches only 11_x. Read the second pass's tiers (tiled resources, resource binding) instead;
- **a present test**: a window, a flip-model swap chain on a Direct3D 12 queue, and 180 cleared frames (three seconds of colour), with the time they took;
- **the CPU** as the emulator presents it (AVX, AVX2, FMA, F16C, BMI and others), the memory Windows sees, the Wine build, and the graphics and emulator settings in the environment (names that look like tokens or keys are left out).

## Get it

The **F7 proton-wine build** workflow builds it on every push that changes `kit/wine`: the run's artifact **f7d3d12probe** is a zip with `f7d3d12probe.exe`, this README and `SHA256SUMS`. The program is not stored in this repository.

## Run it in GameNative

1. Make a folder `F7probe` in Android's **Download** folder and put only `f7d3d12probe.exe` in it.
2. GameNative > Library > **Add custom game** (the + button) > pick `Download/F7probe`.
3. Open the new entry > **Edit container** and set what the game will use: **Wine Version** the F7 package (7014 or later, for the logs below); Graphics: **DX Wrapper** VKD3D, **VKD3D Version** and **VKD3D Feature Level** as you want to test, **Graphics Driver** and **Graphics Driver Version**; Emulation: the FEXCore preset.
4. **Play**. A window shows red, green and blue for three seconds, then a summary box. Tap **OK**.

The report is `Download/F7/d3d12-probe.txt` (and `d3d12-probe.txt` next to the program). With the F7 Wine package, vkd3d-proton's own warnings land in `Download/F7/vkd3d-f7d3d12probe.log`, DXVK's in `Download/F7/f7d3d12probe_dxgi.log`, and the graphics libraries each process loaded (Wine's own or native) in `Download/F7/wine-events.log` as `dll.load` events.

`f7d3d12probe.exe /quiet` skips the window and the summary box, for running it from a script.

## The game's own memory used by the GPU (version 3, 16 Dec)

The last section of the report tests the single-copy memory project's lower layers ([kit/turnip/README.md](../../../turnip/README.md) patch 0002 and [kit/vkd3d/README.md](../../../vkd3d/README.md) build 5) without a game. It opens three pieces of the program's own memory as Direct3D 12 heaps (4 MB of private memory, 4 MB of a section view, and 4 MB committed inside a 64 MB reservation), writes a pattern with the CPU, has the GPU copy one half to the other, and checks that the CPU sees the copy.

| Summary line | Meaning |
|---|---|
| `GPU on the game's own memory: works (private memory, section views, part of a reservation)` | The GPU read and wrote the program's own pages: both layers work on this container's driver |
| `… NO (the GPU read other memory: no import)` | VKD3D-Proton before F7 build 5 on a driver without the extension: it opened the heap but gave the GPU other memory |
| `… NO (the heap cannot be opened)` | F7 build 5 refused, as it should when the driver cannot import; its log line `F7: host memory …` says why |
| `… works for whole private allocations only` or `… NOT for section views` | One kind of memory failed; the report's three lines say which |

Set the container to the Turnip with patch 0002 (Graphics Driver Version) and VKD3D-Proton `3.2-f7host5` for the real test. The game's own container can keep its driver: a new driver build makes the game compile every pipeline again.

## Reading the summary

| Line | Good | If not |
|---|---|---|
| Feature level 12_0 | `yes`, but this line rests on a create call that always says ok: read the second pass's "highest feature level" (the next row). The summary's "Shader model" line is the first pass's, with GameNative's override | `NO`: the container's DirectX 12 is not vkd3d-proton, or vkd3d-proton could not start on the driver. Check DX Wrapper = VKD3D and look at `vkd3d-f7d3d12probe.log` |
| without VKD3D_FEATURE_LEVEL … reaches | 12_0 or higher | 11_x and "12_0 is only claimed": the game will start if it only checks, and can fail when it uses what is missing. Set VKD3D Feature Level to 12_0 rather than 12_1, so vkd3d-proton claims no more than the game asks for. *Corrected 3 Dec 2026 ([the Adreno 830 report](../../../../research/adreno-830/README.md), section 4.1):* "12_0 is only claimed" does not print in that case, for the same reason as the line above; 11_x on this line is the sign |
| Tiled texture | `works` | `FAILS`: the driver has no sparse memory. A game that streams through tiled resources cannot run on it |
| Present test | frames in about 3 s | FAILED: the swap chain or the driver's presentation does not work; try another Graphics Driver Version |
| CPU as emulated | AVX yes | AVX no: FEX is not offering AVX; games built for AVX stop at start |

A crash of the probe itself is reported in the box and in the report with the step it was in.

## How it is built

`f7d3d12probe.c` is plain C against `windows.h` only: it calls DXGI and Direct3D 12 through each interface's methods in the order Wine's IDL files define them and declares the structures it passes, so it needs no Windows SDK and builds with any MinGW-w64. The workflow compiles it with the same LLVM MinGW the Wine build uses (`-municode -mwindows -static`, warnings as errors). Original code of this kit, LGPL 2.1 or later like Wine.
