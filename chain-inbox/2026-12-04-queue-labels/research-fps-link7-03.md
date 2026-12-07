# research/fps, link 7: pacing, measurement, memory limits and the notes' open questions

> **Slice:** `research-fps-link7-03` · **Prefix:** `TQ` · **Sections:** 20 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 3 of 4 data lines (as staged: 16 of 32) (marked `src` or `repo`)

The most useful new facts are about measuring and capping, not about the phone: Android 17's memory limiter tiers below and beside the 16 GB figure the chain holds (a game that leaves the screen falls to 5,120 MiB on the owner's tier), the adb routes that do and do not work without root (`am memory-limiter`, `cmd game` but probably not `device_config put game_overlay`), and GameNative's limiter internals read at tag v1.4.1 (one cap entry point for three engines; the X11 gate fires 0.7 ms before vsync). Most of these sections' figures were already in the chain (D7.14–D7.17, D7.23, D7.27–D7.29, D17.27, D18.23) or staged by earlier slices (YAD, YFD, XVD, XYD, XZD, TBD lines), so they were not staged again. Fifteen lines rest only on the notes (outside pages that do not open from here: Blur Busters, Wccftech, GSMArena, SamMobile, Samsung's GPUWatch page, PCMag); one note figure was found wrong at its source (the adaptive ladder), and one release date differs from the chain.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| Open questions and what would settle them | [fps/04-gta-v-in-gamenative](../../research/fps/04-gta-v-in-gamenative.md), "Open questions and what would settle them" | nothing new: open questions only; the one fact (a PC start is no known fix) is L8.10 | L8.10 |
| Open questions and what would settle them | [fps/05-frame-pacing-frame-generation-upscaling](../../research/fps/05-frame-pacing-frame-generation-upscaling.md), "Open questions and what would settle them" | nothing new: open questions only; the panel switches and the game default are D18.28, D18.27, D7.27; the limiter's delay is TQO2 | D18.27, D18.28, D7.27 |
| Reports | [fps/README](../../research/fps/README.md), "Reports" | nothing new: table of contents | — |
| The kit | [fps/README](../../research/fps/README.md), "The kit" | nothing new: `bench`'s late-frame verdict and the open gaps are D7.14 and O9.6 | D7.14, O9.6 |
| Verbatim quotes (25 words or fewer) | [fps/notes/cross-framegen-upscaling](../../research/fps/notes/cross-framegen-upscaling.md), "Verbatim quotes (25 words or fewer)" | nothing new: staged as YAD10, YAD13, YAD15, YAD16, YAD20, YAD23, YAD24, YAD27, YAD28, YAD29, YAD32; the Quality and Performance GPU times are D3.8 | D3.8, D7.10 |
| Latency arithmetic (inferred) | [fps/notes/cross-framegen-upscaling](../../research/fps/notes/cross-framegen-upscaling.md), "Latency arithmetic (inferred)" | TQD1 | D7.10 |
| Levers | [fps/notes/cross-framegen-upscaling](../../research/fps/notes/cross-framegen-upscaling.md), "Levers" | nothing new: advice; its facts are D3.8 and staged as YAD15, YAD20, YAD24, YAD26, YAD27, YAD32 | D3.8, D7.10 |
| C. Android 17 Memory Limiter platform limits (AOSP documentation) | [fps/notes/cross-memory-stability](../../research/fps/notes/cross-memory-stability.md), "C. Android 17 Memory Limiter platform limits (AOSP documentation)" | TQD2, TQD3, TQD4, TQL1 | D7.29, D10.14 |
| Levers | [fps/notes/cross-memory-stability](../../research/fps/notes/cross-memory-stability.md), "Levers" | TQD5; the rest staged as XXD2, YED8, YFD6, YFD10, XZD16, XYD1, XYD3 | D7.23, D14.43 |
| What serious sources measure | [fps/notes/cross-pacing-measurement](../../research/fps/notes/cross-pacing-measurement.md), "What serious sources measure" | TQD6, TQD7, TQD8 | D7.14, D7.15, D7.16 |
| Arithmetic of a capped floor (computed, 120 Hz panel, one refresh = 8.33 ms) | [fps/notes/cross-pacing-measurement](../../research/fps/notes/cross-pacing-measurement.md), "Arithmetic of a capped floor (computed, 120 Hz panel, one refresh = 8.33 ms)" | nothing new: the grid and the late-share table are D7.16, D7.17, D7.33 | D7.16, D7.17, D7.33 |
| Recommended definition of "maintains at least 30 fps" | [fps/notes/cross-pacing-measurement](../../research/fps/notes/cross-pacing-measurement.md), "Recommended definition of "maintains at least 30 fps"" | nothing new: the strict and practical tests are D7.15, as the kit runs them D7.14 | D7.14, D7.15 |
| PC and Linux evidence | [fps/notes/cross-pacing-measurement](../../research/fps/notes/cross-pacing-measurement.md), "PC and Linux evidence" | TQD9, TQD10; DXVK's limiter changes are D14.21, D14.28 | D14.21, D14.28, C14.6 |
| GameNative (GTA V) | [fps/notes/cross-pacing-measurement](../../research/fps/notes/cross-pacing-measurement.md), "GameNative (GTA V)" | TQD11, TQD12, TQD13; the Gamescope gate is staged as XXD5 | D17.27, L7.21, C7.3 |
| No-root measurement on Android 17 | [fps/notes/cross-pacing-measurement](../../research/fps/notes/cross-pacing-measurement.md), "No-root measurement on Android 17" | TQD14, TQD15, TQD16, TQD17; timestats, `--latency`, FrameTimeline and AGI staged as XVD10, XVD11, XMD3 | D7.10 |
| Recipe | [fps/notes/cross-pacing-measurement](../../research/fps/notes/cross-pacing-measurement.md), "Recipe" | nothing new: method only (timestats in the run: XVD10) | D7.14 |
| Claims | [fps/notes/cross-pacing-measurement](../../research/fps/notes/cross-pacing-measurement.md), "Claims" | TQD18–TQD29, TQL2; rows 21–22 are TQD9, TQD10; rows 26 and 30 TQD12, TQD13; the rest held or staged (XXD5, XLD8, YFD15–YFD18, XVD10, XVD11, XVD14, XMD3) | D7.16, D7.27, D7.28, D17.27, D18.23, D18.29, D5.24 |
| Levers | [fps/notes/cross-pacing-measurement](../../research/fps/notes/cross-pacing-measurement.md), "Levers" | nothing new: advice; its facts are above or held (two stale rows under "Corrections found") | C7.3, D7.33, D17.27 |
| Charging against not charging | [fps/notes/device-cooling-charging](../../research/fps/notes/device-cooling-charging.md), "Charging against not charging" | TQD30; the other rows staged as XZD4, XZD5 | D5.53 |
| Same test, same lab, other Snapdragon 8 Elite phones (Notebookcheck) | [fps/notes/device-fold7-thermal-envelope](../../research/fps/notes/device-fold7-thermal-envelope.md), "Same test, same lab, other Snapdragon 8 Elite phones (Notebookcheck)" | TQD31, TQD32; the Fold 7, S25 Ultra and Find N5 rows staged as XUD6, TBD5, TBD6 | D11.40, D5.8 |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| TQD11 | GameNative v1.4.1 sends every cap change through one call, `PowerManager.applyFpsCapToEngines()`, which sets the same three limiters the quick menu drives (`xServerView.setFrameRateLimit`, the X11 Present extension and `ShmFramePacer`), unless `fpsCapApplier`, set "while frame generation owns pacing", takes it first (`PowerManager.kt`, lines 551–570, read at tag v1.4.1 on raw.githubusercontent.com, 4 Dec 2026). | [doc] | src | [fps/notes/cross-pacing-measurement](../../research/fps/notes/cross-pacing-measurement.md), "GameNative (GTA V)" | link 17; adds to D7.32 and D17.27: the FPS limiter and Automatic FPS reduction act on the same limiters |
| TQD12 | GameNative's X11 limiter is a "back-pressure limiter" in the Present extension: it paces on the Choreographer's vsync callback, fires 0.7 ms early (`FIRE_EARLY_NS = 700_000L`) and falls back to a CPU pacer thread when no Choreographer is available (`PresentExtension.java`, lines 43, 72–104 and 142–190, read at tag v1.4.1 on raw.githubusercontent.com, 4 Dec 2026). | [doc] | src | [fps/notes/cross-pacing-measurement](../../research/fps/notes/cross-pacing-measurement.md), "GameNative (GTA V)" | link 17; the X11 counterpart of the Gamescope gate (staged XXD5); which path GTA V's container uses decides which applies |
| TQD13 | GTA V's own VSync, per PCGamingWiki (page of 27 Nov 2026): a "Half Refresh Rate option" exists; the game is "Double buffered in fullscreen mode, triple buffered in bordeless windowed mode" (as quoted in the verification note, row 30). | [doc] | repo | [fps/notes/cross-pacing-measurement](../../research/fps/notes/cross-pacing-measurement.md), "GameNative (GTA V)" | link 17; adds to S17.33 and L7.21: the window mode changes the game's buffering, one more setting to hold fixed across arms |
| TQD29 | Banana Native's release notes, as the note read them, date "The GPU clock floor and the power hint follow an active frame rate cap, so there is less heat with a 30 or 40 fps cap" to v0.3.50 (21 Nov 2026). | [doc] | report | [fps/notes/cross-pacing-measurement](../../research/fps/notes/cross-pacing-measurement.md), "Claims" | link 18; contradicts D18.23's "since v0.3.51 (22 Nov)" by one release; neither is newer evidence, the release page decides (see "Corrections found") |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|
| TQL1 | The owner's 15,103 MiB falls in the Memory Limiter's 16 GB tier, so if an update to Android 17 brings the limiter, a runner may hold 10,240 MiB while on screen, is throttled from 9,216 MiB and is cut to 5,120 MiB once it leaves the screen; a trip to another app mid-session would halve its ceiling. Until the update none of this applies, and whether Samsung enables it is open (TQO1). | TQD2, TQD3, D10.14, D7.29 | link 7 (L7.8, the stay-in-the-game rule) |

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|
| TQO1 | Whether the phone imposes Android 17's memory limits after an update | `adb shell am memory-limiter status version` (2 on, 0 off) and `status`, once, after any update to One UI 9; expected 0 on Android 16, as the limiter is Android 17's | phone, adb, an update the owner chooses | whether TQL1's ceilings apply to Ocarina and GTA V sessions |
| TQO2 | The input delay of GameNative's FPS limiter at a 30 cap | A 240 fps camera on touch and screen, cap 30 against the game's own VSync arm, one cool session (FPS 05's open question 7); expected up to about one frame (33 ms) by TQD9, far less than the Steam Deck's 2022 figure | phone, a camera with a 240 fps mode | whether the cap's delay matters for GTA V play; no figure exists on any phone |

## Corrections found

- The pacing note's adaptive ladder is wrong: its "GameNative (GTA V)" section and its "Levers" row say a user cap of 30 steps "30, 22, 15" (or "to 22 fps"), but `AdaptiveFpsCap.ladderFor` at tag v1.4.1 gives cap, round(3/4 cap), round(1/2 cap) with rungs under 20 dropped (`MIN_CAP_FPS = 20`), so 30 gives 30, 23 (read 4 Dec 2026 on raw.githubusercontent.com). The verification note and D17.27 already say 30 → 23; the note's text is not marked corrected.
- The pacing note's "Levers" row for Banana Native's 30 cap still says "A scene costing over about 35 ms shows at 20 fps, not 25-28", and its "Recommended placement" for GTA V still says a limiter of 40; both were overturned (D7.33, D7.34: at a 30 cap a late frame shows at the next refresh; C7.3: cap GTA V at 30) but are not marked in those places.
- Claim 41 of the pacing note dates the cap-following GPU floor and power hint to v0.3.50 (21 Nov 2026); D18.23 says v0.3.51 (22 Nov) and credits PR #548. Banana Native's release page, not reachable from here, decides (TQD29).
- The memory note's header and checklists assume One UI 9 / Android 17 on the Fold 7; the owner's phone runs Android 16 (D10.14 and STATE.md), so its limiter items apply only after an update.
