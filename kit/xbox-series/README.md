# Xbox Series games on the Fold 7: where it stands (10 Dec 2026)

**Short answer: not yet, and not by a change to the GameNative F7 app.** The app can already start a Windows program like these runtimes. What stops them is below the app: the phone's GPU drivers give no DirectX ray tracing, which the runtimes need, and the game is several times heavier than GTA V Enhanced, which already uses 64–93 % of the GPU at 30 fps.

## What these projects are

| Project | What it is | Read at |
|---|---|---|
| [larpcity/larp](https://github.com/larpcity/larp) (LarpCity) | A modified VIctory: a Windows program that runs an Xbox Series title from files the player supplies, on Direct3D 12. Windows (NVIDIA, AMD) and Linux through Proton with vkd3d-proton. GPL-3.0-or-later | `f6ce6b9`, 10 Dec |
| [Androtim/MiniXS](https://github.com/Androtim/MiniXS) | Built on LarpCity, tuned for the least RAM and GPU memory (8–16 GB cards). GPL-3.0-or-later | `8a58d63`, 9 Dec |
| [lobomfz/VIctory-xmem](https://github.com/lobomfz/VIctory-xmem) | A VIctory fork with its own memory work and a launcher | `d8fd79b`, 10 Dec |
| [ByBogdy/victory-bogdy](https://github.com/ByBogdy/victory-bogdy) | A VIctory fork with an AMD start script | `0f4a026`, 10 Dec |

None ships game files. Each needs **your own copy of the game, unpacked** (the folder with `game_scarlett_master.exe` and the `.rpf` files). This repository never holds game files, and getting them is not something a session here helps with.

## What the runtimes need, against what the phone has

| Need (read in LarpCity's source and docs) | The Fold 7 today | Verdict |
|---|---|---|
| A Direct3D 12 device at 12_0 | yes, on Turnip (the probe, 2 Dec) | passes |
| **Enhanced barriers** (they refuse to make a device without) | the probe prints it; not yet read on the Banners-AIO | unknown |
| **DirectX ray tracing.** Tier 1.1 lights the world; tier 1.0 "indirectly lit places are dark"; none: the runtime stops (exit 78), or with `LARP_ALLOW_NO_RT=1` "is expected to stall or crash once 3D gameplay begins" | none: vkd3d-proton needs Vulkan ray-tracing pipelines, which no Turnip release up to Mesa 26.3 has, and Samsung's own driver lacks them (chain D12.14, D15.23, C15.10) | **blocks** |
| About 95,000 graphics pipelines compiled, kept on disk | Turnip compiles heavy shaders far slower than desktop drivers (chain D12.46) | very long first start |
| Memory: 16 GB PCs are told to keep a page file; 8 GB of GPU memory is the smallest supported card | 16 GB shared between Android, Wine, FEX, the game and the GPU; GTA V Enhanced alone reads 11.6–12.8 GB in use | most likely too little |
| An x86-64 CPU; the runtime guards the game's memory with page faults, "far more costly under Wine" | every instruction goes through FEX, and each fault through Wine on top | slow |
| Speed on a PC: an RTX 3070 Ti measured 20.9 to 23.4 fps median in LarpCity's own A/B [other] | the Adreno 830 is a fraction of that card | single digits at best [inferred] |

## What can be done now

1. **Read the gate on the phone, no game needed (10 minutes).** Run the DirectX 12 probe (`kit/wine/ENHANCED.md`, step 2) with **Graphics Driver Version** set to the Banners-AIO v27. In `d3d12-probe.txt` read the lines `ray tracing tier` and `enhanced barriers`. The probe's next build adds a summary line, `Xbox Series runtimes (LarpCity, MiniXS): ...`. Expected: ray tracing tier 0.0, so no.
2. **Watch for ray-tracing pipelines in Turnip.** The first upstream step (Mesa !46687) was open on 3 Dec; Mesa 27.0 is due about 3 Feb 2027. When a Turnip for the Adreno 830 lists them, run the probe again.
3. **If the gate ever passes:** MiniXS is the one to try first (least memory), with its Series S profile, as a custom game in GameNative on Wine 7014, with `LARP_WINE_NO_SPARSE` left at its Wine default. That is an experiment to see how far it starts, not a way to play.

**Legal note.** The publisher enforces its terms against fan ports (chain D1.18). These runtimes are GPL and hold no game material; the risk sits with how a copy of the game is obtained.
