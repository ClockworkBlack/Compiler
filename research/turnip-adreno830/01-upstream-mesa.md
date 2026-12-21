# 01 Upstream Mesa: the Adreno 830 in Turnip

> *Corrected 3 Dec 2026:* 5 statements below were overturned by later work; each is marked where it stands.

Read from Mesa's GitLab on 2 and 3 December 2026: the `main` branch at `a41b0ca0` (3 Dec 2026, 00:54 UTC), the 26.3 stable branch, the release tags, 341 merge requests labelled `turnip`, `freedreno` or `ir3` and updated since 1 September 2026, and the commit history of the device table. Everything here is **[doc]** unless labelled otherwise.

## In short

- The A830 entered Mesa `main` on 17 February 2026 and shipped first in **Mesa 26.1.0** (6 May 2026). Igalia set it up so that "Turnip there runs on top of KGSL", the Android kernel driver your phone uses.
- The A830 is "A8xx gen 1" in Mesa: 12 MiB of tile memory (GMEM), 3 slices, 6 colour caches, 64-wide waves, 32 KiB of compute shared memory.
- Upstream Turnip offers **Vulkan 1.4** on it, with ray queries if the kernel's fuse allows. It has **no mesh shaders, no ray-tracing pipelines and no 64-bit floats**.
- **Mesa 26.3.1** (18 Nov) has the KGSL sync fixes and the 1 GiB buffer fix. Most later A830 fixes are only in `main` until **Mesa 27.0**: first candidate 13 January 2027, the final release on 3 February 2027 or soon after.

## 1. How the A830 got into Mesa

