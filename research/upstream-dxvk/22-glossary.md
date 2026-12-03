# DXVK 22: glossary

Plain-word meanings as used in this folder. "Chapter" points to where a term is explained in full.

| Term | Meaning |
|---|---|
| **ARM64EC** | Windows' ABI that lets native ARM64 code and emulated x64 code share one process. Wine on ARM uses it, so Wine's own DLLs run natively while the game is emulated (chapters 15, 20) |
| **ARM64X** | A DLL holding both ARM64EC and plain ARM64 code, loadable by either kind of process. Upstream DXVK builds these in CI since 17 Sep 2026 |
| **Async (gplasync)** | A fork patch that draws without a pipeline that is still compiling, skipping the draw for a moment instead of stalling. Not in upstream (chapter 19) |
| **BC formats (BCn)** | Windows' block-compressed texture formats (BC1–BC7). DXVK requires the driver to support them; GameNative's wrapper can emulate them |
| **Binding model** | How DXVK hands resources to shaders: legacy descriptor sets, descriptor buffers (2.7, deprecated) or descriptor heaps (3.0). The log says which (chapter 08) |
| **CS chunk, CS thread** | DXVK records the game's calls into 16 KiB chunks ("command stream"); the `dxvk-cs` thread replays them into Vulkan (chapter 04) |
| **D8VK, D9VK** | The projects that brought D3D8 (2.4) and D3D9 (1.5) into DXVK |
| **Descriptor** | A small record that points a shader at a buffer, texture or sampler |
| **Descriptor heap** | `VK_EXT_descriptor_heap` (2026): descriptors live in plain GPU memory, as in D3D12. DXVK 3.0+ uses it on an allow-list of drivers; not on the Fold 7 |
| **dxbc-spirv** | Philip Rebohle's shader compiler: DXBC and D3D9 bytecode → an internal IR → SPIR-V. Used by DXVK 3.x and vkd3d-proton 3.x (chapter 06) |
| **DXBC** | The bytecode of D3D10/11 shaders (Shader Model 4–5.x) |
| **DXGI** | The Windows layer under D3D10/11/12 for adapters, outputs and swap chains; DXVK has its own (chapter 11) |
| **DXIL** | D3D12's newer shader bytecode (Shader Model 6); vkd3d-proton's job, not DXVK's |
| **DXSO** | DXVK's former D3D9 shader compiler, removed in 3.0 |
| **DXVK Native** | DXVK built as Linux libraries for ports, without Wine (chapter 15) |
| **Dynamic rendering** | Vulkan 1.3's way of rendering without render-pass objects; DXVK uses only this |
| **Fast-link** | Joining precompiled pipeline libraries into a usable pipeline at draw time, in microseconds (chapter 07) |
| **Feature level** | The D3D capability tier a device reports (10_0 … 12_1); the Fold 7 reaches 12_0 in D3D12. *Corrected 3 Dec 2026 ([the Adreno 830 report](../adreno-830/README.md), sections 3.1 and 4.1):* on Turnip Gen8 V30 behind GameNative's Wrapper; with the phone's own Qualcomm driver it would most likely stop at 11_1, for want of sparse aliasing **[inferred]** |
| **FIFO, MAILBOX, IMMEDIATE** | Vulkan present modes: wait for vblank (VSync on), replace the queued frame, or show at once with tearing |
| **Frame latency** | How many frames the CPU may run ahead of the GPU; DXGI's default is 3 |
| **GMEM** | Adreno's on-chip tile memory (12 MiB on the A830) used for tiled rendering |
| **GPL** | Graphics pipeline libraries (`VK_EXT_graphics_pipeline_library`): compile shaders when the game creates them, link later. DXVK's main stutter fix since 2.0 (chapter 07) |
| **HUD** | DXVK's on-screen overlay, `DXVK_HUD` (chapter 17) |
| **IR** | Intermediate representation: dxbc-spirv's internal SSA form between bytecode and SPIR-V |
| **KGSL** | Qualcomm's kernel GPU driver on Android; Turnip talks to it on phones |
| **LRZ** | Adreno's low-resolution depth buffer that rejects hidden geometry early; GameNative turns it off for "gen8" Turnip builds |
| **Map / discard / rename** | Writing to a resource from the CPU. `WRITE_DISCARD` gives the game fresh memory (renaming) so the GPU's copy stays untouched (chapters 05, 10) |
| **Present timing** | `VK_EXT_present_timing`: ask the display system to show a frame at a set time. DXVK 3.2 uses it for pacing where available; not on the Fold 7 |
| **Present wait** | `VK_KHR_present_wait`: wait until a frame is on screen; DXVK uses it with VSync on |
| **Proton** | Valve's Wine distribution for Steam; ships DXVK and vkd3d-proton |
| **Push constants / push data** | A small block of shader data set directly in the command buffer; DXVK needs at least 256 bytes |
| **Reflex** | NVIDIA's latency-reduction API; DXVK implements its D3D interface over `VK_NV_low_latency2` |
| **Render pass** | A stretch of rendering into one set of targets. On tiled GPUs, splitting it costs memory traffic |
| **SPIR-V** | Vulkan's shader bytecode, compiled again by the driver |
| **SRV, UAV, RTV, DSV** | D3D views: shader-readable, shader-writable, render target, depth-stencil |
| **State cache** | DXVK's old file of pipeline states (`.dxvk-cache`), 0.80 to 2.6; removed in 2.7 |
| **Shader cache (3.0)** | DXVK's on-disk cache of translated shaders, `DXVK_SHADER_CACHE` (chapter 06) |
| **Sparse / tiled resources** | D3D resources whose memory is bound in 64 KiB pages; unrelated to tiled rendering |
| **Swap chain** | The set of images a game renders into and presents |
| **Sysmem rendering** | Adreno rendering straight to memory instead of through GMEM tiles (`TU_DEBUG=sysmem`) |
| **Tiler, tiler mode** | A GPU that renders screen tiles in on-chip memory (Adreno, Mali, Apple). DXVK's tiler mode keeps render passes intact for them (chapters 04, 20) |
| **Timeline semaphore** | A Vulkan counter both CPU and GPU can wait on. Since 2.5 DXVK tracks all submissions with them; only the swap chain still uses binary semaphores |
| **Turnip** | Mesa's open-source Vulkan driver for Adreno; on the Fold 7 it is loaded per app |
| **Ubershader** | One large shader that handles many cases through branches; DXVK 3.0 uses them for D3D9 fixed function |
| **UMA** | Unified memory: CPU and GPU share RAM, as on phones; DXVK then reports one heap twice and enforces no budget |
| **vkd3d-proton** | D3D12 on Vulkan, the sister project; uses DXVK's DXGI |
| **WCP** | Winlator's component package format (`.wcp`) used to install DXVK, VKD3D, FEX and drivers in Winlator-style apps and GameNative |
| **Wine, winevulkan** | The Windows API layer on Linux and Android; winevulkan forwards Vulkan calls from Windows DLLs to the native driver |
| **WSI** | Window-system integration: the Vulkan surface and swap-chain layer (X11, Wayland, Win32, Android) |
| **Wrapper (GameNative)** | GameNative's Vulkan layer in front of the real driver; sets the reported Vulkan version and can emulate BC formats |
