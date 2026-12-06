# expert/dolphin, link 19 (queued under link 17, part 3): Dolphin's game defaults, host settings table, frame-time log, release contents and the AI limits

> **Slice:** `expert-dolphin-link17-03` · **Prefix:** `QP` · **Sections:** 15 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 8 of 11 data lines (as staged: 13 of 20) (src; 1 more at repo)

> **Folded into the chain on 6 Dec 2026:** QPD1 is chain D19.124, QPD3 is chain D19.125, QPD4 is chain D19.90, QPD6 is chain D19.126, QPD8 is chain D19.121, QPD10 is chain D19.127, QPD11 is chain D19.128, QPD12 is chain D19.115, QPD14 is chain D19.129, QPD15 is chain D19.130, QPD17 is chain D19.131, QPD19 is chain D19.132; QPL1 is L19.30, QPL2 is L19.32, QPO1 is O19.13; QPD2 was folded as D26.40 and QPD9 as D26.36, both removed at the first check as held by D19.80 (with O19.12) and D19.250; QPD5 is held by D19.16 and QPD13 by D19.2 (its SDK 37 and NDK 30 half is cited from M26.3); QPD7, QPD16 and QPD20 are cited from M26.2 and M26.4; QPD18 is L19.34; the pull request numbers 14928 and 14943 and the 4 Oct date of `6103e4f5` in QPD12 are not in the expert notes and were left out (D19.115). Sections "How to change it", "Terms", "Not covered", 2 (Map), 3.8 and 4 staged nothing new and are cited from M26.2 and M26.4.

