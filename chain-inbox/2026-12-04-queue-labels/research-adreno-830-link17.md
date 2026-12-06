# research/adreno-830, link 17: the settings table and per-app ANGLE on Android 16

> **Slice:** `research-adreno-830-link17` · **Prefix:** `UT` · **Sections:** 3 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 3 of 3 data lines (marked `src` or `repo`)

The report's settings table holds nothing the chain lacks: every row is a STATE decision or a chain setting (S17.5, S17.7, C15.3, S18.x, S19.x). The ANGLE section adds how Android 16 decides on ANGLE per app, re-read in AOSP's `GraphicsEnvironment.java` (android16-release): a global all-apps switch first, then the per-app lists, then a platform allow-list; and if ANGLE is chosen with no ANGLE APK installed, Android assumes a system ANGLE exists. So on a phone without Samsung's ANGLE libraries the per-app setting could stop an OpenGL app from starting its renderer; the undo commands of S19.13 fix it.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| 5.1 The settings | [adreno-830/README](../../research/adreno-830/README.md), section 5.1 | nothing new: each row is a STATE decision or a chain setting (Wrapper with V30 D17.1; FPS limiter 30 C7.3; Max Device Memory 0 and BCn auto S17.5; DXVK 2.4.1-gplasync with the async cache S17.7; VKD3D 3.1 at 12_0 C15.3, C15.4; Banana Native's System driver and switches S18.3, S18.7; Dolphin 2609b, Vulkan, Default driver S19.1, S19.2; MSAA 1 D19.44; no One UI update C10.1) | D17.1, C7.3, S17.5, S17.7, C15.3, C15.4, S18.3, S18.7, S19.1, S19.2, D19.44, C10.1 |
| Cited Findings | [adreno-830/notes/platform-vendor-features](../../research/adreno-830/notes/platform-vendor-features.md), "Q6. ANGLE on Samsung: can the owner switch an app to it, and would it help?", under Cited Findings | UTD1, UTD2, UTD3; the switch disabled in code and the factory reset are D10.37 and D19.48, Ship of Harkinian's OpenGL ES 3.0 is L19.13, `angleInUse` is O19.6, Game Mode's empty ANGLE hook is staged as UPD6 | D10.37, D19.48, L19.13, O19.6 |
| Inferences | [adreno-830/notes/platform-vendor-features](../../research/adreno-830/notes/platform-vendor-features.md), "Q6. ANGLE on Samsung: can the owner switch an app to it, and would it help?", under Inferences | UTL1; the try and undo commands are S19.13, Dolphin's Vulkan backend S19.2, GameNative's Vulkan path D17.1 | S19.13, S19.2, O19.6 |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| UTD1 | Android 16 picks an app's GLES driver in this order (`queryAngleChoice`, `core/java/android/os/GraphicsEnvironment.java`, android16-release, lines 392–499): `angle_gl_driver_all_angle` set to 1 forces ANGLE for every app; else the per-app lists `angle_gl_driver_selection_pkgs` and `_values` (one value per package: `angle`, `native` or `default`), ignored whole ("Global.Settings values are invalid") if the two lists differ in length; else, behind the flag `enableAngleAllowList`, the platform's `config_angleAllowList`; else the system driver. The choice is skipped when the system GLES driver is ANGLE itself. | [doc] | src | [adreno-830/notes/platform-vendor-features](../../research/adreno-830/notes/platform-vendor-features.md), "Q6. ANGLE on Samsung: can the owner switch an app to it, and would it help?", under Cited Findings | link 19; adds to D19.48 and S19.13 (set both lists to one entry each) |
| UTD2 | When ANGLE is chosen, Android 16 first tries an ANGLE APK and otherwise sets up "system ANGLE" without checking that it exists ("System ANGLE always exists", `setupAngleFromSystem`, same file, lines 666–680). | [doc] | src | [adreno-830/notes/platform-vendor-features](../../research/adreno-830/notes/platform-vendor-features.md), "Q6. ANGLE on Samsung: can the owner switch an app to it, and would it help?", under Cited Findings | link 19; adds to D19.48 (whether Samsung ships ANGLE's libraries is unknown) and D19.47 (system GLES is Qualcomm's) |
| UTD3 | Android 16 loads an ANGLE debug package only for a debuggable app or a debuggable device (`getAngleDebugPackage` returns nothing otherwise; same file, lines 527–535); the per-app selection itself has no such check. | [doc] | src | [adreno-830/notes/platform-vendor-features](../../research/adreno-830/notes/platform-vendor-features.md), "Q6. ANGLE on Samsung: can the owner switch an app to it, and would it help?", under Cited Findings | link 19; a retail Fold 7 cannot side-load a newer ANGLE for Ship of Harkinian or Dolphin (L10.18: only F7 builds can be made debuggable) |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|
| UTL1 | If the Fold 7 has no ANGLE libraries, putting Ship of Harkinian on `angle` most likely stops its OpenGL ES renderer at start, as Android assumes system ANGLE exists; the choice is read when the app's process starts, so S19.13's delete commands and a restart of the app undo it. Try it only for a visible glitch (O19.6), never with `angle_gl_driver_all_angle`. | UTD1, UTD2, D19.48, S19.13, O19.6 | link 19 (S19.13) |

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|

## Corrections found

None.
