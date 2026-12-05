# Report 12 (Claude): fixing heat on the Galaxy Z Fold 7 for Banana Native and other game runners

> *Corrected 3 Dec 2026:* 9 statements below were overturned by later work; each is marked where it stands.

Author: Claude (Anthropic), 2 December 2026. The request was a fix for the Fold 7 (SM-F966U1) heating up when gaming, above all with Banana Native running Ocarina of Time (Switch 2), with a session log attached.

Method: the log was read line by line; the runner's source was read (our F7 build's patched tree and upstream's current documentation); seventeen research angles were worked through, eleven of them on the web; a second, skeptical pass re-checked every angle's findings against their sources; and four reviewers then read the finished folder and tested the kit tool. Section 10 has the counts. The evidence, with quotes and dates, is in [evidence/](evidence/README.md).

Status: nothing in this folder has yet been measured on the Fold 7 from a cool start. No session on this phone has started cool. [08-proof-plan.md](08-proof-plan.md) lists the runs that settle it. *Corrected 5 Dec 2026:* runs A (bare) and E (with the cooler) of 4 Dec started cool, from headroom 0.70 and 0.60 ([run A's notes](logs/2026-12-04-run-a-notes.md), [run E's](logs/2026-12-04-run-e-notes.md)); their readings are staged in [chain-inbox](../../chain-inbox/2026-12-04-fold7-runs/README.md), not yet in this folder's reports.

## 1. Bottom line

