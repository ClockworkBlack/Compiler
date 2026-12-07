# Link 6, page 2: Ocarina's picture, and the F7 build of Banana Native, continued

Page 2 of [link 6](06-ocarina-picture-and-build.md), whose first page holds the question, what the link rests on and the earlier lines. Lines here continue link 6's numbering (`python3 kit/f7.py chain next 6` gives the next free IDs) and are never moved to another page.

## Data

| ID | Fact | Label | Source |
|---|---|---|---|
| D6.45 | Owner's Fold 7, Ocarina on Banana Native F7 build 4, second session of 2 Dec 2026: 197 `took … ms (prewarm)` lines (logging limit 200), all graphics-pipeline cache misses, 52–1,538 ms each, median 126 ms, 35.5 s in all, over half the prewarm list's 65.3 s; thermal status 2 throughout, CPU caps 960 / 1,017 to 2,400 / 2,438 MHz | [F7] | [research/12-fold7-heat-fix/03-runner-cool-profile](../research/12-fold7-heat-fix/03-runner-cool-profile.md), section 5; [2 Dec log](../research/12-fold7-heat-fix/logs/2026-12-02-162444-fold7-oot-hot-start-closed-for-memory.log), line 1249 |
| D6.46 | Owner's Fold 7, 1 Dec 2026 log (Banana Native test build `775548b`, Keep cave walls on), ten heavy five-second windows (lines 1342–1591; status 4, GPU 160–222 MHz, CPU caps 1,363 / 1,401 to 1,996 / 1,958 MHz, 2,409–3,134 draws): encoder thread on a core 48.2–74.7 ms a frame, over 50 in nine; replay thread 43.0–72.2 ms. Refines D6.33: the per-call cost measured in all ten heavy windows of 1 Dec. Refines D18.103: all ten heavy windows, three of them at lower caps. | [F7] | [research/12-fold7-heat-fix/evidence/L4-where-the-runner-uses-the-cpu-and-the-cool-profile](../research/12-fold7-heat-fix/evidence/L4-where-the-runner-uses-the-cpu-and-the-cool-profile.md), "Found by the re-check"; [1 Dec log](../research/12-fold7-heat-fix/logs/2026-12-01-233021-fold7-oot-banana-f7.log), lines 1342–1591 |
| D6.47 | In the same ten heavy windows of the owner's 1 Dec 2026 log, the encoder's `passes` group took 28.41–41.33 ms a frame, 55.1–61.9 % of the encoder's time on a core: 1,370–1,819 calls a frame at 20.2–26.5 µs a call (median 22.2) | [F7] | [research/12-fold7-heat-fix/evidence/L4-where-the-runner-uses-the-cpu-and-the-cool-profile](../research/12-fold7-heat-fix/evidence/L4-where-the-runner-uses-the-cpu-and-the-cool-profile.md), "Found by the re-check"; [1 Dec log](../research/12-fold7-heat-fix/logs/2026-12-01-233021-fold7-oot-banana-f7.log), lines 1342–1591 |
| D6.48 | Owner's Fold 7, 1 Dec 2026 log (test build `775548b`): its one `replay up to frame` line over the heavy scene, line 1419, averages 1,211 draws and 333 render passes a frame over frames 1,501–1,800, which start in menus and save load (43 draws to frame 1,613); heavy windows begin near frame 1,700 (2,751 draws at 1,702). Log ends at frame 1,910 | [F7] | [research/12-fold7-heat-fix/evidence/L4-where-the-runner-uses-the-cpu-and-the-cool-profile](../research/12-fold7-heat-fix/evidence/L4-where-the-runner-uses-the-cpu-and-the-cool-profile.md), "Found by the re-check"; [1 Dec log](../research/12-fold7-heat-fix/logs/2026-12-01-233021-fold7-oot-banana-f7.log), lines 1419, 1590 |

## Logic

| ID | From | Therefore |
|---|---|---|

## Conclusions

| ID | From | Conclusion | Status |
|---|---|---|---|
| C6.7 | L6.14, L7.36 | Keep Automatic settings off; judge Ocarina by the late-frame floor, not report 12's pass test | **Partly replaced by C7.8, D5.193, D5.195: report 12's cap rows became notes on 5 Dec, and its test is kept beside the late-frame test; keeping Automatic settings off stands.** Was: "holds (5 Dec)" |

## Settings: what can be changed without building anything

| ID | Setting | Where | Effect | State | From |
|---|---|---|---|---|---|

## Builds: what could be made, and what would prove it

| ID | Build | Rests on | Proof | Status |
|---|---|---|---|---|

## Where the detail is

| ID | Topic | Read | What is there |
|---|---|---|---|
