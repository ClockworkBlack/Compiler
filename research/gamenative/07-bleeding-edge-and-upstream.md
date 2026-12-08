# 07. What is about to land

> *Corrected 3 Dec 2026:* 7 statements below were overturned by later work; each is marked where it stands.

GameNative's unmerged branches, its roadmap, the upstream projects it builds on, the driver scene and Qualcomm, as of 2 December 2026. Labels as in the [README](README.md#how-sure-is-this).

## The answer first

- **Next in GameNative** (branches, not in any build): a faster anti-cheat mode (2 Dec), an **Xbox store** with Game Pass catalogue and Xbox sign-in (26 Nov), a Power Control GPU floor (19 Nov) **[doc]**. *Corrected 3 Dec 2026 ([05](05-anti-cheat-mode.md), section 3; chain D13.49, D13.50):* the faster anti-cheat mode was merged on 3 Dec as #2555 and is in the moved prerelease tag `f674209` and its APK.
- **Newer upstream than the app:** **DXVK 3.2** (26 Nov) is not in GameNative's list, and it needs Vulkan 1.4 ([03](03-components-for-the-adreno-830.md), section 4). *Corrected 3 Dec 2026 ([DXVK track, 03](../upstream-dxvk/03-vulkan-requirements-and-device-selection.md), section 1):* its code asks for Vulkan 1.3 plus a list of required features, not 1.4. FEX-2611.1, vkd3d-proton 3.1 and Proton 11.0-3 are already in **[doc]**.
- **Drivers:** community A8xx Turnip builds come out weekly or daily; the newest seen are StevenMXZ `v40` (23 Nov) and Banners-Turnip `v27.0.0-20261202` (2 Dec) **[doc]**.
- **Qualcomm** is reported to be making its own drivers for PC games on Android, shown on a next-generation chip; nothing says the Fold 7's Adreno 830 will get them **[report]**.

## 1. GameNative branches in flight

Read from GameNative's repository on 2 December 2026 **[doc]**. None is merged. *Corrected 3 Dec 2026 (chain D13.49):* `hybrid-in-process-sync` was merged on 3 Dec, as #2555 (its row).

