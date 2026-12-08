# 01 Why the maps fill

Part of [memory-maps](README.md). Fact ids in brackets point into [facts.json](facts.json); sources are in [sources.md](sources.md).

## In short

A memory map is one entry in the kernel's list of a process's address ranges. The kernel merges two neighbouring entries only when everything about them matches. Four things in Banana Native make entries that can never match a neighbour:

- **The driver's CPU-side blocks.** Qualcomm's driver keeps blocks of 64 KiB or more for each pipeline it builds, about 2.6 a pipeline on an Odin 3 [8E]. Android's allocator gives each such block its own entry, plus guard entries, so a pipeline costs about 5 maps [doc], [inferred]. The F7 build's arena removes this part.
- **GPU memory mapped for the CPU.** Each `/kgsl-3d0` piece is backed by its own hidden file [doc].
- **dma-buf memory.** Each buffer is its own file [doc]. On the Fold 7 each of Banana Native's guest memory allocations shows up twice [F7].
- **Banana Native's guest memory.** It is cut into pieces with different access rights, to see which pages the game writes [doc], [F7].

Nothing is freed during a session: the replay keeps every pipeline [report], and the game keeps its memory.

## 1. What the kernel counts

Every range of a process's address space with one set of properties is one *VMA* (virtual memory area). The properties are its access rights, its flags, the file behind it and its offset in that file. `/proc/<pid>/maps` prints one line per VMA, and the kernel keeps the count in `mm->map_count`. The limit `vm.max_map_count` caps that count ([02](02-the-fold-7-limit.md)) [doc].

The count rises in three ways:

- A new map (`mmap`) adds an entry, unless it merges with a neighbour.
- Changing the rights of part of an entry (`mprotect`) *splits* it into two or three entries.
- Unmapping the middle of an entry (`munmap`) splits it into two.

The kernel refuses a split when the process already holds the limit, and a new map only when it holds more than the limit. So a process can sit one above the limit after an `mmap`. On Linux 6.6 that is `map_count >= sysctl_max_map_count` in `split_vma()` and `map_count > sysctl_max_map_count` in `do_mmap()` [doc] (`maps-limit-check-split`, `maps-limit-check-mmap`). f7-maplimit measured the same on Linux 6.18: refused at exactly the limit for a split, and one more new map allowed [other].

## 2. When two neighbours merge

After a change, the kernel merges two touching entries only if all of these hold (Linux 6.6, `is_mergeable_vma()` and its callers) [doc] (`maps-merge-rules`):

- the same flags (access rights, accounting, locking, huge-page advice and so on; only the soft-dirty bit may differ);
- the same file and, for files, offsets that run on; anonymous memory also needs a compatible `anon_vma` (none, or the same one) and offsets that run on;
- no `close` handler in the entry's operations when the merge would remove an entry;
- the same userfaultfd context and the same anonymous name (`[anon:...]`).

This is why some families of maps never merge:

| Family, as `/proc/self/maps` shows it | Why two of them never merge | Source |
|---|---|---|
| `/kgsl-3d0 (deleted)`: GPU memory the driver mapped for the CPU | Each GPU allocation is backed by its own shmem file, made by `shmem_file_setup("kgsl-3d0", size, VM_NORESERVE)`. That file is unlinked, hence "(deleted)", and the map's `vm_file` is switched to it. The map's operations have a `close` handler too | [doc], kgsl source (an older Qualcomm kernel tree) (`maps-kgsl-own-file`) |
| `/dmabuf:system`: shared buffers from the system heap | `dma_buf_mmap()` sets the map's file to the buffer's own file, so every buffer is a different file. The name is the file's name `dmabuf` and the buffer's name | [doc], Linux `drivers/dma-buf/dma-buf.c` (`maps-dmabuf-own-file`) |
| `[anon:scudo:secondary]` with `---p` neighbours | Each large block sits between guard pages, mapped with no access. A block and its guards have different rights, so they cannot merge | [doc], Scudo `secondary.h` (`maps-scudo-guard-pages`) |
| `[anon:nxnative guest]` pieces | Banana Native write-protects parts of the guest memory to see what the game writes. Neighbours with different rights cannot merge. On the Fold 7, 1,795 neighbours with the *same* rights and name stayed apart too, because of a hidden difference: flags or offsets | [F7] log line 1504 (`maps-guest-unmerged`) |

## 3. The driver's host blocks: the 2.6 figure

**Where they come from.** Vulkan lets an app pass the driver its own functions for CPU memory (`VkAllocationCallbacks`). Each request carries a *scope*: command, object, cache, device or instance [doc]. Qualcomm's driver sends its object-scope blocks through the callbacks the app gives the device. That is how Banana Native can count them (`DM_VK_HOSTMEM=1`) and place them (the arena) [8E] (`maps-vulkan-scopes`).

