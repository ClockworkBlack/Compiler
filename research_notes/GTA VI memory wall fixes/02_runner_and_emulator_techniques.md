# Memory-saving techniques in the Vodka / Vodka Legacy runner and in comparable emulators (16 Dec 2026)

How to read this page. Labels: [F7] the owner's Fold 7, from the run log of 16 Dec 2026, 22:37 UTC (a session upload, not in the repository); [doc] read in source code or a project's own documents; [other] a named device that is not the phone; [report] a user's report; [inferred] my reasoning, with what it rests on; [lead] unchecked. "v0.8.5 source" means the tree that the fork's `tools/prepare-vodka070-full.py` builds at fork commit `2a724bb` (tree `42ed93a2`, the same tree our build workflow checks for). That tree has no page of its own on GitHub: the links below go to the nearest public page, upstream's `v0.7.0` tag, which the fork's tree extends. Line numbers are from the rebuilt tree. Nothing here was tested on the phone.

Hosts that did not resolve from this session and would have to be allowed in the session's network settings before they can be read: `yuzu-mirror.github.io`, `vita3k.org`, `wccftech.com`. What is said about those projects below comes from search summaries only and is marked so.

## What did Vodka Legacy v0.8.6, v0.8.7 and later, and upstream skuza-oss/vodka after 0.7.0, change about memory? Which can be backported to v0.8.5? Is moving our patches to a newer tag the better route?

### Takeaway

Stay on v0.8.5 and pick single changes; do not move to v0.8.8 for memory. The newer versions add many release-sooner paths, but users' own before-and-after figures show the newer base holding about 1.2 GB more on an 8 GB card, and upstream's own 0.7.2 test shows resident memory roughly doubling. Four small items are worth backporting: the pager's release check, the heap pressure policy that looks at RAM and commit as well as the card, the decoded-cache release under pressure, and the buffer-heap size switch.

### Cited Findings

