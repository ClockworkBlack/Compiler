# F7 VKD3D-Proton: DirectX ray tracing without ray-tracing pipelines

A test build of vkd3d-proton v3.1 (`4522cc1`) with one patch, for the Xbox Series runtimes of [`kit/xbox-series`](../xbox-series/README.md). **It has not run on the phone.**

## Why

The phone's Turnip (Banners-AIO v27 r2) lists acceleration structures and ray queries but no ray-tracing pipelines (the probe, 10 Dec 2026). Stock vkd3d-proton reports DirectX ray tracing only with pipelines, so the runtimes stop at their start check. They trace rays inline, which needs no pipelines.

## What patch 0001 changes

- The acceleration-structure features are asked of the driver without the pipeline extension.
- With acceleration structures, ray queries and the vertex formats of tiers 1.0 and 1.1, and no pipelines, the device reports **ray tracing tier 1.1**.
- Building, copying and binding acceleration structures follow the new check; `DispatchRays`, ray-generation pipeline layouts and the ray-tracing shader stage keep the old one and stay off.
- A driver that has pipelines takes the old paths unchanged.

## Build

The workflow **F7 VKD3D-Proton build** (`.github/workflows/f7-vkd3d.yml`) runs on a push that changes `kit/vkd3d`. It builds x64 only and packs `vkd3d-proton-f7-ray-query-v3.1-<code>.wcp` (`d3d12.dll`, `d3d12core.dll`, `profile.json`), kept as the artifact **f7-vkd3d** and on `refs/builds/f7-vkd3d` with the patch and the upstream commit beside it. vkd3d-proton is LGPL-2.1-or-later.

## Try it (no game needed)

1. GameNative F7 › Settings › Emulation › **Contents Manager** › import the `.wcp`.
2. In the probe's container: Edit container › Graphics › **VKD3D Version** › `v3.1-f7-rayquery-9001`; driver Banners-AIO v27.
3. Play the probe (`kit/wine/tools/d3d12probe`, version 6). In its report, the first device section's line `ray tracing tier` should read **1.1** (it read 0.0 with the stock build).

Use this version only in containers for the probe and the Xbox Series runtimes. Leave GTA V on its stock 3.1: a game that sees ray tracing may switch it on.

## What it does not show

Whether a runtime's first 3D scene works: `rayTraversalPrimitiveCulling` stays off, and whether the runtimes ever call `DispatchRays` is unread. Memory, about 95,000 pipelines and speed stand as before.

## ARM64X package (10 Dec 2026)

The same workflow's `arm64x` job builds the patched vkd3d-proton by upstream's recipe (`build-arm64x.txt`, llvm-mingw 20260908) and packs `vkd3d-proton-f7-arm64x-v3.1-<code>.wcp` (`system32`: ARM64X `d3d12.dll`, `d3d12core.dll`; `syswow64`: x86), on `refs/builds/f7-vkd3d-arm64x`. The CI log shows both DLLs as `COFF-ARM64X` (machine 0xA64E) with ARM64 and ARM64EC code maps. **Not run on the phone.** Only an ARM64 or ARM64EC program loads it natively; x86 games under FEX use the x64 package. Test it with the ARM64EC probe (`f7d3d12probe-arm64ec.exe`, probe version 10): import the `.wcp`, set VKD3D Version to `v3.1-f7-arm64x-9001`, run the probe; the report line "Probe code: native ARM64EC" confirms the build, and the device sections show whether d3d12 loaded.

## relax_wave_size on VKD3D-Proton 3.2 (15 Dec 2026)

`patches-3.2/0001` (on `v3.2`, `16ff748b`). A game's compute shader can demand a wave size with SM 6.6 `[WaveSize(32)]`. When an Adreno's subgroups are all 64 wide, stock VKD3D-Proton refuses that shader ("Required WaveSize range [32, 32], but supported range is [64, 64]"), and the game crashes after the failed `CreateComputePipelineState` (report 19). With the patch:

