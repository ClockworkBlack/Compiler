# Fold 7 PC & Console Gaming — Round 2: Cutting-Edge Fixes, Build-vs-Use Verdict and Roadmap

> **Status on 3 December 2026.** [STATE.md](STATE.md) has what is true now; where it and this report disagree, STATE.md wins. Later work overturned these claims made here; the [corrections log](../README.md#corrections-log) gives the current position for each:
> - In-game "VSync Half" locks 30 fps (corrected by FPS research 04, 05)
> - Fold 7 stress stability is "roughly 45–64%" (corrected by FPS research 02)
> - GTA V Enhanced is experimental (and, in the kit notes, the edition that may start) (corrected by FPS research 04)
> - Turnip Gen8 V38 is GameNative's shipped default for the Adreno 830, and its crowd data rests on it (corrected by FPS research 04)
> - On the AYN Thor, pinning and parking the launchers gained about 15% (corrected 3 December 2026: those runs kept TSO off by mistake; like for like a pin gained 3%)
> - No Play/Galaxy Store-updatable GPU driver was found for the S25 or Fold 7 (corrected by report 13)
> - GameNative v1.4.0 shipped Turnip Gen8 V38 as the default A8xx driver (corrected by [research/gamenative](gamenative/02-what-gamenative-sets-on-a-fold-7.md): the Adreno 830 default is Turnip Gen8 V30)
> - Upstream Turnip's ray queries work on the A830 (only where the kernel's fuse reports ray tracing enabled; unknown on the Fold 7) (corrected by the Adreno 830 report)
> - The system Qualcomm driver (0800.64.8) is a rung of the Fold 7's driver order for every game, with the most stable kernel interaction (corrected by the [Adreno 830 report](adreno-830/README.md): the phone runs 512.800.39, and it is a fallback for DirectX 11 games only; a DirectX 12 game would most likely stop at feature level 11_1 on it)
> - Banners-Turnip A8xx, Turnip v27.0.0-R1, the v26 builds and Qualcomm 842.6 are rungs of the Fold 7's driver order (corrected by the Adreno 830 report, [turnip-adreno830/03](turnip-adreno830/03-community-builds.md) and [research/gamenative/03](gamenative/03-components-for-the-adreno-830.md): Banners' A8xx variant raises shared memory to 64 KiB, which fails conformance on an Adreno 830, so try a Banners-AIO build dated 24 November or later; R1 is labelled for the A6xx/A7xx, and by name the v24–v26 builds are for the Adreno 6xx/7xx and 842.x for the Adreno 840). *Corrected again 3 December 2026 (chain D12.48, L12.9):* 842.x is out by age, not by GPU: the GameHub 842.6 and 842.8 date from 27 October 2025, and the other public 842.6 is labelled for Elite devices
> - GMEM rendering can hang the A830, so retry a hanging build with `TU_DEBUG=sysmem` (corrected by the Adreno 830 report: the builders describe a glitchy picture; `sysmem` is for that, `flushall` for a hang)
> - GameNative v1.4.1 ships FEX 2611-gn-8, so use gn-8 (corrected 3 December 2026 from GameNative's code at v1.4.1, chain D1.28: v1.4.1 gives new containers 2611-gn-7; gn-8 was in its download list only from 22 to 26 November, and once the app has fetched that list since, it offers gn-9, gn-10, gn-11 and gn-13 and no gn-8 unless gn-8 was downloaded before (list read 3 December); keep the container's FEX version)
> - Keep `WINEESYNC=1`, since esync off gave 5.7 fps (corrected 3 December 2026, chain D1.10 and D13.56: that was the Thor's Proton 11.0-1, left with no fast sync path at all; the phone's Proton 11.0-2 has no esync code, so the same failure there is ntsync turned off; keep ntsync on)
> - GTA V's DXVK is the bundled 3.1.1 or 2.4.1-gplasync, and its driver Turnip Gen8 V38 or Banners A8xx (corrected 3 December 2026, chain C14.4, C12.3 and C12.6: keep 2.4.1-gplasync for the first runs, then one DXVK version per session; the driver is V30, then one A/B against a Banners-AIO of 24 November or later, never Banners' A8xx)
> - NFL Street in Dolphin: Banners-Turnip A8xx as the fallback driver, internal resolution 3× native (corrected 3 December 2026, chain S19.3, C12.6 and S19.6: the Turnip arm is a Banners-AIO of 24 November or later, or R3, run last; 2x first, 3x as the A/B)

> Research report compiled on November 30, 2026, as a follow-up to [report 01](01-windows-pc-games-on-galaxy-z-fold-7.md). Lightly edited for this repository: a few long quotations were shortened or paraphrased, links to repackaged driver downloads of unclear provenance were left out of the source list, and the source list was appended at the end. General information, not legal advice.

> **Corrections applied on November 30, 2026.** Later reports revised several points here. They are fixed in place below, and each fix is marked "Corrected" or "superseded":
> - Core pinning: the Snapdragon 8 Elite has no small cores, so the "big cores" mask from the 8 Gen 2 test doesn't carry over ([report 03](03-running-recompiled-ports-and-open-questions.md), B10).
> - Mesa merge request 46551 is merged (report 03, B2).
> - NFL Street Reborn on Android is confirmed only for its pre-3.0 release, and on Android 16 the textures should go in through Dolphin's own import (report 03, B6 and B11).
> - The Gears of War 2 Android APK lead could not be verified (report 03, §2.1).
> - The roadmap's hybrid AOT translator is superseded ([report 04](04-native-arm64-builds-vs-avx-translation.md) and [report 05](05-day-one-system-for-new-recompilations.md)), and the open questions in §8.2 are answered in report 03.

*Device: Samsung Galaxy Z Fold 7 (Snapdragon 8 Elite for Galaxy, Adreno 830, 12/16 GB, Android 16 / One UI 8–8.5).*

