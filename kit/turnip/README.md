# F7 Turnip: Banners-AIO with the F7 kit's Mesa patches

**Result first.** GTA VI's crash at about pipeline 1,094 comes from Turnip's shader compiler. When one huge compute shader runs short of registers, ir3's register spiller builds two tables per basic block, each with an entry for every value in the shader. In the 16 Dec naming run that was 8,592 blocks × 135,196 values: 17,184 tables of 528 KiB, 8.9 GB, until Android ended the game for low memory. Every Turnip has this code (V30, V38, Banners-AIO, Mesa main of 16 Dec), and no setting avoids it. Patch 0001 keeps only the distances that exist. The compiled shader is the same, byte for byte; the memory is a small fraction. **Run on the phone on 16 Dec (17:42 UTC): it works.** The game made all 2,705 pipelines with 306 MB of big native blocks where the earlier run held 8.9 GB; it then froze at the world load for another reason, the GPU memory budget, which app 1.4.15 addresses ([kit/gamenative/README.md](../gamenative/README.md)).

## What is here

| File | What it does |
|---|---|
| `patches/0001-ir3-spill-keep-next-use-distances-only-for-the-value.patch` | Mesa `src/freedreno/ir3/ir3_spill.c`: `next_use_start` and `next_use_end` become per-block lists of (value, distance) sorted by value, with only the finite distances; one dense scratch array per walk, reset only where written; predecessors updated by a sorted merge; `handle_live_in` looks up by binary search. Written against Mesa `3ce7068f30` (the commit Banners-AIO v27.0.0-20261215-r2 built), and applies to Mesa main of 16 Dec (`e768003f`), whose `ir3_spill.c` is the same |
| `patches/0002-tu-kgsl-VK_EXT_external_memory_host-over-the-applica.patch` | Mesa `src/freedreno/vulkan`: the Vulkan extension `VK_EXT_external_memory_host` on KGSL, so the GPU can use memory the game already holds instead of a second copy of it (the single-copy project, below). Written against Mesa `3ce7068f30`; **not run on a device** |
| `patches/0003-tu-a-census-of-the-driver-s-GPU-memory-by-kind.patch` | Mesa `src/freedreno/vulkan`: counts every GPU buffer the driver allocates, by kind, and writes the totals to `turnip-memory.log` in the session folder every 30 s and when spill memory grows. Diagnosis only: nothing else changes. Written against Banners-AIO r2's tree with 0001 and 0002; compiled at the desk; **not run on a device** |
| `apply_f7.py` | Run by Banners' `build_turnip.sh` as the last `EXTRA_SCRIPT`; `git apply`s every patch here, with no fuzz |
| `../../.github/workflows/f7-turnip.yml` | Rebuilds Banners-AIO from its tag (`e61eb3b6`), the same Mesa commit, patch and script list as its own workflow's AIO leg, NDK r29, plus `apply_f7.py`; publishes the zip to a prerelease (input `publish_release`) and to `refs/builds/f7-turnip`. The zip is never committed |

## How it was checked (16 Dec, at the desk)

- **The cause, from the phone's own lists [F7]:** bionic's malloc debug in the game's process (app 1.4.13, `F7_NAME_BLOCKS=1`) named `libvulkan_freedreno.so` for 8,876 of 8,879 MB of the blocks from 128 KiB to 4 MiB: 17,193 blocks, two stacks of 8,593 and 8,592 blocks of 540,832 bytes. In the Banners-AIO r2 binary the stacks are `ralloc_array_size` called twice from `compute_next_distance` (`ir3_spill.c`), called from `ir3_ra` during the variant compile.
- **The same code generation [doc, host]:** Mesa `3ce7068f30` built for the host with a small test program that builds random compute shaders in NIR and compiles them for the Adreno 830 (chip `0x44050001`); the binaries with and without the patch compared byte for byte: random shaders with and without `IR3_SHADER_DEBUG=spillall`, single, either and double wave sizes, constant and data-dependent loops: 1,200 shaders, of which 900 spilled, all identical.
- **The memory [host]:** one shader of 1,102,975 instructions that spills (2,500 values live across 5 levels of branches and loops): peak 8,423 MB and 86 s without the patch, 1,521 MB and 61 s with it (most of what is left is NIR itself); one of 461,806 instructions: 2,566 MB and 23 s against 640 MB and 16 s. The phone's shader had more blocks and values than either, so its saving is larger.

