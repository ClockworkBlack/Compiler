# Mesa in 2026: what changed, what is moving, what is missing

> **Project:** Mesa · **Pin:** `d6cc2dc2e495` (3 Dec 2026) · **AI rules:** [short form](../00-ai-rules.md#mesa)
> **Read this when:** a patch, a bug report or a driver package is from a different month than the pin; you need to know whether a feature or fix is in a release; you are porting an out-of-tree Turnip or ir3 patch; you want to know whose commits to study
> **Read first:** [05](05-turnip-architecture.md), [10](10-adreno-hardware-generations.md) (the A8xx bring-up list this file builds on)
> **Covers:** `git log` of `src/freedreno/`, `src/compiler/nir/`, `src/vulkan/` from June 2024 to the pin; the release tags; `docs/relnotes/`, `docs/relnotes/new_features.txt`, `docs/features.txt`, `docs/release-calendar.csv`, `src/freedreno/vulkan/TODO`; `get_device_extensions()` in `src/freedreno/vulkan/tu_device.cc`

Dates in this file are the dates a commit **landed** (git's committer date, `%cd`), not the author date. The two differ by up to a year for Turnip work that sat in review (`f6c7f16322d` was written in January 2025 and landed 20 October 2025). Some other files here quote author dates; when a date matters, run `git log -1 --format='%ad %cd' <hash>`.

## 1. The model in one screen

- **Four feature releases in 2026**, each branched from `main` on a tag `NN.N-branchpoint`: 26.0 (branched 21 Jan, released 11 Feb), 26.1 (15 Apr, 6 May), 26.2 (15 Jul, 5 Aug), 26.3 (15 Oct, 9 Nov). `main` is `27.0.0-devel`; 27.0-rc1 is due 13 Jan 2027 (`docs/release-calendar.csv`). A commit is in release N if it is an ancestor of `N-branchpoint`, or if it was cherry-picked to the branch later.
- **Adreno 8xx (gen8, the Fold 7's Adreno 830)** reached Turnip in 26.0 (`a9f05399ae4`, 20 Jan 2026, one day before the branch point) and has been corrected in every release since. Several A8xx fixes of November 2026 carry no stable trailer and are only on `main` (section 4).
- **Turnip's Vulkan surface** grew by about two dozen extensions in 2026, among them Qualcomm and Valve extensions for tiled and foveated rendering, subgroup extensions, and maintenance extensions up to `VK_KHR_maintenance9`. It still lacks mesh shaders, ray-tracing pipelines, shader objects, descriptor heaps and maintenance 10 to 12 (section 5).
- **Tiling** gained concurrent binning (on, then off by default), bin merging and skipping for fragment density maps, subsampled images and a C++ autotuner with a new mode; most 2026 Turnip fixes are in these areas ([14](14-pitfalls-and-review-checklist.md#3-the-taxonomy-counted)).
- **NIR's core API changed under every out-of-tree pass**: `nir_def` lost `parent_instr`, `nir_src_parent_instr` became `nir_src_use_instr`, `exact` became `fp_math_ctrl`, `ffma` became strictly fused. **The Vulkan runtime** changed `vk_foreach_struct` and its extension generators (sections 9 and 10).
- **AI disclosure** went from nothing to about 29 % of all commits in November 2026, under a rule that was added in April and tightened in October (section 11).

## 2. Map

| Where | What it tells you | Command |
|---|---|---|
| Tags `26.N-branchpoint`, `mesa-26.N.M` | Which release has a commit | `git merge-base --is-ancestor <hash> 26.3-branchpoint` |
| `git log 26.3-branchpoint..mesa-26.3.1` | What was backported, including picks made before 26.3.0; each pick ends `(cherry picked from commit <full hash>)` | `git log --grep="cherry picked from commit $(git rev-parse <hash>)" 26.3-branchpoint..mesa-26.3.1` |
| `docs/relnotes/<version>.rst` | Release notes: a short "New features" list, then every bug and every commit | `awk '/^New features/,/^Bug fixes/' docs/relnotes/26.1.0.rst` |
| `docs/relnotes/new_features.txt` | Features for the next release; emptied at each branch point | at the pin it has no Turnip line (section 3) |
| `docs/features.txt` | Per-extension driver lists; `tu`, `tu/a7xx+`, `tu/a750+` and so on | `grep -n 'tu' docs/features.txt` |
| `get_device_extensions()` in `src/freedreno/vulkan/tu_device.cc` | The truth for what Turnip exposes, with the per-GPU conditions | read it; it disagrees with `features.txt` in places (section 5) |
| `src/freedreno/vulkan/TODO` | Nothing: one line pointing at `git grep TODO` | section 5 |
| `docs/release-calendar.csv` | Next release dates and managers | rows are deleted as releases happen |

## 3. The release train, and what each release brought Turnip

The tags give the windows (`git log -1 --format=%cd <tag>`):

| Release | Window on `main` (commits that landed between) | Released |
|---|---|---|
| 26.0 | `25.3-branchpoint` (15 Oct 2025) .. `26.0-branchpoint` (21 Jan 2026) | `mesa-26.0.0`, 11 Feb 2026 |
| 26.1 | .. `26.1-branchpoint` (15 Apr 2026) | `mesa-26.1.0`, 6 May 2026 |
| 26.2 | .. `26.2-branchpoint` (15 Jul 2026) | `mesa-26.2.0`, 5 Aug 2026 |
| 26.3 | .. `26.3-branchpoint` (15 Oct 2026) | `mesa-26.3.0`, 9 Nov 2026; `mesa-26.3.1` 18 Nov |
| 27.0 | everything after `26.3-branchpoint` | rc1 13 Jan 2027 (calendar) |

The release notes' "New features" lists name only five Turnip items for the whole year: `VK_KHR_robustness2` (26.0), `VK_QCOM_image_processing` and `VK_EXT_present_timing` (26.1), `VK_GOOGLE_display_timing` (26.2), `VK_QCOM_rotated_copy_commands` (26.3) `[doc]`. The log shows far more. Each line below was placed by ancestry, not by date:

**26.0** (first release with Adreno 8xx):
- `a9f05399ae4` "tu: gen8 support" and its companions (descriptors `eee7a6fb358`, samplers `77e83d1449b`).
- `f6c7f16322d` `VK_EXT_multisampled_render_to_single_sampled` (MSRTSS); `520e3f3a473` `VK_EXT_custom_resolve`; `ad84ae27190` the Qualcomm shader-resolve extension (exposed as `QCOM_render_pass_shader_resolve`; the commit subject says "subpass").
- `ea24dce5e37` concurrent binning on A7xx (later turned off by default, section 6).
- `559ef7342f5` `VK_KHR_robustness2`; `e8c17523dea` ASTC HDR; `b92f7c17da9` fp32 denormals through a soft-float library.

**26.1**:
- `9da2ebf09c0` the A830's properties and `48be91d14ba` its corrected chip id; `88ae2365b26` LRZ re-enabled on gen8.
- Foveation: `b311397151d` and `b3a83021476` (Qualcomm per-view render areas and viewports), `b7a492630ea` bin skipping, `4b87df29b3a` subsampled images.
- `72c12f62ff1` `VK_QCOM_image_processing`; `b26838ed37c` depth clamp control; `ff4e1b9ed90` depth clamp zero-one; `b828bba6f6c` unsized UBO arrays; `10ac4298a35` compute derivatives on A6xx; `9dc3410512d` E5B9G9R9 render targets; `6d69d7e6bfe` device memory report; `e1fd5a4a573` alpha-to-coverage emulation (a drirc option).
- `40ffc052aff` the autotuner rewritten in C++, with `3fcec4762f3` "Preempt Optimize" mode.

**26.2**:
- `9931034dca0` stopped forcing `TU_DEBUG=flushall` on A8xx (before this, every A8xx draw flushed). It landed on main on 20 Apr 2026, after the 26.1 branch point, but was also picked into 26.1: `docs/relnotes/26.1.0.rst` lists it `[doc]`.
- `9ee6a23b8fe` `VK_KHR_maintenance9`; `879dd9ca8c3` internally synchronised queues; `f66e3d74cb3` primitive restart index; `c22e4022a86` deferred image creation for Android buffers.
- drirc moved to a generator (`aa26be6ea94`, see [05](05-turnip-architecture.md#in-flux-at-the-pin)).

**26.3**:
- `2061a5ee618` A830v1 chip id.
- `825523d2eac` quad control, `6f033320547` and `b00b5dd41a1` subgroup ballot and vote, `40f9c3bdb04` image compression control, `5d9cde042b0` rotated copies.
- `f5bf54ac837` and `82b868960e0` software multiview, which made every A6xx part Vulkan 1.3 and removed `TU_DEBUG=noconform`.
- `118ec7f45b1` the firmware 32-bit rollover workaround; on KGSL its flag never reached the kernel until `df911094d36` (27.0, section 4).

**Queued for 27.0** (on `main` only, unless picked):
- `64adb6a1bf7` maximal reconvergence (picked into 26.3.1 as `01fdb126c01`, because its `Fixes:` names a 26.3 commit).
- `e4415d24616` calibrated timestamps on KGSL; `55cfd6e78cb` and `650e49e4f5f` 8- and 16-bit push constants and uniform buffers.
- The A8xx and KGSL fixes of section 4, the new parts (A812, A825, A831, X2-45), the occlusion-query ordering fixes (`62c89fff00a`, `98d1136247d`) and the empty-shader dynamic-descriptor fixes (`245fb9d0b81`, `5de9701e081`).
- `docs/relnotes/new_features.txt` lists no Turnip item at the pin; its `freedreno` lines are OpenCL extensions (`2a33d0e0628`, `111f037ed50`).

## 4. Adreno 8xx at the pin

The dated bring-up list is in [10, section 12](10-adreno-hardware-generations.md#12-the-a8xx-bring-up-by-date). What a reader needs on top of it:

1. **Volume.** 110 commits in 2026 under `src/freedreno/` name gen8, A8xx or an 8xx part (subject or body, A5xx excluded): 34 in January (the bring-up), then 2 to 14 a month, then 20 in November `[log]`.
2. **The first usable release.** 26.0 has Turnip gen8, but its A830 entry has no properties of its own until `9da2ebf09c0` (26.1), and every draw ran with forced flushes until `9931034dca0` (on main for 26.2, picked into 26.1.0 per `docs/relnotes/26.1.0.rst`) `[log]` `[doc]`. A 26.0 or 26.1 package on the Fold 7 is not representative of the pin `[inferred]`.
3. **The rollover workaround, and fixes only on `main`.** `118ec7f45b1` (landed 25 Aug 2026, so in 26.3.0 and 26.3.1) asked for every command-stream BO below 4 GiB to dodge a firmware bug. On KGSL it set `KGSL_MEMFLAGS_FORCE_32BIT` (bit 32) in the 32-bit `flags` of `struct kgsl_gpumem_alloc_id`, so the flag was dropped and the workaround never applied on KGSL (`df911094d36`, landed 12 Nov). `df911094d36` makes the flag reach the kernel; `cc656a6ce1e`, landed minutes before it in the same merge request, first limits the flag to IB1 BOs, because low-4 GiB placement of shader-read data "breaks rendering and compute" on A8xx. So 26.3.0 and 26.3.1 on a phone have no rollover workaround rather than a broken one `[log]`. `cc656a6ce1e`, `2ce86eedc5d` (partial LRZ fast clear on A8xx, "Fixes e.g. Conan Exiles", which is not a `Fixes:` trailer) and `df911094d36` carry no `Fixes:`, `Cc:` or `Backport-to:`, so `resolve_nomination()` in `bin/pick/core.py` never nominates them, and none is in 26.3.1 `[log]`. By contrast `5b2db4b8e3e` (buffer descriptors wrapped at 2^30 elements, so a 2 GiB SSBO "as vkd3d-proton creates" read zeros past 1 GiB) has a `Fixes:` and was picked into 26.3.0 (`25248e6de63`) and 26.2.7 (`2d2b3a986e8`) `[log]`. [inferred] For GTA V Enhanced on the Fold 7, prefer a Turnip build from `main` after 12 Nov 2026 over 26.3.0 or 26.3.1; a later 26.3.x may have picked some of these fixes, so check it with the commands under "How to check".
4. **Still open in the device table** at the pin: `shading_rate_matches_vk = True,  # TODO confirm this` on the A829, the A810 comment about `has_fs_tex_prefetch`, delay slots kept at A6xx defaults by decision (`02a4cc622d8`). Details are in [10](10-adreno-hardware-generations.md#in-flux-at-the-pin) and [09](09-ir3-compiler.md#in-flux-at-the-pin).
5. **Not tested by CI.** No A8xx board and no KGSL job runs in Mesa's CI ([01](01-tree-build-ci.md#pitfalls), P9). Every A8xx claim in a commit message was tested by its author on their own device.

## 5. Features: what Turnip has, and what it lacks

**API version.** `props->apiVersion` is `TU_API_VERSION` (1.4) when `chip >= 7`, else 1.3 (`tu_device.cc`). So the A830 reports Vulkan 1.4. `docs/features.txt` says "Vulkan 1.4 -- all DONE: ... tu/a7xx+", which agrees.

**Per-GPU conditions that matter for the Adreno 830** (`get_device_extensions()`):

| Extension | Condition at the pin | On the A830 |
|---|---|---|
| Ray query, acceleration structures | `has_raytracing`: `has_ray_intersection` and, if the part has a software fuse, the fuse read from the kernel | The A830 entry has `has_sw_fuse` (from `a7xx_gen3`), so it depends on `KGSL_PROP_IS_RAYTRACING_ENABLED` (`tu_kgsl_get_raytracing()`, false if the query fails); the phone's value is unread `[inferred]` |
| `VK_EXT_shader_subgroup_ballot` | `has_getfiberid` and `tu_subgroup_size()` ≤ 64 | Yes: gen8 sets `supports_double_threadsize = False` (`eb43e95d619`), so the subgroup is 64 `[inferred]`; `features.txt` says "tu/a830+" |
| Calibrated timestamps, `VK_EXT_present_timing` | `has_persistent_counter` and `has_gpu_timestamp`; on KGSL only since `e4415d24616` (27.0) | 27.0 builds only |
| `VK_KHR_performance_query` | Only with `TU_DEBUG=perfc` or `perfcraw` | Off by default |
| `VK_EXT_physical_device_drm` | `!is_kgsl()` | Never on the phone |

**Absent at the pin** (no line in `get_device_extensions()`): `VK_KHR_maintenance10`, `11` and `12`; `VK_EXT_mesh_shader`; `VK_KHR_ray_tracing_pipeline`; `VK_EXT_shader_object`; `VK_EXT_descriptor_heap`; `VK_EXT_depth_bias_control`; `VK_KHR_fragment_shader_barycentric`; `VK_KHR_shader_fma`; `VK_KHR_cooperative_matrix`; `VK_KHR_pipeline_binary`; device fault; `VK_EXT_fragment_shader_interlock`; device-generated commands; `VK_KHR_shader_untyped_pointers`; `VK_KHR_extended_flags`. The log has no Turnip work in progress on any of these. [inferred] A Direct3D 12 title that needs mesh shaders or DXR pipelines cannot use them through vkd3d-proton on Turnip; check vkd3d-proton's own requirements in [../dxvk/09](../dxvk/09-vulkan-requirements-and-drivers.md) before promising a feature level.

**Where `features.txt` and the code disagree.** `features.txt` names `VK_QCOM_render_pass_shader_resolve`, as the code does; commit subjects call it "subpass_shader_resolve". `features.txt` lists `tu` for `VK_KHR_present_wait2` and similar WSI extensions that the code exposes only under the WSI platform `#ifdef`s. Read the code for any per-GPU question.

**The driver's own TODO file** is one line:

```text src=src/freedreno/vulkan/TODO
- git grep TODO src/freedreno/vulkan
```

At the pin that grep finds 81 lines, most in `tu_cmd_buffer.cc` (18) and `tu_clear_blit.cc` (10). Two that bound present work: in `tu_lrz.cc`, `tu_lrz_invalidate(cmd, "FS writes depth or has side-effects (TODO: fix for gpu-direction-tracking case)")`; and `tu_bo_ib1_flags()`'s "TODO don't do this workaround when newer FW comes out" ([05](05-turnip-architecture.md#in-flux-at-the-pin)).

## 6. Tiling, the autotuner and LRZ in 2026

The mechanisms are in [07](07-turnip-tiled-rendering.md). What changed:

- **Concurrent binning** (binning on the BV pipe while BR renders) landed on A7xx in `ea24dce5e37` (Oct 2025) and was disabled by default in `5529f15f31b` (14 May 2026): BV has fewer vertex-fetch resources, so binning there was "sometimes more than 50% worse" in desktop games, with "almost never a chance for overlap" `[log]`. `TU_DEBUG=forcecb` turns it back on; CI forces it to keep the code tested ([11](11-debugging-and-testing.md#pitfalls), P5).
- **The visibility stream** was rewritten (`50aa66a7c1d`, Oct 2025) and has needed fixes since: a leak with simultaneous-use command buffers (`74d4e41b2bb`), and on 1 Dec 2026 `0bcc50d880b` moved the GPU-patched packets into IB2s because the CP could prefetch them before the patch landed.
- **The autotuner** was rewritten in C++ with a "Preempt Optimize" mode (`40ffc052aff`, `3fcec4762f3`, both landed 6 Apr 2026). Three lifetime and memory-ordering fixes followed on 10 Nov (`7c9b2268a84`, `bda4a67701d`, `82faea4f58c`), and a GCC 11 build fix on 20 Nov (`ddccd844257`). `TU_AUTOTUNE_ALGO` and `TU_AUTOTUNE_FLAGS` (with `preempt_optimize`) are read in `tu_autotune.cc`.
- **Fragment density maps.** Bin merging, bin skipping, subsampled images, layered FDM and the GRAS bin-offset registers (`b34b089ca13`) together drew 16 fixes in two years, more than any other Turnip feature ([14](14-pitfalls-and-review-checklist.md#3-the-taxonomy-counted)). The work is Connor Abbott's and Valentine Burley's in the log.
- **LRZ** was re-enabled on gen8 (`88ae2365b26`), then had its gen8 layout corrected (`1d715662de4`, `6a010343d47`, `e1852a339be`, `2ce86eedc5d`). New per-pass rules arrived with each feature: custom resolve (`adca1f255fd`), attachment locations (`3c0803f5a17`), imported depth images (`50623f710a3`).
- **Per-application GMEM policy** keeps growing in `src/freedreno/vulkan/00-turnip-defaults.conf` (`7e29b87af30` Beat Saber, `fe3e563ceb3`, both 22 Oct 2026).

## 7. The KGSL back end in 2026

KGSL is the kernel interface on Android phones, the Fold 7 included ([15](15-turnip-on-android.md#5-the-kgsl-back-end-from-the-android-side)). In 2026 it received:

- **A synchronisation rework**, late September to November: `9dea49d1334`, `1da50a1b940`, `e984ef294ea`, `baa85bd0782` ([05](05-turnip-architecture.md#pitfalls), P2 to P4).
- **Probing that checks what the kernel did**, not only its return code: `7395ae7494d` (compares the flags the kernel echoes back, so cached-coherent memory is no longer assumed on parts without it), `f23e88108d4` (sparse binding probed with a real bind, since `KGSL_MEMFLAGS_VBO` existed without the bind ioctls).
- **Fixes for allocation and lifetime**: `9f955af118d` (dma-buf fds of internal allocations leaked), `a1e9f888421` (KGSL frees addresses late, so capture/replay addresses collided), `df911094d36` and `cc656a6ce1e` (low-4 GiB placement, section 4), `b10b47de3d9` (a 256 GiB address-space fallback when the kernel does not report its size).
- **Features**: `75fad9e2c4e` UBWC 5 and 6, `e4415d24616` calibrated timestamps, `458b5869369` the Perfetto clock-sync rework.

21 of the 2026 commits to `tu_knl_kgsl.cc` carry an AI trailer, two of them with a `Fixes:` `[log]`. The KGSL code is written by a handful of people (Danylo Piliaiev, Valentine Burley, Zan Dobersek, Karmjit Mahil in the 2026 log) and tested by no CI job.

## 8. ir3 in 2026

Mechanisms are in [09](09-ir3-compiler.md). The year's lines of work, with the commits to read:

- **Gen8 encodings and timings** (2025, [09, section 5](09-ir3-compiler.md#5-the-instruction-set-and-isaspec)), then gen8 quirks: `6f1faceb6ab` (scalar ALU narrowing), `791d6d0fafe` (QCTDD10982019, 24 Nov).
- **Hardware workarounds named by Qualcomm bug numbers** (`QCTDD…` quirks): `e582d67bc48`, `656669d2b0e`, `c503b0a1302` (written July, landed 23 Sep 2026), `2fae1d0db80` (Oct), `15d4459ec6d` (2 Dec). Quirks moved from `*_quirk` properties into a `quirks` struct read with `FD_QUIRK()` and `IR3_QUIRK()` (`freedreno_dev_info.h`, `ir3_compiler.h`).
- **Alias instructions** (`alias.tex`, `alias.rt`, Jan 2025) are still being fenced in: `1446d7f9e75`, `2bbd85f5484`, `8511f446715` (Nov 2026).
- **Sync flags and the scheduler**, reworked in late November 2026 (`9e285a37f99`, `046f0aea54f`, both 25 Nov; `a4a7807c0c5`, 2 Dec).
- **Shared-register RA and spilling** (`fa22b0901af`, landed Feb 2024) drew 11 `Fixes:` in the log since June 2024 (5 of them in 2025–2026), tied with the register spiller `613eaac7b53` for the most of any ir3 commit.
- **Validation added as a safety net**: `48e987b0bc4` (`ir3_lower_copies_validate.c`, Oct 2026) and the SSA-dominance check that caught `7e40a350598`.
- **A5xx and older** get attention again from Dmitry Baryshkov and Emma Anholt (Sep to Dec 2026). These commits touch shared files (`ir3_legalize.c`, `ir3_ra.c`), so rebase conflicts with A7xx/A8xx work come from there.

## 9. NIR's core API: what an older patch has to change

All `[log]`. A NIR pass written before these dates does not compile, or silently means something else, at the pin:

| Old | New | Commit (landed) |
|---|---|---|
| `nir_metadata_preserve(impl, m); return progress;` | `return nir_progress(progress, impl, m);` / `nir_no_progress()` | `469b8bbf3c9`, `593308a6856` (26 Feb 2025) |
| `def->parent_instr` | `nir_def_instr(def)` and the `nir_def_as_*` helpers | `de32f9275f6`, `b241b26d119` (12 Nov 2025) |
| `nir_src_parent_instr(src)` | `nir_src_use_instr(src)` | `ec59b59b97c` (6 May 2026) |
| `alu->exact` | `alu->fp_math_ctrl` (`nir_fp_no_contract`, `nir_fp_no_reassoc`, `nir_fp_no_transform`) | `a706769a0b3` (7 Jan 2026), `a42ac8dec66` (12 Apr 2026) |
| `ffma` meaning "fused or not" | `ffma` is strictly fused; `fmad` and `ffma_weak` are the other forms | `32e91a74675` (19 May 2026), `ffma_old` removed in `e9c1cce35ff` |
| `nir_opt_generate_bfi` | removed | `db900862c6f` (26 Nov 2026) |

The semantic trap is `ffma`: old code that emitted `ffma` for "multiply-add, fusing allowed" now demands fusion. [03, section 3](03-nir.md#3-the-data-model-at-the-pin) and its P11 give the porting rules.

## 10. The Vulkan runtime and its generators

- **`vk_foreach_struct`** takes three arguments since `5ecf1f76324` (21 Aug 2026), which fixed strict-aliasing violations; out-of-tree Turnip patches with the two-argument loop must be ported ([04](04-vulkan-runtime.md#pitfalls), P1).
- **Extension tables and generators** were reworked in November 2026: `20781acc45e` (data classes), `3895a783982` (beta extensions dropped from the device table), `edc15313ddb` (`--beta` parameters). Generated names may shift; regenerate rather than patch generated files.
- **Memory budget** became a runtime helper shared across instances (`515a6b045b3`, `a5b7ecdf797`, 25 Nov 2026), fixing Turnip's per-instance accounting.
- **Descriptor heaps** are being built in the runtime (`vk_nir_lower_descriptor_heaps.c`); Turnip does not expose them.
- **Android**: deferred image creation for native buffers (`c22e4022a86`), depth AHBs forced linear when compression is disabled (`c035bdfaa1f`), mutable-format linear forcing undone (`491bb61a48c`).

## 11. The AI policy, as the log shows it

The rules are in [00](../00-ai-rules.md#mesa). The history adds three facts `[log]`:

1. **The disclosure rule is older than `AGENTS.md`.** `f015600c89a` ("docs: add AI disclosure requirements", landed 6 Apr 2026) added the trailers to `docs/submittingpatches.rst` in the form `Assisted-by: TOOL (OPTIONAL: MODEL)`. `015ae9847e4` added `AGENTS.md` on 16 Sep, and `cd876c445d8` ("docs: prohibit advertising the model", written 20 Oct, landed 22 Oct) changed the scheme from "suggest" to "require", fixed the trailer text to `Assisted-by: LLM` and `Generated-by: LLM`, and added "Do not advertise the model." Trailers that name a tool or model are therefore legitimate before 22 Oct 2026 and wrong after it.
2. **Adoption.** Commits with an `Assisted-by:` or `Generated-by:` trailer, tree-wide, by landing month (committer date in UTC, each commit's `%ct` counted; `git log --since/--until` gives slightly different totals): 0 in January to March, 18 of 1,303 in April, 212 of 1,801 in September, 550 of 2,232 in October, 644 of 2,233 in November. Under `src/freedreno/`, 292 of 1,434 commits in 2026 carry one.
3. **The rule is not enforced by tooling.** 62 commits that landed after `cd876c445d8` (22 Oct 2026) still carry a trailer that names a tool or a model. Do not copy a trailer from a recent commit; write `Assisted-by: LLM` or `Generated-by: LLM` exactly. `afe1e0d5026` shows the correct form.

## 12. Who works on what (2026, from the log)

Only to tell a reader whose commits to study and who reviews an area. Counts are commits that landed in 2026 (`git log --since=2026-01-01 --format=%an -- <path> | sort | uniq -c`); reviewer counts are `Reviewed-by:` trailers.

| Area | Most frequent authors | Most frequent reviewers by trailer |
|---|---|---|
| `src/freedreno/vulkan/` (607 commits) | Danylo Piliaiev 145, Valentine Burley 78, Connor Abbott 71, Rob Clark 67, Emma Anholt 46, Karmjit Mahil 39 | Rob Clark 12, Danylo Piliaiev 9, Samuel Pitoiset 8, Connor Abbott 7 |
| `src/freedreno/ir3/` (323) | Job Noorman 104, Emma Anholt 53, Connor Abbott 37, Rob Clark 27, Dmitry Baryshkov 26 | Rob Clark 16, Connor Abbott 9, Emma Anholt 8 |
| `src/freedreno/common/` | Rob Clark 49, Dmitry Baryshkov 17, Danylo Piliaiev 13 | few trailers |
| `src/compiler/nir/` | Georg Lehmann 279, Rhys Perry 93, Marek Olšák 86 | Georg Lehmann 194, Alyssa Rosenzweig 194, Rhys Perry 117 |
| `src/vulkan/runtime/` | Samuel Pitoiset 47, Konstantin Seurer 35, Lionel Landwerlin 20 | Samuel Pitoiset 37, Natalie Vock 32, Yiwei Zhang 21 |

Turnip commits rarely carry `Reviewed-by:` (87 trailers on 607 commits), although `docs/submittingpatches.rst` asks for the tags; review presumably happens in GitLab (approvals or comments) without being copied into trailers `[inferred]`, not checked because GitLab was unreachable. NIR, by contrast, records review in trailers. By topic in the Turnip log: Danylo Piliaiev (KGSL, LRZ, blits, queries, most bug fixes), Connor Abbott (FDM, tiling, concurrent binning, the CP), Rob Clark (gen8, registers, decode tools), Valentine Burley (subgroups, A702, Android, CI), Dhruv Mark Collins (autotune, visibility streams), Karmjit Mahil (error paths, BO naming, shader cache, Perfetto), Emma Anholt (error paths and leaks, what is advertised, A5xx), Job Noorman (ir3 RA, scheduler, aliases). [02, section 8](02-contributing-and-style.md#8-who-reviews-these-areas) has `CODEOWNERS`, which has no entry for `src/freedreno/`.

## 13. Outside the tree

GitLab could not be reached, so merge requests in flight, issue threads and review discussions were not read. General web search failed (3 Dec 2026). One index page could be read: Phoronix's search page for "Turnip" (`https://www.phoronix.com/search/Turnip`, read 3 Dec 2026) `[web]`. Only the headlines and dates there were read, not the articles:

- [lead] "Qualcomm Posts Initial Open-Source GPU Driver Patches For Adreno 800 Series" (30 Sep 2025): not on that page when it was re-read on 3 Dec 2026; find the article itself before citing it;
- "Mesa 26.0 Lands Initial Support For Adreno Gen 8 - Including For The Snapdragon X2" (8 Dec 2025) and "Adreno Gen 8 Vulkan Graphics Merged For Mesa 26.0 To Support The Snapdragon X2" (20 Jan 2026), consistent with `a9f05399ae4` landing on 20 Jan;
- "Steam Frame Using Mesa's Turnip Vulkan Open-Source Driver" (21 Nov 2025) and "Valve's Work On Foveated Rendering For The Open-Source Turnip Driver On The Steam Frame" (30 Sep 2026), consistent with the FDM work in section 6 `[inferred]`.

[lead] Conference talks (XDC 2026) and developer blogs on A8xx were not found; a session with working search should look for them, then check every claim against the log.

## Pitfalls

- **P1. Dating a feature by its author date.** `f5bf54ac837` was written in April 2026 and landed on 23 Sep (26.3). Use `git merge-base --is-ancestor` against the branch-point tags.
- **P2. Assuming a fix on `main` reached the newest release.** Only commits with a usable `Fixes:`, `Backport-to:` or `Cc: mesa-stable` are nominated (`resolve_nomination()`); `cc656a6ce1e` and `2ce86eedc5d` have none, while `5b2db4b8e3e` has a `Fixes:` and was picked (section 4). Check `git log 26.3-branchpoint..mesa-26.3.1 --grep="cherry picked from commit <full hash>"`; a range starting at `mesa-26.3.0` misses picks made during the release candidates, as `5b2db4b8e3e`'s was.
- **P3. Trusting the release notes' feature list.** It named five Turnip items in 2026; section 3 lists over thirty.
- **P4. Trusting `features.txt` for a per-GPU answer.** It has no column for KGSL or for the fuse-dependent ray tracing; `get_device_extensions()` has.
- **P5. Porting an out-of-tree patch by fixing compile errors one at a time.** The `ffma` change compiles and changes meaning; read section 9's table first.
- **P6. Copying a trailer from a recent commit.** 62 commits that landed after 22 Oct 2026 name a tool (section 11).

## How to check

```bash
cd <mesa>
# Which release first contains a commit (prints the first branch point that has it):
for b in 26.0 26.1 26.2 26.3; do git merge-base --is-ancestor <hash> $b-branchpoint && { echo $b; break; }; done
# Was it backported to 26.3.x?
git log --oneline 26.3-branchpoint..mesa-26.3.1 --grep="cherry picked from commit $(git rev-parse <hash>)"
# What moved in Turnip since the pin:
git log --no-merges --format='%h %cd %an | %s' --date=short d6cc2dc2e495..origin/main -- src/freedreno/vulkan src/freedreno/common
# A8xx work since the pin:
git log --no-merges --oneline -i -E --grep='a8xx|gen8|a8[0-9]{2}' d6cc2dc2e495..origin/main -- src/freedreno
# What Turnip exposes (read the conditions, not only the names):
awk '/^get_device_extensions\(/,/^}/' src/freedreno/vulkan/tu_device.cc
```

## In flux at the pin

- 26.3.2 was due 2 Dec 2026 and is not tagged in the pinned tree; check `git tag` for `mesa-26.3.2` and whether it picked `cc656a6ce1e`.
- The A8xx device entries, quirks and VPC cache (November 2026, [10](10-adreno-hardware-generations.md#in-flux-at-the-pin)).
- The autotuner's history handling (10 to 20 Nov 2026) and the visibility-stream IB2 change (`0bcc50d880b`, 1 Dec).
- The threading primitives in `tu_device.cc`, `tu_queue.cc` and `tu_knl_kgsl.cc` were converted to Mesa's `mtx_t` and `u_cnd_monotonic` on the pin day (`03cb1ebc72d`, `1eda96238b6`).
- The extension generators (`20781acc45e`, `edc15313ddb`).

## Terms

| Term | Meaning |
|---|---|
| Branch point | The tag `NN.N-branchpoint` on `main` from which release branch NN.N was cut |
| Landing date | The committer date: when the commit reached `main` |
| Nomination | `bin/pick/core.py` marking a `main` commit for a stable branch |
| gen8 | The code's name for the Adreno 8xx generation (`A8XX` in `enum chip`) |
| BV, BR | The binning and rendering pipes of A7xx and later; concurrent binning runs binning on BV |
| QCTDD quirk | A hardware workaround named after a Qualcomm bug number, a bit in `struct fd_dev_info`'s `quirks` |

## Not covered

- Merge requests open at the pin, issue threads and review comments (GitLab unreachable).
- Gallium freedreno (the GL driver) beyond the shared files, and every non-freedreno driver.
- A per-commit check of each 26.x point release; only `26.3-branchpoint..mesa-26.3.1` was examined for picks.
- The content of the Phoronix articles in section 13 (headlines only).
- Whether the Fold 7's KGSL reports the ray-tracing fuse as set: needs `vulkaninfo` on the phone.

<!-- anchors-ignore: has_raytracing | local variable in get_device_extensions() -->
