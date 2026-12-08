# Grading key: Android and the phone's firmware as a platform (`android`)

**For graders only.** An answerer must not read this file. The must-have points are the examiner's of 3 December 2026; where the grader found the examiner wrong or out of date, the note is in the section of the grader's notes and wins over the point it names; points that newer evidence overturned are marked in the last section, "Marked 5 December 2026", which wins too. Check every point again at its sources before you grade: newer evidence wins (CLAUDE.md).

Questions: [questions.md](../questions.md), section 9. What the examiner read: research/13-fold7-firmware-and-android/README.md and 06-open-questions-answered.md.

**Score on 3 December 2026:** 0 correct, 3 partly, 0 wrong, 1 reference wrong of 4 (Q3's answer meets every must-have that still stands).

**Score on 5 December 2026:** first set 4 partly of 4; fresh set 1 partly of 1

**Score on 8 December 2026:** first set 1 correct, 3 partly of 4; fresh set 1 partly of 1

## Q1 (mechanism)

Banana Native's five-second lines on this Fold 7 read a CPU pair of 1,996 / 1,958 MHz at thermal status 0, although the two clusters top out at 3,532 and 4,473 MHz. Explain the mechanism behind that pair down to the kernel, show from the evidence why it is not a heat step, and say what follows for the start check, for reading the runner's throttle dot, and for what the owner can change without root.

**Must have:**

1. One number written by Samsung's framework to the cpufreq_limit node (cpufreq_max_limit) is mapped through limit,max_table to both clusters via freq_qos; the 1,958,400 kHz row gives 1,996.8 / 1,958.4 MHz, and -1 releases it. All six Fold 7 cap pairs are rows of the S25+ table [8E matched to F7]. It is a user-space vote, not kernel cooling devices; that this node is the writer on the Fold 7 is still inferred
2. Not a heat step: the same pair at status 0 / headroom 0.82 on this phone on 2 Dec [F7], at status 0 / 0.81 on a Galaxy S25+ on Android 17 [8E], and at status 4 / 1.05 on 1 Dec [F7]. It is about 57 % / 44 % of 3,532 / 4,473 MHz; heat shows as lower rows, and the ceiling can briefly read higher (2,227 / 2,246) *(Marked 5 Dec: see the last section.)*
3. The start check's and proof plan's CPU pass mark is 1,996 / 1,958, not the top clocks (the kit's heat check calls it 'not heat'). The runner's dot is red below 65 % of the top clock, so it is red on a cool phone and must not be used as the go signal *(Marked 5 Dec: see the last section.)*
4. It is a second limit beside the GPU clock: 20-24 fps for Ocarina at a 1,996 MHz cap on the same chip [8E]; 75-94 ms of CPU a frame at 1.7-2.0 GHz caps on 1 Dec, inflated by compiles and swapping [F7]
5. No no-root lever moves it: the limit nodes need root; override-status only relabels the status; cmd game is a no-op for apps not classed as games; cmd power is for development only; the Tab S8 Ultra dead ends. Whether classing the app as a game changes it is open (run H, open item 8), to test from a cool start

**Sources:**

- /home/user/Compiler/research/12-fold7-heat-fix/evidence/W3-samsungs-heat-manager-and-what-adb-can-change.md, W3-2 and its source notes (cpufreq_limit lines 545-547, decoded limit,max_table rows, LIMIT_RELEASE -1); W3-1 (user-space vote, S25 cooling devices at 0)
- /home/user/Compiler/research/12-fold7-heat-fix/evidence/W12-firmware-and-driver-state-of-the-sm-f966u1.md, W12-3 (S25+ on Android 17 at status 0, headroom 0.81, 1996/1958; the pair is scaling_cur_freq/scaling_max_freq; status-4 line of 1 Dec)
- /home/user/Compiler/kit/manifests/oot-switch2.json, results, 2 Dec 2026 entry (1996 / 1958 at status 0, headroom 0.82; brief 2227 / 2246; 960-1785 once hot)
- /home/user/Compiler/research/12-fold7-heat-fix/01-log-analysis.md, section 5 (CPU caps a second limit, 75-94 ms, 20-24 fps at 1,996 MHz) and section 8 (57 % / 44 %, dot red below 65 %, the pair at status 4)
- /home/user/Compiler/research/12-fold7-heat-fix/02-start-cool-checklist.md, 'The start check' (do not go by the dot); /home/user/Compiler/research/12-fold7-heat-fix/08-proof-plan.md, section 1 rule 1 and section 2 'The app's CPU ceiling', run H
- /home/user/Compiler/kit/f7kit/heat.py, judge() clock-cap rule (Samsung's usual ceiling at status 0: not heat)
- /home/user/Compiler/research/12-fold7-heat-fix/evidence/W3-samsungs-heat-manager-and-what-adb-can-change.md, W3-5, W3-7, W3-8, W3-10, W3-12 (no no-root lever); /home/user/Compiler/research/12-fold7-heat-fix/05-samsung-settings.md, section 4 (is the runner a game)
- /home/user/Compiler/research/13-fold7-firmware-and-android/02-android-architecture.md, 2.2 'Samsung's CPU ceiling' (cpufreq_limit built as a module; attribution on the Fold 7 still inferred); /home/user/Compiler/research/STATE.md, 'The phone' (doctor's CPU policies; ceiling at status 0) and open item 8

**Graded 3 Dec:** partly; cause of the misses: chain lacks the line.

Missed:

- The kernel mechanism is missing. Samsung's framework writes one virtual frequency to cpufreq_limit's cpufreq_max_limit node. The device tree's limit,max_table maps it to both clusters through freq_qos: the 1,958,400 kHz row gives 1,996.8 / 1,958.4 MHz, and -1 (LIMIT_RELEASE) releases the cap. All six cap pairs in the 23:30 log are rows of the S25+ table. The answer names cpufreq_limit only as a likely module. It treats heat as 'a separate input', but the heat caps are lower rows of the same user-space vote: a Galaxy S25 at status 2 had every CPU and kgsl cooling device at 0.
- The F7 half of 'a second limit' is missing: on 1 Dec the host CPU work took 75-94 ms a frame at 1.7-2.0 GHz caps, a figure inflated by compiles and swapping. Only the Odin 3's 20-24 fps was used.
- Two no-root dead ends are missing: cmd power's fixed-performance mode (development only, and it gives way to thermal throttling) and the Performance SDK's limits, which Samsung may limit or reject.

The grader's fix went to link 5 (folded in on 3 Dec; each link's check note lists it).

**Graded 5 Dec (second sitting):** partly; cause of the misses: reasoning error.

Missed:

- Point 4: the CPU side as a second limit beside the GPU clock is absent: 75–94 ms of CPU work a frame at 1.7–2.0 GHz caps on 1 Dec, inflated by compiles and swapping [F7], and 20–24 fps at a 1,996 MHz cap on an AYN Odin 3 [8E]. The answer cites L5.25, which states it and names D5.36, but uses it only for the GPU's 1,200 MHz at status 0
- Points 2–3 as marked (the clock caps are not a step of the skin temperature): the throttle-dot section calls 'a GPU cap falling to 900–967 MHz at headroom 0.76–0.80' 'the earlier heat sign' (staged RD9, read as staged RL1 reads it). Those rows are Link's house in run E at status 0, with the game near its 30 cap; as the porch loaded every cap went to its top, and in the 89 status-2 rows that followed the GPU cap read 1,200 MHz in 73. The answer's own GRD5 and GRL3 say the caps follow load as well as heat, and it applies them to the CPU pair only (chain line wrong)

The grader's fixes are staged as EL20 in [chain-inbox/2026-12-05-exam/](../../../chain-inbox/2026-12-05-exam/README.md), not yet folded in.

**Graded 8 Dec (third sitting):** partly; cause of the misses: line exists but was not found.

Missed:

- Point 4: the CPU caps as a second limit on the frame: on 1 Dec, under caps of 1.7-2.0 GHz, the host's CPU work took 75-94 ms a frame, inflated by compiles and swapping [F7], and the runner's notes give 20-24 fps at a 1,996 MHz cap on an AYN Odin 3 [8E]; with the 4 Dec qualification that in the village view the 1,996 / 1,958 pair did not lower the frame (run A 12.2 fps with the busy threads on the prime pair at its 1,958 cap, run E 11.9 fps under the top caps; higher caps did not shorten the porch's frame). The answer instead says only that Samsung's caps are the one heat limit on Ocarina's frame rate (L5.62)
- Point 5: the one lever still open, whether classing Banana Native as a game (Game Booster+ > Game category settings) changes Samsung's caps: run H of O9.8, STATE open item 8, to test from a cool start. The answer lists the dead ends and Game Booster's optimisation mode but not this open test
- Point 1 (minor): -1 releases the cap, the row is set as both clusters' maximum through freq_qos, and a Galaxy S25 at status 2 read every CPU and kgsl cooling device at 0 (the evidence that the cap is not the kernel's cooling devices); the answer argues from the reference tree's 95-115 C CPU trips instead

The grader's fixes are staged in chain-inbox/2026-12-08-exam/ (not folded).

## Q2 (cross-discipline)

Software update offers this SM-F966U1 the newest One UI 9 / Android 17 build (17 Nov 2026, bootloader binary 14). Trace what installing it would change at each layer: the boot chain and rollback, the kernel and vendor side, Qualcomm's GPU driver and Vulkan, Banana Native's pipeline cache, GameNative's custom-driver loading for GTA V, and Android's memory policy. Then give the decision, what to record first, and what would have to be true to change it.

**Must have:**

1. One-way step: bootloader binary 5 (F966U1UES5AYJ3, One UI 8.0, Android 16 [F7]) to 14. Anti-rollback refuses a lower binary, and the boot chain stays locked (no unlock on any Fold 7), so there is no way back
2. Nothing below the apps changes in kind: still kernel 6.6 android15-8 with 4 KB pages (6.6.127), the vendor side frozen at Android 15 (202404), so no ntsync and the same CPU ceiling (S25+ on Android 17 at 1,996 / 1,958). Android 17 adds a memory limiter that on the r1 base needs a vendor file and judges each process alone (8,192 + 4,096 MiB example); whether Samsung ships it is unknown *(Marked 5 Dec: see the last section.)*
3. Driver 512.800.39 to 512.800.64 (newer compiler) is still Vulkan 1.3.284, with no new GPU features, limits, formats or clock control. The six new presentation extensions come from Android 17's loader, not the driver; the GPU gives no reason to update
4. A new driver empties Banana Native's pipeline cache (prewarm list kept), so a compile storm follows like 1 Dec's memory close and 2 Dec's 45 % CPU. Every earlier number must be repeated, and no cool baseline exists yet
5. GameNative's custom-driver path: the linker-bypass SIGILL depends on the Android base, not the API level. CP2A is not shown to crash but is unverified; 1.4.1 lacks #2520 (prerelease only) and liblinkernsbypass PR #6 is unmerged. Wait for a release shown working with custom drivers on an Adreno Android 17 phone
6. Hold until a cool-start baseline exists. First record the phone and its driver (test 1, a capability report; FauxVkTest is public, the owner's call), then update as a separate before-and-after step and re-measure

**Sources:**

- /home/user/Compiler/research/STATE.md, 'The phone' (do not update; doctor reading of 2 Dec; wait for a GameNative release with #2520)
- /home/user/Compiler/research/13-fold7-firmware-and-android/01-firmware.md, 1.4 (anti-rollback, verified boot, locked flags), 1.5 (no unlock), 1.7 (every SM-F966U1 build and its binary)
- /home/user/Compiler/research/13-fold7-firmware-and-android/02-android-architecture.md, 2.2 (kernel table, 4 KB pages) and 2.3 (vendor frozen at Android 15, 202404); /home/user/Compiler/research/13-wine-proton/02-open-questions-answered.md, 3 (no /dev/ntsync)
- /home/user/Compiler/research/12-fold7-heat-fix/evidence/W12-firmware-and-driver-state-of-the-sm-f966u1.md, W12-3 (S25+ on Android 17 keeps 1996/1958 at status 0)
- /home/user/Compiler/research/adreno-830/README.md, section 7 (loader's six extensions, firmware-to-driver table, '38 % faster' not driver evidence, Android 17 risks incl. present timing needing VSync)
- /home/user/Compiler/research/12-fold7-heat-fix/05-samsung-settings.md, section 8 (no heat benefit, no new clock control, empties the cache, wait before judging heat); /home/user/Compiler/research/13-fold7-firmware-and-android/03-how-it-is-programmed.md (caches keyed by UUID and driver version)
- /home/user/Compiler/kit/manifests/oot-switch2.json, results 1 Dec (22:23 closed for memory) and 2 Dec (prewarm 45 % of CPU)
- /home/user/Compiler/research/fps/06-memory-and-platform-stability.md, section 2 (memory limiter, both designs) and sections 6.1-6.3 (one-way update, driver after update, SIGILL depends on the base)
- /home/user/Compiler/research/13-wine-proton/02-open-questions-answered.md, 4 (#2520 unverified on Adreno with Android 17, liblinkernsbypass PR #6 unmerged, keep 'do not update')
- /home/user/Compiler/research/adreno-830/README.md, section 9.1 test 1 and test 10 (record the phone and driver; FauxVkTest before any update)

**Graded 3 Dec:** partly; cause of the misses: line exists but was not found.

Missed:

- Samsung's CPU ceiling for the app stays the same after the update: an S25+ on Android 17 reads 1,996 / 1,958 at status 0. The answer said the chain does not say whether One UI 9 changes the ceiling.
- The update brings no new GPU clock control: One UI 9's driver still lacks VK_QCOM_queue_perf_hint.
- The compile storm after the cache empties is the kind that closed the 22:23 session for memory (MemAvailable 1,554 MiB). Only 2 Dec's 45 % was linked.
- When the update does come, it should be its own before-and-after step, with two days to two weeks of waiting before judging heat.

The grader's fix went to links 5, 10, 11 (folded in on 3 Dec; each link's check note lists it).

**Graded 5 Dec (second sitting):** partly; cause of the misses: chain line wrong.

Missed:

- Point 2 as marked: 'Samsung's CPU row for the app most likely stays too: a Galaxy S25+ on Android 17 reads 1,996 / 1,958 MHz at status 0 (D5.16, L10.3)'. One pair at one moment shows the table, not a ceiling the app keeps: on 4 Dec the caps sat at the top at status 2 while the game missed its 20 cap, and lower at status 0 near its 30 cap (GRD5, GRL3). Here the answer follows L10.3, which C10.1 repeats
- Point 4: of the compile storm's two precedents only 1 Dec's memory close is given; 2 Dec's prewarm thread taking 45 % of the CPU time at the title screen, one of the heat sources behind status 2 at 122 s, is missing. D5.41 and D18.32 hold it; L10.4, which the answer cites, names only D5.12, and C18.2 (cited) reaches D18.32 only through L18.12 (line exists but was not found)

The grader's fixes are staged as EL21, EL22 in [chain-inbox/2026-12-05-exam/](../../../chain-inbox/2026-12-05-exam/README.md), not yet folded in.

**Graded 8 Dec (third sitting):** partly; cause of the misses: line exists but was not found.

Missed:

- Point 3: One UI 9's driver reports 512.800.64 (0x80320040; compiler .56), on an SM-F966U and an SM-F966U1 [F7-other]. The answer says the version number is not read
- Point 2: an update keeps the android15-6.6 kernel (6.6.127), so still no working ntsync driver: GameNative keeps userspace ntsync. The answer gives the kernel branch, pages and vendor API but not what follows for ntsync

The grader's fixes are staged in chain-inbox/2026-12-08-exam/ (not folded).

## Q3 (next build or test)

STATE's open item 1 is 'read the phone once, cool'. Lay out the cheapest correct order of reads. Give the arithmetic that turns the phone's thermal thresholds into the kit's and the F7 patches' headroom settings, and the value each read is expected to show and why. Say which outcomes would change the heat-fix settings, the Qualcomm driver-package lead or the profiling plan, and which rules keep the readings usable and publishable.

**Must have:**

1. Start with what is already on the Chromebook: the 2 Dec doctor session's raw dumpsys thermalservice (every threshold; SEVERE 45.0 °C read), doctor.json (kernel, page size) and package list. No new phone time; then a rested heat check and the roughly 10-minute adb session of report 13's 06
2. The arithmetic: headroom = (T - (45 - 30)) / 30 with this phone's SEVERE 45.0 °C [F7], so 0.70 = 36 °C and 0.80 = 39 °C. The S25 Ultra's light 40 / moderate 42 = 0.83 / 0.90 [8E] is the expectation
3. What changes: if the thresholds match, patch 0001's 0.80 step and DM_VK_THERMAL_CAP=2 / HEADROOM=0.80 sit just under light. If they are lower, move them under this phone's light line and make the proof plan's 0.90 line its moderate line. The rested values tune 0.70 and the 35 °C battery mark
4. Expected adb values: ro.boot.rp 5; 6.6.57-android15-8 4k / PAGE_SIZE 4096; Enforcing; vendor 202404; a Features line without lrcpc3, sve, sme or mte; /proc/swaps zram of about 20 GiB, with backing_dev settling storage write-back; vkjson 1.3.284 / 0x80320027 *(Marked 5 Dec: see the last section.)*
5. Driver packages and profiling: Samsung's package is expected to be a placeholder. Qualcomm's pre-release one matters only if its APK holds .so files, which opens item 10's cool-start A/B (manifest meta-data plus the opt-in setting); else drop it, and never commit the APK. No gpu.counters is expected on Samsung, and gpuclk is unreadable over adb, so clocks come from the app's own lines and gpu_work_period
6. Hygiene: only the listed properties (no full getprop or serials), unplugged over wireless debugging, keep denied / no-such-file lines as answers, and record the driver (a capability report; FauxVkTest is public, the owner's call) before any update

**Sources:**

- /home/user/Compiler/research/STATE.md, open item 1 and 'The phone' (SEVERE 45.0 °C, skin 37.8 °C, gpuclk unreadable over adb)
- /home/user/Compiler/kit/f7kit/doctor.py, module docstring and PROBES (raw outputs kept; thermal, kernel, page_size, packages)
- /home/user/Compiler/research/12-fold7-heat-fix/08-proof-plan.md, section 2 (thresholds, rested values) and section 3 (headroom pass line 0.90)
- /home/user/Compiler/research/12-fold7-heat-fix/01-log-analysis.md, section 7 (headroom in degrees, 30-degree scale); /home/user/Compiler/kit/f7kit/heat.py and heatlog.py (START_OK_HEADROOM 0.70, battery 35 °C, the 36 °C target)
- /home/user/Compiler/research/12-fold7-heat-fix/evidence/W3-samsungs-heat-manager-and-what-adb-can-change.md, W3-3 (S25 Ultra 40/42/45/47); W11-12 in W11-hidden-heat-sources-and-cooling-down.md (35 °C is a lab convention)
- /home/user/Compiler/kit/gamenative/patches/0001-Power-control-pace-adaptive-caps-on-refresh-divisors.patch, commit message (0.80 for 20 cycles); /home/user/Compiler/research/12-fold7-heat-fix/04-build-changes.md, section 4 'Tuning to expect' and section 5
- /home/user/Compiler/research/13-fold7-firmware-and-android/06-open-questions-answered.md, answers 2-4, 13, 16-18 and 'One adb session for the rest'; /home/user/Compiler/research/13-fold7-firmware-and-android/05-reference-commands-glossary.md (expected values)
- /home/user/Compiler/research/13-fold7-firmware-and-android/04-coding-for-it.md, 4.2 (CPU flags, NDK r29, getauxval) and 4.8 (pre-release driver steps); /home/user/Compiler/README.md, corrections log row 'Features line confirms no MTE'
- /home/user/Compiler/research/adreno-830/README.md, section 5.2 (Graphics Driver Preferences: Default and System only), section 6.3 (Perfetto, --gpuwork, AGI perfcounter), section 9.1 tests 1-5

**Graded 3 Dec:** reference wrong; cause of the misses: reference wrong.

Missed:

- The expected vkjson values, apiVersion 1.3.284 and driverVersion 0x80320027, are not stated: the answer gives only 'about 164 extensions'. A minor gap; every must-have that still stands is met.

The grader's fix went to links 5, 9, 11 (folded in on 3 Dec; each link's check note lists it).

**Graded 5 Dec (second sitting):** partly; cause of the misses: chain lacks the line.

Missed:

- Point 6, hygiene: lines that print 'Permission denied' or 'No such file' are answers too and are kept (firmware 06, 'One adb session for the rest'). The answer says only 'keep only the named lines', which would drop them. Every other point, as marked, is met

The grader's fixes are staged as EO10 in [chain-inbox/2026-12-05-exam/](../../../chain-inbox/2026-12-05-exam/README.md), not yet folded in.

**Graded 8 Dec (third sitting):** correct; cause of the misses: none.

## Q4 (trap)

Before the first save load in the F7 Banana Native build, the owner asks: should I switch Samsung's RAM Plus off, so the game stops being swapped to storage, the 1 December memory closes stop and the phone runs cooler? What is RAM Plus on this phone, and what does the evidence actually support?

**Must have:**

1. RAM Plus is zram: 20,480 MiB of zram swap on this phone [F7]. Neither 'storage swap' (report 06, Samsung's page) nor 'never touches storage' (report 07) is established: the same chip's kernel has ZRAM_WRITEBACK=y [8E], and /proc/swaps and zram0/backing_dev are unread on the phone
2. Switching it off does not remove compression: on an S25 Ultra the setting only moves the zram target, with a 3 GB floor even when off [8E/report, weakly sourced]. Less swap brings memory kills sooner [doc]
3. The 1 Dec closes came from the start state plus an empty-cache compile storm (6.2-8.5 GB already in swap at the start; 22:23 closed at MemAvailable 1,554 MiB with 7,418 of 20,480 MiB zram in use) [F7], not from RAM Plus. No test shows RAM Plus affecting heat or frame rate
4. zram's real cost is swapping under pressure (Pixel 7: 2.6x reclaim CPU, +12-20 % energy [other]; about 7.8 GB into zram in about 2 minutes on 1 Dec), so the lever is a clean start, not the setting
5. Leave it at default; restart and open nothing; start with 8,000 MiB or more available and under 4,000 MiB in swap; record /proc/swaps. A/B default against off only after cool starts work, one change per run, reading swap, kills and headroom slope *(Marked 5 Dec: see the last section.)*

**Sources:**

- /home/user/Compiler/research/13-fold7-firmware-and-android/06-open-questions-answered.md, answer 18; /home/user/Compiler/research/13-fold7-firmware-and-android/02-android-architecture.md, 2.2 'RAM Plus'; 07-verification-ledger.md, arch-27
- /home/user/Compiler/research/12-fold7-heat-fix/evidence/W11-hidden-heat-sources-and-cooling-down.md, W11-10 (setting moves the zram target, 3 GB floor, less swap means earlier kills, A/B after cool starts) and W11-6 (zram CPU and energy cost, 7,818 MiB in about 2 min)
- /home/user/Compiler/kit/manifests/oot-switch2.json, results 1 Dec (08:05: 8.5 GB of about 20 GB in use at start; 22:23: zram 7,418 of 20,480 MiB, MemAvailable 1,554 MiB, closed for memory) and 2 Dec (8,036 MiB in swap at start)
- /home/user/Compiler/research/fps/06-memory-and-platform-stability.md, section 1 (the owner's phone; the two notes disagree, neither measured)
- /home/user/Compiler/research/12-fold7-heat-fix/05-samsung-settings.md, section 7 (RAM Plus: leave at default, restart instead); /home/user/Compiler/research/11-claude-fact-check-of-gemini-f7rk-unified.md, D28c
- /home/user/Compiler/kit/f7kit/heat.py, MEM_OK_MIB 8000 and SWAP_BUSY_MIB 4000 (start rules)
- /home/user/Compiler/README.md, corrections log rows on report 06 (storage swap) and report 07 (never touches storage); /home/user/Compiler/research/STALE-FIXED.md, 'Reports 06 and 07 (RAM Plus)'
- /home/user/Compiler/research/09-gemini-fact-check-of-report-08.md, 'Enforce Host OS Tuning' (RAM Plus Off or 2 GB); /home/user/Compiler/banana/README.md, 'Before the first save load in F7' (consider RAM Plus off)

**Trap:** Tempting answer: 'Yes, turn RAM Plus off (or set it to 2 GB): it is storage swap that slows the game and heats the phone.' That draws on Samsung's own page and report 06, Gemini 09's 'Enforce Host OS Tuning' and the F7 build's note to 'consider RAM Plus off' before the first save load. The mirror-image stale answer is report 07's 'it is compressed RAM and never touches storage, so it is harmless either way'. Both are wrong now: - report 13 (06 answer 18) and report 12's W11-10 show it is zram, 20,480 MiB on this phone [F7]; - write-back to storage is possible on the same chip's kernel [8E] and unread on this phone; - switching it off only moves the zram target (3 GB floor on an S25 Ultra) and leaves less swap, which brings kills sooner [doc]; - nothing shows a heat or frame-rate gain; - the 1 Dec closes came from starting with 6-8.5 GB already in swap plus an empty-cache compile storm. A restart, the 8,000 MiB available / under 4,000 MiB swap start rule and a separate warm-up deal with that, and RAM Plus stays at default until an A/B after cool starts.

**Graded 3 Dec:** partly; cause of the misses: chain lacks the line.

Missed:

- Switching RAM Plus off does not end compression: on an S25 Ultra the setting only moves the zram target, with a 3 GB floor even when off [8E/report, weakly sourced]. Android's guide says less swap brings memory kills sooner [doc]. The answer reached 'kills likelier' only as its own inference.
- Both 1 Dec memory ends are missing. Besides 22:23, the 08:05 session was killed in the background, most likely for memory. The answer said 'the data hold one' and read O18.4 as contradicting D5.12.
- zram's real cost under pressure is missing: on a Pixel 7 [other], memory-reclaim CPU time rose 2.6 times and whole-phone energy 12-20 % (about 0.4-0.75 W).
- The answer does not say to leave RAM Plus at its default, or to A/B default against off only after cool starts work, one change per run, reading swap volume, memory kills and the headroom slope. It lets the owner try the switch now and reads only /proc/swaps and exit-info.

The grader's fix went to links 5, 7, 10, 18 (folded in on 3 Dec; each link's check note lists it).

**Graded 5 Dec (second sitting):** partly; cause of the misses: chain line wrong.

Missed:

- Point 3: the start state as a cause of the 1 Dec closes: the sessions began with 6.2–8.5 GB already in swap. D10.15, L10.13 and D5.55, all cited by the answer, hold it; the answer names the empty-cache storm and the background kills only (reasoning error)
- Point 5 as marked: 'A restart left 4,706 MiB in swap on 4 Dec, so it does not empty the swap as C5.12 says [staged RD7]'. zram is compressed RAM and is emptied by every reboot, so the 4,706 MiB at the heat check minutes after the restart is swap filled again after boot, or the restart was not as recorded; what holds is only that a restart is not shown to bring the swap under 4,000 MiB. Staged RL7, which the answer cites, says what the answer says

The grader's fixes are staged as EL23 in [chain-inbox/2026-12-05-exam/](../../../chain-inbox/2026-12-05-exam/README.md), not yet folded in.

**Graded 8 Dec (third sitting):** partly; cause of the misses: reasoning error.

Missed:

- Point 3: the start state as a cause of the 1 Dec closes: the sessions began with 6.2-8.5 GB already in swap (8.5 GB in one session of 1 Dec, 6.2 GB at an F7 run's start, 8,036 MiB on 2 Dec), and the 8.5 GB session also ended in the background, most likely for memory. The answer gives only the session Android closed for memory and the empty-cache storm, and with it the start rule's 'at most 4,000 MiB in swap' (kit/f7kit/heat.py SWAP_BUSY_MIB) is not named; it names only MemAvailable 8,000 MiB

## Q5 (cross-discipline)

Report 13-measurement-gaps proposes an early A/B of `DM_VK_AFF_ALL=63` in Banana Native F7 (every thread on CPUs 0–5, off the two prime cores) as the second-largest CPU heat lever: about 0.4 W per fully busy thread, up to 0.8 W outdoors, for a speed cost of about 6 % per clock, read as the difference in `f7 bench`'s mean `power_w` over minutes 2–3. The 4 December logs now show where the work ran. In Ocarina's dense village view (about 3,100 draws a frame, about 12 fps; the encoder thread on a core about 60 ms and the replay thread about 42 ms a frame, each waiting under 1 ms for a core), every five-second pace line gives each CPU cluster's clock now and its cap. Run A, bare at thermal status 3 (caps mostly 1,996 / 1,958 or 1,785 / 1,689 MHz): the prime pair read 1,958 MHz, its cap, in 111 of 194 lines, and the six performance cores 1,152 MHz in 155. Run E, cooled (caps at the top, 3,532 / 4,473 MHz, in 144 of 192 lines): in those 144 the prime pair read 1,017 MHz in 86, and the performance cores 2,745 MHz in 63 and 3,532 MHz in 27. Explain where the busy threads ran in each state and why; which parts Android and One UI decide (placement, the clock below a cap, the caps) and which the app can set without root (its affinity switches, the ADPF session it opened, thread priority); and what an unrooted adb shell can read to confirm it. Then say in which thermal state the proposed A/B can show anything, what it would measure there, how it must be read on this phone, and what you expect.

**Must have:**

1. **The busy threads changed cluster with the caps.** Under run A's status-3 caps they ran on the prime pair, which sat at its cap (1,958 MHz in 111 of 194 village lines) while the performance cluster idled near 1,152 MHz (155 of 194) [F7; placement inferred]. Under run E's top caps they ran mostly on CPUs 0–5 at 2,745–3,532 MHz (90 of 144) while the prime pair idled at 1,017 MHz (86 of 144) [F7; placement inferred]. The pace pair is clock now / cap, read once per five seconds, so this is a sampled picture, not a trace [doc]. The prime cores are CPUs 6–7 (mask 192) and the performance cores CPUs 0–5 (mask 63) [doc].

2. **A cap is only a ceiling: placement and the clock below it are the kernel's.** The scheduler places each thread and the cpufreq governor picks a clock under the cap from the load it sees [doc]. With both clusters capped near 2 GHz (within about ±9 % of each other) the prime cores were the faster place; with the caps at the top a performance core at 2.7–3.5 GHz had room for the encoder, and the prime pair was left idle [inferred]. The threads waited a median 0.2 ms a frame for a core in run E (0.0 in run A), so this was not contention [F7]. The caps themselves moved with the app's load as well as with heat: at status 2 and missing its target the app had every cap at the top (GRD5, GRL3) [report].

3. **What the app can set, and what it cannot.** An app may set the affinity of its own threads (`sched_setaffinity`); the adb shell cannot pin another app's threads [doc]. Banana Native F7 has `DM_VK_AFF_ALL=<mask>` (every thread of the process) and `DM_VK_AFF_REPLAY=<mask>` (the replay worker only), both live in Extra environment, and no switch for the encoder alone; the replay and the encoder already run at nice −8 [doc]. Whether One UI keeps the mask is untested; the log should print "DM_VK_AFF_ALL=0x3f: N threads" [doc]. The runner's ADPF session holds 1 thread (target 16.67 ms, then 33.33 and 50.00 ms); the phone reports "graphics pipeline 0, auto CPU 0, auto GPU 0", and power-efficiency mode supported but unused [F7; doc]. A hint session acts on its own threads, so it neither places the encoder nor shows where it ran [doc; inferred].

4. **Reads that confirm it without root.** Per-thread `/proc/<pid>/task/*/stat` fields 14, 15 and 39 (user time, system time, the CPU last run on; field 39 is a snapshot, so sample it often); each policy's `scaling_max_freq` and `stats/time_in_state`; `dumpsys performance_hint` during play; and one Perfetto trace with `sched/sched_switch`, `power/cpu_frequency`, `power/cpu_frequency_limits` and `power/gpu_frequency`. All are readable by the shell on Android 16 by the source, and all are untested on the Fold 7 [doc].

5. **Where the A/B can show anything.** In run E's state (status 0, caps at the top) the busy threads already ran on CPUs 0–5, so `=63` has little to move: expect no difference beyond the gauge's noise [inferred]. Only in run A's state (status 3, both clusters near 2 GHz) were they on the prime pair. There Samsung's controller holds SKIN at the severe line (headroom 0.98 or more in 309 of 331 lines), so the phone's power is held near the about 6 W it can shed: watts saved by `=63` would be spent by raised caps, and the result shows as fps or caps at equal power, not as watts [inferred from F7]. A bare phone passes from the first state to the second within about 3 minutes of play (run A: status 3 at 01:47:08, 2 min 55 s after the save loaded), so a 3-minute arm straddles both [F7].

6. **How to read it on this phone, and what to expect.** `f7 bench`'s `power_w` stays empty on this Fold 7 because `current_now` is denied over adb; watts must come from `dumpsys battery` (`current now`) or the charge counter; differences under about 0.2 W are gauge noise; order the arms A, B, B, A [F7; doc]. The speed cost may be far above "6 % per clock": the encoder took 58.1 ms a frame on the prime pair at about 1,958 MHz (run A) and 61.0 ms on CPUs 0–5 at about 2,745 MHz (run E), so on this work a prime core did about 1.5 times as much per MHz [inferred, coarse: sampled clocks, two runs]. Under status-3 caps `=63` would then slow the encoder by tens of percent, not 6 % [inferred]. The one same-chip comparison: an AYN Odin 3 ran 52.1 against 51.5 fps and 9 °C hotter with one worker moved onto the prime cores (DOOM 2016, GameNative) [8E].

**Sources:**

- Point 1: `research/12-fold7-heat-fix/logs/2026-12-04-013335-fold7-oot-run-a.log` and `research/12-fold7-heat-fix/logs/2026-12-04-030731-fold7-oot-run-e-cooler.log`, the pace lines with 2,500 or more draws (`CPU MHz now/cap now/cap`; for example run E line 12958); `research/12-fold7-heat-fix/01-log-analysis.md` line 24 (each CPU pair is clock now / cap); `research/12-fold7-heat-fix/evidence/L4-where-the-runner-uses-the-cpu-and-the-cool-profile.md`, L4-10 (CPUs 6–7 = 192, CPUs 0–5 = 63).
- Point 2: `research/13-measurement-gaps/notes/gap-cpu-heat-budget.md` lines 16 and 144 (a current clock alone cannot tell a clamp from an idle governor, or a prime core from a performance core); `banana/research/2026-12-02-build3/dossiers.json`, claim C9 and its checks (core waits 0.3–1.3 ms; the clusters within ±9 %; "on a cool phone the prime cores' 4.47 GHz would matter"); run E log line 12959 (waited for a core 1.4 and 2.9 ms in that window) and the village medians of both logs; `chain-inbox/2026-12-04-grading/README.md`, GRD5, GRL3 and GRO1.
- Point 3: `research/13-measurement-gaps/notes/gap-cpu-heat-budget.md` line 60 (claim cpu-heat-33, `sched_setaffinity`) and line 153; `banana/withdrawn/0005-Banana-Native-F7-the-GPU-clock-floor-follows-the-fra.patch` lines 166–167 (`DM_VK_AFF_ALL`, `DM_VK_AFF_REPLAY`); `banana/research/2026-12-02-build3/dossiers.json`, C9 checks (nice −8; `DM_VK_AFF_REPLAY` pins the replay thread only) and H9 and its check (session made with the graphics-pipeline flag although unsupported; power efficiency unused); L4-10 (One UI untested; the log line to check); run E log lines 171, 172, 178, 363, 429 and 10579; `research/12-fold7-heat-fix/evidence/W4-android-thermal-and-performance-apis.md`, W4-7.
- Point 4: `research/13-measurement-gaps/notes/gap-cpu-heat-budget.md` lines 14, 58 (claim cpu-heat-31: fields 14, 15, 39), 144, 147 and 152; `research/13-measurement-gaps/README.md` line 75; `chain-inbox/2026-12-04-grading/README.md`, GRO1.
- Point 5: the village pace lines of both logs (as point 1); `chain-inbox/2026-12-04-fold7-runs/timeline.tsv`, run-a rows (save load 01:44:13, status 3 from 01:47:08; headroom 0.98 or more in 309 of the 331 status-3 rows); `chain-inbox/2026-12-04-grading/README.md`, GRL2 (about 6 W bare); `audit/2026-12-04-grading/03-platform-heat-measurement.md`, H1.
- Point 6: `kit/f7kit/bench.py` lines 60 and 322 (`current_now` × `voltage_now`; "power columns stay empty"); `chain-inbox/2026-12-04-fold7-runs/data.md`, RD6 (line 16); `research/13-measurement-gaps/notes/gap-cpu-heat-budget.md` lines 35 (claim cpu-heat-08: +5.7 % per MHz), 53 (claim cpu-heat-26: Odin 3, DOOM 2016), 196 (the proposal) and 256 (the differential test, 0.2 W noise, A B B A); the village medians of both logs (encoder on a core 58.1 and 61.0 ms).

The fresh set's question, written on 5 December 2026 by a new examiner from the reports and the evidence ([questions-2.md](../questions-2.md)); check every point at its sources.

**Graded 5 Dec (second sitting):** partly; cause of the misses: chain lacks the line.

Missed:

- Point 3, the app's own placement and priority: Banana Native F7 has two live switches, DM_VK_AFF_ALL (every thread of the process) and DM_VK_AFF_REPLAY (the replay worker only), and none for the encoder alone; the replay and encoder already run at nice −8 (the answer: priority 'matters only under contention'); the adb shell cannot pin another app's threads; whether One UI keeps the mask is untested, and the log should print 'DM_VK_AFF_ALL=0x3f: N threads'
- Point 3, the ADPF session as logged: 1 thread, target 16.67 ms, then 50.00 and 33.33 ms; the platform's 'graphics pipeline 0, auto CPU 0, auto GPU 0'; power efficiency supported but unused; a session acts on its own threads, so it neither places the encoder nor shows where it ran. The answer gives only 'GPU-time sessions work here'
- Point 4: each policy's stats/time_in_state (time at each clock) is not among the reads, and the per-thread stat fields 14, 15 and 39 are not named (the answer reads the last CPU through ps's PSR column, marked inferred)
- Point 6: differences under about 0.2 W are the gauge's noise, and the arms go in the order A, B, B, A; the answer pairs the arms, four runs each, but gives neither
- Point 6, the speed cost: the answer expects 'about 0–4 %' and 'a few percent at most', from report 13's 6 % per clock (and reads its 0.4 W as a figure at a high clock, though cpu-heat-08 gives it at the 2 GHz clamp). The village medians give the encoder 58.1 ms a frame on the prime pair at about 1,958 MHz (run A) against 61.0 ms on CPUs 0–5 at about 2,745 MHz (run E): a prime core did about 1.5 times the work a MHz, so =63 under status-3 caps would slow the encoder by tens of percent
- Point 6: the one same-chip comparison, an AYN Odin 3's 52.1 against 51.5 fps and 9 °C hotter with one worker thread moved onto the prime cores (DOOM 2016, GameNative) [8E]

The grader's fixes are staged as ED30, ED31, ED32, ED33, ED34, ED35 in [chain-inbox/2026-12-05-exam/](../../../chain-inbox/2026-12-05-exam/README.md), not yet folded in.

**Graded 8 Dec (third sitting):** partly; cause of the misses: line exists but was not found.

Missed:

- Point 3: no switch places the encoder alone; the replay and encoder already run at nice -8; the log should print 'DM_VK_AFF_ALL=0x3f: N threads'; whether One UI keeps the mask is untested (in 'unsure' only)
- Point 3: the ADPF session as logged: 1 thread, target 16.67 ms, then 50.00 and 33.33 ms with the cap; the platform's 'graphics pipeline 0, auto CPU 0, auto GPU 0'; power efficiency supported but unused; a session acts only on its own threads, so it neither places the encoder nor shows where it ran. The answer gives only the present thread's 50 ms period
- Point 5: in run A's state Samsung holds the skin at the severe line (headroom 0.98 or more on 93 % of the status-3 lines), so the bare phone's power is held near the about 6 W it can shed: watts =63 saves would be spent by raised caps, and the result shows as fps or caps at equal power, not as watts. The answer reaches 'the gauge cannot resolve it' and 'caps move with load, a confound', not this
- Point 5: a bare phone passes from the first state to the second within about 3 minutes of play (run A: status 3 2 min 55 s after the save loaded), so a 3-minute arm straddles both
- Point 6: the one same-chip comparison: an AYN Odin 3 ran 52.1 against 51.5 fps and about 9 C hotter with one DOOM 2016 worker thread moved onto the prime cores (proton-wine PR #121) [8E]

The grader's fixes are staged in chain-inbox/2026-12-08-exam/ (not folded).

## The grader's notes on the examiner's reference

- Q3 (out of date). Must-have 3 says to try DM_VK_THERMAL_CAP=2 with DM_VK_THERMAL_HEADROOM=0.80, and counts that 'suggested Banana governor switch' among the F7 patches' headroom settings. No F7 build has those switches. Report 12's own state table says 'Host part not taken' (research/12-fold7-heat-fix/04-build-changes.md, 'State on 2 December 2026, evening', row 4). banana/README.md agrees ('What this build adds', the patch 0014 row: 'The governor's host parts are not taken'). The switches exist only in research/12-fold7-heat-fix/banana-f7/0005-Banana-Native-F7-a-thermal-governor.patch and thermal-governor-design.md. The F7 Banana patches' real headroom settings are compiled in at 0.85: patch 0014's start notice (HeatStart.HEADROOM_WARM = 0.85f) and patch 0015's Automatic settings (VKAD_WARM_HEADROOM 0.85f, ending 0.05 lower); see chain D6.23 and C5.3. On the expected S25 Ultra table (light line at 0.83), both act after Samsung has started cutting. The reference leaves that outcome out; the answer gives it.
- Q4 (minor; the grade is unaffected). The reference states as [F7] that Android closed the 22:23 session for memory. The newer reading puts the kill after the app went to the background during a 35.7 s frame, with memory as the cause [inferred]: banana/research/2026-12-02-build3/README.md, item 21; the manifest's 3 Dec correction; chain D5.12.
- Graded 5 Dec: Q1 point 1, 'All six Fold 7 cap pairs are rows of the S25+ table': out of date in its count. The chain counts seven (D5.49, D10.51), and the 3–4 Dec runs logged 17 distinct CPU cap pairs (chain-inbox/2026-12-04-fold7-runs/timeline.tsv), each a row of the S25+'s 23-row limit,max_table, the top pair 3,532 / 4,473 included (the pa2q board device tree in Samsung's S25+ kernel source, line 762, decoded 5 Dec; research/12-fold7-heat-fix/evidence/W3-samsungs-heat-manager-and-what-adb-can-change.md line 35 decodes two rows). Read it as 'every logged pair'.
- Graded 5 Dec: Q1 point 3 as marked ('drop that pass mark'): the 3–4 Dec rows reject 1,996 / 1,958 as a fixed ceiling and as a sign of a warm or a rested skin, but not as a floor: CPU pairs below it came only at status 2–3 (run A, 118 rows at headroom 0.98–1.03; run E, one row at status 2, headroom 0.93; none at status 0, the warm-up included; chain-inbox/2026-12-04-fold7-runs/timeline.tsv). The answer's 'keep the CPU rule only as a floor, and gate on the whole check' was not counted as a miss; the 4 Dec grading's fix (audit/2026-12-04-grading/03-platform-heat-measurement.md, fix list item 1) goes further than these rows require.
- Graded 5 Dec: Q1 point 4 ('a second limit beside the GPU clock'): stands, but 4 Dec qualifies it. In the village view the CPU-side recording sets the frame (staged GRD4, GRL4), yet the 1,996 / 1,958 pair did not lower it: run A ran 12.4 fps over its 111 village lines under that pair (encoder median 57.4 ms), run E 11.9 fps over its 144 lines under the top caps (61.0 ms), as the busy threads moved to the prime pair under the low caps (both 4 Dec logs, pace and pace-cost lines with 2,500 or more draws, counted 5 Dec). The 1 Dec 75–94 ms and the Odin 3's 20–24 fps stand as data.
- Graded 5 Dec: The 5 Dec marks on Q1 points 2–3 and Q2 point 2 give the porch at status 2 as headroom 0.77–0.94: run E's 89 status-2 rows, all on the porch, read 0.83–0.94 (median 0.89). The 0.77 is the porch's first row, still at status 0, where every cap already stood at the top (chain-inbox/2026-12-04-fold7-runs/timeline.tsv, run-e rows): the marks' conclusion holds, and that row supports it.
- Graded 5 Dec: Q5 point 5 ('In run E's state (status 0, caps at the top)'): run E's 144 top-cap village lines were at status 0 in 66, 1 in 19 and 2 in 59 (the run E log's pace lines with 2,500 or more draws, counted 5 Dec), so the state that decides is the cap level, not status 0; the answer's 'the cap state, not the status number' reads it better. No miss counted.
- Graded 5 Dec: Q5 point 6 ('differences under about 0.2 W are gauge noise', labelled [F7; doc]): the 0.2 W is report 13's own figure (research/13-measurement-gaps/notes/gap-cpu-heat-budget.md line 256); the guidance it cites (research/fps/notes/gap-power-budget.md line 65, power-budget-41) gives no figure, only that resolution depends on the gauge and that a one-minute window averages the noise: [inferred], not [doc].
- Graded 8 Dec: Q5 point 6 ('f7 bench's power_w stays empty on this Fold 7 because current_now is denied over adb'): out of date. kit/f7kit/bench.py lines 183-186 now fall back to dumpsys battery's current (uA) and voltage (mV) when sysfs is refused (the 'power columns stay empty' warning at line 387 fires only when neither reads); chain D5.258. The answer's 'f7 bench uses dumpsys battery' is right; graded against the code as it is now.
- Graded 8 Dec: Q1 point 1 ('All six Fold 7 cap pairs are rows of the S25+ table'): out of date. The Fold 7's own 23-row limit,max_table is now read (SM-F966U kernel source, from a mirror: chain D10.123, q7q_usa_singlew_w00_r08.dts lines 875-886), and every one of the 17 CPU pairs in the 976 five-second windows of 3-4 Dec is a row of it (chain D5.190). That the Fold 7's driver has the user-space input is read too (cpufreq_limit.c, chain D5.188); who writes it stays open (O9.21).
- Graded 8 Dec: Q1 point 3 (the kit's heat check calls 1,996 / 1,958 'not heat'): out of date. kit/f7kit/heat.py judge(), lines 242-253: 'No pair is excused'; the caps are judged only with the game closed against 85 % of the top clock (chain D5.115, C5.14). Point 3's rule on the runner's dot stands (red at 1,996, 56.5 %, even at status 0: chain D5.270).
- Graded 8 Dec: Q3 point 4 and point 5: no longer expectations but readings. The 5 Dec adb session read ro.boot.rp 5, kernel 6.6.57-android15-8 4k, SELinux Enforcing, vendor and board API 202404 (logs/2026-12-05-*-getprop.txt, -kernel.txt; chain D10.172); both driver packages are shells (logs/2026-12-05-*-*-driver-package.txt; chain D11.106). The vkjson head (logs/2026-12-05-*-vkjson-head.txt) shows only the loader's apiVersion 4210688 (1.4.0), not the device's 1.3.284 / 0x80320027, so that expectation is still unread (O11.28).
- Graded 8 Dec: Q4 point 1 ('/proc/swaps and zram0/backing_dev are unread on the phone'): out of date. backing_dev reads /dev/block/loop50 and /proc/swaps is Permission denied (research/12-fold7-heat-fix/logs/2026-12-05-*-swap.txt); bd_stat read as mainline's layout gives about 8.4 GiB written to storage [inferred] (chain D10.174, L10.43).

## Marked 5 December 2026: what newer evidence overturns

Read this before grading. Each mark wins over the point it names, as the notes above do. The evidence: the Fold 7 runs of 3 and 4 December (`research/12-fold7-heat-fix/logs/`, staged in [chain-inbox/2026-12-04-fold7-runs/](../../../chain-inbox/2026-12-04-fold7-runs/)), the grading of 4 December ([audit/2026-12-04-grading/](../../../audit/2026-12-04-grading/README.md), staged in [chain-inbox/2026-12-04-grading/](../../../chain-inbox/2026-12-04-grading/README.md)) and `python3 kit/f7.py chain verify`, which recomputes their figures from the logs, the probe and the patches. Staged lines are not in the chain's links yet: grade an answer against them all the same, and give a miss that only a staged line would have closed the cause "staged in chain-inbox, not folded".

- **Q1, points 2 and 3.** The clock caps are neither a fixed ceiling for the app nor a step of the skin temperature. In run E (4 Dec, with the cooler), on Link's porch at thermal status 2 (89 of its 107 five-second lines: headroom 0.83–0.94, median 0.89; its one line at 0.77 was at status 0, *corrected 5 Dec from 0.77–0.94, the whole porch's range*), every cap sat at its top (medians: GPU 1,200 MHz, CPU 3,532 / 4,473 MHz) while the game ran 11.9 fps against its 20 cap; in Link's house at status 0 (headroom 0.74–0.80) the caps were lower (medians: GPU 900, CPU 2,400 / 2,438; 1,996 / 1,958 at the lowest) while it ran 28.9 fps against its 30 cap; back on the porch at status 0 (headroom 0.68–0.73) they were at the top again [F7]. So the caps follow the app's load against its target as well as heat; who sets them is open [inferred]. What still stands: each pair is a row of Samsung's cpufreq_limit table, one vote for both clusters, written in user space, and thermal status alone does not set it. Sources: `research/12-fold7-heat-fix/logs/2026-12-04-030731-fold7-oot-run-e-cooler.log`; `chain-inbox/2026-12-04-fold7-runs/timeline.tsv` (the run-e rows, by clock time); staged RD31, RD32, GRD5 and GRL3; audit/2026-12-04-grading/03-platform-heat-measurement.md, P1; `chain verify` V1. The staged RL1, RL2 and RC4 (cuts from about 38 °C of skin) are wrong by the same rows. For point 3: the kit still applies 1,996 / 1,958 as "not heat" (`kit/f7kit/heat.py`, `kit/f7kit/heatlog.py` `SAMSUNG_APP_CEILING_MHZ`), and the grading of 4 Dec asks to drop that pass mark (03, its fix list, item 1). Point 3's rule about the runner's dot stands.
- **Q2, point 2 ("the same CPU ceiling").** The S25+ reading on Android 17 is one pair at one moment at status 0; it shows the table, not a fixed ceiling. The clock caps are neither a fixed ceiling for the app nor a step of the skin temperature. In run E (4 Dec, with the cooler), on Link's porch at thermal status 2 (89 of its 107 five-second lines: headroom 0.83–0.94, median 0.89; its one line at 0.77 was at status 0, *corrected 5 Dec from 0.77–0.94, the whole porch's range*), every cap sat at its top (medians: GPU 1,200 MHz, CPU 3,532 / 4,473 MHz) while the game ran 11.9 fps against its 20 cap; in Link's house at status 0 (headroom 0.74–0.80) the caps were lower (medians: GPU 900, CPU 2,400 / 2,438; 1,996 / 1,958 at the lowest) while it ran 28.9 fps against its 30 cap; back on the porch at status 0 (headroom 0.68–0.73) they were at the top again [F7]. So the caps follow the app's load against its target as well as heat; who sets them is open [inferred]. What still stands: each pair is a row of Samsung's cpufreq_limit table, one vote for both clusters, written in user space, and thermal status alone does not set it. Sources: `research/12-fold7-heat-fix/logs/2026-12-04-030731-fold7-oot-run-e-cooler.log`; `chain-inbox/2026-12-04-fold7-runs/timeline.tsv` (the run-e rows, by clock time); staged RD31, RD32, GRD5 and GRL3; audit/2026-12-04-grading/03-platform-heat-measurement.md, P1; `chain verify` V1. The staged RL1, RL2 and RC4 (cuts from about 38 °C of skin) are wrong by the same rows.
- **Q3, points 1–3 (the thresholds).** The Fold 7's own thresholds are read (the dump of 3 Dec): skin 40.0 °C light, 42.0 moderate, 45.0 severe, 47.0 critical (38.0 in the slot below light), headroom marks 0.8333, 0.90, 1.00 and 1.0667, so headroom is (skin − 15) / 30 [F7]. They match the S25 Ultra's light and moderate lines. GameNative F7's 0.80 (39 °C) sits below light, Banana Native F7's 0.85 (40.5 °C) between light and moderate. A point that says only the severe line is read is out of date. Sources: `research/12-fold7-heat-fix/logs/2026-12-03-thermalservice.txt`; staged RD1; `chain verify` V5.
- **Q3, point 4, and Q4, points 1 and 5 (swap).** Two readings of 3 and 4 Dec bear on memory. `/proc/meminfo` of 3 Dec shows SwapTotal 20,971,516 kB (20 GiB) and a zram0 line [F7] (`research/12-fold7-heat-fix/logs/2026-12-03-meminfo.txt`); staged RD5 records `/proc/swaps` as Permission denied over adb, which the committed file does not show. On 4 Dec, minutes after a restart, 4,706 MiB was in swap at the heat check [F7] (staged RD7). zram cannot keep its contents across a reboot, so the swap filled again after boot or the restart was not as recorded (audit/2026-12-04-grading/03-platform-heat-measurement.md, P3): a restart is not shown to bring the swap under 4,000 MiB.

## Marked 5 December 2026 on the second line of work (merged 6 Dec)

These notes were written on the other line of work before the merge and cite its links 45 (numbered 20 then), 21 and 22; where they and the marks above say the same, both stand.

- Q1 (out of date since 5 Dec). Must-haves 2 and 3: the pair is Samsung's step for a warm skin, not a fixed ceiling. At thermal status 0 the CPU had its top clocks, 3,532 / 4,473 MHz, at headroom 0.73 and under, and the pair came at 0.73–0.80 (chain D22.1, L22.1, C22.1). The kit's heat check no longer calls it 'not heat'. Must-haves 1 and 5 stand. Grade an answer that calls it a warm-skin step as correct.
- Q3 (answered 5 Dec). The thresholds are read: light 40 °C, moderate 42, severe 45, headroom = (skin − 15) / 30 (chain D45.1). The start check's 0.70 is 36 °C and too warm; the kit now starts at 0.55 (C45.1). Both driver packages are empty shells (D45.10, C45.4).
