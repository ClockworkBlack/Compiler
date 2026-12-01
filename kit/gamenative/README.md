# GameNative patches (F7 build)

Four patches against GameNative master `c1dc119` (30 Nov 2026), made with `git format-patch`. As changes to GameNative they are GPL-3.0, like GameNative.

| Patch | What it changes | Why |
|---|---|---|
| `0001` Power control: pace adaptive caps on refresh divisors and step down on heat | The adaptive FPS cap's rungs under the user's cap become the whole divisors of the display's refresh rate (120 Hz: 60, 40, 30, 24, 20) instead of 3/4 and 1/2 of the cap (60 → 45 → 30). When the platform's thermal headroom forecast stays at or above 0.85 for 20 cycles, the cap drops one rung before the system throttles; a second heat step waits 120 cycles; no upward probe for 300 cycles or while headroom is at or above 0.75. Logs each ladder (`cap:ladder user=40 refresh=120Hz rungs=[40,30,24,20]`) and the headroom with every change, in logcat (`PowerTuner`) and the session's fpscap JSONL | 45 fps holds frames for alternately two and three refreshes at 120 Hz. The cap reacted only to missed frames, never to heat |
| `0002` Declare Samsung's Performance SDK library | Adds `<uses-native-library android:name="libperfsdk.performance.samsung.so" android:required="false"/>` | A GameNative fork found that without it `SPerf.initialize` fails on a Galaxy S24 and power control silently uses the no-op driver (niceandeevee/GameNative PR #25) |
| `0003` Turn FEX code data upload off by default | `Upload FEX code data` starts off | It uploads FEX code maps and, once per build, pages of the game's own executable code and a list of its program files |
| `0004` Show the Steam CD key for an owned game | New **Show CD key** option in a Steam game's menu. It asks Steam for the key with JavaSteam's `SteamApps.getLegacyGameKey` (the request the desktop client sends for Manage > CD keys) and shows it in a dialog with **Copy**; for a Rockstar title the dialog says where the key is redeemed (Redeem Code in the Rockstar Games Launcher) and links to Rockstar's launcher page | GTA V Legacy on Steam is activated on a Rockstar account by redeeming that key once. The real Rockstar Games Launcher does it; GameNative's stand-in launcher has no such step, so a copy that was never activated stops at "Activation Required" (see below) |

The thresholds in `0001` are starting values. Tune them from bench logs: `f7 ladder simulate <run>` replays a run through the same logic (`f7kit/ladder.py` is a line-for-line twin with the same test cases).

## How they were checked

