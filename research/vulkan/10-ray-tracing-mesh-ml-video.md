# Vulkan 10: ray tracing, mesh shading, work graphs, machine learning and video

> Compiled on 2 December 2026 from the Vulkan registry and proposals, Khronos posts, Microsoft's DirectX announcements (via a GDC 2026 summary), vkd3d-proton notes, Mesa notes and Qualcomm product material. Labels as in [README](README.md#labels). Sources: [sources.md](sources.md).

## The short version

- **Ray tracing:** CPU-side acceleration-structure builds are deprecated (July 2026); shader execution reordering is now cross-vendor (`EXT`, November 2025); opacity micromaps got a KHR version (May 2026); NVIDIA and AMD extensions target huge animated scenes with cluster and multi-level structures **[doc]**.
- **On the Adreno 830, Qualcomm's driver has ray queries but no ray-tracing pipelines**, which vkd3d-proton needs for DXR **[doc]**. The owner's probe, run on GameNative's default Turnip build through its wrapper, also reported "ray tracing tier 0.0" **[F7]**.
- **Mesh shading** is standard on desktop GPUs (NVK gained it in Mesa 26.2) and arrives on phones with the Adreno 840 per Qualcomm; the Adreno 830 has none in Qualcomm's driver **[doc]** **[vendor]**.
- **Work graphs** remain an AMD experimental extension in Vulkan; vkd3d-proton emulates D3D12 work graphs with ordinary compute **[doc]**.
- **Machine learning** is now a first-class Vulkan workload: cooperative matrices are required by Roadmap 2026, and 2025–2026 added bfloat16, FP8, microscaling types, cooperative vectors, long vectors, 64-bit indexing, tensors and data graphs **[doc]**. The Adreno 830 driver exposes no cooperative matrices **[doc]**.
- **Vulkan Video** decodes and encodes H.264, H.265 and AV1 and decodes VP9; browsers adopted it in 2026. The Adreno 830's Qualcomm driver has no Vulkan Video extensions; Android apps use MediaCodec **[doc]**.

## 1. Ray tracing

**Recap.** Vulkan ray tracing (2020) is three extensions: acceleration structures, ray-tracing pipelines (separate shaders per material, with the driver free to reorder work) and ray queries (trace from any shader) **[doc]**.

**2025–2026 changes** **[doc]**:

| Change | What it means |
|---|---|
| Host-side AS builds deprecated (spec 1.4.356, 3 July 2026) | Builds only on the GPU, addressed by device address, as in DXR. Khronos says the CPU path saw little use and made new ray-tracing features harder to add |
| `VK_EXT_ray_tracing_invocation_reorder` (November 2025) | Shader execution reordering for every vendor: a hit object lets the ray-generation shader sort work by what was hit before shading |
| `VK_KHR_opacity_micromap` (May 2026) | Sub-triangle alpha masks traversed in hardware (foliage, fences) without running any-hit shaders |
| `VK_NV_cluster_acceleration_structure`, `VK_NV_partitioned_acceleration_structure` (January 2025) | Bottom levels built from pre-built clusters of triangles; top levels updated in partitions instead of rebuilt |
| `VK_AMDX_dense_geometry_format` (August 2025), `VK_AMDX_multi_level_acceleration_structure` (November 2026) | AMD's compressed geometry for ray tracing, and more than two levels of instancing |
| `VK_NV_ray_tracing_linear_swept_spheres` (January 2025) | Hair and curves |

**The DirectX side** **[doc]**: DXR 1.2 (Shader Model 6.9, retail in 2026) brings SER and OMM; DXR 2.0 (`D3D12_RAYTRACING_TIER_2_0`, Shader Model 6.10, announced at GDC 2026) adds cluster-level acceleration structures of up to 256 vertices and 256 triangles each, making acceleration structures three-level. Vulkan has the equivalents as NVIDIA and AMD extensions today; a cross-vendor Vulkan version is not in the registry yet **[doc]**. vkd3d-proton 3.1 exposes DXR 1.2 when `KHR_opacity_micromap` is available, and its SER lights up only on NVIDIA so far **[doc]**.

**Mobile ray tracing** **[doc]**:

- Qualcomm added a ray-tracing unit with the Snapdragon 8 Gen 2; Turnip uses it for hardware ray queries on Adreno 740 and newer.
- The Adreno 830's Qualcomm driver lists acceleration structures, ray queries, position fetch and ray-tracing maintenance1, but **not** `VK_KHR_ray_tracing_pipeline`; vkd3d-proton needs pipelines for DXR **[doc]**. The owner's probe (run on a Turnip build through GameNative's wrapper) reported tier 0.0 **[F7]**.
- In 2024 Turnip's developers reported that Qualcomm's driver used the hardware's compressed triangle format (up to four triangles in one 64-byte node) only when building acceleration structures on the CPU **[doc]**. With CPU builds now deprecated, fast GPU builds are what counts on Adreno **[inferred]**.
- Press coverage of the Snapdragon 8 Elite Gen 6 describes its Adreno 845 as having real-time hardware-accelerated ray tracing, on a "rearchitected" GPU **[report]**; what changed against the 830's ray-tracing unit was not found **[lead]**. Arm teaches ray queries and pipelines for Mali in its learning paths **[doc]**.

## 2. Mesh shading

- `VK_EXT_mesh_shader` (2022) replaces the vertex front end with task and mesh shaders that emit small batches of triangles ("meshlets") **[doc]**.
- **Desktop:** NVIDIA, AMD and Intel drivers have it; NVK (open NVIDIA) gained it in Mesa 26.2 **[doc]**. In 2026 the spec added common device-generated-command rules for mesh draws **[doc]**.
- **Phones:** Qualcomm lists mesh shading for the Snapdragon 8 Elite Gen 5 (Adreno 840) **[vendor]**. The Adreno 830 has no `VK_EXT_mesh_shader` in Qualcomm's stock or 891.14 drivers; community Turnip builds emulate it with compute inside the driver, and Banana Native lowers mesh shaders itself **[doc]** ([repository notes](../fps/notes/ocarina-adreno830-driver-mesh.md)).
- **Why this matters for the project:** the Switch 2 renders with mesh shaders, so a Switch 2 runner on an Adreno 830 must translate them. That costs GPU time in Ocarina's open areas on this phone's chip **[8E]**.

## 3. Work graphs

- **Vulkan:** `VK_AMDX_shader_enqueue` is AMD's experimental extension for GPU work graphs (shaders that spawn other shaders' work on the GPU); AMD added mesh nodes in October 2024 **[doc]**. No KHR or EXT version exists **[doc]**.
- **D3D12 on Vulkan:** vkd3d-proton 3.0 added experimental D3D12 work graphs on "any" GPU by emulating them with normal compute shaders, and its author reports the emulation can beat native implementations in many tested cases, at some VRAM cost **[doc]**.
- **Industry direction:** in a September 2026 interview, Khronos's president discussed work graphs and "work lists"; the interviewer's summary said DirectX is pushing away from work graphs **[report]**. No Microsoft statement saying so was found **[lead]**.

