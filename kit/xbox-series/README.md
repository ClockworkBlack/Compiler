# Xbox Series games on the Fold 7: where it stands (10 Dec 2026)

**Short answer: not yet, and not by a change to the GameNative F7 app.** The app can already start a Windows program like these runtimes. Ray tracing, the first wall, is passed: our patched VKD3D gives tier 1.1 on the phone. **The second wall is two shader features no Adreno 830 driver gives: barycentrics, and mesh shaders with shader model 6.6.** Both runtimes stop at start without them (see "The second gate"). Behind that stand memory ([MEMORY.md](MEMORY.md)) and speed: the game is several times heavier than GTA V Enhanced, which already uses 64–93 % of the GPU at 30 fps.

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
| **Enhanced barriers** (they refuse to make a device without) | yes on the Banners-AIO with the patched VKD3D (9 Dec probe) [F7] | passes |
| **DirectX ray tracing.** Tier 1.1 lights the world; tier 1.0 "indirectly lit places are dark"; none: the runtime stops (exit 78), or with `LARP_ALLOW_NO_RT=1` "is expected to stall or crash once 3D gameplay begins" | no vkd3d-proton release gives it on a driver without ray-tracing pipelines; our patched VKD3D ([`kit/vkd3d`](../vkd3d/README.md)) gives tier 1.1 on the Banners-AIO [F7] | passes, patched |
| **`SV_Barycentrics`** and **mesh shaders with shader model 6.6** (both stop the runtime at start: exit 78) | barycentrics no, mesh shader tier 0, shader model 6.0 in the container (9 Dec probe) [F7] | **blocks** |
| About 95,000 graphics pipelines compiled, kept on disk | Turnip compiles heavy shaders far slower than desktop drivers (chain D12.46) | very long first start |
| Memory: 16 GB PCs are told to keep a page file; 8 GB of GPU memory is the smallest supported card | 16 GB shared between Android, Wine, FEX, the game and the GPU; GTA V Enhanced alone reads 11.6–12.8 GB in use | most likely too little |
| An x86-64 CPU; the runtime guards the game's memory with page faults, "far more costly under Wine" | every instruction goes through FEX, and each fault through Wine on top | slow |
| Speed on a PC: an RTX 3070 Ti measured 20.9 to 23.4 fps median in LarpCity's own A/B [other] | the Adreno 830 is a fraction of that card | single digits at best [inferred] |

## The Wine/Proton route, and the one way through it

GameNative **is** the Wine/Proton route: Wine, FEX and vkd3d-proton, the same parts LarpCity's Linux package runs on. The block sits in one place inside it:

- LarpCity's source traces rays **inline** (ray queries in its shaders, and it builds the acceleration structures); it creates no ray-tracing pipeline objects (read at `f6ce6b9`).
- **vkd3d-proton** reports DirectX ray tracing only when the Vulkan driver has ray-tracing **pipelines** too: it does not even ask for acceleration structures without them (read in `libs/vkd3d/device.c` at `91320c7`, 7 Dec).
- **Turnip** on this phone most likely offers ray queries and acceleration structures (chain D12.73) but no ray-tracing pipelines (chain D12.14).

So a **vkd3d-proton patched to report ray tracing tier 1.1 on a ray-query-only driver**, imported into GameNative like any other VKD3D version, could pass the runtimes' start check [inferred; nothing built]. It is a patch to an existing part, not a new translator. It lifts only the first gate: memory, the 95,000 pipelines and speed stay as in the table.

**Before any patch, one reading decides it:** the probe now lists what the Vulkan driver offers (`Vulkan (the driver under vkd3d-proton)` in `d3d12-probe.txt`, and the summary line `the Vulkan driver lists: acceleration structures ..., ray queries ..., ray-tracing pipelines ...`). Ray queries **yes** and pipelines **no** means the patch is worth building; ray queries **no** closes the route until a new driver.

## The Vulkan read (10 Dec 2026, the owner's phone, Banners-AIO v27 r2)

