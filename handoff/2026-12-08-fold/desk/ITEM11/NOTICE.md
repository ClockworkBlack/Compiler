# Banana Native F7: licence notice

This folder (`banana/`) builds **Banana Native F7**, a modified build of [Banana Native](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative) for the Galaxy Z Fold 7. The build workflow (`.github/workflows/banana-native-f7.yml`) takes the upstream release named in `pins.env` (`BASE_TAG`, `BASE_COMMIT`), applies the upstream commits in `picks.tsv` and the patches in `patches/`, and copies the on-device packer's libraries from the official APK of the same release (`scripts/stage_from_apk.py`).

## The APK is GPL-3.0-or-later as a whole

- Banana Native's Android app is GPL-3.0-or-later as a whole: its own `README.md` says so, and its `android/NOTICE.md` gives the parts (a copy: `LICENSES/upstream/android-NOTICE.md`). Three GPL-3.0-or-later parts are in every F7 APK, whatever the build's switches say:
  - the shader translator `libdmsh_xlate.so` in the packer stage, with `InstEmitAmpereMesh.cs` (ported from switch2mac's `nx2_lower`, from Eglantine); the F7 build copies it byte for byte from the official APK;
  - the mesh drawing through compute after Hokkaido's (`vka_memu*`, `memu/`), in every `libnxhost.so`;
  - the frame generation ported from Eden (`dm/gfx/vk_android/lsfg/`), linked by default (`LICENSES/upstream/lsfg-LICENSE.md`).
- So every Banana Native F7 APK is conveyed under the **GNU General Public License, version 3 or (at your option) any later version**: `LICENSES/GPL-3.0-or-later.txt`, also `COPYING` in this folder and in each hand-over.
- The MIT files keep their MIT licence on their own and their notices: nxnative by seedds, the Swap2-Native contributors and EddizEge (`LICENSES/MIT.txt`), and Ryujinx's shader translation library (`LICENSES/upstream/ryujinx-LICENSE.txt`). The other third-party parts keep the licences `android/NOTICE.md` names, whose files are in Banana Native's tree (`LICENSES/SOURCES.md`, "Not copied here").
- The frame generation is GPL-3.0-or-later through Eden's port of lsfg-vk. lsfg-vk itself is under CC BY-NC-ND 4.0 since 27 Aug 2026: no code from today's lsfg-vk is in this build, and none may be added.

## What this folder adds

- `patches/`, `picks.tsv`, `pins.env`, `scripts/` and this notice are offered under GPL-3.0-or-later, the licence of the work they change as a whole.
- Nothing from a game, and no `Lossless.dll`, GPU driver, signing key, firmware, key file, dump or pack, is in this folder, in the APK or in its source archive. The user supplies their own `Lossless.dll` on the phone, as upstream's notice says.

## Where the source is

Each build publishes, beside its APK (in the hand-over ref `refs/builds/banana-f7` and in the run's `banana-native-f7-apk` artifact):

- `COPYING`: the licence.
- `SOURCE.md`: what the APK was built from (the upstream commit, the picks and patches, this repository's commit and workflow, and where the packer stage came from).
- `source/`: the Corresponding Source as archives: the exact tree the APK was compiled from, and this folder with the workflow at the same commit. A file over 45 MiB is split into parts; `SOURCE.md` says how to join them.

No signing key has to be disclosed: publishing an APK conveys no User Product, and Android installs a self-signed APK (GPLv3 section 6; the project's reading, not legal advice).
