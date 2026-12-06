# The Fold 7's own GPU driver: Qualcomm 512.800.39 on the Adreno 830, and what an update would change

Angle: the Galaxy Z Fold 7's stock Qualcomm GPU driver (Vulkan, OpenGL ES, OpenCL) on the Adreno 830. It covers what the driver offers and lacks, which bugs apps work around and how, what Samsung's newer builds and Qualcomm's 891.x change, and how (or whether) the driver can be updated.

- **Researched** 3 December 2026.
- **Sources.** Every statement comes from one of three places, each named:
  - a web page opened in this session;
  - a source file read in this session (git checkouts, each with its commit and date);
  - a file in this repository.
- **Nothing is from memory.** Where a value is known only for another build than the owner's, that build is named.

**Short names:**
- **Builds:**
  - .39 = 512.800.39, the owner's build `4316f069ec`;
  - .64.7 = 512.800.64.7, build `f61dec9117`, Samsung's One UI 8.5 driver;
  - .64.8 = 512.800.64.8, build `0603ba43d2`, Samsung's One UI 9 driver;
  - 891.14 = Qualcomm's 512.891.14, build `bb2281a779`, which an app loads itself.
- **Apps and sites:** BN = Banana Native. FVK = FauxVkDB.
- **The owner's log:** L*n* = line *n* of `research/12-fold7-heat-fix/logs/2026-12-01-233021-fold7-oot-banana-f7.log`, the owner's phone on 1 Dec 2026, Banana Native F7 on the system driver.

**Grades:**
- **measured-fold7:** measured on the owner's Galaxy Z Fold 7 (SM-F966U1) and nothing else.
- **measured-fold7-other:** measured on another Galaxy Z Fold 7, named.
- **measured-same-soc:** another Snapdragon 8 Elite / Adreno 830 device that is not a Fold 7, named.
- **measured-other-device:** another device, named.
- **read-in-source-or-docs**, **vendor-statement**, **community-report**.
- **inferred:** the working is shown.
- **unverified-lead.**

## Summary

