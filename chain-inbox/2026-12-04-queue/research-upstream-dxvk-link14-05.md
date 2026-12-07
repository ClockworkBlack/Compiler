# research/upstream-dxvk, link 14 (part 5): Direct3D 9 and 8, the HUD, app profiles, and how DXVK is built and packaged

> **Slice:** `research-upstream-dxvk-link14-05` · **Prefix:** `ZE` · **Sections:** 20 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 1 of 13 data lines (as staged: 7 of 21)

> **Folded into the chain on 6 Dec 2026:** ZED1 is left out (M38.4); ZED2 is chain D38.66; ZED3 is chain D38.67; ZED4 is left out (M38.4); ZED5 is left out (M38.4); ZED6 is chain D38.68; ZED7 is left out (M38.4); ZED8 is left out (M38.4); ZED9 is chain D14.157; ZED10 is chain D14.158; ZED11 is chain D14.159; ZED12 is chain D14.30; ZED13 is left out (M38.4); ZED14 is held by D14.38 and B14.7; ZED15 is chain D14.160; ZED16 is chain D14.161; ZED17 is left out (M38.4); ZED18 is chain D14.162; ZED19 is left out (M38.4); ZED20 is left out (M38.4); ZED21 is left out (M38.4; D14.42 holds the CI run); ZEL1 is chain L38.10; ZEO1 is chain O16.10; section 5 of upstream-dxvk/13 staged nothing new (S14.3, S14.7, S14.8, D14.35) and is cited from M38.4. Chain link 38 (`chain/38-q-dxvk-a.md`).

