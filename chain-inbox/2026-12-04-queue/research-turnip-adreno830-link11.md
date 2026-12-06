# research/turnip-adreno830, link 11: what each app offers, two tracker issues, and the Mesa merge requests to follow

> **Slice:** `research-turnip-adreno830-link11` · **Prefix:** `YU` · **Sections:** 3 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 2 of 4 data lines

> **Folded into the chain on 6 Dec 2026:** YUD1 is chain D28.79 (the picker's sources only; GameNative's defaults are held by D16.13), YUD2 D28.80, YUD3 D28.81, YUD4 D28.82; YUL1 is L28.12. Chain link 28 (`chain/28-q-gpu-a.md`).

None of the ten Mesa merge requests on the watch list was in Mesa main on 3 Dec 2026: at the pinned `d6cc2dc` no commit carries their Part-of trailers, Turnip offers none of pipeline binaries, descriptor heaps or device-generated commands, and it still forces direct (sysmem) rendering for any render pass with tessellation. The chain holds four of them (!44464, !45973, !46687, !39751); the other six are staged here. Also new: where Dolphin, Eden and Linux containers take a driver from, and two tracker issues, one of which ties a BotW shrine corruption on the A830 to Turnip's occlusion queries.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| 2. What each app offers or ships | [turnip-adreno830/03](../../research/turnip-adreno830/03-community-builds.md), section 2 | YUD1, YUD2 | D16.13, D17.5, L12.10 (GameNative's defaults and `nolrz` for "gen8"), D18.12 (Banana's system driver for Ocarina from `0x80320000`), S12.4, S12.6, D11.43 (Eden) |
| Issues in community trackers that touch the A830 | [turnip-adreno830/05](../../research/turnip-adreno830/05-known-issues-and-measurements.md), "Issues in community trackers that touch the A830" | YUD3 | S12.6 (V39), D6.13 (the occlusion cause open on Qualcomm's driver) |
| Upstream merge requests to follow | [turnip-adreno830/07](../../research/turnip-adreno830/07-watch-list.md), "Upstream merge requests to follow" | YUD4, YUL1 | D12.38, D12.67, L12.12 (!44464), B12.7, D12.40 (!45973), D12.14, B12.6 (!46687), D12.75 (!39751), D12.54, D15.25 (descriptor heaps) |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| YUD1 | Banana Native's driver picker downloads from MrPurple666, K11MCH1, whitebelyash, Weab-chan, crueter/GameHub-8Elite-Drivers and StevenMXZ, and labels its list "Qualcomm 891.14 (recommended) and Turnip". GameNative's defaults beyond the 83x: Adreno 84x "Turnip Adreno Driver T26 (@Mr_Purple_666)", 85x "Rutabaga-26.10.10", 6xx/7xx "Turnip v26.2.0 R4"; any adrenotools zip can be imported. | [doc] | repo | [turnip-adreno830/03](../../research/turnip-adreno830/03-community-builds.md), section 2; [FPS note](../../research/fps/notes/ocarina-adreno830-driver-mesh.md), claim 34; chain D16.13 | link 12 and link 18 |
| YUD2 | Dolphin takes a driver at Graphics settings › GPU Driver, for the Vulkan backend only; Eden (Switch) has a GPU driver manager with a built-in fetcher, whose loader needs Qualcomm's KGSL, which the Fold 7 has; Termux and Linux containers use a system Mesa in the container (Termux packages or lfdevs builds), not adrenotools. | [doc] (a heldgames.com guide of Nov 2026 for Dolphin and Eden; the lfdevs README) | report | [turnip-adreno830/03](../../research/turnip-adreno830/03-community-builds.md), section 2 | link 12 and link 19 (Dolphin) |
| YUD3 | Banana Native #34, "[Adreno 830] Ocarina of Time: preparation issues, missing graphics, low FPS and crashes (Turnip Gen8 V39)", was closed on 9 Nov 2026 by a pull request. MrPurple666 #31, "BotW shrine corruption on A750/A830 — only with occlusion queries active", traces the fault to the occlusion-query and Z-mode interaction in Turnip. | [doc] (#34); [report] (#31) | report | [turnip-adreno830/05](../../research/turnip-adreno830/05-known-issues-and-measurements.md), "Issues in community trackers that touch the A830" | link 12 and link 6 |
| YUD4 | Watch list beyond the chain's four: !46729 (GMEM rendering with tessellation), !46400 (`VK_KHR_pipeline_binary`), !45146 (`VK_EXT_descriptor_heap`), !46204 (device-generated commands), !47010 and !47011 (2 Dec: large-image overflows; clean shutdown with VM_BIND). In Mesa at `d6cc2dc` (3 Dec 2026) none of the ten listed MRs has a commit with its `Part-of: …/merge_requests/<n>>` trailer; `src/freedreno/vulkan/tu_device.cc` lists `EXT_descriptor_buffer` (line 339) but none of `KHR_pipeline_binary`, `EXT_descriptor_heap`, `EXT_device_generated_commands`; and `use_sysmem_rendering()` returns true with reason "Uses tessellation shaders" for any render pass with tessellation (`tu_cmd_buffer.cc` lines 1508–1510). | [doc] | src | [turnip-adreno830/07](../../research/turnip-adreno830/07-watch-list.md), "Upstream merge requests to follow"; Mesa at `d6cc2dc` | link 12 and link 11 |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|
| YUL1 | Until !46729 lands, a game that tessellates runs every such render pass in direct (sysmem) mode on any upstream-based Turnip, which costs memory bandwidth on a tiled GPU; and until !46400, !45146 or !46204 land, vkd3d-proton on Turnip runs without pipeline binaries, descriptor heaps or device-generated commands. Neither can change before a Mesa build after 3 Dec. | YUD4, D12.54, D15.25 | link 12 and link 15 |

## Open items

None new (the watch list itself is the follow-up; D12.67 and D12.75 already track !44464 and !39751).

## Corrections found

None.
