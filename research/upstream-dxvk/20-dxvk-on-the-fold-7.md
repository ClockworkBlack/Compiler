# DXVK 20: DXVK on the Fold 7

> *Corrected 3 Dec 2026:* 23 statements below were overturned by later work; each is marked where it stands.

> Compiled on 2 December 2026 from DXVK `master` at `736e80b` (and the `v2.4.1` tag), the owner's DirectX 12 probe ([`kit/wine/results/2026-12-02-d3d12-probe-1.txt`](../../kit/wine/results/2026-12-02-d3d12-probe-1.txt)), GameNative's `manifest.json` on `master` (read 2 December), the Adreno 830 extension lists that the Turnip research collected from FauxVkDB, the gplasync, Sarek and WCP-hub pages, and this repository's FPS notes. Labels as in the repository. Upstream DXVK does not support Android or mobile drivers at all, so everything on the phone side is community territory.

## The short version

- **What runs today:** for an Adreno 83x, GameNative sets **DXVK 2.4.1-gplasync** (async on) over **Turnip Gen8 V30** through its **Wrapper** driver ([FPS 04](../fps/04-gta-v-in-gamenative.md)) **[doc]**. DXVK's own DXGI already ran on the phone: the DirectX 12 probe loaded a native `dxgi.dll` (DXVK's, by elimination) that reported the Adreno 830 with 11,327 MB **[F7]**. *Corrected 3 Dec 2026 (GameNative v1.4.1, `14c5905`, `XServerScreen.kt` lines 6522–6547, read 3 Dec 2026; chain D15.40, D15.41, D14.15):* DXVK's by GameNative's code, not by elimination **[doc]**: with DX Wrapper VKD3D, GameNative unpacks `dxgi.dll` from the `.tzst` of the container's DXVK version, never from a `.wcp`. That is most likely the default 2.4.1-gplasync, an x86-64 build **[inferred]**.
- **What DXVK decides on this phone,** read from its code: tiler mode **on** with either Adreno driver; **legacy descriptor sets** with either (no descriptor heaps or buffers); graphics pipeline libraries **only with Turnip**, because Qualcomm's Android drivers do not list the extension **[doc]** + **[8E]** + **[F7-other: another owner's SM-F966U]**; multi-draw forced **off** and constant-array lowering **on** only with Qualcomm's own driver **[doc]**. *Corrected 3 Dec 2026 (section 2 below; [the Adreno 830 report](../adreno-830/README.md), section 3.1):* the pipeline-library reason holds for Samsung's builds, not for every Qualcomm Android driver. Neither Samsung build lists the extension, and the phone's own 512.800.39 has no pipeline library (its 1 Dec log **[F7]**); the extracted Qualcomm 891.14, loaded as a custom driver, lists it **[8E]**.
- **Frame pacing:** with the game's VSync off (the project's decision) DXVK neither waits for presents nor uses present timing; its limiter, if set, just sleeps. DXVK 3.2's present timing cannot work under GameNative's display path as far as anything shows **[doc]** + **[inferred]**.
- **The cap stays GameNative's FPS limiter at 30** ([STATE](../STATE.md)). If DXVK's own limiter is ever wanted: the container's DXVK frame-rate field only works up to DXVK 2.x; for any version, add `DXVK_CONFIG=dxgi.maxFrameRate=30` under Environment Variables **[doc]**. *Corrected 3 Dec 2026 ([the Adreno 830 report](../adreno-830/README.md), section 4.2):* the field works with no DXVK version, 2.x included: GameNative removes `DXVK_FRAME_RATE` and `VKD3D_FRAME_RATE` before launch, the container's own included. `DXVK_CONFIG` is the one way to DXVK's limiter. *Corrected 3 Dec 2026 (chain D17.8; GameNative's `GraphicsTab.kt` at v1.4.1, `14c5905`, and at `f674209`):* there is no such field to set: the container tabs have no DXVK frame-rate field at all. *Corrected 3 Dec 2026 (GameNative v1.4.1, `14c5905`, `DXVKHelper.java` lines 11 and 40–42, `EnvironmentTab.kt` lines 84–96 and 105–181, `strings.xml` lines 926–928 and 1892, read 3 Dec 2026; chain D17.42, S14.3):* the only `framerate` is a key of the DX Wrapper config, which defaults to 0 and no screen sets. And the tab has no "Environment Variables" heading: in the game's menu › **Edit container** › **Environment**, tap **+** and fill in **Name** `DXVK_CONFIG` and **Value** `dxgi.maxFrameRate=30`.
- **Keep 2.4.1-gplasync as the baseline for GTA V.** DXVK 2.5 moved all GPU synchronisation to timeline semaphores, which is the most likely reason a community hub warns that 2.5 and later can be slower on Turnip; Turnip's KGSL sync rework is still a draft **[doc]** + **[inferred]**. Newer versions bring real tiler work (2.6–3.1) and less memory (3.0), so they are A/B items, one at a time.
- **ARM64EC/ARM64X DXVK** exists upstream (ARM64X CI builds since 17 Sep 2026) but GameNative's manifest offers none, and the one measurement found an ARM64EC build about 4% slower in GTA V on an 8 Gen 2 **[doc]** + **[other]**. *Corrected 3 Dec 2026 ([GameNative pull request #2343](https://github.com/utkarshdalal/GameNative/pull/2343), comment "ARM64EC vs x64 DXVK 3.1.1: RP6, Dave the Diver, power control off", 4 Nov 2026, read 3 Dec 2026; chain D14.44):* there are two measurements, and neither shows a gain. Besides GTA V on the AYN Thor, in a GPU-bound Unity game (Dave the Diver) on a Retroid Pocket 6 (Adreno 740) ARM64EC DXVK 3.1.1 ran 46.3 fps against 47.2 for the x86-64 build; only DXVK's command-stream thread did less work (16 % fewer cycles) **[other]**.
- **To see what DXVK decided,** run once with `DXVK_LOG_LEVEL=info` (F7 Wine otherwise sets `warn`) and read the lines in section 9 **[doc]**.