| Date merged | What | Merge request (author, employer by e-mail) | First release |
|---|---|---|---|
| 8 Dec 2025 | First Adreno "gen 8" support: the A840 (8 Elite Gen 5) and the X2-85 laptop GPU. "Performance features (lrz/etc), and turnip support will come over time" | !38450 (Rob Clark, Qualcomm) | 26.0 |
| 19–20 Jan 2026 | Turnip's gen 8 support merged for Mesa 26.0, announced for the Snapdragon X2 and the 8 Elite Gen 5; variable-rate shading left off while "some issues are still being worked through" | Phoronix, 20 Jan 2026 | 26.0 |
| 20 Jan 2026 | Double-wide (128-lane) waves turned off for all gen 8 GPUs | commit `eb43e95d` (Rob Clark) | 26.0 |
| 17 Feb 2026 | **A830 properties set up**: "A new GPU ID for a830 is also added, Turnip there runs on top of KGSL" | !39874 (Žan Doberšek, Igalia) | **26.1.0** (6 May 2026) |
| 11–19 Mar 2026 | A830 renamed before its first release; "a830 bringup fixes" (a register-bank fix and the upstream chip ID) | !40283, !40458 (Rob Clark) | 26.1.0 |
| 20 Apr 2026 | The forced `TU_DEBUG=flushall` on every A8xx removed: a wait before indirect draws replaces flushing everything | !40550 (Žan Doberšek) | 26.2.0 (5 Aug 2026). *Corrected 3 Dec 2026 (Mesa's `docs/relnotes/26.1.0.rst` and `26.2.0.rst`, read 3 Dec):* **26.1.0** (6 May 2026). Its release notes already list the commit, "tu/a8xx: remove enforced TU_DEBUG_FLUSHALL", and 26.2.0's list it again |
| 19 Aug 2026 | Chip ID for "A830v1", tested on weston and glmark2 | !43878 (Qualcomm) | 26.3.0 |
| 8 Oct 2026 | **KGSL sync fixes**, "fixes some issues in the wild". The key one: "Apparently due to incorrect handling of 0 timeouts we starved GPU" | !44838 (Danylo Piliaiev, Igalia) | **26.3.0** (9 Nov 2026) |
| 22 Oct 2026 | A8xx: large indirect draws split | !44352 (Qualcomm) | `main` only; backport !45525 open |
| 4 Nov 2026 | A8xx buffer descriptors of 1 GiB and more keep their size (Unreal Engine 5.5 games through vkd3d-proton) | !45930 (airidosas252) | 26.3.0 (backported) |
| 4 Nov 2026 | A8xx partial LRZ fast-clear fixed (LRZ is the low-resolution depth buffer that skips hidden pixels early) | !45918 (Danylo Piliaiev) | `main` only |
| 9 Nov 2026 | Wait before reading back just-written registers; stale shader-stage addresses cleared | !45937, !46105 | `main` only |
| 11–21 Nov 2026 | KGSL: calibrated timestamps, 32-bit command buffer address rollover, a 256 GiB address-space fallback, single-queue waits | !46108, !46114, !45673, !46332 | `main` only. *Corrected 3 Dec 2026 (chain D12.66):* !46332, the single-queue wait repair (`baa85bd` in `main`), is staged for 26.3.2 as `9a9055f5`; the other three stay in `main` only. 26.3.2 was still untagged at 18:04 UTC on 3 Dec |
| 19–20 Nov 2026 | A8xx vertex (VPC) cache groups reworked, then two typos fixed; one typo hung "every app on an Adreno 840" (Banners-Turnip's notes) | !46240, !46551 | `main` only |
| 24 Nov 2026 | **A830 private-memory fix**: the A830 lays out per-wave private memory with padding that the A840 does not, so Mesa under-allocated it and some Unreal Engine 5 games wrote out of bounds. Now doubled on gen 1 (quirk QCTDD10982019) | `f6e1717e`, !46640 (Rob Clark); issue #16956 (Lucas Fryzek). *Corrected 3 Dec 2026 (chain D12.67):* the fix itself is `791d6d0` ("Implement QCTDD10982019 for gen8"); `f6e1717e`, merged beside it, says "no functional change" | `main` only |
| 25 Nov 2026 | Descriptor prefetch limits per GPU, "measured on a740, a750 and a830"; a shader-compiler fix for Xbox 360 recompiled shaders (issue #16161, "black screen on Adreno 830") | !46648, !46588 | `main` only |
| 30 Nov 2026 | Device names always start with "Turnip" | !46694 | `main` only |
| 1 Dec 2026 | Faster compute dispatches that write compressed (UBWC) images; GPU-patched visibility stream into IB2s | !46796, !46146 | `main` only |

"`main` only" means the fix is not in any 26.x release as of 3 December 2026. The 26.3 stable branch was checked by commit title, because stable fixes are cherry-picked with new commit IDs.

## 2. The A830's entry in Mesa's device table

From `src/freedreno/common/freedreno_devices.py` in `main`:

| Setting | A830 value | What it means |
|---|---|---|
| Chip IDs | `0x44050001` (KGSL, your phone's kernel), `0xffff44050000` and `0xffff44050001` (Linux msm), `0x44050100` (A831, KGSL) | Turnip recognises the A830 by the number Samsung's kernel reports. Another owner's Fold 7 (SM-F966U) report on FauxVkDB sits under GPU ID `5143-44050001`, the same ID **[F7, SM-F966U]** |
| Family | A8xx **gen 1** (with the A810, A812, A825) | The A829, A840 and X2 laptop GPUs are gen 2. Gen 1 differs in register file size and the private-memory quirk above |
| GMEM | 12 MiB | On-chip tile memory for tiled ("GMEM") rendering. Samsung's kernel source says the same, 12 MiB **[doc]** |
| Slices, colour caches (CCU) | 3 slices, 6 CCUs | |
| Tile alignment, largest tile | 96 × 32 pixels; 16,416 × 16,384 | |
| Compute shared memory | 32 KiB | Some community builds raise it to 64 KiB, which fails Vulkan conformance tests on an A830 ([03](03-community-builds.md)) |
| Double-wide waves | off (`supports_double_threadsize = False`) | Subgroup size is 64 only. Since January 2026 for all gen 8 |
| Dual wave dispatch | on | |
| Register file | 96 vec4 per wave (gen 1; gen 2 has 128) | Fewer registers than the A840, so more spilling in big shaders |
| Largest texel buffer, storage buffer | 2²⁹−1 elements; 2³¹−1 bytes | |
| Ray intersection hardware | yes, behind a software fuse | See section 3 |
| "Magic" registers | a short A8xx-wide list | The comment in the table: on A8xx "the chicken bit and most other non-ctx reg programming moves into the kernel". This is why some fixes now need a kernel change ([02](02-the-fold-7-as-a-turnip-target.md)) |

One open TODO in the same file: the A810/A812 entry turns off texture prefetch in the fragment shader and says it is "possibly also needed for a830". One builder turns it off for the A830 in a separate tuned variant **[doc]**.

## 3. What upstream Turnip offers on an A830 through KGSL

From `src/freedreno/vulkan/tu_device.cc` and `tu_knl_kgsl.cc` in `main`:

- **Vulkan 1.4**, version 1.4.368 (the headers' version), conformance version 1.4.6.1, for every GPU from the A7xx on.
- **Device name** "Turnip Adreno (TM) 830". It gets the suffix " (raytracing disabled)" when the kernel's software fuse says ray tracing is off. Builds before 30 November may leave out the "Turnip" prefix. *Corrected 3 Dec 2026 (chain D12.72):* only builds that carry !46694 (30 Nov) have the prefix: Banners-Turnip from v27.0.0-20261130-r4 on. Banners' -r3 (also of 30 Nov), R3 (tag `v40`) and V38 print "Adreno (TM) 830", and V30 "Adreno (TM) 830 ()".
- **Ray queries** (`VK_KHR_ray_query`, `VK_KHR_acceleration_structure`) only when the kernel answers yes to `KGSL_PROP_IS_RAYTRACING_ENABLED`. Samsung's kernel reads that from a fuse bit **[doc]**. A Galaxy Z TriFold (same chip, Samsung Android 16) ran Turnip with ray queries on **[report]**. Samsung's own driver on the Fold 7's One UI 9 build also offers ray queries **[8E]**.
- **No ray-tracing pipelines** (`VK_KHR_ray_tracing_pipeline`) and **no mesh shaders** (`VK_EXT_mesh_shader`) upstream. Both exist only in out-of-tree patches ([03](03-community-builds.md)).
- **Sparse memory**: sparse binding and residency are on whenever the kernel supports "virtual buffer objects". Samsung's SM8750 kernel enables them on every Adreno except the A650 **[doc]**. Your DirectX 12 probe confirms tiled resources tier 2 on the Fold 7 **[F7]**.
- **Subgroups**: 64 lanes, minimum and maximum. No `shaderFloat64`.
- **Compressed images**: UBWC versions 1 to 6 are accepted. Older builds stopped with "unknown UBWC version 0x5" on these phones; that is fixed.
- **Present wait** (`VK_KHR_present_wait`, `present_id`) is offered only where Mesa builds its own window system. Inside adrenotools apps on Android it is not, and none of the six Turnip builds compared from FauxVkDB's A830 reports has it **[8E]** ([03](03-community-builds.md#3-what-each-driver-offers-on-an-a830)).
- **Game fixes built in**: Turnip's own game list turns on fixes for vkd3d-proton (every DirectX 12 game), DXVK and Unreal Engine 5 titles. It has no entry for GTA V. Since 19 November it also makes every descriptor set available to vkd3d-proton (!46441).

## 4. In flight: open merge requests that matter for the Fold 7

| MR | What | Why it matters on a Fold 7 | State on 3 Dec |
|---|---|---|---|
| !44464 | Read UBWC compression from SnapAlloc buffer handles | The 8 Elite generation replaced Qualcomm's display gralloc with **SnapAlloc**. Mesa cannot read its handles, so "window system output is corrupted". The author reports it fixed on SM8750 (the A830) and SM8850 | Open since 15 Sep; reviewers positive; asked to split out a separate backend |
| !45973 | Workaround for 10:10:10:2 alpha precision on A8xx with KGSL | KGSL does not set two texture-unit bits on any A8xx phone. Alpha of 1/3 or 2/3 then reads slightly low, which breaks material IDs (War Thunder terrain, RE3 specular) | RFC. Emma Anholt is "not inclined to merge 500 lines of workaround for a broken downstream kernel driver". Rob Clark: "fix for kgsl is on internal gerrit now" |
| !46729 | GMEM rendering with tessellation on A7xx and later | Tessellated games could use tiled rendering instead of being forced to system memory | Open |
| !46139 | A8xx: wait before reading resolved input attachments in GMEM | A correctness fix for A8xx tiled rendering | Open |
| !46400 | `VK_KHR_pipeline_binary` | Apps could store and reload compiled pipelines directly | Open |
| !45146, !46204 | `VK_EXT_descriptor_heap`; device-generated commands (A7xx and later) | Both help vkd3d-proton (DirectX 12) | Open |
| !46726 | `VK_KHR_maintenance10` | | Open |
| !46687 | Decode the AQE (the GPU's asynchronous queue engine) in Mesa's tools | "The first step towards upstreaming mesh shader and RT pipeline support" (Connor Abbott) | Merged 18 Dec (opened 24 Nov) |
| !47485 | `VK_EXT_mesh_shader` on A8xx through the AQE: mesh and task shaders run as compute, the AQE draws each meshlet (71 commits, Connor Abbott) | Native mesh shaders for the A830 wherever the kernel reports the AQE on; the A750 is left out for firmware bugs | Open since 15 Dec, needs a rebase (read 21 Dec) |
| !47572 | Pipeline memory: reserve generously, then trim to the exact size | Less driver memory per pipeline; follows an out-of-memory report from an AYANEO Pocket FIT Elite, Adreno 830 (work item 16970) | Open since 17 Dec |
| !47671 | Indirect draws keep their per-draw constants when the vertex shader reads the draw index | Fixes a fault seen on an Adreno 830 in Detroit: Become Human; only for shaders that read the draw index, which Direct3D translations do not | Open since 20 Dec |
| !39751 | KGSL timeline-based queues and sync | A builder's notes link it to DXVK 2.5+ speed on KGSL | Draft since Feb |
| !47010, !47011 | 32-bit image layout overflow; VM_BIND fence wait at device destroy | Large images; clean shutdown | Opened 2 Dec |
| !46692 | Wildcard chip IDs for KGSL entries | No change for the A830, which already has a KGSL entry | Open |
| !45525 | Backport of the A8xx indirect-draw split to 26.3 | Would bring one A8xx fix to a stable release | Open since 22 Oct |

## 5. Who does the work

Commits touching `src/freedreno` from 1 June to 2 December 2026, counted by e-mail domain (899 commits; full table in [data/freedreno-commits-by-domain.tsv](data/freedreno-commits-by-domain.tsv)):

| Commits | Domain | Main authors |
|---|---|---|
| 349 | igalia.com | Danylo Piliaiev (113), Emma Anholt (109), Job Noorman (64), Karmjit Mahil (39) |
| 228 | oss.qualcomm.com | Dmitry Baryshkov (133), Rob Clark (94) |
| 46 | qti.qualcomm.com | Sahitya Kandru (23), Tupili Krishna Gowtham Reddy (12), Vamsi Chitta (6) |
| 121 | gmail.com | Connor Abbott (66), Artem Peshkov (8; also "Hugo223", 3) and others |
| 89 | collabora.com | Valentine Burley (78) |

So **274 of 899 commits (30%) came from Qualcomm addresses**. *Corrected 3 Dec 2026 ([data](data/freedreno-commits-by-domain.tsv)):* the data file's 20 domain rows add up to 889, not 899, and its header gives 897 unique IDs; the gap was not recounted. Either way the Qualcomm share is about 30 % (274 of 889 is 30.8 %). Qualcomm also posted Linux kernel (msm) support for the A830 on 9 August 2026, saying Mesa support was "already available" apart from a chip-ID correction. That correction is !43878 above. This matters to Linux handhelds such as the AYN Odin 3, not to the Fold 7, which keeps Samsung's KGSL kernel driver.

Two community developers now also land A8xx fixes upstream: Artem Peshkov (A825, A831, VPC typos, SnapAlloc) and airidosas252 (buffer descriptors).

## 6. Release calendar

From Mesa's `docs/release-calendar.csv`:

- **26.3.2** was planned for 2 December 2026. It was not tagged when checked. Then 26.3.3 on 16 Dec, every two weeks, until 26.3.8 on 24 Feb 2027.
- **27.0.0-rc1** on 13 January 2027, then rc2 (20 Jan), rc3 (27 Jan), and rc4 "or 27.0.0 final" on 3 February 2027.

Builders already label their builds "27.0.0-devel". A "27.0" build today means Mesa `main`, not a release.

## 7. What this means for the Fold 7

- A Turnip built from Mesa **`main` after 24 November 2026** has every upstream A830 fix listed here **[doc]**. A build from a **26.3.x release** lacks the November A8xx fixes, apart from the 1 GiB buffer fix **[doc]**.
- No upstream build fixes the Samsung-side problems yet: the SnapAlloc gralloc (!44464) and the alpha bits (!45973 or a kernel fix). Community builds patch the first; nobody patches the second for KGSL **[doc]**.
- No Mesa release gives the Fold 7 mesh shaders or DirectX 12 ray tracing yet. For mesh shaders the first step merged on 18 December (!46687) and the series itself is in review (!47485, opened 15 December): whether 27.0 has it depends on a merge before that branch is cut. No request for ray-tracing pipelines was among the 60 open Turnip requests on 21 December **[doc]**.
