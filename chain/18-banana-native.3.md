# Link 18, page 3: Banana Native, the app: lineage, settings, licence, the key change, continued

Page 3 of [link 18](18-banana-native.md), whose first page holds the question, what the link rests on and the earlier lines. Lines here continue link 18's numbering (`python3 kit/f7.py chain next 18` gives the next free IDs) and are never moved to another page.

## Data

| ID | Fact | Label | Source |
|---|---|---|---|
| D18.138 | Native FG (PR #572) cost 2.62–2.73 ms of GPU per generated frame on an AYN Thor (Adreno 740, Turnip T30, Fire Emblem, 60 Hz; 30 to 60.0 frames a second for 15 minutes at status 0), and 4.6–4.7 ms at 1920x1080 on a OnePlus Pad 3 (Adreno 830, Qualcomm driver, a player's test on an earlier branch): the only Adreno 830 frame-generation cost found, and not LSFG's | [other] (AYN Thor); [8E] (OnePlus Pad 3) | [fps/cross-framegen](../research/fps/notes/cross-framegen-upscaling.md), "Claims", rows 05–06 |
| D18.139 | LSFG's GPU cost in Banana Native after PR #518 (merged 21 Nov 2026), AYN Thor (Adreno 740), Donkey Kong Bananza 1920x1080, flow 50 %: 2x 1.75–1.93 ms a game frame on Turnip v26.3.0-R6 and 2.50 ms on Qualcomm's driver (which ran out of memory before a full run); 4x at 120 Hz 3.96 ms (2.56 ms at flow 25 %). GPU time of the pass, not an fps cost. Refines D7.10. | [other] (AYN Thor) | [fps/cross-framegen](../research/fps/notes/cross-framegen-upscaling.md), "Claims", row 11; `research/fps/notes/verification/cross-framegen-upscaling.verify.md`, framegen-upscaling-11 |
| D18.140 | Banana Native's LSFG pacer floor is `DM_LSFG_MIN_FPS` (30) in target-rate mode; since PR #518 a game whose speed follows its frame rate (Ocarina among them) generates while it keeps three quarters of its own rate. Settings: Target frame rate, Frames per game frame, Motion estimation resolution (25–100 %); default off and 50 %; the picture is one game frame behind. Refines D18.25. | [doc] | [fps/cross-framegen](../research/fps/notes/cross-framegen-upscaling.md), "Claims", rows 12–13 |
| D18.141 | Ocarina's resolution presets in Banana Native: Quality = 1920x1080 window with the game's own dynamic resolution; Balanced = 1920x1080 window, fixed 1280x720 scene; Performance (default) = 1280x720 window, fixed about 960x540 scene. The game's dynamic resolution has ten levels; in Castle Town it dropped to 854x480 and GPU time fell only about 5 ms (34–37 against 38–41 ms) on the maintainers' Adreno 840 phone | [doc]; [other] (Adreno 840 phone) | [fps/cross-framegen](../research/fps/notes/cross-framegen-upscaling.md), "Claims", rows 19 and 22 |
| D18.142 | Ocarina's upscaler on an Adreno 840 (Kokiri Forest, 12 Nov 2026): the game's own network (Native) took 48.7 ms against 42.7 ms for the default SGSR 1; Bilinear changes nothing; the Upscaler row is hidden for Ocarina unless Tester settings are on. Refines D18.21. | [other] (Adreno 840 phone) | [fps/cross-framegen](../research/fps/notes/cross-framegen-upscaling.md), "Claims", row 21 |
| D18.143 | Frame generation became a per-game setting in Banana Native only with PR #583 (merged 30 Nov 2026, unreleased); in v0.3.54, switching it on in one game's panel runs it in every game | [doc] | [fps/cross-framegen](../research/fps/notes/cross-framegen-upscaling.md), "Claims", row 25 |
| D18.144 | Banana Native's driver picker downloads from MrPurple666, K11MCH1, whitebelyash, Weab-chan, crueter/GameHub-8Elite-Drivers and StevenMXZ and labels its list "Qualcomm 891.14 (recommended) and Turnip". GameNative's other defaults (Adreno 84x T26, 85x Rutabaga-26.10.10, 6xx/7xx Turnip v26.2.0 R4) sit beside D16.13, which holds the 84x and 85x picks but not Rutabaga's version or the 6xx/7xx default. Refines D18.18. | [doc] | [turnip-adreno830/03](../research/turnip-adreno830/03-community-builds.md), section 2 |
| D18.145 | In Banana Native v0.3.54 (`41b24b42ee`) Fire Emblem Fortune's Weave's profile has a `recommend` driver row for an installed Turnip when the phone's own driver is Qualcomm's 512.x below 512.800, repeating the host's `qcom_old` test; Orbitals' profile has no `recommend` row and its README names no Qualcomm driver. The design-patterns note had credited the rule to Orbitals (since corrected in the report). Beside D3.7 (Ocarina's row, the system driver from `0x80320000`) | [doc] | [13/design-patterns](../research/13-banana-native/design-patterns-and-engines/01-design-patterns.md), "P5. Per-game, per-version profiles + "Recommended"" |
| D18.146 | With `qcom_old` set (Qualcomm 512.x below 512.800) Banana Native's pipeline prewarm defaults to 0 instead of 4 (`DM_VK_PREWARM`, `vka_pso.c` line 1316 of the F7 source). The owner's phone ran a `vk-prewarm` thread on 1 Dec (D5.11), as `qcom_old` is false on 0x80320027. Refines D18.44. | [doc]; [F7] (the prewarm thread) | [12/L4](../research/12-fold7-heat-fix/evidence/L4-where-the-runner-uses-the-cpu-and-the-cool-profile.md), "Sources and re-check notes"; [13/design-patterns](../research/13-banana-native/design-patterns-and-engines/01-design-patterns.md), "P5. Per-game, per-version profiles + "Recommended"" |
| D18.147 | Banana Native's README (v0.3.54): "Games with a recommendation for your phone show it at the top of their ⋯ page: one tap applies it": where the owner sees D3.7's recommendation. Refines D3.22. | [doc] | [13/design-patterns](../research/13-banana-native/design-patterns-and-engines/01-design-patterns.md), "P5. Per-game, per-version profiles + "Recommended"" |
| D18.148 | A warm-up of 3 Dec finished at the title screen: the end line `prewarm: N of M pipeline keys …; K left out`; afterwards later starts warmed in seconds (5 Dec: 3,294 of 3,484 keys in 4 s, 7 left out). Refines D18.52. Refines D18.44. | [F7] | [the title warm-up log](../research/12-fold7-heat-fix/logs/2026-12-03-204735-fold7-oot-title-warmup.log); [run A2's log](../research/12-fold7-heat-fix/logs/2026-12-05-140215-fold7-oot-run-a2.log) |

## Logic

| ID | From | Therefore |
|---|---|---|
| L18.26 | D10.135, D18.99, D18.86, D18.87 | At 95 s Banana Native used under half the inferred limit with the arena on, and its own count reads about a point high. Maps are not what limits Ocarina here; heat and work per frame are (L11.43). Refines L7.25. |
| L18.27 | D18.102 | The warm-up was finished on this install before runs A and E, so the compile threads were not a heat or CPU source in them; D18.148 holds the later starts. Refines L18.19. |
| L18.28 | D18.121, D18.12 | On the Fold 7 (MemTotal 15,103 MiB) the RAM saver caps Banana Native's texture cache at about 3,776 MiB and Strong at about 2,517 MiB, each never under the working set or 512 MiB. Strong changes nothing for background compiles on Turnip (already one) but cuts the Qualcomm driver's four to one [inferred] |
| L18.29 | D18.122, D5.12 | With the RAM saver on, texture pools of 64 MiB or more are file-backed: their clean pages leave memory without zram's compression cost, but each area load writes to flash. For a session Android closed for memory (D5.12) it is the in-app lever to try first, beside the page it is on (D18.20) [inferred]. Refines S18.8. Refines C3.6. |
| L18.30 | D18.126, D5.248, D6.22, D10.15, D5.43, C5.29 | On the owner's 16 GB phone none of Banana Native's automatic low-memory keys apply, the game adds about 6 GB after its first frame, and the F7 build throttles compiles only under about 4 GB available; so free memory at the start (8,000 MiB or more after a restart, C5.29) is the first lever, before lmkd acts. RAM saver is unmeasured here. Refines L7.8. |
| L18.31 | D18.131, D11.14, D3.7, C10.1 | One UI 9's driver reports 512.800.64, that is 0x80320040, the Adreno 830 build Banana Native lists as known good, so an update would keep Recommended's system driver for Ocarina [inferred]. It is no reason to update: C10.1 holds |
| L18.32 | D18.133, D18.135, D7.23 | With prewarm on and a long key list the map count reached 80 % two minutes after loading on an Odin 3 (D18.133); the F7 build has the arena, but a prewarm-heavy first session on this phone should still be watched with `f7 maps log` (D18.135, D7.23) |
| L18.33 | D18.145, D18.146, D3.7 | The Fold 7's driver reports 0x80320027: major 512, minor 0x320 = 800, so `qcom_old` is false. Ocarina's page offers the system driver (D3.7), no game offers it Turnip by the 512.800 rule, and the pipeline prewarm stays on by default on this phone (D18.146). Refines D18.44. |

## Conclusions

| ID | From | Conclusion | Status |
|---|---|---|---|

## Settings: what can be changed without building anything

| ID | Setting | Where | Effect | State | From |
|---|---|---|---|---|---|

## Builds: what could be made, and what would prove it

| ID | Build | Rests on | Proof | Status |
|---|---|---|---|---|

## Open items: the data still missing

| ID | The missing data | How to get it | Needs | We expect | It decides |
|---|---|---|---|---|---|
| O18.12 | The share of each five-second window spent at each GPU step | A Banana Native F7 pace-line change: the minimum and maximum clock, or the share per step, in the window | a build change in `banana/` | Splits the hot windows' clock labels, so D5.226's 28–64 ms narrows [inferred] | D5.226, L5.54, D5.112, L11.34 |
| O18.13 | **Partly answered by D18.15, D11.19 (on this phone Qualcomm's driver does not advertise placed maps and a placed map fails; what Turnip V30 offers is open).** Was: "What the Fold 7's Qualcomm driver and Turnip V30 advertise for placed maps, and whether an unadvertised placed map works" | Run Settings › Help › Readiness check with each driver and read the readiness file (`placed.unadvertised`) and the two test maps' log lines | phone, Banana Native | Qualcomm's stock driver lacked `VK_EXT_map_memory_placed` on other Adreno 830 phones (D3.4); the probe runs only if it also lacks `VK_KHR_map_memory2`, which is unread. Turnip lists `VK_EXT_map_memory_placed` (D12.367; in Mesa since before June 2024, read in the clone, so before V30's base), so V30 most likely takes the two test maps instead [inferred] | D18.123, D3.4 |

## Where the detail is

| ID | Topic | Read | What is there |
|---|---|---|---|
