# Staged lines that need a person

Written by `kit/f7kit/rejected.py` after every judge run: do not edit by hand. How to work it: [README.md](README.md).

Lines on which the judge could not tell on at least one question and failed none.

## 2026-12-04-fold7-runs (10)

### RD2

> Battery thresholds: emergency 55 °C, shutdown 85 °C; no lower battery steps

- Label: [F7]
- Source: same file, line 32
- Staged at: `chain-inbox/2026-12-04-fold7-runs/data.md:14`
- **label: cannot tell.** The excerpt lists HAL thresholds but does not identify the device or how the figures were obtained.
- Judged in run 47420291326 on 2026-12-04, model gpt-6-luna, prompt j4
- First listed here: 2026-12-05

### RD3

> The skin sensor still read status 1 at 38.7 °C (39.8 cached, `mStatus=1`) while cooling; rising, status 1 came at 40 °C (headroom 0.84; run A line 2745, run E line 10665) *(corrected 5 Dec: this said "status 1 from about 38 °C")*

- Label: [F7]
- Source: same file, lines 18, 27
- Staged at: `chain-inbox/2026-12-04-fold7-runs/data.md:15`
- **label: cannot tell.** The excerpt gives readings but does not identify the device or how they were obtained.
- **faithful to its source: cannot tell.** The excerpt gives both readings but does not identify either as current or cached.
- Judged in run 47420291326 on 2026-12-04, model gpt-6-luna, prompt j4
- First listed here: 2026-12-05

### RD8

> CPU caps rise as headroom falls, all at status 0. At the title screen on 3 Dec (84 lines): 2,400 / 2,438 MHz at 0.77–0.80; 2,745 / 2,649–3,072 at 0.76–0.78; 3,072 / 3,513–3,840 at 0.74–0.76; the top clocks 3,532 / 4,473 at 0.71–0.74. Over all 500 status-0 lines of the three logs the steps overlap: the top pair on 234 lines (headroom 0.55–0.77), a lower pair on 32 lines under 0.73, and 2,227 / 2,246 (29 lines) and 1,996 / 1,958 (25 lines) only in run E's house minutes, at 0.73–0.80

- Label: [F7]
- Source: W overlay lines 244, 845; T (warmup-3dec rows; every status-0 row for the second sentence)
- Staged at: `chain-inbox/2026-12-04-fold7-runs/data.md:25`
- **faithful to its source: cannot tell.** The excerpt supports some caps, but does not show the stated 0.73-and-under condition.
- **agrees with the chain: cannot tell.** Candidates discuss CPU caps at different headroom readings or on another date.
- Judged in run 47420291326 on 2026-12-04, model gpt-6-luna, prompt j4
- First listed here: 2026-12-05

### RD15

> 03:01, after 15 min unplugged, screen off: thermal 0, skin 29.1 °C, headroom 0.47, battery 26.1 °C

- Label: [F7]
- Source: R, RR6
- Staged at: `chain-inbox/2026-12-04-fold7-runs/data.md:37`
- **agrees with the chain: cannot tell.** Candidates report similar readings on other dates or under different conditions.
- Judged in run 47420291326 on 2026-12-04, model gpt-6-luna, prompt j4
- First listed here: 2026-12-05

### RD17

> A heat check at READY idle does not hold at the title screen: 0.69 idle (01:28) rose to 0.76–0.80 at the start, then 0.71–0.74, and first read 0.70 at 01:41, 8 min in (the log's pace lines; 0.72–0.74 was the overlay's 10 s forecast)

- Label: [F7]
- Source: R, RR3; notes A 1:35–1:42; T (run-a rows 01:34–01:43)
- Staged at: `chain-inbox/2026-12-04-fold7-runs/data.md:39`
- **agrees with the chain: cannot tell.** A candidate discusses title-screen heat on a different date.
- Judged in run 47420291326 on 2026-12-04, model gpt-6-luna, prompt j4
- First listed here: 2026-12-05

### RD18

> Start: headroom 0.70 at 01:43:23 (title screen), after a restart; room 20.6–21.1 °C; phone open on a stand, case off, unplugged

- Label: [F7]
- Source: T; notes A
- Staged at: `chain-inbox/2026-12-04-fold7-runs/data.md:45`
- **faithful to its source: cannot tell.** The excerpt does not show the claimed 01:43:23 reading.
- **agrees with the chain: cannot tell.** A candidate gives a related start headroom reading from another date.
- Judged in run 47420291326 on 2026-12-04, model gpt-6-luna, prompt j4
- First listed here: 2026-12-05

### RD19

