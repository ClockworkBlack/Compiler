# Audit 06: The Adreno 830 and Qualcomm's driver (link 11)

**Result.** I checked all 52 data lines, 38 logic and conclusion lines, 6 settings, 6 builds and 13 open items of `chain/11-gpu-and-qualcomm-driver.md`. Data: 46 match, 6 drift slightly, none mismatch, none unsupported, none uncheckable offline; 11 logic or conclusion lines have a problem. Ratings out of 5: depth 4, accuracy 4, extensiveness 4, thoroughness 4. The most important finding: C11.5 treats as settled that the GPU clock "comes only from apps' own logs", but that rests on one refused file (`gpuclk`); four other clock files and Perfetto's GPU frequency track, which Qualcomm's kernel driver emits and Android lets the shell record, have no recorded result, so GTA V runs may yet get a GPU clock.

How I checked: every section each line cites; the phone's 1 Dec log line by line; the kit's code (`doctor.py`, `bench.py`, `heat.py`, `heatlog.py`, `cli.py`); the 2 Dec record in `kit/manifests/oot-switch2.json`; and the four files named for coverage (the horizon note's summary and claims, the power note in full, the Qualcomm and tile rows of Vulkan 02, the Vulkan README in full). The Vulkan README is in link 11's "Read in full" line (line 7) but no line cites it; the other three are linked nowhere in the chain. I re-opened no web page: where a line rests on a page read after mid-2026, I checked it against the repository only.

## Findings, most important first

### 1. C11.5 and L11.6: "only from apps' own logs" rests on one refused file (high)

- **Where:** C11.5 and L11.6. Also the "How it works" last bullet, the "Can the adb shell read the GPU clock?" row (marked resolved), O11.3's expectation and B11.1's status.
- **Problem:** `f7 doctor` tried one clock file, `gpuclk`, and was refused. From that the link concludes the kit can have no GPU clock for a GameNative run, and marks it "Holds". Five other routes have no recorded result on this phone: `max_gpuclk`, `clock_mhz`, devfreq `cur_freq`, Samsung's own `/sys/kernel/gpu/gpu_clock`, and a Perfetto trace of `power/gpu_frequency`. The trace does not read the refused files at all: the kernel driver fires a standard event at each clock change, and Android's rules let the shell record it.
- **Evidence:**
  - `kit/f7kit/doctor.py` lines 46–47: the probe is only `cat …/gpuclk; cat …/max_pwrlevel; cat …/thermal_pwrlevel`.
  - `research/adreno-830/notes/performance-power-observability.md` line 250: "#define KGSL_TRACE_GPU_FREQ(freq, gpu_id) do { trace_gpu_frequency(freq, gpu_id); …".
  - The same note, line 264: "genfscon tracefs /events/power/gpu_frequency/ u:object_r:debugfs_tracing:s0".
  - `research/adreno-830/notes/verification/performance-power-observability.verify.md` line 63: "allow shell debugfs_tracing:file rw_file_perms;"; line 120: "The standard events in the note's config are labelled `debugfs_tracing` and are usable: `power/gpu_frequency`…".
  - `research/adreno-830/README.md` line 589: the report's own 60-second trace already lists `power/gpu_frequency`. Line 518: "a One UI 8 tablet's shell reads `max_gpuclk` **[report]**".
- **Fix:**
  - C11.5 and L11.6 should read: "On F966U1UES5AYJ3 the shell cannot read `gpuclk` [F7]; `max_gpuclk`, `clock_mhz`, devfreq `cur_freq`, `/sys/kernel/gpu/gpu_clock` and Perfetto's `power/gpu_frequency` are untested (O11.2, O11.3)."
  - Set C11.5's status to Provisional.
  - O11.3 should expect "a GPU frequency track unless Samsung relabels the event [inferred]; no counters".
  - B11.1 should wait on O11.2 or O11.3.
  - Add a build line for the report's own `f7 trace` idea (README line 623), traces never committed.

### 2. C11.6 and L11.3: "20 in dense views" cannot be rebuilt from its data and fails link 7's own test (medium)

- **Where:** L11.3 and C11.6. C7.1 and STATE's Ocarina row repeat it.
- **Problem:** two separate gaps.
  - **The range cannot be rebuilt.** D11.5 gives dense views 86–118 ms of GPU time at 443–607 MHz, but not which time went with which clock. Scaled to 1,200 MHz, its own bounds give 32–60 ms, which is 17–31 fps [inferred]. L11.3's 38–45 ms needs a pairing that neither D11.5 nor the manifest records.
  - **Even the chain's own figure fails link 7's test.** Dense views would run 22–26 fps uncapped, and only at the top clock. Link 7's break-even says a 20 cap needs about 38 fps uncapped on a cool phone (L7.2, from reviewers' Fold 7 stress runs). Light views pass the same test: 13–17 ms is 59–77 fps against about 58 needed for a 30 cap.
  - C11.10 says to plan for the sustained GPU, about half of peak, yet C11.6 says "fits … 20 in dense ones" without that caveat.
