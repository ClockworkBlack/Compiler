# 5 Dec: predictive models (frame time, heat, a scored record of predictions)

Three things the chain lacked, built from the phone's own logs of 3–4 December and staged in the chain's form. Staged, not in the chain: nothing here changes `chain/` or `research/STATE.md` until a session folds it in.

**Result first.**
- **Frame time is not the slowest of three stages.** The replay thread records, then waits for the encoder, so their times add: period = max(1000 / cap, replay + encoder − their overlap, GPU + 3.7 ms). That form fits 716 five-second windows to 2.0 %; max(recording, encoder, GPU) misses by 14.3 % and says 16 fps at the cooled porch, where 12 was measured (KL1).
- **20 fps outdoors needs about 1,740 draws a frame or fewer** with the threads on cpu0–5, where Android put them (about 1,450–2,050), 44 % under the porch's 3,084. Where the threads run is a second lever: run E's first porch minute, with cpu6–7 at their cap, ran 55–67 ms a frame at 3,080 draws, 26–53 % faster than this fit. The GPU is not the limit there above about 650 MHz (KL4, KC2).
- **The cooled run left CPU clock unused.** Its threads ran on cpu0–5 at about 2,745 of 3,532 MHz while the prime cores were mostly idle; Banana Native's Use fast cores and live `DM_VK_AFF_*` switches can move them without a build (KO2); inside each run the encoder does speed up with clock (KL6, KC3). This corrects the 5 Dec expert pass (XC2).
- **Heat.** The thermal model describes the bare phone to 0.7–0.8 °C but forecasts the time to status 2 only when tied to run A's one measured heating. Tied so: from a start at headroom 0.70, status 2 after about 46 s (29–76); from 0.60, about 116 s; from 0.50, about 202 s (KL11). The first 15 s of play add about 0.13 of headroom whatever the cooling, and the bare title screen fell to 0.69–0.71, still falling (0.61–0.65 from rest) (KL12, KL13).
- **With the cooler on, headroom misleads**: it stepped by 0.11–0.14 in seconds, once as the view changed and the cooler was re-seated, once as the AC went off; and the clocks stood at their top at headroom 0.9, in a view the bare phone only reached at 0.97–1.00 (KL14).
- **The record of predictions is now scored**: 14 chain predictions met the phone on 3–4 Dec (7 held, 2 partly, 5 failed); every miss on frame time was optimistic, and all rested on the view being bound by the GPU and by heat (KL16). 15 forecasts are registered before their runs.

## Files

| File | Holds |
|---|---|
| [data.md](data.md) | KD1–KD18: what the logs show, each checked at its source |
| [logic-and-conclusions.md](logic-and-conclusions.md) | KL1–KL16, KC1–KC8, and what each changes when folded in |
| [open.md](open.md) | KO1–KO9, each with what we expect |
| [predictions.tsv](predictions.tsv) | KP1–KP52: the record of predictions, one row each. Edit only `status`, `observed`, `observed_source` when data arrives |
| [scores.tsv](scores.tsv) | Written by [score.py](score.py): per row and per kind |
| [windows.tsv](windows.tsv) | 1,016 five-second windows of the five stored logs with the frame's cost split, written by [extract.py](extract.py) |
| [frame-model.json](frame-model.json), [frame-validation.tsv](frame-validation.tsv), [frame-forecast.tsv](frame-forecast.tsv) | Written by [frame_model.py](frame_model.py): fitted numbers with intervals; every check; the forecast grid (draws × GPU clock × cap) |
| [thermal-model.json](thermal-model.json), [thermal-validation.tsv](thermal-validation.tsv), [time-to-status.tsv](time-to-status.tsv) | Written by [thermal_model.py](thermal_model.py): the three-member ensemble; every check; seconds to status 1 and 2 by start headroom and view |

IDs take the prefix K (KD data, KL logic, KC conclusions, KO open items, KP predictions).

## For a program or an AI reading this

