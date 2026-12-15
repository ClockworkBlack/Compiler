# Review C: the phone as a platform, heat and power, and measurement

Reviewer scope: three disciplines, each graded on its own:

1. Android 16, One UI and Samsung firmware as a platform without root.
2. Thermal and power engineering of a phone running games.
3. Performance measurement and statistics: proving a frame-rate floor, frame pacing on Android, A/B design on a phone whose temperature drifts, error bars.

Written 4 December 2026. Read-only on the repository.

## What I read and what I recomputed

**Read in full:**
- `chain/05-heat.md`, `07-thirty-fps-floor.md`, `09-next-data.md` and `10-phone-platform.md`.
- All of `chain-inbox/2026-12-04-fold7-runs/`.
- `research/12-fold7-heat-fix/07` and `08`, and the two run notes.
- `research/fps/07` and `research/13-measurement-gaps/README.md` with its error-bar and CPU-heat notes.
- The kit's `stats.py`, `bench.py`, `heat.py`, `heatlog.py` and `thermal.py`, and their tests.

**Sampled:**
- `research/fps/05`.
- `research/13-fold7-firmware-and-android` 06 and 07.
- `research/memory-maps` 01–02.

**Read last, after forming my view:**
- `audit/2026-12-03/03-heat-and-phone.md` and `04-picture-and-floor.md`.
- `chain/exam/grading/heat.md`, `measurement.md` and `android.md`.

**Recomputed from the raw logs (nothing taken on trust):**
- From the 4 Dec logs of runs A and E: every pace line (fps, GPU busy, clocks and caps, panel Hz, headroom), the pace-cost lines (the replay and encoder threads) and the overlay lines (battery % and °C).
- `timeline.tsv` and `readings.tsv`, against those logs.
- The three `dumpsys thermalservice` files.
- `bench.py`'s idle path, run against a fake adb.

Markers:
- **[verified at source]**: I read the log, code or file myself.
- **[expertise, high/medium/low]**: my own knowledge, with my confidence.
- **[inferred]**: my own arithmetic on the project's data.
- **[unverifiable]**: neither the repository nor my knowledge settles it.

## Scores

| Discipline | Overall | Accuracy | Mechanism depth | Breadth | Grounding on the Fold 7 | Quantitative rigour | Judgment and actionability | Currency |
|---|---|---|---|---|---|---|---|---|
| 1. Platform without root | **71** | 70 | 76 | 78 | 62 | 62 | 76 | 80 |
| 2. Heat and power | **57** | 50 | 60 | 72 | 58 | 44 | 60 | 72 |
| 3. Measurement and statistics | **65** | 72 | 76 | 72 | 35 | 70 | 66 | 76 |

**Platform: strong senior level, held back by attribution.**
- The firmware, rollback, sandbox and adb work is careful and sourced.
- Where it goes wrong is in attributing who sets the clocks.
- A new two-run dataset now contradicts both the chain's model (C5.13, "policy, not heat") and the inbox's replacement model (RL1, RL2: "the caps follow skin temperature").

**Heat and power: competent, not senior.**
- The start-cool rule is sound as a validity rule.
- But the central number, the 3–4 W budget, is off by about 1.7×. The project's own logs show it, and nobody computed it.
- The CPU and GPU caps are misattributed, and the cooling model is optimistic.
- The proof plan's power targets (2.5 W and 3.5 W) cannot be reached by any setting.

**Measurement and statistics: high on paper, low on the phone.**
- The floor-test design, and the statistics in `13-measurement-gaps`, are close to top-practitioner level.
- But the chain still carries the old protocol: three runs per arm, minimum p 0.10.
- `f7 bench` has never produced a frame-level record of a real session.
- The two valid 4 Dec runs give no floor verdict, although one can be read from logs already in the repository (see M1 below).

---

## Discipline 1: Android 16 and One UI as a platform without root

### Strengths

1. **Firmware provenance and the one-way update.**
   - `chain/10-phone-platform.md:72–76` (D10.49–D10.53) traces Samsung's S25 and S25+ kernel source down to the `cpufreq_limit` tables, and marks the Fold 7's own package as unread.
   - L10.7 (`chain/10-phone-platform.md:91`) catches the A/B-slot trap, where a routine restart finishes an update the owner did not choose.
   - C10.1 (`:113`) is the correct call: hold the firmware until a baseline exists.
   - [verified at source]
2. **Thermal API reading is correct and was tested by prediction.**
   - The headroom scale (D5.18, `chain/05-heat.md:32`) is AOSP's, (skin − (severe − 30)) / 30.
   - O9.1 (`chain/09-next-data.md:11`) predicted light at 40 °C, moderate at 42 and critical at 47. The phone's own dump (`research/12-fold7-heat-fix/logs/2026-12-03-thermalservice.txt:33`) confirmed all three.
   - A falsifiable prediction that held is rare in projects like this. [verified at source]