- **Evidence:**
  - `kit/manifests/oot-switch2.json`, result 2026-12-02: "dense views (2,900-3,160 draws) 8-11 fps at 86-118 ms of GPU at 443-607 MHz. Scaled by clock to 1200 MHz that is about … 38-45 ms (dense)".
  - `chain/07-thirty-fps-floor.md` line 60 (L7.2): "a 30 cap needs about 58 fps uncapped … and a 20 cap about 38".
- **Fix:**
  - In D11.5, record each dense view's clock, or widen L11.3 to 32–60 ms.
  - C11.6 should read: "At the top clock, light views clear L7.2's break-even for 30; dense views reach about 20 only at the top clock, below L7.2's break-even, so 20 outdoors needs the cooler (C7.1, O9.8)."

### 3. D11.17: "no public profile" goes further than the search did (medium)

- **Where:** D11.17. It feeds L11.15 ("no public record"), C11.1, O11.7 and "How it works" bullet 3.
- **Problem:** only FauxVkDB was searched. The other large public database, vulkan.gpuinfo.org, was never read, and it does hold Qualcomm stock-driver reports of Adreno 830 phones. Whether build 4316f069ec is public is therefore unknown, not "no". This matters for O11.7, which asks the owner to decide on publishing a profile that may already exist.
- **Evidence:**
  - `research/adreno-830/notes/stock-driver.md` line 677: "robots.txt disallows all crawling … so they were not read".
  - `research/05-day-one-system-for-new-recompilations.md` line 365: "Qualcomm driver 512.800.34 on Adreno 830 (gpuinfo report 40499)"; line 369: "'Adreno (TM) 830 1.4.295' (Qualcomm)".
- **Fix:**
  - D11.17 should read: "No FauxVkDB profile of 4316f069ec; vulkan.gpuinfo.org unread".
  - L11.15 should say "no profile found".
  - O11.7: search vulkan.gpuinfo.org for 4316f069ec from a browser first.
  - Name the nearest public stand-ins. 0fd63a2c96 has the same compiler (`research/adreno-830/notes/verification/stock-driver.verify.md` line 38). e4a2ccdb56 is an Android 16 build with 164 extensions.

### 4. The kit is less ready for O11.1–O11.4 and B11.3 than the link implies (medium)

- **Problem:** four gaps, and one answer that is already in hand.
  - **What doctor does not read.** It reads neither `ro.gfx.driver.0` nor `ro.gfx.driver.1`. It does not run `cmd gpu vkjson`. It reads no clock file but `gpuclk`, and it runs `cmd game list-modes` for only one of O11.4's five packages.
  - **Missing and refused look the same.** Doctor's readability test treats a missing file like a refused one, and it looks for "denied" only on the first line.
  - **A driver change goes unseen.** `heatlog.py` keeps only the GPU's name from Banana Native's `[readiness]` line, not the driver's build, date or compiler. A driver changed by a firmware update would pass unnoticed between sessions, though it empties Banana Native's pipeline cache (D5.17).
  - **Already in hand.** Doctor saved the whole `pm list packages` output of 2 Dec in its raw folder on the Chromebook. That file already answers O11.1's `pm list packages | grep -i driver` step and the first question of STATE item 10.
