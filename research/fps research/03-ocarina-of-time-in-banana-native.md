# FPS research 03: Ocarina of Time (Switch 2) in Banana Native: what holds 30 fps and what does not

> Compiled on 2 December 2026 for the Galaxy Z Fold 7, US unlocked model SM-F966U1 (Snapdragon 8 Elite for Galaxy, Adreno 830, 12 GB or 16 GB RAM, One UI 9 / Android 17, no root, bare phone). It covers the 2026 Switch 2 remake of *The Legend of Zelda: Ocarina of Time*, run from the owner's own dump in Banana Native: project state, frame-rate rules, measurements on this chip, settings and expectations. Nobody has published a measurement of this game on a Fold 7. Labels: **[F7]** measured on a Fold 7 · **[8E]** measured on another Snapdragon 8 Elite / Adreno 830 device · **[other]** measured on other hardware · **[doc]** read in source, release notes or documentation · **[vendor]** vendor statement · **[report]** user report · **[inferred]** reasoning from sourced facts · **[lead]** unverified.

## Bottom line

- **No evidence supports a 30 fps floor everywhere for 20 to 30 minutes on a bare Fold 7.** Expect 30 fps indoors, in dungeons and on light Kokiri paths while the phone is cool, and 20 fps in Kokiri village, Hyrule Field and Castle Town: a fan-cooled AYN Odin 3 with this chip ran those three at 20.0, 20.1 and 22 fps [8E].
- **The game shows only 60, 30 or 20 fps.** A frame that steadily costs more than about 34–35 ms is shown for 50 ms [inferred]. The Odin 3 had 1.4–3.3 ms to spare at a light Kokiri spot [8E].
- **Use Stable v0.3.54 from the project's own home.** It is the code of 22 November; four fixes for this game are merged but unreleased. The next release installs as a new app: back up saves first [doc].
- **Settings:** **Recommended**, **Frame rate cap** 30 (the default is 60), and everything that adds load off: **Quality**, **Max resolution**, **Texture pool x2**, **Full vegetation**, **Keep cave walls (Qualcomm)**, **Keep GPU clock up** and frame generation.
- **Margin comes from the distance settings.** Five together cut the Kokiri frame from 30.0 to 19.9 ms on the Odin 3, with bare distance and white haze [8E].
- **Heat decides the rest.** A bare Galaxy S25 Edge, a thin phone with this chip, had its GPU capped at 832–734 MHz within minutes [8E]. At those clocks the stock frame shows at 20 fps; the trimmed frame holds 30 down to about 650 MHz [inferred].
- **Stay on the System driver** (Qualcomm 512.800.64 [F7]), and read the `[vk] driver:` log line before trusting a driver test.
- **Measure first** ([report 07](07-proving-a-30-fps-floor.md)). A 12 GB unit also risks a low-memory kill: a 12 GB handheld was killed at 15.5–20.5 minutes [other] ([report 06](06-memory-and-platform-stability.md)). The order of work is in [report 01](01-action-plan.md).

## 1. Where the project stands

**Home and hand-over.** The project's own home is `https://git.eden-emu.dev/Wick3dPhant0m/BananaNative`. The repository moved there on 30 November 2026, when the founder handed over to a new lead maintainer. The older `moceure` address redirects to it, and the GitHub account is suspended [doc]. Copies exist; none is a release channel, and none is named here.

| Build | Date | Contents [doc] |
|---|---|---|
| v0.3.54 (Stable) | 28 Nov 2026 | The v0.3.51 code of 22 Nov plus the hand-over notice: "has no other changes" |
| v0.3.55-preview | 28 Nov 2026 | The preview line of 23–24 Nov plus the notice. It has lower memory caps on 12 GB phones and was tested only for "boot and play with no crash" |
| `android` branch | 2 Dec 2026 | 696 commits ahead of v0.3.54 and rising; no build workflow, so no nightly builds |

The next release comes "at least two weeks after" 28 November, is signed with a new key and installs once as a new app: back up saves and export the pack first [doc].

