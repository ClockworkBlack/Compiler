# F7 runner: Vodka Legacy 0.8.5 with lazy zeroing and mapping counts (16 Dec 2026)

**What it is:** the owner's runner for Xbox Series titles, [Vodka Legacy](https://github.com/cgz12345/vodka-legacy) v0.8.5 (GPL-3.0-or-later, a fork of [skuza-oss/vodka](https://github.com/skuza-oss/vodka)), built here from its own source recipe with eleven patches. One file comes out: `vodka-legacy.exe`. **Build f7.5 (17 Dec) adds patches 0005 to 0011: the GPU using the game's own memory in place of a second copy (0005, 0008, 0009), smaller card heaps and windows (0006), slower streaming while the phone swaps in (0007) and what two independent readings found (0010, 0011). Every one is behind a variable and off until set; none has run on the phone. The steps are under "On the phone".** **Build f7.1 ran on the phone once (16 Dec): lazy zeroing left only 16 MB unwritten in the first 52 s, so it is not the fix; the run ended at the kernel's limit of 65,530 mappings (the Builds table). Build f7.2 ran four times (16 Dec, 13:37–13:57 UTC): its counters show the runner's own share of the mappings is small (`kernel_mappings_at_least` 310 to 643 of 39,000 to 64,500), so the runner's views are not the source; what grows is Android's allocator's 512 KiB blocks, about 21,000 of them, 10.5 GB (chain-inbox WLD83–WLD87).**

**Why:** on 16 Dec the title's process on the Fold 7 grew from 4 GB to 15 GB in about 16 s, right after its first frames, with 3.3 GB of GPU memory beside it, on a phone with 15.1 GB [F7]. Four of five runs ended during or soon after that burst (Android's memory killer three times, exit code 3 once, the process gone without a record once). Of the 15 GB, 8.5 GB was the process's own memory in compressed swap, and by the phone's memory figures that swap can have cost little real memory [inferred: the compressed store's own count is not readable], which is what pages holding one repeated value cost. The runner's source says the title "zeroes memory with a `clzero` loop all through a frame". So most of the burst is most likely the title writing zeros into memory it was just given and then never uses [inferred].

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

## Build

`.github/workflows/f7-runner.yml` (by hand, **publish_release** for a download on the phone). Start a publishing run at the branch's head and push no workflow change while it runs: on 16 Dec GitHub refused the release of a run whose commit was no longer the head after another workflow file changed (run 5), and allowed it from the head (run 6). It follows the fork's recipe: `cgz12345/vodka-legacy` at `2a724bba` (tag v0.8.5), whose `tools/prepare-vodka070-full.py` merges `skuza-oss/vodka` at `8c65543e` and `ad61e457` (v0.7.0) into source tree `42ed93a2`; the patches here with `git am`; AMD's FidelityFX headers by the fork's `tools/fetch-ffx.ps1`; `cargo build --locked --release -p larp` on `windows-2025`. Before the pack it runs the patches' own tests (the loader's, the mapping counts, the pressure table, and for f7.5 the rules of memory in place, the smaller heaps and windows and the back-pressure: 65 or so, none needs a GPU) and checks that the program holds its build id and each patch's switch name (`LARP_LAZY_ZERO`, `LARP_F7_MOST_DROP`, `LARP_F7_ALIAS_TILED_WINE`, `LARP_STREAM_TOTAL_CAP`, and the f7.5 names from `LARP_F7_DIRECT` to `LARP_F7_DIRECT_HEAP_REMAP`); the label defaults to `f7.5`. The prerelease carries the program, its SHA-256, the patch, the prepare script's ledger and `SOURCE.txt` (the commits): that is its Corresponding Source. The fork's other files (shader-replace, D3D12, FSR, XeSS) are not built, fetched or published here.

## On the phone

