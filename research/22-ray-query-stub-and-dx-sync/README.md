# 22. Inline ray queries on a phone with no ray tracing, and the DirectX DLLs in the prefix: a fourth spec checked

15 Dec 2026. A fourth spec ("Engineering Task (`1.4.3`): Default-ON `dxil-spirv` Inline `RayQuery` No-Hit Lowering (`3.2-f7relax3`), Gamescope `Banners-AIO v27.0.0` Driver Isolation, Vulkan Heap Clamping, Post-`wineboot` `dxgi.dll` Sync, and VKD3D Error Surfacing") quoted a crash of the FSR runner (`vodka.exe`) under Gamescope on the owner's Fold 7 and asked for a VKD3D-Proton build 3 and a GameNative F7 1.4.3. Its log lines are quoted from the spec; the log itself is not in this repository and was not read here. Each claim was checked at its source; what was built is in `kit/vkd3d` (build 3) and `kit/gamenative` (patch 0087). **Nothing here has run on the phone.**

## 1. Result first

- **The ray-query error is real on every driver this phone has.** VKD3D-Proton 3.2 accepts a shader with an inline ray query only at ray tracing tier 1.1, and it grants tier 1.1 only with ray-tracing pipelines as well. No driver here has them, Banners-AIO included. So "Requested rayquery but not exposed by device" followed by `E_INVALIDARG` happens whichever driver runs [doc].
- **VKD3D-Proton 3.2 F7 build 3 runs such a shader as a ray that never hits.** dxil-spirv (the DXIL-to-SPIR-V compiler inside VKD3D-Proton) gets a new switch that turns each ray query into constants: nothing hit, nothing committed, the ray's length the largest float. It is on for any device below tier 1.1 and off on a GPU that has real ray queries. Shadows and occlusion traced this way light everything; reflections that need a hit are missing.
- **Whether this fixes the crash is not known.** The spec links the refused pipeline to the fault at `ntdll.dll+0xdbc08` 38 s in; nothing here shows the link (where the fault is: [report 23](../23-xstate-context-fault/README.md)). Build 3's log line and patch 0087's whole-log scan will show whether the error is gone and whether the crash stays.
- **The spec's fix for Gamescope's driver was not made, because it would break the game's Vulkan.** It asked to start the game with a library path without Gamescope's own folder. Gamescope's Vulkan file names the shim by bare name, and the shim needs the Wayland and xcb libraries in that folder [doc]. The spec's cause, a soname clash, does not fit how libadrenotools loads a driver either [inferred]. Patch 0087 instead reads, before the start, what the shim needs, and puts the shim's own reasons in the trace.
- **The `dxgi.dll` claim: Wine does not do this by itself, but the guard is cheap.** Wine's prefix update never overwrites a DLL that lacks Wine's mark [doc], so `wineboot` alone cannot have put Wine's `dxgi.dll` over DXVK's. Patch 0087 still checks the four DirectX DLLs at every start by that mark, copies the wrapper's again when one is Wine's, and asks Wine to load them native first.
- **The heap clamp and the shim's log line were not made:** they need a rebuilt Gamescope payload, as in report 21.

## 2. The claims, one by one

