# Vulkan research: claims ledger

> *Corrected 3 Dec 2026:* 3 statements below were overturned by later work; each is marked where it stands.

> The decisive claims behind files 01–11, with their label, source (numbers from [sources.md](sources.md)) and how each was checked. Compiled on 2 December 2026.

**How this was checked.** Unlike the FPS study, no second, independent agent re-checked these claims. Instead every claim marked "primary" was read in the primary source itself: the cloned specification, registry or code (S1–S3), or the project's own release page. Where only a press article or summary was available the check column says "secondary", and the reports use the claim with that caution. Dates were checked against release pages, not feed timestamps: the DXVK feed showed edit dates, and the reports use the release dates (see X-04).

## Specification and registry

| ID | Claim | Label | Source | Check |
|---|---|---|---|---|
| V-01 | The newest spec is Vulkan 1.4.369 (20 Nov 2026); no Vulkan 1.5 exists in the registry or spec sources | [doc] | S1, S4 | primary: change log top entry; text search of `vk.xml` and `.adoc` files for 1.5 found nothing |
| V-02 | 32 spec updates in 2026 so far, 33 in 2025 | [doc] | S1 | primary: counted unique change-log entries |
| V-03 | Core version dates: 1.1.70 (7 Mar 2018), 1.2.131 (15 Jan 2020), 1.3.204 (25 Jan 2022), 1.4.303 (3 Dec 2024); 1.3.284 is 5 May 2024 | [doc] | S1 | primary |
| V-04 | Vulkan 1.4 promoted 16 extensions (list in file 01) | [doc] | S1 | primary: `promotedto="VK_VERSION_1_4"` in `vk.xml` |
| V-05 | Roadmap 2026 requires Roadmap 2024 and Vulkan 1.4, 20 named extensions, host image copy, robustness2 features and the raised limits in file 01 | [doc] | S1 | primary: `Roadmap-2026.adoc` |
| V-06 | `VK_EXT_descriptor_heap` arrived in 1.4.340 (23 Jan 2026); `VK_EXT_descriptor_buffer` and `VK_NV_per_stage_descriptor_set` are marked deprecated by it | [doc] | S1, K1 | primary: change log and `deprecatedby` attributes |
| V-07 | Descriptor heaps need no image-view or sampler objects; writes are batched; two heaps with reserved ranges; push data replaces push constants; old shaders map through set/binding mappings; `SPV_EXT_descriptor_heap` adds heap built-ins | [doc] | S1 (proposal) | primary |
| V-08 | 97 new extensions in 2025–2026: 29 KHR, 21 EXT, 47 vendor | [doc] | S1 | primary: parsed "New Extensions" sections, every name on each line, duplicates and an update note removed |
| V-09 | Host-side acceleration-structure and micromap builds deprecated in 1.4.356 (3 Jul 2026) | [doc] | S1, K9 | primary |
| V-10 | `VK_KHR_portability_subset` will be removed from the spec and headers in the SDK planned for mid-December 2026; MoltenVK deprecated | [doc] | K5 | primary (Khronos post); the removal itself is in the future |
| V-11 | `SPV_EXT_cooperative_vector` exists (first revision 27 Jul 2026); no `VK_EXT_cooperative_vector` in `vk.xml` | [doc] | S1, S2 | primary |
| V-12 | Spec 1.4.369 replaced "undefined values" with "poison"; `SPV_KHR_poison_freeze` first revision March 2026 | [doc] | S1, S2 | primary |
| V-13 | 1.4.368 removed a wrong appendix claim that `maxPushDescriptors` was raised to 32 | [doc] | S1 | primary |
| V-14 | KHR surface and swapchain maintenance1 arrived together in 1.4.321 (4 Jul 2025) | [doc] | S1 | primary (first parse missed the second name on the line; fixed) |

## Presentation

| ID | Claim | Label | Source | Check |
|---|---|---|---|---|
| P-01 | `VK_EXT_present_timing` arrived in 1.4.335 (28 Nov 2025): past-present feedback and target times, offered separately; four present stages; depends on present_id2, surface capabilities 2 and calibrated timestamps | [doc] | S1, K3 | primary |
| P-02 | Mesa 26.1 enabled present timing in RADV, NVK, Turnip, ANV, Honeykrisp and panvk; X11 followed in 26.2 | [doc] | M1 | primary |
| P-03 | Android documents present timing as introduced in Android 17 (API 37) | [doc] | A1 | primary |
| P-04 | The One UI 9 Adreno 830 driver lists `VK_EXT_present_timing`, present_id2, present_wait2 and `GOOGLE_display_timing`, but not `KHR_present_wait`. *Corrected 3 Dec 2026 ([the Adreno 830 report](../adreno-830/README.md), sections 3.1 and 7):* the first three come from Android 17's own Vulkan loader, for any driver; `GOOGLE_display_timing` is there on Android 16 too, the owner's phone included **[F7]** | [doc] | M9 | primary (FauxVkDB's copy of the driver's list); the owner's Android 16 driver is unchecked |
| P-05 | DXVK 3.2 uses present timing only with VSync on and Gamescope WSI or Wayland with `commit-timing-v1` | [doc] | T1 | primary |
| P-06 | vkd3d-proton 3.0.1 (6 May 2026) uses present timing for SyncInterval above 1 | [doc] | T3 | primary |