These sections cover DXVK's Direct3D 9 and 8 front ends (none of the phone's current games uses them, but GTA IV and older ports would), the HUD items, how app profiles are matched, and the build and packaging system. Read again in DXVK master (736e80b): profiles are POSIX extended regular expressions searched case-insensitively in the full executable path, and only the first match applies, so GTA V's `\\GTA5\.exe$` profile (D14.30) can never match Enhanced's `GTA5_Enhanced.exe`; the HUD's `samplers` item was removed by 5afe688 (13 Jun 2025), which D14.38 already holds. Nothing contradicts the chain.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| The short version | [upstream-dxvk/12](../../research/upstream-dxvk/12-d3d9-and-d3d8.md), "The short version" | ZED1 | — |
| 2. Shaders | [upstream-dxvk/12](../../research/upstream-dxvk/12-d3d9-and-d3d8.md), section 2 | ZED2 | — |
| 3. The fixed-function pipeline (3.0) | [upstream-dxvk/12](../../research/upstream-dxvk/12-d3d9-and-d3d8.md), section 3 | ZED3 | — |
| 4. Resources and memory | [upstream-dxvk/12](../../research/upstream-dxvk/12-d3d9-and-d3d8.md), section 4 | ZED4 | — |
| 5. Formats and vendor behaviour | [upstream-dxvk/12](../../research/upstream-dxvk/12-d3d9-and-d3d8.md), section 5 | ZED5 | — |
| 6. Rendering features with D3D9-specific handling | [upstream-dxvk/12](../../research/upstream-dxvk/12-d3d9-and-d3d8.md), section 6 | ZED6 | — |
| 7. D3D8 | [upstream-dxvk/12](../../research/upstream-dxvk/12-d3d9-and-d3d8.md), section 7 | ZED7 | — |
| 8. Beyond D3D8: d7vk | [upstream-dxvk/12](../../research/upstream-dxvk/12-d3d9-and-d3d8.md), section 8 | ZED8 | — |
| 4. The HUD | [upstream-dxvk/13](../../research/upstream-dxvk/13-configuration-reference.md), section 4 | ZED9 | D14.36, D14.38, S14.2 |
| 5. Ready-made snippets | [upstream-dxvk/13](../../research/upstream-dxvk/13-configuration-reference.md), section 5 | nothing new: the three snippets are S14.3, S14.7 and S14.8, and D14.35 records that none was run | S14.3, S14.7, S14.8, D14.35 |
| The short version | [upstream-dxvk/14](../../research/upstream-dxvk/14-app-profiles.md), "The short version" | ZED10 | D14.30, D14.38 |
| 1. How a profile is chosen | [upstream-dxvk/14](../../research/upstream-dxvk/14-app-profiles.md), section 1 | ZED11, ZED12 | D14.30 |
| 2. Categories | [upstream-dxvk/14](../../research/upstream-dxvk/14-app-profiles.md), section 2 | ZED13 | — |
| 5. Observations | [upstream-dxvk/14](../../research/upstream-dxvk/14-app-profiles.md), section 5 | ZED14 | D14.38, B14.7 |
| The short version | [upstream-dxvk/15](../../research/upstream-dxvk/15-build-packaging-native-arm64x.md), "The short version" | ZED15 | D14.29, D14.42, D2.34 |
| 1. Requirements and submodules | [upstream-dxvk/15](../../research/upstream-dxvk/15-build-packaging-native-arm64x.md), section 1 | ZED16 | — |
| 2. Meson specifics | [upstream-dxvk/15](../../research/upstream-dxvk/15-build-packaging-native-arm64x.md), section 2 | ZED17, ZED18 | — |
| 3. The packaging scripts | [upstream-dxvk/15](../../research/upstream-dxvk/15-build-packaging-native-arm64x.md), section 3 | ZED19 | D14.42, B14.5 |
| 5. DXVK-native | [upstream-dxvk/15](../../research/upstream-dxvk/15-build-packaging-native-arm64x.md), section 5 | ZED20 | — |
| 6. Continuous integration | [upstream-dxvk/15](../../research/upstream-dxvk/15-build-packaging-native-arm64x.md), section 6 | ZED21 | D14.42, D2.33 |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| ZED1 | DXVK's Direct3D 9 came from D9VK (Joshua Ashton), merged in 1.5 (16 Dec 2019); Direct3D 8 from D8VK (AlpyneDreams, WinterSnowfall), merged in 2.4 (10 Jul 2024) on top of Direct3D 9. In 32-bit builds managed-texture shadow copies live in unmappable file mappings (100 MiB of address space by default), and buffers upload on demand since 3.0. | [doc] | report | [upstream-dxvk/12](../../research/upstream-dxvk/12-d3d9-and-d3d8.md), "The short version" | link 14, also link 2 (older Windows games and ports); GameNative's 2.4.1-gplasync is the first DXVK line with Direct3D 8 |
| ZED2 | DXVK's Direct3D 9 shaders: `D3D9ShaderConverter` feeds bytecode to dxbc-spirv's `sm3::Converter` with `fastFloatEmulation`, `isSWVP` and `forceDynamicTextureType` (`d3d9.forceSamplerTypeSpecConstants`, for Halo CE and SpellForce); `d3d9.shaderModel` 0–3 (default 3; Direct3D 8 limited to 1); sampler types, fog, alpha test, clip planes and point sprites reach shaders as spec data, so state changes do not force new shaders; profiles force `Strict` float emulation for Max Payne 3 and Tomb Raider: Legend. | [doc] | report | [upstream-dxvk/12](../../research/upstream-dxvk/12-d3d9-and-d3d8.md), section 2 | link 14; with ZBD22 (slice link14-02), Direct3D 9 on either Adreno driver uses fast float emulation unless a profile says Strict |
| ZED3 | DXVK 3.0 replaced per-state fixed-function shaders with a vertex and a pixel ubershader reading fixed-function state from push data and buffers, plus optimised variants compiled in the background (PR #5192); the old generator was removed in May 2026 (`nuke-legacy-ff`), ending stutter on new fixed-function states (Unreal Tournament 2004 the named case). | [doc] | report | [upstream-dxvk/12](../../research/upstream-dxvk/12-d3d9-and-d3d8.md), section 3 | link 14; a Direct3D 9 or 8 game on 2.4.1-gplasync still compiles a shader per new fixed-function state |
| ZED4 | DXVK's Direct3D 9 memory: texture map modes NONE, BACKED, SYSTEMMEM and UNMAPPABLE (32-bit Windows builds only, with `d3d9.textureMemory` > 0, default 100 MiB); 3.0 uploads several buffer kinds on demand with a limit in flight (PR #5350, may help GTA IV without resizable BAR); `GetAvailableTextureMem` reports `d3d9.maxAvailableMemory` (default 4096 MiB); constants go up as uniform buffers; `MaxTransferMemory` 32 MiB and a 4 MiB staging buffer bound initialisation traffic. | [doc] | report | [upstream-dxvk/12](../../research/upstream-dxvk/12-d3d9-and-d3d8.md), section 4 | link 14 |
| ZED5 | DXVK exposes Direct3D 9 vendor formats (INTZ, RAWZ, RESZ, DF16, DF24, NULL, ATI1/2, ATOC, NVDB, Fetch4 and others) only when the reported vendor would have them on Windows (2.6.2); `d3d9.hide*Gpu` mirrors DXGI but hides Intel by default; `d3d9.useD32forD24` reproduces AMD's missing 24-bit depth, kept correct by `VK_EXT_depth_bias_control` (2.3). | [doc] | report | [upstream-dxvk/12](../../research/upstream-dxvk/12-d3d9-and-d3d8.md), section 5 | link 14; on an Adreno (vendor 0x5143, no hide rule) a Direct3D 9 game sees whatever vendor formats DXVK grants an unknown vendor, which this section does not state |
| ZED6 | DXVK's Direct3D 9 special handling: render-target feedback loops via `VK_EXT_attachment_feedback_loop_layout` (2.0, GTA IV), NVIDIA-matching alpha test, `D3DRS_MULTISAMPLEANTIALIAS = FALSE` on MSAA targets needs `VK_EXT_sample_locations` with extended dynamic state 3 (3.0), software vertex processing needs `vertexPipelineStoresAndAtomics` and has no instancing, a software cursor (2.5), partial presentation by CPU copy (2.2), adapter groups (3.2). | [doc] | report | [upstream-dxvk/12](../../research/upstream-dxvk/12-d3d9-and-d3d8.md), section 6 | link 14 and link 11; the sample-location case fails on the stock A830 builds, which lack extended dynamic state 3 (D14.9) |
| ZED7 | DXVK's Direct3D 8 wraps its own Direct3D 9 objects and needs both DXVK's `d3d8.dll` and `d3d9.dll`; private bridge interfaces were renamed `IDxvkLegacyD3DDeviceBridge`/`InterfaceBridge` in 3.1 (6c7162f, 28 Jul 2026, new GUIDs); options `d3d8.scaleDref`, `shadowPerspectiveDivide`, `placeP8InScratch`, `forceLegacyBuffers`, `forceVsDecl`. | [doc] | report | [upstream-dxvk/12](../../research/upstream-dxvk/12-d3d9-and-d3d8.md), section 7 | link 14; a Direct3D 8 game in GameNative needs its DX Wrapper to place both DLLs |
| ZED8 | D7VK (WinterSnowfall; 1.0 Dec 2025, 2.0 Jul 2026 rebased on DXVK 3.0.2) implements Direct3D 7, 6, 5 and 3 between DDraw and a modified copy of DXVK's Direct3D 9 backend; separate from upstream, it needs DXVK 3.x's Vulkan level. | [report] | report | [upstream-dxvk/12](../../research/upstream-dxvk/12-d3d9-and-d3d8.md), section 8 | link 14, also link 2; the D7VK line of the DXVK 19 slice (link14-06) holds its own source |
| ZED13 | DXVK's profile categories (a profile can be in several): frame-rate caps 47; presentation, window and device loss 58; vendor or device ID spoofing 48; CPU-readable memory 47; reported memory 24 (GTA IV among them); shader and precision 26; Direct3D 9 resource behaviour 23; barrier relaxation or extra barriers 10 (God of War, Final Fantasy XV, Resident Evil 2/3, Far Cry 5 among them); Direct3D 8 9; GPU selection 4; Direct3D 11 device 3. | [doc] | report | [upstream-dxvk/14](../../research/upstream-dxvk/14-app-profiles.md), section 2 | link 14; GTA IV, a later candidate for the phone, has a memory-report profile |
| ZED14 | DXVK's Earth Defense Force 5 profile sets `dxgi.tearFree`, unread since ab005912 ("[dxvk] Introduce dxvk.tearFree option", 31 May 2023, released in 2.3), so its intended FIFO-relaxed mode is not applied; with the README's `samplers` HUD item and `dxvk.conf`'s `enablePresentTiming = False` against a code default of true, none was reported upstream from this repository. | [doc] | src | [upstream-dxvk/14](../../research/upstream-dxvk/14-app-profiles.md), section 5 | link 14; already D14.38 and B14.7; adds the commit that made the option dead |
| ZED17 | DXVK's Meson build links MinGW DLLs statically with `--file-alignment=4096` (needed for debug symbols, spares Wine's loader a copy), `--disable-long-section-names` in release builds, DWARF 4 in debug builds for Wine's backtraces; defines `_WIN32_WINNT=0xa00`; release builds turn assertions off (`-Db_ndebug=if-release`). | [doc] | report | [upstream-dxvk/15](../../research/upstream-dxvk/15-build-packaging-native-arm64x.md), section 2 | link 14 |
| ZED19 | `package-release.sh <version> <destdir>` options: none (x64, x32 and a tarball), `--no-package`, `--dev-build` (keeps build folders, no stripping), `--build-id`, `--64-only`/`--32-only`, `--build-arm64x` (also `arm64x/`), `--arm64x-only`; each architecture builds in its own Wine prefix. `package-native.sh` builds 64- and 32-bit Linux libraries. | [doc] | report | [upstream-dxvk/15](../../research/upstream-dxvk/15-build-packaging-native-arm64x.md), section 3 | link 14; adds the full option set to D14.42 and B14.5 |
| ZED21 | DXVK's `artifacts.yml` runs on every push and pull request: an Arch Linux container with mingw-w64-gcc, glslang, meson and llvm-mingw runs `package-release.sh … --no-package --build-arm64x`, a Steam Runtime sniper container runs `package-native.sh`, and the merged artifact is `dxvk-<ref>-<sha>`, the README's "development builds"; `test-build-windows.yml` builds with MSVC. | [doc] | report | [upstream-dxvk/15](../../research/upstream-dxvk/15-build-packaging-native-arm64x.md), section 6 | link 14; already D14.42 for the 3.2 run |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|
| ZEL1 | A Direct3D 9 or 8 game on the phone (a later GTA IV or an older port) would differ more between GameNative's 2.4.1-gplasync and DXVK 3.x than GTA V does: 3.x brings dxbc-spirv's `sm3` front end, the fixed-function ubershaders that end per-state compiles, and on-demand buffer uploads, while sample-location and some feedback paths depend on extensions the stock A830 driver lacks. For such a game the DXVK version is the first variable to test, before the driver. | ZED2, ZED3, ZED4, ZED6, D14.9, D14.22 | link 14, also link 2 |

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|

## Corrections found

None.
