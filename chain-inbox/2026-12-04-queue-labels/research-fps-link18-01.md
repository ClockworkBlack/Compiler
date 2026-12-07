# research/fps, link 18: frame generation's verdicts, memory kills, pacing contradictions, Banana Native's same-chip table and the earlier Ocarina ledger

> **Slice:** `research-fps-link18-01` · **Prefix:** `TW` · **Sections:** 11 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 1 of 9 data lines (as staged: 2 of 19) (marked `src` or `repo`)

The most useful new fact: Banana Native PR #629's 30 fps readings at every third report (Deku Tree B1, the Kokiri path, the forest exit) were taken with the AYN Odin 3 Portal at thermal status 3, so the light-scene 30 held on a hot same-chip handheld with a fan; the fact-check note quotes the PR. The earlier Ocarina ledger adds the replay's cost centres on the maintainers' Adreno 840 phone (occlusion queries 6.9 ms, event waits 3.5 ms, mesh draws 7.8 ms in the house but 12–19 ms in the forest) and an Adreno 740 frame profile, none re-read at its origin. Most of the frame-generation note is already staged (YAD10–YAD31), and the same-chip table is in D7.2, D6.5 and D6.8. Almost every line here is `report`: the Banana Native forge cannot be opened from this container, and the Anka README on `main` no longer carries the figures the reports quote.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| Verdict per stack | [fps/notes/cross-framegen-upscaling](../../research/fps/notes/cross-framegen-upscaling.md), "Verdict per stack" | nothing new: staged as YAD10–YAD31 and YAL1 | D7.10, L7.7, D7.33, S18.9, S11.4 |
| Contradictions with the earlier reports | [fps/notes/cross-framegen-upscaling](../../research/fps/notes/cross-framegen-upscaling.md), "Contradictions with the earlier reports" | TWD1; the rest staged as YAD15, YAD17, YAD20, YAD28 | D3.13, D7.33, D7.34, D3.10 |
| Open questions | [fps/notes/cross-framegen-upscaling](../../research/fps/notes/cross-framegen-upscaling.md), "Open questions" | TWO1; the rest are questions only (YAO1 holds question 2) | D7.10, D18.29 |
| A. Ocarina on a 12 GB phone, low-memory kills (Banana Native PR #700, 27 Nov 2026) | [fps/notes/cross-memory-stability](../../research/fps/notes/cross-memory-stability.md), "A. Ocarina on a 12 GB phone, low-memory kills (Banana Native PR #700, 27 Nov 2026)" | TWD2, TWD3; the rest staged as XXD2, YFD7 | D7.11 |
| Contradictions with the earlier reports | [fps/notes/cross-pacing-measurement](../../research/fps/notes/cross-pacing-measurement.md), "Contradictions with the earlier reports" | TWD4 | D7.33, D7.8, L7.21, C5.2, D7.14 |
| A. Banana Native, Ocarina, same SoC (Adreno 830), Qualcomm system driver | [fps/notes/ocarina-banana-state](../../research/fps/notes/ocarina-banana-state.md), "A. Banana Native, Ocarina, same SoC (Adreno 830), Qualcomm system driver" | TWD5; the Castle Town gate walk staged as YAD3 | D7.2, D6.5, D6.8, D18.13, D3.19 |
| Dead ends | [fps/notes/ocarina-banana-state](../../research/fps/notes/ocarina-banana-state.md), "Dead ends" | TWD6, TWD7 | D3.18, D3.6, D7.33 |
| 1. Position and targets | [fps/notes/prior-ocarina](../../research/fps/notes/prior-ocarina.md), section 1 | TWD8, TWD9 | C3.1, C7.1, D3.1, D3.3, D3.5, D3.6, D2.16, D11.22, B4.10 |
| 2. Bottleneck analysis | [fps/notes/prior-ocarina](../../research/fps/notes/prior-ocarina.md), section 2 | TWD10, TWD11, TWD12, TWD13, TWD14, TWD15 | D3.8, D3.9, D3.10, D12.46, L3.15, D18.13 |
| 3. Measurements | [fps/notes/prior-ocarina](../../research/fps/notes/prior-ocarina.md), section 3 | TWD16, TWD17, TWD18; Swap2-Native staged as TRD22, Keep GPU clock up and the Castle Town swap stall in other slices of this batch | D3.1, D3.3, D3.10, D3.19, D2.16, D6.10 |
| 4. Settings and their effect | [fps/notes/prior-ocarina](../../research/fps/notes/prior-ocarina.md), section 4 | TWD19; RAM saver and Soft textures staged as YED7, presets as YAD19 | D18.12, D18.22, D18.26, D3.8, D5.53, D7.28, D10.55, C6.2 |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| TWD1 | Banana Native's games on the DLSS stand-in (Fire Emblem, Star Fox, Fast Fusion) offer GSR 2, FSR 1, Bilinear and FSR 3.1 as upscalers; Ocarina's stand-in is SGSR 1 by default, so report 07's proposed "GSR 2 path" for Ocarina has nothing left to gain (Banana Native wiki, Settings-Performance, read 2 Dec 2026) | [doc] | report | [fps/notes/cross-framegen-upscaling](../../research/fps/notes/cross-framegen-upscaling.md), "Contradictions with the earlier reports" | link 18; adds to S11.4 and YAD20 (Bilinear against SGSR 1 changed nothing) |
| TWD2 | Banana Native PR #700's six killed runs (AYN Odin 2, 12 GB, Adreno 740, Android 13, Turnip, Ocarina at Lon Lon Ranch, 27 Nov 2026): at the arrival the game made 0.9–2.6 GiB of images in 10 s and the texture cache gave back only 26–800 MiB, so the images stayed at 1.1–1.8 GiB with MemAvailable at 0.7–1.0 GiB (the PR's text as quoted in the fact-check note, memory-stability-04) | [other] (AYN Odin 2) | repo | [fps/notes/cross-memory-stability](../../research/fps/notes/cross-memory-stability.md), "A. Ocarina on a 12 GB phone, low-memory kills (Banana Native PR #700, 27 Nov 2026)" | link 18; adds the arrival spike to D7.11 and YFD7 |
| TWD3 | The same PR's two passing runs with the full switch set: 1.5–1.7 GiB of images made and 0.6–1.3 GiB given back in the 10 s of the arrival, 0.7 GiB of images 10 s later, against 1.2–1.4 GiB in the killed runs | [other] (AYN Odin 2) | report | [fps/notes/cross-memory-stability](../../research/fps/notes/cross-memory-stability.md), "A. Ocarina on a 12 GB phone, low-memory kills (Banana Native PR #700, 27 Nov 2026)" | link 18; adds to D7.11 and YFD6 (what the switches change: the cache gives back as much as is made) |
| TWD6 | On 2 Dec 2026 Banana Native had no pull request for multi-threaded replay or draw batching; only the nx2android fork has a "Multithread replay" option, for its own ports | [doc] | report | [fps/notes/ocarina-banana-state](../../research/fps/notes/ocarina-banana-state.md), "Dead ends" | link 18; no upstream lever for the replay's per-draw cost (TWD11) is in sight |
| TWD7 | The `oot-perf`, `oot30-xlate`, `oot30-submit` and `oot-30fps` branches are not in Banana Native's public repository: they stayed in the previous lead's private repository | [doc] | report | [fps/notes/ocarina-banana-state](../../research/fps/notes/ocarina-banana-state.md), "Dead ends" | link 18; the barrier fix of TWD12 and the translator fix of TWD14 cannot be picked into an F7 build |
| TWD10 | With mesh draws off (`DM_VK_MESH=0`) on the maintainers' Adreno 840 phone (system driver, Banana's game note): Link's house 25.5 → 17.7–18.8 ms of GPU a frame, Kokiri Forest 50–55 → 36–38 ms; report 07 sums both as "about 7 ms", though the forest figures differ by 12–19 ms | [other] (Adreno 840 phone) | report | [fps/notes/prior-ocarina](../../research/fps/notes/prior-ocarina.md), section 2 | link 3; refines D3.8 ("mesh draws about 7 ms in house and forest") |
| TWD13 | Ocarina's submission time in Kokiri was 5–8 ms a frame on a Mac, against 25–55 ms of GPU time on phones, so report 07 ranks thread affinity low and pins the replay thread only if submission passes 10 ms | [other] (a Mac) | report | [fps/notes/prior-ocarina](../../research/fps/notes/prior-ocarina.md), section 2 | link 18; no phone submission figure exists (the owner's logs give CPU time per frame, D5.36) |
| TWD18 | Banana Native issues #397 and #405 report crashes in Hyrule Field and Dodongo's Cavern, besides the memory kills, as risks to a 20–30 minute Ocarina session (issue list as report 07 read it) | [report] | report | [fps/notes/prior-ocarina](../../research/fps/notes/prior-ocarina.md), section 3 | link 18; adds to D3.11 (the memory kills); whether either is fixed in v0.3.54 is not recorded |
| TWD19 | Full vegetation off moved Kokiri Forest's GPU time from 42.7 to 41.0 ms on the maintainers' Adreno 840 phone (system driver, Banana's wiki), about 4 % | [other] (Adreno 840 phone) | report | [fps/notes/prior-ocarina](../../research/fps/notes/prior-ocarina.md), section 4 | link 18; adds to D18.12 and C6.2 (Full vegetation off is part of Recommended and the frame-rate profile; its gain is small); staged again as TYD1 |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|
| TWL2 | The replay's fixed costs (occlusion queries 6.9 ms, event waits 3.5 ms, mesh draws 7–19 ms on an Adreno 840) are each larger than the 2–3.7 ms the upscaling presets save, and their fixes sit in branches that are not public; so no setting or pickable patch is known to recover them, and the outdoor 20 cap stands [inferred] | TWD10, TWD11, TWD7, D3.8 | link 18 (C6.2) |

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|
| TWO1 | What LSFG costs per game frame on the Fold 7's Adreno 830, on the system driver | Only if frame generation is ever wanted, after the floor runs: one cool session with `DM_LSFG_GPUTIME` set, which makes Banana Native log the generation pass's GPU time; expect about 2–3 ms at 2x, as on an Adreno 740 (YAD14) | phone, Lossless.dll, a cool start | Whether 2x generation fits inside a 33.3 ms frame in light scenes |

## Corrections found

- `research/fps/notes/ocarina-banana-state.md`, "A. Banana Native, Ocarina, same SoC …": the table gives Hyrule Field "18.2 (n = 4)" and GPU ranges of 25.7–26.2 ms (Kokiri path) and 23.4–24.1 ms (forest exit); the PR as quoted in `research/fps/notes/verification/ocarina-banana-state.verify.md` (banana-state-14) gives 17.2 fps at every fourth report (as D6.5 holds) and 25.9–26.2 and 23.9–24.1 ms at every third (as D6.8 holds). TWD5 keeps the quoted figures.
- `research/07-closing-open-challenges-banana-anka.md`, section 3.1 (relayed as prior-ocarina-19): "Mesh draws cost about 7 ms in both the house and the forest", but its own forest figures (50–55 → 36–38 ms) are a 12–19 ms drop (TWD10).
- `research/fps/notes/cross-memory-stability.md`, table A: "Images 10 s after the arrival 1.2–1.4 GiB" in the killed runs; the PR as quoted (memory-stability-04) says the images "stay at 1.1–1.8 GiB". Not a contradiction of the moment measured, but the wider range is the PR's.
- `research/fps/notes/cross-pacing-measurement.md`, "Contradictions …", item 2, and `research/fps/notes/prior-ocarina.md`, summary item 6: the cap list 60/30/20/15 is already corrected by D7.33 (60/45/40/30/20, 45 and 40 held at 30).