| Merged, unreleased | Change | Why it matters here | Evidence |
|---|---|---|---|
| #629 (30 Nov) | **Keep cave walls (Qualcomm)** splits the depth pass at every third occlusion report | Hyrule Field 11.9 → 16.2 fps in one warm sweep, which has no option-off arm | [8E] AYN Odin 3 |
| #700 (30 Nov) | Texture-cache switches, off by default | Low-memory kills on 12 GB (section 8) | [other] AYN Odin 2 (Adreno 740) |
| #776 (1 Dec) | The driver's host blocks come from one arena | The memory-map crash (section 8) | [8E] AYN Odin 3 |
| #710 (30 Nov) | GPU clock floor off by default on Adreno 830 kernels unless **Keep GPU clock up** is on | Less heat under a cap | [doc]; from the notes, not fact-checked |

**Which build to use today.** Stable v0.3.54 (**Settings › Updates › Update channel**): the Odin 3 figures in section 3 were taken on that code or on test builds based on it. On a 12 GB phone only the Preview channel has the 12 GB caps; their effect is unmeasured, and a preview "may break a game" [doc]. The four fixes need a source build of the `android` branch, which carries another signing key: treat it like the new-key release [inferred]. First starts mislead: expect 1–20 fps until the pipeline cache fills, and again after a driver change [doc].

## 2. How the frame rate works in this game

| Item | What holds | Evidence |
|---|---|---|
| Frame step | 60, 30 or 20 fps: each frame is held for 1, 2 or 3 vsyncs of 1/60 s, at real-time game speed | [doc] |
| The line for 30 | Three late frames in a row, with the last 30 late on average, raise the hold. Scaled from the documented 60 fps rule, steady frames above about 34–35 ms show at 20 fps; the file gives no number for this hold | [doc]; the threshold is [inferred] |
| Back to 30 | The cost must fit within about 31.7 ms for 30 frames. "not yet in a run on Android" | [doc] |
| A miss | A frame shown for 50 ms. An average of 28.6 fps means 10% of the frames took 50 ms | [inferred] |
| Game speed | Tied to the frame rate, which is why the step exists. In Swap2-Native a 21 fps game without the step ran at about 0.7 of real time; held at a steady 20 fps it ran at real time | [8E] POCO F7 Ultra |
| Cap list | **Frame rate cap** lists 60 / 45 / 40 / 30 / 20 (settings wiki; two other pages show shorter lists). 45 and 40 run at 30. The default is 60 since 11 Nov 2026 | [doc] |
| Other switches | No heat-driven cap exists on Android. **Hold 60 fps** (documented inconsistently for this game; "a cap of 30 still wins") and **Unlocked frame rate** ("Does not raise fps") do not raise the floor | [doc] |
| The real console | Targets 60 fps and holds it, docked and handheld | [other] Nintendo Switch 2; Digital Foundry as relayed by two outlets, 4 Nov 2026 |

**Why set 30 when the step adapts by itself.** The cap adds no frames; it removes heat. In the released code "The GPU clock floor and the power hint follow an active frame rate cap" [doc]. In Link's house the capped game ran 30.0 fps as the phone went from 51 to 62–64 °C; uncapped it ran 37–38 fps cool and 27–32 fps hot, and the phone reached 74 °C [other] (the project's test phone, an Adreno 840 device; the section names none). The path is game page › **Performance** › **Speed** › **Frame rate cap**. A cap of 20 is a real entry too.

The step counts 60 Hz vsyncs whatever the panel does. What the Fold 7's panel does with the app's 30 fps request is not known ([report 05](05-frame-pacing-frame-generation-upscaling.md)).

## 3. What has been measured on this chip

Rendered frames, frame generation off. More rows are in [notes/ocarina-measurements.md](notes/ocarina-measurements.md).

### 3.1 Fan-cooled: AYN Odin 3, Banana Native v0.3.51 and test builds based on it, system driver 512.800.72, Performance preset [8E]

