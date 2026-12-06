# research/fps, link 8: GTA V Enhanced's first test and the launcher's helper memory

> **Slice:** `research-fps-link8` · **Prefix:** `XY` · **Sections:** 4 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 4 of 9 data lines

> **Folded into the chain on 6 Dec 2026:** XYD1 and XYD2 are chain D23.16, XYD3 is D23.17, XYD4 is D23.18, XYD5 is D23.19, XYD6 is D23.20, XYD7 is D23.21, XYD8 is D23.22, XYD9 is D23.23; XYL1 is L23.6, XYL2 is L23.7; XYO1 is O23.3. XYD9 is labelled [other], not [F7]: the Fold 7 row is other owners' phones. Section 3.6 staged nothing new and is cited from M23.4.

The Enhanced note's first-test protocol is older than the chain's plan for the first start (D8.24) and its floor test (D7.15, C7.6): its stage-3 pass ("no 5-minute block under 29 fps") is a 5-minute mean of rounded once-a-second readings, which hides late frames, and its fallback for a DirectX 12 error box (VKD3D 2.14.1 and 3.0.1-0) differs from ENHANCED.md's (delete `VKD3D_SHADER_MODEL=6_0`). New to the chain: the Rockstar launcher's helper processes cost about 5–6 GB on two AYN Thors, and whether they still start under GameNative's stand-in is unmeasured.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| 3.6 Enhanced: the short test | [fps/01](../../research/fps/01-action-plan.md), section 3.6 | nothing new: the plan, its stop rules and the Steam Deck CPU figure are held | D8.24, D17.33, D8.14, D8.12, D8.20 |
| 4.2 The launcher's helper processes | [fps/06](../../research/fps/06-memory-and-platform-stability.md), section 4.2 | XYD1, XYD2, XYD3, XYO1 | D1.10, L1.16, D8.1 |
| First-test protocol for the owner | [fps/notes/gap-gtav-enhanced](../../research/fps/notes/gap-gtav-enhanced.md), "First-test protocol for the owner" | XYD4, XYD5, XYD6, XYD7, XYL1, XYL2 | D8.24, D17.25, L17.9, D17.33, D8.48, D7.15 |
| Contradictions with the earlier reports | [fps/notes/gap-gtav-enhanced](../../research/fps/notes/gap-gtav-enhanced.md), "Contradictions with the earlier reports" | XYD8, XYD9 | D15.28, D15.37, D15.38, D15.39, D15.41, D8.48, D7.13, D7.10 |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| XYD1 | On an AYN Thor (12 GB, Android 13) under DroidDeck 0.7.0 Preview, the Rockstar launcher's sign-in started up to 8 helper processes of about 5.8 GB in sum; lmkd killed the session in 7 of 7 attempts with MemAvailable still about 3.8 GB (11 Nov 2026). Closing all other apps and a 4 GB swap file did not help. | [other] | report | [fps/06](../../research/fps/06-memory-and-platform-stability.md), section 4.2 | link 8; adds to L1.16 (memory as a cause of unplayable sessions); the Fold 7 has 16 GB, so the 12 GB case bounds the risk, not the phone |
| XYD2 | The same lmkd kill during a launcher sign-in was reported with Ubisoft Connect games (DroidDeck users). | [report] | report | [fps/06](../../research/fps/06-memory-and-platform-stability.md), section 4.2 | link 8; the kill follows the launcher's helpers, not GTA V itself |
| XYD3 | On a 16 GB AYN Thor under GameNative 1.3.0, nine `SocialClubHelper.exe` processes held about 5 GB; free memory was about 4 GB at 1280x720 and 3.3 GB at 1920x1080, where 1 of 2 sessions was killed about 90 s in (10 Oct 2026). GameNative 1.3.0 predates the 1.4.x stand-in for Rockstar's launcher. | [other] | report | [fps/06](../../research/fps/06-memory-and-platform-stability.md), section 4.2 | link 8; refines D1.10 (names the helpers as the memory cost); whether they start under 1.4.1's stand-in on the Fold 7 is XYO1 |
| XYD4 | The Enhanced note's stage 1 fallback for a DirectX 12 error box (ERR_GFX_D3D_NOD3D12 or ERR_SYS_SYSREQ_GPU): one launch on VKD3D 2.14.1 and one on GameNative's "VKD3D 3.0.1-0", then stop. ENHANCED.md step 5 (newer) instead deletes GameNative's default `VKD3D_SHADER_MODEL=6_0` line and starts once more, counting it as one of the three launches; 3.0.1-0 is listed among GameNative's older VKD3D versions. | [doc] | repo | [fps/notes/gap-gtav-enhanced](../../research/fps/notes/gap-gtav-enhanced.md), "First-test protocol for the owner"; `kit/wine/ENHANCED.md`, "Step 5: play"; `research/gamenative/03-components-for-the-adreno-830.md` (version table) | link 8; the section is older than D8.24 and C15.7: follow ENHANCED.md |
| XYD5 | The Enhanced note's stage 3 floor: GameNative's FPS limiter at 30 from the first minute, 25 minutes of driving, bare phone, fixed brightness; fps logged per 5-minute block; pass if no 5-minute block is under 29 fps and nothing crashes. Stage 3 runs only if stage 2's uncapped city driving reaches about 43 fps. | [inferred] | report | [fps/notes/gap-gtav-enhanced](../../research/fps/notes/gap-gtav-enhanced.md), "First-test protocol for the owner" | link 8; contradicts D7.15 and C7.6 (the per-minute late-frame verdict; the section is older) |
| XYD6 | Files the note keeps from an Enhanced start: logcat for the session; Steam's `gameprocess_log.txt` in the container, which lists `PlayGTAV.exe`, GameNative's stand-in and the game's exe in order; and the game's own `Documents\Rockstar Games\GTAV Enhanced\settings.xml` if it was written. | [doc] | report | [fps/notes/gap-gtav-enhanced](../../research/fps/notes/gap-gtav-enhanced.md), "First-test protocol for the owner" | link 8; adds to D16.41 (Steam's log folder) and S17.33 (the game's own settings, read from settings.xml) |
| XYD7 | GameNative's Performance HUD (1.4.1, PR #2315) can show a **Limiting factor** (CPU, GPU or heat) beside frame rate, CPU and GPU use, RAM and battery temperature; the note logs it in stage 2. How it decides the factor is not read. | [doc] | repo | [fps/notes/gap-gtav-enhanced](../../research/fps/notes/gap-gtav-enhanced.md), "First-test protocol for the owner"; `research/gamenative/04-features-and-settings.md`, section 2 table | link 8; a reading to take in O9.4, not a measurement of the limit |
| XYD8 | GameNative's frame counter (master and v1.4.1 source, read 2 Dec 2026): `avg_fps` in the game_exited event is the mean of once-a-second readings of the rounded rate, and `fps_by_5min` the same mean per 5-minute block. On X11 it follows the topmost mapped, renderable application window; under Gamescope it starts at the first unbroken run of 60 published frames (`GAME_CONTENT_FRAMES = 60`, `CONTENT_RUN_GAP_MS = 250`) and counts every published frame, generated ones included. Nothing excludes launcher windows, menus or loading screens. | [doc] | repo | [fps/notes/gap-gtav-enhanced](../../research/fps/notes/gap-gtav-enhanced.md), "Contradictions with the earlier reports"; `research/fps/notes/verification/gap-gtav-enhanced.verify.md`, gtav-enhanced-16 and -17 | link 8; refines D7.10 and D7.13 (why the crowd medians are not gameplay rates) and D16.26 (what Export last run metrics' `fps_by_5min` holds) |
| XYD9 | GameNative's crowd telemetry for GTA V Enhanced (180 days to 1 Dec 2026) gives the Fold 7 row 67 sessions, 57% playable, median 108 FPS, and gives phones that cannot be expected to run the game similar or higher shares: Galaxy A07 (Mali-G57) 80 sessions, 63%, median 42; Redmi 15 5G (Adreno 619) 14 sessions, 93%. "Playable" (over 60 s at 15 fps) therefore does not show gameplay was reached. | [F7-other] (other owners' phones, uncontrolled); [other] (the other rows) | repo | [fps/notes/gap-gtav-enhanced](../../research/fps/notes/gap-gtav-enhanced.md), "Contradictions with the earlier reports"; `research/fps/notes/verification/gap-gtav-enhanced.verify.md`, gtav-enhanced-18 | link 8; adds the 57% and the counter-examples to D7.13 |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|
| XYL1 | The note's stage-3 pass cannot prove a 30 floor: `fps_by_5min` is a mean of rounded once-a-second readings, so a block of 29.5 fps can hide 5–10 % late frames (D7.16). Enhanced's floor run must use `f7 bench`'s per-minute verdict, not GameNative's 5-minute blocks. | XYD5, XYD8, D7.15, D7.16, C7.6 | link 8 (and link 7) |
| XYL2 | ENHANCED.md, not the note, sets the first start: Wine 7014 with Headless Steam, Screen Size checked at 1280x720, and the shader-model line as the one DirectX 12 retry. The note's 2.14.1 and 3.0.1-0 comparison is at most a later fallback. | XYD4, D8.24, D17.25, L17.9, C15.7 | link 8 |

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|
| XYO1 | Whether Rockstar's helper processes (`SocialClubHelper.exe`) start under GameNative 1.4.1's stand-in on the Fold 7, and how much memory is free during sign-in | During the first Enhanced or Legacy start, `adb shell ps -A` (look for `SocialClubHelper.exe` under Wine) and `adb shell cat /proc/meminfo` (MemAvailable) at sign-in | A launch that reaches the stand-in's sign-in (O9.4 or O9.10) | Whether the 3.3 GB-free 1080p kill of D1.10 and XYD3 is a risk on the phone, so whether 1280x720 is required for memory as well as speed |

## Corrections found

- `research/fps/notes/gap-gtav-enhanced.md`, "First-test protocol for the owner": its DirectX 12 fallback (VKD3D 2.14.1 and 3.0.1-0) and its 5-minute-block floor pass are superseded by `kit/wine/ENHANCED.md` step 5 and FPS 07's per-minute verdict; staged as XYD4, XYD5 and XYL1.