- **Predict a frame period** (ms), cool regime (cooler on, status 0): `max(1000/cap, (14.4 + 0.00923 D) x^-0.95 + (-5.3 + 0.02145 D) x^-0.60 - (3.0 + 0.00541 D) x^-1.05, (7.96 + 0.01306 D) (1200/f)^0.83 + 3.7)`, D = draws a frame, f = GPU MHz, x = min(cap of cpu0–5, 2745) / 2745. Exact values and intervals: `frame-model.json` › `parameters`. Give about ±28 % as the 90 % range for a view not in the fit (1.645 × the 17 % RMS error on 23 transition windows, if normal).
- **Look a forecast up**: `frame-forecast.tsv`, by `draws` and `gpu_mhz`; `p_holds_19.5` and `p_holds_29.3` are the chances the median fps holds a 20 or a 30 cap.
- **Time to a thermal status**: `time-to-status.tsv`, by `start_headroom` and `view`; use `s_to_status2` with `s2_lo`, `s2_hi` (tied to run A), not the `_raw` column.
- **Valid for**: Ocarina of Time on Banana Native F7 build `3924821`, the Qualcomm driver, 950–3,400 draws, GPU 525–1,200 MHz, threads on cpu0–5 as Android placed them; heat: the bare phone, open on a stand, room 20–21 °C, a start at 0.80 or less. Outside that the checks failed (KL2, KL10).
- **Score a result**: fill the row in `predictions.tsv`, run `score.py`.

## windows.tsv

One row a "pace" line, joined with the "pace cost" line of the same frame. `run`: `d1-2330` and `d2-1624` (the hot starts of 1 and 2 Dec, older builds), `warmup` (3 Dec title screen), `run-a` (bare), `run-e` (cooler). `t_s` seconds since the log's first frame; `frames` in the window; `interval` the game's present interval; `gpu_ms_p50/p90` GPU busy a frame; `span_ms_*` recording start to GPU end; `rec_ms` the replay recording's wall time and `rec_cpu_ms` its CPU time; `*_mhz_now` / `*_mhz_cap` one sample a window; `floor_pct` the GPU clock floor. From the cost line: `rec_draws_ms`, `rec_texprep_ms`, `rec_substart_ms`, `rec_wait_slot_ms` (waiting for the GPU), `rec_commit_ms`, `rec_enc_drain_ms`, `rec_other_ms` (parts of the recording); `replay_core_ms`, `enc_core_ms` (thread on a core) and `*_runq_ms` (waiting for a core); `enc_blocked`, `enc_preempted` (switches a frame); `enc_*_ms` / `enc_*_n` the encoder's calls; `drawpath_us` a draw.

## Method

- **Fits**: least squares on a grid over each exponent (the rest is linear), one pass dropping residuals beyond 4 scaled MADs. GPU time on the relative error, CPU stages on the absolute.
- **Intervals**: moving-block bootstrap, blocks of 12 windows (one minute) inside each run, 1,000 resamples, percentile, fixed seed. The windows are strongly autocorrelated (XD12), so no interval treats them as independent.
- **Checks**: in sample, the form against measured stage times; out of sample, the fit on the two fixed views against the walks between them; the GPU fit across runs and on the older logs; the thermal fit with the heating transient left out, on the cooled run's first seconds, on the 2 Dec hot start and on the 3 Dec title screen. Failures are kept in `predictions.tsv` (KP29–KP38).
- **Two CPU regimes**, fitted apart, because the threads ran on different clusters in the two runs (KD9). The cool regime is the one a floor can be proven in.
- **Thermal**: two states and a power proxy, not watts (KO4). Three members (clock exponent 1, 2, 3); the forecast table is each member's closed-loop run (the phone's cap table from run A, the load from the frame model), scaled by run A's measured time over that member's time for run A's start.
- No AI and no network in any script; numpy only.

## Where this overrules the 5 Dec expert pass

| What the expert pass said | Its lines | Now |
|---|---|---|
| Run A's porch was GPU-bound | XL5 | Co-limited: chain 79.5 ms, GPU + c_g 79.9 ms (KD4) |
| More CPU clock did not shorten the encoder | XL6, XL7, XC2 | Across runs the threads sat on different clusters; inside a run the exponent is 0.5–0.7, time confounding it (KL6) |
| GPU ≈ 7.5 + 0.0133 ms a draw, from two points | XL8 | 7.96 + 0.01306, α 0.83 (0.79–0.87), from two views and their walks (KL2) |
| Frame rates sit on whole refreshes | XL4, XC3 | Not shown by the logs (KL8); needs each frame's present time (KO8) |

## Checks

Rebuild everything, from the repository root: `python3 chain-inbox/2026-12-05-predictive-models/extract.py`, then `frame_model.py`, `thermal_model.py`, `score.py` in that folder (about two minutes). `python3 kit/f7.py chain audit` and `chain index --write`, 5 Dec.