- the check warns, at most eight times, and lets the shader through;
- the pipeline sets no required subgroup size, so the driver runs the shader at its own size.

It is on by default; `VKD3D_CONFIG=no_relax_wave_size` turns it off. **The risk:** a shader written for exactly 32 lanes may compute wrong results (a picture error) where stock crashes. It spends one reserved config bit.

Built here with mingw-w64 13 (x64, 15 Dec): `d3d12core.dll` 6,279,168 bytes, `d3d12.dll` 167,936. The workflow builds the x64 and ARM64X packages: `vkd3d-proton-3.2-f7relax-x64-9320.wcp` and `vkd3d-proton-3.2-f7relax-arm64x-9320.wcp`. A run by hand with *publish_release* attaches both to a prerelease. GameNative F7 patch 0085 fetches them from there on the phone. **Not run on the phone.**

**Published (run 12, 15 Dec):** prerelease `f7-vkd3d-v3.2-f7relax-9320-run12`. Both packages were downloaded and checked: their profiles, machine types and the switch's name in `d3d12core.dll`. Patch 0085 pins them by these SHA-256 values:

| Package | Bytes | SHA-256 |
|---|---|---|
| `vkd3d-proton-3.2-f7relax-x64-9320.wcp` (versionName `3.2-f7relax`) | 2,137,694 | `652f1d71d3bacad8b11cd032b9eb5dea8178b349033d7e5a407d90694f6eef87` |
| `vkd3d-proton-3.2-f7relax-arm64x-9320.wcp` (versionName `3.2-f7relax-arm64x`) | 4,318,490 | `f53fd853a8923c235965c4b44a6d92665cf95e278e6eae57c0eeafd49974b6c9` |

A new release under another tag needs a new patch to the app's pins.

## Build 2: the wave32 quirk first, and a line that names the driver (15 Dec 2026)

`patches-3.2/0002`, on top of 0001. Three changes:

- **Upstream's own fix comes first.** VKD3D-Proton 3.2 already has a quirk for ARC Raiders and a few other games (`699aa4df`, 27 Oct 2026): when a `[WaveSize(32)]` compute shader's thread group has 32 threads, the shader is compiled so that it sees 32 lanes on a 64-wide GPU, and is accepted. Build 2 gives that quirk to every game while `relax_wave_size` is on. Such a shader then runs correctly, not just without a crash. Only a shader outside that case falls to `relax_wave_size`.
- **The relax message shows by default** (INFO level; build 1 wrote it at WARN, which VKD3D-Proton's default log level hides).
- **One line names the driver:** `F7: driver "<name>" (<info>), subgroup sizes [min, max], required-size stages 0x…, relax_wave_size on|off.` GameNative F7 patch 0086 copies it to the launch trace as `F7 vkd3d driver`. Under Gamescope it shows whether the picked driver ran: Banners' A8xx Turnip reports [32, 64], Mesa's own [64, 64].

`VKD3D_CONFIG=no_relax_wave_size` turns the quirk and the relaxation off together.

**Published (run 15, 15 Dec):** prerelease `f7-vkd3d-v3.2-f7relax2-9321-run15`. Both packages were downloaded and checked (`sha256sum -c`, profiles, machine types, the three strings). Patch 0086 pins them:

| Package | Bytes | SHA-256 |
|---|---|---|
| `vkd3d-proton-3.2-f7relax2-x64-9321.wcp` (versionName `3.2-f7relax2`) | 2,139,219 | `a4ffa0ee250aa1b3daa4ebe7946e0e6e5874b7e3135d56a54baa2cffbd4ad48a` |
| `vkd3d-proton-3.2-f7relax2-arm64x-9321.wcp` (versionName `3.2-f7relax2-arm64x`) | 4,321,837 | `d3825b17cb192d35f22179ed01c677352e97645f33bcb17e54c348055a898f68` |

**Not run on the phone.**

## Build 3: stub_rayquery, a ray query that never hits (15 Dec 2026)

`patches-3.2/0003` plus `patches-3.2/dxil-spirv/0001`, which the workflow applies inside VKD3D-Proton's `subprojects/dxil-spirv` before the other patches.

- **Why.** VKD3D-Proton 3.2 accepts a shader with an inline ray query (DirectX Raytracing 1.1, `RayQuery`) only at ray tracing tier 1.1, and its tier 1.1 also needs ray-tracing pipelines (`device.c`, `d3d12_device_determine_ray_tracing_tier`). No driver on this phone has them, Banners-AIO included, so such a pipeline fails with `Requested rayquery but not exposed by device.` and `E_INVALIDARG` on every driver.
- **What it does.** Below tier 1.1, the device sets dxil-spirv's new `StubRayQuery` quirk. Each ray query then compiles to constants: `Proceed` false, nothing committed (status 0), candidate type 0, ray T `FLT_MAX`, every other value 0 or false; acceleration structures declare nothing, and no `RayQueryKHR` capability is emitted. The shader runs as if every ray missed. That is right for shadow and occlusion rays, which then light everything. It is wrong for anything that needs a hit (reflections, some AO). On a GPU with tier 1.1 nothing changes.
- **The switch.** `VKD3D_CONFIG=hw_rayquery` keeps real ray queries on a driver with `VK_KHR_ray_query` but no ray-tracing pipelines, and warns once. Untested; no driver on this phone is known to offer `rayQuery` without pipelines.
- **The cache.** The quirk is part of VKD3D-Proton's shader interface key, so a pipeline cache made by build 2 is not reused by build 3.
- **One line:** `F7: build 3.2-f7relax3, ray_query=<0|1>, ray tracing tier 0x…, stub_rayquery on|off…, relax_wave_size on|off, heap0 <N> MiB.` `heap0` is the first device-local heap as the driver reports it: a size clamp in the Gamescope shim (not in this build) would show here.
- **Tested on the bench, not on the phone.** dxil-spirv's own CLI with the quirk, on three DXC 1.8 shaders (a compute shader with a full `Proceed` loop and every getter, one using `ResourceDescriptorHeap`, a pixel shader), in four binding modes: every conversion passes `spirv-val` for Vulkan 1.3 and holds no ray-query instruction. Without the quirk the output is byte-identical to stock. VKD3D-Proton x64 builds with no warnings.

**Published (run 18, 15 Dec):** prerelease `f7-vkd3d-v3.2-f7relax3-9322-run18`. Both packages were downloaded and checked (`sha256sum -c`, profiles, machine types, the build line and `hw_rayquery` in `d3d12core.dll`). GameNative F7 patch 0087 pins them. The release lacks the dxil-spirv patch as a file of its own (the workflow attaches it from the next run on); it is in this repository at the release's commit.

| Package | Bytes | SHA-256 |
|---|---|---|
| `vkd3d-proton-3.2-f7relax3-x64-9322.wcp` (versionName `3.2-f7relax3`) | 2,139,586 | `f7b2493edb9b2035616b16ae92861473d87dc2839d83465bc7635063fb40e212` |
| `vkd3d-proton-3.2-f7relax3-arm64x-9322.wcp` (versionName `3.2-f7relax3-arm64x`) | 4,319,154 | `68f351ca8b96ededa99972df47118ccd99b1ae8aff32eb565d82eb82d0d53e5f` |

**Not run on the phone.** [Report 22](../../research/22-ray-query-stub-and-dx-sync/README.md) has the checks.

## Build 4: mesh shaders for LARP, and a reason before each refusal (15 Dec 2026)

`patches-3.2/0004`, on top of 0001–0003. Version `3.2-f7relax4`, versionCode 9323.

- **Why.** In the 7036 run of 15 Dec, Banners-AIO (Mesa 27.0.0-devel) listed `VK_EXT_mesh_shader`, yet LARP logged `host device: mesh shaders supported=false` [F7]. VKD3D-Proton 3.2 turns mesh shaders off on any GPU that lacks `VK_KHR_fragment_shader_barycentric` (`device_workarounds.c`, a global Unreal Engine 5 workaround; upstream issue #3573), and no driver on this phone has that extension. LARP emulates barycentrics itself, so the workaround only takes mesh shaders away from it.
- **What it does.**
  - `vodka.exe` and `larp.exe` get `MESH_SHADER_WITHOUT_BARYCENTRICS` in the application database, as `AlanWake2.exe` has upstream.
  - `VKD3D_CONFIG=force_mesh_shaders` keeps mesh shaders for any program; `no_force_mesh_shaders` turns the workaround back on, the two LARP programs included.
  - D3D12 reports mesh shader tier 1 only when the driver has both mesh and task shaders. Whether Banners' emulated mesh path offers task shaders is not known yet; the build line shows it.
- **A reason before each `E_INVALIDARG`.** GameNative runs VKD3D-Proton at `VKD3D_DEBUG=err`, so a `WARN` never reaches the log. Every message that explains a refused root signature or pipeline is raised to `ERR` and starts `F7 refused (E_INVALIDARG):`; the four returns with no message get one. 30 lines in `state.c` and `device.c`. The game itself sees the same result as before.
- **One line, now at ERR:** `F7: build 3.2-f7relax4, mesh shader tier 0x…, (mesh 0|1, task 0|1), barycentrics native|emulated|none, ray_query=…, ray tracing tier 0x…, stub_rayquery …, relax_wave_size …, heap0 <N> MiB.` The driver line of build 2 is at ERR too, so GameNative F7 can copy both to the launch trace without changing the log level.
- **What to look for.** In `wine-console.log`: `F7: mesh shaders kept without barycentrics` and a build line with `mesh shader tier 0x1`; in LARP's own output, `mesh shaders supported=true`. If the build line reads `task 0`, the tier stays 0 and LARP still says false: then the driver is the limit, not VKD3D-Proton.

**Published (run 21, 15 Dec):** prerelease `f7-vkd3d-v3.2-f7relax4-9323-run21`, built with no compiler warnings. Both packages were downloaded and checked (`sha256sum -c`, profiles, machine types; in each `d3d12core.dll` the build line, the mesh marker, the `vodka.exe` entry and the refusal messages). GameNative F7 patch 0093 pins them:

| Package | Bytes | SHA-256 |
|---|---|---|
| `vkd3d-proton-3.2-f7relax4-x64-9323.wcp` (versionName `3.2-f7relax4`) | 2,139,142 | `71bb5cc3f9e7165707d2c47ea46af0265796b4db699838fd437b14d995a02002` |
| `vkd3d-proton-3.2-f7relax4-arm64x-9323.wcp` (versionName `3.2-f7relax4-arm64x`) | 4,320,438 | `940409d77ac9e7a19b655d3823a7356e6185b0110567f4182ce3240db5a35e5a` |

**Not run on the phone.**

## Build 5: the game's own memory is used, or the call fails (16 Dec 2026)

`patches-3.2/0005`, on top of 0001–0004. Version `3.2-f7host5`, versionCode 9324. The middle layer of the single-copy memory project ([kit/turnip/README.md](../turnip/README.md), patch 0002).

- **Why.** Direct3D 12 lets a program hand over memory it already holds as a heap (`ID3D12Device3::OpenExistingHeapFromAddress`), so the GPU reads it where it is. VKD3D-Proton 3.2 does this with the Vulkan extension `VK_EXT_external_memory_host`. Where the driver lacked the extension, or refused the memory, 3.2 quietly gave the GPU other memory and still reported success, with the program's pointer as the heap's address (upstream `563eb6ca`) [doc]: the program writes one memory and the GPU reads another.
- **What it does.** For a pointer the program passed in, the call now fails with `E_INVALIDARG` when the driver has no such extension, when the pointer or size is not a multiple of the driver's alignment, when the driver's own answer (`vkGetMemoryHostPointerPropertiesEXT`, which 3.2 never asked) offers no memory type the buffer accepts, or when the driver refuses. The memory type is taken from that answer. The quiet second allocation stays only for write-watch heaps, whose memory VKD3D-Proton allocates itself, and under `VKD3D_CONFIG=host_import_fallback` (the option's string in `config_flag_decl.h`; `USE_HOST_IMPORT_FALLBACK` is only the flag's name in the code).
- **What the log shows** (at ERR, so GameNative's log level shows it): the build line ends `…, heap0 <N> MiB, host memory import offered by the driver|not offered by the driver.`; the first import that works writes `F7: host memory import works: …` once; each refusal writes a line starting `F7: host memory` or `F7: OpenExistingHeapFromAddress1`.
- **Nothing else changes.** No game opens such heaps today; the runner will, in a later build. The probe (version 3, `kit/wine/tools/d3d12probe`) tests it without a game.

**Published (run 24, 16 Dec):** prerelease `f7-vkd3d-v3.2-f7host5-9324-run24`. Both packages were downloaded and checked (`sha256sum -c`; the x64 `d3d12core.dll` holds the build line `F7: build 3.2-f7host5`, the first-import line and the refusal messages). GameNative F7 patch 0102 (app 1.4.17) pins them and puts build 5 over any 3.2 at every start:

| Package | Bytes | SHA-256 |
|---|---|---|
| `vkd3d-proton-3.2-f7host5-x64-9324.wcp` (versionName `3.2-f7host5`) | 2,140,337 | `55071d79e01af169ee7db0915df162e3117a539a5475d18d19b13a524cb264a4` |
| `vkd3d-proton-3.2-f7host5-arm64x-9324.wcp` (versionName `3.2-f7host5-arm64x`) | 4,326,352 | `18c2acb7312ca377fdf795336bef63133590381d8faa329c0f36d6902d888d0a` |

**Not run on the phone.**

## Build 6: fewer kept command buffers, and the same build number as build 5 (17 Dec 2026)

`patches-3.2/0006`, on top of 0001–0005. Version `3.2-f7host6`, versionCode 9326.

- **Why.** The Turnip census showed the command-stream memory (`cs`) climbing about 85 MB a minute in a run of 17 Dec (the runner session's f7.5 run, 03:30 UTC). VKD3D-Proton keeps up to 256 reset command buffers in each command allocator and resets their pools without releasing memory, on purpose (`d3d12_command_allocator_reset_command_pool`) [doc]. Mesa keeps a freed command buffer on its pool's free list, with its command-stream memory, until the pool is trimmed or destroyed (`vk_command_pool.c`) [doc]. A title that keeps many allocators therefore holds many command buffers' memory [inferred]. Turnip F7mem5 counts them (`command buffers made, live`).
- **What it does.** `VKD3D_F7_CMD_RECYCLE=<n>` (the game's menu › **Edit container › Environment › +**) keeps at most `n` reset command buffers per allocator, frees the rest and trims the pool, so the driver gets their memory back. Unset, nothing changes. Every new high of 16, 32, 64 … allocators alive writes `F7: N command allocators alive (a new high).` A set limit writes one `F7: command allocators keep at most …` line, then `F7: N reset command buffers freed past the limit so far.` each time the total passes a power of two from 1,024. All at ERR, which GameNative's log level shows. The build line reads `F7: build 3.2-f7host6`.
- **Cost of a low limit.** A command buffer freed this way is made again on the next frame that needs it: more CPU work per frame. Start at 32, not 0.
- **The saved pipelines stay.** VKD3D-Proton stamps every pipeline blob with `vkd3d_build` and refuses a blob from any other build (`D3D12_ERROR_DRIVER_VERSION_MISMATCH`, `cache.c`) [doc]. `vkd3d_build` is `git describe --always --abbrev=15 --dirty=0`: 15 hex digits of the patched commit, plus a `0` when the tree is dirty, which the patched dxil-spirv submodule always makes it. The kit's CI applies its patches with `git am`, so every rebuild gets a new value; a plain rebuild would make the runner compile every pipeline again. The workflow's `pin_build_x64` and `pin_build_arm64x` inputs (now the defaults) set it to build 5's: `103f65795a857990` for x64 (seven `movabs` of it in build 5's `d3d12core.dll`; run 24's log, `103f6579`) and `a2ef039064268740` for ARM64X (run 24's log, and ten matching instruction sequences in its `d3d12core.dll`). `none` turns a pin off. Nothing in 0006 changes a shader or a pipeline, so a pinned build 6 reads build 5's blobs as its own.
- **What the app does with it.** App 1.4.17 and later (patch 0102) put build 5 over any 3.2 at every start, so build 6 runs only once an app ships it. The app's pipeline guard (0104) keys its cache mark on `d3d12core.dll`'s SHA-256 as well, so the first start on build 6 deletes `pipelines/` unless `F7_KEEP_PIPELINES=1` is set, or the app maps build 6's DLL to build 5's.

**Published (run 31, 17 Dec):** prerelease `f7-vkd3d-v3.2-f7host6-9326-run31`. Both packages were downloaded and checked (`sha256sum -c`). The x64 `d3d12core.dll` holds `F7: build 3.2-f7host6` and `VKD3D_F7_CMD_RECYCLE`, and the pinned number the same way build 5's does (seven `movabs $0x103f65795a857990`); the ARM64X one has build 5's ten instruction sequences for `a2ef039064268740`. `d3d12core.dll`'s SHA-256: x64 `7aa1b0c61a3225e878610f37c54eff4971b4b295e50ff28ef95ead94fa8c9b0a`, ARM64X `2d27dc206bd7b8f47a8a023c992fe89ad39f5e2b8b9ca98a021f6ce0bbdf6229`. **Run 29's prerelease (`…-9325-run29`) is withdrawn:** it pinned the 15-digit form, so it would refuse build 5's blobs. Do not install it.

| Package | Bytes | SHA-256 |
|---|---|---|
| `vkd3d-proton-3.2-f7host6-x64-9326.wcp` (versionName `3.2-f7host6`) | 2,141,046 | `1d9e928b3213b86f798084cf6e8680e4eb6b415bad14a4eea7b11aedce32ca53` |
| `vkd3d-proton-3.2-f7host6-arm64x-9326.wcp` (versionName `3.2-f7host6-arm64x`) | 4,322,808 | `41ac3e02d1472d9a967c56be50380388671484130a035bd377956ecba4a8ea34` |

**Not run on the phone.**


## Build 10: override only the programs in a folder (19 Dec 2026)

`patches-3.2/0009`, on top of 0001–0008. Version `3.2-f7host10`, the same pinned `vkd3d_build` as builds 5–9, so the saved pipelines stay.

- **Why.** VKD3D-Proton's own `VKD3D_SHADER_OVERRIDE` has the same trap as the dump: it turns on `pipeline_library_ignore_spirv` for every program (`device_workarounds.c`), which would bring back the 03:06 run's 405 s hold and its world-entry crash. The speckle fix is a replacement for one or a few programs.
- **What it does.** `VKD3D_F7_OVERRIDE_DIR` names a folder of replacement SPIR-V, each file named `<16-digit hash>.spv` (the dump's names). The programs found there skip the pipeline library and take the file; `VKD3D_F7_OVERRIDE_HASHES`, if set, names them instead of the folder's listing. Every other program loads as before. Lines at ERR: `F7: overriding N named programs from <dir> (...): <hashes>` once, `F7: override <hash> (.spv, N bytes) from <dir>` for each one taken, and `F7: override <hash>: cannot read …; the translation is used` when a file is missing or under 16 bytes. With `VKD3D_SHADER_OVERRIDE` set, the stock path also runs, as before. The dump of build 9 is kept and works beside it. The build line reads `F7: build 3.2-f7host10`.
- **Checked.** The three changed files compile without a warning under VKD3D-Proton's own flags (`-Wall -Wextra -Wdeclaration-after-statement`). The override code, run alone with a folder of test files, listed the right hashes, took the named file, left other programs alone, and fell back on a file under 16 bytes [other: this container].
- **The cache.** A replaced program is not stored in VKD3D-Proton's cache (`cache.c` skips `META_FLAG_REPLACED`), and its SPIR-V differs, so Turnip compiles it once and keeps it under its own key; every other pipeline keeps its blob [inferred from the code].

**Published (run 44, 19 Dec):** prerelease `f7-vkd3d-v3.2-f7host10-9330-run44`. Both packages were downloaded and checked (`sha256sum -c`): x64 `vkd3d-proton-3.2-f7host10-x64-9330.wcp` `bc5680ad660d84fe1638fd898879f9cdb2abd199afe68cbe12db98d17b64e330`, ARM64X `661ff702bcbbae0d07d3273b9729daef91862852031a7479d645600707908b13`. Each `d3d12core.dll` holds `F7: build 3.2-f7host10`, `VKD3D_F7_OVERRIDE_DIR` and `VKD3D_F7_DUMP_HASHES`, and the x64 one carries build 5's number (seven `movabs $0x103f65795a857990`). `d3d12core.dll`'s SHA-256 begins x64 `439b2fe63be4f944`, ARM64X `syswow64` `0031d498ab527e39`; app 1.4.31 (patch 0116) keys them as build 5's. Run 43, a push build with the default label, was cancelled. Not yet run on the phone.

## Build 9: dump only the programs named (19 Dec 2026)

`patches-3.2/0008`, on top of 0001–0007 (build 8, the barycentric key change, was never published and is not in it). Version `3.2-f7host9`, versionCode 9329, the same pinned `vkd3d_build` as builds 5–7, so the saved pipelines stay.

- **Why.** `VKD3D_SHADER_DUMP_PATH` dumps every program and turns on `pipeline_library_ignore_spirv`, so every program is translated again. In the 03:06 UTC run of 19 Dec, with the dump in Download (Android's FUSE storage), pipeline creation became about 200 times slower (the gpu session's reading: 405 s held against 5 s), and the title crashed at world entry [F7]. The speckle work needs the SPIR-V of only a handful of programs.
- **What it does.** `VKD3D_F7_DUMP_HASHES` names up to 64 programs by their 16-digit hash (the FNV-1 of the DXBC/DXIL container: the `F7 shader:` lines' hash, the runner's `host container fnv1=`, the dump's file names), separated by commas. `VKD3D_F7_DUMP_DIR` is the folder their `<hash>.dxil` and `<hash>.spv` go to; VKD3D-Proton does not create it. A pipeline that holds a named program skips the pipeline library and is translated again, so its files are written. Every other pipeline loads as before. Lines at ERR: `F7: dumping N named programs to <dir>` once, and `F7: dumping program <hash> (.spv, N bytes)` for each file. With `VKD3D_SHADER_DUMP_PATH` set, that variable wins, as before. The build line reads `F7: build 3.2-f7host9`.
- **The cache.** The re-made SPIR-V is the same as the stored one: the shader interface key holds no configuration flags (`vkd3d_compute_shader_interface_key`). So Turnip's cache key is the same, and the runner's blobs should still be used [inferred from the code].

**Published (run 41, 19 Dec):** prerelease `f7-vkd3d-v3.2-f7host9-9329-run41`. Both packages were downloaded and checked (`sha256sum -c`). Each `d3d12core.dll` holds `F7: build 3.2-f7host9` and `VKD3D_F7_DUMP_HASHES`, and the x64 one carries build 5's number (seven `movabs $0x103f65795a857990`). `d3d12core.dll`'s SHA-256 begins x64 `6aeb3382f3b951a9`, ARM64X `syswow64` `8e3597fb47bc008c`; app 1.4.30 (patch 0115) keys them as build 5's. Run 40, a push build with the default label, was cancelled.

| Package | Bytes | SHA-256 |
|---|---|---|
| `vkd3d-proton-3.2-f7host9-x64-9329.wcp` (versionName `3.2-f7host9`) | 2,143,224 | `ae1481bebafd9afb8cc81fb92f1b78f3106b8ffcba11dfe1865d1745da8cdf8e` |
| `vkd3d-proton-3.2-f7host9-arm64x-9329.wcp` (versionName `3.2-f7host9-arm64x`) | 4,335,425 | `7250688fa91e2840b6afa351bd1af40dad86cadfd6da5ea9b235caa1cd172093` |

**Ran on the phone** (19 Dec). At 04:03 UTC the build and start lines were there, every pipeline was kept and the hold was 6.9 s, but the title crashed in the load before any named program was made. At 04:17 UTC all eight were dumped (16 files) at world entry, with a 6.4 s hold and every pipeline kept [F7].

## Build 7: each shader's hash beside its SPIR-V module (17 Dec 2026)

`patches-3.2/0007`, on top of 0001–0006. Version `3.2-f7host7`, versionCode 9327, the same pinned `vkd3d_build` as builds 5 and 6, so the saved pipelines stay.

- **Why.** Turnip's shader census (patch 0007) lists about 530 shaders that spill to private memory in a run (17 Dec, 06:33 UTC [F7]: 274 compute, 257 fragment), each under the driver's own key, with no program name. Its name line needed `VKD3D_CONFIG=debug_utils` and a module handle; no run logged one.
- **What it does.** One line per shader module, at ERR: `F7 shader: CS hash 62593a89177a9c8b module 1a2b3c4d5e6f7081 (from SPIR-V, #12).` The hash is VKD3D-Proton's FNV-1 of the DXBC/DXIL container (the runner's `host container fnv1=`; the file names `VKD3D_SHADER_DUMP_PATH` writes). The module is the first 8 bytes of the SPIR-V module's identifier, on Mesa the BLAKE3 of the SPIR-V, the same bytes Turnip F7 patch 0008 prints. `by identifier` marks a pipeline loaded from VKD3D-Proton's pipeline library by identifier. Logged once per hash and module pair, for every stage. `VKD3D_F7_SHADER_NAMES=0` turns it off. The build line reads `F7: build 3.2-f7host7`.
- **The join.** Runner program → `host container fnv1` → this line's hash → module → Turnip's `shader of pipeline <stage> module <same 16 hex> … key <16 hex>` line → that shader's registers, waves and spills.
- **Cost.** A few thousand lines a session in the Wine console log; no shader, pipeline or blob changes.

**Published (run 36, 17 Dec):** prerelease `f7-vkd3d-v3.2-f7host7-9327-run36`. Both packages were downloaded and checked (`sha256sum -c`); both `d3d12core.dll` files hold `F7: build 3.2-f7host7`, the `F7 shader:` line and `VKD3D_F7_SHADER_NAMES`; the x64 one carries build 5's number as builds 5 and 6 do (seven `movabs $0x103f65795a857990`), and the run log shows both pins (`103f65795a857990`, `a2ef039064268740`). `d3d12core.dll`'s SHA-256 begins x64 `6a93793376a35fc5`, ARM64X `3896b68bf356c2a2`; app 1.4.27 (patch 0112) keys them as build 5's.

| Package | Bytes | SHA-256 |
|---|---|---|
| `vkd3d-proton-3.2-f7host7-x64-9327.wcp` (versionName `3.2-f7host7`) | 2,141,652 | `eec3f89405d6cd82f4cb12d92fabbbe72ea241b7a6930875c5d8d159decb12a1` |
| `vkd3d-proton-3.2-f7host7-arm64x-9327.wcp` (versionName `3.2-f7host7-arm64x`) | 4,324,494 | `21022c76b1a2725575f65dfdf523ea2f1e3700049b424557f619006e492eaaac` |

**Not run on the phone.**
