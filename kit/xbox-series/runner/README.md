# F7 runner: Vodka Legacy 0.8.5 with lazy zeroing and mapping counts (16 Dec 2026)

**What it is:** the owner's runner for Xbox Series titles, [Vodka Legacy](https://github.com/cgz12345/vodka-legacy) v0.8.5 (GPL-3.0-or-later, a fork of [skuza-oss/vodka](https://github.com/skuza-oss/vodka)), built here from its own source recipe with two patches. One file comes out: `vodka-legacy.exe`. **Build f7.1 ran on the phone once (16 Dec): lazy zeroing left only 16 MB unwritten in the first 52 s, so it is not the fix; the run ended at the kernel's limit of 65,530 mappings (the Builds table). Build f7.2 has not run.**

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

## Build

`.github/workflows/f7-runner.yml` (by hand, **publish_release** for a download on the phone). Start a publishing run at the branch's head and push no workflow change while it runs: on 16 Dec GitHub refused the release of a run whose commit was no longer the head after another workflow file changed (run 5), and allowed it from the head (run 6). It follows the fork's recipe: `cgz12345/vodka-legacy` at `2a724bba` (tag v0.8.5), whose `tools/prepare-vodka070-full.py` merges `skuza-oss/vodka` at `8c65543e` and `ad61e457` (v0.7.0) into source tree `42ed93a2`; the patches here with `git am`; AMD's FidelityFX headers by the fork's `tools/fetch-ffx.ps1`; `cargo build --locked --release -p larp` on `windows-2025`. The prerelease carries the program, its SHA-256, the patch, the prepare script's ledger and `SOURCE.txt` (the commits): that is its Corresponding Source. The fork's other files (shader-replace, D3D12, FSR, XeSS) are not built, fetched or published here.

## On the phone

1. Download `vodka-legacy.exe` from the prerelease (the build's row below).
2. The game's menu › **Files… (edit, copy, paste, .ini editor)** › open the runner's folder (`vodka-legacy-vodka-patch`).
3. Select `vodka-legacy.exe` › **Rename** › `vodka-legacy-stock.exe` (the way back).
4. **Import…** › **Files… (pick several)** › the downloaded `vodka-legacy.exe`.
5. The game's menu › **Environment…**: remove `WINE_F7_MEMFD` if it is still there (two runs with `0` ended sooner, not later).
6. Play, then **Export AI Diagnostics…**. The first log line names the build: `VODKA-BUILD-ID:v0.8.5-vodka-f7.2` (f7.1 for the build before).

## Builds

| Build | Patches | Run | Result on the phone |
|---|---|---|---|
| f7.1 | 0001 | Workflow run 49734206611 (run 2, 16 Dec 2026), prerelease `f7-runner-vodka-legacy-0.8.5-f7.1-run2`: `vodka-legacy.exe`, 29,150,720 bytes, SHA-256 `9a90f63c3f4c59aa6391852849890fc4bef743bf12a453e24b9ea55cf38cfa4f`. The rebuilt source tree matched `42ed93a2` on the Windows machine, and the loader's `lazy_zero` and `clzero_patch` tests passed there before the build | **Run once, 16 Dec 07:08 UTC, with app 1.4.11** [F7]: `patched=6 … lazy=true host_clzero=true`; the one lazy-zero line, at about 52 s, reads `left_unwritten_mb=16 pages_left_unwritten=4317 pages_written_and_zeroed=1152`, so the zeroing loops are a small route at least that far and the patch saved almost nothing. The run ended at about 75 s at 65,523 of 65,530 mappings, not by a memory kill (chain-inbox WLD74–WLD77) |
| f7.2 | 0001, 0002 | Workflow run 49748755475 (run 6, 16 Dec 2026), prerelease `f7-runner-vodka-legacy-0.8.5-f7.2-run6`: `vodka-legacy.exe`, 29,158,400 bytes, SHA-256 `faeeaf8b65c8d7f054cd2057258983f6633f704c3a34cfe3f6180bf4b245e62f`. The source tree matched, the loader's tests and patch 0002's `view_counts` test passed on the Windows machine; the download holds the build id `v0.8.5-vodka-f7.2`, `LARP_MAP_COUNTS` and the new log line. Run 5 built the same patches from the commit before and passed every test, but GitHub refused its release (HTTP 403): the branch's workflow files had changed after the run began; run 6, started at the branch's head, published | not run |