- **Evidence:**
  - `kit/f7kit/doctor.py`:
    - lines 29–31: the property list, without `ro.gfx.driver`;
    - line 48: `("packages", "pm list packages")`, saved raw by `run()`;
    - line 50: `cmd game list-modes app.gamenative`;
    - line 191: `… and "denied" not in gs.splitlines()[0]`.
  - `kit/f7kit/heatlog.py` lines 207–210: from `[readiness]` only `facts["gpu"]` is kept.
  - A grep of `kit/` finds no `vkjson`, `perfetto` or `gpu_frequency`.
- **Fix:**
  - Read the stored raw packages file now.
  - Add to doctor: the two properties, `ro.build.id`, `cmd gpu vkjson` saved to a file, and the clock list of README section 6.1.
  - Report "missing" apart from "refused".
  - Have `heatlog.py` record the driver hash and compiler, and warn when they change.

### 5. C11.11: it names no lever, and the chain's own numbers argue against "little speed" (low)

- **Problem:** nothing an app or the shell can set without root caps the GPU below 1,050 MHz. L11.11 says an app gets "its highest allowed step or … the governor, nothing between", and only a frame cap moves the step, indirectly. Dense views at 967 MHz would also take 47–56 ms by L11.3's own figures (18–21 fps) [inferred], which misses a 20 cap.
- **Evidence:** L11.11; L11.3's 38–45 ms × 1,200 / 967.
- **Fix:** C11.11 should say: "a frame cap that keeps the governor below 1,050 MHz may save heat in light views; dense views need the top steps for 20 (O11.9)."

### 6. L11.2: "a GPU short of both" overstates what a vote shows (low)

- **Evidence:** `research/adreno-830/notes/silicon-architecture.md` line 222: "These are the GPU's own requests; the DRAM runs at the highest request of all its users (inferred)."
- **Fix:** "the GPU asks for 547 MHz of DDR; what the bus ran at depends on the other clients' votes, which no log shows."

### 7. L11.20: "Qualcomm's tile extensions are on no stock build" contradicts D11.20 (low)

- **Evidence:** D11.20 lists "tile properties" among .39's twelve QCOM extensions (log line 142), and C11.12 counts it.
- **Fix:** "VK_QCOM_tile_shading and tile_memory_heap are on no stock build."

### 8. L11.14 and S11.1: the Android 17 crash risk is stated more widely than D7.29 allows (low)

- **Evidence:** D7.29 (`chain/07-thirty-fps-floor.md` line 43): "exposure starts after One UI 9's `CP2A` base, with One UI 9.5 at the earliest". `research/adreno-830/notes/horizon.md` line 269: "not in public builds and not on Samsung phones so far".
- **Fix:** "a later Android 17 base (One UI 9.5 at the earliest) may break custom-driver loading". The update stays ruled out on the other grounds.

### 9. Six data lines drift from their cited sources (low)

- **Which lines:** D11.2, D11.12, D11.16, D11.24, D11.28 and D11.35. Each note in the table below quotes the source.
- **Effect:** none changes a conclusion.
  - D11.12's wording feeds finding 1.
  - D11.16's "or compiler" would let a compiler that two builds share pass as an identity.

### 10. C11.3 and C11.9: small precision gaps (low)

- **C11.3:** "most 1.4 features" sits under "Holds for the log's lines", but it is read from One UI 9's list (`research/vulkan/08-android-and-adreno.md` line 58). Move it to the provisional part.
- **C11.9 and D11.29:** Android's loader shows `VK_EXT_present_timing` only behind `service.sf.present_timestamp` and a loader flag, besides calibrated timestamps (`research/adreno-830/notes/verification/platform-vendor-features.verify.md` lines 85 and 110). This is harmless here, since display timing is on, but "for any driver" should read "given the property and calibrated timestamps".

## Every data line

Every label fits its source unless the note says otherwise.

