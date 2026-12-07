# research/fps, link 16: GameNative's state note, its check, and three open-question lists

> **Slice:** `research-fps-link16-01` · **Prefix:** `TZ` · **Sections:** 9 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 6 of 10 data lines (as staged: 8 of 13) (marked `src` or `repo`)

The most important finding: on a Samsung phone GameNative 1.4.1 never tries its PServer power driver; if Samsung's Performance SDK does not start it falls back to a driver that does nothing, so Power Control on the Fold 7 is Samsung's SDK levels or nothing (read in GameNative's v1.4.1 code). Also new and read in that code: containers saved before the Display Server setting existed are moved to X11, the 32-bit default affinity is the upper half of the cores, Compatibility Mode starts on, and the DirectX-version lookup for Steam games waits at most 10 s. Most of the note's claims were already in the chain (D16.12, D16.14, D17.1–D17.5, D17.21, D17.27–D17.29, D17.45, D4.13, D16.8, D1.8, D7.13, D7.38) or staged by earlier slices (XYD7, XYD9, YMD1, YMD8, YBD12, YBD13, YLD3, TRD12, TRD21, XXD5, YAD25). The three open-question lists are questions only; the ones the chain lacks were staged before (TQO2, TSO2).

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| Open questions | [fps/notes/cross-pacing-measurement](../../research/fps/notes/cross-pacing-measurement.md), "Open questions" | nothing new: questions only; the input-delay and `cmd game` questions are staged as TQO2, TSO2 and TQD25, the panel's 30 Hz switch as TQD24, DXVK 3.2's present timing as YCD4, YCD5 | C11.5, O11.3, D7.27 |
| Summary | [fps/notes/gtav-gamenative-state](../../research/fps/notes/gtav-gamenative-state.md), "Summary" | nothing new: it sums up the Claims rows, staged there | D16.12, D17.27, D1.8, D7.13, D16.8 |
| Claims | [fps/notes/gtav-gamenative-state](../../research/fps/notes/gtav-gamenative-state.md), "Claims" | TZD1, TZD3, TZD4, TZD5, TZD6, TZD7, TZD8, TZD9, TZD10, TZL1, TZL2; the rest held or staged (XYD7, XYD9, YMD1, YMD8, YBD12, YBD13, YLD3, TRD12, YAD25) | D16.12, D16.14, D16.8, D16.10, D16.19, D17.1, D17.2, D17.3, D17.5, D17.21, D17.24, D17.27, D17.28, D17.29, D17.43, D17.45, D13.42, D13.43, D13.51, D4.13, D4.37, D1.8, D7.13, D7.38, D15.28, D15.31 |
| Dead ends | [fps/notes/gtav-gamenative-state](../../research/fps/notes/gtav-gamenative-state.md), "Dead ends" | TZD13; the rest is method (pages that would not load) | D7.13 |
| Open questions | [fps/notes/gtav-gamenative-state](../../research/fps/notes/gtav-gamenative-state.md), "Open questions" | nothing new: question 1 is answered by D16.8 and D4.13 (the Standard APK is the legacy flavour), 9 by D16.46 and D13.50 (the 1.4.2 prerelease); 2 is open in D17.45; 5 and 6 rest on D7.13 and XYD9 | D16.8, D4.13, D17.45, D7.13, D16.46, D13.50 |
| Dead ends | [fps/notes/gtav-measurements](../../research/fps/notes/gtav-measurements.md), "Dead ends" | TZD11, TZD12 | D7.13, C1.8 |
| Open questions and planned experiments | [fps/notes/prior-gtav](../../research/fps/notes/prior-gtav.md), "Open questions and planned experiments" | nothing new: the earlier reports' planned experiments, each held as an open item or answered (doctor reads D10.1, D10.11; the key and Steam Type Normal in link 8) | D10.1, D10.11, D17.45, O9.4, C8.3 |
| Verdict table | [fps/notes/verification/gtav-gamenative-state.verify](../../research/fps/notes/verification/gtav-gamenative-state.verify.md), "Verdict table" | TZD2; the other verdicts confirm lines held (D16.12, D17.27, D17.45, D4.13, D16.8, D17.28, D1.8, D7.38, D15.28) or staged (TZD9, TZD10) | D16.12, D17.27, D17.45, D4.13, D16.8, D17.28, D1.8, D7.38, D15.28 |
| Not done / limits | [fps/notes/verification/gtav-gamenative-state.verify](../../research/fps/notes/verification/gtav-gamenative-state.verify.md), "Not done / limits" | nothing new: limits of the check; whether the SDK starts on a Fold 7 is open in D17.45 | D17.45 |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| TZD1 | GameNative v1.4.1 picks its power driver at start (`PowerManager.initializeDriver`, raw file at tag v1.4.1 read 4 Dec 2026, lines 249-267): on a Samsung device it uses the Samsung Performance driver if the SDK reports supported, else a no-op driver with the log line "Samsung device detected but Performance SDK not available"; the PServer driver is tried only on non-Samsung devices, and per-cluster tuning (`ClusterTuner`) is selected only with the PServer driver (line 407). | [doc] | src | [fps/notes/gtav-gamenative-state](../../research/fps/notes/gtav-gamenative-state.md), "Claims" | link 17; adds to D17.27 and D17.45 (the CPU-governor and clock controls the note's row 19 names need PServer, so they never run on the Fold 7) |
| TZD2 | GameNative's Samsung driver (v1.4.1 `SamsungPerformanceDriver.kt`, line 56, raw file read 4 Dec 2026) wraps `SPerf.initialize` in `catch (e: Exception)`: an Error such as a linkage error is not caught there, and "Samsung Performance SDK initialized successfully" is logged whenever nothing throws, whatever the call returns. | [doc] | src | [fps/notes/verification/gtav-gamenative-state.verify](../../research/fps/notes/verification/gtav-gamenative-state.verify.md), "Verdict table" | link 17; adds to D17.45 (which holds the ignored result and timeout 0) |
| TZD3 | GameNative's default Processor Affinity for 32-bit (WoW64) programs is the upper half of the cores (`Container.getFallbackCPUListWoW64`, from availableProcessors/2 up; v1.4.1 `Container.java` lines 1407-1412, read 4 Dec 2026); 64-bit programs get every core. | [doc] | src | [fps/notes/gtav-gamenative-state](../../research/fps/notes/gtav-gamenative-state.md), "Claims" | link 17; adds to D17.2 (which holds only the 64-bit default); on the Fold 7's 8 cores that would be cpu4-7 [inferred] |
| TZD4 | A GameNative container starts with Compatibility Mode on (`sfCompatMode = true`) and the display renderer's present mode "fifo" (`rendererPresentMode`), v1.4.1 `Container.java` lines 107 and 112, read 4 Dec 2026; the app's own text says Compatibility Mode off is "better performance" but can give inverted colours or crashes. | [doc] | src | [fps/notes/gtav-gamenative-state](../../research/fps/notes/gtav-gamenative-state.md), "Claims" | link 17; adds to D17.1 and YBD12 (staged) |
| TZD5 | GameNative's Display Server default is Gamescope only when the GPU is an Adreno and Android is API 29 or later (`defaultDisplayServer`, `GAMESCOPE_MIN_SDK = 29`), and a container saved before the setting existed is loaded as X11 (`Container.java` lines 339-341 and 1200-1204 at tag v1.4.1, read 4 Dec 2026). | [doc] | src | [fps/notes/gtav-gamenative-state](../../research/fps/notes/gtav-gamenative-state.md), "Claims" | link 17; adds to D17.1 and S17.6 |
| TZD6 | For a Steam game GameNative asks Steam for the game's DirectX version and waits at most 10 s: 12 sets the DX wrapper to vkd3d, 1 to 8 to wined3d, and 10, 11, an error or a timeout keep the container's wrapper (`ContainerUtils.kt` lines 1359-1380 at tag v1.4.1, read 4 Dec 2026). | [doc] | src | [fps/notes/gtav-gamenative-state](../../research/fps/notes/gtav-gamenative-state.md), "Claims" | link 16; adds to D16.12 and D15.40 |
| TZD7 | GameNative PR #2520 (the Android 17 linker-namespace fix) does not cover `libvortekrenderer.so`, the Vortek renderer it has no source for, as the note read the PR on 2 Dec 2026. | [doc] | report | [fps/notes/gtav-gamenative-state](../../research/fps/notes/gtav-gamenative-state.md), "Claims" | link 16; adds to D4.37 and D4.5 |
| TZD8 | GameNative master between 28 Nov and 1 Dec 2026 turned libredirect off by default (#2532), per the commit feed the note read; what libredirect does and whether 1.4.1 containers are affected was not read. | [doc] | report | [fps/notes/gtav-gamenative-state](../../research/fps/notes/gtav-gamenative-state.md), "Claims" | link 16; adds to D16.49 (what the 1.4.2 prerelease brings) |
| TZD11 | A web search for "Fold 7" with GTA V (2 Dec 2026) returns the owner's own public research repository, so summaries that quote "30-40 sustained, 40-50 bursts" for the Fold 7 may echo report 01's estimate and are not independent evidence. | [inferred] | report | [fps/notes/gtav-measurements](../../research/fps/notes/gtav-measurements.md), "Dead ends" | link 1; adds to C1.8 (that estimate, replaced by C7.3) |
| TZD13 | GameNative's tracker searched for "GTA V" on 2 Dec 2026: 18 results, all pull requests about the Rockstar launcher stand-in; no issue or discussion about GTA V frame rate, stutter, memory, an Adreno 830 crash or "Activation Required", and no maintainer statement on expected GTA V performance on the Snapdragon 8 Elite. | [report] | report | [fps/notes/gtav-gamenative-state](../../research/fps/notes/gtav-gamenative-state.md), "Dead ends" | link 8; adds to D8.9 (the owner's Activation Required has no upstream report yet) |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|
| TZL1 | On the Fold 7 GameNative's Power Control can do no more than Samsung's SDK levels, and if the SDK fails to start it silently runs a driver that does nothing; the logcat line "Samsung device detected but Performance SDK not available" is the tell, while "initialized successfully" proves only that nothing threw. | TZD1, TZD2, D17.27, D17.45 | link 17 (L17.13) |
| TZL2 | A GTA V container made before GameNative had the Display Server setting runs on X11, not Gamescope, whatever the Adreno default says; read Display Server in Edit container before a run that assumes Gamescope's limiter. | TZD5, D17.1 | link 17 (S17.6) |

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|

## Corrections found

- The note's claim 20 and the verification agree with the code (32-bit affinity is the upper half of the cores); report 11's "all cores but the 2 slowest" is not what v1.4.1's `Container.java` does (TZD3).
