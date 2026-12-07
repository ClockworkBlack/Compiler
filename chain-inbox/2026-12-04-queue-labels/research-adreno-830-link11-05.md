# research/adreno-830, link 11: the silicon note's memory, fixed-function, peak-rate and generation sections

> **Slice:** `research-adreno-830-link11-05` · **Prefix:** `UJ` · **Sections:** 18 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 2 of 2 data lines (as staged: 14 of 26) (marked `src` or `repo`)

The silicon note's sections 5 to 9 are mostly in the chain already (UBWC 5, the cache slices, the DDR request per step, the 840's hardware gains, the tile counts); this slice stages the rest. The most useful new facts: Qualcomm's own list of what makes its driver drop UBWC (compute, linear, read-back, shading rate, aliased, mutable-format and sparse images), the GPU's whole DDR table with its corner names, the Adreno 750 against 830 differences in Qualcomm's KGSL and Mesa, and an FP32 peak of 3.69 TFLOPS that rests only on an aggregator's 1,536 lanes. Kernel, Linux, Mesa and the third-party Turnip README were re-read at their origin (raw files and the pinned Mesa tree `d6cc2dc2e4`); Qualcomm's documents and the press could not be opened here and stay `report`. Re-reading Mesa found one error in the note: the Adreno X1-85's Mesa entry does have the ray-intersection flag.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| Cited Findings | [adreno-830/notes/silicon-architecture](../../research/adreno-830/notes/silicon-architecture.md), "5. Memory system: UBWC, system cache, DRAM, addresses", under Cited Findings | UJD1, UJD2, UJD3, UJD4; the CPU's 5,120 KB cache slice is left out (no bearing on the GPU); GPU addresses are staged as XPD27; the RAM per model is D1.1 | D11.39, D11.48, D11.6, D11.7, D11.8, D14.15, D1.1 |
| Inferences | [adreno-830/notes/silicon-architecture](../../research/adreno-830/notes/silicon-architecture.md), "5. Memory system: UBWC, system cache, DRAM, addresses", under Inferences | UJD5, UJD6, UJL1; the 39-bit window is XPD27; throttling costing bandwidth is L11.2 | D11.7, L11.2 |
| Gaps | [adreno-830/notes/silicon-architecture](../../research/adreno-830/notes/silicon-architecture.md), "5. Memory system: UBWC, system cache, DRAM, addresses", under Gaps | UJD7; the memory grade is D11.7's unknown, the cache slice's activation D11.48 (S25 sources), Turnip's UBWC rules are staged (WRD1) | D11.7, D11.48 |
| Takeaway | [adreno-830/notes/silicon-architecture](../../research/adreno-830/notes/silicon-architecture.md), "6. Fixed-function features: textures, sparse resources, ray tracing, VRS, mesh", under Takeaway | nothing new: restates the section's Cited Findings (UJD8, UJD10, UJD11) and D11.39, D15.5, D12.15 | D11.39, D15.5, D12.15 |
| Cited Findings | [adreno-830/notes/silicon-architecture](../../research/adreno-830/notes/silicon-architecture.md), "6. Fixed-function features: textures, sparse resources, ray tracing, VRS, mesh", under Cited Findings | UJD8, UJD9, UJD10, UJD11, UJD12, UJD13; the probe's wrapper variables are XOD11, Turnip's sparse probe WRD13, Turnip's ray-tracing gate ZKD1, the probe's DirectX 12 tiers D15.5; Qualcomm's A7x vertex-cache figure is left out (not the 830's) | D15.5, D12.73, D12.15, D11.24, D11.39 |
| Inferences | [adreno-830/notes/silicon-architecture](../../research/adreno-830/notes/silicon-architecture.md), "6. Fixed-function features: textures, sparse resources, ray tracing, VRS, mesh", under Inferences | UJL2; BCn decoding growth is moot as no emulation runs on either driver (XOL1); ray-traced options off is L17.5; no hardware mesh path is L11.23 | L17.5, L11.23 |
| Gaps | [adreno-830/notes/silicon-architecture](../../research/adreno-830/notes/silicon-architecture.md), "6. Fixed-function features: textures, sparse resources, ray tracing, VRS, mesh", under Gaps | nothing new: BC on the stock driver is D11.39, the fuse D12.73, `ray_stack` on the 830 is UJD11's open part | D11.39, D12.73 |
| Takeaway | [adreno-830/notes/silicon-architecture](../../research/adreno-830/notes/silicon-architecture.md), "7. Peak rates at 1.2 GHz", under Takeaway | nothing new: restates UJD14 to UJD17 | — |
| Cited Findings | [adreno-830/notes/silicon-architecture](../../research/adreno-830/notes/silicon-architecture.md), "7. Peak rates at 1.2 GHz", under Cited Findings | UJD14, UJD15, UJD16; the 1,536 lanes are XOD15, the unread FLOPS pages XPD27 | D11.3, D11.6 |
| Inferences | [adreno-830/notes/silicon-architecture](../../research/adreno-830/notes/silicon-architecture.md), "7. Peak rates at 1.2 GHz", under Inferences | UJD17, UJL3 | — |
| Gaps | [adreno-830/notes/silicon-architecture](../../research/adreno-830/notes/silicon-architecture.md), "7. Peak rates at 1.2 GHz", under Gaps | nothing new: pixel and texel rates have no source; the throughput run is open item XOO1 | — |
| Takeaway | [adreno-830/notes/silicon-architecture](../../research/adreno-830/notes/silicon-architecture.md), "8. Generations: what changed from the Adreno 750, what the 840 added, and the X1-85", under Takeaway | nothing new: restates UJD18 to UJD22 and D11.35 | D11.35 |
| Cited Findings | [adreno-830/notes/silicon-architecture](../../research/adreno-830/notes/silicon-architecture.md), "8. Generations: what changed from the Adreno 750, what the 840 added, and the X1-85", under Cited Findings | UJD18, UJD19, UJD20, UJD21, UJD22, UJD23, UJD24; the 830's Tile Memory Heap on 891.14 is D11.27 | D11.35, D11.27, D11.36 |
| Inferences | [adreno-830/notes/silicon-architecture](../../research/adreno-830/notes/silicon-architecture.md), "8. Generations: what changed from the Adreno 750, what the 840 added, and the X1-85", under Inferences | nothing new: the 840's gains as silicon and Tile Memory Heap as a driver feature are D11.35 and L11.17; where the 830's gain over the 750 comes from is unsourced reasoning | D11.35, L11.17 |
| Gaps | [adreno-830/notes/silicon-architecture](../../research/adreno-830/notes/silicon-architecture.md), "8. Generations: what changed from the Adreno 750, what the 840 added, and the X1-85", under Gaps | nothing new: the 750's clock and lanes were not researched; Tile Memory Heap after an update is O11.8's question | O11.8 |
| Takeaway | [adreno-830/notes/silicon-architecture](../../research/adreno-830/notes/silicon-architecture.md), "9. Worked implications: tiles, direct against tiled rendering, memory traffic, DirectX wave size", under Takeaway | nothing new: tile counts are D11.52 and WQD10, and DXVK and VKD3D-Proton passes render directly (D12.8), so the "light pass goes direct" rule is moot for them; 64-wide waves upstream and V30's 64–128 are D15.5 and held in STATE | D11.52, D12.8, D15.5 |
| Gaps | [adreno-830/notes/silicon-architecture](../../research/adreno-830/notes/silicon-architecture.md), "9. Worked implications: tiles, direct against tiled rendering, memory traffic, DirectX wave size", under Gaps | nothing new: Qualcomm's tiling heuristics are not public and no GPU counters were collected (method) | D11.37 |
| Contradictions with the repository | [adreno-830/notes/silicon-architecture](../../research/adreno-830/notes/silicon-architecture.md), "Contradictions with the repository" | UJD25, UJD26; the rest is held: lanes (D15.5), 40 bits (XPD27), tile-based (D15.5's probe, VKD3D-Proton's constant), UBWC 5 (D11.39), the memory grade (D11.7), the 1,536 lanes (XOD15), "Adreno830v2" (D11.46, L11.26), the AQE (D11.36), mesh on the 840 (D11.35) | D15.5, D11.39, D11.7, D11.46, L11.26, D11.36, D11.35 |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| UJD11 | airidosas252's turnip-patches README (main, read 4 Dec 2026): patches 0026–0028 traverse the BVH with the A8XX `ray_stack` instruction, "10 to 17% faster", and 0029–0031 keep the ray stack in GMEM, "up to 2x faster with big payloads" (`TU_DEBUG=nogmemstack` turns it off); the set was built on an Adreno X2-90 laptop and partly an Adreno 840 phone. Whether the 830 has `ray_stack` is unknown. | [other] (Adreno X2-90 laptop, Adreno 840 phone) | src | [adreno-830/notes/silicon-architecture](../../research/adreno-830/notes/silicon-architecture.md), "6. Fixed-function features: textures, sparse resources, ray tracing, VRS, mesh", under Cited Findings | link 12; adds to D12.15 (airidosas252's ray-tracing patches, never tried on an A830) |
| UJD24 | Mesa at the pin puts the Adreno X1-85 (chip `0xffff43050c01`) in the Adreno 740's entry, `[a7xx_base, a7xx_gen2]`, with 3 MiB of GMEM, 6 CCUs and tiles of at most 2,016×2,032 px; `a7xx_gen2` also sets `has_ray_intersection = True`. | [doc] | src | [adreno-830/notes/silicon-architecture](../../research/adreno-830/notes/silicon-architecture.md), "8. Generations: what changed from the Adreno 750, what the 840 added, and the X1-85", under Cited Findings | no link: the laptop GPU; contradicts the note, which says the X1-85 has no `ray_intersection` (see Corrections found) |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|

## Corrections found

- The silicon note's section 8 says the Adreno X1-85, in Mesa's A740 entry, has "no `ray_intersection` (that comes with `a7xx_gen3`)". At Mesa's pin `d6cc2dc2e4`, `a7xx_gen2`, the template of that entry, also sets `has_ray_intersection = True` (`freedreno_devices.py`, lines 835–845); what `a7xx_gen3` adds is `has_sw_fuse`. The 830's own ray-tracing facts are unaffected (UJD24).
- KGSL master's `gen8_0_1` entry now also carries a speed-bin table and a `features_standard` list (read 4 Dec 2026), not in the note's quote of 3 Dec; the features, GMEM, channels and UBWC values the note uses are unchanged.
