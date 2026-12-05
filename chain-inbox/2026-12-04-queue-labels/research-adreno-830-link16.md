# research/adreno-830, link 16: the horizon note on Android 17 QPR3 and the custom-driver crash

> **Slice:** `research-adreno-830-link16` · **Prefix:** `UW` · **Sections:** 1 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 0 of 3 data lines (marked `src` or `repo`)

The crash itself, GameNative's fix and where it ships are in the chain (D4.37, D7.29, D16.5, L10.5), and the QPR3 beta dates, the app-by-app fixes and QPR3's expected stable date are staged (UED25 to UED27, TTD15, TTD18). What is left is context: Google's December quarterly release reached Pixels on 1 Dec 2026 with security features and no graphics change named, and a search snippet says Android 17 lets an app ask for ANGLE in its manifest, which nobody here has read on the page.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| Cited Findings | [adreno-830/notes/horizon](../../research/adreno-830/notes/horizon.md), "3. Google and Android 17: graphics changes, QPR3 and the custom-driver crash", under Cited Findings | UWD1, UWD2, UWD3; the QPR3 betas are staged as UED25, the fixes app by app as UED26 and TTD15, QPR3's stable date as UED27, QPR2's 10 Nov date as TTD18 | D4.37, D7.29, D16.5, D12.5, D19.35, L10.5 |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| UWD1 | Google's December Android Drop (Android 17's December quarterly release) reached Pixels on 1 Dec 2026 (9to5Google, 1 Dec 2026). | [report] | report | [adreno-830/notes/horizon](../../research/adreno-830/notes/horizon.md), "3. Google and Android 17: graphics changes, QPR3 and the custom-driver crash", under Cited Findings | link 10; context for L10.5 (Pixels first; Samsung has its own schedule) |
| UWD2 | Google: "These Advanced Protection features are rolling out now to Android 17 devices that receive the December quarterly platform release" (Google security blog, Dec 2026); no graphics change is named. | [vendor] | report | [adreno-830/notes/horizon](../../research/adreno-830/notes/horizon.md), "3. Google and Android 17: graphics changes, QPR3 and the custom-driver crash", under Cited Findings | link 10; nothing in it bears on the GPU or the driver loader |
| UWD3 | From a search snippet of Android's "About ANGLE" page (page not opened): "In Android 17 and higher developers can add a metadata flag in the application's manifest to request ANGLE as the GLES driver. This isn't a guarantee ANGLE will be used." Needs the page read and the flag's name confirmed. | [lead] | report | [adreno-830/notes/horizon](../../research/adreno-830/notes/horizon.md), "3. Google and Android 17: graphics changes, QPR3 and the custom-driver crash", under Cited Findings | link 19; adds to D19.48 (on Android 16 only the per-app adb settings route exists); the phone runs Android 16 |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|

## Corrections found

None in this section; the note's ACNH-Universal quote is corrected by its verification (horizon-23), already recorded beside UED26.
