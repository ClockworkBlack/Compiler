# research/fps, link 5: coolers, charging, the reviewers' stress runs and adaptive caps

> **Slice:** `research-fps-link5-03` · **Prefix:** `TM` · **Sections:** 15 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 3 of 7 data lines (as staged: 7 of 21) (marked `src` or `repo`)

The most important finding is that the one sizeable cooler gain the chain leans on (×1.43, D5.51) was measured on an Exynos 2400e phone with an Xclipse GPU, not on any Adreno: no cooler figure from an Adreno 830 phone exists outside the owner's own run E. Most of these sections were already held, by D5.8 (the reviewers' stress runs), D5.51 (cooler gains), D5.53 (Pause USB PD) and by earlier staged lines from report FPS 02 (XUD, XVD, XZD) and report 12 (TBD, TED, TFD); what is new is the fit of a clip-on cooler, Samsung's extra conditions for the pause, two leads on coolers on foldables, Banana Native's ADPF reports and the Odin 3's userspace GPU cap (read at the runner's public mirror), Android's headroom heuristics and APIs, and the reviewers' crowd medians. The outside pages (reviews, forums, Samsung, Google) are not reachable from here; where the notes' verification file re-opened a page and quotes it, the line is `repo`, else `report`.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| What this changes in the earlier reports | [fps/README](../../research/fps/README.md), "What this changes in the earlier reports" | nothing new: every row's current reading is a chain line (Android 16, the 30 cap, the adaptive cap off, VSync Half, the 60/30/20 caps, the hot sessions, Keep GPU clock up, the clamp at about 14 s, the cooler's place, the memory-map fix, Enhanced, the late-frame verdict) | D5.1, C7.3, D17.27, D7.8, D7.33, D5.4, D18.23, D7.12, D5.51, D5.53, D7.23, C8.4, D7.14 |
| Adaptive caps | [fps/notes/cross-pacing-measurement](../../research/fps/notes/cross-pacing-measurement.md), "Adaptive caps" | TMD1, TMD2, TMD3, TMD4, TMD5 | D5.18, D5.24, D5.25, D18.23, S17.27, D7.28 |
| Summary | [fps/notes/device-cooling-charging](../../research/fps/notes/device-cooling-charging.md), "Summary" | TMD6, TMD7, TMD10, TMD11; the rest is held | D5.51, D5.53, D5.8, C5.1, S5.1, L5.27, D10.54 |
| Claims | [fps/notes/device-cooling-charging](../../research/fps/notes/device-cooling-charging.md), "Claims" | TMD6, TMD7, TMD8, TMD9, TMD10, TMD11, TMD12, TMD13, TMD14, TMD15, TMD16, TMD17 | D5.51, D5.53, D5.8, S5.1, D5.47, D5.15, D7.37, D7.14; staged XZD5, XZD6, XVD5, XVD6, TBD2, TBD3, TED10, TED19, TFD2 |
| Cooler against no cooler (3DMark stress tests) | [fps/notes/device-cooling-charging](../../research/fps/notes/device-cooling-charging.md), "Cooler against no cooler (3DMark stress tests)" | TMD18 | D5.51 |
| Temperatures with a strong cooler (maker-published, creator-run) | [fps/notes/device-cooling-charging](../../research/fps/notes/device-cooling-charging.md), "Temperatures with a strong cooler (maker-published, creator-run)" | nothing new: staged as TED19 (the KryoZon test and its footing) | S5.1 |
| Fold 7 surface temperatures at maximum load (Notebookcheck, room 22 °C) | [fps/notes/device-cooling-charging](../../research/fps/notes/device-cooling-charging.md), "Fold 7 surface temperatures at maximum load (Notebookcheck, room 22 °C)" | nothing new: staged as TBD2 (the same grid) | D5.8 |
| Estimate (inferred; working shown) | [fps/notes/device-cooling-charging](../../research/fps/notes/device-cooling-charging.md), "Estimate (inferred; working shown)" | TMD19, TML1 | L5.27, L7.2, C5.1 |
| Levers | [fps/notes/device-cooling-charging](../../research/fps/notes/device-cooling-charging.md), "Levers" | TML2; each lever rests on a fact staged here or held | S5.1, S5.2, C5.1, D5.53, D7.37 |
| Contradictions with the earlier reports | [fps/notes/device-cooling-charging](../../research/fps/notes/device-cooling-charging.md), "Contradictions with the earlier reports" | nothing new: each correction is in the chain (the cooler on the camera half, a game class needed for the pause, 20 %, the name of the switch, play unplugged); "Fast charging" is TMD8 | D5.53, D5.51, C5.1 |
| Dead ends | [fps/notes/device-cooling-charging](../../research/fps/notes/device-cooling-charging.md), "Dead ends" | nothing new: the missing measurements are O9.8's runs D, E, G and H, and staged TBD13, XVD4 | O9.8, D5.31 |
| Open questions | [fps/notes/device-cooling-charging](../../research/fps/notes/device-cooling-charging.md), "Open questions" | TMO1; the rest are O9.8's runs and staged TBL4, TFD2 | O9.8, D5.31 |
| Summary | [fps/notes/device-fold7-thermal-envelope](../../research/fps/notes/device-fold7-thermal-envelope.md), "Summary" | TMD20 | D5.8, D5.9, D5.51, L7.2, D10.54, D11.40; staged XUD6, XUD8, XUD10, TBD1, TBD3, TBD6 |
| Verbatim quotes | [fps/notes/device-fold7-thermal-envelope](../../research/fps/notes/device-fold7-thermal-envelope.md), "Verbatim quotes" | nothing new: each quote backs a held or staged line | D5.8, D5.51, D10.54; staged XUD6, XUD8, XUD10, TBD1, TBD3 |
| GPU stress tests on a Galaxy Z Fold 7 | [fps/notes/device-fold7-thermal-envelope](../../research/fps/notes/device-fold7-thermal-envelope.md), "GPU stress tests on a Galaxy Z Fold 7" | TMD21 | D5.8, D11.40, D1.11 |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| TMD2 | Android 16 (API 36) adds CPU and GPU headroom, `SystemHealthManager.getCpuHeadroom` and `getGpuHeadroom`, on a 0–100 scale where 0 means no resources left; a device without it throws `UnsupportedOperationException`. Whether Samsung's firmware supports it was not found. | [doc] | report | [fps/notes/cross-pacing-measurement](../../research/fps/notes/cross-pacing-measurement.md), "Adaptive caps" | link 10; an untried read on this Android 16 phone beside D10.28's dumpsys reads |
| TMD3 | Banana Native's frame-rate notes (public mirror `Kaoz625/BananaNative`, branch `android`, `docs/reference/frame-rate.md`, "ADPF reports that always read on target"): with GPU time in the reports (`APerformanceHint_reportActualWorkDuration2`) each report's total was the present period, the same as the session's target, so every frame read as on target, a game dropped to 20 fps included (target 50 ms); the fix `DM_VK_ADPF_SPAN=p` defaults to 0 until phone-checked, and the note says "no measured symptom yet". | [doc] | src | [fps/notes/cross-pacing-measurement](../../research/fps/notes/cross-pacing-measurement.md), "Adaptive caps" | link 18; why the performance-hint session cannot be counted on to raise clocks for a late frame |
| TMD4 | On an AYN Odin 3 (Adreno 830, Qualcomm driver v800.72) the system capped the GPU from userspace through `max_pwrlevel`, at level 5 (734 MHz) a few seconds after the game started, with or without a performance-hint session, and moved the cap with the session's reports: menu frames walked it to 389–525 MHz in 5 of 6 Ocarina runs (`thermal_pwrlevel` 0 throughout). Read at the same mirror, "The GPU stays at a low clock after a menu". | [8E] (AYN Odin 3) | src | [fps/notes/cross-pacing-measurement](../../research/fps/notes/cross-pacing-measurement.md), "Adaptive caps" | link 11; adds the level and the "with or without" to D18.23 and to L11.5's user cap; on this phone `max_pwrlevel` read 0 at rest (staged QAD4) |
| TMD5 | Google's figure for Android's OS-level frame-rate throttle (Game Mode): "up to a 50% GPU power reduction and a 20% system power reduction", no device named. | [vendor] | report | [fps/notes/cross-pacing-measurement](../../research/fps/notes/cross-pacing-measurement.md), "Adaptive caps" | link 7; beside D7.28 and C7.9 (the override is a refresh vote here): a saving claimed for capping, not shown on any Fold 7 |
| TMD9 | Game Booster+ (Good Lock) runs on One UI 9 from version 2.0.00.33: SammyGuru tested Game category settings (a list of installed apps with a toggle) on a Galaxy S24 on a One UI 9 beta (24 Sep 2026); availability "can vary depending on the model, One UI version, and region". Nothing shows that marking an app a game makes the charging pause engage. | [report] | repo | [fps/notes/device-cooling-charging](../../research/fps/notes/device-cooling-charging.md), "Claims" | link 10; adds to staged TFD2 (the warning) and D5.53; quote read in the verification, cooling-charging-28 |
| TMD12 | The setting's name and conditions were unchanged on late-2026 firmware: "Pause USB PD charging when gaming" in Gaming Hub, 25 W or more with PPS, battery above 20 % (MakeUseOf on a Galaxy S26 Ultra, 23 Oct 2026); Engadget's One UI 9 round-up (7 Nov 2026) says "the tools themselves haven't changed". | [report] | report | [fps/notes/device-cooling-charging](../../research/fps/notes/device-cooling-charging.md), "Claims" | link 10; D5.53 survives a One UI 9 update by the press, against staged XZD7 (one S24 FE owner found it greyed after One UI 9) |
| TMD14 | A reader of GSMArena's Game Booster+ news (17 Mar 2025) wrote he could "add Ship of Harkinian and my emulators" as games; he did not say whether the charging pause then worked. | [report] | report | [fps/notes/device-cooling-charging](../../research/fps/notes/device-cooling-charging.md), "Claims" | link 19 (Ship of Harkinian) and link 10; adds to TFD2 (staged) |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|
| TMO1 | Whether a PPS charger's power passes through a cooler's pass-through port or a USB-C hub, so that adb by cable and a 25 W PPS charger can share the phone's one port during a bypass-charging run | With the charger on the hub, read `adb shell dumpsys battery` and Gaming Hub's Pause USB PD switch (greyed or not) | phone, a USB-C hub, the PPS charger | Whether run G and H (D5.31) can run over a cable or must use wireless debugging (C5.1 already says wireless) |

## Corrections found

- The note's claim 05 calls the Galaxy S24 FE "a Samsung phone that throttles hard" without its chip; it is an Exynos 2400e / Xclipse 940 phone (verification, new finding 8), so its ×1.43 says nothing about an Adreno (TMD6).
- The note's estimate (claim 45) uses 2.19 and 1.02 as worst-loop multipliers; they are stability ratios on a ROG Phone 9 Pro whose cooler also switches the performance mode (verification, cooling-charging-02 and -45). D5.51 already drops the ROG figure.
- The note's claim 03 (HotHardware, ROG Phone 9 Pro 82 % to 84 % with the cooler) could not be verified: the page was not opened and the 84 % was not seen.
- The note's estimate of "about 1 °C" from bypass charging (claim 46) is contradicted by a relayed user report of 45 to 36 °C (verification, new finding 5; device unknown, original not opened).
- The thermal-envelope note's Summary counts eight stress runs (median 52 %); the verification found ten, still median 51.75 %, as D5.8 has it. Its comparison range "46 to 56 °C" for other 8 Elite phones should read 42 to 56 °C (a Galaxy S25 Ultra peaked at 42.3 °C by the same method; staged XUD8 already says 42.3–55.8).
