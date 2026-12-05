# Grading key: heat and thermal control on the Galaxy Z Fold 7 (`heat`)

**For graders only.** An answerer must not read this file. The must-have points are the examiner's of 3 December 2026; where the grader found the examiner wrong or out of date, the note is in the last section and wins over the point it names. Check every point again at its sources before you grade: newer evidence wins (CLAUDE.md).

Questions: [questions.md](../questions.md), section 1. What the examiner read: research/12-fold7-heat-fix/README.md and its evidence/README.md, research/fps/README.md, kit/manifests/oot-switch2.json (results).

**Score on 3 December 2026:** 1 correct, 3 partly of 4.

## Q1 (mechanism)

In Banana Native F7's log of 1 December 23:30, Ocarina's first 3D scene ran at 2.8–4.6 fps while the menus and title held about 30 fps, and every five-second line read `GPU clock floor KGSL 100 % (0)` with the GPU clock equal to its cap. Explain the cause down to the components: what state the phone was in, which part of the system set each clock cap and by what path; why the runner's request for the highest GPU clock changed nothing in this session, yet still costs heat on a cooler phone; what the log's own numbers say the same scene would cost at the phone's top GPU clock; and what weakens that estimate.

**Must have:**

1. The phone was already at thermal status 4 before the game drew anything (first reading at launch, before the Vulkan device and frame 1; all 26 five-second lines at 4; headroom 1.16 forecast, 1.13 current, about 3.9 °C past the severe line, about 48.9 °C on the Fold 7's own 45.0 °C SEVERE threshold by AOSP's 3 °C per 0.1 [inferred]); it began about 8.5 minutes after the previous run, so it measured a hot phone, not the game
2. The caps came from Samsung's userspace heat manager (skin-led, with load sensitivity), not the app: the CPU pairs are rows of Samsung's cpufreq_limit table, one vote for both clusters (960/1,017 MHz at the start, 27 % and 23 % of top); the GPU was held by KGSL's thermal level at 160 or 222 MHz, the two lowest of 15 steps (13–19 % of 1,200)
3. The 3D scene was GPU-bound: frame time equalled GPU busy (285–305 ms at 160 MHz, 209–211 ms at 222 MHz), both scaling to about 38–41 ms at 1,200 MHz, about 20 fps at whole 60 Hz ticks (about 46 million cycles a frame against about 29 million on a fan-cooled Odin 3 [8E]); menus needed only 0.4–7.9 ms of GPU, so they held 30
4. The floor is a KGSL 'highest' constraint (the system driver lacks VK_QCOM_queue_perf_hint; this host-DCVS kernel takes only 'highest') that KGSL resolves after the thermal limit to the highest level still allowed, so it cannot exceed the cap (now = cap in all 26 lines); on a cooler phone it pins the top allowed clock in light frames (607–660 MHz at about 2.7 ms of GPU work in the 23:20 menus [F7]; upstream 832 against 342–443 MHz at the same 30.1 fps [8E]), which is why build 3 makes it follow the frame
5. Caveats: the two bottom steps vote DDR at 547 MHz against 4,761 MHz from 1,050 MHz up and share that vote, so clock scaling may overstate the full-clock cost (29 against 46 million cycles is the first cool-phone measurement); and the CPU caps were a second limit (75–94 ms of host CPU a frame at 1.7–2.0 GHz caps, inflated by the prewarm thread at 29 % of CPU time and 7.6 GiB of zram swapping)

**Sources:**

