# Review B: the Windows layer (Wine/Proton ARM64EC, FEX, DXVK, VKD3D-Proton, GTA V activation)

Reviewer brief: 00-brief.md. The repository was read-only for the reviewer.

## What I read and what I checked

- **Read in full:** chain/08, 13, 14 and 15.
- **Read in part:**
  - kit/wine/README.md and ENHANCED.md (to line 60);
  - the C of patches 0001, 0003, 0005, 0006, 0008, 0009 and 0010;
  - the D3D12 probe source, kit/wine/tools/d3d12probe/f7d3d12probe.c, and its result file kit/wine/results/2026-12-02-d3d12-probe-1.txt;
  - kit/gamenative/README.md (the activation story), FULL-STEAM.md and kit/tools/steam-cdkey/README.md;
  - research/13-wine-proton/03 and research/upstream-dxvk/20 (sections 4–8);
  - sampled: expert/fex/01, 06 and 09, and expert/00-ai-rules.md;
  - chain-inbox/2026-12-04-merged-branches/README.md (MD1, MD2).
- **Read only after forming my own view:** audit/2026-12-03/05 and 08, and chain/exam/grading/wine.md, dxvk.md and dx12.md.
- **Checked at the upstream source** (raw.githubusercontent.com; GitHub's commit pages, list.winehq.org and gitlab.winehq.org were not reachable from this session):
  - **Wine master:**
    - `QueryFullProcessImageNameW`, now in `get_process_image_file_name()`, still accepts only an upper-case drive letter. Patch 0001 still applies with offsets (`git apply --check`).
    - The server's `get_process_image_name` skips `\??\` for drive paths, so 0005's server half reaches the drive letter.
    - `dlls/ntdll/error.h` maps STATUS_NO_SUCH_DEVICE (c000000e) to ERROR_NO_SUCH_DEVICE (433).
  - **DXVK v3.2:**
    - tiler mode for Turnip and Qualcomm (dxvk_device.cpp ~698);
    - multi-draw off on Qualcomm (dxvk_device_info.cpp ~567);
    - the push-data check (~800);
    - the descriptor heap and descriptor buffer allow-lists (~497–545);
    - 53 required features.
  - **DXVK 2.4.1 against 2.5:** 2.4.1 waits on VkFence with vkWaitForFences; 2.5 moves to timeline semaphores and vkWaitSemaphores.
  - **FEX:** `HandleErrata` (LRCPC2 turned off only on Arm Ltd cores; the Oryon notes).
- **Checked on the web (search snippets only):** Wine's rule on LLM-written code. I could not open the pages themselves (sources at the end).

## Scores

| Discipline | Overall | Accuracy | Mechanism depth | Breadth | Empirical (Fold 7) | Quantitative rigor | Judgment / actionability | Currency |
|---|---|---|---|---|---|---|---|---|
| 1. Wine/Proton/ARM64EC/WoW64, F7 patches | **71** | 78 | 74 | 72 | 76 | 55 | 64 | 78 |
| 2. FEX | **75** | 80 | 80 | 74 | 66 | 55 | 72 | 84 |
| 3. DXVK | **72** | 82 | 70 | 77 | 40 | 55 | 70 | 86 |
| 4. VKD3D-Proton and DX12 for Enhanced | **68** | 70 | 72 | 66 | 58 | 50 | 60 | 82 |
| 5. GTA V activation investigation | **60** | 60 | 48 | 58 | 72 | 45 | 56 | 76 |

What sets the level:

- **What makes it strong senior:** the project does source-level reading where it counts: DXVK's device code, VKD3D-Proton's feature-level rules and singleton device, FEX's TSO code generation, and Wine's services and load-order code. It ran a 14-build bisection on the phone with honest withdrawals. And the provenance work is meticulous: package headers, tags against commits, #142.
- **What keeps it out of the top 1%:**
  - **Mechanism stops one layer short:** why only Launcher.exe needs TSO; why DXVK 2.5+ may lose on KGSL; what the x64 Direct3D 12 stack costs under FEX.
  - **Almost nothing is quantified before it is tested:** neither 0003's saving, #142's value nor the TSO cost has an estimate.
  - **One decision-carrying recommendation collides with a published upstream rule:** sending 0001 to WineHQ "as it is".
  - **The activation diagnosis states a conclusion its own evidence does not separate from a rival hypothesis.**

---

## 1. Wine / Proton / ARM64EC / WoW64, and the F7 patches as engineering (71)

### Strengths

1. **The 433 diagnosis is correct to the line and checked upstream.** The lowercase drive letter breaks the upper-case-only check in `QueryFullProcessImageNameW(PROCESS_NAME_NATIVE)`. I confirmed both the check and the 433 mapping in Wine master.
   - The upstream search behind it is exhaustive and reproducible: Bugzilla through its REST API, all 773 open merge requests by content, wine-staging and Valve's tree (chain/13-wine-proton-fex.md:58–60, D13.36–D13.38).
   - 0001 ships its own conformance test, which relaunches the test binary with a lowercased drive letter. That is how Wine wants a fix to come. [verified at source]
2. **0005's server half is right and subtle.** It uppercases the drive letter of the Win32 image name in `server/process.c` after the `\??\` prefix is skipped, which is what Windows returns. It also makes 0001 dead code for the launcher, and the README says so honestly (kit/wine/README.md:24). Audit 05's "upstream material" note on 0005 is fair. [verified at source]
3. **0010 is the right tool and in the right place.** In `ntdll/unix/loadorder.c` it sends the launcher's dxgi, d3d9–d3d11 and d3d10core to builtin. It sits after WINEDLLOVERRIDES and AppDefaults and before the standard DllOverrides key, it matches the full path, and `WINE_F7_APP_DLLS=off` turns it off. This replaces a container-wide override that also took DXVK and VKD3D-Proton from the game: exactly the scoping an expert would do. [verified at source]
4. **The base-commit diagnosis of #142 is excellent.** Tag against release-page commit, the `WINE_SEMAPHORE_RECYCLE` string in `aarch64-unix/ntdll.so`, and a dry run of all 12 patches plus 92 of 93 build-script patches on `63a44331fa` (chain/13:24–30, D13.1–D13.7). [verified at source for the chain's citations; dry-run output not re-run]
5. **0009's design is minimal and reversible.** By image base name, it gives the four TSO variables only to Launcher.exe and RockstarService.exe, marks them, and strips them from children, so the CEF helpers keep their 30 s window. This is a good answer to "TSO for everything breaks the CEF helpers".

### Errors

| # | Claim | Where | Why it is wrong or overstated | Label |
|---|---|---|---|---|
| E1.1 | "Patch 0001 ... can go to WineHQ as it is", "can go upstream", "send 0001 as a merge request" | chain/13-wine-proton-fex.md:17, :94 (L13.10), :116 (C13.3), :147 (B13.5); chain/08-gta-v-on-the-phone.md:93 (C8.2) | Wine does not accept LLM-generated code. Its developer FAQ says the copyright and licensing status of such code "is not well-defined, and we can't assume that we are allowed to distribute that code under the Wine license", and the Clean Room Guidelines were updated on 14 April 2026 with a note on LLM code (wiki commit 245e599; corrected 5 Dec 2026, as it said late April). 0001's author line is the assistant's no-reply address. "As it is" is therefore the one route upstream that will be refused. The only clean routes: B13.6, a bug report in plain words with the steps (chain/13:148), from which a Wine developer writes the fix; or the owner writing a fix independently, which a clean-room reading of an AI patch makes awkward. The chain's own expert/00-ai-rules.md lists Mesa, FEX, DXVK and Dolphin and says Wine, Proton and GameNative are "Not covered" (expert/00-ai-rules.md:239). Audit 05 (item 3, audit/2026-12-03/05-gta-v-and-wine.md:361) asked for this check and called it offline-uncheckable; it is checkable and settled, and the chain was not changed. | [verified on the web, search snippets; medium-high] |
| E1.2 | 0006's commit message: services "ran under FEX's defaults" | kit/wine/patches/0006-services-Pass-the-FEX_-emulator-settings-on-to-the-s.patch:8 | The chain withdrew this premise (D8.7 replaced by D8.15/D8.16, L8.9, chain/08:21, :30, :76): services kept the FEX config-location variables and GameNative's per-program AppConfig applied. The patch's message still argues from the withdrawn premise, and so does every file that quotes it (see E2.1). | [verified at source] |
| E1.3 | Small: 0003's rationale, that the 0.5 s window is at risk without ARMv8 SHA-256 | kit/wine/README.md:13; C13.6 at chain/13:119 | Not wrong, but unquantified, and the numbers point the other way. Wine's rsaenh and bcrypt run as native ARM64EC code, not under FEX, so 0003 replaces native portable C with native SHA instructions. Portable C SHA-256 runs roughly 200–400 MB/s on an Oryon-class core and SHA-2 instructions roughly 1.5–2.5 GB/s. For 29.5 MB that is about 75–150 ms against 12–20 ms. So of the measured 152 ms (chain/08:20, D8.6), most is not hashing, and 0003 saves at most about 0.1 s of a 0.5 s window. Keep it out of the lean build unless an A/B shows a need. | [expertise, medium] |

### Gaps

| # | Gap | Severity | Where it should live |
|---|---|---|---|
| G1.1 | **Contribution rules for Wine, Proton and GameNative.** No file records Wine's ban on LLM code (E1.1), Proton's practice, or GameNative's stance. Every "send upstream" line needs it. | high | expert/00-ai-rules.md (a Wine section); chain/13 as a D line; B13.5 marked rejected |
| G1.2 | **#142's value can be predicted before the A/B.** #142 removes the server round trip for private unnamed semaphores. Patch 0004's syscall log, or a Perfetto CPU trace of wineserver, can count `NtCreateSemaphore` (unnamed) and `NtClose` per second in GTA5.exe and wineserver's share of a core, on 7014 with no rebuild. Under about 1,000 a second the +35 % Unity figure (D13.3, a hot run per audit 05 item 6) will not carry over. #142's correctness edges are not examined either: duplicated or inherited handles, cross-process waits, and handle-value reuse by a program that closes and keeps using a handle. | medium | O13.3 (chain/13:162): an expectation with a number; a D line once counted |
| G1.3 | **0005's debug-register half rests on an unread conversion.** It re-adds CONTEXT_AMD64_DEBUG_REGISTERS in `NtGetContextThread`. That is right only if the ARM64-to-x64 context conversion writes Dr0–Dr7 as zero, not leftover stack. I could not find `context_arm_to_x64` in the headers I fetched. Read it before the lean build keeps 0005. | low | kit/wine/README.md, 0005 row |
| G1.4 | **No WoW64 and ARM64EC transition cost model.** Every DXVK and VKD3D-Proton call into winevulkan crosses x64 to ARM64EC: an exit thunk, FEX's dispatcher, and the Unix call. Nobody has estimated the per-call cost, or the calls per frame (thousands for a D3D11 game). That is the CPU budget a phone run is spent on. | medium | chain/13 as an L line, feeding chain/14 and 15 |
| G1.5 | **The lean build's "which patches stay" has no explicit per-patch test.** B13.2 (chain/13:144) says "whichever of 0001, 0003, 0005, 0006, 0008, 0010 are kept" but names no run that drops one at a time. Given that 0005 makes 0001 dead for the launcher, and that 0006 and 0008 have no demonstrated need, the expected lean set is 0009 + 0010 (+0005), and that is a testable prediction. | medium | B13.2 |

---

## 2. FEX (75)

### Strengths

1. **expert/fex/06 is source-level and right** on TSO code generation:
   - LDAPR and LDAPUR under LRCPC and LRCPC2, STLR for stores, DMB for vector TSO;
   - half-barrier back-patching of unaligned accesses, with the `nop` reserved for back-patching on 16-, 32- and 64-bit loads, none on 8-bit (expert/fex/06-memory-model-tso-smc-signals.md:14, :71, :87–90).
   [verified at source against FEX]
2. **expert/fex/09 gets config layering right.** Settings are read once per process; `FEX_*` environment beats the AppConfig JSON; the environment block is copied at start; the registry holds nothing (expert/fex/09-wine-arm64ec-and-wow64.md:27). It notes ExtendedVolatileMetadata is ARM64EC and WoW64 only (:181). This is exactly why 0006, 0008 and 0009 are environment patches.
3. **Errata are tracked:** LRCPC2 is turned off only on Arm Ltd cores, so Oryon keeps it; the Oryon RNDRRS note (expert/fex/01-tree-build-config.md:358–359). [verified at source]
4. **The on-phone bisection of TSO is clean.** TSO for everything failed (the CEF helpers timed out). X87 precision and Multiblock arms, which also slow the launcher, failed. The four TSO settings scoped to the launcher worked (chain/08 D8.17, D8.18; L8.9 at :76). Audit 05 item 1's point (the slow arms argue for a real ordering race) is correct and should be folded in.
5. **The FEX-2404 cost note** ("near a 10x performance hit" for TSO even with LRCPC2, chain/13:79, D13.57) keeps the project from TSO-for-all.

### Errors

| # | Claim | Where | Why | Label |
|---|---|---|---|---|
| E2.1 | "0006 ... Needed: before it, the Rockstar service ran at FEX defaults, at about 450 ms per message against the launcher's roughly 500 ms limit"; also "services ran on FEX defaults" and "P5. A service ... runs at FEX defaults unless its environment carries FEX_* variables: [F7]" | expert/fex/09-wine-arm64ec-and-wow64.md:189, :196, :429 | Contradicts the chain's withdrawal (D8.7 replaced by D8.15/D8.16; L8.9). The service kept `FEX_APP_DATA_LOCATION` and `FEX_APP_CONFIG_LOCATION`, so GameNative's per-program file for RockstarService.exe applied. 0006's need is untested (kit/wine/README.md:24). The expert file also tags the claim [F7], so the label is wrong as well. This file is staged for the chain (chain-inbox MD13) and would carry the error in. | [verified at source] |

### Gaps

| # | Gap | Severity | Where |
|---|---|---|---|
| G2.1 | **Why only Launcher.exe needs TSO: the mechanism is unexplained.** The first suspect is PE volatile metadata. MSVC (VS2019 16.x on) emits `/volatileMetadata` into the load-config directory. FEX, with TSO on and `VolatileMetadata` on (default), uses it to apply TSO only to listed accesses. Code without it (clang-cl builds such as CEF, or an old MSVC like Legacy's 2013-era GTA5.exe) gets all-or-nothing. Cheap checks on the Chromebook: `llvm-readobj --coff-load-config Launcher.exe RockstarService.exe GTA5.exe libcef.dll`, looking for `VolatileMetadataPointer`. If Enhanced's GTA5_Enhanced.exe (a 2025 MSVC build) carries volatile metadata, then TSO on with metadata may be nearly free for Enhanced's main module. That would change the play preset for Enhanced (chain C7.3/L13.14). | high | chain/13 (an O line with an expectation), expert/fex/09 |
| G2.2 | **The four TSO variables were never bisected.** 0009 sets TSOEnabled, VectorTSO, MemcpySetTSO and HalfBarrierTSO together. Prediction: TSOEnabled alone (with the default half-barrier) suffices, since STLR release semantics already order earlier stores for scalar flags. VectorTSO would matter only if the race is on a 16-byte SSE store published by a scalar flag. A 4-arm run on the launcher, about 2 minutes each, tells which, and gives the lean build its minimum. The `:tso`-style per-app JSON (AppConfig for Launcher.exe) is also untried, and it would replace part of 0009 with configuration. | medium | O-line in chain/13; kit/wine/README.md |
| G2.3 | **No TSO cost estimate on Oryon for GTA5.exe.** The only figure is the Thor's 57.1 against 52.5 fps (about 9 %). The Thor's 8 Gen 2 has Arm Ltd cores, on which FEX turns LRCPC2 off as an erratum (expert/fex/01-tree-build-config.md:359). That means no LDAPUR, so there is an extra address computation on every offset load. Oryon keeps LRCPC and LRCPC2 (STATE), so expect a smaller TSO penalty on the Fold 7 than the Thor's 9 %. Write that as a prediction for the Intermediate-against-Performance A/B. [expertise, medium] | medium | chain/13 L13.14 |
| G2.4 | **No FEX-side profiling recipe for the phone.** FEX's own profiling: its `FEX_PROFILESTATS` or the code-map files, joined to Perfetto CPU samples, to split JIT, dispatcher and thunk time in GTA5.exe. expert/fex/10 covers debugging; the chain has no measurement plan that attributes CPU time to FEX at all. | medium | chain/13 O line; research/fps/07 gap 8 |
| G2.5 | Oryon RNDRRS: whether FEX reports RDRAND and RDSEED to the game on this core. A game or launcher using RDRAND without a CPUID check would fault. Low risk, unrecorded. | low | expert/fex/01 note into chain/13 |

---

## 3. DXVK (72)

### Strengths

1. **The source-level reading of DXVK's device selection is accurate**, and I re-verified it in v3.2:
   - the Vulkan 1.3 gate and 53 features (chain/14-dxvk.md:24, D14.1);
   - Turnip (driver ID 18) against Qualcomm (ID 8), with multi-draw off only on Qualcomm (:27, D14.4);
   - automatic tiler mode on both (:28, D14.5);
   - legacy descriptor sets on both Adreno drivers, with the heap and buffer allow-lists (:30, D14.7).
   [verified at source]
2. **The version ladder's core logic is sound:**
   - 2.4.1-gplasync predates timeline semaphores and the tiler work (:45, D14.22);
   - 2.5 moved all sync to timeline semaphores (:46, D14.23; I verified 2.4.1's VkFence against 2.5's `vkWaitSemaphores`) and added a staging throttle (:64, D14.41);
   - one change per cool session (:87, L14.15).
3. **GameNative strips `DXVK_FRAME_RATE` before launch**, so capping goes through the FPS limiter or `DXVK_CONFIG` (C14.5). A practical catch most users would miss.
4. **The DXGI numbers on the phone are read correctly as DXVK's view of Turnip's heap:** 11,327 MB, budget 4,805 MB (STATE; upstream-dxvk/20).
5. **The A/B hygiene tools are named:** `d3d11.reproducibleCommandStream`, `DXVK_SHADER_CACHE=0` (:56, D14.33).

### Errors

| # | Claim | Where | Why | Label |
|---|---|---|---|---|
| E3.1 | "forcing descriptor buffers on has known costs" | chain/14-dxvk.md:100 (C14.2), resting on D14.33 | Overgeneral. The costs DXVK's code and notes document belong to specific desktop drivers. The allow-lists that leave Turnip out (dxvk_device_info.cpp ~497–545) are a default, not a measurement on Turnip. On this phone DXVK itself is x64 code run by FEX, so DXVK's CPU-side descriptor work is the most expensive it will ever be. Whether descriptor buffers help or hurt here is open, not "known". | [verified at source (allow-lists); expertise, medium (direction)] |
| E3.2 | L14.21: after a 2.7.1-1 loss, "keep 2.4.1-gplasync ... retry 2.5+ on a Turnip with Mesa's KGSL timeline rework !39751" | chain/14-dxvk.md:93; C14.4 at :102 | The line itself admits that a V38 or Banners-AIO arm "tests that fix instead". By mechanism, the zero-timeout fix is the likelier cure (G3.1), so the decision rule points at a draft that may be months away when a released driver may already do it. Not wrong, but the wrong default. | [expertise, medium-low] |

### Gaps

| # | Gap | Severity | Where |
|---|---|---|---|
| G3.1 | **The mechanism of the 2.5 break point on KGSL is not traced.** As far as I know, Turnip on KGSL has no kernel timeline object and uses Mesa's `vk_sync_timeline` emulation over binary KGSL syncobjs. That has two costs a 2.5+ DXVK triggers on every submission. (a) Garbage collection and `vkGetSemaphoreCounterValue` do zero-timeout `vk_sync_wait` calls on pending points. On V30, which lacks the 8 Oct zero-timeout fix (MR 44838 in STATE), these become real waits. (b) Emulated timelines put `vk_queue` in threaded-submit mode on the first wait-before-signal, adding a submit thread. So the prediction: 2.7.1-1 on V38 or a Banners-AIO of 24 Nov or later (both with the fix) loses little or nothing to 2.4.1-gplasync, while on V30 it loses. That makes the driver × DXVK 2×2 the informative first experiment, against the chain's "never change the driver in the same test" (D14.25). Check whether the SM8750 KGSL source has `IOCTL_KGSL_TIMELINE_*` (it would let !39751 use native timelines). See whether a Mesa `vk_queue` submit thread appears in a Perfetto trace. | high | chain/14 (an L line under L14.14), chain/12 |
| G3.2 | **No DXVK log or HUD from the phone, ever.** The D3D12 probe's dxgi.dll is the only DXVK code that has run. The first D3D11 run should record `DXVK_HUD=submissions,drawcalls,pipelines,gpuload` (the HUD is free to read even if it costs a few %). Without submissions per frame, the 2.5 throttle (48 MiB staging per flush) cannot be judged. | medium | O14.x; kit/wine ENHANCED-style step for Legacy |
| G3.3 | **The cost of x64 DXVK under FEX is unquantified.** GameNative's DXVK packages are x64. An ARM64EC DXVK (built upstream since 2.x with the arm64ec cross file, and used by other Windows-on-Arm stacks) would run the D3D11-to-Vulkan translation natively. This is the same blind spot as G4.1, for Legacy. | high | chain/14 B line |
| G3.4 | gplasync's async pipeline compile spills `VK_PIPELINE_CREATE_*` work onto threads. On FEX-translated x64 that is more threads in the JIT. The number of compile threads (`dxvk.numCompilerThreads`) is unset and unexamined on an 8-core phone with 2 performance cores. | low | chain/14 S line |

---

## 4. VKD3D-Proton and DX12 for GTA V Enhanced (68)

### Strengths

1. **The singleton-device catch is a beyond-senior finding.** VKD3D-Proton returns the existing device for a later `D3D12CreateDevice` at any level, so only the first "create at" line in each pass tested anything (chain/15-vkd3d-proton.md:25, D15.4; :76, L15.6). It turns the probe's "11_0 ... 12_2: ok" lines from evidence into noise. [verified at source in the chain's citations]
2. **The tiled-resource tier rules are read from `libs/vkd3d/device.c`** (:23, D15.2; L15.3 at :73), including that 3.1 gives tier 2 or tier 4, never 3 (exam dx12.md:132 corrects this).
3. **The hook fix is pinned to the macro.** PR #3217 gives the 18 command-queue vtable entries `hybrid_patchable` only under `#ifdef __arm64ec__` (:60, D15.39), and Valve's 11.0-3 lacks it while Experimental has it (:50, D15.29; L15.18 at :88). That is precise provenance.
4. **Package provenance:** GameNative's 3.1-gn1 is the x64 build, by recipe and version id (:58, D15.37; L15.9 at :79), with the one unread header named as an open item with exact commands (:138, O15.2).
5. **Feature level 12_0, not 12_1 or 12_2** (:97, C15.3). 12_1 would claim rasterizer-ordered views and conservative rasterization the driver lacks in the way games use them. That is correct and decision-relevant.

### Errors

| # | Claim | Where | Why | Label |
|---|---|---|---|---|
| E4.1 | "Tiled resources work on Turnip. A tiled (reserved) buffer and a tiled texture are both created." Also STATE's "tiled resources" for the probe, C15.1's "tiled resources belong to Turnip Gen8 V30", and exam grading's "the probe made a real tiled buffer and texture" | kit/wine/ENHANCED.md:58; research/STATE.md:37; chain/15-vkd3d-proton.md:95 (C15.1); chain/exam/grading/dx12.md:17 | The probe calls only `CreateReservedResource` (kit/wine/tools/d3d12probe/f7d3d12probe.c:598–618). Nowhere does it call `UpdateTileMappings`, `CopyTileMappings` or `GetResourceTiling`, so `vkQueueBindSparse`, and with it Turnip's KGSL bind path for virtual buffer objects, never ran. Creation shows the driver accepts sparse flags; it does not show binding, unmapped-tile reads (tier 2 requires reads of unmapped tiles to return zero) or aliasing work. The claim should read "reserved resources can be created", and the stop rule in STATE ("a driver that fails ... the tiled buffer and texture lines is out") tests only creation. Audit 08 (:136) caught a pass-1/pass-2 mix-up in the summary, not this. | [verified at source] |
| E4.2 | Framing of the x64 package: "the hook fix is moot", and ARM64EC "would move them, bringing back the hook question" | chain/15-vkd3d-proton.md:79 (L15.9), :82 (L15.12), :131 (B15.2), :138 (O15.2) | Not a factual error, an inverted judgment. An ARM64EC vkd3d-proton 3.1 has the hook fix compiled in (D15.39); that is the configuration upstream built the fix for. The x64 package is not "the safe norm" but the slow path: VKD3D-Proton's command-list recording, descriptor copies and barrier tracking, the hottest CPU code in DX12 translation, run JIT-translated by FEX. Every Vulkan call also crosses an x64-to-ARM64EC thunk. GameNative's CI also builds an ARM64EC package (D15.37). The chain has no line that estimates this cost or proposes the A/B. | [verified at source (the macro, the CI); expertise, medium (the cost)] |

### Gaps

| # | Gap | Severity | Where |
|---|---|---|---|
| G4.1 | **A performance A/B of x64 against ARM64EC VKD3D-Proton 3.1 for Enhanced, designed around the hook.** Arms: (a) GameNative's x64 3.1-gn1; (b) ARM64EC d3d12 and d3d12core with the hook fix, and x64 DXVK dxgi.dll. Keeping dxgi x64 matters because the game may hook DXGI swap-chain vtables, for which DXVK has no trampolines (audit 08 finding 11 touches this). Expectation: (b) cuts the render-thread CPU time markedly in CPU-bound scenes; the crash risk is limited to DXGI hooks. | high | chain/15 B line and O line; kit/wine/ENHANCED.md |
| G4.2 | **A real tiled-resource probe.** Extend f7d3d12probe: `CreateHeap`, then `UpdateTileMappings` of tile 0 of the reserved buffer, then `CopyBufferRegion` into it and a readback. Read an unmapped tile (expect zeros at tier 2). Do the same for one tile of the reserved texture. About 80 lines; it makes E4.1's stop rule real. | high | B15.x; kit/wine/tools/d3d12probe |
| G4.3 | **D15.1's 1,000,000 update-after-bind descriptors are not checked against the stock driver**, only against Turnip. If 512.800.39 reports fewer for some type, VKD3D-Proton refuses the device outright, before any feature-level question (test 7's "expect 11_1" may instead be "no device"). | medium | chain/15 D line; adreno-830 test 7 expectation |
| G4.4 | **Which descriptor model VKD3D-Proton 3.1 takes on Turnip is not recorded.** That is descriptor buffers (`VK_EXT_descriptor_buffer`) against legacy sets, and their CPU cost under FEX. L15.12 notes master flipped the heap default, but not what 3.1 does on this driver. `VKD3D_DEBUG=info` and the device log line settle it. | medium | chain/15 D line, from the first Enhanced log |
| G4.5 | **No estimate of Enhanced's memory and residency pressure on a 16 GB phone with a 4.8 GB DXGI budget.** VKD3D-Proton's budget handling (`VKD3D_CONFIG` memory options) is not covered. | medium | chain/15 or research/fps/06 |

