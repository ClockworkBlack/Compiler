# expert/mesa, link 12: Turnip's tests and bisecting, and what each 2026 Mesa release brought the A830

> **Slice:** `expert-mesa-link12-11` · **Prefix:** `WU` · **Sections:** 19 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 2 of 4 data lines (as staged: 17 of 22)

These sections date Turnip's 2026 features by landing and by release branch, which is how the chain's builds (V30 on main of 25 Apr 2026, V38 of 19 Oct, AIO of 24 Nov) can be told apart. The most important finding contradicts D12.55: on KGSL, Turnip offers `VK_EXT_present_timing` (and calibrated timestamps) only from `e4415d24616`, landed 11 Nov 2026 and on main only, not "since Mesa 26.1" (WUD10). Concurrent binning went off by default on 14 May 2026, after V30's base, which dates D12.20 and fits D12.19; and changing the driver package always invalidates the pipeline cache, so each driver arm's first run is a cold compile (WUD4).

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| 12. Tests | [expert/mesa/11](../../expert/mesa/11-debugging-and-testing.md), section 12 | WUD1, WUD2, WUD3 | — |
| 13. Bisecting a driver package on a phone | [expert/mesa/11](../../expert/mesa/11-debugging-and-testing.md), section 13 | WUD4 | — |
| 14. RenderDoc, validation and capture replay | [expert/mesa/11](../../expert/mesa/11-debugging-and-testing.md), section 14 | WUD5 | D10.34 (RenderDoc needs a debuggable app) |
| Invariants | [expert/mesa/11](../../expert/mesa/11-debugging-and-testing.md), "Invariants" | nothing new: restates WTD12, WTD16, WTD19 and WSD14 (staged in the slices `expert-mesa-link12-10` and `-09`) | — |
| Pitfalls | [expert/mesa/11](../../expert/mesa/11-debugging-and-testing.md), "Pitfalls" | WUL2 | D15.15 (prefer_sysmem) |
| How to change it | [expert/mesa/11](../../expert/mesa/11-debugging-and-testing.md), "How to change it" | nothing new: steps for adding a flag, a CI variant or a tracepoint upstream | — |
| How to check | [expert/mesa/11](../../expert/mesa/11-debugging-and-testing.md), "How to check" | nothing new: its adb commands restate WTD14 and WTD18 (slice `expert-mesa-link12-10`) | D12.42 |
| In flux at the pin | [expert/mesa/11](../../expert/mesa/11-debugging-and-testing.md), "In flux at the pin" | nothing new: u_trace, autotune and drm-shim dates with no phone consequence | — |
| Terms | [expert/mesa/11](../../expert/mesa/11-debugging-and-testing.md), "Terms" | nothing new: definitions only | — |
| Not covered | [expert/mesa/11](../../expert/mesa/11-debugging-and-testing.md), "Not covered" | nothing new: its open points (KGSL node, dump path) are WTO2 and WTD29 | — |
| 2. Map | [expert/mesa/12](../../expert/mesa/12-bleeding-edge-2026.md), section 2 | WUD6 | — |
| 3. The release train, and what each release brought Turnip | [expert/mesa/12](../../expert/mesa/12-bleeding-edge-2026.md), section 3 | WUD7, WUD8, WUD9 | D12.7 (26.0 gen8, 26.1 A830), D12.13 (calendar), D12.8 (26.1 notes) |
| 5. Features: what Turnip has, and what it lacks | [expert/mesa/12](../../expert/mesa/12-bleeding-edge-2026.md), section 5 | WUD10, WUD11, WUD12, WUD13 | D12.14 (no mesh or ray-tracing pipelines), D12.54 (no descriptor heaps), D12.16 (ray queries need the fuse) |
| 6. Tiling, the autotuner and LRZ in 2026 | [expert/mesa/12](../../expert/mesa/12-bleeding-edge-2026.md), section 6 | WUD14, WUD15, WUD16 | D12.20 (concurrent binning off by default), D12.65 (LRZ on since 23 Jan) |
| 8. ir3 in 2026 | [expert/mesa/12](../../expert/mesa/12-bleeding-edge-2026.md), section 8 | nothing new: its dated list restates WSD7, WSD8, WSD21, WSD22 (slice `expert-mesa-link12-09`), whose landing dates it agrees with | — |
| 9. NIR's core API: what an older patch has to change | [expert/mesa/12](../../expert/mesa/12-bleeding-edge-2026.md), section 9 | WUD17 | — |
| 10. The Vulkan runtime and its generators | [expert/mesa/12](../../expert/mesa/12-bleeding-edge-2026.md), section 10 | WUD18 | — |
| 11. The AI policy, as the log shows it | [expert/mesa/12](../../expert/mesa/12-bleeding-edge-2026.md), section 11 | WUD19 | — |
| 12. Who works on what (2026, from the log) | [expert/mesa/12](../../expert/mesa/12-bleeding-edge-2026.md), section 12 | WUD20 | — |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| WUD3 | Mesa's Android dEQP runner pushes test binaries to `/data/deqp` and runs them from `adb shell`; on an unrooted phone such a binary loads the system driver, not an adrenotools package, so dEQP against a Turnip package needs a rooted or development device. | [inferred] | report | [expert/mesa/11](../../expert/mesa/11-debugging-and-testing.md), section 12 | link 12; with D12.3 (no root): the owner cannot run Vulkan conformance tests on Turnip on this phone |
| WUD17 | NIR's `ffma` became strictly fused on 19 May 2026 (`32e91a74675`, 26.2), with `fmad` and `ffma_weak` as the other forms; an out-of-tree NIR pass from before that compiles unchanged and now demands fusion. | [doc] | src | [expert/mesa/12](../../expert/mesa/12-bleeding-edge-2026.md), section 9 | link 12; a silent-change risk when a fork rebases older gen8 patches (D12.63's stack) onto newer Mesa main [inferred] |
| WUD19 | Mesa requires AI-assisted commits to carry exactly `Assisted-by: LLM` or `Generated-by: LLM` since `cd876c445d8` (landed 22 Oct 2026); the first disclosure rule `f015600c89a` landed 6 Apr 2026. | [doc] | src | [expert/mesa/12](../../expert/mesa/12-bleeding-edge-2026.md), section 11 | link 12; applies if the owner ever sends a Turnip fix upstream (as with C13's WineHQ patch) |
| WUD20 | Turnip's KGSL back end is written by a handful of people (Danylo Piliaiev, Valentine Burley, Zan Dobersek, Karmjit Mahil in the 2026 log), and Turnip commits rarely record review in trailers (87 `Reviewed-by:` on 607 commits in 2026). | [doc] | report | [expert/mesa/12](../../expert/mesa/12-bleeding-edge-2026.md), section 12 | link 12; who would read a KGSL report from this phone |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|
| WUO1 | Whether V30 offers `VK_EXT_shader_subgroup_ballot` and `VK_EXT_present_timing` on the phone. | Read the extension list in the DirectX 12 probe's Vulkan dump, or vulkaninfo under V30 in the container (O12.1). | phone, no game running | WUD13 and WUD10 for V30 |

## Corrections found

- [expert/mesa/12](../../expert/mesa/12-bleeding-edge-2026.md), section 3, places `9931034dca0` (no forced flushall on A8xx) in 26.2 by ancestry. Mesa's own `docs/relnotes/26.1.0.rst` lists the change, so it was picked into 26.1 (WUD22); D12.8 stands.
- Chain D12.55 ("Turnip has had present timing since Mesa 26.1") does not hold under KGSL: Turnip offers present timing only with a KGSL GPU timestamp, read only since `e4415d24616` (11 Nov 2026, main only) (WUD10).
