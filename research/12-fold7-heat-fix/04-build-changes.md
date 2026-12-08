# Changes for the Banana Native F7 build

> *Corrected 3 Dec 2026:* 2 statements below were overturned by later work; each is marked where it stands.

The F7 build lives on its own branch of this repository (`banana/`: `pins.env`, `picks.tsv`, `patches/`, and the workflow `banana-native-f7.yml`). This file says what that build should take for heat, in order of confidence. The ready pieces are in [banana-f7/](banana-f7/README.md).

**State on 2 December 2026, evening.** The F7 build moved on while this report was written: its build 3 ([banana/README.md](../../banana/README.md), analysis in [banana/research/2026-12-02-build3/](../../banana/research/2026-12-02-build3/README.md)) and patch 0014 now settle every section below.

| Section | State in the F7 build |
|---|---|
| 1. GPU clock floor | **Done another way.** Build 3's patch 0005 makes the floor follow the frame on this kernel: menus, the title and loading go to the governor, and gameplay frames keep the highest clock the system allows. PR 710 was not taken: with `DM_VK_GPU_FLOOR` unset its floor of 0 also sets the automatic floor's top to 0, so frames near the 33.3 ms period would run on the governor alone, the 20 fps trap this section warns about. The heat saving is the same: in gameplay the GPU runs at its cap either way |
| 2. Boot hold | **Not taken.** Its condition is unmet: upstream has not run it on Qualcomm's driver, and Ocarina's 3,469 prewarm keys exceed its 300 s limit. The one-time warm-up by hand stays the way ([03-runner-cool-profile.md](03-runner-cool-profile.md), section 5) |
| 3. Pause Prepare while a game runs | **Not needed for this build.** The launcher starts a shader update by itself only when the pack's library is older than the app's (`MainActivity` and `Ondevice.autoUpdate`); every F7 build's CI checks that all 39 pack-key inputs match the official APK, so that never happens after an F7 update |
| 4. Heat governor | **Launcher part taken** as patch 0014: the notice at a start on a warm phone and the `[nxlaunch] heat at start:` line, unchanged, with `DM_START_HOT` named once by the host so the switch table lists it. **Host part not taken:** the floor is covered by section 1's patch; a held prewarm moves compiles onto the frame path (more skipped draws and pop-in), which build 3's analysis weighed and rejected; and at thermal status 3 every gameplay window was already below 20 fps, so the 20 fps step would lock nothing. *Corrected 3 Dec 2026 (chain D5.4, D5.27, L5.13; [01](01-log-analysis.md), section 8; the 08:05 record in [the Ocarina manifest](../../kit/manifests/oot-switch2.json), `results`):* that holds for the 23:20 session only, which stayed at status 3 throughout with no gameplay window above 17.9 fps. The 08:05 session, whose record was restored on 3 Dec, ran a median 20.7 fps in its last 80 s at status 3 [F7], so there the step would have had a little to hold. The other two reasons stand, and build 4's Automatic settings (patch 0015, off by default and off for tests) now hold 20 fps while the phone is warm |
| 5. Log lines | **Partly done.** Battery temperature, level and charging in the overlay's throttle line (patch 0011, with a new line at each 2 C or plug change); the panel's refresh read live (0010); the heat at start (0014). Still missing: the phone's headroom thresholds at start, a line at every thermal status change, the hardware top clocks beside the caps, the fold state |
| 6. Smaller items | **Frame-rate vote:** both halves are opt-in A/B switches (`DM_VK_FRAME_RATE_COMPAT=1`, `DM_VK_FRAME_RATE_TOUCH=0`, patch 0010), not defaults: at 3-18 fps a lower panel rate makes a late frame wait longer for a refresh. The other three stay as described |

A rule from that build's own notes holds for everything here: a change may touch the host (`dm/gfx/vk_android`, `dm/host`), the launcher and the docs, but not the packer's inputs, or the player has to run Prepare again. Every change below stays inside that rule.

## 1. Take upstream's GPU clock floor default (ready)

