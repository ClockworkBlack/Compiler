# research/fps, link 11: Ocarina's resolution and lever tables, the map table, GTA V Enhanced telemetry, and Banana Native's state

> **Slice:** `research-fps-link11-01` · **Prefix:** `TY` · **Sections:** 10 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 3 of 5 data lines (marked `src` or `repo`)

The one fact here with a bearing on the owner's next run is GameNative's own telemetry for GTA V Enhanced: other owners' Galaxy Z Fold 7s logged 67 sessions in the 180 days to 1 Dec 2026, 57 % of them "playable" at a median of 108 fps, but the counter includes launcher, menu and loading frames, so it says nothing about gameplay. Banana Native has no thermal cap on Android: `DM_THERMAL_CAP` acts only on an iPhone's thermal state. Almost everything else in these sections (the frame-generation costs, the 30-minute LSFG session, the Odin 3 tables, the map table, the summary's points and the contradictions) is already in the chain or staged by the frame-generation and memory slices. The telemetry page is not reachable from here, so its lines stay `report`; the Banana Native lines were re-read in its public mirror (Kaoz625/BananaNative at 41b24b42ee, v0.3.54).

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| Ocarina: what resolution and the upscaler are worth (Adreno 840, Qualcomm 842.44, Kokiri Forest, 12 Nov 2026) | [fps/notes/cross-framegen-upscaling](../../research/fps/notes/cross-framegen-upscaling.md), "Ocarina: what resolution and the upscaler are worth (Adreno 840, Qualcomm 842.44, Kokiri Forest, 12 Nov 2026)" | TYD1 (the upscaler rows are YAD20, staged) | D3.8, D3.1, D18.12 |
| Ocarina on the same SoC as the Fold 7 (AYN Odin 3, Adreno 830, 26 Nov 2026) | [fps/notes/cross-framegen-upscaling](../../research/fps/notes/cross-framegen-upscaling.md), "Ocarina on the same SoC as the Fold 7 (AYN Odin 3, Adreno 830, 26 Nov 2026)" | nothing new: every row is held or staged (YFD2, staged) | D7.2, L3.15 |
| Frame generation cost in Banana Native | [fps/notes/cross-framegen-upscaling](../../research/fps/notes/cross-framegen-upscaling.md), "Frame generation cost in Banana Native" | nothing new: staged as YAD11, YAD12 and YAD14 | D7.10, D18.25 |
| Ocarina with LSFG over 30 minutes (AYN Thor, Adreno 740, Turnip Gen8 V32, Banana 0.3.51, 30 cap, DM_LSFG_MULT=2 DM_LSFG_TARGET=60) | [fps/notes/cross-framegen-upscaling](../../research/fps/notes/cross-framegen-upscaling.md), "Ocarina with LSFG over 30 minutes (AYN Thor, Adreno 740, Turnip Gen8 V32, Banana 0.3.51, 30 cap, DM_LSFG_MULT=2 DM_LSFG_TARGET=60)" | nothing new: staged as YAD16 | D7.10 |
| Dead ends | [fps/notes/cross-framegen-upscaling](../../research/fps/notes/cross-framegen-upscaling.md), "Dead ends" | nothing new: searches without a result and pages that would not open; Samsung's frame booster is YAD32 (staged) | D7.10 |
| B. Memory maps against the 65,530 limit | [fps/notes/cross-memory-stability](../../research/fps/notes/cross-memory-stability.md), "B. Memory maps against the 65,530 limit" | nothing new: staged as YAD3, YAD4, YAD5, TSD6 and XZD10 | D7.23 |
| A. GameNative telemetry for GTA V Enhanced, 180 days to 1 Dec 2026 (uncontrolled) | [fps/notes/gap-gtav-enhanced](../../research/fps/notes/gap-gtav-enhanced.md), "A. GameNative telemetry for GTA V Enhanced, 180 days to 1 Dec 2026 (uncontrolled)" | TYD2, TYD3, TYL1 | D1.8, D8.48 |
| Summary | [fps/notes/ocarina-banana-state](../../research/fps/notes/ocarina-banana-state.md), "Summary" | TYD4 (the other points are held or staged: TRD17, YED6, TXD25) | D18.2, D18.3, D6.5, D7.11, D18.47, D7.2, D3.19, D7.33, D7.3, L3.15, D7.4 |
| B. Lever effects | [fps/notes/ocarina-banana-state](../../research/fps/notes/ocarina-banana-state.md), "B. Lever effects" | TYD5 (the rest are held or staged: YFD1, YFD2, TPD1, TMD4, YAD20, TYD1) | D3.8, D7.3, D7.20, D18.23, L3.15 |
| Contradictions with the earlier reports | [fps/notes/ocarina-banana-state](../../research/fps/notes/ocarina-banana-state.md), "Contradictions with the earlier reports" | nothing new: each point is held or staged (YAD2, YFD2, XSD1) | D12.29, D7.33, D7.23, D18.2, D6.5 |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| TYD1 | Banana Native's game note (v0.3.54, line 67; an Adreno 840 phone, Qualcomm 842.44, Kokiri Forest path at Quality, started below 45 °C, 12 Nov 2026): Full vegetation off took the frame from 42.7 to 41.0 ms of GPU (−1.7 ms, about 4 %); Balanced changed nothing against Quality (line 46). | [other] (the maintainers' Adreno 840 phone) | src | [fps/notes/cross-framegen-upscaling](../../research/fps/notes/cross-framegen-upscaling.md), "Ocarina: what resolution and the upscaler are worth (Adreno 840, Qualcomm 842.44, Kokiri Forest, 12 Nov 2026)" | link 18; adds to D3.8 (Quality against Performance) and D18.12 (Recommended turns Full vegetation off) |
| TYD2 | GameNative's "Will it run" telemetry for GTA V Enhanced (180 days to 1 Dec 2026, read 2 Dec): Samsung Galaxy Z Fold7, 67 sessions, 57 % "playable" (over 60 s at 15 fps or better), median 108 fps, rated Works; all Adreno 830 devices 1,401 sessions, 55 %, median 54; Galaxy S25 Ultra 193, 56 %, 59; AYN Odin 3 412, 58 %, 57. The median counts launcher, menu, loading and frame-generated frames. | [F7-other] (other owners' Fold 7s, app telemetry); [8E] (S25 Ultra, Odin 3) | report | [fps/notes/gap-gtav-enhanced](../../research/fps/notes/gap-gtav-enhanced.md), "A. GameNative telemetry for GTA V Enhanced, 180 days to 1 Dec 2026 (uncontrolled)" | link 8; the Enhanced twin of D1.8 (Legacy's figures); beside D8.48 (GameNative's own PR calls Enhanced "wired but never run"); overlaps XYD9 (the Fold 7 row: 67 sessions, 57 % playable, median 108) |
| TYD3 | The same telemetry across GPUs: all devices 7,300 sessions, 52 % playable; Adreno 840 56 %, 750 54 %, 740 54 %, 650 45 %; Mali-G57 63 % and Adreno 619 93 %, far below the game's minimum; a Retroid Pocket 6, where the one written report says the game stops at a launcher message, shows 53 % and 44 fps. | [report] | report | [fps/notes/gap-gtav-enhanced](../../research/fps/notes/gap-gtav-enhanced.md), "A. GameNative telemetry for GTA V Enhanced, 180 days to 1 Dec 2026 (uncontrolled)" | link 8; adds to D8.48 (discussion #2253's Retroid Pocket 6 stop) |
| TYD4 | Banana Native has no thermal frame-rate cap on Android: `DM_THERMAL_CAP` (on by default) holds the frame step at 30 fps only while iOS reports a serious or critical thermal state; the Mac reports none, and Android has no such path (v0.3.54 `docs/env_switches.tsv` line 460; `docs/reference/frame-rate.md`, "A thermally serious iPhone holds 30 fps"). | [doc] | src | [fps/notes/ocarina-banana-state](../../research/fps/notes/ocarina-banana-state.md), "Summary" | link 18; the gap F7 build 4's Automatic settings fills (patch 0015, in research/STATE.md) |
| TYD5 | More draw-distance steps on the maintainers' Adreno 840 phone (system driver, 20 s standing windows; game note v0.3.54 line 81): Hyrule Field Auto 2,345 draws / 27.5 ms, 300 2,186 / 24.5 (the floating castle and far mountains gone), 50 692 / 14.9; Castle Town market Auto 3,018 / 33.4 ms, 25 1,386 / 19.7, and at 125 "hardly any difference". Turnip was not run. | [other] (the maintainers' Adreno 840 phone) | src | [fps/notes/ocarina-banana-state](../../research/fps/notes/ocarina-banana-state.md), "B. Lever effects" | link 18; adds to D3.8 (Auto and 100) and YFD1, YAD2 (staged: 150 and 50) |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|
| TYL1 | GameNative's playable share sits near 55 % on every GPU generation, including GPUs far below GTA V Enhanced's minimum and a device that stops at a launcher message, so it counts "something drew frames for a minute", not gameplay; the Fold 7's 67 Enhanced sessions at a 108 fps median do not show that Enhanced starts on a Fold 7, and D8.48 stands. | TYD2, TYD3, D8.48, D1.8 | link 8 (C8.4) |

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|

## Corrections found

None.