| ID | Verdict | Note |
|---|---|---|
| D11.1 | Match | README "Identity" (lines 52–54); silicon check finding 12. "Model string in KGSL" is loose: it is the device tree's `qcom,gpu-model`, which KGSL returns first (README line 54) |
| D11.2 | Minor drift | The cited "Identity" says only "from the press" (README line 55); PhoneDB is named in firmware 02 line 17, Notebookcheck in the silicon note line 84 (C08). Rev D matches the platform check (line 157). The 4,473 MHz is this phone's reading, carried by D10.18 without its [F7] label |
| D11.3 | Match | README lines 59–78; silicon note Table 2 |
| D11.4 | Match | Log: 22 lines read "GPU MHz 160/160" and 4 "222/222" (counted); 2 Dec record |
| D11.5 | Match | Manifest result of 2026-12-02, word for word |
| D11.6 | Match | Silicon note Table 3. The bus-governor clause is in the power note (line 22) and power check row 25, not the cited README section |
| D11.7 | Match | Silicon note Table 3 and "Contradictions"; 4,761 × 4 B × 4 = 76.2 GB/s checks |
| D11.8 | Match | README "Clock steps"; power check finding 7 |
| D11.9 | Match | Power check verdicts and finding 14 (CEILING 50,000 µs) |
| D11.10 | Match | README 6.1; power check finding 1 (a forum commenter's Galaxy S25, [report]) |
| D11.11 | Match | README 6.2; `bench.py` line 169 (`sample_s: float = 5.0`); `cli.py` line 887 |
| D11.12 | Minor drift | "The adb shell cannot" covers clock and cap, but doctor read only `gpuclk` (doctor.py lines 46–47) and never `max_gpuclk`; STATE says only "The GPU clock … not readable over adb". See finding 1 |
| D11.13 | Match | Log lines 47, 149–153 |
| D11.14 | Match | README section 7 |
| D11.15 | Match | Firmware 01 section 1.7; horizon note line 12 also ends at UESECZK2 of 17 Nov |
| D11.16 | Minor drift | "Only hash, date or compiler tell builds apart": not the compiler alone; .39 and 0fd63a2c96 share E031.47.18.30 (stock check line 38). L11.7's "hash, date and compiler" is right |
| D11.17 | Match | README lines 33–34 say it, but the claim goes further than the search (finding 3) |
| D11.18 | Match | Log lines 141–164 |
| D11.19 | Match | Log lines 144, 146, 147, 368 |
| D11.20 | Match | Log line 142: twelve, as listed |
| D11.21 | Match | Log lines 163, 164, 241, 368. Decodes check: 0xf = device local, host visible, coherent, cached; 52.08 ns is one tick of a 19.2 MHz counter |
| D11.22 | Match | Stock note "Limits" and "Claims" |
| D11.23 | Match | Stock note feature matrix |
| D11.24 | Minor drift | Vulkan 08's table (lines 56–66) lacks pipeline libraries, placed maps, memory budget and extended dynamic state 3; they come from the stock note's matrix and the Vulkan ledger's D-10 (line 52) |
| D11.25 | Match | Stock check line 38. The stock note itself still says 163 (lines 152, 335, 438) |
| D11.26 | Match | Vulkan 01. "Every stock 830 driver" means FauxVkDB's ten builds; gpuinfo's "Adreno (TM) 830 1.4.295" Qualcomm entry (report 05 line 369) is most likely the 849 package (firmware 04 line 41) [inferred] |
| D11.27 | Match | Turnip 03 lines 65–83; stock check rows 43–44. README line 250 doubts placed maps ("does not prove it offers them"), but FauxVkDB's runtime list has them (Turnip 03 line 72) |
| D11.28 | Minor drift | Loader entries match stock check Q2 (line 111). The present-mode clause is from the platform check (line 33), and MAILBOX comes only "if (min_undequeued_buffers + 1 < max_buffer_count)" |
| D11.29 | Match | README section 7; horizon-48. Gating: finding 10 |
| D11.30 | Match | README section 7; Vulkan 04 section 5 |
| D11.31 | Match | README section 7; horizon-51: "not measured on the same set of device models" |
| D11.32 | Match | README section 3.1 |
| D11.33 | Match | README 3.1; Wine and Proton 02 section 7 |
| D11.34 | Match | README section 8; GameNative 07 section 5; horizon note items 3 and 10 |
| D11.35 | Minor drift | The cited section (README line 136) has 18 MiB, reg_size_vec4 128, the GMU flag, UBWC 6 and mesh shading. queue_perf_hint comes from Vulkan 06 line 81 ("the only drivers seen with `VK_QCOM_queue_perf_hint`") and README line 389; Tile Memory Heap from the silicon note lines 66 and 771 |
| D11.36 | Match | Silicon check verdicts; firmware 01 section 1.3 |
| D11.37 | Match | README "Tile memory (GMEM)"; firmware 04 section 4.3 |
| D11.38 | Match | Silicon note Table 5. Mesa's rule (96 ÷ registers, × 2, at most 16) gives every figure |
| D11.39 | Match | README "Compression, formats, addresses"; silicon check finding 12 |
| D11.40 | Match | README "How fast it is"; a review unit, labelled as such |
| D11.41 | Match | README "How fast it is"; power check row 06. The same source has Aztec High (Coverage) |
| D11.42 | Match | README 6.3. "Whole Vulkan profile" is generous (Expert review) |
| D11.43 | Match | Stock note "What each project does"; log lines 158–160 |
| D11.44 | Match | Platform check corrected statements; log line 58. SGSR 2 is missing (Coverage) |
| D11.45 | Match | README "How fast it is" |
| D11.46 | Match | Silicon check finding 12 (lines 164–169) |
| D11.47 | Match | Probe file line 37: "adapter 0: Adreno (TM) 830 (), vendor 0x5143, device 0x0001" |
| D11.48 | Match | Silicon check finding 12; power check finding 14 |
| D11.49 | Match | Power check finding 14: six maps, as listed |
| D11.50 | Match | L2 evidence (L2-5); power check finding 14 (`KGSL_CONSTRAINT_PWR_MAX` returns `max_pwrlevel`) |
| D11.51 | Match | Vulkan 09 section 3; Vulkan ledger D-10 (line 52). The FauxVkDB page itself I could not open |
| D11.52 | Match | README "Tile memory"; silicon check C44, C46, C47, Table 4. 2184 × 1968 × 8 B = 34.4 MB over 10,032 KiB = 3.3, so 4 bins; the other counts check the same way |

## Logic and conclusions

I checked 38 lines (L11.1–L11.26, C11.1–C11.12). Eleven have a problem. I found no circular grounds. Every replaced ground has been swapped, as "Changed by later links" records.

| ID | Problem | Fix |
|---|---|---|
| L11.2 | Reads the GPU's DDR vote as the bus speed (finding 6) | Say "asks for" |
| L11.3 | Dense range not rebuildable from D11.5; scaling unchecked either way (finding 2, Expert review) | Record the clock of each view, or 32–60 ms |
| L11.6 | General rule from one refused file (finding 1) | Name the untested routes |
| L11.14 | "Android 17 puts custom-driver loading at risk" is wider than D7.29 (finding 8) | One UI 9.5 at the earliest |
| L11.15 | "No public record" rests on a FauxVkDB-only search (finding 3) | "No profile found" |
| L11.20 | "Tile extensions on no stock build" against D11.20 (finding 7) | Name the two |
| C11.3 | "Most 1.4 features" filed under "Holds for the log's lines" (finding 10) | Move to the provisional part |
| C11.5 | "Holds" on one file (finding 1) | Provisional |
| C11.6 | "Fits … 20 in dense ones" against L7.2 and C11.10 (finding 2) | Top clock only; the cooler for outdoors |
| C11.9 | Present timing's other gates left out (finding 10) | Add the property |
| C11.11 | No lever named; dense views need the top steps (finding 5) | Frame caps, light views |

## Preparedness: settings, builds, open items

**Settings.** S11.1–S11.6 agree with their grounds, and their states are right.
- S11.4's path rests on D18.21.
- S11.5's `--sample-s` exists (`cli.py` line 887), and `bench.py` line 171 itself recommends 1.
- S11.1's effect column inherits finding 8.

**Builds.**
- **B11.1:** rightly an idea. It also has a route in O11.3 (finding 1), and README section 6.4 item 8 (`f7 trace`) has no build line.
- **B11.2:** needs no shell, as stated. `heatlog.py` has the GPU steps (line 44) but no memory column, so it can be built today from D11.6.
- **B11.3:** its status is right. Doctor prints the GLES line (doctor.py lines 133–137), which carries the build hash. The compiler is only in the Vulkan `driverInfo` string, which vkjson or Banana Native's readiness line carries.
- **B11.4–B11.6:** fine. B11.6 drops the first headroom reading, as the platform check's finding 12 advises.

| ID | Prediction | Method | Kit |
|---|---|---|---|
| O11.1 | Specific and written before the test (1.3.284, 0x80320027, 0x44050001, about 164 extensions) | Sound; the narrow `getprop` keeps serials out. Add "look for `VK_KHR_performance_query`" (README line 800) | Doctor reads none of it. The stored raw packages file already answers the package step (finding 4) |
| O11.2 | "Most likely the rest too" lumps Samsung's `/sys/kernel/gpu` nodes, a separate tree (README line 524), in with KGSL's files | Sound; starts from the stored raw file | Doctor reads 3 of the test's 40-odd files. `f7 heat check` also tries `max_gpuclk` (heat.py line 38) but keeps no raw output |
| O11.3 | Leaves out the GPU frequency track (finding 1) | Sound; "never commit a trace" | Nothing in `kit/` |
| O11.4 | Scored honestly: "neither held nor failed" | Sound | Doctor covers app.gamenative only (doctor.py line 50) |
| O11.5 | "No basis": honest | Sound | None needed |
| O11.6 | 11_1 and shader model 6.0, reasoned from D15.8 | Sound | The probe exists |
| O11.7 | Fine | Search gpuinfo first (finding 3) | — |
| O11.8 | Fine | Fine | No warning on a driver change (finding 4) |
| O11.9 | Fine | Uses `current_now` × `voltage_now`, whose unit and sign the kit still guesses (D7.37). Whole-phone power, so screen and CPU load must be held still | — |
| O11.10 | "Held" as far as read; fair | Sound | — |
| O11.11 | Fine | Fine | — |
| O11.12 | "No basis": honest | Fine | Needs B11.6 |
| O11.13 | Specific, labelled as the Odin 3's | Not ready as written. GFXReconstruct's Android capture layer loads only into a debuggable app or one that packages it, and its replayer runs on the system driver; replaying on Turnip needs a replayer that loads it (technical argument; not in the sources) | The F7 builds can be made debuggable (power note line 313); the official GameNative cannot |

## Coverage: what the sources hold that the chain lacks

- **The Perfetto clock route:** finding 1. The power note also suggests Perfetto may sample devfreq `cur_freq` (power check line 121, [lead]).
- **A counter route for apps.** README test 1 (line 800) and the power note (line 703) ask whether the stock driver lists `VK_KHR_performance_query`. That is the only no-root GPU counter route open to an app. O11.1 and D11.42 do not mention it.
- **SGSR 2.** The platform note (line 88) says: "SGSR 1 is a single-pass spatial upscaler and SGSR 2 a temporal one that needs depth and motion vectors." Both are BSD-licensed. The platform check (line 59) gives SGSR 2 0.9–2.0 ms at 2× on a Snapdragon 8 Gen 3 at its top clock [vendor]. D11.44, L11.24 and S11.4 know only SGSR 1.
- **Memory types.** The One UI 9 build has a second heap of 4.00 GiB used only by the protected type, and a lazily allocated type for attachments that live only in GMEM (Vulkan 08 line 70; stock note line 174; S25-family phones [8E]). The lazily allocated type is the tiler lever C11.12's advice leaves out.
- **Limits that matter to translation layers:** `maxComputeSharedMemorySize` is 32 KiB and `maxBoundDescriptorSets` is 7 (stock note lines 504 and 495; One UI 9 build, [8E]).
- **Subgroups, from this phone's own log** (line 157 [F7]; decoded [inferred] from Vulkan's bit values):
  - stages 0x30: fragment and compute only;
  - operations 0x2bf: basic, vote, arithmetic, ballot, shuffle, shuffle-relative, quad and rotate, with no clustered operations;
  - required subgroup size: compute only (0x20).

  Link 11 records only "subgroups of 64".
