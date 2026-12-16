# F7 runner: Vodka Legacy 0.8.5 with lazy zeroing (16 Dec 2026)

**What it is:** the owner's runner for Xbox Series titles, [Vodka Legacy](https://github.com/cgz12345/vodka-legacy) v0.8.5 (GPL-3.0-or-later, a fork of [skuza-oss/vodka](https://github.com/skuza-oss/vodka)), built here from its own source recipe with one patch. One file comes out: `vodka-legacy.exe`. **Nothing here has run on the phone.**

**Why:** on 16 Dec the title's process on the Fold 7 grew from 4 GB to 15 GB in about 16 s, right after its first frames, with 3.3 GB of GPU memory beside it, on a phone with 15.1 GB [F7]. Four of five runs ended during or soon after that burst (Android's memory killer three times, exit code 3 once, the process gone without a record once). Of the 15 GB, 8.5 GB was the process's own memory in compressed swap, and by the phone's memory figures that swap can have cost little real memory [inferred: the compressed store's own count is not readable], which is what pages holding one repeated value cost. The runner's source says the title "zeroes memory with a `clzero` loop all through a frame". So most of the burst is most likely the title writing zeros into memory it was just given and then never uses [inferred].

## Patch 0001: leave pages that are zero already unwritten

- Fresh memory from Windows is zero. Writing zeros to it makes every page real; only reading it does not (an untouched page that is read stays the system's one shared zero page).
- The runner already replaces the title's zeroing loops with code of its own on processors without the console's `CLZERO` instruction. The patch does that on every host (FEX has `CLZERO`, so the stock runner leaves the loops alone on the phone), and the new code checks each whole page first: all zero, the page is stepped over unwritten; anything else, it is zeroed as before.
- The result in memory, in the registers and in the flags is the same as the title's own loop.
- **`LARP_LAZY_ZERO=0`** (the game's menu › **Environment…**) turns it off: the stock runner's behaviour, for an A/B.
- The runner's log (guest-stdout.log in the session's folder) says once `clzero: patched zeroing loops into native thunks patched=N … lazy=true`, and then every 30 s while it changes `lazy zero: whole pages the title zeroed since start left_unwritten_mb=… pages_written_and_zeroed=…`. **`left_unwritten_mb` is the memory the patch kept from being used.**

**What we expect, and why it could fail:** if the inference holds, the game's process stays several GB smaller during its first load and the burst of swapping goes away. It fails if the title zeroes with ordinary writes and not with these loops (then `patched=0` or a small `left_unwritten_mb`), or if most of the zeroed memory is written soon afterwards anyway. A page that is partly written costs a little more time than before (it is read, then written).

**Checked here:** the new machine code runs natively on x86-64 through a stand-alone harness (the crate builds only for Windows): 12 limit registers, 600 random ranges each, against a model of the title's loop (memory, RAX, flags, both registers kept); a range of read-only zero pages that a single write would fault on; a changed constant makes both tests fail. The crate type-checks for Windows. The workflow runs the same tests on Windows before it builds.

## Build

`.github/workflows/f7-runner.yml` (by hand, **publish_release** for a download on the phone). It follows the fork's recipe: `cgz12345/vodka-legacy` at `2a724bba` (tag v0.8.5), whose `tools/prepare-vodka070-full.py` merges `skuza-oss/vodka` at `8c65543e` and `ad61e457` (v0.7.0) into source tree `42ed93a2`; the patches here with `git am`; AMD's FidelityFX headers by the fork's `tools/fetch-ffx.ps1`; `cargo build --locked --release -p larp` on `windows-2025`. The prerelease carries the program, its SHA-256, the patch, the prepare script's ledger and `SOURCE.txt` (the commits): that is its Corresponding Source. The fork's other files (shader-replace, D3D12, FSR, XeSS) are not built, fetched or published here.

## On the phone

1. Download `vodka-legacy.exe` from the prerelease (the build's row below).
2. The game's menu › **Files… (edit, copy, paste, .ini editor)** › open the runner's folder (`vodka-legacy-vodka-patch`).
3. Select `vodka-legacy.exe` › **Rename** › `vodka-legacy-stock.exe` (the way back).
4. **Import…** › **Files… (pick several)** › the downloaded `vodka-legacy.exe`.
5. The game's menu › **Environment…**: remove `WINE_F7_MEMFD` if it is still there (two runs with `0` ended sooner, not later).
6. Play, then **Export AI Diagnostics…**. The first log line names the build: `VODKA-BUILD-ID:v0.8.5-vodka-f7.1`.

## Builds

| Build | Patches | Run | Result on the phone |
|---|---|---|---|
| f7.1 | 0001 | Workflow run 49734206611 (run 2, 16 Dec 2026), prerelease `f7-runner-vodka-legacy-0.8.5-f7.1-run2`: `vodka-legacy.exe`, 29,150,720 bytes, SHA-256 `9a90f63c3f4c59aa6391852849890fc4bef743bf12a453e24b9ea55cf38cfa4f`. The rebuilt source tree matched `42ed93a2` on the Windows machine, and the loader's `lazy_zero` and `clzero_patch` tests passed there before the build | not run |
