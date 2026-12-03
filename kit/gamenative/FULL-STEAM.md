# GTA V Legacy: start it once through Valve's full Steam client, on the phone

**Goal.** Do on the Fold 7 what people with *Activation Required* say fixes it on a Windows PC: start GTA V Legacy once through Valve's full Steam client (not GameNative's headless host), with Rockstar's own launcher, then go back to the normal fast setup.

**Status (3 December 2026):**
- The logging run is done: two sessions on the evening of 2 December, official GameNative, F7 Wine 7013.
- Steam does not crash. It waits on a download it cannot authorise, so it never starts the game.
- GameNative patch 0005 removes the need for that download. Its APK, `GameNative-F7-51f07a6` (all five patches, side by side as `app.gamenative.f7`), built on 3 Dec (workflow run 47017894477) and is on `refs/builds/gamenative-f7` for signing. Not yet run on the phone.

## Be clear about the odds first

- Steam already answered `Fail` when asked for this account's Legacy CD key (`kit/tools/steam-cdkey`, 1 Dec). The full client asks the same server. **The Steam Support request stays the main route.**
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

### A. No build: wait longer (try first, about 15 minutes)

The controller-layout download got through after about 2 minutes, through a Steam cache server. The redistributables may do the same if Steam is given the time.
1. Start cool. GTA V's menu > **Edit container** > **General**: *Steam Type* **Normal**. Make sure the **Environment** tab has no `STEAMHOST_LAUNCH_PARAMS`. Save.
2. **Play**, then leave the phone alone for 15 minutes. A black screen is expected: `-silent` shows no Steam window.
3. Success looks like Rockstar's launcher appearing, then either the game or the **Rockstar Activation Code** screen.
4. Afterwards, share `content_log.txt` and `gameprocess_log.txt` again, and set *Steam Type* back to **Headless**.

If the session ends on its own before 15 minutes, note roughly when.

### B. The build: GameNative patch 0005

`patches/0005-Full-Steam-client-give-it-Steam-s-current-Steamworks.patch`, for *Steam Type* Normal only:
- **The stand-in manifest is the problem.** GameNative writes `appmanifest_228980.acf` with build 1 and no depots before every launch. That is what makes Valve's client download the redistributables.
- **What 0005 changes:**
  - it fetches app 228980 from Steam (PICS) at launch;
  - it writes Steam's current build id and the manifests of the depots GTA V uses;
  - it lists those depots under `SharedDepots` in GTA V's own manifest, as Steam does;
  - the client then sees the redistributables as up to date, and nothing is left to download.
- **Why skipping the download is safe:** GameNative already installs the same runtimes as wincomponents (`SteamRedistDepots.kt`). It also marks Steam's VC++ and DirectX install steps as already run (`SteamInstallScriptRegistry.kt`), so the missing installers are never needed.
- **Fallback:** without live Steam data (offline, error, 10 s timeout) it writes the old stand-in.
- **Not affected:** Headless and the other modes.

**The catch: storage.** The F7 build is a separate app (`app.gamenative.f7`) with its own storage. GTA V lives in the official app's private storage, which the F7 build cannot reach (README, "Why this is a setting and not an F7 build"). Using 0005 means downloading GTA V Legacy again inside GameNative F7, so try A first.

## The one-time start (A or B)

1. *Steam Type* **Normal**, no `STEAMHOST_LAUNCH_PARAMS`, FEXCore preset Performance.
   - F7 Wine 7013 needs `WINEDLLOVERRIDES=dxgi,d3d9,d3d10,d3d10_1,d3d10core,d3d11=b` for the launcher's window. The 2 December runs still had it set.
   - 7014 does the same through patch 0010, but the launcher has not been tested on 7014.
2. **Play**. Steam starts `PlayGTAV.exe`, which starts Rockstar's installed launcher. The launcher signs in and either starts the game (success) or shows **Rockstar Activation Code** again.
3. Either way, set *Steam Type* back to **Headless** afterwards. Remove `WINEDLLOVERRIDES` before playing, so the game keeps DXVK.

If the code screen comes back under the full client too, the phone has done everything a PC would. The block is then on Steam's side, and the Steam Support request is the only route left.