| Claim in the spec | What the sources say | Verdict |
|---|---|---|
| The crash: `vodka.exe` at `ntdll.dll+0xdbc08`, reading `0x20`, at 38.1 s; 4,200 of 15,102 MB free | Quoted from the owner's log by the spec; the log is not in the repository | **Not checked** [F7, as quoted]. *Checked 15 Dec in [report 23](../23-xstate-context-fault/README.md):* the fault is Wine's `context_x64_to_arm` reading a missing AVX block, guarded in F7 Wine 7031 |
| Its cause: VKD3D-Proton refuses pipelines with inline ray queries ("Requested rayquery but not exposed by device", then `E_INVALIDARG`) | VKD3D-Proton v3.2 `d3d12_device_validate_shader_meta` refuses a shader whose SPIR-V uses `RayQueryKHR` below tier 1.1, with that text. `d3d12_device_determine_ray_tracing_tier` gives tier 1.0 only with ray-tracing pipelines and acceleration structures, and 1.1 only on top of that | **The error confirmed** [doc]; that it causes this crash: **not shown** |
| The shaders come from the Xbox Series build and use DXR 1.1 inline `RayQuery` | Not checked | [report] |
| The fix: lower each ray query to "no hit" in dxil-spirv, on by default; an opt-in for hardware ray queries | Done in build 3 (section 3). On by default below tier 1.1, so a GPU with real ray queries keeps them. The opt-in is `VKD3D_CONFIG=hw_rayquery`, for a driver with `VK_KHR_ray_query` but no pipelines | **Done**, slightly narrower |
| `F7 gamescope driver: … (Gamescope's own Turnip, NOT the picked driver)` in four programs | Patch 0086's own line, quoted by the spec | [F7, as quoted]: the picked Banners-AIO did not load under Gamescope |
| Its cause: `LD_LIBRARY_PATH` plus Android's soname cache return Gamescope's Turnip | libadrenotools loads the picked driver by name into a new linker namespace whose search path is the driver's own folder, and on failure falls back to the phone's own driver, not to a Turnip. The shim loads Gamescope's Turnip only after its own attempt fails or its own checks refuse the driver, and says why on stderr ("gn-vkshim: …") | **Not confirmed** [doc for the code, inferred for the cause]: the shim's lines will name the cause |
| The fix: start the game with `LD_LIBRARY_PATH=<imagefs>/usr/lib:/system/lib64:<proton lib>` | Gamescope's Vulkan file (`adrenotools_gamescope.aarch64.json`) gives `"library_path": "libadrenotools_gamescope.so"`, a bare name the loader finds through `LD_LIBRARY_PATH`; the shim needs `libwayland-client.so` and the xcb libraries from the same folder | **Not done**: the game would find no Vulkan driver at all [doc] |
| `wineboot --init` replaces DXVK's `dxgi.dll` (about 2.75 MB) with Wine's builtin (917,504 B) | Wine's `setupapi/fakedll.c` installs a builtin over a file only when that file is itself one of Wine's (the marks "Wine builtin DLL" or "Wine placeholder DLL" at byte 0x40); otherwise "not a fake dll, not overwriting it" | **Not so for Wine itself** [doc]. A 917,504-byte Wine `dxgi.dll` in the prefix can still come from elsewhere (the container's base layer, an older copy): guarded anyway |
| `WRAPPER_VMEM_MAX_SIZE` is not applied in the shim | As report 21 found: the shim reads no such variable | **Confirmed** [doc]; not fixable without a rebuilt payload |
| `F7 cache:` cannot resolve `LARP_CACHE_DIR=A:\vodka-cache` | 0086 resolved it through the prefix's drive link only and, when the folder was not found, said nothing | **Plausible** [inferred]; now resolved through the container's drive list too, and said when not found |
| The error lines are buried: the symbolizer spends about 19 s on `.pdb` files | Not checked | ai-summary.md section 4 now reads the whole log |

## 3. What changed

**VKD3D-Proton 3.2 F7 build 3** (`3.2-f7relax3`, 9322, prerelease `f7-vkd3d-v3.2-f7relax3-9322-run18`): `kit/vkd3d/patches-3.2/0003` and `patches-3.2/dxil-spirv/0001`. The dxil-spirv patch adds a `StubRayQuery` quirk: acceleration structures declare nothing, their handle is 0, and every ray-query operation becomes a constant (`Proceed` false; committed status and candidate type 0; `CommittedRayT` and `CandidateTriangleRayT` the largest float; other values 0 or false). No `RayQueryKHR` capability is emitted. VKD3D-Proton sets the quirk for any device below tier 1.1 unless `hw_rayquery`; the quirk enters the shader cache key. One INFO line: `F7: build 3.2-f7relax3, ray_query=<0|1>, ray tracing tier …, stub_rayquery on|off, relax_wave_size on|off, heap0 <N> MiB`.

Checked on the bench: three DXC 1.8 test shaders (a compute shader with a whole `Proceed` loop and every getter, one reaching its acceleration structure through `ResourceDescriptorHeap`, a pixel shader), each in four binding modes. With the quirk every conversion succeeds, passes `spirv-val` for Vulkan 1.3 and holds no ray-query instruction; the GLSL read back shows the loop as `if (false)` and the ray length as 3.4028e38. Without it the output is byte-identical to stock dxil-spirv. Stock dxil-spirv's own output for the heap shader fails `spirv-val`, the stubbed one passes.

**GameNative F7 patch 0087, version 1.4.3** (`kit/gamenative/README.md`): pins build 3; the `F7 dxgi` check and overrides; the cache path through the drive list; the Gamescope preflight (`libadrenotools.so` on the library path, the two hook libraries, the driver file and its soname); the shim's `gn-vkshim:` lines in the trace; the shim's full log armed for the next start after a miss; the whole-log scan in ai-summary.md section 4; launch arguments on one line.

## 4. The acceptance list, and what will show each item

| Item | Where to look after one start | Expected |
|---|---|---|
| `app: app.gamenative.f7 1.4.3` | `launch-trace.txt` | Yes |
| `VKD3D 3.2-f7relax3 (stub_rayquery=default_on, relax_wave_size=default_on)` | `launch-trace.txt`: `F7 vkd3d: synced d3d12core.dll (…, relax_wave_size=default_on, stub_rayquery=default_on) from 3.2-f7relax3 …`, then `F7 vkd3d driver: build 3.2-f7relax3, …, stub_rayquery=on, …` | Both, with VKD3D 3.2 picked |
| `F7 dxgi: synced native dxgi.dll` | `launch-trace.txt` | `F7 dxgi: synced native dxgi.dll, d3d12.dll, d3d12core.dll (…)`; if one was Wine's, a line before it says so and that it was copied again |
| `F7 cache:` refreshes `A:\vodka-cache\pipelines` once | `launch-trace.txt` | Once, on the first start with build 3 (its `d3d12core.dll` changes the mark) |
| The picked driver mapped, `subgroup=[32..64]`, `heap0=2048MiB` | `F7 gamescope driver: mapped …`, `F7 vkd3d driver: …` | Not predicted. If Gamescope's Turnip still runs, the preflight line and the `F7 vkshim` lines (with the shim's full log on the start after) give the reason. `heap0` will be the driver's own size: nothing here clamps it |
| Zero rayquery errors | ai-summary.md section 4 | Zero with build 3 in place |
| Zero `ntdll+0xdbc08` crashes; over 2 min of play | `ai-summary.md`, play | Unknown (section 1) |

