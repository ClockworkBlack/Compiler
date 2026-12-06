# Reports for GameNative: Rockstar's own launcher under the arm64ec Proton, and "Activation Required" for GTA V Legacy

> *Corrected 3 Dec 2026:* 3 statements below were overturned by later work; each is marked where it stands. *Corrected 4 Dec 2026:* where to send them (below).

Two reports ready to send to GameNative. **Neither has been sent.** *Corrected 4 Dec 2026 (GameNative's README at `4e1ccf5`, "Support"):* GameNative closes GitHub issues automatically and asks for reports on its [Discord server](https://discord.gg/2hKv4VfZfE), so send them there, not to the GitHub issue page this file first named. Its [GameNative/gamenative-compat](https://github.com/GameNative/gamenative-compat) issues are written each night from usage data, not by hand. For a code change, its README asks to message them for the **#development** channel. Issue A also has a one-line fix to offer: `Launcher.exe` is missing from `FEXCoreManager.java`'s list of programs with their own FEX settings (read at `4e1ccf5`; GameNative puts its stand-in in `Launcher.exe`'s place, so only the real launcher, started through `STEAMHOST_LAUNCH_PARAMS`, misses them). Before sending, check that the version and device line is still true, and attach your own log with the sign-in codes removed (the `authCode` and `loginGuid` values in the `Rockstar sign-in:` lines).

What changed since earlier drafts:
- The first draft blamed an unredeemed Steam CD key. That is wrong for this account: Steam has no key for it.
- The second draft blamed Wine's error 433. That was a real Wine bug and its fix was needed, but it was not enough: the launcher only connected once it ran with FEX's exact memory-ordering settings itself (issue A). *Corrected 3 Dec 2026 (issue A, item 4):* that its fix was needed is untested; in the build that worked, patch `0005`'s upper-case drive letters keep the 433 path from being reached.
- Rockstar's own launcher has since run under GameNative's Proton with the patches below. It asks for an activation code too, so activation is not something the stand-in is failing to do (issue B).
- The third draft said the service ran on FEX's defaults because `services.exe` drops the FEX variables. Wine keeps the three that point FEX at its configuration files, so the service most likely ran on GameNative's own per-program file for it, which already holds Stability's values (corrected 3 December 2026; issue A, item 1).

The full device runs are in [`../wine/README.md`](../wine/README.md) ("Device results") and in [`README.md`](README.md) ("GTA V Legacy: Activation Required").

**Version and device (both issues):** GameNative 1.4.1 (Rockstar helper 20261123.2), Headless Steam, Galaxy Z Fold7 (SM-F966U1), Android 16 (SDK 36; the phone's own logs of 1 Dec 2026). Proton: proton-11.0-2-arm64ec-13, and builds of it with the patches below. *Corrected 3 Dec 2026 ([`../wine/README.md`](../wine/README.md); [report 13, Wine and Proton, 02](../../research/13-wine-proton/02-open-questions-answered.md#9-proton-wine-prs-142-and-122-and-what-f7-wine-is-built-from), question 9):* the patched builds (F7 Wine 7001–7014) are not builds of `-13`. They start at GameNative/proton-wine `a23e5548d1`, where the tag `proton-11.0-2-20261120` points. GameNative built its 20261120 release, the default `proton-11.0-2-arm64ec-13`, one commit later from `63a44331fa`, which adds PR #142 (semaphore recycling), so the patched builds lack #142.

---

## Issue A

**Title:** Rockstar Games Launcher under arm64ec Proton: `Launcher.exe` needs FEX's TSO settings and Wine's own Direct3D

**Summary.** Rockstar's own launcher (1.0.110.3150), started next to headless Steam, gets from install to sign-in and its entitlement check on an Adreno 830 phone. It takes FEX's TSO settings for `Launcher.exe` alone (a container setting gives them to every program, which is too slow), Wine's own Direct3D for its window (a container setting can do that, at the game's cost) and a Wine fix. What the service needs beyond GameNative's own settings for it was not separated.

**How to reach the genuine launcher today.** A container environment variable `STEAMHOST_LAUNCH_PARAMS` replaces the stand-in's launch parameters. It works because `envVars.putAll(container.envVars)` runs after `getWineStartCommand(...)` in `XServerScreen.kt` (the same order at v1.4.1 and at `c1dc119`).
1. `-nobattleye` makes `PlayGTAV.exe` install the launcher from the game's `Redistributables` folder.
2. `-forceLauncherPath "C:\Program Files\Rockstar Games\Launcher\Launcher.exe" -skipInstallers -nobattleye` then starts it.

**What it needed**

1. **The service: what it ran with.**
   - `RockstarService.exe` is started by Wine's `services.exe`, which gives services a fresh environment. On this phone the service's process-start events showed none of the container's variables and only three `FEX_*` ones. `services.exe` keeps exactly three (`FEX_APP_DATA_LOCATION`, `FEX_APP_CONFIG_LOCATION`, `FEX_APP_CONFIG`; `programs/services/services.c`), so that a service still finds FEX's configuration files.
   - GameNative writes a per-program FEX file for `RockstarService.exe` with Stability's values (`FEXCoreManager.java`), and with an arm64ec Wine it puts the preset's TSO, x87 and Multiblock options in the container's FEX `Config.json`, not in variables (`BionicProgramLauncherComponent.java`, v1.4.1). So the service most likely ran on those values from the start (read in the code, not measured). What it did not get are the preset's other variables, such as Denuvo's `FEX_SMCCHECKS=full`.
   - In a run with its system calls traced, each launcher message took the service about 450 ms, most of it in self-modifying-code write faults, against the launcher's handshake limit of about 500 ms. Passing every `FEX_*` variable on to services (our patch `0006`) gave it `FEX_SMCCHECKS=full`, and the launcher still failed, so those faults were not the blocker.
   - Variables passed on that way rank above the per-program file, so the build that worked also gives services Stability's values as variables (patch `0008`). Whether the service needs either change was not tested: no run gave the launcher TSO while the service was left as GameNative starts it.

2. **`Launcher.exe` needs the four TSO settings.** It is not in the `FEXCoreManager` list.
   - With TSO only in the service (Stability's values for services, the Performance preset for everything else), the handshake still timed out. `FEX_X87REDUCEDPRECISION=0` or `FEX_MULTIBLOCK=0` for every program did not help, nor did the Denuvo preset; `FEX_TSOENABLED`, `FEX_VECTORTSOENABLED`, `FEX_MEMCPYSETTSOENABLED` and `FEX_HALFBARRIERTSOENABLED` = 1 did.
   - With TSO for *everything* (the Stability preset, or those four variables for the whole container), the launcher's CEF browser helpers started too slowly: *Timed out waiting for browser window* after 30 s.
   - **What worked:** TSO for `Launcher.exe` and `RockstarService.exe` only, with the programs they start going back to the container's preset. On the Performance preset the Social Club window then loads in about 40 s, inside its limit.

3. **`Launcher.exe` needs Wine's own Direct3D 10.1.**
   - With DXVK's `d3d10_1.dll` loaded, it aborts with `Call ... to unimplemented function d3d10_1.dll.D3D10CreateDevice1`, called from Wine's builtin `d2d1.dll`.
   - GameNative already sets builtin `dxgi`, `d3d9`, `d3d10`, `d3d10_1`, `d3d10core` and `d3d11` for `SocialClubHelper.exe` (`WineUtils.java`, `AppDefaults\SocialClubHelper.exe\DllOverrides`). The same `AppDefaults` entry for `Launcher.exe` should fix it (not tested; our patch `0010` does the same in Wine's loader and has not run with the launcher yet).
   - A container-wide `WINEDLLOVERRIDES` also works (the run that worked used it), but it takes DXVK and vkd3d-proton away from the game.

4. **Wine bug, also in upstream Wine:** `QueryFullProcessImageNameW(PROCESS_NAME_NATIVE)` (and `GetProcessImageFileNameW`) fails with `ERROR_NO_SUCH_DEVICE` (433) for a process whose image name starts with a lowercase drive letter. Windows accepts either case.
   - `PlayGTAV.exe` starts the launcher as `c:\program files\rockstar games\launcher\launcher.exe`. The service asks this about its pipe client, so `service_log.txt` showed `Last error: 433` for every message.
   - A fix with a conformance test is patch `0001` in the Compiler repository's `kit/wine/patches`.
   - Fixing it removed the 433, but the service still dropped every message until item 2. The build that worked also reports image names with an upper-case drive letter, as Windows does (patch `0005`), so there the 433 path is no longer reached; whether the 433 matters once item 2 is in place was not tested.

With items 2 and 4 from the patches of build 7013, item 3 from the container-wide `WINEDLLOVERRIDES`, the service as in item 1, the Performance preset and no `FEX_*` container variables, `launcher.log` shows:
- *Handshake received from service*;
- shared memory mapped, folder permissions verified;
- sign-in, *Attempting Steam launch*;
- `GTA5.exe` 1.0.3889.0 up to date;
- `GetTitleAccessToken2` 200 and `GetEntitlementBlock` 200.

Then it shows Rockstar's activation code screen (issue B).

**Ruled out on the way:**
- The signature check. The service only uses `WinVerifyTrust`'s result, which was already 0.
- The self-modifying-code checks (`FEX_SMCCHECKS=full` for the service, item 1).
- Display Server X11 against Gamescope.
- Wine debug output.

**For the record, the order of the device runs**:
1. The second installer run's `RockstarService.exe uninstall` crashed with 0xC0000005 (the first had installed the launcher and its service, then waited on a service that could not start).
2. After a container reset and the Denuvo preset, `install` and `start` exit 0. Which of the two cured the crash was not separated.
3. The `D3D10CreateDevice1` abort; from the next run on, the container-wide `WINEDLLOVERRIDES` of item 3.
4. *Connecting to Rockstar Games Services* with `Handshake with service timed out` after 0.5 s, `Service reports allocation failure: 2097152 bytes`, and error 159.
5. Fix 4, then the service changes of item 1, then item 2: first with TSO for everything, then for the launcher and its service alone.

The patches, as a reference, in `kit/wine/patches` against GameNative/proton-wine `proton-11.0-2-20261120`: `0009` (item 2), `0001` (item 4), `0006` and `0008` (item 1). The build that worked (7013) also had `0003` (faster SHA-256) and `0005` (item 4), whose need was not tested, and diagnostic patches. `0010` (item 3, in Wine's loader) came later and has not run with the launcher yet.

---

## Issue B

**Title:** GTA V Legacy (Steam): "Activation Required" on an account with no Steam CD key; Rockstar's own launcher asks for an activation code too

**What happens.** GTA V Legacy (Steam app 271590) starts, shows *Activation Required. Please activate Grand Theft Auto V for <Rockstar name>*, and exits after a minute or two. The Rockstar sign-in window opens again on every launch, because the stand-in leaves its `needs-title-activation` marker each time. The log:

```
Rockstar sign-in: resuming the saved session for the title activation
Rockstar sign-in: account is linked to Steam; matches the current Steam account: true
Rockstar sign-in: validating the Steam account for the title (app 271590)
Rockstar sign-in: title validation -> 200 {"authCode":null,"loginGuid":"...","canLinkAccount":false,"validatingExternalAndLoggedInUser":true}
RockstarCloud: GetCloudSaveManifest returned Status=0: ... <Error Code="NotAllowed" CodeEx="TitleAccessToken" ...
```

The same lines repeat on every launch, on 30 November and 1 December.

**The account**
- The Steam licence is a November 2026 purchase of *Grand Theft Auto V Enhanced*, which includes Legacy. The game has never been started on Windows.
- Steam holds **no CD key** for it. `ClientGetLegacyGameKey` answers `Fail` for 271590 and for 3240220, asked with the owning account signed in.
- The Rockstar account is linked to that Steam account.

**Rockstar's own launcher gives the same answer.** Run as in issue A, signed in and started by Steam, the genuine launcher gets `GetEntitlementBlock` 200, then logs *Showing code redemption screen...* and shows **Rockstar Activation Code**. So the stand-in is not missing a request the launcher would send: Rockstar has not granted this account the title.

Steam's public app information fits that:
- Legacy (271590) has `showcdkeyinmenu` 1, so a Steam copy is activated with the CD key Steam holds for it.
- Enhanced (3240220) has no CD key entry, so it should be activated by the Steam link alone. This has not been tried on this phone.

**What would help**
1. Tell the user what the message means. Today the sign-in window reopens on every launch, and nothing says the copy needs a key that the account does not have. A line such as "Rockstar has not activated this game for your account. A Steam copy of GTA V Legacy is activated with its CD key (Steam: Manage > CD keys); if Steam shows none, ask Steam Support for it" would save the hours this took.
2. Optionally, show the key where Steam has one. The request is JavaSteam's `SteamApps.getLegacyGameKey`. A sketch is patch `0004` in the Compiler repository's `kit/gamenative/patches`; it has not been run on a device.

---

## Related, same device (not part of either issue)

With *Steam Type* **Normal** on the same container, Valve's client signs in, marks Steamworks Common Redistributables (app 228980) *Update Required* because of GameNative's stand-in `appmanifest_228980.acf` (build 1, no depots), and queues GTA V behind it. The download of depots 228984 and 228990 is refused (`AuthenticateDepotID (228984) - ERROR: Failed to get CDN auth token from Steam`), so `PlayGTAV.exe` never starts. On 1 December the client seemed to quit about 2 s in; with F7 Wine 7013 on 2 December it stayed up over 2 minutes and nothing crashed. Details and a fix (writing Steam's current 228980 manifest for the full client) are in [`FULL-STEAM.md`](FULL-STEAM.md). *Corrected 3 Dec 2026 ([`FULL-STEAM.md`](FULL-STEAM.md)):* the logs show the refusal for depot 228984 only; no attempt at 228990 is recorded. Waiting does not help: on 3 December a 29-minute session was refused every 20 s, and after about 19 minutes Steam cancelled the update and took GTA V off its schedule. Next is letting the client update itself (route C, no build), then the patch.
