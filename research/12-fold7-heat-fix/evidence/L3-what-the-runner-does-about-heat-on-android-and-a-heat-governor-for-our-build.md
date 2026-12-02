# Evidence L3: What the runner does about heat on Android, and a heat governor for our build

One research pass gathered these findings. **The skeptical second pass did not run for this file**, so treat each line as a lead and follow its sources.

| ID | Finding | Kind | Applies to | Re-check | What it means for the fix |
|---|---|---|---|---|---|
| L3-1 | For the game itself the Android app only shows heat. The overlay reads status, 10 s headroom, CPU caps and battery temperature, colours a dot and writes one log line when the colour changes. Nothing stops, warns at or delays a start: start() has only the GPU and RAM readiness check, and the first heat line appears after the game is running. | read in source | Fold 7 direct | — | Add a start notice before readinessHold in GameActivity.start(): status 2 or more, or headroom 0.85 or more; show readings, never block. Log the start readings at every start. |
| L3-2 | The iOS thermal cap is compiled on Android but never engages: dm_thermal_now is the weak default returning -1, and the session log prints "thermal -1" six times while the pace line reads thermal 4. If it did engage it would only turn a 60 cap into 30, so it could not help at the session's 30 cap. | measured | Fold 7 direct | — | Do not count on DM_THERMAL_CAP and do not port dm_thermal_now (it also changes untested frame-step probe gates). Put the heat cap into dm_fps_limit_step instead. |
| L3-3 | For this game the frame limit is held by the frame step in whole vsyncs: 60, 30 or 20 fps at full game speed. 45 and 40 run as 30. Below 20 the step does not hold the rate, so 15 would play slow (my inference). The limit changes live through nxhost_fps_limit_set (the in-game panel); the state page stays 30 for 20. | read in source | Fold 7 direct | — | Step the cap 30 to 20 only, never lower. Until the patch is built, pick 20 fps in the in-game panel before open areas. |
| L3-4 | A draft governor patch exists: 14 files, +498/-16. It applies with git am on our tree plus L2's PR #710 pick; without that pick only the vka_dev.c hunk fails. Its policy test (37 checks, ASan and UBSan), the extended gate test, t_fpslock and t_resolution pass here, and the changed native functions type-check against stand-ins. No Android build, no phone run. | measured | Fold 7 direct | — | Add it as patches/0004 after picking 024b2509. In pins.env add t_android_thermal to HOST_TESTS and DM_VK_THERMAL_CALM_S, DM_VK_TEST_THERMAL to CHECK_SWITCHES. Let CI build it. |
| L3-5 | Design: one sampler thread reads AThermal status each second and current headroom every 5 s. Four parts, each with a live switch and a shared 30 s calm time: GPU floor 0 from status 1; one background compile at a time from 2; prewarm and optimizer wait from 3; 20 fps from 3 or headroom 1.0, released only under 0.95. DM_VK_THERMAL=0 turns it off. | inferred | Fold 7 direct | — | Treat every threshold as a starting value. Tune on the phone with env lines in ctl.txt or developer rows in Settings > Advanced; no rebuild needed. |
| L3-6 | The pipeline prewarm has no heat rule. In the session one prewarm thread compiled 199 cache misses for 120.8 s at status 4 and took 52 of the process's 178 CPU-seconds in the first 85 s. Background compiles already pass one gate, limited by memory and map count, where a heat limit fits in a few lines. | measured | Fold 7 direct | — | Hold speculative compiles from severe in gate_enter; compiles a draw waits for go on. Until built, set DM_VK_PREWARM=0 for play sessions (L4). |
| L3-7 | Risk in part (d): forcing the floor to 0 at status 1 also switches off the span reports of Keep GPU clock up, the documented cure for this game sticking at 20 fps after a menu (1 run of 6, Odin 3, same GPU). With PR #710 the floor is already 0 by default on this phone, so (d) acts only if the player turned that setting on. | read in source | same chip (Snapdragon 8 Elite / Adreno 830) | — | Decide the default of DM_VK_THERMAL_FLOOR after one measured run; 3 is the safer default if Keep GPU clock up must keep working at light and moderate. |
| L3-8 | Not verified: the Android build. No NDK or Android SDK here, so the GameActivity.java hunk is uncompiled and vka_pso.c and vka_dev.c were checked only function by function. Outside the review export and so unchecked: dm/gfx/tests (t_thermal, t_fstep), dm/tools (switch table tests), res/strings.xml, the manifest, nxlaunch.c. | unverified | Fold 7 direct | — | Run the F7 workflow before trusting the patch. If the Java fails, split the start notice into its own patch and ship the host governor first. |
| L3-9 | Upstream has added no in-play Android thermal rule since v0.3.54: its diff to our tree adds no AThermal call or Android dm_thermal_now, and DM_THERMAL_CAP is still described as iOS only. It did change Prepare (pause at critical) and the floor default (PR #710). An open PR #703 mentions thermal-aware throttling relief; neither L5 nor I could read it. | read in source | Android general | — | Keep the governor as our own patch; no upstream pick replaces it. Read PR #703 before offering it upstream or rebasing onto a newer base. |
| L3-10 | Pausing stops nearly all of the app's work: guest threads and clock are suspended, graphics are drained and compile threads stop between pipelines. In the session a 4.1 s pause used 2.09 CPU-seconds, almost all one compile finishing. Nothing pauses for heat by itself, and the overlay takes no readings while paused. | measured | Fold 7 direct | — | Use the in-game Pause as the cool-down break. The governor keeps reading every 5 s while paused, so its parts end after a pause that really cooled the phone. |
| L3-11 | The other heat rules in the app only slow shader work. The in-play shader build runs one worker from severe and is never paused by heat; Prepare in v0.3.54 does the same by its docs (its source is not in the export). Upstream's own note says another phone reaches status 2 within two minutes of play, so status 2 is a normal play state. | read in source | other | — | Keep the prewarm running at status 2 by default (one at a time) and hold it only from 3. Do not run Prepare shortly before a measured session. |
| L3-12 | The governor can be proven without heating the phone: DM_VK_TEST_THERMAL makes it act on a chosen status while the pace line keeps the phone's real one. Each change writes one "[vk] thermal governor:" line, and the pace line gains a governor part that our kit's log reader still parses (checked on a real line). | measured | Fold 7 direct | — | First phone test: start cool, send env DM_VK_TEST_THERMAL=3 through ctl.txt, expect cap 30 to 20, floor 0 %, then game time 1.000 after 3,600 presents; send -1 and expect release after 30 s. |

## Sources and re-check notes

**L3-1**

- Banana Native F7 source: android/app/src/main/java/dev/nxnative/android/Overlay.java:183 "if (thermal >= PowerManager.THERMAL_STATUS_MODERATE // headroom >= 1.0f // cap < 0.65f) lv = 2;"
- Banana Native F7 source: android/app/src/main/java/dev/nxnative/android/GameActivity.java:792 "if (readinessHold(id)) return;"
- session log:123 "[overlay] throttle red: thermal status 4, headroom 1.16" (two lines after ">>> nnMain")

**L3-2**

- Banana Native F7 source: dm/gfx/nvn/hle_nvn.c:2043 "__attribute__((weak)) int dm_thermal_now(void) { return -1; }   // Default (Mac); overridden by iOS front_ios.m"
- Banana Native F7 source: dm/gfx/nvn/hle_nvn.c:2307 "int c = t <= 30 // thermal ? 30 : 60, l = dm_fps_limit_step();"
- session log:583 "brightness -1.00; thermal -1" (also 682, 731, 777, 865, 1415)

**L3-3**

- Banana Native F7 source: dm/host/hle_fpslock.c:737 "static int limit_step(int l) { return l >= 60 ? 60 : l >= 30 ? 30 : l >= 20 ? 20 : 0; }"
- Banana Native F7 source: dm/host/tests/t_fpslock.c:318 "// the stubs see 30; the host holds 3 vsyncs" and :319 "below 20: the limiter waits, the step keeps the cap"
- Banana Native F7 source: android/app/src/main/java/dev/nxnative/android/SidePanel.java:679 "Native.fpsLimitSet(v > 0 ? v : Prefs.paced(game()) ? 60 : 0);"

**L3-4**

- the research notes:2 "git am on the picked tree: exit 0"
- the research notes:6 "t_android_thermal (make, gcc 13 -fsanitize=address,undefined): exit 0 : t_android_thermal: ok"
- the research notes:56 "14 files changed, 498 insertions(+), 16 deletions(-)"

**L3-5**

- the research notes:41 (table "Part / Rule (defaults) / Ends / Where it acts")
- Banana Native F7 source: dm/gfx/vk_android/vka_perf.c:180 "dlsym(h, \"AThermal_getCurrentThermalStatus\")" (AThermal already used, for the pace line only)
- Banana Native F7 source: dm/gfx/nvn/hle_nvn.c:2275 "#define THERMAL_CALM_NS 30000000000ull"

**L3-6**

- session log:1229 "threads' CPU since the process started 178.09 s (143 threads); busiest: 'vk-prewarm' 51.98 s"
- Banana Native F7 source: dm/gfx/vk_android/vka_pso.c:941 "int held = !frame && !vkpg_spec_ok(atomic_load(&g_gate_maps), ..."
- the research notes:18 "one thread compiled 199 cache misses for 120.8 s" (recounted from the log)

**L3-7**

- Banana Native F7 source: dm/gfx/vk_android/vka_pace.h:82 "int p = set >= 0 ? set : (any_floor ? floor_on : floor_adpf) ? 100 : 0;"
- Banana Native F7 source: docs/reference/frame-rate.md:579 "so nothing raised the cap again (1 run of 6 held 734 MHz for good)"
- the research notes:9 "Keep GPU clock up, which also turns the floor back on"

**L3-8**

- the research notes (section 4.1 "Limits of those checks" and section 8)
- Banana Native F7 source: docs/reference/frame-rate.md:38 "make -C dm/gfx/tests GAME=01007EF00011E000 check_t_thermal thermal-tsan"
- Banana Native F7 source: android/app/src/main/java/dev/nxnative/android/Words.java:35 "return format(t != null ? t : english, args);"

**L3-9**

- Banana Native upstream: diff-ours-to-android.patch.gz (grep of +/- lines for thermal, AThermal, dm_thermal_now: only hle_nvn.c movie rule and nvn_fstep.h comments)
- Banana Native upstream: docs/env_switches.tsv:484 "holds the frame step at 30 fps while iOS reports a serious or critical thermal state"
- Banana Native upstream: docs/reference/packing.md:373 "At `CRITICAL` it pauses and resumes from the completed work after cooling to `MODERATE`."

**L3-10**

- session log:1236 "continued: threads' CPU since the last pause or resume 2.09 s in 4.1 s (143 threads); busiest: 'vk-prewarm' 1.77 s"
- Banana Native F7 source: dm/gfx/vk_android/vka_exec.c:980 "void mtl_drain(void) { vka_pso_pause(1); vka_pso_save(1); mtl_present_flush(); mtl_finish(); ..."
- Banana Native F7 source: android/app/src/main/java/dev/nxnative/android/GameActivity.java:402 "// nothing to show: no readings (thermal, battery, the host's counters) while suspended"

**L3-11**

- Banana Native F7 source: android/app/src/main/java/dev/nxnative/android/LayerGuard.java:137 "if (thermal >= THERMAL_SEVERE) return new Pace(null, HOT_NOTE());   // (a game in front or not, critical or not: one worker, never none)"
- Banana Native F7 source: docs/reference/packing.md:279 "heat never pauses a job now; from `SEVERE` a step starts with one worker"
- Banana Native F7 source: android/app/src/main/java/dev/nxnative/android/LayerGuard.java:118 "the phone reaches status 2 within 2 minutes of the game alone"

**L3-12**

- the research notes:252 (section 8, "How to prove it on the phone")
- Banana Native F7 source: dm/gfx/nvn/hle_nvn.c:2480 "[nvn] frame step: game time %.2f s in %.2f s (%.3f of real time)"
- kit/f7kit/heatlog.py:38 "_PACE = re.compile(r\"\\[vk\\] pace up to frame" (fields read by separate patterns)

## Open questions

- Does the patch compile for Android? The GameActivity.java hunk and the whole-file builds of vka_pso.c and vka_dev.c have not been through the NDK or SDK.
- What are the Fold 7's real status thresholds, how long does it sit at status 1 and 2 in normal play, and how long does it take to fall from status 3 to headroom 0.95 at 20 fps?
- Should DM_VK_THERMAL_FLOOR default to 3 instead of 1, so that Keep GPU clock up keeps working at light and moderate status?
- Do upstream's test_env_switches, test_advanced_settings and test_android_languages accept the nine new rows and the eight new strings? dm/tools and res/ are not in the review export.
- What is in upstream's open PR #703 (thermal-aware throttling relief on the preview branch)? It could not be read (403, 502, 429).
- Should the in-game panel say that 20 fps is held because of heat? Today it would show 30 checked with no note.