**How many.** At the Castle Town gate on an AYN Odin 3, which has the Fold 7's chip and Qualcomm driver 512.800.72 (`0x80320048`), Banana Native counted [8E] (`maps-driver-blocks-per-pipeline`):
- 2,629 object-scope blocks of 64 KiB or more (308.5 MiB);
- 253 cache-scope blocks and 24 instance-scope blocks, 2,906 in all;
- 997 live pipelines.

2,629 ÷ 997 = 2.64, the "about 2.6 per pipeline". Upstream sampled 400 of the blocks: 95 % began with zeros and 2 % with SPIR-V [8E] (`maps-driver-blocks-content`), so they are not obviously copies of the shader code.

**Why a block over 64 KiB costs maps.** Android's allocator is Scudo. Its *primary* allocator serves sizes up to its largest size class, 0x10010 bytes: 64 KiB plus a 16-byte header, so a request of up to 65,536 bytes. Those come from large shared regions and add no maps [doc] (`maps-scudo-secondary-threshold`). Anything larger goes to the *secondary* allocator, which maps each block separately:
- It reserves the size plus a guard page on each side, with no access.
- It makes the usable part readable and writable and names it `scudo:secondary`.
- So one block is three entries: guard, block, guard. When blocks lie next to each other, the guards of neighbours merge (same rights, no file), so a dense run costs about two entries a block [doc], [inferred] (`maps-scudo-guard-pages`).
- Scudo keeps at most 32 freed secondary blocks for reuse (each up to 2 MiB), so a large count of these maps means live blocks [doc] (`maps-scudo-cache`).

**So about 5 maps per pipeline without the arena** [inferred] (`maps-maps-per-pipeline-noarena`): 2.6 blocks × about 2 maps. The Odin 3's crash session fits this. With prewarm off it reached [8E]:
- 5,197 pipelines;
- 10,438 `scudo:secondary` blocks (947 MiB);
- 10,004 `---p` guard maps of 4 KiB or less and 7,757 of 64 KiB or less;
- in all, about 28,000 of its 66,084 maps, about 5.4 a pipeline.

**Why the count only grows.**
- Banana Native's replay never destroys a pipeline during a session [report] (`maps-pipelines-kept`). Whether destroying one would free its blocks has never been measured (`maps-open-destroy-frees`).
- On the Odin 3 the blocks also jumped at area changes, not only with new pipelines. In issue #357, 4,124 to 4,844 blocks were live while pipelines went from 339 to 1,762 [8E] (`maps-area-change-jumps`).

**On Turnip** (Mesa's driver, not the Fold 7's choice), compile storms held 27,000 blocks, about 54,000 maps: "two process maps a block" [8E].

## 4. The fix the F7 build carries: the driver arena

Upstream PR #776 (`DM_VK_HOSTMEM_ARENA`, merged 1 December 2026, in no release yet) gives the driver's device an allocator of its own [doc] (`maps-arena`):

- one range of 8 GiB is reserved with `MAP_NORESERVE` and named `nxnative driver arena`: one map, and no memory used until touched;
- blocks of 64 KiB to 1 MiB come from five power-of-two size classes, each block aligned to its size;
- a freed block goes on its class's free list, and its pages go back to the system with `madvise(MADV_DONTNEED)`, which does not split the map;
- smaller and larger blocks stay with malloc; when the range is full, malloc is used and the block is counted as *refused*;
- it is on by default for driver ID 8, Qualcomm's.

On the Odin 3, a 3-minute walk ended at 30,069 maps with the arena, against 36,825 without; 19.0 against 19.1 fps [8E]. A 25-hour session with the arena ("suspended in between", upstream says, so the 185,000 frames are about 2.7 hours of play at 19 fps [inferred]) ended at 45,498 maps after 185,000 frames, with 10,632 blocks, and no map crash [8E] (`maps-arena-long-session`).

On the Fold 7 (F7 build, 1 December, 23:30), the log reads at the end [F7] (`maps-arena-fold7`):

> driver arena: 2236 blocks live, 418.5 of 8192 MiB carved, 2889 carved and 144582 reused so far, 0 refused

2,236 blocks at about two maps each is about 4,500 maps the arena saved [inferred].

## 5. What fills the maps on the Fold 7 with the arena

The log's last reading, line 1488, is 31,694 lines [F7] (`maps-fold7-breakdown-end`). Of those, 631 are not maps at all ([02](02-the-fold-7-limit.md) §4). The rest:

