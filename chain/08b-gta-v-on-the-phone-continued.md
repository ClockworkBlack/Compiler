# Link 8, continued: GTA V on the phone: the launcher, then activation

The rest of [link 8](08-gta-v-on-the-phone.md), whose own file reached its budget on 8 December 2026. Its lines belong to link 8 and number on from that file's (`python3 kit/f7.py chain next 8`); the two files are one link, read in order. `f7 chain link 8` shows both.

## Data

| ID | Fact | Label | Source |
|---|---|---|---|
| D8.49 | Show CD key (patch 0004) ran on the phone on 3 Dec, in GameNative-F7-3686bc9 (the only F7 APK signed by then), and answered *Could not get the CD key: CancellationException*. JavaSteam cancels a request Steam has not answered within 10 s (`AsyncJobSingle.setFailed` on timeout); a refusal would read `Fail`. So Steam did not answer the app, and the run says nothing about the key; why (the app not signed in at that moment, or Steam ignoring this client) is unknown | [F7] (the owner's phone); [doc] (JavaSteam's timeout, read in its `gamenative-latest` branch) | [GameNative patches](../kit/gamenative/README.md), "How they were checked" (added 3 Dec) |
| D8.50 | Route C, 3 Dec: with `steam.cfg` replaced, Valve's December 2022 client updated itself to manifest version 1769731672 (updater built 29 January 2026), restarted with the same `-applaunch 271590` arguments, verified its files and was still running 2½ minutes later, but showed *steamwebhelper, a critical Steam component, is not responding*; `content_log.txt` and `gameprocess_log.txt` got no new lines, so it reached neither the download nor the launch. Likely, not confirmed: the new client waits on its web interface, perhaps for a sign-in that GameNative's automatic sign-in, made for the 2022 client, does not give | [F7] (the owner's phone; the logs are not stored); [inferred] (the reason) | [FULL-STEAM.md](../kit/gamenative/FULL-STEAM.md), "C. No build" (its result of 3 December) |
| D8.51 | GameNative's crowd telemetry for GTA V Enhanced on the Galaxy Z Fold7: rated Works on 83 sessions, 63 % "playable" (over 60 s at 15 fps or better), median 59 fps, in the 180 days to 5 Dec; then 120 sessions, 60 %, median 59, still Works, to 6 Dec. Other owners' phones; settings and drivers unknown | [F7] (other owners' Fold 7s, crowd telemetry, uncontrolled; not the owner's phone) | https://gamenative.app/will-it-run/game/grand-theft-auto-v-enhanced/ (not reachable from here); [DIGEST](../research/pool/DIGEST.md), "6 December 2026" |

## Logic

| ID | From | Therefore |
|---|---|---|
| L8.20 | D8.50, L8.17, O8.1 | Route C got the update but not the launch: a current Valve client runs under F7 Wine 7013, which answers half of O8.1, but it stops at its web helper before any download, so whether it gets the CDN auth token is still unknown. Next is the dialog's own *Restart Steam with GPU Acceleration disabled*, and a sign-in by hand if a window asks, before route B [inferred] |
| L8.21 | D8.51, D7.45, D7.13, D7.32, D8.48, D12.76 | GameNative has started GTA V Enhanced for other owners: 120 Fold 7 sessions, 60 % over 60 s. So "never run" (D8.48) no longer holds, though nothing shows it reaching gameplay: a session counts launcher, menu and loading frames (D7.13). As sessions grew from about 57 to 67, 83 and 120, the median fell from 148 to 108, then 59, and settled just under GameNative's default 60 fps cap (D7.32, D12.76), which fits capped menu or launcher frames better than gameplay [inferred]; the Odin 3's median of 57 (D7.45) fits the same reading |

## Open items: the data still missing

| ID | The missing data | How to get it | Needs | We expect | It decides |
|---|---|---|---|---|---|
| O8.4 | Why Steam did not answer Show CD key | Show CD key again in the F7 app with `adb logcat` running, filtered for CD key, LegacyGameKey, AsyncJob and logged; look for `CD key request failed for app 271590` | phone, adb, the F7 app | The app was not yet signed in to Steam at that moment, as JavaSteam cancels only unanswered requests (D8.49); signed in, `Fail`, as `steam-cdkey` got (D8.10) [inferred] | B8.2: whether 0004 can show a key at all; its dialog should then say Steam did not answer, and wait longer |

## Where the detail is

| ID | Topic | Read | What is there |
|---|---|---|---|
| M8.1 | Valve's full client on the phone: the 2 Dec logs | [FULL-STEAM.md](../kit/gamenative/FULL-STEAM.md), "What the logging run showed" | Four findings read from the container's `bootstrap_log.txt`, `content_log.txt`, `gameprocess_log.txt` and `wine-events.log`; the only record of those logs. |
| M8.2 | Routes A and C | [FULL-STEAM.md](../kit/gamenative/FULL-STEAM.md), "Two ways past it" | Route A's result of 3 Dec, then route C's five steps: the file (its download link names the commit that added it; the adb line works without it), Import Files, the start, the logs to share, the undo. |
| M8.3 | Route B: GameNative F7 patch 0005 | [GameNative patch 0005](../kit/gamenative/patches/0005-Full-Steam-client-give-it-Steam-s-current-Steamworks.patch) | The live PICS fetch in `SteamService.kt` (10 s limit) and the real or stand-in `appmanifest_228980.acf` written in `SteamUtils.kt`, with its logcat line. |
| M8.4 | Rockstar's steps, and redeeming a key | [kit/gamenative README](../kit/gamenative/README.md), "Before asking Steam Support" | The menu path in Valve's client to the CD key, the verify-and-restart remedy, what the kit's two key tools cannot do; the next paragraph says where a key is redeemed in Rockstar's launcher. |
