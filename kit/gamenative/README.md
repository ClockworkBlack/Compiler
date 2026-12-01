# GameNative patches (F7 build)

Three patches against GameNative master `c1dc119` (30 Nov 2026), made with `git format-patch`. As changes to GameNative they are GPL-3.0, like GameNative.

| Patch | What it changes | Why |
|---|---|---|
| `0001` Power control: pace adaptive caps on refresh divisors and step down on heat | The adaptive FPS cap's rungs under the user's cap become the whole divisors of the display's refresh rate (120 Hz: 60, 40, 30, 24, 20) instead of 3/4 and 1/2 of the cap (60 → 45 → 30). When the platform's thermal headroom forecast stays at or above 0.85 for 20 cycles, the cap drops one rung before the system throttles; a second heat step waits 120 cycles; no upward probe for 300 cycles or while headroom is at or above 0.75. Logs each ladder (`cap:ladder user=40 refresh=120Hz rungs=[40,30,24,20]`) and the headroom with every change, in logcat (`PowerTuner`) and the session's fpscap JSONL | 45 fps holds frames for alternately two and three refreshes at 120 Hz. The cap reacted only to missed frames, never to heat |
| `0002` Declare Samsung's Performance SDK library | Adds `<uses-native-library android:name="libperfsdk.performance.samsung.so" android:required="false"/>` | A GameNative fork found that without it `SPerf.initialize` fails on a Galaxy S24 and power control silently uses the no-op driver (niceandeevee/GameNative PR #25) |
| `0003` Turn FEX code data upload off by default | `Upload FEX code data` starts off | It uploads FEX code maps and, once per build, pages of the game's own executable code and a list of its program files |
| `0004` Show the Steam CD key for an owned game | New **Show CD key** option in a Steam game's menu | Sends the desktop client's CD key request (`ClientGetLegacyGameKey`) and copies the key, for games such as GTA V that use it as their Rockstar activation code. Untested against the live JavaSteam build until the workflow compiles it |

The thresholds in `0001` are starting values. Tune them from bench logs: `f7 ladder simulate <run>` replays a run through the same logic (`f7kit/ladder.py` is a line-for-line twin with the same test cases).

## How they were checked

- They apply cleanly to `c1dc119` with `git am`.
- `AdaptiveFpsCap.kt` and the new `AdaptiveFpsCapLadderTest.kt` were compiled with Kotlin 2.0.21 and all 13 tests pass.
- `AdaptiveFpsCapController.kt` was compiled against small stand-ins for Timber and PowerManager and run: with headroom 0.9 at a 40 cap it logs the ladder, steps to 30 after 20 cycles and logs `headroom=0.900`.
- The full Android build was **not** run here. The *GameNative F7 build* workflow runs GameNative's own unit test task for the new test and builds the APK.

## Build

GitHub → Actions → **GameNative F7 build** → Run workflow. The APK is in the run's artifacts with a SHA256SUMS file; build logs and test reports are kept even when a step fails.

To keep the same signing key between builds (so a new build installs as an update), make a debug keystore once and save it as the repository secret `F7_DEBUG_KEYSTORE_B64`:

```sh
keytool -genkeypair -keystore f7-debug.keystore -storepass android -alias androiddebugkey -keypass android \
  -keyalg RSA -keysize 2048 -validity 10000 -dname "CN=Android Debug,O=Android,C=US"
base64 -w0 f7-debug.keystore   # paste the output into the secret
```

## Before installing

The F7 build uses the same package name as GameNative (`app.gamenative`) and a different signature, so Android will not install it over the official app. Installing it means uninstalling the official app first, which deletes its containers and downloads. Two ways to go:

- **Stay on official GameNative** and use the kit's settings: Adaptive FPS cap on with the limiter at **40** (the official ladder is then 40, 30, 20, all even at 120 Hz), and *Upload FEX code data* off. You lose only the heat step and the extra rungs.
- **Switch to the F7 build** when you want the heat step: export what you need, uninstall, install the F7 APK, set the games up again.

On the phone, check the patches work with:

```sh
adb logcat -s PowerTuner SamsungPerformanceDriver PowerManager
```

Look for `cap:ladder ... rungs=[40,30,24,20]`, `Samsung Performance SDK initialized successfully`, and `thermal:headroom` lines when the phone heats up.

## Upstreaming

`0001` and `0002` are general fixes and good pull-request candidates for GameNative. `0003` changes a product default, so it stays in this fork. `0004` is also a pull-request candidate once it is confirmed on a device.
