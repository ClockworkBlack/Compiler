# Report 15: sources

Every outside source was read on 14 December 2026 in a clone at the commit named. Nothing here was measured on the phone; the [F7] figures in the report come from the chain lines it names.

## GameNative (`utkarshdalal/GameNative`)

At `c1dc119eeb41a19a6a1616431e0855e0124d9482` (30 Nov 2026, the F7 patches' base, 31 commits after v1.4.1; the chain's D17.8 read the same removals at v1.4.1 and at the 1.4.2 prerelease). Also checked that patch 0007 applies at `5e5103b` (v1.4.2, 7 Dec) and master `4129f19` (14 Dec).

| File | What was read |
|---|---|
| `app/src/main/java/app/gamenative/ui/screen/xserver/XServerScreen.kt`, lines 4727–4749 | After merging the container's variables: removes `DXVK_FRAME_RATE` and `VKD3D_FRAME_RATE`; when the display is not X11 (Gamescope) removes `MESA_VK_WSI_PRESENT_MODE` and `WRAPPER_MAX_IMAGE_COUNT`; sets `WINEESYNC=1` if unset; adds `nolrz` to `TU_DEBUG` when the driver's version name contains "gen8" |
| the same file, about lines 6855 and 7087 | A container whose wrapper name contains "dxvk" gets DXVK's variables, else one containing "vkd3d" gets VKD3D's; `MESA_VK_WSI_PRESENT_MODE` is the container's Present Modes; Max Device Memory above 0 sets `WRAPPER_VMEM_MAX_SIZE` |
| `app/src/main/java/com/winlator/core/DXVKHelper.java`, lines 68–69 | `DXVK_CONFIG` is a quote, the settings, a quote; `DXVK_CONFIG_FILE` names a `dxvk.conf` in the container |
| `app/src/main/java/com/winlator/fexcore/FEXCoreManager.java`, lines 30, 73, 108–151 | `takeAppConfigOptions` moves the FEX settings out of the environment; the strict per-program files and their seven names; the code-cache variable's gate |
| `app/src/main/java/com/winlator/fexcore/FEXCorePresetManager.java`, lines 22–62 | The presets Stability, Compatibility, Intermediate, Performance and their values |
| `app/src/main/java/app/gamenative/powercontrol/TaskAffinity.kt`, lines 6–21 | `sched_setaffinity` for the app's own tasks and the processes it started, without privilege, through `libgnaffinity.so` |
| `app/src/main/java/app/gamenative/utils/CustomGameImporter.kt`, lines 14–60; `CustomGameScanner.kt`, line 79 | The custom-game import: copy, verify, delete the source; where it lands |
| `app/src/main/java/com/winlator/xenvironment/components/BionicProgramLauncherComponent.java`, lines 109–115 | `fastExternalLoadingActive` |

## FEX (`FEX-Emu/FEX`)

At `5c82a4d3cc` (13 Dec 2026). The pool's newest release is FEX-2612.1 (11 Dec).

| File | What was read |
|---|---|
| `FEXCore/Source/Interface/Config/Config.json.in`, lines 21, 594, 607, 633, 659 | `EnableCodeCachingWIP` default false; `SMCChecks` none, mtrack, full, default mtrack; `TSOEnabled` default true and its warning; `HalfBarrierTSOEnabled` "when TSO emulation is enabled" and "can be dangerous"; `VolatileMetadata` default true |
| `Source/Windows/Common/CRT/IO.cpp`, line 454 | Files are opened with `OBJ_CASE_INSENSITIVE` |
| `Source/Common/Config.cpp`, lines 614–702 | The folder order: `FEX_APP_CONFIG_LOCATION`, else the Wine home's `.fex-emu` if it exists, else the XDG folder; the layer order of defaults, `Config.json`, `AppConfig`, the environment |

## DXVK (`doitsujin/dxvk`)

At `882df4655e` (14 Dec 2026).

| File | What was read |
|---|---|
| `src/dxgi/dxgi_adapter.cpp`, lines 294–313 | `QueryVideoMemoryInfo`: the budget is the sum of the driver's heap budgets |
| the same file, lines 488–494 | `dxgi.maxDeviceMemory` and `dxgi.maxSharedMemory` clamp the adapter description |
| `src/util/config/config.cpp`, lines 1500–1520, 1749–1758 | A `DXVK_CONFIG` line with no `=` is skipped |

