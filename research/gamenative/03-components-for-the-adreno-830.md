# 03. Components: which drivers, Wine, FEX, DXVK and VKD3D the Fold 7 can use

> *Corrected 3 Dec 2026:* 13 statements below were overturned by later work; each is marked where it stands.

Everything GameNative offers for download comes from one list, `manifest.json` in its repository. This page sorts that list (read at `645da3f`, 2 Dec 2026) for an Adreno 830, then adds what is newer outside the app. Labels as in the [README](README.md#how-sure-is-this).

## The answer first

| Part | Use first | Then try | Leave alone on a Fold 7 |
|---|---|---|---|
| GPU driver | **Turnip Gen8 V30** (the default) | Turnip Gen8 V38; "System" (the phone's own 512.800.39); Qualcomm **qcom-800.64**. *Corrected 3 Dec 2026 (chain C12.3, O17.6):* for GTA V the order is fixed: probe V30, V38 and an imported Banners-AIO build of 24 Nov 2026 or later before Enhanced's first start; V30 starts the game; then one A/B, V30 against that AIO; then V38's own game A/B, then qcom-800.64 or an imported zip; System only as Legacy's Direct3D 11 fallback (section 1) | Drivers for Adreno 6xx/7xx, 840 and 85x (section 1) |
| Wine | **proton-11.0-2-arm64ec-13** (default), or our F7 Wine 7014 for GTA V | proton-11.0-3-arm64ec-1 | The x86-64 builds, except as a last resort |
| FEX | The container's version; new containers get **2611-gn-7** on the phone's 1.4.1 and **2611-gn-13** on the 1.4.2 prerelease (chain D17.2) | — | Older than 2611 |
| DXVK (DirectX 8–11) | **2.4.1-gplasync** (default) | DXVK-GPLASYNC 2.7.1-1 | **DXVK 3.x until tested**: it needs Vulkan 1.4, and GameNative tells games 1.3 (section 4). *Corrected 3 Dec 2026 (section 4):* DXVK's code asks for Vulkan 1.3, so 1.3 does not block 3.x; it waits for a GTA V baseline on 2.4.1-gplasync |
| VKD3D (DirectX 12) | **VKD3D 3.1** | 2.14.1 (default) for a one-launch comparison | Older than 2.13 |

Nothing on this page was measured on the owner's phone except where it says **[F7]**.

## 1. GPU drivers

The Fold 7 runs Qualcomm's driver **512.800.39** (`0x80320027`) **[F7]** ([STATE.md](../STATE.md)). In a container, the **Graphics Driver** "Wrapper" loads either that driver ("System") or a driver from the list through adrenotools, without root **[doc]**.

**Made for the Adreno 830 (8xx Turnip and Qualcomm 8 Elite builds)** **[doc]**, names as the app shows them:

| Driver | What it is | Note for the Fold 7 |
|---|---|---|
| **Turnip Gen8 V30** | Community A8xx Turnip | GameNative's default for Adreno 830–839 since at least 1.4.0 (840s get T26, 850s Rutabaga); the owner's DirectX 12 probe passed on it **[F7]**. *Corrected 3 Dec 2026 ([kit/wine/ENHANCED.md](../../kit/wine/ENHANCED.md)):* on the set-up as recorded; the probe's file names no driver and proves only a "gen8" driver name |
| **Turnip Gen8 V38** | StevenMXZ's A8xx build, Mesa 27.0.0, Vulkan 1.4.363 (#2343, 4 Nov) | The newest A8xx Turnip in the app. Not the default anywhere (an earlier report here said it was; see the README) |
| Turnip Gen8 V37, V34, V28, V25, V23; "A8XX MR v25.1"; "a8xx-gen8-V22" | Older A8xx builds | Fallbacks for a game that broke on a newer one |
| Turnip Adreno Driver T30 and T26 (@Mr_Purple_666) | Community 8xx Turnip | T26 is GameNative's default for Adreno 840 (8 Elite Gen 5). A guide says these "are now supported" on 8xx GPUs **[report]**; no Adreno 830 result found **[lead]** |
| **qcom-800.64**, 8Elite-800.51, 8E-800.46, 8E-800.40, 8E-800.36 … 8E-800.21 | Qualcomm's own 8 Elite driver, other builds | Same family as the phone's 512.800.39, and newer. No Fold 7 result found **[lead]** |
| 8E-805.0, v805 | Qualcomm 805 branch | Named for the 8 Elite; untested here **[lead]** |
| Rutabaga-26.10.10 | Turnip for Adreno 85x (8 Elite Gen 6) | GameNative's default for those chips only (#2503) |

**Made for other GPUs** (by their names and GameNative's own defaults) **[inferred]**: Turnip v27.0.0-R1 and every v24.x–v26.x build (Adreno 6xx/7xx; GameNative's default for those is "Turnip v26.2.0 R4"), "Turnip v26.1.0 A12 Fix" (Adreno A12), qcom-842.x and "8eGen5-842.x" (Adreno 840), qcom-849, qcom-840, qcom-837, Adreno_819, Adreno_814, v762 and adreno_762.10. *Corrected 3 Dec 2026 (GameNative v1.4.1 (`14c5905`) `manifest.json` lines 205–237; [Adreno 830, custom drivers](../adreno-830/notes/custom-drivers.md), the v842.6 release note and the GameHub drivers' release feed; chain D12.48, L12.9, C12.6):* no source states an Adreno 840 target for the 842 drivers. The list holds qcom-842.19, qcom-842.16 and qcom-842.13 (undated), 8eGen5-842.8 (id and name), 8Elite2-842.6 (its id; the app shows it as "8eGen5-842.6") and 842.1 (shown as "qcom-842.1"). A v842.6 build is labelled "extracted from 8 gen 5 device for Elite devices" **[doc]**. 842.6 and 842.8 are out for this phone by age, not by GPU: the GameHub builds of both date from 27 Oct 2025 **[doc]**. The chain rules out no other 842 build; 842.13 to 842.19 are untested here.

**Newer than the app's list** (import through Settings › Emulation › **Driver Manager**) **[doc]**:

| Build | Date | What it is |
|---|---|---|
| StevenMXZ Adreno-Tools-Drivers `v40` | commit of 23 Nov 2026 | "One AdrenoTools package for A6xx, A7xx and A8xx", built from Mesa main with the A8xx patch set (including mesh shaders emulated with compute shaders) |
| StevenMXZ `v39` (Turnip Gen8 V39) | 30 Sep 2026. *Corrected 3 Dec 2026 (chain D12.28; [report 13, Wine and Proton, 02](../13-wine-proton/02-open-questions-answered.md), section 10):* 7 Nov 2026 (base `2648b205`), with a "Patched" variant that has mesh shaders | A guide updated 23 Nov 2026 recommends it for the 8 Elite (AYN Odin 3) **[report]** |
| StevenMXZ `v886.6`, `v891.17` | 24 Nov 2026 | Qualcomm driver packages for A7xx and A8xx, not Turnips; their tags sit on the repository's commit "restore Gen8 profiles and disable A8xx concurrent binning", which no Turnip release carries yet (corrected 5 Dec 2026) |
| Banners-Turnip `v27.0.0-20261202` | 2 Dec 2026 | Automated builds from Mesa main, several a day. Its June–September releases carried an A8xx file, and their notes say to add `TU_DEBUG=sysmem` if an A830 looks glitchy **[report]**; the newest release was not opened |
| Qualcomm 800.72 | — | Listed in another app's (WinNative's) release notes **[report]**; not in GameNative |

Order to try on a game that misbehaves (one change per test, cool start each time, as in [FPS report 07](../fps/07-proving-a-30-fps-floor.md)) **[inferred]**: Turnip Gen8 V30 → Turnip Gen8 V38 → System → qcom-800.64 → an imported V39/V40. *Corrected 3 Dec 2026 (chain C12.3, O12.1, O12.2, O17.6, C12.6, D17.35, C15.2):* GTA V follows one order. Before Enhanced's first start, run the DirectX 12 probe on V30, V38 and a Banners-AIO build of 24 Nov 2026 or later (R3 optional); a driver that fails a must line (12_0, tiled buffer and texture lines ok) is out. V30 starts the game, since a pass makes a driver eligible, not better. After it, one A/B of V30 against that AIO with `nolrz` the same on both; V38's own game A/B after that, then qcom-800.64 or an imported zip. System is only Legacy's Direct3D 11 fallback: for DirectX 12 it would most likely stop at 11_1 (untested). An imported Turnip should be built from Mesa main of 24 Nov 2026 or later, a Banners-AIO and not Banners' A8xx. Known configs in GameNative's database were made on whatever their senders used; GameNative's crowd data has no per-driver breakdown for the Fold 7 ([04](04-features-and-settings.md), section 9).

## 2. Wine and Proton

| In the list | Kind | Note |
|---|---|---|
| **proton-11.0-2-arm64ec-13** | ARM64EC | The default (since #2488, 22 Nov). Our F7 Wine 7013/7014 is this build plus our patches ([kit/wine/README.md](../../kit/wine/README.md)). *Corrected 3 Dec 2026 ([kit/wine/README.md](../../kit/wine/README.md); [report 13, Wine and Proton, 02](../13-wine-proton/02-open-questions-answered.md), section 9):* not quite. F7 builds 7001–7014 start one commit earlier, at `a23e5548d1`, where the release tag points; GameNative built this one from `63a44331fa`, which adds PR #142 (semaphore recycling), so F7 Wine lacks #142 |
| proton-11.0-2-arm64ec-12, -9, -1 | ARM64EC | Earlier rebuilds; a container keeps the one it was made with |
| **proton-11.0-3-arm64ec-1** | ARM64EC | New in 1.4.2 (#2548). Valve released Proton 11.0-3 on 24 Nov 2026 **[doc]**; GameNative's builds of it are tagged 26 Nov to 1 Dec. Needed for the anti-cheat mode ([05](05-anti-cheat-mode.md)). *Corrected 3 Dec 2026 (chain D1.28; GameNative's `ManifestRepository.kt` and `ContainerConfigDialog.kt` at v1.4.1, `14c5905`):* not tied to 1.4.2. #2548 (`34f3bdd`) added it to the manifest on GameNative's master branch, which 1.4.1 also reads, at most once a day, so 1.4.1's Wine Version list already offers it; only the anti-cheat switch that needs it is new in 1.4.2 |
| proton-11.0-1-arm64ec-1, proton-10.0-4-arm64ec-1, proton-10.0-arm64ec-2 | ARM64EC | Older bases, for a game that regressed on 11 |
| proton-…-x86_64-… (every version) | x86-64 | All of Wine runs under the x86 emulator, not only the game. Highest CPU cost; a last resort ([FPS notes, gap-gtav-enhanced.md](../fps/notes/gap-gtav-enhanced.md), option E) **[inferred]** |

What GameNative's Proton builds add over Valve's, from their release notes **[doc]**: one SDK 28 build with 16 KB page support; userspace ntsync (ntsync-android) that prefers the kernel's `/dev/ntsync` when it exists; fsync; `WINE_FAST_YIELD`; FEX integration (shared statistics, a thread-attach guard) and a FEX unixlib loader; a `WINEVMEMMAXSIZE` address-space cap; Steam's `lsteamclient` built in; Android fixes (clipboard bridge, URL launching, DNS, network, audio period, MIDI, gamepads).

GamingOnLinux expects Proton 12 after Wine 12, some time next year (24 Nov 2026) **[report]**.

## 3. FEX (the x86-64 to ARM translator)

| In the list | What it is |
|---|---|
| **FEX 2611-gn (13)** | Upstream FEX-2611.1 (11 Nov 2026) plus GameNative's patch series. Default for new containers from 1.4.2 |
| 2611-gn (11), (10), (9), (7), (6); 2610-gn (5) | Earlier steps of the same series |
| FEX 2609, 2608, 2607, 2601-217d039 | Plain upstream releases |

GameNative's gn-9 to gn-13 steps (26 Nov to 2 Dec) add **code-map recording**: indirect jump targets (gn-9), extension records (gn-10), the blocks that ran (gn-11), run counts and instruction families (gn-12), and writing maps without code caching (gn-13) (GameNative/FEX commit log) **[doc]**. *Corrected 3 Dec 2026 ([report 13, Wine and Proton, 02](../13-wine-proton/02-open-questions-answered.md), section 2; GameNative/FEX's tags, read 3 Dec):* gn-12 is a name in the commit messages only. It was never tagged, and in that repository a `gn-<n>` tag is what builds a FEX package, so there is no gn-12 build: its patches (0020–0023) first shipped in gn-13, which is why the list above has no 2611-gn (12) **[doc]**. They feed the code caches and uploads of [06](06-privacy-and-uploads.md); nothing in them is described as a speed change for a game.

**FEXCore Preset** (Emulation tab) sets these variables (`FEXCorePresetManager.java`) **[doc]**:

| Preset | TSO | Vector TSO | memcpy TSO | Half-barrier TSO | x87 reduced precision | Multiblock | Extra |
|---|---|---|---|---|---|---|---|
| Stability | on | on | on | on | off | off | — |
| Compatibility | on | on | on | on | off | on | — |
| **Intermediate** (default) | on | off | off | on | on | on | — |
| Performance | off | off | off | off | on | on | — |
| Extreme | off | off | off | off | on | on | small TSC scale, volatile metadata |
| Denuvo | off | off | off | off | on | on | as Extreme, plus full self-modifying-code checks and the hypervisor bit hidden |

The repository's decision for GTA V stands: leave TSO and Multiblock on ([STATE.md](../STATE.md)).

## 4. DXVK (DirectX 8–11 to Vulkan)

| In the list | Note |
|---|---|
| **2.4.1-gplasync** | Default for the Fold 7 (and for every Adreno 7xx/8xx) |
| DXVK-GPLASYNC 2.7.1-1, 2.6.2-1, 2.5.3-1, 2.4.1-1 (and "pre-reg"), 2.3.1-1 | Async pipeline builds: less stutter at the cost of brief missing effects |
| DXVK 2.7.1, 2.6.2, 2.5.3, 2.4.1, 2.3.1, 1.10.x, 1.9.2 | Plain builds, for games that misdraw with async |
| "DXVK 2.4.1 wowfix (ARM64 only)" | For World of Warcraft (game fix #2157) |
| DXVK 1.10.9-sarek, 1.12.0-sarek | The "sarek" line is for older GPUs (GameNative's Adreno 6xx default is 1.11.1-sarek); not needed here |
| **DXVK 3.1.1** | A community build (Arihany/WinlatorWCPHub `.wcp`, #2343). See below |

**Why not DXVK 3.x yet.** DXVK 3.0 (25 Jun 2026) "now requires Vulkan 1.4 driver level support" (Phoronix) **[doc]**. *Corrected 3 Dec 2026 (the labels in the [README](README.md#how-sure-is-this)):* Phoronix is a news site, so this label is **[report]**. GameNative's **Vulkan Version** setting offers 1.1, 1.2 and 1.3 (`arrays.xml`) **[doc]**, and on the owner's phone the wrapper reported Vulkan 1.3.284 to the game **[F7]**. *Corrected 3 Dec 2026 (chain D17.16; `GraphicsTab.kt` at v1.4.1 `14c5905` and `f674209`):* a Bionic container, the Fold 7's, has no Vulkan Version setting: only Glibc containers with Vortek-type drivers show one, and no screen uses that `arrays.xml` list. The container keeps its stored 1.3, and GameNative adds the system driver's patch number, hence the 1.3.284 **[doc]**. So DXVK 3.1.1 may refuse to start or fall back on this stack unless the community build was changed to accept 1.3; that was not checked **[inferred]**. DXVK 3.2 (26 Nov 2026, present timing; [report 08](../08-claude-build-plan-fold7-runtime-layer.md)) is not in GameNative's list. Test a 3.x build only as one A/B run on a game that already works on 2.4.1. *Corrected 3 Dec 2026 ([DXVK track, 03](../upstream-dxvk/03-vulkan-requirements-and-device-selection.md), section 1; [20](../upstream-dxvk/20-dxvk-on-the-fold-7.md), sections 2 and 7):* "Vulkan 1.4" is DXVK's advice about which drivers have the features it needs, not a check in its code. The code refuses a GPU only below Vulkan 1.3 or without one of 53 required features, so the wrapper's 1.3.284 passes, and a missing feature would show as a `Skipping:` line in DXVK's log. For GTA V, after a baseline on 2.4.1-gplasync, one change per session: DXVK-GPLASYNC 2.7.1-1, then DXVK 3.1.1, then 3.2 from the hub only if 3.1.1 is at least equal.

## 5. VKD3D (DirectX 12 to Vulkan)

| In the list | Note |
|---|---|
| **VKD3D 3.1** (`vkd3d-proton-3.1-gn1`) | vkd3d-proton 3.1 plus upstream fix `563eb6ca` (Unreal Engine 5 games no longer fail on Turnip without host memory import) (#2343). The owner's probe passed with it: feature level 12_0 real, tiled resources created **[F7]**; it maps no tile, so binding is untested (*corrected 5 Dec 2026, chain-inbox GRD7, GRL5: it said tiled resources working*). *Corrected 3 Dec 2026 ([kit/wine/ENHANCED.md](../../kit/wine/ENHANCED.md)):* VKD3D 3.1 is the set-up as recorded; the probe's file does not record the VKD3D version |
| 3.0.1-0, 3.0.1-4559a01d (nightly), 3.0b, 2.13, 2.12, 2.6 | Older |
| 2.14.1 | The default; bundled, not in the download list |

vkd3d-proton 3.1 is also upstream's newest release (tag commit 27 Oct 2026) **[doc]**. For GTA V Enhanced the repository already chose VKD3D 3.1 ([kit/wine/ENHANCED.md](../../kit/wine/ENHANCED.md)).

## 6. Box64 and WOWBox64

The list has Box64 0.4.4 and WOWBox64 0.4.4 and 0.3.6 **[doc]**. On a Fold 7 they matter only for the x86-64 Wine builds or as the **32-bit Emulator** for old 32-bit games; FEX code maps and caches now run in every ARM64EC container whichever 32-bit emulator it uses (#2538) **[doc]**. Upstream's tags go up to `v0.4.5-1` (a commit of 7 Aug 2026); GameNative ships 0.4.4 **[doc]**.

## 7. Adding something the list does not have

- Drivers: Settings › Emulation › **Driver Manager**, then the driver's `.zip`.
- Wine/Proton, DXVK, VKD3D, FEX: Settings › Emulation › **Wine/Proton Manager** or **Contents Manager**, **Import .wcp Package**. Our F7 Wine 7014 is installed this way ([kit/wine/README.md](../../kit/wine/README.md)). *Corrected 3 Dec 2026 (GameNative's code at `f674209`: `WineProtonManagerDialog.kt` 774, `ContentsManagerDialog.kt` 195):* the two managers name their buttons differently. Wine or Proton: Settings › Emulation › **Wine/Proton Manager** › **Import .wcp Package**. DXVK, VKD3D, FEX and the other components: Settings › Emulation › **Contents Manager** › **Import .wcp from device**.
- GameNative's FAQ says every Turnip driver option (for example `heap_memory_percent`) can be set as an environment variable of the same name in the container's **Environment** tab **[doc]**.

## Added 3 Dec 2026 (chain link 17)

What is inside the Gen8 Turnip drivers GameNative offers, read in their source: the detail behind chain [D17.39 to D17.41](../../chain/17-gamenative-settings.md). In short: V38 changes five things at once against V30 (a newer Mesa, the KGSL patches, binning forced off, per-sample interpolation off, 64 KiB of shared memory); GameNative's nolrz turns LRZ off but leaves V30's concurrent binning on; and no driver in GameNative's list has Mesa's LRZ fix of 4 Nov 2026.

- **GameNative's V38 is the plain build.** Its `Turnip Gen8 V38` download (`downloads.gamenative.app/drivers/Turnip_Gen8_V38.zip`, size from one fetch, HTTP 200) is 2,765,405 bytes, the size of the plain `Turnip_Gen8_V38.zip` in release v27.0.0-R1 of https://github.com/StevenMXZ/Adreno-Tools-Drivers; the Patched zip is 2,805,553 bytes (both zips' directories read) **[doc]**. That GameNative's file is this build is inferred from the size **[inferred]**.
- **What the plain A8xx zip changes.** The maker's workflow as it stood on V38's release day, commit `b3b32ad30e` (30 Sep 2026; next changed 7 Nov), builds it from Mesa main (`.github/workflows/build_turnip.yml` lines 15–38, variant `a8xx-patchs2`; `a8xx-patchs1` is the Patched zip) with **[doc]**:
  - five KGSL patches, the zero-timeout poll among them (`patches/patchs2/common/apply_common.sh` lines 10–30);
  - a gen8 stack, `patches/patchs2/a8xx_gen8.patch`, that runs 128-wide waves, as V30 does (lines 329–338: `supports_double_threadsize` True), forces nocb, so concurrent binning is off (lines 724–746), and turns per-sample interpolation off for "target" GPUs (lines 794–861), whose Adreno 830 test (`chip_id == 0xffff44050000 || 0x44050001`) is always true, so on every GPU;
  - 64 KiB of compute shared memory (`patches/patchs2/a8xx_shared_mem.py` lines 20–31), where V30 gives the Adreno 830 32 KiB (`src/freedreno/common/freedreno_devices.py` line 1419 in V30's tree, https://github.com/whitebelyash/mesa-tu8 at `d185f62a24`).
- **V30's binning under nolrz.** V30 is built from that tree's gen8 branch (the maker's `build_turnip.sh` at `50cbd61`, lines 8 and 44). There, in `src/freedreno/vulkan/`, concurrent binning stops only for a running query or a pass without hardware binning (`tu_cmd_buffer.cc` lines 3300–3316), for "LRZ fast clear disabled" while an LRZ view exists, or for TU_DEBUG nocb (lines 3052–3077). Under nolrz (`tu_device.cc` line 3149: `use_lrz = !TU_DEBUG_START(NOLRZ)`) no image gets an LRZ view (`tu_lrz.cc` lines 215–247), so GameNative's nolrz leaves binning on **[doc]**. Sysmem passes patch the binning out by default (`tu_cmd_buffer.cc` lines 3108–3176), and V30's built-in profile for DXVK and vkd3d is `prefer_sysmem` (`src/util/00-mesa-defaults.conf` lines 1396–1426, built into the driver on Android by `src/util/meson.build` lines 237–240), which a typed `TU_AUTOTUNE_ALGO` replaces (`tu_autotune.cc` lines 277–283) **[doc]**. So in GTA V few passes most likely bin **[inferred]**.
- **LRZ in T30 and Rutabaga.** Mesa main has `use_lrz = !TU_DEBUG_START(NOLRZ)` at four commits from 15 Jul to 19 Oct 2026 (https://github.com/chaotic-cx/mesa-mirror at `7a2bdd35b2`, `5842099c6d`, `8c3c0b99ff` and `f28352d117`: `src/freedreno/vulkan/tu_device.cc` lines 3196, 3214, 3239 and 3240) **[doc]**. T30 (17 Aug) and Rutabaga (10 Oct) are 26.3.0-devel builds with no published source (T30's repository, https://github.com/MrPurple666/purple-turnip at `f8de345`, holds only a README), so both most likely keep LRZ on, as their bases do **[inferred]**.
- **Mesa's LRZ fix of 4 Nov 2026.** Commit `2ce86eedc5` fixes partial LRZ fast clears on A8XX (its message: 'Fixes e.g. "Conan Exiles"'); it adds `lrz_fc_slice_pitch` to `src/freedreno/fdl/freedreno_lrz_layout.h`, which V30's tree lacks **[doc]**. By date it is not in V38, T30 or Rutabaga either **[inferred]**.

Read on 3 December 2026 at the commits and lines given, Mesa through its mirror. T30's and Rutabaga's dates are from [Adreno 830](../adreno-830/README.md), section 3.2, and [Turnip 03](../turnip-adreno830/03-community-builds.md), section 1.
