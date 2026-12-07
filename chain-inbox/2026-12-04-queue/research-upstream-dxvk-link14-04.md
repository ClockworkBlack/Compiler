# research/upstream-dxvk, link 14 (part 4): fullscreen and pacing checks, Direct3D 11's feature levels, contexts and map paths, and DXGI's adapters, IDs, memory and options

> **Slice:** `research-upstream-dxvk-link14-04` · **Prefix:** `ZD` · **Sections:** 20 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 1 of 3 data lines (as staged: 8 of 22)

These sections give the Direct3D 11 and DXGI behaviour beneath D14.10, D14.13, D14.15 and L14.18. Read again in DXVK master (736e80b), `GetMaxFeatureLevel()` confirms the ladder the chain uses (11_0 needs four core features, 11_1 logic ops and vertex stores, 12_0 tiled resources tier 2 and extra typed-UAV formats, 12_1 conservative rasterization and ROVs), and DXGI's memory figures are shown to be edited only when a heap is an exact multiple of 4 GiB, so the probe's 11,327 MB is the heap as Turnip reports it. One tiler-specific rule is new to the chain: DXVK ignores a game's explicit `Flush` while a tiler render pass is still unresolved.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| 8. Fullscreen behaviour | [upstream-dxvk/09](../../research/upstream-dxvk/09-presentation-pacing-latency-hdr.md), section 8 | ZDD1 | — |
| 9. VR | [upstream-dxvk/09](../../research/upstream-dxvk/09-presentation-pacing-latency-hdr.md), section 9 | nothing new: no VR runtime on the phone; `DXVK_NO_VR` is staged in slice link14-01 (ZAD11) | — |
| 10. Practical checklist for pacing problems | [upstream-dxvk/09](../../research/upstream-dxvk/09-presentation-pacing-latency-hdr.md), section 10 | ZDD2 | D14.26, D14.32, S14.2 |
| The short version | [upstream-dxvk/10](../../research/upstream-dxvk/10-d3d11-and-d3d10.md), "The short version" | ZDD3 | D14.10, D14.39 |
| 1. Device and feature levels | [upstream-dxvk/10](../../research/upstream-dxvk/10-d3d11-and-d3d10.md), section 1 | ZDD4, ZDD5, ZDD6 | D14.10, L14.18 |
| 2. Contexts | [upstream-dxvk/10](../../research/upstream-dxvk/10-d3d11-and-d3d10.md), section 2 | ZDD7 | D14.33 |
| 3.1 Buffers | [upstream-dxvk/10](../../research/upstream-dxvk/10-d3d11-and-d3d10.md), section 3.1 | ZDD8 | — |
| 3.2 Textures: the five map modes | [upstream-dxvk/10](../../research/upstream-dxvk/10-d3d11-and-d3d10.md), section 3.2 | ZDD9 | — |
| 3.3 Initial data and creation-time uploads | [upstream-dxvk/10](../../research/upstream-dxvk/10-d3d11-and-d3d10.md), section 3.3 | ZDD10 | D14.41 |
| 3.4 Views and formats | [upstream-dxvk/10](../../research/upstream-dxvk/10-d3d11-and-d3d10.md), section 3.4 | ZDD11 | D14.2 |
| 4. Pipeline state and draws | [upstream-dxvk/10](../../research/upstream-dxvk/10-d3d11-and-d3d10.md), section 4 | ZDD12 | D14.4 |
| 5. Queries, events, fences | [upstream-dxvk/10](../../research/upstream-dxvk/10-d3d11-and-d3d10.md), section 5 | ZDD13 | — |
| 6. Interop and extension interfaces | [upstream-dxvk/10](../../research/upstream-dxvk/10-d3d11-and-d3d10.md), section 6 | ZDD14 | — |
| 7. Video | [upstream-dxvk/10](../../research/upstream-dxvk/10-d3d11-and-d3d10.md), section 7 | ZDD15 | — |
| 9. Things that surprise people | [upstream-dxvk/10](../../research/upstream-dxvk/10-d3d11-and-d3d10.md), section 9 | ZDD16 | D14.13 |
| The short version | [upstream-dxvk/11](../../research/upstream-dxvk/11-dxgi.md), "The short version" | ZDD17 | D14.13, D14.15, D15.40 |
| 1. Factories, adapters, devices | [upstream-dxvk/11](../../research/upstream-dxvk/11-dxgi.md), section 1 | ZDD18, ZDD19 | D14.1 |
| 2. Vendor and device ID reporting | [upstream-dxvk/11](../../research/upstream-dxvk/11-dxgi.md), section 2 | ZDD20 | D14.15, S14.8 |
| 4. Outputs, monitors and modes | [upstream-dxvk/11](../../research/upstream-dxvk/11-dxgi.md), section 4 | ZDD21 | — |
| 6. DXGI options at a glance | [upstream-dxvk/11](../../research/upstream-dxvk/11-dxgi.md), section 6 | ZDD22 | D14.26, S14.4, S14.7, S14.8 |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| ZDD1 | Under Wine DXVK has no exclusive fullscreen: "fullscreen" is a borderless window and mode changes are emulated (hence its automatic limiter and present timing); since 2.4.1 a game leaves fullscreen on focus loss; `DXVK_FORCE_WINDOWED=1` forces Direct3D 9 swap chains windowed; on Windows DXVK disables exclusive fullscreen since 2.5.2 (`dxvk.allowFse = True` since 2.5.3). | [doc] | report | [upstream-dxvk/09](../../research/upstream-dxvk/09-presentation-pacing-latency-hdr.md), section 8 | link 14; on the phone GTA V's "fullscreen" is a Wine window in GameNative's X server, not a display mode change |
| ZDD7 | DXVK's Direct3D 11 contexts: `ExecuteCommandList` appends a deferred list's chunks to the immediate stream (cheap with `RestoreContextState = FALSE`); `D3D11_FEATURE_THREADING` reports driver command lists and concurrent creates for every vendor (`d3d11.exposeDriverCommandLists`, on); `d3d11.enableContextLock` forces locking for race debugging; `d3d11.reproducibleCommandStream` flushes only on explicit flushes. | [doc] | report | [upstream-dxvk/10](../../research/upstream-dxvk/10-d3d11-and-d3d10.md), section 2 | link 14; adds to D14.33 |
| ZDD16 | DXVK master (736e80b) `d3d11_context_imm.cpp`: in tiler mode, a game's explicit `Flush` is ignored while a render pass is still unresolved (`m_hasPendingUnresolvedPass`) or when `ignoreExplicitFlush` is set, so a submission does not split a tiled MSAA pass. | [doc] | src | [upstream-dxvk/10](../../research/upstream-dxvk/10-d3d11-and-d3d10.md), section 9 | link 14; adds to D14.6 (the tiler path's fewer splits): a 2.6+ behaviour absent from 2.4.1-gplasync |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|
| ZDL1 | From DXVK 2.6 on, a GTA V frame on either Adreno driver keeps a tiled MSAA pass in one submission even when the game calls `Flush` mid-pass; on the default 2.4.1-gplasync such a `Flush` splits the pass. This is one concrete way tiler mode can change GPU work per frame between C14.4's 2.4.1-gplasync and 2.7.1-1 arms, beside the async model. | ZDD16, D14.6, D14.21, L14.15 | link 14; refines L14.4 and L14.15 |

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|

## Corrections found

None.