**What.** With `DM_VK_GPU_FLOOR` unset, the floor is 0 where it is a KGSL power constraint on a kernel that can only take "highest", unless Keep GPU clock up is on. That is the Fold 7 with Qualcomm's system driver.

**Why.** On this phone our v0.3.54-based build asks for the highest GPU clock in every scene: the driver has no `VK_QCOM_queue_perf_hint`, the fallback is a kernel power constraint, this kernel takes only "highest", and the default is 100. Every pace line of the 1 December log reads `GPU clock floor KGSL 100 % (0)`. Upstream changed the default in one commit two days after v0.3.54, after players reported phones heating at the same frame rate.

**Upstream.** Commit `024b2509d82e4341df886b0f02c477ebdc5e12e2` (29 November 2026), pull request 710, merged into `android` on 30 November 2026; it closes issue 683.

**How.** Either of these, never both:

1. Append the line in [banana-f7/picks-line-pr710.tsv](banana-f7/picks-line-pr710.tsv) to `banana/picks.tsv`. It takes four host and docs paths of the commit and leaves the launcher's part out.
2. If the fetch of `refs/pull/710/head` fails, copy [banana-f7/0004-Banana-Native-F7-GPU-clock-floor-off-by-default-on-host-DCVS.patch](banana-f7/0004-Banana-Native-F7-GPU-clock-floor-off-by-default-on-host-DCVS.patch) into `banana/patches/`. It is the same change as a patch.

**Checked here.** The four files were rebuilt from v0.3.54 and their contents match upstream's byte for byte. The patch applies cleanly to the F7 tree (`git apply --check`, `git am`), patches 0001 to 0003 still apply after it, and both routes give the same tree. Not checked here: the Android compile and upstream's Python checks, which the build's workflow runs.

**The log then shows** `host DCVS: highest clock only, so off unless Keep GPU clock up … is set`, `GPU clock floor (KGSL): 0 % (default governor): 0`, and `GPU clock floor KGSL 0 % (0)` on every pace line.

**Watch for** the game settling at 20 fps after a menu while the pace line shows the GPU clock far below its cap. Upstream documents that trap for other games without a floor. If it shows, Keep GPU clock up for that session is the remedy.

**What it will not do.** It would not have changed the 1 December session: the thermal cap was already at the lowest step and the kernel bounds "highest" by that cap. The saving is on a cool phone, in light and capped scenes. Nobody has measured it in degrees; upstream measured clocks (832 against 342 to 443 MHz at the same 30.1 fps on another Adreno 830 phone, with a different driver and game).

On builds before F7 build 3, `DM_VK_GPU_FLOOR=0` in the game's Extra environment does the same ([03-runner-cool-profile.md](03-runner-cool-profile.md)); build 3 does not need it.

## 2. Finish compiles before play: upstream's boot hold (to pick)

**What.** Upstream's `android` branch now holds the game on a **Compiling shaders** screen, with a Skip button, until the prewarm list is done (`DM_VK_PREPARE`, on by default, up to four compiles at once). The compile work moves in front of the game instead of beside it.

**Why.** On 1 December one compile thread ran for the whole session beside the game and used 29 % of the app's CPU time by the first pause; the list never finished. The same heat is produced either way, but without 3D rendering on top, and the player can let the phone cool before going on.

**State.** Not in our build: no line of our tree reads `DM_VK_PREPARE`. Upstream marks it not yet run on Qualcomm's driver, and a commit of 2 December made one kind of seed compile opt-in because it "stalled a cold Qualcomm run". It touches the host's pipeline code and the launcher.

**How.** Pick it into the F7 build keeping patch 0003's memory gate, and add a cool-down prompt after the hold when the phone is warm. This needs the build session's review export to find the commits; it is not prepared here.

Until then the manual warm-up in [03-runner-cool-profile.md](03-runner-cool-profile.md), section 5, does the same by hand.

## 3. Pause Prepare while a game runs (to pick)

