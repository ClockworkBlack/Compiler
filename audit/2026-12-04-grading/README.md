# Grading of 4 December 2026: Compiler's knowledge against the best in each field

How the knowledge compiled here compares with people beyond the top 1 % in each field it covers (0–100, where 100 is beyond the top 1 %), and how well the project, the knowledge base and its search (the chain) are engineered. Five specialist reviewers each took a group of disciplines; the grading session took the knowledge base and search itself and checked every main claim at its source before it went in here. The scale is in [00-brief.md](00-brief.md).

## The result first

- **Knowledge: 70 of 100.** Strong senior specialist level in every discipline; none is yet at top-1 % level (85 or more). The closest are Turnip and Mesa (77), GameNative (77), Banana Native (76) and FEX (75). The weakest are heat and power (57), GTA V's activation (60) and Dolphin (63).
- **Engineering:** the project's code, tests and builds **59**; the knowledge base **66**; its search, the chain included, **62**.
- **The pattern in one line: it reads like a top expert and measures like a beginner.** Averaged over the 16 disciplines:

  | Dimension | Score |
  |---|---|
  | Currency | 82 |
  | Accuracy | 75 |
  | Breadth | 74 |
  | Mechanism | 72 |
  | Judgment | 71 |
  | Quantitative rigour | 56 |
  | Measured on this phone | 49 |

  Reading upstream code and logs is near top-1 % level. Models with error bars, and measurement on the phone, are where it falls short.
- **The phone's newest logs already overturn four standing conclusions, and nobody has noticed**, because the runs of 3–4 Dec wait in `chain-inbox/` and the staged reading of them is itself partly wrong (next section).
- **Before the next session on the phone:**
  1. Do not sign the APK now on the GameNative hand-over ref for route B: it lacks patch 0005 (error 1).
  2. Fix the kit's three verdict bugs before any `f7 bench` run (error 9).
  3. Fold the 3–4 Dec runs in, but not RL1, RL2, RC3 or RC4 as written.
  4. Make the next Ocarina run's arm Keep cave walls off, not only a shorter draw distance.

## Scores by discipline

Columns: accuracy, mechanism depth, breadth, measured on this phone, quantitative rigour, judgment, currency. The overall score is the reviewer's own judgment, not the mean of the columns. Detail, with file and line for every point: files 01–05.

| # | Discipline | Overall | Acc | Mech | Breadth | Phone | Quant | Judg | Curr | File |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | The Adreno 830 and Qualcomm's own driver | **72** | 74 | 75 | 78 | 66 | 58 | 72 | 86 | [01](01-gpu-stack.md) |
| 2 | Turnip (Mesa) and loading a driver per app | **77** | 83 | 85 | 82 | 35 | 60 | 81 | 90 | [01](01-gpu-stack.md) |
| 3 | Vulkan as it applies to this phone | **72** | 80 | 72 | 74 | 58 | 55 | 76 | 85 | [01](01-gpu-stack.md) |
| 4 | Wine, Proton and ARM64EC, and the F7 Wine patches | **71** | 78 | 74 | 72 | 76 | 55 | 64 | 78 | [02](02-windows-layer.md) |
| 5 | FEX | **75** | 80 | 80 | 74 | 66 | 55 | 72 | 84 | [02](02-windows-layer.md) |
| 6 | DXVK | **72** | 82 | 70 | 77 | 40 | 55 | 70 | 86 | [02](02-windows-layer.md) |
| 7 | VKD3D-Proton and DirectX 12 (GTA V Enhanced) | **68** | 70 | 72 | 66 | 58 | 50 | 60 | 82 | [02](02-windows-layer.md) |
| 8 | GTA V's activation (the launcher and Steam) | **60** | 60 | 48 | 58 | 72 | 45 | 56 | 76 | [02](02-windows-layer.md) |
| 9 | Android 16 and One UI as a platform without root | **71** | 70 | 76 | 78 | 62 | 62 | 76 | 80 | [03](03-platform-heat-measurement.md) |
| 10 | Heat and power | **57** | 50 | 60 | 72 | 58 | 44 | 60 | 72 | [03](03-platform-heat-measurement.md) |
| 11 | Measuring and proving a frame-rate floor | **63** | 72 | 76 | 72 | 35 | 70 | 66 | 76 | [03](03-platform-heat-measurement.md), [05](05-engineering.md) |
| 12 | GameNative, the app and its settings | **77** | 80 | 80 | 85 | 40 | 60 | 80 | 80 | [04](04-apps-emulators.md) |
| 13 | Banana Native and the Switch 2 recompile | **76** | 80 | 80 | 80 | 50 | 70 | 78 | 88 | [04](04-apps-emulators.md) |
| 14 | Ocarina's picture (flicker, pop-in, gold flashes) | **69** | 78 | 64 | 74 | 35 | 66 | 78 | 85 | [04](04-apps-emulators.md) |
| 15 | Dolphin, NFL Street Reborn and the native ports | **63** | 84 | 60 | 58 | 10 | 48 | 70 | 85 | [04](04-apps-emulators.md) |
| 16 | Routes, architecture and licensing | **74** | 80 | 72 | 78 | 30 | 50 | 82 | 78 | [04](04-apps-emulators.md) |
| | **All 16 (mean)** | **70** | 75 | 72 | 74 | 49 | 56 | 71 | 82 | |