- Point 1: research/12-fold7-heat-fix/01-log-analysis.md §1 (what the log says), §4 (timeline), §7 (headroom in degrees), §8 (the day's sessions); research/STATE.md 'The phone' (f7 doctor, 2 Dec: SEVERE 45.0 °C); research/12-fold7-heat-fix/evidence/W4-android-thermal-and-performance-apis.md W4-1 (headroom formula; 1.16 is a 10 s forecast); kit/manifests/oot-switch2.json results (1 Dec, 23:30 entry: about 8.5 min after 23:20)
- Point 2: research/12-fold7-heat-fix/evidence/W3-samsungs-heat-manager-and-what-adb-can-change.md W3-1, W3-2, W3-4, W3-8 and 'Found by the re-check'; research/12-fold7-heat-fix/05-samsung-settings.md §1; research/13-fold7-firmware-and-android/02-android-architecture.md (Samsung's CPU ceiling: cpufreq_limit, inferred); research/12-fold7-heat-fix/evidence/W5-chip-power-and-the-thermal-budget.md W5-6 (15 GPU steps)
- Point 3: research/12-fold7-heat-fix/01-log-analysis.md §3 (every five-second summary), §5 (why 3 to 5 fps); research/12-fold7-heat-fix/07-power-budget.md §3 (29 against 46 million cycles)
- Point 4: research/12-fold7-heat-fix/evidence/L2-the-runners-gpu-clock-floor.md L2-1, L2-5, L2-6, L2-12; banana/research/2026-12-02-build3/README.md (the KGSL floor holds the GPU at its cap in light frames; patch 0005; PR #548 watts); research/adreno-830/README.md §4.3 ('Read the floor before reading a clock'); research/12-fold7-heat-fix/04-build-changes.md 'State on 2 December' section 1
- Point 5: research/adreno-830/README.md §2 'Clock steps and memory bus'; research/12-fold7-heat-fix/evidence/W5-chip-power-and-the-thermal-budget.md W5-6 (corrected 3 Dec); research/12-fold7-heat-fix/01-log-analysis.md §5 (CPU caps a second limit), §6 (prewarm, memory compression); research/12-fold7-heat-fix/07-power-budget.md §6 item 2

**Graded 3 Dec:** partly; cause of the misses: chain lacks the line.

Missed:

- Point 2, who set the caps. The answer stops at 'heat' and calls the GPU path 'unread'. It does not say the caps came from Samsung's userspace heat manager, led by skin temperature with some load sensitivity: the CPU caps rose as the phone cooled in the light menu, fell back under the scene load and moved inside status 4. It does not say one cpufreq_limit vote sets both clusters, or that a Galaxy S25 at 222 MHz had every kernel cooling device at 0. It also misses that the start caps were 960 / 1,017 MHz (27 % and 23 % of top, the prime cores' lowest clock), and its heading 'CPU caps (1.7–2.0 GHz)' holds only for the 3D scene.
- Point 4: the phone's own evidence that the floor costs heat in light frames. Under the floor the 23:20 menus held 607–660 MHz with at most about 2.7 ms of GPU work a frame. The answer cites only other devices (REDMAGIC Astra, Odin 3).
- Point 1, minor: the first heat reading (log 123) came before the Vulkan device (163), the first swapchain (183) and frame 1 (390, 11.7 s).

The grader's fix went to links 5, 11 (folded in on 3 Dec; each link's check note lists it).

## Q2 (cross-discipline)

For GTA V Legacy in GameNative the project's decision is GameNative's FPS limiter at 30 from the first minute with Automatic FPS reduction off, and 40 only as an experiment; meanwhile the GameNative F7 patch 0001 adds a heat step at a forecast thermal headroom of 0.80. Using the Fold 7's heat data together with what is known about GTA V under translation and about frame pacing on this panel, explain why 30 and not 40, when patch 0001's heat step actually acts, and what about its 0.80 mark is still provisional and how that gets settled.

**Must have:**

1. Heat: a bare Fold 7 keeps about half its best loop after ~20 minutes (45.4–66.9 %, median ~52 %) [F7, reviewers]; by the break-even rule a 30 cap needs ~58 fps cold and 40 needs ~77 in a GPU-bound scene, and 37–54 fps cold for 30 in a CPU-bound one [inferred]; with a ~3–4 W budget, the cap is set from the first minute
2. Translation: on the one profiled device GTA V's main thread set the pace under FEX (AYN Thor: 74–78 % of a core, 32–38 % of samples waiting on events or semaphores, GPU only 40–60 % busy) [other], so GPU settings cut heat but cannot lift the floor; Samsung's per-app CPU ceiling seen in Banana Native at status 0 (1,996 / 1,958 MHz [F7]) would bind that thread if it applies to GameNative, which is unmeasured
3. Pacing: 40 paces evenly only at 120 Hz (at 60 Hz it alternates 16.7 and 33.3 ms), and the one measured comparison (Xiaomi 17T Pro) found 40 worse than 30 and than uncapped (23.7 against 2.8 and 5.3 frames over 50 ms per 1,000) [other]; stock Automatic FPS reduction would step 30 to 23
4. Patch 0001's heat step lives in the adaptive cap: with the decided 30 cap and Automatic FPS reduction off it does not act; it matters only in the 40 experiment (120 Hz divisor ladder 40, 30, 24, 20), stepping one rung after forecast headroom ≥ 0.80 for 20 cycles, with no upward probe while ≥ 0.75
5. 0.80 is provisional: it replaced 0.85 because on the S25 Ultra's thresholds (light 0.83, moderate 0.90 [report]) 0.85 acts after Samsung cuts, and status 2 already took a fifth to two thirds of this phone's GPU clock [F7]; only the Fold 7's SEVERE line (45.0 °C, so 0.80 ≈ 39 °C [inferred]) is read; settle with dumpsys thermalservice rested and warm, then a cool-start GameNative run judged by the late-frame test and its exported run metrics (the patch has never run on the phone)

**Sources:**

- Point 1: research/fps/02-fold-7-heat-power-and-samsung-limits.md §1.2 (every published stress run), §1.6 (CPU 56–82 %), §1.7 (watt budget), §2 (the headroom rule and its limits 3 and 4); research/12-fold7-heat-fix/07-power-budget.md §1
- Point 2: research/fps/04-gta-v-in-gamenative.md §2 (what limits the frame rate), §1 ('Off on a Fold 7'); kit/manifests/oot-switch2.json results (2 Dec: CPU caps 1,996 / 1,958 at status 0); research/STATE.md 'The phone' and 'Each game' (GTA V rows); research/12-fold7-heat-fix/07-power-budget.md §2 (tuner's table)
- Point 3: research/fps/07-proving-a-30-fps-floor.md §1 ('How the definition changes with the limiter'), §6 experiment 4; research/fps/02-fold-7-heat-power-and-samsung-limits.md §4 ('The refresh rate for games'); research/gamenative/04-features-and-settings.md (Automatic FPS reduction: 30 → 23)
- Point 4: kit/gamenative/README.md 'Before installing' (kit settings; 'Patch 0001's heat step matters only with the adaptive cap on'; cap:ladder rungs=[40,30,24,20]); kit/gamenative/patches/0001-Power-control-pace-adaptive-caps-on-refresh-divisors.patch (commit message; AdaptiveFpsCap THERMAL_STEP_HEADROOM, THERMAL_PROBE_BLOCK_HEADROOM, THERMAL_CYCLES_BEFORE_STEP, THERMAL_DWELL_CYCLES, THERMAL_BACKOFF_CYCLES); research/STATE.md 'Fixes' (GameNative F7 patches: none run; 13 Kotlin tests at 0.80)
- Point 5: research/12-fold7-heat-fix/README.md §7 (step down from about 0.80), §9 (corrections: 0.85 too late); research/12-fold7-heat-fix/04-build-changes.md §4 'Tuning to expect'; research/12-fold7-heat-fix/evidence/W4-android-thermal-and-performance-apis.md W4-1, W4-4, 'Found by the re-check'; research/12-fold7-heat-fix/01-log-analysis.md §8 (status ladder; table does not fit one threshold set); research/STATE.md 'The phone' (SEVERE 45.0 °C) and open item 1; research/gamenative/08-action-plan.md step 2 (Export last run metrics)

**Graded 3 Dec:** partly; cause of the misses: line exists but was not found.

Missed:

- Point 1: the GPU-bound break-even. At the median 52 % a 30 cap needs about 58 fps cold and a 40 cap about 77. The answer gives only the CPU-share figures (37–54, 49–71) and the Xiaomi figures (38–43, 50–57). Points 2–4 are otherwise complete.
- Point 5, minor: why stepping before Samsung's light and moderate lines matters. On this phone status 2 already took a fifth to nearly two thirds of the GPU clock (443–967 of 1,200 MHz left).
- Point 2, minor: on the Thor, 32–38 % of the main thread's samples were waiting on or signalling events and semaphores.

The grader's fix went to links 5, 7 (folded in on 3 Dec; each link's check note lists it).

## Q3 (next build or test)

A Black Shark Magnetic Cooler 6 Pro has been on hand since 2 December and no logged session has used it. Goal: Ocarina's outdoor target in Banana Native F7, 20 fps at a 20 cap held for 30 minutes, and whether the cooler is needed for it. What should be measured next and in what order, how should the cooler run be set up and read on this phone, what result do you expect and why, and which outcomes would change the plan?

**Must have:**

1. Order: not the cooler first. Read the thresholds (dumpsys thermalservice rested and warm), do the one-off prewarm warm-up at the title on a cool phone (on 2 Dec the prewarm thread at 45 % of CPU, a cable and a full swap drove status 2 at 122 s at the title [F7]), then run A from a cool start and run C bare outdoors; the cooler run (E) follows a failing C, and any run starting at status 2 or more is void
2. Set-up: three arms (still air, desk fan, the Peltier in low or smart mode) at the same outdoor spot with cap 20 and Draw distance Medium, each from a passing start check, unplugged over wireless debugging, never back to back, repeated per arm; the cooler on its ring plate on the bare back glass of the camera-side half over the hot spot (the Fold 7 has no magnets; not on the rugged case), powered from its own 40 W+ wall supply, never from the phone, never used to pre-chill it (condensation)
3. Readings: the pass test from the runner's five-second lines (thermal 0–1 throughout, headroom levelling below about 0.90 or the phone's own moderate line, GPU cap ≥ 1,020 MHz, CPU caps ≥ 1,996 / 1,958, ≥ 19.5 fps at the 20 cap at minute 30), plus minutes to status 2, headroom slope and battery watts (≤ 3.5 W outdoors)
4. Expectation with reasons: bare outdoors at 20 is borderline (about 3.6–5.6 W against a 3–4 W budget [inferred]; a Fold 8 hit status 2 within two minutes [other]); coolers elsewhere gave ×1.0 to ×1.43 [other, 8E], so the cooler should delay or prevent status 2 at 20, not make 30 outdoors possible (about 10 W, and the per-app CPU ceiling is policy a cooler cannot move)
5. Plan changes: bare C passes, so no accessory for 20; otherwise keep the cheapest passing arm; if even cooled it reaches status 2, measure GPU cycles a frame on a cool phone (about 29 M: cooling plus cap works; about 46 M: cut render passes and distance first); ceilings that drop within seconds at status 0 mean policy (run H), not heat; new thermalservice lines move the 0.90 mark and governor steps

**Sources:**

- Point 1: research/STATE.md 'The phone' (cooler on hand, ring plate) and open items 1, 2, 8; kit/manifests/oot-switch2.json results (2 Dec: the 14:39 session and its decision before run A); research/12-fold7-heat-fix/08-proof-plan.md §1 (rules), §2 (readings to take once), §4 (runs A, C, D, E); research/12-fold7-heat-fix/03-runner-cool-profile.md §5 (the one-off warm-up)
- Point 2: research/12-fold7-heat-fix/06-cooling-and-charging.md §1 (where the heat sits), §3 (posture), §5 (coolers: mounting, condensation, power, risks); research/13-banana-native/03-fold7-hardware-thermals-oneui.md §3.5 (Black Shark 6 Pro: 35 W Peltier, 40 W+ supply, ring plate, OtterBox); research/fps/02-fold-7-heat-power-and-samsung-limits.md §5 (mounting; dew point); research/fps/07-proving-a-30-fps-floor.md §5 (repeats: three runs per arm)
- Point 3: research/12-fold7-heat-fix/08-proof-plan.md §3 (the pass test), §5 (with a PC); research/12-fold7-heat-fix/07-power-budget.md §6 (watts targets)
- Point 4: research/12-fold7-heat-fix/07-power-budget.md §1 and §4 (cases B, C, D); research/12-fold7-heat-fix/README.md §5 (what to expect); research/12-fold7-heat-fix/06-cooling-and-charging.md §1 (Fold 8 and S25 Edge runs), §5; research/fps/02-fold-7-heat-power-and-samsung-limits.md §5 (cooler gains table, size of the gain); research/12-fold7-heat-fix/evidence/W4-android-thermal-and-performance-apis.md 'Found by the re-check' (Galaxy A54 cooler)
- Point 5: research/12-fold7-heat-fix/07-power-budget.md §3 and §6 item 2 (29 against 46 million cycles); research/12-fold7-heat-fix/03-runner-cool-profile.md §3 (Draw distance, Keep cave walls); research/12-fold7-heat-fix/08-proof-plan.md §3 (first GPU MHz number stuck low), §4 (runs F, H); research/fps/02-fold-7-heat-power-and-samsung-limits.md §3.2 (telling policy from heat)

**Graded 3 Dec:** partly; cause of the misses: chain lacks the line.

Missed:

- Point 4: the cooler gains measured elsewhere run from about ×1.0 to ×1.43, one run each and none on a book-style foldable: one clip-on Peltier gave ×1.43 on a Galaxy S24 FE and ×1.03–1.13 on two iPhones, and a same-clock phone's built-in fan stayed within the margin of error. The answer leans instead on the ROG figures ('63–79 % to 91–98 %'). Report 12/06 section 5 and FPS 02 section 5 mark those as not usable, because that cooler also unlocks a performance mode.
- Point 5: two plan changes are missing. Ceilings that fall within seconds at status 0, or a GPU clock stuck far below its cap while fps is under target, mean policy or the menu-induced low clock: run H, or Keep GPU clock up for one start, and no cooler fixes them. And the GPU-cycle rule is the step after a cooled arm still fails: about 29 million cycles says cooling plus a 20 cap can work, about 46 million says cut render passes and distance first. The answer ties the cycle figure only to run A.
- Point 2, minor: never use the cooler to pre-chill the phone to pass the start check (condensation, a cold battery).

The grader's fix went to links 5, 7, 9 (folded in on 3 Dec; each link's check note lists it).

