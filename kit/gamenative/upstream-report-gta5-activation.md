# Report for GameNative: GTA V Legacy (Steam) stops at "Activation Required" on an account that has no Steam CD key

A report ready to file at <https://github.com/utkarshdalal/GameNative/issues>. It has not been filed. Add your device and GameNative version at the top, and attach your own log with the sign-in codes removed (the `authCode` and `loginGuid` values in the `Rockstar sign-in:` lines).

An earlier draft of this report blamed an unredeemed Steam CD key. That was wrong for this account: Steam has no key for it (see *The account*).

---

**Title:** Rockstar stand-in: GTA V Legacy (Steam) stops at "Activation Required" although the title validation returns 200 (account without a Steam CD key)

**Version and device:** GameNative 1.4.1 (Rockstar helper 20261123.2), Headless Steam, Galaxy Z Fold7 (SM-F966U1), Android 16 (SDK 36; the phone's own logs of 1 Dec 2026).

**What happens**

GTA V Legacy (Steam app 271590) starts, shows *Activation Required. Please activate Grand Theft Auto V for <Rockstar name>*, and exits after a minute or two. The Rockstar sign-in window opens again on every launch, because the stand-in leaves its `needs-title-activation` marker each time.

The log shows the stand-in doing everything it has:

```
Rockstar sign-in: resuming the saved session for the title activation
Rockstar sign-in: account is linked to Steam; matches the current Steam account: true
Rockstar sign-in: validating the Steam account for the title (app 271590)
Rockstar sign-in: title validation -> 200 {"authCode":null,"loginGuid":"...","canLinkAccount":false,"validatingExternalAndLoggedInUser":true}
RockstarCloud: GetCloudSaveManifest returned Status=0: ... <Error Code="NotAllowed" CodeEx="TitleAccessToken" ...
```

So the account is signed in, the right Steam account is linked, the title validation returns 200, and Rockstar still refuses the title access token. The same lines repeat on every launch, on 30 November and 1 December.

**The account**

- The Steam licence is a November 2026 purchase of *Grand Theft Auto V Enhanced*, which includes GTA V Legacy. The game has never been started on Windows.
- Steam holds **no CD key** for it: `ClientGetLegacyGameKey` answers `Fail` for 271590 and for 3240220, asked with the owning account signed in. So the fix some Windows users report for this message (copy the key from Manage > CD keys, Redeem Code in the Rockstar Games Launcher) does not exist for this account.
- The Rockstar account is linked to that Steam account (the `account is linked to Steam` line above).

**What this suggests**

For a copy that was never started through Rockstar's own launcher, `validateExternalAndLoggedInUser` answering 200 is not enough for Rockstar to grant the title. People with the same message report that one start through Steam on a PC clears it, so the genuine launcher does something on a first start that the stand-in does not. The comment in `PluviaMain.kt` says minting from Steam ownership was tried and refused by the server; this account may be the case that needs it, or a step next to it.

**What would help**

1. Tell the user what the message means. Today the sign-in window reopens on every launch and nothing says that the stand-in cannot activate this copy.
2. A way to start the game once through Rockstar's own launcher without leaving GameNative: a container switch that drops `-forceLauncherPath ... -skipInstallers` from `STEAMHOST_LAUNCH_PARAMS`, so `PlayGTAV.exe` installs and starts the genuine launcher next to headless Steam. Today a container environment variable named `STEAMHOST_LAUNCH_PARAMS` already does this, because `envVars.putAll(container.envVars)` runs after `getWineStartCommand(...)` in `XServerScreen.kt`; whether the genuine launcher runs under the arm64ec Proton builds has not been tried here.
3. Or the missing request in the stand-in, if you can see what the launcher sends on a first start of a Steam copy.

**Tried on the device: Rockstar's own launcher next to headless Steam (1 December 2026)**

Container variable `STEAMHOST_LAUNCH_PARAMS` replaces the stand-in's launch parameters (container variables are applied after GameNative's own). How far the genuine launcher (1.0.110.3150) gets on proton-11.0-2-arm64ec-13:

1. `STEAMHOST_LAUNCH_PARAMS=-nobattleye`: `PlayGTAV.exe` runs Rockstar's installer from `Redistributables`. It places the launcher, then `RockstarService.exe uninstall` exits with 0xC0000005 (installer_log.txt) and the installer reports *make sure all instances of the Rockstar Games Launcher have been closed*.
2. After a container reset, with FEXCore preset **Denuvo** and `STEAMHOST_LAUNCH_PARAMS=-forceLauncherPath "C:\Program Files\Rockstar Games\Launcher\Launcher.exe" -skipInstallers -nobattleye`: `RockstarService.exe install` and `start` exit 0 and the service runs. (Reset and preset changed together; which one cured the crash is not separated.)
3. The launcher then aborts: `Call ... to unimplemented function d3d10_1.dll.D3D10CreateDevice1`, called from builtin `d2d1.dll` with DXVK's `d3d10_1.dll` loaded. `WINEDLLOVERRIDES=dxgi,d3d9,d3d10,d3d10_1,d3d10core,d3d11=b` gets past it (GameNative already does this for `SocialClubHelper.exe` only) and the launcher window shows *Connecting to Rockstar Games Services*.
4. It stays there. launcher.log: `Connected to service`, `Handshake with service timed out. Setting message protocol to version 0` after 0.5 s, transactions time out after 30 s, `Service reports allocation failure: 2097152 bytes`, `Failed to allocate shared memory`, error 159 *Failed to connect to the Rockstar Games Library Service*. service_log.txt, for every message: `Last error: 433 (0x1b1)` (usually twice), then `Unhandled message.`
5. Wine traces of the service's pipe thread for one message: `WinVerifyTrust` on `Launcher.exe` returns 0 (about 0.3 to 0.5 s, it reads the whole file), then a walk over all processes (`NtQueryInformationProcess` class 0x2b on each, plus classes 0x1e, 0x1f and 0x0c on itself), then the rejection. With `+file,+volume,+mountmgr` no file, volume or mount-manager call fails in that window, so the 433 does not come from a path or drive lookup. The service process also calls `RtlInitializeExtendedContext2` about 11,000 times a second.
6. No change from: Wine debug output off, Display Server X11 instead of Gamescope.

So the remaining blocker is inside the service's check of its caller on this Wine/FEX build, not a container setting.

**Cause in Wine.** `433` is `ERROR_NO_SUCH_DEVICE`. `PlayGTAV.exe` starts the launcher with an all-lowercase path, so the launcher's image name begins `c:`. `QueryFullProcessImageNameW(PROCESS_NAME_NATIVE)` (and `GetProcessImageFileNameW`) in Wine's kernelbase only converts an image name that begins with an uppercase drive letter and fails with `STATUS_NO_SUCH_DEVICE` otherwise; Windows converts either. The service asks for that name about its pipe client, so it rejects every message. The same check is in upstream Wine. A patch with a conformance test, an event log for these failures, and a build of proton-11.0-2 arm64ec carrying them are in the Compiler repository's `kit/wine` (patch `0001` is the fix; it applies to `proton-11.0-2-20261120`).

**Related, same device**

With *Steam Type* **Normal** on the same container, the Steam client logs on, starts updating Steamworks Common Redistributables (app 228980, depots 228984 and 228990) and is gone about two seconds later with no shutdown line in `bootstrap_log.txt`; GameNative logs `gamescopereaper: No guest process left. Ending session.` Four runs, the same point each time.