Two changes from the reviewers' own figures:
- **Measurement: 65 lowered to 63**, for the verdict bugs in the kit (file 05), which the measurement reviewer counted only in part.
- **Heat and power: the 57 stands, and so does the reviewer's heat-budget error of about 1.7 times** (error 4). The grading session first put it at 1.2–1.5 times, from a battery window that was mostly title screen (corrected 5 Dec by `chain verify`, check V3). The cap model is wrong as well.

### Engineering

| Area | Score | Sub-scores | File |
|---|---|---|---|
| The project: code, tests, builds, security | **59** | Code and architecture 66, testing 63, CI and reproducible builds 60, security, supply chain and privacy 50, maintainability 57 | [05](05-engineering.md) |
| The knowledge base | **66** | Provenance 90, epistemic hygiene 82, structure 52, coverage 45, freshness 48, room to grow 38, readability for the owner 45 | [06](06-knowledge-base-and-retrieval.md) |
| Its search, the chain included | **62** | Graph queries (`trace`, `uses`, `weak`, `open --impact`) 85, word search 40, what each session loads 65, evaluation 58 | [06](06-knowledge-base-and-retrieval.md) |

### Against the project's own ratings

The audit of 3 Dec rated depth 4 of 5 and accuracy 4 of 5 almost everywhere; the exam graded 16 of 52 answers correct and none wrong. That is generous on two counts:
- Both check text against text. Neither ran the kit's code against data, checked the public refs against what the pages say is on them, or asked what tools could see inside the GPU.
- The exam's keys for heat, Android and the GPU are now partly wrong against the 4 Dec runs (files 01 and 03).

## What the phone's newest logs already say

The 3–4 Dec runs (run A on the bare phone, run E with the cooler) are the project's first real test of its models. Read closely, they say more than the staged reading in `chain-inbox/2026-12-04-fold7-runs/`, and some of it the other way.

1. **The village view is held back by the CPU side of Qualcomm's driver, not by the GPU or by heat.** [checked at source: run E log, lines 12958–12966]
   - At thermal status 1 (headroom 0.78), with every cap at its top, a frame took 88.8 ms to record against 48.5 ms of GPU work: 11.2 fps, which matches the recording time. The view held 11.9 fps at status 0, 1 and 2 alike, with about 84 ms of recording against 48.6 ms of GPU (medians of its 188 five-second lines over 3,000 draws). Corrected 5 Dec: the line read "status 0" (`chain verify`, V2).
   - About 1,800 render-pass begins and ends a frame cost the driver about 33 ms on one core. Most of the roughly 900 passes come from Keep cave walls' occlusion split [file 01].
   - So:
     - C11.6's "20 fps in dense views" fails.
     - The inbox's "L11.3 confirmed" holds only for the GPU-cycles half.
     - Run C's prediction (shorter draw distance, about 20 fps) leaves out the real bound.
   - The largest lever is fewer passes. The trade is the flicker Keep cave walls fixes, so the next run needs an arm with it off [file 01 forecasts about 18–20 fps there; inferred].
2. **Samsung's clock caps follow demand, not headroom alone.** [checked at source: timeline.tsv]

   | Run E | Headroom | GPU cap | CPU caps | fps |
   |---|---|---|---|---|
   | Status 2 | 0.89 | 1,200 MHz | 3,532 / 4,473 MHz | 11.9 (missing its 20 fps target) |
   | Status 0 | 0.76 | 1,100 MHz | 2,745 / 2,649 MHz | about 28 (near its 30 target) |

   - Run A at status 3 did fall to 660 and 1,996 / 1,958, so heat counts too.
   - So:
     - C5.13's "policy" is wrong.
     - The inbox's "cuts from 38 °C skin" (RL1, RL2) and its CPU pass mark (RC4) are wrong as written.
     - The 1,996 / 1,958 check in `heat.py` and `heatlog.py` rests on a model the phone's own data reject.
   - The likeliest reading: Samsung's game governor reacting to the app's performance hints. One Perfetto trace would settle it [file 03; expertise, medium].
3. **The heat budget is too low.** [the grading session's arithmetic from the overlay's battery percentages and the 17.1 Wh battery]
   - Run A's play, at status 3 throughout, drew about 5.5–7 W (45 % to 28 % over about 27 minutes); its title screen about 2–4 W. Run E with the cooler drew about 8.5 W (8.1–8.9). Corrected 5 Dec: this said run A drew 4.0–5.4 W hot at status 3, a window that was mostly title screen (`chain verify`, V3).
   - The plans use 3–4 W (D5.9) and set targets of 2.5 and 3.5 W, which no setting can reach.
   - The inbox says "watts not measured", but the percentages were in the logs all along.
4. **With the cooler the phone drew about 1.2 to 1.6 times the power at a lower thermal status.** It drew about 8.5 W against run A's 5.5–7 W in play (corrected 5 Dec from "1.5 to 2 times", 8.1–8.8 W against 4.0–5.4 W), and Link's house held 29–30 fps at status 0, against 22 fps at status 3 without it. The run was confounded by the air conditioning and a slipping mount, as the inbox says.
5. **"Status 1 from 38 °C" is where status 1 clears as the phone cools, not where it starts.** Rising edges fall on the table: 40, 42 and 45 °C [file 03].
6. **The memory-map fix works.** Maps held at about 33,300 of 65,530 (51 %) through the second half of run E. This is the first on-phone confirmation of upstream #776 [file 01].
7. **The panel itself drops to 30 Hz at a 30 cap,** so a late frame costs 33.3 ms more, not 8.3 or 16.7. The floor test does not record the panel's rate [file 01].
8. **"A restart does not empty the swap" has the mechanism wrong.** zram does not survive a reboot; the swap filled again after boot [file 03; expertise, high].