## VKD3D-Proton (`HansKristian-Work/vkd3d-proton`)

At `91320c71a0` (7 Dec 2026).

| File | What was read |
|---|---|
| `libs/vkd3d/swapchain.c`, lines 2107–2123 | `VKD3D_SWAPCHAIN_PRESENT_MODE`; added by commit `bdd1449a` (25 Mar 2026): in tags v3.1 and v3.2, not v3.0 |
| the same file, line 3823 | `VKD3D_FRAME_RATE` |
| `README.md`, lines 211, 245; `libs/vkd3d/resource.c` | `no_upload_hvv` and what it changes |

## GameNative's Wine (`GameNative/proton-wine`)

At `a23e5548d1` (the F7 builds' base).

| File | What was read |
|---|---|
| `server/inproc_sync.c`, lines 39–60 | ntsync is tried first; when it opens, `do_fsync_cached = 0`; the three lines the server prints |
| `android/patches/common/server_fsync_c.patch`, line 20 | `fsync_check_support` compiles only with `__linux__` and without `__ANDROID__` |
| `build-scripts/build-step-arm64ec.sh` | The build applies that patch |

## Android 16 (AOSP tag `android-16.0.0_r1`, from `android.googlesource.com`)

| File | What was read |
|---|---|
| `frameworks/base/services/core/java/com/android/server/power/hint/HintManagerService.java`, lines 1290–1331 | `checkTidValid`: all thread IDs must belong to the caller's UID, "tids can belong to different application processes" |
| `bionic/libc/SYSCALLS.TXT`, `SECCOMP_ALLOWLIST_APP.TXT`, `SECCOMP_ALLOWLIST_COMMON.TXT` | No `futex_waitv`; `sched_setaffinity` is listed |
| `source.android.com`, "FUSE passthrough" | Passthrough for reads and writes from Android 12 |

## Tools used for the checks

| Tool | Use |
|---|---|
| LLVM MinGW 20250920 (`bylaws/llvm-mingw`, the F7 Wine workflow's toolchain) | Compiled the patched `dlls/kernelbase/f7diag.c` for arm64ec, aarch64 and i686 with Wine's warning flags: no warning |
| `llvm-readobj --coff-load-config` on Ninja 1.12.1's `ninja.exe` (a public MSVC-built program, not kept) | `VolatileMetadataPointer` 0x14007D02C; the table gives 200 bytes of accesses and 72 of ranges, the 50 and 9 that `f7 classify` prints |
| Kotlin compiler 2.1.0 with JUnit 4.13.2 | Compiled patch 0075's `TurnipLrzChoice` and ran its eight tests, and patch 0076's `F7Math` and its eleven tests: all pass |
| Gradle 8.12.1 with GameNative's own build files, Android SDK platform 36 | `:app:compileModernDebugKotlin` and `:app:compileModernDebugJavaWithJavac` on `c1dc119` with patches 0001–0076: both succeed. The unit-test task could not fetch Robolectric's runtime here (Maven Central answered 429), so the two test classes ran with the plain compiler above and in the workflow |

## The second task (14 Dec, evening)

| Source | What was read |
|---|---|
| GameNative/proton-wine, tag `proton-11.0-3-20261213` (`56dbfe52`, 13 Dec 2026), `android/patches/common/server_fsync_c.patch` | The fsync support check is still wrapped in `#if defined(__linux__) && !defined(__ANDROID__)`; the tree has no esync files |
| GameNative at `c1dc119`, `FEXCorePresetManager` | `FEX_X87REDUCEDPRECISION`: 0 for Stability and Compatibility, 1 for Intermediate and Performance |
| This repository, branch `claude/eloquent-carson-bjb6d9` at `0e7dbe5` (14 Dec 2026) | The fork as the owner runs it: `kit/gamenative/patches/0001`–`0074`, `kit/wine/patches/0001`–`0024`; its `F7Session`, `F7Tests`, `F7Diag` and `F7Trace`, which patches 0075 and 0076 build on |
| AOSP `android-16.0.0_r1`, `PerformanceHintManager` and `HintManagerService` (as in section 6) | `createHintSession(int[] tids, long)`, `Session.setThreads` (API 34), `reportActualWorkDuration`; the service checks only that each thread belongs to the caller's uid |

