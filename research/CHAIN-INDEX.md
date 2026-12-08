# Chain index: research

Written by `python3 kit/f7.py chain index --write`; do not edit by hand. It maps this folder's research onto the chain of thought (`chain/`): for each file its sections and the chain lines that cite them. "not cited yet" marks a section no line cites, itself, above it or inside it: what is left to check and fold in (a fact may still be in the chain through another section or file). Look a line up with `python3 kit/f7.py chain show ID`; read a cited section with `chain read ID`; list a file's lines with `chain sources FILE [SECTION]`.

- Files: 14; cited by the chain: 13; not cited: 1.
- Sections: 251; in the chain: 179; not cited yet: 72.
- The same list for a program, `CHAIN-QUEUE.json` (`python3 kit/f7.py chain queue research`): 8 ready to fold in, 57 need a label first, 7 hold nothing to fold in.
- Labels: [F7] this phone's own logs, [8E] another Snapdragon 8 Elite device, [other] other hardware, [doc] source or documentation, [vendor], [report], [inferred], [lead].
- This index covers the files directly in this folder; each subfolder has its own.

## Files no chain line cites

- `09-gemini-fact-check-of-report-08.md`: Report 09 (Gemini): Fact-check of report 08

## Files

### 01-windows-pc-games-on-galaxy-z-fold-7.md

- **Title:** Running Windows PC Games on a Galaxy Z Fold 7: Recompile, Translate, Emulate or Stream? (GTA V, GTA VI, "NFL Street 2026")
- **Labels used:** none
- **Cited as a whole by:** D1.2

| Section | Chain lines |
|---|---|
| TL;DR | (the file as a whole) |
| Key Findings | (the file as a whole) |
| · Verdict per game | (the file as a whole) |
| · Comparison of approaches | (the file as a whole) |
| Details | (inside it) |
| · 1. Status of each game (verified late November 2026) | D1.3, D1.4, D1.12, D1.16 |
| · 2. Can a closed-source x86-64 Windows game be "recompiled" into an ARM64 APK? | D1.18 |
| · 3. Winlator-style compatibility layers in late 2026 | D1.6 |
| · 4. Real-world GTA V performance on Snapdragon 8 Elite phones | D1.8 |
| · 5. "Massively downgrading": what you can and can't cut | (the file as a whole) |
| · 6. Galaxy Z Fold 7 specifics (verified) | (the file as a whole) |
| · 7. Alternatives that are usually better | D1.20, D1.29, M1.4 |
| Recommendations | D1.20 |
| · Step-by-step "best route" for GTA V on a Galaxy Z Fold 7 (GameNative, most aggressive downgrade) | (by its parent section) |
| · For GTA VI | (by its parent section) |
| · For "NFL Street" | (by its parent section) |
| · For this repository (ClockworkBlack/Compiler) | (by its parent section) |
| Caveats | (the file as a whole) |
| Sources | (the file as a whole) |

### 02-cutting-edge-fixes-build-vs-use-roadmap.md

- **Title:** Fold 7 PC & Console Gaming — Round 2: Cutting-Edge Fixes, Build-vs-Use Verdict and Roadmap
- **Labels used:** [other] [inferred]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| TL;DR | D1.22 |
| 1. Bottom line: the best current stack | D1.4, D1.7 |
| 2. Adreno 830 driver: state of the art | (inside it) |
| · 2.1 Upstream Mesa (Turnip) | D1.6 |
| · 2.2 Community Turnip builds (A8xx), November 2026 | **not cited yet** |
| · 2.3 Qualcomm's proprietary driver | D1.26 |
| · 2.4 Wrappers and architectures | **not cited yet** |
| · 2.5 OEM differences (Samsung) | **not cited yet** |
| · 2.6 Recommended driver order for the Fold 7 | **not cited yet** |
| · 2.7 What you could build or contribute (drivers) | **not cited yet** |
| 3. Reliability playbook (the one-in-three failure rate) | (inside it) |
| · 3.1 Failure modes → causes → fixes | D1.24 |
| · 3.2 Best-known GTA V configuration (adapt to Fold 7) | D1.9 |
| · 3.3 Why do the Magic V5 (83%) and S25 Edge (90%) beat the Fold 7 (67%) and S25 Ultra (62%)? | **not cited yet** |
| · 3.4 Thermal management | **not cited yet** |
| · 3.5 Test matrix to work through | **not cited yet** |
| 4. CPU translation ("translation of the simulation") | **not cited yet** |
| · 4.1 State of the art (late 2026) | **not cited yet** |
| · 4.2 ARM64EC | **not cited yet** |
| · 4.3 Memory ordering (TSO) | **not cited yet** |
| · 4.4 Persistent caches / ahead-of-time translation | **not cited yet** |
| · 4.5 Android-side tuning without root | **not cited yet** |
| · 4.6 Game-side CPU load | **not cited yet** |
| · 4.7 Realistic ceiling | **not cited yet** |
| 5. NFL Street Reborn on the Fold 7 | (inside it) |
| · 5.1 What Reborn v3.0 is (official sources) | D1.16, D1.27 |
| · 5.2 Android status | D1.27 |
| · 5.3 Step-by-step (✅ verified by a source · ⚠️ unverified) | **not cited yet** |
| · 5.4 Fallbacks | D1.27 |
| 6. Build vs. use: the verdict | (inside it) |
| · 6.1 Survey of the cutting edge | D1.17 |
| · 6.2 The hybrid idea: profile-guided ahead-of-time translation on top of FEX | D1.22 |
| · 6.3 Comparison | D1.22 |
| 7. Ranked build roadmap | D1.19, D1.23 |
| · Harness sketch (Rank 1) | (by its parent section) |
| 8. Risks, legal notes and open questions | (inside it) |
| · 8.1 Legal landscape (general information, not legal advice) | D1.18, D1.26 |
| · 8.2 Open questions (could not be verified) | **not cited yet** |
| Sources | **not cited yet** |

