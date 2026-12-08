# 02: chain-inbox/2026-12-05-predictive-models (frame-time model, thermal model, scored record of predictions: KD1–KD18, KL1–KL16, KC1–KC8, KO1–KO9, KP1–KP52)

*The reviewer's report of 5 December 2026, as written, kept as the evidence behind the fixes. Only its scratch paths were shortened. This session read each finding again at its source before changing anything; the [README](README.md) says what changed and which findings were not taken up, and why.*
Reviewed 5 Dec 2026. Sources read: every file of the folder at `7cdab40` (README.md, data.md, logic-and-conclusions.md, open.md, predictions.tsv, scores.tsv, extract.py, frame_model.py, thermal_model.py, score.py and all their outputs); the phone's logs in `research/12-fold7-heat-fix/logs/` (run A `2026-12-04-013335-…`, run E `2026-12-04-030731-…`, the 3 Dec warm-up, the 1 and 2 Dec logs) and `2026-12-04-run-e-notes.md`; `chain-inbox/2026-12-04-fold7-runs/` (timeline.tsv; RD5, RD15, RD19, RD30, RD32, RL1, RL5, RO2; its first commit `bfc2685`); `chain-inbox/2026-12-05-expert-measurement-gaps/` (XD2, XD4, XD5, XD9, XL3, XL5, XL9, XO3); `research/14-expert-measurement-gaps/README.md` lines 3 and 89; `chain/09-next-data.md` lines 24–33; D6.26; `git log` of `0b8ab8a`, `87bf337`, `47903a4`, `bfc2685`, `bf0c40d`, `7cdab40`; clones `wine` (tag `wine-12.0-rc1`), `gamenative` (tags) and `out/refs/gamenative.txt`, `banana` (`f906fa0` and `v0.3.54`: `vka_enc.c`, `vka_worker.c`, `vka_ctl.c`, `nxlaunch.c`, `GameActivity.java`, `GameSettings.java`, `Prefs.java`, `strings.xml`); `banana/withdrawn/0005-…patch`; `chain-inbox/audit.json`.

