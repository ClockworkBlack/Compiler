# expert/dxvk, link 14: dxbc-spirv's robustness and tessellation rules, its tools, and the Direct3D 11 front end's device, binding and state objects

> **Slice:** `expert-dxvk-link14-06` · **Prefix:** `VJ` · **Sections:** 20 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 2 of 2 data lines (as staged: 11 of 18)

These sections close the dxbc-spirv compiler file and open DXVK's Direct3D 11 and DXGI front end at the pin `736e80bedeb4`: how out-of-bounds scratch and tessellation factors are made safe, why a Fold 7 never reports feature level 12_1 through DXVK, how a shader conversion failure ends a compile worker silently, and how the Direct3D 11 front end creates the device, filters and batches calls, and caches state objects. The most important finding for the phone: a game cannot learn through DXVK that it runs on a tiler or on unified memory (both flags are always FALSE), so any tiler-aware path in GTA V stays off; and DXVK's sampler options give two untested quality-for-speed levers (`d3d11.samplerAnisotropy`, `d3d11.samplerLodBias`) with exact conditions. No correction to the chain or the report; the report's dxbc-spirv commit hashes could not be re-read (the submodule clone is shallow) and are marked `report`.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| Uninitialised values and out-of-bounds scratch | [expert/dxvk/05](../../expert/dxvk/05-dxbc-spirv-compiler.md), "Uninitialised values and out-of-bounds scratch" | VJD1 | — |
| Raw and structured buffers | [expert/dxvk/05](../../expert/dxvk/05-dxbc-spirv-compiler.md), "Raw and structured buffers" | nothing new: buffer-kind choice by the device's alignment, staged as VID12 in `expert-dxvk-link14-05` | — |
| Tessellation and geometry | [expert/dxvk/05](../../expert/dxvk/05-dxbc-spirv-compiler.md), "Tessellation and geometry" | VJD2 | — |
| Compute synchronisation and ROVs | [expert/dxvk/05](../../expert/dxvk/05-dxbc-spirv-compiler.md), "Compute synchronisation and ROVs" | VJD3 | L14.18, D14.10 |
| Direct3D 9 | [expert/dxvk/05](../../expert/dxvk/05-dxbc-spirv-compiler.md), "Direct3D 9" | nothing new: the Shader Model 1–3 converter's three options; Direct3D 9 is not on any of the phone's game paths | — |
| 8. Analyses: dominance and divergence | [expert/dxvk/05](../../expert/dxvk/05-dxbc-spirv-compiler.md), section 8 | nothing new: compiler-internal analyses with no option or driver dependence | — |
| 9. Tests and tools, and reproducing a shader bug outside a game | [expert/dxvk/05](../../expert/dxvk/05-dxbc-spirv-compiler.md), section 9 | VJD4 | — |
| Invariants | [expert/dxvk/05](../../expert/dxvk/05-dxbc-spirv-compiler.md), "Invariants" | nothing new: rules for dxbc-spirv developers (pass order, invalid opcodes, what the cache may hold) | — |
| Pitfalls | [expert/dxvk/05](../../expert/dxvk/05-dxbc-spirv-compiler.md), "Pitfalls" | VJD5, VJD6 | — |
| How to change it | [expert/dxvk/05](../../expert/dxvk/05-dxbc-spirv-compiler.md), "How to change it" | nothing new: steps for dxbc-spirv developers; the owner files upstream, as D14.34 and C14.11 already say | D14.34 |
| How to check | [expert/dxvk/05](../../expert/dxvk/05-dxbc-spirv-compiler.md), "How to check" | VJD7 | — |
| In flux at the pin | [expert/dxvk/05](../../expert/dxvk/05-dxbc-spirv-compiler.md), "In flux at the pin" | nothing new: dxbc-spirv's weekly changes; the three bumps after 3.2 are VID7 in `expert-dxvk-link14-05` | — |
| Terms | [expert/dxvk/05](../../expert/dxvk/05-dxbc-spirv-compiler.md), "Terms" | nothing new: a glossary | — |
| Not covered | [expert/dxvk/05](../../expert/dxvk/05-dxbc-spirv-compiler.md), "Not covered" | nothing new: its one device question (Qualcomm's float controls) is VIO2 in `expert-dxvk-link14-05` | — |
| 1. The model in one screen | [expert/dxvk/06](../../expert/dxvk/06-d3d11-and-dxgi.md), section 1 | nothing new: the summary of sections 3 to 13; one CS thread per immediate context is VFD1 in `expert-dxvk-link14-02` | D14.16 |
| 2. Map | [expert/dxvk/06](../../expert/dxvk/06-d3d11-and-dxgi.md), section 2 | nothing new: a file index | — |
| 3. Device creation, identity and feature reporting | [expert/dxvk/06](../../expert/dxvk/06-d3d11-and-dxgi.md), section 3 | VJD8, VJD9, VJD10, VJD11 | L14.18 |
| 4. The context: state, redundancy filtering, lazy binding, draw batching | [expert/dxvk/06](../../expert/dxvk/06-d3d11-and-dxgi.md), section 4 | VJD12, VJD13 | D14.16 |
| 5. Immediate and deferred contexts, command lists | [expert/dxvk/06](../../expert/dxvk/06-d3d11-and-dxgi.md), section 5 | VJD14, VJD15 | — |
| 6. State objects and their caches | [expert/dxvk/06](../../expert/dxvk/06-d3d11-and-dxgi.md), section 6 | VJD16, VJD17, VJD18 | — |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| VJD3 | DXVK reports Direct3D 11 rasteriser-ordered views (`ROVsSupported`) only with `fragmentShaderPixelInterlock` (`d3d11_features.cpp`); Turnip at the Mesa pin does not expose `VK_EXT_fragment_shader_interlock`, so DXVK on Turnip reports neither ROVs nor feature level 12_1. | [doc] | src | [expert/dxvk/05](../../expert/dxvk/05-dxbc-spirv-compiler.md), "Compute synchronisation and ROVs" | link 14; confirms L14.18 ('neither has interlock for 12_1') for Turnip in DXVK's code |
| VJD5 | dxbc-spirv's `ArithmeticPass::Options::lowerUdiv` is declared (default false, `ir_pass_arithmetic.h`) but read nowhere in the passes, so unsigned division is always lowered whatever a caller sets (DXVK sets it true anyway). | [doc] | src | [expert/dxvk/05](../../expert/dxvk/05-dxbc-spirv-compiler.md), "Pitfalls" | link 14; a dead option in upstream dxbc-spirv; no effect on the phone |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|
| VJL1 | Through DXVK the Fold 7 looks to a Direct3D 11 game like a non-tiler with separate memory (both flags FALSE) at feature level at most 12_0 on Turnip, never 12_1; so GTA V Legacy picks its desktop paths, and every tiler saving must come from DXVK's own tiler mode (2.6 on) or the driver, not the game. | VJD9, VJD3, VJD8, L14.18, D14.5 | link 14; adds to L14.4 and C14.2 |
| VJL2 | GameNative's 2.4.1-gplasync lacks three dxvk-cs savings that later DXVK versions bring to a Direct3D 11 game: lazy binding (2.6), state-object freeing (3.0), and the tiler flush rules (2.6–3.0). A CPU-bound GTA V may gain from a newer arm for reasons other than the async model. | VJD12, VJD16, VFL1, D14.22 | link 14; adds to L14.15, O14.6 |
| VJL3 | Two Direct3D 11 options trade picture for GPU work without touching the game's settings: `d3d11.samplerAnisotropy` (lower anisotropy on linear samplers) and `d3d11.maxTessFactor` (lower tessellation). Both are untested and fit the 'one change per session' rule only after a baseline; neither caps frames. | VJD17, VJD2, C14.8, C7.3 | link 14; candidate S-lines beside S14.6, not defaults |

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|
| VJO1 | Whether GTA V Legacy records on Direct3D 11 deferred contexts and how often it creates samplers and state objects. | A DXVK_HUD with `cs,submissions,drawcalls` during play, or an apitrace on a PC (the owner's copy); nothing in the repository reads it. | phone, game running; or a PC | Whether VJD14, VJD15 and VJD16 matter for GTA V at all |
| VJO2 | Whether `d3d11.samplerAnisotropy` or `d3d11.maxTessFactor` changes GTA V Legacy's late-frame verdict on the phone. | One arm each after a baseline, from cool starts, through DXVK_CONFIG; f7 bench's verdict per arm and the 'Effective configuration' line. | phone, game running, a baseline | VJL3: whether either joins the settings |

## Corrections found

None.