> The save loaded at 01:44:13. Status 1 at +10 s (headroom 0.84), status 2 at +35 s (0.92), status 3 at +2 min 55 s (1.00)

- Label: [F7]
- Source: T (run-a rows 01:44:13–01:47:08)
- Staged at: `chain-inbox/2026-12-04-fold7-runs/data.md:46`
- **label: cannot tell.** The excerpt identifies a run log but not whose device produced it.
- **agrees with the chain: cannot tell.** Candidates mention status readings from different dates or session conditions.
- Judged in run 47420291326 on 2026-12-04, model gpt-6-luna, prompt j4
- First listed here: 2026-12-05

### RD33

> Battery temperature on the overlay during play: 21 °C (3:12), 19 (3:19), 24 (3:29, the cooler had slid), 17 (3:30); 15–24 °C in the overlay's log lines during play (15 from 03:34); room 20.6 °C *(corrected 5 Dec from 18–20)*

- Label: [F7]
- Source: notes E; E overlay lines
- Staged at: `chain-inbox/2026-12-04-fold7-runs/data.md:65`
- **faithful to its source: cannot tell.** The excerpt shows 19 °C in a log line but does not establish the full 18–20 °C range.
- **agrees with the chain: cannot tell.** Candidates mention battery temperatures under different dates or conditions.
- Judged in run 47420291326 on 2026-12-04, model gpt-6-luna, prompt j4
- First listed here: 2026-12-05

### RD35

> Cool-down check at 03:43: READY at once: skin 29.9 °C, headroom 0.50, battery 21.1 °C

- Label: [F7]
- Source: R, RR8
- Staged at: `chain-inbox/2026-12-04-fold7-runs/data.md:67`
- **agrees with the chain: cannot tell.** Candidates touch these quantities under different dates or conditions.
- Judged in run 47420291326 on 2026-12-04, model gpt-6-luna, prompt j4
- First listed here: 2026-12-05

### RD36

> Battery 51 % at 03:07, 24 % at 03:41: 27 % in 34 min

- Label: [F7]
- Source: E overlay lines 244 ff.; the 03:41:15 log's overlay line
- Staged at: `chain-inbox/2026-12-04-fold7-runs/data.md:68`
- **faithful to its source: cannot tell.** The excerpt shows 51%, but not 24% at 03:41 or the stated interval.
- Judged in run 47420291326 on 2026-12-04, model gpt-6-luna, prompt j4
- First listed here: 2026-12-05

## 2026-12-04-gemini-research (1)

### RD3

> 

- Label: -
- Source: (none)
- Staged at: `chain-inbox/2026-12-04-gemini-research/logic-and-conclusions.md:67`
- **label: cannot tell.** The excerpt gives readings but does not identify the device or how they were obtained.
- **faithful to its source: cannot tell.** The excerpt gives both readings but does not identify either as current or cached.
- Judged in run 47420291326 on 2026-12-04, model gpt-6-luna, prompt j4
- First listed here: 2026-12-05

## 2026-12-04-gemini-research-2 (2)

### RD3

> 

- Label: -
- Source: (none)
- Staged at: `chain-inbox/2026-12-04-gemini-research-2/logic-and-conclusions.md:51`
- **label: cannot tell.** The excerpt gives readings but does not identify the device or how they were obtained.
- **faithful to its source: cannot tell.** The excerpt gives both readings but does not identify either as current or cached.
- Judged in run 47420291326 on 2026-12-04, model gpt-6-luna, prompt j4
- First listed here: 2026-12-05

### RD19

> 

- Label: -
- Source: (none)
- Staged at: `chain-inbox/2026-12-04-gemini-research-2/logic-and-conclusions.md:52`
- **label: cannot tell.** The excerpt identifies a run log but not whose device produced it.
- **agrees with the chain: cannot tell.** Candidates mention status readings from different dates or session conditions.
- Judged in run 47420291326 on 2026-12-04, model gpt-6-luna, prompt j4
- First listed here: 2026-12-05

## 2026-12-04-merged-branches (1)

### MD8

> Samsung's server lists build `F966U1UESECZK2` (Android 17) for XAA and USC (first read 4 Dec)

- Label: [vendor]
- Source: [pool](../../research/pool/README.md)
- Staged at: `chain-inbox/2026-12-04-merged-branches/README.md:18`
- **faithful to its source: cannot tell.** The excerpt describes the firmware-listing source but does not show this build or its regions.
- Judged in run 47420291326 on 2026-12-04, model gpt-6-luna, prompt j4
- First listed here: 2026-12-05

## 2026-12-04-queue-12-fold7-heat-fix-link5 (6)