**Reproduction.** In a scratch copy, not kept (only the repository root and the kit path changed), `extract.py`, `frame_model.py`, `thermal_model.py` and `score.py` rebuilt all eight generated files **byte for byte** (md5 equal): windows.tsv, frame-model.json, frame-validation.tsv, frame-forecast.tsv, thermal-model.json, thermal-validation.tsv, time-to-status.tsv, scores.tsv. predictions.tsv is hand-kept input and was not changed. An independent parser of the raw logs (my own regexes, not the kit's) matched windows.tsv in 31,466 values across 31 columns. The one difference is the 1 Dec log's `cap_fps` at line 1246 (0 against 30), which no KD line uses. `t_s` (first long frame plus summed window lengths) lags the logs' own long-frame clock by at most 5.4 s over run A's 41 minutes; that changes no KD figure.

## Counts
| Verdict | Data lines |
|---|---|
| primary-ok | 14 |
| repo-ok | 0 |
| drift | 3 |
| wrong | 1 |
| stale | 0 |
| unverifiable | 0 |

The phone's logs are the primary source here. The record of predictions (KP1–KP52) is judged in the findings and the last table:
- 1 row is stale (KP4).
- 2 rows were not written before their outcome (KP27, KP28).
- 3 rows were scored outside their stated condition (KP16, KP19, KP24).
- 1 row's range is wrong (KP34).

## Every data line
| ID | Verdict | Checked at | Note |
|---|---|---|---|
| KD1 | primary-ok | windows.tsv `fps`, `rec_ms`; frame-validation.tsv "identity: period = recording" | Median −0.15 ms, mean absolute 0.35 ms (0.8 %) over 716 windows. Exact |
| KD2 | primary-ok | windows.tsv; run E line 14550 ("recording 82.4 ms", "a command buffer slot's GPU work 0.1", "encoder drain 39.0", "replay thread on a core 43.8 ms") | Mean absolute 0.68 ms (1.2 %), bias +0.60 ms. Exact |
| KD3 | primary-ok | `scene_medians.E_porch_seated`, recomputed | Exact. "19.7 ms … while the replay thread still recorded" is E − drain, a lower bound: the encoder is switched out 9 times a frame, blocked |
| KD4 | drift | `scene_medians.A_porch`; per-window chain against GPU + c_g | Figures exact. "Contradicts XL5" overreaches: co-limited, GPU + c_g 79.9 ms against chain 79.5 ms (F4) |
| KD5 | primary-ok | `scene_medians.E_house`, `A_house` | Exact |
| KD6 | primary-ok | windows.tsv `rec_wait_slot_ms` by `gpu_mhz_now` | 40 windows, all run A, 525–832 MHz; medians 3.65 (44), 1.90 (143), 1.65 (100); 0.1–0.6 from 832 MHz up |
| KD7 | primary-ok | run-e, 950–1,100 draws, cap 30, by `cpu0_mhz_cap` | Exact; the cap and time correlate 0.75 (F12) |
| KD8 | primary-ok | run-a, 3,200–3,400 draws, cap 20, by `cpu6_mhz_cap` | Exact (39.55 and 57.45 printed as 39.6 and 57.4); omits 1,401 MHz (2 windows) and 2,438 MHz (1) |
| KD9 | primary-ok | `cluster_use`; `cpu0_mhz_now`, `cpu6_mhz_now` | Exact. One clock sample per cluster per window; the logs record no thread's core |
| KD10 | primary-ok | run-e from 1,640 s, over 2,500 draws (74 windows) | Exact |
| KD11 | primary-ok | windows.tsv `enc_*`; run E line 14550 ("passes 32.11 (1819)", "9 blocked / 5 preempted switches") | Exact |
| KD12 | drift | `[longframe]` lines, E 1,650–2,020 s, A 1,600–2,440 s (both at 60 Hz) | The same ≤2.0 ms rule gives 19 % of 31, not 16 % (F13). Conclusion unchanged |
| KD13 | primary-ok | run A lines 2462 ("headroom 0.70"), 2698 (0.77), 2745 ("thermal 1, headroom 0.84"), 2905 ("thermal 2, headroom 0.92"), 4359 (1.00) | 10.4, 15.4, 40.5 and 175.6 s after 633.34 s. Exact |
| KD14 | primary-ok | windows.tsv `headroom`, `gpu_mhz_cap`, `cpu0_mhz_cap` | Figures exact, but each band is one view: porch, house, run A's walks (F3) |
| KD15 | wrong | run E lines 10589, 10647, 10665 (timeline 03:24:54–03:25:09), 12918–13006; notes lines 22, 25 | First step came as the view changed house to porch and the cap 30 to 20, at 16–19 fps; the second came as the AC went off (F3) |
| KD16 | primary-ok | run A lines 3651 ("headroom 0.96", 720 draws), 3719 (0.90, 195 draws), 3863 (0.95), 4487 (0.99), 4519 (0.96) | Exact |
| KD17 | primary-ok | run E lines 1220 (0.55), 1437 (0.68), 1517 (0.71), 1672 (0.73), 1940 (0.74) | Exact, counted from the quiet window at 208.33 s |
| KD18 | drift | run-a and warmup title-screen rows | Run A reached 0.71 at 123 s, not 130 s. Leaves out run E's bare title screen from rest, 0.61–0.65 (F11) |

**Build and version.** The folder names build `3924821` and driver 512.800.39:
- Build: run E's log reads "HEAD@3924821" (line 1) and "DM_BUILD_COMMIT=3924821db473" (line 10). D6.26 names "build 4 (patch 0015) in run 46927129077 (`banana-native-f7-v0.3.54-3924821d.apk`, the build the phone ran". primary-ok against the logs. The commit itself is a tree built in CI and is in no clone.
- Driver: the log reads "driver version 0x80320027" (line 153), which decodes to 512.800.39. primary-ok.
- Labels: every KD line is from the owner's phone, so [F7] fits.

## Findings

### F1. KL4, KC2, KC3, KO2, KP39–KP41, README lines 7 and 33: missing: the CPU-chain model holds only with the threads on cpu0–5; run E's own first porch minute ran 26–53 % faster than it predicts
- **Says:**
  - KL4: "Cool regime, every clock at its top: **20 fps needs 1,740 draws or fewer**".
  - KC2: "20 fps outdoors needs about 1,740 draws or fewer (about 1,450–2,050), or a faster CPU chain".
  - README line 33: "**Valid for**: … 950–3,400 draws, GPU 525–1,200 MHz".
  - KO2: "A change in the F7 build: put the replay and encoder threads in the ADPF hint session with their real work time (XO3), or pin them to cpu6–7", with Needs "F7 build change, cooler".
- **Source:**
  - **The fast minute.** Run E, 03:25:24–03:26:04 (t 1,073–1,114 s, nine windows) did the seated porch's work: 3,076–3,090 draws, 1,817–1,825 render passes and 46 part submits a frame (KD3, KD11). It ran 54.9–66.7 ms a frame (15.0–18.2 fps), with the encoder at 40.6–45.4 ms. cpu6–7 stood at their cap (2,841–3,072 MHz) in every window. Line 10759: "18.2 fps; … replay recording 54.8 ms a frame (its CPU 25.7), 3078 draws; … thermal 2, headroom 0.93; CPU MHz 1152/2745 2841/2841; GPU MHz 1100/1100".
  - **The cool fit misses it.** It gives 83.8–84.1 ms there: 26–53 % too long, and outside its own 90 % range at 3,000 draws (frame-forecast.tsv: `period_lo90` 59.0, `period_hi90` 104.1).
  - **The folder's own throttled fit matches it.** That fit (threads on cpu6–7, x = cpu6–7's cap / 1,958) gives a median 59.3 ms against 56.8 ms measured (8 % mean absolute error), and the encoder at 42.3 ms against 42.2 ms. From 1,116 s it reverses: the cool fit is within 3–5 % and the throttled fit misses by 35–38 %.
  - **The fit hides these windows.** The 4-MAD pass (frame_model.py:110) drops them silently: 35 of run E's 359 windows from the encoder fit, 26 from replay and 37 from V. Every dropped window is faster than the fit, and the whole first porch minute is among them.
  - **The lever is already in the app.** Banana Native v0.3.54, the F7 build's base, has:
    - a per-game setting "Use fast cores" (`strings.xml:93`), off by default (`Prefs.java:110`: "off: not measured yet, and it may work against the ADPF hint session of vka_perf.c"). It puts `vk-replay` on the top cores and `vk-enc` on cores at 75 % of the top clock or more (`nxlaunch.c:567`, `:585`);
    - the live diagnostics `DM_VK_AFF_REPLAY` and `DM_VK_AFF_ALL` (`vka_worker.c:58`: "CPU masks as decimal numbers, 0 = leave as is: 192 = cpus 6-7"), set over adb with an "env KEY=VALUE" line in the control file (`vka_ctl.c:1–5`).
  - **Neither was used.** Neither log has the setting's "[nxlaunch] thread placement:" line (`nxlaunch.c:570`) or a "DM_VK_AFF" line, so Android placed the threads in both runs [inferred].
- **Fix:**
  - KL4: `Cool regime, every clock at its top:` → `Cool regime, every clock at its top, threads on cpu0–5:`.
  - KC2: `or a faster CPU chain` → `or a faster CPU chain: with cpu6–7 busy, run E's first porch minute ran 55–67 ms at 3,080 draws`.
  - README line 33: `GPU 525–1,200 MHz;` → `GPU 525–1,200 MHz, threads on cpu0–5;`.
  - KO2, How: `A change in the F7 build: put the replay and encoder threads in the ADPF hint session with their real work time (XO3), or pin them to cpu6–7` → `DM_VK_AFF_ALL=192 or DM_VK_AFF_REPLAY=192 live, or Use fast cores (no build); or the hint session (XO3, a build)`.
  - KO2, Needs: `F7 build change, cooler` → `adb, cooler`.
  - KP39: `cooler seated, CPU caps at the top` → `cooler seated, threads on cpu0–5, CPU caps at the top`.
