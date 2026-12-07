# The sections that needed a label, staged for the chain

**Result.** Every section the queue still listed after the first batch has been read and staged here: 913 sections (the 870 it marked "needs a label", and 43 that appeared after the first batch was cut: report 14's pages, the corrections log and one page of report 13) in 123 slice files. They hold 1,345 data lines, 147 logic lines and 83 open items. 405 data lines were read again at their outside origin and 307 in a file of this repository; 633 were read only in their report and say so. 418 sections staged no line: their rows name the chain or staged lines that already hold their facts. With this batch the queue lists **no section as ready or as needing a label** (`python3 kit/f7.py chain queue`).

Two readings of the phone's own stored logs matter most, and both were counted again in the logs by the session that ran the staging:

1. **In a light scene the frame rate followed the CPU cap, not the GPU cap or the thermal status.** In Link's house in run E (4 Dec, cooler on, thermal status 0 throughout) the 162 five-second windows ran a median 24.6 fps with cpu0–5 capped at 1,996 MHz, 26.8 at 2,227, 28.75 at 2,400 and 30.0 at 2,745 (TAD29). So the start check's CPU mark of 4 Dec, "1,996 / 1,958 MHz or higher", passed windows that cannot hold 29 fps (TAL1; the kit dropped the mark on 5 Dec, CPD1): against D5.30 as a pass rule and C5.13's "a cool start buys GPU clock, not CPU clock".
2. **At the 20 fps cap the village view ran Ocarina in slow motion, cooled or not.** Each `frame step: game time` line there read 0.586 to 0.639 of real time in run A (thermal status 3) and 0.596 to 0.618 in run E, the last two lines wholly at status 0 with the GPU cap at 1,200 MHz: about 12 pictures a second (TDD6, TCD10). More cooling cannot give "20 outdoors" at Draw distance Auto; only less work a frame can (TDL1): against C7.1 as it stands.

Nothing here is in the chain or in `research/STATE.md`: folding in is the owner's call ([`../README.md`](../README.md), "Folding in: the protocol"). This folder was prepared by hand on the session branch `ccr-8daea183-5ma1pb`, outside the stager's claim protocol, while the stager waited on the judge's gate: **its sections must not be staged again.**

## How to use it

- **A program or an agent:** read [`../STAGED.json`](../STAGED.json): every line of this folder is there with its text, labels, check level, source and the chain lines it names.
- **A session folding lines in:** start from "What changes" below, then take the slice for the link you are folding into (the file names give the research folder and the link). Check each line at its source before it goes in: `report` lines were only read in their report.
- **`Checked` in these slices:** `src` means the stager opened the outside origin (a pinned upstream tree under the commits of [`expert/pins.json`](../../expert/pins.json), a public raw file, the public mirror of Banana Native v0.3.54) and found the fact there; `repo` means it found it in a stored log, a source file of this repository or a verification note that quotes the origin; `report` means it was read only in the report.
- **A fact staged twice:** the line that says `staged again as X` in its `Belongs to` cell stands back for X (the plan counts it once); `overlaps X (...)` means the two lines share the named fact and each holds more; `differs from X (...)` means two stagings of one fact disagree and names both figures.

## What is here

| Source | Slices | Sections | Data | Logic | Open | Checked at the origin | Checked in the repository | Read in the report only |
|---|---|---|---|---|---|---|---|---|
| `research/12-fold7-heat-fix` (the phone's sessions, the F7 build's notes, the evidence files) | 11 | 123 | 196 | 41 | 19 | 56 | 121 | 19 |
| `research/fps` | 17 | 207 | 344 | 28 | 15 | 58 | 53 | 233 |
| `research/adreno-830` | 17 | 175 | 246 | 28 | 12 | 92 | 86 | 68 |
| `research/13-measurement-gaps` | 8 | 55 | 134 | 19 | 22 | 45 | 14 | 75 |
| `research/objects` | 10 | 68 | 119 | 10 | 5 | 81 | 6 | 32 |
| `research/` top pages (reports 01, 02, 04–07, 10 and 11, `STATE.md`, `STALE-FIXED.md`) | 17 | 125 | 195 | 15 | 7 | 41 | 2 | 152 |
| `research/13-banana-native`, `13-fold7-firmware-and-android`, `13-wine-proton` | 10 | 28 | 42 | 1 | 0 | 5 | 2 | 35 |
| `research/14-gemini-measurement-gaps` (its pages and the raw answer) | 2 | 39 | 10 | 2 | 1 | 5 | 1 | 4 |
| `research/upstream-dxvk`, `vulkan`, `turnip-adreno830`, `gamenative`, `memory-maps`, `pool` | 20 | 66 | 41 | 1 | 1 | 17 | 12 | 12 |
| `expert/` (its top files) and `kit/` (`kit/gamenative`, `kit/wine`) | 11 | 27 | 18 | 2 | 1 | 5 | 10 | 3 |
| **All** | **123** | **913** | **1,345** | **147** | **83** | **405** | **307** | **633** |

By the weakest label of each data line: [doc] 563, [report] 160, [8E] 138, [other] 130, [inferred] 128, [lead] 81, [vendor] 81, [F7] 43, [F7-other] 21.

**The device labels follow the rule of 5 December 2026:** [F7] is the owner's phone only; another person's Fold 7 (a reviewer's unit, another owner's, a property dump, crowd figures) is [F7-other], with the line or its label saying whose; [8E] is another Snapdragon 8 Elite device that is not a Fold 7. This batch was staged before that rule, so on 5 December every data line with an [F7] label was read again: 56 rows here changed (45 from [F7] to [F7-other], NND3 split between the two, and 10 where another person's Fold 7 stood under an [8E] or [other] label alone: seven review-unit figures and three FauxVkDB rows). No [F7] line of this folder is another person's phone now.

**How it was done.** The sections were cut into 49 packages by research folder and likely link. One agent per package read each section in full, searched the chain and every staged folder for what was already held, looked for each remaining fact's origin and staged it with one label, its check level, its source section and the chain lines it adds to or contests. After each wave the new lines were compared with each other and with every older staged line: 38 lines stand back for another line and 68 carry an overlap note. Five notes repeat the same sub-heading names under every chapter ("Takeaway", "Cited Findings", "Gaps"), so 106 rows and 109 data lines in 21 slices cite the chapter and name the sub-heading after it; cited by its own words, such a sub-heading opens the first chapter's. The session that ran the agents then read 23 data lines again at their origin, and all held:

- in the stored logs: TAD29, TBD19, TBD24, TBD28, UHD3, TCD10, TDD1, TDD6;
- in the kit's code: TPD6, TPD7, TPD8;
- in upstream source at the named tag or pin: TQD12, TUD12 and TUD13 (GameNative v1.4.1), TSD48 (AOSP), KBD22 and UYD1 (Bionic), KGD5 (Dolphin), LDD1, LDD2 and LDD4 (Mesa's pinned tree), LCD1 (Linux v6.6), UED39 (the Vulkan change log).

## What changes

Most important first inside each group. Each names the staged lines to read; [`../PLAN.md`](../PLAN.md)'s last table lists every chain line a staged line contests.

**The phone's own logs** (stored logs read again; all [F7])

- **The CPU cap paces a light scene** (TAD29, TAL1; above). Judge a light scene by its frame rate and read both clock marks as notes. One session, with the cooler on.
- **Slow motion at the 20 cap outdoors** (TDD6, TDL1, TCD10; above). Between 20 and 30 fps at a 30 cap the game keeps full speed (TDD1). A floor test outdoors can read the `frame step: game time` line, 1.000 being the pass; `f7 heat log` does not count it yet.
- **A thermal status says little about speed** (TCD4, TCL2). In the second session of 2 Dec all 14 five-second lines read status 2 while the GPU cap fell from 1,200 to 389 MHz and the CPU caps from 3,072 / 3,840 to 960 / 1,017 MHz in about 73 s. Contradicts D5.42's last sentence (no CPU cap above 2,227 / 2,246 in any record).
- **The warm-up list has finished once** (TKD3): the same 2 Dec log ends its prewarm with 3,283 of 3,473 pipeline keys in 65.3 s. Contradicts D18.32's "No log shows a finished list" and moves C5.8's status.
- **The overlay's dot was green at the cool starts** of 3–4 Dec (TCD7), against D5.24's "expected to be red even when it is cool".
- **Status 4 outlasted its own line on 1 Dec** (TAL2): it stayed set at 46.2 to 46.8 °C, under its 47.0 °C trip.
- **Both measured cool-downs ran at about the model's folded rate**, though the phone was open (TBL5; D5.34, S5.2).
- **GPU work a frame in the 1 Dec log spans 33 to 77 million cycles** across its eleven heavy windows and sorts by draw count (JAD1, JAD2), against D5.21's one figure of 46 million and D5.5.
- Also: texture pool reads work on this driver (KPD19); the FPCR fix is active (KQD4); the phone has issue #661's trigger, `push descriptors yes (32)` (KTD12); the middle map readings of the 1 Dec log and their time base (NFD2).

**Banana Native and Ocarina**

- **The half-speed opening movie is the base's movie rule, not the cap** (TDD5, TCD12): v0.3.54 steps a playing movie at 30 whatever cap is set; upstream's later commit `9f824c7d` steps fast movies at 60 and is not among the F7 picks. Qualifies S18.3's note on D18.42.
- **Build 4's 20 fps hold has never been tested**, by a test or a session (TDD8, TCD9); its code is the frame-step half of the rejected heat governor behind another trigger (TCD15).
- **A live control file, `ctl.txt`**, that the chain, STATE.md and the kit do not mention (TCD18); whether adb can drive it on this phone is open (TCO1): one cool session could then hold both arms of a live switch's A/B.
- **Show the log over the game shows only the newest 8 lines** (TBD27, TBO4), and there are two Share log rows; a log neither shared nor pulled is gone after ten more starts of that game (TBD25).
- **Use fast cores** (the game's page › Performance › Advanced; off by default) re-places the replay thread on the cores with the highest top clock every few seconds (TFD3); its source calls it unmeasured.
- **Full game speed does nothing for Ocarina**: its profile has no `fps_decouple` row (UCD1).
- Upstream's packing notes record a Prepare on a Galaxy Z Fold 7, Mario Tennis Fever's 35,045 shaders in about 14 minutes (THD8): D3.18's "Neither runner has published a Fold 7 measurement" is too wide as worded.
- The first release under the new key was targeted for the week after 2 Dec (KQD14; STATE's open item 9 says no earlier than about 12 Dec). "Suspended" is not established for the project's old home (LAD1 against D18.2). Anka Native's Android app is GPL-3.0-or-later as a whole (KKD2; report 06 says MIT).
- A GPU clock floor is already in v0.3.44's notes (USD1); D18.23 dates the cap-driven floor to v0.3.51 and TQD29 to v0.3.50. Undecided: the release page decides.

**The GPU, its drivers and the Windows layers**

- **Upstream DXVK 2.7 and 2.7.1 require `VK_KHR_pipeline_library`** (JHD3), which the Qualcomm driver dump of another 8 Elite phone lacks; GameNative's public wrapper fakes it for DXVK from 2.7 (UUD9). Contradicts D14.3 for 2.7.x. Open: whether dxvk-gplasync 2.7.1-1 starts on the System driver (JHO1). On Turnip nothing changes (JHL1).
- **Wine's fsync most likely cannot run inside an Android app**: `futex_waitv` is not on Bionic's seccomp allowlist for apps (UYD1, KBD22, UYL1). Doubts D13.35's "fsync"; one launch would show it (UYO1).
- **A no-root trace could most likely record every CPU cap step** (LCD1, LCL1): Linux 6.6 emits `power/cpu_frequency_limits` whenever a CPU policy's limits change, Samsung's cap driver sets its limit that way, and Android lets the shell enable the event (XJD6, staged). It corrects report 14's check, which passed "tracing gives the clock, not the cap". Untested on the phone.
- **GameNative's presets turn on x87 reduced precision** in Intermediate, Performance, Extreme and Denuvo (TUD12, TUD13): every GTA V run on Intermediate has used 64-bit x87.
- **On a Samsung phone GameNative never tries its PServer power driver** (TZD1), so the CPU-governor and clock controls that need it never run on the Fold 7. Its adaptive cap steps up as well as down (TRD12).
- **V30 stops at shader model 6.6** because its branch lacks two extensions; a Turnip built from Mesa main after 8 Nov 2026 would most likely report 6.7 (UUD3, UUD4, UUL1). V30 most likely also lacks Mesa `789e7651610` and its fix, which landed after its base (LDD2).
- **VKD3D-Proton v3.2 exists**, with the descriptor heap as default (ULD1): answers part of O15.3. The Vulkan specification reached 1.4.370 on 4 Dec 2026 (UED39), so D11.26's "newest" is out of date.
- **The kernel has more ways to slow the GPU than the logged cap shows**: a battery-current throttle in three steps, a thermal profile sent to the GPU's microcontroller, and a dropped bandwidth vote at the lowest step (UFD6, UFD7, UFD8, UFL1; read in the Galaxy S25+ kernel source, the Fold 7's own being unread).
- **Samsung's SELinux policy is wider than Qualcomm's reference** for apps and the shell (JCD1, JCL1): an "expected: refused" taken from the reference proves nothing either way.
- FEX limits `dc zva` zeroing to Ampere CPUs since FEX-2607 (UXD5): report 04's sentence is wrong. V38, R1, DXVK 3.1.1 and VKD3D 3.1 entered GameNative's list on 4 Nov 2026 (NBD1). The default Wine package's size and hash, to compare a later download against (NPD1). The GLES string tells One UI 8.5's driver from One UI 9's (NND3).
- **Dolphin:** Import User Data deletes the whole user directory first (KGD5; reports 02 and 03 say otherwise, the kit already warns). The colour work-around is in development builds from 2609-57 of 4 Oct 2026 (UPD2).

**Measuring and proving**

- **Under a 30 cap the kit's 1 % low can only read 30, 24 or 20**, so `f7 repeat`, `f7 compare` and `f7 ab` can name false winners on it (KZD51, JAD24, KZL2): judge late frames per minute.
- **Passing sessions bound little**: if all of n pass, the share of failing sessions is bounded at one-sided 95 % only below 78 % for 2, 45 % for 5 and 26 % for 10 (JBD5), against L7.19's two passing runs. Late frames that come in bursts fail the strict test by chance far more often (JAD21).
- **GameNative's telemetry medians are not gameplay rates** (TTD6, TTL1): the heavier Enhanced reads higher than Legacy on the same devices.
- **The 13.8 to 16.7 W "flat out" figures behind D5.9 are plug-side at maximum brightness**; the same phones' battery-side sustained mean is 4.2 to 5.2 W (TND8, TNL2). The conclusion stands; the multiple shrinks.
- **The chip's own heat limits are 95 to 115 °C** in Qualcomm's reference tree (KZD11): play on this phone is limited by the skin's 45.0 °C line and Samsung's policy (KZL3).
- A Galaxy S25 log shows the same 1,996 / 1,958 MHz pair at thermal status 1 (KWD2): adds to C5.13. `device_config put game_overlay` is not adb-writable (TSD48). A second cause of "Activation Required" to rule out, the linked Rockstar account (TUD23). On the AYN Thor the GPU at its top clock gave +22 % overall, where D1.9 holds only pass 4 (KMD5).

**Claims that lose, kept as leads so they are not staged again.** Raw report 10's unsourced figures stand against sourced chain lines and lose: KBD23 (D10.38), KDD25 (D3.12), UYD2 (D10.20), TVD7 (D7.25), TXD14 (D3.10), UZD35. IGN's "nearly 60 %" drop for the Fold 7 was never read at its origin (TDD12): D1.11 rests on a lead there.

**Two stagings that disagree** (both kept, each names the other): JQD2 against XFD4 and NND5 (One UI 9 on US carrier models from about 5 Oct or from 2 Oct), KED11 against D3.12 and KDD14 (Anka's Prepare: about 3 hours or 2 to 2.5), KED14 against YBD10 (the figures report 10 and FPS 04 give for Mesa's zero-timeout fix; neither is in the commit), KPD7 against KUD2 and KWD1 (whether issue #248 has a log: it is an attachment).

## What was not done

- **633 data lines were read only in their report.** Most outside pages (reviews, forum posts, release and issue pages) could not be opened from the session that ran this; each such line says `report` and still owes a reading at its source before it is folded in.
- **No report was corrected.** 82 slices list 244 places where a report says what its source contradicts ("Corrections found"). Each needs its source read again before the report changes, then a row in `research/STALE-FIXED.md`.
- **Nothing was run on the phone.** Every [F7] line is a reading of the phone's stored logs and result files (TDD23 cites a log that is not stored, through a patch's description).
- **TQD29 against D18.23** (v0.3.50 or v0.3.51) is undecided; one citation, "Levers" in `fps/notes/device-cooling-charging.md`, opens at the file's title.
- **The 757 lines of the first batch that were read only in their report** are untouched: the judge's "faithful" verdict and the folding session still owe them.