Acceleration structures **yes**, ray queries **yes**, ray-tracing pipelines **no**, deferred host operations yes, ray-tracing maintenance 1 yes, mesh shaders no. This is the case the VKD3D patch was meant for: the hardware side is there, and only vkd3d-proton's own rule hides it. The patch is built: [`kit/vkd3d`](../vkd3d/README.md) has it, the package and the steps to try it with the probe. Unrun on the phone.

## Patch Turnip, patch VKD3D, or fork MiniXS: which, and in what order

| Idea | What it takes | What stands against it | Verdict |
|---|---|---|---|
| **Patch VKD3D** to report ray tracing on a ray-query-only driver | a change in one file of vkd3d-proton, built as a Windows DLL here or in CI, imported as a VKD3D version | untested; `rayTraversalPrimitiveCulling` on Turnip is unread | **first**, once the probe shows ray queries |
| **Rebuild Turnip** with ray-tracing pipelines | airidosas252's out-of-tree patches (`TU_EXPERIMENTAL=rt_pipeline`), a Mesa cross-build for Android, packed as a driver zip | the patches were made on an X2-90 laptop and partly an Adreno 840, never run on an Adreno 830 (chain D12.15); a driver of our own can also break what works now, GTA V's 30 fps set-up included (chain B12.5 rejected one for that reason) | second, only if the VKD3D patch cannot do it. Upstream's own work begins with Mesa !46687 |
| **Fork MiniXS for this phone** | Rust changes for one memory pool shared by CPU and GPU: no second copy of GPU data, a smaller streaming budget, the Series S profile | every change needs a run on the phone with the game to judge; nothing can be tuned before the first start exists | third, guided by the first start's logs |

Both driver-side ideas rest on the same thing, ray queries and acceleration structures in Turnip on this phone, which other Adreno 830 phones list on every Turnip build [8E] and this phone's probe has not yet read. So the probe decides all three.

## Result of the patch (10 Dec 2026, the owner's phone)

With the patched VKD3D (`kit/vkd3d`) and the Banners-AIO v27 r2 the probe reads **ray tracing tier 1.1, enhanced barriers yes, feature level 12_0**, and vkd3d-proton's own log says `DXR 1.1 reported with inline ray tracing only`. **The first gate is open.** The reports before it that showed 16-bit shader ops "no" and unified memory "no" came from the container's older VKD3D, not the driver. The probe's present test hangs after the device tests: a problem of making a seventh device in one process, not of ray tracing; a runtime makes one.

