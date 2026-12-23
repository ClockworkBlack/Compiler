# GameNative patches (F7 build)

> *Corrected 3 Dec 2026:* 9 statements below were overturned by later work; each is marked where it stands.

Ninety-seven patches (0001–0097) against GameNative master `c1dc119` (30 Nov 2026), made with `git format-patch`. As changes to GameNative they are GPL-3.0, like GameNative.

| Patch | What it changes | Why |
|---|---|---|
| `0001` Power control: pace adaptive caps on refresh divisors and step down on heat | The adaptive FPS cap's rungs under the user's cap become the whole divisors of the display's refresh rate (120 Hz: 60, 40, 30, 24, 20) instead of 3/4 and 1/2 of the cap (60 → 45 → 30). When the platform's thermal headroom forecast stays at or above 0.80 for 20 cycles (0.85 until 2 Dec 2026: report 12 found that on a Samsung that acts after Samsung has started throttling; tune it once the Fold 7's own thresholds are read), the cap drops one rung before the system throttles; a second heat step waits 120 cycles; no upward probe for 300 cycles or while headroom is at or above 0.75. Logs each ladder (`cap:ladder user=40 refresh=120Hz rungs=[40,30,24,20]`) and the headroom with every change, in logcat (`PowerTuner`) and the session's fpscap JSONL | 45 fps holds frames for alternately two and three refreshes at 120 Hz. The cap reacted only to missed frames, never to heat |
| `0002` Declare Samsung's Performance SDK library | Adds `<uses-native-library android:name="libperfsdk.performance.samsung.so" android:required="false"/>` | A GameNative fork found that without it `SPerf.initialize` fails on a Galaxy S24 and power control silently uses the no-op driver (niceandeevee/GameNative PR #25) |
| `0003` Turn FEX code data upload off by default | `Upload FEX code data` starts off | It uploads FEX code maps and, once per build, pages of the game's own executable code and a list of its program files |
| `0004` Show the Steam CD key for an owned game | New **Show CD key** option in a Steam game's menu. It asks Steam for the key with JavaSteam's `SteamApps.getLegacyGameKey` (the request the desktop client sends for Manage > CD keys) and shows it in a dialog with **Copy**; for a Rockstar title the dialog says where a key is redeemed (Redeem Code in the Rockstar Games Launcher) and links to Rockstar's launcher page. When Steam has no key it says *Steam holds no CD key for this game on this account* (*corrected 3 Dec 2026*, patch 0004's `SteamService.getLegacyGameKey` and its strings `cd_key_none` and `cd_key_failed`; chain D8.46: only when Steam answers `OK` without a key; any other answer, such as the `Fail` this account got from `steam-cdkey` on 1 Dec, shows as *Could not get the CD key: Steam answered Fail*) | Some Steam copies of a Rockstar title carry a CD key that is the copy's Rockstar Activation Code. The option shows whether an account has one. The owner's GTA V has none (see below), so this is a lookup tool and not the fix for that copy |
| `0005` Full Steam client: Steam's current Steamworks Common Redistributables manifest | With *Steam Type* Normal, Light or Ultra Light (all three start Valve's full client; *corrected 3 Dec 2026*, chain D8.36: this said Normal only), `appmanifest_228980.acf` gets Steam's current build id and the manifests of the shared depots the game uses (fetched live from PICS at launch, 10 s limit), and the game's own manifest lists them under `SharedDepots`; without live data the old stand-in (build 1) is written | Valve's client otherwise downloads the redistributables before it starts the game, and in the container that download is refused (`Failed to get CDN auth token`, Fold 7, 2 Dec), so the game never starts. See [`FULL-STEAM.md`](FULL-STEAM.md). Built 3 Dec (`GameNative-F7-51f07a6`, run 47017894477); not run on the phone |

The thresholds in `0001` are starting values. Tune them from bench logs: `f7 ladder simulate <run>` replays a run through the same logic (`f7kit/ladder.py` is a line-for-line twin with the same test cases).

## How they were checked

- They apply cleanly to `c1dc119` with `git am`.
- `AdaptiveFpsCap.kt` and the new `AdaptiveFpsCapLadderTest.kt` were compiled with Kotlin 2.0.21 and all 13 tests pass.
- `AdaptiveFpsCapController.kt` was compiled against small stand-ins for Timber and PowerManager and run: with headroom 0.9 at a 40 cap it logs the ladder, steps to 30 after 20 cycles and logs `headroom=0.900`.
- The full Android build was **not** run here. The *GameNative F7 build* workflow runs GameNative's own unit test task for the new test and builds the APK.
- The workflow's install job puts the official 1.4.1 release and then the F7 build on an Android 15 emulator: both install, side by side. Starting either app there says nothing: the emulator has no Vulkan device, and the official app and the F7 build both stop in the same GPU query (`vkGetPhysicalDeviceProperties`). So the F7 build's first screen is unverified off the phone.
- `0004`'s dialog code was compiled with Kotlin 2.0.21 against small stand-ins for the Android classes. Its Steam request is JavaSteam's own (`SteamApps.getLegacyGameKey`, a port of SteamKit's), read in the `gamenative-latest` branch that GameNative builds against. **First run on the phone, 3 December 2026:** the option answered *Could not get the CD key: CancellationException*. In JavaSteam that is a request Steam did not answer within 10 seconds (`AsyncJobSingle.setFailed` cancels the job on timeout; a refusal from Steam would read `Fail`). So it says nothing about the key. To see why, run it again with `adb logcat | grep -i -E "CD key|LegacyGameKey|AsyncJob|logged"` and look for `CD key request failed for app 271590`. The dialog should say "Steam did not answer" for this case and wait longer; not changed yet.

## Build

GitHub → Actions → **GameNative F7 build** → Run workflow. The APK is in the run's artifacts with a SHA256SUMS file; build logs and test reports are kept even when a step fails. The run also hands the APK over on the ref `refs/builds/gamenative-f7`, in 90 MB parts (GitHub's file limit is 100 MB): `git fetch origin refs/builds/gamenative-f7`, `cat <name>.apk.part-* > <name>.apk`, check `SHA256SUMS`, then sign it with your own key as for Banana Native F7 (`banana/scripts/sign_apk_v2.py`).

**Built on 3 December 2026, not yet signed:** `GameNative-F7-c0115b2` (run 47146998748, patches 0001–0004 and 0006 on `c1dc119`; not 0005), side by side as `app.gamenative.f7`, target SDK 36, 168 MB, SHA-256 `5cebe903fd02a065e1cce935111c0e276e3b0dc5be144c232100c41d8df92567`. It is on `refs/builds/gamenative-f7` in two parts; the emulator install check next to the official app passed. Not yet run on the phone.

**Built and signed on 2 December 2026:** `GameNative-F7-3686bc9` (run 46927910156, patches 0001–0004 on `c1dc119`, heat step at 0.80), signed with the owner's key (the same key as Banana Native F7), side by side as `app.gamenative.f7`. Not yet run on the phone.

**Signing (from 8 Dec 2026).** Builds are signed with `kit/gamenative/f7-debug.keystore` (store and key password `android`, alias `androiddebugkey`), kept in this public repository at the owner's word. Anyone can read it, so it only keeps one build installing over the next; it proves nothing about who made an APK. Check an APK's SHA-256 against the build's `SHA256SUMS`. The first build with it is signed with a key no earlier F7 build had, so the installed GameNative F7 must be uninstalled first (that deletes its containers and downloads, and not the official app's). *Corrected 8 Dec 2026:* builds 17–19 were NOT signed with this file. Gradle ignored the copy in `~/.android/` and signed each with a key it made during the build (build 19's certificate was dated at the build, SHA-256 `1b2b0b62…`), so no two of them share a key and none updates over another. The workflow now pins the debug signing config to the keystore with a Gradle init script and fails the build unless the APK's signer matches it (build 20 on). Installing the first correctly signed build still needs the installed F7 app uninstalled once; [KEEP-THE-DOWNLOAD.md](KEEP-THE-DOWNLOAD.md) parks the game's files outside the app first (untested). The uploaded `lightdecoder` release key was not used and must never be committed. A repository secret `F7_DEBUG_KEYSTORE_B64` still overrides the file. To keep the same key with a secret instead, make a keystore once and save it as that secret:

```sh
keytool -genkeypair -keystore f7-debug.keystore -storepass android -alias androiddebugkey -keypass android \
  -keyalg RSA -keysize 2048 -validity 10000 -dname "CN=Android Debug,O=Android,C=US"
base64 -w0 f7-debug.keystore   # paste the output into the secret
```

## Before installing

The workflow builds one of two APKs:

- **Side by side (the default).** The APK is its own app: package `app.gamenative.f7`, shown as **GameNative F7**. It installs next to the official GameNative and touches none of its games or settings. The workflow prints the package name and stops if it is not `app.gamenative.f7`, and its *Install next to the official app* job installs the official release and then the build on an Android emulator and fails unless both are there afterwards. Use it for tools such as **Show CD key** and Valve's full Steam client. **No game has run in it yet** (8 Dec 2026: the DirectX 12 probe failed in it on Gamescope and on X11; the cause is not traced). Patch 0007 makes the app use its own folders where the code named the official app's, and keeps a log in `Download/F7/gamenative-f7-logcat.txt` to read after a failed launch. The workflow rewrites the remaining literals (drive E:, the media converter's files). GameNative's closed launcher helpers state that they refuse to run outside `app.gamenative`; we do not change or copy them. So patch 0008 starts Rockstar titles in the F7 app through **Rockstar's own launcher** instead (the game's `PlayGTAV.exe`, as on a PC), which runs under F7 Wine 7013 and later (1 Dec). In the F7 app use GTA V's menu › **Edit container** › **General**: *Launch Steam Client* on with *Steam Type* **Normal** (Valve's client), or **Enable Experimental Bionic Steam**; *Headless* uses GameNative's closed Steam host, which also runs only in the official app. Sign in to Rockstar in the launcher's own window. Untested on the phone.
- **Replacement (`side_by_side` off).** The APK is `app.gamenative` with a different signature, so Android will not install it over the official app. Installing it means uninstalling the official app first, which deletes its containers and downloads.

**One F7 build over another.** Without the `F7_DEBUG_KEYSTORE_B64` secret every build is signed with a new key, and Android refuses to install a build over an F7 build signed with another key; the installer may offer to uninstall the installed one instead. Such an offer is about the installed F7 build (`app.gamenative.f7`). The official app is a different package (`app.gamenative`), and an F7 APK cannot replace or remove it. The first F7 build was still called "GameNative", like the official app; builds since are called "GameNative F7". From a computer this removes an installed F7 build and nothing else:

```sh
adb shell pm list packages gamenative   # app.gamenative is the official app, app.gamenative.f7 is an F7 build
adb uninstall app.gamenative.f7
```

If an install is refused, run the **Inspect F7 APK** workflow with the build's run number: it prints the package name, provider names, permissions and signature that Android compares. From a computer, `adb install` prints Android's exact reason.

If you stay on official GameNative for playing, use the kit's settings: the **FPS limiter at 30** from the first minute (it starts at 60), **Automatic FPS reduction** (the adaptive cap) off, because its next step under 30 is 23, and *Upload FEX code data* off. A limiter of 40 with the adaptive cap on (official ladder 40, 30, 20) is only an experiment, once the panel reads 120 Hz with GameNative in front; the one measured comparison, on a Xiaomi 17T Pro, found 40 worse than 30 ([FPS research 04](../../research/fps/04-gta-v-in-gamenative.md)). Patch `0001`'s heat step matters only with the adaptive cap on.

On the phone, check the power-control patches work with:

```sh
adb logcat -s PowerTuner SamsungPerformanceDriver PowerManager
```

Look for `cap:ladder ... rungs=[40,30,24,20]`, `Samsung Performance SDK initialized successfully`, and `thermal:headroom` lines when the phone heats up.

## GTA V Legacy: "Activation Required"

**Symptom.** GTA V Legacy starts, shows *Activation Required. Please activate Grand Theft Auto V for <name>*, and closes after a minute or two. GameNative's Rockstar sign-in opens on every launch and its log shows `title validation -> 200`, then `GetCloudSaveManifest ... NotAllowed/TitleAccessToken`.

**What is established.** Seen with GameNative 1.4.1, Headless Steam, and a Steam licence bought in November 2026 as *Grand Theft Auto V Enhanced* (which includes Legacy) that was never started on a PC.

- GameNative starts a Rockstar title with its own stand-in for the Rockstar Games Launcher. The stand-in signs in, finds the right Steam account linked, and asks Rockstar to mirror the Steam ownership onto the Rockstar account (the `title validation` line). Rockstar answers 200 and still refuses the title's access token. Every start repeats exactly these steps, so starting the game again changes nothing.
- **There is no CD key to redeem.** `kit/tools/steam-cdkey`, signed in to the owning account, got `Fail` from Steam for 271590 (Legacy) and for 3240220 (Enhanced). An earlier version of this page said the fix was to redeem the copy's Steam CD key with Redeem Code in the Rockstar Games Launcher. That holds only for an account Steam gives a key to; this one has none.
- The one report cited for this message (the Steam discussion of 13 November 2026 under *Sources*: the same purchase, on a Windows 11 PC) was cleared by redeeming the copy's Steam CD key in Rockstar's launcher; on that PC, where the game runs through Steam, restarting and reinstalling the launcher had not cleared it. An earlier version of this page said that starting the game through Steam on a PC clears it: that report does not say so, and no other source for it was found (checked 3 December 2026).

So the route tried next was to let **Rockstar's own launcher start the game once, next to Steam, in the container that already holds the game**. It needed no new GameNative build and no second copy of the game. It did need a Wine build in the end (F7 Wine, below), and it ended at the same activation (*Answered on 1 December 2026*).

**How: one container variable in the official app.** Under Headless Steam, GameNative has Steam start the game with launch parameters that point Rockstar's bootstrap (`PlayGTAV.exe`) at the stand-in and tell it to install nothing: `-forceLauncherPath "<game>\.gamenative-rockstar\Launcher.exe" -skipInstallers`. Steam's own `gameprocess_log.txt` shows the chain: `PlayGTAV.exe` with those parameters, then the stand-in, then `GTA5.exe`. GameNative hands the parameters over in the environment variable `STEAMHOST_LAUNCH_PARAMS`, and it applies the container's own variables after its own (`XServerScreen.kt`: `getWineStartCommand(...)` sets it, then `envVars.putAll(container.envVars)`; the same order in the 1.4.1 release and at `c1dc119`). A container variable with that name therefore replaces the parameters, and `PlayGTAV.exe` is left to do what it does on a PC: install the Rockstar Games Launcher from the game's own `Redistributables` folder when the container has none, and start the game through it.

