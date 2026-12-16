# Memory as a barrier: what we can free, shrink and leave on disk (10 Dec 2026)

**The result first.** Memory can be cut a long way with switches that already exist, and the GameNative F7 app now frees Android's side of it (patch 0041, below). But memory is not the first wall for the Xbox Series runtimes. **Both LarpCity and MiniXS stop at start (exit 78) on a GPU without `SV_Barycentrics` or SM 6.6 mesh shaders, and the phone's probe reads both as missing.** No Adreno driver lists the barycentrics extension, so that one is a driver job before any memory work matters (see [README](README.md), "The second gate").

## 1. Where the memory goes on this phone

Everything comes out of one 15,102 MB of RAM [F7]: Android and its other apps, the app with Wine and FEX, the runtime's own memory, and what a PC keeps in a graphics card (textures, geometry, ray-tracing structures, compiled pipelines). With nothing else running, the probe of 9 Dec saw 4,004 MB free and a DXGI budget of 3,578 MB [F7]. Android also keeps up to 20 GB of compressed swap (zram; chain D10.15), which takes cold CPU memory, but memory the GPU driver has pinned for the GPU cannot go there [inferred]. So three pools:

| Pool | What fills it | What can be done |
|---|---|---|
| Android's side | other apps, cached processes | free it before Play and keep it free: patch 0041 |
| The runtime's CPU side | the title's image, its guarded pages, pipeline blobs | zram takes what is cold; keep pipelines on disk |
| The GPU's side (same RAM) | textures, geometry, ray-tracing structures, live pipelines | must fit in RAM: the runtime's streaming budget and texture caps |

## 2. Android's side: the memory suppressor (GameNative F7 patch 0041)

Since Android 14 no app may end another app's processes; `killBackgroundProcesses` reaches only its own [doc: Android 14 behaviour changes]. The one unrooted way is the adb shell's rights, lent through **Shizuku** with the owner's say. The app's game menu › **F7 tests** › **Memory…**:

- **Free memory now**: `am kill-all` (every cached background process) and `am force-stop` for the apps you ticked; the trace gets `F7 mem free` with available RAM before and after.
- **Apps to stop…**: your own installed apps, ticked once. A force-stopped app stays stopped (no alarms, no messages) until you open it.
- **Free memory at every Play: ON**: the same sweep at each game start, and again while playing whenever available RAM falls under 700 MB (at most once a minute).
- **Keep the chosen apps from running in the background**: Android's own Restricted battery mode (`RUN_ANY_IN_BACKGROUND ignore`) for the ticked apps, until turned off here, which gives them back their usual mode.
- **Why did the last sessions end?**: Android's own record of how the app's processes ended (low memory, crash, the user).
- **Android's child-process limit**: reads it, and can turn it off (the same as Developer options › Disable child process restrictions). Wine is all child processes.
- Always, with no permission: an `F7 mem` line every 30 s in the launch trace (available RAM, swap, and the RAM and swap of the game's whole process tree), so a run shows how much memory the game took and how much was left.

Nothing is disabled or removed; a restart of the phone undoes the sweeps. Set-up: the menu's **How to set up Shizuku**.

## 3. Textures

- **The runtime's streaming budget.** MiniXS sizes its texture and geometry residency from the adapter's memory and DXGI's live budget, and its own table puts 6 GB cards at `--series-s --stream-budget 1500` with Texture Detail −2 [doc: MiniXS setup table]. The phone's 3,578 MB budget is below that row, so start there or lower.
- **The card budget (16 Dec).** The runner goes by Direct3D's video memory budget, and on Turnip that is the memory in use plus nine tenths of what the phone has free, so it never holds the runner back: in the run of 16 Dec, 17:42 UTC, the world load took GPU memory to 8.3 GB and the phone thrashed [F7; doc: Mesa `tu_get_budget_memory`]. The runner's own `--card-budget MB` gives it a fixed one; GameNative F7 1.4.15 adds `--card-budget 4500` by itself on this phone (`F7_CARD_BUDGET_MB` sets another figure). Vodka Legacy 0.8.5 reads neither `LARP_MAX_TEX_DIM` nor `LARP_DYNAMIC_VRAM` (not in its source) [doc].
- **Caps:** `LARP_MAX_TEX_DIM` (largest texture side), `LARP_DYNAMIC_VRAM` (steps 2048 → 1024 → 512 px as the budget tightens), `LARP_KEPT_MIPS_MB=0` (no cache of unused mip levels) [doc: MiniXS environment variables].
- **The app's texture transcoder.** GameNative's Vulkan wrapper can turn BCn textures into ASTC: Edit container › Graphics › **BCn Emulation** (none, partial, full, auto; the container has auto), and, with the Wrapper driver, **Quality**: "Low (softer images, uses less RAM)", the default, is ASTC 8×8 at 2 bits a pixel; "High" is 4×4 at 8 bits [doc: GameNative source]. ASTC 8×8 is a quarter of BC7's size, so `full` could take far less texture memory than `auto`, if the wrapper keeps only the ASTC copy, at a cost in sharpness and in transcoding time [inferred; untested]. This lever works for GTA V Enhanced too, and patch 0041's `F7 mem` lines can judge it: one cool run with BCn Emulation `auto`, one with `full`, Quality Low in both.

## 4. Ray-tracing structures

`LARP_HW_RT=0` builds none: no acceleration structures in memory, and the runtime lights the world with its ambient fallback [doc]. MiniXS does this by itself when DXR 1.1 is missing. With our VKD3D patch the phone reports tier 1.1, so for a memory-first run set `LARP_HW_RT=0` by hand.

## 5. The 95,000 pipelines

- **On disk, not in RAM.** MiniXS writes compiled pipelines to disk blobs and releases them from memory, "saving over 11 GB of system RAM compared to keeping every pipeline resident" [doc: MiniXS FAQ]. Keep that on.
- **Fewer kept at once:** `LARP_DRAWN_PIPELINE_LIMIT` (default 5,120 used pipelines kept during warm-up) can go lower, at the price of more compiling while playing [doc].
- **The driver's own copy:** Turnip's disk cache is set by the container's `MESA_SHADER_CACHE_MAX_SIZE` (GameNative sets 512 MB) [doc]. The first start compiles for a long time on Turnip (chain D12.46): a warm-up, never a test.

## 6. A starting set, for when the gates pass (all untested)

`--console series-s --stream-budget 1500`, `LARP_HW_RT=0`, `LARP_KEPT_MIPS_MB=0`, `LARP_MAX_TEX_DIM=1024`, `LARP_DRAWN_PIPELINE_LIMIT=1024`, `LARP_ALIAS_SHARE=1` (already its default under a 12 GiB budget), Memory… › Free memory at every Play ON, and Max Device Memory in Edit container › Graphics set no higher than the free RAM the trace shows. What we expect: it starts and spends its first start compiling; then the `F7 mem` lines show whether available RAM stays above 700 MB.

## Sources

MiniXS at `8a58d63`: `docs/environment-variables.md`, `docs/faq.md`, `docs/setup-and-quickstart.md`; LarpCity at `f6ce6b9`: `crates/larp-gpu/src/host.rs`; GameNative at `c1dc119`: `XServerScreen.kt` (BCn and ASTC variables); the owner's probe report of 9 Dec 22:53 (GX102). Chain inbox GX104–GX108.
