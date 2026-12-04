# Evidence L6: What this repository already said and measured

One research pass gathered these findings and a second, skeptical pass tried to refute each one against its sources. Where the second pass corrected a finding, the corrected wording is shown and the first wording is dropped.

| ID | Finding | Kind | Applies to | Re-check | What it means for the fix |
|---|---|---|---|---|---|
| L6-1 | The kit has `f7 heat log/check/wait` since 2d9a9c0, extended by 5bc1c47 (90 tests pass; HOT, exit 4 on the real log). research/12-fold7-heat-fix/ now exists untracked (01, 03, 07 files) but still lacks the README.md that heat.py:2 and heatlog.py:387 point to, and the root README has no row for it. | read in source | other: this repository's kit | corrected | — |
| L6-2 | No logged session started at status 0 (2, 2, 3, 4: the 23:20 start, unread at first, was read as 3 on 2 December). In the morning run, status 3 came about 17.5 minutes after a status-2 launch (about 10.5 foreground minutes, 4.7 of play), and the GPU was at 1200 MHz when play began. The reports' 10 to 20 minute estimates are untested from cool; clocks fell within 5 minutes of play. | measured | Fold 7 direct | corrected | — |
| L6-3 | At HEAD (5bc1c47) `heat check` passes over USB, judges the GPU cap and takes --headroom and --battery-c. Still open: 0.70 and 35 °C have no rested-phone baseline, and with the frequency list unreadable the GPU top falls back to 1100 MHz, so a 967 MHz cap passes although this phone's top step is 1200 (since fixed: the check now takes the top from the kernel's list, else from the Adreno 830's step table when the cap is one of its steps; `kit/f7kit/heat.py`, `_gpu_top_mhz`). | read in source | other: this repository's kit | corrected | — |
| L6-4 | The bench records thermal status and headroom in every sample but has no rule on a hot start. Its only heat rule (GPU clock at minute 20 under half of minute 1) is not computed in a 10-minute run, cannot fire when minute 1 is already capped, and does not fail the verdict. It samples no clock caps; --cool-to defaults to 0. | read in source | other: this repository's kit | corrected | — |
| L6-5 | The phone reports Android 16 (SDK 36) and driver 512.800.39 (25 Apr 2025), so One UI 9 / Android 17 is not installed. It is on One UI 8.0 or 8.5 (both Android 16), at least two months behind the October 2026 update; the driver date cannot tell which. Read ro.build.version.oneui with `f7 doctor`. *Corrected 3 Dec 2026 ([STATE.md](../../STATE.md), "Read by `f7 doctor` on 2 Dec"; chain D10.1):* read: `f7 doctor` found One UI 8.0 on 2 Dec (firmware F966U1UES5AYJ3, build BP2A.250605.031.A3) [F7]. | measured | Fold 7 direct | corrected | — |
| L6-6 | Only report 06:296 is wrong in direction. Report 11:163 and the manifest A/B are silent about the floor default, so their "off" arm still ran with the KGSL floor at 100 % (v0.3.54 default). The log shows the floor at 100 % in all 26 windows with no DM_ line set; Keep GPU clock up is not printed in the settings line. | read in source | Fold 7 direct | corrected | — |
| L6-7 | At HEAD the log reader reports median fps under 500 draws against 30 and at 500 draws or more against 20, so its "light" class is menus, not light gameplay (the morning record used under 1,000 and 1,500 or more). It has no fps by thermal status. Nothing writes or validates manifest `results`; HEAD has none, two branches hold three. | read in source | other: this repository's kit | corrected | — |
| L6-8 | Cool-down targets disagree (32, 34, 35, 45 °C) and none is tied to thermal status or proven on this phone; `_cool_down` (bench, repeat, ab) starts anyway after 15 minutes. `heat wait` now returns a cooling curve. In the log, headroom fell 0.042 a minute over 137 s; the last half minute showed no further fall, too short to call a floor. | read in source | Fold 7 direct | corrected | — |
| L6-9 | Android offers the real numbers over adb and the kit does not read them: `cmd thermalservice headroom N` (shell only, Android 15 and later), the dump's 'Temperature headroom thresholds:' line, cooling devices, and each sensor's own status. The kit's headroom is (hottest skin − (lowest SEVERE − 30)) / 30 (thermal.py:62-72): Android's formula, without forecast and mixing sensors. None of this is checked on One UI 8. | read in source | Android general | confirmed | Add these reads to `heat check` and `doctor` with the present formula as fallback, and store this phone's per-status thresholds in doctor.json. |
| L6-10 | Cap thresholds (0.85/0.6, 0.85/0.75) are untuned values for GameNative; Banana Native has no heat cap on Android and offers 60, 30, 20, 15. Observed, not thresholds: status 3 at headroom 0.97 to 1.03 (morning, warming), status 4 still held at 1.04 (23:30, cooling). Where each status begins needs the phone's `dumpsys thermalservice`. | read in source | Fold 7 direct | corrected | — |
| L6-11 | Coolers and bypass charging remain unmeasured on a Fold 7 (README.md:43; report 02:180; report 07:307). Samsung's page confirms bypass needs a PD charger of 25 W or more with PPS, a running game and 20 % battery, so it cannot work on a PC's USB port, yet the kit asks for USB (kit/README.md:45). The runner's log holds no battery temperature or plug state. | documented | Samsung One UI general | confirmed | Run heat checks and proof sessions unplugged over wireless adb, add battery temperature and plug state to the runner's overlay log line, and keep cooler and bypass as measured A/B arms. |
| L6-12 | Conventions for kit changes: Python 3.9+, standard library only; one `cmd_<name>(args)` per command returning the exit codes of cli.py:19, registered in `build_parser()` (cli.py:727; heat at 899-907); every step logged through `log.Session`; tests are `unittest` with `FakeAdb` and synthetic fixtures, run by `python -m unittest -v` in kit/tests; CI runs them on Linux, Windows and macOS with Python 3.9 and 3.13. | read in source | other: this repository's kit | confirmed | Follow these in every change: no real log in fixtures, UTF-8 file reads for Windows, injectable sleep and clock for waits, and update kit/README.md's command and exit-code tables. |