## Errors found

Ordered by what they would cost the owner. "Checked" means the grading session read it at the source; the rest were checked by the reviewer named.

| # | Error | Where | Status |
|---|---|---|---|
| 1 | **The GameNative hand-over ref holds the wrong APK for route B.** `refs/builds/gamenative-f7` holds `GameNative-F7-c0115b2` (patches 0001–0004 and 0006, **not 0005**). STATE.md, chain D16.38, B16.3 and O16.1, and `kit/gamenative/FULL-STEAM.md` say `51f07a6`, with all five patches, waits there. Signing what is there would give route B an APK without the one patch it needs | STATE.md (corrected in this commit); chain link 16; FULL-STEAM.md | Checked (`git ls-remote`, `ls-tree`) |
| 2 | **Both GPL APKs are already public with no licence, notice or pointer to their source.** `refs/builds/banana-f7` and `refs/builds/gamenative-f7` hold the APKs and checksums only. C18.6 and STATE open item 11 treat publishing the source as a future duty; under GPLv3 the public ref already conveys the APK | `.github/workflows/banana-native-f7.yml` (the hand-over step); chain C18.6 | Checked |
| 3 | **Patch 0001 cannot go to WineHQ "as it is".** Wine's clean-room guidelines and developer FAQ took a note on LLM-written code on 14 April 2026, and Wine's maintainers apply it: merge requests with LLM-written code were withdrawn or closed from May to July, one naming Claude (corrected 5 Dec 2026: it said patches naming Claude were flagged in May; chain-inbox GRD3). 0001 was written by an AI session. The route that works is the plain bug report (B13.6), from which a Wine developer writes the fix | chain C13.3, B13.5, L13.10, C8.2; STATE open item 4 (corrected in this commit) | Checked on the web |
| 4 | **The heat budget is low, and its targets are unreachable** (see the previous section, item 3) | chain D5.9, D5.10; `research/12-fold7-heat-fix/07-power-budget.md`; `08-proof-plan.md` | Checked (arithmetic) |
| 5 | **C11.6 fails and C5.13 is wrong; the inbox's RL1, RL2, RC3 and RC4 must not be folded in as written** (previous section, items 1 and 2) | chain links 5 and 11; `chain-inbox/2026-12-04-fold7-runs/logic-and-conclusions.md` | Checked |
| 6 | **"Tiled resources work on Turnip" is more than the probe showed.** The probe only creates reserved resources (`CreateReservedResource`). It never maps a tile (`UpdateTileMappings`), so sparse binding, KGSL's bind path and reads of unmapped tiles never ran. The stop rule for Enhanced's drivers tests creation only | `kit/wine/ENHANCED.md`; STATE (Enhanced row); chain C15.1; the exam's dx12 key | Checked (`f7d3d12probe.c`) |
| 7 | **"Blocked by the account" is stronger than the evidence.** L8.3 ("both launchers end at the same place, so the stack is not at fault") does not follow, since both share GameNative's Steam layer. That layer has refused things: the CDN token, AppID 7's ownership ticket, and Show CD key getting no answer in 10 s. Steam's `Fail` for 3240220 is expected under both readings, so it is not a control. "Most likely the account; the Steam session not ruled out" | chain L8.3, C8.3; STATE (Legacy row) | Reviewer 02, expertise (medium) |
| 8 | **`expert/fex/09` says patch 0006 was "Needed" and tags it [F7].** The chain withdrew that premise (D8.15, D8.16, L8.9), and 0006's own commit message repeats it. The file is staged for the chain (MD13) and would carry the error in | `expert/fex/09-wine-arm64ec-and-wow64.md` (lines 189, 196, 429); `kit/wine/patches/0006-…` | Checked |
| 9 | **The kit's verdicts can be wrong.** (a) and (b) were checked at source; (c) to (f) were reproduced by reviewer 05: | `kit/f7kit/bench.py`, `stats.py`, `cli.py` | See each item |
| | (a) `f7 report` recomputes the floor without the lost-frame count, which reaches the verdict only at capture (`bench.py:445`), so a void run can come back as strict | | Checked |
| | (b) `f7 compare` takes the higher value as better for every metric, so the arm with the larger frame-time spread wins (`stats.py:291`) | | Checked |
| | (c) after a pause the capture adds the whole frame history again: 387 frames recorded for 210 drawn, with time running backwards. Found by the audit of 3 Dec, still not fixed | | Reproduced |
| | (d) a lost frame in minute 1 voids the whole run | | Reproduced |
| | (e) a partial last minute is judged | | Reproduced |
| | (f) `bench`, `ab` and `repeat` wait for "cool" by a different rule from `heat check` | | Reproduced |
| 10 | **The kit writes the local time zone into every log record, and the redacted bundle keeps it** (`log.py`, `_now()`). The bundle uses the weaker of three redactors on a logcat that holds every app's lines, and its raw files include the full package list and `dumpsys shortcut` | `kit/f7kit/log.py`, `cli.py`, `doctor.py` | Checked (`log.py`); rest reviewer 05 |
| 11 | **Banana patch 0015's automatic settings can flap, and can lock in indoors.** Its stay band (1,800 to 1,300 draws, about 28 %) is narrower than its own effect (a shorter distance cut 2,600 draws to 1,445, about 44 %). Its open-area test uses GPU milliseconds, which rise when patch 0005 lets the clock fall while 0015 holds 20 fps | `banana/patches/0015-…` | Reviewer 04 (code read; the cycle inferred) |
| 12 | **The A/B rules cannot decide.** Three runs per arm give an exact test no p-value below 0.10. "B beats A in both pairs" fires about 25 % of the time when the drivers are equal. There is no ABBA order and no start-state covariate, and fps at a cap is censored | chain L7.19, C7.8; `research/turnip-adreno830/06-test-plan.md`; `research/fps/07` | Reviewers 01 and 03 (statistics) |
| 13 | **Smaller ones:** | | |
| | C11.5 says adb cannot read the GPU; `thermal_pwrlevel` and `max_pwrlevel` are readable (RD4) | | |
| | D12.19 gives V30's zero-millisecond wait without its effect: KGSL waits without limit, about 2–6 % of a frame | | |
| | Patch 0004's 20 s timeout can never fire, as JavaSteam gives up at 10 s; `runCatching` swallows cancellation | | |
| | Patch 0003's header keeps the withdrawn "lmkd closed the game" | | |
| | `expert/mesa` dates noconform's removal twice, differently | | |
| | 0009 blames Adreno for the NaN mist with no run on another GPU | | |
| | STATE says 183 kit tests pass (204 do) | | |
| | C5.13's conclusion text still reads "policy, not heat" | | |

