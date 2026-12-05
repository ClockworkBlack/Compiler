# FPS research: holding at least 30 fps on a Galaxy Z Fold 7

> Compiled on 2 December 2026 for a Samsung Galaxy Z Fold 7, model SM-F966U1 (Snapdragon 8 Elite for Galaxy, Adreno 830, no root, a bare phone with no cooler; the owner's 16 GB phone runs Android 16 (SDK 36) by its own logs, not One UI 9 / Android 17). One question: how to **maintain at least 30 fps**, as a floor that holds through a 20–30 minute session, in the Nintendo Switch 2 remake of *The Legend of Zelda: Ocarina of Time* run from your own dump in **Banana Native**, and in **Grand Theft Auto V** story mode in **GameNative**. General information, not legal advice. No game files, dumps, keys, drivers or packages were downloaded for this study.

## The short answer

1. **GTA V has not been measured on a Fold 7, and Ocarina only from hot starts.** Four Ocarina sessions logged on the owner's phone on 1 December 2026 all started hot **[F7]**. For GTA V the only Fold 7 figures are uncontrolled telemetry medians, which are not gameplay rates. Every other expectation here is carried over from other devices with the same chip or from other phones, and is labelled that way. Measuring from a cool start comes first ([report 07](07-proving-a-30-fps-floor.md)).
2. **Start cool: heat is the limit.** On the owner's phone the system, not the app, cut the GPU's 1,200 MHz to 443–967 MHz at thermal status 2, 389–660 MHz at status 3 and 160–222 MHz at status 4 **[F7]**. Once the phone is hot, nothing in software raises that budget. Use report 12's start check ([02-start-cool-checklist.md](../12-fold7-heat-fix/02-start-cool-checklist.md)) and never test back to back. The Fold 7 has no vapour chamber **[vendor]**. In ten published stress runs it kept 45–67% of its best 3DMark loop after about 20 minutes (median about 52%), and one run fell to 22% in a warmer room **[F7-other]**. Plan on about 4 W of whole-phone battery power (range 3–6 W; report 12 works with 3–4 W), an estimate: nobody has measured what a Fold 7 can shed **[inferred]**. A GPU-bound scene holds a 30 cap once hot only if a cool phone runs it at about 58 fps uncapped, roughly twice the cap (30 divided by the median 52%); this is a break-even estimate, untested on a Fold 7 **[inferred]** ([report 02](02-fold-7-heat-power-and-samsung-limits.md)).
3. **GTA V Legacy: a 30 cap is the realistic target.** On the one profiled device, a fan-cooled Snapdragon 8 Gen 2 handheld, the game's main thread set the pace, not the GPU **[other]**. Cap at 30 from the first minute with GameNative's **FPS limiter**, the game's **VSync** off and **Automatic FPS reduction** off. The only measured comparison, one user's runs on a Dimensity 9500 phone, found a 30 cap steadier than 40 and steadier than uncapped **[other]**. This is a guess to test on the Fold 7, not a finding, and nothing supports planning on 40 ([report 04](04-gta-v-in-gamenative.md)).
4. **Ocarina: 30 in light scenes while the phone is cool, 20 or less in the heavy outdoor ones.** The game shows 60, 30 or 20 fps and nothing between: cap it at 30 in interiors and light scenes and at 20 before open areas, or at 30 there only where a run shows it holds. On a fan-cooled handheld with the same chip, stock settings ran 30 at a light Kokiri spot and in the Deku Tree, and 20–22 in Kokiri village, Hyrule Field and Castle Town, one reading each **[8E]**. The distance settings cut the GPU work by a third at one measured spot **[8E]**, and a bare Galaxy S25 Edge held 30 for 15 minutes only at half render scale, on one build of a sibling runner **[8E]**. On the owner's phone, from hot starts, the official app ran a median 29.7 fps in light scenes and 17.7 in open ones (status 2 at the start, status 3 after 4.7 minutes of play), the F7 build's Kokiri gameplay ran 6.0–17.9 fps at status 3 and at status 4 a scene load 3.8–6.8 and the 3D scene after it 2.8–4.6, and menus held about 30 at every status **[F7]** (corrected 3 Dec 2026: not 0.5–6.8 and 27.7–30.2 at every status). Report 12 expects 20 fps outdoors for 30 minutes only with the scene cuts plus moving air or a cooler **[inferred]**. A 30 fps floor everywhere, all session, on a bare Fold 7 is not supported by any evidence ([report 03](03-ocarina-of-time-in-banana-native.md)).
5. **Neither GTA V edition reaches gameplay on the owner's phone yet.** Legacy stops at "Activation Required" because Steam has issued no CD key for it **[F7]**. Enhanced has no CD key entry on Steam, so it should activate through the Steam link alone, but it has never been launched on the phone **[inferred]**. The blocker the FEX wiki describes for Enhanced was fixed upstream in August 2026 **[doc]**, but nobody has shown Enhanced reaching gameplay in GameNative, and it needs more CPU than Legacy **[other]** ([report 04](04-gta-v-in-gamenative.md), section 8).
6. **Samsung may clamp clocks regardless of heat.** On a Galaxy tablet a Samsung system service held a sideloaded launcher's CPU and GPU clock ceilings at about 60% from about 14 s after launch, whatever the temperature **[other]**, and a warm Galaxy S25 showed a similar pattern **[8E]**. With Banana Native on the owner's phone the GPU cap followed the thermal status, which is heat, not a clamp **[F7]**. Whether Samsung holds the app's CPU near 2.0 GHz there, as a Galaxy S25+ log suggests **[8E]**, is open, and GameNative is unmeasured. Read the clock ceilings in the first two minutes of a cool start ([report 02](02-fold-7-heat-power-and-samsung-limits.md), section 3).
7. **Memory can end a session before heat does.** On the owner's 16 GB phone Android closed the F7 build's first save load from an empty pipeline cache for memory **[F7]**, and on a 12 GB handheld the game was killed 15.5–20.5 minutes in, in 6 of 7 runs **[other]**. Restart the phone before a session ([report 06](06-memory-and-platform-stability.md)).
8. **Frame generation does not raise a floor.** It adds displayed frames and costs rendered ones. SurfaceFlinger, the kit and GameNative's counter count the generated frames; Banana Native's overlay shows game and presented rates apart ([report 05](05-frame-pacing-frame-generation-upscaling.md)).

[Report 01](01-action-plan.md) turns this into steps.

## Reports

| # | Report | What it answers |
|---|---|---|
| 01 | [Action plan](01-action-plan.md) | How to start each session cool, what to read off the phone, the settings for each game, the experiments in order, and what to check when the floor breaks |
| 02 | [The Fold 7 as a heat and power problem](02-fold-7-heat-power-and-samsung-limits.md) | What the hardware sustains, what the owner's phone allowed on 1 December, the headroom rule, Samsung's clock clamp, which software switches are worth testing, coolers and charging |
| 03 | [Ocarina of Time in Banana Native](03-ocarina-of-time-in-banana-native.md) | How the game's frame rate works, what has been measured on this chip and on the owner's phone (hot starts only), every lever with its measured effect, drivers, the Banana Native F7 build, and what to expect scene by scene |
| 04 | [GTA V in GameNative](04-gta-v-in-gamenative.md) | What limits the frame rate under translation, the cap, the stack and in-game settings that matter, and the Enhanced edition |
| 05 | [Frame pacing, frame generation and upscaling](05-frame-pacing-frame-generation-upscaling.md) | What a capped 30 looks like on this panel, where to cap in each app, and what frame generation and scaling can and cannot do |
| 06 | [Memory and platform stability](06-memory-and-platform-stability.md) | What ends a session before heat does: memory kills, including those on the owner's phone, the memory-map crash, Android 17's limits (only after a firmware update), firmware and driver exposure |
| 07 | [Proving a 30 fps floor](07-proving-a-30-fps-floor.md) | A definition of "holds 30", the tools that work without root, where the kit falls short, the run protocol and the order of experiments |
| 08 | [Claims ledger](08-claims-ledger.md) | Every decisive claim with its fact-check verdict and source |
| | [notes/](notes/README.md) | The researchers' notes for each angle, and the fact-check files |

## How sure is this

Every statement in the reports carries one of these labels.

| Label | Meaning |
|---|---|
| **[F7]** | Measured or read on the owner's Galaxy Z Fold 7 (SM-F966U1) and nothing else |
| **[F7-other]** | Measured or read on another Galaxy Z Fold 7 (a reviewer's unit, another owner's phone, a database or telemetry entry), which the text names |
| **[8E]** | Measured on another Snapdragon 8 Elite / Adreno 830 device, not a Fold 7, which the text names |
| **[other]** | Measured on different hardware, which the text names |
| **[doc]** | Read in a project's source, release notes, wiki or official platform documentation |
| **[vendor]** | A vendor's statement about its own product |
| **[report]** | A user report without a stated method |
| **[inferred]** | Reasoning from sourced facts, with the working shown |
| **[lead]** | Unverified |

How the study was done:

- **Sixteen research angles**, each written up with its sources and dates in [`notes/`](notes/README.md): 752 claims in all. Three more files are ledgers of what reports 01–11 of this repository had already said, including where they contradict each other.
- **An independent fact-check for every angle.** A second agent re-opened the source of each claim its researcher had marked as decisive and tried to refute it. Of 192 such claims, 97 were confirmed, 93 were corrected, 1 was refuted and 1 could not be confirmed. The reports use the corrected statements. The other 560 claims keep the grade their researcher gave them.
- **Reports 02–07 were written from the notes and the fact-check files, then reviewed** by another agent that traced each number back to the evidence and fixed what it could not support.
- **Then the reports were checked against each other.** One pass compared the facts they share and settled each disagreement on the evidence; a reader new to the study walked through the action plan as the owner would, and its gaps were fixed.
- **The owner's own logs came in afterwards.** Four Ocarina sessions on the owner's phone on 1 December 2026, read in [report 12](../12-fold7-heat-fix/README.md), showed Android 16 (SDK 36), Qualcomm's driver 512.800.39 (`0x80320027`) and a hot start every time **[F7]**. Reports 02–07 follow those logs wherever they differ from what the study first assumed.
- **Nothing was measured by this study.** It reads what others published up to 2 December 2026, and the owner's logs. The projects involved release weekly, so dates matter: Banana Native v0.3.54 (28 November) and GameNative v1.4.1 (25 November) were the newest releases. The owner runs this repository's Banana Native F7 build, v0.3.54 plus chosen upstream fixes and its own patches ([banana/README.md](../../banana/README.md)).

## What this changes in the earlier reports

The repository's main [README](../../README.md) has the full corrections log. The changes that matter most for a frame-rate floor:

| Earlier position (reports 01–11, the kit) | Now |
|---|---|
| The phone runs One UI 9 / Android 17 | The owner's phone runs Android 16 (SDK 36) with Qualcomm's driver 512.800.39, by its own logs. One UI 9 exists for the model and is not installed, and updates are one-way. Android 17's memory limiter, and the custom-driver crash seen on a later Android base, do not reach it yet |
| Cap GTA V at 40 with an adaptive ladder | Start at 30. 40 is an experiment, and GameNative's adaptive cap starts switched off on a Fold 7 |
| GTA V's "VSync Half" locks 30 fps | It is half of whatever rate the game's presentation path runs at: 31.3 fps on the one measured device, possibly 60 under Gamescope at 120 Hz. Unmeasured on a Fold 7: do not rely on it |
| Ocarina accepts caps of 60/30/20/15 | The list is 60/45/40/30/20, and only 60, 30 and 20 are real |
| Ocarina holds 30 in light scenes and 20 outdoors for 20–30 minutes on a bare Fold 7 | Not shown. No session on the owner's phone started cool; in the hot sessions open scenes ran a median 17.7 fps and Kokiri 6.0–17.9 fps at thermal status 3 |
| Draw distance Medium cuts the Castle Town market from 3,018 to 1,885 draws | That figure was at distance 50. Medium is 150 and barely changes the market; it does work in Hyrule Field (on an Adreno 840 phone) |
| "Keep GPU clock up" follows thermal headroom | It is a switch against a GPU clock left low after a menu, and it adds heat |
| Clocks fall after 10–15 minutes | Throttling starts within the first minutes of full load, and on a Galaxy tablet a Samsung policy clamp arrived about 14 s after launch. On the owner's phone, from a start at thermal status 2, status 3 came after 4.7 minutes of play |
| A cooler on the cover side; bypass charging as a requirement | The heat is in the camera half; bypass charging barely moved the frame rate where it was measured |
| The cause of the memory-map crash is unknown | It is measured, and the fix is merged upstream but not released; the Banana Native F7 build carries it |
| GTA V Enhanced cannot run in an ARM64EC container | That rating is out of date, but nobody has shown the game in play on GameNative, and no launch is recorded on the owner's phone |
| The kit's pass rule (median at target, 1% low at half the median) | Too loose for a floor: report 07 proposes a per-minute late-frame test, which the kit's `bench` has applied since 2 December 2026 |

## The kit

The kit in [`kit/`](../../kit/README.md) was not changed by this study. Later on 2 December 2026 the kit's own sessions fixed the old values in its manifests and gave `f7 bench` report 07's late-frame verdict (strict, practical, fail or void). [Report 07](07-proving-a-30-fps-floor.md) (section 3) lists what the kit needed before it could prove a floor, and which of those gaps are closed and which are still open.