## Sources and re-check notes

**L6-1**

- kit/f7kit/heat.py:2 "rules of research/12-fold7-heat-fix: thermal status none, skin headroom at or under 0.70"
- kit/f7kit/heatlog.py:351 "See research/12-fold7-heat-fix/README.md."
- kit/f7kit/cli.py:899 "heat: judge a Banana Native log, check the phone is cool enough to start"
- git show --stat 2d9a9c0 (2 Dec 2026): "kit/f7kit/heatlog.py / 352", "kit/tests/test_heat.py / 169"
- Scratch-copy run 2 Dec 2026: "Ran 86 tests in 9.142s OK"; output kept at banana branch file: L6/heatlog-real.txt: "Heat verdict for [the session log]: HOT" (exit 4)
- Re-check (corrected): True at commit 2d9a9c0: my scratch run gave "Ran 86 tests ... OK", 11 heat tests, verdict HOT, exit 4; cli.py lines match. Out of date now: HEAD is 5bc1c47 (2 Dec 2026 11:58 UTC) with 15 heat tests and 90 kit tests, and research/12-fold7-heat-fix/ exists untracked with three files but no README.md.
  - git log -2 in /home/user/Compiler: "5bc1c47 [Claude] Kit heat: judge the GPU cap, let a USB cable pass, options for the limits, frame rate by scene"
  - ls research/12-fold7-heat-fix at 11:59 UTC: 01-log-analysis.md, 03-runner-cool-profile.md, 07-power-budget.md
  - banana branch file: L6v/heatlog-real-5bc1c47.txt

**L6-2**

