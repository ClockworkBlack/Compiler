# Where the phone's 15,102 MB went in the GTA VI runs of 16 Dec 2026: a memory model from the project's own evidence

**Scope and sources.** Only this project's evidence: the 22:37 UTC run's export (`launch-trace.txt`, `guest-stdout.log`, `ai-summary.md`, `host-events.jsonl`, `session-events.jsonl`, `wine-console.log`), the staged chain lines WLD97–WLD120, WLL36–WLL40 and WLO24–WLO30 (`chain-inbox/2026-12-15-wrapper-loader-console/README.md`), `HANDOFF.md`, the `kit/` READMEs and patches, and source read to learn what a counter means (vodka-legacy v0.8.5 at `2a724bba`; Mesa `3ce7068f30`; Samsung's Galaxy S25+ kernel tree, another phone on the same chip). No web page was opened. The source pool (`research/pool/`, last run 14 Dec) holds nothing on this runner; the chain's own lines on zram are D10.15–D10.17, D10.55, D10.56 and O10.2.

**Labels.** [F7] measured on the owner's Fold 7, with file and line pattern. [doc] source code read. [other] another device. [inferred] a conclusion from labelled facts. [inferred from inferred: Ix] a conclusion that rests on conclusion Ix. Each inference says what would falsify it. Times are seconds since the launch trace's start (22:37:45 UTC); the runner's clock minus that gives the same scale.

**The raw exports of the 19:20 and 22:03 runs are not in the repository.** Their figures below are the staged summaries (WLD104, WLD105, WLD120), not re-read.

**Statement IDs** (F = fact, I = inference, G = gap) are local to this file.

---

## Model part 1. Where was every MB at the 22:37 run's steady state in the world?

### Takeaway
At steady state (215–320 s) the phone's 15,102 MB split into about 7.1 GB of pinned GPU memory, about 4.0 GB of zram's compressed store, about 1.0 GB of the game's process actually in RAM, 0.2 GB of the app's other processes, 0.7 GB available and about 2.1 GB that the logs do not name (other apps, Android, the kernel). The game's process holds 7.0 GB of its own data, of which 6.1 GB sits compressed; 1.8 GB of GPU memory is counted by the kernel and by nobody above it.

### Cited Findings

**The table (means over 215–320 s unless a time is given; MB).**

| # | Holder | MB | Label and source |
|---|---|---|---|
| 1 | **GPU memory, pinned (kernel's count, all processes)** | **7,092** | [F7] `launch-trace.txt`, `F7 mem:` lines at 214.9, 245.8, 277.1, 308.4 s: `GPU memory: 7179 / 7089 / 6999 / 7100 MB in all` |
| 1a | of it, what Direct3D reports to the runner ("the card's own in use") | 5,274 | [F7] `guest-stdout.log`, `session watch` minutes 3–5: 5,219, 5,312, 5,290 |
| 1a.1 | streamed textures | 1,160 | [F7] `session watch` minute 4 (22:42:36); range over minutes 3–7: 971–1,160 |
| 1a.2 | texture objects | 836 | [F7] same line; range 802–911 |
| 1a.3 | geometry pieces | 676 | [F7] same line; range 596–676 (700 at minute 2) |
| 1a.4 | title memory copies | 662 | [F7] same line; range 658–679 |
| 1a.5 | alias pool, shared | 327 | [F7] same line; `alias pool: … 327 MB in 1 heap(s) of tiles (the title's pages: 255 MB)` |
| 1a.6 | fed graphics heap | 174 | [F7] same line |
| 1a.7 | bind scratch, tables | 89 | [F7] same line; range 71–120 |
| 1a.8 | free in the layer's heaps on the card | 171 | [F7] same line; range 171–345 (94–245 of it in the streamed textures' heaps) |
| 1a.9 | "on the card in no pool" | 1,214 | [F7] same line; range 1,140–1,371. Split by I2: about 563 the layer's own upload, read-back and staging heaps, about 651 nobody names |
| 1b | GPU memory the kernel counts and Direct3D does not | about 1,820 | [inferred] I3: row 1 less row 1a |
| 2 | **zram's compressed store, in RAM** | **about 3,950** (3,700–4,300) | [inferred] I5. The one direct reading: [F7] `F7 mem kinds` at 152.8 s: `zram: 9,662 MB of pages compressed to 3,936 MB (2.5 to 1), 4,003 MB of RAM in use` |
| 3 | **The game's process, in RAM, not GPU** | **about 990** | [F7] `F7 mem low` lines: `its own` (anonymous) mean 876 MB, `files` median 8 MB; plus `memfd:wine-mapping` 114 MB in RAM (`F7 mem kinds`, 152.8 s) |
| 3a | (the same process's GPU buffers mapped for the CPU, already in row 1) | (about 1,210) | [F7] `F7 mem low`: `shared` mean 1,325 MB, less row 3's memfd; `F7 mem kinds`: `kgsl-3d0 1,163 MB (1,163 in RAM, 0 in swap; 4,104 mappings)` |
| 4 | The app's other processes (the app itself, Wine's helpers), in RAM | about 200 | [F7] `F7 mem:` `game and app: 15 processes, 2321–2572 MB in RAM` less the game's 2,130–2,350 (`F7 mem low`, `the game (main) holds`) |
| 5 | Available (free plus what the kernel can drop at once) | 736 | [F7] `F7 mem low`, mean of 50 lines; file cache inside it 177 MB mean (`a file cache of N MB`) |
| 6 | **Not named by any log: other apps and Android in RAM, the kernel** | **about 2,130** | [inferred] I6: 15,102 less rows 1–5 |
| | Total | 15,102 | [F7] `available N of 15102 MB` |

**What the game's process is made of (RAM and swap together), the one census in the world, at 152.8 s.** [F7] `F7 mem kinds: at 781 MB available`: 2,561 MB in RAM and 5,481 MB in swap, 19,776 mappings. By kind (RAM / swap): unnamed writable 1,168 / 4,594 (4,499 mappings); kgsl-3d0 1,163 / 0 (4,104); scudo primary 69 / 258; scudo secondary 1 / 309 (1,266); memfd:wine-mapping 114 / 54 (1,590); unnamed r-x 21 / 126; unnamed r-- 9 / 134; libvulkan_freedreno.so 5 / 0.

- F1. [F7] The game's own data, in RAM and in swap, stays near 7.0 GB through the world: `its own` + `its own in swap` = 754 + 6,182 (214 s), 210 + 6,775 (342 s), 519 + 6,454 (464 s). `launch-trace.txt`, `F7 mem low`.
- F2. [F7] Swap used held at 9,000–9,950 MB of 20,479 from 152 s to the end (mean 9,358 over 215–320 s); `game and app: … 6464–6548 MB in swap`. `F7 mem low`, `F7 mem:`.
- F3. [F7] zram's own count was read four times: at the start 1,086 MB of pages in 249 MB of RAM; at 67 s 1,025 → 221 (4.6 to 1), 227 MB of RAM; at 119.6 s 2,606 → 734 (3.6 to 1), 750 MB; at 152.8 s 9,662 → 3,936 (2.5 to 1), 4,003 MB. `F7 mem: at start`, `F7 mem kinds` (it fires once each at 4,000, 2,000 and 1,000 MB available: `kit/gamenative/README.md`, 1.4.16).
- F4. [F7] Before the world, GPU memory read `2442 MB in all, 2348 MB the game's and this app's` (60 s) and `3155 / 3067` (90 s). In the world the second figure exceeds the first: `6937 / 7997` (151.7 s) up to `7424 / 8752` (463.6 s). After the kill: `650 MB in all, 273 MB the game's and this app's` (494 s). `F7 mem:`.
- F5. [doc] The app's two GPU figures are `dumpsys gpu --gpumem`'s `Global total` and the sum of the `Proc` lines whose process the app can see. `kit/gamenative/patches/0059-*.patch`, `gpuMem()`.
- F6. [doc] [other] In the kernel driver the global figure adds a buffer's size when it is mapped for the GPU, leaving out imported dma-bufs (counted once elsewhere) and virtual buffer objects; the per-process figure (`pagetable->stats.mapped`) also adds every range a virtual buffer object binds or maps to the zero page (`kgsl_mmu_map_child`, `kgsl_mmu_map_zero_page_to_range`), which the global figure does not. Galaxy S25+ kernel source, `vendor/qcom/opensource/graphics-kernel/kgsl_mmu.c` lines 327–424, `kgsl_device.h` `kgsl_trace_gpu_mem_total`.
- F7. [doc] Turnip makes a sparse resource's address range as a KGSL virtual buffer object and binds real buffers into it (`kgsl_sparse_vma_init`, `KGSL_MEMFLAGS_VBO`, `IOCTL_KGSL_GPUMEM_BIND_RANGES`). Mesa `3ce7068f30`, `src/freedreno/vulkan/tu_knl_kgsl.cc`.
- F8. [F7] This run used sparse resources twice: `alias pool: … 644 members … 1398 MB with memory of its own each, 327 MB in 1 heap(s) of tiles`, and `tiled resources on the host device: … the buffers of streamed geometry too from tier 2 tier=2` with `LARP_WINE_NO_SPARSE=0` in the environment. `guest-stdout.log`, `larp_gpu::poolheap`, `larp_gpu::sparse`; `launch-trace.txt`, `environment:`.
- F9. [doc] "The card's own in use" is `IDXGIAdapter3::QueryVideoMemoryInfo`'s local `CurrentUsage`; "on the card in no pool" is that less the layer's pools and their heaps' free space on the card; the layer's own account calls the rest "the runtime's and the driver's own, DLSS's, the swap chain, pipelines, descriptor and query heaps". A figure that is zero is left out of the line. vodka-legacy v0.8.5 `larp/crates/larp-gpu/src/sessionwatch.rs` `figures()`, `all()`; `hostmem.rs` module comment, `Account::total`; `host.rs` `video_memory_groups`.
- F10. [doc] Turnip reports one memory heap; its usage figure counts `vkAllocateMemory` only (`vk_memory_budget_try_add` in `tu_AllocateMemory`'s path), not the buffers the driver makes for itself (`tu_bo_init_new` with `TU_BO_ALLOC_INTERNAL_RESOURCE`: command streams, shaders' private memory, query and descriptor pools, suballocators). Its budget is usage plus 0.9 × the system's available memory (WLD99). Mesa `3ce7068f30`, `tu_device.cc` lines 2181–2230, 3594, 3758; `tu_shader.cc` line 3182.
- F11. [F7] The budget fits F10 in this run: minute 2 reads `the card's own in use 5444, its budget 6102, … system commit headroom 729`: 5,444 + 0.9 × 729 = 6,100. `session watch` minute 2.
- F12. [F7] The minute lines never show "the PC's shared with the card in use", and show `the layer's in the PC's memory` 541, 553, 563, 630, 692, 636 MB (minutes 2–7). `session watch`.
- F13. [F7] Other processes, in RAM: at Play `gearhead 677, system_server 514, systemui 502, googlequicksearchbox 463, gms 374, smartsuggestions 330, honeyboard 326, launcher 304` (3,490 MB in eight); at 151.8 s the seven heaviest besides the game 800 MB; at 277.4 s 278 MB; at 401.4 s 445 MB. `F7 mem free: at Play`, `F7 mem watch`.

### Inferences
- I1. [inferred] **In a run with sparse resources the app's "the game's and this app's" GPU figure overstates; "in all" is the pinned total.** Rests on F4–F8. The excess (1,060–1,330 MB over "in all", though other processes hold some of "in all") appears only once the world's sparse buffers exist, and the 17:42 run without them read the other way round (8,299 own against 8,529 in all: WLD98). Falsified if a run with `LARP_WINE_NO_SPARSE=1` and the placed alias pool also shows own above all, or if the Fold 7's own kernel package counts differently from the S25+'s.
- I2. [inferred] **About half of "on the card in no pool" is the layer's own upload, read-back and staging memory.** Rests on F9, F10, F12: the phone has one heap, the non-local group reads zero (the figure is absent), so the local usage holds every allocation, the "PC's memory" ones too, and the layer subtracts only its card-side pools. Minute by minute, "no pool" less "the layer's in the PC's memory": 517, 587, 651, 668, 679, 661 MB. That remainder is VKD3D-Proton's and the swap chain's memory, descriptor and query heaps and, if the layer does not tag it, the mesh emulation's scratch (`pool_mb=134` in this run's `mesh emulation runtime buffers ready` line; WLD117 says no pool counts it). Falsified if the runner logs a non-zero non-local usage at debug level (`video memory as the system counts it`).
- I3. [inferred] **About 1.8 GB of pinned GPU memory is outside every count the runner can see.** Rests on F4, F10, F11, I1: 7,092 in all less 5,274. Of it about 94 MB belongs to other processes (60 s: 2,442 − 2,348) and up to 273 MB to the app's own process (the reading after the kill), which leaves about 1,450 MB for buffers Turnip makes for itself in the game's process. The same gap shows in every staged run: 1,623 MB at 17:42 (8,529 − 6,906), 1,428 at 18:57 (8,061 − 6,633), about 1,554 at 19:20 (8,035 − 6,481, read a minute apart), and about 1.2 GB already in the menus of this run (3,067 own at 90 s against 1,844 on the card at 107 s). Falsified by a driver-side count (`TU_DEBUG=bos`, key question 5) that sums to much less.
- I4. [inferred from inferred: I3] **A candidate for part of that 1.45 GB is shaders' private memory.** [doc] Turnip keeps one private-memory buffer per device and layout, sized `num_sp_cores × fibers_per_sp × the largest shader's need rounded up to a power of two`, and when a larger shader arrives it makes a new one while earlier shaders keep the old (`tu_shader.cc` lines 3148–3195). A title with a few huge compute shaders (WLL30: the spiller's shaders) would hold a ladder of such buffers. Falsified by a `pvtmem` line of a few MB in `TU_DEBUG=bos` output. This is a lead, two inferences deep.
- I5. [inferred] **zram held about 3.7–4.3 GB of RAM through the world, about 3.2 GB of it the game's.** Rests on F2, F3 and I7. Swap used (9,358 mean) is within 3 % of the 9,662 MB of pages at the one reading that cost 4,003 MB. Falsified by an `mm_stat` reading in the world far from 4 GB.
- I6. [inferred from inferred: I5] **About 2.1 GB (1.7–2.4) is held outside the app's processes and outside zram, and the logs do not say by what.** At 152.8 s, with zram's own count, the same sum leaves 1,726 MB (15,102 − 6,937 − 4,003 − 1,398 − about 250 − 788). The eight heaviest other processes explain 280–800 MB of it (F13). Falsified, or rather replaced, by `/proc/meminfo` (key question 5).
- I7. [inferred] **The game's own pages compress at about 1.9 to 1 (1.8–2.1), not the 2.5 to 1 of the whole store.** Rests on F3 and F2: before the game the store was 4.6 to 1; of the 9,662 MB at 152.8 s about 5,481 MB was the game's (`F7 mem kinds`) and about 3,780 MB other processes'. If the others' pages kept about 4.4 to 1 (860 MB), the game's 5,481 MB took 3,076 MB: 1.8 to 1. If the others' fell to 3 to 1, the game's is 2.1 to 1. Falsified by a second `mm_stat` reading taken when the game's swap has changed and the others' has not.

### Gaps
- G1. No `/proc/meminfo` line is logged, so row 6 has no kinds (page cache, slab, page tables, kernel stacks, display buffers, reserves).
- G2. zram's own count exists once in the world (152.8 s, while the load was still filling swap); rows 2 and I7 rest on that one reading.
- G3. The split of row 1b between the app's process, other processes and Turnip's own buffers rests on two readings taken outside the world (60 s and 494 s).
- G4. Row 1a's kinds are the runner's; nothing in the logs checks them against the driver.

---

## Model part 2. The same for the 19:20 and 22:03 runs: what did each saver move?

### Takeaway
From 19:20 to 22:37 the card's count fell 1.2 GB (6,481 → about 5,290) and the phone's pinned GPU total about 0.9 GB (8,035 → about 7,100), while the game's process stayed at 8.1–8.5 GB. The tiled alias pool (−767 MB) and the hard stream cap with the three-band drop (−600 to −790 MB) did nearly all of it; reserved geometry gave 70–170 MB; the other savers moved no figure that can be read.

### Cited Findings

| Figure (MB) | 19:20 run, minute 2 | 22:03 run, minute 5 | 22:37 run, minute 5 (range, minutes 3–7) |
|---|---|---|---|
| Savers on | `--card-budget 4500` | + A, B, `--stream-budget 2500` (no cap), runner f7.4 | + C, D, E (`LARP_STREAM_TOTAL_CAP=1`) |
| The card's own in use | 6,481 | 6,022 | 5,290 (5,219–5,515) |
| streamed textures | 1,642 | 1,762 | 971 (971–1,160) |
| alias pool | 1,094 (placed) | 327 (tiled) | 327 |
| geometry | 768 | 768 | 660 (596–676; 700 at minute 2) |
| texture objects | 721 | 817 | 837 (802–911) |
| title memory copies | 650 | 653 | 668 (658–679) |
| fed graphics heap | 174 | 174 | 174 |
| bind | 54 | not staged | 104 (71–120) |
| in no pool | 1,164 | 1,248 | 1,298 (1,140–1,371) |
| free in the layer's heaps | 210 | not staged | 248 (171–345) |
| the process's commit | 6,849 | 7,183 | 7,008 (6,939–7,078) |
| system commit headroom | 664 | 694 | 814 (637–814) |
| GPU memory, the phone's count | 8,035 (121 s) | not staged | 7,131 at 338.8 s (6,937–7,424) |
| the game's process, RAM + swap | 8,074 | not staged | 8,184–8,479 |
| swap out / in, MB/s | (18:57 run: about 400 / 340) | about 350 each way | 304 / 280 (means, 215–320 s) |
| world frame rate | 0.1–0.7 fps | 0.1–0.7 fps | 0.3–1.7 fps per 5 s window, median 0.7 |
| End | kernel's killer; session 207 s, about 75 s into the world | kernel's killer at about 451 s | kernel's killer at 490–494 s, about 340 s into the world |

Sources: 19:20 [F7] WLD104, WLD105; 22:03 [F7] WLD120; 22:37 [F7] `guest-stdout.log` `session watch` minutes 3–7 and `card memory summary`, `launch-trace.txt` `F7 mem:` and `F7 mem low`.

- F14. [F7] B, the tiled alias pool: 1,094 → 327 MB, and it held in a second run with no error (`alias pool: the tiled layout is allowed under Wine`; `644 members of 644 with pages under them`). WLD108, WLD120; `guest-stdout.log` `larp_gpu::poolheap`.
- F15. [F7] E, the hard cap: `streamed memory: opted into the total pool cap and pause loans (LARP_STREAM_TOTAL_CAP=1) native_mb=3977 cap_mb=2500`; the title's streaming pool then read `pool_mb=2691 budget_mb=2692` falling to `pool_mb=2472 pool_budget_mb=2500`, with hand-outs refused 2,507 to 14,625 times a sample and `no_room=46`; the pressure went 1, 2, 3, 4 between 22:40:28 and 22:41:11 and `the top streaming pressure takes 3 bands off every streamed texture`. Streamed textures on the card: 1,554 at minute 2, then 971–1,160. `guest-stdout.log`, `larp_gpu::pager`, `larp_gpu::cardmem`.
- F16. [F7] C, reserved geometry (`LARP_WINE_NO_SPARSE=0`): 768 → 596–700 MB. `session watch`; `environment:`.
- F17. [F7] D, `LARP_MESH_EMU_MB=4`: the log reads `mesh emulation runtime buffers ready output_mb=4 … ring=32 pool_mb=134`. [doc] The default is 32 slots of 8 MiB, about 262 MB (WLD117).
- F18. [F7] A: `perf: bounded upload heap reserve (LARP_UPLOAD_HEAP_RETAIN) on=false`; `up to 64 MB of returned arena pages stay committed`. `guest-stdout.log`.
- F19. [F7] The fixed budget alone (18:57 → 19:20) moved streamed textures 1,769 → 1,642 and the card 6,633 → 6,481. WLD103, WLD104.
- F20. [F7] In this run the summary line reads `card_mb=5200 budget_mb=4500 … over_budget_mb=700 … level=4 … card_limit=4`: the card stays 700–1,000 MB over the fixed budget with the pressure at its top. `card memory summary`, 22:42:13.

### Inferences
- I8. [inferred] **Each MB the savers took off the card came off the phone's pinned total.** Rests on the table: card −1,191, phone −900 to −1,040. The two are read at different seconds and from different runs, so the match is within about 0.2 GB. Falsified if a run with the same card count shows the old 8.0 GB.
- I9. [inferred] **A, D, texture detail 2 and `--stream-budget` without the cap moved nothing that the staged figures show.** A and D act inside "in no pool", which rose 84 and then 50 MB between the runs, so their saving (up to about 128 MB for D by F17) is masked by other growth, not disproved. Texture detail was already "2 levels down" in the 17:42 run's settings (WLD101), so no run compares it. `--stream-budget 2500` alone left streamed textures at 1,762 (WLD120). Falsified for D by a run that differs only in `LARP_MESH_EMU_MB`.
- I10. [inferred] **No saver so far touched the process side.** The commit moved 6,849 → 7,183 → 6,939–7,078 and the process 8,074 → 8,184–8,479 MB. The hard cap bounds the title's streaming pool at 2,500 MB (F15), yet the commit fell only 105–244 MB against the 22:03 run, so that pool was most likely not far above 2.7 GB before. Falsified by the 22:03 run's own `pool_mb` lines, which are not in the repository.
- I11. [inferred] **A lower `--card-budget` would change nothing now.** Rests on F20 and WLD100: the budget only raises the streaming pressure, which is at its top already; everything else is placed past the target. Falsified by a run at 3,000 that shows a lower card count.
- I12. [inferred from inferred: I8] **The 1 GB bought time, not play**: about 75 s in the world became about 340 s, at 0.7 fps instead of 0.1–0.7. See part 3 for why a slower death is what the arithmetic gives.

### Gaps
- G5. The 22:03 run's phone-side figures (GPU in all, the `F7 mem kinds` lines, zram) were not staged and its export is not in the repository; its column is the runner's figures only.
- G6. The three runs differ in thermal state (the 22:03 run started at status 4 and plugged in: WLD120) and in the minute each figure was read; no pair is a clean A/B.

---

## Model part 3. The gap: how many MB must come off, and from which side?

### Takeaway
The phone has room for about 0.9 GB of the game's 7.0 GB of process data in RAM; the rest lives compressed and is read back at about 280 MB/s. Every MB of RAM freed anywhere lets about 2.1 MB more of that data stay resident. Keeping all of it resident needs about 2.9 GB of RAM back (2.7–3.4); how much less is enough depends on a hot-set size nobody has measured, and the pinned GPU total grows about 0.5 GB in five minutes, which eats the margin.

### Cited Findings
- F21. [F7] In the world the phone swapped out 304 and in 280 MB/s (means, 215–320 s), re-read 111 MB/s of file pages against a file cache of 110–310 MB, and counted 1,000–2,000 waits a second for the kernel to free memory. Over the session: `swapped out 112248 MB, read back 93451 MB; read back from files 41706 MB`. `F7 mem low`, `F7 mem end`.
- F22. [F7] The game read 9,259 MB from storage in the whole session (`ai-summary.md`, the process table), so the 41.7 GB of file pages read back are pages re-read after the kernel dropped them, not game data.
- F23. [F7] A natural experiment: from about 322 s to 356 s one frame waited for pipelines (`hitch: … dt_ms=33879.4 … thin_wait_ms=31716.4 … pso_wait_ms=63206.9`; `stall: no frame begun for 20 s`). In those seconds swap traffic fell to 31 MB/s out and 17 in (means of 14 lines, 330–358 s), the game's own RAM fell to 210–295 MB with 6,691–6,775 MB of its own in swap, and available rose only to 937 MB (peak 1,070). `guest-stdout.log` `larp_gpu::host`, `larp_gpu::stall`; `F7 mem low`.
- F24. [F7] The pinned total crept up through the world: `in all` 6,937 (151.7 s) → 7,424 (463.6 s), 1.56 MB/s. The runner's count rose 5,219 → 5,515 from minute 3 to 7: in no pool +157, texture objects +109, bind +49, streamed +45, copies +21, geometry −60. The floor of available fell 646 → 626 → 615 → 601 MB. `F7 mem:`, `session watch`, `F7 mem low` (`lowest so far`).
- F25. [doc] [other] GPU memory on this kernel family is allocated and zeroed at the call and unevictable; reclaim takes at most 7,680 pages (30 MB) from a process whose state user space has set to background (`kgsl_reclaim_max_page_limit = 7680`; the `state` attribute takes `foreground` or `background`). WLD114; Galaxy S25+ kernel source `kgsl_reclaim.c` lines 28, 321–360.

### Inferences
- I13. [inferred] **The balance.** With G = pinned GPU memory, P = the game's own data (6,971 MB: F1), W = the part of P in RAM, r = the game's compression ratio (1.9: I7), and everything else held fixed, RAM for the game's data is R = W + (P − W)/r. From the table: W = 876, compressed part 6,095/1.9 = 3,208, so R = 4,084 MB. Solving for W: **W = (R − P/r) / (1 − 1/r)**, and 1/(1 − 1/1.9) = 2.11. Rests on rows 1–6 and I7. Falsified if a run with less GPU memory and the same P does not show roughly twice that many more MB of `its own` in RAM.
- I14. [inferred from inferred: I13] **Exchange rates.** One MB of pinned GPU memory removed returns one MB of RAM and so lets 2.1 MB more of the game's data stay resident. One MB of the game's process data removed returns 0.53 MB of RAM if it was compressed (1/1.9), one MB if it was resident. One MB of another app's swapped data removed returns about 0.23–0.33 MB (4.4 to 3 to 1).
- I15. [inferred from inferred: I13] **The gap, for a hot set of H MB that must stay resident:** RAM to free = (H − 876) × 0.474.

| If the game must keep resident | RAM to free | As GPU memory | As compressed process data |
|---|---|---|---|
| 2,000 MB | 530 MB | 530 MB | 1,010 MB |
| 3,000 MB | 1,010 MB | 1,010 MB | 1,910 MB |
| 4,000 MB | 1,480 MB | 1,480 MB | 2,800 MB |
| 5,000 MB | 1,950 MB | 1,950 MB | 3,700 MB |
| all 6,971 MB | 2,890 MB (2,710 at 1.8 to 1; 3,440 at 2.3 to 1) | 2,890 MB | removing process data lowers H as well; not comparable |

The last row agrees with WLL36's "about 3 GB short", reached another way. Add about 0.1 GB of RAM for every minute the run should last while F24's creep goes on.

- I16. [inferred] **The hot set is at least about 1.3 GB and, while the world loads, most of the 7 GB.** Rests on F21 and the frame lines: with 876 MB resident each frame still swapped in a median 423 MB (280 MB/s × the frame's length) and 93 GB came back in about 340 s, thirteen times the game's whole swapped set, so the average swapped page was re-read about every 25 s. Whether the set shrinks once the load is over is not known: no run has got there. Falsified by a referenced-pages reading (key question 5) that shows a small stable set.
- I17. [inferred from inferred: I13, I8] **The earlier runs fit the same balance.** At 19:20 the pinned total was about 0.9 GB higher; then R = 4,084 − 945 = 3,139 MB, less than the 3,669 MB the process's data costs fully compressed, so W comes out negative: not even an all-compressed game fits, and the kernel killed within about 75 s of the world. At 22:37 W is 0.9 GB: the game fits compressed with a little resident, and lives for minutes at under 1 fps.
- I18. [inferred from inferred: I13] **The creep can account for the kill at 490 s.** With G at 7,424 the balance gives W = (3,750 − 3,669)/0.474 ≈ 170–350 MB (the range from what else moved), close to the point where nothing can stay resident. The measured `its own` did not fall that far (519–880 MB at 460–490 s), so the balance is good to about ±0.4 GB and this is a fit, not a proof. Falsified by the kernel's own report of the kill.

### Gaps
- G7. H, the hot set, is unmeasured; it decides whether 0.5 GB or 2.9 GB is the target.
- G8. Whether F24's creep is a leak, the load still running, or the runner's retirement queue (`retirement queue objects` 75 → 2,114 → 117) is not known.
- G9. The balance holds "everything else" fixed; F23's lull shows other processes taking memory back when the game idles (I6's range).

---

## Model part 4. What are the unnamed things?

### Takeaway
"Unnamed writable memory" is the Windows side's private memory: about 2.5–2.7 GB of it the title's streaming pool, the other 3 GB not split by any log. "In no pool" is half the layer's own upload and read-back heaps, half VKD3D-Proton's and the swap chain's. "Texture objects" are the title's render targets and other textures it makes as objects; "title memory copies" are second copies of the title's buffers for the GPU. The 1,163 MB of kgsl in the process is the part of GPU memory the CPU has mapped and touched, not extra memory. The 83,571 pipeline cache entries are records, not compiled pipelines.

### Cited Findings
- F26. [F7] Unnamed writable memory: 5,763 MB in 4,499 mappings, 1,168 in RAM and 4,594 in swap (152.8 s); the census of mappings at 294 s counts `no name rw-p 5,156 (43,858 MB; 484 of 64 KiB; 352 smaller)`. `F7 mem kinds`, `F7 mem maps`.
- F27. [doc] Under F7 Wine a Windows program's private memory (`VirtualAlloc`) is anonymous private memory with no name (WLD113). The title's streaming pool is such memory: the pager's arena is "ordinary title memory", committed where the title's pager would have mapped pool pages, and "nothing of the arena is on the card" (`pager.rs` module comment, lines 1–30, 105–114; WLD100).
- F28. [F7] The streaming pool in use: `pool_mb=2691` (22:40:28), 2,655 (22:41:11), `pool_mb=2472 pool_budget_mb=2500` (22:42:13). `streaming pressure`, `card memory summary`.
- F29. [doc] When a loaded texture has gone to the card the runner gives its pages' content back and keeps the range committed (`DiscardVirtualMemory`, else `MEM_RESET`), which Wine turns into `madvise(MADV_DONTNEED)` (`streamed.rs` `give_up`, lines 147–176; Proton's `dlls/ntdll/unix/virtual.c` line 5504).
- F30. [F7] Other named process holdings: `shader cache entries 19098, shader cache containers 188` MB; `shed DXIL blobs after warmup … freed_mb=211.0` and 52.7 at the start; scudo (Android's allocator, so the driver's and wrapper's native heap) 637 MB, 567 of it in swap; `memfd:wine-mapping` 169 MB touched of 1,673 MB mapped; `title memory … views=2060 mb=1681` at the end. `session watch`, `larp_gpu::pipeline`, `F7 mem kinds`, `F7 mem maps`, `larp_hle::modules::xmem`.
- F31. [doc] Pools as the runner defines them (`hostmem.rs` `enum Pool`): **texture objects** = "the title's texture objects (its render targets and the other textures it makes as objects), their depth twins and the buffers copies between twins and aliased textures go through"; **title memory copies** = "host copies of title memory (`crate::shadow`): buffers on the card, windows mapped on the card or in the PC's memory, buffer objects' copies, the hashes of copies' pieces on the card"; **geometry pieces** = "the buffers streamed geometry is cut from"; **fed graphics heap** = "the title's graphics heap fed on the card"; **bind** = lists' scratch, constants, indirect arguments, tables.
- F32. [F7] Texture objects were 198 MB in the menus (minute 1) and 788–911 MB in the world, rising 14–43 MB a minute; title memory copies 1 MB in the menus, 652–679 MB in the world. The picture was rendered at 640×368 (`a stand-in for the indirect light role=Resolve size=[640, 368]`). `session watch`, `larp_gpu::ambient`.
- F33. [F7] kgsl-3d0 in the game's process: 604 MB in 2,054 mappings (67 s), 960 in 3,599 (119.6 s), 1,163 in 4,104 (152.8 s), all in RAM, none in swap; by 294 s 10,009 mappings of 1,690 MB, 6,529 of them under 64 KiB. `F7 mem kinds`, `F7 mem maps`.
- F34. [doc] `pipeline cache entries` is the length of the runner's map from a pipeline's key to its `Pending` record (shader references, a state reference, a text key, a few counters), one per pipeline the title created; `cache-only pipelines` counts those nothing else holds (`pipeline/make.rs` `cache_counts`, `struct Pending`).
- F35. [F7] 63,761 entries in the menus, 83,542–83,571 in the world, against `pipelines=4290 made=43 loaded=4247` host pipelines that exist. `session watch`, `card memory summary`.

### Inferences
- I19. [inferred] **Of the 5.76 GB of unnamed writable memory about 2.5–2.7 GB is the title's streaming pool; the rest, about 3 GB, is the title's other heaps, the runner's own heap (shader containers 188 MB, the pipeline records, copies' bookkeeping), FEX's translated code and tables, and Wine's.** Rests on F26–F28, F30. The 148 MB of unnamed r-x is most likely translated or image code. Falsified if the arena is backed by named or shared memory, which a census by address range would show.
- I20. [inferred from inferred: I19] **The streaming pool is held twice only in part.** Textures' pages are given back once on the card (F29), so the pool's 2.5 GB in the process should be mostly what is not a loaded texture: geometry and other streamed data, whose GPU copies are the geometry pieces (596–700 MB) and part of the copies. If the give-back failed under F7 Wine, up to the textures' share would be dead weight in swap. Falsified either way by the runner's debug frame line `loaded textures' pages given up to the system` (it names discarded, reset and refused bytes; not in this log at the default level).
- I21. [inferred] **"On the card in no pool"** is I2's split: 541–692 MB the layer's own heaps in what Direct3D calls the PC's memory, 517–679 MB VKD3D-Proton's, the swap chain's and untagged scratch. On a phone both halves are pinned GPU memory like any other.
- I22. [inferred] **Texture objects at 0.8–0.9 GB are not explained by a 640×368 picture.** Rests on F31, F32: a few dozen targets at that size are tens of MB. The pool must hold targets at the console's own sizes (shadow maps, volumes, cube maps, history buffers) or many of them; which, no log says. Falsified by a list of the largest objects.
- I23. [inferred] **The 1,163 MB of kgsl in the process is a view, not a holding.** Rests on F33, F4: a GPU buffer appears in the process only when the CPU maps it, and counts as in RAM only for pages touched through that mapping; textures and render targets are never mapped. What is mapped is the layer's upload and read-back heaps (541–692 MB), copies' mapped windows, and the driver's own command streams, descriptors and shader buffers. So 1.2 GB of the card's 7.1 GB is CPU-visible and the other 5.9 GB is not; adding the two would count 1.2 GB twice. The small mappings (6,529 under 64 KiB) are a mapping-count cost: 10,009 of the process's 28,380 mappings at 294 s.
- I24. [inferred] **The 83,571 pipeline cache entries hold tens of MB to about 0.2 GB, in the runner's heap (unnamed writable memory), not on the card.** Rests on F34, F35: a record is a small struct plus a text key; at 0.5–2 KB each that is 40–170 MB. The key's length is not measured. The memory that pipelines really cost is the 4,290 compiled ones: in the driver's native heap (scudo, 637 MB) and in Turnip's own GPU buffers (I3). Falsified by a heap profile.

### Gaps
- G10. The 3 GB of unnamed writable memory beyond the streaming pool has no split.
- G11. No log lists what the texture objects or the title memory copies are, by size.
- G12. Whether the streaming pool was larger before the cap (the 22:03 and 19:20 runs' `pool_mb`) is not staged.

---

## Model part 5. Every lever, ranked by MB per unit of work

### Takeaway
The cheapest large steps are measurements that name 1.8 GB of uncounted GPU memory and 3 GB of unnamed process memory; the largest known saving is single copy (about 1.5 GB on the card, three layers, one unbuilt); RAM Plus is the only lever that could move GB with no code, and its outcome is unknown. Nothing on the list is measured except what part 2 already banked.

### Cited Findings
- F36. [F7] The single-copy targets in this run: title memory copies 658–679, geometry pieces 596–700, fed graphics heap 174: 1,430–1,550 MB. `session watch`.
- F37. [doc] Built and not run: Turnip F7host1 (host-memory import), VKD3D-Proton build 5, the probe version 3; the runner's third layer is not built (`HANDOFF.md`, WLD118, WLL39). [F7] This run's VKD3D line reads `build 3.2-f7host5 … host memory import not offered by the driver` (`wine-console.log`), as expected on the F7spill1 driver; the probe has not run.
- F38. [doc] [other] RAM Plus on this kernel family is zram write-back to storage, asked for per process by Samsung's user space; the shell cannot ask for it (WLD115, WLD116).
- F39. [F7] Game mode stopped 203 apps and kept twelve; Android Auto held 677 MB and the Google app 463 MB in RAM at Play; YouTube Music started again five times in the session (`F7 game mode: 1 apps had started again and were stopped`). `launch-trace.txt`.
- F40. [doc] `TU_DEBUG=bos` exists in the phone's Turnip: it keeps each of the driver's buffers by name and logs counts and sizes per name with `mesa_logi` (Mesa `3ce7068f30`, `tu_util.cc` line 42, `tu_device.cc` lines 4564–4665, called from `tu_queue.cc` line 574).

### Inferences

Ranked; "returns" uses I14's rates; none is measured unless it says so.

| Rank | Lever | RAM it could return | Work | Rests on | Falsified by |
|---|---|---|---|---|---|
| 1 | **Name the 1.8 GB of GPU memory outside the count**: `TU_DEBUG=bos` in the game's Environment, and the app logging `dumpsys gpu --gpumem` per process (game, app, others) | none by itself; it decides whether 0.3–1.4 GB is a driver fix | one variable (if GameNative's TU_DEBUG handling lets it through and the app captures the driver's log); a few lines in the app | I3, I4, F40 | the output summing to under about 0.3 GB |
| 2 | **RAM Plus at its largest, as an A/B** (WLO30) | up to the cold part of zram's 4 GB, if Samsung writes a foreground game's pages back; each GB returned lets 2.1 GB stay resident | a setting and a restart | F38, row 2, I14 | swap total grows and the kill comes at the same point |
| 3 | **Single copy** (the probe first, then the runner's third layer) | 1,430–1,550 MB of pinned memory | the probe: one run; the runner layer: large | F36, F37, WLL39 | the probe not reporting `works`; write-watch or decommit conflicts on imported ranges |
| 4 | **Split the 3 GB of unnamed process memory and measure the hot set** (key question 5, measurement 3) | none by itself; it sets part 3's target between 0.5 and 2.9 GB | an app patch | I15, I16, I19 | — |
| 5 | **Texture objects**: list the largest, then cut what is at console size | a share of 800–910 MB | a runner log line, then unknown | I22 | the list showing only small or necessary targets |
| 6 | **The layer's upload, read-back and staging heaps** (541–692 MB of "no pool") | a share of 0.5–0.7 GB | reading `heaps.rs` and the upload path for what is kept between frames; switches exist for some (`LARP_UPLOAD_HEAP_RETAIN=0` is already on) | I2, F12, F18 | the heaps being in use every frame |
| 7 | **Stop the creep** (+0.5 GB in five minutes) | 0.1 GB a minute of play | find what grows: "no pool" +157, texture objects +109, bind +49 | F24 | the growth levelling off once the load ends |
| 8 | **Close the kept apps before play** (Android Auto, the Google app; keep YouTube Music from restarting) | about 0.35–0.55 GB | the owner's taps, or the app's keep-list | F39, I14, F13 | `F7 mem watch` showing them already at tens of MB in the thrash (it does at 277 s: their RAM is gone, their compressed pages remain) |
| 9 | **A lower stream cap** (`--stream-budget 2000`) | about 0.25 GB per 500 MB of pool, plus streamed textures on the card | one argument | F15, I14 | stalled loads: hand-outs are already refused thousands of times a sample |
| 10 | **The driver's native heap** (scudo 637 MB, 567 in swap) | at most about 0.3 GB | a driver change | F30, I14 | — |
| — | A lower `--card-budget` | nothing | — | I11 | — |
| — | Savers A–E again | already banked (part 2) | — | — | — |

- I25. [inferred from inferred: I15, I16] **No single lever on the list reaches the all-resident gap of 2.9 GB; single copy plus one more GB-sized step does.** If the hot set after the load is nearer 3 GB than 7, single copy alone (1.5 GB against the 1.0 GB needed) would do it, with the creep (rank 7) deciding how long.

### Gaps
- G13. Every "returns" figure is arithmetic on one run; none has been tried.
- G14. Whether GameNative's launch passes a typed `TU_DEBUG` value through to the driver, and where `mesa_logi` output lands for a Wine process on Android, were not checked here (the chain notes the pick-list cannot hold `nocb`: D17.44).

---

## Key question 1. What exactly ended each run, what ran out first, and why did the kernel kill with 10 GB of swap free?

### Takeaway
RAM ran out, not swap, commit, kernel address space or mappings. Swap "free" on this phone is address space in zram, and filling it costs RAM: the 10.7 GB still free would have needed about 4.4 GB of RAM that did not exist. Android's killer watches swap-free and other signals this state does not raise, so the kernel's own killer acted when it could free nothing more.

### Cited Findings
- F41. [F7] 22:37 run: `F7 mem end: the kernel's own out-of-memory kills during the session: 1`; `process exited: status=137`; the last `F7 mem low` line at 490.2 s reads available 716 MB, swap used 9,757 of 20,479, 34,115 mappings of 65,530; the next `F7 mem:` line at 494.2 s reads available 3,981 MB and 14 processes; `session end: processes_exited` at 494.8 s. `launch-trace.txt`.
- F42. [F7] The memory brake (pause under 600 MB available) never acted: the only brake line is `armed`; the lowest available was 601 MB. `launch-trace.txt`.
- F43. [F7] The runner's commit figures are Wine's, set by the app: `WINE_F7_MAX_SWAP_MB=0 … none of the phone's swap is counted as page file`; the process's start event reads `commit_limit_mb 15102`, `swap_cap_mb 0`. So "system commit headroom 637–814 MB" is the phone's available memory under another name, not a kernel limit. `launch-trace.txt`; `session-events.jsonl`, `process.memory`.
- F44. [F7] The 182 `F7 map:` failures are in a process of 310–313 mappings asking for 8–32 MB near the top of the address space, the same count as in the 17:42 and 19:20 runs (WLD101, WLD105): a helper's start-up probe, not the game. `wine-console.log`; `ai-summary.md`.
- F45. [F7] Earlier ends: 17:42 run, Android ended the app (`LOW MEMORY`) at 3,672 s after seven minutes of thrashing (WLD98); 18:57, the kernel's killer at 197 s (WLD103); 19:20, the kernel's killer, session 207 s (WLD105); 22:03, the kernel's killer at about 451 s, status 137 (WLD120).
- F46. [doc] Android's killer acts on page-cache thrashing, the min watermark, a full memory stall and swap under 10 % free (WLD116). [F7] Its settings on this phone were logged (`F7 mem killer: Android's settings: … ro.slmk.psi_critical=120, ro.slmk.psi_medium=70 …`).

### Inferences
- I26. [inferred] **The first thing to run out is RAM for what cannot be reclaimed.** Pinned GPU memory (7.1–7.4 GB) and zram's store (about 4 GB) cannot be swapped; with the 2.1 GB of row 6 that is 13.2–13.9 GB of 15.1 before the game's process has one page in RAM. Rests on part 1. Falsified by a kernel report naming another cause (a failed high-order or kernel-only allocation).
- I27. [inferred from inferred: I7] **Why 10.7 GB of swap stayed free:** swapping a page out frees one page and takes 1/1.9 of a page for its compressed copy (0.47 of a page net for the game's data). To fill the remaining slots at the store's 2.45 to 1 would take another 4.4 GB of RAM. The free figure is the store's address space, which was sized at 20,479 MB regardless of RAM.
- I28. [inferred] **Why the kernel and not Android:** swap was 52 % free, far from the 10 % mark, and the game was the foreground app's child. The file-thrash signal did fire by the app's own reading (`4887% of a file cache … Android's killer calls that thrashing`), yet no Android kill of the game is recorded in four of the five runs. Why Samsung's killer held back is not shown by any log. Falsified by a `lowmemorykiller` line for the game's pid.
- I29. [inferred from inferred: I18] **What tipped it at 490 s** is most likely the creep of pinned memory (F24) against a margin of a few hundred MB.

### Gaps
- G15. The kernel's own report of the kill (which allocation failed, the memory dump it prints) is not in the export; the shell may not be able to read the kernel log on this firmware.
- G16. Whether Android's killer ended anything else in the session (it ended the app's process after the 22:03 run by the `last exits` line) is not broken out.

---

## Key question 2. Which savers moved which figure, and which did nothing?

### Takeaway
See model part 2. Moved: the tiled alias pool (−767 MB), the hard stream cap with three bands at top pressure (−600 to −790 MB of streamed textures), reserved geometry (−70 to −170 MB), the fixed budget (−130 MB of streamed textures). Not visible: upload-heap retention off, the smaller arena keep, the smaller mesh scratch, texture detail 2, `--stream-budget` without the cap. The process side did not move at all.

### Cited Findings
- F14–F20 and the table in part 2.

### Inferences
- I8–I12.

### Gaps
- G5, G6.

---

## Key question 3. How much RAM do things outside the game hold during the run, and how much is recoverable?

### Takeaway
Before the game the phone had 9.5 GB available, so 5.6 GB was held outside it. In the thrash the kernel had already squeezed that to about 2.1 GB of RAM plus about 0.7–1.0 GB of zram for the other apps' swapped pages. Perhaps 0.35–0.55 GB more is recoverable by ending the kept apps; the rest is Android's core and the kernel.

### Cited Findings
- F47. [F7] `F7 mem: at start: available 8727 of 15102 MB, swap used 1089`; `F7 mem free: at Play: available RAM 8787 -> 9533 MB (+746); … 24 apps stopped`. `launch-trace.txt`.
- F48. [F7] The app's own process: 409 MB (RAM and swap) at the start, 278–433 MB during the run; Wine's helpers 45–65 MB each. `F7 mem:`.
- F49. [F7] Other processes' swap: swap used less the app family's: 9,254 − 6,509 = 2,745 MB (214.9 s); at 152.8 s about 3,780 MB (9,662 less the game's 5,481 and about 400 of the family's). They held 1,089 MB before the game. `F7 mem:`, `F7 mem kinds`.
- F13 (other processes in RAM: 3,490 MB in the eight heaviest at Play; 278–800 MB in the thrash).

### Inferences
- I30. [inferred] **Outside the game during the thrash: about 2.1 GB in RAM (row 6) and about 0.7–1.0 GB of zram for 2.7–3.8 GB of swapped pages**, against 5.6 GB before. The kernel moved about 2 GB of other apps' memory into zram during the run. Rests on F47, F49, I6.
- I31. [inferred from inferred: I30] **Recoverable: about 0.35–0.55 GB.** Ending Android Auto, the Google app, Smart suggestions and Maps for good would free their compressed pages (about 1.5–1.7 GB at 3–4.4 to 1). system_server, System UI, Play services, the launcher and the keyboard come back or are needed. Falsified by `/proc/meminfo` showing row 6 to be mostly droppable cache.

### Gaps
- G1 (no kinds for row 6). The other apps' swap per process is not logged.

---

## Key question 4. Does frame time follow memory traffic? CPU-bound, GPU-bound or paging-bound?

### Takeaway
Paging-bound, with the GPU as a second limit behind it. The frame rate fell from 30 to under 1 fps in the seconds swap-ins began, each world frame pulls about 420 MB back from swap, the CPU is half to three-quarters idle, and the runner's wait for the GPU is a small share of the frame. Inside the thrash the 5-second windows do not track traffic, because traffic is saturated near 300 MB/s whatever the frame rate.

### Cited Findings
- F50. [F7] Menus: 30.0 fps with 4–11 draws a frame until 146 s, while the phone already swapped out 230–290 MB/s (126–146 s) with under 30 MB/s coming back. The first world frames at 153 s: 0.4 fps, 6,220 draws, swap-ins rising to 200–400 MB/s by 157 s. `guest-stdout.log`, `larp_gpu::host` frame lines; `F7 mem low`.
- F51. [F7] In the world, 48 five-second windows (stalls left out): median 0.7 fps (0.3–1.7), 374–6,220 draws a frame; swap in 292 and out 327 MB/s (means); per frame a median 423 MB swapped in and 560 MB with file pages. Correlation of ms per frame with swap-in rate +0.13, with swap-out +0.24, with draws +0.19, with the GPU wait −0.47. Computed here from the frame lines and `F7 mem low`.
- F52. [F7] The runner's per-frame split over 223 slow frames in the world (342.6 s): waiting for the GPU 10.9 % (8.6 % without one 8.8 s wait), preparing 13 %, translating recorded lists 27 %, waits for pipelines 25 %, with the note in the source that these samples overlap and cannot be summed. Frames with a GPU wait (85 of 223) waited a median 354 ms and were the faster ones (median 843 ms against 1,443 ms). `guest-stdout.log`, `hitch:` lines; [doc] `vodka-port/upstream-061-05.patch` (the hitch slots).
- F53. [F7] The minute lines: `in the world 0.7 fps with 22.3 ms a frame waiting for the GPU` (minute 2), 0.5 / 3.1, 0.9 / 74.7, 0.8 / 94.8, 1.0 / 723.0 (the minute with the 8.8 s wait), 0.6 / 36.3. `session watch`.
- F54. [F7] The app's 30-second lines in the world: `cpu 52%` and `42%` at 152 and 183 s, then `cpu 25–36%` from 215 s; `gpu 99%` (once 85 and 88) in the windows where it counted frames and `gpu 0%` where it counted none; thermal status 2 rising to 3 by 215 s; 3.5–5.9 W from 183 s. At 60–120 s: `cpu 59–79%`, cpuT 75–82. `F7 perf`.
- F23 (the lull: no frames, no traffic).

### Inferences
- I32. [inferred] **The game is paging-bound at 0.5–1.0 fps.** Rests on F50–F54 and F21: the collapse coincides with swap-ins, not with swap-outs (the menus held 30 fps while 250 MB/s went out); the CPU has idle cores; the kernel counts 1,000–2,000 direct-reclaim waits a second; 423 MB a frame is about 108,000 page faults, and at 5–10 µs each (decompression plus the fault) that alone is 0.5–1.1 s, the frame time seen. Falsified by a run with the same draws and no swap-ins that is no faster.
- I33. [inferred] **Not CPU-bound**: a quarter to a half of eight cores is used (25–36 % from 215 s), and part of that is compression. Falsified by a per-thread reading that shows one of the title's threads at 100 % of a core throughout.
- I34. [inferred] **The GPU is a floor somewhere near 1.2–3 fps in this state, not the cause.** Rests on F52, F53: when a frame does reach the GPU it waits 0.17–0.65 s, at thermal status 3, 640×368, 900–4,800 draws with emulated mesh shaders. The GPU's clock under status 3 is not logged (the chain: adb cannot read it, C11.5). The `gpu 99%` reading alternates with 0 % and is one sample per 30 s. Falsified by a cool, unthrashed minute in the world.
- I35. [inferred from inferred: I32] **Within the thrash, frame time does not follow traffic** (F51's weak correlations): the swap device is saturated and the frame rate is set by how many of a frame's pages happen to be resident. The two long stalls (33.9 s and 9.3 s) came with traffic near zero: one waited for pipelines, one for the GPU.
- I36. [inferred] **The thrash heats the phone**: thermal status went 0 (pre-start) → 1 (60 s) → 2 (90 s) → 3 (215 s) in one run at 5–9 W, so a cure for paging also removes a throttle.

### Gaps
- G17. No minute of the world without paging exists on this phone, so the frame rate the GPU and CPU would allow is unknown (the 19:20 run's one second at 3.9 fps with 522 draws is the only hint: WLD105).
- G18. `workingset_refault_anon` is collected by the app and not printed; the GPU's clock is not logged.

---

## Key question 5. Which three measurements would remove the largest unknowns?

### Takeaway
(1) The kernel's own memory sheet and zram's count on every 30-second line, with GPU memory split by process. (2) The driver's own list of its buffers. (3) A referenced-pages census of the game's process by kind, with the runner's account of title memory beside it.

### Cited Findings
- F55. [doc] The app already reads `/proc/vmstat` (`oom_kill`, `pswpin`, `pswpout`, `workingset_refault_file`, `workingset_refault_anon`, `allocstall*`), `/proc/<pid>/smaps` per kind and `/sys/block/zram0/mm_stat` (through the shell), the last two only at three thresholds. `kit/gamenative/patches/0096-*.patch`, `0101-*.patch`.
- F56. [F7] `/proc/swaps` is not readable by the shell on this firmware (`cat: /proc/swaps: Permission denied`); `mm_stat` is. `F7 mem: at start`.
- F40 (`TU_DEBUG=bos`).

### Inferences

| # | Measurement | Where | Unknown it removes | Size of the unknown |
|---|---|---|---|---|
| 1 | On every `F7 mem:` line: `/proc/meminfo` (MemFree, Cached, SwapCached, Shmem, Unevictable, Slab's two lines, KernelStack, PageTables, and any vendor GPU line), zram's `mm_stat`, and `dumpsys gpu --gpumem` as three figures (the game's pid, the app's, the rest). Once at the end, the kernel's kill report if the shell can read it | the app | Row 6 (about 2.1 GB unnamed); row 2's range (3.7–4.3 GB) and the game's compression ratio over time; I1 and G3 (the split of the 1.8 GB); what the kernel saw at the kill | about 2.1 GB + 0.6 GB of range + the cause of death |
| 2 | Turnip's buffers by name (`TU_DEBUG=bos`, or a line in the F7 Turnip every few hundred submits written where the session folder can pick it up), and VKD3D-Proton's own allocation total | the driver (a variable first, a patch if the output cannot be caught) | I3, I4: the 1.45 GB of driver-made GPU memory; the 0.5–0.7 GB unnamed half of "no pool" | about 2 GB of pinned memory, each MB worth 2.1 MB of resident room |
| 3 | The hot set: clear the game's referenced bits (`/proc/<pid>/clear_refs`, the same user), wait five seconds, read `Referenced` per kind from smaps; once in the menus, every minute in the world. Beside it, from the runner at the default level: the arena's committed MB, title memory by kind, its own heap, and `loaded textures' pages given up` | the app, and a runner log line | H in part 3 (the target is 0.5 or 2.9 GB); the 3 GB split of unnamed writable memory (I19, G10); whether the give-back works under Wine (I20) | the whole range of the gap |

- I37. [inferred] Measurement 1 costs the least and closes the most: every table in this file has a row that is a difference.

### Gaps
- G19. Whether an app can write another of its own processes' `clear_refs` under Android 16's SELinux policy was not checked.
- G20. Whether the shell can read the kernel log's kill report on this firmware was not checked.

---

## Chains of inference, by depth

| Chain | Depth | Steps |
|---|---|---|
| The pinned total is 7.1 GB, not 8.3 | 1 | F4–F8 → I1 |
| 1.8 GB of GPU memory is outside every count | 2 | I1, F10, F11 → I3 |
| part of it may be shaders' private memory | 3 | I3 → I4 (a lead) |
| The game's data compresses at 1.9 to 1 | 1 | F2, F3 → I7 |
| zram holds about 4 GB | 2 | I7, F2, F3 → I5 |
| 2.1 GB is unnamed | 3 | I5 → I6 |
| One MB of RAM buys 2.1 MB resident | 2 | I7, part 1 → I13 → I14 |
| The gap is 0.5–2.9 GB by hot set | 3 | I13 → I15, with I16 |
| The 19:20 run could not fit even compressed | 3 | I13, I8 → I17 |
| The creep explains the kill at 490 s | 3 | I13, F24 → I18 → I29 |
| Paging-bound | 1 | F21, F23, F50–F54 → I32 |
| Single copy plus one GB-sized step closes the worst case | 4 | I15, I16 → I25 |
