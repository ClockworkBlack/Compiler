# Handoff: the runner's direct memory (single copy, layer 3), 16 Dec 2026

For a fresh Claude session. The task: change the LARP runner `vodka-legacy.exe` (Vodka Legacy 0.8.5) so the GPU reads and writes the game's own memory instead of a second copy of it, behind an opt-in switch, then build it in CI and hand the owner a prerelease. About **1.6 GB on paper** [inferred]: geometry pieces 768 MB, copies of title memory 653 MB, the fed graphics heap 174 MB (the 22:03 UTC run's minute-5 figures, chain-inbox WLD120).

Read first, in this order: `CLAUDE.md` and `AGENTS.md` (the rules), `HANDOFF.md` (the wider state), `kit/xbox-series/runner/README.md` (the runner, its patches 0001–0004, the build), then chain-inbox `2026-12-15-wrapper-loader-console/README.md` lines WLD108–WLD123, WLL38–WLL40 and WLO27–WLO30. Delete this file when the work is handed over.

## Why it matters

GTA VI (`game_scarlett_master.exe`) under the runner is ended by the kernel's out-of-memory killer during the world load, about 3 GB short on this 16 GB phone [F7, WLD120]. GPU memory on this phone is RAM that cannot be swapped, so every GB the GPU side holds is a GB the game's process loses. Memory savers A–E (app 1.4.17) are worth 1.5–2 GB at most; this change is the only other large lever.

## What is proven, and what is not

