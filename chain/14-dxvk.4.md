# Link 14, page 4: DXVK: Direct3D 8 to 11 on Vulkan, what GTA V Legacy runs on, continued

Page 4 of [link 14](14-dxvk.md), whose first page holds the question, what the link rests on and the earlier lines. Lines here continue link 14's numbering (`python3 kit/f7.py chain next 14` gives the next free IDs) and are never moved to another page.

## Data

| ID | Fact | Label | Source |
|---|---|---|---|
| D14.240 | DXVK 3.x's shader cache is keyed on `DXVK_VERSION`, which `meson.build` takes from `git describe --dirty=+`, so every DXVK build from another commit, a dxbc-spirv submodule bump included, starts with an empty cache. `dxvk.numCompilerThreads` only sizes the worker pool, so without GPL it cannot speed the compiles that stall draws, which run on the CS thread. Refines D14.33: numCompilerThreads cannot speed the stalling compiles without GPL. Refines D14.75: every build from another commit, a dxbc-spirv bump included, is another version. | [doc] | [expert/dxvk/04](../expert/dxvk/04-pipelines-and-shaders.md), "Pitfalls" |
| D14.241 | In DXVK (pin 736e80bedeb4, `dxvk_graphics.cpp`) the fragment-output pipeline library's constructor throws 'Failed to create vertex input pipeline library' on failure, the same text as the vertex-input library's, so a log with that message may be either library. Refines D14.38: a copied error text in the fragment-output library. | [doc] | [expert/dxvk/04](../expert/dxvk/04-pipelines-and-shaders.md), "Pitfalls" |
| D14.242 | DXVK's shader-cache and pipeline log lines (pin 736e80bedeb4): 'Found cache file:' or 'Created cache file:' and 'Cache: N shaders (… MB or kB)' at info level; 'Shader cache hit:' and 'Shader cache miss:' at debug level; 'DxvkGraphicsPipeline: Failed to compile pipeline:' (compute: 'DxvkComputePipeline:') at error level. DXVK_HUD's `pipelines` item shows graphics pipelines, graphics shaders and compute shaders; 'Compiling shaders...' adds a percentage after 300 ms. Refines D14.32: the shader-cache and pipeline-failure log lines. | [doc] | [expert/dxvk/04](../expert/dxvk/04-pipelines-and-shaders.md), "How to check" |
| D14.243 | DXVK's pin 736e80bedeb4 (2 Dec 2026) is three dxbc-spirv bumps past the v3.2 tag (5621b786, 28 Nov; 39c40ec7 and 3ae9055e, 29 Nov), so a DXVK master build after 3.2 has another version string and an empty shader cache; `1b2d99b1` (rasteriser discard for monolithic pipelines, 25 Nov) is in 3.2; `dxvk_pipelayout.cpp` has had no commit since 30 Jun 2026. Refines D14.67: the three dxbc-spirv bumps after 3.2. | [doc] | [expert/dxvk/04](../expert/dxvk/04-pipelines-and-shaders.md), "In flux at the pin" |
| D14.244 | dxbc-spirv, DXVK's shader compiler, is a separate project by DXVK's maintainer, used as a meson subproject; it replaced DXVK's in-tree `src/dxbc` (Direct3D 10 and 11, switched in September 2025) and `src/dxso` (Direct3D 9, switched in May 2026), both first released in DXVK 3.0, so Direct3D 9 games changed compiler in 3.0 too. Parsing, conversion and legalisation run once per shader; only I/O fix-ups and SPIR-V emission run per pipeline. Refines D14.20: Direct3D 9's switch in May 2026 and what runs per shader and per pipeline. | [doc] | [expert/dxvk/05](../expert/dxvk/05-dxbc-spirv-compiler.md), section 1 |
| D14.245 | DXVK 3.0 removed the options `d3d11.useDxbcSpirv`, `d3d9.useDxbcSpirv`, `d3d11.invariantPosition`, `d3d11.floatControls` (34a37f3c), `d3d9.strictConstantCopies`, `d3d9.strictPow` and `d3d9.invariantPosition` (0b600963); a `dxvk.conf` or DXVK_CONFIG that sets them is ignored for those keys without a warning, yet they still show under 'Effective configuration'. `d3d11.forceVolatileTgsmAccess` became `d3d11.forceComputeLdsBarriers` (54746cea, default false). Refines S14.6: keys removed in 3.0 still listed under Effective configuration. | [doc] | [expert/dxvk/05](../expert/dxvk/05-dxbc-spirv-compiler.md), section 3 |
| D14.246 | DXVK (pin 736e80bedeb4, `d3d11_shader.cpp`) lowers a Direct3D 11 immediate constant buffer to a uniform buffer at register 14 only when `LowerConstantArrays` is set and the buffer is over 64 bytes (`MaxEmbeddedIcbSize`); the flag is off for Mesa drivers, Turnip included, because 'Mesa drivers generally optimize large constant arrays to a buffer'. Refines D14.59: the 64-byte threshold and register 14. | [doc] | [expert/dxvk/05](../expert/dxvk/05-dxbc-spirv-compiler.md), section 6 |
| D14.247 | dxbc-spirv's DXBC front end (pinned in DXVK at ffb2ce3d) declares f32 as round-to-nearest-even with denormals flushed, and f16 and f64 as round-to-nearest-even with denormals preserved; instructions are `Precise` unless the shader allows refactoring, which drops `Precise` and adds `NoSz`; saturate flushes NaN to zero as Direct3D requires. Refines D14.186: the float modes the DXBC front end declares. | [doc] | [expert/dxvk/05](../expert/dxvk/05-dxbc-spirv-compiler.md), "Floating point, denormals, NaN" |
| D14.248 | dxbc-spirv (pinned in DXVK at ffb2ce3d) always rewrites unsigned division and modulo: a constant zero divisor gives −1, and a non-constant divisor goes through a helper with control flow that returns −1 for zero, because 'some drivers will optimize any trivial checks for the divisor being zero' (`ir_pass_arithmetic.cpp`). | [doc] | [expert/dxvk/05](../expert/dxvk/05-dxbc-spirv-compiler.md), "Integer division" |
| D14.249 | DXVK (pin 736e80bedeb4) sets `LowerFtoI` and `LowerF32toF16` on every driver except RADV, so on both Adreno drivers: dxbc-spirv then clamps float-to-int conversions to the target range, as Direct3D requires and SPIR-V leaves undefined, and replaces packed f32-to-f16 conversion with a helper for more correct round-to-zero. | [doc] | [expert/dxvk/05](../expert/dxvk/05-dxbc-spirv-compiler.md), "Float-to-int and f32-to-f16" |
| D14.250 | dxbc-spirv (pinned in DXVK at ffb2ce3d) turns `min16float` and `min10float` into f16, and min-precision integers into 16-bit, only when DXVK sets `Supports16BitArithmetic`, which it does when the driver has `shaderFloat16`; otherwise they run as 32-bit. Direct3D 9 clears it unless `d3d9.useFP16`. Refines D14.187: with shaderFloat16 a Direct3D 11 game's min-precision math runs in f16. | [doc] | [expert/dxvk/05](../expert/dxvk/05-dxbc-spirv-compiler.md), "Min-precision" |
| D14.251 | dxbc-spirv (pinned in DXVK at ffb2ce3d) bound-checks indexable temporaries by default (`CleanupScratchPass`, `enableBoundChecking`): an array that may be read out of bounds gets one extra element that stays zero and its indices are clamped, so out-of-bounds reads return 0. Zeroing whole arrays is a separate SPIR-V option, off by default, which DXVK turns on per game with `dxvk.zeroShaderScratchMemory` (not in `dxvk.conf`). `Undef` is emitted as a null constant, not `OpUndef`. | [doc] | [expert/dxvk/05](../expert/dxvk/05-dxbc-spirv-compiler.md), "Uninitialised values and out-of-bounds scratch" |
| D14.252 | Upstream Turnip (Mesa pin d6cc2dc2e495) reports `maxTessellationGenerationLevel` 64, so under DXVK (pin 736e80bedeb4) a Direct3D 11 game's tessellation factors are capped at 64 unless `d3d11.maxTessFactor` sets less; DXVK hands the cap to hull shaders through push data (`d3d11_context.cpp`), and `dxvk.conf` offers the option to 'improve performance in titles which overuse tessellation'. Refines D14.223: Turnip's limit of 64, the push-data path and the option's stated purpose. | [doc] | [expert/dxvk/05](../expert/dxvk/05-dxbc-spirv-compiler.md), "Tessellation and geometry" |
| D14.253 | With `DXVK_SHADER_DUMP_PATH=<dir>` DXVK 3.x (pin 736e80bedeb4) writes each Direct3D 11 shader as `<name>.dxbc` (Direct3D 9: `.sm3_dxbc`) plus an unlinked `<name>.spv`, and turns its shader cache off. dxbc-spirv's stand-alone `dxbc_compiler` uses default options, not DXVK's (no device flags, no binding-model pass, no linkage, float_controls2 off), so a bug may not reproduce in it; its `test_spirv_lowering` exits 0 whatever it finds, and its reference files are not in its repository. Refines D14.78: what the dump writes and why the stand-alone compiler may not reproduce a bug. | [doc] | [expert/dxvk/05](../expert/dxvk/05-dxbc-spirv-compiler.md), section 9 |
| D14.254 | dxbc-spirv fixes that the DXVK expert note dates after DXVK 3.0: swapped UAV sync-scope flags in the DXBC enum (0981a3ed, 14 Nov 2026), wrong sparse feedback on raw structured loads (4dbcde4c, 20 Oct 2026) and four Shader Model 1–3 encoding bugs in October 2026 (26f0221b, 1005c5f0, 8654bc60, 2db5c793); the note advises retesting at the pin Direct3D 9 games that broke between 3.0 and 3.2. Which DXVK release first holds each is not read. | [doc] | [expert/dxvk/05](../expert/dxvk/05-dxbc-spirv-compiler.md), "Pitfalls" |
| D14.255 | When dxbc-spirv fails to convert a shader, DXVK (pin 736e80bedeb4) throws 'Failed to convert shader: <name>' (`d3d11_shader.cpp`, `d3d9_shader.cpp`); on a compile worker nothing catches it until `thread::threadProc()` (`src/util/thread.cpp`), whose `catch (...)` swallows it, so that worker thread ends with no further log line and the shader stays unconverted for the next caller. Refines D14.18: a conversion failure ends a compile worker without a log line. | [doc] | [expert/dxvk/05](../expert/dxvk/05-dxbc-spirv-compiler.md), "How to check" |
| D14.256 | DXVK's `D3D11InternalCreateDevice()` (pin 736e80bedeb4) creates the Vulkan device before it chooses the feature level, then takes the first level of the game's list that is at most the device's maximum; a game that passes no list gets the default 11_0, 10_1, 10_0, 9_3, 9_2, 9_1, so it never gets 11_1 or 12_x. Refines D14.10: how DXVK picks a Direct3D 11 game's level from its list. | [doc] | [expert/dxvk/06](../expert/dxvk/06-d3d11-and-dxgi.md), section 3 |
| D14.257 | DXVK's Direct3D 11 feature data (pin 736e80bedeb4, `d3d11_features.cpp`) always reports `TileBasedDeferredRenderer` FALSE and `UnifiedMemoryArchitecture` FALSE, on Turnip too, so a game cannot learn through DXVK that the Adreno 830 is a tiler with unified memory; `DriverConcurrentCreates` is TRUE, `DriverCommandLists` follows `d3d11.exposeDriverCommandLists` (default true), and the GPU virtual address bits are 32 per resource and 40 per process. | [doc]; the Adreno 830 consequence [inferred] | [expert/dxvk/06](../expert/dxvk/06-d3d11-and-dxgi.md), section 3 |

## Logic

| ID | From | Therefore |
|---|---|---|

## Conclusions

| ID | From | Conclusion | Status |
|---|---|---|---|

## Settings: what can be changed without building anything

| ID | Setting | Where | Effect | State | From |
|---|---|---|---|---|---|

## Builds: what could be made, and what would prove it

| ID | Build | Rests on | Proof | Status |
|---|---|---|---|---|

## Open items: the data still missing

| ID | The missing data | How to get it | Needs | We expect | It decides |
|---|---|---|---|---|---|

## Where the detail is

| ID | Topic | Read | What is there |
|---|---|---|---|
