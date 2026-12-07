# research/adreno-830, link 11: the power note's claims and tables, and the vendor-features note's SGSR, AFME and ADPF sections

> **Slice:** `research-adreno-830-link11-03` · **Prefix:** `UG` · **Sections:** 18 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 3 of 3 data lines (as staged: 33 of 38) (marked `src` or `repo`)

Most of the power note's 61 claims are already in the chain (D11.3–D11.12, D11.40–D11.42, D10.32–D10.34) or staged (XOD, XMD, XND, XJD, HD, TSD and TND lines); this slice stages the rest. The most useful new facts are the GPU throttles that the sysfs caps the kit reads do not show: a three-step battery-current (BCL) clock throttle of 25, 58 and 75 % and a GMU thermal profile with three throttle levels, both on for the Adreno 830 in the Galaxy S25+ kernel source, re-read there on 4 Dec 2026; with them, context-aware DCVS is off, the memory governor's thresholds, and the last-resort drop of the memory vote at the lowest step. From the vendor-features note: Qualcomm's own SGSR 1 and SGSR 2 timings (other chips), the "additional fee" sentence being only in the older Rev A brief, the rotated-copy extension's purpose (the note had not read it), Android 16's ADPF rules, and that Dolphin opens no ADPF session at all. Not traced to an origin: the Snapdragon Profiler snippets ([lead]), the Adreno 840's 12 W and the Perfetto UI quote (report only).

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| Inferences | [adreno-830/notes/performance-power-observability](../../research/adreno-830/notes/performance-power-observability.md), "The kit: what it reads now and what it could add", under Inferences | nothing new: the 1-second busy window, the exact `gpu_clock_stats` deltas and the memory-vote label per step are D11.11, B11.1 and B11.2 | D11.11, B11.1, B11.2 |
| Gaps | [adreno-830/notes/performance-power-observability](../../research/adreno-830/notes/performance-power-observability.md), "The kit: what it reads now and what it could add", under Gaps | nothing new: whether the shell can read the new nodes is O11.2 | O11.2 |
| Claims | [adreno-830/notes/performance-power-observability](../../research/adreno-830/notes/performance-power-observability.md), "Claims" | UGD1, UGD2, UGD3, UGD4, UGD5, UGD6, UGD7, UGD8, UGD9, UGD10, UGD11, UGD12, UGD13, UGD14, UGD15, UGD16, UGD17, UGD18, UGD19, UGD20, UGL2, UGL3 | D11.3, D11.6, D11.8, D11.9, D11.10, D11.11, D11.12, D11.40, D11.41, D11.42, D11.45, D11.46, D11.48, D5.8, D5.9, D10.30, D10.32, D10.33, D10.34 |
| Benchmark tables | [adreno-830/notes/performance-power-observability](../../research/adreno-830/notes/performance-power-observability.md), "Benchmark tables" | UGD21, UGD22, UGD23 | D11.40, D11.41, D11.45, D5.8, D5.9 |
| What the Fold 7 can use | [adreno-830/notes/performance-power-observability](../../research/adreno-830/notes/performance-power-observability.md), "What the Fold 7 can use" | UGD24; the rest is method (the read-only commands, already O11.2 and O11.3) | D10.32, D11.3, D11.10, O11.2, O11.3 |
| Dead ends | [adreno-830/notes/performance-power-observability](../../research/adreno-830/notes/performance-power-observability.md), "Dead ends" | nothing new: the session's unreachable pages; the GMU thermal units are UGO2 | — |
| Open questions | [adreno-830/notes/performance-power-observability](../../research/adreno-830/notes/performance-power-observability.md), "Open questions" | UGO1, UGO2, UGO3 | O11.2, O11.3, O11.9, O11.10, D10.34 |
| Takeaway | [adreno-830/notes/platform-vendor-features](../../research/adreno-830/notes/platform-vendor-features.md), "Takeaway" | UGD25, UGD28 | D11.44, L11.24, S11.4 |
| Inferences | [adreno-830/notes/platform-vendor-features](../../research/adreno-830/notes/platform-vendor-features.md), "Inferences" | UGD26, UGD27, UGL1 | S11.4 |
| Gaps | [adreno-830/notes/platform-vendor-features](../../research/adreno-830/notes/platform-vendor-features.md), "Gaps" | UGO4; GameNative's gamescope SGSR filter is staged as YAD24 | — |
| Takeaway | [adreno-830/notes/platform-vendor-features](../../research/adreno-830/notes/platform-vendor-features.md), "Q2. AFME on the 8 Elite: version, who can turn it on, does Samsung use it", under Takeaway | UGD29 | D11.44 |
| Cited Findings | [adreno-830/notes/platform-vendor-features](../../research/adreno-830/notes/platform-vendor-features.md), "Q2. AFME on the 8 Elite: version, who can turn it on, does Samsung use it", under Cited Findings | UGD30, UGD31; the Game Assist leak and the per-game "frame booster" are staged as YAD32 | D11.44 |
| Takeaway | [adreno-830/notes/platform-vendor-features](../../research/adreno-830/notes/platform-vendor-features.md), "Q3. Other Snapdragon Elite Gaming features: real APIs against OEM-only", under Takeaway | nothing new: the twelve Qualcomm extensions are D11.20, the render-pass transform for Dolphin is L19.7, Neural Fusion's newer chip is UEL2 (staged) | D11.20, L19.7, D11.44 |
| Cited Findings | [adreno-830/notes/platform-vendor-features](../../research/adreno-830/notes/platform-vendor-features.md), "Q3. Other Snapdragon Elite Gaming features: real APIs against OEM-only", under Cited Findings | UGD32, UGD33, UGD34 | D11.20, D11.13, L19.7 |
| Inferences | [adreno-830/notes/platform-vendor-features](../../research/adreno-830/notes/platform-vendor-features.md), "Q3. Other Snapdragon Elite Gaming features: real APIs against OEM-only", under Inferences | UGD35 | L19.7, D11.20 |
| Gaps | [adreno-830/notes/platform-vendor-features](../../research/adreno-830/notes/platform-vendor-features.md), "Q3. Other Snapdragon Elite Gaming features: real APIs against OEM-only", under Gaps | nothing new: no public API for Qualcomm's other game features is D11.44's "only SGSR has a public release"; the display processor's rotation is L19.7's open part | D11.44, L19.7 |
| Inferences | [adreno-830/notes/platform-vendor-features](../../research/adreno-830/notes/platform-vendor-features.md), "Q5a. ADPF: hint sessions, GPU work duration, CPU and GPU headroom", under Inferences | UGD36, UGD37 | D18.30, B11.6 |
| Gaps | [adreno-830/notes/platform-vendor-features](../../research/adreno-830/notes/platform-vendor-features.md), "Q5a. ADPF: hint sessions, GPU work duration, CPU and GPU headroom", under Gaps | UGD38, UGO5; the headroom call is O11.12, `dumpsys performance_hint` is D10.28, the line 177 question is D18.30's [lead] | O11.12, D10.28, D18.30 |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| UGD18 | GameNative pull request 2302, "Session telemetry: GPU and thermal sources on every vendor…", merged 1 Nov 2026 as commit 0352ca8 (upstream GameNative, not the F7 build). Verification file, row perf-power-obs-59; the note's closed PR 2304 was not re-opened and is not staged. | [doc] | repo | [adreno-830/notes/performance-power-observability](../../research/adreno-830/notes/performance-power-observability.md), "Claims" | link 16; adds to D4.1 and TSD12 (staged: #2296's telemetry) |
| UGD36 | Android 16's `performance_hint.h` (LineageOS lineage-23.0, read 4 Dec 2026): enabling automatic timing without graphics-pipeline mode "will cause session creation to fail" (line 714), and "Trying to use automatic timing when it is unsupported will cause session creation to fail" (line 731); this phone reports auto CPU 0, auto GPU 0 and graphics pipeline 0. | [doc] | src | [adreno-830/notes/platform-vendor-features](../../research/adreno-830/notes/platform-vendor-features.md), "Q5a. ADPF: hint sessions, GPU work duration, CPU and GPU headroom", under Inferences | link 18; adds to D18.30 and TAD26 (staged): a runner must not ask for automatic timing here |
| UGD38 | Dolphin at the pinned commit 44f6a703 (3 Dec 2026) opens no ADPF session: no file under `Source` names APerformanceHint, PerformanceHintManager, createHintSession, getThermalHeadroom or SystemHealthManager. | [doc] | src | [adreno-830/notes/platform-vendor-features](../../research/adreno-830/notes/platform-vendor-features.md), "Q5a. ADPF: hint sessions, GPU work duration, CPU and GPU headroom", under Gaps | link 19; answers half of the note's gap ("whether GameNative or Dolphin use ADPF"); GameNative is UGO5 |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|
| UGO1 | Whether the phone's driver 512.800.39 lists VK_KHR_performance_query (the Banana Native log of 1 Dec does not name it; Turnip never exposes it on KGSL, WID6 staged) | `adb shell cmd gpu vkjson > vkjson.json`, then count `VK_KHR_performance_query` (with O11.1's read) | adb | Whether GPU counters reach an app through Vulkan on the system driver without root |
| UGO2 | The units of the GMU thermal profile (UGD12: 900, 1130, 250; levels 50, 37, 20) | Find the definition of `hfi_therm_profile_ctrl` in Qualcomm's KGSL or GMU firmware headers (not in `adreno_hfi.h` or `adreno_gen8_hfi.h` of the S25+ tree) | a desk read | Whether `tj_limit` 900 means 90.0 °C, the junction temperature where the GPU throttles itself |
| UGO3 | What `dumpsys gpu --gpumem` and `dumpsys meminfo` show for GPU memory on this phone, and what Winlator's HUD reads | Run both once during a session; read Winlator's HUD source | adb; a desk read | Whether GPU memory per app can be logged beside the run |
| UGO4 | An SGSR 1 timing on the Adreno 830 (none is published or measured) | One logged Banana Native session from a cool start, SGSR 1 against Bilinear, comparing GPU time per frame | the phone and a cool start; low priority, after run A | Whether UGL1's 0.33 ms holds |
| UGO5 | Whether GameNative opens an ADPF hint session (Dolphin does not: UGD38) | Read GameNative's source at `c1dc119` for APerformanceHint or PerformanceHintManager | a desk read | Whether D10.28's `dumpsys performance_hint` can show anything for a GTA V run |

