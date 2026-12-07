# expert/dxvk, link 13: building DXVK as ARM64X for an ARM64EC Wine, and how DXVK lands in a Wine prefix

> **Slice:** `expert-dxvk-link13` · **Prefix:** `VD` · **Sections:** 2 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 1 of 1 data lines (as staged: 6 of 6)

These two sections are what a self-built DXVK for GameNative's ARM64EC Wine (B14.5) would rest on. DXVK's ARM64X recipe is a plain cross file for an `arm64ec-w64-mingw32` toolchain with `-marm64x`; the source fixes that make ARM64EC builds pick DXVK's ARM code paths under MinGW and give them NEON helpers landed only in November 2026, in 3.2. DXVK's README knows nothing of ARM64X, and under Wine DXVK loads `winevulkan.dll` directly, so Windows-side Vulkan layers never run beneath it.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| ARM64X (for ARM64EC Wine) | [expert/dxvk/01](../../expert/dxvk/01-tree-build-contributing.md), "ARM64X (for ARM64EC Wine)" | VDD1, VDD2, VDD3 | D2.34 (no ARM64X in the 3.2 archive; the CI flags and llvm-mingw 20260908), D14.29 |
| Installing into a Wine prefix | [expert/dxvk/01](../../expert/dxvk/01-tree-build-contributing.md), "Installing into a Wine prefix" | VDD4, VDD5, VDD6 | D15.40 (GameNative unpacks DXVK from its own archive) |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| VDD4 | DXVK's `package-release.sh` runs `meson install --skip-subprojects` (since `2c5c5f1d`, in 3.2), keeps only `.dll` files, and writes `x64/`, `x32/` and, with `--build-arm64x` or `--arm64x-only`, `arm64x/` (`1015c599`, in 3.2). | [doc] | src | [expert/dxvk/01](../../expert/dxvk/01-tree-build-contributing.md), "Installing into a Wine prefix" | link 13, link 14; adds to D2.34 |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|
| VDL1 | An ARM64EC A/B (O14.8) should use a DXVK 3.2 or later build: only from 3.2 does a MinGW ARM64EC build reliably take DXVK's ARM paths with NEON helpers, so the hub's ARM64EC 3.1.1 is a weaker arm than B14.5's own 3.2 build. | VDD1, VDD2, D15.41, B14.5, O14.8 | link 13, link 14; adds to B14.5 and C14.9 |

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|
| VDO1 | Where GameNative puts the DLLs of an imported DXVK .wcp in an ARM64EC container, and whether an `arm64x/` set is used at all | Read GameNative's .wcp import code for the folder names it copies, or import a test package and list the container's `system32` | GameNative's source at v1.4.1; or the phone | Whether B14.5's ARM64X package can be loaded without a GameNative patch |

## Corrections found

None.
