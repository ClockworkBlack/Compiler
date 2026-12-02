# FPS research: holding at least 30 fps on a Galaxy Z Fold 7

> Compiled on 2 December 2026 for a Samsung Galaxy Z Fold 7, model SM-F966U1 (Snapdragon 8 Elite for Galaxy, Adreno 830, One UI 9 / Android 17, no root, a bare phone with no cooler). One question: how to **maintain at least 30 fps**, as a floor that holds through a 20–30 minute session, in the Nintendo Switch 2 remake of *The Legend of Zelda: Ocarina of Time* run from your own dump in **Banana Native**, and in **Grand Theft Auto V** story mode in **GameNative**. General information, not legal advice. No game files, dumps, keys, drivers or packages were downloaded for this study.

> **Status, 2 December 2026:** reports 02–07 are first drafts whose reviews were interrupted, and reports 01 and this page have not been reviewed either. The notes, the fact-check files and the claims ledger are final. [`handoff/HANDOFF.md`](handoff/HANDOFF.md) lists what is left.

## The short answer

1. **Nobody has measured either game on a Fold 7.** Every expectation here is carried over from other devices with the same chip or from other phones, and is labelled that way. Measuring on the phone comes first ([report 07](07-proving-a-30-fps-floor.md)).
2. **Heat is the limit.** The Fold 7 has no vapour chamber. In ten published stress runs it kept 45–67% of its cold GPU rate after about 20 minutes (median about 52%), and one run fell to 22% in a warmer room. Plan on about 4 W of whole-phone power. A setup holds 30 fps only if a cold phone could run it at roughly twice that ([report 02](02-fold-7-heat-power-and-samsung-limits.md)).
3. **GTA V Legacy: a 30 cap is the realistic target.** Under translation the game is paced by its main thread, not by the GPU. Cap at 30 from the first minute with GameNative's limiter and the game's VSync off. The only measured comparison on a bare phone found a 30 cap steadier than 40 and steadier than uncapped. This is a guess to test on the Fold 7, not a finding ([report 04](04-gta-v-in-gamenative.md)).
4. **Ocarina: 30 in light scenes, 20 in the heavy outdoor ones.** The game shows 60, 30 or 20 fps and nothing between. On a fan-cooled handheld with the same chip, stock settings hold 30 indoors and in dungeons and sit at 20 in Kokiri village, Hyrule Field and Castle Town. The distance settings cut the GPU work by a third at one measured spot, and a bare Samsung phone with the same chip held 30 for 15 minutes only at half render scale in a sibling runner. A 30 fps floor everywhere, all session, on a bare Fold 7 is not supported by any evidence ([report 03](03-ocarina-of-time-in-banana-native.md)).
5. **GTA V Enhanced is unproven.** It is the only edition the owner's copy can activate today. The blocker the FEX wiki describes was fixed upstream in August 2026, but nobody has shown Enhanced reaching gameplay in GameNative, and it needs more CPU than Legacy.
6. **Samsung may clamp clocks regardless of heat.** A system service has been measured capping a sideloaded launcher's CPU and GPU clocks within seconds of launch on other Samsung devices. Whether it does this to GameNative or Banana Native on the Fold 7 is unknown, and it is one of the first things to read off the phone.
7. **Frame generation does not raise a floor.** It adds displayed frames, costs rendered ones, and the measuring tools count the generated frames ([report 05](05-frame-pacing-frame-generation-upscaling.md)).

[Report 01](01-action-plan.md) turns this into steps.

## Reports

| # | Report | What it answers |
|---|---|---|
| 01 | [Action plan](01-action-plan.md) | What to read off the phone, how to set up a session, the settings for each game, the experiments in order, and what to check when the floor breaks |
| 02 | [The Fold 7 as a heat and power problem](02-fold-7-heat-power-and-samsung-limits.md) | What the hardware sustains, the headroom rule, Samsung's clock clamp, which software switches are worth testing, coolers and charging |
| 03 | [Ocarina of Time in Banana Native](03-ocarina-of-time-in-banana-native.md) | How the game's frame rate works, what has been measured on this chip, every lever with its measured effect, drivers, and what to expect scene by scene |
| 04 | [GTA V in GameNative](04-gta-v-in-gamenative.md) | What limits the frame rate under translation, the cap, the stack and in-game settings that matter, and the Enhanced edition |
| 05 | [Frame pacing, frame generation and upscaling](05-frame-pacing-frame-generation-upscaling.md) | What a capped 30 looks like on this panel, where to cap in each app, and what frame generation and scaling can and cannot do |
| 06 | [Memory and platform stability](06-memory-and-platform-stability.md) | What ends a session before heat does: memory kills, the memory-map crash, Android 17's limits, firmware and driver exposure |
| 07 | [Proving a 30 fps floor](07-proving-a-30-fps-floor.md) | A definition of "holds 30", the tools that work without root, where the kit falls short, the run protocol and the order of experiments |
| 08 | [Claims ledger](08-claims-ledger.md) | Every decisive claim with its fact-check verdict and source |
| | [notes/](notes/README.md) | The researchers' notes for each angle, and the fact-check files |

## How sure is this

Every statement in the reports carries one of these labels.

| Label | Meaning |
|---|---|
| **[F7]** | Measured on a Galaxy Z Fold 7 |
| **[8E]** | Measured on another Snapdragon 8 Elite / Adreno 830 device, which the text names |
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
- **Nothing was measured by this study.** It reads what others published up to 2 December 2026. The projects involved release weekly, so dates matter: Banana Native v0.3.54 (28 November) and GameNative v1.4.1 (25 November) were the newest releases.

## What this changes in the earlier reports

The repository's main [README](../../README.md) has the full corrections log. The changes that matter most for a frame-rate floor:

| Earlier position (reports 01–11, the kit) | Now |
|---|---|
| Cap GTA V at 40 with an adaptive ladder | Start at 30. 40 is an experiment, and GameNative's adaptive cap starts switched off on a Fold 7 |
| GTA V's "VSync Half" locks 30 fps | It is half of whatever rate the game's presentation path runs at: 30 on one measured device, possibly 60 on a 120 Hz session |
| Ocarina accepts caps of 60/30/20/15 | The list is 60/45/40/30/20, and only 60, 30 and 20 are real |
| Draw distance Medium cuts the Castle Town market from 3,018 to 1,885 draws | That figure was at distance 50. Medium is 150 and barely changes the market; it does work in Hyrule Field |
| "Keep GPU clock up" follows thermal headroom | It is a switch against a GPU clock left low after a menu, and it adds heat |
| Clocks fall after 10–15 minutes | Throttling starts within the first minutes of full load, and Samsung's policy clamp can arrive within seconds |
| A cooler on the cover side; bypass charging as a requirement | The heat is in the camera half; bypass charging barely moved the frame rate where it was measured |
| The cause of the memory-map crash is unknown | It is measured, and the fix is merged upstream but not released |
| GTA V Enhanced cannot run in an ARM64EC container | That rating is out of date, but nobody has shown the game in play on GameNative |
| The kit's pass rule (median at target, 1% low at half the median) | Too loose for a floor: report 07 proposes a per-minute late-frame test |

## The kit

The kit in [`kit/`](../../kit/README.md) was not changed by this study. [Report 07](07-proving-a-30-fps-floor.md) lists what it needs before it can prove a floor.