- session log:123 "[overlay] throttle red: thermal status 4, headroom 1.16, CPU caps (MHz) 960/3532 1017/4473"
- git show origin/claude/oot-fold7-first-session:kit/manifests/oot-switch2.json (commit b0de0dd; 020f15e before the history rewrite of 2 Dec), results[0].thermal: "thermal status 2 (red dot) 5 s after launch: the phone was already warm"; "status 1-2 for the first 4.7 minutes of play, status 3 (severe, headroom 0.97-1.03) for the last 80 s"
- banana branch file: oot-switch2.other-branch.json:196 "Phone already at thermal status 2 at start: CPU capped near 1.4 GHz, GPU at 525 MHz"
- research/06-switch-2-games-natively-alongside-windows-stack.md:152 "Expect clocks to fall within about 10–15 minutes."
- research/01-windows-pc-games-on-galaxy-z-fold-7.md:331 "Expect throttling after about 10–20 minutes."
- Re-check (corrected): Start statuses 2, 2, 4 confirmed from LOG:123 and both branch manifests (evening run 2 has no reading; morning and evening logs are not available, only their records). But the same morning record says play began about 770 s after launch, about 7 minutes of it in the background, with the GPU at "1200 as play began".
  - git show origin/claude/oot-fold7-first-session:kit/manifests/oot-switch2.json results[0].session.opening_movie: "about 770 s from launch to the start of play, including about 7 minutes in the background"
  - same record, thermal.gpu_clock_mhz: "1200 as play began, 607-967 at status 2, 389-607 at status 3"
  - session log:123

**L6-3**

- kit/f7kit/heat.py:66 "\"charging\": bool(bat.get(\"charging\") or bat.get(\"ac_powered\") or bat.get(\"usb_powered\") or bat.get(\"wireless_powered\"))"
- kit/f7kit/heat.py:120 "return {\"ready\": not wait and not fix, \"cool\": not wait"
- kit/f7kit/heat.py:27 "cat /sys/class/kgsl/kgsl-3d0/gpuclk 2>&1; cat /sys/class/kgsl/kgsl-3d0/max_gpuclk 2>&1"
- kit/f7kit/cli.py:901-906: the only options are action, paths, --table, --json, --out, --max-min
- Scratch-copy run 2 Dec 2026: cool phone with 'USB powered: true' gives "ready: False ... The phone is charging: unplug it"; max_gpuclk 160 MHz gives "ready: True wait: []"
- Banana Native F7 source: android/app/src/main/java/dev/nxnative/android/Overlay.java:48 "headroom >= 0.85 (the PNM-N49 sits at 0.69-0.75 with full clocks)"
- Re-check (corrected): All three defects reproduced at 2d9a9c0 (USB powered gives ready False; GPU cap 160 gives ready True; no threshold options). Commit 5bc1c47 fixes all three: USB is a note, a GPU cap under 85 % waits, --headroom and --battery-c exist. Re-run on an export of 5bc1c47 confirms.
  - git diff 2d9a9c0 5bc1c47 -- kit/f7kit/heat.py: "note.append(\"Powered from a USB port (this cable)"; "wait.append(f\"The GPU clock is capped at {cap} of {top} MHz.\")"
  - the research notes run: "cool, gpu cap 967 (steps unreadable) -> ready True"
  - Banana Native F7 source: android/app/src/main/java/dev/nxnative/android/Overlay.java:48 "the PNM-N49 sits at 0.69-0.75 with full clocks"

**L6-4**

