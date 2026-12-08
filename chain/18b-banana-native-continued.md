# Link 18, continued: Banana Native, the app: lineage, settings, licence, the key change

The rest of [link 18](18-banana-native.md), whose own file reached its budget on 8 December 2026. Its lines belong to link 18 and number on from that file's (`python3 kit/f7.py chain next 18`); the two files are one link, read in order. `f7 chain link 18` shows both.

## Data

| ID | Fact | Label | Source |
|---|---|---|---|
| D18.51 | The pipeline warm-up finished on this install: `prewarm: 3286 of 3476 pipeline keys in 4.7 s` (3 Dec), `in 3.5 s` (run A, 4 Dec); no `took … ms (prewarm)` line in either | [F7] (the owner's phone) | [4 Dec runs](../research/12-fold7-heat-fix/runs-2026-12-04/data.md), "Warm-up, charging and rest"; [warm-up log](../research/12-fold7-heat-fix/logs/2026-12-03-204735-fold7-oot-title-warmup.log), line 501; [run A log](../research/12-fold7-heat-fix/logs/2026-12-04-013335-fold7-oot-run-a.log), line 460 |
| D18.52 | The game page's Share log sends only the newest log; older logs are read with `adb shell ls` and `adb pull` in `/sdcard/Android/data/dev.nxnative.android.f7/files/logs/` | [F7] (the owner's phone) | [4 Dec runs](../research/12-fold7-heat-fix/runs-2026-12-04/data.md), "Other" |

## Logic

| ID | From | Therefore |
|---|---|---|
| L18.19 | D18.51 | The warm-up is done on this install: compiles were not a heat source in runs A and E, and stay out of later runs until the cache is lost (a new driver build, a reinstall) |

## Where the detail is

| ID | Topic | Read | What is there |
|---|---|---|---|
| M18.1 | Report 13 in short | [13/README](../research/13-banana-native/README.md) | Status box, findings, caveats |
| M18.2 | Release history | [13/01](../research/13-banana-native/01-identity-and-history.md), section 1.2 | Every release to v0.3.55-preview |
| M18.3 | The key change | [13/04](../research/13-banana-native/04-setup-guide.md), section 4.1 | v0.3.54's hash, the steps |
| M18.4 | Drivers for the Adreno 830 | [13/04](../research/13-banana-native/04-setup-guide.md), section 4.4 | The driver table |
| M18.5 | Every setting and its path | [objects 03](../research/objects/03-settings-profile.md), section 1 | The menu map, defaults, advice |
| M18.6 | First run and the warm-up | [objects 03](../research/objects/03-settings-profile.md), section 6 | The first start, the warm-up |
| M18.7 | Compatibility list | [13/05](../research/13-banana-native/05-compatibility.md), section 5.1 | Each game's status, version and figures |
| M18.8 | Troubleshooting | [13/08](../research/13-banana-native/08-troubleshooting.md), section 8 | Symptoms with cause and fix |
| M18.9 | Publishing an F7 APK | [study 06](../research/13-banana-native/design-patterns-and-engines/06-licensing-and-legal.md), "Compliance checklist" | What a release carries, and never |
| M18.10 | The study's next steps | [study](../research/13-banana-native/design-patterns-and-engines/README.md), "What to do next" | The rebase, licence, launch contract, in order |
| M18.11 | Installing the F7 build | [F7 README](../banana/README.md), "Install" | Fetch, sign and install over the last build |
| M18.12 | What the F7 build adds | [F7 README](../banana/README.md), "What this build adds" | Each patch and pick, and why |
| M18.13 | Panel, floor, presentation | [Adreno 830](../research/adreno-830/README.md), section 4.3 | The 30 fps vote, floor, pre-rotation, panel routes |
