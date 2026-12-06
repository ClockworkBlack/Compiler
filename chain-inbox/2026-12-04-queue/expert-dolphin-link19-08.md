# expert/dolphin, link 19: game-INI pitfalls and checks; Dolphin's tests, logs, recorders, debugger, tools, fault-finding on the phone, bisecting and bug reports

> **Slice:** `expert-dolphin-link19-08` · **Prefix:** `QX` · **Sections:** 19 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 0 of 0 data lines (as staged: 17 of 26)

> **Folded into the chain on 6 Dec 2026:** QXD1–QXD26 are chain rows: QXD1 is D19.225, QXD2 is D19.226, QXD3 is D19.227, QXD4 is D19.228, QXD5 is D19.229, QXD6 is D19.230, QXD7 is D19.231, QXD8 is D19.232, QXD9 is D19.233, QXD10 is D19.234, QXD11 is D19.235, QXD12 is D19.236, QXD13 is D19.237, QXD14 is D19.238, QXD15 is D19.239, QXD16 is D19.240, QXD17 is D19.241, QXD18 is D19.242, QXD19 is D19.243, QXD20 is D19.244, QXD21 is D19.245, QXD22 is D19.246, QXD23 is D19.247, QXD24 is D19.248, QXD25 is D19.249, QXD26 is D19.250; QXL1–QXL3 are L19.46–L19.48; QXO1 is O19.19. Section 2 of note 09 staged nothing new and is cited from M42.4; the "How to check", "Pitfalls" and "In flux at the pin" sections of note 08 are cited from the rows and from M42.4.

These sections give the chain the tools to diagnose NFL Street in Dolphin on the phone without root: which log types to switch on (all are off by default), the logcat filter, a layer-by-layer method to separate app, storage, input, driver, shader stutter, CPU and heat, the FIFO log (.dff) that replays a scene's GPU work without the game's CPU code, and how Dolphin numbers its Android builds. The most important findings: Android's version code is twice the first-parent commit count, so a build from a shallow clone cannot install over an official one, and the expert note's own correction stands that `Tools/run-unit-tests-android.sh` reports a sum of exit statuses, not a count of failing tests. Several debugging fixes (`d02fc5f4` log formatting cost, `a95137ad` FIFO bounds) are master-only, not in 2609b.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| Pitfalls | [expert/dolphin/08](../../expert/dolphin/08-config-and-game-inis.md), "Pitfalls" | QXD1, QXD2 | — |
| How to check | [expert/dolphin/08](../../expert/dolphin/08-config-and-game-inis.md), "How to check" | QXD3 | — |
| In flux at the pin | [expert/dolphin/08](../../expert/dolphin/08-config-and-game-inis.md), "In flux at the pin" | QXD4 | D19.55 (GN7.ini changes by version) |
| 1. The model in one screen | [expert/dolphin/09](../../expert/dolphin/09-testing-debugging-tools.md), section 1 | QXD5 | — |
| 2. Map | [expert/dolphin/09](../../expert/dolphin/09-testing-debugging-tools.md), section 2 | nothing new: a file index; the paths are cited in the staged lines | — |
| 3. The unit test harness (host-side) | [expert/dolphin/09](../../expert/dolphin/09-testing-debugging-tools.md), section 3 | QXD6, QXD7 | — |
| 4. What each test directory covers | [expert/dolphin/09](../../expert/dolphin/09-testing-debugging-tools.md), section 4 | QXD8 | — |
| 5. Running the tests | [expert/dolphin/09](../../expert/dolphin/09-testing-debugging-tools.md), section 5 | QXD9 | — |
| 6. Adding a test | [expert/dolphin/09](../../expert/dolphin/09-testing-debugging-tools.md), section 6 | QXD10 | — |
| 7. Continuous integration and automated checks (host-side) | [expert/dolphin/09](../../expert/dolphin/09-testing-debugging-tools.md), section 7 | QXD11 | — |
| 8. Recording and replay as software | [expert/dolphin/09](../../expert/dolphin/09-testing-debugging-tools.md), section 8 | QXD12, QXD13, QXD14 | — |
| 9. Logging (host-side machinery) | [expert/dolphin/09](../../expert/dolphin/09-testing-debugging-tools.md), section 9 | QXD15, QXD16, QXD17 | — |
| 10. The debugger and the GDB stub (interfaces) | [expert/dolphin/09](../../expert/dolphin/09-testing-debugging-tools.md), section 10 | QXD18 | — |
| 12. DolphinTool, DSPTool and the scripts | [expert/dolphin/09](../../expert/dolphin/09-testing-debugging-tools.md), section 12 | QXD19 | D19.52 (convert RVZ or GCZ to ISO first) |
| 13. Locating a host-side problem on the phone, layer by layer | [expert/dolphin/09](../../expert/dolphin/09-testing-debugging-tools.md), section 13 | QXD20, QXD21 | — |
| 14. Bisecting between development builds | [expert/dolphin/09](../../expert/dolphin/09-testing-debugging-tools.md), section 14 | QXD22, QXD23 | — |
| 15. Bug reports | [expert/dolphin/09](../../expert/dolphin/09-testing-debugging-tools.md), section 15 | QXD24 | — |
| Invariants | [expert/dolphin/09](../../expert/dolphin/09-testing-debugging-tools.md), "Invariants" | QXD25 | — |
| Pitfalls | [expert/dolphin/09](../../expert/dolphin/09-testing-debugging-tools.md), "Pitfalls" | QXD26 | — |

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

`expert/dolphin/03-jit-infrastructure.md`, "How to check", and `expert/dolphin/04-jitarm64.md`, "How to check", say a pass of `Tools/run-unit-tests-android.sh` is 'Total failed tests: 0'. The script (`Tools/run-unit-tests-android.sh` at the pin) sums the exit statuses of everything in the directory, including the pushed `Sys/` folder, which it cannot run or delete, so the total is probably non-zero even when every gtest case passes; `expert/dolphin/09`, section 5 already says so. Read again on 6 Dec: notes 03 and 04 now already say the total is a sum and probably not 0, so the stale reading is gone from them and the chain link keeps no correction of it. The staged line is QXD9; QSD16 in `expert-dolphin-link19-03` was written to match it.
