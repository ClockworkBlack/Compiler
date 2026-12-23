# Taps a 1 to 3 fps game can see, and the performance HUD back on, version 1.4.33: patch 0118 (23 Dec 2026)

Written by the fps session for the driver session, which builds the GameNative F7 APKs: fold this into `README.md` beside patches 0114–0117 when taking the patch.

The owner (23 Dec): after a change, the on-screen pad's input is not accepted until the app is closed and opened again; and the performance HUD no longer shows.

- **Taps.** Patch 0059's tap rule (`F7Tap`) keeps each button change for 1.25 game frames + 10 ms, so a slow game that reads the pad once a frame still sees it.
  - **The old limits:** the hold topped out at 160 ms, made for GTA V at 12 to 19 fps, and fell to 60 ms under 1 fps. GTA VI's world runs at 1 to 3 fps.
  - **What the phone showed:** in the 22 Dec 22:59 UTC run's `display-input.log`, every tap in the world stayed 160 ms while frames were about 440 ms apart. A tap was seen only when a pad read happened to fall inside it [F7: the hold and the frame rate; inferred: that the game reads the pad once a frame]. Sticks are held, so they worked.
  - **Why "close and reopen" seemed to help:** on a first start after a runner, driver or settings change, the game also freezes for seconds while it builds its programs, and almost no tap gets through. A later start is warm.
  - **The new hold** follows the frame time up to 2 s:

    | Frame rate | Hold |
    |---|---|
    | 30 fps (menus) | 51 ms, as before |
    | 2.25 fps | 565 ms |
    | 1.2 fps | 1,051 ms |
    | a fresh reading of 0 fps (a freeze) | 2 s |
    | no fresh reading (none yet this session, or one over 10 s old) | 160 ms |

  - **Side effect:** a quick second tap inside the hold joins the first. `f7Test.tapPlain` still turns the rule off.
- **HUD.** It has one switch, for every game: Quick Menu (the ≡ button) › Performance HUD › Performance HUD, and one tap there hides it for good. 1.4.33 turns it on once, at its first start. Every session's trace gets an `F7 HUD` line saying whether it is on and where the switch is.
- **Not changed:** Select + Start (patch 0114) still reconnects the pad if a start ignores it.

**Checked here:**
- The patch applies on 0117's tree.
- `F7Tap.kt` and the new `F7TapHoldTest` were compiled with Kotlin 2.1.21 against stand-ins for `PowerManager`, `MetricsSnapshot` and `Container`. All 3 tests pass.
- An end-to-end check also passes: at 2.25 fps a 100 ms tap stays down 565 ms.

**Not done:** the APK is not built here, and the patch has not run on the phone.

**What would prove it:** in the first world minutes of the next run, buttons on the on-screen pad act. The 30 s `F7 input` lines read "each stays" at about 1.25 frame times (500–1,100 ms at 1–2.5 fps), not 160.

# Profileable from the shell: patch 0120 (23 Dec 2026; first numbered 0119, which the driver's own 0119 took)

One manifest line, `<profileable android:shell="true"/>`: simpleperf, run from `adb shell` on Android 10 or later, can then sample the app and the processes it starts. Those processes (Wine, FEX, the runner, the GPU driver) all run under the app's user. No root and no debuggable build are needed. Nothing changes at run time.

It is the way to see where the game's CPU time goes now that the busiest title thread spends 150–195 ms of CPU a frame. FEX's translated code has no symbols, but its share still separates from Wine, the runner, the driver and the kernel.

Checked here: the manifest still parses as XML. The patch is manifest-only, with no version change, and applies after the driver's 0119 (on c1dc119 + 0001–0119). Not built.