- **Slices.** Vulkan 08 line 45: "three slices, each with its own clock … and the command processor decides how many slices a workload needs" [vendor]. The chain models one clock table.
- **Benchmarks and power ceilings** (power check findings 10 and 11, Notebookcheck):
  - a Fold 7 review unit [F7, not this phone]: Steel Nomad Light Unlimited 1,959 and 4K Aztec High 42 fps;
  - whole-phone power ceilings: Xiaomi 15 9.3 W, Galaxy S25 16.38 W, the "for Galaxy" class 16.4–16.7 W [8E];
  - Aztec High offscreen: Galaxy S25 118 against Xiaomi 15 100 fps [8E] (power note line 359). D11.41 quotes only Aztec Normal (279 against 274).
- **The `thermal_pwrlevel` file** prints the stricter of the two heat caps (power check finding 8). B11.1 would read it beside `max_gpuclk`, which shows the same thing.
- **Vulkan 1.4 elsewhere.** Qualcomm's 849 package reports Vulkan 1.4.295 on Adreno 830 phones (firmware 04 line 41 [8E]). Samsung said it would bring 1.4 to Galaxy devices, no date given (Vulkan 01 line 45 [vendor]). D11.26 and D11.34 omit both.
- **Timing on a tiler.** Vulkan 02 line 97: "timestamps inside a render pass on a tiler measure one tile or nearly nothing" [doc]. Link 11 does not say how Banana Native times its "ms of GPU" (D11.5).
- **Source lines the chain has overtaken** (stale, for STALE-FIXED.md):
  - Firmware 02 line 17 and firmware 07 line 74: "SM8750-AC … only from PhoneDB. Unresolved".
  - The stock note, lines 152, 335 and 438: 163 extensions and "no\*" for `swapchain_mutable_format`.
  - The silicon note line 771 implies a One UI update brings Tile Memory Heap. D11.24 says One UI 9's build lacks it.
  - README line 250 doubts 891.14's placed maps, which FauxVkDB lists.