| Scene | Settings | fps | GPU time | Source |
|---|---|---|---|---|
| Kokiri standing spot | 60 cap (n = 3); 30 cap (n = 4) | 30.2; frame p50 34.148 ms | 30.0 ms at 1050 MHz; 31.9 ms | game note, 26 Nov |
| Kokiri path; forest exit; Deku Tree B1 | Keep cave walls at every third report; phone at thermal status 3 | 30; 30; 30 | 25.9–26.2; 23.9–24.1; 26.1–26.2 ms | PR #629, 24 Nov |
| Kokiri village; Hyrule Field; Castle Town market | Keep cave walls off; one standing reading each | 20.0; 20.1; 22 | not given | PR #629, 23 Nov |
| Castle Town gate | 3-minute scripted walk | 19.0–19.1 | not given | PR #776, 1 Dec |

Limits: the Odin 3 has active cooling [vendor] (relayed by press), and its driver is one build newer than the Fold 7's. The cap and thermal state of the outdoor readings are not stated. On a POCO F7 Ultra in Swap2-Native (custom Qualcomm 891.14), Hyrule Field with the grass drawn ran 25.1–25.3 fps and Castle Town about 14.5 fps [8E]. No source shows Kokiri village, Hyrule Field or Castle Town held at 30 fps on an Adreno 830 with the full picture.

### 3.2 Thin Samsung phones in Kokiri Forest (DroidPlay Core unless noted)

| Device and state | Settings | fps | Clock and GPU time | Source |
|---|---|---|---|---|
| Galaxy S25 Edge, bare, 15 minutes from cold | Render scale 100% | 21.0–25.6; 28.0–28.8 a day later, with 3.5–5.9% of frames over 50 ms | cap at 832–734 MHz "from the first minutes"; 28–33 ms | DroidPlay Core game note, 18–19 Nov |
| same | 75% | 24.9–29.2; on the best build 30 for 9 minutes, then a decline | cap at 660 MHz when the decline began | same |
| same | 50% (854x480) | 26.5 on the main build; 30.0 for all 15 minutes on the "merged" build | about 25 ms at 734 MHz; battery 36 °C | same |
| Galaxy S25 Edge, already warm | 100% to 65% | 19.9–20.7 at every level | medians 525–734 MHz | PR 421, 12 Nov |
| Galaxy S25, 12 GB, Banana Native 0.3.22: a player's log of about 192 s | 30 cap, Keep cave walls on | median 30 of 13 readings; last 5 s window 17.8 | last window: GPU busy p50 / p90 31.0 / 87.0 ms; thermal status 2 at every reading | issue 264, 14 Nov |
| Galaxy Z Fold 8 (Adreno 840), 13 minutes from cool | full settings; then Render scale 75% with Fewer plants | 20.4 and 21.1; then 29.1–30.0 from minute 3.5 | 37–38 ms at 500–612 MHz; thermal status 2 within 2 minutes | DroidPlay Core game note, 18 Nov |

The S25 Edge and S25 rows are [8E]; the Fold 8 has a faster chip and is [other]. DroidPlay Core is another runner, so its GPU times are not comparable with Banana Native's.

### 3.3 Thermal records, and how short they are

No run of 20 minutes or more with thermal or clock data exists for this game on any Snapdragon 8 Elite device (searched on 2 Dec 2026) [doc]. The longest are the 15-minute S25 Edge runs, 7 minutes in Link's house on a POCO F7 Ultra (28.5 fps; CPU zone 98.0 °C, which its note blames on memory paging) and the 192 s Galaxy S25 log [8E]. On other chips, an Adreno 840 phone reached thermal status 3 within 5 minutes of walking Hyrule Field, and an AYN Thor (Adreno 740) ran 36 min 46 s at a rendered median of 19.7 fps while frame generation displayed 59.0 [other].

## 4. Why outdoor scenes sit at 20

**Where the GPU time goes.** One profiled frame of Hyrule Field with the grass drawn (POCO F7 Ultra, Swap2-Native on custom Qualcomm 891.14, 22 Nov 2026) took 35.6 ms of GPU: 20.5 ms in 195 draw passes, 8.0 ms of mesh-shader fallback and 6.5 ms of the game's own compute. The note concludes: "30 fps needs 3-5 ms off the GPU on either driver" [8E].