## Every gap, discipline by discipline

Severity: **C** critical, **H** high, **M** medium, **L** low. Each is argued, with its source and where it belongs, in the file named.

### The GPU stack ([01](01-gpu-stack.md))

- **C:** No model of what a frame costs in Qualcomm's driver: CPU per render pass and per submit, the fence wait that puts CPU and GPU in series, and the cycles per draw. Without it, clock scaling cannot predict fps.
- **C:** No game has run on Turnip on this phone. The cheapest grounding is a Turnip arm in Banana Native (O12.7).
- **H:** Who sets the clock caps is unknown. Fix: poll `thermal_pwrlevel`, `max_pwrlevel`, `min_pwrlevel` and devfreq at 1 Hz; run one session with the performance hints off.
- **H:** GameNative runs have no GPU clock source, though Banana Native's app process can read `gpuclk`. A GameNative F7 patch could log the same line.
- **H:** No tile-count arithmetic. At 720p Turnip's GMEM gives about 11 bytes a pixel a tile, so concurrent binning, V30's main risk, barely engages for GTA V; that changes at 1080p.
- **H:** `adb shell cmd gpu vkjson` has not been captured. It needs no cool start and settles the stock driver's features and limits.
- **M:** Other observability, untried:
  - Samsung's `/sys/kernel/gpu/` nodes;
  - Perfetto `gpu_frequency` and `gpu_work_period`;
  - AGI;
  - per-pass GPU timestamps and `VK_QCOM_tile_properties`.
- **M:** No energy model of direct rendering against tiled rendering. About 50–150 mW at 720p: real but second-order.
- **M:** No hypothesis list for the occlusion drop-outs on a binning GPU.
- **M:** The KGSL timeline and sync model is not stated in one place.
- **M:** No check that `FD_DEV_FEATURES` reaches Turnip inside GameNative (read `maxSubgroupSize` in the probe).
- **M:** No compositor-side second frame source.
- **M:** What DXGI reports with no `VK_EXT_memory_budget` on the stock driver is unstated.
- **L:** The map-count plateau is not in the inbox.
- **L:** No line says that each Qualcomm driver build also empties Qualcomm's own shader cache.
- **L:** How Gamescope's output reaches Android is unknown.
- **L:** `adb logcat -s MESA` with `TU_DEBUG=startup` is untried.

### The Windows layer ([02](02-windows-layer.md))

- **H:** No record of Wine's, Proton's or GameNative's rules for AI-written contributions (error 3). They belong in `expert/00-ai-rules.md`, and B13.5 should be marked rejected.
- **H:** Why only `Launcher.exe` needs TSO is unexplained. Check for PE volatile metadata with `llvm-readobj --coff-load-config` on Launcher.exe, RockstarService.exe, GTA5.exe and libcef.dll. If Enhanced's executable carries it, TSO may be nearly free there.
- **H:** Why DXVK 2.5 and later would lose on KGSL is untraced. The likely cause is Mesa's emulated timeline semaphores with zero-timeout waits, which V30 lacks the fix for. Run a 2×2 of driver against DXVK version, not the unreleased Mesa draft as the cure.
- **H:** The cost of running DXVK and VKD3D-Proton as x64 code under FEX is never asked. Fix: an Enhanced A/B with ARM64EC d3d12 and d3d12core (hook fix included) and an x64 dxgi, against the x64 3.1 package; the same for DXVK on Legacy.
- **H:** A real tiled-resource probe (error 6): map a tile, copy, read back, and read an unmapped tile, about 80 lines.
- **H:** Cheap activation checks before any 100 GB route:
  - Steam's licences page (package type; gifted or family-shared);
  - the Social Club account's linked platforms;
  - a PC install started and paused, then Manage › CD Key;
  - a trace of the launcher's Steam ownership request;
  - a positive control for `steam-cdkey`.
