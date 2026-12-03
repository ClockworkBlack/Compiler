# 02. What GameNative sets on a Fold 7 by itself

> *Corrected 3 Dec 2026:* 7 statements below were overturned by later work; each is marked where it stands.

Read in GameNative's source at `645da3f` (1.4.2-prerelease, 2 Dec 2026) and checked against the `v1.4.0` and `v1.4.1` tags. Labels as in the [README](README.md#how-sure-is-this).

## The answer first

A new container on a Fold 7 gets **a bionic container, Proton 11.0-2 ARM64EC (rebuild 13), FEXCore with the Intermediate preset, the "Wrapper" driver with Turnip Gen8 V30, DXVK 2.4.1-gplasync, VKD3D 2.14.1, Gamescope and headless Steam** **[doc]**. Between releases only the rebuilds moved: Proton rebuild 9 in 1.4.0 and 13 in 1.4.1 and 1.4.2; FEX 2610-gn-5 in 1.4.0, 2611-gn-7 in 1.4.1 and 2611-gn-13 in 1.4.2. The driver, DXVK and VKD3D defaults are the same in all three **[doc]**. The owner's DirectX 12 probe on 2 December ran on exactly this driver, Turnip Gen8 V30 **[F7]** ([kit/wine/ENHANCED.md](../../kit/wine/ENHANCED.md)). *Corrected 3 Dec 2026 ([kit/wine/ENHANCED.md](../../kit/wine/ENHANCED.md), device result of 2 December):* that is the set-up as recorded; the probe's file names no driver, and its `TU_DEBUG=noconform,nolrz` proves only a "gen8" driver name (section 6).

A known config, when GameNative has one for a game, replaces these values on the game's first launch (Settings › Emulation › **Auto-apply known config**, on by default) **[doc]**.

## 1. How GameNative recognises the phone

GameNative reads the GPU name and sorts it with text patterns (`GPUInformation.java`) **[doc]**:

| Rule | Matches | Fold 7 ("Adreno (TM) 830") |
|---|---|---|
| `isTurnipCapable` | Adreno 6xx and 7xx | No |
| `isAdrenoA12` | Adreno A12 | No |
| `isAdreno85x` | Adreno 850–859 (Snapdragon 8 Elite Gen 6) | No |
| `isAdreno8EliteGen5` | Adreno 840–859 | No |
| **`isAdreno8Elite`** | **Adreno 830–859** | **Yes** |

The first rule that matches picks the defaults (`ContainerUtils.setContainerDefaults`), so a Fold 7 lands in the "8 Elite" branch **[doc]**.

## 2. The defaults, one by one