---

## 5. GTA V activation investigation (60)

### Strengths

1. **Each launcher fault was got past with a build and a log.** Error 433, the service's silent "Unhandled message", the TSO race, the CEF helpers' window (chain/08: D8.5, D8.6 at :20, D8.17, D8.18; L8.9 at :76).
2. **A tool was built to ask Steam directly** (`steam-cdkey`: `ClientGetLegacyGameKey`, D8.10 at :24), and the result was recorded for both apps.
3. **The withdrawals are honest and marked** (D8.7 at :21; others), and Rockstar's own remedy is captured with the exact menu path (L8.13 at :80).
4. **The full-client routes A, B and C are written as a decision tree with stop rules** (kit/gamenative/FULL-STEAM.md).

### Errors

| # | Claim | Where | Why | Label |
|---|---|---|---|---|
| E5.1 | L8.3: "The real launcher and the stand-in end at the same place, so the stack is not at fault: what is missing is the activation on Rockstar's side" | chain/08-gta-v-on-the-phone.md:70 | A non sequitur. Both paths share GameNative's Steam layer: the headless JavaSteam session, its tickets and the in-container Steam API. A fault there would make both end at the same place. The project's own data point at that layer: `Failed to get CDN auth token` (D8.30, :44); `AppID 7 failed to update ownership ticket (Access Denied)`, where AppID 7 is the Steam client itself (D8.31, :45); and, on 3 Dec, Show CD key got no answer at all from Steam in 10 s (`CancellationException`, chain-inbox/2026-12-04-merged-branches/README.md:11, MD1). These suggest a session Steam does not fully trust. That proves nothing, but it is a live rival to "the account". | [verified at source (the chain's data); expertise, medium (the reading)] |
| E5.2 | "Blocked by the account, not by code" (STATE Legacy row; C8.3) | research/STATE.md (the Legacy row); chain/08:94 (C8.3), resting on L8.3/L8.4 (:70–71) | Stronger than the evidence. `Fail` for 3240220, which has no key, is expected whether the account lacks a key or the request is refused. So it is not the control audit 05 item 5 says it is (I disagree with that item). No positive control exists: a key that this account does have, fetched by the same tool, would show the tool works. Say "most likely the account; the Steam session is not ruled out". | [verified at source; expertise, medium] |

### Gaps

| # | Gap | Severity | Where |
|---|---|---|---|
| G5.1 | **The cheap checks before any 100 GB download.** (a) Steam's licences page (store.steampowered.com/account/licenses, readable on the phone's browser) shows the package and how it was acquired: a gifted, family-shared or complimentary package explains a missing key outright. (b) The Rockstar Games Social Club account's linked platforms and games list shows whether the Steam account is already linked to another Rockstar account, a well-known cause of Activation Required. (c) On a PC, start the Legacy install in Valve's client and pause it at once, then look at Manage › CD Key. Rockstar's "generate on install" wording suggests the key may appear at install start, without 105 GB. None is in the chain. | high | chain/08 O lines ahead of route B/C; STATE Legacy row |
| G5.2 | **No model of how the launcher proves Steam ownership.** It uses a Steamworks ownership proof from the running Steam client (an app or encrypted ticket through the Steam API that RockstarSteamHelper or the launcher calls) before it falls back to asking for a code. Which Steam API implementation answers in GameNative's container, the stand-in or a real `steamclient`, and what it returns, is never traced. A Steam-API trace (patch 0004's syscall log, or `steam_api64` exports hooked by WINEDEBUG relay on that one module) would show whether the ticket request fails. That would separate E5.1's two hypotheses. | high | chain/08 (a D/O pair); kit/gamenative/README.md |
| G5.3 | **No positive control for `steam-cdkey`** (G5.1/E5.2). Any title on the same account that shows a key in Valve's client. | medium | kit/tools/steam-cdkey/README.md; D8.10 |
| G5.4 | **The B8.4 build may be unnecessary.** Starting `steam.exe` without `-silent` inside the container (a Steam Type Normal container with the executable path pointed at Steam) might show the client window with no GameNative build. Try it before patch 0005's APK. Route C's new stop at *steamwebhelper is not responding* (MD2, chain-inbox README.md:12) makes `-cef-disable-gpu` or `-no-cef-sandbox` the obvious next flags. | medium | chain/08:115 (B8.4); FULL-STEAM.md |

