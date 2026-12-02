# Banana Native F7

A build of [Banana Native](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative) (GPL-3.0-or-later) for the Fold 7: the official release named in [`pins.env`](pins.env), plus the upstream fixes in [`picks.tsv`](picks.tsv) and our own patches in [`patches/`](patches). It installs next to the official app as **Banana Native F7** (`dev.nxnative.android.f7`), with its own storage. No game files are in this folder or the APK.

## What this build adds to v0.3.54

| Change | From | Why |
|---|---|---|
| Keep cave walls closes the depth pass at only every 3rd occlusion report (`occlusion_split_every 3`, `DM_VK_OQ_SPLIT_EVERY`) | upstream PR #629 (merged 30 Nov 2026), both commits | v0.3.54 splits at every report: on an Adreno 830 Hyrule Field drops from 20.1 to 12.5 fps. At every 3rd report the scenery stays put (0 drop-outs in 32 and 30 screenshots), for about 1 ms of GPU time at the 30 cap |
| Keep cave walls **on by default** with Qualcomm's driver (a `recommend` row; your own choice wins) | our patch `0002` | The Fold 7 runs Ocarina on Qualcomm's driver, where rocks, walls and trees otherwise blink out |
| `DM_VK_HOSTMEM_ARENA`: the Qualcomm driver's memory blocks from one arena (on by default on Qualcomm) | upstream PR #776 (merged 1 Dec 2026) | Long Ocarina sessions end at the memory-map limit (about 65,530). With it, an Adreno 830 was at 45,498 maps after 185,000 frames instead of 56,846 after 144,000, same frame rate |
| `DM_VK_PUSH_AFTER_SET`: a workaround for Qualcomm's driver reusing push descriptor state (on by default on Qualcomm) | upstream PR #661 (open, not merged yet) | White, yellow and blue shards inside Kokiri Forest on Qualcomm's driver. Gone on an Adreno 830, GPU time unchanged |
| `t_android_auto` updated for #776 and #661 together | our patch `0001` | Each PR's test expects only its own new rule |
| Bounded pipeline waits: a draw waits at most 200 ms for its background pipeline (`DM_VK_PSO_WAIT_MS`), and one frame's waits share 100 ms (`DM_VK_PSO_WAIT_FRAME_MS`); slow background pipelines save the cache | upstream commits `d4f981c9`, `f744687a`, `0b97da12`, `7a62dac9` (24 Nov 2026, merged after v0.3.54) | On the Fold 7, Ocarina's first save load from a fresh cache built its first frame's pipelines on the frame path: one frame took 35.7 s, and a crash lost what it had built |
| Fewer compiles at once when memory is short: `DM_VK_PSO_MEM_KEEP_MB` (2048) keeps memory back before a second compile starts, and `DM_VK_PREWARM_MEM_MB` defaults to 4096 | our patch `0003` | Same crash: two compiles and extra prewarm threads at 2.4-2.8 GB available while other apps held 7.4 GB in zram; 2.3 GB of the game went to swap and Android closed it. Phones with 6 GB or more free compile as fast as upstream |

