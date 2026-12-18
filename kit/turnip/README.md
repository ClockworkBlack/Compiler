# F7 Turnip: Banners-AIO with the F7 kit's Mesa patches

**Result first.** GTA VI's crash at about pipeline 1,094 comes from Turnip's shader compiler. When one huge compute shader runs short of registers, ir3's register spiller builds two tables per basic block, each with an entry for every value in the shader. In the 16 Dec naming run that was 8,592 blocks × 135,196 values: 17,184 tables of 528 KiB, 8.9 GB, until Android ended the game for low memory. Every Turnip has this code (V30, V38, Banners-AIO, Mesa main of 16 Dec), and no setting avoids it. Patch 0001 keeps only the distances that exist. The compiled shader is the same, byte for byte; the memory is a small fraction. **Run on the phone on 16 Dec (17:42 UTC): it works.** The game made all 2,705 pipelines with 306 MB of big native blocks where the earlier run held 8.9 GB; it then froze at the world load for another reason, the GPU memory budget, which app 1.4.15 addresses ([kit/gamenative/README.md](../gamenative/README.md)).

## What is here

| File | What it does |
|---|---|
| `patches/0001-ir3-spill-keep-next-use-distances-only-for-the-value.patch` | Mesa `src/freedreno/ir3/ir3_spill.c`: `next_use_start` and `next_use_end` become per-block lists of (value, distance) sorted by value, with only the finite distances; one dense scratch array per walk, reset only where written; predecessors updated by a sorted merge; `handle_live_in` looks up by binary search. Written against Mesa `3ce7068f30` (the commit Banners-AIO v27.0.0-20261215-r2 built), and applies to Mesa main of 16 Dec (`e768003f`), whose `ir3_spill.c` is the same |
| `patches/0002-tu-kgsl-VK_EXT_external_memory_host-over-the-applica.patch` | Mesa `src/freedreno/vulkan`: the Vulkan extension `VK_EXT_external_memory_host` on KGSL, so the GPU can use memory the game already holds instead of a second copy of it (the single-copy project, below). Written against Mesa `3ce7068f30`; **not run on a device** |
| `patches/0003-tu-a-census-of-the-driver-s-GPU-memory-by-kind.patch` | Mesa `src/freedreno/vulkan`: counts every GPU buffer the driver allocates, by kind, and writes the totals to `turnip-memory.log` in the session folder every 30 s and when spill memory grows. Diagnosis only: nothing else changes. Written against Banners-AIO r2's tree with 0001 and 0002; compiled at the desk; **not run on a device** |
| `patches/0007-tu-a-census-of-each-shader-s-registers-waves-and-pri.patch` | Mesa `src/freedreno/vulkan`: for each shader, its registers, waves a core, private-memory stores and loads, private memory and, for compute, the workgroup size, into `turnip-memory.log`; compute shaders also under their module's debug name (VKD3D-Proton's shader hash under `VKD3D_CONFIG=debug_utils`). Logging only; **not run on a device** (below) |
| `patches/0008-tu-tie-each-shader-s-census-line-to-its-SPIR-V-module.patch` | Mesa `src/freedreno/vulkan`: patch 0007's name line for every stage and every way a pipeline gives its shader (a module, SPIR-V inline, or a module identifier), keyed by the first 8 bytes of the SPIR-V module's identifier, which VKD3D-Proton F7 build 7 prints beside its own shader hash. Logging only; **not run on a device** |
| `patches/0009-tu-say-whether-each-compute-pipeline-s-shader-was-lo.patch` | Mesa `src/freedreno/vulkan`: for each compute pipeline, whether its shader came from memory, from Mesa's disk cache or from a compile (with the time); the disk cache's state at the first one; after a compile of 500 ms or more, waits for the disk write and checks the file is there. Logging, plus that wait; no cache key changes; **not run on a device** |
| `patches/0012-tu-kgsl-wait-in-slices-and-read-the-retired-timestam.patch` | Mesa `src/freedreno/vulkan/tu_knl_kgsl.cc`: kernel waits on a timestamp in slices of `TU_F7_WAIT_SLICE_MS` (16 ms; 0 = stock), reading the retired timestamp after each, so a wake-up the kernel misses costs one slice, not seconds; each one found is a `missed wake:` line in `turnip-memory.log`. **Not run on a device** |
| `patches/0013-tu-kgsl-read-KGSL-s-fault-report-at-a-device-loss-F7.patch` | Mesa `src/freedreno/vulkan/tu_knl_kgsl.cc`: creates each GPU context with KGSL's fault-info flag (`TU_F7_FAULT_INFO=0` leaves it out) and, at a device loss, writes `fault report:` lines to `turnip-memory.log`: each GPU page fault KGSL kept (address, read or write, kind, the buffer it falls in) or that there was none, and KGSL's reset status; also a `missed wake 5 s:` summary line. **Not run on a device** |
| `patches/0014-tu-name-a-shader-made-at-a-freed-shader-s-address-F7.patch` | Mesa `src/freedreno/vulkan/tu_shader.cc`: patch 0008's name line no longer skips a shader made at the address of one already freed (a shader leaves the named set when it is freed). Logging only. **Not run on a device** |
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

## Patch 0005: which submission runs past the GPU's 2 s timer, and what each one cost (17 Dec, not run on the phone)

Runs of 17 Dec lost the GPU after a single wait of 1,993 and 2,001 ms (memory research, MRL19). KGSL times each kernel command on its own, and Turnip sends one `vkQueueSubmit` as one kernel command holding every command buffer's IBs. The first version of 0005 (F7mem3, run 20) showed on the 02:37 run that the long waits cover up to 8 such submits of 14 to 29 command buffers each (MRD42, MRL24), but not how long each ran on the GPU. This version adds that.

