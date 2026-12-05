# Merging report 13: how the chain works, what is already wired in, what is left

Written 4 December 2026 on branch `ccr-efbcff19-7szj66`.

## 1. The chain this repository uses

Every study here moves a claim through the same five links. Report 12 and the FPS research both follow it; this folder does too, with the FPS file layout.

| Link | What it is | Where it lives | In this folder |
|---|---|---|---|
| 1. Note | One researcher per angle. A claims table (`id`, statement, value, grade, source, source date, device and conditions), quotes, working tables, levers, contradictions with earlier reports, dead ends, open questions, sources. Raw: never edited after the check | `research/fps/notes/*.md`; report 12's `evidence/*.md` | `notes/gap-*.md` |
| 2. Fact-check | A second reader re-opens the source of the note's decisive claims (12 per angle) and tries to refute them. Four sections: verdicts, statements as the report should carry them, new findings, pages to keep out. **It overrules the note** | `research/fps/notes/verification/*.verify.md` | `notes/verification/gap-*.verify.md` |
| 3. Ledger | Every checked claim as it stands, one line each, with its label and source | `research/fps/08-claims-ledger.md` | `claims-ledger.md` |
| 4. Report | Written from links 2 and 3, result first, with the labels [F7], [8E], [other], [doc], [vendor], [report], [inferred], [lead] | `research/fps/01`–`07`; `research/12-fold7-heat-fix/README.md` and `01`–`08` | `README.md` |
| 5. Memory | The facts, statuses and open items a new session must know; the map; the log of overturned statements | `research/STATE.md`; `research/README.md`; the corrections log in the root `README.md` | done, see section 2 |

The order of authority runs the other way: a measurement on the phone beats `STATE.md`, `STATE.md` beats a report, a report beats its ledger's older rows, a fact-check beats its note.

Claim ids in this folder (`error-bars-NN`, `cpu-heat-NN`, `gpu-clock-NN`) do not collide with any id in the FPS notes or report 12's evidence.

## 2. Already wired in by this branch

A plain `git merge` of this branch brings these along; nothing else is needed for the folder to be found and used.

| File | Change |
|---|---|
| `research/README.md` | A row for this folder at the top of "Newest first" |
| `research/STATE.md` | Date line; one sentence added to "Not read yet"; open items 1 and 5 extended; a new open item 10 |
| `README.md` (root) | Three rows in the corrections log |

If `research/STATE.md` conflicts on merge, keep the other side and re-apply the four pieces quoted in section 4.

## 3. Not applied: edits to the older reports

This study did not edit reports 12, FPS 02 or FPS 07, or the kit. Each edit below is small and comes from a fact-checked claim. When one is made, add a row to the "Stale statements fixed" table in `research/STATE.md`. *5 Dec 2026:* items 1 and 12 are made, with rows in [research/STALE-FIXED.md](../STALE-FIXED.md), which now holds that table; the rest wait.

