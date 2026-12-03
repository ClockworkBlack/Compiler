# DXVK 06: shader compilation, from DXBC and D3D9 bytecode to SPIR-V (dxbc-spirv)

> Compiled on 2 December 2026 from DXVK `master` at `736e80b` (`src/dxvk/dxvk_shader*.{h,cpp}`, `src/d3d11/d3d11_shader.cpp`, `src/d3d9/d3d9_shader.cpp`, `src/dxvk/dxvk_device.cpp`) and the **dxbc-spirv** repository at `ffb2ce3` (29 Nov 2026, the commit DXVK pins), including its `README.md`, `ir/ir.md` and `ir/ir_legalize.cpp`; release notes 2.4.1, 2.7, 3.0, 3.1, 3.1.1. **[doc]** unless labelled.

## The short version

- **Since 3.0 every shader model goes through one compiler, dxbc-spirv**, an SSA compiler with its own IR that DXVK's author started on **29 June 2025**. D3D10/11 DXBC (SM 4.0–5.1) and D3D8/9 bytecode (SM 1.x–3.0) each have a front end; a single legalisation pipeline and SPIR-V back end serve both. The old direct translators (`src/dxbc`, removed 19 Sep 2025; `src/dxso`, removed 29 May 2026) are gone **[doc]**.
- **Why:** games relying on undefined behaviour or on invalid code from Microsoft's FXC could not be fixed in the old one-pass translator; the new SPIR-V is more compact (about **1 GiB less memory** in Overwatch and God of War); and translation now runs **entirely on worker threads** **[doc]**.
- **The cost:** front-end compiles got slower, so 3.0 added an **on-disk cache of DXVK's IR** (`*.dxvk.lut` + `*.dxvk.bin`, in `%LOCALAPPDATA%\dxvk` inside a Wine prefix). Upstream does not expect the new compiler to raise overall performance outside edge cases **[doc]**.
- **Driver-specific code generation is decided once per device**: e.g. constant arrays become uniform buffers on non-Mesa drivers (including Qualcomm's), sin/cos are emulated on older Intel, float-to-int conversions are lowered everywhere except RADV **[doc]**.
- **D3D9's quirks live in the IR**: "legacy" multiply/dot/pow/log ops implement D3D9's `0 × ∞ = 0` rule, and fixed-function state (alpha test, fog, clip planes, point sprites, texture stages) arrives as IR built-ins **[doc]**.

## 1. A short history of DXVK's shader compilers

| Period | Compiler | Notes |
|---|---|---|
| 2017–Sep 2025 | `src/dxbc`: DXBC → SPIR-V in one pass (`dxbc_compiler.cpp`), plus `src/spirv` module builder | Per-instruction translation with a register file of SPIR-V variables; relied on the driver to optimise. Dead-code elimination added only in 2.4.1 |
| Dec 2019–May 2026 | `src/dxso`: D3D9 SM 1–3 → SPIR-V | Came with D9VK (Joshua Ashton) in DXVK 1.5 |
| 29 Jun 2025 → | **dxbc-spirv** (separate repo, git submodule `subprojects/dxbc-spirv`) | SSA IR, passes, SPIR-V 1.6 back end. D3D11 switched on master in Sep 2025 (`nuke-d3d11-dxbc`); D3D9 via the new `sm3` front end by Robin Kertels (K0bin) in May 2026 (`nuke-dxso`); first release with both: **3.0** (25 Jun 2026) |

`git log` shows 1,104 commits in dxbc-spirv by 29 Nov 2026 **[doc]**. The Vulkan research track records that vkd3d-proton 3.0 (Nov 2025) shares this DXBC front end, which is how Red Dead Redemption 2 runs in D3D12 mode (`research/vulkan/07-translation-layers.md`, on the `claude/vulkan-research` branch, not merged here) **[doc]** (secondary here).

## 2. dxbc-spirv in one page

**Layout** (`ffb2ce3`) **[doc]**:

| Directory | Role | Size |
|---|---|---|
| `dxbc/` | DXBC container, parser, signatures, resource and register handling, I/O mapping, class-linkage interface chunk, disassembler, the **converter** (DXBC → IR, ~3,900 lines) | 23 files |
| `sm3/` | SM 1–3 parser, register/resource/I/O mapping, converter (~2,700 lines), disassembler | 15 files |
| `ir/` | IR definitions (`ir.h`, ~3,000 lines, ~218 opcodes), builder, dominance and divergence analysis, serialiser, disassembler, `legalizeIr()` | 17 files |
| `ir/passes/` | ~20 transformation passes (arithmetic alone is ~5,200 lines) | 43 files |
| `spirv/` | IR → SPIR-V builder (~5,300 lines) | 5 files |
| `tools/` | `dxbc_disasm`, `dxbc_compiler` (`--spv`, `--ir-asm`) | 2 files |
| `tests/` | API, DXBC and IR tests | 35 files |

**The IR** (from `ir/ir.md`) **[doc]**:

- Every instruction is an `ir::Op` with a unique `SsaDef`, an opcode, flags, a return type and operands that are either literals (≤64-bit) or references to other definitions. Even `void` instructions get an `SsaDef`.
- Types are structural: array dimensions, struct members, each member a scalar type with a vector size. `Unknown` types are allowed while recording (DXBC registers are untyped) and resolved after SSA construction, defaulting to `u32` when ambiguous.
- Flags: `Precise` (like SPIR-V `NoContraction`), `NonUniform` (descriptor loads), `SparseFeedback`, `NoNan`, `NoInf`, `NoSz` (signed zero not needed).
- Declarations (`EntryPoint`, `Constant*`, `Set*` modes, `Dcl*`, `Debug*`) come before code; forward references are only allowed for debug info, branch targets and `Phi`.
- Control flow exists in two forms: **scoped** (if/loop/switch as the bytecode has it) and **structured** (SPIR-V-style merge/continue blocks); a pass converts the first into the second.
- Instruction families: conversions, composites, sparse feedback, load/store, atomics, image ops, pointers, functions, barriers, GS emit/cut, pixel-shader ops (discard/demote, derivatives, interpolation), comparisons, logic, select, float, bitwise and integer arithmetic, plus the **legacy ops** `FMulLegacy`, `FMadLegacy`, `FDotLegacy`, `FDotAddLegacy`, `FPowLegacy`, `FLog2Legacy` for D3D9 semantics.
- Built-ins include D3D9's fixed-function state: `LegacyAlphaTest`, `LegacyFog`, `LegacyClipPlanes`, `LegacyPointArgs`, `LegacySamplerState`, `LegacyTextureStage`, `LegacyConstBool`, `LegacyConstInt`.
- A compact binary **serialisation** of the IR exists (`ir_serialize`), which is what DXVK's disk cache stores.

**Front-end features** (README) **[doc]**: minimum precision (`min10float`/`min16float` become 16- or 32-bit floats depending on options; min-precision integers likewise), SM 5.1 resource declarations with dynamic descriptor indexing, and SM 5.0 interfaces/class linkage (which let DXVK 3.0 support D3D11 class linkage, although no game is known to use it).

**Back end** **[doc]**: targets **SPIR-V 1.6 with the Vulkan memory model**, optionally `SPV_KHR_float_controls2`; output for older SPIR-V versions is neither a priority nor planned.

## 2.1 The legalisation pipeline, in order

`ir::legalizeIr(builder, options)` (`ir/ir_legalize.cpp`) runs **[doc]**:

1. **Structured control flow**: `ConvertControlFlowPass`, `CleanupControlFlowPass`, resolve temporaries shared between functions, **SSA construction**.
2. **Min-precision lowering** (`LowerMin16Pass`): to f16/i16 if the device supports 16-bit arithmetic, else 32-bit.
3. **Scalarisation** and removal of redundant composites/casts, iterated to a fixed point.
4. **Scratch cleanup** (`CleanupScratchPass`): rewrites indexable-temp (`x#[]`) patterns, because drivers often have trouble with them, then repeats step 3.
5. **Type propagation** for expressions, then for **resources** (`PropagateResourceTypesPass`, which can turn CBVs and SRV/UAV buffers into structured types), then **buffer-kind conversion** (raw vs typed vs structured, per `bufferOptions`).
6. Dead code removal; lower `ConsumeAs` pseudo-casts to real conversions.
7. **Arithmetic**: invariance propagation, early lowering (dot products, sin/cos, `msad`, unsigned division, f32→f16, float→int, the NVIDIA unsigned int→float bug).
8. **Optimisation loop** until nothing changes: compile-time evaluation, arithmetic simplification, condition simplification, **CSE**, CFG cleanup, trivial-phi removal; once stable, insert exit phis, then descriptor-indexing and buffer-indexing optimisation, and **derivative hoisting** (moving implicit-LOD sampling and derivatives out of non-uniform control flow), alternating with CSE.
9. Late arithmetic lowering; dead code; removal of unused function parameters and returns; removal of unused float-mode declarations (types the device might not support).
10. **Synchronisation fix-up** last (`SyncPass`): rasterizer-ordered-view locks, and optional extra LDS/UAV barriers for broken games.

## 3. How DXVK drives it

### 3.1 Creating a shader (D3D11 example)

1. `Create*Shader` computes a **key** (`DxvkShaderHash`): stage, bytecode length and the **16-byte checksum inside the DXBC container**, XOR-folded, plus an MD5 of the stream-output declaration if there is one. Its string form is the shader's name everywhere in DXVK, e.g. `vs.<32 hex digits>` **[doc]**.
2. The device's shader-module set deduplicates identical bytecode.
3. `DxvkDevice::createCachedShader(name, options, nullptr)` tries the **disk cache** first (section 4); on a miss, a `D3D11ShaderConverter` (holding a private copy of the bytecode) is wrapped in a new `DxvkIrShader`, and the cache is told to store it once compiled.
4. If the device must lower **immediate constant buffers** (`LowerConstantArrays`) and the ICB is larger than 64 bytes, DXVK creates a uniform buffer for it and the converter is told to read the ICB from slot 14 instead of embedding a constant array.
5. `registerShader()` hands the shader to the pipeline manager, which queues a **pipeline-library compile** on a worker (chapter 07). Nothing heavy happens on the game's thread **[doc]**.

D3D9 does the same through `D3D9ShaderConverter` and the `sm3` front end, with options `fastFloatEmulation`, `isSWVP` (software vertex processing for vertex shaders) and `forceDynamicTextureType` (from `d3d9.forceSamplerTypeSpecConstants`) **[doc]**.

### 3.2 Converting on a worker: `DxvkIrShader::convertIr()`

The first consumer that needs metadata or code (normally a `dxvk-shader-*` worker) triggers, under a per-shader lock **[doc]**:

1. Optional dump of the original bytecode (`DXVK_SHADER_DUMP_PATH`, section 5).
2. Front-end conversion into an `ir::Builder` (or a **pass-through geometry shader** when D3D11 needs stream output from a VS/DS without a GS), then DXVK's built-in lowering (`lowerBuiltIns`).
3. Optional I/O passes: stream-output (`resolveXfbOutputs`) and, with `d3d11.disableMsaa`, demotion of multisampled SRVs.
4. `legalizeIr()` with DXVK's options (section 3.3).
5. **`DxvkIrLowerBindingModelPass`**, DXVK's own pass: maps every CBV/SRV/UAV/sampler register to a DXVK binding (D3D11: `computeCbvBinding` and friends, section 3.4), lowers built-ins that cannot go straight to SPIR-V, turns large in-bounds CBVs into buffer-device-address loads where that is cheaper (AMD), and produces the shader's **metadata** (stage, inputs/outputs, flags) and **pipeline-layout** requirements, plus a spec-data buffer binding.
6. **Serialise** the IR; the converter (and its bytecode copy) is freed.

### 3.3 Per-pipeline code: `getCode(bindings, linkage)`

Final SPIR-V is produced per pipeline, because it depends on neighbouring stages and state. `getCode` deserialises the IR and runs a `LowerIoPass` configured from the linkage: resolve unwritten pixel outputs, enable flat interpolation for flat-shaded inputs, change the GS input primitive type to match the topology, resolve unused outputs, apply output swizzles (render-target format remaps), resolve semantic I/O against the previous stage, fix mismatched I/O, fix patch-constant locations, **lower specialization constants to a uniform buffer** (the GPL path, chapter 07) and enable sample-rate interpolation. Then SPIR-V is emitted with the device's SPIR-V flags **[doc]**.

### 3.4 Device-level compile options

Decided once in `DxvkDevice::determineShaderOptions()` **[doc]**:

| Flag | Set when | Effect |
|---|---|---|
| `Supports16BitArithmetic` | `shaderFloat16` | Min-precision uses real f16/i16 |
| `SupportsSubDwordPushData` | 8- and 16-bit push-constant storage | Packs push data tighter |
| `TypedR32LoadRequiresFormat` | R32 formats lack "storage read without format" | Typed UAV loads carry a format |
| `LowerSinCos` | Intel (Mesa ANV or Windows) before Xe3; `dxvk.lowerSinCos` | Software sin/cos with better precision near zero |
| `LowerFtoI`, `LowerF32toF16` | every driver except RADV | Exact D3D conversion semantics |
| `LowerInBoundsCbvToBda` | RADV, AMDVLK, AMD Windows | CBV loads via buffer device address |
| `LowerItoF` | NVIDIA below 580 | Works around unsigned→float returning signed results |
| `LowerConstantArrays` | every driver **except** RADV, NVK, Turnip, Honeykrisp, llvmpipe, ANV | Large constant arrays (ICBs) become uniform buffers, because other drivers "suffer a significant performance loss" with big constant arrays |
| SPIR-V `ZeroScratchMemory` | `dxvk.zeroShaderScratchMemory` (profile-only) | Zero-initialised indexable temps |
| SPIR-V `ExportPointSize` | ANV up to Mesa 25.0.2 | Always writes point size |
| SPIR-V `SupportsNvRawAccessChains` | `VK_NV_raw_access_chains` | Better buffer addressing on NVIDIA |
| SPIR-V float-control bits | per `VkPhysicalDeviceVulkan12Properties` | Exact denorm/rounding/NaN behaviour where the device can express it; `float_controls2` if present |
| SPIR-V `SupportsDescriptorHeap`, `SupportsResourceIndexing` | heap model / full non-uniform indexing support | Shapes descriptor access code |

Front-end options also used by DXVK **[doc]**: `boundCheckShaderIo = true` (index checks on I/O arrays), `limitTessFactor = true` (D3D11 clamps tessellation factors; `d3d11.maxTessFactor` lowers the cap further), ICB and class-instance register slots 14 and 15.

Buffer handling depends on the device's `minStorageBufferOffsetAlignment`: typed buffer views are used for raw buffers when the alignment is above 16 bytes and for structured buffers above 4 bytes; raw storage buffers replace typed atomics when the alignment is 4 (the AMD case). `dxvk.useRawSsbo` overrides **[doc]**.

### 3.5 D3D11 slot mapping

`D3D11ShaderResourceMapping` (`d3d11_shader.h`) flattens D3D11's per-stage slots into DXVK's binding indices **[doc]**:

| Kind | Per stage | Index |
|---|---|---|
| Constant buffers | 16 (14 API slots + ICB + class instances) | stage × 16 + slot |
| Samplers | 16 | stage × 16 + slot |
| SRVs | 128 | stage × 128 + slot (768 in total) |
| UAVs | 64 shared by all graphics stages, 64 for compute | 768 + slot (graphics), 896 + slot (compute) |
| UAV counters | same as UAVs | UAV index + 64 |

Stage order is pixel, vertex, geometry, hull, domain, compute. The total of 1,024 resource indices equals `MaxNumResourceSlots` **[doc]**.

## 4. The IR shader cache (3.0+)

- **Files:** `<16 hex digits>.dxvk.lut` (look-up table) and `<16 hex digits>.dxvk.bin` (serialised IR plus metadata), both append-only. Written asynchronously by the `dxvk-cache` thread **[doc]**.
- **Location:** `DXVK_SHADER_CACHE_PATH` if set; otherwise `%LOCALAPPDATA%\dxvk` (Windows and Wine prefixes, so inside the prefix's `AppData/Local`), else `$XDG_CACHE_HOME/dxvk`, else `$HOME/.cache/dxvk` (native builds) **[doc]**.
- **Name:** an FNV-1a hash of the executable path. The code's comment says it includes "the containing directory", but `find_last_of` is called twice from the same position, so only the last path separator and the file name are hashed (verified with a test program against the same code) **[doc]** + **[inferred]**: two different games whose executables share a name (`game.exe`, `launcher.exe`) share cache files. Entries are keyed by shader name and options, so this only mixes caches; it does not cause wrong shaders **[inferred]**.
- **Validity:** the header holds the magic `DXVK` and the full version string; **a different DXVK version discards the cache** ("Cache was created with DXVK version …, discarding old cache") **[doc]**. Every DXVK update therefore recompiles front-end IR once.
- **Off switches:** `DXVK_SHADER_CACHE=0`, or setting `DXVK_SHADER_DUMP_PATH`. Upstream asks developers working on the compiler to set `DXVK_SHADER_CACHE=0` "to avoid loading stale shaders" **[doc]**.
- **What it is not:** it caches DXVK's IR, not driver binaries. Pipeline compilation still relies on the driver's own disk cache (Mesa, NVIDIA) and, on Steam, Fossilize pre-caching. The pre-2.7 *state cache* (`.dxvk-cache` files) was a different thing and is gone (chapter 07) **[doc]**.

## 5. Dumping and inspecting shaders

- `DXVK_SHADER_DUMP_PATH=/dir` writes the original bytecode (`<name>.dxbc` for D3D10/11, `<name>.sm3_dxbc` for D3D9) and the SPIR-V produced (`.spv`) for every shader, and disables the IR cache **[doc]**.
- dxbc-spirv's tools (built with `meson configure -Denable_tools=true`): `dxbc_disasm shader.dxbc` (its own disassembler, "does not match d3dcompiler"), `dxbc_compiler shader.dxbc --spv out.spv`, and `dxbc_compiler shader.dxbc --ir-asm | less -R` to read the IR **[doc]**.
- There is no shader *replacement* feature on master (a `shader-replacement` branch exists upstream but is not merged); the early `DXVK_SHADER_READ_PATH` was removed in July 2018 (`bf06654`) **[doc]**.

## 6. Correctness rules worth knowing

- **D3D9 float emulation** (`d3d9.floatEmulation`): D3D9 hardware treated `0 × anything = 0` (including ∞ and NaN). `Strict` emits exact checks; `True` (fast) a cheaper approximation; `False` plain IEEE. `Auto` picks **Strict** on drivers known to fuse the pattern into native "mulz" instructions (RADV, NVK, AMDVLK 2.0.316+, NVIDIA 565.57.1+) and **fast** elsewhere. `d3d9.useFP16 = Auto` uses FP16 for partial-precision instructions only on GPUs without such instructions (it defaults to `False`) **[doc]**.
- **Zero-initialisation:** since 2.7 every D3D11 shader zero-initialises local variables and groupshared memory (the old `d3d11.zeroWorkgroupMemory` option is gone) to tame undefined behaviour **[doc]**.
- **`mad` precision:** 2.4.1 changed `mad` code generation to stop flicker in games that render the same geometry with different vertex shaders (`longMad` options removed); `Precise` flags and invariance propagation in the IR now carry that intent **[doc]**.
- **Dot products** were changed in 2.4.1 to match native drivers (a water bug on NVIDIA), and dxbc-spirv lowers them explicitly (`lowerDot = true`) **[doc]**.
- **Barriers for broken games:** `d3d11.forceComputeLdsBarriers` and `d3d11.forceComputeUavBarriers` insert extra barriers via the sync pass (profiles use them for a few titles) **[doc]**.
- **ROVs** get interlock regions (`insertRovLocks`), backed by `VK_EXT_fragment_shader_interlock` **[doc]**.
- **Out-of-bounds I/O and constant-buffer indexing** are bound-checked, which fixed undefined behaviour in several games (2.3.1 notes) **[doc]**.

## 7. Built-in shaders

DXVK's own helper shaders (copies, blits, clears, resolves, format conversions) are now **built at run time with the dxbc-spirv IR builder** (`DxvkBuiltInShader` in `dxvk_shader_builtin.cpp`), with "no legalization passes" needed. A few remain GLSL compiled with glslang at build time: mip generation (`dxvk_mipgen.comp`, used for compute mip generation on RADV), the presentation blitter and cursor shaders, the HUD, and D3D9's fixed-function ubershaders and video-format converters **[doc]**.

## 8. Performance notes

- All translation cost is off the game thread since 3.0; what remains on it is creating the `DxvkIrShader` object and hashing **[doc]**.
- First-run cost rose (more passes); the IR cache removes it from the second run on, until the next DXVK version **[doc]**.
- The more compact SPIR-V means less memory for shader code and faster driver compiles in some cases, but no general speed-up was promised **[doc]**.
- On drivers in the `LowerConstantArrays` group (which includes **Qualcomm's proprietary driver**), large ICBs cost a uniform-buffer binding instead of a constant array; on Turnip they stay constant arrays **[doc]**.