## Corrections found

- The power note's claim 04 and its sustained table call the Galaxy S25 Ultra's 50.6 % a Wild Life Extreme result and infer "about 50.5 %" for Steel Nomad Light; Notebookcheck lists 52.3 % for Wild Life Extreme (D11.45) and 50.6 % for Steel Nomad Light, and its Solar Bay 49.7 % is missing (UGD2; verification file, row perf-power-obs-04).
- The power note's claim 18 cites a missing ADRENO_GMU_BASED_DCVS flag; no such flag exists in the kernel, and the host's choice reaches the GMU through `gen8_hwsched_dcvs_set` (verification file, row perf-power-obs-18; D11.9 already holds the corrected reading).
- The power note's claim 25 puts `QCOM_ICC_TAG_PERF_MODE` on the top DDR level; on this GPU that tag is not used and the GMU's vote table sets the performance bit from 2,736 MHz (D11.8; UGD10's `acv_perfmode_ddr_freq` 2,736 MHz, re-read 4 Dec 2026).
- The kit section quotes `bench.py`'s `sample_s` at line 165; it is now line 169, with a comment and the `--sample-s 1` option (S11.5).
- The vendor-features note's Q2 Takeaway calls AFME "an OEM-selected, fee-based option"; the fee sentence is only in the older Rev A brief and names no feature (UGD29).
- The vendor-features note says `VK_QCOM_rotated_copy_commands`'s specification was not read and guesses its use from the name; Khronos' appendix confirms a rotated blit or copy (UGD35).