- They apply cleanly to `c1dc119` with `git am`.
- `AdaptiveFpsCap.kt` and the new `AdaptiveFpsCapLadderTest.kt` were compiled with Kotlin 2.0.21 and all 13 tests pass.
- `AdaptiveFpsCapController.kt` was compiled against small stand-ins for Timber and PowerManager and run: with headroom 0.9 at a 40 cap it logs the ladder, steps to 30 after 20 cycles and logs `headroom=0.900`.
- The full Android build was **not** run here. The *GameNative F7 build* workflow runs GameNative's own unit test task for the new test and builds the APK.
- The workflow's install job puts the official 1.4.1 release and then the F7 build on an Android 15 emulator: both install, side by side. Starting either app there says nothing: the emulator has no Vulkan device, and the official app and the F7 build both stop in the same GPU query (`vkGetPhysicalDeviceProperties`). So the F7 build's first screen is unverified off the phone.
- `0004`'s dialog code was compiled with Kotlin 2.0.21 against small stand-ins for the Android classes. Its Steam request is JavaSteam's own (`SteamApps.getLegacyGameKey`, a port of SteamKit's), read in the `gamenative-latest` branch that GameNative builds against. It has **not** been run on a device yet.

## Build

GitHub → Actions → **GameNative F7 build** → Run workflow. The APK is in the run's artifacts with a SHA256SUMS file; build logs and test reports are kept even when a step fails.

To keep the same signing key between builds (so a new build installs as an update), make a debug keystore once and save it as the repository secret `F7_DEBUG_KEYSTORE_B64`:

```sh
keytool -genkeypair -keystore f7-debug.keystore -storepass android -alias androiddebugkey -keypass android \
  -keyalg RSA -keysize 2048 -validity 10000 -dname "CN=Android Debug,O=Android,C=US"
base64 -w0 f7-debug.keystore   # paste the output into the secret
```

## Before installing

The workflow builds one of two APKs:

- **Side by side (the default).** The APK is its own app: package `app.gamenative.f7`, shown as **GameNative F7**. It installs next to the official GameNative and touches none of its games or settings. The workflow prints the package name and stops if it is not `app.gamenative.f7`, and its *Install next to the official app* job installs the official release and then the build on an Android emulator and fails unless both are there afterwards. Use it for tools such as **Show CD key**; it has its own storage, so a game played in it has to be downloaded or imported there.
- **Replacement (`side_by_side` off).** The APK is `app.gamenative` with a different signature, so Android will not install it over the official app. Installing it means uninstalling the official app first, which deletes its containers and downloads.

**One F7 build over another.** Without the `F7_DEBUG_KEYSTORE_B64` secret every build is signed with a new key, and Android refuses to install a build over an F7 build signed with another key; the installer may offer to uninstall the installed one instead. Such an offer is about the installed F7 build (`app.gamenative.f7`). The official app is a different package (`app.gamenative`), and an F7 APK cannot replace or remove it. The first F7 build was still called "GameNative", like the official app; builds since are called "GameNative F7". From a computer this removes an installed F7 build and nothing else:

```sh
adb shell pm list packages gamenative   # app.gamenative is the official app, app.gamenative.f7 is an F7 build
adb uninstall app.gamenative.f7
```

If an install is refused, run the **Inspect F7 APK** workflow with the build's run number: it prints the package name, provider names, permissions and signature that Android compares. From a computer, `adb install` prints Android's exact reason.

If you stay on official GameNative for playing, use the kit's settings: Adaptive FPS cap on with the limiter at **40** (the official ladder is then 40, 30, 20, all even at 120 Hz), and *Upload FEX code data* off. You lose only the heat step and the extra rungs.

On the phone, check the power-control patches work with:

```sh
adb logcat -s PowerTuner SamsungPerformanceDriver PowerManager
```

Look for `cap:ladder ... rungs=[40,30,24,20]`, `Samsung Performance SDK initialized successfully`, and `thermal:headroom` lines when the phone heats up.

## GTA V Legacy: "Activation Required"

**Symptom.** GTA V Legacy starts, shows *Activation Required. Please activate Grand Theft Auto V for <name>*, and closes after a minute or two. GameNative's Rockstar sign-in opens on every launch and its log shows `title validation -> 200`, then `GetCloudSaveManifest ... NotAllowed/TitleAccessToken`.

**Cause.** A Steam copy of GTA V Legacy is activated on a Rockstar account by redeeming the copy's Steam CD key, which is its Rockstar Activation Code (Steam's app data for 271590 has `showcdkeyinmenu`; Rockstar Support describes finding it under Manage > CD keys). On Windows the Rockstar Games Launcher redeems it. GameNative replaces that launcher with its own stand-in, which signs in, links Steam and asks Rockstar to mirror the Steam ownership onto the account (the `title validation` line), but has no step that redeems a key. Where Rockstar does not grant the title from that mirror, as with a November 2026 purchase of GTA V Enhanced that includes Legacy, the title stays unactivated however often the game is started. Waiting changes nothing, and nothing is wrong with the purchase or the account. The same message is reported on Windows for the same kind of purchase; redeeming the Steam key in the launcher fixed it there.

**Fix.** Redeem the key once with **Redeem Code** in the Rockstar Games Launcher.

1. **Read the key.** Either of:
   - the side-by-side F7 build: sign in to Steam in it, open GTA V Legacy, and choose **Show CD key** in the game's menu;
   - `kit/tools/steam-cdkey` in a computer's terminal (Node.js; the sign-in is a QR code approved in the Steam mobile app).
2. **Redeem it in the launcher.** Sign in with the Rockstar account that is linked to the Steam account, select your picture at the top right, **Redeem Code**, enter the key, **Check**, tick the box under the list, **Redeem**. A code is redeemed once and stays on that Rockstar account. Steam is not needed for this step.
3. **Start GTA V Legacy in the official GameNative.** Its sign-in window opens once more and the game then starts.