---

## What the project's audit and exam missed or rated too generously

- **The Wine LLM-code rule (E1.1):**
  - Audit 05 item 3 (audit/2026-12-03/05-gta-v-and-wine.md:361) asked for the check but called it offline-uncheckable, and the chain still says "as it is" in five places.
  - The exam's Wine grading (chain/exam/grading/wine.md) did not mark the upstream route as a problem. *(5 Dec: no must-have point in wine.md names the route; the chain's lines that do wait in the inbox as GRD3.)*
  - This is the single most consequential miss in my area. It affects C8.2, C13.3, L13.10, B13.5 and STATE open item 4.
- **Tiled resources (E4.1):**
  - Audit 08 (:136) found a pass-1/pass-2 mix-up in the probe summary but accepted that tiled resources "work".
  - The exam's DX12 grading wrote "the probe made a real tiled buffer and texture [F7]" (dx12.md:17) and graded that question correct. Creation is not binding. *(5 Dec: marked in the last section of [dx12.md](../../chain/exam/grading/dx12.md), and of [turnip.md](../../chain/exam/grading/turnip.md) for its Q3; `chain verify` V15 reads the probe's code.)*
- **expert/fex/09's stale "0006 Needed" (E2.1):** outside the audit's scope, but now staged for the chain (MD13). It should be fixed before it is folded in.
- **Audit 05 item 5:** reading Enhanced's `Fail` as a control is a logic error (E5.2). The audit made the "blocked by the account" case look stronger than it is.
- **Audit 08 finding 1:** the ladder changes two things and skips cheap tests. I agree, and I sharpen it with a mechanism: KGSL's emulated timelines plus V30's missing zero-timeout fix (G3.1). That turns "test V38 or AIO too" into a prediction and a reason to break D14.25's "never change the driver in the same test" once, deliberately, as a 2×2.
- **Neither audit asks what the x64 translation stack costs** (G3.3, G4.1). The chain treats GameNative's x64 DXVK and VKD3D-Proton as a safety property (L15.9, B15.2 "rejected"). It is the largest CPU-cost question in the Windows layer and has no line.
- **The exam's grades in this area are too high for the mechanism depth shown:** DX12 3 correct of 4 and DXVK 3 of 4. The questions reward recall of the chain's conclusions, and the conclusions are right in the narrow sense; none probes why (the KGSL sync path, volatile metadata, the cost of x64 under FEX).

