# Links 11, 12 and 15 (GPU and Qualcomm driver, Turnip, VKD3D-Proton): our lines ported (8 Dec)

**Result:** of our 150 changed lines (77 new IDs: link 11 34, link 12 34, link 15 9; 73 edits), the base already held 64; 25 were ported as new lines and 27 edits carried onto the base's lines; 17 conflicts all went to the base, whose evidence is newer or fuller; 17 were dropped (wording or extra sources where the base already refines the line). Mapping: [map-links-11-12-15.tsv](map-links-11-12-15.tsv). (Written by the orchestrator from the agent's report.)

## New lines
- Link 11 (page 5): D11.282–D11.286, L11.67–L11.72, O11.43.
- Link 12 (page 6): D12.511–D12.515, L12.85–L12.87.
- Link 15 (page 2): D15.76–D15.77, L15.32–L15.35.

They fill gaps and contradict no base line: VKD3D-Proton 3.2 and its descriptor-heap default; GameNative 1.4.2 stable keeping V30; `mesa-tu8` and WinNative-Emu archived; Banners' builds of 4–5 Dec; the Vulkan 1.4 policy and the 14-of-16 extension count; the elapsed-timer rule for timing on a tiler; the 320-byte LRZ fast clear at 1280×720; V30/V38's risk of reading zeros past 1 GiB; shader model 6.6 resting on `tu_enable_softfloat32`; no present-grid pacing for Direct3D 12.

## Conflicts (the base wins each)
- **How GPU time scales with the clock** (our L11.28, C11.13): ours 0.86 (0.83–0.98) from the expert pass, porch and house fitted apart; the base 0.83 (0.79–0.87), C11.14 and L20.15, from the 5 Dec model on all 716 play windows of runs A and E, which its inbox records as correcting the expert pass. Our missing parts became L11.67, recomputed with 0.83 [inferred]: the memory vote rises 3.1× (443 → 1,200 MHz) while the core rises 2.7×; dense views need about 36–69 ms of GPU at 1,200 MHz from the 2 Dec ranges; the 2 Dec times scaled by 1/f read 12–18 % short.
- **What the shell can read of the GPU** (our D11.12, L11.6, C11.5, O11.2, B11.1, L11.31): the base's phone reads of 5 Dec (D11.107) read `clock_mhz`, `max_clock_mhz`, `gpu_clock_stats` and the rest; only `gpuclk` is refused. Newer phone evidence wins; our L11.31 is answered by D11.107.
- **The date of `e4415d24616`** (Turnip GPU timestamps on KGSL; our D12.83): ours 6 Nov, the base 11 Nov read at the Mesa pin (D12.107). The conclusion holds: V30 and V38 cannot offer present timing.
- **A 64-lane drirc switch on V30** (our L12.29, O12.13): the base's L12.45 finds V30's base (25 Apr) predates `tu_restrict_subgroup_size_64`, so `FD_DEV_FEATURES` is the only route; O12.13 not ported.
- **Driver A/B design and probe items** (our C12.3, O12.1–O12.3, C15.1): the base rewrote them after the fork (A B B A order or six pairs, L7.41; an uncounted first run, D12.101; the probe's wave check; C15.1 partly replaced by L15.23). The base's text is kept.

## Notes
- Our L11.27, L11.30 and L12.26 carry the same IDs and the same facts as the base's lines, by chance: mapped to themselves.
- The base's staged lines these cover: pool PD11–PD14 → D12.512; PD86–PD89 → D12.513; PD109, PD219, PD118, PD78 → D15.76; PD265 → D12.511 (the driver default only).
- Page sizes after the port: 11 page 1 61,363, 12 page 1 61,074, 15 page 1 59,878 bytes, of 61,440. No cited source is missing.
