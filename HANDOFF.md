# Handoff: GTA VI memory wall, 16 Dec 2026 (20:42 UTC)

**The runner's direct-memory work has its own brief: [HANDOFF-runner-direct.md](HANDOFF-runner-direct.md).**

For the next session. Read `CLAUDE.md`, `research/STATE.md` and `chain/README.md` first, then this page, then `chain-inbox/2026-12-15-wrapper-loader-console/README.md` (lines WLD108–WLD118, WLL38–WLL40, WLO27–WLO30 hold this work's research). Delete this file once its items are done.

## Where it stands

GTA VI (`game_scarlett_master.exe` under the LARP runner `vodka-legacy.exe`) gets through its pipelines but is ended by Android's kernel (OOM) while the world loads. The 19:20 UTC run of 16 Dec [F7]: the runner counted 6,481 MB of GPU memory with the streaming pressure at its top level, the process committed 6,849 MB, and the phone was about 3 GB short [inferred]. No system setting closes the gap (WLL40); each GB taken off the GPU side returns a whole GB.

Run of 22:03 UTC (WLD120): presets A and B and texture detail 2 ran; the tiled alias pool saved 767 MB, the card's total fell only 459 MB, and the kernel ended the game again at about 451 s. Next: E with `LARP_STREAM_TOTAL_CAP=1`, then C and D, from a cool start, and the probe.

## Built and published this stretch (all downloaded and checked)

| What | Where | File, size, SHA-256 |
|---|---|---|
| App 1.4.17 (patch 0102), versionCode 46 | `refs/builds/gamenative-f7` (`6c8ecb49`), workflow run 49893343262 (run 124) | `GameNative-F7-795092a-app-modern-release.apk`, 169,749,663 bytes, `bca1ae089a2253ee9583c9d6975ca8426fdbb0a2915355bec9f4a439af52e677`. The unit tests, signing check and emulator install check passed. Sent to the owner at 20:37 UTC |
| Runner f7.4 (patches 0001–0004) | prerelease `f7-runner-vodka-legacy-0.8.5-f7.4-run12` | `vodka-legacy.exe`, 29,172,224 bytes, `62aa8f790d1166713f98d475c25311a8df244acfe2991b84eab5d33b64d1f7ab` |
| Turnip F7host1 (Banners-AIO r2 + patches 0001 spill fix, 0002 host-memory import) | prerelease `f7-turnip-v27.0.0-20261215-r2-F7host1-run4` | zip 2,673,184 bytes, `dcdfc5b01e169d599d18ca7f4cf97f04af6d76b7cd780efaa82b6e800535ea72` |
| VKD3D-Proton 3.2 F7 build 5 (`f7host5`, versionCode 9324) | prerelease `f7-vkd3d-v3.2-f7host5-9324-run24` | x64 `.wcp` `55071d79e01af169ee7db0915df162e3117a539a5475d18d19b13a524cb264a4`; arm64x `18c2acb7312ca377fdf795336bef63133590381d8faa329c0f36d6902d888d0a` |
| D3D12 probe, version 3 | source `kit/wine/tools/d3d12probe/`; compiled locally (mingw), **sent to the owner** | 343,095 bytes, `1c0ae7e58490db445937be68572d88fb46e0c38af14174082048f6a3af532bbf` |

App 1.4.17 adds, under the game's page › its ⋮ menu › **Try a set-up (F7 tests)** › **Variables and launch arguments…** › **Presets: LARP runners (vodka*.exe, larp*.exe), and swap for any game…**, five memory savers (one tap each), the driver arm `host-download` (F7host1) and VKD3D build 5 in place of the earlier 3.2 builds. Details: `kit/gamenative/README.md` (1.4.17), `kit/xbox-series/runner/README.md` (patch 0004), `kit/turnip/README.md` (patch 0002), `kit/vkd3d/README.md` (build 5).

## Still to do, in order

0. **App 1.4.18 (patch 0103):** Driver… makes a glibc container bionic (the probe's container could not be switched in its Config). Built (run 125) and sent to the owner; the owner runs the probe next.

Done at 20:42 UTC: the install check of run 49893343262 passed and is recorded (`kit/gamenative/README.md`, 1.4.17's Version line); the owner has the ranked plan below with the prerelease links; `.github/workflows/f7-runner.yml` defaults to `f7.4` and stops a build that lacks `LARP_F7_ALIAS_TILED_WINE` or `LARP_STREAM_TOTAL_CAP` (the published f7.4 holds both). Both items left wait on the phone:

1. **When the owner's runs come back:** read them and fold the results into the chain (WLO27–WLO30 say what we expect).
2. **Single copy, its third layer (task #41):** a "direct" Shadow kind in the runner (`shadow.rs` at `Plan::Mirrored`, Uploaded and Fed; `pieces.rs`) over heaps opened with `OpenExistingHeapFromAddress1` on the title's own pages: 64 KiB multiples, free the import before any decommit, no write watch on direct ranges, placed buffers with `D3D12_RESOURCE_FLAG_ALLOW_CROSS_ADAPTER`. **Probe 3 reported `works` on 16 Dec 23:21 UTC (WLD123): build it.** Read `shadow.rs` `Shadow` first: a copy carries write-watch page state, pending GPU writes and `before` snapshots, so a direct kind must make every copy-in and copy-back path a no-op (as `owned` does with a null `data`), with `data` the title's own address and `buffer` placed on the opened heap at a 64 KiB-aligned offset. About 1.6 GB is at stake (geometry 768, title copies 650, fed heap 174) [inferred].

## The plan for the owner (ranked; savings [inferred], none measured)

1. **Install app 1.4.17 and runner f7.4.** In GTA VI's container: under the game's page › its ⋮ menu › **Try a set-up (F7 tests)** › **Variables and launch arguments…** › **Presets: LARP runners (vodka*.exe, larp*.exe), and swap for any game…**: apply **A** (`LARP_UPLOAD_HEAP_RETAIN=0`, `LARP_ARENA_KEEP=64`; up to about 0.5 GB, safe) and **B** (`LARP_F7_ALIAS_TILED_WINE=1`, the tiled alias pool; 600–800 MB, untested under Wine and Turnip). Set the runner's Texture detail to 2 levels down (`LARP_TEXTURE_DETAIL=2` under Variables and launch arguments… › Add or change variables…, or `texture_detail = 2 levels down` under `[picture]` in the runner's `settings.ini`): the game's own Texture Quality may do nothing, as the runner's source finds no reader of it (WLD119). Play, then Export AI Diagnostics….
2. If still short: **C** (`LARP_WINE_NO_SPARSE=0`; up to 300 MB) and **D** (`LARP_MESH_EMU_MB=4`; about 128 MB). **E** (`LARP_STREAM_TOTAL_CAP=1` with ` --stream-budget 2500` in Launch arguments…; about 1 GB) only as a last resort: upstream saw stalled loads.
3. **The probe, in a container of its own:** Driver… › Banners-AIO r2 F7host1, VKD3D 3.2 (build 5), run `f7d3d12probe.exe`, read the line `GPU on the game's own memory`. Do not switch the game's own container to F7host1: a new driver build makes the game compile every pipeline again (about 53 minutes once).
4. Later, one at a time: Game mode (close other apps), a lower `--card-budget` (about 3000), RAM Plus as an A/B (WLO30).

## Notes for the next session

- Next free staged IDs: **WLD124, WLL42, WLO33** (WLD121–122, WLL41 and WLO31–32 are taken on branch `claude/inspiring-fermat-ijre86`, which also built the Turnip F7mem1, a GPU memory census, prerelease `f7-turnip-v27.0.0-20261215-r2-F7mem1-run6`). `research/STATE.md` and `chain/12-turnip-and-driver-loading.md` are at their byte budgets: stage new facts in `chain-inbox/2026-12-15-wrapper-loader-console/README.md`.
- Scratch work trees (`gnf7`, `vl085-src`, `mesa-r2`, `vk5`) live in the session's scratchpad and are gone with it; every patch is in `kit/`, so rebuild them from the patches.
- Actions artifacts cannot be downloaded here (the proxy blocks the blob host); release assets can, through `gh api <asset url> -H "Accept: application/octet-stream"`.
- Check `date -u` before any commit or patch date: three future dates were caught this stretch.
