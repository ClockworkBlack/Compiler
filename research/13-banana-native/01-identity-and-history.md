# 13.1 What Banana Native is

> Part of [report 13](README.md). Read its status box first: where this file and [STATE.md](../STATE.md) disagree, STATE.md wins.

## 1. What Banana Native Is

### 1.1 Identity

| Item | Confirmed detail |
|---|---|
| Full name | Banana Native ("Android compatibility layer for Switch 1 and 2 titles") |
| Original author | **moceure**, who earlier made *Eden SX2A*, an unofficial Switch 2 emulator fork of Eden, marked unmaintained on November 2, 2026 |
| Current lead | **Wick3dPhant0m**, from November 30, 2026 (per `MAINTAINERS.md` and the v0.3.54 notes) |
| Upstream | **nxnative** by seedds (github.com/seedds/nxnative): Switch/Switch 2 games run natively on Apple silicon with NVN→Metal, MIT-licensed |
| Official home | `https://git.eden-emu.dev/moceure/BananaNative`, which redirects to Wick3dPhant0m/BananaNative after the transfer; the README also names a GitHub repo (github.com/moceure/BananaNative) that has been unreachable since November 8, 2026 |
| License | **MIT**: "Copyright (c) 2026 seedds", "Swap2-Native contributors", "EddizEge (file-backed memory pools, from Anka Native)". Exception: the bundled Ryujinx shader translator is GPL-3.0-or-later ([09](09-compiler-project-relevance.md), section 9.1). *Corrected:* upstream Ryujinx's translator is MIT; the GPL-3.0-or-later parts are one Eglantine-derived translator file and the Eden-derived frame generation, and the Android app is GPL-3.0-or-later as a whole ([design-patterns study, 06](design-patterns-and-engines/06-licensing-and-legal.md)). *Corrected 3 Dec 2026 (Banana Native v0.3.54 (41b24b42ee, public mirror github.com/Kaoz625/BananaNative), `android/NOTICE.md` lines 22–24, read 3 Dec 2026; chain D4.23):* a third GPL part is the mesh drawing through compute after Hokkaido's, in every `libnxhost.so`, so every F7 APK is GPL-3.0-or-later even without frame generation. |
| Source availability | Full source, plus ZIP/TAR.GZ on every release; Forgejo CI (`.forgejo/workflows`) |
| Languages (repo stats, Dec 2, 2026) | C 46.6%, Python 27.8%, Java 14.2%, Objective-C 6.1%, Assembly 1.7% |
| Android package IDs | `dev.nxnative.android` ("Banana Native test" build) / `dev.nxnative.android.play` ("Banana Native", built with `-PnxPlay=true`). *Corrected 3 Dec 2026 ([STATE.md](../STATE.md), "The phone"):* the official v0.3.54 on the owner's phone is `dev.bananative.android`, read by `f7 doctor` on 2 Dec; the F7 build installs beside it as `dev.nxnative.android.f7` |
| AI disclosure | README: "Most of the code was written with an AI coding assistant (Claude) and tested by hand." |
| Legal posture | "Contains no Nintendo code, firmware or keys and decrypts nothing: it reads only a dump of a game you own." No prod.keys are needed. Encrypted retail NSP and XCI are not supported. |

**What it is *not* built on:** Banana Native shares no code with GameNative, Pluvia, Winlator, GameHub, Mobox, Box64, FEX-Emu, Wine/Proton or Hangover. Its README calls it "its own codebase, ported from nxnative, and not a fork" of nx2android, a separate nxnative-to-Android port for Switch 1 games. Its "like Wine" self-description is an analogy for the high-level-emulation approach, not a shared codebase.

### 1.2 Version history (confirmed from release notes and LoveGame's tracking)

