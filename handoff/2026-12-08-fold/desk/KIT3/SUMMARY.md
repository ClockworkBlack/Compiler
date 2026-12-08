# KIT3 summary (8 Dec 2026)

- **Changed (commits `86a0d97`, `5c41462`):** `f7 ab`, `f7 compare` and `f7 report` give each run's frame step-downs and the minutes to the first, from the game's Share log copied into the run folder (`bench.frame_steps`: the first file by name that `heat log` reads as a runner log, the kit's own files skipped, `logcat.txt` last). A step-down is a `frame step: hold A → B` line that raised the hold for any reason but a cap change (`heatlog.own_steps`, `heat log`'s own rule, moved out unchanged). Minutes run on the game's `[longframe]` clock. With no app log the line reads "no app log", never 0. `ab-summary.json` keeps the counts. `--help` and `kit/README.md` say so.
- **Tests:** 9 new (`test_frame_steps.py`), all 9 failing on the old kit (MEASURED). Full run: 403 tests, last line `FAILED (failures=1)` (MEASURED). The one failure is `test_verify`'s V30: `STATE.fixes.md` still gives 394 tests until the orchestrator applies `STATE-EDITS.md`.
- **`chain verify`:** 19 pass, 1 fail (V30, same cause), 3 skipped (they need the network) (MEASURED).
- **Reviewer (opus, high) on `review.diff`:** found both plants, 2 of 2 (MEASURED): `steps[-1]` for the first step's minutes, and a 0 count printed as "no app log".
- **Real findings, applied in `5c41462`:**
  - Two tests could not fail on what they claimed to check: the logcat-last test and the kit's-own-files test. Each now fails with its guard removed (MEASURED).
  - `ab` read every folder twice; it now reads each once.
  - `ab`'s step lines now use the run numbers from the whole order.
  - The copy hint now names Banana Native.
  - The README now notes that `logcat.txt` covers only the capture.
- **Decisions (`decisions.jsonl`), dry run's last line:** `would write (add --write): 0 folded in (), 0 already in the chain, 0 held back, 3 edits, 0 pages opened, 0 problems` (MEASURED). The edits are D7.51 (fact and source) and D7.53. The STATE text is in `STATE-EDITS.md`: STATE.fixes.md 394 → 403, open item 5 in STATE.md and STATE.open-items.md, and FPS 07 gap 7, which the reviewer notes still says open.
- **Budget:** the 5-hour window read 87 % before the reviewer and 88 % at the end; weekly 23 % (MEASURED, the probe). The reviewer used 137,152 tokens (MEASURED, its usage line).
- **Caution:** at a 30 cap Banana Native v0.3.54 writes no step line (chain D7.33), so a 0 there says nothing (ESTIMATED from the source as D7.33 reads; not run on the phone).