- **Also stated in:**
  - README.md lines 7, 8 and 33.
  - logic-and-conclusions.md:55 ("Staged XL8, RO1") and :61 ("C7.1": "Outdoors at Draw distance Auto fails 20 fps on the CPU chain, cool or not").
  - `research/12-fold7-heat-fix/logs/2026-12-04-run-e-notes.md:34`, which gives "12–15" fps for 03:25–03:33. The log reads 15.0–19.9 fps at 03:25:09–03:26:04.
  - `chain-inbox/audit.json:125233`, `:125512`, `:125529` (generated).

### F2. KP27, KP28 (and KL15, KL16, README line 11): wrong: two of the 16 "chain predictions that met the phone" were written after their outcomes
- **Says:**
  - KL15: "16 chain predictions that met the phone on 3–4 Dec (8 held, 2 partly, 6 failed; 4 of 9 numeric ranges held the measurement)".
  - predictions.tsv:28: "KP27 2026-12-04 RL5 (staged) phone Run A's porch GPU time scaled by 1/clock to 1,200 MHz ms 44.3 48.0 0.95 … failed 48.6".
  - predictions.tsv:29: "KP28 2026-12-05 report 14 (its XL6) phone Encoder on-core time at the top CPU cap ms 45.8 45.8 … clock-bound encoder failed 61.0".
  - KL16: "Every miss on speed was optimistic: … the 1/f scaling (45.1 against 48.6) and the encoder at the top cap (45.8 against 61.0)".
- **Source:**
  - **KP27.** RL5 as first committed (`git show bfc2685:chain-inbox/2026-12-04-fold7-runs/logic-and-conclusions.md`, line 13) reads: "Run A's 76 ms at 734 MHz scales to 46.5 ms at 1,200, which the cool measurement (48.5) confirms". The same commit stages RD32 with "GPU 48.5 ms", so the comparison was written together with its outcome. The interval 44.3–48.0 is XL3's, staged 5 Dec: "At α = 1, run A's porch predicts 45.1 ms at 1,200 MHz (95 % 44.3–48.0); run E measured 48.6".
  - **KP28.** Report 14 (`research/14-expert-measurement-gaps/README.md:3`) was "Written 4–5 December 2026 … worked from the brief's summaries of the 3–4 Dec runs", so after the runs. Line 89: "proposed adding the encoder to the hint session and expected the performance cluster to rise to 3,072 MHz or more, with the encoder at about 45.8 ms at the 3,532.8 MHz cap". That change was never made. At the seated porch cpu0–5 ran at a median 2,745 MHz (KD10), so the condition never occurred, as KP28's own note says: "the threads ran on another cluster at a lower clock".
  - **The scorer's own definition.** score.py:15–16 defines phone as "a chain prediction that met a measurement on the Fold 7". Neither row fits it.
- **Fix:**
  - predictions.tsv:28: `2026-12-04	RL5 (staged)	phone` → `2026-12-05	XL3, from RL5	hindcast`.
  - predictions.tsv:29: kind `phone` → `forecast`, and `failed	61.0	XD9` → `open		` (KO2 scores it).
  - KL15: `16 chain predictions that met the phone on 3–4 Dec (8 held, 2 partly, 6 failed; 4 of 9 numeric ranges held the measurement); 10 checks` → `14 chain predictions that met the phone on 3–4 Dec (8 held, 2 partly, 4 failed; 4 of 7 numeric ranges held the measurement); 11 checks`.
  - KL16: delete `, the 1/f scaling (45.1 against 48.6) and the encoder at the top cap (45.8 against 61.0)`.
  - README line 11: `16 chain predictions met the phone on 3–4 Dec (8 held, 2 partly, 6 failed)` → `14 chain predictions met the phone on 3–4 Dec (8 held, 2 partly, 4 failed)`; the forecasts become 15.
  - Rerun score.py. With F7 also applied, the phone tally is 7 held, 2 partly, 5 failed.
- **Also stated in:** README.md:11; logic-and-conclusions.md:33 and :34; scores.tsv:28, :29, :57; `chain-inbox/audit.json:125457`, `:125476` (generated). Not in STATE.md or the chain.

### F3. KD15, KL14, KC6, README line 10: wrong: the headroom steps were not "at an unchanged load", and KD14's bands are views
- **Says:**
  - KD15: "With the cooler on and the view unchanged (about 3,080 draws, 11.9 fps, every clock at its top), headroom stepped from 0.77 to 0.91 in one five-second window (1,053 to 1,058 s, status 0 to 2) and from 0.81 to 0.70 in 15 s (1,611 to 1,627 s)".
  - KL14: "It stepped by 0.11–0.14 within 5–15 s at an unchanged load, most likely with the cooler's contact; and at 0.85–0.94 (status 1–2) the clocks stood at their top, while the bare phone had cut them there".
