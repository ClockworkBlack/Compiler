# Sources

Everything read for this folder, 2–3 December 2026. Mesa and GameNative were read as source code, in scratch clones outside this repository; GitLab issues and merge requests through GitLab's public API, comments through its GraphQL API. GitHub release pages through their HTML pages and Atom feeds. No driver, firmware or game file was downloaded.

## Mesa (gitlab.freedesktop.org/mesa/mesa)

Source at `main` `a41b0ca0` (3 Dec 2026, 00:54 UTC):
- `src/freedreno/common/freedreno_devices.py` (the A8xx entries and the A830 entry), `freedreno_dev_info.h`, `freedreno_dev_info.py`
- `src/freedreno/vulkan/tu_device.cc` (extensions, features, device name, API and conformance version), `tu_knl_kgsl.cc` (KGSL probing: ray-tracing fuse, virtual buffers, UBWC), `tu_util.cc` and `tu_util.h` (`TU_DEBUG` options), `tu_cmd_buffer.cc` (magic registers and the UBWC flag hint), `00-turnip-defaults.conf` (game and engine overrides)
- `docs/drivers/freedreno.rst` (hang-debug switches, `TU_DEBUG_FILE`, autotune), `docs/release-calendar.csv`, `docs/relnotes/26.3.0.rst`, `docs/relnotes/26.3.1.rst`
- `src/util/log.c`, `src/util/log.h` (the Android log tag)
- `tu_util.cc` and `tu_device.cc` at tags `mesa-23.1.0` to `mesa-26.3.0`, for the history of `noconform`
- Commit lists: `src/freedreno/common/freedreno_devices.py` since Oct 2025; `src/freedreno` since 1 Jun 2026 (899 commits, [data](data/freedreno-commits-by-domain.tsv)); the `26.3` branch since 20 Sep 2026; tags `mesa-26.*`; branch membership of the key commits

Merge requests (`https://gitlab.freedesktop.org/mesa/mesa/-/merge_requests/<number>`):
- Bring-up and releases: !38450, !39874, !40283, !40458, !40550, !43878
- A8xx and KGSL fixes: !44838, !44352, !45930, !45918, !45937, !46105, !46108, !46114, !45673, !46332, !46240, !46551, !46486, !46441, !46640, !46648, !46588, !46694, !46796, !46146
- Open: !44464 (with its discussion), !45973 (with its discussion), !46729, !46139, !46400, !45146, !46204, !46726, !46687, !39751, !47010, !47011, !46692, !45525, !47007
- Closed without merge: !46568 (A830 fibers per SP), !46589 (A8xx workgroup tile height), !46456 (A8xx LRZ reset after flush)

Issues (`https://gitlab.freedesktop.org/mesa/mesa/-/issues/<number>`): #16956, #16935 (with comments), #16161 (with comments and the closing MR), #16970, #16686, #15853, #16460, #16832, #17096.

Phoronix, "Adreno Gen 8 Vulkan Graphics Merged For Mesa 26.0 To Support The Snapdragon X2", 20 Jan 2026: https://www.phoronix.com/news/Mesa-26.0-Adreno-Gen-8-Graphics

## Linux kernel and Samsung's kernel