Upstream pull request 655, "android: pause Prepare (:pack) while a game (:game) is running", was merged on 30 November 2026 and is not in our base. Without it a shader update or a code rewrite can run on up to four cores beside the game after an app update; one upstream report shows such a job using 374 CPU-seconds in a 300-second window during play. Pick it with the next build.

Two related gaps in our base, read in its source:

- Heat never pauses that job: from thermal status 3 a step starts with one worker, and only a low battery pauses it. Upstream now pauses it at status 4.
- Settings › System has no "Update shaders automatically" switch; upstream added it later. With it off, no shader job starts by itself after an app update. Pick it together with the pause.

## 4. A heat governor for Android (a patch exists; not yet built or run)

Today the runner on Android only shows heat. Its 30 fps heat cap is iOS code: on Android the hook it reads returns "unknown", so the cap never engages, and at a 30 cap it would do nothing anyway. Nothing warns when a game is started on a hot phone.

[banana-f7/0005-Banana-Native-F7-a-thermal-governor.patch](banana-f7/0005-Banana-Native-F7-a-thermal-governor.patch) adds a governor (14 files, 498 lines added, about 130 of them tests). Its parts:

| Part | Rule | Switch |
|---|---|---|
| A notice at a hot start | With thermal status 2 or more, or headroom 0.85 or more, the launcher shows the readings before the game starts, re-reads them every 2 s and says when the phone has cooled. "Start anyway" is always there: it never blocks | `DM_START_HOT=0` leaves it out |
| A log line at every start | `[nxlaunch] heat at start:` with the readings, notice or not | — |
| GPU clock floor | 0 from thermal status 1 | `DM_VK_THERMAL_FLOOR` |
| Background compiles | one at a time from status 2 | `DM_VK_THERMAL_COMPILE` |
| Prewarm and the optimizer | wait from status 3; compiles a draw is waiting for go on | `DM_VK_THERMAL_SPEC` |
| Frame step | holds 20 fps from status 3 or headroom 1.0, at full game speed, and lets go only below 0.95; the player's own cap is untouched and comes back | `DM_VK_THERMAL_CAP`, `DM_VK_THERMAL_HEADROOM` |
| Calm time | every part ends 30 s after the reading has fallen back, so none flaps | `DM_VK_THERMAL_CALM_S` |
| Off switch, test switch | | `DM_VK_THERMAL=0`; `DM_VK_TEST_THERMAL=<status>` makes it act on a chosen status |

Every change writes one `[vk] thermal governor:` log line, and the pace line carries the state. The kit's log reader still reads pace lines with that addition.

**Checked here.** It applies with `git am` after change 1 (pick or fallback patch). Its policy test (36 checks) and the extended compile-gate test pass with address and undefined-behaviour checks on; the frame-step test passes with stand-ins for the platform layer; the changed native functions type-check against stand-ins. A second pass repeated all of that independently.

**Not checked.** It has not been built for Android: the launcher's Java part has not been through a compiler, and two host files were only checked function by function. It has not run on a phone. The build's workflow is the first real check ([banana-f7/README.md](banana-f7/README.md)).

**What it would and would not have done on 1 December.** The start notice would have shown: status 4, headroom 1.16. The prewarm hold would have stopped the compile thread that ran for the whole session. The 20 fps step would have engaged, to no visible effect at 3 to 5 fps. The one-at-a-time rule would have changed nothing, because short memory had already put compiles in single file. A governor cannot make a phone that starts at status 4 playable; only cooling does. Its use is to keep a session that started cool from sliding into the cuts, and to stop the app adding compile work on a warm phone.

**Known costs.** While prewarm is held, even pipelines that are already in the cache are made when first drawn instead of ahead of time: more pop-in on a hot phone. With the floor part on at status 1, Keep GPU clock up stops working from that status; if the game ever needs that setting, set `DM_VK_THERMAL_FLOOR=3`. A long wait at the start notice with the screen off may end in the launcher's "stopped in the background" message although nothing was running.

