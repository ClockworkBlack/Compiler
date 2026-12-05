# research, link 5: thermal advice in reports 02 and 07, and raw report 10's memory and heat figures

> **Slice:** `research-link5-01` · **Prefix:** `KL` · **Sections:** 3 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 1 of 3 data lines (marked `src` or `repo`)

Almost everything here is held or already staged: the AYN Thor's fan-cooled 86–88 °C (D1.9), GameNative's Optimize (S17.27), Banana Native's game speed at low frame rates and the frame step (D3.14, D7.33), bypass charging (D5.53), the game category (D18.29), coolers (D5.51, S5.1), and raw report 10's weight, battery, stability, storage and charging figures (staged as HD18, HD34, KBD1, KBD2) or corrected ones (the ALU count and memory bandwidth, D11.7). New: Android's headroom call returns NaN only when called much faster than once a second (re-read as the NDK text quoted in the heat reports' verification), report 07's GPU-bound frame times, and report 10's unsourced Switch 2 GPU figures.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| 3.4 Thermal management | [02-cutting-edge-fixes-build-vs-use-roadmap](../../research/02-cutting-edge-fixes-build-vs-use-roadmap.md), section 3.4 | nothing new: the Thor's fan-cooled 86–88 °C is D1.9, the cap advice C7.3, Optimize S17.27 and C17.7, coolers and bypass charging D5.51 and D5.53 | D1.9, C7.3, S17.27, C17.7, D5.51, D5.53 |
| 3.5 Thermals, pacing and game speed | [07-closing-open-challenges-banana-anka](../../research/07-closing-open-challenges-banana-anka.md), section 3.5 | KLD1, KLD2; game speed and the frame step are held, the headroom service's sampling is staged as GD4 and GD6 | D3.14, D7.33, D7.34, D5.53, D18.29, D5.37, D5.51 |
| 3. Unified Memory Split (12 GB vs. 16 GB SKUs) and the 4.2 mm Thermal Envelope | [research/10](../../research/10-gemini-fact-check-of-research-archive.md), section 3 | KLD3; the rest is held, staged or corrected (D1.12, D3.10, D11.7, HD18, HD34, KBD1, KBD2, D5.53) | D1.12, D3.10, D11.7, D11.2, D5.53 |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| KLD1 | Android's NDK says `AThermal_getThermalHeadroom` returns NaN only "if this function is called significantly faster than once per second"; report 07's "not more than about once a second" agrees, and its proposed 2 s poll is within it (the NDK text as quoted in the checked heat reports' verification, T1, test S1 T3). | [doc] | repo | [07-closing-open-challenges-banana-anka](../../research/07-closing-open-challenges-banana-anka.md), section 3.5 | link 5; adds to GD4 and GD6 (staged: sampling once a second, cleared after 10 s idle) and D5.19 |
| KLD2 | Report 07: Ocarina's frames are GPU-bound: Kokiri Forest's submission takes 5–8 ms a frame on a Mac, against 25–55 ms of GPU time a frame on phones; it advises pinning the replay thread to a prime core only if the pace line shows submission above 10 ms. Devices and runners not named; not re-read. | [report] | report | [07-closing-open-challenges-banana-anka](../../research/07-closing-open-challenges-banana-anka.md), section 3.5 | link 3; adds to D3.10 (59.1 ms GPU time on a POCO F8 Pro) and D3.20 |
| KLD3 | Raw report 10 gives the Nintendo Switch 2's GPU as 1.71 TFLOPS and 68 GB/s handheld and 3.072 TFLOPS and 102 GB/s docked, against its own (corrected) 3.69 TFLOPS for the Adreno 830; no source is given for the Switch 2 figures. | [lead] | report | [research/10](../../research/10-gemini-fact-check-of-research-archive.md), section 3 | no link: a comparison with the console, no bearing on the phone's settings; the Adreno side is corrected by D11.7 and the Adreno 830 report |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|

## Corrections found

- Raw report 10, section 3, gives the Adreno 830 1,536 ALUs, 3.69 TFLOPS and LPDDR5X-10667 at about 85.3 GB/s for the GPU; the Adreno 830 report corrected these (no primary source for the ALU count; the GPU's top memory request is about 76 GB/s, D11.7). Already in report 10's own status note.