3. **adb readability is treated as an empirical question.**
   - D10.30–D10.34 (`chain/10-phone-platform.md:53–57`) and `13-measurement-gaps` keep "denied" as an answer, not as a gap to paper over.
   - Example: `/proc/swaps` Permission denied (inbox RD5, `data.md:15`). [verified at source]
4. **The kit's parser handles the thermal service output.**
   - `thermal.py`'s `parse_thermalservice` reads both the current and the cached blocks.
   - The run E notes correctly flag the cached block as stale (`logs/2026-12-04-run-e-notes.md`, "After"). [verified at source]

### Errors

**P1. The CPU and GPU caps are neither "policy, not heat" nor "skin temperature".** Severity: high.
- **Who holds which model:**
  - The chain's C5.13 (`chain/05-heat.md:120`) holds that Samsung keeps the app at 1,996 / 1,958 MHz as a policy.
  - The audit (finding 1) holds that these are Samsung's heat steps, led by skin temperature.
  - The inbox (RL1 and RL2, `chain-inbox/2026-12-04-fold7-runs/logic-and-conclusions.md:9–10`, with RC4 at `:27`) holds that the cuts begin at about 38 °C skin (headroom 0.77) and that "below 0.73 the same app got 3,532 / 4,473".
  - The exam key (`chain/exam/grading/android.md:16–17`) says "not a heat step", and makes 1,996 / 1,958 the start check's pass mark.
- **Run E contradicts all four:**
  - **The porch, at thermal status 2** (headroom 0.88–0.94, 03:26:29–03:29:41 and 03:30:41–03:32:57): CPU caps at the top clocks, 3,532 / 4,473 MHz, and the GPU cap at 1,200 MHz, minute after minute.
  - **Link's house, at status 0** (headroom 0.73–0.79, 03:11–03:24): CPU caps alternating every 5 s between 1,996 / 1,958, 2,227 / 2,246, 2,400 / 2,438 and 2,745 / 2,649. The GPU cap fell 1,200 → 1,100 → 967 → 900 → 832.
  - So the caps were higher at the warmer status 2 than at status 0, and changed within seconds when the scene changed: 03:24:59 caps 2,400 / 2,438; 03:25:04 the top caps, as the porch loaded.
  - Grouped by cap level, run E's top-cap rows have the heaviest load (median about 3,080 draws, 12 fps) at headroom up to 0.92. Its low-cap rows are the house (about 1,020 draws, 25–29 fps) at a median of 0.77.
  - [verified at source: run E log pace lines, `timeline.tsv` run-e rows; my grouping script]
- **The inbox chose its rows:**
  - RD32 (`data.md:62`) gives "every clock at its top" only for the status-0 porch minutes (03:35–03:41).
  - It leaves out that the caps were already at the top during the status-2 porch minutes.
  - RL1 and RL2 were then built on the warm-up and the house only.
- **What the data allow** [inferred, medium confidence]:
  - The limiter is not driven by Android's virtual SKIN sensor alone. Two explanations remain:
    - (a) a budget- or demand-driven limiter. In the house, CPU and GPU were both near full use, and both were trimmed. On the porch the GPU was only about 58 % busy (48.5 of 83 ms) and the hot threads ran in series, so the same budget left the caps at the top.
    - (b) Samsung's limiter reads sensors the cooler affects differently, such as the AP or PCB thermistors under the plate, while the virtual SKIN carries a strong load term. Evidence for this: SKIN rose by about 4 °C within 10 s of the porch loading (headroom 0.77 → 0.91 at 03:25:04–03:25:09). No glass surface does that.
  - Either way, a fixed 1,996 / 1,958 pass mark and "2.0 means a warm skin" (RC4) are both wrong rules.
- **Consequences:**
  - `heat.py:204–217` and `heatlog.py:52` (`SAMSUNG_APP_CEILING_MHZ`) build their start check on a model the data reject.
  - So do the 12/08 pass test's "GPU cap ≥ 1,020 MHz, CPU caps ≥ 1,996 / 1,958" (`research/12-fold7-heat-fix/08-proof-plan.md:13`, `:52`).
  - In the cooled house, at status 0 and 29–30 fps, run E failed the GPU-cap half of the pass test (900 MHz) while the game held its cap.
- **The test that separates (a) from (b):**
  - Hold one static scene at a fixed cap for 5 min, with and without the cooler.
  - Log every thermal zone each 5 s: `dumpsys thermalservice`, the current block.
  - Also log `getprop sys.siop.level` and the cap-change events (P5 below).

**P2. "Status 1 from about 38 °C" (inbox RD3, `data.md:13`) reads the cooling side of hysteresis as the onset.** Severity: medium.
- **Rising edges in run A** fall exactly on the table:
  - status 1 at headroom 0.84 (40.2 °C) at 01:44:23;
  - status 2 at 0.92 (42.6 °C) at 01:44:48;
  - status 3 at 1.00 (45 °C) at 01:47:08.
