# Review A: the GPU stack on the Fold 7

This review covers three areas: the Adreno 830 with Qualcomm's own Vulkan driver, Turnip and per-app driver loading, and the Vulkan API as it applies to this phone.

Reviewer's frame: what a Turnip/KGSL maintainer, or a Qualcomm or Samsung GPU performance engineer, would know about this phone and would want written down.

Date of review: 4 Dec 2026. The repository was read only; nothing in it was changed.

## What I read

**In full:**
- chain/11-gpu-and-qualcomm-driver.md;
- chain/12-turnip-and-driver-loading.md;
- chain-inbox/2026-12-04-fold7-runs/ (README, data, logic-and-conclusions, open, readings.tsv).

**In part, by claim:**
- chain-inbox/2026-12-04-fold7-runs/timeline.tsv, re-analysed with my own script;
- the run E log (research/12-fold7-heat-fix/logs/2026-12-04-030731-fold7-oot-run-e-cooler.log: environment, ADPF, pace, pace-cost, longframe and memory-map lines);
- the 1 Dec log;
- research/adreno-830/README.md sections 2–4, 6 and 7;
- research/adreno-830/notes: silicon-architecture.md section 4 and the bandwidth inferences; platform-vendor-features.md, the ADPF section;
- research/memory-maps/ README and 01;
- research/vulkan/: 08 in full, plus 01, 04 and 02 where they matter;
- research/turnip-adreno830/06-test-plan.md;
- expert/mesa/: README, 05 (headings), 07 (sections 4, 7, 9), 09 and 10 (headings), 11 (P2), 12 (the 26.3 list and P1), 14 (headings), 15 (sections 5–9);
- banana/README.md (the Keep cave walls row);
- kit/f7kit/doctor.py, heat.py and bench.py (the GPU reads).

**Only after forming my view:**
- audit/2026-12-03/06-gpu-and-driver.md and 07-turnip.md;
- chain/exam/grading/gpu.md, turnip.md and vulkan.md.

**Labels:**
- [verified at source]: I read the line, code or log myself.
- [expertise, high, medium or low]: from my own knowledge, with my confidence.
- [unverifiable]: neither the repository's evidence nor my knowledge settles it.

## Scores

| Discipline | Overall | Accuracy | Mechanism depth | Breadth | Empirical grounding on the Fold 7 | Quantitative rigor | Judgment and actionability | Currency |
|---|---|---|---|---|---|---|---|---|
| 1. Adreno 830 and Qualcomm's driver (KGSL, clocks, power levels, capabilities, pipeline cache, map pressure) | **72** | 74 | 75 | 78 | 66 | 58 | 72 | 86 |
| 2. Turnip/Mesa and per-app driver loading | **77** | 83 | 85 | 82 | 35 | 60 | 81 | 90 |
| 3. Vulkan on this phone (extensions, versions, present and pacing, DXVK and VKD3D-Proton needs) | **72** | 80 | 72 | 74 | 58 | 55 | 76 | 85 |

**How to read these scores.** This is strong senior-specialist work, and source-level in places. In the Turnip area (D12.59–D12.64) and the KGSL power code (D11.46, D11.49, D11.50) it reaches top-1 % quality.

It falls short of the top band for three reasons:
- **Quantitative modelling is weak.** Linear clock scaling is used with no fixed term and no uncertainty, and there is no per-pass cost model.
- **The phone's data is barely used for mechanism.** The newest logs already contain the answer to why Ocarina is slow in dense views, and neither the chain nor the inbox has drawn it out.
- **Turnip has never run a game on this phone.** One D3D12 probe is the only Turnip run.

---

## The finding that cuts across all three: what the newest logs say a frame costs

I re-read the cost lines of run E (cool start, cooler on), not just the summary columns. Line 12958–12959 of the run E log is the dense village view at 1,200 MHz with every cap at its top, thermal 1, headroom 0.78 [verified at source]:

