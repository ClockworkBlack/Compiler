# 13.2 How Banana Native works

> Part of [report 13](README.md). Read its status box first: where this file and [STATE.md](../STATE.md) disagree, STATE.md wins.

## 2. How It Works: Architecture

### 2.1 The official description (from `docs/players/how-it-works.md`, v0.2.0, November 8, 2026)

> "Banana Native works in the spirit of Wine: it reproduces no console hardware. The game's own ARM64 code runs directly on the phone's CPU, as an Android process. Banana Native supplies its own implementation of the system interfaces that code calls (Horizon's system calls and the SDK's services: threads, memory, files, input, audio, video), translates the game's graphics API (NVN, including the Switch 2's task and mesh shaders) to Vulkan, and translates its shaders to SPIR-V ahead of time."

### 2.2 Pipeline components

| Stage | Component | What it does |
|---|---|---|
| Code rewrite (AOT) | `dm/tools/patch_nso.py --target android` | Rewrites a copy of the game's NSO modules so they run as an Android process. There is no JIT and no dynarec. |
| Shader translation (AOT) | `dm/gfx/tools` (Ryujinx shader translator) | Maxwell/Ampere shader code → SPIR-V, stored in the game's **pack** |
| Graphics runtime | `dm/gfx/vk_android` | Replays NVN command buffers on Vulkan, with a compute fallback for mesh/task shaders |
| OS services (HLE) | `dm/host` + `android/host` → `libnxhost.so` (per-game builds such as `libnxhost_0400486024DEC000.so` show up in logs) | Threads, memory, filesystem, input, audio, video (hardware AV1 via MediaCodec, dav1d fallback) |
| Launcher | `android/app` (Gradle + CMake, Java) | Library, Prepare, drivers, settings, updater, logs |
| Packer for PC/Mac | `scripts/bananative.bat` / `.command` | Installs about 400 MB of tools, then makes `<titleid>-work/android-pack` (about 250–400 MB) |

**The "pack" model:** each game is prepared once. Its code is rewritten and its shaders translated, and the result is stored next to the dump. Prepare is incremental: later app updates reuse shaders and only rewrite code when the code key changes. A first on-phone Prepare takes about 20–45 minutes (Mario Tennis Fever has 35,045 shaders). A PC or Mac is faster and is recommended for Mario Kart World.

### 2.3 The Wine/Proton checklist from the brief, applied honestly

| Brief item | Status in Banana Native |
|---|---|
| Container/rootfs (glibc vs bionic) | **None.** It is a plain Android (bionic) app process. |
| Wine/Proton version | **N/A.** No Wine. |
| Box64/Box86/FEX/WowBox64/ARM64EC | **N/A.** The guest code is already ARM64. |
| DXVK / VKD3D-Proton / WineD3D / Zink / VirGL | **N/A.** The guest API is NVN, translated straight to Vulkan. |
| GPU drivers | System Qualcomm driver or user-installed AdrenoTools-format zips (`meta.json`), e.g. Mesa Turnip or extracted Qualcomm 891.x |
| Sync primitives (esync/fsync/NTSync) | N/A. Horizon synchronization is reimplemented in the host. |
| Shader caching | AOT SPIR-V in the pack, plus the driver's pipeline cache, background pipeline compilation (on by default) and a 90 s "Compiling shaders" warm-up (v0.3.52-preview+) |
| Upscaling | Per-game upscaler replacement (DLSS stand-in; Snapdragon GSR2 is the Fire Emblem default), FSR 1 opt-in, dynamic resolution in some games |
| Frame generation | **Lossless Scaling's LSFG**, using your own `Lossless.dll`; 2×/3×/4× or a 60/90/120 target; motion estimation at 25–100% |
| Performance HUD | Built-in overlay with FPS, a thermal-status dot, CPU/GPU, battery, frame times |
| Store integration / DRM / anti-cheat | None. Your own dumps only. Online play has a `DM_ONLINE` developer switch; Pokopia Link Play is in progress. |

### 2.4 What "Native" buys you, and what it costs (inference)

- **Gains:** no CPU translation overhead, which is the biggest cost in Winlator-style stacks. The CPU side is close to bare-metal Oryon speed.
- **Costs:** every game needs a hand-made **profile**, usually tied to one exact update (OoT 2.0 only; MKW 1.8.0). Graphics remains the bottleneck. Wiki notes call OoT "GPU-bound": scene resolution barely moves GPU time (42.7 ms at Quality vs 39.0 ms at Performance on an Adreno 840), and draw count dominates.
