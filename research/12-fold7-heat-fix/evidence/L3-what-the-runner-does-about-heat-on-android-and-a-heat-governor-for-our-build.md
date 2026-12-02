# Evidence L3: What the runner does about heat on Android, and a heat governor for our build

One research pass gathered these findings and a second, skeptical pass tried to refute each one against its sources. Where the second pass corrected a finding, the corrected wording is shown and the first wording is dropped.

| ID | Finding | Kind | Applies to | Re-check | What it means for the fix |
|---|---|---|---|---|---|
| L3-1 | For the game itself the Android app only shows heat. The overlay reads status, 10 s headroom, CPU caps and battery temperature, colours a dot and writes one log line when the colour changes. Nothing stops, warns at or delays a start: start() has only the GPU and RAM readiness check, and the first heat line appears after the game is running. | read in source | Fold 7 direct | confirmed | Add a start notice before readinessHold in GameActivity.start(): status 2 or more, or headroom 0.85 or more; show readings, never block. Log the start readings at every start. |
| L3-2 | The iOS thermal cap is compiled on Android but never engages: dm_thermal_now is the weak default returning -1, and the session log prints "thermal -1" six times while the pace line reads thermal 4. If it did engage it would only turn a 60 cap into 30, so it could not help at the session's 30 cap. | measured | Fold 7 direct | confirmed | Do not count on DM_THERMAL_CAP and do not port dm_thermal_now (it also changes untested frame-step probe gates). Put the heat cap into dm_fps_limit_step instead. |
| L3-3 | For this game the frame limit is held by the frame step in whole vsyncs: 60, 30 or 20 fps at full game speed. 45 and 40 run as 30. Below 20 the step does not hold the rate, so 15 would play slow (my inference). The limit changes live through nxhost_fps_limit_set (the in-game panel); the state page stays 30 for 20. | read in source | Fold 7 direct | confirmed | Step the cap 30 to 20 only, never lower. Until the patch is built, pick 20 fps in the in-game panel before open areas. |
| L3-4 | A draft governor patch exists: 14 files, +498/-16. It applies with git am after L2's PR #710 patch; without it only the vka_dev.c hunk fails. Its policy test (36 checks, ASan and UBSan), the extended gate test and t_fpslock pass locally. No Android build, no phone run. The CI test list does not run t_fpslock, so the frame-step change is checked only locally with stand-ins. | measured | Fold 7 direct | corrected | — |
| L3-5 | Design: one sampler thread reads AThermal status each second and current headroom every 5 s. Four parts, each with a live switch and a shared 30 s calm time: GPU floor 0 from status 1; one background compile at a time from 2; prewarm and optimizer wait from 3; 20 fps from 3 or headroom 1.0, released only under 0.95. DM_VK_THERMAL=0 turns it off. | inferred | Fold 7 direct | confirmed | Treat every threshold as a starting value. Tune on the phone with env lines in ctl.txt or developer rows in Settings > Advanced; no rebuild needed. |
| L3-6 | The pipeline prewarm has no heat rule. In the session one prewarm thread compiled 199 cache misses for 120.8 s at status 4 and took 52 of the process's 178 CPU-seconds in the first 85 s. Background compiles already pass one gate, limited by memory and map count, where a heat limit fits in a few lines. | measured | Fold 7 direct | confirmed | Hold speculative compiles from severe in gate_enter; compiles a draw waits for go on. Until built, set DM_VK_PREWARM=0 for play sessions (L4). |
| L3-7 | Risk in part (d): forcing the floor to 0 at status 1 also switches off the span reports of Keep GPU clock up, the documented cure for this game sticking at 20 fps after a menu (1 run of 6, Odin 3, same GPU). With PR #710 the floor is already 0 by default on this phone, so (d) acts only if the player turned that setting on. | read in source | same chip (Snapdragon 8 Elite / Adreno 830) | confirmed | Decide the default of DM_VK_THERMAL_FLOOR after one measured run; 3 is the safer default if Keep GPU clock up must keep working at light and moderate. |
| L3-8 | Not verified: the Android build. No NDK or Android SDK here, so the GameActivity.java hunk is uncompiled and vka_pso.c and vka_dev.c were checked only function by function. Outside the review export and so unchecked: dm/gfx/tests (t_thermal, t_fstep), dm/tools (switch table tests), res/strings.xml, the manifest, nxlaunch.c. | unverified | Fold 7 direct | confirmed | Run the F7 workflow before trusting the patch. If the Java fails, split the start notice into its own patch and ship the host governor first. |
| L3-9 | Upstream's merged android branch has no in-play Android thermal rule as of 2 Dec 2026 (host code read; launcher Java only through docs). Open PR #703 (into preview, readable as pulls/703.patch) adds one: a GPU floor relief at thermal status 1 or headroom 0.80, with a cached AThermal reading. It rewrites pace_thermal and vka_gpu_floor, the same places our draft changes. | read in source | Android general | corrected | — |
| L3-10 | Pausing stops nearly all of the app's work: guest threads and clock are suspended, graphics are drained and compile threads stop between pipelines. In the session a 4.1 s pause used 2.09 CPU-seconds, almost all one compile finishing. Nothing pauses for heat by itself, and the overlay takes no readings while paused. | measured | Fold 7 direct | confirmed | Use the in-game Pause as the cool-down break. The governor keeps reading every 5 s while paused, so its parts end after a pause that really cooled the phone. |
| L3-11 | The other heat rules in the app only slow shader work. The in-play shader build runs one worker from severe and is never paused by heat; Prepare in v0.3.54 does the same by its docs (its source is not in the export). Upstream's own note says another phone reaches status 2 within two minutes of play, so status 2 is a normal play state. | read in source | other | confirmed | Keep the prewarm running at status 2 by default (one at a time) and hold it only from 3. Do not run Prepare shortly before a measured session. |
| L3-12 | The governor can be proven without heating the phone: DM_VK_TEST_THERMAL makes it act on a chosen status while the pace line keeps the phone's real one. Each change writes one "[vk] thermal governor:" line, and the pace line gains a governor part that our kit's log reader still parses (checked on a real line). | measured | Fold 7 direct | confirmed | First phone test: start cool, send env DM_VK_TEST_THERMAL=3 through ctl.txt, expect cap 30 to 20, floor 0 %, then game time 1.000 after 3,600 presents; send -1 and expect release after 30 s. |