## 1. What is running now

| Piece | Value | Source |
|---|---|---|
| DX wrapper for Legacy (D3D11) | DXVK **2.4.1-gplasync**, with `DXVK_ASYNC=1` and `DXVK_GPLASYNCCACHE=1` | GameNative source, [FPS notes](../fps/notes/gtav-translation-stack.md) claim translation-stack-18 **[doc]** |
| DX wrapper for Enhanced (D3D12) | VKD3D 2.14.1 by default; the repository's plan uses **VKD3D 3.1** with DXVK's DXGI | [ENHANCED.md](../../kit/wine/ENHANCED.md) **[doc]** |
| Graphics driver | **Wrapper**, version **Turnip Gen8 V30** (a 1 May 2026 build) | GameNative source, FPS 04 **[doc]**; the probe ran on it **[F7]**. *Corrected 3 Dec 2026 (chain D8.27):* the probe ran on the set-up as recorded (**[F7]** for the run). Its file names no driver: `TU_DEBUG=noconform,nolrz`, which GameNative sets for a driver whose name has "gen8", is the only mark of one |
| Vulkan version the Wrapper reports | `WRAPPER_VK_VERSION=1.3.284` | probe **[F7]**; DXVK only needs 1.3 (chapter 03) **[doc]** |
| Wine | Proton 11.0-2 ARM64EC (rebuild 13), or F7 Wine 7014 | FPS 04, [kit/wine](../../kit/wine/README.md) **[doc]** |
| Display server | Gamescope for new containers | FPS 04 **[doc]** |
| Present mode at the driver | `MESA_VK_WSI_PRESENT_MODE=mailbox` and a driver config `presentMode=mailbox`. *Corrected 3 Dec 2026 ([the Adreno 830 report](../adreno-830/README.md), section 3.4):* not under Gamescope (the row above): GameNative then removes `MESA_VK_WSI_PRESENT_MODE` and `WRAPPER_MAX_IMAGE_COUNT` before launch, and the present mode comes from the game's own request; the probe's environment shows neither variable **[F7]** | FPS notes translation-stack-36 **[doc]** |

**GameNative's DXVK list** (manifest, 2 Dec 2026) **[doc]**: DXVK 1.9.2, 1.10.1, 1.10.3, 2.3.1, 2.4.1, 2.4.1 "pre-reg", 2.5.3, 2.6.2, 2.7.1, **3.1.1**; DXVK-GPLASYNC 2.3.1-1 to **2.7.1-1**; Sarek 1.10.9 and 1.12.0; and a "DXVK 2.4.1 wowfix (ARM64 only)". Every hub-hosted entry points at the WCP hub's standard packages, none at its separate ARM64EC releases. **DXVK 3.2 is not offered**; the hub publishes it as a `.wcp` **[doc]**. Importing one through GameNative's app settings (**Contents Manager**) is untested here **[lead]**.

**What the probe's DXGI lines mean** ([probe](../../kit/wine/results/2026-12-02-d3d12-probe-1.txt) **[F7]**, explained from `dxgi_adapter.cpp` and `dxvk_adapter.cpp` **[doc]**):

| Probe line | Why DXVK printed that |
|---|---|
| `dxgi.dll ... (native)` | Not Wine's builtin DXGI; vkd3d-proton ships none, so it is DXVK's, which is also why the probe's README expects a DXVK log named `f7d3d12probe_dxgi.log` **[inferred]**. *Corrected 3 Dec 2026 (GameNative v1.4.1, `14c5905`, `XServerScreen.kt` lines 6522–6547, read 3 Dec 2026; chain D15.40, D15.41, D14.15):* DXVK's by GameNative's code **[doc]**: with DX Wrapper VKD3D it unpacks `dxgi.dll` from the `.tzst` of the container's DXVK version, never from a `.wcp`; most likely the default 2.4.1-gplasync, an x86-64 build **[inferred]** |
| `vendor 0x5143` | Qualcomm's ID. DXVK only hides NVIDIA, AMD or Intel IDs (chapter 11), so games see Qualcomm |
| `video memory 11327 MB` | DXVK reports the largest device-local Vulkan heap as dedicated memory. 11,327 MB is three quarters of the phone's 15,102 MB, the share the driver chose to report **[inferred]** |
| `shared 11327 MB` | The phone has no non-device-local heap, so DXVK reports the same figure again rather than zero, which some games dislike |
| `local memory budget 4805 MB` | Comes from the driver's `VK_EXT_memory_budget`, which tracks free memory. Without that extension DXVK would report the whole heap as budget |

