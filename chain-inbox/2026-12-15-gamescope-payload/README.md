# 15 Dec: Gamescope's newer payload in the F7 app, the driver read from the memory map, VKD3D-Proton 3.2 F7 build 2

Facts from [report 21](../../research/21-gamescope-payload-and-wave32/README.md), in the chain's form. Staged, not in the chain. IDs use a GP prefix (GPD data, GPL logic, GPO open items).

**Result first.**
- Banners' A8xx Turnip offers 32-wide waves, so "supported range is [64, 64]" means it was not the driver running.
- Why Gamescope passed it over is still unknown; the spec's library-path cause is not what the source shows.
- GameNative F7 patch 0086 moves the app to GameNative's payload 20261213.3 with its library, keeps the older pair as a way back, and reads the running driver from the processes' memory maps.
- VKD3D-Proton 3.2 F7 build 2 applies upstream's wave32 quirk to every game before `relax_wave_size`, and names the driver and its wave sizes.
- Compiled and rule-tested; not run on the phone.

## Data

| ID | Data | Label | Source | Belongs to |
|---|---|---|---|---|
| GPD1 | Banners-Turnip, branch `A8xx` at `d8a8e18` (15 Dec): patch `0002 wave32` sets `minSubgroupSize` to half the wave size, 32 on A8XX, "so vkd3d-proton accepts WaveSize(32) shaders". It is applied only on the A8xx driver, since 30 Sep. Release v27.0.0-20261210 shipped without A8xx/AIO as the hunk no longer applied. Mesa's own Turnip reports the wave size as both minimum and maximum unless double waves are on. Whether the owner's Banners-AIO r2 of 9 Dec carries 0002 was not read from its binary | [doc] | [report 21](../../research/21-gamescope-payload-and-wave32/README.md), section 2 | link 12 |
| GPD2 | Gamescope payload 20261213.3, read from its archive on GameNative's download host (18,453,719 B, SHA-256 `0d51880e…`): its Turnip is Mesa 26.2.3; its shim holds the #85 and #88 texts ("driver package … did not load on this device") and reads `WRAPPER_DEVICE_NAME`, `_ID`, `_VENDOR_ID` and `_MAX_IMAGE_COUNT`, no memory cap. Its daemon library (GameNative commit `1bcd8bd0`, SHA-256 `d0df8ddf…`, 973,320 B) exports the same 20 JNI functions as `c1dc119`'s and names the same Java methods; GameNative's own Gamescope code differs between the two commits only in the payload version | [doc] | [report 21](../../research/21-gamescope-payload-and-wave32/README.md), section 3 | link 16 |
| GPD3 | VKD3D-Proton `699aa4df` (27 Oct 2026, in v3.2; resolves #3403 and #3366): on wave-64-only GPUs a `[WaveSize(32)]` shader fails pipeline creation with `E_INVALIDARG`. Its fix is the per-game quirk `CLAMP_WAVE_SIZE_TO_THREAD_GROUP32`: with a 32-thread group the shader sees 32 lanes and is accepted. v3.2 has no general relaxation. The412Banner/Nightlies carries its own default-on `relax_wave_size` patch, which clamps the required size into the device's range. The issue pages were not read | [doc] | [report 21](../../research/21-gamescope-payload-and-wave32/README.md), section 2 | link 15 |
| GPD4 | `kit/vkd3d/patches-3.2/0002` (15 Dec): the wave32 quirk for every application while `relax_wave_size` is on; the relax message at INFO; one line "F7: driver "…" (…), subgroup sizes [min, max], …". Built by `f7-vkd3d.yml` run 15 as prerelease `f7-vkd3d-v3.2-f7relax2-9321-run15`: x86-64 `3.2-f7relax2` and ARM64X `3.2-f7relax2-arm64x`, each holding the three strings | [doc] | [kit/vkd3d/README.md](../../kit/vkd3d/README.md) | link 15 (builds) |
| GPD5 | GameNative F7 patch 0086 (15 Dec). Gamescope payload 20261213.3 with its daemon library, fetched by the build workflow and SHA-256-checked; tests › Gamescope and the driver… › **Gamescope files** goes back to 20261121.1 for every game. About 25 and 70 s into a Gamescope session it reads the session processes' memory maps and writes `F7 gamescope driver: mapped …` (the picked driver, Gamescope's own Turnip or the phone's), with a notice on a miss. `F7 vkd3d driver` carries GPD4's line. The runner's `pipelines/` folder is removed once per change of driver, payload or `d3d12core.dll` (`.f7-vk-fingerprint`; `F7_KEEP_PIPELINES=1` keeps it). `F7 preflight` and a SHA-256 in `F7 vkd3d: synced`. A test pins that a semicolon inside a variable's value stays. versionCode 30. All 86 patches apply on `c1dc119`; the app compiles; 47 rule tests pass. Not run on the phone | [doc] | [kit/gamenative/README.md](../../kit/gamenative/README.md), patch 0086 | link 16 (builds) |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|
| GPL1 | A VKD3D-Proton line "supported range is [64, 64]" with a Banners A8xx build picked means that build did not run [inferred]; "[32, 64]" means a driver with 0002 did | GPD1, GSD6 | link 12; link 15 |
| GPL2 | The spec's cause (the library path makes the loader return Gamescope's Turnip) does not match the shim, which opens the picked driver itself and falls back by its own decision. Mesa's Turnip lists `VK_EXT_headless_surface`, so the old shim's surface gate should have let a Turnip pass [inferred]. The reason for the Banners-AIO fallback stays unknown | GSD3, GSD4, GPD2 | link 12 |
| GPL3 | The shim's fixes do not need a move of the fork's base: the newer payload and its library drop into the `c1dc119` app. **This replaces report 19's "a move of the fork's base"** | GPD2, GPD5 | link 16 |
| GPL4 | With build 2 a `[WaveSize(32)]` shader on a 32-thread group runs as upstream runs it for its listed games; only other shapes fall to `relax_wave_size`, whose correctness risk (FRL2) stays [inferred] | GPD3, GPD4, FRL2 | link 15 |

## Open items

| ID | What it needs | What we expect, and why |
|---|---|---|
| GPO1 | One Gamescope start of a DirectX 12 game on the 0086 APK with Banners-AIO picked; read `F7 gamescope driver: mapped …` and `F7 vkd3d driver` | The picked driver mapped and "subgroup=[32..64]" if the newer shim's wider gate was the cause (GSD4); if Gamescope's own Turnip is still mapped, the shim's own line names why (GPD2). This answers GSO1 |
| GPO2 | The same start: Gamescope itself on the newer payload (picture, input, sound) | Works as in GameNative's own builds, which pair this payload and library on other devices [8E]; if not, the Gamescope files switch goes back |