- kit/f7kit/stats.py:104-105 "if thermal.get(\"gpu_fail\"): reasons.append(\"thermal fail: GPU clock at minute 20 under half of minute 1\")"
- kit/f7kit/bench.py:504 "m20 = [v for t, v in gpu if 19 * 60 <= t <= 21 * 60]"
- kit/f7kit/bench.py:54 "echo \"$p $(cat $p/scaling_cur_freq 2>&1)\"" (no scaling_max_freq, no max_gpuclk in the sample script)
- kit/f7kit/cli.py:796 "b.add_argument(\"--cool-to\", type=float, default=0.0,"
- Scratch-copy run 2 Dec 2026: stats.verdict with gpu_fail True returns "{'pass': True, 'reasons': ['thermal fail: GPU clock at minute 20 under half of minute 1', 'median at target, ...']}"
- session log:484 "thermal 4, headroom 1.13; CPU MHz 960/960 1017/1017; GPU MHz 160/160"
- Re-check (corrected): Code facts confirmed and unchanged at HEAD: stats.verdict adds the thermal reason without failing (reproduced: pass True), gpu_fail needs samples at minutes 19 to 21, bench --cool-to defaults to 0, samples have no clock caps. Overstated: the bench does record thermal_status and headroom_approx per sample and skin_start_c, thermal_status_max in the summary.
  - kit/f7kit/bench.py:145-146 "\"thermal_status\": th.get(\"status\")", "\"headroom_approx\""; :508-512 "skin_start_c", "thermal_status_max"
  - kit/f7kit/stats.py:103-105
  - edge2.py run on 5bc1c47: "{'pass': True, 'reasons': ['thermal fail: GPU clock at minute 20 under half of minute 1', ...]}"

**L6-5**

- session log:53 "device samsung SM-F966U1, Android 16 (SDK 36), arm64-v8a"
- session log:47 "Driver Build: 4316f069ec, I2417731fa9, 1745604389 Date: 04/25/25 ... version 0x80320027"
- research/08-claude-build-plan-fold7-runtime-layer.md:17 "The phone is now on **Android 17 / One UI 9**"
- research/11-claude-fact-check-of-gemini-f7rk-unified.md:7 "Device: SM-F966U1, 16 GB, One UI 9 / Android 17, bare phone with no cooler, no root."
- research/07-closing-open-challenges-banana-anka.md:30 "The Fold 7's stock driver is most likely `0x80320040` (512.800.64)"
- https://developer.android.com/guide/topics/manifest/uses-sdk-element (read 2 Dec 2026): table rows "Android 17 / 37 / CINNAMON_BUN", "Android 16 / 36 / BAKLAVA"
- Re-check (corrected): Quotes confirmed (report 08:17, 11:7, README.md:56 and :58, LOG:53, LOG:47); 0x80320027 decodes to 512.800.39; Android's table gives 16 = API 36, 17 = API 37. The "early One UI 8" inference fails: One UI 8.5 is also Android 16 and lists the Fold 7; One UI 9 reached US Fold 7 units about 5 Oct 2026.
  - https://9to5google.com/2026/05/06/samsung-galaxy-one-ui-8-5-stable-update-list/ (6 May 2026): "The update, like One UI 8.0, is still based on Android 16"
  - https://www.androidheadlines.com/2026/10/galaxy-z-fold-7-and-z-flip-7-owners-in-the-us-are-now-getting-android-17-and-one-ui-9.html (5 Oct 2026): "That includes both carrier-locked and factory-unlocked models."
  - https://developer.android.com/guide/topics/manifest/uses-sdk-element (fetched 2 Dec 2026): "Android 17 / 37 / CINNAMON_BUN", "Android 16 / 36 / BAKLAVA"

**L6-6**