### 03-running-recompiled-ports-and-open-questions.md

- **Title:** Report 03: Running Recompiled PC Ports on the Galaxy Z Fold 7, and Closing the Open Questions
- **Labels used:** none
- **Cited as a whole by:** D1.5, D1.15, D4.41

| Section | Chain lines |
|---|---|
| 1. Bottom line | D1.29, D2.17 |
| · Best path per category | (by its parent section) |
| · Short answers to B1–B14 | (by its parent section) |
| 2. Running recompiled games | (inside it) |
| · 2.1 Inventory (released ports, late November 2026) | D2.2, D2.6 |
| · 2.2 Comparing the four runtime paths | (the file as a whole) |
| · 2.3 Path 1 details: Windows x64 port inside GameNative | D2.12 |
| · 2.4 Path 2: Windows ARM64 builds | (the file as a whole) |
| · 2.5 Path 3: Linux ARM64 builds on Android | (the file as a whole) |
| · 2.6 Path 4: native Android APKs: trust and file handling | (the file as a whole) |
| · 2.7 Legal notes (general information, not legal advice) | D2.21 |
| · 2.8 Per-port guides for the Fold 7 (V = verified from a primary source, U = unverified) | (the file as a whole) |
| 3. Pending questions B1–B14 | (inside it) |
| · B1. Qualcomm driver on the Fold 7 | (the file as a whole) |
| · B2. Mesa MR !46551 | (the file as a whole) |
| · B3. Controlled GTA V run on Fold 7 | (the file as a whole) |
| · B4. Box64 vs FEX head-to-head | (the file as a whole) |
| · B5. Oryon features and TSO | (the file as a whole) |
| · B6. NFL Street Reborn 3.0 and its Dolphin fork | D1.16 |
| · B7. Device reliability spread in GameNative data | (the file as a whole) |
| · B8. Samsung throttling, coolers, bypass charging | (the file as a whole) |
| · B9. Steam GTA V Legacy in GameNative | D2.18 |
| · B10. CPU topology and pinning | (the file as a whole) |
| · B11. Dolphin for Android on the A830 | (the file as a whole) |
| · B12. Licences | (the file as a whole) |
| · B13. Status re-checks | D1.29 |
| · B14. Translation caches | (the file as a whole) |
| 4. Designs | (inside it) |
| · 4.1 Runtime-selection architecture | (the file as a whole) |
| · 4.2 Extended harness | D2.20 |
| · 4.3 Updated roadmap | (the file as a whole) |
| 5. Remaining open questions and risks | (the file as a whole) |
| Sources | (the file as a whole) |

### 04-native-arm64-builds-vs-avx-translation.md

- **Title:** Report 04: Getting past AVX-to-NEON translation for recompiled ports on the Galaxy Z Fold 7
- **Labels used:** none
- **Cited as a whole by:** D2.3, D2.8, D2.10, D2.13

| Section | Chain lines |
|---|---|
| TL;DR | D2.1, D2.2, D2.7 |
| Key Findings | (by its parent section) |
| · 1. How big is the problem? (characterisation) | (by its parent section) |
| · 2. How the translators implement AVX on a NEON-only host | (by its parent section) |
| · 3. Avoiding translation: the forms native ARM64 builds can take | (by its parent section) |
| Options compared | (by its parent section) |
| The recommended build (native Android APK) | (by its parent section) |
| Translator work | (by its parent section) |
| Measurement plan (experiment E-A4, Fold 7) | D2.26 |
| Roadmap, hygiene and legal notes | (by its parent section) |
| Caveats | (by its parent section) |
| Sources | (by its parent section) |