**Not yet shown:** that a runtime starts and draws its first 3D scene; memory (free 4.2 GB at the probe's start); about 95,000 pipelines on Turnip; speed. These need a runtime and the player's own game files.

## What the full probe report read (10 Dec 2026, version 8, the owner's phone)

| Reading | Result | What it does to the ideas below |
|---|---|---|
| Console instructions the emulator runs itself | `clzero`, `extrq`, `insertq`, `clwb`: **run**. `rdpid`, `rdpru`, `monitorx`: raise an exception (`mwaitx` untested) | Idea 3 is mostly moot: the hot one, `clzero` (the title zeroes memory with it "all through a frame"), runs natively. The three that trap are the rare ones; unmeasured |
| `VK_EXT_external_memory_host` | **no** | Idea 2 is closed with this driver. It was also smaller than I said: the heap LarpCity copies is 174 MiB (`0xae00000`), not the bulk of the memory |
| Ray tracing tier, patched VKD3D | 1.1; barriers yes | the first gate is open |
| Free memory at the probe's start | 4.0 GB of 15.1 GB, with nothing but the probe running | memory is the likely wall (see below) |

**Memory, plainly.** LarpCity's "about 10 GB of RAM" is its system RAM on a PC, next to a graphics card with 8 to 16 GB of its own. On the phone the graphics data comes out of the same 15 GB that Android, the emulator and the runtime use. With 4 GB free before anything loads, the game's RAM and its graphics memory are unlikely to fit together [inferred]. MiniXS and the Series S profile (a streaming budget of 2,000 to 2,500 MB) cut this; by how much on this phone is unknown until a real run.

**What remains of the ideas:** idea 1 (native ARM build) is the only one still open, and it is the largest job. Ideas 2 and 3 are closed or small. A real run of MiniXS would now stop at its start, at the second gate below; memory work waits behind it ([MEMORY.md](MEMORY.md)).

## The second gate: barycentrics and mesh shaders (found 10 Dec 2026, in the runtimes' source)

Right after making the Direct3D 12 device, both LarpCity (`f6ce6b9`) and MiniXS (`8a58d63`) read two more things in `crates/larp-gpu/src/host.rs`, `require_shader_caps`: `SV_Barycentrics` (D3D12 options 3, `BarycentricsSupported`) and mesh shaders with shader model 6.6. If either is confirmed missing, they log "unsupported GPU: it does not support ..., which translated pipelines require (D3D12 would refuse them with E_INVALIDARG and the world would not draw)" and exit with code 78. No switch skips it (`LARP_ALLOW_NO_RT` covers only ray tracing). **I had called the first gate the only start check; it was not.**

| Need | Where it comes from | On this phone |
|---|---|---|
| Shader model 6.6 | vkd3d-proton on Turnip | the probe of 2 Dec read 6.6; 9 Dec read 6.0 because the container sets `VKD3D_SHADER_MODEL=6_0`. Remove that variable for a runtime [F7] |
| Mesh shaders | `VK_EXT_mesh_shader`. No Adreno driver has them in hardware; Banners-AIO and StevenMXZ's R3 emulate them with compute shaders. In Banners-Turnip's recipe today (`patches/one/one_gpu_gates.py`, WinNative patch 0001) they are on for gen 8 chips with 32 KiB of shared memory, which the Adreno 830 is [doc] | the Banners-AIO v27 r2 read **no** on 9 Dec, with an empty extension blacklist: unexplained |
| Barycentrics | `VK_KHR_fragment_shader_barycentric`; vkd3d-proton emulates it only on AMD cards (`device_workarounds.c`) | **no Adreno 830 driver lists it**: not Samsung's, not Qualcomm's 891.14, not Turnip (`research/adreno-830/notes/stock-driver.md`, `translation-layers.md`) |

**What the runtime uses them for.** The console's GPU interpolates a pixel's inputs inside the pixel shader. LarpCity's translator turns that into ordinary inputs where it can, and asks for `SV_Barycentrics` where the console code reads its interpolation weights itself or works from one vertex's values (`crates/larp-shader/src/emit/lower.rs`). How many of the game's shaders do that is unknown; the runtime's own message says the world would not draw.

**Ways through, in order:**

1. **Mesh shaders: find why the AIO's emulation does not show.** On the phone: the game's menu › Edit container › Graphics › **Exposed Vulkan Extensions**: is `VK_EXT_mesh_shader` in the list? If not, the driver does not offer it on this chip, and StevenMXZ's R3 (tag v40), which also emulates them, is the other driver to try with the probe.
2. **Barycentrics: a driver feature, and the real wall.** In Turnip it looks small in principle: the Adreno's shader core already computes the two weights for every interpolated input, and a vertex's own value is the interpolation at weights (1, 0) or (0, 1) [inferred; unchecked against the spec's vertex order and exactness, and nobody has done it for Turnip that we found]. It would be a Mesa patch, best offered to Banners-Turnip, StevenMXZ or Mesa itself: a Turnip of our own is on the do-not-build list (chain B12.5), and reopening it is the owner's call.
3. **A MiniXS fork that warns instead of stopping** would count, in its own log, how many pipelines need each feature. Those pipelines would still fail. A measurement, not a fix.

**What we expect:** until a driver for the Adreno 830 lists barycentrics, no runtime gets past its start on this phone, with any amount of free memory.

## Better ideas than running LarpCity or MiniXS as they are (10 Dec 2026; all [inferred], none built)

LarpCity was designed for a Windows PC: an x86-64 processor like the console's, and a graphics card with memory of its own. On this phone both assumptions turn against it. Everything is x86-64 code that FEX must translate, the runtime and vkd3d-proton included, and the copies it keeps for a separate graphics card are a second copy in the one memory the phone has. Read in its source at `f6ce6b9`:

| Idea | What changes | Evidence for it | What stands against it |
|---|---|---|---|
| **1. Native runtime, emulated game** | Build the runtime (MiniXS or LarpCity) and vkd3d-proton as ARM64EC / ARM64X, so only the game's own code goes through FEX. The translation of about 95,000 shaders and pipelines, the console API layer and vkd3d-proton then run as native ARM code | The chain's ladder puts a self-built Windows ARM64 program above x64 under FEX (C2.1); GameNative's Proton 11 runs ARM64EC programs (L2.12); vkd3d-proton v3.1 carries its own ARM64X recipe (D2.33). The runtime is Rust, and Rust has an ARM64EC Windows target | The runtime loads the game's x64 code into its own process and patches it; whether that works across the ARM64EC boundary is untried anywhere. A large port: weeks, not days |
| **2. The phone's memory is the console's kind** | The console shares one memory between processor and GPU; so does the phone; a PC does not. LarpCity copies the game's graphics heap into a GPU buffer and watches the game's writes to keep copies fresh. On a shared-memory device the game's own pages could be handed to the GPU as they are (Vulkan `VK_EXT_external_memory_host`, or Direct3D 12's `OpenExistingHeapFromAddress`, which vkd3d-proton builds on it): no second copy, no write watching | LarpCity's FAQ: the console's unified memory is what earlier layers "spent heavy CPU time comparing, guarding, and mirroring"; its source uses write-watch memory (`xmem.rs`, `watch.rs`) and a heap feed (`heapfeed.rs`) | Needs the driver's support (the probe now reads it) and changes to the runtime's core. Textures still need their layout converted, so they stay copies |
| **3. Stop the processor traps** | The game uses instructions only the console's processor has (`clzero` to zero memory "all through a frame", `extrq`, `insertq`, `rdpru`, `monitorx`...). On a PC without one the runtime does it in software after an illegal-instruction exception. Under FEX and Wine each exception costs far more. If FEX runs them itself there is nothing to do; if not, teaching FEX the missing ones is a small, self-contained patch | LarpCity `console_insn.rs`; its own note that guarded memory faults are "far more costly under Wine" | Unknown until the probe reads it (version 8 does) |
| 4. Translate the console's graphics calls straight to Vulkan | Drops Direct3D 12 and vkd3d-proton from the path | One translation less per call and per shader | A rewrite of the runtime's largest part. Not worth starting before 1 to 3 are known |

**Order:** the two probe readings first (10 minutes). Then idea 3 if the probe shows traps, since it is the smallest. Idea 2 is the one aimed at the hardest gate, memory. Idea 1 is the largest gain and the largest job. All of it is work on GPL code that others maintain: changes would go to a fork, with its source published, and none of it makes the game light enough to promise a playable frame rate.

## What can be done now

1. **Mesh shaders (5 minutes, no game):** Edit container › Graphics › Exposed Vulkan Extensions: look for `VK_EXT_mesh_shader`. Then the probe on StevenMXZ's R3 if the AIO lacks it. Remove `VKD3D_SHADER_MODEL` from the container's variables first, so the probe reads shader model 6.6.
2. **Barycentrics:** watch the Turnip builds and Mesa for `VK_KHR_fragment_shader_barycentric` on the Adreno 830; the probe's `barycentrics` line says when a driver gives it. Offering a patch upstream is the owner's call (chain B12.5).
3. **Memory, already:** patch 0041 frees Android's side and logs the game's memory every 30 s; [MEMORY.md](MEMORY.md) lists the runtime's own levers for when the gates pass.
4. **If both gates ever pass:** MiniXS with the Series S profile and MEMORY.md's starting set, as a custom game in GameNative on Wine 7014. An experiment to see how far it starts, not a way to play.

**Legal note.** The publisher enforces its terms against fan ports (chain D1.18). These runtimes are GPL and hold no game material; the risk sits with how a copy of the game is obtained.