| Setting (tab in **Edit container**) | Fold 7 default | Where it comes from |
|---|---|---|
| Container Variant (General) | **Bionic** | All Adreno branches |
| Wine Version (General) | **proton-11.0-2-arm64ec-13** | `DefaultVersion.WINE_VERSION`; rebuild 13 since #2488 (22 Nov) |
| Steam Type (General) | **Headless** | `STEAM_TYPE_HEADLESS` |
| Audio Driver (General) | **PulseAudio** (GNAudio offered in 1.4.2, bionic only) | `DEFAULT_AUDIO_DRIVER` |
| Screen Size (General) | **1280x960** if GameNative started with the phone open; **1280x720** if it started closed | Section 3 |
| Graphics Driver (Graphics) | **Wrapper** | Adreno |
| Graphics Driver Version (Graphics) | **Turnip Gen8 V30** | `WRAPPER_ADRENO_8ELITE` |
| Vulkan Version (Graphics) | **1.3** (the list offers 1.1, 1.2, 1.3) | `DEFAULT_GRAPHICSDRIVERCONFIG`; `arrays.xml`. *Corrected 3 Dec 2026 (chain D17.16; `GraphicsTab.kt` at v1.4.1 `14c5905`, `645da3f` and `f674209`):* a Bionic container shows no Vulkan Version control. Only Glibc containers with Vortek-type drivers (vortek, adreno, sd-8-elite) get one, which offers 1.0 to 1.3 and writes `vkMaxVersion`; the `arrays.xml` list is not used by any screen. The stored `vulkanVersion=1.3` stays, and GameNative adds the system driver's patch number, so the Wrapper reports Vulkan 1.3.284. There is no Sync Every Frame switch in these versions either, although the container stores `syncFrame` |
| Present mode (Graphics) | mailbox | same |
| BCn texture emulation | auto, on the GPU ("compute"), with a cache | same; the cache is on by default since #2262 (6 Nov) |
| DXVK Version (Graphics) | **2.4.1-gplasync**, async on, async cache on | 8 Elite branch |
| VKD3D Version (Graphics) | **2.14.1** (bundled; not in the download list) | 8 Elite branch |
| VKD3D Feature Level (Graphics) | 12_1, with `VKD3D_SHADER_MODEL=6_0` in the environment | `DEFAULT_DXWRAPPERCONFIG`, `DEFAULT_ENV_VARS` |
| Display Server (Graphics) | **Gamescope** (Adreno on Android 10 or newer, bionic only) | `Container.defaultDisplayServer` |
| 64-bit Emulator (Emulation) | **FEXCore** | `DEFAULT_EMULATOR` |
| FEXCore Version (Emulation) | **2611-gn-13** in 1.4.2 (2611-gn-7 in 1.4.1) | `DefaultVersion.FEXCORE` |
| FEXCore Preset (Emulation) | **Intermediate** (TSO on, Multiblock on) | `Container.fexcorePreset` |
| Box64 Preset (Emulation) | Performance (used only when Box64 is chosen) | `Container.box64Preset` |
| Processor Affinity (Advanced) | All cores for 64-bit programs; the upper half for 32-bit | the FPS notes, `gtav-gamenative-state.md` claim 20 |
| Environment | `WRAPPER_MAX_IMAGE_COUNT=0 ZINK_DESCRIPTORS=lazy ZINK_DEBUG=compact MESA_SHADER_CACHE_DISABLE=false MESA_SHADER_CACHE_MAX_SIZE=512MB mesa_glthread=true WINEESYNC=1 MESA_VK_WSI_PRESENT_MODE=mailbox TU_DEBUG=noconform VKD3D_SHADER_MODEL=6_0 PULSE_LATENCY_MSEC=144` | `DEFAULT_ENV_VARS` |

Under Gamescope two of those environment values are removed at launch, because the game's own present mode counts there (#2393) **[doc]**. *Corrected 3 Dec 2026 ([adreno-830](../adreno-830/README.md), section 3.4):* `TU_DEBUG=noconform` is only the stored default. At launch GameNative also adds `nolrz` when the driver version's name contains "gen8" (`XServerScreen.kt`), so with Turnip Gen8 V30 or V38 a game runs with `noconform,nolrz`, as the probe in section 6 shows.

## 3. The screen size depends on how the phone was held

GameNative picks a new container's screen size from the shape of the phone's main display, measured once per app start (`PluviaApp.getDefaultScreenSize`) **[doc]**:

| Shape of the display when GameNative starts | Default |
|---|---|
| Ratio under 1.5 (4:3-like) | 1280x960 |
| 1.5 to 1.7 (16:10-like) | 1280x800 |
| 1.7 or wider | 1280x720 |

The Fold 7's inner screen is 2184×1968, a ratio of 1.11, and its cover screen 2520×1080, a ratio of 2.33 ([report 01](../01-windows-pc-games-on-galaxy-z-fold-7.md), device table) **[vendor]**. So a container made after GameNative was opened on the inner screen should default to **1280x960**, and one made after it was opened folded to **1280x720** **[inferred]**: the code reads the default display's current mode, and which panel that is on a Fold 7 at that moment was not checked on the phone.

Neither is the inner screen's own shape. In 4:3 the picture fills about 1,968 of the 2,184 pixel width; in 16:9 it is letterboxed to about 2,184×1,229 ([report 01](../01-windows-pc-games-on-galaxy-z-fold-7.md)) **[inferred]**. Section "Screen" of [04](04-features-and-settings.md) has the choices.

