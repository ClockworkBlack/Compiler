# 21. Getting the picked driver to run under Gamescope, and the WaveSize safety net: a third spec checked

15 Dec 2026. A third spec ("Fix Gamescope AdrenoTools Driver Isolation (`A8xx` Wave32), VKD3D-Proton 3.2 `relax_wave_size` Safety Net, Auto-Staged FidelityFX/VC++ DLLs, Overlay Sync, and Proactive Stability Guards") followed reports 19 and 20 with the acceptance list that report 20's spec had lost. Its claims were checked at their sources. The answers are GameNative F7 patch 0086 ([kit/gamenative/README.md](../../kit/gamenative/README.md)) and VKD3D-Proton 3.2 F7 build 2 ([kit/vkd3d/README.md](../../kit/vkd3d/README.md)). **Nothing here has run on the phone**, so none of the acceptance items is met yet: each needs one start of the game.

## 1. Result first

- **"Supported range is [64, 64]" does mean the picked Banners-AIO driver was not running.** Banners' A8xx build carries a patch that offers 32-wide waves on the Adreno 830, so with it VKD3D-Proton would report [32, 64]. [doc] for the patch, [inferred] for the conclusion.
- **The spec's cause for that is not confirmed.** It says the library path makes Android's loader hand back Gamescope's own Turnip. The source says otherwise: Gamescope's driver shim opens the picked driver itself and falls back by its own decision (report 19). Why it fell back for Banners-AIO is still unknown.
- **Patch 0086 moves the app to GameNative's newer Gamescope files** (payload 20261213.3, from GameNative's 13 Dec release line). Their shim takes drivers the old one refused and says when a driver package did not load. The old files stay in the app as a way back.
- **Patch 0086 reads the truth from the game's own memory map.** About 25 and 70 seconds into a Gamescope session, the launch trace says which driver library each process has loaded: the picked one, Gamescope's own Turnip, or the phone's. This needs no log setting.
- **VKD3D-Proton 3.2 F7 build 2 is safer than build 1.** It gives every game the fix upstream VKD3D-Proton gives ARC Raiders and a few other games: a 32-wide-wave shader whose thread group has 32 threads runs correctly on a 64-wide GPU. Only shaders outside that case fall to `relax_wave_size`. It also writes one line naming the driver that really ran and its wave sizes.
- **Not done, and why:**
  - The memory cap inside Gamescope's shim (`WRAPPER_VMEM_MAX_SIZE`) and a new log line in the shim. Both need a rebuilt Gamescope payload, which this repository does not build. The game is still told the cap through DXGI (patch 0084).
  - Bundled AMD DLLs (report 20).
- **The variable editor does not break values with a semicolon.** A test now pins it for both the F7 editor and GameNative's own storage.

## 2. The claims, one by one

| Claim in the spec | What the sources say | Verdict |
|---|---|---|
| Banners-AIO for A8xx compiles Max's `0002 wave32` patch and reports `minSubgroupSize = 32, maxSubgroupSize = 64` | Banners-Turnip, branch `A8xx` at `d8a8e18` (15 Dec), `patches/common/SOURCE`: "0002 wave32: a required subgroup size of 32 on A8XX's 64-wide waves (each half-wave is a subgroup), so vkd3d-proton accepts WaveSize(32) shaders", applied only on the A8xx driver since 30 Sep. The patch sets `minSubgroupSize` to half the wave size. Release v27.0.0-20261210 shipped without A8xx/AIO because the hunk no longer applied | **Confirmed** [doc]. Whether the owner's r2 build of 9 Dec carries it was not read from the binary |
| So "[64, 64]" proves the guest ran an unpatched Turnip, the payload's Mesa 26.2.3 | Stock Turnip reports the wave size as both minimum and maximum unless double waves are on (Mesa `tu_device.cc`). The payload's `libvulkan_freedreno.so` holds the string "Mesa 26.2.3" (payload 20261213.3, read here) | **Sound** [inferred]: not a Banners A8xx build with 0002 |
| The cause: `LD_LIBRARY_PATH` puts `/files/gamescope/lib` first and Bionic returns the already-loaded `libvulkan_freedreno.so` by its name | The shim calls `adrenotools_open_libvulkan` with the picked folder and file, and loads the payload's Turnip only when that fails or its checks fail (gamenative-drm `icd_shim/src/lib.rs`; report 19). Nothing loads the payload's Turnip first. Mesa's Turnip lists `VK_EXT_headless_surface` on Android too, so the old shim's surface gate, which stopped Qualcomm packages, should have let a Turnip pass [inferred] | **Not confirmed.** The reason for the Banners-AIO fallback is unknown; patch 0086's memory-map line and the newer shim's own report will show it |
| VKD3D-Proton issue #3403 / PR #3414 (`699aa4d`, 27 Oct 2026) show the refusal crashing games | `699aa4df` (27 Oct 2026, "Add wave32 workaround for ARC Raiders", resolves #3403 and #3366) is in v3.2. It quotes the same error on wave-64-only GPUs and says pipeline creation fails with `E_INVALIDARG`. Its fix is a per-game quirk, `CLAMP_WAVE_SIZE_TO_THREAD_GROUP32`, not a general relaxation. The issue pages were not read | **Confirmed in part** [doc]: the failure is known upstream; upstream's answer is the quirk |
| The412Banner/Nightlies has `vkd3d-wave-relax.yml` | It does, with `patches/vkd3d-proton-relax-wave-size.patch` against `d01924b6`: default-on `relax_wave_size`, clamping the required size into the device's range | **Confirmed** [doc]. The F7 patch for v3.2 sets no required size instead; both run the shader at the device's size |
| Error 126 has two causes: the DLL is missing, or one of its imports is | `ERROR_MOD_NOT_FOUND` covers both | **Confirmed** [doc]; patch 0085 handles both and names the missing import |
| Under Gamescope the heap is 11,327 MiB because `WRAPPER_VMEM_MAX_SIZE` is not applied | The shim reads no such variable, in payload 20261213.3 either (its strings hold only `WRAPPER_DEVICE_NAME`, `_ID`, `_VENDOR_ID` and `_MAX_IMAGE_COUNT`) | **Confirmed** [doc]; not fixable without a new payload |
| Stale pipeline caches crash after a driver or VKD3D change; `shaders/` stays valid | The runner's cache format is not public | **Not checked.** Done as asked, once per change, and only `pipelines/` |
| A leftover `00000000-…dmp` makes the dump fail with error 80 | Not checked | Removed on every start since patch 0085 |
| GameNative's variable parser splits values on `;` | GameNative stores variables split on unescaped spaces and escapes the rest (`EnvVars.java`); the F7 editor splits only before the next `NAME=` | **Not so** [doc]: `DXVK_CONFIG=a = 1; b = 2` and `WINEDLLOVERRIDES=d3d12=n;d3d12core=n` come through whole (test added) |

