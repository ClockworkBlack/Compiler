# expert/dolphin, link 19 (queued under link 5): Dolphin's throttle, speed limit and audio pacing

> **Slice:** `expert-dolphin-link5` · **Prefix:** `QJ` · **Sections:** 1 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 10 of 11 data lines (src)

> **Folded into the chain on 6 Dec 2026:** QJD1 and QJD10 are chain D24.58; QJD2 and QJD3 are D24.59; QJD4, QJD7 and QJD9 are D24.60; QJD5 is D24.61; QJD6, QJD7's pitch line and QJD8 are D24.62; QJD11 is held by D26.41 (the same OpenSL ES default), so it is not a row of its own. QJL1 is L24.10; QJO1 is O24.4. Each was re-read in the pinned Dolphin tree on 6 Dec (`44f6a703`); the staged line numbers and the merge dates (`16260040`, 27 Oct 2025; `b1020186`, 30 Jan 2026) hold.

How Dolphin paces emulation against the host clock, re-read at the pinned tree (`44f6a703cbf2`). It belongs to link 19 (NFL Street's frame pacing in Dolphin), with one tie to link 5: on Android Dolphin's precise frame timer is off by default "for concern of increased power usage while on battery", so the throttle sleeps with `std::this_thread::sleep_until`. Also new: the timing defaults (MaxFallback 100 ms, TimingVariance 40 ms, AudioBufferSize 80 ms) and that a slow host relaxes its timing instead of racing to catch up, unless Correct Time Drift is on.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| 9. The throttle, the speed limit and audio: host pacing | [expert/dolphin/02](../../expert/dolphin/02-core-threads-timing-state.md), section 9 | QJD1–QJD11 | — |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| QJD1 | Dolphin's throttle is `CoreTimingManager::Throttle(target_cycle)` (`Source/Core/Core/CoreTiming.cpp`), called from the emulated video interface and Bluetooth code; it converts the target cycle to host time against a reference moved forward by whole seconds ("This avoids drifting from cumulative rounding errors") and sleeps until then | [doc] | src | [expert/dolphin/02](../../expert/dolphin/02-core-threads-timing-state.md), section 9 | link 19: the clock that holds NFL Street at 60 when the phone is fast enough |
| QJD2 | When the target is more than `Core/MaxFallback` ms in the past and `Core/CorrectTimeDrift` is off, Dolphin moves its reference forward and logs "Core can not keep up with timings! [relaxing timings by … us]", so a slow host does not race to catch up later | [doc] | src | [expert/dolphin/02](../../expert/dolphin/02-core-threads-timing-state.md), section 9 | link 19: a throttled phone loses game time rather than speeding up after a slow spell |
| QJD3 | `UpdateVISkip()` marks VI skipping when the target lags by more than half of min(`TimingVariance`, `MaxFallback`); `GetVISkip()` also needs GFX `Hacks/VISkip` and no determinism | [doc] | src | [expert/dolphin/02](../../expert/dolphin/02-core-threads-timing-state.md), section 9 | link 19: VI skip, off unless set, is the setting that drops presented frames when the phone lags |
| QJD4 | Dolphin `[Core]` timing defaults (`Source/Core/Core/Config/MainSettings.cpp`): `EmulationSpeed` 1.0 (0 = unlimited), `MaxFallback` 100 ms, `TimingVariance` 40 ms, `CorrectTimeDrift` false, `RushFramePresentation` false, `SmoothEarlyPresentation` false | [doc] | src | [expert/dolphin/02](../../expert/dolphin/02-core-threads-timing-state.md), section 9 | link 19: the defaults NFL Street runs on unless the INI changes them |
| QJD5 | `PrecisionFrameTiming` defaults to false on Android ("Currently disabled by default on Android for concern of increased power usage while on battery. It is also not yet exposed in the UI on Android"), true elsewhere; with it off the throttle sleeps with `std::this_thread::sleep_until`, with it on with `Common::PrecisionTimer` | [doc] | src | [expert/dolphin/02](../../expert/dolphin/02-core-threads-timing-state.md), section 9 | link 19, link 5: an untested pacing setting for the phone; its power cost on the Fold 7 is unmeasured |
| QJD6 | With `RushFramePresentation` on (added in `16260040`, 27 Oct 2025, "to throttle only once after each presentation for lower input latency"), the throttle returns early if it already throttled since the last present and the target is less than half of `AudioBufferSize` ahead | [doc] | src | [expert/dolphin/02](../../expert/dolphin/02-core-threads-timing-state.md), section 9 | link 19: an input-latency setting, not a speed one |
| QJD7 | Audio defaults: `AudioBufferSize` 80 ms, `AudioFillGaps` true (replays from half a queue back when the queue empties while running), `AudioPreservePitch` false (from merge `b1020186`, 30 Jan 2026: when false and the speed is not 1.0, the input rate is scaled by the speed) | [doc] | src | [expert/dolphin/02](../../expert/dolphin/02-core-threads-timing-state.md), section 9 | link 19: below full speed the sound drops in pitch rather than stuttering |
| QJD8 | In RetroAchievements hardcore mode an `EmulationSpeed` between 0 and 1 is reset to 1.0 ("Minimum speed is 100% in Hardcore Mode") | [doc] | src | [expert/dolphin/02](../../expert/dolphin/02-core-threads-timing-state.md), section 9 | link 19: minor |
| QJD9 | `OverclockEnable`/`Overclock` and `VIOverclockEnable`/`VIOverclock` default to false, 1.0, false, 1.0; their product is the emulated CPU overclock factor, which changes emulated timing (emulated behaviour, outside what an AI may change in Dolphin) | [doc] | src | [expert/dolphin/02](../../expert/dolphin/02-core-threads-timing-state.md), section 9 | link 19: not a lever this project may write code for (00-ai-rules) |
| QJD10 | Pausing and loading a save state reset the throttle (`ResetThrottle()`), so resuming does not try to catch up | [doc] | report | [expert/dolphin/02](../../expert/dolphin/02-core-threads-timing-state.md), section 9 | link 19: a benchmark resumed after a pause starts clean |
| QJD11 | Dolphin for Android's default audio back end is OpenSL ES (`GetDefaultSoundBackend()` returns `BACKEND_OPENSLES` under `ANDROID`, `Source/Core/AudioCommon/AudioCommon.cpp`) | [doc] | src | [expert/dolphin/02](../../expert/dolphin/02-core-threads-timing-state.md), section 9 | link 19 |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|
| QJL1 | On the phone Dolphin's pacing defaults to a plain `sleep_until` throttle with no VI skip and timing that relaxes after 100 ms behind, so a heat dip shows as slow game time and lower-pitched sound, not dropped frames; a frame-time A/B of `PrecisionFrameTiming` is possible only through `Dolphin.ini`, as the Android UI does not offer it | QJD2, QJD3, QJD4, QJD5, QJD7 | link 19: method for O19.3's 30-minute run |

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|
| QJO1 | Whether `PrecisionFrameTiming` on changes frame-time spread or power on the Fold 7 in NFL Street | Two cool sessions, `[Core] PrecisionFrameTiming = True` in one, `f7 bench` on both | phone, a working NFL Street | QJL1 |

## Corrections found

None.
