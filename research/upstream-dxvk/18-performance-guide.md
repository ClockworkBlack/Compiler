# DXVK 18: performance, for players and for developers

> Compiled on 2 December 2026 from chapters 04–12 (code-level facts), the wiki's Developer-guidelines page (which targets DXVK 2.6 and later), `dxvk.conf` and release notes. Advice for players is **[inferred]** from those facts unless labelled; the developer list is a paraphrase of the guidelines **[doc]**.

## The short version

- **Where DXVK spends CPU:** the game's thread (D3D validation, state tracking, chunk recording), the `dxvk-cs` thread (Vulkan recording, barriers, descriptors), shader workers (compiles), and smaller threads for submission, descriptors and presentation **[doc]** (chapter 04).
- **Where it spends GPU:** what the game asks for, plus barriers DXVK must insert, render-pass splits, a present blit each frame, and occasionally implicit resolves or format conversions **[doc]**.
- **Stutter** comes from late pipeline compiles; GPL removes most, games that create shaders late still hitch (chapter 07) **[doc]**.
- **The knobs that matter most for players:** a frame cap (`dxvk.maxFrameRate` or an external limiter), VSync and latency (`dxgi.syncInterval`, `dxgi.maxFrameLatency`), compiler threads, and on weak GPUs the quality overrides (anisotropy, LOD bias, tessellation cap) **[inferred]**.

## 1. For players and tuners

| Symptom | First things to check | Knobs |
|---|---|---|
| Hitches the first time effects appear | `DXVK_HUD=compiler` lights up | Let shaders compile in menus; keep the driver's shader cache; a GPL-async fork if acceptable (chapter 19) |
| Low FPS with one core at 100% | HUD `cs`, `drawcalls`; game thread vs `dxvk-cs` | Nothing in DXVK makes a CPU-bound game's thread faster; lower draw-call-heavy settings (view distance, crowds) |
| Uneven pacing | `frametimes`, log limiter lines | A cap at a divisor of the refresh rate; `dxvk.maxFrameRate`; VSync on with `maxFrameLatency=1` for lower latency |
| Game runs too fast / physics break | Unlimited FPS in fullscreen | Negative cap (`-60`) or the game's own cap; many profiles already do this |
| VRAM-limited desktop GPU | `memory` allocated near budget | Lower texture settings; DXVK evicts but cannot guarantee residency |
| GPU-bound on a weak GPU | `gpuload` near 100% | `d3d11.maxTessFactor`, `samplerAnisotropy=0`, lower resolution; MSAA off |

Guidance specific to DXVK's internals **[inferred]**:

- **Don't raise `dxvk.numCompilerThreads` blindly.** By default it already uses up to all cores; on phones and handhelds more parallel compiling means heat and competition with `dxvk-cs`.
- **`d3d11.relaxedBarriers` can help GPU-bound games** that use UAVs heavily, but it is a correctness gamble; profiles enable it only for games where it was verified.
- **`dxvk.tilerMode`** should be left on Auto; forcing it on a desktop GPU changes submission and memory behaviour that desktop drivers don't benefit from.
- **Descriptor model overrides** (`enableDescriptorHeap/Buffer = True`) can raise CPU-bound performance on drivers outside the allow-lists but have known GPU-side or stability costs there.

## 2. For developers and porters (paraphrasing the guidelines)

**Shaders** **[doc]**:

- Create every shader used in gameplay during loading screens or menus; DXVK compiles libraries in the background. On-demand creation right before a draw stutters more than on native drivers.
- One thread calling `Create*Shader` is enough; DXVK's workers do the heavy part.
- Prefer structured buffers to typed buffer views when no format conversion is needed.
- Prefer compute shaders to full-screen triangles for post-processing (lets independent work overlap).
- Avoid stream output (supported but much slower than compute), dynamic class linkage (slow), and huge unrolled loops.

**Resources** **[doc]**:

