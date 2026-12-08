# DXVK: the tree, the build, shared utility code and how changes are made

> **Project:** DXVK · **Pin:** `736e80bedeb4` (2 Dec 2026) · **AI rules:** [short form](../00-ai-rules.md#dxvk)
> **Read this when:** you need to find where something lives in DXVK; you are building DXVK for Windows x86, x86-64 or ARM64X (the build an ARM64EC Wine such as the Fold 7's needs), or natively for Linux; a build fails; you are about to use `Rc`, `Com`, `ComObject`, the logger, the config store or the lock classes in a patch; you are writing a commit subject or preparing a change for the owner to submit.
> **Read first:** [00-ai-rules.md](../00-ai-rules.md#dxvk) (what an AI may and may not do in DXVK).
> **Covers:** `meson.build`, `meson_options.txt`, `build-win32.txt`, `build-win64.txt`, `build-arm64x.txt`, `package-release.sh`, `package-native.sh`, `version.h.in`, `buildenv.h.in`, `.gitmodules`, `.github/`, `AGENTS.md`, `LICENSE`, `README.md`, `src/meson.build` and the `meson.build` of each `src/` directory, `src/util/` (read in full for the parts below), `src/vulkan/vulkan_loader.cpp`, and the git history of these paths, with subject counts over 1 Jan to 2 Dec 2026.

## 1. The model in one screen

DXVK is one Meson project that builds up to five DLLs (`d3d8`, `d3d9`, `d3d10core`, `d3d11`, `dxgi`) from five front ends that all sit on one static library, `libdxvk` (`src/dxvk/`). Everything is C++17. There are no unit tests in this tree; the shader compiler's tests live in its own project.

```text
src/d3d8 ──► src/d3d9 ─┐                         (d3d8.dll calls d3d9's Direct3DCreate9)
src/d3d10 (inside d3d11.dll) + d3d10core.dll ─► src/d3d11 ─► src/dxgi
                       └──────────────┬──────────┘
                              src/dxvk  (libdxvk: device, context, CS thread, memory, pipelines)
              ┌──────────┬────────────┼─────────────┬──────────────────────────┐
           src/util   src/spirv   src/vulkan      src/wsi            subprojects/dxbc-spirv
     (Rc, Com, locks,  (SPIR-V     (loads          (win32, SDL2/3,    (DXBC and SM1-3 → IR → SPIR-V)
      log, config)     helpers)    winevulkan)     GLFW, XCB, Wayland)
```

- **Windows build** (the one Wine uses): cross-compiled with MinGW (GCC or llvm-mingw) through a cross file, or with MSVC. Output DLLs are copied into a prefix's `system32`/`syswow64` and set to `native` in `winecfg`.
- **ARM64X build**: `build-arm64x.txt` drives an `arm64ec-w64-mingw32-*` toolchain with `-marm64x`. CI uses llvm-mingw. This is the build an ARM64EC Wine on a phone needs.
- **Native build**: Linux (and macOS) shared objects named `libdxvk_*.so` for ports that call D3D directly without Wine.
- **Generated at build time**: GLSL shaders compiled to SPIR-V headers by `glslang`, `version.h` from `git describe`, `buildenv.h` from the compiler.
- **Rules for code**: objects are reference counted with `Rc<T>` (internal) or `Com<T>` (COM); COM objects carry two counts, public and private. Use `dxvk::mutex`/`dxvk::thread`, not the `std::` ones, on Windows. Commit subjects start with a bracketed component, `[dxvk]` most often.

## 2. Map

| Path | What it is | Start reading at |
|---|---|---|
| `src/dxvk/` | The core runtime: instance, adapter, device, context, CS thread, memory, resources, pipelines, presenter, HUD. Built as a static library | `src/dxvk/meson.build` (`dxvk_src`), then [02](02-device-context-and-cs-thread.md) |
| `src/dxvk/shaders/` | GLSL for present, cursor, mip generation and a dummy fragment shader | `dxvk_shaders` in `src/dxvk/meson.build` |
| `src/dxvk/hud/` | The HUD and its shaders | `dxvk_hud.cpp` |
| `src/d3d11/` | D3D11 front end; also compiles `src/d3d10/*.cpp` and `src/dxgi/dxgi_format.cpp` into `d3d11.dll` | `d3d11_dll` in `src/d3d11/meson.build` |
| `src/d3d10/` | D3D10 wrappers over D3D11. Only `d3d10_core.cpp` becomes its own DLL, `d3d10core.dll`, which calls `D3D11CoreCreateDevice` | `src/d3d10/meson.build` |
| `src/dxgi/` | DXGI: factory, adapters, outputs, swap-chain dispatch | `dxgi_dll` |
| `src/d3d9/` | D3D9 front end, including fixed-function emulation | `d3d9_dll` |
| `src/d3d8/` | D3D8 front end, a translation onto D3D9 | `d3d8_interface.cpp` (`d3d9::Direct3DCreate9`) |
| `src/util/` | Shared utilities (section 5) | `src/util/meson.build` |
| `src/spirv/` | `SpirvCodeBuffer` and SPIR-V instruction helpers | `spirv_code_buffer.h` |
| `src/vulkan/` | Loading the Vulkan library and the function tables `vk::LibraryFn`, `vk::InstanceFn`, `vk::DeviceFn` | `vulkan_loader.h` |
| `src/wsi/` | Window-system back ends: `src/wsi/win32/`, `src/wsi/sdl2/`, `src/wsi/sdl3/`, `src/wsi/glfw/`, `src/wsi/xcb/`, `src/wsi/wayland/`; EDID parsing in `wsi_edid.cpp` | `wsi_platform.cpp` |
| `include/vulkan/` | Submodule: Khronos Vulkan-Headers | `.gitmodules` |
| `include/spirv/` | Submodule: Khronos SPIRV-Headers | |
| `include/native/` | Windows type and DirectX header shims for the native build; `include/native/directx/` is a submodule of MinGW DirectX headers; `include/native/wsi/` holds the public `native_*.h` headers | `include/native/meson.build` |
| `include/openvr/` | `openvr.hpp`, Valve's header (BSD licence in `include/openvr/LICENSE`) | |
| `subprojects/dxbc-spirv/` | Submodule: the shader compiler (DXBC and SM1–3 front ends, an IR, a SPIR-V back end; MIT). Covered in [05](05-dxbc-spirv-compiler.md) | `subprojects/dxbc-spirv/meson.build` |
| `subprojects/libdisplay-info/` | Submodule: a fork of libdisplay-info on branch `dxvk`, linked statically for EDID and HDR metadata | `dep_displayinfo` in `meson.build` |
| `dxvk.conf` | The documented user configuration file: every option, commented out, with its default (104 option lines of the form `# name.option =`) | Options themselves: [10](10-config-debugging-testing.md) |
| `VP_DXVK_requirements.json` | A Vulkan profiles file listing the features and extensions for `VP_DXVK_d3d9_baseline` up to `VP_DXVK_d3d11_level_12_1_optimal`. Nothing in the build reads it; it is a machine-readable statement of requirements | [09](09-vulkan-requirements-and-drivers.md) |
| `build-win32.txt`, `build-win64.txt`, `build-arm64x.txt` | Meson cross files | Section 3 |
| `package-release.sh`, `package-native.sh` | Release scripts: build each architecture, install, strip, tar | Section 3 |
| `version.h.in`, `buildenv.h.in` | Templates for `DXVK_VERSION`, and `DXVK_TARGET`, `DXVK_COMPILER`, `DXVK_COMPILER_VERSION` | Top-level `meson.build` |
| `RELEASE` | The release number as plain text (`3.2` at the pin) | |
| `AGENTS.md`, `.github/` | AI rules, pull-request template, issue forms, CI | Section 7 |

## 3. The build

### Options

All in `meson_options.txt`:

| Option | Type, default | Effect |
|---|---|---|
| `enable_dxgi`, `enable_d3d8`, `enable_d3d9`, `enable_d3d10`, `enable_d3d11` | boolean, `true` | Build that DLL. `src/meson.build` stops with an error if D3D11 is on without DXGI, D3D10 without D3D11, or D3D8 without D3D9 |
| `build_id` | boolean, `false` | Adds `-Wl,--build-id` |
| `native_sdl3`, `native_sdl2`, `native_glfw`, `native_xcb`, `native_wayland` | feature, `auto` | Native build only: each found or allowed back end adds `-D` with `DXVK_WSI_SDL3`, `DXVK_WSI_SDL2`, `DXVK_WSI_GLFW`, `DXVK_WSI_XCB` or `DXVK_WSI_WAYLAND` |

The project itself (top-level `meson.build`) sets `cpp_std=c++17`, `warning_level=2`, `b_vscrt=static_from_buildtype`, requires Meson 0.58 or newer, and declares version `3.2.0`.

### Windows builds (MinGW)

What the top-level `meson.build` adds when `platform == 'windows'` and the compiler is not MSVC, and why:

| Setting | Why (from the comment or commit) |
|---|---|
| `-static -static-libgcc -static-libstdc++` | The DLLs depend on no MinGW runtime DLL |
| `-Wl,--file-alignment=4096` | Debug symbols work, and the Wine loader can map the file without a copy |
| `-Wl,--disable-long-section-names` (release only) | PE section names of 8 characters; tools that inspect DLLs can crash otherwise. Added for an anti-cheat code-signing check `[log]` `649c4bc0` |
| `-gdwarf-4` (debug only) | Wine's own back traces read only DWARF 4 |
| 32-bit only: `-Wl,--enable-stdcall-fixup -Wl,--kill-at`, `-mpreferred-stack-boundary=2` | stdcall export names, and MinGW's 32-bit stack alignment |
| `-DNOMINMAX -D_WIN32_WINNT=0xa00 -DDXVK_WSI_WIN32` | Windows 10 API level; the win32 WSI. These three are added for MSVC too: they sit outside the `if not dxvk_is_msvc` block |

`compiler_args` also lists `-msse -msse2 -msse3 -mfpmath=sse` for every target. They go through `cpp.get_supported_arguments()`, so a compiler that rejects them (an ARM one) drops them silently `[inferred]` from the call in `meson.build`.

`src/util/util_bit.h` refuses AVX builds with MinGW GCC (`#error "AVX-enabled builds not supported due to stack alignment issues."`); clang is allowed since `2cb40186`, whose message says GCC does not realign the stack for 256-bit spills under the 16-byte Windows ABI `[log]`.

### MSVC

When `cpp.get_argument_syntax() == 'msvc'` the build adds `/Z7`, `/FILEALIGN:4096` and `/DEBUG:FULL` (PDBs for Windows users) and uses `rc` for resources. CI builds x86 and x64 this way (`.github/workflows/test-build-windows.yml`), and it downloads `d3d8.h`, `d3d8types.h` and `d3d8caps.h` from an old SDK collection (DXSDK Aug 2007) first; the workflow gives no reason, presumably because the current Windows SDK lacks the D3D8 headers `[inferred]`.

### ARM64X (for ARM64EC Wine)

`build-arm64x.txt` in full sets `arm64ec-w64-mingw32-gcc`/`g++`/`ar`/`strip`/`windres`, `-march=armv8.2-a -mtune=cortex-x3 -marm64x` for compile and `-marm64x` for link, and `cpu_family = 'aarch64'`. Its commit says it targets "the same minimal ARM hardware that Proton targets" `[log]` `7dd5edc1`.

- What it produces: ARM64X PE DLLs, which hold native ARM64 code and ARM64EC code in one file, so they load both in ARM64 processes and in emulated x86-64 processes `[inferred]` from the `-marm64x` flag; the flag's meaning is the toolchain's, not DXVK's.
- What it needs: a toolchain with those `arm64ec-w64-mingw32-` names. CI provides llvm-mingw `20260908` (`.github/workflows/artifacts.yml`, which then runs `./package-release.sh ... --no-package --build-arm64x`).
- `package-release.sh --build-arm64x` builds it next to x64 and x32; `--arm64x-only` builds only it. Output goes to `arm64x/` in the package (`build_arch arm64x arm64x`) `[log]` `1015c599`.
- Source-level support for ARM64EC: an ARM64EC compiler defines the x86-64 macros as well, so `src/util/util_bit.h` tests `__arm64ec__`/`_M_ARM64EC` before deciding `DXVK_ARCH_X86` or `DXVK_ARCH_ARM64` (`0776d764`, 2024; `7abe35f7`, Nov 2026). NEON versions of `bit::bclear()`, `bit::bcmpeq()` and `bit::bcndcpy()` came in `3d584633` (20 Nov 2026); before that, ARM builds used `std::memset` (bclear), `std::memcmp` (bcmpeq) and a per-dword loop (bcndcpy) `[log]` `3d584633^`.
- Hot-patching on ARM64EC: `src/util/util_hotpatch.h` defines `DXVK_HOTPATCHABLE` as `__attribute__((hybrid_patchable))` under `__arm64ec__` (`8c4fd272`) and a second macro, `DXVK_HOTPATCHABLE_ARM64EC`, which is empty on x86. The swap-chain dispatcher (`src/dxgi/dxgi_swapchain_dispatcher.h`) uses the second one, because MinGW GCC's `ms_hook_prologue` shifts vtable entries by 32 bytes and crashed a game on x86 `[log]` `c6f453f7`. The marks exist so that games which hook `Present` and friends work on ARM64EC Proton `[log]` `1f1dfc65`.

### Native (non-Windows) build

Used for game ports that call D3D9 or D3D11 directly on Linux (`README.md`, "DXVK Native"). Differences in `meson.build`: names gain the prefix `dxvk_` (`libdxvk_d3d11.so`), a version suffix `0.<major><minor><patch>` with minor and patch padded to two digits (`0.30200` for 3.2.0), `include/native/` is added to the include path and installed under `include/dxvk`, and pkg-config files are generated. `package-native.sh` builds `-m64` into `lib` and `-m32` into `lib32`, and forces the bundled libdisplay-info. CI builds it in the Steam Runtime "sniper" SDK container.

The README says the WSI back end is chosen by `DXVK_WSI_DRIVER` with "`SDL3`, `SDL2`, and `GLFW`"; at the pin `src/wsi/` also has `src/wsi/xcb/` and `src/wsi/wayland/` back ends (`aabbf004`, 18 Nov 2026, which also removed xlib). The README is behind the source.

### What is generated

| Output | From | Rule |
|---|---|---|
| `<shader>.h` with a SPIR-V array named after the file | `.vert`/`.frag`/`.comp` files listed in each `meson.build` | `glsl_generator`: `glslang --target-env vulkan1.3 --vn @BASENAME@`; debug builds add `-gVS` |
| `version.h` (`DXVK_VERSION`) | `git describe --dirty=+` | `vcs_tag` |
| `buildenv.h` | compiler id, version, CPU family | `configure_file` |
| `.res`/`.o` version resources | `version.rc` files | `wrc_generator` (`windres`, or `rc` with MSVC) |

Most of DXVK's own internal shaders (clears, copies, blits, resolves) are no longer GLSL: they were rewritten to be built at run time with the dxbc-spirv IR in February 2026 (`756c3246`, then `0053d70d`, `ce6520f6`, `a2e49fb7`, `aa451e69`) `[log]`. Only present, cursor, mip generation, the dummy fragment shader and the HUD remain GLSL in `src/dxvk/`.

### Installing into a Wine prefix

`package-release.sh <version> <destdir>` runs `meson setup --cross-file build-<arch>.txt --buildtype release --strip -Db_ndebug=if-release`, then `meson install --skip-subprojects` (`2c5c5f1d`: so the subprojects' files are not installed), then deletes everything in the output directory that is not a `.dll`. The x64 build goes to `x64/` (renamed back from `x86` in `9e57fa0b`), the 32-bit build to `x32/`. `--dev-build` keeps the build directories and skips the tarball; rebuild with `meson install --skip-subprojects` inside `build.win64`.

To install (`README.md`): copy `x64/*.dll` to `drive_c/windows/system32`, `x32/*.dll` to `drive_c/windows/syswow64`, and set `native` overrides for `d3d8`, `d3d9`, `d3d10core`, `d3d11` and `dxgi` in `winecfg`. On an ARM64EC prefix the `arm64x/` DLLs take the place of `x64/` in `system32` `[inferred]`; the README does not mention ARM64X. GameNative ships its own DXVK builds, so on the Fold 7 this matters only when a custom build is dropped in.

At run time, on Windows builds, `src/vulkan/vulkan_loader.cpp` (`loadVulkanLibrary()`) tries `winevulkan.dll` first and `vulkan-1.dll` second, logging `Vulkan: Found vkGetInstanceProcAddr in <dll>` (`4d0d4558`, 2023). Under Wine this skips the Windows Vulkan loader, which is why Vulkan layers set for Windows do not load (`dxvk_instance.cpp` has a comment that layers are unsupported on winevulkan). `env::isWineVulkan()` (`src/util/util_env.cpp`) asks whether `winevulkan.dll` is loaded and is used to pick Wine-specific paths.

## 4. Commit history at a glance

From 1 Jan to 2 Dec 2026 the history has 901 commits and no merge commits: pull requests are rebased or squashed onto `master` `[log]`. Subject prefixes counted with `git log --no-merges --since=2026-01-01 --format=%s`:

| Prefix | Commits | Typical content |
|---|---|---|
| `[dxvk]` | 416 | `src/dxvk/` |
| `[d3d9]` | 217 | `src/d3d9/` |
| `[meta]` | 96 | 68 of them "Update dxbc-spirv" (submodule bumps); releases; README; cross files |
| `[d3d11]` | 46 | |
| `[util]` | 42 | Mostly app profiles in `src/util/config/config.cpp`, some helpers |
| `[dxgi]` | 21 | |
| `[d3d8]` | 17 | |
| `[wsi]` 5, `[build]` 3, `[CI]` 3, `[spirv]` 2, `[include]` 2, `[hud]` 2, `[d3d11,d3d9]` 2, others 1 each | | Several components are joined with a comma: `[d3d11,d3d9]` |
| No prefix | 19 | Mostly outside contributions |

One author wrote 688 of the 901; the next two wrote 82 and 40 `[log]`. Releases are commits named `[meta] Release 3.2` (`1011dd97`, 26 Nov 2026).

## 5. Shared utility code (`src/util/`)

### Reference counting

| Type | Where | What it does | Rule |
|---|---|---|---|
| `RcObject` | `src/util/rc/util_rc.h` | An atomic `uint32_t` count; `incRef()`/`decRef()` return the new count | Derive internal objects from it and hold them by `Rc<T>` |
| `Rc<T>` | `src/util/rc/util_rc_ptr.h` | Intrusive smart pointer. If `T::decRef()` returns `void`, the object manages its own lifetime; otherwise `Rc` deletes it at zero (marked "Deprecated, objects should manage themselves now") | `unsafeInsert()`, `unsafeExtract()` and `unsafeCreate()` skip the count: use them only when the count is handled elsewhere |
| Self-managing objects | `DxvkBuffer`, `DxvkImage` (`decRef()` declared in `dxvk_buffer.h`, `dxvk_image.h`), `DxvkSampler` (recycled at zero), `DxvkShader` (deleted at zero), GPU events | `decRef()` returns `void` and decides what happens at zero (return to a pool, defer deletion) | See [03](03-memory-and-resources.md) for buffers and images |
| `ComObject<Base>` | `src/util/com/com_object.h` | Implements `AddRef`/`Release` with two counts: `m_refCount` (what the application sees) and `m_refPrivate`. When the public count goes from 0 to 1 it takes one private reference; when it drops to 0 it releases it. The object is deleted when the private count reaches 0 | The comment says why: games break if the visible count is higher than they expect, yet DXVK must sometimes keep objects the application has released |
| `ComObjectClamp<Base>` | same file | `Release()` at a public count of 0 stays at 0 instead of wrapping | D3D9 behaviour some games rely on |
| `Com<T, Public>` | `src/util/com/com_pointer.h` | Smart pointer that calls `AddRef`/`Release` (`Public = true`, the default) or `AddRefPrivate`/`ReleasePrivate` (`false`). `pubRef()` and `prvRef()` convert | Internal links between COM objects that the application must not see (a view holding its resource, a device holding a context) use private references |
| `InitReturnPtr()` | `com_object.h` | Sets an out-pointer to null | Call it first in COM methods that return an interface, so a failed call leaves null |

`HasLiveReferences()` ignores the top bit of the private count, because `ReleasePrivate()` adds `0x80000000` before `delete this`; that keeps a re-entrant `AddRefPrivate`/`ReleasePrivate` pair during destruction from deleting the object twice `[inferred]` from the code.

### Threads and locks

`src/util/thread.h`:

- On `_WIN32`, `dxvk::thread` is a wrapper over Win32 threads (its comment: "Drop-in replacement for std::thread using plain win32 threads"), `dxvk::mutex` and `dxvk::shared_mutex` are SRW locks ("implemented with `futex` in wine"), `dxvk::recursive_mutex` is a critical section and `dxvk::condition_variable` is a Win32 condition variable. Elsewhere they are the `std::` types. Use the `dxvk::` names everywhere so both builds work.
- `ThreadPriority` has two values, `Normal` and `Lowest`; on Linux `Lowest` maps to `SCHED_IDLE` where available.
- `this_thread::isInModuleDetachment()` calls ntdll's `RtlDllShutdownInProgress`. Destructors of `DxvkDevice`, the D3D11 immediate context, swap chains and the D3D9 device return early when it is true, because the worker threads are already gone during process exit and waiting for them would hang (`DxvkDevice::~DxvkDevice()` in `src/dxvk/dxvk_device.cpp`).

`src/util/sync/`:

| Class | File | Use |
|---|---|---|
| `sync::Spinlock` | `sync_spinlock.h` | Short critical sections. `sync::spin()` probes 200 times between yields, using `_mm_pause` on x86 and `yield` on ARM64 |
| `sync::RecursiveSpinlock` | `sync_recursive.h` | Re-entrant spin lock |
| `sync::TicketLock` | `sync_ticketlock.h` | Fair lock; revived in `c6409359` (Oct 2026) |
| `sync::Signal` | `sync_signal.h` | Abstract CPU-side timeline: `value()`, `signal(v)`, `wait(v)` |
| `ScopedDeviceLock`, `ScopedDeviceGuard` | `sync_scoped.h` | The D3D9/D3D8 device lock, shared since `6bbca919` (Sep 2026) |

### Logging

`src/util/log/log.h` (`Logger::trace()`, `debug()`, `info()`, `warn()`, `err()`). Level from `DXVK_LOG_LEVEL`: `trace`, `debug`, `info`, `warn`, `error`, `none`; default `info` (`Logger::getMinLogLevel()`). On Windows the logger looks up `__wine_dbg_output` in ntdll; if found it writes there (it appears on Wine's stderr), and if not found it writes nothing to stderr, because some Windows games crash when the standard streams are written. A file `<exe>_<component>.log` is written in `DXVK_LOG_PATH`; when `DXVK_LOG_PATH` is unset and Wine output is available, no file is written; `DXVK_LOG_PATH=none` disables files (`Logger::getFileName()`).

### The config store

`src/util/config/config.h` (`Config`, `getOption<T>()`, `Tristate`, `applyTristate()`), `config.cpp`:

- `Config::getUserConfig()` reads `$DXVK_CONFIG_FILE`, else `dxvk.conf` in the working directory, then the `;`-separated `DXVK_CONFIG` variable.
- `Config::getAppConfig()` matches the executable name against built-in profiles: `g_deckProfiles` when `SteamDeck=1`, then `g_profiles` (regular expressions, `std::regex::extended | icase`), then `g_hashedProfiles`. It logs `Found built-in config:` with each option.
- `Config::merge()` uses `insert`, so the config merged first wins. How the instance orders user and app config is in [02](02-device-context-and-cs-thread.md#3-start-up-instance-adapters-device).
- A `Tristate` option is `Auto`, `False` or `True`; `applyTristate(bool&, Tristate)` forces a detected default only when the user set one.

The options themselves are [10](10-config-debugging-testing.md).

### Small helpers a patch is expected to use

| Helper | File | Note |
|---|---|---|
| `Flags<T>` | `util_flags.h` | Bit set over an enum; `set()`, `clr()`, `test()`, `any()` |
| `small_vector<T, N>` | `util_small_vector.h` | Inline storage for N elements |
| `lru_list` | `util_lru.h` | LRU ordering for caches |
| `Lazy<T>` | `util_lazy.h` | Object created on first use under a mutex |
| `bit::popcnt`, `tzcnt`, `lzcnt`, `bsf`, `bit::bitset<N>`, `bit::BitMask`, `bit::bclear()`, `bit::bcmpeq()`, `bit::bcndcpy()`, `bit::fnv1a_hash()` | `util_bit.h` | `bclear()` assumes 64-byte alignment and uses non-temporal stores; `bcmpeq()` requires `alignof(T) >= 16`; `bcndcpy()` copies dwords and returns a mask of those that changed |
| `align()`, `divCeil()`, `fclamp()` | `util_math.h` | Alignment fixed for overflow in `3334d185` |
| `str::format()`, `str::split()`, `str::topath()` | `util_string.h` | Logging strings and paths |
| `env::getEnvVar()`, `env::getExeName()`, `env::is32BitHostPlatform()`, `env::isWineVulkan()` | `util_env.h` | |
| `DxvkError` | `util_error.h` | The exception thrown for fatal set-up errors |
| `GpuFlushTracker` | `util_flush.h` | When a front end should flush: [02](02-device-context-and-cs-thread.md) |
| `MemoryFile`, `MemoryFilePool` | `util_unmap.h` | Only when `DXVK_USE_UNMAPPABLE_MEMORY` is defined, which is 32-bit Windows only: lets 32-bit games keep large CPU copies outside their address space (`0819d1dd`) |
| `likely()`, `unlikely()`, `force_inline` | `util_likely.h` | |

## 6. Coding style, as the code shows it

- Everything is in `namespace dxvk` (sub-namespaces `dxvk::bit`, `dxvk::env`, `dxvk::str`, `dxvk::sync`, `dxvk::vk`). Headers start with `#pragma once`. Indentation is two spaces, also inside namespaces. Doxygen comments use `\brief`, `\param [in]`, `\returns`.
- Classes in the core are `Dxvk...` (`DxvkContext`); front-end classes are `D3D11...`, `D3D9...`, `Dxgi...`. Members are `m_name`, statics `s_name`, globals `g_name`. Core methods are camelCase (`clearRenderTarget`); front-end methods follow COM in PascalCase (`EmitCs`, `GetBufferSlice`).
- **Lambda captures in CS commands start with `c`** and are moved or copied in: `EmitCs([cImage = std::move(image)] (DxvkContext* ctx) { ctx->discardImage(cImage); });` (`src/d3d11/d3d11_context.cpp`). Exceptions exist (`[=]` in `d3d11_context.cpp`, `[this, ...]` and one by-reference capture `[&cIaState = m_iaState]` in `src/d3d9/d3d9_device.cpp`), so follow the pattern of the code around a change. The lambda runs later on another thread; see [02](02-device-context-and-cs-thread.md#4-the-cs-command-stream).
- Unsigned literals carry `u` (`0u`, `64u`). `unlikely()` marks error and slow paths.
- No new third-party dependency without a submodule or `subprojects/` entry; system Vulkan or SPIR-V headers are used only if the submodules are missing (`meson.build` checks `include/vulkan/include` first).

## 7. Contributing

- **The AI rules** are in [00-ai-rules.md](../00-ai-rules.md#dxvk): reproducer first, bisect regressions, short commit messages that say why, no AI trailer of any kind, and the owner writes every pull-request and issue description. `AGENTS.md` says the same.
- **The pull-request template** (`.github/PULL_REQUEST_TEMPLATE/pull_request_template.md`) asks for the intent and the games or applications affected, under a `## Description` heading.
- **Issue forms** (`.github/ISSUE_TEMPLATE/`): blank issues are disabled (`config.yml`). `bug_report.yml` requires the tick box "I have not copy-pasted an LLM-generated response into the description." and asks for GPU, driver, Wine version, DXVK version, an apitrace link and a full Proton or Wine log. `other.yml` is for questions and feature requests and has the same tick box.
- **CI** (`.github/workflows/`): `artifacts.yml` builds the Windows package with MinGW GCC plus llvm-mingw (x64, x32 and ARM64X) in an Arch container, and the native package in Steam Runtime sniper; `test-build-windows.yml` builds with MSVC x86 and x64. Both run on every push and pull request. Neither runs tests: a green CI means it compiles.
- **Commit shape**: one component prefix, a short imperative subject (`[dxvk] Defer queue thread initialization`, `736e80bedeb4`). Game-specific workarounds go into `src/util/config/config.cpp` as a `[util]` commit with a comment naming the game, for example `[util] Enable cached dynamic resources for Skyrim SE` (`878473ba`).

## 8. Licence and third-party code

- DXVK is under the zlib/libpng licence (`LICENSE`). It permits changed versions as long as they are "plainly marked as such" and the notice stays. A patched DXVK shipped in this repository's builds must say it is changed.
- Third-party code in the tree: `src/util/sha1/sha1.c` (public domain, from OpenBSD), `include/openvr/openvr.hpp` (BSD, Valve), the Khronos headers, the MinGW DirectX headers and libdisplay-info as submodules, and dxbc-spirv (MIT, `subprojects/dxbc-spirv/LICENSE`). Each keeps its own licence file.

## Invariants

- **I1.** Every `Rc<T>` assignment counts. Code that uses `unsafeInsert()`/`unsafeExtract()` must balance the count by hand (`src/util/rc/util_rc_ptr.h`). Broken: a leak (resource memory never freed) or a use-after-free on another thread.
- **I2.** A COM object is deleted only when its private count reaches zero (`ComObject::ReleasePrivate()`). Internal holders use private references (`Com<T, false>`), so the application's `Release()` to zero does not destroy an object DXVK still uses. Broken: a public reference held internally makes `Release()` return a count games do not expect; a raw pointer held internally crashes when the game releases.
- **I3.** Code shared between the Windows and native builds uses `dxvk::thread`, `dxvk::mutex` and `dxvk::condition_variable` (`src/util/thread.h`), not `std::` threads and locks. The one exception at the pin is `DxvkDescriptorCopyWorker`, which holds a `std::thread` (`src/dxvk/dxvk_descriptor_worker.h`).
- **I4.** Destructors that wait on worker threads check `this_thread::isInModuleDetachment()` first. Broken: a hang at process exit.
- **I5.** On Windows, DXVK writes nothing to stdout or stderr except through Wine's `__wine_dbg_output` (`src/util/log/log.cpp`). Broken: crashes in GUI games on Windows.
- **I6.** Architecture tests check ARM64EC before x86-64 (`src/util/util_bit.h`). Broken: an ARM64EC build includes `x86intrin.h` and fails, or picks x86 code paths.

## Pitfalls

- **P1.** Putting `DXVK_HOTPATCHABLE` on vtable-dispatched methods built with MinGW GCC shifts vtable entries and crashes on x86; use `DXVK_HOTPATCHABLE_ARM64EC` there `[log]` `c6f453f7`.
- **P2.** Testing `__x86_64__` or `_M_X64` alone to mean "x86-64" is wrong under ARM64EC, which defines them too `[log]` `0776d764`, `7abe35f7`.
- **P3.** Adding a GLSL shader to `src/dxvk/` for a new built-in operation goes against the 2026 direction: internal shaders are now built with the dxbc-spirv IR (`src/dxvk/dxvk_shader_builtin.cpp`) `[log]` `756c3246`.
- **P4.** Expecting CI to catch a behaviour change: CI only builds.
- **P5.** Trusting `README.md` for the native WSI list; read `src/wsi/` (section 3).
- **P6.** Running `ninja install` in a build directory installs the subprojects' files too; `package-release.sh` uses `meson install --skip-subprojects` `[log]` `2c5c5f1d` (`package-native.sh` still runs `ninja install` at the pin).

## How to change it

- **Add an app profile:** add an entry to `g_profiles` in `src/util/config/config.cpp` with a comment naming the game and why, commit as `[util] ...` (exemplar `878473ba`). Check with `DXVK_LOG_LEVEL=info`: the log prints `Found built-in config:` and the options.
- **Add a utility:** put it in `src/util/`, add any `.cpp` to `src/util/meson.build`, give it a `\brief` comment, and make it build on all three targets (exemplar `6bbca919`, which moved the D3D9 device lock into `sync_scoped.h`).
- **Change a cross file or packaging:** mirror the change in CI (`artifacts.yml`) in the same pull request (exemplars `7dd5edc1`, `1015c599`, `0f5c295c`).

## How to check

```bash
# ARM64X build as CI does it (needs llvm-mingw on PATH, glslang, meson):
./package-release.sh master /tmp/out --no-package --build-arm64x
ls /tmp/out/dxvk-master/{x64,x32,arm64x}
# A single architecture, keeping the build directory:
meson setup --cross-file build-arm64x.txt --buildtype release build.arm64x && meson compile -C build.arm64x
# Which DLL Vulkan came from, and the version, at run time:
DXVK_LOG_LEVEL=info wine game.exe 2>&1 | grep -E 'info:  (DXVK|Vulkan)'
```

## In flux at the pin

- ARM64EC support moved fast in the autumn of 2026: the cross file and CI job (`7dd5edc1`, `0f5c295c`, Sep), hot-patch marks (`8c4fd272`, 20 Aug; `1f1dfc65`, `c6f453f7`, Nov), architecture detection and NEON helpers from an outside contributor with unprefixed subjects (`7abe35f7`, `3d584633`, 20 Nov). Expect more.
- The x64 package directory was renamed and renamed back (`9e57fa0b`, 21 Nov): scripts that copy from `x86/` or `x64/` should check.
- The WSI split into `src/wsi/xcb/` and `src/wsi/wayland/` and the removal of xlib (`aabbf004`, 18 Nov).

## Terms

- **ARM64EC**: Windows' ABI for ARM64 code that runs inside an x86-64 process and can call emulated x86-64 code.
- **ARM64X**: a PE file holding both ARM64 and ARM64EC code.
- **Private reference**: a COM reference counted in `m_refPrivate`, invisible to the application.
- **CS command**: a lambda recorded by a front end and run on the CS thread ([02](02-device-context-and-cs-thread.md)).
- **App profile**: a built-in set of options matched by executable name in `config.cpp`.

## Not covered

- The front ends' own build details beyond the DLL list (`src/d3d9/meson.build` and the others were read only for targets).
- `src/wsi/` internals and `include/native/` contents ([08](08-presentation-and-frame-pacing.md) covers presentation).
- The options in `dxvk.conf` and the full list of app profiles ([10](10-config-debugging-testing.md)).
- dxbc-spirv's own build and tests ([05](05-dxbc-spirv-compiler.md)).
- Whether GameNative's DXVK builds use `build-arm64x.txt` unchanged: not read; check GameNative's build scripts.
- The project wiki pages the issue form links to were not read.

<!-- anchors-ignore: libdxvk_d3d11 version.h buildenv.h x32/ x64/ x86/ arm64x/ x32/*.dll x64/*.dll drive_c/windows/system32 drive_c/windows/syswow64 | generated at build time, or directories of the release package and of a Wine prefix -->
<!-- anchors-ignore: m_name s_name g_name x86intrin.h | naming patterns, and a compiler header -->