| Branch | Last commit | What it does | For a Fold 7 |
|---|---|---|---|
| `hybrid-in-process-sync` | 2 Dec | Keeps Wine's in-process sync on in the anti-cheat mode when the x86-64 Wine can join the server's shared region | Would remove part of that mode's slowdown ([05](05-anti-cheat-mode.md)). *Corrected 3 Dec 2026 ([05](05-anti-cheat-mode.md), section 3; chain D17.24, D16.46):* merged on 3 Dec as #2555 and in the prerelease's APKs, the standard one and a Quest build, both built from `f674209` (*corrected again 3 Dec 2026*, chain D16.46: this said "the prerelease's only APK"): there the mode keeps userspace ntsync on, with esync and fsync off. What that saves is unmeasured |
| `dotnet-framework-install-step` | 2 Dec | After the new .NET Framework step (#2551), sets WPF games to software rendering | Fewer launchers and tools that fail to draw |
| `xbox-store` | 26 Nov | Xbox store on the shared store adapter: Xbox Live and Microsoft sign-in, owned games, a Game Pass catalogue, package installs, a launch runtime | PC Game Pass and Microsoft Store PC games; when and how it ships is not stated |
| `power-control-gpu-floor` | 19 Nov | Keeps Power Control's GPU floor at or above the device's own floor | Power Control on Samsung goes through Samsung's SDK levels, so this may not apply **[inferred]** |

A branch named `proton-12-default` is not Proton 12: its commits set Proton 11.0-2 rebuild 12 and FEX 2611-gn-7 as defaults (17 Nov), work that is already merged **[doc]**.

## 2. GameNative's roadmap

From `ROADMAP.md` (paraphrased) **[doc]**:

- **Now:** Android 35 support and a Google Play launch; launchers (Rockstar, EA and others); online multiplayer; reliable Steam cloud saves; downloads, DLC and cloud saves for Epic, GOG and Amazon, and Epic's EOS DRM; Steam Input fixes; playable touch controls and local multiplayer; keyboards, mice and other devices; fast external storage; more games working without tweaks; device support across chips and form factors.
- **Later:** performance and heat in long sessions; indie games; contributions to Proton, Wine, FEX, Box64, DXVK and VKD3D; hardware partnerships with handheld, phone and tablet makers; "a full replacement for Steam Deck-like devices".

Nothing on it names foldables or Samsung **[doc]**.

## 3. Upstream projects

| Project | Newest upstream | In GameNative's list? | Note |
|---|---|---|---|
| Proton (Valve) | **11.0-3**, 24 Nov 2026 | Yes: proton-11.0-3 (GameNative builds tagged 26 Nov–1 Dec) | Valve's changelog for 11.0-3 includes "Updated FEX to 2610" (GamingOnLinux) **[doc]** |
| Proton 12 | Not released | — | GamingOnLinux expects it after Wine 12, next year **[report]** |
| FEX | **FEX-2611.1**, 11 Nov 2026 | Yes, as the base of 2611-gn-13 | GameNative's series adds code-map recording ([03](03-components-for-the-adreno-830.md), section 3) |
| DXVK | **3.2**, 26 Nov 2026 | **No** (3.1.1 is the newest) | 3.0 and later need Vulkan 1.4; 3.2 adds present-timing pacing ([report 08](../08-claude-build-plan-fold7-runtime-layer.md)) **[doc]**. *Corrected 3 Dec 2026 ([DXVK track, 03](../upstream-dxvk/03-vulkan-requirements-and-device-selection.md), section 1):* their code gate is Vulkan 1.3 plus required features |
| vkd3d-proton | **3.1** (tag commit 27 Oct 2026) | Yes, with one extra fix (3.1-gn1) | The owner's probe passed on it **[F7]**. *Corrected 3 Dec 2026 ([kit/wine/ENHANCED.md](../../kit/wine/ENHANCED.md)):* on the set-up as recorded; the probe's file does not record the VKD3D version |
| Box64 | tags up to `v0.4.5-1` | 0.4.4 | Matters only for x86-64 Wine builds and old 32-bit games |
| Mesa (Turnip) | main is 27.0.0-devel | Through community builds | Adreno 830 has been in upstream Mesa since 26.1.0; community A8xx builds still carry extra fixes (main [README](../../README.md#corrections-log)) |

Third-party Proton builds for Android also exist: The412Banner's "bionic layers v19" (29 Nov) packs Proton 11.0-3 and 11.0-2 with the DroidDeck-Proton 11.0-14.1 fixes, GE-Proton 11.0-14 and DroidDeck-Proton 11.0-14.1 for ARM64EC and x86-64, tested by their author on another device **[report]**. They install through **Import .wcp Package**; none has a Fold 7 result **[lead]**.

## 4. Drivers for the Adreno 830

| Source | Newest seen | Note |
|---|---|---|
| GameNative's list | Turnip Gen8 V38 (4 Nov), qcom-800.64 | [03](03-components-for-the-adreno-830.md), section 1 |
| StevenMXZ Adreno-Tools-Drivers | `v40` (23 Nov): one package for A6xx, A7xx and A8xx from Mesa main; `v886.6` and `v891.17` (24 Nov): Qualcomm driver packages for A7xx and A8xx, tagged at the repository's commit "restore Gen8 profiles and disable A8xx concurrent binning", which no Turnip release carries yet (corrected 5 Dec 2026) | Its A8xx patch set emulates mesh shaders with compute shaders **[doc]** |
| Banners-Turnip | `v27.0.0-20261202` (2 Dec), several builds a day | Automated, "not guaranteed stable" (its own notes) **[report]** |
| whitebelyash freedreno_turnip-CI | `tu_v32` | The A8xx "gen8" stack that the community builds are based on **[report]** |
| Other apps | Qualcomm 800.72 in WinNative's notes | Not in GameNative's list **[report]** |

The repository's rule for drivers stands: one change at a time, from a cool start ([FPS report 07](../fps/07-proving-a-30-fps-floor.md)).

## 5. Qualcomm's own plans

In September 2026 the YouTuber Geekerwan said a contact at Qualcomm told him Qualcomm is building its own GPU drivers for PC game emulation on Android, with DirectX 12 support; Cyberpunk 2077 and Black Myth: Wukong ran in DirectX 12 mode on an engineering phone with a Snapdragon 8 Elite (Extreme) Gen 6 (Digital Trends, 23 Sep 2026; Android Authority) **[report]**. Neither article quotes Qualcomm, gives a date, or says whether existing chips such as the Fold 7's will get the drivers through an update **[report]**. Treat it as a lead, not a plan.

GameNative's creator, in May 2026: the drivers for 8 Elite chips are "maturing quickly but aren't fully there yet" (Android Authority interview) **[report]**.

## 6. Android 17 and One UI 9

- GameNative 1.4.2 carries the fix for the Android 17 crash when a custom driver loads (#2520) ([01](01-builds-and-versions.md), section 3) **[doc]**. Its own text says Android 17 itself was not tested (the FPS notes, claim 02) **[doc]**.
- The owner's phone is on Android 16; [STATE.md](../STATE.md) says not to update until a cool-start baseline exists. If an update happens anyway, be on GameNative 1.4.2 or later first **[inferred]**.