- **M:** The four TSO variables were never tried one at a time (prediction: TSOEnabled alone suffices).
- **M:** #142's value can be predicted by counting unnamed semaphores per second on 7014. Its correctness edges (duplicated or inherited handles) are unexamined.
- **M:** No cost model of the WoW64 and ARM64EC thunks per frame.
- **M:** No FEX profiling recipe for the phone.
- **M:** The stock driver's 1M update-after-bind descriptors are unchecked; it could refuse the device before any feature-level question.
- **M:** Which descriptor model VKD3D-Proton 3.1 uses on Turnip is unrecorded.
- **M:** No residency or memory-pressure estimate for Enhanced on 16 GB with a 4.8 GB budget.
- **M:** No DXVK HUD or log from the phone, ever.
- **M:** The lean Wine build has no test that drops one patch at a time (expected lean set: 0009, 0010, perhaps 0005).
- **M:** Try `steam.exe` without `-silent`, then `-cef-disable-gpu` for route C, before building another APK.
- **L:** Patch 0003 saves at most about 0.1 s.
- **L:** 0005's debug-register zeroing rests on an unread conversion.
- **L:** The Thor's 9 % TSO cost overstates Oryon's, which keeps LRCPC2.
- **L:** RDRAND on Oryon under FEX is unrecorded.
- **L:** DXVK's compile-thread count on 2 performance cores is unexamined.

### The platform, heat and measurement ([03](03-platform-heat-measurement.md))

