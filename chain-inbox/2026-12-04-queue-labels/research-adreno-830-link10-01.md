# research/adreno-830, link 10: the horizon, benchmarks and power, and the platform features note

> **Slice:** `research-adreno-830-link10-01` · **Prefix:** `UL` · **Sections:** 20 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 1 of 1 data lines (as staged: 19 of 23) (marked `src` or `repo`)

The most important finding is newer than the notes: VKD3D-Proton's tag v3.2 now exists (its changelog at that ref was opened on 4 Dec 2026), with descriptor heaps on by default and a per-sample shading fix that "massively improved performance on Turnip in some edge cases", where the horizon note of 3 Dec still gave 3.2 "no date". Most of these 20 sections restate facts the chain already holds (links 10, 11, 18 and 19 took the platform note and the horizon in on 3 Dec) or that the earlier slice UE staged from the horizon's Claims. What is new here: the Notebookcheck short-run scores of the Fold 7 review unit, the Galaxy S25 Ultra and the Honor Magic7 Pro (read again in the performance fact-check), the 8 Elite tuner's GPU step list, Android API facts on frame-rate strategy, producer throttling, ADPF and the game category, and the one transitional swapchain after the 1 Dec unfold (read in the stored log). Four lines could be checked only in the notes.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| Forward look, to about March 2027 | [adreno-830/notes/horizon](../../research/adreno-830/notes/horizon.md), "Forward look, to about March 2027" | ULD1, ULD2, ULD3, ULL2; the other rows restate chain lines or UE's staged Claims (Mesa dates UED28, A850/A845 and Qualcomm's CI UED20, UED21, QPR3 UED27, One UI 9.5 and 10 UED24, the 891.x cadence UED5) | D11.15, D11.34, D12.54, D13.21, D16.3, D18.3, L10.5 |
| Cited Findings | [adreno-830/notes/horizon](../../research/adreno-830/notes/horizon.md), "2. Samsung: One UI 9, One UI 9.5 and the newest Fold 7 firmware", under Cited Findings | ULD4, ULD5, ULD6; the November builds' notes are UED22, the Game Booster swipe UED23, the One UI 9.5 and 10 dates UED24; the beta testers' download size has no bearing here | D10.4, D10.40, D10.41, D11.15, D11.29, D11.31 |
| Inferences | [adreno-830/notes/horizon](../../research/adreno-830/notes/horizon.md), "2. Samsung: One UI 9, One UI 9.5 and the newest Fold 7 firmware", under Inferences | nothing new: the seven presentation extensions are D11.29 and D11.31, the Wi-Fi risk to wireless measuring is L10.21 | D11.29, D11.31, L10.21 |
| Gaps | [adreno-830/notes/horizon](../../research/adreno-830/notes/horizon.md), "2. Samsung: One UI 9, One UI 9.5 and the newest Fold 7 firmware", under Gaps | nothing new: absences; which build .39 is was answered (4316f069ec, not in FauxVkDB) | D11.14, D11.17, D10.40 |
| Inferences | [adreno-830/notes/horizon](../../research/adreno-830/notes/horizon.md), "3. Google and Android 17: graphics changes, QPR3 and the custom-driver crash", under Inferences | nothing new: the crash pinned to QPR3 Beta 4 and Samsung's builds without it are L10.5, D7.29 and UED25; see Corrections for Banana Native | L10.5, D7.29, D18.18 |
| Gaps | [adreno-830/notes/horizon](../../research/adreno-830/notes/horizon.md), "3. Google and Android 17: graphics changes, QPR3 and the custom-driver crash", under Gaps | nothing new: no graphics change found in QPR3 and no Samsung statement (absences) | L10.5 |
| Contradictions with the repository | [adreno-830/notes/horizon](../../research/adreno-830/notes/horizon.md), "Contradictions with the repository" | nothing new: each item is a chain line or a UE line (Mesa calendar UED28, QPR3 UED25, 891.7's dates UED5) | D11.29, D11.31, D16.5, D16.3, D11.15, D11.34 |
| Cited Findings | [adreno-830/notes/performance-power-observability](../../research/adreno-830/notes/performance-power-observability.md), "Cited Findings" | ULD7, ULD8, ULD9, ULD10, ULL1; Wild Life Extreme (Unlimited) scores are XMD1, Aztec Normal offscreen XOD3, the stress loops D11.40 and TSD33, Digital Trends' run D5.9, the S25's Burnout overheat TND9 | D11.40, D11.45, D5.9 |
| Cited Findings | [adreno-830/notes/performance-power-observability](../../research/adreno-830/notes/performance-power-observability.md), "Power and efficiency: watts, per-step energy, and the Adreno 750 and 840", under Cited Findings | ULD11, ULD12; the GFXBench watts are D11.41 and XOD3, load watts TND8, Geekerwan's and Beebom's game watts XOD2, the 17 W CPU figure GD71 | D11.41 |
| Gaps | [adreno-830/notes/performance-power-observability](../../research/adreno-830/notes/performance-power-observability.md), "DCVS and the power machinery that sets the clock", under Gaps | nothing new: TrustZone's thresholds, the Fold 7's own device tree and Samsung's governor are open items or lines already | D11.9, D11.10, O11.10 |
| Inferences | [adreno-830/notes/performance-power-observability](../../research/adreno-830/notes/performance-power-observability.md), "Reading the GPU without root over adb", under Inferences | nothing new: app reads of gpuclk, the one-second busy window, gpu_clock_stats, FrameTimeline and AGI are chain lines or staged (XMD3, XOD1) | D11.10, D11.11, D11.12, C11.5, D10.34 |
| Summary (most useful first) | [adreno-830/notes/platform-vendor-features](../../research/adreno-830/notes/platform-vendor-features.md), "Summary (most useful first)" | ULD13, ULD14, ULD15; the rest restates chain lines | D18.41, L19.7, D18.27, D18.28, D7.28, D18.29, D7.27, D10.37, D19.48, TAD26, S11.4, D11.44, D19.24, D5.47, D5.45, D12.51, D11.28, C11.9 |
| Inferences | [adreno-830/notes/platform-vendor-features](../../research/adreno-830/notes/platform-vendor-features.md), "Q2. AFME on the 8 Elite: version, who can turn it on, does Samsung use it", under Inferences | nothing new: AFME needs Samsung to switch it on (S11.3); the 2.0 against 2.1 difference is staged from the contradictions (UMD1) | S11.3, D11.44 |
| Gaps | [adreno-830/notes/platform-vendor-features](../../research/adreno-830/notes/platform-vendor-features.md), "Q2. AFME on the 8 Elite: version, who can turn it on, does Samsung use it", under Gaps | nothing new: absences; Samsung's undocumented frame booster is YAD32 | S11.3, D19.24 |
| Takeaway | [adreno-830/notes/platform-vendor-features](../../research/adreno-830/notes/platform-vendor-features.md), "Q5a. ADPF: hint sessions, GPU work duration, CPU and GPU headroom", under Takeaway | nothing new: hint sessions with GPU time (TAD26, D18.30), the headroom query (TMD2, O11.12) | D18.30, O11.12, B11.6 |
| Cited Findings | [adreno-830/notes/platform-vendor-features](../../research/adreno-830/notes/platform-vendor-features.md), "Q5a. ADPF: hint sessions, GPU work duration, CPU and GPU headroom", under Cited Findings | ULD16, ULD17; the log's feature line is TAD26, the Tab S8 Ultra's TSD46, the headroom query TMD2 | D18.30, O11.12 |
| Takeaway | [adreno-830/notes/platform-vendor-features](../../research/adreno-830/notes/platform-vendor-features.md), "Q5b. The Game Mode API and adb shell cmd game", under Takeaway | nothing new: the commands, the game category and the One UI 7 downscale are chain lines | D7.28, D10.35, D10.36, D18.29 |
| Gaps | [adreno-830/notes/platform-vendor-features](../../research/adreno-830/notes/platform-vendor-features.md), "Q5b. The Game Mode API and adb shell cmd game", under Gaps | nothing new: untested items; the flag is D7.27's "Samsung's value is unread"; the Gaming Hub question is staged as UMO3 | D7.27, O11.4 |
| Takeaway | [adreno-830/notes/platform-vendor-features](../../research/adreno-830/notes/platform-vendor-features.md), "Q6. ANGLE on Samsung: can the owner switch an app to it, and would it help?", under Takeaway | nothing new: the ANGLE switch and the per-app route | D10.37, S10.10, D19.48, C19.7 |
| Claims table | [adreno-830/notes/platform-vendor-features](../../research/adreno-830/notes/platform-vendor-features.md), "Claims table" | ULD13 to ULD17 (pv-17, pv-61, pv-54, pv-10 to pv-12, pv-75), ULD18 (pv-72), ULD19 (pv-25), ULD20 (pv-31), ULD21 (pv-44), ULD22 (pv-07), ULD23 (pv-40); the other rows are chain lines or staged | D11.13, D11.20, D11.28, D18.41, D18.27, D18.30, D7.27, D7.28, D10.35, D10.36, D10.37, D19.21, D19.23, D19.24, D19.48, D19.56, D12.51, S12.14, S11.4, D11.44, D5.45, D5.47, D10.24, C19.7, L19.16 |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| ULD1 | VKD3D-Proton's tag v3.2 exists: its `CHANGELOG.md` at ref `v3.2` (raw file of HansKristian-Work/vkd3d-proton, opened 4 Dec 2026; release date not readable from here) opens with "## 3.2": "Descriptor heap now default … across the board", the old descriptor-buffer path kept "behind a `VKD3D_CONFIG=no_descriptor_heap` flag", descriptor-heap robustness on by default, and the dxil-spirv control-flow structurizer "completely rewritten". The horizon note of 3 Dec gave 3.2 "no date". | [doc] | src | [adreno-830/notes/horizon](../../research/adreno-830/notes/horizon.md), "Forward look, to about March 2027" | link 15; adds to D15.26 (3.1 as the last "stable" release) and answers part of O15.3 (a build with the flipped heap default now exists; whether GameNative offers it is unread); contradicts the forward look's "no date" (newer) |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|

## Corrections found

- The horizon note's forward look (3 Dec) gives VKD3D-Proton 3.2 "no date"; its tag v3.2 existed when it was read on 4 Dec 2026 (ULD1). Its release date was not readable from this container.
- The horizon note's forward look says that on a build with Google's linker change "Banana Native may fail at start" (from horizon-58: it bundles libadrenotools). The chain's D18.18 reads Banana Native's code as loading libadrenotools only for a custom driver, so the system driver never loads it; the note's inference holds for apps whose library runs the bypass at load, such as GameNative 1.4.1 (L10.5).
- The horizon note's Cited Findings credit Beta 2's "ZZKU … 1,498.58 MB" sentence to SamMobile; the fact-check finds it on SammyFans' updated page, SamMobile giving only the date. The "minor update" quote is AndroidHeadlines' of 9 Nov, from a tipster.
- The horizon note's Cited Findings quote Unfite naming the November build "CZK1"; Samsung's own page names it F966U1UESECZK2 (D10.4).
- The platform note's summary (item 6) and its Q2 section quote the "additional fee" sentence from the brief's Rev D; the fact-check finds it only in Rev A (ULD15).
- The performance note gives the S25 Ultra's Wild Life Extreme stress stability as 50.6 %; the fact-check reads 52.3 %, with 50.6 % its Steel Nomad Light figure (ULD8; D11.45 already has 52.3 %).