| # | File and place | Says now | Change to | From |
|---|---|---|---|---|
| 1 | `research/12-fold7-heat-fix/01-log-analysis.md` section 5; `README.md` section 2 ("Scaled to full clock that is about 40 ms, about 20 fps") | Both clock steps give the same full-clock figure, which is the log's own check | The windows marked 160 MHz read 210–305 ms and those marked 222 MHz read 209–346 ms, so the log has no such check. Outer bound 28–64 ms at full clock (16–36 fps); 38–47 ms if the clock label lags one window. A lead | `error-bars-25`, `-26` |
| 2 | `research/12-fold7-heat-fix/01-log-analysis.md` section 7 | Skin temperatures of 49.8, 48.9 and 46.5 °C | Keep the differences; drop the absolute values (Samsung's thresholds are unread, and the reported temperature need not be the real one) | `error-bars-12`, `-13` |
| 3 | `research/12-fold7-heat-fix/07-power-budget.md` section 1 | 3.6 W (3.3–3.8) | 3.6 W (3.1–4.1) | fact-check, error bars, section 1 |
| 4 | `research/12-fold7-heat-fix/07-power-budget.md` section 4 | Verdict against a 3–4 W budget | Add: FPS 02 works with 3–6 W; against that the same need fits about half the time | `error-bars-54` |
| 5 | `research/12-fold7-heat-fix/07-power-budget.md` section 6 | The readings that replace the estimate (none is a CPU reading) | Add the CPU readings of this report's section 3 | `cpu-heat-30`, `-36` |
| 6 | `research/12-fold7-heat-fix/evidence/L4-…md`, finding L4-6 | Replay and encoder threads use little CPU at these frame rates | Add: at 20 fps the same per-frame cost is about two full cores; the slower thread bounds the logged scene at about 16–21 fps | `cpu-heat-24` |
| 7 | `research/12-fold7-heat-fix/08-proof-plan.md`, item K | `DM_VK_AFF_ALL=63` as a late A/B | Move it to straight after run A; state that the sign is unknown | `cpu-heat-08` |
| 8 | `research/fps/02-fold-7-heat-power-and-samsung-limits.md` bottom line and section 2 | About 58 fps; 58–66 | Label 58–66 as the cautious target; add "median of ten runs 52 % (47–64 %), break-even 47–64 fps" | `error-bars-41` |
| 9 | `research/fps/02-…md` section 1.7; `research/fps/notes/gap-power-budget.md` rule | Check watts against "2 % per 5 minutes" | Check against the percent drop over the whole run (±9 % over 30 minutes, ±50 % over 5) | fact-check, error bars |
| 10 | `research/fps/07-proving-a-30-fps-floor.md` section 1 | Strict: at most 1 % late in every minute | Add: passes reliably only at a true late share of about 0.5 %; count late events too | `error-bars-39` |
| 11 | `research/fps/07-…md` section 2 (line 65) | Perfetto is not usable for these games | Only FrameTimeline is not; the GPU clock, CPU clock, heat and battery sources are, and are untried | `gpu-clock-01` to `-11` |
| 12 | `research/fps/07-…md` section 5 | Three runs per arm | Four per arm, alternated A B B A, or six pairs | `error-bars-46` |
| 13 | `kit/README.md` symptom table; the warning in `kit/f7kit/bench.py` | This firmware does not let adb read the GPU clock | *Withdrawn 5 Dec 2026:* it was tested: `f7 doctor` was refused `gpuclk` on 2 and 3 Dec (chain D11.12; inbox RD4), so the kit's line stands. Was: "adb could not read the GPU clock in this run". It has not been tested on the Fold 7 | `gpu-clock-22` |

Kit work this report asks for (none done here; all 153 tests are untouched):

- `f7 doctor`: try `gpubusy`, `thermal_pwrlevel`, `/sys/kernel/gpu/*` and the real `/sys/devices/platform/soc/*kgsl-3d0/…` path, and record which files answer; keep the whole of `dumpsys performance_hint`'s headroom lines.
- `f7 bench`: `scaling_max_freq` per cluster and a `time_in_state` snapshot at the start and end.
- `stats.py`: a Wilson interval and a late-event count in `floor_test()`; no `low1_fps` in `compare()` or `repeatability()` under a cap; no "wins" below four runs per arm.
- `f7 trace`: a wrapper around recipe A of the GPU-clock note, once the probe passes.

## 4. The `STATE.md` lines, for a conflicted merge

Under "The phone", in "Not read yet", after the existing list:

> Also unread (report 13): whether Perfetto's `power/gpu_frequency` event exists on this kernel, and whether the phone reports any measured energy (`dumpsys batterystats --measured-energy`).

Open item 1, appended:

> Add report 13's five-minute probe (`research/13-measurement-gaps/README.md`, section 4) and its three CPU readings (section 3) to the same sitting.

Open item 5, appended:

> Report 13 adds: a Wilson interval and a late-event count in `floor_test`, no 1 % low in `compare` or `repeatability` under a cap, no winner below four runs per arm.

New open item 10:

> **Report 13's corrections to reports 12, FPS 02 and FPS 07** are listed: `research/13-measurement-gaps/MERGE.md`, section 3 (13 edits; items 1 and 12 were made on 5 Dec and item 13 is withdrawn). The main one: report 12's "about 20 fps at full clock" is a lead (28–64 ms outer bound), not a result.

## 5. Check before merging

- `cd kit/tests && F7_LOG_DIR=/tmp/f7-logs python3 -m unittest`: no code changed, so the count stays at 153.
- No game material, no personal details: the folder holds text only, and quotes the 1 December log only by line number and by figures already in report 12.
