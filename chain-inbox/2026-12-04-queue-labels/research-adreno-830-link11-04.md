# research/adreno-830, link 11: the frame-rate vote, and the Adreno 830's silicon from the drivers

> **Slice:** `research-adreno-830-link11-04` · **Prefix:** `UH` · **Sections:** 18 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 1 of 1 data lines (as staged: 23 of 37) (marked `src` or `repo`)

The most useful new fact is about the panel: the stored 1 Dec 2026 log shows Banana Native's runner did send its 30 fps vote again after each new window (UHD3), so the dossier's "does not resend" was wrong, and the inner panel stayed at 120 Hz despite a fresh vote; with the call's change strategy, ONLY_IF_SEAMLESS (UHD1), that leaves two untried levers beside D18.28's (UHL1). On the silicon, most of the notes is already held (D11.1 to D11.52, D12.9, D15.5, D15.6) or staged (Mesa's A830 entry as WSD30 and WID23, the 831 as WID20, the weak N3E and 1,536-ALU sources as XOD15, the 2^39 window as XPD27); what is new is mostly KGSL's feature flags and the AQE's details read again in Qualcomm's KGSL master and the Linux tree (UHD25 to UHD33), Mesa constants read at the pin, the preemption record that holds the whole GMEM (UHD34, UHL6), and a warning that a third-party Turnip with patches 0009 and 0014 would turn the untested native mesh path on by default on this phone (UHD30, UHL5). Vendor and press figures (16-bit rate, Tile Memory Heap's 29 %, 40 % claims, 3 nm, part numbers) could be read only in the notes.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| Takeaway | [adreno-830/notes/platform-vendor-features](../../research/adreno-830/notes/platform-vendor-features.md), "Q5c. Frame rate and refresh: setFrameRate, adaptive refresh rate, Swappy, display timing, present timing", under Takeaway | UHD1, UHD2 | D18.27 (the vote and the panel's returns), D11.28 (display timing; no present wait or timing), D18.28 (DEFAULT and touch boost) |
| Inferences | [adreno-830/notes/platform-vendor-features](../../research/adreno-830/notes/platform-vendor-features.md), "Q5c. Frame rate and refresh: setFrameRate, adaptive refresh rate, Swappy, display timing, present timing", under Inferences | UHL1, UHL2, UHL3 | D11.28 (the property), D7.17 (40 fps needs 120 Hz), D18.28 |
| Gaps | [adreno-830/notes/platform-vendor-features](../../research/adreno-830/notes/platform-vendor-features.md), "Q5c. Frame rate and refresh: setFrameRate, adaptive refresh rate, Swappy, display timing, present timing", under Gaps | UHD3, UHO1 | D7.27 (whether GameNative votes is unread) |
| Gaps | [adreno-830/notes/platform-vendor-features](../../research/adreno-830/notes/platform-vendor-features.md), "Q6. ANGLE on Samsung: can the owner switch an app to it, and would it help?", under Gaps | nothing new: Samsung's ANGLE libraries unknown is D19.48, the test O19.6; no ANGLE measurement was found (absence) | D19.48, O19.6 |
| Summary | [adreno-830/notes/silicon-architecture](../../research/adreno-830/notes/silicon-architecture.md), "Summary" | UHD4, UHD5 (the rest is staged from the sections below) | D11.1, D11.3, D11.7, D11.35, D11.36, D11.39, D11.52, D12.9, D15.6, D12.73 |
| Claims table | [adreno-830/notes/silicon-architecture](../../research/adreno-830/notes/silicon-architecture.md), "Claims table" | UHD6, UHD7, UHD8, UHD9, UHD10, UHD11, UHD12, UHD21 (other rows are staged from their own sections below, or held) | D11.1, D11.2, D11.3, D11.35, D11.36, D11.39, D11.46, D11.47, D11.52, D12.15, D12.20, D12.61, D15.5, D15.6 |
| Table 1. The 830 against its neighbours (from the drivers unless marked) | [adreno-830/notes/silicon-architecture](../../research/adreno-830/notes/silicon-architecture.md), "Table 1. The 830 against its neighbours (from the drivers unless marked)" | UHD13 | D11.35, D11.46 |
| Table 6. Frame-buffer memory traffic per frame (inferred; the assumptions are stated) | [adreno-830/notes/silicon-architecture](../../research/adreno-830/notes/silicon-architecture.md), "Table 6. Frame-buffer memory traffic per frame (inferred; the assumptions are stated)" | UHD14, UHL4 | D11.7 |
| Takeaway | [adreno-830/notes/silicon-architecture](../../research/adreno-830/notes/silicon-architecture.md), "Takeaway" | nothing new: the chip ID and names are D11.1 and D11.46, the FC_AC table D11.3, the part D11.2 | D11.1, D11.2, D11.3, D11.46 |
| Cited Findings | [adreno-830/notes/silicon-architecture](../../research/adreno-830/notes/silicon-architecture.md), "Cited Findings" | UHD15, UHD16, UHD17 (the 831 is staged as WID20; KGSL's firmware names are D11.36's) | D11.1, D11.2, D11.46, D11.47 |
| Takeaway | [adreno-830/notes/silicon-architecture](../../research/adreno-830/notes/silicon-architecture.md), "2. Organization: slices, shader processors, waves, registers, ALUs", under Takeaway | nothing new: staged from the next section (UHD18 to UHD24, UHL7); 64-wide waves are D12.9, waves per SP D11.38, the weak ALU count XOD15 | D12.9, D11.38 |
| Cited Findings | [adreno-830/notes/silicon-architecture](../../research/adreno-830/notes/silicon-architecture.md), "2. Organization: slices, shader processors, waves, registers, ALUs", under Cited Findings | UHD18, UHD19, UHD20, UHD22, UHD23, UHD24, UHL7 | D11.1, D11.38, D12.9, D12.21, D15.5 |
| Gaps | [adreno-830/notes/silicon-architecture](../../research/adreno-830/notes/silicon-architecture.md), "2. Organization: slices, shader processors, waves, registers, ALUs", under Gaps | nothing new: the ALU count's weak source is XOD15 with its test XOO1; fibers_per_sp 4,096 is WID23; the Qualcomm-driver subgroup gap is answered by D11.38 (see Corrections) | D11.38 |
| Cited Findings | [adreno-830/notes/silicon-architecture](../../research/adreno-830/notes/silicon-architecture.md), "3. Command processor, AQE, GMU and power features", under Cited Findings | UHD25, UHD26, UHD27, UHD28, UHD29, UHD30, UHD31, UHD32, UHD33, UHL5 | D11.35, D11.36, D11.50, D12.15 |
| Gaps | [adreno-830/notes/silicon-architecture](../../research/adreno-830/notes/silicon-architecture.md), "3. Command processor, AQE, GMU and power features", under Gaps | nothing new: four things not found in any source (what AQE and CLX stand for; the AQE query, D11.36; Qualcomm's own driver's AQE use) | D11.36 |
| Takeaway | [adreno-830/notes/silicon-architecture](../../research/adreno-830/notes/silicon-architecture.md), "4. Tile rendering: GMEM, FlexRender, concurrent binning, LRZ", under Takeaway | nothing new: 12 MiB and FlexRender are D11.37, 10,032 KiB D11.52, the tile limits WSD30, 1280×720 in one tile UHD4, concurrent binning D12.20 and WTD5 | D11.37, D11.52, D12.20 |
| Inferences | [adreno-830/notes/silicon-architecture](../../research/adreno-830/notes/silicon-architecture.md), "4. Tile rendering: GMEM, FlexRender, concurrent binning, LRZ", under Inferences | UHD34, UHD35, UHL6, UHL8 (the carve-out sum is D11.52's and WTD4's) | D11.52 |
| Takeaway | [adreno-830/notes/silicon-architecture](../../research/adreno-830/notes/silicon-architecture.md), "5. Memory system: UBWC, system cache, DRAM, addresses", under Takeaway | UHD36, UHD37 (the cache slice is D11.39 and D11.48, the 5,300 MHz ceiling D11.7, the 2^39 window XPD27) | D11.7, D11.39, D11.48 |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| UHD1 | Android's three-argument `ANativeWindow_setFrameRate` (API 30), the call Banana Native's runner makes, is the same as `ANativeWindow_setFrameRateWithChangeStrategy` with ONLY_IF_SEAMLESS: "Change the frame rate only if the transition is going to be seamless"; the other strategy, ALWAYS (API 31), changes it "even if the transition is going to be non-seamless". NDK Native Window reference, quoted in the platform fact-check (pv-15). | [doc] | repo | [adreno-830/notes/platform-vendor-features](../../research/adreno-830/notes/platform-vendor-features.md), "Q5c. Frame rate and refresh: setFrameRate, adaptive refresh rate, Swappy, display timing, present timing", under Takeaway | link 18; adds to D18.28 (a lever its routes do not use) and TAD25 (the FIXED_SOURCE vote) |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|
| UHL1 | Besides D18.28's two switches (DEFAULT compatibility, touch boost off), two levers on the vote are untried: the change strategy ALWAYS instead of the three-argument call's ONLY_IF_SEAMLESS, and a vote after every new swapchain (today one follows each new window but not a rotation without one). Android's source supports DEFAULT as the game value but does not show which lever keeps the inner panel at 30 Hz. | UHD1, UHD3, D18.28, D18.27 | link 18 (S18.11) |
| UHL2 | A possible, untested reason for the inner screen's return to 120 Hz: if its 120 to 30 Hz switch is not seamless, an ONLY_IF_SEAMLESS vote leaves it at 120. The first inner swapchains read 30 Hz, so this explains at most part of it. | UHD1, UHD3, D18.27 | link 18 |
| UHL5 | A third-party Turnip carrying patches 0009 and 0014 would run the native mesh path by default on the Fold 7, never tested on an 830, through the 830's AQE firmware (`gen80000_aqe.fw`, not the 840's `gen80200_aqe.fw`), which nothing read shows accepts the mesh packet; the patch itself says a missing AQE path hangs the GPU. Such a build is not for this phone without `TU_EXPERIMENTAL` set to leave `mesh_native` out. | UHD30, UHD31, D12.15, D11.36 | link 12 (B12.6) |

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|
| UHO1 | The panel rate a 20 fps vote produces: 20, 40, 60 or 120 Hz. Expected: 60 or 120 Hz, as 20 Hz is not among the modes `f7 doctor` read (D7.26). | One cool session with Ocarina capped at 20, Developer options › Show refresh rate on, reading Banana Native's pace lines' panel value | phone | Whether a 20 cap is shown on an even grid (D18.28's note that 20 does not divide a 30 Hz panel) |

## Corrections found

- The platform note's gap "Line 1479 logs 'window frame rate 30 fps' right after the new swapchain, while the dossier reads the code as not resending; which is right was not checked" is settled: the log line marks a send (patch 0010's `if (fps == g_fps_set) return;` before it), so the runner re-sent the vote after each new window, and the build-3 dossier's H10 ("does not resend the rate after a swapchain is recreated") is wrong for new windows (UHD3; the platform fact-check's pv-74 says the same).
- The silicon note's gap "Whether Qualcomm's own driver 512.800.39 reports subgroup sizes up to 128 on the 830 was not checked" is answered by the phone's 1 Dec 2026 log, line 164: "subgroups 64 (64-64)" (D11.38).
- The silicon note's list of what the 840's `gen8_2_0` adds (GMU_BASED_DCVS, DEFER_GMEM_ALLOC, GMU_MINBW, DCVS_PROFILE) is short by TSENSE_DYNAMIC_PERIOD in KGSL master as read on 4 Dec 2026, and that entry has no L3_VOTE (UHD26).
