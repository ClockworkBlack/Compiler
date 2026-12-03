# 03 · Launcher architecture and Android mechanics

> Part of the [design-patterns study](README.md) in [report 13](../README.md). Read its status box first: where this file and [STATE.md](../../STATE.md) disagree, STATE.md wins. The architecture decision (a thin shell over separately updated apps) is report 11's, recorded in STATE.md.

## Prior art

- **Hokkaido:** embedding "one APK" is the opposite of decision (1). Its *patterns* are still the right ones: an engine picker with Auto, shared driver/save/scale settings, a pinned upstream.
- **ES-DE on Android** launches through `es_find_rules.xml` (an `androidpackage` rule = `pkg/activity`) and `es_systems.xml` commands, with these placeholders:
  - `%EXTRA_<key>%=` for a string extra;
  - the typed variants `%EXTRAINTEGER_…%` and `%EXTRABOOL_…%`;
  - `%DATA%`, which allows "a single setData() API call per Intent";
  - `%ROMSAF%`, which "always starts with content://com.android.externalstorage.documents/";
  - `%ACTIVITY_CLEAR_TASK%` and `%ACTIVITY_CLEAR_TOP%`.
  - Overrides go in `ES-DE/custom_systems/` [doc].
  - **The f7 manifest should be able to export an ES-DE custom system.** That gives the owner a free fallback UI [inferred].
- **Other prior art:** Daijisho keeps a public "Start Arguments" wiki per player [doc]. Pegasus, Beacon, Lutris, Heroic, Bottles, umu-launcher/umu-database, Steam's compatibility-tool mapping, Deck Verified and EmuReady are prior art for the profile database, but were not re-read in this pass [lead].

## Android mechanics

- **Package visibility.** Explicit launches of named packages need `<queries><package android:name="app.gamenative"/>…</queries>` on API 30+ [doc, platform].
- **Background activity starts.** Starting an activity from a foreground UI (the shell's own activity) is allowed. Starting one from a service or broadcast is restricted [doc, platform]. So the shell launches only from its visible activity, or through `am start` over adb, which is exempt [inferred].
- **Long jobs.** Prepare in Banana Native already runs in the background and can be paused [doc]. Do not move it into the shell.
- **What one app cannot do to another:**
  - inject a Vulkan layer;
  - choose another app's driver;
  - create another app's ADPF/Performance Hint session;
  - read another app's `Android/data` or logcat without READ_LOGS [doc, platform].
- **So these need patches inside each engine:** the clock floor, LSFG, pipeline caches and driver selection.

## Cross-app levers without root (through Shizuku or wireless adb)

| Lever | Command / API | Added | Works on One UI 8? | Label |
|---|---|---|---|---|
| Game Mode interventions | `cmd game set --downscale <0.3..0.9> --fps <n> <pkg>`; `cmd game list-configs <pkg>`; `cmd game reset <pkg>` | API 33/34 (`set` with a custom mode on 14+) | Only for apps that declare `android:appCategory="game"` (otherwise: "Package … is not of game type…"). A Samsung test saw Android accept a downscale that the game ignored | [doc] + [report, Samsung, Genshin, 25 Oct 2026] |
| CPU/GPU headroom | `SystemHealthManager.getCpuHeadroom/getGpuHeadroom` with `Cpu/GpuHeadroomParams` | API 36 (Android 16) | In-process only; returns NaN or "unsupported" on some devices | [doc] |
| Thermal | `dumpsys thermalservice`; `PowerManager.getThermalHeadroom` | 29 / 30 | Readable over adb | [doc, platform] |
| Frame timing | `dumpsys gfxinfo <pkg> framestats`, `dumpsys SurfaceFlinger --latency <layer>` | long-standing | Over adb; Vulkan/SurfaceView layers need `--latency` | [inferred] |

Whether `cmd game` affects sideloaded GameNative, Banana Native F7 or Dolphin depends on whether each manifest declares the game category. **Check with `cmd game list-modes <pkg>` on the Fold 7 before relying on it** [F7 test pending]. Downscale is a compatibility-scale override that SurfaceView/Vulkan engines may ignore, as in the Genshin report. Treat the FPS override as the only plausibly useful lever [inferred].

*Repository note:* the kit already reads `dumpsys thermalservice` (`f7 heat`, `f7 bench`, `f7 doctor`) and `dumpsys SurfaceFlinger --latency` (`f7 bench`) over wireless adb, and `f7 doctor` already runs `cmd game list-modes app.gamenative`. Nobody has run `f7 doctor` on a cool phone yet (STATE.md, open item 1), so its result is still unknown. *Corrected 3 Dec 2026 ([STATE.md](../../STATE.md), "The phone"):* `f7 doctor` ran on 2 Dec (thermal status none, skin 37.8 °C), but no `cmd game list-modes` answer from it is recorded, so whether Android treats each engine as a game is still unread: test 4 of the [Adreno 830 report](../../adreno-830/README.md), section 9.1, reads it for every engine.
