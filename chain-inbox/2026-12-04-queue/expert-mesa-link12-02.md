# expert/mesa, link 12: Mesa's CI terms, and how a Turnip change gets into Mesa

> **Slice:** `expert-mesa-link12-02` · **Prefix:** `WL` · **Sections:** 19 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 17 of 19 data lines (as staged: 23 of 26)

These sections say how a change to Turnip, ir3, NIR or the Vulkan runtime reaches Mesa, which bears on the chain's proposals to report or fix Turnip faults upstream (C3.5, O12.9). The finding that matters most for the phone: Mesa's CI has no Adreno 8xx and no KGSL job at the pin (only A2xx to A750 expectation files), so any A830 fix the owner sends needs the owner's own run on the phone as its evidence. Mesa itself made concurrent binning opt-in on 14 May 2026 "due to perf regressions" (`5529f15f31b`), which dates the chain's D12.20; and Turnip's per-game drirc file holds no GTA V entry at the pin.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| Terms | [expert/mesa/01](../../expert/mesa/01-tree-build-ci.md), "Terms" | WLD1, WLD2 | — |
| Not covered | [expert/mesa/01](../../expert/mesa/01-tree-build-ci.md), "Not covered" | nothing new: a list of what note 01 did not read (CI container images, deqp-runner's matching rules, a debug build's cost, Windows and Rust builds, `pick-ui`'s interface); none bears on the phone's drivers | — |
| 1. The model in one screen | [expert/mesa/02](../../expert/mesa/02-contributing-and-style.md), section 1 | WLD3, WLD4, WLD5 | — |
| 2. Map | [expert/mesa/02](../../expert/mesa/02-contributing-and-style.md), section 2 | nothing new: a map of the files whose rules are staged under sections 3, 5, 8 and 11 | — |
| 3. Formatting, as configured | [expert/mesa/02](../../expert/mesa/02-contributing-and-style.md), section 3 | WLD6, WLD7, WLD8 | — |
| 4. How Turnip's C++ is written | [expert/mesa/02](../../expert/mesa/02-contributing-and-style.md), section 4 | WLD9, WLD10, WLD11 | — |
| 5.1 Subject prefixes (2026, counted from git log --format=%s) | [expert/mesa/02](../../expert/mesa/02-contributing-and-style.md), section 5.1 | WLD12 | — |
| 5.2 Body | [expert/mesa/02](../../expert/mesa/02-contributing-and-style.md), section 5.2 | WLD13 | — |
| 5.3 Trailers | [expert/mesa/02](../../expert/mesa/02-contributing-and-style.md), section 5.3 | WLD14, WLD15, WLD16 | D12.67 (a stable trailer is what nominates a fix) |
| 5.4 Compiler statistics in commit messages | [expert/mesa/02](../../expert/mesa/02-contributing-and-style.md), section 5.4 | WLD17 | — |
| 6. The merge-request workflow | [expert/mesa/02](../../expert/mesa/02-contributing-and-style.md), section 6 | WLD18 | — |
| 7. What Turnip and ir3 reviewers evidently expect [inferred] | [expert/mesa/02](../../expert/mesa/02-contributing-and-style.md), section 7 | WLD19, WLD20, WLD21 | D12.20 (concurrent binning off upstream) |
| 8. Who reviews these areas | [expert/mesa/02](../../expert/mesa/02-contributing-and-style.md), section 8 | WLD22 | — |
| 9. The MR description and comments | [expert/mesa/02](../../expert/mesa/02-contributing-and-style.md), section 9 | WLD23 | — |
| 10. Practical consequences for a commit prepared by an AI in this tree | [expert/mesa/02](../../expert/mesa/02-contributing-and-style.md), section 10 | WLD24, WLD25 | D12.52 (nobody has read this phone's KGSL under Turnip) |
| 11. Reporting a bug | [expert/mesa/02](../../expert/mesa/02-contributing-and-style.md), section 11 | WLD26 | C3.5 (the proposed Mesa report) |
| Invariants | [expert/mesa/02](../../expert/mesa/02-contributing-and-style.md), "Invariants" | nothing new: I1–I5 restate WLD5, WLD9, WLD14 and WLD15 | — |
| Pitfalls | [expert/mesa/02](../../expert/mesa/02-contributing-and-style.md), "Pitfalls" | WLD17 (P8's corpus sizes); P1–P7 and P9 restate WLD7, WLD11, WLD15, WLD19, WLD20 | — |
| How to change it | [expert/mesa/02](../../expert/mesa/02-contributing-and-style.md), "How to change it" | WLD21 (a new drirc option goes through `tu_drirc_gen.py`) | — |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| WLD1 | Mesa's CI picks a driver's expectation files (`*-fails.txt`, `*-flakes.txt`, `*-skips.txt`, `*-slow-skips.txt`) by the CI device name `GPU_VERSION`, such as `freedreno-a750`; a test listed as failing that passes ("unexpected improvement") fails the job by default. | [doc] | report | [expert/mesa/01](../../expert/mesa/01-tree-build-ci.md), "Terms" | link 12: what a Turnip fix must update in the same commit (WLD25) |
| WLD3 | Mesa takes changes only as GitLab merge requests on gitlab.freedesktop.org, not by e-mail (`docs/submittingpatches.rst`). Every commit must build on its own; no fixup commits in a pushed series. | [doc] | src | [expert/mesa/02](../../expert/mesa/02-contributing-and-style.md), section 1 | link 12: the route for C3.5's proposed report and any Turnip fix |
| WLD4 | A reviewed Mesa MR is merged by assigning it to `@marge-bot`, which needs GitLab `Developer` access; Marge rebases, appends `Part-of:`, runs the merge pipeline and pushes. Without that role the submitter asks on the MR for someone to assign it. | [doc] | src | [expert/mesa/02](../../expert/mesa/02-contributing-and-style.md), section 1 | link 12: the owner cannot merge an A830 fix alone |
| WLD6 | Mesa formatting at the pin: 3-space indent, no tabs; Turnip (`src/freedreno/vulkan/.clang-format`, `.editorconfig`) allows 120 columns, ir3 (`src/freedreno/ir3/.editorconfig`) 80, `src/freedreno/.clang-format` 80; NIR's `.clang-format` sets `ColumnLimit: 0`; `src/.clang-format` ends with `DisableFormat: true`, so each directory must re-enable formatting. | [doc] | src | [expert/mesa/02](../../expert/mesa/02-contributing-and-style.md), section 3 | link 12: form of a Turnip patch |
| WLD7 | `.clang-format-include` at Mesa's pin lists parts of gallium, AMD's Vulkan driver and compiler, EGL, etnaviv, imagination, kosmickrisp and gfxstream; not freedreno, NIR or the Vulkan runtime. No job in `.gitlab-ci.yml` runs clang-format (it appears only in a path list), the job having gone before Jan 2025 (`6d76c4f4762`). Format only the changed lines. | [doc] | src | [expert/mesa/02](../../expert/mesa/02-contributing-and-style.md), section 3 | link 12: form of a Turnip patch |
| WLD8 | New Turnip and ir3 files carry an `SPDX-License-Identifier: MIT` line; the submitter is responsible for the code being submittable under Mesa's MIT licence (`docs/submittingpatches.rst`). | [doc] | src | [expert/mesa/02](../../expert/mesa/02-contributing-and-style.md), section 3 | link 12: a Turnip patch from this repository must be the owner's to license as MIT |
| WLD9 | Turnip (`libvulkan_freedreno`) is C++ built with `-fno-exceptions -fno-rtti` and a list of `-Wno-*` flags so C idioms compile (`tu_cpp_args` in `src/freedreno/vulkan/meson.build`); with GCC, `-Wno-misleading-indentation` too. | [doc] | src | [expert/mesa/02](../../expert/mesa/02-contributing-and-style.md), section 4 | link 12: build facts for any self-built Turnip (B12.5) |
| WLD10 | Turnip's per-generation code is templates on `chip`: 401 `template <chip CHIP>` declarations in `src/freedreno/vulkan/` at the pin (396 spelled with a space, 5 without), instantiated per generation through `TU_GENX()` and dispatched through generated per-generation entry-point tables; `if constexpr` appears 5 times. | [doc] | src | [expert/mesa/02](../../expert/mesa/02-contributing-and-style.md), section 4 | link 12: one source serves A6xx, A7xx and A8xx (the A830 is A8XX) |
| WLD11 | Standard C++ containers appear in Turnip only in `tu_autotune.cc` and `tu_autotune.h`; a container of a forward-declared type broke the GCC 11 build and was fixed with a `std::unique_ptr` (`ddccd844257`, merged 20 Nov 2026, "tu/autotune: use unique_ptr<rp_histories_t> to fix GCC 11 build"). | [doc] | src | [expert/mesa/02](../../expert/mesa/02-contributing-and-style.md), section 4 | link 12: a Mesa main build from before 20 Nov 2026 may fail on GCC 11 toolchains |
| WLD12 | Of 607 commits touching `src/freedreno/vulkan` from 1 Jan 2026 to the pin, 395 subjects use the prefix `tu:`, 27 `tu/kgsl:` and 19 `tu/autotune:`; ir3 commits mostly use `ir3:` (180 of 323) and NIR `nir:` (387 of 1,185). | [doc] | src | [expert/mesa/02](../../expert/mesa/02-contributing-and-style.md), section 5.1 | link 12: `git log` prefixes to search when looking for A830 or KGSL fixes (D12.66, D12.67) |
| WLD13 | Mesa commit bodies wrap at 75 characters ("4 + 75 < 80", `docs/submittingpatches.rst`), say why, name the dEQP tests fixed, and source hardware behaviour to the register database or to what "the blob" (Qualcomm's driver) does; 40 Turnip commits in 2026 name a dEQP-VK test. | [doc] | src | [expert/mesa/02](../../expert/mesa/02-contributing-and-style.md), section 5.2 | link 12: what an A830 fix message must contain |
| WLD14 | `Part-of:` is added only by Marge on merge; an MR that needs no rebase and whose commits all carry it already fails with "Manual Step encountered with run-manual-jobs set to False" (`docs/submittingpatches.rst`). `Signed-off-by:` is "not required, but not discouraged". | [doc] | src | [expert/mesa/02](../../expert/mesa/02-contributing-and-style.md), section 5.3 | link 12: form of a Turnip patch |
| WLD16 | In 2026 the four areas' 2,301 commits carry 1,516 `Reviewed-by:` lines (in 1,170 commits), 312 `Fixes:` (303), 106 `Cc: mesa-stable`, 21 `Backport-to:`; `Assisted-by: LLM` 82 and `Generated-by: LLM` 49 exactly so. | [doc] | report | [expert/mesa/02](../../expert/mesa/02-contributing-and-style.md), section 5.3 | link 12: context for WLD15 |
| WLD17 | ir3 code-generation commits quote a "Totals from N (x% of M) affected shaders:" block (27 ir3 commits in 2026), over corpora of 10⁵–10⁶ shaders (`9e285a37f99`: 176,258; `1e4254967a8`: 1,513,223). The statistics come from Turnip (`src/util/shader_stats.xml`, its `Adreno` block, reported by `vk_add_adreno_stats()` in `tu_pipeline.cc`); no Mesa CI job produces them for Turnip. | [doc] | src | [expert/mesa/02](../../expert/mesa/02-contributing-and-style.md), section 5.4 | link 12: the same per-shader statistics are what would show D12.46's spilling on the A830 |
| WLD18 | In a Mesa MR pipeline the hardware jobs exist but are manual (`when: manual` in `.gitlab-ci.yml`'s rules); Marge's merge pipeline runs the affected ones. `meson test` must pass before a commit is accepted. | [doc] | src | [expert/mesa/02](../../expert/mesa/02-contributing-and-style.md), section 6 | link 12: CI still would not run an A8xx (WLD2) |
| WLD19 | Mesa reviewers expect a performance change to give numbers, the hardware, the workload and the regressions: `f7ca1f55151` (merged 6 Oct 2026, an A750 tuning bit for Half-Life: Alyx) was 2.4 % better in one game and 3.5 % and 4.7 % slower in two others, so it is on for one game only; stable rules require "information about the hardware, program in question and observed improvement". | [doc] | src | [expert/mesa/02](../../expert/mesa/02-contributing-and-style.md), section 7 | link 12: a Turnip speed claim from this phone needs several workloads (C12.12) |
| WLD22 | Mesa's `CODEOWNERS` has no entry for `src/freedreno/` (Turnip, ir3); its only freedreno line is `/src/gallium/drivers/freedreno/` (the GL driver). NIR and `src/vulkan/` have one owner each; `vk_android.*` has its own. | [doc] | src | [expert/mesa/02](../../expert/mesa/02-contributing-and-style.md), section 8 | link 12: who to ask is read from `git log`, not a file |
| WLD24 | Mesa's `AGENTS.md` bars AI changes in nine directories (asahi twice, nouveau twice, panfrost twice, imagination, `src/intel/compiler/jay`, `src/poly`, added by `482dee68a4b`, merged 7 Nov 2026); `src/freedreno/`, `src/compiler/`, `src/vulkan/` and `src/util/` are open to labelled AI work. | [doc] | src | [expert/mesa/02](../../expert/mesa/02-contributing-and-style.md), section 10 | link 12: Turnip and ir3 fixes are allowed |
| WLD25 | A change meant for the Adreno 830 needs the owner's own dEQP or game run on the phone, with device, driver build and result in the message, since Mesa CI has no A8xx or KGSL job (WLD2); a change that alters a CI result on A618, A660, A702 or A750 updates those expectation files in the same commit. | [inferred] | src | [expert/mesa/02](../../expert/mesa/02-contributing-and-style.md), section 10 | link 12: the phone's logs would be the only A830 evidence upstream gets |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|
| WLL3 | GTA V on Turnip gets no game-specific driver setting: Mesa's drirc has no GTA V entry, so only the DXVK and vkd3d engine options (prefer_sysmem among them) apply, and any per-game workaround would need numbers from several workloads. | WLD21, WLD19, D12.61 | link 12: no hidden per-game Turnip path for GTA V; C12.7's switches stay the only levers |

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|

## Corrections found

None.
