# research/upstream-dxvk, link 14: Direct3D 8 profiles, the source map, how the track was made and its sources

> **Slice:** `research-upstream-dxvk-link14-08` · **Prefix:** `JH` · **Sections:** 11 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 3 of 4 data lines (marked `src` or `repo`)

The finding that matters: upstream DXVK 2.7 and 2.7.1 hard-required `VK_KHR_pipeline_library` and refuse a GPU without it; 3.0 made it optional again (3a57d414, 4 May 2026), and 2.4.1 and 2.6.2 had it optional. A dump of Qualcomm's driver from another 8 Elite phone lacks that extension (staged as UUD7), and GameNative's public wrapper fakes it for DXVK from 2.7 (UUD9), which this requirement explains; on Turnip it is listed, so the V30 plan does not move. Everything else in these sections is a map, a method or a source list, already staged by the ZA to ZF slices or held by the chain.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| D3D8 games (39) | [upstream-dxvk/14a](../../research/upstream-dxvk/14a-app-profile-list.md), "D3D8 games (39)" | JHD1; the counts staged as ZED10, ZED13; the other Direct3D 8 options as ZED7 | — |
| 1. Where to look for… | [upstream-dxvk/21](../../research/upstream-dxvk/21-source-map.md), section 1 | nothing new: a map of which file answers which question | — |
| 2. src/dxvk: the backend (69 file stems, about 76,000 lines with HUD and shaders) | [upstream-dxvk/21](../../research/upstream-dxvk/21-source-map.md), section 2 | nothing new: line counts per file of a map; the totals staged as ZAD4, the remaining GLSL as ZBD24 | — |
| 4. Support code | [upstream-dxvk/21](../../research/upstream-dxvk/21-source-map.md), section 4 | nothing new: a map; NEON helpers staged as VDD2 and VED22, the window-system back ends as ZAD5 | — |
| 5. dxbc-spirv (subprojects/dxbc-spirv, about 76,000 lines with tests) | [upstream-dxvk/21](../../research/upstream-dxvk/21-source-map.md), section 5 | nothing new: line counts of a map; the IR and its passes staged as ZBD12, ZBD13, the size as ZAD4 | D14.20 |
| How this was done | [upstream-dxvk/README](../../research/upstream-dxvk/README.md), "How this was done" | nothing new: method only; the track's rules staged as ZFD17, ZFD18 | — |
| Corrections made while writing | [upstream-dxvk/claims-ledger](../../research/upstream-dxvk/claims-ledger.md), "Corrections made while writing" | JHD2, JHD3; the bridge rename staged as ZED7, the `samplers` HUD date as ZED9, Sarek's 1.14.0 as ZFD9 | D14.3 (contested for 2.7.x by JHD3) |
| Earlier repository claims this folder changes | [upstream-dxvk/claims-ledger](../../research/upstream-dxvk/claims-ledger.md), "Earlier repository claims this folder changes" | nothing new: the ARM64X recipe and archives held; 3.0.1's dates staged as ZFD15, the hub packages as ZFD12 | D2.33, D2.34, D14.42 |
| Primary sources read locally (cloned 2 December 2026) | [upstream-dxvk/sources](../../research/upstream-dxvk/sources.md), "Primary sources read locally (cloned 2 December 2026)" | nothing new: a source list; Proton's pin staged as YZD2, Valve's fork as YZD12 and ZFD7, dxbc-spirv's start as ZBD11 | — |
| DXVK release pages | [upstream-dxvk/sources](../../research/upstream-dxvk/sources.md), "DXVK release pages" | nothing new: a source list; the 3.0 to 3.0.2 re-upload staged as ZFD15 | — |
| Forks, packagers and neighbours (project pages read on 2 December 2026) | [upstream-dxvk/sources](../../research/upstream-dxvk/sources.md), "Forks, packagers and neighbours (project pages read on 2 December 2026)" | JHD4; dxvk-async's archive staged as PD10, the hub as ZFD12; vkd3d-proton 3.0's frame-rate variables re-read at the source (v3.0 `swapchain.c` reads only `VKD3D_FRAME_RATE`, v2.14.1 also `DXVK_FRAME_RATE`) and the same as the chain | D15.32 |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| JHD1 | DXVK's Direct3D 8 option `d3d8.textureUAFGuard` (default false, `d3d8_options.cpp` line 63 at 736e80b; added by f1fa1a53, 18 Jun 2026, first in v3.0) guards against a texture use-after-free; two profiles set it, Age of Pirates: Caribbean Tales and Age of Pirates 2, which "crash due to a texture UAF otherwise" (`config.cpp`). | [doc] | src | [upstream-dxvk/14a](../../research/upstream-dxvk/14a-app-profile-list.md), "D3D8 games (39)" | link 14; adds to ZED7 (staged: the other Direct3D 8 options) |
| JHD2 | DXVK's "Don't hard-require KHR_pipeline_library" is commit 3a57d414 on master (4 May 2026, first in v3.0); 5d62622c, the same change on the same day, is only on the `proton-11` branch (both read in DXVK's history at 736e80b). | [doc] | src | [upstream-dxvk/claims-ledger](../../research/upstream-dxvk/claims-ledger.md), "Corrections made while writing" | link 14 |
| JHD3 | Upstream DXVK 2.7 and 2.7.1 list `VK_KHR_pipeline_library` as required (`ENABLE_EXT(khrPipelineLibrary, true)` in `dxvk_device_info.cpp`, from commit 5a4d8921 of 2 Jun 2025), so `checkDeviceCompatibility()` refuses a GPU without it with "Device does not support required feature 'khrPipelineLibrary'"; in 2.4.1 and 2.6.2 the extension is Optional, and from 3.0 it is not required again (3a57d414). Read at the tags in DXVK's history. | [doc] | src | [upstream-dxvk/claims-ledger](../../research/upstream-dxvk/claims-ledger.md), "Corrections made while writing" | link 14; contradicts D14.3 for 2.7.x only: D14.3's "every required extension is listed" was judged against today's list, and 2.7.x requires one more that Qualcomm's 512.800.72 dump lacks (UUD7, staged) |
| JHD4 | DXVK-GPLALL (Digger1955) was formerly called dxvk-gplasync-lowlatency, by its README as the DXVK track read it on 2 Dec 2026. | [doc] | report | [upstream-dxvk/sources](../../research/upstream-dxvk/sources.md), "Forks, packagers and neighbours (project pages read on 2 December 2026)" | link 14; adds to ZFD7 and ZFD13 (staged: GPLALL among the async forks) |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|
| JHL1 | On Turnip, which lists `VK_KHR_pipeline_library` (Mesa main `tu_device.cc`), the 2.7.x requirement changes nothing, so the V30 order of C14.4 stands. On Qualcomm's own driver an upstream 2.7 or 2.7.1 starts only if the driver or GameNative's wrapper supplies the extension: GameNative's public wrapper fakes it for DXVK from 2.7 (UUD9), which is why that fake exists, and 3.x would not need it. So in a Legacy System-driver fallback (C14.3), gplasync 2.7.1-1 is the one arm of C14.4's list that can fail at device creation, if it keeps upstream's requirement and the phone's wrapper does not fake it. | JHD3, JHD2, D14.3, C14.3, C14.4 | link 14 (C14.3, C14.4) |

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|
| JHO1 | Whether the phone's Qualcomm driver 512.800.39, as GameNative's wrapper shows it, lists `VK_KHR_pipeline_library`, and whether dxvk-gplasync 2.7.1-1 keeps upstream 2.7.1's requirement. We expect the driver itself to lack it (the 512.800.72 dump of another 8 Elite phone does) and the wrapper to fake it, as the public wrapper does; no basis for gplasync. | The Vulkan capability report of open item 1 for the driver; gplasync's `dxvk_device_info.cpp` at its v2.7.1-1 tag; or the DXVK info log of a System-driver run, looking for "Skipping: Device does not support required feature 'khrPipelineLibrary'" | phone (capability viewer) or reading only | whether gplasync 2.7.1-1 can be the Direct3D 11 fallback's DXVK on the System driver |

## Corrections found

- Chain D14.3 says every extension DXVK requires is listed by Qualcomm's driver on other phones. That holds for DXVK 3.x and 2.6 and earlier, not for 2.7 and 2.7.1, which also require `VK_KHR_pipeline_library` (JHD3), absent from the 512.800.72 dump (UUD7).