1. **The log of 1 December measured a hot phone, not the game.** Android's thermal status was 4 (critical) before the first frame was drawn and for all 150 seconds. Samsung had cut the GPU to 160–222 MHz of its 1,200 MHz and the CPU to about a quarter of its top clock. The 3 to 5 fps follows from those clocks.
2. **No recorded start that day was cool**: thermal status 2 in the morning, then 2 at 22:23, 3 at 23:20 and 4 at 23:30. The first rule of the fix is a start check: thermal status 0, headroom 0.70 or less, the GPU allowed its full 1,200 MHz, battery at 35 °C or less, and no CPU cap below Samsung's usual ceiling for the app ([02-start-cool-checklist.md](02-start-cool-checklist.md)).
3. **The phone's body is the hard limit.** The Fold 7 has no vapor chamber and sheds an estimated 3 to 4 W; the chip can make 14 to 17 W. On Samsung phones with this chip the clock cuts start at a skin temperature near 40 °C. Thermal status 2 already cost this phone a fifth to nearly two thirds of its GPU clock. The targets need status 0 or 1 for the whole session ([07-power-budget.md](07-power-budget.md)).
4. **The runner adds heat it can avoid, and two settings should remove much of it** (unmeasured on this phone). Our builds before F7 build 3 ask for the GPU's highest clock in every scene (upstream turned that default off two days after v0.3.54; build 3 makes the floor follow the frame), and every build compiles pipelines in the background beside the game until its list is done. Two text lines (one on build 3 or later) and a one-off warm-up deal with both ([03-runner-cool-profile.md](03-runner-cool-profile.md)). Turning the clock floor off is a trade: in a scene right at the limit the game may settle at 20 fps where the floor held 30.
5. **Outdoors the game also has to do less work.** Cap 20 before open areas and Draw distance Medium; Keep cave walls stays on unless 20 fps is not held. On this chip open areas reach about 20 fps even in a fan-cooled handheld.
6. **Outdoors it will probably also need moving air or a cooler.** The estimate for a 20 fps cap outdoors is 3.6 to 5.6 W against a 3 to 4 W budget. A Galaxy Z Fold 8, the Fold 7's successor with the same kind of cooling and a newer chip, reached thermal status 2 within two minutes of a forest route from a cool start on a sibling runner; it still held 29 to 30 fps there with reduced settings ([06-cooling-and-charging.md](06-cooling-and-charging.md)).
7. **No Samsung setting lifts the limits, and none should be raised.** Thermal Guardian moves a threshold by 2 °C at most; the phone was about 4 °C past the severe line in its first five-second summary (headroom 1.13; this assumes Samsung keeps Android's scale of 3 °C per 0.1 of headroom). *Corrected 3 Dec 2026 (chain L5.19, which replaces L5.7; D5.15, C5.11; [05](05-samsung-settings.md), section 3):* the 2 °C and the 4 °C are on different lines: Thermal Guardian moves Samsung's own throttling threshold, not Android's skin line, so the one cannot be set against the other, and nobody has measured what it does to the clocks. The point stands: no setting is known to lift Samsung's limits without root. Useful Samsung settings are few: play unplugged, mid brightness, restart before a session ([05-samsung-settings.md](05-samsung-settings.md)).
8. **Five changes were weighed for our build, and F7 builds 3 and 4 settle them** ([04-build-changes.md](04-build-changes.md), "State on 2 December"): the GPU clock floor now follows the frame (patch 0005, in place of upstream's floor default); the heat governor's start notice is in (patch 0014), its step to 20 fps and held compiles are not; battery temperature and charging are in the overlay's line (patch 0011); upstream's pause of Prepare (pull request 655) is not needed, and its hold that finishes compiles before play is not taken. Neither build has a log from the phone yet.
9. **Honest targets.** 30 fps in light scenes for 30 minutes: likely from a cool start without accessories, unproven. 20 fps outdoors for 30 minutes: expected only with the work cuts plus airflow or a cooler; unproven. 30 fps outdoors: not on the bare phone as the scene is rendered today; unknown with a cooler.
10. **Proof is one log per step.** The runner's own log carries thermal status, headroom, clocks and frame rates (not yet battery temperature or the plug state). `python3 kit/f7.py heat log <file>`, run on a computer or in a Claude session given the shared log, reads it and prints a verdict.

## 2. What happened on 1 December

| Session | Start | During play | GPU clock allowed | Frame rate |
|---|---|---|---|---|
| 08:05, official v0.3.54 | status 2 | status 1–2 for 4.7 minutes of play, then 3 | 1,200 MHz as play began; 607–967 at status 2; 389–607 at status 3 | light scenes 29.7 fps; open scenes 17.7 |
| 22:23, F7 build, first save load | status 2, headroom 0.89 | status 2; closed by Android for memory during the save load. *Corrected 3 Dec 2026 (chain D5.12; [01](01-log-analysis.md), section 8):* Android closed it during that first save load from an empty pipeline cache, after one 35.7 s frame, once the app had gone to the background (1,554 MiB available, 2,324 MiB of the game in swap; no crash or GPU-hang line). That memory was the cause is [inferred] | 443–660 MHz | menus 29.9 |
| 23:20, F7 build | status 3, headroom 1.00 | status 3 throughout | 443–660 MHz (607 at most in play) | menus 30; light scenes 15.0; open scenes 8.6 |
| 23:30, F7 build (the attached log) | status 4, headroom 1.16 | status 4 throughout | 160–222 MHz | menus 28–30; 3D scene 3–5 |

In the 23:30 session the frame time in 3D equalled the GPU's busy time: 285 to 305 ms a frame at 160 MHz. Scaled to full clock that is about 40 ms, about 20 fps. *Corrected 5 Dec 2026 ([01](01-log-analysis.md), section 5; report 13's error-bars-25 and -26):* the log cannot give that figure: its heavy windows scale to 28–64 ms at full clock (16–36 fps), 38–47 ms if the clock reading lags one window. On 4 Dec, with every clock at its top, the village view took 48.5 ms of GPU a frame and ran 11–12 fps, held back by the driver's CPU-side recording ([staged](../../chain-inbox/2026-12-04-grading/README.md), GRD4). Headroom fell from 1.13 to 1.05 in two minutes while the game ran throttled and was flat for the last 26 seconds, which is too short to say it had stopped. Playing on did not bring the phone out of status 4 in this session; how fast it cools with the game closed is not yet measured. Near the end the phone was unfolded; nothing changed in 20 seconds.

The full reading, with every five-second summary, is in [01-log-analysis.md](01-log-analysis.md).

## 3. Where the heat comes from

| # | Source | Evidence | Kind |
|---|---|---|---|
| 1 | **The start state.** The phone was hot before the game ran. What heated it is not in the log; the day's pattern is back-to-back test runs, each with a compile burst, on a phone with its memory full. Android's own work after an app install lasts seconds and stock Android holds its background jobs back on a hot phone, so it is an unlikely cause (Samsung's changes to those rules are unknown) | Status 2, 2, 3, 4 at four starts | measured on this phone; the cause is inferred |
| 2 | **The body.** No vapor chamber; heat stays in the top of the camera-side half; reviewers measured 45 to 67 % of first-loop speed after 20 minutes from a cool start, 22 % once in a warmer room | Two teardowns, Samsung's own statement, six reviews | measured by others, re-checked |
| 3 | **Samsung's policy.** Its heat manager caps CPU and GPU from skin temperature, early: about 40 °C on same-chip phones. It also appears to hold this app's CPU near 2.0 GHz even on a cool phone | The log's cap pairs are rows of a table in Samsung's kernel source; a Galaxy S25+ logged 1,996 / 1,958 MHz at thermal status 0 | read in source; thresholds and the cool-phone ceiling come from S25 models, not this phone. *Corrected 3 Dec 2026 ([the Ocarina manifest](../../kit/manifests/oot-switch2.json), `results`, 2 Dec; [STATE.md](../STATE.md), "The phone"):* this phone has since shown 1,996 / 1,958 MHz at thermal status 0 (build 4, 2 Dec, headroom 0.82, a warm start, with brief 2,227 / 2,246), and `f7 doctor` read its skin sensor's SEVERE threshold, 45.0 °C; the light and moderate lines and a rested phone's ceiling are still unread |
| 4 | **Background compiles.** One compile thread used 29 % of the app's CPU time by the first pause and ran for the whole session; 1,930 of 3,469 pipelines were made | The log | measured on this phone |
| 5 | **Short memory.** 4.4 GiB available at the start; 7.6 GiB (7,818 MiB) pushed into compressed swap in about two minutes (from the first frame to 131 s). With under 4,608 MiB available our build compiles one pipeline at a time, which stretched the compiles across the session | The log; our patch 0003 | measured on this phone |
| 6 | **The GPU clock floor.** Our build asks for the highest clock in every scene. It changed nothing on 1 December, when the cap was already at the bottom, and it only matters on a cool phone. Upstream measured 832 against 342 to 443 MHz at the same 30 fps on another phone with this GPU | Our source; upstream's pull request 710 | read in source; not measured on the Fold 7 |
| 7 | **No heat governor on Android.** The runner shows a coloured dot; its 30 fps heat cap is iOS-only. Nothing warns at a hot start or slows down as the phone warms | Our source | read in source |
| 8 | **Scene work.** About 660 to 900 render passes a frame in the 3D scene with Keep cave walls on (1,370 to 1,819 begin, end and clear calls); those calls took over half of one host thread | The log | measured on this phone |
| 9 | **Charging, case, room.** Unknown for these sessions: the log records none of them | — | not known |

## 4. The fix, in order

Do the steps in this order. Each later step assumes the earlier ones.

| Step | What | Needs | File |
|---|---|---|---|
| A | **Start cool.** Unplugged, case off, phone restarted, cooled with the game closed. Start only when the start check passes. Never test back to back | nothing | [02](02-start-cool-checklist.md) |
| B | **Lines in the game's Extra environment**: `DM_VK_PREWARM=0` until the warm-up of step D is done, and, only on the official app or an F7 build before build 3, `DM_VK_GPU_FLOOR=0` for good (build 3's floor already follows the frame) | nothing | [03](03-runner-cool-profile.md), sections 1 and 2 |
| C | **In the game** (the in-game panel): cap 20 before open areas, Draw distance Medium with Fog at the cut. Keep cave walls: leave on; turn it off in open fields only if 20 fps is not held (rocks and trees can then blink out, also in Hyrule Field). On the game's page, leave Keep GPU clock up off (Performance › Speed; off is the default) | nothing | [03](03-runner-cool-profile.md), section 3 |
| D | **Warm up once per install.** On a cool phone, with the `DM_VK_PREWARM=0` line taken out, let the pipeline compiles finish at the title screen (expect several starts), then cool again before playing. Put the line back only if compile lines still appear afterwards | half an hour, once | [03](03-runner-cool-profile.md), section 5 |
| E | **Posture and room**: open on a stand with a separate controller, hands off the camera-side half, coolest room, brightness near the middle | a stand | [06](06-cooling-and-charging.md) |
| F | **Air**: a desk fan across the open phone, or a magnetic Peltier cooler by the camera bar in its low mode, powered from the wall | a fan or a cooler | [06](06-cooling-and-charging.md), section 5 |
| G | **Build**: use F7 build 3 or later. It has the floor that follows the frame (patch 0005), the notice at a hot start (0014), and battery temperature and charging in the overlay's line (0011). Upstream's floor default (pull request 710), the Prepare pause (pull request 655), the compile hold and the governor's host part are not taken, each for a reason given there | F7 build 3 or 4 (built; no log from the phone yet). *Corrected 3 Dec 2026 ([the Ocarina manifest](../../kit/manifests/oot-switch2.json), `results`, 2 Dec):* build 4 (`3924821d`) ran once, on 2 Dec with Automatic settings off: a warm start, read for heat only, its log not stored; build 3 by itself still has no log | [04](04-build-changes.md), "State on 2 December" |
| H | **Measure** each step with one logged session and keep what passes | the log; a computer or a Claude session for the verdict | [08](08-proof-plan.md) |

Steps A to C cost nothing and can be tried tonight; D costs half an hour once. A alone would have changed the 23:30 session more than everything else together.

How to read the start check. Start the game and stop at the title screen. Open the in-game panel (the phone's Back, or a swipe in from the right edge) and turn on Controls › Show the log over the game. Every five seconds the runner writes a line that ends with `thermal N, headroom H; CPU MHz …; GPU MHz now/cap`. Go when it reads `thermal 0`, a headroom of 0.70 or less and a second `GPU MHz` number of 1200, and the overlay shows the battery at 35 °C or less and no CPU line whose first number is below 2.0. Otherwise stop the game and wait.

- **Thermal status** is Android's heat level, from 0 (none) to 4 (critical).
- **Headroom** is Android's skin-temperature gauge: 1.0 is where severe throttling starts, and 0.1 is about 3 °C.
- The overlay's CPU lines are expected to read `2.0/3.5` and `2.0/4.5 GHz` on a cool phone, because Samsung appears to hold this app near 2.0 GHz (seen on a Galaxy S25+, not yet on this phone; higher first numbers are also fine). *Corrected 3 Dec 2026 ([the Ocarina manifest](../../kit/manifests/oot-switch2.json), `results`, 2 Dec):* seen on this phone too: build 4's session of 2 Dec showed 1,996 / 1,958 MHz at thermal status 0, with brief 2,227 / 2,246. A lower first number means heat. The 2.0 pair itself proves nothing: it was also on screen at status 4. For the same reason the overlay's dot is expected to be red even on a cool phone.
- **Extra environment** is on the game's page under Performance › Advanced. On the cover screen Advanced is folded: tap Show. On the open screen pick Advanced in the list at the left.

After steps A to C expect 30 fps in light scenes with `thermal 0` or `1` on the five-second lines. Outdoors the phone may still warm.

## 5. What to expect

| Target | Bare phone, still air | With a fan or cooler | Basis |
|---|---|---|---|
| 30 fps in light scenes for 30 minutes | Likely, unproven | Likely, unproven | Menus and the title are estimated at 1.6 to 2.1 W against a 3 to 4 W budget. Light 3D rooms have no estimate and cost more (Link's house warmed another phone by 11 to 13 °C under a 30 cap). The morning session held 29.7 fps in light scenes from a warm start before reaching status 3 |
| 20 fps outdoors for 30 minutes | Borderline. Needs steps A to D and may still warm through status 2 | Likely, unproven | Estimated 3.6 to 5.6 W at a 20 cap as rendered today, 3.0 to 4.3 W with 40 % less GPU work. A Galaxy S25 Edge, cool at the start, averaged 21 to 30 fps over 15 minutes in Kokiri Forest (30.0 only at 854x480). A Galaxy Z Fold 8 reached status 2 within two minutes of a forest route and still held 29 to 30 fps with reduced settings; the runner maintainers' phone, a different make, hit status 3 in five minutes in Hyrule Field |
| 30 fps outdoors | No, as the scene is rendered today | Unknown | About 10 W or more: the GPU near its top clock all the time. Samsung's CPU ceiling for the app (about 2.0 GHz) also stands in the way |

All power figures are estimates, right to within about a factor of 1.5. No cooler has been measured on a Fold 7.

## 6. What not to do

| Do not | Why |
|---|---|
| Play on to "let it settle" once the phone is hot | On 1 December two and a half minutes of throttled play did not bring the phone out of status 4. Stop the game to cool |
| Raise Thermal Guardian's threshold to get through a hot start | It can raise 2 °C at most, against about 4 °C of excess, on a phone already past its severe line. *Corrected 3 Dec 2026 (chain L5.19, which replaces L5.7; D5.15; [05](05-samsung-settings.md), section 3):* the 2 °C and the 4 °C sit on different lines. Thermal Guardian moves Samsung's own throttling threshold (48 °C by default on a Galaxy S24 Ultra [other]), not Android's skin line, so the one cannot be set against the other, and nobody has measured what it does to the clocks. Still leave it at 0: no setting is known to lift Samsung's limits without root, so start cool instead |
| Look for a "disable thermal throttling" switch | It was a 2024 leak from an internal build; no retail phone has it |
| Disable Samsung's game or device-health services over adb, or rename the app | Tried by others on One UI 8: no effect, and one service re-enables itself |
| Turn on Keep GPU clock up, or set a GPU clock floor | Hotter. Report 06 said the opposite and is corrected below |
| Charge while playing, above all wirelessly | The battery, the USB port and the charging coil sit in the same half as the chip |
| Cool the phone in a fridge or with ice, or run a Peltier cooler at full power | Condensation; one reviewer found a cooler's gap "dripping wet" |
| Power a cooler from the phone | It heats the phone it is cooling |
| Update to One UI 9 in the middle of testing | It cannot be undone, Android 17 adds a per-app memory limit, and no source shows it helping heat. Treat it as a separate, measured step |
| Judge by touch | Samsung throttles while the outside is 40 to 43 °C; an open Fold 8 read 36 °C outside while its score halved |

## 7. Other runners on this phone

The body and Samsung's policy are the same for every app, so steps A, E, F and H apply unchanged to GameNative, Dolphin and native ports. What differs:

- **GameNative** already reads thermal headroom and has an adaptive frame cap; this repository's patch 0001 makes it step down on heat. Its first step is at headroom 0.85. *Corrected 3 Dec 2026 (GameNative F7 patch 0001, its message and `THERMAL_STEP_HEADROOM = 0.80f`; `kit/f7kit/ladder.py` line 30; chain L5.6, C5.3, D16.32):* since 2 Dec its first step is at headroom 0.80 (held for 20 cycles), lowered from 0.85 for the reason that follows, with GameNative's own frame-rate step kept beside it. On an S25 Ultra's thresholds Samsung's light and moderate lines sit at 0.83 and 0.90, so a governor that waits for 0.85 acts after Samsung has started. Until the Fold 7's own thresholds are read, step down from about 0.80. *Read 3 Dec 2026 (staged RD1):* the Fold 7's light and moderate lines are the same, 0.8333 (40 °C) and 0.90 (42 °C), so 0.85 sits past the light line and 0.80 just under it [inferred].
- **Windows games** compile shaders and translate code at first run, as Banana Native compiles pipelines. Treat a game's first run as a warm-up and cool down before measuring.
- **Charging and bypass** depend on Samsung classing the app as a game, which is no more certain for those apps than for the runner.

## 8. Open questions

1. The Fold 7's own skin thresholds and the headroom at which each thermal status begins. One `adb shell dumpsys thermalservice` answers it. *Corrected 3 Dec 2026 ([STATE.md](../STATE.md), "The phone"):* partly read: `f7 doctor` (2 Dec) read the skin sensor's SEVERE threshold, 45.0 °C; the light and moderate lines, cool and right after a session, are still unread.
2. What heated the phone before each start on 1 December: test runs alone, or also charging, a case, a background job.
3. How long this phone takes to cool from status 4, 3 and 2, folded and open.
4. Whether folded or open sustains more. Nobody has published scores in both postures.
5. What a fan or a Peltier cooler buys on this phone.
6. Whether Samsung's driver build lets the runner's GPU clock request hold on a cool phone, and so what the floor really costs.
7. With the floor off, whether Ocarina of Time ever sticks at 20 fps after a menu.
8. GPU work a frame outdoors on a cool Fold 7: near 29 million clock cycles as on the handheld, or near 46 million as in the throttled log.
9. Whether One UI treats the runner as a game, and what changes if it is made one.
10. Whether the Fold 7 holds this app's CPU at 1,996 / 1,958 MHz when cool, as a Galaxy S25+ does, and whether classing the app as a game changes that. *Corrected 3 Dec 2026 ([the Ocarina manifest](../../kit/manifests/oot-switch2.json), `results`, 2 Dec):* partly answered: at thermal status 0 it did, in build 4's session of 2 Dec (headroom 0.82, a warm, plugged-in start), with brief 2,227 / 2,246; a rested phone, and the effect of classing the app as a game, are still unread.

## 9. Corrections to earlier reports

| Earlier statement | Where | Now |
|---|---|---|
| The phone runs Android 17 / One UI 9 | 08, 11, the README | The phone's own logs say Android 16 (SDK 36), with Qualcomm driver 512.800.39 of April 2025. One UI 9 exists for the model and is not installed |
| "Keep GPU clock up" helps thermals | 06 | It costs heat. Up to v0.3.54 the GPU clock floor was at its highest setting on this phone even with that switch off |
| Expect clocks to fall within about 10 to 15 minutes (10 to 20 in report 01) | 06, 01 | Untested from a cool start. From a warm start (status 2) the phone reached status 3 after 4.7 minutes of play |
| A cap that steps down at headroom 0.85 | 07, 11, GameNative patch 0001 | Probably too late on a Samsung: start from about 0.80 until the Fold 7's thresholds are read |
| RAM Plus adds storage swap (report 06) / is compressed RAM (report 07) | 06, 07 | Compressed RAM by one site's observations; Samsung's pages still say storage. `/proc/swaps` on the phone settles it. Either way no source shows it changing heat |
| A clip-on cooler: plausible, no Fold 7 measurements | 02, 03, 07 | Still no Fold 7 measurement. Gains measured on other phones are real but include a performance mode that only unlocks with the maker's own cooler |

## 10. How this was checked

Seventeen angles were researched: six from local evidence (the log, the runner's source and documentation, this repository) and eleven on the web. A second pass then tried to refute each angle's findings by opening every cited source again.

| | Findings | Confirmed | Corrected | Refuted | Could not be checked |
|---|---|---|---|---|---|
| All seventeen angles | 204 | 114 | 90 | 0 | 0 |

The per-angle counts are in [evidence/README.md](evidence/README.md). Where a finding was corrected, this report uses the corrected wording.

Corrections were about scope and wording more than direction. The ones that changed this report: the session's length (150 s, not the 4.5 minutes the research brief had assumed); the phone's top GPU clock (1,200 MHz); a render-pass count that had been doubled; a frame-cap power figure that had frame interpolation running; the Keep cave walls figures, which mixed a cool and a warm sweep; several Samsung claims that rested on one user's report; and a switch (Update shaders automatically) that upstream has and our build does not.

A third pass read the finished folder. Two fact-checkers compared every file with the evidence and the log, a reader followed the plan as the phone's owner would, and a code reviewer tested the kit's heat tool. They raised 89 points, and the folder and the tool were changed for them. The ones that mattered most:

- The start check. The CPU pair of 1,996 / 1,958 MHz was also in the log at thermal status 4, so it cannot show a cool phone. The check now rests on the five-second line: thermal status, headroom and the GPU cap.
- Menu paths that did not match this build, and CPU clocks quoted in MHz where the overlay shows GHz.
- A 15 fps cap this game does not offer, and a count of three sessions on 1 December where there were at least four.
- "A phone at status 4 does not cool by playing on" was a rule drawn from 26 seconds of one log. It is now stated as what that session showed.
- The kit tool's verdict: it could call a cool but slow session hot, and a session whose clocks were cut after the start cool.

A fourth pass re-read the edited folder against those points. It found two only partly applied and sixteen new small inconsistencies between files (the order of the build changes, a start check with four readings in one file and five in another, two menu paths, a stale top clock inside the governor patch). These are applied too. On 2 December three independent reviewers checked the reworked kit tool: one re-ran the 18 review points and recounted every number on the three 1 December logs, one fed it 47 new synthetic logs, and one drove the phone check with synthetic readings. They found three must-fix points (the compile reader read one of the runner's four line forms, so the 22:23 log printed no compile warning; on a build-3 log the floor advice was wrong; a reading cut off before its end could read READY) and about thirty smaller ones. All were applied, the kit's tests went from 116 to 139, and the three logs were read again ([01-log-analysis.md](01-log-analysis.md) section 8, `kit/manifests/oot-switch2.json`).

Limits. A usage limit stopped the first round partway, so four angles and most re-checks were run in a second round some hours later. The web research could not open every page it wanted (some sites block automated readers); those cases are marked in the evidence files. Every claim about the Fold 7 that is not from its own logs is marked as coming from another device.

## 11. Files in this folder

| File | What |
|---|---|
| [01-log-analysis.md](01-log-analysis.md) | The 1 December session line by line; the day's sessions; what a passing log looks like |
| [02-start-cool-checklist.md](02-start-cool-checklist.md) | The routine before, during and after a session. No computer needed |
| [03-runner-cool-profile.md](03-runner-cool-profile.md) | Banana Native F7 settings and text lines, the one-off warm-up, what each line must show in the next log |
| [04-build-changes.md](04-build-changes.md) | What to change in the F7 build, in order of confidence |
| [05-samsung-settings.md](05-samsung-settings.md) | What throttles the phone, which One UI settings help, which to test, which to leave |
| [06-cooling-and-charging.md](06-cooling-and-charging.md) | The body, posture, room, coolers, charging |
| [07-power-budget.md](07-power-budget.md) | What the phone can shed and what the game needs, as estimates |
| [08-proof-plan.md](08-proof-plan.md) | The runs that prove or disprove each step |
| [banana-f7/](banana-f7/README.md) | For the F7 build: the pick line and fallback patch for upstream's GPU clock floor default, the heat governor patch, its design notes |
| [evidence/](evidence/README.md) | One file per research angle: findings, sources with dates and quotes, re-check notes |
| [sources.md](sources.md) | Every web page cited, by angle |
| [logs/2026-12-01-233021-fold7-oot-banana-f7.log](logs/2026-12-01-233021-fold7-oot-banana-f7.log) | The session log of 1 December 23:30 that this report reads (Share log from Banana Native F7, unedited) |
| [HANDOFF.md](HANDOFF.md) | What is finished, and what only the phone can settle |

The kit's side is `python3 kit/f7.py heat log | check | wait` ([kit/README.md](../../kit/README.md)).