- research/06-switch-2-games-natively-alongside-windows-stack.md:296 "Banana's \"Keep GPU clock up\" (opt-in) and a 30 fps cap help thermals."
- research/11-claude-fact-check-of-gemini-f7rk-unified.md:163 "\"Keep GPU clock up\" only while thermal headroom is below the threshold"
- Banana Native F7 source: docs/env_switches.tsv:478 "at the cost of a higher GPU clock in menus for every game (heat)"
- Banana Native F7 source: docs/env_switches.tsv:555 "DM_VK_GPU_FLOOR ... `=<pct>` (Android, live, default 100) the GPU clock floor"
- session log:60 "[adv] none: no Advanced row is set and no DM_ line of env.txt or Extra environment"; :147 "host DCVS: highest clock only"; :484 "GPU clock floor KGSL 100 % (0)"
- kit/manifests/templates/switch2-runner.json:26 "it trades heat for steadier frames"
- Re-check (corrected): Report 06:296 says Keep GPU clock up helps thermals; the runner's table (env_switches.tsv:478) says it costs heat; DM_VK_GPU_FLOOR default 100 (:555); 26 of 26 pace lines read "KGSL 100 % (0)". Stretches: the manifest A/B note already says "at the cost of heat" and never mentions the floor; LOG:58 does not list the setting, so "unset" is inferred from absence.
  - kit/manifests/oot-switch2.json:99 "...a GPU clock of 1036 MHz instead of 864, at the cost of heat."
  - Banana Native F7 source: docs/env_switches.tsv:478 "at the cost of a higher GPU clock in menus for every game (heat)"; :555 "(Android, live, default 100)"
  - session log:58 settings line (no Keep GPU clock up item); :60 "[adv] none"

**L6-7**

- kit/f7kit/heatlog.py:27 "GPU_TOP_MHZ = {\"Adreno (TM) 830\": 1100}   # the highest clock seen in the runner's logs for this GPU"
- git show origin/claude/oot-fold7-first-session:kit/manifests/oot-switch2.json results[0].thermal.gpu_clock_mhz: "1200 as play began, 607-967 at status 2, 389-607 at status 3"
- kit/f7kit/cli.py:697-700 "reports.append({\"file\": path, \"report\": rep, \"pace\": parsed[\"pace\"]})" then "_print_json(reports)"; scratch run 2 Dec 2026: 28 env entries, 9 with storage paths
- kit/f7kit/manifest.py:70-71 "def validate(m: Dict)" "Problems that would break a launch or a bench" (no check of results)
- kit/manifests/oot-switch2.json:159 "\"results\": []"
- kit/README.md:47 "Keep what wins in the game's manifest, and put the numbers in its `results`."
- Re-check (corrected): At 2d9a9c0 all parts hold (28 env entries, 9 paths, by my run). At HEAD two are fixed: fps medians against 30 and 20 exist, and path-valued env lines are dropped (19 entries, none a path). Still true at HEAD: no fps by thermal status, GPU top 1100, results never written or validated, HEAD results [] against 1 and 2 results on two branches.
  - git show 5bc1c47:kit/f7kit/heatlog.py: "HEAVY_DRAWS = 500", "TARGET_LIGHT_FPS, TARGET_HEAVY_FPS = 30.0, 20.0"
  - heatlog-real-5bc1c47.txt: "Median frame rate: menus and light scenes 30.0 fps (11 windows), 3D scenes 3.5 fps (15 windows)"
  - kit/manifests/oot-switch2.json:159 "\"results\": []"; kit/f7kit/manifest.py:70-111

**L6-8**

- research/03-running-recompiled-ports-and-open-questions.md:219 "10-minute cool-down to a battery temperature ≤ 32 °C between runs"
- research/06-switch-2-games-natively-alongside-windows-stack.md:373 "3 runs per cell, with a 10-minute cool-down to under 35 °C"
- kit/f7kit/cli.py:809 "rp.add_argument(\"--cool-to\", type=float, default=34.0"
- kit/f7kit/cli.py:329 "still at {t:.1f} C after {max_min:g} min: starting anyway (runs will not be equal)"
- research/08-claude-build-plan-fold7-runtime-layer.md:199 "fixed 45 °C start"
- `f7 heat log` on the session log (scratch run 2 Dec 2026): "Headroom: 1.13 first, 1.05 last, 1.04 to 1.13 over 26 windows, -0.042 a minute"; pace lines at log lines 1444, 1464, 1518, 1546, 1574, 1590 read headroom 1.05, 1.05, 1.05, 1.05, 1.04, 1.05
- Re-check (corrected): The five different cool-down numbers and `_cool_down` starting anyway after 15 minutes are confirmed and unchanged at HEAD. Slope -0.042 a minute recomputed (-0.0423). Two parts fail: `heat wait` logged a timestamped point per poll even at 2d9a9c0 and returns minutes and a curve at HEAD; "flat" rests on the last 6 windows (about 30 s), during which the phone was unfolded.
  - git diff 2d9a9c0 5bc1c47 -- kit/f7kit/heat.py: "return {..., \"minutes\": point[\"min\"], \"curve\": curve}"
  - kit/f7kit/log.py:97 "rec = {\"t\": _now(), \"seq\": self._seq, \"type\": rtype}"
  - session log:1469 "swapchain 1968x2184" between the pace lines at 1464 and 1518