- Initialise read-only resources through `D3D11_SUBRESOURCE_DATA` at creation (no redundant clear; can use the transfer queue).
- Respect `QueryVideoMemoryInfo` budgets; using more video memory than a discrete GPU has can cost a lot of performance.
- Use strongly typed formats for render targets and other high-bandwidth images; typeless with UAV usage can be slower.
- For partial texture updates, power-of-two sized regions at aligned offsets synchronise least (Morton-code tracking, chapter 04).
- Constant buffers: `*SetConstantBuffers1` with sub-ranges of a large buffer is "by far the fastest path"; discard rarely and write a lot per discard, or use `NO_OVERWRITE` between draws.
- Suballocate index/vertex buffers and use base vertex / start index instead of rebinding.
- Dynamic resources: write whole cache lines; **never read** resources created without `CPU_ACCESS_READ`; avoid large dynamic textures with bind flags; avoid mapping DEFAULT textures; use STAGING for read-back; avoid `R32G32B32` textures; avoid `MAP_WRITE` on staging resources the GPU is still using.
- Call `Flush` after writing staging resources to be read back or after issuing queries, at most 2–3 times per frame.

**Commands and state** **[doc]**:

- Clear or `DiscardView` targets right after binding them for the first time in a frame (clear immediately after `OMSetRenderTargets`).
- Resolve MSAA right after the render pass and discard what you no longer need: on tilers this can avoid writing tiles to memory.
- Use `GenerateMips` when linear filtering suffices.
- Keep a constant stride between consecutive indirect draws so DXVK can merge them.
- Batch draws by shaders and state; pipeline swaps come from shader, input layout, topology, blend/depth-stencil object, and depth-bias enable changes; avoid wireframe (forces draw-time compiles).

**Deferred contexts** **[doc]**: use them only if the render thread is the bottleneck; a few dozen command lists per frame with 50–100+ draws each; start executing early; release command lists right after execution; pass `RestoreContextState = FALSE`; query `D3D11_FEATURE_THREADING` instead of assuming per vendor.

**Swap chains** **[doc]**: use waitable swap chains for pacing; frame statistics differ between platforms.

**Vendor extensions** **[doc]**: avoid relying on NVAPI/AGS; only NVAPI works reliably in Proton, AGS must not be statically linked, nothing works on Windows-with-DXVK or on non-AMD/NVIDIA (e.g. ARM) GPUs; handle load and call failures gracefully.

**UAV overlap** **[doc]**: bind only the exact buffer range a dispatch writes; same-operation unused-result atomics and identical constant writes avoid barriers; otherwise use DXVK's `ID3D11VkExtContext::SetBarrierControl` (chapter 04).

## 3. Costs DXVK adds that native drivers don't

| Cost | Why | Mitigation |
|---|---|---|
| Present blit | DXVK renders to its own back buffer and blits into the swapchain image (scaling, colour conversion, HUD, cursor) **[doc]** | None; cheap on desktop, a full-screen pass on phones **[inferred]** |
| Barriers | D3D11 hazards must be found and expressed explicitly **[doc]** | Exact UAV ranges, aligned copies, unified image layouts on newer drivers |
| Render-pass splits | Copies/clears/queries between draws to the same targets end the pass **[doc]** | Hoisting into init buffers; tiler-mode heuristics |
| Late pipeline compiles | No pipeline objects in D3D11 **[doc]** | GPL, background optimisation |
| Front-end translation | Every D3D call becomes a CS closure **[doc]** | Lazy binding, deduplicated state objects, discard renaming |
| Address space (32-bit) | All of the above inside 4 GiB **[doc]** | Smaller host-visible chunks, pipeline lifetime tracking, unmappable texture memory, throttling |

## 4. Upstream's own expectations by version

- **2.0:** GPL removes most stutter on drivers with the feature; heavy CPU load during loading is expected **[doc]**.
- **2.5:** the memory rewrite lowers peak memory, but its throttling costs CPU-bound speed in a number of games **[doc]**.
- **2.7:** descriptor buffers raise CPU-bound performance on newer AMD/NVIDIA, small GPU-bound cost **[doc]**.
- **3.0:** apart from edge cases, the new compiler is **not** expected to raise overall performance; descriptor heaps keep CPU gains and reduce NVIDIA's GPU penalty; unified layouts reduce GPU synchronisation **[doc]**.
- **3.1–3.2:** tiler render-area trimming, better eviction, present timing for pacing **[doc]**.
