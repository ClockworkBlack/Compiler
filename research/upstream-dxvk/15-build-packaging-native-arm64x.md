# DXVK 15: building, packaging, DXVK-native and the new ARM64X builds

> Compiled on 2 December 2026 from DXVK `master` at `736e80b`: `meson.build`, `meson_options.txt`, `src/meson.build`, `build-win32.txt`, `build-win64.txt`, `build-arm64x.txt`, `package-release.sh`, `package-native.sh`, `.gitmodules`, `.github/workflows/*`, `src/wsi/*`, `include/native/*`, the README, git history, and the GitHub release asset lists. **[doc]** unless labelled.

## The short version

- **Build = Meson + a MinGW cross compiler + glslang**, with five git submodules. `./package-release.sh <version> <dir> --no-package` produces `x64/` and `x32/` folders of DLLs **[doc]**.
- **Since 17 Sep 2026 upstream can build ARM64X DLLs** (`build-arm64x.txt`, `--build-arm64x`/`--arm64x-only`), and CI builds them on every push with llvm-mingw. An ARM64X DLL holds native ARM64EC code for x64 processes running under an ARM64EC Wine/Proton, so DXVK itself is not emulated (chapter 20) **[doc]**.
- **DXVK-native** (merged in 2.0) builds Linux `.so` files (`libdxvk_d3d11.so.0.30200`, …) for game ports, choosing a window system at run time with `DXVK_WSI_DRIVER` (SDL3, SDL2, GLFW, XCB, Wayland) **[doc]**.
- **Release builds are plain SSE2/SSE3 x86 code**; AVX builds are refused at compile time (2.7) because of toolchain problems and no expected benefit **[doc]**.

## 1. Requirements and submodules

README requirements: Wine 10.0+, **Meson ≥ 0.58**, **MinGW-w64 ≥ 10.0 with POSIX threads** (Debian/Ubuntu: choose the `-posix` alternatives; otherwise errors like "`std::cv_status` has not been declared"), and **glslang** (`glslang` or `glslangValidator`) **[doc]**.

| Submodule | Path | Purpose |
|---|---|---|
| Vulkan-Headers | `include/vulkan` | Vulkan API headers |
| SPIRV-Headers | `include/spirv` | SPIR-V headers |
| mingw-directx-headers (Joshua Ashton) | `include/native/directx` | D3D headers for native builds |
| libdisplay-info (DXVK fork, branch `dxvk`) | `subprojects/libdisplay-info` | EDID parsing (HDR, monitor info), built static |
| **dxbc-spirv** | `subprojects/dxbc-spirv` | The shader compiler (chapter 06) |

Clone with `git clone --recursive` (and `git config submodule.recurse true` so pulls update submodules, per the 2.0 notes) **[doc]**.

## 2. Meson specifics

