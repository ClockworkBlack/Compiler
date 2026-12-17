# 15 Dec: inline ray queries stubbed in VKD3D-Proton 3.2 F7 build 3, and GameNative F7 1.4.3

Facts from [report 22](../../research/22-ray-query-stub-and-dx-sync/README.md), in the chain's form. Staged, not in the chain. IDs use an RQ prefix (RQD data, RQL logic, RQO open items).

**Result first.**
- VKD3D-Proton 3.2 refuses inline ray queries on every driver this phone has; build 3 runs them as a ray that never hits.
- The spec's library-path fix for Gamescope would break the game's Vulkan and was not made; patch 0087 reads what the shim needs and its reasons instead.
- Wine's prefix update does not overwrite DXVK's `dxgi.dll`; patch 0087 checks the DirectX DLLs anyway.
- Compiled, rule-tested and bench-checked; not run on the phone.

## Data

| ID | Data | Label | Source | Belongs to |
|---|---|---|---|---|
| RQD1 | VKD3D-Proton v3.2: a shader whose SPIR-V uses `RayQueryKHR` is refused below ray tracing tier 1.1 ("Requested rayquery but not exposed by device"); tier 1.0 needs ray-tracing pipelines and acceleration structures, tier 1.1 adds `rayQuery` on top | [doc] | report 22, section 2; `device.c` | link 15 |
| RQD2 | A run of the FSR runner under Gamescope, quoted by the spec: `vodka.exe` faulted at `ntdll.dll+0xdbc08` (read of `0x20`) at 38.1 s, with the rayquery error in the log and patch 0086's line "Gamescope's own Turnip, NOT the picked driver". The log itself is not in the repository | [F7] (as quoted) | report 22, section 2 | link 15; link 16 |
| RQD3 | `kit/vkd3d/patches-3.2/0003` and `dxil-spirv/0001`: dxil-spirv's `StubRayQuery` quirk (each ray query a constant: no hit, nothing committed, ray T `FLT_MAX`; no `RayQueryKHR`), set for any device below tier 1.1 unless `VKD3D_CONFIG=hw_rayquery`; a line "F7: build 3.2-f7relax3, ray_query=…, stub_rayquery …, heap0 … MiB". Prerelease `f7-vkd3d-v3.2-f7relax3-9322-run18`. On three DXC test shaders in four binding modes every stubbed conversion passes `spirv-val` and holds no ray-query instruction; without the quirk the output is stock's, byte for byte | [doc] | report 22, section 3; kit/vkd3d | link 15 |
| RQD4 | Gamescope's Vulkan file gives its shim by bare name (`libadrenotools_gamescope.so`), and the shim needs `libwayland-client.so` and the xcb libraries from Gamescope's library folder | [doc] | report 22, section 2 | link 12; link 16 |
| RQD5 | Wine's `setupapi/fakedll.c` installs over a file only when it carries Wine's mark at byte 0x40 ("Wine builtin DLL" or "Wine placeholder DLL"): "not a fake dll, not overwriting it" | [doc] | report 22, section 2 | link 13 |
| RQD6 | GameNative F7 patch 0087 (1.4.3, versionCode 31): pins build 3; `F7 dxgi` check of `dxgi`, `d3d11`, `d3d12`, `d3d12core` by Wine's mark, with a re-copy and `name=n,b` overrides; `LARP_CACHE_DIR` through the drive list; a Gamescope preflight line (`libadrenotools.so`, hooks, driver file, soname); `gn-vkshim:` lines in the trace; the shim's full log armed after a miss; ai-summary.md section 4 from the whole `wine-console.log` | [doc] | report 22, section 3; kit/gamenative | link 16 |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|
| RQL1 | A shader with an inline ray query fails on every driver here, Banners-AIO included, so the error does not depend on which driver Gamescope loaded | RQD1, D15.8 | link 15 |
| RQL2 | With build 3 such a shader runs; whatever it traces counts as a miss, so shadows and occlusion light everything and hit-based effects are missing [inferred] | RQD3 | link 15 |
| RQL3 | Starting the game without Gamescope's library folder would leave it no Vulkan driver; the cause of the passed-over driver is still unnamed, and patch 0087's preflight and shim lines name it at the next start | RQD4, GPL2, RQD6 | link 12; link 16 |
| RQL4 | Wine alone did not put its `dxgi.dll` over DXVK's; a 917,504-byte Wine `dxgi.dll` in a prefix came from elsewhere [inferred]. The check costs little and says which | RQD5, RQD6 | link 13; link 16 |

## Open items

| ID | What it needs | What we expect, and why |
|---|---|---|
| RQO1 | One start of the FSR runner on the 0087 APK with VKD3D 3.2: read `F7 vkd3d driver: build 3.2-f7relax3 …` and ai-summary.md section 4 | No rayquery error (RQD3). Whether the `ntdll.dll+0xdbc08` fault stays is unknown: nothing links it to the error |
| RQO2 | The same start under Gamescope: `F7 gamescope preflight` and the `F7 vkshim` lines, then the start after, with the shim's log armed | The shim's own reason for passing Banners-AIO over; not the soname clash the spec named (RQL3) |
