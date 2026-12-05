# research, link 4: components and licences, report 06's build list, and the runners' trust and maintenance

> **Slice:** `research-link4` · **Prefix:** `KK` · **Sections:** 3 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 4 of 5 data lines (marked `src` or `repo`)

The most important finding, re-read in Anka Native's README: like Banana Native, Anka Native's Android app is GPL-3.0-or-later as a whole (most code MIT; its frame generation, its mesh drawing through compute, one shader translator file and the logo script GPL), which the chain records only for Banana Native (D4.23). The licences of the graphics parts report 05 lists were re-read at their sources: DXVK zlib/libpng, libadrenotools BSD 2-Clause, vkd3d-proton LGPL 2.1. Anka's README also confirms its Adreno 840 problems (device lost, issue #5; a black or wrong-coloured world on Qualcomm's driver). Report 06's ranked build list is held as rejected builds (B4.10, B4.13, D4.5, D12.15) and the hand-over procedure as S18.13.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| 6.3 Components and licences | [05-day-one-system-for-new-recompilations](../../research/05-day-one-system-for-new-recompilations.md), section 6.3 | KKD1; GameNative, Wine, FEX and Mesa are held | D4.23 |
| 5. What to build (ranked) | [06-switch-2-games-natively-alongside-windows-stack](../../research/06-switch-2-games-natively-alongside-windows-stack.md), section 5 | nothing new: proposals, each held as a rejected or done build (PC prepare exists since v0.2.0, D4.5; mesh merging B4.13; the Triforce/Hookshot port B4.10; native A8xx mesh in Turnip D12.15 and the do-not-build list); the 12 GB caps are staged (UBD6, YED7) | D4.5, B4.10, B4.13, D12.15, C4.2 |
| 3.7 Stability, trust and maintenance | [07-closing-open-challenges-banana-anka](../../research/07-closing-open-challenges-banana-anka.md), section 3.7 | KKD2, KKD3, KKD4, KKD5; the hand-over and backup are held, the Hyrule and Dodongo crashes staged as TWD18 | D18.2, D18.3, S18.13, D18.1, D18.37, D3.18, C3.10 |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| KKD1 | Licences of the graphics parts a combined tool would carry, re-read at their sources: DXVK zlib/libpng (`LICENSE` at the pinned DXVK `736e80be`), libadrenotools BSD 2-Clause (`LICENSE` on bylaws/libadrenotools master, read 5 Dec 2026), vkd3d-proton LGPL 2.1 (`LICENSE` on HansKristian-Work/vkd3d-proton master, read 5 Dec 2026). | [doc] | src | [05-day-one-system-for-new-recompilations](../../research/05-day-one-system-for-new-recompilations.md), section 6.3 | link 4; adds to D4.23 (GameNative, Dolphin, Wine, FEX); none of the three forces GPL on a shell that calls them |
| KKD2 | Anka Native's licence (EddizEge/AnkaNative README, main, read 5 Dec 2026): most code is MIT; the frame generation port, the mesh draws through compute, one shader translator file (`InstEmitAmpereMesh.cs`) and the logo script are GPL-3.0-or-later; "The Android app is GPL-3.0-or-later as a whole", its source being the repository at the app's build tag. | [doc] | src | [07-closing-open-challenges-banana-anka](../../research/07-closing-open-challenges-banana-anka.md), section 3.7 | link 4; adds to D4.23 and D18.37 (the same footing as Banana Native); corrects report 06's "MIT" for Anka |
| KKD3 | Anka Native builds from its repository with `./gradlew --no-daemon -q -PnxGames=0400486024DEC000 -PnxApp=oot -PnxPackEngine=fake apk`, which writes `out/anka-native-oot.apk`; the fake pack engine needs no game data (README, main, read 5 Dec 2026). | [doc] | src | [07-closing-open-challenges-banana-anka](../../research/07-closing-open-challenges-banana-anka.md), section 3.7 | link 4; adds to B4.6 (engines kept as pinned upstream plus patches) |
| KKD4 | Anka Native 0.3.0 on Adreno 840 phones (README, main, read 5 Dec 2026): with Anka Turnip the game may still lose the GPU device when gameplay starts (issue #5; 0.3.0 has a change for it, untested as the author has no Adreno 840), and with Qualcomm's own driver the world is black or wrong-coloured. | [other] (Adreno 840 phones) | src | [07-closing-open-challenges-banana-anka](../../research/07-closing-open-challenges-banana-anka.md), section 3.7 | link 3; adds to D3.18 (issues #12 and #16 on other phones) and L3.16 (Anka is no fallback here) |
| KKD5 | Report 07's open-issue list: Banana Native's Thai-language crash (#290) fixed in 0.3.40, unverified; Anka Native's SMAA producing zero weights, its `prepo` hook unverified, and 19 shaders untranslated with 74 failing `spirv-val`. Not re-read. | [report] | report | [07-closing-open-challenges-banana-anka](../../research/07-closing-open-challenges-banana-anka.md), section 3.7 | link 3; adds to D3.18 and TWD18 (staged: #397, #405) |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|
| KKL1 | Any build that takes code from either Switch 2 runner's app (Banana Native or Anka Native) is GPL-3.0-or-later and must ship its Corresponding Source; only their MIT files can go elsewhere under MIT. | KKD2, D4.23, D18.37 | link 4 (C4.1) |

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|

## Corrections found

- Report 06 (section 5's table and its first edition) called Anka Native MIT; its README says the Android app is GPL-3.0-or-later as a whole (KKD2). Report 07, section 3.7, already says so.