## 2. What DXVK decides when it meets these drivers

DXVK recognises drivers by `driverID`: Turnip is `VK_DRIVER_ID_MESA_TURNIP` (18), Qualcomm's own driver `VK_DRIVER_ID_QUALCOMM_PROPRIETARY` (8). Code facts are **[doc]**; which A830 driver lists which extension comes from FauxVkDB reports of other Adreno 830 devices, collected by the Turnip research (`research/turnip-adreno830/data/`, branch `claude/turnip-adreno830-research`, not merged when this was written) **[8E]**. *Corrected 3 Dec 2026 ([the Turnip research](../turnip-adreno830/README.md)):* merged since; the lists are in [`a830-vulkan-extensions-by-driver.tsv`](../turnip-adreno830/data/a830-vulkan-extensions-by-driver.tsv). *Corrected 3 Dec 2026 (chain D11.22, D11.30):* most of those reports are from Galaxy S25-family phones **[8E]**, but the One UI 9 build's list includes another owner's Fold 7 (an SM-F966U) **[F7-other]**, so the [8E] marks in this section and in section 4 cover both.

| Decision | With Turnip | With Qualcomm's driver | Where in DXVK |
|---|---|---|---|
| Device accepted | If its feature list passes; Turnip builds report Vulkan 1.4 | Version 1.3.284 passes; every required extension is listed (maintenance5/6, load/store-op-none, robustness2, depth-clip enable) **[8E]** + **[F7-other: another owner's SM-F966U]**; required core features such as BC textures were not all checked **[lead]** | `isSuitable()`, chapter 03 |
| Tiler mode | **On** | **On** | `dxvk_device.cpp`; `dxvk.tilerMode` overrides |
| Graphics pipeline libraries | Every Turnip build lists the extension **[8E]**. DXVK also needs the driver's "independent interpolation decoration" property, not read here; the log says which **[lead]** | **No**: neither Samsung build lists it; only the extracted Qualcomm 891.14 does **[8E]** + **[F7-other: another owner's SM-F966U]** | `canUseGraphicsPipelineLibrary()` |
| Binding model | **Legacy** descriptor sets. Heaps: Turnip is deliberately left off the allow-list (to give the driver full resource information; the comment assumes CPU cost matters little there), and no A830 driver lists heaps anyway. Descriptor buffers: not on the allow-list | **Legacy**: Qualcomm is on neither allow-list, although it lists descriptor buffers | `disableUnusedFeatures()`, chapter 08 |
| Multi-draw (`VK_EXT_multi_draw`) | Used | **Forced off**: upstream says it is broken on some Qualcomm devices (2.6) | `dxvk_device_info.cpp` |
| Large constant arrays in shaders | Left to the driver (Mesa moves them to buffers itself) | **Lowered by DXVK** into buffers | `LowerConstantArrays`, chapter 06 |
| Memory budget | `VK_EXT_memory_budget` listed: budgets follow free memory **[8E]**; the probe shows 4,805 MB **[F7]** | Not listed: the budget equals the heap size **[8E]** + **[F7-other: another owner's SM-F966U]** | `getMemoryHeapInfo()` |
| Budget enforcement and eviction | None: DXVK only enforces on discrete GPUs without unified memory | None | chapter 05 |
| Present timing clock check | Trusted driver | Not trusted (would refuse a bad calibration) | `dxvk_presenter.cpp` |
| D3D11 rasterizer-ordered views (feature level 12_1) | No: no build lists fragment-shader interlock **[8E]** | No (only 891.14 lists it) **[8E]** + **[F7-other: another owner's SM-F966U]** | chapter 10 |
| Extended dynamic state 3, non-seamless cube maps, feedback-loop layouts, unused-attachment rendering, maintenance7 | Listed **[8E]** | Not listed **[8E]** + **[F7-other: another owner's SM-F966U]** | optional features, chapter 03 |
| Stream output (transform feedback), conservative rasterization, sample locations, custom border colours | Listed | Listed **[8E]** + **[F7-other: another owner's SM-F966U]** | optional features |
| Image copies through input attachments (3.0) | Inactive: needs `maintenance10`, which no A830 driver lists **[8E]** + **[F7-other: another owner's SM-F966U]** | Inactive | `dxvk_context.cpp` |
| Reflex, NVAPI, CUDA interop | Not applicable (NVIDIA-only extensions) | Not applicable | chapter 09 |

**The practical upshot** **[inferred]**: with Turnip, DXVK runs its intended modern path except descriptor heaps. With Qualcomm's own driver it loses pipeline libraries (more first-use stutter), the memory budget, multi-draw and several dynamic-state features, which is consistent with the community rule of Turnip for DXVK and the system driver as a fallback ([report 02](../02-cutting-edge-fixes-build-vs-use-roadmap.md)).

**Upstream's own expectation:** the comment above the tiler-mode list says most of those drivers probably cannot run DXVK at all, and the wiki says there is no first-party support for Android or mobile drivers **[doc]**.

## 3. Tiler mode: what changes on the phone

Adreno GPUs render in tiles through 12 MiB of on-chip memory (GMEM) when the driver chooses to **[doc]** (Turnip research). DXVK's tiler mode tries to keep work inside render passes so the driver can stay in that mode. What it does **[doc]** (code and history):

- **Render passes are recorded into secondary command buffers**, so a later clear, discard or resolve can still change the pass's load and store operations and its render area. Since 3.1 this covers every pass (`d92226b`, 7 Aug 2026).
- **Discards become store-op "don't care"** instead of separate work (2.6).
- **Submissions avoid splitting render passes:** most of the automatic flush heuristic is off on tilers (2.6), a held-back flush runs at the next render-pass boundary instead (reworked in 2.7), and since 3.0 D3D11 `Flush()` calls are ignored while a multisampled pass waits for its resolve (`c276b56`), a heuristic whose author says it may or may not cause deadlocks.
- **Image barriers stay image barriers** instead of being folded into one global memory barrier when no layout changes (3.0, `fd704f4`).
- **CPU-mapped memory always uses cached memory types** (3.0, `e3d3f69`). The commit's reasoning: a tiler is probably an ARM system, where writes to uncached memory are very slow.
- **MSAA resolves happen inside the pass** with fresh image memory when a whole image is written, instead of a late resolve.
- **Override:** `dxvk.tilerMode = False` turns all of it off. There is no reason to on the Fold 7 except to diagnose a rendering fault **[inferred]**.

**The driver's side:** Mesa 26.1 added a Turnip rule that prefers direct rendering to memory (sysmem) for DXVK and vkd3d-proton ([FPS notes](../fps/notes/gtav-translation-stack.md) claim translation-stack-27) **[doc]**. How strictly that preference wins over tiled rendering was not read **[lead]**, and a build older than Mesa 26.1, such as V30 (1 May 2026, from a fork), may not carry it **[inferred]**. *Corrected 3 Dec 2026 ([the Adreno 830 report](../adreno-830/README.md), sections 2 and 3.2):* V30 is Mesa 26.2.0-devel, and its source already sets the preference (`tu_autotune_algorithm=prefer_sysmem` for engines named DXVK or vkd3d), so on V30 GTA V renders directly to memory by default, not in tiles **[doc]**. `TU_DEBUG=sysmem` forces direct rendering for a glitch test (Turnip research) **[doc]**. DXVK's tiler mode still pays off either way through fewer submissions and barriers **[inferred]**.

**Mobile and ARM work in upstream DXVK**, by release **[doc]** (git history):

| Date | Commit | Author | Release | What |
|---|---|---|---|---|
| 9 Mar 2024 | `0776d76` | Billy Laws | 2.3.1 | DXVK can be built for ARM64EC |
| 5–24 Feb 2025 | `4a92b92`, `00299b2`, `80fb7e2`, `821386a`, `fcabffc`, `ac17d5f`, `60bf1f9`, `9c395fd` | Philip Rebohle | 2.6 | Tiler mode: the hint, secondary command buffers, flush heuristic, the option, discard store-ops, more drivers, Qualcomm's own driver included, multi-draw off on Qualcomm |
| 23 Mar 2025 | `1a31c33` | Philip Rebohle | 2.6.1 | Secondary command buffer logic adjusted |
| 10 Apr 2025 | `a145634` | Philip Rebohle | 2.7 | Render-pass boundary submission heuristic reworked |
| 31 Oct 2025 | `f4b5819` | Philip Rebohle | 3.0 | GPU cost estimate for submissions |
| Jan–Apr 2026 | `8c877df`, `bb91ac5`, `fd704f4`, `5db8048`, `c276b56`, `e3d3f69`, `ec9111c` | Robin Kertels, Philip Rebohle | 3.0 | D3D9 MSAA checks per format (Adreno 7xx cannot do 8× MSAA on 128-bit formats), barriers kept, blit mip generation, Flush dropping, cached memory, input-attachment copies |
| 4–7 Aug 2026 | `1aecb5d`, `d92226b` | Robin Kertels, Philip Rebohle | 3.1 | KosmicKrisp added to tilers; every pass in a secondary command buffer |
| 19–20 Aug 2026 | `fd666da`, `8c4fd27` | Paul Gofman, Jacek Caban | 3.1 | Hot-patchable functions build for ARM64EC |
| 17 Sep 2026 | `7dd5edc`, `1015c59`, `0f5c295` | Arkadiusz Hiler | 3.2 tree | ARM64X cross file, packaging and CI |
| 28 Oct 2026 | `0cfe089` | Danylo Piliaiev (Igalia) | 3.2 | Vertex-input comparison fix, found running D3D8 traces on Android with a natively built DXVK |
| 13–16 Nov 2026 | `1f1dfc6`, `c6f453f` | Ryan Houdek (FEX) | 3.2 | Swap-chain functions made hot-patchable so a game that hooks them works on ARM64EC Proton |
| 20 Nov 2026 | `7abe35f`, `3d58463` | GamerJam96 | 3.2 | ARM64EC architecture detection fix; NEON versions of three bit utilities |

The Proton 11 branch of DXVK (chapter 16) has the 2.6–early-3.0 tiler work but not `c276b56`, `e3d3f69`, `ec9111c` or the 3.1 changes **[doc]**. GameNative does not use Proton's DXVK; it installs its own packages **[doc]**.

## 4. Frame pacing, the cap and latency

**Present mode.** With the game's VSync off, DXVK asks for IMMEDIATE, or MAILBOX if immediate is missing or `dxvk.tearFree = True` (chapter 09) **[doc]**. GameNative also sets `MESA_VK_WSI_PRESENT_MODE=mailbox`. Mesa documents that variable as replacing the present mode the program asks for **[doc]**, so with Turnip the swap chain is mailbox whatever DXVK requests, as long as Mesa's own window-system code handles the swap chain **[inferred]**. Whether the Wrapper passes it through unchanged was not checked **[lead]**. *Corrected 3 Dec 2026 ([the Adreno 830 report](../adreno-830/README.md), section 3.4):* under Gamescope, GameNative's default renderer on Adreno since v1.4.0, GameNative removes that variable before launch (the probe's environment shows none **[F7]**), so the present mode is the one the game, here DXVK, asks for.

**Present wait** is only used in FIFO modes (VSync on), to hold each frame until it is on screen. With VSync off it never runs, so `WRAPPER_DISABLE_PRESENT_WAIT` does not matter to DXVK in the project's setup **[doc]** + **[inferred]**.

**Present timing (3.2)** needs VSync on, `VK_EXT_present_timing` with present IDs and calibrated timestamps, and a window system that implements it: Gamescope's own Vulkan layer or a Wayland compositor with commit timing **[doc]**. In the FauxVkDB lists only Samsung's One UI 9 build of the Qualcomm driver has the extension; no Turnip build does **[8E]** + **[F7-other: another owner's SM-F966U]**. *Corrected 3 Dec 2026 ([the Adreno 830 report](../adreno-830/README.md), section 7):* the extension comes from Android 17's own Vulkan loader, for any driver, not from that driver build: one Qualcomm build lists it on an Android 17 phone and not on two Android 16 phones **[8E]**. The owner's phone is on Android 16. GameNative's Gamescope display server has not been shown to provide Gamescope's Vulkan layer **[lead]**. So: not on this phone today, and irrelevant while VSync stays off **[inferred]**.

**The cap.** The decision is GameNative's **FPS limiter** at 30 ([STATE](../STATE.md)). DXVK's own limiter is the fallback:

| Way to set DXVK's limiter | Works with | Note |
|---|---|---|
| The container's DXVK frame-rate value | DXVK up to 2.x | GameNative passes it only as `DXVK_FRAME_RATE`, which DXVK 3.0 removed (FPS notes translation-stack-19) **[doc]**. *Corrected 3 Dec 2026 ([the Adreno 830 report](../adreno-830/README.md), section 4.2):* it works with no DXVK version: GameNative removes `DXVK_FRAME_RATE` before launch, the container's own included. *Corrected 3 Dec 2026 (chain D17.8; GameNative's `GraphicsTab.kt` at v1.4.1, `14c5905`, and at `f674209`):* nor is there a container value to set: the container tabs have no DXVK frame-rate field. The only `framerate` is a key of the DX Wrapper config, which defaults to 0 and no screen sets (`DXVKHelper.java` lines 11 and 40–42; chain D17.42) |
| Environment Variables: `DXVK_CONFIG=dxgi.maxFrameRate=30` | Every DXVK version | Logged as `Presenter: Enabling frame rate limiter (30.0 FPS)` only from DXVK 3.2, at `DXVK_LOG_LEVEL=info`; 3.1 and 3.1.1 warn `Built-in frame rate limiter enabled`; 2.4.1 logs nothing for a fixed cap (chain D14.445) **[doc]** |
| `VKD3D_FRAME_RATE=30` | vkd3d-proton (Enhanced) | vkd3d-proton 3.0 dropped `DXVK_FRAME_RATE` and kept this one **[doc]**. *Corrected 3 Dec 2026 ([the Adreno 830 report](../adreno-830/README.md), section 4.2):* not in GameNative: it removes `VKD3D_FRAME_RATE` before launch too, typed into the container or not, so the value never reaches vkd3d-proton |
| `dxgi.maxFrameRate` for a D3D12 game | Only if vkd3d-proton's swap chain accepts DXVK's frame-rate call (`IDXGIVkSwapChain2`) | Not checked **[lead]** |

DXVK's example file itself says an external limiter (MangoHud, Gamescope) works better than its own **[doc]**, which agrees with the decision.

**Where to type it:** the game's menu › **Edit container** › **Environment** tab › **Environment Variables**. *Corrected 3 Dec 2026 (GameNative v1.4.1, `14c5905`, `EnvironmentTab.kt` lines 84–96 and 105–181, `strings.xml` lines 926–928 and 1892, read 3 Dec 2026; chain S14.3):* the tab has no "Environment Variables" heading: in the game's menu › **Edit container** › **Environment**, tap **+**, then fill in **Name** and **Value** in the New Environment Variable box. DXVK splits `DXVK_CONFIG` on `;` only: spaces and tabs are skipped, but a line break or a leading quote kills the entry. That is why GameNative's own **Max Device Memory** setting never reaches DXVK, and why the repository writes the line by hand ([FPS 06](../fps/06-memory-and-platform-stability.md)) **[doc]**. *Corrected 3 Dec 2026 (chain D17.16; GameNative's `GraphicsTab.kt`, `DXVKHelper.java` and `XServerScreen.kt` lines 7044–7046 at v1.4.1, `14c5905`):* **Max Device Memory** (Edit container › Graphics) is not a DXVK setting. It belongs to the graphics driver: above 0 it sets `WRAPPER_VMEM_MAX_SIZE`, which in the public wrapper source sets the reported size of the first memory heap. No screen sets DXVK's own memory value. GameNative's own `DXVK_CONFIG` still comes with the leading quote and line breaks DXVK cannot read, so the line is typed by hand, and a typed value replaces GameNative's **[doc]**.

**Latency.** DXGI allows 3 frames in flight by default; the limiter sleeps on DXVK's `dxvk-frame` thread before releasing the next frame (chapter 09) **[doc]**. Nothing suggests changing the frame latency on the phone before a baseline exists **[inferred]**.

## 5. Shader compilation and stutter on the phone

**With Turnip (pipeline libraries available):** DXVK compiles each vertex and pixel shader into a library on worker threads when the game creates it, links a pipeline at the first draw, and builds an optimised one in the background (chapter 07) **[doc]**. gplasync adds asynchronous compilation on top: a draw whose pipeline is still compiling is skipped for a moment instead of waited for, and it works together with the libraries **[doc]** (project README).

**With Qualcomm's driver (no libraries):** every new state combination is compiled in full at its first draw. That is where async forks help most, at the price of objects missing for a frame or two **[inferred]**.

**Worker threads.** Wine reports 8 processors on the phone **[F7]**. DXVK then starts 8 workers: 5 may take normal work (2 of them also low-priority work) and 3 only urgent work; the same formula is in 2.4.1 and 3.2 **[doc]**. In an x86-64 DXVK under FEX, DXVK's own translation code is emulated, while the driver's shader compiler (Turnip's or Qualcomm's) is native ARM64 code **[inferred]**.

**What 3.x changes:** DXBC translation moved off the game's thread entirely to workers, the SPIR-V got smaller (up to about 1 GiB less memory in some games, per the 3.0 notes) and an intermediate-shader cache on disk saves the translation on later runs (chapter 06) **[doc]**. For GTA V, whose main thread is the limit in the one profile ([FPS 04](../fps/04-gta-v-in-gamenative.md)), any shader creation during play would weigh less on that thread with 3.x **[inferred]**. This is a reason to test 3.x, not proof that it is faster.

**Caches on the phone** **[doc]**: 2.4.1-gplasync with `DXVK_GPLASYNCCACHE=1` keeps DXVK's old state cache (`.dxvk-cache`); gplasync removed that option in v2.7-1 because upstream removed the state cache in 2.7. DXVK 3.x writes its shader cache under the prefix's `%LOCALAPPDATA%\dxvk` (chapter 06). The first run of any new version fills caches, so judge only the second run **[inferred]**.

**HUD caution:** StevenMXZ's notes for Turnip Gen8 V30 advise turning `DXVK_HUD` off if black artefacts appear (Turnip research) **[doc]**.

## 6. Memory on the phone

- **What games see:** 11,327 MB of "video memory" and the same again as shared memory **[F7]**. GTA V Enhanced asks for 4 GB, so it will not complain **[inferred]**.
- **What DXVK does with it:** nothing is enforced on a unified-memory device. DXVK allocates in 4–256 MiB chunks, frees idle chunks after a while and never evicts (chapter 05) **[doc]**. Android's low-memory killer is the real limit **[inferred]**.
- **The lever that worked elsewhere:** `DXVK_CONFIG=dxgi.maxDeviceMemory=2048;dxgi.maxSharedMemory=2048` makes the game itself budget less. Without it, a game on a Mali phone grew to 5.4 GB and died after about 8 minutes; with it, it passed two 45-minute soaks ([FPS notes](../fps/notes/gtav-measurements.md) claim gtav-measurements-28) **[other]**. The repository's rule is to add it only if memory keeps growing ([FPS 01](../fps/01-action-plan.md)). *Corrected 3 Dec 2026 ([GameNative discussion #2173](https://github.com/utkarshdalal/GameNative/discussions/2173), 17 Oct 2026, read 3 Dec 2026; [FPS 04](../fps/04-gta-v-in-gamenative.md), section 7; [the measurements check](../fps/notes/verification/gtav-measurements.verify.md), row gtav-measurements-28; chain D14.43):* on that Mali phone (a Xiaomi 17T Pro, which has no native BC textures) GTA V's GPU memory grew to 5.4 GB and the game died after about 8 minutes. The two 45-minute soaks passed with `dxgi.maxDeviceMemory=1024;dxgi.maxSharedMemory=1024` together with three wrapper patches of the author's, and budgets of 512 and 2048 both failed, so the pass cannot be credited to the budget alone. The growth came from textures a Mali GPU must decode, and is not shown on an Adreno **[other]**. On the Fold 7, only if memory keeps growing: 2048 first, then 1024 **[inferred]**.
- **Driver difference:** with Turnip, `QueryVideoMemoryInfo` budgets follow free memory; with Qualcomm's driver they would equal the whole heap, so a game that trusts the budget would plan for 11 GB **[doc]** + **[8E]** + **[F7-other: another owner's SM-F966U]** + **[inferred]**. *Corrected 3 Dec 2026 (chain L14.9):* 11 GB is Turnip's heap (three quarters of RAM). Qualcomm's driver reports a heap of 15,103 MiB with no budget (the phone's 1 Dec log), so on it such a game would plan for about 15 GB.

## 7. Which DXVK for GTA V on the Fold 7

| Version | What changes for this phone | Evidence |
|---|---|---|
| **2.4.1-gplasync** (default) | Before timeline semaphores and before all tiler work; state cache and async; `DXVK_FRAME_RATE` works. *Corrected 3 Dec 2026 ([the Adreno 830 report](../adreno-830/README.md), section 4.2):* not in GameNative, which removes the variable before launch; use `DXVK_CONFIG` | The only build with GTA V numbers on Snapdragon (8 Gen 2, FPS notes) **[other]** |
| 2.5.x | New memory allocator with defragmentation; **all GPU sync on timeline semaphores** (`27539fc`, Oct 2024) | The WCP hub warns 2.5+ may be slower with Turnip, without numbers **[report]**; a Turnip builder ties better 2.5+ speed to Mesa's draft KGSL timeline rework (!39751) **[doc]** (Turnip research) |
| 2.6.x | First tiler mode; multi-draw off on Qualcomm's driver | **[doc]** |
| 2.7.x | State cache removed (and gplasync's cache option with it); descriptor buffers and bindless samplers (not used on this phone) | **[doc]** |
| 3.0.x | dxbc-spirv everywhere, translation on workers, disk cache, less memory; more tiler work; `DXVK_FRAME_RATE` gone | **[doc]**; 3.0's notes do not expect higher frame rates in general (FPS notes) |
| 3.1.x | Every render pass in a secondary command buffer on tilers; ARM64EC hot-patch build fixes | **[doc]**; GameNative offers 3.1.1 |
| 3.2 | ARM64EC swap-chain hot-patching, NEON helpers, a fix found on Android; ARM64X CI; present timing (unusable here) | **[doc]**; not offered by GameNative |

**Why 2.5 is the likely break point** **[inferred]**: from 2.5 DXVK signals and waits on timeline semaphores for every submission; the commit removed the old fence and binary-semaphore code (`27539fc`) **[doc]**. On Android, Turnip talks to the kernel through KGSL, and the timeline handling on that path is what the draft !39751 reworks; a builder linked DXVK 2.5+ speed to that rework, and the October 2026 KGSL fixes (which lifted a DirectX 12 demo from 378 to 1,422 fps on an Adreno 750 **[other]**) may or may not close the gap. Nobody has measured it on an A830 **[lead]**.

**Recommendation** **[inferred]**: keep 2.4.1-gplasync until the first GTA V baseline exists. Then test, one change per session and from a cool start, with `f7 bench`'s late-frame verdict:

1. DXVK-GPLASYNC **2.7.1-1** (same async model, newer DXVK, no state cache);
2. DXVK **3.1.1** (no async; libraries only), with the cap still from GameNative's limiter;
3. DXVK **3.2** from the hub only if 3.1.1 is at least equal.

Read each run's DXVK log (section 9) to confirm what was active. A newer Turnip changes the comparison, so do not swap the driver in the same test.

## 8. ARM64EC and ARM64X builds

- **What they are:** DLLs whose code runs natively in an ARM64EC Wine while the game's x86-64 code is emulated (chapter 15) **[doc]**.
- **Upstream:** buildable for ARM64EC since 2.3.1; ARM64X cross file and CI builds since 17 September 2026, part of the 3.2 tree; the 3.1–3.2 hot-patch fixes come from CodeWeavers' Paul Gofman and Jacek Caban and from FEX's Ryan Houdek **[doc]**.
- **Packagers:** the WCP hub ships ARM64EC variants of DXVK 3.2, gplasync 3.1.1-1 and Sarek 1.14.1 **[doc]** (its page); GameNative's manifest lists none **[doc]**.
- **Measured:** an ARM64EC DXVK 2.4.1-1 was about 4% slower in GTA V (41.0 and 40.5 against 42.1 fps) on an AYN Thor, although `dxvk-cs` fell from 39% to 33.5% of a core ([FPS notes](../fps/notes/gtav-translation-stack.md) claim translation-stack-09) **[other]**. DXVK's own CPU time is not what limits GTA V there **[inferred]**. *Corrected 3 Dec 2026 ([GameNative pull request #2343](https://github.com/utkarshdalal/GameNative/pull/2343), comment "ARM64EC vs x64 DXVK 3.1.1: RP6, Dave the Diver, power control off", 4 Nov 2026, read 3 Dec 2026; chain D14.44):* not the only measurement. In a GPU-bound Unity game (Dave the Diver, about 47 fps) on a Retroid Pocket 6 (Adreno 740), ARM64EC DXVK 3.1.1 ran 46.3 fps against 47.2 for the x86-64 build, with the game's main thread unchanged and only `dxvk-cs` doing less work (16 % fewer cycles) **[other]**. Two measurements, no gain.
- **Correction:** report 11 called ARM64X DXVK builds unsupported, with no build recipe; that was overturned by the September 2026 commits (see the [corrections log](../../README.md#corrections-log)) **[doc]**.

## 9. Seeing what DXVK decided

1. In GameNative: the game's menu › **Edit container** › **Environment** tab › **Environment Variables**: add `DXVK_LOG_LEVEL=info` for one run. *Corrected 3 Dec 2026 (GameNative v1.4.1, `14c5905`, `EnvironmentTab.kt` lines 84–96 and 105–181, `strings.xml` lines 926–928 and 1892, read 3 Dec 2026):* the tab has no "Environment Variables" heading: tap **+**, then **Name** `DXVK_LOG_LEVEL` and **Value** `info`. F7 Wine 7014 sets `warn` when the variable is missing, which hides everything below **[doc]** (patch 0011). *Corrected 3 Dec 2026 (chain D17.20; GameNative's `DXVKHelper.java` and `XServerScreen.kt` at v1.4.1, `14c5905`; `kit/wine/patches/0011`):* GameNative itself sets `DXVK_LOG_LEVEL=none` for every DXVK container, and for the programs in `WINE_F7_GFXLOG` (GTA V Legacy and Enhanced and the kit's probe by default) F7 Wine 7014 lifts `none`, or a missing value, to `warn`. A value typed in the container's Environment is merged after GameNative's `none` (`XServerScreen.kt` line 4713), so `DXVK_LOG_LEVEL=info` reaches DXVK, and 0011 leaves it as it is **[doc]**.
2. With F7 Wine 7014, DXVK's logs for `GTA5.exe` land in **`Download/F7/`**, named `GTA5_d3d11.log` and `GTA5_dxgi.log` (DXVK names them after the program and the module) **[doc]**.
3. Remove the variable afterwards. Info logging is mostly start-up lines, but nothing needs it once they are read **[inferred]**.

| Line to look for | What it tells |
|---|---|
| `Found config env: ...` then `Effective configuration:` and the options | `DXVK_CONFIG` reached DXVK, option by option |
| The device block: `Adreno ...:`, `Driver   : ...`, `Queues:`, `Memory:`, `Enabled extensions:` | Which driver really ran (Turnip or Qualcomm's), its heaps, and whether `VK_EXT_graphics_pipeline_library` and `VK_EXT_memory_budget` were enabled |
| `Graphics pipeline libraries supported` or `not supported` | Section 5's two cases |
| `Binding model: Legacy` | Expected on both drivers |
| `Presenter: Actual swapchain properties:` with `Present mode:` and `Timing:` | What the window system gave DXVK; `Timing: no` is expected |
| `Presenter: Enabling frame rate limiter (30.0 FPS)` | DXVK's limiter is on (only if you set it; DXVK 3.2 or newer, at log level info: 2.4.1 logs no line for a fixed cap, 3.1.1 a warning; chain D14.445) |
| `Skipping: ...` | The device failed DXVK's checks; the reason follows (chapter 03) |

The HUD shows the same at a glance: `DXVK_HUD=devinfo,fps,frametimes,compiler,memory` (chapter 17), with the V30 caution of section 5.

## 10. What upstream will and will not do

- **No first-party support** for Android or mobile drivers (wiki) **[doc]**. Bug reports about the phone belong with GameNative, the Turnip builder or the fork in use, not with DXVK, unless the bug reproduces on a desktop driver **[inferred]**.
- **Fixes are welcome when they are general:** tiler mode, Adreno MSAA rules, ARM64EC/ARM64X building, NEON helpers and Igalia's fix all went in **[doc]**.
- **Contact with upstream is for humans:** DXVK's `AGENTS.md` tells AI agents not to open issues or pull requests (chapter 15). Filing anything stays the owner's call ([STATE](../STATE.md)).
