# research/adreno-830, link 17: the settings table and per-app ANGLE on Android 16

> A frozen copy of the rows below, taken on 6 Dec 2026 so that folds running at the same time do not move them. The slice's meta block and notes are in `chain-inbox/2026-12-04-queue-labels/research-adreno-830-link17.md`.

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| UTD3 | Android 16 loads an ANGLE debug package only for a debuggable app or a debuggable device (`getAngleDebugPackage` returns nothing otherwise; same file, lines 527–535); the per-app selection itself has no such check. | [doc] | src | [adreno-830/notes/platform-vendor-features](../../../../../research/adreno-830/notes/platform-vendor-features.md), "Q6. ANGLE on Samsung: can the owner switch an app to it, and would it help?", under Cited Findings | link 19; a retail Fold 7 cannot side-load a newer ANGLE for Ship of Harkinian or Dolphin (L10.18: only F7 builds can be made debuggable) |