**L6-9**

- https://android.googlesource.com/platform/frameworks/base/+/refs/heads/android16-release/services/core/java/com/android/server/power/ThermalManagerService.java (read 2 Dec 2026): "headroom FORECAST_SECONDS" "gets the thermal headroom forecast in specified seconds"; "Only shell is allowed to call thermalservice shell commands"; "pw.println(\"Temperature headroom thresholds:\");"; "private static final float DEGREES_BETWEEN_ZERO_AND_ONE = 30.0f;"
- Same file on refs/heads/android15-release (read 2 Dec 2026): "case \"headroom\": return runHeadroom();"; on refs/heads/android14-release the shell help lists only "override-status STATUS" and "reset"
- kit/f7kit/thermal.py:71-72 "zero = severe_c - DEGREES_BETWEEN_ZERO_AND_ONE" "return max(0.0, (skin_c - zero) / DEGREES_BETWEEN_ZERO_AND_ONE)"
- kit/f7kit/thermal.py:63-64 "vals = [v[\"severe\"] for v in parsed.get(\"thresholds\", {}).values() if v.get(\"type\") == \"skin\" and v.get(\"severe\")]" "return min(vals) if vals else None"
- https://developer.android.com/reference/android/os/PowerManager (read 2 Dec 2026): "A value of 1.0 indicates that the device is (or will be) throttled at THERMAL_STATUS_SEVERE."
- Re-check (confirmed): Fetched android15-release ThermalManagerService.java today: `case "headroom": return runHeadroom();`, "Headroom in N seconds", shell-or-root only, "Temperature headroom thresholds:" behind a flag. Saved android13 to 16 copies: headroom command in 15 and 16 only, 30-degree scale in all. thermal.py formula as described. Note: at HEAD `heat check` already runs `cmd thermalservice headroom 10`; thresholds, cooling devices and per-sensor status are still unread.
  - https://android.googlesource.com/platform/frameworks/base/+/refs/heads/android15-release/services/core/java/com/android/server/power/ThermalManagerService.java (fetched 2 Dec 2026): "pw.println(\"Headroom in \" + forecastSecs + \" seconds: \" + headroom);"
  - kit/f7kit/thermal.py:62-72
  - git show 5bc1c47:kit/f7kit/heat.py: "echo @@HEADROOM; cmd thermalservice headroom 10 2>&1; "

**L6-10**