- Version map [doc]: Legacy v0.8.5 = upstream 0.7.0 (13 Dec 2026), v0.8.6 = 0.7.1 (14 Dec), v0.8.7 = 0.7.2 (15 Dec), v0.8.8 = 0.7.6 (16 Dec, fork commit `2739c1f`). Upstream's `v0.7.6` tag is commit `0f331e0` of 16 Dec 2026. [Source](https://github.com/cgz12345/vodka-legacy/blob/v0.8.8/docs/v075-sync.md) [Source](https://github.com/skuza-oss/vodka/blob/v0.7.6/CHANGELOG.md)
- Upstream 0.7.1 (14 Dec 2026) [doc]: reserves early allocations and releases them on demand; counts uncompressed file reads against the streaming limit and reuses bounded scratch memory; "Release idle buffer copies in batches"; adds the troubleshooting switch `LARP_COPY_SLAB=0`; keeps the previous texture when a detail change runs out of GPU memory; resumes pipeline preload when memory recovers. [Source](https://github.com/skuza-oss/vodka/blob/v0.7.6/CHANGELOG.md)
- Upstream 0.7.2 (15 Dec 2026), section "VRAM, memory and streaming" [doc]: checks streamed releases against committed pages (PR #1689); the pager keeps 64 MiB of returned pages on PCs with 16 GiB of RAM or less and trims spare heaps sooner (PR #1675); compaction moves only into fuller heaps; streaming pressure may reach level 4 when card use is over the budget, and eligible spare heaps go after one second idle; a shared constant-buffer pool (`CardConstPool`) "avoids roughly 600 MiB of extra Bind VRAM" with at most 32 MiB spare; three opt-in switches `LARP_ADAPTIVE_MIP_LIMITS=1`, `LARP_UPLOAD_TAILS=1`, `LARP_STRIPED_SWEEP=1`. [Source](https://github.com/skuza-oss/vodka/blob/v0.7.6/CHANGELOG.md)
- Upstream's own 0.7.2 test [other: Ryzen 5 7600 with an RTX 3070 8 GiB, Windows] [doc]: peak card memory 6,880 MiB against 6,889 MiB on 0.7.1, so no card saving; peak resident RAM rose from 10,317 MiB to 21,973 and 18,438 MiB in its two runs. [Source](https://github.com/skuza-oss/vodka/blob/v0.7.6/CHANGELOG.md)
- Upstream 0.7.3 (15 Dec) [doc]: detile scratch arenas of 16 MiB with caps that follow the card and an idle trim; heaps torn down on a release thread with a 256 MiB pending cap; 34 MiB less Bind memory measured. 0.7.4 (15 Dec): the stream pager yields on a refusal, keeps a bounded warm pool and frees outside its lock; the card-memory summary gains `ram_mb`, `committed_mb`, `pc_ram_free_mb`, `pc_commit_free_mb`; `LARP_HEAP_DIRECT=1` covers more paths. 0.7.6 (16 Dec): decoded-cache release under memory pressure (PR #2619); DLSS released under 10 GiB; pressure guards when DXGI reports a zero budget; `LARP_ALLOCATOR_RESETS` (opt-in, for Wine on RADV); the launcher's "VRAM fit" and "Trim to fit". [Source](https://github.com/skuza-oss/vodka/blob/v0.7.6/CHANGELOG.md)
- Switch names in upstream 0.7.6 that the v0.8.5 source lacks [doc, read by listing the environment names in both trees]: `LARP_CARD_HEAP_MB` (`heaps.rs`, a buffer-heap size override), `LARP_COPY_SLAB`, `LARP_UPLOAD_TAILS`, `LARP_SHADOW_PAD_ELIDE` (an empty padded view may use the shared zero buffer), `LARP_TWIN_VERSIONING` (on by default; skips redundant depth-twin copies), `LARP_TWIN_STRIPS`, `LARP_ALIAS_OWN`, `LARP_ALIAS_SHARE_MIN`, `LARP_ALIAS_WHOLE`, `LARP_ADAPTIVE_MIP_LIMITS`, `LARP_ALLOCATOR_RESETS`, `LARP_TEXEVENT_THREADS`. [Source](https://github.com/skuza-oss/vodka/blob/v0.7.6/crates/larp-gpu/src/heaps.rs) [Source](https://github.com/skuza-oss/vodka/tree/v0.7.6/crates/larp-gpu/src)
- Size of the move [doc]: between upstream `v0.7.0` and `v0.7.6` the 16 memory files changed by 8,058 added and 1,631 removed lines (`pager.rs` +1,708, `mips.rs` +1,274, `shadow.rs` +1,034, `texevents.rs` +939, `heapfeed.rs` +893, `heaps.rs` +699, `cardmem.rs` +444), counted with `git diff --stat` on a clone. [Source](https://github.com/skuza-oss/vodka/compare/v0.7.0...v0.7.6)
- The fork's own notes on 0.7.2 [doc, 15 Dec 2026]: it took only selected parts onto its 0.7.1 base (the heap pressure policy now reads RAM and commit headroom; at most one warm upload spare under moderate pressure and none under critical; the pager's 64 MiB default on small-RAM PCs; pressure reclaims returned pages) because "The 0.7.1-to-0.7.2 delta is 266 files" and a trial three-way merge hit 50 conflict files. [Source](https://github.com/cgz12345/vodka-legacy/blob/v0.8.8/docs/v072-memory-stability.md)
- The fork's notes on v0.8.8 [doc, 16 Dec 2026]: synced to upstream 0.7.6; system memory pressure at 80 and 88 % now trims idle upload pools, loose shadow windows, empty host heaps and staging arenas; parts carry "No actual AMD GPU test"; fork issue 6 records a compute regression on an RX 5600 XT from 1.091 ms on v0.8.6 to 16–17 ms on v0.8.7. [Source](https://github.com/cgz12345/vodka-legacy/blob/v0.8.8/docs/v075-sync.md)
- A user's like-for-like figures [report] [other: RTX 5060 8 GB, Ryzen 7 5700X, 32 GB, Windows 11, Series S profile; issue of 15 Dec 2026]: v0.7.0 used 6.2 GB of a 6.9 GB budget; v0.7.5 used 7.4–7.55 GB. By pool: ray tracing 312 to 676–680 MB, "named by no pool" 1.0 to 1.5 GB, Copies 698 to 1,092 MB, Geometry 948 to 1,104 MB, and level 4 pressure with Texture Detail one step down and traffic at 50 %. [Source](https://github.com/skuza-oss/vodka/issues/3157)
- A second report in the same direction [report] [other: RTX 4060 Laptop 8 GB with 16 GB RAM; 15 Dec 2026]: v0.7.0 ran at 18–20 fps; v0.7.1 to v0.7.5 spilled into shared memory and v0.7.3 ran the laptop out of commit. [Source](https://github.com/skuza-oss/vodka/issues/2904)
- Our own baseline [F7]: the 22:37 run on v0.8.5 plus patches 0001–0004 counted 5,200 MB on the card against a 4,500 MB budget at level 4, with Bind at 82 MB. (Source: the run log of 16 Dec 2026, 22:37 UTC, a session upload with no URL.)

### Inferences

- [inferred] A move to v0.8.8 would most likely cost memory on the phone, not save it. Rests on: the RTX 5060 pair (+1.2 to +1.35 GB from 0.7.0 to 0.7.5), the RTX 4060 Laptop report, and upstream's own doubling of resident RAM in 0.7.2. Those are Windows PCs with ray tracing on, so the ray-tracing share (about 370 MB of the rise) would not apply to the phone, where ray tracing is off; the Copies and no-pool rises would.
- [inferred] `CardConstPool` (the 600 MiB Bind saving) has little to give here: our Bind pool is 82–120 MB [F7], so the saving it names belongs to a set-up with far more Bind memory than ours.
- [inferred] Backport candidates, smallest first, each a patch on v0.8.5:
  1. **Buffer-heap size switch** (`LARP_CARD_HEAP_MB`, upstream 0.7.6 `heaps.rs`; in v0.8.5 the constant `SMALL_CARD_HEAP` = 64 MiB). Setting 16–32 MiB cuts the free space inside the layer's heaps, which read 221–320 MB on the card in the run [F7]. Expected saving 100–200 MB. Rests on: free space scales with heap size when heaps are part-filled. Risk: more heaps, more allocation calls; the largest placed buffer is 32 MiB (`MOST`), so the heap may not go under that without also lowering `MOST`.
  2. **Pager release check** (upstream PR #1689, 0.7.2 `pager.rs`): releases checked against committed pages. Saving unknown, a correctness guard for item 5 of the list under the second question.
  3. **Heap pressure policy reading RAM and commit** (the fork's 0.7.2 selection, `heaps.rs`): on a phone the card and the PC are one memory, so a policy that trims spare upload heaps when system memory is short fits better than one that looks at the card alone. Saving: the spares, up to 64 MiB a heap.
  4. **Decoded-cache release under pressure** (upstream PR #2619, 0.7.6 `store.rs`). Saving on the CPU side only; our run logged "decoded zlib working set mb=0" [F7], so most likely nothing to gain now.
  5. **The four telemetry fields** of 0.7.4 (`ram_mb`, `committed_mb`, `pc_ram_free_mb`, `pc_commit_free_mb`) in the card-memory summary: no saving, but every later run would show the CPU side beside the card.
- [inferred] `LARP_TWIN_VERSIONING` saves copies (GPU time), not memory: it skips redundant copies between a depth texture and its twin, and the twin still exists.

### Gaps

- I could not read issue comments (only issue bodies, through GitHub's search interface), so later replies in the issues above are unread.
- No one has published a v0.8.5 against v0.8.8 pair on one device; the 0.7.0 against 0.7.5 pair is upstream's runner, not the Legacy fork.
- Whether the fork's v0.8.8 runs on Wine with Turnip at all is unknown: its notes name only Windows cards.
- The fork's release notes for v0.8.7 and v0.8.8 as release pages were not read; I read `docs/v072-memory-stability.md`, `docs/v075-sync.md` and `docs/releases/v0.8.6.md`.

## In the v0.8.5 source: what exactly are "texture objects", "title memory copies", the "fed graphics heap", "on the card in no pool" and the "retirement queue", what sizes them, which could be shrunk, shared, compressed, freed sooner or made lazy? List every memory-related environment variable and command-line option with its default.

### Takeaway

Three findings change the picture. First, title buffers that draws use are held three times (the title's memory, a staging buffer in "PC" memory, and a mirror "on the card"), and on a phone all three are the same RAM; an existing switch, `LARP_HOST_RAM_FLOOR_MB`, stops the optional card mirrors with no new build. Second, "on the card in no pool" is not unknown driver memory: by its formula it holds the layer's own free heap space and, most likely, the layer's 630–692 MB of "PC" memory. Third, the launch line of the 22:37 run had `LARP_WINE_NO_SPARSE=0`, not 1, and the log confirms reserved geometry buffers in use, so that lever is already pulled.

### Cited Findings

**The five names**

- "Texture objects" (pool `Textures`) [doc]: committed host textures for every texture the title creates as an object, such as render targets and depth targets, with the title's own description. No format is widened except the console's 16-bit depth-stencil formats, which become 24-bit ones (`pc_format`, `resource.rs` line 258). On top, every depth texture the title flags for both depth and unordered access gets a colour **twin** of the same size, mips and slices (`twin_texture`, `resource.rs` line 456; `host_texture`, line 2296), plus a second twin for the stencil plane and copy-through buffers. All are `CreateCommittedResource`. [Source](https://github.com/skuza-oss/vodka/blob/v0.7.0/crates/larp-gpu/src/resource.rs)
- The pool does not follow the render resolution [F7]: 131–198 MB in menus and 808–911 MB in the world at a 640x368 render size. (Source: the run log of 16 Dec 2026, 22:37 UTC, a session upload with no URL.)
- "Title memory copies" (pool `Copies`) [doc], `shadow.rs`, three kinds:
  - **mirrors** (`mirrored`, line 5683; `mirror_buffers`, line 5637): "a buffer in the PC's memory of its size on 64 KiB" and, for one of `CARD_LEAST` (1 MiB) to `CARD_MOST` (1,024 MiB), a buffer in the card's memory as well; a copy that shaders write "takes its size twice". The PC buffer stays as the card copy's staging. With `ram_ok` false no card side is made.
  - **loose windows** (`WINDOW` = 4 MiB, line 5791): a 4 MiB window for title memory outside buffer objects, however little of it a draw reads. `let_go_idle` (line 2227) frees a window after 10 s idle (5 s with under 4 GiB available, 2 s under 2 GiB) and four frames. The source's own note records 803 windows holding 3.3 GB when only 1.6 GB had been asked for [other: the upstream author's PC, model not stated].
  - **buffer objects' copies** (`uploaded_copy`, line 2795): card-only buffers rounded up to 64 KiB, placed by packing (`copyheaps`), by 16 MiB slabs (`ownedslab`, `LARP_SHADOW_SLABS`) or as committed buffers. [Source](https://github.com/skuza-oss/vodka/blob/v0.7.0/crates/larp-gpu/src/shadow.rs)
- What gates the card mirror [doc]: `shadow_ram_ok()` in `host.rs`, set by `sample_shadow_ram` from `LARP_HOST_RAM_FLOOR_MB` (line 668). Default 0, which is off. Its comment: "Opt in with a positive MiB count. A system-only mirror can itself need a CPU snapshot on writes." The floor compares available physical RAM in MiB with the value, seeded at device creation and sampled again about once a second; under the floor, optional card mirrors are not made. The variable is in the pipeline manifest's `RUNTIME_ONLY` list (`pipeline/manifest.rs` line 66), so setting it does not invalidate stored pipeline blobs. A second gate, `cardmem::may_place`, refuses the card side while use is over four fifths of the budget; `LARP_PLACE_MOVE` (default on, 0 in our run) later moves refused ones to the card, 64 MiB a frame. [Source](https://github.com/skuza-oss/vodka/blob/v0.7.0/crates/larp-gpu/src/host.rs) [Source](https://github.com/skuza-oss/vodka/blob/v0.7.0/crates/larp-gpu/src/cardmem.rs)
- "Fed graphics heap" (pool `FedHeap`) [doc] [F7]: the title's graphics heap as one card buffer, "the layer's only copy of it", filled from title memory through upload memory and the copy queue each time the title announces a write. Its size is the title's: 0xae00000 bytes, 174 MB, in our log and in a Windows user's summary alike. `LARP_HEAP_DIRECT=1` (opt-in, `heapfeed/direct.rs`) asks for it in CPU-mapped card memory so writes land in place with no upload staging. [Source](https://github.com/skuza-oss/vodka/blob/v0.7.0/crates/larp-gpu/src/heapfeed.rs) [Source](https://github.com/skuza-oss/vodka/issues/3157)
- "On the card in no pool" [doc]: `figures()` in `sessionwatch.rs` (line 382) computes it as the system's count of the process's local card memory minus the sum of the layer's pools placed on the card. `hostmem.rs` describes the remainder as "the runtime's and the driver's own, DLSS's, the swap chain, pipelines, descriptor and query heaps". Free space inside the layer's own heaps is not a pool, so it is inside this figure. [Source](https://github.com/skuza-oss/vodka/blob/v0.7.0/crates/larp-gpu/src/hostmem.rs) [Source](https://github.com/skuza-oss/vodka/tree/v0.7.0/crates/larp-gpu/src)
- "Retirement queue objects" [doc]: `host::retired_waiting()`, the length of the list of host objects waiting for the GPU to finish with them before release. It is a count of objects, not bytes. [Source](https://github.com/skuza-oss/vodka/blob/v0.7.0/crates/larp-gpu/src/host.rs)
- Streamed geometry is held twice, streamed textures once [doc]: the pager's arena keeps "the system copy of every streamed buffer" while the card holds the pieces in 256 MiB reserved buffers mapped in 4 MiB chunks (`pieces.rs`, `sparse.rs`); for textures, `streamed::placed` gives the arena pages back after upload (`DiscardVirtualMemory`, else `MEM_RESET`; "under Wine both come to madvise(MADV_DONTNEED)"). [Source](https://github.com/skuza-oss/vodka/blob/v0.7.0/crates/larp-gpu/src/pieces.rs) [Source](https://github.com/skuza-oss/vodka/blob/v0.7.0/crates/larp-gpu/src/streamed.rs)
- Texture detail is already at its floor [doc]: `stream_band` in `apps/larp/src/hooks.rs` (line 2667) replaces the title's band choice; there are four bands, one mip level a band. At pressure level 4 with our patch 0003 every streamed texture is at band 0, so `LARP_TEXTURE_DETAIL=2` takes nothing more off. [Source](https://github.com/skuza-oss/vodka/blob/v0.7.0/apps/larp/src/hooks.rs) [Source](../../kit/xbox-series/runner/README.md)
- Periodic clean-up [doc]: `memory_maintenance()` (`sessionwatch.rs` line 533) runs every 5 s: it trims idle heaps, and only under commit pressure (headroom under 6 GiB) trims shadow uploads, fed-heap uploads, empty descriptor entries and inactive pipeline caches (under 1 GiB headroom: 2,048 a pass, idle for 120 s). [Source](https://github.com/skuza-oss/vodka/tree/v0.7.0/crates/larp-gpu/src)
- VKD3D-Proton 3.2 reports GPU upload heaps as supported on a UMA-like or one-heap device unless `force_host_cached` or `no_gpu_upload_heap` is set; `no_upload_hvv`, which our launch sets, does not switch them off (`vkd3d_memory_info_decide_gpu_upload_heap` and `vkd3d_memory_info_decide_hvv_usage`, `libs/vkd3d/resource.c`, commit `16ff748b` of 4 Dec 2026) [doc]. The runner asks exactly that flag in `card_mapped_supported` (`host.rs` line 17195). [Source](https://github.com/HansKristian-Work/vkd3d-proton/blob/16ff748b/libs/vkd3d/resource.c)

**The 22:37 run** [F7] (run log of 16 Dec 2026; not in the repository)

- Launch options: `--console series-s --card-budget 4500 --stream-budget 2500`. Launch environment includes `LARP_WINE_NO_SPARSE=0`, `LARP_PLACE_MOVE=0`, `LARP_KEPT_MIPS_MB=32`, `LARP_TEX_BLOCK_MB=16`, `LARP_ARENA_KEEP=64`, `LARP_UPLOAD_HEAP_RETAIN=0`, `LARP_TEXTURE_DETAIL=2`, `LARP_STREAM_TOTAL_CAP=1`, `LARP_MESH_EMU_MB=4`, `VKD3D_CONFIG=no_descriptor_heap,no_upload_hvv`. The log line "tiled resources on the host device: ... the buffers of streamed geometry too from tier 2" confirms reserved geometry buffers are in use.
- Card summary at 22:42:13, MB: Streamed 1,038, Textures 808, Geometry 684, Copies 663, AliasPool 327, FedHeap 174, Bind 82; free in the layer's heaps 149; card 5,200 against budget 4,500, level 4, 4,290 pipelines live.
- Session watch, minutes 5–7, MB: card in use 5,290–5,515; no pool 1,297–1,371; the layer's pools on the card 3,991–4,217; free in the layer's heaps on the card 221–320; **the layer's memory in the PC's memory 630–692**; copies 668–679; retirement queue 117–423 objects; process commit 6,939–7,043.
- Other lines: mesh emulation buffers "output_mb=4 ring=32 pool_mb=134"; small shadow slabs off ("on=false dedicated_mb=1536"); adapter reported with 1,536 MiB of dedicated memory.
- The kernel's count of GPU memory for the game was 7,234–7,424 MB at 370–463 s, and 650 MB after the game ended; the game was killed for memory at about 494 s.
- Variables in the launch line that neither the v0.8.5 source nor our four patches read (searched by name): `LARP_ZEROED_HEAPS`, `LARP_DSTORAGE_FILE_READS`, `LARP_DSTORAGE_STAGING_MB`, `LARP_KEEP_DRAWN`. [Source](../../kit/xbox-series/runner/README.md)

**Memory-related options and variables with their defaults** [doc, v0.8.5 source; values in brackets are what the 22:37 run set]

| Name | Where | Default | What it does |
|---|---|---|---|
| `--console series-x\|series-s` | `apps/larp/src/main.rs` | series-x [series-s] | Console model: title memory 10 GiB + 3.5 GiB, or 7,776 MiB |
| `--card-budget MB` | `main.rs`, `cardmem.rs` | the system's budget [4500] | Budget = the smaller of the two |
| `--stream-budget MB` | `main.rs` | none [2500] | Target for lowering texture and geometry category budgets |
| `LARP_HOST_RAM_FLOOR_MB` | `host.rs` `sample_shadow_ram` | 0 = off | Under this much available RAM, make no optional card mirrors |
| `LARP_PLACE_MOVE` | `placeline.rs` | on [0] | Move refused copies to the card later |
| `LARP_OBJECT_DIRECT` | `shadow.rs` | off | Buffer objects' copies in CPU-mapped card memory, written in place |
| `LARP_HEAP_DIRECT` | `heapfeed/direct.rs` | off | Fed heap in CPU-mapped card memory |
| `LARP_SHADOW_SLABS` | `ownedslab.rs` | on at 8 GiB dedicated or more (off on the phone) | 16 MiB slabs for small copies |
| `LARP_PACK_COPIES` | `cardmem.rs` `pack_copies` | on only for AMD, not Wine, small budget | Pack copies into shared heaps |
| `LARP_ALIAS_SHARE` | `cardmem.rs` `share_pool` | by budget | Share the alias pool |
| `LARP_ALIAS_DIRECT`, `LARP_ALIAS_LET_GO`, `LARP_ALIAS_TILED`, `LARP_ALIAS_OVERLAP_LIMIT` | `poolheap.rs` | all on | Alias pool behaviour; `LARP_ALIAS_TILED=0` places instead |
| `LARP_RESIDENCY_PRIORITY`, `LARP_RESIDENCY_ALIAS_POOL` | `cardmem` | on | Residency priorities |
| `LARP_STREAM_PRESSURE`, `LARP_STREAM_PRESSURE_MARGIN_PCT` | `cardmem.rs` | active in the run, with 5 % logged | Pressure levels 0–4 |
| `LARP_STREAM_CATEGORIES=scale`, `LARP_STREAM_PAUSE_RESERVE`, `LARP_STREAM_PAUSE_RECOVER` | `pager.rs` | reserve on | Category budgets and pausing |
| `LARP_STREAM_TOTAL_CAP` | our patch 0004 | off [1] | Cap the title's total streamed pool (3,977 to 2,500 MB in the run) |
| `LARP_ARENA_KEEP` | `pager.rs` | [64] | MB of returned arena pages kept committed |
| `LARP_TEX_BLOCK_MB` | `texheap.rs` | 64; 32 under a 10 GiB budget; 128 streaming; range 8–256 [16] | Texture heap block size |
| `LARP_KEPT_MIPS_MB` | `mips.rs` `kept_limit` | target/24, clamped 128–512 MiB [32] | Kept lower mips |
| `LARP_COMPACT_TEXTURES` | `mips.rs` | on | Compaction of texture heaps |
| `LARP_MIPS_READ_POOL` | `mips.rs` | on, 128 MiB | Read pool for mip loads |
| `LARP_UPLOAD_HEAP_RETAIN` | `heaps.rs` | 8 spare upload heaps [0] | Spare upload heaps kept |
| `LARP_HEAP_GROW_ONE` | `heaps.rs` | on | One upload heap made ahead |
| `LARP_UPLOAD_ARENA_SHARED`, `LARP_UPLOAD_ARENA_AHEAD` | `texevents.rs` | on, on | 32 MiB upload arenas, 2 spares, one ahead |
| `LARP_WINE_NO_SPARSE` | `sparse.rs` | whole buffers only under Wine on NVIDIA [0] | 1 forces whole geometry buffers |
| `LARP_RT_WHOLE`, `LARP_RT_POSITIONS_MB`, `LARP_RT=off` | ray tracing | n/a with ray tracing off | Ray-tracing buffers |
| `LARP_GPU_DETILE`, `LARP_DIRTY_4K`, `LARP_FILLED_LEVELS` | textures | on | Detile on the GPU, 4 KiB dirty tracking, filled levels |
| `LARP_SHED_DXIL` | `pipeline` | on | Drop translated shader code after warm-up |
| `LARP_KEEP_GRAPHICS_PIPELINES`, `LARP_KEEP_MIN_FREE_MB` | `pipeline/make.rs` | floor 2,048 MB in the run's log | Pipeline retention |
| `LARP_DRIVER_CACHE_TRIM` | `drivercache.rs` | 1 | Trim the driver's cache |
| `LARP_DSTORAGE_CACHE_GB` | `store.rs` | [1] | Cap of the on-disk decoded store |
| `LARP_INFLATE_CACHE_MB` | decode | 0 MB in use in the run | Decoded zlib working set |
| `LARP_WORKER_STACK_MB` | workers | 8 MiB; 64 MiB on Wine | Worker thread stacks (reserved, not committed) |
| `LARP_MESH_EMU_MB` | `mesh_emu.rs` | [4] | Mesh emulation output buffer |
| `LARP_RECORD_*_MB` | recorder | ring 2,048, pool 1,024, chunk 128, backlog 1,536 | Diagnostics recorder only |
| `LARP_MEM_LOG` | `hostmem.rs` | off | Every 10 s, each pool by place (card or PC) |
| `LARP_SESSION_WATCH` | `sessionwatch.rs` | default not read; active in the run | The minute figures |
| `LARP_TEXTURE_DETAIL`, `LARP_DRAW_SCALE`, `LARP_CROWD_DENSITY`, `LARP_TRAFFIC_DENSITY` | `larp-game/src/settings.rs` | 0, 100 %, 100 %, 100 % [detail 2] | The `[picture]` settings |

[Source](https://github.com/skuza-oss/vodka/tree/v0.7.0/crates/larp-gpu/src) [Source](https://github.com/skuza-oss/vodka/blob/v0.7.0/apps/larp/src/main.rs) [Source](../../kit/xbox-series/runner/patches/0004-poolheap-pager-two-opt-in-memory-switches-F7.patch)

### Inferences

- [inferred] **The card mirror is a redundant third copy on this phone.** Rests on: the mirror code above; the phone has one memory for "card" and "PC"; the two figures match in the log (copies on the card 663–679 MB, the layer's PC-side memory 630–692 MB). Under Wine on Turnip both sides are Vulkan allocations, so both are pinned GPU memory in the kernel's count.
- [inferred] **"No pool" (1,297–1,371 MB) is mostly the layer's own.** Rests on: the formula (system count minus pools on the card); on a driver with one memory heap the system count covers every Vulkan allocation of the process, so the layer's "PC" memory (630–692) lands in it, as does free space in the layer's heaps (221–320) and the mesh emulation pool (134). That leaves roughly 150–400 MB for the D3D12 layer's own heaps, the swap chain and the upscaler. That the system count covers "PC" allocations on Turnip is not read in code (the count comes from DXVK's DXGI, which I did not read).
- [inferred] **About 1.3–1.9 GB of GPU memory is outside everything the runner counts.** Rests on: the kernel's 7,234–7,424 MB against the runner's 5,290–5,515 MB in the same minutes. Most likely the Vulkan driver's own objects (4,290 live pipelines, command streams, descriptor pools), which no D3D12 budget sees. This part belongs to the driver and the D3D12 layer, not to the runner.

**The list of concrete changes** (all savings [inferred], none measured; "card" and "RAM" are the same memory on the phone, but only GPU memory is pinned)

| # | Change | Kind | Where | Expected saving and why | Risk |
|---|---|---|---|---|---|
| 1 | `LARP_MEM_LOG=1` for one run | switch, unused | `hostmem.rs` | 0 MB; splits every pool by card and PC, which sizes items 2, 3 and 8 before anything is built | Log volume only |
| 2 | `LARP_HOST_RAM_FLOOR_MB=16000` (above the phone's 15,103 MiB, so always "low") | switch, unused | `host.rs` `sample_shadow_ram`, `shadow.rs` `mirror_buffers` | 200–600 MB off the Copies pool: the mirrors' share of its 663–679 MB, share unknown until item 1 | Draws then read mirrors from PC-side buffers; a system-only mirror "can itself need a CPU snapshot on writes" (more CPU work under FEX, some extra RAM); buffers shaders write still need a card side |
| 3 | `LARP_HEAP_DIRECT=1` and `LARP_OBJECT_DIRECT=1` | switches, unused | `heapfeed/direct.rs`, `shadow.rs` `uploaded_copy` | 50–150 MB: the upload staging for the 174 MB fed heap and for buffer objects goes away. VKD3D-Proton 3.2 reports the needed heap type on a one-heap device | Untested on Turnip; CPU writes straight into GPU memory may be slow if the memory is write-combined; opt-in upstream, so less exercised |
| 4 | `LARP_HEAP_GROW_ONE=0`, `LARP_UPLOAD_ARENA_AHEAD=0`, `LARP_ARENA_KEEP=16` | switches | `heaps.rs`, `texevents.rs`, `pager.rs` | 50–150 MB: one 64 MiB upload heap ahead, one 32 MiB arena ahead, 48 MB of kept arena pages | Hitches when upload space must be made on demand |
| 5 | `LARP_MIPS_READ_POOL=0` | switch | `mips.rs` | up to 128 MB of process memory (the pool's size); CPU side | Slower mip loads; not a GPU saving |
| 6 | The title's `[untested]` settings to low (see the sixth question) | settings file, no build | `larp-hle/src/settings/file.rs` | about 300 MB by one Windows report on a GTX 1050 Ti; shows in Textures (808–911 MB) | Effects on this host unknown by the runner's own words |
| 7 | Smaller buffer heaps: `SMALL_CARD_HEAP` 64 to 16–32 MiB, or backport `LARP_CARD_HEAP_MB` | patch or backport | `heaps.rs` | 100–200 MB of the 221–320 MB free inside the layer's heaps | More heaps and allocations; `MOST` (32 MiB) bounds it |
| 8 | Loose windows: `WINDOW` 4 MiB to 1 MiB on a low-memory host, and a shorter idle time in `let_go_idle` | new patch | `shadow.rs` lines 5791, 2227 | 100–300 MB: upstream's note shows windows holding about twice what was asked; our window total is unknown until item 1 | More copy traffic; upstream noted a 256 KiB grid raised it |
| 9 | UMA mirror policy: on a one-heap adapter treat the PC buffer as the card copy unless a shader writes the buffer | new patch | `shadow.rs` `mirrored`, `card_for` | as item 2, but kept where needed | Needs care for shader-written buffers and their "before" twins |
| 10 | Lazy depth twins: make the colour twin at its first use as a view, not at creation | new patch | `resource.rs` `twin_texture` | 100–300 MB if several large depth targets never use their twin; one 4,096-square 32-bit depth array of four slices is 256 MB and its twin another 256 MB | A hitch at first use; wrong picture if a write is missed before the twin exists |
| 11 | Host-side top-mip cap: drop the top level of streamed textures above a size at upload | new patch | `mips.rs`, `texevents.rs`, the views in `resource.rs` | 300–600 MB of Streamed's 971–1,087 MB: a top level is three quarters of a texture | Blur; the title believes the level is there, so views and filled-level reports must be kept consistent; the largest change here |
| 12 | Pipeline trim on card pressure, not only on commit pressure, with a shorter idle time | new patch | `sessionwatch.rs` `memory_maintenance`, `pipeline::trim_inactive_caches` | unknown; aimed at the 1.3–1.9 GB the driver holds outside the runner's count | Recompiles and stutter when a trimmed pipeline returns |
| 13 | Give geometry's arena pages back after upload, as textures already do | new patch | `streamed.rs` `placed`, `pieces.rs` | up to 600–700 MB of CPU-side RAM (swappable, so worth less than GPU memory) | The title may read geometry back; without a refetch on read the game breaks. Needs the pager release check (first question) |

- [inferred] Order to try, cheapest first: 1, then 2 and 6 together with 1 still on, then 3 and 4, then the patches 7, 8, 10, 11. Rests on: items 1–6 need no build, and item 1's split decides how much 2, 8 and 9 can give.

### Gaps

- The split of Copies between mirrors, loose windows and buffer objects, and of the 630–692 MB PC-side memory between mirror staging, windows and upload heaps, is not in the 22:37 log. `LARP_MEM_LOG=1` would give it.
- Whether `LARP_HOST_RAM_FLOOR_MB` behaves on the phone as the source reads has not been run; no user report of it was found.
- Whether Turnip plus our VKD3D-Proton build reports GPU upload heaps in practice: read in VKD3D-Proton's source for commit `16ff748b`, not seen in a log; our build carries patches of its own.
- What sizes the mesh emulation pool (134 MB at `LARP_MESH_EMU_MB=4`) beyond `mesh_pool_bytes` in `mesh_emu.rs` was not read.
- The table covers the memory-related names I read with their doc comments. The v0.8.5 source has 404 distinct `LARP_` and `VODKA_` names; I did not read all 404, so a memory switch could be missing.
- How many depth textures get twins in this title, and their sizes, is unknown; item 10's range is a guess from typical shadow-map sizes.
- The link between pipelines and the driver-side 1.3–1.9 GB is not measured; it could be other driver memory.

## How do users with little memory run this title or others on this runner (16 GB handhelds, 8 GB cards)? Name the device for each report.

### Takeaway

Nobody reports a good result on little memory, and nobody reports an Android or Steam Deck run of this title. On Windows cards the runner's floor in the open world is about 4.8 GB of card memory whatever is turned down, 8 GB cards run over budget on the newer versions, and the one 16 GB-class handheld report is 9–11 fps. What users do: Series S profile, 720p with an upscaler at its lowest mode, texture detail two steps down, `--stream-budget` 2500–3584, everything in Picture and Untested at low, and on one card `LARP_SHADOW_SLABS=0`.

### Cited Findings

- [report] [other: GTX 1050 Ti 4 GB, Core i7-7700HQ, 16 GB RAM, Windows; Legacy v0.8.6; 14 Dec 2026]: Series S, 1280x720 with FSR (rendering 640x368 to 848x480). Menus about 1.8 GB of card memory; open world 5–6 fps with 4.8–5.1 GB against a target near 3.2 GB; RAM 6.5–8.6 GB. "Lowering all quality/shadow/texture options in `Picture` and `Untested` to low/off reduced VRAM slightly from ~5.1 GB to ~4.8 GB". [Source](https://github.com/cgz12345/vodka-legacy/issues/147)
- [report] [other: GTX 1060 6 GB, 32 GB RAM, Windows; Legacy v0.8.3; 13 Dec 2026]: 1280x720 FSR ultra performance, everything low, texture detail two levels down, `--stream-budget 2500`. With defaults Copies grew to 1,050–1,075 MB; `LARP_SHADOW_SLABS=0` held Copies at 617–660 MB with 360–400 MB free. On upstream v0.7.0 on the same PC Copies was about 709 MB and the alias pool 647 MB against 991 MB. `LARP_KEPT_BY_HEAP=1`, `LARP_KEPT_MIPS_MB=512`, `max_tex_upgrades_per_frame` at 1, 20 or 40 and traffic at 50 % changed nothing he could see. [Source](https://github.com/cgz12345/vodka-legacy/issues/85)
- [report] [other: ASUS ROG Xbox Ally X, Radeon 890M integrated, 24 GB shared memory split 10 GB graphics and 14 GB system, Windows]: on v0.7.3 (14 Dec 2026), Series S, 9–11 fps at 1664x936 with FSR Quality; on v0.7.0 (13 Dec), 3–7 fps at 1080p FSR Performance, card memory 7.7 GB over a 7.4 GB target, and "403 MB remains allocated to RT structures even on the lowest Ray Tracing setting"; another runner (LarpCity v1.3.1-amd) gave 20–25 fps on the same device. [Source](https://github.com/skuza-oss/vodka/issues/2308) [Source](https://github.com/skuza-oss/vodka/issues/1427)
- [report] [other: RTX 5060 8 GB, 32 GB RAM, Windows 11; 15 Dec 2026]: v0.7.5 summary Geometry 1,104, Copies 1,092, Textures 900, Streamed 893, RayTracing 680, AliasPool 455, Bind 208, FedHeap 174 MB; card 7,554 MB against a 6,923 MB budget, level 4; process RAM 14,718 MB and commit 22,992 MB. [Source](https://github.com/skuza-oss/vodka/issues/3157)
- [report] [other: RTX 4060 Laptop 8 GB, 16 GB RAM, Windows; 15 Dec 2026]: v0.7.0 ran at 18–20 fps; later versions spill 1.2 GB into shared memory, show "Low available RAM - up to 2 workers" with 83,487 pipelines, and v0.7.3 exhausted commit; stream budget 3,072–3,584 MB. [Source](https://github.com/skuza-oss/vodka/issues/2904)
- [report] [other: RTX 2060 6 GB, 16 GB RAM, Windows; 16 Dec 2026]: 14–22 fps; card memory overflows after 20–30 minutes (6.4 GB used of 5.1 GB). [Source](https://github.com/skuza-oss/vodka/issues/3311)
- [report] [other: RTX 2050 4 GB, Ryzen 5 7535HS, 16 GB RAM, Windows; v0.7.0; 13 Dec 2026]: Series S, 1080p DLSS Ultra Performance, 15–20 fps, unstable. [Source](https://github.com/skuza-oss/vodka/issues/1673)
- [report] [other: 6 GB cards, model not read]: an upstream issue of 14 Dec 2026 calls 6 GB cards "not playable". [Source](https://github.com/skuza-oss/vodka/issues/1976)
- [report] [other: GTX 970 4 GB; upstream v0.7.0 through the fork; 12 Dec 2026]: slow streaming, then a crash. [Source](https://github.com/cgz12345/vodka-legacy/issues/49)
- Our own run for comparison [F7]: the same pools at a similar level without ray tracing: Streamed 1,038, Textures 808, Geometry 684, Copies 663, AliasPool 327, FedHeap 174, Bind 82 MB, card 5,200 MB of a 4,500 MB budget. (Source: the run log of 16 Dec 2026, 22:37 UTC, a session upload with no URL.)
- Search counts on 16 Dec 2026 [doc]: the fork's issues hold no match for "Steam Deck"; upstream's hold two for "Steam Deck" and eight for "Android", none of them about an Android host. [Source](https://github.com/skuza-oss/vodka/issues?q=is%3Aissue+Android)

### Inferences

- [inferred] The floor near 4.8 GB on Windows cards and our 5.2–5.5 GB are the same wall: pool for pool the phone's figures sit close to the 4 GB and 8 GB cards' (FedHeap 174 MB on both, Textures 808 against 900, Copies 663 against 617–709 on v0.7.0-era builds). Rests on: the summaries above. So settings alone will not bring the runner under about 4.5 GB; code changes are needed for more.
- [inferred] `LARP_SHADOW_SLABS=0` would do nothing on the phone: the log shows slabs already off because the adapter reports 1,536 MiB dedicated, under the 8 GiB mark.
- [inferred] The Untested settings are worth trying on the phone at a likely 300 MB, since the one report that measured them (GTX 1050 Ti) ran the same render size as ours.

### Gaps

- No report of this runner on Android, on a Snapdragon, on a Steam Deck with this title, or on any Linux handheld was found; Reddit and Discord were not searched (not reachable or not public).
- Issue comments were unreadable, so fixes suggested in replies are missing. Unread bodies that may hold more: upstream issues 2659 (8 GB card with 16 GB RAM), 3322, 3360 (a Linux card-memory regression), 1319 (AMD on Linux crashing when card memory fills), 2180 (Steam Deck), and fork issues 150 (a residency and reclamation proposal for older AMD cards), 185 and 30.
- The 1050 Ti report does not say which Untested keys gave the 300 MB.

## How do other runtimes avoid holding console memory twice or cap texture memory (Xenia/Canary, RPCS3, shadPS4, Ryujinx, yuzu successors on Android, Unleashed Recompiled/XenonRecomp, Vita3K, Winlator-era ports)? Which techniques carry over to a D3D12-on-Vulkan runner?

### Takeaway

Two ideas recur and both carry over. One: cap the texture cache by bytes and destroy the least recently used textures past a soft and a hard limit (Xenia Canary: 384 and 768 MB by default). Two: do not mirror console memory eagerly; back the mirror with reserved or imported memory and commit only the pages touched (Xenia's tiled shared memory; Vita3K's memory-mapping modes, by search summary). This runner already does the second for geometry and the fed heap; it does neither for its mirrors of title buffers, and it has no byte cap of its own on texture objects.

### Cited Findings

- Xenia Canary's texture cache [doc, branch `canary_experimental`, read 16 Dec 2026 through a summarising fetch of the raw file]: `texture_cache_memory_limit_soft` = 384 MB, above which textures unused for `texture_cache_memory_limit_soft_lifetime` = 30 s are destroyed; `texture_cache_memory_limit_hard` = 768 MB, above which textures not in use are destroyed as soon as possible; `texture_cache_memory_limit_render_to_texture` = 24 MB, scaled by the resolution scale. Eviction is least recently used, run when a submission completes. [Source](https://github.com/xenia-canary/xenia-canary/blob/canary_experimental/src/xenia/gpu/texture_cache.cc)
- Xenia Canary's shared memory on D3D12 [doc, same branch and date]: the console's physical memory is mirrored in one GPU buffer made with `CreateReservedResource` when `tiled_shared_memory` is on (the default) and tiled resources are supported; heaps are committed on demand and mapped with `UpdateTileMappings`; without tiled resources it falls back to one fully committed buffer, where "video memory usage may increase significantly". Guest ranges are uploaded through a reclaimed staging pool. [Source](https://github.com/xenia-canary/xenia-canary/blob/canary_experimental/src/xenia/gpu/d3d12/d3d12_shared_memory.cc)
- This runner's matching parts [doc]: streamed geometry in 256 MiB reserved buffers mapped in 4 MiB chunks (`pieces.rs`, `sparse.rs`); the fed heap as the single card copy of the title's graphics heap (`heapfeed.rs`); texture arena pages given back after upload (`streamed.rs`). [Source](https://github.com/skuza-oss/vodka/tree/v0.7.0/crates/larp-gpu/src)
- Search summaries only, pages not read (the hosts did not resolve or returned 404):
  - [lead] yuzu's progress report of May 2023: ASTC textures recompressed to BC3 take a quarter of the memory of the decoded form and are described as good for cards with 3 GB; BC1 an eighth.
  - [lead] yuzu's "VRAM Usage Mode" (Conservative or Aggressive) sets how soon the texture cache is cleaned; a commit note says it has no effect on integrated graphics.
  - [lead] Ryujinx's `EnableTextureRecompression`, described in an unofficial copy of its documentation as for cards with 4 GB or less.
  - [lead] Vita3K's memory-mapping modes (off, double buffer, external host memory, page table, native buffer), from its progress report of 31 Jul 2024 and its Android release notes: a note says native buffer works on Adreno while page table does not, and double buffer is the least efficient but least driver-dependent.
  - [lead] RPCS3's video memory management overhaul and render-target recycling; a secondary article gives one title's card memory falling from 7.1 to 4.8 GB.
  - [lead] shadPS4 v0.17.0 added garbage collection for samplers.
- A search for texture or card-memory reports on Unleashed Recompiled returned only the project's README, which says nothing on memory budgets. [Source](https://cdn.jsdelivr.net/gh/hedge-dev/unleashedrecomp@main/README.md)

### Inferences

- [inferred] **A byte cap with least-recently-used eviction on the Textures pool does not carry over directly.** Rests on: Xenia's cache rebuilds a texture from console memory on the next use, so eviction is safe; this runner's texture objects are the title's own render targets and depth targets, which the title expects to keep their contents. What carries over is the idea for the parts that can be rebuilt: loose windows, mirrors (from title memory) and depth twins (from the depth texture).
- [inferred] **Committing only touched pages carries over to mirrors.** Rests on: the runner already has the machinery (reserved buffers, 4 MiB chunks, tier 2 tiled resources on Turnip per the log). A mirror made as a reserved buffer with only its read ranges mapped would replace the 4 MiB loose windows and the full-size mirrors. It is a larger patch than items 8 and 9 above, and tile mapping calls cost time under Wine.
- [inferred] **Importing host memory (Vita3K's external-host mode in spirit) is the one technique that removes a copy outright**: the title's own pages become the GPU buffer. Rests on: `VK_EXT_external_memory_host` in principle; D3D12 has `OpenExistingHeapFromAddress`, and whether VKD3D-Proton and Turnip support that route is unread. The project's planned host-memory import is this idea.
- [inferred] **Recompression to a smaller format carries over only where the title uploads uncompressed textures.** Rests on: yuzu and Ryujinx recompress ASTC because desktop cards cannot sample it; this title's streamed textures are block-compressed already and stay so (fifth question).
- [inferred] Among the others, only Xenia's two files were read as code. RPCS3, shadPS4, Ryujinx, the yuzu successors and Vita3K enter here as leads and should not carry weight until their pages are read.

### Gaps

- Not read: RPCS3's memory-management pull request, shadPS4's texture cache, Ryujinx's `AutoDeleteCache` constants (two mirror URLs returned 404), the yuzu successors' (Eden, Citron) Android settings, Vita3K's own report, XenonRecomp's memory model.
- Nothing was found on how "Winlator-era" Windows ports cap memory beyond the wrapper's reported card size (`WRAPPER_VMEM_MAX_SIZE`, 1,536 in our run), which only changes what the game is told.
- Whether VKD3D-Proton implements `OpenExistingHeapFromAddress` and whether Turnip has `VK_EXT_external_memory_host` on KGSL was not checked here.

## Could textures be kept smaller on the card (drop top mips at upload, keep BC compressed, lower precision), and does the runner already expand any format the Adreno driver could take compressed?

### Takeaway

The runner expands nothing that matters: textures keep the title's format, block-compressed ones stay block-compressed, and the only widening is 16-bit depth-stencil to 24-bit. The remaining room is in dropping the top mip level of large streamed textures at upload (a new patch, the largest single texture saving available) and in not making depth twins until they are used.

### Cited Findings

- Host textures take "the same description" as the title's; the one format change is `pc_format` (`resource.rs` line 258), which maps the console's 16-bit depth-stencil formats 118–120 to the 24-bit formats 45–47 [doc]. [Source](https://github.com/skuza-oss/vodka/blob/v0.7.0/crates/larp-gpu/src/resource.rs)
- Depth twins [doc]: for a depth texture flagged for depth and unordered access, `twin_texture` (line 456) makes a colour texture (16- or 32-bit single channel) of the same size, mips and slices, and for stencil an 8-bit one and a second twin; each is a committed resource. [Source](https://github.com/skuza-oss/vodka/blob/v0.7.0/crates/larp-gpu/src/resource.rs)
- The run's wrapper setting `WRAPPER_EMULATE_BCN=0` leaves block-compressed formats to the driver [F7]; the run reached the open world with textures drawn. (Source: the run log of 16 Dec 2026, 22:37 UTC, a session upload with no URL.)
- Streamed textures already sit at the lowest band at level 4 with patch 0003 (`stream_band`, `hooks.rs` line 2667); kept lower mips are capped at 32 MB (`LARP_KEPT_MIPS_MB`); texture heap blocks are 16 MiB (`LARP_TEX_BLOCK_MB`) [doc] [F7]. [Source](https://github.com/skuza-oss/vodka/blob/v0.7.0/crates/larp-gpu/src/mips.rs) [Source](../../kit/xbox-series/runner/README.md)
- Upstream 0.7.2 added `LARP_ADAPTIVE_MIP_LIMITS=1` (opt-in) [doc]; its changelog line is the only description I read. [Source](https://github.com/skuza-oss/vodka/blob/v0.7.6/CHANGELOG.md)
- Streamed was 971–1,087 MB and Textures 808–911 MB in the run [F7]. (Source: the run log of 16 Dec 2026, 22:37 UTC, a session upload with no URL.)

### Inferences

- [inferred] **Drop the top level at upload** (item 11 of the list): for a full mip chain the top level is about three quarters of the bytes, so a cap applied to the textures that still hold a level of 1,024 or more would take 300–600 MB off Streamed. Rests on: mip arithmetic and Streamed's size; the share of large textures in the pool is unknown. The title must still be told its level exists, so the patch has to answer the title's level queries as before and clamp views to the levels the host holds. Where: the upload path in `mips.rs` and `texevents.rs`, and view creation in `resource.rs`.
- [inferred] **Lower precision for twins and targets** is possible but small and risky: a 32-bit depth twin could be 16-bit, halving it, at the price of depth artefacts in whatever compute pass reads it. Not recommended before item 10 (lazy twins) shows how much twins hold.
- [inferred] **Render targets do not shrink with the render resolution** because the title sizes many from console constants (shadow maps, reflection and volumetric targets), which is why Textures grew six-fold from menu to world at 640x368. Rests on: the pool figures; the runner's statement that the title's budgets "are constants by console". The lever for those is the title's own quality settings (sixth question).
- [inferred] **Nothing needs recompressing for Adreno.** Rests on: no expansion in the source and BCn left to the driver. If item 1's log showed uncompressed streamed formats of size, a recompress-at-upload step in the yuzu manner would become worth a look; nothing so far suggests it.

### Gaps

- The format mix of the Streamed pool (how much is BC1, BC3, BC7 or uncompressed) is not logged anywhere I read.
- What `LARP_ADAPTIVE_MIP_LIMITS` does in code was not read; it may already be part of item 11.
- Whether Turnip stores BCn natively on the Adreno 830 or the wrapper decodes any format despite `WRAPPER_EMULATE_BCN=0` was not checked in the wrapper's source.
- The number and size of depth twins in this title is unknown.

## Is there any way to run the title with a smaller console memory profile, or make the title itself ask for less?

### Takeaway

No smaller console profile exists: the runner knows two models and the title sizes its budgets from the device type, not from the memory it is given. What can make the title ask for less is its own settings block, which the runner exposes as about 90 keys in an `[untested]` section of `settings.ini` (and an Untested tab in the F10 menu), plus the stream budget and total cap already in use.

### Cited Findings

- `console.rs` has two models only; `title_memory()` gives Series X 10 GiB plus 3.5 GiB and Series S 7,776 MiB, with the comment "the title sizes nothing from this figure (it goes by the device type)" [doc]. `cardmem.rs`: "Nothing of the title's sizes itself by the host's card (its budgets are constants by console)". [Source](https://github.com/skuza-oss/vodka/blob/v0.7.0/crates/larp-gpu/src/console.rs) [Source](https://github.com/skuza-oss/vodka/blob/v0.7.0/crates/larp-gpu/src/cardmem.rs)
- `--stream-budget` is described as a "Target in MB for lowering texture and geometry category budgets"; "The native total pool stays available" [doc]. In the run the title's native streamed pool was 3,977 MB, capped to 2,500 MB by `LARP_STREAM_TOTAL_CAP=1` [F7] (the run log's line "opted into the total pool cap ... native_mb=3977 cap_mb=2500"). [Source](https://github.com/skuza-oss/vodka/blob/v0.7.0/apps/larp/src/main.rs) [Source](../../kit/xbox-series/runner/README.md)
- The settings file has a `[picture]` section and an `[untested]` section: fields of the title's own settings block, "settings the title reads whose effect on this host is not known", quality values low, medium, high, ultra [doc]. Keys that bear on memory: `directional_shadow_quality`, `local_shadow_quality`, `shadow_soft_shadows`, `reflection_quality`, `mirror_quality`, `volumetrics_quality`, `volumetrics_lighting_quality`, `volumetrics_raymarch_resolution_unclamped`, `water_quality`, `global_illumination_quality`, `lighting_quality`, `particle_quality`, `decal_quality`, `deepsurface_quality`, `decoration_resolution_shift`, `hair_gpu_memory_budget`, `lod_scale`, `tex_lod_scale_global` and the other `tex_lod_scale_*` keys, `max_tex_upgrades_per_frame`, `texture_streaming_quality`, `ped_max_texture_quality`, `ped_prop_max_texture_quality`, `vehicle_max_texture_quality`, `vehicle_hd_count`, `bvh_quality`, `tree_quality`, `imposter_quality`. Some are read only at start or at a reset (the source marks `reflection_quality` "at Start" and `directional_shadow_quality` "on Reset"). For `texture_quality` and `graphics_quality_preset` the source says no reader in the title was found. [Source](https://github.com/skuza-oss/vodka/blob/v0.7.0/crates/larp-game/src/settings.rs) [Source](https://github.com/skuza-oss/vodka/blob/v0.7.0/crates/larp-hle/src/settings/file.rs)
- `[picture]` keys with environment twins: `texture_detail` (`LARP_TEXTURE_DETAIL`, 0–2), `draw_scale` (`LARP_DRAW_SCALE`, 20–150 %), `crowd_density`, `traffic_density` (0–150 %) [doc]. [Source](https://github.com/skuza-oss/vodka/blob/v0.7.0/crates/larp-game/src/settings.rs)
- What these gave one user [report] [other: GTX 1050 Ti 4 GB, 16 GB RAM, Windows, Legacy v0.8.6, 14 Dec 2026]: everything in Picture and Untested at low or off took card memory from about 5.1 to about 4.8 GB. [Source](https://github.com/cgz12345/vodka-legacy/issues/147)
- What they did not give another [report] [other: GTX 1060 6 GB, 32 GB RAM, Windows, Legacy v0.8.3, 13 Dec 2026]: `max_tex_upgrades_per_frame` and `traffic_density` at 50 % did not change late streaming. [Source](https://github.com/cgz12345/vodka-legacy/issues/85)

### Inferences

- [inferred] A third, smaller console model would do nothing by itself: the title has no code path for a device type below Series S, and its budgets come from that type. Rests on: the two comments quoted above. Telling the title it has less memory (a smaller figure in `title_memory()`) would make allocations fail, not shrink.
- [inferred] The Untested keys most likely to take real memory are the ones that size render targets: the two shadow qualities, reflection, volumetrics, water and `decoration_resolution_shift`, then `hair_gpu_memory_budget` and `vehicle_hd_count`. Rests on: their names and the fact that Textures is the pool that grows from menu to world; no key's effect has been measured on any device. Set them in `settings.ini` before start, since some are read only at start.
- [inferred] `draw_scale` and the two densities lower how much the title streams, so they act on Streamed and Geometry; the run's logs do not show them set. Lower values are the cheapest test of how far the title's own demand can fall.
- [inferred] Lowering `--stream-budget` or the total cap below 2,500 MB has little left to give: the run already refused 792 requests at that cap, and at band 0 the base levels remain.

### Gaps

- No source says which Untested key changes which allocation, or by how much; the 300 MB figure is one report for all keys together.
- Whether the run's `settings.ini` on the phone already holds low values for the Untested keys was not checked (the file is on the phone).
- The title's own category budgets for a hypothetical lower device type were not looked for in the title's code, which is out of scope and not in the repository.
- Whether `vehicle_hd_count` and the texture-quality keys act at all on this host is unknown; the source lists them as read by the title without a measured effect.
