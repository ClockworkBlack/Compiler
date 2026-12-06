# expert/dolphin, link 19 (queued under link 11): Dolphin's Vulkan start-up, its driver-bug table and the 2026 driver work

> **Slice:** `expert-dolphin-link11` · **Prefix:** `QK` · **Sections:** 7 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 6 of 7 data lines (as staged: 23 of 26) (22 src, 1 repo)

> **Folded into the chain on 6 Dec 2026:** QKD1 is chain D19.133, QKD2 D19.134, QKD3 D19.135, QKD4 and QKD5 D19.136, QKD6 and QKD7 D19.62, QKD8 and QKD13 D19.137, QKD11 and QKD12 D19.138, QKD10 D19.139, QKD14 D19.140, QKD15 and QKD16 D19.141, QKD17 D19.142, QKD18 D19.143, QKD19 and QKD20 D19.144, QKD21 and QKD22 D19.145, QKD23 D19.146, QKD24 D19.147, QKD25 D19.148; QKD9 and QKD26 were left out as minor. QKL1–QKL3 are L19.35–L19.37; QKO1 is O19.14 and QKO2 is O11.25. PR numbers, the 7 Oct and 20 Apr dates and the 2 Apr merge date are not in the expert report and were not folded. Chain link 28 (`chain/28-q-gpu-a.md`).