- research/07-closing-open-challenges-banana-anka.md:296 "If it is above 0.85, drop the cap 30 → 24 and Draw distance one step. If it is below 0.6 for 60 s, restore. These thresholds are a starting point **[E]**."
- kit/gamenative/patches/0001-Power-control-pace-adaptive-caps-on-refresh-divisors.patch:205 "const val THERMAL_STEP_HEADROOM = 0.85f"; :208 "const val THERMAL_PROBE_BLOCK_HEADROOM = 0.75f"
- Banana Native F7 source: docs/env_switches.tsv:460 "DM_THERMAL_CAP ... holds the frame step at 30 fps while iOS reports a serious or critical thermal state"
- kit/manifests/templates/switch2-runner.json:25 "40, 45 and 24 are not valid there"
- Scratch-copy run 2 Dec 2026: ladder.ladder_for(30, 120) returns [30, 24, 20]; replay at headroom 1.10 and 4 fps steps 30→24 at 19 s, 24→20 at 49 s, then stops
- git show origin/claude/oot-fold7-first-session:kit/manifests/oot-switch2.json: "status 3 (severe, headroom 0.97-1.03)"; session log line 1574 "thermal 4, headroom 1.04"
- Re-check (corrected): Confirmed: report 07:296 thresholds, patch 0001's 0.85 and 0.75, no Android heat cap in the runner (hle_nvn.c: "Thermal cap (iOS)", weak dm_thermal_now returns -1), caps {0, 60, 30, 20, 15} in Prefs.java, ladder [30, 24, 20]. The "first Fold 7 points" are not thresholds: the 23:30 log shows only a cooling phone at status 4 throughout.
  - Banana Native F7 source: dm/gfx/nvn/hle_nvn.c:2043 "__attribute__((weak)) int dm_thermal_now(void) { return -1; }   // Default (Mac); overridden by iOS front_ios.m"
  - Banana Native F7 source: android/app/src/main/java/dev/nxnative/android/Prefs.java: "static final int[] FPS_CAPS = {0, 60, 30, 20, 15};"
  - my recount of the 26 pace windows: thermal 4 in all, headroom 1.13 down to 1.04

**L6-11**

- README.md:43 "A clip-on cooler helps a lot / 01 / 02, 03 / Plausible, but no Fold 7 measurements were found"
- research/07-closing-open-challenges-banana-anka.md:307 "No Fold-specific data exists; test a clip-on Peltier cooler on the cover side **[U]**."
- https://www.samsung.com/au/support/apps-services/pause-usb-pd-power-delivery-charging-when-gaming-feature-on-your-galaxy-device/ ("Last Update date : Mar 23. 2024", read 2 Dec 2026): "operates only when a PD charger (25W or higher, with Programmable Power Supply support) is connected, a game is running, and the battery holds a charge of 20% or more."
- kit/README.md:45 "the connection (USB, not Wi-Fi) and the charger state first"
- Session log session log: a search for battery, charging, plugged, temperature and °C finds no line (2 Dec 2026)
- Banana Native F7 source: android/app/src/main/java/dev/nxnative/android/Overlay.java:330 "[overlay] throttle %s: thermal status %d, headroom %.2f, CPU caps (MHz)%s" (battery read at :160-171 but not logged)
- Re-check (confirmed): README.md:43, report 02:180 and 07:307 quoted correctly. Samsung's page (last updated 23 Mar 2024) has the exact quote; it also says "Support for this function varies by model" and predates the Fold 7. kit/README.md:45 says "USB, not Wi-Fi". The log has no battery, charging or temperature line; Overlay.java reads them but its logged line omits them.
  - https://www.samsung.com/au/support/apps-services/pause-usb-pd-power-delivery-charging-when-gaming-feature-on-your-galaxy-device/ ("Last Update date : Mar 23. 2024", fetched 2 Dec 2026): "Support for this function varies by model."
  - kit/README.md:45
  - Banana Native F7 source: android/app/src/main/java/dev/nxnative/android/Overlay.java:160-171 and :330

**L6-12**

- kit/f7kit/__init__.py:3 "Standard library only, so it runs on any PC with Python 3.9+ and adb."
- kit/f7kit/cli.py:19 "EXIT_OK, EXIT_ERROR, EXIT_USAGE, EXIT_DEVICE, EXIT_FAIL, EXIT_INTERRUPTED = 0, 1, 2, 3, 4, 130"
- kit/f7kit/cli.py:907 "ht.set_defaults(func=cmd_heat)"; :950 "s = log.Session(args.cmd, argv if argv is not None else sys.argv[1:], root=args.log_dir"
- kit/tests/helpers.py:85-86 "class FakeAdb:" "Answers adb shell commands from a table of (substring, output)."
- .github/workflows/kit-tests.yml:21-22 "os: [ubuntu-latest, windows-latest, macos-latest]" "python: [\"3.9\", \"3.13\"]"; :39 "run: python -m unittest -v"; :41 "run: python kit/f7.py validate"
- kit/README.md:156 "Game files, dumps, keys, generated code and caches never go into this repository; bench results (numbers) may."
- Re-check (confirmed): Read each cited file: standard library only (__init__.py:3), exit codes cli.py:19, cmd_<name> functions, build_parser at 727, log.Session in main, unittest with FakeAdb (no pytest anywhere in kit/tests), CI matrix of three systems with Python 3.9 and 3.13 running `python -m unittest -v` and `f7.py validate`. At HEAD the heat parser block is cli.py:903-916.
  - .github/workflows/kit-tests.yml:21-22, :39, :41
  - kit/f7kit/cli.py:19, :727, :933
  - kit/tests/helpers.py:85-86

