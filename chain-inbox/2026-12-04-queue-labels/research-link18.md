# research, link 18: the Switch 2 runners as reports 06, 07 and 10 found them (versions, Prepare, Anka, Swap2-Native)

> **Slice:** `research-link18` · **Prefix:** `KD` · **Sections:** 8 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 0 of 12 data lines (as staged: 0 of 27) (marked `src` or `repo`)

Little here is new, and none of it could be re-read at its origin: the runners' pages (Banana Native's Forgejo, GitHub projects) do not open from this container and no Banana Native source tree is pinned here. The most useful line is Swap2-Native's result on an Adreno 830 phone (about 30 fps in Kokiri Forest, 17–18 in the heaviest views, POCO F7 Ultra), which report 11 confirmed from that project's docs. The rest is version and Prepare detail (Hookshot, Longshot, Triforce, Echora, Recompia, Hokkaido; Banana's README game list and memory needs; Anka's first-start glitches and on-phone Prepare times) and five unchecked claims of report 10, one of which contradicts the chain's Prepare times (D3.12). Banana's licence, Prepare times, pipeline cache, hand-over, frame generation and the press figure are already in the chain.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| 1. Bottom line | [06-switch-2-games-natively-alongside-windows-stack](../../research/06-switch-2-games-natively-alongside-windows-stack.md), section 1 | KDD1, KDD2, KDD3, KDD4, KDD5, KDD6, KDD7 (v0.3.54 and the hand-over are D3.6, D18.3; the gate D3.7; GameNative's Proton D16.2, XLD5; the press figure D3.3; Hookshot's FSR 3.1 KCD27) | D3.3, D3.5, D3.6, D3.7, D16.2, D18.3 |
| 2.1 Comparison table | [06-switch-2-games-natively-alongside-windows-stack](../../research/06-switch-2-games-natively-alongside-windows-stack.md), section 2.1 | KDD8, KDD9, KDD10, KDD11 (licences D4.23, D18.37; the mesh lowering D3.9; Prepare's 20–45 min and 2–2.5 h D3.12; the AI-authorship note D3.17) | D3.4, D3.9, D3.12, D3.17, D4.23, D18.37 |
| 2.2 Notes per route | [06-switch-2-games-natively-alongside-windows-stack](../../research/06-switch-2-games-natively-alongside-windows-stack.md), section 2.2 | KDD12, KDD13, KDD14, KDD15, KDD16, KDD17 (Banana's figures D3.1, D18.10; the cache D3.21; trust D3.17; the backup S18.13; Anka on the POCO F8 Pro D3.4, D3.10; issues #12 and #16 D3.18; the 9 GiB pool D3.11; Hokkaido D4.32; Recompia D3.5) | D3.1, D3.4, D3.10, D3.11, D3.17, D3.18, D3.21, D18.10 |
| 2.3 Ranking for the Fold 7 | [06-switch-2-games-natively-alongside-windows-stack](../../research/06-switch-2-games-natively-alongside-windows-stack.md), section 2.3 | nothing new: a ranking resting on held lines (Banana first C3.1; Anka's 18-minute 12 GB session D3.4; the preview's caps YED7; kills on 12 GB D3.11) | C3.1, D3.4, D3.11, L3.18 |
| 3.3 Upscaling and frame generation | [06-switch-2-games-natively-alongside-windows-stack](../../research/06-switch-2-games-natively-alongside-windows-stack.md), section 3.3 | KDD18, KDD19 (the presets YAD19; the Xiaomi data point D3.13; the press figure D3.3; the latency reasoning KCL1) | D3.3, D3.13, D18.25, S18.9 |
| 3.4 Shaders, pipelines and Prepare | [07-closing-open-challenges-banana-anka](../../research/07-closing-open-challenges-banana-anka.md), section 3.4 | KDD20, KDD21 (the per-driver cache and prewarm D3.21, D18.44; the missing pipeline libraries and pipeline binary D11.51; DroidPlay's 51 to 7 min KDD10) | D3.21, D18.44, D11.51, C3.7 |
| 4.3 Per-driver prewarm service | [07-closing-open-challenges-banana-anka](../../research/07-closing-open-challenges-banana-anka.md), section 4.3 | nothing new: a build design that v0.3.54 already covers except the charging-and-idle timing (D3.21, D18.44) | D3.21, D18.44 |
| 1. Ocarina of Time (Switch 2 Remake — Title ID 0400486024DEC000) | [10-gemini-fact-check-of-research-archive](../../research/10-gemini-fact-check-of-research-archive.md), "1. Ocarina of Time (Switch 2 Remake — Title ID 0400486024DEC000)" | KDD22, KDD23, KDD24, KDD25, KDD26, KDD27 (Hookshot's PC needs D2.15, D3.5; HOOKSHOT-ARM and Triforce rejected B4.10; Anka's 14 fps D3.10; Ship of Harkinian D2.6) | D2.15, D3.5, D3.10, D3.12, D2.6, B4.10 |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| KDD4 | Banana Native v0.3.54's README lists 11 games: supported Donkey Kong Bananza, Mario Kart World, Pokopia, Fire Emblem, Star Fox and Mario Tennis Fever; experimental Ocarina, Fast Fusion, Hyrule Warriors, Wonder and Splatoon Raiders | [doc] | report | [06-switch-2-games-natively-alongside-windows-stack](../../research/06-switch-2-games-natively-alongside-windows-stack.md), section 1 | link 18; adds to D18.10 (Ocarina Experimental) |
| KDD8 | Banana Native's README asks for 12 GB of RAM or more, and 16 GB for Mario Kart World | [doc] | report | [06-switch-2-games-natively-alongside-windows-stack](../../research/06-switch-2-games-natively-alongside-windows-stack.md), section 2.1 | link 18; with D3.11 and L3.18 |
| KDD9 | Preparing a game on the phone in Banana Native leaves a pack of about 1 GB and needs about 2 GB of temporary space | [doc] | report | [06-switch-2-games-natively-alongside-windows-stack](../../research/06-switch-2-games-natively-alongside-windows-stack.md), section 2.1 | link 18; adds to D3.12 (20–45 min on the phone) |
| KDD10 | DroidPlay Core's desktop packer cut its post-processing from 51 to about 7 min with multiple cores; its v0.8.0–0.8.2 lower Switch 2 mesh shaders to compute on Snapdragon, and nxnative.org lists it at v0.8.13 | [doc] | report | [06-switch-2-games-natively-alongside-windows-stack](../../research/06-switch-2-games-natively-alongside-windows-stack.md), section 2.1 | link 18; prior art for C3.7 (Prepare on a PC) |
| KDD12 | Banana Native added inner and outer screen support for foldables in v0.3.40 | [doc] | report | [06-switch-2-games-natively-alongside-windows-stack](../../research/06-switch-2-games-natively-alongside-windows-stack.md), section 2.2 | link 18; with D18.27 and D18.41 (the unfold on this phone) |
| KDD18 | Banana Native's frame generation pauses below 10 fps | [doc] | report | [06-switch-2-games-natively-alongside-windows-stack](../../research/06-switch-2-games-natively-alongside-windows-stack.md), section 3.3 | link 18; adds to D18.25 |
| KDD20 | Anka Native found that an app killed by Android keeps no pipelines made since the cache's last save; report 07 proposes saving every 5 s | [report] | report | [07-closing-open-challenges-banana-anka](../../research/07-closing-open-challenges-banana-anka.md), section 3.4 | link 18; with D3.21 (Banana's per-driver cache) and L7.8 (memory kills) |
| KDD21 | Offline SPIR-V tuning gave mixed results: Banana Native's NoContraction and branchless helpers helped Turnip a lot, while Qualcomm's compiler rejects some valid SPIR-V, so the runner keeps per-driver adaptations rather than a blanket `spirv-opt -O` | [doc] | report | [07-closing-open-challenges-banana-anka](../../research/07-closing-open-challenges-banana-anka.md), section 3.4 | link 18; with YFD21 (staged: the 891.x foliage compute rejected with −13) |
| KDD23 | Report 10 says Hookshot v2.1.0 built natively for ARM64 Linux (HOOKSHOT-ARM) ran about 5 fps on an 11 GB Snapdragon handheld: 190 ms of GPU and 140 ms of CPU-GPU memory sync per frame, all 11 GB in use; no source given | [lead] | report | [10-gemini-fact-check-of-research-archive](../../research/10-gemini-fact-check-of-research-archive.md), "1. Ocarina of Time (Switch 2 Remake — Title ID 0400486024DEC000)" | link 4; with B4.10 (the port rejected; its repository archived 21 Nov 2026) |
| KDD24 | Report 10 says HeyListen, another PC recompile, transcodes ASTC textures to BC1/BC7 with a system-RAM BC cache (decoded textures 3.0 to 1.1 GB) and syncs memory with a single compute scatter-copy (2.19 to 0.81 ms); no source given | [lead] | report | [10-gemini-fact-check-of-research-archive](../../research/10-gemini-fact-check-of-research-archive.md), "1. Ocarina of Time (Switch 2 Remake — Title ID 0400486024DEC000)" | link 2; no chain line |
| KDD25 | Report 10 says Prepare's translation of Ocarina's about 42,000 shaders takes about 10–15 min on a computer or about 57–77 min on the phone; no source given | [lead] | report | [10-gemini-fact-check-of-research-archive](../../research/10-gemini-fact-check-of-research-archive.md), "1. Ocarina of Time (Switch 2 Remake — Title ID 0400486024DEC000)" | link 18; contradicts D3.12 (20–45 min in Banana, 2–2.5 hours in Anka on the phone), which rests on the runners' READMEs and wins |
| KDD26 | Report 10 credits Swap2-Native's speed to direct-write compute mesh shaders, coalesced write-tracking frees (fewer memory maps), a swap-aware texture-cache cap (ending sub-1 fps stalls in Castle Town), 3,666 pre-compiled pipelines, 1/20 s frame stepping under 30 fps and SGSR 2 upscaling; no source given | [lead] | report | [10-gemini-fact-check-of-research-archive](../../research/10-gemini-fact-check-of-research-archive.md), "1. Ocarina of Time (Switch 2 Remake — Title ID 0400486024DEC000)" | link 18; compare D7.33 (Banana's step holds at most 2 vsyncs at a 30 cap, never a 20 fps rung): Swap2-Native's step may differ; the rest unchecked; overlaps TXD15 (report 10's Swap2-Native feature list; TXD15 found neither "3,666" nor "SGSR 2" in Swap2's Ocarina note) |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|
| KDO1 | Where report 10's claims (KDD23–KDD27) come from | Look for them in report 11's evidence list and the named projects' pages when they can be opened | a desk read | whether any of them can leave [lead] |

## Corrections found

- Report 10 puts Prepare at 10–15 min on a computer and 57–77 min on the phone (KDD25); the chain's D3.12 (20–45 min in Banana, 2–2.5 hours in Anka, from the READMEs) stands.
- Report 06 (section 2.2) still says "changing the driver resets that cache", corrected in place on 3 Dec to one cache per driver (D3.21); nothing further.
