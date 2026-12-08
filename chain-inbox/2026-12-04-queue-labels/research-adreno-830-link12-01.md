# research/adreno-830, link 12: Turnip's tiles, waves and the A8xx kernel code in the silicon notes; dead ends

> **Slice:** `research-adreno-830-link12-01` · **Prefix:** `UN` · **Sections:** 14 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 1 of 2 data lines (as staged: 6 of 8) (marked `src` or `repo`)

Almost every fact in these sections is already in the chain or staged by the Mesa expert slices (WQD1 to WQD13, WSD30, WTD4, XPD9) and the Adreno 830 note slices (UED, XOD, XPD). What is new: the tile counts at 1280×720 and 1600×900 and the pixels per tile for each frame format, re-run here with the note folder's own script; that the A830 has 6 shader processors, two per slice, in Mesa's model; and mainline Linux's full concurrent resolves on the A830, with Turnip's two matching switches, re-read in the raw upstream files. The silicon note's section 9 reasoning that heavy DirectX passes still tile is overruled by D15.15 (Turnip renders every DXVK and VKD3D-Proton pass directly by default); its own fact-check says so. A forum snippet about 12_0 is a lead the phone's probe already contradicts.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| How the sources were reached | [adreno-830/notes/README](../../research/adreno-830/notes/README.md), "How the sources were reached" | nothing new: method only (which hosts were blocked, which mirrors were used) | — |
| Dead ends | [adreno-830/notes/custom-drivers](../../research/adreno-830/notes/custom-drivers.md), "Dead ends" | nothing new: hosts that could not be reached (method); what V30 is was later read from its source (staged as XPD22) | D12.60 |
| Cited Findings | [adreno-830/notes/emulator-ecosystem](../../research/adreno-830/notes/emulator-ecosystem.md), "Winlator, GameNative, GameHub and DroidDeck (Windows games, GTA V)", under Cited Findings | UND1; the rest is held or staged: Baldur's Gate 3 (D12.36, UED6), Hitman (D17.14, UED7, XRD3), Cyberpunk (UED8), GameNative on the Odin 3 Portal (UED9), the driver guide (XTD7), Azkali (UED10), the thin guide (UED17), GameNative's 60 limiter (D17.26) | D12.36, D17.14, D17.26, C12.7 |
| Inferences | [adreno-830/notes/emulator-ecosystem](../../research/adreno-830/notes/emulator-ecosystem.md), "Winlator, GameNative, GameHub and DroidDeck (Windows games, GTA V)", under Inferences | UNL1; the ray-tracing and `DEVICE_LOST` advice restates C15.3, S15.9 and C12.7 | C15.3, S15.9, C12.7 |
| Cited Findings | [adreno-830/notes/horizon](../../research/adreno-830/notes/horizon.md), "4. Mesa and Turnip", under Cited Findings | nothing new: Mesa's calendar and the 26.3.0 and 26.3.1 lines are staged as UED28 to UED31, Igalia as UED32, Valve's foveated-rendering work as WVD1; 26.3.2 untagged on 3 Dec is D12.66; no upstream mesh shaders is D18.14 | D12.13, D12.66, D18.14 |
| Inferences | [adreno-830/notes/horizon](../../research/adreno-830/notes/horizon.md), "4. Mesa and Turnip", under Inferences | nothing new: 27.0's dates are D12.13; that the phone's Turnips come from community builds of Mesa main is D12.24's | D12.13, D12.24 |
| Table 4. Tiles (bins) per frame under Turnip on the A830 (inferred: a script mirroring Turnip's code, using Mesa main's A830 values) | [adreno-830/notes/silicon-architecture](../../research/adreno-830/notes/silicon-architecture.md), "Table 4. Tiles (bins) per frame under Turnip on the A830 (inferred: a script mirroring Turnip's code, using Mesa main's A830 values)" | UND2, UND3, UND4 | D11.52, D19.36 |
| Inferences | [adreno-830/notes/silicon-architecture](../../research/adreno-830/notes/silicon-architecture.md), "2. Organization: slices, shader processors, waves, registers, ALUs", under Inferences | UND5, UND6; Mesa's register-file model is staged as UHL7; the 1,536-lane and 3.69 TFLOPS figures are staged as XOD15, XPD27 and TXD16; the wave-pair comment as WSD18; the 128-wide subgroup failures are D12.22 | D11.38, D12.9, D12.22, D12.64, L15.13 |
| Cited Findings | [adreno-830/notes/silicon-architecture](../../research/adreno-830/notes/silicon-architecture.md), "4. Tile rendering: GMEM, FlexRender, concurrent binning, LRZ", under Cited Findings | UND7, UND8; mainline Linux turning concurrent binning off before CP init is staged as UHD32; GMEM, tile limits, carve-outs, tile search, forced-direct rules, autotuner, concurrent binning and LRZ are held or staged (D11.37, D11.52, D17.40, D12.8; WQD1, WQD5, WQD7, WQD9, WQD11 to WQD13, WSD30, WTD4) | D11.37, D11.52, D17.40, D12.8 |
| Gaps | [adreno-830/notes/silicon-architecture](../../research/adreno-830/notes/silicon-architecture.md), "4. Tile rendering: GMEM, FlexRender, concurrent binning, LRZ", under Gaps | nothing new: the default of concurrent binning is answered by WQD12 (off by default since 14 May 2026); the VPC cache-size question by D1.25 | D1.25 |
| Cited Findings | [adreno-830/notes/silicon-architecture](../../research/adreno-830/notes/silicon-architecture.md), "9. Worked implications: tiles, direct against tiled rendering, memory traffic, DirectX wave size", under Cited Findings | nothing new: restates Table 4 (UND2 to UND4), the autotuner rule (WQD5) and the probe's lanes (D15.5) | D15.5, D12.64 |
| Inferences | [adreno-830/notes/silicon-architecture](../../research/adreno-830/notes/silicon-architecture.md), "9. Worked implications: tiles, direct against tiled rendering, memory traffic, DirectX wave size", under Inferences | UND3 (the G-buffer counts), UNL2; the memory-traffic table rests on D11.7's 76 GB/s and is worked arithmetic only; the wave-size point is D15.18 | D11.7, D15.18, D15.15, L15.17 |
| What the Fold 7 can use | [adreno-830/notes/silicon-architecture](../../research/adreno-830/notes/silicon-architecture.md), "What the Fold 7 can use" | nothing new: advice resting on held lines (LRZ back on for gen8 D12.8, the probe's wrapper variables XOD11, the VPC fix D1.25, the AQE query D11.36, the rejected mesh patches B12.6, memory per clock step D11.7); its tile-count advice for GTA V is overruled by L15.17 (see Corrections) | D12.8, D1.25, D11.36, B12.6, D11.7, L15.17 |
| Dead ends | [adreno-830/notes/translation-layers](../../research/adreno-830/notes/translation-layers.md), "Dead ends" | nothing new: method only (hosts refused; what the wrapper packages hold was later read in source, XOD8 to XOD10) | — |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| UND1 | A search snippet of a Reddit post (r/EmulationOnAndroid, undated, page blocked) says an AYN Odin 3's Adreno 830 "is granted full 12.0 feature level, there is no fix, until full sparse features are enabled in a new Mesa version"; the post itself was never opened. | [lead] | report | [adreno-830/notes/emulator-ecosystem](../../research/adreno-830/notes/emulator-ecosystem.md), "Winlator, GameNative, GameHub and DroidDeck (Windows games, GTA V)", under Cited Findings | link 15; its 12_0 agrees with D8.27 (tier 2 reported, no tile mapped in the 2 Dec probe: GRD7); needs the post and its driver |
| UND6 | airidosas252's third-party Turnip patch set lists patch 0003, "Emulate 32-wide subgroups", for A8XX (README of airidosas252/turnip-patches, branch main, raw file read 4 Dec 2026). | [doc] | src | [adreno-830/notes/silicon-architecture](../../research/adreno-830/notes/silicon-architecture.md), "2. Organization: slices, shader processors, waves, registers, ALUs", under Inferences | link 12; beside D12.74 (Banners-AIO's half-wave subgroups) and D12.15 (the same author's mesh patches); no A830 run of it |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|
| UNL1 | The forum claim that an Adreno 830 stops at 12_0 for lack of sparse features does not hold for the owner's set-up: on Turnip V30 the phone's probe reached 12_0 with tiled resources tier 2 and working tiled buffers and textures, so sparse support is not what limits Enhanced there. | UND1, D15.5, D8.27 | link 15 (C15.3) |

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|

## Corrections found

- Silicon note, section 9 Inferences and "What the Fold 7 can use" item 4: "DXVK and VKD3D-Proton ... make light passes go direct under this rule, while heavy scene passes still tile" is refuted by Turnip's driconf entry for DXVK and vkd3d (prefer_sysmem), which sends every pass direct; the note's own fact-check (silicon-architecture.verify, C48 and the section 9 row) says so, and D15.15 holds it (UNL2).
- Silicon note, section 2 Takeaway "The A8xx has no 128-wide mode": true of Mesa main's model only; V30's source sets `supports_double_threadsize = True` (D12.64; fact-check "Summary 3 and section 2" row).
