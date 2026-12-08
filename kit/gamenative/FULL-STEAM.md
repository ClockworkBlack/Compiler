# GTA V Legacy: start it once through Valve's full Steam client, on the phone

> *Corrected 8 Dec 2026 (chain {{ours:L16.22}}, {{ours:C16.12}}, B16.1, O8.2):* `GameNative-F7-51f07a6` (below) is built on `c1dc119`, whose 20261127 wrapper archives most likely fail to load V30 on a Samsung phone (GameNative #2562): do not sign or test it. Route B needs patch 0005 rebuilt on GameNative's stable v1.4.2, `5e5103b` (`upstream_ref` `5e5103b20d92ba77490221592fa3bbcdd0bc09a7`), not on `f674209`, the prerelease. Route C ran on 3 Dec and stopped at *steamwebhelper is not responding* (chain {{ours:D8.50}}); its next step is in [STATE.md](../../research/STATE.md), open item 7.
>
> *Corrected 3 Dec 2026:* 7 statements below were overturned by later work; each is marked where it stands.

**Goal.** Do on the Fold 7 what people with *Activation Required* say fixes it on a Windows PC: start GTA V Legacy once through Valve's full Steam client (not GameNative's headless host), with Rockstar's own launcher, then go back to the normal fast setup. *Corrected 3 Dec 2026 ([README](README.md), "What is established"):* no source says a start through Steam on a PC clears this message; the one report (a Windows 11 PC) was cleared only by redeeming Steam's CD key in Rockstar's launcher. The reasons that stand: Rockstar Support's own steps need Legacy installed in Valve's client ([README](README.md), "Before asking Steam Support"), and, unproven, Valve's own `steam.exe` running next to Rockstar's launcher.

**Status (3 December 2026):**
- The logging run is done: two sessions on the evening of 2 December, official GameNative, F7 Wine 7013.
- Steam does not crash. It waits on a download it cannot authorise, so it never starts the game.
- GameNative patch 0005 removes the need for that download. Its APK, `GameNative-F7-51f07a6` (all five patches, side by side as `app.gamenative.f7`), built on 3 Dec (workflow run 47017894477); on 3 Dec `GameNative-F7-c0115b2` (0001–0004 and 0006, not 0005) took its place on `refs/builds/gamenative-f7` ([README](README.md), "Build"; chain D16.38). Not yet run on the phone. *Corrected 8 Dec 2026 (chain {{ours:L16.22}}):* sign neither: rebuild the five patches on `5e5103b` (the note at the top). *Corrected 3 Dec 2026 ([README](README.md), "How they were checked"):* 0005 is written to remove that download; whether Valve's client accepts its manifest and skips the download is untested.

## Be clear about the odds first

- Steam already answered `Fail` when asked for this account's Legacy CD key (`kit/tools/steam-cdkey`, 1 Dec). The full client asks the same server. **The Steam Support request stays the main route.** *Corrected 3 Dec 2026 ([STATE.md](../../research/STATE.md), GTA V Legacy row; [README](README.md), "Before asking Steam Support"):* Rockstar Support's own steps come first. With Legacy installed in Valve's client: **Library**, right-click the game, **Manage** › **CD Key**; if it is empty, **Properties...** › **Installed Files** › **Verify integrity of game files**, restart Steam and look again. Steam Support comes after those.
- What the full client might add is unproven: Valve's own `steam.exe` running next to Rockstar's launcher, as on a PC.
- One more warning sign from these logs: the full client's sign-in is not fully trusted by Steam. It logged `AppID 7 failed to update ownership ticket (Access Denied)`, and every download asked Steam for permission and was refused (see below). If Rockstar's launcher needs an ownership ticket from this client, it may hit the same refusal.

## What the logging run showed (Fold 7, 2 December)

From the container's `bootstrap_log.txt`, `content_log.txt`, `gameprocess_log.txt` and `Download/F7/wine-events.log`:

1. **Steam started and stayed up.** GameNative ran `steam.exe -silent -vgui -tcp ... -applaunch 271590 -nobattleye`. Valve's client, its web helpers and its driver queries all started. No process crashed (`wine-events.log`). Both content logs simply stop, about 2 minutes 10 seconds and 2 minutes 20 seconds after start, in the middle of the download. **Correction:** the earlier note "gone about two seconds later" does not hold for these runs.
2. **The client is old.** Its updater is from December 2022, and GameNative suppresses Steam's self-update (`Suppressing Steam update`, from `steam.cfg`).
3. **Steam will not start the game until the redistributables are up to date.**
   - It reads GameNative's stand-in `appmanifest_228980.acf` and marks *Steamworks Common Redistributables* `Update Required`.
   - GTA V depends on depots 228984 (VC++ 2012) and 228990 (DirectX June 2010). That is 114 MB to download.
   - GTA V itself only reaches `Update Queued`. `gameprocess_log.txt` has no entry for either session, so `PlayGTAV.exe` was never started.