- **Source:**
  - **The first step came with a change of view, cap and seating.**
    - Run E line 10589 (03:24:54 in timeline.tsv): "26.0 fps; … 960 draws; … window 30 fps, … thermal 0, headroom 0.77; CPU MHz 2400/2400 1017/2438; GPU MHz 900/900".
    - Line 10647 (03:25:04): "16.1 fps; … 2939 draws; … window 20 fps, … thermal 0, headroom 0.77; CPU MHz 1555/3532 4473/4473; GPU MHz 1200/1200".
    - Line 10665 (03:25:09): "19.4 fps; … 2630 draws; … thermal 2, headroom 0.91; CPU MHz 1152/2745 3072/3072; GPU MHz 1050/1050".
    - So the view and cap had just changed (house to porch, 30 to 20), the frame rate was 16–19 fps, and the caps were cut after the step. Notes line 22: "3:24–3:25 | Cap set to 20; cooler re-seated; on Link's porch facing the village".
  - **The second step came as the AC went off.** It ran 03:34:22–38 (lines 12918–13006, about 3,080 draws). Notes line 25: "3:29–3:34 | AC blowing toward the phone; off at 3:34". Line 9 calls it "a confound for the porch minutes 3:29–3:34".
  - **KD14's bands are the views.** All 107 run-E windows at 0.82–0.94 are the porch (median 3,083 draws). 152 of the 155 at 0.75–0.80 are the house (1,022 draws). Run A's 12 windows are walks (median 1,512 draws), 9 of them in its first minute of play.
  - **Within one view the caps did not follow headroom.**
    - At the porch the GPU cap was 1,200 in 97 % of 78 windows at 0.60–0.745, and in 74 % of 66 windows at 0.875–0.95.
    - In the house the cpu0–5 cap never reached 3,532 in any of 162 windows, even at 0.73–0.74.
    - Run A's porch read 0.97–1.00 throughout.
    - STATE.md already says the caps "follow the app's load as well as heat".
- **Fix:**
  - KD15: `With the cooler on and the view unchanged (about 3,080 draws, 11.9 fps, every clock at its top), headroom stepped` → `With the cooler on, as the view went from house to porch (960 to 2,939 draws, cap 30 to 20), headroom stepped`, and `(1,611 to 1,627 s)` → `(1,611 to 1,627 s, about 3,080 draws, as the AC went off)`.
  - KL14: `at an unchanged load, most likely with the cooler's contact` → `once at a change of view and a re-seating, once as the AC went off`, and `while the bare phone had cut them there` → `a view the bare phone only reached at 0.97–1.00`.
  - KC6 status: `Provisional: one cooled run; KO7` → `Provisional: one cooled run, confounded by view, AC and re-seating; KO7`.
- **Also stated in:** README.md:10; logic-and-conclusions.md:57 ("Staged RL1": "Add: with the cooler on the clocks stood at their top at headroom 0.85–0.94"); `chain-inbox/audit.json:125090`, `:125435` (generated).

### F4. KD4, KL3, README line 53, the "Staged XL5" row: overreach: run A's porch was co-limited, not held by the CPU chain
- **Says:**
  - README line 53: "Run A's porch was GPU-bound | XL5 | Its CPU chain (80 ms) held the frame, the GPU (76 ms) close behind (KD4)".
  - KD4: "contradicts XL5's "GPU-bound" for run A's porch".
  - logic-and-conclusions.md:53: "Run A's porch was not GPU-bound: its CPU chain (80 ms) already held the frame, the GPU (76 ms) close behind".
- **Source:**
  - **The model's own form.** It is "period = max(1000 / cap, R + E − V, G + c_g)", with c_g 3.72 ms (frame-model.json `c_g` 3.71898).
  - **The windows.** Over the 180 A_porch windows (all status 3, headroom 0.97–1.00), the chain (replay on a core + drain) has a median 79.5 ms and G + c_g a median 79.9 ms. G + c_g is the larger in 60 % of windows:
    - 54 % of the 76 at 660 MHz (85.1 against 83.0 ms);
    - 64 % of the 92 at 734 MHz (78.8 against 78.8 ms);
    - 80 % of the 10 at 832 MHz.
  - **The GPU wait.** The replay thread waited a median 1.5 ms a frame for the GPU (KD4). Comparing the chain with G alone (76 ms) drops the model's own c_g.
  - **The switch point.** With the folder's parameters, the throttled chain meets G + c_g at about 740 MHz at the porch, and run A ran at 660–734 MHz.
- **Fix:**
  - KD4: `contradicts XL5's "GPU-bound" for run A's porch` → `qualifies XL5's "GPU-bound": co-limited`.
  - README line 53: `Its CPU chain (80 ms) held the frame, the GPU (76 ms) close behind (KD4)` → `Co-limited: chain 79.5 ms, GPU + c_g 79.9 ms (KD4)`.
  - logic-and-conclusions.md:53: `Run A's porch was not GPU-bound: its CPU chain (80 ms) already held the frame, the GPU (76 ms) close behind` → `Run A's porch was co-limited: chain 79.5 ms, GPU + c_g 79.9 ms`.
  - KL3's last column: `newer than XL5: run A's porch was held by the CPU chain too (KD4), with the GPU close behind` → `newer than XL5: run A's porch was co-limited (KD4)`.
- **Also stated in:** logic-and-conclusions.md:11 (KL3); `chain-inbox/audit.json:124861` (generated).

### F5. KL10, KP34: wrong: out of sample the thermal forecast was 15 to 41 times late, not 7 to 15
- **Says:**
  - KL10: "With run A's first 190 s of play left out of the fit it is 7 to 15 times late".
  - predictions.tsv:35: "KP34 … Seconds to status 2 in run A, its first 190 s of play left out of the fit s 289 620 … failed 40 … 7 to 15 times late".
- **Source:** thermal-validation.tsv, rows "out of sample: run A's first 190 s of play left out of the fit, then forecast closed loop", "seconds to status 2":
  - line 10 (γ 1): "40 590";
  - line 23 (γ 2): "40 620";
  - line 36 (γ 3): "40 1637".

  The 289 is line 22, γ 2's "seconds to status 1".
- **Fix:**
  - KL10: `7 to 15 times late` → `15 to 41 times late`.
  - predictions.tsv:35: `289	620` → `590	1637`, and `7 to 15 times late` → `15 to 41 times late`.
  - Rerun score.py: miss_pct 86.2 → 93.2.
- **Also stated in:** scores.tsv:35; `chain-inbox/audit.json:125351` (generated).