### 05-day-one-system-for-new-recompilations.md

- **Title:** Report 05: A Long-Term, Day-One System for Running New Recompilations on the Galaxy Z Fold 7
- **Labels used:** none
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| TL;DR | D2.3, D2.6, D2.14 |
| 1. Bottom line: the recommended ladder | D2.5 |
| 2. The Ocarina of Time recompile: what it actually is | (inside it) |
| · 2.1 The premise, corrected | **not cited yet** |
| · 2.2 OoT: Recompiled (N64), the N64Recomp worked example | D2.29 |
| · 2.3 The Switch 2 remake recompiles | D2.15, D2.16 |
| 3. The release landscape: what a new recompile ships | (inside it) |
| · 3.1 Build-artifact survey | D2.4 |
| · 3.2 Upstream Android status of shared components | **not cited yet** |
| · 3.3 Day-one expectation for a recompile released next month (estimate) | **not cited yet** |
| 4. Option-by-option evaluation | D2.2, D2.12, D2.13 |
| · 4a. Windows ARM64 / ARM64EC builds in ARM64EC Wine (deepest analysis) | D2.22, M2.1 |
| · 4b. Porting upstream to Android yourself (NDK + SDL + RT64 Vulkan / ReXGlue) | (by its parent section) |
| · 4c. Installing existing native APKs | (by its parent section) |
| · 4d. Linux ARM64 builds in Termux:X11 + Turnip | D2.25 |
| · 4e. Baseline: the Windows x64 build in GameNative (FEX/Box64) | D2.30 |
| · 4f. Anything newer or better | (by its parent section) |
| · 4g. Summary comparison | (by its parent section) |
| 5. Graphics compatibility across paths | D2.31 |
| 6. The tool: architecture, components and roadmap | (inside it) |
| · 6.1 Pipeline | **not cited yet** |
| · 6.2 Manifest extension (compiler/manifest@2, backward-compatible with @1) | D2.32 |
| · 6.3 Components and licences | **not cited yet** |
| · 6.4 Phased roadmap (effort estimates are inferences) | **not cited yet** |
| · 6.5 Walk-through: OoT: Recompiled v0.6.2 through the tool | D2.32 |
| 7. Measurement plan | **not cited yet** |
| 8. Legal and repository hygiene, and open questions | D2.21 |
| Sources | **not cited yet** |

### 06-switch-2-games-natively-alongside-windows-stack.md

- **Title:** Report 06: Running Switch 2 Games Natively on the Galaxy Z Fold 7 Alongside the Windows Stack
- **Labels used:** none
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| TL;DR | D3.1, D3.2 |
| 1. Bottom line | D3.3, D3.5, D3.7 |
| 2. The Android routes in depth | (inside it) |
| · 2.1 Comparison table | D3.4, D3.12, D18.7 |
| · 2.2 Notes per route | D3.10, D3.11, D3.17 |
| · 2.3 Ranking for the Fold 7 | **not cited yet** |
| 3. Why it is slow and what fixes it | (inside it) |
| · 3.1 Bottlenecks (Ocarina remake on Adreno 830) | D3.8, D3.9, D3.14 |
| · 3.2 Mesh shaders on Adreno 8xx | D3.15 |
| · 3.3 Upscaling and frame generation | D3.13 |
| · 3.4 Memory on 12 GB vs 16 GB | **not cited yet** |
| · 3.5 Expected frame rates on a Fold 7 (Kokiri Forest) | **not cited yet** |
| 4. All approaches compared (a–g) | **not cited yet** |
| 5. What to build (ranked) | **not cited yet** |
| 6. One system for everything | (inside it) |
| · 6.1 Architecture changes to report 05's tool | **not cited yet** |
| · 6.2 Coexistence checklist (Fold 7) | D3.16 |
| · 6.3 Manifest example | **not cited yet** |
| · 6.4 GTA V regression check (after the Switch-side set-up) | **not cited yet** |
| 7. Measurement plan (Fold 7) | **not cited yet** |
| 8. Legal and repository hygiene (general information, not legal advice) | D18.40 |
| · Open questions | (by its parent section) |
| Sources | **not cited yet** |

### 07-closing-open-challenges-banana-anka.md