## The ten actions I would take first

1. Mark B13.5 rejected and switch to B13.6 (a plain-words bug report). Add Wine's rule to expert/00-ai-rules.md.
2. Fix ENHANCED.md:58, STATE's Enhanced row and C15.1 to "reserved resources are created; binding untested", and add the tile-mapping probe (G4.2).
3. Fix expert/fex/09:189, :196 and :429, and 0006's commit message, to the D8.15/D8.16 reading.
4. Rewrite L8.3 and soften C8.3 and STATE's Legacy row to name the Steam-session hypothesis (E5.1, E5.2).
5. Read Steam's licences page and the Social Club linked accounts (G5.1); they are free and may end the investigation.
6. Read the volatile metadata of Launcher.exe, RockstarService.exe and GTA5.exe with `llvm-readobj` (G2.1), and Enhanced's exe once downloaded.
7. Count unnamed-semaphore syscalls in GTA5.exe on 7014 before rebuilding for #142 (G1.2).
8. Plan the first DXVK 2.5+ test as a 2×2 against V30 and V38/AIO (G3.1).
9. Add an ARM64EC d3d12/d3d12core arm for Enhanced with x64 dxgi (G4.1).
10. Bisect the four TSO variables on the launcher (G2.2) before the lean build.

## Web sources (search snippets; pages not opened, as list.winehq.org and gitlab.winehq.org were unreachable)

- Wine developer list, "Question about AI-generated code policy": https://list.winehq.org/archives/list/wine-devel@list.winehq.org/thread/SHBLBIUULSXYGRDRBLMICJ4Y2HWGV364
- Wine developer list, "USB Printing ... & AI Assisted Code Contributions Policy": https://list.winehq.org/hyperkitty/list/wine-devel@list.winehq.org/thread/J4QOBLDNWU6XRIZ6BJ46VZ2WAZIBLO6O/
- wine-devel, 27 April 2026 (Clean Room Guidelines updated with a note on LLM code): https://list.winehq.org/hyperkitty/list/wine-devel@list.winehq.org/message/IRNAUE5R6S43K4ZFYCHFK5Y6XLFN6WVE/
- Mixed News, "Valve's Proton maintainer answers an LLM-assisted crash fix with Wine's ban on LLM code": https://mixed-news.com/en/valve-proton-maintainer-wine-llm-code-rule-space-marine-2-fix/