## Drivers

| ID | Claim | Label | Source | Check |
|---|---|---|---|---|
| D-01 | Mesa 26.0 added KosmicKrisp and the gen8 (Adreno 8xx) foundations in Turnip | [doc] | M1 | primary |
| D-02 | RADV descriptor heaps: opt-in in 26.1, default in 26.2 | [doc] | M1, M2 | primary |
| D-03 | NVK gained `VK_EXT_mesh_shader` in 26.2 | [doc] | M1 | primary |
| D-04 | Turnip gained maintenance9 and Android buffer plumbing in 26.2; `QCOM_rotated_copy_commands` and image-compression control in 26.3 | [doc] | M1 | primary |
| D-05 | No Mesa release up to 26.3 lists descriptor heaps or mesh shaders for Turnip | [doc] | M1, F3 | primary (release-note search); Mesa main not checked |
| D-06 | Turnip is Vulkan 1.4 conformant on Adreno 7xx and full 1.3 on 6xx | [doc] | M3 | secondary (Collabora, a contributor) |
| D-07 | AMDVLK was discontinued on 15 Sep 2025 in favour of RADV | [doc] | M8 | secondary, consistent across three sources |
| D-08 | KosmicKrisp passed the 1.3 CTS in Oct 2025 and the 1.4 CTS in Sep 2026 | [doc] | K5, K8 | primary (Khronos) |
| D-09 | Every stock Qualcomm driver seen on Adreno 830 phones reports Vulkan 1.3.284; 891.14 reports 1.3.351 | [report] | F3, M9 | carried over from the repository's checked notes |
| D-10 | The One UI 9 driver lacks graphics pipeline libraries, shader objects, extended dynamic state 3, pipeline binaries, memory budget, host image copy, pipeline robustness, unified image layouts, descriptor heaps, mesh shaders, interlock and ray-tracing pipelines | [doc] | M9 | primary: alphabetical gaps in the fully visible parts of the extension list |
| D-11 | Turnip has hardware ray queries on Adreno 740+ | [doc] | M5 | secondary (merge-request title and conference talk) |

## Translation layers