**Tuning to expect.** The step values are starting points. On a Galaxy S25 Ultra's thresholds Samsung's light and moderate lines sit at headroom 0.83 and 0.90, and on 1 December thermal status 2 already cost this phone a fifth to nearly two thirds of its GPU clock. So on this phone the governor's cap step (status 3) acts after Samsung has begun cutting. Once the Fold 7's own thresholds are read ([08-proof-plan.md](08-proof-plan.md), section 2), try `DM_VK_THERMAL_CAP=2` and `DM_VK_THERMAL_HEADROOM=0.80`, just under Samsung's light line on that table: they are live switches, no rebuild. *Corrected 3 Dec 2026 (row 4 of the table at the top; [banana/README.md](../../banana/README.md), the patch 0014 row; patches 0014 and 0015 in `banana/patches/`; chain D6.23, C5.3):* no F7 build has these switches, nor `DM_VK_TEST_THERMAL` (section 7, step 2), because the governor's host part was not taken. The headroom marks the F7 builds do have are compiled in at 0.85, with no switch to change them: patch 0014's start notice (`HeatStart.HEADROOM_WARM`) and patch 0015's Automatic settings (`VKAD_WARM_HEADROOM`; its warm state ends after 30 s below 0.80, 0.05 lower). *Corrected 5 Dec 2026 ([the dump of 3 Dec](logs/2026-12-03-thermalservice.txt), lines 33–35; staged RD1, GRD5):* the Fold 7's own light and moderate lines are the S25 Ultra's, 0.8333 (40 °C) and 0.90 (42 °C). Status 2 does not by itself cut the GPU, though: in run E of 4 Dec the GPU cap was 1,200 MHz on 73 of its 89 status-2 five-second lines.

The design, with every risk and the proof steps, is in [banana-f7/thermal-governor-design.md](banana-f7/thermal-governor-design.md).

## 5. Log what the proof needs

The 1 December log could not say whether the phone was charging, what the battery temperature was, or where this phone's thresholds lie. The overlay already holds the first two in memory. Add to the build:

1. Battery temperature, level, plug type and battery current on the five-second pace line, and at every start the minutes since the previous run ended.
2. The phone's headroom thresholds once at start (`AThermal_getThermalHeadroomThresholds`, Android 15 and later).
3. A line at every thermal status change, with its time.
4. The hardware top clocks beside the caps on the pace line.
5. The display size and fold state at each change.

## 6. Smaller items, to test before adopting

| Item | Idea | State |
|---|---|---|
| Frame-rate vote | The runner marks its window as fixed-source (video). Android's compositor spares only default-compatibility game windows from touch boost, and the log's main screen sat at 120 Hz with on-screen controls shown. Vote with the default compatibility and turn touch boost off | Plausible, not shown. Test with a controller first |
| Compile threads | Put the background compile threads in their own performance-hint session marked "prefer power efficiency" | The phone reports the mode; its effect is unproven |
| Honest work reports | In menus every report reads "exactly on target", so the system never sees slack. `DM_VK_ADPF_SPAN=100` with `DM_VK_GPU_FLOOR_PERIOD=33.3` reports the real frame span | An existing switch; A/B it |
| Fewer render passes | The 3D scene had about 660 to 900 render passes a frame, which the log does not tie to mesh draws done through compute (corrected 7 Dec 2026: the passes split for them are about 2.3 % of the passes, chain D18.194) | Upstream's code; follow their work |

## 7. Order

1. Change 1 now: it is one line in `picks.tsv`.
2. Change 4 in the same build or the one after: the patch is ready. Build it, then try it on a cool phone with `DM_VK_TEST_THERMAL=3` in the game's Extra environment to see each part engage. If its Java part does not compile, split the start notice into a patch of its own and ship the host governor first ([banana-f7/README.md](banana-f7/README.md)).
3. Changes 3 and 5 with the build after that: the pick for pull request 655 still has to be written, and the log lines are new code.
4. Change 2 when upstream has run it on Qualcomm's driver, or sooner if the manual warm-up proves tedious.