### HAD2

> By frame 300 of the 23:30 session the runner had made 1,670 pipelines (1,271 graphics and 399 compute) in 3,571 ms of creation time

- Label: [F7]
- Source: [the 1 Dec log](../../research/12-fold7-heat-fix/logs/2026-12-01-233021-fold7-oot-banana-f7.log) line 581
- Staged at: `chain-inbox/2026-12-04-queue-12-fold7-heat-fix-link5/README.md:14`
- **label: cannot tell.** The log reports measurements but does not identify whose device produced them.
- Judged in run 47420291326 on 2026-12-04, model gpt-6-luna, prompt j4
- First listed here: 2026-12-05

### HAD5

> MemAvailable at the start of the 23:30 session was 4,502 MiB

- Label: [F7]
- Source: [the 1 Dec log](../../research/12-fold7-heat-fix/logs/2026-12-01-233021-fold7-oot-banana-f7.log) line 368
- Staged at: `chain-inbox/2026-12-04-queue-12-fold7-heat-fix-link5/README.md:17`
- **agrees with the chain: cannot tell.** A candidate gives a different reading later in the same session.
- Judged in run 47420291326 on 2026-12-04, model gpt-6-luna, prompt j4
- First listed here: 2026-12-05

### HAD6

> About 131 s into the 23:30 session 4,421 MiB of the game's own memory was in compressed swap and 1,145 MiB resident

- Label: [F7]
- Source: [the 1 Dec log](../../research/12-fold7-heat-fix/logs/2026-12-01-233021-fold7-oot-banana-f7.log) line 1487
- Staged at: `chain-inbox/2026-12-04-queue-12-fold7-heat-fix-link5/README.md:18`
- **faithful to its source: cannot tell.** The excerpt contains the memory figures but not the claimed elapsed time.
- Judged in run 47420291326 on 2026-12-04, model gpt-6-luna, prompt j4
- First listed here: 2026-12-05

### HAD7

> After the phone was unfolded in the 23:30 session the game's swapchain was 2184x1968 at 120.05 Hz

- Label: [F7]
- Source: [the 1 Dec log](../../research/12-fold7-heat-fix/logs/2026-12-01-233021-fold7-oot-banana-f7.log) line 1478
- Staged at: `chain-inbox/2026-12-04-queue-12-fold7-heat-fix-link5/README.md:19`
- **faithful to its source: cannot tell.** The excerpt reports the swapchain values but does not establish the unfold or session context.
- Judged in run 47420291326 on 2026-12-04, model gpt-6-luna, prompt j4
- First listed here: 2026-12-05

### HAD8

> At thermal status 4 and a 160 MHz GPU cap, the boot screens, opening movie and menus of the 23:30 session ran 27.7 to 30.2 fps on 0.4 to 7.9 ms of GPU time a frame

- Label: [F7]
- Source: [01-log-analysis.md](../../research/12-fold7-heat-fix/01-log-analysis.md), section 3
- Staged at: `chain-inbox/2026-12-04-queue-12-fold7-heat-fix-link5/README.md:20`
- **faithful to its source: cannot tell.** The table contains the figures but does not identify them as boot screens, movie, or menus.
- Judged in run 47420291326 on 2026-12-04, model gpt-6-luna, prompt j4
- First listed here: 2026-12-05

### HAD11

> Scaled by clock to 1,200 MHz, run A's porch view needed about 46 ms of GPU a frame and the inside of Link's house about 20 ms

