# Link 18, continued: Banana Native, the app: lineage, settings, licence, the key change

The rest of [link 18](18-banana-native.md), whose own file reached its budget on 8 December 2026. Its lines belong to link 18 and number on from that file's (`python3 kit/f7.py chain next 18`); the two files are one link, read in order. `f7 chain link 18` shows both.

## Data

| ID | Fact | Label | Source |
|---|---|---|---|
| D18.51 | The pipeline warm-up finished on this install: `prewarm: 3286 of 3476 pipeline keys in 4.7 s` (3 Dec), `in 3.5 s` (run A, 4 Dec); no `took … ms (prewarm)` line in either | [F7] (the owner's phone) | [4 Dec runs](../research/12-fold7-heat-fix/runs-2026-12-04/data.md), "Warm-up, charging and rest"; [warm-up log](../research/12-fold7-heat-fix/logs/2026-12-03-204735-fold7-oot-title-warmup.log), line 501; [run A log](../research/12-fold7-heat-fix/logs/2026-12-04-013335-fold7-oot-run-a.log), line 460 |
| D18.52 | The game page's Share log sends only the newest log; older logs are read with `adb shell ls` and `adb pull` in `/sdcard/Android/data/dev.nxnative.android.f7/files/logs/` | [F7] (the owner's phone) | [4 Dec runs](../research/12-fold7-heat-fix/runs-2026-12-04/data.md), "Other" |
| D18.53 | The memory-map budget in the stored 1 Dec 23:30 session (F7 test build `775548b`, the arena on, started at thermal status 4): at 95 s 31,694 lines, 31,063 real maps once the 631 pad lines are out (47.4 % of 65,530), 18,271 of the lines inside the game's guest block and 3,613 `/kgsl-3d0` maps; the arena held 2,236 blocks and had refused none, at about two maps a block about 4,500 maps saved [inferred]; one area load cost about 4,500 maps in 7 s. Arena blocks a live pipeline: 0.63–0.68 while prewarm built pipelines, 1.13–1.19 after an area load. D7.23's "about 2.6 a pipeline" is an AYN Odin 3's count of object-scope blocks on driver 512.800.72, measured another way. Which driver object owns the kgsl maps is open | [F7] (the owner's phone); [8E] (AYN Odin 3); [inferred] (the maps saved) | [memory-maps 03](../research/memory-maps/03-the-fold-7-map-budget.md), section 1; the same, section 3; [memory-maps 01](../research/memory-maps/01-why-the-maps-fill.md), section 4; the same, section 5 |
| D18.54 | Banana Native merged #846, "vk_android: Keep GPU clock up is the floor only on host-DCVS KGSL", and #845, an Ocarina document comparing Turnip R3 with Banners-AIO on an AYN Odin 3 Ultra, on 7 Dec; only their titles were read (git.eden-emu.dev does not answer from here). Neither is in v0.3.54 or the F7 builds | [doc] (titles only) | https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/846 and /pulls/845; [DIGEST](../research/pool/DIGEST.md), "7 December 2026" |
| D18.55 | The F7 build's packer stage is copied, not built: `banana/pins.env` takes the official v0.3.54 APK from upstream's own server (OFFICIAL_APK_URL, its SHA-256 pinned) and reuses its packer libraries, "embedded Python, the shader translator, SPIRV-Tools, zbic, Capstone", as the build's stage, "because nothing in picks.tsv or patches/ changes them"; `stage_from_apk.py` copies libpython3.14.so, libnxpack.so, libzbicdec.so, libcra.so, libdmsh_xlate.so and libSPIRV-Tools-shared.so and a Python home out of it. The upstream tree, too, comes from upstream's server (BANANA_REPO, BASE_COMMIT). The study's compliance checklist names no part of the stage | [doc] | [pins.env](../banana/pins.env), lines 5–15; [stage_from_apk.py](../banana/scripts/stage_from_apk.py), lines 24–25; [study 06](../research/13-banana-native/design-patterns-and-engines/06-licensing-and-legal.md), "Compliance checklist" |
| D18.56 | GPLv3, section 1: the Corresponding Source is "all the source code needed to generate, install, and (for an executable work) run the object code and to modify the work, including scripts to control those activities". Section 6: "Regardless of what server hosts the Corresponding Source, you remain obligated to ensure that it is available for as long as needed to satisfy these requirements." Permissive parts shipped as binaries keep their notices: Python's licence, Apache-2.0's licence and NOTICE for SPIRV-Tools, the BSD notice for Capstone. Banana Native's first GitHub home is gone ("dead since GitHub suspended the previous account") | [doc] (the GPLv3 text; general information, not legal advice); [doc] (Banana Native's hand-over notes, for the GitHub home) | GNU GPL version 3, sections 1 and 6 (gnu.org); [FPS note, Banana Native's state](../research/fps/notes/ocarina-banana-state.md), row banana-state-02; [audit 02](../audit/2026-12-03/02-ocarina-runner-banana.md), finding 4 |

## Logic

| ID | From | Therefore |
|---|---|---|
| L18.19 | D18.51 | The warm-up is done on this install: compiles were not a heat source in runs A and E, and stay out of later runs until the cache is lost (a new driver build, a reinstall) |

## Open items: the data still missing

| ID | The missing data | How to get it | Needs | We expect | It decides |
|---|---|---|---|---|---|
| O18.1 | The panel's refresh rate in play under the F7 build, on each screen | Run A's log (patch 0010's live reading) and Developer options › Show refresh rate | adb, game running; rides on run A | Near 30 Hz mostly, with returns to about 120 Hz as on 1 Dec; whether touch causes them: no basis | S18.11, L18.10: whether a panel route is needed, and which first |
| O18.2 | **Answered by D18.51 (3 Dec):** the end line came at the 3 Dec start, `prewarm: 3286 of 3476 pipeline keys in 4.7 s`, the cache filled by the earlier sessions; how many starts it took is not in the record. A finished warm-up: the end line `prewarm: N of M pipeline keys in X s` (N can stay below M, D18.44) | On a cool phone with DM_VK_PREWARM=0 taken out, stay at the title screen; Share log after each start | phone; a computer to read the log | Several starts (D5.29), reaching status 2 within minutes; how long: no basis. Partly held: it took the starts of 1–3 Dec, "several"; whether it reached status 2 was not read (the 3 Dec start was at the title screen). | C5.8, S18.12, B18.4: when run A can start |
| O18.3 | The 2 Dec build 4 log beyond heat: floor lines, mesh-arena overflows, skipped draws, flips, the live panel reading, the heat-at-start line, how it ended | The owner shares the file; `python3 kit/f7.py heat log <file> --table`, then those lines | owner (the log file) | KGSL floor 0 % in menus and 100 % in play, 0–2 overflows | C5.9, L6.2, D18.31: whether build 4's fixes behaved as built |
| O18.4 | Why the app stopped after a session | `adb shell dumpsys activity exit-info dev.nxnative.android.f7` right after it | adb | A user exit, or a memory kill like the 08:05 session of 1 Dec [inferred] | L7.8: whether memory, not heat, ends sessions |
| O18.5 | The manifest's A/B tests: gpu-clock, cap and driver (arm B Turnip; the newer reports name 891.14 or 891.17 for speed, O12.10); cave-walls rides on O9.3 | One pair of cool-start runs per test, after run A | phone, cool start, game running | gpu-clock: no gain in play, more heat in menus [inferred]; cap: 20 holds outdoors; driver: Turnip about 20 % slower, after a warm-up session | C5.2, C7.1, C18.1, S18.7: whether the standing settings stay |
| O18.6 | **Partly answered by D18.27 (3 Dec):** it ran on through one unfold. Still open: shape, a fold, glitches | Fold and unfold once in a light scene, note the shape and any glitch, Share log | phone, game running | It keeps running in the shape read at the start; glitches: no basis. Partly held: it ran on through one unfold; shape unread | S18.4, B18.11: whether the fold-aware build is needed |
| O18.7 | **Partly answered by D18.50 (3 Dec):** Banana Native takes `-e game` or `-e title_id` on its .Launch alias. Open: whether that, and Dolphin's two forms (the kit's `--es AutoStartFile`; ES-DE's TvMainActivity with a content URI: D4.25), start a game here | `adb shell am start` with each form | adb | Banana Native: no documented extra, though v0.1.1 lists front-end launch (ES-DE, Daijisho, Pegasus) [lead]; Dolphin: documented through ES-DE, untested here. Failed for Banana Native: its FRONTENDS.md documents both extras (D18.50). | B4.1, B4.4: whether the launch contract needs a patch in each app |
| O18.8 | **Answered by D18.48 (desk read, 3 Dec).** lsfg-vk's own licence (MIT or GPL, by source); the pack key and the driver gate are answered (D18.35, D18.12) | Read lsfg-vk's repository and its licence file | reading | no basis | B18.1: how its notice states lsfg-vk's licence |
| O18.9 | Which threads Banana Native puts in its ADPF hint session | Log the thread IDs at the session's creation in an F7 build | an F7 build change | Unknown: the pace lines show the session's target (`ADPF present period against 50.0 ms`), not its threads; an encoder outside it would get no help from the power HAL (D4.11) [inferred] | C5.19: whether the power HAL can raise the encoder's cluster at all |
| O18.10 | What #846 changes in Keep GPU clock up on a host-DCVS kernel, and #845's R3 and Banners-AIO figures for Ocarina (AYN Odin 3 Ultra) | Read both merged pull requests at git.eden-emu.dev; check that F7 patch 0005 (D18.46) does not conflict with #846 before any pick or the next release | desk | #846: on this kernel the setting holds only a floor, not the top clock, so it adds less heat [inferred from its title]; #845: both Turnips behind the system driver (L3.15) | C5.2, D18.46, C3.1 |

## Where the sources disagree

- **Is Turnip as fast as the system driver, and which driver for the later A/B?** D18.10, D18.13, D3.1, O18.5, L3.22, L12.16. Not on this chip: 'on both drivers' means both run it; same-chip pairs put Turnip 1.14–2.2× behind (the wiki: 1.5–2×, D3.7). For the A/B the manifest and the objects study say Turnip, the newer Adreno 830 report and L3.22 891.14 or 891.17; C18.1 follows them, keeping Turnip for Qualcomm-only faults (L12.16).
- **Aspect ratio and Background pipelines: report 13 or the objects study?** D18.22, D18.26, D18.43. Report 13 says 10:9 inside and pipelines on; the newer objects study says 16:9 and, for pictures only, pipelines off once warm. This link follows the study (L18.6).
- **Does the cap's GPU floor save heat?** D18.23, D18.24. Not on this kernel, where the floor is the top clock; patch 0005 makes it follow the frame (D5.27).
- **Full vegetation: off, as Recommended sets it, or on?** D18.12, C6.2. Off leaves seven plant groups out (D6.9); the objects study turns it on for pictures ('costs little'; no measurable difference in the manifest, Adreno 840). On for pictures (C6.2), off for an outdoor frame-rate session (the objects README).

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

## Changed by later links

Link 10 settles B18.10's toolchain, r30 (D10.52, D10.53), and partly answered O18.6 (the 23:30 log). D3.21, D7.33 and D7.34 partly replaced D18.9, D18.30 and D18.47.
