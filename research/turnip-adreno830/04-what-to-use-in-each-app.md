# 04 What to use in each app on the Fold 7

For the owner's apps on the SM-F966U1, with the menu paths as the apps name them. GameNative's labels come from its `strings.xml` on `master` (2 Dec 2026). Banana Native's and Dolphin's come from this repository's earlier notes and the guides named. Nothing here changes a decision in [STATE](../STATE.md). Turnip stays a test arm until a run on the phone says otherwise.

## In short

| App and game | Driver now | Turnip's role | Why |
|---|---|---|---|
| GameNative, GTA V Legacy and Enhanced | **Wrapper + Turnip Gen8 V30** (GameNative's default) | One A/B against a current build, once the game runs | V30 passed the DirectX 12 probe **[F7]** but misses six months of A830 and KGSL fixes ([03](03-community-builds.md)) |
| Banana Native, Ocarina (Switch 2) | **System** (Qualcomm) | Test arm only | The best Turnip measured on this chip is about 20% slower at Kokiri **[8E]**. *Corrected 3 Dec 2026 (section 2 below):* measured on an AYN Odin 3, a fan-cooled handheld, not a Fold 7 **[8E: AYN Odin 3]** |
| Dolphin, NFL Street Reborn | **System**, Vulkan backend | Only to clear a glitch. *Corrected 3 Dec 2026 (chain C12.2, C19.3, O19.2):* also the last arm of NFL Street's driver A/B; keep Turnip only if it clears a glitch or clearly wins | Same advice in this kit's Dolphin template and in a 2026 handheld guide **[other]** |
| Ship of Harkinian | The app's default | None | No driver choice is documented |
| Termux / Linux builds | lfdevs or Termux Mesa | The only driver there | Not adrenotools: a system Mesa inside the container |

## 1. GameNative (GTA V)

### What runs now

- For an "Adreno 83x" GameNative sets the container to **Graphics Driver: Wrapper** and **Graphics Driver Version: Turnip Gen8 V30**. It also sets DXVK `2.4.1-gplasync`, VKD3D `2.14.1` and Proton `proton-11.0-2-arm64ec-13` (`ContainerUtils.kt`) **[doc]**. This repository's GTA V Enhanced plan changes VKD3D to 3.1 ([ENHANCED](../../kit/wine/ENHANCED.md)).
- Container default variables include `TU_DEBUG=noconform`, which does nothing on any current Turnip ([02](02-the-fold-7-as-a-turnip-target.md#34-two-gamenative-switches-that-do-less-or-more-than-they-say)). Because V30's name contains "gen8", GameNative also adds `nolrz` at launch **[doc]**.
- Keep this as the baseline for the first Enhanced start. It is the stack that passed the probe **[F7]**.

### How to try another Turnip

1. Download the driver zip on the phone. Do not unzip it.
2. GameNative: **Settings › Emulation › Driver Manager** ("Install or remove custom graphics driver packages") › **Import ZIP from device**, and pick the zip.
3. Open the game's **Edit container** › **Graphics** tab. Leave **Graphics Driver** on **Wrapper**, and set **Graphics Driver Version** to the imported driver.
4. **Edit container** › **Environment** tab › **Environment Variables**: if the new driver's name has no "gen8" in it, add `nolrz` to `TU_DEBUG`, for example `TU_DEBUG=noconform,nolrz`. The first comparison then changes only the driver, not LRZ. *Corrected 3 Dec 2026 (GameNative's `EnvironmentTab.kt` and `SettingsEnvVars.kt` at v1.4.1, `14c5905`):* the tab has no "Environment Variables" heading: in the game's menu › **Edit container** › **Environment**, tap the `TU_DEBUG` row and tick `nolrz`.
5. Play, write down the driver name the game or the probe reports, and switch back the same way.

Which driver to import, in order: a **Banners-Turnip "Banners-AIO"** zip dated 24 November or later, then **StevenMXZ "Turnip v27.0.0-R3"** ([03](03-community-builds.md#6-which-build-to-try-for-what)). The full A/B, with its stop rules, is in [06](06-test-plan.md).

### Switches worth knowing in GameNative

| Switch (in `TU_DEBUG` unless named) | What it does in Turnip's code | When to use it on the Fold 7 |
|---|---|---|
| `sysmem` | Renders without GMEM tiling, straight to memory | First thing to try when an A830 game glitches (Banners' tip). It moves more data, so expect more power and heat **[inferred]** |
| `gmem` | Forces tiled rendering | Testing only |
| `nolrz` / `nolrzfc` | Turns off the early depth buffer, or only its fast clear | Already on with "gen8" drivers. Try removing it on a current driver, since the A8xx LRZ fixes landed in November |
| `nocb` | Concurrent binning off | Already forced in whitebelyash-based A8xx builds. *Corrected 3 Dec 2026 (chain D12.19, D12.26, D12.59, D17.39, D17.40; [STATE](../STATE.md), "The GPU and its drivers"; the [Adreno 830 report](../adreno-830/README.md), section 10.2; GameNative's `XServerScreen.kt`, `EnvVarInfo.kt`, `SettingsEnvVars.kt` and `BestConfigService.kt` at v1.4.1, `14c5905`):* not in V30, GameNative's default, though V30 comes from whitebelyash's `mesa-tu8` fork: the forced `nocb` is in his gen8 patch stack, which Banners' A8xx zip carries, and most likely GameNative's Turnip Gen8 V38. A new container's `TU_DEBUG` is `noconform`, and at launch GameNative appends `nolrz` for any driver whose name has "gen8". V30 turns concurrent binning off for `TU_DEBUG=nocb`, a running query, its per-pass timing check, or "LRZ fast clear disabled" while an LRZ view exists, and under `nolrz` none exists (read at `d185f62a24` on 3 Dec). So binning stays on; but with DXVK and vkd3d V30 prefers direct (sysmem) passes, which have it patched out, so in GTA V few passes most likely bin **[inferred]**. GameNative's Environment tab cannot add `nocb`: its `TU_DEBUG` row is a list of 26 ticks without it, and ticking one drops any value not on the list (the same at `f674209`). The game's menu › **Export config**, `nocb` added to `TU_DEBUG` in that file, then **Import config** should carry it, since the import keeps the variables as written **[inferred]**, untested |
| `noubwc` | No framebuffer compression | Debugging corruption only; costs bandwidth |
| `flushall`, `syncdraw` | Flush or wait after every command or draw | Debugging hangs only; very slow |
| `deck_emu` | Pretends to be a Steam Deck GPU | Community builds only, for a game that refuses to start on Qualcomm |
| `noconform` | Nothing: removed in Mesa 26.3 | Leave it; it is harmless |
| `TU_AUTOTUNE_ALGO=prefer_sysmem` or `prefer_gmem` | Biases the automatic choice between tiled and direct rendering | Mesa's docs prefer this to a hard `sysmem` or `gmem` "when done for performance reasons". Current Mesa `main` builds only **[doc]** |
| `FD_DEV_FEATURES=enable_tp_ubwc_flag_hint=1` | Sets a texture-unit bit on Adreno 740-era chips | Does nothing on the A830 with Mesa's profile ([02](02-the-fold-7-as-a-turnip-target.md#33-the-one-ui-ubwc-flag-hint-is-an-adreno-740-switch)) |

### DXVK and VKD3D on Turnip

- GameNative pins DXVK 2.4.1 for the 8 Elite **[doc]**. A community guide (overclocked-gamma, undated) reports that "some Turnip builds lose speed with DXVK newer than 2.4.1" **[report]**. StevenMXZ linked better DXVK 2.5+ speed to a KGSL sync rework that is still a draft (Mesa !39751) **[doc]**. Whether the October KGSL fixes remove the gap is untested **[lead]**. Keep 2.4.1 unless a test says otherwise.
- vkd3d-proton gets two automatic Turnip settings (`tu_enable_softfloat32`, `tu_dont_reserve_descriptor_set`) and, since 19 November, every descriptor set **[doc]**. Turnip has no game entry for GTA V **[doc]**.

## 2. Banana Native (Ocarina of Time, Switch 2)

- **Keep the system driver.** That is the decision in [STATE](../STATE.md), and it still stands:
  - On an AYN Odin 3, Turnip v27.0.0-R3 needed 46 ms of GPU time at Kokiri against about 38 ms on Qualcomm's system driver **[8E]**.
  - In Hyrule Field on a POCO F7 Ultra, Qualcomm 891.14 ran 25.6 fps and Turnip Gen8 V39 ran 22.5 **[8E]**.
  - Both are in [fps notes](../fps/notes/ocarina-adreno830-driver-mesh.md).
- **Where the setting is:** the game page's **Performance** tab › **GPU driver**: **System**, or tap **Recommended**. Banana Native's own docs also list **Settings › GPU driver** and **Game settings › Performance › Speed › GPU driver** ([objects 03](../objects/03-settings-profile.md)) **[doc]**. *Corrected 3 Dec 2026 (Banana Native v0.3.54 (41b24b42ee, public mirror github.com/Kaoz625/BananaNative), `android/app/src/main/java/dev/nxnative/android/GameSettings.java` lines 45–48, 353, 427 and 1031–1046 and `MainActivity.java` lines 893–894, read 3 Dec 2026; chain D3.22, D18.12, D18.18):* for one game, tap its tile (the app calls that page Game settings) › **Performance** › **Speed** › **GPU driver**: **Recommended (System)** or **System (the phone's own driver)**; the **Recommended** card at the top of the same tab sets it too. The main screen's **Settings › System › GPU driver** installs drivers and picks for all games, but a game's own pick and the recommended driver come first, so it does not move Ocarina on this phone: there the recommendation is the system driver, as driver 0x80320027 passes its 0x80320000 gate.
- **If you test Turnip anyway**, use R3, the build Banana Native measured on an A830, with default settings. Expect:
  - **a new pipeline cache** on the first start;
  - **slower warm-up:** Turnip compiles one background pipeline at a time, against up to four on Qualcomm's driver **[doc]**;
  - **Turnip's own faults:** on V39, a white screen for about 40 s after loading and green glow during warm-up **[8E]**.
- **Check the log** for `did not take` and for driver ID 18 ([02](02-the-fold-7-as-a-turnip-target.md#7-how-to-tell-which-driver-really-ran)).
- **What Turnip would fix:** Qualcomm-only faults such as vanishing cave walls. It has "no visible effect on Turnip", because Turnip does not have that occlusion-count fault ([objects 03](../objects/03-settings-profile.md)) **[doc]**.

## 3. Dolphin (NFL Street Reborn)

- **Video backend Vulkan, GPU driver System**, as in this kit's `gamecube-dolphin` template and `nfl-street-reborn.json` (its `driver` A/B: system against "Turnip A8xx"). *Corrected 3 Dec 2026 ([nfl-street-reborn.json](../../kit/manifests/nfl-street-reborn.json) and the template as changed that day; chain S19.3, C12.6):* the kit's Turnip arm is now "current Turnip": a Banners-AIO of Mesa main dated 24 Nov 2026 or later, or StevenMXZ's R3, run as the last A/B, and not Banners' zip named "A8xx".
- **Dolphin's driver slot** is under Graphics settings › **GPU Driver**, and it only acts on the Vulkan backend (heldgames.com, junubgames.com) **[doc]**.
- **What a tester found:** on a Retroid Pocket 6, Turnip with Dolphin's Vulkan backend "sometimes caused more glitches than it fixed" **[other]**.
- **If a GameCube effect is wrong only on the system driver:** try Banners-AIO or R3, one game at a time **[inferred]**.

## 4. Ship of Harkinian

The manifest says "Renderer and resolution: the app's defaults first". No custom-driver picker is documented for it in this repository or in the sources read. Nothing to change **[inferred]**.

## 5. Termux and Linux builds (report 03's Linux path)

- **Driver package:** use lfdevs' **mesa-for-android-container 27.0.0-devel-20261129**, or the matching Termux packages. They support the A830 for OpenGL, OpenGL ES and Vulkan. "For Adreno 7XX and 8XX GPUs, installing the unpatched Turnip driver should no longer be necessary" **[doc]**.
- **Start apps with** `MESA_LOADER_DRIVER_OVERRIDE=kgsl`.
- **Frame pacing:** since the 25 October builds, a present-wait fence is on by default for X11 to stop tearing. `MESA_DRI3_DISABLE_PRESENT_WAIT_FENCE=1` trades that for speed **[doc]**.
- **Earlier artefacts:** report 03 recorded severe Vulkan artefacts on an A830 under Termux-X11 in November. The 29 November build adds "tu/kgsl, wsi/x11: wait for rendering before presenting in every mode". That is the kind of fix those flashes need, but nobody has confirmed it on an A830 yet **[lead]**.
- **Reference point:** a REDMI K80 Pro (A830) in PRoot scored glmark2 2,211 and vkmark 1,153 **[8E]**.

## 6. Other apps, for reference

- **Eden** (Switch) and other emulators with a "GPU driver manager" accept the same adrenotools zips. Eden's loader needs KGSL, which the Fold 7 has **[doc]**.
- **Winlator** forks ship their own Turnip. Nothing in this repository uses them.
- **System-wide Turnip** (Magisk) is not possible on the Fold 7 ([02](02-the-fold-7-as-a-turnip-target.md#2-how-turnip-gets-onto-the-phone-without-root)).
