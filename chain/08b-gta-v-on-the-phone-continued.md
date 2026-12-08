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

## Changed by later links

- D8.13 is replaced by D8.27, and L8.6 by L8.14: the probe's figures stand, on the set-up as recorded (the Wrapper with Turnip Gen8 V30; the file names no driver), so 12_0 is a Turnip result (L15.1, C15.1; the probe's numbers point to Turnip, D12.56), and which Turnip build only as recorded; V38 only after its own probe (S15.4). D8.24's 'the driver the probe used' is D8.27's set-up.
- D8.23 is partly replaced by D15.4: the probe's "ok" at 12_1 and 12_2 made no device, since VKD3D-Proton hands back its first (L15.6).
- L8.8's "which 0009 gives it alone" now reads "which 0009 by itself gives it and its service": the four TSO settings went to both programs and to nothing they start (D8.18).
- Grounds added: L8.8 gains L8.9 and D8.15 (the service's write faults); L8.9 gains D8.18 and D8.40; L8.11 gains D8.40 (0003 and 0005 were in the run that worked); L8.13 gains D8.39 and D8.29 (only GameNative has installed the copy). Every conclusion now has a From column: C8.1 rests on D8.9, D8.18 and L8.8, not on L8.2 (replaced); C8.3 not on D8.11 (withdrawn).
- New lines: D8.28 to D8.39 on Valve's full client (the 2 Dec logging run, route A, steam.cfg, patch 0005, the storage catch, -silent), D8.40 to D8.42 on the patches and Enhanced, L8.15 to L8.18, C8.6, S8.1 to S8.4, B8.1 to B8.4, O8.1 to O8.3 and M8.1 to M8.4. L8.18 ties L8.13 to the full client: on the phone it starts with -silent, so Rockstar's menu steps still need a computer. D8.22's APK has a successor with all five patches, so far signed only with the workflow's debug key (D8.36).
- Statuses: C8.2 adds that nobody upstream has reported or fixed the 433 bug (D13.36, D13.41) and that Wine 12.0-rc1 and its freeze start on 4 Dec, when only small fixes that name their bug or app go in, so 0001 can go in then or after 12.0 (D13.46, D13.48; it cited STATE.md before). C8.3 adds Valve's full client (L8.15, L8.18), the order of the routes and one Legacy start once Enhanced activates (D8.42). C8.4 names the probe's set-up (L8.14) and where the d3d12core.dll check shows (D8.41). C8.5 adds that 0011 also adds the prog.exe:tso form of WINE_F7_FEX_EXACT (D8.41).
- 3 Dec evening, from the exam and the other checkers: D8.43 (in 7006 the service answered none of the launcher's first three messages; in L8.8), D8.44 (the headless host starts the game with the same stand-in manifest; in L8.15 and B8.1), D8.45 (wincomponents stand in for the two depots, and VC++ 2012 has no "already run" mark; in B8.1) and D8.46 (Show CD key reports `Fail` as an error, so B8.2's proof, which gave the message for `OK` with no key, is corrected). D8.5 names the error and its caller; D8.38 adds Light and Ultra Light; D8.39 counts the four Normal runs of 1 Dec; D8.29 to D8.33 say they rest on FULL-STEAM.md's summary; S8.2 and S8.4 state their limits; B8.1 covers Light and Ultra Light; C8.6 and O8.3 name Enhanced (C8.4) as the GTA V route left; L8.17 and O8.2 give Legacy's size (D1.12); M8.2's link names a commit now.
- Round 4c: L8.9 gains D13.57, FEX's own words on TSO off (FEX `efe2bb7`, `Config.json.in`, `TSOEnabled`, read 3 Dec 2026): what the launcher runs show is what FEX warns of.
