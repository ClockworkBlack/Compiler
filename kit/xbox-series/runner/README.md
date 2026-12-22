# F7 runner: Vodka Legacy 0.8.5 with lazy zeroing and mapping counts (16 Dec 2026)

> **Names kept private (18 Dec, the owner's decision).** The title's program hashes and pass names are not written here. Labels such as `VT-1`, `ALLOC-A`, `RAY-1`, `WATER-1` and `P-01` stand for them; the hashes to type into a switch such as `LARP_F7_PROGRAM_INFO` are in the owner's private repo, beside this page's original text.

**What it is:** the owner's runner for Xbox Series titles, [Vodka Legacy](https://github.com/cgz12345/vodka-legacy) v0.8.5 (GPL-3.0-or-later, a fork of [skuza-oss/vodka](https://github.com/skuza-oss/vodka)), built here from its own source recipe with eleven patches. One file comes out: `vodka-legacy.exe`. **Build f7.5 (17 Dec) adds patches 0005 to 0011: the GPU using the game's own memory in place of a second copy (0005, 0008, 0009), smaller card heaps and windows (0006), slower streaming while the phone swaps in (0007) and what two independent readings found (0010, 0011). Every one is behind a variable and off until set; none has run on the phone. The steps are under "On the phone".** **Build f7.1 ran on the phone once (16 Dec): lazy zeroing left only 16 MB unwritten in the first 52 s, so it is not the fix; the run ended at the kernel's limit of 65,530 mappings (the Builds table). Build f7.2 ran four times (16 Dec, 13:37–13:57 UTC): its counters show the runner's own share of the mappings is small (`kernel_mappings_at_least` 310 to 643 of 39,000 to 64,500), so the runner's views are not the source; what grows is Android's allocator's 512 KiB blocks, about 21,000 of them, 10.5 GB (chain-inbox WLD83–WLD87).**

**Why:** on 16 Dec the title's process on the Fold 7 grew from 4 GB to 15 GB in about 16 s, right after its first frames, with 3.3 GB of GPU memory beside it, on a phone with 15.1 GB [F7]. Four of five runs ended during or soon after that burst (Android's memory killer three times, exit code 3 once, the process gone without a record once). Of the 15 GB, 8.5 GB was the process's own memory in compressed swap, and by the phone's memory figures that swap can have cost little real memory [inferred: the compressed store's own count is not readable], which is what pages holding one repeated value cost. The runner's source says the title "zeroes memory with a `clzero` loop all through a frame". So most of the burst is most likely the title writing zeros into memory it was just given and then never uses [inferred].


> **Base source (22 Dec 2026).** skuza-oss/vodka, whose two commits the recipe merges, is no longer on GitHub. The workflow now reads them from the owner's private copy: a git bundle in the private repository, read with the repository secret `CODEBREAKERS_READ` (a fine-grained token for that repository only, Contents: read-only) at a fixed commit and checked by SHA-256. The source isn't copied here: besides the replacement shaders, it holds words of the title's machine code and title program hashes. Without the secret the build stops at its first step and says why.

## Patch 0001: leave pages that are zero already unwritten

- Fresh memory from Windows is zero. Writing zeros to it makes every page real; only reading it does not (an untouched page that is read stays the system's one shared zero page).
- The runner already replaces the title's zeroing loops with code of its own on processors without the console's `CLZERO` instruction. The patch does that on every host (FEX has `CLZERO`, so the stock runner leaves the loops alone on the phone), and the new code checks each whole page first: all zero, the page is stepped over unwritten; anything else, it is zeroed as before.
- The result in memory, in the registers and in the flags is the same as the title's own loop.
- **`LARP_LAZY_ZERO=0`** (the game's menu › **Environment…**) turns it off: the stock runner's behaviour, for an A/B.
- The runner's log (guest-stdout.log in the session's folder) says once `clzero: patched zeroing loops into native thunks patched=N … lazy=true`, and then every 30 s while it changes `lazy zero: whole pages the title zeroed since start left_unwritten_mb=… pages_written_and_zeroed=…`. **`left_unwritten_mb` is the memory the patch kept from being used.**

**What we expect, and why it could fail:** if the inference holds, the game's process stays several GB smaller during its first load and the burst of swapping goes away. It fails if the title zeroes with ordinary writes and not with these loops (then `patched=0` or a small `left_unwritten_mb`), or if most of the zeroed memory is written soon afterwards anyway. A page that is partly written costs a little more time than before (it is read, then written).

**Checked here:** the new machine code runs natively on x86-64 through a stand-alone harness (the crate builds only for Windows): 12 limit registers, 600 random ranges each, against a model of the title's loop (memory, RAX, flags, both registers kept); a range of read-only zero pages that a single write would fault on; a changed constant makes both tests fail. The crate type-checks for Windows. The workflow runs the same tests on Windows before it builds.

## Patch 0002: count what the host kernel keeps a mapping for

- **Why:** the f7.1 run ended with the runner's process at 65,523 of the kernel's 65,530 mappings (`vm.max_map_count`; an Android app cannot raise it), then `physical pages: mapping failed … Not enough memory` with memory to spare [F7]. Under Wine each view of the title's "physical pages" is a mapping of a file, and Linux joins two only where addresses and places in the file follow one another with the same protection.
- **What it does:** it only counts; nothing is mapped or guarded differently. Every 10 s, while the figures change, the log gets one line, `title memory: what the host kernel keeps a mapping for`: `views` (alive), `kernel_mappings_at_least` (views that cannot continue the one before), and why (`after_gap`, `other_section`, `same_page_again`, `place_jump`), `alias_pool_views`, `most_views_of_one_place`, `guard_blocks` and `guard_runs` (the write guards' read-only 64 KiB blocks, and their runs). The `mapping failed` warning carries the first three.
- **`LARP_MAP_COUNTS=0`** turns the line off.
- **What we expect:** if the runner's views and guards are the source, `kernel_mappings_at_least` plus about twice `guard_runs` comes to tens of thousands by 60 s. If both stay in the low thousands, the mappings are made elsewhere (Wine's write watch or an allocator), which the app's census (GameNative F7 1.4.12, `F7 mem maps`) shows from the kernel's side. The first suspect there is Wine's write watch, which this runner asks for on all of the title's host-placed memory (`XMemVirtualAlloc`): F7 Wine 7040 has a test switch for it, `WINE_F7_WATCH_BLOCK_KB` ([kit/wine/README.md](../../wine/README.md), row 0036).
- **Checked here:** the crate type-checks for Windows with its tests; the count's own test (`view_counts_say_what_the_kernel_cannot_join`) runs in the workflow on a Windows machine before the pack.

## Patch 0003: at the top pressure, three bands off every streamed texture (f7.3)

- **Why:** the 19:20 UTC run of 16 Dec (app 1.4.14, `--card-budget 4500`) put the runner's streaming pressure at its top level (4) within a second of the world loading, and the card's use still came to 6,481 MB, 1,642 MB of it streamed textures; the phone ran out of memory and Android's kernel ended the game (chain-inbox WLD104). Upstream's top level takes two of the four bands off every streamed texture.
- **What it does:** at level 4 it takes three, so every streamed texture comes down to the coarsest band, which always stays. Levels 0–3 are unchanged, and so is the menu's texture detail (0–2).
- **`LARP_F7_MOST_DROP=2`** (the game's menu › **Environment…**) gives upstream's two back. The log says once `card memory: the top streaming pressure takes N bands off every streamed texture`.
- **What we expect:** streamed textures at the top level fall from about 1.6 GB to well under 1 GB [inferred: a band is a set of mip levels, each a quarter of the one above; how much the coarsest band holds is unknown]. That is at most about a third of the 3 GB the world load is short (the app's README, 1.4.16), so f7.3 alone should not keep the game alive; it is one of the levers, with the game's own Texture Quality set to its lowest. Far and near textures look blurry while the pressure is at 4.
- **Checked here:** the new table's ordering and the parsing of the switch in a stand-alone copy (the crate builds only for Windows); the workflow runs the crate's own pressure tests on the Windows machine before the pack.

## Patch 0004: two memory switches, both off until set (f7.4)

Neither changes anything unless its variable is in the game's menu › **Environment…**.

- **`LARP_F7_ALIAS_TILED_WINE=1`: the alias pool shares the title's pages.** The game puts several textures over the same pages of one pool. The runner has two ways to rebuild that: "placed" (each texture gets memory of its own) and "tiled" (the textures share the pages, as on the console). Under Wine upstream uses only the placed one, "until it is tried" (`poolheap.rs`). In the 19:20 UTC run the placed pool held **1,094 MB for 255 MB of the title's pages** [F7, the runner's own log line]. The switch allows the tiled layout under Wine; the driver must still report the second tiled-resources tier, which the F7 Turnip does in that log. Expected saving 600–800 MB [inferred; upstream measured 389 MB tiled against 1,072–1,645 MB placed on a Windows NVIDIA card]. **Untested on Wine and on Turnip:** wrong textures, a refusal or a crash at the first world load are all possible; taking the variable out is the way back. The log says `alias pool: the tiled layout is allowed under Wine` and the pool line then reads `tiled`.
- **`LARP_STREAM_TOTAL_CAP=1`: a hard cap on the game's streaming pool**, taken from Vodka Legacy v0.8.7 (upstream 0.7.2). By default the runner lowers only the per-kind targets and leaves the game's pool at its console size (3,977 MB here). With the switch the pool itself is lowered to the target (`--stream-budget N` in the launch arguments; use 2500), and the game waits for memory to come back instead of taking more. Saves about 1 GB across both sides [inferred]. **Upstream leaves it off because a target that is too small stalls a load for good**; 2,000–2,500 MB stalled in their tests on some scenes. Try it only after the other levers.

## Patch 0005: the GPU uses the game's own memory in place (f7.5)

**What it changes.** The runner keeps a second copy, on the GPU, of the game's buffers and of 4 MB windows of its loose memory, and copies every change across. In the 22:03 UTC run of 16 Dec those copies held **653 MB** at minute 5 [F7, the runner's session watch; chain-inbox WLD120]. With the switch the GPU reads and writes the game's own pages instead: the runner opens a D3D12 heap over them (`ID3D12Device13::OpenExistingHeapFromAddress1`), VKD3D-Proton imports the pages into Vulkan (`VK_EXT_external_memory_host`) and the F7 Turnip hands them to the GPU through the kernel. The probe of that path read `works` on the phone on 16 Dec (chain-inbox WLD123); the runner's use of it has **not run anywhere**: it was type-checked for Windows and its rules are unit-tested on the Windows build machine.

**Nothing changes unless a variable is set** in the game's menu › **Environment…** (or app 1.4.22's presets):

| Variable | What it does |
|---|---|
| `LARP_F7_DIRECT=1` | The loose 4 MB windows of the game's memory are used in place. The smaller step: try it first |
| `LARP_F7_DIRECT=2` | The windows, and the game's buffers of 64 KB or more that begin on a 64 KB line: all of the 653 MB's kind |
| `LARP_F7_DIRECT_MAX_MB` | The most of the game's memory used in place, 1024 without it (0: no limit). Past it the runner keeps copies |
| `LARP_F7_DIRECT_MIN_KB`, `LARP_F7_DIRECT_MAX_HEAPS` | Buffers shorter than this keep their copy (64); the most heaps open at once (4096) |

- **It needs** the F7 Turnip with the host-memory import (**F7mem1k**; F7host1 has it too) and VKD3D-Proton `3.2-f7host5`. On another driver every request is refused, the runner keeps its copies and its log says so (the first refusals are logged with the host's result).
- **What it saves, honestly.** At most what the copies hold. A page used in place is pinned for the GPU, so it can no longer go to compressed swap; a GPU copy was pinned too, and the game's page beside it could be compressed. So the real gain is the copy minus what compression of those pages was saving, somewhere between a third of the figure and all of it [inferred]. The cap exists because pinned memory is memory Android cannot take back.
- **What keeps its copy:** memory that is not committed, read-only memory, a range of two kinds of pages, a buffer that begins off a 64 KB line, and private memory whose release the runner would not see. Each is counted by reason.
- **Before the game's memory is remapped, decommitted, reset or freed**, the runner lets the heap over it go. This is the part most likely to be wrong on a first run: a missed case shows as a wrong picture or a crash, not as a leak the eye can see.
- **How to read a run:** the first line is `direct: the GPU uses title memory in place (LARP_F7_DIRECT=1, untested)`. The session watch's minute line then holds `title memory used in place`, the same by kind (`in place: windows of title memory`, `in place: title buffers' copies`), `heaps open over title memory`, `direct refusals` by reason and `direct imports released` by cause. In Turnip's census the bytes move from `app` to `import` (10 MB in the 00:58 UTC run of 17 Dec without the switch: chain-inbox MRD29). The app's count of GPU memory in all may not fall, as pages used in place are still pinned for the GPU and most likely counted there [inferred; chain-inbox MRD12]: look for the gain on the `F7 mem` lines instead, as less RAM plus swap for the game's process and more available memory.
- **The way back:** take the variable out. Changing these variables does not make the pipelines again (they are not part of the warm manifest's identity).

## Patch 0006: smaller card heaps and windows, and the PC's memory in the log (f7.5)

The memory report's P2. Two sizes, each by variable, and five more figures in the log whether a variable is set or not.

- **`LARP_CARD_HEAP_MB=32`** (8 to 64): the runner's own buffer heaps on the card are this big instead of 64 MB (128 where the runner counts a card of 10 GB or more). Smaller heaps stand less empty; there are more of them. A buffer larger than a heap gets memory of its own, as one over 32 MB always did. The name and the scope are upstream's (Vodka 0.7.6).
- **`LARP_F7_WINDOW_KB=1024`** (1024, 2048 or 4096): new windows of the game's loose memory are cut on this size instead of 4 MB, so a small piece the game touches costs a smaller copy. Up to four times as many windows: on a phone that has hit the kernel's mapping limit before, this is the riskier of the two. It matters little once `LARP_F7_DIRECT` is on.
- **Always:** the card memory summary gains upstream's `ram_mb`, `committed_mb`, `pc_ram_free_mb` and `pc_commit_free_mb`, and the minute line gains the process's memory, the PC's free RAM, the commit left, the streamed arena's committed bytes and the texture pages given back.

## Patch 0007: streaming slows while the phone swaps in (f7.5)

The memory report's P6, the runner's half; the app's half is GameNative F7 1.4.21's pressure file. **`LARP_F7_BACKPRESSURE=1`** makes the runner read, once a second on a thread of its own, the one line the app writes (`LARP_F7_PRESSURE_FILE`, set by the app by itself for a LARP runner): `v1 seq=N age_ms=0 level=0..3 swapin_mbs=N …`.

- **Level 1:** far textures turn coarser one step sooner. **Level 2:** two steps, the streaming pool stops growing for a new scene, and each newly streamed piece waits up to 10 ms (250 ms in any second at most). **Level 3:** three steps, and waits up to 20 ms (500 ms a second).
- Nothing is refused and no budget is lowered: a refused hand-out is retried by the game tens of thousands of times a frame, and a pool held too small stalls a load.
- A file that stops changing for 3 s counts as level 0, so a file left by an earlier run, or an app that died, never holds the game back. Without the file the switch does nothing and says so.
- **It frees no memory.** It is meant to keep the game from asking for more while the phone is already paging: in the run of 16 Dec the swap-ins rose seconds before the frame rate fell to 0.4 fps [F7]. It may also do nothing.
- `LARP_F7_BACKPRESSURE_PACE_MS` (0 to 50, 20 without it) is the longest wait; 0 takes the waits out and keeps the rest. Each change is one log line: `back-pressure: level N (swap-in X MB/s, available Y MB): …`.

## Patch 0008: the fed graphics heap in place (f7.5)

The runner feeds one of the game's graphics heaps into a copy of its own on the GPU, page by page as the game writes: **174 MB** at minute 5 of the 22:03 UTC run of 16 Dec [F7; chain-inbox WLD120]. With the switch the GPU uses the game's own range and the feeding stops. It stands alone: `LARP_F7_DIRECT` need not be set for it.

- **`LARP_F7_DIRECT_HEAP=1`**: the heap in place. What shaders write through it is treated as today (it stays the GPU's business, nothing waits for it); the bytes are simply in the game's memory.
- **`LARP_F7_DIRECT_HEAP=2`**: the same, and every shader write is told to the rest of the runner when its submission lands. More exact, and it can make the two GPU queues wait for each other, because the game's views cover almost the whole heap. On a phone that lost its GPU device when one submission waited 2 s (17 Dec, chain-inbox MRL19), try 2 only if 1 shows wrong pictures.
- If the heap cannot be opened in place (it begins off a 64 KB line, the limit, the driver), today's feed stays and one log line says why. If the game remaps memory inside the heap afterwards, the runner cannot follow, and **the run ends by itself** with a line that says so (patch 0011).
- **How to read a run:** `direct: the GPU uses the fed graphics heap in place (LARP_F7_DIRECT_HEAP=1, …)`, then in the minute line `the fed heap is title memory in place` (1), `in place: the fed heap` (its bytes) and `fed heap in place: bytes not fed`.

## Patch 0009: streamed geometry in place where it can be (f7.5)

Each buffer the game streams geometry into gets a "piece", a copy on the GPU: **600 to 770 MB** in the runs of 16 Dec [F7]. **`LARP_F7_DIRECT_PIECES=1`** (with `LARP_F7_DIRECT` set to 1 or 2) gives a buffer no piece when the GPU can use its own pages: the buffer must begin on a 64 KB line, be 64 KB or longer, and lie on committed pages the runner has not given back. **Every other buffer keeps its piece exactly as before**, so the switch can take copies away and adds none.

- **How much it frees is not known**, and may be little: it depends on how many of the game's geometry buffers begin on a 64 KB line. The first minute's log decides: `streamed buffers given no piece, bytes` against `streamed pieces kept with the switch on, bytes`, and the reasons (`streamed pieces kept: not on 64 KiB`, `: short buffers`, …). If most are kept for being off the line, a later build has to place them inside larger in-place blocks.
- A buffer in place whose pages the game later takes back is served by an ordinary copy from then on (`fell back` in the figures).
- Nothing is copied back from the GPU into this streaming memory under the switch (a piece never was either), so memory the game has handed to another use cannot be overwritten.
- **Try it last.** The game frees and reuses this memory constantly while it streams; missing or wrong geometry, or a crash, means taking the variable out.

## Patch 0010: what a second reading found (f7.5)

An independent reading of patches 0005 to 0007 found no fault that crashes or corrupts, and two that cost: both are fixed here, with four smaller ones.

- **Pinned memory was under-counted.** A heap the runner had let go could stay pinned while one of the game's descriptor slots still held a buffer in it, and those bytes no longer counted against `LARP_F7_DIRECT_MAX_MB`. They now stay counted until the heap is really free (checked once a second). The minute line shows them as `in place: let go, still held`.
- **A window the GPU writes with no size known** was reported as written to its end, up to 4 MB, at every frame, which made other parts of the runner start over each time. Such a window now goes back to an ordinary copy for the rest of the run (`windows taken back for unsized shader writes` in the minute line). Windows the GPU only reads keep the gain.
- Smaller: the hook on the game's own free call, a second try when the driver refuses private memory, a lock held a little shorter, and the back-pressure's per-second cap on waits made exact.

## Patch 0011: what a third reading found (f7.5)

A second independent reading, of patches 0008 to 0010, again found no fault that crashes or corrupts in what it could follow, and two that had to be fixed before a first run. It read the code only; nothing was run.

- **A remap under the fed heap now ends the run.** With `LARP_F7_DIRECT_HEAP` on, the GPU holds the game's graphics heap for the whole run. If the game then maps other pages inside it, the GPU would keep writing the old pages, which are still the game's and may be in use elsewhere, and a save made afterwards would come from that memory. The runner now closes the game at the first such change, with the line `direct: the title remapped memory inside the fed heap while the GPU uses it in place; ending the run …`. Whether this game ever does that is not known: **if a run with `LARP_F7_DIRECT_HEAP=1` closes by itself, look for that line, take the variable out and leave it out.** `LARP_F7_DIRECT_HEAP_REMAP=go` goes on regardless and is not for playing with a save you care about. The same line can appear when the game closes down by itself; that is not a fault.
- **Geometry in place no longer makes the game's other work wait.** A streamed buffer in place that shaders write with no size known was reported as written whole at every frame. It is now treated as its copy was: the write stays the GPU's business (`unsized shader writes left to the card, streamed buffers in place` in the minute line).
- **`LARP_F7_DIRECT_HEAP` is on only at `1` or `2`.** Any other value (`off`, `false`, `0`) is off, with one line saying so; before, any value but `0` turned it on.
- Smaller: three slips in the book-keeping of streamed buffers in place (each ended in an ordinary copy, not in wrong bytes), the record of texture pages given back, and a test the build machine was not running.

**Left as they are, to read in the first runs:** the fix of patch 0010 takes a window back at the first shader that writes it with no size, so `LARP_F7_DIRECT=1` may keep fewer windows in place than hoped (`windows taken back for unsized shader writes` against `in place: windows of title memory`); with the fed heap in place most submissions wait where the feed did not, which costs frame time; opening the heap touches all of its 174 MB once at the start; and texture pages under a buffer in place stay committed until the game gives the block back (`loaded textures' pages kept under buffers in place`).

**Could not be checked by reading:** anything at run time; whether the kernel accepts one import over the heap's many mappings; and whether Wine starting a child process after an import makes the game's next write land on a new page while the GPU keeps the old one (private memory only) [inferred, from how Linux copies pages on a fork].

## Patch 0012: what each megabyte is, in the log (f7.6)

No behaviour changes: counters only, so the next runs can say where memory goes before more is built on guesses. Once a minute, beside the existing line, a second line begins `session watch: minute N, what each megabyte is:`. A figure at 0 is left out.

- **Copies of the game's memory** by kind (`buffer objects' copies`, `taken buffers' copies`, `other copies of memory the GPU owns`, `mirrored copies of title buffers`, `windows of title memory outside buffers`), each with its count, `bytes copied` and `their buffers' bytes`. The difference of the last two is what rounding each copy up to 64 KiB costs. Also by size (`copies of up to 4 KiB` to `copies of over 1 MiB`).
- **Streamed pieces:** alive, their bytes, `chunk memory no live streamed piece uses`, and with `LARP_F7_DIRECT_PIECES` the bytes kept as pieces by reason.
- **Command allocators and lists:** alive, free, made and reset, by kind; `oldest lease on a command allocator, frames`.
- **Pipelines:** `compute pipelines made and held` against `made and never dispatched`, the same for graphics.
- **Textures** by class: render targets, depth, unordered access, `block-compressed with a full mip chain`, the rest. The fourth is what a cap on the sharpest level could reach.
- **Pages:** a thread of its own (`larp-f7-pages`) asks Windows about a fixed sample of pages every 50 s and estimates how much of the game's arena is in RAM. It touches no page. `LARP_F7_PAGE_SAMPLE=0` turns it off.

## Patch 0013: four memory switches, all off until set (f7.6)

- **`LARP_F7_ALLOC_KEEP=N`** (1 to 1024; try 8). Every 5 s, command allocators that are reset, free and were not taken since the last look are released beyond N of each kind. Without it none is ever released. Read: `command allocators alive` should fall after a load and stay flat; `released since the start` growing every minute means N is too small.
- **`LARP_F7_PC_HEAP_MB=N`** (8 to 64; try 16). The heaps of upload, read-back and shared buffers in the PC's memory, and the three upload arenas, take that size instead of 64, 32, 32 and 16 MiB. Read: "upload, staging" in the memory line (144 MB at the menus [F7]) should fall; `PC buffers larger than a heap, committed since the start` should not climb every minute.
- **`LARP_F7_LAZY_COMPUTE=1`.** The game's 2,680 compute pipelines [F7] are made at their first dispatch, not all at the start. The dispatch waits for its pipeline and is never dropped. It acts only where the game's watchdog is known to be fed; elsewhere it stays off and says so. Expect stalls at first use of effects; run it first on a warm cache. Read: `compute pipelines not yet made` starts near 2,680 and falls slowly.
- **`LARP_F7_COPY_GRAIN_KB=N`** (1, 2, 4, 8, 16 or 32; try 4). A copy of one of the game's buffer objects is made its length plus 4 KiB on that grid, where before each was rounded up to 64 KiB: about 10,000 copies, most of them far smaller than 64 KiB, held 647 MB [F7]. It needs VKD3D-Proton to offer tight alignment (asked once; if it does not, nothing changes and one line says so) [doc]. Only copies with a buffer of their own are shortened. **`LARP_F7_COPY_GRAIN_OWNED=1`** adds the copies of memory the GPU itself writes; without it the line `rounding the smaller grid would save of the GPU's own` shows what it would be worth, at no risk. Read: `rounding saved against 64 KiB`, and "title memory copies" among the card's pools.

## Patch 0014: streamed buffers off the 64 KiB line, in place (f7.6)

**`LARP_F7_DIRECT_SPAN=1`**, with `LARP_F7_DIRECT` (1 or 2) and `LARP_F7_DIRECT_PIECES=1`. Patch 0009 serves a streamed buffer in place only when it starts on a 64 KiB line; in the run of 17 Dec 03:30 UTC that left 4,458 buffers as copies beside 3,567 in place [F7]. With this switch such a buffer is served through the 64 KiB lines that hold it. Two buffers that share a line cannot both have a heap, so the second keeps its copy (`spans refused: a heap open over part of the span`), and a span whose extra bytes are more than half the buffer is refused. **It may gain little, and it is the last switch to try.** Known gap: a neighbour buffer inside a span's extra bytes that shaders write is written in the game's memory itself, not in a copy.

## Patch 0015: what a reading of 0012 to 0014 found (f7.6)

Two independent readings, of what runs with nothing set and of each switch when on. Neither found a crash or corruption; neither ran anything. Fixed here: a warning that could write ten lines a second while the streamed budget is full; the page sample used new pages each pass, which made its figure jump by about 80 MB; the counters said 64 KiB for a shortened copy; `LARP_F7_LAZY_COMPUTE` could let the game's own 30 s watchdog fire where nothing feeds it; a span could pin more than it saved. The counters moved to a line of their own so the old line keeps its length.

## Patches 0016 to 0018: where a frame's GPU time goes, and smaller queue calls (f7.6)

**Why.** In the world one kernel submit a frame held nearly all the GPU time: about 750 ms on a cool phone, about 1,800 ms on a hot one, where it passed the kernel's 2 s limit and the GPU device was lost (the driver session's runs of 17 Dec 04:38 and 04:57 UTC [F7]). The frame line's "ms on the GPU" is not GPU time: it is how long the game's threads waited for their work to land.

- **`LARP_F7_GPU_TIMES=1`.** Each list the runner sends takes timestamps of the GPU's clock where its work changes kind (another set of render targets, another compute program, one of the runner's own passes). Beside the frame line, every 5 s: ms a frame by kind (the game's draws, its compute, its copies, each of the runner's passes, unattributed), the three heaviest lists with their draws and dispatches, each queue call with the lists it carried and its time, and the frame's span from first to last timestamp. Times are between timestamps; the copy queue's lists take none. Timing costs frames: compare fps with and without before trusting absolute numbers.
- **`LARP_CARD_TIMES=1`** is older and in every build (f7.5 too): the heaviest forty kinds by program and pipeline. On this phone trust it for compute programs and the runner's passes; its split of drawing by pipeline may be wrong, as the GPU renders in tiles.
- **`LARP_F7_SUBMIT_LISTS=N`** (1 to 64; try 4). A queue call of more than N lists is sent as consecutive calls of at most N, in the same order, so one kernel submit no longer carries the whole frame. It cannot cut one heavy list: the timer's per-call line shows whether the long submit is many lists or one.

## Patch 0019: a probe for six ray-tracing programs (f7.6)

**`LARP_F7_DROP_WALKS=1`** drops the dispatches of the six programs the log names with "runs with its walks"; `=<hash>,<hash>` drops only those named. On this phone they walk nothing: every ray is translated as a miss (`rt_miss=true` in the log), so **this is not expected to help.** It only shows what those programs cost, one a run. Nothing is cleared, so shadows, reflections and indirect light may show old memory: not for playing.

## Patches 0020 to 0022: the two heavy compute programs, named and probed (f7.7)

**Why.** `LARP_CARD_TIMES=1` on the phone named what fills the long submit: two compute programs, `VT-1` (323 to 377 ms) and `VT-2` (328 to 368 ms), one dispatch a frame each, about 700 of some 880 ms (the driver session's runs of 17 Dec [F7]; chain-inbox MRD50, MRD51). With both left out by `LARP_SKIP_PIPELINES` the world ran 2.0 to 2.8 fps against 1.0 to 1.3, with no new fault on screen. The runner's code does not say what the two are: neither is in any of its tables.

- **0020, `LARP_F7_PROGRAM_INFO=<hash>,<hash>`** (add `,top` with `LARP_CARD_TIMES=1` to take the heaviest by themselves). At a named program's first dispatch, and then at most once every 10 s while something changed, one line of facts: its name where its file holds one, its thread-group size, whether the dispatch is direct or from a record in memory and how many groups that record reads, its instruction, block and loop counts (a loop that does not count to a literal is cut at 4,096 rounds: two nested ones run 16 million rounds a thread), the flags of its translation, every buffer and texture bound to it, and `host container fnv1=…`, which should be the name VKD3D-Proton and Turnip give the same shader. Facts only, no code.
- **0021, `LARP_F7_DISPATCH_EVERY=<hash>:<n>`** (n 2 to 60) runs a named program in one frame of n; **`LARP_F7_DROP_PROGRAMS=<hash>,…`** never. Both are probes for the frame-rate figure, **not for playing**: what the program would have written is old where the game keeps the target and arbitrary where it does not, and the runner cannot tell which. `LARP_F7_DROP_PROGRAMS` is the same test as `LARP_SKIP_PIPELINES` without the slow start that follows a change of that one.
- **0022, `LARP_F7_GUARD_DISPATCH=1`** or `=<hash>,…` sends indirect dispatches that would run exactly as the game's record says through the runner's existing clamp (a dimension over 65,535 groups is cut, a dispatch over about a million groups runs empty). **Set it only if** 0020's line for a heavy program reads `indirect dispatch, executed as the title made it, not clamped` with a group count far above what its textures hold; with a `direct dispatch` it does nothing.

## Patch 0023: what a reading of 0016 to 0019 found (f7.7)

- `LARP_F7_GPU_TIMES=1` can change the frame it measures: its timestamps stop VKD3D-Proton from carrying a render pass from one list into the next, which on this GPU is a store and a load of the targets at each boundary. Its start line now says so, and the 5 s line counts it as an upper bound. **Prefer `LARP_CARD_TIMES=1` for the question "which program".**
- `LARP_F7_SUBMIT_LISTS` now keeps the queue's order at five places that sent helper lists without it; its start line says to try a large N first (32, then 16), as a cut between two lists that share a render pass costs a store and a load.
- `LARP_F7_DROP_WALKS` drops dispatches only (it also dropped draws). Lists that land after their frame was summed are counted apart, and every figure of the 5 s line uses one divisor.

## Patch 0024: the stand-in lighting passes, counted by role (f7.7)

Always on, three figures on the minute line: how often the runner's stand-in for indirect light ran, was skipped while its passes were still being made, and was skipped with its passes made, each behind a role (Resolve, Radiance, Air, Alpha, Miss; corrected 21 Dec: there is no Specular role). A run on the phone with `LARP_AMBIENT=0` and `LARP_AMBIENT_SPECULAR=0` still showed the coloured speckle (17 Dec 06:46 UTC [F7], on f7.6 at about 1 fps, judged by eye before view class, twins and the guards), so it was taken for not its cause; the census has never been run with the stand-in on. Both variables stayed at 0 in the container from then on. To turn it on again as the automatic start does, take both out (or set `LARP_AMBIENT=0.72` and `LARP_AMBIENT_SPECULAR=0.75`): one slower start, no re-translation. `LARP_AMBIENT=0` alone leaves the reflection part on and makes every role read "skipped ... (views not validated)".

## Patches 0025 to 0032: the fixes the evidence of 17 Dec calls for (f7.8)

- **0030, on by default: the two runaway programs are bounded.** `VT-1` (the first virtual-table update) and `VT-2` (the second virtual-table update) read their group counts from records written on the GPU that asked for far more work than anything holds: about 900 ms a frame each. Through the runner's clamp they took 4 ms each, the picture unchanged and no device lost in 470 s (the other session's run of 07:35 UTC [F7]). They now go through the clamp unless `LARP_F7_GUARD_DISPATCH=0`; `=1` or other hashes replace the default.
- **0029, `LARP_F7_MISS_WALKS=1`: the six ray programs run as "the ray hit nothing" instead of being skipped** (RAY-1, RAY-2, RAY-3, RAY-4, RAY-5, RAY-6). Skipped, their outputs (what each pixel's ray hit, and shadow masks) are never written and hold whatever the memory held: the likeliest cause of the coloured speckle. With it set the game writes its own empty result. It changes how those six are translated: the first start after setting or removing it is slower once.
- **0032, `LARP_F7_MESH_COMPACT=1`, then also `LARP_F7_MESH_CULL=1`: the mesh-shader stand-in draws only real triangles.** Until now it draws every triangle slot a mesh program could use, the unused ones off-screen, so the GPU runs vertex work for all of them in every screen tile. COMPACT finds the real ones in three small passes, keeps their order (no flicker) and draws only those; CULL also leaves out triangles wholly off-screen or of zero area, which the GPU would discard anyway. Every 5 s a `mesh_emu/f7` line says how many were declared, real and drawn. Costs about 256 MB more GPU memory while set. Its three small GPU programs are compiled on the phone at the first use; if that fails a line says so and everything is drawn the old way. No slower start.
- **0031, `LARP_F7_F64_AS_F32=1`: the water's two programs are no longer refused.** `WATER-1` and `WATER-2` (the water's light through its volume) sum double-precision numbers, which this phone's driver cannot run, so they never ran. With it set the sum is done in single precision. It changes their translation: one slower start after setting it.
- **0026, `LARP_F7_PROGRAM_INFO`** now also reads back the record the GPU used and prints its real group counts. **0027, `LARP_F7_WHO_WRITES=<address>[,…]`** names every program, copy or upload that writes an address (up to 8; `<address>+<length>` for a range). **0028** names every dropped indirect execution by program and reason, beside the frame line. **0025** fixes what the reading of f7.7 found: `LARP_F7_GUARD_DISPATCH=1` no longer charges one budget, a program left out by `LARP_F7_DISPATCH_EVERY` can no longer be lost for a whole load, and a dropped program implies the guard on what reads its records.

**Any change to the translator makes the first start of a new build translate every program again, once, whatever is set:** f7.8's first start is slow. Do not judge it.

## Patches 0033 and 0034: the world's compiles named, saved at once, and counted (f7.9)

The owner's 16:20 run of 17 Dec (f7.8, F7mem7names) reused the pipelines saved at 16:10 (stalls on the critical path fell from 433 to 146 and from 312 s to 53 s), but the first world frame still waited on about 80 very large compute programs, compiled one at a time (`background=1`).

- **Every `pipeline: stall on draw/dispatch` line now gives `programs=`**: each program's hash, `vkd3d_hash=` (the hash VKD3D-Proton's build 7 and Turnip F7mem7names name it by, as the `shader replaced` lines give it; `-` before its host pipeline is made) and its name where one is found in its bytes. The driver session can then tie each slow compile to its shader without matching times.
- **The blob counts line is said at info** (`pipeline blobs since the start: …`): after each save of the creation list (at most every 20 s) and at a clean end. `written`, `queue_now` and `not_kept_no_room` say how many compiled pipelines reached disk. A quick-menu exit kills the process, so the end line is missing there; the last 20 s line stands in for it.
- **0034: a pipeline that took 500 ms or more to make is written to storage at once**, on the thread that made it, past the writers' queue. The driver session's reading of the 16:10, 16:20 and 16:36 runs: the same 18 compute pipelines were compiled in all three, among them the five that took 120 s of the 158 s at 16:36 (`P-01` 38.9 s, `P-02` 35.0 s, `P-03` 17.0 s, `P-04` 14.8 s, `P-05` 15.1 s; 79,000 to 85,000 instructions each). They were made on the title's own thread, whose blob is dropped when the writers' queue has no room, and the quick-menu exit kills what is queued. Each is now saved the moment it is made, with an info line `pipeline blobs: a pipeline that took long to make, written at once (f7.9)` (the first 64). The second start on f7.9 should then load them instead of compiling them.
- **No new switch for the one-at-a-time compiles:** `LARP_IN_WORLD_PIPELINE_WORKERS` already sets how many pipelines compile at once in the world. With it unset the runner takes the phone's 8 cores over 6, that is 1. `3` compiles three at a time, with three times the compile memory: try it once a warm-up has saved what it can, and stop if memory runs out.

The translator is unchanged, so f7.9's first start does not translate everything again.

## Patch 0035: where the world's long compiles fall (f7.10)

Run 17:27 (f7.9) loaded 3,527 pipelines from their blobs, none slower than 36 ms, yet 49 makes took 500 ms or more (214 s, 210 s of them the reflections' hit-shading passes), each ending at the millisecond of a Turnip compile of an 80,000-instruction compute shader. VKD3D-Proton's compute create is one synchronous call, so the compile is not inside the 36 ms create the runner times: it is a second create of the same shader, or work done outside that call. Behaviour is unchanged; two info lines say where:

- `pipeline blobs: a host pipeline create took long (f7.10)`: every create of 100 ms or more (the first 400), with its name, kind, how it was made (with its blob, or no blob, refused and so on), its ms and the thread. The line's time is the end of the call. Read it against Turnip F7mem9b's `CS key K compiled in N ms from entering vkCreateComputePipelines` line (its time is the end too; Wine thread names, not Linux tids, so match by time to the millisecond).
- `pipeline blobs: created again, a pipeline of this name was created before in this run (f7.10)`: a pipeline created a second time (a retry, a variant, a second make), the first 200.

The stall line of f7.9 carries `programs=` with the vkd3d hash and name; its time is the end of the wait and its `ms` the length, so the start is known too.

## Patch 0036: a stall divided, and paging counted (f7.11)

The 21:13 run (f7.10, F7mem9c, `VKD3D_F7_CMD_RECYCLE=8`; a warm start, so void for speed) had a 4,471 ms stall on the first allocator generator with no compile, no slow create and 2.7 GB of swap-in in that half minute. The stall timer covers the whole host build (translations, root signature, description), the blob's file read and the create. Behaviour is unchanged; each `pipeline: stall on draw/dispatch` line (50 ms and over) now also carries `read_ms` (the blob reads), `create_ms` (the creates) and `major_faults` (this thread's major page faults across the wait, read from `Z:\proc\thread-self\stat`, field 12; `-` off Wine). What is neither read nor create is the build and the waits for others: `ms` minus the two. Page faults prove paging directly: a stall of seconds with `major_faults` in the hundreds or more was waiting on storage.

## Patch 0037: the allocators holding leases, named (f7.11)

The 21:29 run (f7.10, `VKD3D_F7_CMD_RECYCLE=8`): Turnip's live command buffers still rose, from 1,657 to 2,927 over 200 s (324 MB of command-stream memory, against 900 MB with no cap). Direct allocators alive went 23, 94, 117, 152, 167 over the first five minutes and the allocators with a list's lease out 18, 83, 65, 83, 98, the oldest lease 3,481 frames. The cap cannot touch a leased allocator's buffers. Once a minute an info line, `command allocators with a list's lease out, by age, and the oldest (f7.11)`, says how many are leased, in four age bands (1 frame or less, 2 to 30, 31 to 600, over 600), and for the oldest five their kind, age, leases, whether a thread still holds them, whether one is recording, and the name of the thread a list was last opened from. A band of young leases says lists in flight; old ones say lists that never land or are dropped, and the thread says whose.

## Patch 0038: indirect records that count threads (f7.12)

The 22:15 run (f7.11, a cool start): the records of the second virtual-table update (`VT-2`) and the first virtual-table update (`VT-1`), both 32 threads a group, read back as 27.8 to 29.8 million in x (multiples of 256), with y and z 1. The console's single-pass dispatch signature, type 105, keeps its flags in the signature, and the runner reads none of them: it runs every type-105 record as group counts. A direct `DispatchX` with `COMPUTE_DISPATCH_INITIATOR.USE_THREAD_DIMENSIONS` (bit 5) counts threads, and the runner divides those by the group size. If the indirect records count threads too, the counts mean about 870,000 to 930,000 groups. The dispatch guard cuts x to 65,535 groups, so about 7 % of the irradiance cache's page table is updated each frame, a possible cause of the coloured dots around lights in dark rooms. Unconfirmed: the signature's fields are not yet read.

- Every type-105 command signature is now said once at creation, at info, whatever the switches: `command signature (f7.12): stride …, arguments [105: 0x… 0x… 0x…]; counts threads by its fields: true|false`. On f7.11 the same comes from `LARP_LOG=info,larp_gpu::signature=debug` ("command signature: created").
- **`LARP_F7_INDIRECT_THREADS=1`** (off by default, untested): an indirect dispatch through a type-105 signature with bit 5 (`0x20`) in a field counts threads. **Or name programs by hash** (`VT-2,VT-1`): their indirect dispatches count threads whatever the signature says. A dispatch of one record and no count buffer then runs from a copy that a small pass of the runner's own writes on the card: each count divided by the program's group size, rounded up. A program with a group base runs in up to 16 parts of 65,535 groups in x (about 2^20 groups, the clamp's own bound), each part's first group set as the direct path sets it. A program without a group base runs in one part, x cut to 65,535. The dispatch guard does not see such a dispatch. Lines: `indirect threads (LARP_F7_INDIRECT_THREADS, f7.12, untested)` once at the start, each program's first converted dispatch, and a warning once for each reason a dispatch is not converted.
- The pass compiles from HLSL with D3DCompile at its first use (no blob). Its source was compiled to SPIR-V with glslang's HLSL front end here, and its arithmetic is checked in `f712_` tests (27,787,264 threads of 32 are 868,352 groups: 13 parts of 65,535 and the rest).

## Patch 0039: a discarded pooled render target cleared first (f7.13)

Ported from LumeGX-RDNA1 (GPL-3.0; its baseline of vodka issue #4307, commit 2301dba): render targets that share the alias pool hold, after the title discards them, what another member last wrote there. A pass that reads before it writes every texel then shows those bytes: blocks of another pass's colours. LumeGX saw green and yellow blocks and dark blocks over water; the phone has shown white square blocks and coloured speckle. Our runner passes the title's discard through unchanged and clears nothing.

- **`LARP_F7_ALIAS_CLEAR=1`** (off by default, untested): on a direct list, a pooled, typed, single-sample 2D or 3D texture that may be a render target, discarded straight into a read layout, is moved to render target, cleared to zero (each mip and slice of the barrier's range) and moved on to the layout the title asked for. `2` (LumeGX's wider mode for unordered-access and typeless textures) is not in this build and acts as `1`. Lines: one at the start; the first 20 cleared textures once each (format, size, mips and slices); textures and views cleared on the session watch's minute line.
- **`LARP_F7_ALIAS_OWN=26`** (f7.57, patch 0118; off by default, untested; a memory arm, not a colour arm: the phone runs with `LARP_ALIAS_SHARE=0`, no pool at all, since 17 Dec): an alias-pool member whose host copy is a texture in a listed DXGI format (a comma list of format numbers; 26 is R11G11B10_FLOAT) shares host memory with no other member, on the placed and the tiled layout alike; the title still has it share its pages. Upstream Vodka 0.7.1 does the same for R11G11B10 by default, because a whole-page overlap can destroy the previous frame's scene colour; our v0.8.5 base (Vodka 0.7.0) keeps only the RGBA32F shoreline pair apart. It costs the members' sizes in memory. Lines: one at the start naming the formats; one a layout with how many members and how many MB. Runtime only: no re-translation and no warm-list rebuild.
- **`LARP_F7_FORMAT_PROBE=safe`** in f7.57 (patch 0119) also tries 8- and 16-bit unsigned views through programs that declare float, as the hand-written replacement passes do: a gather (linear static sampler) and a load of an `R8_UINT` view, stores of `asfloat(word)` into `R8_UINT` and `R16_UINT` views and into an `R32_UINT` view (the control 0x3F800000), and a load of an `R16_UINT` view; each stored value is read back by a copy, through a `uint` view and through a float view. Five lines starting `format probe (LARP_F7_FORMAT_PROBE, f7.57):`, each "N of M exact" with any value that came back different and a verdict (bits, converts, mixed, not run). Start only, log only. `LARP_DENORMALS` does not reach these programs (it sets the CPU's mode for title threads), so they run once.
- **Mesh groups past the cap** (f7.57, patches 0122 and 0123, from the fps session; no switch, log only): the mesh emulation's prep programs count the groups of an indirect draw past one chunk's capacity (those are not drawn). A line about once a minute: `mesh emulation: groups past the cap N (draws cut M) ...`, with how many caps the cut draws asked for (up to 2x, 4x, 8x, more) and the run's totals; read back at most every 5 s, with or without `LARP_F7_MESH_COMPACT`. Zero in a dense city view means the cap never cuts on the phone.
- Cost: one clear for each view, an estimated 0.03 ms for an RGBA16F target at 640x368 and 0.13 ms at 1280x720; how many fire a frame is what the minute line says. Risk: a clear zeroes live bytes wherever the pool's rule that members overlap only when they share no live page fails.
- Read for the port, not ported: LumeGX's `LARP_RT_MISS_SCALE` and `LARP_RT_FINITE`, as our no-ray-tracing Miss stand-in already rewrites that whole image with a finite neutral level.

## Patch 0040: the virtual-table records cut to the signature's 60,000 (f7.14)

The 23:10 run of 17 Dec (f7.13 with `LARP_F7_INDIRECT_THREADS` on the two programs; a warm start): the title's only type-105 signature is stride 12, `[105: 0x0 0xea60 0x0]`. Its middle field is 60,000, a round number and not a flag word; bit 5 of it is what passed 0038's thread test. Converted to their full 27.8 to 29.8 million threads, the two programs cost 40 to 66 ms each a frame, and the picture filled with dense coloured noise (saturated purple and green). Dropped, they left the dots; clamped at 65,535 groups (2.1 million threads), the dots too. More work made it worse, so the console most likely runs far less than the record's count: at most the signature's 60,000.

- **`LARP_F7_INDIRECT_CAP=threads`** (off by default, untested): a dispatch of one record and no count buffer through a type-105 signature whose middle field is not 0 has its record's x cut to that field on the card, then divided by the program's group size, rounded up: 60,000 threads, 1,875 groups of 32, one part. **`groups`**: cut to 60,000 groups, not divided (close to the clamp's 65,535, so most likely no change: a control). Add `:` and programs' hashes to take only those, e.g. `threads:VT-2,VT-1`; with none named, every dispatch through such a signature is taken. It takes the place of `LARP_F7_INDIRECT_THREADS` for the dispatches it takes, and the dispatch guard does not see them. The program's first converted dispatch is said with its cap and whether it divides.
- The pass is 0038's, with its sixth constant now the cut (all ones: none); its source still compiles to SPIR-V with glslang's HLSL front end, and `f714_` tests check the arithmetic (a record of 27,787,264 cut to 60,000 threads of 32 is one part of 1,875 groups).

## Patch 0041: a written cut for named programs, and the signature said (f7.15)

The 23:42 run of 17 Dec (f7.14 with `LARP_F7_INDIRECT_CAP=threads` on the two programs; a cool start) took none of their dispatches: no conversion line, and every program-info line of the two read the guard's "from a clamped copy of its records". So their signature's middle field was 0: they most likely dispatch through the plain type-2 signature, which is stride 12 like the type-105 one, so the stride could not tell them apart.

- **`LARP_F7_INDIRECT_CAP=threads:<n>`** or **`groups:<n>`**, then optionally `:` and programs' hashes (off by default, untested): a named program's dispatches of one record and no count buffer are cut to `n` on the card, **whatever their signature**, then run as 0040 runs them. E.g. `threads:60000:VT-2,VT-1` is f7.14's arm A as it was meant: 60,000 threads, 1,875 groups of 32. With no program named, a written cut takes type-105 dispatches alone. Without a number it is f7.14's switch, unchanged.
- **`LARP_F7_PROGRAM_INFO`'s indirect line names the signature**, as `signature [2: 0x0 0x0 0x0]` (type, then its three fields; 105 is the console's single-pass dispatch), after the count buffer.
- The cap's start and warning lines lose the runs of spaces f7.14 left in them. `f715_` tests check the parsing and that a written cut takes a named program through a type-2 signature.

## Patch 0042: a named program's views read back from the card (f7.15)

`LARP_F7_PROGRAM_INFO` read a view's first words from title memory only, which is stale where the card owns the buffer, and read the card's copy only of an indirect record. The 23:42 run's writers of the virtual-table records (the four argument generators, `FirstFrameClear` and `ResetVirtualTable`) are direct dispatches into a buffer the card owns from its creation, so their counters were out of sight.

- **With `LARP_F7_PROGRAM_INFO` naming a program** (no new switch), at each look at it (its first dispatch, then at most once every 10 s), the first four words of each of its buffer views (UAVs, SRVs, CBVs; at most 12; textures skipped) are copied on the card right after the dispatch, direct or indirect, and said once the list has run: `program info (LARP_F7_PROGRAM_INFO): <hash> views read back after the dispatch: r2+0 UAV at 0x...: 0x3 0x1a80000 0x1 0x1; ...`, then the frame and whether the dispatch was direct or indirect. A view with no host copy says `not read:` and why.
- Not read: texture views, views picked from the heap by a computed index, root SRVs in the layer's upload block; a CBV is read from the title buffer's host copy, not from a scratch copy the bind may have used. Three `f715_` tests check the line and the words.

## Patch 0043: root constants said with their values (f7.16)

The 00:39 run of 18 Dec (f7.15, the views read back) found the first virtual-table update's record x is `0x1C00000` plus 256 times a counter the first allocator generator (`ALLOC-A`, eight dwords of root constants) keeps in a UAV: most likely an end offset where a count is meant. `LARP_F7_PROGRAM_INFO`'s line said only how many dwords a root-constant slot has; it now says the first eight values in hex, as the title set them, at each look (`r2 constants of 8 dwords: 0x0 0x1c00000 ...`; ` ...` where there are more). CPU-side, no new variable. An `f716_` test checks the text.

## Patch 0044: views read back whole, up to 1 KiB each (f7.17)

The 00:39 run's logs (the driver session, 18 Dec): the generators bind no buffer near 28 MiB. The two allocators bind a 560-byte constant view at `0x9a2dcfba0` (r1+16) and an 88-byte counter view (r1+8), of which f7.15 read four words each, so the base of `0x1C00000` is most likely in the rest of them, in the root constants (0043) or a literal. With `LARP_F7_PROGRAM_INFO` naming a program, each of its buffer views is now copied whole on the card after the dispatch, up to 1 KiB (its length and its copy's room, in whole words; a root view, whose length is not known, still four words). The summary line is as before, and each view of more than four words gets a line of its own with every word in hex: `program info (LARP_F7_PROGRAM_INFO): <hash> view r1+16 CBV at 0x9a2dcfba0, 560 bytes: 0x0 0x42820000 ... (frame N; read back after the dispatch, whole up to 1024 bytes)`. The read-back buffer grows from 256 bytes to 12 KiB per named program. `f717_` tests check the lengths and the line.

## Patch 0045: the shader save by hash, and a disassembler of saved programs (f7.17)

For the owner's diagnosis of the eight programs behind the speckle (their decision, 18 Dec): the saved files are the title's code and are kept only in the owner's private repository, **never in this one**; here only plain descriptions of what a program does.

- **`LARP_SHADER_SAVE=<folder>`** (upstream's switch) writes each shader, at its first translation in the run, as the title gave it (`<hash>.<stage>.cdxil`) and as translated (`<hash>.<stage>.dxil`). **`LARP_F7_SHADER_SAVE_ONLY=<hash>,...`** (new) limits it to the programs named (16 hex digits each, commas between); a value that is not understood writes nothing and warns once, so a typo never writes thousands of files.
- Both are now runtime-only for the warm manifest, so a save run keeps the warm start: saving changes no translation, no pipeline blob and no cache key.
- **`crates/larp-shader/examples/f7_sp3.rs`**: `cargo run -p larp-shader --example f7_sp3 -- <file.cdxil>...` prints each console program in a saved container (stage, wave size, VGPRs, root parameters and the user SGPRs they arrive in, the descriptors it reads) and each instruction in AMD's SP3 syntax with its byte offset and dwords. It builds on Linux (checked); it has not yet read a real saved file. The `.dxil` files read with `dxc -dumpbin`.
- An `f717_` test checks the hash list.


## Patches 0046 to 0054: the colour fix's switches and a full diagnosis run (f7.18)

The 01:01 run of 18 Dec (f7.15, `groups:2048` on both virtual-table programs) converted both and the coloured speckle stayed: with the drop and the clamp before it, no count of those two programs changes the speckle, so they are not its cause (WLD156). What every logged run had in common, and no test has changed: the title's FSR upscaler (the host's FidelityFX 3.1.6, Performance, HDR, auto exposure), and, on this phone, no barycentrics, so the runner reads each barycentric as the constant 1/3 and each vertex's own value as the interpolated one. The runner family's forks traced the same "white dots indoors" on the two other kinds of card without barycentrics (RDNA1, Pascal) to those reads and to the reflection passes that shade hits on a host without ray tracing (WLD158). f7.18 adds a switch for each, all off by default; exact barycentrics need no build (`LARP_EMULATE_BARYCENTRICS=1` works on f7.15 and f7.17 already).

**The colour switches**
- **`LARP_F7_FSR_GUARD`**: `count` checks, before every FSR frame, how many texels of FSR's colour input are NaN, infinite, negative or brighter than 65504, and how many motion vectors are NaN or infinite; a line at most every 10 s (and at the first frame with any), a summary each minute; it changes nothing. `1` also gives FSR cleaned copies (bad colour values 0, colour clamped to 0 to 65504; bad motion vectors 0); the game's own textures are not touched. `2` also cleans FSR's output where its format allows. About 0.1 ms a frame at 640x368 [estimated]; if anything cannot be made, the log says so once and FSR runs as before.
- **`LARP_F7_FSR_VERSION=2.3.4`** (or `3.1.6`): asks AMD's runtime for that FSR version when the game makes its FSR context; the context line's `runs=` says what runs and `asked=` what was asked. A name the runtime does not offer is said once with what it offers; a version it refuses is made again without the pin, so the picture keeps its upscaler.
- **`LARP_F7_RT_RESOLVES=0`** and **`LARP_F7_SSR=0`** (each on its own; only on a host without ray tracing, which the start line confirms): the reflections' hit-shading passes (which here only repaints old hit buffers, and about 210 s of slow compiles on a first start) and the opaque surfaces' screen-space reflections (the opaque reflection pre-pass, the screen-space reflection resolve; water keeps its own) are left out: their pipelines are never made and their dispatches are dropped and counted on the minute line. Reflections may look flatter.
- **With `LARP_EMULATE_BARYCENTRICS=1`**, the minute line counts the barycentric geometry stages made and the pipelines refused (a refused pipeline's draws are dropped), and names the first ten refused.

**For the diagnosis (the driver session's capture run)**
- **`LARP_SHADER_SAVE`** now writes every program at its pipeline's creation (`.cdxil`, the title's own) and at its translation (`.dxil`), each once, and `manifest.tsv` beside them: hash, stage, name, both sizes, the host's `fnv1` and the root signature's identity, one line per creation (the last per hash wins). `LARP_F7_SHADER_SAVE_ONLY` narrows it as on f7.17. The files are the title's code: **never commit them here**.
- **`LARP_CARD_TIMES`** adds, once a minute and when the window closes, the card's time by program summed over the whole run with its draws and dispatches (the top 200).
- **`LARP_F7_TARGET_WRITERS=1`**: each pixel program's render targets (format, size, whether presented), said once per pair, and the top 50 by draws each minute. Draws only.
- **`LARP_F7_MESH_LIVE=1`** (with `LARP_F7_MESH_COMPACT=1`): every 10 s, how many of the compacted mesh items' declared primitives were live, with p50 and p90 per item. The 01:16 run's compaction cost as much as the raster it saves, as its passes are sized by the declared maximum (47 to 380 million slots a frame): keep compaction off until this says how much is live.
- **`VKD3D_SHADER_DUMP_PATH`** no longer re-keys the warm manifest (VKD3D-Proton compiles every program again from its DXIL when it is set, so the dump is whole).
- **A crash report** now carries the code bytes around the fault and around the title's first four return addresses (at most 32 reports a run).

None of these variables costs the next run its warm start, except `LARP_EMULATE_BARYCENTRICS`, which changes translation. The `f718_` tests check the parsing, the lines and the arithmetic; the FSR guard's HLSL passes glslang's HLSL front end and spirv-val. A review of the whole diff found no high-severity fault; its two fixes are 0054.

Two limits of `LARP_F7_MESH_LIVE`, from the review: a host list the title runs again without a reset can spoil one sample's line, and a sample is said only at a compacted batch of a later frame, so a line can come late. Neither changes the picture.

## Patches 0055 to 0059: the colour census (f7.19)

Exact barycentrics, FSR and the two virtual-table programs are all ruled out as the cause of the coloured speckle (the 01:27 run with the upscaler off, the 17:25 run with `LARP_EMULATE_BARYCENTRICS=1`: both kept the dots). Rather than guess a fourth time, f7.19 counts where in a frame bad texels first appear. It changes no texel.

- **`LARP_F7_COLOUR_CENSUS=1`** (unset, empty, `0` or `off` is off, one `OnceLock` read a hook): counts NaN, infinite, negative, over-65504 and over-a-bright-limit texels (`LARP_F7_COLOUR_CENSUS_BRIGHT`, default 1000) at these points: after the ray-miss pass, the spatial filter (not the Alpha one) and the opaque the temporal resolve (what each writes; the temporal resolve's packed R9G9B9E5 output is decoded); after the local exposure grid; after any program whose name holds a post-effect word (bloom, exposure, tonemap, lensflare, flare, lightshaft, godray, streak, luminance; a name match, not an identification); and the composite's float inputs before its draw (the composite pixel pass, a guess from the post-effect study, each input its own row). **`LARP_F7_COLOUR_CENSUS_AT=<name part>`** adds one more point for the programs whose name holds it.
- **Output:** a line at the first bad sample and at most every 10 s a point, a line a minute per point (frames sampled, frames with a bad texel, the most in one frame, format, size, last writer), and one summary line naming the first point in frame order that had any (or that none had). Cost about 0.02 to 0.05 ms a texture at 640x368 [estimated], at most 2 calls a point, 8 textures a frame. All three variables are runtime-only: the warm start stays.
- **What it cannot see:** finite but wrong values (all zero then means "a value fault", not "nothing wrong"); the main lighting pass and the bloom and auto-exposure passes are not identified by name in this codebase, so they show only through the composite's inputs, the name match and `_AT`. The composite's inputs are read by a compute pass in the title's pixel-shader state (fine on vkd3d-proton, [inferred]); the census's barriers can hide a race it looks for, so all zero with the speckle showing means suspect that.
- **Review:** an independent read of the diff found no blocker; its five fixes are 0059 (volatile descriptor tables, a call spent only on a countable texture, the shader kind from the bound host view's format, a bright limit under 1 refused, a failed pass kind switches off only itself). The `f719_` tests (pure ones and the shaders' FXC compile) run on Windows in CI; nothing has run on the phone.

## Patches 0060 to 0064: typed buffer views the translation declares as float on an integer view (f7.20)

The driver session read the saved shader code of the allocator programs (the allocator generators, hashes `ALLOC-A`, `ALLOC-B`, `ALLOC-C`) beside the host's compile and found that they read their count through a typed buffer view the translation DECLARES as float (`bufferLoad` `.f32`, SPIR-V `R32f`) while the bound view's format is `R32_UINT` (format 42, root slot 1, dword 8, the same 88-byte buffer for all three). Vulkan leaves that undefined and the Adreno 830 converts: a count `c` came out as `0x38000000 + (c << 13)` and the dispatch size as `0x1C00000 + 256c` (device logs of 18 Dec: `0x49f` gave `0x1c49f00`). The earlier `groups:2048` cut only hid it. The console hands the raw bits over. The same mismatch can sit anywhere the console code reads integer or packed data through a float-declared typed access, colour passes included; nothing yet says how far it reaches.

A design that declared every 32-bit typed access as uint was rejected after a read of the code: `buffer_load_format_*` takes its format from the bound descriptor at run time, so the translation cannot tell which accesses meet a 32-bit view, and declaring uint for all would break normalised, 16-bit, packed and sRGB views; a host-only remap of `R32_FLOAT` to `R32_UINT` moves the mismatch to float views; and `LARP_CLASSIFIER_UINT` (needed on AMD) broke the tiled shadows on an RTX 5060 [report], so a flip must be checked against the bound formats first.

- **`LARP_F7_VIEW_MISMATCH=1`** (runtime-only, off by default; log only): the translation records the component class (float, uint, sint) it declares at each fixed table place of each program (kept in the shader cache); at each bind that is compared with the class of the view the title's table holds there. Each mismatched place is said once, `r<slot>+<dword>` with the program's name and hash, up to 64 lines a run, and the minute line carries three figures. It cannot see views a program picks from the heap by index (probably the virtual-table programs), root views or replacement shaders.
- **`LARP_F7_UINT_PLACES=<hash16>:<slot>+<dword>[,...]`** (unset, empty, `0` or `off`: none; no default list): the typed buffer loads and stores at a listed fixed table place are declared uint (`bufferLoad.i32` and `bufferStore.i32`, the bits moved as they are; the host's format is not changed). The first use: `ALLOC-A:1+8,ALLOC-B:1+8,ALLOC-C:1+8` (the three programs' bound views read from the 17:25 run's program-info lines). The variable changes the shader code, so it is in the shader cache's key and the warm manifest's identity (not runtime-only): setting or changing it costs one cold start. Each listed place is said once at its program's first bind with a verdict (`applied`, `applied in part`, or `NOT APPLIED` with the reason, so a wrong place is never silent), and a readonly place whose view is really float says `the uint declaration is now the mismatch`.
- **Review:** an independent read found no blocker; its two fixes (a bind costs one `OnceLock` read when both are off; the key test fails if the places are left out of a program's key) and the cheap notes are in 0064. The first run of f7.20 re-translates every shader once because the translator's sources changed, even with both switches off.
- Not covered: a view picked from the heap, a root view, a replacement shader, and the general case (class bits in the table-list word, a translator-wide change) which waits on what the mismatch log shows.

## Patches 0065 to 0069: the bound buffers' GPU addresses, and the programs' containers from the cache (f7.21)

The owner asked for a log of the GPU addresses of the allocator programs' count and record buffers, so a page-fault address in Turnip's own report (F7fault1) can be matched to a named buffer. Log only; nothing here changes a view, a descriptor, a barrier or a dispatch.

- **`LARP_F7_BIND_VA=1`** (runtime-only, off by default; one `OnceLock` read per hook when off). It follows the programs `LARP_F7_PROGRAM_INFO` names, else `LARP_F7_SHADER_SAVE_ONLY`'s; if neither names one it says so once. For each named program, each time a bound buffer view changes at a root slot and dword: one line with the program's name and hash, `r<slot>+<dword>`, SRV or UAV, the title's address and size, the host resource's GPU address plus the view's offset (the address of the first element the shader reads), the host resource's size, the view's first element, count, stride and the host's format. Textures say `texture, no GPU VA`; where no host copy exists yet the line says so (it never makes or looks up a copy). Indirect executions of a named program, or whose record or count lies in a named program's UAV view, say the record's and the count's GPU address (or that the count is not passed). Bounded: once per program, slot, dword and address, 256 lines a run, then a count on the minute line. The last 32 bind lines are said again tagged `at loss` before the device-removed report, and the last 8 indirect ones separately.
- **Not covered:** which program wrote a record (it is linked to a program only by overlap with its UAV view: not proof), the mesh-emulation indirect path, and views a program picks by a computed index. Views in the fed heap and root views fall back to their copy's address, said as such.
- **Cache save:** with `LARP_SHADER_SAVE` and `LARP_F7_SHADER_SAVE_ONLY` set, the console container (`.cdxil`) of each named program found in `created-shaders.bin` is saved at the replay listing, so a warm start still saves it, with one line `shader save: from the cache: N of M named programs; not in created-shaders.bin: ...`. The gaps that left three named programs unsaved at 17:43 (a warm start never translates; a pipeline stream stops at the first unknown subobject; after one failed write later failures go unlogged) are in the builder's notes.
- **All programs:** with `LARP_SHADER_SAVE` set and `LARP_F7_SHADER_SAVE_ONLY` unset, the same export writes the `.cdxil` of EVERY program in `created-shaders.bin` (about 188 MB on the phone at 17:43) from one background thread (`larp-shader-save-cache`) that re-reads the file one record at a time, each through the creation save's lock (a program is written once a run), failed writes counted, with a start line and an end line `programs, MB, seconds, write failures`. Empty containers are neither saved nor counted; with `LARP_LAZY_PIPELINES=1` a line says nothing is saved from the cache. About 188 MB read and written [estimated; no write speed measured]; the shader files are the title's code: **never commit them here**.
- **Review:** two independent reads; the first found one blocker (the logger could make or replace host copies) and six should-fix items, the second two should-fix items (a stale address from before the fed heap, and an upload block's address varying each list), all fixed in 0066 and 0069; the all-programs export (0068) was written after the first read and was not itself reviewed apart from the second read's look at the named-programs form.

## Patches 0070 and 0071: VKD3D-Proton's shader override, and whether VISE loaded (f7.22)

- **0070:** `VKD3D_SHADER_OVERRIDE` keeps the warm start, like `VKD3D_SHADER_DUMP_PATH` (0050). VKD3D-Proton v3.2 (`libs/vkd3d/device_workarounds.c`) turns on `pipeline_library_ignore_spirv` for either variable, so no cached pipeline is reused over a swapped program.
- **0071:** VISE, the MIT script extender, is loaded as a stand-in `xinput1_4.dll` beside the runner. Under Wine that stand-in is skipped without a word. Wine's default order tries its own builtin first, and its `xinput1_4` has no prefer-native flag (Wine 9.0 source: `dlls/ntdll/unix/loader.c` `load_builtin` and `dlls/xinput1_4/Makefile.in`, read 18 Dec). The runner now says at start which `xinput1_4` it got:
  - `VISE: loaded`;
  - `VISE: its xinput1_4 proxy loaded ... but vise_core.dll is not in the process yet`;
  - `VISE: NOT loaded. The runner got xinput1_4 from ...`.
  - With no VISE files beside it, the runner says nothing.
- **`LARP_F7_VISE_ORDER=1`** writes Wine's per-program rule `HKCU\Software\Wine\AppDefaults\<runner exe>\DllOverrides`, `xinput1_4 = native,builtin`, once, under Wine, only when the proxy was skipped. Start the runner again after it.
  - The rule covers this one program, so GameNative's own overrides and the container's other programs stay as they are. That is why the runner uses it rather than a container-wide `WINEDLLOVERRIDES`.
  - A `WINEDLLOVERRIDES` entry for `xinput1_4` still wins over it, as Wine reads that variable first.
  - The proxy passes pad input on to Wine's own `xinput1_4` from `system32`. Under Wine that file is a stand-in, so Wine loads its builtin again there.
- The switch is runtime-only and keeps the warm start. VISE itself is a third-party DLL: build it from source or check it by hash, with the owner's word. Its files and notes go to the owner's private repo, never here.
- **Untested** on the phone.

## f7.23: the patches hold no title names (18 Dec)

All 71 patches were rewritten, at the owner's decision. Their added lines, tests, comments and messages no longer hold the title's program hashes, pass names or code offsets.
- Where the code picks a program by its hash or name (0030's default guard, the left-out passes, the colour census), it now compares a 64-bit FNV-1a digest, from `crates/larp-gpu/src/f7digest.rs`. The two sets of choices matched on 2,198 test names.
- The default guard's info line and the census and left-out start lines no longer print those names. Names taken from the running title still print.
- Six lines of upstream v0.8.5 code still show as diff context; that code is upstream's, unchanged.
- A digest is not a secret: a name found elsewhere can be checked against it.
- The patch file names and numbers are unchanged. Git history still holds the old patch text.

## Patch 0072: the shader save never holds the pipeline worker (f7.24)

The owner's 23:24 run of 18 Dec (f7.22, `LARP_SHADER_SAVE` set, `LARP_LAZY_PIPELINES=1`) sat 46 minutes on the loading screen. The title asked for its pipelines, and each one took Turnip 1 to 3 ms to make, yet about one pipeline came every 3 s. With the save on, every creation wrote its programs' files and a manifest line on the pipeline worker itself, into the phone's shared storage, before the next creation could start.
- Now the worker hands the shaders to a thread of their own, `larp-shader-save`. The shaders are shared, so nothing is copied, and the thread writes them.
- Once a minute, while it works, the thread says: `shader save (f7.24): N pipelines' programs saved in the last S s on the writer thread, T ms in all, M ms at most for one; W waiting, D left out so far (queue full)`.
- Past 4,096 waiting pipelines a creation's save is left out and counted, so the title never waits for the save.
- The files and the manifest are the same as before; only the timing moves.
- The run also started hot (thermal status 2, then 3), so its timings are void either way. Whether the save alone held it is decided by the next run's minute lines: a total near the run's length means it was.
- Untested on the phone.

## Build

`.github/workflows/f7-runner.yml` (by hand, **publish_release** for a download on the phone). Start a publishing run at the branch's head and push no workflow change while it runs: on 16 Dec GitHub refused the release of a run whose commit was no longer the head after another workflow file changed (run 5), and allowed it from the head (run 6). It follows the fork's recipe: `cgz12345/vodka-legacy` at `2a724bba` (tag v0.8.5), whose `tools/prepare-vodka070-full.py` merges `skuza-oss/vodka` at `8c65543e` and `ad61e457` (v0.7.0) into source tree `42ed93a2`; the patches here with `git am`; AMD's FidelityFX headers by the fork's `tools/fetch-ffx.ps1`; `cargo build --locked --release -p larp` on `windows-2025`. Before the pack it runs the patches' own tests (the loader's, the mapping counts, the pressure table, for f7.5 the rules of memory in place, the smaller heaps and windows and the back-pressure, and for f7.6 the counters, the four switches, the span, the GPU timer, the split and the walk probe, and for f7.7 the named programs' switches and the stand-in's counts; none needs a GPU) and checks that the program holds its build id and each patch's switch name (`LARP_LAZY_ZERO`, `LARP_F7_MOST_DROP`, `LARP_F7_ALIAS_TILED_WINE`, `LARP_STREAM_TOTAL_CAP`, the f7.5 names from `LARP_F7_DIRECT` to `LARP_F7_DIRECT_HEAP_REMAP`, the f7.6 names from `LARP_F7_PC_HEAP_MB` to `LARP_F7_DROP_WALKS`, f7.7's four from `LARP_F7_PROGRAM_INFO` to `LARP_F7_GUARD_DISPATCH`, and f7.8's five from `LARP_F7_WHO_WRITES` to `LARP_F7_F64_AS_F32` with the default guard's start line); the label defaults to `f7.8`. The prerelease carries the program, its SHA-256, the patch, the prepare script's ledger and `SOURCE.txt` (the commits): that is its Corresponding Source. The fork's other files (shader-replace, D3D12, FSR, XeSS) are not built, fetched or published here.

