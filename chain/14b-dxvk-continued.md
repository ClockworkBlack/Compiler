# Link 14, continued: DXVK: Direct3D 8 to 11 on Vulkan, what GTA V Legacy runs on

The rest of [link 14](14-dxvk.md), whose own file reached its budget on 8 December 2026. Its lines belong to link 14 and number on from that file's (`python3 kit/f7.py chain next 14`); the two files are one link, read in order. `f7 chain link 14` shows both.

## Data

| ID | Fact | Label | Source |
|---|---|---|---|
| D14.45 | GameNative's Wrapper changes what DXVK sees, for every driver: it always adds textureCompressionBC, depthClamp and others, sets `exts->KHR_present_wait = exts->KHR_timeline_semaphore`, and fakes `KHR_push_descriptor` for DXVK and vkd3d; on Qualcomm's driver it also disables VK_EXT_line_rasterization for DXVK, fakes VK_KHR_pipeline_library for DXVK 2.7+ and blanks the float controls. So a Capability Viewer report is not what DXVK sees; its info log is | [doc] (the wrapper's source at HEAD); [lead] (the package on the phone: L12.22) | [Adreno 830 notes](../research/adreno-830/notes/translation-layers.md), "Requirements: what each layer needs" |

## Where the sources disagree

- **Does DXVK 3.x need a Vulkan 1.4 driver?** No, 1.3 plus 53 features (D14.1, L14.1). GameNative's track and the root README said 1.4; both now carry a 3 Dec correction.
- **Does the container's DXVK frame-rate field work up to 2.x?** There is no such field, and GameNative removes DXVK_FRAME_RATE whatever set it (D17.42, D17.8), so no version is capped that way (C14.5). File 20 and FPS 04 say so; the track's README (finding 3) still speaks of the field.
- **Did the 2048 MB budget hold memory on the Mali phone?** No: 512 and 2048 failed, and 1024 held only beside three wrapper patches (D14.43). FPS 04 says so; file 20 (section 6) and D17.18 still credit the 2048 pair.
- **Is the swap chain mailbox whatever DXVK asks?** Not under Gamescope, which removes MESA_VK_WSI_PRESENT_MODE (D16.14, L14.12); file 20 now says so, and the log settles it (O14.2).
- **Do Qualcomm's drivers lack pipeline libraries?** The stock builds do, the phone's own included; the app-loaded 891.14 lists them (D14.8, D14.9). STATE and file 20 now say so.
- **Would a game on Qualcomm's driver plan for 11 GB?** No, about 15,100 MB; 11,327 MB is Turnip's heap (D11.19, L14.9). File 20's section 6 now carries the correction.
- **In which order should newer versions be tried?** One change per step, as L14.15 now orders it (corrected 8 Dec): file 20's own order (D14.25), which the manifest (B14.3) and STATE's open item 3 copy, changed the version and dropped async in one step from gplasync 2.7.1-1 to plain 3.1.1.

## Where the detail is

| ID | Topic | Read | What is there |
|---|---|---|---|
| M14.1 | The DXVK track: findings and chapters | [DXVK README](../research/upstream-dxvk/README.md), "The findings that matter most" | Eight findings for the phone, chapters 01 to 22 and the pinned commits. |
| M14.2 | What DXVK needs from a GPU | [DXVK 03](../research/upstream-dxvk/03-vulkan-requirements-and-device-selection.md), section 2 | The gate and the 53 required features with their use; the optional ones and what each loses (3); the per-driver table (7). |
| M14.3 | DXVK's decisions per Adreno driver | [DXVK 20](../research/upstream-dxvk/20-dxvk-on-the-fold-7.md), section 2 | Each decision for Turnip and for Qualcomm's driver, with its place in DXVK's code; section 4 has pacing and the cap. |
| M14.4 | Which DXVK for GTA V | [DXVK 20](../research/upstream-dxvk/20-dxvk-on-the-fold-7.md), section 7 | Each version from 2.4.1-gplasync to 3.2, why 2.5 may be the break point, and the A/B order. |
| M14.5 | Reading DXVK's log on the phone | [DXVK 20](../research/upstream-dxvk/20-dxvk-on-the-fold-7.md), section 9 | The three steps, the table of log lines and the HUD string. |
| M14.6 | Every DXVK option and variable | [DXVK 13](../research/upstream-dxvk/13-configuration-reference.md), section 3 | How configuration is resolved; the 24 variables, 111 options, HUD items and removed options. |
| M14.7 | Required and optional Vulkan rows | [DXVK feature table](../research/upstream-dxvk/data/vulkan-features.tsv) | 170 rows marked required (53) or optional (117), to check a driver's list against. |
| M14.8 | Debugging and measuring DXVK | [DXVK 17](../research/upstream-dxvk/17-debugging-and-profiling.md), section 1 | Logging, the HUD as a profiler, DXVK_DEBUG and hang mode, reproducibility, reporting upstream. |
| M14.9 | Every built-in app profile | [DXVK 14a](../research/upstream-dxvk/14a-app-profile-list.md), "D3D11" | All 258 profiles by API with their exact option strings; GTA V's is under Direct3D 11. |
| M14.10 | DXVK in the Adreno 830 report | [Adreno 830 report](../research/adreno-830/README.md), section 4.2 | Why Turnip for Legacy, the cap, DXVK_CONFIG in GameNative, DXVK 3.x as an experiment, the cache paths. |
| M14.11 | Which A830 driver lists which extension | [A830 lists](../research/turnip-adreno830/data/a830-vulkan-extensions-by-driver.tsv) | FauxVkDB's lists for two stock builds, 891.14 and the Turnip builds, from other phones. |
| M14.12 | DXVK 3.x as the Vulkan track reads it | [Vulkan 07](../research/vulkan/07-translation-layers.md), section 2 | What DXVK 3.x's code requires, its releases (section 1) and what it means for the Fold 7 (section 8). |
| M14.13 | GameNative's DXVK list | [GameNative 03](../research/gamenative/03-components-for-the-adreno-830.md), section 4 | The DXVK versions GameNative offers an Adreno 830, with its corrected 'needs Vulkan 1.4' note (D14.1). |
| M14.14 | The phone's own driver lines | [Banana Native log, 1 Dec](../research/12-fold7-heat-fix/logs/2026-12-01-233021-fold7-oot-banana-f7.log), "lines 141-164 and 368" | The system driver's identity, features, pipeline-library and memory lines. |
| M14.15 | ARM64EC and ARM64X DXVK builds | [DXVK 15](../research/upstream-dxvk/15-build-packaging-native-arm64x.md), section 4 | The cross files, packaging flags and CI jobs, and what the 3.2 release and its CI artifact hold (O14.9's answer). |

## Changed by later links

- Link 15's D15.40, D15.41: the probe's dxgi.dll is DXVK's by GameNative's code, and every listed DXVK is x86-64 (D14.15, D14.18, D14.40, L14.17).
- Link 17's D17.42: no DXVK frame-rate field; Wine's output kept only with a debug setting (L14.13, C14.5, S14.1).
- Link 2's D2.34 and D2.33 partly replaced D14.29 and answered O14.9.