## Sources and re-check notes

**L3-1**

- Banana Native F7 source: android/app/src/main/java/dev/nxnative/android/Overlay.java:183 "if (thermal >= PowerManager.THERMAL_STATUS_MODERATE // headroom >= 1.0f // cap < 0.65f) lv = 2;"
- Banana Native F7 source: android/app/src/main/java/dev/nxnative/android/GameActivity.java:792 "if (readinessHold(id)) return;"
- session log:123 "[overlay] throttle red: thermal status 4, headroom 1.16" (two lines after ">>> nnMain")
- Re-check (confirmed): Overlay.java:156-157, 162-169 read; :183-184 thresholds as quoted; :326-331 log line. GameActivity.java:792 readinessHold only; readinessDecide (:662) merges Vulkan, RAM, SDK level. grep over the launcher's start classes finds no heat rule. Log: line 121 nnMain, line 123 the red overlay line. Limit: the export lacks the ondevice source set and the manifest.
  - Banana Native F7 source: android/app/src/main/java/dev/nxnative/android/Overlay.java:183
  - Banana Native F7 source: android/app/src/main/java/dev/nxnative/android/GameActivity.java:792
  - session log:123

**L3-2**

- Banana Native F7 source: dm/gfx/nvn/hle_nvn.c:2043 "__attribute__((weak)) int dm_thermal_now(void) { return -1; }   // Default (Mac); overridden by iOS front_ios.m"
- Banana Native F7 source: dm/gfx/nvn/hle_nvn.c:2307 "int c = t <= 30 // thermal ? 30 : 60, l = dm_fps_limit_step();"
- session log:583 "brightness -1.00; thermal -1" (also 682, 731, 777, 865, 1415)
- Re-check (confirmed): hle_nvn.c:2043 is the only definition of dm_thermal_now in the export (weak, returns -1); thermal_capped (:2276-2296) has no platform guard. :2307-2308 gives 30 at a 30 limit with or without the thermal flag. Log: 'thermal -1' on lines 583, 682, 731, 777, 865, 1415; all 26 pace lines read 'thermal 4'. :2410 and :2444 use the same function as probe gates.
  - Banana Native F7 source: dm/gfx/nvn/hle_nvn.c:2043
  - Banana Native F7 source: dm/gfx/nvn/hle_nvn.c:2307
  - session log:583

**L3-3**