The launcher is a Windows program, so step 2 needs somewhere to run it:

| Where | How | What is known |
|---|---|---|
| A Windows PC, any, for five minutes | Install the launcher from [Rockstar's page](https://socialclub.rockstargames.com/rockstar-games-launcher) | The route the November 2026 report used |
| The phone, inside GameNative | Download [the installer](https://gamedownloads.rockstargames.com/public/installer/Rockstar-Games-Launcher.exe) (the file behind *Download for Windows*), put it alone in a new folder, then in GameNative's library choose **Add custom game** and select that folder. **Play** runs the installer in a container of its own. GameNative's in-session menu has the keyboard | **Not tested here.** On some macOS Wine builds this launcher's installer has been seen waiting forever at *Preparing to Install* (it waits for its own service), and the launcher shows *failed to initialize* where it gets no Direct3D 10.1 device. If either happens, stop and use another row; the custom game can be deleted |
| A Linux PC with Wine | [Lutris](https://lutris.net/games/rockstar-games-launcher/) has an installer for the launcher | A September 2026 Proton issue reports the launcher signing in every time under plain Wine through Lutris. A Chromebook's Linux counts only with an Intel or AMD processor (`uname -m` prints `x86_64`) and is untested |
| A rented Windows desktop in the cloud | A full Windows desktop (Shadow PC by the month and AirGPU by the hour are two) is a Windows PC for this purpose | Not tried here |

The same installer is also in the game's own folder (`...\Grand Theft Auto V\Redistributables\Rockstar-Games-Launcher.exe`), and **Open container** in GTA V's menu opens a file manager that can start it without a download. That installs the launcher and its newer Social Club into GTA V's own container, where GameNative's stand-in and its Social Club patch run, so the separate custom game is the careful choice.

**Not Rockstar's website.** Rockstar also has an activation page (`socialclub.rockstargames.com/activate`, *Use Rockstar Code*). The November 2026 report says it answered "The code is invalid or has already been used" for the very key the launcher then accepted, so a refusal there says nothing about the key.

**"Already in use" in the launcher** with the key typed correctly means it was redeemed on another Rockstar account, usually one the Steam account was linked to earlier.

**Why the kit does not redeem the key itself.** Redeem Code is a request the launcher makes to Rockstar's entitlement service. Its names (`entitlements.asmx/PreviewVoucherConsume`, `ConsumeVoucher`) are in public lists of the launcher's service names, but what they expect is not documented anywhere public, and the kit does not guess at requests to an account service. GameNative's stand-in is the right place for that step: [`upstream-report-gta5-activation.md`](upstream-report-gta5-activation.md) is a report ready to file with GameNative.

Sources: [Steam discussion, 13 Nov 2026](https://steamcommunity.com/app/271590/discussions/0/571554545009975742); Rockstar Support: [finding the key on Steam](https://support.rockstargames.com/articles/69BKqBggeGWdkn2MJji34V/how-to-find-the-activation-key-of-a-rockstar-games-title-on-steam-to-verify-ownership), [redeeming in the launcher](https://support.rockstargames.com/articles/3WgLWoaEHwgWV70L3UJLhS/redeeming-rockstar-activation-codes-in-the-rockstar-games-launcher), [activation code issues](https://support.rockstargames.com/articles/262mRMCsyO5k2fPCqR3sQy/troubleshooting-activation-code-issues); the launcher under Wine: [Proton issue 10125](https://github.com/ValveSoftware/Proton/issues/10125), [Sikarugir issue 258](https://github.com/Sikarugir-App/Sikarugir/issues/258), [Lutris's installer script](https://lutris.net/games/install/30024/view); GameNative's `RockstarOAuthActivity.kt`, `RockstarLaunchSupport.kt` and `CustomGameScanner.kt` at `c1dc119`.

## Upstreaming

`0001` and `0002` are general fixes and good pull-request candidates for GameNative. `0003` changes a product default, so it stays in this fork. `0004` is also a pull-request candidate once it is confirmed on a device.