## Install it on the phone

With app 1.4.14: the game's menu › **Try a set-up (F7 tests) › Driver…** › **Banners-AIO r2 F7spill1** › Apply. It downloads the zip, checks its SHA-256 and sets it for the game. By hand, on any version:

1. Download the zip from the prerelease (build record below) on the phone.
2. GameNative: **Settings › Emulation › Driver Manager › Import ZIP**, pick the zip.
3. The game's menu › **Edit container › Graphics › Graphics Driver Version**: pick **Banners-AIO (all SoC) v27.0.0-20261215-r2-F7spill1**. Everything else stays as for the Banners-AIO r2 arm.
4. Take `F7_NAME_BLOCKS` out of the container's Environment (the recording slows the game).

## What to expect, and what would surprise us

- The 528 KiB blocks should be gone, and the native heap should stay far below the 10.5 GB of the earlier runs through the shader that killed them.
- That shader can still take a long time to compile (the stock spiller's time was also blocks × values; the fixed one walks only live values): a long pause at the same pipeline count, not a crash, is expected once.
- If the game still dies at the same place, look for the next allocator in `F7 heap` lines (a run with `F7_NAME_BLOCKS=1` again): `ir3_liveness`'s two bitsets per block (about 290 MB for that shader) and RA's own tables are the next candidates.

## The first run on the phone (16 Dec, 17:42 UTC) [F7]

App 1.4.14, F7 Wine 7041, runner f7.2, this driver (the trace's `F7 driver` line names it). The runner's count went from 250 to 2,705 pipelines in 53 minutes on its one worker, the game's process held 3.5–5.3 GB, and at 3,308 s the census showed 978 big native blocks, 306 MB (chain-inbox WLD97, WLL32). The first two expectations above held; the long pause was not looked for. The run ended at the world load, when GPU memory rose from 3.6 to 8.3 GB (WLD98, WLL33): not this driver's compiler. The compiled pipelines are kept in blobs named by the driver's cache key, so a start on this same driver should now load them; any other driver, a new build of this one included, makes them all again.

The next run, at 18:57 UTC, showed it: 3,281 pipelines loaded from their blobs and none made, the start down from 53 minutes to 52 seconds, and the world's first frames drew at about 112 s, before the same GPU memory wall (chain-inbox WLD103, WLL35).

## Patch 0002: the GPU on the game's own memory (16 Dec, not run on the phone)

**Why.** In the 19:20 UTC run the runner kept about 1.6 GB of the game's geometry and buffer memory twice: once where the game put it, once in GPU memory, the same bytes (chain-inbox WLD104, WLL37). Direct3D 12 has a call for using the first as the second (`ID3D12Device3::OpenExistingHeapFromAddress`), and VKD3D-Proton 3.2 maps it to the Vulkan extension `VK_EXT_external_memory_host`. Turnip did not have that extension, so VKD3D-Proton quietly made a second allocation anyway [doc: vkd3d-proton `563eb6ca`].

**What the patch does.** The phone's kernel driver can already map a process's own pages for the GPU where they are (`IOCTL_KGSL_GPUOBJ_IMPORT` with `KGSL_USER_MEM_TYPE_ADDR`; read in Samsung's Galaxy S25+ kernel source, [doc, other device, same chip]). The patch adds a `bo_init_user_ptr` kernel op (KGSL only) and offers the extension where the device has cached, coherent memory:

- the import asks for write-back caching and I/O coherency, and is refused if the kernel does not grant coherency;
- pages are taken for writing, so a range never written gets real pages, not the shared zero page; a write-protected range is refused, never taken read-only;
- the range is marked `MADV_DONTFORK`, so a fork cannot leave the GPU on a page the game no longer writes to;
- the memory's map is the game's own pointer and is never unmapped by the driver;
- `vkGetMemoryHostPointerPropertiesEXT` offers the cached, coherent memory type only; the alignment is one page (4 KB here).

**What it needs beside it.** Nothing uses the extension by itself. The chain is: this driver, a VKD3D-Proton that fails loudly instead of quietly copying (F7 build 5, not built yet), and a runner that opens the game's memory as heaps (not built yet). The probe (`kit/wine/tools/d3d12probe`, version 3) tests the first two without the game.

**Checks at the desk.** Applies with no fuzz after patch 0001 on Mesa `3ce7068f30`; its hunks stay clear of the lines Banners' AIO scripts and patch change (`a8xx_gen8.patch`, `one_fixes.py`, `one_gpu_gates.py`, `malu.py`). Compiled only by the workflow.

**A new driver build makes every pipeline again** (the blobs are named by the driver's cache key): about 53 minutes once, as on 16 Dec. Install it only for the single-copy test, not before.

## Patch 0003: what the driver's own GPU memory is (16 Dec, not run on the phone)

**Why.** In the run of 16 Dec 22:37 UTC the runner's Vulkan figure for the card was 5,515 MB, but Android counted 6,937 MB of GPU memory for the game's process and 7,997 MB for the game in all (`dumpsys gpu --gpumem`). That memory is pinned and cannot be swapped. Vulkan's budget counts only what the game allocates itself (`vk_memory_budget_used`, [doc: Mesa `3ce7068f30`]), so the 1.4–2.5 GB between the two figures is the driver's own memory, and nothing says what it is. The run had 3 GB too little RAM and thrashed swap at 300–500 MB/s each way.

**What it could be** (read in Turnip's source, not measured):
- **Spill memory (`pvtmem`).** A shader that spills needs private memory for every fiber the GPU can run at once. On the A830 that is 6 SPs × 4,096 fibers, rounded up to a power of two per fiber: a shader that needs 20 KiB a fiber gets 32 KiB × 24,576 = 768 MB, and 40 KiB gets 1.5 GB. When a bigger one comes, the old buffer stays alive as long as any pipeline made with it lives, so up to twice that can be held (`tu_setup_pvtmem`). GTA VI has the huge spilling compute shader that patch 0001 is about, so this is the first suspect.
- **Shader code and pipeline state** (`pipeline_suballoc`): kept for every live pipeline; the runner keeps 2,680 compute and 475 preloaded pipelines plus those drawn. VKD3D-Proton gives each pipeline its own cache, so the driver's internal cache does not keep released ones ([doc: vkd3d-proton v3.2 `libs/vkd3d/state.c`]).
- **Descriptor pools, command streams, queries, the visibility stream.**

**What the patch does.** It counts every buffer the kernel backs, by kind, at allocation and at release (the same hook `TU_DEBUG=bos` uses, but always on and cheap), and the live pieces of `pipeline_suballoc`. It writes a line after a submit when 30 s have passed or the total has moved by 256 MB, and a line each time spill memory grows, with the size the shader needs and the size it gets. The lines go to **`turnip-memory.log` in the session folder** (`Download/F7/sessions/<session>/`); `TU_F7_MEM_LOG` names another file, `0` turns it off. A line reads:

`22:41:07.512Z pid 300 F7 tu mem: 152.3 s: 1422 MB in 9876 BOs (peak 1500 MB), MB/BOs by kind: app 0/0, …, pipeline 412/3300, pvtmem 768/1, …; pipeline pieces live 380 MB in 21000; pvtmem a fiber: per-fiber layout 32768 B, per-wave 0 B`

(The figures in that line are made up to show the form.) `app` is what the game allocated through Vulkan; on GameNative's wrapper most of the game's memory may reach Turnip as imports or as `app`, so read the other kinds first.

**What it decides.** If `pvtmem` holds most of the gap, the next patch sizes spill memory exactly (multiples of 512 B, as Mesa did before it shared these buffers) and frees the old buffer when no pipeline uses it. If `pipeline` does, the runner should keep fewer pipelines alive. If `descriptor` does, the descriptor heap sizes are the lever.

**Checks at the desk.** Applies with no fuzz on Banners-AIO r2's tree (Mesa `3ce7068f30`, `apply_common.sh` with the A8xx series, `a8xx_gen8.patch` and the AIO leg's seven scripts) after 0001 and 0002. The patched driver compiles for a Linux host (`-Dvulkan-drivers=freedreno -Dfreedreno-kmds=kgsl`), with no warning in the files it touches. Not run on a device.

**Install it on the phone.** Download **`Turnip-v27.0.0-20261215-r2-Banners-AIO-F7mem1k.zip`** (it keeps F7spill1's pipelines, below) from the prerelease (Build record) and check its SHA-256; GameNative: **Settings › Emulation › Driver Manager › Import ZIP**; then the game's menu › **Edit container › Graphics › Graphics Driver Version** › **Banners-AIO (all SoC) v27.0.0-20261215-r2-F7mem1k**. Nothing else changes. After the run, `turnip-memory.log` is in `Download/F7/sessions/<the session>/` beside the other files.

**F7mem1k: no pipelines made again.** The runner keeps each pipeline's blob in a folder named by a hash that includes the driver's pipeline-cache UUID, and VKD3D-Proton refuses a blob whose UUID differs (`kit/xbox-series` runner, `pipeline/blobs.rs`). Turnip's UUID is a hash of its build ID, the chip and its compiler options (`tu_device_get_cache_uuid`); Mesa's `-Dtu-build-id` replaces the build ID. F7mem1k sets it to F7spill1's, so its UUID is F7spill1's and the blobs the owner's F7spill1 runs saved load as they are. That is right only because the compiler is the same: 0002 and 0003 do not touch it, and Banners' tag, Mesa commit and scripts are the same. **A build that changes the compiler (a new 0001, a new Mesa or Banners tag) must never pin an older ID**: it would load code compiled by the old one. The workflow's `tu_build_id` input does the pinning.

**F7mem1 (run 6) is a new driver build:** the first start on it makes every pipeline again (about 53 minutes once, as on 16 Dec). It also carries 0002, so the same build serves the single-copy probe later (`kit/wine/tools/d3d12probe`, version 3) with no second rebuild.

## Patch 0004: one size of private memory (17 Dec, not run on the phone)

**Why.** In the run of 17 Dec, 00:58 UTC, on F7mem1k, private (spill) memory grew five times in the first 21 s of the world: per-wave layouts at 1,024, 2,048 and 4,096 B a fiber (48, 96 and 192 MB) and per-fiber layouts at 512 and 2,048 B (12 and 48 MB). Every shader keeps a reference to the layout it was made with and has that address in its registers (`tu_setup_pvtmem`), and the runner keeps every pipeline, so the old layouts can never be freed: 156 of the 396 MB sat in layouts nothing new uses.

**What the patch does.** The first layout of each kind is made at a floor size, by default the largest the game needed (4,096 B a fiber per wave, 2,048 per fiber), so it never grows and nothing is left behind: about 240 MB instead of 396. `TU_F7_PVTMEM=<wave>:<fiber>` (bytes a fiber, at most 65,536; one number sets both; `0` for the stock growth) changes the floor; the game's menu › **Edit container › Environment › +**. A layout made at the floor writes one `pvtmem: one size` line to `turnip-memory.log`. The census line now ends with `cs BOs made N, freed M`, to show whether the command-stream kind (231 MB and climbing about 0.8 MB/s in that run) is a leak or a pool that is reused.

**The pipelines stay.** The floor sets only the size of the buffer and the registers written when a shader is uploaded, which happens for cached shaders too; no compiled shader changes. So F7mem2 pins F7spill1's build ID, as F7mem1k does, and the saved blobs load.

**Checks at the desk.** Applies after 0001–0003 on Banners-AIO r2's tree (Mesa `3ce7068f30`); `tu_shader.cc` and `tu_device.cc` compile for a Linux host with no warning. Its helper sits beside 0003's code in `tu_device.cc`: a first version put it in `tu_shader.cc`, where the A8xx series changes the lines around it, and run 15 stopped there. Not run on a device.

**What to expect.** `pvtmem` 240 MB in the world, not 396; no `pvtmem` growth lines after the floor lines. If a shader ever needs more than the floor, the stock growth goes on from there. `cs` flat after the load means the creep was slow retirement; still climbing with `freed` far below `made` means command streams are kept.

## Patch 0005: which submission runs past the GPU's 2 s timer (17 Dec, not run on the phone)

Runs of 17 Dec lost the GPU after a single wait of 1,993 and 2,001 ms (memory research, MRL19). KGSL times each kernel command on its own, and Turnip sends one `vkQueueSubmit` as one kernel command holding every command buffer's IBs. So whether a per-command-buffer split would help depends on what the long submission holds (MRL21, MRO15).

0005 keeps the last 64 kernel submits in a ring: each one's timestamp, IB count, entry groups (about one a command buffer), IB bytes and largest IB. A wait on a timestamp that takes `TU_F7_SLOWSUBMIT_MS` or more, or fails, writes `slow-submit:` lines to the census log, one per submit still in flight and then a summary. The default is 1000 ms; `0` turns it off. The first wait writes `slow-submit log on`. Nothing else changes: the build ID stays pinned, and 0001–0004 are unchanged, so it keeps F7mem1k's pipelines.

What to read: on the slow wait, many entry groups and IBs in one submit means a driver split is worth building; one group with a large IB means only less work per submit helps (the runner, the quality keys, a lower resolution).

## Build record

- **Run 16 of `f7-turnip.yml` (17 Dec, patches 0001–0004, build ID pinned to F7spill1's)**, published as the prerelease [`f7-turnip-v27.0.0-20261215-r2-F7mem2-run16`](https://github.com/ClockworkBlack/Compiler/releases/tag/f7-turnip-v27.0.0-20261215-r2-F7mem2-run16): `Turnip-v27.0.0-20261215-r2-Banners-AIO-F7mem2.zip`, 2,676,777 bytes, SHA-256 `c21860cb46b00585b6fe5b801615b02d95a6a22eb9f1f351df823e3938162f6d`; `meta.json` names it **Banners-AIO (all SoC) v27.0.0-20261215-r2-F7mem2**. Checked in the download: the pinned ID's 20 bytes are in the driver as constants (16 at offset 724,432, 4 at 729,904), as in F7mem1k; its own ELF note is `28ee792b413acc13c7f91d0de5028dc31253f59a` (app 1.4.23 maps it to F7spill1's); it holds `pvtmem: one size`, `TU_F7_PVTMEM` and `cs BOs made`. Same Banners tag, Mesa commit and build ID input as run 13, and its patches 0001–0003 are byte for byte run 13's, so it keeps F7mem1k's pipelines. Run 15 stopped at 0004's first version, whose helper sat where the A8xx series changes `tu_shader.cc`. Not run on the phone.
- **Run 13 of `f7-turnip.yml` (16 Dec, patches 0001–0003, build ID pinned to F7spill1's)**, published as the prerelease [`f7-turnip-v27.0.0-20261215-r2-F7mem1k-run13`](https://github.com/ClockworkBlack/Compiler/releases/tag/f7-turnip-v27.0.0-20261215-r2-F7mem1k-run13): `Turnip-v27.0.0-20261215-r2-Banners-AIO-F7mem1k.zip`, 2,676,417 bytes, SHA-256 `7e7c483c05dc5061bc4fa6609c2e36fbfde3637ae2113b690bc934825d615a2f`; `meta.json` names it **Banners-AIO (all SoC) v27.0.0-20261215-r2-F7mem1k**. The same code as F7mem1, built with Mesa's `-Dtu-build-id=477940b5621f205cd36cd817f3dc54ee13242f69`, the GNU build ID of F7spill1's `libvulkan_freedreno.so` (run 2). Checked in the download: the ID's 20 bytes are in the driver as constants (16 at offset 724,256, 4 at 729,728; clang folded the hex text), and in neither form in F7mem1. Runs 7, 9 and 11 built it but stopped at a check that looked for the ID as text. Not run on the phone.
- **Run 6 of `f7-turnip.yml` (16 Dec, patches 0001–0003)**, published as the prerelease [`f7-turnip-v27.0.0-20261215-r2-F7mem1-run6`](https://github.com/ClockworkBlack/Compiler/releases/tag/f7-turnip-v27.0.0-20261215-r2-F7mem1-run6): `Turnip-v27.0.0-20261215-r2-Banners-AIO-F7mem1.zip`, 2,676,467 bytes, SHA-256 `31f19821a19ab55c2be5f812b95a9d0071a9fae56eba019bd6ec4283bcde4f54`. Its `meta.json` names it **Banners-AIO (all SoC) v27.0.0-20261215-r2-F7mem1**, Vulkan 1.4.370; `libvulkan_freedreno.so` is 8,798,264 bytes and holds the census's file name and its pvtmem line (checked in the download). Not run on the phone. Run 5 (the push) built the same and published nothing.
- **Run 4 of `f7-turnip.yml` (16 Dec, patches 0001 and 0002)**, published as the prerelease [`f7-turnip-v27.0.0-20261215-r2-F7host1-run4`](https://github.com/ClockworkBlack/Compiler/releases/tag/f7-turnip-v27.0.0-20261215-r2-F7host1-run4): `Turnip-v27.0.0-20261215-r2-Banners-AIO-F7host1.zip`, 2,673,184 bytes, SHA-256 `dcdfc5b01e169d599d18ca7f4cf97f04af6d76b7cd780efaa82b6e800535ea72`. Its `meta.json` names it **Banners-AIO (all SoC) v27.0.0-20261215-r2-F7host1**; `libvulkan_freedreno.so` is 8,794,032 bytes and holds the extension's name and the import's messages (checked in the download). Not run on the phone. App 1.4.17 downloads it from the driver menu.
- **Run 2 of `f7-turnip.yml` (16 Dec, from `3988ce45`)**, published as the prerelease [`f7-turnip-v27.0.0-20261215-r2-F7spill1-run2`](https://github.com/ClockworkBlack/Compiler/releases/tag/f7-turnip-v27.0.0-20261215-r2-F7spill1-run2): `Turnip-v27.0.0-20261215-r2-Banners-AIO-F7spill1.zip`, 2,671,936 bytes, SHA-256 `7f1c7db67871887f1865f88d2ec43deb383b6823ba8fd488a5f84177f0ef6226`. Its `meta.json` names it **Banners-AIO (all SoC) v27.0.0-20261215-r2-F7spill1**, Vulkan 1.4.370; `libvulkan_freedreno.so` is 8,792,240 bytes, 2,000 more than Banners' own r2 build, and calls `qsort` in two more places, the two the patch adds. Run 1 (the push) built the same and published nothing.
- **App 1.4.14** (GameNative F7 patch 0099) downloads this zip from the driver menu, pinned to that SHA-256 ([kit/gamenative/README.md](../gamenative/README.md), the 1.4.14 section).