- **C:** No energy meter. `current_now` is refused on this phone, so `bench`'s watts never worked. Use the polled charge counter, Perfetto `android.power`, or `dumpsys batterystats --history`. Read the history now: it may still hold the 3–4 Dec runs.
- **C:** `f7 bench` has never recorded a real session, so the floor test has never met frame data.
- **H:** A floor verdict can already be estimated from the five-second lines at a 30 Hz panel (missed refreshes = 30 / fps − 1). On that estimate run E's house reads practical-like and run A fails. Add the estimator to `heatlog.py`.
- **H:** Cap changes should be read as events (Perfetto `cpu_frequency_limits`, `cpu_frequency`, `sched_switch`, `gpu_frequency`, with `sys.siop.level`). One session settles who sets the caps and where the threads run.
- **H:** Membership of the performance-hint session is unchecked (`dumpsys performance_hint`). If the encoder thread is outside it, no boost reaches it.
- **H:** Samsung's game governor should be modelled as a governor reacting to load and targets, not as a ceiling.
- **H:** A two-node thermal model fitted to the logs: a fast node for the chip and the virtual skin (under 1 min) and a slow node for the body and battery (about 12–14 min, against the 4 min assumed). With energy per frame, sustainable fps = (P_sustained − P_base) / energy a frame.
- **H:** Energy per frame as the scene metric (about 0.3 J in Link's house).
- **H:** Thread-level CPU accounting. The encoder thread, not the replay thread's 43 ms, sets the frame. Placing it on a prime core is a cheap lever nobody has named.
- **M:** An iso-performance cooler test: at a cap both arms hold, compare power and the headroom slope, not fps.
- **M:** Room, airflow and posture as recorded covariates.
- **M:** The late cost in refreshes per minute, beside the late share.
- **M:** A predeclared analysis per run: outcome, unit, test and threshold.
- **M:** The 30 Hz panel trade is unweighed: it saves 1–5 % of the power, and every miss then costs more.
- **M:** SKIN is a virtual, load-led sensor, so "start cool" sets how soon the phone reaches Samsung's set point, not where it settles.
- **M:** The dew point under the cooler: humidity unmeasured, a cell at 15–17 °C.
- **M:** A boot-time swap curve.
- **L:** Memory as a heat source is overstated: tens of mW. The cost is stalls; measure `pswpin` against long frames.

### The apps and emulators ([04](04-apps-emulators.md))

- **H:** No tile-rendering tests for the flicker. Log the index of the first zero in each pass (a fixed index means a query-slot limit). A/B the render resolution, which changes the bin count.
- **H:** No debuggable F7 Banana build for AGI or RenderDoc captures and the Vulkan validation layers, synchronisation included, without root.
- **H:** A licence and a source pointer should go in each hand-over commit now (error 2). Where the stage's libraries came from should be checked, as they are copied byte for byte from the official APK with no proof they match `BASE_COMMIT`.
- **M:** No minimal Vulkan repro of the occlusion fault outside Banana Native, which would give a bug report Qualcomm could act on.
- **M:** No power A/B for patches 0005 and 0015, and the two were never analysed together as control loops.
- **M:** No run on a non-Adreno GPU for the NaN mist, and no read of the translator's handling of the Switch's "zero times anything is zero".
- **M:** Dolphin's CPU-side settings are missing (Dual Core, Sync GPU Thread, the CPU clock override), as is whether Samsung's cap even applies to Dolphin. Shader thread counts could go in the GN7E69.ini the kit already writes. A 2-minute speed-percentage run should come before any 30-minute floor run.
- **M:** GameNative's path from present to panel (X11 or Gamescope) is unmeasured, so even pacing of a divisor cap is assumed.
- **M:** No debuggable variant of the F7 GameNative app either.
- **M:** A route rule is missing: check entitlement and ownership first. The fact that blocked Legacy came from a one-minute tool run, after 14 Wine builds.
- **L:** Ubershader cost on Adreno is not separated from the miscompile fix.
- **L:** "No basis for 60 fps" is cheap to fix.

### The engineering ([05](05-engineering.md))

- **H:** Fix the measurement path (error 9) and add fault-injection tests for the capture loop: pause, resume, layer switch, overrun, adb timeout.
- **H:** Golden tests on the five committed Fold 7 logs. Today's verdicts are HOT, HOT, WARM, HOT, WARM, and nothing pins them while `heatlog.py` changes daily.
- **H:** Run folders should record what judged them: the kit's commit, a rules version, timestamped overruns. The kit is version 0.1.0 for ever.
- **H:** `kit/tools/steam-cdkey` takes the Steam password with caret-ranged dependencies and no lockfile (`.gitignore` drops it on purpose).
- **H:** The build workflows give a write token to the whole job while upstream Gradle and download scripts run. Split read-only build jobs from the hand-over, and set `persist-credentials: false`.
- **H:** No automatic secret or personal-data scan; three redactors with different coverage; a time zone in 40 commit headers.
- **M:**
  - All 56 actions are pinned by tag, not SHA, and there is no Dependabot.
  - Five toolchain downloads have no checksum.
  - Toolchains float.
  - There is no build-provenance attestation.
  - The hand-over ref races between branches, with no concurrency group.
  - The owner's signing key is used in AI sessions with a hand-written, untested v2-only signer.
- **M:**
  - Perfetto FrameTimeline should be the frame source, with one-second `--latency` polling as the fallback.
  - The data are untyped dicts (48 mypy errors).
  - `heatlog.analyze` is 447 lines and mixes rules with prose.
  - `cli.py` hosts both the device kit and the chain's tools.
  - The same parsing appears in several places.
- **M:**
  - Content checks share a test suite with unit tests, so a research edit turns "Kit tests" red.
  - CI has no lint, type check or coverage gate.
  - CI contacts Steam on every research push.
  - The Python 3.9 floor, past end of life, is the commonest cause of red runs.
- **M:** The planned AI judge and stager would let text crawled from the web reach commits. Keep their output in a pull request or an artifact.
- **L:** History hygiene: 172 of 259 subjects over 72 characters, and single commits of 34,000 lines.
- **L:** No developer documentation or data-format specs.

### The knowledge base and its search ([06](06-knowledge-base-and-retrieval.md))

- **C:** The newest data are not in the memory every session loads (F1).
- **H:**
  - The byte limits are full (F2).
  - There is no structured store for measurements (F3).
  - Word search is weak (F4).
  - The chain holds 22 % of the research (F6).
  - The checks are text against text, by one model family (F8).
  - The judge's gate is too small to mean anything (F9).
- **M:**
  - Copies drift (F5).
  - Labels carry no uncertainty, sample size or check date (F7).
  - The exam measures too little, once (F10).
  - Pages are hard to read on the phone (F11).
  - Upkeep is overtaking measurement (F12).
  - SKIN is a virtual sensor (F14).
- **L:** No time model (F13).

## Gaps that cut across everything

1. **Under-measured, and under-read where measured.** 19 % of data lines are this phone's. The richest logs so far (runs A and E, about 14,000 lines each) were read for fps and thermal status, while the cost lines that explain the result went unread.
2. **Point estimates.** Almost no figure carries a range, a sample size or a predicted interval it can be checked against. The one "confirmed" prediction (L11.3) was outside its own interval.
3. **No way to see inside the GPU or the scheduler.** No GPU capture, no validation layer, no Perfetto trace, no energy counter has been used, though each is possible without root.
4. **Experiments that cannot decide.** n = 1 per condition, three runs per arm, no ABBA order, and fps censored at the cap.
5. **Cheap decisive checks come late.** The CD-key fact came after 14 Wine builds. `vkjson` needs no cool start and is still unread. Entitlement is still unchecked before a 105 GB download.
6. **Correlated reviewers.** Every author, auditor, examiner and grader so far, this grading included, is an AI model of one family. No human expert or upstream maintainer has read a claim.
7. **Process over phone time.** The machinery around the knowledge (indexes, queues, inbox, audit, exam, pool, the planned judge) grows faster than the data it is for.

## What it would take to get beyond the top 1 %

1. **Instrument once, reuse every run.**
   - One Perfetto config for every phone session: FrameTimeline; CPU frequency, limits and `sched_switch`; GPU frequency; `android.power` and battery counters.
   - Debuggable F7 builds for AGI, RenderDoc and the validation layers.
   - `vkjson` and `dumpsys performance_hint` in `f7 doctor`.
2. **Predict with numbers, then test.**
   - A frame-cost model per game: CPU per pass and per submit, GPU cycles per draw, and the serial part.
   - A two-node thermal model with energy per frame.
   - Write each prediction as an interval before the run.
3. **Design runs that decide.**
   - Paired, ABBA, with the start state recorded as a covariate.
   - At least five runs per arm, or several alternations within one session.
   - Iso-performance comparisons on energy and headroom slope, not fps at a cap.
4. **Fold the phone's data first.**
   - Split the full links.
   - Keep a measurement table as the source of truth.
   - Generate a one-screen owner page from the open items.
5. **Search that finds:** ranked, with synonyms, standing lines by default, and recall measured on the exam.
6. **Break the correlation.**
   - A judge from another model family.
   - A human or maintainer read of the twenty claims that carry the most decisions.
   - A fresh exam set.
7. **Engineering that a measurement can be trusted on.**
   - Fix the verdict bugs, with fault-injection and golden-log tests.
   - Record the code version in every run.
   - Least-privilege, SHA-pinned CI.
   - Corresponding Source beside every APK.

## Fix queue, in order

"Owner" means a decision or a step on the phone; "session" means work a Claude session can do from the repository.

| # | Who | What | From |
|---|---|---|---|
| 1 | Owner | Do not sign the APK on `refs/builds/gamenative-f7` for route B: it lacks 0005. A session rebuilds with all six patches first | Error 1 |
| 2 | Session | Fix `f7 report` (persist overruns), `f7 compare` (direction per metric), the duplicate frames, the minute-1 and partial-minute rules, and one "cool" rule; add a test for each | Error 9 |
| 3 | Session | Fold the 3–4 Dec runs into the chain and STATE.md. Withdraw C11.6, rewrite C5.13 as "set by load and heat; mechanism open", and correct D5.9 and D5.10 with the measured watts. Do not fold RL1, RL2, RC3 and RC4 as written. Give run C an arm with Keep cave walls off | Errors 4 and 5; the previous section |
| 4 | Owner | Read `adb shell dumpsys batterystats --history` soon, while it may still hold the 3–4 Dec runs; and `adb shell cmd gpu vkjson` once | Gaps C (03), H (01) |
| 5 | Session | Put COPYING and a SOURCE note (upstream commit, picks, patches, workflow commit, where the stage came from) in every hand-over commit; check the stage's provenance | Error 2 |
| 6 | Session | Mark B13.5 rejected (Wine refuses LLM code); keep B13.6, the plain bug report, for the owner to file in their own words; add Wine to `expert/00-ai-rules.md` | Error 3 |
| 7 | Owner | Before any 105 GB download: Steam's licences page, the Social Club account's linked platforms, and a PC install started and paused, then Manage › CD Key | Gap H (02) |
| 8 | Session | Extend the DirectX 12 probe to map and read a tile; change Enhanced's stop rule to use it | Error 6 |
| 9 | Owner, then session | One Perfetto trace during Ocarina play (the config in file 03), to see who moves the caps and where the encoder thread runs | Gaps H (03) |
| 10 | Session | Security: a lockfile for `steam-cdkey`; read-only build jobs and `persist-credentials: false`; actions pinned by SHA; checksums on downloads; one redactor, written in UTC; a CI privacy scan | File 05 |
| 11 | Session | Patch 0015: widen its stay band beyond its own effect and judge open areas on clock-free counts; analyse it with 0005 as one loop | Error 11 |
| 12 | Session | The A/B rules: ABBA, at least five runs per arm or within-session alternation, the start state as a covariate, iso-performance arms for the cooler | Error 12 |
| 13 | Session | Search: rank, synonyms, standing lines by default; a recall@10 test on the exam's questions | F4 |
| 14 | Owner | Room for the chain: split links 5, 7, 11 and 18, or lift the limit on links that are not loaded | F2 |
| 15 | Session | Correct `expert/fex/09` and 0006's message on the withdrawn premise before MD13 is folded; fix the smaller errors in item 13 of the errors table | Errors 8 and 13 |

## Since then (5 December 2026)

The session of 5 Dec worked three items of the knowledge base's findings ([06](06-knowledge-base-and-retrieval.md)), part of item 3, the pass mark of 03's fix list and item 8's build; the fix queue's other items stand as written.

- **Item 13, search (F4): done.** `chain find` matches word forms, US and UK spelling, parts and a synonym table ("flickering", "vapor chamber" and "wave64" now find their lines), ranks the best first, lists standing lines before replaced ones and staged lines apart, and `chain show` prints a staged line in full. `chain recall` scores it on 52 cases from the exam's misses and this grading's failed searches, R31–R52 from the second sitting: 50 reached in the first 10, against 26 for the search as it was ([recall.json](../../chain/exam/grading/recall.json)).
- **F8, text against text: in part.** `chain verify` recomputes 23 claims from the evidence itself, not from the reports: the run logs and thermal dumps, the DirectX 12 probe's code and result, the kit's code run on made-up inputs, the patch folders and, with `--refs`, the build refs. Its first run corrected five statements ([STALE-FIXED](../../research/STALE-FIXED.md)), and it names the lines the evidence shows wrong as written, which wait for item 3's fold-in: C5.13, C11.6, C15.1, D5.9, D5.38, L7.22, L11.3, L14.18 and O9.1 in the chain (L7.22 and L14.18 named after the second sitting's graders found them); RC4, RD43, RL1 and RL2 in the inbox; two statements in STATE.md, corrected on 5 Dec after the second sitting; and, with `--refs`, B16.3, D16.38 and C6.4 (V42, added then, reads the Banana Native hand-over ref). A second model family and a human read are still open.
- **F10, the exam: done in part.** The points that newer evidence overturned are marked in each key's last section (26 notes on 32 lines of ten keys), among them every one this grading named (01, items 4–5; 02, the tiled buffer; 03, items 1, 2 and 4; 04, the GPL). Three new examiners wrote a fresh set of 15 questions from the reports and the evidence, one on the CPU side of Qualcomm's driver (01, item 6) and two on engineering (05). Both sets were sat again: the first set 23 correct and 29 partly (16 and 35 on 3 Dec), the fresh set none correct and 15 partly, its main cause a missing line in all 15; the scores and the causes are in [chain/exam/](../../chain/exam/README.md), and the graders' 124 fixes are staged in [chain-inbox/2026-12-05-exam/](../../chain-inbox/2026-12-05-exam/README.md). The graders also found error 6's wording, "tiled resources work", in `kit/wine/ENHANCED.md` and eleven report files (sixteen places); it is corrected there (item 8, the probe that maps a tile, is still open).
- **Item 3, STATE.md and the reports only: in part.** The lines of STATE.md that the exam's graders found stale on 5 Dec were corrected from the inbox and point at it: run A and run E done, and the next runs (RO1, RO2) with this grading's changes (an arm of run C with Keep cave walls off; RO1's forecast fails, M11); the heat table and the kernel read on 3 Dec (RD1, RD4); the CPU caps no fixed ceiling (GRD5, GRL3); the Legacy row softened to "most likely the account; the Steam session is not ruled out" (02, E5.1–E5.2); route C's result and Show CD key's run (MD1, MD2); the hand-over ref's build 5 (later that day this session's own push put build 4's tree back on the ref: STATE and check V42 say so). The reports that restated those lines carry dated notes from the same sources (report 12's log analysis, README, hand-off, checklist, cool profile, build changes, Samsung settings and proof plan; FPS reports 03 and 07; the GTA V translation notes; the Ocarina manifest; report 13's merge list, items 1 and 12 made). Rows in [STALE-FIXED](../../research/STALE-FIXED.md) and the corrections log of the [README](../../README.md). The links themselves wait for the fold-in, and so do the kit's pass mark and the rest of report 13's merge list.
- **03's fix list, item 1, the pass mark: done in the kit and the reports.** `f7 heat check` excuses no CPU pair any more: with the game closed every cluster must be at 85 % of its top clock. `f7 heat log` judges heat by the thermal status and the headroom, and reports the CPU and GPU caps as notes with how the capped windows split between light and open scenes (only a log with no thermal status is still judged by its caps). Report 12's proof plan, checklist and cool profile carry dated notes; `chain verify` V10 checks the code and names C5.7 and D5.43 wrong as written. The chain's lines (C5.7, D5.43, C5.13) wait for the fold-in: staged as CPD1 and CPC1 in [chain-inbox/2026-12-05-kit-caps/](../../chain-inbox/2026-12-05-kit-caps/README.md). Item 1's other parts (the watts, an energy-a-frame line) and item 2 (the kit's charge counter, refresh rate and the 30 Hz estimator) are open.
- **Item 8, the probe that maps a tile: built, not run.** The probe now maps a tile of a reserved buffer and of a reserved texture, writes and reads them back, reads the unmapped tile beside each (zeros expected) and tests aliasing, with 5-second GPU waits; its summary prints "Tile mapping: works" or where it failed. `kit/wine/ENHANCED.md` step 2 makes that line the tiled must line. It compiles with the workflow's flags; the run is on the phone, one per driver of step 2's item 5 (staged TD1; `chain verify` V15). GRO3's other half, the system driver, is the same run with **System** chosen.

## How this was done, and its limits

- **Six parts.**
  - Five reviewers, each told to grade against people beyond the top 1 %, worked read-only. Each first read the chain links in full and the reports, code and logs behind the lines that carry decisions, and only then the audit and exam files for their area.
  - The grading session measured the knowledge base and search itself with the repository's tools.
  - The common brief and score scale are in [00-brief.md](00-brief.md).
- **Checked before it went in.** The grading session read at the source every finding that changes a decision:
  - the build refs (`git ls-remote`, `ls-tree`);
  - the run E log lines;
  - `timeline.tsv`, regrouped by run and thermal status;
  - the battery arithmetic;
  - the probe's code;
  - the kit's `bench.py`, `stats.py` and `log.py`;
  - `expert/fex/09`;
  - Wine's rule on LLM code, on the web.

  Points marked "expertise" in files 01–05 are the reviewers' own knowledge with a confidence level: leads to check, not facts.
- **Limits.**
  - The reviewers and this session are AI models of the same family as the authors, so some blind spots are shared.
  - Their memory ends about mid-2026, so later upstream events were judged by the repository's evidence or a web check.
  - Web checks used public search only; nothing personal was sent.
  - The scores are judgments on a stated scale, not measurements: read them for the pattern across disciplines, not the last point.
- **What this commit changed beyond this folder:**
  - two statements in STATE.md (errors 1 and 3), with rows in STALE-FIXED.md;
  - the verified findings staged for the chain in [chain-inbox/2026-12-04-grading/](../../chain-inbox/2026-12-04-grading/README.md);
  - one line in CLAUDE.md pointing here.

  Nothing in `chain/`, the patches, `banana/` or the workflows changed.

## Files

| File | What |
|---|---|
| [00-brief.md](00-brief.md) | The brief and score scale every reviewer used |
| [01-gpu-stack.md](01-gpu-stack.md) | The Adreno 830 and Qualcomm's driver, Turnip and Mesa, Vulkan |
| [02-windows-layer.md](02-windows-layer.md) | Wine, Proton and ARM64EC, FEX, DXVK, VKD3D-Proton, GTA V's activation |
| [03-platform-heat-measurement.md](03-platform-heat-measurement.md) | Android and One UI without root, heat and power, measurement and statistics |
| [04-apps-emulators.md](04-apps-emulators.md) | GameNative, Banana Native and the recompile, Ocarina's picture, Dolphin and the ports, routes, architecture and licensing |
| [05-engineering.md](05-engineering.md) | Code, tests, CI and builds, security and privacy, maintainability |
| [06-knowledge-base-and-retrieval.md](06-knowledge-base-and-retrieval.md) | The knowledge base and its search, by the grading session |