How Dolphin brings up Vulkan on the Fold 7 and which of its driver-bug rows match, re-read at the pinned tree (`44f6a703cbf2`). These lines belong to link 19, with links to 11 and 12 where a driver property decides. The most important new facts: Dolphin asks for at most Vulkan 1.2, so it needs none of DXVK's 1.4-era extensions; its unrestricted-depth path needs both `VK_EXT_depth_clamp_control` and `VK_EXT_depth_range_unrestricted`, and by the community extension lists for the Adreno 830 no driver offers both (Qualcomm lacks the first, Turnip the second); and a driver A/B in Dolphin keeps the specialised-shader cache files, so colours must be judged only after the game's caches are deleted. The chain already holds the Qualcomm rows and the colour work-around's gate (D19.2–D19.4, D19.13, D19.14).

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| 3.2 Instance and device | [expert/dolphin/06](../../expert/dolphin/06-vulkan-backend.md), section 3.2 | QKD1–QKD5 | — |
| 4.2 Every Vulkan entry that can match on the Fold 7 | [expert/dolphin/06](../../expert/dolphin/06-vulkan-backend.md), section 4.2 | QKD6–QKD9 | D19.14 (the Qualcomm rows and their effects), D19.2, D19.4 (the colour work-around and its gate), D19.18 |
| 4.4 Adding an entry | [expert/dolphin/06](../../expert/dolphin/06-vulkan-backend.md), section 4.4 | QKD10 | — |
| 4.2 Vulkan, driver workarounds and other host graphics | [expert/dolphin/10](../../expert/dolphin/10-bleeding-edge-2026.md), section 4.2 | QKD11–QKD16 | D19.3 (2609a's blind version field), D19.15 (#14819), D19.16 (OpenGL first on Android) |
| 8. What to watch on a recent Snapdragon phone | [expert/dolphin/10](../../expert/dolphin/10-bleeding-edge-2026.md), section 8 | QKD17–QKD20 | D19.2 (release floor 2609b), D19.15 |
| 3.2 A graphics driver workaround | [expert/dolphin/11](../../expert/dolphin/11-recipes-and-pitfalls.md), section 3.2 | QKD21–QKD23 | D19.14 |
| 3.3 Using a Vulkan extension | [expert/dolphin/11](../../expert/dolphin/11-recipes-and-pitfalls.md), section 3.3 | QKD24–QKD26 | — |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| QKD5 | Dolphin's VMA allocator uses `VMA_ALLOCATOR_CREATE_EXTERNALLY_SYNCHRONIZED_BIT` and 64 MiB large-heap blocks (`preferredLargeHeapBlockSize = 64 << 20`, `CreateAllocator()`) | [doc] | src | [expert/dolphin/06](../../expert/dolphin/06-vulkan-backend.md), section 3.2 | link 19: memory grows in 64 MiB steps, relevant to the phone's memory pressure (L7.8) |
| QKD7 | `BUG_SLOW_OPTIMAL_IMAGE_TO_BUFFER_COPY` (Qualcomm, Android) makes `VKStagingTexture` blit a single-sample readback into a linear image with `vkCmdBlitImage` before the buffer copy (`Source/Core/VideoBackends/Vulkan/VKTexture.cpp`) | [doc] | src | [expert/dolphin/06](../../expert/dolphin/06-vulkan-backend.md), section 4.2 | link 19: EFB access (GN7.ini turns it on, D19.55) takes this extra blit on the system driver |
| QKD9 | Dolphin's driver-bug commits older than this clone's history show at the boundary commit `b191c0f7`; every listed Fold 7 row except `BUG_BROKEN_TEV_COLOR_ZERO` predates 2025 | [doc] | report | [expert/dolphin/06](../../expert/dolphin/06-vulkan-backend.md), section 4.2 | link 19: minor |
| QKD12 | `DriverDetails::Init()` applies a row when `m_versionstart <= m_version` (or −1) and `m_versionend > m_version` (or −1): start inclusive, end exclusive; for Vulkan the raw `driverVersion` is cast to double (`VulkanContext::InitDriverDetails()`), so ranges are in the driver's encoding (`0x802bc000` for Qualcomm) | [doc] | src | [expert/dolphin/10](../../expert/dolphin/10-bleeding-edge-2026.md), section 4.2 | link 19: the Fold 7's `0x80320027` is above `0x802bc000`, inside the gate (D19.4) |
| QKD16 | `f708ac2b` (merge `370585aa`, 7 Oct 2026, PR #14835) made Vulkan the default on Linux and kept OpenGL first on Android in `GetAvailableBackends()`; GLX was removed in `fc470915` (20 Apr 2026) | [doc] | src | [expert/dolphin/10](../../expert/dolphin/10-bleeding-edge-2026.md), section 4.2 | link 19: confirms D19.16; S19.2's per-game Vulkan stays needed |
| QKD22 | Dolphin maps RADV (`VK_DRIVER_ID_MESA_RADV`) to `VENDOR_MESA` and `DRIVER_R600`, so an AMD-official row does not hit RADV; vendor and driver fields, not the OS field, separate open from vendor drivers | [doc] | src | [expert/dolphin/11](../../expert/dolphin/11-recipes-and-pitfalls.md), section 3.2 | link 19: the same mechanism keeps Qualcomm rows off Turnip (D19.13) |
| QKD26 | The ordering Dolphin relies on: `PopulateBackendInfo()` resets `bSupportsUnrestrictedDepthRange`, `VulkanContext::Create()` sets it while selecting extensions, and `PopulateBackendInfoFeatures()` must not touch it (`VideoBackend::Initialize()` in `VKMain.cpp`) | [doc] | src | [expert/dolphin/11](../../expert/dolphin/11-recipes-and-pitfalls.md), section 3.3 | link 19: minor |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|
| QKL1 | After a driver A/B in Dolphin (system driver against Turnip, or a driver update across `0x802bc000`), the specialised-shader cache of the other arm can be reused when the host-config bits agree; delete the game's files in `Cache/Shaders` before judging colours or stutter on the new arm | QKD17, QKD12, D19.2 | link 19: a step for O19.2's driver A/B |
| QKL2 | Dolphin's unrestricted depth range is off on the Fold 7 whichever driver runs, by the extension lists of other Adreno 830 devices: neither driver offers both extensions. A depth difference between the two drivers in NFL Street comes from D32F against D24_S8 (QKD6), not from this path | QKD21, QKD24, QKD25, QKD6 | link 19: narrows L19.4's sources of a driver difference |
| QKL3 | Dolphin asks for Vulkan 1.2 only, so a Turnip build's Android strictness or SDK level (QFD9 of `expert-link14`) cannot hide anything Dolphin needs | QKD1 | link 19, link 12: unlike DXVK, Dolphin is safe on any Turnip that loads |

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|

## Corrections found

None.