- **The frame:** 11.2 fps. GPU busy p50 48.5 ms. Recording start to GPU end p50 95.7 ms. Replay recording 88.8 ms, of which 43.4 ms is CPU. Draws: 3,086.
- **Encoder calls (Qualcomm's driver):**
  - passes: 33.81 ms over 1,820 calls (about 18.6 µs a call);
  - part submits: 14.86 ms over 46;
  - push descriptors: 5.30 ms over 3,019;
  - draws: 2.99 ms over 3,072;
  - queries: 4,952 a frame.
- **Encoder thread:** 61.5 ms on a core.
- **The longframe line just after it (frame 36871):** GPU 65.3 ms; "waits: GPU fences 61.3"; "replay waited for the encoder 33.2".
- **Over 300 frames (nvn timing):** frame time p50 80.5 ms against GPU p50 48.5 ms.

**Reading** [inferred from those lines; mechanism expertise, medium]:

1. **Frame time is roughly GPU time plus about 32 ms of encoder time that does not overlap it.** The guest waits on GPU fences each frame, so CPU recording and GPU execution are largely serialised (80.5 ≈ 48.5 + 32). *Corrected 5 Dec 2026 (the exam's GPU grader; the run E log, lines 12969, 12976 and 12985, and run A's, lines 14435–14723):* they overlap, and the frame follows the longer of the two, here the recording: up to frame 36,900 the frame took 80.50 ms (median) against 81.22 ms of recording and 48.51 ms of GPU, and where the recording ran 55–59 ms the frame took 55–57 ms, not the 100 ms or more a sum would give; 80.5 ≈ 48.5 + 32 is a coincidence.
   - So "scale the GPU time to 1,200 MHz and read the fps" (L11.3, C11.6) cannot predict fps here. Even a GPU at infinite speed would leave about 32 ms plus the recording.
   - The inbox's RL5 and RC3 get the conclusion right ("limited by work, not heat"), but for the wrong single reason (GPU plus host CPU, both "about 43–48 ms") and without the serialisation.
2. **The dominant CPU cost is render-pass begin and end calls inside Qualcomm's driver.** That is 33.8 ms of 61.5 ms of encoder time.
   - About 750 of the roughly 900 passes a frame are closed by Keep cave walls' occlusion split. The run E log line 1350 reads "751.6 passes closed by the split a frame" in a dense window.
   - D6.33 estimates this cost from the 2 Dec data. Link 11 has no line for it, and the inbox's RO1 ("Run C: less work a frame") changes Draw distance, Fog and Shadows but does not list Keep cave walls off as an arm. Turning it off is the largest single lever on both the CPU and the GPU side.
3. **GPU cost per draw or pass is roughly constant in cycles.**
   - My regression over the 5-second lines: run A village about 54.7 Mcycles for 3,242 draws (16.9 kcycles a draw); run E village 58.3 Mcycles for 3,083 draws (18.9 kcycles a draw); house about 24 Mcycles for about 1,020 draws.
   - Cycles per draw rise about 12 % from 734 to 1,200 MHz. That points to a clock-independent part of about 5–11 ms (10–20 % of the GPU frame), which is memory latency or fixed-time stalls.
   - Pass calls and draws are collinear (about 0.58 pass calls a draw), so these logs cannot split per-pass from per-draw GPU cost. Only the Keep cave walls A/B can.
4. **The memory bus is not the limit.** From 734 to 1,200 MHz GPU time fell sub-linearly with the core clock while the DDR vote rose faster (D11.6's table). A DDR-bound frame would track the DDR vote.
   - So the silicon note's "frame-buffer traffic is small" holds for the whole frame.
   - Its one-pass bandwidth model still misses the per-pass fixed cost that dominates this game. Each pass boundary most likely costs a cache flush and a pipeline drain (about 20–30 µs at 1,200 MHz) [expertise, medium].

This is the single most decision-relevant mechanism in my area, and it is in the logs today. The chain should hold it as data plus logic in link 11, with D6.33 updated from estimate to measurement.

---

## Discipline 1: the Adreno 830 and Qualcomm's own driver

### Strengths

1. **KGSL's power plumbing is read at source, which top-1 % work does.**
   - D11.50 (chain/11-gpu-and-qualcomm-driver.md:74) gets the floor-request semantics right: minimum or maximum, re-armed per flagged submission for the 80 ms idle timeout. It also states that the effective ceiling is the strictest of max_pwrlevel and both heat caps, and that max_gpuclk shows only the latter.
   - L11.5 (line 86) turns that into a correct reading rule for Banana Native's "GPU MHz a/b".
   - D11.49 (line 73) lists the six thermal maps that drive the GPU's cooling device. D11.10 (line 34) explains why an S25 sat at 222 MHz with every kgsl cooling device at 0 (the PM QoS path).
   - [verified at source for the chain text; the KGSL mechanism agrees with my expertise, high]
2. **The revision analysis is careful and properly hedged.** D11.46 and L11.26 (lines 70 and 107) separate gen8_0_0 from gen8_0_1 (Adreno830v2, 0x44050001). They tie the logged 1,200 and 160 MHz steps to revision 2's node 5 and label the conclusion [inferred]. [verified at source]
3. **The occupancy table matches Mesa's formula.** D11.38 (line 62) gives waves per SP by vec4 registers with reg_size_vec4 96. It also notes that the stock driver reports subgroup size 64. [verified at source; formula: expertise, high]
4. **The driver capability inventory is grounded in the phone's own log, with absences stated as absences.**
   - D11.13 (line 37): build 4316f069ec, E031.47.18.30, 0x80320027, Vulkan 1.3.284, CTS 1.3.8.0.
   - D11.19 and D11.20 (lines 43–44): no placed maps, queue_perf_hint "not on this device", budget 0, and the twelve VK_QCOM extensions.
   - The run E log (line 163) still shows "placed maps no … display timing yes". [verified at source]
5. **The memory-map work is correct in mechanism, and the phone confirms it.**
   - research/memory-maps/01-why-the-maps-fill.md correctly attributes map growth to driver allocations, scudo and the guest block.
   - The run E log shows the count rising 12,374 → 18,257 → 33,268 and then holding at about 33,270 to 33,490 (51 % of 65,530) from about frame 15,000 to 41,161 (run E log lines 449, 521 and 13910–14396). The tail is dominated by `[anon:nxnative guest]` pieces of 64 KiB or less and 1,676 4-KiB `/dmabuf:system` maps (lines 3826–3832).
   - That plateau is the expected effect of the hostmem arena (#776). [verified at source]

### Errors and overstatements

1. **C11.6 is falsified, and the inbox calls its basis "confirmed".**
   - C11.6 (line 118) reads "Scaled to 1,200 MHz, build 4's session fits 30 fps in light views and 20 in dense ones." L11.3 (line 84) predicts 13–17 ms (light) and 38–45 ms (dense) at 1,200 MHz.
   - **Run E:** dense village 48.5 ms of GPU at 1,200 MHz, at 11.2–12 fps (run E log line 12958); house about 24 Mcycles, which is about 20 ms at 1,200 (my reduction of timeline.tsv).
   - **The inbox's change table** (chain-inbox/2026-12-04-fold7-runs/logic-and-conclusions.md:42) says "L11.3 Confirmed: … 38–45 ms predicted, 48.5 ms measured". That is not a confirmation: 48.5 is outside the band, and the light-view figure is outside its band too.
   - **What is confirmed** is narrower: GPU time follows the core clock to within about 4–12 % in cycles (RL5: 76 ms at 734 → 46.5 predicted against 48.5 measured).
   - **What fails** is the fps conclusion. Dense views cannot reach 20 fps on GPU time alone, and the serialised encoder adds about 32 ms (see the cross-cutting finding).
   - Severity: high, as it is the basis of "20 outdoors" in STATE's honest targets. [verified at source]
2. **RL1 and RL2 (headroom sets the caps) contradict the same run's data.**
   - RL1 (logic-and-conclusions.md:9) says the cuts begin at about 0.77 headroom and the GPU cap falls to 900–967 by 0.80. RL2 and the proposed C5.13 rewording say the 2.0 GHz CPU pair is "the warm-skin step".
   - **In run E's village** at thermal status 2 and headroom 0.89–0.94 (timeline.tsv, 03:26:09–03:28:26), the GPU cap reads 1,200 and the CPU caps 3,532 / 4,473 on most lines. Fps is 11.4–12.4.
   - **In the house** at status 0 and headroom 0.76–0.79 (03:15–03:24), the GPU cap is 832–967 and the CPU caps are 2,227–2,745 / 2,246–3,072. Fps is 28–30 against a 30 target, and GPU time is 25–27 ms.
   - **In the first village lines** (03:25:09–03:25:49, fps 18–20 against a 20 target), the caps are 1,050–1,100 MHz and 2,745 / 2,649–3,072. They lift to the top as fps falls to about 12.
   - So the caps are not monotone in headroom. They tighten when the app meets its frame target and release when it misses. That is the signature of a performance-target governor, not a temperature table.
   - The log shows the app reports to ADPF with GPU time (run E log line 172: "report with GPU time yes"; the session target is 50 ms at a 20 cap, 33.3 at 30). Samsung's power HAL or GOS steering both caps from the reported CPU and GPU durations is the likely mechanism [expertise, medium].
   - The data lines are right; the logic, and the proposed C5.13 rewording, should not be folded in as written.
   - Severity: high, because the start check (RC4) would gate on a variable that does not drive the caps. [verified at source for the data; mechanism expertise, medium]
3. **C11.5 overstates what adb cannot read.** It says "for now the GPU clock comes only from apps' own logs; for a GameNative run the kit has none" (line 117).
   - The 3 Dec doctor run read max_pwrlevel and thermal_pwrlevel over adb (RD4). thermal_pwrlevel is the KGSL heat path's cap as a step index, so one cap is readable from the shell.
   - The inbox's "C11.5 Correct" row catches that. Neither says the next step: poll both levels at 1 Hz during runs to tell the KGSL thermal path from the PM QoS path (D11.10).
   - kit/f7kit/doctor.py:48 reads three nodes once. heat.py:38 still reads only gpuclk and max_gpuclk, and bench.py:59 only gpuclk and busy; the clock files are refused on this firmware.
   - B11.1 (chain/11-gpu-and-qualcomm-driver.md:141) already proposes the pwrlevel reads but is parked as "idea: waits on O11.2". RD4 has unblocked it for the two level files.
   - [verified at source]
4. **"Thermal status lags the cuts; headroom says more" (RL1) is an overreach.** Headroom is a forecast of time to SEVERE on the skin sensor, not an input to the clock policy shown above.
   - It is a fine pass/void gate for "did the run start cool". It is not a predictor of caps.
   - [expertise, medium; data verified]
5. **The 2 Dec "dense" band (38–45 ms) is presented as if scene-matched to run E's village.** The draw counts of the two sources are not given side by side in L11.3, so the 4–25 % miss cannot be split into scene difference and scaling error. RL5 does the right comparison (run A against run E, same spot). Its pass and draw counts should go into the line. [verified at source; minor]

### Gaps (severity, and where each belongs)

1. **Critical: no frame-cost model of Qualcomm's driver for this game. Home: link 11 (new D and L lines), link 6 (D6.33), link 7.** Write down:
   - the per-call CPU cost of render-pass begin and end in 512.800.39: about 18.6 µs a call over 1,820 calls, plus 46 part submits at about 0.32 ms each (verified from the run E log);
   - the guest's per-frame GPU fence wait (61 ms), which serialises CPU and GPU;
   - the cycles per draw and their small clock-independent part.

   Then predict Keep cave walls off. From D6.33's 75–90 % fewer passes, the encoder's 33.8 ms falls by about 25–30 ms. Because of the serialisation, that removes most of the 32 ms of exposed CPU. The forecast is about 18–20 fps in the village before any GPU saving, which is a falsifiable number for run C [inferred].
2. **High: the cap policy is unidentified. Home: link 5 and link 11, the open items, and the kit.**
   - Poll thermal_pwrlevel, max_pwrlevel, min_pwrlevel and /sys/class/kgsl/kgsl-3d0/devfreq/{min_freq,max_freq,cur_freq} at 1 Hz during runs, next to Banana Native's lines.
   - Run one session with the ADPF session off, or with the reported target raised, at the same spot. If the caps stop moving with fps, the governor is identified.
   - `adb shell dumpsys performance_hint` already runs in doctor.py; run it during play as well.
3. **High: no non-root GPU clock source for GameNative runs, though the project owns the means. Home: link 16 (GameNative F7 patches), link 11 B lines.**
   - Banana Native's app process reads gpuclk and max_gpuclk (D5.19), so the app's SELinux domain may read them where the shell may not.
   - The GameNative F7 patch set (patch 0001 already reads thermal headroom) could log "GPU MHz a/b" and busy every 5 s in the same format. Then heatlog.py works unchanged for GTA V.
   - A second route is `run-as` on a debuggable F7 build [expertise, medium: runas_app's sysfs policy may differ from untrusted_app's].
   - The chain lists only Perfetto as the untried route (C11.5).
4. **Medium: other non-root observability is not enumerated. Home: research/adreno-830 section 6, O11.3.**
   - Samsung's own `/sys/kernel/gpu/` nodes (gpu_clock, gpu_busy, gpu_max_clock, gpu_min_clock) are often world-readable on Galaxy Snapdragon phones [expertise, medium].
   - Perfetto's `power/gpu_frequency` and `gpu_work_period` ftrace events; the second needs no root on Android 14 and later [expertise, medium].
   - Android GPU Inspector's system profiling on production Adreno drivers [expertise, low for the 830].
   - Snapdragon Profiler's real-time metrics on a retail phone [expertise, low to medium].
   - Each is a one-line test; record "readable", "refused" or "absent".
5. **Medium: no per-pass GPU timing in Banana Native's logs. Home: link 18 (a B line), link 6.**
   - A few vkCmdWriteTimestamp pairs around the split passes, for 1 frame in 64, would split per-pass from per-draw GPU cost. The collinear logs cannot.
   - The same probe answers whether FlexRender runs the split passes in GMEM or direct. VK_QCOM_tile_properties, which D11.20 lists, gives the bin size per pass.
   - At 960×540 a pass at 24 bytes a pixel fits in one bin of 12 MiB. If the split passes reloaded and stored depth and colour through GMEM, 900 boundaries would need several GB a frame, which the 48.5 ms rules out. So they almost surely run direct, or with load and store elided [inferred].
6. **Medium: no hypothesis for the occlusion drop-outs. Home: link 6, as a [lead].**
   - On binning GPUs, a visibility pass can mark a draw invisible in a bin, so its occlusion query counts 0 in that bin. If a driver lets draws with an active query be culled by bin visibility, objects whose visibility comes from those counts blink out.
   - Run E counts 459.5 of 1,045 reports a frame as 0 (log line 1456). Ending the pass after a counted report would hide the fault if the driver then resolves the query per pass.
   - This is a testable lead (do the drop-outs follow bins or tiles on screen?), not a claim [expertise, low].
7. **Low: the inbox omits the map-count plateau.** About 33,270–33,490 (51 %) over the second half of a 33-minute session is the first on-phone confirmation that #776 holds the count. Home: chain-inbox data and the memory-maps README.
8. **Low: no line says that pipelineCacheUUID is per driver build.** Every Qualcomm build change empties both Banana Native's cache and Qualcomm's own on-disk shader cache, so the first session after any GPU driver change is a warm-up. The chain says this for Banana Native's cache only (D3.21). Home: link 11 [expertise, high].

---

## Discipline 2: Turnip/Mesa and per-app driver loading

### Strengths

1. **The custom-driver dissection is maintainer-grade.**
   - D12.59 to D12.64 (chain/12-turnip-and-driver-loading.md:79–84) do the following:
     - identify V30 as mesa-tu8 gen8 at d185f62a24 (Mesa main of 25 Apr plus 15 fork commits);
     - show from source that V30 bins concurrently even under GameNative's forced nolrz, because the "LRZ fast clear disabled" gate needs an LRZ view;
     - identify GameNative's V38 as the plain zip by byte size;
     - decompose V38's recipe: the zero-timeout poll, forced nocb, 64 KiB of compute shared memory, 128-wide waves, and per-sample interpolation off on every GPU through an always-true A830 test.
   - L12.4 and S12.5 draw the right consequence: V38 is "five changes at once", so a pass makes a driver eligible, not better.
   - [verified at source for the chain text; consistent with expert/mesa/07 sections 7 and 9, read side by side]
2. **Wave size is handled correctly.** D12.22 (line 42) and S12.1 flag 128-wide waves as a subgroup correctness risk: 0 of 660 passing at 128 lanes against 629 of 660 at 64.
   - O12.1 adds a V30 arm with FD_DEV_FEATURES=supports_double_threadsize=0, which is the right knob.
   - On A8xx, a "128-wide" wave is dispatched as two 64-wide halves, so wave intrinsics across the halves break [expertise, medium].
3. **Concurrent binning is dated and gated correctly.** expert/mesa/07 section 7 records the landing on 28 Oct 2025, on by default, and the default-off of 14 May 2026. That fits D12.19's "lacks the switch that keeps concurrent binning off" for a 25 Apr base. The cbDisableReason list matches the chain's reading. [verified at source in both]
4. **prefer_sysmem for DXVK and vkd3d is placed and dated.** The drirc engine match landed 6 Apr 2026 (expert/mesa/07 section 4), so V30 has it. The chain uses it to rate concurrent binning's cost as "most likely cheap" (L12.4). [verified at source]
5. **Driver loading is honest about Android 17.** The liblinkernsbypass/BTI mechanism, Google's "not reproducible on public builds" and the base-build dependence are folded in after the exam (turnip.md Q2). S12.12 and C12.9 keep the firmware rule tied to them. [verified at source]
6. **The A/B design avoids GameNative's hidden settings.** L12.10 (line 110) notices that GameNative appends nolrz only to names containing "gen8". So only AIO or R3 can test LRZ, and arm B must set nolrz by hand. Few people would catch that. [verified at source]

### Errors and inconsistencies

1. **The date of noconform's removal is wrong in the expert pack's entry points.**
   - expert/mesa/README.md:38 says "the container's noconform was removed in April 2026". expert/mesa/11-debugging-and-testing.md:266 says it "has been dead since 82b868960e0".
   - expert/mesa/12-bleeding-edge-2026.md:66 places 82b868960e0 in 26.3. Its own pitfall P1 (line 202) says f5bf54ac837 "was written in April 2026 and landed on 23 Sep (26.3)".
   - The chain's L12.14 (line 114: "Mesa 26.3 removed it") is right. Since V30 is Mesa main of 25 Apr, V30 still parses noconform; the README's April date would imply otherwise.
   - It does not change a decision (unknown flags are ignored), but the README is the pack's index. [verified at source]
2. **expert/mesa/15-turnip-on-android.md:269 is stale against the chain.** It says "Something between Turnip and DXGI changed the name and id … it does not prove which driver ran". D12.72 (line 92) has since explained the name: V30's "()" holds a version string its build script leaves empty, which is Turnip Gen8's own naming. D12.56 adds four independent Turnip markers.
   - The device id 0x0001 stays unexplained (D11.47 says so honestly).
   - Section 9 of expert 15 should cite D12.72 and D12.56.
   - [verified at source]
3. **D12.19 (line 39) states a cause without its effect.** "Sends the kernel a 0 ms wait" is half the fact. D15.20 and audit 07 say what it does: KGSL treats it as an unbounded wait, so a poll becomes a blocking wait.
   - Link 12 is where readers choose drivers, so the effect belongs there. The size of the effect also belongs there: the profile behind D15.20 gained about 0.8–1.9 ms a frame, about 2–6 % of a 33 ms frame, on an Adreno 750 with VKD3D-Proton.
   - [verified at source]
4. **Arms B, B2 and C of O12.2 and test plan section 2 type `noconform`.** On AIO and R3 (Mesa 27-dev) it is a dead flag. That is harmless, but the plan reads as if it matched GameNative's setting, which no longer exists in those builds. Say so, or drop it. [verified at source; minor]
5. **The decision rule in research/turnip-adreno830/06-test-plan.md:65 has a 25 % false-positive rate.** "B beats A on the late-frame verdict in both pairs" with no variance estimate fires in a quarter of cases when the drivers are equal.
   - Each arm needs a warm-up run plus a counted run from a cool start (line 47), so the "one day" plan means about eight cool starts of 21 minutes or more. Cool-down time is unmeasured (STATE open item 8), so the schedule is most likely infeasible.
   - Better: run alternating arms over 2–3 days with per-minute late-frame counts. Decide on a paired difference of medians with a sign test, or a bootstrap over the per-minute counts. Pre-register the minimum effect worth a switch (for example 1 late frame a minute, or 5 % of the GPU p50).
   - [verified at source; statistics expertise, high]

### Gaps

1. **Critical: empirical grounding.** No game has run on Turnip on this phone. The one Turnip run, the D3D12 probe, names no driver in its own file (D17.10), so D12.56 has to infer Turnip from four numbers.
   - Nothing here is the knowledge base's fault: GTA V is blocked by the account. But the score is capped by it.
   - The cheapest grounding available now is a Turnip run in Banana Native on the S12.4 R3 (O12.7's Turnip arm). It gives a KGSL-wait, LRZ and binning data point on this exact kernel without GTA V.
   - Home: O12.7, raised in priority.
2. **High: no tile-count arithmetic for the games' actual resolutions. Home: link 12 (an L line under L12.4) and research/turnip-adreno830.**
   - Turnip has about 10,032 KiB for tiles. At 1280×720 that is about 11.1 bytes a pixel per tile. Binning is "useful" only above 2 tiles (expert/mesa/07 section 7).
   - A pass at 22 bytes a pixel or less (RGBA8 plus D24S8 is 8; a 4-target G-buffer plus D32S8 is about 21–24) needs at most 2 tiles. It therefore never bins, so concurrent binning, V30's main risk, cannot engage.
   - Only the fattest G-buffer passes reach 3 tiles, and DXVK's and VKD3D-Proton's prefer_sysmem sends most passes to sysmem anyway.
   - This turns "most likely cheap" (L12.4) into a number. It also predicts the cost grows at 1080p (about 4.9 bytes a pixel a tile), which matters before anyone raises the resolution.
   - [inferred from expert/mesa/07's rules; arithmetic mine]
3. **High: no energy model of sysmem against GMEM. Home: link 12 S12.8 and link 5.** S12.8 says sysmem "moves more data, so more power and heat [inferred]".
   - LPDDR5X access costs roughly 4–8 pJ a bit at the interface plus controller, against well under 1 pJ a bit in on-chip SRAM [expertise, medium].
   - A 720p G-buffer frame in sysmem moves about 40–80 MB of attachment traffic, about 1.2–2.4 GB/s at 30 fps. That is about 50–150 mW extra.
   - That is small against a 5–8 W sustained budget, so the sysmem heat cost is real but second-order for GTA V at 720p. Writing it down stops TU_DEBUG=sysmem being treated as a heat risk it mostly is not.
4. **Medium: the KGSL timeline and sync model is not stated in one place.** Mesa's KGSL backend emulates timeline semaphores, and its deferred submit mode means that DXVK's and VKD3D-Proton's wait-before-signal patterns are handled on the CPU.
   - Draft !39751 (L14.21) and the 21 Nov repair (D12.66) are cited, but no line explains why VKD3D-Proton suffers more than DXVK: per-submit timelines, as D15.20 hints.
   - Home: link 12 or 15 [expertise, medium].
5. **Medium: no check that GameNative passes FD_DEV_FEATURES through.** O12.1's 64-wide arm depends on the variable reaching Turnip inside the wrapper and the X/Gamescope environment.
   - The probe can confirm it: VkPhysicalDeviceSubgroupSizeControlProperties maxSubgroupSize should fall to 64. It belongs in the probe's printout next to the adapter name (expert 15's lead about VkPhysicalDeviceDriverProperties).
   - Home: O12.1 [expertise, medium].
6. **Low: no assessment of Mesa's own Android logcat route.** The test plan (06, line 58) flags `adb logcat -s MESA` as unchecked. Test it with TU_DEBUG=startup in the first Turnip run, which prints the parsed flag mask and so also proves that noconform, nolrz and the 64-wide override took effect (expert/mesa/11 P2).

---

## Discipline 3: Vulkan as it applies to this phone

### Strengths

1. **"Vulkan 1.3.284 with most of 1.4" is handled correctly.** research/vulkan/08-android-and-adreno.md and L11.9 (line 90) treat the apiVersion and the feature structs separately. They note that DXVK's gate is Vulkan 1.3 plus 53 feature rows, not 1.4 (D14.1, D14.2). They also note that games see 1.3.284 even on Turnip in GameNative's Bionic container (D17.16).
   - That is the right model: Vulkan 1.4 promotions are reached through extension feature bits on a 1.3 instance, and both translators query features, not the version.
   - [verified at source; expertise, high]
2. **Android's loader is treated as a source of extensions apart from the driver.**
   - Section 7 of the Adreno report and C11.9 attribute One UI 9's six new presentation extensions to Android 17's loader. They prove it with one Qualcomm build on Android 16 against Android 17 phones.
   - They tie present_timing to the loader, given calibrated timestamps (L11.13, line 94).
   - This is the subtle point most people miss. [verified at source]
3. **The present path in GameNative is not confused with Android's.** L17.4 and D14.27 recognise that under Gamescope the container's Present Modes never reaches the game, and that with VSync off DXVK never uses present wait. [verified at source]
4. **The VKD3D-Proton feature-level logic is right.** Without sparse residency aliased (D15.8), VKD3D-Proton offers no tiled resources, so the stock driver tops out below 12_0. C15.3's "12_0, never 12_1 or 12_2" (no ROVs, no ray tracing on Turnip) is the right setting. [expertise, high]

### Errors and overstatements

1. **C11.9 (line 121) implies Banana Native presents on a 33.3 ms grid on a fast panel. The phone shows the panel itself at 30 Hz.**
   - The run E log reads "window 30 fps, panel 30.01 Hz" at the title (line 528 and following), and D18.27 saw the same drop on 1 Dec.
   - On a 30 Hz panel a late frame costs a full 33.3 ms refresh (a 66.7 ms frame). At 60 Hz it costs 16.7 ms, and at 120 Hz 8.3 ms.
   - The floor test counts late frames per minute without recording the panel rate, so the same game delay scores differently by panel mode. The 30 Hz panel also saves display and composition power, a real trade.
   - The chain records the panel movement but not this consequence (searched in links 7, 11 and 18).
   - [verified at source for the log; arithmetic expertise, high]
2. **"No setting is known to lift the limit" and "present timing alone is no reason to update" are both right. But "Android 16 has only display timing" (L11.13) skips three things:**
   - VK_KHR_present_wait and VK_KHR_present_id in the driver (L11.9 says they are not in the log, which is the right wording);
   - Swappy's Choreographer route;
   - ADPF's own frame-period target, which run E shows the app already uses.

   Pacing on Android 16 is not one extension. It is display timing for the target time, Choreographer for vsync phase, and ADPF for clocks. The last one demonstrably moves the caps (discipline 1, error 2).

   [verified at source for the log; expertise, medium]

### Gaps

1. **High: the system driver's full capability dump has not been captured, though it costs one command.** `adb shell cmd gpu vkjson` prints the system driver's full Vulkan JSON without root [expertise, high]. That covers features, limits, extensions, formats, memory heaps and the device ID, which would settle D11.47's 0x0001 question for the system driver. It also covers subgroup size control ranges.
   - O11.1 plans it. Until it runs, D11.24 and L11.9's feature lists for 512.800.39 come partly from other phones' One UI 9 profiles (STATE's "One UI 9's list read, not yet 512.800.39's").
   - Home: O11.1, raised above anything that needs a cool start, as it needs none.
2. **Medium: there is no second frame source on the compositor side.** Perfetto's `android.surfaceflinger.frametimeline` data source (no root, Android 12 and later) and `dumpsys SurfaceFlinger --latency <layer>` give present and display times from SurfaceFlinger. They work for Banana Native, Gamescope-on-Android in GameNative, and Dolphin alike.
   - That is exactly item 8 of open item 5 ("a second frame source"), and it would validate the floor test's late-frame counts against the panel's real refresh.
   - Home: research/fps/07 and link 7 [expertise, high].
3. **Medium: VK_EXT_memory_budget is absent on 512.800.39, and the consequence is unstated.** D11.19 records the absence. No line says what DXVK's and VKD3D-Proton's DXGI QueryVideoMemoryInfo then report for a Legacy run on System, or what Banana Native's allocator uses instead.
   - On this phone the probe's 4,805 MB budget came from Turnip (D14.15).
   - Home: link 14 or 15 [expertise, medium].
4. **Low: no line on how Gamescope's output reaches Android.** Is it a SurfaceView buffer queue? At what composition cost and latency? This bears on the pacing model for GTA V more than any Vulkan present mode does. Home: link 17 [unverifiable from what I read].

---

## The checks the brief asked for, one by one

| Check | Verdict |
|---|---|
| 128- against 64-wide waves | Correct and well-sourced (D12.22, D11.38, O12.1's 64-wide arm). The missing step: confirm the override reaches Turnip (maxSubgroupSize in the probe's output). |
| Concurrent binning | Correct and dated (on in V30's 25 Apr base, off upstream since 14 May 2026; survives nolrz, D12.59). L12.4's "most likely cheap" is right, and at 720p it can be made exact with the tile-count arithmetic above: the pass must exceed 2 tiles before binning runs at all. |
| nolrz | Correct: forced only for "gen8" names (L12.10). In sysmem, LRZ helps much less (D11.37), so the B2 arm is expected to show little, which the exam's Q1 also says. |
| The LRZ fast-clear fix of 4 Nov | Correctly placed: absent in V30, V38, T30 and Rutabaga, so only AIO of 24 Nov or later and R3 test LRZ with the fix. Irrelevant under nolrz. |
| The KGSL zero-timeout fix | Correctly placed in 26.3.0 and V38, not V30 (D15.20). Its effect is missing from D12.19, and its size (about 2–6 % of a 33 ms frame, measured on an Adreno 750) belongs in link 12. |
| GPU time scales with the clock (L11.3) | Roughly confirmed for cycles (to about 4–12 %), with a clock-independent part of about 5–11 ms. Not confirmed for its numbers, and falsified for its fps conclusion (C11.6), because CPU and GPU are serialised. The memory clock is not the limit. |
| "adb cannot read the GPU clock" | True for gpuclk only. thermal_pwrlevel and max_pwrlevel are readable (RD4) and should be polled. The app domain reads gpuclk, so GameNative F7 can log it. Samsung's /sys/kernel/gpu and Perfetto are untried. |
| Memory-map counts | Mechanism right. On-phone data shows a plateau at about 33,300 to 33,500 (51 %) with #776. Not yet in the inbox or chain. |
| "1.3.284 with most 1.4 features" | Handled correctly. |
| Tile-rendering cost tied to the games | The weakest link. For GTA V the sysmem default is known but not quantified (tile counts, energy). For Ocarina on Qualcomm's driver the cost is per pass, not per pixel, and it is the biggest single lever (about 900 passes a frame from the occlusion split). Link 11 lacks it. |

---

## What the audit and the exam missed or rated too generously

1. **The audit's GPU discipline (06) took L11.3 and C11.6 at face value as "provisional".** That was fair on 3 Dec. The inbox then marks L11.3 "Confirmed" with a measured value outside its own predicted band.
   - The fold-in step needs a rule: a prediction is confirmed only if the measurement falls inside the predicted interval.
   - C11.6 should be marked withdrawn, not refined.
2. **The audit's Turnip discipline (07) noticed that the zero-timeout wait waits forever but did not require it in D12.19.** Link 12, not link 15, is where the driver choice is made. It also did not size the effect.
3. **Neither the audit nor the exam tested whether the inbox's new logic follows from its data.** RL1 and RL2 (headroom sets the caps) are contradicted by rows in the same timeline.tsv: status 2 at headroom 0.89–0.94 with every cap at its top, against status 0 at headroom 0.76–0.79 with the GPU cap at 832–967.
   - The proposed C5.13 rewording and RC4 (gate on headroom) would carry that error into STATE.
   - Fold-ins of logic from the inbox need the same check the audit applied to the links.
4. **Exam gpu.md Q1, must-have 5 (chain/exam/grading/gpu.md:19), is stale against the chain.** It says the LRZ A/B "must use T30 or Rutabaga-26.10.10". L12.10 now says those most likely lack the 4 Nov LRZ fix and points the A/B at AIO or R3. The reference answer should follow L12.10, or a correct answer will be marked down. *(5 Dec: marked in the last section of [gpu.md](../../chain/exam/grading/gpu.md), and of [dxvk.md](../../chain/exam/grading/dxvk.md), whose Q2 names the same test.)*
5. **Exam gpu.md Q2, must-have 4 (line 44), is now contradicted by data.** "Linear scaling may overstate the full-clock time" is the reverse of what run A against run E shows: linear scaling understated it by about 4 % (46.5 against 48.5), as a clock-independent part predicts. The reference should change, with RL5 as its source. *(5 Dec: marked in the last section of [gpu.md](../../chain/exam/grading/gpu.md), and of [heat.md](../../chain/exam/grading/heat.md) for its Q1 point 5.)*
6. **The exam asks nothing about the CPU side of Qualcomm's driver.** No question covers per-call cost, part submits or the fence wait, so its "16 correct, 35 partly, none wrong" cannot detect the knowledge base's largest gap in my area. Add a question: "Why does the village run at 11–12 fps at 1,200 MHz on a cool phone, and what removes the most time?" *(5 Dec: the fresh set's Q5 for this discipline asks it ([questions-2.md](../../chain/exam/questions-2.md), section 2).)*
7. **The audit did not catch the noconform dating error in expert/mesa/README.md:38,** nor expert 15 section 9 being stale against D12.72. The expert pack is outside the chain's checks (test_chain.py checks IDs and links, not facts), so its index can drift without anything failing.

---

## The order I would fix things in

1. **Link 11 and link 6:** add the frame-cost lines from the run E log (pass calls, part submits, the fence wait, serialisation, cycles per draw). Withdraw C11.6. Restate L11.3 as "cycles roughly constant (4–12 %), with a 5–11 ms clock-independent part".
2. **Inbox:** do not fold RL1, RL2, RC4 or the C5.13 rewording as written. Add the target-governor reading and its test (cap polling plus one ADPF-off session).
3. **Run C (RO1):** add Keep cave walls off as an arm at the same spot. Predict about 18–20 fps from the encoder arithmetic, so the result can surprise.
4. **Kit:** promote B11.1: poll thermal_pwrlevel, max_pwrlevel, min_pwrlevel and devfreq min, max and cur at 1 Hz in heat and bench. Add a 5-second "GPU MHz a/b" line to the GameNative F7 patch set.
5. **O11.1:** run `adb shell cmd gpu vkjson` now; it needs no cool start.
6. **Link 12:** add the effect and size of the KGSL zero wait to D12.19, and add the tile-count arithmetic at 720p and 1080p. Replace the test plan's two-pair rule with a paired per-minute test over two or three days.
7. **Expert pack:** fix the noconform date in README:38 and 11:266, and section 9 of expert 15.
8. **Exam:** fix gpu.md Q1 must-have 5 and Q2 must-have 4, and add the CPU-side question. *(5 Dec: done, as items 4 to 6 say.)*
