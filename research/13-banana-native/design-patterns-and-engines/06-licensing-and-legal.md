# 06 · Licensing and legal

> Part of the [design-patterns study](README.md) in [report 13](../README.md). Read its status box first: where this file and [STATE.md](../../STATE.md) disagree, STATE.md wins. General information, not legal advice. This section corrects report 13's summary of Banana Native's licence (the [corrections log](../../../README.md#corrections-log) has the row).

## 1. Why Banana Native's translator, and the app, are GPL-3.0-or-later

- Upstream Ryujinx "since 2019 … has operated under the MIT licence", and Ryujinx.Audio was relicensed from LGPLv3 to MIT (#3449). Ryubing is MIT [doc].
- nxnative vendors the translator under MIT. One nxnative version describes it as "unmodified" [doc].
- yuzu appears in nxnative only as a reference for "Maxwell instruction encodings for the shader reference tool" [doc]. No yuzu code is claimed to be in the translator.
- The GPL enters through the translator file named in Banana Native's `android/NOTICE.md`: "It translates Switch 2 task and mesh programs with InstEmitAmpereMesh.cs, ported from switch2mac's nx2_lower (from Eglantine), GPL-3.0-or-later". It also enters, separately, through the **frame generation ported from Eden** (Eden PR #4263 by Camille LaVey is GPL-3.0-or-later) [doc]. *Corrected 3 Dec 2026 (Banana Native v0.3.54 (41b24b42ee, public mirror github.com/Kaoz625/BananaNative), `android/NOTICE.md` lines 22–24, read 3 Dec 2026; chain D4.23, D18.37):* it enters a third time through the mesh drawing through compute after Hokkaido's (`vka_memu*`, `memu/`), so every `libnxhost.so` is a GPL-3.0-or-later work (the bullet "NOTICE.md names more GPL parts" below). The F7 build copies the official packer libraries byte for byte ([banana/README.md](../../../banana/README.md), "Your prepared game keeps working"), so every F7 APK is GPL-3.0-or-later even without frame generation.
- The translator runs on the phone, since phone-only Prepare is "mostly translating shaders" [vendor]. The same NOTICE.md says how it ships: "Every APK that carries the on-device packer (libdmsh_xlate.so) is therefore a GPL-3.0-or-later work whatever nxLsfg says". The LSFG port lives in `dm/gfx/vk_android/lsfg`, and "-PnxLsfg=false builds an APK without LSFG" [doc].
- **Result:** the official APK is a GPL-3.0-or-later combined work, as its own NOTICE says.
- **Where each sentence is (added 5 Dec 2026; Banana Native v0.3.54, read 5 Dec 2026; chain D18.37)** [doc]: "The Android app is **GPL-3.0-or-later** as a whole" is in the top-level `README.md` (line 119, "Licence and credits"), which links `android/NOTICE.md` for the reasons. `android/NOTICE.md` has no such sentence: it says an APK or `libnxhost.so` with LSFG is "distributed as a whole under the GNU General Public License", an APK without LSFG "is still GPL-3.0-or-later as a whole when it carries the on-device packer", and "every `libnxhost.so` is a GPL-3.0-or-later work as a whole".
- **Conflicts:**
  - Hokkaido's release notes still describe Banana Native as "(MIT licence)" [doc]. That is outdated, though harmless, because Hokkaido is GPL itself.
  - lsfg-vk's own licence is reported as MIT by LSFG-Android, PS3Native and CachyOS, but as GPL-3.0(-or-later) by AUR and SourceForge [doc/report]. *Settled 3 Dec 2026:* both were right at different times, and the licence has changed again since (the next bullet). Eden's GPL port stays what Banana Native actually uses.
- **lsfg-vk's licence over time (added 3 Dec 2026)** [doc]:
  - v1 was MIT: its `LICENSE.md` reads "MIT License, Copyright (c) 2025 lsfg-vk" at tags v0.9.0 (26 Jul 2025) and v1.0.0 (30 Jul 2025, commit `7113d7d02d`).
  - The v2 rewrite is GPL-3.0-or-later: commit `5bedd8dd3e` (17 Nov 2025) replaced `LICENSE.md` with the GPLv3 text, `78bcb05fce` (24 Dec 2025) put `SPDX-License-Identifier: GPL-3.0-or-later` in the sources, and the GitHub tag v2.0.0-dev (`0213be9ff9`) holds that code. The GitHub default branch now holds only a notice that the project moved (5 Sep 2026).
  - Since 27 Aug 2026 lsfg-vk lives at lsfg-vk.dev under CC BY-NC-ND 4.0, which "prohibits any and all derivatives" (the author's post "Important changes to lsfg-vk" and the project's contributing page). The old code is archived at git.lsfg-vk.dev/lsfg-vk-archive.
  - Eden's port came first: commit `2000fdfb7b` (17 Aug 2026, PR #4263), "own implementation based on LSFG-VK". Its files keep the GPL-3.0-or-later SPDX lines of Eden (2026) and lsfg-vk (2025). Banana Native's `dm/gfx/vk_android/lsfg/LICENSE.md` at v0.3.54 calls the folder GPL-3.0-or-later, with `COPYING` beside it, and its files keep both SPDX pairs (`lsfg_pacer.c` only Eden's).
  - So the app's lsfg folder stays GPL-3.0-or-later, since GPLv3 makes the grant irrevocable for copies already released [inferred; not legal advice], and no code from today's lsfg-vk may enter an F7 build.
  - Sources, read 3 Dec 2026: lsfg-vk's GitHub repository (the tags, commits and branch above); lsfg-vk.dev's post of 27 Aug 2026, its contributing page and its homepage (5 Sep 2026); Eden's commit above; Banana Native v0.3.54 (`41b24b42ee`), `dm/gfx/vk_android/lsfg/`.
- **NOTICE.md names more GPL parts (added 3 Dec 2026)** [doc]: besides LSFG and the translator, the compute mesh emulation after Hokkaido (`dm/gfx/vk_android/vka_memu.c` and its passes), so that "every `libnxhost.so` is a GPL-3.0-or-later work as a whole", and the optional camera and 2D-layer aspect files in `dm/host/android` (`oot_wide.c` for Ocarina, and those of four other games). Source: Banana Native v0.3.54, `android/NOTICE.md`, read 3 Dec 2026.

## 2. What it means for Banana Native F7

- Every published APK must come with its Corresponding Source: the exact upstream tag, patches 0001–0015, the upstream PRs, and the build scripts and CI config. Put it in the same release.
- Keep the MIT notices (seedds; Swap2-Native contributors; EddizEge) and `android/NOTICE.md`.
- GPLv3 §6 "Installation Information" applies only when object code is conveyed together with a User Product. Publishing an APK does not transfer a phone, and Android installs any self-signed APK anyway, so no signing keys need to be disclosed [inferred].

## 3. The shell's licence

- Use MIT. Separate apps that exchange intents, files and command lines are "aggregate"/arm's-length communication under the FSF FAQ's reasoning [inferred].
- The shell must not link or copy GPL code. If it does, it becomes GPL-3.0-or-later.
- Dolphin is GPL-2.0-or-later, so it is compatible with GPLv3 code in the abstract. The shell does not combine with it anyway.

## Compliance checklist

- `LICENSES/` with SPDX IDs.
- A source tarball per release.
- NOTICE files kept.
- No Lossless.dll, Qualcomm blobs, keys, firmware, dumps or packs in the repo or its releases.
- The licence of each patch stated in its header.

## 4. Legal exposure

- Nintendo sent GitHub a DMCA notice in February 2026. Nintendo Life (16 Feb 2026) says it was sent "on Friday" (13 Feb), while a third-party timeline dates it 12 Feb. Per Hitmarker, it names Citron, Eden, Kenji-NX, MeloNX, Pine, Pomelo, Ryubing, Ryujinx, Skyline, Sudachi, Sumi, Suyu and Yuzu. Further takedowns hit Ryubing's GitHub organization page (28 Apr), its Flathub package (30 Jun) and its GitHub mirror (10 Jul) [report, third-party timeline].
- Banana Native's GitHub repo became "unavailable" around 8 Nov 2026, and the project moved to git.eden-emu.dev [doc].
- Banana Native "contains no Nintendo code, firmware or keys and decrypts nothing" [vendor]. Peanuts Native, by contrast, asks for prod.keys [doc], which is a heavier §1201 profile.
- The shell should never host or fetch keys, firmware, dumps or packs. It should link only to the engines' official release pages.