Dolphin's host-settings table, its frame-time file and its release history, re-read at the pinned tree (`44f6a703cbf2`). All lines belong to link 19 (Dolphin), not to link 17. The finding that matters most for NFL Street's floor test: Dolphin's "Log Render Time to File" writes `User/Logs/render_times.txt` (the menu text says `render_time.txt`), overwrites it at the first frame of each run, and is the most direct frame-time source on the phone. Also: on Android `PrecisionFrameTiming` is off by default and not in the menus; the NEON texture decoder and the ARM64 vertex loader were merged on 31 Oct 2026, after 2609, so 2609b most likely lacks them; and Dolphin's `AGENTS.md` (10 Nov 2026) forbids AI changes to emulated behaviour and requires 🤖 in every commit message and pull-request title.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| 8. How a default for a game gets into the tree | [expert/dolphin/08](../../expert/dolphin/08-config-and-game-inis.md), section 8 | QPD1 | D19.53, D19.55 (GN7.ini) |
| 9. Settings for host performance and host graphics | [expert/dolphin/08](../../expert/dolphin/08-config-and-game-inis.md), section 9 | QPD2–QPD5 | D19.9, D19.16 (OpenGL first on Android), QOD7 (slice `expert-dolphin-link17-02`); QJD5, QJD7, QJD11 (slice `expert-dolphin-link5`: PrecisionFrameTiming and audio, restated in QPD2, QPD3) |
| 11. Command line, movies, NetPlay and Android | [expert/dolphin/08](../../expert/dolphin/08-config-and-game-inis.md), section 11 | QPD6 | — |
| How to change it | [expert/dolphin/08](../../expert/dolphin/08-config-and-game-inis.md), "How to change it" | nothing new: the recipe for adding a setting, restated in 11 §3.1 (QPD13) | — |
| Terms | [expert/dolphin/08](../../expert/dolphin/08-config-and-game-inis.md), "Terms" | nothing new: definitions of layer, location, Info, game INI | — |
| Not covered | [expert/dolphin/08](../../expert/dolphin/08-config-and-game-inis.md), "Not covered" | QPD7 | — |
| 11. Performance investigation on the host | [expert/dolphin/09](../../expert/dolphin/09-testing-debugging-tools.md), section 11 | QPD8–QPD11 | QND39 (the frame-time switch) |
| How to change it | [expert/dolphin/09](../../expert/dolphin/09-testing-debugging-tools.md), "How to change it" | nothing new: exemplars for tests and logging, no Fold 7 bearing | — |
| 5. Per release: notable changes between tags | [expert/dolphin/10](../../expert/dolphin/10-bleeding-edge-2026.md), section 5 | QPD12, QPD13 | D19.7 (2609b's date), S19.1 (2609b or newer) |
| 2. Map | [expert/dolphin/11](../../expert/dolphin/11-recipes-and-pitfalls.md), section 2 | nothing new: an index of the recipes | — |
| 3.1 A configuration setting, end to end | [expert/dolphin/11](../../expert/dolphin/11-recipes-and-pitfalls.md), section 3.1 | QPD14, QPD15 | — |
| 3.8 A desktop UI fix | [expert/dolphin/11](../../expert/dolphin/11-recipes-and-pitfalls.md), section 3.8 | nothing new: desktop Qt fixes; Dolphin for Android has no Qt | — |
| 4. A taxonomy of host-side bugs, 2025–2026 | [expert/dolphin/11](../../expert/dolphin/11-recipes-and-pitfalls.md), section 4 | QPD16 | — |
| 6. Requests an AI must decline | [expert/dolphin/11](../../expert/dolphin/11-recipes-and-pitfalls.md), section 6 | QPD17–QPD19 | — |
| The files | [expert/dolphin/README](../../expert/dolphin/README.md), "The files" | QPD20 | M19.1–M19.10 (the link's map) |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| QPD2 | `PrecisionFrameTiming` defaults to false on Android ("disabled by default on Android for concern of increased power usage while on battery. It is also not yet exposed in the UI on Android"), true elsewhere (`MainSettings.cpp`) | [doc] | src | [expert/dolphin/08](../../expert/dolphin/08-config-and-game-inis.md), section 9 | link 19, link 7: an untested pacing A/B through the game INI, at a power cost |
| QPD4 | Dual Core's default was changed to off in `ee68efee` (27 Jul 2025, "Config: Change default value for Dual Core from enabled to disabled"), with Android kept on (`DEFAULT_CPU_THREAD`) | [doc] | src | [expert/dolphin/08](../../expert/dolphin/08-config-and-game-inis.md), section 9 | link 19: with QND3; a desktop guide's "dual core off" is not Android's default |
| QPD5 | On Android the backend list puts OpenGL first ("On Android, we prefer OpenGL over Vulkan due to OpenGL supporting more features.", `VideoBackendBase.cpp` at the pin) | [doc] | src | [expert/dolphin/08](../../expert/dolphin/08-config-and-game-inis.md), section 9 | link 19: confirms D19.16 at master |
| QPD7 | Nothing in the expert config note was measured on the Fold 7 | [doc] | report | [expert/dolphin/08](../../expert/dolphin/08-config-and-game-inis.md), "Not covered" | link 19 |
| QPD8 | `PerformanceMetrics` writes frame intervals to `render_times.txt` and field intervals to `vblank_times.txt` in User/Logs, one value per line in milliseconds with eight decimals, flushed per line (`std::endl`); the stream opens with `std::ios_base::out`, so each run overwrites the last file (`PerformanceTracker.cpp`, `PerformanceMetrics.h`) | [doc] | src | [expert/dolphin/09](../../expert/dolphin/09-testing-debugging-tools.md), section 11 | link 19, link 7: copy the file off the phone after each session |
| QPD9 | The menu descriptions on Android (`log_render_time_to_file_description`) and desktop (`AdvancedWidget.cpp`) both say `User/Logs/render_time.txt`; the code writes `render_times.txt` | [doc] | src | [expert/dolphin/09](../../expert/dolphin/09-testing-debugging-tools.md), section 11 | link 19: the kit should pull `render_times.txt` |
| QPD12 | The NEON texture decoder (`97b33a25`, pull request 14928) and the ARM64 vertex loader (`47075151`, pull request 14943) were merged on 31 Oct 2026, after the 2609 tag (23 Sep); `6103e4f5` (4 Oct, `TextureDecoder_ARM64.cpp`) is part of the first. 2609b is a hotfix release of 2609, so it most likely lacks both; development builds after 31 Oct carry them | [doc] | src | [expert/dolphin/10](../../expert/dolphin/10-bleeding-edge-2026.md), section 5 | link 19: answers QND33's open question (most likely no); a 2609b against a recent development build A/B would show them on the Fold 7 |
| QPD13 | The Adreno TEV workaround (`4ba37f1d`, 1 Oct 2026) is in 2609b as a hotfix ("the Adreno colour fix"); 2609 also brought Android SDK 37 and NDK 30 (`990b4212`, merged 13 Jul 2026) | [doc] | src | [expert/dolphin/10](../../expert/dolphin/10-bleeding-edge-2026.md), section 5 | link 19: with D19.13 and S19.1 |
| QPD16 | In the expert's sample of 60 host-side fixes from 2025–2026, eight are Android lifecycle and API-level bugs (among them `c3be0495` and `480968f0`) and eight are graphics API or driver bugs (among them `4ba37f1d`) | [doc] | report | [expert/dolphin/11](../../expert/dolphin/11-recipes-and-pitfalls.md), section 4 | link 19 |
| QPD18 | The expert's list of requests to decline for Dolphin: fixing a game's emulated behaviour, explaining the console's hardware, writing a game INI fix or patch, porting a shader-generator workaround, opening a pull request or replying to a reviewer, dropping the 🤖 | [inferred] | report | [expert/dolphin/11](../../expert/dolphin/11-recipes-and-pitfalls.md), section 6 | link 19: the kit's GN7E69.ini sets host settings only (D19.37); a game INI with patches or codes would be out of bounds for a session |
| QPD20 | The expert Dolphin notes are eleven files (01 tree and build to 11 recipes), each with a "read it when" line; 06 and 07 cover a lost picture or restart after a fold | [doc] | repo | [expert/dolphin/README](../../expert/dolphin/README.md), "The files" | link 19: belongs in the link's map (M19) |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|

## Corrections found

- Dolphin's own menu text for Log Render Time to File (Android and desktop) names `render_time.txt`; the file is `render_times.txt` (QPD9). An upstream string error, not a chain contradiction.