**The mesh fallback** is 22% of that frame, more than the shortfall. On Turnip V39, switching all mesh draws off took the scene from 37.2 ms and 23.2 fps to 26.3 ms and 30.0 fps (one run per arm), with much of the foliage gone [8E]. No driver offers a faster path:

- No Qualcomm driver for this chip has mesh shaders [F7] [8E].
- Turnip v27.0.0-R3 emulates them. Its path gained 0.25–1.1 ms over the runner's own, and the driver stayed about 20% behind Qualcomm's [8E].
- On an Adreno 840, which has hardware mesh shaders, Kokiri ran "at the same 26-29 fps" on both paths [other]. The hardware path carried a workaround, so this is not a clean test.

**Pixels** are a small share at full clock: a 540p scene cut to 360p saved 3.4 ms in Hyrule Field in Swap2-Native [8E]. The load is draws: about 2,600–2,760 a frame on a Hyrule Field walk [other] (Adreno 840 phone).

**The CPU replay thread** comes second in normal play: 16.8 ms of recording against 36.5 ms of GPU at 3,222 draws in a Fold 8 log [other]. Capped CPU clocks can put it first. An Adreno 840 phone fell from 30 to 20 fps with its main cluster capped at 2.0–2.23 GHz of 3.63, in a game the page does not name [other]. The Galaxy S25 log ends with 54.9 ms of recording a frame, in a run that was also building pipelines and losing free memory [8E]. One report points the other way: about 30 fps for 5.5 minutes on a POCO phone with this chip and the CPU near 1.5 GHz, on an older, lighter build [report].

**Clocks multiply everything.** On the Odin 3 one view cost 28 ms of GPU at about 1050 MHz and 39 ms under a 734 MHz cap: 30 fps against 20 [8E]. The cost followed the inverse of the clock closely (1.39 against 1.43).

## 5. The levers, ranked

| Setting as the app shows it | Where | Value | Measured effect | Device | Picture cost | Evidence |
|---|---|---|---|---|---|---|
| **Recommended** | game page, card "Recommended for this phone" | tap | Sets **GPU driver** System, **Resolution** Performance and **Full vegetation** off. The documents list no cap and no distance among its values | n/a | 960x540 scene, less grass | [doc] |
| **Quality**, **Max resolution**, **Texture pool x2**, **Full vegetation** | Resolution row; Game options | off | Together about 15 ms more a frame at the Kokiri spot | AYN Odin 3 | none | [8E] |
| **Frame rate cap** | game page › Performance › Speed | 30 | No extra frames; a cooler phone (section 2) | Adreno 840 phone | none | [other] |
| **Keep cave walls (Qualcomm)** | Game options | off on v0.3.54 | On: Hyrule Field 20.1 → 12.5 fps, Deku Tree B1 30 → 21.8, Castle Town 22 → about 15 | AYN Odin 3 | Off: walls, rocks and trees can vanish | [8E] |
| **Draw distance** | Game settings › Advanced; live slider in the in-game panel | Medium (150) in fields; about 50 in Castle Town | Field walk: about 2,600 → 1,445 draws and 21.6 → 26.5 fps before heat set in. Market: 33.4 → 24.7 ms at 50; "at 125 hardly any difference" | Adreno 840 phone | Far scenery cut off | [other] |
| Five together: **Draw distance** Short (80), **Fog at the cut** at its strongest, **Foliage distance** 35%, **Model detail distance** 0.5, **Shadow range** Very short (50) | same panel | all five | Kokiri spot 30.0 → 19.9 ms of GPU, lower in 9 of 9 pairs | AYN Odin 3 | Bare distance, thick white haze | [8E] |
| **Foliage distance** | same panel; 25% only by an environment line | 35% or 25% | At 25%: 30.0 → 26.2 ms, lower in 9 of 9 pairs | AYN Odin 3 | Near grass and ferns go | [8E] |
| **Resolution**; **Upscaler** (Tester settings only) | game page | Performance; SGSR 1 (the defaults) | Quality 42.7 ms, Performance 39.0 ms. Native upscaler 48.7 ms against 42.7 ms | Adreno 840 phone | Softer picture | [other] |

