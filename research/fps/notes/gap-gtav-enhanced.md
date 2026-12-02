# GTA V Enhanced (DX12, Steam app 3240220) on Snapdragon 8 Elite Android phones: does it start, in which container, at what frame rate

Researcher angle: gap-fill for the GTA V track. Read date for every source: 2 December 2026.
Nothing here was measured by me. No source measures GTA V Enhanced in gameplay on any Adreno 830 device.
Reader caveat: GitHub pull-request and discussion bodies were read through a summarising fetch tool; quotes from them are marked (S) and were checked with a second pass where they are decisive. Wiki pages, the vkd3d-proton commit, gamenative.app, GamingOnLinux, gamegpu and PCGamingWiki were read as page text.

## Summary

1. The blocker the FEX wiki describes has an upstream fix. vkd3d-proton PR #3217 ("Support hybrid_patchable on the command queue vtable", by the FEX developer who wrote the wiki page) was merged on 19 Aug 2026 and is in tag v3.1 (28 Oct 2026). Its commit message ends: "with this change, GTA5E is able to get in-game on ARM hosts." The wiki page was last edited on 18 May 2026 and is stale.
2. That blocker only exists when the D3D12 code itself is compiled as ARM64EC. GameNative's DXVK and VKD3D packages are x64 builds that run under FEX inside the ARM64EC container, so the stock GameNative container is not the configuration the wiki calls broken (inferred from the commit and from PR #2343).
3. GameNative offers "VKD3D 3.1" (v3.1 plus one upstream commit, added 4 Nov 2026) but still defaults to 2.14.1, a January 2025 release that is older than the game (4 Mar 2025).
4. GameNative's author has never run Enhanced with the Rockstar stand-in: PR #2491 (23 Nov 2026, in v1.4.1) lists "GTA V Enhanced and Red Dead Redemption: wired but never run." (S). All his GTA V results are Legacy on an AYN Odin 3.
5. The only first-hand GameNative report found is a failure: discussion #2253 (25 Oct 2026, Retroid Pocket 6, 1.4.0-prerelease, Headless Steam): after the Rockstar login, a black screen and "Please run GTA using Rockstar Games Launcher." No reply.
6. The repository shows that Steam lists no CD key entry for Enhanced, so the Steam link alone should activate it. No Enhanced launch on the Fold 7 is recorded. "The owner can start Enhanced" is an expectation, not an observation.
7. The 108 fps Fold 7 median is not a gameplay rate. In source, the frame counter on the X11 path follows the topmost application window (any mapped, renderable one qualifies, not only the game's), nothing excludes loading or menu time, and under Gamescope (the Adreno default) frame-generated frames are counted. The same database shows Enhanced "playable" at 42-69 fps medians on Mali-G57, Mali-G610 and Adreno 619 phones.
8. Fully emulated options exist but are worse first choices: an x86-64 Proton under Box64 (failed at the Rockstar service for an Epic Legacy copy on GameNative 1.3.0) and the master-only x86-64-process switch (PR #2548, 1 Dec 2026, tested on one Odin 3 with no game named, no fps, NTSYNC off).
9. On Linux x86 the game works in story mode (ProtonDB gold, 421 reports; a Nov 2026 user finished the story). Valve rates it Unsupported on Steam Deck, SteamOS, Steam Machine and Steam Frame for the anti-cheat configuration. Story mode there starts with `SteamDeck=1 %command%`, which makes the game drop BattlEye.
10. Expectation for a 30 fps floor on a bare Fold 7: unknown and probably poor. Enhanced costs more CPU than Legacy (8-9 W against 3 W on a Steam Deck at 40 fps) and Legacy under translation is already CPU-bound. First test: stock ARM64EC container, VKD3D 3.1, `-nobattleye`, all frame generation off. Stop at the first launcher-stage failure that has no user-side fix, or if the cold uncapped city rate is under about 43 fps, and go back to the Legacy activation.

## Claims

Grades: measured-fold7, measured-same-soc, measured-other-device, read-in-source-or-docs, vendor-statement, community-report, inferred, unverified-lead.

| id | statement | value | grade | source | source date | device / conditions |
|---|---|---|---|---|---|---|
| gtav-enhanced-01 | The FEX wiki page for GTA V Enhanced was created on 21 Mar 2026 and last edited on 18 May 2026; that last edit added the section "Needs __attribute__((hybrid_patchable)) d3d12 functions". The infobox parameter `testedos_nw = x86 WINE-Proton` (red mark) was added on 30 Mar 2026. The one test entry is FEX-2603-93, "Crashes before the launcher". | last edit 18 May 2026; 4 revisions | read-in-source-or-docs | https://wiki.fex-emu.com/index.php?title=Grand_Theft_Auto_V_Enhanced&action=history | 2026-05-18 | Test entry: AmpereOne-A192-32x with Radeon RX 9070, Linux, not Android |
| gtav-enhanced-02 | vkd3d-proton PR #3217 "Support hybrid_patchable on the command queue vtable" (author Ryan Houdek / Sonicadvance1, opened 16 Aug 2026) was merged on 19 Aug 2026 as commit 20c0ab2. Commit message: "with this change, GTA5E is able to get in-game on ARM hosts." | merged 19 Aug 2026 | read-in-source-or-docs | https://github.com/HansKristian-Work/vkd3d-proton/commit/6b6a170196edecd923d04c368195da60b870e7af.patch ; https://github.com/HansKristian-Work/vkd3d-proton/pull/3217 | 2026-08-16 to 2026-08-19 | Author's own test; host, GPU, driver and frame rate not stated |
| gtav-enhanced-03 | The fix is in vkd3d-proton tag v3.1 and on master, and in no earlier tag. v3.1 is dated 28 Oct; v3.0.1 is 06 May; v2.14.1 is 10 Jan (the releases page shows no years; 2026, 2026 and 2025 follow from the merge date and the order). | first release with the fix: v3.1 | read-in-source-or-docs | https://github.com/HansKristian-Work/vkd3d-proton/branch_commits/20c0ab2 ; https://github.com/HansKristian-Work/vkd3d-proton/releases | 2026-10-28 | Years inferred |
| gtav-enhanced-04 | The failure needs ARM64EC-compiled D3D12 code: "When these vtable entries are compiled for ARM64ec/ARM64X then the x86 game ends up modifying ARM64 code with x86 instructions". The patch adds the attribute only under `#ifdef __arm64ec__`; other builds are unchanged. It covers only the ID3D12CommandQueue vtable ("the only vtable that GTA5E needs"). | ARM64EC builds only | read-in-source-or-docs | https://github.com/HansKristian-Work/vkd3d-proton/commit/6b6a170196edecd923d04c368195da60b870e7af.patch | 2026-08-16 | include/vkd3d_windows.h, libs/vkd3d/command.c |
| gtav-enhanced-05 | GameNative PR #2343 (merged 4 Nov 2026) added "VKD3D 3.1" (id 3.1-gn1-0, file vkd3d-proton-3.1-gn1.wcp): vkd3d-proton v3.1 plus upstream commit 563eb6ca, built from the maintainer's fork. "Opt-in; defaults unchanged." (S). The author labels this build "3.1-gn1 (x64)" and the DXVK entry "x64 DXVK 3.1.1 (under FEX)" (S). manifest.json on master has no ARM64EC entry for DXVK or VKD3D. The default stays 2.14.1. | offered: VKD3D 3.1 (x64); default 2.14.1 | read-in-source-or-docs | https://github.com/utkarshdalal/GameNative/pull/2343 ; https://raw.githubusercontent.com/utkarshdalal/GameNative/master/manifest.json | 2026-11-04; manifest read 2026-12-02 | An ARM64EC DXVK entry was in an earlier commit of the PR and is not in the manifest now |
| gtav-enhanced-06 | PR #2343 test notes: Hades II on an AYN Odin 3, vkd3d-proton 3.1-gn1 as ARM64EC and as x64: both held the 60.0 fps cap, game CPU 50.8% against 50.0%. DXVK 3.1.1 as ARM64EC against x64 on a Unity D3D11 title: 54.4 M against 53.3 M cycles per frame, 46.3 against 47.2 fps. "going native only trims the dxvk-cs thread." (S) | 60.0 fps both; CPU 50.8% vs 50.0% | measured-same-soc | https://github.com/utkarshdalal/GameNative/pull/2343 | 2026-11-04 | One sample per variant; device of the DXVK run not confirmed; not GTA V |
| gtav-enhanced-07 | GameNative's stock ARM64EC container runs the game and the D3D12 wrapper as x64 code under FEX, so the hybrid_patchable failure the FEX wiki describes is not expected there; with "VKD3D 3.1" the fix is present in either build type. The earlier advice to try an x86-64 Proton container first no longer follows from the wiki. | try ARM64EC first | inferred | https://github.com/HansKristian-Work/vkd3d-proton/commit/6b6a170196edecd923d04c368195da60b870e7af.patch | 2026-12-02 | From claims 04 and 05. Not tested by anyone on GameNative with Enhanced |
| gtav-enhanced-08 | GameNative PR #2491 "Rockstar: launch without internet" (merged 23 Nov 2026, in v1.4.1) lists under "Known gaps": "GTA V Enhanced and Red Dead Redemption: wired but never run." (S, checked twice). Its GTA V device results are all Legacy on an AYN Odin 3 (Story Mode "at about 31 fps"). | Enhanced: never run by the author | read-in-source-or-docs | https://github.com/utkarshdalal/GameNative/pull/2491 | 2026-11-23 | Rockstar helper 20261123.2 |
| gtav-enhanced-09 | First-hand failure: GameNative 1.4.0-prerelease, Retroid Pocket 6, GTA V Enhanced from Steam, Headless Steam: "after the Rockstar login screen, the game goes to a black screen and shows" "Please run GTA using Rockstar Games Launcher." (S, checked twice). 0 replies on 2 Dec 2026. | fails after sign-in | community-report | https://github.com/utkarshdalal/GameNative/discussions/2253 | 2026-10-25 | Retroid Pocket 6 (listed as Adreno 740 by gamenative.app); container settings not given; helper version older than 20261123.2 |
| gtav-enhanced-10 | GameNative tracker and releases say nothing else about Enhanced: issue searches for GTA, Grand Theft Auto, Rockstar, vkd3d, DX12 return 0 issues; 4 discussions match "GTA" (one on Enhanced); the v1.4.1 and v1.4.1-prerelease notes do not mention Enhanced, VKD3D or DirectX 12; the 20 newest master commits (29 Nov to 2 Dec 2026 11:44 UTC) do not either. Newest release is still v1.4.1 (25 Nov 2026). | 0 issues; 1 discussion | read-in-source-or-docs | https://github.com/utkarshdalal/GameNative/discussions?discussions_q=GTA ; https://github.com/utkarshdalal/GameNative/commits/master.atom ; https://github.com/utkarshdalal/GameNative/releases.atom | 2026-12-02 | |
| gtav-enhanced-11 | The Rockstar stand-in in source: on every launch the app copies a cached helper into the game folder: `.gamenative-rockstar/Launcher.exe` (a copy of rgscstub.exe), rgscstub32.exe, scpatch.dll, scpatch32.dll, bink2w64.dll, binkw32.dll, SocialClubD3D12Renderer.dll, SocialClubVulkanLayer.dll. The game's exe name comes from `game-executable.txt`, written by the stub after it validates title.rgl. The file contains no "nobattleye" or "Enhanced" string. The helper's repository (GameNative/rgschost) returns 404. | no -nobattleye in app source | read-in-source-or-docs | https://raw.githubusercontent.com/utkarshdalal/GameNative/master/app/src/main/java/app/gamenative/service/rockstar/RockstarHelperDeployment.kt | master, read 2026-12-02 | Whether the closed stub adds -nobattleye or handles GTA5_Enhanced.exe cannot be read |
| gtav-enhanced-12 | Story mode needs BattlEye off, and nothing shows that GameNative does this for Enhanced. Evidence: on Proton "The game will automatically disable BattlEye if it's told it's running on Steam Deck" (S) and users start it with `SteamDeck=1 %command%`; another Wine stack gives Enhanced story mode `-nobattleye` through a per-app rule; a GameNative 1.4.1 user lists exec args `-nobattleye` for Legacy; a Legacy stand-in "adds `-nobattleye`, without which the game ends when story mode loads." (S) | add `-nobattleye` | community-report | https://github.com/ValveSoftware/Proton/issues/8495 ; https://github.com/athei/mach9/issues/260 ; https://github.com/utkarshdalal/GameNative/discussions/2529 ; https://github.com/tarikbc/gtav-android | 2025-03-04; 2026-11-30; 2026-11-29; read 2026-12-02 | No source tests `-nobattleye` with Enhanced in GameNative |
| gtav-enhanced-13 | Activation: Steam's app information has a CD key entry for Legacy (271590, `showcdkeyinmenu` 1) and none for Enhanced (3240220): "Enhanced is activated by the Steam link alone and Legacy by a key that Steam hands out." On the owner's Fold 7 (SM-F966U1, Android 17, GameNative 1.4.1, helper 20261123.2, Headless Steam) Legacy stops at "Activation Required". The repository records no launch of Enhanced. | Enhanced launch on the Fold 7: not recorded | read-in-source-or-docs | kit/wine/README.md (line 109) ; kit/gamenative/upstream-report-gta5-activation.md ; kit/gamenative/README.md | 2026-12-01 | Repository files; PR #2099 (9 Oct 2026) describes the title-activation step for a linked account |
| gtav-enhanced-14 | GameNative telemetry, GTA V Enhanced, 180 days to 1 Dec 2026: Galaxy Z Fold7 67 sessions, 57% playable, median 108 FPS, "Works" (unchanged from the earlier snapshot). All Adreno 830 devices: 773 of 1,401 sessions playable (55%), median 54 FPS, "Unreliable". All devices: 3,827 of 7,300 sessions playable (52%); Great or Works on 56 of 161 devices. | Fold7 108 FPS; Adreno 830 54 FPS | measured-fold7 | https://gamenative.app/will-it-run/game/grand-theft-auto-v-enhanced/ ; https://gamenative.app/will-it-run/game/grand-theft-auto-v-enhanced/ayn-odin3/ | snapshot 2026-12-01 | Uncontrolled; settings, caps, frame generation and session length not published |
| gtav-enhanced-15 | On 8 Adreno 830 devices the verdict is "Unreliable" although 50-62% of sessions were playable (AYN Odin3 58%, S25 Ultra 56%, S25+ 62%, nubia NX789J 52%, ZTE NP05J 55%, AYANEO Pocket FIT Elite 56%, HONOR Magic V5 50%, nubia NX799J 58%). The site says the app lowers a verdict "when stricter recent sessions, data from the same GPU family, or user ratings disagree", for example when under 15% of rating devices gave 4-5 stars or played 15+ minutes. | 8 devices lowered | read-in-source-or-docs | https://gamenative.app/will-it-run/game/grand-theft-auto-v-enhanced/ayn-odin3/ | snapshot 2026-12-01 | The stricter check itself is not published |
| gtav-enhanced-16 | How GameNative counts frames (master): on the X11 path the counted window is the topmost mapped, renderable application window, re-chosen when windows map or restack; `reset()` on a window change does not clear session totals or the 5-minute buckets; `fps_by_5min` averages once-per-second readings of the rounded HUD value; `game_exited` sends `avg_fps` from the same counter. SessionReport has no warm-up, loading, menu or launcher exclusion. On the Gamescope path the frames come from the gamescope daemon's content counter. | no exclusion of launcher, menu or loading frames | read-in-source-or-docs | https://raw.githubusercontent.com/utkarshdalal/GameNative/master/app/src/main/java/app/gamenative/ui/screen/xserver/XServerScreen.kt ; https://raw.githubusercontent.com/utkarshdalal/GameNative/master/app/src/main/java/com/winlator/widget/FrameRating.java ; https://raw.githubusercontent.com/utkarshdalal/GameNative/master/app/src/main/java/app/gamenative/utils/SessionReport.kt | master, read 2026-12-02 | How the website turns `avg_fps` into "median FPS" is not published |
| gtav-enhanced-17 | Frame-generated frames are counted. XServerScreen.kt, fpsProvider: "Under gamescope the presenter generates, and every frame it publishes is counted in raw already." On X11 with an LSFG multiplier of 2 or more the provider returns the LSFG layer's own measured rate, else the raw rate. No session field records frame generation. | LSFG frames included under Gamescope | read-in-source-or-docs | https://raw.githubusercontent.com/utkarshdalal/GameNative/master/app/src/main/java/app/gamenative/ui/screen/xserver/XServerScreen.kt | master, read 2026-12-02 | The game's own FSR frame generation presents through its swapchain, so it is counted too (inferred) |
| gtav-enhanced-18 | The Enhanced medians include frames that are not gameplay: the same table shows Samsung Galaxy A07 (Mali-G57) 80 sessions, 63% playable, 42 FPS; Redmi 15 5G (Adreno 619) 14, 93%, 43 FPS, "Great"; Blackview XPLORE 1 (Mali-G68) 27, 70%, 49; Redmi Note 13 Pro+ 5G (Mali-G610) 23, 65%, 69; all Adreno 650 devices 190 sessions, median 62 FPS. The game's minimum GPU is a GTX 1630 4 GB. | 42-69 FPS medians on entry-level GPUs | inferred | https://gamenative.app/will-it-run/game/grand-theft-auto-v-enhanced/ | snapshot 2026-12-01 | Rows are telemetry (measured-other-device); the conclusion is mine |
| gtav-enhanced-19 | Possible makers of the Fold 7's 108 FPS: frame generation (108 is 2 x 54, the Adreno 830 median), menu, loading or black-screen frames on a 120 Hz panel, and the small sample (67 sessions; 148 FPS one snapshot earlier). Which applies is not knowable from published data. | 108 = 2 x 54 | inferred | https://gamenative.app/will-it-run/game/grand-theft-auto-v-enhanced/ | snapshot 2026-12-01 | From claims 14, 16, 17, 18 |
| gtav-enhanced-20 | Valve's compatibility result for app 3240220 is `resolved_category` 1 for Steam Deck, SteamOS, Steam Machine and Steam Frame, each with the single result token "UnsupportedAntiCheatConfiguration" (read here as "Unsupported"; the number-to-label mapping is not on the page). | category 1 on 4 targets | vendor-statement | https://store.steampowered.com/saleaction/ajaxgetdeckappcompatibilityreport?nAppID=3240220&l=english | read 2026-12-02 | No performance item is listed |
| gtav-enhanced-21 | ProtonDB summary for app 3240220: tier gold, trending gold, best reported platinum, 421 reports, confidence strong, score 0.64. | gold; 421 reports | community-report | https://www.protondb.com/api/v1/reports/summaries/3240220.json | read 2026-12-02 | x86 Linux; single reports could not be read |
| gtav-enhanced-22 | On x86 Linux, story mode has worked since launch week: Valve's Proton Hotfix of 7 Mar 2025 was "for The Finals, as well as GTA V Enhanced's offline mode"; users start it with `SteamDeck=1 %command%`; on 13 Nov 2026 a user wrote "story works fine and i beat the game with few issues" (S) on proton-cachyos-11.0-20261015 while GTA Online kicked him after five minutes. | story mode works; online does not | community-report | https://www.gamingonlinux.com/2025/03/proton-hotfix-updated-to-fix-the-finals-and-grand-theft-auto-v-enhanced-offline-on-steam-deck-linux/ ; https://github.com/ValveSoftware/Proton/issues/8495 | 2025-03-07; 2026-11-13 | x86 Linux, not ARM |
| gtav-enhanced-23 | Launcher-stage failures also occur on x86 Linux in 2026: Proton issue #10153 (17 Sep 2026), Rockstar Games Launcher authentication "fails immediately with an 'invalid request' error" (S), no fix listed; a Feb 2026 report of a freeze in the loading animation and "1-4+" failed starts under gamescope. | 2 reports | community-report | https://github.com/ValveSoftware/Proton/issues/8495 | 2026-02-08; 2026-09-17 | x86 Linux |
| gtav-enhanced-24 | GameNative's fully emulated container is an x86-64 Proton build ("Proton 11.0-2 x86-64 (13)", "Proton 11.0-3 x86-64 (1)") run by native Box64: the config code treats any wineVersion without "arm64ec" as Box64. On GameNative 1.3.0 that combination ("GameNative's own choice for this game") stopped at "Failed to connect to the Rockstar Games Library Service" for an Epic Legacy copy on an AYN Thor. | Box64 path: failed once at the launcher | community-report | https://raw.githubusercontent.com/utkarshdalal/GameNative/master/app/src/main/java/app/gamenative/utils/BestConfigService.kt ; https://github.com/tarikbc/gtav-android | master read 2026-12-02; README read 2026-12-02 (undated) | Thor: Snapdragon 8 Gen 2, Android 13; Legacy, not Enhanced; before the stand-in handled Epic copies. The same message came up on the owner's Fold 7 with Rockstar's own launcher on the ARM64EC Proton and was traced to a Wine path bug (kit/gamenative/upstream-report-gta5-activation.md), so it is not evidence against Box64 itself |
| gtav-enhanced-25 | PR #2548 "Experimental build: x86-64 Wine processes in an ARM64EC container" (merged 1 Dec 2026, commit 34f3bdd, master only): with the switch on, "the 64-bit programs in the game directory start as x86-64 Wine processes under FEX" (S), sharing prefix, wineserver and Steam client. It "needs Proton 11.0-3 and turns NTSYNC off for that launch" (S), always runs with the Steam client, downloads about 65 MB once, and shows a warning once per game. Test: "the PR build ran on an AYN Odin 3 with the switch on." (S) No game named, no fps. The page does not mention GTA V. | master only; 0 named games tested | read-in-source-or-docs | https://github.com/utkarshdalal/GameNative/pull/2548 | 2026-12-01 | This is the shape of the FEX wiki's "fully emulating Wine" workaround; XServerScreen.kt has a hybrid-aware Rockstar exit watch |
| gtav-enhanced-26 | No published measurement compares a fully emulated x86-64 Wine with an ARM64EC Wine in any game on a Snapdragon 8 Elite. The nearest data is claim 06 (wrapper DLL architecture only). | 0 found | inferred | https://github.com/utkarshdalal/GameNative/pulls?q=is%3Apr+%22x86-64%22+OR+%22x86_64%22+arm64ec+fps+sort%3Aupdated-desc | searched 2026-12-02 | Two web searches and the GameNative PR list |
| gtav-enhanced-27 | The game's frame generation runs under vkd3d-proton on x86 Linux but is a stability risk: issue #3510 (21 Nov 2026, Bazzite, RX 9070 XT, Proton experimental-11.0-20261112, vkd3d-proton 3.2.0 build 2576c0b, `SteamDeck=1`): about nine hours of play, then GPU timeout and VK_ERROR_DEVICE_LOST 1-5 minutes into one mission, 4-5 times. "The crash occurs with frame generation option enabled." (S) With it off the mission completed. Open, no maintainer answer. | crash only with frame generation on | community-report | https://github.com/HansKristian-Work/vkd3d-proton/issues/3510 | 2026-11-21 | Desktop AMD GPU, Mesa 26.2.7; not Adreno |
| gtav-enhanced-28 | vkd3d-proton fixed Enhanced rendering after 2.14.1: issue #2399 (black textures on distant objects, opened 14 Mar 2025) was closed on 26 Mar 2025 by PR #2416. Still open: #3147 (geometry stretches on Intel Iris Xe, opened 3 Jul 2026), #2811 (frame-rate drops on camera movement with ray tracing). GameNative's default VKD3D 2.14.1 is older than all of these. | 2.14.1 lacks the fix | read-in-source-or-docs | https://github.com/HansKristian-Work/vkd3d-proton/issues/2399 ; https://github.com/HansKristian-Work/vkd3d-proton/issues?q=%22Grand+Theft+Auto%22+OR+%22GTA%22+sort%3Aupdated-desc | 2025-03-26; list read 2026-12-02 | #2399 was seen on AMD Navi 22 with Mesa 24.3; not checked on Turnip |
| gtav-enhanced-29 | Windows desktop, maximum settings with ray tracing: Enhanced used 7 GB of video memory at 1920x1080 and 11 GB of system RAM in total (13 GB with an 8 GB card). "The game can load up to 16 streams." "Uses up to 12 threads as efficiently as possible." At launch "The game now has a frame rate lock of 120 FPS." | VRAM 7 GB; RAM 11-13 GB; 12 threads | measured-other-device | https://en.gamegpu.com/test-gpu/action-fps-tps/grand-theft-auto-v-enhanced-edition-test-gpu-cpu | 2025-03-04 | Core i9-13900K, 32 GB, Windows 11, Max Ray Tracing; no figures with ray tracing off |
| gtav-enhanced-30 | A user-submitted Windows run with DLSS Quality upscaling and "Frame Generator AMD FSR 3": 132 fps average, 95 fps 1% low at 1920x1080, CPU 90% average, GPU 95%, VRAM 5.1 of 6 GB, RAM 56% of 32 GB. The reported fps includes generated frames. | 132 fps with frame generation; CPU 90% | measured-other-device | https://howmanyfps.com/benchmarks/grand-theft-auto-v-enhanced/6a6f7c020c74b5a7403b42f2 | 2026-08-02 | RTX 3050 6 GB, Core i7-8700, Windows 11; custom preset; 5 min 38 s |
| gtav-enhanced-31 | Enhanced settings re-read: "Frame Scaling" offers Sampling, FSR 1, FSR 3.1, DLSS 4; anti-aliasing Off, FXAA, TAA, DLAA, FSR Native AA; frame generation (DLSS, DLSS Multi-Frame, FSR) "Added in the August 12, 2025 update"; VSync has a "Half Refresh Rate" option; a 163 fps cap; ray tracing has four effects plus Scene BVH Quality; minimum Core i7-4770 or FX-9590, 8 GB RAM, GTX 1630 or RX 6400 4 GB, 105 GB SSD. The values of Frame Limit are not listed. | Frame Limit values: not found | read-in-source-or-docs | https://www.pcgamingwiki.com/wiki/Grand_Theft_Auto_V_Enhanced | 2026-11-20 | Nothing on the page is about Linux or Android behaviour |
| gtav-enhanced-32 | Carried from the repository notes, not re-opened: on a Steam Deck at a 40 fps target Legacy held Very High and Enhanced needed High; CPU power about 3 W (Legacy) against 8-9 W (Enhanced). On a ROG Ally X any ray tracing gave under 30 fps; Very High without it ran 40-70 fps at 1080p. | CPU 8-9 W vs 3 W | measured-other-device | notes/gtav-settings.md (claims 46, 47) ; https://steamdeckhq.com/news/grand-theft-auto-v-legacy-vs-enhanced/ | 2025-03-04; 2025-03-07 | x86 handhelds, Proton or Windows, no CPU translation |
| gtav-enhanced-33 | The second start blocker (ERR_GFX_D3D_NOD3D12, D3D12Core.dll not loaded before the first device) is still a single report on a macOS Wine stack. The Proton thread for the game does not mention it, and the game runs on Linux Proton, so it is not a general vkd3d-proton failure. Whether GameNative's wrapper layout trips it is unknown. | 1 report, macOS | community-report | https://github.com/athei/mach9/issues/260 ; https://github.com/ValveSoftware/Proton/issues/8495 | 2026-11-30 | mach9 0.4.0, Apple M3 Pro |
| gtav-enhanced-34 | FEX upstream does not take Android reports: an issue about GTA V Legacy on a Winlator fork (Snapdragon 7+ Gen 2, Proton 11.0-1 ARM64EC, DXVK 3.1.1-1-gplasync-arm64ec) was labelled "android-wastelands" ("Unsupported platform") by the maintainer with no reply. It also shows that other Android apps do ship ARM64EC-compiled wrappers. | label: Unsupported platform | read-in-source-or-docs | https://github.com/FEX-Emu/FEX/issues/6118 | 2026-11-10 | Legacy with a mod loader, not Enhanced |
| gtav-enhanced-35 | Expectation: no source supports a 30 fps floor for Enhanced on a bare Fold 7. Enhanced needs more CPU than Legacy (claims 29, 32), Legacy under translation is already CPU-bound, and the one bare-phone Legacy record fell from 54.1 fps cold to 37-40 fps sustained (ratio 0.68-0.74). By that ratio Enhanced needs about 43 fps cold, uncapped, in city driving to keep 30; by the Fold 7's own stress-test floor (median 52% of best) it needs about 58 fps. | need 43-58 fps cold | inferred | notes/gtav-measurements.md ; notes/device-fold7-thermal-envelope.md | 2026-12-02 | Arithmetic: 30 / 0.70 = 43; 30 / 0.52 = 58. The ratios come from Legacy (Xiaomi 17T Pro, Dimensity 9500; benchmark and driving route are different scenes) and from 3DMark, not from Enhanced |

## Verbatim quotes (25 words or fewer)

Read as page text:
- FEX wiki: "The game hooks dxgi vtable functions and tries to patch them. Needs vkd3d-proton changes. Which makes it not work in arm64ec Wine."
- FEX wiki: "Fully emulating Wine can work around the problem."
- vkd3d-proton commit 6b6a170: "Some games (notably GTA5E) hook vtable entries that are returned from D3D12 as part of their anti-tamper measures."
- vkd3d-proton commit 6b6a170: "This is the only vtable that GTA5E needs, but we may want to extend this to more vtables in the future."
- vkd3d-proton commit 6b6a170: "As such, with this change, GTA5E is able to get in-game on ARM hosts."
- gamenative.app: "A session counts as playable when the game ran for more than 60 seconds at 15 FPS or better."
- gamenative.app: "It is rated Unreliable here, so expect crashes, low frame rates or sessions that do not start."
- GamingOnLinux, quoting Valve's Pierre-Loup Griffais: "A Proton Hotfix has been deployed for The Finals, as well as GTA V Enhanced's offline mode"
- gamegpu: "The game can load up to 16 streams." / "Uses up to 12 threads as efficiently as possible."
- PCGamingWiki: "Stutters above 140 FPS."
- Repository, kit/wine/README.md: "Enhanced is activated by the Steam link alone and Legacy by a key that Steam hands out."

Read through the summarising reader (S):
- GameNative PR #2491, Known gaps: "GTA V Enhanced and Red Dead Redemption: wired but never run."
- GameNative discussion #2253: "Please run GTA using Rockstar Games Launcher."
- GameNative XServerScreen.kt: "Under gamescope the presenter generates, and every frame it publishes is counted in raw already."
- GameNative FrameRating.java: "Every frame the display server reported this session, including those before the game's first"
- GameNative PR #2548: "the 64-bit programs in the game directory start as x86-64 Wine processes under FEX."
- GameNative PR #2343: "Both 3.1 builds boot, render and hold the cap."
- Proton issue #8495: "The game will automatically disable BattlEye if it's told it's running on Steam Deck."

## Measurement tables

### A. GameNative telemetry for GTA V Enhanced, 180 days to 1 Dec 2026 (uncontrolled)

"Playable" = more than 60 s at 15 FPS or better. Median FPS counts launcher, menu, loading and frame-generated frames (claims 16, 17).

| Device or group | GPU | Verdict | Sessions | Playable | Median FPS |
|---|---|---|---|---|---|
| All devices | - | - | 7,300 | 52% | - |
| All Adreno 830 devices | Adreno 830 | Unreliable | 1,401 | 55% | 54 |
| All Adreno 840 devices | Adreno 840 | Unreliable | 1,364 | 56% | 40 |
| All Adreno 750 devices | Adreno 750 | Unreliable | 612 | 54% | 51 |
| All Adreno 740 devices | Adreno 740 | Unreliable | 2,135 | 54% | 49 |
| AYN Odin3 | Adreno 830 | Unreliable | 412 | 58% | 57 |
| Samsung Galaxy S25 Ultra | Adreno 830 | Unreliable | 193 | 56% | 59 |
| Samsung Galaxy S25+ | Adreno 830 | Unreliable | 108 | 62% | 78 |
| Samsung Galaxy Z Fold7 | Adreno 830 | Works | 67 | 57% | 108 |
| OnePlus Pad 3 | Adreno 830 | Works | 60 | 65% | 42 |
| Lenovo TB322FC | Adreno 830 | Unreliable | 48 | 33% | 119 |
| Samsung Galaxy S25 Edge | Adreno 830 | Unreliable | 32 | 31% | - |
| HONOR Magic7 Pro | Adreno 830 | Works | 32 | 69% | 34 |
| realme GT 7 Pro | Adreno 830 | Great | 13 | 92% | 29 |
| Samsung Galaxy S25 | Adreno 830 | Works | 13 | 85% | - |
| Samsung SM-F968U1 | Adreno 830 | Works | 9 | 78% | - |
| AYANEO Pocket FIT | Adreno 750 | Works | 45 | 71% | 138 |
| Retroid Pocket 6 | Adreno 740 | Unreliable | 316 | 53% | 44 |
| Samsung Galaxy A07 | Mali-G57 | Unreliable | 80 | 63% | 42 |
| Redmi 15 5G | Adreno 619 | Great | 14 | 93% | 43 |
| Blackview XPLORE 1 | Mali-G68 | Works | 27 | 70% | 49 |
| Redmi Note 13 Pro+ 5G | Mali-G610 | Works | 23 | 65% | 69 |
| All Adreno 650 devices | Adreno 650 | Unreliable | 190 | 45% | 62 |

Reading: the playable share is close to 55% on every Adreno generation and survives on GPUs far below the game's minimum, so it measures "something drew frames for a minute", not gameplay. The Retroid Pocket 6, where the one written report says the game stops at a launcher message, still shows 53% playable and 44 FPS.

### B. Linux and Windows proxies for Enhanced (x86, no CPU translation)

| System | Stack | Result | Source, date |
|---|---|---|---|
| Linux desktop, RX 9070 XT, Ryzen 7 7800X3D | Proton experimental-11.0-20261112, vkd3d-proton 3.2.0, `SteamDeck=1` | About nine hours of story play; device lost in one mission only with frame generation on | vkd3d-proton #3510, 21 Nov 2026 |
| Linux, unknown hardware | proton-cachyos-11.0-20261015 | Story finished "with few issues"; online kick after five minutes | Proton #8495, 13 Nov 2026 |
| Steam Deck | Proton, 800p, 40 fps target | High settings; CPU 8-9 W against 3 W for Legacy | repository note gtav-settings.md, Steam Deck HQ, 4 Mar 2025 |
| Windows, i9-13900K | Max Ray Tracing, 1080p | VRAM 7 GB; system RAM 11-13 GB; up to 12 threads used well | gamegpu, 4 Mar 2025 |
| Windows, i7-8700, RTX 3050 6 GB | 1080p custom, DLSS Quality, FSR 3 frame generation | 132 fps average with generated frames; CPU 90% | howmanyfps, 2 Aug 2026 |
| ARM host (not named) | vkd3d-proton with PR #3217, ARM64EC | "able to get in-game"; no frame rate | vkd3d-proton commit, 16 Aug 2026 |

### C. ARM64EC against x64 wrapper builds (GameNative PR #2343, 4 Nov 2026)

| Game, device | Wrapper | ARM64EC build | x64 build under FEX |
|---|---|---|---|
| Hades II, AYN Odin 3 (Adreno 830) | vkd3d-proton 3.1-gn1 | 60.0 fps (cap), game CPU 50.8% | 60.0 fps (cap), game CPU 50.0% |
| Unity D3D11 title, device not confirmed | DXVK 3.1.1 | 54.4 M cycles per frame, 46.3 fps | 53.3 M cycles per frame, 47.2 fps |

Reading: compiling the wrapper natively gains nothing measurable here, so the x64 wrapper is not a handicap worth fixing for a 30 fps floor.

## Decision table

| Container option | Expected outcome | Evidence and grade |
|---|---|---|
| A. Stock ARM64EC container (Bionic, proton-11.0-2-arm64ec-13, FEXCore, Turnip Gen8 V30, Gamescope, 1280x720) with the DX wrapper version changed to "VKD3D 3.1" and `-nobattleye` in the exec arguments | Best chance to reach the menu. The wiki's vtable blocker does not apply to x64 wrapper DLLs and is fixed in 3.1 anyway. Real risks are at the launcher stage ("Please run GTA using Rockstar Games Launcher", or the Legacy-style "Activation Required"). In-game frame rate: no data on Adreno 830. | inferred (claims 04, 05, 07); community-report for the launcher failure (09); author never ran it (08, read-in-source-or-docs) |
| B. Same container with the default VKD3D 2.14.1 | May start, but the wrapper is older than the game and lacks at least the distant-texture fix. Use only as a one-launch comparison if A fails at D3D12 start-up. | read-in-source-or-docs (claims 03, 28); outcome inferred |
| C. ARM64EC container with an imported ARM64EC-compiled vkd3d-proton older than 3.1 | The configuration the FEX wiki calls broken: crash when the game patches the command-queue vtable. Do not use. | read-in-source-or-docs (claims 01, 04) |
| D. Master build, per-game x86-64-process switch ("Enable anti-cheat"), Proton 11.0-3 | The FEX wiki's "fully emulating Wine" workaround in GameNative form. Unreleased, tested on one Odin 3 with no game named, NTSYNC off, real Steam client. CPU cost unmeasured; expect lower frame rate than A. Only if A crashes inside d3d12 or dxgi before the first frame. | read-in-source-or-docs (claim 25); cost inferred (26) |
| E. x86-64 Proton container under Box64 ("Proton 11.0-2 x86-64 (13)") | Whole Wine emulated by Box64. The one record (Epic Legacy copy, GameNative 1.3.0) stopped at the Rockstar service, a message that also has a Wine-side cause. Whether the stand-in works under Box64 is unknown. Highest CPU cost. Last resort. | community-report (claim 24); cost inferred |
| F. Another app (GameHub and others) | Video titles show Enhanced on Snapdragon 8 Elite Gen 5 phones in GameHub; no settings, no Adreno 830 run, pages not readable. | unverified-lead (repository note gtav-measurements.md, claim 37) |

## First-test protocol for the owner

Goal: answer three questions in order, cheaply: does it activate and start, what is the cold rendered frame rate, does 30 fps hold for 25 minutes.

Setup (one change at a time from the defaults GameNative 1.4.1 gives the Fold 7):
1. Container: keep ARM64EC Proton, FEXCore preset Intermediate, Turnip Gen8 V30, 1280x720. Change only the DX wrapper version from 2.14.1 to "VKD3D 3.1". Add `-nobattleye` to the exec arguments.
2. GameNative: LSFG-VK frame generation off. FPS limiter unset for the cold run. Performance HUD on with frame rate, CPU usage, GPU usage, RAM usage, battery temperature and "Limiting factor".
3. First launch online (Rockstar sign-in and title activation need it).

Stage 1, start (allow 3 launches):
- Record the furthest point reached: Rockstar sign-in, black screen with "Please run GTA using Rockstar Games Launcher", "Activation Required", an ERR_GFX_D3D_NOD3D12 or ERR_SYS_SYSREQ_GPU box, main menu, Story Mode.
- Keep: logcat for the session, Steam's `gameprocess_log.txt` in the container (it shows `PlayGTAV.exe`, the stand-in and the game exe in order), and `Documents\Rockstar Games\GTAV Enhanced\settings.xml` if it was created.
- A D3D12 error box: one launch on VKD3D 2.14.1 and one on "VKD3D 3.0.1-0" for comparison, then stop.
- A launcher or activation message: stop. There is no user-side fix on record; add the result to GameNative discussion #2253.

Stage 2, cold rate (first 5 minutes of play, then first 5 minutes of city driving after the prologue):
- In the game: Enable Ray Tracing off, every quality setting at its lowest step (Normal for most), Frame Scaling off first, VSync off, frame generation off, Frame Limit off.
- Log average fps, CPU and GPU usage and the HUD's limiting factor. With all frame generation off the HUD counts rendered frames only.
- Then try Frame Scaling "AMD FSR 3" or "AMD FSR 1" at a quality level once and note whether it starts and whether fps moves (if CPU-bound it will not).

Stage 3, floor (only if stage 2 gives about 43 fps or more in city driving):
- GameNative FPS limiter at 30 from the first minute, 25 minutes of driving, bare phone, screen brightness fixed.
- Log fps per 5-minute block, the lowest block, crashes, RAM usage and battery temperature at the end.
- Pass: no block under 29 fps and no crash.

Stop and go back to the Legacy activation when any of these happens:
- Stage 1 ends at a launcher or activation message, or no menu after 3 launches plus the two wrapper comparisons.
- Stage 2 city driving is under about 43 fps uncapped at the lowest settings.
- Two crashes, device-lost errors or low-memory kills inside 25 minutes.
Reason: Legacy has a measured 30 fps cap record on a bare phone and lower CPU cost; Enhanced has neither.

## Levers

| lever | how to apply it on a Fold 7 | expected effect on a 30 fps floor | grade | risk |
|---|---|---|---|---|
| Use the stock ARM64EC container first | Leave Wine at proton-11.0-2-arm64ec-13 with FEXCore; do not switch to an x86-64 Proton in advance | Avoids emulating Wine itself; keeps the CPU budget Enhanced needs | inferred (claims 04, 05, 07) | Nobody has reported Enhanced in this exact setup |
| Newer D3D12 wrapper | Container DX wrapper version: "VKD3D 3.1" instead of 2.14.1 | Start-up and rendering fixes made after the game shipped; no direct fps gain known | read-in-source-or-docs (claims 03, 05, 28) | A GameNative build ("gn1"); untested with Enhanced by its author |
| BattlEye off | `-nobattleye` in the container's exec arguments | Without it story mode may end while loading | community-report (claim 12) | Not verified for Enhanced in GameNative; the stand-in may already do it |
| All frame generation off while measuring | GameNative LSFG-VK off; in-game frame generation off | None on rendered frames; makes the HUD and any log mean rendered frames | read-in-source-or-docs (claim 17) | None |
| Keep the game's frame generation off in normal play too | Graphics settings, frame generation off | Removes one crash cause seen on Linux; rendered rate unchanged | community-report (claim 27) | Lower displayed smoothness |
| Ray tracing off, lowest quality steps | "Enable Ray Tracing" off; quality settings at the lowest step | Mandatory: ray tracing put an x86 handheld under 30 fps and loads the CPU | measured-other-device (claim 32) | Image quality |
| Cap at 30 from the first minute | GameNative "FPS limiter", Target FPS 30 | Slows heat build-up; a 30 cap held 29.5 fps for 15 minutes in Legacy on another bare phone | measured-other-device (repository note gtav-measurements.md) | Shown for Legacy only |
| Upscaling inside the game | "Frame Scaling": AMD FSR 1 or AMD FSR 3 at a quality level, 1280x720 output | Helps only if the GPU is the limit; unknown on Turnip | inferred | FSR 3 path untested on Adreno; a ProtonDB snippet (not opened) links FSR and VSync to start-up crashes on a Steam Deck |
| x86-64 processes (fallback) | Master build only: per-game switch, Proton 11.0-3 | May start the game where ARM64EC crashes; lower frame rate expected | read-in-source-or-docs (claim 25) | Unreleased; NTSYNC off; ban warning; one test device |
| x86-64 Proton under Box64 (last resort) | Container Wine version "Proton 11.0-2 x86-64 (13)" | May start; highest CPU cost | community-report (claim 24) | Failed at the Rockstar service in an earlier version |
| Free memory on a 12 GB unit | Close other apps before launch; watch the HUD's RAM usage | Fewer low-memory kills; the game used 11-13 GB system RAM plus 7 GB VRAM on Windows at maximum settings | inferred (claim 29) | No figures with ray tracing off |

## Contradictions with the earlier reports

1. Digest and gtav-gamenative-state.md (claim 34, lever "For Enhanced that will not start on ARM64EC"), gtav-measurements.md (claim 35, lever "treat Enhanced on the ARM64EC container as broken upstream"): the FEX wiki statement is real but stale. The page was last edited on 18 May 2026; the vkd3d-proton fix was merged on 19 Aug 2026 and shipped in v3.1. The earlier notes called the page "undated".
2. Same notes: "GameNative's default container is ARM64EC, so the default path is the one the wiki calls broken." The wiki's failure needs ARM64EC-compiled D3D12 code; GameNative's wrappers are x64 builds under FEX. The default path is therefore not that configuration (inferred). The order of trials reverses: ARM64EC first, fully emulated options as fallbacks.
3. Digest: "The owner's Steam copy can start only the Enhanced edition today". The repository supports only that Enhanced needs no CD key. No Enhanced launch on the Fold 7 is recorded, the app's author never ran Enhanced with the stand-in, and one user's Enhanced stopped at "Please run GTA using Rockstar Games Launcher".
4. gtav-gamenative-state.md open question 5 and gtav-measurements.md open question 4 ("Do the database medians count LSFG frames, menus or the launcher?"): answered from source. Yes for frame generation under Gamescope; the counted window is the topmost application window; nothing excludes menus or loading.
5. Digest: telemetry "57% playable" read as "some configuration works". The same share appears on phones that cannot run the game (Mali-G57, Adreno 619) and on the device with the one written failure report, so it does not show that gameplay was reached.
6. gtav-gamenative-state.md claim 09 lists "VKD3D 3.1 (vkd3d-proton-3.1-gn1)" without its content. Now: v3.1 plus upstream commit 563eb6ca, x64, which contains PR #3217.

Confirmed unchanged: the Fold 7 row (67 sessions, 57%, 108 FPS); v1.4.1 as newest release; no Adreno 830 test of Enhanced with settings; Frame Limit values not documented.

## Dead ends

- ProtonDB report pages for app 3240220: script-driven; the rendering reader timed out and the direct fetch tool cannot resolve the host. Only the summary JSON was read. A search snippet about FSR and VSync start-up crashes on a Steam Deck could not be opened.
- gamenative.app/compatibility (user reports, known configs): rendering timed out again. The known-config API is a POST that requires device attestation (BestConfigService.kt); it was not called. The content of GTA V Enhanced's known config is still unknown.
- GameNative issues: searches return 0 results and no Issues tab is shown; discussions are the only tracker text. Four discussions match "GTA".
- GameNative/rgschost (the stand-in's repository): HTTP 404, so the stub's handling of Enhanced, of `GTA5_Enhanced.exe` and of `-nobattleye` cannot be read.
- YouTube pages for the two known Snapdragon 8 Elite Gen 5 videos: HTTP 429. No upload dates, settings or frame rates obtained.
- Reddit is not reachable by the search tool. EmuReady: a search found no listing for GTA V Enhanced.
- A measured comparison of fully emulated x86-64 Wine against ARM64EC Wine on a Snapdragon 8 Elite: not found in two web searches and the GameNative PR list.
- Enhanced memory use with ray tracing off, and any Enhanced-against-Legacy memory comparison: not found.
- The values of the in-game Frame Limit: not on PCGamingWiki (page of 20 Nov 2026); Rockstar's support pages were not tried again.
- First-hand Adreno 830, 840 or 750 reports of Enhanced in Winlator forks, GameHub, GameFusion or DroidDeck with container details: none found. A "winlator.gitlab.io" game page appeared in results; it is not the Winlator project's home and was not opened.
- The OpenResearch search engines failed on the first research call and its reader rate-limits after parallel calls; GitHub pages were then read with the direct fetch tool, which summarises.

## Open questions

1. On the Fold 7 with GameNative 1.4.1 and helper 20261123.2, does Enhanced pass the stand-in, or stop at "Please run GTA using Rockstar Games Launcher" or "Activation Required"?
2. Does the stand-in pass `-nobattleye` for Enhanced, and does the exec-argument field reach `GTA5_Enhanced.exe` through `PlayGTAV.exe`?
3. Does Enhanced accept GameNative's default `VKD3D_SHADER_MODEL=6_0`, and does the D3D12Core.dll check seen on macOS occur with GameNative's wrapper layout?
4. What is the rendered frame rate and the CPU/GPU split in city driving at 1280x720 with ray tracing off on an Adreno 830, cold and after 20 minutes?
5. Do "AMD FSR 3" upscaling and the game's frame generation start on Turnip under vkd3d-proton 3.1?
6. Does the x86-64-process switch work with the Rockstar stand-in, and what does it cost in frame rate against the ARM64EC path?
7. Does Enhanced fit in memory on the 12 GB Fold 7 with ray tracing off?
8. What share of the Fold 7's 67 telemetry sessions reached gameplay, and how many used frame generation?

## Sources

- FEX-Emu wiki, Grand Theft Auto V Enhanced (last edited 18 May 2026): https://wiki.fex-emu.com/index.php/Grand_Theft_Auto_V_Enhanced ; history https://wiki.fex-emu.com/index.php?title=Grand_Theft_Auto_V_Enhanced&action=history ; diff https://wiki.fex-emu.com/index.php?title=Grand_Theft_Auto_V_Enhanced&diff=1581&oldid=1561
- vkd3d-proton PR #3217 (16-19 Aug 2026): https://github.com/HansKristian-Work/vkd3d-proton/pull/3217 ; commit text https://github.com/HansKristian-Work/vkd3d-proton/commit/6b6a170196edecd923d04c368195da60b870e7af.patch ; tags containing the merge https://github.com/HansKristian-Work/vkd3d-proton/branch_commits/20c0ab2
- vkd3d-proton releases (v3.1, 28 Oct 2026): https://github.com/HansKristian-Work/vkd3d-proton/releases ; PR list for arm64ec (#3297 merged 16 Sep 2026) https://github.com/HansKristian-Work/vkd3d-proton/pulls?q=arm64ec+sort%3Aupdated-desc
- vkd3d-proton issues: #3510 (21 Nov 2026) https://github.com/HansKristian-Work/vkd3d-proton/issues/3510 ; #2399 (14-26 Mar 2025) https://github.com/HansKristian-Work/vkd3d-proton/issues/2399 ; #2498 (closed 27 Feb 2026) https://github.com/HansKristian-Work/vkd3d-proton/issues/2498 ; list https://github.com/HansKristian-Work/vkd3d-proton/issues?q=%22Grand+Theft+Auto%22+OR+%22GTA%22+sort%3Aupdated-desc
- FEX issues: #5504 (19 May to 16 Aug 2026) https://github.com/FEX-Emu/FEX/issues/5504 ; #6118 (10 Nov 2026) https://github.com/FEX-Emu/FEX/issues/6118
- GameNative pull requests: #2343 (4 Nov 2026) https://github.com/utkarshdalal/GameNative/pull/2343 ; #2491 (23 Nov 2026) https://github.com/utkarshdalal/GameNative/pull/2491 ; #2548 (1 Dec 2026) https://github.com/utkarshdalal/GameNative/pull/2548 ; #2296 (1 Nov 2026) https://github.com/utkarshdalal/GameNative/pull/2296 ; #2099 (9 Oct 2026) https://github.com/utkarshdalal/GameNative/pull/2099 ; #2126 (13 Oct 2026) https://github.com/utkarshdalal/GameNative/pull/2126
- GameNative discussions: #2253 (25 Oct 2026) https://github.com/utkarshdalal/GameNative/discussions/2253 ; #2529 (29 Nov 2026) https://github.com/utkarshdalal/GameNative/discussions/2529 ; search https://github.com/utkarshdalal/GameNative/discussions?discussions_q=GTA
- GameNative feeds (read 2 Dec 2026): https://github.com/utkarshdalal/GameNative/releases.atom ; https://github.com/utkarshdalal/GameNative/commits/master.atom
- GameNative source on master (read 2 Dec 2026), under https://raw.githubusercontent.com/utkarshdalal/GameNative/master/ : manifest.json ; app/src/main/java/com/winlator/widget/FrameRating.java ; app/src/main/java/app/gamenative/ui/screen/xserver/XServerScreen.kt ; app/src/main/java/app/gamenative/utils/SessionReport.kt ; app/src/main/java/app/gamenative/utils/PerfSampler.kt ; app/src/main/java/app/gamenative/utils/BestConfigService.kt ; app/src/main/java/app/gamenative/service/rockstar/RockstarHelperDeployment.kt
- GameNative compatibility database (snapshot 1 Dec 2026): https://gamenative.app/will-it-run/game/grand-theft-auto-v-enhanced/ ; https://gamenative.app/will-it-run/game/grand-theft-auto-v-enhanced/ayn-odin3/
- Valve, Deck compatibility report for app 3240220 (read 2 Dec 2026): https://store.steampowered.com/saleaction/ajaxgetdeckappcompatibilityreport?nAppID=3240220&l=english
- ProtonDB summary (read 2 Dec 2026): https://www.protondb.com/api/v1/reports/summaries/3240220.json
- Proton issue #8495, Grand Theft Auto V Enhanced (4 Mar 2025 to 24 Nov 2026): https://github.com/ValveSoftware/Proton/issues/8495 ; list https://github.com/ValveSoftware/Proton/issues?q=is%3Aissue+3240220+sort%3Aupdated-desc
- GamingOnLinux, Proton Hotfix for GTA V Enhanced offline (7 Mar 2025): https://www.gamingonlinux.com/2025/03/proton-hotfix-updated-to-fix-the-finals-and-grand-theft-auto-v-enhanced-offline-on-steam-deck-linux/
- athei/mach9 issue #260 (30 Nov 2026): https://github.com/athei/mach9/issues/260
- tarikbc/gtav-android README (read 2 Dec 2026, undated): https://github.com/tarikbc/gtav-android
- PCGamingWiki, Grand Theft Auto V Enhanced (20 Nov 2026): https://www.pcgamingwiki.com/wiki/Grand_Theft_Auto_V_Enhanced
- gamegpu, GTA V Enhanced GPU and CPU test (4 Mar 2025): https://en.gamegpu.com/test-gpu/action-fps-tps/grand-theft-auto-v-enhanced-edition-test-gpu-cpu
- HowManyFPS, user benchmark (2 Aug 2026): https://howmanyfps.com/benchmarks/grand-theft-auto-v-enhanced/6a6f7c020c74b5a7403b42f2
- Repository files (30 Nov to 2 Dec 2026): kit/wine/README.md ; kit/gamenative/README.md ; kit/gamenative/upstream-report-gta5-activation.md ; notes/gtav-gamenative-state.md ; notes/gtav-measurements.md ; notes/gtav-settings.md ; notes/device-fold7-thermal-envelope.md