- Label: [inferred]
- Source: [run A's notes](../../research/12-fold7-heat-fix/logs/2026-12-04-run-a-notes.md), "Read from the log"
- Staged at: `chain-inbox/2026-12-04-queue-12-fold7-heat-fix-link5/README.md:23`
- **agrees with the chain: cannot tell.** Other candidates discuss scaled GPU costs, but their matching scenes and conditions are unclear.
- Judged in run 47420291326 on 2026-12-04, model gpt-6-luna, prompt j4
- First listed here: 2026-12-05

## 2026-12-04-queue-12-fold7-heat-fix-link5-2 (1)

### SAD4

> Samsung throttles while the outside temperature is 40 to 43 °C.

- Label: [report]
- Source: [README.md](../../research/12-fold7-heat-fix/README.md), "6. What not to do"
- Staged at: `chain-inbox/2026-12-04-queue-12-fold7-heat-fix-link5-2/README.md:12`
- **label: cannot tell.** The excerpt gives the temperature range but does not identify its source or how it was obtained.
- Judged in run 47420291326 on 2026-12-04, model gpt-6-luna, prompt j4
- First listed here: 2026-12-05

## 2026-12-04-queue-mesa-link12 (2)

### SBD49

> An empty Gallium driver list disables Gallium, DRI, GL, GLES, and GLX.

- Label: [doc]
- Source: [01-tree-build-ci.md](../../expert/mesa/01-tree-build-ci.md), "5. The options that change a Turnip build"
- Staged at: `chain-inbox/2026-12-04-queue-mesa-link12/README.md:57`
- **agrees with the chain: cannot tell.** A candidate discusses GLES on another device, not this build setting.
- Judged in run 47420291326 on 2026-12-04, model gpt-6-luna, prompt j4
- First listed here: 2026-12-05

### SBD115

> — The section contains a shell code fence but no check command.

- Label: —
- Source: [01-tree-build-ci.md](../../expert/mesa/01-tree-build-ci.md), "How to check"
- Staged at: `chain-inbox/2026-12-04-queue-mesa-link12/README.md:123`
- **faithful to its source: cannot tell.** The excerpt ends at an open shell fence, so later content is unknown.
- Judged in run 47420291326 on 2026-12-04, model gpt-6-luna, prompt j4
- First listed here: 2026-12-05

## pool (16)

### PD1

> 

- Label: -
- Source: (none)
- Staged at: `chain-inbox/pool/DATES.md:13`
- **faithful to its source: cannot tell.** The excerpt confirms archived status but does not state that releases or fixes will cease.
- Judged in run 47420291326 on 2026-12-04, model gpt-6-luna, prompt j4
- First listed here: 2026-12-05

### PD23

> 

- Label: -
- Source: (none)
- Staged at: `chain-inbox/pool/DATES.md:27`
- **faithful to its source: cannot tell.** The excerpt identifies the new repository but does not establish that the old URL moved there.
- Judged in run 47420291326 on 2026-12-04, model gpt-6-luna, prompt j4
- First listed here: 2026-12-05

### PD24

> 

- Label: -
- Source: (none)
- Staged at: `chain-inbox/pool/DATES.md:28`
- **faithful to its source: cannot tell.** The excerpt identifies the new repository but does not establish that the old URL moved there.
- Judged in run 47420291326 on 2026-12-04, model gpt-6-luna, prompt j4
- First listed here: 2026-12-05

### PD26

> 

- Label: -
- Source: (none)
- Staged at: `chain-inbox/pool/DATES.md:29`
- **faithful to its source: cannot tell.** The excerpt identifies the new repository but does not establish that the old URL moved there.
- Judged in run 47420291326 on 2026-12-04, model gpt-6-luna, prompt j4
- First listed here: 2026-12-05

### PD27

> 

- Label: -
- Source: (none)
- Staged at: `chain-inbox/pool/DATES.md:30`
- **faithful to its source: cannot tell.** The excerpt identifies the new repository but does not establish that the old URL moved there.
- Judged in run 47420291326 on 2026-12-04, model gpt-6-luna, prompt j4
- First listed here: 2026-12-05

### PD28

> 

- Label: -
- Source: (none)
- Staged at: `chain-inbox/pool/DATES.md:31`
- **faithful to its source: cannot tell.** The excerpt confirms FEX-2611.1 and 11 November, but not the comparative count.
- Judged in run 47420291326 on 2026-12-04, model mai-code-2-flash, prompt j4
- First listed here: 2026-12-05

### PD1

> android/adpf-unreal-plugin was archived (read-only): no more releases or fixes will come from it. https://github.com/android/adpf-unreal-plugin (2026-12-04)

- Label: [doc]
- Source: https://github.com/android/adpf-unreal-plugin
- Staged at: `chain-inbox/pool/README.md:7`
- **faithful to its source: cannot tell.** The excerpt confirms archived status but does not state that releases or fixes will cease.
- Judged in run 47420291326 on 2026-12-04, model gpt-6-luna, prompt j4
- First listed here: 2026-12-05

### PD2

> aosp-mirror/platform_build was archived (read-only): no more releases or fixes will come from it. https://github.com/aosp-mirror/platform_build (2026-12-04)

- Label: [doc]
- Source: https://github.com/aosp-mirror/platform_build
- Staged at: `chain-inbox/pool/README.md:8`
- **faithful to its source: cannot tell.** The excerpt confirms archived status but does not state that releases or fixes will cease.
- Judged in run 47420291326 on 2026-12-04, model gpt-6-luna, prompt j4
- First listed here: 2026-12-05

### PD15

> First reading: Samsung lists SM-F966U1 (USC): F966U1UESECZK2/F966U1OYMECZK2/F966U1UESECZK2, Android 17 . Compare with the phone's own build (Settings › About phone › Software information) (2026-12-04)

- Label: [vendor]
- Source: research/pool/DIGEST.md
- Staged at: `chain-inbox/pool/README.md:21`
- **faithful to its source: cannot tell.** No source text is available to verify the listing.
- Judged in run 47420291326 on 2026-12-04, model gpt-6-luna, prompt j4
- First listed here: 2026-12-05

### PD16

> First reading: Samsung lists SM-F966U1 (XAA): F966U1UESECZK2/F966U1OYMECZK2/F966U1UESECZK2, Android 17 . Compare with the phone's own build (Settings › About phone › Software information) (2026-12-04)

- Label: [vendor]
- Source: research/pool/DIGEST.md
- Staged at: `chain-inbox/pool/README.md:22`
- **faithful to its source: cannot tell.** No source text is available to verify the listing.
- Judged in run 47420291326 on 2026-12-04, model gpt-6-luna, prompt j4
- First listed here: 2026-12-05

### PD23

> crueter/GameHub-8Elite-Drivers has moved: https://github.com/crueter/GameHub-8Elite-Drivers now answers as eden-emulator/GameHub-8Elite-Drivers. Update the registry and the citations (2026-12-04)

- Label: [doc]
- Source: https://github.com/crueter/GameHub-8Elite-Drivers
- Staged at: `chain-inbox/pool/README.md:29`
- **faithful to its source: cannot tell.** The excerpt identifies the new repository but does not establish that the old URL moved there.
- Judged in run 47420291326 on 2026-12-04, model gpt-6-luna, prompt j4
- First listed here: 2026-12-05

### PD24

> fex-k1r0h has moved: https://github.com/K1r0h/FEX now answers as K1r0h/FEX-xla. Update the registry and the citations (2026-12-04)

- Label: [doc]
- Source: https://github.com/K1r0h/FEX
- Staged at: `chain-inbox/pool/README.md:30`
- **faithful to its source: cannot tell.** The excerpt identifies the new repository but does not establish that the old URL moved there.
- Judged in run 47420291326 on 2026-12-04, model gpt-6-luna, prompt j4
- First listed here: 2026-12-05

### PD25

> gamehublite/gamehub-oss has moved: https://github.com/gamehublite/gamehub-oss now answers as slickdaddyy/gamehub-oss. Update the registry and the citations (2026-12-04)

- Label: [doc]
- Source: https://github.com/gamehublite/gamehub-oss
- Staged at: `chain-inbox/pool/README.md:31`
- **faithful to its source: cannot tell.** The excerpt identifies the new repository but does not establish that the old URL moved there.
- Judged in run 47420291326 on 2026-12-04, model gpt-6-luna, prompt j4
- First listed here: 2026-12-05

### PD26

> whitebelyash/freedreno_turnip-CI has moved: https://github.com/whitebelyash/freedreno_turnip-CI now answers as whitebelyash/AdrenoToolsDrivers. Update the registry and the citations (2026-12-04)

- Label: [doc]
- Source: https://github.com/whitebelyash/freedreno_turnip-CI
- Staged at: `chain-inbox/pool/README.md:32`
- **faithful to its source: cannot tell.** The excerpt identifies the new repository but does not establish that the old URL moved there.
- Judged in run 47420291326 on 2026-12-04, model gpt-6-luna, prompt j4
- First listed here: 2026-12-05

### PD27

> zFitness/nx2androidX has moved: https://github.com/zFitness/nx2androidX now answers as zFitness/nx2arm. Update the registry and the citations (2026-12-04)

- Label: [doc]
- Source: https://github.com/zFitness/nx2androidX
- Staged at: `chain-inbox/pool/README.md:33`
- **faithful to its source: cannot tell.** The excerpt identifies the new repository but does not establish that the old URL moved there.
- Judged in run 47420291326 on 2026-12-04, model gpt-6-luna, prompt j4
- First listed here: 2026-12-05

### PD28

> FEX has 1 release newer than the research knows (FEX-2611): FEX-2611.1 (11 Nov 2026)  https://github.com/FEX-Emu/FEX/releases/tag/FEX-2611.1 (2026-12-04)

- Label: [doc]
- Source: https://github.com/FEX-Emu/FEX/releases/tag/FEX-2611.1
- Staged at: `chain-inbox/pool/README.md:34`
- **faithful to its source: cannot tell.** The excerpt confirms FEX-2611.1 and 11 November, but not the comparative count.
- Judged in run 47420291326 on 2026-12-04, model mai-code-2-flash, prompt j4
- First listed here: 2026-12-05
