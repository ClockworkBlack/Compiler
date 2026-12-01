# Report for GameNative: GTA V Legacy (Steam) stops at "Activation Required" on an account that has no Steam CD key

A report ready to file at <https://github.com/utkarshdalal/GameNative/issues>. It has not been filed. Add your device and GameNative version at the top, and attach your own log with the sign-in codes removed (the `authCode` and `loginGuid` values in the `Rockstar sign-in:` lines).

An earlier draft of this report blamed an unredeemed Steam CD key. That was wrong for this account: Steam has no key for it (see *The account*).

---

**Title:** Rockstar stand-in: GTA V Legacy (Steam) stops at "Activation Required" although the title validation returns 200 (account without a Steam CD key)

**Version and device:** GameNative 1.4.1 (Rockstar helper 20261123.2), Headless Steam, Galaxy Z Fold7 (SM-F966U1), Android 17.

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

**Related, same device**

With *Steam Type* **Normal** on the same container, the Steam client logs on, starts updating Steamworks Common Redistributables (app 228980, depots 228984 and 228990) and is gone about two seconds later with no shutdown line in `bootstrap_log.txt`; GameNative logs `gamescopereaper: No guest process left. Ending session.` Four runs, the same point each time.
