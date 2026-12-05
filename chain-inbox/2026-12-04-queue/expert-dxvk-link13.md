# expert/dxvk, link 13: building DXVK as ARM64X for an ARM64EC Wine, and how DXVK lands in a Wine prefix

> **Slice:** `expert-dxvk-link13` · **Prefix:** `VD` · **Sections:** 2 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 6 of 6 data lines

These two sections are what a self-built DXVK for GameNative's ARM64EC Wine (B14.5) would rest on. DXVK's ARM64X recipe is a plain cross file for an `arm64ec-w64-mingw32` toolchain with `-marm64x`; the source fixes that make ARM64EC builds pick DXVK's ARM code paths under MinGW and give them NEON helpers landed only in November 2026, in 3.2. DXVK's README knows nothing of ARM64X, and under Wine DXVK loads `winevulkan.dll` directly, so Windows-side Vulkan layers never run beneath it.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| ARM64X (for ARM64EC Wine) | [expert/dxvk/01](../../expert/dxvk/01-tree-build-contributing.md), "ARM64X (for ARM64EC Wine)" | VDD1, VDD2, VDD3 | D2.34 (no ARM64X in the 3.2 archive; the CI flags and llvm-mingw 20260908), D14.29 |
| Installing into a Wine prefix | [expert/dxvk/01](../../expert/dxvk/01-tree-build-contributing.md), "Installing into a Wine prefix" | VDD4, VDD5, VDD6 | D15.40 (GameNative unpacks DXVK from its own archive) |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| VDD1 | DXVK's `build-arm64x.txt` (pin `736e80be`) uses the `arm64ec-w64-mingw32-` gcc, g++, ar, strip and windres, compiles with `-march=armv8.2-a -mtune=cortex-x3 -marm64x`, links with `-marm64x`, and sets `cpu_family = 'aarch64'`; it came with `7dd5edc1` (17 Sep 2026, first in 3.2). | [doc] | src | [expert/dxvk/01](../../expert/dxvk/01-tree-build-contributing.md), "ARM64X (for ARM64EC Wine)" | link 13, link 14; the recipe for B14.5 |
| VDD2 | DXVK picks its ARM code paths in `src/util/util_bit.h` by testing `__arm64ec__`/`_M_ARM64EC` before the x86-64 macros an ARM64EC compiler also defines; the `__arm64ec__` test for MinGW (`7abe35f7`, a one-line compile fix, 'not verified in a game' by its own message) and NEON versions of the bit helpers (`3d584633`) both date from 20 Nov 2026 and are first in 3.2. | [doc] | src | [expert/dxvk/01](../../expert/dxvk/01-tree-build-contributing.md), "ARM64X (for ARM64EC Wine)" | link 13, link 14; new: an ARM64EC DXVK built with MinGW before 3.2, such as the hub's 3.1.1 (D15.41), may not have used DXVK's ARM paths [inferred] |
| VDD3 | On ARM64EC DXVK marks its entry points `hybrid_patchable` (`8c4fd272`, first in 3.1) and, from 3.2, the swap-chain dispatcher through a separate macro (`1f1dfc65`, `c6f453f7`), so that games and overlays that hook `Present` work on ARM64EC Proton. | [doc] | src | [expert/dxvk/01](../../expert/dxvk/01-tree-build-contributing.md), "ARM64X (for ARM64EC Wine)" | link 13, link 14; new: an ARM64EC DXVK older than 3.1 breaks `Present` hooks (overlays, some launchers) [inferred] |
| VDD4 | DXVK's `package-release.sh` runs `meson install --skip-subprojects` (since `2c5c5f1d`, in 3.2), keeps only `.dll` files, and writes `x64/`, `x32/` and, with `--build-arm64x` or `--arm64x-only`, `arm64x/` (`1015c599`, in 3.2). | [doc] | src | [expert/dxvk/01](../../expert/dxvk/01-tree-build-contributing.md), "Installing into a Wine prefix" | link 13, link 14; adds to D2.34 |
| VDD5 | DXVK's README installs by copying the DLLs into `system32` and `syswow64` and setting `native` overrides for `d3d8`, `d3d9`, `d3d10core`, `d3d11` and `dxgi` in `winecfg`; it does not mention ARM64X or ARM64EC. That `arm64x/` takes the place of `x64/` in an ARM64EC prefix's `system32` is the note's inference. | [doc] | src | [expert/dxvk/01](../../expert/dxvk/01-tree-build-contributing.md), "Installing into a Wine prefix" | link 13, link 14; new |
| VDD6 | DXVK's Windows builds load `winevulkan.dll` first and `vulkan-1.dll` second (`4d0d4558`, since 2.1), logging 'Vulkan: Found vkGetInstanceProcAddr in <dll> @ 0x…'; under Wine this skips the Windows Vulkan loader, so Vulkan layers installed on the Windows side do not load. | [doc] | src | [expert/dxvk/01](../../expert/dxvk/01-tree-build-contributing.md), "Installing into a Wine prefix" | link 13, link 14; new: in GameNative every DXVK version, 2.4.1 included, talks to Wine's Vulkan directly |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|
| VDL1 | An ARM64EC A/B (O14.8) should use a DXVK 3.2 or later build: only from 3.2 does a MinGW ARM64EC build reliably take DXVK's ARM paths with NEON helpers, so the hub's ARM64EC 3.1.1 is a weaker arm than B14.5's own 3.2 build. | VDD1, VDD2, D15.41, B14.5, O14.8 | link 13, link 14; adds to B14.5 and C14.9 |
| VDL2 | A Vulkan layer meant to pace or inspect DXVK on the phone must sit below Wine, on the Android side (as Gamescope's would), not in the Wine prefix; this agrees with D14.28, where only Gamescope's layer could carry present timing. | VDD6, D14.28 | link 13, link 14; adds to C14.6 |

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|
| VDO1 | Where GameNative puts the DLLs of an imported DXVK .wcp in an ARM64EC container, and whether an `arm64x/` set is used at all | Read GameNative's .wcp import code for the folder names it copies, or import a test package and list the container's `system32` | GameNative's source at v1.4.1; or the phone | Whether B14.5's ARM64X package can be loaded without a GameNative patch |

## Corrections found

None.