The best path today is to stay on a Wine/Proton-style stack, not to build a recompiler: GameNative v1.4.1 (November 25, 2026) with an ARM64EC Proton 11 container, FEXCore 2611, an A8xx Turnip build and three non-default tweaks (GTA V's VSync off, GPU clock floor raised, game threads pinned; see the pinning correction in §4.5) is the strongest GTA V setup, and the most important new finding is that much of the "~30 FPS ceiling" in the first report is a configuration artefact rather than a hard translation limit.

## TL;DR

- **GTA V:** Use GameNative v1.4.1 → bionic container → `proton-11.0-x-arm64ec` → FEXCore 2611 (INTERMEDIATE preset) → DXVK → A8xx Turnip (Gen8 V38 bundled, Banners-Turnip A8xx as fallback; *corrected:* GameNative's default for an Adreno 830 is Turnip Gen8 V30, and v1.4.0 only added V38 to its download list, FPS research 04; *corrected 3 Dec 2026*, chain C12.3 and C12.6: the one driver A/B is V30 against a Banners-AIO of 24 November or later, never Banners' A8xx). Turn GTA V's own VSync off (its default "VSync Half" locks 30 FPS), pin `GTA5.exe` from inside the container (*corrected:* the 8 Elite has no small cores, so use the masks in [report 03](03-running-recompiled-ports-and-open-questions.md), B10), and raise the GPU clock floor. On an 8 Gen 2 handheld these changes took GTA V from 31.3 FPS to 59.5 FPS in the prologue and from 42.1 to 56.4 FPS in the built-in benchmark's long pass; nobody has published the same controlled test on a Fold 7, so expect less because of its weaker thermals.
- **NFL Street Reborn:** It is not officially supported on Android, but its pre-3.0 release demonstrably runs (*corrected:* no confirmed report of 3.0 on Android exists; report 03, B6): build the patched image on a PC with the official Reborn launcher from your own US GameCube disc (game ID GN7E69), then copy the image and the `GN7E69` texture folder into official Dolphin for Android (2609b, November 7, 2026). Reborn's online play (Ranked/Quick via its launcher and Dolphin fork) is PC/Mac/Steam Deck only; on the phone you get offline play, or stream from your PC to keep online.
- **Build vs. use:** A game-agnostic static recompiler/decompiler for modern x86-64 Windows games is not a good investment. It would not beat FEX + ARM64EC Wine on performance, is years of work, and the existing translators' disk caches already capture most of the "ahead-of-time" benefit. Build *on top of* GameNative (GPL-3.0), FEX (MIT), Box64 (MIT) and Mesa (MIT) instead: a configuration-sweep/benchmark harness, Samsung/thermal-aware launcher patches, and A830 Turnip testing are the highest-value projects.

---

## 1. Bottom line: the best current stack

| Goal | Best stack (Nov 30, 2026) | Confidence |
|---|---|---|
| GTA V Legacy (story mode) | GameNative v1.4.1 · bionic container · Proton 11 ARM64EC · FEXCore 2611 (GameNative ships "FEX 2611-gn-8") · DXVK (bundled 3.1.1, or 2.4.1 gplasync) · Turnip Gen8 V38 / Banners-Turnip A8xx · 1280×720 borderless · in-game VSync off · core pin + GPU floor. *Corrected 3 Dec 2026 (GameNative at v1.4.1, `14c5905`: `DefaultVersion.java` and `ManifestRepository.kt`; its commits `52f0f22` (#2489) and `0fe3d65` (#2518); chain D1.28, L1.19):* v1.4.1 gives new containers FEX 2611-gn-7. gn-8 was only in its download list, from 22 to 26 November. The released app reads that list from GameNative's master branch, so once it has fetched the list since 26 November it offers gn-9, gn-10, gn-11 and gn-13 (gn-12 was never listed) and no gn-8, unless gn-8 was downloaded before (list read 3 Dec). Those translate as gn-8 does while code maps are off (chain D17.22); in the app, Settings › Emulation › **Upload FEX code maps**, on by default, has FEX write them for any GameNative FEX from gn-6 on (`FexCodeMaps.kt` and `PrefManager.kt` at `14c5905`; chain D17.28). Keep the container's FEX version, on the Intermediate preset. *Corrected 3 Dec 2026 (chain C14.4, C12.3, C12.6):* keep GameNative's default DXVK 2.4.1-gplasync for the first runs, then one version per session (gplasync 2.7.1-1, then 3.1.1, then 3.2); the driver is the default Turnip Gen8 V30, then one A/B against a Banners-AIO of 24 November or later, never Banners' A8xx | Medium: components verified; settings measured on 8 Gen 2, not on a Fold 7 |
| GTA V Enhanced (DX12) | Same stack with VKD3D-Proton 3.1; treat as experimental | Low |
| GTA Online | Not possible (BattlEye under Wine/Proton not enabled by Rockstar) | High |
| GTA VI | No PC build exists; nothing to run | High |
| NFL Street Reborn (offline) | Official Dolphin for Android 2609b + patched GN7E69 image + texture pack produced by the official Reborn launcher on a PC | Medium: community-verified, not officially supported |
| NFL Street Reborn (online) | Stream from your own PC (Moonlight + Sunshine, or Steam Link) | Medium |
| Build-vs-use | Use and extend Wine/Proton + FEX/Box64; do not build a static recompiler for PC games | High |

---

## 2. Adreno 830 driver: state of the art

### 2.1 Upstream Mesa (Turnip)

- **Mesa 26.0.0 (February 11, 2026)** was the first release with Turnip "gen8" support (`tu: gen8 support`, descriptor and sampler support), aimed at the Adreno 840 (Snapdragon 8 Elite Gen 5) and X2-85. For the A830 it carried only a drm-shim test entry.
- **Mesa 26.1.0 (May 6, 2026)** is where the A830 got its upstream device setup: "Rename a830", "Fix upstream a830 chip_id", "set up a830 properties", common A8xx "magic regs", A829/A810 support, `tu: Re-enable LRZ for gen8`, removal of the forced `TU_DEBUG_FLUSHALL` on A8xx, and KGSL UBWC 5/6 support. This is the KGSL path Android uses, which matters because the Fold 7 runs Qualcomm's downstream KGSL kernel driver, not upstream DRM/MSM.
- **Mesa 26.3** has been released; its summary lists no A8xx-specific feature. **Mesa main is 27.0.0-devel** and community builds of it report **Vulkan 1.4.368**.
- **Conformance:** No Khronos conformance submission for Turnip on any A8xx GPU was found. Every distributor still labels A8xx builds experimental/beta. The Mesa freedreno docs page is outdated (it still describes Turnip as a Vulkan 1.3 driver for Adreno 6xx).
- **Known A830-specific gaps, documented by community maintainers:**
  - `supports_double_threadsize` on A8xx makes subgroup operations (subgroupAdd, shuffle, ballot) in compute shaders return wrong results on an Adreno 830 (660 of 660 conformance tests); Mesa's default value passes with no speed loss.
  - Compute shared memory above 32 KiB fails conformance tests on an Adreno 830.
  - A Mesa commit on 2026-11-19 (d6007622) regrouped A8xx VPC cache sizes with two typos (65×1024 for the A830/A840 group); the fix is MR 46551 (Artem Peshkov). *Corrected:* it is merged, as Mesa main commit 901c006e on 2026-11-20. The Banners-Turnip README line that still lists it as a carried patch is stale ([report 03](03-running-recompiled-ports-and-open-questions.md), B2). Use a build dated after November 20.
  - Two KGSL-backend bugs found by Banners-Turnip were fixed upstream in MR 44838 on 2026-10-08.
  - whitebelyash's gen8 builds note GMEM rendering can page-fault or hang on the A830; the workaround is `TU_DEBUG=sysmem`. *Corrected 3 Dec 2026 ([the Adreno 830 report](adreno-830/README.md), section 3.5):* the builders describe a glitchy picture ("write page faults"), not a hang. Use `sysmem` only when tiled rendering glitches, and `flushall` only to get past a hang; Turnip already draws DXVK and VKD3D-Proton games without tiles by default (same report, section 2).
  - Features upstream Turnip does not yet expose on the A830 (per faux123's driver notes): mesh shaders, ray-tracing pipelines (ray queries work), `VK_EXT_shader_object`, pipeline binaries, fragment-shader barycentrics.
- **Kernel side:** Qualcomm's Akhil P Oommen posted the drm/msm A8xx series (v3, November 2025) adding the A8xx GMU and Adreno 840 / X2-85. That affects Linux laptops and Steam Frame-style devices, not the Fold 7's KGSL.

**What this means:** The Adreno 830 problem XDA's Adam Conway hit in May 2026 (on an Oppo Find N5, where mature Turnip builds didn't reliably cover the Elite's Adreno 830) has been substantially addressed since. A830 enablement landed upstream in 26.1 (May 6), and community A8xx builds now carry conformance-tested A830 fixes. It is still not "mature": treat any single Turnip build as one sample in a test matrix.

### 2.2 Community Turnip builds (A8xx), November 2026

| Source | Status (Nov 2026) | What it carries | Best use |
|---|---|---|---|
| **Banners-Turnip** (The412Banner/Banners-Turnip) | Very active; builds on every Mesa commit; latest A8xx `Turnip-v27.0.0-20261129-r2-A8xx.zip` and later | Mesa main + whitebelyash gen8 stack + WinNative patches; A830-tested fixes (no double threadsize, 32 KiB shared mem, LRZ reset, ≥1 GiB buffer descriptors); SHA-256 per file | Primary fallback; most transparent changelog |
| **GameNative bundled** | Shipped in v1.4.0 manifest: **Turnip Gen8 V38**, **Turnip v27.0.0-R1** | whitebelyash gen8 stack | First choice. *Corrected (FPS research 04):* v1.4.0 only added V38 to the download list; the default for an Adreno 830 is Turnip Gen8 V30, and the crowd data names no driver |
| **whitebelyash** (mesa-tu8 / freedreno_turnip-CI / AdrenoToolsDrivers) | Canonical A8xx patch set; asks that issues not be reported to Mesa | KGSL/gen8 boot patches, A830/A829/A825/A810 enablement | Source of truth for the gen8 stack |
| **StevenMXZ** (Winlator Ludashi; Turnip v33, "v26.2.0 R6") | Active; XDA's community recommendation for 8 Elite | gen8 stack | Ludashi users |
| **ShineeX1/A8xx-Mesa-Turnip** | "A830 tuned" test builds (Sept–Oct 2026), self-described as not guaranteed stable | Mesa 26.3 + A830 tuning | Experiments only |
| **faux123** | Upstream-main builds tested on an Adreno 830 (AYN Odin 3) | Minimal patches | Clean upstream baseline for bisecting |
| K11MCH1, MrPurple666, Weab-Chan | Recommended by XDA's sources for *older* chips (865/870, 8 Gen 2/3) | — | Not first choice for A830 |

### 2.3 Qualcomm's proprietary driver

- **Stock driver on the Fold 7:** A November 4, 2026 bug report from a Fold 7 shows **driver version 0800.64.8** (Qualcomm build 0603ba43d2, compiler E031.47.18.56). The One UI version was not stated; a per-firmware table for One UI 8 versus 8.5 could not be verified.
- **Updatable drivers:** No evidence was found that Samsung ships Play/Galaxy Store-updatable GPU drivers for the S25 or Fold 7 (the 2019–2020 Qualcomm "updatable GPU driver" programme covered Adreno 650-era phones). Treat this as unconfirmed, not proven absent.
- **Newer Qualcomm packages per-app:** Through libadrenotools, launchers can load a different driver per app without root. Community-packaged Qualcomm drivers **800.51** (August 25, 2026) and **842.6** (September 27, 2026, labelled for Snapdragon Elite, Elite 2 and Gen 4) exist. *Corrected 3 Dec 2026 ([emulators check](adreno-830/notes/verification/emulator-ecosystem.verify.md), claim 34):* the release dates are 2025, not 2026: 800.51 on 13 Sep 2025, 842.6 and 842.8 on 27 Oct 2025 (eden-emulator/GameHub-8Elite-Drivers). ArmSX3 recommends Qualcomm 842.6 *before* Turnip on the A830 because it considers Turnip on Adreno 8xx beta. **Provenance caveat:** the zoerakk repository says these were obtained from the GameHub application's CDN / extracted from GameHub Lite; they are not an official Qualcomm distribution for phones, so their redistribution licence is unclear. Use them only for private testing and **do not commit them to this repository**.
- **DXVK/VKD3D on the proprietary driver:** No systematic, sourced compatibility list was found. The practical rule from launcher guides is "Turnip for DXVK/VKD3D, proprietary as fallback".

### 2.4 Wrappers and architectures

- **Vortek** (Winlator): an experimental Vulkan path for SoCs Turnip doesn't support. It forwards the game's Vulkan calls to the Android system driver through a translation layer. XDA got it to *load and render* on the Find N5 but called performance "iffy at best". By November 2026 it is a last resort, not the recommended route.
- **Bionic containers + "Wrapper" driver (GameNative):** In bionic containers Wine is built against Android's libc and talks to the GPU through a thin wrapper that can load either the system driver or an adrenotools Turnip. The measured GTA V setup below uses `Wrapper / turnip_v26.0.0_R6`. GameNative v1.4.1 also rewrote "wrapper-gamenative" for Mali/PowerVR/Xclipse, which does not affect Adreno but shows the wrapper is the actively maintained path.
- **Gamescope** became GameNative's default renderer on Adreno in v1.4.0 (low latency, upscaling, HDR, ReShade, LSFG frame generation). v1.4.1 fixed its FPS-limit, LSFG, cursor and GL issues and reduced tearing, memory and CPU use. Note that LSFG's 2×/3× output means a displayed 60 can be a rendered 30 or 20.
- **ARM64EC Wine:** see Section 4.
- **Linux VM via Android 16 Terminal / AVF, Venus/gfxstream:** No evidence was found of working GPU-accelerated gaming in Android's Linux Terminal on the Fold 7. Treat it as not viable today.
- **Upcoming (speculative):** XDA reports Qualcomm is *considering* DirectX 12 support for future Snapdragon chips, shown in a demo on an engineering phone at about 30 FPS. Nothing is confirmed, and the Fold 7's Adreno 830 is unlikely to benefit.

### 2.5 OEM differences (Samsung)

- XDA (May 2026) observed that devices with the same SoC can work well on one manufacturer's flavour of Android and struggle on another's. On a One UI 8.5 Fold 5, switching to `turnip_v26.2.0_b3` fixed the problem.
- **GOS:** On October 27, 2026 Korea's Fair Trade Commission announced a corrective order and a provisional fine of **KRW 20.114 billion (~$15.1 million)** against Samsung over Game Optimizing Service throttling advertised away for the Galaxy S21, S22 and Tab S8 (Memeburn reports one game capped the S22's CPU at 0.94 GHz, about 31% of its 2.99 GHz maximum); Samsung says it will take legal action. Samsung now lets users disable GOS, but behaviour on One UI 8 for an *emulator* package is not documented.
- **Package-name performance modes:** Winlator CMOD (archived May 12, 2026) shipped builds that spoof package names to trigger phones' hidden "performance mode". This is evidence that per-package OEM policies exist; it is not a recommendation.
- **GameNative v1.4.0** fixed launches on ColorOS 17, a concrete case of OEM-specific breakage being patched in the launcher.

### 2.6 Recommended driver order for the Fold 7

| Order | Driver | Where to get it | Evidence |
|---|---|---|---|
| 1 | **Turnip Gen8 V38** (GameNative bundled) via Wrapper | In-app (GameNative → container → Graphics) | *Corrected (FPS research 04):* added to GameNative's download list in v1.4.0; the default for an Adreno 830 is Turnip Gen8 V30, and the crowd data names no driver |
| 2 | **Banners-Turnip A8xx**, newest build dated after Nov 20, 2026 (e.g. `v27.0.0-20261129-r2`) | github.com/The412Banner/Banners-Turnip/releases (import ZIP via Contents Manager) | A830-tested patches documented with conformance-test counts. *Corrected 3 Dec 2026 ([turnip-adreno830/03](turnip-adreno830/03-community-builds.md), sections 1 and 6):* the A8xx variant raises compute shared memory to 64 KiB, which its maker says fails conformance tests on an Adreno 830. Try the **Banners-AIO** zip dated 24 November or later: it keeps Mesa's 32 KiB and 64-lane waves, and its recipe was tested on an Adreno 830 |
| 3 | **Turnip v27.0.0-R1** or `turnip_v26.0.0_R6` / `v26.2.0_b3` | GameNative manifest / community | R6 used in the measured GTA V config; b3 fixed a One UI 8.5 issue (on 8 Gen 2). *Corrected 3 Dec 2026 ([the Adreno 830 report](adreno-830/README.md), section 3.2; [research/gamenative/03](gamenative/03-components-for-the-adreno-830.md), section 1):* none is an Adreno 8xx driver. R1 is the A6xx/A7xx package of the V38 release, by its own label ("27.0.0-1 for a6xx/a7xx"), and the v24–v26 builds are for the Adreno 6xx/7xx by their names and GameNative's defaults (not tested); leave them alone on a Fold 7 |
| 4 | **System Qualcomm driver (0800.64.8)** via Wrapper | Built in | Most stable kernel interaction; older feature set. *Corrected 3 Dec 2026 ([the Adreno 830 report](adreno-830/README.md), sections 3.1 and 7):* the owner's phone runs 512.800.39 (One UI 8.0); 0800.64.8 is One UI 9's build, not installed. It is a fallback for DirectX 11 games only: it has no sparse aliasing, so a DirectX 12 game would most likely stop at feature level 11_1 on it and should stay on Turnip |
| 5 | **Qualcomm 842.6** (adrenotools) | Community repackaging only; provenance unclear | ArmSX3 ranks it first for A830; unofficial. *Corrected 3 Dec 2026 ([the Adreno 830 report](adreno-830/README.md), section 3.3; [research/gamenative/03](gamenative/03-components-for-the-adreno-830.md), section 1):* not for this phone: 842.x is an Adreno 840 package by its name and GameNative's defaults, and the GameHub-extracted 842.6 dates from 27 October 2025; leave it alone on a Fold 7. *Corrected again 3 Dec 2026 (chain D12.48, L12.9, C12.6; [custom-drivers note](adreno-830/notes/custom-drivers.md), Q3):* left out by its age, not its GPU: the GameHub 842.6 and 842.8 date from 27 October 2025, and the other public 842.6 is labelled "extracted from 8 gen 5 device for Elite devices" |
| 6 | **Vortek** (Winlator 11.x) | github.com/brunodev85/winlator | Renders on 8 Elite; weak performance |

If a Turnip build hangs or page-faults, retry it with `TU_DEBUG=sysmem` before discarding it. *Corrected 3 Dec 2026 ([the Adreno 830 report](adreno-830/README.md), section 3.5):* `sysmem` is for a glitchy picture from tiled rendering; to get past a hang or `DEVICE_LOST`, use `flushall`, then `sysmem,flushall`, at a large frame-rate cost.

### 2.7 What you could build or contribute (drivers)

1. **Build Turnip from Mesa main for Android:** Banners-Turnip's scripts are the reference. They cross-compile with the Android NDK and Meson (`-Dvulkan-drivers=freedreno -Dfreedreno-kmds=kgsl -Dplatforms=android`), then package `libvulkan_freedreno.so` with an adrenotools `meta.json` into a ZIP.
2. **Run Vulkan CTS (deqp-vk) on the device:** Banners-Turnip's counts (e.g. 660/660 subgroup failures) show it is feasible. Run deqp-vk through adb from `/data/local/tmp` with the custom ICD, targeting the subgroup, compute and renderpass groups first.
3. **Bisect:** Banners-Turnip publishes per-commit builds, so a regression can be bisected by downloading consecutive builds and replaying a fixed scenario (game save + benchmark) with the harness in Section 7.
4. **Upstream reports:** Report reproducible A830 failures against upstream Mesa only when they reproduce on an unpatched upstream-main build (faux123-style). whitebelyash explicitly asks that issues with his patched builds *not* go to Mesa. Include the chip ID, KGSL kernel version, the deqp test name or an apitrace/gfxreconstruct capture, and the `TU_DEBUG` flags tried.

---

## 3. Reliability playbook (the one-in-three failure rate)

### 3.1 Failure modes → causes → fixes

| Symptom | Likely cause | Fix | Evidence quality |
|---|---|---|---|
| Rockstar launcher opens but game never starts / "Failed to connect to the Rockstar Games Library Service" | Box64 + x86-64 Proton path (GameNative's own GTA V choice at the time) | Use FEXCore + ARM64EC Proton; on Epic, the open-source `EpicGamesLauncher.exe` stand-in from tarikbc/gtav-android | Measured (3/3 starts), 8 Gen 2 |
| White launcher window, "Launch validation had fatal error!" | Social Club CEF GPU helper crashing | Software CEF rendering (tarikbc patch); retry | Measured, 8 Gen 2 |
| Freeze, "GameNative isn't responding" | X server blocking writes when Social Club stops reading | Watchdog in tarikbc's launcher; upstream report drafted | Measured |
| Game ends as story mode loads | BattlEye | `-nobattleye` (story mode only; not an anti-cheat bypass for online, which remains unavailable) | Measured |
| Session killed ~90 s in | Android low-memory killer; at 1080p free RAM fell to 3.3 GB | Stay at 1280×720; close background apps; prefer the 16 GB Fold 7 | Measured (1 of 2 Full HD sessions killed) |
| Process vanishes with no crash log | Android phantom process killer | ADB workaround from report 01 | Known Android behaviour |
| <15 FPS, "half speed" | Scheduler parks GTA5's heavy threads on small cores (seen on an 8 Gen 2); GameNative's pin doesn't reach launcher-started games | Pin `GTA5.exe` from inside the container. *Corrected:* mask `f8` fits the 8 Gen 2's layout. The 8 Elite has 2 prime + 6 performance cores and no small cores, so use the masks in report 03, B10, and don't pin to the two prime cores only | Measured on 8 Gen 2: halves FPS when it happens. Unverified on the 8 Elite |
| 5–6 FPS | `WINEESYNC` disabled | Keep `WINEESYNC=1` | Measured: 5.7 FPS without. *Corrected 3 Dec 2026 (chain D1.10, D13.56, D7.7; tarikbc/gtav-android at 4abe481, README "The container" and docs/how-it-works/PERFORMANCE.md "Where the main thread's time goes"; GameNative/proton-wine at 63a44331fa and 4e69a3f, read 3 Dec 2026):* measured on the AYN Thor's proton-11.0-1-arm64ec [other], where esync off left no fast sync path at all, since its kernel 5.15 has no fsync and the project never mentions ntsync [inferred]. GameNative's Proton 11.0-2, which the phone runs (F7 Wine included), and 11.0-3, which 1.4.2 adds, have no esync code, so `WINEESYNC=1` does nothing there. On them the same failure is ntsync turned off (`PROTON_NO_NTSYNC=1`: 18.7 against 49.9 fps on a Xiaomi 17T Pro [other]); keep ntsync on |
| Gradual slowdown after minutes | Thermal + GPU governor + possible GOS | Frame cap, GPU floor, cooler (3.4) | Partly measured |
| Black screen / GPU hang | Turnip A8xx bug (GMEM, VPC cache typo, subgroup) | Switch build; `TU_DEBUG=sysmem`; build after Nov 20. *Corrected 3 Dec 2026 ([the Adreno 830 report](adreno-830/README.md), sections 3.2 and 3.5):* the GMEM fault is a glitchy picture, which `sysmem` cures; for a hang, `flushall`. The one hang report for the VPC typo was on an Adreno 840 | Maintainer reports |
| Random crash late in session | Unsafe translator preset (e.g. `FEX_TSOENABLED=0`) | Keep TSO on for long sessions | Measured: 1 crash in ~10 runs with TSO off |

### 3.2 Best-known GTA V configuration (adapt to Fold 7)

The only fully documented, measured GTA V-on-GameNative configuration found is **tarikbc/gtav-android** (AYN Thor, Snapdragon 8 Gen 2, 16 GB, GameNative 1.3.0, GTA V Legacy 1.0.3889.0, **Epic** copy):

| Setting | Value |
|---|---|
| Container variant | `bionic` |
| Wine | `proton-11.0-1-arm64ec` (GameNative/proton-wine release) |
| Graphics driver | `Wrapper` / `turnip_v26.0.0_R6` → **on Fold 7 substitute Turnip Gen8 V38 or Banners A8xx**. *Corrected 3 Dec 2026 (chain C12.3, C12.6):* on the Fold 7 the driver is GameNative's default Turnip Gen8 V30; then one A/B against a Banners-AIO of 24 November or later, never Banners' A8xx zip. Before Enhanced's first start, probe V30, V38 and that AIO |
| DX wrapper | DXVK 2.4.1 gplasync |
| 64-bit emulator | FEXCore 2605, preset INTERMEDIATE → **use FEX 2611-gn-8 on v1.4.1**. *Corrected 3 Dec 2026 (GameNative at v1.4.1, `DefaultVersion.java`; chain D1.28):* v1.4.1 gives new containers 2611-gn-7 and no longer offers gn-8; keep the container's FEX version, on INTERMEDIATE (see §1) |
| Power Control | GPU power level min/max 8/8 (top clock), CPU free |
| Env | `WINEESYNC=1`; optional `FEX_TSOENABLED=0` (faster, less stable). *Corrected 3 Dec 2026 (chain D13.56, D7.7, C7.3):* on the phone's Proton 11.0-2 `WINEESYNC=1` finds no esync; keep ntsync on. Keep TSO on too: off, GTA V crashed after about 90 s on a Xiaomi 17T Pro, and on the Thor it ran within the run-to-run spread [other] |
| Game | 1280×720, Windowed Borderless, VSync Off |

Measured results (60 s window in the prologue and the built-in benchmark's pass 4; run-to-run variance up to 10%):

| Change | Pass 4 FPS | Overall FPS |
|---|---|---|
| Base container, default GPU governor, no pin | 42.1 | 38.6 |
| GPU at top clock | 48.6 | 47.0 |
| + core pin + Rockstar/Social Club parked on small cores | **56.4** | 46.2 |
| + `FEX_TSOENABLED=0` | 57.1 | 48.9 |
| Same at 1920×1080 | 50.1 | 46.6 |
| Prologue, defaults (800×600, VSync Half) | — | **31.3** |
| Prologue, 720p borderless, VSync Off | — | **59.5** |

*Corrected (3 Dec 2026):* the source later found that every run from the GPU-clock run on kept `FEX_TSOENABLED=0` by mistake (tarikbc/gtav-android, PERFORMANCE.md, "What did not matter"). Like for like, TSO off was worth about 9% in pass 4 (57.1 against 52.5 with TSO on), and a pin alone gained 3%, inside the noise: a pin stops the runs that land on the little cores, it does not speed up a good run. The GPU clock's +15% and +22% may include part of TSO's effect, since the base run is not among the TSO-off runs.

**Interpretation:** GTA V's default VSync Half locks 30 FPS, which almost certainly explains part of the "median 32 FPS" in GameNative's crowd data. The single largest measured gain (+22% overall) came from forcing the GPU clock up, because the governor saw a "half-busy" GPU. That is a CPU-latency problem that GPU settings *can* indirectly fix. Going from 720p to 1080p cost only ~10%, which confirms the CPU-bound diagnosis.

**Caveat:** *(Corrected: the pinning gain above was measured on an SoC with efficiency cores. Whether it carries over to the 8 Elite, which has none, is unverified.)* These are 8 Gen 2 numbers on a fan-cooled handheld at 86–88 °C. The Fold 7's Oryon CPU is faster, but its thermals are much worse (HotHardware's review unit fell to 45.4% of its initial score in 3DMark's Wild Life stress test, though Tech Advisor and SlashGear measured 52% and 64.3%), so sustained numbers will be lower. No equivalent Fold 7 or S25 Ultra run with on-screen settings was found.

The Steam copy is a separate problem: the tarikbc author reports Rockstar would not activate their Steam copy, so it is less tested. GameNative v1.4.1 adds "Rockstar: launch without internet", which may help the Rockstar-launcher start-up path.

### 3.3 Why do the Magic V5 (83%) and S25 Edge (90%) beat the Fold 7 (67%) and S25 Ultra (62%)?

No source explains this, so the following are **hypotheses to test, not findings**:

1. **Sample bias:** 51 S25 Edge sessions versus 450 S25 Ultra sessions; small samples swing widely, and a niche device's users tend to be enthusiasts copying known-good configs.
2. **Configuration bias:** the "playable" bar (≥15 FPS for 60 s) is easily missed by a launch failure, which depends on launcher/Proton versions in use when sessions were logged, not the phone.
3. **OEM software:** Samsung's GOS/thermal policy versus HONOR's (XDA: same SoC behaves differently per OEM).
4. **Thermal design:** both Samsung devices share One UI; the Fold 7's measured stability is poor.

The S25 Edge being both Samsung *and* the most reliable argues against "One UI is the problem" and for sample/config bias. The harness in Section 7 can settle this for a specific phone.

### 3.4 Thermal management

- **Measured:** frame-rate and resolution choices dominate. At 720p the Thor ran at 86–88 °C *with a fan*; a fanless Fold 7 needs a cap.
- **Recommended:** cap at 30 or 40 FPS in GameNative's gamescope limiter (v1.4.1 fixed the FPS limit), keep 720p, and use GameNative v1.4.1's **Optimize** presets ("Power and heat", "Balanced", and so on), which tune settings toward stated goals using exported run metrics.
- **Clip-on Peltier coolers, bypass charging, core limiting:** no measurements specific to the Fold 7 were found. Treat them as plausible but unverified, and log temperature and clock with the harness before and after.

### 3.5 Test matrix to work through

| Axis | Values |
|---|---|
| Driver | Gen8 V38 · Banners A8xx (post-Nov 20) · v27.0.0-R1 · system 0800.64.8 · (+`TU_DEBUG=sysmem` on failures). *Corrected 3 Dec 2026 ([the Adreno 830 report](adreno-830/README.md), sections 3.1, 3.2 and 3.5; [turnip-adreno830/03](turnip-adreno830/03-community-builds.md), section 6):* for Banners, the Banners-AIO zip dated 24 November or later; R1 is an A6xx/A7xx package, not an A8xx arm; the phone's system driver is 512.800.39, a fallback for DirectX 11 games only; `sysmem` only for tile-shaped glitches, `flushall` for a hang |
| Translator | FEX 2611-gn-8 INTERMEDIATE · FEX + `FEX_TSOENABLED=0` · Box64 0.4.4 (x86-64 Proton). *Corrected 3 Dec 2026 (chain D1.28, D17.22):* the FEX arm is the container's own version (2611-gn-7 on a new v1.4.1 container) on INTERMEDIATE; gn-8 is no longer offered, and gn-9 to gn-13 translate as it does while code maps are off, which in the app they are not by default (see §1) |
| Wine | Proton 11.0-2 (latest GameNative build) ARM64EC · Proton 10 fallback |
| DX | DXVK 3.1.1 · DXVK 2.4.1 gplasync |
| Resolution / cap | 720p @ 30 · 720p uncapped · 900p @ 30 |
| Power | Default · GPU floor 8/8 · Optimize "Balanced" |
| Pinning | none · `GTA5.exe` → big cores |

Run each cell three times (variance is up to 10%), and record start success, crash time, FPS, p99 frame time, temperature and peak RSS.

---

## 4. CPU translation ("translation of the simulation")

### 4.1 State of the art (late 2026)

| Translator | Latest | What's new that matters |
|---|---|---|
| **FEX-Emu** (MIT, Valve-funded) | **FEX-2611** (Nov 2026), **2611.1** (Nov 11, 2026) | 2609 (Sept 8) added an on-disk **code cache** (`FEX_DISKCACHE=1`, still off by default); 2611.1 fixed cache keying so Linux/WoW64/ARM64EC share correctly bucketed caches, and fixed a Steam Frame CPUID crash; 2611 adds RDPID/RDTSCP under Wine, AVX-NE-CONVERT, x87 FIP |
| **Box64** (MIT) | **v0.4.4** (Aug 2, 2026); v0.4.5-1 tag; v0.4.6 expected "in a few months" | **DynaCache on by default**, `CALLRET=2` default (general speedup), `BOX64_SKIPCPU` for big.LITTLE, `box64-configurator`; v0.4.2 added DIRTY=2 "AutoCRC" for self-modifying code; experimental "Box64EC" ARM64EC nightlies exist but are not yet proven working |
| **GameNative's FEX** | `FEX 2611-gn-8` (v1.4.1). *Corrected 3 Dec 2026 (GameNative at v1.4.1 and at `f674209`, `DefaultVersion.java`; its commits #2489, #2518 and #2552; chain D1.28):* v1.4.1 gives new containers 2611-gn-7, and gn-8 was in its download list from 22 to 26 November only; on master the default is 2611-gn-13 since 2 December (#2552) | Plus **shared shader and FEX caching** in v1.4.1 (less stutter, faster boot) |

**FEX versus Box64 on 8 Elite:** No controlled, methodology-documented head-to-head for GTA V on a Snapdragon 8 Elite was found. A YouTube comparison exists on an 8 Gen 3 (FEX 2510 vs Box64 0.3.8 in Winlator Ludashi), but its numbers could not be verified. The strongest *functional* evidence favours FEX: GTA V's Rockstar launcher fails under GameNative's Box64/x86-64 Proton path and works under FEX + ARM64EC. **Verdict:** FEX for GTA V; Box64 as a fallback for games that crash at boot under FEX.

### 4.2 ARM64EC

In Microsoft's ARM64EC model, native ARM64EC code and emulated x64 code share one process, so OS libraries run natively. Wine/Proton reuses this: in an ARM64EC container the Wine tree itself is native AArch64 and only the game runs under FEX. DXVK, VKD3D-Proton and the Vulkan driver are native too. Which launchers ship it:

- **GameNative:** official `proton-11.0-1-arm64ec` builds (GameNative/proton-wine) and FEXCore; this is the measured GTA V path.
- **Winlator forks / GameHub:** ARM64EC Wine variants exist (XDA tested ARM64EC versus x86_64 Wine); a community `Proton 11.0-39 ARM64EC + FEXCore 2610` build targets GameNative/Winlator.
- **Gain:** No clean A/B measurement of ARM64EC versus fully emulated Wine for a CPU-bound game was found. tarikbc found a *native ARM64EC DXVK* did not help further. One micro-optimisation is measurable: a K1r0h FEX fork's "lazy AFP" cut FPCR writes in FFXIV on a Snapdragon 8 Elite from **7.3% to 0.75% of process CPU**, roughly 6% of CPU time returned. That patch is not upstream.
- **Limits:** anything the game itself does (its simulation threads) is still translated, so ARM64EC removes the *Wine/driver* overhead, not the *game-logic* overhead.

### 4.3 Memory ordering (TSO)

- x86 guarantees strong (TSO) ordering; ARM doesn't, so translators insert barriers or acquire/release loads. FEX exposes fine-grained switches: `FEX_TSOENABLED`, `FEX_VECTORTSOENABLED`, `FEX_MEMCPYSETTSOENABLED`, `FEX_HALFBARRIERTSOENABLED`, plus `FEX_X87REDUCEDPRECISION`, `FEX_SMCCHECKS`, `FEX_MULTIBLOCK`, `FEX_MAXINST`, `FEX_HIDEHYBRID`.
- **GTA V measured cost:** turning TSO off gave pass 4 57.1 versus 52.5 FPS (TSO default, same session family), about +9%, and four times fewer long frames, but caused one crash in about ten runs. **Safe recommendation:** keep TSO on for long sessions; use `FEX_TSOENABLED=0` only for short sessions where you accept crashes.
- **Hardware help on Oryon:** No source was found showing that the 8 Elite exposes a hardware TSO mode to Android apps, or documenting which ARMv8.x features (LRCPC, FlagM, AFP, LSE) Box64/FEX use on Oryon. *Corrected:* [report 03](03-running-recompiled-ports-and-open-questions.md), B5 lists the features Oryon reports (LSE, LRCPC/LRCPC2, LSE2, FlagM/FlagM2, FRINTTS, AFP and RPRES are present; SVE is absent) and found no documented hardware TSO mode reachable from Android. FEX ships ARMv8.0/8.2/8.4 package variants, which shows it picks code paths by feature level. Treat specific Oryon feature exploitation as **unverified**.

### 4.4 Persistent caches / ahead-of-time translation

| System | Status | What it removes |
|---|---|---|
| FEX disk cache (2609+) | Exists; `FEX_DISKCACHE=1`, off by default; GameNative v1.4.1 ships shared FEX caching (whether that turns on `FEX_DISKCACHE` is unverified; report 03, B14) | JIT compile stutter on first visits and boot time; no published FPS numbers |
| Box64 DynaCache | Available since v0.3.8 and on by default since v0.4.4 (*corrected per report 03, B14*); v0.4.0 recycles dead blocks to cut memory | Faster start-up |
| Microsoft XTA cache / Apple Rosetta 2 AOT | Mature on their platforms | The model the open-source caches are converging on |

**What's missing:** cross-run *profile-guided* re-optimisation (hot traces compiled with more aggressive optimisation) and published measurements of stutter reduction on Android.

### 4.5 Android-side tuning without root

- **Core affinity:** the most important measured lever on the 8 Gen 2 test device (Corrected (3 Dec 2026): those runs kept TSO off by mistake; like for like a pin gained 3%, inside the noise, and its use is to stop runs that land on the little cores), where the game was pinned to the big cores and the launchers and Social Club were parked on the small cores (Social Club's web renderer alone used **59% of a fast core** during a benchmark). *Corrected:* the 8 Elite has 2 prime + 6 performance cores and no small cores, so there are no slow cores to park the launchers on, and `f8` is the wrong mask. Use the masks and in-container pinning methods in [report 03](03-running-recompiled-ports-and-open-questions.md), B10, and treat the size of the gain on the Fold 7 as unverified.
- **GPU floor:** GameNative's Power Control (GPU power level 8/8) gave **+22% overall** on the Thor. *Corrected 5 Dec 2026:* that run kept TSO off by mistake (the test's own correction, chain D1.9); with TSO on, the top clock, a pin and parking together gave 40.4 fps overall against 38.6 (about +5 %, one run).
- **ADPF / Game Mode / thermal headroom API:** none of the sources show any launcher using Android's performance-hint sessions or `getThermalHeadroom()`. This is a clear build opportunity (Section 7).

### 4.6 Game-side CPU load

GTA V's measured CPU-relevant points under translation: VSync Off (removes the 30 FPS lock), Windowed Borderless (prevents minimise on focus loss), and 720p. Population density/variety and distance scaling plausibly reduce simulation load, but **no measurement under translation was found**; add them as matrix axes.

### 4.7 Realistic ceiling

| Improvement | Plausible gain on Fold 7 | Evidence |
|---|---|---|
| VSync Half → Off | Up to ~2× (30 → 50–60) where the CPU allows | Measured on 8 Gen 2 |
| GPU clock floor | ~+20% (Corrected (5 Dec 2026): measured with TSO off by mistake; with TSO on, the clock, a pin and parking together gave about +5% overall, one run) | Measured (+22%) |
| Core pinning + keeping launchers off the game's cores | ~+15% on 8 Gen 2 (Corrected (3 Dec 2026): measured with TSO off by mistake; like for like a pin gained 3%, inside the noise), plus removes "half-speed" sessions. Unverified on the 8 Elite, which has no small cores (*corrected per report 03, B10*) | Measured on 8 Gen 2 |
| TSO off | ~+2–9%, with crash risk | Measured |
| Lazy AFP (ARM64EC) | ~6% CPU | Measured on 8 Elite (FFXIV), out-of-tree |
| Disk caches | Less stutter, not more average FPS | Not measured |
| Sustained thermals on Fold 7 | Negative, probably large | Indirect (HotHardware: 45.4% stability) |

How close translators get to native speed on CPU-bound game code has **not been measured for GTA V on any phone**. Plan for 40–50 FPS bursts and a 30–40 FPS sustained cap on the Fold 7.

---

## 5. NFL Street Reborn on the Fold 7

### 5.1 What Reborn v3.0 is (official sources)

- A **free fan mod of NFL Street 2**, built on the **US GameCube version** (the project states no other version will work); game ID **GN7E69**. You must own your copy; the project shares no game files.
- Distributed as a **launcher** (Windows: `NFL Street Reborn Launcher 3.0.40.zip`; macOS `.dmg` for Apple silicon; Steam Deck `.AppImage`; 64-bit Linux also works). The launcher handles first-time setup, downloads game content updates, offers graphics presets, mods and controller settings, and updates itself.
- Uses a **custom Dolphin fork**: the project says its launcher and Dolphin fork have features that Xbox Dev Mode can't support.
- **Online:** launcher Online tab → sign in with Discord → Quick game or Ranked; best-of-three with live box scores; a public leaderboard and a league. This is custom infrastructure, not plain Dolphin netplay.
- Content updates continue: Midseason Roster Update (November 14, 2026) and Thanksgiving Roster Update (November 27, 2026).

### 5.2 Android status

- **Official:** Android is not a supported platform (the FAQ lists Windows, Apple silicon Macs, Steam Deck and 64-bit Linux). A community Reddit post reports that although the creators said it wouldn't work on Android, it does.
- **Community-verified route:** an "ImRetroidGaming" guide (January 17, 2026, Reborn's pre-3.0 release) reports tested success with official Dolphin for Android: copy the PC-generated patched image and the `User/Textures/GN7E69` folder; rosters and HD textures work. A Reddit thread reports it also works on DolphiniOS.
- **What Android loses:** the launcher (auto-updates, presets, Online tab) and any fork-only Dolphin features. **Online ranked play is effectively PC-only.** Official Dolphin **2609 (September 24, 2026) added Android NetPlay**, but Reborn's online mode runs through its own launcher and fork, so Android ↔ Reborn online is **unverified and unlikely**.
- **3.0-specific risk:** if 3.0 content depends on fork-only Dolphin features, some features may not appear on official Dolphin. **Unverified**; test and report.

### 5.3 Step-by-step (✅ verified by a source · ⚠️ unverified)

1. ✅ **Dump your own disc.** Reborn requires your own US GameCube NFL Street 2. The usual legitimate route is dumping your disc with a homebrew-enabled Wii (e.g. CleanRip). ⚠️ Personal-backup legality varies by country; don't download images.
2. ✅ **Install Reborn on a PC/Mac/Steam Deck** from nflstreetreborn.com/download (Windows launcher 3.0.40) and complete first-time setup.
3. ✅ **Confirm it runs on PC** with updated rosters (the splash shows current players).
4. ✅ **Copy the patched game image** produced by the launcher's Dolphin to the phone's GameCube folder.
5. ✅ **Copy textures:** `User/Textures/GN7E69` → Dolphin's user directory, `Load/Textures/GN7E69` (*corrected:* on Android 16, bring the folder in with Dolphin's own "Import User Data" or a file manager with Storage Access Framework access, rather than writing into `Android/data` directly, per report 03, B11; the guide writes `dolphin.emu`; ⚠️ check the actual package folder on your install). Zipping the folder and unzipping on the phone is faster (⚠️ untested in the guide).
6. ✅ **Install official Dolphin for Android 2609b** (November 7, 2026) from dolphin-emu.org or Google Play.
7. ✅ **Enable** Graphics → *Load Custom Textures* and Advanced → *Prefetch Custom Textures*; confirm game ID **GN7E69**.
8. ⚠️ **Fold 7 settings:** Vulkan backend; **system driver first** (Qualcomm's driver is generally fine for Dolphin), Banners-Turnip A8xx as fallback; internal resolution 3× native; shader compilation "Hybrid Ubershaders" (or "Asynchronous" if stutters persist); 4:3 aspect on the **inner 2184×1968 screen** (near-square, so 4:3 needs no widescreen hack); avoid the 21:9 cover screen. *Corrected 3 Dec 2026 (chain S19.3, C12.6, S19.6, C19.2):* the Turnip arm is a Banners-AIO of Mesa main dated 24 November or later, or StevenMXZ's Turnip v27.0.0-R3, run as the last A/B (Settings › Graphics Settings › GPU Driver, with no game running); not Banners' A8xx zip, which raises compute shared memory to 64 KiB, and Banners writes that conformance tests above 32 KiB fail on an Adreno 830. Internal resolution starts at 2x, with 3x as the A/B (long-press the game › Edit Game Settings › Graphics Settings › Enhancements › Internal Resolution).
9. ⚠️ **Memory:** with texture prefetch on, watch RAM on 12 GB models; disable prefetch if Android kills Dolphin.
10. ✅ **Controls:** map a Bluetooth controller. The guide notes PlayStation icon packs have Square/Circle swapped by the mod itself.
11. ✅ **Updates:** after each roster update, re-run the PC launcher and recopy the image and textures.

### 5.4 Fallbacks

- **Streaming from your own PC** (Moonlight + Sunshine, or Steam Link) keeps Reborn's launcher, fork, and **online ranked** intact at the cost of latency. Best option for online.
- **Running the Windows launcher inside GameNative/Winlator:** this means emulating Dolphin's x86-64 JIT under FEX/Box64, so a JIT is translated by a JIT, with self-modifying-code checks. Expect much worse performance than native Android Dolphin. Not recommended.

---

## 6. Build vs. use: the verdict

### 6.1 Survey of the cutting edge

**Console static recompilation (fast-moving in 2026):**
- **ReXGlue** (Xbox 360; SDK released Feb 2026; **v0.11.0 on Nov 14, 2026**; report 04 found v0.12.0) recompiles PowerPC to C++ with Clang and borrows Xenia's GPU and kernel. It is tracked as the basis of about 164 projects. *Corrected:* the claim that one of them (a Gears of War 2 port) ships an experimental Android APK could not be verified ([report 03](03-running-recompiled-ports-and-open-questions.md), §2.1). Other ReXGlue ports do have Android builds ([report 04](04-native-arm64-builds-vs-avx-translation.md)).
- **XenonRecomp / XenosRecomp** (Xbox 360), **N64Recomp**, **PS2Recomp** (one tracker says its Graphics Synthesizer, VU1 microcode and DMA are still stubbed; others list many PS2 game recomps in beta by late November 2026, so status varies per game), **ps3recomp**, and original-Xbox efforts.
- **GameCube:** several young toolkits exist (GekkoAOT, gcn-recomp, RustCube, sp00nznet's gcrecomp; an Ikaruga project lists "first frame rendered" as pending). **XRecomp** ships an Android app with a GameCube "first version (0.13)". One tracker states that **as of November 24, 2026 no GameCube project meets its inclusion rules as a static recompilation**.
- **NFL Street 2:** no decompilation or recompilation project was found.
- **Per-game work:** every successful recomp still needs per-game function discovery, hand-written hooks, and a reimplementation of the console's GPU and OS.

**x86-64 Windows → ARM64 static/hybrid translation:**
- Research lifters (Remill/McSema/Anvill, rev.ng, RetDec, llvm-mctoll, Rellume/Instrew) work on small or cooperative binaries. None of the sources show any of them handling a modern AAA Windows game.
- **Hard limits:** complete code discovery through indirect jumps and vtables, self-modifying code and embedded JITs (Box64 needed a special DIRTY=2 mode just for heavy self-modifying code), SEH/unwinding semantics, weak-memory correctness for heavily multithreaded engines, packed/obfuscated executables, and the whole Win32/DirectX surface. Wine already solves that last one, so any recompiler would still need Wine.
- **Production systems are all hybrids:** Microsoft's Prism/XTA cache and ARM64EC, Apple's Rosetta 2 AOT plus JIT fallback, and FEX's new disk cache all translate ahead of time *where safe* and fall back to a JIT.

**Decompilation tooling:** Ghidra, IDA, Binary Ninja and angr, plus the matching-decomp toolchain (decomp.me, objdiff, splat, decomp-toolkit, m2c), are mature for console-era binaries. LLM-assisted decompilation (LLM4Decompile and successors) is benchmarked on small single functions. A 50–100 MB modern AAA executable is far beyond any of it.

### 6.2 The hybrid idea: profile-guided ahead-of-time translation on top of FEX

*Translate hot x86-64 functions of a user-supplied binary ahead of time into ARM64EC that interoperates with FEX-emulated code under Wine, driven by on-device profiles.*

- **Prior art:** this is close to Microsoft's ARM64EC/XTA design and to Rosetta 2. FEX already has the ARM64EC integration, and since 2609 a persistent code cache that 2611.1 now buckets correctly across ARM64EC/WoW64.
- **Do caches already deliver most of it?** For *stutter and start-up*, yes. For *steady-state FPS*, a cached JIT block is the same code a JIT would produce. The extra gain would have to come from **better** code (cross-block register allocation, removing redundant flag and TSO work proven safe by analysis). That is real but probably single-digit to low-tens of percent, and the TSO part risks exactly the crashes measured above.
- **What it would take:** a FEX fork with a profile dump, an offline optimising compiler for hot regions, validation (differential testing against the JIT) and cache injection. Realistically many person-months for experts. Scope it first to open-source or DRM-free test programs.

### 6.3 Comparison

**(i) Modern Windows AAA (GTA V):**

| Approach | Performance ceiling | Feasibility | Effort | Maintenance | Legal risk |
|---|---|---|---|---|---|
| Wine/Proton + FEX ARM64EC + DXVK/VKD3D | Measured ~45–60 FPS bursts (8 Gen 2) | Works today | Configuration only | Upstream does it | Low (lawful copy; no DRM bypass) |
| Static recompiler | Theoretically higher, practically unknown | Not demonstrated for any AAA PC game | Years | Per-game, per-patch | Higher: produces a derivative of the game binary; Rockstar's terms forbid reverse engineering |
| Hybrid AOT on FEX (6.2) | +single-digit–low-tens % over JIT (estimate) | Plausible | Many months | Medium, game-agnostic | Low–medium if caches stay local and are never distributed |

**(ii) Sixth-generation console (NFL Street 2):**

| Approach | Ceiling | Feasibility | Effort | Legal risk |
|---|---|---|---|---|
| Dolphin (Android) | Full speed on 8 Elite-class phones for most GameCube titles | Works today | None | Low (own disc) |
| GameCube static recomp | Higher-resolution/frame-rate mods possible | Toolkits immature; no NFL Street project | Months–years, per game | Medium (EA's code; enforcement risk rises if binaries are distributed) |

**Verdict:** **Use and extend Wine/Proton-style layers and Dolphin.** Build tools *around* them: harness, launcher patches, driver testing, cache tooling. A general-purpose compiler/decompiler is defensible to *build*, but it would not make GTA V or NFL Street faster on your phone in any realistic timeframe.

---

## 7. Ranked build roadmap

| Rank | Project | Builds on (licence) | Gap filled | Expected gain on Fold 7 | Effort | Legal risk |
|---|---|---|---|---|---|---|
| 1 | **Fold 7 known-good config pack + automated sweep/benchmark harness** | GameNative (GPL-3.0): exportable last-run metrics (#2440), known configs, `.power-profile`; tarikbc/gtav-android's TESTING method (SurfaceFlinger frame times); adb | No tool sweeps driver × translator × DXVK × resolution and records crashes/frame times | Converts the 67% success rate into a known-good config for *your* phone; likely the biggest reliability win | 1–3 weeks | Low |
| 2 | **GameNative patch set: launcher-aware core pinning, thermal-aware frame pacing, Samsung fixes** | GameNative (GPL-3.0); Android `PerformanceHintManager`, `PowerManager.getThermalHeadroom()` | GameNative's pin misses launcher-started games; no launcher found using ADPF/thermal headroom | +15% where pinning was missing (Corrected (3 Dec 2026): a pin gained 3% like for like; it prevents slow runs rather than speeding up good ones); fewer thermal collapses | 2–6 weeks | Low |
| 3 | **A830 Turnip testing + upstream contributions** | Mesa (MIT), Banners-Turnip scripts, deqp-vk | A8xx is unconformant; A830 bugs found by a handful of people | Fewer black screens/hangs for everyone | Ongoing | Low |
| 4 | **Local translation-cache tooling** | FEX (MIT) disk cache, Box64 (MIT) DynaCache | Caches exist but are off by default (FEX) and unmeasured | Less stutter; faster boot | 1–4 weeks | Low if caches stay on-device and are never distributed |
| 5 | **FEX ARM64EC micro-optimisations** (e.g. upstreaming lazy AFP) | FEX (MIT); K1r0h fork | Measured ~6% CPU win sitting out-of-tree | ~5% CPU-bound | Weeks (needs FEX review) | Low |
| 6 | **Hybrid profile-guided AOT translator (6.2)** (*superseded:* reports 04 and 05 drop this in favour of native ARM64 builds of recompiled ports; see the roadmap in [report 05](05-day-one-system-for-new-recompilations.md), §6.4) | FEX (MIT), LLVM (Apache-2.0 with LLVM exception) | Steady-state code quality beyond JIT | Estimated single-digit–low-tens % | 6–18 months, expert | Low–medium |
| 7 | **GameCube static-recomp experiment** | GekkoAOT / gcn-recomp / RustCube / XRecomp (check each LICENSE; Dolphin-derived stacks are GPL) | Learning; no NFL Street project | Near zero vs Dolphin for this game | Months+ | Medium (do not distribute output) |

### Harness sketch (Rank 1)

1. **Controller (PC, Python + adb):** push a container config (driver, FEX/Box64 version and preset, DXVK, resolution, env vars) into GameNative's container files, or drive the UI with `am`/`input` if the files are not exposed.
2. **Launch** via an intent, start a fixed benchmark (`-benchmark -benchmarkFrameTimes` in GTA V's `commandline.txt`), and capture `dumpsys SurfaceFlinger --latency`, `dumpsys thermalservice`, `/sys/class/kgsl/kgsl-3d0/gpuclk`, per-core frequencies, and logcat (watch for lmkd and phantom-process kills).
3. **Parse** GTA V's benchmark output plus GameNative's exported metrics; record crash/exit codes.
4. **Repeat** each cell ×3; publish a CSV and a Markdown table to this repository.
5. **Upstream** winning configs to GameNative's known-config database.

---

## 8. Risks, legal notes and open questions

### 8.1 Legal landscape (general information, not legal advice)

- **Interoperability case law (US):** *Sega v. Accolade* (9th Cir. 1992) held intermediate copying during reverse engineering for interoperability can be fair use. *Sony v. Connectix* (9th Cir. 2000) extended that to a PlayStation emulator. *Sony v. Bleem* (2000) concerned comparative screenshots in emulator advertising. *Google v. Oracle* (2021) found reimplementing an API's declaring code fair use.
- **DMCA §1201:** prohibits circumventing access controls. §1201(f) allows limited circumvention for interoperability of independently created programs, but not for distributing the circumvented work. **EU:** the Software Directive (2009/24/EC, Art. 6) permits decompilation strictly necessary for interoperability, under conditions.
- **Enforcement facts:**
  - *Nintendo v. Tropic Haze* (Yuzu) settled on March 4, 2024 by consent judgment in the US District Court of Rhode Island, with US$2.4 million in monetary relief for Nintendo and a permanent injunction; key handling and piracy facilitation were central to the case.
  - Dolphin's Steam release was withdrawn in 2023 after a Nintendo of America lawyer's letter to Valve (May 2023) objected that Dolphin incorporated Nintendo's cryptographic keys without authorization and asked Valve to block the release; Dolphin later clarified this was not a DMCA notice.
  - Take-Two acted against re3/reVC (settled 2023), a native GTA V Android port (Sept 2026), four WebAssembly-derived projects in notices GitHub published on Nov 18, 2026 (Muguet with 263 forks, glue5 with 349, gta5mobile-android with 14, PlayGTA5), and leaked-GTA VI-file projects (Nov 24, 2026, Leonida plus 3,007 repositories disabled). Its November 18, 2026 notice takes the position that "bring your own files" disclaimers don't automatically protect developers from secondary liability when their conduct knowingly facilitates infringement.
- **Defensible design choices:** game-agnostic; no bundled game code, assets, keys or firmware; no circumvention of DRM, anti-tamper or anti-cheat; user-supplied, lawfully obtained files; nothing derived from leaked or unauthorised builds; **never distribute translated or recompiled game binaries or caches**.
- **Individual licence terms:** even if a tool is lawful, Rockstar's terms forbid reverse engineering. Analysing or recompiling GTA V's executable yourself could breach your licence, which is another reason to stay on Wine/FEX, where the game runs unmodified. Note that tarikbc's tool patches *Social Club's* CEF library (not the game), and some will still consider that a modification of Rockstar-distributed files.
- **Proprietary drivers:** don't redistribute Qualcomm driver binaries extracted from other apps.

### 8.2 Open questions (could not be verified)

*Corrected:* [report 03](03-running-recompiled-ports-and-open-questions.md) answers each of these (B1–B14), either from sources or with an on-device experiment design. The Mesa MR 46551 question is settled: it is merged.

- Stock Qualcomm driver versions per One UI 8 vs 8.5 build; whether Samsung offers any updatable GPU driver.
- Whether Mesa MR 46551 is merged (sources conflict).
- Any controlled GTA V run on a Fold 7 or S25 Ultra with settings on screen.
- A head-to-head of Box64 vs FEX on the 8 Elite with methodology.
- Which Oryon ARMv8.x/9 features FEX/Box64 exploit; whether any hardware TSO mode is reachable on Android.
- Whether Reborn 3.0 content needs fork-only Dolphin features absent from official Android Dolphin.
- Root cause of the HONOR Magic V5 / S25 Edge reliability lead.
- Whether GOS on One UI 8.x throttles emulator packages, and measured effects of coolers or bypass charging on the Fold 7.

---

## Sources

**Adreno 830 drivers (Mesa / Turnip / Qualcomm / wrappers)**
- [Banners-Turnip (repository)](https://github.com/The412Banner/Banners-Turnip)
- [Banners-Turnip releases](https://github.com/The412Banner/Banners-Turnip/releases)
- [Banners-Turnip release v27.0.0-20261129-r2](https://github.com/The412Banner/Banners-Turnip/releases/tag/v27.0.0-20261129-r2)
- [whitebelyash/mesa-tu8 releases](https://github.com/whitebelyash/mesa-tu8/releases)
- [ShineeX1/A8xx-Mesa-Turnip: v26.3.0-20261003 A830-tuned test](https://github.com/ShineeX1/A8xx-Mesa-Turnip/releases/tag/v26.3.0-20261003-a830-tuned-test-r2)
- [ShineeX1/A8xx-Mesa-Turnip: v26.3.0-20260929 A830-tuned test](https://github.com/ShineeX1/A8xx-Mesa-Turnip/releases/tag/v26.3.0-20260929-a830-tuned-test-r2)
- [lfdevs/mesa-for-android-container](https://github.com/lfdevs/mesa-for-android-container)
- [LKML: drm/msm A8xx series](https://lkml.iu.edu/2511.1/04425.html)
- [Pocket Gaming: guide to Android Turnip drivers (2026)](https://pocket-gaming.org/2026/06/15/the-definitive-guide-to-android-turnip-drivers-hardware-compatibility-2026/)
- [XDA: playing PC games on Android, and the community rebuild that worked](https://www.xda-developers.com/tried-playing-pc-games-only-thing-worked-was-community-rebuild-controversial-app/)
- [XDA: Qualcomm could be planning to supercharge PC game emulation on Android](https://www.xda-developers.com/qualcomm-could-be-planning-to-supercharge-pc-game-emulation-on-android/)
- [zoerakk/qualcomm-adreno-driver (provenance notes)](https://github.com/zoerakk/qualcomm-adreno-driver)
- [ArmSX3 driver page](https://armsx3.com/driver/)
- [winebox64/winlator releases](https://github.com/winebox64/winlator/releases)
- [DeepWiki: Vortek driver](https://deepwiki.com/winebox64/winlator/6.3-vortek-driver)

**Launchers and GTA V configuration**
- [tarikbc/gtav-android](https://github.com/tarikbc/gtav-android)
- [GameNative releases](https://github.com/utkarshdalal/GameNative/releases)
- [Android Authority: GameNative update for Pixels, Exynos and Galaxy phones](https://www.androidauthority.com/gamenative-update-pixels-exynos-galaxy-phones-3737053/)
- [Tech Insider: Winlator vs GameNative vs GameHub (2026)](https://tech-insider.org/winlator-vs-gamenative-vs-gamehub-2026/)

**CPU translation (FEX, Box64, ARM64EC)**
- [FEX-2611 release coverage](https://www.linuxcompatible.org/story/fex2611-release-valvefunded-x86onarm64-emulator-gains-avxneconvert-necesse-fix)
- [FEX-2611.1 stable patch coverage](https://www.linuxcompatible.org/story/fex26111-stable-patch-ships-with-codecache-rework-and-steam-frame-crash-fix)
- [Warp2Search: FEX-2611.1](https://www.warp2search.net/story/fex26111-stable-patch-ships-with-codecache-rework-and-steam-frame-crash-fix)
- [FEX-2609 release coverage (disk cache)](https://www.linuxcompatible.org/story/fex-2609-release-disk-cache-and-performance-gains-for-arm64-linux-emulator)
- [FEX-Emu Launchpad PPA](https://launchpad.net/~fex-emu/+archive/ubuntu/fex)
- [K1r0h/FEX release FEX-2611.1-xla](https://github.com/K1r0h/FEX/releases/tag/FEX-2611.1-xla)
- [The412Banner/Nightlies: FEXCore-2611](https://github.com/The412Banner/Nightlies/releases/tag/FEXCore-2611)
- [The412Banner/Nightlies releases](https://github.com/The412Banner/Nightlies/releases)
- [The412Banner/Nightlies: nightly-20261123](https://github.com/The412Banner/Nightlies/releases/tag/nightly-20261123-140257)
- [Box64 v0.4.4 release](https://box86.org/2026/08/new-box64-v0-4-4-release/)
- [Box64 v0.4.2 release](https://box86.org/2026/04/new-box64-v0-4-2-released/)
- [Box64: preview of improved non-4K page-size handling](https://box86.org/2026/08/preview-of-next-box64-improved-non-4k-pagesize-handling/)
- [Box64 changelog](https://github.com/ptitSeb/box64/blob/main/docs/CHANGELOG.md)
- [box86.org](https://box86.org/) · [box86.org feeds](https://box86.org/feeds/)
- [Boiling Steam: Box64 expands into RISC-V and LoongArch](https://boilingsteam.com/box64-expands-into-risc-v-and-loong-arch-territory/)
- [Microsoft Learn: ARM64EC](https://learn.microsoft.com/windows/arm/arm64ec)
- [slopization/wine: proton-11.0-39-arm64ec](https://github.com/slopization/wine/releases/tag/proton-11.0-39-arm64ec)
- [YouTube: FEX vs Box64 comparison](https://www.youtube.com/watch?v=hTFoLh2CF2I)
- [YouTube: related test](https://www.youtube.com/watch?v=g1dnYtkGTp0)

**NFL Street Reborn and Dolphin**
- [NFL Street Reborn: how to play online](https://nflstreetreborn.com/how-to-play-online)
- [UbuntuHandbook: Dolphin 2609 with Android NetPlay](https://ubuntuhandbook.org/index.php/2026/09/dolphin-emulator-2609-released-with-android-netplay/)
- [Tech Insider: best GameCube emulator, Dolphin 2609](https://tech-insider.org/best-gamecube-emulator-dolphin-2609-pc-android-steam-deck-2026/)

**Static recompilation landscape**
- [Recompendium: launchers](https://recompendium.com/en/launchers/)
- [Recompendium: ReXGlue](https://recompendium.com/en/tool/rexglue/)
- [unricopie: launchers](https://nio03.github.io/unricopie/en/launchers/)
- [PortedGames: recompiled games](https://portedgames.com/recompiled-games/)
- [Recompedia: GameCube](https://recompedia.com/platform/gamecube)
- [GekkoAOT](https://github.com/ant0-blase/GekkoAOT)
- [gcn-recomp](https://github.com/robzombie91/gcn-recomp)
- [sp00nznet/ikaruga](https://github.com/sp00nznet/ikaruga)
- [sp00nznet/ww](https://github.com/sp00nznet/ww)
- [RustCube](https://github.com/mobdon/RustCube)
- [XRecomp](https://github.com/MisterAlex95/Xrecomp)
