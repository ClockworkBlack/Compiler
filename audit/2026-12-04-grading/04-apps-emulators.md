# Review D: the apps and the emulators

Reviewer: an outside reviewer, 4 December 2026. Read-only: nothing in the repository was changed.

Five disciplines, each graded on its own:

1. GameNative as an app (Winlator lineage, containers, settings, Steam integration, the F7 Kotlin patches as engineering).
2. Banana Native and Switch 2 static recompilation (how the Ocarina recompile runs, the renderer's NVN-to-Vulkan path, pipeline caches, the F7 C patches as engineering).
3. Ocarina's picture problems (flicker, pop-in, gold flashes: method and causes).
4. Dolphin, NFL Street Reborn and the native ports (Ship of Harkinian).
5. Routing and architecture, and the GPL analysis of the F7 builds.

**What I read.**
- Chain links 3, 4, 6, 18 and 19 in full. Links 1, 2, 16 and 17 skimmed, with their conclusions read.
- `research/gamenative/` (01, 02, 04), `research/objects/` (README, 01, 02, 03, 04, 05), `research/13-banana-native/` (01, 07, and design study 06), report 11 (sections 5–8), `expert/dolphin/` 05 and 08.
- `banana/`: README, `picks.tsv`, `pins.env`, `scripts/stage_from_apk.py` and `check_pack_fit.py`. I read the code of patches 0003, 0005, 0007, 0009 (all of it) and 0015 (the controller and its hook).
- `kit/gamenative/`: README, FULL-STEAM.md, patches 0001 and 0004, and `upstream-report-gta5-activation.md`.
- The workflow `.github/workflows/banana-native-f7.yml`, and the two hand-over refs on the public remote (`git ls-remote`, `git fetch`).
- Dolphin's current source on the web, for five code claims.
- Only after forming my view: audits 01, 02, 04, 09 and 10 of 3 Dec, and exam gradings `gamenative`, `switch`, `dolphin` and `architecture`.

**Tags.**
- [verified at source]: I read the file, code or remote myself.
- [expertise, high/medium/low]: my own knowledge, with my confidence.
- [unverifiable]: after mid-2026, with no source I could open.

Banana Native, the Switch 2 Ocarina, GameNative 1.4.x, Dolphin 2606–2609b and Mesa 26.x all come after my knowledge. I judged them by the repository's own evidence.

---

## Scores

Scale: 95–100 beyond the top 1 %; 85–94 top 1 %; 70–84 strong senior; 55–69 competent; 35–54 enthusiast; under 35 superficial.

| Discipline | Overall | Accuracy | Mechanism depth | Breadth | Grounding on this phone | Quantitative rigour | Judgment and actionability | Currency |
|---|---|---|---|---|---|---|---|---|
| 1. GameNative as an app | **77** | 80 | 80 | 85 | 40 | 60 | 80 | 80 |
| 2. Banana Native and static recompilation | **76** | 80 | 80 | 80 | 50 | 70 | 78 | 88 |
| 3. Ocarina's picture | **69** | 78 | 64 | 74 | 35 | 66 | 78 | 85 |
| 4. Dolphin, NFL Street, ports | **63** | 84 | 60 | 58 | 10 | 48 | 70 | 85 |
| 5. Routing, architecture, licensing | **74** | 80 | 72 | 78 | 30 | 50 | 82 | 78 |

**Summary.** This is strong senior work, with the discipline of a good lab notebook: every line traced to a source, overturned lines kept, and decision rules written before the data. Its main weakness is shared by all five disciplines: very little has run on the phone.
- The picture work is careful bookkeeping around one unproven mechanism, and it has no tool that sees inside the GPU.
- The two Banana control loops (0005, 0015) are well built as state machines. But their effect on power and their interaction with each other were never modelled.
- The GPL analysis is right in substance, but it is framed as a duty that starts later. In fact both GPL APKs are already on refs of the public repository, with no licence or source pointer.

---

## 1. GameNative as an app: 77

### Strengths

- **The W^X and target-SDK reasoning** (`chain/16-gamenative-app.md:53`, D16.29) explains why the legacy flavour targets SDK 28 and what changes for a target-36 F7 build. Audit 09 sharpened the wording; the core point is right. [verified at source; expertise high]
- **The full Steam client is understood from the inside** (`kit/gamenative/FULL-STEAM.md`): the stand-in `appmanifest_228980` with build 1 and no depots, the `steam.cfg` bootstrapper inhibit, the CDN-auth refusals, route C's `steamwebhelper` failure. Patch 0005 writes the live PICS build instead of fighting the client. That is the right lever. [verified at source]
- **Patch 0001's cap ladder** (`kit/gamenative/patches/0001-*.patch`) builds its rungs from the panel's refresh divisors, filtered to 20 and up and below the user's cap, instead of the fixed 60/45/30. Its thermal step has hysteresis: step at headroom 0.80, no upward probe while at 0.75 or more, a 300-cycle back-off and a 120-cycle dwell (lines 184–217). This is a sound small controller. [verified at source; expertise high]
- **`STEAMHOST_LAUNCH_PARAMS`** (`kit/gamenative/upstream-report-gta5-activation.md`, Issue A): the trick of replacing the stand-in's launch parameters rests on the order of `envVars.putAll(container.envVars)` in `XServerScreen.kt`, read at two commits. That is a source-level finding, not folklore. [verified at source, as the repo quotes it]
- **The upstream report drafts are well written for a maintainer**: what was needed, what was ruled out, the order of runs, and the account question kept apart from the code. Personal details are replaced by placeholders. [verified at source]

### Errors

1. **The STATE file and the chain name the wrong APK on the GameNative hand-over ref.** (high)
   - STATE ("GameNative F7 patches"), D16.38 (`chain/16-gamenative-app.md:62`), B16.3, O16.1 and `kit/gamenative/FULL-STEAM.md:10` all say `GameNative-F7-51f07a6` (all five patches, 0005 included) waits on `refs/builds/gamenative-f7` for signing.
   - The ref on the public remote now holds `GameNative-F7-c0115b2-app-modern-release.apk` in two parts. `kit/gamenative/README.md:30` says that build has 0001–0004 and 0006, **not 0005**.
   - Route B is "patch 0005's APK, with GTA V downloaded again inside the F7 app". A session that signs what is on the ref, as STATE directs, would hand the owner an APK without the patch that route needs, after a long re-download.
   - Nothing in `chain-inbox/` records the change. [verified at source: `git ls-remote origin`, `git fetch origin refs/builds/gamenative-f7`, `git ls-tree`]
   - Fix: rebuild 0001–0006, or name the commit in STATE and D16.38, and have the hand-over commit message list its patches.
2. **"Five patches" where there are six; "0004 has never run" when it has.**
   - `kit/gamenative/README.md:5` still says "Five patches"; `patches/` holds 0001–0006, and line 139 describes 0006.
   - STATE says 0004 "has never run". The same README (line 24) records its first run on the phone on 3 Dec: *Could not get the CD key: CancellationException*.
   - [verified at source]. Low, but it is the kind of drift that misleads the next session.
3. **Patch 0004's error handling is wrong for coroutines, and its timeout is not the binding one.** (medium)
   - The code: `runCatching { withTimeout(20_000) { steamApps.getLegacyGameKey(appId).toFuture().await() } }` inside `CoroutineScope(Dispatchers.Main).launch` (patch 0004, lines 39–40 and 81).
   - **The 20 s never fires.** The README already found that JavaSteam's `AsyncJobSingle` cancels the job after its own 10 s, so the patch's 20 s `withTimeout` never fires first. The fix the README hints at ("wait longer") has to raise the job's own timeout before `toFuture()`; JavaSteam ports SteamKit's settable `Timeout` [expertise medium]. A longer `withTimeout` alone will not do it.
   - **`runCatching` swallows cancellation.** It catches `CancellationException`, so a real cancellation of the surrounding work is turned into a dialog message.
   - **The scope is unstructured.** `CoroutineScope(Dispatchers.Main).launch` is tied to no lifecycle, so the dialog can fire after the screen is gone.
   - [verified at source; expertise high on Kotlin coroutines]
   - Fix: a lifecycle scope; catch `TimeoutCancellationException` and the job's failure explicitly and rethrow other cancellations; set the job timeout to 30–60 s.

### Gaps

- **The path from DXVK's present to the panel is unmodelled** (medium; link 16 or 17). Patch 0001's refresh-divisor rungs assume a frame paced at the cap reaches the panel evenly. In GameNative, DXVK presents into Wine's X11 path (an X server, or Gamescope) that composes onto an Android surface. Whether that path keeps even cadence at 30 on a 120 Hz panel, or adds a frame of jitter, decides whether a "divisor" rung is really even. Nothing in the chain measures present-to-display timing for GameNative: no `dumpsys SurfaceFlinger --latency` for its layer, no Perfetto frame timeline. [expertise medium]
- **The F7 app has no debuggable variant** (medium; link 16, builds). Every question about what the wrapper loads (test 6, "Found no drivers") is read from logcat strings. A debuggable F7 build would allow `run-as`, inspection of the app's files, and GPU tools (AGI) without root. [expertise high]
- **No licence or source pointer ships with the F7 APK on its public ref.** See discipline 5.

### What audit 09 and the exam missed or rated too kindly

- Audit 09 is the strongest of the audits I read: the known-config risk at Enhanced's first launch, Legacy's container not at defaults, and test 6 reading success from silence are all good. I agree with them and do not repeat them.
- **Missed:** the hand-over ref no longer holds the APK that STATE, link 16 and FULL-STEAM.md name (error 1). This is the one finding here that would waste the owner's time directly.
- **Missed:** patch 0004's coroutine faults. The audit treated 0004 only as "never run" or a timeout. The README had already found the timeout, but not that the patch's own timeout cannot fire first.
- **Rated a little high:** "Accuracy 4/5" for links 16 and 17 is fair for the data lines. But STATE, the page the owner acts on, carried two stale statements about the F7 APKs (errors 1 and 2) after the audit.

---

## 2. Banana Native and Switch 2 static recompilation: 76

### Strengths

- **Pack-key analysis that is enforced, not just written down** (`chain/18-banana-native.md:54`, D18.35; `banana/README.md`, "Your prepared game keeps working").
  - The two keys (code key, shader key) and their inputs were read in source.
  - `check_pack_fit.py` then compares every input with the official APK in CI, so an F7 update can never force a new Prepare without the build failing.
  - That is real engineering hygiene. [verified at source]
- **The driver gate read in source, with the arithmetic shown** (`chain/03-ocarina-runner.md:21`, D3.7, and line 103): `recommend driver.id=8,driver.version>=0x80320000 driver=system`, and why `0x80320027` reads as 512.800.39. This is how to settle "which driver does the app pick" without a phone. [verified at source]
- **Per-driver pipeline caches** (D3.21): a driver switch costs a warm-up only the first time. This prevents a classic A/B error, where the first run on a new driver is slow and gets blamed on the driver. [verified as the repo restates it; the upstream code is unverifiable]
- **Patch 0005's diagnosis of upstream's floor on a host-DCVS kernel** (`banana/withdrawn/0005-*.patch` since 4 Dec, lines 21–42 and 83–103). On a kernel that takes only "highest" or "governor", the 25 % steps all mean "highest". The patch adapts (`step = host_bin ? top : 25`, drops only from above 0, a 300-frame window for a drop taken back) and simulates upstream's back-off fault before changing it. Its header says plainly that "The power saved is not measured on this phone". [verified at source]
- **Patch 0009 is a careful SPIR-V pass** (`banana/patches/0009-*.patch`, lines 147–282).
  - It rewrites only stores into float colour outputs that have a Location, component-wise.
  - It refuses any module that hands an output's pointer on, and says so.
  - It adds the new type and constant IDs above the old bound, and it is not a pack key.
  - It carries its own SPIR-V unit test: one each of `OpIsNan`, `OpIsInf` and `OpLogicalOr`, and one more `OpSelect`, per store.
  - Depth and built-in outputs are left alone by construction.
  - [verified at source; expertise high on SPIR-V]

### Errors

1. **Patch 0015's open-area sensor depends on the clock, and the build's own floor moves the clock.** (medium-high)
   - **The sensor.** The open latch's entry and hold use the GPU busy median in ms: `busy = draws >= 1800 || gpu_p50 >= 28`, `lit = draws >= 1300 || gpu_p50 >= 22` (patch 0015, lines 166–167), fed `vkpace_pct(P.gpu_us, P.ng, 50)` (line 259).
   - **The coupling.** GPU busy time per frame grows as the clock falls. While the 20 fps hold is on, patch 0005's floor drops to the governor once the span p90 sits more than 5 ms under the 50 ms period. The governor then lowers the clock to fill the slack, which raises the busy ms.
   - **The effect.** Indoors, with draws far under 1,300, `gpu_p50 >= 22` can keep the open latch on. The player keeps the 20 fps hold and the shorter distance in a house. That contradicts the header's "Indoors nothing changes the distance" (line 112) and the research's "full picture in houses" goal (line 102).
   - The project already normalises by clock elsewhere: D6.12 (`chain/06-ocarina-picture-and-build.md:26`) uses busy × clock ÷ draws.
   - [verified at source for the code; the effect is inferred, expertise medium]
   - Fix: base the latch on draws and GPU cycles (busy × current clock), or on draws alone for the exit.
2. **Patch 0015 can still flap, against its own claim.** (medium)
   - The header says "Two states, each latched so nothing flaps" (line 104). The entry is 1,800 draws, the stay line 1,300, the exit 30 s under it.
   - The header's own example: a shorter Draw distance took a Hyrule Field walk "from about 2,600 to 1,445 draws", about 44 % fewer (line 100).
   - So any scene whose full-distance count is about 1,800–2,300 drops under 1,300 once the actuator acts. After 30 s it leaves the latch and restores the distance, the count goes back over 1,800, and two windows (10 s) later it latches again.
   - That is a limit cycle of about 40 s, with a visible distance pop at each turn. The actuator feeds the sensor, and the hysteresis band (1,300 against 1,800, about 28 %) is narrower than the actuator's effect (about 44 %).
   - [verified at source for the code and the figure; the cycle is inferred, expertise high on the mechanism]
   - Fix: judge the exit on the count the scene would have at full distance (counted, or scaled by the known cut), or make the stay line lower than the actuator's worst cut. A plant-in-the-loop test in `t_android_adapt` with a draw count that responds to the distance would catch it.
3. **Patch 0003's header states a cause the chain withdrew.**
   - The header (lines 10 and 36) says "lmkd closed the game", and line 47 calls it "the Fold 7's crash".
   - D5.12 (`chain/05-heat.md:26`) now reads: no crash or GPU-hang line; "the kill came after the app went to the background"; memory as the cause is [inferred].
   - The patch also guards with `MemAvailable` less a 2 GiB reserve. lmkd on current Android acts on memory pressure (PSI) and swap use, not on MemAvailable. With 20 GiB of zram, MemAvailable can look healthy while swap thrashes, or the other way round. The reserve is a heuristic, not a mechanism. [verified at source; expertise medium on lmkd]
   - Cost: audit 02 found that this reserve is what makes the warm-up run one compile at a time. So 0003 lengthens the warm-up on which run A waits.
   - Fix: correct the header, and keep the reserve only for play, not for the warm-up (audit 02's `DM_VK_PSO_MEM_KEEP_MB=0` step).
4. **"No quick cache-only try" is a fact about the code, worded as a fact about drivers.**
   - `research/objects/01-symptoms-causes-fixes.md:113`: on drivers without graphics pipeline libraries "there is no quick cache-only try, so a pipeline is skipped".
   - Core Vulkan 1.3 has a cache-only creation attempt that does not need pipeline libraries: `VK_PIPELINE_CREATE_FAIL_ON_PIPELINE_COMPILE_REQUIRED_BIT`, from pipeline creation cache control. On this driver it is likely present, as a 1.3 driver.
   - If Banana Native uses it only on the library path, the sentence describes Banana's code, not the driver.
   - [expertise high on the API; whether Qualcomm's driver honours it with a warm cache is untested]. Low impact today, because prewarm rebuilds the list, but it is a cheap upstream suggestion.

### Gaps

- **The power claims behind 0005 and 0015 are not measured or planned** (medium; link 18, O lines). D18.46's proof criteria for 0005 are mechanism-only: "KGSL 0 %" in menus, MHz under the cap. The battery's `current_now` and `charge_counter` are readable without root. A same-scene, cool-start A/B at a fixed cap (AUTO=0 against AUTO=1, 10 minutes each) would put a number on it, which the exam's grader noted no source has (`chain/exam/grading/switch.md:157`). [expertise high]
- **0005 and 0015 were never analysed together** (medium). One sets the clock floor from the span, the other the frame hold from draws and GPU time; each moves the other's input (error 1). Their host tests are separate. [verified at source]
- **The compiled stage's provenance** (medium; discipline 5). Every F7 APK copies `libdmsh_xlate.so` and five other libraries byte for byte from the official APK (`stage_from_apk.py`, lines 24–25). Nothing shows that those binaries are built from `BASE_COMMIT`.

### What audit 02 and the exam missed or rated too kindly

- Audit 02 is good on the warm-up (its finding 1). Its finding 4 already raises the packer stage's licences; I sharpen that under discipline 5.
- **Missed by both:** the clock-dependent sensor in 0015 and the 0005–0015 coupling (errors 1 and 2). Audit 04 checked D6.23 only against 0015's header ("leaves out its 0.05 headroom hysteresis") and never read the controller against the plant.
- **Missed:** 0003's stale cause, and that its MemAvailable guard is a proxy for a mechanism lmkd does not use.
- **Rated too kindly:** "Depth 4/5" for link 18. The patches are read deeply as code, but not as control systems.

---

## 3. Ocarina's picture problems: 69

### Strengths

- **The sky-through mechanism is sound and tied to the draw order** (D6.30): sky first, then a depth prepass, then colour draws with an EQUAL depth test. A missing colour draw over intact depth shows the sky, brightened by fog and bloom. The "gold" step is labelled low confidence, as it should be. [verified at source; expertise high]
- **The flicker A/B is designed before the data, with guardrails** (`chain/06-ocarina-picture-and-build.md:33`, D6.19; D6.32).
  - It uses two spots, live sliders with no restart, a still camera and a screen recorder.
  - It never sets `DM_VK_OCCLUSION=0` as a default, because the game also derives lights from the counts.
  - It keeps a back-out rule for patch 0006.
  - [verified at source]
- **Patch 0007's instruments are well thought out.**
  - The lag is counted with the replay worker's frame, not the game's.
  - The "flips" line separates false zeros at a still camera from real occlusion.
  - The hold table is direct-mapped on the report address and resets on a collision (lines 112–116). So a collision costs a missed hold, never a wrong one.
  - [verified at source]
- **The 0009 header keeps what is known apart from what is not.** It names the shader, says the cloud shows on Adreno with the rows off and not with them on, and that "Not known: whether this cloud is one of the golden flashes". [verified at source]

### Errors

1. **The NaN mist is put down to Adreno, with no control on another GPU.** (medium)
   - The claim: "Adreno keeps the NaN in the scene colour and the later passes spread it" (patch 0009, lines 17–21; `banana/patches/0009-*.patch:150`).
   - Both arms that show it are Adreno: Qualcomm's driver and Turnip on the same chip.
   - The shader divides by a sum that is 0. On any IEEE GPU that gives NaN. So the question is why the Switch 2 does not show the cloud. Three explanations fit:
     - (a) The original NVIDIA code multiplies with "0 × anything = 0" (FMZ-style) semantics, or uses a reciprocal whose 0 × inf the translator lowers as IEEE.
     - (b) The NVIDIA blend or format path drops NaN on write.
     - (c) Adreno-specific NaN keeping.
   - Only (c) is what the patch states. (a) would mean other shaders carry the same fault and the two-key list is a symptom patch.
   - [expertise medium: Switch 1 translators had to handle FMZ multiplies explicitly]
   - Fix: run the mist spot with `DM_VK_FS_NAN_ZERO=0` on one non-Adreno Android GPU (Mali or Xclipse), and grep the translator for how the source's FMZ multiplies are lowered.
2. **The A/B's "lost" rule cannot show the hold working.** Audit 04 (finding 1) caught this: patch 0007 counts lost before the hold acts. I checked it at lines 114 and 122 and agree. Not repeated.

### Gaps

- **The flicker's mechanism lacks the tiler hypotheses that would discriminate it** (high; link 6, L6.3 and O9.3).
  - The facts so far: a run of about 15 queries late in one long render pass reads 0, and splitting the pass cures it (D6.13, D6.15). That signature fits three tile-rendering faults:
    - (i) a fixed number of query slots per pass or per command buffer, past which results are dropped;
    - (ii) per-bin results mis-summed in GMEM (binned) mode;
    - (iii) the binning pass's visibility stream culling the query draws in bins where they look invisible.
  - The A/B's arms test LRZ, dynamic state, the hold and the split spacing. None separates (i) from (ii) and (iii).
  - **Two cheap discriminators:**
    - Log the index within the pass of the first zero. A fixed index across scenes points to (i).
    - Change the render resolution (the 960×540 Performance scene against full), which changes the number of bins without touching the game. A zero share that moves with the bin count points to (ii) or (iii); one that does not points to (i).
  - [expertise medium-high on tilers; audit 04 named only (ii), as "per-tile counts summed".]
- **No GPU capture or validation tool is planned** (high; link 6, builds).
  - The F7 build is the project's own APK. A debuggable variant would allow AGI or RenderDoc captures and the Khronos validation layer, including synchronization validation, on an unrooted phone.
  - Validation would catch translator faults like #661's push-descriptor fault on any driver, which is exactly the class of fault the objects study ranks high.
  - Everything so far is inferred from counters and screen recordings. [expertise high]
- **A minimal repro for the driver fault is missing** (medium). A small Vulkan program with one long pass, about 40 occlusion queries and depth, run on 512.800.39, would show whether the Qualcomm fault reproduces outside Banana Native. It would also give a bug report Qualcomm or Samsung could act on, and a test that survives driver updates. [expertise medium]

### What audit 04 and the exam missed or rated too kindly

- Audit 04's first two findings (the "lost" rule; freezes over 1 s that the floor test never judges) are excellent. Its "Driver flicker" note (lines 386–389) names one tiler mechanism without turning it into a test.
- **Missed:** the bin-count discriminator, the index-of-first-zero log, a capture or validation build, and the non-Adreno control for the NaN.
- **Rated too kindly:** "Depth 4" for link 6. The diagnosis stops at "false zeros on Qualcomm" and has no tool that sees inside the GPU. I would give 3.

---

## 4. Dolphin, NFL Street Reborn and the native ports: 63

### Strengths

- **The code claims I checked against Dolphin's source are right.** [verified at source, Dolphin master on the web]
  - EFB access from the CPU is off by default (`GFX_HACK_EFB_ACCESS_ENABLE ... false`). My own memory said otherwise; the repository is right.
  - On Android the OpenGL backend is added first, with the comment "we prefer OpenGL over Vulkan due to OpenGL supporting more features" (D19.16).
  - Turnip is mapped to Mesa/freedreno before the Qualcomm vendor branch (`DriverIsMesa` is checked before `vendor_id == 0x5143`; D19.13).
  - Shader compilation's default is Specialized, VSync's default is off, and the bounding box is off by default.
  - Dolphin's Vulkan context has no framebuffer-fetch feature bit, consistent with D19.16's reason.
- **The game INI work goes to Dolphin's lookup rules** (`chain/19-dolphin-and-native-ports.md:105`, L19.20). Dolphin looks INIs up by ID, ID with revision, first three letters and first letter. So `f7 nfl prepare` must match the image's real ID, and the kit warns. That is the right level of care.
- **The colour miscompile workaround is weighed with real costs** (S19.4): Hybrid Ubershaders now enough with 2609b; Exclusive costs 6–21.5 % [other]. Its gate's reach to this driver is kept open.

### Errors

1. **"Divides 120 Hz evenly" is not exact** (L19.16 at `:101`, C19.9 at `:119`). NTSC runs at 59.94 Hz. Audit 10 (finding 9) worked out the slips: about 0.17 a second on the inner screen, 0.79 on the cover screen. I agree and do not repeat it.
2. **S19.12 (Ship of Harkinian "frame cap 60")** is frame interpolation over a 20 Hz game logic. Audit 10 finding 4. Agree.

### Gaps

- **The CPU side of Dolphin is missing from the settings** (medium; link 19, S lines). Audit 10 put the CPU into the speed model. I add that no S line covers what an owner can change:
  - Dual Core (on by default on Android, `expert/dolphin/08-config-and-game-inis.md:240`);
  - Sync GPU Thread for a game that misbehaves with dual core;
  - the emulated CPU clock override;
  - the JIT.
  - Nor is there a check of whether Samsung's 2.0 GHz CPU ceiling (seen for Banana Native) applies to Dolphin at all. That is a per-app policy, so it may not. [expertise medium]
- **The shader threads can be set in the game INI the kit already writes** (low-medium; S19.5).
  - D19.18 records that Compile Shaders Before Starting uses one thread on Android "unless a thread count is set".
  - The kit writes GN7E69.ini anyway, and a `[Video_Settings]` entry for the precompiler and compiler thread counts would apply only to this game.
  - The chain notes the default but never acts on it. [expertise medium on Dolphin's game-INI mapping]
- **Ubershader cost on this GPU class is not separated from the miscompile fix** (low). Hybrid mode runs ubershaders until the specialised shaders are ready. On Adreno those large, branchy shaders are the costly part of a cold session. The first session per backend and driver is a warm-up (audit 10 noted the cache side).
- **"No basis" for 60 fps is honest but cheap to fix** (low). One 2-minute run at 1x showing Dolphin's speed % in a busy scene would settle whether the CPU or the GPU limits it, before any 30-minute floor run. The exam's Q3 decision rule already reads speed against resolution; nothing in O19.x tells the owner to do that first.

### What audit 10 and the exam missed or rated too kindly

- Audit 10 covered the big misses (the CPU ceiling, 59.94 Hz, interpolation, the practical setup from report 02), and its ratings (depth 3, extensiveness 3) are fair.
- **Missed:** the owner-facing CPU settings, and the per-game shader thread counts that the kit could write.
- **Too kind:** "Accuracy 4" counts data lines. The settings an owner would act on (S19.4–S19.6, S19.12) rest on GPU-only reasoning. I would give the discipline as a whole 3 out of 5 on judgment.

---

## 5. Routing, architecture and the licensing analysis: 74

### Strengths

- **Report 11's architecture decision is right, for the right reasons** (`research/11-claude-fact-check-of-gemini-f7rk-unified.md`, section 5).
  - Upstream churn.
  - Licence boundaries.
  - The process model: ADPF can cover only the caller's own threads; Wine and FEX run as child processes.
  - Signing and data separation.
  - It also gives a workable "shared policy, not shared code" plan.
  - [expertise high]
- **The do-not-build list** (C4.x, B4.7–B4.22 in `chain/04-what-to-build.md`) gives each rejection a condition that would reopen it. That is rare and valuable. [verified at source]
- **The GPL reading is correct in substance** (D18.37–D18.39, L18.16).
  - The Android app is GPL-3.0-or-later as a whole.
  - Building with `-PnxLsfg=false` does not lift the GPL, because the packer is GPL.
  - The review export is not Corresponding Source.
  - lsfg-vk's later CC BY-NC-ND licence keeps today's code out; earlier GPL grants stand.
  - No signing key need be disclosed, because the User Product clause does not apply to a bare APK.
  - [expertise high on GPLv3's text; not legal advice]

### Errors

1. **GPL APKs are already public, without a licence or a source pointer. The chain frames the duty as future.** (high)
   - C18.6 (`chain/18-banana-native.md:103`) reads "Every F7 APK that is published needs its Corresponding Source"; STATE item 11 lists it as undone.
   - But both hand-over refs sit on the public repository and anyone can fetch them:
     - `refs/builds/banana-f7` holds `banana-native-f7-v0.3.54-4be0144a.apk` with `SHA256SUMS`, `build-info.txt`, `apk-compare.txt` and a pack-fit report;
     - `refs/builds/gamenative-f7` holds the GameNative F7 APK in two parts with `SHA256SUMS`.
   - Neither tree holds COPYING, a NOTICE, or a pointer to the source.
   - The workflow says the ref exists only to hand the APK over for signing (`.github/workflows/banana-native-f7.yml:146–153`). Under GPLv3 that is still conveying, because others can receive copies.
   - [verified at source: `git ls-remote origin`, `git fetch`, `git ls-tree` on both refs]
   - The fix is cheap and can come before B18.1's full archive. Add `COPYING` and a `SOURCE.md` to each hand-over commit. It names the upstream commit, `picks.tsv`, the patches and the workflow at this repository's commit, and says where the stage came from (next item). Or move the hand-over to a private channel.
2. **The source offered may not correspond to the copied binaries.** (medium; this sharpens audit 02's finding 4)
   - The F7 APK's GPL component that forces the GPL, the mesh translator in `libdmsh_xlate.so`, is not built by the F7 workflow. It is copied byte for byte from the official APK (`banana/scripts/stage_from_apk.py:24–25`; `pins.env:11–12`).
   - "Corresponding Source" means the source that generates *that* object code.
   - Nothing shows that the official APK's stage was built from `BASE_COMMIT`. That is not unlikely, as a release APK and its tag usually match, but it is unchecked.
   - Under GPLv3 the F7 publisher, not upstream, owes the source of what it conveys.
   - Options:
     - rebuild the stage from upstream's `android/ondevice` scripts in CI and compare hashes;
     - or obtain upstream's statement that v0.3.54's APK was built from that tag, and archive both.
   - [verified at source for the copying; expertise medium on the legal reading]
   - The permissive parts (Python, SPIRV-Tools under Apache-2.0 with its NOTICE, Capstone, zbic) need their notices in the APK's release regardless.
3. **Report 11's "Only GameNative needs our fork and our key" was corrected; the shell's licence was not settled** (low). C4.7 notes the repository has no licence file. The kit is described as "MIT" in study 06, section 3, but nothing grants that. [verified at source]

### Gaps

- **An entitlement check before engineering** (medium; link 1 or 8, as a rule).
  - The GTA V route spent 14 Wine builds and 12 patches on the launcher. The deciding fact, that Steam has no CD key for the account (D8.10), came from a one-minute tool run.
  - The same pattern now faces Enhanced: a 105 GB download whose need for a key is "untested", while `steam-cdkey` already got `Fail` for 3240220 too.
  - A route rule "check entitlement and ownership first" belongs in link 1. [verified that D8.10 covers both app IDs; the ordering of the earlier work is inferred from link 8, medium confidence]
- **Corresponding Source must outlive upstream's server** (already in audits 01 and 02). Agree; not repeated.

### What audits 01 and 02 and the exam missed or rated too kindly

- Audit 02 (finding 4) and audit 01 (expert review b2) both treat the GPL as a duty for future releases. **Neither checked the refs on the public remote.** The exam's architecture Q4 grades "each published F7 APK needs its Corresponding Source" as a must-have, but nobody asked whether one is already published. *(5 Dec: marked in the last section of [architecture.md](../../chain/exam/grading/architecture.md), Q4 points 3 and 4.)*
- Audit 01's "Extensiveness 3/5" is fair. Its "Accuracy 4/5" stands. On licensing I would rate preparedness lower: the analysis is right, but the repository is already out of step with it.

---

## Cross-cutting

**The top errors, in order of what they cost the owner:**

| # | Error | Where | Tag |
|---|---|---|---|
| 1 | The GameNative hand-over ref holds c0115b2 (no 0005), not 51f07a6; STATE and the chain tell a session to sign it for route B | `research/STATE.md` "GameNative F7 patches"; `chain/16-gamenative-app.md:62`; `kit/gamenative/FULL-STEAM.md:10` against `kit/gamenative/README.md:30` and the remote ref | verified at source |
| 2 | Both GPL APKs are conveyed now on public refs with no licence or source pointer; the chain treats this as a future duty | `chain/18-banana-native.md:103` (C18.6); `.github/workflows/banana-native-f7.yml:146–153`; refs on origin | verified at source |
| 3 | 0015's open latch uses clock-dependent GPU ms, coupled to 0005's floor, so it can lock in indoors | `banana/patches/0015-*.patch:166–167, 259` against `:112`; `chain/06-ocarina-picture-and-build.md:26` | code verified; effect inferred (medium) |
| 4 | 0015 can cycle about every 40 s, because its hysteresis band is narrower than its own actuator's effect | `banana/patches/0015-*.patch:100, 104–107, 120–123` | code verified; cycle inferred (high) |
| 5 | 0009 puts the NaN cloud down to Adreno with no non-Adreno control; an FMZ lowering in the translator would make it a symptom patch | `banana/patches/0009-*.patch:17–21, 150` | expertise (medium) |
| 6 | 0004's timeout cannot fire first, and it swallows cancellation in an unstructured scope | `kit/gamenative/patches/0004-show-steam-cd-key.patch:39–40, 81` | verified at source; expertise high |
| 7 | 0003's header keeps the withdrawn "lmkd closed the game" and "crash" | `banana/patches/0003-*.patch:10, 36, 47` against `chain/05-heat.md:26` | verified at source |

**The top gaps:**

| # | Gap | Severity | Where it should live |
|---|---|---|---|
| 1 | Tile-rendering tests for the flicker: index of the first zero per pass, and an A/B on render resolution (bin count) | high | link 6 (L6.3, O9.3), the patch 0007 log |
| 2 | A debuggable F7 Banana variant for AGI or RenderDoc captures and Vulkan validation, no root needed | high | link 6 and 18, builds |
| 3 | A licence file and source pointer in each hand-over commit now; the stage's provenance checked | high | link 18 (B18.1), the workflow |
| 4 | A power A/B for 0005 and 0015 from the battery's current and charge counter, and a test with the game in the loop | medium | link 18, O lines; `t_android_adapt` |
| 5 | A non-Adreno control run for the NaN mist, and a read of the translator's FMZ lowering | medium | link 6 |
| 6 | Dolphin's CPU-side settings, and per-game shader thread counts in GN7E69.ini | medium | link 19, S lines; `kit/f7kit/nfl.py` |
| 7 | GameNative's present-to-panel path: does a divisor cap reach the panel evenly through X11 or Gamescope? | medium | link 16 or 17 |
| 8 | A rule to check entitlement first, before engineering or a large download | medium | link 1 |

**On the project's own checks.**
- The audits of 3 Dec are unusually good: they check every line at its source and find real faults.
- Their blind spots are systematic. They check text against text. They did not check:
  - code against the plant it controls (0015 with 0005);
  - the repository's public refs against what the text says is on them;
  - mechanisms against the tools that could observe them (GPU captures, validation).
- The exam grades recall of the chain. It cannot find what the chain never says. *(5 Dec: the fresh set ([questions-2.md](../../chain/exam/questions-2.md)), written by new examiners from the reports, asks what the chain was never fixed for.)*
- The most useful next audit would be a "run it in your head" pass: each patch's controller with its plant, each "waits on ref X" against `git ls-remote`, each "Adreno does Y" against a non-Adreno control.