- Banana Native F7 source: dm/host/hle_fpslock.c:737 "static int limit_step(int l) { return l >= 60 ? 60 : l >= 30 ? 30 : l >= 20 ? 20 : 0; }"
- Banana Native F7 source: dm/host/tests/t_fpslock.c:318 "// the stubs see 30; the host holds 3 vsyncs" and :319 "below 20: the limiter waits, the step keeps the cap"
- Banana Native F7 source: android/app/src/main/java/dev/nxnative/android/SidePanel.java:679 "Native.fpsLimitSet(v > 0 ? v : Prefs.paced(game()) ? 60 : 0);"
- Re-check (confirmed): hle_fpslock.c:737 limit_step and t_fpslock.c:315-320 as quoted; Prefs.java:178 PACE_CAPS has 20; SidePanel.java:679 calls fpsLimitSet. frame-rate.md:68 says no stub declares a smaller largest step, so 3 vsyncs is allowed. Limit: full speed at 20 fps rests on code and a unit test; frame-rate.md:78 lists the phone check as open. The 15 fps part is the researcher's inference, untested.
  - Banana Native F7 source: dm/host/hle_fpslock.c:737
  - Banana Native F7 source: dm/host/tests/t_fpslock.c:318
  - Banana Native F7 source: docs/reference/frame-rate.md:78

**L3-4**

- the research notes:2 "git am on the picked tree: exit 0"
- the research notes:6 "t_android_thermal (make, gcc 13 -fsanitize=address,undefined): exit 0 : t_android_thermal: ok"
- the research notes:56 "14 files changed, 498 insertions(+), 16 deletions(-)"
- Re-check (corrected): Reproduced in a fresh repo: git am exit 0 after L2's patch; without it only vka_dev.c:1394 fails; 14 files, +498/-16. t_android_thermal, t_android_psogate, t_android_pace, t_android_auto pass with gcc ASan+UBSan and clang -Werror; t_fpslock (Android flavour, stubs) passes on both trees. But the policy test has 36 checks (the 37th match is the #define). pins.env HOST_TESTS has no t_fpslock.
  - the research notes
  - the research notes:210
  - Banana Native F7 source: dm/host/plat/plat.h:25

**L3-5**

- the research notes:41 (table "Part / Rule (defaults) / Ends / Where it acts")
- Banana Native F7 source: dm/gfx/vk_android/vka_perf.c:180 "dlsym(h, \"AThermal_getCurrentThermalStatus\")" (AThermal already used, for the pace line only)
- Banana Native F7 source: dm/gfx/nvn/hle_nvn.c:2275 "#define THERMAL_CALM_NS 30000000000ull"
- Re-check (confirmed): The design table (design.md:41-47) matches the patch: vkth_defaults() is on, 1, 2, 3, 3, 1.0, 30 s; VKTH_HEADROOM_BAND 0.05; thermal_main sleeps 1 s; th_tick asks the headroom every 5 s; all switches read through VKA_ENV, re-read after a live env line (vka.h:56-61). vka_perf.c:180 already uses AThermal. It describes unbuilt code; nothing ran on Android.
  - the research notes:41
  - the research notes
  - Banana Native F7 source: dm/gfx/vk_android/vka_perf.c:180

**L3-6**

- session log:1229 "threads' CPU since the process started 178.09 s (143 threads); busiest: 'vk-prewarm' 51.98 s"
- Banana Native F7 source: dm/gfx/vk_android/vka_pso.c:941 "int held = !frame && !vkpg_spec_ok(atomic_load(&g_gate_maps), ..."
- the research notes:18 "one thread compiled 199 cache misses for 120.8 s" (recounted from the log)
- Re-check (confirmed): Recount of the log's prewarm lines: 199 misses, 120.752 s, longest 6,395 ms. Line 1229: 178.09 CPU-s, 'vk-prewarm' 51.98 s. vka_pso.c:941 as quoted; gate callers at :997, :1277, :1430; no heat rule in the file. Minor: line 1229 sits at about 78 to 81 s on the log's frame clock, not 85 s. Line 380 shows the gate already at one compile at a time.
  - session log:1229
  - Banana Native F7 source: dm/gfx/vk_android/vka_pso.c:941
  - session log:380

**L3-7**

