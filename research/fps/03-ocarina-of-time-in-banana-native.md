# FPS research 03: Ocarina of Time (Switch 2) in Banana Native: what holds 30 fps and what does not

> *Corrected 3 Dec 2026:* 18 statements below were overturned by later work; each is marked where it stands.

> Compiled on 2 December 2026 for the Galaxy Z Fold 7, US unlocked model SM-F966U1 (Snapdragon 8 Elite for Galaxy, Adreno 830, 12 GB or 16 GB RAM, no root, bare phone). The owner's unit has 16 GB and runs Android 16 (SDK 36), not One UI 9 / Android 17, with Qualcomm's driver 512.800.39 [F7]. It covers the 2026 Switch 2 remake of *The Legend of Zelda: Ocarina of Time*, run from the owner's own dump in Banana Native and in the Banana Native F7 build from this repository: project state, frame-rate rules, measurements, settings and expectations. Nobody has published a measurement of this game on a Fold 7; the owner's own logs of 1 December 2026 are the only Fold 7 data, and every one of those sessions started hot. Labels: **[F7]** measured or read on the owner's Fold 7 (SM-F966U1) and nothing else · **[F7-other]** measured or read on another Fold 7 (a reviewer's unit, another owner's phone, a database or telemetry entry), named in the text · **[8E]** measured on another Snapdragon 8 Elite / Adreno 830 device, not a Fold 7 · **[other]** measured on other hardware · **[doc]** read in source, release notes or documentation · **[vendor]** vendor statement · **[report]** user report · **[inferred]** reasoning from sourced facts · **[lead]** unverified.

## Bottom line