## 5. Not checked

- Anything on a device.
- The crash's link to the ray-query error, the source of the 917,504-byte `dxgi.dll`, and the runner's use of ray queries.
- Real ray queries with `hw_rayquery`: no driver here is known to offer `rayQuery` without ray-tracing pipelines.

## Sources

- VKD3D-Proton v3.2 (`16ff748b`): `libs/vkd3d/device.c` (`d3d12_device_validate_shader_meta`, `d3d12_device_determine_ray_tracing_tier`), `libs/vkd3d-shader/dxil.c` (the quirk table), `libs/vkd3d/device_workarounds.c`.
- dxil-spirv at `7ce4a2d` (VKD3D-Proton v3.2's submodule): `opcodes/dxil/dxil_ray_tracing.cpp`, `dxil_converter.cpp`.
- DirectXShaderCompiler v1.8.2505.1 (Linux release), for the test shaders.
- Wine master, `dlls/setupapi/fakedll.c` (`is_fake_dll`, `create_dest_file`).
- libadrenotools (bylaws, `8fae8ce`): `src/driver.cpp`, `src/hook/hook_impl.cpp`.
- GameNative's `gamenative-drm` (`38a73dc`): `icd_shim/src/lib.rs`; Gamescope payload 20261213.3 (report 21).
