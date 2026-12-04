# Sources

Everything was read on 2 December 2026 unless a date says otherwise. "Read in source" means GameNative's repository at commit `645da3f` (the `v1.4.2-prerelease` tag), cloned read-only; older tags were compared with `git show`. *Corrected 3 Dec 2026 (chain D16.46, D16.49):* `645da3f` was the tag's commit on 2 Dec; since 3 Dec the tag points at `f674209`, five commits later, which were read on 3 Dec.

## Checked by running something

- **Our patches against 1.4.2:** `kit/gamenative/patches/0001`–`0004` applied with plain `git am` (and again with `--3way`) to a branch at `645da3f`: all four apply. Not compiled, no APK built. *Corrected 3 Dec 2026 (chain D16.35):* there are five patches since 3 Dec; all five apply with plain `git am`, in order, at `645da3f` and at `f674209` (3 Dec; not compiled).
- **Defaults per release:** `ContainerUtils.kt` and `DefaultVersion.java` compared at `44e92bc` (v1.4.0), `14c5905` (v1.4.1) and `645da3f`.
- **What 1.4.2 adds:** `git log v1.4.1..v1.4.2-prerelease` (42 commits) and `git log c1dc119..645da3f` (11 commits after our F7 build's base). *Corrected 3 Dec 2026 (chain D16.46, D16.49):* the tag first pointed at `0c0650e`, then at `645da3f` on 2 Dec, and since 3 Dec at `f674209`: 47 commits after v1.4.1 and 16 after `c1dc119`. The release and its APKs date from 3 Dec.
- **GameNative's nightly worklist:** `data/worklist.json` of GameNative/gamenative-compat, sync of 1 Dec 2026, counted by verdict.

## Releases and builds

- GameNative repository: <https://github.com/utkarshdalal/GameNative>. Tags: `v1.3.0` (`0be4545`, 14 Oct 2026), `v1.4.0-prerelease` (`a66f7d8`, 22 Oct), `v1.4.0` (`44e92bc`, 5 Nov), `v1.4.1-prerelease` (`4e8fadf`, 19 Nov), `v1.4.1` (`14c5905`, 25 Nov), `v1.4.2-prerelease` (`645da3f`, 2 Dec; *corrected 3 Dec 2026*, chain D16.46, D16.49: first `0c0650e`, then `645da3f` on 2 Dec, since 3 Dec `f674209`; the release and its two APKs, the standard one and a Quest build, date from 3 Dec).
- Build flavours and release workflows: `app/build.gradle.kts`, `.github/workflows/tagged-release.yml`, `.github/workflows/app-release-signed.yml`.
- `ROADMAP.md`, `FAQ.md`, `README.md` and `manifest.json` (the component list) at `645da3f`.
- Google Play presence: AppBrain, GameNative developer page, <https://www.appbrain.com/dev/GameNative/> (read 2 Dec 2026).
- Held Games, "GameNative setup guide", 16 Nov 2026: <https://heldgames.com/guides/gamenative-setup-guide>.
- Android Authority, "GameNative just fixed PC gaming on Pixels and Exynos-powered Galaxy phones", 19 Nov 2026 (v1.4.1 preview, Optimize, the $5 membership): <https://androidauthority.com/gamenative-update-pixels-exynos-galaxy-phones-3737053>.
- retrohandhelds.gg on v1.4.0: <https://retrohandhelds.gg/?p=44495>.

## GameNative pull requests cited

All at `https://github.com/utkarshdalal/GameNative/pull/<number>`; merge commit and date in brackets.

| PR | Subject |
|---|---|
| [#2262](https://github.com/utkarshdalal/GameNative/pull/2262) | wrapper-gamenative 20261027, BCn texture cache on by default (`8f375e7`, 6 Nov) |
| [#2325](https://github.com/utkarshdalal/GameNative/pull/2325) | SurfaceFlinger renderer slots (`5267a31`, 2 Nov) |
| [#2327](https://github.com/utkarshdalal/GameNative/pull/2327), [#2336](https://github.com/utkarshdalal/GameNative/pull/2336) | Gamescope cap on the vsync grid; cap below the panel rate (3 Nov) |
| [#2343](https://github.com/utkarshdalal/GameNative/pull/2343) | Turnip Gen8 V38, Turnip v27.0.0-R1, DXVK 3.1.1, vkd3d-proton 3.1 (`7db6dde`, 4 Nov) |
| [#2355](https://github.com/utkarshdalal/GameNative/pull/2355), [#2356](https://github.com/utkarshdalal/GameNative/pull/2356), [#2358](https://github.com/utkarshdalal/GameNative/pull/2358) | Local cloud-save backups; shared shader cache; FEX code caches (6–7 Nov) |
| [#2363](https://github.com/utkarshdalal/GameNative/pull/2363) | Optimize (11 Nov) |
| [#2379](https://github.com/utkarshdalal/GameNative/pull/2379) | Samsung-only UBWC flag hint kept out of other devices' configs (`1913701`, 9 Nov) |
| [#2393](https://github.com/utkarshdalal/GameNative/pull/2393) | Gamescope 20261116.1 (`548c647`, 17 Nov) |
| [#2416](https://github.com/utkarshdalal/GameNative/pull/2416), [#2420](https://github.com/utkarshdalal/GameNative/pull/2420), [#2446](https://github.com/utkarshdalal/GameNative/pull/2446) | Shader pools per game and per DXVK/VKD3D version; incremental replay |
| [#2434](https://github.com/utkarshdalal/GameNative/pull/2434) | Thermal throttling from kernel cooling devices (`55debbb`, 16 Nov) |
| [#2440](https://github.com/utkarshdalal/GameNative/pull/2440) | Export a game's last run metrics (16 Nov) |
| [#2448](https://github.com/utkarshdalal/GameNative/pull/2448) | No shader or FEX code map uploads for custom games (17 Nov) |
| [#2476](https://github.com/utkarshdalal/GameNative/pull/2476) | GNAudio (`c1dc119`, 30 Nov) |
| [#2480](https://github.com/utkarshdalal/GameNative/pull/2480), [#2435](https://github.com/utkarshdalal/GameNative/pull/2435) | Optimize asks the server; applies a server-provided power setting |
| [#2488](https://github.com/utkarshdalal/GameNative/pull/2488) | Proton 11.0-2 rebuild 13 as the default (`44dced0`, 22 Nov) |
| [#2503](https://github.com/utkarshdalal/GameNative/pull/2503) | Adreno 85x defaults to Rutabaga-26.10.10 (`38e7181`, 25 Nov) |
| [#2509](https://github.com/utkarshdalal/GameNative/pull/2509), [#2519](https://github.com/utkarshdalal/GameNative/pull/2519) | EA and Ubisoft stores; Rockstar titles owned on Epic (26 Nov) |
| [#2515](https://github.com/utkarshdalal/GameNative/pull/2515) | Bionic Steam detects Proton 11.0-2 and 11.0-3 by prefix (`7b5faaa`, 28 Nov) |
| [#2518](https://github.com/utkarshdalal/GameNative/pull/2518) | FEX 2611-gn-9 default; existing containers keep theirs (`0fe3d65`, 26 Nov) |
| [#2520](https://github.com/utkarshdalal/GameNative/pull/2520) | Android 17: no crash from the linker namespace bypass (`7a79381`, 27 Nov) |
| [#2527](https://github.com/utkarshdalal/GameNative/pull/2527), [#2542](https://github.com/utkarshdalal/GameNative/pull/2542) | USB drives without a /storage view: install targets (`72b9236`, 30 Nov); Steam downloads finish (`a405db7`, 2 Dec) |
| [#2532](https://github.com/utkarshdalal/GameNative/pull/2532), [#2533](https://github.com/utkarshdalal/GameNative/pull/2533) | "Disable libredirect" removed; faster external loading on the legacy build (29 Nov) |
| [#2537](https://github.com/utkarshdalal/GameNative/pull/2537), [#2538](https://github.com/utkarshdalal/GameNative/pull/2538), [#2540](https://github.com/utkarshdalal/GameNative/pull/2540) | Code-page uploads; FEX maps and caches on every ARM64EC container; program-file list (30 Nov) |
| [#2548](https://github.com/utkarshdalal/GameNative/pull/2548) | x86-64 Wine processes in an ARM64EC container ("Enable anti-cheat"); Proton 11.0-3 (`34f3bdd`, 1 Dec). *Corrected 3 Dec 2026 (`strings.xml` at `f674209`, lines 979, 980 and 989; #2561, `764a26b`):* the APK says "Enable Anti-Cheat", "Enables Anti-Cheat for games that have opted in to Proton (Steam Deck) support" and "Play without Anti-Cheat" |
| [#2549](https://github.com/utkarshdalal/GameNative/pull/2549), [#2550](https://github.com/utkarshdalal/GameNative/pull/2550), [#2552](https://github.com/utkarshdalal/GameNative/pull/2552) | Code maps; FEX 2611-gn-10, -11, -13 (`6eec179`, 2 Dec) |
| [#2551](https://github.com/utkarshdalal/GameNative/pull/2551), [#2547](https://github.com/utkarshdalal/GameNative/pull/2547) | .NET Framework from a game's installer; soft keyboard letters (2 Dec) |
| [#2553](https://github.com/utkarshdalal/GameNative/pull/2553) | Version 1.4.2 prerelease (`645da3f`, 2 Dec) |
| [#2554](https://github.com/utkarshdalal/GameNative/pull/2554), [#2555](https://github.com/utkarshdalal/GameNative/pull/2555), [#2558](https://github.com/utkarshdalal/GameNative/pull/2558), [#2560](https://github.com/utkarshdalal/GameNative/pull/2560), [#2561](https://github.com/utkarshdalal/GameNative/pull/2561) | In-game upscaling through NeuralScale (`3a52835`); the anti-cheat mode keeps in-process sync (`3b608bb`) and always uses userspace ntsync (`5ffc0f4`); a code-map record kind for Mono and .NET games (`f674209`); "Anti-Cheat" capitalised (`764a26b`). All 3 Dec; the tag's commit since then is `f674209`. *Added 3 Dec 2026 (chain D16.49)* |

Unmerged branches read on 2 December: `hybrid-in-process-sync`, `dotnet-framework-install-step`, `xbox-store`, `power-control-gpu-floor`, `proton-12-default`.

## Source files read (GameNative, `645da3f`)

`app/src/main/java/app/gamenative/utils/ContainerUtils.kt`, `com/winlator/core/GPUInformation.java`, `com/winlator/core/DefaultVersion.java`, `com/winlator/container/Container.java`, `app/gamenative/PluviaApp.kt`, `app/gamenative/PrefManager.kt`, `app/gamenative/powercontrol/PowerManager.kt`, `powercontrol/drivers/SamsungPerformanceDriver.kt`, `powercontrol/autotuning/DeviceGate.kt`, `com/winlator/fexcore/FEXCorePresetManager.java`, `com/winlator/xenvironment/components/LinuxFexHybrid.java`, `app/gamenative/launch/AnticheatGate.kt`, `utils/launchdependencies/HybridAcRuntimesDependency.kt`, `utils/SessionReport.kt`, `utils/FexCodeMaps.kt`, `utils/FexCodePages.kt`, `utils/FexCodeCaches.kt`, `utils/BestConfigService.kt`, `utils/StorageUtils.kt`, `ui/screen/xserver/XServerScreen.kt`, `ui/component/QuickMenu.kt`, `ui/component/dialog/GeneralTab.kt`, `GraphicsTab.kt`, `EmulationTab.kt`, `AdvancedTab.kt`, `ui/screen/settings/SettingsGroup*.kt`, `ui/screen/library/appscreen/BaseAppScreen.kt`, `res/values/strings.xml`, `res/values/arrays.xml`, `AndroidManifest.xml`.

## GameNative's other repositories and site

- GameNative/proton-wine releases: <https://github.com/GameNative/proton-wine/releases>; 11.0-3 release pages: <https://github.com/GameNative/proton-wine/releases/tag/proton-11.0-3-20261126>, <https://github.com/GameNative/proton-wine/releases/tag/proton-11.0-3-20261127>. Tags read: `proton-11.0-3-20261126`, `-20261127`, `-20261130`, `-20261201`.
- GameNative/FEX: tags `gn-4` to `gn-13`; commit log to `gn-13` (2 Dec 2026).
- GameNative/gamenative-compat: README, `WORKLIST.md`, `data/worklist.json` (nightly sync of 1 Dec 2026).
- Compatibility search: <https://gamenative.app/compatibility>.
- "Will it run": <https://gamenative.app/will-it-run/> and the Galaxy Z Fold7 page, <https://gamenative.app/will-it-run/samsung-galaxy-z-fold7/> (180 days to 1 Dec 2026).

## Upstream components

- FEX: tag `FEX-2611.1`, 11 Nov 2026, <https://github.com/FEX-Emu/FEX>.
- DXVK: tag `v3.2`, 26 Nov 2026, <https://github.com/doitsujin/dxvk>. Phoronix, "DXVK 3.0 Released…", 25 Jun 2026: <https://phoronix.com/news/DXVK-3.0-Release>. Phoronix, "DXVK 3.1 Released…", 28 Aug 2026: <https://phoronix.com/news/DXVK-3.1-Released>.
- vkd3d-proton: tag `v3.1` (commit of 27 Oct 2026), <https://github.com/HansKristian-Work/vkd3d-proton>.
- Box64: tags `v0.4.4`, `v0.4.5-1`, <https://github.com/ptitSeb/box64>.
- Proton: tag `proton-11.0-3`, <https://github.com/ValveSoftware/Proton>. GamingOnLinux, "Proton 11.0-3 is out now…", 24 Nov 2026: <https://www.gamingonlinux.com/2026/11/proton-11-0-3-is-out-now-bringing-lots-of-fixes-for-windows-games-on-steamos-linux/>. Wikipedia, "Proton (software)": <https://en.wikipedia.org/wiki/Proton_(software)>.
- The412Banner, bionic layers v19, 29 Nov 2026: <https://github.com/The412Banner/proton-wine/releases/tag/build-bionic-layers-20261129-v19>.

## Drivers

- StevenMXZ/Adreno-Tools-Drivers: tags `v39` (commit of 30 Sep 2026), `v40` (23 Nov 2026), `v886.6` and `v891.17` (24 Nov 2026); README at `v40`. <https://github.com/StevenMXZ/Adreno-Tools-Drivers>.
- The412Banner/Banners-Turnip: tags to `v27.0.0-20261202`; releases page <https://github.com/The412Banner/Banners-Turnip/releases>; notes of `v26.3.0-20260809-r3` (A830 and `TU_DEBUG=sysmem`): <https://newreleases.io/project/github/The412Banner/Banners-Turnip/release/v26.3.0-20260809-r3>; `v26.2.0-20260611-r7` (A830 properties upstream): <https://newreleases.io/project/github/The412Banner/Banners-Turnip/release/v26.2.0-20260611-r7>; `v26.3.0-20260916` (the gen8 stack): <https://newreleases.io/project/github/The412Banner/Banners-Turnip/release/v26.3.0-20260916>.
- whitebelyash/freedreno_turnip-CI: tags to `tu_v32`, <https://github.com/whitebelyash/freedreno_turnip-CI>.
- Joey's Retro Handhelds, "Best Custom Drivers for Snapdragon Devices", updated 23 Nov 2026: <https://www.joeysretrohandhelds.com/?p=9344>.
- WinNative releases (Qualcomm 800.72): <https://github.com/WinNative-Emu/WinNative/releases>.
- r/GameNative (mirror; Mr. Purple drivers on 8xx GPUs): <https://r.datuan.dev/r/GameNative>.

## Qualcomm, the developer, the phone

- Digital Trends, "Qualcomm wants your Android phone to become a PC gaming machine", 23 Sep 2026: <https://www.digitaltrends.com/gaming/qualcomm-wants-your-android-phone-to-become-a-pc-gaming-machine/>.
- Android Authority on Qualcomm and PC game emulation: <https://androidauthority.com/qualcomm-pc-game-emulation-support-android-3714423>.
- Android Authority, interview with GameNative's creator, 23 May 2026: <https://www.androidauthority.com/gamenative-interview-kill-handheld-pcs-3664176/>.
- Samsung, "What is the storage of Galaxy Flip 7 & Galaxy Fold 7?" (microSD not supported): <https://www.samsung.com/levant/support/mobile-devices/what-is-the-storage-of-galaxy-flip-7-galaxy-fold-7/>.
- Samsung US spec sheet (12 GB with 256/512 GB; 16 GB with 1 TB): <https://image-us.samsung.com/us/smartphones/galaxy-z-fold7/pdf/Q7_B2B_Spec_Sheet_R3Lc.pdf>.

## This repository

[STATE.md](../STATE.md); [kit/gamenative/README.md](../../kit/gamenative/README.md) and its patches; [kit/wine/README.md](../../kit/wine/README.md); [kit/wine/ENHANCED.md](../../kit/wine/ENHANCED.md); [kit/wine/results/2026-12-02-d3d12-probe-1.txt](../../kit/wine/results/2026-12-02-d3d12-probe-1.txt); [fps/notes/gtav-gamenative-state.md](../fps/notes/gtav-gamenative-state.md); [fps/notes/gap-gtav-enhanced.md](../fps/notes/gap-gtav-enhanced.md); the corrections log in the main [README](../../README.md#corrections-log); reports [01](../01-windows-pc-games-on-galaxy-z-fold-7.md), [02](../02-cutting-edge-fixes-build-vs-use-roadmap.md), [06](../06-switch-2-games-natively-alongside-windows-stack.md) and [08](../08-claude-build-plan-fold7-runtime-layer.md); report 12's [start-cool checklist](../12-fold7-heat-fix/02-start-cool-checklist.md).