1. **For GTA V Enhanced, stay on GameNative's Turnip driver. Do not switch to the phone's own Qualcomm driver.** The DirectX 12 probe of 2 Dec found a real feature level 12_0, but it ran on **Turnip Gen8 V30** through GameNative's Wrapper. The probe file's environment shows `WRAPPER_*` and `TU_DEBUG` variables, and `kit/wine/ENHANCED.md` line 51 names that driver.
   - **Two of the probe's own numbers rule out the phone's own driver** [inferred]:
     - it reported wave lanes "64-128". VKD3D-Proton takes these from the driver's smallest and largest subgroup size, and the phone's own driver reports "subgroups 64 (64-64)" (L164);
     - it reported tiled resources tier 2 with the override removed, which needs the sparse aliasing that the phone's own driver lacks (L141).
   - **FVK shows the same split across every driver it lists for this chip** (claim 77):
     - every one of the 20 Turnip builds offers all three features, including Turnip Gen8 V22 to V39 (V30 itself is not listed);
     - all ten stock builds and Qualcomm 849 offer none of them;
     - Qualcomm 891.7, 891.11 and 891.14 offer two, but not `shaderResourceMinLod`.
   - **What the stock driver lacks.** It does not offer `sparseResidencyAliased` (the owner's log: "aliased 0"). No stock Adreno 830 build offers `shaderResourceResidency` or `shaderResourceMinLod` (FVK).
   - **Why that matters.** VKD3D-Proton 3.1 (28 Oct 2026) needs all three for tiled resources tier 2, and needs tier 2 for feature level 12_0.
   - **The result.** On the system driver, VKD3D-Proton reaches only 11_1 by itself. It reaches 12_0 only through GameNative's "VKD3D Feature Level 12_0" override, which claims tiled resources the driver cannot do. This is the "only claimed" row of `ENHANCED.md`.
   - **Qualcomm's 891.14 does not fix it.** It adds the aliasing and residency features but still lacks `shaderResourceMinLod`, so it also stops at 11_1 by itself.
   - **Grade:** inferred from VKD3D-Proton's source and the phone's own sparse bits. FVK's independent verdict for the June 2026 stock build agrees: "DX12 (level 12_0) ... maybe. Not advertised: sparseResidencyAliased, shaderResourceResidency, shaderResourceMinLod".

2. **What the phone runs**:
   - **Vulkan:** Qualcomm 512.800.39 (`0x80320027`), build 4316f069ec of 25 April 2025, shader compiler E031.47.18.30, Vulkan 1.3.284, conformance 1.3.8.0 (the owner's log). OpenGL ES 3.2, version string "V@0800.39" (two other Fold 7 logs).
   - **No public profile of this build.** No public database holds this exact build: FVK lists ten stock Adreno 830 builds, and this is not one of them.
   - **But it almost certainly matches the newest builds.** Every number the phone's own log prints matches FVK's profile of the June 2026 build. FVK also finds no change in core features, limits or formats between the May 2025 and June 2026 builds. So the phone's driver almost certainly has the same features, limits and formats as Samsung's newest build. Its extension list is very likely the May 2025 build's 163 [inferred].

3. **What a One UI 8.5 or One UI 9 update would change for the GPU: almost nothing usable.**
   - **The builds.** One UI 8.5 carries .64.7 (26 Mar 2026, 165 extensions); One UI 9 carries .64.8 (22 Jun 2026, 171 extensions).
   - **What they add.** Against the 2025 builds, the only additions are:
     - six presentation (swap chain) extensions, all six on .64.8 only: present id, present wait 2, present timing and the like;
     - `VK_EXT_rasterization_order_attachment_access`;
     - `VK_KHR_swapchain_mutable_format`.
   - **What stays the same.** The Vulkan version (1.3.284), the core features, the limits and the formats are unchanged.
   - **What neither build adds:** mesh shaders, graphics pipeline libraries, placed memory maps, a memory budget, `VK_QCOM_queue_perf_hint` or Vulkan 1.4.
   - **What does change:** the shader compiler moved from E031.47.18.30 to .50 (One UI 8.5) and .56 (One UI 9).
   - **New bugs.** Both newer builds already have bug reports of their own (item 6).
   - **The costs (repository).** Updates are one-way, and a new driver empties Banana Native's pipeline cache.

4. **What the driver offers.** Where a feature is not printed in the phone's log, it is known from the 2026 builds and inferred for .39. The features:
   - **Shader stages:** geometry and tessellation shaders, transform feedback, conditional rendering.
   - **Fixed-function state:** custom border colours, depth clip enable and control, robustness 2 with null descriptors, extended dynamic state 1 and 2 (with logic op), vertex input dynamic state.
   - **Descriptors and memory:** full descriptor indexing with update-after-bind (BN builds a 1,048,576-texture table), buffer device address, push descriptors (32), descriptor buffers.
   - **Synchronization and rendering:** timeline semaphores, synchronization 2, dynamic rendering with local read, maintenance 5 and 6.
   - **Advanced:** fragment shading rate, ray *queries* (no ray-tracing pipelines), `multiDrawIndirect` with draw-indirect-count, sparse binding with buffer and 2D image residency.
   - **Texture compression:** native BC1–BC7, ETC2 and ASTC LDR.
   - **Shader types:** 16-bit floats, 8, 16 and 64-bit integers, 64-bit buffer atomics.
   - **Subgroups:** 64-wide, in fragment and compute shaders only.

5. **What it lacks** (every stock build):
   - **Pipeline and shader models:** extended dynamic state 3, shader objects, mesh shaders, graphics pipeline libraries.
   - **Memory and copies:** placed memory maps, host image copy, maintenance 7 and 8, memory budget and priority, external host memory.
   - **Pixel features:** fragment shader interlock (no rasterizer-ordered views), fragment barycentrics.
   - **Shader types:** 64-bit floats, 64-bit shared-memory atomics.
   - **Sparse and residency:** sparse aliasing, 3D sparse images, shader resource residency and min-LOD.
   - **Other:** depth bias control, cooperative matrices, `VK_KHR_present_wait` (version 1), Vulkan 1.4.
   - **Subgroups:** no subgroup operations in vertex or geometry shaders.
   - **Storage:** 8 and 16-bit access only for storage buffers, not uniforms, push constants or inputs and outputs.
   - **Multisampling:** no 8× MSAA (1, 2 or 4 samples only).

6. **Bugs to expect, and what the apps already do about them.** Each app applies its workarounds by itself:
   - **Dolphin:**
     - uses D24S8 instead of D32F, because "32-bit depth clears are broken";
     - no reversed depth range, no primitive restart;
     - a TEV shader miscompile workaround for Qualcomm drivers from 512.700 on, which includes the phone's .39;
     - its own staging for image-to-buffer copies.
   - **PPSSPP:** "subpass feedback broken" on every Adreno. It also splits frames above 1,000 steps, because "Adreno's kernel driver allocates a physically contiguous block per submit".
   - **DXVK:** turns `VK_EXT_multi_draw` off ("broken on proprietary qcom on some devices").
   - **Eden:**
     - turns off colour-write-enable, 64-bit shader atomics with `shaderInt64`, and workgroup memory explicit layout;
     - emulates scaled vertex formats;
     - patches position input, FP32 denormal and subgroup-shuffle shader code.
   - **DuckStation:** turns off dynamic rendering and push descriptors on Qualcomm's driver.
   - **Vita3K:** splits its menu overlay into its own render pass, because "if there is too much load on the GPU, it [the stock Adreno driver] just drops any render pass with ImGui graphics in it".
   - **New in 2026 on the newer builds:**
     - a crash in `vkCreateFramebuffer` with multisampled-render-to-single-sampled (.64.7, 7 Oct);
     - GPU hangs with GPU-written indirect draws (.64.8 on an S25 Ultra: 9 of 42 launches failed against 0 of 42 with CPU-prepared draws, 27 Nov);
     - a compute-shader miscompile on a Fold 7 (.64.8, 4 Nov).
   - **So:** updating does not get rid of driver bugs.

7. **There is no separate driver update for this phone.**
   - **The Android mechanism.** Android uses an updatable GPU driver only when the firmware names a driver package (`ro.gfx.driver.0` or `ro.gfx.driver.1`), and never for privileged system apps (AOSP source).
   - **Samsung.** Its Play Store GPU driver app, "GameDriver - Adreno (S20/N20)", was for the S20 and Note 20 and was last updated on 7 Dec 2020.
   - **Qualcomm.** The 2026 Adreno driver releases found are for Windows laptops (Snapdragon X). Reports of Android drivers for translated PC games go back to "one underlying claim".
   - **What reaches the Fold 7.** GPU driver changes arrive only with firmware, or inside apps that load their own driver (Turnip, Qualcomm 891.x through libadrenotools). Those apps do not change the system.
   - **Check it once** with `adb shell getprop ro.gfx.driver.0` ("What the Fold 7 can use").

8. **What Qualcomm's 891.x adds, only inside an app that loads it:**
   - **Version and count:** Vulkan 1.3.351, 189 extensions.
   - **Pipelines and shaders:** graphics pipeline libraries, maintenance 7, fragment shader interlock (rasterizer-ordered views), ray-tracing pipelines, pipeline binaries.
   - **Memory and copies:** placed memory maps, host image copy, zero-initialized device memory.
   - **Other features:** non-seamless cube maps, depth clamp control, nested command buffers.
   - **Sparse:** sparse aliasing, 3D sparse images and resource residency.
   - **Vendor:** four new VK_QCOM extensions (tile shading, tile memory heap, elapsed timer queries, image processing 3).
   - **Still missing:** mesh shaders, the memory budget and `VK_QCOM_queue_perf_hint`.
   - **Different limits:** a 4 GiB sparse address space instead of 512 TiB, a 16-byte storage-buffer alignment instead of 64, and 4 queue priorities instead of 3.
   - **Not shown to be faster.** FVK's speed scenes give 891.14 "6% slower overall", but they were measured on different phones, so they compare nothing. In Banana Native on this chip, the repository records two GPU-loss logs and 3.5–4.4 s stalls the first time a compute shader is seen on 891.14 (MESH-41).
   - **Newer:** a community-extracted 891.17 (24 Nov 2026) exists (repository, MESH-09). No profile of it was read.

9. **The twelve VK_QCOM extensions on the phone's driver:**
   - **None speeds up an emulator or changes clocks.** They cover tiler render-pass options, pre-rotation, rotated copies, special filtering and image processing, and multiview for VR.
   - **The clock hint is elsewhere.** `VK_QCOM_queue_perf_hint`, the GPU clock floor Banana Native looks for, exists only on the Adreno 840's 512.842.44 (repository, W12-12). It is not on any Adreno 830 build seen, not even 891.14.

10. **OpenCL and OpenGL ES:**
    - **OpenCL:** OpenCL 3.0, on another Adreno 830 phone with OpenCL build 0800.56.1. The exact OpenCL string of .39 was not found.
    - **OpenGL ES:** 3.2. No GL extension list for any 512.800 build was found.

## Claims

Source short names are expanded in "Sources". Verbatim words for each claim follow the table.

| id | statement | value | grade | source | source date | device, build and conditions |
|---|---|---|---|---|---|---|
| stock-driver-01 | The phone's GPU driver is Qualcomm's own (system) Adreno Vulkan driver, build 4316f069ec, shader compiler E031.47.18.30, driver ID 8 | build of 25 Apr 2025 | measured-fold7 | LOG L47, L149–153 | 2026-12-01 | owner's SM-F966U1, Android 16 (SDK 36), BN F7 build, "the system's driver" |
| stock-driver-02 | Vulkan version and conformance level of that build | Vulkan 1.3.284; conformance 1.3.8.0 | measured-fold7 | LOG L47, L149–153 | 2026-12-01 | as 01 |
| stock-driver-03 | `0x80320027` decodes as 512.800.39 | 512 (10 bits) . 800 (10 bits) . 39 (12 bits) | inferred | working: 512 << 22 = `0x80000000`; 800 << 12 = `0x320000`; 39 = `0x27`. Eden computes major and minor the same way (Eden vulkan_device.cpp L543–544) | – | – |
| stock-driver-04 | The build timestamp 1745604389 | 2025-04-25 18:06 UTC | inferred | Unix-time conversion of LOG L47's value | – | – |
| stock-driver-05 | Another Fold 7 shows the same build in OpenGL ES | "OpenGL ES 3.2 V@0800.39 (GIT@4316f069ec ...)" | measured-fold7-other | azahar #1559 | 2025-12-31 | another unit: SM-F966B. Its log says "Android API level 36" and "Total System Memory - 16.0 GB"; the reporter's own form says "OS: Android 15 OneUI8", "RAM: 12", "GPU/Driver: default driver". The log wins on version and memory; "OneUI8" fits the One UI 8.0 reading of .39 |
| stock-driver-06 | A third Fold 7 log shows the same string | V@0800.39, GIT@4316f069ec | measured-fold7-other | plezy #226, quoted in W12 (repo; not re-opened this session) | 2026-01-10 | "Samsung Galaxy Fold7" |
| stock-driver-07 | No public driver profile of build 4316f069ec exists in FVK | absent from the 10 stock builds listed | read-in-source-or-docs | FVK-GPU | read 2026-12-03 | – |
| stock-driver-08 | Every stock Adreno 830 build in FVK (May 2025 to June 2026) reports the same Vulkan version | 1.3.284 | read-in-source-or-docs | FVK-GPU; MESH table A | read 2026-12-03 | 10 builds, many phone makers |
| stock-driver-09 | Samsung's One UI 8.5 driver | V@0800.64.7, build f61dec9117, 26 Mar 2026, 165 extensions | measured-fold7-other (another unit) and measured-same-soc | gen1recomp #1612 and LiteRT #10192, quoted in W12 (repo); FVK-GPU | 2026-08-20; 2026-09-23 | SM-F966U; Galaxy S25 on S931BXXSCCZH1, Android 16 |
| stock-driver-10 | The .64.7 build's shader compiler | E031.47.18.50 | community-report | skia #4148 | 2026-10-07 | an Adreno 830 phone, model not named |
| stock-driver-11 | Samsung's One UI 9 driver | V@0800.64.8, build 0603ba43d2, 22 Jun 2026, compiler E031.47.18.56, 171 extensions, `0x80320040` | measured-fold7-other (other units) | gen1recomp #3165 via W12; FVK-JUNE; MESH-01 (FVK report 2484); orbis #23 | 2026-11-28; 2026-11-15; 2026-11-04 | SM-F966U1; SM-F966U on Android 17 |
| stock-driver-12 | The same June build on an S25 Ultra described as Android 16 | 0603ba43d2 with "OS: Android 16" | measured-same-soc | bevy #26691 | 2026-11-27 | SM-S938B. Conflicts with the repository's reading of 0603ba43d2 as the Android 17 build; unresolved |
| stock-driver-13 | A newer non-Samsung stock build exists | `0x80320048` = 512.800.72 | measured-same-soc | MESH-08 (from BN's rendering notes and a BN game note) | 2026-11-11; 2026-11-23 | AYN Odin 3, Android 15, Qualcomm system driver, Vulkan 1.3.284 |
| stock-driver-14 | June 2026 build against March 2026 build: only six presentation extensions differ | extensions "+0 −6"; core features 0, limits 0, formats 0 differences | read-in-source-or-docs | FVK-CMP-M | read 2026-12-03 | .64.8 against .64.7 |
| stock-driver-15 | June 2026 build against July 2025 build | the six plus `VK_EXT_rasterization_order_attachment_access`; 0 core-feature, limit or format differences | read-in-source-or-docs | FVK-CMP-J25 | read 2026-12-03 | e4a2ccdb56, Galaxy S25 Ultra, 164 extensions |
| stock-driver-16 | June 2026 build against May 2025 build | the seven plus `VK_KHR_swapchain_mutable_format`; 0 core-feature, limit or format differences | read-in-source-or-docs | FVK-CMP-M25 | read 2026-12-03 | 0fd63a2c96, nubia NX789J, 163 extensions |
| stock-driver-17 | .39 has the same core features, limits and formats as all stock builds from May 2025 to June 2026, and very likely the May 2025 build's 163 extensions | – | inferred | Working: 14–16 show no core, limit or format change in 13 months of builds. Every value the LOG prints matches FVK-JUNE: subgroup 64, uniform alignment 256 and range 65,536, storage alignment 64, 32 vertex attributes and bindings, sparse bits and address space, timestamp period 52.08 ns, the twelve QCOM extensions, memory type 6 = flags 0xf. .39 is one week older than the May 2025 build | – | – |
| stock-driver-18 | Vendor extensions on .39 | twelve VK_QCOM (list in the VK_QCOM table) | measured-fold7 | LOG L142 | 2026-12-01 | – |
| stock-driver-19 | The same twelve on .64.8; 891.14 adds four | elapsed_timer_query, image_processing3, tile_memory_heap, tile_shading | read-in-source-or-docs | FVK-JUNE; FVK-CMP-891 | read 2026-12-03 | – |
| stock-driver-20 | `VK_QCOM_queue_perf_hint` is missing on .39. It is a clock-hint extension; seen only on the Adreno 840 | "not on this device"; spec dated 2026-02-26 | measured-fold7; read-in-source-or-docs | LOG L146; Khronos appendix; W12-12 (repo) | 2026-12-01; 2026-11-25 | Adreno 840 driver 512.842.44 |
| stock-driver-21 | .39 does not advertise placed memory maps, and placing a map fails | `vkMapMemory2` returned another address than asked | measured-fold7 | LOG L144, L163 | 2026-12-01 | – |
| stock-driver-22 | .39 has no graphics pipeline libraries and no mesh shaders | – | measured-fold7 | LOG L154–156 | 2026-12-01 | BN draws mesh work through compute |
| stock-driver-23 | Subgroups on .39 | size 64 (64 to 64). Stages `0x30` = fragment and compute. Operations `0x2bf` = basic, vote, arithmetic, ballot, shuffle, shuffle relative, quad, rotate. No clustered or partitioned. Size control only for compute (`0x20`) | measured-fold7; decode inferred | LOG L157, L164; vk.xml bit positions (Vulkan-Docs d4e43a0) | 2026-12-01; 2026-11-25 | – |
| stock-driver-24 | Draw-path features on .39 | push descriptors (32), vertex input dynamic state, null descriptors, 8-bit indices, instance divisors, logic op, dual-source blending, geometry, tessellation | measured-fold7 | LOG L164 | 2026-12-01 | – |
| stock-driver-25 | Limits on .39 | min uniform-buffer offset 256 B, uniform range 65,536 B, storage-buffer alignment 64 B, 32 vertex attributes, 32 bindings, max single allocation 1,024 MiB, at most 4,294,967,295 allocations, timestamps 52.08 ns per tick | measured-fold7 | LOG L163, L164, L241 | 2026-12-01 | – |
| stock-driver-26 | Buffer device address, update-after-bind and display timing on .39, and BN's bindless table sizes | 1,048,576 textures, 4,096 samplers, 65,536 images (update after bind) | measured-fold7 | LOG L163, L244 | 2026-12-01 | table sizes are BN's choice, not driver limits |
| stock-driver-27 | Sparse support on .39 | binding yes; residency buffer yes, 2D image yes, 3D image **no**, aliased **no**; standard 2D block shape yes; non-resident strict yes; address space 536,870,911 MiB (512 TiB); sparse binding on queue family 0 | measured-fold7 | LOG L141 | 2026-12-01 | – |
| stock-driver-28 | .39 has no `VK_EXT_memory_budget` | "budget 0 MiB, usage 0 MiB (no VK_EXT_memory_budget)" | measured-fold7 | LOG L368 | 2026-12-01 | – |
| stock-driver-29 | The memory BN uses on .39 | type 6, flags `0xf` = device local, host visible, host coherent, host cached; "image heap 15103 MiB" | measured-fold7; decode inferred | LOG L163, L368; vk.xml | 2026-12-01 | 16 GB phone, MemTotal 15,103 MiB |
| stock-driver-30 | The swap chain BN gets on .39 | 1080×2520, 4 images, format 37 (`R8G8B8A8_UNORM`), FIFO, pre-rotated (transform `0x2` = rotate 90°), 120.67 Hz, display timing | measured-fold7; decode inferred | LOG L183; vk.xml | 2026-12-01 | BN in front |
| stock-driver-31 | Timeline semaphores signal from the GPU on .39 | a zero-timeout query returned at once | measured-fold7 | LOG L162 | 2026-12-01 | – |
| stock-driver-32 | Holding the GPU clock up through the kernel (KGSL) on .39 | "host DCVS: highest clock only" | measured-fold7 | LOG L147 | 2026-12-01 | – |
| stock-driver-33 | Core feature counts of .64.8 | Vulkan 1.1: 7 of 12; 1.2: 43 of 47; 1.3: 15 of 15 | read-in-source-or-docs | FVK-JUNE | read 2026-12-03 | aggregate of 11 reports |
| stock-driver-34 | The missing 1.1 and 1.2 bits of .64.8 | uniformAndStorageBuffer16BitAccess, storagePushConstant16, storageInputOutput16, multiviewGeometryShader, multiviewTessellationShader; uniformAndStorageBuffer8BitAccess, storagePushConstant8, shaderSharedInt64Atomics, bufferDeviceAddressMultiDevice | read-in-source-or-docs | FVK-JUNE | read 2026-12-03 | – |
| stock-driver-35 | Not offered by any stock build | all extended-dynamic-state-3 bits, shaderSharedInt64Atomics, shaderFloat64, shaderResourceMinLod, shaderResourceResidency, shaderStorageImageMultisample, sparseResidencyAliased, sparseResidencyImage3D; depth bias control (June build) | read-in-source-or-docs | FVK-GPU matrix; FVK-JUNE | read 2026-12-03 | – |
| stock-driver-36 | FVK checks on .64.8 | 68 pass, 1 fail of 69. The fail is `core.copy_wide_row_length` ("fail 9"). It fails on all ten stock builds, and on 21 of the 24 custom drivers FVK lists (Qualcomm's 891.x included; only three faux123 Turnip builds pass), so it is not a Samsung-only fault | read-in-source-or-docs | FVK-JUNE; FVK-GPU | read 2026-12-03 | FVK gives no description of that check |
| stock-driver-37 | Notable extensions **present** on .64.8 (and, except the six presentation ones, on all 2025–2026 builds) | descriptor_buffer, conditional_rendering, custom_border_color, depth_clip_enable, depth_clamp_zero_one, robustness2, transform_feedback, vertex_input_dynamic_state, multi_draw, KHR_draw_indirect_count, fragment_shading_rate, ray_query, acceleration_structure, dynamic_rendering_local_read, maintenance5, maintenance6, mutable_descriptor_type, multisampled_render_to_single_sampled, shader_atomic_float, shader_image_atomic_int64, workgroup_memory_explicit_layout, shader_integer_dot_product, maximal_reconvergence, quad_control, subgroup_rotate, device_fault, NV_optical_flow, GOOGLE_display_timing | read-in-source-or-docs | FVK-JUNE (171-entry list) | read 2026-12-03 | – |
| stock-driver-38 | Notable extensions **absent** on .64.8 | memory_budget, memory_priority, pageable_device_local_memory, external_memory_host, shader_object, extended_dynamic_state3, mesh_shader, fragment_shader_barycentric, fragment_shader_interlock, attachment_feedback_loop_layout, KHR_present_wait (v1), shader_atomic_float2, cooperative_matrix, depth_bias_control, dynamic_rendering_unused_attachments, maintenance7, maintenance8, map_memory_placed, host_image_copy, graphics_pipeline_library, ray_tracing_pipeline, non_seamless_cube_map, nested_command_buffer, pipeline_robustness, legacy_vertex_attributes, texture_compression_astc_3d, compute_shader_derivatives, pipeline_binary, shader_tile_image, KHR video decode | read-in-source-or-docs | FVK-JUNE | read 2026-12-03 | – |
| stock-driver-39 | Memory heaps and types of .64.8 | Heap 0 10.85 GiB device local; heap 1 4.00 GiB device local (used only by the protected type 7). 9 types: 0–2 device local; 3 + host visible + host cached; 4 and 5 + host visible + coherent; 6 + host visible + coherent + cached; 7 protected; 8 lazily allocated | read-in-source-or-docs | FVK-JUNE | read 2026-12-03 | 12 GB phones (heap 0 follows the phone's RAM) |
| stock-driver-40 | Queue families of .64.8 | family 0: 3 queues (graphics, compute, transfer, sparse binding, protected, optical flow); family 1: 1 compute queue; family 2: 1 sparse-binding queue; 48 timestamp bits | read-in-source-or-docs | FVK-JUNE | read 2026-12-03 | – |
| stock-driver-41 | Formats of .64.8 | 186 supported, 54 usable as storage images. Image atomics on R32 UINT/SINT/SFLOAT, R64 UINT/SINT, R16G16 UINT/SINT, R32G32_SFLOAT and R32G32B32A32_SFLOAT. Details in the formats table | read-in-source-or-docs | FVK-JUNE | read 2026-12-03 | – |
| stock-driver-42 | FVK's DirectX verdict for .64.8 | DX9 to DX11.1 "capable", judged against DXVK 1.10.3 (the page's plain verdict: "DX9 games: likely"). Judged against vkd3d-proton: DX12 11_0 and 11_1 "capable", 12_0 "maybe", 12_1 and 12_2 "not capable". Also "Switch games: likely" | read-in-source-or-docs | FVK-JUNE | read 2026-12-03 | an estimate by FVK, not a game test |
| stock-driver-43 | Qualcomm 891.x and 849 drivers seen on Adreno 830 phones | v891.14, build bb2281a779 of 12 Oct 2026: Vulkan 1.3.351, 189 extensions. 891.11 and 891.7: 1.3.351. Qualcomm 849: Vulkan 1.4.295, 177 extensions | read-in-source-or-docs | FVK-GPU; MESH table A | read 2026-12-03 | loaded by apps (custom drivers) |
| stock-driver-44 | June stock build against 891.14 | Extensions "+24 −6" (lists in the feature matrix). Feature checks differ in 7 (3 residency features become offered). Limits differ in 3. Formats +2. Speed scenes: "6% slower overall", but "The two drivers were not measured on the same set of device models" | read-in-source-or-docs | FVK-CMP-891 | read 2026-12-03 | – |
| stock-driver-45 | VKD3D-Proton's rule for tiled resources and feature level 12_0 | Tiled resources at all need sparseBinding, sparseResidencyAliased, Buffer, Image2D, standard 2D block shape and a sparse queue. Tier 2 adds shaderResourceResidency, shaderResourceMinLod, non-resident strict and min-max filtering. 12_0 needs tier 2 and binding tier 2. The 12_0 override raises the tier without the features | read-in-source-or-docs | VKD3D-Proton v3.1 `libs/vkd3d/device.c` L8985–9010, L9693–9714, L10035–10041; the same rule at HEAD 55efc53 | 2026-10-28; 2026-12-02 | – |
| stock-driver-46 | On the stock driver (any build), VKD3D-Proton reaches 11_1 by itself and 12_0 only by the override. On 891.14, tiled resources tier 1 at best, so also 11_1 | – | inferred | Working: 27 and 35 (aliased missing, so no tiled resources), with 45. 11_1 needs logicOp, vertexPipelineStoresAndAtomics and descriptor limits, all offered (FVK-JUNE). 891.14 offers aliasing and residency but not shaderResourceMinLod (44), so tier 1 only. FVK-JUNE agrees for .64.8 ("12_0 ... maybe") | – | – |
| stock-driver-47 | The 2 Dec DirectX 12 probe ran on Turnip, not the stock driver | "Wrapper, Turnip Gen8 V30"; env `WRAPPER_VK_VERSION=1.3.284`, `TU_DEBUG=noconform,nolrz` | measured-fold7 (on Turnip) | PROBE; ENHANCED L51 | 2026-12-02 | owner's phone, GameNative, Wine 7014, VKD3D 3.1 |
| stock-driver-48 | DXVK's hard requirements are all in the .64.8 profile (and, by 17, .39) | Core: depthClamp, dualSrcBlend, geometryShader, multiDrawIndirect, shaderInt16/Int64 … Vulkan 1.2: BDA, descriptor indexing, timeline, Int8, scalar layout, memory model. Vulkan 1.3: dynamic rendering, sync2, maintenance4. Extensions: depth_clip_enable, robustness2 with nullDescriptor, load_store_op_none, maintenance5, maintenance6, swapchain | read-in-source-or-docs; match inferred | DXVK 736e80b `dxvk_device_info.cpp` L860–1100; FVK-JUNE | 2026-12-02 | – |
| stock-driver-49 | DXVK turns off `VK_EXT_multi_draw` on Qualcomm's driver and runs in "tiler mode" on it | – | read-in-source-or-docs | DXVK `dxvk_device_info.cpp` L566–568; `dxvk_device.cpp` L696–699 | 2026-12-02 | applies to the stock driver only (driver ID check) |
| stock-driver-50 | Dolphin's Qualcomm driver-bug flags | OpenGL: broken buffer streaming, broken negated boolean, primitive restart. Vulkan: broken D32F clear, broken reversed depth range, slow cached readback memory, primitive restart. Android Vulkan: slow optimal-image-to-buffer copy. Android GL from 700 and Vulkan from `0x802bc000`: TEV colour-zero miscompile. All Android Vulkan drivers: multithreaded shader precompilation | read-in-source-or-docs | Dolphin 44f6a703 `DriverDetails.cpp` L58–61, L120–133, L148–167; `DriverDetails.h` L274–276, L340–353 | 2026-12-02 | – |
| stock-driver-51 | Dolphin's TEV workaround applies to .39 | `0x80320027` > `0x802bc000` (512.700.0) | inferred | 50 plus 03 | – | – |
| stock-driver-52 | Dolphin treats any Adreno as Qualcomm's driver, so its Qualcomm workarounds also apply when Turnip is loaded | "Currently only the Qualcomm binary driver exists for Adreno." | read-in-source-or-docs | Dolphin `VulkanContext.cpp` L1020–1025 | 2026-12-02 | – |
| stock-driver-53 | PPSSPP marks every Qualcomm GPU as having broken subpass feedback, and splits frames for Adreno's kernel driver | `SUBPASS_FEEDBACK_BROKEN`; `MAX_STEPS_PER_SUBMIT = 1000` | read-in-source-or-docs | PPSSPP a21c3f3 `thin3d_vulkan.cpp` L1069–1104; `VulkanRenderManager.cpp` L32, L1379–1383 | 2026-12-02 | – |
| stock-driver-54 | PPSSPP's other Adreno flags do not apply to the Adreno 830 | device ID `0x44050001` ≥ `0x07000000`; driver ≥ `0x801EA000` | inferred | thresholds in 53; device ID from FVK-GPU's URL | – | – |
| stock-driver-55 | Eden's Qualcomm workarounds | Scaled vertex formats emulated; descriptor aliasing marked broken. Off: color_write_enable, shader_atomic_int64 (with `shaderInt64`), workgroup_memory_explicit_layout. Vertex bindings forced to 32. Shader-side: position input, FP32 denormal flush, subgroup shuffle | read-in-source-or-docs | Eden mirror 33bd5c7 `vulkan_device.cpp` L522–583, L659–662; `vk_pipeline_cache.cpp` L454–463 | 2026-12-02 | `is_qualcomm` = Qualcomm proprietary driver ID |
| stock-driver-56 | On .39, Eden needs no BCn patch and skips its subgroup-mask workaround | libadrenotools: minor 800 ≥ 514 means "BLOB" (native BCn). `0x80320027` ≥ VK_MAKE_VERSION(512, 672, 0) = `0x802A0000` | inferred | libadrenotools `bcenabler.cpp` L12–20; Eden code in 55 | – | – |
| stock-driver-57 | FVK's own checks pass on .64.8 for two things Eden turns off | colorWriteEnable: pass; shaderBufferInt64Atomics: pass (9 installs each). FVK also lists the USCALED and SSCALED formats (for example R8_USCALED) as vertex-buffer formats, which Eden emulates anyway | read-in-source-or-docs | FVK-JUNE | read 2026-12-03 | sources disagree; Eden's reason may be a case FVK does not test |
| stock-driver-58 | DuckStation on Qualcomm's driver | dynamic rendering (with local read, fragment shader interlock, maintenance 5) off; push descriptors off | read-in-source-or-docs | DuckStation db436e1 `vulkan_device.cpp` L336–352 | 2026-12-02 | – |
| stock-driver-59 | Vita3K's stock-Adreno workaround | draws the GUI in its own render pass; "stock" means major version ≥ 100 | read-in-source-or-docs | Vita3K f9e401b `screen_renderer.cpp` L515–524; `renderer.cpp` L635 | 2026-12-02 | – |
| stock-driver-60 | VKD3D-Proton's Qualcomm handling | No 32-bit SSBO wrap. Layouts ignored. Tiler render-pass barriers and suspend/resume. Push descriptors kept for constant buffers (worth "~15% in some cases") | read-in-source-or-docs | VKD3D-Proton 55efc53 `device_workarounds.c` L705–708, L765–779; `resource.c` L439–443; `state.c` L7803–7804 | 2026-12-02 | – |
| stock-driver-61 | `VKD3D_CONFIG=adreno_7xx_extra_compat` is a debugging switch for Adreno 7xx | enables strict byte-address wrap, min16 denormals, legacy FP16 conversion, "broken wave128 requests" | read-in-source-or-docs | VKD3D-Proton `device_workarounds.c` L404–415; `config_flag_decl.h` L75 | 2026-12-02 | not tested on an Adreno 830 |
| stock-driver-62 | BN switches three settings on by itself for Qualcomm's driver | `DM_VK_GS_FILL=1`, `DM_VK_HOSTMEM_ARENA=1`, `DM_VK_PUSH_AFTER_SET=1` "because driver_id=8" | measured-fold7 | LOG L158–160 | 2026-12-01 | – |
| stock-driver-63 | .64.7 crashes in `vkCreateFramebuffer`; turning off multisampled-render-to-single-sampled avoids it | SIGSEGV, null pointer in `vulkan.adreno.so` | community-report | skia #4148 | 2026-10-07 | Adreno 830 phone (model not named), Skia Graphite on Dawn |
| stock-driver-64 | .64.8 hangs the GPU with GPU-written indirect draws | 9 of 42 launches failed against 0 of 42 with CPU preprocessing (p ≈ 0.0024); workaround: GPU preprocessing off on Adreno 800-series | measured-same-soc | bevy #26691 | 2026-11-27 | S25 Ultra SM-S938B, Bevy 0.20, wgpu 30.0.1 |
| stock-driver-65 | .64.8 miscompiles a compute shader that indexes function-scope arrays in loops | all-zero indirect arguments, or the device is lost; fixed by rewriting the shader without function-scope arrays | measured-fold7-other (another unit) | orbis #23 | 2026-11-04 | the developer's Fold 7, WebGPU in Brave (Chrome 156) and Samsung Internet 30. "the same page is correct in desktop Chrome 156 and on the Adreno 619" |
| stock-driver-66 | One UI 8.5 broke a working emulator set-up on another Samsung phone; a newer Turnip fixed it | "switching to turnip_v26.2.0_b3 fixed that" | measured-other-device | XDA | 2026-05-28 | Galaxy Z Fold 5 (Snapdragon 8 Gen 2), GameHub Lite |
| stock-driver-67 | OpenCL on the Adreno 830 | Version "OpenCL 3.0 Adreno(TM) 830", build 0800.56.1, compiler E031.47.18.42. 12 compute units, max work group 1,024, FP16 yes, max allocation 1,024 MB, fine-grain SVM buffers yes, conformance test v2024-05-29-01. Extensions include cl_qcom_perf_hint, cl_qcom_priority_hint, cl_qcom_ml_ops, cl_khr_external_memory_dma_buf | measured-same-soc | whisper.cpp #3708 | 2026-03-15 | an Adreno 830 phone, model not named; `clinfo` output in the issue. OpenCL build 0800.56.1 is not the phone's 0800.39 (newer, judging by the number) |
| stock-driver-68 | Android uses an updatable GPU driver only if the firmware names one, and never for privileged or non-updated system apps | Reads `ro.gfx.driver.0` (production) and `ro.gfx.driver.1` (prerelease); returns no driver when both are empty. `updatable_driver_all_apps`: 0 default, 1 production, 2 prerelease, 3 system driver. The package must be a system package that targets Android O or newer | read-in-source-or-docs | AOSP `GraphicsEnvironment.java` L77–78, L752–800, L851–875; `Settings.java` L16707 | 2025-03-26 (mirror commit) | the code is from March 2025; Android 16 or 17 may differ |
| stock-driver-69 | An OEM must ship an empty updatable-driver APK in `/vendor/app`; most ship drivers in firmware instead | – | read-in-source-or-docs | Esper | 2024-12-18 | – |
| stock-driver-70 | Qualcomm promised Play Store driver updates in 2019–2020 | "Consumers will be able to update their Adreno GPU driver just like an app" | vendor-statement | Android Authority (quoting Qualcomm) | 2020-03-24, updated 2020-07-28 | first announced for the Snapdragon 865 and 765 series. In March 2020 Qualcomm named "several Snapdragon 855 phones" as the first to get them |
| stock-driver-71 | Samsung's Play Store GPU driver app was for the S20 and Note 20 | "GameDriver - Adreno (S20/N20)", "Updated on Dec 7, 2020" | vendor-statement | Play listing `com.samsung.gamedriver.S11Adreno650` | listing read in this session | – |
| stock-driver-72 | No updatable driver package or driver announcement for the Snapdragon 8 Elite or the Fold 7 was found. Qualcomm's 2026 releases found are Windows drivers. The Android PC-game driver story is one claim | VideoCardz: driver 2026.08.2 for Snapdragon X and X2. windowsforum: "one underlying claim"; "XDA Developers says Qualcomm did not announce DirectX 12 support during Snapdragon Summit 2026" | community-report | VideoCardz; windowsforum; MESH dead ends | 2026-09-05; 2026-09-24 | – |
| stock-driver-73 | Firmware updates are one-way, and a new driver empties BN's pipeline cache | – | read-in-source-or-docs | W12-5, W12-7 (repo); STATE | 2026-12-02 | – |
| stock-driver-74 | Custom drivers on Android 17 are unsettled. The libadrenotools fix is a draft, and one S25 log shows a chosen Qualcomm 842.8 silently replaced by the system driver | – | community-report | MESH summary item 8 (repo) | 2026-12-02 | Galaxy S25, Android 17 |
| stock-driver-75 | Android lets ANGLE (OpenGL ES on top of Vulkan) replace the GL driver per app through global settings | `angle_gl_driver_selection_pkgs`, `angle_gl_driver_selection_values` ("angle" or "native"); "System ANGLE always exists" | read-in-source-or-docs | AOSP `GraphicsEnvironment.java` L400–499, L560–600, L675–681 | 2025-03-26 | whether One UI ships system ANGLE was not checked |
| stock-driver-76 | The 2 Dec DirectX 12 probe's numbers do not fit the phone's own driver, so the probe did not run on it | The probe gives wave lanes 64–128, where the phone's driver has subgroups of 64 to 64. It gives tiled resources tier 2 with the override removed, where the phone's driver has no sparse aliasing | inferred | Working: VKD3D-Proton v3.1 takes WaveLaneCountMin and Max from the driver's minSubgroupSize and maxSubgroupSize (`device.c` L9335–9336). PROBE L67 and L69 (override removed) against LOG L164 and L141. Tier 2 needs sparseResidencyAliased (claim 45). "64-64" in L164 is read as smallest and largest subgroup size | 2026-12-02; 2026-12-01 | owner's phone; the probe on GameNative's Wrapper |
| stock-driver-77 | Which drivers for the Adreno 830 offer the three features VKD3D-Proton needs for tiled resources tier 2 (sparseResidencyAliased, shaderResourceResidency, shaderResourceMinLod) | All 20 Turnip builds listed: all three. All 10 stock builds and Qualcomm 849: none. Qualcomm 891.7, 891.11 and 891.14: the first two, not MinLod | read-in-source-or-docs | FVK-GPU (driver matrix) | read 2026-12-03 | aggregate FVK reports, many phones. Turnip Gen8 V22–V29 and V32–V39 are listed; V30 (the probe's driver) is not |

### Verbatim words that pin the numbers

- **01, 02 (LOG L47):**
  - "Adreno (TM) 830, Vulkan 1.3.284; driver Qualcomm Technologies Inc. Adreno Vulkan Driver (Driver Build: 4316f069ec, I2417731fa9, 1745604389 Date: 04/25/25 Compiler Version: E031.47.18.30 Driver Branch:), driver ID 8, version 0x80320027, the system's driver; RAM 14.7 GiB, Android SDK 36".
  - L149–153: "driver ID 8, conformance 1.3.8.0, driver version 0x80320027".
  - L53: "device samsung SM-F966U1, Android 16 (SDK 36), arm64-v8a".
- **05 (azahar #1559):** "Device Model - SM-F966B", "Host OS: Android API level 36", "GL_VERSION: OpenGL ES 3.2 V@0800.39 (GIT@4316f069ec, I2417731fa9, 1745604389) (Date:04/25/25)", "GL_RENDERER: Adreno (TM) 830".
- **06 (W12, quoting plezy #226):** "GL_VERSION='OpenGL ES 3.2 V@0800.39 (GIT@4316f069ec, I2417731fa9, 1745604389) (Date:04/25/25)'".
- **09 (W12, quoting gen1recomp #1612):** "Device: SM-F966U", "V@0800.64.7 (GIT@f61dec9117, I68b0a64d7e, 1774510019) (Date:03/26/26)".
- **10 (skia #4148):** "The reported Vulkan driver version was `0800.64.7`, with driver build `f61dec9117` / `I68b0a64d7e` and shader compiler `E031.47.18.50`."
- **11:**
  - W12, quoting gen1recomp #3165: "Device: SM-F966U1", "V@0800.64.8 (GIT@0603ba43d2, Id52d3f334b, 1782110333) (Date:06/22/26)".
  - orbis #23: "Driver: Qualcomm build 0603ba43d2, shader compiler E031.47.18.56, driver version 0800.64.8."
- **12 (bevy #26691):** "Device: Samsung Galaxy S25 Ultra (SM-S938B)", "OS: Android 16", "Driver Build: 0603ba43d2, Id52d3f334b, 1782110333 / Date: 06/22/26 / Compiler Version: E031.47.18.56".
- **14 (FVK-CMP-M):** "+0 -6"; only in June: VK_EXT_present_mode_fifo_latest_ready, VK_EXT_present_timing, VK_KHR_present_id, VK_KHR_present_id2, VK_KHR_present_wait2, VK_KHR_swapchain_maintenance1; core features differ 0, limits differ 0, formats 0 gained or lost.
- **18 (LOG L142):** "device extensions of the vendor: QCOM_render_pass_store_ops QCOM_render_pass_shader_resolve QCOM_ycbcr_degamma QCOM_fragment_density_map_offset QCOM_multiview_per_view_viewports QCOM_filter_cubic_weights QCOM_rotated_copy_commands QCOM_tile_properties QCOM_render_pass_transform QCOM_multiview_per_view_render_areas QCOM_image_processing QCOM_image_processing2".
- **20:**
  - LOG L146: "GPU clock floor (VK_QCOM_queue_perf_hint): not on this device".
  - Khronos: "This extension exposes power constraints to the application, allowing it to provide hints for influencing the device's clock frequency."
- **21 (LOG L144):** "placed maps: not advertised by the driver; a placed map does not work (vkMapMemory2 0, asked 0x7df37f4000, got 0x7df41f0000)".
- **22:**
  - L154: "graphics pipeline libraries: not on this device".
  - L155: "the device has no mesh shaders".
  - L156: "mesh shading (NVN2 task and mesh programs): not on this device".
- **23 (L157):** "subgroups: size 64, stages 0x30 (geometry NO, fragment yes, vertex NO), operations 0x2bf, quad operations in all stages no, required size stages 0x20". vk.xml bit positions:
  - BASIC 0, VOTE 1, ARITHMETIC 2, BALLOT 3, SHUFFLE 4, SHUFFLE_RELATIVE 5, CLUSTERED 6, QUAD 7, PARTITIONED 8, ROTATE 9, ROTATE_CLUSTERED 10;
  - FRAGMENT stage bit 4, COMPUTE bit 5.
- **24, 25 (L164):** "push descriptors yes (32), vertex input dynamic state yes, null descriptors yes, 8-bit indices yes, instance divisors yes, logic op yes, dual source yes, geometry yes, tessellation yes; uniform alignment 256 (range 65536), storage alignment 64, subgroups 64 (64-64), vertex input attributes 32 bindings 32".
- **25, 26, 29 (L163):** "placed maps no (range no, alignment 4096), buffer device address yes, update-after-bind yes, display timing yes; guest memory type 6 (0xf), max allocation 1024 MiB, at most 4294967295 allocations". L241: "GPU time: timestamps at 52.08 ns a tick".
- **27 (L141):** "sparse: binding 1, residency buffer 1 image2D 1 image3D 0 aliased 0, standard 2D block shape 1, non-resident strict 1, address space 536870911 MiB, sparse binding on queue family 0: yes; buffer / image granularity 1".
- **28 (L368):** "image cache limit 4008 MiB: images 18 MiB, MemTotal 15103 MiB, MemAvailable 4502 MiB (reserve 512), image heap 15103 MiB, budget 0 MiB, usage 0 MiB (no VK_EXT_memory_budget)".
- **30 (L183):** "swapchain 1080x2520, 4 images, format 37, FIFO, transform 0x2 (surface 0x2: pre-rotated), refresh 120.67 Hz, display timing".
- **32 (L147):** "the queue's kernel context 31 (1 descriptor on /dev/kgsl-3d0; host DCVS: highest clock only)".
- **36 (FVK-JUNE):** "**68 pass**, **1 fail** of 69 checks"; "core . core.copy_wide_row_length ... Installs: fail 9".
- **42 (FVK-JUNE):**
  - "**DX12 (level 12_0)**, judged against vkd3d-proton: maybe. Not advertised: sparseResidencyAliased, shaderResourceResidency, shaderResourceMinLod."
  - "**DX12 (level 12_1)** ... not capable. Not advertised: VK_EXT_fragment_shader_interlock."
  - "**DX12 Ultimate (level 12_2)** ... Not advertised: sparseResidencyImage3D, VK_KHR_ray_tracing_pipeline, VK_EXT_mesh_shader."
- **44 (FVK-CMP-891):**
  - "Feature checks that differ (7)": "shaderResourceResidency ... unsupported | untested | changed", "sparseResidencyAliased ... unsupported | untested | changed", "sparseResidencyImage3D ... unsupported | untested | changed", "wsi.present_wait core | unsupported | untested | changed".
  - Three behaviour checks go from pass to untested.
  - FVK's key: "untested": the driver offers the feature and the app has no check for it yet.
- **45 (VKD3D-Proton v3.1 `device.c`):**
  - "if (!features->sparseBinding || !features->sparseResidencyAliased || !features->sparseResidencyBuffer || !features->sparseResidencyImage2D || !sparse_properties->residencyStandard2DBlockShape || ... ) return D3D12_TILED_RESOURCES_TIER_NOT_SUPPORTED;"
  - Tier 2 also needs "shaderResourceResidency", "shaderResourceMinLod" and "residencyNonResidentStrict".
  - 12_0: "caps->options.TiledResourcesTier >= D3D12_TILED_RESOURCES_TIER_2 && caps->options.ResourceBindingTier >= D3D12_RESOURCE_BINDING_TIER_2 && caps->options.TypedUAVLoadAdditionalFormats".
  - The override: "if (fl_override >= D3D_FEATURE_LEVEL_12_0) { caps->options.TiledResourcesTier = max(caps->options.TiledResourcesTier, D3D12_TILED_RESOURCES_TIER_2); ...".
- **47 (ENHANCED L51):** "the run was set as in step 2 above (VKD3D 3.1, Wrapper, Turnip Gen8 V30)".
- **49 (DXVK):**
  - "// EXT_multi_draw is broken on proprietary qcom on some devices", followed by `m_featuresSupported.extMultiDraw.multiDraw = VK_FALSE;`.
  - "// On tilers we need to respect render passes some more."
- **50 (Dolphin):**
  - `{API_VULKAN, OS_ANDROID, VENDOR_QUALCOMM, DRIVER_QUALCOMM, Family::UNKNOWN, BUG_BROKEN_TEV_COLOR_ZERO, 0x802bc000, -1.0, true}`.
  - "32-bit depth clears are broken in the Adreno Vulkan driver, and have no effect. To work around this, we use a D24_S8 buffer instead, which results in a loss of accuracy."
  - "Some Qualcomm Android drivers miscompile specialized TEV pixel shaders when color input A or B is Zero ... Started Version: 700 (0x802bc000 for Vulkan)".
  - "vkCmdCopyImageToBuffer allocates a staging image when used to copy from an image with optimal tiling. Affected devices: Adreno".
- **53 (PPSSPP):**
  - "still it doesn't quite work - artifacts on triangle boundaries on Adreno.", then `bugs_.Infest(Bugs::SUBPASS_FEEDBACK_BROKEN);`.
  - "Adreno's kernel driver allocates a physically contiguous block per submit, sized by the render passes in it. With thousands of passes (Brave Story) that fails with ENOMEM and the fence never signals, so split the frame."
- **55 (Eden):** "Qualcomm drivers require scaled vertex format emulation.", "Qualcomm drivers have broken descriptor aliasing.", "Qualcomm drivers have broken color write enable.", "Qualcomm drivers have broken shader atomic int64.", "Qualcomm drivers have broken workgroup memory explicit layout.", "Driver requires higher-than-reported binding limits".
- **56:**
  - libadrenotools: "if (vendorId != 0x5143 || major != 512) return ADRENOTOOLS_BCN_INCOMPATIBLE; if (minor >= 514) return ADRENOTOOLS_BCN_BLOB;".
  - Eden: "Adreno driver supports BCn textures natively (no patch needed)".
- **58 (DuckStation):** "// Push descriptor is broken on Adreno v502.. don't want to think about dynamic rendending.", "Disabling VK_KHR_dynamic_rendering on broken mobile driver.", "Disabling VK_KHR_push_descriptor on broken mobile driver."
- **59 (Vita3K):** "// stock adreno driver bug // if there is too much load on the GPU, it just drops any render pass with ImGui graphics in it.... // so as a partial fix, render the gui and screen in different render passes".
- **60 (VKD3D-Proton):**
  - "Known to implement SSBOs as pseudo-texel buffers, which will not have the desired wrapping behavior."
  - "/* Adreno hardware ignores layouts */"
  - "CBV's really require push descriptors on NVIDIA and Qualcomm to get maximum performance. The difference in performance is profound (~15% in some cases)."
- **61:** "Enable slower paths to remain more compatible with spec requirements on Adreno 7xx. Used for debugging to isolate if a game hits these cases."
- **62 (L158):** "DM_VK_GS_FILL=1 because driver_id=8 (Qualcomm Technologies Inc. Adreno Vulkan Driver)" (and the same for HOSTMEM_ARENA, PUSH_AFTER_SET).
- **63 (skia #4148):** "signal 11 (SIGSEGV), code 1 (SEGV_MAPERR) ... Cause: null pointer dereference"; "#02 pc ... /vendor/lib64/hw/vulkan.adreno.so (qglinternal::vkCreateFramebuffer(...)". Title: "Adreno 830 crashes in vkCreateFramebuffer; disabling MSAARenderToSingleSampled avoids the crash".
- **64 (bevy #26691):** "Bevy's normal GPU preprocessing and indirect draws | **9 / 42**", "CPU preprocessing and direct draws | **0 / 42**", "We currently disable GPU preprocessing on Adreno 800-series devices using Vulkan."
- **65 (orbis #23):** "The Adreno 830's Vulkan driver miscompiles the cull shader", "the indirect draw args were all zero", "The trigger is `candidate_visible`, inlined twice, with its function-scope arrays dynamically indexed in loops."
- **66 (XDA):** "The biggest problem turned out to be OneUI 8.5, but thanks to a Redditor, I discovered that switching to turnip_v26.2.0_b3 fixed that."
- **67 (whisper.cpp #3708):** "Device Version OpenCL 3.0 Adreno(TM) 830", "Driver Version OpenCL 3.0 QUALCOMM build: 0800.56.1 Compiler E031.47.18.42", "Max compute units 12", "Latest conformance test passed v2024-05-29-01".
- **68 (AOSP):**
  - `PROPERTY_GFX_DRIVER_PRODUCTION = "ro.gfx.driver.0"`, `PROPERTY_GFX_DRIVER_PRERELEASE = "ro.gfx.driver.1"`.
  - "Neither updatable production driver nor prerelease driver is supported."
  - "never use the updatable drivers for privileged or non-updated system apps".
  - "// 3: All apps use system graphics driver".
  - `UPDATABLE_DRIVER_ALL_APPS = "updatable_driver_all_apps"`.
- **69 (Esper):** "the OEM needs to create and sign an *empty* updatable driver APK ... This APK should be installed on the device in the /vendor/app path"; "Most OEMs will just default to releasing driver updates with firmware OTAs".
- **70 (Android Authority, 24 Mar 2020):** "The final drivers will also be available in the Google Play store on select devices. Consumers will be able to update their Adreno GPU driver just like an app".
- **71 (Play listing):** "GPU drivers for enhanced gaming experience", "Updated on Dec 7, 2020".
- **72 (windowsforum):** "Those reports provide multiple accounts of **one underlying claim**, not independent confirmation of a Qualcomm development program."
- **75 (AOSP):** "// System ANGLE always exists".
- **76:**
  - PROBE, with `VKD3D_FEATURE_LEVEL` and `VKD3D_SHADER_MODEL` removed: "tiled resources tier 2, resource binding tier 3, resource heap tier 2, typed UAV loads yes" (L67); "wave ops yes (lanes 64-128)" (L69).
  - VKD3D-Proton v3.1: "options1->WaveLaneCountMin = device->device_info.vulkan_1_3_properties.minSubgroupSize;" and "options1->WaveLaneCountMax = device->device_info.vulkan_1_3_properties.maxSubgroupSize;".
  - LOG L164: "subgroups 64 (64-64)".
- **77 (FVK-GPU, driver matrix):**
  - The rows `sparseResidencyAliased`, `shaderResourceMinLod` and `shaderResourceResidency` read "unsupported" for all ten "Stock driver, build of …" columns and for "Qualcomm_849_adpkg".
  - They read "untested" for all 20 Turnip columns ("WN-Turnip-1.19-p_Axxx" … "Turnip_Gen8_V39" … "AnkaTurnip-1.0.0").
  - For "v891.14", "Qualcomm-891.7" and "891.11" they read "untested", "unsupported", "untested", in that order.
  - Key on the June page: "untested": the driver offers the feature and the app has no check for it yet.

## Feature matrix

How to read a cell:
- **Sources:**
  - "L*n*" = the owner's log, line *n* (measured-fold7);
  - "FJ" = FVK's June 2026 build page;
  - "FM" = FVK compare June against March 2026: only the six presentation extensions differ; no feature, limit or format differs;
  - "F891" = FVK compare June against 891.14: "+24 −6" extensions; 7 feature checks differ;
  - "FG" = FVK's GPU page.
- **Inferred cells:** "yes\*" or "no\*" = not read on .39 itself, inferred from the May 2025 build (FVK compare: no core, limit or format difference to June) [inferred, claim 17].
- **891.14 cells:**
  - "same" = a feature check that is not among the 7 that differ (so as on .64.8);
  - for an extension, F891's lists settle the cell: 891.14 = June − 6 + 24.
- "?" = unknown.

### Identity

| | 512.800.39 (owner) | 512.800.64.7 | 512.800.64.8 | 891.x (891.14) |
|---|---|---|---|---|
| Driver version | `0x80320027` (L47) | V@0800.64.7 (gen1recomp #1612 via W12); `0x80320040`, the same number as .64.8 (repository: `research/objects/03-settings-profile.md` line 131, BN #248) | `0x80320040`, V@0800.64.8 (MESH; gen1recomp #3165 via W12) | `0x8037b00e` = 512.891.14 (MESH) |
| Build and date | 4316f069ec, 25 Apr 2025 (L47) | f61dec9117, 26 Mar 2026 | 0603ba43d2, 22 Jun 2026 | bb2281a779, 12 Oct 2026 (FG) |
| Shader compiler | E031.47.18.30 (L47) | E031.47.18.50 (skia #4148) | E031.47.18.56 (FJ; orbis #23) | ? |
| Vulkan API | 1.3.284 (L47) | 1.3.284 (FG) | 1.3.284 (FJ) | 1.3.351 (FG) |
| Conformance | 1.3.8.0 (L149–153) | ? | 1.3.8.0 (FJ) | ? |
| Device extensions | not read; 163\* | 165 (FG) | 171 (FJ) | 189 (FG) |
| Comes with | One UI 8.0, Android 16 (W12-4, inferred there) | One UI 8.5, Android 16 (W12-4) | One UI 9, Android 17 (W12-2; MESH-01; but see claim 12) | no firmware: an app loads it |
| OpenGL ES string | "OpenGL ES 3.2 V@0800.39" (azahar #1559) | "V@0800.64.7" (gen1recomp #1612) | "V@0800.64.8" (gen1recomp #3165) | – |

### Shader features and storage

| Feature | .39 | .64.7 | .64.8 | 891.14 |
|---|---|---|---|---|
| geometryShader, tessellationShader | yes (L164) | yes (FM) | yes, pass (FJ) | same |
| shaderFloat64 | no\* | no (FM) | no (FJ) | same (no) |
| shaderInt64, shaderInt16 | yes\* | yes (FM) | yes, offered (FJ) | same |
| shaderFloat16, shaderInt8 | yes\* | yes (FM) | yes (FJ) | ? |
| storageBuffer16BitAccess / 8BitAccess | yes\* | yes (FM) | yes (FJ) | ? |
| uniformAndStorageBuffer16/8BitAccess, storagePushConstant16/8, storageInputOutput16 | no\* | no (FM) | no (FJ) | ? |
| shaderBufferInt64Atomics | yes\* | yes (FM) | yes, pass (FJ) | same |
| shaderSharedInt64Atomics | no\* | no (FM) | no (FJ) | same (no) |
| shader_atomic_float / float2 | yes\* / no\* | yes / no (FM) | yes / no (FJ) | yes / no (F891) |
| shader_image_atomic_int64 | yes\* | yes (FM) | yes (FJ) | yes (F891) |
| shader_integer_dot_product, maximal_reconvergence, quad_control, subgroup_rotate | yes\* | yes (FM) | yes (FJ) | yes (F891) |
| workgroup_memory_explicit_layout | yes\* | yes (FM) | yes (FJ) | yes (F891) |
| Subgroup size | 64 (min 64, max 64) (L157, L164) | ? | ? | ? |
| Subgroup stages | fragment and compute only (L157) | ? | ? | ? |
| Subgroup operations | basic, vote, arithmetic, ballot, shuffle, shuffle relative, quad, rotate; not clustered or partitioned (L157) | ? | ? | ? |
| fragment_shader_interlock (ROVs) | no\* | no (FM) | no (FJ) | **yes** (F891) |
| fragment_shader_barycentric | no\* | no (FM) | no (FJ) | no (F891) |
| mesh_shader | **no** (L155–156) | no (repo: objects/03, #248 log on f61dec9117) | no (FJ) | no (F891) |
| cooperative_matrix | no\* | no (FM) | no (FJ) | no (F891) |
| compute_shader_derivatives | no\* | no (FM) | no (FJ) | **yes** (F891) |

### Pipelines, state and descriptors

| Feature | .39 | .64.7 | .64.8 | 891.14 |
|---|---|---|---|---|
| Descriptor indexing, every update-after-bind bit | yes; update-after-bind used (L163, L244) | yes (FM) | yes (FJ) | ? |
| bufferDeviceAddress | yes (L163) | yes (FM) | yes (FJ) | ? |
| timelineSemaphore | yes, GPU signals (L162) | yes (FM) | yes, pass (FJ) | same |
| synchronization2, dynamicRendering, maintenance4 | yes\* | yes (FM) | yes (FJ, 1.3: 15 of 15) | ? |
| dynamic_rendering_local_read | yes\* | yes (FM) | yes (FJ) | yes (F891) |
| Extended dynamic state 1 and 2 (with LogicOp) | yes\* | yes (FM) | yes, pass (FJ) | same |
| EDS2 patch control points | yes\* | yes (FM) | yes, offered (FJ) | same |
| Extended dynamic state 3 (every bit) | no\* | no (FM) | no (FJ) | same (no) |
| vertex_input_dynamic_state | yes (L164) | yes (FM) | yes, pass (FJ) | same |
| shader_object | no\* | no (FM) | no (FJ) | no (F891) |
| graphics_pipeline_library | **no** (L154) | no (repo: objects/03, #248) | no (FJ) | **yes** (F891) |
| pipeline_binary | no\* | no (FM) | no (FJ) | **yes** (F891) |
| push_descriptor | yes, 32 (L164) | yes (FM) | yes (FJ) | yes (F891) |
| descriptor_buffer | yes\* | yes (FM) | yes (FJ) | yes (F891) |
| mutable_descriptor_type | yes\* | yes (FM) | yes (FJ) | yes (F891) |
| nested_command_buffer | no\* | no (FM) | no (FJ) | **yes** (F891) |
| maintenance5, maintenance6 | yes\* | yes (FM) | yes (FJ) | yes (F891) |
| maintenance7 / maintenance8 | no\* / no\* | no / no (FM) | no / no (FJ) | **yes** / no (F891) |
| pipeline_robustness | no\* | no (FM) | no (FJ) | **yes** (F891) |

### Fixed-function and draw features

| Feature | .39 | .64.7 | .64.8 | 891.14 |
|---|---|---|---|---|
| robustness2: robustBufferAccess2, robustImageAccess2 | yes\* | yes (FM) | yes, pass (FJ) | same |
| robustness2: nullDescriptor | yes (L164) | yes (FM) | yes, offered (FJ) | same |
| custom_border_color | yes\* | yes (FM) | yes, pass (FJ) | same |
| depth_clip_enable, depth_clamp_zero_one | yes\* | yes (FM) | yes (FJ) | yes (F891) |
| depth_clip_control | yes\* | yes (FM) | yes, pass (FJ) | same |
| depth_clamp_control | no\* | no (FM) | no (FJ) | **yes** (F891) |
| depth_bias_control | no\* | no (FM) | no (FJ) | same (no) |
| transform_feedback (geometryStreams) | yes\* | yes (FM) | yes, pass (offered) (FJ) | same |
| conditional_rendering | yes\* | yes (FM) | yes (FJ) | yes (F891) |
| multiDrawIndirect, drawIndirectFirstInstance | yes\* | yes (FM) | yes, pass (FJ) | same |
| drawIndirectCount (KHR_draw_indirect_count) | yes\* | yes (FM) | yes (FJ) | yes (F891) |
| EXT_multi_draw | yes\* | yes (FM) | yes (FJ); DXVK turns it off | yes (F891) |
| index_type_uint8, vertex_attribute_divisor | yes (L164) | yes (FM) | yes (FJ) | yes (F891) |
| logicOp, dualSrcBlend | yes (L164) | yes (FM) | yes, offered (FJ) | same |
| fragment_shading_rate | yes\* | yes (FM) | yes (FJ) | yes (F891) |
| line_rasterization, provoking_vertex | yes\* | yes (FM) | yes (FJ) | yes (F891) |
| multisampled_render_to_single_sampled | yes\* | yes (FM); crash report (claim 63) | yes (FJ) | yes (F891) |
| rasterization_order_attachment_access | no\* (absent May and July 2025) | yes (FM) | yes (FJ) | yes (F891) |
| non_seamless_cube_map | no\* | no (FM) | no (FJ) | **yes** (F891) |
| MSAA sample counts | 1, 2, 4\* | 1, 2, 4 (FM) | 1, 2, 4 (`7`) (FJ) | ? |

### Memory and sparse

| Feature | .39 | .64.7 | .64.8 | 891.14 |
|---|---|---|---|---|
| Sparse binding, residency buffer, residency 2D image | yes (L141) | yes (FM) | yes, offered (FJ) | same |
| sparseResidencyImage3D | **no** (L141) | no (FM) | no (FJ) | **yes**, offered (F891) |
| sparseResidencyAliased | **no** (L141) | no (FM; FG) | no (FJ) | **yes**, offered (F891; FG: also 891.7, 891.11) |
| shaderResourceResidency | no\* | no (FM; FG) | no (FJ) | **yes**, offered (F891; FG: also 891.7, 891.11) |
| shaderResourceMinLod | no\* | no (FM; FG) | no (FJ) | **no** (FG: "unsupported" on 891.7, 891.11 and 891.14) |
| Sparse address space | 536,870,911 MiB (L141) | as .64.8 (FM) | 562,949,953,421,311 B (FJ) | 4,294,967,295 B (F891) |
| map_memory_placed | **no**; placing fails (L144) | no (FM) | no (FJ) | **yes** (F891) |
| host_image_copy | no\* | no (FM) | no (FJ) | **yes** (F891) |
| zero_initialize_device_memory | no\* | no (FM) | no (FJ) | **yes** (F891) |
| memory_budget | **no** (L368) | no (FM) | no (FJ) | no (F891) |
| memory_priority, pageable_device_local_memory | no\* | no (FM) | no (FJ) | no (F891) |
| external_memory_host | no\* | no (FM) | no (FJ) | no (F891; only dma_buf is added) |

### Ray tracing, presentation and vendor

| Feature | .39 | .64.7 | .64.8 | 891.14 |
|---|---|---|---|---|
| ray_query, acceleration_structure | yes\* | yes (FM) | yes (FJ) | yes (F891) |
| ray_tracing_pipeline | no\* | no (FM) | no (FJ) | **yes** (F891) |
| GOOGLE_display_timing | yes (L163) | yes (FM) | yes (FJ) | yes (F891) |
| EXT_swapchain_maintenance1 | yes\* | yes (FM) | yes (FJ) | yes (F891) |
| KHR_swapchain_mutable_format | no\* (absent May 2025) | yes (FM) | yes (FJ) | yes (F891) |
| KHR_present_id, present_id2, present_wait2, KHR_swapchain_maintenance1, EXT_present_timing, EXT_present_mode_fifo_latest_ready | no\* | **no** (FM) | **yes** (FJ) | **no** (F891, the −6) |
| KHR_present_wait (version 1) | no\* | no (FM) | no; `wsi.present_wait` unsupported (FJ) | ? (the check changes to "untested", the extension is not in the +24) |
| device_fault | yes\* | yes (FM) | yes (FJ) | yes (F891) |
| NV_optical_flow | yes\* | yes (FM) | yes (FJ) | yes (F891) |
| The twelve VK_QCOM extensions | yes (L142) | yes (FM) | yes (FJ) | yes (F891) |
| QCOM tile_shading, tile_memory_heap, elapsed_timer_query, image_processing3 | no\* | no (FM) | no (FJ) | **yes** (F891) |
| QCOM_queue_perf_hint | **no** (L146) | no (FM) | no (FJ) | no (F891) |
| Vulkan 1.4 | no (L47) | no | no | no (1.3.351); Qualcomm 849 reports 1.4.295 (FG) |

### Textures

| Feature | .39 | .64.7 | .64.8 | 891.14 |
|---|---|---|---|---|
| textureCompressionBC (native, no patch) | yes\*; libadrenotools says native for 512.800 (claim 56) | yes (FM) | yes, pass (FJ) | same |
| ETC2, ASTC LDR | yes\* | yes (FM) | yes, pass (FJ) | same |
| ASTC HDR | yes\* (feature) | yes (FM) | feature yes, but FVK's format table lists no ASTC SFLOAT format (FJ) | ? |
| ASTC 3D | no\* | no (FM) | no (FJ) | ? |

## Other tables

### Stock driver builds on Adreno 830 phones, oldest first

The build dates are the driver's own timestamp.

| Date | Build | Version | Seen on | Firmware | Extensions | Source |
|---|---|---|---|---|---|---|
| 2025-04-25 | **4316f069ec** | **512.800.39** | owner's Fold 7 (SM-F966U1); SM-F966B; another Fold7 | Android 16 (API 36); One UI 8.0 [inferred, W12-4] | not read; 163\* | LOG; azahar #1559; W12 |
| 2025-05-02 | 0fd63a2c96 | ? | nubia NX789J | ? | 163 | FVK-GPU |
| 2025-07-01 | 2fbb164246 | ? | AYANEO Pocket FIT Elite | ? | 164 | FVK-GPU; MESH |
| 2025-07-21 | e4a2ccdb56 | ? (compiler E031.47.18.36) | Galaxy S25 Ultra | ? | 164 | FVK-GPU |
| 2026-01-30 | 4e394f1848 | ? | HONOR Magic V5 | ? | 165 | MESH table A |
| 2026-02-06 | 208ca19915 | ? | POCO F7 Ultra, Xiaomi 15 and others | ? | 165 | MESH table A |
| 2026-02-12 | 3967b80d3b | ? | Lenovo, ZTE, nubia, realme | ? | 165 | MESH table A |
| 2026-03-26 | **f61dec9117** | **512.800.64.7** | Galaxy S25 family; SM-F966U (log of 20 Aug 2026) | One UI 8.5, Android 16 | 165 | FVK-GPU; W12 |
| 2026-05-08 | a97e8c1cc4 | ? | HONOR AAK-AN00, OnePlus 13, OnePlus Ace 5 Pro | ? | 171 | MESH table A |
| 2026-06-11 | b8f3a6b392 | ? | OnePlus 13, 13s | ? | 165 | MESH table A |
| 2026-06-22 | **0603ba43d2** | **512.800.64.8** (`0x80320040`) | Fold 7 (SM-F966U, SM-F966U1), Galaxy S25, S25 Ultra | One UI 9, Android 17 (one S25 Ultra report says Android 16) | 171 | FVK-JUNE; W12; bevy #26691 |
| ? | ? | 512.800.72 (`0x80320048`) | AYN Odin 3 | ? | ? | MESH table B |
| 2026-10-12 | bb2281a779 | 512.891.14 (`0x8037b00e`) | loaded by apps (OnePlus 13 report) | – | 189, Vulkan 1.3.351 | FVK-GPU; MESH |

For comparison, the Adreno 840's driver 512.842.44 has `VK_QCOM_queue_perf_hint` (W12-12, repo).

### Limits

Every number here also holds for .64.7 (FVK-CMP-M: limits differ 0).

| Limit | .39 (owner's log) | .64.8 (FJ) | 891.14 (F891) |
|---|---|---|---|
| maxImageDimension2D / 3D / array layers | ? | 16,384 / 2,048 / 2,048 | same |
| maxTexelBufferElements | ? | 134,217,728 | same |
| maxUniformBufferRange | 65,536 B (L164) | 65,536 B | same |
| maxStorageBufferRange | ? | 2,147,483,647 B | same |
| maxPushConstantsSize | ? | 256 B | same |
| maxMemoryAllocationCount | 4,294,967,295 (L163) | 4,294,967,295 | same |
| Max single allocation | 1,024 MiB (L163) | ? | ? |
| maxSamplerAllocationCount | ? | 65,536 | same |
| maxBoundDescriptorSets | ? | 7 | same |
| maxPerStageDescriptor (samplers, buffers, images) | ? | 16,777,216 each (input attachments 8) | same |
| maxPerStageResources | ? | 50,331,648 | same |
| Dynamic uniform / storage buffers per set | ? | 32 / 16 | same |
| maxPushDescriptors | 32 (L164) | ? | ? |
| Vertex input attributes / bindings | 32 / 32 (L164) | 32 / 32 | same |
| maxTessellationGenerationLevel | ? | 64 | same |
| maxGeometryOutputVertices | ? | 1,024 | same |
| maxColorAttachments, dual-source attachments | ? | 8, 1 | same |
| maxComputeSharedMemorySize | ? | 32,768 B (32 KiB) | same |
| maxComputeWorkGroupInvocations / size per axis / count per axis | ? | 1,024 / 1,024 / 65,535 | same |
| maxDrawIndirectCount | ? | 4,294,967,295 | same |
| maxSamplerAnisotropy, maxViewports | ? | 16, 16 | same |
| Clip / cull distances | ? | 8 / 8 (8 combined) | same |
| Point size range, line width range | ? | 1–4,095, 1–127.5 | same |
| Framebuffer colour sample counts | ? | 7 (1, 2, 4 samples) | same |
| Storage image sample counts | ? | 1 | same |
| timestampPeriod | 52.08 ns (L241) | 52.0833 ns, 48 valid bits | same |
| minUniformBufferOffsetAlignment | 256 B (L164) | 256 B | same |
| minStorageBufferOffsetAlignment | 64 B (L164) | 64 B | **16 B** |
| nonCoherentAtomSize, buffer-image granularity | granularity 1 (L141) | 1, 1 | same |
| sparseAddressSpaceSize | 536,870,911 MiB (L141) | 562,949,953,421,311 B | **4,294,967,295 B** |
| discreteQueuePriorities | ? | 3 | **4** |

### Memory

| | .39 on the owner's Fold 7 (16 GB) | .64.8 on 12 GB phones (FJ) |
|---|---|---|
| Heaps | BN reports "image heap 15103 MiB", equal to MemTotal (L368) | heap 0: 10.85 GiB device local; heap 1: 4.00 GiB device local, used only by the protected type |
| Type BN uses for guest memory | type 6, flags `0xf`: device local, host visible, host coherent, host cached (L163) | type 6 has the same four properties; 9 types in all (claim 39) |
| Memory budget extension | none (L368) | none |
| Driver CPU maps | "the driver's CPU maps kept after vkUnmapMemory 0 of 0" (L301) | ? |

**Not from this driver.** The D3D12 probe's "video memory 11327 MB" and "local memory budget 4805 MB" (PROBE) came from Turnip Gen8 V30 through the Wrapper, so they say nothing about the stock driver.

### Formats (.64.8; .39 inferred the same, claim 17)

| Group | What the driver allows (FJ) |
|---|---|
| BC1–BC7 (16 formats) | sampled, linear filter, min-max filter, blit source, copies. Natively, with no BCn patch |
| ETC2 / EAC (10 formats) | sampled |
| ASTC LDR (28 formats, 4×4 to 12×12, UNORM and SRGB) | sampled, filtered. No HDR (SFLOAT) rows and no 3D ASTC in the table |
| Depth | D32_SFLOAT: depth attachment, sampled, linear filter, storage. D24_UNORM_S8_UINT: depth attachment, sampled, linear filter, no storage. D32_SFLOAT_S8_UINT: depth attachment, sampled, no linear filter |
| HDR colour | R16G16B16A16_SFLOAT, A2B10G10R10_UNORM, B10G11R11_UFLOAT: colour attachment, blending, storage. E5B9G9R9_UFLOAT: sampled and colour attachment, not storage |
| Three-channel | R32G32B32_SFLOAT: buffers only (texel buffer, vertex buffer, acceleration-structure vertices). R8G8B8_UNORM: nothing in optimal tiling (linear tiling only) |
| Storage | 54 formats usable as storage images. Image atomics on R32 UINT/SINT/SFLOAT, R64 UINT/SINT, R16G16 UINT/SINT, R32G32_SFLOAT, R32G32B32A32_SFLOAT |
| 891.14 extra (F891) | G10X6_B10X6R10X6_2PLANE_422_UNORM_3PACK16, G16_B16R16_2PLANE_420_UNORM (video formats) |

### The VK_QCOM extensions

The descriptions are from the Khronos appendices (Vulkan-Docs d4e43a0, 25 Nov 2026). The date after each name is the appendix's "Last Modified Date".

| Extension | What it does | On .39 | On .64.x | On 891.14 | Use for the owner's apps |
|---|---|---|---|---|---|
| render_pass_store_ops (2020-03-25) | a "store nothing" option for read-only attachments, saving tile writes | yes (L142) | yes | yes | only if an app's renderer uses it |
| render_pass_shader_resolve (2019-11-07) | "allows a shader resolve to replace fixed-function resolve" | yes | yes | yes | none found |
| render_pass_transform (2025-06-30) | the driver handles the screen's rotation inside the render pass, for apps that render pre-rotated | yes | yes | yes | relates to the "pre-rotated" swap chain BN gets (L183) |
| rotated_copy_commands (2023-12-13) | "adds an optional rotation transform to copy commands" | yes | yes | yes | none found |
| tile_properties (2022-07-11) | "query the tile properties" (tile sizes of a render pass) | yes | yes | yes | tuning only |
| filter_cubic_weights (2023-06-23) | lets cubic filtering pick its set of weights | yes | yes | yes | possible sharper upscaling; no app found using it |
| ycbcr_degamma (2023-07-31) | "sRGB degamma" for 8-bit YCbCr (video) images | yes | yes | yes | video only |
| fragment_density_map_offset (2024-06-17) | moves the high-detail area of a fragment density map (eye-tracked VR) | yes | yes | yes | none |
| multiview_per_view_viewports (2022-11-22) and per_view_render_areas (2023-01-10) | a separate viewport and render area per view (side-by-side VR) | yes | yes | yes | none |
| image_processing (2022-07-08), image_processing2 (2023-03-10) | shader instructions for weighted sampling, box filters and block matching (motion search) | yes | yes | yes | none found |
| image_processing3 (2026-05-08) | gather operations "used in popular image processing algorithms such as super resolution upscaling and contrast-adaptive sharpening" | no\* | no (FJ) | yes (F891) | a future upscaler could use it; nothing does today |
| tile_shading (2025-08-13) | tile shading. Also: "When this extension is in use, FlexRender is disabled and the GPU operates exclusively in TBDR wherever possible" | no\* | no | yes | none |
| tile_memory_heap (2025-05-05) | "a new memory heap which allows applications to allocate and manage tile memory" | no\* | no | yes | none |
| elapsed_timer_query (2026-05-08) | measures elapsed GPU time inside render passes, which timestamps cannot do on a tiler | no\* | no | yes | profiling only |
| queue_perf_hint (2026-02-26) | "hints for influencing the device's clock frequency" | **no** (L146) | no | no | what BN's clock floor wants; Adreno 840 only (W12-12) |
| cooperative_matrix_conversion (2026-01-28), shader_multiple_wait_queues (2026-05-04), data_graph_model (2025-06-24), filter_cubic_clamp (2023-08-02) | in the registry but on no Adreno 830 build seen | no | no (FJ) | no (F891) | – |

### What each project does about Qualcomm's driver, and whether it applies to .39

| Project (commit, date) | Workaround | Applies to .39? |
|---|---|---|
| Dolphin (44f6a703, 2 Dec 2026) | D24S8 instead of D32F ("32-bit depth clears are broken"); no reversed depth range; no primitive restart; slow cached readback flagged | yes: all versions (−1 to −1) |
| Dolphin | TEV colour-zero miscompile: zero from a constant table | yes: from `0x802bc000` (512.700) on, and the phone is `0x80320027` [inferred] |
| Dolphin | its own staging for image-to-buffer copies; no multithreaded shader precompilation on Android | yes |
| Dolphin | treats any Adreno as Qualcomm's driver | so the same workarounds run on Turnip too |
| PPSSPP (a21c3f3, 2 Dec 2026) | `SUBPASS_FEEDBACK_BROKEN` (no subpass self-dependency tricks); split frames over 1,000 steps (kernel memory per submit) | yes |
| PPSSPP | 5xx/6xx flags (multisample off, colour mask, uniform indexing, discard depth) | no: device ID and driver too new [inferred] |
| DXVK (736e80b, 2 Dec 2026) | `VK_EXT_multi_draw` off; tiler mode | yes (driver ID check) |
| VKD3D-Proton (55efc53, 2 Dec 2026) | no SSBO wrap assumption; layouts ignored; tiler barriers and suspend/resume; push descriptors for CBVs | yes |
| VKD3D-Proton | `adreno_7xx_extra_compat` debug flag | not automatic; for Adreno 7xx |
| Eden (mirror 33bd5c7, 2 Dec 2026) | scaled vertex formats emulated; descriptor aliasing marked broken; color_write_enable, shader_atomic_int64 (with `shaderInt64`), workgroup_memory_explicit_layout off; 32 vertex bindings | yes |
| Eden | shader fixes: position input, FP32 denormal flush, subgroup shuffle | yes |
| Eden | subgroup mask vector extract | no: only below 512.672 [inferred] |
| Eden | BCn patch | not needed: native BCn ("BLOB") [inferred] |
| DuckStation (db436e1, 2 Dec 2026) | dynamic rendering (and local read, interlock, maintenance5) off; push descriptors off | yes |
| DuckStation (`opengl_context.cpp` L60–74; `opengl_device.cpp` L371–383; `opengl_texture.cpp` L956–958) | OpenGL only. Framebuffer fetch off only below V@502. PBOs off on Qualcomm ("PBOs are also completely broken on mobile drivers"). Explicit flushes for texel buffers, because "Adreno reads stale texel buffer data from coherent persistent mappings" | GL path only. Framebuffer fetch stays on for V@0800; the other two apply |
| Vita3K (f9e401b, 2 Dec 2026) | GUI in its own render pass; BCn via libadrenotools | yes ("stock" = major ≥ 100) |
| Banana Native F7 (owner's log) | `DM_VK_GS_FILL`, `DM_VK_HOSTMEM_ARENA`, `DM_VK_PUSH_AFTER_SET` on; mesh through compute | yes, measured (L155, L158–160) |

**FVK's own checks disagree with Eden on two of these.** On .64.8, FVK's checks pass both colorWriteEnable and shaderBufferInt64Atomics (claim 57). Eden's switches may guard a case FVK does not test; no Eden commit message explaining them was read.

### Driver defects reported in 2026 on Samsung's newer builds

| Date | Device | Build | What breaks | What the developer did |
|---|---|---|---|---|
| 7 Oct 2026 | Adreno 830 phone (model not named) | .64.7 (f61dec9117) | null-pointer crash inside `vkCreateFramebuffer` (Skia Graphite on Dawn) | turned off multisampled-render-to-single-sampled |
| 4 Nov 2026 | Galaxy Z Fold 7 | .64.8 (0603ba43d2) | a compute shader with function-scope arrays indexed in loops gives all-zero results or loses the device (WebGPU) | rewrote the shader without function-scope arrays |
| 27 Nov 2026 | Galaxy S25 Ultra | .64.8 (0603ba43d2) | GPU hangs with GPU-written indirect draws (9 of 42 launches) | GPU preprocessing off on Adreno 800-series |

None of these was tested on .39. Whether .39 has them is unknown.

### The update path

| Route | Status for the Fold 7 | Source |
|---|---|---|
| A Play Store "GPU driver" app (Samsung GameDriver) | Only for S20 and Note 20 phones; last update 7 Dec 2020; nothing found for the Fold 7 or the Snapdragon 8 Elite | Play listing; Android Authority 2020 |
| Android's updatable driver (production or prerelease) | Works only if the firmware sets `ro.gfx.driver.0` or `.1` to a system driver package; the OEM must ship it | AOSP; Esper |
| Firmware (One UI 8.5, One UI 9) | The only route found that changes the system driver: .64.7 or .64.8. One-way | W12; claims 9, 11, 73 |
| Qualcomm direct | 2026 Adreno releases found are for Windows on Snapdragon X; nothing for phones | VideoCardz; windowsforum |
| App-loaded drivers (Turnip, Qualcomm 891.x through libadrenotools) | Per app, reversible, no system change; Android 17 loading is unsettled | MESH; claim 74 |
| ANGLE for OpenGL ES apps | Android can run a GL app on ANGLE (GL on Vulkan) per app through global settings; not checked on One UI | AOSP (claim 75) |

## What the Fold 7 can use

1. **Read what the phone has, once** (5 minutes, changes nothing). Over wireless debugging from the Chromebook:
   - `adb shell getprop ro.gfx.driver.0` and `adb shell getprop ro.gfx.driver.1`. Empty output means Android has no updatable GPU driver to switch to, so no developer setting can change the system driver [inferred from claim 68].
   - `adb shell settings get global updatable_driver_all_apps`. "null" or 0 is the default; 3 forces the system driver for every app (claim 68).
   - `adb shell pm list packages | grep -i -E "gamedriver|driver"`. This would show a Samsung driver package if one existed (the S20's was named `com.samsung.gamedriver.S11Adreno650`).
   - The firmware lines from `research/fps/06-memory-and-platform-stability.md`, section 6: `adb shell getprop ro.build.display.id`, `ro.build.version.release`, `ro.build.version.security_patch`, `ro.boot.bootloader`.
   - In Banana Native: the game page › Storage › Share log (as `research/STATE.md` describes), or Settings › Help › Readiness check (`research/objects/03-settings-profile.md` line 131). The log's readiness line gives the driver build, version and compiler (L47).

2. **GameNative:**
   - **GTA V Enhanced: keep Graphics Driver: Wrapper with Graphics Driver Version: Turnip Gen8 V30**, as in the passed probe. Do not switch to the phone's own driver for Enhanced. VKD3D-Proton would then reach only 11_1 by itself. With VKD3D Feature Level 12_0 it would claim tiled resources the driver lacks (claims 45–46), which is the "only claimed" row of `kit/wine/ENHANCED.md`.
   - **GTA V Legacy (DirectX 11 through DXVK):** the phone's own driver meets DXVK's hard requirements (claim 48), so it is a fair fallback if Turnip shows black screens. DXVK turns `multi_draw` off on it by itself.
   - `VKD3D_CONFIG=adreno_7xx_extra_compat` exists as a container variable for debugging VKD3D games on Adreno 7xx (claim 61). It is untested on an Adreno 830; use it only to isolate a rendering fault, never for speed.

3. **Dolphin (NFL Street):** nothing to set.
   - Dolphin applies its Qualcomm workarounds by itself (claim 50), including the TEV fix for drivers from 512.700 on.
   - It also turns off multithreaded shader precompilation on every Android Vulkan driver, so the first shader compile is single-threaded.
   - It applies the same Qualcomm workarounds when Turnip is loaded (claim 52).

4. **Banana Native:** nothing to change; keep the system driver.
   - On this driver it already turns on `DM_VK_GS_FILL`, `DM_VK_HOSTMEM_ARENA` and `DM_VK_PUSH_AFTER_SET`, and it draws mesh work through compute (L155, L158–160).
   - On the AYN Odin 3 (same chip, system driver 512.800.72), Qualcomm's driver ran Kokiri Forest at about 38 ms of GPU time against 46 ms on Turnip R3: "R3 is still about 20% behind Qualcomm's system driver" (MESH-15, measured-same-soc, 26 Nov 2026).
   - A GPU clock floor through `VK_QCOM_queue_perf_hint` is impossible on any Adreno 830 driver seen, including 891.14 (claims 19–20). The kernel route reports "highest clock only" (L147).

5. **Firmware:** do not update for the GPU's sake. One UI 8.5 or 9 adds presentation extensions and a newer shader compiler, not features (claims 14–17). It costs the pipeline cache and cannot be undone (claim 73). If the update happens anyway, re-run the readiness check and compare the driver line with L47 and L149–153.

6. **Optional: fill the public gap.**
   - FVK says: "Have a device that is not here, or a driver nobody has tested on it? Test it with the free FauxVkTest app ... A check takes about a minute" (Play Store `com.faux.vktest`).
   - A report from the phone would give .39's exact extension list, features and limits, and confirm claim 17.
   - It publishes the phone model and driver to a public database: the owner's call. Do it before any firmware update, or the build is gone.

7. **OpenGL ES apps, an experiment only, reversible, untested on One UI.** AOSP lets one app use ANGLE instead of Qualcomm's GL driver (claim 75):
   - turn it on: `adb shell settings put global angle_gl_driver_selection_pkgs <package>` and `adb shell settings put global angle_gl_driver_selection_values angle`;
   - undo: `adb shell settings delete global angle_gl_driver_selection_pkgs` and the same for `_values`.
   - Whether One UI ships ANGLE and whether it helps any of the owner's apps is unknown. None of the four projects needs it: GameNative, Banana Native and Dolphin's recommended backend use Vulkan.

## Contradictions with the repository

1. **`research/STATE.md`, "Stale statements fixed" (since 3 Dec in `research/STALE-FIXED.md`), the `kit/wine/ENHANCED.md` row.**
   - **It says:** "On the Fold 7's driver, tiled resources work and 12_0 is real (probe, 2 Dec)".
   - **What the probe measured.** It ran on Turnip Gen8 V30 through GameNative's Wrapper (`ENHANCED.md` line 51; the probe file's `WRAPPER_*` and `TU_DEBUG` environment). It did not run on the phone's own Qualcomm driver.
   - **The phone's own driver:**
     - does not offer sparse aliasing (L141: "aliased 0");
     - like every stock build, lacks shader resource residency and min-LOD (claim 35).
   - **So:** VKD3D-Proton 3.1 would give it no tiled resources and only 11_1 by itself (claims 45–46).
   - **The probe's own numbers agree** (claim 76): its "lanes 64-128" and its unforced tier 2 do not fit the phone's own driver (subgroups "64 (64-64)", "aliased 0").
   - **Suggested wording:** "On Turnip Gen8 V30 (GameNative's Wrapper), tiled resources work and 12_0 is real; the phone's own Qualcomm driver lacks sparse aliasing, so with it VKD3D-Proton stops at 11_1." `ENHANCED.md` line 54's "Tiled resources work on this driver" is right, but only with "this driver" read as Turnip.
   - *Corrected 5 Dec 2026 (chain-inbox GRD7, GRL5):* the probe creates a reserved buffer and texture and maps no tile, so for "tiled resources work" here read "tiled resources are created; binding them is untested".

2. **`research/01-windows-pc-games-on-galaxy-z-fold-7.md` line 330.**
   - **It says:** "If you get black screens or corruption, switch to the system (Qualcomm) driver."
   - **The problem.** For GTA V Enhanced (DirectX 12) that switch loses the real 12_0, which becomes only claimed (claims 45–46).
   - **For Legacy (DirectX 11)** the advice still holds (claim 48).
   - **Suggested caveat:** "not for DirectX 12 games that need feature level 12_0".

3. **`research/fps/notes/ocarina-adreno830-driver-mesh.md`, open question 6.**
   - **It asks:** "Which six extensions did Samsung's Android 17 build add over the Android 16 build (165 to 171)?"
   - **Answer:** `VK_EXT_present_mode_fifo_latest_ready`, `VK_EXT_present_timing`, `VK_KHR_present_id`, `VK_KHR_present_id2`, `VK_KHR_present_wait2` and `VK_KHR_swapchain_maintenance1`. These are presentation only. There is no other extension, core-feature, limit or format difference (claim 14).
   - **Also:** the same note's "Galaxy S25 and S25 Ultra phones on Android 17 carry the same build" holds. But one S25 Ultra report (bevy #26691, 27 Nov 2026) gives build 0603ba43d2 with "OS: Android 16" (claim 12). Either the June build also reached some Android 16 firmware, or that report is mislabelled. Not settled.

4. **The phone's driver features.** No contradiction found. The repository's statements agree with the evidence here:
   - the June build has no `VK_EXT_mesh_shader`, no working placed memory maps, no `VK_QCOM_queue_perf_hint` and no graphics pipeline libraries (MESH summary item 2; W12-2; `research/objects/03-settings-profile.md` line 131);
   - Vulkan 1.3.284 on every stock build (MESH-06).
   - This note adds the phone's own log as the measured-fold7 source for each on .39 (L144, L146, L154–156).

## Dead ends

- **gpuinfo.org.** `vulkan.gpuinfo.org`, `opengles.gpuinfo.org` and `opencl.gpuinfo.org`: robots.txt disallows all crawling ("Disallow: /"), so they were not read.
- **No public profile of the owner's build.** FVK has no report of build 4316f069ec, nor of any 512.800.39. GitHub search had found this build only in the two GLES logs above (W12).
- **Hosts the sandbox's network proxy refused** (CONNECT 403): `fauxvkdb.canonspike.com`, `git.eden-emu.dev`, `git.citron-emu.org` and `android.googlesource.com`. They were not retried there.
  - FVK was read through the research tool.
  - Eden was read through its GitHub mirror `eden-emulator/mirror`.
  - Citron's source was not read.
- **The AOSP Vulkan loader (frameworks/native) was not readable.** Raw GitHub mirror paths returned HTTP 404 for both `main` and `master`. So whether Android's loader, rather than Qualcomm's driver, supplies the six presentation extensions could not be checked.
- **Other unreadable pages:**
  - `source.android.com/docs/core/graphics/updatable-drivers` returned 404.
  - Khronos' conformant-products pages for Vulkan and OpenCL (dated 2 Dec 2026) show only vendor, date, API and submission number in their text. No submission could be tied to the SM8750 or to 512.800.39. The Vulkan list does show Qualcomm Vulkan 1.4 submissions (for example 2026-11-04, number 1006), but not for which chip or driver.
  - The GitHub REST API for issues is refused for this session. The issue pages were read through the research tool instead (azahar #1559, bevy #26691, skia #4148, orbis #23, whisper.cpp #3708).
- **Searches that found nothing:**
  - No OpenGL ES extension list for any 512.800.x build, and no OpenCL string for .39.
  - Searching for One UI 8.5 or 9 GPU regressions on the Adreno 830 found nothing about the stock driver. It found only the three developer reports above and XDA's Fold 5 report.

## Open questions

1. **What exactly is in 512.800.39?** Its full extension list, its features and its limits. Only a report from the phone settles claim 17's inference (163 extensions, the same features, limits and formats): FauxVkTest, or a Vulkan info tool.
2. **Who supplies the six presentation extensions: Qualcomm's driver, or Android 17's Vulkan loader?** Two things point different ways:
   - a97e8c1cc4 (May 2026, HONOR and OnePlus) also reports 171 extensions;
   - bevy #26691 gives the June build on Android 16.
   If Android's loader supplies them, they are not a driver change at all.
3. **ASTC HDR on the stock driver:** the Vulkan 1.3 feature is "yes", but FVK's format table lists no ASTC SFLOAT format. Is that a table gap or a driver gap?
4. **Does One UI 8.0 set `ro.gfx.driver.0` or ship system ANGLE?** The adb checks under "What the Fold 7 can use" (items 1 and 7) answer it.
5. **Does GTA V Enhanced use tiled resources at all?** That decides how much the stock driver's missing sparse aliasing matters (`kit/wine/ENHANCED.md` stop rules).
6. **The OpenCL and OpenGL ES details of .39:** the OpenCL version string and the GLES extension list.
7. **Do Eden's two "broken" flags still hold on .39?** These are colour-write-enable and 64-bit buffer atomics. FVK's checks pass on .64.8 (claim 57).
8. **Does .39 have the 2026 defects?** The indirect-draw GPU hang (bevy #26691) and the compute miscompile (orbis #23) were seen on .64.8, the framebuffer crash (skia #4148) on .64.7.
9. **What is FVK's failing check `core.copy_wide_row_length`, and does it matter to any of the owner's apps?** It fails on every stock build and on most custom drivers (claim 36). FVK's pages give no description of it.

## Sources

**Repository files** (read 3 Dec 2026):
- **LOG:** `research/12-fold7-heat-fix/logs/2026-12-01-233021-fold7-oot-banana-f7.log`. The owner's Fold 7, 1 Dec 2026.
- **PROBE:** `kit/wine/results/2026-12-02-d3d12-probe-1.txt`, 2 Dec 2026. **ENHANCED:** `kit/wine/ENHANCED.md` (device result of 2 Dec 2026, line 51).
- **W12:** `research/12-fold7-heat-fix/evidence/W12-firmware-and-driver-state-of-the-sm-f966u1.md`, 2 Dec 2026. It quotes gen1recomp #1612 and #3165, plezy #226, LiteRT #10192 and DroidDeck #1282.
- **MESH:** `research/fps/notes/ocarina-adreno830-driver-mesh.md`, 2 Dec 2026, with table A (stock builds), table B (Odin 3 `0x80320048`) and summary item 8.
- **STATE:** `research/STATE.md` (last updated 2 Dec 2026).
- `research/fps/06-memory-and-platform-stability.md`, section 6.
- `research/01-windows-pc-games-on-galaxy-z-fold-7.md`, line 330.
- `research/objects/03-settings-profile.md`, line 131.

**FauxVkDB** (all read 3 Dec 2026):
- **FVK-GPU:** https://fauxvkdb.canonspike.com/gpu/5143-44050001. Newest report listed 29 Nov 2026.
- **FVK-JUNE:** https://fauxvkdb.canonspike.com/gpu/5143-44050001/d2a62324160c6858. The 2026-06-22 build 0603ba43d2: 11 reports, newest 29 Nov 2026.
- **Compare pages, June build against:**
  - **FVK-CMP-M**, March 2026 f61dec9117: https://fauxvkdb.canonspike.com/compare/5143-44050001/d2a62324160c6858/25a6e9976b97b1ba
  - **FVK-CMP-J25**, July 2025 e4a2ccdb56: https://fauxvkdb.canonspike.com/compare/5143-44050001/d2a62324160c6858/947a33f9aa0ef065
  - **FVK-CMP-M25**, May 2025 0fd63a2c96: https://fauxvkdb.canonspike.com/compare/5143-44050001/d2a62324160c6858/5099eb246603e3b6
  - **FVK-CMP-891**, v891.14 bb2281a779: https://fauxvkdb.canonspike.com/compare/5143-44050001/d2a62324160c6858/331feb137e558fbf
- FauxVkTest app: https://play.google.com/store/apps/details?id=com.faux.vktest, as linked from FVK-GPU.

**Source code**, read from git checkouts in this session (commit dates in UTC):
- Dolphin, https://github.com/dolphin-emu/dolphin, commit 44f6a703 (2 Dec 2026, 23:31):
  - `Source/Core/VideoCommon/DriverDetails.cpp` and `.h`;
  - `Source/Core/VideoBackends/Vulkan/VulkanContext.cpp`.
- PPSSPP, https://github.com/hrydgard/ppsspp, a21c3f3 (2 Dec 2026): `Common/GPU/Vulkan/thin3d_vulkan.cpp`, `VulkanRenderManager.cpp`.
- Eden (GitHub mirror), https://github.com/eden-emulator/mirror, 33bd5c7 (2 Dec 2026):
  - `src/video_core/vulkan_common/vulkan_device.cpp`;
  - `src/video_core/renderer_vulkan/vk_pipeline_cache.cpp`.
- DuckStation, https://github.com/stenzek/duckstation, db436e1 (2 Dec 2026, 14:35): `src/util/vulkan_device.cpp`, `opengl_context.cpp`, `opengl_device.cpp`, `opengl_texture.cpp`.
- Vita3K, https://github.com/Vita3K/Vita3K, f9e401b (2 Dec 2026, 23:28): `vita3k/renderer/src/vulkan/screen_renderer.cpp`, `renderer.cpp`.
- DXVK, https://github.com/doitsujin/dxvk, 736e80b (2 Dec 2026): `src/dxvk/dxvk_device_info.cpp`, `src/dxvk/dxvk_device.cpp`.
- VKD3D-Proton, https://github.com/HansKristian-Work/vkd3d-proton:
  - HEAD 55efc53 (2 Dec 2026): `libs/vkd3d/device_workarounds.c`, `resource.c`, `state.c`, `include/private/config_flag_decl.h`;
  - tag v3.1 (4522cc1, 28 Oct 2026): `libs/vkd3d/device.c`.
- libadrenotools, https://raw.githubusercontent.com/bylaws/libadrenotools/master/src/bcenabler.cpp. Read 3 Dec 2026; the file is dated "Copyright © 2021".
- Khronos Vulkan-Docs, https://github.com/KhronosGroup/Vulkan-Docs, d4e43a0 (25 Nov 2026): `appendices/VK_QCOM_*.adoc`, `xml/vk.xml`.
- AOSP frameworks/base (mirror), https://github.com/aosp-mirror/platform_frameworks_base, 1cdfff55 (26 Mar 2025): `core/java/android/os/GraphicsEnvironment.java`, `core/java/android/provider/Settings.java`.

**Issue reports** (the date given is the issue's own date):
- azahar #1559, https://github.com/azahar-emu/azahar/issues/1559. 31 Dec 2025.
- bevy #26691, https://github.com/bevyengine/bevy/issues/26691. 27 Nov 2026.
- skia #4148 (react-native-skia), https://github.com/wcandillon/react-native-skia/issues/4148. 7 Oct 2026.
- orbis #23, https://github.com/sargunv/orbis/issues/23. 4 Nov 2026.
- whisper.cpp #3708, https://github.com/ggml-org/whisper.cpp/issues/3708. 15 Mar 2026.
- plezy #226, https://github.com/edde746/plezy/issues/226. 10 Jan 2026; via W12.
- gen1recomp #1612 and #3165, https://github.com/bryanthaboi/gen1recomp/issues/1612 and /3165. 20 Aug 2026 and 28 Nov 2026; via W12.
- LiteRT #10192, https://github.com/google-ai-edge/LiteRT/issues/10192. 23 Sep 2026; via W12.

**Articles and listings:**
- XDA, "I tried playing PC games on my phone ...", https://www.xda-developers.com/tried-playing-pc-games-only-thing-worked-was-community-rebuild-controversial-app/. 28 May 2026.
- Esper, "Why You Can't Update Android's GPU Drivers Like on Your PC", https://www.esper.io/blog/android-dessert-bites-14-gpu-driver-updates-3819534. 18 Dec 2024.
- Android Authority, "The first phones to get GPU driver updates via app store (Update: OPPO as well)", https://www.androidauthority.com/gpu-driver-updates-phones-1096423/. Written 24 Mar 2020, updated 28 Jul 2020; read as an archive copy of 8 Aug 2026. It quotes Qualcomm's OnQ post of 23 Mar 2020: https://www.qualcomm.com/news/onq/2020/03/23/gaming-snapdragon-now-faster-google-and-updateable-gpu-drivers
- Android Police, Qualcomm Play Store drivers, https://www.androidpolice.com/2019/12/04/qualcomm-will-start-updating-graphics-drivers-on-the-play-store-snapdragon-865-first-to-benefit/. 4 Dec 2019.
- Samsung GameDriver - Adreno (S20/N20), https://play.google.com/store/apps/details?id=com.samsung.gamedriver.S11Adreno650. The listing says "Updated on Dec 7, 2020"; read in this session.
- VideoCardz, Adreno driver 2026.08.2 for Snapdragon X and X2, https://videocardz.com/newz/qualcomm-adreno-gpu-driver-2026-08-2-improves-27-games-on-snapdragon-x-and-x2. 5 Sep 2026.
- windowsforum, "Qualcomm Reportedly Develops Adreno Drivers for Translated PC Games", https://windowsforum.com/news/qualcomm-reportedly-develops-adreno-drivers-for-translated-pc-games.445912/. 24 Sep 2026.
- Khronos conformant products, Vulkan and OpenCL, https://www.khronos.org/conformance/adopters/conformant-products/vulkan and /opencl. Page dated 2 Dec 2026; not conclusive (Dead ends).