### F6. KP4 (and KL15's desk tally): stale: Wine 12.0-rc1 was tagged on Friday 4 Dec, before this folder was written
- **Says:**
  - predictions.tsv:5: "KP4 2026-12-03 O13.10 desk Wine 12.0-rc1 is tagged on Friday 4 Dec yes/no … undecided D13.46 the schedule names it; the tag was not out when link 9 was graded".
  - KL15: "link 9's 12 desk reads (3 held, 2 partly, 3 failed, 4 undecided)".
- **Source:**
  - Wine clone (gitlab.winehq.org/wine/wine), `git for-each-ref refs/tags/wine-12.0-rc1`: "tag 2026-12-04 20:58:22 +0100", commit 42c95e67 "Release 12.0-rc1.". 4 Dec 2026 is a Friday, and the folder was committed on 5 Dec (`bf0c40d`).
  - KP5 stays undecided: GameNative has only `v1.4.2-prerelease` (`out/refs/gamenative.txt:2610`; the clone's tags).
- **Fix:**
  - predictions.tsv:5: `undecided		D13.46	the schedule names it; the tag was not out when link 9 was graded` → `held	yes	wine tag wine-12.0-rc1	tagged 4 Dec`.
  - KL15: `(3 held, 2 partly, 3 failed, 4 undecided)` → `(4 held, 2 partly, 3 failed, 3 undecided)`.
- **Also stated in:** `chain/09-next-data.md:29` ("O13.10 (Wine 12.0-rc1 on Friday 4 Dec: the 4 Nov schedule names it, D13.46, but the tag is not out)"); scores.tsv:5, :56.

### F7. KP16, KP19, KP24 and the status column: drift: three rows were scored outside their stated conditions, and no rule says what "partly" means
- **Says:**
  - predictions.tsv:17: "KP16 … Light scene at a 30 cap, median fps fps 29 30 … cool start, GPU cap at 1,200 partly 28.9 XD5 (run E, cooler; 21.9 in run A at status 3)".
  - predictions.tsv:20: "KP19 … Outdoors at a 20 cap, fps at first fps 19.5 20 … cool start failed 12.2 XD4 (11.9 at status 0 with the cooler)".
  - predictions.tsv:25: "KP24 … One zram device of about 20 GB GB 18 22 … held 20.0 RD5".
- **Source:**
  - **KP16.** The 23 run-E house windows with the GPU cap at 1,200 (248–363 s, CPU caps 1,996–2,227) read a median 25.6 fps. The 28.9 (XD5) covers all 155 house windows, 92 of them at a 900 MHz cap.
  - **KP19.** 12.2 is run A's porch at status 3 (XD4: "The porch read 12.2 fps in run A"), not a cool start. 11.9 is run E's porch after ten minutes there. "At first" from a cool start is run E's first porch minute (03:25:04–03:25:59, 12 windows): median 17.8 fps (15.0–19.9). That still fails, but by 9 %, not 37 %.
  - **KP24.** RD5: "SwapTotal 20,971,516 kB … `/proc/swaps`: Permission denied". STATE.md lists `/proc/swaps` as not read yet. The size held; "one zram device" is unread.
  - **No status rule.** score.py:6 says only "fill in `status` (held, partly, failed)". KP17, 8 % outside its range, is "failed" (scores.tsv:18), while KP38, 20 % outside, is "partly" (scores.tsv:39).
- **Fix:**
  - predictions.tsv:17: `partly	28.9	XD5 (run E, cooler; 21.9 in run A at status 3)` → `failed	25.6	run E house, GPU cap 1,200 (23 windows)`.
  - predictions.tsv:20: `12.2	XD4 (11.9 at status 0 with the cooler)` → `17.8	run E 1,053–1,109 s (first porch minute)`.
  - predictions.tsv:25: `held` → `partly`.
  - score.py: state one rule for numeric rows and apply it (for example, inside the range = held, outside = failed).
- **Also stated in:** KL16 ("outdoor fps at a 20 cap (12 against 19.5)"); README.md:11; scores.tsv:17, :20, :25.

### F8. KL4, KC1, README lines 30 and 44: overreach: the ±28 % rests on 23 windows taken in transitions, and the 2.0 % form check is in sample
- **Says:**
  - KL4: "A forecast for a view never fitted carries 17 % (one standard deviation), so a 90 % range of ±28 %".
  - README line 30: "Give ±28 % as the 90 % range for a view not in the fit".
  - README line 44: "**Checks out of sample**: the form against measured stage times; …".
- **Source:**
  - **The 17 %.** frame_model.py:234 has `mid = [r for r in walk if 1150 <= r["draws"] <= 2900]` and :294 has `s_new = float(max(s_rel, np.sqrt(np.mean(walk_rel ** 2))))`. So the 17 % (`relative_error_new_view` 0.1705) is the RMS error on 23 windows: 19 from run A, 11 of those in its first 50 s of play (644–694 s, the heating transient), and 3 of run E's 4 from the save's load (218–228 s). The ±28 % is 1.645 × 17 %, which assumes a normal error; the folder does not say so.
  - **The form check.** It fits V and c_g on the same 716 windows; frame-model.json's own row says "fitted_on": "measured stage times". V is defined as E − drain (frame_model.py:83), so R + E − V equals R + drain, the logger's own split of the recording (KD2).
- **Fix:**
  - KL4: `carries 17 % (one standard deviation), so a 90 % range of ±28 %` → `carries about 17 % (23 transition windows, mostly run A's), so about ±28 % at 90 % if normal`.
  - README line 44: `**Checks out of sample**: the form against measured stage times;` → `**Checks**: in sample, the form against measured stage times; out of sample:`.
- **Also stated in:** README.md:30; logic-and-conclusions.md:40 (KC1: "It gives a new view's period to about 17 %"); open.md:9 (KO3, "within ±28 % (KP39)") and :15 (KO9, "flag a view more than 28 % off"); predictions.tsv:40 (KP39: 0.72 x–1.28 x at 0.90).

### F9. KL11, KC4, KP45–KP47: overreach: the 80 % level is asserted, and KC4 drops its own ranges
- **Says:**
  - KL11: "Ranges are the ensemble with the fit's error, about an 80 % range, behind one measured case".
  - KC4: "From any start of 0.50 or more at Draw distance Auto, the bare phone is at status 2 within about 1 to 3.5 minutes of play".
- **Source:**
  - **How the range is built.** thermal_model.py:344 has `for dh in (-resid, 0.0, resid):          # the fit's residual, as a shift of the start`, and :348 takes `min(anch)` and `max(anch)`. So the range is the minimum and maximum over 3 members × 3 start shifts; no coverage is computed.
  - **The ranges KC4 drops.** time-to-status.tsv line 5 (0.5, house) reads "202 137 825", and line 8 (0.55) reads "155 114 412": up to about 14 minutes.
  - **Weak members and data.** Member γ 1 ends on the fit's bounds (thermal-model.json "phi": 1.0, "tf": 60.0; the limits are at thermal_model.py:142). The cap table from headroom 0.74 to 0.94 rests on 11 windows ("n": 1, 3, 2, 5).
- **Fix:**
  - KL11: `about an 80 % range` → `no stated coverage`.
  - KC4: `within about 1 to 3.5 minutes of play` → `within about 1 to 3.5 minutes of play (ranges up to 14 minutes from 0.50)`.
  - predictions.tsv:46–48: level `0.80` → blank, so no Winkler score is computed until a level is derived.
- **Also stated in:** README.md:9; open.md:11 (KO5); `chain-inbox/audit.json:125371`, `:125546` (generated).

### F10. KL7, KO2: overreach: the 4,473 MHz extrapolation carries a 38.8–61.9 ms interval, so "20 fps holds" is not supported
- **Says:**
  - KL7: "With the threads on cpu6–7 at 4,473 MHz the throttled fit gives 43.8 ms (20 fps holds), 1.7 times beyond its fitted clocks".
  - open.md:8 (KO2): "on cpu6–7 at 4,473 MHz about 44–50 ms (20 fps)".
- **Source:**
  - The folder's own block bootstrap (`fit_all(block_resample(P))`, 300 resamples, its seed) puts that chain at 38.8–61.9 ms (95 %). Its upper part is above the 50 ms a 20 cap allows. The cool fit at 3,532 MHz gives 67.4–75.8 ms.
  - The throttled exponents' own intervals are wide (frame-model.json `throttled_bR` [0.05, 0.9], `throttled_bE` [0.45, 0.8], `throttled_bV` [0.15, 0.95]).
  - In the fit's favour: run E's first porch minute (cpu6–7 caps of 2,841–3,072 MHz, just past its fitted 2,649) matched it to 8 % (F1).
- **Fix:**
  - KL7: `43.8 ms (20 fps holds)` → `43.8 ms (bootstrap 38.8–61.9; 20 fps not assured)`.
  - KO2: `about 44–50 ms (20 fps)` → `about 39–62 ms (16–20 fps at a 20 cap)`.
- **Also stated in:** logic-and-conclusions.md:42 (KC3 rests on KL7); `chain-inbox/audit.json:125292` (generated).

### F11. KD18, KL13, KC5, KO6/KP48: missing: run E's bare title screen from rest read 0.61–0.65; the 0.69–0.71 level was never settled
- **Says:**
  - KL13: "Bare, with the game in front at the title screen, headroom settles at 0.69–0.71 in a 20.6 °C room".
  - KC5: "the bare title screen sits at 0.69–0.71 … Holds (three step events, two title screens)".
  - KD18: "run A fell from 0.78 to 0.71 in 130 s and read 0.69–0.71 in minutes 8 to 10".
- **Source:**
  - **Run E from rest.** RD15 records "03:01, after 15 min unplugged, screen off: … headroom 0.47". The title screen was bare until the cooler went on (notes line 17: "3:10 | Cooler on"). From 03:07:39 to 03:08:49 (timeline.tsv) it read 0.62–0.65, falling to 0.61; notes line 16 agrees: "3:08 | Headroom 0.61 at the title screen". It then rose to 0.69 at 03:09:04–09 and fell to 0.56 by 03:10:49 as the cooler went on.
  - **The two runs behind 0.69–0.71.** Both started at 0.78–0.80 and were still falling at their ends: run A read 0.69 at 613–628 s and 0.70 at 633 s; the warm-up read 0.71 at 409–424 s.
  - **Run A's fall.** Run A read 0.78 at 8.3 s and first 0.71 at 123.3 s.
  - **What still holds.** Run E supports KL13's point that waiting cannot give 0.50.
- **Fix:**
  - KD18: `in 130 s` → `in about 120 s`.
  - KL13: `headroom settles at 0.69–0.71` → `headroom fell to 0.69–0.71 and was still falling; from rest (run E) it read 0.61–0.65`.
  - KC5: `Holds (three step events, two title screens)` → `Provisional: the title level is not settled (KO6)`.
- **Also stated in:** README.md:9 ("the bare title screen itself sits at 0.69–0.71"); open.md:12 (KO6: "because two title screens read 0.69–0.71 (KD18)"); predictions.tsv:49 (KP48); `chain-inbox/audit.json:125416` (generated).

### F12. KL6, KC3, README lines 8 and 54: drift: time confounds the within-run exponent, and the prime cores did not simply idle
- **Says:**
  - KL6: "Inside each run it does follow its cluster's clock, with an exponent of 0.60–0.70 (KD7, KD8)".
  - KC3: "the governor ran cpu0–5 at 2,745 of 3,532 MHz and the prime cores idled".
- **Source:**
  - **The time confound.** In KD7's 162 house windows the cpu0–5 cap and time correlate at 0.75. Adding a time term to log(time a frame) on log(cap) moves the replay exponent from 0.76 to 0.55 and the encoder's from 0.62 to 0.48, with −5 to −8 % per 10 minutes.
  - **The prime cores.** KD9 has cpu6–7 at 1,100 MHz or less in 57 % of the seated windows, so above it in 43 % (line 14549: "CPU MHz 2227/3532 3513/4473"). In the porch's first minute cpu6–7 ran at their cap in every window (F1).
- **Fix:**
  - KL6: `with an exponent of 0.60–0.70 (KD7, KD8)` → `with an exponent of 0.5–0.7 (KD7, KD8; time confounds it)`.
  - KC3: `and the prime cores idled` → `and the prime cores were mostly idle`.
  - README line 8: `while the prime cores idled` → `while the prime cores were mostly idle`.
- **Also stated in:** README.md:8 and :54 ("inside a run the exponent is 0.6–0.7"); logic-and-conclusions.md:54 ("Staged XL6, XL7, XC2"); `chain-inbox/audit.json:125273`, `:125529` (generated).

### F13. KD12: drift: "16 % of 31" uses a different boundary rule from "28 % of 53"
- **Says:** "28 % of 53 at the cooled porch and 16 % of 31 at the bare porch lay within 2 ms of a whole number of 60 Hz refreshes".
- **Source:** a recount of the `[longframe] … whole frame N ms` lines (both spans at 60 Hz, interval 3):
  - run E: 15 of 53 within ≤2.0 ms, 14 within <2.0 ms (line 13390, 102.0 ms, is exactly 2.0 ms off);
  - run A: 6 of 31 within ≤2.0 ms, 5 within <2.0 ms (line 16945, 148.0 ms, is exactly 2.0 ms off).
- **Fix:** `16 % of 31` → `19 % of 31`.
- **Also stated in:** `chain-inbox/audit.json:125027` (generated).

## Logic, conclusions, settings, builds and open items with a problem
| ID | Problem | Evidence | Proposed fix |
|---|---|---|---|
| KL1 | The 2.0 % form check is in sample and close to an identity, yet README:44 lists it as out of sample (F8) | frame-model.json validation row "form: max(R + E - V, G + c_g)", "fitted_on": "measured stage times" | `misses the period by 2.0 % (mean absolute, 716 windows)` → `misses the period by 2.0 % (mean absolute, 716 windows, in sample)` |
| KL2, README:55 | The per-draw slope rests on two view clusters plus 57 walk windows; g0's own interval is 2.76–8.25 | frame-model.json `g0` "ci95": [2.7597, 8.2495] | README:55 `from 716 windows (KL2)` → `from two views and their walks (KL2)` |
| KL3 | Its 650 and 860 MHz are the cool chain's. KD6's waits are all run A's, whose fitted chain meets G + c_g at about 740 MHz (porch) and 610 MHz (house) | frame-model.json parameters, recomputed | `which is where the wait for the GPU appears in the logs (KD6)` → `for the cool chain; run A's waits (KD6) follow its own chain, at about 740 and 610 MHz`; last column as F4 |
| KL4, KC1, KC2 | Placement is not in the model (F1); the ±28 % basis (F8) | F1, F8 | as F1, F8 |
| KL5 | "5.4 µs (5.2–5.5) overlap" is a lower bound: V = E − drain counts the encoder's time off a core during the drain against the overlap | KD11: "switched out 9 times blocked and 5 times preempted a frame" | `of which 5.4 µs (5.2–5.5) overlap` → `of which at least 5.4 µs overlap` |
| KL6, KC3 | Time confound; "the prime cores idled" (F12). KC3's lever was seen in the same run (F1) and exists as a setting | F1, F12 | as F1, F12 |
| KL7, KO2 | No interval on the extrapolation (F10); the pinning arm needs no build (F1) | F1, F10 | as F1, F10 |
| KL10 | "7 to 15 times late" (F5) | F5 | as F5 |
| KL11, KC4 | 80 % asserted; ranges dropped (F9) | F9 | as F9 |
| KL13, KC5 | Run E's bare title screen left out; the level is not settled (F11) | F11 | as F11 |
| KL14, KC6 | Steps at a view change and at the AC switch-off; the bands are views (F3) | F3 | as F3 |
| KL15 | KP27 and KP28 are not predictions (F2), KP4 is stale (F6). Its "10 checks … against data they were not fitted on" include KP38, whose condition reads "in sample" | predictions.tsv:39; score.py:16 | add `, two of them in sample (KP33, KP38)` |
| KL16 | Beyond F2, KP18 (caps expected to stay 1,996 / 1,958; read 3,532 / 4,473) missed the pessimistic way and is left out of "8 of 8" | predictions.tsv:19 | `Every miss on speed was optimistic` → `Every miss on frame time was optimistic (KP18's caps missed the other way)` |
| KO1, KP50 | The expectation omits that the porch's first minute ran with cpu6–7 at their cap and fits the cpu6–7 fit (F1) | F1 | add `; also read the arrival at the porch (03:25), when cpu6–7 ran at their cap` |
| KO4 | "7–9 W at the cooled porch (XL9)": XL9 covers all of run E | XL9: "Run E's 51 → 24 % in 34 min … is about 8.2 W, 95 % about 6.8–9.5 W" | `7–9 W at the cooled porch (XL9)` → `about 7–9.5 W over all of run E (XL9)` |
| KO6, KP48 | The basis leaves out run E's bare title screen from rest (0.61–0.65), so 0.66–0.73 may sit high (F11) | F11 | add `; run E's bare title screen read 0.61–0.65` |
| KP33, KP38 | score.py:16 defines a hindcast as "a model against data it was not fitted on"; KP38's condition reads "in sample" | predictions.tsv:39 | KP38 kind `hindcast` → `in sample`, or a note |
| KP42, KP43 | Levels of 0.90 are not derived. ±12 % equals KL2's cross-run mean absolute error (12.4 %); KP43's 17–26 µs is wider than KL5's 20.8–21.8 with no stated basis | KL2; KL5; frame-model.json `cool_e1` [0.0208, 0.0218] | state the basis, or blank `0.90` |
| KP44 | Its condition is already in the fit: KD7's 61 house windows at a 2,745 cap read 30.0 fps; its own note says "run E's last 4 minutes read 29.8-30.4" | KD7; predictions.tsv:45 | kind `forecast` → `replication` |
| KP51 | p 0.80 sits against the fit's own windows: at 607 MHz 23 % of 44 run-A windows waited 5 ms or more; the two porch windows at a 607 cap waited 2.7 and 0.1 ms | windows.tsv | give the basis for 0.80, or lower it |
| KP16, KP19, KP24, KP27, KP28, KP34, KP4 | See F7, F2, F5, F6 | | |
| "What this changes" rows (logic-and-conclusions.md:53, :55, :57, :61, :63) | They carry F4 (XL5), F1 (XL8/RO1, C7.1), F3 (RL1) and F2/F6 (link 9) into the chain | | as those findings |

**Checked and consistent (no change):**
- **Frame model, KL2:** α 0.83 (0.79–0.87); 13.1 µs (13.0–15.0); 2.6 %, 12.4 % and 99 %.
- **KL3:** its coefficients, 84.0 ms and 31.9 ms.
- **KL4:** 1,740 (1,718–1,773); 1,081 (1,051–1,117); 2,934 and 1,658; 5.2 %, 11.2 % and 13.6 %.
- **KL5:** its figures.
- **KL7:** its points (70.9, 43.8 and 62.3 ms), reproduced.
- **KL8:** hedged; both spans are at 60 Hz, so its grid is right.
- **Thermal model, KL9:** b 0.689–0.710; fast part 10.4–15.2 s; slow part 193–265 s; RMSE 0.0231–0.0269; 0.955–0.987; 0.656–0.723.
- **KL10:** its in-sample 50–56 s and 29–33 s; run E's 0.054–0.105; 2 Dec's −0.036 to 0.063.
- **KL11:** its table values and "about 20 % sooner".
- **KL12.**
- **Conclusions:** KC1's formula; KC7 and KC8.
- **Open items:** KO3, KO5, KO7–KO9. KO1's thread names `vk-enc` and `vk-replay` are set at `dm/gfx/vk_android/vka_enc.c:468` and `vka_worker.c:300` (Banana Native `f906fa0`).
- **Desk and phone rows:** KP1–KP3, KP5–KP15, KP17, KP18, KP20–KP23, KP25 and KP26 match link 9's record and the RD lines they cite.
- **Hindcast rows:** KP29–KP33 and KP35–KP38 match frame-validation.tsv and thermal-validation.tsv.
- **Forecast rows:** KP39–KP41 and KP45–KP47 match frame-forecast.tsv (0.83 at 1,500 draws, 0.28 at 2,000) and time-to-status.tsv.
- **scores.tsv:** it follows score.py's formulas (Winkler only where a level is given; miss to the nearer bound; KP27's 27.7 recomputed).
- **Commit order:** link 9's phone predictions (KP13–KP26) were first committed in `0b8ab8a` and `87bf337` (3 Dec), before the commits that hold their readings (`47903a4` and `bfc2685`, 4 Dec).

## Could not verify
- **KP13–KP15, KP23–KP26: did each reading come after its prediction?** These are the readings of 3 Dec (RD1, RD4, RD5). Their commits are in the right order (`0b8ab8a`, `87bf337` on 3 Dec; `47903a4` on 4 Dec), but the readings themselves date from 3 Dec. Ordering them by the clock would mean setting the phone's local times beside commit times, which this review avoids. Runs A and E (4 Dec) come after both commits by date.
- **KP1–KP12, "made 2026-12-02".** The history was rewritten on 2 Dec (STATE.md), and the chain's link pages first appear in this history in `0b8ab8a`, so git cannot date these desk reads. Their grades are link 9's own (`chain/09-next-data.md:28–31`).
- **Where the replay and encoder threads ran (KD9, KL6, KC3, F1).** The logs give one clock sample per cluster per window and no thread's core; the throttled fit's 8 % match in the first porch minute is indirect. KO1's Perfetto trace settles it.
- **Whether "Use fast cores" was off in runs A and E.** This is inferred from the missing one-time "[nxlaunch] thread placement:" line; the runs' settings were not recorded.
- **`3924821db473` itself.** It is a tree patched and built in CI, in no clone. It was checked against the log headers and D6.26 only.
- **Whether the AC at 3:29–3:34 heated or cooled.** The notes say only that it "blew toward the phone". The owner can say.

## Not reached
None.

## Leads (from your own knowledge; not facts)
- **The AC as the second step's cause.** In December an apartment unit blowing toward the phone may have been heating; then its switch-off at 3:34 would explain the 0.81 → 0.70 step at 03:34:22–38 without the cooler. Confidence low. Check: ask the owner which mode the AC was in.
- **Why a cpu6–7 core does more work per clock.** On the Snapdragon 8 Elite the two prime cores share one large L2 between two cores, while six cores share the other cluster's L2. More cache per busy thread could explain part of KL6's finding that a cpu0–5 core at 2,745 MHz is "about as fast as a cpu6–7 core at 1,958", and the fast minute. Confidence medium-low. Check: a published per-cluster benchmark of the 8 Elite, or KO1's trace with per-core cycle counts.
- **How Android placed the encoder.** On Qualcomm kernels the scheduler (WALT) usually moves a thread up to the prime cluster when its demand outgrows the mid cluster, and back when it fits. Arriving at the porch (a burst of new work) may have lifted the encoder to cpu6–7 for a minute. Confidence low-medium. Check: KO1's trace with migration events, or one cooled porch run with `DM_VK_AFF_ALL=192` set live.
- **"Use fast cores" may not reproduce the fast minute.** It places `vk-enc` on cpu0–5, not on the top cores (`nxlaunch.c:585`), so the encoder stays where the cool fit has it. `DM_VK_AFF_ALL=192` moves every thread, game threads included, onto two cores, and may starve them. Confidence medium. Check: a short cooled A/B of the two.
