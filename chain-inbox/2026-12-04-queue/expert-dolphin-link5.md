# expert/dolphin, link 19 (queued under link 5): Dolphin's throttle, speed limit and audio pacing

> **Slice:** `expert-dolphin-link5` · **Prefix:** `QJ` · **Sections:** 1 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 4 of 5 data lines (as staged: 10 of 11) (src)

> **Folded into the chain on 6 Dec 2026:** QJD1 and QJD10 are chain D19.77; QJD2 and QJD3 are D19.78; QJD4, QJD7 and QJD9 are D19.79; QJD5 is D19.80; QJD6, QJD7's pitch line and QJD8 are D19.81; QJD11 is held by D19.125 (the same OpenSL ES default), so it is not a row of its own. QJL1 is L19.27; QJO1 is O19.12. Each was re-read in the pinned Dolphin tree on 6 Dec (`44f6a703`); the staged line numbers and the merge dates (`16260040`, 27 Oct 2025; `b1020186`, 30 Jan 2026) hold.

How Dolphin paces emulation against the host clock, re-read at the pinned tree (`44f6a703cbf2`). It belongs to link 19 (NFL Street's frame pacing in Dolphin), with one tie to link 5: on Android Dolphin's precise frame timer is off by default "for concern of increased power usage while on battery", so the throttle sleeps with `std::this_thread::sleep_until`. Also new: the timing defaults (MaxFallback 100 ms, TimingVariance 40 ms, AudioBufferSize 80 ms) and that a slow host relaxes its timing instead of racing to catch up, unless Correct Time Drift is on.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| 9. The throttle, the speed limit and audio: host pacing | [expert/dolphin/02](../../expert/dolphin/02-core-threads-timing-state.md), section 9 | QJD1–QJD11 | — |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| QJD7 | Audio defaults: `AudioBufferSize` 80 ms, `AudioFillGaps` true (replays from half a queue back when the queue empties while running), `AudioPreservePitch` false (from merge `b1020186`, 30 Jan 2026: when false and the speed is not 1.0, the input rate is scaled by the speed) | [doc] | src | [expert/dolphin/02](../../expert/dolphin/02-core-threads-timing-state.md), section 9 | link 19: below full speed the sound drops in pitch rather than stuttering |
| QJD8 | In RetroAchievements hardcore mode an `EmulationSpeed` between 0 and 1 is reset to 1.0 ("Minimum speed is 100% in Hardcore Mode") | [doc] | src | [expert/dolphin/02](../../expert/dolphin/02-core-threads-timing-state.md), section 9 | link 19: minor |
| QJD9 | `OverclockEnable`/`Overclock` and `VIOverclockEnable`/`VIOverclock` default to false, 1.0, false, 1.0; their product is the emulated CPU overclock factor, which changes emulated timing (emulated behaviour, outside what an AI may change in Dolphin) | [doc] | src | [expert/dolphin/02](../../expert/dolphin/02-core-threads-timing-state.md), section 9 | link 19: not a lever this project may write code for (00-ai-rules) |
| QJD10 | Pausing and loading a save state reset the throttle (`ResetThrottle()`), so resuming does not try to catch up | [doc] | report | [expert/dolphin/02](../../expert/dolphin/02-core-threads-timing-state.md), section 9 | link 19: a benchmark resumed after a pause starts clean |
| QJD11 | Dolphin for Android's default audio back end is OpenSL ES (`GetDefaultSoundBackend()` returns `BACKEND_OPENSLES` under `ANDROID`, `Source/Core/AudioCommon/AudioCommon.cpp`) | [doc] | src | [expert/dolphin/02](../../expert/dolphin/02-core-threads-timing-state.md), section 9 | link 19 |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|

## Corrections found

None.
