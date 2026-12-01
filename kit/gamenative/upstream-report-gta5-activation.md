# Report for GameNative: GTA V Legacy (Steam) stops at "Activation Required" on an account that never redeemed its Steam key

A report ready to file at <https://github.com/utkarshdalal/GameNative/issues>. It has not been filed. Add your device and GameNative version at the top, and attach your own log with the sign-in codes removed (the `authCode` and `loginGuid` values in the `Rockstar sign-in:` lines).

---

**Title:** Rockstar stand-in: GTA V Legacy (Steam) stops at "Activation Required" when the Steam CD key was never redeemed

**Version and device:** GameNative 1.4.1 (Rockstar helper 20261123.2), Headless Steam, Galaxy Z Fold7 (SM-F966U1), Android 17.

**What happens**

GTA V Legacy (Steam app 271590) starts, shows *Activation Required. Please activate Grand Theft Auto V for <Rockstar name>*, and exits after a minute or two. The Rockstar sign-in window opens again on every launch.

The log shows the stand-in doing everything it has:

```
Rockstar sign-in: account is linked to Steam; matches the current Steam account: true
Rockstar sign-in: validating the Steam account for the title (app 271590)
Rockstar sign-in: title validation -> 200 {"authCode":null,"loginGuid":"...","canLinkAccount":false,"validatingExternalAndLoggedInUser":true}
RockstarCloud: GetCloudSaveManifest returned Status=0: ... <Error Code="NotAllowed" CodeEx="TitleAccessToken" ...
```

So the account is signed in, the right Steam account is linked, the title validation returns 200, and Rockstar still refuses the title access token.

**The account**

The Steam licence is a November 2026 purchase of *Grand Theft Auto V Enhanced*, which includes GTA V Legacy. The game has never been started on Windows.

**Why**

GTA V Legacy on Steam still has a Steam CD key (app info for 271590: `showcdkeyinmenu=1`, `supportscdkeycopytoclipboard=1`), and that key is the copy's Rockstar Activation Code. On Windows the Rockstar Games Launcher redeems it on the linked Rockstar account. For this kind of purchase the mirror of Steam ownership does not grant the title by itself: a Steam discussion from 13 November 2026 describes the same message on Windows after buying GTA V Enhanced, fixed by copying the key from Manage > CD keys and using **Redeem Code** in the launcher (<https://steamcommunity.com/app/271590/discussions/0/571554545009975742>). That report also says Rockstar's activation web page refused the same key.

The stand-in has no step that redeems a key, so an account in this state cannot get past the message inside GameNative. People are told to start the game once on a PC, which works for the same reason.

**What would fix it in GameNative**

When the title is still missing after the entitlement scan and the title validation:

1. Ask Steam for the copy's key. The JavaSteam fork GameNative builds against already has it: `SteamApps.getLegacyGameKey(appId)` (`ClientGetLegacyGameKey`).
2. Redeem it the way the launcher's Redeem Code does. The launcher's service names include `entitlements.asmx/PreviewVoucherConsume` and `entitlements.asmx/ConsumeVoucher`. A key binds to one Rockstar account for good, so show the account and ask before the second call, as the launcher does.

Short of that, telling the user what the message means would already help: show the key and say it has to be redeemed in the Rockstar Games Launcher.

**A patch that covers the first half**

`kit/gamenative/patches/0004-show-steam-cd-key.patch` in <https://github.com/ClockworkBlack/Compiler> (branch `claude/fold7-research`) adds a **Show CD key** option to a Steam game's menu using `SteamApps.getLegacyGameKey`. It builds against `c1dc119`; it has not been run on a device yet.