1. GTA V's menu > **Edit container** > **General**: *Launch Steam Client* on, *Steam Type* **Headless**.
2. **Environment** tab > **+**: name `STEAMHOST_LAUNCH_PARAMS`, value `-nobattleye`. Save. (The value only has to be something harmless in place of the stand-in's path. `-nobattleye` is GTA V's own switch for starting without BattlEye, which story mode under Proton needs anyway.)
3. **Play**. GameNative's Rockstar sign-in window may open first, as before. Then Rockstar's installer should appear. On a Steam Deck the same first start goes: language, **Continue** twice, tick *I accept*, **Continue**, **Install**, **Close**; the launcher then updates itself and asks for the Rockstar account, with a verification code sent by e-mail. Type those into the launcher yourself (GameNative's in-session menu has the keyboard).
4. Once GTA V has started through Rockstar's launcher, delete the variable (the bin next to it in the Environment tab). GameNative then starts the game through its stand-in again, which is the faster start.

**Device result, 1 December 2026 (Fold 7, official GameNative 1.4.1).** The override works: with the variable set, **Play** brought up Rockstar's own installer inside GTA V's container, and it got as far as *Installing Visual C++ 2015-2019 Redistributables*. A later screenshot shows the installer back at *Preparing to Install...* with *An error has occurred. Please make sure all instances of the Rockstar Games Launcher have been closed and try again.* Whether that second window came in the same session or after pressing Play again is not known yet. *Corrected 3 Dec 2026 (this section, below):* answered the same day: two sessions, 11:06 and 11:10.

That message is the installer's own, and it is known under Wine: old Proton versions show it for Red Dead Redemption 2, twice, before *Failed to locate the Rockstar Games Launcher*. A diagnosis of this installer on a macOS Wine build found that it unpacks the whole launcher, runs both Visual C++ installers, registers its uninstall key and its service, and only then waits for the service to answer; that wait is where it hangs there. If the same order holds here, the launcher's files were in place before the error, and the next step is to start the launcher directly and skip the installer. `PlayGTAV.exe` takes the launcher's path the same way GameNative gives it the stand-in's:

```
STEAMHOST_LAUNCH_PARAMS = -forceLauncherPath "C:\Program Files\Rockstar Games\Launcher\Launcher.exe" -skipInstallers
```

**That value, same day:** `PlayGTAV.exe` answered *Unable to launch game, please try reinstalling the game.* The container's `gameprocess_log.txt` shows what happened: Steam started `PlayGTAV.exe -forceLauncherPath "C:\Program Files\Rockstar Games\Launcher\Launcher.exe" -skipInstallers -nobattleye`, and four seconds later it tracked `c:\program files\rockstar games\launcher\launcher.exe -skipPatcherCheck -steamAppId=271590 ...`. So Rockstar's own launcher is installed (its files are version 1.0.110.3150, November 2026) and it started next to Steam. No `GTA5.exe` followed: the launcher quit before starting the game. Why is in the launcher's own logs, which have not been read yet: `Documents\Rockstar Games\Launcher\launcher.log` and `C:\ProgramData\Rockstar Games\Launcher\service_log.txt`. *Corrected 3 Dec 2026 (this section, below):* read the same day: Rockstar's service crashed at start, so `launcher.log` ends at the service's version and `service_log.txt` does not exist.

The same log settles the installer question: the two installer screenshots are from two sessions (11:06 and 11:10), so the error at *Preparing to Install...* came from running the installer a second time over what the first run had left.

**What stops it: Rockstar's service program crashes at start.** Two of Rockstar's own logs from the phone, same day:

- `installer_log.txt` (the 11:10 run): `Found service`, `Running uninstall service action...`, `App launched: C:\Program Files\Rockstar Games\Launcher\RockstarService.exe with args: uninstall`, `Exit code: -1073741819`. That exit code is 0xC0000005, an access violation, within one second. The installer's *close all instances* message is how it reports that.
- `launcher.log` (the 11:26 run): the launcher reads the Steam metadata for `gta5`, reaches `[subsystem] Init phase 1`, logs `[svc] Service version: 1.0.110.3150`, and the log ends there.
- `C:\ProgramData\Rockstar Games\Launcher\service_log.txt` does not exist, so the service has never run long enough to open its log.

So the first installer run (11:06) did place the launcher and register the service, then waited on a service that cannot start; the second run failed on the same program; and the launcher stops at the step where it needs it. `RockstarService.exe` is an x64 program with a protection wrapper around it (a second code section and a second import table), which is the kind of program an emulator's default settings can trip over. GameNative already gives it FEX's safe memory-ordering settings under every preset (`FEXCoreManager.java` lists `RockstarService.exe`, `RockstarSteamHelper.exe` and `SocialClubHelper.exe`), so the ordinary presets are not the difference. The **Denuvo** preset adds `FEX_SMCCHECKS=full` and `FEX_HIDEHYPERVISORBIT=1` for every process and is the next thing to run, with Wine's own crash log switched on so that a second crash comes with its address. *Corrected 3 Dec 2026 (this section, below):* run at 12:20 the same day, after a container reset. The service then installed and started (which of the two cured the crash was not separated), and the launcher stopped on its graphics instead.

GameNative never runs Visual C++ installers inside its containers (`RedistInstallerExtractor.kt`: "The installer is never run"; `SteamInstallScriptRegistry.kt` keeps Steam from running them, and lists `rockstar-games-launcher` among the steps it keeps Steam from running). *Corrected 3 Dec 2026 (GameNative `c1dc119`, `SteamInstallScriptRegistry.kt` lines 21–22, 86–103 and 107–111; chain D8.45):* it does that by writing Steam's "already run" marks, for the redistributable steps of the game's own install scripts (`rockstar-games-launcher` is among the names it counts as one) and for a fixed list: DirectX June 2010, .NET 4.8 and VC++ 2008, 2010 and 2013–2022, so Steam skips those installers. VC++ 2012 is not on the list; whether Valve's full client then runs its step is untested ([FULL-STEAM.md](FULL-STEAM.md), "Why skipping the download is safe"). Rockstar's installer ran its own; nothing so far says that step failed.

**Second device run (12:20, container reset, FEXCore preset Denuvo, `WINEDEBUG=+seh,+loaddll,+process,+service,+wintrust,+timestamp,+pid,+tid`, Wine debug logs on).** The service now works: the launcher ran `RockstarService.exe install` and `start` (both exit 0), Wine created `Rockstar Service`, and the service ran for 35 seconds. The launcher then died on its graphics: `wine: Call from ... to unimplemented function d3d10_1.dll.D3D10CreateDevice1, aborting`, called from Wine's builtin `d2d1.dll` while `dxgi.dll`, `d3d11.dll` and `d3d10_1.dll` were the container's native DXVK files. That is the D3D 10.1 device the launcher's UI needs (the same need the macOS diagnosis found). GameNative already forces Wine's builtin D3D DLLs for `SocialClubHelper.exe` for this reason (`WineUtils.java`, `AppDefaults\SocialClubHelper.exe\DllOverrides`); it has no such entry for `Launcher.exe`. The next run sets `WINEDLLOVERRIDES=dxgi,d3d9,d3d10,d3d10_1,d3d10core,d3d11=b` for the whole container, once, until the launcher has activated the title; it also puts GTA V itself on Wine's own D3D for that run.

**Third device run (12:31, plus `WINEDLLOVERRIDES=dxgi,d3d9,d3d10,d3d10_1,d3d10core,d3d11=b`).** The launcher window opens and shows *Connecting to Rockstar Games Services*, and stays there. `launcher.log`: connected to the service, `Handshake with service timed out` after 0.5 s, a queued transaction timed out after 30 s, `Service reports allocation failure: 2097152 bytes`, the service restarted, and from then on every transaction failed. The Wine log of the same run shows the service alive and doing no failing call it would log: it checked the launcher's signature (`WinVerifyTrust` returned 0), and otherwise wrote about 11,000 `RtlInitializeExtendedContext2` trace lines a second (its protection wrapper reading thread contexts over and over). Writing those lines is itself slow, so the next run drops `WINEDEBUG` and turns Wine debug logs off, with everything else unchanged.

**Where the runs on GameNative's own Wine ended (13:30).** With Wine debug output off, with Display Server X11, and with a `+file,+volume,+mountmgr` trace, the result is the same: the launcher connects to its service and the service answers every message with `Last error: 433` and `Unhandled message`, until the launcher shows *Failed to connect to the Rockstar Games Library Service*. No file, volume or drive call fails at that point, so no container setting found here reaches it. The full sequence is in [`upstream-report-gta5-activation.md`](upstream-report-gta5-activation.md). To put the container back: delete `STEAMHOST_LAUNCH_PARAMS`, `WINEDLLOVERRIDES` and `WINEDEBUG`, set the FEXCore preset and Display Server back, and turn Wine debug logs off.

**A cause, found in Wine, and its fix (1 December 2026).** `Last error: 433` is `ERROR_NO_SUCH_DEVICE`. Wine's `QueryFullProcessImageNameW` returns it when asked for the native (`\Device\...`) image name of a process whose image name starts with a lowercase drive letter, and `PlayGTAV.exe` starts the launcher as `c:\program files\rockstar games\launcher\launcher.exe` (the `gameprocess_log.txt` line above). The service asks exactly that about the process at the other end of its pipe, so it logs 433 for every message. Windows does not care about the case of the drive letter. Fixing it was needed but not enough: with the fix the service still dropped every message, and the launcher worked only once it ran with FEX's exact memory ordering (Wine 7013, below). *Corrected 3 Dec 2026 ([upstream report](upstream-report-gta5-activation.md), issue A, item 4):* that the fix was needed is untested. No run gave the launcher TSO without it, and in the build that worked F7 Wine patch 0005 hands out upper-case drive letters, so the 433 path is no longer reached there. No container setting reaches this, so the fix is a Wine build: [`../wine/README.md`](../wine/README.md) has the patch, an event log for the next runs (process starts, crashes, slow or failed signature checks, the image names fixed), faster SHA-256 for the service's signature check of the launcher, the workflow that builds an importable `.wcp`, and the steps to switch GTA V's container to it.

**Answered on 1 December 2026 (Wine build 7013):** the launcher does come up under GameNative's Proton (arm64ec, FEX) with the kit's patches and signs in, and it does **not** activate this copy by itself: after `GetEntitlementBlock` it shows *Rockstar Activation Code*. So Rockstar's launcher and GameNative's stand-in agree, and what is missing is the activation on Rockstar's side, which for Steam's Legacy (app 271590, `showcdkeyinmenu` 1 in Steam's public app information) is the copy's Steam CD key. The run is in [`../wine/README.md`](../wine/README.md). On desktop Linux the launcher installs and runs under Wine and Proton; on the macOS build above it shows *failed to initialize* because it gets no Direct3D 10.1 device there.

**Read in the code:** the variable order above, that nothing filters container variables, and that a value typed in the dialog is stored as typed. Seen in the owner's Steam log: that Steam itself starts `PlayGTAV.exe` and appends these parameters.

**What it changes, and undoing it.** The installer writes the launcher and a newer Social Club into GTA V's own container (`C:\Program Files\Rockstar Games`), where GameNative had unpacked the Social Club that ships with the game. The game's files are not touched. Deleting the variable brings the stand-in back.

**If something stops on the way,** the Steam `logs` folder of the container says where: `gameprocess_log.txt` lists every program Steam started for the game, with its arguments.

**Why this is a setting and not an F7 build.** The F7 build is a separate app (`app.gamenative.f7`). Android gives each app its own private storage, and the game sits in the official app's (`/data/user/0/app.gamenative/Steam/steamapps/common`), so the F7 build cannot open it. A build under the official package name carries another signature, and Android installs it only after the official app is uninstalled, which deletes the game. Either build would mean downloading the game again or moving it to shared storage first. *Corrected 3 Dec 2026 ([FULL-STEAM.md](FULL-STEAM.md), "The catch: storage"):* only downloading GTA V again inside the F7 app has steps. Moving it to shared storage is a lead: GameNative's Container and Storage Manager moves games ([research/gamenative/04](../../research/gamenative/04-features-and-settings.md), section 6), but no file gives steps for moving GTA V from the official app to the F7 app, and none has been tried. The variable works the same in an F7 build for a game installed there.

**Before asking Steam Support (Rockstar's own steps, read 3 Dec 2026).** Rockstar Support's article on finding the key says it appears in Valve's Steam client after the game is downloaded and installed there: **Library**, right-click the game, **Manage** › **CD Key**. If no key appears: right-click the game (or its gear icon), **Properties...** › **Installed Files** › **Verify integrity of game files**, wait, restart Steam and look again. The owner's copy has only been installed by GameNative, never by Valve's client, so this is untried; it needs a computer that runs Valve's Steam client and room for Legacy. *Corrected 3 Dec 2026 ([STATE.md](../../research/STATE.md), GTA V Legacy row):* on the phone, Valve's client is *Steam Type* **Normal**, and routes C and B of [FULL-STEAM.md](FULL-STEAM.md) are the way to get Legacy installed and started in it. GameNative starts that client with `-silent`, straight into the game, so how to reach **Manage** › **CD Key** there is not yet known; a computer with Valve's client is the other way. If the key still does not appear, ask Steam Support. `steam-cdkey` and Show CD key read a key Steam already holds; they do not do the client's install or verify step.

**If Steam does hold a key for a copy.** Then the key is the copy's Rockstar Activation Code and is redeemed once in the Rockstar Games Launcher: sign in with the Rockstar account that is linked to the Steam account, select your picture at the top right, **Redeem Code**. Read the key with **Show CD key** in an F7 build or with `kit/tools/steam-cdkey`. A November 2026 report says Rockstar's activation web page (`socialclub.rockstargames.com/activate`) refused a key that the launcher then accepted, and *already in use* with the key typed correctly means it was redeemed on another Rockstar account.

[`upstream-report-gta5-activation.md`](upstream-report-gta5-activation.md) holds two reports ready to file with GameNative (not filed yet). Issue A: what Rockstar's own launcher needs under the arm64ec Proton (FEX's TSO settings and Wine's Direct3D for `Launcher.exe`, the Wine 433 fix; what the service needs beyond GameNative's own FEX file for it is not separated). Issue B: "Activation Required" on an account with no Steam CD key, which the genuine launcher also cannot activate.

Sources: the owner's own logs (GameNative logcat, the container's Steam `logs` folder, the `steam-cdkey` answers of 1 Dec 2026); GameNative's `XServerScreen.kt`, `EnvVars.java`, `EnvironmentTab.kt`, `RockstarOAuthActivity.kt`, `RockstarRuntime.kt` and `RockstarHelperDeployment.kt` at tag `v1.4.1` and at `c1dc119`; [Steam discussion, 13 Nov 2026](https://steamcommunity.com/app/271590/discussions/0/571554545009975742); Rockstar Support: [finding the key on Steam](https://support.rockstargames.com/articles/69BKqBggeGWdkn2MJji34V/how-to-find-the-activation-key-of-a-rockstar-games-title-on-steam-to-verify-ownership), [redeeming in the launcher](https://support.rockstargames.com/articles/3WgLWoaEHwgWV70L3UJLhS/redeeming-rockstar-activation-codes-in-the-rockstar-games-launcher); the launcher under Wine: [Proton issue 10125](https://github.com/ValveSoftware/Proton/issues/10125), [Sikarugir issue 258](https://github.com/Sikarugir-App/Sikarugir/issues/258), [Lutris's installer script](https://lutris.net/games/install/30024/view); the first start on a Steam Deck: [Deck Pointer's GTA V guide, 2 Oct 2026](https://deckpointer.com/guides/gta-5-rockstar-games-launcher-steam-deck); container variables on a device: [GameNative discussion 2173](https://github.com/utkarshdalal/GameNative/discussions/2173); the installer's message under Proton: [Proton issue 6706](https://github.com/ValveSoftware/Proton/issues/6706).

## Upstreaming

`0001` and `0002` are general fixes and good pull-request candidates for GameNative. `0003` changes a product default, so it stays in this fork. `0004` is also a pull-request candidate once its dialog has been seen on a device.

## The GPU's clock in the run log, and simpleperf over adb, version 1.4.34: patches 0120 and 0121 (23 Dec 2026)

**Why.** The owner (23 Dec) wants every option used for more frames. The world is held back by the GPU, and the phone cuts the GPU's clock as it warms, but the run log only ever recorded the processor's.

**What changes.**
- **0121, the run log (F7_RUNLOG).** Once a second it reads the GPU's clock and the highest clock the phone allows it (`gpuclk` and `max_gpuclk` under `/sys/class/kgsl/kgsl-3d0`; an ordinary app could read both on this phone on 1 Dec [F7]). `f7-run.jsonl` gets `gpu_mhz` and `gpu_cap_mhz` in each sample, each 30 s summary and the run's end; the trace's 30 s line ends its clocks with "GPU X of Y MHz". A file that cannot be read leaves the field empty.
- **0120, from the fps session.** One manifest line, `<profileable android:shell="true"/>`: `simpleperf`, run from `adb shell`, can sample the app, Wine, FEX, the runner and the driver without root. Nothing changes at run time.

**Not taken: asking Samsung's performance library for more clock.** GameNative carries Samsung's library, and it starts in the F7 app on this phone. In 31 stored runs of 19 to 22 Dec that lasted past minute 2, though, the processor already ran at its heat limit in 70 to 100 % of the seconds after it (most over 90 %), and that limit sat at 960 to 1,785 of 3,532 MHz for the small cores and 1,017 to 1,689 of 4,473 for the big ones [F7]. A request for a higher minimum has nothing left to raise; only a cooler phone lifts the limit. (GameNative also sends each request with a time limit of 0 and never sees the phone's answer, so its own Power Control sliders are unproven here.)

**Checked.** All 121 patches apply in order on `c1dc119` (versionCode 63). The 15 tests of `F7MathTest` pass here; `F7Run.kt` itself is compiled only by the build. Nothing has run on the phone.

**Built (23 Dec, run 141).** `GameNative-F7-32a804d-app-modern-release.apk` (1.4.34, versionCode 63, `app.gamenative.f7`), 169,929,679 bytes, SHA-256 `90e18a16005c4f801b2db1fb4ab8ba1f194fbd8cc6d18e0ce14ef9f220962b8f`, published as the prerelease `gamenative-f7-1.4.34-32a804d-run141`. The unit tests and the install check next to the official app passed. Checked here: the release's `SHA256SUMS`, the same signing certificate as 1.4.32 (so it updates in place), the `profileable` line, and the new log fields in the app's code. Run 140 failed on a download Maven Central refused (HTTP 429), not on our code. 1.4.33 (run 139) built too, and 1.4.34 holds all of it. Install it over the F7 app; never uninstall first.

## Taps a 1 to 3 fps game can see, and the performance HUD back on, version 1.4.33: patches 0118 and 0119 (23 Dec 2026)

**Why.** The owner (23 Dec): after a change, the on-screen pad's buttons are not accepted until the app is closed and opened again; and the performance HUD no longer shows. The fps session wrote 0118, the driver session 0119.

**What changes (0118).**
- **Taps.** Patch 0059's tap rule keeps each button change for 1.25 game frames + 10 ms, so a slow game that reads the pad once a frame still sees it. The hold topped out at 160 ms, made for GTA V at 12 to 19 fps, and fell to 60 ms under 1 fps; GTA VI's world runs at 1 to 3 fps. It now follows the frame time up to 2 s:

  | Frame rate | Hold |
  |---|---|
  | 30 fps (menus) | 51 ms, as before |
  | 2.25 fps | 565 ms |
  | 1.2 fps | 1,051 ms |
  | a fresh reading of 0 fps (a freeze) | 2 s |
  | no fresh reading (none yet this session, or one over 10 s old) | 160 ms |

  A quick second tap inside the hold joins the first. `f7Test.tapPlain` still turns the rule off.
- **HUD.** It has one switch, for every game: Quick Menu (the ≡ button) › Performance HUD › Performance HUD, and one tap there hides it for good. 1.4.33 turns it on once, at its first start. Every session's trace gets an `F7 HUD` line saying whether it is on.

**What changes (0119).**
- The run switcher (0117) counts a newer F7 app as fitting a list that names an older one ("App: wants 1.4.32; here 1.4.33" gets a tick). The other builds a run names compare as before.
- The DirectX 12 profile (0077) writes the present mode `mailbox`, not `fifo`: in `fifo` GameNative's wrapper hands a picture over before the GPU has finished it, and GTA VI showed pictures from three frames back (22 Dec). A container keeps the mode it has until the profile is picked again.

**What the stored logs say about the cause [F7].** In all 28 stored starts of 19 to 22 Dec that hold both records, the game saw a pressed button in the menus (its own first-press line), in most within a second of the app's first one, in first starts after a change as well. So the pad's link was not dead; the presses that went missing fell in the freeze at the start or in the slow world, where each tap stayed 160 ms or less. That the game reads the pad once a frame is [inferred]. The frame-rate reading the hold uses runs with the HUD off (the same logs: 51 ms holds at 30 fps with no HUD on).

**Not changed:** Select + Start (patch 0114) still reconnects the pad if a start ignores it.

**Checked.** Both apply on 0117's tree (versionCode 62). The 3 tests of `F7TapHoldTest` and the 2 build-version tests of `F7RunsRulesTest` pass here against stand-ins; the build runs both classes in full from now on (the workflow had never listed `F7RunsRulesTest`). Nothing has run on the phone.

**What would prove it:** in the world's first minutes the on-screen buttons act, and the 30 s `F7 input` lines read "each stays" at about 1.25 frame times (500 to 1,100 ms at 1 to 2.5 fps), not 160.

## A run switcher in Edit container › Environment, version 1.4.32: patch 0117 (19 Dec 2026)

**Why.** Each test run sets 30 or more variables by hand, and a slip (a hash typed wrong, a dump variable left in) costs a run. The owner asked for a switcher inside the app; the private run page can only show the steps.

**What changes.**
- In the F7 build only, Edit container › Environment starts with a **Run profile** row. It reads `Download/F7/f7-runs.json` (format `f7-runs/1`: the run list the owner's private page exports) and says which run the container is set up for, or none. The app works this out from the variables themselves, so a hand edit shows at once.
- Tap the row to see the runs; drafts are marked. Pick one to see:
  - the variables it would add, change or remove (the values only behind **Show values**);
  - the builds it expects next to the installed ones (the app, Wine, VKD3D-Proton, DXVK, the GPU driver; the runner is not read by the app and shows "?");
  - the hand edits the app cannot make;
  - a warning if the file's launch options differ from the container's (the switcher never changes them);
  - a warning for any hash list (`LARP_F7_SHADER_SAVE_ONLY`, `LARP_F7_PROGRAM_INFO`, `VKD3D_F7_DUMP_HASHES`, `VKD3D_F7_OVERRIDE_HASHES`) that is not comma-separated 16-digit lower-case hex with no repeats.
- **Apply** reads the file again. It takes out every name in `managed`, in `absent_always` and in any run's `env`, puts the run's own in, and leaves every other variable alone (GameNative's own, `STEAMHOST_LAUNCH_PARAMS`, the FEX ones set from Edit container). Save the container to keep the change, as with any edit in that dialog.
- Nothing is changed, and the reason is shown, when:
  - the file is not valid JSON or has another format;
  - two runs share an id;
  - a name holds an `=` or a space;
  - a value is not text or holds a line break;
  - a run sets a name the file says must always be absent.
- The file stays on the phone. The repository holds only the code and made-up samples.

**Checked.** 0117 sits on 0116, versionCode 61. 14 of 14 tests pass in the new `F7RunsRulesTest`, compiled with `EnvVars`:
- applying twice gives the same string;
- a variable outside the file survives;
- `absent_always` is removed;
- run one, two, one gives the first set back;
- a bad file changes nothing;
- a value with a backslash (`D:\F7\dir`) round-trips.

The screen (`F7RunProfile.kt`) is checked only by CI's build. Nothing has run on the phone.

**Built (19 Dec, run 138).** `GameNative-F7-7f95347-app-modern-release.apk` (1.4.32, `app.gamenative.f7`), 169,926,991 bytes, SHA-256 `1fbaafb0b09589258245052a5392639940feb2faa6b79a1f2945eba428c39c49`. It is the first app published whole, as the prerelease `gamenative-f7-1.4.32-7f95347-run138` (the workflow's new `publish_release`, on by default); the parts on `refs/builds/gamenative-f7` stay for signing. The install check passed. Checked here: the release's `SHA256SUMS`, the manifest's version and package, a v2 signing block, and the app's code holds the switcher's texts (`Run profile`, `f7-runs.json`, `f7-runs/1`). Run 137 was cancelled (the workflow before the prerelease step). Install it over 1.4.31; never uninstall first.

## VKD3D-Proton build 10, an override of only the programs named, version 1.4.31: patch 0116 (19 Dec 2026)

**Why.** The colour work's next test swaps one of the title's programs for a changed copy. VKD3D-Proton's own `VKD3D_SHADER_OVERRIDE` makes every program translate again, as the stock dump did (the 405 s hold and the crash at world entry of 19 Dec). VKD3D-Proton build 10 (`kit/vkd3d`, run 44) takes a file for only the programs named in a folder. Without this patch the app puts build 9 back at every start.

**What changes.**
- The app's VKD3D-Proton for the F7 runner set-ups is now `3.2-f7host10` (`f7-vkd3d-v3.2-f7host10-9330-run44`: x64 SHA-256 `bc5680ad…e330`, ARM64X `661ff702…b13`), labelled **F7 build 10**. It carries build 5's `vkd3d_build`, and its `d3d12core.dll` (x64 `439b2fe6…`, ARM64X's `syswow64` copy `0031d498…`) is keyed as build 5's, so the pipelines stay.
- The environment editor describes `VKD3D_F7_OVERRIDE_DIR` (a folder of `<16-hex hash>.spv` files, e.g. `D:\F7\override`, which is Download/F7/override) and `VKD3D_F7_OVERRIDE_HASHES` (optional: only those hashes).
- Build 10 keeps build 9's named dump.

**Checked.** 0116 sits on 0115 (1.4.30), versionCode 60. 74 of 74 tests pass in F7GraphicsRulesTest, F7GamescopeRulesTest (new: `build10KeepsThePipelines`) and F7GameModeRulesTest, compiled with the rule files they use. Build 10's two packages were checked against the release's `SHA256SUMS`; each `d3d12core.dll` holds `F7: build 3.2-f7host10` and `VKD3D_F7_OVERRIDE_DIR`, and the x64 one carries build 5's number. Nothing has run on the phone.

**Built (19 Dec, run 136).** `GameNative-F7-8d7b6dc-app-modern-release.apk` (1.4.31, `app.gamenative.f7`), 169,886,195 bytes, SHA-256 `ffc90ca5feb1af1ddd2e186c905f15b5783de987fbed01c391e5f0e1413d67ba`, matching the hand-over's `SHA256SUMS` (on `refs/builds/gamenative-f7`, commit `dbd4c204`, two parts). Checked: the manifest's version and package, a v2 signing block, and the app's code holds `VKD3D_F7_OVERRIDE_DIR`, `VKD3D_F7_OVERRIDE_HASHES`, both `d3d12core.dll` keys and build 10's x64 SHA-256. Handed to the owner; not yet run on the phone. Install it over 1.4.30; never uninstall first (that deletes the containers).

## VKD3D-Proton build 9, a dump of only the programs named, version 1.4.30: patch 0115 (19 Dec 2026)

**Why.** The speckle work needs the SPIR-V of a few of the title's programs. `VKD3D_SHADER_DUMP_PATH` dumps every program and translates every one again. In the 03:06 UTC run of 19 Dec that made pipeline creation about 200 times slower, and the title crashed at world entry (the gpu session's reading) [F7]. VKD3D-Proton build 9 (`kit/vkd3d`, run 41) dumps only the programs named. Without this patch the app puts build 7 back at every start, so build 9 could not be used.

**What changes.**
- The app's VKD3D-Proton for the F7 runner set-ups is now `3.2-f7host9` (`f7-vkd3d-v3.2-f7host9-9329-run41`: x64 SHA-256 `ae1481be…df8e`, ARM64X `7250688f…2093`), labelled **F7 build 9**. It carries build 5's `vkd3d_build`, as builds 6 and 7 do, and its `d3d12core.dll` (x64 `6aeb3382…`, ARM64X's `syswow64` copy `8e3597fb…`, the file build 7's ARM64X key was taken from) is keyed as build 5's, so the pipelines stay.
- The environment editor describes `VKD3D_F7_DUMP_HASHES` and `VKD3D_F7_DUMP_DIR`.

**Checked.** 0115 sits on 0114 (1.4.29). 44 of 44 tests pass in F7GraphicsRulesTest and F7GamescopeRulesTest (new: `build9KeepsThePipelines`), compiled with the rule files they use. Build 9's two packages were downloaded and checked against the release's `SHA256SUMS`. Each `d3d12core.dll` holds `F7: build 3.2-f7host9` and `VKD3D_F7_DUMP_HASHES`, and the x64 one carries build 5's number (seven `movabs $0x103f65795a857990`). Nothing has run on the phone.

**Built (19 Dec, run 135).** `GameNative-F7-79a64d7-app-modern-release.apk` (1.4.30, `app.gamenative.f7`), 169,885,475 bytes, SHA-256 `b863d2ad3992f93874525b7c095abdcf9d59f91dff3f594abc9c047f3b150015`, matching the hand-over's `SHA256SUMS` (on `refs/builds/gamenative-f7`, commit `dc71a2b2`, two parts). Checked: the manifest's version and package, a v2 signing block, and the app's code holds `VKD3D_F7_DUMP_HASHES`, both `d3d12core.dll` keys and build 9's x64 SHA-256. Handed to the owner; not yet run on the phone. Install it over 1.4.29; never uninstall first (that deletes the containers).

## The run log says how long the game's threads wait, and on what, version 1.4.28: patch 0113 (18 Dec 2026)

Written by the fps session (research 26, P4; board item `pace.thread-waits`). **Reviewed and approved by the driver session (18 Dec)** as 0113, 1.4.28, versionCode 57; its two fixes are in. It goes into the next GameNative F7 build that is needed for another reason.

**Why.** In the GTA VI runs the GPU waited 70 to 430 ms a frame for the next submission (chain-inbox MRD90), and nothing on the phone said what the title's threads were doing meanwhile: running, waiting for a core, reading from storage or swap, or asleep on a lock. The run log already read every thread's `stat` each second for its six busiest threads; this adds the rest of what the kernel shows without root.

**What changes.**
- Each second's `sample` line gains `waits`, one entry per thread: `[tid, name, state, ran %, waited for a core %, major faults]`. Run and wait come from `/proc/<pid>/task/<tid>/schedstat` (time on a core, and time runnable with no free core); state and major faults from `stat` (field 3: D is uninterruptible sleep, most often a read from storage or swap; field 12). It lists the six busiest threads and the followed ones. It also gains `majflt` (the game's process's major faults that second, from `/proc/<pid>/stat`, so threads that exited count too) and `d_threads` (its threads in D state). Both cover the game's process only, not wineserver or Wine's other processes, and `f7-run.md` says so. `top` keeps its form.
- **Followed threads:** container variable `F7_RUNLOG_WATCH`, comma-separated name prefixes (taken out of the game's environment, like `F7_RUNLOG`). Unset, it follows `title-main`, `larp-list` and `larp-submit`, thread names of the Vodka Legacy runner; `off` follows none; at most six a second. Which runner thread submits to the GPU is for the runner session to confirm.
- The 30 s `summary`, the `run.end` line and `f7-run.md` add each listed thread's average run and wait shares, its share of seconds in D state and its major faults a second, ranked by seconds on or waiting for a core, and the process's faults a second and threads in D. The `F7 run` trace line adds the three first threads.
- The test menu's Run log text says so. Nothing changes in the game.

**How to switch it on.** As before: the game's menu › Edit container › Environment › **+** `F7_RUNLOG=1` (or More tests… › Run log). Optional: `F7_RUNLOG_WATCH=title-main,larp-list,dstorage` to follow other threads.

**Checked (not built; not run on the phone).** 0001–0113 apply on `c1dc119`, and 0113 reapplied gives the tree that was tested. `F7MathTest` passes compiled alone with Kotlin 2.1.21: 14 tests, 3 new (`schedstatGivesRunAndWaitAndAShortStatLineKeepsItsDefaults`, `theWatchListFollowsTheRunnersThreadsUnlessToldOtherwise`, `sharesAndTheWaitLine`), and the stat test now reads state and major faults. `F7Run.kt` was type-checked against stand-ins for the Android and app classes it uses (not Android's own jar, which this session could not fetch), then run for 40 s on Linux against a stand-in game: eight busy threads on four cores each read about 48 % run and 50 % wait, the followed `title-main` and `larp-list-1` were listed, a thread reading a file dropped from the cache showed the process's 7 major faults a second, and `F7_RUNLOG` and `F7_RUNLOG_WATCH` left the environment. That run found one fault, fixed before the patch: the summary ranked a thread seen for 2 s first; it now weighs the seconds followed. A second stand-in, whose only faults come from threads that live a fraction of a second, read 160 major faults in 26 s for the process and none in any live thread's row (the review's first point: a sum over live threads would have read 0). Whether Android lets the app read `schedstat` of Wine's threads as it reads their `stat` is untested (0076 already reads `/proc/<tid>/schedstat` for its hint session).

**Built (gamenative-f7 run 133, 18 Dec, dispatched at the owner's request after the driver session agreed):** `GameNative-F7-ebc8cf7-app-modern-release.apk`, 169,883,619 bytes, SHA-256 `d833222c5d879ba584f8e710cfb927b2cad1967ab97fcc575ae44c78baa4c195`, from `827abc7`, on `refs/builds/gamenative-f7` (`1adb196`) in two parts. The workflow's unit tests, F7-keystore signer check and install check passed; its manifest reads `app.gamenative.f7` and 1.4.28; its code holds `F7_RUNLOG_WATCH`, `d_threads` and the new `f7-run.md` lines. Install it **over** 1.4.27, never after uninstalling (that deletes the containers, chain D16.48); a step back to 1.4.27 needs an uninstall. Wine, VKD3D-Proton, Turnip and the runner are unchanged, so no pipeline cache is rebuilt. **Not run on the phone.**

## VKD3D-Proton build 7, each shader named, version 1.4.27: patch 0112 (17 Dec 2026)

**Why.** To tie each shader that spills to the program it belongs to (kit/turnip patch 0008, kit/vkd3d build 7). VKD3D-Proton build 7 (run 36) prints one line per shader module, `F7 shader: <stage> hash <16 hex> module <16 hex>`, in the Wine console log; Turnip F7mem7names prints the same module bytes on its census line in `turnip-memory.log`. Without this patch the app keeps reinstalling build 6 at every launch.

**What changes.**
- The app's VKD3D-Proton for the F7 runner set-ups is now `3.2-f7host7` (`f7-vkd3d-v3.2-f7host7-9327-run36`: x64 SHA-256 `eec3f894…12a1`, ARM64X `21022c76…aaac`), labelled **F7 build 7**. It carries build 5's `vkd3d_build`, as build 6 does, and its `d3d12core.dll` (x64 `6a937933…`, ARM64X `3896b68b…`) is keyed as build 5's, so the pipelines stay.
- The pipeline guard compares a stored mark through the build-ID and DLL maps, so a mark written under a pinned driver's own ELF note or a pinned VKD3D-Proton build's own DLL keeps `pipelines/`. (F7mem6census's ID `a5f78ea1…` was already mapped by 0110 after its second review; F7mem7names declares `477940b5…` in its `meta.json`.)
- The environment editor describes `VKD3D_F7_SHADER_NAMES` (0 turns build 7's lines off) and `TU_F7_SHADER_CENSUS` (0 off, 2 every shader).

**Checked.** 0112 sits on 0111 (1.4.26, the driver session's series: 0109, 0110 after its second review, 0111); 72 of 72 tests pass in F7GraphicsRulesTest, F7GamescopeRulesTest and F7GameModeRulesTest (new: `build7AndF7mem6censusMarksKeepThePipelines`); F7EnvRules compiles. Build 7's two packages were downloaded and checked against the release's SHA256SUMS; both `d3d12core.dll` files hold `F7: build 3.2-f7host7` and the shader-name line, and the x64 one carries build 5's number as builds 5 and 6 do (seven `movabs $0x103f65795a857990`); the run log shows both pins. Nothing has run on the phone.

**Built (gamenative-f7 run 132, 17 Dec):** `GameNative-F7-a45e794-app-modern-release.apk`, 169,871,951 bytes, SHA-256 `b2038b43a7b8ba010dd9be162de08e1ee52f9f7545dd342c4886db76763189b3`, signed with the F7 keystore (the workflow's check), on `refs/builds/gamenative-f7` in two parts. Its code holds build 7's release, both DLL keys and `VKD3D_F7_SHADER_NAMES`. Installs over 1.4.26. **Not run on the phone.**

## VKD3D-Proton build 6, keeping build 5's pipelines, version 1.4.26: patch 0111 (17 Dec 2026)

**Why.** The `cs` creep in GTA VI's world is command buffers made and never freed (793 to 5,464 alive in the 05:21 run, `cs` 22 to 599 MB; chain-inbox MRL35). VKD3D-Proton build 6 (kit/vkd3d, run 31) adds `VKD3D_F7_CMD_RECYCLE=<n>`, a limit on the reset command buffers each command allocator keeps (256 unless set), and a log line that counts the allocators alive. Without this patch the app keeps reinstalling build 5 at every launch.

**What changes.** The app's VKD3D-Proton for the F7 runner set-ups is now `3.2-f7host6` (`f7-vkd3d-v3.2-f7host6-9326-run31`: x64 SHA-256 `1d9e928b…ca53`, ARM64X `41ac3e02…ea34`), labelled **F7 build 6**. Build 6 pins build 5's `vkd3d_build` (x64 `103f65795a857990`, ARM64X `a2ef039064268740`), so the pipeline blobs build 5 made still load; and the pipeline guard (1.4.19) now keys `pipelines/` on build 5's `d3d12core.dll` hash when it finds build 6's (`7aa1b0c6…` stands for `b2584051…`, `2d27dc20…` for `a4d1feb4…`), so changing builds does not empty the cache. Build 6 behaves as build 5 until `VKD3D_F7_CMD_RECYCLE` is set: add it under the game's menu › Edit container › Environment › **+** (Name `VKD3D_F7_CMD_RECYCLE`, Value `32`), and take it out again the same way.

**Checked.** 0111 sits on 0110 (1.4.25); 63 of 63 tests pass in F7GraphicsRulesTest, F7GamescopeRulesTest and F7GameModeRulesTest (new: `vkd3dBuild6IsKeyedAsBuild5`). Nothing has run on the phone. Do not use run 29 (`…-9325-run29`): it pinned the wrong form of the build stamp (kit/vkd3d/README.md, build 6).

**Built** (1.4.25's 0110 and this 0111 together; 1.4.25 was never built alone) by workflow run 49993780454 (run 129, 17 Dec) from `bfdf7ba`: `GameNative-F7-1f1069b-app-modern-release.apk`, 169,870,587 bytes, SHA-256 `36a040a8e97241c21e8d0d02675b214f8abe60b3983c21ce76b548e70d9e7ae0`, signed with the F7 keystore (the workflow's signer check passed), handed over on `refs/builds/gamenative-f7` and to the owner. Its manifest holds versionName 1.4.26, `app.gamenative.f7` and the boot receiver of 0110. The first attempt failed before any code was compiled: Maven Central answered "too many requests" for the Shizuku library three times; the re-run passed every test step. Not run on the phone.

## Game mode keeps the heavy apps down, version 1.4.25: patch 0110 (17 Dec 2026)

**Why.** In the runs of 17 Dec other apps, Android and the kernel held about 2.6 GB beside the game, while the game swapped. One session's trace showed SmartThings at 457 MB, the Google app at 437, Smart suggestions at 234 and YouTube at 182, and SmartThings came back and was stopped again four times: a stop alone does not hold [F7].

**What changes.** The game's page › its ⋮ menu › **Memory…** gains **Game mode: heavy apps kept down…**, a second list beside the owner's own apps, system apps included. Its default: SmartThings, the Google app, Smart suggestions, YouTube, YouTube Music, Android Auto and the Play Store. It needs Game mode on and Shizuku running.

- **At Play** each listed app is stopped, kept from running in the background and moved to Android's most restricted standby group.
- **Every 30 s** an app that has a process again is stopped again, every time, however often. A stopped app does nothing by itself until you open it; since Android 15 its widgets are greyed out until then.
- **An app you have open on the screen is left alone.**
- **Never touched:** the keyboard, the phone and SMS apps, the home screen, the WebView provider, accessibility services, notification listeners, the assistant in use, autofill, an always-on VPN, credential providers, device admins and anything that runs as part of the system. If any of the phone's defaults cannot be read for certain, Game mode stops no app at all in that session and the trace says which read failed.

**Switching off is a step of its own, and off as installed.** Memory… › **Game mode: also switch off a heavy app that keeps coming back (can remove its widgets)**. With it on, an app that has come back twice in one session is switched off (`pm disable-user`) until the session ends. It is the one step that holds against the system starting an app again, and the one with a cost no command takes back: **Android deletes the home-screen widgets of an app that is switched off, and switching it on again brings back the app, not its widgets** (read in Android 16's code as LineageOS 23 has it [doc]; One UI's behaviour is unread). Turning the row on first shows this in plain words. Never switched off even then: the Play Store and Galaxy Store, an app that holds any role at that moment (so the Google app while it is the assistant), an app you had on the screen, and any app while roles cannot be read or the F7 app may not post notifications.

**Giving back.** What will be changed on an app is written to disk before it is changed, and leaves the record only when a later read shows it undone. Everything is given back at the session's end, at the app's start, when Shizuku comes up, when the app returns to the screen, at the next Play, and by Memory… › **Game mode: give back now**. While any app is switched off a notification names it, and `Download/F7/game-mode-switched-off.txt` lists it with the command that turns it back on.

**The worst case with the switch-off on, and its fix.** If the F7 app is ended while an app is switched off (Android's memory killer, a crash, a restart) and is not opened again with Shizuku running, that app stays off. The fix is any of: start Shizuku and open GameNative F7; Settings › Apps › the app › **Enable**; or from a computer `adb shell pm enable --user 0 NAME`. With the switch-off left off, the worst case is an app left stopped and background-restricted until the next give-back, which every start of the F7 app runs.

**Also:** the pipeline guard knows the build IDs of Turnip F7mem4, F7mem5 and F7mem6census, so a change to any of them keeps `pipelines/`. A new permission, `RECEIVE_BOOT_COMPLETED`, lets the app post its notification again after a restart; its receiver is enabled only while an app is on record as switched off.

**Version:** `versionName` 1.4.25, `versionCode` 54, the same signing key, on top of 0109. Checked: 0001–0110 apply on `c1dc119` with the same tree as the commit the patch was made from. 82 unit tests pass compiled alone; the type check against Android 16's jar is clean; a simulated phone passes 174 checks. **Two independent reviews.** The first found one fault that could leave an app switched off with no record, and 14 smaller ones. The second found that the switch-off deletes widgets and was on by default, a session that ended early giving nothing back, guards that passed on an unreadable answer, and a switched-off app dropped from the record on a cut-short list: all four are fixed, the decisions are pure functions with tests, and each fixed sequence fails again when its fix is taken out. Not fixed: a VPN that is connected but not always-on, a live wallpaper and Samsung Pass or Wallet are not on the never-touch list (none is on the default list). **Nothing has run on the phone:** the command forms and their exit codes come from Android 16's code as LineageOS 23 has it [doc], not from Samsung's build. In the first session's `launch-trace.txt`, read the lines tagged "F7 game mode": "no app is stopped in this session, as the shell gave no reading of: …" means one read answers in another form on One UI, and the feature then does nothing, by design.

## The fed heap in place stands alone, and geometry in place only where it can be, version 1.4.24: patch 0109 (17 Dec 2026)

**Why.** Runner f7.5's final patches 0008 and 0009 ([kit/xbox-series/runner/README.md](../xbox-series/runner/README.md)) changed two of the switches 1.4.22 describes. This version corrects two preset texts and two notes; steps 1 and 2 of direct memory, back-pressure, the card heaps and the windows stay as they were.

**What changes,** in the game's page › its ⋮ menu › Try a set-up (F7 tests) › Variables and launch arguments… › Presets: LARP runners (vodka*.exe, larp*.exe), and swap for any game…:

- **direct memory · the fed graphics heap in place** (`LARP_F7_DIRECT_HEAP=1`) now works alone: `LARP_F7_DIRECT` need not be set, so it can be the only switch of a run. About 174 MB less on paper, not measured. 1 (the preset's) treats what shaders write through the heap as today, and nothing waits. 2, typed by hand under **Add or change variables…**, also tells the runner of each shader write when its submission lands: more exact, but the GPU's queues may wait for each other, so only if 1 shows wrong pictures.
- **direct memory · streamed geometry in place (last)** (`LARP_F7_DIRECT_PIECES=1`): how much it frees is not known, and may be little. A streamed geometry buffer gets no copy only when it begins on a 64 KB line, is 64 KB or longer and lies on pages the runner can use; every other buffer keeps its copy as before, so the switch only takes copies away. 600 to 770 MB is what all the copies held on 16 Dec, the most it could free, not what to expect. The log's first minute decides: `streamed buffers given no piece, bytes` against `streamed pieces kept with the switch on, bytes`. It still needs `LARP_F7_DIRECT` (1 or 2) and is still the last to try.
- **The pipeline guard** also knows Turnip F7mem3's own build ID (`d06260a2…`, F7mem2 plus a log of slow GPU submits, imported by hand, with no Driver… entry) stands for F7spill1's, so it keeps `pipelines/`.

**Version:** `versionName` 1.4.24, `versionCode` 53, the same signing key, on top of 0108. Checked: 0001–0109 apply on `c1dc119` with the same tree as the commit the patch was made from. Compiled alone with Kotlin 2.1.21 these pass: `F7EnvRulesTest` (11 tests, the heap and pieces assertions rewritten), `F7GamescopeRulesTest` (26, one more assertion), `F7MemoryRulesTest` (27), `F7GraphicsRulesTest` (15) and `F7HeapRulesTest` (8): 87 tests. **Built** by workflow run 49957710767 (run 128, 17 Dec) from `06aa01c`: `GameNative-F7-b55f492-app-modern-release.apk`, 169,773,947 bytes, SHA-256 `dac7ec253eedf931df2354e7e35689aef1beef92af5ebf389e7bad711665dd7c`, on `refs/builds/gamenative-f7` (`7efccf6b`); the unit tests, the signing check and the emulator install check next to the official app passed. Sent to the owner on 17 Dec. Not run on the phone. One text is behind the runner: since runner patch 0011 a game that remaps memory inside its graphics heap ends the run by itself when `LARP_F7_DIRECT_HEAP` is set ([the runner's page](../xbox-series/runner/README.md), patch 0011).

## The F7mem2 driver in the driver menu, version 1.4.23: patch 0108 (17 Dec 2026)

**Why.** Turnip F7mem2 (kit/turnip patch 0004, f7-turnip.yml run 16) is F7mem1k with the driver's spill memory made once at its largest, about 150 MB less in GTA VI's world (kit/turnip/README.md, patch 0004). It must keep the pipelines the game made on F7spill1 and F7mem1k.

**What changes.** The game's page › its ⋮ menu › Try a set-up (F7 tests) › **Driver…** lists **Banners-AIO r2 F7mem2** (downloads 2.7 MB on first use, checked against SHA-256 `c21860cb46b00585b6fe5b801615b02d95a6a22eb9f1f351df823e3938162f6d`). The pipeline guard (1.4.19) now knows F7mem2's own build ID (`28ee792b…`) stands for F7spill1's (`477940b5…`), so it keeps `pipelines/`; on 1.4.22 or older it would take F7mem2 for a new driver and remove them unless `F7_KEEP_PIPELINES=1` is set. Edit container › Environment takes `TU_F7_PVTMEM` (bytes a fiber, `WAVE:FIBER`, 4096:2048 without it). The direct-memory presets name F7mem2 or F7mem1k.

**Why the pipelines stay** (read in the sources, 17 Dec): Turnip's pipeline cache UUID is a hash of the build ID, the chip and the compiler's options (`tu_device_get_cache_uuid`); F7mem2 pins F7spill1's build ID and was built from the same Banners tag, Mesa commit and byte-identical patches 0001 to 0003 as F7mem1k; 0004 changes only the size of a buffer chosen when a shader is uploaded, which happens for cached shaders too, and no cached shader holds that size (`tu_shader_cache_process_blob`). The runner names its blob folder from VKD3D-Proton's blob header (its build, its interface key, the cache UUID), and its warm manifest's driver part is NVIDIA's version only, so neither moves. Keep VKD3D-Proton at 3.2 build 5 and `VKD3D_CONFIG` as it is: either changes the folder. A new runner build (f7.5) changes the warm manifest, not the blobs, unless it changes how it describes a pipeline.

## Direct memory in two steps, back-pressure, and smaller card heaps and windows, version 1.4.22: patch 0107 (17 Dec 2026)

**Why.** The runner's direct memory changed after a review against a sibling fork that already ships the idea: `LARP_F7_DIRECT` now takes two values, and the runner caps what it uses in place. The runner work also brought three more switches: back-pressure (the memory report's P6, whose app half is 1.4.21's pressure file) and two sizes from P2. 1.4.20's presets described the first design. This version corrects them and adds the new ones, one change per tap.

**The game's page › its ⋮ menu › Try a set-up (F7 tests) › Variables and launch arguments… › Presets: LARP runners (vodka*.exe, larp*.exe), and swap for any game…** now lists seven entries for runner f7.5. Each opens the Add dialog with its line filled in; nothing is set until **Apply**, and **Remove variables…** takes it out again, which is the way back. None has run on the phone:

| Preset | Sets | Expected saving [inferred], not measured | Needs, and what can go wrong |
|---|---|---|---|
| direct memory, step 1 · the game's loose memory in place (try first) | `LARP_F7_DIRECT=1` | not known alone (a part of step 2's) | runner f7.5, the F7mem1k driver (Driver…), VKD3D-Proton 3.2 build 5; wrong pictures or a crash |
| direct memory, step 2 · loose memory and the game's buffers in place | `LARP_F7_DIRECT=2` | about 650 MB | as step 1; it sets the same variable, so applying it replaces step 1 |
| direct memory · the fed graphics heap in place | `LARP_F7_DIRECT_HEAP=1` | about 174 MB | `LARP_F7_DIRECT` set too (1 or 2) |
| direct memory · streamed geometry in place (last) | `LARP_F7_DIRECT_PIECES=1` | 600 to 770 MB | `LARP_F7_DIRECT` set too (1 or 2); missing geometry or a crash |

*Corrected 17 Dec 2026 (1.4.24, above):* the fed heap does not need `LARP_F7_DIRECT`; it works alone. The geometry's 600 to 770 MB is the most it could free, not the expected saving: only buffers that begin on a 64 KB line lose their copy, and how much that frees is not known.
| slower streaming while the phone swaps (back-pressure) | `LARP_F7_BACKPRESSURE=1` | none: not a memory saver | runner f7.5; slower loading, or no effect at all |
| card heaps of 32 MB (less empty space) | `LARP_CARD_HEAP_MB=32` | 0.1 to 0.3 GB | runner f7.5; more heaps (allowed 8 to 64) |
| copies of loose memory cut on 1 MB (the riskier one) | `LARP_F7_WINDOW_KB=1024` | not estimated: smaller copies of memory the game touches in small pieces | runner f7.5; up to four times as many windows and mappings, and this game has hit the phone's mapping limit before; 2048 is the milder step (type it by hand) |

- **Direct memory.** The pages the runner uses in place stay in RAM (pinned for the GPU). The runner uses at most `LARP_F7_DIRECT_MAX_MB` of them, 1024 by default (0 lifts the cap). Raise it by hand only once a run's log shows the cap reached; with every direct switch on, more than 1024 MB may be asked for. Memory the runner cannot use in place keeps its copy. The runner's log line `title memory used in place` and its refusal counts show what moved. With a driver that lacks the host-memory import, the f7.5 runner keeps its copies and says so; an older runner ignores the switches.
- **Back-pressure.** While the phone swaps in, the runner turns far textures coarser sooner, stops growing its streaming pool and makes each newly streamed piece wait a few milliseconds. It reads the file the app writes once a second by itself from 1.4.21, so this variable is the only one to set. It is meant to keep the game alive and smoother while memory is short, not to free memory. Each change of level is a line in the runner's log (`back-pressure: level N …`). `LARP_F7_BACKPRESSURE_PACE_MS` (0 to 50, 20 without it) is the longest wait; 0 takes the waits out and keeps the rest. It has no preset: type it under **Add or change variables…**.
- **The other two.** `LARP_F7_WINDOW_KB` matters less once `LARP_F7_DIRECT` is on, as those windows are then used in place where the runner can.
- **Two presets, one variable.** Applying a preset puts its value over the one there, so steps 1 and 2 replace each other; the message after Apply now says so (`Replaced: LARP_F7_DIRECT was 1, now 2`), and the launch trace has the same.
- **Notes.** Each new variable, `LARP_F7_DIRECT_MAX_MB` and `LARP_F7_PRESSURE_FILE` included, now has its note in that message.

The savings are what each copy or heap held in the runs of 16 Dec (the 22:03 UTC run's minute 5, chain-inbox WLD120) and the runner work's own figures for the card heaps' empty space, not runs with the switches.

**Version:** `versionName` 1.4.22, `versionCode` 51, the same signing key, on top of 0106. Checked: 0001–0107 apply on `c1dc119` with the same tree as the commit the patch was made from. `F7EnvRulesTest` (11 tests, 1 new: two presets for one variable, applied in turn, leave the last value and say what they replaced; only `LARP_F7_DIRECT` is set to different values by two presets) passes when compiled alone with Kotlin 2.1.21, together with `F7MemoryRulesTest` (27), `F7GraphicsRulesTest` (14) and `F7HeapRulesTest` (8): 60 tests. The Apply message is in `F7Env.kt`, which needs the app's classes and was not compiled outside Gradle. Not built; not run on the phone.

## The swap pressure for the runner and how the kernel pages, version 1.4.21: patch 0106 (17 Dec 2026)

**Why.** The 22:37 UTC run of 16 Dec was paging-bound: about 280 MB a second read back from swap in the world, a median 0.7 fps, then the kill [F7]. The memory report's P6 slows the runner's streaming when swap read-back rises; its runner half is runner build f7.5's `LARP_F7_BACKPRESSURE=1` (the runner session's), this is the app's half. And the report's Measure 1 needed adb for the kernel's paging settings.

**What it does.** For a LARP runner (`vodka*.exe`, `larp*.exe`) the app sets `LARP_F7_PRESSURE_FILE` to `f7-pressure.txt` in `LARP_DATA_DIR` (here `A:\vodka-data\f7-pressure.txt`) and writes one line to it once a second, renamed into place: `v1 seq=… age_ms=0 level=0..3 swapin_mbs=… swapout_mbs=… refault_file_mbs=… avail_mb=…`. Level 1, 2 and 3 start at 30, 100 and 200 MB/s read back from swap, or under 1,500, 900 and 600 MB available, over the last 3 s; it rises at once and falls one step after 5 s calm. The trace gets `F7 mem pressure` at each change of level. A runner without the reader ignores the file. The container's own `LARP_F7_PRESSURE_FILE` wins; `0` turns it off. At the start the trace also gets `F7 mem paging`: lru_gen and its `min_ttl_ms`, `swappiness`, zram's `mm_stat` and `bd_stat`, and whether KSM exists, read by the app or through Shizuku (the shell can read these, not change them).

**Version:** `versionName` 1.4.21, `versionCode` 50, the same signing key, on top of 0105 (1.4.20, the runner session's: the F7mem1k driver entry and the direct-memory presets; its section is on that session's branch). Checked: 0104–0106 apply on 0103 with the same tree as the patch branch; `F7MemoryRules.kt` with its tests, compiled alone with Kotlin 2.1.21, passes 27 tests (four new). `F7Memory.kt` and `F7Runner.kt` need the app's classes and are checked by the workflow's unit-test run.

## Direct memory one tap each, and the F7mem1k driver, version 1.4.20: patch 0105 (17 Dec 2026)

**What it is for.** The runner keeps a second copy, for the GPU, of much of the game's own memory, and on this phone GPU memory is RAM that cannot be swapped. The F7 runner f7.5 (the single-copy work: [the runner's page](../xbox-series/runner/README.md), patches 0005 to 0011) is to let the GPU use the game's own pages instead, behind three switches. This version puts those switches in the menu, one change per tap, and the driver the game's container needs for them. No f7.5 runner was released when this was written (17 Dec, 00:25 UTC); until one is installed, the switches do nothing.

**The game's page › its ⋮ menu › Try a set-up (F7 tests) › Variables and launch arguments… › Presets: LARP runners (vodka*.exe, larp*.exe), and swap for any game…** has three new entries, titled `Vodka Legacy f7.5: direct memory · …`. Each opens the Add dialog with its line filled in; nothing is set until **Apply**, and **Remove variables…** takes it out again, which is the way back. None has run on the phone:

| Preset | Sets | Expected saving [inferred], not measured | Needs |
|---|---|---|---|
| direct memory · the GPU uses the game's own memory | `LARP_F7_DIRECT=1` | about 650 MB (the copies of the game's buffers and of its 4 MB windows) | runner f7.5, the F7mem1k driver (below), VKD3D-Proton 3.2 build 5 (every start puts it over a container's 3.2) |
| direct memory · the fed graphics heap in place | `LARP_F7_DIRECT_HEAP=1` | about 174 MB | the first |
| direct memory · streamed geometry in place (last) | `LARP_F7_DIRECT_PIECES=1` | 600 to 770 MB | the first; try it after the other two, as the game frees and reuses those pages while it streams |

*Corrected 17 Dec 2026 (1.4.22, above):* the runner's final switches differ from this table: `LARP_F7_DIRECT=1` is the loose windows alone, `=2` the windows and the game's buffers (the 650 MB), and the heap and the geometry need either; the runner caps what it uses in place with `LARP_F7_DIRECT_MAX_MB` (1024 by default). The savings are what each copy held at minute 5 of the 22:03 UTC run of 16 Dec (chain-inbox WLD120), not a run with the switches. With a runner older than f7.5 the switches do nothing. With a driver that lacks the host-memory import (F7spill1, for one), the f7.5 runner keeps its copies and says so in its log. What can go wrong: wrong pictures, missing geometry or a crash; then remove the switch.

**The game's menu › Try a set-up (F7 tests) › Driver…** offers **Banners-AIO r2 F7mem1k**: F7host1's host-memory import (kit/turnip patches 0001 to 0003, with a count of the driver's own GPU memory in `turnip-memory.log`), built with F7spill1's build ID so that it shares F7spill1's pipeline cache. It downloads 2.7 MB from the prerelease `f7-turnip-v27.0.0-20261215-r2-F7mem1k-run13`, installs it only if its SHA-256 is the pinned one (`7e7c483c…5a2f`) and applies it to the game; once installed it is listed as **Banners-AIO (all SoC) v27.0.0-20261215-r2-F7mem1k · imported**. Unlike F7host1, it is meant for the game's own container. 1.4.19 already keeps one cache for F7spill1 and F7mem1k (its pin table maps F7mem1k's own build ID `afe7f70d…` to F7spill1's `477940b5…`); 1.4.20 adds no pin. The cache F7spill1 made was removed on 16 Dec at 23:47 UTC, so the first start on either driver compiles every pipeline once (about 53 minutes); `F7_KEEP_PIPELINES=1` keeps the cache through later driver changes.

**For the owner, once runner f7.5 is out** (as the handoff says): install it as in the runner README, keeping the old one; in GTA VI's container pick **Driver…** › **Banners-AIO r2 F7mem1k**; add the first preset, keep memory savers A and B and `LARP_TEXTURE_DETAIL=2`; start cool, unplugged and well charged; play into the world; **Export AI Diagnostics…**. Add the second and third presets one run at a time.

**Version:** `versionName` 1.4.20, `versionCode` 49, the same signing key. Checked here: 0001–0105 apply on `c1dc119` with the same tree as the commit the patch was made from; the release's asset is 2,676,417 bytes and its SHA-256 matches the release's own `SHA256SUMS`; the zip's `meta.json` names the driver as pinned and declares no `tuBuildId`; 1.4.19's reader, run on the zip's `libvulkan_freedreno.so`, gives the ELF ID `afe7f70d…` and the cache ID `477940b5…`. `F7GraphicsRulesTest` (14 tests, 1 new), `F7HeapRulesTest` (8) and `F7EnvRulesTest` (10, the preset test extended; with GameNative's `EnvVars.java` and a stand-in for one Android annotation), compiled alone with Kotlin 2.1.21, pass (32 tests). The menu change is in `F7Setups.kt`, which needs the app's classes and was not compiled outside Gradle. Not built; not run on the phone.

## The pipeline guard keys on the driver's build ID, version 1.4.19: patch 0104 (16 Dec 2026)

**Why.** The run of 16 Dec 23:47 UTC on Turnip F7mem1k found the driver's folder name changed from F7spill1 and removed the runner's `pipelines/` (3,707 files) [F7, chain-inbox MRD17], though F7mem1k was built with F7spill1's build ID so that its pipeline cache UUID, and so its pipelines, are F7spill1's. Patch 0086's guard keyed the cache on the folder's name (MRD20).

**What it does.** The mark beside the runner's cache (`.f7-vk-fingerprint`) now names the driver by the ID Turnip makes its pipeline cache UUID from: a `"tuBuildId"` field in the driver's `meta.json` when a build declares one; else a known pin (F7mem1k's ELF ID `afe7f70d…` carries F7spill1's `477940b5…`, read from both downloads); else the `libvulkan_freedreno.so`'s own GNU build ID note. Only when no ID can be read (the system driver) is the name still used. A 1.4.18 mark naming the driver in use is taken once and rewritten, so updating the app keeps the cache. A real change of driver code still empties it once, as before; `F7_KEEP_PIPELINES=1` still keeps it always. The launch trace says which: `F7 cache: pipelines/ kept: the driver's build ID … is the one the cache was made with`.

**For the owner now.** The cache F7spill1 made is gone (removed on 23:47). From 1.4.19 on, F7spill1 and F7mem1k share one cache, and F7host1 (its own build ID, `dfe40331…`) still has a cache of its own.

**For a driver build that pins an ID** (Mesa's `-Dtu-build-id`): write the same ID into the zip's `meta.json` as `"tuBuildId"`, so the app needs no new pin.

**Version:** `versionName` 1.4.19, `versionCode` 48, the same signing key. Checked: 0001–0104 apply on `c1dc119` with the same tree as the patch branch; `F7GamescopeRules.kt` and its tests, compiled alone with Kotlin 2.1.21, pass 26 tests (four new), and its reader gives on the three prerelease drivers F7spill1 `477940b5…`, F7mem1k `477940b5…` (the pin) and F7host1 `dfe40331…`. The caller in `F7Runner.kt` needs the app's classes and was not compiled outside Gradle. **Built (run 126, 17 Dec):** `GameNative-F7-8bb80fb-app-modern-release.apk` (in two parts on `refs/builds/gamenative-f7`, `c5cf42e4`), SHA-256 `1439549810210166aea692d575c9850377791f87612a71907bc23e22dec7c825`; the unit tests, the signing check and the install check beside the official app on an Android 15 emulator passed. Not run on the phone.

## Driver… makes a glibc container bionic, version 1.4.18: patch 0103 (16 Dec 2026)

**Why.** The probe's container, a custom game, was glibc: its Config's General tab showed Container Variant bionic, but after saving the Graphics tab still offered only Vortek, Turnip, VirGL, Adreno and SD 8 Elite, with an empty VKD3D Version list [F7, the owner's screenshots of 16 Dec]. The Wrapper, and so any F7 Turnip, needs a bionic container.

**What it does.** The game's page › ⋮ › **Try a set-up (F7 tests)** › **Driver…** › any driver: if the container is not bionic, the app now writes what the Config's own switch to bionic writes: Container Variant bionic, the newest F7 Wine installed (7014 or newer; none installed: nothing is changed and the message says so), box64 0.3.7, the Wrapper's defaults with Max Device Memory 0, and DX Wrapper VKD3D with VKD3D 3.2 (GameNative's id `3.2-0`, which the F7 build 5 is put over at every start) at Feature Level 12_0. The message after Apply names the Wine and the VKD3D. A bionic container is changed as before (only the driver).

**Version:** `versionName` 1.4.18, `versionCode` 47, the same signing key. Checked: 0001–0103 apply on `c1dc119` with the same tree as the patch branch. The change is in `F7Setups.kt`, which needs the app's classes and was not compiled outside Gradle. **Built (run 125, 16 Dec):** `GameNative-F7-5a886f9-app-modern-release.apk`, 169,751,335 bytes, SHA-256 `66ef0eb31ebb14209b3f62ddb61affb2eedb9a9aea906839aa9f7733ff352735`, from `9a43f02c` on `refs/builds/gamenative-f7` (`d993f122`); `aapt2` reads package `app.gamenative.f7`, version 1.4.18 (code 47). Sent to the owner. Not run on the phone.

## Memory savers one tap each, the F7host1 driver and VKD3D-Proton build 5, version 1.4.17: patch 0102 (16 Dec 2026)

**What it is for.** The world load of GTA VI under the runner is about 3 GB short of memory on this phone (the 19:20 UTC run, below). This version puts every lever found on 16 Dec that needs no new build of the game's side into the menu, one change per tap, and brings the two lower layers of the single-copy project.

**The game's page › its ⋮ menu › Try a set-up (F7 tests) › Variables and launch arguments… › Presets: LARP runners (vodka*.exe, larp*.exe), and swap for any game…** has five new entries, titled `Vodka Legacy: memory saver A …` to `E`. (There is no menu item called Environment…; earlier lines of this page that say `Environment…` mean this path, or the stock Edit container › Environment.) Each opens the Add dialog with its line filled in; nothing is set until **Apply**, and **Remove variables…** takes it out again. None has run on the phone:

| Preset | Sets | Expected saving [inferred] | What can go wrong |
|---|---|---|---|
| Memory saver A · keep less spare (safe) | `LARP_UPLOAD_HEAP_RETAIN=0`, `LARP_ARENA_KEEP=64` | up to about 0.5 GB | a little more stutter in bursts of loading |
| Memory saver B · the alias pool shares its pages (needs runner f7.4) | `LARP_F7_ALIAS_TILED_WINE=1` | 600–800 MB (the pool held 1,094 MB for 255 MB of pages) | never tried on Wine or Turnip: wrong textures or a stop at the world load |
| Memory saver C · geometry buffers filled as needed | `LARP_WINE_NO_SPARSE=0` (the container has `1`) | up to about 300 MB | never tried on Turnip: missing geometry or an early stop; set it back to `1` |
| Memory saver D · smaller mesh-shader scratch | `LARP_MESH_EMU_MB=4` | about 128 MB | a very large draw cut off |
| Memory saver E · a hard cap on the streaming pool (needs f7.4; last resort) | `LARP_STREAM_TOTAL_CAP=1`, with ` --stream-budget 2500` typed under **Launch arguments…** | about 1 GB | a load that never finishes; off upstream for that reason |

**The game's menu › Try a set-up (F7 tests) › Driver…** offers **Banners-AIO r2 F7host1**: the F7spill1 driver plus the Vulkan extension that lets the GPU use memory the game already holds ([kit/turnip/README.md](../turnip/README.md), patch 0002). It downloads 2.7 MB, pinned to its SHA-256. **Use it in the probe's container, not the game's**: on a new driver build the game compiles every pipeline again (about 53 minutes once).

**VKD3D-Proton.** The F7 build that every start puts over a container's VKD3D 3.2 is now build 5, `3.2-f7host5` ([kit/vkd3d/README.md](../vkd3d/README.md)). For a game nothing changes; its build line in the log now ends with whether the driver offers the import.

**Version:** `versionName` 1.4.17, `versionCode` 46, the same signing key. Checked: 0001–0102 apply on `c1dc119` with the same tree as the build branch; `F7GraphicsRulesTest` and `F7HeapRulesTest` pass stand-alone with the new pinned driver and build, and the presets parse as variables only (the preset test itself needs the app's classes and runs in the workflow). **Built (run 124, 16 Dec):** `GameNative-F7-795092a-app-modern-release.apk`, 169,749,663 bytes, SHA-256 `bca1ae089a2253ee9583c9d6975ca8426fdbb0a2915355bec9f4a439af52e677`, from `2a8c3d6f` on `refs/builds/gamenative-f7` (`6c8ecb49`); `aapt2` reads package `app.gamenative.f7`, version 1.4.17 (code 46). The workflow's unit tests, signing check and the install check beside the official app (v1.4.1) on an Android 15 emulator passed. Not run on the phone. 1.4.16's build (run 123) was never handed over: 1.4.17 holds it.

## What the game's memory is, by kind, version 1.4.16: patch 0101 (16 Dec 2026)

**Why.** The run of 16 Dec, 19:20 UTC (1.4.14 with `--card-budget 4500` typed into the launch arguments, so 1.4.15's budget by hand) shows the budget doing what it was built for and still not enough [F7]. The runner logged the budget, loaded all 3,291 pipelines from its blobs in under a minute and, as the world loaded, stepped its streaming pressure from 0 to 4 in about a second. Its count of GPU memory still came to 6,481 MB: streamed textures 1,642, the alias pool 1,094, geometry 768, texture objects 721, copies of title memory 650, on the card in no pool 1,164. Streamed textures were only about 130–200 MB below the 18:57 run without a budget. Most of the rest cannot be thinned. Meanwhile the game's process held 6,849 MB of commit. At 121 s the phone had 681 MB available, 8,035 MB of GPU memory (which cannot be swapped) and the game's process at 8,074 MB, 6,976 MB of it in swap. The world drew at 3.9 fps once, then at 0.1–0.7 fps (1.5 to 10.5 s a frame): that is the "choppy". Android's kernel then ended the game. About 13.4 GB was wanted against about 9.7 GB free at the start, so the game is about 3 GB short [inferred from those figures].

What the 6.8 GB on the CPU's side is (the game's own heaps, the runner's copy of streamed data, Wine, the translator's code cache) and how well it compresses in swap decides which lever is next. No trace says it: the mappings census counts mappings, not what they hold.

**What it does.**

- **Once each at 4,000, 2,000 and 1,000 MB available**, the memory watch reads the game's `/proc/<pid>/smaps` and writes `F7 mem kinds`: the process's RAM and swap in all, and per kind of mapping (unnamed writable memory, `kgsl-3d0`, each library or file by name, never by path), with zram's own count: the pages' size, their compressed size and the ratio, and the RAM zram uses.
- **`ai-summary.md`** carries the last of these lines.

**What to expect.** If unnamed writable memory holds most of the swap and zram's ratio is under about 2 to 1, the CPU side is the game's and the runner's data and compresses poorly; then only less data helps (lower settings, the runner's f7.3, a single-copy runner). If `kgsl-3d0` or the translator's cache stands high, those are their own levers.

**Version:** `versionName` 1.4.16, `versionCode` 45, the same signing key. Checked: 0001–0101 apply on `c1dc119` with the same tree as the build branch; `F7HeldTest` (5 new tests) and `F7MemoryRulesTest` (28 tests in all) pass outside Gradle.

## A fixed GPU memory budget for a LARP runner, version 1.4.15: patch 0100 (16 Dec 2026)

**Why.** The run of 16 Dec, 17:42 UTC (1.4.14, F7 Wine 7041, the F7spill1 driver) was the first past the pipelines: all 2,705 were made in 53 minutes with no memory burst, so the driver fix holds [F7]. It then froze as the world loaded, and Android ended the app six minutes later. The runner's own count of GPU memory went from 2,539 to 6,906 MB and the phone's GPU memory to 8.5 GB, which cannot be swapped; the game was left about 1.2 GB of RAM for 8.8 GB of memory and stood at 0 fps [F7]. The runner thins far textures as its use nears the budget Direct3D reports, but Turnip's budget is the memory in use plus nine tenths of what the phone has free [doc: Mesa `tu_get_budget_memory`], so it rose from 6,504 to 7,489 MB with the use and the runner's streaming pressure stayed at level 0 (chain-inbox WLD97–WLD100, WLL32). The next run, at 18:57 UTC, loaded the pipelines from their blobs in under a minute, drew the world's first frames and hit the same wall within two minutes; the kernel ended the game (WLD103, WLL35).

**What it does.**

- **At launch a LARP runner gets a fixed budget.** A `vodka*.exe` or `larp*.exe` launch line with `run` gets the runner's own `--card-budget`, 30 % of the phone's RAM in whole hundreds: **4500** on the Fold 7. The trace says so (`F7 card budget: --card-budget 4500 added …`).
- **Another figure:** a game's menu › **Environment…** › add `F7_CARD_BUDGET_MB` with the megabytes (`0`: no budget added). A `--card-budget` typed in the launch arguments is left alone.
- **`ai-summary.md`, section 4,** gives the runner's own count of GPU memory (first, most, last), its budget's range, the highest streaming pressure level and the process's commit, and says whether the budget moved with free memory or a fixed one held.

**What to expect (untested).** The budget is a target, not a wall: the runner still places what the title needs past it [doc: `texheap.rs`, `cardmem.rs` `may_grow`]. In the 17:42 run about 4.1 GB of the 6.9 GB was neither streamed textures nor geometry, so the count should pass 4,500 and settle near 5 to 5.5 GB, with the streaming pressure at level 3 or 4 (far textures coarser) where it was 0, and the phone should keep more RAM for the game. Whether that is enough to play is what the run shows. If the picture is too coarse and memory allows, try 5500; a lower figure than 4500 changes little, as the pressure is already at its highest. **Result (19:20 UTC run, the same budget typed by hand on 1.4.14):** the pressure reached 4 at once and the count still came to 6,481 MB, past the 5 to 5.5 GB expected here; the game was ended by Android's kernel at 207 s (1.4.16, above).

**Version:** `versionName` 1.4.15, `versionCode` 44, the same signing key. Checked: 0001–0100 apply on `c1dc119` with the same tree as the build branch; `F7CardRulesTest` (8 new tests) and the `F7DiagRulesTest`, `F7RunnerRulesTest`, `F7MemoryRulesTest` and `F7HeapRulesTest` sets (79 tests in all) pass outside Gradle. **Built (run 121, 16 Dec):** `GameNative-F7-5e7dcfe-app-modern-release.apk`, 169,739,987 bytes, SHA-256 `9488f3faff9a3733570667d96267fb44aef77992f44526ea6d83a8a122fe981e`, from `6c4e8827` on `refs/builds/gamenative-f7` (`a2dbc0e7`); the install check passed; `aapt2` reads package `app.gamenative.f7`, version 1.4.15 (code 44). Not run on the phone.

## The F7spill Turnip from the driver menu, version 1.4.14: patch 0099 (16 Dec 2026)

**Why.** The naming run of 16 Dec, 16:02 UTC (1.4.13, F7 Wine 7041, `F7_NAME_BLOCKS=1`) answered who asks for the big native blocks [F7]: the Vulkan driver, 8,876 of 8,879 MB, and not for uploads. They are Turnip's shader compiler: when a huge compute shader runs short of registers, its spiller builds two tables for every basic block, each with an entry for every value. One shader of GTA VI had 8,592 blocks and 135,196 values: 8.9 GB, and Android ended the game. Every Turnip has this code, so the project rebuilt Banners-AIO r2 with a fix ([kit/turnip/README.md](../turnip/README.md); chain-inbox WLD92–WLD95, WLL30).

**What it does.**

- **A game's menu › Try a set-up (F7 tests) › Driver… › Banners-AIO r2 F7spill1** downloads the project's own zip (2.7 MB, from the prerelease `f7-turnip-v27.0.0-20261215-r2-F7spill1-run2`), installs it only if its SHA-256 is the pinned one (`7f1c7db6…6226`), and applies it to the game as the Banners-AIO arm does. Once installed it is listed as **Banners-AIO (all SoC) v27.0.0-20261215-r2-F7spill1 · imported**. The same zip can be imported by hand: Settings › Emulation › Driver Manager › Import ZIP.
- **The launch trace names the container's driver** (`F7 driver: wrapper <name>`).
- **`ai-summary.md` says what to do** when an allocation list shows the Vulkan driver holding most of 1 GB or more of big native blocks: pick the F7spill driver; or, when the run was on it already, that the cause is elsewhere and the lists should be sent.

**Version:** `versionName` 1.4.14, `versionCode` 43, the same signing key. Checked: 0001–0099 apply on `c1dc119` with the same tree as the build branch; `F7HeapRulesTest` (8 tests, 1 new) and `F7GraphicsRulesTest` (12 tests, 1 new) pass outside Gradle. **Built (run 120, 16 Dec):** `GameNative-F7-46f370b-app-modern-release.apk`, 169,733,699 bytes, SHA-256 `59ec1230da15ed48b90483d51fde296df6e652757a8f3a4af28b67325a3564cb`, from `8333c1fa` on `refs/builds/gamenative-f7` (`5a27fea4`); `aapt2` reads package `app.gamenative.f7`, version 1.4.14 (code 43). **Run on the phone on 16 Dec, 17:42 UTC:** the driver arm installed and loaded the F7spill1 driver and the trace named it (chain-inbox WLD97).

## Who asks for the big native blocks, and a block a write for a LARP runner, version 1.4.13: patch 0098 (16 Dec 2026)

**Why.** Four runs of 16 Dec, 13:37 to 13:57 UTC (1.4.12, runner f7.2; F7 Wine 7039 twice, 7040 twice) [F7]. 1.4.12's census showed what grows in the game's process, and it was not what the table below expected:

- **Wine's write watch is a steady share, and the switch removes it.** With `WINE_F7_WATCH_BLOCK_KB=2048` on F7 Wine 7040 the process held 50,866 mappings at its plateau, against 64,525 without. That run played 121.5 s at 30 fps, further than any before, and Android did not end it.
- **What grows is Android's own allocator.** From about 30 s the process gains mappings named `[anon:scudo:secondary]`, each about 512 KiB with a small unnamed guard beside it, at 500 to 1,300 a second. They stop by themselves at about 21,000 blocks, 10.5 GB, and they are really written. Only native code asks that allocator for memory: the Vulkan driver, its wrapper, Wine's Unix side, the preloaded libraries. Reading the wrapper's and Turnip's source did not say which.
- **Two of the four runs were ended by Android at about 50 s**, in the middle of that burst. The 13:53 run got through it and ended at 140 s with a mapping that failed as "not enough memory" at about 51,500 mappings; its logs do not say which limit that was (chain-inbox WLD83–WLD90).

**What it does.**

- **`F7_NAME_BLOCKS=1`: one test run that names who asks.** The game's menu › **Environment…** › **Presets: LARP runners (vodka*.exe, larp*.exe), and swap for any game…** › **Any game: name who asks for the big native blocks (one test run)**, then save; or type the variable under **Add or change variables…**. Android's allocator then keeps the call stack of every native block of 128 KiB to 4 MiB (its own debug feature, turned on by an environment variable; no root, nothing downloaded). When the game holds 2,000, 8,000 and 18,000 such blocks the app asks the game's process for its list, and writes `F7 heap` lines into the launch trace: the megabytes by the library that asked, then the five heaviest call stacks, each frame as `library+0xplace`, with the function's name where the library has names. `ai-summary.md` repeats the last list. **The game runs slower in this run, so take the variable out afterwards** (**Remove variables…**).
- **It never sends the signal blind.** The list is asked for with signal 47, which would end a process that has no handler for it. The app sends it only when the game's `/proc/<pid>/status` shows the handler; otherwise the trace says the recording did not load, and nothing is sent.
- **`WINE_F7_WATCH_BLOCK_KB=2048` by itself for a LARP runner** (`vodka*.exe`, `larp*.exe`), as `WINE_F7_MAX_SWAP_MB=0` already is. A value typed in **Environment…** is kept, and an empty one gives Wine's one page a write back. Needs F7 Wine 7040 or newer.
- **A denser census.** From 30,000 mappings, or while the allocator records, the game's mappings are read every 2 s and not every 10 s, and a census line is written every 1,000 from 45,000 (a burst added 7,500 mappings between two readings).
- **`ai-summary.md` quotes F7 Wine 7041's `F7 map:` lines** on a mapping that failed, and says whether the count was at the kernel's limit or below it ([kit/wine/README.md](../wine/README.md), row 0037).

**The two runs to make** (chain-inbox WLO21, WLO22), both on F7 Wine 7041:

1. **The naming run.** Add the preset, start the game, let it load as far as it gets, then **Export AI Diagnostics…**. List 1, at 2,000 blocks, is enough; it does not matter if Android ends the run later.
2. **An ordinary run.** Remove the variable, play past the world load until the run ends, export.

**Privacy.** The trace lines name libraries by file name, never a folder. The lists themselves stay in the session's folder (`heap-1.txt` and so on) and hold addresses and the process's list of mappings with full paths: they are not for the repository.

**Version:** `versionName` 1.4.13, `versionCode` 42, the same signing key. Checked: 0001–0098 apply on `c1dc119` with the same tree as the build branch; the app compiles; `F7HeapRulesTest` (7 tests, new) and `F7MemoryRulesTest` (23 tests, 2 new) pass outside Gradle. **Built (run 119, 16 Dec):** `GameNative-F7-a829b94-app-modern-release.apk`, 169,730,011 bytes, SHA-256 `68bff8d4c6e1d49c2346e096fa06cf882d610247bda8f6c572610f09e3f09a44`, from `6b6ac771` on `refs/builds/gamenative-f7`; `aapt2` reads package `app.gamenative.f7`, version 1.4.13 (code 42). Not run on the phone, and whether Android's recording loads in a Wine process is untried: if it does not, the trace says so.

## What the game's mappings are, version 1.4.12: patch 0097 (16 Dec 2026)

**Why.** The run of 16 Dec, 07:08 UTC (1.4.11, runner f7.1) was not ended by memory [F7]. 1.4.11's own lines show it: the kernel killed nothing, Android's killer wrote no kill line, the memory brake paused the game three times and the phone came through 19 GB of swap traffic. What ended it is the kernel's limit on mappings: the game's process held 40,964 at 51 s, 64,359 at 62 s and 65,523 at 73 s, of 65,530 allowed (`vm.max_map_count`, which an app cannot raise). At about 75 s the runner logged `physical pages: mapping failed … Not enough memory`, and the title stopped at its own breakpoint (chain-inbox WLD74–WLD76).

**What it does.** It measures; it changes nothing about how a game runs.

- **A census of the game's mappings.** Every 10 s the memory watch reads the game process's list of mappings and, when the count has grown (first from 5,000, then every 10,000 more, every 1,000 from 55,000), writes one trace line, `F7 mem maps`: the seven largest kinds by count, each with its protection, its size and how many are exactly 64 KiB or smaller.
- **What keeps neighbours apart.** The kernel joins two mappings that touch only when they have the same protection and, with a file behind them, show places in it that follow one another. The line counts the neighbours that fail each test: protection alone, a jump in the file, the same page shown again, protection with no file behind, and neighbours alike in all the list shows. It also names the file place that is mapped most often.
- **A note in `ai-summary.md`** when a session came within a tenth of the limit.

**How to read the line.** Each source has its own mark, and each has a different fix (chain-inbox WLO20). **What the phone showed (16 Dec):** none of the four rows led. The first row was a steady 14,000 mappings, which the switch removes; what grew was `[anon:scudo:secondary] rw-p` with an unnamed `---p` beside each, Android's allocator, a kind this table did not list (the 1.4.13 section above).

| The line shows mostly | It is most likely | The fix would be in |
|---|---|---|
| `no name` with `rw-p` and `r--p` in turn, many under 64 KiB, "without a file, by protection" high | Wine's write watch, one 4 KiB page at a write; the runner asks for it on all of the title's memory (chain-inbox WLD79) | F7 Wine 7040's test switch, `WINE_F7_WATCH_BLOCK_KB=2048` (the game's menu › **Environment…**; [kit/wine/README.md](../wine/README.md), row 0036) |
| `no name` with `rw-p` and `---p` in turn | an allocator, or the title itself, committing and giving back memory in pieces | the runner (its allocator's settings) or F7 Wine; nothing built yet |
| `memfd:…` with `r--s` and `rw-s`, many of 64 KiB, "by protection alone" high | the runner's write guards on views of the title's pages | the runner (coarser guards); nothing built yet |
| `memfd:…`, "a jump in the file" or "the same page again" high | the title's pages mapped out of order, or one page shown at many addresses | the runner (how it places pages); nothing built yet |

**Privacy.** A kind is a name (`memfd:…`, a library's file name, `[anon:…]`), never a folder path.

**Built (run 118, 16 Dec):** `GameNative-F7-999a664-app-modern-release.apk`, 169,709,531 bytes, SHA-256 `b5507222fb2b92c0cf02d7905368ae5a7aaff1b808b62d31df72bc0b3456ab10`, from `a43d339f` on `refs/builds/gamenative-f7`; `aapt2` reads package `app.gamenative.f7`, version 1.4.12 (code 41). The first try of the run failed before compiling (Maven Central answered "Could not find" for a library it holds); the same commit built on the second, and the workflow now retries on that answer. The side-by-side install check passed.

**Version:** `versionName` 1.4.12, `versionCode` 41, the same signing key. Checked: 0001–0097 apply on `c1dc119` with the same tree as the build branch; the app compiles; `F7MemoryRulesTest` passes outside Gradle (21 tests, 5 new). Run on the phone four times on 16 Dec (13:37–13:57 UTC): the census read the game's mappings each time (chain-inbox WLD83–WLD85).

## Who ended the run, and what the game's memory is made of, version 1.4.11: patch 0096 (16 Dec 2026)

**Why.** Five runs of 1.4.10 on 16 Dec ended three ways [F7]: Android's memory killer three times, the runner's exit code 3 once, and once the game's process was gone with no record (chain-inbox WLD65, WLD66). The trace could not say which of the killer's rules acted, whether the kernel itself killed a process, or what the game's 15 GB were made of. This patch records those; it changes nothing about how a game runs. The fix that is being tried is in the runner: [kit/xbox-series/runner/](../xbox-series/runner/README.md).

**What it does** (the first two need Shizuku ready: the game's menu › Memory… › **How to set up Shizuku**).

- **Android's memory killer in its own words.** At Play the trace gets `F7 mem killer` lines: the killer's settings (every system property with `lmk` in its name), its last kills, and from then on every kill as it happens (it ends background apps before it comes to the game, so its lines show it closing in). Each kill line carries the killer's reason, such as "low watermark is breached and swap is low" or "device is not responding". A session that recorded no end gets the killer's line for this app beside Android's record, in the next launch's trace and in `ai-summary.md`.
- **The kernel's counters while memory is low.** Under 3,000 MB available, each `F7 mem low` line also says how many MB a second go out to swap and come back, how much is read back from files (the one figure Android's killer counts as thrashing: chain-inbox WLD70), how often a program had to wait for the kernel to free memory, and how many processes the kernel itself has killed since Play. The session's last line, `F7 mem end`, has the totals: a kernel kill there explains a game that vanished.
- **What the game's memory is made of.** Every 10 s while memory is low: the game process's own RAM, its file pages, its shared memory and its own swap, and how many mappings it holds against the kernel's default limit of 65,530 (a mapping that fails ends a program with no memory message).
- **The game's menu › Memory… › Who ended the last runs?** The killer's last lines and settings, for reading on the phone.
- **A warning for `WINE_F7_MEMFD=0`** on `vodka*.exe` and `larp*.exe`, at Play and in the trace: remove it. Android ended a run without it too, and with it the runner's shared memory lives in files, whose pages count against the app in the killer's thrashing figure.

**Privacy.** The killer's lines name the apps it ended, so a trace or an export now holds the names of other apps on the phone: take them out before sharing one in public. Times in those lines are UTC.

**Built (run 117, 16 Dec):** `GameNative-F7-a215386-app-modern-release.apk`, 169,702,923 bytes, SHA-256 `7058b64599c7bcfa5919a0d3ab5c8e6760ddde36f606c10e30373a7b17717b92`, from `8c4a6857` on `refs/builds/gamenative-f7`; the build job passed and `aapt2` reads package `app.gamenative.f7`, version 1.4.11 (code 40); the side-by-side install check passed.

**Version:** `versionName` 1.4.11, `versionCode` 40, the same signing key. Checked: 0001–0096 apply on `c1dc119` with the same tree as the build branch; the app compiles; `F7MemoryRulesTest` passes outside Gradle (16 tests, 7 new). Run on the phone on 16 Dec (07:08 UTC): the killer's settings were readable through Shizuku (Samsung's `ro.slmk.*`), the kernel's counters and the game's parts were written, and the mapping count named what ended the run (the 1.4.12 section above); no kill line of Samsung's killer has been seen yet, as it ended nothing in that session.

## Memory that tells the truth to a LARP runner, and a record when Android ends the app, version 1.4.10: patch 0095 (16 Dec 2026)

**Why.** The owner reported a crash "at 1094 pipeline out of 2000+" and sent a 1.4.9 export. The export was made 45 s into a running session and holds no crash; what it does show [F7]: the app's last three exits were Android's `LOW MEMORY`, and in this run available memory fell from 9,999 MB to 4,513 MB in 25 s while the runner made its pipelines and the world loaded. The runner sizes that work by Windows "commit headroom", and Wine counted the phone's 20,479 MB of compressed swap as page file, so the runner was told of about 24 GB with 4.5 GB available and its own low-memory guards never acted (code read; chain-inbox WLD42–WLD47, WLL12, WLL13). That Android's kill is what ends the run at 1,094 is the most likely reading, not a proven one: a killed session left nothing to export. This patch closes that gap as well.

**What it does.**

- **Honest memory for the runner.** For `vodka*.exe` and `larp*.exe` the app sets `WINE_F7_MAX_SWAP_MB=0` by itself (trace line `F7 mem: WINE_F7_MAX_SWAP_MB=0 for …`), unless the game's menu › Environment… already sets the variable. F7 Wine **7038** or newer reads it ([kit/wine/README.md](../wine/README.md), patch 0034); an older Wine ignores it. For any other game: the game's menu › Environment… › **Presets: LARP runners (vodka*.exe, larp*.exe), and swap for any game…** › **Any game: count none of the phone's swap as page file**.
- **A fast memory watch.** Twice a second through the whole session; nothing is written while memory is plentiful. Under 3,000 MB available a line `F7 mem low` every 5 s, under 1,500 MB every 2 s, each with how fast memory falls, the game's size and the kernel's memory pressure when readable. Under 1,500 MB background processes are ended again (Shizuku, at most every 20 s).
- **A record when Android ends the app.** At the next Play, or when a game's menu › **Export AI Diagnostics…** lists the sessions with no game running, a session with no end gets one: Android's own reason (`LOW MEMORY`, a crash, …), how long it had run, its launch trace and its last memory lines. `ai-summary.md` shows them under "before the end:". So after a kill: open the app again, the game's menu › Export AI Diagnostics…, pick the top session.
- **Memory brake (a test, off).** The game's menu › Memory… › **Memory brake**: under 600 MB available the game is paused for at most 1.5 s so the phone's swap can catch up, then goes on (sound stutters during a pause). Three pauses in a row that free nothing turn it off for that session. Try it only if honest memory alone is not enough.
- **Preset "LARP: low memory (this phone's 16 GB)"** now also keeps no drawn and no world-load pipelines (`LARP_KEEP_DRAWN_PIPELINES=0`, `LARP_KEEP_WORLD_LOAD=0`) beside `LARP_PRELOAD_THREADS=low`: the second thing to try.
- **Summary:** a flag when swap was counted as page file and the commit still free was 4 GB or more above the available memory; a note when the variable is set on a Wine that does not read it.
- **Privacy:** the trace's earlier-exit times are UTC now (the phone's own time gave its zone away in a shared trace).

**Not changed:** VKD3D-Proton build 4 stays. Its app names do not match `vodka-legacy.exe`, so mesh shaders are off for it as before; a build that turned them on would change the cached pipelines in the middle of this test.

**Built (run 116, 16 Dec):** `GameNative-F7-263ed4b-app-modern-release.apk`, 169,685,059 bytes, SHA-256 `02486caa5ffe206543a806f3af1d1d8383c123e9e13954143f5487be14af5d7d`, from `6e7311e1` on `refs/builds/gamenative-f7`; the build job passed, the side-by-side install check was still queued when this was written.

**Version:** `versionName` 1.4.10, `versionCode` 39, the same signing key. Checked: 0001–0095 apply on `c1dc119` with the same tree as the build branch; `F7MemoryRulesTest`, `F7RunnerRulesTest`, `F7EnvRulesTest` and `F7DiagRulesTest` pass outside Gradle. Not run on the phone.

## Banners-AIO v27.0.0-20261215-r2 from the driver menu, version 1.4.9: patch 0094 (16 Dec 2026)

**Why.** The owner asked for the Banners-AIO of 15 Dec on the fork. The app cannot carry the driver (no GPU driver blobs in this repository), so a game's menu › Try a set-up (F7 tests) › **Driver…** gets an arm, **Banners-AIO v27.0.0-20261215-r2 · downloads 2.7 MB on first use**. Picking it and tapping Apply downloads the project's own release zip, installs it into GameNative's driver list (what Settings › Emulation › Driver Manager › Import ZIP does) and sets it for that game with `TU_DEBUG` `noconform,nolrz`, as every driver arm does. Nothing is fetched until you tap Apply.

**The pin.** The zip is installed only if its SHA-256 is `3de1fb7f892f6cc2bd1e0408f6507a71a15c8d60ce59946008f831395edff487` (`Turnip-v27.0.0-20261215-r2-Banners-AIO.zip`, 2,671,682 bytes, read 16 Dec 2026; its `meta.json` names it `Banners-AIO (all SoC) v27.0.0-20261215-r2`, Vulkan 1.4.370, `libvulkan_freedreno.so` reports Mesa 27.0.0-devel git-3ce7068f30). If the project replaces the file, the install is refused and nothing changes; the pin is then moved by a new patch after the new file is read.

**What the release holds** [doc, the project's own source, read 16 Dec 2026]: its `patches/one/one_fixes.py` says that on 13 Dec 2026 it ported DroidDeck's v1.6.0 fixes, `1abc5c7` ("AIO: add the DD-Turnip v1.6.0 fixes our AIO lacked", 13 Dec 23:19 in the author's zone): command-stream BOs released on reset (the "CS BO leak" fix), retained link-time-optimisation NIR kept serialized, pipeline layout sets mapped onto hardware slots (the "multi-set slot mapping"), an alpha-precision fix for A8xx under KGSL, a device-local-only memory type, and `VK_EXT_descriptor_heap` only behind `TU_EXPERIMENTAL=descriptor_heap`. So the first AIO tag with them is 20261214; the 15 Dec r2 has them too. From Mesa itself, between the 9 Dec build the 7036 run used (`8eea9f60f7`) and r2: `tu: don't close vm_bind_fence_fd before finishing remaining BOs`, `tu/a8xx: QCTDD11454083_indexed_draw_degenerate_prims quirk` (11 Dec) and `freedreno,tu: don't dereference fs->compiler in emit_fs_inputs()` (11 Dec). Whether any of this helps GTA V or LARP on the Adreno 830 is untested.

**Not changed:** the mesh and task shader question (V30 and Banners drivers differ there); the `F7 vkd3d driver` build line of VKD3D build 4 records it for the next run.

**Built (run 115, 16 Dec):** `GameNative-F7-5a4e1e4-app-modern-release.apk`, 169,668,699 bytes, SHA-256 `af57775ecb780f0d193531f77ca32dc1aa905119e4d975fe4aea4f274cb5d0b3`, from `d4415961` on `refs/builds/gamenative-f7`. The build job passed; the side-by-side install check was still running when this was written.

**Version:** `versionName` 1.4.9, `versionCode` 38, the same signing key. Checked: 0001–0094 apply on `c1dc119` with the same tree as the build branch; `F7GraphicsRulesTest` passes outside Gradle. Not run on the phone.

## VKD3D-Proton build 4, a play service, Game mode when memory is low, refusal reasons, LARP presets, version 1.4.8: patch 0093 (15 Dec 2026)

**Why.** The owner's upgrade spec of 15 Dec, checked against the 7036 run's own logs first. That run [F7]: Banners-AIO listed `VK_EXT_mesh_shader`, yet LARP printed `host device: mesh shaders supported=false`; 3,967 MB was available at Play with swap full, 1,577 MB a minute later; no reason for any Direct3D 12 refusal reached a log, as GameNative runs VKD3D-Proton at `VKD3D_DEBUG=err` and VKD3D-Proton writes most reasons at WARN.

**What changes:**

- **VKD3D-Proton F7 build 4** (`3.2-f7relax4`, 9323; `kit/vkd3d/README.md`, Build 4) is put over any VKD3D 3.2 at every start, as build 3 was: mesh shaders without barycentrics for `vodka.exe` and `larp.exe`, and an `F7 refused (E_INVALIDARG): <reason>` line at ERR before each refusal. The launch trace copies each reason (`F7 vkd3d refused`, the first 12), VKD3D-Proton's word on mesh shaders (`F7 vkd3d mesh`) and the build line with its mesh fields (`F7 vkd3d driver`); the d3d12core.dll sync says whether build 4's marker is there.
- **A foreground service for the whole session** (`F7PlayService`, special use): from Play to the session's end, with a quiet notification "Playing: <game>". It matters when the owner switches to another app: the game is then a foreground service, not a cached app Android ends first. No wake lock. At Play the trace also gets `F7 battery` (Unrestricted or Optimized); when Optimized and Game mode is off, a notice names Settings › Apps › GameNative F7 › Battery › Unrestricted.
- **Game mode when memory is low.** Under 8,500 MB available at Play, Game mode runs for that session by itself if Shizuku is ready (the game's menu › Memory… › **Game mode by itself when under 8,500 MB is free at Play**, on by default). Without Shizuku a notice says how much is free. The trace line is `F7 mem guard`.
- **ai-summary.md:** the verdict counts the refusals (`E_INVALIDARG`, `0x80070057`) and gives the first reason; section 4 lists each reason once with its count, from `wine-console.log` and `guest-stdout.log` together, and the mesh shader lines; the verdict also says whether the program saw mesh shaders and, if not, why (VKD3D-Proton's workaround, or a driver without task shaders). The guest output section adds its first 30 lines.
- **LARP presets** (Try a set-up › Variables and launch arguments… › **Presets for LARP runners**): four sets from LARP's own `docs/environment-variables.md`, each opening the Add dialog filled in, set only on Apply: `LARP_PIPELINE_WAIT_MS=8`; `LARP_PRELOAD_THREADS=low` with `LARP_KEEP_DRAWN_PIPELINES=0`; `LARP_STALL_S=5`; `LARP_MEMORY_ORPHANS=1` (experimental in LARP's own words). Whether vodka.exe reads each one is not known.

**Already true, or left out, and why:**

- *TU_DEBUG without `sysmem`:* already so on the Wrapper path (the 7036 trace: `TU_DEBUG=noconform`); GameNative adds `sysmem` only for Turnip 25.2/25.3 and VirGL.
- *No VECTORTSO and MEMCPYSETTSO under Intermediate:* GameNative's Intermediate preset already sets both to 0. The 7036 run used **Stability**, which turns them on: Edit container › Emulation › FEXCore Preset.
- *`NTSYNC_NO_SIGUSR1_BLOCK=1`:* not read anywhere, in our Wine source or the app, so not set.
- *`LARP_KEEP_DRAWN`, `LARP_PLACE_MOVE`:* the first is `LARP_KEEP_DRAWN_PIPELINES`; the second is not in LARP's source.
- *"Mesh shaders supported=true on Banners-AIO at 12_1":* expected only if Banners' emulated mesh path also offers task shaders, as Direct3D 12 needs both for mesh shader tier 1; the new build line says which.

**Version:** `versionName` 1.4.8, `versionCode` 37, the same signing key. It installs over 1.4.7.

**Built (run 114, 15 Dec):** `GameNative-F7-009b683-app-modern-release.apk`, 169,664,747 bytes, SHA-256 `901a963d981140ef4e302e28a73260303e5250d29ae091d648b83198cf4b5846`, from `7f0a7ad8` on `refs/builds/gamenative-f7`. It also carries 1.4.7's Files….

**Checked:** 0001–0093 apply on `c1dc119` (`git am`) and give the same tree as the build branch; `F7DiagRulesTest`, `F7GamescopeRulesTest`, `F7GraphicsRulesTest` and `F7EnvRulesTest` pass outside Gradle (71 tests). Not run on the phone.

## Files…: copy, paste and edit inside a game's container, version 1.4.7: patch 0092 (15 Dec 2026)

**Why.** The owner asked to copy and paste files and folders into a container's game and home folders, update binaries and runners several files and folders at a time, and edit `.ini` files for start-up options and ordinary PC upkeep. GameNative's own Import Files takes single files only, into the game folder, C:, Documents or AppData, and nothing can be edited, renamed or deleted.

**Where:** a game's menu › **Files… (edit, copy, paste, .ini editor)**. The **Place ▾** button switches between:

- the game's folder, **C:**, the Windows user folder (Documents, AppData), `C:\windows\system32` (64-bit DLLs) and `syswow64` (32-bit);
- the container's own folder (its Linux home, with `.wine` and `.config`) and each drive letter the container has (A:, D:, E:…);
- marked **shared**, as a change there reaches every container that uses it: the Wine or Proton runtime this container runs, every installed content (Wine, DXVK, VKD3D, drivers) and the system image (Z:).

**What it does** (`F7Files`, `F7FileOps`, `F7FilesRules`):

- **Select** with a long-press or the tick box; Back clears the selection, then goes up. **Select all** selects the whole folder.
- **Copy** or **Cut**, open another folder, **Paste**. The clipboard stays when Files… closes, so files go from one game's container to another's. A folder pasted onto a folder of the same name **merges** into it: a runner, a DLL set or a mod's folder tree is updated in one paste. If a name is already there it asks: **Replace** (files replaced, each keeping its permissions, so a runner's binary stays executable), **Skip** (what is there stays) or **Keep both** (`name (2).ini`).
- **Rename**, **Delete** (with a list and a warning, no undo), **New…** (folder, text file), **Import…** (several files, or a whole folder with everything in it, from the phone's picker), **Export…** (to a folder the picker opens), **Details** (Windows path, size of a folder, permissions), **Make executable** (a Linux program or script in a runner).
- **Edit**: tap a text file (`.ini`, `.cfg`, `.json`, `.xml`, `.reg`, `.bat`, `.txt`, `.toml`, `.yaml`, `.vdf` and more; any other file up to 4 MB as **Edit as text**). The editor shows the encoding and line endings and writes the file back the same way: UTF-8 with or without its mark, UTF-16 as Windows writes `.reg` and many `.ini` files, or the single-byte ANSI code page, and CRLF or LF. **Find** and **Next** search (case ignored), **Wrap** wraps long lines. The first save keeps the original beside it as `name.f7-original`; the file's menu › **Restore original** puts it back. A file that is not text opens read-only.
- **Safety:** a copy or a delete never follows a link (a prefix's `dosdevices` links reach the whole image: `z:` is `/`), a folder cannot be pasted into itself, a file is written to a temporary file and renamed into place, so nothing is left half-written, and the trace records each paste, delete and save as `F7 files`.

**Version:** `versionName` 1.4.7, `versionCode` 36, the same signing key. It installs over 1.4.6.

**Checked:** 0001–0092 apply on `c1dc119` (`git am`); `F7FilesTest` passes outside Gradle and in the workflow's Gradle run (12 tests: UTF-8, UTF-16 with and without its mark, ANSI and binary round trips, names, a folder merged with Replace keeping a binary executable, Skip and Keep both, links copied and deleted as links, a folder into itself refused, move and Stop). Not run on the phone.

## Game mode: stop every app that is not essential while you play, version 1.4.6: patch 0091 (15 Dec 2026)

**Why.** The owner asked for the fork to close every non-essential app when a game starts, keep them closed while it runs and protect the game. The Memory menu could already stop a hand-ticked list (patches before 0091); Game mode does it for every app the owner installed, by itself.

**What it does** (`F7GameMode`, through Shizuku; nothing is disabled or uninstalled):

- **At Play,** every app the owner installed (`pm list packages -3`) loses background running (Android's Restricted mode: `appops RUN_ANY_IN_BACKGROUND ignore`), then is force-stopped; then `am kill-all` ends every idle cached process, the system's included.
- **Never stopped:** GameNative and its F7 build, Shizuku, the keyboard, the home screen, the phone and messages apps, accessibility services, notification listeners (a watch's companion app, for example) and the voice assistant, all read from the phone's settings at each start, plus the owner's own keep list. System apps are never stopped.
- **The game is protected:** this app goes on the battery whitelist and into the active standby bucket, and Android's child-process limit is turned off (as Developer options › Disable child process restrictions does).
- **While playing,** every 30 s any stopped app that has a process again is stopped again, and the trace says which.
- **At the session's end** every app gets its background running back, and the whitelist and standby bucket are set back; the child-process limit stays off. If the app was closed before it could give them back, the next Play does it, or Memory… › Game mode: give back now.
- A stopped app sends no notifications until it is opened again, so put a messenger you need on the keep list.

**To use it:** Shizuku running and allowed (Memory… › How to set up Shizuku). Then a game's menu › Memory… › **Game mode at every Play** (switches on and off), **Game mode: apps to keep running…** (tick music, voice chat or a controller's app), **Game mode: what it would stop now** (the list, before you trust it), **Game mode: give back now**. The session's `trace` shows each step as `F7 game mode`.

**Version:** `versionName` 1.4.6, `versionCode` 35, the same signing key. It installs over 1.4.5.

**Built 15 Dec 2026:** `GameNative-F7-53fd505-app-modern-release.apk` (workflow run 111, from `b8259d51`; its first run, 110, failed on a name clash in `F7GameMode.kt`, and 111's first try on a Maven Central 429), SHA-256 `c1660a583c947f472ac61c27e245a0bf5507f2b7f2ae295e350cd9f4dc559638`, `versionCode` 35 / `versionName` 1.4.6; the unit tests, signing check and install check passed.

**Checked:** 0001–0091 apply on `c1dc119` (`git am`). Not run on the phone.

## What became of a game's sound output, and the code at a fault, in `ai-summary.md`, version 1.4.5: patch 0090 (15 Dec 2026)

**Why.** One title breaks at the same place in every run on the Fold 7: frame 82, an `int3` when its own audio command buffer is full. The minidump of session `fa1u` holds no running Wine audio stream [F7], and no log says which audio call went wrong ([report 24](../../research/24-wrapper-loader-and-console/README.md), section 7). F7 Wine 7034 (patch 0030 in [`kit/wine`](../wine/README.md)) writes every audio call with its result to the session's event log; this patch puts those lines where the owner reads them.

**What it does** (`F7DiagRules.audioFlag`, `audioSection`):

- **Section 1, the verdict,** gets one line on sound when something is wrong: **no sound stream was ever opened**, **a sound stream was opened but never started**, the number of failed audio calls with the first one's name and result in plain words, or how often the device's buffer was full (F7 Wine then gives the game an empty update instead of an error).
- **Section 4** lists the audio events, oldest first: the driver picked, each interface asked of the device, each stream's `initialize`, `start`, `stop` and `release`, and every spatial-audio call (`spatial.stream` with its static mask, object counts, format and period, `spatial.begin` when its result changes, `spatial.not_implemented` for a call Wine does not have). Every failed call is kept (16 at most) and marked **failed** with its meaning; the rest up to 28 lines.
- **With F7 Wine 7035 or later** (patch 0031 in [`kit/wine`](../wine/README.md)), section 4 also lists the game's code bytes at an unhandled exception and at its callers, in full, as hex (`exception.code` events), so a disassembler can read them; one line in the verdict says they were recorded. The bytes are the game's code: they stay in the session folder and the summary on the phone; paste them into a chat, never into the repository. `WINE_F7_CODE_AT="module+0xoffset,…"` in the container's Environment adds places of your choosing.
- Nothing changes for a session on an F7 Wine before 7034: it writes no `audio.` events, so the summary has no sound lines.

**To use it:** the game's menu › Edit container › General › Wine version, pick `proton-11.0-2-arm64ec-7034` (Settings › Contents imports the `.wcp` first), start the game once, then share `ai-summary.md` from Download/F7/sessions/ as before.

**Version:** `versionName` 1.4.5, `versionCode` 34, the same signing key. It installs over 1.4.4.

**Built 15 Dec 2026:** `GameNative-F7-64d4872-app-modern-release.apk` (workflow run 109, from `65942ee2`), 169,545,682 bytes, SHA-256 `f14176c91a6d442b919f72025ab1c98d02bf74be726fdf03623bcf282c59a455`, `versionCode` 34 / `versionName` 1.4.5, `libf7vkcap.so` inside; the workflow's unit tests, signing check and install check passed (an earlier run of this version, 108, was cancelled to add the code-bytes section).

**Checked:** 0001–0090 apply on `c1dc119` (`git am`); `F7DiagRulesTest` passes outside Gradle (28 tests, two new: a stream never started, a full device buffer, a healthy stream, a long list that keeps its failure; and the code bytes listed in full without counting as exceptions). Not run on the phone.

## GameNative's rebuilt wrapper files by default, Max Device Memory under Gamescope, the runner's crash report and console output, version 1.4.4: patch 0089 (15 Dec 2026)

**Why.** After the run on F7 Wine 7032 two task documents asked for an app 1.4.4. Checked at the sources ([report 24](../../research/24-wrapper-loader-and-console/README.md)): the picked driver never loaded because this fork's wrapper archives of 27 Nov hold a driver loader that needs `libandroid.so`, which fails inside a game on a Samsung phone (GameNative fixed it on 4 Dec, #2562); the crash at `[addr 1]` is LARP's known sound ending, not a graphics one; and what the runner printed was thrown away by Wine's console. **Nothing here has run on the phone.**

**What changes:**

| What | Detail | Where to read it |
|---|---|---|
| Wrapper archives | GameNative's rebuilt ones (Wrapper, Wrapper-v2, legacy and leegao of 4 Dec; Wrapper-gamenative of 12 Dec) are the default for every game. Each is fetched at the next Play and checked by SHA-256 after the download and before every use; a file that fails is deleted and fetched again, and a start that cannot fetch uses the 27 Nov archive and says so. The 27 Nov set stays selectable | the game's menu › **Try a set-up (F7 tests)** › **Graphics parts…** › **Wrapper archives, for every game…** |
| Loader check | At every start the app reads what the unpacked driver-loader libraries need. One that needs anything outside `libc`, `libdl`, `liblog` and `libm` gets a notice with the menu path | `f7-launch-trace.txt`: `F7 driver loader …` |
| The shim's failure | A `dlopen libadrenotools.so failed` line gets a notice naming the cause | on screen, once a session |
| Max Device Memory under Gamescope | `libf7vkcap.so`, a Vulkan layer with instance functions only (`app/src/main/cpp/f7vkcap.c`, built by `tools/build-f7-vkcap.sh`, linked against `libc` alone). The app writes its manifest into the container's `.local/share/vulkan/implicit_layer.d` at every Gamescope start and removes it otherwise. Device-local heaps and their budgets read no more than the container's Max Device Memory in the game's processes; `gamescope*`, `Xwayland*` and `xkbcomp*` are never capped. Off: container variable `F7_VKCAP=0` | `F7 vkcap: in "…": driver "…", device "…", Vulkan x.y.z, subgroup=[a..b], mesh_shader=0 or 1, heap0 N MiB reported as M MiB (…)` in the trace and section 4; a trace line when no such line came |
| The crash report | For a runner's `crashes.log`: the last whole report (exception, *known cause*, *what helps*, registers, frames) with the known cause first, and a plain sentence when it is about sound. For the title's crash log: its first 45 lines, then only pool lines with a count | `ai-summary.md`, section 4 |
| Console output | `WINE_F7_CONSOLE_LOG` = `<session folder>/guest-stdout.log` (F7 Wine 7033, patch 0029; an older Wine leaves the file empty). Past 24 MB it is trimmed: the first 1 MB is kept once as `guest-stdout.head.log`, the last 2 MB as `guest-stdout.prev.log`. Section 4 shows its sound lines at full width, `host device` lines, warnings and errors, and the last 60 lines. Off: container variable `F7_CONSOLE_LOG=0` | `ai-summary.md`, section 4, "What console programs printed" |
| The VKD3D line | Says what is picked and what runs: "… as picked, run as 3.2-f7relax3 (F7 build 3, put over any 3.2 at every start)" | `F7 graphics:` in the trace; Graphics parts… |

**Not done, and why:** no rebuild of GameNative's Gamescope payload or its shim (the cause is in the wrapper archive, and the layer does the heap cap and the driver line); no change to the game's library path (report 22); no `cmd` wrapper around the game's command (it would change how every game starts; Wine 7033 does it for every console program instead); no VKD3D rebuild.

**Version:** `versionName` 1.4.4, `versionCode` 33, the same signing key. It installs over 1.4.3.

**Built 15 Dec 2026:** `GameNative-F7-46c1a27-app-modern-release.apk` (workflow run 107, id 49494910781, from `0ee60456`), 169,540,002 bytes, SHA-256 `ba2396d95e4e811431e868c25fbceec1b32132f05a8eff987ba3e4f0f276f93e`; `libf7vkcap.so` is inside and needs `libc.so` alone; the workflow's unit tests (`F7VkCapRulesTest` among them) and its emulator install beside the official app passed. On `refs/builds/gamenative-f7` in two parts. Not run on the phone.

### How 0089 was checked

- All 89 patches apply to a clean `c1dc119`, and the result is the tree that was compiled.
- `:app:compileModernDebugKotlin` and `:app:compileModernDebugJavaWithJavac` pass.
- `F7DiagRulesTest`, `F7GraphicsRulesTest`, `F7GamescopeRulesTest` and the new `F7VkCapRulesTest` (62 in all) pass, compiled and run outside Gradle. New tests cover the wrapper default and its SHA-256 list, the loader check, the VKD3D label, reading a library's needed list, the shim advice, the crash report cut from `crashes.log`, the sound sentence, the console part and the layer's manifest and decision.
- The loader libraries of all five rebuilt archives were read with `readelf -d`: `liblog`, `libdl`, `libc` only. The 27 Nov ones list `libandroid.so`.
- The layer, built for the desktop, was run under Mesa's software driver through a `$HOME/.local/share/vulkan/implicit_layer.d` folder: heap size and budget read the cap, a process named `gamescope-wl` is left alone, a program started through `linker64` is named rightly, and without `F7_VKCAP=1` nothing is loaded. A stress program under the address and undefined-behaviour sanitizers reported nothing. Its Android build runs only in the workflow, which fails if the library needs more than `libc`, `libdl` and `libm` or is missing from the APK.
- **Not checked:** whether the phone's Vulkan loaders load the layer; whether a picked Turnip loads with the rebuilt archives; anything on the phone.

## The runner's own logs in the session folder, and the callers of a fault: patch 0088 (15 Dec 2026)

**Why.** A fifth spec of 15 Dec parsed the minidump of the FSR runner's crash and read the fault at `ntdll.dll+0xDBC08` as `RtlEnterCriticalSection(NULL)`. It is not: it is Wine's conversion of an x64 context with no AVX block, which F7 Wine 7031 (patch 0027) guards ([report 23](../../research/23-xstate-context-fault/README.md)). This patch puts what is needed to follow such a crash in the session folder. **Nothing here has run on the phone.**

**What changes:**

| What | Detail | Where to read it |
|---|---|---|
| The runner's logs | At each session's end, before anything is cleaned up: `play.log` (LARP's `logs` folder beside `bin` and `data`, the program's folder, `LARP_DATA_DIR\logs`, `%LOCALAPPDATA%\larp\logs`), each title folder's `crashes.log` and `temp\*.crash.log`, `stalls.log`, and a crash dump of this session up to 32 MB. A log over 2 MB keeps its last 2 MB | the session folder's `runner/`, listed in `runner/index.tsv`; the trace line `F7 diag: runner logs: N found, M written during this session` |
| A dump left by a session that never ended | When `F7 larp` removes a stale dump at a start, it is copied into the new session's `runner/` first, with the `.crash.log` files beside it | `runner/earlier-dump-…` |
| ai-summary.md, section 4 | "Runner logs": which logs were found and whether this session wrote them; LARP's `host device` lines (what it found the GPU can do); the lines about refused work; the last 40 WARN and ERROR lines of this session's `play.log`; the last lines of `crashes.log`, a `.crash.log` and `stalls.log` | Export AI Diagnostics… |
| The callers of a fault | On F7 Wine 7031, `exception.unhandled` carries `frames` and `stack` (`module+0xoffset`); each gets a line of its own under the exception | section 4, `  - frames: …` |
| Wine's own context line | `F7 context: CONTEXT_XSTATE without an AVX block …` (patch 0027) is read from the whole `wine-console.log` and listed with the errors | section 4 |

**Version:** `versionName` 1.4.3, `versionCode` 32, the same signing key. It installs over the 1.4.3 of patch 0087.

### How 0088 was checked

- All 88 patches apply to a clean `c1dc119`, and the result is the tree that was compiled.
- `:app:compileModernDebugKotlin` and `:app:compileModernDebugJavaWithJavac` pass, with no warnings from the changed files.
- `F7DiagRulesTest` and `F7RunnerRulesTest` (29 in all) pass, compiled and run outside Gradle; four new tests cover the frames lines, Wine's context line, where LARP's logs are looked for, and the runner part of section 4 (the fresh `play.log` chosen, colour codes taken out, the last 40 of 51 warnings).
- LARP's log places were read in its source (`larpcity/larp` at `7a30928`); its `temp\*.crash.log` was not found there and is looked for because the spec names it.
- Not checked: anything on a device; the copy itself on Android's storage.

## Inline ray queries that never hit, DirectX DLLs kept native, a Gamescope driver preflight, version 1.4.3: patch 0087 (15 Dec 2026)

**Why.** A fourth spec of 15 Dec quoted a crash of the FSR runner under Gamescope (`ntdll.dll+0xdbc08`, at 38 s) and put it down to "Requested rayquery but not exposed by device", a shader with an inline ray query (DirectX Raytracing 1.1) refused by VKD3D-Proton. Each claim was checked in [report 22](../../research/22-ray-query-stub-and-dx-sync/README.md). **Nothing here has run on the phone.**

**What changes:**

| What | Detail | Launch-trace line |
|---|---|---|
| VKD3D-Proton 3.2 F7 | Pinned to build 3 (`3.2-f7relax3`, 9322, [kit/vkd3d](../vkd3d/README.md)): an inline ray query compiles as a ray that never hits, on any driver here. Fetched once, about 2 MB | `F7 vkd3d: synced d3d12core.dll (…, relax_wave_size=default_on, stub_rayquery=default_on) …`; then `F7 vkd3d driver: build 3.2-f7relax3, ray_query=0, ray tracing tier 0, stub_rayquery=on, relax_wave_size=on, heap0=<N>MiB` |
| The DirectX DLLs | When `dxgi.dll`, `d3d11.dll`, `d3d12.dll` or `d3d12core.dll` in the container is one of Wine's own (builtin or placeholder), the launch copies the wrapper's again. One line names each with its size and SHA-256. `WINEDLLOVERRIDES` gets `dxgi=n,b;d3d12=n,b;d3d12core=n,b` (VKD3D) or `dxgi=n,b;d3d11=n,b` (DXVK) for the names the owner's own entry does not mention | `F7 dxgi: synced native dxgi.dll, d3d12.dll, d3d12core.dll (already in place): …`, or `F7 dxgi: NOT native: …` |
| The runner's cache folder | `LARP_CACHE_DIR=A:\vodka-cache` resolves through Edit container › Drives when the prefix's drive link is missing; a folder that cannot be found is said, not skipped. Build 3's new `d3d12core.dll` changes the cache mark, so `pipelines/` is removed once | `F7 cache: driver or VKD3D differs … removed pipelines/ (N files); shaders/ and dstorage/ kept` |
| Gamescope, before the start | Whether `libadrenotools.so` is on `LD_LIBRARY_PATH`, the two hook libraries are in `ADRENOTOOLS_HOOKS_PATH`, the picked driver's file is there, and its soname | `F7 gamescope preflight: libadrenotools.so …; hooks …; driver '…' (on the phone, soname …): nothing in the way` |
| Gamescope, during it | The shim's own lines (`gn-vkshim: …`, its reasons are always written) go to the trace. When the memory map shows the picked driver was not loaded, the shim's full log is armed for the next start, once | `F7 vkshim: gn-vkshim: …`; `F7 gamescope driver: the shim's own log … is armed for the next start …` |
| ai-summary.md, section 4 | The whole `wine-console.log` (not its last lines) is read for VKD3D-Proton's errors, warnings and F7 lines and the shim's lines, each once with its count, errors first | a line such as ×2 err:vkd3d-proton:… |
| Launch arguments | Line breaks typed or pasted into Launch arguments become spaces | |

**Not done, and why** (report 22 has the evidence):

- **`LD_LIBRARY_PATH` without Gamescope's own folder for the game.** Gamescope's Vulkan file names its shim library by bare name, and the shim needs the Wayland and xcb libraries in that folder, so the game could no longer find its Vulkan driver at all. The spec's cause (a soname clash) does not fit how libadrenotools loads a driver either; the preflight line and the shim's own lines now name the cause on the phone.
- **The heap clamp and the `gn-vkshim: guest driver=…` line inside the shim.** Both need a rebuilt Gamescope payload, which this repository does not build (as for 0086). VKD3D-Proton's own line gives `heap0`, and DXVK's DXGI is still told the cap (`dxgi.maxDeviceMemory`, patch 0084).
- **FSR DLLs into the program's folder and `LARP_FSR_PATH`**: already done by 0085.

**Version:** `versionName` 1.4.3, `versionCode` 31, the same signing key. It installs over 1.4.2.

### How 0087 was checked

- All 87 patches apply to a clean `c1dc119`, and the result is the tree that was compiled.
- `:app:compileModernDebugKotlin` and `:app:compileModernDebugJavaWithJavac` pass, with no new warnings.
- `F7GamescopeRulesTest`, `F7PeRulesTest`, `F7DiagRulesTest`, `F7RunnerRulesTest`, `F7GraphicsRulesTest` and a test of the launch-argument cleanup (61 in all) pass, compiled and run outside Gradle. New tests cover the soname reader (on a made-up ELF file), the preflight line, build 3's log line, the ray-query stop, Wine's DLL marks, the DLL overrides and the whole-log scan.
- The two build 3 packages were downloaded from their release and their SHA-256, profiles, machine types and strings checked.
- Not checked: anything on a device.

## Gamescope on GameNative's newer files, the driver read from the game's memory map, a pipeline cache made new once: patch 0086 (15 Dec 2026)

**Why.** A third spec of 15 Dec said the picked Banners-AIO driver was still passed over under Gamescope ("supported range is [64, 64]"), and asked for a list of guards with acceptance lines. Each claim was checked in [report 21](../../research/21-gamescope-payload-and-wave32/README.md). **Nothing here has run on the phone.**

**What changes:**

| What | Detail | Launch-trace line |
|---|---|---|
| Gamescope's files | The app now fetches GameNative's payload **20261213.3** (was 20261121.1) and loads the daemon library that belongs to it. Its driver shim takes drivers the old one refused and reports a driver package that did not load. The first Gamescope start downloads about 18 MB | `F7 gamescope: payload 20261213.3; …` |
| Which driver really runs | About 25 and 70 seconds into a Gamescope session, the app reads every session process's memory map and names the Vulkan driver library loaded there. A notice appears when it is not the picked one | `F7 gamescope driver: mapped (N processes read): <path> (the picked driver) in <programs>` or `… (Gamescope's own Turnip, NOT the picked driver) …` |
| What VKD3D-Proton saw | From the F7 VKD3D build 2's own line: the driver's name and its wave sizes | `F7 vkd3d driver: driver "…" (…), subgroup=[32..64] (…)` |
| The FSR runner's pipeline cache | `<LARP_CACHE_DIR>/pipelines/` is removed once when the driver, the Gamescope payload or `d3d12core.dll` differs from the mark in `.f7-vk-fingerprint`, and at the first check. `shaders/` and `dstorage/` stay. `F7_KEEP_PIPELINES=1` (a container variable) keeps it | `F7 cache` |
| One line for the checks before a start | The count of staged DLLs and the runtime check; `msvcp140_1.dll` and `msvcp140_2.dll` are checked for bitness too | `F7 preflight: staged FidelityFX (N DLLs) + verified x64 vcrun140/d3dcompiler_47` |
| The VKD3D line | Now with the file's SHA-256 | `F7 vkd3d: synced d3d12core.dll (<bytes> B, sha256=<12 hex>, relax_wave_size=default_on) …` |
| VKD3D-Proton 3.2 F7 | Pinned to build 2 (`3.2-f7relax2`, [kit/vkd3d](../vkd3d/README.md)); fetched once, about 2 MB | |

**The way back.** Any game's menu › Try a set-up (F7 tests) › Gamescope and the driver… › **Gamescope files**: tap to go back to GameNative's older 20261121.1, for every game. Close GameNative F7 fully and open it again; the next Gamescope start fetches the other files. If the newer library cannot load, the app goes back by itself. The menu's title shows the files in use.

**How the newer library gets in.** The build workflow fetches `libgamenative_drm.so` from GameNative's commit `1bcd8bd0` into the APK as `libgamenative_drm_n.so` and checks its SHA-256 (`d0df8ddf…`). It is not in this repository. The older library stays beside it. The two export the same 20 JNI functions.

**Not done:** a memory cap and a new log line inside Gamescope's driver shim. Both need a rebuilt Gamescope payload, which this repository does not build. The checklist lines `gn-vkshim: guest driver=…` and `Memory Heap[0]: Size: 4096 MiB` will therefore not appear; the two `F7 … driver` lines above carry the same facts, and the game is still told the cap through DXGI (patch 0084).

**Version:** `versionName` 1.4.2, `versionCode` 30, the same signing key.

### How 0086 was checked

- All 86 patches apply to a clean `c1dc119`, and the result is the tree that was compiled.
- `:app:compileModernDebugKotlin` and `:app:compileModernDebugJavaWithJavac` pass.
- `F7RunnerRulesTest`, `F7GamescopeRulesTest`, `F7GraphicsRulesTest`, `F7DiagRulesTest` (47 in all) and `F7EnvRulesTest` pass, compiled and run outside Gradle. One new test pins that a semicolon inside a variable's value stays in the value.
- Both payload archives answered on GameNative's download host (15 Dec). The newer library's exported functions and the Java method names it calls were compared with the older one's: the same.
- The two VKD3D packages were downloaded from their release and their SHA-256, profiles and strings checked.
- Not checked: anything on a device, the newer payload in this app included.

## The FSR runner's FidelityFX DLLs, VKD3D-Proton 3.2 relax_wave_size in every container, version 1.4.2: patch 0085 (15 Dec 2026)

**Why.** Run `5gsr`, quoted in a follow-up spec of 15 Dec, stopped twice. First, error 126 for `amd_fidelityfx_upscaler_dx12.dll` and `amd_fidelityfx_framegeneration_dx12.dll` after `LARP_FSR_PATH` moved to another folder. Then "Required WaveSize range [32, 32]" and a crash, with the container still holding GameNative's `d3d12core.dll`. Each claim was checked in [report 20](../../research/20-fsr-runner-wave-size/README.md). **Nothing here has run on the phone.**

**What it does on every start:**

| Where | What | Launch-trace line |
|---|---|---|
| A program that runs FSR (`LARP_FSR_PATH` set, `vodka.exe`, or `amd_fidelityfx_*` beside it) | Copies the two FidelityFX DLLs (x86-64, not empty) from anywhere on the game's drive, three folders deep, into the program's folder and `LARP_FSR_PATH`, with the other `amd_fidelityfx_*.dll`, `libxess.dll`, `d3dcompiler_47.dll` and `SDL3.dll` of their folder; `d3dcompiler_47.dll` and `SDL3.dll` also from the program's sibling folders. A notice names any DLL not found | `F7 fsr: staged N FidelityFX/runtime DLLs into <folder> and <fsr folder>` |
| The same program | msvcp140, vcruntime140, vcruntime140_1, concrt140 and d3dcompiler_47: a 32-bit copy in the container's upper layer is removed when the one below is 64-bit; a missing one is named | `F7 fsr runtimes` |
| `LARP_DATA_DIR` | Deletes `*/temp/00000000-0000-0000-0000-000000000000.dmp` | `F7 larp` |
| A container on VKD3D 3.2 | Puts this repository's relax_wave_size build (x86-64, or ARM64X where system32 holds ARM64X) over `d3d12.dll` and `d3d12core.dll` when they differ by SHA-256. No container wipe. The build is fetched once (about 2 MB) and checked against its SHA-256 | `F7 vkd3d: synced d3d12core.dll (<bytes> B, relax_wave_size=default_on)` |

`relax_wave_size` runs a shader that asks for 32-wide waves at 64 instead of refusing it. It can give a wrong picture instead of a crash. Two ways out:
- for one game, the game's menu › Try a set-up (F7 tests) › Graphics parts… › **relax_wave_size on VKD3D 3.2 for this game** (tap to turn off);
- any game, `VKD3D_CONFIG=no_relax_wave_size`.

f7diag's DLL load failures now say whether the file exists, its machine and which of its imports are missing.

**Not bundled:** AMD's DLLs. The repository holds no binaries, and the split DLLs are FidelityFX SDK 2.x, not 1.1.4 as the spec said. Keep your own copies anywhere on the game's drive.

**Version:** `versionName` 1.4.2 (`versionCode` 29), as asked, with the same signing key, so it installs over the earlier F7 APK. The code is still GameNative `c1dc119` (1.4.1's), and GameNative 1.4.2's own changes are not in it.

### How 0085 was checked

- All 85 patches apply to a clean `c1dc119`, and the result is the tree that was compiled.
- `:app:compileModernDebugKotlin` and `:app:compileModernDebugJavaWithJavac` pass.
- `F7RunnerRulesTest` (7), `F7GraphicsRulesTest`, `F7GamescopeRulesTest` and `F7DiagRulesTest` (40 in all) pass, compiled and run outside Gradle; the workflow runs the first three.
- The two VKD3D packages were downloaded from their release and their SHA-256, profiles, machine types and switch name checked.
- Not checked: anything on a device.

## Gamescope and the driver, stale DirectX DLLs, leftover processes: patch 0084 (15 Dec 2026)

**Why.** A task spec of 15 Dec, cut off after its first change, reported that under Gamescope the picked driver (a Banners-AIO Turnip, the Qualcomm package `qcom-849`) was ignored for the payload's own Turnip, that Max Device Memory did nothing, that a game stopped on a 32-wide-wave shader, that old `d3d12.dll` files stayed in containers and that `linker64` processes piled up. Each claim was checked at its source in [report 19](../../research/19-gamescope-driver-spec-check/README.md). **Nothing here has run on the phone.**

**What to do now.** For a game that must run the driver you picked: Edit container › Graphics › **Display Server** › **X11**. New containers on this phone start in Gamescope, and this app's Gamescope files (payload 20261121.1) refuse Qualcomm driver packages.

Any game's menu › Try a set-up (F7 tests) › **Gamescope and the driver…**:

| Item | What it does |
|---|---|
| **Driver check for the next start** | Turns on the Gamescope driver shim's own log for one start (`GNDRM_LOG_VKSHIM=1`; slower, as it logs every frame), then turns itself off |
| **Use X11 for this game** / **Use Gamescope for this game** | The same setting as Edit container › Graphics › Display Server. X11: your driver always loads, Gamescope's upscaling and HDR go |
| **The last start's driver line** | `gn-vkshim: loaded custom driver '<path>' -> <driver>`, or `FALLBACK: …` with the shim's reason, or which driver DXVK or VKD3D-Proton saw |

On a Gamescope start, the launch trace gets two lines:

- `F7 gamescope`: the payload, the driver asked for (full path), the prediction, and the wrapper settings that do nothing there.
- `F7 gamescope driver`: the verdict.

There are two notices, one before a known refusal and one after a fallback. Max Device Memory is carried over to `DXVK_CONFIG` `dxgi.maxDeviceMemory`, which changes only what the game is told.

On every start:

- "Required WaveSize range [32, 32]" (*corrected 15 Dec 2026*, reports 20 and 21: this said to turn FSR off as "an Adreno has no 32-wide waves"; the F7 VKD3D-Proton 3.2 build runs such a shader, and Banners' A8xx Turnip offers 32-wide waves) and "Lacking support for single texel alignment" (use a Turnip, or X11) get a notice.
- The DirectX DLLs are copied again when the container's differ by SHA-256 from the picked package's, or a built-in archive comes from another app build.
- Orphaned linker64 processes from earlier sessions are ended (SIGTERM, then SIGKILL; never a shader-cache replay).

The Gamescope shim itself is not changed: its fixes need payload 20261212.2 or later with its matching `libgamenative_drm.so` (GameNative #2613). *Corrected 15 Dec 2026:* this said that means moving the fork's base; patch 0086 brings payload 20261213.3 and its library to the app without that.

### How 0084 was checked

- All 84 patches apply to a clean `c1dc119`, and the result is the tree that was compiled.
- `:app:compileModernDebugKotlin` and `:app:compileModernDebugJavaWithJavac` pass.
- `F7GamescopeRulesTest` (10) and `F7ScopeTest` (9) pass, compiled and run outside Gradle; the workflow runs both. GTA V's tests menu now has 25 items, any other game's 27.
- Not checked: anything on a device; the shim's log lines on payload 20261121.1 (read from its 21 Nov source).

## Variables and launch arguments in one place, and every tests-menu item on every game: patches 0082 and 0083 (15 Dec 2026)

**Why.** The owner asked that every option GTA V has in the tests menu, the switcher included, be usable on any game, and for an option to set environment variables and launch arguments (a list of seven variables and a launch line came as a screenshot). The answers on frame generation ("FSR ×3") and on that list are in [report 18](../../research/18-any-game-options-and-frame-generation/README.md). **Nothing here has run on the phone.**

### What is where

Any game's menu › **Try a set-up (F7 tests)**:

| Item | What it does |
|---|---|
| **Variables and launch arguments…** (every game, GTA V too) | **Add or change variables…**: type or paste `NAME=value`, one per line or several on a line; bullets, code marks and a leading `set` or `export` are dropped, a Windows path keeps its backslashes, `NAME=` with nothing after it removes the variable, a line that is not a pair is left out and named. **Remove variables…**: tick and remove. **Launch arguments…**: one field, the same as Edit container › General › **Exec Arguments**. **Show everything the next Play gets**: the program, the arguments, every variable |
| **This game's program…** (games that are not GTA V) | The start of the name of the game's own program, without folders or `.exe`. Empty: the container's program. Type it when a launcher or a runner starts the game. Launcher memory… and the late-pad test wait for a program of that name; after 150 s without one the app says so |
| **Saves…** | GTA V: as before. Any other game: **Choose the save folders…** once (the list offers the folders under the Windows user's Documents, Documents/My Games, Saved Games and AppData; Windows' and Wine's own are left out), then **Snapshot the saves now** and **Restore: …**. A snapshot records where each part belongs; a restore first keeps the saves of that moment. A ticked set over 1 GB is refused as a cache. A game that saves beside its program is not covered |
| **In-game settings to try…**, **Controller feel…** › In-game aim settings, the 960x540 and Cool 30 pop-ups | GTA V: its own menus, with ticks read from its settings file. Any other game: the same advice in general words, nothing read back, closed by a tap |
| **Launcher memory…** | Any other game: Off, Pages only, The whole browser. They end the processes of a launcher's built-in Chromium browser 60 s after the game's program starts. Not for a game that draws its own menus with a built-in browser |
| **Low-memory graphics** | GTA V: writes its settings file, as before. Any other game: a guide of the same steps |
| **Frame generation…** | Every arm on every game, the game's own FSR 3 included (a general guide; only for a game whose menu offers it) |
| **More tests…** | Pad late and launcher pages are listed on every game; only "low memory", the writer of GTA V's settings file, stays GTA V's |

GTA V's menu has 24 items, any other game's 26. GTA V's behaviour is unchanged: its program prefix is still `GTA5`, its guides and save folder the ones it had. Set-ups A–F and their driver defaults stay GTA V's; other games set the same things one at a time (Set-up… W1–W4, **Driver…**, **DirectX 12 level…**, **Graphics parts…**).

**S: becomes A: (patch 0083).** GameNative mounts the game's own install folder as **A:** (it starts a game as `A:\…` and sets `WINEPATH=A:\`). A set-up written for another PC often names S:. A variable value or launch argument pasted here that names an S: path gets A: instead, unless the container has an S: drive of its own (Edit container › **Drives**); the message names what changed. **Point S: paths at A:, the game's drive** (the last line of Variables and launch arguments…) does the same to what the container already holds. Only S: is moved, and only where it starts a path (after a space, a quote, `=`, `;`, `,` or `(`).

The pad is held back on another game only with **More tests…** › pad late. With Launcher memory… set and pad late off, the app only watches for the game's program and leaves the pad alone.

### How 0082 was checked

- All 83 patches apply to a clean `c1dc119` with `git am`, and the result is the tree that was compiled.
- `:app:compileModernDebugKotlin` and `:app:compileModernDebugJavaWithJavac` pass.
- `F7EnvRulesTest` (7, the S:-to-A: rule included) and `F7ScopeTest` (9) pass, compiled and run outside Gradle; the workflow runs both.
- Not checked: any dialog on a device; launcher memory on a launcher other than Rockstar's; Saves on a second game.

## VKD3D-Proton 3.2 and DXVK 3.2.1 in one tap, the shader model default, `d3dcompiler_47.dll`, a program that is not a Windows program: patches 0080 and 0081 (14 Dec 2026)

**Why.** A third task spec of 14 Dec asked to bring in VKD3D-Proton 3.2, GameNative's wrapper of 12 Dec and DXVK 3.2.1, to stop `VKD3D_SHADER_MODEL=6_0` from hiding shader model 6.6, to route a game's own `d3dcompiler_47.dll` in, and to catch a container pointed at a console program. The spec arrived cut off after its Part 1.2. Each claim was checked at its source in [report 17](../../research/17-graphics-sync-spec-check/README.md); several were wrong, and the patches follow the sources, not the spec. **Nothing here has run on the phone.** No package and no DLL is stored in the repository or in the APK: the app fetches the packages on the phone.

### Patch 0080: Graphics parts…

Any game's menu › **Try a set-up (F7 tests)** › **Graphics parts…** (GTA V's menu has it too). The title shows what the container has now.

| Item | What a tap does |
|---|---|
| **VKD3D-Proton 3.2 · x86-64 code** | Selects GameNative's own "VKD3D 3.2" (in its list since 11 Dec) for this game, fetching it first if needed. The same as Edit container › Graphics › **VKD3D Version**, in one tap |
| **DXVK 3.2.1 · x86-64 code** | Fetches WinlatorWCPHub's package (GameNative's list ends at 3.1.1), installs it only when its SHA-256 is the one read on 14 Dec, and selects it as **DXVK Version**. Its `dxgi.dll` is the one a DirectX 12 game loads too. Async is switched off with it (3.x has no async patch) |
| **VKD3D-Proton 3.2 · ARM64EC**, **DXVK 3.2.1 · ARM64EC** | The same from WinlatorWCPHub's ARM64EC packages, against their SHA-256. Refused unless the container's Wine is an arm64ec build. Untested: try them only after the x86-64 ones ran. For GTA V the menu adds why the x86-64 VKD3D stays the first choice (chain L15.9) |
| **Back to VKD3D 3.1 and DXVK 2.4.1-gplasync** | GameNative's defaults again |
| **VKD3D-Proton switches (VKD3D_CONFIG)…** | Tick boxes for `no_descriptor_heap` (3.2's way back from its new default; it changes nothing on today's Adreno drivers, which list no descriptor heaps), `nodxr`, `single_queue`, `skip_application_workarounds`, `skip_driver_workarounds`. Other words already in `VKD3D_CONFIG` are kept |
| **Wrapper archives, for every game…** | *(Corrected 15 Dec 2026, patch 0089: from 1.4.4 GameNative's rebuilt archives are the default; the 27 Nov ones load no picked driver on this phone, report 24.)* *As tested* (the 27 Nov archives, the default) or *GameNative's newest* (Wrapper, Wrapper-v2, legacy and leegao of 4 Dec; Wrapper-gamenative of 12 Dec). One setting for the whole app; the archive is fetched at the next Play, and when it cannot be fetched that launch uses the 27 Nov one and says so |
| **What the next Play gets** | The DX Wrapper, both versions, the shader model, the feature level, `VKD3D_CONFIG`, the driver and the wrapper set |

**The shader model default.** GameNative writes `VKD3D_SHADER_MODEL=6_0` into every new container, and VKD3D-Proton then reports exactly 6.0, whatever the driver can do. From this build, at Play: when the container's DX Wrapper is VKD3D, the variable is still exactly `6_0`, and the container asks for feature level 12_1 or 12_2 or uses VKD3D-Proton 3.1 or newer, the variable is taken out, once per container, with a notice. Not for GTA V (its own defaults handle it). A shader model picked in **DirectX 12 level… › Shader model…** (patch 0077) is never touched, 6_0 included: to go back, pick 6_0 there.

**The launch trace** gets one line, `F7 graphics`: the wrapper, both versions, the wrapper set, the shader model, the feature level, `VKD3D_CONFIG`.

**Not built, and why** (report 17, "What was left out"): no cherry-pick of GameNative's manifest change (the app reads the list from GameNative's master); no swap of the wrapper archives for everyone (a choice instead); no newer `gn-vkshim` (it is part of the Gamescope payload, which upstream changed together with app code); no deleting of `vkd3d-proton.cache` (VKD3D-Proton refuses another build's cache by itself).

### Patch 0081: what the program is, and which shader compiler it gets

At Play, for a container whose program is a file the app can find (a custom game, a GOG or Epic game, a program picked in the menu; a Steam game started by its app id has none), the app reads the first 4 KB of the program and writes one trace line, `F7 program`.

- **Not a Windows program.** A file with no PE header (an Xbox 360 or original Xbox program, a Switch program, a Linux program, an archive), a PE file whose subsystem is not Windows' (2 window, 3 console; 14 is Xbox), or one for a processor other than x86, x86-64 and Arm64, gets a notice that says what it is and what to pick: "made for Xbox (PE subsystem 14, x86-64), not for Windows… Pick the Windows .exe that runs the game". The launch is not stopped. The same sentence heads the dialog at game's menu › **Run Installer / Setup.exe…** › **Pick a program…**, whose title then reads **"X is not a Windows program"**.
- **`d3dcompiler_47.dll`.** Wine already prefers a real copy over its own for this DLL (its build is marked prefer-native), so a copy beside the game works without any setting. The check looks for the file in any letter case beside the program and then in the container's `system32` (or `syswow64` for a 32-bit game):
  - a real copy of the game's width: `d3dcompiler_47=n,b` is added to that launch's `WINEDLLOVERRIDES` (it changes nothing on this Wine and holds on any other), and the trace says "used first";
  - a copy of the other width: a notice, as Wine cannot load it and silently uses its own compiler;
  - a `WINEDLLOVERRIDES` entry of the owner's that says builtin or off for it: a notice, and the entry is left alone;
  - no copy: the trace says "Wine's compiler".
- **Where the copy comes from.** The owner's own Windows or the game's redistributables. Nothing of Microsoft's is fetched, bundled or stored by the app or this repository. Put it **beside the game's `.exe`**, not in `system32`.

No Wine patch: F7 Wine already writes `process.spawn_fail` when a program cannot be created.

### How 0080 and 0081 were checked

- All 81 patches apply in order on `c1dc119` with `git am`.
- The app's Kotlin and Java compile with both (Gradle, `:app:compileModernDebugKotlin` and `:app:compileModernDebugJavaWithJavac`, the modern flavour the F7 build uses).
- `F7GraphicsRulesTest` (7 tests) and `F7PeRulesTest` (7 tests) pass, here and in the build workflow's tests-only run 49420672189 (14 Dec). No APK holds these two patches yet: the newest is run 98's, patches 0001–0079.
- The four packages were downloaded, their SHA-256 taken, unpacked and their DLL headers read (report 17, section 1). GameNative's own VKD3D 3.2 package is on a host the session could not reach and was not read.
- Not checked: anything on the phone; that GameNative's server holds the 4 Dec and 12 Dec wrapper archives under the names upstream's list gives (the app falls back if not).

## The switcher on every game, playing from a drive, free space, ICU: patches 0077–0079 (14 Dec 2026)

**Why.** Two requests of 14 Dec: "Enable setup switcher for All Games", and a task spec written from that day's runs on F7 Wine 7029: a .NET 8 game that ended at start, a 156 MB game on a USB drive that ran as an installer session, and an **Add custom game** that copied over 150 GB into the app's storage until 0.9 GB was left. Each claim was checked at its source in [report 16](../../research/16-usb-gameplay-icu-spec-check/README.md). **Nothing here has run on the phone.** The menu the older sections below call **Try a GTA V set-up** is now **Try a set-up (F7 tests)**.

### Patch 0077: the switcher on every game

Any game's menu (Steam, GOG, Epic, Amazon or a custom game) › **Try a set-up (F7 tests)**. Until now only GTA V on the Steam screen had it.

| | GTA V (Enhanced, Legacy) | Any other game |
|---|---|---|
| **Set-up…** | A–F, as before | **W1–W4**: only the Wine build (GameNative's own or the newest F7 Wine installed) and the display server (Gamescope or X11) change. The driver, the DirectX layer, its level and the Steam route stay as the container has them |
| **Driver…** | as before | the same Turnip list, plus **System (Qualcomm)**: for DirectX 9 to 11 games; DirectX 12 games need Turnip on this phone (chain C15.2) |
| **Frame cap…**, **Cooling method…**, **More tests…**, **Controller feel…**, **Controller check…**, **Early heat warning…**, **Memory…**, **Frame generation…**, **Frame meter…**, **FG 60 profile** | as before | the same, less what reads GTA V's own files: no launcher-memory trim, no low-memory graphics, no late pad, no FSR 3 arm (that one is GTA V's own menu) |
| **Play**, **Diagnose**, **Cool 30** profiles, **Back to baseline** | as before (AIO driver, LRZ on, set-up C) | quiet logs or every log, cap 30, bare phone; **Wine, the driver and the DirectX 12 level stay** |
| **Saves…**, **In-game settings to try…**, **Launcher memory…**, **Low-memory graphics** | as before | not shown |
| **DirectX 12 level…** | not shown: GTA V Enhanced stays at Feature Level 12_0 (chain C15.3) | new, below |

**DirectX 12 level…** (other games only):

- **Shader model…** sets the container variable `VKD3D_SHADER_MODEL`: 6_6, 6_5, 6_0, or not set (VKD3D-Proton then reports the most the driver allows). GameNative's default for a new container is 6_0, and it had no picker for it.
- **Feature level…** sets the same value as Edit container › Graphics › **VKD3D Feature Level** (`VKD3D_FEATURE_LEVEL`): 12_1, 12_0, 11_1, 11_0, and 12_2 last, labelled: 12_2 claims ray tracing, which Turnip does not have, and the owner's report of 14 Dec is that it crashes.
- **DirectX 12 profile** in one tap: shader model 6_6, feature level 12_1, **Max Device Memory** 4096 MB, present mode fifo, frame cap 30 (**Frame cap…** has 40). 12_1 also claims something Turnip lacks (rasterizer-ordered views, chain C15.3): a game that uses them can draw wrongly; for a game that only checks the level it is the level that starts it [inferred; the owner's report].
- **What the next Play gets** lists the wrapper, both levels, the driver, the memory cap, the present mode, `TU_DEBUG` and `VKD3D_CONFIG`. A run's own record is the `process.env` line of `f7-wine.jsonl` (F7 Wine 7029 or later; 7030 adds `VKD3D_FEATURE_LEVEL`, `WINEDLLOVERRIDES` and the .NET variables).

Every game that is not GTA V also gets an **F7 pre-start** line in the trace at Play (thermal status, the phantom-process switch, battery, cable, free storage, what the container tests) and one notice when something is off. A low battery is a notice, never a stop.

### Patch 0078: play where it is, free space before a copy, clean-up

- **Library › + › Add custom game** now names two storage modes. **Continue** copies the folder into the app's own storage, as before. **Play where it is (nothing copied)** maps the folder where it stands (a USB drive, a card, a folder) and needs All files access; it is what GameNative's legacy flavour always did.
- **Before a copy** the folder is measured (the dialog reads **Measuring the folder…**). The copy starts only if the folder's size plus 10 GB is free. Otherwise nothing is written and **Not copied: too little free space** offers **Play where it is**.
- **A running copy** stops when under 2 GB is left. A failed copy deletes its half-made folder at once (a failed move keeps it, since its source files are already gone). Every copy carries the marker `.f7-import-unfinished` until it is whole.
- **Settings › Debug › F7 storage clean-up** lists what the app's own storage holds for custom games and setups (`CustomGames/`, `files/installed_games/`, `files/installer_tmp/`) with sizes and what each folder is: an unfinished copy, a folder no library entry points at, a setup's leftovers, or a game in use. Unfinished copies and leftovers come ticked; a game in use never does. Only a real folder directly under one of those three roots can be deleted, never a link. The pre-start notice points here when under 5 GB is free.
- **The game's menu › Run Installer / Setup.exe… › Pick a program…**: a program with no installer marker and no setup-like name is no longer armed as a setup. The app says **"X is not a setup program"** and offers **Play it where it is** (a normal game session: the pad works, Edit container › General › **Exec Arguments** are passed, the container's own FEX preset and Suspend Behavior apply, no `WINE_F7_INSTALLER`, `WINE_F7_DETACH` or `WINE_F7_RESUME`, no pause at a low battery) and, as its own button, **Run as a setup**. For a custom game, Play then starts that program in its own folder through a drive letter of its own; for a Steam, GOG, Epic or Amazon game, the program's folder is added to the library as a custom game and the first game stays as it is. A container an older build armed with a non-setup is disarmed at the next Play.

**Not built:** a storage-mode switch in **Edit container** for a game already copied. Moving 150 GB back out is a file manager's job; add the game again with **Play where it is** and delete the copy in the clean-up.

### Patch 0079: the ICU guard

Before Wine starts, the app looks in the container's `system32` and `syswow64`, and in the Wine package's base prefix, for Wine's `icu.dll` and the three ICU 68 libraries it forwards to. The trace gets one **F7 icu** line.

| What it finds | What it does |
|---|---|
| no `icu.dll`, or all of ICU 68 beside it | nothing |
| ICU 68 missing, and the Wine package has it (Proton's `lib/wine/icu/x86_64-windows` and `i386-windows`, or where F7 Wine 7030 puts it) | links the missing libraries in (copies when a link fails) |
| ICU 68 missing, no package has it (F7 Wine up to 7029) | sets `DOTNET_SYSTEM_GLOBALIZATION_USENLS=1` for this launch: .NET then uses the Windows NLS tables and never opens `icu.dll` |
| the owner typed `DOTNET_SYSTEM_GLOBALIZATION_USENLS` in Edit container › Environment | leaves it as typed |

So a .NET 5–9 game starts on any Wine the container uses: on 7030 through the libraries (and, without them, through patch 0026's loader rule), on older builds through the variable.

### How they were checked

- All 79 patches apply to `c1dc119` with `git am`; the tree they give compiled here (`:app:compileModernDebugKotlin`, `:app:compileModernDebugJavaWithJavac`).
- The three rule files (`F7Scope`, `F7StorageRules`, `F7IcuRules`) and their 22 tests were compiled with Kotlin 2.1.21 and run with JUnit here: all pass. One test caught a real slip (a game program in a sub-folder of a drive's top folder gave the whole drive as its game folder), fixed before the patch was written out.
- GameNative's own unit-test task did not run on the desk (the Maven mirror refused one test library with HTTP 429); it passed in the workflow, the 22 new tests among them.
- **Built on 14 Dec** (run 98): `GameNative-F7-ff2809e-app-modern-release.apk`, 168,879,059 bytes, SHA-256 `c3ab4daabdb5563430162dc448d7877d6a971a699a2853b022d663428047c4c0`, signed with the repository's keystore like the builds before it (it installs over the installed F7 build and keeps its containers), on `refs/builds/gamenative-f7` in two parts and in the run's artifacts. The side-by-side install check on an emulator passed.
- Not checked anywhere: the dialogs on a screen, a game started from a drive, the clean-up on real folders, the ICU links in a real prefix.

## A Turnip LRZ switch, and a run log with a hint-session test: patches 0075 and 0076 (14 Dec 2026)

**Why.** The owner's two requests of 14 Dec: a switch for Turnip's LRZ, and a way to see whether Android's performance hint sessions (ADPF) do anything for a game that runs in Wine's processes, with the clocks, cores and threads read out while it runs. Checked against the sources in [report 15](../../research/15-gameplay-mode-spec-check/README.md). **Nothing here has run on the phone.**

### Patch 0075: Turnip LRZ (F7)

The game's menu › **Edit container** › **Graphics** › **Turnip LRZ (F7)**:

| Choice | What a launch does |
|---|---|
| **GameNative's rule (off on Gen8 drivers)**, the default | As before: `nolrz` is added to `TU_DEBUG` for a driver whose name has "gen8" (V25, V30, V38) and for no other |
| **On** | LRZ on: `nolrz` is not added, and one in the container's own `TU_DEBUG` is dropped |
| **Off** | LRZ off: `nolrz` is added whatever the driver's name |

- **Mesa's LRZ fix** (4 Nov 2026, `2ce86eedc5`) comes with the driver, not with this app: Gen8 V30 and V38 lack it, a Turnip built from Mesa main after that date has it (the Banners-AIO the **Play profile** already uses). With such a driver LRZ is already on unless `nolrz` is set; **Off** gives the like-for-like arm on the same driver. **On** with V30 or V38 runs LRZ without the fix: only as a labelled test, and back off at the first wrong picture.
- The choice is kept as the container variable `F7_TURNIP_LRZ` (`on`, `off`, or not set), taken out of the game's environment at launch. A choice is written to the trace as `F7 lrz`.
- More tests… › **LRZ on (drops nolrz)** still works as before; when the switch says On or Off, the switch decides.

### Patch 0076: the run log and the hint-session test

Three new entries in the game's menu › **Try a GTA V set-up** › **More tests…**:

| Test | What it does |
|---|---|
| **Run log: CPU clocks, heat and the game's six busiest threads with their cores, every second** | Writes `f7-run.jsonl` into the session's folder (`Download/F7/sessions/<name>/`), an `F7 run` line into `launch-trace.txt` every 30 s, and `f7-run.md` at the end. It changes nothing in the game |
| **Hint session (ADPF) over the game's busiest threads** | From 15 s into the session the app names the game's four busiest threads, and its present and submit threads (up to six), to Android's performance hint service, and reports every 250 ms how long a frame's work took against the frame cap. Turns the run log on |
| **Hint session A/B: 60 s without it, 60 s with it, by turns in one run** | The same, switched off and on every minute; `f7-run.md` compares the two |

For a game without that menu: Edit container › **Environment**, `F7_RUNLOG=1`, and `F7_ADPF=on` or `F7_ADPF=ab`.

**What the files hold**

- `f7-run.jsonl`, one line a second (`sample`): each CPU cluster's clock and its cap (`scaling_cur_freq`, `scaling_max_freq` of policy0 and policy6), the thermal status and headroom, frames shown, watts, whether the hint session is open, and the six busiest threads of the game's process as `[tid, name, core it last ran on, % of one core]`. Every 30 s a `summary`: fps, 1 % low, 99th-percentile frame time, median clocks and caps, and one line saying where the busiest thread sat.
- `run.start` opens it with the run's record: driver and version, `TU_DEBUG`, the LRZ choice, Max Device Memory, present mode, display server, the DirectX wrapper and its versions, Wine, the FEX preset and version, the container's core list. `run.end` closes it with the whole run's figures, the peak memory of Wine's processes and, where readable, the GPU memory.
- `adpf.session_create` says whether the phone took the session: `accepted`, the exception's text if not, the thread ids and names, the game's process, the app's uid, the target in nanoseconds. `adpf.uclamp` reads each thread's `uclamp.min` before and 3 s after, where the kernel shows it. `adpf.phase` marks each switch of the A/B. The same lines are in the trace as `F7 adpf`.
- `f7-run.md`: the record, the whole run, and with a hint session the figures with and without it.

**How to read a hint-session run.** First `accepted`: Android 16's service takes threads of the same app's other processes (read in AOSP `android-16.0.0_r1`, report 15); whether Samsung's build does is what this line shows. If it is true, compare the clocks (`cur_mhz` against `max_mhz`) and the busiest thread's cores between the phases. Samsung's CPU cap (about 2.0 GHz at thermal status 0, chain C5.13) is a ceiling on `scaling_max_freq`: if the clocks already sit at the cap in both phases, a hint cannot lift them.

**Limits, said plainly**

- A 60 s phase is long enough to see clocks and cores move, too short for a frame-rate verdict: heat carries from one minute into the next. For fps, compare two cool sessions of 21 minutes or more, one with the test **Hint session (ADPF)** and one without (chain C7.6).
- Keep Quick Menu › Power Control off in a hint run: it moves the same clocks.
- Frames are counted as GameNative's own meter counts them: with LSFG on, in base frames (generated ones divided out). The project's own frame generation (libf7fg) is not known to this count: keep it off in a run-log session.
- Watts come from the battery's current and voltage, read every 5 s; `uclamp.min` and GPU memory are written only if this firmware lets the app read them, else they are missing, not zero.
- No core mask, frame cap or driver default is changed. Without one of the three tests or the two variables nothing runs.

**Checked here:** all 76 patches apply on `c1dc119` with `git am`; `TurnipLrzChoiceTest` (8 tests) and `F7MathTest` (11 tests: modes, targets, the A/B's phases, thread picking, the reported work time, `stat` lines with brackets in the name, core lists, frame-time percentiles, the verdict line, the JSON) pass with Kotlin 2.1.0. With all 76 patches the app's Kotlin and Java compile here (Gradle, `:app:compileModernDebugKotlin` and `:app:compileModernDebugJavaWithJavac`). **Built in CI on 14 Dec** (run 97, on `c1dc119` with all 76 patches): `GameNative-F7-4585e9e-app-modern-release.apk`, 168,797,151 bytes, SHA-256 `db6654256e84741a201eac20e11841ddf0e6be4de599012e6dca667fc66d8619`; the app's own unit-test task ran the two new classes with the fork's others, and the install check beside the official app on an Android 15 emulator passed. It is signed with the repository's keystore, so it installs over run 96's build. Get it from the run's `gamenative-f7-apk` artifact, or from `refs/builds/gamenative-f7`. Not run: everything on the phone, first of all whether the phone accepts the session.

## Where a stopped setup carried on, and what was not written again: patch 0074 (14 Dec 2026)

**Why.** The owner's third report on the setup: "we want to continue at the exact spot where we left off no matter what; it keeps restarting back to 2 %". F7 Wine 7027 (Wine patch 0024) answers it below the unpacker: what a setup writes over a file that is already there is compared with the file and written only from the first byte that is missing or differs, and a call of `unarc.dll` that missed its own end is ended instead of waiting for ever. 0074 makes the app read 7027's new events and say so. The owner's note: [kit/wine/INSTALLER-PICK-UP-WHERE-IT-STOPPED.md](../wine/INSTALLER-PICK-UP-WHERE-IT-STOPPED.md).

**What 0074 changes**

| Area | What | Where it is in the code |
|---|---|---|
| The Resume line | For an archive that 7027 carries on: "carrying on where it stopped", then how much was found the same and not written again (`resume.same`) and the file and byte where writing began again (`resume.spot`), with the reason (the file ended there, the file differed from there on, the old file was longer). Finished ones count as "carried on where it stopped (… not written again)". A call the wrapper leaves alone but that runs over 7027's file layer (`resume.run` with `same`) is no longer shown as "not picked up". `resume.unstuck` shows as "the unpacker missed its own end …, Wine ended it" | `F7Resume.State` (`feed`, `line`, `verdict`), `F7Resume.spotWords`, `bytes` |
| The summary | The headline names the archives carried on at their byte, with the first three spots, and the missed ends; with events from a Wine whose marker is below 23 it adds that this Wine is older than 7027. Section 5's heading explains `same`, `spot` and `unstuck` | `F7Resume.headline`, `MARKER_EXACT`, `F7DiagRules.summary` |
| The earlier-try words | On 7027 or later: "Keep it. This Wine writes nothing again that is already there…", that the setup's bar runs again over the part the unpacker reads to reach the spot, and not to stop with the setup's own Cancel (it may delete the file in hand). On an older F7 Wine: the old words plus what 7027 adds and how to get it (the sheet's box when 7027 is installed, else Import .wcp) | `F7InstallerRules.earlierTryWords`, `wineHasExactResume`, `F7_WINE_RESUME_EXACT` |

**What it does not do.** It changes nothing on a Wine older than 7027 except the words. It shows what Wine reports; the comparing itself is Wine's.

**Checked here:** all 74 patches apply on `c1dc119` and give the same tree as the branch they were made on; the unit tests of the three rule files (16 + 51 + 24) and the real-events check pass on a desktop JVM with Kotlin 2.1.21, the new ones fed with the event lines of 7027's desktop runs. The Android-side change is one call's extra argument in `F7Installer`; the **GameNative F7 build** workflow compiled it and ran the app's own unit tests (run 96: `GameNative-F7-c2202a2-app-modern-release.apk`, 168,751,655 bytes, SHA-256 `26df845ef582d4dde3fffff6be6e6c31199e24c9bda990774b4ed2f57268d0a1`; the install check beside the official app on an Android 15 emulator passed). Nothing of it has run on the phone.

## What the pick-up is doing, on screen, and the Wine that can do it: patch 0073 (14 Dec 2026)

**Why.** After 0072 and F7 Wine 7024 the owner reported that the setup "seems to just rewrite or overwrite" what an earlier try left on E: when started again (no log came with it). Several causes look the same from the phone and the app could not tell them apart: the game's Wine older than 7024 (the 0072 sheet then says the setup "writes over these files", and the owner had to set the Wine by hand), a call with no overwrite option that 7024 did not pick up (Wine patch 0022, 7025, picks it up), and the unpacker reading a cut archive's compressed part again from its start, which writes nothing to E: but takes the time of unpacking it. 0073 makes the app say which, while the setup runs, and moves the game to the Wine that can pick a setup up. The owner's note: [kit/wine/INSTALLER-PICK-UP-WHERE-IT-STOPPED.md](../wine/INSTALLER-PICK-UP-WHERE-IT-STOPPED.md).

**What 0073 changes**

| Area | What | Where it is in the code |
|---|---|---|
| The Resume line | A line above the strip (and under the status on the pause and dim screens), refreshed every 5 s from the session's event log, read from where it stopped last time (4 MB at most per look): archives skipped, files kept and unpacked, how many GB the unpacker reads again to reach them, calls Wine did not pick up and why. With no event from Wine it says why: off in this container, Wine older than 7024, not an F7 Wine; after two minutes and more than 1 GB written it says the setup may unpack some other way | `F7Resume` (new, no Android), `F7InstallerRules.resumeStripLine`, `resumeOffWords`, `F7Installer.readResume`, `monitorLoop`, `F7InstallerOverlay` |
| The sheet's switch | When the game's Wine is older than F7 Wine 7025 and a newer F7 Wine is installed: a ticked box that sets the container's Wine to the newest one, as Edit container › General › Wine Version does (GameNative then prepares the container's Windows folder again at the next Play); the message after "Arm for the next Play" says so | `F7InstallerRules.winePickTarget`, `wineHasFullResume`, `F7Installer` (the sheet) |
| The earlier-try words | Three states: 7025 or later (keep it; the unpacker reads the cut archive through again and writes nothing meanwhile), 7024 (keep it, but only a call that says "write over everything" is picked up; the box or an import gets 7025), older or not an F7 Wine (tick the box or import 7025) | `F7InstallerRules.earlierTryWords` |
| The summary and the trace | Section 1 of the Diag summary has a "Picking the setup up (F7 Wine)" line: what became of every archive, or why nothing was picked up. The trace has the Resume line every 30 s when it changed, and "resume at the end" when the session ends | `F7DiagRules.summary`, `F7Resume.headline`, `F7Installer` |

**What it does not do.** It does not make the unpacker skip the compressed part it reads again (FreeArc cannot enter a part in the middle). It does not change a game's Wine without the box being ticked at "Arm for the next Play". The sheet's box shows only when a Wine with the whole pick-up is installed.

**Checked here:** all 73 patches apply on `c1dc119` and give the same files as the branch they were made on; the unit tests of the three rule files (16 + 51 + 18, the new `F7ResumeTest` among them) pass on a desktop JVM with Kotlin 2.1.21. The Android-side parts (the sheet's box, the strip, the file reader in `F7Installer`, the overlay) were compiled by the **GameNative F7 build** workflow (run 95, `GameNative-F7-08a9f62-app-modern-release.apk`, 168,744,443 bytes, SHA-256 `78e76f5b8e576e939cc8e319bc17cf66133c5f59bd0abe8ccdee349ad7609fc8`), whose unit tests, signing check and emulator install check beside the official app passed. The app's own event parser and `F7Resume` were also fed real event lines from a desktop build of F7 Wine 7025 (a fresh unpack, a damaged rerun, a rerun with everything done, `-o-`, a test call, an unreadable list): each gave a sensible line and verdict. One known flaw: the journal's mismatch event ("file N of the recorded ones changed or is gone") comes before the archive's own check, and the line shows it as "unpacking in full (…)" until the check event arrives, which takes milliseconds to seconds and happens only when a recorded archive's files changed. Nothing of it has run on the phone.

## Picking a setup up where it stopped, an earlier try included: patch 0072 (13 Dec 2026)

**Why.** The owner asked that a setup be picked up where it left off in every case, the 7.7 GB an earlier build left on E: included, without root. F7 Wine 7024 (Wine patch 0021) does the work: it wraps `FreeArcExtract`, the call through which an ISDone setup hands each archive to `unarc.dll`, checks the files already in the destination against the archive's own list of sizes and CRC-32s, and unpacks only what is missing or damaged; finished archives go into a record and are skipped without reading. 0072 switches it on for installer sessions and makes the app's words fit. The owner's note: [kit/wine/INSTALLER-PICK-UP-WHERE-IT-STOPPED.md](../wine/INSTALLER-PICK-UP-WHERE-IT-STOPPED.md).

**What 0072 changes**

| Area | What | Where it is in the code |
|---|---|---|
| The switch | Installer sessions get `WINE_F7_RESUME=1`; the trace notes it, with a WARNING when the game's Wine is older than 7024. The container's own `0` or `off` switches it off; any other value of its own (a journal path) is kept | `F7InstallerRules.resumeValue`, `wineHasResume`, `F7Installer.applyLaunchEnv` |
| The sheet's earlier try | On 7024 or later: "Keep it. This Wine checks every file there against the setup's own archives…", with the same folder and choices; on an older Wine: set 7024 first (Edit container › General › Wine Version), else the setup writes over the files (*0073: a box on the sheet sets it*) | `F7InstallerRules.earlierTryWords`, `F7Installer` (the sheet) |
| The setup's disk-space box | The files already on E: (counted for three seconds at most) are added to the free space: with 1 GB to spare "Answer Yes (continue anyway)", else "Answer No" as before | `F7InstallerRules.spaceBoxWords`, `F7Installer.messageBox` |
| The summary | Section 5 lists the `resume.*` events per archive (skip, check, rest, done, run with its reason) | `F7DiagRules.summary` |

**What it does not do.** It changes nothing on a Wine older than 7024. The limits of the Wine side (only `unarc.dll` setups, 32-bit, `x` with `-o+`; the same folder and choices; a cut archive is unpacked again from the start of the solid block that holds the missing files) are in the owner's note.

**Checked here:** all 72 patches apply on `c1dc119` and give the same tree as the branch they were made on; the 65 unit tests of the two rule files pass with Kotlin 2.0.21. The Android-side code was compiled by the **GameNative F7 build** workflow (run 94, `GameNative-F7-7e5354b-app-modern-release.apk`, SHA-256 `4bef93a4c0b048965f2cc8a80abb3e3ec6430383978cd01eb9e81a4b50217f5b`), whose emulator install check beside the official app passed. Nothing of it has run on the phone.

## A drive that may be unplugged, and a setup paused at a low battery: patch 0071 (13 Dec 2026)

**Why.** The owner asked that a setup which stops or loses its drive can be picked up where it left off. Two different things hide in that, and only one can be built. **A lost drive can be survived:** Android's volume daemon ends every process that holds a file, a mapping or its working directory on a drive that goes away (SIGINT, SIGTERM, then SIGKILL; `ForceUnmount`, `KillProcessesUsingPath` and `KillProcessesWithOpenFiles` in Android 16's vold) [doc], so a setup read from a drive on the phone's only port died with the drive; F7 Wine 7022 and later (Wine patches 0019 and 0020) hold nothing there and wait for the drive. *(Overturned by 0072 with F7 Wine 7024, above.)* **A setup whose programs were ended cannot be continued** (the app closed, the phone restarted, the battery empty): the setup's state was in those programs, and an Inno Setup repack has no way to start in the middle. The owner's note is [kit/wine/INSTALLER-UNPLUG-AND-RESUME.md](../wine/INSTALLER-UNPLUG-AND-RESUME.md).

**What 0071 changes**

| Area | What | Where it is in the code |
|---|---|---|
| The drive mode | With the setup's files on a drive, the session's environment gets `WINE_F7_DETACH=<the drive's mount point>`; the trace notes it, with a WARNING when the game's Wine is older than 7022 and does not know the variable. The owner's own value in the container is kept; `0` or `off` switches it off. Not set when only E: is on the drive: files a setup writes are held open | `F7InstallerRules.detachValue`, `wineHasDetach`, `F7Installer.applyLaunchEnv` |
| Who holds the drive | Every 30 s, and 1.5 s after each Pause, the app takes the look Android's volume daemon takes: its own processes (Wine's programs are its children) with an open file, a working directory or a mapping under either of the drive's mount points. The 30-second line and the pause screen say "nothing holds the drive: it can be unplugged and plugged in again, and the setup waits for it", or name up to four holders and what each holds | `F7Installer.driveHolders`, `F7InstallerRules.driveRoots`, `holdsDrive`, `mapOnDrive`, `holderWords` |
| The drive going and coming | Every 5 s the monitor looks whether the mount point is there. Going: a WARNING in the trace and a notice, with what it means for this session; the strip reads **Drive unplugged: waiting**. Coming back: "the drive is back after N s: the setup carries on", with the count of outages. The old "the USB drive is gone … The setup cannot go on" is no longer said | `F7InstallerRules.driveGoneWords`, `driveBackWords`, `F7Installer.monitorLoop` |
| A low battery | At 15 % or less and not charging the app pauses the setup itself (once more at 5 % if the owner carried on without charging) and says on the pause screen what to do: unplug the drive, charge, plug it in again, tap to carry on; or, when the drive may not be unplugged, charge through a hub or wirelessly | `F7InstallerRules.batteryPause`, `BATTERY_PAUSE_PERCENT` |
| The sheet | In place of "A drive on the USB port must stay plugged in…": whether this session's drive may be unplugged, and that a setup whose programs were ended starts again (*0072: on 7024 it picks up*). When E: already holds 64 MB or more: its size (counted for three seconds at most) and that a new run writes over it, so deleting it first frees the space | `F7InstallerRules.driveNotice`, `earlierTryWords`, `F7Installer.preflight` |

**What it does not do.** It does not continue a setup after its programs ended, and it does not make use of files an earlier try left in E: (*both done by 0072 with F7 Wine 7024, above*). It does not protect an install *onto* the drive. Whether the phone's own power saving cuts the port during a pause is unknown.

**Checked here:** all 71 patches apply on `c1dc119`; the 62 unit tests of the two rule files pass with Kotlin 2.0.21. The Android-side code was compiled by the **GameNative F7 build** workflow (run 93, `GameNative-F7-395fdbb-app-modern-release.apk`, SHA-256 `b9304582ad32ab5aff12cf0970e2051d9ef583c56788e94f143e6e0fc659d04b`). Nothing of it has run on the phone.

## An install that is never stopped and runs on in the background: patch 0070 (13 Dec 2026)

**Why.** In a session on patch 0069 the owner's setup unpacked for minutes (13 Dec, the owner's account; the logs are not in this repository). When **Diag** opened Android's share sheet, the next 30-second line showed the Wine server and every program `stopped`, and the app's swap rose from 488 MB to 2.1 GB. The stop is GameNative's own: `MainActivity.onPause` calls `XEnvironment.onPause`, which sends `SIGSTOP` to every Wine program unless the container's **Suspend Behavior** is **Never suspend**; the default, **Suspend until Resume button**, keeps them stopped until **Resume**. The owner also wants the setup to run on at full speed with the app in the background. The full review, with the phone steps: [`../wine/INSTALLER-BACKGROUND-AND-STOPPED.md`](../wine/INSTALLER-BACKGROUND-AND-STOPPED.md).

**What 0070 changes**

| Area | What | Where it is in the code |
|---|---|---|
| No stop | An installer session runs as **Never suspend** whatever the container says; the container's own setting is untouched. Every path that stopped Wine's programs (the activity pausing, the in-game menu, a start in the background) reads that one policy | `F7Installer.suspendPolicy`, read in `XServerScreen.kt` |
| Pause | The strip's **Pause** stops Wine's programs so a hot phone can cool; a tap on the dark screen carries on | `F7Installer.setPaused`, `F7InstallerOverlay` |
| A stop from anywhere else | Every 30 s the monitor counts Wine programs in the kernel's stopped state; if any are and the owner did not pause, it writes `WARNING: guest processes are in Linux stopped (T) state` and resumes them | `F7InstallerRules.stoppedWarning`, `F7Installer.monitorLoop` |
| The background | The keep-awake service is of the **special-use** type: Android 15 and later end a data-sync service six hours after the app was last on screen and may end the app with it; special use has no such limit and needs one ordinary permission [doc: Android 16's `ActiveServices`, `ForegroundServiceTypePolicy`]. The wake lock belongs to the session and is renewed every half hour (it ended after six). The sheet opens Android's **Allow** dialog once when the app is not exempt from battery optimisation | `F7InstallService`, `AndroidManifest.xml`, `F7Installer.askBattery`, `F7InstallerRules.backgroundWarning` |
| What the 30-second line measures | From `/proc/<pid>/io`: per busy program what it takes in and passes on through files and pipes, and for all Wine programs what storage read and wrote; the share of the setup's files read with a rough time for the rest; Android's thermal status and headroom; whether the app is on screen; the cpuset and processors of the busiest program; programs by their full names | `F7InstallerRules.procIo`, `hostClause`, `progressWords`, `thermalWords`, `placeWords` |
| The strip | The busiest program, for example `rpf.exe 5.6 cores, out 3.1 MB/s`; speeds under 10 MB/s with one decimal | `F7InstallerRules.busyWords` |
| Space | Inno Setup's "Not Enough Disk Space" box becomes a notice with both figures in GB and what is missing. With the setup on a drive, the pre-flight looks in Download (three folders deep, three seconds at most) for a file of the setup's name and size and names that folder and its size. Nothing is deleted | `F7InstallerRules.spaceBox`, `oldCopyWarning`, `F7Installer.oldCopy`, `messageBox` |
| Defaults | Memory **All** and processors **All**: the settings of the one long unpack on the phone. 12, 10 and 6 GB and 6 and 4 processors stay on the sheet; the processor choice is saved under a new key | `RAM_DEFAULT_MB`, `CORES_DEFAULT`, `EXTRA_CORES` |
| The owner's emulator options | The container variable `F7_INSTALLER_FEX` (`SMCChecks=0,TSOEnabled=0`) goes on top of the listed unpackers' files, with Standard and Fastest; six options are taken, the rest named in the trace; a WARNING for the two that give up a safeguard. With Fastest a busy program that is not on the list is named once | `F7InstallerRules.fexOverrides`, `unpackerConfig`, `unlistedBusy` |

**Where it differs from the request, and why**

- **TSO off is not the default for unpackers.** FEX's own text for the option is "Highly likely to break any multithreaded application if disabled", the unpackers run 14 threads, Rockstar's launcher failed on this phone with TSO off, and no measurement shows it is the brake. **Fastest** stays one tap away and can now be compared with Standard by the strip's figure.
- **No `SMCChecks 0` and no code cache by default.** In FEX's source only the `full` mode adds work to translated code; page tracking acts on writable-and-executable memory only. The code cache needs a compile step after a first run and helps a second start, which an install does not have.
- **No one-tap delete of the old setup copy.** The sheet names it; the owner deletes it.
- **No processor limit for console programs only.** The default is All, as asked; a per-program limit needs new code where Wine starts a program, for a need nothing has shown.

**Checked here:** all 70 patches apply on `c1dc119`; the 55 unit tests of the two rule files pass with Kotlin 2.0.21. The Android-side code was compiled by the **GameNative F7 build** workflow (run 92, `GameNative-F7-d24f48a-app-modern-release.apk`, SHA-256 `88426f20aa74553385f1d7bce838cc9327fbb0075807dbba56b6edb540bf3ea7`), not here. Not run on the phone.

## A setup and a game on a USB drive, and the install that failed in four seconds: patch 0069 (13 Dec 2026)

**Built on 13 Dec (run 91: it compiles, its unit tests pass, the side-by-side install check passes; APK `GameNative-F7-4fe7a4d`, SHA-256 `436d464d…673df6`, on `refs/builds/gamenative-f7`, handed to the owner); not yet run on the phone. The build record is in [`../wine/INSTALLER-USB-AND-MEMORY.md`](../wine/INSTALLER-USB-AND-MEMORY.md), with the steps for the phone and the verdict on each point of the third request. Not yet run on the phone.**

**Why.** With F7 Wine 7020 and patch 0068 the owner's setup failed within about four seconds of starting on one archive, with ISDone.dll's box "Unarc.dll returned an error code: -11" (13 Dec, the owner's account; the logs are not in this repository). On 7019, told of all 15 GB, the same archive had unpacked for minutes; 0068 told Windows programs of 6 GB. A repacked setup told of 8 GB or less may switch itself to a low-memory mode, and that mode failed [inferred from the two runs; the setup's script is unread]. The owner has since moved the setup's files to a drive on the USB port.

**What 0069 changes**

| Area | What | Where it is in the code |
|---|---|---|
| A drive on the USB port | Samsung mounts one only at `/mnt/media_rw/<id>`, with no `/storage/<id>` view [report: GameNative's own code, on a Galaxy S25 Ultra and a Z Fold6; the Fold 7 is unread]. A setup picked there as a file is now found (the path comes from Android's StorageManager); such a path asks for All files access; the menu has **Programs on … (USB drive or card)…** for each mounted drive. When All files access is on and the drive still cannot be read, the app says to close and reopen it: Android gives the group that opens the drive only when the app starts [doc, AOSP `ProcessList.computeGidsForProcess`] | `F7Installer.volumeRoot`, `removableVolumes`, `restartForDrive`, `F7InstallerRules.needsAllFiles`, `hasGroup` |
| E: on a drive, and a game run from one | **Install folder E: (…)…** › **Use … (USB drive or card) for E:** makes `GameNative-F7/<game>` on the drive after a write test. A changed E: now takes effect at once, in the container's drives and in the game's working folder (by the same relative path), so a game moved to the drive with a file manager runs from there; before, E: only followed at the next installer session | `F7Installer.targetMenu`, `setTarget` |
| What the sheet and the trace say | Where the setup and E: are (the phone's storage, or a USB drive or card) with the filesystem from `/proc/mounts`; a warning for FAT32 (no file over 4 GB); a first read speed for a setup on a drive; the battery, as the drive holds the phone's only port; whether the app has the group that opens the drive | `F7InstallerRules.mountOf`, `fsWarning`, `storageWords`, `batteryWarning`, `F7Installer.readSpeed` |
| A drive that is not there | A setup or E: on an unplugged drive: a message, the game starts as usual, the setup stays armed. A game whose folder is on an unplugged drive: a message at Play. A drive that goes missing during an install is reported once (*changed by patch 0071: with F7 Wine 7022 or later the setup waits for the drive*) | `F7Installer.beforeWine`, `monitorLoop` |
| Memory | (*Overturned by patch 0070: the default is All; 10 GB has never run.*) The default is **10 GB**; the sheet offers 10 GB, 12 GB, All and 6 GB ⚠. 4 GB and 8 GB are gone, and a saved 4 or 8 falls back to 10. The variable is always set, `0` for All, so F7 Wine 7020's built-in 6 GB never applies; a value of 8192 or less from the container's Environment gets a WARNING line. The sheet says to leave a setup's own limit-memory box unticked | `F7InstallerRules.RAM_DEFAULT_MB`, `RAM_CHOICES`, `ramRisk` |
| Processors | (*Overturned by patch 0070: the default is All.*) **4** of 8 by default (4, 6, All; saved under a new key, so the old default of All does not carry over). The container variable `WINE_F7_INSTALLER_MAX_CPUS` outranks the sheet (0: all). It is Wine's `WINE_CPU_TOPOLOGY` for the whole session, the setup included | `F7InstallerRules.coresOf`, `CPUS_VAR` |
| Emulator settings, turned round | The container's `Config.json` holds FEX's defaults with full x87 precision for **every** program; the setup's own names (the picked program, its `.tmp` copy, `unins000.exe`, `_iu14D2N.tmp`; as spelled, lower case and upper case) get the careful set through per-program files. **Careful**: the careful set in `Config.json` for all, no files. **Fastest**: also files without memory ordering for the 24 known unpackers, each `cls-` name as `CLS-` too. `SMCChecks` stays page tracking everywhere | `F7InstallerRules.sessionFexEnv`, `setupConfig`, `setupProgramNames`, `helperFileNames`, `F7Installer.writeProgramConfigs` |
| The 30-second line | Programs come from the phone's process list when the guest's helper does not answer (it now waits 4 s); the battery is in the line | `F7InstallerRules.programName`, `programList`, `F7Installer.hostClause` |
| Sound check | Its 20 s and 90 s count from the moment the app has started the sound server, not from the session's start | `F7SoundCheck.environmentStarted`, `XServerScreen.kt` |
| An error box | At the first one (the stop icon, or ISDone or Unarc in its caption or text) the starts, failed starts and non-zero exits of the three minutes before it go into the trace at once and into section 4 of `ai-summary.md` | `F7DiagRules.isErrorBox`, `beforeError`, `F7Diag.snapshotBeforeError` |
| Summary | Flags a session told of 8 GB or less (no longer one told of everything), an error box, and a setup that ran without its own FEX file; the process table has a **FEX file** column (F7 Wine 7021's `fex_app_file`) | `F7DiagRules.summary` |

**Where it differs from the request, and why**

- **The processor limit is for the whole session, not for console unpackers only.** A per-program count needs new code where Wine starts a child program; the session-wide switch exists and a setup's own threads are few. The request's check "`setup.tmp` keeps 8" will read 4.
- **No `SMCChecks` 0 for unpackers.** A program that writes code and then runs it would run the old code, with no error.
- **No files written as Wine starts each program, and no longer list of names.** With FEX's defaults in `Config.json` an unpacker needs no file whatever its name. Upstream FEX's lookup already finds a file in another letter case [doc, FEX's source; shown on a computer build of F7 Wine]; GameNative's FEX build is unread, and 7021 records what each program found.

**Checked here:** all 69 patches apply on `c1dc119`; the 46 unit tests of the two rule files pass with Kotlin 2.0.21. The Android-side code was read against the app's classes and compiled by the **GameNative F7 build** workflow, not here. Not run on the phone.

## The install that moved, slowly: patch 0068 (13 Dec 2026)

**Built (13 Dec, run 89: the app compiles, its unit tests pass, the side-by-side install check passes; APK `GameNative-F7-ffc0eb5`, SHA-256 `344684ba…a35ab36`, on `refs/builds/gamenative-f7`, handed to the owner); not yet run on the phone.** The full review of the second request, with the steps for the phone, is [`../wine/INSTALLER-SPEED.md`](../wine/INSTALLER-SPEED.md).

**Why.** With F7 Wine 7019 the owner's setup got past 0.0 %: it started its 64-bit unpackers (`cls-magic2_x64.exe`, `CLS-srep_x64.exe`, `xtool.exe`, `rpf.exe`) and wrote 1.2–1.3 GB, at 0.3–0.6 MB a second, with the app's swap rising from 70 to 1,158 MB (13 Dec, the owner's account; the logs are not in this repository). Three things in that account have a cause that the code shows:

- **Memory.** A 64-bit unpacker is told of all 15 GB and sizes itself by it: xtool's `-dm50p` is half of what Windows reports as installed memory [doc, xtool's source]. Android cannot give a Wine session that much.
- **The emulator's settings.** Installer mode put its careful FEX settings in the environment, and FEX ranks the environment above its per-program files [doc, FEX's source], so every unpacker ran with the setup's settings: code checked before every run, no multiblock, the vector and memcpy ordering guards on.
- **Two set-ups of one launch.** The trace shows Wine set up twice, about two seconds apart; the second one kills the first one's programs and its audio server. The app's X server screen starts a set-up whenever none has *finished*, so a second build of that screen within the first 18 seconds started another [doc, read in the app's code; what rebuilt the screen is not known].

**What 0068 changes**

| Area | What | Where it is in the code |
|---|---|---|
| Memory | An installer session sets `WINE_F7_MAX_PHYS_RAM_MB` (F7 Wine 7020 obeys it): Windows programs are told of **6 GB** by default; the sheet offers 4 GB, 6 GB, 8 GB and All (*overturned 13 Dec 2026 by patch 0069:* told of 6 GB the setup failed within seconds; the default is 10 GB and the choices are 10 GB, 12 GB, All and 6 GB). A value in the container's own Environment is kept. The sheet, the trace and the strip say when the game's Wine is older than 7020 | `F7InstallerRules.ramCapMb`, `wineNotice`, `F7Installer.applyLaunchEnv` |
| Unpackers' emulator settings | On an arm64ec Wine the installer's FEX settings go only into the container's `Config.json`, no longer into the environment, and 24 known unpackers each get a per-program file in `imagefs/home/xuser/.fex-emu/AppConfig/` with **FEX's own defaults plus full x87 precision** (**Standard**). The sheet also offers **Careful** (unpackers as the setup, no files) and **Fastest** (memory ordering off as well: can corrupt what a multi-threaded unpacker writes; only by hand). More names: container variable `F7_INSTALLER_HELPERS`, comma-separated. The files are removed at the next session start; a file the owner made is left alone | `F7InstallerRules.helperConfig`, `HELPER_PROGRAMS`, `F7Installer.writeHelperConfigs`, `clearHelperConfigs` |
| Code checks | **Check code before every run** is now off by default (`mtrack`, FEX's default); on means `full` for the setup only | `F7InstallerRules.smcOf`, the sheet |
| One set-up per launch | A second build of the X server screen while Wine is being set up reuses the first one's X server and starts nothing; the trace says so, and a line `xserver view: built (number N …)` records the screen's size, orientation and density at each build, to show what rebuilt it. Exiting before the set-up ends still cancels it | `XServerScreen.kt` (`WineSetupInFlight`) |
| One monitor | A newer installer monitor stops an older one, so the 30-second line is written once | `F7Installer.startMonitor` |
| The 30-second line | It now names the three busiest Wine programs with their share of a processor, threads and memory, the memory all Wine programs hold, and how much of what was written to E: is in the temp folders the setup unpacks into first | `F7InstallerRules.hostClause`, `F7Installer.targetBytes` |
| Overlay log | `libgnoverlay.so`'s debug log is written only with **Log every file and process call** on (or `F7_OVERLAY_LOG` set); it was on for every installer session | `F7Diag.kt` |
| Summary | `ai-summary.md` flags an installer session told of all the phone's memory, and counts F7 Wine 7020's `sync.cs_timeout` records: waits of 5 s are named slowness, 65 s or more a stall | `F7DiagRules.summary` |

**Where it differs from the request, and why**

- **The unpackers do not get reduced x87 precision, `SMCChecks` 0 or FEX's work-in-progress code cache.** Reduced precision is the fault that produced "Hile not fpund." (0065); with code checks off a program that rewrites its own code runs stale code; the cache is marked unfinished upstream. FEX's defaults are what every other program on the phone runs with.
- **Memory ordering (TSO) stays on for the unpackers** unless the owner picks Fastest. FEX's own text on turning it off: "Highly likely to break any multithreaded application". A wrong byte in an unpacked archive shows only as a failed check hours later, or not at all.
- **No processor variable of our own.** The sheet's Processors choice already sets `WINE_CPU_TOPOLOGY`, which Wine obeys.
- **Nothing done to the audio socket.** GameNative already deletes and recreates its folder at every set-up; the refused connection came from the second set-up killing the first one's server.
- **`libgnoverlay.so` is not rebuilt.** It is a checked-in binary, it costs a few `lstat` calls per file call and sees no reads or writes; only its log was a cost, and that is now off.
- **The app's manifest is not changed.** Which configuration change rebuilt the screen is not known; the new trace line records it first.
- **"60 s timeouts" were most likely 5 s waits.** Wine's first wait for a critical section is 5 s and its message names the *next* wait, 60 s [doc; shown on a desktop build]. F7 Wine 7020 records each with the seconds waited.

**Checked here:** all 68 patches apply on `c1dc119`; the 37 unit tests of the two rule files pass with Kotlin 2.0.21. The Android-side code (`F7Installer.kt`, `F7Diag.kt`, `XServerScreen.kt`) was read against the app's classes, not compiled here: the **GameNative F7 build** workflow compiled it (run 89). Not run on the phone: whether the unpack is faster is not measured.

## The install that stood at 0.0 %: patch 0067 (13 Dec 2026)

**Built; run on the phone on 13 Dec with F7 Wine 7019: the setup got past 0.0 % (the owner's account; patch 0068, above).** *Corrected 13 Dec 2026:* this line read "Not yet built or run". The full review of the request behind it, with the steps for the phone, is [`../wine/INSTALLER-HANG.md`](../wine/INSTALLER-HANG.md).

**Why.** In an installer session (patches 0065 and 0066, below) the owner's setup got as far as its first file and then stood at 0.0 %, a processor busy, nothing written (the request's account of the trace; the logs are not in this repository). The likely cause is in Wine: a 32-bit program could reserve 2 GB of addresses in one piece, and the unpacker `unarc.dll` then searches for memory for ever. GameNative's Wine gives every 32-bit program 4 GB of addresses unless `WINE_LARGE_ADDRESS_AWARE` says otherwise. The run also used GameNative's own Wine (`proton-11.0-2-arm64ec-13`), which writes no event log, and nothing said so.

**Without this patch:** the setup's entry › **Edit container** › **Environment** › **+**: Name `WINE_LARGE_ADDRESS_AWARE`, Value `0`; and **General** › **Wine Version**: `proton-11.0-2-arm64ec-7019`. *Corrected 13 Dec 2026:* the variable with Wine 7018 was tried the same day and the setup stood at 0.0 % again (the owner's account), as a setup that carries the large-address flag would; such a setup needs 7019, whatever the variable says.

**What 0067 changes**

| Area | What | Where it is in the code |
|---|---|---|
| Addresses | An installer session sets `WINE_LARGE_ADDRESS_AWARE=0`: a setup gets the 2 GB it has on Windows, unless its own file asks for 4, as a repack's setup most likely does (only F7 Wine 7019 covers that case). A value in the container's own Environment is kept; the trace says which applies | `F7InstallerRules.addressSpaceValue`, `F7Installer.applyLaunchEnv` |
| Which Wine | The sheet, the trace (a `WARNING:` line, which `ai-summary.md` picks up) and the end of the strip's line (`⚠ not the newest F7 Wine`) say when the game's Wine is not an F7 Wine from 7018 up (no event log) or is older than 7019 (shared memory kept as files), name the newest F7 Wine installed and give the path: Edit container › General › **Wine Version**. Nothing is switched by itself | `F7InstallerRules.wineNotice`, `F7Installer.newestF7Wine` |
| The Wine server | The 30-second `F7 installer` trace line ends with what `/proc` shows: `wineserver running` (or `idle`, `waiting for storage`, `no such process`), its share of a processor, its open files with `shared memory: N in memory, M tmpmap files`, and the busiest Wine program with its share. A program near 100 % with nothing written is a loop; a server waiting for storage is a stall. `programs: no answer` now reads `no answer from the guest's helper in time` | `F7Installer.hostClause`, `F7InstallerRules.hostClause` |
| Sound check | `F7 sound: SERVER DOWN` was about the audio server (PulseAudio), and was also written when its client only gave up after 5 s. It now reads `AUDIO SERVER: NO ANSWER in 5 s` or `AUDIO SERVER DOWN` | `F7SoundCheck` |
| Space | A setup started without the sheet (a custom game whose program is a setup) with too little room shows `⚠ low on space` on the strip for the whole session | `F7Installer.beforeWine` |
| Summary | `ai-summary.md` flags F7 Wine 7019's new records: a 32-bit program that could reserve 2 GB in one piece (`process.memory`), and 1 GB or more of shared memory with no file, with the programs that asked for it (`section.anon`) | `F7DiagRules.summary` |

**Where it differs from the request, and why**

- **No memory limit.** *Overturned 13 Dec 2026 by patch 0068:* the setup's unpackers are 64-bit programs, which see all the phone's memory. What was written: A 32-bit unpacker already sees at most 4,095 MB (2,047 MB with the variable above), and an archive's dictionary size is fixed when it is made. If a run is ever killed for memory, the container variable `WINE_RAM_REPORTING_BIAS` = megabytes to hide is already in GameNative's Wine.
- **The Wine is named, not switched.** The container keeps the Wine its owner chose.
- **`E:\Game` is not cleaned by the app.** It is the owner's folder: the menu › **Install folder E:…** › **Delete what is installed in E:**. The scratch folder T: was already emptied at every session start.
- **No route around `libgnoverlay.so`** for the Wine server's files: with F7 Wine 7019 the server makes none.
- **A USB-C drive** (*corrected 13 Dec 2026, patch 0069; this line read "needs nothing new: a setup picked on one is read where it is (`/storage/<volume>/…`); `/mnt/media_rw` is not readable by an app"*): a Samsung phone mounts one only at `/mnt/media_rw/<id>`, which an app with All files access can read and write [report: GameNative's code, other Samsung phones]. Patch 0069 finds a setup there and can put E: there.

**Checked here:** all 67 patches apply on `c1dc119`; the 31 unit tests of the two rule files pass with Kotlin 2.0.21 (`F7InstallerRulesTest` 21, `F7DiagRulesTest` 10). The Android-side code (`F7Installer.kt`, `F7SoundCheck.kt`) was read against the app's classes, not compiled here; the **GameNative F7 build** workflow compiled it (run 49135301428, 13 Dec): the whole app builds, the unit tests pass, the APK is signed with the F7 key, and the side-by-side install check passes on an Android 15 emulator. The APK `GameNative-F7-6cfd2d8` (SHA-256 `7a5d768a…cb181`) was handed to the owner and ran on the phone the same day (above).

## Installer mode, and a folder of evidence per launch: patches 0065 and 0066 (13 Dec 2026)

**Installer mode has run once on the phone** (13 Dec, the owner's account; the logs are not in this repository): the setup started and reached its first file, then stood at 0.0 % (patch 0067, above); with F7 Wine 7019 it then unpacked, slowly (patch 0068, at the top of these sections). *Corrected 13 Dec 2026 ([`../wine/INSTALLER-HANG.md`](../wine/INSTALLER-HANG.md)):* this line read "Neither has run on the phone". What was checked is at the end of this section.

**Why.** The owner's `setup.exe` in `Download/gt` (32-bit, Inno Setup) showed **"Hile not fpund."** about a quarter of a second after it started and never unpacked itself (the owner's report of the launch trace and event log; the files are not in this repository). The wrong letters are the clue: `F` (0x46) became `H` (0x48) and `o` (0x6F) became `p` (0x70), the last byte of an 8-byte block rounded up. A Delphi program copies memory through the x87 unit as 64-bit integers, and FEX's **reduced x87 precision** keeps only 53 of the 64 bits [inferred from the bytes; not yet confirmed by a run with the setting off]. GameNative's default FEXCore preset (Intermediate) turns reduced precision on, and it writes its FEX options into the container's `Config.json`, not the environment, which is why the trace showed 18 `BOX64_*` variables and no `FEX_*` one. GameNative itself runs GOG's Inno Setup installers on its Stability preset, which turns it off.

### Patch 0065: Run Installer / Setup.exe…

**How to use it**

1. Put the setup and its files anywhere in the phone's storage (they are read where they are; nothing is copied).
2. Open any game's page (for a new one: add a custom game with an empty folder) › the menu › **Run Installer / Setup.exe…** › **Pick the setup program…** (or **Pick the setup's folder…**, or **Programs in Download/gt…**). If the app cannot read the file it offers **Allow all files access**.
3. A sheet says what the file is (for example "Inno Setup, 32-bit"), how big its folder is and how much room E: has, with a warning when free space is under 2.2 times the folder's size or free memory is under 10 GB. Options: Inno Setup defaults (on), **Check code before every run** (off since patch 0068; it was on), memory **10 GB / 12 GB / All / 6 GB** and the emulator settings of the programs the setup starts **Standard / Careful / Fastest**, **Skip DirectX's web setup** (on), **Log every file and process call** (off), processors **4 / 6 / All** (*as of patch 0069; before it memory was 4 GB / 6 GB / 8 GB / All with 6 GB the default, and processors All / 4 / 6 with All the default*), extra arguments. Tap **Arm for the next Play**.
4. Press **Play**. That one launch runs the setup instead of the game. Install to **E:** (for Inno Setup `E:\Game` is already filled in). A strip at the bottom shows the amount written and the speed, with **Keyboard**, **Skip redist** (ends a Visual C++ or DirectX installer that hangs at the end), **Dim** (a black screen for a long unpack; tap to come back) and **Diag**.
5. When the setup closes, a list shows the programs it left behind; pick the game. For a custom game that becomes its program (Edit container › General › Executable Path), started in its own folder. The next Play is the game, with the container's own display, controller and FEX preset.

**What an installer session sets, for that launch only**

| Area | What | Where it is in the code |
|---|---|---|
| Emulator | `FEX_X87REDUCEDPRECISION=0`, `FEX_TSOENABLED=1`, `FEX_VECTORTSOENABLED=1`, `FEX_MEMCPYSETTSOENABLED=1`, `FEX_HALFBARRIERTSOENABLED=1`, `FEX_MULTIBLOCK=0`, `FEX_SMCCHECKS=full` (or `mtrack`): in the environment, so `setup.tmp` and every unpacker inherit them and no config file overrides them, and in the container's `Config.json` (*changed by patch 0068:* on an arm64ec Wine only in `Config.json`, so that the unpackers' own files can apply; *changed again by patch 0069:* `Config.json` holds FEX's defaults for every program and these careful values go into per-program files for the setup's own names) (`SMCChecks` as the number 2 or 1: FEX's JSON takes no word there) | `F7InstallerRules.fexEnv`, `F7Installer.applyLaunchEnv`, `syncFexConfig` |
| Drives | **S:** the setup's folder (also the working folder of the Unix process and of Wine), **E:** `files/installed_games/<game>` in the app's storage or a folder you pick (the menu › **Install folder E:…**), **T:\Temp** as `TEMP` and `TMP` (`files/installer_tmp/<game>`, emptied when the session ends). The links are made before any Wine program runs. All three are outside the Wine prefix, so the overlay library has nothing to copy up | `F7Installer.beforeWine` |
| Inno Setup | `/DIR="E:\Game" /LANG=english /NOICONS /LOG="D:\F7\inno-install.log"`; the wizard stays on screen | `F7InstallerRules.innoArgs` |
| Screen and input | X11 (not Gamescope), the touch pointer as a trackpad with a visible cursor, no on-screen pad, player 1's connected flag off, F7 tap off | `F7Installer.wantsX11`, `sessionStart` |
| Staying alive | A foreground service with a partial wake lock (the notification repeats the strip's line); the processor limit is `WINE_CPU_TOPOLOGY` (Windows programs see 4 or 6 processors, so an unpacker starts fewer threads) | `F7InstallService` |
| Records | `WINEDEBUG=err+all,warn+file,warn+loaddll,warn+seh,fixme-all` (with the logging switch also `+file,+process`) into `Download/F7/installer-wine.log` (16 MB at most); an `F7 installer` trace line every 30 s (E:'s size, the scratch folder, free space, memory, the programs running) in place of `F7 perf` | `F7Installer.guestLine`, `monitorLoop` |

**Without the menu:** a custom game whose own program is a setup (a folder with `setup.exe` added as a game) starts as an installer session when you press Play, with the options as last chosen; the trace says so.

Also in 0065: the 30-second `F7 perf` loop used to stop only when the *next* session began, so it kept writing after `session end: guest_terminated`; it now stops at the session's end. **gt** (patches 0061–0064) hands a setup program to installer mode and keeps its disc-image copies.

**Where it differs from the request, and why**

- **The command still goes through `winhandler.exe`.** The `\"D:\gt\setup.exe\"` in the trace is how every GameNative game is started and is not a fault; the app needs winhandler for its process list, End process and the touch pointer. The path problems are met by S: and the working folder.
- **The Inno log is `D:\F7\inno-install.log`**, not `Z:\storage\…`: in GameNative Z: is the app's Linux root, which has no `/storage`.
- **No copy of Visual C++ runtimes is installed.** The trace says whether `vcruntime140.dll`, `msvcp140.dll` and `ucrtbase.dll` are in the prefix, 64-bit and 32-bit; GameNative's own pre-install steps put them there.
- **The processor limit is `WINE_CPU_TOPOLOGY`**, not `taskset`: binding threads to cores does not make an unpacker start fewer of them.
- **"Write amplification" by `libgnoverlay.so` is not shown.** The library rewrites paths and copies a file up when it is first opened for writing; it does not see reads and writes. E: and TEMP are outside the prefix all the same, and 0066 records what the overlay did.
- **E: is outside the container**, so deleting the container does not delete the game: the menu › **Install folder E:…** › **Delete what is installed in E:**.
- **Code checks before every run (`full`) are slow** on a multi-hour unpack; `mtrack` is the faster setting and is one switch away. Which the setup needs is not known. *Since patch 0068 `mtrack` is the default:* it is FEX's own default; no run of the setup has used it yet, so the first run on 0068 tests it.

### Patch 0066: a session folder, `ai-summary.md`, Export AI Diagnostics

Every launch (a game or a setup) is a **session** with a name, `F7_SESSION_ID` = `<UTC time>-<appId>-<4 characters>`, and a folder, **`Download/F7/sessions/<name>/`** (the newest 12 are kept):

| File | Holds |
|---|---|
| `fs-snapshot.json` | Written just before Wine starts: All files access and free space; the program (Unix path, readable, size, PE machine, installer marker); every drive link (target, real path, exists, free space, file system); the overlay's folders and the upper layer's size; the key environment; FEX's `Config.json`; the files beside the program, one folder deep |
| `session-events.jsonl` | F7 Wine's event log, routed here by `WINE_F7_EVENTLOG` (a value in the container's own Environment wins). With Wine patch 0015: every program's start (command line, arguments, working folder, FEX settings) and exit code, programs that could not start, and every file asked for and not found, with its Unix path |
| `host-events.jsonl` | The app's own watch, every 5 s: each process as it appears and goes (peak memory, bytes read and written), so a killed program is still seen; disk traffic and free space; memory, heat and the charger; Android's requests to trim memory |
| `wine-console.log`, `fex-runtime.log`, `display-input.log` | The guest's output, FEX's lines of it, and the screen and input steps of the trace; 5 MB each at most |
| `overlay-shim.log` | `libf7redirect.so`'s count of rewritten paths and a line if its target folder is missing; in an installer session (or with `F7_OVERLAY_LOG=1` in the container's Environment) also `libgnoverlay.so`'s own log of copy-ups, deletes, renames and failures |
| `launch-trace.txt`, `ai-summary.md` | At the session's end: a copy of the trace, and a summary under 300 lines, the verdict first |

**To send a session to an AI or a person:** a game's menu › **Export AI Diagnostics…** and pick the session; or, during a session, hold the round **≡** button › **Export AI Diagnostics**; or **Diag** on the installer strip. It writes `Download/F7/diag-<name>.zip` and opens Android's share sheet. Start with `ai-summary.md`.

A message box that F7 Wine records is also shown as a notice by the app, so a dialog behind another window is not missed.

**Where it differs from the request**

- **No socket between guest and host.** Guest to host is the event file, read every 5 s; host to guest stays winhandler (the quick menu's End process, the strip's Skip redist) and the session's own exit. A socket needs code on Wine's Unix side and was left out.
- **One folder, not two.** The session folder is in `Download/F7` when that is writable, else in the app's own files.
- **Bytes read and written per program are the host's count** (`/proc/<pid>/io`, the bytes that went through read and write calls), not Wine's; memory-mapped reads are not in it.
- **`libgnoverlay.so` is not rebuilt** (it is a prebuilt file in GameNative's tree): its log is its own debug output, as upstream wrote it. `libf7redirect.so` is ours and has the new lines.
- **No file fingerprints** in the snapshot's folder list: sizes and readability only.

**Checked here:** all 66 patches apply on `c1dc119`; the 25 unit tests of the two rule files pass with Kotlin 2.0.21 (`F7InstallerRulesTest` 16: detection by name, PE machine and marker, the FEX values, `Config.json`, drives, space, the candidate list; `F7DiagRulesTest` 9: the session name, reading event lines, the summary's verdict, de-duplication and its 300-line limit); `f7redirect.c` passes `clang -Wall -Werror -fsyntax-only`. Built in CI (run 49077156476, 13 Dec): the whole app compiles, both test classes pass there too, and the side-by-side install check passes; the unsigned APK `GameNative-F7-06be8c8` (SHA-256 `70e7dc7e…6034d`) waits on `refs/builds/gamenative-f7` for the owner's signature. Not run: everything on the phone, including whether full x87 precision cures "Hile not fpund."

## Rockstar's service, and a registry that is kept: patches 0045 and 0046 (11 Dec 2026)

**Patch 0045: a launcher-logs test.** GTA V's test menu has **Rockstar launcher service logs**. It sets `WINEDEBUG=+warn,+err,+fixme,+loaddll,+service,+timestamp,+process,+pid,+tid` (no `+seh`, which filled the 32 MiB guest output in 103 s), turns Wine's debug logs on and quiet logs off. Meant for F7 Wine 7016 or newer. Built in CI (run 48816049314); untested on the phone.

**Patch 0046: GTA V's pre-start creates the service.** Five runs on 11 Dec show Rockstar's launcher running `RockstarService.exe install` at every start, the install taking 9 to 15 s under FEX, and the launcher checking again after 5 s and stopping with *Failed to initialize background service*. Before the launcher starts, GTA V (271590, 3240220) now gets a short Wine session in its container that runs

`sc create "Rockstar Service" binPath= "\"C:\Program Files\Rockstar Games\Launcher\RockstarService.exe\"" DisplayName= "Rockstar Game Library Service" start= demand`

and waits for it and its wineserver to exit, so the registry is written before the game's session starts. The trace's `rockstar service pre-start` line gives `sc`'s exit code: 0 created, 1073 already there. It is skipped, and the trace says so, when `RockstarService.exe` is not installed.

**Patch 0047: the service starts with Wine.** On Wine 7016 the service starts (14.5 to 16.9 s), but every `RockstarService.exe` spends about 15 s before it does anything, the launcher's own `start` helper included, and in the 16:56 run the launcher stopped waiting after about 10 s. The pre-start now also runs `sc config "Rockstar Service" start= auto`, so Wine's service manager starts the service while Wine boots, before the launcher runs; the launcher looks at the service's state before it runs its helper (7014 run). The trace line gives both exit codes. Costs: Wine's boot, and the pre-start's own short session once the setting has stuck, each take about 15 s longer. The container variable `F7_ROCKSTAR_SERVICE_DEMAND` (any value) keeps the service demand-start. Untested on the phone.

**Patch 0048: 0047 done with the registry, and set-ups on the newest F7 Wine.** Wine's `sc` has no `config` command: 0047's `sc config` failed with 1639 in the 17:39 run. The pre-start now creates the service with `start= auto` and sets `Start` (2) in its key with `reg add`; the trace line gives both exit codes. That run was also on Wine 7014: GTA V's set-ups A to D named 7014, so picking set-up C moved the container back from 7016, and the switch replaced `system.reg` (the pre-start had to create the service again, `sc exit 0`). The set-ups now take the highest-numbered F7 Wine installed, 7014 or later. Untested on the phone.

**Patch 0049: Rockstar's own logs, copied out at the end of every session.** In the 17:44 run the launcher waited for the service and opened Rockstar's sign-in page, which drew its background and footer but no form for 13 minutes. The launcher's browser runs with `--log-severity=disable`, so the guest output has nothing on why. When a session ends the app now copies the `*.log` and `*.txt` files from the container's `Documents\Rockstar Games`, `AppData\Local\Rockstar Games` and `ProgramData\Rockstar Games` (three folders deep, never the browser's data folder `Social Club\Launcher\Renderer`, each cut to its last 8 MiB) to **Download/F7/rockstar-logs**, and the trace's `rockstar logs` line names them. They can hold the Rockstar account's name or e-mail: read them before sharing them, and never commit them.

**Patch 0050: GameNative's own Rockstar sign-in, brought up to date.** GameNative has a stand-in for Rockstar's launcher that signs in through an Android window, with no Chromium under Wine. Upstream moved its helper archive to `20261210` and `20261211` on 10 and 11 Dec (#2603, #2609: *sign-in on Social Club 2.4.0.319*), the Social Club version the phone's launcher updated itself to; our base `c1dc119` still had `20261126.2`. The patch takes `20261211` (the only upstream change in the Rockstar code since `c1dc119`), and the container variable `F7_ROCKSTAR_STANDIN` (any value) makes GTA V's pre-start leave Exec Arguments at `-nobattleye`, so the stand-in runs although Rockstar's launcher is installed. Enhanced has never run with the stand-in; Legacy's was refused the title's token (chain D8.1). Not yet run.

**Patch 0051: the stand-in switch that works.** Our own patch 0008 switched GameNative's stand-in off for the whole side-by-side app, so 0050's variable only changed Exec Arguments: in the 21:10 run `PlayGTAV.exe -nobattleye` ran Rockstar's installer (`Redistributables\Rockstar-Games-Launcher.exe /s /t`), which stopped with *Please close down the Rockstar Games Launcher before running this installer* (the service was running) and then *Unable to install prerequisites*. `F7_ROCKSTAR_STANDIN` now clears 0008's switch, a marker file keeps it cleared from app start, and the Rockstar-service pre-start is skipped. At the first Play after installing, the switch flips during the start: if no sign-in window comes, press Play once more. Not yet run.

**Patch 0055: the frame meter.** Ran on the phone on 12 Dec (21:39 UTC run: the panel, the trace lines and the report all worked; the panel was lost on unfold, which 0056 fixes). GTA V's menu › **Try a GTA V set-up** › **Frame meter…** shows fps and smoothness with and without F7 frame generation: a panel over the game (top left: what the game draws, what the screen gets, how even, one bar per shown frame), or a with and without test that holds frame generation for 30 s out of every 60 in one session. Every 30 s it writes an `F7 meter` line into the launch trace and rewrites `Download/F7/frame-report.txt` (a summary with and without, a rule-of-thumb reading, one line per window); **Last report** › **Share** sends it as text. The report holds no names or paths. The figures come from `libf7fg`, which now measures the game's frames whether generation is on, held or off; outside a Gamescope session the panel shows only the app's own counter. How to read it: [`kit/f7fg/README.md`](../f7fg/README.md), "The frame meter". **Back to baseline** switches it off.

**Patch 0056: a menu button, a quiet exit, a meter that follows the fold.** Not yet run on the phone. A round button at the top centre of the game opens the in-game menu with a tap, whatever the back swipe does; holding it asks **Close the game?** (**Close the game**, **Hide button**, **Keep playing**). Exit shows "Closing the game…" at once, the Rockstar logs are copied off the main thread, and a game you closed no longer ends with "Game terminated with error status: 137". The frame meter moves its panel to the new window after a fold or unfold, writes `F7 screen` lines for each change of screen and `F7 mem` lines when Android asks for memory back, adds free RAM and swap to every window, marks windows from before `GTA5*.exe` "(before the game)" and leaves them out of the summary, and stops at Exit. The sound check now also runs every 2 minutes and 2 s after each fold or unfold.

**Patch 0057: the meter says why, and who holds the memory.** Not yet run on the phone. It goes with the frame generator's fourth round (`kit/f7fg/README.md`): as many in-between frames as the screen has refreshes to fill, one sent every refresh from a short queue. The meter's trace line, panel and report now count each refresh that got no new frame against its cause (the game's frame came late, the game was under 17 fps, or a frame that was ready reached the screen late), and the report's first lines name the main cause and what helps; they also flag memory (free RAM under 1 GB or swap growing by 2 GB) and heat (thermal status 2 or more). GTA V's menu › **Try a GTA V set-up** › **Memory…** › **What holds the memory now?** lists this app's own tree (Wine and the game), the stop-list apps that are running, the owner's other apps and the system's by RAM, and where swap (RAM Plus) lives: compressed RAM or storage (needs Shizuku for all but the first). While playing with **Free memory at every Play** on, apps from the stop list that started again are stopped again every two minutes (`F7 mem watch` in the trace, with the heaviest other processes), and the low-memory sweep starts at 1,500 MB available instead of 700, which the 12 Dec run never reached (it sat at 750 to 800 MB).

**Patch 0058: the meter reports how right the generated frames are.** Not yet run on the phone. It goes with the frame generator's fifth round (`kit/f7fg/README.md`): about once a second the library holds a real game frame out, makes it again from the frames before and after it, and compares the two in 32 px squares. The meter's trace line gives, per 30 s window, the average error (beside a plain mix's), the worst areas, the share of the picture clearly wrong and that share by cause: whole areas lost (too fast or too busy for the search), edges or wobble, wrong match, appeared or hidden, and where the worst spot most often was. The report (the game's menu › **F7 frame meter**) sums it up in plain words, most common cause first, with what each means and whose fix it is. The check spans twice the motion of a frame shown, so the screen is better than it reads. **No frame is held back for it**: it is a log for finding the cause. `F7Meter.kt` only; the library's values 42–61 carry it.

**Patch 0059: taps a slow game can see, frame generation down to 10 fps, GPU memory in the trace.** Not yet run on the phone. It answers the 12 Dec 23:55 UTC run, where the owner was not sure the on-screen pad's inputs were accepted and the game drew 12 to 19 fps.
- **Taps** (`F7Tap.kt`, `WinHandler.writeGamepadState`). A pad's buttons reach the game as a state the game reads once a frame; a tap that goes down and up between two reads is never seen. In that run the pad's changes did reach the game's shared memory (9 to 809 changes per 30 s, player 1 connected), so nothing was lost on our side, but with frames 65 ms apart and one in twenty over 100 ms an ordinary tap can fall between two reads [inferred: not measured in the game]. Now every button change, and every trigger change past its first tenth, stays at least 1.25 game frames + 10 ms (35 to 160 ms, from the app's own frame times) before the opposite change goes through. A press reaches the game at once, as before; sticks are untouched. The 30 s `F7 input` line counts the changes held back. Off: the game's menu › F7 tests › **Button taps as they are: no minimum press time**.
- **Frame generation** covers game frames 22 to 100 ms apart (10 to 45 a second), up from 60 ms (`kit/f7fg/README.md`).
- **Memory.** The `F7 mem` line adds GPU memory, in all and the game's (`dumpsys gpu --gpumem` through Shizuku): the driver's allocations are in no process's RAM figure. The swap reading now says when the shell may not read `/proc/swaps` (the run's "none listed") and tries zram's own count. F7 tests › **Close the Rockstar launcher's web pages 60 s after the game starts (untested idea)** ends the launcher browser's page processes (about 1.6 GB of RAM and swap in that run), never the launcher, and writes `F7 mem trim` lines saying what came back and whether the game stayed up.
- **The frame report** gives each cause as a share of the causes: the counts did not add up to the total (4,317 of 3,893).

**Patch 0060: launcher memory in steps, frame generation's floor and 30 goal, low-memory graphics.** Not yet built or run on the phone (13 Dec 2026: written in a session that could not push or start the APK workflow). It answers the 13 Dec 00:52 UTC run on the 0059 app: free RAM fell from 8.6 GB to 0.7 GB, swap grew from 2.1 to 12.2 GB, and the game fell from 26 to 10 fps; the launcher's browser held 3.4 GB all session; the game held 6.3 GB of GPU memory; the generated frames read 5 to 9 % wrong at 22 to 26 fps and 30 to 46 % wrong at 10 to 15 fps. Three new items at the end of GTA V's menu › **Try a GTA V set-up**:
- **Launcher memory…** (`F7Memory.kt`). What is ended 60 s after the game's process is seen: **Off**; **Pages only** (the browser's page processes, the old `f7Test.launcherTrim`, about 1.6 GB); **The whole browser** (every `SocialClubHelper.exe` process: pages, GPU, network and its main process, about 3.4 GB in that run; `Launcher.exe` and the game are left alone); **The launcher too** (a test: also `Launcher.exe`, about 0.5 GB more; the game is a child of the launcher and on a PC goes with it [inferred, not looked up], so expect the game to close). Processes are told apart by the name of their main thread, as `/proc` shows it for a Wine process (`CrRendererMain`, `CrBrowserMain`, `CrGpuMain`, `…CrUtili…`, `launcher.exe`). If the parts come back and hold 300 MB or more they are ended again, three times in all, two minutes apart. The trace's `F7 mem trim` lines say what was ended, what came back a minute later and whether the game stayed; a game that goes within two minutes of a trim is put down to it, and the menu's title shows the last verdict. Nothing but the pages-only step's idea is tested: whether the launcher starts its browser again, shows an error or closes is what the first run finds out.
- **F7 frame generation: goal and floor…** (`F7FrameGen.kt`, `F7Fg.kt`, `libf7fg`'s `nativeTune`). **The floor** is the slowest game rate that still gets in-between frames: 20 fps unless chosen otherwise (25, 15 or 10), on the game's smoothed rate with a tenth of give (off under 20, back on at 22), so it does not switch frame by frame; a single frame may be half as long again as the floor's gap (75 ms at 20) before it passes as it is. Under the floor the game's own frames are shown. **Goal 30** shows a new frame every second refresh of the 60 Hz screen: a game at about 11 to 17 fps gets one in-between frame a game frame, not three; at 17 fps or more its own frames are shown. The meter's report counts in turns of two refreshes with the 30 goal and names the floor in its "game too slow" cause. Details and desk tests: `kit/f7fg/README.md`, sixth round.
- **Low-memory graphics** (`F7GameSettings.kt`, also More tests › `lowMem`). Writes **Texture Quality** as 0 (Normal) and every ray tracing switch as false into the game's own `settings.xml`, at the switch and again at every Play (the game writes its own values back when it closes). Only entries the file already holds are changed, nothing is added, and the values from before are kept beside the file (`settings.xml.f7-before-lowmem`) and put back when it is switched off. A profile leaves it on; **Back to baseline** undoes it. The ray tracing entry names (`Raytracing_Enabled`, `RTShadows_Enabled` and the like) were read in one player's Enhanced file posted on the web [report], not in the owner's; the `F7 game settings` trace line says what this game's file held. How much of the 6.3 GB is textures is not known: the next run's `GPU memory` figures say.
- **Also:** with Wine's logs on, the keyboard-layout stub's `fixme` lines are left out (`fixme-keyboard`): they were 146,730 of that run's 240,313 guest-output lines, about 250 a second. Back to baseline also clears the launcher step and the goal and floor.

Checked here: all 61 patches apply on `c1dc119`; every file under `app/gamenative/f7` but `F7MenuButton.kt` (Compose) compiles with Kotlin 2.0.21 against Android 34's `android.jar`, GameNative's own Java sources and small stand-ins for the app's other Kotlin classes; `F7GameSettingsTest`'s four cases pass against a stand-in for JUnit; `f7fg_android.c` passes a syntax check against stand-in NDK headers. The Android build itself was not run.

**Patch 0061: gt, set up a recompiled game with its setup.exe and your own disc images.** Not yet run on the phone. The owner wants to play a recompile, gt, whose setup program works with `.bin` files. A static recompilation ships no game data: a setup program reads the owner's own disc images once and writes the prepared data beside the game (OpenGTPS1, the Gran Turismo 2 port, works this way: run `OpenGTPS1-Setup.exe`, then `GranTurismo2PC.exe` [doc], its release notes). Which GT recompile the owner means is not recorded yet. In GameNative such a port is a **custom game** (its folder imported), which the container sees as drive A:. A custom game's menu gets **gt: run its setup.exe…** (`F7Gt.kt`; Steam games do not get it):
- **Copy disc images into the game's folder…**: the system folder picker, then every disc image in the picked folder (`.bin`, `.cue`, `.img`, `.iso`, `.chd` and the like) is copied next to the game's programs, so its setup finds them; a file of the same name already there is left as it is. Wine cannot read files another app put on the phone, so they must come in.
- **Run a program from the game's folder…**: the setup is listed first; then its arguments, if any. **The next Play runs it instead of the game**, once, in its own folder and without the game's launch arguments, with the game's own Wine, FEX and graphics settings, so what it writes lands where the game looks. The Play after that is the game again: the program set in Edit container › General › Executable Path (`GranTurismo2PC.exe` for OpenGTPS1, not the setup).
- **Run a program from another folder…**: the same for a program outside the game, copied into `Download/F7/gt` (drive D:) unless Wine can read it where it is. **Cancel** disarms a run.
- The trace's `F7 gt` lines say what was copied, armed and run.

Checked here: `F7Gt.kt` compiles with the F7 files (androidx's `ComponentActivity`, the folder-picker contract and `DocumentFile` as stand-ins with their signatures); `F7GtTest`'s four cases on the Windows path a file gets pass. The menu, the picker and the launch were not run.

**Patch 0062: gt uses disc images where they are, and copies only when Wine cannot read them.** Not yet run on the phone. Every container maps Download as drive D: (GameNative's default drives), so the owner's `Download/gt` is `D:\gt` in Wine. But the F7 app is GameNative's modern build, which has no All files access, so neither it nor Wine can open files another app put in Download, and 0061 copied the images every time. 0062 declares All files access in the F7 build (`MANAGE_EXTERNAL_STORAGE`; off until the owner turns it on in Settings › Apps › GameNative F7 › All files access) and renames 0061's first item **Disc images: use them where they are, or copy…**:
- a drive of the container reaches the picked folder and every image there can be read: nothing is copied; the note gives their Windows path and the image to give the setup (the first `.cue`, as it names its `.bin`), and the arguments box for the next program repeats where the images are;
- the folder is on a drive but cannot be read: a choice, **Allow all files access** (opens Android's page for it; come back and pick the folder again) or **Copy instead** (the 0061 copy into the game's folder, drive A:);
- no drive reaches it (an SD card, a cloud folder): the copy, as before. **Run a program from another folder…** offers the same switch before copying a folder.

Checked here: the F7 Kotlin files compile with GameNative's `com.winlator` sources and the same stand-ins; all 62 patches apply on `c1dc119` to the tree they were made from. Whether Wine reads files in Download once the switch is on was not run.

**Patch 0063: gt's copies keep going in the background, at full speed.** Not yet run on the phone. 0061 and 0062 copied in the app's own process, which Android may slow or freeze once the app leaves the screen. 0063 moves every gt copy (disc images, and a folder for **Run a program from another folder…**) into `F7CopyService`, a foreground service (data sync) that keeps the CPU awake while a copy is left. Its notification shows MB done of MB total and, at the end, the result with the speed in MB/s, which the trace's `F7 gt` line repeats. A file is copied in the kernel (`FileChannel.transferTo`) when the picked document opens as a file descriptor, else through a 4 MB buffer (0061: 64 KB). A disc image already in the game's folder with the wrong size, a copy that stopped part-way, is copied again (0061 left it as it was). Checked here: the F7 Kotlin files compile, with stand-ins for androidx's notification and `ContextCompat` classes; all 63 patches apply on `c1dc119` to the tree they were made from.

**Patch 0064: gt lists Download/gt directly.** Not yet run on the phone. The owner's `setup.exe` is in `Download/gt`, but **Run a program from the game's folder…** lists only the custom game's own folder (drive A:), where the import found just QuickSFV, so setup.exe never showed. The gt menu gets **Run a program from Download/gt (D:\gt)…** (shown when that folder exists): with All files access on it lists the folder where it is, with the setup first; without it, a dialog says how many files this app sees and offers the switch or the folder picker (a copy). Every program list now names the folder it shows (`Download/gt`, not just `gt`) and has an **Other folder…** button, and an empty list says how many files were seen. The trace's `F7 gt` line records files seen, All files access and the programs found. Checked here: the F7 Kotlin files compile; all 64 patches apply on `c1dc119` to the tree they were made from.

**Patch 0054: the Steam host can reach its certificates and its saved login.** The 12 Dec 17:26 UTC run, on the 0053 app, showed why Rockstar's launcher says "Steam failed to initialize": the Steam host started, wrote `unable to load trusted SSL root certificates`, and 1.5 s later `not logged on -- aborting` (status `FAILED:login`). The host is `libsteambootstrap.so`, a binary with no source in GameNative's tree, the same file on GameNative master of 12 Dec. Its machine code has the official package's name built in: it sets `STEAM_SSL_CERT_FILE` to `/data/data/app.gamenative/files/cacert.pem` and keeps the saved Steam login in `/data/data/app.gamenative/files/imagefs/.steambootstrap/<SteamID>`. The side-by-side build rewrites those folder names only in source files, so under `app.gamenative.f7` the host could open neither. 0054 preloads the F7 path shim (`libf7redirect.so`, already used for the game) into the host, and the shim now also rewrites `symlink`, `symlinkat` and the 64-bit-offset names of its calls. The trace gets a line `steam host: prepareApp(N): path shim on; cacert.pem N bytes; …; account set, token set, SteamID set`, and at the end of a session the host's Android log lines for the launch (`Login failed with EResult=N`, saved login found or not), with the account name and SteamID taken out. Whether the missing certificates were the whole cause is not shown: the log-on worked in 5 of 9 launcher starts with the same fault, so the next failure's `EResult` decides. The shim change was compiled and tested on Linux; the app code is compiled only by the workflow. Not yet run.

**Patch 0053: the Steam host in the launch trace.** The trace line `SteamBootstrap.start rc=0 (logged on)` only means the settings were stored (`start` returns 0 whatever happens). The process that Wine's Steam library talks to is started by `prepareApp`, which returned silently in five places, and Rockstar's launcher failed with "Steam failed to initialize" in 3 of 9 starts (chain-inbox ERD27; 4 of 9 with the 12 Dec 17:26 UTC run). Now each exit is a trace line `steam host: …`, the host's alive and status values are written when they change (sampled every 2 s for 3 minutes), and at the end of the session the last 20 lines of its log for this launch are written to the trace (they may hold the Steam account name: read before sharing).

**Patch 0052: the logs where they can be found.** 0049's copies (`*.log` in the subfolder `rockstar-logs`) were reported by the trace but could not be found on the phone. They are now written flat, beside `launch-trace.txt`, each named `rockstar-….txt`.

**Why the service the launcher created was gone at the next start.** Read in the code, not measured:
- **Every session end lost the registry.** The environment's stop (`BionicProgramLauncherComponent.stop`, the same in the glibc one) sent SIGKILL to every process of the app's user, wineserver included, and only then ran `wineserver -k`, which found nothing to stop. This Proton's wineserver (`a23e5548d1`) has no timed registry save: it writes `system.reg` and `user.reg` only when it exits by itself (SIGTERM, SIGINT from `wineserver -k`, or 3 s after its last process) or when a program calls `RegFlushKey`. So every HKLM change of a session was lost, a status-0 install included. Patch 0046 sends wineserver SIGTERM (and SIGCONT, in case the session was paused) first and waits up to 3 s; the trace's `wineserver stop` line records it.
- **A Wine version change replaces `system.reg` on purpose.** At the first launch on a new Wine version a thin container copies the new base prefix's `system.reg` over its own and keeps the old one as `system.reg.prev`; a full container unpacks the new version's container pattern over itself. So the first launch after switching 7014, 7015 or 7016 starts from a clean HKLM. `.wine` in `imagefs_shared/home/xuser-STEAM_3240220` is not restored or overlaid at other launches: activating a container only points `home/xuser` at it.

## Seeing why a launch fails, and GTA V's settings: patch 0009 (8 Dec 2026)

Only in the side-by-side app. Not yet run on the phone.

**Where to look after a black screen.**
- **Settings › Debug › F7 launch trace.** It shows every step of the last launch, the command, the exit codes, the reason the session ended, and the last 200 lines the game printed. **Save** writes it as one file to send. The subtitle shows the last failure.
- **Download/F7 in the Files app:**
  - `launch-trace.txt` is the steps, with seconds since Play;
  - `guest-output.txt` is everything Wine, FEX, gamescope, DXVK and VKD3D-Proton print;
  - `gamenative-f7-logcat.txt` is the app's own log;
  - the `.prev.txt` files are the launch before.
- A failed launch now shows a message on screen, where it used to show only a hidden log line.

**What the trace answers.** Whether the gamescope payload and its files are there, whether the gamescope DRM daemon started (its return code was ignored before), the exact command, the environment with tokens hidden, and whether the process ended with a code and how fast.

**Switched on at first start:** Settings › Debug › Enable Wine Debug Logs, and the performance overlay.

**A new GTA V container (Enhanced 3240220 or Legacy 271590) starts with:**
- 1280x720;
- Wrapper with Turnip Gen8 V30;
- DXVK 2.4.1-gplasync;
- VKD3D 3.1 if installed, at feature level 12_0 (Enhanced uses VKD3D);
- Wine proton-11.0-2-arm64ec-7014 if installed, else the default;
- FEX Intermediate;
- *Launch Steam Client* on with *Steam Type* Normal, because Headless runs only in the official app;
- FPS limiter 30;
- `DXVK_LOG_LEVEL=info` and VKD3D warnings.

The trace's `F7 GTA V defaults` line says what was set and what was missing. **Patch 0010 (8 Dec 2026): an existing GTA V container keeps its download.** The first time the F7 app opens a container for GTA V Enhanced (3240220) or Legacy (271590) after this build, it applies the same list in place, once (container extra `f7GtaDefaultsV1`). It never touches the game's folder or the Wine prefix, and the trace's `F7 GTA V defaults: existing container` line records the old values. Added to the list for Enhanced: the `VKD3D_SHADER_MODEL` line is removed (the probe reached 6.6 without it: chain D8.27, S15.15), **Display Server** goes to X11 (Gamescope failed before Wine started in this app: chain-inbox OD4) **Exec Arguments** gets `-nobattleye` if empty, and on Wine 7014 a container-wide `WINEDLLOVERRIDES` that names dxgi or a d3d DLL is removed (it takes DXVK and VKD3D-Proton from the game: chain O9.10). All untested on the phone. Not baked in, so by hand: Developer options › Disable child process restrictions; sign in to Rockstar yourself.

**What an app cannot set:** Developer options › Disable child process restrictions. Turn it on yourself.

## GameNative's closed parts and our open equivalents: patch 0011 (8 Dec 2026)

GameNative runs games with some closed parts of its own (its `THIRD_PARTY_NOTICES`). What the F7 app uses in their place, each written by us or the publisher's own program:

| GameNative's closed part | What it does (their notices) | The F7 app's equivalent | State |
|---|---|---|---|
| `libredirect.so`, identifier job | Rewrites the old package name to the running one | **`libf7redirect.so` (patch 0011)**: open, written from scratch; rewrites `/data/data/app.gamenative/` and `/data/user/0/app.gamenative/` to the F7 app's own folder in the guest. Logs its first 24 rewrites as `[F7REDIRECT]` lines (guest output) | Built in CI; untested on the phone |
| `libredirect`'s Android 15 exec job | Lets Wine start programs from the app's folder | GameNative's `libredirect-bionic-wx-minimal.so`, which names no package (chain-inbox OL3) | In use, unchanged |
| Rockstar stand-in (`rgschost`) | Serves the launcher channel to the game's own Social Club | **Rockstar's genuine launcher** (patch 0008), the program the stand-in stands in for | Ran on Wine 7013 (1 Dec); not yet in this app |
| Headless Steam host (`steamhost`) | Signs Valve's client on with the app's token | **Valve's client, signed in by you** (*Steam Type* Normal), with patch 0005's redistributables manifest | Patch 0005 unrun |
| `libsteambootstrap.so` (Bionic Steam) | Starts Android `libsteamclient.so` with the token | GameNative's own, unchanged; their notices invite a replacement, but how it drives `libsteamclient.so` is unpublished | Untested in this app |
| `libkgslshim.so` | Turnip on locked-down GPUs (Quest 3) | Not needed: loaded only in XR builds | — |

**Not recreated, on purpose:** the stand-ins' launcher and licence protocols. GameNative withheld them because they document the publishers' anti-piracy channels; a re-creation would mean reverse-engineering those channels. The genuine programs do the same job lawfully.

**What 0011 can fix, and what it cannot.** The Wrapper driver's public source (GameNative/mesa, `wrapper_bcdec.c`, `wrapper_bcn_cache.c`, `wrapper_bcn_gpu.c`, `wrapper_device.c`) writes its texture caches and diagnostics under the official folder and checks every failed open, so in the F7 app those caches silently never fill: a slower start each time, not a crash. The shim, plus `WRAPPER_CACHE_PATH`, gives them a folder. Whether a closed payload (Gamescope's) also names the official folder could not be read here (its download host refused this container); the shim covers that too if it does. The DXGI crash on X11 is still untraced: the `[F7REDIRECT]` lines and `launch-trace.txt` of the next run say whether any official path was asked for.

## Finer aiming, and a Cool 30 profile: patch 0029 (9 Dec 2026)

**Why:** in the 18:00 run the cap held 30 for about 7.5 minutes; then the phone reached heat level 3, the GPU sat at 95–99 % and the game fell to 16–21 fps (chain inbox GX62, GX63). At that frame rate every frame shows your aim 50–60 ms late, and GameNative passes the right stick to the game in a straight line, so small moves already turn fast.

**Controller feel** (test menu › **Controller feel…**), from the next Play, right stick only:

| Preset | What it does |
|---|---|
| Off | as before |
| Precise | small moves much slower (curve 1.8), full tilt still full speed; 65 % speed while the left trigger is held |
| Very precise | curve 2.4, top speed 90 %, 50 % while aiming |
| Aim only | normal feel, 55 % speed while aiming |

Start with **Precise**. Then in GTA V (Pause › Settings, the controls and first-person pages): **Targeting Mode** an Assisted Aim for the police fight, **First Person Aim/Look Deadzone** at its lowest (the app now does the dead zone), **First Person Aiming Sensitivity** and **First Person Look-Around Sensitivity** about a third, **First Person Aim/Look Acceleration** lower. The names are from several players' guides (patch 0033), not yet seen in Enhanced on the phone. The dialog's **In-game aim settings** button repeats this.

**Cool 30 profile** (test menu): the Play profile plus 960x540 rendered and upscaled to 1280x720 by Gamescope's FSR (44 % fewer pixels), the screen at 60 Hz and 40 % brightness, and the new **heat step**: at heat level 2 it dims to 30 % and holds 60 Hz without restarting; the cap stays 30. In the game set Resolution 960x540 and leave the game's own upscaling off. The trace shows `F7 aim` and `F7 heat step`. Unbuilt on the phone until the owner installs it.

**The blue pop-up (patch 0030):** everything you must set inside GTA V now comes in a blue pop-up with white text: each step gives the path (Pause › Settings › Graphics › Resolution), what to set, and why. It opens by itself after **Cool 30 profile** and the 960x540 test, and from **In-game settings to try…** and **Controller feel…** › **In-game aim settings**. The labels are from guides to GTA V on PC, not yet checked in Enhanced on the phone; each pop-up says where else to look.

**Over the game (patch 0031):** the same blue guide now hovers at the top right of the running game. It takes no focus, so the pad keeps driving GTA V's menus while you read. **Close it:** tap it, or click both sticks in together (L3 + R3). **It ticks and closes by itself** for what GTA V writes to its `settings.xml` (Resolution, VSync, Texture Quality, Grass Quality, MSAA): a tick appears within 2 s of applying a setting, and when every readable step is set it closes after 3 s. Upscaling, sliders and the aim settings cannot be read back, so the aim guide closes only by hand. It arms itself after **Cool 30 profile** and the 960x540 test; any guide's **Show over the game** button arms it for the next Play. Trace lines: `F7 guide`. The key names are GTA V Legacy's; whether Enhanced writes the same file is unchecked. Unrun on the phone.

**Three more levers (patch 0032), all untested ideas reasoned from the chain:**

| Lever | Where | What it does |
|---|---|---|
| Screen at 30 Hz | More tests | only with the 30 cap: one refresh per frame, half the display work. A late frame then shows as 15 fps; the perf lines' slow count judges it |
| Early heat warning | test menu › **Early heat warning…** (Off, Early, Very early) | in the 18:00 run the GPU load rose from 66 to 79 % two minutes before the frame rate fell. When the load passes its first-3-minute level by 10 points (5 for Very early), or heat headroom reaches 0.80 (0.75), the screen goes to 30 Hz and dims, once; the cap stays 30. The Cool 30 profile turns Early on |
| Find my watt limit | More tests | every 5-minute summary now adds the heat trend (rising, level or falling) beside the watts; this test also shows it on screen. Arms can then be compared in 5 minutes, by watts and trend |

The game's resolution cannot change while it runs, so the warning can only cut display work; 960x540 is set before Play.

**Fix after the first Cool 30 run (patch 0035, 9 Dec 21:35):** Rockstar's launcher quit at once ("Unable to launch game") and the game's screen was 960x540 without the upscale to 1280x720. The upscale was lost by a bug in the app (fixed). The launcher most likely quit because its window opened on a 960x540 desktop [inferred, one run]. So **Cool 30** now keeps 1280x720 and uses the game's own **Upscaling: FSR, Balanced** instead; the blue guide shows it, also over the game. The 960x540 test stays in More tests, labelled. **With the 1687f41 APK** (before 0035): More tests › untick 960x540 › Apply, then in the game Resolution 1280x720 and FSR Balanced.

**Pad and early-warning fixes (patch 0036, after the 22:21 run):** if GTA V ignores the pad, **hold Select + Start for 2 s**: the app unplugs the pad and plugs it in again (the snackbar says "Controller reconnected"). The trace now says when the first button or stick move reached the game after each connect, and which Android controller was bound. The early warning's baseline now starts once the game holds 28 fps for a minute, so loading screens no longer trip it; the 5-minute summaries start there too. After a heat step the trace gives the rate the panel really took. Play open, not folded: the 22:21 run ran on the cover screen.

## Memory: free it, keep it free, see where it went: patch 0041 (10 Dec 2026)

**What it does.** The game's menu › **F7 tests** › **Memory…**. With no permission, every launch trace now gets an `F7 mem` line every 30 s (available RAM and swap, and how much RAM and swap the game's whole process tree holds) and, at start, how Android ended the app's last processes (low memory, a crash, you). With **Shizuku**, which lends the app the adb shell's rights once you allow it, the app can also:

- **Free memory now**: end every cached background process (`am kill-all`) and stop the apps you ticked (`am force-stop`); the trace gets `F7 mem free` with available RAM before and after.
- **Apps to stop…**: tick your own apps once. A stopped app sends no notifications until you open it again.
- **Free memory at every Play: ON**: the same at each game start, and again while playing whenever available RAM falls under 700 MB.
- **Keep the chosen apps from running in the background**: Android's own Restricted battery mode for the ticked apps, until you turn it off here.
- **Android's child-process limit**: read it, and turn it off (the same as Developer options › Disable child process restrictions).

**Why Shizuku:** since Android 14 no app may end another app's processes on its own; the shell may. Nothing is disabled or removed, and a restart of the phone undoes the sweeps.

**Setting up Shizuku (once; after each restart of the phone only step 3's Start):**
1. Install Shizuku (Play Store, or its GitHub releases).
2. Settings › Developer options › **Wireless debugging**: on (needs Wi-Fi).
3. Shizuku › **Start via Wireless debugging** › Pairing: type the code from the notification, then **Start**.
4. The F7 app: game menu › F7 tests › Memory… › **Give this app Shizuku's permission** › Allow all the time.

**Untested on the phone.** How much a sweep frees is unknown; the first `F7 mem free` line will say. For the Xbox Series runtimes this is only the Android side of memory: `kit/xbox-series/MEMORY.md` has the rest, and a start gate comes before it.

## The 23:29 run, and patch 0040 (9 Dec 2026)

**The pad worked** from 3 s after release to the end, 23 minutes, with the early connect. **30 fps held in every 30 s window from minute 1.5 to minute 8.5**, then slipped as the phone reached heat level 3 at 11.5 min; from minute 17 it ran 10–18 fps. The GPU was already at 64–93 % at a steady 30, so the margin is gone: the next lever is **the game's own Upscaling: FSR, Balanced** (Pause › Settings › Graphics), if it was not on in this run.

**Patch 0040 fixes three of the app's own tools:** the pad monitor now counts events on the path Player 1 really uses (it read 0 while the pad worked); the early heat warning waits for heat headroom 0.93 for a minute instead of reacting to the jump in GPU load from menus to play; and the heat step no longer claims 30 Hz, which Gamescope's own 60 Hz mode overrides: it dims only.

## The pad from the game's first second: patch 0038 (9 Dec 2026)

**Reasoning [inferred]:** a pad that arrived while GTA V was loading was ignored twice (60 s and 90 s after the game process started) and worked once at 90 s; a pad switched on in story mode worked. A game reliably finds a pad that is already there when it sets up its input, and can miss a plug-in message that comes while it loads. The launcher's trouble with a pad was at the launcher's own start, which is over once `GTA5_Enhanced.exe` exists.

**So:** the pad now reaches the game **2 s after the game process starts** (before, 90 s), with no automatic unplug later. If Rockstar's launcher quits again with this, tick More tests › **Pad reaches the game 90 s after it starts** for the old timing. Select + Start (2 s) still re-plugs by hand.

**Two GameNative paths mended:** when the hold is released, a pad that connected meanwhile and has no player number yet now gets one first (before, Player 1 could come up empty until a button was pressed; in the 22:21 run the re-plug at 306 s never connected again). And an event from a pad with no player number, which GameNative drops while Player 1 is reserved for a Steam Controller, now gets the pad a number (trace: `had no player slot ... assigned`). The second path needs a Steam Controller, so it was most likely not the DualSense's fault [inferred]. Untested on the phone.

**What the chain, the pool and the web add (patch 0039):** the chain has no line on controllers yet (everything is in the chain inbox), and the pool shows no upstream pad fix after `c1dc119`. The web shows one fault that fits a renamed build like ours: GameNative's pad bridge once looked for its shared memory under `app.gamenative` whatever the package (GameNative PRs #1810, #1818, #2122), leaving "notifyStateChanged missing shm" in Android's log and no input in any game. Patch 0020 already points the F7 app at its own folder, and the pad has worked, so it is most likely not the cause [inferred]; the 30 s `F7 input` line and **Controller check…** now read that log and say how many player slots are mapped and how many such errors there were. GTA V threads on Linux also report pads lost at random with Steam Input and one player's fix of having the pad there before launch [report], which fits 0038's early connect.

## Seeing the controller: patch 0037 (9 Dec 2026)

Every stage a button press or stick move passes through is now visible, so a pad that "does nothing" can be placed exactly.

| Where | What it shows |
|---|---|
| Trace, at start and on any change | `F7 input: pads at start` / `pad added` / `changed` / `removed`: each controller's name, vendor:product, controller number, external or built-in |
| Trace, every 30 s | `F7 input:` how many key and motion events Android delivered; which path GameNative sent them (a player slot, Player 1's fall-through, **DROPPED: player 1 reserved**, not handled); how many changes reached the game's shared memory and how many were held back; the UDP path to winhandler.exe; the right stick's largest move, its mean raw against sent value, how many moves came out as zero (a dead zone swallowing them), and the share of time aiming |
| Trace, at once | `player 1 connected flag = true/false`: what Wine's pad driver sees; `F7 pad: first input after connect`; `re-plugged by Select + Start` |
| On screen (More tests › **Live pad panel**) | bottom left, live: held back or connected, the route, the right stick raw → after GameNative's tuning → sent, left stick, triggers, buttons the game gets, recent key presses, the aim preset |
| Guest output (More tests › **Wine's pad logs**) | Wine's xinput, hid, winebus and dinput warnings, even with quiet logs |
| Test menu › **Controller check…** | what Android sees now, the aim preset, the hold time, which of the two above are on |

**For the next run:** More tests › tick **Live pad panel** and **Wine's pad logs** › Apply. Play open. If the pad does nothing in the game, look at the panel: "HELD BACK" means the app has not released it yet; "connected" with buttons changing means the app delivers it and the fault is on Wine's or GTA's side; nothing changing means Android or GameNative's routing lost it. Then hold Select + Start 2 s and send the trace.

## Every heat and 30 fps lever in the switcher, and a log to judge them: patch 0028 (9 Dec 2026)

**The log:** every game now writes an `F7 perf` line to `launch-trace.txt` every 30 s (fps, worst frame time, CPU and GPU load, temperatures, thermal status, battery and watts) and an `F7 perf 5min` summary (median and lowest fps, how many 30-second stretches fell under 29, average watts). Send the trace after a test; no screenshots needed.

**One tap:** test menu › **Play profile** (Banners-AIO if installed, LRZ on, quiet logs, cap 30, bare phone) or **Diagnose profile** (the same with logs on).

**New in More tests** (one per cool session, 10 minutes, same stretch):

| Test | Why it may help | Evidence |
|---|---|---|
| Render 960x540, upscaled by Gamescope's FSR | 44 % fewer pixels for the GPU | chain L5.4; Steam Deck players [other] |
| Screen at 60 Hz | a 30 fps game gains nothing from 120 Hz | chain S5.3 |
| Screen at 40 % brightness | the 8-inch panel is a big share of the draw | Fold 7 reviews [report] |
| Off the prime cores | the hottest cores rest; six fast cores remain | chain run K |
| VKD3D-Proton 3.2 | newer DirectX 12 layer | compatibility, not heat |

**New cooling method:** plugged in with Samsung's Pause USB PD (bypass charging): only if Samsung classes the F7 app as a game (chain D5.53). **In-game settings to try:** FSR Balanced, Texture Normal, then shadows, grass, reflections, one per session. Untested on the phone.

## Saves you can go back to: patch 0027 (9 Dec 2026)

Test menu › **Saves…** › **Snapshot the saves now** copies GTA V's own save folder; later, **Restore** puts a snapshot back (your current saves are kept first as a "before-restore" snapshot). Then in the game: Load Game, newest save. So once you reach a save point past the opening mission, snapshot it, and every test can start there. **What it cannot do:** save in the middle of a mission. GTA V only writes a save at its save points and autosaves, so a snapshot holds the last save the game wrote. Use it with the game closed. Untested on the phone.

## The display busy at start, and the pad plugged in again: patch 0026 (9 Dec 2026)

Two Plays in a row found the display from the last session still busy (`gamescope DRM daemon start: rc=-16` in the trace) and showed nothing. That is what made the Banners-AIO run void, not the driver. Patch 0026 restarts the stale display by itself (`gamescope DRM daemon restart` in the trace). Until then: swipe the F7 app away in Recent apps before every Play.

The pad, released one minute after the game started, reached Wine but not GTA V, which kept keyboard keys; switched on in story mode, it worked. Now it connects 90 s after the game starts and is plugged in again 150 s later ("Controller reconnected"). If GTA still shows keyboard keys, switch the pad off and on once in story mode. Sound: in the 16:22 run the game sent two streams to the audio server and its output was running, so the beep test is next if you heard nothing. Untested on the phone.

## A sound check: patch 0025 (9 Dec 2026)

**What it does:** 20 s and 90 s into every game, the F7 app checks its audio server: is it running, does its speaker output exist and play, is the game connected and sending sound. It writes an `F7 sound` line to `launch-trace.txt` and says on screen what it found.

**What it fixes by itself:** two faults it can see.
- The speaker output is missing: it adds it back.
- The speaker output was left paused while the game plays: it resumes it.

**What you can do:** in GTA V's test menu › **Sound…**:
- **Beep at next Play:** 20 s after Play you should hear a one-second tone.
  - **You hear it:** the server and speaker work, and the fault is on the game's side.
  - **You don't:** the fault is the server.
- **Route:** PulseAudio (the default), ALSA or GNAudio. Try ALSA or GNAudio if the check shows a working server but no sound from the game.

Untested on the phone: after one Play, send `launch-trace.txt`.

## Every GTA V test in one menu: patch 0024 (9 Dec 2026)

The game's menu › **Try a GTA V set-up** now opens one list: **Set-up (A–F)…**, **Frame cap…**, **Driver…**, **Cooling method…**, **More tests…** and **Back to baseline**. Its title shows what the next Play will test.

- **Cooling method:** Bare phone (the baseline), Magnetic cooler on the wall plug (turn it on when you press Play, never before), Desk fan, or Charging (only once, to measure what the cable costs). Each sets the cap to 30 and shows its checklist. In the game, keep Quick Menu › Power Control's Power Control and Automatic FPS reduction off.
- **More tests** (one per cool session): quiet logs (the last run wrote 186,000 log lines in 8 minutes), render size 960x540 (set the game's resolution to match), VKD3D 2.14.1, FEX Performance (risky: back off at the first crash), LRZ on (Banners-AIO only) and FEX code-map recording off. Changing two at once is allowed, with a warning that the run cannot then say which helped.
- **Back to baseline:** V30, cap 30, bare phone, every test off.

Every Play's trace now names the set-up, driver, cap, cooling and tests, with the battery's level, temperature and plug state, and warns on a plugged-in or low-battery start. Untested on the phone.

## The driver tests in one tap: patch 0023 (9 Dec 2026)

The game's menu › Try a GTA V set-up › **Driver…** switches GTA V's graphics driver to one arm of the driver tests: **V30** (the default, the one that reached story mode), **V30 with 64-wide waves**, **V38**, any other Turnip you imported (the **Banners-AIO** of 24 Nov or later is the comparison arm: get its zip from The412Banner/Banners-Turnip's releases and import it in Settings › Emulation › Driver Manager › Import ZIP from device), and **System** for Legacy only. Each Turnip arm keeps `nolrz` on, so the comparison is fair. **How to test:** one driver per cool start, frame cap 30, the same stretch of the game for 10 minutes or more; note the overlay's fps, power and temperatures, and send `launch-trace.txt`. Go back to V30 if a driver crashes or draws wrongly. Nothing yet shows that any of them runs cooler or steadier here: that is what the test finds out. Untested on the phone.

## The controller waits for the game, and the frame cap in the set-up menu: patches 0021 and 0022 (9 Dec 2026)

**What happened:** with the pad on at Play, Rockstar's launcher quit twice ("Unable to launch game"); with it off the game started, and the pad switched on in story mode worked: the first time a controller drove GTA V on this phone. **Patch 0021** does this by itself for GTA V: the pad stays held back until the game's own program (`GTA5*.exe`) has run for a minute, then a note says "Controller connected to the game". Leave the pad on; nothing to do by hand. If the launcher still quits, turn the pad off for that Play and send the trace (its `F7 pad hold` lines). **Patch 0022:** the game's menu › Try a GTA V set-up › **Frame cap…**: 30 fps for play, 40 as an experiment, Off only for a short reading. Uncapped, the pause menu drew 110 fps at 9.3 W; the cap removes that work, and is the one setting in the app known to cut heat. It cannot lift a frame rate that heat holds under 30. Both untested on the phone.

## A controller reaches the game: patch 0020 (9 Dec 2026)

The owner's DualSense showed in the quick menu's P1 slot but did nothing in GTA V (same on set-up D). The run's log showed the Wine-side helper (libevshim) running with no virtual pad ever made. The helper also runs in the app itself, where it wakes the Wine side when the pad changes; there it had no folder set and fell back to the official app's, which the F7 app cannot open. Patch 0020 gives the app's copy the F7 folder at start-up. Untested on the phone: after installing, press a button in the game and look for keyboard prompts turning into Xbox ones.

## PlayStation button labels for every game: patch 0019 (9 Dec 2026)

In the F7 app the on-screen controller shows PlayStation's Cross, Circle, Square and Triangle where it showed A, B, X and Y (A is Cross, B Circle, X Square, Y Triangle), in every game's container, new and existing. Only the picture changes: each button sends what it sent before, and the game still sees an Xbox controller, so its own button prompts are its choice. GameNative has no way to show Windows games a PlayStation pad, and turning XInput off would break the many games that read only XInput, so that is left alone. Turn it off per game: Edit container › Controller › **PlayStation button labels (F7)**. A button you gave your own label keeps it. Untested on the phone.

## The G run: the path shim is what lets Gamescope start (9 Dec 2026), and patch 0018

Set-up G (C without the shim, thermal status 0): Gamescope started its display and Vulkan side, then its Xwayland failed (`XKB: Failed to compile keymap`, `Failed to activate virtual core keyboard`, not ready within 15 s, `Failed to initialize wlserver`), and the run ended after 15 s with status 1, before Wine started. The same set-up with the shim got to gameplay. So the shim, our open version of the path job of GameNative's closed `libredirect.so`, is what lets the Gamescope payload (which names the official package's folders) run in the F7 app [inferred from one controlled pair: only the shim differed]. It also fits the black screen of the 8 Dec probe on Gamescope. Patch 0018: the shim is on for every container (off only with the extra `f7Redirect=false`), set-up G is removed, and new GTA V containers start as set-up C (Gamescope, Bionic Steam). **If your container is still on G, pick set-up C again.**

## The second F7 run of Enhanced (set-up C, 9 Dec 2026), and patch 0017

**Progress:** on Gamescope with Wine 7014 and Bionic Steam, Gamescope's display daemon, Wine and `PlayGTAV.exe` all started in the F7 app, and Rockstar's launcher service started. The earlier black-screen failure (chain-inbox OD4) did not recur. **Then:** Wine's Steam bridge logged `unable to load native steamclient library` (assertion in `lsteamclient/steamclient_main.c`), and `PlayGTAV.exe` showed "Unable to launch game, please try reinstalling the game". The trace did not say why the Linux-side Steam client was missing or unloadable. Patch 0017 logs it next time (`F7 trace › bionic steam`: the size of `libsteamclient.so`, whether the prefix's `linux64/steamclient.so` exists, the result of `SteamBootstrap.start`), and adds **set-up G** (C without the path-rewrite shim) to rule the shim out. Also send `Download/F7/gamenative-f7-logcat.txt` after a run: it holds the bootstrap's own lines.

## The first F7 run of Enhanced, and patch 0016 (9 Dec 2026)

On Wine 13, X11 and Valve's client, Valve's 32-bit Steam client crashed in a way Wine could not handle and hung for 4 minutes; GTA V never started (chain-inbox GX21). Next try: **Try a GTA V set-up › C** (Bionic Steam, no Valve Windows client). Patch 0016 mends Exec Arguments typed as `- nobattleye` and fixes the shim's prefixes, which the build workflow had rewritten to the F7 app's own folder.

## One tap between set-ups: patch 0014 (9 Dec 2026)

In the F7 app, open GTA V Enhanced (or Legacy) in the library, then the game's menu: the first entry under quick actions is **Try a GTA V set-up**. Pick one and tap **Apply**; the title shows the set-up in use ("now: B"). Every set-up keeps Turnip Gen8 V30, VKD3D Feature Level 12_0, the FPS cap and all other settings, and never touches the game's files.

| Set-up | Wine | Display server | Steam route |
|---|---|---|---|
| **A** (try first) | 7014 | Gamescope (the probe passed on it, 2 Dec, official app) | Valve's client (Normal) |
| B | 7014 | X11 (Wine started there in the F7 app) | Valve's client |
| C | 7014 | Gamescope | Bionic Steam (no Windows Steam client, so no redistributables download) |
| D | 7014 | X11 | Bionic Steam |
| E | GameNative's own | Gamescope | Valve's client |
| F | GameNative's own | X11 | Valve's client |

One set-up per try, from a cool start; after a failed try send `Download/F7/launch-trace.txt` (it names the set-up). **How to choose** in the dialog repeats this. Untested on the phone.

## GTA V start fixes at every launch: patch 0012 (9 Dec 2026)

In the F7 app, each time GTA V Enhanced or Legacy starts (through GameNative's own per-game fix list, `gamefixes/F7_GtaV.kt`):

- **The launcher's window and the game's graphics no longer fight over one setting.** On 1 Dec the launcher opened only with a container-wide `WINEDLLOVERRIDES` (Wine's own Direct3D), which would take DXVK and VKD3D-Proton from the game. Now `Launcher.exe` alone gets Wine's Direct3D, by an `AppDefaults` registry key (GameNative does the same for `SocialClubHelper.exe`), on any Wine build; the container-wide line is removed whenever it names dxgi or a d3d library. Wine 7014's own patch 0010 does the same from inside Wine, so there are two layers.
- **Exec Arguments set themselves**, unless you typed your own: `-nobattleye`, and once the launcher's files are in the container, `-forceLauncherPath "C:\Program Files\Rockstar Games\Launcher\Launcher.exe" -skipInstallers -nobattleye`, the form that started the launcher on 1 Dec. With *Steam Type* Normal they reach the game as Steam's launch options.
- **A pre-start line** in `Download/F7/launch-trace.txt` ("F7 GTA V pre-start"): Wine build, Steam route, display server, thermal status, whether the launcher is installed. A notice appears if the phone is warm (status 2 or more), the Wine build is not 7014, the DX Wrapper is not VKD3D for Enhanced, *Steam Type* is Headless, or child process restrictions read as still on.

**Patch 0013: GameNative's known config wins.** When GameNative's server gives a new GTA V container a known config for this GPU (the route behind the Fold7's "Works" rating on gamenative.app: 77 of 126 sessions playable, median 58 fps), the F7 defaults keep its Wine, driver, DX wrapper, display server and FEX settings and add only Valve's client (Normal), the logs, the FPS cap and `-nobattleye`. Whether the server answers the F7 app (it checks the app's signature and attestation) is untested.

**Expect two presses of Play the first time.** The first installs Rockstar's launcher (sign in there yourself); the second starts the game with the launcher already in place. Untested on the phone.

## Downloads in the background: patch 0006

**The problem.** A download in GameNative slows to a crawl once the screen turns off or another app is in front, on Wi-Fi and on mobile data. GameNative downloads in a foreground service but never holds a wake lock: it does not even declare the `WAKE_LOCK` permission, although a comment in its `GameDownloadService.kt` says the queue holds one. With the screen off the CPU sleeps between network packets, and the download's work (fetching, unpacking, decrypting, checking and writing the files) stops with it. Upstream GameNative still has no wake lock (checked on 3 Dec 2026).

**The fix (`0006` Keep the CPU awake while a download transfers).** A new `DownloadKeepAwake` holds a *partial* wake lock: the CPU keeps running, the screen still turns off. It starts the moment any store (Steam, Epic, GOG, Amazon and the rest) reports a download starting, and ends when no download is transferring. Paused and queued downloads do not count. It can't keep the phone awake for nothing:
- it checks every 30 s, so if a store forgets to report a stop it costs 30 s at most;
- each hold runs out by itself after 10 minutes unless a check renews it;
- a download that hasn't moved (bytes, progress and status unchanged) for 20 minutes lets the CPU sleep, and it holds again as soon as the download moves.

Its five tests (`DownloadKeepAwakeTest`, Robolectric) run in the build workflow and passed, with the app compiled with patches 0001–0004 and 0006 on `c1dc119` (workflow run 47123082171, 3 Dec 2026, no APK built). It has **not** been run on the phone yet. The patch applies after 0001–0004, with or without 0005.

**Also set on the phone, for full speed on mobile data.** The patch can't change these:
- GameNative F7 › **Settings › Interface › Downloads & Storage › Download only over Wi-Fi/LAN**: off. It starts **on**, and while it is on a download pauses as soon as Wi-Fi drops.
- Android **Settings › Apps › GameNative F7 › Mobile data › Allow background data usage**: on.
- Android **Settings › Apps › GameNative F7 › Battery**: **Unrestricted**, so Samsung's battery manager doesn't put the app to sleep.

**What it does not change.** With the screen on and another app in front, Android usually gives a background app's threads less CPU than the app in front, and an app can't change that without root. If a download still runs slower in the background with the screen on, that is the reason, and the first thing to measure is whether the download is limited by the network or by the CPU.

**Worth knowing for a long download.** On Android 15 and later, an app targeting Android 15 or newer (this build targets 16) gets about 6 hours a day for "data sync" foreground services. GameNative's Steam service is one, runs whenever you are signed in, and has no handler for the timeout. A download over mobile data long enough to reach the limit (GTA V Enhanced is about 105 GB) may stop there. It has not been seen on the phone, and the patch does not change it.

**Upstreaming.** `0006` is a general fix and a pull-request candidate once it has run on a device.

**Patch 0015 (9 Dec 2026): the other two brakes.** The wake lock alone is not enough on Android 15 and 16:
- **Battery optimisation.** Left on *Optimized*, the app is throttled and suspended in the background (One UI's battery manager too). When a download starts and the app is not exempt, a notification, once per run, opens Android's own **Allow** dialog. By hand: Settings › Apps › GameNative F7 › Battery › **Unrestricted**.
- **Android's 6-hour limit.** An app targeting Android 15 or later may run a data-sync service 6 hours in the background per 24 hours. GameNative already leaves the foreground at that point (no crash), after which Android may slow or stop the download without a sign. Now a notification says so, and that opening the app resets the limit. A 105 GB download at 5 MB/s takes about 6 hours, so this can matter.

Not fixable by an app: Wi-Fi power saving with the screen off (Android 14 and later ignore the high-performance Wi-Fi lock). Untested on the phone.

## Select + Start reconnects the pad in every game, version 1.4.29: patch 0114 (19 Dec 2026)

The owner (19 Dec): the pad gives no button input on the first start after a change, and works on the second. `F7PadHold` kept its handler only for a game whose pad it held (GTA V, or More tests › padLate), so on GTA VI (a custom game) holding **Select + Start** did nothing: `replugNow` found no handler and returned. The 00:48 run's `display-input.log` shows the app side working in that first start (14 key and 821 motion events routed to player 1, 15 shared-memory changes, no `missing shm` errors), so the break is between the shared memory and the game, and a reconnect is the cheapest known cure (it is what worked in GTA V's story mode, GX44).

- The handler is now kept for every game, so Select + Start (held 1.5 s) disconnects the pad for 1.5 s and connects it again in all of them; with no session the trace says so (`F7 pad`).
- For any game but GTA V, a note shows once 45 s after Play: "If the game ignores the controller, hold Select + Start for 2 s."
- No automatic reconnect: one during play could pause a game that watches for the pad leaving.

Not run on the phone. Cause not proven: the first start after a runner or driver change is also a cold start that can freeze for minutes while the game builds its programs, and a title that is not polling input would ignore buttons for that reason alone. If the reconnect brings the pad back in a first start, the pad was missed; if it does not, the game was not reading.

**Built (19 Dec, run 134):** APK `GameNative-F7-c961202-app-modern-release.apk` on `refs/builds/gamenative-f7` (two parts), 169,884,775 bytes, SHA-256 `9137c20a54a0f8a1cb21decc0ad63b149fcebc4c99d18ab735c054c34731e2d6`, matching the build's `SHA256SUMS`. Checked: the manifest names `app.gamenative.f7` and 1.4.29; the code holds `F7PadHint`, the note's text and the no-session trace; the APK carries a v2 signing block. Handed to the owner, to install over 1.4.28, never after an uninstall (which deletes the containers). Not run on the phone.
