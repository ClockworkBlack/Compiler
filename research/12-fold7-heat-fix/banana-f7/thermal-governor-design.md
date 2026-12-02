# A thermal governor for Banana Native F7: design notes

Written 2 December 2026 with the patch `0005-Banana-Native-F7-a-thermal-governor.patch` in this folder. The findings it rests on, with sources, are in
[../evidence/](../evidence/README.md) (file L3).

Paths: "ours" is the F7 build's patched tree, published by the build on `refs/builds/banana-f7-review` (`src/`:
v0.3.54 + picks + patches 0001 to 0003). Line numbers are lines of that tree unless a file is new.

## 0. Where this stands

- A draft patch exists and applies: `0005-Banana-Native-F7-a-thermal-governor.patch` in this folder
  (`git format-patch` form, 14 files, +498 / -16; about 200 of the added lines are tests).
- It is written **on top of the proposed pick `024b2509` (upstream PR #710)**, because that pick rewrites the one line part (d) changes.
  Without the pick only the `vka_dev.c` hunks fail; section 9 has the two-line variant.
- Checked on this machine (the check script and its output were working files and are not stored):
  `git am` on the picked tree; `t_android_thermal` (new) and `t_android_psogate` with gcc 13 ASan + UBSan and with clang 18 `-Wall -Werror`;
  `t_android_pace` and `t_android_auto` unchanged and passing; `t_fpslock` and `t_resolution` (the two tests that compile `hle_fpslock.c`) in their
  Android flavour on the base and on the patched tree;
  `vka_perf.c` parsed and type-checked against stub headers; the changed functions of `vka_pso.c` (the gate, 66 lines) and `vka_dev.c`
  (`floor_def`, `floor_top`) cut verbatim and type-checked against stand-ins; `HeatStart.java` compiled with plain `javac` and exercised.
- **Not** checked: no Android build (no NDK, no Android SDK here). `vka_pso.c` and `vka_dev.c` were not compiled as whole files, and the
  `GameActivity.java` hunk has not been through a compiler at all. Nothing has run on a phone. Every threshold below is a starting value.

## 1. What the governor has to fix (facts it is built on)

| Fact | Source |
|---|---|
| For the game itself the Android app only *shows* heat: the overlay dot and one log line. Nothing stops, warns at or delays a start | `android/.../Overlay.java:155-186, 323-332`; `GameActivity.java:783-792` (only `readinessHold`, a GPU and RAM check); session log line 123 comes after `>>> nnMain` |
| The 30 fps thermal cap is compiled on Android but never engages: `dm_thermal_now` is the weak default, -1 | `dm/gfx/nvn/hle_nvn.c:2043`, `2276-2296`; the session log prints `thermal -1` six times while the pace line on the same phone reads `thermal 4` |
| Even if it engaged it would do nothing at a 30 cap: it only turns 60 into 30 | `hle_nvn.c:2307-2308`: `int c = t <= 30 \|\| thermal ? 30 : 60, l = dm_fps_limit_step(); return l && l < c ? l : c;` |
| For this game the frame limit is held by the frame step in whole vsyncs: 60, 30 or 20 fps. 20 keeps game speed (3 vsyncs a frame) | `dm/host/hle_fpslock.c:730-738`; `dm/host/tests/t_fpslock.c:315-320` |
| The prewarm has no heat rule: one thread compiled 199 cache misses for 120.8 s of a 149 s session at status 4 | `dm/gfx/vk_android/vka_pso.c:1214-1309`; session log (my count of its `took N ms (prewarm)` lines) |
| The background compiles already pass one gate that can limit them (memory, maps) | `vka_pso.c:914-957`, `vka_psogate.h:26-47` |
| The GPU clock floor has one reader function | `vka_dev.c:1388` (`floor_top`), used at `1393-1396`, `1400`; `1404` reads the switch itself (the PR #710 pick makes it `floor_top()` too) |

## 2. The four parts

One policy, one sampler, four consumers. Android's thermal status: 0 none, 1 light, 2 moderate, 3 severe, 4 critical.

| Part | Rule (defaults) | Ends | Where it acts |
|---|---|---|---|
| (a) start notice | status >= 2, or headroom (10 s forecast) >= 0.85, when a game is started | player taps **Start anyway** / **Start**, or **Back** | launcher, before anything of the game runs |
| (d) floor | status >= 1: GPU clock floor is 0 | 30 s of readings below | `floor_top()` |
| (c1) compile | status >= 2: background pipeline compiles one at a time | 30 s below | `gate_slots()` |
| (c2) spec | status >= 3: prewarm and optimizer wait; compiles a draw waits for go on | 30 s below | `gate_enter()` |
| (b) cap | status >= 3, or headroom (now) >= 1.0: frame step holds 20 fps | 30 s with status < 3 **and** headroom < 0.95 | `dm_fps_limit_step()` |

Made-up warm-up and cool-down through the real policy code (a small simulation, a working file, not stored), one reading a second:

```
t=  0 s  status 0  headroom 0.70  ->  floor as set  compiles as memory allows        frame step the player's cap
t= 60 s  status 1  headroom 0.80  ->  floor off     compiles as memory allows        frame step the player's cap
t=180 s  status 2  headroom 0.90  ->  floor off     compiles one at a time           frame step the player's cap
t=300 s  status 3  headroom 1.00  ->  floor off     compiles one, speculative held   frame step 20 fps
t=450 s  status 2  headroom 0.98  ->  floor off     compiles one at a time           frame step 20 fps
t=535 s  status 2  headroom 0.93  ->  floor off     compiles one at a time           frame step the player's cap
t=570 s  status 1  headroom 0.91  ->  floor off     compiles as memory allows        frame step the player's cap
t=690 s  status 0  headroom 0.82  ->  floor as set  compiles as memory allows        frame step the player's cap
```

With the 1 December readings (status 4 on all 26 pace lines) every part is on from the first second to the end (`t_android_thermal` has that case).

### (a) At start: a notice, never a block

- **Where.** `GameActivity.start()` calls a new `heatHold(id)` just before `readinessHold(id)` (ours `GameActivity.java:792`). Every start goes
  through there (launcher card, shortcut, front end). Pure logic and words in a new `HeatStart.java` (no Android classes, so `javac` can test it).
- **Readings.** `LayerWatch.thermal()` (`LayerWatch.java:146-149`), `LayerWatch.headroom()` (`155-162`, asked of the system at most every 10 s),
  battery temperature from the sticky `ACTION_BATTERY_CHANGED` (as `Overlay.java:162-167`).
- **Behaviour.** Warm (status >= 2 or headroom >= 0.85): a dialog titled "The phone is warm" or, from status 3 or headroom 1.0, "The phone is hot",
  with the readings. It reads again every 2 s, says "The phone has cooled … Start the game now" after 5 cool readings in a row, and lets the screen
  time out while it waits (it clears `FLAG_KEEP_SCREEN_ON`, which `onCreate` sets at line 103, and sets it again at the start).
  Buttons: **Start anyway** (becomes **Start** once cooled) and **Back**. It never starts the game by itself: an unattended start would spend the cool state.
- **Why not a hard hold.** Prepare had one and v0.3.54 took it out: a handheld reported severe while cool and the job never ran
  (ours `docs/reference/packing.md:275-281`, "Prepare stays paused as "too hot" on a phone that is cool"). Upstream has since put a pause back
  for critical only, with its own recovery work (`upstream/docs/reference/packing.md:373`, `:656-661`).
- **Log.** Every start writes one line, notice or not:
  `[nxlaunch] heat at start: thermal status 4 (critical), headroom 1.16, battery 43 C: the notice was shown; started after 12 s at thermal status 4 (critical), headroom 1.15, battery 43 C`
  or `…: cool enough, no notice`. Today a log only has start readings when the overlay and its dot are on.
- **Switch.** `DM_START_HOT=0` leaves the notice out (Advanced, `env.txt`, the game's Extra environment, `env-<id>.txt`; the last line wins).

### (b) In play: 30 to 20 fps through the frame step

- **Where.** `dm/host/hle_fpslock.c`: a new atomic `g_heat_step`, a setter `dm_fps_heat_step_set(int fps)` and `limit_step_now()`, which
  `dm_fps_limit_step()` (line 738) and `steps_cap()` (line 801) call instead of `limit_step(limit_raw())`. `dm_fps_step_fold()` (741-755) gets a mutex
  (a third thread now folds) and one more word in its log line. **`hle_nvn.c` is not touched**: `fps_step_cap()` already takes the lower of its cap and
  `dm_fps_limit_step()` (2307-2308), and the frame step handles a falling cap at once and a rising cap as a probe with 30 frames of grace
  (`nvn_fstep.h:95-98`).
- **What follows by itself.** The ADPF target (`vka_perf.c:150`, `278` through `dm_fps_cap_get`), the floor's period (`vka_dev.c:1157-1158`),
  frame generation (`vka_framegen.c:344-345`) and the panel's status field (`input_android.c:634`) all read the same function.
- **Rules of the fold.** The governor only lowers a rate the host already holds. A limit at or under 20 keeps its own way. The player's limit is not
  changed and comes back. A game the host does not step is left alone (no frame step or step count; or cap 0 with no limit, the game's own logic).
  The state page keeps 30.0 for 20 fps, as it does for the panel's 20 (`hle_fpslock.c:746`), so the game's stubs see no change at 30 to 20.
- **Why 20 and not 15.** Below 20 the frame step does not hold the rate; the limiter waits and the step keeps its cap (`t_fpslock.c:319`), and the
  step never exceeds 3 vsyncs (`nvn_fstep.h:33`), so 15 fps would play at about three quarters speed (my inference from those two).
- **Movies.** A movie holds 30 whatever the governor says (`hle_nvn.c:2305`).
- **Log.** `[vk] thermal governor: status 3 (severe), headroom 1.01: GPU clock floor off (the driver's governor), background pipeline compiles one at a time, prewarm and optimizer held, frame step held at 20 fps (DM_VK_THERMAL=0 turns this off)`,
  then `main: thermal governor: the frame step holds at most 20 fps`,
  `main: frame limit 30 fps held by the frame step at 20 fps (3 vsyncs a frame, the thermal governor's rate; frame rate cap 60)` and upstream's own
  `[nvn] frame step cap 30 → 20 fps at present N`.

### (c) Background compiles

- **Where.** `vka_psogate.h`: two one-line helpers after `vkpg_spec_ok` (line 47), `vkpg_slots_heat(slots, heat)` and `vkpg_spec_heat_ok(heat)`.
  `vka_pso.c`: `gate_slots()` (914-930) passes its slot count through the first; `gate_enter()` (932-957) holds a speculative compile with the second,
  the same way it already holds one for the memory maps (line 941). New accessor `vka_pso_paused()` beside `vka_pso_pause` (line 29).
- **Which threads.** Prewarm (`pw_main`, gate call at 1277) and the optimizer (`opt_main`, 997) are speculative and can wait. The asynchronous
  threads (`as_main`, 1430, `gate_enter(1, …)`) make pipelines a draw waits for: never held, only one at a time. The frame path's own compiles are not gated.
- **Fold 7 specifics.** This driver has no mesh shaders (log line 155: `mesh draws through compute`), so there are no mesh pipelines, the kind that
  stays on the frame path. With the launcher's Background pipelines on (`DM_VK_PSO_ASYNC=2`, log line 30) a held prewarm means pipelines are made
  on demand by the asynchronous threads with the bounded waits our picks added (200 ms a draw, 100 ms a frame).
- **In the 1 December session** the gate was already at one slot for memory (log line 380), so (c1) would have changed nothing; (c2) would have
  stopped the prewarm thread that took 52 of the process's 178 CPU-seconds in the first 85 s (log line 1229).

### (d) GPU clock floor

- **Where.** `vka_dev.c` `floor_top()`: `if (vka_thermal_floor_off()) return 0;` first. Every reader of the floor goes through it once PR #710 is
  picked: `vka_gpu_floor`, the tail mode, `vka_floor_adpf`, `vka_floor_on`. One more line in `init_once` (after `vka_kgsl_after`, line 288) takes the
  governor's first reading at device creation, so no thread that carries a frame makes the first binder call.
- **Effect on this phone.** With PR #710 the floor is already 0 by default here (KGSL, host DCVS), so (d) only acts when the player turned
  **Keep GPU clock up** on or typed `DM_VK_GPU_FLOOR`. It then also ends that setting's ADPF span reports, because `vka_floor_on()` becomes 0
  (`vka_perf.c:119`, `vka_pace.h:81-84`). See risk D2.

### The sampler

- **Where.** `vka_perf.c`, which already asks AThermal for the pace line (`pace_thermal`, 177-183, `dlopen("libandroid.so")` + `dlsym`).
  A thread `dm-thermal` at nice 10 reads `AThermal_getCurrentThermalStatus` once a second and `AThermal_getThermalHeadroom(mgr, 0)` every 5 s
  (the pace line's old cadence, which this phone answered with a number 26 times of 26), steps the policy and publishes four atomics.
  While the app is paused or in the background it reads every 5 s. The pace line reuses the governor's readings and gains
  `(governor: floor off, compiles one, speculative held, cap 20)` after the headroom.
- **Policy.** New `vka_thermal.h`, free of Android and Vulkan like `vka_pace.h` and `vka_psogate.h`: four latches, one calm time, a 0.05 band on the
  headroom, a 30 s age limit on the headroom, "status not known" starts nothing.
- **No new JNI, no new exported symbol.** `nxlaunch.c` and `libnxhost.map` are outside the review export, so the design avoids them.

## 3. Files and functions

| File | Change | Lines in ours |
|---|---|---|
| `dm/gfx/vk_android/vka_thermal.h` | new: `vkth_cfg`, `vkth`, `vkth_latch_step`, `vkth_step`, `vkth_floor_off`, `vkth_compile`, `vkth_cap` | new |
| `dm/gfx/vk_android/vka_perf.c` | `th_open`, `th_status`, `th_headroom`, `th_cfg`, `th_tick`, `thermal_main`, `th_start`; `vka_thermal_floor_off()`, `vka_thermal_compile()`; `pace_thermal` reads the governor's values; pace line format | 13, 177-183, 261-269 |
| `dm/gfx/vk_android/vka_dev.c` | `floor_top()`; first reading in `init_once` | 1388 (1397 after the pick), 288 |
| `dm/gfx/vk_android/vka_pso.c` | `vka_pso_paused()`; `gate_slots()`; `gate_enter()` | 29, 923-927, 936-945 |
| `dm/gfx/vk_android/vka_psogate.h` | `vkpg_slots_heat`, `vkpg_spec_heat_ok` | after 47 |
| `dm/host/hle_fpslock.c` | `g_heat_step`, `limit_step_now()`, `dm_fps_heat_step_set()`; `dm_fps_limit_step()`, `dm_fps_step_fold()`, `steps_cap()` | 738, 741-755, 801 |
| `android/app/src/main/java/dev/nxnative/android/HeatStart.java` | new: `warm`, `hot`, `coolRun`, `cooled`, `on`, `readings`, `title`, `message`, `logLine` | new |
| `android/app/src/main/java/dev/nxnative/android/GameActivity.java` | `heatHold()`, `batteryC()`; call in `start()`; log line | before 757; 792; 917 |
| `dm/host/tests/t_android_thermal.c` | new, 100 lines | new |
| `dm/host/tests/t_android_psogate.c` | heat cases after the gate market | after 161 |
| `dm/host/tests/t_fpslock.c` | `step_check`: 13 asserts | after 324 |
| `dm/host/tests/Makefile` | run list and rule for `t_android_thermal` | 121, after 595 |
| `docs/env_switches.tsv`, `docs/advanced_settings.tsv` | 9 rows each | sorted places |

## 4. Switches

All `DM_VK_*` ones are live (`VKA_ENV`, so an `env KEY=VALUE` line in `ctl.txt` changes them while the game runs, `hle_hid.c:261`) and are
listed as `switch`, `developer` / `Performance`, like patch 0003's row. With **Show developer options** they are text rows in Settings > Advanced.

| Switch | Default | Meaning |
|---|---|---|
| `DM_VK_THERMAL` | 1 | 0 turns the in-play governor off; everything ends at once |
| `DM_VK_THERMAL_FLOOR` | 1 (light) | status from which the GPU clock floor is 0; 0 = never |
| `DM_VK_THERMAL_COMPILE` | 2 (moderate) | status from which background compiles run one at a time; 0 = never |
| `DM_VK_THERMAL_SPEC` | 3 (severe) | status from which prewarm and the optimizer wait; 0 = never; 2 = from moderate |
| `DM_VK_THERMAL_CAP` | 3 (severe) | status from which the frame step holds 20 fps; 0 = never |
| `DM_VK_THERMAL_HEADROOM` | 1.0 | headroom from which it holds 20 fps too; 0 = headroom not used |
| `DM_VK_THERMAL_CALM_S` | 30 | seconds below before a part ends (iOS `THERMAL_CALM_NS` is 30 s, `hle_nvn.c:2275`) |
| `DM_VK_TEST_THERMAL` | unset | diagnostic: the governor acts on this status instead of the phone's (test on a cool phone) |
| `DM_START_HOT` | 1 | 0 = no start notice (read by the launcher, like `DM_OVERLAY`) |

`DM_THERMAL_CAP` (the iOS switch) stays as it is; its Advanced row is `internal`, "Mac or iOS only" (`docs/advanced_settings.tsv:462`).
The names were chosen not to collide with it, but `DM_VK_THERMAL_CAP` is close; `DM_VK_THERMAL_STEP` would be an alternative.

## 5. What must not be touched, and what else the build needs

From the header of `banana/picks.tsv` on the F7 build's branch (lines 6-12):
"no dm/tools REWRITER files, no patches.py, no build / fps_decouple / nvn_* / shader_* rows, no shader tables, no translator or chain files.
The host (dm/gfx/vk_android, dm/host), game.py's host rows and docs/*.tsv are fine."

- The patch touches `dm/gfx/vk_android`, `dm/host`, `dm/host/tests`, `docs/*.tsv` and two launcher Java files. No `game.tsv` row at all: the
  thresholds are switches, not profile keys, to stay away from both pack keys.
- It touches none of the paths the workflow refuses (`android/ondevice/`, `dm/gfx/tools/dmsh_xlate`, `dm/third_party/zstd-zbic/`,
  `dm/gfx/tools/cra_unscramble`; `.../work/banana-native-f7.yml:67`).
- Build files to update with it (not part of the patch): `pins.env` `HOST_TESTS` += `t_android_thermal`; `CHECK_SWITCHES` +=
  `DM_VK_THERMAL_CALM_S DM_VK_TEST_THERMAL` (names that are strings in the host library; `DM_START_HOT` is not, it lives in the launcher's Java);
  one row in `banana/README.md`'s table and two lines in its install check list (`heat at start`, `thermal governor`).
- Order: picks first, then patches by name, so this patch (0005 here; any number after 0003 works) lands after PR #710's pick or its fallback patch.

## 6. Tests

| Test | Where | State |
|---|---|---|
| `t_android_thermal` (new) | `dm/host/tests`, header only | 36 checks: each part's start, the hot start of 1 December, calm time, a status that flips every 10 s, the headroom band, stale and missing headroom, unknown status, each switch, off and on. Passes (gcc ASan + UBSan, clang `-Werror`) |
| `t_android_psogate` (extended) | same | `vkpg_slots_heat`, `vkpg_spec_heat_ok`, the gate market on a warm and on a hot phone. Passes; it is already in our `HOST_TESTS` |
| `t_fpslock` (extended) | same, includes `hle_fpslock.c` | 30 to 20 and back, panel changes meanwhile, limits under 20, no limit, cap 0, no frame step. Passes here in the Android flavour (`-D__ANDROID__ -D__aarch64__`, three platform stubs). Our CI cannot build it as is: `plat/plat.h:26` stops on Linux without `__ANDROID__`. The new asserts use nothing Android-only, so they should hold on upstream's Mac too (not run there) |
| `t_android_pace` | same | untouched header; still passes |
| `t_resolution` | same, also includes `hle_fpslock.c`, built `-Wall -Werror` | untouched; builds and passes on the base and on the patched tree (12 runs each, Android flavour with the same stubs) |
| `t_thermal`, `t_fstep` | `dm/gfx/tests` | **not in the review export** (named in `docs/reference/frame-rate.md:38` and `:54`). The design leaves `hle_nvn.c` and `nvn_fstep.h` alone so neither needs a change; I could not run them |
| `HeatStartJvmCheck` | local only | 17 checks with plain `javac`. Upstream's JVM tests (`PackPolicyJvmTest`, `LayerPendingJvmTest`) live outside the export, so where a `HeatStartJvmTest` belongs is open |
| `test_env_switches`, `test_advanced_settings` | `dm/tools/tests` | in our `PY_TESTS`, **not in the export**. Checked by hand instead: 829 rows each, same names in both tables, sorted, 3 and 16 columns |

## 7. Risks

### (a) Start notice
- **A1. A thermal service that reads hot while the phone is cool** (seen upstream on another handheld, `packing.md:278`). Then the notice shows at
  every start. It never blocks, it shows the readings, and `DM_START_HOT=0` removes it.
- **A2. A phone that never reads cool** (status 1 with headroom at 0.86 in a warm room, or on a charger). The notice never says "cooled"; the
  player uses Start anyway. This is the reason there is no automatic hold.
- **A3. A long wait with the screen off.** If Android ends the process meanwhile, the restored screen shows the existing "stopped in the background"
  error (`GameActivity.java:210-213`) although nothing was running. Nothing is lost; the wording is wrong for this case.
- **A4. Unattended starts** (front ends, scripts) stop at the notice. `DM_START_HOT=0` in `env.txt` for those.
- **A5. Text.** The eight strings use `Words.s("key", "English")`, which falls back to the English when the key is not in the resources
  (`Words.java:32-35`, `NxApp.java:13-17`). `res/values/strings.xml` is outside the export, so no translations, and upstream's
  `test_android_languages.py` (not in our `PY_TESTS`) would want the eight lines.
- **A6. Not compiled.** The `GameActivity.java` hunk needs the Android SDK. It uses only names already used in that file.

### (b) Cap
- **B1. Game speed.** Low risk: 20 fps is a rate this game's frame step already uses, the state page does not change at 30 to 20, and it is the
  same path as the panel's 20 fps. Proof on the phone: `[nvn] frame step: game time … (1.000 of real time)` every 1,800 presents (`hle_nvn.c:2478-2483`).
- **B2. Flapping.** The cap ends only after 30 s with status < 3 and headroom < 0.95, and starts again at 1.0. The shortest cycle is the time the
  phone needs to warm 1.5 degrees at 30 fps plus 30 s. If that turns out short, raise `DM_VK_THERMAL_CALM_S`.
- **B3. Stuck at 20.** A phone whose status stays 3 or more, or whose headroom stays over 0.95, keeps 20 fps for the session. On 1 December
  status stayed 4 at headroom 1.04. That is the intended behaviour while hot; `DM_VK_THERMAL_CAP=0` and `DM_VK_THERMAL_HEADROOM=0` are the way out.
- **B4. The panel does not say why.** With 30 chosen and 20 held the panel shows 30 checked and no note (`SidePanel.java:1194-1197` only explains
  45 and 40). The overlay shows 20 fps and a red dot; the log has the reason. A one-line panel note is a follow-up.
- **B5. Light scenes too.** The governor does not know the scene: at status 3 a house also runs at 20. The 30 fps target for light scenes needs the
  phone to stay under severe; the governor only limits the damage.
- **B6. Quality preset.** The game's own dynamic resolution may use the longer frame to draw more pixels. Not checked. The Performance preset is fixed size.
- **B7. Frame generation** follows the 20 (50 ms period). Not checked; it was off.

### (c) Compiles
- **C1. More pop-in on a hot phone.** With the prewarm held, pipelines are made when first needed: draws wait up to 100 ms a frame or are skipped
  until made. Worst after a pipeline cache loss. `DM_VK_THERMAL_SPEC=0` for such a run.
- **C2. The prewarm list never finishes** on a phone that stays at 3 or more, so the cache fills only with what was played.
- **C3. Drivers with mesh shaders** (not this phone) keep mesh pipelines on the frame path; a held prewarm there can mean multi-second frames
  (`vka_pso.c:1219-1223`). The patch is for the Fold 7 build only.
- **C4. `DM_VK_PREWARM_OVERLAP=1`** bypasses the gate and so this part (`vka_pso.c:933`).

### (d) Floor
- **D1. Mostly a no-op here** once PR #710 is picked.
- **D2. It overrides Keep GPU clock up at status 1 or more,** and with it the span reports that setting exists for. Upstream documents the trap
  those reports cure for this game on the same GPU: stuck at 20 fps in 1 start of 6 on an Odin 3 (ours `docs/reference/frame-rate.md:576-579`;
  `dm/games/0400486024DEC000/README.md:217`). A phone that sits at status 1 for most of a session would run without the cure. `DM_VK_THERMAL_FLOOR=2` or `0`.
- **D3. Borderline scenes.** Without a floor the driver's governor may clock lower than a scene needs for 33 ms. Not measured on this phone.

### General
- **G1. One binder call a second** from a nice-10 thread; none on a frame's thread after device creation.
- **G2. Log format.** The pace line gains text after the headroom. Our kit's reader still parses it (checked with `kit/f7kit/heatlog.py` on a real line).
- **G3. Upstream drift.** Upstream has not changed the frame limit code since our base, and its current `fps_step_cap` ends in the same line, so
  the cap part ports as is. Its newer movie rule (60 for a 60-picture movie unless its own thermal cap is on) would then outrank the governor during movies.
- **G4. An open upstream PR** (#703, into `preview`, unmerged on 2 December 2026) adds a thermal relief for the GPU clock floor: from thermal
  status 1 or headroom 0.80 it caps the floor at 75 % and makes it adaptive, releasing at 0.72, and it moves the replay thread off a throttled
  prime cluster. It has no frame cap. On this phone's kernel a 75 % floor is still the highest clock. It overlaps part (d) if it is merged.

## 8. How to prove it on the phone

1. **Start line.** Every log has `[nxlaunch] heat at start:`. A cool start reads `cool enough, no notice`.
2. **Governor without heat.** Start cool, then over adb append to `ctl.txt` (`/storage/emulated/0/Android/data/dev.nxnative.android.f7/files/ctl.txt`):
   `env DM_VK_TEST_THERMAL=3`. Within about a second expect the `[vk] thermal governor:` line with `(DM_VK_TEST_THERMAL, not the phone's)`,
   `[nvn] frame step cap 30 → 20 fps`, and on the next pace line `interval 3 100 %`, about `20.0 fps`,
   `GPU clock floor KGSL 0 % (0)` and `(governor: floor off, compiles one, speculative held, cap 20)`.
   Then `env DM_VK_TEST_THERMAL=-1`: 30 s later the reverse lines and `frame step cap 20 → 30 fps`.
   Without adb: `DM_VK_TEST_THERMAL=3` in Extra environment shows the on state for a whole run.
3. **Game speed at 20.** Play through 3,600 presents (3 minutes) with the test status on; the `frame step: game time` line must read 1.000 (±0.01).
4. **Real heat.** A long outdoor session: the first `thermal governor` line that is not the start one gives the time to status 1, 2 and 3;
   count cap toggles per 10 minutes (B2); compare `GPU busy p50` and headroom slope before and after the cap.
5. **Off switch.** `DM_VK_THERMAL=0`: the pace line is upstream's again apart from `(governor: floor as set, compiles free, cap 0)`.

## 9. Variant without PR #710's pick

Only `vka_dev.c` differs. Against ours as it is:

```c
-static int floor_top(void) { int s = VKA_ENV("DM_VK_GPU_FLOOR", 100); return s < 0 ? 0 : s > 100 ? 100 : s; }
+int vka_thermal_floor_off(void);
+static int floor_top(void) { if (vka_thermal_floor_off()) return 0; int s = VKA_ENV("DM_VK_GPU_FLOOR", 100); return s < 0 ? 0 : s > 100 ? 100 : s; }
 ...
 void vka_gpu_floor(void) {
     int mode = floor_mode(); if (mode < 0 || mode == 2) return;
-    int s = VKA_ENV("DM_VK_GPU_FLOOR", 100); if (s < 0) s = 0; if (s > 100) s = 100;
+    int s = floor_top();
```

Then (d) matters on this phone: without the pick the floor's default is 100, "highest clock", in every scene.

## 10. What I chose not to do

- **Give Android a `dm_thermal_now`.** It would switch on the iOS cap (60 to 30 only) and also change two gates of the frame step's probes
  (`hle_nvn.c:2410`, `2444`), whose tests (`t_thermal`, `t_fstep`) are not in the export. It is also called per frame at 2444, so it could not be
  a plain binder call. The governor reaches the same function the panel's cap uses instead.
- **A 60 to 30 step at moderate.** Not asked for; the player's cap here is 30 already. `DM_VK_THERMAL_CAP=2` gives 20 from moderate if wanted.
- **Auto-pause.** Pausing does stop nearly all work (`input_android.c:574-586`, `vka_exec.c:980`), but taking the game away from the player needs UI
  and a save-safety story.
- **CPU clock caps as a start criterion** (the overlay's third reading). Upstream's own phone keeps a 69 % cap when cool (`Overlay.java:53`).
- **A panel note and translations.** Follow-ups once `res/` and `SidePanel` can be built.

## 11. Could not determine from the tree

1. `dm/gfx/tests` (`t_thermal`, `t_fstep`), `dm/tools` (the switch table checkers and their tests), `android/app/src/main/res`,
   `android/app/src/ondevice` (Prepare's `PackPolicy`, the manifest), `nxlaunch.c`, `libnxhost.map`, `dm/gfx/*.c` and `dm/gfx/tex`: not in the export.
2. Whether a source file outside the export defines a strong `dm_thermal_now` for Android. The log says no (`thermal -1`).
3. Whether `test_env_switches` accepts a launcher-only switch defined in a new Java file (`DM_OVERLAY` is a precedent in `GameActivity.java:892`).
4. The Fold 7's real status thresholds and how long it takes from status 3 to headroom 0.95 at 20 fps.
5. Whether the Android build compiles (first CI run), and everything about behaviour on the phone.
