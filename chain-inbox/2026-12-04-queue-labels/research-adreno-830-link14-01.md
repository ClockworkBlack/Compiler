# research/adreno-830, link 14: the translation-layers note's claims (DXVK, VKD3D-Proton, GameNative's wrapper)

> **Slice:** `research-adreno-830-link14-01` · **Prefix:** `UU` · **Sections:** 2 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 3 of 5 data lines (as staged: 11 of 16) (marked `src` or `repo`)

Most of the note's 54 claims were folded into links 14 to 17 on 3 Dec or staged since (the probe's lines D15.4 to D15.7 and D15.34, the sparse and denorm rules D15.2 and D15.10, DXVK's gate and descriptor model D14.1 to D14.7, GameNative's defaults and launch order D17.1 to D17.17, the wrapper's renaming D16.22, BCn XOD8 and XPD15). The most useful new finding: upstream Turnip at the pinned Mesa tree gives the Adreno 830 both features VKD3D-Proton needs for shader model 6.7 (maximal reconvergence and quad control, since 8 Nov 2026), while V30's source branch has neither, so a Turnip built from Mesa main after that date would most likely raise the probe's 6.6 to 6.7. Also new, re-read at their sources: the level and shader-model rules, the Qualcomm 512.800.72 dump's memory types (so VKD3D-Proton reports no unified memory on Qualcomm's driver), and what the public GameNative wrapper fakes on Qualcomm's driver, a pipeline-library extension for DXVK 2.7 and newer among them. Five release-note lines could not be opened here and stay `report`.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| Claims | [adreno-830/notes/translation-layers](../../research/adreno-830/notes/translation-layers.md), "Claims" | UUD1, UUD2, UUD3, UUD4, UUD5, UUD6, UUD7, UUD8, UUD9, UUD10, UUD11, UUD12, UUD13, UUD14, UUD15, UUD16, UUL1, UUL2; DXVK's release dates are staged as ZMD1, its 3.0.1 and 3.1 tiler changes as VOD11 and VFD21, 3.2's eviction as VOD13, "no first-party support for Android" in the vulkan slices, gplasync's memory-defrag hint in the dxvk slices, GameNative's launch tips as in the fps slices, BCn as XOD8, XOD9, XPD15, the caches as XPD11 and XPD17, Zink and the OpenGL paths as XOD12 and XPD16, the push-constant limit in the dxvk slices | D15.2, D15.3, D15.4, D15.5, D15.6, D15.7, D15.10, D15.12, D15.18, D15.23, D15.26, D15.1, D15.32, D15.34, D15.40, D14.1, D14.2, D14.7, D14.13, D14.15, D14.19, D14.21, D14.28, D14.32, D17.1, D17.3, D17.7, D17.8, D17.16, D17.17, D17.19, D16.2, D16.14, D16.16, D16.19, D16.22, L16.18, D12.44, D12.57, L12.14, D12.72 |
| Contradictions with the repository | [adreno-830/notes/translation-layers](../../research/adreno-830/notes/translation-layers.md), "Contradictions with the repository" | nothing new: DXVK's 3.0 dates are staged as ZMD1; the frame-rate field and its removal are D17.8 and L14.13; the forced `nolrz` D17.7; `noconform` L12.14; the probe's creation lines L15.6; tiled resources on Turnip, not Qualcomm, L15.3 and C15.1; a typed `DXVK_CONFIG` replacing GameNative's D17.17 | D17.8, L14.13, D17.7, L12.14, L15.6, L15.3, C15.1, D17.17 |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| UUD8 | The same 512.800.72 dump reports maxBoundDescriptorSets 7; GameNative's default `ZINK_DEBUG=compact` keeps Zink to 4 descriptor sets. | [8E] (an SM8750 phone, Qualcomm 512.800.72) | src | [adreno-830/notes/translation-layers](../../research/adreno-830/notes/translation-layers.md), "Claims" | link 16; adds to XPD16 (OpenGL games only) |
| UUD9 | GameNative's public Vulkan wrapper (GameNative/mesa HEAD, `src/vulkan/wrapper/wrapper_physical_device.c` lines 459–479, fetched 4 Dec 2026), on Qualcomm's own driver only: for DXVK it hides VK_EXT_line_rasterization and, from DXVK 2.7, fakes VK_KHR_pipeline_library (which the 512.800.72 dump lacks); for clvk on drivers above 512.744 it turns off globalPriorityQuery; for every program it hides VK_KHR_shader_float_controls. | [doc] | src | [adreno-830/notes/translation-layers](../../research/adreno-830/notes/translation-layers.md), "Claims" | link 16; adds to D16.22 (the phone's wrapper package is most likely other code, L16.18) |
| UUD10 | The same wrapper file, for any driver: it offers present wait wherever the driver has timeline semaphores (line 149; `WRAPPER_DISABLE_PRESENT_WAIT` hides it), turns on textureCompressionBC and presentId, fakes VK_KHR_push_descriptor for DXVK and vkd3d when the driver lacks it (lines 612–621), raises the update-after-bind descriptor limits for them (line 1029), can raise maxPushConstantsSize to 256 for DXVK 2.6 and newer (lines 900–907, meant for Xclipse) and names the driver "Wrapper driver" (line 1025). | [doc] | src | [adreno-830/notes/translation-layers](../../research/adreno-830/notes/translation-layers.md), "Claims" | link 16; adds to D16.22 |
| UUD13 | dxvk-gplasync's README warns that the graphics pipeline library "can increase VRAM usage". | [doc] | report | [adreno-830/notes/translation-layers](../../research/adreno-830/notes/translation-layers.md), "Claims" | link 17; adds to D17.19 (the fork's other warnings) |
| UUD16 | GameNative's stored driver settings (`DEFAULT_GRAPHICSDRIVERCONFIG`, master of 3 Dec 2026) include `disablePresentWait=0`; at launch a Present Modes value with immediate adds `WRAPPER_MAX_IMAGE_COUNT=1`, Sync Every Frame adds `MESA_VK_WSI_DEBUG=forcesync`, and a GPU Name other than Device sets the wrapper's device name and IDs. | [doc] | report | [adreno-830/notes/translation-layers](../../research/adreno-830/notes/translation-layers.md), "Claims" | link 17; adds to D17.16 and S17.6 (under Gamescope the image-count variable is dropped anyway, D17.8) |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|
| UUL2 | On Qualcomm's own driver behind the public wrapper, DXVK 2.7 or newer would see a pipeline-library extension the driver does not have and no line rasterization; this touches only Legacy's System fallback (L15.8), and the phone's wrapper is most likely not this source (L16.18), so it is a thing to read in the first System run's DXVK log, not a known fault. | UUD9, UUD7, L15.8, L16.18, D14.32 | link 14 (O14.3's info run) |

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|

## Corrections found

- The note's claim 23 dates DXVK 3.0.2 by the feed's 23 July time; its verification gives 17 July 2026 (already staged as ZMD1).
- The note's claim 30 says two DXVK options go into `dxvk.conf`; GameNative's DXVKHelper never writes that file and builds one quoted string DXVK cannot read (verification, rows 30 and 31; already D17.17).
- The note's claim 15 gives the wrapper's float-control blanking as a second reason for shader model 6.0 on Qualcomm; the wrapper source also drops all subgroup operations, which would give 5.1, and is most likely not the phone's code (D16.22, L16.18). The fetched source confirms the Qualcomm-only float-control change (UUD9).