## 4. Power and heat start switched off

| Setting | Fold 7 default | Why |
|---|---|---|
| **In-Game Power Control** (Quick Menu › Power Control) | Off | The "tested devices" list has only Retroid Pocket 6 and Pocket Nova (`DeviceGate`) |
| **Automatic FPS reduction** | Off | Same list |
| Auto-Tuning, per-cluster tuning, **Game Pinning** | Off | The Samsung driver's default profile sets them off |
| Driver used when switched on | Samsung's Performance SDK, levels 0–4 for CPU, GPU and bus (RAM) | `SamsungPerformanceDriver`; if the SDK does not start, GameNative logs "Samsung Performance SDK not available" and does nothing |

This matches what the FPS research found ([FPS notes](../fps/notes/gtav-gamenative-state.md), claims 16–17) and the corrections log in the main README.

## 5. Samsung-only rules that do not reach the Fold 7

- **The UBWC flag hint** (`FD_DEV_FEATURES=enable_tp_ubwc_flag_hint=1`, a flicker fix) is added automatically only on Samsung phones with an **Adreno 740** (Galaxy S23 family) **[doc]**. A Fold 7 does not get it. A known config shared from a Samsung phone keeps the hint on other Samsung phones, the Fold 7 included, and drops it on other brands (#2379) **[doc]**.
- The driver list has a **"Turnip v26.2.0_R4_OneUI"** build from the Adreno 6xx/7xx line, and StevenMXZ's build scripts keep their One UI UBWC patch in the Adreno 7xx folder **[doc]**. Nothing in GameNative applies either to an Adreno 830 **[doc]**.

If the Fold 7 shows flicker or a torn picture with Turnip, two community tips exist: `TU_DEBUG=sysmem` for "A830 looking glitchy" (Banners-Turnip release notes) and the UBWC hint above **[report]**. Neither has been tried on the owner's phone. *Corrected 3 Dec 2026 ([Turnip track, 02](../turnip-adreno830/02-the-fold-7-as-a-turnip-target.md), section 3.3):* the UBWC hint is no tip for the Fold 7. It sets a register that Mesa's A830 profile does not program (on the A8xx the kernel owns it), so with builds that use that profile it changes nothing. That leaves `TU_DEBUG=sysmem`.

## 6. What was seen on the owner's phone

From the 2 December probe ([kit/wine/results/2026-12-02-d3d12-probe-1.txt](../../kit/wine/results/2026-12-02-d3d12-probe-1.txt)) **[F7]**:
- Driver: Wrapper with Turnip Gen8 V30; the wrapper told the game **Vulkan 1.3.284** (`WRAPPER_VK_VERSION`). *Corrected 3 Dec 2026 ([kit/wine/ENHANCED.md](../../kit/wine/ENHANCED.md)):* the file names no driver. Wrapper with Turnip Gen8 V30 is the set-up as recorded; the `nolrz` below shows only that the container held a "gen8" driver name.
- BCn textures emulated on the GPU with the cache (`WRAPPER_EMULATE_BCN=3`, `WRAPPER_USE_BCN_CACHE=1`).
- `TU_DEBUG=noconform,nolrz`, `VKD3D_SHADER_MODEL=6_0`.
- The present test ran at 60 per second, which suggests the panel ran at 60 Hz with GameNative in front (not yet read). *Corrected 3 Dec 2026 (chain D7.32, D17.26, D16.27):* GameNative's FPS limiter is on at 60 in a new container, and the probe's set-up left it on, so 60 a second fits any panel; the panel's rate with GameNative in front is unread.

The Vulkan 1.3 figure matters for DXVK 3.x ([03](03-components-for-the-adreno-830.md), section 4). *Corrected 3 Dec 2026 ([DXVK track, 03](../upstream-dxvk/03-vulkan-requirements-and-device-selection.md), section 1):* it does not block DXVK 3.x. DXVK's code asks for Vulkan 1.3 plus a list of required features, so 1.3.284 passes the version check.