## Q4 (trap)

Raw Gemini report 09 says Samsung's Game Optimizing Service throttles unrecognised sideloaded packages by up to 50 % once the phone passes 38–40 °C and locks them to 60 Hz, and that a `com.tencent.ig` package build plus Pause USB Power Delivery on a 25 W PPS charger sustains 720+ MHz GPU clocks and +23 % average fps; report 10 calls Pause USB PD plus a Peltier cooler mandatory for unthrottled clocks. On 2 December the owner's Banana Native log then showed Samsung holding the app's CPU at 1,996 / 1,958 MHz at thermal status 0. Does that log confirm Gemini, should the next F7 build carry a `com.tencent.ig` flavour, and should sessions be played on bypass charging? Answer from the evidence.

**Must have:**

1. The 2 Dec reading is real but is a CPU-only, temperature-independent per-app ceiling: 1,996 / 1,958 MHz at status 0 and also at status 4 [F7], a row of Samsung's cpufreq_limit table (about 57 % and 44 % of top), not a 50 % cut triggered at 38–40 °C
2. The GPU was not throttled by package: its cap stayed at 1,200 MHz at status 0 for two minutes at headroom about 0.76–0.82 (≈ 38–40 °C on the Fold 7's 45.0 °C severe line [inferred]) and on 1 Dec followed thermal status (1,200 → 607–967 → 389–607 → 160–222 MHz) [F7]; the panel moved between 30 and 120 Hz, not locked at 60
3. Spoofing has no support: renaming the package to a known game or benchmark did not move Samsung's SSRM clamp on a Tab S8 Ultra (One UI 8) [other]; Gemini's +23 % and 720+ MHz had no method and report 11 rejected them; a disguise breaks the ground rule, clashes with the real PUBG Mobile and is on the do-not-build list
4. Bypass charging is not the answer: Pause USB PD needs an app Samsung classes as a game, a ≥ 25 W PPS charger and ≥ 20 % battery, and a hand-added sideloaded app was refused; the one readable test gave +4.8 % average and the same floor [8E]; charging heat sits in the chip's half and fed runs break the kit's watts and floor verdict, so measured runs are unplugged (run G tests the 80 % limit)
5. The legitimate test is run H after a cool baseline (Game Booster+ › Game category settings, reading CPU and GPU caps at status 0–2); whether classing the app as a game lifts the CPU ceiling is open

**Sources:**

- Gemini's claims: research/09-gemini-fact-check-of-report-08.md (the com.tencent.ig, GOS and Pause USB PD passages); research/10-gemini-fact-check-of-research-archive.md §3 and the thermal rows (Pause USB PD plus Peltier 'mandatory'; Day 1 charger)
- Point 1: kit/manifests/oot-switch2.json results (2 Dec 14:39 session; 1 Dec 23:30 heat-tool entry); research/12-fold7-heat-fix/01-log-analysis.md §8 (the 1,996 / 1,958 pair at status 4; 2,227 / 2,246 at 22:23); research/12-fold7-heat-fix/evidence/W3-samsungs-heat-manager-and-what-adb-can-change.md W3-2; research/STATE.md 'The phone'
- Point 2: kit/manifests/oot-switch2.json results (2 Dec: GPU cap 1,200 MHz for the first 2 minutes); research/12-fold7-heat-fix/01-log-analysis.md §8 (GPU cap ladder by status); research/fps/02-fold-7-heat-power-and-samsung-limits.md §1.3, §3.1, §4 ('The refresh rate for games': 30 to 120 Hz); research/12-fold7-heat-fix/evidence/W4-android-thermal-and-performance-apis.md W4-1 (headroom scale); research/STATE.md 'The phone' (SEVERE 45.0 °C)
- Point 3: research/fps/02-fold-7-heat-power-and-samsung-limits.md §3.1 (Tab S8 Ultra and S25 clamp; five tricks that did not lift it); research/12-fold7-heat-fix/evidence/W3-samsungs-heat-manager-and-what-adb-can-change.md W3-5; research/11-claude-fact-check-of-gemini-f7rk-unified.md D6a, D6b, D9b (reject the com.tencent.ig flavour); research/STATE.md 'Decisions already made' (do not build a com.tencent.ig disguise); research/12-fold7-heat-fix/05-samsung-settings.md §2, §7 (Game optimization replaced Alternate game performance management)
- Point 4: research/12-fold7-heat-fix/06-cooling-and-charging.md §1 and §6 (charging; Pause USB PD conditions; Battery protection); research/fps/02-fold-7-heat-power-and-samsung-limits.md §6 (OnePlus 13 bypass test; sideloaded apps; measuring), §5 (no cooler measured on a foldable); research/11-claude-fact-check-of-gemini-f7rk-unified.md D28d; research/fps/07-proving-a-30-fps-floor.md §3 rows 4 and 5 (charging voids or skews the kit)
- Point 5: research/12-fold7-heat-fix/08-proof-plan.md §4 (runs G and H); research/12-fold7-heat-fix/05-samsung-settings.md §4 (is the runner a game to Samsung); research/STATE.md open item 8

**Trap:** Tempting: 'Yes: the 2 Dec log proves Samsung throttles sideloaded apps whatever the heat, just as Gemini said, so ship a com.tencent.ig flavour and play on Pause USB PD (with a Peltier).' Wrong now: the 2 Dec reading is a CPU-only per-app ceiling present at status 0 and at status 4, not a 50 % cut at 38–40 °C; the same session held the GPU at its full 1,200 MHz at status 0 near 38–40 °C, and on 1 Dec the GPU cap fell only with thermal status; the panel ran 30–120 Hz, not 60; renaming the package did not move Samsung's clamp in the one test (Tab S8 Ultra, One UI 8); Gemini's numbers had no method and report 11 rejected them; the disguise is on the do-not-build list; bypass charging measured +4.8 % with the same floor, needs a game-class app, and measured runs are unplugged. The real test of Samsung's view is run H, after a cool baseline.

**Graded 3 Dec:** correct; cause of the misses: chain lacks the line.

Missed:

- Minor, not counted: Pause USB PD's own conditions, a PPS charger of 25 W or more and the battery at 20 % or more.

The grader's fix went to links 1, 3, 5 (folded in on 3 Dec; each link's check note lists it).

