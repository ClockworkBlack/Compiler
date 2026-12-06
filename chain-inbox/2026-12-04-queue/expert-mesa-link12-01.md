# expert/mesa, link 12: Mesa's tree, build options, CI and stable releases, as they bear on a Turnip package for the phone

> **Slice:** `expert-mesa-link12-01` · **Prefix:** `WK` · **Sections:** 19 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 1 of 5 data lines (as staged: 13 of 24)

Two build facts decide what a Turnip package on the phone can do. First, an Android build cannot read drirc files at run time, so a package's per-game defaults (among them `prefer_sysmem` for every DXVK and VKD3D-Proton game) are compiled in and only environment variables override them. Second, Meson's default Android level is 35, which keeps the three KHR extensions current DXVK requires; only a build that copies Mesa's documented `-Dplatform-sdk-version=34` hides them (WJL3). Mesa's CI builds the KGSL back end in one release-mode job and runs it nowhere, and no CI board is an A8xx, so every A830 fix is proved only by whoever ran it on a device. The stable-pick rules explain the release gaps in the chain: a fix reaches 26.3.x only through a `Fixes:` trailer naming a commit already in 26.3, a `Backport-to:`/`Cc:` trailer, or a hand backport.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| 1. The model in one screen | [expert/mesa/01](../../expert/mesa/01-tree-build-ci.md), section 1 | WKD1 | — |
| 2. Map | [expert/mesa/01](../../expert/mesa/01-tree-build-ci.md), section 2 | WKD2 | — |
| 3. `src/freedreno/`, directory by directory | [expert/mesa/01](../../expert/mesa/01-tree-build-ci.md), section 3 | WKD3; its symbol rule restates WJD26 (`expert-mesa-link11-02`) | — |
| 4. The top-level build: defaults and what a build type turns on | [expert/mesa/01](../../expert/mesa/01-tree-build-ci.md), section 4 | WKD4, WKD5, WKD6, WKD7 | — |
| 5. The options that change a Turnip build | [expert/mesa/01](../../expert/mesa/01-tree-build-ci.md), section 5 | WKD8, WKD9, WKD10, WKD11, WKL1, WKL2, WKL3 | S17.20, L15.17 |
| 6. Code generated at build time | [expert/mesa/01](../../expert/mesa/01-tree-build-ci.md), section 6 | WKD12 | — |
| 7.1 How the files fit together | [expert/mesa/01](../../expert/mesa/01-tree-build-ci.md), section 7.1 | WKD13 | — |
| 7.2 Which changes trigger Turnip jobs | [expert/mesa/01](../../expert/mesa/01-tree-build-ci.md), section 7.2 | WKD14 | — |
| 7.3 The Turnip jobs at the pin | [expert/mesa/01](../../expert/mesa/01-tree-build-ci.md), section 7.3 | WKD15, WKL5 | D12.24 |
| 7.4 Suites and expectation files | [expert/mesa/01](../../expert/mesa/01-tree-build-ci.md), section 7.4 | WKD16, WKD17 | D17.9 |
| 7.5 Traces, fossils and performance | [expert/mesa/01](../../expert/mesa/01-tree-build-ci.md), section 7.5 | WKD18 | — |
| 7.6 The merge bot and farm switches | [expert/mesa/01](../../expert/mesa/01-tree-build-ci.md), section 7.6 | WKD19 | — |
| 8. Building for Turnip | [expert/mesa/01](../../expert/mesa/01-tree-build-ci.md), section 8 | nothing new: CI's Android build is in WKD15; the Linux command is marked illustrative and was never configured | — |
| 9. Releases and stable branches | [expert/mesa/01](../../expert/mesa/01-tree-build-ci.md), section 9 | WKD20, WKD21, WKD22, WKL4 | D12.13, L12.3, C12.11 |
| Invariants | [expert/mesa/01](../../expert/mesa/01-tree-build-ci.md), "Invariants" | nothing new: I1 is WKD7's missing-dependency check, I3 is WJD26, I4 is WKD17, I6 is WKD22; I5 (Marge tests only the top of a series) bears on no phone fact | — |
| Pitfalls | [expert/mesa/01](../../expert/mesa/01-tree-build-ci.md), "Pitfalls" | WKD23; P2, P3, P9, P10 and P11 restate WKD4, WKD5, WKD15, WKD22 and WKD6 | — |
| How to change it | [expert/mesa/01](../../expert/mesa/01-tree-build-ci.md), "How to change it" | WKD24 | — |
| How to check | [expert/mesa/01](../../expert/mesa/01-tree-build-ci.md), "How to check" | nothing new: the grep and `git tag` commands used for this slice | — |
| In flux at the pin | [expert/mesa/01](../../expert/mesa/01-tree-build-ci.md), "In flux at the pin" | nothing new: the generator rework and the CI changes are dated in WKD14, WKD15 and WJD28; the 26.3.2 date is D12.13 | D12.13 |

