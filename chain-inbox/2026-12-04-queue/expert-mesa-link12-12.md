# expert/mesa, link 12: Mesa outside the tree, and the routine Turnip changes that decide what a build has

> **Slice:** `expert-mesa-link12-12` · **Prefix:** `WV` · **Sections:** 19 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 10 of 13 data lines

> **Folded into the chain on 6 Dec 2026:** WVD1 is chain D30.74 (labelled [lead]: headlines only); WVD2 is D30.75; WVD3 and WVD4 are D30.13 and D30.14; WVD5 to WVD12 are D30.76 to D30.83; WVD13 is held by D22.29; WVL1 is L30.7 and WVL2 is L30.8; WVO1 is O30.8. Sections that staged nothing new are cited from M30.1 and M30.5.

The recipes are written for Mesa authors, but their exemplar commits date fixes that separate V30 (Mesa main of 25 Apr 2026) from current Turnip. The most important finding: a DirectX 12 game on Turnip needs a 2 GiB storage-buffer range, which upstream gives the A830 only since 10 Jun 2026 (WSD32), and the SSBO-emulation fallback that hides the smaller limit (games such as DOOM Eternal draw "All enemies ... invisible" without it) never acts on an A8xx and did not exist before 10 Jun either (WVD3, WVD4), so V30 most likely has neither. The 12 file's own rule, that dates are landing dates, confirms the author-date corrections of the slices `expert-mesa-link12-09` and `-10`.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| 13. Outside the tree | [expert/mesa/12](../../expert/mesa/12-bleeding-edge-2026.md), section 13 | WVD1 | D12.7 (gen 8 in Mesa 26.0) |
| Pitfalls | [expert/mesa/12](../../expert/mesa/12-bleeding-edge-2026.md), "Pitfalls" | WVD2 | D12.12, L12.3 (fixes without a trailer stay on main) |
| How to check | [expert/mesa/12](../../expert/mesa/12-bleeding-edge-2026.md), "How to check" | nothing new: the commands restate WUD6 (slice `expert-mesa-link12-11`) | — |
| In flux at the pin | [expert/mesa/12](../../expert/mesa/12-bleeding-edge-2026.md), "In flux at the pin" | nothing new: 26.3.2 untagged, the A8xx table and the vis-stream change are held | D12.66, WUD15 |
| Terms | [expert/mesa/12](../../expert/mesa/12-bleeding-edge-2026.md), "Terms" | nothing new: definitions only | — |
| Not covered | [expert/mesa/12](../../expert/mesa/12-bleeding-edge-2026.md), "Not covered" | nothing new: the fuse is read for V30's name | D12.73 |
| 1. The model in one screen | [expert/mesa/13](../../expert/mesa/13-recipes.md), section 1 | nothing new: the cache-key rule restates WUD4 and WSD14 | — |
| 2. Map | [expert/mesa/13](../../expert/mesa/13-recipes.md), section 2 | nothing new: a table of recipes | — |
| 3. A TU_DEBUG flag | [expert/mesa/13](../../expert/mesa/13-recipes.md), section 3 | WVD5 | — |
| 4. A drirc option and a per-application workaround | [expert/mesa/13](../../expert/mesa/13-recipes.md), section 4 | WVD3, WVD4, WVD6 | D15.15 (drirc prefer_sysmem by engine) |
| 6. A dynamic state | [expert/mesa/13](../../expert/mesa/13-recipes.md), section 6 | WVD7 | — |
| 7. A device id or a hardware quirk | [expert/mesa/13](../../expert/mesa/13-recipes.md), section 7 | WVD8 | D12.18, D12.72 (device names) |
| 8. A register definition fix | [expert/mesa/13](../../expert/mesa/13-recipes.md), section 8 | WVD9 | — |
| 9. A NIR lowering pass in the Turnip/ir3 path | [expert/mesa/13](../../expert/mesa/13-recipes.md), section 9 | WVD10, WVD11 | — |
| 11. A tracepoint | [expert/mesa/13](../../expert/mesa/13-recipes.md), section 11 | WVD12 | — |
| 12. A tiling or LRZ bug fix | [expert/mesa/13](../../expert/mesa/13-recipes.md), section 12 | WVD13 | D12.12, D12.60 (LRZ fixes on main only), WUD15 |
| 13. A CI expectation or flake | [expert/mesa/13](../../expert/mesa/13-recipes.md), section 13 | nothing new: no A8xx expectation files, as WUD1 says | — |
| 14. A stable backport | [expert/mesa/13](../../expert/mesa/13-recipes.md), section 14 | nothing new: the pick process; its consequence for the phone is L12.3 | L12.3 |
| Invariants | [expert/mesa/13](../../expert/mesa/13-recipes.md), "Invariants" | nothing new: rules for writing the file | — |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| WVD1 | Phoronix headlines (read on its search page, 3 Dec 2026, articles unread): "Adreno Gen 8 Vulkan Graphics Merged For Mesa 26.0 To Support The Snapdragon X2" (20 Jan 2026), matching `a9f05399ae4` landing that day; and Valve's foveated-rendering work for Turnip on the Steam Frame (30 Sep 2026). | [report] | report | [expert/mesa/12](../../expert/mesa/12-bleeding-edge-2026.md), section 13 | link 12; agrees with D12.7; the Steam Frame is also why VKD3D-Proton 3.1 caters to Qualcomm (D15.26) [inferred] |
| WVD2 | Mesa's stable process nominates a main commit only if it carries a usable `Fixes:`, `Backport-to:` or `Cc: mesa-stable` trailer (`resolve_nomination()`, `bin/pick/core.py`); the A8xx fixes `cc656a6ce1e` (landed 12 Nov 2026) and `2ce86eedc5d` (4 Nov, partial LRZ fast clear) carry none and are in no release branch at the pin. | [doc] | src | [expert/mesa/12](../../expert/mesa/12-bleeding-edge-2026.md), "Pitfalls" | link 12; confirms L12.3 by mechanism: those fixes reach a release only with 27.0 |
| WVD3 | Turnip's drirc option `tu_enable_ssbo_emulation` takes effect only when the part's `max_storage_buffer_range_bytes` is below `TU_D3D12_MAX_STORAGE_BUFFER_RANGE_BYTES` (2^31 − 1, `tu_common.h`; check in `tu_device.cc`); A8xx has the full 2^31 − 1 since `652864e385f` (10 Jun 2026), so the option does nothing on an Adreno 830 in current Mesa. | [doc] | src | [expert/mesa/13](../../expert/mesa/13-recipes.md), section 4 | link 12 and link 15; with WSD32: before 10 Jun 2026 A8xx had 128 MiB and no emulation option existed (WVD4), so V30 most likely lacks both [inferred] |
| WVD4 | Turnip's SSBO-emulation option came with `9b322347264` "Add option to raise the maximum SSBO size" (landed 10 Jun 2026, 26.2) and is forced on by `00-turnip-defaults.conf` for every vkd3d-proton game that reports Unreal Engine 5 (`a799b0baca9`, 22 Oct 2026) and for named games, whose comments say what breaks without it on the 128 MiB limit: DOOM Eternal "All enemies are invisible", Ratchet and Clank: Rift Apart "All moving objects disappear". | [doc] | src | [expert/mesa/13](../../expert/mesa/13-recipes.md), section 4 | link 12 and link 15; the failure a DirectX 12 game shows when a Turnip reports 128 MiB storage buffers: missing geometry, not a crash; relevant to GTA V Enhanced on V30 (WSO1) |
| WVD5 | `TU_DEBUG=gmem_warmup` (landed 28 Aug 2026, 26.3) preallocates VSC pitches of 0x4000 and 0x80000 instead of 0x1000 and 0x4000 so the first frames do not grow them; it is for performance testing and absent from V30 by date. | [doc] | src | [expert/mesa/13](../../expert/mesa/13-recipes.md), section 3 | link 12; not a fix; a flag GameNative's V30 would ignore silently (WTD15) |
| WVD6 | Turnip's drirc rules match the name the application gives Vulkan (`application_name_match`, a regular expression; under DXVK and VKD3D-Proton the `.exe` name) or the engine (`engine_name_match`); Turnip moved its options to the generator `tu_drirc_gen.py` on 2 Jun 2026 (`aa26be6ea94`). | [doc] | src | [expert/mesa/13](../../expert/mesa/13-recipes.md), section 4 | link 12; a per-game rule for GTA5.exe would apply only in builds that carry it; none exists at the pin [inferred from the conf file] |
| WVD7 | Turnip implemented `VK_EXT_primitive_restart_index` on 14 Jul 2026 (`f66e3d74cb3`, 26.2), after V30's base. | [doc] | src | [expert/mesa/13](../../expert/mesa/13-recipes.md), section 6 | link 12; one more extension V30 most likely lacks [inferred] |
| WVD8 | Mesa named the A830 differently per kernel until `712e23c1b30` (landed 25 Nov 2026): drm/msm's fuse-less `0xffff44050001` was "Adreno (TM) 830v1", KGSL's `0x44050001` "Adreno (TM) 830"; the device name is also the Vulkan device name that drirc rules and tools may match. | [doc] | src | [expert/mesa/13](../../expert/mesa/13-recipes.md), section 7 | link 12; no effect under KGSL, where the name was always "Adreno (TM) 830" (D12.18, D12.72 hold) |
| WVD9 | Turnip's gen8 texture descriptor field `TEX_LINE_OFFSET` was written in the wrong unit (it is in bits on A8xx) until `7ea5e51c8a3` (landed 2 Sep 2026, 26.3, `Fixes: eee7a6fb358`, the gen8 descriptor commit). | [doc] | src | [expert/mesa/13](../../expert/mesa/13-recipes.md), section 8 | link 12; V30 (base 25 Apr) predates it unless its fork carries the fix [inferred]: a texture fault class to keep in mind for O12.3's screenshots |
| WVD10 | Turnip's alpha-to-coverage emulation (`e1fd5a4a573`, landed 20 Mar 2026, 26.1) replaces the hardware's, which "gives visually poor results for many games", and `00-turnip-defaults.conf` turns it on for every DXVK and vkd3d engine. | [doc] | src | [expert/mesa/13](../../expert/mesa/13-recipes.md), section 9 | link 12 and link 14; in V30 by date; with WUD21 |
| WVD11 | Turnip's fix `24d7df7bc96` (landed 8 Nov 2026, main) lowers terminate to demote in fragment shaders, because terminated fibers "incorrectly participated in subsequent subgroup operations"; it `Fixes:` the quad-control exposure `825523d2eac` (18 Sep 2026, 26.3). | [doc] | src | [expert/mesa/13](../../expert/mesa/13-recipes.md), section 9 | link 12; a subgroup correctness fix that V38's base (19 Oct) lacks and AIO and R3 (Nov) have by date [inferred] |
| WVD12 | Turnip has a `concurrent_binning_barrier` tracepoint (`6b0df4b01a7`, Nov 2025) that marks concurrent-binning synchronisation points on a Perfetto or u_trace timeline. | [doc] | report | [expert/mesa/13](../../expert/mesa/13-recipes.md), section 11 | link 12; with WTD30, the trace that would show what V30's concurrent binning costs (L12.4) |
| WVD13 | On A8xx each LRZ slice has its own fast-clear bits (one per 128 bytes, padded to 256 bits, layers to 512), and when a fast clear needs more bits than the flag RAM holds only the slices that fit get any; `2ce86eedc5d` handles that case. | [doc] | report | [expert/mesa/13](../../expert/mesa/13-recipes.md), section 12 | link 12; the mechanism behind D12.12's "partial LRZ fast clears"; a fault only where LRZ is on (AIO and R3 without nolrz, L12.10) |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|
| WVL1 | If V30 reports the old 128 MiB storage-buffer range, a DirectX 12 game on it that binds larger buffers loses geometry silently, and no switch helps: the emulation option does not exist in V30 and would not act on an A8xx anyway. A current Turnip (AIO, R3) reports 2 GiB. The probe's 12_0 pass does not test this. | WVD3, WVD4, WSD32, D8.27, L12.4 | link 12 and link 15; adds a fourth V30-against-current difference to L12.4, pending WSO1 |
| WVL2 | A Turnip-side fix becomes usable on the phone only through a build of main after its landing date, or a 26.x release when the commit carries a trailer; for the A8xx fixes without trailers that is Mesa 27.0 or a community build. | WVD2, L12.3, L12.21 | link 12; confirms L12.21 |

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|
| WVO1 | Whether GTA V Enhanced shows missing objects on V30 that a current Turnip draws. | After Enhanced starts (O9.4), compare the same scene on V30 and a Banners-AIO with screenshots, as O12.3; read the probe's storage-buffer range first (WSO1). | game running, cool start | Whether V30 can stay GTA V Enhanced's starting driver (C12.3) |

## Corrections found

None.