- Banana Native F7 source: dm/gfx/vk_android/vka_pace.h:82 "int p = set >= 0 ? set : (any_floor ? floor_on : floor_adpf) ? 100 : 0;"
- Banana Native F7 source: docs/reference/frame-rate.md:579 "so nothing raised the cap again (1 run of 6 held 734 MHz for good)"
- the research notes:9 "Keep GPU clock up, which also turns the floor back on"
- Re-check (confirmed): Patched floor_top returns 0 while the part is on; vka_floor_on is 'floor_top() > 0 && ...'; vka_pace.h:82 then gives span 0 with Keep GPU clock up. frame-rate.md:578-582: Odin 3, Adreno 830, 'the 20 fps case was 1 run of 6'. Log line 147: 'host DCVS: highest clock only'. Small addition: (d) also acts when DM_VK_GPU_FLOOR is set above 0 by hand.
  - Banana Native F7 source: dm/gfx/vk_android/vka_pace.h:82
  - Banana Native F7 source: docs/reference/frame-rate.md:581
  - session log:147

**L3-8**

- the research notes (section 4.1 "Limits of those checks" and section 8)
- Banana Native F7 source: docs/reference/frame-rate.md:38 "make -C dm/gfx/tests GAME=01007EF00011E000 check_t_thermal thermal-tsan"
- Banana Native F7 source: android/app/src/main/java/dev/nxnative/android/Words.java:35 "return format(t != null ? t : english, args);"
- Re-check (confirmed): find over the export: no dm/gfx/tests, dm/tools, strings.xml, AndroidManifest.xml, nxlaunch.c or libnxhost.map; android/app/src/main/cpp holds only CMakeLists.txt. This machine has javac but no Android SDK or NDK. I read the Java hunk against the tree (LayerWatch.thermal and headroom, Words.s, end(), imports all exist) but could not compile it either.
  - Banana Native F7 source: docs/reference/frame-rate.md:38
  - Banana Native F7 source: android/app/src/main/java/dev/nxnative/android/LayerWatch.java:145

**L3-9**

- Banana Native upstream: diff-ours-to-android.patch.gz (grep of +/- lines for thermal, AThermal, dm_thermal_now: only hle_nvn.c movie rule and nvn_fstep.h comments)
- Banana Native upstream: docs/env_switches.tsv:484 "holds the frame step at 30 fps while iOS reports a serious or critical thermal state"
- Banana Native upstream: docs/reference/packing.md:373 "At `CRITICAL` it pauses and resumes from the completed work after cooling to `MODERATE`."
- Re-check (corrected): The merged android branch has none: the diff (212 files, none under android/app) changes no AThermal or dm_thermal_now line. But PR #703 is readable. Its patch 6/8 (28 Nov 2026) adds 'DM_VK_GPU_FLOOR_THERMAL ... (Android, live, default 1) when Android thermal status reaches LIGHT or headroom >= 0.80, caps GPU clock floor at 75 %' and vka_thermal_cached in vka_perf.c. Page fetched 2 Dec 2026: 'Open', into 'preview'.
  - https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/703.patch
  - https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/703
  - Banana Native upstream: docs/env_switches.tsv:484

**L3-10**

- session log:1236 "continued: threads' CPU since the last pause or resume 2.09 s in 4.1 s (143 threads); busiest: 'vk-prewarm' 1.77 s"
- Banana Native F7 source: dm/gfx/vk_android/vka_exec.c:980 "void mtl_drain(void) { vka_pso_pause(1); vka_pso_save(1); mtl_present_flush(); mtl_finish(); ..."
- Banana Native F7 source: android/app/src/main/java/dev/nxnative/android/GameActivity.java:402 "// nothing to show: no readings (thermal, battery, the host's counters) while suspended"
- Re-check (confirmed): input_android.c:574-586 suspend_apply freezes the guest clock and suspends graphics and guest threads; vka_exec.c:980 mtl_drain as quoted; pause_point in vka_pso.c at five places. Log lines 1229-1236: one 2,659 ms prewarm compile finishes, then '2.09 s in 4.1 s ... vk-prewarm 1.77 s'. GameActivity.java:402 as quoted. No heat-triggered pause anywhere in the export.
  - Banana Native F7 source: dm/host/android/input_android.c:574
  - session log:1236
  - Banana Native F7 source: dm/gfx/vk_android/vka_exec.c:980

**L3-11**