## Expert review

**Ratings**

- **Depth 4.** The link follows KGSL's floor into the code (D11.50) and reads the cooling maps (D11.49), the revision tables (D11.46) and the Android loader's code (D11.28–D11.30). It also decodes the log's bit masks (D11.21). It falls short of 5 for three reasons:
  - L11.3's clock scaling has no error bar;
  - the log's subgroup and memory data are left unread;
  - the Perfetto route is missed.
- **Accuracy 4.** 46 of 52 data lines match and none mismatch. Every figure I recomputed holds:
  - the bandwidths (D11.7);
  - the type flags and the tick (D11.21);
  - the waves (D11.38);
  - the tile counts (D11.52).

  It falls short of 5 because C11.5 and C11.6 claim more than their grounds.
- **Extensiveness 4.** Silicon, driver, extensions, loader, kernel power, firmware, tests and builds are all covered. It falls short of 5 because the link misses SGSR 2, the performance-query route, the second heap, the compute limits, the slices and the power ceilings.
- **Thoroughness 4.** Every line cites a section. Overturned lines are kept with what they said, predictions are written before their tests, and a log of later changes is kept. It falls short of 5 because six data lines drift from their sources and the kit's readiness is overstated (finding 4).

**What I confirm independently** (from knowledge to mid-2026, or by working):
- 52.08 ns is one tick of the 19.2 MHz always-on counter.
- Flags 0xf decode as listed.
- Mesa's wave rule gives D11.38's table.
- 16-bit LPDDR5X channels at double data rate give 4 bytes per channel per clock, as D11.7 uses.
- Android's loader never offers IMMEDIATE or FIFO_RELAXED, and it gates display timing on `service.sf.present_timestamp`.
- KGSL offers only "minimum" and "maximum" power constraints, and the maximum resolves to `max_pwrlevel`.
- The tz governor's busy burst is at 50 ms.