4. **The download is refused.** Every attempt logs `AuthenticateDepotID (228984) - ERROR: Failed to get CDN auth token from Steam`.
   - Steam's controller-layout download (app 241100) went first and hit the same error six times.
   - After about 2 minutes it got its file from a Steam cache server instead.
   - The redistributables never got that far before the session ended.

## Two ways past it

### A. No build: wait longer (tried 3 December: stuck)

The session ran about 29 minutes. Every 20 s the redistributables download (depot 228984) got `Failed to get CDN auth token from Steam`. Unlike the controller-layout download, it never fell back to a Steam cache server. After about 19 minutes Steam gave up (`AppID 228980 update canceled : ... (Connection timeout)`) and took GTA V off its schedule (`AppID 271590 ... removed from schedule (result Suspended)`), so the game was never started. It then retried the download with the same refusal until the session ended. Waiting does not help.

### C. No build: let Valve's client update itself (next, about 15 minutes)

The full client GameNative ships for *Normal* is from December 2022. GameNative's own `bootstrap_log.txt` shows it was put in place on purpose, over a newer one (`-overridepackageurl .../dec2022steam`). Steam is kept from updating it by `C:\Program Files (x86)\Steam\steam.cfg` (`BootStrapperInhibitAll=Enable`). GameNative writes that file only when it is missing (`SteamUtils.restoreSteamApi`), and does not re-extract the client while `steam.exe` exists, so a replaced `steam.cfg` stays. A current client may get the download permission the old one is refused. Whether it runs under F7 Wine is unknown, though GameNative's headless mode already runs a September 2026 Valve client.

1. Get the file into the phone's Download folder. Either open https://raw.githubusercontent.com/ClockworkBlack/Compiler/0b2fe6da85b1f37bb235cc1cbbd4c7587b6aae65/kit/gamenative/steam-cfg/disable/steam.cfg (*changed 3 Dec 2026:* the link names the commit that added the file, not a session branch that may be deleted; if it ever stops opening, use the adb line) in Chrome on the phone and use ⋮ › Download (in My Files, rename it to exactly `steam.cfg` if it arrived as `steam.cfg.txt` or `steam (1).cfg`), or on the Chromebook, with wireless debugging connected:
   `adb shell 'echo BootStrapperInhibitAll=Disable > /sdcard/Download/steam.cfg'`
2. GTA V's menu > **Import Files**: pick `Download/steam.cfg`. As the folder, choose `C:\Program Files (x86)\Steam`. Tick **Replace existing files**, then import.
3. *Steam Type* **Normal**, no `STEAMHOST_LAUNCH_PARAMS`, FEXCore preset Performance, F7 Wine 7013 with `WINEDLLOVERRIDES` as before. **Play**, then leave it 15 minutes.
   - Steam first downloads and installs its update (a few hundred MB), then restarts itself. GameNative may end the session at that restart. If it does, press **Play** again: the update stays installed.