| ID | Claim | Label | Source | Check |
|---|---|---|---|---|
| X-01 | DXVK's code requires `apiVersion` ≥ 1.3 (`DxvkVulkanApiVersion = VK_API_VERSION_1_3`), in both the v3.0 tag and 2 December main | [doc] | S3 | primary: source read |
| X-02 | DXVK's required feature list (file 07), including BC compression, robustness2 null descriptors, maintenance5/6 and load/store-op-none; transform feedback is optional in code | [doc] | S3 | primary |
| X-03 | DXVK's wiki says a Vulkan 1.4 driver and lists transform feedback as required | [doc] | T2 | primary |
| X-04 | DXVK release dates: 3.0 25 Jun, 3.0.1 5 Jul, 3.0.2 17 Jul, 3.1 28 Aug, 3.1.1 15 Sep, 3.2 26 Nov 2026 | [doc] | T1, S3 | primary: release pages and the signed v3.0 tag date (the Atom feed showed later edit times) |
| X-05 | DXVK switches to tiler mode on Turnip and Qualcomm drivers (and others) | [doc] | S3 | primary |
| X-06 | DXVK 3.0 uses descriptor heaps by default where supported; NVIDIA needs 595.84+; descriptor-buffer path deprecated | [doc] | T1 | primary |
| X-07 | DXVK says it gives no first-party support to Android or mobile drivers | [doc] | T2 | primary |
| X-08 | vkd3d-proton hard requirements: Vulkan 1.3, 1,000,000 update-after-bind descriptors, robustness2, push descriptors and two features | [doc] | T3 | primary (README) |
| X-09 | vkd3d-proton 3.1: Steam Frame supported, Qualcomm fixes, Arm64 builds, Wave32 workarounds, descriptor heaps opt-in, SM 6.9, KHR OMM | [doc] | T3 | primary |
| X-10 | vkd3d-proton 3.0 prefers push descriptors over BDA on Qualcomm GPUs | [doc] | T3 | primary |
| X-11 | Proton 11 Beta 1 (16 Apr 2026) shipped Arm64 builds with FEX-2604; Beta 3 (13 May) FEX-2605 | [doc] | T5 | secondary (press reports of the release notes) |
| X-12 | The Steam Frame uses Turnip for Vulkan and Zink for all OpenGL | [doc] | M2, M4 | secondary (Phoronix quoting Valve's developer; Igalia) |
| X-13 | GameNative's container on the owner's phone ran with `WRAPPER_VK_VERSION=1.3.284`, `WRAPPER_EMULATE_BCN=3` and `TU_DEBUG=noconform,nolrz` | [F7] | F1 | phone output |
| X-14 | LRZ is Adreno's binning-time coarse depth rejection | [doc] | Q4 | primary (Qualcomm documentation) |
| X-15 | Removing `nolrz` on a post-26.1 Turnip is worth an A/B. *Corrected 3 Dec 2026 ([the Adreno 830 report](../adreno-830/README.md), sections 3.4 and 9.3, test 14):* not on V30 or V38: GameNative appends `nolrz` again for every driver name containing "gen8"; the A/B runs on Turnip T30 or Rutabaga-26.10.10 | [inferred] | F4, Q4 | reasoning in file 07, section 7 |

## Android, Adreno and Snapdragon

| ID | Claim | Label | Source | Check |
|---|---|---|---|---|
| A-01 | Android 16 supports Vulkan 1.4; VPA17 will make 1.4 mandatory for new chips; ANGLE required for some apps (16) and most apps (17) on newer devices | [doc] | A2 | primary (Google's slides) |
| A-02 | AVP 2025 covers 80.1% of active Vulkan devices (October 2025); AVP 2022 86.5%; AVP 2021 95.5% | [doc] | A1 | primary |
| A-03 | Adreno 830: three slices, 1.1 GHz (1.2 GHz for Galaxy), 12 MB shared on-chip graphics memory | [vendor] [doc] | Q2 | secondary (press and spec sites agree) |
| A-04 | Snapdragon 8 Elite Gen 5 brief lists Adreno High Performance Memory (18 MB), Tile Memory Heap and Mesh Shading | [vendor] | Q1 | primary (Qualcomm brief; 18 MB figure from press quoting Qualcomm) |
| A-05 | Snapdragon 8 Elite Gen 6 / Extreme Gen 6 announced 22–23 Sep 2026; the Extreme has Adreno Matrix Cores | [vendor] [report] | Q3 | secondary, consistent across several outlets |
| A-06 | `VK_QCOM_queue_perf_hint` appears only on Adreno 840 drivers | [report] | F5 | carried over from the repository's checked evidence |

## Shaders, ML and tools

| ID | Claim | Label | Source | Check |
|---|---|---|---|---|
| H-01 | SDK 1.4.363 is built on SPIR-V 1.6 revision 7 | [doc] | L2 | primary |
| H-02 | Shader Model 6.9 retail with DXC 1.9.2602.16 and Agility SDK 1.619 (long vectors, 16-bit specials, required 16/64-bit ops, DXR 1.2) | [doc] | H2 | secondary (two press reports of Microsoft's notes) |
| H-03 | Shader Model 7 (DirectX accepting SPIR-V) not released as of December 2026 | [doc] | H1, H3 | secondary (Phoronix, February 2026); no later release found |
| H-04 | Slang preferred by 42% in LunarG's 2026 survey (about 27% in 2025) | [doc] | L3 | primary |
| H-05 | Slang v2026.23 released 1 Dec 2026 | [doc] | H6 | secondary (vcpkg port history) |
| H-06 | DXVK 3.0 and vkd3d-proton 3.0 share the `dxbc-spirv` front end | [doc] | T1, T3 | primary |
| H-07 | Sokatoa launched in March 2026, built on GFXReconstruct, supports Xclipse, Qualcomm and Arm GPUs | [vendor] | R2, L4 | primary (Samsung and LunarG) |
| H-08 | A whisper.cpp user measured Vulkan on an Adreno 840 via Turnip at 4.3× the CPU, with no matrix cores exposed | [other] | H7 | primary (the user's write-up) |

## Not confirmed (used only as leads)

| ID | Lead | Why it is only a lead |
|---|---|---|
| L-01 | A Reddit post said Mesa 26.2 turns descriptor heaps on by default | Confirmed for RADV and ANV (26.2.0's notes: "VK_EXT_descriptor_heap enabled by default on anv, RADV"; ANV's commit `247afa047e`); other Mesa drivers are experimental or absent |
| L-02 | DirectX is moving away from work graphs | Only an interviewer's summary; no Microsoft statement found |
| L-03 | A llama.cpp change tuned KHR cooperative-matrix support for Adreno, implying an Adreno driver exposes it | Read in a mirror of the release notes; which driver was not found |
| L-04 | The owner's Android 16 driver (512.800.39) has the same extensions as the One UI 9 build | Not read; see file 11, item 1. *Corrected 3 Dec 2026 ([the Adreno 830 report](../adreno-830/README.md), sections 3.1 and 7):* most likely not: six One UI 9 entries come from Android 17's loader and one (`VK_EXT_rasterization_order_attachment_access`) is newer than this April 2025 build, so it most likely lists 164 **[inferred]**. The phone's own log of 1 Dec already shows display timing, but no sparse aliasing, graphics pipeline library or mesh shaders **[F7]**; the full list is still unread |
| L-05 | The Steam Frame has shipped | Not checked after August 2026 reports of "later this year" |
