# 06 · Licensing and legal

> Part of the [design-patterns study](README.md) in [report 13](../README.md). Read its status box first: where this file and [STATE.md](../../STATE.md) disagree, STATE.md wins. General information, not legal advice. This section corrects report 13's summary of Banana Native's licence (the [corrections log](../../../README.md#corrections-log) has the row).

## 1. Why Banana Native's translator, and the app, are GPL-3.0-or-later

- Upstream Ryujinx "since 2019 … has operated under the MIT licence", and Ryujinx.Audio was relicensed from LGPLv3 to MIT (#3449). Ryubing is MIT [doc].
- nxnative vendors the translator under MIT. One nxnative version describes it as "unmodified" [doc].
- yuzu appears in nxnative only as a reference for "Maxwell instruction encodings for the shader reference tool" [doc]. No yuzu code is claimed to be in the translator.
- The GPL enters through the translator file named in Banana Native's `android/NOTICE.md`: "It translates Switch 2 task and mesh programs with InstEmitAmpereMesh.cs, ported from switch2mac's nx2_lower (from Eglantine), GPL-3.0-or-later". It also enters, separately, through the **frame generation ported from Eden** (Eden PR #4263 by Camille LaVey is GPL-3.0-or-later) [doc].
- The translator runs on the phone, since phone-only Prepare is "mostly translating shaders" [vendor]. The same NOTICE.md says how it ships: "Every APK that carries the on-device packer (libdmsh_xlate.so) is therefore a GPL-3.0-or-later work whatever nxLsfg says". The LSFG port lives in `dm/gfx/vk_android/lsfg`, and "-PnxLsfg=false builds an APK without LSFG" [doc].
- **Result:** the official APK is a GPL-3.0-or-later combined work, as its own NOTICE says.
- **Conflicts:**
  - Hokkaido's release notes still describe Banana Native as "(MIT licence)" [doc]. That is outdated, though harmless, because Hokkaido is GPL itself.
  - lsfg-vk's own licence is reported as MIT by LSFG-Android, PS3Native and CachyOS, but as GPL-3.0(-or-later) by AUR and SourceForge [doc/report]. Treat lsfg-vk as unresolved, and rely on Eden's GPL port as what Banana Native actually uses.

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
