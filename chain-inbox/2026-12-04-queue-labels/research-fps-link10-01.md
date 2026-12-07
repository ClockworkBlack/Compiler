# research/fps, link 10: memory, panels, heat envelope and Samsung's software levers (the researchers' notes)

> **Slice:** `research-fps-link10-01` · **Prefix:** `TS` · **Sections:** 20 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 0 of 0 data lines (as staged: 7 of 58) (marked `src` or `repo`)

Most of what these notes found is already in the chain or staged from the reports built on them (FPS 02 and 06 in XU, XZ, YA, YE, YF, XY; report 12's heat notes in TA–TE): the memory kills, the map counts, the reviewers' stress runs, the Samsung clamp, bypass charging. What is new is detail behind those lines: Banana Native's own rules for the texture-cache reserve and frame generation's memory (re-read in v0.3.54's source, `41b24b42ee`), a 12 GB Galaxy S25's MemTotal, the same-lab comparison that the missing vapour chamber costs time more than floor, Android's refresh and Game Mode routes (the `device_config` route is not on AOSP's adb allowlist, re-read in AOSP's mirror), and Samsung's per-game and charging switches. Almost every outside page (reviews, Samsung, GitHub issues, Android's documentation) is unreachable from here, so most lines stay `report`; two leads have no source at all.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| 6. What would change this plan | [fps/01-action-plan](../../research/fps/01-action-plan.md), section 6 | nothing new: a list of the evidence that would change the plan (run A, build 3's log, the key change, a firmware update, a cooler run, a Steam answer), each already an open item | O9.11, D18.3, D10.40 |
| After every firmware update | [fps/06-memory-and-platform-stability](../../research/fps/06-memory-and-platform-stability.md), "After every firmware update" | TSD1, TSD2 (the `CP2A` build ID and the One UI 9 driver `0x80320040` are staged as XZD21) | D7.29, D10.11, D3.21 |
| Open questions and what would settle them | [fps/06-memory-and-platform-stability](../../research/fps/06-memory-and-platform-stability.md), "Open questions and what would settle them" | nothing new: each question is an open item already (RAM Plus D10.55; the map limit YPD14; the arena's long session YRO1; the launcher's helpers XYO1; Auto Blocker XZD1, all staged) | D10.55, O9.11, D7.29 |
| Summary | [fps/notes/cross-memory-stability](../../research/fps/notes/cross-memory-stability.md), "Summary" | nothing new beyond its Claims rows: staged as TSD3–TSD16 where not held | D7.29, D7.11, D7.23, D14.43, XZD10, XYD1, YAD5 (staged) |
| Claims | [fps/notes/cross-memory-stability](../../research/fps/notes/cross-memory-stability.md), "Claims" | TSD3, TSD4, TSD5, TSD6, TSD7, TSD8, TSD9, TSD10, TSD11, TSD12, TSD13, TSD14, TSD15, TSD16 (claims 04–08, 12, 15, 17, 19, 25–29, 33, 35, 37, 39–42 are held or staged: XXD2, YFD7, YAD3, YAD4, XZD10, XZD15, XZD11, YFD10, XYD1, XYD3, D14.43, YCD1, XZD16, XZD18, YED7, D7.6, XZD13) | D3.11, D7.6, D7.11, D7.23, D7.29, D14.14, D14.43 |
| Verbatim quotes (25 words or fewer) | [fps/notes/cross-memory-stability](../../research/fps/notes/cross-memory-stability.md), "Verbatim quotes (25 words or fewer)" | TSD17; the other quotes back the Claims rows | D7.29 |
| 16 GB Fold 7 (1 TB model) | [fps/notes/cross-memory-stability](../../research/fps/notes/cross-memory-stability.md), "16 GB Fold 7 (1 TB model)" | nothing new: a checklist built from the Claims rows (limiter tier D7.29; 2 GiB available YFD8; reserve YED8; map limit YAD5; 720p XYD3; DXVK budget D14.43; child processes XZD16; staying in the game XZD18; exit-info YFD10); the 1 TB model is D1.1 | D1.1, D7.29, D14.43, D1.10 |
| Contradictions with the earlier reports | [fps/notes/cross-memory-stability](../../research/fps/notes/cross-memory-stability.md), "Contradictions with the earlier reports" | nothing new: its eight items are staged as XZD27 (PSS against whole-phone memory, file-backed pools), XXD2 and YFD7 (Strong not sufficient), YAD3–YAD4 (the arena), XYD1 (closing apps), XZD16 (the setting's name); item 4 is under "Corrections found" | D3.11, D7.29, D7.11 |
| Dead ends | [fps/notes/cross-memory-stability](../../research/fps/notes/cross-memory-stability.md), "Dead ends" | TSD18; the cgroup question is TSO1; the rest are absences already recorded (no read map limit YPD10, Samsung's limiter unconfirmed TSD17, no RAM Plus measurement D10.55) | D10.55, D7.29 |
| Open questions | [fps/notes/cross-memory-stability](../../research/fps/notes/cross-memory-stability.md), "Open questions" | TSO1; the others are held (limiter D7.29; PR #700 on Qualcomm YFD6; the new team's release D18.3; kgsl maps YRO2; launcher XYO1; DXVK budget D14.43; RAM Plus D10.55; map limit read YPD14) | D7.29, D18.3, D10.55, D14.43 |
| Pacing on the Fold 7 panels | [fps/notes/cross-pacing-measurement](../../research/fps/notes/cross-pacing-measurement.md), "Pacing on the Fold 7 panels" | TSD19, TSD20, TSD21, TSD22, TSD23, TSD24, TSD25 | D7.26, D7.27, D7.28, D10.24, L10.14, D18.27, D18.28, L11.13 |
| Dead ends | [fps/notes/cross-pacing-measurement](../../research/fps/notes/cross-pacing-measurement.md), "Dead ends" | TSD26, TSO2, TSO3; the game category of Banana Native's manifest is answered by D18.29 | D18.29, D7.27 |
| Verbatim quotes | [fps/notes/device-cooling-charging](../../research/fps/notes/device-cooling-charging.md), "Verbatim quotes" | TSD27, TSD28, TSD29 (the cooler figures are D5.51, bypass on a OnePlus 13 XZD5, the pause's rules D5.53, the dew point XCD2, the 22 % run D5.8) | D5.51, D5.53, D5.8 |
| Claims | [fps/notes/device-fold7-thermal-envelope](../../research/fps/notes/device-fold7-thermal-envelope.md), "Claims" | TSD30, TSD31, TSD32, TSD33, TSD34, TSD35, TSD36, TSD37, TSD38, TSD39, TSD40, TSD41, TSD42, TSD43, TSD44, TSD45 (claims 03, 04, 06, 08–12, 18, 19, 26, 29, 30, 33, 41, 42 are held or staged: D5.8, D1.11, D11.40, TBD1–TBD3, TBD9, GD77, XUD6, XUD8, XUD10, XUD13, XUD15, HD33) | D5.8, D5.9, D5.51, D1.11, D11.40, D7.21, L7.2 |
| Summary | [fps/notes/device-samsung-software-levers](../../research/fps/notes/device-samsung-software-levers.md), "Summary" | nothing new beyond its Claims rows: staged as TSD46–TSD56 where not held | D7.12, D5.37, D17.45, D7.27, D7.28 |
| Claims | [fps/notes/device-samsung-software-levers](../../research/fps/notes/device-samsung-software-levers.md), "Claims" | TSD17, TSD46, TSD47, TSD48, TSD49, TSD50, TSD51, TSD52, TSD53, TSD54, TSD55, TSD56 (claims 01–03, 06–08, 11, 17, 20, 21, 29, 33–38, 40, 41, 46 are held or staged: D7.12, D4.4, D5.37, D17.45, D7.27, D7.28, HD72, D5.15, D5.47, D5.53, XZD7, TFD1, XUD2, XZD25) | D7.12, D4.4, D5.37, D17.45, D7.27, D7.28, D5.15, D5.47, D5.53 |
| Verbatim quotes (25 words or fewer) | [fps/notes/device-samsung-software-levers](../../research/fps/notes/device-samsung-software-levers.md), "Verbatim quotes (25 words or fewer)" | nothing new: each quote backs a Claims row (TSD46, TSD54 and the chain lines named there) | D7.12, D7.27, D5.15 |
| Measurement tables | [fps/notes/device-samsung-software-levers](../../research/fps/notes/device-samsung-software-levers.md), "Measurement tables" | TSD57 (tables A, C and D are D7.12, D4.4, TED15 and D17.45) | D7.12, D4.4, D17.45 |
| Levers | [fps/notes/device-samsung-software-levers](../../research/fps/notes/device-samsung-software-levers.md), "Levers" | TSD58, TSL1, TSL2; the other levers restate Claims rows | S11.6, D5.53, D5.47, D5.15, C5.11 |
| Myths and unproven tips | [fps/notes/device-samsung-software-levers](../../research/fps/notes/device-samsung-software-levers.md), "Myths and unproven tips" | nothing new: every myth is answered by a held line (spoofing and GOS D4.4, D5.37; `cmd game mode performance` XUD4; AP clock limitation D5.47; Thermal Guardian D5.15; `game_overlay` TSD25; the pause's temperature D5.53) | D4.4, D5.37, D5.47, D5.15, D5.53 |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|
| TSO1 | Whether the GPU driver's memory (KGSL; about 2.3 GB for Ocarina on a 12 GB handheld, TSD5) is charged to the app's memory cgroup under Android 17's limiter. Expected: unknown; the docs read do not say | Only after an update to Android 17 with limits imposed: `adb shell am memory-limiter status` during play, against the overlay's GPU memory | One UI 9 or later (C10.1 holds the update) | Whether 10,240 MiB per app leaves Ocarina's margin as D7.29 assumes |
| TSO2 | The input delay GameNative's FPS limiter adds at 30 and at 40 fps. Expected: up to a frame or two, as compositor limiters on a Steam Deck measured (report; no phone figure) | A 240 fps camera filming a button press and the screen, capped at 30 and 40, from a cool start | phone, a high-speed camera, a game running | Whether 40 is worth its experiment beyond the 30 floor (L7.28) |
| TSO3 | Whether the Fold 7 reports adaptive refresh (`Display.hasArrSupport()`) and what its panel does when an app asks for 30 fps. Expected: fixed modes (the doctor's seven), no adaptive refresh on One UI 8.0 | Developer options › Show refresh rate with each app in front, and `adb shell dumpsys display` for the mode list per screen | phone, adb | Whether a 30 cap can hold the panel at 30 Hz (D18.28's routes) |

## Corrections found

- `research/fps/notes/cross-memory-stability.md`, "Summary" item 1 and Claims row 20: Android 17's per-app caps of 8,192 and 10,240 MiB as a hard ceiling. Chain D7.29 (newer, from FPS 06's 3 December update) says One UI 9's base `CP2A.260605.016` limits per process, only if Samsung ships its configuration file, and the per-app tiers belong to a later base.
- The same note's header and `device-samsung-software-levers.md` call the owner's phone One UI 9 / Android 17; its own logs and `f7 doctor` say Android 16, One UI 8.0 (D10.1). The levers note carries its own correction.
- `device-fold7-thermal-envelope.md`, Claims rows 20 and 35: Digit credits the Fold 7 with a "vapour chamber redesign" and Smartprix with a "split vapor chamber"; Samsung said on the record that the chamber was replaced by a graphene sheet (D5.8, TBD1), and a teardown found none (GD77, HD13).
- `cross-memory-stability.md`, "Contradictions with the earlier reports" item 4: the digest's "0.1–0.5 fps while 5.9 GiB sat in swap" on a 16 GB phone was not found again; Banana Native's own note gives 0.1–0.4 fps from a starved texture cache on a 15 GiB phone (re-read in v0.3.54's `docs/reference/memory.md`).
- XZD16 (staged, `report`): the AOSP fact that the child-process switch is a persistent flag (`PERSISTENT_FLAGS.add(SETTINGS_ENABLE_MONITOR_PHANTOM_PROCS)`, default true) was re-read in `FeatureFlagUtils.java` on aosp-mirror/platform_frameworks_base, branch main, and holds.