- "drm/msm: Support for Adreno 830 GPU", Akhil P Oommen (Qualcomm), 9 Aug 2026 by the sender's own clock, 8 Aug 2026 20:23 UTC (the dri-devel archive's date; chain D10.302): https://lwn.net/Articles/1087933 and https://lists.freedesktop.org/archives/dri-devel/2026-August/587659.html
- Samsung SM8750 KGSL, from a public copy of the Galaxy S25+ kernel source (the same tree this repository's heat research used): `vendor/qcom/opensource/graphics-kernel/adreno-gpulist.h`, `adreno.c`, `adreno_gen8.c` at https://github.com/GoRhanHee/android_kernel_samsung_sm8750_pa2q

## GameNative (github.com/utkarshdalal/GameNative)

- Source at `645da3f` (the tag `v1.4.2-prerelease` on 2 Dec 2026; the tag moved to `f674209` on 3 Dec, which contains it):
  - `app/src/main/java/app/gamenative/utils/ContainerUtils.kt` (default driver per GPU);
  - `app/src/main/java/app/gamenative/ui/screen/xserver/XServerScreen.kt` (`TU_DEBUG` handling);
  - `app/src/main/java/com/winlator/container/Container.java` (default variables);
  - `app/src/main/java/com/winlator/core/GPUInformation.java` (8 Elite detection);
  - `app/src/main/res/values/strings.xml` (menu labels);
  - `app/src/main/assets/graphics_driver_download.json`;
  - `app/src/main/cpp/extras/adrenotools-patches/`.
- History: merge `7a79381` "Android 17: no crash at app start or game launch from the linker namespace bypass (#2520)"
- Releases v1.4.1 and v1.4.2-prerelease: https://github.com/utkarshdalal/GameNative/releases
- Pull requests #2379, #2378, #2392 (the Samsung-only UBWC flag hint)

## Turnip builders

- Banners-Turnip: release v27.0.0-20261202 https://github.com/The412Banner/Banners-Turnip/releases/tag/v27.0.0-20261202; release feed (v27.0.0-20261129 to -20261202); release v27.0.0-20261024-r4 (marked "latest" on GitHub)
- StevenMXZ: releases v40 "Turnip v27.0.0-R3", v39 "Turnip Gen8 V39", v27.0.0-R1 "Gen8 V38", v37, gen_8_v30 "Turnip Gen8 V30", v891.14, v891.17 at https://github.com/StevenMXZ/Adreno-Tools-Drivers/releases; patch tree https://github.com/StevenMXZ/Adreno-Tools-Drivers/tree/A8xx/patches; https://github.com/StevenMXZ/Adreno-Tools-Drivers/blob/A8xx/CREDITS.md
- DroidDeck: README https://github.com/Droid-Deck/Drivers; release DD-Turnip v1.1.0 (2 Dec 2026)
- WinNative: README https://github.com/WinNative-Emu/Drivers and releases (WN-Turnip 1.19, 30 Sep 2026)
- faux123: release v1.2.10 https://github.com/faux123/turnip-faux123-driver/releases/tag/v1.2.10, and v1.2.3 to v1.2.9 in the feed
- Swap2-Turnip: release v0.1.1 https://github.com/mamcjr/Swap2-Turnip/releases/tag/v0.1.1
- airidosas252: https://github.com/airidosas252/turnip-patches
- whitebelyash: https://github.com/whitebelyash/AdrenoToolsDrivers, https://github.com/whitebelyash/mesa-tu8 (its description), https://github.com/whitebelyash/mesa-unified/tree/turnip/gen8; older releases v20 and v21 through newreleases.io
- MrPurple666: https://github.com/MrPurple666/purple-turnip/releases; issue #31 (search result only)
- lfdevs: https://github.com/lfdevs/mesa-for-android-container and release mesa-27.0.0-devel-20261129

## FauxVkDB (fauxvkdb.canonspike.com)

- Adreno 830 page, with its "stock vs custom" speed comparisons: https://fauxvkdb.canonspike.com/gpu/5143-44050001
- Driver pages for Samsung's 2026-06-22 and 2026-03-26 builds, Qualcomm 891.14, Turnip Gen8 V29, V32, V39 and V39 Patched, WN-Turnip 1.19-p, turnip_faux123 v1.2.10, Turnip v27.0.0-R3 and Banners 2026-10-12 A8xx, with their JSON exports (`/api/export/5143-44050001/<driver>.json`). The extension lists are in [data/a830-vulkan-extensions-by-driver.tsv](data/a830-vulkan-extensions-by-driver.tsv)

## Other pages

- XDA, "[MAGISK][SM-S938B][EXPERIMENTAL] Turnip A8xx Global Vulkan Driver for Galaxy S25 Ultra – Mesa 26.3.0", Aug–Sep 2026: https://xdaforums.com/t/magisk-sm-s938b-experimental-turnip-a8xx-global-vulkan-driver-for-galaxy-s25-ultra-mesa-26-3-0.4799475
- One UI 8 and bootloader unlocking, July 2025:
  - https://www.androidauthority.com/samsung-bootloader-unlocking-disabled-on-all-phones-3581366/
  - https://9to5google.com/2025/07/26/samsung-galaxy-one-ui-8-bootloader-unlock/
  - https://www.sammobile.com/news/say-goodbye-to-your-custom-roms-as-one-ui-8-kills-bootloader-unlock/
- Held Games, "Turnip and Mali GPU Drivers for Android Handhelds (2026)", Nov 2026: https://heldgames.com/guides/turnip-drivers-guide
- Junub Games, "How to Install Turnip Drivers on the Retroid Pocket 6", Sep 2026: https://junubgames.com/retroid-pocket-6-turnip-drivers/
- Overclocked Gamma, "Turnip vs Qualcomm GPU Drivers for Android Handhelds" (search result only): https://overclocked-gamma.vercel.app/guides/gpu-drivers-turnip
- Banana Native issue #34 (search result only): https://git.eden-emu.dev/moceure/BananaNative/issues/34

## This repository

- `kit/wine/results/2026-12-02-d3d12-probe-1.txt` and `kit/wine/ENHANCED.md` (the probe on Turnip Gen8 V30)
- `research/fps/notes/ocarina-adreno830-driver-mesh.md` (Ocarina driver measurements, Banana Native's driver picker, Qualcomm builds)
- `research/fps/notes/cross-android17-platform.md` (libadrenotools on Android 17)
- `research/objects/03-settings-profile.md`, `research/03-running-recompiled-ports-and-open-questions.md`
- `kit/manifests/gtav-legacy.json`, `nfl-street-reborn.json`, `soh-oot-n64.json`, `templates/gamecube-dolphin.json`, `kit/watch/projects.json`