1. Download `vodka-legacy.exe` from the prerelease (the build's row below).
2. The game's menu › **Files… (edit, copy, paste, .ini editor)** › open the runner's folder (`vodka-legacy-vodka-patch`).
3. Select `vodka-legacy.exe` › **Rename** › `vodka-legacy-stock.exe` (the way back).
4. **Import…** › **Files… (pick several)** › the downloaded `vodka-legacy.exe`.
5. The game's menu › **Environment…**: remove `WINE_F7_MEMFD` if it is still there (two runs with `0` ended sooner, not later).
6. Play, then **Export AI Diagnostics…**. The first log line names the build: `VODKA-BUILD-ID:v0.8.5-vodka-f7.5` (f7.4, f7.3, f7.2 and f7.1 for the builds before).

### The first runs on f7.5

One change per run, each from a cool start and unplugged, each ending with **Export AI Diagnostics…**. Keep VKD3D-Proton `3.2-f7host5`, `VKD3D_CONFIG` and the launch arguments as they are.

1. **Run A: the new runner and driver, no new variable.** App 1.4.24; the game's menu › **Try a set-up (F7 tests)** › **Driver…** › **Banners-AIO r2 F7mem2** (or F7mem3 if you imported its zip); keep `F7_KEEP_PIPELINES=1` in **Environment…** for the first run on a new driver. It should play as f7.4 did, with more figures in the log. This is the baseline the next runs are read against.
2. **Run B: `LARP_F7_DIRECT=1`** (the game's menu › **Environment…**, or the app's preset). The loose windows of the game's memory in place.
3. Then, one per run and only while the run before looked right: `LARP_F7_DIRECT=2`; `LARP_F7_DIRECT_HEAP=1`; `LARP_F7_BACKPRESSURE=1`; `LARP_CARD_HEAP_MB=32`; and last `LARP_F7_DIRECT_PIECES=1`.
4. **If a run shows wrong pictures, missing geometry or a crash it did not have before:** take that run's variable out first. Only if that does not help, go back to the driver before (F7mem1k), then to `vodka-legacy-stock.exe`.

What to look for is in each patch's section above ("How to read a run"). The saving does not show in the app's count of GPU memory; it shows on the `F7 mem` lines and in how long the run lasts.

## Builds

| Build | Patches | Run | Result on the phone |
|---|---|---|---|
| f7.1 | 0001 | Workflow run 49734206611 (run 2, 16 Dec 2026), prerelease `f7-runner-vodka-legacy-0.8.5-f7.1-run2`: `vodka-legacy.exe`, 29,150,720 bytes, SHA-256 `9a90f63c3f4c59aa6391852849890fc4bef743bf12a453e24b9ea55cf38cfa4f`. The rebuilt source tree matched `42ed93a2` on the Windows machine, and the loader's `lazy_zero` and `clzero_patch` tests passed there before the build | **Run once, 16 Dec 07:08 UTC, with app 1.4.11** [F7]: `patched=6 … lazy=true host_clzero=true`; the one lazy-zero line, at about 52 s, reads `left_unwritten_mb=16 pages_left_unwritten=4317 pages_written_and_zeroed=1152`, so the zeroing loops are a small route at least that far and the patch saved almost nothing. The run ended at about 75 s at 65,523 of 65,530 mappings, not by a memory kill (chain-inbox WLD74–WLD77) |
| f7.2 | 0001, 0002 | Workflow run 49748755475 (run 6, 16 Dec 2026), prerelease `f7-runner-vodka-legacy-0.8.5-f7.2-run6`: `vodka-legacy.exe`, 29,158,400 bytes, SHA-256 `faeeaf8b65c8d7f054cd2057258983f6633f704c3a34cfe3f6180bf4b245e62f`. The source tree matched, the loader's tests and patch 0002's `view_counts` test passed on the Windows machine; the download holds the build id `v0.8.5-vodka-f7.2`, `LARP_MAP_COUNTS` and the new log line. Run 5 built the same patches from the commit before and passed every test, but GitHub refused its release (HTTP 403): the branch's workflow files had changed after the run began; run 6, started at the branch's head, published | Four runs on 16 Dec (13:37–13:57 UTC; chain-inbox WLD83, WLD87): `views=563 mb=1578 kernel_mappings_at_least=310 place_jump=300 alias_pool_views=551 guard_blocks=0 guard_runs=0` at 13:40's plateau, `views` 885–896 and `kernel_mappings_at_least=643` at the 13:53 run's end, 121.5 s into the game; lazy zeroing had left 15, 47 and 78 MB unwritten at 30 s steps. The runner's views and guards are not what fills the mapping limit |
| f7.3 | 0001–0003 | Workflow run 49885928141 (run 10, 16 Dec 2026), prerelease `f7-runner-vodka-legacy-0.8.5-f7.3-run10`: `vodka-legacy.exe`, 29,152,768 bytes, SHA-256 `24b5bc8503552c81f73cce6605965e18b2cccbb1a69bc67692b8e7b2f7496c99`. The crate's pressure tests ran on the Windows machine before the pack | Not run; f7.4 holds the same change |
| f7.4 | 0001–0004 | Workflow run 49891810192 (run 12, 16 Dec 2026), prerelease `f7-runner-vodka-legacy-0.8.5-f7.4-run12`: `vodka-legacy.exe`, 29,172,224 bytes, SHA-256 `62aa8f790d1166713f98d475c25311a8df244acfe2991b84eab5d33b64d1f7ab`. Downloaded and checked: the file holds the build line `v0.8.5-vodka-f7.4` and both switch names, `LARP_F7_ALIAS_TILED_WINE` and `LARP_STREAM_TOTAL_CAP` | **Run three times on 17 Dec** (00:58, 01:35 and 01:49 UTC, on Turnip F7mem1k; chain-inbox MRD26–MRD29, MRD35–MRD39) [F7]: the world drew at 0.5 to 1.4 fps; the first and third run ended with the GPU device lost (`0x887A0005`) after one wait of about 2 s, the second by Android's memory killer at 356 s. |