## On the phone

1. Download `vodka-legacy.exe` from the prerelease (the build's row below).
2. The game's menu › **Files… (edit, copy, paste, .ini editor)** › open the runner's folder (`vodka-legacy-vodka-patch`).
3. Select `vodka-legacy.exe` › **Rename** › `vodka-legacy-stock.exe` (the way back).
4. **Import…** › **Files… (pick several)** › the downloaded `vodka-legacy.exe`.
5. The game's menu › **Environment…**: remove `WINE_F7_MEMFD` if it is still there (two runs with `0` ended sooner, not later).
6. Play, then **Export AI Diagnostics…**. The first log line names the build: `VODKA-BUILD-ID:v0.8.5-vodka-f7.8` (f7.7 to f7.1 for the builds before).

### The first runs on f7.5

One change per run, each from a cool start and unplugged, each ending with **Export AI Diagnostics…**. Keep VKD3D-Proton `3.2-f7host5`, `VKD3D_CONFIG` and the launch arguments as they are.

1. **Run A: the new runner and driver, no new variable.** App 1.4.24; the game's menu › **Try a set-up (F7 tests)** › **Driver…** › stay on the F7mem driver you ran last (F7mem3 or F7mem4 as imported; **Banners-AIO r2 F7mem2** from the list is the same for this purpose; all have the host-memory import); keep `F7_KEEP_PIPELINES=1` in **Environment…** through the first start on app 1.4.24 and on any new driver (chain-inbox MRL23). It should play as f7.4 did, with more figures in the log. This is the baseline the next runs are read against.
2. **Run B: `LARP_F7_DIRECT=1`** (the game's menu › **Environment…**, or the app's preset). The loose windows of the game's memory in place.
3. Then, one per run and only while the run before looked right: `LARP_F7_DIRECT=2`; `LARP_F7_DIRECT_HEAP=1`; `LARP_F7_BACKPRESSURE=1`; `LARP_CARD_HEAP_MB=32`; and last `LARP_F7_DIRECT_PIECES=1`.
4. **If a run shows wrong pictures, missing geometry or a crash it did not have before:** take that run's variable out first. Only if that does not help, go back to `vodka-legacy-stock.exe` (f7.4), on which the same driver ran before.

What to look for is in each patch's section above ("How to read a run"). The saving does not show in the app's count of GPU memory; it shows on the `F7 mem` lines and in how long the run lasts.

### The runs on f7.6

The first start on a new runner is slower once (its list of warm pipelines is rebuilt): do not judge that start. One change per run, each from a cool start and unplugged (a hot start now loses the GPU device, not only the reading), each ending with **Export AI Diagnostics…**. Variables go in the game's menu › **Environment…**. Driver: Turnip **F7mem5**.

1. **Answered without it (17 Dec):** `LARP_CARD_TIMES=1`, which every build has, named the two compute programs that hold about 700 ms a frame; go on with "The runs on f7.7" below. `LARP_F7_GPU_TIMES=1` is now only for the per-list and per-call view, and can change the frame it measures (patch 0023).
2. **The two older suspects, one a run:** `LARP_GUARD_RT_DISPATCH=1` (bounds 21 lighting programs that may run from stale numbers), then `LARP_AMBIENT=0` (the runner's own stand-in lighting passes off). Unlike the `LARP_F7_` names, these two are part of the warm list's identity: the start after setting or removing one is slower once, while the list of pipelines is rebuilt.
3. **Memory, largest first, one a run:**
   - launch argument `--stream-budget 2200`, then `2000` (the game's own streamed pool; stop if a load has not ended after 60 s more than usual);
   - `LARP_F7_COPY_GRAIN_KB=4`;
   - `LARP_F7_ALLOC_KEEP=8`, in a run of its own, not together with the driver session's `VKD3D_F7_CMD_RECYCLE`, or neither can be read;
   - `LARP_F7_PC_HEAP_MB=16`;
   - `LARP_F7_LAZY_COMPUTE=1` (second start of a day, so the cache is warm);
   - `LARP_F7_COPY_GRAIN_OWNED=1`, only if the line `rounding the smaller grid would save of the GPU's own` shows it is worth it;
   - `LARP_F7_DIRECT_SPAN=1` last.
4. **`LARP_F7_SUBMIT_LISTS=4`** when the timer's per-call line shows the long call carries many lists.
5. **If a run shows wrong pictures, missing geometry or a crash it did not have before:** take that run's variable out first.

The counters need nothing set: every run's second minute line says where the megabytes are.

### The runs on f7.8

Same rules: one change per run, cool start, unplugged, **Export AI Diagnostics…** at the end. Driver as the other session advises (F7mem7names with app 1.4.27, or F7mem6census). Keep `VKD3D_F7_CMD_RECYCLE=32` if the other session's run of it went well. The guard on the two runaway programs needs nothing set.

0. **The first start translates everything once:** start, reach the menu, quit. Then begin.
1. **Baseline, nothing new set**: the guard alone. Note the fps in the world and whether the speckle is there.
2. **`LARP_F7_MISS_WALKS=1`** (slower start once). The speckle should be gone; distant shadows may read as lit. If the speckle stays, the six ray programs are not its cause: say so and keep it set or not, as the picture looks better.
3. **`LARP_F7_MESH_COMPACT=1`**, then in the next run add **`LARP_F7_MESH_CULL=1`**. Look at `mesh emulation raster` in `LARP_CARD_TIMES=1` and the `mesh_emu/f7` line (declared, real, drawn). Wrong if a line says the compaction programs failed to compile, or meshes look broken: take it out.
4. **`LARP_F7_F64_AS_F32=1`** (slower start once). The water's light through its volume should now draw; look at water.
5. **Memory and slow frames** (the reading of 17 Dec): `LARP_PRELOAD=1` stops the runner from unloading idle pipelines every 5 s when memory is low (the long waits at a second entry into the world); the launch argument `--stream-budget 1600` caps the game's streamed pool.

### The runs on f7.7

Same rules: one change per run, cool start, unplugged, **Export AI Diagnostics…** at the end. The `LARP_F7_` names below do not slow the next start. Driver: Turnip **F7mem5** or **F7mem6census**.

1. **What the two heavy programs are:** `LARP_CARD_TIMES=1` and `LARP_F7_PROGRAM_INFO=VT-1,VT-2`, with no skip. Into the world, a minute there. The two `program info` lines decide the next step.
2. **If a line reads `indirect dispatch, executed as the title made it, not clamped`** with a huge group count: `LARP_F7_GUARD_DISPATCH=VT-1,VT-2` (always the hashes, never `=1` on f7.7). A fix if the frame rate rises and the picture is unchanged.
3. **If it reads `direct dispatch`** (or step 2 changed nothing): `LARP_F7_DISPATCH_EVERY=VT-1:2,VT-2:2`, then `:4`. On f7.7 a load that follows can lose a left-out program for the whole load: judge the minute in the world only. For the frame-rate figure and a look at what the picture loses, not for playing. The loop counts in the line then go to the driver session: a loop cut at 4,096 rounds is a matter for the translation or the driver.
4. **Why the six dropped ray programs matter, if they do:** add their six hashes (`RAY-1,RAY-2,RAY-3,RAY-4,RAY-5,RAY-6`) to `LARP_F7_PROGRAM_INFO` in one run. A buffer address one of them writes that a heavy program reads is the link.
5. **Memory:** step 3 of the f7.6 list, unchanged.

## Builds

| Build | Patches | Run | Result on the phone |
|---|---|---|---|
| f7.1 | 0001 | Workflow run 49734206611 (run 2, 16 Dec 2026), prerelease `f7-runner-vodka-legacy-0.8.5-f7.1-run2`: `vodka-legacy.exe`, 29,150,720 bytes, SHA-256 `9a90f63c3f4c59aa6391852849890fc4bef743bf12a453e24b9ea55cf38cfa4f`. The rebuilt source tree matched `42ed93a2` on the Windows machine, and the loader's `lazy_zero` and `clzero_patch` tests passed there before the build | **Run once, 16 Dec 07:08 UTC, with app 1.4.11** [F7]: `patched=6 … lazy=true host_clzero=true`; the one lazy-zero line, at about 52 s, reads `left_unwritten_mb=16 pages_left_unwritten=4317 pages_written_and_zeroed=1152`, so the zeroing loops are a small route at least that far and the patch saved almost nothing. The run ended at about 75 s at 65,523 of 65,530 mappings, not by a memory kill (chain-inbox WLD74–WLD77) |
| f7.2 | 0001, 0002 | Workflow run 49748755475 (run 6, 16 Dec 2026), prerelease `f7-runner-vodka-legacy-0.8.5-f7.2-run6`: `vodka-legacy.exe`, 29,158,400 bytes, SHA-256 `faeeaf8b65c8d7f054cd2057258983f6633f704c3a34cfe3f6180bf4b245e62f`. The source tree matched, the loader's tests and patch 0002's `view_counts` test passed on the Windows machine; the download holds the build id `v0.8.5-vodka-f7.2`, `LARP_MAP_COUNTS` and the new log line. Run 5 built the same patches from the commit before and passed every test, but GitHub refused its release (HTTP 403): the branch's workflow files had changed after the run began; run 6, started at the branch's head, published | Four runs on 16 Dec (13:37–13:57 UTC; chain-inbox WLD83, WLD87): `views=563 mb=1578 kernel_mappings_at_least=310 place_jump=300 alias_pool_views=551 guard_blocks=0 guard_runs=0` at 13:40's plateau, `views` 885–896 and `kernel_mappings_at_least=643` at the 13:53 run's end, 121.5 s into the game; lazy zeroing had left 15, 47 and 78 MB unwritten at 30 s steps. The runner's views and guards are not what fills the mapping limit |
| f7.3 | 0001–0003 | Workflow run 49885928141 (run 10, 16 Dec 2026), prerelease `f7-runner-vodka-legacy-0.8.5-f7.3-run10`: `vodka-legacy.exe`, 29,152,768 bytes, SHA-256 `24b5bc8503552c81f73cce6605965e18b2cccbb1a69bc67692b8e7b2f7496c99`. The crate's pressure tests ran on the Windows machine before the pack | Not run; f7.4 holds the same change |
| f7.4 | 0001–0004 | Workflow run 49891810192 (run 12, 16 Dec 2026), prerelease `f7-runner-vodka-legacy-0.8.5-f7.4-run12`: `vodka-legacy.exe`, 29,172,224 bytes, SHA-256 `62aa8f790d1166713f98d475c25311a8df244acfe2991b84eab5d33b64d1f7ab`. Downloaded and checked: the file holds the build line `v0.8.5-vodka-f7.4` and both switch names, `LARP_F7_ALIAS_TILED_WINE` and `LARP_STREAM_TOTAL_CAP` | **Run three times on 17 Dec** (00:58, 01:35 and 01:49 UTC, on Turnip F7mem1k; chain-inbox MRD26–MRD29, MRD35–MRD39) [F7]: the world drew at 0.5 to 1.4 fps; the first and third run ended with the GPU device lost (`0x887A0005`) after one wait of about 2 s, the second by Android's memory killer at 356 s. |
| f7.5 | 0001–0011 | Workflow run 49962040001 (run 21, 17 Dec 2026), prerelease `f7-runner-vodka-legacy-0.8.5-f7.5-run21`: `vodka-legacy.exe`, 29,337,088 bytes, SHA-256 `2b9aac97fcf67680cfcfd09fda4d08549989c7a06d290deec4189c8e9af58dfe`. The source tree matched and all eleven patches applied; 54 tests of patches 0005 to 0011 passed on the Windows machine beside the older ones (7, 1 and 2). Downloaded and checked: the build line `v0.8.5-vodka-f7.5`, every switch name from `LARP_F7_DIRECT` to `LARP_F7_DIRECT_HEAP_REMAP` and the new log lines are in the file. Runs 16, 19 and 20 built the patches as they came (39, 46 and 49 tests) and published nothing. Two independent readings of the code: the first (0005–0007) found 2 faults that cost and 6 smaller, fixed in 0010; the second (0008–0010) 2 and 11, fixed in 0011 or listed there; neither found a crash or corruption in what it could follow, and neither ran anything | Not run |
| f7.6 | 0001–0019 | Workflow run 49985483082 (run 25, 17 Dec 2026), prerelease `f7-runner-vodka-legacy-0.8.5-f7.6-run25`: `vodka-legacy.exe`, 29,565,952 bytes, SHA-256 `a9755ac698a60e3e4d9b419b0d5e0c50d7086f413fe07c37905817dfe569ecca`. The source tree matched and all nineteen patches applied; 58 tests of patches 0012 to 0019 passed on the Windows machine beside the 60 of f7.5's (six of them the span's) and the older ones (7, 1 and 2). Downloaded and checked: the build line `v0.8.5-vodka-f7.6`, every switch name from `LARP_F7_PC_HEAP_MB` to `LARP_F7_DROP_WALKS` and the line `what each megabyte is` are in the file. Run 24, started by the push, was cancelled for this one. Two independent readings (what runs with nothing set; each switch when on) found no crash or corruption and ran nothing; their findings are fixed in 0015 or listed there. Patches 0016 to 0019 were written after those readings and have had none | Not run |
| f7.7 | 0001–0024 | Workflow run 49996171616 (run 29, 17 Dec 2026), prerelease `f7-runner-vodka-legacy-0.8.5-f7.7-run29`: `vodka-legacy.exe`, 29,684,736 bytes, SHA-256 `afab08644aef17fb2d07c2e91e4f8fa6d862e8f35766a24202dc2cddb591789b`. All 24 patches applied; 21 tests of patches 0020 to 0024 passed on the Windows machine beside f7.6's 59 and f7.5's 60 and the older ones. Downloaded and checked: the build line `v0.8.5-vodka-f7.7`, the four new switch names and the line `program info: LARP_F7_PROGRAM_INFO names compute programs` are in the file. Run 28, started by the push, was cancelled for this one. An independent reading of 0020 to 0024, after the build: safe with nothing set (every new hook is one read or one atomic add; queue order, locks, pipelines and cache keys as f7.6). With a switch set: `LARP_F7_GUARD_DISPATCH=1` charges every indirect dispatch to one clamp budget per list and can run ordinary ones empty, so name the hashes; a program left out by `LARP_F7_DROP_PROGRAMS` or `LARP_F7_DISPATCH_EVERY` that writes an indirect record leaves it stale for its reader; `LARP_F7_DISPATCH_EVERY` counts frames by presents, which stand still during a load, so set it in the world, not before a load. Fixes go into the next build | Not run |
| f7.8 | 0001–0032 | Workflow run 50014472778 (run 32, 17 Dec 2026), prerelease `f7-runner-vodka-legacy-0.8.5-f7.8-run32`: `vodka-legacy.exe`, 29,893,120 bytes, SHA-256 `3b3a5abb1a0073ed0019d2adab7d39fc1fbf2021dd4e04d9bd4d9fecdbdf866a`. All 32 patches applied (`git am` of 0020–0032 on `ea4c550` gives the tree built); the new tests of 0025 to 0032 passed on the Windows machine beside the older ones. Downloaded and checked: the build line `v0.8.5-vodka-f7.8`, the five new switch names and the line `dispatch guard: by default (f7.8)` are in the file. The push-started run 31 was cancelled for this one. An independent reading of 0025 to 0032: no blocker or major fault; with nothing set it behaves as f7.7 plus the default guard. Safe: nothing set, `LARP_F7_GUARD_DISPATCH` 0 or 1, `LARP_F7_PROGRAM_INFO`, `LARP_F7_WHO_WRITES`. With care: `LARP_F7_MESH_COMPACT` (its shader code is not yet compiled on the phone's driver; on failure it falls back to the old draw and keeps about 256 MiB), `LARP_F7_MESH_CULL` (only after COMPACT works alone), `LARP_F7_MISS_WALKS` (may read pointers from unbuilt memory: stop at a device loss), `LARP_F7_F64_AS_F32` (precision only). The default guard charges the list's clamp budget: if `runs spent all of it` appears, set `LARP_F7_GUARD_DISPATCH=1` | Sent to the owner 17 Dec; not run |
| f7.9 | 0001–0034 | Workflow run 50105199245 (run 38, 17 Dec 2026), prerelease `f7-runner-vodka-legacy-0.8.5-f7.9-run38`: `vodka-legacy.exe`, 29,895,680 bytes, SHA-256 `ab4e8b9aec05a92c24b339d93165a6167be1b26ecd4b915ccf903fa3c35de4ed`. Tests passed on the Windows machine; the build line, `vkd3d_hash=` and `written at once (f7.9)` are in the file. Run 36 (0033 alone) was cancelled for this one. Run once on the phone, 17:27 UTC: reached the world (2.2 fps at minute 3), every pipeline from its blob (`loaded_with_blob=3527 made_without=0 written=0`), so 0034 never fired; 49 makes of 500 ms or more, 210 of their 214 s the reflections' hit-shading passes | Sent; run |
| f7.10 | 0001–0035 | Workflow run 50121061321 (run 40, 17 Dec 2026), prerelease `f7-runner-vodka-legacy-0.8.5-f7.10-run40`: `vodka-legacy.exe`, 29,947,392 bytes, SHA-256 `9f6b0fcdcd3b027a782a00bd8eac6fbf5e33b770a0cc6a32a8ab14758c2c422f`. Tests passed on the Windows machine. Run once on the phone, 18:24 UTC, with Turnip F7mem9c: the long resolve stalls gone (12 makes of 500 ms or more, 18 s, longest 3.8 s; the 23 pipelines slow at 17:27 and met again took 3.5 s in all), world at 3.8 to 5.4 fps under swap; Turnip's own disk cache off, its compute binaries from what VKD3D-Proton passed in. Why 17:27 was slow is open: the same blobs, settings and environment; a second start on F7mem9c decides | Sent; run |
| f7.11 | 0001–0037 | Workflow run 50164022455 (run 45, 17 Dec 2026), prerelease `f7-runner-vodka-legacy-0.8.5-f7.11-run45`: `vodka-legacy.exe`, 29,973,504 bytes, SHA-256 `7dd39438a15a7a6a0ac068dd5fc57226286e414b139f7ebc471e3082a2e358e6`. Tests passed on the Windows machine (`f79_`, `f710_`, `f711_` included). Adds the stall split (0036: `read_ms`, `create_ms`, `major_faults`) and the leased-allocator line (0037). Not run on the phone yet | Sent |
| f7.12 | 0001–0038 | Workflow run 50173826813 (run 48, 17 Dec 2026): built and every test passed, but its prerelease was refused (`HTTP 403: Resource not accessible by integration`), and its artifact cannot be fetched from here; superseded by f7.13 | Not sent |
| f7.13 | 0001–0039 | Workflow run 50175462918 (run 50, 17 Dec 2026), prerelease `f7-runner-vodka-legacy-0.8.5-f7.13-run50`: `vodka-legacy.exe`, 30,002,176 bytes, SHA-256 `8038ecdc1e9efc57dc7104428a9e869d5f170008009e64196198b93704fcd73e`. Tests passed on the Windows machine (`f712_` 4, `f713_` 6). Adds 0038 (`LARP_F7_INDIRECT_THREADS`, and every type-105 signature said) and 0039 (`LARP_F7_ALIAS_CLEAR`), both off by default; with both off it is f7.11 plus the signature line. Not run on the phone yet | Sent |
| f7.14 | 0001–0040 | Workflow run 50182687295 (run 54, 17 Dec 2026), prerelease `f7-runner-vodka-legacy-0.8.5-f7.14-run54`: `vodka-legacy.exe`, 30,027,776 bytes, SHA-256 `0b0f1c82ade934349c510bcb018989ba5113782cb481fea72c15a9b1360cd933`. Tests passed on the Windows machine (`f714_` 3). Adds 0040 (`LARP_F7_INDIRECT_CAP`), off by default. Not run on the phone yet | Sent |
| f7.15 | 0001–0042 | Workflow run 50189920837 (run 60, 18 Dec 2026), prerelease `f7-runner-vodka-legacy-0.8.5-f7.15-run60`: `vodka-legacy.exe`, 30,086,144 bytes, SHA-256 `d9e07178bee74d84e6c68826c28a28c918d079b5296f52c1b390393b4180144b`, build line `v0.8.5-vodka-f7.15`. Tests passed on the Windows machine (`f715_` 5: three of 0042's, two of 0041's). Adds 0041 (a written cut for named programs; the signature on the program-info line) and 0042 (a named program's views read back from the card) | Sent to the owner 18 Dec about 00:28 UTC |
| f7.16 | 0001–0043 | Workflow run 50196243735 (run 63, 18 Dec 2026): built, and its tests passed on the Windows machine, but the step that makes the prerelease was refused (HTTP 403, "Resource not accessible by integration"), so nothing was published | Superseded by f7.17, which holds 0043 |
| f7.17 | 0001–0045 | Workflow run 50197247380 (run 67, 18 Dec 2026), prerelease `f7-runner-vodka-legacy-0.8.5-f7.17-run67`: `vodka-legacy.exe`, 30,050,304 bytes, SHA-256 `36e9dbf088e12401435f040df0efa5066ab866aa48ba4be00d8d4a92eb6c272b`, build line `v0.8.5-vodka-f7.17`. Adds 0043 (root constants with their values), 0044 (views read back whole, up to 1 KiB) and 0045 (the shader save by hash, the warm manifest kept, the `f7_sp3` disassembler) | Sent to the owner 18 Dec about 01:10 UTC |
| f7.18 | 0001–0054 | Workflow run 50204636856 (run 73, 18 Dec 2026), prerelease `f7-runner-vodka-legacy-0.8.5-f7.18-run73`: `vodka-legacy.exe`, 30,227,968 bytes, SHA-256 `6d831e6e133d30d274049d580395a8434333593d1c0f2bea3962f1a27e3b3a09`, build line `v0.8.5-vodka-f7.18`. Tests passed on the Windows machine (`f718_` 29: 26 in larp-gpu, 3 in larp-loader). Adds 0046 to 0054 (the FSR guard and version, the reflections left out, the barycentric stages counted, the full save with its manifest, card time by program, render-target writers, the mesh live share, crash code bytes) | Sent to the owner 18 Dec about 02:12 UTC |

## Patches 0073 and 0074: a bound on the wait for compute pipelines (f7.25)

**What it fixes.** In the 01:13 run of 19 Dec on f7.24 (one program skipped), no frame began for 60 to 80 s at the start of the world: the title's own list threads made 236 large compute programs (59,000 to 66,000 instructions each) themselves, one after another, while every dispatch waited for its pipeline however long [F7]. The wait has no limit on this build, because the title's watchdog is fed meanwhile, and a title thread that waits makes the pipeline itself [inferred, from the code].

- **0074, `LARP_F7_COMPUTE_WAIT_MS=N`** (50 to 60000; unset as before). A dispatch waits at most N ms for its compute pipeline. The pipeline goes to the front of the workers' queue, and no title thread makes one. Past N the dispatch is dropped and the frame goes on. A line every 10 s at most says how many were dropped so far. It is runtime-only: setting it keeps the warm cache.
- **The risk.** A dropped dispatch can lose work the title does only once, such as hair or the sky's caches. Two cold runs of earlier builds stayed wrong for minutes that way. So this switch is for reaching the world. A later run with the switch removed, and the cache warm, has nothing to drop.
- **0073.** One line at the start says how many crowd and traffic hooks were placed, and which densities were asked for.

**To try it.** Add `LARP_F7_COMPUTE_WAIT_MS=500` beside the 01:13 run's settings. Expected: frames go on through the world's start, at the cost of some missing effects for about a minute, and the world is reached. If the picture stays wrong after the lines stop, run again without the switch: the cache is warm by then.

## Patch 0075: the cache's list is kept through a stall, and the pad's first readings (f7.26)

- **The cache through a stall.** The runner saves each new pipeline's blob as it is made: at once when the pipeline took 500 ms or more, otherwise through its writer threads. The list of what the title created, which the next start prepares from, and the blob counts line were only saved when a frame was sent. So a stall with no frame (8.9 min in the 01:21 run of 19 Dec) saved neither, and the last counts line in the log came before the new pipelines were made [inferred, from the code]. That is why every counts line read `written=0` [F7]. From f7.26 the watchdog's thread also asks for that save while pipelines are being made: at most every 20 s, and only when something changed.
- **The pad.** Several lines, to tell whether a first start's lost buttons were missed or never read by the title:
  - the title's first reading per device, with seconds since the process started;
  - its first reading with a button pressed, or a stick or trigger past 0.3;
  - every pad connection or removal, with how many of the title's callbacks were told (the app's Select+Start replug).
- **Log only:** nothing changes what is drawn, and nothing changes the warm cache.

## Patch 0076: the stall report no longer dumps stacks under Wine (f7.27)

The 01:42 run of 19 Dec (f7.24) ended inside the runner's own stall report. While printing every thread's stack, the system's stack unwinder read an address outside the process and faulted [F7]. Thirteen earlier dumps had finished. From f7.27, under Wine the report keeps its lines but skips the stacks; `LARP_STALL_STACKS=1` turns them back on, and `LARP_STALL_STACKS=0` turns them off anywhere. `LARP_STALL_S=0` is no longer needed to keep a run safe. The switch is runtime-only.

The same runs also showed where the world-entry wait goes [F7, read by the gpu and driver sessions]. Turnip loaded 1,460 of 1,500 compute pipelines from the runner's blobs, and compiled only 40, in 186 ms in all. The long waits follow the game's major page faults: its own memory was mostly in swap (over 5 GB), and it was being read back in. The wait is memory, not compiling.

## Patch 0077: which axis the first "pressed" reading was (f7.28)

In the 02:47 run of 19 Dec the game first read the pad 7.4 s after the start [F7], so a first start's lost buttons are not the game reading too late. Its first reading with "a button pressed or a stick or trigger past 0.3" came at 7.6 s with no button down, before the owner touched the pad [F7]: a stick or trigger read off its rest. From f7.28 that line also gives both sticks and both triggers as the game got them. It also fixes the lazy-compute line, which still said a dispatch is never dropped although `LARP_F7_COMPUTE_WAIT_MS` drops it past its bound. Log only.

## Patch 0078: the shader save keeps each program's root signature (f7.29)

To rebuild a broken compute program off the phone, its saved DXIL is not enough: the translator also needs the root signature the game made the program's pipeline with, which says where each buffer and texture comes from. The save already named it, by a hash in the `root_signature` column of `manifest.tsv`, but did not keep its bytes. From f7.29, `LARP_SHADER_SAVE` (with or without `LARP_F7_SHADER_SAVE_ONLY`) also writes `<root_signature>.rs`, the root signature as the game passed it, once a run, for every pipeline that holds a saved program. The write runs on the save's own thread, as the program files do. This replaces the phone-side VKD3D shader dump of the 03:06 run of 19 Dec, which made each pipeline about 200 times slower to create and held world entry for 405 s [F7]. Save only.

## Patch 0079: the shader save also keeps the root signature the graphics layer gets (f7.30)

The gpu session checked f7.29's files against the 03:06 run's VKD3D-Proton dump. The root signature the game gave (f7.29's `<root>.rs`) is not the one VKD3D-Proton receives: the runner builds its own for each pipeline from the translated programs, and that is the one a saved `.dxil` is made for [F7, read by the gpu session]. It also confirmed that the manifest's `host_fnv1` is the name VKD3D-Proton gives each program: 1,389 of the dump's 1,763 programs matched. From f7.30, `LARP_SHADER_SAVE` also writes that runner-made root signature as `<fnv1>.host.rs`, once a run. A new `host-roots.tsv` gives, for each saved program, the root signature its pipeline was made with. Pipelines of the mesh-shader stand-in are not covered; ordinary compute and graphics pipelines are. Save only; nothing else changes.

## Patch 0080: which threads use the processors, and how often the GPU drains, per frame (f7.31)

In the world the game runs at 1 to 4 frames a second, and nobody yet knows whether each frame waits for the GPU or for one of the game's threads. On warm runs the GPU's time was about two thirds of the frame [F7, read by the fps session], and per-thread CPU was only shown on the F9 overlay. From f7.31 the runner writes one line a minute:
- the frames in that minute and the mean time per frame;
- the CPU time per frame of all the process's threads, and how many processors' worth that is;
- the eight busiest threads, each with its id, name and CPU time per frame, as a share of one processor.

A game thread near 100 % of a processor, with the GPU's time per frame (`LARP_CARD_TIMES=1`) well under the frame interval, means the frame waits for that thread.

A second line counts the GPU barriers per frame by where they come from:
- the game's barrier calls;
- the game's waits for all earlier work;
- the runner's own waits around its GPU-side copies. The wait before each copy waits for all earlier work.

On this phone's tiled GPU, a wait for all earlier work drains the GPU. The gpu session's top-program list has 204 skinning dispatches a world frame, at about 0.1 ms each [F7, read by the gpu session]. This count shows whether the runner adds drains between them before anything is changed. Both lines are on by default. `LARP_F7_THREAD_CPU=0` turns both off. Logging only.

## Patch 0081: the store guard, a fix for the speckle that works on the game's own programs (f7.32)

The colour census of 19 Dec counted thousands of texels brighter than 1,000 a frame in the output of the reflections' spatial filter [F7]. The run with the missed-ray path changed (f7.29) left that count as it was [F7], so the bad values come from the lit-surface path, not from rays that miss. A temporal pass then reads last frame's picture, so one bad texel stays and spreads: the speckle and the neon blotches. The gpu session's fix replaces one program at a time with a hand-made copy, through the driver's override folder. That needs each program captured and rebuilt off the phone.

From f7.32, `LARP_F7_STORE_GUARD` lists programs by their 16-digit hash (the same names the runner logs). In each one, the runner's own translation makes the program's float values safe before they are written: to a texture or a typed buffer (compute programs), and to its colour targets (pixel programs):
- a value that is not a number, or infinite, becomes 0;
- every value is held between minus the cap and the cap (64 unless the entry says otherwise);
- with `:pos`, the first three channels (red, green, blue) are held at 0 or more.

Form: `LARP_F7_STORE_GUARD=<hash>:<cap>:pos:store=N,<hash>...`. Every part after the hash is optional and the order does not matter. `store=N`, given once or more, guards only those stores of the program, counted from 0 in code order. `map` guards nothing and only notes the program's stores, to read their numbers first.

Only values made by a float calculation are guarded, channel by channel. The runner traces each stored channel's value back through the game's program, through moves, selects and joins. A channel whose value comes from integer or bit operations is left alone, and so are the other channels of the same store that no float calculation made. The gpu session found such programs: packed integers kept in a float target, and an all-ones marker. A plain copy of a loaded value or a constant is also left alone. For each guarded program, the log says once how many of its stores were guarded, and gives each store's number, its place in the program and what it got, with the channels guarded. That is said only on the run that translated the program; later runs reuse the translation and say so.

A program that has a replacement in the override or `shader_replace` folders runs the replacement, and the log warns that the guard does not reach it. The guard changes the program, so the driver's override for its old hash no longer matches: use one or the other for each program. At the start the log says what the variable holds, or warns and turns it off when an entry is wrong.

The translator changed, and its source list now holds two files it missed. So the first start on f7.32 translates every program again and rebuilds the warm start: a warm-up run, not a test. Setting or changing `LARP_F7_STORE_GUARD` does the same once, as the warm start is keyed on it (as on `LARP_F7_UINT_PLACES`). Set the list on the warm-up run and keep it for the test runs. Untested on the phone.

## Patch 0082: what goes into the reflections' filter (f7.33)

The gpu session worked through the reflections' spatial filter's maths (19 Dec) and simulated 300,000 sets of extreme inputs: no output channel ever came out brighter than the brightest input sample [inferred, from the program's code]. The filter cannot make the over-1,000 texels the colour census finds in its output, so they are already in what it reads. With the missed-ray path changed (f7.29), the miss pass's output stayed clean [F7]. The bright values therefore come from another program that writes the filter's input.

From f7.33, with `LARP_F7_COLOUR_CENSUS=1`, the census has a new point before each of the filter's first two dispatches a frame (its alpha layer's included). There it counts the float textures the filter reads, as it already does for the composite pass's inputs, and each line names the program that last wrote each texture. One run then names the program whose output holds the bright texels. Nothing in the picture changes, and the census adds only its own small counting passes.

Any new runner build resets the warm start once, as the warm start is keyed on the runner itself. Untested on the phone.

## Patch 0083: the reflections' filter census no longer aborts the runner, and the shader cache says what it did (f7.34)

f7.33's new census point, before the reflections' spatial filter, aborted run 1b of 19 Dec at 480 s: "index out of bounds: the len is 0 but the index is 95" in the layer's list-recording code, which cannot unwind, so the process ended [F7, read by the driver session]. The cause was f7.33's own: it looked at the filter's inputs before the dispatch was bound. A table of the game's stays described across lists, but its built copy is recycled at the end of each list and made again only at the next bind, so the look found a table described and not built.

From f7.34 the look comes after the bind and before the dispatch. A sampled dispatch is bound once more afterwards, because the census pass leaves the compute state its own, and only the two sampled dispatches a frame pay for it. The census's reads of built tables, here and in its other points, now give nothing where a table is not built, instead of an index. Logging only. A run that did not use the census (`LARP_F7_COLOUR_CENSUS` off) cannot reach any of this code.

The same build adds one line a minute for whether the shader cache was warm. The cache's counts were a `debug` line that appears only from frame 256, which a world that crawls at a frame a minute never reaches, so no log of 19 Dec said whether the cache was warm. From f7.34 a thread of its own says, each minute while the counts change and then every fifth minute, how many translations came from the cache and how many were made afresh in that minute and since the start: `shader cache (f7.34): in the last 60 s 300 translations came from the cache and 10 were made afresh; since the start ...`. `LARP_F7_THREAD_CPU=0` turns it off with the other lines of that module. The cache itself is untouched, so the translations f7.33 saved are kept. A cache entry is written at the moment its program is translated, not when the runner quits, so a run that aborts keeps what it had translated.


## Patch 0084: the colour census reads the packed texture at the reflections' filter's inputs, and names who wrote what it skips (f7.35)

At the point before the reflections' spatial filter, f7.34's census counted the float textures the filter reads and skipped two as "not colours": one in B8G8R8A8_UNORM and one in R32_UINT [F7, read by the driver session in the f7.34 log]. The first cannot hold a value over 1; skipping it is right. The second might be a colour packed into a whole number (the game keeps some colours that way, as a nine-bit mantissa for each channel and one shared exponent), and the census had a decoder for that only for textures the game writes, not for ones the filter reads.

From f7.35 the census decodes an R32_UINT texture the filter reads as that packed colour, at that one point only, and counts it like any other. It is a guess that the number is a packed colour; where it is an index or a mask the counts mean nothing, and the row's format column says R32_UINT so it can be told apart. A texture the census still skips now has its last writer named in the same "not counted" line, as the counted ones already did.

Logging only. Nothing in the translator or the shader cache changed, so the cached translations stay valid and the warm manifest is not rebuilt. A run with `LARP_F7_COLOUR_CENSUS` off cannot reach any of it. The census compiles one more small pass at start-up, a few milliseconds.

## Patch 0085: the store guard says what it does, the census stops reading the filter's bit fields, and the world's card time by itself (f7.36)

**The store guard was silent, by my mistake.** f7.32 wired the line that says a program is guarded, with its store map, into the mesh stand-in's pipeline path only, so no run of f7.32 to f7.35 said anything about the guard, even with `LARP_F7_STORE_GUARD` set. The guard itself works in the translator and was applied whenever a named program was translated. The 17:48 run of 19 Dec only shows this by its absence [F7]. From f7.36 every named program is said once.

A second gap: a program's store map is noted while it is translated, and a warm shader cache translates nothing, so even when wired, a warm run would have said "a kept translation". From f7.36, for a guarded program whose translation came from the cache, a thread of its own translates it once more and throws the result away, then says the map that translation noted (`the store map of a guarded program whose translation came from the cache`). The cache, the warm manifest and every pipeline are untouched; it costs one translation of CPU time for each named program, once per run.

**f7.35's packed decode is taken back.** The reflections' spatial filter's R32_UINT input is not a colour. The filter's own code reads it as bit fields (two of 12 bits, one of 8, with all ones meaning "none"), so decoding it as a packed colour, as f7.35 did, gives meaningless counts. Ignore any f7.35 row of that point in R32_UINT. The filter's other inputs the census sees are 8-bit (R8G8B8A8, B8G8R8A8), a 16-bit integer texture and a one-texel float texture. None of them can hold a value over 1,000, so the bright texels the filter writes come from inputs the census cannot see (it reaches only views bound through tables).

**The world's card time, by itself.** `LARP_CARD_TIMES`'s line by program counts since the start, so thousands of menu frames swamp the hundred or so world frames. From f7.36, once a minute, a second line counts only the five-second report windows in which the mesh stand-in ran (the world, not the menus): `card time over the world's frames only ... this minute`, with the stand-in's time by stage and the 30 heaviest programs as milliseconds and calls a world frame.

Logging only, as before. Neither the translator nor the shader cache changed, so the cached translations stay valid. Any new exe resets the warm manifest once, since it is keyed on the exe's hash: f7.35 and f7.36 each do.

## Patch 0086: the mesh stand-in's compaction in two passes (f7.37, from the fps session)

`LARP_F7_MESH_SCANLESS=1` makes the mesh stand-in pack each item's surviving triangles in two GPU passes instead of three. Each block's group adds up the live bits of the blocks before it itself, so the separate one-group scan pass goes. The indices, their order and their count are the same as before. Items so large that they are capped keep the three-pass scan. Its program is compiled at run time, so the switch does not touch the shader cache or the warm manifest. Off unless set. It is an fps-session A/B arm, not part of the colour hunt.

## Patch 0087: shared-vertex mesh draws under Wine (f7.37, from the fps session)

`LARP_F7_MESH_INDEXED=1` turns on the stand-in's ordered, shared-vertex draws (`LARP_MESH_EMU_INDEXED=1`) on this phone. Under Wine the DirectX validator (`dxil.dll`) cannot be loaded, which used to stop those draws. With this switch their small unpacking vertex program is allowed to run unvalidated in that case. Off unless set; an fps-session A/B arm.

## Patch 0088: the frame graph, and the census's value ranges (f7.37)

**What it is for.** The coloured speckle starts in some pass before the reflections' filter and bloom. The census counts bad texels only at a few named points and within a small budget, so it cannot say which pass first makes them. The frame graph records a few whole frames instead.

**The frame graph.** `LARP_F7_FRAME_GRAPH=<frames>` (1 to 8) records every draw and dispatch the layer makes over that many frames. Each pass is written as one line of a JSON-lines file: its programs (stage, hash and the name the program holds), every texture it reads and writes through tables, the program that last wrote each texture it reads, and its render targets. The census's counting pass then counts the float textures each pass reads (before it runs) and each dispatch writes (after it runs): texels, NaN, infinity, negative, over 65,504 and bright, with each channel's least and greatest finite value. These counts go to the file, outside the census's budget and in read-back places of their own. A texture it cannot count gets a `skip` line saying why.

By default the capture starts 30 s after the mesh stand-in first runs, so it lands in the world with streaming settled. `LARP_F7_FRAME_GRAPH=2:90` starts it 90 s after the device is made instead. The file is `D:\F7\framegraph\<session or run-time>.jsonl`; `LARP_F7_FRAME_GRAPH_DIR` names another folder. The gpu session's `tools/framegraph` reads the file and finds the first pass whose output goes bad.

The captured frames are very slow, since every pass is counted, and the frame rate is meaningless for them. Use 2 frames unless asked for more. The variable turns on the census's passes; the census's own minute lines stay off unless `LARP_F7_COLOUR_CENSUS` is set too.

**The census sees more.** It used to look only at the first 16 textures a program binds through tables. The reflections' filter's colour input sits past them, which is most likely why no run so far counted it (patch 0085's last paragraph is withdrawn on that point). From f7.37 it looks at the first 64. Every census row now ends with each channel's least and greatest finite value, so a texture's real range shows, not only how many texels cross a line.

Logging only. The translator and the shader cache are untouched, so the cached translations stay valid; the warm manifest is rebuilt once, as with any new runner. Both variables are left out of the warm manifest's key.

## Patch 0089: the mesh stand-in's compaction in one pass (f7.38, from the fps session)

`LARP_F7_MESH_ONEPASS=1`, only together with `LARP_F7_MESH_COMPACT=1`, packs each item's surviving triangles with one group of 1,024 threads in one dispatch. That replaces the three passes (mark, count, write) and the waits between them. The group walks the item's triangles in order, 1,024 at a time, numbers the live ones from a running count and writes their indices, so the indices, their order and their count are the same as before. An item whose size is known when it is recorded also writes its own draw record, so it skips the header pass. With `LARP_F7_MESH_INDEXED=1` on too, the shared-vertex items are culled and packed the same way and keep their shared vertices.

Why: in the world frames of 19 Dec the stand-in packed about 3,780 items a frame in 228 batches, about 20 µs an item [F7, read by the fps session]. That cost is the passes' overhead, not the work. The fps session checked it at the desk: its program gives the same result as the three passes in 12 of 12 cases on a software Vulkan driver, and on Turnip built for this GPU it uses 12 registers with no spills. Not run on the phone. Off unless set; ONEPASS takes precedence over SCANLESS when both are set. It is runtime-only, so the shader cache and the warm manifest are untouched.

## Patch 0090: several A/B tests in one session (f7.39)

**Why.** The owner asked to take every waiting test at once. Most of the waiting tests switch something on or off that the runner can change while the game runs: the mesh stand-in's compaction and its one-pass, two-pass and shared-vertex forms, the dropped ray programs, and the frame graph. One run can carry them all, standing at one place in the world, if the runner changes them on a timer.

**How.** `LARP_F7_PHASES` is a plan of phases, `<levers>:<seconds>` with `;` between them. From 30 s after the world is first drawn (`LARP_F7_PHASES_START` changes it), the runner goes through the phases in turn and then starts again. Repeating alternates the arms, so the phone's warming falls on all of them alike instead of on the last one. A phase's levers are `base` (none) or names joined by `+`:
- `compact`, `onepass`, `scanless` and `indexed` for the mesh stand-in;
- `drop` for the programs `LARP_F7_DROP_PROGRAMS` names;
- `graph` to capture the frame graph in that phase.

A lever no phase names stays as its variable says. A lever that some phase names is on only in those phases. Its variable still has to be set for the run, or the lever does nothing, and the start line warns of that.

**What it writes.**
- A line when each phase begins.
- A line when it ends: frames, frames a second, the mean and the longest frame.
- One full-size picture from the middle of each phase, in `D:\F7\phases` (`LARP_F7_PHASES_DIR` changes it), named by phase, levers and seconds into the world.
- The phase in every 5 s GPU-time line (`LARP_F7_GPU_TIMES`).

The pictures do not use `LARP_CAPTURE`, which would turn off barrier folding for the whole run and re-key the warm start.

**Suggested plan for the waiting tests** (with the driver session's changes: a `compact` baseline between every two arms, because the phone heats within minutes; each arm is judged against the mean of the two baselines beside it; `drop` last, as it leaves the lighting stale): `graph+compact:60;compact:60;compact+onepass:60;compact:60;compact+onepass+indexed:60;compact:60;compact+scanless:60;compact:60;base:60;compact:60;compact+drop:90`, with `LARP_F7_PHASES_START=60`, since the first world minute is the entry into the world. One cycle takes 11.5 minutes. Heat, clocks and memory come from `python3 kit/f7.py bench` on the Chromebook during the run, joined to the phase lines by time; the runner cannot read them inside Wine. The first plan was `graph+compact:60;compact:90;compact+onepass:90;compact+onepass+indexed:90;compact+scanless:90;compact+indexed:90;base:90;compact+drop:90`. Set `LARP_F7_MESH_COMPACT=1`, `LARP_F7_MESH_ONEPASS=1`, `LARP_F7_MESH_SCANLESS=1`, `LARP_F7_MESH_INDEXED=1`, `LARP_F7_DROP_PROGRAMS=` the three ray programs, `LARP_F7_FRAME_GRAPH=2` and `LARP_F7_GPU_TIMES=1` with the usual census and card-time variables. One cycle takes 11.5 minutes; two cycles give each arm twice. `LARP_F7_MESH_INDEXED` re-keys the warm start, so that start is cold once.

**Limits.** Compare phases on the frame rate and GPU-time lines, and judge the pictures only between phases taken at the same place. Moving the camera changes the frame rate more than any lever does. A shader replacement, FEX's settings, a DLL like VISE and the driver cannot change mid-run, so their tests stay separate. Runtime only: the shader cache and the warm manifest are untouched by the phase variables.

## Patch 0091: integer views read as integers (f7.40)

**Why.** The gpu session found the cause behind much of the colour fault. The game keeps many numbers in views of integer formats: counts, flags, compressed texture blocks, the stencil marks. The translation declares almost every image and typed-buffer access as float. Vulkan leaves a float access to an integer view undefined. Desktop drivers copy the bits unchanged, so it works there. Turnip on the Adreno 830 takes the type from the declaration and converts the number, so a count of 5 comes back as the bits of 5.0. By minute 2 of every world run since 18 December, the mismatch log was full (4,096 pairs). Among the programs involved are the sky haze, the decals, the block compression, the depth processing that reads the stencil, and the culling counts. Patch 0060 (`LARP_F7_UINT_PLACES`) fixed only typed buffers, and only at the places listed by hand.

**How.** With `LARP_F7_VIEW_CLASS=1`, each of these accesses reads, while it runs, what kind of view is bound at its slot:
- plain image loads;
- image stores;
- 32-bit image atomics;
- typed buffer loads and stores.

The host already keeps a table by heap slot for buffer views; it now fills it for texture views too. The access then goes through a float, unsigned or signed handle to match, as the console does: it takes the number format from the descriptor. An integer view's bits move as they are. A float view's floats are as before.

Unchanged: samples and gathers (sampling an integer view is not allowed anyway), 16-bit accesses, patch 0060's listed places and the 16-bit buffer places.

**Cost.** Corrected 19 Dec: f7.40 changes the translator's source, and the shader cache's key hashes that source, so **every program is translated again with f7.40 whether the variable is on or off**. The first run of f7.40 is a full warm-up even with the variable unset (an earlier version of this paragraph said the old caches stayed valid with it off: wrong). Each covered access adds one table read and a short branch. f7.41 keeps it (the owner accepted one warm-up on 19 Dec), so f7.41's first run is that warm-up.

**What shows it worked.**
- At the first bind, the start line `view class (LARP_F7_VIEW_CLASS=1, f7.40)`.
- With `LARP_F7_VIEW_MISMATCH=1` also set:
  - the minute line counts `binds with a place that takes the bound view's class at run time`;
  - the mismatch count should fall from thousands of pairs to the few places the change does not cover;
  - every place still mismatched goes to `D:\F7\view-mismatch\<session>.tsv` (`LARP_F7_VIEW_MISMATCH_DIR` changes the folder), not only the first 64.

**What we expect.**
- The haze, the decal streaks and part of the speckle change.
- Whatever stays is the gather program and the light rays (their own tests).
- A run with it off is the comparison.

## Patch 0092: float twins (f7.41)

**Why.** Patch 0091 (`LARP_F7_VIEW_CLASS`) makes every plain load, store and atomic take the bound view's class, but it leaves out samples and gathers. f7.41 adds the other half at the bind. The owner accepted one warm-up (19 Dec), so f7.41 carries both: patch 0091 whole, and this.

**What it does.** The fault (patch 0091's section): a program declares a place float, the bound view is a 32-bit integer one, and Turnip converts the number where the console moves the bits. With `LARP_F7_FLOAT_TWINS=1`, such a place is shown the view's **float twin**: the same memory in the 32-bit float format of the same layout (R32_UINT and R32_SINT become R32_FLOAT; the same for two, three and four channels). A float read through a float view moves the 32 bits unchanged, so the program gets the bits the console would give it. The title's own slot keeps its format for the programs that read it as integers. This is how patch 0011's half twins already work for 16-bit places.

- Typed buffer views: always.
- Textures: with `=1` or `=all` (not with `=buffers`), and only once the self-test passed, host textures of those integer formats are made castable to their twin when they are created. The gpu session read in Turnip's source that a {R32_UINT, R32_FLOAT} list keeps the Adreno 830's lossless compression. The cast holds for the texture's life, whatever the phase. So where the title itself makes a float view of such a texture, that view is now made in float as asked, where before it was made in the texture's integer format: that part of the fix is on in every phase, and only the twins themselves switch with the lever. A texture's writable (unordered) view is made in the texture's own format, so it gets no twin. A texture made without the host's format casting keeps its own format (no change, no harm).
- If no single slot is free for a float twin, the place keeps the title's entry and the draw goes on (counted in the minute line).
- If the self-test's work does not finish in 5 s, its objects are kept, never freed, and the twins stay off.
- **Never twinned:** a place that takes the view's class at run time (patch 0091 with `LARP_F7_VIEW_CLASS=1`: its loads, stores and atomics). An adapting atomic takes only an integer arm, which a float twin would break, and an adapting load or store already moves the bits. With both variables set, the twins reach what view class leaves out: the samples and gathers on 32-bit views.
- Not covered: places a program declares both float and integer, 16- and 8-bit formats (view class covers their loads and stores), and places the program picks at a computed index.

**The start self-test.** At device creation, before any twin, a small program on a queue of its own reads eight bit patterns through an R32_FLOAT view of integer memory and stores them through another: zero, one, five, the largest denormal, a signalling NaN and a quiet NaN with payloads, all ones, and a negative denormal. If any comes back changed (a flushed denormal, a quieted NaN), the twins stay **off** for the run and the log says which.

**Cost.** The twins themselves are runtime-only: no translation and no pipeline, and the variable is not in the warm manifest's identity. f7.41's warm-up comes from patch 0091's translator part. Binding: a table with float places checks its views once, then keeps its fast path while no twin is needed.

**Phases.** `twins` is a phase lever (`LARP_F7_PHASES`), so one session can alternate twins on and off; the variable must be set for the run. `base` still means no lever on.

**What shows it worked.**
- The start line `float twins (LARP_F7_FLOAT_TWINS, f7.41): on, ...; the self-test moved all 8 bit patterns ... unchanged`. Or `OFF for this run, the start self-test failed: ...`.
- One line for each integer format the first time a place of it is shown its twin.
- Once a minute: places looked at, buffer twins, texture twins, integer views left as they are, and whether the phase now has the lever.
- `LARP_F7_VIEW_MISMATCH=1` judges the title's view, before the twin, so twinned places still count there; adapting places do not.

**What we expect.** If the speckle, haze and decal streaks come from float reads of integer views, they change with view class and twins on. A phase plan that turns `twins` off in some phases shows what the samples and gathers add. Whatever stays is the gather program (its replacement is its own test) and the light rays.

## Patch 0093: view class for gathers (f7.41, from the gpu session)

**Why.** Patch 0091 gave plain loads and stores the bound view's class, but not gathers. The game gathers one integer view: the depth processing reads a depth buffer's stencil plane (format 22) with a gather and masks its bits. Through a float handle Turnip converts, so a stencil of 2 comes back as the bits of 2.0, whose low bits are zero, and every pixel takes the same branch. The gpu session found it by printing every place the mismatch logs name: 76 of 78 adapt under f7.40, and this gather is the one that did not.

**How.** With `LARP_F7_VIEW_CLASS=1`, a gather with one sampler (not 16-bit) goes through a float, unsigned or signed handle by the class the host's table marks at its slot, as a plain load does. Samples are left as they are (D3D does not sample integer views), and so is the gather at a named level (four loads, for the depth pyramid).

**Checks (the gpu session, offline).** The program compiles on Turnip for the Adreno 830 at the same 24 registers and 8 waves, with 4,113 instructions becoming 4,267. All 262 translator tests pass. It changes the translator, so it is part of f7.41's one warm-up and adds none of its own.


## Patch 0094: the colour census looks before the named program (f7.42)

**Why.** The census run of 19 Dec (22:39Z, f7.41, `LARP_F7_COLOUR_CENSUS_AT` naming the haze pass, `LARP_F7_COLOUR_CENSUS_BRIGHT=256`) found the haze pass's colour target holding values over 256 right after it in 52 of 61 frames, and in one frame 897 NaN and infinities: the same counts the next pass (the luminance downsample) read. But all three of that pass's stores are guarded to 0 to 256 (`LARP_F7_STORE_GUARD`), and its second target held -10,000 in almost every texel, with NaN, infinities and ±65,504 in 3 of 12 sampled frames. So those values were either in the textures before the pass ran (it reads its target back, and an indirect pass may write only part of it), or the guard does not hold in the pipeline used. The census could not tell: it counted a compute pass's targets only after it, and its lines were limited by point, so the second target had only the minute's summary.

**How (host only).**
- A census point of its own: before each of the first two dispatches a frame of the program `LARP_F7_COLOUR_CENSUS_AT` names, the textures it writes as they hold before it runs, each with the program that last wrote it. Its lines read `named by LARP_F7_COLOUR_CENSUS_AT, before it (what it will write, as it holds now) at frame N: UAV ... (before it; last written by ...)`, with each channel's least and greatest value.
- Sample lines at most every 10 s by point and binding, not by point.
- 12 textures a frame, from 8.
- `LARP_F7_FRAME_GRAPH` counts each dispatch's targets before it too (a `census` record with `after` false on a `UAV` binding).

**Reading it.** Before against after, per channel: if the over-256 values and NaN are already there before the pass, they come from an earlier writer (the line names it) and the guard is fine; if they appear only after, the guard does not hold.

**Cost.** No translation change, so no warm-up: the shader cache keeps every program. A new runner loses only the loading-screen prewarm list; the pipelines come back from the blob cache. The look before costs about as much as the look after (two to four textures at 853x480 a frame, about 0.1 ms each [estimated]).

## Patch 0125: streamed geometry waits for the lists sent late (f7.58)

**Why.** Fix tries 6 and 8 of 21 Dec (direct memory off, then also the mesh stand-in one draw at a time with no compaction) still showed wrong shapes on single frames: a fan of spikes, a flat noisy surface, a blank wall, about one picture in four to six. In fix try 5's video one fixed spot showed a table, a slab, a barrel and a bin in turn. The runner's streamed geometry (`pieces.rs`) let another buffer take a released buffer's space on the card once the submissions started at the release had finished. Its own notes say that a list the title recorded before a release and sends after it "reads what the space holds by then". The console runs at most one frame ahead; here the title's pipeline is three deep (update, render, submit), so such a list can draw an object with the bytes of the buffer that took the space [inferred: the code shows the hazard; no run has counted it]. The runner already makes the title's view slots wait three frames for the same reason (`slotfree.rs`).

**What it does (host only, no translation change, so no warm-up).**
- **`LARP_F7_PIECE_REST`** (on by default, 3; 0 to 8 frames, 0 as before): a released piece's space first waits for that many frames of the title's submit thread to begin, then for the submissions started by then to finish, before another piece may take it. At most 256 MB waits; past that, the oldest spaces go on early and are counted, so a long load with no frames cannot pile up space.
- **`LARP_F7_FILL_WAIT`** (on by default; 0 as before): when the title fills a vertex copy again, its bytes go up into the same space on the copy queue. Now the copy queue first waits for everything already sent to the graphics and compute queues, which may still read the bytes being replaced.
- **`LARP_F7_MESH_CUT=0`** (on without it): the mesh cut counter of f7.57 (patches 0122, 0123) takes no reading, so no copy or barrier of its own goes into the title's lists, as in f7.50. Its prep programs still count into the buffer, which changes nothing they dispatch or draw. This is the one default-on change between f7.50 and f7.57 that touches the title's lists; a desk reading of 0103–0124 found the rest off until set, or logging, or (0116's rounding bound) inside translations the frozen cache key keeps as f7.50 made them. Set it for an A/B whose only difference from an f7.50 run is this patch.
- Lines: one at the start for each switch, then `pieces (f7.58 rest, …)` 20 s after the first streamed piece and every 30 s after that: spaces released and moved on; of those, how many the old rule would have freed within 3 frames of their release, while a list the title recorded before the release could still be unsent (the proof count: another piece could have taken the space then and that list drawn from its bytes), and how many could not be judged; how many were pushed on early, the space waiting now and at most, and how many submissions carried a refill, and how many of those made the copy queue wait.

**Cost.** Memory: the space released in three frames, up to 256 MB, on top of the pieces (about 470 MB in fix try 8); the minute line says how much. Speed: a refill's copy, and the submission behind it, now waits for the work before it. On a frame with refills, the copy and both GPU queues drain first, so there is less overlap between the CPU and the GPU and no async compute across it; the frame times show how much, and `LARP_F7_FILL_WAIT=0` is the A/B. The fill wait covers only work already sent: a list recorded before a refill and sent after it still reads the new bytes. Closing that too would take copy-on-write refills through the rest, a larger change kept for later.

**Checked here.** It type-checks for Windows with and without the diagnostics feature, and its five tests pass in a stand-alone copy; the workflow runs them on the Windows machine. An independent reading found no hang: every value the copy queue now waits for is already signalled on its queue, behind work that waits for no later copy. Its findings went in: an own buffer counts its piece's bytes against the 256 MB cap, not its whole buffer; a value is waited for once; and the counts are named for what they count.

**What we expect.** If late lists reading reused space are the cause of the wrong shapes, they are gone, and the proof count is well above 0 in a moving scene. If the shapes stay and that count is 0, this hazard does not fire and is not the cause; the switches can then be set to 0 for an A/B on speed.

**Result (fix try 9, 21 Dec).** Not fixed: about 4 of 15 pictures still had a wrong large shape, as in fix try 6. The count line: 151,338 spaces released, all of them held for 3 frames; the old rule would have freed every one within 3 frames. Reused space read by late lists is not the cause.

## Patch 0126: the mesh stand-in draws no vertex it did not write, and waits for the title's mesh barriers (f7.59)

**Why.** On this phone mesh draws run through a stand-in: a compute pass runs each mesh group and writes its vertices and triangles into a slot, and a draw then reads the slot. Before each group runs, the stand-in marks every triangle slot culled, but it leaves the vertex records as they were. A triangle the group writes is drawn if its three vertex numbers are below the program's declared maximum, not below the number of vertices the group actually wrote. So a triangle that names a vertex the group never wrote draws whatever the slot held before: zeros give a fan of spikes from the centre of the picture, and an earlier draw's vertices give a shape that looks real but belongs elsewhere [inferred: read in the code; no run has counted it]. The fix tries so far ruled out direct memory, compaction, batching and reused geometry space. The position guard the stand-in already has is off on Wine, and turning it, or the stand-in's clear switch, on would change the translated programs and so need a warm-up.

**What it does (runner only, no translation change, so no warm-up).**
- **`LARP_F7_MESH_UNWRITTEN`** (on by default; 0 as before): two small passes of the runner's own around each batch. Before the mesh groups run, a preset pass writes a marker value (a NaN with its own bit pattern) into the position of every vertex slot of every group the batch will run. A barrier follows, so every vertex the title's program writes lands after the marker. After the groups, and after a second barrier, a check pass looks at every live triangle: if a corner's position still holds the marker, bit for bit, the triangle is marked culled and counted. The check runs before anything reads the slots (the plain draw, every compaction pass, the index passes), so no path can draw a marked vertex.
- **`LARP_F7_MESH_ORDER`** (on by default; 0 as before): the title's barriers that the console scopes to the mesh stage now also cover the stand-in's compute, and a batch of direct mesh draws opens with the global barrier an indirect batch already has.
- A page that shaders read by address and whose copy is refused now says why, once for each page and reason. The old line said "the copies are made now" even when they were not, and in fix try 9 one page was refused every frame for two minutes.
- Lines: one at the start for each switch, then every 5 s: triangles dropped for an unwritten vertex, live triangles checked, items guarded and items skipped by path, and the three mesh programs with the most dropped triangles.

**Cost.** Two dispatches and one or two barriers per batch, plus a small read-back every 5 s. Draws outside a batch, and the fused-index path (off under Wine), are counted, not guarded.

**Checked here.** It type-checks for Windows with and without the diagnostics feature; the check's decision and the count line's ranking pass in a stand-alone copy, and both programs compile to SPIR-V and validate. The workflow runs the tests on the Windows machine, the programs' own compile among them.

**What we expect.** If unwritten vertices cause the fans and the foreign shapes, both are gone and the dropped count is above 0, mostly in a few programs. If the shapes stay and the dropped count is 0, the fault is upstream of the stand-in: the programs' inputs.

## Patch 0127: the light stand-in's samples held by their largest channel (f7.60)

**Why.** Fix try 11 (22 Dec, 07:59 UTC; its settings ran on f7.58, so f7.59's guard was not in it) left coloured dots, tinted surfaces and wrong shapes. In the video the sky kept its colour while white paper moved, so the tint is in the scene's light, not in the grading. The runner's light stand-in (`ambient.rs`) averages the light the visible surfaces sent out the frame before into cells, and its keep pass holds each sample by its luminance over a limit of 20. Luminance weighs green heavily and blue lightly, so against white a pure blue sample passes at 13.9 times the limit, red at 4.7 and green at 1.4. A few runaway reflection texels (the census had red 8,192, green 41.5 and blue 16,896) then tint every matte surface violet-blue [inferred from the code and the census].

**What it does (runner only, no translation change, so no warm-up).**
- **`LARP_F7_AMBIENT_CHANNEL_LIMIT`** (on by default; 0 as before): the keep pass holds each sample by its largest channel instead. White and grey are held exactly as before; a saturated glint counts no more than a white one. The stand-in's passes are the runner's own and are compiled at start.
- One line at start says which limit is in use.

**Cost.** None measurable: the same pass, one different line.

**Checked here.** It type-checks for Windows; the switch and the arithmetic have tests (white held alike, a pure blue sample held to white's top, the census glint inside the limit, a dim sample untouched), and every ambient pass is compiled with and without the new limit on the Windows machine.

**What we expect.** If runaway glints feed the tint, the scene's colour cast steadies and the light on matte surfaces turns neutral. The dots on glossy spots come from the reflections themselves and are not changed by this.

## Patch 0128: the mesh stand-in's words its program does not write read 0 (f7.61)

**Why.** The GPU session read the 21 Dec census in frame order: the earliest runaway colour is in the full lit picture the title's deferred lighting writes, with a new hue and size each frame, before the reflection filters [F7] [inferred]. The lighting reads the picture's material buffers, and on mesh draws those take each vertex's and each primitive's values from the runner's mesh stand-in. Each group's slice of the stand-in's buffer holds the primitives' index words, then the vertex records, then the per-primitive records (material, tint, IDs), and a slice is reused draw after draw. f7.59 guards only each vertex's position. Any other word the title's program does not write (a normal, a texture coordinate, a colour, a per-primitive value) kept what an earlier draw left there: a foreign value, different each frame [doc].

**What it does (runner only, no translation change, so no warm-up).**
- **`LARP_F7_MESH_CLEAR_REST`** (on by default; 0 as in f7.60; it rides on `LARP_F7_MESH_UNWRITTEN`): f7.59's preset pass also sets every vertex word other than the position marker to 0, and marks every per-primitive word. After the program, f7.59's check pass sets the still-marked record words of each drawn primitive to 0. So a word the program does not write reads 0, a neutral default, and nothing more is culled. The translator's own clear of the same records (`LARP_MESH_EMU_CLEAR`) is part of the translation and needs a warm-up; this one does not.
- The f7.59 count line gains: how many drawn primitives with a per-primitive record held a word their program did not write, of how many, and the three programs with the most.
- The count line's skipped items (no position, fused index, immediate draws) now say that their records are not cleared either.
- At info level, once per frame-rate line, the two lines that split the relay's waits for the card by what they settled for (a synchronous submission or present, a memory value, title memory changed or read, a step of ours, lists in the air, a fence wait), until now at debug only: they show what the serial world frame waits on.

**Cost.** The preset now writes the whole slice instead of one word per vertex, so the stand-in's writes about double. Expect a few percent to perhaps 15 % more stand-in GPU time; the frame times will show it.

**Checked here.** It type-checks for Windows; the record clear and the new counts have tests, and the CI compiles both runner programs again.

**What we expect.** If records left unwritten feed the colours, the new count is above zero for the programs that draw the tinted and dotted surfaces, and the tint and dots go with them. If it is 0, this cause is ruled out.

## Patch 0129: the guard proves its marks landed, names large primitives, and covers the immediate draws (f7.62)

**Why.** Fix try 11 ran on f7.59 (22 Dec, 08:16 UTC): f7.59's guard dropped 0 of about 686 million live primitives over 914,365 guarded items, and the wrong shapes, tint and dots all stayed [F7]. Nothing showed that the marks ever landed where the check reads. In the same run, 16,076 mesh draws took the immediate path, which f7.59 and f7.61 do not reach: none on the title screen, then 71 to 74 a frame in the yard (about 34 direct, 37 indirect), as in fix tries 6, 9 and 11 [F7]. Those are the programs that write buffers or images, use root UAVs or read memory by address, and the counted or multi-command indirect draws [doc].

**What it does (runner only, no translation change, so no warm-up).**
- **Control:** the check also counts the vertex slots below the program's maximum that still hold the marker after the program, referenced or not. Most groups fill fewer than the maximum, so this must be large; 0 would mean the marks never reach the words the check reads, and the guard's zeros would mean nothing.
- **Large primitives:** for each kept primitive whose three corners are in front of the camera, the check counts per program those spanning more than half the screen in x or y. The five programs with the most are named every 5 s, to match against the wrong plates in the video.
- **Immediate draws:** the preset and check of f7.59 and f7.61 now wrap the direct and indirect immediate paths too, so their unwritten vertices are dropped and their unwritten words read 0 as in batches. A direct immediate draw opens with the global UAV barrier a batch has had since f7.59 (under `LARP_F7_MESH_ORDER`). A line every 5 s names the immediate draws by program, direct or indirect, with the reasons taken from the program's stages (buffer stores, image stores, root UAVs, reads by address, structures, listed walks) and the draw's own (counted or multi-command, split, batching off), and how many were guarded.
- No new switch: it rides on `LARP_F7_MESH_UNWRITTEN` and `LARP_F7_MESH_CLEAR_REST`.

**Cost.** Two more small dispatches and two barriers per immediate draw (about 70 a frame in the yard), and the check reads every vertex slot once more. Small next to the stand-in's own work.

**Checked here.** It type-checks for Windows; the large test, the control counts and both new lines have tests, and the CI compiles both guard programs again.

**Build.** Workflow run 51011801936 (run 209, 22 Dec 2026) published `f7-runner-vodka-legacy-0.8.5-f7.62-run209`: `vodka-legacy.exe`, 32,274,432 bytes, SHA-256 `c59427b29f212d6eeaaff8055148dc8650897ba8fcb185d0f0178c051a20ba92`, build id `v0.8.5-vodka-f7.62`; the `f759_` to `f762_` tests passed on Windows. f7.60 (run 203) and f7.61 (run 207) built and passed their tests, but their prereleases were refused (HTTP 403) because the next push changed the workflow file while they ran; f7.62 holds both.

## Patch 0130: view heap slots hold the copy they show; shadow maps counted apart (f7.63)

**Why.** Fix try 12 ran on f7.62 (22 Dec, 09:07 UTC). At 260 s the device was lost on a GPU read at an address in no live buffer, a translation fault. It matches the fault of 21 Dec 15:17 UTC, which came with other memory settings [F7]. The oldest unfinished submission of both runs holds the one program on file that reads title memory by address [F7]. The guard's control showed its marks landing, and all immediate draws were guarded [F7]. The program's reads by address go through a directory of 64 KiB pages to a numbered copy, and through that number's view in a run of slots in each view heap [doc]. When a copy's number was given back, its copy was let go at once. A view heap's run is made again only when a list on that heap next readies such a program [doc]. So a list recorded before the number went to another copy could, when it ran, find the new copy's entry in the directory but read through the old view, at the new copy's offset, into a buffer that may already have been freed [inferred]. That would be a GPU page fault in no live buffer, as both runs show. This is a likely cause, not a proven one.

**What it does (runner only, no translation change, so no warm-up).**
- `LARP_F7_MEMORY_HOLD` (on unless `0`/`off`/`false`/`no`): each view heap slot keeps the copy it shows until the slot shows another. A number given back lets its copy go only after every submission running then has finished. An old view then reads bytes that still exist: at worst wrong bytes, never a freed buffer.
- A line (info) counts the view heap slots that went from one copy's view straight to another's: each was a window for the fault above.
- The mesh stand-in's large-primitive count is split. Pipelines with a colour target (camera views) are counted by program. Depth-only pipelines (shadow maps, where large primitives are normal) go into one total.
- `LARP_F7_COLOUR_CENSUS_AT` also takes a program's 16-digit hash.

**Cost.** Copies a view heap slot shows stay until the slot is made again, and given-back copies until the work then on the card has finished: a little more memory held for a few frames.

**Checked here.** It type-checks for Windows; the switch, the depth-only count and the census hash match have tests.

**Build.** Workflow run 213 was cancelled before it finished: f7.63 was not published, and f7.64 holds it.

## Patch 0131: a line of what the presents showed (f7.64)

**Why.** In the video of fix try 12 (22 Dec, 09:07 UTC), 7 of the 63 pictures shown were old ones, each exactly 3 presents back, all in the first 20 s; the meter over the picture moved on [F7]. The runner's swap chain has 2 buffers, and its copy of the shown title texture goes to the queue behind the same submission lock as the title's lists, so a slip in the runner would show a picture 2 back, not 3 [doc]. A 3-image swap chain below the runner, whose image reaches the display before the card has finished it, would show one 3 back [inferred].

**What it does (runner only, log-only, no warm-up).** At each present it records the title texture shown, the back buffer index the copy went to, whether the copy was sent and whether `Present` succeeded. Every 10 s one line gives: the presents; the title textures shown in turn (how many distinct ones in the last 8); a texture shown twice in a row; a back buffer index that did not move on; copies not sent; failed presents; and the frames of the first 8 odd cases. If the old pictures come while all of these stay normal, they come from below the runner.

**Checked here.** It type-checks for Windows; the counts and the line have a test.

**Build.** Workflow run 215 published `f7-runner-vodka-legacy-0.8.5-f7.64-run215` (patches 0001–0131): `vodka-legacy.exe` 32,285,184 bytes, SHA-256 `da59e837e60a0f5c0ec3a165a8013cf60a75f9f6a5900f3497c27a76b7283c74`, matching `SHA256SUMS` and GitHub's digest; runtime only, no warm-up.

## Patch 0132: the marker waits for its phase; a second replacement folder (f7.65)

**Why.** In the run of 21 Dec 15:12 UTC the marker of `LARP_F7_MARK_AT` filled the scene colour from frame 2827, 100 s before the first phase that names `mark` began: before the first phase the first phase's levers held [F7]. In fix try 13 (22 Dec, 10:18 UTC) the two replacement filters were not used: the owner's hard step is putting files into the runner's own folder [F7].

**What it does (runner only, no warm-up).**
- Before the first phase of `LARP_F7_PHASES`, its levers hold except `mark` and `clear`, which wait for a phase that names them: no marker or clear reaches a picture outside its phase.
- After the first replacement folder the runner reads a second, `LARP_F7_SHADER_REPLACE_2` (default `D:\F7\shader-replace`, the phone's Download/F7; empty, `0` or `off`: none), with the same names and layout. A program the second folder has runs that folder's file and its variants, never a mix. A missing folder, the first folder itself or one that cannot be read changes nothing. A start line gives how many replacements came from each folder and how many of the second's lack a `heap-2097152` copy (on the phone, with the wide view heap, such a file runs the translation; each is warned of).
- Like any change of replacements, it changes the warm manifest's identity, so the first start after it describes every pipeline again (its blob found on disk); only the replaced programs' pipelines are compiled anew [doc].

**Checked here.** It type-checks for Windows; the phase gate and the merge of the two folders have tests.

**Build.** Workflow run 218 published `f7-runner-vodka-legacy-0.8.5-f7.65-run218` (patches 0001–0132): `vodka-legacy.exe` 32,285,184 bytes, SHA-256 `0e621b82e94f91443d6a6d1f9779ab0838bb4808962ec172bcbe46aec3d5b95a`, matching `SHA256SUMS` and GitHub's digest; runtime only, no warm-up.

## Patch 0133: discarded pool textures start at zero (f7.66)

**Why.** In fix try 13 (22 Dec, 10:39 UTC) the reflection filters' output held texels near its format's top, while their input was clean [F7]. On the console a texel of a discarded target that no pass writes reads zero; here it reads whatever the memory held [inferred].

**What it does (runner only, no warm-up; off unless `LARP_F7_DISCARD_ZERO=1`).** A pooled texture the title discards from undefined into a written layout (render target or unordered access) is cleared to zero before its first writer in the same list. One start line, the first 24 textures named, and a count once a minute.

**Checked here.** It type-checks for Windows; what waits to be cleared has a test.

## Patch 0134: the clear names its first writer; a named placement (f7.67)

**Why.** In fix try 15 (22 Dec, 11:23 UTC) the clear of `LARP_F7_CLEAR_AT` stood right before the reflection filter only in its first frame, and that frame's output was clean (0 texels over 256). In every later frame it went before an earlier pass that writes the same texture, and the bad texels came back (up to 27,629 of 409,440) [F7].

**What it does (runner only, no warm-up).**
- `named` among a program's places (`LARP_F7_CLEAR_AT=<program>:r<slot>+<dword>,named`) clears its textures only right before that program's first dispatch of each frame, after any earlier writer. The start line then says "(f7.67 named: right before its first dispatch of each frame)".
- With or without `named`, when the first pass of a frame that binds a followed texture for writing changes program, a line names it, its hash and how it binds the texture (the first 32 changes).
- The clear's counts are said once a minute, so a run ended from the quick menu still shows whether it acted every frame.

**Checked here.** It type-checks for Windows; the value's form has a test.


**Build.** Workflow run 221 published `f7-runner-vodka-legacy-0.8.5-f7.67-run221` (patches 0001–0134, from commit `2b4c3e5df3`): `vodka-legacy.exe` 32,315,904 bytes, SHA-256 `bcf27168e68c2cb465a347a39c2858b936b5bd1d9d899a327b4cd22a78e1711a`, matching `SHA256SUMS` and GitHub's digest; runtime only, no warm-up.

## Patch 0135: a placed view's copy from the texture written last (f7.68)

**Why.** In fix try 16 (22 Dec, 14:31 UTC) the reflection filter's output was clean after the filter in all 25 looks, yet the history step after it wrote runaway values in all 7, the same every frame and never decaying [F7]. The history step reads its last output through a view the title places in that memory in another format (R9G9B9E5 over R32_UINT), and the runner fills such a view by a copy from one texture per address: the one made there last, not the one written last [doc]. Its bad texels read as the bits of a two-channel 16-bit picture whose upper half is a large negative number [F7, decoded at the desk].

**What it does (runner only, no warm-up).**
- `LARP_F7_ALIAS_SOURCE=written` (off unless set): of the textures the host writes at a placed view's address, of the view's shape, the copy comes from the one the host's lists bound for writing last (unordered access, render target, depth, a copy's destination); with none written yet, as before. A start line says so.
- When a placed view's copy source changes, the view is copied into anew from the new one; for the first 64 changes of a run a line gives the view's address, format and size, the source's format, flags and last writer, and the formats of every texture the host writes at that address.
- `LARP_F7_COLOUR_CENSUS_AT` takes places after a name (`<program>:r1+64:r0+528`): at its own points the program counts only those bindings, which lifts the four-a-call limit off the one wanted.
- `LARP_F7_CLEAR_AT` takes `watch` among a program's places: its texture is followed and its first writer of each frame named, never cleared. The first-writer line gives the view's format.

**Checked here.** It type-checks for Windows; the census places and `watch` have tests.


**Build.** Workflow run 225 published `f7-runner-vodka-legacy-0.8.5-f7.68-run225` (patches 0001–0135, from commit `c093d450c4`): `vodka-legacy.exe` 32,313,344 bytes, SHA-256 `9ca26810a80e8b6746cdcaf00494a7e8f8889d17690e65460751f35209c229a6`, matching `SHA256SUMS` and GitHub's digest; runtime only, no warm-up.

## Patch 0136: a dispatch waits for its compute pipeline instead of being dropped (f7.69)

**Why.** The runs set `LARP_F7_COMPUTE_WAIT_MS=500`: a dispatch whose compute pipeline a worker has not made within half a second is dropped and the frame goes on. In the 21 Dec 15:12 UTC session 139 dispatches were dropped that way by frame 3,061, and the line that says so names only the latest program, at most every 10 s, so 6 of them were named [F7]. A program the title dispatches only on a change (such as a relight of the reflection cube maps) loses its one dispatch there, and what it writes stays stale until the next change [inferred]. Two programs the runs asked to describe never printed a line, the cube-map relight among them [F7].

**What it does (runner only, no warm-up).**
- `LARP_F7_COMPUTE_KEEP=1` (off unless set; with `LARP_F7_COMPUTE_WAIT_MS`): past the budget the dispatch goes on waiting for the worker, at most 120 s, instead of being dropped. The title's watchdog is fed while a pipeline is queued. Each program that waited past the budget is named once, with how long it waited. Its price is a hitch the first time a slow program is used.
- Every compute program a dispatch of was dropped while its pipeline was made is named once, with the frame.
- The colour census decodes a named program's packed R9G9B9E5 history images (R32_UINT) at its own points; in f7.68 a history named by its hash had no look of its output.
- `mesh_emu/frame` lines say why the mesh stand-in's batches ended: the next draw's ring slot was already in the batch, the batch was full, the render targets changed, or other.
- The console instructions the runner emulates by exception are counted by kind at info, every 30 s while they rise.

**Checked here.** It type-checks for Windows; the switch's parse and the census rule have tests.


## Patch 0137: a placed view's levels from their own writers (f7.70)

**Why.** The final light gathers sample the probes' light atlas through a view the title places in another format over the texture the probes write, with several levels blended [F7, from the title's views]. The runner fills such a view by copying every level from that one texture [doc]. In the 22 Dec 17:19 UTC run every copy source line named the first level's writers only; the program that writes the smaller levels was never named, and no view of those sizes appeared [F7]. If the title writes each smaller level through a texture of its own placed at that level's address, the host's copy never sees those writes, and the source's own levels keep what its heap piece held before: a texture the title places gets a piece of a heap that stays, which holds the previous texture's bytes [doc]. Bytes of an 8-bit colour texture with full alpha read as packed float colour give blue at 57,344 and red up to 63,488, the values the census found [F7, decoded at the desk].

**What it does (runner only, no warm-up).**
- `LARP_F7_ALIAS_LEVELS=placed` (off unless set): each level past the first of such a view is copied from the texture the host writes at that level's own address in the title's layout (that level's size and texel width; the one written last), where there is one; otherwise from the source's level, as before.
- `LARP_F7_ALIAS_LEVELS=placed,zero`: in addition, a level with no writer of its own reads zero instead of the source's level, so an earlier texture's bytes can never show.
- Once a view (the first 48), with or without the switch: a line `alias levels (f7.70)` gives each level's address, the textures the host writes there and the writer taken.

**Checked here.** It type-checks for Windows; the switch's parse has a test.


## Patches 0138 and 0139: slot labels for the runner's own slots (f7.71)

Written by the driver session; reviewed here. Built and published privately in Codebreakers (its own runner workflow, run 1 of 22 Dec 2026); this folder keeps the same patches so the two recipes stay level.

**Why.** With `LARP_F7_VIEW_CLASS` (f7.40) a translated program's typed loads and stores take the class (float, unsigned, signed) of the view bound at their slot from the host's table by slot. The host wrote that class only where the title writes a view into its heap. The slots the runner fills itself (staged views, a list's single slots), which every fixed table place reads through, stayed unmarked, so those reads always took the float access [doc]. On the Adreno 830 with Turnip, a float load through a view that one program both reads and writes, of a 32-bit whole-number format, returns the low 16 bits taken as a half and widened [F7, from the stored logs and the dumped programs]: job sizes of 8 to 30 groups came back as about 28 million, and the ray list's words lost their directions. A view a program only reads is loaded exactly. Since the fault sits in the runner, not in any one program, it is fixed for every program at once.

**What it does (runner only, no translation, cache key or warm-up change).**
- 0138: each slot of the runner's own gets the class of the format its view is really made in, written with its descriptor and its raw view shift by the slot's one maker, and taken off where the slot is made null. Raw, structured, constant and null views and samplers have none. On whenever `LARP_F7_VIEW_CLASS` is; `LARP_F7_SLOT_CLASS=0` turns it off. One start line, and three figures on the minute line (labels unsigned, signed, taken off).
- 0139: f7.70's look-up of each level's writer runs only where it is used (`LARP_F7_ALIAS_LEVELS` on, or the view's line still due), not at every read of a placed view.

**Checked here.** Read against the f7.40 code: the label shares the slot's dword in the table only with bits that the runner's own slots never had (the stride and the f7.55 atomic guard bits are written for the title's slots only), and the table's 2,097,152 dwords cover every slot of the heap, including the runner's. A test compares each format's class with the title-slot class for all formats 0 to 130.
