# The dxbc-spirv shader compiler: DXBC and Shader Model 1–3 to IR to SPIR-V

> **Project:** DXVK · **Pin:** `736e80bedeb4` (2 Dec 2026), submodule `subprojects/dxbc-spirv` at ffb2ce3d07ac (29 Nov 2026) · **AI rules:** [short form](../00-ai-rules.md#dxvk)
> **Read this when:** a D3D9, D3D10 or D3D11 game renders wrongly in one effect and the cause may be shader translation; you need to know what a compile flag or option does to the generated code; you are fixing a translation bug, adding a pass or an opcode in dxbc-spirv; you want to reproduce a shader bug outside the game; you are judging whether a DXVK bump changed shader output.
> **Read first:** [04](04-pipelines-and-shaders.md) (what a `DxvkIrShader` is, when it is converted, the shader cache, linkage). Driver features that change the paths here are in [09](09-vulkan-requirements-and-drivers.md).
> **Covers:** `subprojects/dxbc-spirv/` in the DXVK tree (`subprojects/dxbc-spirv/dxbc/`, `subprojects/dxbc-spirv/sm3/`, `subprojects/dxbc-spirv/ir/`, `subprojects/dxbc-spirv/ir/passes/`, `subprojects/dxbc-spirv/spirv/`, `subprojects/dxbc-spirv/tools/`, `subprojects/dxbc-spirv/tests/`, `README.md`, `subprojects/dxbc-spirv/ir/ir.md`); its callers `src/dxvk/dxvk_shader_ir.cpp`, `src/dxvk/dxvk_device.cpp` (`determineShaderOptions()`), `src/d3d11/d3d11_shader.cpp`, `src/d3d9/d3d9_shader.cpp`; the dxbc-spirv history (1104 commits, 29 June 2025 to the pin) in its own clone. Hashes of dxbc-spirv commits are printed with `git log --abbrev=8` in that clone; DXVK hashes are from the DXVK tree. Turnip facts are from Mesa at d6cc2dc2e495 and are marked [other].

## 1. The model in one screen

```text
D3D11  D3D11ShaderConverter::convertShader          D3D9  D3D9ShaderConverter::convertShader
        dxbc::Container ─► dxbc::Converter                 util::ByteReader ─► sm3::Converter
        (or createPassthroughGs)                            + D3D9ShaderLowerLegacyInputPass (DXVK)
        + lowerBuiltIns (DXVK)                                   │
                 └──────────────► ir::Builder  (SSA-ish IR, still typeless, scoped control flow)
DxvkIrShader::convertShader (once per shader, on a worker or "Early compile")
        LowerIoPass::resolveXfbOutputs, demoteMultisampledSrv (if DisableMsaa)
        ir::legalizeIr(builder, CompileOptions)   ── about 25 passes, fixed-point loops
        DxvkIrLowerBindingModelPass               ── D3D registers → DXVK bindings, push data
        ir::Serializer ─► stored IR  (this is what the shader cache keeps)
DxvkIrShader::getCode(layout, linkage) (once per pipeline library or pipeline)
        ir::Deserializer ─► LowerIoPass fix-ups for the linkage ─► spirv::SpirvBuilder ─► SPIR-V 1.6
```

- dxbc-spirv is a separate project by the DXVK maintainer, used as a meson subproject (`dxbc_spirv = subproject('dxbc-spirv')` in DXVK's `meson.build`). It replaced DXVK's in-tree `src/dxbc` (D3D10/11) and `src/dxso` (D3D9) compilers. D3D11 switched in September 2025 and D3D9 in May 2026; both are in 3.0 (23 June 2026) [src].
- It has its own IR, documented in `subprojects/dxbc-spirv/ir/ir.md`, and does all the hard work as IR passes before SPIR-V generation, which is a mostly one-to-one lowering in `subprojects/dxbc-spirv/spirv/spirv_builder.cpp` [src].
- The expensive part (parse, convert, legalise) runs **once per shader**, and its result is cached on disk; only the cheap part (link-time I/O fix-ups and SPIR-V emission) runs per pipeline [src: `DxvkIrShader::convertShader`, `DxvkIrShader::getCode`].
- Correctness choices that used to be scattered through the old compilers (division by zero, D3D9 multiply-by-zero, float-to-int clamping, out-of-bounds scratch, NaN in saturate) are now explicit IR operations or lowering passes, each with an option. Section 7 lists them.

## 2. Map

| Path (DXVK tree) | What lives there | Start at |
|---|---|---|
| `subprojects/dxbc-spirv/dxbc/dxbc_container.cpp` | DXBC container and chunk headers (`Container`, `ChunkHeader`), FourCC check | `Container::checkFourCC` |
| `subprojects/dxbc-spirv/dxbc/dxbc_parser.cpp` | SM4/5 token decoding; `Parser::getShaderInfo()` | `Parser` |
| `subprojects/dxbc-spirv/dxbc/dxbc_converter.cpp` | SM4/5 to IR, one handler per instruction (`handleIntDivide`, `handleDiscard`, …), float modes, HS/DS/GS state | `Converter::convertShader` |
| `subprojects/dxbc-spirv/dxbc/dxbc_io_map.cpp` | Signatures to IR inputs and outputs, tessellation factor clamping, I/O bound checks | `IoMap` |
| `subprojects/dxbc-spirv/dxbc/dxbc_resources.cpp`, `subprojects/dxbc-spirv/dxbc/dxbc_registers.cpp` | Resource declarations, temporaries, indexable temps, immediate constant buffer | `ResourceMap` |
| `subprojects/dxbc-spirv/dxbc/dxbc_interface.cpp` | SM5 class linkage chunk (`InterfaceChunk`) | `InterfaceChunk` |
| `subprojects/dxbc-spirv/dxbc/dxbc_signature.cpp` | ISGN/OSGN parsing; DXVK uses it for D3D11 input layouts (`44d34486`) | `Signature` |
| `subprojects/dxbc-spirv/sm3/sm3_converter.cpp` | Shader Model 1–3 to IR; `Options` with `isSWVP`, `fastFloatEmulation`, `forceDynamicTextureType` | `Converter::convertShader` |
| `subprojects/dxbc-spirv/sm3/sm3_parser.cpp`, `subprojects/dxbc-spirv/sm3/sm3_io_map.cpp`, `subprojects/dxbc-spirv/sm3/sm3_resources.cpp` | SM1–3 tokens, I/O registers, constants and samplers | `Parser` |
| `subprojects/dxbc-spirv/ir/ir.h`, `subprojects/dxbc-spirv/ir/ir.cpp`, `subprojects/dxbc-spirv/ir/ir.md` | Types, `OpCode`, `OpFlag`, `Op`, the rules | `ir.md` |
| `subprojects/dxbc-spirv/ir/ir_builder.cpp` | `Builder`: the op list, uses, `add`, `addBefore`, `rewriteOp` | `class Builder` |
| `subprojects/dxbc-spirv/ir/ir_serialize.cpp` | `Serializer` and `Deserializer` (variable-length token format) | `Serializer` |
| `subprojects/dxbc-spirv/ir/ir_legalize.cpp` | `CompileOptions` and `legalizeIr()`: the pass order | `legalizeIr` |
| `subprojects/dxbc-spirv/ir/ir_dominance.cpp`, `subprojects/dxbc-spirv/ir/ir_divergence.cpp` | `DominanceGraph`, `DivergenceAnalysis` | section 8 |
| `subprojects/dxbc-spirv/ir/ir_disasm.cpp` | IR disassembler (`--ir-asm`) | `Disassembler` |
| `subprojects/dxbc-spirv/ir/passes/` | The passes (section 5) | `ir_legalize.cpp` |
| `subprojects/dxbc-spirv/spirv/spirv_builder.cpp` | `SpirvBuilder`: IR to SPIR-V, float controls, `ResourceMapping` callbacks | `SpirvBuilder::buildSpirvBinary` |
| `subprojects/dxbc-spirv/tools/dxbc_compiler.cpp`, `subprojects/dxbc-spirv/tools/dxbc_disasm.cpp` | Stand-alone compiler and disassembler | section 9 |
| `subprojects/dxbc-spirv/tests/` | Unit tests, SPIR-V reference comparison, IR test shaders in `subprojects/dxbc-spirv/tests/api/` | section 9 |
| DXVK `src/dxvk/dxvk_shader_ir.cpp` | `DxvkIrShader`, the options DXVK passes, `DxvkIrLowerBindingModelPass`, `DxvkShaderResourceMapping`, `DxvkDxbcSpirvLogger` | `DxvkIrShader::convertShader` |
| DXVK `src/d3d11/d3d11_shader.cpp`, `src/d3d9/d3d9_shader.cpp` | The two `DxvkIrShaderConverter` implementations | `convertShader` |

`subprojects/dxbc-spirv/dxbc/dxbc_api.h` declares two convenience functions, `compileShaderToIr()` and `compileShaderToLegalizedIr()`; DXVK includes the header (`src/dxvk/dxvk_shader_ir.h`) but calls neither, and neither does `dxbc_compiler`. DXVK's real interface is `DxvkIrShaderConverter` in `dxvk_shader_ir.h` plus each front end's `Converter::Options`, and `subprojects/dxbc-spirv/dxbc/dxbc_interface.*` is SM5 class linkage, not an API [src].

## 3. What it replaced, and what changed for users

The switch-over, all in DXVK and all first released in 3.0 (23 June 2026) [src: `git tag --contains`]:

| Commit | Date | Change |
|---|---|---|
| `83661d18` | 26 Aug 2025 | dxbc-spirv added as a submodule |
| `44d34486` | 31 Aug 2025 | D3D11 input layouts parsed with dxbc-spirv's signature code |
| `0b614ff9` | 1 Sep 2025 | Device-global shader compile options (`DxvkShaderOptions`, filled by `determineShaderOptions()`) |
| `dd36f85a` | 1 Sep 2025 | `DxvkIrShader`, the dxbc-spirv shader implementation |
| `5fd6f4fc` | 2 Sep 2025 | D3D11 wired up behind `d3d11.useDxbcSpirv` (default off) |
| `b04e5c75` | 3 Sep 2025 | Conversion made fully asynchronous |
| `bd20ebe9`, `1344f8e3` | 12 Sep 2025 | D3D11 uses the shader cache; `d3d11.useDxbcSpirv` default on |
| `4ea92589`, `fcc91dc8` | 19 Sep 2025 | Legacy D3D11 compiler disabled, then `src/dxbc` deleted (`dxbc_compiler.cpp` alone was 8460 lines) |
| `061202cf`, `64df9525` | 19 and 27 May 2026 | D3D9 hooked up behind `d3d9.useDxbcSpirv`, then on by default |
| `0d72ff05`, `aeb0f217`, `08b47b58` | 29 May 2026 | D3D9 always uses dxbc-spirv; `src/dxso` removed; the SWVP shader generator rebuilt on the IR |
| `cd87a9e4` | 29 May 2026 | DXVK's own SPIR-V module builder removed |

What a user sees [src]:

- Options removed with the old compilers: `d3d11.useDxbcSpirv` (`4ea92589`), `d3d9.useDxbcSpirv` (`0d72ff05`), `d3d11.invariantPosition`, `d3d11.floatControls` (`34a37f3c`), `d3d9.strictConstantCopies`, `d3d9.strictPow`, `d3d9.invariantPosition` (`0b600963`). A `dxvk.conf` that still sets them is ignored for those keys, with no warning; the stale keys still appear under "Effective configuration" in the log (`Config::logOptions()`).
- `d3d11.forceVolatileTgsmAccess` became `d3d11.forceComputeLdsBarriers` (`54746cea`: "Misleading because that's not what's happening with the new compiler").
- `d3d9.useFP16` now defaults to False (`94c313b5`: "Games are dumb and require mediump to actually be highp in too many places").
- The shader cache (in [04](04-pipelines-and-shaders.md#4-the-shader-cache-dxvk_shader_cachecpp)) exists because conversion is now expensive enough to be worth caching, and it stores dxbc-spirv IR.

## 4. The IR (`subprojects/dxbc-spirv/ir/ir.h`, `subprojects/dxbc-spirv/ir/ir.md`)

- **Values.** Every instruction defines an `SsaDef`. Declarations come first (`EntryPoint`, `Constant*`, `Set*`, `Dcl*`, `Debug*`); code follows in functions. Forward references are allowed only from `Debug*`, branches and switches to blocks, and `Phi` [src: `ir.md`].
- **Literals go last.** An `Op`'s operands are SSA references followed by literal operands; `getFirstLiteralOperandIndex()` finds the split. That is why enum parameters such as `ir::Construct` on `Label` sit at the end [src: `ir.md`].
- **Types.** Scalars (`ScalarType`: bool, i/u 8–64, f16/f32/f64, `MinF16`-style min-precision types, `Unknown`), vectors, structs and arrays. The front ends emit *untyped* code: `Unknown` and the `AnyI*` kinds are resolved later by `PropagateTypesPass`, and `ConsumeAs` marks the place where a typeless register is read as a concrete type. `ConsumeAs` must not survive legalisation ("In the final shader binary, no `ConsumeAs` instructions shall remain") [src: `ir.md`, `ir_pass_propagate_types.h`].
- **Flags.** `Precise`, `NonUniform` (on descriptor loads), `SparseFeedback`, `NoNan`, `NoInf`, `NoSz`. `SetFpMode` declares the default flags, rounding and denormal mode per float type; per-instruction flags are *additive* to the default ("if the default mode specifies `Precise` then any instructions returning the given type will also be assumed to be `Precise`"). Only round-to-zero and round-to-nearest-even are allowed [src: `ir.md`].
- **Control flow.** Front ends emit *scoped* control flow (`ScopedIf`, `ScopedLoop`, `ScopedSwitch`, …) because it matches DXBC; it "must be lowered to structured control flow instructions before SSA construction" (`ConvertControlFlowPass`). Structured flow is SPIR-V-like, but the construct type lives on the `Label`, not in a separate selection instruction [src: `ir.md`].
- **Hull shaders.** `EntryPoint` takes two functions, a control-point function and a patch-constant function; "the patch constant function does not include any barriers, these will have to be inserted when lowering" [src: `ir.md`].
- **Opcodes that must be lowered**: `FDot*` and every `*Legacy` op (`FMulLegacy`, `FMadLegacy`, `FDotLegacy`, `FPowLegacy`, `FLog2Legacy`) "follow D3D9 rules w.r.t. multiplication by zero and **must** be lowered". `SpirvBuilder` treats them, `ConsumeAs`, `UMSad` and `EvalIsSame` as invalid input [src: `ir.md`; `spirv_builder.cpp`, the "Invalid opcodes" case].
- **Semantics worth knowing**: `ConvertFtoI` rounds to zero; the packed f32-to-f16 conversion rounds to zero; `BufferQuerySize` returns the element or structure count even for raw buffers ("This differs from D3D semantics"); `FLog2Legacy` clamps −inf to −FLT_MAX; `FindMsb` follows SPIR-V [src: `ir.md`].
- **Serialisation.** `subprojects/dxbc-spirv/ir/ir_serialize.cpp` writes variable-length tokens with operands encoded relative to the current definition, so the stored IR is compact; it is the format of the DXVK shader cache and of `dxbc_compiler --ir` [src].

## 5. The passes, in the order `legalizeIr()` runs them

`subprojects/dxbc-spirv/ir/ir_legalize.cpp` is the only place that fixes the order; `CompileOptions` (`scratchOptions`, `arithmeticOptions`, `min16Options`, `resourceOptions`, `bufferOptions`, `scalarizeOptions`, `syncOptions`, `derivativeOptions`, `cseOptions`, `descriptorIndexing`, `bufferIndexing`) carries one options struct per pass [src].

| Step | Pass (file under `subprojects/dxbc-spirv/ir/passes/`) | What and why | Needed for correctness? |
|---|---|---|---|
| 1 | `ConvertControlFlowPass` (`ir_pass_cfg_convert.cpp`), `CleanupControlFlowPass` | Scoped to structured flow; drop unreachable blocks and constant branches | Yes: SSA and SPIR-V need structured flow |
| 2 | `FunctionCleanupPass::runResolveSharedTempPass` (`ir_pass_function.cpp`), `SsaConstructionPass` (`ir_pass_ssa.cpp`) | Temporaries shared between functions become parameters; registers become SSA values (the header cites Braun et al.) | Yes |
| 3 | `LowerMin16Pass` | `MinF16` and min-precision integers become 16- or 32-bit types; `MinValue`/`MaxValue` become constants. "Must be run before scalarization" | Yes |
| 4 | `ScalarizePass`, then a loop of `LowerConsumePass::runResolveCastChainsPass` and `ScalarizePass::runResolveRedundantCompositesPass` | Scalar arithmetic (sub-dword types may stay in dword-sized vectors); remove cast chains and pointless composites | Required before later passes match patterns |
| 5 | `CleanupScratchPass` (`ir_pass_scratch.cpp`), then the same loop | Indexable temporaries: copy-from-cbuffer and copy-from-LDS removal, unpacking small or constant-indexed arrays, bound checking. Runs here because "drivers tend to have issues in this area" and it must precede `ConsumeAs` lowering | Bound checking yes; the rest optimise |
| 6 | `PropagateTypesPass`, `PropagateResourceTypesPass`, `ConvertBufferKindPass` | Resolve `Unknown` types; choose the final layout of raw, structured and constant buffers; demote to typed or raw buffers per options | Yes |
| 7 | `RemoveUnusedPass`, `LowerConsumePass::runLowerConsumePass` | First dead-code pass (keeps I/O variables); `ConsumeAs` become casts or conversions | Yes |
| 8 | `ArithmeticPass::runPropagateInvariancePass`, `runEarlyLoweringPasses` | Spread the `Invariant` flag back from invariant outputs; early lowering (`lowerInstructionsPreTransform()`): split and fuse multiply-add, `UDiv`/`UMod`, clamps to min/max, sin/cos if `lowerSinCos`, input built-ins | Yes |
| 9 | Fixed-point loop: `EvalCompileTimePass(true)`, `ArithmeticPass`, `ConditionPass`, `CsePass`, `CleanupControlFlowPass`, `SsaConstructionPass::runResolveTrivialPhiPass`; `RemoveUnusedPass` after each round that changed something | Constant folding and peepholes, boolean select patterns, CSE, CFG cleanup | Optimise (but the derivative step below needs CSE first) |
| 9a | Once, when the loop first stalls: `runInsertExitPhiPass`, `EvalCompileTimePass(false)`, `DescriptorIndexingPass`, `BufferIndexingPass`, then `DerivativePass` looped with `CsePass`, then trivial phis | Descriptor de-duplication and "conditional discrete access into an array"; re-rolling conditional buffer loads into dynamic indexing; derivative hoisting. The loop then continues | Derivatives: yes, for D3D semantics in divergent flow |
| 10 | `ArithmeticPass::runLateLoweringPasses`, `RemoveUnusedPass` | Late lowering (`lowerInstructionsPostTransform()`): `FDot*` and the `*Legacy` ops, float-to-int, the Nvidia int-to-float workaround, packed f16 conversions, `UMSad`, clamp re-fusion. Placed after the peephole loop so the loop works on the compact ops [inferred] | Yes |
| 11 | `FunctionCleanupPass::runRemoveParameterPass` until no progress | Drop unused parameters and returns | Optimise |
| 12 | `RemoveUnusedPass`, `runRemoveUnusedFloatModePass` | Last dead code; remove `SetFpMode` for unused float types "since those types may be unsupported" | Yes (f64 modes on drivers without f64 controls) |
| 13 | `SyncPass` | "Run synchronization fix-up pass last, as this somewhat relies on CSE": ROV locks, optional LDS and UAV barriers, barrier scopes | Yes for ROVs |

Not in `legalizeIr()` but called by DXVK [src: `dxvk_shader_ir.cpp`]: `LowerIoPass` (`ir_pass_lower_io.cpp`). At conversion: `resolveXfbOutputs` (stream output) and `demoteMultisampledSrv` (`d3d11.disableMsaa`). Per linkage in `getCode`: `changeGsInputPrimitiveType`, flat and sample interpolation, `swizzleOutputs`, `resolveMismatchedIo` or semantic matching, `resolvePatchConstantLocations`; and for every pixel shader, linkage or not, `resolveUnwrittenPsOutputs` (outputs widened to vec4 with unwritten components set to 0, from c7f06970). The linkage side is in [04, section 9](04-pipelines-and-shaders.md#9-stage-interface-matching-and-the-fix-ups).

## 6. The options DXVK passes, and why

`DxvkIrShader::convertShader` fills `CompileOptions` from `DxvkShaderOptions` (device-wide, from `DxvkDevice::determineShaderOptions()`), adjusted per API by `D3D11Device::GetShaderOptions` and the D3D9 device [src].

| Option | DXVK value | Pass default | Where the flag comes from |
|---|---|---|---|
| `arithmeticOptions.lowerSinCos` | `LowerSinCos` | false | Intel (Mesa or Windows) before Xe3, or `dxvk.lowerSinCos` |
| `arithmeticOptions.lowerF32toF16`, `lowerConvertFtoI` | `LowerF32toF16`, `LowerFtoI` | true | Set on every driver except RADV ("RADV generally does the right thing") |
| `arithmeticOptions.hasNvUnsignedItoFBug` | `LowerItoF` | false | Nvidia proprietary before 580 |
| `arithmeticOptions.lowerUdiv` | true | false | Constant; see pitfall P4 |
| `min16Options.enableFloat16`, `enableInt16` | `Supports16BitArithmetic` | true | `shaderFloat16`; cleared for D3D9 unless `d3d9.useFP16` |
| `bufferOptions.useTypedForRaw` | ssbo alignment > 16 | false | `minStorageBufferOffsetAlignment` |
| `bufferOptions.useTypedForStructured` | ssbo alignment > 4 | false | same |
| `bufferOptions.useRawForTypedAtomic` | ssbo alignment ≤ 4 | false | same |
| `bufferOptions.forceFormatForTypedUavRead` | `TypedR32LoadRequiresFormat` | false | R32 formats lack `VK_FORMAT_FEATURE_2_STORAGE_READ_WITHOUT_FORMAT_BIT` |
| `bufferOptions.useTypedForSparseFeedback` | true | false | constant |
| `syncOptions.insertLdsBarriers`, `insertUavBarriers` | `InsertSharedMemoryBarriers`, `InsertResourceBarriers` | false | `d3d11.forceComputeLdsBarriers`, `d3d11.forceComputeUavBarriers` |
| `cseOptions.relocateDescriptorLoad`, `resolveOverlappingLoads` | true | false | constant |
| `derivativeOptions` | hoist non-trivial derivative ops, not implicit-LOD ops, hoist descriptor loads | same | constant |
| `descriptorIndexing.optimizeDescriptorIndexing` | only with `SupportsResourceIndexing` | false | device |

SPIR-V options in `DxvkIrShader::getCode` [src]: `includeDebugNames = true`; `nvRawAccessChains`; `dualSourceBlending` from the linkage; `zeroInitializeScratch` from `dxvk.zeroShaderScratchMemory` (undocumented in `dxvk.conf`, set for `iw6sp64_ship.exe` in `src/util/config/config.cpp`); `maxCbvSize` and `maxCbvCount` from the UBO limits. Rounding and denormal modes are offered to the builder **only if** the device has independent denorm modes, RTE for f32 and flush-to-zero for f32, because "just enabling RTE on FP32 causes a ~20% performance drop" on Nvidia; `floatControls2` only inside that block and with signed-zero/inf/NaN preservation for f32.

D3D11 front-end options (`D3D11ShaderConverter::convertShader`) [src]: `boundCheckShaderIo = true`; `limitTessFactor = true`; `lowerIcb` only when `LowerConstantArrays` is set and the immediate constant buffer is over 64 bytes (`MaxEmbeddedIcbSize`), placed at register 14 (`D3D11_COMMONSHADER_CONSTANT_BUFFER_API_SLOT_COUNT`); class-instance data at 15. `LowerConstantArrays` is set on every driver except RADV, NVK, Turnip, Honeykrisp, llvmpipe and ANV, because "Mesa drivers generally optimize large constant arrays to a buffer".

**What upstream Turnip would get; the phone's own driver may differ.** The phone's logs name Qualcomm's driver, 512.800.39 (`research/STATE.md`). Windows games run under GameNative's Graphics Driver "Wrapper" with the fork build "Turnip Gen8 V30" (`kit/wine/ENHANCED.md`); which driver ID DXVK sees through that wrapper has not been logged [lead: the DXVK log's device lines on the phone]. The rest of this paragraph is upstream Turnip [inferred from the code above, with Turnip properties from `tu_device.cc` at the Mesa pin, other], not a reading of the phone: Turnip is not RADV, so `LowerFtoI` and `LowerF32toF16` are on; it is excluded from `LowerConstantArrays`; `minStorageBufferOffsetAlignment` is 4, so raw and structured buffers stay SSBOs and typed UAV atomics become raw; `shaderFloat16` is true; independent denorm and rounding modes, RTE f32, flush f32 and `shaderFloatControls2` are all advertised, so float controls and float_controls2 are both used. The Adreno 830 is an `A8XX` chip in Mesa's device table, where f16 denormals are preserved, not flushed. If DXVK sees Qualcomm's own driver instead, none of those properties was read [lead: `vulkaninfo` on the phone]; from the code alone it would also get `LowerConstantArrays`.

## 7. Hard semantics, as the code handles them

### Floating point, denormals, NaN

- DXBC: `Converter::emitFloatModes` declares f32 as RTE with denormal flush, f16 and f64 as RTE with denormal preserve. The default flags are `Precise` unless the shader's global flags have `refactoringAllowed`, which removes `Precise` and adds `NoSz` (`handleDclGlobalFlags`); per-instruction precise masks set `Precise` again [src: `dxbc_converter.cpp`].
- SM1–3: f32 and f16 are declared with `NoSz` (never `Precise`), RTE, flush for f32 and preserve for f16 [src: `sm3_converter.cpp`].
- `SpirvBuilder::emitSetFpMode` emits an execution mode only if the caller listed it as supported; otherwise the driver default applies. With float_controls2 it uses `FPFastMathMode` decorations and the fast-math default execution mode; without it, `NoContraction` on precise instructions and `SignedZeroInfNanPreserve` where the lenient flags are not all set [src: `spirv_builder.cpp`].
- Saturate: the converter clamps in a way that will "flush any NaN values to zero as required by D3D" [src: `dxbc_converter.cpp`].
- D3D9 multiply-by-zero: `sm3::Converter::emitFMul`, `emitFMad`, `emitFDot`, `emitFDotAdd`, `emitFPow` emit the `*Legacy` ops unless `fastFloatEmulation` is set. `ArithmeticPass` always lowers them (`lowerMulLegacy` defaults to true and DXVK does not change it): `emitMulLegacy` turns a·b into (b==0 ? 0 : a)·(a==0 ? 0 : b). With `fastFloatEmulation` the converter uses plain `FMul` and instead clamps a few results (`nrm`'s inverse length, `exp`) to FLT_MAX [src: `sm3_converter.h`, `sm3_converter.cpp`, `ir_pass_arithmetic.cpp`]. There is no native "mulz" in the SPIR-V; drivers on the `hasMulz` list (RADV, NVK, AMD open source from 2.0.316, Nvidia from 565.57.1, in `d3d9_options.cpp`) are expected to recognise the select pattern [inferred].
- `d3d9.floatEmulation`: Auto is Strict on `hasMulz` drivers and Enabled (fast) elsewhere, so Turnip and Qualcomm get the fast path. **False behaves like Strict**: `fastFloatEmulation` is set only for `D3D9FloatEmulation::Enabled`, and nothing tests for `Disabled`, although `dxvk.conf` says False will "Disable float emulation completely" [src: `d3d9_shader.cpp`, grep of `D3D9FloatEmulation::`].

### Integer division

- The DXBC front end emits plain `UDiv` and `UMod` (`handleIntDivide`). `ArithmeticPass::lowerUDiv` always rewrites them: a constant non-zero divisor is kept, a constant zero divisor gives −1, anything else calls a helper built by `buildUdivFunc` that returns (−1, −1) for a zero divisor. Control flow is used, not a select, because "some drivers will optimize any trivial checks for the divisor being zero"; "NIR will deal with it on Mesa" [src: `ir_pass_arithmetic.cpp`].

### Float-to-int and f32-to-f16

- `ConvertFtoI` is round-to-zero and, when `lowerConvertFtoI` is set, goes through a helper that clamps to the target range (D3D wants saturation, SPIR-V leaves it undefined). `lowerF32toF16` replaces packed conversion with a helper "to get more correct round-to-zero behaviour" [src: `ir_pass_arithmetic.h`].

### Min-precision

- `min16float` and `min10float` become f16 only with `enableFloat16`; min-precision integers become 16-bit only with `enableInt16`; otherwise 32-bit. DXVK ties both to `shaderFloat16` (`Supports16BitArithmetic`), and D3D9 clears it unless `d3d9.useFP16` [src: `ir_pass_lower_min16.h`, `dxvk_shader_ir.cpp`, `d3d9_device.cpp`].

### Derivatives and control flow

- `DerivativePass` ("fix up derivatives in non-uniform control flow") hoists derivative-consuming instructions into a predecessor block that is quad-uniform, or computes explicit derivatives for implicit-LOD sampling, using `DivergenceAnalysis`. `hoistDescriptorLoads` lets it move descriptor loads too, which "may be unsafe in a D3D12 environment" but is needed to move `QueryLOD` (the comment's name for the LOD query), which "cannot be emulated with explicit derivative calculations" [src: `ir_pass_derivative.h`].
- Discard is `Demote`, not terminate, so derivatives stay valid after a discard (`handleDiscard`) [src: `dxbc_converter.cpp`].

### Uninitialised values and out-of-bounds scratch

- `ir.md` defines `Undef` and advises zero-initialising "for robustness reasons"; `SpirvBuilder::emitUndef` emits a null constant, not `OpUndef` [src].
- Scratch (indexable temporaries): `CleanupScratchPass` with `enableBoundChecking` (default true) grows each array by one element, clamps the index and keeps that last element zero, so out-of-bounds reads return 0 and writes go nowhere harmful (reworked in 1a6c74d7) [src: `ir_pass_scratch.h`].
- Whole-array zero-initialisation of scratch is a separate, off-by-default SPIR-V option (`zeroInitializeScratch`, e855e8cb), after bb1e81d7 removed it and bf14419e restored it because "some games do actually rely on this" [src].
- Shader I/O: `boundCheckShaderIo` checks the vertex index of per-vertex inputs against the real vertex count (`dxbc_io_map.cpp`) [src].

### Raw and structured buffers

- `ConvertBufferKindPass` keeps raw and structured buffers as SSBOs where the device's alignment allows and demotes them to typed buffers where it does not; structures whose size is a multiple of `minStructureAlignment` stay structured. Sparse-feedback loads always use typed buffers in DXVK. `CsePass` with `resolveOverlappingLoads` merges overlapping loads (e68adee3) and `BufferIndexingPass` re-rolls conditional loads (7986534d) [src].

### Tessellation and geometry

- Hull shaders: tessellation factors are clamped to [0, `maxTessFactor`] in `dxbc_io_map.cpp`; with `limitTessFactor` the limit is also `FMin`'d with the `eTessFactorLimit` built-in, which DXVK's `lowerBuiltIns` rewrites into hull-shader push data that the D3D11 context fills from `min(maxTessellationGenerationLevel, 64, d3d11.maxTessFactor)` [src: `dxbc_io_map.cpp`, `d3d11_shader.cpp`, `d3d11_context.cpp`].
- Geometry: a geometry-shader slot given a non-GS shader (stream output on a VS) gets `Converter::createPassthroughGs`. Stream output is resolved at conversion by `LowerIoPass::resolveXfbOutputs`; the input primitive can be changed at link time [src].

### Compute synchronisation and ROVs

- `SyncPass` detects simple atomic load/store patterns, wraps rasteriser-ordered accesses in a lock function (fragment-shader interlock in SPIR-V), and with `insertLdsBarriers` / `insertUavBarriers` finds hazards using dominance and post-dominance and inserts barriers at a common dominator. With `allowWorkgroupCoherence` false (the default, acf860cf), UAV barriers are always global [src: `ir_pass_sync.cpp`, `ir_pass_sync.h`].
- ROVs are advertised in D3D11 only with `fragmentShaderPixelInterlock` (`d3d11_features.cpp`); Turnip does not expose `VK_EXT_fragment_shader_interlock` at the Mesa pin [other], so feature level 12_1 is not reported there.

### Direct3D 9

- `sm3::Converter` options: `isSWVP` (vertex shaders under software vertex processing, with larger constant banks: ed453716), `forceDynamicTextureType` (pixel shaders with `forceSamplerTypeSpecConstants`), `fastFloatEmulation`. DXVK then runs `D3D9ShaderLowerLegacyInputPass` [src: `d3d9_shader.cpp`]. The SWVP generator and fixed function are in [07](07-d3d9-and-d3d8.md).

## 8. Analyses: dominance and divergence

- `DominanceGraph` (`subprojects/dxbc-spirv/ir/ir_dominance.h`) gives dominators and post-dominators of blocks and definitions (`dominates`, `postDominates`, `getImmediateDominator`, `getClosestCommonDominator`, `defDominates`).
- `DivergenceAnalysis(builder, dominance)` (`subprojects/dxbc-spirv/ir/ir_divergence.h`) gives `getUniformScopeForDef()`, the widest `Scope` (thread, quad, subgroup, workgroup, global) at which a value is uniform, from inputs, built-ins, block conditions and loop exits; `functionIsPure()` reports functions that return the same result for the same inputs (its header comment).
- Users: `DerivativePass`, `SyncPass` and `DescriptorIndexingPass` (both analyses); `CsePass` and `CleanupScratchPass` (dominance); the disassembler, which can show divergence [src: grep of the two class names].
- Each pass constructs the analyses it needs; nothing keeps them up to date across passes [inferred from the constructors], so a pass that changes the CFG and then queries an old analysis is a bug.

## 9. Tests and tools, and reproducing a shader bug outside a game

Build (`meson_options.txt`): `enable_tests` and `enable_tools` default false; `enable_sm3`, `enable_sm5`, `enable_spirv` default true (3aa9120e) [src]. Build dxbc-spirv on its own, from a copy outside the pinned tree:

```text
meson setup build -Denable_tools=true -Denable_tests=true
ninja -C build
```

The README's sequence runs `meson configure -Denable_tools=true` before entering the build directory; pass the options to `meson setup` as above [inferred].

- `dxbc_compiler shader.dxbc --spv out.spv` (and `--ir out.ir`, `--ir-asm`, `--convert-only`, `--gs-passthrough`, `--no-debug`, `--benchmark`). The parser also accepts `--ir-input`, `--lds-barriers`, `--uav-barriers`, `--compact-ids` and `--debug`, which the help text does not list. Input without a DXBC FourCC is treated as SM1–3 [src: `subprojects/dxbc-spirv/tools/dxbc_compiler.cpp`].
- `dxbc_disasm shader.dxbc`: DXBC or SM1–3 disassembly, not identical to d3dcompiler's [src: `README.md`, `dxbc_disasm.cpp`].
- `test_dxbc_spv`: unit tests of the IR, serialisation, type propagation, signatures and utilities. `test_spirv_lowering <dir>`: builds SPIR-V for every IR test shader in `subprojects/dxbc-spirv/tests/api/` and compares it **byte for byte** with `<dir>/<category>/<name>.ref.spv`; it prints "has changed" and writes `<name>.new.spv`, `--regen` overwrites references, `--gen-new` creates missing ones. The reference files are **not in the repository**, a missing reference is not a failure, and the program exits 0 whatever the comparisons found (1 only for an unrecognised option) [src: `subprojects/dxbc-spirv/tests/test_spirv.cpp`]. `test_api_dump` prints the IR of the test shaders. CI only compiles (`subprojects/dxbc-spirv/.github/workflows/test-build-linux.yml`).

Reproducing:

1. Get the shader: run the game with `DXVK_SHADER_DUMP_PATH=<dir>`. D3D11 writes `<name>.dxbc`, D3D9 `<name>.sm3_dxbc`, and DXVK writes `<name>.spv` [src: `dumpSource`, `DxvkIrShader::dumpSpv`]. Setting the dump path **turns the shader cache off** (`dxvk_device.cpp`), so every shader is converted fresh. The dumped `.spv` is `getCode(nullptr, nullptr)`: no layout and no linkage, so it is not byte-identical to what any pipeline used.
2. Compile it stand-alone with `dxbc_compiler --ir-asm --spv`. The tool's options are **not DXVK's**: default `CompileOptions` plus sparse feedback, dynamic buffer indexing, the two CSE options and descriptor indexing; no float-to-int or f32-to-f16 switches from the device, no binding-model pass, no linkage, and float_controls2 off [src: `dxbc_compiler.cpp`]. A bug that needs DXVK's flags may not reproduce; compare with the dump of step 1.
3. Validate and bisect: run `spirv-val` on both [lead: not in either tree]; bisect dxbc-spirv by rebuilding DXVK with the submodule at each commit, with `DXVK_SHADER_CACHE=0` so the cache cannot serve stale IR.
4. Report: the owner files it, following [the AI rules](../00-ai-rules.md#dxvk). DXVK's bug form asks for GPU, driver, Wine and DXVK versions, an apitrace and the log, and asks the reporter to confirm the text is not "copy-pasted an LLM-generated response" [src: `.github/ISSUE_TEMPLATE/bug_report.yml`]. Attach the dumped `.dxbc` and the `--ir-asm` output only if it is the owner's own content to share; a game's shader is game material and stays out of this repository.

## Invariants

- **I1.** `legalizeIr()` alone decides pass order. `LowerMin16Pass` runs before `ScalarizePass`; `CleanupScratchPass` before `runLowerConsumePass`; `SyncPass` last; `ConvertControlFlowPass` first [src: `ir_legalize.cpp`].
- **I2.** No `ConsumeAs`, `FDot*`, `*Legacy`, `UMSad` or `EvalIsSame` reaches `SpirvBuilder`; it treats them as invalid [src].
- **I3.** The IR stored in the shader cache is post-legalisation and post-binding-model. Anything that depends on pipeline state must be done in `getCode`, never in `convertShader`, or the cache will serve it to the wrong pipeline [src: `DxvkIrShader`].
- **I4.** Per-instruction float flags only add to `SetFpMode`'s defaults; a pass may drop `Precise` only where neither says it [src: `ir.md`].
- **I5.** Every new opcode needs a case in each switch over `OpCode`: `ir.h`/`ir.cpp`, `ir.md`, `ir_divergence.cpp`, `ir_pass_cse.cpp`, `ir_pass_derivative.cpp`, `ir_pass_remove_unused.cpp`, `ir_pass_scalarize.cpp`, `spirv_builder.cpp` (as in d86fdbda and b01507df) [src].
- **I6.** Float modes declared for an unused type are removed (`runRemoveUnusedFloatModePass`), because the device may not support them [src].

## Pitfalls

- **P1.** Swapped UAV sync flags in the DXBC enum: `SyncFlag::eUavMemoryGlobal` and `eUavMemoryLocal` had each other's bits, so `sync` instructions got the wrong UAV scope. Fixed in 0981a3ed (14 Nov 2026, `dxbc_types.h`) [src].
- **P2.** An optimisation that treated floats in an equality-select pattern like integers was reverted (6196cc6c, revert of 85eee762): "Technically incorrect for signed zero". Patterns on floats must respect `NoSz` [src].
- **P3.** Scratch zero-initialisation: removed (bb1e81d7, June 2026), restored (bf14419e: games rely on it, and the removal "broke out-of-bounds reads"), then made optional with bound checking reworked (e855e8cb, 1a6c74d7); DXVK turns it on per game (`eae53c4a`, `f12a4348`). A game with garbage in one effect after an update may need `dxvk.zeroShaderScratchMemory` [src].
- **P4.** `ArithmeticPass::Options::lowerUdiv` is dead: nothing reads it, and `lowerUDiv` runs unconditionally (since 304a7080). Setting it false does not remove the division-by-zero handling [src: grep].
- **P5.** `d3d9.floatEmulation = False` is Strict, not off (section 7) [src].
- **P6.** `min(-a, -a)` was folded wrongly (aa18e0b0); function side-effect detection left empty functions in place (1dfc1d02); an expression cache was not cleared (05f37887). Pattern passes in `ir_pass_arithmetic.cpp` are where most regressions land [src].
- **P7.** SM1–3 encoding bugs in October 2026: write mask applied twice in `crs`/`setp` (26f0221b), wrong component index in dynamic input loads (1005c5f0), `breakp` and predicated `if` (8654bc60), bool immediates (2db5c793). D3D9 games that broke between 3.0 and 3.2 should be retested at the pin [src].
- **P8.** Sparse feedback on raw structured loads was wrong until 4dbcde4c (20 Oct 2026) [src].
- **P9.** A stand-alone repro uses different options from DXVK (section 9, step 2); a "cannot reproduce" from the tool is not evidence that the compiler is right.
- **P10.** A local DXVK build with a new submodule but the same `git describe` version keeps the old cached IR; see [04](04-pipelines-and-shaders.md#pitfalls). Use `DXVK_SHADER_CACHE=0` while testing compiler changes.

## How to change it

The AI rules apply: a reproducer first (a dumped shader and the bad output), bisect regressions, no speculative fixes, short commit messages that say why, and the author discloses AI help ([00](../00-ai-rules.md#dxvk)). Changes to dxbc-spirv go to that project and reach DXVK as a "[meta] Update dxbc-spirv" commit (for example `3ae9055e`).

- **Fix a translation bug** (exemplar 0981a3ed, two lines in `subprojects/dxbc-spirv/dxbc/dxbc_types.h`; 4dbcde4c in `subprojects/dxbc-spirv/dxbc/`): find the handler in `dxbc_converter.cpp` or `sm3_converter.cpp`, compare `--convert-only --ir-asm` with the intended semantics, fix the front end rather than adding a pass that patches its output.
- **Add a pass** (exemplar 4a1aba0e, `EvalCompileTimePass`): a new pass file pair (header and source) under `subprojects/dxbc-spirv/ir/passes/` with an `Options` struct if it needs one (`EvalCompileTimePass` takes a bool instead) and a static `runPass` returning whether it changed anything; add it to `meson.build`, to `CompileOptions` if it has options, and to `legalizeIr()` at a position whose preconditions (structured flow, SSA, types resolved, `ConsumeAs` gone) are met. Passes that may enable others belong inside the fixed-point loop and must return true only on real change, or the loop never ends.
- **Add an opcode** (exemplars d86fdbda `FLog2Legacy`, b01507df `EvalIsSame`, 281ff36d `FDotAdd`): `ir.h`, `ir.cpp`, `ir.md`, then every switch listed in I5; either emit it in `spirv_builder.cpp` or add it to the invalid list and lower it in a pass.
- **Change what DXVK passes**: `DxvkIrShader::convertShader` and `getCode` in `src/dxvk/dxvk_shader_ir.cpp`, device flags in `DxvkDevice::determineShaderOptions()`. The cache key's `DxvkIrShaderCreateInfo` holds the whole `DxvkShaderOptions` (compared with `memcmp` in `DxvkIrShaderCreateInfo::eq()`), `flatShadingInputs`, `rasterizedStream` and the stream-output entries, so a new flag there changes the key. D3D9's converter options (float emulation, SWVP, sampler type) are not in it; `D3D9DeviceEx::CreateShaderModule()` hashes them into the shader name instead. An option passed any other way would be served stale IR from the cache [src].

## How to check

- `dxbc_compiler --ir-asm` before and after a change, and `test_spirv_lowering` against references generated from the parent commit (`--gen-new` at the parent, then run at the change).
- In a game: `DXVK_LOG_LEVEL=debug` shows "Early compile" lines and dxbc-spirv's own messages through `DxvkDxbcSpirvLogger`; a conversion failure throws "Failed to convert shader: <name>" from the API converter [src: `d3d11_shader.cpp`, `d3d9_shader.cpp`]. On a compiler worker nothing between `DxvkPipelineWorkers::runWorker()` and `thread::threadProc()` (`src/util/thread.cpp`) catches it; `threadProc()` swallows it with `catch (...)`, so that worker thread ends without a further log line and the shader stays unconverted for the next caller [src; the effect on the remaining workers was not traced].
- On the phone, logs and dumps need the paths described in [09](09-vulkan-requirements-and-drivers.md); no dxbc-spirv measurement or failure has been recorded on the Fold 7.

## In flux at the pin

- dxbc-spirv changes weekly: late October and November 2026 brought `EvalIsSame` and the compile-time evaluation pass (30 Oct), integer range comparisons (1697321c), buffer load re-rolling, the `findmsb` pattern fix (fec65b92), and the last two commits before the pin (ffb2ce3d, 05f37887). DXVK bumped it three times in the last week of November (`5621b786`, `39c40ec7`, `3ae9055e`).
- `ir_pass_arithmetic.cpp` and the pattern passes see the most fixes and reverts; treat a new peephole as the first suspect in a regression.
- The `subprojects/dxbc-spirv/sm3/` front end is six months old in DXVK (default since 27 May 2026) and was still receiving encoding fixes in October.

## Terms

- **IR**: dxbc-spirv's intermediate representation (`subprojects/dxbc-spirv/ir/ir.md`), not SPIR-V.
- **Legalisation**: `legalizeIr()`, the pass pipeline that turns front-end output into IR the SPIR-V builder accepts.
- **Scoped / structured control flow**: the front-end form (`Scoped*`) and the SPIR-V-like form after `ConvertControlFlowPass`.
- **Scratch**: indexable temporaries (`x#` registers in DXBC), private arrays in SPIR-V.
- **LDS**: thread-group shared memory (`groupshared`).
- **Legacy ops**: the `*Legacy` opcodes with D3D9's 0·anything = 0 rule.
- **Linkage**: pipeline-state facts applied in `getCode` ([04](04-pipelines-and-shaders.md)).

## Not covered

- `DxvkIrLowerBindingModelPass` in detail and the descriptor layout ([04](04-pipelines-and-shaders.md), [03](03-memory-and-resources.md)); D3D11 class linkage beyond the option registers ([06](06-d3d11-and-dxgi.md)); D3D9 fixed function and SWVP ([07](07-d3d9-and-d3d8.md)).
- The internals of `ConditionPass`, `EvalCompileTimePass` and most `ArithmeticPass` patterns were read at the level of their headers and the comments named here, not rule by rule.
- `spirv_builder.cpp` was read for float controls, undef, scratch and the invalid-op list, not instruction by instruction.
- How Turnip's compiler treats the select patterns for division and legacy multiply, and whether Qualcomm's driver advertises the same float controls [lead: ir3 and `vulkaninfo` on the phone].

<!-- anchors-ignore: ffb2ce3d07ac ffb2ce3d 05f37887 0981a3ed 6196cc6c 85eee762 4a1aba0e 7986534d e68adee3 1a6c74d7 e855e8cb bf14419e bb1e81d7 26f0221b 2db5c793 1005c5f0 8654bc60 4dbcde4c c7f06970 1dfc1d02 ed453716 b01507df d86fdbda 281ff36d 304a7080 fec65b92 aa18e0b0 acf860cf 3aa9120e 1697321c | commits of the dxbc-spirv repository, verified in its separate clone -->
<!-- anchors-ignore: useDxbcSpirv floatControls invariantPosition strictConstantCopies strictPow forceVolatileTgsmAccess | options removed with the old compilers; they exist only in history (34a37f3c, 0b600963, 54746cea, 0d72ff05, 4ea92589) -->
<!-- anchors-ignore: tu_device.cc | Mesa (Turnip) file, read in the Mesa pin, not in the DXVK tree -->