## 4. Machine learning

**What Vulkan offers now** **[doc]**:

| Building block | Extension (date) |
|---|---|
| Matrix-multiply hardware | `VK_KHR_cooperative_matrix` (2023; **required by Roadmap 2026**); `VK_NV_cooperative_matrix2`; `VK_EXT_cooperative_matrix_maintenance1` (August 2026: matrix-use conversions, reductions, per-subgroup-size capabilities) |
| Small networks inside shaders | `VK_NV_cooperative_vector` (January 2025); `SPV_EXT_cooperative_vector` (SPIR-V only, July 2026) |
| Number types | `VK_KHR_shader_bfloat16` (March 2025); `VK_EXT_shader_float8` (June 2025, E4M3 and E5M2); `VK_EXT_shader_ocp_microscaling_types` (July 2026) |
| Big tensors and vectors | `VK_EXT_shader_64bit_indexing` (buffers over 4 GB); `VK_EXT_shader_long_vector` |
| Accuracy | `VK_KHR_shader_fma` (guaranteed fused multiply-add) |
| Whole models | `VK_ARM_tensors`, `VK_ARM_data_graph` (TOSA, optical flow, neural-accelerator statistics); `VK_QCOM_data_graph_model` (QNN/ONNX-style models on NPU or GPU) |

**The DirectX comparison** **[doc]**: at GDC 2026 Microsoft presented HLSL long vectors and a linear-algebra matrix type for in-shader inference, plus a DirectX Compute Graph Compiler for whole models. Vulkan's cooperative matrices and vectors, and Arm's and Qualcomm's data graphs, are the counterparts.

**Real software** **[doc]**:

- llama.cpp's Vulkan back end uses `VK_KHR_cooperative_matrix` (since December 2024) and NVIDIA's coopmat2; NVIDIA's Jeff Bolz gave a Vulkanised 2026 talk on Vulkan ML in ggml and llama.cpp. llama.cpp builds in 2026 added Adreno-specific tuning, including for cooperative matrices.
- On Adreno, Qualcomm maintains its own OpenCL back end for llama.cpp (an IWOCL 2026 talk).
- A whisper.cpp user measured Vulkan on an Adreno 840 through Turnip at 4.3× the CPU speed; the stock Qualcomm driver did not run those shaders, and no matrix cores were exposed **[other]**.
- vkd3d-proton runs AMD's FSR 4 by translating its matrix intrinsics to cooperative matrices with FP8 **[doc]**.
- Slang's SIGGRAPH 2026 courses taught neural shading and ML inference pipelines in Slang **[doc]**.

**On the Adreno 830:** no cooperative matrices in Qualcomm's driver **[doc]**, so ML in Vulkan runs on ordinary shader math with FP16 and integer dot products, which the driver does have **[doc]**. The Snapdragon 8 Elite Extreme Gen 6 adds dedicated "Adreno Matrix Cores" **[vendor]**.

## 5. Video

- **Codecs** **[doc]**: decode of H.264, H.265, AV1 and (since June 2025) VP9; encode of H.264, H.265 and AV1 (November 2024), with quantization maps, intra refresh (July 2025), feedback2 (June 2026) and RGB-input encoding from Valve (September 2025).
- **Browsers** **[doc]**: Firefox 153 (21 July 2026) added Vulkan Video decoding, at first behind preferences and starting with NVIDIA on Linux; Khronos's November post describes it as zero-copy decode. Chromium is upstreaming a Vulkan Video back end.
- **FFmpeg** **[doc]**: Vulkan encode and decode, including compute-shader codecs and an APV encoder (July 2026).
- **Drivers** **[doc]**: RADV and ANV have encode and decode; NVK gained H.264 decode in Mesa 26.3.
- **Phone** **[doc]**: no `VK_KHR_video_*` extensions in the Adreno 830's Qualcomm driver list; Android apps use MediaCodec.

## 6. Vulkan SC (safety-critical)

Vulkan SC is the variant for cars, aircraft and other certified systems. Khronos released a Vulkan SC SDK with Linux and Windows installers in May 2026, and the main spec repository carries the Vulkan SC 1.0.22 changes **[doc]**. Nothing here applies to the phone.
