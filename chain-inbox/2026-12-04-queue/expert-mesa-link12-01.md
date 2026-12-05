# expert/mesa, link 12: Mesa's tree, build options, CI and stable releases, as they bear on a Turnip package for the phone

> **Slice:** `expert-mesa-link12-01` · **Prefix:** `WK` · **Sections:** 19 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 13 of 24 data lines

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
| WKD1 | Mesa at the pin (`d6cc2dc2e4`, 3 Dec 2026) builds only with Meson 1.7.0 or newer (`meson_version : '>= 1.7.0'`) and defaults to `buildtype=debugoptimized` and `b_ndebug=if-release` (`project()` in `meson.build`); Turnip needs no LLVM. | [doc] | src | [expert/mesa/01](../../expert/mesa/01-tree-build-ci.md), section 1 | link 12 |
| WKD2 | The KGSL kernel interface Turnip uses on Android is a private copy, `src/freedreno/vulkan/msm_kgsl.h`, not under `include/`; the Vulkan headers at the pin are `VK_HEADER_VERSION` 368. | [doc] | src | [expert/mesa/01](../../expert/mesa/01-tree-build-ci.md), section 2 | link 12 |
| WKD3 | Turnip compiles one source file per kernel back end chosen with `freedreno-kmds`: `kgsl` adds `tu_knl_kgsl.cc` and `-DTU_HAS_KGSL`, `msm` adds the DRM files and libdrm; Turnip's sources are C++ templated over A6xx, A7xx and A8xx. | [doc] | report | [expert/mesa/01](../../expert/mesa/01-tree-build-ci.md), section 3 | link 12; a phone package must be built with `kgsl` in that list |
| WKD4 | `with_mesa_ndebug` is true for `buildtype=release` under the default `b_ndebug=if-release`, so a release build drops assertions; `docs/meson.rst` says otherwise and the source wins. `MESA_DEBUG` is 1 only for `buildtype=debug` (`with_mesa_debug`, `meson.build`). | [doc] | src | [expert/mesa/01](../../expert/mesa/01-tree-build-ci.md), section 4 | link 12; with WHD3 |
| WKD5 | In a release (`NDEBUG`) Mesa build `NIR_DEBUG`, `NIR_SKIP` and ir3's validators are compiled out, and `mesa_logd()` prints only in a `buildtype=debug` build. | [doc] | report | [expert/mesa/01](../../expert/mesa/01-tree-build-ci.md), section 4 | link 12; with WHD3 (the NIR part was read at the source there) |
| WKD6 | Mesa refuses `b_lto=true` unless `-Dallow-broken-lto=true` ("Building Mesa with LTO is not supported", `cb571550cc6`, landed 4 Feb 2026), and an LTO build's version carries `-lto`. | [doc] | src | [expert/mesa/01](../../expert/mesa/01-tree-build-ci.md), section 4 | link 12; a package built with LTO is outside what Mesa acts on |
| WKD7 | Mesa's CI hardware jobs test the `debian-arm64` build (`.meson-arm`: `BUILDTYPE: "debugoptimized"`, so with assertions); every CI build adds `-D werror=true` and `-Wl,--fatal-warnings` and fails on any "Missing dep:" from `ninja -t missingdeps` (`.gitlab-ci/meson/build.sh`). | [doc] | src | [expert/mesa/01](../../expert/mesa/01-tree-build-ci.md), section 4 | link 12 |
| WKD8 | Meson's `platform-sdk-version` defaults to 35 (min 25, `meson.options`), while `docs/android.rst`'s example build passes `-Dplatform-sdk-version=34`; `android-strict` defaults to true. | [doc] | src | [expert/mesa/01](../../expert/mesa/01-tree-build-ci.md), section 5 | link 12; with WJD20, WJD22, WJL3 |
| WKD9 | Mesa refuses `xmlconfig` on Android ("xmlconfig not available on Android or Windows", `meson.build`), so an Android Turnip reads no drirc file at run time and its per-engine defaults are compiled in; `00-turnip-defaults.conf` sets `tu_autotune_algorithm` `prefer_sysmem` for DXVK and VKD3D-Proton ("DX games almost always tend to prefer SYSMEM over GMEM"). | [doc] | src | [expert/mesa/01](../../expert/mesa/01-tree-build-ci.md), section 5 | link 12 (link 15); with L15.17 |
| WKD10 | Mesa's `shader-cache-max-size` build option sets the default of `MESA_SHADER_CACHE_MAX_SIZE`; if unset, "a maximum size of 1GB will be used" (`meson.options`). | [doc] | src | [expert/mesa/01](../../expert/mesa/01-tree-build-ci.md), section 5 | link 12 (link 17); with S17.20 |
| WKD11 | Mesa's `vulkan-drivers=auto` on aarch64 selects swrast, intel, panfrost, freedreno and asahi, which pull in LLVM and the CL compiler; a Turnip-only build names `-Dvulkan-drivers=freedreno -Dgallium-drivers=`. | [doc] | report | [expert/mesa/01](../../expert/mesa/01-tree-build-ci.md), section 5 | link 12 |
| WKD12 | Much of Turnip is generated at build time and is not in the source tree: the per-generation entry-point tables (`tu_device_entrypoints_a8xx` among them), the register packers, NIR opcodes, the drirc tables from `00-turnip-defaults.conf` and `shader_stats.h` from `src/util/shader_stats.xml`. | [doc] | report | [expert/mesa/01](../../expert/mesa/01-tree-build-ci.md), section 6 | link 12; with WJD19 |
| WKD13 | Code lands on Mesa's `main` only through the Marge bot's merge pipeline; the same jobs are manual in anyone else's pipeline, and nightly pipelines run the manual and `-full` jobs. | [doc] | report | [expert/mesa/01](../../expert/mesa/01-tree-build-ci.md), section 7.1 | link 12 |
| WKD14 | Turnip's CI jobs run for changes under `src/compiler/`, `src/util/`, `src/vulkan/`, `src/freedreno/{common,drm,fdl,ir3,isa,registers}/` and `src/freedreno/vulkan/`; the `hw_jobs` pipeline input (`2b0901be020`, authored 10 Mar, landed 30 Jun 2026) narrows the hardware jobs. | [doc] | report | [expert/mesa/01](../../expert/mesa/01-tree-build-ci.md), section 7.2 | link 12 |
| WKD15 | Turnip's CI jobs at the pin are `a618-vk`, `a618-vk-asan`, `a618-android`, `a618-android-cts`, `a660-vk`, `a660-vk-full`, `a660-vk-traces-restricted`, `a702-vk` and `a750-vk` (`src/freedreno/ci/gitlab-ci.yml`): no A8xx GPU. The KGSL back end is only compiled, in `debian-no-libdrm` (`VULKAN_DRIVERS: freedreno`, `BUILDTYPE: release`, `-D freedreno-kmds=kgsl`), and CI's `debian-android` build uses `-D freedreno-kmds=msm,virtio` at `BUILDTYPE: debug`. | [doc] | src | [expert/mesa/01](../../expert/mesa/01-tree-build-ci.md), section 7.3 | link 12; with WJD14; D12.24's "checked by CI" is Banners' own CI, not a device test |
| WKD16 | The A750 CI suite runs dEQP again under `TU_DEBUG` variants `gmem,forcebin,forcecb`, `gmem,unaligned_store`, `gmem` and `sysmem`, and includes vkd3d-proton's tests (`[[vkd3d]]` in `deqp-freedreno-a750-vk.toml`). | [doc] | src | [expert/mesa/01](../../expert/mesa/01-tree-build-ci.md), section 7.4 | link 12; `forcecb` is a CI switch (D17.9, C12.7: never on the phone) |
| WKD17 | In Mesa's CI a test listed in `*-fails.txt` must still fail with that status (an unexpected pass fails the job); `*-flakes.txt` and `*-skips.txt` are regular expressions. | [doc] | report | [expert/mesa/01](../../expert/mesa/01-tree-build-ci.md), section 7.4 | link 12 |
| WKD18 | No Turnip CI job replays fossils, so ir3 compiler changes are not statistically checked in CI; Mesa's performance jobs never block a merge. | [doc] | report | [expert/mesa/01](../../expert/mesa/01-tree-build-ci.md), section 7.5 | link 12; with WJD19, WJL5 |
| WKD19 | Marge appends `Part-of: <MR URL>` to every commit it merges; a failing CI farm is switched off by moving its file from `.ci-farms/` to `.ci-farms-disabled/`. | [doc] | report | [expert/mesa/01](../../expert/mesa/01-tree-build-ci.md), section 7.6 | link 12 |
| WKD20 | Mesa `main` is `27.0.0-devel` (`VERSION`); the calendar at the pin has 26.3 as the only branch with releases, every two weeks from 26.3.2 (2 Dec 2026) to 26.3.8 (24 Feb 2027, "the last planned release of the 26.3.x series"), and 27.0.0-rc1 on 13 Jan 2027. | [doc] | src | [expert/mesa/01](../../expert/mesa/01-tree-build-ci.md), section 9 | link 12; agrees with D12.13 |
| WKD21 | Mesa's newest tags at the pin: `mesa-26.3.1` (18 Nov 2026), `mesa-26.2.8` (25 Nov 2026), 26.3.0 on 9 Nov (the release tags are not in the pinned clone). | [doc] | report | [expert/mesa/01](../../expert/mesa/01-tree-build-ci.md), section 9 | link 12; agrees with D12.10 |
| WKD22 | Mesa's pick script (`resolve_nomination()`, `bin/pick/core.py`) nominates a commit with a `Fixes:` trailer (6 to 40 hex digits, case-insensitive) only if the fixed commit is in the release branch, and then ignores any `Backport-to:` or `Cc:` in the same message; without `Fixes:`, `Backport-to:` (or the deprecated `Cc: mesa-stable`) nominates it. | [doc] | src | [expert/mesa/01](../../expert/mesa/01-tree-build-ci.md), section 9 | link 12; with L12.3 |
| WKD23 | Mesa's own pitfall: the A750 job does not cover the Adreno 830 and no job covers KGSL, so an A8xx- or KGSL-specific commit should say how it was tested. | [doc] | report | [expert/mesa/01](../../expert/mesa/01-tree-build-ci.md), "Pitfalls" | link 12; with WKD15 |
| WKD24 | Mesa's exemplar for a fix that changes test results, `24d7df7bc96` "tu: Lower terminate to demote in fragment shaders" (landed 8 Nov 2026), deletes the fixed lines from `freedreno-a660-fails.txt` (1) and `freedreno-a750-fails.txt` (3) in the same commit. | [doc] | src | [expert/mesa/01](../../expert/mesa/01-tree-build-ci.md), "How to change it" | link 12 |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|
| WKL1 | A strict Turnip package built at Meson's default level (35) keeps `maintenance5`, `maintenance6` and `load_store_op_none` and can run current DXVK; the hiding of WJL3 needs a build that copied the documented 34 or set a lower level, so WJO1 reduces to reading each recipe's `platform-sdk-version` [inferred]. | WKD8, WJD20, WJD21 | link 12 (link 14); narrows WJL3, WJO1 |
| WKL2 | On the phone a Turnip package's drirc choices cannot be changed by a file: every DXVK and VKD3D-Proton game starts with `prefer_sysmem` from the compiled-in table, and only environment variables (`TU_AUTOTUNE_ALGO`, `TU_DEBUG`) set in the container override it [inferred]. | WKD9 | link 12 (link 17); adds to L15.17, S17.20, O12.5 |
| WKL3 | S17.20's `MESA_SHADER_CACHE_MAX_SIZE=1G` equals Mesa's own default for a package built without `shader-cache-max-size`; its effect is to undo GameNative's container default of 512MB (research/adreno-830/notes/custom-drivers.md), not to enlarge the cache beyond Mesa's default [inferred]. | WKD10, S17.20 | link 17 |
| WKL4 | The pick rule explains the release gaps: `5b2db4b8e3e` names `f448ad3adf7`, which is in `26.3-branchpoint` (checked), so it was nominated and reached 26.3.0; `df911094d36` and `cc656a6ce1e` carry no trailer and are never nominated, so they reach 26.3.x only through a hand backport merge request, as L12.3 says for the others [inferred]. | WKD22, WJD10, WJD12 | link 12; supports L12.3, WJL1 |
| WKL5 | Since no CI board is an A8xx and KGSL is never executed in CI, a Turnip package's "CI passed" says nothing about the Adreno 830 under KGSL; the phone's own probe (O12.1) is the first real test of any package [inferred]. | WKD15, WKD23 | link 12; supports C12.4 |

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|

None new: the build settings of each candidate package are WJO1 (`expert-mesa-link11-02`), and WKL1 narrows it to the `platform-sdk-version` line of each recipe.

## Corrections found

None in the chain or the repository. (`docs/meson.rst` in Mesa itself contradicts Mesa's `meson.build` on `b_ndebug`, WKD4; that is upstream's document.)