- **Title:** Report 07: Closing the Open Challenges for Banana Native and Anka Native on the Galaxy Z Fold 7
- **Labels used:** none
- **Cited as a whole by:** D3.18

| Section | Chain lines |
|---|---|
| 1. Bottom line | D3.1, D3.4, D3.9, D3.11, D4.5 |
| 2. Status board | D3.10, D3.14, D3.17 |
| 3. Deep dives | (inside it) |
| · 3.1 Geometry and mesh shaders | D3.8, D3.15, D6.2 |
| · 3.2 Driver path | D3.7, D18.17 |
| · 3.3 Memory on 12 GB | (the file as a whole) |
| · 3.4 Shaders, pipelines and Prepare | D3.12 |
| · 3.5 Thermals, pacing and game speed | (the file as a whole) |
| · 3.6 Frame generation and upscaling | D3.13 |
| · 3.7 Stability, trust and maintenance | (the file as a whole) |
| · 3.8 Fold 7 specifics | (the file as a whole) |
| 4. Build specifications | (the file as a whole) |
| · 4.1 Anka exported-alias memory (top priority) | (the file as a whole) |
| · 4.2 Prepare farm | (the file as a whole) |
| · 4.3 Per-driver prewarm service | (the file as a whole) |
| · 4.4 Mesh dispatch merge and static cache | (the file as a whole) |
| · 4.5 CI hardening | (the file as a whole) |
| 5. Roadmap | (the file as a whole) |
| 6. Measurement plan updates (Fold 7) | (the file as a whole) |
| 7. Secondary reading: a game-specific Android recompile APK | D3.5 |
| 8. Risks, hygiene and open questions | (the file as a whole) |
| Sources | (the file as a whole) |

### 08-claude-build-plan-fold7-runtime-layer.md

- **Title:** Report 08 (Claude): The Build Plan for a Fold 7 Translation and Runtime Layer
- **Labels used:** [F7] [doc]
- **Cited as a whole by:** D4.41

| Section | Chain lines |
|---|---|
| TL;DR | (by its parent section) |
| 1. What is new since reports 01–07 | (by its parent section) |
| 2. Architecture decision | (by its parent section) |
| · 2.1 Options compared | D4.8, D4.38 |
| · 2.2 F7RK component map | (by its parent section) |
| 3. Build specifications | D1.27, D4.9 |
| 4. Per-game answers (SM-F966U1, 12 GB and 16 GB) | (by its parent section) |
| · 4.1 GTA V (Legacy, story mode) | (by its parent section) |
| · 4.2 Ocarina of Time — Switch 2 remake | (by its parent section) |
| · 4.3 NFL Street Reborn | (by its parent section) |
| 5. Roadmap | (by its parent section) |
| 6. Measurement plan (no root) | (by its parent section) |
| 7. Corrections to reports 01–07 | (by its parent section) |
| 8. Risk register | (by its parent section) |
| 9. Legal and hygiene notes | (by its parent section) |
| 10. Open questions | (by its parent section) |
| Sources | (by its parent section) |

### 09-gemini-fact-check-of-report-08.md

- **Title:** Report 09 (Gemini): Fact-check of report 08
- **Labels used:** none
- **Cited as a whole by:** no line

### 10-gemini-fact-check-of-research-archive.md

- **Title:** Report 10 (Gemini): Fact-check of the Compiler research archive
- **Labels used:** none
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| Hardware, Silicon, and OS Constraints Audit on SM-F966U1 | **not cited yet** |
| · 1. Oryon V2 CPU Microarchitecture: ARMv8.7-A Without SVE or SVE2 | **not cited yet** |
| · 2. Permanent Non-Root Lockdown and Android 16 Userspace Rules | **not cited yet** |
| · 3. Unified Memory Split (12 GB vs. 16 GB SKUs) and the 4.2 mm Thermal Envelope | **not cited yet** |
| Workload-Specific Execution Blueprints for the Three Flagship Titles | **not cited yet** |
| · 1. Ocarina of Time (Switch 2 Remake — Title ID 0400486024DEC000) | **not cited yet** |
| · 2. NFL Street Reborn (GameCube GN7E69 Overhaul Mod) | **not cited yet** |
| · 3. Grand Theft Auto V (Legacy DX11 vs. Enhanced DX12) | **not cited yet** |
| Engineering the Bleeding-Edge Windows and Graphics Stack on SM-F966U1 | (inside it) |
| · 1. Bionic Proton 11 ARM64X and FEXCore 2611 vs. Legacy PRoot/glibc | **not cited yet** |
| · 2. Rootless Synchronization and Fastpath PRoot for Linux Binaries | **not cited yet** |
| · 3. Custom Adreno 830 Mesa Turnip Driver via libadrenotools | **not cited yet** |
| · 4. Zero-Copy Foldable Display Pipeline and Hinge Continuity | D4.40 |
| Day-One System for Console Static Recompilations: RecompForge-ARM64 | **not cited yet** |
| Master Build vs. Patch vs. Use Matrix and Implementation Roadmap | **not cited yet** |
| · Sequential Execution Roadmap | **not cited yet** |
| Works cited | **not cited yet** |