## 3. What changed

**GameNative F7 patch 0086:**
- Gamescope payload 20261213.3 with its matching daemon library. The two libraries export the same 20 JNI functions and name the same app methods (compared here), and GameNative's own Gamescope code is the same at both commits apart from the version number, so the newer library drops in. The build workflow fetches the library from GameNative's commit `1bcd8bd0` and checks its SHA-256. Both payload archives are published on GameNative's download host (checked on 15 Dec).
- The way back: any game's menu › Try a set-up (F7 tests) › Gamescope and the driver… › **Gamescope files**. It applies to every game, after the app is closed and opened again.
- The memory-map line (`F7 gamescope driver: mapped …`) and a notice when the picked driver is not the one running.
- `F7 vkd3d driver: driver "…" (…), subgroup=[32..64]` from VKD3D-Proton's own line.
- The runner's `pipelines/` folder is removed once when the driver or `d3d12core.dll` differs from the cache's mark (`.f7-vk-fingerprint`), and on the first check. `shaders/` and `dstorage/` stay. `F7_KEEP_PIPELINES=1` keeps it.
- `F7 preflight: staged FidelityFX (N DLLs) + verified x64 vcrun140/d3dcompiler_47`, and `sha256=` in the `F7 vkd3d: synced` line.

**VKD3D-Proton 3.2 F7 build 2** (`3.2-f7relax2`, prerelease `f7-vkd3d-v3.2-f7relax2-9321-run15`): upstream's wave32 quirk for every game while `relax_wave_size` is on; the relax line at INFO level, so it shows by default; the driver line.

## 4. The acceptance list, and what will show each item

| Item | Where to look after one start | Expected |
|---|---|---|
| `app: app.gamenative.f7 1.4.2`, the staging line, `F7 vkd3d: synced d3d12core.dll` | `launch-trace.txt` | All three; the staging line is `F7 fsr: staged …` plus `F7 preflight: staged FidelityFX …` |
| Zero error 126 for the two FidelityFX DLLs | `ai-summary.md`, section 4 | Zero **if** your own copies are somewhere on A:. If not, the line now says which file or import is missing |
| Zero "Required WaveSize range [32, 32]" errors; no fault at `ntdll.dll+0xdb3d8` past 60 s | `wine-console.log` | Zero errors with the F7 VKD3D build in place (the sync line says so). Whether the picture is right is a separate check |
| `gn-vkshim: guest driver=… subgroup=[32..64]` | Not written: the shim is unchanged | Read `F7 gamescope driver: mapped …` and `F7 vkd3d driver: …` in `launch-trace.txt` instead |
| `Memory Heap[0]: Size: 4096 MiB` | Not written: the shim has no memory cap | The game is told the cap through DXGI (the `F7 gamescope` line says so) |

## 5. Not checked

- Anything on a device, the newer payload in the F7 app included. GameNative's own measurements for it are on an Odin 3 and other devices, not a Fold 7 [8E].
- Whether Banners-AIO loads under the newer payload.
- The VKD3D-Proton issue pages #3403 and #3414 themselves (the commit that closes them was read).