- Banana Native F7 source: android/app/src/main/java/dev/nxnative/android/LayerGuard.java:137 "if (thermal >= THERMAL_SEVERE) return new Pace(null, HOT_NOTE());   // (a game in front or not, critical or not: one worker, never none)"
- Banana Native F7 source: docs/reference/packing.md:279 "heat never pauses a job now; from `SEVERE` a step starts with one worker"
- Banana Native F7 source: android/app/src/main/java/dev/nxnative/android/LayerGuard.java:118 "the phone reaches status 2 within 2 minutes of the game alone"
- Re-check (confirmed): LayerGuard.java:137 and :118 and packing.md:279 as quoted. Nuance: procs() (:157-160) already gives one worker from status 1 unless 150 or more shaders wait and headroom is under 0.85; from severe it is always one. The status-2 remark is about the Honor PNM-N49, so it is a lead for the Fold 7, not a fact.
  - Banana Native F7 source: android/app/src/main/java/dev/nxnative/android/LayerGuard.java:137
  - Banana Native F7 source: android/app/src/main/java/dev/nxnative/android/LayerGuard.java:158
  - Banana Native F7 source: docs/reference/packing.md:279

**L3-12**

- the research notes:252 (section 8, "How to prove it on the phone")
- Banana Native F7 source: dm/gfx/nvn/hle_nvn.c:2480 "[nvn] frame step: game time %.2f s in %.2f s (%.3f of real time)"
- kit/f7kit/heatlog.py:38 "_PACE = re.compile(r\"\\[vk\\] pace up to frame" (fields read by separate patterns)
- Re-check (confirmed): Patch th_tick: 'int real = st; if (c.on && test >= 0) st = test;' and the pace line stores real. My own run: all 26 pace lines of the log, with the governor text inserted, parse to the same fields in kit/f7kit/heatlog.py. Limits: read in unbuilt code; env lines apply only at a frame boundary; 'floor 0 %' proves nothing here after PR #710 unless Keep GPU clock up is on.
  - the research notes
  - Banana Native F7 source: dm/gfx/nvn/hle_nvn.c:2480
  - Banana Native F7 source: dm/gfx/vk_android/vka_ctl.c:3

## Found by the re-check

- PR #703 (open, into preview; fetched 2 Dec 2026) is readable as pulls/703.patch. Patch 6/8 adds DM_VK_GPU_FLOOR_THERMAL (default 1: floor capped at 75 % from thermal status 1 or headroom 0.80) and vka_thermal_cached in vka_perf.c. It edits pace_thermal and vka_gpu_floor, the places our draft changes: expect conflicts on a later base.
- Part (c1), one background compile at a time from status 2, would have changed nothing on 1 Dec: log line 380 reads 'background pipeline compiles: 1 at once (was 1): MemAvailable 4374 MiB' and no later line changes it. Only the speculative hold (c2) would have acted in that session.
- The speculative hold also stops cheap cache-hit prewarm: vka_pso.c:1277 calls gate_enter(0, ...) for every prewarm key before hit or miss is known. In the session 1,670 pipelines came from the cache in 3.6 s (log line 581). Held at status 3 or more, they are made when first drawn instead.
- CI does not cover the frame-step change. pins.env (branch origin/ccr-61bde192-5ivz6k) has HOST_TESTS=t_android_auto t_android_hostmem t_android_memu t_android_psogate. t_fpslock cannot be added as is: plat.h:25 is an #error on plain Linux. The 20 fps step in hle_fpslock.c is checked only locally with stand-ins.
- The start notice can end in a wrong error. GameActivity.java:209-212: an activity recreated with saved state and no running host skips start() and shows 'stopped in the background'. The notice may sit for minutes with the screen allowed to time out. Whether fold or unfold recreates the activity is unknown (manifest not in export).

## Open questions

- Does the patch compile for Android? The GameActivity.java hunk and the whole-file builds of vka_pso.c and vka_dev.c have not been through the NDK or SDK.
- What are the Fold 7's real status thresholds, how long does it sit at status 1 and 2 in normal play, and how long does it take to fall from status 3 to headroom 0.95 at 20 fps?
- Should DM_VK_THERMAL_FLOOR default to 3 instead of 1, so that Keep GPU clock up keeps working at light and moderate status?
- Do upstream's test_env_switches, test_advanced_settings and test_android_languages accept the nine new rows and the eight new strings? dm/tools and res/ are not in the review export.
- What is in upstream's open PR #703 (thermal-aware throttling relief on the preview branch)? It could not be read (403, 502, 429).
- Should the in-game panel say that 20 fps is held because of heat? Today it would show 30 checked with no note.