| Version | Date (2026) | Highlights |
|---|---|---|
| v0.1.0 | Nov 3, 23:10 UTC | First release: Donkey Kong Bananza, Mario Kart World (work in progress) |
| v0.1.1 | Nov 4 | `.nup` files, front-end launch (ES-DE, Daijisho, Pegasus), on-phone Prepare for MKW, about 1 GB less RAM |
| v0.1.4–0.1.5 | Nov 5 | In-app updater; Pokémon Pokopia supported (v0.1.5); FSR 1 opt-in upscaling |
| v0.2.0 | Nov 8 | Moved to Eden git; OoT and Splatoon Raiders experimental; PC/Mac packing |
| v0.2.1 | Nov 8 | Second update source; Fit/Stretch display, 540p/1440p, frame-gen pacing, overlay drawn into the game picture |
| v0.2.4 (PR #32) | Nov 8 | Guest-memory FD aliasing for drivers without placed maps; AIBinder stub for Qualcomm 891.x custom drivers on Android 15 |
| v0.2.5–0.2.7 | Nov 9 | Crash notice names the likely cause, log-digest tool, sixth driver source; MKW update dumps; real controller becomes player 1; 480p |
| v0.2.8 | Nov 10 | OoT black walls fixed; AV1 falls back to dav1d; **RAM saver** (from Anka Native); ADB control switch |
| v0.3.1 | Nov 11 | Fire Emblem: Fortune's Weave; memory-map crash fix; 12 GB memory mode; **foldable inner screen** |
| v0.3.12 | Nov 12 | **Compute-based mesh-shader fallback** (ported from Hokkaido): Turnip and older Adreno now render OoT foliage; Star Fox experimental |
| v0.3.21 | Nov 13 | **Screen shape / 21:9 / 4:3 / 10:9 / 1:1** for DK Bananza and MKW (OoT since v0.3.20); controller-driven tile grid |
| v0.3.26 | ~Nov 16 | MKW 96% shader freeze and 30 fps drop fixed; gyro aiming; multi-user saves |
| v0.3.41 | Nov 17 | Hotfix for Prepare stalling at "Finding the shaders" |
| v0.3.51 | Nov 22 | Hotfix: Fast Fusion Prepare, GPU clock floor and power hint follow the frame cap (less heat), NVN depth bounds, GPU quad draws, Hyrule Warriors enabled |
| v0.3.52-preview | Nov 23 | 42 community PRs; "Compiling shaders" warm-up screen capped at 90 s; new present path; 1080p default for Switch 2 handheld |
| v0.3.53-preview | Nov 24 | Shared host library: APK about 46 MiB instead of about 100 MiB; Orbitals and Kirby Switch 2 Edition (preview-only) |
| **v0.3.54 (latest stable)** | **Nov 28** | Handover notice only; last build with the current signing key; 95 MiB |
| **v0.3.55-preview (latest preview)** | **Nov 28** | Preview line (v0.3.53) plus the handover notice; 46 MiB |
| `android` branch HEAD | Dec 2 | Metroid Prime 4 profile ported (PR #788); cross-platform build fixes (PR #812); experimental profiles for 87 Switch 1 titles from Peanuts Native 0.1.9 |

### 1.3 Related projects (same lineage)

- **nxnative** (seedds, MIT): the macOS/iOS original. Switch 2 support is tested on Mac only.
- **Peanuts Native** (igawa6): a fork of Banana Native for **Switch 1** games, aimed at dual-screen handhelds (AYN Thor). Aamir Siddiqui of Android Authority reported 12 games at launch on November 13, 2026; the project was announced on Reddit by SuperbShop4757, who also makes Eden Duo. DroidPorts says "It supports 87 games in version 0.1.9", which matches the 87 Switch 1 profiles later ported into Banana Native. A secondary aggregator's figure of 153 games for v0.1.10 (December 2, 2026) is unverified.
- **Hokkaido** (pavelgajdo): a Switch 2 *emulator* for Android whose APK has embedded Banana Native since 0.7.0 (November 17, 2026). It is "one APK, two engines", with a per-game Engine setting of Auto / Hokkaido / Banana Native. Hokkaido 0.8.0 carries Banana Native v0.3.55-preview.
- **Unofficial forks to treat with caution:** Raphix91/BananaNative (adds a "Fold-aware layout" with separate inner and outer screen layouts), FrenklinFish "Project Weave", kaminofilms (OoT debug build under package `dev.nxnative.android.ootdebug`) and many Eden-server mirrors. None of these is the official release channel.
