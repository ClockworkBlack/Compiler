# research/fps, link 18: the prior Ocarina ledger's memory, upscaler and shader rows, and two fact-checks

> **Slice:** `research-fps-link18-02` · **Prefix:** `TX` · **Sections:** 11 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 2 of 7 data lines (as staged: 10 of 31) (marked `src` or `repo`)

The most useful new facts are read in the runners' own notes: who holds the maps at a map-limit crash on an Odin 3 (49,707 of 66,085 outside the guest block, about 32,000 of them scudo heap blocks and their guards), Anka's measured NDSR stand-in (127.4 to 92.9 ms of GPU a frame), and Swap2-Native's own finding that its 98 °C CPU-zone peaks came from memory paging, not from a setting. Most of the prior ledger's rows (memory, mesh, drivers, caps, frame generation, the kit's rules) are already in the chain or staged by earlier slices. Reports 09 and 10's leads stay [lead]: nothing in the repository or the runners' public notes holds them. Banana Native facts were re-read in its public mirror (Kaoz625/BananaNative at 41b24b42ee, v0.3.54) and Anka Native's and Swap2-Native's notes at raw.githubusercontent.com (main, read 4 Dec 2026); issue, release and pull request pages are not reachable from here and stay `report`.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| 7. Memory limits that end sessions | [fps/notes/prior-ocarina](../../research/fps/notes/prior-ocarina.md), section 7 | TXD1, TXD2, TXD3, TXD4, TXD5 (the lmkd rows are TPD5 and TSD11, #438 is TSD4, the New Game PSS is TSD9, all staged) | D3.11, D3.4, D3.10, D4.5, D7.23, D7.11, D18.3 |
| 8. Frame generation and upscaling | [fps/notes/prior-ocarina](../../research/fps/notes/prior-ocarina.md), section 8 | TXD6, TXD7, TXD8, TXD9, TXD10 | D18.25, D3.13, D3.3, S11.4, D11.44, YAD20 (staged) |
| 10. Shader compilation and first start | [fps/notes/prior-ocarina](../../research/fps/notes/prior-ocarina.md), section 10 | TXD11, TXD12, TXD13 | D3.12, D3.21, D18.4, D18.44, D4.5, C3.7 |
| 11. What the kit holds and plans to measure | [fps/notes/prior-ocarina](../../research/fps/notes/prior-ocarina.md), section 11 | nothing new: the kit's pass rule, A/B rule, frame source and gaps are held; the manifest now lists a fourth A/B (`cave-walls`, O9.3's flicker A/B) | D7.9, D7.36, D7.14, D7.10, O9.3 |
| 12. Measurement plans and experiment designs in the reports | [fps/notes/prior-ocarina](../../research/fps/notes/prior-ocarina.md), section 12 | nothing new: method only (designs from reports 05 to 11, none run) | O9.2, D7.14 |
| 13. Leads in reports 09 and 10 that report 11 did not judge | [fps/notes/prior-ocarina](../../research/fps/notes/prior-ocarina.md), section 13 | TXD14, TXD15, TXD16, TXD17 (Swap2-Native's 22 to 28 fps is TRD17 and the 48.1 % stability score HD34, both staged; the 64 KiB shared-memory claim is answered by D12.26) | D4.39, D12.26 |
| What a new study should check first | [fps/notes/prior-ocarina](../../research/fps/notes/prior-ocarina.md), "What a new study should check first" | nothing new: method; its facts are held | D3.1, D7.33, D3.21, D5.1, D7.10, D7.9 |
| New findings | [fps/notes/verification/cross-framegen-upscaling.verify](../../research/fps/notes/verification/cross-framegen-upscaling.verify.md), "New findings" | TXD18, TXD19, TXD20, TXD21 (findings 2, 3, 6, 7, 10 and 11 are held or staged; finding 4 is TMD4, staged) | D7.2, D18.4, D18.23, YAD13, YAD18 (staged), XXD1 (staged) |
| Verdicts | [fps/notes/verification/ocarina-measurements.verify](../../research/fps/notes/verification/ocarina-measurements.verify.md), "Verdicts" | TXD22, TXD23, TXD24, TXD25, TXD26 | D3.18, D3.19, D3.20, D7.2, D7.3, D7.4, D7.20, YED6, YAD1, YFD1, TPD1, XZD12, YAD16 (staged) |
| New findings the researcher missed | [fps/notes/verification/ocarina-measurements.verify](../../research/fps/notes/verification/ocarina-measurements.verify.md), "New findings the researcher missed" | TXD27, TXD28, TXD29, TXD30, TXD31, TXL1 | D7.20, D7.33, D18.3, YAD16, YAD19 (staged) |
| Not done | [fps/notes/verification/ocarina-measurements.verify](../../research/fps/notes/verification/ocarina-measurements.verify.md), "Not done" | nothing new: what the checker could not open | — |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| TXD9 | Anka Native replaced the game's NDSR upscaler network with a bilinear stand-in (on by its profile since 8 Nov 2026): on its POCO F8 Pro (Adreno 830, Turnip) the GPU median went from 127.4 to 92.9 ms a frame, the upscaler's step from 42.6 to 0.4 ms and the frame rate from about 6–7.6 to 9.3–11.3 fps, with a softer picture. Read in Anka's Ocarina note, line 77. | [8E] (POCO F8 Pro) | src | [fps/notes/prior-ocarina](../../research/fps/notes/prior-ocarina.md), section 8 | link 3; adds to YAD20 (staged: Banana's Native upscaler costs 6 ms on an Adreno 840); overlaps TWD17 (Anka's bilinear stand-in for the upscaler: 127.4 to 92.9 ms of GPU a frame) |
| TXD12 | On Turnip (a Galaxy S25, Adreno 830) one mesh shader and three vertex shaders take 8–22 s each to compile, every run, and long compiles at once filled the process's memory maps (a crash about 17 s in, with a warm cache); since then Banana Native's prewarm builds one pipeline at a time on Turnip. Mesh `73dc0b90c4082e43` takes about 2.7 GB of compile memory with its pixel shader. Game note lines 307 and 338. | [8E] (Galaxy S25) | src | [fps/notes/prior-ocarina](../../research/fps/notes/prior-ocarina.md), section 10 | link 12; adds to D12.46 (Turnip compiles mesh-heavy shaders far slower) |
| TXD14 | Report 10 says Anka Native gives "16-20 FPS" on 16 GB Snapdragon 8 Elite handhelds. No device, scene or source is tied to it; Anka's README states that every number it gives is from one 12 GB POCO F8 Pro. Needs a named log. | [lead] | report | [fps/notes/prior-ocarina](../../research/fps/notes/prior-ocarina.md), section 13 | link 3; against D3.10 (about 14 fps on the POCO F8 Pro) |
| TXD15 | Report 10 lists Swap2-Native features: 3,666 pre-compiled pipelines, coalesced mprotect write-tracking frees, a swap-aware texture-cache cap, real-time 1/20 s frame stepping below 30 fps and Qualcomm SGSR 2 temporal upscaling ("SGSR 2 Balanced"). Swap2-Native's Ocarina note (main, read 4 Dec 2026) holds neither "3,666" nor "SGSR 2". Needs Swap2-Native's own release notes. | [lead] | report | [fps/notes/prior-ocarina](../../research/fps/notes/prior-ocarina.md), section 13 | link 18; no chain line holds Swap2's feature list |
| TXD16 | Report 10's hardware arithmetic: the Adreno 830 at 3.69 TFLOPS peak and about 1.77 when throttled, against 1.71 TFLOPS for the Switch 2's handheld GPU. No source is tied to either figure. | [lead] | report | [fps/notes/prior-ocarina](../../research/fps/notes/prior-ocarina.md), section 13 | link 11; no chain line gives the GPU's FLOPS |
| TXD17 | Report 09's working notes give a "UMA memory budget" of 8,788 MiB usable on 12 GB and 12,884 MiB on 16 GB, and "about 7.45 GB modeled" for a zero-copy port. Nothing ties them to a source. | [lead] | report | [fps/notes/prior-ocarina](../../research/fps/notes/prior-ocarina.md), section 13 | link 10; compare with D10.14 (MemTotal 15,103 MiB on the owner's phone) |
| TXD21 | Commit texts on GameNative PR #2484's page: in early 1.4.0 builds a 60 cap read 54 on a Retroid Pocket 6 (fixed in payload 20261031.1), and MGS V at a cap of 20 on a 120 Hz panel ran 40–50 fps (fixed by #2336, payload 20261103.7). With LSFG, cap 40 on a 120 Hz Retroid Pocket Nova gave 80 / 120 / 160 at x2 / x3 / x4. | [other] (Retroid Pocket 6, Retroid Pocket Nova) | report | [fps/notes/verification/cross-framegen-upscaling.verify](../../research/fps/notes/verification/cross-framegen-upscaling.verify.md), "New findings" | link 17; adds to D17.26 (the limiter on the vsync grid since #2336): use 1.4.1 or later for a cap test |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|

## Corrections found

- Section 10 gives Turnip compiles of "6-22 s per shader"; Banana Native's game note (line 307) gives 8–22 s for the four long shaders on a Galaxy S25 (TXD12).
- Section 8 says what Banana Native does with the game's NDSR network by default "is not stated": the game note's log line `NDSR upscaler replaced by SGSR 1` and S11.4 show Banana replaces it with SGSR 1 by default; the network runs only as the Upscaler's Native choice (YAD20, staged).
- Section 13's Swap2-Native feature list (3,666 pipelines, SGSR 2) is not in Swap2-Native's Ocarina note at main (TXD15).
- The ocarina-measurements check, verdict 45: the game note prints Draw distance 150's GPU pair (24.8 against 33 ms) in the reverse order of its frame-rate pair (21.6 at Auto against 26.5 at 150); YFD1 (staged) already reads it the right way round.
