# Link 18, continued: Banana Native, the app: lineage, settings, licence, the key change

The rest of [link 18](18-banana-native.md), whose own file reached its budget on 8 December 2026. Its lines belong to link 18 and number on from that file's (`python3 kit/f7.py chain next 18`); the two files are one link, read in order. `f7 chain link 18` shows both.

## Data

| ID | Fact | Label | Source |
|---|---|---|---|
| D18.51 | The pipeline warm-up finished on this install: `prewarm: 3286 of 3476 pipeline keys in 4.7 s` (3 Dec), `in 3.5 s` (run A, 4 Dec); no `took … ms (prewarm)` line in either | [F7] (the owner's phone) | [4 Dec runs](../research/12-fold7-heat-fix/runs-2026-12-04/data.md), "Warm-up, charging and rest"; [warm-up log](../research/12-fold7-heat-fix/logs/2026-12-03-204735-fold7-oot-title-warmup.log), line 501; [run A log](../research/12-fold7-heat-fix/logs/2026-12-04-013335-fold7-oot-run-a.log), line 460 |
| D18.52 | The game page's Share log sends only the newest log; older logs are read with `adb shell ls` and `adb pull` in `/sdcard/Android/data/dev.nxnative.android.f7/files/logs/` | [F7] (the owner's phone) | [4 Dec runs](../research/12-fold7-heat-fix/runs-2026-12-04/data.md), "Other" |
| D18.53 | The memory-map budget in the stored 1 Dec 23:30 session (F7 test build `775548b`, the arena on, started at thermal status 4): at 95 s 31,694 lines, 31,063 real maps once the 631 pad lines are out (47.4 % of 65,530), 18,271 of the lines inside the game's guest block and 3,613 `/kgsl-3d0` maps; the arena held 2,236 blocks and had refused none, at about two maps a block about 4,500 maps saved [inferred]; one area load cost about 4,500 maps in 7 s. Arena blocks a live pipeline: 0.63–0.68 while prewarm built pipelines, 1.13–1.19 after an area load. D7.23's "about 2.6 a pipeline" is an AYN Odin 3's count of object-scope blocks on driver 512.800.72, measured another way. Which driver object owns the kgsl maps is open | [F7] (the owner's phone); [8E] (AYN Odin 3); [inferred] (the maps saved) | [memory-maps 03](../research/memory-maps/03-the-fold-7-map-budget.md), section 1; the same, section 3; [memory-maps 01](../research/memory-maps/01-why-the-maps-fill.md), section 4; the same, section 5 |
| D18.54 | Banana Native merged #846, "vk_android: Keep GPU clock up is the floor only on host-DCVS KGSL", and #845, an Ocarina document comparing Turnip R3 with Banners-AIO on an AYN Odin 3 Ultra, on 7 Dec; only their titles were read (git.eden-emu.dev does not answer from here). Neither is in v0.3.54 or the F7 builds | [doc] (titles only) | https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/846 and /pulls/845; [DIGEST](../research/pool/DIGEST.md), "7 December 2026" |

## Logic

| ID | From | Therefore |
|---|---|---|
| L18.19 | D18.51 | The warm-up is done on this install: compiles were not a heat source in runs A and E, and stay out of later runs until the cache is lost (a new driver build, a reinstall) |

## Open items: the data still missing

| ID | The missing data | How to get it | Needs | We expect | It decides |
|---|---|---|---|---|---|
| O18.9 | Which threads Banana Native puts in its ADPF hint session | Log the thread IDs at the session's creation in an F7 build | an F7 build change | Unknown: the pace lines show the session's target (`ADPF present period against 50.0 ms`), not its threads; an encoder outside it would get no help from the power HAL (D4.11) [inferred] | C5.19: whether the power HAL can raise the encoder's cluster at all |
| O18.10 | What #846 changes in Keep GPU clock up on a host-DCVS kernel, and #845's R3 and Banners-AIO figures for Ocarina (AYN Odin 3 Ultra) | Read both merged pull requests at git.eden-emu.dev; check that F7 patch 0005 (D18.46) does not conflict with #846 before any pick or the next release | desk | #846: on this kernel the setting holds only a floor, not the top clock, so it adds less heat [inferred from its title]; #845: both Turnips behind the system driver (L3.15) | C5.2, D18.46, C3.1 |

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
