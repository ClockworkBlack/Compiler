# research/adreno-830, link 11: the emulator note's claims and the horizon note's news sweep

> **Slice:** `research-adreno-830-link11-01` · **Prefix:** `UE` · **Sections:** 18 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 4 of 5 data lines (as staged: 28 of 39) (marked `src` or `repo`)

The two notes' claim tables are mostly in the chain already (link 19 holds the Dolphin core, links 10–16 the firmware, Mesa, FEX, VKD3D-Proton and GameNative news); this slice stages the rest. The most useful new facts: Vulkan 1.4.370 came out on 4 Dec 2026 (D11.26 still says 1.4.369), and PPSSPP's own code contradicts the emulator note twice (Qualcomm on Android 11 and later is rated FAST, and since 2 Dec master has an Adreno 7xx–8xx workaround on Qualcomm's driver). Mesa's 26.3.x calendar, 26.3.0's Qualcomm and RDR2 lines and 26.3.1's Turnip lines were re-read in the pinned Mesa tree; most other lines rest on the notes' fact-check files, which quote their pages with dates. The handheld and forum reports (ATN, DroidDeck, Azkali, gamegpu, gamehelptech) could not be opened here and stay `report`; two are leads.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| Claim ids and cross-references | [adreno-830/notes/README](../../research/adreno-830/notes/README.md), "Claim ids and cross-references" | nothing new: how the notes number their claims (method only) | — |
| Claims | [adreno-830/notes/emulator-ecosystem](../../research/adreno-830/notes/emulator-ecosystem.md), "Claims" | UED1, UED2, UED3, UED4, UED5, UED6, UED7, UED8, UED9, UED10, UED11, UED12, UED13, UED14, UED15, UED16, UED17, UEL1 | D19.2, D19.4, D19.6, D19.9, D19.12, D19.13, D19.14, D19.15, D19.16, D19.18, D19.20, D19.26, D19.28, D19.29, D19.33, D19.35, D19.44, D19.55, S19.1, D1.5, D1.16, D12.28, D12.29, D12.36, D12.48, D17.14, S15.9, D11.43, D11.45, D5.8 |
| Takeaway | [adreno-830/notes/emulator-ecosystem](../../research/adreno-830/notes/emulator-ecosystem.md), "Winlator, GameNative, GameHub and DroidDeck (Windows games, GTA V)", under Takeaway | nothing new: restates D12.36, S15.9 and UED9 | D12.36, S15.9, C12.7 |
| Gaps | [adreno-830/notes/emulator-ecosystem](../../research/adreno-830/notes/emulator-ecosystem.md), "Winlator, GameNative, GameHub and DroidDeck (Windows games, GTA V)", under Gaps | nothing new: no GTA V result on an Adreno 830 is already D8.48's absence; ATN's missing GameNative version is in UED9 | D8.48 |
| Summary | [adreno-830/notes/horizon](../../research/adreno-830/notes/horizon.md), "Summary" | nothing new: each point is restated in the note's Claims, staged there (UED18 to UED39) or held in the chain | D11.15, D11.31, D11.34, D10.40, D10.41, L10.5, D16.5, D12.13, D15.26, D13.21, D1.28, D14.28, D18.3 |
| Claims | [adreno-830/notes/horizon](../../research/adreno-830/notes/horizon.md), "Claims" | UED18, UED19, UED20, UED21, UED22, UED23, UED24, UED25, UED26, UED27, UED28, UED29, UED30, UED31, UED32, UED33, UED34, UED35, UED36, UED37, UED38, UED39 | D11.15, D11.17, D11.25, D11.29, D11.31, D11.34, D10.40, D10.41, D4.37, L10.5, D16.5, D12.10, D12.13, D12.47, D12.48, D12.31, D14.28, D15.26, D13.18, D13.21, D1.14, D1.28, D18.3, C5.2 |
| Timeline, 4 September to 3 December 2026 | [adreno-830/notes/horizon](../../research/adreno-830/notes/horizon.md), "Timeline, 4 September to 3 December 2026" | nothing new: each row restates a Claims line (staged as UED18 to UED39) or a chain line; its 20 Oct date for 891.7 is the release feed's and the fact-check finds no contradiction (UED5) | D11.15, D12.13, D12.29, D12.47, D16.5, D1.14 |
| Takeaway | [adreno-830/notes/horizon](../../research/adreno-830/notes/horizon.md), "Takeaway" | nothing new: Qualcomm's Gen 6 news, staged as UED18 to UED21 | D11.34 |
| Cited Findings | [adreno-830/notes/horizon](../../research/adreno-830/notes/horizon.md), "Cited Findings" | nothing new: the same quotes as the Claims (UED18 to UED21); the 12 MiB GMEM and the Adreno 840's queue hint are D11.35, D11.37 and D11.19 | D11.19, D11.34, D11.35, D11.37 |
| Inferences | [adreno-830/notes/horizon](../../research/adreno-830/notes/horizon.md), "Inferences" | UEL2 | D11.35 |
| Gaps | [adreno-830/notes/horizon](../../research/adreno-830/notes/horizon.md), "Gaps" | nothing new: Qualcomm's silence is D11.34's | D11.34 |
| Takeaway | [adreno-830/notes/horizon](../../research/adreno-830/notes/horizon.md), "2. Samsung: One UI 9, One UI 9.5 and the newest Fold 7 firmware", under Takeaway | nothing new: firmware state is D11.15 and D10.40, the One UI 9 driver change D11.31 | D11.15, D11.31, D10.40 |
| Takeaway | [adreno-830/notes/horizon](../../research/adreno-830/notes/horizon.md), "3. Google and Android 17: graphics changes, QPR3 and the custom-driver crash", under Takeaway | nothing new: staged as UED25 to UED27; the crash itself is L10.5 | L10.5, D4.37 |
| Takeaway | [adreno-830/notes/horizon](../../research/adreno-830/notes/horizon.md), "4. Mesa and Turnip", under Takeaway | nothing new: staged as UED28 and UED32; dates in D12.13 | D12.13 |
| Gaps | [adreno-830/notes/horizon](../../research/adreno-830/notes/horizon.md), "4. Mesa and Turnip", under Gaps | nothing new: Mesa's merge requests were unreadable (method) | — |
| Gaps | [adreno-830/notes/horizon](../../research/adreno-830/notes/horizon.md), "5. Translation layers and the apps", under Gaps | nothing new: three things the researcher did not check; the UBWC hint is L12.14's | L12.14 |
| Takeaway | [adreno-830/notes/horizon](../../research/adreno-830/notes/horizon.md), "6. The bleeding edge: driver families, extractions, extensions, profiling tools", under Takeaway | nothing new: staged as UED35, UED39 | D12.47 |
| Cited Findings | [adreno-830/notes/horizon](../../research/adreno-830/notes/horizon.md), "6. The bleeding edge: driver families, extractions, extensions, profiling tools", under Cited Findings | nothing new: the same sources as UED35 to UED39 | D12.28, D12.29, D12.31, D12.47, D12.48 |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| UED1 | The developer behind Dolphin pull request #14819 tested the old Qualcomm work-arounds on Android devices with Adreno drivers 494.0, 676.0 and 800.70 and found "all of them seem to have been fixed at some point"; the end versions set are upper bounds (commit `9b06d75bb2`, quoted in the emulator fact-check; the devices are not named). | [report] | repo | [adreno-830/notes/emulator-ecosystem](../../research/adreno-830/notes/emulator-ecosystem.md), "Claims" | link 19; adds to D19.15: an 800-series driver (800.70) had none of the five bugs, so on this phone's 512.800.39 the work-arounds most likely only cost accuracy (24-bit depth) |
| UED2 | Before Dolphin 2609b, the Wii colour fix on an AYN Odin 3 (8 Elite, fan) was per game: long-press the game › Edit Game Settings › Graphics Settings › Shader Compilation Mode › Exclusive Ubershaders (Joey's Odin 3 guide, modified 4 Nov 2026). | [report] | report | [adreno-830/notes/emulator-ecosystem](../../research/adreno-830/notes/emulator-ecosystem.md), "Claims" | link 19; adds to D19.6 (the old cure's cost) |
| UED14 | PPSSPP at `a21c3f3` (2 Dec 2026), `Common/GPU/Vulkan/VulkanContext.cpp`: a Qualcomm Vulkan device starts as PerfClass SLOW but on Android is set to FAST when the system version is 30 or more (Android 11+), so a Fold 7 on Android 16 is rated FAST; the comment "The roughest heuristic ever" sits above that test (raw file of hrydgard/ppsspp at a21c3f3, opened 4 Dec 2026). | [doc] | src | [adreno-830/notes/emulator-ecosystem](../../research/adreno-830/notes/emulator-ecosystem.md), "Claims" | link 11; adds to D11.43; contradicts the note's emu-eco-47 ("Qualcomm on Android gets PerfClass SLOW") |
| UED15 | PPSSPP master as fetched on 4 Dec 2026 (newer than the note's `a21c3f3`), `thin3d_vulkan.cpp`: Turnip is now detected by driver ID as well as by name, and none of the Qualcomm work-arounds, `SUBPASS_FEEDBACK_BROKEN` included, applies to it; a new entry sets `NO_DEPTH_CANNOT_DISCARD_STENCIL_ADRENO` on Qualcomm's own driver for Adreno 700–899 and X-series GPUs ("Silent Hill: Origins lost its flashlight", seen on an Adreno 840 with 512.842.19, the 7xx unchecked). At `a21c3f3` subpass feedback was marked broken for every Adreno, Turnip included, and nothing targeted the 7xx or 8xx. | [doc] | src | [adreno-830/notes/emulator-ecosystem](../../research/adreno-830/notes/emulator-ecosystem.md), "Claims" | link 11; adds to D11.43 (PPSSPP's subpass-feedback entry now skips Turnip); overtakes emu-eco-47's "no Adreno 8xx-specific path" |
| UED31 | Turnip exposes no device-local-only memory type by default, so VKD3D-Proton treats the GPU as unified memory; Mesa 26.3.0 added the drirc option `tu_expose_device_local_only_memory_type`, set only for Red Dead Redemption 2's native Vulkan renderer (application name "Red Dead Redemption 2"), while its Direct3D 12 path ("RDR2.exe") "must keep UMA" (`00-turnip-defaults.conf` and `tu_device.cc` at d6cc2dc2e4). | [doc] | src | [adreno-830/notes/horizon](../../research/adreno-830/notes/horizon.md), "Claims" | link 15; new: no Turnip entry names GTA V, so Enhanced's VKD3D-Proton sees unified memory on Turnip |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|
| UEL1 | Sustained GPU work on a fan-cooled Odin 3 Portal Max against a reviewer's Fold 7: the lowest stress loops differ 2.4 times (6,232 against 2,548) while the best differ 1.23 times (6,658 peak against 5,417), so a frame rate the handheld holds in a GPU-bound game can fall to about half on a hot Fold 7; CPU-bound emulation is not covered by this benchmark. | UED12, UED13, D11.45, D5.8 | link 19 (L19.9, L7.2) |
| UEL2 | What the Adreno 830 lacks against Qualcomm's newer GPUs cannot come by software: matrix cores (so no Neural Fusion upscaling or frame generation), a place in the ADRENO_8XX_GEN2 family, the Extreme's 18 MB of High Performance Memory against the 830's 12 MiB of GMEM, and, on the driver side, the 840 driver's mesh shaders and queue hint. | UED18, UED19, UED20, D11.35, D11.37 | link 11 (D11.34) |

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|

## Corrections found

- PPSSPP (emu-eco-47): at the note's own commit `a21c3f3` a Qualcomm device on Android 11 or later is PerfClass FAST, not SLOW (UED14); and master after 2 Dec adds an Adreno 7xx–8xx work-around on Qualcomm's driver and exempts Turnip from all of them (UED15), so "no Adreno 8xx-specific path" is out of date.
- Vulkan: Vulkan-Docs 1.4.370 (4 Dec 2026) is newer than D11.26's "newest specification is 1.4.369" (UED39).
- emu-eco-38: ATN's "draws through the stock driver" is not GameNative's default on an 83x, which is Wrapper with Turnip Gen8 V30 (the emulator fact-check, cross-note question 1; D17.6).
- emu-eco-43: the Geekbench figures are Geekbench 7 (the emulator fact-check).
- emu-eco-34: GameHub-8Elite-Drivers' releases are of 2025, not 2026, as D12.48 and XAD10 already say.
- horizon-02: Beebom's "Adreno 845 without any HPM" is contradicted by HotHardware; not staged.
- horizon-09: XDA alone says the Geekerwan demos averaged "just over 30fps"; VideoCardz and TweakTown say no figures were given; not staged (D11.34 holds the claim).
- horizon-23: ACNH-Universal's PR does not contain the quote the note gives; it says the upstream fixes are open and unmerged (UED26).
- horizon-34: Igalia's "168 changes" was not found by the fact-check (UED32).
