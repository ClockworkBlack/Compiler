# research, link 1: reports 05 and 06 on the Switch 2 recompiles, the day-one plan and the legal notes

> **Slice:** `research-link1` · **Prefix:** `KF` · **Sections:** 6 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 4 of 8 data lines (marked `src` or `repo`)

The most important finding, re-read in Anka Native's own README: on its one 12 GB test phone (POCO F8 Pro) the RAM saver brought Ocarina's total memory use to 9.6 GB, and the README warns that Android may close the game after a long session on 12 GB. HeyListen, the fastest PC port, needs the same AVX2, 16 GB and mesh-shader PC as Hookshot (its README, re-read). The release list, the Hookshot requirements and the takedowns are mostly held (D2.15, D2.16, D3.5, D2.21); the day-one estimate is D2.4. The measurement plans (report 05 section 7) and the tool's architecture (report 06 section 6.1) are method only. Hookshot's own repository is gone (staged PD17), so its "about 10 GB a run" could not be re-read.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| 2.3 The Switch 2 remake recompiles | [05-day-one-system-for-new-recompilations](../../research/05-day-one-system-for-new-recompilations.md), section 2.3 | KFD1, KFD2, KFD3, KFD4; Anka's hour-long on-phone Prepare is staged as UZD25; the Hookshot requirements, Anka's and OoT Native's frame rates and the frame-generated press figure are held | D2.15, D2.16, D3.5, D3.3, D3.1, D3.4, D3.10 |
| 3.3 Day-one expectation for a recompile released next month (estimate) | [05-day-one-system-for-new-recompilations](../../research/05-day-one-system-for-new-recompilations.md), section 3.3 | nothing new: held in D2.4 (the Linux x64 and macOS rows are estimates of no use to the phone) | D2.4 |
| 4f. Anything newer or better | [05-day-one-system-for-new-recompilations](../../research/05-day-one-system-for-new-recompilations.md), "4f. Anything newer or better"f | KFD5, KFD6, KFD7 | C1.10 (streaming) |
| 7. Measurement plan | [05-day-one-system-for-new-recompilations](../../research/05-day-one-system-for-new-recompilations.md), section 7 | nothing new: method only; its one figure (RT64 compiles 11–28 s on Android) is held in D2.14 | D2.14 |
| 6.1 Architecture changes to report 05's tool | [06-switch-2-games-natively-alongside-windows-stack](../../research/06-switch-2-games-natively-alongside-windows-stack.md), section 6.1 | nothing new: design only (path kinds, classifier and selector rules); the ladder's GameNative Proton rebuild is held | C2.3, D16.1 |
| 8. Legal and repository hygiene (general information, not legal advice) | [06-switch-2-games-natively-alongside-windows-stack](../../research/06-switch-2-games-natively-alongside-windows-stack.md), section 8 | KFD8; Nintendo's notices of 6 Nov and Hookshot's move are held | D2.21, D1.18, D4.23 |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| KFD1 | PC ports of the Switch 2 Ocarina as report 05 listed them on 30 Nov 2026: NX2navi's last version v0.12.0 (15 Nov 2026), after which it merged into Triforce (GPL-3.0); Ocarina Recomp (sostenesfreitas) v0.3.4 (11 Nov 2026), its standalone builds paused in favour of Hookshot; HeyListen v0.4.4-rc2 (28 Nov 2026), Windows and Linux. Read from the projects' trackers and wiki, not re-read here. | [report] | report | [05-day-one-system-for-new-recompilations](../../research/05-day-one-system-for-new-recompilations.md), section 2.3 | link 2; adds to D3.5 (Hookshot v3.0.1, Longshot v3.2.0) |
| KFD2 | HeyListen (Sacrappy/HeyListen, README on its main branch, read 5 Dec 2026) is a performance fork of Hookshot for Windows 10/11 and Linux (an AppImage since v0.3.2); it needs a CPU with AVX2, 16 GB of RAM or more, and a GPU with Vulkan 1.3 and mesh shaders (12 GB of VRAM recommended); it was tested on NVIDIA RTX cards only. So it runs on the phone no better than Hookshot. | [doc] | src | [05-day-one-system-for-new-recompilations](../../research/05-day-one-system-for-new-recompilations.md), section 2.3 | link 2; adds to D2.15 and D3.5 (the same PC-only needs) |
| KFD3 | Anka Native 0.3.0 (EddizEge/AnkaNative, README on its main branch, read 5 Dec 2026), on its one test phone, a 12 GB POCO F8 Pro (Adreno 830, Turnip): with the RAM saver on (the game's ⋯ › Game settings › RAM saver) Ocarina's total RAM use dropped to 9.6 GB; without it "Android may close the game in heavy areas", and the README's known problems add that on 12 GB phones Android may close it "after a long session or in a heavy area". | [8E] (POCO F8 Pro) | src | [05-day-one-system-for-new-recompilations](../../research/05-day-one-system-for-new-recompilations.md), section 2.3 | link 3; adds to D3.10 (about 10 of 10.9 GiB in use) and D3.11 |
| KFD4 | A lovegame.space news page (Nov 2026) says Banana Native holds a steady 30 fps in Ocarina by default and that the compute fallback for mesh shading in v0.3.12 fixed the foliage, grass and houses; no device, driver or method named. | [report] | report | [05-day-one-system-for-new-recompilations](../../research/05-day-one-system-for-new-recompilations.md), section 2.3 | link 3; weaker than D3.1 and D3.19 (measured medians); no phone shows a steady 30 outdoors (C7.1) |
| KFD5 | Quiver Launcher's Android build (ShizCalev/quiver-launcher README, main branch, read 5 Dec 2026) "installs and launches APK release assets"; desktop binaries (.exe, AppImage, Wine/Proton) are not supported on the device. It can fetch a native APK port's releases, nothing else. | [doc] | src | [05-day-one-system-for-new-recompilations](../../research/05-day-one-system-for-new-recompilations.md), "4f. Anything newer or better"f | link 2; adds to C2.3 (the kit's own watcher and classifier stay needed) |
| KFD6 | `n64hub/oot-recompiled-web` (README, main branch, read 5 Dec 2026) plays OoT: Recompiled 0.6.2 in a browser from the user's own NTSC-U 1.0 ROM, kept in the browser; it needs WebGPU, Chrome or Edge 113 and up (Firefox 141 and up on Windows). Untried on any phone. | [doc] | src | [05-day-one-system-for-new-recompilations](../../research/05-day-one-system-for-new-recompilations.md), "4f. Anything newer or better"f | link 2; a rung beside D2.5 and C2.7, no Android build needed |
| KFD7 | Google's "What's New in WebGPU (Chrome 121)" post, as report 05 quotes it: WebGPU is on by default from Chrome 121 on Android 12 and later with Qualcomm and ARM GPUs, which would cover the Fold 7. Not re-read here. | [vendor] (Google) | report | [05-day-one-system-for-new-recompilations](../../research/05-day-one-system-for-new-recompilations.md), "4f. Anything newer or better"f | link 2; with KFD6; mind D11.32's all-zero WebGPU compute defect on a newer Qualcomm build |
| KFD8 | Report 06 on November 2026's takedowns: one of Nintendo's four notices of 6 Nov formally named one repository, but GitHub blocked that repository's whole fork network; Banana Native's GitHub repository became unavailable around 8 Nov and the project moved to Eden's Forgejo; no notice naming Hookshot or Banana Native was found. Secondary reports, not re-read. | [report] | report | [06-switch-2-games-natively-alongside-windows-stack](../../research/06-switch-2-games-natively-alongside-windows-stack.md), section 8 | link 2; adds to D2.21 and D2.23 (the watch reads Banana Native on Forgejo) |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|
| KFL1 | Every PC port of the Switch 2 Ocarina, the fastest fork included, needs AVX2, mesh shaders and 16 GB, so none is a route on the phone; Banana Native stays the runner. | KFD1, KFD2, D3.5, C3.1 | link 3 (C3.1) |

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|
| KFO1 | Whether the browser build of OoT: Recompiled starts and holds 60 in Chrome on the Fold 7 (expected: it starts, as WebGPU is on by default, but frame rate is unknown and D11.32's WebGPU defect may show on this driver) | Open the n64hub page in Chrome on the phone with the owner's own ROM, cool start, note the frame rate | phone | Whether a zero-install N64 Ocarina rung belongs beside Ship of Harkinian (C2.7) |

## Corrections found

None.
