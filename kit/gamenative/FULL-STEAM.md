# GTA V Legacy: start it once through Valve's full Steam client, on the phone

**Goal.** Do on the Fold 7 what people with *Activation Required* say fixes it on a Windows PC: start GTA V Legacy once through Valve's full Steam client (not GameNative's headless host), with Rockstar's own launcher, then go back to the normal fast setup.

**Status (3 December 2026):** planned. One logging run on the phone decides which GameNative patch to build. Nothing below has run yet.

## Be clear about the odds first

- Steam already answered `Fail` when asked for this account's Legacy CD key (`kit/tools/steam-cdkey`, 1 Dec). The full client asks the same server, so it will most likely get the same answer. **The Steam Support request stays the main route. Send it now. Don't wait for this.**
- What the full client might add is unproven: Valve's own `steam.exe` running next to Rockstar's launcher, the way it does on a PC. The 7013 run used Valve's client files under GameNative's headless host. That host is not Valve's `steam.exe`. If Rockstar checks something only the full client provides, this is where it would show up. That is the whole case for trying, and nothing public says what Rockstar checks.

## What happens today with Steam Type Normal

GameNative's *Normal* mode starts Valve's client as `steam.exe -silent -vgui -tcp -nobigpicture -nofriendsui -nochatui -nointro -applaunch 271590` (`XServerScreen.kt`, `c1dc119`). That is the PC route: Steam starts `PlayGTAV.exe` with its own arguments, without the `-forceLauncherPath` stand-in. `PlayGTAV.exe` then uses the Rockstar launcher already installed in the container.

On the phone (1 Dec, 4 runs) Steam signed in, started updating **Steamworks Common Redistributables** (app 228980, depots 228984 = VC++ 2012 and 228990 = DirectX June 2010) and was gone about 2 s later. No shutdown line appeared, and GameNative ended the session (`No guest process left`).

**Likely cause (from GameNative's source, not yet confirmed on the phone):**
- Before every launch, GameNative writes a stand-in `steamapps/appmanifest_228980.acf` with `buildid` `"1"` and no installed depots (`SteamUtils.createAppManifest`).
- The headless host never looks at that file. Valve's full client does: it sees a redistributables app at build 1 with none of the depots GTA V depends on, so it must update it before starting the game.
- That update ends by running Steam's install scripts for VC++ 2012 and DirectX. GameNative normally never lets those installers run (`RedistInstallerExtractor.kt`: "The installer is never run").
- So either the download or the installer step takes Steam down. Which one decides the patch.

## Step 1: one logging run on the phone (about 10 minutes, no new build)

Use the official GameNative and the F7 Wine build already imported (7014, or 7013). F7 Wine writes every process start and crash, with its address, to `Download/F7/wine-events.log`. The 1 December Normal runs did not have that log.

1. Start cool. Unplug, connect wireless debugging from the Chromebook.
2. GTA V's menu > **Edit container**:
   - **General**: *Launch Steam Client* on, *Steam Type* **Normal**.
   - **Environment**: delete `STEAMHOST_LAUNCH_PARAMS` if it is there. That variable only matters to the headless host. Leave everything else as in the working 7013 run (FEXCore preset Performance).
   - Save.
3. **Play**. Wait until GameNative closes the session, or 2 minutes.
4. Share these files (they are in the container's Steam folder, `C:\Program Files (x86)\Steam\logs\`, the same folder `gameprocess_log.txt` came from):
   - `content_log.txt` (the most important one: it shows how far the 228980 update got);
   - `bootstrap_log.txt`, `stderr.txt` if it exists, `gameprocess_log.txt`;
   - `Download/F7/wine-events.log`;
   - from the Chromebook: `adb logcat -d > gn-normal.txt` right after the session ends.
5. Put the container back: *Steam Type* **Headless**.

Before committing them, a session removes account names, Steam IDs and time zones from the logs.

## Step 2: the build, depending on what the logs show

| `content_log.txt` / `wine-events.log` shows | GameNative patch 0005 does (Normal mode only) |
|---|---|
| The update stops while downloading or committing depot 228984 or 228990 | Writes a real `appmanifest_228980.acf`: the current build id and the depot manifests, from the PICS data GameNative already fetches for shared depots (`GameDownloadService` caches app 228980). Steam then sees the redistributables as up to date and starts the game |
| It reaches `Running install script` and a `DXSETUP.exe` / `vcredist` process crashes or Steam's service process dies | Same manifest, and marks those install-script steps as already run in the registry, as Steam does after a real install. GameNative already installs the same runtimes as its own wincomponents (`SteamRedistDepots.kt`) |
| `steam.exe` itself crashes (`wine-events.log` gives the address) | A Wine/FEX question, not a manifest one. Try the FEX settings patch 0009 already gives the Rockstar programs, applied to `steam.exe` and `steamwebhelper.exe` (one container variable first, then an F7 Wine patch) |

The patch goes on top of 0001–0004 and is built by the existing `gamenative-f7` workflow into the side-by-side `app.gamenative.f7` APK, signed with the owner's key.

## Step 3: the one-time start

With the patched app, on a cool phone:
1. *Steam Type* **Normal**, no `STEAMHOST_LAUNCH_PARAMS`, F7 Wine 7014 (its patch 0010 gives `Launcher.exe` Wine's own Direct3D, so no `WINEDLLOVERRIDES` is needed).
2. **Play**. Steam starts `PlayGTAV.exe`, which starts Rockstar's launcher. The launcher signs in and either starts the game (success) or shows **Rockstar Activation Code** again (the full client made no difference).
3. Either way, set *Steam Type* back to **Headless** afterwards. It starts faster.

If the code screen comes back under the full client too, the phone has done everything a PC would. The block is then on Steam's side and the Steam Support request is the only route left.
