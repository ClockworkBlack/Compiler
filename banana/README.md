# Banana Native F7

A build of [Banana Native](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative) (GPL-3.0-or-later) for the Fold 7: the official release named in [`pins.env`](pins.env), plus the upstream fixes in [`picks.tsv`](picks.tsv) and our own patches in [`patches/`](patches). It installs next to the official app as **Banana Native F7** (`dev.nxnative.android.f7`), with its own storage. No game files are in this folder or the APK.

## What this build adds to v0.3.54

| Change | From | Why |
|---|---|---|
| `DM_VK_OQ_SPLIT_EVERY`: Keep cave walls closes the depth pass at only every n-th occlusion report | upstream PR #629 (merged 30 Nov 2026), first commit, code files only | v0.3.54 splits at every report: on an Adreno 830 Hyrule Field drops from 20.1 to 12.5 fps. At every 3rd report the scenery still stays put, for about 1 ms of GPU time |
| `DM_VK_HOSTMEM_ARENA`: the Qualcomm driver's memory blocks from one arena (on by default on Qualcomm) | upstream PR #776 (merged 1 Dec 2026), code files only | Long Ocarina sessions end at the memory-map limit (about 65,530). With it, an Adreno 830 was at 45,498 maps after 185,000 frames instead of 56,846 after 144,000, same frame rate |
| `DM_VK_PUSH_AFTER_SET`: a workaround for Qualcomm's driver reusing push descriptor state (on by default on Qualcomm) | upstream PR #661 (open, not merged yet), code files only | White, yellow and blue shards inside Kokiri Forest on Qualcomm's driver. Gone on an Adreno 830, GPU time unchanged |

Left out on purpose: profile and shader changes (they make the app ask to Prepare again), and fixes measured only on Turnip (#523, #525, #620).

## Your prepared game keeps working (no new Prepare)

The build starts from v0.3.54 and changes only the Vulkan replay (`dm/gfx/vk_android`) and the profile reader. It leaves the code rewriter, the shader translator, the shader library version and Ocarina's profile file untouched, and reuses the official APK's packer libraries byte for byte (the workflow checks). So the pack your official app prepared is expected to carry over as it is:

- **Shaders:** same library version, so they are not rebuilt.
- **Game code:** if the F7 app still shows **Ready · game code update** on the card, it rewrites the code once in the background (a few minutes, and the game plays meanwhile). That is not a full Prepare. Tell me if you see it, because it means the profile reader counts towards the rewrite key.

## Install

1. In the **official** app: Ocarina's page › **Saves** › **Back up saves** (to `/sdcard/Switch2/save-backups`), then **Storage** › **Export pack…**.
2. Download the APK: this repository's **Actions** tab › **Banana Native F7 build** › the latest green run › artifact **banana-native-f7-apk** (a zip: the APK, its SHA-256 and `build-info.txt`). Install it. The official app stays installed.
3. In **Banana Native F7**: **Add game** (the same dump), game page › **Storage** › **Import pack…**, then **Saves** › **Restore saves**.
4. Game settings › **GPU driver**: System. Game settings › **Game** › **Keep cave walls (Qualcomm)**: on.
5. Add the environment line `DM_VK_OQ_SPLIT_EVERY=3` for Ocarina (the game's settings environment lines, or `Android/data/dev.nxnative.android.f7/files/env-0400486024DEC000.txt`). The profile file is left as v0.3.54's on purpose, so this line is what sets 3.
6. Check the game's log (⋯ › **Share log**): the `switches:` line shows `DM_VK_OQ_SPLIT_PASS=1 DM_VK_OQ_SPLIT_EVERY=3`, and there is no red line that says `DM_VK_OQ_SPLIT_EVERY` is not a switch of this build. The two Qualcomm fixes need no setting: their `[auto]` rules turn on `DM_VK_HOSTMEM_ARENA` and `DM_VK_PUSH_AFTER_SET` on Qualcomm's driver, and the log has a `driver arena:` line after each `memory maps:` line.

The F7 app is a test build: it doesn't offer official updates, and the official app's updates don't touch it. When the new team's first release comes out, you can switch to it the same way (export pack, back up saves).

**Signing with your own key, off GitHub:** every build also pushes its APK to the ref `refs/builds/banana-f7` (not a branch or tag). Fetch it with `git fetch origin refs/builds/banana-f7` and sign it with `scripts/sign_apk_v2.py <apk> <signed.apk> <keystore.p12>` (needs `pip install cryptography`). The script swaps in a v2 signature and leaves every file in the APK where it is. Keep the keystore out of this repository: it is public.

**Or signing on GitHub:** set the repository secret `F7_DEBUG_KEYSTORE_B64` (the one the GameNative F7 build uses) so each new F7 build installs as an update of the last one. Without it, every run signs with a new key, and you have to uninstall the old F7 app first (back up saves first).

## Changing the build

- **Another upstream fix:** add a line to `picks.tsv` (commit SHA, a tab, the paths to take). Take only code paths unless you want a profile or shader change, because those can make the app ask to Prepare again.
- **Our own change:** put a `git format-patch` file in `patches/` (applied after the picks, in name order).
- **Another base release, more games, another name:** edit `pins.env`.

Pushing a change to this folder runs the build (`.github/workflows/banana-native-f7.yml`). The workflow:

1. checks the base tag's commit and the official APK's SHA-256;
2. applies the picks, then the patches, and stops on any conflict;
3. refuses changes to the packer stage's sources;
4. builds with NDK 28.2;
5. checks the package name, the signer, each game's host library, that the picked switch is in the Ocarina host, and that the stage libraries match the official APK.

## Files

| File | What |
|---|---|
| `pins.env` | Upstream repository, base tag and commit, official APK and its SHA-256, NDK, games, app suffix and label |
| `picks.tsv` | Upstream commits to apply, path by path |
| `patches/` | Our own patches (`git am`) |
| `scripts/apply-picks.sh` | Applies `picks.tsv` and `patches/` to a checkout and writes the combined diff |
| `scripts/stage_from_apk.py` | Rebuilds the packer stage (`android/ondevice/build.sh`'s output, a Mac-only build) from the official APK |