### 11-claude-fact-check-of-gemini-f7rk-unified.md

- **Title:** Report 11 (Claude): fact-check of Gemini's F7RK-Unified document and reconciled build plan
- **Labels used:** none
- **Cited as a whole by:** D4.2, D4.5, D4.10, D4.11

| Section | Chain lines |
|---|---|
| 1. Bottom line | D4.6, D4.14, D4.16 |
| 2. Scorecard | (the file as a whole) |
| 3. Claim-by-claim table | D2.27, D10.55 |
| 4. The document's errors, and what it got right | D4.1 |
| · Errors | (by its parent section) |
| · What it got right that our reports missed or got wrong | (by its parent section) |
| · Report 08 items now out of date | (by its parent section) |
| 5. Architecture decision | D4.12, D4.23 |
| 6. Ranked build list | D4.15 |
| 7. What not to build | D4.40 |
| 8. Honest sustained targets (bare 16 GB SM-F966U1, 20–30 min) | (the file as a whole) |
| 9. No-root day-one measurement plan | (the file as a whole) |
| 10. Risk register and 30/60/90-day roadmap | D4.42 |
| 11. Corrections log lines | (the file as a whole) |
| 12. Sources with dates | (the file as a whole) |

### README.md

- **Title:** Research index
- **Labels used:** none
- **Cited as a whole by:** D4.3

| Section | Chain lines |
|---|---|
| Newest first | (the file as a whole) |
| Device runs and operational notes (outside this folder) | (the file as a whole) |

### STALE-FIXED.md

- **Title:** Stale statements fixed: what newer work overturned, and where it was corrected
- **Labels used:** [F7] [8E] [other] [doc] [report] [inferred] [lead]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| Stale statements fixed on 8 December 2026: the Gemini round on platform rules and tracing (report 15) | **not cited yet** |
| Stale statements fixed on 8 December 2026: the research folded in (step 5) | **not cited yet** |
| Stale statements fixed on 8 December 2026: the 3 Dec audit's fix queue | **not cited yet** |
| Stale statements fixed on 8 December 2026: the source pool's digest of 4–7 December | **not cited yet** |
| Stale statements fixed on 8 December 2026: error bars, and the branches merged on 4 December | **not cited yet** |
| Stale statements fixed on 8 December 2026: the phone's runs of 3–4 December | **not cited yet** |
| Privacy | **not cited yet** |
| Stale statements fixed on 4 December 2026: a freeze fails the floor verdict | **not cited yet** |
| Stale statements fixed on 3 December 2026 (night) by the audit of 3 Dec | **not cited yet** |
| Stale statements fixed on 3 December 2026: the kit's tests on Windows | **not cited yet** |
| Stale statements fixed on 3 December 2026 (evening) by the chain's round 4 and stale pass 5 | **not cited yet** |
| Stale statements fixed on 3 December 2026 by the chain's fold-ins and the exam | **not cited yet** |
| Stale statements fixed on 3 December 2026 by the research-track check | D16.7 |
| Stale statements fixed on 3 December 2026 by the desk reads of the chain's open items | **not cited yet** |
| Stale statements fixed on 3 December 2026 by the chain's source check | **not cited yet** |
| Stale statements fixed on 2 December 2026, and by the research tracks of 2–3 December | **not cited yet** |

### STATE.md

- **Title:** Current state: what is true now, what is done, what is open
- **Labels used:** [report] [inferred]
- **Cited as a whole by:** no line

| Section | Chain lines |
|---|---|
| The phone (from its own logs) | D1.1, D1.13, D5.38, D5.39, D5.42, D7.26, D10.1, D10.14, D10.18, D11.12, D16.1, D17.31, D18.5, D19.1 |
| The GPU and its drivers (report research/adreno-830/, 3 Dec; nothing new measured on the phone) | **not cited yet** |
| Each game | D6.25 |
| Fixes, and whether they work | D13.44, D16.2, D16.35, D17.36 |
| Decisions already made (do not reopen without new evidence) | **not cited yet** |
| Open items, in order | **not cited yet** |
| Stale statements fixed | **not cited yet** |
| Housekeeping | **not cited yet** |
