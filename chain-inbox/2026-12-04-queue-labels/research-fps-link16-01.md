# research/fps, link 16: GameNative's state note, its check, and three open-question lists

> **Slice:** `research-fps-link16-01` · **Prefix:** `TZ` · **Sections:** 9 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 0 of 0 data lines (as staged: 8 of 13) (marked `src` or `repo`)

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

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|

## Corrections found

- The note's claim 20 and the verification agree with the code (32-bit affinity is the upper half of the cores); report 11's "all cores but the 2 slowest" is not what v1.4.1's `Container.java` does (TZD3).