- C++17, warning level 2, static MSVC runtime when built with MSVC (`b_vscrt=static_from_buildtype`) **[doc]**.
- **x86 flags:** `-msse -msse2 -msse3 -mfpmath=sse`; `util_bit.h` errors out for AVX/AVX2 builds with GCC on Windows **[doc]**.
- **MinGW link flags:** `-static -static-libgcc -static-libstdc++`; `--file-alignment=4096` (needed for debug symbols, and it spares Wine's loader a memory copy); `--disable-long-section-names` in release builds so tools that inspect PE files do not crash; `-gdwarf-4` in debug builds because Wine's backtraces need DWARF 4 **[doc]**.
- **32-bit:** `--enable-stdcall-fixup --kill-at` and `-mpreferred-stack-boundary=2` (stack alignment fixes; 2.6 worked around more 32-bit stack-alignment crashes) **[doc]**.
- **MSVC builds** emit PDBs (`/Z7`, `/DEBUG:FULL`) and use `/FILEALIGN:4096`; CI builds MSVC x86 and x64 on `windows-latest` with D3D8 headers fetched from an old DirectX SDK **[doc]**.
- Defines: `NOMINMAX`, `_WIN32_WINNT=0xa00` (Windows 10) **[doc]**.
- **Version:** `version.h` from `git describe --dirty=+` (so development builds show e.g. `v3.2-16-g736e80be`), `RELEASE` file (`3.2`), project version `3.2.0`; release builds use `-Db_ndebug=if-release` (assertions off since Sep 2024) **[doc]**.
- **Options** (`meson_options.txt`): `enable_dxgi`, `enable_d3d8`, `enable_d3d9`, `enable_d3d10`, `enable_d3d11` (all default on; D3D11 needs DXGI, D3D10 needs D3D11, D3D8 needs D3D9), `build_id`, and the native WSI features `native_sdl3`, `native_sdl2`, `native_glfw`, `native_xcb`, `native_wayland` (all `auto`) **[doc]**.

## 3. The packaging scripts

`package-release.sh <version> <destdir> [options]` **[doc]**:

| Option | Effect |
|---|---|
| (none) | Build win64 → `x64/`, win32 → `x32/`, then create `dxvk-<version>.tar.gz` |
| `--no-package` | Keep the folder, no tarball |
| `--dev-build` | Implies `--no-package`; keeps `build.64`/`build.32` for `meson install --skip-subprojects` rebuilds; no stripping |
| `--build-id` | Add `--build-id` to the link |
| `--64-only` / `--32-only` | One architecture |
| `--build-arm64x` | Also build `arm64x/` |
| `--arm64x-only` | Only `arm64x/` |

Each architecture gets its own Wine prefix during the build (`WINEARCH`, `WINEPREFIX` inside the build directory) and non-DLL artefacts are deleted **[doc]**.

`package-native.sh <version> <destdir>` builds 64-bit (`usr/lib`) and 32-bit (`usr/lib32`) native libraries with the host GCC (`-m64`/`-m32`), forcing the bundled libdisplay-info, and tars `usr/` as `dxvk-native-<version>.tar.gz` **[doc]**.

## 4. ARM64X (2026)

Timeline from git **[doc]**:

| Date | Commit | Author | Change |
|---|---|---|---|
| 9 Mar 2024 | `0776d76` | Billy Laws | "Support building for ARM64EC": treat EC as ARM64 so native intrinsics are used, although `__x86_64__` is defined |
| 19–20 Aug 2026 | `fd666da`, `8c4fd27` | Paul Gofman, Jacek Caban | `DXVK_HOTPATCHABLE` fixed; on ARM64EC it uses the `hybrid_patchable` attribute |
| 17 Sep 2026 | `7dd5edc`, `1015c59`, `0f5c295` | Arkadiusz Hiler | `build-arm64x.txt`; `package-release.sh --build-arm64x/--arm64x-only`; **CI builds arm64x** |
| 13–16 Nov 2026 | `1f1dfc6`, `c6f453f` | Ryan Houdek | Hot-patchable DXGI swap-chain dispatcher, so that Shrek 2 Remastered, which hooks those functions, works on ARM64EC Proton; a gcc-mingw `ms_hook_prologue` bug shifted vtable entries by 32 bytes (broke Deadlock) |
| 20 Nov 2026 | `7abe35f`, `3d58463` | GamerJam96 | Recognise `__arm64ec__` in architecture checks; ARM64 NEON versions of `bcmpeq`, `bcndcpy`, `bclear` in `util_bit.h` (validated by emulated checks; "hardware performance … not evaluated") |
| 21 Nov 2026 | `9e57fa0` | WinterSnowfall | "Reinstate former x86-64 build path" |

**The cross file** `build-arm64x.txt` uses the `arm64ec-w64-mingw32-*` toolchain with `-marm64x` for compile and link, `-march=armv8.2-a -mtune=cortex-x3`, `cpu_family = 'aarch64'` **[doc]**. CI's artifacts job installs **llvm-mingw 20260908** for it, while x86 builds keep using Arch's `mingw-w64-gcc` **[doc]**.

**What ships:** the CI artifacts (`dxvk-win-<branch>-<sha>`) include `arm64x/`. *Corrected 3 Dec 2026 (DXVK at v3.2, `1011dd9`: `.github/workflows/artifacts.yml` lines 34, 41, 74 and 78–93, `package-release.sh` line 3; [run #9562](https://github.com/doitsujin/dxvk/actions/runs/45854681840); read 3 Dec 2026; chain D14.42):* each CI run keeps one merged artifact, `dxvk-<branch>-<sha>`, with the Windows and Linux builds; the per-platform `dxvk-win-…` and `dxvk-native-…` artifacts are deleted after the merge (`delete-merged: true`). For the 3.2 commit it is run #9562's `dxvk-master-1011dd9…`, 49.1 MB, and downloading it needs a GitHub sign-in. That it holds `arm64x/` follows from the job passing `--build-arm64x` to a script that stops at any failed step (`set -e`); its contents were not listed **[inferred]**. The **official 3.2 release lists a single `dxvk-3.2.tar.gz` (17.8 MB)**. *Answered 3 Dec 2026 (chain O14.9):* it holds no `arm64x/`, only `x32/` and `x64/`: i386 DLLs and plain x86-64 ones with no ARM64EC (CHPE) metadata, read from their PE headers **[doc]**. The release was packed without `--build-arm64x`, so an ARM64X DXVK 3.2 comes only from a CI artifact (a GitHub sign-in to download, kept 90 days by default) or from building the tag with that flag **[inferred]**. VKD3D-Proton is the same: its recipe (an `arm64x` cross file, `--build-arm64x`, a CI job) landed 15–22 Sep 2026 and is in tag v3.1, but its 3.1 archive holds only `x86/` and `x64/` **[doc]**. Community packagers already publish ARM64EC DXVK builds for Android front ends (the Winlator WCP hub lists `3.2-arm64ec`) **[report]**.

**What ARM64X means** **[inferred]**, from how ARM64EC works on Windows-on-ARM and Wine: an ARM64X DLL contains both ARM64EC code (callable from x64 code in the same process through the EC ABI) and native ARM64 code. In an ARM64EC Wine/Proton running an x64 game under FEX or another x64 emulator, DXVK's own code then runs natively instead of being emulated, while the game's code is still emulated. The repository's earlier measurement (an ARM64EC DXVK 2.4.1 build about 4% slower than the x86-64 build in GTA V on an 8 Gen 2, [FPS notes](../fps/notes/gtav-translation-stack.md)) shows this is not automatically a speed-up **[other]**.

## 5. DXVK-native

- **History:** Joshua Ashton's dxvk-native fork, upstreamed in **2.0** (Nov 2022) so that Linux ports can use DXVK as a drop-in Direct3D implementation. Valve uses it in its own ports (for example the Vulkan renderer of Portal 2's native build, per forum reports) **[doc]** + **[report]**.
- **Output:** libraries named `libdxvk_d3d9.so`, `libdxvk_d3d11.so`, `libdxvk_dxgi.so`, … with an ABI-versioned soname: version `0.` + major + two-digit minor + two-digit patch, so 3.2.0 → `.so.0.30200` (`dxvk_so_version` in `meson.build`); pkg-config files `dxvk-d3d11.pc` etc. **[doc]**.
- **Window systems:** compiled-in backends among SDL3, SDL2, GLFW, XCB and Wayland; **`DXVK_WSI_DRIVER` must be set** (no default off Windows: "DXVK_WSI_DRIVER environment variable unset" is a fatal error). XCB and Wayland "external" backends replaced an Xlib one on 18 Nov 2026 (ficool2); the Wayland backend currently reports a fixed 1920×1080@60 mode ("TODO dummy") **[doc]**.
- **Headers:** `include/native` provides Windows base types and D3D headers; porting notes: `__uuidof(type)` works, `__uuidof(variable)` does not (use `__uuidof_var`) **[doc]**.
- **Release builds** of native are made in the Steam Runtime "sniper" SDK container; releases up to 3.1.1 attach `dxvk-native-<ver>-steamrt-sniper.tar.gz`; the 3.2 asset list shows only the Windows tarball **[doc]** (asset lists read 2 Dec 2026).
- For porters, the wiki's Feature-support and Developer-guidelines pages apply (chapter 18) **[doc]**.

## 6. Continuous integration

`.github/workflows` **[doc]**:

- **`artifacts.yml`** (every push and PR): Arch Linux container with `mingw-w64-gcc`, `glslang`, `meson`, plus llvm-mingw for arm64x → `package-release.sh … --no-package --build-arm64x`; Steam Runtime sniper container → `package-native.sh`; merged artifact `dxvk-<ref>-<sha>`. These are the "development builds" the README links to.
- **`test-build-windows.yml`**: MSVC x86/x64 builds with Visual Studio's Meson backend.
- Issue templates: bug reports must confirm that the description is not pasted from an AI model, and include GPU, driver, Wine and DXVK versions, an apitrace if possible, and full Proton/Wine logs (chapter 17).

## 7. Contributor rules (for anyone patching DXVK)

- **`AGENTS.md`** (in the repository root): communication with upstream "is for humans only" (no PRs or issues opened by agents; no AI-written PR or issue descriptions), triage by assembling a **reproducer** and logs before proposing fixes, **bisect** regressions, brief commit messages explaining *why*, no `Assisted-by:`/`Co-authored-by:` trailers naming tools, and authors must disclose AI assistance in the merge request **[doc]**.
- Commit subjects use a component prefix: `[dxvk]` (2,997 commits), `[d3d11]` (1,339), `[d3d9]` (1,205), `[util]` (691), `[dxbc]` (458, legacy), `[dxgi]` (386), `[meta]` (327), `[d3d8]` (105), `[build]`, `[hud]`, `[dxso]`, `[d3d10]`, `[spirv]` … ([data/commit-subject-tags.tsv](data/commit-subject-tags.tsv)) **[doc]**.
- The PR template and wiki pages are the official channels; the wiki's Windows page says Windows-specific AMD/Intel driver bugs are not of interest unless they are DXVK regressions **[doc]**.
