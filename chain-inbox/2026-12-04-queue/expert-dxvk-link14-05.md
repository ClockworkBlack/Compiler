# expert/dxvk, link 14: DXVK's compile workers on a tiler, its pipeline checks, and dxbc-spirv's options and shader math on Turnip

> **Slice:** `expert-dxvk-link14-05` · **Prefix:** `VI` · **Sections:** 20 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 2 of 2 data lines (as staged: 13 of 17)

These sections finish DXVK's pipeline file (compile workers, the tile-based-driver view, its checks) and open the dxbc-spirv compiler file at the pin `736e80bedeb4` (dxbc-spirv `ffb2ce3d`): what DXVK 3.x removed and renamed for users, which compile options it passes on each Adreno driver, and how shader float math is set up on Turnip. The most important facts for the phone: upstream Turnip gives DXVK everything that avoids extra pipeline compiles (both GPL properties, the four dynamic states of extended dynamic state 3 that DXVK checks, shader module identifiers), and turns on DXVK's float-control path, with f16 denormals preserved on the A830 (an A8XX in Mesa). One upstream slip found: `d3d9.floatEmulation = False` behaves like Strict, against `dxvk.conf`'s 'Disable float emulation completely'; and one copied error text in DXVK's fragment-output library.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| 11. Compiler workers (dxvk_pipemanager.cpp) | [expert/dxvk/04](../../expert/dxvk/04-pipelines-and-shaders.md), section 11 | VID1 | D14.18 |
| 12. On a tile-based mobile driver | [expert/dxvk/04](../../expert/dxvk/04-pipelines-and-shaders.md), section 12 | VID2, VID3 | D14.19, D14.11 |
| Invariants | [expert/dxvk/04](../../expert/dxvk/04-pipelines-and-shaders.md), "Invariants" | nothing new: I1 to I8 are rules for DXVK developers on shader conversion, layouts, dynamic state and cache keys | — |
| Pitfalls | [expert/dxvk/04](../../expert/dxvk/04-pipelines-and-shaders.md), "Pitfalls" | VID4, VID5 | D14.33 |
| How to change it | [expert/dxvk/04](../../expert/dxvk/04-pipelines-and-shaders.md), "How to change it" | nothing new: steps for a DXVK developer adding a fix-up, a compile option or a dynamic state | — |
| How to check | [expert/dxvk/04](../../expert/dxvk/04-pipelines-and-shaders.md), "How to check" | VID6 | D14.32, D14.36 |
| In flux at the pin | [expert/dxvk/04](../../expert/dxvk/04-pipelines-and-shaders.md), "In flux at the pin" | VID7 | — |
| Terms | [expert/dxvk/04](../../expert/dxvk/04-pipelines-and-shaders.md), "Terms" | nothing new: a glossary (base and optimised pipeline, linkage, library, spec-data buffer, early compile, layouts) | — |
| Not covered | [expert/dxvk/04](../../expert/dxvk/04-pipelines-and-shaders.md), "Not covered" | VIO1 | — |
| 1. The model in one screen | [expert/dxvk/05](../../expert/dxvk/05-dxbc-spirv-compiler.md), section 1 | VID8 | D14.20 |
| 2. Map | [expert/dxvk/05](../../expert/dxvk/05-dxbc-spirv-compiler.md), section 2 | nothing new: a file index of dxbc-spirv | — |
| 3. What it replaced, and what changed for users | [expert/dxvk/05](../../expert/dxvk/05-dxbc-spirv-compiler.md), section 3 | VID9, VID10 | D14.20, D14.21 |
| 4. The IR (subprojects/dxbc-spirv/ir/ir.h, subprojects/dxbc-spirv/ir/ir.md) | [expert/dxvk/05](../../expert/dxvk/05-dxbc-spirv-compiler.md), section 4 | nothing new: the IR's rules for compiler developers (SSA, literals, types, flags, scoped flow, serialisation); no option, driver or phone dependence | — |
| 5. The passes, in the order legalizeIr() runs them | [expert/dxvk/05](../../expert/dxvk/05-dxbc-spirv-compiler.md), section 5 | nothing new: the internal pass order of `legalizeIr()`; it runs once per shader on a worker before caching (VHD8 of `expert-dxvk-link14-04`), so its cost is a background cost | D14.20 |
| 6. The options DXVK passes, and why | [expert/dxvk/05](../../expert/dxvk/05-dxbc-spirv-compiler.md), section 6 | VID11, VID12 | D14.4 |
| Floating point, denormals, NaN | [expert/dxvk/05](../../expert/dxvk/05-dxbc-spirv-compiler.md), "Floating point, denormals, NaN" | VID13, VID14 | — |
| Integer division | [expert/dxvk/05](../../expert/dxvk/05-dxbc-spirv-compiler.md), "Integer division" | VID15 | — |
| Float-to-int and f32-to-f16 | [expert/dxvk/05](../../expert/dxvk/05-dxbc-spirv-compiler.md), "Float-to-int and f32-to-f16" | VID16 | — |
| Min-precision | [expert/dxvk/05](../../expert/dxvk/05-dxbc-spirv-compiler.md), "Min-precision" | VID17 | — |
| Derivatives and control flow | [expert/dxvk/05](../../expert/dxvk/05-dxbc-spirv-compiler.md), "Derivatives and control flow" | nothing new: discard is lowered to demote and derivative ops are hoisted out of divergent flow, with no option or driver dependence | — |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| VID10 | `d3d9.useFP16` defaults to False since 94c313b5 (first in 3.0: 'Games are dumb and require mediump to actually be highp in too many places'), so DXVK 3.x runs Direct3D 9 shaders in 32-bit float unless it is set. | [doc] | src | [expert/dxvk/05](../../expert/dxvk/05-dxbc-spirv-compiler.md), section 3 | link 14; Direct3D 9 only; none of the phone's GTA V paths uses it |
| VID14 | `d3d9.floatEmulation` (DXVK, pin 736e80bedeb4): Auto is Strict on drivers DXVK trusts with 'mulz' (RADV, NVK, AMD open source from 2.0.316, Nvidia from 565.57.1) and the fast Enabled path elsewhere, Turnip and Qualcomm's driver included; `False` maps to `D3D9FloatEmulation::Disabled`, which no code tests, so it behaves like Strict although `dxvk.conf` says it will 'Disable float emulation completely'. | [doc] | src | [expert/dxvk/05](../../expert/dxvk/05-dxbc-spirv-compiler.md), "Floating point, denormals, NaN" | link 14; an upstream documentation slip beside D14.38's four, unreported; Direct3D 9 only |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|
| VIL1 | On upstream Turnip DXVK's remaining first-draw compiles reduce to the non-EDS3 cases (wireframe, conservative rasterisation, dual-source blending, interface mismatches, format-emulation swizzles) and the unqueued geometry or tessellation libraries; a library rebuild skips SPIR-V through module identifiers. On Qualcomm's stock driver none of this applies: no GPL, no EDS3. | VID2, VID1, D14.9, D14.8 | link 14; refines L14.5, C14.3 (adds to VHL2 of `expert-dxvk-link14-04`) |
| VIL2 | DXVK 3.x states its float modes on upstream Turnip and runs Direct3D 11 min-precision in real f16 there, with f16 denormals preserved on the A830; Qualcomm's .39 float properties are unread. A precision artefact that appears on one Adreno driver and not the other is therefore not by itself a driver bug: the two may get different SPIR-V float modes from DXVK. | VID11, VID13, VID17, VIO2 | link 14; a caution for driver A/B of GTA V's picture (C12.2, C14.3) |
| VIL3 | Moving GTA V's DXVK_CONFIG from 2.4.1-gplasync to a 3.x arm needs one check: keys that 3.0 removed are ignored without warning yet still listed under 'Effective configuration', so the log line alone does not prove an option acts. | VID9, D14.32, S14.6 | link 14; adds to O14.3 and C14.10 |
| VIL4 | Every DXVK build from a new commit (a WCP of master, a gplasync release) starts with an empty IR cache and, after a driver change, empty driver pipelines; so each arm of the DXVK A/B (D14.25) and each driver switch pays a full first-run compile, and only runs after it compare. | VID3, VID4, L14.6, D14.25 | link 14; confirms L14.6 with the mechanism |

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|
| VIO1 | Whether Turnip V30 and Qualcomm's .39 keep DXVK's pipelines across runs (their disk caches and module identifiers), and how long GTA V's first pass of an area compiles on each; no DXVK pipeline compile time has been measured on the phone. | Two runs of the same pass on one driver: DXVK_HUD `compiler,pipelines` and the late-frame verdict on the first and second pass; repeat on the other driver. | phone, game running | VIL4 in numbers; whether L14.6's 'second run' is enough on each driver |
| VIO2 | Qualcomm's 512.800.39 float-control properties (denormal independence, RTE and flush for f32, f16 denormals) and `shaderFloat16`. | A Vulkan Hardware Capability Viewer report on the phone's own driver, or its Banana Native log lines if it prints them. | phone, an app | VIL2: whether DXVK 3.x states float modes on the stock driver |

## Corrections found

None in the report. One upstream slip confirmed in DXVK's own files (VID14): `dxvk.conf` documents `d3d9.floatEmulation = False` as 'Disable float emulation completely', but `d3d9_options.cpp` maps it to `D3D9FloatEmulation::Disabled`, which no code reads, so it behaves like Strict; the report states this correctly.