| Group | Maps | What it is |
|---|---|---|
| Banana Native's guest block | 18,271 | The guest memory, in one reserved range. 4,188 placed maps (dma-buf memory at its guest address, in 4,052 segments) and 14,083 anonymous pieces with different access rights |
| dma-buf maps outside the guest block | at least 4,044 | 3,174 of 64 KiB or less, 663 of up to 1 MiB, 207 of up to 16 MiB |
| `/kgsl-3d0` | 3,613 | The driver's own GPU memory mapped for the CPU. 2,878 of them are 64 KiB or less (78.3 MiB, about 28 KiB each) |
| Files and libraries | 1,771 | From the memory line at 1487. The number does not change from line 384 to the end |
| Anonymous with no access (`---p`) | at least 1,682 | Guard pages and reserved ranges: 814 of 64 KiB or less, 644 of 4 KiB or less, 224 of up to 16 MiB (1,896 MiB of reserved space) |
| `[anon:scudo:secondary]` | at least 310 | Large malloc blocks the arena does not take: under 64 KiB, over 1 MiB, or not from the driver |

The guest block, not the driver, is the largest part. It also grew the most: +7,156 maps between lines 550 and 888 [F7]. That growth is Banana Native's own: write protection to track what the game writes, and placed memory [doc], [F7].

Banana Native coarsens the tracking as the count rises. It uses blocks of 64 KiB from 40 % of the limit, 256 KiB from 50 %, 1 MiB from 60 % and 4 MiB from 70 %, and it compacts past 75 % [doc] (`maps-banana-levels`). The Fold 7's log shows the first step at 41 % [F7]:

> dirty-page tracking: in blocks of 64 KiB from now on (684 regions protected so far)

**Each guest memory allocation is mapped twice.**
- The log counts 4,172 live memory allocations at the end, 4,188 placed maps in the guest block, and at least 4,044 dma-buf maps outside it [F7] (`maps-dmabuf-guest`).
- The likely reading: Banana Native maps each guest allocation's dma-buf once at its guest address, and the driver keeps its own map of the same buffer. So about two maps per guest allocation [inferred].
- The log also says placed maps are "not advertised by the driver" on this phone (line 144) [F7]. So this is a property of the Fold 7's driver, and newer drivers may differ.

**The `/kgsl-3d0` maps are the driver's, not Banana Native's.** Banana Native's own allocations are dma-bufs, so these come from the driver's internal GPU memory: command streams, descriptors, shader code and so on [inferred]. On the Fold 7 they followed both pipelines and image views [F7] (`maps-kgsl-fold7`):

| Readings | Pipelines | Image views | Images | kgsl maps |
|---|---|---|---|---|
| Lines 301 → 550 (pipelines made) | +1,582 | +12 | +7 | +668, about 0.42 per pipeline |
| Lines 888 → 1077 (an area loads) | +46 | +1,674 | +869 | +1,682, about 1 per new view |
| Lines 1077 → 1488 | +107 | +1,318 | +853 | +945, about 0.7 per new view |

Which driver object owns them is not proven (`maps-open-kgsl-owner`).

**The arena's blocks per pipeline on this driver.** Live arena blocks were 0.65, 0.63 and 0.68 per live pipeline at lines 453, 550 and 888, while prewarm made pipelines. They were 1.13 and 1.19 at lines 1077 and 1488, after an area load: +829 blocks with +46 pipelines, while images went +869 and views +1,674 [F7] (`maps-arena-blocks-per-pipeline-fold7`). That is a quarter of the Odin 3's 2.6, but the two are not measured the same way:
- the arena counts 64 KiB to 1 MiB blocks of every scope;
- the 2.6 counts object-scope blocks of 64 KiB or more;
- the drivers differ (512.800.39 against 512.800.72);
- the Fold 7's pipelines mostly came from the pipeline cache.

So on this phone the driver's blocks follow images and views as well as pipelines [inferred]. That fits the Odin 3's jumps at area changes.

## 6. What each part costs, and what removes it

| Part | Maps it costs | What removes or limits it | Status |
|---|---|---|---|
| Driver host blocks of 64 KiB to 1 MiB | About 2 per block; about 5 per pipeline on the Odin 3 | The arena: on in the F7 build | Measured to work on both phones [8E], [F7] |
| Driver host blocks over 1 MiB, and blocks the full arena refuses | About 2 each | None. Refusals are counted in the `driver arena:` line | 0 refused on the Fold 7 [F7] |
| `/kgsl-3d0` | 1 per driver GPU allocation that the CPU sees | Only the driver (sub-allocating) | 3,613 at 95 s [F7] |
| dma-buf | About 2 per guest allocation on this driver | Placed maps from the driver, which this driver lacks | 4,044 + 4,188 at 95 s [F7] |
| Guest block pieces | Grows with write tracking | Banana Native's coarser blocks from 40 % and compaction past 75 % | 14,083 at 95 s [F7] |
| `[page size compat]` lines | 0 real maps, but counted by the app | Nothing to fix: they are not maps | At least 631 [F7] |
