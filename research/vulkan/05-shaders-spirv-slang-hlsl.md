# Vulkan 05: shaders in 2026 (SPIR-V, Slang, HLSL, GLSL and the translators)

> Compiled on 2 December 2026 from the SPIR-V registry (cloned 2 December), the Vulkan SDK release notes, Microsoft and Khronos announcements, Slang releases and the DXVK and vkd3d-proton release notes. Labels as in [README](README.md#labels). Sources: [sources.md](sources.md).

## The short version

- **SPIR-V is still version 1.6** (revision 7 in the September 2026 SDK). It grows by extensions: more than 60 SPIR-V extension documents were added or revised since January 2025 **[doc]**.
- **The deepest change is untyped pointers** (`SPV_KHR_untyped_pointers`, required by Roadmap 2026): SPIR-V can now carry LLVM-style opaque pointers, which descriptor heaps and modern compilers both need **[doc]**. The spec also moved from "undefined values" to LLVM-like **poison** semantics in November 2026 **[doc]**.
- **Slang is now the language developers say they prefer** (42% in LunarG's 2026 survey, from about 27% a year earlier). It is a Khronos project with releases every one to three weeks (v2026.23 on 1 December 2026) **[doc]**.
- **HLSL:** Shader Model 6.9 shipped in February 2026 with long vectors, shader execution reordering and opacity micromaps; DXC's SPIR-V back end got major correctness work. Microsoft's plan to accept SPIR-V in DirectX with Shader Model 7 is still unreleased **[doc]**.
- **For translation layers the big news is `dxbc-spirv`:** DXVK 3.0 and vkd3d-proton 3.0 now share one DirectX-bytecode-to-SPIR-V compiler, which fixed long-broken games and cut DXVK's memory use by up to about 1 GiB **[doc]**.
- **On the phone:** shaders from DXVK, vkd3d-proton and the runners are compiled a second time by the GPU driver (Qualcomm's compiler or Turnip's ir3). That second compiler, not the language, decides most of the cost on the Adreno 830 ([section 7](#7-the-second-compiler-the-one-on-the-phone)).

## 1. SPIR-V: still 1.6, growing by extension

The Vulkan SDK 1.4.363 lists **SPIR-V 1.6, revision 7** **[doc]**. There is no SPIR-V 1.7 in the registry **[doc]**.

SPIR-V extensions added or revised since January 2025, by purpose (registry "last modified" dates) **[doc]**:

| Purpose | Extensions |
|---|---|
| Binding and memory | `SPV_EXT_descriptor_heap` (first revision September 2025, updated November 2026); `SPV_KHR_untyped_pointers` (updated June 2026); `SPV_EXT_shader_64bit_indexing` (October 2025); `SPV_NV_push_constant_bank` (December 2025) |
| Correctness and debugging | `SPV_KHR_abort` and `SPV_KHR_constant_data` (March 2026); `SPV_KHR_poison_freeze` (first revision March 2026); `SPV_KHR_fma` (updated June 2026); `SPV_KHR_float_controls` (updated September 2026) |
| Vectors and subgroups | `SPV_EXT_long_vector` (updated July 2026); `SPV_EXT_shader_subgroup_partitioned` (November 2025); `SPV_EXT_split_barrier` (December 2025); `SPV_QCOM_subgroup_size` (March 2026) |
| ML number types and matrices | `SPV_KHR_bfloat16` (January 2025); `SPV_EXT_float8` (April 2025); `SPV_EXT_bfloat16_arithmetic` (August 2026); `SPV_EXT_ocp_microscaling_types` (May 2026); `SPV_EXT_cooperative_matrix_maintenance1` (May 2026); `SPV_KHR_cooperative_matrix` (updated November 2026); `SPV_NV_cooperative_matrix2`; `SPV_NV_cooperative_matrix_decode_vector`; `SPV_ARM_cooperative_matrix_layouts`; `SPV_EXT_cooperative_vector` (first revision 27 July 2026) |
| Tensors and graphs | `SPV_ARM_tensors` (June 2025); `SPV_ARM_graph` (June 2026) |
| Ray tracing | `SPV_EXT_shader_invocation_reorder` and `SPV_NV_shader_invocation_reorder` (October 2026); `SPV_KHR_opacity_micromap` (September 2026); `SPV_AMDX_multi_level_acceleration_structure` (November 2026); updates to `SPV_KHR_ray_tracing`, `SPV_KHR_ray_query`, `SPV_NV_cluster_acceleration_structure`, `SPV_NV_linear_swept_spheres` |
| Qualcomm | `SPV_QCOM_tile_shading` (April 2025); `SPV_QCOM_cooperative_matrix_conversion` (May 2025); `SPV_QCOM_image_processing3` (September 2025); `SPV_QCOM_bfloat16_muladd` (December 2025); `SPV_QCOM_multiple_wait_queues` (May 2026); `SPV_QCOM_image_vector_read_write` (July 2026) |
| Other vendors | `SPV_VALVE_mixed_float_dot_product` (February 2026); `SPV_AMD_weak_linkage` (February 2026); `SPV_SAMSUNG_intrinsic` (June 2026); many `SPV_INTEL_*` (mostly OpenCL and SYCL) |

Two points for the year ahead:

- **`SPV_EXT_cooperative_vector`** is the cross-vendor SPIR-V side of NVIDIA's cooperative vectors (small neural networks inside shaders). The Vulkan registry has no matching `VK_EXT_cooperative_vector` yet **[doc]**, so one is likely to follow **[lead]**.
- **OpenCL 3.1** (SIGGRAPH 2026) made SPIR-V ingestion mandatory **[doc]**, so both Vulkan and OpenCL implementations must now accept SPIR-V.

### Untyped pointers and poison

Classic SPIR-V pointers carry a type. LLVM dropped typed pointers years ago, so every LLVM-based compiler (HLSL in Clang, Slang's back end, OpenCL tools) has had to reconstruct types just to emit valid SPIR-V **[doc]**. `SPV_KHR_untyped_pointers` (Vulkan side August 2025) adds opaque pointers, solves type reinterpretation cleanly, and is what descriptor heaps use to index heaps as raw memory **[doc]**. The proposal names HLSL's move into mainline Clang as a reason **[doc]**.

In spec 1.4.369 (20 November 2026) Vulkan replaced the term "undefined values" with **poison**, defined in the fundamentals chapter, alongside the new `SPV_KHR_poison_freeze` **[doc]**. In LLVM terms, poison is a value that makes later operations that depend on it undefined unless it is "frozen" into an arbitrary but fixed value **[inferred]** (the SPIR-V wording is the authority). For compiler writers this lines SPIR-V's rules up with what LLVM optimisers already assume.

## 2. HLSL

**Shader Model 6.9** reached retail with DXC 1.9.2602.16 and Agility SDK 1.619 (February–April 2026) **[doc]**:

- long vectors (up to 1,024 elements, element-wise operations);
- 16-bit float "specials" (`IsNan`, `IsInf`, `IsNormal` and others for half floats);
- 16- and 64-bit shader operations and wave operations become required;
- DXR 1.2: shader execution reordering and opacity micromaps.

How each maps to Vulkan: long vectors → `VK_EXT_shader_long_vector`; SER → `VK_EXT_ray_tracing_invocation_reorder`; OMM → `VK_KHR_opacity_micromap` **[doc]**. vkd3d-proton 3.1 implements Shader Model 6.9, which so far "only lights up on NVIDIA" **[doc]**.

**DXC's SPIR-V back end.** The February 2026 DXC release lists significant SPIR-V work (layout and ABI correctness, a wider type system, code-generation fixes, debug information) aimed at better behaviour with Vulkan drivers **[doc]**. A 1.10 preview (1.10.2605.37) followed in May **[doc]**. When it enabled the back end in 2022, Microsoft wrote that it does not itself test or verify SPIR-V output **[doc]**; whether that has changed was not found **[lead]**.

**DirectX and SPIR-V.** In September 2024 Microsoft said DirectX 12 will accept SPIR-V once Shader Model 7 ships, as a multi-year plan with Khronos and LLVM **[doc]**. As of December 2026, Shader Model 7 has not been released **[doc]**.

**What came out of GDC 2026 (March)** **[doc]**:

- HLSL proposals for **long vectors** (0026) and a **linear-algebra matrix** type with wave-wide multiply and multiply-accumulate (0035);
- a **DirectX Compute Graph Compiler** for whole ML models (graph optimisation, memory planning, operator fusion);
- **Advanced Shader Delivery** with a shader-compiler plug-in and **partial graphics programs**, which link pre-raster and pixel stages separately (the D3D12 analogue of Vulkan's graphics pipeline libraries);
- **DXR 2.0** (Shader Model 6.10) with cluster-level acceleration structures.

**Standards.** HLSL is being standardised through Ecma Technical Committee 57 **[doc]**. HLSL 202x, a step toward C++-like semantics, has been in DXC behind `-HV 202x` since 2024 **[doc]**. Clang carries HLSL documentation covering expected differences from DXC **[doc]**; when Clang replaces DXC for production use was not found **[lead]**.

## 3. Slang

- **Governance:** NVIDIA's research language became a Khronos-hosted open-source project in late 2024 **[doc]**.
- **Releases:** v2026.2 (10 February) through v2026.22.1 (20 November) and **v2026.23 (1 December 2026)**, per the vcpkg port history **[doc]**.
- **What it is:** an HLSL-like language with modules, generics and interfaces, automatic differentiation (`[Differentiable]`, `fwd_diff`, `bwd_diff`), and one source compiled to SPIR-V, HLSL/DXIL, Metal, WGSL, CUDA and CPU; SlangPy runs it from Python **[doc]**.
- **Adoption:** the preferred shading language of 42% of LunarG's 2026 survey respondents (about 27% in 2025), and 40% use it to produce SPIR-V **[doc]**. It ships in the Vulkan SDK **[doc]**. Sascha Willems's "How to Vulkan in 2026" tutorial uses it throughout **[doc]**.
- **2026 events:** sessions at the first Shading Languages Symposium (February), three SIGGRAPH 2026 courses including "Introduction to Neural Shading" and "Hands-On Machine Learning with Slang", and a GDC 2026 talk on a proof-of-concept console back end **[doc]**.
- **Descriptor heaps:** Slang already emits heap code (a NVIDIA forum report shows its pattern for acceleration structures); feature requests from June 2026 ask for a unified heap stride and full `ResourceDescriptorHeap`/`SamplerDescriptorHeap` support **[doc]**.

## 4. GLSL and others

- **GLSL** stays at 4.6, extended by `GL_EXT_*` and `GL_KHR_*` extensions through glslang; glslang 16.3 (SDK 1.4.350) supports `GL_EXT_descriptor_heap` **[report]**.
- The Real-Time Shading Symposium 2027 programme covers HLSL, SYCL, Rust-GPU and WGSL/WESL next to a heavy Slang track **[doc]**. These matter for tooling and the web; none changes what the phone runs.

## 5. The translators that matter for this project

| Translator | Converts | Used by | 2025–2026 changes |
|---|---|---|---|
| `dxbc-spirv` | Direct3D bytecode (DXBC, Shader Models 1–5) → SPIR-V | DXVK 3.0+ (all shader models), vkd3d-proton 3.0+ (its DXBC path) | Replaced DXVK's legacy translator and vkd3d-proton's old vkd3d-shader path. Fixed games such as Red Dead Redemption 2 in D3D12 mode; more compact SPIR-V; translation fully on worker threads; DXVK keeps a disk cache of its intermediate form because compiles got slower **[doc]** |
| `dxil-spirv` | DXIL (Shader Model 6.x) → SPIR-V | vkd3d-proton | Shader Model 6.9 and NVAPI intrinsics in 3.1; now also accepts DXBC as a standalone tool **[doc]** |
| SPIRV-Cross | SPIR-V → MSL/HLSL/GLSL | MoltenVK, many engines | Still in every SDK. KosmicKrisp does not use it: it compiles through Mesa's NIR, which is how it reached full conformance **[doc]** |
| NIR | Mesa's shader IR | RADV, ANV, NVK, Turnip, KosmicKrisp and others | Descriptor-heap lowering, cooperative-matrix lowering, abort, FMA and more in 26.1–26.3 **[doc]** |

DXVK's own warning from 3.0: outside special cases the new compiler is **not** expected to raise performance; its gains are correctness, memory and fewer stalls on the game's thread **[doc]**.

## 6. Shader compilation cost and caching

Covered in depth in [file 09](09-performance-playbook.md); the short list **[doc]**:

- `VK_KHR_pipeline_binary` (2024, required by Roadmap 2026) lets apps own and store compiled pipeline binaries instead of relying on opaque pipeline caches.
- Graphics pipeline libraries (`VK_EXT_graphics_pipeline_library`) and shader objects (`VK_EXT_shader_object`) cut stutter by compiling stages separately. DXVK uses GPL only when the driver supports independent interpolation decorations.
- On Android, a driver update throws away pipeline caches: the repository already records that a new driver empties Banana Native's cache ([STATE.md](../STATE.md)).

## 7. The second compiler, the one on the phone

Every SPIR-V module is compiled again by the GPU driver into Adreno machine code **[doc]**. On the Adreno 830 there are two such compilers:

- **Qualcomm's proprietary compiler**, inside the stock and custom Qualcomm drivers.
- **ir3**, Turnip's compiler in Mesa.

The repository already collected how much this matters for Ocarina: in a replay ranking on a POCO F7 Ultra (Adreno 830), one mesh program's compute took 19.2 ms on a Turnip build against 2.1 ms on Qualcomm's 891.14 driver **[8E]**, and ir3 kept the costly shaders in 48 full registers with heavy spilling (seen on an Adreno 840 and in an Adreno 830 offline compile) **[other]** ([notes](../fps/notes/ocarina-adreno830-driver-mesh.md)). The same shader source can therefore be fast on one driver and slow on the other. That is why Banana Native recommends Qualcomm's driver for Ocarina, while GameNative ships a Turnip build as its default for Adreno 8xx phones (both recorded in the repository) **[doc]**.

Two Adreno facts shape shader code **[doc]**:

- **Wave size is 64 or 128 lanes,** never 32 (the probe on the owner's phone reports "lanes 64-128" **[F7]**). Mesa 26.0 notes that gen8 (Adreno 8xx) does not support double thread size and forces a single wave size. Games written for 32-wide waves can break: vkd3d-proton 3.1 added workarounds for "QCOM hardware" in games that assume Wave32 **[doc]**.
- **16-bit floats are supported** (the D3D12 probe reports 16-bit shader ops **[F7]**). Shaders that use half precision where it is safe need fewer registers, which matters most on ir3 with its spilling problem **[inferred]**.