0005 keeps the last 64 kernel submits in a ring: each one's timestamp, IB count, entry groups (about one a command buffer), IB bytes and largest IB. Each submit also carries a KGSL profiling slot (the same one Turnip's Perfetto path uses), so the kernel writes the GPU's 19.2 MHz tick at queueing, at start and at finish. Output, in the census log (`turnip-memory.log`):
- `slow-submit: wait on context … took … ms`: a wait of `TU_F7_SLOWSUBMIT_MS` (default 1000; 0 turns it all off) or more, or a failed one (a zero-timeout poll that finds the submit still running is no longer logged), then, per submit still in flight, one `slow-submit: ts …` line (IBs, entry groups, KB, how long before the wait ended it was sent, and `finished`, `queued, not started` or `started on the GPU, NOT FINISHED`) and a `ms in the kernel queue, ran … ms on the GPU` line. The summary ends with how many started and did not finish.
- `slow-exec: ts … ran … ms on the GPU`: a submit that ran `TU_F7_SLOWEXEC_MS` (default 250) or more, written once, when a wait first covers it.
- `TU_F7_SUBMIT_PROFILE=0` keeps the ring but asks the kernel for no profile. If the kernel refuses the profile slot, the submit is sent again without it, one line says so, and no more profiles are asked for.

What to read: a `slow-exec` or finished line over 2,000 ms on the GPU means a single kernel command ran past the timer. Many entry groups in it mean a per-command-buffer split can cut it; one group with a large IB means only less work per submit helps. On a loss, the submit that `started on the GPU, NOT FINISHED` is the one that ran too long. The build ID stays pinned and 0001–0004 are unchanged, so it keeps F7mem1k's pipelines. Cost: the kernel writes a 40-byte profile per submit; the log does a short scan under a lock at each wait.

## Patch 0006: more command buffers, or bigger ones (17 Dec, not run on the phone)

**Why.** In the runner session's f7.5 run of 17 Dec, 03:30 UTC, the census's command-stream kind (`cs`) grew from 160 to 287 MB, about 85 MB a minute. Banners' AIO leg already frees a command buffer's kept stream BO when it is over four times what the buffer recorded (its patch `one/dd/tu/0003`), so a stream that only grew once should not hold it. Two causes are left: more command buffers alive (VKD3D-Proton keeps up to 256 reset command buffers per command allocator and resets their pools without releasing memory, `d3d12_command_allocator_reset_command_pool`), or each one recording more.

**What the patch does.** The census line now ends with `command buffers made N, live L, resets R (K releasing)`: made since the device was created, alive now (made less destroyed; ones freed back to Mesa's pool list still count as alive, as they keep their streams), resets, and of those the ones asked to release their memory (Mesa's own recycling of a freed command buffer asks for that). Counting only; no behaviour changes, and 0001–0005 are unchanged, so the build ID stays pinned and F7mem1k's pipelines load.

**What to read.** `live` climbing with `cs` means more command buffers: the fix is on the side that makes them (VKD3D-Proton's allocators, the game's), or a driver patch that frees a recycled buffer's streams on a releasing reset. `live` flat while `cs` climbs means each buffer holds more: a driver patch that trims the kept BO harder. `K releasing` near 0 means freed command buffers are rarely recycled through Mesa, so a releasing-reset patch would do little.

**Checks at the desk.** Applies after 0001–0005 on Banners-AIO r2's tree, and on that tree with the matrix-unit patch's line added in `tu_reset_cmd_buffer` (the counter sits at the top of that function, clear of it); `libvulkan_freedreno.so` builds for a Linux host. Not run on a device.

## Patch 0007: what the driver made of each shader (17 Dec, not run on the phone)

**Why.** In the 05:42 UTC card-times run of 17 Dec [F7], two compute dispatches took about 700 ms of each 800–950 ms frame: the runner's programs `715da27a0501263f` (323–377 ms) and `5ff1c28eb25904c0` (328–368 ms); every draw pipeline cost 2 ms or less (chain-inbox MRD50, MRL36). A compute shader that keeps few waves on a core, or that spills to private memory, runs slowly whatever the frame draws. ir3 records both for every shader, also in the pipeline cache, and no log showed them ([research 25](../../research/25-gpu-time-on-turnip/README.md), lever 6).

**What the patch does.** Lines in `turnip-memory.log` (patch 0003's file):
- `shader uploaded <stage> key <16 hex>: …` at upload, cached pipelines included, for every shader that spills, uses private memory, keeps 4 waves a core or fewer, or has 4,096 instructions or more. Each line gives instructions (and preamble, loops), full and half registers (vec4), waves a core, private-memory stores and loads (components), private memory a fiber, sync waits, constlen and branch stack, and for compute the workgroup size and shared memory. The key is the first 8 bytes of Turnip's own shader cache key;
- `shader of compute pipeline cs named <name> key …`: the same facts, once for each compute shader whose module has a debug name. Under `VKD3D_CONFIG=debug_utils` VKD3D-Proton 3.2 names each module it builds with its 16-digit FNV-1 hash of the shader's DXBC or DXIL (`state.c`, `d3d12_pipeline_state_create_shader_module`); on a load by module identifier there is no module, so no name;
- `shader census: N shaders so far, …` at the first shader and every 500: how many spilled (and their stores and loads in all), how many use private memory, how many keep 4 waves or fewer.

`TU_F7_SHADER_CENSUS=0` turns it off, `2` logs every shader; `TU_F7_SHADER_CENSUS_MAX` caps the per-shader lines (4,000). Logging only: the compiler and its options are unchanged, so the build ID stays pinned and the saved pipelines load.

**Matching the two programs.** The names will not match: the runner's 16 digits are BLAKE3 over the title's own shader, before translation, and VKD3D-Proton's are FNV-1 over the runner's translation (the runner session, reading the runner's source, 17 Dec; chain-inbox SCD4). Match by shape: runner f7.7's `LARP_F7_PROGRAM_INFO` line gives each program's numthreads and group counts (the runner session's work, so Turnip does not log dispatch sizes), and the compute lines here give the workgroup size; each of the two is one dispatch a frame.

**What to read.** For each of the two: 8 waves a core or more with no private stores or loads means registers are not the limit, so its cost is its work (group counts times the loop); few waves, or many stores and loads, means the compiler is the lever (register pressure, the spiller), which a driver change could move without touching the game.

**Checks at the desk.** Applies after 0001–0006 on Banners-AIO r2's tree (its hunks are in `tu_shader.cc`, `tu_shader.h` and `tu_pipeline.cc`, clear of the matrix-unit patch's lines); `libvulkan_freedreno.so` builds and links for a Linux host, and the compiler checks the format strings. Not run on a device.