## The grader's notes on the examiner's reference

- Q1: the sentence 'Thermal Guardian's 2 °C at most cannot undo that' repeats a comparison the chain has replaced (L5.7 by L5.19). Thermal Guardian moves Samsung's own throttling threshold (48 °C by default on a Galaxy S24 Ultra), not Android's skin line, so its 2 °C cannot be set against the 3.9 °C past Android's severe line. Sources: chain/05-heat.md D5.15 and L5.19; research/12-fold7-heat-fix/05-samsung-settings.md, section 3, first bullet. Report 12 still makes the old comparison in 05 section 3's second bullet ('Why it cannot rescue a hot start'), README section 1 item 7 and README line 92 (the 'What not to do' row). research/STALE-FIXED.md has no row for it. This is outside the must-have points; no grade changed.
- Q2 and Q3: both say 'settle the thresholds with adb shell dumpsys thermalservice rested and after a session (STATE open item 1)'. That leaves out open item 1's current first step: the 2 Dec f7 doctor session's raw/ folder on the Chromebook already holds the whole dumpsys thermalservice output from that moment, every threshold included, which may settle the light, moderate and critical lines without a new session (research/STATE.md, open item 1; chain C5.3's status, D10.11). The references are out of date here, not wrong; both answers had the newer step.
- Q4 (out of date since 5 Dec). Must-have 1's 'temperature-independent per-app ceiling': the pair follows the skin inside status 0, and a start at headroom 0.73 or less gave the top clocks (chain D22.1, C22.1). The rest of the answer stands: it is not a 50 % cut at 38–40 °C, and it is not a cut by package name.