Frame generation stays off: it adds displayed frames only and takes GPU time ([report 05](05-frame-pacing-frame-generation-upscaling.md)). **Keep GPU clock up** and **GPU driver** are in sections 7 and 6.

**Values the menus lack** go in the game's **Advanced** › **Extra environment**, one line each [doc]. The measured five were:

```
DM_OOT_DRAW_DISTANCE=80
DM_OOT_FOG_AT_CUT=3
DM_OOT_FOLIAGE_DISTANCE=35
DM_OOT_LOD_SCALE=0.5
DM_OOT_SHADOW_RANGE=50
```

`DM_OOT_FOLIAGE_DISTANCE=25` is the lower foliage value and `DM_OOT_DRAW_DISTANCE=50` the market value. Reading fog value 3 as the menu's Strong is an assumption.

**Combinations that were measured.** Three arms, at one standing Kokiri spot on the fan-cooled Odin 3: Recommended alone (30.0 ms), with foliage 25% (26.2 ms), and with all five (19.9 ms) [8E]. No distance setting has been measured in Hyrule Field, Kokiri village or Castle Town on an Adreno 830, and no combination for 20 minutes. On the Adreno 840 phone **Shadow range** Short or Very short alone cut draws by 10–20% on a field walk; its time was not measured [other].

**Measured to do nothing:** the Balanced preset, the Bilinear upscaler, **Instanced draws**, **Classic render passes** and **Background pipelines** [other] (Adreno 840 phone); **Model detail distance** 0.5 alone (−1.15 ms, lower in 5 of 9 pairs) and **Full vegetation** on (+0.3 ms) [8E] (AYN Odin 3); caps of 45 and 40 [doc]; any render scale on a warm S25 Edge whose clock was already at 525–734 MHz [8E].

**Measured to hurt:** the four add-ons, Keep cave walls and the Native upscaler above; Turnip (section 6); frame generation; **Keep GPU clock up** on a warm phone (section 7).

## 6. Driver

| Fact | Value | Evidence |
|---|---|---|
| The Fold 7's stock driver | Qualcomm 512.800.64 (`0x80320040`), Vulkan 1.3.284, build 0603ba43d2 of 22 June 2026 | [F7] one report of 15 Nov 2026 from an SM-F966U (the carrier model, 12 GB, Android 17). No SM-F966U1 report was found; that it matches is [inferred] |
| What it lacks | `VK_EXT_mesh_shader`, `VK_EXT_map_memory_placed`, `VK_QCOM_queue_perf_hint` and `VK_EXT_graphics_pipeline_library` are not among its 171 extensions | [F7] |
| How Banana Native runs on it | Memory through an exported alias, mesh draws through compute, GPU clock floor through the kernel | [8E] Galaxy S25 with the same build |
| The app's gate | System is recommended from `0x80320000`; "Known good: Adreno 830 with `0x80320040`" | [doc] |

**Turnip lost every comparison on this chip** [8E]. On an Odin 3 at the Kokiri spot, v27.0.0-R3 ran 46 ms against about 38 ms, about 20% behind; the settings of that pair are not stated, so use the ratio only. In Castle Town on an Odin 3 another Turnip build ran 8.4 fps against 18.8 fps on Qualcomm's driver with Keep cave walls on (22 with it off). On a POCO F7 Ultra in Swap2-Native, Turnip ran 12.0–12.2 against 22.7–23.3 fps at Link's porch in Kokiri, with custom Qualcomm 891.14 as the faster driver.

**Custom Qualcomm builds (891.14, 891.17).** No controlled comparison with a phone's own driver exists [doc]. The nearest pair, on an Odin 3 with different builds and views, shows no gain: 30.3 fps at 31.2 ms on 891.14 against 30.2 fps at 30.0 ms on the system driver [8E]. This is a low-priority test.

**How to check which driver ran.** A picked driver can fail to load without a message: on a Galaxy S25 with Android 17 the launcher named a custom Qualcomm driver while the log showed the system build [8E].

```
[vk] driver: ... driver version 0x80320040        the system driver ran
[RED] custom GPU driver <name> did not take: ...  the picked driver fell back
```