Left out on purpose: shader, translator and code-rewriter changes (they make the app ask to Prepare again), and fixes measured only on Turnip (#523, #525, #620).

## Your prepared game keeps working (no new Prepare)

Banana Native decides whether a pack is current with two keys, computed from the packer tools inside the APK:

- **Code** (`<module>.android.key`, `scripts/pack_android.py` `rewrite_keys`): the rewriter files in `dm/tools`, the game's module, the profile's `patches.py`, and only the `build` and `fps_decouple` rows of `game.tsv`.
- **Shaders** (`v-<DMSH_VK_CHAIN>` and `inputs.tsv`, `dm/gfx/tools/dmsh_chain.py`): the chain version, the profile's shader tables, and only its `nvn_*` and `shader_*` rows.

The picks and patches change the host (`dm/gfx/vk_android`), the profile reader (`game.py`), two `game.tsv` rows that neither key reads (`occlusion_split_every`, a `recommend` row), and the switch lists. Every build runs [`scripts/check_pack_fit.py`](scripts/check_pack_fit.py), which compares every input of both keys between the official v0.3.54 APK and ours and fails the build if one differs. It also compares the whole APK entry by entry (`apk-compare.txt`), and the packer libraries are copied from the official APK byte for byte.

## Install

1. In the **official** app: Ocarina's page › **Saves** › **Back up saves** (to `/sdcard/Switch2/save-backups`), then **Storage** › **Export pack…**.
2. Install the F7 APK. The official app stays installed.
3. In **Banana Native F7**: **Add game** (the same dump), game page › **Storage** › **Import pack…**, then **Saves** › **Restore saves**.
4. Game settings › **GPU driver**: System. **Keep cave walls (Qualcomm)** shows as on by itself once the app has checked the driver (after the first start). Leave it on.
5. Check the game's log (⋯ › **Share log**):
   - the `switches:` line has `DM_VK_OQ_SPLIT_PASS=1`;
   - `[auto]` lines show `DM_VK_HOSTMEM_ARENA=1` and `DM_VK_PUSH_AFTER_SET=1` because of driver ID 8;
   - a `driver arena:` line follows each `memory maps:` line;
   - there is no red line saying a switch is not part of this build.

**Before the first save load in F7** (its pipeline cache starts empty): restart the phone and open nothing else, and consider turning Samsung's RAM Plus off (Settings › Device care › Memory). The first load builds hundreds of pipelines; later ones reuse them.

The F7 app is a test build: it doesn't offer official updates, and the official app's updates don't touch it. When the new team's first release comes out, you can move to it the same way (export pack, back up saves).

## Signing

**With your own key, off GitHub:** every build pushes its APK to the ref `refs/builds/banana-f7` (not a branch or tag). Fetch it with `git fetch origin refs/builds/banana-f7` and sign it with `scripts/sign_apk_v2.py <apk> <signed.apk> <keystore.p12>` (needs `pip install cryptography`). The script swaps in a v2 signature and leaves every file in the APK where it is. Keep the keystore out of this repository: it is public.

**Or on GitHub:** set the repository secret `F7_DEBUG_KEYSTORE_B64` (the one the GameNative F7 build uses). Without either, every run signs with a new key, and you have to uninstall the old F7 app first (back up saves first).

## Changing the build

- **Another upstream fix:** add a line to `picks.tsv` (commit SHA, a tab, the paths to take, and optionally the ref to fetch it from and the row tables to merge keeping both sides). The comment at the top of `picks.tsv` lists what can't be taken without a new Prepare; `check_pack_fit.py` catches it if it is.
- **Our own change:** put a `git format-patch` file in `patches/` (applied after the picks, in name order).
- **Another base release, more games, another name:** edit `pins.env`.

Pushing a change to this folder runs `.github/workflows/banana-native-f7.yml`.

**The build job:**
1. Checks the base tag's commit and the official APK's SHA-256.
2. Applies the picks, then the patches. A row table named in a pick's fourth column is merged keeping both sides' rows, then filtered to the pick's own rows (`scripts/union_rows.py`); any other conflict stops the build.
3. Hands the patched source over on `refs/builds/banana-f7-review`.
4. Refuses changes to the packer stage's sources.
5. Builds with NDK 28.2.
6. Checks the package name, the signer, each game's host library, that each switch in `CHECK_SWITCHES` is in the Ocarina host, and that the stage libraries match the official APK.
7. Runs `check_pack_fit.py` and `compare_apks.py`.
8. Hands the APK over on `refs/builds/banana-f7`.

**The host-tests job** (arm64) runs upstream's host unit tests (`HOST_TESTS`) and Python consistency checks (`PY_TESTS`, `recommend.py`), each on the plain base and on the patched tree, so a failure the base already had isn't blamed on a pick.

## Files

| File | What |
|---|---|
| `pins.env` | Upstream repository, base tag and commit, official APK and its SHA-256, NDK, games, app suffix and label, switches and tests to check |
| `picks.tsv` | Upstream commits to apply, path by path |
| `patches/` | Our own patches (`git am`) |
| `scripts/apply-picks.sh` | Applies `picks.tsv` and `patches/` to a checkout and writes the combined diff |
| `scripts/union_rows.py` | Keeps a both-sides merge of a row table to the pick's own rows |
| `scripts/stage_from_apk.py` | Rebuilds the packer stage (`android/ondevice/build.sh`'s output, a Mac-only build) from the official APK |
| `scripts/check_pack_fit.py` | Fails if any input of the pack's code or shader key differs from the official APK |
| `scripts/compare_apks.py` | Lists every APK entry that differs from the official APK |
| `scripts/run-host-tests.sh` | Builds and runs upstream host unit tests |
| `scripts/sign_apk_v2.py` | Re-signs an APK with v2, in place |
