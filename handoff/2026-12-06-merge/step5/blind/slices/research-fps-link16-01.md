# research/fps, link 16: GameNative's state note, its check, and three open-question lists

> A frozen copy of the rows below, taken on 6 Dec 2026 so that folds running at the same time do not move them. The slice's meta block and notes are in `chain-inbox/2026-12-04-queue-labels/research-fps-link16-01.md`.

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| TZD11 | A web search for "Fold 7" with GTA V (2 Dec 2026) returns the owner's own public research repository, so summaries that quote "30-40 sustained, 40-50 bursts" for the Fold 7 may echo report 01's estimate and are not independent evidence. | [inferred] | report | [fps/notes/gtav-measurements](../../../../../research/fps/notes/gtav-measurements.md), "Dead ends" | link 1; adds to C1.8 (that estimate, replaced by C7.3) |
| TZD2 | GameNative's Samsung driver (v1.4.1 `SamsungPerformanceDriver.kt`, line 56, raw file read 4 Dec 2026) wraps `SPerf.initialize` in `catch (e: Exception)`: an Error such as a linkage error is not caught there, and "Samsung Performance SDK initialized successfully" is logged whenever nothing throws, whatever the call returns. | [doc] | src | [fps/notes/verification/gtav-gamenative-state.verify](../../../../../research/fps/notes/verification/gtav-gamenative-state.verify.md), "Verdict table" | link 17; adds to D17.45 (which holds the ignored result and timeout 0) |
