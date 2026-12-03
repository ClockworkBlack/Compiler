# Upstream DXVK: sources

> Everything this folder relies on, read on 2 December 2026 unless a date says otherwise. Numbers are used by the [claims ledger](claims-ledger.md). Nothing was posted to any project.

## Primary sources read locally (cloned 2 December 2026)

| # | Source | What was used |
|---|---|---|
| S1 | [doitsujin/dxvk](https://github.com/doitsujin/dxvk), `master` at `736e80b` (2 Dec 2026, "v3.2-16"), every tag from `v0.20` to `v3.2`, every remote branch (`proton-11`, `proton-9.0-4`, `v2.6.x`, `v3.0.x` and about 320 topic branches) | The whole source tree (`src/`, `include/`, `meson*`, cross files, packaging scripts, `.github/`, `dxvk.conf`, `README.md`, `AGENTS.md`, `LICENSE`, `RELEASE`, `VP_DXVK_requirements.json`); `git log`, `git shortlog`, `git tag --contains`, `git log -S` for when each feature, option and removal landed. The [data/](data) tables were generated from it by [tools/extract_dxvk_data.py](tools/extract_dxvk_data.py) and [tools/parse_app_profiles.py](tools/parse_app_profiles.py) |
| S2 | [doitsujin/dxbc-spirv](https://github.com/doitsujin/dxbc-spirv) at `ffb2ce3` (29 Nov 2026) | README, `dxbc/`, `sm3/`, `ir/` (opcodes, passes), `spirv/`, tests; history from the first commit (29 Jun 2025) |
| S3 | [doitsujin/dxvk wiki](https://github.com/doitsujin/dxvk/wiki) (git clone at `b206a6d`, 11 Nov 2026) | Home, Driver-support, Feature-support, Developer-guidelines, Configuration, Windows, Using-Apitrace, Using-D3D11-GFXReconstruct |
| S4 | [ValveSoftware/Proton](https://github.com/ValveSoftware/Proton), `proton_11.0` at `e78e123` (19 Nov 2026); `proton_10.0` `.gitmodules` | Which DXVK each Proton pins (`dxvk` submodule at `4ea31ab` on DXVK's `proton-11` branch) |
| S5 | [ValveSoftware/dxvk](https://github.com/ValveSoftware/dxvk), `git ls-remote` | Branch list; `master` at 0.65+58, `proton_7.0` at 1.9.4, `proton_3.7` and `proton_3.16` on commits not in upstream |

## DXVK release pages

| # | Source | Used for |
|---|---|---|
| R1 | [DXVK releases](https://github.com/doitsujin/dxvk/releases), the pages of 0.80, 1.0, 1.1, 1.5, 1.6, 2.0–2.7.1, 3.0–3.2 | Release notes (summarised, never copied), asset lists and their dates: 3.2's tarball 26 Nov 2026 11:05 UTC; the 3.0, 3.0.1 and 3.0.2 binaries re-uploaded on 23 Jul 2026; 3.1 tagged 27 Aug, tarball 28 Aug 2026 |

## Forks, packagers and neighbours (project pages read on 2 December 2026)

| # | Source | Used for |
|---|---|---|
| F1 | [Ph42oN/dxvk-gplasync](https://gitlab.com/Ph42oN/dxvk-gplasync) README and the GitLab tags API | Options, warnings, every tag from v2.5-1 to v3.1.1-1 with dates |
| F2 | [Digger1955/dxvk-gplall](https://github.com/Digger1955/dxvk-gplall) README (formerly dxvk-gplasync-lowlatency) | What DXVK-GPLALL adds |
| F3 | [Sporif/dxvk-async](https://github.com/Sporif/dxvk-async) (GitHub API) | Archived; last push 11 Nov 2022; tags to 2.0 |
| F4 | [pythonlover02/DXVK-Sarek](https://github.com/pythonlover02/DXVK-Sarek) README, releases page and releases API | Scope, degraded features, options, mobile notes, Proton-CachyOS; 1.10.9 (17 May 2025) to 1.14.1 (12 Oct 2026) |
| F5 | [WinterSnowfall/d7vk](https://github.com/WinterSnowfall/d7vk) README and releases API | Design, scope, maintenance mode, why it stays separate |
| F6 | [HansKristian-Work/vkd3d-proton v3.0 release](https://github.com/HansKristian-Work/vkd3d-proton/releases/tag/v3.0) | Shared DXBC front end; `DXVK_FRAME_RATE` dropped, `VKD3D_FRAME_RATE` kept; tiler render-pass barrier fix |
| F7 | [Arihany/WinlatorWCPHub](https://github.com/Arihany/WinlatorWCPHub) README (note of 28 Aug 2026) | Packages and versions offered, the Turnip note, what its ARM64EC builds are for |
| F8 | [GameNative `manifest.json`](https://raw.githubusercontent.com/utkarshdalal/GameNative/master/manifest.json), `master` | The DXVK, VKD3D, Proton and FEX packages GameNative offers |
| F9 | [Mesa environment variables](https://docs.mesa3d.org/envvars.html) | What `MESA_VK_WSI_PRESENT_MODE` does |

## This repository

| # | File | Used for |
|---|---|---|
| G1 | [kit/wine/results/2026-12-02-d3d12-probe-1.txt](../../kit/wine/results/2026-12-02-d3d12-probe-1.txt) | The phone's own readings **[F7]**: DXGI adapter, memory, container variables |
| G2 | `kit/wine/patches/0011-*.patch`, [kit/wine/README.md](../../kit/wine/README.md), [ENHANCED.md](../../kit/wine/ENHANCED.md) | F7 Wine's DXVK log handling (`warn` by default, `Download/F7`) |
| G3 | [research/fps/notes/gtav-translation-stack.md](../fps/notes/gtav-translation-stack.md) | GameNative's DXVK defaults and frame-rate field, the ARM64EC DXVK measurement, Mesa 26.1's sysmem rule, GameNative's present-mode variables |
| G4 | [research/fps/04](../fps/04-gta-v-in-gamenative.md), [06](../fps/06-memory-and-platform-stability.md), [01](../fps/01-action-plan.md), [notes/gtav-measurements.md](../fps/notes/gtav-measurements.md) | GameNative's defaults and menu labels; why the container's memory setting does not reach DXVK; the `DXVK_CONFIG` budget measurement |
| G5 | [research/11](../11-claude-fact-check-of-gemini-f7rk-unified.md), [research/02](../02-cutting-edge-fixes-build-vs-use-roadmap.md) | Earlier claims checked here (ARM64X builds; driver order) |
| G6 | The Turnip research, `research/turnip-adreno830/` on branch `claude/turnip-adreno830-research` (not merged when this was written): `data/a830-vulkan-extensions-by-driver.tsv` (FauxVkDB lists of Adreno 830 drivers, read 3 Dec 2026 01:40 UTC), files 02–04 | Which A830 driver lists which extension; GameNative's default driver and switches; the KGSL sync draft; GMEM size |
| G7 | The Vulkan research, `research/vulkan/` on branch `claude/vulkan-research` (not merged when this was written): file 07 | Cross-check of DXVK's requirements and GameNative's wrapper variables |

## How sources were weighed

- **Code beats notes:** where release notes, the wiki or `dxvk.conf` disagree with the code, the code at `736e80b` is what the chapters state, and the difference is listed in the [claims ledger](claims-ledger.md).
- **Tags beat page dates:** release dates are tag dates from git; GitHub's asset dates are given only where they differ and matter.
- **Community pages are labelled:** fork READMEs are **[doc]** for what those projects do; their claims about speed are **[report]**.