Terms is not in this slice's plan; the glossary adds no phone fact.

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| WKD11 | Mesa's `vulkan-drivers=auto` on aarch64 selects swrast, intel, panfrost, freedreno and asahi, which pull in LLVM and the CL compiler; a Turnip-only build names `-Dvulkan-drivers=freedreno -Dgallium-drivers=`. | [doc] | report | [expert/mesa/01](../../expert/mesa/01-tree-build-ci.md), section 5 | link 12 |
| WKD13 | Code lands on Mesa's `main` only through the Marge bot's merge pipeline; the same jobs are manual in anyone else's pipeline, and nightly pipelines run the manual and `-full` jobs. | [doc] | report | [expert/mesa/01](../../expert/mesa/01-tree-build-ci.md), section 7.1 | link 12 |
| WKD14 | Turnip's CI jobs run for changes under `src/compiler/`, `src/util/`, `src/vulkan/`, `src/freedreno/{common,drm,fdl,ir3,isa,registers}/` and `src/freedreno/vulkan/`; the `hw_jobs` pipeline input (`2b0901be020`, authored 10 Mar, landed 30 Jun 2026) narrows the hardware jobs. | [doc] | report | [expert/mesa/01](../../expert/mesa/01-tree-build-ci.md), section 7.2 | link 12 |
| WKD17 | In Mesa's CI a test listed in `*-fails.txt` must still fail with that status (an unexpected pass fails the job); `*-flakes.txt` and `*-skips.txt` are regular expressions. | [doc] | report | [expert/mesa/01](../../expert/mesa/01-tree-build-ci.md), section 7.4 | link 12 |
| WKD24 | Mesa's exemplar for a fix that changes test results, `24d7df7bc96` "tu: Lower terminate to demote in fragment shaders" (landed 8 Nov 2026), deletes the fixed lines from `freedreno-a660-fails.txt` (1) and `freedreno-a750-fails.txt` (3) in the same commit. | [doc] | src | [expert/mesa/01](../../expert/mesa/01-tree-build-ci.md), "How to change it" | link 12 |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|
| WKL1 | A strict Turnip package built at Meson's default level (35) keeps `maintenance5`, `maintenance6` and `load_store_op_none` and can run current DXVK; the hiding of WJL3 needs a build that copied the documented 34 or set a lower level, so WJO1 reduces to reading each recipe's `platform-sdk-version` [inferred]. | WKD8, WJD20, WJD21 | link 12 (link 14); narrows WJL3, WJO1 |
| WKL4 | The pick rule explains the release gaps: `5b2db4b8e3e` names `f448ad3adf7`, which is in `26.3-branchpoint` (checked), so it was nominated and reached 26.3.0; `df911094d36` and `cc656a6ce1e` carry no trailer and are never nominated, so they reach 26.3.x only through a hand backport merge request, as L12.3 says for the others [inferred]. | WKD22, WJD10, WJD12 | link 12; supports L12.3, WJL1 |

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|

None new: the build settings of each candidate package are WJO1 (`expert-mesa-link11-02`), and WKL1 narrows it to the `platform-sdk-version` line of each recipe.

## Corrections found

None in the chain or the repository. (`docs/meson.rst` in Mesa itself contradicts Mesa's `meson.build` on `b_ndebug`, WKD4; that is upstream's document.)
