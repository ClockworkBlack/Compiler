# GameNative patches (F7 build)

Four patches against GameNative master `c1dc119` (30 Nov 2026), made with `git format-patch`. As changes to GameNative they are GPL-3.0, like GameNative.

| Patch | What it changes | Why |
|---|---|---|
| `0001` Power control: pace adaptive caps on refresh divisors and step down on heat | The adaptive FPS cap's rungs under the user's cap become the whole divisors of the display's refresh rate (120 Hz: 60, 40, 30, 24, 20) instead of 3/4 and 1/2 of the cap (60 → 45 → 30). When the platform's thermal headroom forecast stays at or above 0.85 for 20 cycles, the cap drops one rung before the system throttles; a second heat step waits 120 cycles; no upward probe for 300 cycles or while headroom is at or above 0.75. Logs each ladder (`cap:ladder user=40 refresh=120Hz rungs=[40,30,24,20]`) and the headroom with every change, in logcat (`PowerTuner`) and the session's fpscap JSONL | 45 fps holds frames for alternately two and three refreshes at 120 Hz. The cap reacted only to missed frames, never to heat |
| `0002` Declare Samsung's Performance SDK library | Adds `<uses-native-library android:name="libperfsdk.performance.samsung.so" android:required="false"/>` | A GameNative fork found that without it `SPerf.initialize` fails on a Galaxy S24 and power control silently uses the no-op driver (niceandeevee/GameNative PR #25) |
| `0003` Turn FEX code data upload off by default | `Upload FEX code data` starts off | It uploads FEX code maps and, once per build, pages of the game's own executable code and a list of its program files |
| `0004` Show the Steam CD key for an owned game | New **Show CD key** option in a Steam game's menu. It asks Steam for the key with JavaSteam's `SteamApps.getLegacyGameKey` (the request the desktop client sends for Manage > CD keys) and shows it in a dialog with **Copy**; for a Rockstar title the dialog also opens Rockstar's activation page | GTA V Legacy on Steam is activated on a Rockstar account by redeeming that key once. The real Rockstar Games Launcher does it for you; GameNative's stand-in launcher has no such step, so a copy that was never activated stops at "Activation Required" (see below) |

The thresholds in `0001` are starting values. Tune them from bench logs: `f7 ladder simulate <run>` replays a run through the same logic (`f7kit/ladder.py` is a line-for-line twin with the same test cases).

## How they were checked

- They apply cleanly to `c1dc119` with `git am`.
- `AdaptiveFpsCap.kt` and the new `AdaptiveFpsCapLadderTest.kt` were compiled with Kotlin 2.0.21 and all 13 tests pass.
- `AdaptiveFpsCapController.kt` was compiled against small stand-ins for Timber and PowerManager and run: with headroom 0.9 at a 40 cap it logs the ladder, steps to 30 after 20 cycles and logs `headroom=0.900`.
- The full Android build was **not** run here. The *GameNative F7 build* workflow runs GameNative's own unit test task for the new test and builds the APK.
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

- **Side by side (the default).** The APK is its own app: package `app.gamenative.f7`, shown as **GameNative F7**. It installs next to the official GameNative and touches none of its games or settings. The workflow prints the package name and stops if it is not `app.gamenative.f7`. Use it for tools such as **Show CD key**; it has its own storage, so a game played in it has to be downloaded or imported there.
- **Replacement (`side_by_side` off).** The APK is `app.gamenative` with a different signature, so Android will not install it over the official app. Installing it means uninstalling the official app first, which deletes its containers and downloads.

If you stay on official GameNative for playing, use the kit's settings: Adaptive FPS cap on with the limiter at **40** (the official ladder is then 40, 30, 20, all even at 120 Hz), and *Upload FEX code data* off. You lose only the heat step and the extra rungs.

If an install is refused, run the **Inspect F7 APK** workflow with the build's run number: it prints the package name, provider names, permissions and signature that Android compares. From a computer, `adb install` prints Android's exact reason.

## GTA V Legacy: "Activation Required"

**Symptom.** GTA V Legacy starts, shows *Activation Required. Please activate Grand Theft Auto V for <name>*, and closes after a minute or two. GameNative's Rockstar sign-in opens on every launch and its log shows `title validation -> 200`, then `GetCloudSaveManifest ... NotAllowed/TitleAccessToken`.

**Cause.** A Steam copy of GTA V Legacy is activated on a Rockstar account by redeeming the copy's Steam CD key, which is its Rockstar Activation Code (Steam's app data for 271590 has `showcdkeyinmenu`; Rockstar Support describes finding it under Manage > CD keys). On Windows the Rockstar Games Launcher reads the key and redeems it, or asks for it. GameNative replaces that launcher with its own stand-in, which signs in, links Steam and asks Rockstar to validate the title, but has no step that redeems a key. So a copy that was never activated, such as a new purchase, cannot get past the message. The same message is reported on Windows by people who bought GTA V Enhanced on Steam in November 2026 and started the included Legacy; redeeming the Steam key fixed it there.

**Fix, on the phone.**

1. Install the side-by-side F7 build, sign in to Steam in it, open GTA V Legacy and choose **Show CD key** in the game's menu.
2. Tap **Rockstar page** (it copies the key and opens `https://socialclub.rockstargames.com/activate`), sign in with the Rockstar account that is linked to the Steam account, choose **Use Rockstar Code**, enter the key with its dashes and no spaces, then **Activate** and **Confirm**. A code can be redeemed once and stays on that Rockstar account.
3. Start GTA V Legacy in the official GameNative. Its sign-in window opens once more and the game then starts.

Without the app, `kit/tools/steam-cdkey` prints the same key from a computer's terminal (Node.js, sign-in by QR code from the Steam mobile app).

**If Rockstar's page refuses the key** ("invalid or already used"): check dashes and spaces first, since the launcher adds dashes itself and the page does not. One November 2026 report says the page refused a key that the launcher's **Redeem Code** then accepted; that needs the Rockstar Games Launcher on a Windows PC (Steam is not needed for that step). "Already in use" with correct dashes means the key was redeemed on another Rockstar account.

Sources: [Steam discussion, 13 Nov 2026](https://steamcommunity.com/app/271590/discussions/0/571554545009975742), Rockstar Support: [finding the key on Steam](https://support.rockstargames.com/articles/69BKqBggeGWdkn2MJji34V/how-to-find-the-activation-key-of-a-rockstar-games-title-on-steam-to-verify-ownership), [activation code issues](https://support.rockstargames.com/articles/1VShU6Wko2BC0LHcELkAAo/how-to-resolve-gtav-pc-rockstar-activation-code-issues), [keys and the activation page](https://support.rockstargames.com/articles/66RlfYhxMLEakLMQSFMbVh/pc-game-keys-and-exchanges), [redeeming in the launcher](https://support.rockstargames.com/articles/3WgLWoaEHwgWV70L3UJLhS/redeeming-rockstar-activation-codes-in-the-rockstar-games-launcher); GameNative's `RockstarOAuthActivity.kt` and `RockstarLaunchSupport.kt` at `c1dc119`.

On the phone, check the patches work with:

```sh
adb logcat -s PowerTuner SamsungPerformanceDriver PowerManager
```

Look for `cap:ladder ... rungs=[40,30,24,20]`, `Samsung Performance SDK initialized successfully`, and `thermal:headroom` lines when the phone heats up.

## Upstreaming

`0001` and `0002` are general fixes and good pull-request candidates for GameNative. `0003` changes a product default, so it stays in this fork. `0004` is also a pull-request candidate once it is confirmed on a device.
