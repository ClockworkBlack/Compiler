# Where each licence text here comes from

Prepared on 8 Dec 2026 for `banana/LICENSES/` (chain B18.1; STATE open item 11). Every file is a byte-for-byte copy of a file in Banana Native **v0.3.54**, commit `41b24b42ee94b833e90d25be37cd73d75e5926d5` (tagged 28 Nov 2026), the release `banana/pins.env` pins as `BASE_TAG` and `BASE_COMMIT`. It was read on 8 Dec 2026 from the public mirror `https://github.com/Kaoz625/BananaNative.git` (tag `v0.3.54`, which the mirror resolves to that commit), because this session cannot reach `git.eden-emu.dev`. The SHA-256 of each copy is MEASURED (`sha256sum`, 8 Dec).

| File here | Copied from (v0.3.54) | Licence | SHA-256 |
|---|---|---|---|
| `GPL-3.0-or-later.txt` | `dm/gfx/vk_android/lsfg/COPYING` | GNU GPL, version 3, 29 June 2007 (the FSF's text) | `3972dc9744f6499f0f9b2dbf76696f2ae7ad8af9b23dde66d6af86c9dfb36986` |
| `MIT.txt` | `LICENSE` (nxnative's: seedds; Swap2-Native contributors; EddizEge) | MIT | `60bd43a36da5c41a946db7091deb10c4cb405a4955169ec1bf89008f0c436f2a` |
| `upstream/android-NOTICE.md` | `android/NOTICE.md` | the app's licence notice (GPL-3.0-or-later as a whole; the MIT, BSD and other parts it names) | `8c441ad43c9c4ded4416ae24317b6d04b6187217683a0944273ca6982697715c` |
| `upstream/lsfg-LICENSE.md` | `dm/gfx/vk_android/lsfg/LICENSE.md` | the frame generation folder: GPL-3.0-or-later, Eden's port of lsfg-vk | `f265c9f50f8377d23e621c44fd8684909020ccd7b71f0302a6ad8f30fbb42a69` |
| `upstream/ryujinx-LICENSE.txt` | `dm/third_party/ryujinx/LICENSE.txt` | MIT (Ryujinx Team and Contributors): the shader translator's MIT part, in every APK's `libdmsh_xlate.so` | `781bbdf040b7d0286c47cca6bffdb9148dfe751c0c9cabdf1a1752412a2e56b4` |

## Checks

- `GPL-3.0-or-later.txt` is the FSF's GPL version 3 text: its SHA-256 equals that of Debian's `/usr/share/common-licenses/GPL-3` (package base-files) and of v0.3.54's other copy, `dm/third_party/ryujinx/COPYING.GPL-3.0` (MEASURED, 8 Dec). The FSF's own page (gnu.org) could not be fetched from this session.
- The "or later" comes from the notices, not from this text: `android/NOTICE.md` and `lsfg/LICENSE.md` grant "version 3 or later", and the GPL files carry `SPDX-License-Identifier: GPL-3.0-or-later` lines.
- The two `upstream/` notices are kept **as they are** (chain B18.1), so their relative links (`../LICENSE`, `../dm/...`) point into Banana Native's tree, not into `banana/`. That tree is in the source archive the build publishes beside each APK (`SOURCE.md`).

## lsfg-vk

The frame generation is GPL-3.0-or-later through **Eden's port** (Eden commit `2000fdfb7b`, PR #4263, 17 Aug 2026), as `upstream/lsfg-LICENSE.md` says. lsfg-vk itself was MIT for v1, GPL-3.0-or-later from its v2 rewrite (17 Nov 2025), and since 27 Aug 2026 is CC BY-NC-ND 4.0, which forbids derivative works (chain D18.48). **No code from today's lsfg-vk may enter an F7 build**; none of the picks or patches in `banana/` touches `dm/gfx/vk_android/lsfg/`.

## Not copied here, and why

The APK carries more third-party code than these five files cover. Their licences travel inside the source archive, at their own paths in Banana Native's tree, and `android/NOTICE.md` names them:

- In the tree, each with its licence file: `dm/third_party/` (Ryujinx's `src/Spv.Generator/LICENSE`, libadrenotools and linkernsbypass (BSD-2-Clause), libvpx (BSD-3-Clause), zstd and zstd-zbic (BSD), stb_vorbis, FidelityFX FSR 1 and 3.1 (MIT), fonts (OFL 1.1)), `dm/gfx/vk_android/gsr2/LICENSE` (BSD-3-Clause, Qualcomm), and SGSR 1's BSD-3-Clause text quoted in `android/NOTICE.md`. Not named in `android/NOTICE.md` or `dm/third_party/README.md`'s table, but in the APK: dav1d (`dm/third_party/dav1d/COPYING`, BSD-2-Clause), compiled into every `libnxhost.so`. Named in `dm/third_party/README.md`'s notes: MacNativeGames (MIT, `dm/third_party/macnativegames/LICENSE`) in the translator, deko3d's layout algorithm (zlib) in `dm/gfx/nvn/nvn_tex.c`, and `dm/gfx/nvn/include/nvn.h` (MIT, in its header).
- **Not in the tree:** the packer stage's third-party parts, copied byte for byte from the official APK (chain D18.82): CPython 3.14.6's Android build (PSF License), Capstone 5.0.7 and python-lz4 4.4.5 (BSD-3-Clause, LZ4 BSD-2-Clause) in the Python home, and SPIRV-Tools (`libSPIRV-Tools-shared.so`, Apache-2.0). `android/ondevice/build.sh` (in the tree) pins the Python downloads by version and SHA-256, and `build_spirv_tools.sh` clones SPIRV-Tools at the tag `vulkan-sdk-1.4.363.0`, with no SHA-256. Whether their licence texts must also travel beside the APK, and whether the Python home's sources belong in the archive, is an open question for the owner (not legal advice): see `SOURCE.md`, "The packer stage".