The log is under a game's **⋯** button › **Share log**. **Settings › Readiness check › Copy report** should read `driver.version` `0x80320040`; read it again after each One UI update [doc]. The Android 17 crash in custom-driver loading needs a later Android base than the Fold 7's, and the System path never loads that code ([report 06](06-memory-and-platform-stability.md)).

## 7. Heat and clocks

**What warm Samsung phones did** (section 3.2). A bare Galaxy S25 Edge had its GPU cap at 832–734 MHz within minutes of a cold start and at 660 MHz after about 9 minutes; warm, it sat at 525–734 MHz [8E]. A Galaxy Z Fold 8 sat at 461–612 MHz [other]. The fan-cooled Odin 3 held 1050 MHz [8E]. The Fold 7's own throttling, and Samsung's clamp at launch, are in [report 02](02-fold-7-heat-power-and-samsung-limits.md).

**The clock a frame needs** [inferred]. The working: GPU time is taken as inversely proportional to the clock, starting from the Odin 3's Kokiri spot at 1050 MHz. Cells are milliseconds of GPU time.

| Frame at 1050 MHz | At 832 MHz | At 734 MHz | At 660 MHz | At 525 MHz | Reaches 33.3 ms at |
|---|---|---|---|---|---|
| Stock, 30.0 ms | 37.9 | 42.9 | 47.7 | 60.0 | about 945 MHz |
| **Foliage distance** 25%, 26.2 ms | 33.1 | 37.5 | 41.7 | 52.4 | about 825 MHz |
| Five distance settings, 19.9 ms | 25.1 | 28.5 | 31.7 | 39.8 | about 630 MHz |

The stock frame steps to 20 fps at the first clock step. The trimmed frame holds 30 only while the cap stays above about 650 MHz: the 31.7 ms step-back line sits near 660 MHz. These are lower bounds, because the frame ran 2.2–3.5 ms above GPU busy time on the Odin 3. Dungeon and path frames of 24–26 ms need about 760–830 MHz.

**A whole-phone check** [inferred]. Published stress runs leave a bare Fold 7 with 45.4–66.9% of its cold GPU rate after 20 loops (report 02). At 45.4–57.8% the stock frame becomes 52–66 ms, and holding 30 needs a cold frame of about 15–19 ms. The trimmed 19.9 ms frame sits at that edge. A stress loop is full load and a capped game is not; the difference is unmeasured.

**Keep GPU clock up** is off by default [doc].

- **What it fixed** [8E] (AYN Odin 3). Play began stuck at 20 fps after the main menu in 1 of 6 starts, because the system had lowered the GPU's top clock in the menu (734 of 1100 MHz). With the switch on: 30 fps in 6 of 6 starts, 1036 MHz in play against 864, and 572 → 986 MHz in menus. "The phone runs warmer and uses more battery."
- **On Samsung phones**, with the same kind of switch in DroidPlay Core: no gain on an S25 Edge (25 against 26.5 fps) [8E]. On a Fold 8 it gave 26–29.5 against 21 fps cool, and 17.6–17.8 against 19.9 fps warm [other].
- **When to use it.** For one start only, when play begins at 20 fps after a menu on a cool phone. Otherwise leave it off.

**Reading heat in the app** [doc]. The overlay shows a throttle dot (green, yellow, red) and GPU time. The log's `[vk] pace` line gives fps, GPU busy time, draws, thermal status and clocks every 5 s. Whether it can read the GPU clock on a Fold 7 is not known.

**A cooler** has not been measured on any book-style foldable. It belongs on the rear glass of the camera half; its effect could be anything from nothing to about ×1.4 on a GPU-bound floor (report 02).

## 8. Session survival in brief

