# research/adreno-830, link 11: the power note's governor, throttling and observability findings, and the horizon note's last sections

> **Slice:** `research-adreno-830-link11-02` · **Prefix:** `UF` · **Sections:** 18 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 3 of 3 data lines (as staged: 12 of 15) (marked `src` or `repo`)

The new facts are in the GPU's own throttling and clock code, re-read in the Galaxy S25+ kernel source (GoRhanHee mirror, branch main, fetched 4 Dec 2026): the GPU's microcontroller throttles by 25, 58 or 75 % on battery current limits and carries its own thermal profile (900 and 1130, units unknown), and KGSL drops the GPU's memory bandwidth vote when a heat cap reaches the lowest step, as on the owner's phone at status 4 on 1 Dec. Mesa's pinned tree shows that Turnip advertises `VK_KHR_shader_maximal_reconvergence` on the A830 from a commit of 8 Nov 2026 that Turnip V39's base lacks. Most of both notes is already in links 10 and 11 (the clock governor, the caps, the busy window, the per-app GPU time, Perfetto) or staged in other slices (power points, benchmark scores, Samsung's `/sys/kernel/gpu` nodes, the ship-build trace). Two lines could not be traced past search snippets and stay [lead].

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| Inferences | [adreno-830/notes/horizon](../../research/adreno-830/notes/horizon.md), "6. The bleeding edge: driver families, extractions, extensions, profiling tools", under Inferences | UFD12, UFL2 | D12.47 |
| Gaps | [adreno-830/notes/horizon](../../research/adreno-830/notes/horizon.md), "6. The bleeding edge: driver families, extractions, extensions, profiling tools", under Gaps | nothing new: GameHub's notes and the profiler pages were not read (method); no 891.17 report on an Adreno 830 is staged as UED35 | D12.47 |
| What the Fold 7 can use | [adreno-830/notes/horizon](../../research/adreno-830/notes/horizon.md), "What the Fold 7 can use" | UFD13; the rest is advice resting on held facts (One UI 9's driver change, #2520, Dolphin 2609b; Game Booster staged as UED23) | C10.1, D11.31, D16.5, D16.3, C19.1 |
| Dead ends | [adreno-830/notes/horizon](../../research/adreno-830/notes/horizon.md), "Dead ends" | nothing new: pages the researcher could not reach (method only) | — |
| Open questions | [adreno-830/notes/horizon](../../research/adreno-830/notes/horizon.md), "Open questions" | nothing new: question 1 is C11.1, 2 is answered by D11.30, 3 by D17.38, 6 by D12.54, 9 by D12.41; the others ask about future releases | C11.1, D11.30, D17.38, D12.54, D12.41 |
| Summary | [adreno-830/notes/performance-power-observability](../../research/adreno-830/notes/performance-power-observability.md), "Summary" | nothing new: each point is held or staged (power points XOD2, XOD3; the Wild Life Extreme label XMD1; AGI XMD3); the governor's sample rules are staged from its "Cited Findings" (UFD3) | D11.9, D11.10, D11.11, D11.12, D11.40, D11.41, D10.31, D10.32, D10.33 |
| Takeaway | [adreno-830/notes/performance-power-observability](../../research/adreno-830/notes/performance-power-observability.md), "Takeaway" | nothing new: the Fold 7's place among the "for Galaxy" phones and its sustained share | D11.40, D11.45 |
| Inferences | [adreno-830/notes/performance-power-observability](../../research/adreno-830/notes/performance-power-observability.md), "Inferences" | UFD1, UFD2 | D11.40, D11.45 |
| Gaps | [adreno-830/notes/performance-power-observability](../../research/adreno-830/notes/performance-power-observability.md), "Gaps" | nothing new: the Manhattan 3.1 gap is refuted by the note's own check and staged as XOD4; the rest are absences | — |
| Takeaway | [adreno-830/notes/performance-power-observability](../../research/adreno-830/notes/performance-power-observability.md), "Power and efficiency: watts, per-step energy, and the Adreno 750 and 840", under Takeaway | nothing new: whole-phone watts and game power points (staged XOD2, XOD3), the top steps' fixed memory vote | D11.41, D5.9, D11.8 |
| Inferences | [adreno-830/notes/performance-power-observability](../../research/adreno-830/notes/performance-power-observability.md), "Power and efficiency: watts, per-step energy, and the Adreno 750 and 840", under Inferences | nothing new: frames per watt staged as XOD3, the voltage-only top steps as XNL1; the Adreno 750 comparison is UFD2 | D11.6, D11.8 |
| Gaps | [adreno-830/notes/performance-power-observability](../../research/adreno-830/notes/performance-power-observability.md), "Power and efficiency: watts, per-step energy, and the Adreno 750 and 840", under Gaps | UFD14 | O11.9 |
| Cited Findings | [adreno-830/notes/performance-power-observability](../../research/adreno-830/notes/performance-power-observability.md), "DCVS and the power machinery that sets the clock", under Cited Findings | UFD3, UFD4, UFD5, UFD6, UFD7, UFD8, UFL1, UFO2; `mod_percent` is staged as XOD6, `gpu_max_clock` as XJD9 | D11.9, D11.10, D11.48, D11.49, D11.50 |
| Takeaway | [adreno-830/notes/performance-power-observability](../../research/adreno-830/notes/performance-power-observability.md), "Reading the GPU without root over adb", under Takeaway | nothing new: what the shell may read and which tools work without root | D11.11, D11.12, D10.31, D10.34, D11.42 |
| Cited Findings | [adreno-830/notes/performance-power-observability](../../research/adreno-830/notes/performance-power-observability.md), "Reading the GPU without root over adb", under Cited Findings | UFD9, UFD10, UFD11; the node modes are staged as XJD5, Samsung's nodes as HD54, the ship-build trace as XJD3, the S25 Termux reads as XOD6, AGI as XMD3 | D10.30, D10.31, D10.32, D10.33, D10.34, D11.10, D11.11, D11.12 |
| Gaps | [adreno-830/notes/performance-power-observability](../../research/adreno-830/notes/performance-power-observability.md), "Reading the GPU without root over adb", under Gaps | UFD15, UFO1; the shell's reads are O11.2 | O11.2, D10.34 |
| Takeaway | [adreno-830/notes/performance-power-observability](../../research/adreno-830/notes/performance-power-observability.md), "The kit: what it reads now and what it could add", under Takeaway | nothing new: the kit's reads and the proposed additions | B11.1, D11.11 |
| Cited Findings | [adreno-830/notes/performance-power-observability](../../research/adreno-830/notes/performance-power-observability.md), "The kit: what it reads now and what it could add", under Cited Findings | nothing new: `bench.py`'s 5 s sample, doctor's reads, `heat.py`'s reads and the 15 steps are held | D11.11, D11.12, D5.43, D11.3 |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| UFD6 | Same source, `kgsl_pwrscale.c` lines 485–505: when the heat cap (`thermal_pwrlevel`) or the PM QoS cap sits at the lowest GPU step, KGSL drops the GPU's average-bandwidth (AB) vote, "as a last resort to lower CX voltage and to prevent thermal reset"; at any other cap it keeps the vote. | [doc] | src | [adreno-830/notes/performance-power-observability](../../research/adreno-830/notes/performance-power-observability.md), "DCVS and the power machinery that sets the clock", under Cited Findings | link 11; adds to D11.6 and D11.10 |
| UFD8 | Same source, `adreno-gpulist.h` lines 2902–2920 and `adreno_gen8_hwsched_hfi.c` lines 2218–2240: the A830 entries send the GPU's microcontroller a thermal profile, `therm_profile_8_0_0` (`tj_limit` 900, `tskin_limit` 0, sensor limits 1130 and 10 with margins 30 and 20, hysteresis 250, three throttle levels 50, 37 and 20), only when the GMU thermal-mitigation flag is set; its struct is defined in none of `adreno_hfi.h`, `adreno_gen8.h` or `adreno_gen8_hfi.h`, so the units stay unknown (900 reads like 90.0 °C, unconfirmed). | [doc] | src | [adreno-830/notes/performance-power-observability](../../research/adreno-830/notes/performance-power-observability.md), "DCVS and the power machinery that sets the clock", under Cited Findings | link 11; adds to D11.49; the units are UFO2 |
| UFD11 | GameNative pull request 2302, "Session telemetry: GPU and thermal sources on every vendor…", merged 1 Nov 2026 as commit 0352ca8 (confirmed in the note's verification, row 59); per the note its commits add GPU usage on MediaTek and Mali, a bottleneck classifier for CPU, GPU, thermal and capped frame rates, and skin temperature in the 5-minute performance buckets (commit subjects not re-read). | [doc] | repo | [adreno-830/notes/performance-power-observability](../../research/adreno-830/notes/performance-power-observability.md), "Reading the GPU without root over adb", under Cited Findings | link 16; adds to D16.1 (the phone runs 1.4.1, released after it): what GameNative's own run metrics may record |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|
| UFL2 | Qualcomm extractions for A8xx came about every two to three weeks (891.11 on 23 Oct as the horizon note dates it, 891.14 on 6 Nov, 891.17 on 24 Nov: 14 and 18 days apart), so another before the new year is likely, still a community package; it changes nothing for run A, which stays on the system driver. | D12.47, L3.22 | link 12 (D12.47) |

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|
| UFO1 | Whether Qualcomm's driver 512.800.39 exposes `VK_KHR_performance_query` (Turnip never does on KGSL) | `adb shell cmd gpu vkjson` or a Vulkan Hardware Capability Viewer report, with C11.1's reads; expected: absent, as nothing in the notes shows it on a Samsung build | phone, adb | whether any no-root GPU counter path exists on this phone |
| UFO2 | The units of the A830's GMU thermal profile (`tj_limit` 900, sensor limit 1130) | The `hfi_therm_profile_ctrl` definition in another Qualcomm graphics-kernel tree or the Fold 7's own kernel package; expected: tenths of a degree, so 90.0 °C junction | desk | whether the GPU's microcontroller throttles on its own at a junction temperature the phone can reach in play |

## Corrections found

- Power note, benchmark "Inferences": the Fold 7's shortfall does not grow steadily with the test's weight; its own verification (row 02) puts the largest gap at Aztec High on-screen (−36.4 %) and the heaviest test, 4K Aztec High, at −15.3 %. D11.40 already gives 1.8–36.4 %.
- Same section: the sustained Steel Nomad Light floors of 8 Elite phones span 9.05–11.3 fps (the Oppo Find N5's 9.05 left out), not 10.0–11.3 (UFD1).
- Power note, benchmark "Gaps": "GFXBench Manhattan 3.1: no 8 Elite for Galaxy result" is refuted by its verification: the S25 review lists 268 fps against the Xiaomi 15's 308 (staged as XOD4).
- Power note, DCVS "Cited Findings": the "kgsl" cooling device does not cap through PM QoS; it writes `thermal_pwrlevel` directly (verification row 30), as D11.10 already says. The 830 entry's lack of "GMU-based DCVS" proves nothing, as no such flag exists (row 18); the host still decides, as D11.9 says.
- Power note, observability "Cited Findings": AGI's device list does not stop at the Galaxy S21; the page goes on with OPPO and OnePlus phones and says new Android 12 devices are expected to pass (verification row 53).
- Horizon note, section 6 "Inferences": `VK_KHR_shader_maximal_reconvergence` reached Mesa main on 8 Nov 2026, before 26.3.1 (18 Nov); see UFD12.