4. Share `bootstrap_log.txt` (shows the update and the new client's version) and `content_log.txt`.
5. **To undo:** set *Steam Type* to **Headless** and start once. GameNative then removes the client files and puts its own back, and returning to Normal re-extracts the December 2022 client. Then import `kit/gamenative/steam-cfg/enable/steam.cfg` (`BootStrapperInhibitAll=Enable`) the same way.

**Result of C (3 December):**
- **The update worked.** `bootstrap_log.txt` shows the December 2022 client downloading and installing manifest version 1769731672 (updater built 29 January 2026). Steam restarted itself with the same `-applaunch 271590` arguments, verified its files, and was still running 2½ minutes later (its background update check found nothing newer).
- **But the new client never reached its download or launch step.** `content_log.txt` and `gameprocess_log.txt` have no new lines at all. Instead Steam showed *steamwebhelper, a critical Steam component, is not responding*.
- **Likely reason (not confirmed):** the new client is waiting on its web interface, possibly to show a sign-in. GameNative's automatic sign-in was prepared for the 2022 client. `connection_log.txt` would show whether it signed in.
- **Next:** the dialog's own *Restart Steam with GPU Acceleration disabled*. Then, if a Steam sign-in window appears, sign in by hand (password, then approve in the Steam app). A real sign-in in Valve's own client is what a PC does, and it may also clear the refused download permission.

### B. The build: GameNative patch 0005

`patches/0005-Full-Steam-client-give-it-Steam-s-current-Steamworks.patch`, for *Steam Type* Normal, Light and Ultra Light (*corrected 3 Dec 2026:* all three start the same full client, `steam.exe -silent -vgui -tcp ... -applaunch`, and 0005 acts whenever real Steam runs without the headless host; `XServerScreen.kt` and `Container.java` at v1.4.1; chain D8.36):
- **The stand-in manifest is the problem.** GameNative writes `appmanifest_228980.acf` with build 1 and no depots before every launch. That is what makes Valve's client download the redistributables.
- **What 0005 changes:**
  - it fetches app 228980 from Steam (PICS) at launch;
  - it writes Steam's current build id and the manifests of the depots GTA V uses;
  - it lists those depots under `SharedDepots` in GTA V's own manifest, as Steam does;
  - the client then sees the redistributables as up to date, and nothing is left to download.
- **Why skipping the download is safe:** GameNative already installs the same runtimes as wincomponents (`SteamRedistDepots.kt`). It also marks Steam's VC++ and DirectX install steps as already run (`SteamInstallScriptRegistry.kt`), so the missing installers are never needed. *Corrected 3 Dec 2026 (GameNative `c1dc119`: `SteamRedistDepots.kt` lines 15–28, `SteamInstallScriptRegistry.kt` lines 21–22, 86–103 and 126–139; the same at v1.4.1; chain D8.45):* at every start of a Steam game GameNative turns on the matching wincomponents (228984 → `vcrun2012`, 228990 → `direct3d` and `xaudio`). It writes Steam's "already run" marks for DirectX June 2010, .NET 4.8 and VC++ 2008, 2010 and 2013–2022, and for the redistributable steps in the game's own install scripts. It writes none for VC++ 2012, depot 228984's runtime, so whether Valve's client tries VC++ 2012's install step at the first **Play** is untested.
- **Fallback:** without live Steam data (offline, error, 10 s timeout) it writes the old stand-in.
- **Not affected:** Headless, and containers that do not run real Steam. *Corrected 3 Dec 2026 (chain D8.36):* this said "Headless and the other modes", but Light and Ultra Light start the same full client as Normal, so 0005 acts there too.

**The catch: storage.** The F7 build is a separate app (`app.gamenative.f7`) with its own storage. GTA V lives in the official app's private storage, which the F7 build cannot reach (README, "Why this is a setting and not an F7 build"). Using 0005 means downloading GTA V Legacy again inside GameNative F7, so try C first.

**A second catch: games in the F7 app.** GameNative's code (read at `c1dc119`, 3 Dec) writes `/data/data/app.gamenative` in four places: the controller's gamepad files, DXVK's state cache, drive E: and the media-converter files. No F7 patch changes them, and the workflow's own comment says games are not expected to run right in the side-by-side build. So before downloading GTA V there, get a small game running in GameNative F7. *Added 3 Dec 2026 (chain D16.31, O16.6).*

## The one-time start (C or B)

1. *Steam Type* **Normal**, no `STEAMHOST_LAUNCH_PARAMS`, FEXCore preset Performance.
   - F7 Wine 7013 needs `WINEDLLOVERRIDES=dxgi,d3d9,d3d10,d3d10_1,d3d10core,d3d11=b` for the launcher's window. The 2 December runs still had it set.
   - 7014 does the same through patch 0010, but the launcher has not been tested on 7014.
2. **Play**. Steam starts `PlayGTAV.exe`, which starts Rockstar's installed launcher. The launcher signs in and either starts the game (success) or shows **Rockstar Activation Code** again.
3. Either way, set *Steam Type* back to **Headless** afterwards. Remove `WINEDLLOVERRIDES` before playing, so the game keeps DXVK.

If the code screen comes back under the full client too, the phone has done everything a PC would. The block is then on Steam's side, and the Steam Support request is the only route left. *Corrected 3 Dec 2026 ([README](README.md), "Before asking Steam Support"):* not everything. Rockstar's own steps (see "Be clear about the odds first") are not part of this start, because GameNative starts the client with `-silent`, straight into the game. Steam Support comes after those steps.
