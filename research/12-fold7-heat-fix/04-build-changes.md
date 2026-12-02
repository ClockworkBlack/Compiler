# Changes for the Banana Native F7 build

The F7 build lives on its own branch of this repository (`banana/`: `pins.env`, `picks.tsv`, `patches/`, and the workflow `banana-native-f7.yml`). This file says what that build should take for heat, in order of confidence. The two ready pieces are in [banana-f7/](banana-f7).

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

**What it will not do.** It would not have changed the 1 December session: the thermal cap was already at the lowest step and the kernel bounds "highest" by that cap. The saving is on a cool phone, in light and capped scenes. Nobody has measured it in degrees; upstream measured clocks (832 against 342 MHz at the same 30.1 fps on another Adreno 830 phone, with a different driver and game).

Until the build has it, `DM_VK_GPU_FLOOR=0` in the game's Extra environment does the same ([03-runner-cool-profile.md](03-runner-cool-profile.md)).

## 2. Finish compiles before play: upstream's boot hold (to pick)

**What.** Upstream's `android` branch now holds the game on a **Compiling shaders** screen, with a Skip button, until the prewarm list is done (`DM_VK_PREPARE`, on by default, up to four compiles at once). The compile work moves in front of the game instead of beside it.

**Why.** On 1 December one compile thread ran for the whole session beside the game and used 29 % of the app's CPU time by the first pause; the list never finished. The same heat is produced either way, but without 3D rendering on top, and the player can let the phone cool before going on.

**State.** Not in our build: no line of our tree reads `DM_VK_PREPARE`. Upstream marks it not yet run on Qualcomm's driver, and a commit of 2 December made one kind of seed compile opt-in because it "stalled a cold Qualcomm run". It touches the host's pipeline code and the launcher.

**How.** Pick it into the F7 build keeping patch 0003's memory gate, and add a cool-down prompt after the hold when the phone is warm. This needs the build session's review export to find the commits; it is not prepared here.

Until then the manual warm-up in [03-runner-cool-profile.md](03-runner-cool-profile.md), section 5, does the same by hand.

## 3. Pause Prepare while a game runs (to pick)

Upstream pull request 655, "android: pause Prepare (:pack) while a game (:game) is running", was merged on 30 November 2026 and is not in our base. Without it a shader update or a code rewrite can run on up to four cores beside the game after an app update; one upstream report shows such a job using 374 CPU-seconds in a 300-second window during play. Pick it with the next build.

## 4. A heat governor for Android (a patch exists; not yet built or run)

Today the runner on Android only shows heat. Its 30 fps heat cap is iOS code: on Android the hook it reads returns "unknown", so the cap never engages. Nothing warns when a game is started on a hot phone.

A patch for the F7 build was written and host-tested in this session. Its parts:

| Part | Rule | Switch |
|---|---|---|
| A notice at a hot start | With thermal status 2 or more, or headroom 0.85 or more, the launcher shows the readings before the game starts, re-reads them every 2 s and says when the phone has cooled. "Start anyway" is always there | `DM_START_HOT=0` leaves it out |
| A log line at every start | `[nxlaunch] heat at start:` with the readings, notice or not | — |
| GPU clock floor | 0 from thermal status 1 | `DM_VK_THERMAL_FLOOR` |
| Background compiles | one at a time from status 2 | `DM_VK_THERMAL_COMPILE` |
| Prewarm and the optimizer | wait from status 3; compiles a draw is waiting for go on | `DM_VK_THERMAL_SPEC` |
| Frame step | holds 20 fps from status 3 or headroom 1.0, at full game speed; the player's own cap is untouched and comes back | `DM_VK_THERMAL_CAP`, `DM_VK_THERMAL_HEADROOM` |
| Calm time | every part ends 30 s after the reading has fallen back | `DM_VK_THERMAL_CALM_S` |
| Off switch | | `DM_VK_THERMAL=0` |

Every change writes one `[vk] thermal governor:` log line, and the pace line carries the state.

**State.** It adds a host test of its own and extends two of upstream's; those pass on a PC. It has not been built for Android and not been run on a phone. It applies after change 1. The patch and its design notes are being re-checked; they are added to [banana-f7/](banana-f7) when that is done.

**Tuning to expect.** The step values are starting points. On a Galaxy S25 Ultra's thresholds, Samsung's light and moderate lines sit at headroom 0.83 and 0.90, and on 1 December thermal status 2 already cost this phone a fifth to a half of its GPU clock. Once the Fold 7's own thresholds are read ([08-proof-plan.md](08-proof-plan.md), section 2), the notice and the first step should sit below its light line, near 0.80.

**What a governor cannot do.** It cannot make a phone that starts at status 4 playable; only cooling does. Its use is to keep a session that started cool from sliding through status 2 into the cuts, and to stop the app from adding compile work on a warm phone.

## 5. Log what the proof needs

The 1 December log could not say whether the phone was charging, what the battery temperature was, or where this phone's thresholds lie. The overlay already holds the first two in memory. Add to the build:

1. Battery temperature, level, plug type and battery current on the five-second pace line.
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
| Fewer render passes | The 3D scene had about 660 to 690 render passes a frame, tied in the log to mesh draws done through compute | Upstream's code; follow their work |

## 7. Order

1. Change 1 now: it is one line in `picks.tsv`.
2. Changes 3 and 5 with the next build.
3. Change 4 after its re-check, built once and tried with `adb shell cmd thermalservice override-status 3` on a cool phone to see each part engage, then `reset`.
4. Change 2 when upstream has run it on Qualcomm's driver, or sooner if the manual warm-up proves tedious.
