# research/fps, link 13: GTA V's stack notes (memory, Enhanced, GameNative's state, measurements, translation stack)

> **Slice:** `research-fps-link13-01` · **Prefix:** `TU` · **Sections:** 20 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 3 of 5 data lines (as staged: 10 of 31) (marked `src` or `repo`)

The most important finding, read in GameNative's v1.4.1 source: its default FEXCore preset, Intermediate, sets `FEX_X87REDUCEDPRECISION=1`, as do Performance, Extreme and Denuvo; only Stability and Compatibility keep FEX's full-precision x87 (this answers the staged open item VWO2). Also read at the source: Extreme adds only two variables that FEX already defaults on, so it runs as Performance; the app's own settings text names the AYN Odin 3 as a power-control default device while its code lists only two Retroids; and ntsync-android's spin tail cuts a pacing wait's overshoot from 106 to 1.1 us on an idle 8 Elite, far below anything a 30 fps frame notices. Most of these five notes is already in links 1, 7, 8, 13, 14 and 15 or staged by earlier slices (XY, YB, YD, TP, TR, TZ, VW); what is new here is mostly outside data (desktop and other-phone figures, video titles, crowd telemetry) read only in the notes, because GitHub pages, forums and news sites are not reachable from here.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| D. GTA V memory in a Wine container | [fps/notes/cross-memory-stability](../../research/fps/notes/cross-memory-stability.md), "D. GTA V memory in a Wine container" | nothing new: the Thor rows are staged as XYD1 and XYD3, the Mali budget row is D14.43 | D14.43, D1.10, XYD1, XYD3 (staged) |
| Verbatim quotes (25 words or fewer) | [fps/notes/gap-gtav-enhanced](../../research/fps/notes/gap-gtav-enhanced.md), "Verbatim quotes (25 words or fewer)" | TUD1, TUD2; the gamegpu quotes as TUD4; the rest held or staged (XYD8, YDD2) | D15.28, D15.39, D8.48, D8.20, D13.43, D15.35, D16.28, XYD8, YDD2 (staged) |
| B. Linux and Windows proxies for Enhanced (x86, no CPU translation) | [fps/notes/gap-gtav-enhanced](../../research/fps/notes/gap-gtav-enhanced.md), "B. Linux and Windows proxies for Enhanced (x86, no CPU translation)" | TUD3, TUD4, TUD5 | D8.14, D15.28, YDD2 (staged) |
| Levers | [fps/notes/gap-gtav-enhanced](../../research/fps/notes/gap-gtav-enhanced.md), "Levers" | TUD6; the rest is advice resting on lines held or staged (TUD3, TUD4, YBD11, YAD30) | D17.33, D7.6, D15.37, D17.24, D16.46, C15.4 |
| Verbatim quotes (25 words or fewer) | [fps/notes/gtav-gamenative-state](../../research/fps/notes/gtav-gamenative-state.md), "Verbatim quotes (25 words or fewer)" | TUD7, TUD8, TUD9, TUD10, TUD11; the verdict rule is staged as TZD9, PServer as TZD1, the code cache as YBD4, Compatibility Mode as YBD12 and TZD4 | D1.8, D7.13, D16.28, D17.27, D17.28, D7.29, D4.37, D13.43, D15.28 |
| FEXCore presets (FEXCorePresetManager.java, master) | [fps/notes/gtav-gamenative-state](../../research/fps/notes/gtav-gamenative-state.md), "FEXCore presets (FEXCorePresetManager.java, master)" | TUD12, TUD13, TUL1, TUL2 | D17.21, D8.17, D13.57 |
| Contradictions with the earlier reports | [fps/notes/gtav-gamenative-state](../../research/fps/notes/gtav-gamenative-state.md), "Contradictions with the earlier reports" | nothing new: the 32-bit affinity is staged as TZD3; the rest is held | D16.19, D17.5, D14.40, D16.7, D1.14, D17.27, D4.13, D16.8, D17.28, D7.13, D1.8, D15.28 |
| Summary | [fps/notes/gtav-measurements](../../research/fps/notes/gtav-measurements.md), "Summary" | nothing new beyond its Claims rows: staged there as TUD14 to TUD27 | D7.13, D7.38, D7.25, D7.6, D7.7, D7.5, D14.43, D15.28, D15.31 |
| Claims | [fps/notes/gtav-measurements](../../research/fps/notes/gtav-measurements.md), "Claims" | TUD14, TUD15, TUD16, TUD17, TUD18, TUD19, TUD20, TUD21, TUD22, TUD23, TUD24, TUD25, TUD26, TUD27; the rest held or staged (TRD13 to TRD16, TPD9, YBD2, YBD4, YBD6, XYD3, YED3, XVD11, XVD13, TZD10, YBD11, WED27) | D1.8, D7.13, D7.38, D7.25, D7.5, D7.22, D1.9, D1.10, D14.17, D7.6, D7.7, D14.43, D7.8, D15.28, D15.31, D12.10 |
| Verbatim quotes | [fps/notes/gtav-measurements](../../research/fps/notes/gtav-measurements.md), "Verbatim quotes" | nothing new: each quote's fact is held, or staged here (TUD20, TUD23, TUD27) or earlier (TRD16, YBD3); a guide's disclaimer that it ran nothing is not data | D1.8, D16.28, D7.25, D7.5, D7.22, D7.6, D7.7, D14.43, D7.8, D15.28, D15.31 |
| B. Runs with stated settings | [fps/notes/gtav-measurements](../../research/fps/notes/gtav-measurements.md), "B. Runs with stated settings" | nothing new beyond TUD20 (the REDMAGIC row) | D7.25, D1.9, D1.10, D7.8, D7.6 |
| Levers | [fps/notes/gtav-measurements](../../research/fps/notes/gtav-measurements.md), "Levers" | nothing new: advice resting on lines held or staged (TUD22 for the battery) | D7.6, D7.8, S17.33, D7.7, YBD4, D14.43, D7.22, D7.5, D17.45, D7.25, D15.28 |
| Contradictions with the earlier reports | [fps/notes/gtav-measurements](../../research/fps/notes/gtav-measurements.md), "Contradictions with the earlier reports" | nothing new: items 1–8 are held or staged (TPD9, YBD2), item 9 is TUD23, item 10 is TUD17 | D7.6, L7.28, D15.28, D15.31, D7.13, D7.25, D7.7, D13.56, D7.8 |
| Summary | [fps/notes/gtav-translation-stack](../../research/fps/notes/gtav-translation-stack.md), "Summary" | nothing new: every item is held or staged (YBD5, YBD6, YBD8) | D13.18, D13.19, D16.7, D13.9, D16.19, D7.5, D1.10, D13.3, D17.21, D13.57, D12.61, D14.21, D14.40, D15.28, D13.43, D13.26 |
| GTA V Legacy, AYN Thor (Snapdragon 8 Gen 2, Adreno 740), 10 Oct 2026 | [fps/notes/gtav-translation-stack](../../research/fps/notes/gtav-translation-stack.md), "GTA V Legacy, AYN Thor (Snapdragon 8 Gen 2, Adreno 740), 10 Oct 2026" | TUD28; the other rows are held or staged (YBD2, YBD6) | D1.9, D1.10, D7.5, D14.17 |
| Wine-side changes on an 8 Elite (AYN Odin 3), November 2026 | [fps/notes/gtav-translation-stack](../../research/fps/notes/gtav-translation-stack.md), "Wine-side changes on an 8 Elite (AYN Odin 3), November 2026" | nothing new: staged as YBD5, YBD6 and YBD8 | D13.3, L13.20 |
| ntsync-android wait-deadline overshoot (not a 30 fps lever; shown so nobody re-tests it for that purpose) | [fps/notes/gtav-translation-stack](../../research/fps/notes/gtav-translation-stack.md), "ntsync-android wait-deadline overshoot (not a 30 fps lever; shown so nobody re-tests it for that purpose)" | TUD29 | D4.14 |
| Candidate A/B items for GTA V, ranked by evidence | [fps/notes/gtav-translation-stack](../../research/fps/notes/gtav-translation-stack.md), "Candidate A/B items for GTA V, ranked by evidence" | nothing new: a ranked plan whose facts are held or staged (YBD4, YBD6, YBD8, VWD2) | D13.56, D13.3, L13.20, S13.4, D7.7, D1.9, D12.61, D14.21, D14.17, D17.28, S14.5, D4.14, D13.19, S13.2 |
| Levers | [fps/notes/gtav-translation-stack](../../research/fps/notes/gtav-translation-stack.md), "Levers" | TUD30; the rest is advice resting on lines held or staged | D13.56, L13.12, D13.3, D13.57, D17.21, D7.7, D12.24, D14.40, D17.28, D17.24 |
| Contradictions with the earlier reports | [fps/notes/gtav-translation-stack](../../research/fps/notes/gtav-translation-stack.md), "Contradictions with the earlier reports" | TUD31; items 2–9 are held or staged (YBD6, YBD7, YBD16) | D13.9, D1.9, D12.61, D15.28, D14.17, C14.5, D7.7, D13.56, D17.24 |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| TUD6 | — A search snippet links FSR and VSync settings to start-up crashes of GTA V Enhanced on a Steam Deck (ProtonDB); the report page was not opened, so device, settings and count are missing. | [lead] | report | [fps/notes/gap-gtav-enhanced](../../research/fps/notes/gap-gtav-enhanced.md), "Levers" | link 15; bears on D17.33 (frame scaling off at the first start); needs ProtonDB's report page |
| TUD7 | GameNative v1.4.1's settings text says In-Game Power Control is "enabled on tested devices: AYN Odin 3, Retroid Pocket 6/Nova", but its `DeviceGate.kt` lists only Retroid Pocket 6 and Retroid Pocket Nova as tested (an Odin 3 model constant is defined and not listed), and its comment says the list "decides the defaults a fresh profile starts with, never whether a feature is available" (`strings.xml` line 1258 and `DeviceGate.kt`, raw files at tag v1.4.1, read 4 Dec 2026). | [doc] | src | [fps/notes/gtav-gamenative-state](../../research/fps/notes/gtav-gamenative-state.md), "Verbatim quotes (25 words or fewer)" | link 17; agrees with D17.27 (the code: two Retroids); the app's text is wrong about the Odin 3, and Power Control stays reachable by hand on the Fold 7 |
| TUD9 | GameNative v1.4.1's FPS limiter with LSFG frame generation "Caps the base rate. On-screen rate is the cap times the LSFG multiplier." (`strings.xml` line 463, raw file at tag v1.4.1, read 4 Dec 2026): a 30 cap at 2x shows 60. | [doc] | src | [fps/notes/gtav-gamenative-state](../../research/fps/notes/gtav-gamenative-state.md), "Verbatim quotes (25 words or fewer)" | link 17; adds to D7.10 and S16.8: the 30 cap of C7.3 limits the game's own frames whatever the multiplier |
| TUD10 | GameNative v1.4.1 describes its LSFG frame generation as "Only known to work on Adreno 6xx and above" (`strings.xml`, `lsfg_description`, raw file at tag v1.4.1, read 4 Dec 2026). | [doc] | src | [fps/notes/gtav-gamenative-state](../../research/fps/notes/gtav-gamenative-state.md), "Verbatim quotes (25 words or fewer)" | link 17; adds to D7.10 (no Adreno 830 figure) |
| TUD11 | Android Authority (19 Aug 2026, read in an Internet Archive copy of 16 Nov 2026) says GameNative's CPU and GPU clock controls "work on Samsung Galaxy devices as well as AYN and Retroid handhelds"; its author saw the feature only on a Retroid Pocket G2 and does not say what a Galaxy phone can set. | [report] | report | [fps/notes/gtav-gamenative-state](../../research/fps/notes/gtav-gamenative-state.md), "Verbatim quotes (25 words or fewer)" | link 17; weaker than D17.45 (the one Samsung test, a Fold 8 Ultra) and TZD1 (staged; Samsung's SDK or nothing) |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|

## Corrections found

- GameNative v1.4.1's own settings text names the AYN Odin 3 among the devices with power control on by default, while its `DeviceGate.kt` lists only the two Retroids (TUD7); the code agrees with D17.27, so the text is the slip, not the chain.
- The translation note's claim 04 inferred that Extreme "should behave like Performance"; FEX at the pin confirms the two variables are defaults (TUD13, TUL1).
- The GameNative note's contradiction "v1.4.1 notes name 2611-gn-8" reads like the default; D1.14 already records that the notes mean the download list and that new containers on v1.4.1 get gn-7.
