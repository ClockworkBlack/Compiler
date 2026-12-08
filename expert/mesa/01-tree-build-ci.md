# Mesa's tree, its build, its CI and its releases, seen from Turnip

> **Project:** Mesa · **Pin:** `d6cc2dc2e495` (3 Dec 2026) · **AI rules:** [short form](../00-ai-rules.md#mesa)
> **Read this when:** you are about to configure or build Mesa for Turnip; a name you grep for is not in the tree; you need to know which CI jobs a change will trigger and which expectation files it must update; you want a fix to reach a stable release.
> **Read first:** nothing. [05](05-turnip-architecture.md) for the driver itself, [11](11-debugging-and-testing.md#12-tests) for running the test suites, [15](15-turnip-on-android.md#3-building-for-android-with-the-ndk) for the Android cross build.
> **Covers:** `meson.build`, `meson.options`, `src/freedreno/` (every `meson.build`), `src/compiler/nir/meson.build`, `src/vulkan/` (`meson.build`, `src/vulkan/util/meson.build`, `src/vulkan/runtime/meson.build`), `.gitlab-ci.yml`, `.gitlab-ci/` (`test-source-dep.yml`, `farm-rules.yml`, `.gitlab-ci/build/gitlab-ci.yml`, `.gitlab-ci/meson/build.sh`, `deqp-runner.sh`), `src/freedreno/ci/`, `bin/pick/`, `docs/` (`meson.rst`, `docs/ci/index.rst`, `releasing.rst`, `release-calendar.csv`, `submittingpatches.rst`).

## 1. The model in one screen

```
meson.options ──► meson.build (top) ──► src/meson.build ──► src/freedreno/meson.build
   options          decides drivers,       subdirs              registers → common → isa → ir2 → ir3 → fdl
                    platforms, defines                          → (drm, computerator, ds, tools) → vulkan
                                                                  └─► libvulkan_freedreno.so + freedreno_icd.<arch>.json
```

- **One build system:** Meson (at least 1.7.0) with Python at least 3.10, the modules `mako` (0.8 or newer) and `yaml` (`meson.build`, `python_required_modules`), and `packaging` for the version check (it falls back to `distutils`). Turnip also needs `glslangValidator`, flex and bison, and libdrm for the `msm` kernel back end. It does **not** need LLVM or the CL compiler.
- **Defaults** (`meson.build`, `project()`): `buildtype=debugoptimized`, `b_ndebug=if-release`, C11, C++17. So an unconfigured build has assertions **on** and `MESA_DEBUG=0`.
- **Much of the code a Turnip change touches is generated at build time** from XML, Python and the Vulkan registry: entry points, register packers, NIR opcodes and builders, the ISA encoder and decoder, drirc tables, tracepoints. A grep of the source tree finds the calls to these names but not their definitions (section 6).
- **CI** is GitLab CI on gitlab.freedesktop.org. `.gitlab-ci.yml` includes every `src/**/ci/gitlab-ci.yml`. Merging happens only through the Marge bot, which runs the full merge pipeline. The Turnip jobs that block a merge run on Adreno 618, 660 and 750 boards; an A702 job runs nightly. **No A8xx board is in CI** (section 7).
- **Expectation files** in `src/freedreno/ci/` say which tests fail, flake or are skipped. A patch that fixes a test must delete its line from `*-fails.txt` in the same commit, or CI fails with an unexpected pass.
- **Releases:** a feature release every three months (branched in January, April, July, October), bug-fix releases every two weeks on the newest branch only. A fix reaches a stable branch through a `Fixes:` or `Backport-to:` trailer, which `bin/pick-ui.sh` reads (section 9).

## 2. Map

| Path | What lives there | Start reading at |
|---|---|---|
| `meson.build`, `meson.options` | Every build option, driver and platform selection, global defines | `_vulkan_drivers`, `freedreno_kmds`, `with_mesa_debug`, `with_mesa_ndebug` |
| `src/freedreno/` | Everything Adreno: Turnip, ir3, register XML, layout, tools, CI | `src/freedreno/meson.build` (section 3) |
| `src/compiler/` | NIR (`src/compiler/nir/`), SPIR-V to NIR (`src/compiler/spirv/`), the ISA description generator (`src/compiler/isaspec/`), GLSL, CL | `src/compiler/nir/meson.build` |
| `src/vulkan/` | Shared Vulkan runtime (`src/vulkan/runtime/`), generators and helpers (`src/vulkan/util/`), window systems (`src/vulkan/wsi/`), the registry `src/vulkan/registry/vk.xml`, layers | `src/vulkan/runtime/meson.build` |
| `src/util/` | Containers, allocators, the disk cache, logging, options, formats, `drirc_gen.py`, perf tracing (`src/util/perf/`) | `src/util/meson.build` |
| `include/` | Khronos headers (`include/vulkan/`, `VK_HEADER_VERSION` 368 at the pin), kernel uAPI copies (`include/drm-uapi/msm_drm.h`), `include/android_stub/` | `include/drm-uapi/README` |
| `src/freedreno/vulkan/msm_kgsl.h` | The KGSL kernel interface Turnip uses on Android. It is not under `include/` | `tu_knl_kgsl.cc` |
| `src/android_stub/` | Stub Android libraries for NDK builds (`-Dandroid-stub=true`) | [15](15-turnip-on-android.md#3-building-for-android-with-the-ndk) |
| `src/drm-shim/`, `src/freedreno/drm-shim/` | A fake DRM device so the driver runs without a GPU | [11](11-debugging-and-testing.md#12-tests) |
| `src/tool/` | `pps` (the Perfetto producer), `gamma`, `dlclose-skip` | |
| `subprojects/` | Meson wraps used as fallbacks: `libdrm.wrap`, `perfetto-sdk.wrap`, `expat.wrap`, `zlib.wrap`, `lua.wrap`, `libxml2.wrap`, many Rust crates | |
| `android/` | `Android.mk` and `mesa3d_cross.mk`: an AOSP build that wraps Meson (`BOARD_MESA3D_USES_MESON_BUILD`). Not the NDK route | |
| `bin/` | Maintainer scripts: `pick-ui.sh` and `bin/pick/`, `gen_release_notes.py`, `post_version.py`, `gen_calendar_entries.py`, `khronos-update.py`, `symbols-check.py`, `drm-shim.py`, `bin/ci/` (CI helpers) | section 9 |
| `.gitlab-ci.yml`, `.gitlab-ci/`, `src/freedreno/ci/` | CI pipelines, rules, build jobs, runners, expectations | section 7 |
| `.ci-farms/`, `.ci-farms-disabled/` | One empty file per test farm; moving it to `.ci-farms-disabled/` turns that farm's jobs off | `.gitlab-ci/farm-rules.yml` |
| `docs/` | reStructuredText docs; `docs/relnotes/`, `docs/release-calendar.csv`, `docs/ci/` | |

Other top-level `src/` directories (`amd`, `intel`, `nouveau`, `panfrost`, `asahi`, `broadcom`, `etnaviv`, `imagination`, `gallium`, `mesa`, `glx`, `egl`, `gbm`, `kosmickrisp`, `gfxstream`, `virtio`, `microsoft`, `poly`, …) belong to other drivers and APIs. A Turnip build does not compile them. Five of them (`asahi`, `nouveau`, `panfrost`, `imagination`, `poly`), plus Intel's Jay compiler and the Asahi, Nouveau and Panfrost Gallium drivers, are closed to AI-written changes ([00](../00-ai-rules.md#mesa)).

## 3. `src/freedreno/`, directory by directory

`src/freedreno/meson.build` enters the sub-directories in this order: `registers`, `common`, `isa`, `ir2`, `ir3`, `fdl`, then `drm` (only when `system_has_kms_drm`), `perfcntrs`, `computerator` (only when `system_has_kms_drm`), `ds` (only with Perfetto), the libxml2 tools `rnn`, `decode`, `qrisc` (only with `-Dtools=freedreno`), `drm-shim` (only with `-Dtools=drm-shim`), and last `vulkan` (only when `with_freedreno_vk`). The order matters because later directories use the generated headers of earlier ones.

| Directory | What it is | Used by Turnip? |
|---|---|---|
| `src/freedreno/registers/` | `gen_header.py`, the schema `rules-fd.xsd`, `adreno.xml`, and `src/freedreno/registers/adreno/` with one XML file per generation. **A7xx and A8xx registers are in `a6xx.xml`**; only their enums, descriptors and performance counters have their own files (`a7xx_enums.xml`, `a7xx_perfcntrs.xml`, `a8xx_enums.xml`, `a8xx_descriptors.xml`, `a8xx_perfcntrs.xml`). Packet definitions are in `adreno_pm4.xml` | Yes: every register write |
| `src/freedreno/common/` | The device table (`freedreno_devices.py`, `freedreno_dev_info.py`), the per-generation wrapper headers (`fd6_hw.h`, `fd6_pack.h`, `fd_hw_common.h`), `freedreno_common.h` (`FD_GENX`), UBWC, LRZ, guardband and rd-dump helpers | Yes |
| `src/freedreno/isa/` | The ir3 instruction set as isaspec XML (`ir3.xml`, `ir3-cat0.xml` … `ir3-cat7.xml`), `encode.c`, `ir3-disasm.c` | Yes, through ir3 |
| `src/freedreno/ir3/` | The shader compiler: NIR to ir3, scheduling, register allocation, assembly ([09](09-ir3-compiler.md)) | Yes |
| `src/freedreno/ir2/` | The A2xx disassembler (`disasm-a2xx.c`) | No |
| `src/freedreno/fdl/` | Image layout (`fd6_layout.c`), format tables (`fd6_format_table.c`), views (`fd6_view.cc`), tiled copies, LRZ layout | Yes ([08](08-turnip-images-formats-blits.md)) |
| `src/freedreno/drm/` | `libfreedreno_drm`, the buffer and submit layer of the **Gallium** driver | No. Turnip has its own kernel back ends (`src/freedreno/vulkan/tu_knl.cc` and the files it dispatches to) |
| `src/freedreno/perfcntrs/` | Counter tables per generation (`fd8_perfcntr.c` for A8xx) and the `fdperf` tool | Yes (`libfreedreno_perfcntrs`) |
| `src/freedreno/ds/` | Perfetto data source for the `pps` producer (`fd_pps_a8xx.cc`) | Only with `-Dperfetto=true` |
| `src/freedreno/decode/`, `src/freedreno/rnn/` | `cffdump`, `crashdec`, `replay`, `rddecompiler` and the register-database reader | Tools only ([11](11-debugging-and-testing.md#9-command-stream-capture-rd-files-and-the-decode-tools)) |
| `src/freedreno/qrisc/` | Assembler, disassembler and emulator for the command-processor microcode (renamed from afuc, `6e3d8057357`) | Tools only |
| `src/freedreno/computerator/` | Runs hand-written ir3 assembly as a compute job | Tools only |
| `src/freedreno/drm-shim/` | `freedreno_noop.c`, the no-GPU shim | Tools only |
| `src/freedreno/tests/` | `check_xml_includes.py` and reference decodes | Build and `meson test` |
| `src/freedreno/ci/` | CI jobs and expectations for freedreno (GL) and Turnip | CI only |
| `src/freedreno/vulkan/` | Turnip | The driver ([05](05-turnip-architecture.md#2-map)) |

What Turnip links (`src/freedreno/vulkan/meson.build`, `libvulkan_freedreno`): `libfreedreno_ir3`, `libfreedreno_layout`, `libfreedreno_perfcntrs`, plus `idep_libfreedreno_common`, `idep_nir`, `idep_vulkan_util`, `idep_vulkan_runtime`, `idep_vulkan_wsi`, `idep_mesautil`. The library is built with `gnu_symbol_visibility : 'hidden'` and a version script that exports only `vk_icdGetInstanceProcAddr`, `vk_icdNegotiateLoaderICDInterfaceVersion` and `vk_icdGetPhysicalDeviceProcAddr` on Linux, and only `HMI` on Android (`src/vulkan/vulkan-icd-symbols.txt`, `src/vulkan/vulkan-icd-android-symbols.txt`). The `tu symbols check` test fails the build's test run if anything else leaks.

**Which kernel back ends are compiled** (same file): `msm` adds `tu_knl_drm_msm.cc`, `tu_knl_drm.cc`, `-DTU_HAS_MSM` and libdrm; `kgsl` adds `tu_knl_kgsl.cc` and `-DTU_HAS_KGSL`; `virtio` adds `tu_knl_drm_virtio.cc` and `libvdrm`. `tu_wsi.cc` is compiled only for X11, Wayland, or KMS without Android.

**Why some files are C++.** Every Turnip source is `.cc`, and so are two files in `src/freedreno/fdl/` (`fd6_view.cc`, `fd6_tiled_memcpy.cc`); `src/freedreno/common/` has only C and headers. The reason visible in the code is templates over the GPU generation: functions are written once as `template <chip CHIP>` and instantiated for A6xx, A7xx and A8xx through `TU_GENX()` / `FD_GENX()` (`src/freedreno/common/freedreno_common.h`). The C++ is restricted: `-fno-exceptions` and `-fno-rtti`, and a long list of warnings is turned off so that C idioms compile (`tu_cpp_args`). [02](02-contributing-and-style.md) has the style.

## 4. The top-level build: defaults and what a build type turns on

`meson.build` sets, before anything else:

| Setting | Value at the pin | Effect |
|---|---|---|
| `meson_version` | `>= 1.7.0` | |
| `buildtype` default | `debugoptimized` | `-O2 -g` |
| `b_ndebug` default | `if-release` | `NDEBUG` only with `buildtype=release` (or `b_ndebug=true`): `with_mesa_ndebug` |
| `MESA_DEBUG` define | 1 only for `buildtype=debug` (`with_mesa_debug`) | "debugoptimized is not included on this one" (comment above `-DMESA_DEBUG`) |
| `b_lto=true` | **refused** unless `-Dallow-broken-lto=true` (`cb571550cc6`, Feb 2026) | LTO builds caused bugs nobody could debug |
| `layout` | must be `mirror` | |

**`docs/meson.rst` disagrees with the source.** It says `b_ndebug` defaults to `false` and that `buildtype=release` does not turn off assertions. The `project()` call sets `b_ndebug=if-release`, so a release build **does** drop assertions. The source wins.

What each of the two switches controls, as read in the code:

| Under `!NDEBUG` (debug and debugoptimized) | Under `MESA_DEBUG=1` (debug only) |
|---|---|
| `assert()` everywhere, including `__assert_eq` in `tu_cs_emit_regs` packing, which checks that registers are written in order (`src/freedreno/vulkan/tu_cs.h`; that copy still prints the mismatch to stderr under `NDEBUG`, only the abort is compiled out) | `mesa_logd()` and `debug_printf()` print; without it they compile to nothing (`src/util/log.h`, `src/util/u_debug.h`) |
| `nir_validate_shader()` after every NIR pass that reports progress, inside `NIR_PASS` (`src/compiler/nir/nir.h`); `NIR_DEBUG=novalidate` turns it off at run time | The default log level is `MESA_LOG_DEBUG` instead of `MESA_LOG_INFO` |
| The `NIR_DEBUG` variable at all: `nir_process_debug_variable()` and every `NIR_DEBUG(flag)` are compiled out under `NDEBUG` | `IR3_SHADER_DEBUG=schedmsgs` and `ramsgs` exist (`src/freedreno/ir3/ir3_compiler.c`) |
| `NIR_SKIP`, `NIR_PASS_ASSERT_NO_PROGRESS` | Extra bookkeeping fields in `struct ir3_instruction` (`srcs_max`, `dsts_max`) |
| `ir3_validate()`, `ir3_ra_validate()` and the copy-lowering validator actually run (`ir3_validate.c`, `ir3_ra_validate.c`) | `vk_log` messages are formatted even with no debug callback (`src/vulkan/runtime/vk_log.c`) |
| `mesa_log_if_debug()` prints unless `MESA_DEBUG=silent`; under `NDEBUG` it prints only if `MESA_DEBUG` is set (`src/util/log.c`) | `GALLIUM_LOG_FILE` is honoured (`src/util/os_misc.c`) |

**What a debug build costs.** `buildtype=debug` is `-O0`, and NIR validation runs after every successful pass in both debug and debugoptimized, so shader compilation is the part that slows down most `[inferred]` (no measurement in the tree). A `release` build is the only one without assertions and validation. CI's performance jobs pin the release artifact (`S3_ARTIFACT_NAME: mesa-${ARCH}-default-release` in `.gitlab-ci/test-source-dep.yml`, `.piglit-performance-base`); the YAML comment says only "Ensure that we are using the release build artifact", so that this is for the missing assertions is `[inferred]`.

**What CI builds.** The hardware jobs test the `debian-arm64` build, whose `.meson-arm` base sets `BUILDTYPE: "debugoptimized"`: conformance runs with assertions and NIR validation on. Every CI build adds `-D werror=true` and `-Wl,--fatal-warnings` (`.gitlab-ci/meson/build.sh`), and Turnip and the other Vulkan drivers add the Soong warning set `soong_compat_cpp_args` (`190ce8280f4`). A warning that a local build prints is a CI build failure.

## 5. The options that change a Turnip build

All from `meson.options`; the "what it switches" column is from `meson.build` or the driver's `meson.build`.

| Option | Default | What it switches for Turnip |
|---|---|---|
| `vulkan-drivers` | `['auto']` | `auto` on aarch64 with KMS means `['swrast', 'intel', 'panfrost', 'freedreno', 'asahi']`, which pulls in LLVM (lavapipe) and the CL compiler (intel, panfrost, asahi). Pass `freedreno` alone |
| `gallium-drivers` | `['auto']` | Empty (`-Dgallium-drivers=`) means `with_gallium` is false, so `with_dri` is false and GL, GLES and GLX switch off by themselves |
| `freedreno-kmds` | `['msm']` | `msm`, `kgsl`, `virtio`, `wsl` (WSL is for the replay tool only). When the list does not contain `msm`, Turnip is the only Vulkan driver and no Gallium DRM driver is built, `system_has_kms_drm` is cleared so libdrm is not linked. A list other than plain `msm` that fails one of those conditions (`msm,kgsl`, for example) gets a warning that Turnip will need libdrm at run time |
| `platforms` | `['auto']` | `auto` on a KMS system means `x11` and `wayland`. `android` cannot be combined with any other platform |
| `buildtype`, `b_ndebug` | `debugoptimized`, `if-release` | Section 4 |
| `b_sanitize` | (Meson's) | `address` defines `-DBUILT_WITH_ASAN=1` (skips `dlclose` so leak reports decode); `thread` defines `THREAD_SANITIZER=1` and loads `build-support/tsan-blacklist.txt` |
| `tools` | `[]` | `freedreno` builds the decode tools, `ir3-disasm`, computerator, qrisc; `drm-shim` builds the no-GPU shim |
| `build-tests` | `false` | Unit tests and the symbol check ([11](11-debugging-and-testing.md#12-tests)); it also makes `nir_opt_algebraic.py` emit `nir_opt_algebraic_pattern_test.cpp` |
| `perfetto` | `false` | `-DHAVE_PERFETTO`; compiles `tu_perfetto.cc`; `allow-fallback-for` (default `['perfetto']`) lets Meson fetch `perfetto-sdk.wrap` |
| `datasources` | `['auto']` | Which `pps` data sources; `src/freedreno/ds/` builds only with Perfetto and KMS |
| `android-libperfetto` | (feature, auto) | `-DANDROID_LIBPERFETTO` |
| `shader-cache` | (feature, auto) | `-DENABLE_SHADER_CACHE`; refused on Windows; needs zlib or zstd ("Shader Cache requires compression") |
| `shader-cache-default` | `true` | `false` defines `SHADER_CACHE_DISABLE_BY_DEFAULT` |
| `shader-cache-max-size` | `''` | Becomes the default of `MESA_SHADER_CACHE_MAX_SIZE` ("1GB" when unset, per the option text) |
| `zstd` / `zlib` | auto / enabled | `HAVE_ZSTD`, `HAVE_COMPRESSION` |
| `xmlconfig` | `auto` | Reading drirc files at run time. **Refused on Android and Windows**; then the defaults are compiled in |
| `expat` | `auto` | Needed by `xmlconfig` |
| `tu-build-id` | `''` | `TU_BUILD_ID_OVERRIDE`, the shader-cache key, so an x86 drm-shim build can share a cache with an arm64 one (`5943d01e862`) |
| `vulkan-beta` | `false` | Beta (provisional) extensions in the generated entry points |
| `vulkan-layers` | `[]` | `device-select`, `overlay`, `screenshot`, … |
| `vulkan-manifest-per-architecture` | `true` | one JSON manifest per architecture instead of one shared manifest |
| `vulkan-icd-dir` | `''` | `$datadir/vulkan/icd.d` |
| `platform-sdk-version`, `android-stub`, `android-strict`, `android-libbacktrace` | 35, false, true, auto | Android only: [15](15-turnip-on-android.md#3-building-for-android-with-the-ndk) |
| `allow-kcmp` | auto | Disabled automatically on Android |
| `valgrind` | auto | `HAVE_VALGRIND`; Turnip links `dep_valgrind` |
| `split-debug` | disabled | `-gsplit-dwarf` and `--gdb-index` |
| `llvm` | auto | Not used by Turnip. `freedreno` is not in `with_driver_using_cl`, so no CL compiler either |
| `allow-broken-lto` | `false` | Section 4 |

## 6. Code generated at build time

A name in this table appears in the tree only where it is **used**. Its definition is in the build directory. To read the real code, build once and open the file under `<build>/src/...`, or read the generator.

| Output (in the build directory) | Generator and input | What a reader sees in the source |
|---|---|---|
| tu_entrypoints.h and .cc | `src/vulkan/util/vk_entrypoints_gen.py` on `vk.xml`, with `--prefix tu`, `--tmpl-prefix tu --tmpl-param 'chip CHIP' --tmpl-variants <A6XX> <A7XX> <A8XX>`, `--device-prefix tu_rmv` | `tu_device_entrypoints`, and the per-generation tables `tu_device_entrypoints_a6xx`, `tu_device_entrypoints_a7xx`, `tu_device_entrypoints_a8xx` that `tu_CreateDevice` layers over the common one by `fd_dev_gen()` (`tu_device.cc`). A function written `tu_CmdDraw` with `TU_GENX(tu_CmdDraw)` becomes three table entries |
| `vk_common_entrypoints.*`, `vk_cmd_queue.*`, `vk_cmd_enqueue_entrypoints.*`, `vk_dispatch_trampolines.*`, `vk_physical_device_features.*`, `vk_physical_device_properties.*`, vk_physical_device_spirv_caps.c, vk_synchronization_helpers.c, `vk_format_info.*` | `src/vulkan/util/*_gen.py` and `src/vulkan/runtime/vk_format_info_gen.py`, all on `vk.xml` (`src/vulkan/runtime/meson.build`) | `vk_common_*` fallbacks, `struct vk_features`, `struct vk_properties`, the command-queue structs |
| `vk_dispatch_table.*`, `vk_enum_to_str.*`, vk_enum_defines.h, `vk_extensions.*`, `vk_struct_type_cast.h` | `src/vulkan/util/meson.build` | `vk_device_dispatch_table_from_entrypoints()`, `vk_Result_to_str()`, `struct vk_device_extension_table` |
| `freedreno_icd.<cpu>.json`, `freedreno_devenv_icd.<cpu>.json` | `vk_icd_gen.py`, API version 1.4 | The devenv manifest is added to `VK_DRIVER_FILES` inside `meson devenv` |
| a6xx.xml.h and one header per XML file | `src/freedreno/registers/gen_header.py ... c-defines` (with `--validate` against `rules-fd.xsd`) | REG_A6XX_ offsets and `A6XX_*` field macros, for example `A6XX_RB_DEPTH_CNTL_Z_TEST_ENABLE`. Search the XML for `name="RB_DEPTH_CNTL"` |
| `a6xx-pack.xml.h`, `adreno-pm4-pack.xml.h` | `gen_header.py ... c-pack-structs` | The builders used as `tu_cs_emit_regs(cs, A6XX_RB_DEPTH_CNTL(...))` |
| `a6xx_perfcntrs.json.h`, `a7xx_perfcntrs.json.h`, `a8xx_perfcntrs.json.h` | `gen_header.py ... perfcntrs --json` (`546d4daa6d4`, `d2c4653ee95`) | Counter tables for `src/freedreno/perfcntrs/` |
| `a6xx.py` etc. | `gen_header.py ... py-defines` | Read by `freedreno_devices.py` |
| `freedreno_devices.h` | `src/freedreno/common/freedreno_devices.py` (with `freedreno_dev_info.py`) | The device table and `struct fd_dev_info` values ([10](10-adreno-hardware-generations.md#4-the-device-table)) |
| `ir3-isa.c`, `ir3-isa.h`; `encode.h` | `src/compiler/isaspec/decode.py` and `encode.py` on `src/freedreno/isa/ir3.xml` | The disassembler and encoder ([09](09-ir3-compiler.md#5-the-instruction-set-and-isaspec)) |
| `ir3_parser.c`, `ir3_lexer.c` | bison and flex on `ir3_parser.y`, `ir3_lexer.l` | The ir3 assembler used by tests and computerator |
| `ir3_nir_trig.c`, `ir3_nir_imul.c`, `ir3_nir_branch_and_or_not.c`, `ir3_nir_triop_bitwise.c` | `nir_algebraic` scripts in `src/freedreno/ir3/` | ir3's own algebraic passes |
| nir_opcodes.h and .c, `nir_builder_opcodes.h`, `nir_constant_expressions.c`, nir_intrinsics.h and .c, `nir_intrinsics_indices.h`, `nir_opt_algebraic.c` | `src/compiler/nir/nir_opcodes.py`, `nir_intrinsics.py`, `nir_opt_algebraic.py` and their `nir_opcodes_h.py`-style drivers | `nir_op_*` and `nir_intrinsic_*` enums and the builder helpers: `nir_fadd()` has no definition in the tree. Add an opcode in `nir_opcodes.py`, an intrinsic in `nir_intrinsics.py` |
| `spirv_info.*`, `vtn_gather_types.c`, `vtn_generator_ids.h` | `src/compiler/spirv/*.py` on `spirv.core.grammar.json` | |
| `u_format_table.c`, `u_format_gen.h`, `u_format_pack.h` | `src/util/format/u_format_table.py` on `u_format.yaml` | `util_format_description()` data |
| `tu_drirc.c`, `tu_drirc.h` | `src/freedreno/vulkan/tu_drirc_gen.py` with `src/util/drirc_gen.py`, validating `00-turnip-defaults.conf` (`aa26be6ea94`) | Turnip's drirc options and per-game defaults. The defaults file moved next to the driver in `83ea9274328`, so editing it triggers only Turnip's CI jobs |
| `tu_tracepoints.cc`, `tu_tracepoints.h`, `tu_tracepoints_perfetto.h` | `src/freedreno/vulkan/tu_tracepoints.py` with `src/util/perf/u_trace.py` | `trace_start_render_pass()` and the other `trace_*` calls |
| `shader_stats.h` | `src/util/process_shader_stats.py` on `src/util/shader_stats.xml` (the `Adreno` block) | `vk_add_adreno_stats()`, the statistics `VK_KHR_pipeline_executable_properties` reports and compiler commits quote ([02](02-contributing-and-style.md)) |
| `float32_spv.h`, `float64_spv.h`, the BVH shaders | glslang on GLSL in the tree; `src/freedreno/vulkan/bvh/` | Soft-float and acceleration-structure shaders |

`check_xml_includes.py` runs **at `meson setup`** and as a test: only the wrapper headers listed in `check_xml_includes.awk` (`fd6_hw.h`, `fd6_pack.h`, `fd_hw_common.h`, `freedreno_pm4.h`, `tu_cs.h`, …) may include a `*.xml.h` file directly (`1208d84f3ce`, `cd299b433ee`). A new file that includes `a6xx.xml.h` stops the configure step with "XML include check found errors".

Two generator details that bite: generated headers need every input listed in `depend_files`, or hermetic builders (Soong, Bazel) fail with a missing `adreno_common.xml` (`1fe58385680`, `00261e5d003`); and `freedreno_devices.h` depends on the Python register definitions, so a new register used in the device table needs the XML first.

## 7. CI

### 7.1 How the files fit together

`.gitlab-ci.yml` declares the stages (`sanity`, `container`, `git-archive`, `build-for-tests`, `build-only`, `code-validation`, then one pair per vendor such as `freedreno` and `freedreno-nightly`, then `performance` and `deploy`) and includes `.gitlab-ci/image-tags.yml`, the farm files (`bare-metal`, `ci-tron`, `lava`), `.gitlab-ci/container/`, `.gitlab-ci/build/`, `.gitlab-ci/test/`, `farm-rules.yml`, `test-source-dep.yml`, `docs/gitlab-ci.yml` and every `src/**/ci/gitlab-ci.yml`. Turnip's jobs are in `src/freedreno/ci/gitlab-ci.yml`; their rules, farms and boards are in `src/freedreno/ci/gitlab-ci-inc.yml`.

The pipeline kinds (comment table in `.gitlab-ci.yml`):

| Pipeline | When | What it runs |
|---|---|---|
| Merge | Marge (`GITLAB_USER_LOGIN == "marge-bot"`) on a merge request | Every job whose path rules match, with `when: on_success`. Manual jobs are **never** created (`.core-manual-rules`). `DEQP_RUNNER_MAX_FAILS: 40` stops a run early |
| Pre-merge | Anyone else's MR pipeline | The same jobs, but each is **manual** (`.build-rules`: `changes: *all_paths` → `when: manual`) |
| Fork | Push to a fork | Everything, all manual |
| Post-merge | Marge's push to `main` | Only the website (`pages`) |
| Nightly (scheduled) | 04:00 UTC | Builds plus the jobs with `*-manual-rules` (the `-nightly` stages, `-full` variants), not the merge jobs again |
| Direct push | Release branches | As merge pipelines |

### 7.2 Which changes trigger Turnip jobs

From `.turnip-rules` (`src/freedreno/ci/gitlab-ci-inc.yml`) and the lists it references in `.gitlab-ci/test-source-dep.yml`:

| Path list | Contains |
|---|---|
| `&core_file_list` (`.core-rules`) | `.gitlab-ci.yml`, `.gitlab-ci/**/*`, `include/**/*`, `meson.build`, `meson.options`, `build-support/`, `subprojects/`, the files directly in `src/`, `src/android_stub/`, `src/c11/`, **`src/compiler/`**, `src/drm-shim/`, `src/gtest/`, the headers in `src/mesa/`, `src/tool/`, **`src/util/`**, and `src/x11/` (each with everything below it) |
| `&vulkan_file_list` (`.vulkan-rules`) | `src/vulkan/` and everything below it |
| `&freedreno_core_file_list` (`.freedreno-common-rules`) | The job's own CI files (`deqp-$DEQP_SUITE.toml`, `$GPU_VERSION-{fails,flakes,skips,single-thread,slow-skips}.txt`, the trace files), `src/freedreno/common/`, `src/freedreno/drm/`, `src/freedreno/fdl/`, `src/freedreno/ir3/`, `src/freedreno/isa/`, `src/freedreno/registers/` |
| `&turnip_file_list` | `src/freedreno/vulkan/` and everything below it |

So a NIR, `src/util/` or runtime change runs the Turnip boards too, and a change to `src/gallium/drivers/freedreno/` does not. The `hw_jobs` pipeline input (`2b0901be020`, written March, landed 30 Jun 2026) narrows the hardware jobs: a job is created only if `hw_jobs` contains `all`, `turnip` or `msm.ko` (`.enforce-hw-jobs-turnip-rules`). Set it with `git push -o ci.input='hw_jobs=["turnip"]'` (`docs/ci/index.rst`). `allow_improvements_over_expectations` turns unexpected passes into passes for that pipeline.

### 7.3 The Turnip jobs at the pin

| Job | Board (farm) | `GPU_VERSION` | Blocks a merge? |
|---|---|---|---|
| `a618-vk` | sc7180 trogdor wormdingler (Collabora LAVA), `parallel: 11` | `freedreno-a618` | Yes (`.collabora-turnip-rules`) |
| `a618-vk-asan` | sc7180 kingoftown | `freedreno-a618` | Yes, 2 h timeout, `FDO_CI_CONCURRENT: 2` |
| `a618-android` | kingoftown running Cuttlefish (`CUTTLEFISH_GPU_MODE: drm_nctx_guest_angle`), suite `tu-android` | `freedreno-a618` | Yes (`.collabora-freedreno-turnip-rules`) |
| `a660-vk` | sm8350 HDK, `parallel: 3` | `freedreno-a660` | Yes |
| `a750-vk` | sm8650 HDK (Valve's ci-tron), `parallel: 3`, `DEQP_FRACTION: 2`, includes vkd3d-proton tests | `freedreno-a750` | Yes (`.valve-turnip-rules`) |
| `a660-vk-traces-restricted` | sm8350 HDK | | Only for a fixed list of GitLab logins (`.restricted-rules`), `allow_failure: true` |
| `a618-angle`, `a618-android-cts`, `a660-vk-full`, `a702-vk` (qrb2210 RB1, Qualcomm's farm), `a750-angle` | | | No: manual in MRs, automatic nightly |

The board definitions of all four GPUs (A618, A660, A702, A750) in `src/freedreno/ci/gitlab-ci-inc.yml` set `DRIVER_NAME: freedreno-a6xx`, so their jobs also read `freedreno-a6xx-skips.txt` (and `freedreno-a6xx-fails.txt`, empty at the pin); the ANGLE jobs reset it to null.

Turnip also runs under other drivers' jobs that use the same rules: `zink-tu-a618`, `zink-tu-a618-traces` and `zink-tu-a750` (`src/gallium/drivers/zink/ci/gitlab-ci.yml`, `.zink-turnip-collabora-rules` and `.zink-turnip-valve-rules`, which include `.collabora-turnip-rules` and `.valve-turnip-rules`) run OpenGL through Zink on Turnip with their own `zink-tu-*` expectation files, and `android-angle-venus-tu-a618` (`src/virtio/ci/gitlab-ci.yml`, manual) runs Venus over Turnip. A Turnip fix can change those files too (`51b547df505` edits `zink-tu-a750-fails.txt`). **The only Turnip GPUs in CI are the A618, A660, A702 and A750. No job runs on any A8xx GPU, and none runs Turnip on KGSL**: the `debian-no-libdrm` build compiles `-D freedreno-kmds=kgsl` in release mode and nothing executes it [11](11-debugging-and-testing.md#12-tests). A fix for the Adreno 830 is proved only by the person who runs it on one.

### 7.4 Suites and expectation files

The job's `DEQP_SUITE` names `src/freedreno/ci/deqp-<suite>.toml`, a deqp-runner suite: each `[[deqp]]` block has a binary, case lists, an optional `prefix` (`gmem-`, `bypass-`, …), `fraction`, `include`, and `[deqp.env]` (for example `TU_DEBUG = "gmem,forcebin,forcecb"`). `[[vkd3d]]` blocks run vkd3d-proton's tests with prefix `vkd3d-`. The prefixed copies are why expectation lines look like `gmem-dEQP-VK.…`. The variants are listed in [11](11-debugging-and-testing.md#12-tests).

`.gitlab-ci/deqp-runner.sh` gathers files for each of `all`, `$DRIVER_NAME` and `$GPU_VERSION`:

| File | Format | Meaning | How a patch changes it |
|---|---|---|---|
| `<prefix>-fails.txt` | `test-name,Status` (statuses in use: `Fail`, `Crash`, `Timeout`); `#` comments | All `fails` files are concatenated into one baseline (`--baseline /fails.txt`). A listed test must produce exactly that status: a pass is an unexpected improvement and fails the job unless `allow_improvements_over_expectations` | A fix **deletes** the line in the same commit (`24d7df7bc96` removes dEQP-VK.subgroups.shader_quad_control.terminated_invocation from the a660 and a750 lists). A known new failure adds a line with a comment saying why |
| `<prefix>-flakes.txt` | One regular expression per line (the header of `src/freedreno/ci/freedreno-a306-flakes.txt` says the lines "will regex match", and the files use patterns such as `KHR-.*.` and `(proj)?`) | Results are accepted either way; CI reports hits to IRC when the job sets `FLAKES_CHANNEL` (`a750` since `7e9f4cb0db6`) | `docs/ci/index.rst` asks maintainers to add tests reported as NEW flakes |
| `<prefix>-skips.txt` | Regular expressions | "will regex match to delete lines from the test list. Be careful." (`.gitlab-ci/all-skips.txt`) | Used for hangs and redundant coverage; a broad pattern can silently drop whole groups |
| `<prefix>-slow-skips.txt` | Regular expressions | Added only when the job name does not contain `full` | |
| `<prefix>-single-thread.txt` | | Tests run without parallelism | |

The files are installed with the build (`$INSTALL/…`), so a change to them only takes effect through a new pipeline, and editing one counts as a Turnip change for the path rules above.

### 7.5 Traces, fossils and performance

- **GL traces** (`traces-freedreno.yml`, piglit replay, checksum per device) run on the GL driver (`a618-traces`), and on Turnip only through Zink (`zink-tu-a618-traces`). Turnip's trace jobs replay ANGLE traces on Vulkan (`traces-freedreno-restricted.toml`, restricted, `allow_failure`). `bin/ci/update_traces_checksum.py` refreshes checksums after an intended rendering change (`3a47cb170f3`, `34d9ed80fc6`).
- **Fossils.** `.gitlab-ci/fossils.yml` lists Sascha Willems and parallel-rdp fossils from an external fossils-db; no Turnip job uses it. Compiler changes for Turnip are not statistically checked in CI ([11](11-debugging-and-testing.md#12-tests)); authors quote their own numbers ([02](02-contributing-and-style.md)).
- **Performance jobs** (`a618-traces-performance`) run only from Marge's merge pipelines, are triggered by a separate script, and never block a merge (`.performance-rules`, `allow_failure: true`).

### 7.6 The merge bot and farm switches

Assigning an MR to `@marge-bot` is the only way code lands on `main`. Marge rebases the branch, appends `Part-of: <MR URL>` to every commit message, pushes, and waits for the merge pipeline (`docs/submittingpatches.rst`, "Merging merge requests"). On failure, `.marge/hooks/pipeline_message.py` posts a summary of failed jobs and unexpected results. A farm that keeps failing is switched off by moving its file from `.ci-farms/` to `.ci-farms-disabled/` in an MR; that MR runs only the jobs of the farm being re-enabled (`.gitlab-ci/farm-rules.yml`). `bin/ci/ci_run_n_monitor.py` runs chosen jobs and their dependencies in a fork pipeline.

## 8. Building for Turnip

**Linux arm64, Turnip alone** `[inferred]` from the option logic in section 5. Every option name and value below was checked against `meson.options` (names, types and `choices`), but Meson was not available, so this exact set was never configured:

```sh
# illustrative: options read from meson.options; not run at the pin
meson setup build \
  -Dvulkan-drivers=freedreno -Dgallium-drivers= \
  -Dplatforms=wayland,x11 -Dfreedreno-kmds=msm \
  -Dllvm=disabled -Dbuild-tests=true -Dtools=freedreno,drm-shim
meson compile -C build
meson test -C build --suite freedreno
meson devenv -C build vkcube     # the devenv ICD is on VK_DRIVER_FILES
```

The closest configuration CI really builds is `debian-arm64` (`.gitlab-ci/build/gitlab-ci.yml`: `VULKAN_DRIVERS: "broadcom,freedreno,imagination,panfrost"`, `-D freedreno-kmds=msm,virtio`, `-D perfetto=true`, `-D tools=drm-shim`). The x86 build that compiles the freedreno tools is `debian-build-x86_64` (`-D tools=drm-shim,etnaviv,freedreno,…`).

**Android (the phone):** the NDK cross build in [15](15-turnip-on-android.md#3-building-for-android-with-the-ndk). CI's `debian-android` job builds `freedreno` for arm64 at `BUILDTYPE: debug` with `-D freedreno-kmds=msm,virtio`: the KGSL path is not in that build either.

**No GPU at all:** `-Dtools=drm-shim` and `bin/drm-shim.py a830 <command>` ([11](11-debugging-and-testing.md#12-tests)). With `-Dtu-build-id=<hex>` on both builds, an x86 drm-shim build and an arm64 build share shader-cache keys.

## 9. Releases and stable branches

**Calendar at the pin** (`docs/release-calendar.csv`, columns: branch, expected date, release, release manager, notes; past rows are removed by `bin/post_version.py`):

| | |
|---|---|
| `main` | `VERSION` = `27.0.0-devel` |
| Newest release tags | `mesa-26.3.1`, 18 Nov 2026 (`fec8830e9c9`), the newest on 26.3; `mesa-26.2.8` (25 Nov) is the newest tag of all. 26.3.0 was 9 Nov; the branch point `26.3-branchpoint` and `mesa-26.3.0-rc1` were 15 Oct |
| Still receiving releases | 26.3 only: 26.3.2 planned for 2 Dec 2026, then every two weeks to 26.3.8 on 24 Feb 2027, "the last planned release of the 26.3.x series". 26.2.8 (25 Nov) is not in the calendar any more |
| Next feature release | 27.0: rc1 13 Jan 2027, rc2 20 Jan, rc3 27 Jan, rc4 "or 27.0.0 final" 3 Feb |

The rules (`docs/releasing.rst`): feature releases about every three months, branched around the second Wednesday of January, April, July and October; normally four release candidates; releases on Wednesdays; bug-fix releases every two weeks, only on the latest branch, with one or two releases of overlap when branches change. The release manager is the only person who pushes to `X.Y`; picks are staged on the branch staging/X.Y, which is rebased. New features of the next release go in `docs/relnotes/new_features.txt`, which is emptied at each branch point.

**How a fix gets to a stable branch.** The release manager runs `bin/pick-ui.sh` (a venv wrapper around `bin/pick-ui.py`), which reads every commit on `main` since the branch point and classifies it in `resolve_nomination()` (`bin/pick/core.py`):

1. **`Fixes: <sha>`** (regex `IS_FIX`: 6 to 40 hex digits at the start of a line, case-insensitive). The commit is nominated if the fixed commit is an ancestor of the release branch. If the fixed commit is **not** in the branch, the commit is not nominated and **any `Backport-to:` or `Cc:` in the same message is ignored**. A fix to a staged-but-unreleased commit is picked up later by `resolve_fixes()`.
2. **`Backport-to: YY.N`** or **`Backport-to: *`** (`IS_BACKPORT`). Nominated for that branch and every newer one. Only checked when there is no `Fixes:`.
3. **`Cc: mesa-stable`**, optionally with versions (`IS_CC`). Deprecated synonym of `Backport-to: *` (`docs/submittingpatches.rst`).

The acceptance criteria (`docs/submittingpatches.rst`, "Criteria for accepting commits to the stable branch"): landed in `main` first; a bug fix, not a feature (hardware enabling excepted when it cannot affect other hardware); no regression; reviewed by someone other than the author; performance fixes only with numbers for the hardware and program. A commit that does not apply cleanly needs a backport MR against `X.Y` made with `git cherry-pick -x`; the release manager merges it, the author does not. Reverts are not backported automatically: give the revert a `Fixes:` for the reverted commit.

## Invariants

- **I1.** Turnip is built only when `vulkan-drivers` contains `freedreno`, and its sub-directory is entered last (`src/freedreno/meson.build`). Every generated register, ISA and device header must exist before it. A new generated header that Turnip needs must be listed in the `shared_library('vulkan_freedreno', ...)` sources or a dependency's `sources`, or parallel builds race (symptom: a missing header on a clean build only). CI catches this: `.gitlab-ci/meson/build.sh` runs `ninja -t missingdeps` after every build and fails on any "Missing dep:" line.
- **I2.** Only the wrapper headers in `check_xml_includes.awk` include `*.xml.h` directly. Enforced at `meson setup` (`src/freedreno/meson.build`) and by the `check-xml-includes` test.
- **I3.** The driver exports only the loader symbols in `src/vulkan/vulkan-icd-symbols.txt` (`HMI` on Android). Enforced by the version script, whose `local: *` demotes every other symbol (`src/vulkan/vulkan.sym`, `src/vulkan/vulkan-android.sym`), and checked by `tu symbols check`, which also fails when a required entry point is missing. A leak is only possible where the linker lacks version-script support (`with_ld_version_script` false) `[inferred]`.
- **I4.** A test listed in `*-fails.txt` must still fail with that status on every pipeline. `deqp-runner` compares against the concatenated baseline in `.gitlab-ci/deqp-runner.sh`. A fix without the expectation update fails its own merge pipeline.
- **I5.** Every commit must build and pass on its own (`docs/submittingpatches.rst`, "Basic guidelines"). Marge tests the top of the series only, so an intermediate breakage is found later by bisection, not by CI `[inferred]` from the merge pipeline running once per MR.
- **I6.** A stable nomination with `Fixes:` depends on the fixed commit being in the release branch (`resolve_nomination()`); `Backport-to:` is ignored when `Fixes:` is present.

## Pitfalls

- **P1.** `meson setup build` with no driver options on an arm64 machine selects `intel`, `panfrost` and `asahi` as well (`_vulkan_drivers`), which require LLVM and the CL compiler and fail on a system without them. Name `-Dvulkan-drivers=freedreno -Dgallium-drivers=`.
- **P2.** Believing `docs/meson.rst` about assertions. `buildtype=release` sets `NDEBUG` because of `b_ndebug=if-release` in `project()`. A crash that "only happens in release" may be an assertion-protected path; one that "only happens in CI" may be an assertion that a release build skips.
- **P3.** Expecting `NIR_DEBUG=print` or `NIR_SKIP` to work in a release build: both are compiled out under `NDEBUG` (`src/compiler/nir/nir.h`). The same holds for ir3's validators. Use `debugoptimized` for debugging shaders.
- **P4.** Grepping the source for `nir_fadd`, a register macro, or `tu_device_entrypoints_a8xx` and concluding it is defined nowhere. It is generated (section 6). Read the generator or the build directory.
- **P5.** Including `a6xx.xml.h` in a new file: configure fails (`cd299b433ee`). Include `fd6_hw.h` or `fd6_pack.h`.
- **P6.** A local build passes, CI's fails: CI adds `-D werror=true`, `-Wl,--fatal-warnings` and the Soong warnings (`190ce8280f4`), and builds with both GCC and clang (`debian-clang`). GCC-only `-Wmisleading-indentation` is already disabled for Turnip (`8cd6e3ac08b`).
- **P7.** A fix lands, the test was in `*-fails.txt`, and the merge pipeline fails with an unexpected pass. Remove the line in the same commit, for every device file that lists it (`24d7df7bc96` touched two).
- **P8.** Setting a variable in a suite's `[deqp.env]` that only matters at boot: `FREEDRENO_HANGCHECK_MS` had no effect there (`2a46b601be9`).
- **P9.** Assuming the A750 job covers the Adreno 830. It does not, and no job covers KGSL. Say so in the commit message when a change is A8xx- or KGSL-specific, and say how it was tested.
- **P10.** A `Fixes:` pointing at a commit that landed on `main` after a branch point, plus `Backport-to:` for that branch: the fixed commit is not in the branch, so the commit is not nominated there, and the `Backport-to:` is never read (`resolve_nomination()`). Use one mechanism per commit.
- **P11.** Building with `b_lto=true`: refused since `cb571550cc6`. Bug reports from LTO builds are not acted on.

## How to change it

**A Turnip fix that changes test results.**
1. Change the code under `src/freedreno/vulkan/` (or `src/freedreno/ir3/`).
2. Delete the fixed tests from every `src/freedreno/ci/freedreno-*-fails.txt` that lists them; add new known failures with a `#` comment that says why.
3. Add `Fixes:` if a specific commit broke it ([02](02-contributing-and-style.md)), and the AI trailer ([00](../00-ai-rules.md#mesa)).
Exemplar: `24d7df7bc96`.

**A new build option for Turnip.** Add it to `meson.options` (with `description`), read it in `src/freedreno/vulkan/meson.build`, turn it into a `-D` define in `tu_flags`. Exemplar: `5943d01e862` (`tu-build-id`).

**A new register or register field.** Edit the XML under `src/freedreno/registers/adreno/` (A7xx/A8xx registers go in `a6xx.xml` with the right `variants`), build, and use the generated builder through `fd6_pack.h` or `tu_cs.h`. `gen_header.py --validate` checks the XML against `rules-fd.xsd` during the build.

**A CI expectation change only** (flake, skip). Commit prefix `tu/ci:` or `freedreno/ci:` as the log shows (`7e9f4cb0db6`, `74e81791e73`).

## How to check

```sh
# the options and their defaults at any pin
grep -n -A4 "^  '" meson.options | less
# what a configured build actually chose
meson configure build | grep -E 'vulkan-drivers|freedreno-kmds|buildtype|b_ndebug'
# where a generated name comes from
grep -rn "name=\"RB_DEPTH_CNTL\"" src/freedreno/registers/
grep -n '"fadd"' src/compiler/nir/nir_opcodes.py
# which CI files a path change triggers
grep -n -A20 "freedreno_core_file_list" src/freedreno/ci/gitlab-ci-inc.yml
# the newest releases and the calendar
git tag --sort=-creatordate | head; cat docs/release-calendar.csv
# would my commit be nominated for 26.3? (run on the staging branch)
bin/pick-ui.sh
```

A good result for a change: the configure step finishes without "XML include check found errors", `meson test --suite freedreno` passes (including `tu symbols check`), and the expectation files have no line for a test the change fixes.

## In flux at the pin

- **Entry-point generator options** were reworked on 18 Nov 2026 (`edc15313ddb`, "vulkan: Rework --beta parameters in scripts"); `vulkan_gen_beta_arg` in `src/freedreno/vulkan/meson.build` is the new form.
- **CI on freedreno** moves weekly: the a702 jobs were added in June (`f66e75b72ef`) and are still manual; a750 began reporting flakes to IRC on 16 Nov (`7e9f4cb0db6`); a702-vk concurrency changed on 16 Nov (`74e81791e73`). Re-read `src/freedreno/ci/gitlab-ci.yml` before citing a job.
- **Deprecated options to be removed after the 27.1 branch point** (comment in `meson.options`): `amdgpu-virtio`, `amd-use-llvm`. Not Turnip's, but a sign the options file changes every release.
- **Release:** 26.3.2 was due on 2 Dec 2026, after the pin's commit date; check `git tag` before stating the newest release.

## Terms

| Term | Meaning |
|---|---|
| Merge pipeline | The pipeline Marge runs on an MR before pushing it; only its result gates a merge |
| Marge (`@marge-bot`) | The bot that rebases, adds `Part-of:` and merges assigned MRs |
| Expectation files | `*-fails.txt`, `*-flakes.txt`, `*-skips.txt`, `*-slow-skips.txt` under a driver's ci directory |
| Unexpected improvement | A test listed as failing that passed; fails the job by default |
| `GPU_VERSION` | The CI device name (`freedreno-a750`) that selects expectation files and trace checksums |
| Farm | A lab that hosts CI boards (Collabora LAVA, Valve ci-tron, Qualcomm) |
| Branch point | The `main` commit a release branch starts from, tagged `X.Y-branchpoint` |
| Staging branch | staging/X.Y, where the release manager collects picks; it is rebased |
| Nomination | A trailer (`Fixes:`, `Backport-to:`, `Cc: mesa-stable`) that makes `pick-ui` offer a commit for a stable branch |
| devenv | `meson devenv`, a shell where the build-directory driver is the one the loader finds |

## Not covered

- The container images, image tags and `bin/ci/update_tag.py` (`docs/ci/structured-tagging.rst`) beyond their existence; the LAVA and ci-tron job submitters.
- deqp-runner's own documentation (not in the tree): the exact matching rules for flakes and the full list of statuses come from its source, which was not read. That skips and flakes are regular expressions is from the headers of `.gitlab-ci/all-skips.txt` and `src/freedreno/ci/freedreno-a306-flakes.txt` and the patterns in the files.
- The cost of a debug build in numbers: nothing in the tree measures it.
- The section 8 Linux command was not run; Meson is not installed where this was written.
- Windows, macOS and the Rust build (`docs/rust.rst`); the AOSP `android/Android.mk` route beyond its first lines.
- The release-maintainer side of `pick-ui` (its interface in `bin/pick/ui.py`).

<!-- anchors-ignore: shader_stats.h tu_entrypoints vk_common_entrypoints vk_cmd_queue vk_cmd_enqueue_entrypoints vk_dispatch_trampolines vk_physical_device_features vk_physical_device_properties vk_physical_device_spirv_caps vk_synchronization_helpers vk_format_info vk_dispatch_table vk_enum_to_str vk_enum_defines vk_extensions vk_struct_type_cast freedreno_icd freedreno_devenv_icd a6xx-pack.xml.h adreno-pm4-pack.xml.h a6xx_perfcntrs.json.h a7xx_perfcntrs.json.h a8xx_perfcntrs.json.h freedreno_devices.h ir3-isa.c ir3-isa.h encode.h ir3_parser.c ir3_lexer.c ir3_nir_trig.c ir3_nir_imul.c ir3_nir_branch_and_or_not.c ir3_nir_triop_bitwise.c nir_opcodes.h nir_builder_opcodes.h nir_constant_expressions.c nir_intrinsics.h nir_intrinsics_indices.h nir_opt_algebraic.c nir_opt_algebraic_pattern_test.cpp spirv_info vtn_gather_types.c vtn_generator_ids.h u_format_table.c u_format_gen.h u_format_pack.h tu_drirc.c tu_drirc.h tu_tracepoints.cc tu_tracepoints.h tu_tracepoints_perfetto.h float32_spv.h float64_spv.h a6xx.xml.h a6xx.py | generated in the build directory, not in the source tree -->