## Found by the re-check

- The repository moved during this check: commit 5bc1c47 (2 Dec 2026 11:58 UTC) already fixes heat check's USB and GPU-cap defects, adds --headroom, --battery-c, a cooling curve and fps against 30/20. Plan kit work from HEAD, not from 2d9a9c0. Source: git log, git diff 2d9a9c0 5bc1c47.
- One UI 8.5 is also Android 16 and covers the Fold 7, so SDK 36 means One UI 8.0 or 8.5, not specifically early One UI 8. Source: 9to5google, 6 May 2026: "The update, like One UI 8.0, is still based on Android 16".
- Morning record: the GPU was at 1200 MHz when play began, 12.8 minutes after a status-2 launch that included about 7 minutes in the background. A lead that a status-2 phone can regain full GPU clock in minutes; not a measurement. Source: first-session branch manifest, results[0].
- At HEAD `heat log` calls windows under 500 draws "light" and tests them against 30 fps. Those are menus; the manifest's light-scene target is about gameplay (under 1,000 draws in the morning record). A session could pass the 30 target on menus alone. Source: heatlog.py HEAVY_DRAWS = 500.
- Observed status and headroom do not fit one sensor and threshold: status 3 at headroom 0.97, status 4 at 1.04 while cooling. With the S25 Ultra numbers (severe 45, critical 47) critical would begin at 1.067. The HAL may hold a status while cooling, or use several skin sensors. Source: pace lines; AOSP status code.

## Open questions

- What are this phone's skin thresholds, idle headroom and battery temperature when rested? No doctor.json, bench run or heat check from the phone exists in the repository; `f7 doctor` and `f7 heat check --json` answer it.
- Can the adb shell user read /sys/class/kgsl/kgsl-3d0/gpuclk, max_gpuclk and the battery current file on this firmware? The app can; adb is unchecked.
- Does `adb shell cmd thermalservice headroom 0` answer on One UI 8, and does `dumpsys thermalservice` end with 'Temperature headroom thresholds:'? Read in AOSP only.
- How many minutes from status 4, 3 and 2 to ready, for folded in case, unfolded bare, desk fan and cooler? Nothing in the repository or the logs measures it.
- Was the phone charging, in a case, or just restarted before the 23:30 run? The log has no battery line; 625 MiB of swap at start (against 6.2 to 8.5 GB earlier that day) fits a restart or cleared apps.
- Which firmware build and One UI version is installed? The driver (512.800.39, 25 Apr 2025) points to early One UI 8 firmware; whether an update would help or hurt heat is unknown.
- How fast does the phone heat from a cool start with the GPU floor off? Rough inference from the morning record (status 2 to 3 in 4.7 minutes of play) says a cool start alone may not last 30 minutes.
- Does Samsung treat dev.nxnative.android.f7 as a game (Game Booster, Pause USB PD)? The source export has no AndroidManifest.xml; doctor probes game mode only for app.gamenative.
- The task brief says the session lasted about 4.5 minutes; the log's own clocks say about 150 s (last pace line at 149.2 s, audio line 'at 149.7 s' at log line 1593). Which figure goes into the report?
- Three branches hold different versions of kit/manifests/oot-switch2.json and README.md; which branch receives the heat research and the merged results?
