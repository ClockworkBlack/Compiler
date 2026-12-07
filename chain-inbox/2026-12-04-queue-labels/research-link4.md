# research, link 4: components and licences, report 06's build list, and the runners' trust and maintenance

> **Slice:** `research-link4` · **Prefix:** `KK` · **Sections:** 3 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 0 of 0 data lines (as staged: 4 of 5) (marked `src` or `repo`)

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

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|

## Corrections found

- Report 06 (section 5's table and its first edition) called Anka Native MIT; its README says the Android app is GPL-3.0-or-later as a whole (KKD2). Report 07, section 3.7, already says so.
