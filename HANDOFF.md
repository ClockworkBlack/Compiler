# Handoff: GTA VI memory wall, 17 Dec 2026 (07:20 UTC)

For the next session. Read `CLAUDE.md`, `research/STATE.md` and `chain/README.md` first, then this page, then the staged lines it names. Delete this file once its items are done.

## Where it stands

GTA VI (`game_scarlett_master.exe` under the LARP runner `vodka-legacy.exe`) reaches its world on the Fold 7 at 0.5 to 1.4 fps and ends within 4 to 10 minutes: by a memory kill (Android's or the kernel's), or with the GPU device lost after a wait of about 2 s [F7, the five runs of 17 Dec on runner f7.4: chain-inbox MRD26–MRD29, MRD35–MRD42, MRL19, MRL22, MRL24].

**Built on 17 Dec, not run on the phone:** runner **f7.5**, which lets the GPU use the game's own memory in place of a second copy (the "direct memory" of the old `HANDOFF-runner-direct.md`, now done and deleted), with the memory report's P2 (smaller card heaps and windows) and P6 (back-pressure). Every part is behind a variable and off until set. App **1.4.24** has the presets; Any F7mem Turnip (F7mem1k to F7mem4, the other session's) has the host-memory import it needs. What each switch does and how to read a run: `kit/xbox-series/runner/README.md` (patches 0005–0011, "The first runs on f7.5").

**Since 03:10 UTC (the same day):** four owner runs on f7.5 (chain-inbox WLD135–WLD138): two ended with the game crashing in its own code, one showed `LARP_F7_DIRECT=1` using nothing in place, one with all switches held 360 MB in place with RAM and swap unchanged and the GPU at 99 %. The driver session then found that one kernel submit a frame holds the GPU time (about 750 ms cool, about 1,800 ms hot, device lost at 2 s). **Runner f7.6** answers both: counters of what each megabyte is, four memory switches, the span, a GPU timer by list and queue call, and a split of queue calls (WLD139–WLD146, WLL49–WLL51, WLO42–WLO47). **App patch 0110 (1.4.25)** keeps the heavy apps down; it is being amended after a second review and has not been built.

## Built and checked

| What | Where | File, size, SHA-256 |
|---|---|---|
| Runner f7.5 (patches 0001–0011) | prerelease `f7-runner-vodka-legacy-0.8.5-f7.5-run21`, workflow run 49962040001 (run 21) | `vodka-legacy.exe`, 29,337,088 bytes, `2b9aac97fcf67680cfcfd09fda4d08549989c7a06d290deec4189c8e9af58dfe`. 54 new tests passed on the Windows machine; downloaded and checked for its build line and switch names. Sent to the owner at about 03:05 UTC |
| Runner f7.6 (patches 0001–0019) | prerelease `f7-runner-vodka-legacy-0.8.5-f7.6-run25`, workflow run 49985483082 (run 25) | `vodka-legacy.exe`, 29,565,952 bytes, `a9755ac698a60e3e4d9b419b0d5e0c50d7086f413fe07c37905817dfe569ecca`. 58 new tests passed on the Windows machine; downloaded and checked. Sent to the owner at about 06:05 UTC. Patches 0012–0015 were read independently; 0016–0019 were under a third reading when this was written (`kit/xbox-series/runner/README.md`, Builds) |
| Runner f7.7 (patches 0001–0024) | prerelease `f7-runner-vodka-legacy-0.8.5-f7.7-run29`, workflow run 49996171616 (run 29) | `vodka-legacy.exe`, 29,684,736 bytes, `afab08644aef17fb2d07c2e91e4f8fa6d862e8f35766a24202dc2cddb591789b`. 21 new tests passed on the Windows machine; downloaded and checked. Sent to the owner at about 07:25 UTC, before its independent reading had reported |
| App 1.4.26 (patches to 0111), versionCode 55 | `refs/builds/gamenative-f7` (`8678efd`), workflow run 49993780454 (run 129, attempt 2), built from `bfdf7ba` | `GameNative-F7-1f1069b-app-modern-release.apk`, 169,870,587 bytes, `36a040a8e97241c21e8d0d02675b214f8abe60b3983c21ce76b548e70d9e7ae0`. Tests and signer check passed; manifest holds 1.4.26 and the boot receiver. Sent to the owner at about 07:15 UTC |
| App 1.4.24 (patches to 0109), versionCode 53 | `refs/builds/gamenative-f7` (`7efccf6b`), workflow run 49957710767 (run 128), built from `06aa01c` | `GameNative-F7-b55f492-app-modern-release.apk`, 169,773,947 bytes, `dac7ec253eedf931df2354e7e35689aef1beef92af5ebf389e7bad711665dd7c`. Unit tests, signing check and the emulator install check passed. Sent to the owner at about 02:45 UTC |
| Turnip F7mem2 (the other session's, branch `claude/awesome-bohr-i69w8v`) | prerelease `f7-turnip-v27.0.0-20261215-r2-F7mem2-run16`; in the app's Driver… list from 1.4.23 | zip 2,676,777 bytes, `c21860cb46b00585b6fe5b801615b02d95a6a22eb9f1f351df823e3938162f6d` |

Two independent readings of the runner code (by agents that did not write it) found no fault that crashes or corrupts in what they could follow; what they found that cost is fixed in patches 0010 and 0011, and what they could not check is listed in the runner's page (patch 0011).

## Still to do, in order

0. **The runs on f7.6** (`kit/xbox-series/runner/README.md`, "The runs on f7.6"; chain-inbox WLO42–WLO47): the timer's question is answered by `LARP_CARD_TIMES=1` (the driver session's MRD50, MRD51); then the two older suspects; then memory, largest first. The f7.4 comparison for the crashes (WLO41) is still open.
0. **Runner f7.7** (patches 0020–0024; chain-inbox WLD149, WLL52, WLO48): built (row above); its first run, `LARP_CARD_TIMES=1` with `LARP_F7_PROGRAM_INFO=715da27a0501263f,5ff1c28eb25904c0` (the runner README, "The runs on f7.7"). An independent reading of 0020–0024 and a reading of the four faults behind the colour speckle (WLD150) were running at 07:20 UTC; their reports go to the session's scratch maps, `review-f77.md` and `colour-flashes-report.md`, and their findings into 0025+.
0. **For f7.7, once the counters have run:** small copies placed in shared slots (the "placed" figures say what it is worth), uploaded objects in place, a cap on the sharpest texture level (`texture objects: block-compressed with a full mip chain`), the game's loaded data on storage.
1. **The owner's runs, one change a run, cool and unplugged** (chain-inbox WLO33–WLO37 say what we expect): run A, f7.5 on the F7mem driver last run and no new variable; run B, `LARP_F7_DIRECT=1`; then `=2`, `LARP_F7_DIRECT_HEAP=1`, `LARP_F7_BACKPRESSURE=1`, `LARP_CARD_HEAP_MB=32`, and `LARP_F7_DIRECT_PIECES=1` last. Read each export against the "How to read a run" lists and stage the figures.
2. **The 2 s GPU timer** (MRL19, MRL24, MRL27, the other session's): f7.5 does not split submissions. Turnip F7mem4 times each kernel submit on the GPU; a split in Turnip's KGSL submit or in the runner follows from its first run.
3. **If geometry in place keeps most pieces** for starting off a 64 KiB line (WLO36): place streamed geometry inside larger blocks in place; a design of its own.
4. **If `LARP_F7_DIRECT=1` keeps few windows in place** because shaders write them with no size (WLD130): give those writes a size, or tell only what changed.
5. Fold the staged lines into the chain when the runs are in: WLD124–WLD134, WLL42–WLL45, WLO33–WLO38 here; the MRD, MRL and MRO lines in `chain-inbox/2026-12-16-memory-research/`.

## Notes for the next session

- Next free staged IDs in `chain-inbox/2026-12-15-wrapper-loader-console/README.md`: **WLD151, WLL53, WLO50** (WLD121–122, WLL41 and WLO31–32 were taken on branch `claude/inspiring-fermat-ijre86`). `research/STATE.md` and `chain/12-turnip-and-driver-loading.md` are at their byte budgets: stage new facts in the inbox.
- The runner is Windows-only code. Here it can only be type-checked (`cargo check --target x86_64-pc-windows-msvc -p larp-gpu` with stand-in MSVC tools and `dxc`); its tests run on the Windows machine in `f7-runner.yml`. Rebuild a work tree from the recipe in that workflow and `git am` the kit's patches.
- A push that touches `kit/turnip/patches/` or `f7-turnip.yml` starts a driver build on the pushing branch, and its hand-over step overwrites `refs/builds/f7-turnip` with the default label: cancel it, or dispatch with the label you mean.
- Actions artifacts cannot be downloaded here (the proxy blocks the blob host); release assets can, through `gh api <asset url> -H "Accept: application/octet-stream"`.