**What a specialist would add**

- **Scaling runs both ways.** From 443 to 1,200 MHz the GPU's own memory request rises 3.1× (1,555 to 4,761 MHz, from Samsung's S25 kernel tables [doc]) while the core clock rises 2.7×. Bandwidth-bound passes can therefore gain more than the clock, while waits inside a submission gain nothing. So L11.3's figures need a band around them, not a point.
- **LRZ is compressed in D11.37.** In Turnip's handling, as I know it (not checked against the repository's sources), discard and alpha-to-coverage stop LRZ writes but can keep the LRZ test. A depth-compare direction change turns LRZ off for the rest of the pass. The link's coding advice should not read as "any discard loses LRZ".
- **vkjson is not the whole profile.** As I know AOSP's vkjson, it serialises the core structures and a fixed set of extension structures, not every extension's feature bits, while the extension name list is complete. Keep both of C11.1's records: vkjson and the Vulkan Hardware Capability Viewer file.
- **Slices are invisible to the logs.** If slices are gated per workload, as Qualcomm describes (Vulkan 08 line 45 [vendor]), neither the 15-step table nor any log line shows it. That widens L11.3's uncertainty further.

**Beyond what I can check** (after mid-2026; checked only against the repository): One UI 9 and build 0603ba43d2; Android 17's loader entries and the QPR3 crash; Vulkan 1.4.369; DXVK 3.2; Qualcomm 891.14 and 891.17; the 8 Elite Gen 5 and Gen 6 briefs and patches; every FauxVkDB page read on 3 Dec 2026; the October 2026 Galaxy S25 report; Samsung's 2026 firmware pages; and the later edits to Notebookcheck's pages.

