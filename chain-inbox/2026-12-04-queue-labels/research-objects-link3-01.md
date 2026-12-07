# research/objects, link 3: pop-in, compiles, memory and fixed faults in Banana Native's history

> **Slice:** `research-objects-link3-01` · **Prefix:** `KR` · **Sections:** 11 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 9 of 17 data lines (as staged: 12 of 20) (marked `src` or `repo`)

The most important finding is upstream's own measurement of the cold-cache cost on an AYN Odin 3, re-read in PR #660: stock v0.3.51 skipped 6,109–22,634 draws on a fresh start and ran 41.2–51.2 ms a frame against 37.7–38.0 warm; the 200 ms waits cut the skips to 1,655–3,531 (KRD4). Ocarina's 3,587 effect compute programs are too many to prewarm, so a first effect costs up to 150 ms and may then be skipped; Qualcomm compiles of these took 1–4.5 s (KRD6–KRD8). Release v0.3.13 claimed about 26–30 fps in Kokiri Forest on Qualcomm's own driver, device unnamed (KRD18). Already held or staged: the Fold 7 Prepare of 35,045 shaders (THD8), the memory-map arena (D7.23, YPD4), the Lon Lon Ranch kills (D7.11, TWD2), the compile slots by available memory (TKD1). Not traced: the Galaxy S25 log at 58,437 maps and the 0 of 762 runs for #267.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| 2.1 Shaders built while you play | [objects/01](../../research/objects/01-symptoms-causes-fixes.md), section 2.1 | KRD1, KRD2, KRD3; the Fold 7 Prepare: nothing new, staged as THD8 | D18.34 (42,848 shaders) |
| 2.2 Draws skipped while pipelines compile | [objects/01](../../research/objects/01-symptoms-causes-fixes.md), section 2.2 | KRD4, KRD5; compile slots: nothing new, staged as TKD1 | D6.22, D6.30, D6.11 |
| 2.3 Effects missing or frozen the first time (compute) | [objects/01](../../research/objects/01-symptoms-causes-fixes.md), section 2.3 | KRD6, KRD7, KRD8 | — |
| 3.3 NPCs and awnings untextured or flat-coloured (a 3D texture read as a 2D array, #267) | [objects/01](../../research/objects/01-symptoms-causes-fixes.md), section 3.3 | KRD9 (the first report and the phone's logs are staged in slice research-objects-link6-02) | D6.16 |
| 3.10 Candidates found by other runners of the same game | [objects/01](../../research/objects/01-symptoms-causes-fixes.md), section 3.10 | KRD10, KRD11, KRD12 | — |
| 4.2 Textures late, blurry or reloading (texture cache and RAM saver) | [objects/01](../../research/objects/01-symptoms-causes-fixes.md), section 4.2 | KRD13, KRD14, KRD15 | — (RAM saver's caps: staged as XED9, YED7) |
| 4.3 Long sessions: memory maps and low-memory kills | [objects/01](../../research/objects/01-symptoms-causes-fixes.md), section 4.3 | KRD16, KRD17 | D7.23 and YPD4 staged (the arena, 45,498 maps after 185,000 frames); D7.11 (Lon Lon Ranch kills); D3.11 |
| 4.5 Smaller texture, terrain and HUD reports | [objects/01](../../research/objects/01-symptoms-causes-fixes.md), section 4.5 | KRD19, KRD20; the phone's damaged-file stand-in line is staged in slice research-objects-link6-02 | — |
| 6. Fixed problems (history) | [objects/01](../../research/objects/01-symptoms-causes-fixes.md), section 6 | KRD18 | D6.2 (the compute mesh path since v0.3.12), D6.27 (#772) |
| 4.6 Candidates from other runners, not yet seen on Banana | [objects/02](../../research/objects/02-gold-flash.md), section 4.6 | KRD10, KRD11, KRD12 (the same candidates as 01 section 3.10, plus the one-frame-in-70 sun figure in KRD12) | — |
| 7. Reporting upstream | [objects/04](../../research/objects/04-test-and-diagnosis.md), section 7 | nothing new: where to post and what a report holds (method) | D6.1 (no report from this phone is posted) |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| KRD1 | Since Banana Native v0.3.40 (16 Nov 2026) Prepare can skip the shaders and the app builds the ones a game needs while it plays; its notes say to expect a half-empty picture for a while on a game with no library, and that "Ocarina of Time needs a few sessions before the pop-in stops" | [doc] | src | [objects/01](../../research/objects/01-symptoms-causes-fixes.md), section 2.1 | link 18; adds to D18.34 |
| KRD2 | For eight games Banana ships a short starter list of the shaders a first start asks for, in the order asked (wiki, "Live shader building", at `f885e9e7`); the folder gives 547 for Ocarina, a count not in the part read | [doc] | src | [objects/01](../../research/objects/01-symptoms-causes-fixes.md), section 2.1 | link 18 |
| KRD3 | On Hokkaido, which embeds Banana's engine, a Galaxy S24+ user (Xclipse 940 GPU, not an Adreno) reported Ocarina's character overexposure and white glow gone after building all 42,848 shaders (Hokkaido issue #32, not opened here) | [other] (Galaxy S24+, Xclipse 940) | report | [objects/01](../../research/objects/01-symptoms-causes-fixes.md), section 2.1 | link 6; adds to D6.16 (rank 2) |
| KRD5 | Banana's background compiles run one at a time on Turnip and with RAM saver Strong, against up to four on Qualcomm's driver | [doc] | report | [objects/01](../../research/objects/01-symptoms-causes-fixes.md), section 2.2 | link 18; adds to TKD1 (staged) |
| KRD6 | Banana's Vulkan replay (v0.3.54; on `android` since 4 Dec only with `DM_VK_CS_ASYNC=1`) makes a compute pipeline it lacks in the background and the dispatch waits up to 150 ms for it (`DM_VK_CS_WAIT_MS`, live; one such wait at a time), then is skipped until it is made; Ocarina's library holds 3,587 effect compute programs (`cs_effect.bin`), too many to make ahead, so an effect seen for the first time compiles when it appears (`rendering.md`, compute pipeline entries) | [doc] | src | [objects/01](../../research/objects/01-symptoms-causes-fixes.md), section 2.3 | link 18 |
| KRD7 | On an Adreno 840 phone with Qualcomm 891.14 (15 Nov 2026), the Deku Seed shot's effect compute shader compiled for 3.5–4.4 s on the replay thread, three more of 3.5–4.4 s came at about frame 6,000; the picture and input stopped for that time (`rendering.md`, "A new compute pipeline stopped the frame for seconds") | [other] (an Adreno 840 phone) | src | [objects/01](../../research/objects/01-symptoms-causes-fixes.md), section 2.3 | link 3 |
| KRD9 | Issue #267's state on 2 Dec 2026: two legal fixes written up (a 3D sampler added by the translator, or copying the slices into a real 2D array), waiting for a save that reproduces it; the maintainers' Kokiri save never triggers it (0 of 762 runs); the reporter's patch only silenced the log line | [doc] | report | [objects/01](../../research/objects/01-symptoms-causes-fixes.md), section 3.3 | link 6; adds to D6.16 (rank 4) |
| KRD10 | In the PC recompiles Hookshot and HeyListen, a texture filled after the submit that samples it gave roofs, banners or ground another material's colours, or magenta or white lightmaps, for one frame, 8–35 s after arriving in an area; Banana's documented gate limit leaves the same one-frame window | [other] (PC recompiles) | report | [objects/01](../../research/objects/01-symptoms-causes-fixes.md), section 3.10 | link 6; adds to D6.16 |
| KRD11 | HeyListen, a PC recompile of the same game, carries two guards Banana lacks: `EDEN_NX2_LOCAL_ZERO` (developer; from NX2navi `ee6fbaf`) zeroes shader local memory the game's clustered-light loop reads before writing, and `RX_VK_METER_HOLD` (player; from Hookshot `53eb0441`) handles an exposure-meter read that comes before the frame's sums land (`docs/SWITCHES.md`, raw file, `main`) | [doc] | src | [objects/01](../../research/objects/01-symptoms-causes-fixes.md), section 3.10 | link 6; adds to D6.16 |
| KRD12 | The game sets the sun's visibility from occlusion counts; in another runner sunlight left the ground and the haze brightened for one frame in about 70; Qualcomm's zero counts may do the same in Banana, not measured | [other] (another runner, device not named) | report | [objects/02](../../research/objects/02-gold-flash.md), section 4.6 | link 6; adds to D6.13 |
| KRD13 | Banana v0.3.26 (15 Nov 2026): the texture cache's reserve follows the measured memory pressure (PR #326), and evictions can run on a per-frame budget (`DM_VK_PRUNE_MS`, PR #330) (release notes) | [doc] | src | [objects/01](../../research/objects/01-symptoms-causes-fixes.md), section 4.2 | link 18 |
| KRD14 | PR #524 (open on 4 Dec 2026) adds `low_ram_img_cache_max_mb 1280` and `low_ram_place_part_mb 64` to Ocarina's `game.tsv`: a 1,280 MiB texture-cache ceiling and smaller pool parts on phones with 12 GB or less; Preview builds carry it, this phone's 16 GB is outside it | [doc] | src | [objects/01](../../research/objects/01-symptoms-causes-fixes.md), section 4.2 | link 18 |
| KRD15 | An old fixed 512 MiB texture-cache limit made Ocarina evict about 250 MiB of textures in use every frame, 1.0–1.5 fps in Kokiri Forest on an Adreno 840 phone; with the memory pressure guard off, a permanent reserve dropped a Galaxy S24+ (Exynos 2400, RADV) to 0.8 fps (`memory.md`, per the folder; the figures not found there by search) | [other] (an Adreno 840 phone; Galaxy S24+) | report | [objects/01](../../research/objects/01-symptoms-causes-fixes.md), section 4.2 | link 18 |
| KRD16 | A Galaxy S25 log on v0.3.20 used 58,437 of 65,530 memory maps 32 s into Ocarina. Not found in #248 (no log) or #338 (54,322–57,807 at its counts); needs the issue that holds it | [lead] | report | [objects/01](../../research/objects/01-symptoms-causes-fixes.md), section 4.3 | link 10; adds to D3.11 |
| KRD17 | Saria's farewell adds a 650–770 MB burst of memory; a 12 GB AYN Odin 2 (Adreno 740, Turnip, RAM saver on) was killed at 852 and 919 s; images the GPU drew stay resident (0.7–1.2 GB) and Android killed the game at 12–20 % pressure, before Banana's heavy-pressure mark (#438, PR #700) | [other] (AYN Odin 2) | report | [objects/01](../../research/objects/01-symptoms-causes-fixes.md), section 4.3 | link 7; adds to D7.11 |
| KRD19 | Banana issue #563 (22 Nov 2026, open, no comments): on an AYN Odin 2 Max (Snapdragon 8 Gen 2, 16 GB, Android 13) with a custom driver on v0.3.50, Ocarina's grass texture turns brown after a few minutes of play | [other] (AYN Odin 2 Max) | src | [objects/01](../../research/objects/01-symptoms-causes-fixes.md), section 4.5 | link 6 |
| KRD20 | Banana's terrain write-back switch `DM_VK_TILED_WB` (live, default 0) writes rendered mips of block-linear textures back to their pool storage, for games that move such textures with the CPU (`docs/env_switches.tsv` at `f885e9e7`); the folder says it has never been run on Ocarina | [doc] | src | [objects/01](../../research/objects/01-symptoms-causes-fixes.md), section 4.5 | link 6 |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|
| KRL1 | A cold cache costs this game more than pop-in: on an Odin 3 stock v0.3.51 ran 3.2–13.5 ms a frame slower than warm for the rest of the run (41.2–51.2 against 37.7–38.0 ms), and still 0.4–2.3 ms slower with the 200 ms waits (38.4–40.0 ms). A test run on a cache that is not warm measures the warm-up, as C18.3 says, and its frame times run slower too | KRD4, KRD8, C18.3 | link 18 (C18.3) |

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|
| KRO1 | How long this phone's Qualcomm driver takes for Ocarina's first effect compute compiles, and whether an effect stays missing after the 150 ms wait; expected 1–4.5 s each, as on the Odin 3 and the Adreno 840 phone | In a warm-cache session, fire a Deku Seed shot once and read the log's `compute pipeline … not made in 150 ms` and `long compile` lines | The phone | Whether effects pop in on first use on this phone, and whether an effect compute seed would pay |

## Corrections found

None.