| Risk | What was measured | State of the fix | Evidence |
|---|---|---|---|
| Low-memory kill on 12 GB | Killed 15.5–20.5 minutes in, shortly after reaching Lon Lon Ranch, in 6 of 7 runs (a debugging sequence, not six repeats), with **RAM saver: Strong** and a 30 cap | #700: 2 of 2 runs passed and were quit at 21 and 15.5 minutes. Unreleased, off by default, untested on Qualcomm's driver. The Preview caps are unmeasured | [other] AYN Odin 2, Adreno 740, Turnip |
| Collapse on 16 GB | 30 fps in Kokiri, then 9–10 fps and an out-of-memory stop within 1–2 minutes, as free memory fell from 6,492 to 1,526 MiB | none | [other] 16 GB Adreno 840 phone; the fps figures are the reporter's |
| Memory-map crash | Qualcomm's driver blocks fill the 65,530-map limit. Two sessions died after about 220,000 frames, about 2 hours at 30 fps. A Galaxy S25 on Android 17 aborted after logging 57,807 | #776: 45,498 maps after 185,000 frames. Unreleased | [8E] AYN Odin 3; Galaxy S25 |

Watch `memory maps: N of 65530` in the shared log. After any exit, read why the app stopped:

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

Neither shows a held 30 in Hyrule Field with the picture intact. A 50% render scale is the one setting that held 30 fps for 15 minutes on a bare Samsung phone with this chip, so DroidPlay Core is the plan B to try first [inferred]. Anka Native 0.3.0 is no plan B: about 14 fps in Kokiri on a POCO F8 Pro with Turnip [8E], and on a Fold 7 it would need Turnip, because it requires placed memory maps [inferred].

## 10. What to expect on a Fold 7, scene by scene

Every cell is [inferred]. The working: the Odin 3's GPU times (section 3.1), scaled by clock (section 7), set against the clock steps that thin Samsung phones showed (section 3.2). The build is v0.3.54 on the System driver with **Recommended** and a 30 cap.

| Scene | Same-chip evidence | Bare, first minutes | Bare, after 15–30 minutes | If a cooler holds the clock (untested) |
|---|---|---|---|---|
| Interiors | Link's house on a POCO F7 Ultra in Swap2-Native: 29–31 fps cool, 15–22 fps in later, hot runs | 30 | 30 or 20; the clock it needs is not known | 30 |
| Deku Tree B1, Kokiri path, forest exit | 30 fps at 24–26 ms | 30 | 30 while the GPU cap stays above about 760–830 MHz; 20 below it | 30 |
| Kokiri standing spot | 30.2 fps at 30.0 ms; 1.4–3.3 ms to spare | 30, with a thin margin | 20 from the first clock step. With the five distance settings, 30 down to about 650 MHz | 30 if the clock holds near 1050 MHz |
| Kokiri village, Hyrule Field | 20.0 and 20.1 fps | 20. With **Draw distance** Medium or Short, 30 is possible but unmeasured on this chip | 20 | 20; unmeasured with the distance settings |
| Castle Town | 22 standing, 19 walking; about 14.5 in Swap2-Native | 20 or lower | 20 or lower | 20 |

Nothing in this table is a Fold 7 measurement. Three things could change the outdoor rows: distance settings combined with cooling, a render scale in another runner, or the next release. None has been measured on this phone.

## What changes against the earlier reports

The earlier reports are those of 30 November 2026: [06](../06-switch-2-games-natively-alongside-windows-stack.md), [07](../07-closing-open-challenges-banana-anka.md) and [11](../11-claude-fact-check-of-gemini-f7rk-unified.md). "Kit" is `kit/manifests/oot-switch2.json`.

