# research/fps, link 8: GTA V's earlier ledger, the Enhanced gap note and the 12 GB checklist

> **Slice:** `research-fps-link8-01` · **Prefix:** `UA` · **Sections:** 8 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 0 of 0 data lines (as staged: 1 of 2) (marked `src` or `repo`)

Almost everything in these eight sections is already in link 8 (the owner's copy, the launcher runs, the CD key, the full Steam client: D8.1, D8.9, D8.20, D8.21, D8.28, D8.48) or in links 1 and 7 (the Thor test, the crowd telemetry), or was staged by earlier slices (TQD2, XYD1, YFD13, YED8, YFD10, TSD7, TRD19). One new fact, read in GameNative's v1.4.1 code: the known-config service that Auto-apply known config uses is a POST to GameNative's server that carries the app's signing-certificate hash, a key-attestation chain and, where available, a Play Integrity token. Also new: the stand-in's own repository answers 404, so how it handles Enhanced cannot be read. The device ledger's "the owner's Android 17 Fold 7" is wrong: the phone runs Android 16.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| 12 GB Fold 7 (256 GB and 512 GB models) | [fps/notes/cross-memory-stability](../../research/fps/notes/cross-memory-stability.md), "12 GB Fold 7 (256 GB and 512 GB models)" | nothing new: a checklist for a model the owner does not have; its facts are staged as TQD2 (the limiter's 12 GB tier), XYD1 (the launcher's 5.8 GB of helpers), YFD13 (Enhanced's 8 GB minimum), YED8 (the image reserve), YFD10 (exit-info), TSD7 | D7.11, D10.17, D7.29 |
| Dead ends | [fps/notes/gap-gtav-enhanced](../../research/fps/notes/gap-gtav-enhanced.md), "Dead ends" | UAD1, UAD2, UAL1; the rest is method (pages that would not load) | D17.29, D8.48 |
| Open questions | [fps/notes/gap-gtav-enhanced](../../research/fps/notes/gap-gtav-enhanced.md), "Open questions" | nothing new: questions, held as O9.4 and C8.4 (first start), D15.31 and D8.23 (the `d3d12core.dll` check), D15.34 (shader model); question 7 assumes a 12 GB phone (see Corrections) | O9.4, C8.4, D15.31, D8.23, D15.34, D7.13 |
| Open questions | [fps/notes/gtav-measurements](../../research/fps/notes/gtav-measurements.md), "Open questions" | nothing new: questions, held as O9.4, C8.3 and D8.10 (activation), D7.13 (the 108 FPS median), D14.15 (DXVK's budget) | O9.4, C8.3, D8.10, D7.13, D14.15 |
| J. On-device evidence so far | [fps/notes/prior-device](../../research/fps/notes/prior-device.md), "J. On-device evidence so far" | nothing new: held in link 8 (see Corrections for the Android version) | D8.1, D8.5, D8.9, D8.10, D8.20, C8.3, D10.1 |
| Summary: the earlier position on holding 30 fps | [fps/notes/prior-gtav](../../research/fps/notes/prior-gtav.md), "Summary: the earlier position on holding 30 fps" | nothing new: the earlier reports' position, held and partly replaced in links 1, 7 and 8 | D1.9, D1.10, C1.8, C7.3, D7.13, D8.9, D8.10, D8.20, C8.3 |
| 12. Reliability and crash causes | [fps/notes/prior-gtav](../../research/fps/notes/prior-gtav.md), section 12 | nothing new: the Thor's launcher failures and the 1080p kill are D1.10, the 1 Dec Steam runs D8.28, the launcher's four faults D8.3–D8.6; the Magic V5 and S25 Edge shares are staged as TRD19 | D1.10, D8.3, D8.5, D8.28, D7.13 |
| 13. Status of the owner's copy | [fps/notes/prior-gtav](../../research/fps/notes/prior-gtav.md), section 13 | nothing new: held in link 8 | D8.1, D8.9, D8.10, D8.20, D8.21, D8.26, C8.3 |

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

- The device ledger's row prior-device-107 says GameNative ran on "the owner's Android 17 Fold 7"; `f7 doctor` read Android 16 (SDK 36) on 2 Dec 2026 (chain D10.1). The GTA V ledger's matching row (prior-gtav-107) already carries this correction.
- The Enhanced gap note's question 7 asks whether Enhanced fits on "the 12 GB Fold 7"; the owner's phone is the 16 GB model (MemTotal 15,103 MiB, STATE.md).