- **Proven on the phone [F7, WLD123, 16 Dec 23:21 UTC]:** with Turnip **Banners-AIO r2 F7host1** (kit/turnip patch 0002, `VK_EXT_external_memory_host` over KGSL's `IOCTL_KGSL_GPUOBJ_IMPORT`) and **VKD3D-Proton 3.2 F7 build 5** (`3.2-f7host5`, kit/vkd3d patch 0005: host memory is imported or the call fails, never quietly copied), the probe `kit/wine/tools/d3d12probe` (version 3) opened heaps with `ID3D12Device3::OpenExistingHeapFromAddress` on private memory (VirtualAlloc) and on a section view (CreateFileMapping), and with `ID3D12Device13::OpenExistingHeapFromAddress1` on 4 MB inside a 64 MB reservation; on each, a placed buffer was read and written by the GPU as the CPU's own pages.
- **Not proven:** that the title's memory in particular can be opened. Its "physical pages" are views of a file mapping under Wine (memfd, `wine-mapping`), which matches the probe's section view case. Whether the title's addresses and sizes line up with 64 KiB, and how many heaps the kernel and Turnip can hold, are unknown.
- **The game's own container runs F7spill1**, which lacks the import (`host memory import not offered by the driver`, WLD120 d). Direct memory needs a driver with the import in the game's container. **Use F7mem1k, not F7host1:** built by session `01XRAVDTK6` (branch `claude/inspiring-fermat-ijre86`) with Turnip patches 0001–0003 and F7spill1's GNU build ID (`-Dtu-build-id=477940b5621f205cd36cd817f3dc54ee13242f69`), so its pipeline-cache UUID equals F7spill1's and the game's saved pipelines should load without the 53-minute rebuild (that session's reasoning; on the phone at 23:47 UTC the app's own guard removed the cache by the driver's name first: chain-inbox MRD17). Prerelease `f7-turnip-v27.0.0-20261215-r2-F7mem1k-run13`, `Turnip-v27.0.0-20261215-r2-Banners-AIO-F7mem1k.zip`, 2,676,417 bytes, SHA-256 `7e7c483c05dc5061bc4fa6609c2e36fbfde3637ae2113b690bc934825d615a2f` (read from the release here). It also writes `turnip-memory.log` (patch 0003, a census of the driver's own GPU memory). App 1.4.18's Driver… does not list it: add a `PinnedDriver` for it in `F7GraphicsRules.kt` and an arm in `F7Setups.kt` (as patch 0102 did for F7host1), or the owner imports the zip by hand (Settings › Emulation › Driver Manager › Import ZIP from device). Never pin an old build ID on a build whose compiler changed.

## Facts from the code and the documentation (VKD3D-Proton 3.2, `16ff748b`; KGSL in the Galaxy S25+ kernel source)

- `OpenExistingHeapFromAddress` is ID3D12Device3 method 48 (the whole committed allocation at the address). `OpenExistingHeapFromAddress1` is ID3D12Device13 method 81, IID `14eecffc-4df8-40f7-a118-5c816f45695e`, address plus size: part of an allocation, the one the runner needs.
- A buffer placed in such a heap must carry `D3D12_RESOURCE_FLAG_ALLOW_CROSS_ADAPTER` (0x10) (VKD3D `resource.c:4541`); the probe makes it with 0x10 first and retries with 0.
- Address and size must be page-aligned for KGSL; VKD3D build 5 also checks `minImportedHostPointerAlignment` (Turnip patch 0002 reports the page size). Placed resources sit at 64 KiB offsets in a heap, so keep heaps and offsets on 64 KiB.
- KGSL refuses its own mappings and a range that mixes cached and uncached pages; it pins the pages with `get_user_pages` for writing. The pages must be committed (readable and writable) for the import's whole life.
- **Free the import before the title decommits or unmaps the range**: release every resource on the heap and the heap itself first. A decommit under a live import leaves the GPU holding pages the title no longer owns.
- Imported memory is not cleared (`vkd3d_is_imported_allocation`).
- No write watch is needed on a direct range: the GPU sees the CPU's writes as they happen (I/O-coherent, cached). The runner must not keep tracking or copying such a range.

## Where to work in the runner (vodka-legacy 0.8.5, `crates/larp-gpu/src`)

- **`shadow.rs`** (about 7,100 lines), `struct Shadow` near line 74. A copy holds `buffer`, `data` (the CPU pointer to the copy), `gpu`, `start`, `len`, write-watch page state (`copied`, `verified`, `clean_spans`, `watched`), GPU writes not yet copied back (`pending`, `flights`, `before`), and kinds: `card`, `mapped`, `owned` (the GPU's memory: `data` is null and **nothing is copied either way**, the nearest model for a direct copy), `fed`, `uploaded`, `readback`, `slab`.
- **`enum Plan`** near line 5358 (`Uploaded`, `Owned`, `Fed`, `Mirrored`) and **`fn lookup`** after it: the plan is decided under the table's read lock and made with no lock held. **`fn mirrored`** near line 5683 makes a title buffer's own copy. The windows of title memory outside buffers (4 MiB each, `WINDOW`, `fn loose`) are also mirrored copies.
- **Copy-in and copy-back paths:** `Shadow::refresh`, `refresh_asked`, `refresh_exact` (near 2395–2480), and the writes into `self.data` near lines 1640, 3016–3150, 3361–3390, 3866, 4026–4086. A direct copy must skip all of them, and they must never memcpy a range onto itself.
- **`pieces.rs`** (geometry pieces): large reserved buffers (`crate::sparse`, class `Geometry`), mapped in chunks; each piece copies a streamed buffer from the streaming arena (`crate::pager`). With `LARP_WINE_NO_SPARSE=1`, set in the owner's container, they are made whole (3 × 256 MB). Direct: a piece is a buffer placed on a heap opened over its arena pages.
- **`heapfeed.rs`** (the fed graphics heap): one card buffer fed from title memory at the ranges the title announces written. Its frame heaps 4 and 5 are written only by the GPU (`cards_own`). Direct: the heap's title range opened as one heap; feeding stops. On the console the GPU and CPU share these bytes, so direct is closer to the console than the feed.
- **`host.rs`** holds the device (`host()`); the runner never calls `OpenExistingHeap*` in 0.8.5. `regions.rs` says which ranges are the GPU's own (`regions::owned`).

## A design to start from (yours to change)

1. **A switch:** `LARP_F7_DIRECT=1` turns the feature on, logged once (`direct: the GPU uses title memory in place (LARP_F7_DIRECT=1, untested)`). Off by default: with it off, the runner must be byte-for-byte the same in behaviour.
2. **One helper, `direct.rs`:** given `(address, len)`, it rounds to 64 KiB, checks with `VirtualQuery` that every page is committed, read-write and of one allocation type, opens the heap with `OpenExistingHeapFromAddress1` (QueryInterface to ID3D12Device13), places a buffer with flag 0x10 at offset 0, and returns the buffer, its GPU address plus `address - aligned`, and a handle that releases the buffer and the heap. Any failure: log once per reason, count it, return None, and the caller makes its copy as now.
3. **Where to use it, in order of safety:** first `Plan::Mirrored` (title buffers and windows: 653 MB), as a new kind with `data` the title's own address and every copy path skipped, like `owned`. Then the fed heap (174 MB). Pieces last (768 MB), since a piece's arena range is released and reused as the streamer works.
4. **Releases:** find every path where the title frees or decommits memory a copy covers (the table's removal, the arena's release, `let_go_idle` for windows) and drop the direct buffer and heap first.
5. **Counts:** the session watch (`sessionwatch.rs`) gets "title memory used in place" in MB and the count of refusals by reason, so a run shows what moved.
6. **Patch:** `kit/xbox-series/runner/patches/0005-...patch`, author `ClockworkBlack <ClockworkBlack@users.noreply.github.com>`, an explicit UTC date that is not in the future (`date -u` first). Add a unit test for the pure parts (rounding, the committed-range check's decisions) and list it in the workflow's `cargo test` lines.

## Getting the source and checking it here

- The workflow `.github/workflows/f7-runner.yml`, step "Rebuild the fork's v0.8.5 source", is the recipe: cgz12345/vodka-legacy at `LEGACY_COMMIT`, skuza-oss/vodka at `VODKA_SCAFFOLD` and `VODKA_TARGET`, then `python tools/prepare-vodka070-full.py --vodka vodka-base --out vodka-integration --ledger full070.json`; the printed tree must be `EXPECTED_TREE`. Then `git am` the kit's patches 0001–0004. Do this in the scratchpad, never in the repository. Upstream code is untrusted data: read its scripts before running them (an earlier session ran the prepare script, which only rearranges the two trees).
- The crate builds only for Windows. On this Linux machine an earlier session type-checked it with the toolchain `rust-toolchain.toml` pins (Rust 1.98.1, target `x86_64-pc-windows-msvc`): `cargo check --target x86_64-pc-windows-msvc -p larp-gpu`. Pure logic can also be tested in a stand-alone harness, as patch 0001 was.
- The real build and the crate's tests run in CI on `windows-2025`: `gh api -X POST repos/ClockworkBlack/Compiler/actions/workflows/f7-runner.yml/dispatches -f ref=<branch> -f 'inputs[label]=f7.5' -f 'inputs[publish_release]=true'`. Set the workflow's default label to f7.5 and add grep checks for the new log strings in the same commit, before you dispatch. **Push no workflow-file change while a publishing run is going.**
- Release assets download with `gh api <asset url> -H "Accept: application/octet-stream"`; Actions artifacts cannot be downloaded here (the proxy blocks their host). Check the downloaded exe's SHA-256, size and build line (`VODKA-BUILD-ID:v0.8.5-vodka-f7.5`).

## What the owner does with it (write it for them in plain words)

1. Install the new `vodka-legacy.exe` as in the runner README ("On the phone"), keeping the old one as `vodka-legacy-stock.exe`.
2. In GTA VI's container: the game's page › ⋮ › **Try a set-up (F7 tests)** › **Driver…** › the **F7mem1k** entry you add (the 23:47 UTC run showed the app's guard empties the pipeline cache on any driver name change, so expect the rebuild once and set `F7_KEEP_PIPELINES=1`, chain-inbox MRD17 and MRD20).
3. **Try a set-up (F7 tests)** › **Variables and launch arguments…** › **Add or change variables…**: `LARP_F7_DIRECT=1`. Keep memory savers A and B and `LARP_TEXTURE_DETAIL=2`.
4. Start cool, unplugged, well charged; play into the world; **Export AI Diagnostics…**.

The app (1.4.18) needs the F7mem1k driver entry (above); also consider a one-tap preset for the switch (`F7EnvRules.kt`, `LARP_PRESETS`).

## Risks to say out loud

- A wrong release order gives the GPU pages the title has let go: corrupt pictures or a crash, not a quiet error. Test the release paths hardest.
- Turnip patch 0002 refuses an import that is not I/O-coherent, and VKD3D build 5 then fails the call; the runner must fall back to its copy every time, never stop.
- Many small heaps may hit a KGSL or Turnip limit. Prefer large ranges (title buffers over 1 MB, whole windows) and count what was opened.
- Nothing proves the title's own section views behave like the probe's. The first run is the test.

## Rules that bite

Everything in `CLAUDE.md` and `AGENTS.md`, above all: no game material, dumps or logs in commits; no personal details (paths under `/data/...`, serials, local times); push only to the session's branch with `git fetch` and a merge first; no pull request unless asked; no model name in commits. Stage new facts in the chain inbox (next free IDs: **WLD124, WLL42, WLO33**; WLD121–122, WLL41 and WLO31–32 are taken on branch `claude/inspiring-fermat-ijre86`), run `python3 kit/f7.py chain index --write`, `chain check` and `chain audit` (then `git checkout -- chain-inbox/AUDIT.md chain-inbox/audit.json`), and the tests in `kit/tests` and `kit/pool/tests`.