| Earlier statement | Where it was made | What holds now | Evidence |
|---|---|---|---|
| "Draw distance Medium/50 (draws 3,018 → 1,885 …)" in the Castle Town market | 07 §1 | 1,885 was at distance 50. Medium is 150 and barely changes the market; it does work in Hyrule Field | [other] |
| The runner accepts caps of 60 / 30 / 20 / 15 | 11; kit | The list is 60 / 45 / 40 / 30 / 20 and the real rates are 60, 30 and 20 | [doc] |
| **Recommended** includes Draw distance Medium and a 30 cap | 07 §1; kit | It sets the System driver, Performance and Full vegetation off. The default cap is 60 | [doc] |
| No Adreno 830 driver exposes mesh shaders | 06 §3.2; 07 §3.1 | Turnip v27.0.0-R3 does, by emulation, and is still about 20% slower. No Qualcomm driver does | [8E] |
| "Kokiri Forest about 26–30 fps" for this chip; 20 fps outdoors as an extrapolation | 06; 07; 11 §8; kit | 26–30 is an Adreno 840 figure. On a fan-cooled Adreno 830 device: 30.2 fps at one Kokiri spot with 1.4–3.3 ms to spare, and 20.0 / 20.1 / 22 fps outdoors, now measured | [8E] |
| "Keep GPU clock up" tied to thermal headroom; "Swap2-Native measured 30 fps in 6 of 6 runs" | 11 §6; kit | A per-game switch against a menu-induced clock cap, measured on an AYN Odin 3 in Banana Native. It adds heat | [8E] |
| The owner of the memory maps is unproven; "no fix at the cause yet" | 11; kit | The cause is measured (the driver's host blocks) and a fix is merged, unreleased | [8E] |
| Stock driver "512.800.48"; the Fold 7's "most likely `0x80320040`" | 06 §3.2; 07 §1 | `0x80320048` is 512.800.72, the Odin 3's driver. The Fold 7's 512.800.64 is now read from a Fold 7 report | [F7] |

The kit's `home` (GitHub) and its path for **Keep GPU clock up** ("Settings >") are also out of date: the home is the address in section 1, and the switch is on the game page.

## Open questions and what would settle them

| Question | What would settle it |
|---|---|
| Does a bare Fold 7 hold 30 fps at the Kokiri spot and in Hyrule Field, and for how long? | The floor test of [report 07](07-proving-a-30-fps-floor.md), 30 minutes a scene, at stock settings and then with the five distance settings |
| Which GPU clock does One UI allow after 2, 10, 20 and 30 minutes, and is the app clamped at launch? | The `[vk] pace` lines of the shared log, and the kit's clock samples |
| Do the distance settings lift Hyrule Field, Kokiri village or Castle Town to 30 on this chip? | A/B runs at Auto, Medium and Short, with GPU time read from the overlay |
| Does the SM-F966U1's current firmware still carry 512.800.64? | **Settings › Readiness check › Copy report** |
| Does a cooler on the camera half keep the GPU cap above about 650 MHz? | The same floor test, cooled |
| Is a 12 GB unit killed at 15–20 minutes, and do the Preview's caps prevent it? | A 30-minute route that reaches Lon Lon Ranch, with the exit reason read afterwards |

The kit commands for the first two rows are below; `doctor` lists the runner's package name. The kit's present pass rule is too loose for a floor, so use the rule in report 07.

```
python3 kit/f7.py doctor
python3 kit/f7.py bench --package <package> --minutes 30 --target 30
```

## Sources

All pages were read on 2 December 2026. The dates are the sources' own.

Banana Native, the project's own home:

- Repository and README: https://git.eden-emu.dev/Wick3dPhant0m/BananaNative (README changed 1 Dec 2026)
- Releases: https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/releases/tag/v0.3.54 (28 Nov 2026) ; https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/releases/tag/v0.3.55-preview (28 Nov 2026) ; https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/releases/tag/v0.3.52-preview (23 Nov 2026) ; https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/releases/tag/v0.3.51 (22 Nov 2026) ; https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/releases/tag/v0.3.50 (21 Nov 2026) ; https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/releases.rss ; https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/actions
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

This repository:

- `kit/manifests/oot-switch2.json` and `kit/README.md` (30 Nov 2026)
- [notes/ocarina-banana-state.md](notes/ocarina-banana-state.md), [notes/ocarina-measurements.md](notes/ocarina-measurements.md), [notes/ocarina-adreno830-driver-mesh.md](notes/ocarina-adreno830-driver-mesh.md), [notes/cross-framegen-upscaling.md](notes/cross-framegen-upscaling.md), [notes/cross-memory-stability.md](notes/cross-memory-stability.md), [notes/cross-pacing-measurement.md](notes/cross-pacing-measurement.md) and [notes/prior-ocarina.md](notes/prior-ocarina.md), with their fact-check files in [notes/verification/](notes/verification/README.md)
- The verdict on every decisive claim: [report 08](08-claims-ledger.md)