- **Falling edges sit about 2 °C lower:**
  - in run E, 2 → 1 at 0.83 and 1 → 0 at 0.74–0.78;
  - status 3 still held at a current 42.0 °C in the 02:14 dump.
- **What the 38.0 °C is:** the 38.0 in the NONE slot of `mHotThrottlingThresholds` (`2026-12-03-thermalservice.txt:33`) is most likely where light clears, not where it starts [inferred, medium].
- **Why it matters:** the inbox's RL1, "cuts begin at about 38 °C inside status 0", leans on RD3.
- [verified at source: run A and E timeline transitions; the three dumps]

**P3. "A restart does not empty the swap (4.7 GiB stayed)" gets the mechanism wrong.** Severity: medium.
- **Where:** inbox RD7 (`data.md:17`), RL7 (`logic-and-conclusions.md:15`) and run A's notes (`logs/2026-12-04-run-a-notes.md:7`).
- **The mechanism:** zram is compressed RAM. Its contents cannot survive a reboot, and nor can storage write-back, whose zram device is reset at boot. [expertise, high]
- **What the reading shows:** the 4,706 MiB at the 01:28 check, minutes after the restart, means the swap was refilled after boot (apps relaunching, Samsung's preloading and swappiness), or the restart did not happen as recorded.
- **What it changes:** C10.5's "restart before a session" (`chain/10-phone-platform.md:117`) buys no empty swap at all. Its value for memory is unmeasured.
- **The right reads:**
  - `/proc/meminfo` SwapFree at 1, 5 and 15 min after boot;
  - `dumpsys meminfo`'s "ZRAM:" line;
  - `/proc/vmstat` `pswpout` and `pswpin` across the session.

**P4. "Every clock at its top" (inbox RD32, `data.md:62`).** Severity: medium.
- **What was at the top:** only the caps.
- **What the cores actually ran at:**
  - On run E's porch, the prime cluster (policy6) ran at 1,017 MHz, nearly idle, in 79 of 147 heavy rows.
  - The performance cluster (policy0) ran mostly at 2,745 MHz against its 3,532 cap.
  - On run A's porch the hot threads sat on the prime cores at their 1,958 cap, with policy0 at 1,152.
  - [verified at source: pace lines' `CPU MHz now/cap`, heavy rows, both runs]
- **So:**
  - Thread placement differed between the two runs, and a cap at the top did not deliver top clocks.
  - The binding CPU limit is the scheduler and governor (schedutil, Samsung's EMS, the ADPF boost), not the cap.
- **No chain line knows this.** Not even the proof plan's run K, `DM_VK_AFF_ALL=63` (`08-proof-plan.md`), asks where the encoder thread ran.

### Gaps

| ID | What a top specialist would have | Severity | Where it should live |
|---|---|---|---|
| P5 | **Read the cap changes as events, not 5 s samples.** Perfetto with the ftrace events `power/cpu_frequency_limits`, `power/cpu_frequency` and `sched/sched_switch` (and `power/gpu_frequency`) can be traced from the shell on a user build [expertise, medium-high]. It gives the exact time of each cap move and which core each frame thread ran on. That would settle P1 and P4 in one session | high | `chain/10` B line; `13-measurement-gaps` already names `power/gpu_frequency` |
| P6 | **ADPF hint-session membership.** The runner logs an "ADPF present period" (pace lines), but no file asks which thread IDs are in its hint session. If the encoder thread (59 ms of CPU a frame on the porch) is not in it, the Power HAL never boosts it. That fits policy0 sitting at 2,745 of 3,532 MHz while the frame was 30 ms over its 50 ms target. Read with `dumpsys performance_hint` during play [expertise, medium] | high | `chain/18` (runner) and `chain/10` (platform), O line |
| P7 | **Samsung's game governor as a governor, not a ceiling.** GOS and SSRM set limits from a per-game performance profile and from load. The 2022 GOS episode showed it is target- and demand-driven, not a fixed per-app cap [expertise, medium]. The chain should state the alternative model (P1a) and the reads: `sys.siop.level`, `dumpsys` of Samsung's heat services (list them with `dumpsys -l`), and Game Booster's per-game level | high | `chain/05` L line replacing C5.13; `chain/10` D line |
| P8 | **What a reboot does to swap.** See P3. Add a boot-time SwapFree curve as a 2-minute read | medium | `chain/10` O10.2 |
| P9 | **`dumpsys batterystats --history` keeps a fine-grained charge history** (battery level, voltage and, on most builds, a `charge=` coulomb reading in mAh at each history step) [expertise, medium]. Read it soon after a run and it gives the energy of the 3–4 Dec runs after the fact, which nobody measured (RD43). Its buffer is finite, so read it before it rolls over | high | `chain/10` B line; `kit/f7kit/doctor.py` probe |

---

## Discipline 2: thermal and power engineering

### Strengths

1. **"Start cool, every session" is the right validity rule**, and C5.12 ("status 0 is not a cool start", `chain/05-heat.md:119`) is the right refinement.
   - The kit's start check gates on both headroom (a fast node) and battery temperature (a slow node). Whether by design or not, that is the correct two-time-constant gate.
   - It is coded in `heat.py:151` with `START_OK_HEADROOM` and `BATTERY_OK_C`. [verified at source]
2. **The GPU cycles a frame are measured, and they hold across clocks.** The chain's worry in L5.14 (`chain/05-heat.md:88`) that throttled frames cost more is now answered:
   - the house: 36.0 ms at 660 MHz scales to 26.4 ms at 900 against 27.0 measured (+2 %);
   - the porch: 76.0 ms at 734 MHz scales to 46.5 ms at 1,200 against 48.5 measured (+4 %).
   - Scaling by clock holds on this phone from 660 MHz up. The inbox's RL5 says so (`logic-and-conclusions.md:13`). [verified at source]
3. **Cooler handling.**
   - S5.1 (`chain/05-heat.md:126`) and RL9 (`logic-and-conclusions.md:17`): the bare back, its own 40 W supply, never pre-chill, condensation named.
   - The run E notes record the AC confound honestly. [verified at source]
4. **Charging heat is measured, not assumed.** Inbox RD12 and RD14 (`data.md:32`, `:34`): about 16.5 W at 33–34 °C; rest draw about 0.3 W. [verified at source]

### Errors

**H1. The power budget is wrong by about 1.7×, and the project's own logs show it.** Severity: critical.
- **The claim:**
  - D5.9 (`chain/05-heat.md:23`) and 12/07 (`research/12-fold7-heat-fix/07-power-budget.md:17`): "3 to 4 W for the whole phone, best estimate 3.5 W".
  - 12/07 `:22`: unfolding gives "3 to 4 W unfolded against 3.3 W folded".
  - The proof plan's targets of 2.5 W for light scenes and 3.5 W outdoors (`08-proof-plan.md:84`) rest on these.
- **What the logs show.** The overlay lines in the run logs carry the battery percentage, and the Fold 7's battery is 17.1 Wh (12/07 `:13`). From them [inferred; the readings are whole percents, so a drop of d points is d−1 to d+1; the gauge's own error and the battery's real capacity are unknown]:
  - **Run A, throttled play** (status 3 from 01:47; open, on a stand, room 20.6–21.1 °C):
    - 45 % at 01:47:33 (log line 4636) to about 28 % at the end of the run (the 28 % is the owner's figure before the next charge, in the run E notes);
    - about 2.8 Wh in about 26 min, **about 5.5–7 W**.
    - Samsung's controller held SKIN near its set point (headroom 0.98–1.00) all that time, so this is the sustainable dissipation of the open, bare phone. About 0.4 W of it went into warming the battery and body (battery 33 → 36.4 °C, about 200–250 J/K), which leaves **about 5.5–6 W shed**.
  - **Run A, title screen:** 51 % (line 244, 01:33:43) to 48 % (line 2636, 01:44:13), **about 2–4 W**, against D5.10's 1.6–2.1 W for menus.
  - **Run E, with the cooler** (the cooler runs from its own charger):
    - 50 % from line 904 (the first reading at 50 %, 2.4 minutes into the log) to 28 % at line 13462 (29.0 minutes): 22 points in 26.6 minutes, **about 8.5 W (8.1–8.9 W)**; its 30 readings fall 0.83 points a minute, also 8.5 W;
    - the house alone, 46 % at 7.6 minutes to 39 % at 15.9: about 8.6 W (7.4–9.9 W).
    - Corrected 5 Dec (`chain verify`, V3): this started from a later reading at 50 % (line 1365, 03:11:04), allowed a point at each end and gave 8.1–9.7 W, and the house 8–9.6 W.
- **What follows:**
  - The bare, open phone sheds about 6 W at Samsung's regulated skin, not 3.5 W.
  - The house in Ocarina costs about 0.29–0.31 J a frame for the whole phone (at 900 MHz GPU). A bare phone's 6 W therefore holds about 20–23 fps there, which is what run A measured (21.9 fps at status 3).
  - Light scenes at 30 fps need about 8–9 W, so 30 in the house needs a cooler, or about 30 % less work a frame.
  - The 2.5 W and 3.5 W targets cannot be met by any setting that renders the game.
  - The audit's physics check (`audit/2026-12-03/03-heat-and-phone.md:454–459`, 3–4.5 W folded, "not double" open) underestimated the open phone on a stand, which shows four faces to the air. It was a sound method, but with the wrong area.
- **Why nobody saw it.** RD43 (`data.md:78`) records "battery watts during play (the kit's bench was not run)" as not measured. The percentages were in the logs all along.

**H2. C7.1's "30 in light scenes" on a bare phone is now contradicted for Link's house.** Severity: high.
- **The claim:** C7.1 (`chain/07-thirty-fps-floor.md:92`) keeps "30 in light scenes, 20 outdoors".
- **The data:**
  - Run A held the house (about 1,025 draws) at 21.9 fps for 11 minutes at status 3;
  - run E held it only with the cooler: 29–30 fps from 03:16.
  - H1's energy per frame explains why.
- **What is fair to say:** the house is heavier than the menu-like light scenes the chain had in mind. The kit itself counts it as an open scene: `HEAVY_DRAWS 1000` in `heatlog.py`, RO7.
- **Two things follow:**
  - the chain should name which scenes "light" means, by draws a frame or by J a frame;
  - and it should say that on the bare phone even the house does not hold 30 sustained.
- [verified at source]

**H3. The cool-down model is too optimistic.** Severity: medium.
- **The claim:** D5.34 (`chain/05-heat.md:48`) and 12/07 `:81–82` give the open phone's half-time as 4 min (tau about 5.8 min).
- **What was measured** [verified at source; fit inferred]:
  - **Battery, open, screen off:** 34.1 → 25.2 °C from 02:43:47 to 02:57, room 20.6 °C (RD14). That is tau about 12–14 min, a half-time of about 9 min.
  - **Skin after run A:** fell fast at first (42 → 38.3 °C in about 1.5 min), then slowly, about 9 min for the rest.
- **What it shows:**
  - There are two nodes: a fast virtual-skin and AP node (well under a minute) and a slow chassis and battery node (12–14 min).
  - "READY" after 3 min (the run A notes' `heat wait`) is the fast node only.
  - Run A's start check passed with the battery at 33.3 °C, about 12.7 K of stored heat, against 26.1 °C before run E.
  - The A-against-E comparison is therefore confounded by start state as well as by the AC and the mount. RL4 notes the start difference only as headroom 0.60 against 0.70.

**H4. "Memory as a standing heat source" (inbox RC5, `logic-and-conclusions.md:28`) overstates it.** Severity: low-medium.
- **The size of the work:**
  - Swap grew by 3.3 GiB over about 40 min in run A and 5.9 GiB over about 34 min in run E: about 2–3 MB/s.
  - LZ4 or LZO compression runs at hundreds of MB/s per core, so this is under 1 % of one core, tens of milliwatts against 6–9 W. [expertise, high on the magnitude]
- **The real cost is latency.**
  - Major faults are frequent: 70,197 in run A's 511 long frames, 34,257 in run E's 667.
  - But the median major faults in frames over 100 ms and in frames up to 100 ms were about the same (1–2). So even the stall link is weak in these logs. [verified at source; my parse]
- **Fix:** RC5 should become a latency item. Measure it with `/proc/vmstat` `pswpin` against the long-frame times.

**H5. The virtual SKIN sensor is treated as skin.** Severity: medium.
- **The evidence:**
  - D5.18 and L5.22 treat "skin" as a surface temperature.
  - The inbox's own RL3 (`logic-and-conclusions.md:11`) sees +4 °C in 10 s, and a fall of 9 °C in 3 min after stopping.
  - A glass surface cannot do either. SKIN is a virtual sensor, a weighted mix led by AP and PCB thermistors, possibly with a power term [expertise, high that it is virtual; medium on its make-up].
- **Consequences:**
  - (a) Headroom is a fast proxy for load as much as for stored heat.
  - (b) Status 3 for 27 min (run A) is Samsung's controller holding its set point, so "start cool" changes how fast the phone reaches the set point, not where it settles. The 12/07 and 12/08 framing of a cool start as a performance lever over 30 minutes is wrong. It is a validity rule.
  - (c) Under a cooler the mix can read cool while the battery or chassis warms, or the reverse. The audit's expert note b6 says this, and run E shows it (battery 15–17 °C under the plate while SKIN read status 2).

**H6. Condensation is not ruled out.** Severity: low-medium.
- **What was seen:** the cooler held the battery cell at 15–17 °C, below the 20.6 °C room. The plate itself is colder.
- **Why "glass dry" once is not enough:** at 20.6 °C the dew point is about 10 °C at 50 % RH, 12.7 °C at 60 % and 15 °C at 70 % [expertise, high on the psychrometrics].
- **Fix:** a hygrometer and a contact thermometer on the plate's edge cost little. Neither humidity nor plate temperature is measured (RD43).

### Gaps

| ID | What a top specialist would have | Severity | Where it should live |
|---|---|---|---|
| H7 | **An energy meter.** `dumpsys battery`'s "Charge counter" (µAh) polled every 30 s, or Perfetto `android.power` battery counters (named in `13-measurement-gaps/notes/gap-gpu-clock-readers.md:67`, never used), or `batterystats --history` (P9). `current_now` is denied on this phone (RD6), so `bench`'s watts never worked here | critical | `kit/f7kit/bench.py` SAMPLE_SCRIPT (`bench.py:60`); `chain/05` D line |
| H8 | **A two-node thermal model fitted to the logs.** Fast node (AP and virtual skin, tau under 1 min), slow node (chassis and battery, tau about 12–14 min), and a sustained-power set point (about 6 W open on a stand at 20.6 °C). With it, sustainable fps per scene = (P_sustained − P_base) / energy a frame. That one equation replaces most of 12/07's cases table | high | `research/12-fold7-heat-fix/07`; `chain/05` L line |
| H9 | **Energy a frame as the scene metric.** J a frame for the house (about 0.3), the porch and the title, at fixed caps. It makes settings A/Bs comparable across start states | high | `chain/07` D line; `f7 heat log` output |
| H10 | **An iso-performance cooler test.** At a fixed cap that both arms hold, compare power and the slope of headroom or battery, not fps, which is censored at the cap | medium | `08-proof-plan.md` run E; inbox RO2 |
| H11 | **Room, airflow and posture as recorded covariates** (the audit's finding 3 covers the screen; add airflow, as run E's AC showed) | medium | start record in `heat check` |

---

## Discipline 3: measurement and statistics

### Strengths

1. **The floor test is defined on late frames per minute, not on averages.**
   - `stats.py:83–85`: the late line is 1000 / target + 500 / refresh, 37.5 ms at 30 fps on a 120 Hz panel.
   - `stats.py:88–133`: minute 1 is excluded; freezes of 1 s or more fail.
   - L7.6 (`chain/07-thirty-fps-floor.md:64`) explains why a median cannot prove a floor.
   - This is the right design, with tests in `kit/tests/test_floor.py`. [verified at source]
2. **Frame pacing is understood at source level.**
   - D7.33 (`chain/07-thirty-fps-floor.md:47`) reads Banana Native's frame step from the code: the hold, the late mark, why a 30 cap never steps to 20.
   - `research/fps/05`, section 1, does the refresh-grid arithmetic correctly. [verified at source]
3. **`13-measurement-gaps` is close to top-practitioner statistics.** I checked its numbers:
   - with three runs per arm the minimum p is 0.10;
   - four per arm give 0.029, and six pairs 0.031;
   - the strict test passes reliably only at a true late share of about 0.5 % (I get 0.24–0.33 failures by chance at 0.6 %);
   - Wilson intervals; autocorrelation and N_eff; block bootstrap; runs of about 30 late frames in Banana Native (`notes/gap-error-bars.md:61–67`).
   - [verified at source; arithmetic re-run]
4. **Honest statuses.** C7.6 and C7.8 say "built" and "unproven". No floor is claimed. [verified at source]

### Errors

**M1. The two valid runs of 4 December give no floor verdict, though one is in the logs.** Severity: high.
- **The gap:** no `f7 bench` ran (RD43), so the inbox reports only medians.
- **The derivation:**
  - At a 30 cap on a 30 Hz panel, which run E's house rows were in 194 of 208 rows and run A's in 224 of 312, a frame can only be 33.3 ms or a whole number of 33.3 ms periods.
  - Each 5 s pace line's fps therefore gives the missed refreshes a frame exactly: m = 30 / fps − 1. That equals the late share when no frame misses twice. [inferred; exact under the stated condition]
- **Run E's house, per minute, panel at 30 Hz** (my parse of the pace lines):
  - 03:16–03:20: 2.1–4.5 %;
  - 03:21–03:24: 0.1–1.8 %;
  - before 03:16: 10–24 %.
  - Over 03:16–03:24 that is a practical-style pass over 9 minutes (under 5 % overall, no minute over 10 %) and a strict fail (most minutes over 1 %). It covers 9 minutes, not the 20 required.
    - *Corrected 5 Dec 2026 (the exam's second sitting, measurement key; `kit/f7kit/stats.py`, `floor_test`, lines 181–182; staged ED49):* not a practical pass either. Practical also needs a P99 of at most 50 ms, and on a 30 Hz panel each late frame lasts 66.7 ms, so with over 1 % of frames late P99 is about 66.7 ms and the kit returns FAIL. Practical is within reach only on a 60 or 120 Hz panel, where a miss lasts 50 or 41.7 ms.
- **Run A's house and walk out:** 9–51 % a minute, a clear fail.
- **What to do:** this estimator should go into `heatlog.py` now, for any window whose panel reads 30.0 Hz. It turns every past log into floor data.
- [verified at source; computed from both run logs]

**M2. A 30 Hz panel doubles the cost of every miss, and no file weighs that.** Severity: medium-high.
- **The chain's aim:** D18.28 and S18.11 (`chain/18-banana-native.md:47`, `:121`) seek to hold the panel at 30 Hz, for an "estimated 0.1–0.3 W" (`research/fps/05`, section 2).
- **The cost:** at 30 Hz a late frame is 66.7 ms; at 60 Hz it is 50 ms. In run E's house, 2–4 % of frames were 66.7 ms.
- **The trade:** against the measured 6–9 W, 0.1–0.3 W is 1–5 %.
- **My view:** for judder at a 30 cap, 60 Hz is likely the better trade on this phone [inferred].
- **The test:** an A/B on the late share, as one change.

**M3. The chain still prescribes A/B designs that cannot decide.** Severity: high.
- **Where:**
  - L7.19 and C7.8 (`chain/07-thirty-fps-floor.md:77`, `:99`);
  - FPS 07's protocol, "A/B: three runs per arm, alternating" (`research/fps/07-proving-a-30-fps-floor.md:127`);
  - and through them every A/B in `08-proof-plan.md`.
- **The flaw:** three runs per arm have a minimum p of 0.10 and cannot reach 0.05 whatever the effect.
- **Status:** `13-measurement-gaps` found this on 4 Dec, but it sits staged, not in the chain.
- **Missing beyond that:**
  - **Order:** ABBA, or randomised blocks within a night, so drift does not line up with an arm.
  - **Start state as a covariate:** battery °C and title-screen headroom.
  - **Outcomes that are not censored at the cap:** energy a frame, headroom slope, time to status 2, late share.
  - The inbox's RO2 ("each from the same rested start") is the right instinct, but it is one pair: n = 1 a cell.

**M4. `f7 bench` duplicates frames after any idle spell.** Severity: medium. The audit found this on 3 Dec (finding 8), and it is still unfixed.
- **Where:** `bench.py:296–306` sets `last_ts = None` after 10 idle polls, and `:273` then re-takes the whole 127-frame window.
- **What my simulation adds** (fake adb, poll 0.2 s): 863 frames recorded against about 239 real. Time went backwards 5 times, so the minute bucketing in `floor_test` also misfiles frames.
- **The fix the audit gives** (keep `last_ts` for the same layer; drop timestamps at or before it) is right.
- [verified at source; simulation]

**M5. The floor test takes the refresh rate from the manifest, not from the phone.** Severity: low.
- **The code:** `bench.py:510` falls back to 120 Hz; `:270` only warns.
- **Why it is low:** the 37.5 ms line still catches every miss at 30 or 60 Hz, as intervals are 66.7 or 50 ms.
- **What it costs:**
  - "On pace" and the strict median rule are judged on the wrong grid;
  - the report cannot tell a 41.7 ms miss from a 66.7 ms one.
- **Fix:** record the measured period each minute and the late cost in refreshes.

**M6. The watts in `bench` never worked on this phone, and the chain treats them as one known issue among others.** Severity: high.
- **The chain's view:** D7.37 (`chain/07-thirty-fps-floor.md:51`) worries about `abs()` and guessing the unit.
- **The real problem:** `current_now` and `voltage_now` are Permission denied (RD6), so `bench` records no power at all.
- **What follows:** the proof plan's watt targets (`08-proof-plan.md:84`) have no instrument. See H7.

### Gaps

| ID | What a top specialist would have | Severity | Where it should live |
|---|---|---|---|
| M7 | **At least one bench run of a real session** with SurfaceFlinger `--latency` (or `--timestats`, as FPS 07 plans), so the floor test meets data once | critical | `chain/09` O9.2 and O9.6 |
| M8 | **The late cost in refreshes, per minute,** next to the late share (a 66.7 ms miss is not a 41.7 ms miss) | medium | `stats.floor_test` |
| M9 | **Late shares from the 5 s pace lines** (M1), with the 30 Hz condition checked per line | high | `heatlog.py`; `chain/07` D line |
| M10 | **A predeclared analysis per run:** outcome, unit (minute or session), test, and the result that would change the plan. `chain/09` gives predictions, which is good, but no decision thresholds with error bars | medium | `chain/09`; `08-proof-plan.md` |
| M11 | **Thread-level CPU accounting in the logs.** The runner logs the encoder thread at 58–61 ms on a core a frame on the porch (pace-cost lines), but the inbox quotes only the replay thread's own CPU (about 43 ms) as "host CPU" | high | inbox RL5 and RO1; `chain/07` and `chain/18` |

**About M11, which is also an error in the inbox:** RC3 and RO1 (`logic-and-conclusions.md:26`, `open.md:7`) predict 20 fps once GPU and "host CPU" each fall to 25–30 ms.
- The pace-cost lines show the frame is set by another thread [verified at source, run E log near line 13,000; run A porch 58.1 ms]. At status 0 with the caps at the top:
  - recording took 80.7 ms a frame;
  - 42.3 ms of that was "encoder drain", the replay thread waiting for the encoder;
  - the encoder was on a core for 59.2 ms;
  - 33.3 ms of that went on 1,816 render-pass begin/end calls a frame.
- The GPU (48.5 ms) was about 58 % busy.
- **So:**
  - The bound is the encoder plus the replay working in series, not the GPU or the replay's own CPU.
  - Shorter draw distance helps only as far as it removes passes.
  - Placing the encoder on a prime core (idle at 1,017 MHz in most porch rows, P4) is a cheap lever nobody has named [inferred, medium].
  - A lead to check, not a finding: the encoder's cycles a frame differed between runs (about 114 M on the prime cores in run A against about 167 M on policy0 in run E) [inferred, low; 5 s clock samples are coarse].

---

## What the audit and the exam missed or rated too generously

1. **The audit's finding 1 and the exam key both name a single driver for the caps.** Severity: high.
   - **Who said what:**
     - The audit (`03-heat-and-phone.md:24–55`) rightly doubts "policy, not heat", but replaces it with "Samsung's heat steps", skin-led.
     - The exam's Android Q1 key (`android.md:16–17`) and heat Q4 key (`heat.md`, Q4 point 1: "temperature-independent per-app ceiling") make the opposite claim.
   - **What run E shows:** neither holds. The caps were at the top at status 2 and trimmed at status 0 (P1).
   - Both graders' keys should be marked overturned by RD-level data before anyone sits the exam again. *(5 Dec: marked before the second sitting, in android.md and heat.md and in the other keys that repeat the claim (architecture, dolphin, measurement), each in its last section.)*
2. **The audit's budget physics.**
   - The audit (`03-heat-and-phone.md:454–459`) confirmed 3–4.5 W and "not double" unfolded from a convection estimate.
   - The logs give about 6 W open on a stand (H1).
   - Neither the audit nor the exam's heat Q3 key (which keeps "battery watts ≤ 3.5 W outdoors" as a reading) noticed that the battery percentages in the overlay lines already measure power. *(5 Dec: marked in the last section of [heat.md](../../chain/exam/grading/heat.md), Q3 points 3 to 5.)*
3. **The ratings were too generous.**
   - **The audit's "Accuracy 4" for links 5 and 10.** The chain's two load-bearing quantitative claims, the power budget and the cap model, are both wrong against the phone's own data. The audit could not have had run E. But the budget was already checkable from the 1 Dec and 2 Dec overlay percentages, and nobody looked.
   - **The audit's "Accuracy 4" for links 6 and 7.** "None is wrong" (`04-picture-and-floor.md:361`) is fair for the quoted figures. But the A/B protocol of three runs per arm is a rule that cannot decide, and it was rated without a power check: finding 6 checked only the flicker arms.
4. **What both missed in the frame pacing.**
   - The exam's measurement Q1 key is built on a 60 Hz miss of 50 ms. *(5 Dec: marked in the last section of [measurement.md](../../chain/exam/grading/measurement.md), Q1 point 5, with both runs' panel counts.)*
   - Neither noticed that the panel sits at 30 Hz at the 30 cap in most rows (both runs), where a miss is 66.7 ms, or that this choice is something the project itself pursues (S18.11).
5. **Not seen by either:**
   - SKIN is a virtual, load-led sensor (H5);
   - zram is emptied by a reboot (P3);
   - thread placement and the encoder bound the porch, not the caps (P4, M11).
6. **Where I agree and sharpen:**
   - **The audit's finding 2** (a USB cable passes the start check): agreed.
   - **The audit's finding 3** (screen and room): agreed. Add airflow, as run E's AC showed.
   - **The audit's finding 6** (status hysteresis): confirmed with numbers. Rising edges at 40, 42 and 45 °C; falling edges about 2 °C lower (P2).
   - **The audit's finding 8** (the bench duplicates): confirmed still present. The timestamps also go backwards.

## Fix list, in order

1. **Chain, link 5:**
   - Mark D5.9, L5.4 and the 2.5 W and 3.5 W targets as replaced: about 6 W sustained, open on a stand, at 20.6 °C [F7, from the battery gauge]; about 8–9.6 W with the cooler.
   - Add an energy-a-frame D line.
   - Replace C5.13 and the inbox's RL1, RL2 and RC4 with "the caps are not a function of Android status or headroom; driver open (P1a or P1b)".
   - Drop the 1,996 / 1,958 pass mark from `heat.py`, `heatlog.py` and the 12/08 pass test.
2. **Kit:**
   - Poll the charge counter in `bench` and `heat log`.
   - Add the 30 Hz late-share estimator to `heatlog.py`.
   - Fix the idle duplicates in `bench`.
   - Record the measured refresh rate per minute.
3. **Next phone session (read-only, about 15 min, any heat state):**
   - `dumpsys batterystats --history` at once, for the 3–4 Dec runs;
   - `dumpsys performance_hint` during play;
   - a Perfetto trace with `power/cpu_frequency_limits`, `power/cpu_frequency`, `sched_switch` and `power/gpu_frequency`;
   - `getprop sys.siop.level`;
   - SwapFree at 1, 5 and 15 min after a reboot.
4. **Protocol:**
   - Four or more runs per arm, or six or more pairs;
   - ABBA order;
   - start state as a covariate;
   - energy a frame and the late share as outcomes.
   - Fold `13-measurement-gaps` into link 7.
5. **Run E2:** the porch with the encoder thread placed on the prime cores (an affinity test, one change). Expect about 59 → about 47 ms of encoder time a frame if the cores' work a cycle is equal, so about 14–15 fps, not 20 [inferred, low-medium].
