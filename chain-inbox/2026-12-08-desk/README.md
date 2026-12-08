# Desk work of 8 December, staged

Lines from resume 26's desk children (ITEM11, GNLIC: `handoff/2026-12-08-fold/desk/`) that were written as decisions but not staged, staged by resume 27 on 8 Dec 2026, with one fact that session found while checking them.

| Slice | Holds |
|---|---|
| [desk-licence](desk-licence.md) | The F7 apps' licence and source archives, and GameNative's launch of a Rockstar title on Steam Type Normal (LED1–LED5, LEL1), and GameNative v1.4.2 (LED6, LEL2) |

## GameNative's notices at c1dc119, read 8 Dec

Read in GameNative `c1dc119eeb41a19a6a1616431e0855e0124d9482`, `THIRD_PARTY_NOTICES`, section "Launcher Compatibility Helpers (Source Withheld)" (lines 260–328), on 8 Dec 2026, in a blobless checkout of that commit. The lines LED4 rests on, quoted:

- Components: `steamhost-*.tzst` ("`steam.exe` (32-bit) and `steamhost64.exe`, the headless host for Valve's Windows Steam client"), `eahost-*.tzst` ("the EA launcher stand-in"), `rgschost-*.tzst` ("`Launcher.exe` (built as `rgscstub.exe`), `scpatch.dll`, `bink2w64.dll`, `SocialClubVulkanLayer.dll`, `SocialClubD3D12Renderer.dll`, the Rockstar Games Launcher stand-in and its in-game adapter"), `ubihost-*.tzst` (the Ubisoft Connect launcher stand-in).
- "Binary location: not in this repository and not in the APK. They are downloaded from `https://downloads.gamenative.app/` only when the user turns on the headless "Launch Steam Client" option or launches an EA, Rockstar or Ubisoft title".
- "Source location in repo: intentionally absent (maintained in separate private repositories, not committed here)".
- "License of the binaries as distributed: Proprietary — all rights reserved by the GameNative maintainers."
- "Each binary also refuses to run outside the `app.gamenative` package."
- "GameNative is complete without these helpers. They are not needed for the normal, light or ultra-light Steam client modes".

The same file's other closed parts (`libredirect.so`, the Steam Client Bootstrap Shim, the KGSL Allocation Shim, Samsung's Performance SDK at lines 577–583) are LED2's.

## GameNative's launch of a Rockstar title, by Steam Type, read 8 Dec

Read in GameNative `c1dc119eeb41a19a6a1616431e0855e0124d9482` (a blobless checkout of that commit) on 8 Dec 2026 by resume 28, to settle LEL1's open question: does GameNative put its Rockstar stand-in in place for a Rockstar title on route B (Valve's client, *Steam Type* Normal)? No:

- `app/src/main/java/app/gamenative/service/rockstar/RockstarLaunchSupport.kt` lines 34–39: `servedSteamLaunch` returns the game only `if (container.isLaunchHeadlessSteam || container.isLaunchBionicSteam)`, else `null`.
- `app/src/main/java/app/gamenative/utils/launchdependencies/RockstarHelperDependency.kt` line 14: for a Steam copy the helper (`rgschost`) is a launch dependency only when `servedSteamLaunch(...) != null`.
- `app/src/main/java/app/gamenative/ui/PluviaMain.kt` lines 3025–3027: `prepareLaunch` (download, Rockstar sign-in, token, stand-in) runs only for `servedLaunch(...)`, which for Steam is `servedSteamLaunch`.
- `app/src/main/java/com/winlator/container/Container.java` lines 457–459: `isLaunchHeadlessSteam()` is `launchRealSteam && STEAM_TYPE_HEADLESS.equals(steamType)`.
- `app/src/main/java/app/gamenative/ui/screen/xserver/XServerScreen.kt` lines 5554–5557: `else if (container.isLaunchRealSteam && !container.isLaunchHeadlessSteam)`, "Valve GUI client boots and starts the game itself": `steam.exe -silent -vgui -tcp -nobigpicture -nofriendsui -nochatui -nointro -applaunch $gameId`.
- `app/src/main/java/app/gamenative/ui/component/dialog/GeneralTab.kt` lines 475–509: the switch **Launch Steam Client** sets `launchRealSteam = true, launchBionicSteam = false`; its **Steam Type** list is Headless, Normal, Light, Ultra Light. `strings.xml` lines 977–978: the switch's subtitle, "Headless is recommended / Required for EA, Rockstar, Ubisoft and other launchers".
- `app/src/main/java/com/winlator/container/ContainerData.kt` line 41: `steamType` defaults to `STEAM_TYPE_HEADLESS`.
- `app/src/main/java/app/gamenative/gamefixes/`: no file names 271590 or 3240220; the Bionic Steam fixes are `STEAM_4320000.kt` and `STEAM_3602270.kt`.

## GameNative v1.4.2, read 8 Dec

Read in utkarshdalal/GameNative on 8 Dec 2026 by resume 28, after the source pool's PD265 ("GameNative released v1.4.2 (7 Dec 2026)"), in a blobless clone:

- `git ls-remote`: `refs/tags/v1.4.2` is `5e5103b20d92ba77490221592fa3bbcdd0bc09a7`; `refs/tags/v1.4.2-prerelease` is still `f674209e7dc2130f4f1495d51a1d7cb7da7550b1`; `refs/heads/master` was `eef4bd950027`.
- `git log -1 v1.4.2`: 7 Dec 2026, "bumped version code again for google play (#2582)".
- `git merge-base --is-ancestor`: `f674209` (the prerelease) is an ancestor of `v1.4.2`, 16 commits before it; so are `0cbeb24` (#2563), `27468b6` (#2562, "Wrapper driver: custom drivers load again on Samsung and Xiaomi"), `4e1ccf5` (#2564), `7230fa9` (#2569), `da25a41` (#2570) and `41de9fd` (#2567).
- `app/build.gradle.kts` at `v1.4.2`, lines 76–77: `versionCode = 30`, `versionName = "1.4.2"` (at `f674209`: `versionCode = 28`).
- `app/src/main/java/app/gamenative/db/PluviaDatabase.kt` at `v1.4.2`, line 75: `version = 31`.
- Not read: the release's assets and their SHA-256 (GitHub's release API answered 403 for this session).