- **No evidence supports a 30 fps floor everywhere for 20 to 30 minutes on a bare Fold 7.** Expect 30 fps in menus, indoors, in dungeons and on light Kokiri paths only while the phone is cool, and 20 fps or less in Kokiri village, Hyrule Field and Castle Town: a fan-cooled AYN Odin 3 with this chip ran those three at 20.0, 20.1 and 22 fps [8E].
- **The owner's Fold 7 has been measured, but only hot.** All four sessions of 1 December started at thermal status 2 to 4 [F7]. Menus, the title and movies held about 30 fps at every status (medians 29.9 and 30.0 at status 2 and 3; 27.7–30.2 at status 4). In the F7 build at status 3 the GPU was capped at 443–607 MHz in play and Kokiri ran 6.0–17.9 fps (light views 14.7–17.9, dense village views 7.4–8.6); at status 4 the cap was 160–222 MHz: a scene load ran 3.8–6.8 fps and the 3D scene after it 2.8–4.6 [F7] (*Corrected (3 Dec 2026):* not 0.5–6.8; the 0.5 window held a trip out of the app). The official app's morning session, started at status 2, ran a median 29.7 fps in light scenes and 17.7 in open ones [F7]. A cool start has not been measured.
- **Start cool before anything else.** Once the phone was hot the system, not the app, set the clocks, and no setting raised them [F7]. Use report 12's start check ([02-start-cool-checklist.md](../12-fold7-heat-fix/02-start-cool-checklist.md)).
- **The game shows only 60, 30 or 20 fps.** A frame that steadily costs more than about 34–35 ms is shown for 50 ms [inferred]. The Odin 3 had 1.4–3.3 ms to spare at a light Kokiri spot [8E]. *Corrected 3 Dec 2026 ([chain link 7](../../chain/07-thirty-fps-floor.md), D7.33, D7.34):* at a 30 cap the hold never passes 2 vsyncs, so a scene that misses does not drop to an even 20: a frame over 33.3 ms is shown late, at the panel's next refresh (41.7 ms at 120 Hz, 50 ms at 60 Hz), an uneven 20–29 fps [doc]. Only from a 60 cap does the hold rise to 3 vsyncs (20 fps); for an even 20, cap 20.
- **The owner runs the Banana Native F7 build from this repository** ([banana/README.md](../../banana/README.md)): v0.3.54 plus upstream #629, #776, #661 and #697 and its own patches. It installs next to the official app and takes its exported pack. The official v0.3.54 (28 Nov 2026) is still the newest release; the next one installs as a new app: back up saves first [doc].
- **Settings:** **Recommended**, **Frame rate cap** 30 in interiors and light scenes and 20 before open areas (Kokiri village, Hyrule Field, Castle Town), or 30 there only where a run shows it holds (the default is 60), and off: **Quality**, **Max resolution**, **Texture pool x2**, **Full vegetation**, **Keep GPU clock up** and frame generation. **Keep cave walls (Qualcomm)** is off in the official v0.3.54 and on by default in the F7 build, where it costs frames and its test is pending (section 5).
- **Margin comes from the distance settings.** Five together cut the Kokiri frame from 30.0 to 19.9 ms on the Odin 3, with bare distance and white haze [8E]. Even that frame needs a GPU cap above about 650 MHz to hold 30 [inferred] (*corrected 3 Dec 2026*, [chain link 7](../../chain/07-thirty-fps-floor.md), L7.16: about 630 MHz, 19.9 ms × 1,050 / 33.3, as in section 7's table), more than the owner's phone allowed in play at thermal status 3 [F7].
- **Stay on the System driver** (on the owner's phone Qualcomm 512.800.39, `0x80320027` [F7]), and read the `[vk] driver:` log line before trusting a driver test.
- **Measure from a cool start** ([report 07](07-proving-a-30-fps-floor.md)). Memory matters too: the F7 build's first save load from an empty pipeline cache was closed by Android on the owner's 16 GB phone [F7], most likely for memory [inferred] ([report 06](06-memory-and-platform-stability.md); *corrected 5 Dec 2026*, chain D5.12: the log stops with no crash, GPU-hang or exit line). The order of work is in [report 01](01-action-plan.md).

## 1. Where the project stands

**Home and hand-over.** The project's own home is `https://git.eden-emu.dev/Wick3dPhant0m/BananaNative`. The repository moved there on 30 November 2026, when the founder handed over to a new lead maintainer. The older `moceure` address redirects to it, and the GitHub account is suspended [doc]. Copies exist; none is a release channel, and none is named here.

| Build | Date | Contents [doc] |
|---|---|---|
| v0.3.54 (Stable) | 28 Nov 2026 | The v0.3.51 code of 22 Nov plus the hand-over notice: "has no other changes" |
| v0.3.55-preview | 28 Nov 2026 | The preview line of 23–24 Nov plus the notice. It has lower memory caps on 12 GB phones and was tested only for "boot and play with no crash" |
| `android` branch | 2 Dec 2026 | 696 commits ahead of v0.3.54 and rising; no build workflow, so no nightly builds |

The next release comes "at least two weeks after" 28 November, is signed with a new key and installs once as a new app: back up saves and export the pack first [doc].

| Merged, unreleased | Change | Why it matters here | In the F7 build | Evidence |
|---|---|---|---|---|
| #629 (30 Nov) | **Keep cave walls (Qualcomm)** splits the depth pass at every third occlusion report | Hyrule Field 11.9 → 16.2 fps in one warm sweep, which has no option-off arm | yes | [8E] AYN Odin 3 |
| #700 (30 Nov) | Texture-cache switches, mostly off by default | Low-memory kills on 12 GB (section 8) | no | [other] AYN Odin 2 (Adreno 740) |
| #776 (1 Dec) | The driver's host blocks come from one arena | The memory-map crash (section 8) | yes | [8E] AYN Odin 3 |
| #710 (30 Nov) | GPU clock floor off by default on Adreno 830 kernels unless **Keep GPU clock up** is on | Less heat under a cap | no: its own floor follows the frame instead (section 7) | [doc]; from the notes, not fact-checked |

**The F7 build** [doc]. The owner runs Banana Native F7 from this repository ([banana/README.md](../../banana/README.md)): v0.3.54 plus upstream #629, #776, #661 (the Kokiri shards; still open upstream), #697 (graphics pipelines prewarmed first) and the bounded pipeline waits of 24 November. Its own patches put **Keep cave walls (Qualcomm)** on by default with Qualcomm's driver, make fewer compiles at once when memory is short, let the GPU clock floor follow the frame (section 7), size the mesh arenas so a submission no longer runs out, fix the ground mist's NaN cloud (#662), add occlusion flip counters, four live A/B sliders, battery temperature and charging to the log, and show a notice at a start on a warm phone. It installs next to the official app as `dev.nxnative.android.f7`, takes the official app's exported pack with no new Prepare, and starts with an empty pipeline cache. The logs of 1 December come from two earlier F7 builds (`fa69b84`, `775548bf`); no log from the build now in the repository has come yet.

**Which build to use today.** The F7 build, which the owner already runs and the kit's manifest names as the preferred one: it has the memory-map fix (#776) and fewer first-visit stalls (#697), and it costs frames while **Keep cave walls** stays on (section 5). #700 and #710 are in neither app. Keep the official Stable v0.3.54 (**Settings › Updates › Update channel**) beside it; the Odin 3 figures in section 3 were taken on that code or on test builds based on it. On a 12 GB phone only the Preview channel has the 12 GB caps; their effect is unmeasured, and a preview "may break a game" [doc]. First starts mislead: expect 1–20 fps until the pipeline cache fills, and again after a driver change [doc]. *Corrected 3 Dec 2026 (Banana Native v0.3.54 (41b24b42ee, public mirror github.com/Kaoz625/BananaNative), `dm/gfx/vk_android/vka_pso.c` lines 141–238, read 3 Dec 2026; [chain link 3](../../chain/03-ocarina-runner.md), D3.21):* again only on a driver with no cache of its own yet, or on a new build of it (as after a firmware update). Each driver keeps its own pipeline cache, so switching back to a driver already warmed starts warm.

## 2. How the frame rate works in this game

| Item | What holds | Evidence |
|---|---|---|
| Frame step | The cap's hold: 1, 2 or 3 vsyncs of 1/60 s (60, 30, 20 fps). At a 30 cap it never passes 2: a late frame shows at the panel's next refresh, and the game keeps real-time speed down to 20 fps (*corrected 3 Dec 2026*, [chain link 7](../../chain/07-thirty-fps-floor.md), D7.33, D7.34: it said 60, 30 or 20 fps, each frame held for 1, 2 or 3 vsyncs at real-time game speed) | [doc]; [F7] (the 23:30 log at a 30 cap) |
| The line for 30 | Three late frames in a row, with the last 30 late on average, raise the hold, but only from a 60 cap. At a 30 cap a frame is late past 0.1 vsync (1.7 ms) over its 2-vsync hold, and late frames do not raise the hold there: frames of 34–50 ms show as an uneven 20–29 fps at 60 or 120 Hz, and the owner's 23:30 session at a 30 cap logged no `frame step: hold` line (*corrected 3 Dec 2026*, [chain link 7](../../chain/07-thirty-fps-floor.md), D7.33, D7.34: it said steady frames above about 34–35 ms show at 20 fps) | [doc]; [F7] (the 23:30 log) |
| Back to 30 | Only from a 60 cap: 30 frames in a row within 0.85 of 2 vsyncs, 28.3 ms, in v0.3.54 and the F7 builds (31.7 ms is upstream's later `FSTEP_FIT` 0.95). At a 30 cap the hold never rises (*corrected 3 Dec 2026*, v0.3.54's `dm/gfx/nvn/nvn_fstep.h` line 36, `FSTEP_FIT 0.85`, which the F7 builds keep; [chain link 7](../../chain/07-thirty-fps-floor.md), D7.33: it said about 31.7 ms) | [doc] |
| A miss | At a 30 cap a frame that misses its 33.3 ms slot is shown at the panel's next refresh: 41.7 ms at 120 Hz, 50 ms at 60 Hz, at least 66.7 ms at 30 Hz. At 60 Hz an average of 28.6 fps means 10% of the frames took 50 ms (*corrected 3 Dec 2026*, [chain link 7](../../chain/07-thirty-fps-floor.md), D7.33; [FPS 05](05-frame-pacing-frame-generation-upscaling.md), "Added 3 Dec 2026 (chain link 7)": it said a frame shown for 50 ms) | [doc]; the 28.6 fps example is [inferred] |
| Game speed | Tied to the frame rate, which is why the step exists. In Swap2-Native a 21 fps game without the step ran at about 0.7 of real time; held at a steady 20 fps it ran at real time | [8E] POCO F7 Ultra |
| Cap list | **Frame rate cap** lists 60 / 45 / 40 / 30 / 20 (settings wiki; two other pages show shorter lists). 45 and 40 run at 30. The default is 60 since 11 Nov 2026 | [doc] |
| Other switches | No heat-driven cap exists on Android. **Hold 60 fps** (documented inconsistently for this game; "a cap of 30 still wins") and **Unlocked frame rate** ("Does not raise fps") do not raise the floor. *Added 3 Dec 2026 ([chain link 3](../../chain/03-ocarina-runner.md), D3.23):* v0.3.54 and the F7 builds offer Hold 60 fps only to games whose profile sets `fps_steps`; Ocarina's does not, so its pages show no such switch and the launcher never turns it on | [doc] |
| The real console | Targets 60 fps and holds it, docked and handheld | [other] Nintendo Switch 2; Digital Foundry as relayed by two outlets, 4 Nov 2026 |

**Why set 30 when the step adapts by itself.** The cap adds no frames; it removes heat. In the released code "The GPU clock floor and the power hint follow an active frame rate cap" [doc]. In Link's house the capped game ran 30.0 fps as the phone went from 51 to 62–64 °C; uncapped it ran 37–38 fps cool and 27–32 fps hot, and the phone reached 74 °C [other] (the project's test phone, an Adreno 840 device; the section names none). The path is game page › **Performance** › **Speed** › **Frame rate cap**. A cap of 20 is a real entry too.

The step counts 60 Hz vsyncs whatever the panel does. What the Fold 7's panel does with the app's 30 fps request is still not settled: in the owner's logs the panel reading went stale after the first 300 presents, and the F7 build 3 now reads it live ([banana/README.md](../../banana/README.md)) [F7] ([report 05](05-frame-pacing-frame-generation-upscaling.md)).

## 3. What has been measured on this chip

Rendered frames, frame generation off. More rows are in [notes/ocarina-measurements.md](notes/ocarina-measurements.md).

### 3.1 The owner's Fold 7, 1 December 2026: every session started hot [F7]

| Session | Build and settings | Start and course | GPU cap in play | fps | End |
|---|---|---|---|---|---|
| 08:05, 19 minutes, 364 s of play | official v0.3.54; **Recommended**, 30 cap, **Draw distance** 150, **Fog at the cut** Light | thermal status 2 five seconds after launch; status 1–2 for the first 4.7 minutes of play, then 3 | 1,200 MHz as play began; 607–967 at status 2; 389–607 at status 3 | light scenes median 29.7; open scenes 17.7; 26.6 at status 2 and 20.7 at status 3 | closed by Android during a trip out of the app |
| 22:23, 83 s | F7 `fa69b84`, first save load on an empty pipeline cache | status 2, headroom 0.89 | 443–660 (menus and the load) | menus 29.9 | closed by Android after a 35.7 s frame, most likely for memory [inferred; corrected 5 Dec 2026] |
| 23:20, 81 s | F7 `fa69b84`, **Keep cave walls** on | status 3, headroom 1.00, throughout | 443–607 | menus 30.0; Kokiri light views (800–1,200 draws) 14.7–17.9; dense village views (2,400–3,430 draws) 7.4–8.6 | not recorded here |
| 23:30, 150 s | F7 `775548bf`, **Keep cave walls** on | status 4, headroom 1.16, throughout; started about 8.5 minutes after 23:20 ended | 160–222 | menus 27.7–30.2; a scene load 3.8–6.8, then the 3D scene 2.8–4.6 (0.5 in the window with a trip out of the app; corrected 3 Dec 2026) | stopped by the user |

No session started cool, so a cool-start frame rate and the time course of throttling on this phone are still unmeasured. *Corrected 5 Dec 2026 (staged in [chain-inbox](../../chain-inbox/2026-12-04-fold7-runs/data.md), RD18–RD20):* run A of 4 Dec started cool (headroom 0.70, bare, after a restart) and gives the time course: status 1 ten seconds after the save loaded, status 2 at 35 s, status 3 at 2 min 55 s, held to the end, with the GPU capped at 607–1,050 MHz. The sessions ran back to back, and the system, not the app, set the clocks: at status 3 the GPU kept 32–51 % of its 1,200 MHz top in play, at status 4 13–19 %, and in the 23:20 and 23:30 logs the CPU was held at 0.96–2.0 GHz [F7]. Gameplay was GPU-bound (busy 85–100 %): dense village frames needed 45–63 million GPU cycles, against the 15–20 million that 30 fps allows at 443–607 MHz [F7]. *Corrected 8 Dec 2026 (chain {{ours:L7.41}}, {{ours:C7.12}}):* true of these hot sessions; on 4 Dec the host CPU took 33.0 ms a frame in Link's house and 42–44 ms at the village porch, and the encoder about 60 ms there ({{ours:D5.66}}, {{ours:D5.73}}), so judge a scene against its CPU lines as well as its GPU line. The two F7 builds also differed from the morning's official app in ways that cost frames: **Keep cave walls** on, **Draw distance** at Auto (in the 23:30 log), and a cold pipeline cache that kept a compile thread busy beside the game [F7]. The readings are in [research/12-fold7-heat-fix/01-log-analysis.md](../12-fold7-heat-fix/01-log-analysis.md) (the 23:30 log line by line, and all four sessions), [banana/research/2026-12-02-build3/README.md](../../banana/research/2026-12-02-build3/README.md) and the `results` of `kit/manifests/oot-switch2.json`; the morning session's settings come from its record on the branch `claude/oot-fold7-first-session`.

### 3.2 Fan-cooled: AYN Odin 3, Banana Native v0.3.51 and test builds based on it, system driver 512.800.72, Performance preset [8E]

| Scene | Settings | fps | GPU time | Source |
|---|---|---|---|---|
| Kokiri standing spot | 60 cap (n = 3); 30 cap (n = 4) | 30.2; frame p50 34.148 ms | 30.0 ms at 1050 MHz; 31.9 ms | game note, 26 Nov |
| Kokiri path; forest exit; Deku Tree B1 | Keep cave walls at every third report; phone at thermal status 3 | 30; 30; 30 | 25.9–26.2; 23.9–24.1; 26.1–26.2 ms | PR #629, 24 Nov |
| Kokiri village; Hyrule Field; Castle Town market | Keep cave walls off; one standing reading each | 20.0; 20.1; 22 | not given | PR #629, 23 Nov |
| Castle Town gate | 3-minute scripted walk | 19.0–19.1 | not given | PR #776, 1 Dec |

Limits: the Odin 3 has active cooling [vendor] (relayed by press), and its driver (512.800.72) is newer than the owner's Fold 7's (512.800.39, April 2025) [F7]. The cap and thermal state of the outdoor readings are not stated. On a POCO F7 Ultra in Swap2-Native (custom Qualcomm 891.14), Hyrule Field with the grass drawn ran 25.1–25.3 fps and Castle Town about 14.5 fps [8E]. No source shows Kokiri village, Hyrule Field or Castle Town held at 30 fps on an Adreno 830 with the full picture.

### 3.3 Other thin Samsung phones in Kokiri Forest (DroidPlay Core unless noted)

| Device and state | Settings | fps | Clock and GPU time | Source |
|---|---|---|---|---|
| Galaxy S25 Edge, bare, 15 minutes from cold | Render scale 100% | 21.0–25.6; 28.0–28.8 a day later, with 3.5–5.9% of frames over 50 ms | cap at 832–734 MHz "from the first minutes"; 28–33 ms | DroidPlay Core game note, 18–19 Nov |
| same | 75% | 24.9–29.2; on the best build 30 for 9 minutes, then a decline | cap at 660 MHz when the decline began | same |
| same | 50% (854x480) | 26.5 on the main build; 30.0 for all 15 minutes on the "merged" build | about 25 ms at 734 MHz; battery 36 °C | same |
| Galaxy S25 Edge, already warm | 100% to 65% | 19.9–20.7 at every level | medians 525–734 MHz | PR 421, 12 Nov |
| Galaxy S25, 12 GB, Banana Native 0.3.22: a player's log of about 192 s | 30 cap, Keep cave walls on | median 30 of 13 readings; last 5 s window 17.8 | last window: GPU busy p50 / p90 31.0 / 87.0 ms; thermal status 2 at every reading | issue 264, 14 Nov |
| Galaxy Z Fold 8 (Adreno 840), 13 minutes from cool | full settings; then Render scale 75% with Fewer plants | 20.4 and 21.1; then 29.1–30.0 from minute 3.5 | 37–38 ms at 500–612 MHz; thermal status 2 within 2 minutes | DroidPlay Core game note, 18 Nov |

The S25 Edge and S25 rows are [8E]; the Fold 8 has a faster chip and is [other]. DroidPlay Core is another runner, so its GPU times are not comparable with Banana Native's.

### 3.4 Thermal records, and how short they are

No run of 20 minutes or more with thermal or clock data exists for this game on any Snapdragon 8 Elite device (searched on 2 Dec 2026) [doc]. On the owner's Fold 7 the longest session had about 6 minutes of play [F7]. The longest elsewhere are the 15-minute S25 Edge runs, 7 minutes in Link's house on a POCO F7 Ultra (28.5 fps; CPU zone 98.0 °C, which its note blames on memory paging) and the 192 s Galaxy S25 log [8E]. On other chips, an Adreno 840 phone reached thermal status 3 within 5 minutes of walking Hyrule Field, and an AYN Thor (Adreno 740) ran 36 min 46 s at a rendered median of 19.7 fps while frame generation displayed 59.0 [other].

## 4. Why outdoor scenes sit at 20

**Where the GPU time goes.** One profiled frame of Hyrule Field with the grass drawn (POCO F7 Ultra, Swap2-Native on custom Qualcomm 891.14, 22 Nov 2026) took 35.6 ms of GPU: 20.5 ms in 195 draw passes, 8.0 ms of mesh-shader fallback and 6.5 ms of the game's own compute. The note concludes: "30 fps needs 3-5 ms off the GPU on either driver" [8E].

**The mesh fallback** is 22% of that frame, more than the shortfall. On Turnip V39, switching all mesh draws off took the scene from 37.2 ms and 23.2 fps to 26.3 ms and 30.0 fps (one run per arm), with much of the foliage gone [8E]. No driver offers a faster path:

- No Qualcomm driver for this chip has mesh shaders [F7] [F7-other: FauxVkDB, an SM-F966U] [8E].
- Turnip v27.0.0-R3 emulates them. Its path gained 0.25–1.1 ms over the runner's own, and the driver stayed about 20% behind Qualcomm's [8E].
- On an Adreno 840, which has hardware mesh shaders, Kokiri ran "at the same 26-29 fps" on both paths [other]. The hardware path carried a workaround, so this is not a clean test.

**Pixels** are a small share at full clock: a 540p scene cut to 360p saved 3.4 ms in Hyrule Field in Swap2-Native [8E]. The load is draws: about 2,600–2,760 a frame on a Hyrule Field walk [other] (Adreno 840 phone). On the owner's Fold 7, dense Kokiri village views had 2,400–3,430 draws and needed 45–63 million GPU cycles a frame [F7].

**The CPU replay thread** comes second in normal play: 16.8 ms of recording against 36.5 ms of GPU at 3,222 draws in a Fold 8 log [other]. Capped CPU clocks can put it first. An Adreno 840 phone fell from 30 to 20 fps with its main cluster capped at 2.0–2.23 GHz of 3.63, in a game the page does not name [other]. The Galaxy S25 log ends with 54.9 ms of recording a frame, in a run that was also building pipelines and losing free memory [8E]. On the owner's Fold 7 at thermal status 3, light views spent 55–68 ms a frame recording against 47–59 ms of GPU at 443 MHz, in a session that was also compiling pipelines; holding 30 there needs near-full CPU clocks as well, which means a cool phone [F7]. One report points the other way: about 30 fps for 5.5 minutes on a POCO phone with this chip and the CPU near 1.5 GHz, on an older, lighter build [report].

**Clocks multiply everything.** On the Odin 3 one view cost 28 ms of GPU at about 1050 MHz and 39 ms under a 734 MHz cap: 30 fps against 20 [8E]. The cost followed the inverse of the clock closely (1.39 against 1.43). The owner's 23:30 log shows the same: 285–305 ms of GPU at 160 MHz and 209–211 ms at 222 MHz both scale to about 41–44 ms at 1,100 MHz [F7].

## 5. The levers, ranked

| Setting as the app shows it | Where | Value | Measured effect | Device | Picture cost | Evidence |
|---|---|---|---|---|---|---|
| **Recommended** | game page, card "Recommended for this phone" | tap | Sets **GPU driver** System, **Resolution** Performance and **Full vegetation** off. The documents list no cap and no distance among its values. In the F7 build it also turns **Keep cave walls (Qualcomm)** on with Qualcomm's driver | n/a | 960x540 scene, less grass | [doc] |
| **Quality**, **Max resolution**, **Texture pool x2**, **Full vegetation** | Performance › Picture › Resolution; Game › Game options | off | Together about 15 ms more a frame at the Kokiri spot | AYN Odin 3 | none | [8E] |
| **Frame rate cap** | game page › Performance › Speed | 30 in interiors and light scenes; 20 before open areas (report 12), or 30 there only where a run shows it holds | No extra frames; a cooler phone (section 2). A 20 cap's saving is unmeasured | Adreno 840 phone | none | [other] |
| **Keep cave walls (Qualcomm)** | Game › Game options; live in the in-game panel's Performance section, a checkbox above the live sliders (*corrected 3 Dec 2026*, Banana Native v0.3.54 (41b24b42ee, public mirror github.com/Kaoz625/BananaNative), `SidePanel.java` lines 737–750, read 3 Dec 2026; [chain link 6](../../chain/06-ocarina-picture-and-build.md), D6.29: it said the General tab, which holds no game option; no F7 patch changes the panel, so the official app has it there too) | off in the official v0.3.54. F7 build: on by default; report 12 leaves it on and turns it off in open fields only if 20 fps is not held; its A/B is pending | Official v0.3.54 (split at every report): Hyrule Field 20.1 → 12.5 fps, Deku Tree B1 30 → 21.8, Castle Town 22 → about 15 [8E]. F7 build (every third report): 11–15 % fewer fps than no split in Kokiri village and Hyrule Field [8E], and 36–42 ms of encoder CPU a frame in dense frames on the Fold 7 [F7]. *Corrected 3 Dec 2026 (upstream's cave-geometry tables, quoted in [report 12's evidence L5](../12-fold7-heat-fix/evidence/L5-the-runner-projects-own-guidance-and-device-reports.md), L5-5; [chain link 6](../../chain/06-ocarina-picture-and-build.md), D6.5):* the measurements give about 10 % fewer fps than no split at every 4th report (village 20.0 → 17.8, field 20.1 → 18.2). At every third only Hyrule Field was measured: 16.2 fps, in a separate sweep on a warm phone, so set against the 20.1 with no split it is not a like-for-like pair; the village was not measured at every third [8E] | AYN Odin 3; the owner's Fold 7 | Off: walls, rocks and trees can vanish. On the Fold 7's driver fences and wooden things still flash with it on, sometimes golden for a frame (the owner's report) [F7]. *Corrected 3 Dec 2026 ([chain link 6](../../chain/06-ocarina-picture-and-build.md), D6.1):* "for a frame" is not in the report. The owner's words, "Objects sometimes flash golden before returning to their correct colours", give no duration; there is no screenshot or recording, and no sighting is tied to a session | [8E]; [F7] |
| **Draw distance** | game page › Performance › Advanced; live slider in the in-game panel's Performance tab | Medium (150) in fields; about 50 in Castle Town | Field walk: about 2,600 → 1,445 draws and 21.6 → 26.5 fps before heat set in. Market: 33.4 → 24.7 ms at 50; "at 125 hardly any difference" | Adreno 840 phone | Far scenery cut off | [other] |
| Five together: **Draw distance** Short (80), **Fog at the cut** at its strongest, **Foliage distance** 35%, **Model detail distance** 0.5, **Shadow range** Very short (50) | same panel | all five | Kokiri spot 30.0 → 19.9 ms of GPU, lower in 9 of 9 pairs | AYN Odin 3 | Bare distance, thick white haze | [8E] |
| **Foliage distance** | same panel; 25% by an environment line, or the slider's 25% stop in the F7 build | 35% or 25% | At 25%: 30.0 → 26.2 ms, lower in 9 of 9 pairs | AYN Odin 3 | Near grass and ferns go | [8E] |
| **Resolution**; **Upscaler** (Tester settings only) | game page › Performance › Picture | Performance; SGSR 1 (the defaults) | Quality 42.7 ms, Performance 39.0 ms. Native upscaler 48.7 ms against 42.7 ms | Adreno 840 phone | Softer picture | [other] |

Frame generation stays off: it adds displayed frames only and takes GPU time ([report 05](05-frame-pacing-frame-generation-upscaling.md)). **Keep GPU clock up** and **GPU driver** are in sections 7 and 6.

**Values the menus lack** go on the game page under **Performance** › **Advanced** › **Extra environment**, one `KEY=VALUE` line each; on the cover screen tap **Show** to unfold Advanced [doc]. They apply at the next start. The measured five were:

```
DM_OOT_DRAW_DISTANCE=80
DM_OOT_FOG_AT_CUT=3
DM_OOT_FOLIAGE_DISTANCE=35
DM_OOT_LOD_SCALE=0.5
DM_OOT_SHADOW_RANGE=50
```

`DM_OOT_FOLIAGE_DISTANCE=25` is the lower foliage value and `DM_OOT_DRAW_DISTANCE=50` the market value. Reading fog value 3 as the menu's Strong is an assumption.

**Combinations that were measured.** Three arms, at one standing Kokiri spot on the fan-cooled Odin 3: Recommended alone (30.0 ms), with foliage 25% (26.2 ms), and with all five (19.9 ms) [8E]. No distance setting has been compared against Auto in Hyrule Field, Kokiri village or Castle Town on an Adreno 830, and no combination for 20 minutes. The owner's morning session ran **Draw distance** 150 with **Fog at the cut** Light throughout, with no arm without them [F7]. On the Adreno 840 phone **Shadow range** Short or Very short alone cut draws by 10–20% on a field walk; its time was not measured [other].

**Measured to do nothing:** the Balanced preset, the Bilinear upscaler, **Instanced draws**, **Classic render passes** and **Background pipelines** [other] (Adreno 840 phone); **Model detail distance** 0.5 alone (−1.15 ms, lower in 5 of 9 pairs) and **Full vegetation** on (+0.3 ms) [8E] (AYN Odin 3); caps of 45 and 40 [doc]; any render scale on a warm S25 Edge whose clock was already at 525–734 MHz [8E].

**Measured to hurt:** the four add-ons, Keep cave walls and the Native upscaler above; Turnip (section 6); frame generation; **Keep GPU clock up** on a warm phone (section 7).

## 6. Driver

| Fact | Value | Evidence |
|---|---|---|
| The owner's driver | Qualcomm 512.800.39 (`0x80320027`), build 4316f069ec of 25 April 2025, Vulkan 1.3.284, on Android 16 (SDK 36) | [F7] the phone's own logs, 1 Dec 2026 |
| What it lacks | Mesh shaders: mesh draws go through the runner's compute fallback | [F7] |
| How Banana Native runs on it | Mesh draws through compute; the GPU clock floor through the kernel (KGSL), which on this phone takes only "highest" | [F7] |
| Another Fold 7's driver | Qualcomm 512.800.64 (`0x80320040`), build 0603ba43d2 of 22 June 2026, on an SM-F966U (the carrier model, 12 GB) with Android 17, reported 15 Nov 2026. Its 171 extensions do not include `VK_EXT_mesh_shader`, `VK_EXT_map_memory_placed`, `VK_QCOM_queue_perf_hint` or `VK_EXT_graphics_pipeline_library`. The study's inference that the SM-F966U1 carries it does not hold for the owner's phone | [F7-other] one FauxVkDB report |
| The app's gate | System is recommended from `0x80320000`; "Known good: Adreno 830 with `0x80320040`". The owner's `0x80320027` passes it and ran as System | [doc]; [F7] |

**Turnip lost every comparison on this chip** [8E]. On an Odin 3 at the Kokiri spot, v27.0.0-R3 ran 46 ms against about 38 ms, about 20% behind; the settings of that pair are not stated, so use the ratio only. In Castle Town on an Odin 3 another Turnip build ran 8.4 fps against 18.8 fps on Qualcomm's driver with Keep cave walls on (22 with it off). On a POCO F7 Ultra in Swap2-Native, Turnip ran 12.0–12.2 against 22.7–23.3 fps at Link's porch in Kokiri, with custom Qualcomm 891.14 as the faster driver. *Corrected 4 Dec 2026 (Swap2-Native's Ocarina note, read 4 Dec; chain D18.13):* that 1.9× is the 21 Nov pair. On 22 Nov, after the runner's shuffle rewrite, Turnip V39 ran Kokiri at 19.4–20.8 fps (GPU 40.1–40.7 ms); Qualcomm's 891.14 was not rerun there that day, so against its 21 Nov run the gap is about 1.1–1.2×, across two builds of the runner. Castle Town on an Odin 3 (8.4 against 18.8 fps) is 2.24×. The range is about 1.1–2.2×, by scene, Turnip build and runner build.

**Custom Qualcomm builds (891.14, 891.17).** No controlled comparison with a phone's own driver exists [doc]. The nearest pair, on an Odin 3 with different builds and views, shows no gain: 30.3 fps at 31.2 ms on 891.14 against 30.2 fps at 30.0 ms on the system driver [8E]. This is a low-priority test.

**How to check which driver ran.** A picked driver can fail to load without a message: on a Galaxy S25 with Android 17 the launcher named a custom Qualcomm driver while the log showed the system build [8E].

- `[vk] driver: … driver version 0x80320027`: on the owner's phone, the system driver ran.
- `[RED] custom GPU driver <name> did not take: …`: the picked driver fell back.

The log is on the game page (tap its card) › **Storage** › **Share log**. On the owner's phone **Settings › Help › Readiness check › Copy report** should read `driver.version` `0x80320027` [inferred]; read it again after any system update [doc]. The phone is on Android 16. The Android 17 material of [report 06](06-memory-and-platform-stability.md) applies only after an update it has not installed, and updates are one-way; the Android 17 crash in custom-driver loading needs a later base still, and the System path never loads that code.

## 7. Heat and clocks

**What the owner's Fold 7 did** (section 3.1). Its top GPU step of 1,200 MHz was read once, as play began in the morning session; then the system allowed 607–967 MHz in play at thermal status 2, 389–607 MHz at status 3 and 160–222 MHz at status 4 [F7].

**What other warm Samsung phones did** (section 3.3). A bare Galaxy S25 Edge had its GPU cap at 832–734 MHz within minutes of a cold start and at 660 MHz after about 9 minutes; warm, it sat at 525–734 MHz [8E]. A Galaxy Z Fold 8 sat at 461–612 MHz [other]. The fan-cooled Odin 3 held 1050 MHz [8E]. The Fold 7's throttling in stress tests, and Samsung's clamp at launch, are in [report 02](02-fold-7-heat-power-and-samsung-limits.md).

**The clock a frame needs** [inferred]. The working: GPU time is taken as inversely proportional to the clock, starting from the Odin 3's Kokiri spot at 1050 MHz. Cells are milliseconds of GPU time.

| Frame at 1050 MHz | At 832 MHz | At 734 MHz | At 660 MHz | At 525 MHz | Reaches 33.3 ms at |
|---|---|---|---|---|---|
| Stock, 30.0 ms | 37.9 | 42.9 | 47.7 | 60.0 | about 945 MHz |
| **Foliage distance** 25%, 26.2 ms | 33.1 | 37.5 | 41.7 | 52.4 | about 825 MHz |
| Five distance settings, 19.9 ms | 25.1 | 28.5 | 31.7 | 39.8 | about 630 MHz |

The stock frame steps to 20 fps at the first clock step. The trimmed frame holds 30 only while the cap stays above about 650 MHz: the 31.7 ms step-back line sits near 660 MHz. These are lower bounds, because the frame ran 2.2–3.5 ms above GPU busy time on the Odin 3. Dungeon and path frames of 24–26 ms need about 760–830 MHz. At the 443–607 MHz of the 23:20 session's play at status 3, even the trimmed 19.9 ms frame would take about 34–47 ms: 20 fps at best [inferred]. *Corrected 3 Dec 2026 ([chain link 7](../../chain/07-thirty-fps-floor.md), D7.33, D7.34, L7.16):* at a 30 cap the stock frame does not step to 20 at the first clock step: past 33.3 ms its frames show late, unevenly under 30. The trimmed frame holds 30 only while the cap stays above about 630 MHz (19.9 ms × 1,050 / 33.3, the table's last column); 31.7 ms is upstream's later line for stepping back from 20, which applies only from a 60 cap. At 443–607 MHz its 34–47 ms frames would show as an uneven 20–29 fps at a 30 cap, not a steady 20 [inferred].

**A whole-phone check** [inferred]. Published stress runs leave a bare Fold 7 with 45.4–66.9% of its cold GPU rate after 20 loops ([report 02](02-fold-7-heat-power-and-samsung-limits.md)). At 45.4–57.8% the stock frame becomes 52–66 ms, and holding 30 needs a cold frame of about 15–19 ms. The trimmed 19.9 ms frame sits at that edge. A stress loop is full load and a capped game is not; the difference is unmeasured.

**The GPU clock floor.** In the official v0.3.54 and the F7 builds that wrote the logs, the floor asked the kernel for the highest clock the system allowed in every scene. On the owner's phone it held the GPU at its cap in menus and loading with the GPU busy 2.7 ms a frame at most, for 25–38 s a session [F7]. The F7 build now in the repository lets menus, the title and loading run on the governor and keeps gameplay frames at the highest clock the system allows. It leaves out #710's floor of 0, which on this phone's kernel also sets the automatic floor's top to 0 ([banana/README.md](../../banana/README.md)) [doc]. The change saves heat in menus and loading only: once the phone is hot, nothing in software raises the clock budget.

**Keep GPU clock up** is off by default, in the official app and in the F7 build [doc].

- **What it fixed** [8E] (AYN Odin 3). Play began stuck at 20 fps after the main menu in 1 of 6 starts, because the system had lowered the GPU's top clock in the menu (734 of 1100 MHz). With the switch on: 30 fps in 6 of 6 starts, 1036 MHz in play against 864, and 572 → 986 MHz in menus. "The phone runs warmer and uses more battery."
- **On Samsung phones**, with the same kind of switch in DroidPlay Core: no gain on an S25 Edge (25 against 26.5 fps) [8E]. On a Fold 8 it gave 26–29.5 against 21 fps cool, and 17.6–17.8 against 19.9 fps warm [other].
- **When to use it.** For one start only, when play begins at 20 fps after a menu on a cool phone. Otherwise leave it off.

**Reading heat in the app.** The log's `[vk] pace` line gives fps, GPU busy time, draws, thermal status and headroom every 5 s, and on the owner's phone it does read the GPU clock and its thermal cap (`GPU MHz now/cap`) and the CPU clocks and caps [F7]. The overlay's throttle dot is a poor gauge there: it turns red when the main CPU cluster is capped below 65 % of its top clock, and a Galaxy S25+ running this app logged CPU caps of 1,996 / 1,958 MHz at thermal status 0, most likely a ceiling Samsung keeps on it [8E], so report 12 expects the dot red even on a cool Fold 7 [inferred]. Read the thermal status and the GPU cap on the pace line instead; `python3 kit/f7.py heat log <file> --table` reads them from a shared log ([report 07](07-proving-a-30-fps-floor.md)).

**Start cool.** Every session on the owner's phone started at thermal status 2–4, after back-to-back runs [F7]. Starting cool is the first lever. Report 12's start check asks for thermal status 0, a headroom of 0.70 or less, the GPU cap at 1,200 MHz, the battery at 35 °C or less and no CPU cap below Samsung's usual ceiling for the app, unplugged and with the case off ([02-start-cool-checklist.md](../12-fold7-heat-fix/02-start-cool-checklist.md)). The F7 build now shows a notice at a start on a warm phone (thermal status 2 or more, or a headroom of 0.85 or more) [doc].

**A cooler** has not been measured on any book-style foldable. It belongs on the rear glass of the camera half; its effect could be anything from nothing to about ×1.4 on a GPU-bound floor ([report 02](02-fold-7-heat-power-and-samsung-limits.md)).

## 8. Session survival in brief

| Risk | What was measured | State of the fix | Evidence |
|---|---|---|---|
| Low-memory kill on 12 GB | Killed 15.5–20.5 minutes in, shortly after reaching Lon Lon Ranch, in 6 of 7 runs (a debugging sequence, not six repeats), with **RAM saver: Strong** and a 30 cap | #700: 2 of 2 runs passed and were quit at 21 and 15.5 minutes. Unreleased, not in the F7 build, mostly off by default, untested on Qualcomm's driver. The Preview caps are unmeasured | [other] AYN Odin 2, Adreno 740, Turnip |
| First save load in the F7 build (empty pipeline cache) | On the owner's 16 GB phone, with other apps holding several GB: a 35.7 s frame, then Android closed the game for memory (1,554 MiB available, 2,324 MiB of the game in swap) | F7 builds from `775548bf`: bounded pipeline waits and fewer compiles at once when memory is short. Before the first load restart the phone and open nothing else | [F7] |
| Collapse on 16 GB | 30 fps in Kokiri, then 9–10 fps and an out-of-memory stop within 1–2 minutes, as free memory fell from 6,492 to 1,526 MiB | none | [other] 16 GB Adreno 840 phone; the fps figures are the reporter's |
| Memory-map crash | Qualcomm's driver blocks fill the 65,530-map limit. Two sessions died after about 220,000 frames, about 2 hours at 30 fps. A Galaxy S25 on Android 17 aborted after logging 57,807 | #776: 45,498 maps after 185,000 frames. Unreleased; in the F7 build. The owner's official-app session peaked at 40,705 of 65,530 maps [F7] | [8E] AYN Odin 3; Galaxy S25 |

Watch `memory maps: N of 65530` in the shared log, and stay in the app during a run: the owner's morning session ended when Android closed the app on a trip out of it, and in the 23:30 session the game's memory in swap grew by 3.2 GiB between two readings a minute apart that included about 7 s in the background (how much the trip caused is not known) [F7]. After any exit, read why the app stopped (the F7 build's package is `dev.nxnative.android.f7`):

```
adb shell dumpsys activity exit-info <package>
```

The procedure, the 12 GB and 16 GB checklists and Android 17's memory limiter are in [report 06](06-memory-and-platform-stability.md).

## 9. Other runners as a plan B

Each is a separate app with its own pack and its own bugs.

| Runner | What it has that Banana Native lacks | Measured | Caveats |
|---|---|---|---|
| DroidPlay Core 0.8.14 (25 Nov 2026) | **Render scale** in its launcher: 100% is a 1440x810 scene, 50% is 854x480, with softer ground and water | Bare S25 Edge, Kokiri, 15 minutes: 30.0 fps at 50% where 100% ran 21–29. Release notes, warm S25 Edge, no method given: 29.5–29.9 against 18.4–25.2 fps [8E]. Warm Fold 8: no level held 30 [other] | The 15-minute result is from a development build, and its notes do not say that the release equals it. Kokiri only. The game app is built on a PC |
| Swap2-Native 0.2.0.2-beta (25 Nov 2026) | **Grass and plants** (high to none), **Fog** off, **Mesh geometry** off, scenes down to 360p | POCO F7 Ultra [8E]: Hyrule Field about 22 → 28 fps with no grass and no fog; 540p → 360p 24.9 → 27.6 fps; **Mesh geometry** off at Link's porch about 22 → 30 fps | Its measured figures come from a custom-loaded Qualcomm driver (891.14), not a phone's own. **Mesh geometry** off removes much of the foliage; on a Redmagic 11 Air the GPU was lost about 12 s after the switch was turned back on |

Neither shows a held 30 in Hyrule Field with the picture intact. A 50% render scale is the one setting that held 30 fps for 15 minutes on a bare Samsung phone with this chip, so DroidPlay Core is the plan B to try first [inferred]. Anka Native 0.3.0 is no plan B: about 14 fps in Kokiri on a POCO F8 Pro with Turnip [8E], and on a Fold 7 it would need Turnip, because it requires placed memory maps, which the one published list of a Fold 7 driver's extensions lacks [inferred].

## 10. What to expect on a Fold 7, scene by scene

The "owner's Fold 7" column is measured [F7], and only from hot starts (thermal status 2–4 at launch). Every other cell is [inferred]. The working: the Odin 3's GPU times (section 3.2), scaled by clock (section 7), set against the clock caps that the owner's phone and other thin Samsung phones showed (sections 3.1 and 3.3). The build is the official v0.3.54 or the F7 build on the System driver with **Recommended** and a 30 cap. How soon a cool phone reaches status 2 or 3 in play is not measured; under full load a bare Fold 7 spends most of a 20-minute stress test near its floor ([report 02](02-fold-7-heat-power-and-samsung-limits.md)).

| Scene | Same-chip evidence | The owner's Fold 7, hot starts [F7] | Bare, cool start | Bare, hot (status 2–3) | If a cooler holds the clock (untested) |
|---|---|---|---|---|---|
| Menus, title, movies | n/a | about 30 fps at every thermal status (medians 29.9 and 30.0 at status 2 and 3; 27.7–30.2 at status 4) | 30 | 30 | 30 |
| Interiors | Link's house on a POCO F7 Ultra in Swap2-Native: 29–31 fps cool, 15–22 fps in later, hot runs | no log | 30 | 30 or 20; the clock it needs is not known | 30 |
| Light scenes, area not recorded | n/a | official app, morning: median 29.7 fps, with status 1–2 for most of the play. All play windows: median 26.6 at status 2, 20.7 at status 3 | 30 | 30 at status 2 at best; about 20 at status 3 | 30 |
| Deku Tree B1, Kokiri path, forest exit | 30 fps at 24–26 ms | no log by scene | 30 | 20 once the GPU cap falls below about 760–830 MHz, as it did at status 3 | 30 |
| Kokiri standing spot | 30.2 fps at 30.0 ms; 1.4–3.3 ms to spare | no log by scene | 30, with a thin margin | 20 or lower. The five distance settings hold 30 only down to about 650 MHz, more than status 3 allowed in play | 30 if the clock holds near 1050 MHz |
| Kokiri village | 20.0 fps | F7 build, **Keep cave walls** on: status 3 14.7–17.9 in light views and 7.4–8.6 in dense views; status 4 2.8–4.6 in the 3D scene after a scene load at 3.8–6.8 (corrected 3 Dec 2026: not 0.5–6.8) | 20. With **Draw distance** Medium or Short, 30 is possible but unmeasured on this chip. *Corrected 8 Dec 2026 (chain {{ours:L7.41}}):* the bare phone from headroom 0.70 gave 12 at the 20 cap (status 3, {{ours:D5.64}}) | under 20, as measured | 20; unmeasured with the distance settings. *Corrected 8 Dec 2026 (chain {{ours:L7.41}}):* with the cooler, at status 0 and every clock at its top, 11.8–12.3 fps at the 20 cap ({{ours:D5.73}}) |
| Open scenes, area not recorded | n/a | official app, morning: median 17.7 fps | 20 | under 20, as measured | 20 |
| Hyrule Field | 20.1 fps | no log | 20 | under 20 | 20; unmeasured with the distance settings |
| Castle Town | 22 standing, 19 walking; about 14.5 in Swap2-Native | no log | 20 or lower | under 20 | 20 |

*Corrected 3 Dec 2026 ([chain link 7](../../chain/07-thirty-fps-floor.md), D7.33, L7.16):* at this table's 30 cap a scene that misses 30 does not drop to an even 20. Its late frames show at the panel's next refresh, an uneven 20–29 fps; for an even 20, cap 20 before open areas. So a cell that reads 20 means uneven frames between 20 and 30 at this cap, or fewer where frames run past 50 ms. The five distance settings hold 30 down to about 630 MHz, not 650 [inferred].

The measured column is a hot phone: no session on it started cool. *Corrected 5 Dec 2026 (staged in [chain-inbox](../../chain-inbox/2026-12-04-fold7-runs/data.md), RD18–RD32, and [the grading of 4 Dec](../../chain-inbox/2026-12-04-grading/README.md), GRD4; not yet in the chain):* runs A and E of 4 Dec started cool. Bare (run A), Link's house ran 21.9 fps at status 3 and the porch view of the village 12.2 fps at a 20 cap. With the cooler (run E), the house held 29–30 fps from 03:16, and the village view ran 11–12 fps with every cap at its top: the driver's CPU-side recording, not GPU time, set those frames, so this table's scaling by clock fails in dense views, and its 20 for the village does not hold at Draw distance Auto. What could change the outdoor rows: a cool start, distance settings combined with cooling, the decision on **Keep cave walls** in the build after the flicker A/B (not build 4, which only added Automatic settings; corrected 3 Dec 2026), a render scale in another runner, or the next release. None has been measured on this phone.

## What changes against the earlier reports

The earlier reports are those of 30 November 2026: [06](../06-switch-2-games-natively-alongside-windows-stack.md), [07](../07-closing-open-challenges-banana-anka.md), [08](../08-claude-build-plan-fold7-runtime-layer.md) and [11](../11-claude-fact-check-of-gemini-f7rk-unified.md). "Kit" is `kit/manifests/oot-switch2.json`, and "kit README" is `kit/README.md`.

| Earlier statement | Where it was made | What holds now | Evidence |
|---|---|---|---|
| "Draw distance Medium/50 (draws 3,018 → 1,885 …)" in the Castle Town market | 07 §1 | 1,885 was at distance 50. Medium is 150 and barely changes the market; it does work in Hyrule Field | [other] |
| The runner accepts caps of 60 / 30 / 20 / 15 | 11; kit | The list is 60 / 45 / 40 / 30 / 20 and the real rates are 60, 30 and 20 | [doc] |
| **Recommended** includes Draw distance Medium and a 30 cap | 07 §1; kit | It sets the System driver, Performance and Full vegetation off. The default cap is 60 | [doc] |
| No Adreno 830 driver exposes mesh shaders | 06 §3.2; 07 §3.1 | Turnip v27.0.0-R3 does, by emulation, and is still about 20% slower. No Qualcomm driver does | [8E] |
| "Kokiri Forest about 26–30 fps" for this chip; 20 fps outdoors as an extrapolation | 06; 07; 11 §8; kit | 26–30 is an Adreno 840 figure, from the wiki; the game note's one test gave 22–25.6 (checked 3 Dec 2026). On a fan-cooled Adreno 830 device: 30.2 fps at one Kokiri spot with 1.4–3.3 ms to spare, and 20.0 / 20.1 / 22 fps outdoors, now measured | [8E] |
| "Keep GPU clock up" helps thermals, or is tied to thermal headroom; "Swap2-Native measured 30 fps in 6 of 6 runs" | 06 §6.2; 11 §6; kit | A per-game switch against a menu-induced clock cap, measured on an AYN Odin 3 in Banana Native. It adds heat | [8E] |
| The owner of the memory maps is unproven; "no fix at the cause yet" | 11; kit | The cause is measured (the driver's host blocks) and a fix is merged, unreleased upstream and in the F7 build | [8E] |
| Stock driver "512.800.48"; the Fold 7's "most likely `0x80320040`" | 06 §3.2; 07 §1 | `0x80320048` is 512.800.72, the Odin 3's driver. The owner's Fold 7 logs `0x80320027` (512.800.39, April 2025); a carrier SM-F966U on Android 17 reported 512.800.64 | [F7]; [F7-other] |
| The phone runs One UI 9 / Android 17 | 08; 11 | Android 16 (SDK 36), by its own logs; One UI 9 exists for the model and is not installed | [F7] |
| "None has been measured on a Fold 7 yet" | kit README | Ocarina has: four sessions on the owner's phone on 1 Dec 2026, all from hot starts | [F7] |
| Ocarina "30 in light scenes and 20 outdoors" after 20–30 minutes on a bare 16 GB Fold 7 | 11 §8; kit README | Not shown. No Fold 7 session started cool or had 20 minutes of play; in the hot sessions open scenes ran a median 17.7 fps (official app) and Kokiri 6.0–17.9 fps at status 3 (F7 build) | [F7] |

The kit's `home` (GitHub) and its path for **Keep GPU clock up** ("Settings >") were also out of date; both were fixed on 2 December 2026: the home is the address in section 1, and the switch is on the game page.

## Open questions and what would settle them

| Question | What would settle it |
|---|---|
| Does a bare Fold 7 hold 30 fps at the Kokiri spot and in Hyrule Field from a cool start, and for how long? | The floor test of [report 07](07-proving-a-30-fps-floor.md) from a start that passes report 12's start check, 30 minutes a scene, at stock settings and then with the five distance settings |
| How soon does the owner's phone reach thermal status 2 and 3 from a cool start, and what GPU cap does each leave in play? | The `[vk] pace` lines of the shared log. Known so far, from hot starts only: 607–967 MHz at status 2, 389–607 at status 3, 160–222 at status 4 [F7] |
| Does Samsung hold this app's CPU near 1,996 / 1,958 MHz on a cool Fold 7, as on a Galaxy S25+? *Corrected 3 Dec 2026 ([the Ocarina manifest](../../kit/manifests/oot-switch2.json), `results`, 2 Dec):* at thermal status 0 it did, in build 4's session of 2 Dec (headroom 0.82, a warm, plugged-in start), with brief 2,227 / 2,246 [F7]; a rested phone is still unread | The `CPU MHz` caps on a pace line at thermal status 0 |
| Do the distance settings lift Hyrule Field, Kokiri village or Castle Town to 30 on this chip? | A/B runs at Auto, Medium and Short, with GPU time read from the overlay |
| In the F7 build, should **Keep cave walls** stay on outdoors, and what makes fences still flash on this phone's driver? | The A/B with the build's sliders ([banana/README.md](../../banana/README.md), "Testing the flicker"), then the decision in the build after it (build 4 is build 3 plus Automatic settings) |
| Does a cooler on the camera half keep the GPU cap above about 650 MHz (*corrected 3 Dec 2026*, [chain link 7](../../chain/07-thirty-fps-floor.md), L7.16: about 630 MHz)? | The same floor test, cooled |
| Is a 12 GB unit killed at 15–20 minutes, and do the Preview's caps prevent it? | A 30-minute route that reaches Lon Lon Ranch, with the exit reason read afterwards |

The kit commands for the first two rows are below. `heat check` says whether the phone is cool enough to start; `heat log` reads the runner's shared log after a run and needs no phone; `bench` adds frame times, temperatures and battery power from a PC, and `doctor` lists the runner's package name. Since 2 December 2026 `bench` judges the floor by report 07's late-frame test (strict, practical, fail or void) and prints its old median rule only for comparison; it does not read the runner's `frame step:` lines, so check those in the shared log ([report 07](07-proving-a-30-fps-floor.md), section 3).

```
python3 kit/f7.py heat check
python3 kit/f7.py heat log <file> --table
python3 kit/f7.py doctor
python3 kit/f7.py bench --package <package> --minutes 30 --target 30
```

## Sources

All pages were read on 2 December 2026. The dates are the sources' own.

Banana Native, the project's own home:

- Repository and README: https://git.eden-emu.dev/Wick3dPhant0m/BananaNative (README changed 1 Dec 2026)
- Releases: https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/releases/tag/v0.3.54 (28 Nov 2026) ; https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/releases/tag/v0.3.55-preview (28 Nov 2026) ; https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/releases/tag/v0.3.52-preview (23 Nov 2026) ; https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/releases/tag/v0.3.51 (22 Nov 2026) ; https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/releases.rss ; https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/actions
- Hand-over: https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/raw/branch/android/MAINTAINERS.md ; https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/raw/branch/android/docs/maintainers/handover.md (28 Nov 2026)
- The game note: https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/raw/branch/android/dm/games/0400486024DEC000/README.md (sections of 10 to 26 Nov 2026)
- Reference notes: https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/raw/branch/android/docs/reference/frame-rate.md ; https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/raw/branch/android/docs/reference/rendering.md ; https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/raw/branch/android/docs/reference/memory.md (entries to 1 Dec 2026)
- Android README: https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/raw/branch/android/android/README.md (driver entry of 26 Nov 2026)
- Switch table: https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/raw/branch/android/docs/advanced_settings.tsv (state of 2 Dec 2026)
- Wiki: https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/raw/branch/android/wiki/Settings-Performance.md (21–22 Nov 2026) ; https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/raw/branch/android/wiki/Settings-Advanced.md (21 Nov 2026) ; https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/raw/branch/android/wiki/Getting-Higher-FPS.md (16 Nov 2026) ; https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/raw/branch/android/wiki/Game-Zelda-Ocarina-of-Time.md (30 Nov 2026) ; https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/raw/branch/android/wiki/Heat-and-Battery.md (21 Nov 2026) ; https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/raw/branch/android/wiki/Updates.md (30 Nov 2026) ; https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/raw/branch/android/wiki/Device-Reports.md and https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/raw/branch/android/wiki/Tested-Devices.md (15 Nov 2026)
- Pull requests: https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/629 (merged 30 Nov 2026) ; https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/700 (merged 30 Nov 2026) ; https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/701 (merged 30 Nov 2026) ; https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/776 (merged 1 Dec 2026)
- Issues: https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/issues/264 (14 Nov 2026) ; https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/issues/636 (24–27 Nov 2026) ; https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/issues/183 (log of 12 Nov 2026) ; https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/issues/58 (9 Nov 2026) ; https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/issues/127 (11 Nov 2026) ; https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/issues/626 (23 Nov 2026) ; https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/issues/698 (26–27 Nov 2026) ; https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/issues/338 (logs of 15 Nov 2026) ; searches https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/issues?state=all&q=Fold and https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/issues?state=all&q=F966

Other runners:

- DroidPlay Core: https://github.com/enjoyerofslop/droidplay-core/releases/tag/v0.8.14 (25 Nov 2026) ; https://github.com/enjoyerofslop/droidplay-core/pull/421 (12 Nov 2026, merged 18 Nov 2026) ; https://raw.githubusercontent.com/enjoyerofslop/droidplay-core/main/dm/games/0400486024DEC000/README.md (sections of 18–19 Nov 2026)
- Swap2-Native: https://github.com/mamcjr/Swap2-Native/blob/main/dm/games/0400486024DEC000/README.md (entries of 8 to 24 Nov 2026) ; https://github.com/mamcjr/Swap2-Native/releases/tag/v0.2.0-beta (24 Nov 2026) ; https://github.com/mamcjr/Swap2-Native/releases/tag/v0.1.9.1-beta (17 Nov 2026) ; https://github.com/mamcjr/Swap2-Native/releases.atom (newest 0.2.0.2-beta, 25 Nov 2026)
- Anka Native: https://github.com/EddizEge/AnkaNative (README, release 0.3.0 of 15 Nov 2026)

Driver data:

- FauxVkDB: https://fauxvkdb.canonspike.com/report/2484 and https://fauxvkdb.canonspike.com/report/2484.json (15 Nov 2026) ; https://fauxvkdb.canonspike.com/gpu/5143-44050001 ; https://fauxvkdb.canonspike.com/gpu/5143-44050001/d2a62324160c6858 (newest report 29 Nov 2026)

Press:

- GamesRadar: https://www.gamesradar.com/games/the-legend-of-zelda/zelda-ocarina-of-time-was-an-unstable-20fps-on-n64-but-the-remake-is-a-rock-solid-60fps-on-switch-2/ (4 Nov 2026)
- Twisted Voxel: https://twistedvoxel.com/ocarina-of-time-remake-performance-switch-2/ (4 Nov 2026)
- Android Central, AYN Odin 3 specifications: https://www.androidcentral.com/gaming/ayn-odin-3-is-the-first-snapdragon-8-elite-handheld-starting-at-just-usd299 (6 Sep 2025)

This repository (the owner's Fold 7 logs and the F7 build):

- Report 12, [research/12-fold7-heat-fix/](../12-fold7-heat-fix/README.md) (2 Dec 2026): [01-log-analysis.md](../12-fold7-heat-fix/01-log-analysis.md) (the 23:30 log of 1 Dec 2026 line by line, and all four sessions of that day), [02-start-cool-checklist.md](../12-fold7-heat-fix/02-start-cool-checklist.md) and [08-proof-plan.md](../12-fold7-heat-fix/08-proof-plan.md)
- The F7 build: [banana/README.md](../../banana/README.md) and the analysis of the three F7 logs, [banana/research/2026-12-02-build3/README.md](../../banana/research/2026-12-02-build3/README.md) (2 Dec 2026)
- `kit/manifests/oot-switch2.json` (its `results` of 1 Dec 2026, read 2 Dec 2026), the 08:05 session's record in the same file on the branch `claude/oot-fold7-first-session` (commit b0de0dd, 1 Dec 2026; 020f15e before the history rewrite of 2 Dec; restored to the default branch's copy on 3 Dec), and `kit/README.md`
- [notes/ocarina-banana-state.md](notes/ocarina-banana-state.md), [notes/ocarina-measurements.md](notes/ocarina-measurements.md), [notes/ocarina-adreno830-driver-mesh.md](notes/ocarina-adreno830-driver-mesh.md), [notes/cross-framegen-upscaling.md](notes/cross-framegen-upscaling.md), [notes/cross-memory-stability.md](notes/cross-memory-stability.md), [notes/cross-pacing-measurement.md](notes/cross-pacing-measurement.md) and [notes/prior-ocarina.md](notes/prior-ocarina.md), with their fact-check files in [notes/verification/](notes/verification/README.md)
- The verdict on every decisive claim: [report 08](08-claims-ledger.md)