## Build record

- **Run 29 of `f7-turnip.yml` (17 Dec, patches 0001–0007, label F7mem6census, build ID pinned to F7spill1's)**, from `de79e49a`, published as the prerelease [`f7-turnip-v27.0.0-20261215-r2-F7mem6census-run29`](https://github.com/ClockworkBlack/Compiler/releases/tag/f7-turnip-v27.0.0-20261215-r2-F7mem6census-run29): `Turnip-v27.0.0-20261215-r2-Banners-AIO-F7mem6census.zip`, 2,682,074 bytes, SHA-256 `3ec7ef4045d94e52e456bed0164757d6fb0cf65ba471f1a4801acc631a72e120`; `meta.json` names it **Banners-AIO (all SoC) v27.0.0-20261215-r2-F7mem6census**. On `refs/builds/f7-turnip` at `22bed0c`. Checked in the download: the pinned ID's 20 bytes are in the driver (16 at offset 726,288, 4 at 731,760); its own ELF note is `a5f78ea12faf7a9425ee09248bc01ff2f70f1d7a` (no app maps it yet: set `F7_KEEP_PIPELINES=1`; sent to the runner session for `PINNED_BUILD_IDS`); it holds `shader census`, `of compute pipeline`, `TU_F7_SHADER_CENSUS` and 0003–0006's strings. F7mem5 plus 0007's census; nothing else changes. Push run 28 (unpinned) was cancelled. Not run on the phone.
- **Run 27 of `f7-turnip.yml` (17 Dec, patches 0001–0006, label F7mem5, build ID pinned to F7spill1's)**, from `bf1a8ff`: `Turnip-v27.0.0-20261215-r2-Banners-AIO-F7mem5.zip`, 2,679,946 bytes, SHA-256 `197a8e586f0b6de0bc61c7cd5ebf54e32f5657cf79e930a2de748ee2ffe5c1ae`; `meta.json` names it **Banners-AIO (all SoC) v27.0.0-20261215-r2-F7mem5**. On `refs/builds/f7-turnip` at `bc17f90` and handed to the owner in the session; no prerelease. Checked in the download: the pinned ID's 20 bytes are in the driver (16 at offset 725,552, 4 at 731,024); its own ELF note is `81a0054b3b696613c70f1a02f38e1bc538e2485f` (no app maps it: set `F7_KEEP_PIPELINES=1`); it holds `command buffers made`, `(%d releasing)`, `slow-exec: ts` and `pvtmem: one size`. F7mem4 plus 0006's counts; nothing else changes. Push run 26 (unpinned) was cancelled; push run 25 at `2fc79a06` had been cancelled too. Not run on the phone.

- **Run 24 of `f7-turnip.yml` (17 Dec, patches 0001–0005 with 0005's GPU timing, label F7mem4, build ID pinned to F7spill1's)**, from `35c5a6f`: `Turnip-v27.0.0-20261215-r2-Banners-AIO-F7mem4.zip`, 2,679,822 bytes, SHA-256 `bea4db3d99ab56346dfe82e4f1d8849f2dbb2900e615a5921ae151c7cb7cf8d4`; `meta.json` names it **Banners-AIO (all SoC) v27.0.0-20261215-r2-F7mem4**. On `refs/builds/f7-turnip` and handed to the owner in the session; no prerelease (this session may not create releases). Checked in the download: the pinned ID's 20 bytes are in the driver (16 at offset 725,488, 4 at 730,960); its own ELF note is `5bc20ca2195912c25ae7c1813f14479c429ba682` (no app maps it: set `F7_KEEP_PIPELINES=1`); it holds `slow-exec: ts`, `NOT FINISHED`, `TU_F7_SUBMIT_PROFILE` and `refused the profile slot`. Run 22's try (at `1bad4ab`) failed: the matrix-unit patch of Banners' AIO leg adds lines before the `if (profiling_buffer)` hunk 0005 first edited, so that hunk moved. 0005 was tested against a tree with those lines, not against the whole leg, and the profile slot has never been accepted by the phone's kernel: if it is refused, one `refused the profile slot` line names the error and the submit goes again without it. Not run on the phone.
- **Run 20 of `f7-turnip.yml` (17 Dec, patches 0001–0005, label F7mem3, build ID pinned to F7spill1's)**, from `c30e535`: `Turnip-v27.0.0-20261215-r2-Banners-AIO-F7mem3.zip`, 2,677,145 bytes, SHA-256 `56a1f0d49f32a9d8a803a7b384efa384411be02e4fa10444d31000cc8bbddb7e`; `meta.json` names it **Banners-AIO (all SoC) v27.0.0-20261215-r2-F7mem3**. On `refs/builds/f7-turnip` at `95f383c` and handed to the owner in the session; no prerelease, as this session may not create releases. Checked in the download: the pinned ID's 20 bytes are in the driver (16 at offset 724,880, 4 at 730,352); its own ELF note is `d06260a231cd0fbf8619f12575468a7ca5d8a9fd` (app 1.4.23 maps only F7mem2's, so set `F7_KEEP_PIPELINES=1`); it holds `slow-submit log on`, `TU_F7_SLOWSUBMIT_MS`, `pvtmem: one size` and `cs BOs made`. Run 20's first try built it but lost the push of `refs/builds/f7-turnip` to run 19, a run started by the branch push with no label or pinned ID; the rerun wrote the ref. A push under `kit/turnip/` starts such an unpinned build and overwrites the ref: take a driver from the SHA-256 above, never from the ref alone. Not run on the phone.
- **Run 16 of `f7-turnip.yml` (17 Dec, patches 0001–0004, build ID pinned to F7spill1's)**, published as the prerelease [`f7-turnip-v27.0.0-20261215-r2-F7mem2-run16`](https://github.com/ClockworkBlack/Compiler/releases/tag/f7-turnip-v27.0.0-20261215-r2-F7mem2-run16): `Turnip-v27.0.0-20261215-r2-Banners-AIO-F7mem2.zip`, 2,676,777 bytes, SHA-256 `c21860cb46b00585b6fe5b801615b02d95a6a22eb9f1f351df823e3938162f6d`; `meta.json` names it **Banners-AIO (all SoC) v27.0.0-20261215-r2-F7mem2**. Checked in the download: the pinned ID's 20 bytes are in the driver as constants (16 at offset 724,432, 4 at 729,904), as in F7mem1k; its own ELF note is `28ee792b413acc13c7f91d0de5028dc31253f59a` (app 1.4.23 maps it to F7spill1's); it holds `pvtmem: one size`, `TU_F7_PVTMEM` and `cs BOs made`. Same Banners tag, Mesa commit and build ID input as run 13, and its patches 0001–0003 are byte for byte run 13's, so it keeps F7mem1k's pipelines. Run 15 stopped at 0004's first version, whose helper sat where the A8xx series changes `tu_shader.cc`. Not run on the phone.
- **Run 13 of `f7-turnip.yml` (16 Dec, patches 0001–0003, build ID pinned to F7spill1's)**, published as the prerelease [`f7-turnip-v27.0.0-20261215-r2-F7mem1k-run13`](https://github.com/ClockworkBlack/Compiler/releases/tag/f7-turnip-v27.0.0-20261215-r2-F7mem1k-run13): `Turnip-v27.0.0-20261215-r2-Banners-AIO-F7mem1k.zip`, 2,676,417 bytes, SHA-256 `7e7c483c05dc5061bc4fa6609c2e36fbfde3637ae2113b690bc934825d615a2f`; `meta.json` names it **Banners-AIO (all SoC) v27.0.0-20261215-r2-F7mem1k**. The same code as F7mem1, built with Mesa's `-Dtu-build-id=477940b5621f205cd36cd817f3dc54ee13242f69`, the GNU build ID of F7spill1's `libvulkan_freedreno.so` (run 2). Checked in the download: the ID's 20 bytes are in the driver as constants (16 at offset 724,256, 4 at 729,728; clang folded the hex text), and in neither form in F7mem1. Runs 7, 9 and 11 built it but stopped at a check that looked for the ID as text. Not run on the phone.
- **Run 6 of `f7-turnip.yml` (16 Dec, patches 0001–0003)**, published as the prerelease [`f7-turnip-v27.0.0-20261215-r2-F7mem1-run6`](https://github.com/ClockworkBlack/Compiler/releases/tag/f7-turnip-v27.0.0-20261215-r2-F7mem1-run6): `Turnip-v27.0.0-20261215-r2-Banners-AIO-F7mem1.zip`, 2,676,467 bytes, SHA-256 `31f19821a19ab55c2be5f812b95a9d0071a9fae56eba019bd6ec4283bcde4f54`. Its `meta.json` names it **Banners-AIO (all SoC) v27.0.0-20261215-r2-F7mem1**, Vulkan 1.4.370; `libvulkan_freedreno.so` is 8,798,264 bytes and holds the census's file name and its pvtmem line (checked in the download). Not run on the phone. Run 5 (the push) built the same and published nothing.
- **Run 4 of `f7-turnip.yml` (16 Dec, patches 0001 and 0002)**, published as the prerelease [`f7-turnip-v27.0.0-20261215-r2-F7host1-run4`](https://github.com/ClockworkBlack/Compiler/releases/tag/f7-turnip-v27.0.0-20261215-r2-F7host1-run4): `Turnip-v27.0.0-20261215-r2-Banners-AIO-F7host1.zip`, 2,673,184 bytes, SHA-256 `dcdfc5b01e169d599d18ca7f4cf97f04af6d76b7cd780efaa82b6e800535ea72`. Its `meta.json` names it **Banners-AIO (all SoC) v27.0.0-20261215-r2-F7host1**; `libvulkan_freedreno.so` is 8,794,032 bytes and holds the extension's name and the import's messages (checked in the download). Not run on the phone. App 1.4.17 downloads it from the driver menu.
- **Run 2 of `f7-turnip.yml` (16 Dec, from `3988ce45`)**, published as the prerelease [`f7-turnip-v27.0.0-20261215-r2-F7spill1-run2`](https://github.com/ClockworkBlack/Compiler/releases/tag/f7-turnip-v27.0.0-20261215-r2-F7spill1-run2): `Turnip-v27.0.0-20261215-r2-Banners-AIO-F7spill1.zip`, 2,671,936 bytes, SHA-256 `7f1c7db67871887f1865f88d2ec43deb383b6823ba8fd488a5f84177f0ef6226`. Its `meta.json` names it **Banners-AIO (all SoC) v27.0.0-20261215-r2-F7spill1**, Vulkan 1.4.370; `libvulkan_freedreno.so` is 8,792,240 bytes, 2,000 more than Banners' own r2 build, and calls `qsort` in two more places, the two the patch adds. Run 1 (the push) built the same and published nothing.
- **App 1.4.14** (GameNative F7 patch 0099) downloads this zip from the driver menu, pinned to that SHA-256 ([kit/gamenative/README.md](../gamenative/README.md), the 1.4.14 section).

## Patch 0008: each shader tied to its program (17 Dec, not run on the phone)

**Why.** Patch 0007's name line never fired on the phone: the 17 Dec census logs had 1,191 to 1,201 `shader uploaded` lines and no `of compute pipeline named` line [F7]. It needed `VKD3D_CONFIG=debug_utils` and a module handle, and VKD3D-Proton gives a pipeline loaded from its pipeline library only a module identifier. Half the shaders that spill are fragment shaders (06:33 UTC run: 274 compute, 257 fragment), which 0007 never named.

**What it does.** For every graphics and compute pipeline, once per shader that the upload line logs (all shaders with `TU_F7_SHADER_CENSUS=2`): `shader of pipeline <stage> module <16 hex>[, inline | , by identifier][, debug name …] key <16 hex>: …`, then the same facts as the upload line. The module is the first 8 bytes of the module's BLAKE3 (Mesa's `vk_shader_module->hash`, what `vkGetShaderModuleIdentifierEXT` returns), computed from inline SPIR-V the same way, or read from the identifier the pipeline gives. The key is the upload line's. VKD3D-Proton F7 build 7 prints `F7 shader: <stage> hash <16 hex> module <16 hex>` with the same module bytes, so a census line is joined to a runner program by: key → module → VKD3D hash → `host container fnv1`. The line cap (`TU_F7_SHADER_CENSUS_MAX`) rises from 4,000 to 10,000, as every logged shader now has two lines.

**Pipelines stay.** Logging only, and the build ID stays pinned to F7spill1's (`tu_build_id=477940b5621f205cd36cd817f3dc54ee13242f69`), so the saved pipelines load. From this build on, a pinned build also declares the ID in its `meta.json` (`"tuBuildId"`), which the F7 app's pipeline guard reads before the library's own ELF note (1.4.19 and later), so a new pinned driver needs no app change to keep `pipelines/`. F7mem6census declared none; app 1.4.26 maps its ELF note (`a5f78ea1…`) to F7spill1's (app patch 0110), and the first start on it under an older app kept `pipelines/` through `F7_KEEP_PIPELINES=1` (launch traces of 17 Dec). App 1.4.27 also compares a stored mark through the maps, so a mark that names `a5f78ea1…` keeps `pipelines/` on F7mem7names. Checked at the desk: both changed files compile on Mesa `3ce7068f30` with Banners' AIO patches and 0001–0007.

**Published (run 35, 17 Dec):** prerelease `f7-turnip-v27.0.0-20261215-r2-F7mem7names-run35`, zip `Turnip-v27.0.0-20261215-r2-Banners-AIO-F7mem7names.zip`, 2,681,887 bytes, SHA-256 `65f8135c0422c52f5640bab03bf981276946f1d00e662c5cac01794b558d1b1a`. Downloaded and checked: `meta.json` declares `"tuBuildId": "477940b5621f205cd36cd817f3dc54ee13242f69"`; the library's own ELF note is `20b57b6a…`; it holds patch 0008's line format and the new cap's variable. Install by hand: GameNative **Settings › Emulation › Driver Manager › Import ZIP**, then the game's menu › **Edit container › Graphics › Graphics Driver Version** › **Banners-AIO (all SoC) v27.0.0-20261215-r2-F7mem7names**. **Not run on the phone.**

## Patch 0009: was each compute shader loaded or compiled? (17 Dec, not run on the phone)

**Why.** In the 17:27 run of 17 Dec (runner f7.9) every pipeline came from the runner's blobs, and 3,527 compute pipelines were made in 36 ms or less each, yet 47 makes of the title's `CS_RaytracingResolve_*_Wrapped` took 0.5 to 49 s, 210 s in all, and the same 39 Turnip keys were built in seven earlier runs [F7]. VKD3D-Proton puts no driver binary in a pipeline blob while its global pipeline cache is on, which it forces unless `VKD3D_SHADER_CACHE_PATH=0` (`device_workarounds.c`, `cache.c`) [doc]. So across runs a Turnip binary can only come from Mesa's disk cache, which an Android build keeps off unless `MESA_SHADER_CACHE_DISABLE=false` (GameNative's default container sets it, with `MESA_SHADER_CACHE_MAX_SIZE=512MB`) and which writes on one background thread at the lowest priority (`disk_cache.c`, `u_queue.c`) [doc]. The logs cannot say which of these lost the big shaders.

**What it logs** (to `turnip-memory.log`, lines starting `pipeline cache:`):

- at the first compute pipeline: the disk cache on or off, its kind, its last two folders, and how many MB of its limit are used;
- each compute shader compiled, with its time from entering `vkCreateComputePipelines` and the thread that compiled it, by Linux ID and name (Wine writes a thread's Windows description, such as a Rust thread name, to its Linux name, up to 15 bytes); after a compile of `TU_F7_CACHE_SYNC_MS` (default 500) or more, the thread waits for the disk cache's queue and says "written to disk (N KB)" or "NOT on disk";
- each load from the disk cache of 100 ms or more;
- totals every 500 compute pipelines: from memory, from the disk cache, compiled.

`TU_F7_SHADER_CENSUS=0` turns the lines off; `TU_F7_CACHE_SYNC_MS=0` turns the wait off.

**What we expect.** "disk cache is on" with the limit near 512 MB, and the resolve shaders "compiled" this run and "written to disk"; then, on the next start, "loaded from the disk cache". If the next start compiles them again although they were written, the disk cache dropped or refused them (its limit, or the eviction that keeps it under the limit); if this run says "NOT on disk", the write is lost. If it says "OFF", the fast pipelines came from somewhere else, and the runner's blobs need VKD3D-Proton's per-pipeline cache (`VKD3D_SHADER_CACHE_PATH=0`).

**Inside the create, or outside it?** The runner session reads in its code (f7.9, 17 Dec, 17:55 UTC) that its create-with-blob timer wraps the one `CreateComputePipelineState` call, and the longest was 36 ms, while the long stalls end at the millisecond of a Turnip upload [report]. So the 24 to 49 s compile may sit outside that call (vkd3d finishing a pipeline later, or a create the runner does not time). This line's time is measured from Turnip's own entry, so its end time minus its milliseconds gives the compile's start: laid beside the runner's create windows (runner f7.10, if built), it shows which call held the compile. Wine's thread IDs are not Linux thread IDs, so match by time, and by the thread's name where the runner names its threads.

The first builds lack parts of this: `F7mem9cache` (run 37) the thread, `F7mem9b` (run 39) its name; use `F7mem9c`.

**The pipelines stay.** Nothing here takes part in a cache key or changes compiled code, so it pins F7spill1's build ID like F7mem7names (`tu_build_id=477940b5621f205cd36cd817f3dc54ee13242f69`).

**Checks at the desk.** Applies after 0001–0008 on Banners-AIO r2's tree; `libvulkan_freedreno.so` builds for a Linux host with no warning. Not run on a device.


**Published (run 39, 17 Dec):** prerelease `f7-turnip-v27.0.0-20261215-r2-F7mem9b-run39`, zip `Turnip-v27.0.0-20261215-r2-Banners-AIO-F7mem9b.zip`, 2,682,576 bytes, SHA-256 `677238927a53334f65b9cd2dbe2d176b5e17e03db10250bd23096091f04bc197`. Downloaded and checked: `meta.json` declares `"tuBuildId": "477940b5621f205cd36cd817f3dc54ee13242f69"`, and the library holds 0009's lines with the thread. Install by hand: GameNative **Settings › Emulation › Driver Manager › Import ZIP**, then the game's menu › **Edit container › Graphics › Graphics Driver Version** › **Banners-AIO (all SoC) v27.0.0-20261215-r2-F7mem9b**. **Not run on the phone.**

**F7mem9b is replaced by F7mem9c** (the thread's name on the same lines); its record above stays for its hash.

**Published (run 41, 17 Dec):** prerelease `f7-turnip-v27.0.0-20261215-r2-F7mem9c-run41`, zip `Turnip-v27.0.0-20261215-r2-Banners-AIO-F7mem9c.zip`, 2,682,800 bytes, SHA-256 `1d26d9907778c8683904a529ecdbfac1cea64015f7f1199dbc8aab10612ae9d7`. Downloaded and checked: `meta.json` declares `"tuBuildId": "477940b5621f205cd36cd817f3dc54ee13242f69"`, and the library holds 0009's lines with the thread's ID and name. Install by hand: GameNative **Settings › Emulation › Driver Manager › Import ZIP**, then the game's menu › **Edit container › Graphics › Graphics Driver Version** › **Banners-AIO (all SoC) v27.0.0-20261215-r2-F7mem9c**. **Not run on the phone.**

**First run of 0009 (F7mem9c, 17 Dec, 18:24 UTC) [F7].** "Mesa's disk cache is OFF (not created)": the container sets no `MESA_SHADER_CACHE_DISABLE=false`. Of 2,000 compute pipelines 1,951 came from memory, none from the disk cache, 49 were compiled (725 ms in all, longest 198 ms). The 80,000-instruction resolve shaders were not compiled: their code reached the driver from what VKD3D-Proton handed it (the runner's blobs), with the disk cache off, so nothing needs turning on. The same pipelines had waited 87 s at 17:27 with the same blobs and settings; why is open (chain-inbox MRD83, MRD84, MRL55).

## Patch 0010: real barycentrics, switched on by a variable (18 Dec, not run on the phone)

**Why.** The runner draws GTA VI's pixel programs with a stand-in of 1/3 for each barycentric weight when the device has none (`no_barycentrics`), and a third of a constant has no slope: edge vectors come out 0, and a normalize of 0 is not a number, a leading cause of the speckle (chain-inbox MRL70). Turnip has no `VK_KHR_fragment_shader_barycentric` (MRD106), so VKD3D-Proton tells D3D12 programs `BarycentricsSupported = FALSE`, and the runner reads exactly that flag (`D3D12_OPTIONS3`) to choose the stand-in [doc, the runner's `host.rs`; MRD108]. Its other route, `LARP_EMULATE_BARYCENTRICS=1`, adds a geometry stage to each such draw.

**What it does.** The Adreno's `bary.f` instruction interpolates a varying from any pair of weights (i, j), and the result is linear in them. Read at the three corner pairs (0,0), (1,0) and (0,1) it gives the three vertex values; the weights that go with them are (1−i−j, i, j) from the hardware's own pair. So the per-vertex values, the barycentric weights and ordinary interpolation all agree, with no geometry stage: three `bary.f` reads per per-vertex input and two subtractions per weight. The extension, its feature and `triStripVertexOrderIndependentOfProvokingVertex = false` are offered **only with `TU_F7_BARYCENTRIC=1`** (the game's menu › Edit container › Environment › **+**, Name `TU_F7_BARYCENTRIC`, Value `1`). Without it the build reports what F7mem9c does.

**Checked at the desk** [doc, host build of this tree on Mesa's GPU shim as the Adreno 830; Codebreakers `tools/tu-gfx`]:
- the three shapes VKD3D-Proton's translator writes for `SV_Barycentrics` and `GetAttributeAtVertex` (dxil-spirv's reference shaders `barycentrics`, `barycentrics-2`, `barycentrics-vertex-index`: nested per-vertex arrays, packed components, a flat index, centroid no-perspective and per-sample weights) all compile: for example `GetAttributeAtVertex(a, 2) * bary.x` is one `bary.f` at (0,1) and three ALU instructions;
- a dynamic vertex index and `fwidth` of the weights compile;
- with the variable unset, two ordinary fragment programs (smooth, centroid, offset, flat and no-perspective inputs) give byte-identical Adreno code for both stages with and without the patch.

**Not proven.** Which hardware vertex sits at (0,0) against the game's vertex order and the provoking vertex; and points and lines, whose weights follow the hardware's pair. **The order matters for GTA VI** (the runner session, from its translator, 18 Dec): vertex 0 must be the provoking vertex, as the console's programs mix per-vertex values with flat ones taken from it. Patch 0011 (below) settles that on the GPU; use F7bary2, not F7bary1, with the variable.

**The pipelines.** With the variable unset nothing changes, so the build pins F7spill1's build ID like F7mem9c (`tu_build_id=477940b5621f205cd36cd817f3dc54ee13242f69`): the pass touches only the two barycentric intrinsics, which no shader the earlier builds compiled can hold (the SPIR-V capability was not offered). **With the variable set, the first start makes every pipeline again**, for two reasons: the runner's warm list keys on `no_barycentrics` (its `manifest.rs`), and VKD3D-Proton adds its barycentric shader extension to the shader interface key that every saved blob carries (`vkd3d_compute_shader_interface_key`), so the runner's blob folder (named from that key) changes [doc]. A VKD3D-Proton build that leaves that one extension out of the key would keep the blobs (chain-inbox MRO36). Try the variable only after the `LARP_EMULATE_BARYCENTRICS=1` run has said whether barycentrics are the speckle's cause.

**Published (run 45, 18 Dec):** prerelease `f7-turnip-v27.0.0-20261215-r2-F7bary1-run45`, zip `Turnip-v27.0.0-20261215-r2-Banners-AIO-F7bary1.zip`, 2,683,429 bytes, SHA-256 `ad27a3ba6461cc9bcad538e5eae4eb37ed5a851b84f58ce8181720a3eaa62982`. Downloaded and checked: `meta.json` declares `"tuBuildId": "477940b5621f205cd36cd817f3dc54ee13242f69"`, the build log applied 0001–0010 and pinned the ID, and the library holds `TU_F7_BARYCENTRIC` and `VK_KHR_fragment_shader_barycentric`. Install by hand: GameNative **Settings › Emulation › Driver Manager › Import ZIP**, then the game's menu › **Edit container › Graphics › Graphics Driver Version** › **Banners-AIO (all SoC) v27.0.0-20261215-r2-F7bary1**. Without `TU_F7_BARYCENTRIC` it stands in for F7mem9c. **Not run on the phone.** (Run 44, a push build without the pin, was cancelled.)

## Patch 0011: the provoking vertex first (18 Dec, not run on the phone)

**Why.** The runner's translated pixel programs read `attributeAtVertex(k)` beside flat inputs, and its translator orders vertices as the console does: "vertex 0 the provoking vertex" [doc, the runner's `lower.rs`, by the runner session]. Nothing documents which corner of the Adreno's (i, j) plane is the provoking vertex.

**What it does.** Each per-vertex row the program reads is read a second time as a flat input on the same varying (a second VPC location fed from the same output register, which the linker allows), and the hardware fills it from the provoking vertex. The corner whose value is nearest to it, summed over every float row the program reads at a constant offset, is taken as vertex 0, and both the per-vertex values and the weights turn by the same step, so they still pair. A NaN keeps corner (0,0). The order of the other two vertices stays the hardware's, as AMD's own is not stable either. The weights are now lowered after linking too, so both use the same turn.

**Limits.** Integer per-vertex rows: `bary.f` is float arithmetic and does not keep their bits, so vertex 0 of an integer row comes from the flat read (exact) and vertices 1 and 2 are not exact. A program that reads the weights but no float per-vertex row has nothing to compare, and corner (0,0) stays vertex 0. Cost: one flat input per per-vertex row read, and about ten ALU instructions once per pixel (the vertex-index test grew from 16 to 54 instructions).

**Checked at the desk** [doc, host build]: the five test programs (dxil-spirv's three shapes and two GLSL forms) compile, each with one `flat.b` per row and the selection read by hand in the final NIR; ordinary programs still give byte-identical code for both stages.

**Mesh shaders come with it.** This Turnip offers `VK_EXT_mesh_shader` on the Adreno 830 (`tu_has_mesh_shader`: A8xx with 32 KiB of shared memory; task and mesh stages become compute shaders feeding a generated vertex shader). VKD3D-Proton hides it today only because barycentrics are missing (its UE5 workaround), so with `TU_F7_BARYCENTRIC=1` the runner would also switch from its own mesh emulation to the driver's, a path never run on the phone. **For the barycentrics arm also set `LARP_MESH_EMULATION=1`**, which keeps the runner's emulation (its `automatic_shader_modes`); the driver's mesh path is an A/B of its own.

**The pipelines.** As 0010: identical code with the variable unset, so the build pins F7spill1's ID.

**Published (run 47, 18 Dec):** prerelease `f7-turnip-v27.0.0-20261215-r2-F7bary2-run47`, zip `Turnip-v27.0.0-20261215-r2-Banners-AIO-F7bary2.zip`, 2,685,329 bytes, SHA-256 `704b8999f061470c8a477cebb521f83e7bdf5f9384d2037a078ca9370fd2c506`. I downloaded it and checked:
- `meta.json` declares `"tuBuildId": "477940b5621f205cd36cd817f3dc54ee13242f69"`;
- the build log applied 0001–0011;
- the pinned ID's 20 bytes are in the driver (16 at offset 727,248, 4 at 732,720);
- the library holds `TU_F7_BARYCENTRIC` and `VK_KHR_fragment_shader_barycentric`.

Install it by hand: GameNative **Settings › Emulation › Driver Manager › Import ZIP**, then the game's menu › **Edit container › Graphics › Graphics Driver Version** › **Banners-AIO (all SoC) v27.0.0-20261215-r2-F7bary2**. Without `TU_F7_BARYCENTRIC` it stands in for F7mem9c. It replaces F7bary1. **Not run on the phone.** Run 46, a push build without the pin, was cancelled.

## Patch 0012: a wake-up the kernel misses (18 Dec, not run on the phone)

**Why.** In the 01:27 UTC run of 18 Dec (F7mem9c), the frame-pacing session read `turnip-memory.log`. A wait on a submit that ran 76.6 ms on the GPU, after 6.5 ms in the kernel queue, returned 409,803 ms later with success. That was about 4 s after the phone was unfolded and turned, and 0.36 s before the runner's wait bound ended the game (`0x887A0005`). No submit was left unfinished, and the longest ran 1,061 ms. From about 540 s, 26 of 33 slow waits ended 500 ms or more after their queue and GPU time, most about 1.1 s late [F7].

Both upstream wait fixes are in this tree: 8 Oct's zero-timeout fix (`e984ef29`) and 21 Nov's repair (`baa85bd`) are ancestors of Mesa `3ce7068f30`, and the wait code is upstream's except for 0005's log. The cause is in the kernel. In Samsung's Galaxy S25 KGSL source, a waiting thread is woken only when the kernel processes its event groups. On the Adreno 830's GMU scheduler that follows the GMU's "retired" message, or other GPU work that makes the kernel read the GMU's message queue. The retired timestamp itself is already in the context's memstore, and a read ioctl reads it directly [doc].

**What it does.** Each kernel wait lasts at most `TU_F7_WAIT_SLICE_MS` (default 16 ms). After a slice times out, and after the whole wait times out, the driver reads the retired timestamp; if the submit has retired, the wait ends there. The fence poll for "wait for any of these" does the same for fences made from timestamps. Each retire found this way writes a `missed wake:` line to `turnip-memory.log`, with:
- the context and timestamp;
- how far into the wait it was found;
- how long after the GPU finished it, from 0005's profile;
- a running count.

The first 20 are written, then every 200th and any 500 ms or later. `TU_F7_WAIT_SLICE_MS=0` gives the stock single wait. Cost: up to about 60 short ioctl pairs a second for each thread that is waiting.

**Checked at the desk** [doc, host build]:
- the file compiles with KGSL on and no new warning;
- a simulation of the loop against a kernel that never wakes ends each wait within one slice of the retire (a wait without end on a submit retired at 77 ms ends at 80 ms);
- the simulation still times out at the deadline when nothing retires.

**Not proven.** That the memstore holds the retire when the wake is missed. If no `missed wake:` line appears while slow waits still run past queue plus GPU time, the retire itself is late, and this patch cannot help.

**The pipelines stay.** The compiler is untouched, so the build pins F7spill1's ID like the others. With `TU_F7_BARYCENTRIC` unset, 0010 and 0011 change nothing, so this build is F7mem9c plus the wait guard.


**Published (run 49, 18 Dec):** prerelease `f7-turnip-v27.0.0-20261215-r2-F7wake1-run49`, zip `Turnip-v27.0.0-20261215-r2-Banners-AIO-F7wake1.zip`, 2,686,455 bytes, SHA-256 `929d43f8c81faf47a4089a0407a7e0364005fd46876bbff4c990c2807f956083`. I downloaded it and checked:
- `meta.json` declares `"tuBuildId": "477940b5621f205cd36cd817f3dc54ee13242f69"` and lists 0001–0012;
- the pinned ID's 20 bytes are in the driver (16 at offset 727,632, 4 at 733,104);
- the library holds `missed wake`, `TU_F7_WAIT_SLICE_MS` and `TU_F7_BARYCENTRIC`.

Install it by hand: GameNative **Settings › Emulation › Driver Manager › Import ZIP**, then the game's menu › **Edit container › Graphics › Graphics Driver Version** › **Banners-AIO (all SoC) v27.0.0-20261215-r2-F7wake1**. Leave `TU_F7_BARYCENTRIC` unset. **Not run on the phone.** Run 48, a push build without the pin, was cancelled.

## Patch 0013: what the phone's driver says at a GPU crash (18 Dec, not run on the phone)

**Why.** The 17:43 UTC run of 18 Dec ended in a device loss: one submit started and never finished, the waits returned an error about 2 s later, then `0x887A0005`. Nothing had run 250 ms or more in the two minutes before, so a fault or a hang at once is likelier than a slow submit [F7]. The app's logcat holds no line about it: KGSL writes hangs and page faults to the kernel log, which an app cannot read without root.

**What KGSL offers without root** [doc: Samsung's Galaxy S25 KGSL source and Mesa's `msm_kgsl.h`]: a context created with `KGSL_CONTEXT_FAULT_INFO` keeps its GPU page faults (address, read or write, and whether the page was missing, forbidden, external or stalled), the last 5 s of them, at most 40. Once the context is invalid, `IOCTL_KGSL_GET_FAULT_REPORT` returns them to the app that owns it. A kernel that lacks the flag masks it off, so asking is safe.

**What it does.**
- Every context asks for fault info (`TU_F7_FAULT_INFO=0` gives the stock flags).
- When a wait fails with a lost device, or KGSL's reset status says a reset happened, it writes `fault report:` lines once per context: KGSL's reset status by name (guilty or unknown); each page fault, up to 16, with its address, read or write, its kind and the live buffer it falls in (its size and offset), or the nearest buffer and how far away; or "no GPU page fault recorded", which means a hang or a fault of another kind, not a bad address; or why KGSL gave none.
- Every 5 s with missed wake-ups it writes `missed wake 5 s:` with the catches, the late sum and maximum, and the part already late when the wait began (asked for by the frame-pacing session).

**Checked at the desk** [doc, host build]: the file compiles with KGSL on and no new warning; the three calls follow the kernel's own sequence (number of types, counts, then entries).

**What it can tell.** A page fault at an address inside a buffer points at an out-of-range read or write in a shader; one outside every buffer points at a freed or never-made buffer; no fault points at a hang (a shader that does not end, or a wait on the GPU). It cannot say which shader.

**The pipelines stay.** The compiler is untouched, so the build pins F7spill1's ID like the others. This build is F7wake1 plus the fault report.

**Published (run 51, 18 Dec):** prerelease `f7-turnip-v27.0.0-20261215-r2-F7fault1-run51`, zip `Turnip-v27.0.0-20261215-r2-Banners-AIO-F7fault1.zip`, 2,688,089 bytes, SHA-256 `19a2c6c5d96bf733f13b14345a0e78b0beddc53e2b7f775368d4a8d2421d7ce1`. I downloaded it and checked:
- `meta.json` declares `"tuBuildId": "477940b5621f205cd36cd817f3dc54ee13242f69"`;
- the build log applied 13 patches;
- the pinned ID's 20 bytes are in the driver (16 at offset 728,624, 4 at 734,096);
- the library holds `fault report`, `TU_F7_FAULT_INFO`, the `missed wake` 5 s line and `TU_F7_WAIT_SLICE_MS`.

Install it by hand: GameNative **Settings › Emulation › Driver Manager › Import ZIP**, then the game's menu › **Edit container › Graphics › Graphics Driver Version** › **Banners-AIO (all SoC) v27.0.0-20261215-r2-F7fault1**. Leave `TU_F7_BARYCENTRIC` unset. It replaces F7wake1. **Not run on the phone.** Run 50, a push build without the pin, was cancelled.

## Patch 0014: a shader made at a freed shader's address keeps its name line (18 Dec, not run on the phone)

At 17:43 one pixel shader had an upload line and no name line. Patch 0008 kept a set of every shader it had named, by address, and never took a shader out when it was freed, so a new shader built at the same address was skipped (the frame-pacing session's guess, confirmed by reading the code). Each shader now leaves the set when Turnip frees it. Logging only: no change to the picture, and the build pins F7spill1's ID, so the pipelines stay. This build is F7fault1 plus this fix.