## Fix queue

| Where | Change | Evidence |
|---|---|---|
| C11.5, L11.6, "How it works" last bullet, "Can the adb shell read the GPU clock?" row | Name the untested routes; C11.5 Provisional | doctor.py 46–47; power note 250, 264; power check 63, 120; README 518, 589 |
| O11.3, B11.1 | Expect a GPU frequency track; B11.1 waits on O11.2 or O11.3; add an `f7 trace` build line | README 589, 623 |
| D11.5, L11.3, C11.6 | Record the clock of each dense view or widen to 32–60 ms; C11.6 top clock only, the cooler for 20 outdoors | Manifest 2026-12-02; chain/07 line 60 (L7.2) |
| D11.17, L11.15, O11.7 | "No FauxVkDB profile; gpuinfo unread"; search gpuinfo first | Stock note 677; report 05 lines 365, 369 |
| kit/f7kit/doctor.py | Add `ro.gfx.driver.*`, `ro.build.id`, vkjson, the section 6.1 clock files, game modes for five packages; "missing" apart from "refused" | Lines 29–31, 46–50, 191 |
| kit/f7kit/heatlog.py | Record the driver hash and compiler; warn on change | Lines 207–210; D5.17 |
| C11.11 | Name the lever (frame caps); dense views need the top steps | L11.11; L11.3 |
| L11.2 | "Asks for", not "runs at" | Silicon note 222 |
| L11.20 | Name tile_shading and tile_memory_heap | D11.20; log 142 |
| L11.14, S11.1 | Risk from a later Android 17 base, One UI 9.5 at the earliest | D7.29; horizon 269 |
| D11.2, D11.24, D11.28, D11.35 | Cite the files the facts come from | Table above |
| D11.12 | Say "the shell cannot read `gpuclk`"; caps unrecorded | doctor.py 46–47 |
| D11.16 | "Hash and date", not "or compiler" | Stock check 38 |
| C11.3 | Move "most 1.4 features" to the provisional part | Vulkan 08 line 58 |
| D11.29, C11.9 | Add the property gate | Platform check 85, 110 |
| O11.1 | Look for `VK_KHR_performance_query` | README 800 |
| O11.13 | Name the debuggable-app and replayer needs | Power note 313 |
| L11.24, S11.4 | Mention SGSR 2 (temporal; needs depth and motion vectors) | Platform note 88; platform check 59 |
| research/adreno-830/notes/stock-driver.md 152, 335, 438 | 164 extensions with mutable_format; STALE-FIXED row | Stock check 38 |
| research/13-fold7-firmware-and-android/02 line 17, 07 line 74 | Rev D lists SM8750-AC | Platform check 157 |
| research/adreno-830/notes/silicon-architecture.md 771 | No One UI build has Tile Memory Heap | D11.24; Vulkan 08 line 65 |
| research/adreno-830/README.md 250 | FauxVkDB lists placed maps on 891.14 | Turnip 03 line 72 |

## Outside my scope

- **STATE.md, "The phone":** it repeats "GPU clocks come only from Banana Native's own five-second lines". Finding 1 applies there too.
- **D2.20 (link 2):** its "partly replaced" note repeats "GPU clocks come only from an app's own log".
- **C7.1 (link 7) and STATE's Ocarina row:** both quote L11.3's "about 30 and 20". Finding 2 applies to them.
- **D7.29 (link 7) against horizon-58:** D7.29 says Banana Native's System driver path never loads the bypass library. Horizon-58 (`horizon.md` line 122) says an app that bundles the old library "can fail at start even with the system driver chosen" [inferred].
